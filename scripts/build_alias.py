import json,collections,unicodedata,re
D=json.load(open('/home/claude/dedup/occ.json'))['occ']
P=json.load(open('/home/claude/dedup/pairs.json'))
info={(cl,n):{'c':c,'raw':raw} for cl,n,c,raw,g in D}
BLOCK=[{'lucila','lucia'},{'edgardo','eduardo'},{'roberto','norberto'},{'maria','marina'},{'ariadna','ariana'},{'rosana','roxana'},{'eric','erica'},{'amelia','amalia'},{'oliva','olivia'}]
ok=[]
for cl,a,b,r in P:
    if r.startswith('tipeo:'):
        x,y=r[6:].split('/')
        if {x,y} in BLOCK:continue
    ok.append((cl,a,b,r))
# ambiguity: short name subset of several longs that are not linked between themselves
link=collections.defaultdict(set)
for cl,a,b,r in ok: link[(cl,a)].add((cl,b));link[(cl,b)].add((cl,a))
bad=set()
for cl,a,b,r in ok:
    if not r.startswith('segundo'):continue
    s,l=(a,b) if len(a.split())<len(b.split()) else (b,a)
    longs=[k for k in link[(cl,s)] if len(k[1].split())>len(s.split())]
    for i in range(len(longs)):
        for j in range(i+1,len(longs)):
            if longs[j] not in link[longs[i]]:bad.add((cl,s))
par={}
def f(k):
    while par.get(k,k)!=k:k=par[k]
    return k
for cl,a,b,r in ok:
    if r.startswith('segundo') and ((cl,a) in bad or (cl,b) in bad):continue
    A,B=f((cl,a)),f((cl,b))
    if A!=B:par[A]=B
groups=collections.defaultdict(list)
for k in info: groups[f(k)].append(k)
def acc(s):return sum(1 for ch in unicodedata.normalize('NFD',s) if unicodedata.category(ch)=='Mn')
def junk(s):return bool(re.search(r'\d',s)) or any(len(t)<=3 and t.lower() not in ('de','del','la','los','las','da','di','van','dos','mc','paz','luz','ana','eva','ian','leo','ivo','max','sol','pia','teo','noe','ema','tom','gil','rey','ruiz','lea','ali','guo','lin','sun','paez') for t in s.split())
firstc=collections.Counter();lastc=collections.Counter()
for (cl,n),v in info.items():
    t=n.split()
    if len(t)>=2:firstc[t[0]]+=1;lastc[t[-1]]+=1
def given(n):
    t=re.sub(r'[^a-z ]','',''.join(c for c in unicodedata.normalize('NFD',n.lower()) if unicodedata.category(c)!='Mn')).split()
    return firstc[t[0]]>lastc[t[0]] if t else False
alias={};rev=[]
for g,ks in groups.items():
    if len(ks)<2:continue
    cl=ks[0][0]
    raws=collections.Counter()
    for k in ks:
        for n,c in info[k]['raw'].items():raws[n]+=c
    def score(n):
        t=n.split();capfirst=t[0][:1].isupper()
        return (not junk(n), given(n), len(t), raws[n], capfirst, acc(n))
    best=max(raws,key=score)
    for n in raws:
        k=cl+'|'+re.sub(r'[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',n.lower()) if unicodedata.category(c)!='Mn')).strip('-')
        if n!=best: alias[k]=best
    rev.append((cl,best,sorted(set(raws)-{best}),sum(raws.values())))
