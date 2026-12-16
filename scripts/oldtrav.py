# Parser del formato viejo de travesías CIRT (2017-2019): CAT | NOMBRE CLUB x2/3 | Nº BOTE | CLUB | TIEMPO | POSICION
import re,json,subprocess,sys,collections,unicodedata
sys.path.insert(0,'/home/claude/r26/py')
from trav import CLUBS
I=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
CODE={}
for k,v in I.items():
    if v.get('ext') or v.get('pais'):continue
    CODE.setdefault(v['s'].upper(),k)
for k in CLUBS:CODE[k.upper()]=k
CODE.update({'CSBA':'csdba','LCR':'crl','CRL':'crl','CRE':'cre','CSF':'csf','CNSI':'cnsi','CRSN':'crsn','EMRT':'emrt','MT':'emrt','CRAM':'cra','CRAMERICA':'cra','CRTEUTONIA':'crt','CRMER':'crmer','CRM':'crmer'})
CODES=sorted(CODE,key=len,reverse=True)
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
# nombres de pila conocidos (primer token de nombres completos ya cargados)
GN=collections.Counter()
for k in json.load(open('/home/claude/ampollados/public/meta.json')):
    pass
def load_gn():
    m=json.load(open('/home/claude/ampollados/public/meta.json'))
    for k,v in m.items():
        if k.startswith('remeros/') and v.get('o'):
            t=v['o']['n'].split()
            if len(t)>=2:GN[norm(t[0])]+=1;
            if len(t)>=3:GN[norm(t[1])]+=0.3
load_gn()
def nice(w):return '-'.join(p[:1].upper()+p[1:].lower() for p in w.split('-'))
def fixname(s):
    s=re.sub(r'\.$','',s.strip())
    t=[x for x in s.split() if x]
    ini=[x for x in t if len(x.rstrip('.'))==1];t=[x for x in t if len(x.rstrip('.'))>1]
    if not t:return ''
    # mover nombres de pila al principio: desde el final, tokens que sean nombres conocidos
    k=len(t)
    while k>1 and GN.get(norm(t[k-1]).rstrip('.'),0)>=2:k-=1
    if k==len(t) and len(t)>=2:k=len(t)-1  # por defecto: último token = nombre
    out=t[k:]+[x if x.endswith('.') else x+'.' for x in ini]+t[:k]
    return ' '.join(nice(w) for w in out)
TM=re.compile(r'(\d{1,2}:\d{2}:\d{2}(?:[.,]\d+)?)')
def split_crew(mid):
    toks=mid.split();names=[];cur=[]
    for w in toks:
        W=w.upper()
        if W in CODE:
            names.append((' '.join(cur),CODE[W]));cur=[];continue
        hit=[c for c in CODES if W.endswith(c) and len(W)>len(c)+1 and c not in ('CR',)]
        if hit and len(hit[0])>=3:
            cur.append(w[:-len(hit[0])]);names.append((' '.join(cur),CODE[hit[0]]));cur=[];continue
        cur.append(w)
    if cur:names.append((' '.join(cur),None))
    return [(n,c) for n,c in names if n.strip()]
def tsec(s):
    h,m,x=s.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(x)
def parse(path):
    txt=subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout
    L=txt.split('\n');rows={};bad=[];i=0
    while i<len(L):
        l=L[i]
        m=re.match(r'^\s*([MFX])\s?(\d{2})\s+(.*)$',l)
        if not m:i+=1;continue
        R=re.compile(r'^(.*?)\s+(\d{1,3})\s+([A-Za-zÁÉÍÓÚÑ\'\.]+)(?:\s+(.+?))?\s*$')
        def ok(b):
            b=re.sub(r'\(\s*\d*\s*\)?|\(\d+',' ',b)
            mm=R.match(b)
            return mm if mm and len(split_crew(mm[1]))>=2 else None
        body=m[3];mm=ok(body)
        if not mm and i+1<len(L) and not re.match(r'^\s*[MFX]\s?\d{2}\s',L[i+1]):
            mm=ok(body+' '+L[i+1].strip());i+=1
        i+=1
        if not mm:bad.append(l);continue
        crew=split_crew(mm[1])
        if len(crew)<2:bad.append(l);continue
        cl=CODE.get(mm[3].upper())
        rcs=[c for n,c in crew]
        main=cl or collections.Counter(c for c in rcs if c).most_common(1)[0][0]
        tm=TM.search(mm[4] or '');u=(mm[4] or '').upper()
        t=tsec(tm[1]) if tm else None
        st='' if t is not None else ('No largó' if 'LARG' in u or 'NP' in u or 'N/P' in u else 'Abandonó' if 'ABAND' in u or 'DNF' in u else 'Descalificado' if 'DESC' in u else 'Sin tiempo')
        nro=int(mm[2])
        new={'nro':nro,'g':m[1],'c':m[2],'cl':main,'rw':[fixname(n) for n,c in crew],'rc':[c or main for n,c in crew],'cox':'','t':t,'st':st,'pos':None}
        if nro not in rows or sum(map(len,new['rw']))>sum(map(len,rows[nro]['rw'])):rows[nro]=new
    return rows,bad
