import re,sys,subprocess,json
sys.path.insert(0,'/home/claude/r24/py');sys.path.insert(0,'/home/claude/r25/py')
from car24 import desc,person,club_id
import ofi25
ROW=re.compile(r'^\s*(\d+)\s+(\d{1,2}:\d{2}(?::\d{2})?)\s+(.+?)\s{2,}(.+?)\s{2,}(.+?)\s{2,}(\d{1,2}:\d{2}(?::\d{2})?[,.]\d+|N/?P|N/?F|DES\w*|DNF|DNS)(?:\s+(\d+))?\s*$')
def ts(s):
    if not s or not re.match(r'^[\d:,.]+$',s):return None
    p=s.replace(',','.').split(':');v=0
    for x in p:v=v*60+float(x)
    return round(v,2)
def parse(path):
    txt=subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout
    rows=[]
    for ln in txt.split('\n'):
        m=ROW.match(ln)
        if m:
            nro=int(m[1])
            if any(r['nro']==nro for r in rows):rows.append({'dup':1,'names':[],'nro':nro});continue
            rows.append({'nro':nro,'desc':m[3].strip(),'club':m[4].strip(),'names':[re.sub(r'^\d\s*:\s*|^T\s*:\s*','',x).strip() for x in re.split(r'\s+(?=[1-8T]\s*:)',m[5].strip())],'t':ts(m[6]),'st':None if ts(m[6]) else m[6]})
        elif rows and re.match(r'^\s{30,}[1-8T]\s*:',ln):
            rows[-1]['names']+=[re.sub(r'^\d\s*:\s*|^T\s*:\s*','',x).strip() for x in re.split(r'\s+(?=[1-8T]\s*:)',ln.strip())]
    return [r for r in rows if not r.get('dup')]
def build(path,m=6000):
    rows=parse(path);G={}
    for r in rows:G.setdefault(r['desc'],[]).append(r)
    ev=[];unk=set()
    for i,(d,rs) in enumerate(G.items()):
        b,c,g,x=desc(d);nr,nc=ofi25.SEATS.get(b,(1,0))
        rs.sort(key=lambda r:(r['t'] is None,r['t'] or 0))
        cr=[];k=0
        for r in rs:
            rw=[person(re.sub(r'\(\d*\)\s*$','',n).strip()) for n in r['names'] if n.strip()]
            cl=club_id(r['club'])
            if not cl:unk.add(r['club']);cl=r['club'].lower()
            dd={'cl':cl,'l':'','t':r['t'],'p':None,'rw':rw[:nr] or ['(sin datos)']}
            if r['t']:k+=1;dd['p']=k
            else:dd['st']='No largó' if 'P' in (r['st'] or '') else 'Abandonó'
            if nc and len(rw)>nr:dd['cox']=rw[nr]
            cr.append(dd)
        ev.append({'n':i+1,'b':b,'c':c,'g':g,'x':x,'fase':'','m':m,'cr':cr})
    return ev,len(rows),unk
if __name__=='__main__':
    for f in sys.argv[1:]:
        ev,n,unk=build(f);print(f,n,len(ev),unk);print(ev[0]['b'],ev[0]['c'],ev[0]['g'],ev[0]['cr'][:2])
