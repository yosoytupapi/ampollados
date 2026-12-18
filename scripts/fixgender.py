# Corrige el género de pruebas (no travesías) cuando casi todos sus remeros compiten del otro género en el resto de sus regatas
import json,glob,re,unicodedata,collections,sys
def slug(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn');return re.sub(r'[^a-z0-9]+','-',s).strip('-')
D='/home/claude/ampollados/public/data/'
AL=json.load(open(D+'alias.json'))
files=[f for f in glob.glob(D+'*.json') if not f.endswith(('index.json','alias.json','moved.json'))]
G=collections.defaultdict(collections.Counter);DATA={}
def pid(rc,n):
    v=AL.get(rc+'|'+slug(n));return tuple(v) if isinstance(v,list) else (v or n,rc)
for f in files:
    d=json.load(open(f));DATA[f]=d
    for i,e in enumerate(d.get('ev',[])):
        if e.get('g') not in('M','F'):continue
        for x in e['cr']:
            for k,n in enumerate(x.get('rw',[])):
                rc=x['rc'][k] if x.get('rc') and k<len(x['rc']) else x['cl']
                G[pid(rc,n)][(e['g'],f,i)]+=1
ch=[]
for f,d in DATA.items():
    if d.get('k')=='Travesía':continue
    mod=False
    for i,e in enumerate(d.get('ev',[])):
        g=e.get('g')
        if g not in('M','F'):continue
        o='F' if g=='M' else 'M';votes=[0,0];n=0
        for x in e['cr']:
            for k,nm in enumerate(x.get('rw',[])):
                rc=x['rc'][k] if x.get('rc') and k<len(x['rc']) else x['cl']
                c=collections.Counter()
                for (gg,ff,ii),v in G[pid(rc,nm)].items():
                    if (ff,ii)!=(f,i):c[gg]+=v
                if sum(c.values())<3:continue
                n+=1
                if c[o]>=3*max(1,c[g]):votes[1]+=1
                elif c[g]>=c[o]:votes[0]+=1
        if n>=2 and votes[1]>=0.8*n:
            e['g']=o;mod=True;ch.append((d['id'],e.get('n'),e.get('b'),e.get('c'),g,'->',o,votes,n))
    if mod:
        for base in (D,'/home/claude/paladas/data/'):json.dump(d,open(base+f.split('/')[-1],'w'),ensure_ascii=False,separators=(',',':'))
print('pruebas con genero corregido',len(ch))
if '-v' in sys.argv:
    for c in ch:print(c)
