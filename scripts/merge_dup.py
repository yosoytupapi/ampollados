# Une perfiles duplicados del mismo club: mismo primer nombre y apellido, y los nombres de uno contenidos en el otro
import json,glob,re,unicodedata,collections
def slug(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn');return re.sub(r'[^a-z0-9]+','-',s).strip('-')
D='/home/claude/ampollados/public/data/'
AL=json.load(open(D+'alias.json'))
def res(rc,n):
    v=AL.get(rc+'|'+slug(n));return tuple(v) if isinstance(v,list) else (v or n,rc)
P=collections.Counter();raw=collections.defaultdict(set)
for f in glob.glob(D+'*.json'):
    if f.endswith(('index.json','alias.json','moved.json')):continue
    d=json.load(open(f))
    for e in d.get('ev',[]):
        for x in e.get('cr',[]):
            for k,n in enumerate(x.get('rw',[])):
                rc=x['rc'][k] if x.get('rc') and k<len(x['rc']) else x['cl']
                p=res(rc,n);P[p]+=1;raw[p].add(rc+'|'+slug(n))
G=collections.defaultdict(list)
for (nm,cl),c in P.items():
    t=slug(nm).split('-')
    if len(t)>=2:G[(cl,t[0],t[-1])].append((nm,cl))
target={}
for v in G.values():
    if len(v)<2:continue
    v=sorted(v,key=lambda p:(len(slug(p[0]).split('-')),P[p]),reverse=True)
    big=v[0];sb=set(slug(big[0]).split('-'))
    for p in v[1:]:
        if set(slug(p[0]).split('-'))<=sb:target[p]=big
n=0
for k,val in list(AL.items()):
    p=tuple(val) if isinstance(val,list) else (val,k.split('|')[0])
    if p in target:
        b=target[p];AL[k]=b[0] if k.split('|')[0]==b[1] else [b[0],b[1]];n+=1
for p,b in target.items():
    for k in raw[p]:
        if k not in AL:AL[k]=b[0] if k.split('|')[0]==b[1] else [b[0],b[1]];n+=1
for base in (D,'/home/claude/paladas/data/'):json.dump(AL,open(base+'alias.json','w'),ensure_ascii=False,separators=(',',':'))
print('duplicados unidos',len(target),'alias',n)
