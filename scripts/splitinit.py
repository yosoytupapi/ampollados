# Separa nombres de varias personas pegadas con iniciales ("P.Dickson J.Raffo M.Gil Diaz") y los completa si hay un único remero conocido del club
import json,glob,re,collections,unicodedata
def slug(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn');return re.sub(r'[^a-z0-9]+','-',s).strip('-')
D='/home/claude/ampollados/public/data/'
files=[f for f in glob.glob(D+'*.json') if not f.endswith(('index.json','alias.json','moved.json'))]
PAT=re.compile(r'([A-ZÁÉÍÓÚÑ])\.\s?([A-ZÁÉÍÓÚÑ][^.]*?)(?=\s+[A-ZÁÉÍÓÚÑ]\.|$)')
full=collections.defaultdict(collections.Counter)
for f in files:
    for e in json.load(open(f)).get('ev',[]):
        for x in e['cr']:
            for k,n in enumerate(x.get('rw',[])):
                rc=x['rc'][k] if x.get('rc') and k<len(x['rc']) else x['cl']
                if '.' not in n and len(n.split())>=2:full[rc][n]+=1
def resolve(cl,ini,sur):
    s=slug(sur)
    c=[n for n in full[cl] if slug(n).endswith('-'+s) and slug(n)[0]==ini.lower() and len(n.split())>len(sur.split())]
    best={}
    for n in c:best[n]=full[cl][n]
    if len(best)==1:return list(best)[0]
    if best and len({slug(n).split('-')[0] for n in best})==1:
        return max(best,key=lambda n:(best[n],len(n)))
    if best:
        top=sorted(best.items(),key=lambda kv:-kv[1])
        if top[0][1]>=3*top[1][1]:return top[0][0]
    return ini+'. '+sur
tot=0
for base in (D,'/home/claude/paladas/data/','/home/claude/rcar/out/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','alias.json','moved.json')):continue
        d=json.load(open(f));ch=False
        for e in d.get('ev',[]):
            for x in e.get('cr',[]):
                nw=[];rc=[]
                for k,n in enumerate(x.get('rw',[])):
                    r=x['rc'][k] if x.get('rc') and k<len(x['rc']) else x['cl']
                    m=PAT.findall(n)
                    if len(m)>=2 and ''.join(a+'.'+b for a,b in m).replace(' ','')==n.replace(' ',''):
                        for a,b in m:nw.append(resolve(r,a,b.strip()));rc.append(r)
                        ch=True;tot+=1
                    elif re.fullmatch(r'[A-ZÁÉÍÓÚÑ]\. [A-ZÁÉÍÓÚÑ][^.]+',n):
                        v=resolve(r,n[0],n[3:])
                        if v!=n:ch=True;tot+=1
                        nw.append(v);rc.append(r)
                    else:nw.append(n);rc.append(r)
                if ch:
                    x['rw']=nw
                    if x.get('rc'):x['rc']=rc
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('nombres separados',tot)
