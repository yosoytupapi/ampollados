import sys,re,subprocess,collections
sys.path.insert(0,'/home/claude/tvx');import px
from px import CODE,fixname
TM=re.compile(r'(\d{1,2}):(\d{2}):(\d{2}(?:,\d+)?)')
CR=re.compile(r'(?:^|\s)([123])\s{1,4}([A-ZÁÉÍÓÚÑÜ][A-ZÁÉÍÓÚÑÜ\'´`\. ]+?)\s{2,}(VARON|MUJER)\s+([A-Z][A-Z\.]*)')
def parse(p):
    L=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout.split('\n')
    cat=None;rows={};cur=None;k=0
    for l in L:
        m=re.match(r'\s*Categoria:\s*(\S+)',l)
        if m:cat=m[1].upper();continue
        m=CR.search(l)
        if not m:continue
        n,name,sex,club=m.groups();club=club.replace('.','')
        if n=='1':
            k+=1;t=TM.search(l[:m.start()+3])
            cur={'nro':None,'k':k,'g':'X','c':cat,'cl':None,'rw':[],'rc':[],'cox':'','t':(int(t[1])*3600+int(t[2])*60+float(t[3].replace(',','.'))) if t else None,'st':'','pos':None,'unk':[]}
            rows[k]=cur
        if cur is None:continue
        if n=='2':
            mm=re.match(r'^\s*(\d+)?\s+(\d+)\s+2\s',l)
            if mm:cur['nro']=int(mm[2]);cur['pos']=int(mm[1]) if mm[1] else None
        cur['rw'].append(fixname(name));cur['rc'].append(CODE.get(club));
        if not CODE.get(club):cur['unk'].append(club)
    for r in rows.values():
        main=collections.Counter(x for x in r['rc'] if x).most_common(1)
        r['cl']=main[0][0] if main else 'sd';r['rc']=[x or r['cl'] for x in r['rc']]
        if not r['t']:r['st']='Sin tiempo'
    return rows
if __name__=='__main__':
    for p in sys.argv[1:]:
        R=parse(p);print(p,len(R),collections.Counter(r['c'] for r in R.values()),[r['unk'] for r in R.values() if r['unk']][:5],sum(1 for r in R.values() if len(r['rw'])!=3))
        for r in list(R.values())[:2]:print('  ',r)
