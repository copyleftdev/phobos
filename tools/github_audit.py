#!/usr/bin/env python3
"""Read-only audit of GitHub issue/project alignment with the versioned plan."""
import json
from github_admin import ROOT,api,graphql,load

def pages(endpoint):
    result=[];page=1
    while True:
        sep='&' if '?' in endpoint else '?'
        batch=api(f'{endpoint}{sep}per_page=100&page={page}')
        result+=batch
        if len(batch)<100:return result
        page+=1

def audit():
    plan=json.loads((ROOT/'plans/github/plan.json').read_text());state=load();repo=plan['repository']
    pilot={t['id']:t for t in json.loads((ROOT/'community/pilot/manifest.json').read_text())['tasks']}
    issues=pages(f'repos/{repo}/issues?state=all');issues=[i for i in issues if 'pull_request' not in i]
    bynumber={i['number']:i for i in issues};errors=[];parents=deps=0
    def need(condition,message):
        if not condition:errors.append(message)
    for item in plan['items']:
        key=item['key'];local=state['issues'].get(key)
        need(local is not None,f'{key}: missing state identity')
        if not local:continue
        remote=bynumber.get(local['number']);need(remote is not None,f'{key}: missing remote issue')
        if not remote:continue
        marker=f'<!-- phobos-plan:{key} -->'
        need(sum(marker in (i['body'] or '') for i in issues)==1,f'{key}: duplicate/missing marker')
        need(marker in (remote['body'] or ''),f'{key}: marker mismatch')
        need(remote['title']==item['title'],f'{key}: title drift')
        need(remote['milestone'] is not None and remote['milestone']['number']==state['milestones'][item['milestone']]['number'],f'{key}: milestone drift')
        labels={x['name'] for x in remote['labels']}
        need({'spec:tracked','kind:'+item['kind'],'area:'+item['area']}<=labels,f'{key}: labels drift')
        if key in pilot:
            task=pilot[key]
            need('pilot:community-001' in labels and 'help wanted' in labels,f'{key}: missing discovery labels')
            need(('agent-ready' in labels)==(task['arm']=='explicit-invitation'),f'{key}: invitation allocation drift')
            need(('good first issue' in labels)==task['starter'],f'{key}: starter label drift')
        for requirement in item['requirements']:need(f'**{requirement}**' in remote['body'],f'{key}: missing {requirement}')
        if item['kind']=='epic':
            children=pages(f'repos/{repo}/issues/{local["number"]}/sub_issues')
            expected={state['issues'][i['key']]['id'] for i in plan['items'] if i['parent']==key}
            need({c['id'] for c in children}==expected,f'{key}: child membership drift');parents+=len(expected)
        if item['blocked_by']:
            actual=pages(f'repos/{repo}/issues/{local["number"]}/dependencies/blocked_by')
            expected={state['issues'][k]['id'] for k in item['blocked_by']}
            need({i['id'] for i in actual}==expected,f'{key}: dependency drift');deps+=len(expected)
    p=state['project'];cursor=None;project_items=[]
    while True:
        query='''query($id:ID!,$cursor:String){node(id:$id){... on ProjectV2{public repositories(first:20){nodes{nameWithOwner}} views(first:20){nodes{name layout filter}} items(first:100,after:$cursor){nodes{id content{... on Issue{id number}} fieldValues(first:30){nodes{... on ProjectV2ItemFieldTextValue{text field{... on ProjectV2FieldCommon{name}}} ... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}}}}} pageInfo{hasNextPage endCursor}}}}}'''
        project=graphql(query,{'id':p['id'],'cursor':cursor})['node'];page=project['items'];project_items+=page['nodes']
        if not page['pageInfo']['hasNextPage']:break
        cursor=page['pageInfo']['endCursor']
    need(project['public'],'Project not public')
    need(repo in [r['nameWithOwner'] for r in project['repositories']['nodes']],'Repository not linked')
    expectedviews={'Delivery','Decisions','Research evidence','Milestone roadmap','Community challenges'}
    need(expectedviews<={v['name'] for v in project['views']['nodes']},'Missing focused views')
    bynode={i['content']['id']:i for i in project_items if i.get('content')}
    for item in plan['items']:
        nodeid=state['issues'][item['key']]['node_id'];pi=bynode.get(nodeid)
        need(pi is not None,item['key']+': missing project item')
        if pi:
            fields={v['field']['name']:v.get('text',v.get('name')) for v in pi['fieldValues']['nodes'] if v.get('field')}
            need(fields.get('Status') in plan['project_fields']['Status'],item['key']+': missing/invalid work status')
            need(fields.get('Research evidence') in plan['project_fields']['Research evidence'],item['key']+': missing/invalid research evidence status')
            for name,expected in {'Spec key':item['key'],'Work kind':item['kind'],'Area':item['area'],'Requirements':', '.join(item['requirements']) or '—','Gates':', '.join(item['gates']) or '—'}.items():need(fields.get(name)==expected,item['key']+': field drift '+name)
    result={'repository':repo,'project_url':p['url'],'issues':len(plan['items']),'project_items':len(project_items),'milestones':len(state['milestones']),'parent_links':parents,'dependency_links':deps,'errors':errors,'scope':'Read-only mapping audit; no scientific qualification or gate promotion.'}
    out=ROOT/'.build/github-audit.json';out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    if errors:raise SystemExit(1)
if __name__=='__main__':audit()
