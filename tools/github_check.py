#!/usr/bin/env python3
"""Offline validation of the GitHub projection, not scientific qualification."""
import collections
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def check():
    plan=json.loads((ROOT/'plans/github/plan.json').read_text())
    requirements=json.loads((ROOT/'requirements/phobos.json').read_text())['requirements']
    required={r['id'] for r in requirements}
    items=plan['items']; keys=[i['key'] for i in items]
    if len(keys)!=len(set(keys)): raise ValueError('Duplicate stable plan key')
    bykey={i['key']:i for i in items}
    milestones={m['id'] for m in plan['milestones']}
    if milestones!={f'M{i}' for i in range(9)}: raise ValueError('Missing milestone')
    owned=collections.Counter(r for i in items if i['kind']=='delivery' for r in i['requirements'])
    if set(owned)!=required or any(n!=1 for n in owned.values()):
        raise ValueError('Every requirement needs exactly one primary delivery issue')
    for i in items:
        if i['milestone'] not in milestones: raise ValueError('Unknown milestone')
        if not i['acceptance'] or not i['sources']: raise ValueError('Missing acceptance or source')
        if any(not (ROOT/p).is_file() for p in i['sources']): raise ValueError('Missing source file')
        if not set(i['requirements'])<=required: raise ValueError('Unknown requirement')
        if i['parent'] and (i['parent'] not in bykey or bykey[i['parent']]['kind']!='epic'):
            raise ValueError('Invalid parent epic')
        if i['parent'] and bykey[i['parent']]['milestone']!=i['milestone']:
            raise ValueError('Parent milestone mismatch')
        if any(d not in bykey or d==i['key'] for d in i['blocked_by']): raise ValueError('Invalid dependency')
    visiting=set(); done=set()
    def visit(key):
        if key in visiting: raise ValueError('Dependency cycle at '+key)
        if key in done:return
        visiting.add(key)
        for dep in bykey[key]['blocked_by']:visit(dep)
        visiting.remove(key);done.add(key)
    for key in keys:visit(key)
    for prefix,count in [('H',10),('G',9),('OQ-',12)]:
        if sum(i['key'].startswith(prefix) for i in items)!=count:raise ValueError('Registry coverage '+prefix)
    statepath=ROOT/'plans/github/state.json'
    if statepath.exists():
        state=json.loads(statepath.read_text())
        if state['repository']!=plan['repository']:raise ValueError('Remote state repository drift')
        if not set(keys)<=set(state['issues']):raise ValueError('Missing remote issue identities')
        numbers=[state['issues'][key]['number'] for key in keys]
        if len(numbers)!=len(set(numbers)):raise ValueError('Duplicate remote issue number')
        for key in keys:
            issue=state['issues'][key]
            if issue['url']!=f'https://github.com/{plan["repository"]}/issues/{issue["number"]}':
                raise ValueError('Remote issue URL mismatch')
    print(f'GitHub alignment PASS: {len(items)} issues, {len(milestones)} milestones, {len(owned)} uniquely owned requirements; acyclic dependencies')
if __name__=='__main__':check()
