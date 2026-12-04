#!/usr/bin/env python3
"""Explicit GitHub administration helpers. No remote writes on import."""
import json
import subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STATE=ROOT/'plans/github/state.json'

def api(endpoint, method='GET', payload=None):
    args=['gh','api',endpoint,'--method',method,'-H','Accept: application/vnd.github+json']
    if payload is not None:args+=['--input','-']
    p=subprocess.run(args,input=json.dumps(payload) if payload is not None else None,text=True,capture_output=True)
    if p.returncode:raise RuntimeError(p.stderr.strip() or p.stdout.strip())
    return json.loads(p.stdout) if p.stdout.strip() else None

def graphql(query,variables=None):
    data=api('graphql','POST',{'query':query,'variables':variables or {}})
    if data.get('errors'):raise RuntimeError(str(data['errors']))
    return data['data']

def save(state):
    temporary=STATE.with_suffix('.tmp');temporary.write_text(json.dumps(state,indent=2,ensure_ascii=False)+'\n');temporary.replace(STATE)

def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {'repository':'copyleftdev/phobos','milestones':{},'issues':{},'project':None}

def setup():
    plan=json.loads((ROOT/'plans/github/plan.json').read_text());repo=plan['repository']
    identity=api('user')['login']
    if identity!='copyleftdev' or repo!='copyleftdev/phobos':raise RuntimeError('Unexpected account/repository')
    state=load()
    existing={x['name']:x for x in api(f'repos/{repo}/labels?per_page=100')}
    for label in plan['labels']:
        if label['name'] not in existing:api(f'repos/{repo}/labels','POST',label)
    existing={x['title']:x for x in api(f'repos/{repo}/milestones?state=all&per_page=100')}
    for milestone in plan['milestones']:
        title=milestone['title']
        result=existing.get(title)
        if result is None:
            result=api(f'repos/{repo}/milestones','POST',{'title':title,'description':milestone['description']+'\n\nExit: '+milestone['exit']+'\n\nEvidence-driven milestone; no promised due date.','state':'open'})
        state['milestones'][milestone['id']]={k:result[k] for k in ('number','title','html_url')}
        save(state)
    print(f'Configured {len(plan["labels"])} labels and {len(state["milestones"])} milestones',flush=True)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('action',choices=['setup']);a=p.parse_args()
    if a.action=='setup':setup()
