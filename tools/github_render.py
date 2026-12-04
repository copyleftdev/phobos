#!/usr/bin/env python3
"""Render reviewable GitHub issue bodies without publishing or changing remote state."""
import argparse
import json
from pathlib import Path
from github_check import check
ROOT=Path(__file__).resolve().parents[1]

def render(item,plan,ref='main',numbers=None):
    numbers=numbers or {}
    repo=plan.get('repository') or 'OWNER/phobos'
    base=f'https://github.com/{repo}'
    registry={r['id']:r for r in json.loads((ROOT/'requirements/phobos.json').read_text())['requirements']}
    lines=[f"<!-- phobos-plan:{item['key']} -->",'',
           f"**Kind:** {item['kind']} · **Milestone:** {item['milestone']} · **Accountable role:** {item['area']}",
           '', 'This is planned work. Completion does not imply a passed research gate.', '', '## Specification sources','']
    for path in item['sources']:
        lines.append(f'- [{path}]({base}/blob/{ref}/{path})')
    if item['requirements']:
        lines+=['','## Requirement obligations and verification','']
        for key in item['requirements']:
            r=registry[key]
            lines += [f"**{key}** — {r['statement']}",'',f"Verification: {r['method']}",
                      f"Registry milestone: {r['milestone']}; associated gate: {r['gate']}.",'']
    lines+=['','## Acceptance criteria','']
    lines.extend('- [ ] '+c for c in item['acceptance'])
    if item['parent']:
        p=item['parent'];lines+=['','## Parent', '', f"#{numbers[p]}" if p in numbers else p]
    if item['blocked_by']:
        lines+=['','## Blocked by','']
        lines.extend(f'- #{numbers[d]} ({d})' if d in numbers else '- '+d for d in item['blocked_by'])
    if item['kind']=='epic':
        children=[c for c in plan['items'] if c['parent']==item['key']]
        lines+=['','## Child work','']
        lines.extend(f"- #{numbers[c['key']]} — {c['title']}" if c['key'] in numbers else '- '+c['title'] for c in children)
    lines+=['','## Evidence required before closure','',
            '- Exact artifact/source revision and reproduction commands.',
            '- Observed results, failures, uncertainty and qualification limits.',
            '- Independent review where the specification requires it.',
            '- Specification/ADR updates for consequential decisions.',
            '', 'No issue closure authorizes a holdout read, live order, or automatic scientific promotion.']
    return '\n'.join(lines)+'\n'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--ref',default='main')
    args=parser.parse_args();check()
    plan=json.loads((ROOT/'plans/github/plan.json').read_text())
    out=ROOT/'.build/github-issues';out.mkdir(parents=True,exist_ok=True)
    statepath=ROOT/'plans/github/state.json'
    numbers={}
    if statepath.exists():numbers={k:v['number'] for k,v in json.loads(statepath.read_text()).get('issues',{}).items()}
    for item in plan['items']:(out/(item['key']+'.md')).write_text(render(item,plan,args.ref,numbers))
    print(f'Rendered {len(plan["items"])} issue bodies to .build/github-issues; no remote writes')
if __name__=='__main__':main()
