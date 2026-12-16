import re,sys,subprocess,json
sys.path.insert(0,'/home/claude/trav/py');sys.path.insert(0,'/home/claude/r26/py');sys.path.insert(0,'/home/claude/r24/py')
import oldtrav
from car24 import club_id
def tsec(s):
    p=s.replace(',','.').split(':');v=0
    for x in p:v=v*60+float(x)
    return v
def nrc(path):
    txt=subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout
    rows={};cat=None
    for ln in txt.split('\n'):
        m=re.match(r'^\s+([MFX])(\d{2})\s*$',ln)
        if m:cat=(m[1],m[2]);continue
        m=re.match(r'^\s*(\d{1,3})\s+(.+?)\s{2,}(\d{1,2}:\d{2}:\d{2}[,.]\d+|Abandon\S*|No [Ll]arg\S*|Desc\S*)\s+(\d+°|s/c)?\s*$',ln)
        if not m or not cat:continue
        crew=oldtrav.split_crew(m[2])
        if len(crew)<2:continue
        rc=[c for n,c in crew];main=rc[0] or 'sd'
        t=tsec(m[3]) if ':' in m[3] else None
        st='' if t else ('Abandonó' if 'band' in m[3] else 'No largó' if 'arg' in m[3] else 'Descalificado')
        rows[int(m[1])]={'nro':int(m[1]),'g':cat[0],'c':cat[1],'cl':main,'rw':[oldtrav.fixname(n) for n,c in crew],'rc':[c or main for c in rc],'cox':'','t':t,'st':st,'pos':None}
    return rows
def cnma(path):
    txt=subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout
    rows={};cat=None;blk=[]
    def flush():
        nonlocal blk
        if not blk or not cat:blk=[];return
        names=[];nro=None;t=None;club=[]
        for l in blk:
            F=re.split(r"\s{2,}",l.strip())
            for j,fld in enumerate(F):
                mm2=re.match(r"^([^,\d]+),\s*([^,\d]+?)(?:\s+\d{1,2}\.\d{3}\.\d{3}.*)?$",fld)
                nxt=F[j+1] if j+1<len(F) else ''
                if mm2 and (re.search(r'\d{1,2}\.\d{3}\.\d{3}',fld) or re.match(r'^\d{1,2}\.\d{3}\.\d{3}',nxt)):
                    names.append(mm2[2].strip()+' '+mm2[1].strip())
            mm=re.match(r'^\s*(\d{1,3})\s+',l)
            if mm and nro is None:nro=int(mm[1])
            tm=re.search(r'\s(\d{1,2}:\d{2}:\d{2})\s',l+' ')
            if tm:t=tsec(tm[1])
            c=re.sub(r"^\s*\d{1,3}\s+","",l);c=re.split(r"\s{2,}",c.strip())[0] if c.strip() else ''
            if c and not re.search(r',|\d',c):club.append(c)
        g={'W':'F'}.get(cat[0],cat[0])
        cl=club_id(' '.join(club)) or 'sd'
        if names and nro is not None:rows[nro]={'nro':nro,'g':g,'c':cat[1],'cl':cl,'rw':names,'rc':[cl]*len(names),'cox':'','t':t,'st':'' if t else 'Sin tiempo','pos':None}
        blk=[]
    for ln in txt.split('\n'):
        m=re.search(r'CATEGORIA\s+([MFXW])(\d{2})',ln)
        if m:flush();cat=(m[1],m[2]);continue
        if 'Promedio' in ln:flush();continue
        if ln.strip():blk.append(ln)
    flush()
    return rows
if __name__=='__main__':
    r=nrc('/home/claude/r18/src/NRC2018-Resultados.pdf');print('nrc',len(r),list(r.values())[:2])
    r=cnma('/home/claude/r18/src/cnma2018-resultados.pdf');print('cnma',len(r),[(x['c'],x['cl'],x['rw'],x['t']) for x in r.values()][:6])
