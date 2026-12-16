# Fusiona duplicados detectados por cands.py (errores, espacios, orden, doble nombre, apellido solo, otro club)
import json,re,collections,sys
sys.argv=['x'];exec(open('/home/claude/dedup/cands.py').read().split("if __name__")[0])
out=run()
NOM=set(map(tuple,json.load(open('/home/claude/dedup/nomerge.json')))) if __import__('os').path.exists('/home/claude/dedup/nomerge.json') else set()
def strict_double(A,B):
    a,b=toks(A['n']),toks(B['n']);s,l=(a,b) if len(a)<len(b) else (b,a)
    return all(any(lev(t,u)<=1 for u in l) for t in s)
COMUNES=set('gonzalez perez fernandez rodriguez martinez gomez lopez garcia sanchez diaz alvarez romero sosa torres ruiz ramirez flores acosta benitez medina suarez herrera aguirre gimenez martin castro rojas molina silva ramos vazquez sanchez morales ortiz nunez dominguez cabrera rios ferreyra luna juarez ponce godoy correa vera peralta quiroga ojeda blanco navarro paz mendez campos'.split())
edges=[];link=collections.defaultdict(set)
for r,i,j in out:
    if (i,j) in NOM or (j,i) in NOM:continue
    A,B=P[i],P[j]
    if r=='doble nombre' and not strict_double(A,B):continue
    if r=='otro club doble nombre':
        a,b=toks(A['n']),toks(B['n'])
        if not strict_double(A,B) or a[0]!=b[0] or a[-1]!=b[-1] or a[-1] in COMUNES:continue
    edges.append((r,i,j));link[i].add(j);link[j].add(i)
# ambiguity: a short/ surname-only id linked (by doble nombre/apellido) to 2+ longer ids not linked between themselves
amb=set()
for i in P:
    longs=[j for j in link[i] if len(toks(P[j]['n']))>len(toks(P[i]['n']))]
    longs=list({toks(P[j]['n']).__str__():j for j in longs}.values()) if False else longs
    for a in range(len(longs)):
        for b in range(a+1,len(longs)):
            if longs[b] not in link[longs[a]] and toks(P[longs[a]]['n'])!=toks(P[longs[b]]['n']):amb.add(i)
par={}
def f(k):
    while par.get(k,k)!=k:k=par[k]
    return k
used=collections.Counter()
for r,i,j in edges:
    if r in ('doble nombre','apellido solo','otro club doble nombre') and (i in amb or j in amb):continue
    a,b=f(i),f(j)
    if a!=b:par[a]=b;used[r]+=1
G=collections.defaultdict(list)
for i in P:G[f(i)].append(i)
def score(i):
    n=P[i]['n'];t=toks(n)
    clean=bool(re.match(r"^[A-ZÁÉÍÓÚÑ][^A-Z]*( [A-ZÁÉÍÓÚÑ'][^ ]*)*$",n)) and not re.search(r'[^A-Za-zÁÉÍÓÚÑáéíóúñüÜ\' .´-]',n)
    acc=bool(re.search('[áéíóúñ]',n))
    clean=clean and all(len(x)>1 for x in n.split())
    return (len(t)>=2, clean, len(t) if len(t)<=4 else 4, P[i]['c'], acc)
add={};nm=0;log=[]
clubtop=lambda L:collections.Counter({P[i]['cl']:0 for i in L}) 
for g,L in G.items():
    if len(L)<2:continue
    # name: best score; club: club with most appearances
    cc=collections.Counter()
    for i in L:cc[P[i]['cl']]+=P[i]['c']
    tc=cc.most_common(1)[0][0]
    best=max(L,key=score);tn=P[best]['n']
    # orden: if chosen name looks "Apellido Nombre" and another variant has the reverse with more uses, prefer most used among same token set
    same=[i for i in L if sorted(toks(P[i]['n']))==sorted(toks(tn))]
    tn=P[max(same,key=lambda i:(P[i]['c'],score(i)))]['n']
    log.append((tn,tc,[(P[i]['n'],P[i]['cl'],P[i]['c']) for i in L]))
    for i in L:
        for (rc,raw),k in P[i]['raw'].items():
            add[rc+'|'+slug(raw)]=tn if rc==tc else [tn,tc];nm+=1
for b in BASES if 'BASES' in dir() else ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
    a=json.load(open(b+'alias.json'));a.update(add);json.dump(a,open(b+'alias.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(log,open('/home/claude/dedup/merge3_log.json','w'),ensure_ascii=False,indent=0)
print('grupos fusionados',len(log),'uniones',dict(used),'alias',len(add))
