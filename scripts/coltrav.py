# Parser por columnas (caracteres) de "POSICIONES GENERALES" con celdas truncadas
import pdfplumber,re,sys,collections
sys.path.insert(0,'/home/claude/trav/py')
from oldtrav import CODE,fixname,tsec,TM
def rows_of(chars,tol=6):
    R=[]
    for c in sorted(chars,key=lambda c:(c['top'],c['x0'])):
        if R and abs(R[-1][0]-c['top'])<tol:R[-1][1].append(c)
        else:R.append([c['top'],[c]])
    return R
def txt(cs):
    cs=sorted(cs,key=lambda c:c['x0']);s='';px=None
    for c in cs:
        if px is not None and c['x0']-px>1.5 and not s.endswith(' '):s+=' '
        s+=c['text'];px=c['x1']
    return re.sub(r'\s+',' ',s).strip()
def parse(path):
    rows={};bad=[];b=None
    for pg in pdfplumber.open(path).pages:
        W=pg.extract_words()
        nom=sorted([w for w in W if w['text']=='NOMBRE'],key=lambda w:w['x0'])
        if not nom and b is None:continue
        if not nom or b is not None:ht=0 if not nom else -1
        if b is None:
          ht=nom[0]['top']
          clb=sorted([w for w in W if w['text']=='CLUB' and abs(w['top']-ht)<6 and w['x0']<nom[-1]['x0']+150],key=lambda w:w['x0'])
          nro=[w for w in W if w['text']=='Nº'];tie=[w for w in W if w['text']=='TIEMPO'];pos=[w for w in W if w['text'].startswith('POSICI') and w['top']>ht-30]
          k=len(nom)
          nx=min(nro,key=lambda w:w['x0'])['x0'];tx=min(tie,key=lambda w:w['x0'])['x0'];px=min(pos,key=lambda w:w['x0'])['x0']
          b=[50]
          for i in range(k):b+=[clb[i]['x0']-6,(clb[i]['x0']+30) if i+1<k else nx-6]
          b+=[nx+30,tx-6,px-12]
        for top,cs in rows_of([c for c in pg.chars if c['top']>ht+8 and c['text'].strip()]):
            cols=[[] for _ in range(len(b)+1)]
            for c in cs:
                i=0 if c['x0']<b[0] else max(j+1 for j in range(len(b)) if c['x0']>=b[j])
                cols[i].append(c)
            v=[txt(x) for x in cols]
            m=re.match(r'^([MFX])\s?(\d{2})$',v[0])
            if not m:continue
            names=[];rc=[]
            for i in range(k):
                n=v[1+2*i];c=v[2+2*i].upper().replace('.','')
                if n:names.append(n);rc.append(CODE.get(c))
            try:nr=int(v[1+2*k])
            except:bad.append(v);continue
            clt=v[2+2*k].upper().replace('.','')
            cl=CODE.get(clt) or collections.Counter(x for x in rc if x).most_common(1)[0][0] if any(rc) else CODE.get(clt,'?')
            tm=TM.search(v[3+2*k]);t=tsec(tm[1]) if tm else None
            u=(v[3+2*k]+' '+v[4+2*k]).upper()
            st='' if t is not None else ('No largó' if 'LARG' in u or 'NP' in u or 'N/P' in u else 'Abandonó' if 'ABAND' in u or 'DNF' in u else 'Descalificado' if 'DESC' in u else 'Sin tiempo')
            rows[nr]={'nro':nr,'g':m[1],'c':m[2],'cl':cl,'rw':[fixname(n) for n in names],'raw':names,'rc':[x or cl for x in rc],'cox':'','t':t,'st':st,'pos':None}
    return rows,bad
def repair(rows,full):
    # full: set de nombres crudos "APELLIDO NOMBRE" completos de otras regatas
    byp={}
    for f in full:byp.setdefault(f.split()[0],set()).add(f)
    n=0
    for r in rows.values():
        for i,raw in enumerate(r['raw']):
            if raw in full:continue
            cand=[f for f in byp.get(raw.split()[0],()) if f.startswith(raw) and f!=raw]
            if not cand:
                cand=[f for f in full if f.startswith(raw) and f!=raw]
            if len(set(cand))==1:
                r['raw'][i]=cand[0];r['rw'][i]=fixname(cand[0]);n+=1
    return n
if __name__=='__main__':
    r,b=parse(sys.argv[1]);print(len(r),len(b))
    for x in list(r.values())[:6]:print(x['g'],x['c'],x['cl'],x['raw'],x['rc'],x['t'],x['st'])
from oldtrav import norm
def repair2(rows,fullnames):
    F=[(n,[norm(t) for t in n.replace('.','').split()]) for n in set(fullnames)]
    fixed=0
    for r in rows.values():
        for i,raw in enumerate(r['raw']):
            t=[norm(x) for x in raw.replace('.','').split()]
            if not t:continue
            head,last=t[:-1],t[-1]
            c=[n for n,ft in F if all(h in ft for h in head) and any(f.startswith(last) for f in ft if f not in head) and len(ft)<=len(t)+1]
            c=list(dict.fromkeys(c))
            if len(c)==1 and c[0]!=r['rw'][i]:r['rw'][i]=c[0];fixed+=1
    return fixed
def repair_fixed(rows,fullnames):
    F=[(n,[norm(t) for t in n.replace('.','').split()]) for n in set(fullnames)]
    k=0
    for r in rows.values():
        for i,nm in enumerate(r['rw']):
            t=[norm(x) for x in nm.replace('.','').split()]
            if nm in fullnames or len(t)<2:continue
            c=[]
            for n,ft in F:
                if len(ft)!=len(t) or n==nm:continue
                miss=[j for j in range(len(t)) if t[j] not in ft]
                if len(miss)==1 and any(f.startswith(t[miss[0]]) and f!=t[miss[0]] for f in ft if f not in t):c.append(n)
            c=list(dict.fromkeys(c))
            if len(c)==1:r['rw'][i]=c[0];k+=1
    return k
