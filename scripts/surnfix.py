# Asigna apariciones de "apellido solo" al remero con nombre completo, prueba por prueba (sexo, edad, año, club, compañeros).
import json,collections,sys,glob
sys.argv=['x'];exec(open('/home/claude/dedup/cands.py').read().split("if __name__")[0])
FORC={k for k,v in ix['clubes'].items() if v.get('ext') or (v.get('pais') and k!='arg')}
def ids_of(x):
    rcs=x.get('rc') or [];out=[]
    for k,n in enumerate(x.get('rw',[])):
        rc=(rcs[k] if k<len(rcs) and rcs[k] else None) or x['cl'];v=AL.get(rc+'|'+slug(n));fn=n
        if isinstance(v,list):rc=v[1];fn=v[0]
        elif v:fn=v
        out.append((slug(fn)+'-'+rc,rc,n))
    return out
YC=collections.defaultdict(set);EVM=collections.defaultdict(set);MY=collections.defaultdict(lambda:collections.defaultdict(set))
for rid in ix['regatas']:
    r=json.load(open(D+rid+'.json'));y=r['d'][:4]
    for e in r['ev']:
        for x in e['cr']:
            if x.get('np'):continue
            L=ids_of(x)
            for i,_,_ in L:
                YC[i].add((y,e.get('c')));EVM[(rid,e['n'])].add(i)
                for j,_,_ in L:
                    if j!=i:MY[i][y].add(j)
bysur=collections.defaultdict(list)
for j,d in P.items():
    t=toks(d['n'])
    if len(t)>=2 and d['cl'] not in FORC:
        bysur[t[-1]].append(j)
        if len(t)>=4:bysur[t[-2]].append(j)
changes=collections.defaultdict(list);stat=collections.Counter()
for rid in ix['regatas']:
    r=json.load(open(D+rid+'.json'));y=r['d'][:4];yy=int(y)
    for ei,e in enumerate(r['ev']):
        for xi,x in enumerate(e['cr']):
            if x.get('np'):continue
            L=ids_of(x)
            for k,(i,rc,raw) in enumerate(L):
                t=toks(P[i]['n']) if i in P else toks(raw)
                if len(t)!=1 or len(t[0])<3 or rc in FORC:continue
                stat['apariciones']+=1
                ar=AGE(e.get('c'),r['k']);lo,hi=(yy-ar[1]-1,yy-ar[0]+1) if ar else (-9999,9999)
                mates={j for j,_,_ in L if j!=i}
                best=[]
                for j in bysur.get(t[0],[]):
                    d=P[j]
                    if e.get('g') in ('M','F') and e['g'] not in d['g']:continue
                    if not d['g']:continue
                    if max(lo,d['b'][0])>min(hi,d['b'][1]):continue
                    if j in EVM[(rid,e['n'])]:continue
                    same=d['cl']==rc
                    act=any(yc[0]==y for yc in YC[j]);cat=(y,e.get('c')) in YC[j]
                    near=any(abs(int(yc[0])-yy)<=2 for yc in YC[j])
                    m=len(mates&MY[j].get(y,set()))+len(mates&set().union(*MY[j].values())) if MY[j] else 0
                    if not same and not (act and (cat or m)):continue
                    if same and not near and not m:continue
                    sc=(3 if same else 0)+(2 if act else 0)+(2 if cat else 0)+3*min(m,2)
                    best.append((sc,j))
                best.sort(reverse=True)
                if not best:stat['sin candidato']+=1;continue
                if len(best)>1 and best[0][0]-best[1][0]<3:stat['ambiguo']+=1;continue
                j=best[0][1];changes[rid].append((ei,xi,k,raw,P[j]['n'],P[j]['cl']));stat['asignado']+=1
print(dict(stat))
json.dump(changes,open('/home/claude/dedup/surnfix_changes.json','w'),ensure_ascii=False)
if '--apply' in sys.argv[1:] or __import__('os').environ.get('APPLY'):
    for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
        for rid,ch in changes.items():
            f=base+rid+'.json';r=json.load(open(f))
            for ei,xi,k,raw,nn,ncl in ch:
                x=r['ev'][ei]['cr'][xi]
                if k<len(x['rw']) and x['rw'][k]==raw:
                    x['rw'][k]=nn
                    if ncl!=x['cl']:
                        rc=x.get('rc') or [x['cl']]*len(x['rw']);rc=rc+[x['cl']]*(len(x['rw'])-len(rc));rc[k]=ncl;x['rc']=rc
            json.dump(r,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    print('aplicado')
