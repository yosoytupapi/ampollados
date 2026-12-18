# Repara palabras con el código del club intercalado ("Carlboarsc" -> "Carlos"): quita las letras del código si queda una palabra conocida
import json,glob,collections,itertools,re,sys
D='/home/claude/ampollados/public/data/'
CODES=['barc','cnh','crlm','tbc','cra','rca','csf','cci','nrc','crt','lcr','csba','crha','emrt','cnz','crsf','cnr']
tok=collections.Counter();files=[f for f in glob.glob(D+'*.json') if not f.endswith(('index.json','alias.json','moved.json'))]
for f in files:
    for e in json.load(open(f)).get('ev',[]):
        for x in e['cr']:
            for n in x.get('rw',[]):
                for t in n.split():tok[t]+=1
def fix(t):
    if tok[t]>2 or len(t)<5:return None
    low=t.lower();best=None
    for c in CODES:
        idx=[i for i,ch in enumerate(low)]
        for comb in itertools.combinations(range(len(low)),len(c)):
            if ''.join(low[i] for i in comb)!=c:continue
            r=''.join(t[i] for i in range(len(t)) if i not in comb)
            if not r:continue
            r=r[0].upper()+r[1:]
            for cand in (r,r+'s',r+'o',r+'a'):
                if tok[cand]>=5 and (best is None or tok[cand]>tok[best]):best=cand
    return best
ch=collections.Counter()
for base in (D,'/home/claude/paladas/data/','/home/claude/rcar/out/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','alias.json','moved.json')):continue
        d=json.load(open(f));mod=False
        for e in d.get('ev',[]):
            for x in e.get('cr',[]):
                nw=[]
                for n in x.get('rw',[]):
                    ts=[fix(t) or t for t in n.split()]
                    m=' '.join(ts)
                    if m!=n:ch[(n,m)]+=1;mod=True
                    nw.append(m)
                x['rw']=nw
        if mod:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
for k,v in ch.items():
    if v and k[0]!=k[1]:print(k)
