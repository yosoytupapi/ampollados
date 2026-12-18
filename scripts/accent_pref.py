# Prefiere la grafía con tildes cuando hay variantes del mismo nombre (mismo slug)
import json,glob,re,unicodedata,collections
def slug(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn');return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def acc(s):return sum(1 for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)=='Mn')
D='/home/claude/ampollados/public/data/'
sp=collections.defaultdict(collections.Counter);keys=collections.defaultdict(collections.Counter)
for f in glob.glob(D+'*.json'):
    if f.endswith(('index.json','alias.json','moved.json')):continue
    d=json.load(open(f))
    for e in d.get('ev',[]):
        for x in e.get('cr',[]):
            for k,n in enumerate(x.get('rw',[])):
                rc=x['rc'][k] if x.get('rc') and k<len(x['rc']) else x['cl']
                sp[slug(n)][n]+=1;keys[rc+'|'+slug(n)][n]+=1
def best(n):
    c=sp.get(slug(n))
    if not c:return n
    cand=[s for s in c if acc(s)>acc(n) and s.split()[0][0].isupper() and len(s.split())==len(n.split())]
    if not cand:return n
    return max(cand,key=lambda s:(c[s],acc(s)))
A=json.load(open(D+'alias.json'));ch=0
for k,v in list(A.items()):
    if isinstance(v,list):
        b=best(v[0])
        if b!=v[0]:A[k]=[b,v[1]];ch+=1
    else:
        b=best(v)
        if b!=v:A[k]=b;ch+=1
for k,c in keys.items():
    if k in A:continue
    n=c.most_common(1)[0][0];b=best(n)
    if b!=n:A[k]=b;ch+=1
for base in (D,'/home/claude/paladas/data/'):json.dump(A,open(base+'alias.json','w'),ensure_ascii=False,separators=(',',':'))
print('tildes',ch)
