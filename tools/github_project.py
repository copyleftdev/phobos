#!/usr/bin/env python3
"""Reconcile project fields/items and native issue relationships for the approved plan."""
import argparse,json
from github_admin import ROOT,api,graphql,load,save

FIELDS_QUERY='''query($id:ID!){node(id:$id){... on ProjectV2{id title public fields(first:50){nodes{... on ProjectV2Field{id name dataType} ... on ProjectV2SingleSelectField{id name options{id name color description}}}} views(first:20){nodes{id name number layout filter}}}}}'''

def project_setup():
    plan=json.loads((ROOT/'plans/github/plan.json').read_text());s=load();p=s['project']['id']
    readme='''# PHOBOS — Research & Qualification

Measure irrationality. Model its consequences. Disprove the opportunity before risking capital.

Canonical specification: https://github.com/copyleftdev/phobos
Execution map: https://github.com/copyleftdev/phobos/blob/main/plans/github/README.md

M0–M8 milestones organize delivery. Every PHO requirement has one primary delivery issue. Decisions, hypotheses, gate reviews and EXP-001 retain their own identities.

Status tracks work; Research evidence tracks scientific disposition. Closed issues, merged PRs and green CI never imply alpha, authorize a holdout read or permit live trading. All research starts Not assessed.

Community challenge portal: https://github.com/copyleftdev/phobos/blob/main/community/README.md

Use Community challenges to find bounded contributions, Delivery for implementation, Decisions for protocol blockers, Evidence for scientific review, and Milestones for the long-term roadmap. Dates remain unset until supported by an actual plan.
'''
    graphql('mutation($input:UpdateProjectV2Input!){updateProjectV2(input:$input){projectV2{id public}}}',{'input':{'projectId':p,'public':True,'shortDescription':'Spec-aligned delivery, falsifiable hypotheses, immutable evidence and economic qualification. No live trading.','readme':readme}})
    repo=api('repos/'+plan['repository'])
    graphql('mutation($p:ID!,$r:ID!){linkProjectV2ToRepository(input:{projectId:$p,repositoryId:$r}){repository{id}}}',{'p':p,'r':repo['node_id']})
    node=graphql(FIELDS_QUERY,{'id':p})['node'];fields={f['name']:f for f in node['fields']['nodes']}
    custom=dict(plan['project_fields']);custom['Area']=sorted({i['area'] for i in plan['items']})
    colors=['GRAY','BLUE','YELLOW','PURPLE','RED','GREEN']
    for name,names in custom.items():
        existing=fields.get(name)
        if existing and [o['name'] for o in existing['options']]==names:continue
        options=[{'name':n,'color':colors[k%len(colors)],'description':n} for k,n in enumerate(names)]
        if existing:
            for opt in options:
                match=next((old for old in existing['options'] if old['name']==opt['name']),None)
                if match:opt['id']=match['id']
            graphql('mutation($i:UpdateProjectV2FieldInput!){updateProjectV2Field(input:$i){projectV2Field{... on ProjectV2SingleSelectField{id}}}}',{'i':{'fieldId':existing['id'],'singleSelectOptions':options}})
        else:
            graphql('mutation($i:CreateProjectV2FieldInput!){createProjectV2Field(input:$i){projectV2Field{... on ProjectV2SingleSelectField{id}}}}',{'i':{'projectId':p,'name':name,'dataType':'SINGLE_SELECT','singleSelectOptions':options}})
    for name in ['Spec key','Requirements','Gates']:
        if name not in fields:graphql('mutation($i:CreateProjectV2FieldInput!){createProjectV2Field(input:$i){projectV2Field{... on ProjectV2Field{id}}}}',{'i':{'projectId':p,'name':name,'dataType':'TEXT'}})
    node=graphql(FIELDS_QUERY,{'id':p})['node'];fields={f['name']:f for f in node['fields']['nodes']};s['project']['fields']=fields
    views={v['name']:v for v in node['views']['nodes']}
    if 'View 1' in views and 'All work' not in views:
        graphql('mutation($i:UpdateProjectV2ViewInput!){updateProjectV2View(input:$i){projectV2View{id}}}',{'i':{'viewId':views['View 1']['id'],'name':'All work','configuration':{'visibleFieldIds':[fields[f]['id'] for f in ['Title','Status','Priority','Work kind','Milestone','Research evidence','Spec key']]}}})
    configurations=[('Delivery','BOARD_LAYOUT','label:kind:delivery',['Title','Status','Priority','Milestone','Spec key','Requirements']),('Decisions','TABLE_LAYOUT','label:kind:decision',['Title','Status','Priority','Milestone','Spec key']),('Research evidence','TABLE_LAYOUT','label:kind:gate,kind:hypothesis,kind:experiment',['Title','Status','Research evidence','Milestone','Spec key','Gates']),('Milestone roadmap','ROADMAP_LAYOUT','label:kind:epic',[]),('Community challenges','BOARD_LAYOUT','label:pilot:community-001',['Title','Status','Priority','Milestone','Spec key'])]
    for name,layout,filtertext,visible in configurations:
        view=views.get(name)
        if not view:
            inp={'projectId':p,'name':name,'layout':layout}
            if visible:inp['configuration']={'visibleFieldIds':[fields[f]['id'] for f in visible]}
            result=graphql('mutation($i:CreateProjectV2ViewInput!){createProjectV2View(input:$i){projectV2View{id name number layout}}}',{'i':inp})
            view=result['createProjectV2View']['projectV2View']
        graphql('mutation($i:UpdateProjectV2ViewInput!){updateProjectV2View(input:$i){projectV2View{id name number filter layout}}}',{'i':{'viewId':view['id'],'filter':filtertext}})
    s['project']['views']=graphql(FIELDS_QUERY,{'id':p})['node']['views']['nodes'];save(s)
    print('Project public, repository linked, fields and focused views configured',flush=True)

