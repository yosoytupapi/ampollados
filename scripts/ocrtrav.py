import re,sys,json
sys.path.insert(0,'/home/claude/trav/py');sys.path.insert(0,'/home/claude/r24/py')
import tabocr
from car24 import club_id
import difflib,unicodedata
I=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
def _k(s):return re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
CN={_k(v['n']):k for k,v in I.items() if len(v['n'])>8 and not v.get('pais')}
def cid(s):
    k=_k(s.replace('Ciub','Club').replace('Cub','Club'))
    if not k:return None
    m=difflib.get_close_matches(k,list(CN),n=1,cutoff=0.72)
    return CN[m[0]] if m else None
NM=re.compile(r"([A-ZÁÉÍÓÚÑ][A-Za-záéíóúñüÁÉÍÓÚÑ' ]+?)\s*,\s*([A-Za-záéíóúñüÁÉÍÓÚÑ' ]+?)\s*(?:\(([A-Z]{2,5})\)\s*)?\((\d{1,2})\)(?:\s*\(([A-Z]{2,5})\))?")
GUEST={'CRLM':'crlm','CRR':'crr','TBC':'tbc','BARC':'barc','CCI':'cci','RCA':'rca','PRC':'prc','CRA':'cra','CRE':'cre','CRT':'crt','CRSN':'crsn','CNMA':'cnma','CRHA':'crha','CSF':'csf','PNBE':'pnbe','CARC':'carc','CNH':'cnh'}
def cat(s):
    s=s.strip().replace('|','').replace('[','')
    m=re.search(r'([MFX])[^\dSOolzáa]*([\dSOolz]{2})',s)
    if not m:
        m2=re.search(r'([MFX])',s);return (m2[1] if m2 else None),None
    d=m[2].translate(str.maketrans('SOolz','50012'))
    if d=='00':d=None
    return m[1],d
def build(img,scale,cols):
    T=tabocr.table(img,scale);rows={};k=0;prev=-1
    for r in T:
        try:nro=int(re.sub(r'\D','',r[cols['nro']]) or 'x')
        except:continue
        g,c=cat(r[cols['cat']])
        names=[]
        rc=[]
        for m in NM.finditer(r[cols['crew']].replace('|',' ')):
            names.append((m[2].strip()+' '+m[1].strip()).strip());rc.append(GUEST.get(m[3] or m[5] or ''))
        if not names or not g:continue
        cl=cid(r[cols['club']]) or club_id(re.sub(r'[|\[\]¡_]',' ',r[cols['club']]).strip()) or 'sd'
        tm=re.search(r'(\d{1,2}):(\d{2}):(\d{2})',r[cols['t']])
        t=int(tm[1])*3600+int(tm[2])*60+int(tm[3]) if tm else None
        k+=1
        rows[nro]={'nro':nro,'g':g,'c':c or '','cl':cl,'rw':names,'rc':[x or cl for x in rc],'cox':'','t':t,'ord':k,'st':'','pos':k}
    # tiempos: descartar los que rompen el orden
    L=sorted(rows.values(),key=lambda r:r['ord']);last=0
    for r in L:
        if r['t'] is None or r['t']<last:r['t']=None
        else:last=r['t']
    return rows
def events(rows):
    ev={}
    for r in rows.values():
        b='f' if len(r['rw'])>=3 else 'x';ev.setdefault((r['g'],r['c'],b),[]).append(r)
    out=[]
    for (g,c,b),rs in sorted(ev.items(),key=lambda kv:({'F':0,'M':1,'X':2}[kv[0][0]],kv[0][1],kv[0][2])):
        rs.sort(key=lambda r:r['ord'])
        cr=[]
        for i,r in enumerate(rs):
            d={'cl':r['cl'],'l':'','t':r['t'],'p':i+1,'rw':r['rw'],'cox':''}
            if any(x!=r['cl'] for x in r['rc']):d['rc']=r['rc']
            cr.append(d)
        out.append({'n':len(out)+1,'b':b,'c':c,'g':g,'x':'','fase':'','m':0,'cr':cr})
    return out