print('grupos unificados',len(rev),'variantes',len(alias),'ambiguos salteados',len(bad))
json.dump(alias,open('/home/claude/paladas/data/alias.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(rev,open('/home/claude/dedup/review.json','w'),ensure_ascii=False)
for cl,b,o,n in rev[:25]:print(cl,'|',b,'<=',o)
print('AMBIG',sorted(bad)[:20])
# nombres sueltos escritos "Apellido Nombre"
flip=0;samples=[]
grouped={k for g,ks in groups.items() if len(ks)>1 for k in ks}
for (cl,n),v in info.items():
    if (cl,n) in grouped:continue
    t=n.split()
    if len(t)!=2:continue
    if firstc[t[0]]<=1 and firstc[t[1]]>=3 and lastc[t[1]]<=1:
        raw=max(v['raw'],key=v['raw'].get);rt=raw.split()
        if len(rt)!=2:continue
        k=cl+'|'+n.replace(' ','-');alias[k]=rt[1]+' '+rt[0];flip+=1;samples.append(raw+' -> '+alias[k])
json.dump(alias,open('/home/claude/paladas/data/alias.json','w'),ensure_ascii=False,separators=(',',':'))
print('dados vuelta',flip,samples[:15])
# limpieza general: puntos sueltos, mayúsculas
P={'de','del','la','las','los','y','da','di','do','dos','van','von'}
def clean(n):
    n=re.sub(r'[.,;]+',' ',n);n=re.sub(r'\s+',' ',n).strip()
    out=[]
    for i,t in enumerate(n.split()):
        if t.islower() or (t.isupper() and len(t)>2):
            t=t.lower();t=t if (i and t in P) else t[:1].upper()+t[1:]
        out.append(t)
    return ' '.join(out)
def key(cl,n):return cl+'|'+re.sub(r'[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',n.lower()) if unicodedata.category(c)!='Mn')).strip('-')
nc=0
for (cl,n),v in info.items():
    for raw in v['raw']:
        k=key(cl,raw);target=alias.get(k,raw);c=clean(target)
        if c!=raw: alias[k]=c;nc+=1
# also canonical targets themselves need cleaning (already covered via mapping values)
alias={k:clean(v) for k,v in alias.items()}
json.dump(alias,open('/home/claude/paladas/data/alias.json','w'),ensure_ascii=False,separators=(',',':'))
print('total alias',len(alias),'limpiezas',nc)
# ---- mismo remero anotado en dos clubes ----
CODES={v['s'].lower() for v in json.load(open('/home/claude/paladas/data/index.json'))['clubes'].values()}|set(json.load(open('/home/claude/paladas/data/index.json'))['clubes'])
def clean2(n):
    t=[w for w in clean(n).split() if not re.fullmatch(r'\d+',w) and w.lower() not in CODES]
    return ' '.join(t) if len(t)>=2 else clean(n)
alias={k:clean2(v) for k,v in alias.items()}
for (cl,n),v in info.items():
    for raw in v['raw']:
        k=key(cl,raw)
        if k not in alias and clean2(raw)!=raw: alias[k]=clean2(raw)
final=collections.defaultdict(lambda:collections.Counter())  # canonical norm name -> club -> count
canon_of={}
for (cl,n),v in info.items():
    for raw,c in v['raw'].items():
        cn=alias.get(key(cl,raw),raw);nn=key('',cn)[1:]
        final[nn][cl]+=c;canon_of[(cl,raw)]=cn
_C=json.load(open('/home/claude/paladas/data/index.json'))['clubes'];FOR={k for k,v in _C.items() if (v.get('ext') or v.get('pais')) and k!='arg'}
lastn=collections.Counter(nn.split('-')[-1] for nn in final)
moved=0;ex=[]
for nn,clubs in final.items():
    real=[c for c in clubs if c!='arg' and c not in FOR]
    if len(clubs)<2 or not real:continue
    toks=nn.split('-')
    if len(toks)<2:continue
    rare=len(toks)>=3 or lastn[toks[-1]]<=2
    if not rare and 'arg' not in clubs:continue
    main=max(real,key=lambda c:clubs[c])
    for (cl,raw),cn in canon_of.items():
        if cl!=main and cl not in FOR and key('',cn)[1:]==nn:
            alias[key(cl,raw)]=[cn,main];moved+=1
            if len(ex)<12:ex.append(cn+': '+cl+' -> '+main)
json.dump(alias,open('/home/claude/paladas/data/alias.json','w'),ensure_ascii=False,separators=(',',':'))
print('cruzados de club',moved,ex)
