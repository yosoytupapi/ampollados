import json,glob,re,unicodedata,collections
def nz(s):return re.sub(r'[^a-z ]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower().replace("'",'')).strip()
D='/home/claude/ampollados/public/data/'
POOL=collections.defaultdict(lambda:collections.Counter())  # (club,g) -> name -> weight
for f in glob.glob(D+'*.json'):
    y=re.search(r'(20\d\d)',f)
    if not y or f.endswith(('index.json','alias.json')):continue
    y=int(y.group(1))
    if not 2016<=y<=2018:continue
    for e in json.load(open(f)).get('ev',[]):
        for x in e['cr']:
            for i,r in enumerate(x['rw']):
                cl=x['rc'][i] if x.get('rc') and i<len(x['rc']) else x['cl']
                POOL[(cl,e['g'])][r]+=3 if y==2017 else 1
SEATS={'1x':1,'2x':2,'2-':2,'4x':4,'4-':4,'4+':4,'8+':8}
def find(cl,g,sur):
    s=nz(sur);c=[]
    for gg in ([g] if g!='X' else ['M','F']):
        for n,w in POOL[(cl,gg)].items():
            nn=nz(n)
            if len(nn.split())>=2 and (nn.endswith(' '+s)):c.append((n,w))
    # dedupe by normalized
    d={}
    for n,w in c:d[nz(n)]=max(d.get(nz(n),(n,0)),(n,w),key=lambda t:t[1])
    return sorted(d.values(),key=lambda t:-t[1])
EV=[];cur=None;amb=[]
for ln in open('tr.txt',encoding='utf8'):
    ln=ln.strip()
    if not ln:continue
    if ln.startswith('#'):
        p=ln[1:].split('|');cur={'n':int(p[0]),'desc':p[1],'b':p[2],'c':p[3],'g':p[4],'x':p[5] if len(p)>5 else '','cr':[]};EV.append(cur);continue
    cl,pl,ns=ln.split('|');ns=ns.split('/')
    cox=None
    if cur['b'].endswith('+') and len(ns)>SEATS[cur['b']]:cox=ns[SEATS[cur['b']]]
    ns=ns[:SEATS[cur['b']]]
    rw=[]
    for s in ns:
        c=find(cl,cur['g'],s)
        if len(c)==1 or (len(c)>1 and c[0][1]>=3*c[1][1]):rw.append(c[0][0])
        else:rw.append('??'+s);amb.append((cur['n'],cl,cur['g'],s,c[:4]))
    if cox:
        c=find(cl,'M',cox)+find(cl,'F',cox)
        cox=c[0][0] if len(c)==1 else '??'+cox
    cur['cr'].append({'cl':cl,'p':int(pl),'rw':rw,**({'cox':cox} if cox else {})})
json.dump(EV,open('ev_res.json','w'),ensure_ascii=False,indent=0)
for a in amb:print(a)
print(len(amb),'ambiguos de',sum(len(x['rw']) for e in EV for x in e['cr']))
