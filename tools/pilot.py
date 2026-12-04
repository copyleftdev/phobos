#!/usr/bin/env python3
"""Validate and summarize the disclosed community pilot; never infer unrecorded activity."""
import argparse,hashlib,json,math
from collections import defaultdict
from datetime import datetime,timedelta,timezone
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
ORIGINS={'human-only','human-directed-agent','owner-authorized-self-directed-agent','unknown'}
DISCOVERY={'GitHub search','label listing','repository page','shared link','operator assignment','other','unknown'}
VERDICTS={'pending','useful','rejected','duplicate','withdrawn'}
FIELDS={'event_id','submission_url','challenge_id','submitted_at','reviewed_at','verdict','review_minutes','origin','discovery','internal','evidence','reviewer'}
def stamp(value):
    d=datetime.fromisoformat(value.replace('Z','+00:00'))
    if d.tzinfo is None or d.utcoffset()!=timedelta(0):raise ValueError('Timestamp must specify UTC')
    return d

def validate(manifest,events,activation=None):
    tasks=manifest['tasks'];ids={t['id'] for t in tasks}
    if len(ids)!=8 or len(tasks)!=8:raise ValueError('Expected eight unique pilot tasks')
    groups=defaultdict(list)
    for t in tasks:groups[t['pair']].append(t)
    if len(groups)!=4:raise ValueError('Expected four task pairs')
    for pair in groups.values():
        if len(pair)!=2:raise ValueError('Unmatched task pair')
        chosen=min(pair,key=lambda t:hashlib.sha256((manifest['seed']+':'+t['id']).encode()).hexdigest())['id']
        for t in pair:
            expected='explicit-invitation' if t['id']==chosen else 'standard'
            if t['arm']!=expected:raise ValueError('Allocation drift')
    seen=set();stable={}
    for e in events:
        if set(e)!=FIELDS:raise ValueError('Unexpected/missing review fields')
        if e['event_id'] in seen:raise ValueError('Duplicate review event')
        seen.add(e['event_id'])
        for f in ('event_id','submission_url','challenge_id','submitted_at','reviewed_at','evidence','reviewer'):
            if not isinstance(e[f],str) or not e[f].strip():raise ValueError('Empty/non-string review field')
        if e['challenge_id'] not in ids:raise ValueError('Unknown challenge')
        if e['verdict'] not in VERDICTS or e['origin'] not in ORIGINS or e['discovery'] not in DISCOVERY:raise ValueError('Unknown review classification')
        if type(e['internal']) is not bool:raise ValueError('internal must be boolean')
        url=urlparse(e['submission_url'])
        if url.scheme!='https' or url.netloc!='github.com' or not url.path.startswith('/copyleftdev/phobos/'):raise ValueError('Submission must link to this repository')
        parts=url.path.strip('/').split('/')
        if len(parts)!=4 or parts[2] not in ('issues','pull') or not parts[3].isdigit() or url.query or url.fragment:raise ValueError('Use canonical issue/PR URL')
        submitted=stamp(e['submitted_at']);reviewed=stamp(e['reviewed_at'])
        if reviewed<submitted:raise ValueError('Review precedes submission')
        minutes=e['review_minutes']
        if minutes is not None and (type(minutes) not in (float,int) or not math.isfinite(minutes) or minutes<0):raise ValueError('Invalid review duration')
        if e['verdict']=='useful' and (minutes is None or minutes<=0 or 'https://' not in e['evidence']):raise ValueError('Useful verdict needs positive review time and linked evidence')
        key=e['submission_url'];identity=(e['challenge_id'],e['submitted_at'],e['internal'])
        if key in stable:
            previous,previous_time=stable[key]
            if previous!=identity:raise ValueError('Submission identity changed across reviews')
            if reviewed<previous_time:raise ValueError('Review events must be chronological per submission')
        stable[key]=(identity,reviewed)
    if activation:
        if stamp(activation['ends_at'])-stamp(activation['starts_at'])!=timedelta(days=manifest['duration_days']):raise ValueError('Pilot window drift')
        if stamp(activation['review_ends_at'])-stamp(activation['ends_at'])!=timedelta(days=7):raise ValueError('Follow-up window drift')

def summarize(manifest,events,activation=None,as_of=None):
    validate(manifest,events,activation)
    now=as_of or datetime.now(timezone.utc)
    result={'pilot':manifest['id'],'as_of':now.isoformat(),'coverage':'Recorded reviews only; unrecorded GitHub activity is unknown.','status':'not_activated' if not activation else 'active' if now<stamp(activation['ends_at']) else 'review_followup' if now<stamp(activation['review_ends_at']) else 'window_complete','arms':{}}
    if not activation:return result
    start=stamp(activation['starts_at']);end=stamp(activation['ends_at']);cutoff=min(now,stamp(activation['review_ends_at']))
    arm={t['id']:t['arm'] for t in manifest['tasks']};rows=defaultdict(list)
    excluded={'internal_events':0,'outside_intake_events':0,'after_report_or_followup_events':0}
    for e in events:
        if e['internal']:excluded['internal_events']+=1;continue
        if not start<=stamp(e['submitted_at'])<end:excluded['outside_intake_events']+=1;continue
        if stamp(e['reviewed_at'])>cutoff:excluded['after_report_or_followup_events']+=1;continue
        rows[e['submission_url']].append(e)
    for name in ['standard','explicit-invitation','all']:
        selected=[v for v in rows.values() if name=='all' or arm[v[0]['challenge_id']]==name]
        verdicts={v:0 for v in sorted(VERDICTS)};origins={v:0 for v in sorted(ORIGINS)}
        minutes=0.;missing=0
        for reviews in selected:
            verdicts[reviews[-1]['verdict']]+=1;origins[reviews[-1]['origin']]+=1
            for e in reviews:
                if e['review_minutes'] is None:missing+=1
                else:minutes+=e['review_minutes']
        result['arms'][name]={'recorded_submissions':len(selected),'verdicts':verdicts,'self_reported_origins':origins,'recorded_review_minutes':minutes,'missing_time_events':missing,'useful_per_review_hour':None if missing or minutes==0 else verdicts['useful']/(minutes/60)}
    result['excluded']=excluded
    return result

def read():
    folder=ROOT/'community/pilot';m=json.loads((folder/'manifest.json').read_text())
    events=[json.loads(line) for line in (folder/'reviews.jsonl').read_text().splitlines() if line.strip()]
    a=json.loads((folder/'activation.json').read_text()) if (folder/'activation.json').exists() else None
    validate(m,events,a)
    if a:
        for field,path in [('manifest_sha256','manifest.json'),('protocol_sha256','PROTOCOL.md')]:
            if hashlib.sha256((folder/path).read_bytes()).hexdigest()!=a[field]:raise ValueError('Frozen artifact drift: '+path)
    plan=json.loads((ROOT/'plans/github/plan.json').read_text());bykey={i['key']:i for i in plan['items']}
    for t in m['tasks']:
        item=bykey[t['id']]
        if item['kind']!='challenge' or item['requirements']!=[t['requirement']] or item['acceptance'][0]!=t['acceptance']:raise ValueError('Challenge plan drift')
    return m,events,a

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=['check','report']);args=p.parse_args();m,e,a=read()
    if args.action=='check':print(f'Pilot checks PASS: eight tasks, fixed allocation, {len(e)} recorded review events; activation={bool(a)}')
    else:print(json.dumps(summarize(m,e,a),indent=2))
if __name__=='__main__':main()
