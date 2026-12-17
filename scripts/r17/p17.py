import sys,re,json
sys.path.insert(0,'/home/claude/r26/py')
import prog,pdfplumber
from pdfplumber.page import Page
prog.HEAD2=re.compile(r'Prueba\s*Nro\.?\s*(\w+)\s+(?:((?:Serie|Final|Repechaje|Semifinal|Eliminatoria)\s*"?[A-Z0-9]?"?(?:\s+\d+)?(?:\s+Categ[^(\d]*?(?=\s+\d|\s+\())?)\s+)?[^(]*?\(([^)]*)\)\s*(.+?)\s+(\d{3,4})\s*m\b',re.I)
prog.desc2=prog.desc
class _H:
    def __init__(s,r):s.r=r
    def search(s,t):
        m=s.r.search(t)
        if not m:return None
        class M:
            def groups(_):return (m[1],(m[2] or '').replace('"',''),m[4],m[5])
        return M()
prog.HEAD2=_H(prog.HEAD2)
def dec(s):
    if s is None:return ''
    if any(ord(c)>0xFF for c in s):
        try:s=b''.join(ord(c).to_bytes(2,'little') for c in s).decode('latin1')
        except Exception:pass
    return s.replace('\x00','').strip()
_ew=Page.extract_words
def ew(self,*a,**k):
    W=_ew(self,*a,**k)
    dn=[i for i,w in enumerate(W) if w['text'].upper().startswith('DNI')]
    drop=set()
    for i in dn:
        drop.add(i)
        for j in range(i+1,min(i+3,len(W))):
            if re.match(r'^[\d.:]+$',W[j]['text']) and abs(W[j]['top']-W[i]['top'])<3:drop.add(j)
    W=[w for i,w in enumerate(W) if i not in drop]
    PU=[w for w in W if w['text'].startswith('Puesto') or w['text'].startswith('Tiempo')]
    for an in self.annots:
        t=dec(an.get('contents'))
        if not t:continue
        top=an['top']+1
        c=[w for w in PU if abs(w['top']-top)<9 and w['x0']<=an['x0']+5]
        if c:
            w0=min(c,key=lambda w:(abs(w['top']-top),an['x0']-w['x0']))
            if re.match(r'^\d+\s*°$|^N/|^DES',t) and w0['text'].startswith('Tiempo'):
                c2=[w for w in PU if w['text'].startswith('Puesto') and abs(w['x0']-w0['x0'])<3 and 0<w0['top']-w['top']<16]
                if c2:w0=c2[0]
            top=w0['top']
        for i,tok in enumerate(t.split()):
            W.append({'text':tok,'x0':an['x0']+i*12,'x1':an['x0']+i*12+10,'top':top,'bottom':top+8,'fontname':'annot','upright':True,'doctop':an['top'],'direction':'ltr'})
    return W
Page.extract_words=ew
sys.path.insert(0,'/home/claude/trav/py')
from oldtrav import CODE
CODE.update({'CRALBERDI':'cralb','CRALB':'cralb','CNET':'cnet','CRSN':'crsn','CNVC':'cnvc','CRSF':'crsf','CAAA':'caaa','RRC':'rrc','CNZ':'cnz','PRC':'prc','CBC':'cbc','CRR':'crr','ATLANTIS':'caaa','CPP':'cpp','ATLANIS':'caaa','CRLM':'crlm','TBC':'tbc','BARC':'barc','CSF':'csf','CNH':'cnh','CCI':'cci','CRT':'crt','CRC':'crc','CRLP':'crlp'})
CLT={}
def run(f):
    ev,bad=prog.parse_pdf(f)
    for e in ev:
        for x in e['cr']:
            CLT.setdefault(x['cl'],set()).add(x['clt'])
            x['clt']=re.sub(r'\b(CANCHA|Cancha)\s*\d\b|\(Uy\.?\)','',x['clt']).strip()
            if not x['rw']:
                t=x['clt'].split()
                if t and re.sub(r'\W','',t[0]).upper() in CODE:
                    x['cl']=CODE[re.sub(r'\W','',t[0]).upper()];x['rw']=[' '.join(t[1:])] if len(t)>1 else []
    ev=prog.cleanup(ev)
    for e in ev:
        for x in e['cr']:
            st=x.get('st') or ''
            mt=re.match(r'^(\d{1,2})\s*[´\'’:]\s*(\d{2})(?:[.,](\d+))?\s*["”]?$',st)
            if mt and not x.get('t'):
                x['t']=int(mt[1])*60+int(mt[2])+(int(mt[3])/10**len(mt[3]) if mt[3] else 0);x['st']=''
            x['rw']=[re.sub(r'\s+(Atlantis\s*)?Handicap.*$','',r) for r in x['rw']]
            x['rw']=[re.sub(r'\s*-?\s*(Á|A)rbitro.*$|\s*-?\s*Suplentes?.*$','',r,flags=re.I) for r in x['rw']]
            x['rw']=[re.sub(r'\s*>\s*\w+\s*',' ',re.sub(r'\s*"\s*',' ',r)).strip() for r in x['rw']]
            if x.get('cox'):x['cox']=re.sub(r'\s*"\s*',' ',x['cox']).strip()
    return ev,bad
if __name__=='__main__':
    ev,bad=run(sys.argv[1])
    print(len(ev),'bad',len(bad),bad[:3])
    for e in ev:print(e['n'],e['fase'],e['desc'][:30],e['m'],[(x['cl'],x['p'],x['t'],x['rw'][:1],x['st']) for x in e['cr']][:4])
