# Mapa de URLs de remeros que desaparecieron (por unificación) -> URL nueva. Acumulativo.
import json,os,re,subprocess,unicodedata
D='public/data/'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());return ''.join(c for c in s if unicodedata.category(c)!='Mn')
def slug(s):return re.sub(r'^-|-$','',re.sub(r'[^a-z0-9]+','-',norm(s)))
A=json.load(open(D+'alias.json'))
_m=json.load(open('public/meta.json'));cur={k[8:] for k in _m if k.startswith('remeros/')};meta_n={k[8:]:v['o']['n'] for k,v in _m.items() if k.startswith('remeros/') and v.get('o')}
old=json.loads(subprocess.run(['git','show','HEAD:public/meta.json'],capture_output=True,text=True).stdout)
oldids={k[8:]:v['o']['n'] for k,v in old.items() if k.startswith('remeros/') and v.get('o')}
M=json.load(open('public/moved.json')) if os.path.exists('public/moved.json') else {}
n=0
for i,name in oldids.items():
    if i in cur:continue
    cl=i[len(slug(name))+1:]
    v=A.get(cl+'|'+slug(name))
    if isinstance(v,list):new=slug(v[0])+'-'+v[1]
    elif v:new=slug(v)+'-'+cl
    else:continue
    if new in cur:M[i]=new;n+=1
OA=json.loads(subprocess.run(['git','show','HEAD:public/data/alias.json'],capture_output=True,text=True).stdout)
def fin(AL,cl,raw):
    v=AL.get(cl+'|'+slug(raw))
    if isinstance(v,list):return slug(v[0])+'-'+v[1]
    return slug(v or raw)+'-'+cl
ix=json.load(open(D+'index.json'))
for rid in ix['regatas']:
    r=json.load(open(D+rid+'.json'))
    for e in r['ev']:
        for x in e['cr']:
            rcs=x.get('rc') or []
            for k,nm in enumerate(list(x.get('rw',[]))+([x['cox']] if x.get('cox') else [])):
                rc=(rcs[k] if k<len(rcs) and rcs[k] else None) or x['cl']
                o=fin(OA,rc,nm)
                if o in oldids and o not in cur and o not in M:
                    nw=fin(A,rc,nm)
                    if nw in cur:M[o]=nw;n+=1
import sys;sys.path.insert(0,'/home/claude/dedup')
exec(open('/home/claude/dedup/cleannames.py').read().split('tot=0')[0])
bycl={}
for c in cur:
    m_=meta_n.get(c)
    if m_:bycl.setdefault(c[len(slug(m_))+1:],[]).append(c)
for i,name in oldids.items():
    if i in cur or i in M:continue
    cl=i[len(slug(name))+1:];cn,_=fix(name)
    CM={'etrt':'tupa','csba':'csdba','crm':'crmer','lcr':'crl','crcdia':'crcon','crpl':'crlp','escnaval':'enm','etr':'raggio','n2124':'cn2124','cslv':'csalv','crcol':'colonia'}
    if cl in CM:cl=CM[cl]
    for cand in (fin(A,cl,cn),slug(cn)+'-'+cl):
        if cand in cur:M[i]=cand;n+=1;break
    else:
        t=set(slug(cn).split('-'))
        c2=[c for c in bycl.get(cl,[]) if set(slug(meta_n[c]).split('-'))>=t and len(t)>=2]
        if len(c2)==1:M[i]=c2[0];n+=1
# resolver cadenas y limpiar destinos que ya no existen
for k in list(M):
    t=M[k];seen=set()
    while t in M and t not in seen:seen.add(t);t=M[t]
    if t in cur:M[k]=t
    else:M.pop(k)
json.dump(M,open('public/moved.json','w'),separators=(',',':'))
print('redirecciones nuevas',n,'total',len(M),'sin destino',len([i for i in oldids if i not in cur and i not in M]))