def populate(only_keys=None):
    plan=json.loads((ROOT/'plans/github/plan.json').read_text());s=load();p=s['project']['id'];fields=s['project']['fields']
    existing={};cursor=None
    while True:
        q='query($id:ID!,$cursor:String){node(id:$id){... on ProjectV2{items(first:100,after:$cursor){nodes{id content{... on Issue{id number}}} pageInfo{hasNextPage endCursor}}}}}'
        page=graphql(q,{'id':p,'cursor':cursor})['node']['items']
        for n in page['nodes']:
            if n.get('content'):existing[n['content']['id']]=n['id']
        if not page['pageInfo']['hasNextPage']:break
        cursor=page['pageInfo']['endCursor']
    selected=[i for i in plan['items'] if only_keys is None or i['key'] in only_keys]
    for idx,item in enumerate(selected,1):
        key=item['key'];issue=s['issues'][key];nodeid=issue['node_id'];new=nodeid not in existing
        if new:
            result=graphql('mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}',{'p':p,'c':nodeid});itemid=result['addProjectV2ItemById']['item']['id']
        else:itemid=existing[nodeid]
        issue['project_item_id']=itemid
        if new:issue['project_initialized']=False
        save(s)
        values={'Priority':item['priority'],'Work kind':item['kind'],'Area':item['area']}
        # Do not reset human-managed work/evidence state on subsequent runs.
        if new or issue.get('project_initialized') is False:values|={'Status':item['initial_status'],'Research evidence':'Not assessed'}
        inputs=[]
        for name,value in values.items():
            field=fields[name];option=next(o for o in field['options'] if o['name']==value)
            inputs.append({'projectId':p,'itemId':itemid,'fieldId':field['id'],'value':{'singleSelectOptionId':option['id']}})
        for name,value in {'Spec key':key,'Requirements':', '.join(item['requirements']) or '—','Gates':', '.join(item['gates']) or '—'}.items():
            inputs.append({'projectId':p,'itemId':itemid,'fieldId':fields[name]['id'],'value':{'text':value}})
        decl=','.join(f'$i{k}:UpdateProjectV2ItemFieldValueInput!' for k in range(len(inputs)))
        ops=' '.join(f'a{k}:updateProjectV2ItemFieldValue(input:$i{k}){{projectV2Item{{id}}}}' for k in range(len(inputs)))
        graphql(f'mutation({decl}){{{ops}}}',{f'i{k}':v for k,v in enumerate(inputs)})
        issue['project_initialized']=True;save(s)
        if idx%10==0 or idx==len(selected):print(f'Project items populated: {idx}/{len(selected)}',flush=True)

def relationships():
    plan=json.loads((ROOT/'plans/github/plan.json').read_text());s=load();repo=plan['repository'];parents=deps=0
    for item in plan['items']:
        key=item['key'];issue=s['issues'][key]
        if item['kind']=='epic':
            children=[c for c in plan['items'] if c['parent']==key]
            existing={v['id'] for v in api(f'repos/{repo}/issues/{issue["number"]}/sub_issues?per_page=100')}
            for child in children:
                cid=s['issues'][child['key']]['id']
                if cid not in existing:api(f'repos/{repo}/issues/{issue["number"]}/sub_issues','POST',{'sub_issue_id':cid})
                parents+=1
            print(f'Parent {key}: {len(children)} sub-issues',flush=True)
        if item['blocked_by']:
            existing={v['id'] for v in api(f'repos/{repo}/issues/{issue["number"]}/dependencies/blocked_by?per_page=100')}
            for blocker in item['blocked_by']:
                bid=s['issues'][blocker]['id']
                if bid not in existing:api(f'repos/{repo}/issues/{issue["number"]}/dependencies/blocked_by','POST',{'issue_id':bid})
                deps+=1
            print(f'Dependencies {key}: {len(item["blocked_by"])}',flush=True)
    s['relationships']={'parents':parents,'dependencies':deps};save(s)
    print(f'Native relationships: {parents} parent links; {deps} blocked-by links',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=['setup','populate','relationships']);parser.add_argument('--keys',nargs='+');a=parser.parse_args()
    if a.action=='populate':populate(set(a.keys) if a.keys else None)
    else:{'setup':project_setup,'relationships':relationships}[a.action]()
