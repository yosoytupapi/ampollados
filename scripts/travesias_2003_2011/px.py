import sys,re,collections,datetime,xlrd,openpyxl
sys.path.insert(0,'/home/claude/ampollados/scripts');sys.path.insert(0,'/home/claude/r26/py')
from oldtrav import CODE,fixname
CODE.update({'CNAVAL':'cn'})
def rows_of(p):
    if p.endswith('xlsx'):
        ws=openpyxl.load_workbook(p,data_only=True).worksheets[0]
        return [list(r) for r in ws.iter_rows(values_only=True)],None
    wb=xlrd.open_workbook(p);s=wb.sheets()[0]
    R=[]
    for i in range(s.nrows):
        row=[]
        for j,c in enumerate(s.row(i)):
            v=c.value
            if c.ctype==xlrd.XL_CELL_DATE:v=('D',v)
            row.append(v)
        R.append(row)
    return R,wb.datemode
def tval(v):
    if v in (None,''):return None
    if isinstance(v,tuple):v=v[1]
    if isinstance(v,datetime.datetime):return v.hour*3600+v.minute*60+v.second+v.microsecond/1e6
    if isinstance(v,datetime.time):return v.hour*3600+v.minute*60+v.second+v.microsecond/1e6
    if isinstance(v,datetime.timedelta):return v.total_seconds()
    if isinstance(v,(int,float)):
        if 0<v<1:return round(v*86400,2)
        return None
    m=re.search(r'(\d{1,2}):(\d{2}):(\d{2}(?:[.,]\d+)?)',str(v))
    return int(m[1])*3600+int(m[2])*60+float(m[3].replace(',','.')) if m else None
CATRE=re.compile(r'^([MFX])\s?(\d{2})$|^([A-H])$')
def parse(p):
    R,_=rows_of(p);hdr=None;rows={};bad=[]
    for i,r in enumerate(R):
        txt=' '.join(str(x) for x in r if x not in (None,'')).upper()
        if 'TRIPULANTE' in txt and 'CAT' in txt:
            H=[str(x or '').upper() for x in r]
            trip=[j for j,h in enumerate(H) if 'TRIPULANTE' in h]
            bote=[j for j,h in enumerate(H) if 'BOTE' in h][0]
            clb=[j for j,h in enumerate(H) if h.strip()=='CLUB' and j>bote][0]
            tim=[j for j,h in enumerate(H) if 'TIEMPO' in h][0]
            hdr=(trip,bote,clb,tim);continue
        if not hdr:continue
        trip,bote,clb,tim=hdr
        c=str(r[0] or '').strip().upper()
        m=CATRE.match(c)
        if not m:
            if c and any(x not in (None,'') for x in r[1:4]):bad.append(r[:4])
            continue
        g,cc=(m[1],m[2]) if m[1] else ('X',m[3])
        crew=[(str(r[j]).strip(),str(r[j+1] or '').strip().upper()) for j in trip if j<len(r) and r[j] not in (None,'')]
        try:nro=int(float(r[bote]))
        except:bad.append(r[:4]);continue
        rc=[CODE.get(cl) for n,cl in crew]
        bc=str(r[clb] or '').strip().upper()
        main=CODE.get(bc) or (collections.Counter(x for x in rc if x).most_common(1) or [['sd']])[0][0]
        t=tval(r[tim]) if tim<len(r) else None
        rest=' '.join(str(x) for x in r[tim:tim+3] if x not in (None,'')).upper()
        st='' if t else ('No largó' if 'LARG' in rest or 'N/P' in rest or 'NP' in rest.split() else 'Abandonó' if 'ABAND' in rest else 'Descalificado' if 'DESC' in rest else 'Sin tiempo')
        unk=[cl for n,cl in crew if cl and not CODE.get(cl)]+([bc] if bc and bc!='MIXTO' and not CODE.get(bc) else [])
        rows[nro]={'nro':nro,'g':g,'c':cc,'cl':main,'rw':[fixname(n) for n,cl in crew],'rc':[x or main for x in rc],'cox':'','t':t,'st':st,'pos':None,'unk':unk}
    return rows,bad
if __name__=='__main__':
    for p in sys.argv[1:]:
        rows,bad=parse(p)
        cats=collections.Counter((r['g'],r['c']) for r in rows.values())
        unk=collections.Counter(u for r in rows.values() for u in r['unk'])
        nt=sum(1 for r in rows.values() if not r['t'])
        print(p.split('/x/')[1],len(rows),'sinT',nt,'bad',len(bad),dict(unk),sorted(cats)[:3],len(cats))
