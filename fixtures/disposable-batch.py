import json, os, secrets, subprocess, sys, time
from datetime import datetime, timezone
from uuid import uuid4
from pathlib import Path
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urlsplit,parse_qs,urlencode
from urllib.request import build_opener,ProxyHandler,HTTPRedirectHandler,Request
from urllib.error import HTTPError
from uuid import UUID

BASE = Path(__file__).resolve().parents[1]
NS='pfqa-202611270002'
HOST='http://localhost:58000'
APP='http://localhost:53000'
MAIL='http://127.0.0.1:58025'
API='http://127.0.0.1:58080'
PRIVATE=BASE/'fixtures/.local'
SECRETS=PRIVATE/(NS+'-credentials.json')
RUNTIME=Path.home()/'.local/share/projectflow/pfchat-local-v1'
KEY_FILE=RUNTIME/'frontend.env'
cfg=dict(line.split('=',1) for line in KEY_FILE.read_text().splitlines() if '=' in line and not line.startswith('#'))
assert cfg['NEXT_PUBLIC_SUPABASE_URL'].strip("'"+'"')==HOST and cfg['NEXT_PUBLIC_SITE_URL'].strip("'"+'"')==APP
KEY=cfg['NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY'].strip("'"+'"')
class Stop(Exception): pass
class NoRedirect(HTTPRedirectHandler):
 def redirect_request(self,*a,**k):return None
open_local=build_opener(ProxyHandler({}),NoRedirect())
class Links(HTMLParser):
 links=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a':self.links.extend(v for k,v in attrs if k=='href' and v)
def req(base,path,method='GET',body=None,token=None):
 if base not in (HOST,APP,MAIL,API) or not path.startswith('/') or path.startswith('//'):raise Stop('endpoint rejected')
 headers={'Accept':'application/json'}
 if base==HOST:headers['apikey']=KEY
 if token:headers['Authorization']='Bearer '+token
 if body is not None:headers['Content-Type']='application/json'
 r=Request(base+path,None if body is None else json.dumps(body).encode(),headers,method=method)
 try: out=open_local.open(r,timeout=6)
 except HTTPError as err:out=err
 with out:
  raw=out.read(1000000)
  try: data=json.loads(raw)
  except ValueError:data=None
  return out.status,data,out.headers.get('Location','')
def require(ok, message):
 if not ok:raise Stop(message)
