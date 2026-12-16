# Unifica remeros duplicados: (1) mismo nombre completo en distintos clubes, (2) solo apellido -> nombre completo del mismo club.
import json,re,collections,unicodedata,sys
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if unicodedata.category(c)!='Mn');return s
def slug(s):return re.sub(r'^-|-$','',re.sub(r'[^a-z0-9]+','-',norm(s)))
occ=json.load(open('/home/claude/dedup/occ.json'))['occ']
BASES=('/home/claude/ampollados/public/data/','/home/claude/paladas/data/')
A=json.load(open(BASES[0]+'alias.json'))
NOMERGE=set(json.load(open('/home/claude/dedup/nomerge.json'))) if __import__('os').path.exists('/home/claude/dedup/nomerge.json') else set()
def final(cl,raw):
    v=A.get(cl+'|'+slug(raw))
    if isinstance(v,list):return v[1],v[0]
    return cl,(v or raw)
# identidades finales con sus variantes crudas
ids=collections.defaultdict(lambda:{'c':0,'g':set(),'raw':set()})
for cl,n,c,raw,g in occ:
    for r,k in raw.items():
        fc,fn=final(cl,r);d=ids[(fc,fn)];d['c']+=k;d['g']|=set(g);d['raw'].add((cl,r))
key=lambda n:' '.join(norm(n).replace('-',' ').split())
target={}
# (1) mismo nombre en varios clubes
by=collections.defaultdict(list)
for (cl,n),d in ids.items():
    if len(n.split())>=2:by[key(n)].append((cl,n,d))
log=[]
for k,L in by.items():
    if len(L)<2 or k in NOMERGE:continue
    L.sort(key=lambda x:-x[2]['c']);top=L[0]
    for cl,n,d in L[1:]:
        if d['g'] and top[2]['g'] and not (d['g']&top[2]['g']) and not ({'X'}&(d['g']|top[2]['g'])):continue
        ntok=len(k.split())
        if ntok>=3 or d['c']<=3 or d['c']*3<=top[2]['c']:
            target[(cl,n)]=(top[0],top[1]);log.append(('club',n,cl,'->',top[0],d['c'],top[2]['c']))
# (2) solo apellido -> nombre completo unico del mismo club y genero compatible
full=collections.defaultdict(list)
for (cl,n),d in ids.items():
    t=key(n).split()
    if len(t)>=2:
        for i in range(1,len(t)):full[(cl,' '.join(t[i:]))].append((cl,n,d))
for (cl,n),d in ([] if True else ids.items()):
    t=key(n)
    if len(t.split())!=1 or len(t)<4:continue
    c=[x for x in full.get((cl,t),[]) if (not d['g'] or not x[2]['g'] or d['g']&x[2]['g'] or 'X' in d['g']|x[2]['g'])]
    c=[x for x in c if (x[0],x[1]) not in target]
    if len(c)==1:
        target[(cl,n)]=(c[0][0],c[0][1]);log.append(('apellido',n,cl,'->',c[0][1],d['c'],c[0][2]['c']))
# escribir alias
add={}
for (cl,n),(tc,tn) in target.items():
    for rc,r in ids[(cl,n)]['raw']:
        add[rc+'|'+slug(r)]=tn if rc==tc else [tn,tc]
# redirigir alias existentes que apuntaban a identidades fusionadas
for b in BASES:
    a=json.load(open(b+'alias.json'))
    for k,v in list(a.items()):
        fc,fn=(v[1],v[0]) if isinstance(v,list) else (k.split('|')[0],v)
        if (fc,fn) in target:
            tc,tn=target[(fc,fn)];a[k]=tn if k.split('|')[0]==tc else [tn,tc]
    a.update(add);json.dump(a,open(b+'alias.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(log,open('/home/claude/dedup/merge2_log.json','w'),ensure_ascii=False,indent=0)
print('fusiones',len(target),'por club',sum(1 for l in log if l[0]=='club'),'por apellido',sum(1 for l in log if l[0]=='apellido'),'alias',len(add))