def build(path,meta):
    from trav import events
    rows,bad=parse(path)
    ev=events(rows,None)
    for e in ev:
        for x in e['cr']:
            r=rows[x['nro']]
            if any(c!=x['cl'] for c in r['rc']):x['rc']=r['rc']
    return ev,rows,bad
if __name__=='__main__':
    for f in sys.argv[1:]:
        ev,rows,bad=build(f,{})
        print(f,len(rows),'malas',len(bad),'ev',len(ev),bad[:3])
        r=list(rows.values())[:3]
        for x in r:print('  ',x['g'],x['c'],x['cl'],x['rw'],x['rc'],x['t'])

def parse_xls(path):
    import pandas as pd,datetime
    df=list(pd.read_excel(path,sheet_name=None,header=None).values())[0]
    rows={}
    def tval(v):
        if v is None or (isinstance(v,float) and v!=v):return None
        if isinstance(v,datetime.time):return v.hour*3600+v.minute*60+v.second+v.microsecond/1e6
        if isinstance(v,datetime.timedelta):return v.total_seconds()
        s=str(v);m=TM.search(s)
        return tsec(m[1]) if m else None
    hdr=None
    for i,r in df.iterrows():
        vals=[None if (isinstance(x,float) and x!=x) else x for x in r.tolist()]
        txt=' '.join(str(x) for x in vals if x is not None)
        if 'TRIPULANTES' in txt.upper() and 'CATEG' in txt.upper():hdr='crha';continue
        if 'CAT' in txt.upper() and 'TRIPULANTE' in txt.upper():hdr='old';continue
        if hdr=='old':
            c=str(vals[0] or '').strip()
            m=re.match(r'^([MFX])\s?(\d{2})$',c)
            if not m:continue
            crew=[(vals[j],vals[j+1]) for j in (1,3,5) if vals[j]]
            try:nro=int(vals[7])
            except:continue
            rc=[CODE.get(str(cl or '').strip().upper()) for n,cl in crew]
            main=CODE.get(str(vals[8] or '').strip().upper()) or (collections.Counter(x for x in rc if x).most_common(1) or [[str(vals[8] or 'sd').strip().lower()]])[0][0]
            t=tval(vals[9])
            rows[nro]={'nro':nro,'g':m[1],'c':m[2],'cl':main,'rw':[fixname(str(n)) for n,cl in crew],'rc':[x or main for x in rc],'cox':'','t':t,'st':'' if t else 'Sin tiempo','pos':None}
        elif hdr=='crha':
            cat=str(vals[6] or '').strip();m=re.match(r'^([MFX])\s?(\d{2})$',cat)
            if not m:continue
            crew=[(vals[j],vals[j+1]) for j in (0,2) if vals[j]]
            try:nro=int(vals[8])
            except:continue
            def nm(s):
                s=str(s);a,_,b=s.partition(',');return ' '.join(nice(w) for w in (b.split()+a.split())) if b else fixname(s)
            rc=[CODE.get(str(cl or '').strip().upper()) for n,cl in crew]
            main=CODE.get(str(vals[4] or '').strip().upper()) or (collections.Counter(x for x in rc if x).most_common(1) or [[str(vals[4] or 'sd').strip().lower()]])[0][0]
            t=tval(vals[7])
            rows[nro]={'nro':nro,'g':m[1],'c':m[2],'cl':main,'rw':[nm(n) for n,cl in crew],'rc':[x or main for x in rc],'cox':'','t':t,'st':'' if t else 'Sin tiempo','pos':None}
    return rows,[]