def save(rows):
 tmp=SECRETS.with_suffix('.tmp')
 with os.fdopen(os.open(tmp,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w') as f:
  json.dump(rows,f); f.flush(); os.fsync(f.fileno())
 tmp.replace(SECRETS)
def mail(address):
 query='/api/v1/search?'+urlencode({'query':'to:'+address})
 for _ in range(15):
  status, data,_=req(MAIL,query)
  require(status==200 and isinstance(data,dict),f'Mailpit search returned HTTP {status}')
  matches=[m for m in data.get('messages',[]) if any(x.get('Address','').lower()==address for x in m.get('To',[]))]
  require(len(matches)<=1,'Multiple confirmation messages; stop for review')
  if matches:
   ident=matches[0]['ID']
   require(bool(ident) and ident.replace('-','').isalnum(),'Unexpected Mailpit message identifier')
   status, message,_=req(MAIL,'/api/v1/message/'+ident)
   require(status==200 and isinstance(message,dict),'Could not read scoped Mailpit message')
   p=Links(); p.links=[]; p.feed(message.get('HTML') or '')
   for link in p.links:
    uri=urlsplit(unescape(link))
    params=parse_qs(uri.query)
    if (uri.scheme,uri.netloc,uri.path)==('http','localhost:58000','/auth/v1/verify') and params.get('type')==['signup'] and params.get('redirect_to')==[APP+'/auth/callback']:
     require(len(params.get('token',[]))==1 and not uri.fragment,'Invalid confirmation URL')
     return uri.path+'?'+uri.query
   raise Stop('No expected local signup confirmation URL found')
  time.sleep(1)
 raise Stop('No confirmation email within the scoped wait')

STATE = PRIVATE / (NS + '-batch.json')
ORGS = '/api/v1/organizations'
state = {'namespace': NS, 'outcomes': [], 'records': {}}


def persist():
    temp = STATE.with_suffix('.tmp')
    with os.fdopen(os.open(temp, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), 'w') as stream:
        json.dump(state, stream, indent=2)
        stream.flush()
        os.fsync(stream.fileno())
    temp.replace(STATE)


def record(case, observation):
    state['outcomes'].append({'case': case, 'status': 'PASS', 'observation': observation})
    persist()
    print(case, observation, flush=True)


def api(path, token, method='GET', body=None, status=200, code=None):
    require(path.startswith('/api/v1/'), 'Application route outside the approved API.')
    got, response, _ = req(API, path, method, body, token)
    if got != status or (code and (not isinstance(response, dict) or response.get('code') != code)):
        state['failure'] = {'stage': state.get('stage'), 'expected_http': status, 'actual_http': got,
                            'expected_error': code}
        persist()
        raise Stop(f"{state.get('stage')}: expected HTTP {status}, observed {got}; response withheld.")
    return response


def db(sql, outer='backend.env'):
    cfg = dict(row.split('=', 1) for row in (RUNTIME/outer).read_text().splitlines()
               if '=' in row and not row.startswith('#'))
    get = lambda k: cfg[k].strip("'"+'"')
    url = urlsplit(get('DB_URL').removeprefix('jdbc:'))
    require((url.scheme, url.hostname, url.port) == ('postgresql', '127.0.0.1', 56432)
            and url.path[1:].replace('_','').isalnum(), 'Database destination mismatch.')
    process = subprocess.run(
        ['/opt/homebrew/bin/psql', '-X', '-At', '-v', 'ON_ERROR_STOP=1', '-h', '127.0.0.1',
         '-p', '56432', '-U', get('DB_USERNAME'), '-d', url.path[1:], '-c', sql],
        env={'PGPASSWORD': get('DB_PASSWORD'), 'PGSSLMODE': 'disable', 'PGCONNECT_TIMEOUT': '4',
             'PGOPTIONS': '-c default_transaction_read_only=on -c statement_timeout=4000'},
        capture_output=True, text=True,
    )
    require(process.returncode == 0, 'Local read-only database verification failed.')
    return process.stdout.strip()


def baseline():
    tables = ('organizations', 'organization_memberships', 'organization_invitations', 'projects',
              'tasks', 'sprints', 'sprint_history', 'task_activity', 'task_comments', 'notifications',
              'chat_conversations', 'chat_participants', 'chat_messages')
    parts = []
    for table in tables:
        key = 'id' if table == 'organizations' else 'organization_id'
        parts.append(f"""SELECT '{table}',count(*),md5(coalesce(string_agg(row_json, '' ORDER BY row_json),''))
            FROM (SELECT row_to_json(t)::text row_json FROM projectflow.{table} t WHERE {key}
            IN (SELECT id FROM projectflow.organizations WHERE slug IN
            ('pfqa-202611270001-a','pfqa-202611270001-b'))) scoped""")
    parts.append("""SELECT 'identity_mapping',count(*),md5(coalesce(string_agg(
      a.id::text||':'||a.email||':'||a.email_confirmed_at::text||':'||p.full_name, '' ORDER BY a.id),''))
      FROM auth.users a JOIN projectflow.app_users p ON p.id=a.id
      WHERE p.full_name LIKE 'pfqa-202611270001-%' AND a.email_confirmed_at IS NOT NULL""")
    rows = [line.split('|') for line in db(' UNION ALL '.join(parts)).splitlines()]
    snapshot = {table: {'count': int(count), 'checksum': digest} for table,count,digest in rows}
    require(all(snapshot[table]['count'] == expected for table, expected in {
        'identity_mapping':6, 'organizations':2, 'organization_memberships':6,
        'organization_invitations':4, 'projects':3, 'tasks':12, 'sprints':3,
        'chat_conversations':4, 'chat_messages':12}.items()), 'Baseline counts differ from the reviewed fixture evidence.')
    return snapshot


def disposable_counts():
    tables = ('organizations', 'organization_memberships', 'organization_invitations',
              'projects', 'tasks', 'sprints', 'task_comments', 'chat_conversations', 'chat_messages')
    clauses = []
    for table in tables:
        key = 'id' if table == 'organizations' else 'organization_id'
        clauses.append(f"""SELECT '{table}',count(*) FROM projectflow.{table}
          WHERE {key} IN (SELECT id FROM projectflow.organizations
          WHERE slug IN ('{NS}-work','{NS}-sole-owner'))""")
    clauses.append(f"""SELECT 'confirmed_profiles',count(*) FROM auth.users a
      JOIN projectflow.app_users p ON p.id=a.id
      WHERE p.full_name='{NS}-profile-probe' AND a.email_confirmed_at IS NOT NULL""")
    rows = (line.split('|') for line in db(' UNION ALL '.join(clauses)).splitlines())
    actual = {name:int(count) for name,count in rows}
    require(actual == {'organizations':2, 'organization_memberships':6,
                       'organization_invitations':5, 'projects':2, 'tasks':4, 'sprints':2,
                       'task_comments':1, 'chat_conversations':3, 'chat_messages':1,
                       'confirmed_profiles':1}, 'Disposable resource counts differ.')
    return actual


def preflight():
    manifest = json.loads((RUNTIME/'apps-manifest.json').read_text())
    for port, name in ((53000, 'frontend'), (58080, 'backend')):
        pids = subprocess.check_output(['lsof','-tiTCP:'+str(port),'-sTCP:LISTEN'],text=True).splitlines()
        require(len(pids)==1, 'Ambiguous isolated listener.')
        cwd = subprocess.check_output(['lsof','-a','-p',pids[0],'-d','cwd','-Fn'],text=True)
        require(str(Path(manifest['workspace'])/name) in cwd, 'Listener provenance does not match.')
    def inspect(name):
        return json.loads(subprocess.check_output(['docker','inspect',name],text=True))[0]
    for name,port,local_port in [('gateway','8000','58000'),('db','5432','56432'),('mail','8025','58025')]:
        c=inspect('pfchat-local-v1-'+name+'-1')
        require(c['NetworkSettings']['Ports'][port+'/tcp']==[{'HostIp':'127.0.0.1','HostPort':local_port}],
                'Isolated container binding mismatch.')
        if name=='mail':
            require(not c['Config']['Cmd'] and [x['Destination'] for x in c['Mounts']]==['/data']
                    and not any(any(word in x.partition('=')[0] for word in ('RELAY','FORWARD','CONFIG'))
                    for x in c['Config']['Env']), 'Unexpected mail relay or forwarding.')
    a=inspect('pfchat-local-v1-auth-1')
    require(set(a['NetworkSettings']['Networks'])=={'pfchat-local-v1_private'}
            and inspect('pfchat-local-v1_private')['Internal'], 'Auth network is not isolated.')
    require(set(('GOTRUE_SMTP_HOST=mail','GOTRUE_SMTP_PORT=1025','GOTRUE_MAILER_AUTOCONFIRM=false',
                 'GOTRUE_JWT_ISSUER=http://localhost:58000/auth/v1')) <= set(a['Config']['Env']),
            'Local Auth and Mailpit configuration mismatch.')
    require(not any(x.partition('=')[0].startswith(('GOTRUE_HOOK_SEND_EMAIL','GOTRUE_SMTP_EXTERNAL'))
                    and x.partition('=')[2] not in ('','false') for x in a['Config']['Env']),
            'Unexpected Auth email routing override.')
    config=(RUNTIME/'backend.env').read_text().splitlines()
    require({'SUPABASE_JWT_ISSUER=http://localhost:58000/auth/v1','INVITATION_DELIVERY_MODE=development',
             'INVITATION_OUTBOX_WORKER_ENABLED=false'} <= set(config), 'Local issuer or invitation mode mismatch.')
    require(req(APP,'/login')[0]==200 and req(API,'/actuator/health')[:2][0]==200
            and req(API,'/actuator/health')[1].get('status')=='UP'
            and req(API,'/api/v1/users/me')[0]==401 and req(MAIL,'/readyz')[0]==200,
            'Isolated public probes failed.')
    status,keys,_=req(HOST,'/auth/v1/.well-known/jwks.json')
    require(status==200 and any(k.get('alg')=='ES256' for k in keys['keys']), 'Local JWKS failed.')
    require(db("SELECT string_agg(version, ',' ORDER BY installed_rank)||'|'||bool_and(success)::text "
               "FROM projectflow.flyway_schema_history",'migration.env')=='1,2,3,4,5,6,7,8,9,10|true',
            'Flyway history differs.')


def login(account):
    status, data, _ = req(HOST,'/auth/v1/token?grant_type=password','POST',
                          {k:account[k] for k in ('email','password')})
    require(status==200 and data['user']['id']==account['id'] and data['user']['email_confirmed_at'],
            'Expected confirmed fixture authentication did not succeed.')
    token=data['access_token']
    require(api('/api/v1/users/me',token)['id']==account['id'],'Auth subject mismatch.')
    return token


def activate_probe():
    address=NS+'-profile-probe@example.test'
    status, payload, _=req(MAIL,'/api/v1/search?'+urlencode({'query':'to:'+address}))
    require(status==200 and not payload.get('messages'),'Unexpected existing probe mail.')
    account={'email':address,'password':secrets.token_urlsafe(36)+'aA1!'}
    save({'profile-probe':account})
    status,data,_=req(HOST,'/auth/v1/signup?'+urlencode({'redirect_to':APP+'/auth/callback'}),'POST',
                      {k:account[k] for k in ('email','password')})
    require(status in (200,201) and data.get('email')==address and not data.get('email_confirmed_at'),
            f'Profile probe signup mismatch, received HTTP {status}.')
    account['id']=str(UUID(data['id']))
    save({'profile-probe':account})
    status,_,location=req(HOST,mail(address))
    link=urlsplit(location)
    require(status in (302,303) and (link.scheme,link.netloc,link.path)==('http','localhost:53000','/auth/callback')
            and 'error' not in location,'Local Mailpit confirmation did not succeed.')
    token=login(account)
    record('SETUP-AUTH','One new local account confirmed from Mailpit; Auth and backend identity returned HTTP 200.')
    return account,token


def stage(name):
    state['stage']=name
    persist()


def remember(name,row):
    key=str(UUID(row['id']))
    state['records'][name]=key
    persist()
    return key


def execute():
    accounts = json.loads((PRIVATE/'pfqa-202611270001-credentials.json').read_text())
    tokens={alias:login(accounts[alias]) for alias in ('owner-a','admin-a','member-a1','member-a2','member-b')}
    owner,admin,a1,a2,foreign=(tokens[name] for name in ('owner-a','admin-a','member-a1','member-a2','member-b'))
    owner_id=accounts['owner-a']['id']
    a1id=accounts['member-a1']['id']
    a2id=accounts['member-a2']['id']
    admin_id=accounts['admin-a']['id']
    stage('TC-AUTH-002')
    probe,probe_token=activate_probe()
    profile=lambda name:api('/api/v1/users/me',probe_token,'POST',{'fullName':name})
    original=profile(NS+'-profile-probe')
    repeat=profile(NS+'-profile-alternate')
    require(original==repeat==api('/api/v1/users/me/profile',probe_token)
            and original['id']==probe['id'],'Repeated provisioning changed the profile.')
    record('TC-AUTH-002','Repeat create returned original profile; GET preserved first name and subject.')

    stage('TC-ORG-001')
    for key in ('work','sole-owner'):
        slug=NS+'-'+key
        rid=remember(key,api(ORGS,owner,'POST',{'slug':slug,'name':slug},201))
        require(api(f'{ORGS}/{rid}',owner)['membershipRole']=='OWNER','Creator OWNER role differs.')
    org=ORGS+'/'+state['records']['work']
    sole=ORGS+'/'+state['records']['sole-owner']
    record('TC-ORG-001','Two approved disposable organizations created, with Owner A as OWNER.')
    stage('TC-ORG-002')
    api(ORGS,owner,'POST',{'slug':NS+'-work','name':NS+'-duplicate'},409,'SLUG_ALREADY_EXISTS')
    record('TC-ORG-002','Duplicate slug returned HTTP 409 SLUG_ALREADY_EXISTS.')
    stage('TC-ROLE-002')
    api(sole+'/members/'+owner_id,owner,'PATCH',{'role':'MEMBER'},409,'LAST_OWNER')
    require(api(sole,owner)['membershipRole']=='OWNER','Sole owner role changed.')
    record('TC-ROLE-002','Sole-owner demotion returned HTTP 409 LAST_OWNER; OWNER retained.')

    stage('TC-INV-001')
    for account,token,role in ((probe,probe_token,'MEMBER'),(accounts['member-a1'],a1,'MEMBER'),
                                (accounts['member-a2'],a2,'MEMBER'),(accounts['admin-a'],admin,'ADMIN')):
        result=api(org+'/invitations',owner,'POST',{'email':account['email'],'role':role},201)
        link=urlsplit(result['developmentLink'])
        fragment=parse_qs(link.fragment,strict_parsing=True)
        inv=result['invitation']
        require((link.scheme,link.netloc,link.path)==('http','localhost:53000','/invitations/accept')
                and not link.query and set(fragment)=={'token'} and len(fragment['token'])==1
                and inv['email']==account['email'] and inv['role']==role
                and datetime.fromisoformat(inv['expiresAt'])>datetime.now(timezone.utc),
                'Unexpected development link or invitation metadata.')
        out=api('/api/v1/invitations/accept',token,'POST',{'token':fragment['token'][0]})
        require(out['organizationId']==state['records']['work'] and api(org,token)['membershipRole']==role,
                'Invitation receipt or role mismatch.')
    record('TC-INV-001','Four development invitations returned 201 and recipient acceptances returned 200 with correct roles.')
    api(org,foreign,status=404)
    record('TC-SEC-002-subset','Tenant B Member received HTTP 404 for the disposable working organization.')
    stage('TC-INV-002')
    pending={'email':NS+'-pending@example.test','role':'MEMBER'}
    api(org+'/invitations',owner,'POST',pending,201)
    api(org+'/invitations',owner,'POST',pending,409,'INVITATION_PENDING')
    record('TC-INV-002','One pending invitation created; duplicate returned HTTP 409 INVITATION_PENDING.')

    stage('TC-PRJ-001')
    projects=org+'/projects'
    project=projects+'/'+remember('project',api(projects,owner,'POST',{'name':NS+'-functional'},201))
    renamed=NS+'-functional-renamed'
    api(project,owner,'PATCH',{'name':renamed})
    require(api(project,a1)['name']==renamed,'Member cannot see expected renamed project.')
    record('TC-PRJ-001','Project create, rename and Member A1 readback matched.')
    stage('TC-PRJ-002')
    edge=lambda suffix,length:(NS+'-'+suffix).ljust(length,'x')
    valid=edge('project-',150)
    require(api(projects,owner,'POST',{'name':valid},201)['name']==valid,'150-character name was not preserved.')
    api(projects,owner,'POST',{'name':edge('project-',151)},400,'INVALID_INPUT')
    record('TC-PRJ-002','150-character project accepted (201); 151-character project rejected (400).')

    stage('TC-TASK-001')
    tasks=project+'/tasks'
    initial=api(tasks,owner,'POST',{'title':NS+'-default-task'},201)
    task=tasks+'/'+remember('task',initial)
    require(initial['status']=='BACKLOG' and initial['priority']=='MEDIUM','Task default fields differ.')
    require(api(task,owner,'PATCH',{'assigneeId':a1id})['assigneeId']==a1id
            and api(task,a1)['assigneeId']==a1id,'Assigned member mismatch.')
    record('TC-TASK-001','Task defaults were BACKLOG/MEDIUM and Member A1 assignment persisted.')
    stage('TC-TASK-002')
    require(api(task,a1,'PATCH',{'status':'IN_REVIEW'})['status']=='IN_REVIEW'
            and api(task,owner)['status']=='IN_REVIEW','Member status did not persist.')
    record('TC-TASK-002','Assigned Member A1 changed status to IN_REVIEW and owner readback matched.')
    stage('TC-TASK-003')
    title=edge('task-',150)
    require(api(tasks,owner,'POST',{'title':title},201)['title']==title,'150-character task title was not preserved.')
    for invalid in (edge('task-',151),''):
        api(tasks,owner,'POST',{'title':invalid},400,'INVALID_INPUT')
    record('TC-TASK-003','150-character title accepted (201); 151-character and blank titles rejected (400).')

    stage('TC-SPR-001')
    sprints=project+'/sprints'
    planned=[]
    for name in ('first','second'):
        row=api(sprints,owner,'POST',{'name':NS+'-'+name,'startDate':'2026-11-27','endDate':'2026-12-04'},201)
        require(row['status']=='PLANNED','Sprint was not planned at creation.')
        planned.append((str(UUID(row['id'])),sprints+'/'+str(UUID(row['id']))))
    first_id,first=planned[0]
    _,second=planned[1]
    require(api(first+'/start',owner,'POST',{})['status']=='ACTIVE','First sprint failed to start.')
    api(second+'/start',owner,'POST',{},409,'ACTIVE_SPRINT_EXISTS')
    require(api(second,owner)['status']=='PLANNED','Second sprint status changed.')
    record('TC-SPR-001','First sprint ACTIVE; second start returned HTTP 409 and stayed PLANNED.')
    stage('TC-SPR-002')
    require(api(task+'/planning',owner,'PATCH',{'storyPoints':21})['storyPoints']==21,'Expected 21 points.')
    api(task+'/planning',owner,'PATCH',{'storyPoints':22},400)
    require(api(task,owner)['storyPoints']==21,'Rejected points attempt changed state.')
    record('TC-SPR-002','21 accepted; 22 returned HTTP 400; 21 remained on readback.')
    stage('TC-SPR-003')
    paths=[]
    for progression,assignee in [('DONE',None),('IN_PROGRESS',a1id)]:
        body={'title':NS+'-sprint-'+progression,'status':progression}
        if assignee: body['assigneeId']=assignee
        row=api(tasks,owner,'POST',body,201)
        route=tasks+'/'+str(UUID(row['id']))
        require(api(route+'/planning',owner,'PATCH',{'sprintId':first_id})['sprintId']==first_id,
                'Approved sprint task planning did not persist.')
        paths.append(route)
    require(api(first+'/complete',owner,'POST',{'unfinishedAction':'BACKLOG'})['status']=='COMPLETED',
            'Sprint completion did not persist.')
    done, unfinished=(api(route,owner) for route in paths)
    require(done['sprintId']==first_id and done['status']=='DONE' and unfinished['sprintId'] is None
            and unfinished['status']=='IN_PROGRESS' and unfinished['assigneeId']==a1id,
            'Completion did not preserve task disposition or assignment.')
    record('TC-SPR-003','COMPLETED sprint kept DONE task; IN_PROGRESS task moved to backlog with assignment preserved.')

    stage('TC-COL-001')
    comments=task+'/comments'
    comment=api(comments,a1,'POST',{'body':'Disposable QA comment','requestId':str(uuid4())},201)
    comment_id=str(UUID(comment['id']))
    require(any(row['id']==comment_id and row['authorId']==a1id for row in api(comments,a2)['items']),
            'Member A2 cannot read Member A1 comment.')
    new_body='Disposable QA comment edited'
    api(comments+'/'+comment_id,a1,'PATCH',{'body':new_body,'version':comment['version']})
    require(any(row['id']==comment_id and row['body']==new_body for row in api(comments,a2)['items']),
            'Author comment edit did not persist.')
    record('TC-COL-001-subset','Member A2 read Member A1’s comment and then observed the author’s persisted edit.')
    stage('TC-DM-001')
    chats=org+'/chats'
    dm=chats+'/'+remember('dm',api(chats+'/direct',owner,'POST',{'recipientId':a1id},201))
    message=api(dm+'/messages',owner,'POST',{'body':'Disposable QA DM message','requestId':str(uuid4())},201)
    require(any(row['id']==message['id'] and row['senderId']==owner_id for row in api(dm+'/messages',a1))
            and not any(row['id']==dm.rsplit('/',1)[1] for row in api(chats,admin)),
            'DM persistence or participant visibility mismatch.')
    record('TC-DM-001','Member A1 could read the persisted DM; the nonparticipant Admin A list omitted it.')
    stage('TC-CHN-001')
    channel=lambda kind:api(chats+'/channels',owner,'POST',{'name':NS+'-'+kind.lower(),'visibility':kind},201)
    public=remember('public',channel('PUBLIC'))
    private=remember('private',channel('PRIVATE'))
    api(chats+'/'+private+'/members',owner,'POST',{'userId':admin_id},204)
    discover={row['id'] for row in api(chats+'?browse=true',a2)}
    require(public in discover and private not in discover,'Public/private discovery differs.')
    require(api(chats+'/'+public+'/join',a2,'POST',{})['joined'],'Public join did not persist.')
    require({m['id'] for m in api(chats+'/'+public+'/members',owner)}=={owner_id,a2id}
            and {m['id'] for m in api(chats+'/'+private+'/members',owner)}=={owner_id,admin_id},
            'Unexpected channel members.')
    record('TC-CHN-001','Public discover/join and private hiding verified with exact membership readback.')
    stage('TC-NOT-001')
    notifications=org+'/notifications'
    entries=api(notifications,a1)['items']
    assignment=next(row for row in entries if row['taskId']==state['records']['task']
                    and row['kind']=='TASK_ASSIGNED' and row['readAt'] is None)
    before=api(notifications+'/unread-count',a1)['count']
    api(notifications+'/'+str(UUID(assignment['id']))+'/read',a1,'PATCH',None,204)
    after=api(notifications+'/unread-count',a1)['count']
    require(before==after+1 and any(row['id']==assignment['id'] and row['readAt']
                                   for row in api(notifications,a1)['items']),
            'Notification acknowledgement did not persist or unread count differs.')
    record('TC-NOT-001','Task assignment notification read persisted and unread count decreased by one.')


if __name__=='__main__':
    try:
        os.umask(0o077)
        require(len(sys.argv) == 2 and sys.argv[1] in ('--preflight', '--apply-approved', '--verify-baseline'),
                'Use --preflight, --apply-approved, or --verify-baseline.')
        preflight()
        snapshot=baseline()
        if sys.argv[1]=='--preflight':
            print(json.dumps({k:v['count'] for k,v in snapshot.items()}))
            sys.exit(0)
        if sys.argv[1]=='--verify-baseline':
            saved=json.loads(STATE.read_text())
            require(saved.get('baseline_preserved') and snapshot==saved['baseline_before'],
                    'Baseline no longer matches the scoped pre-write snapshot.')
            print('Original fixture scoped snapshot unchanged after regression.')
            print('Disposable counts:', json.dumps(disposable_counts()))
            sys.exit(0)
        require(not STATE.exists() and not SECRETS.exists(), 'Existing disposable state. Refusing replay.')
        require(db(f"SELECT count(*) FROM auth.users WHERE lower(email) LIKE '{NS}-%'")=='0'
                and db(f"SELECT count(*) FROM projectflow.app_users WHERE full_name LIKE '{NS}-%'")=='0'
                and db(f"SELECT count(*) FROM projectflow.organizations WHERE slug LIKE '{NS}-%'")=='0',
                'Disposable namespace is already in use.')
        with STATE.open('x') as marker:
            json.dump(state, marker)
        state['baseline_before']=snapshot
        try:
            execute()
            state['complete']=True
        finally:
            state['baseline_preserved']=baseline()==snapshot
            persist()
            print('Baseline scoped snapshot unchanged:',state['baseline_preserved'],flush=True)
        require(state['baseline_preserved'],'Baseline snapshot changed.')
    except Stop as error:
        sys.exit(str(error))
    except Exception as error:
        sys.exit('Stopped on '+type(error).__name__+'; preserve and review private state.')
