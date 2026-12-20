import openpyxl,re,json,sys,unicodedata
sys.path.insert(0,'/home/claude/r10/sorteo');import sx
def nz(s):return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower())
AB={'tbc':'tbc','cnzarate':'cnz','zarate':'cnz','teutonia':'crt','sfernando':'csf','sanfernando':'csf','nahuel':'nrc','mendoza':'cmr','barc':'barc','eltimon':'cnet','hacoaj':'cnh','campana':'cbc',
'paranar':'prc','parana':'prc','rosariorclub':'rrc','rosariorowing':'rrc','regatasrosario':'crr','crrosario':'crr','montevideo':'mrc','mardelplata':'cnmp','lamarina':'crlm','rcargentino':'rca','argentino':'rca',
'alberdi':'cralb','laplata':'crlp','sannicolas':'crsn','concordia':'crcon','corrientes':'crc','santafe':'crsf','america':'cra','escandinavos':'cre','canottieri':'cci','italiani':'cci','atlantis':'caaa','tupa':'tupa',
'prefectura':'pna','pna':'pna','villaconstitucion':'cnvc','suizo':'csdba','bigornia':'bigornia','mercedes':'crmer','colonia':'colonia','hispano':'crha','madero':'ycpm','emrt':'emrt','cnz':'cnz'}
def ab(t):
    k=nz(t)
    for a,b in sorted(AB.items(),key=lambda x:-len(x[0])):
        if a in k:return b
    return None
def names(cell):
    s=str(cell or '').replace('\n',' ')
    s=re.split(r'Suplente',s,flags=re.I)[0]
    parts=re.split(r';|\s\d\.\s|^\d\.\s|-\s*\d+|\(\d+\)',s)
    out=[]
    for p in parts:
        p=re.sub(r'\(\d+\)|-\s*\d+|\b\d+\b','',p).strip(' .-;')
        p=re.sub(r'^\d\.\s*','',p).strip()
        if len(p.split())>=2:out.append(' '.join(w.capitalize() if (w.isupper() or w.islower()) and len(w)>1 else w for w in p.split()))
    return out
def parse(f):
    wb=openpyxl.load_workbook(f,data_only=True);EV=[]
    for sn in wb.sheetnames:
        R=[list(r) for r in wb[sn].iter_rows(values_only=True)];i=0
        while i<len(R):
            r=R[i];t0=next((str(c) for c in r if c not in (None,'')),'')
            if re.match(r'\d+\s*º?\s*CARRERA',t0):
                n=int(re.match(r'(\d+)',t0).group(1));hdr=' '.join(str(c) for c in r if c)
                # find CANCHA row
                j=i+1
                while j<len(R) and j<i+4 and not any('CANCHA' in str(c or '') for c in R[j]):j+=1
                if j>=len(R) or not any('CANCHA' in str(c or '') for c in R[j]):i+=1;continue
                cols=[k for k,c in enumerate(R[j]) if 'CANCHA' in str(c or '')]
                clubs=R[j+1];rw=R[j+2];res=R[j+3] if j+3<len(R) else []
                crs=[]
                for k in cols:
                    cv=str(clubs[k] or '').strip() if k<len(clubs) else ''
                    if not cv:continue
                    nm=names(rw[k] if k<len(rw) else '')
                    if not nm or 'NO CORRIO' in cv.upper():continue
                    crs.append({'cl':sx.club(cv) or ab(cv) or '?'+cv,'p':None,'rw':nm})
                art3='ART' in ' '.join(str(c or '') for c in rw).upper()
                for c in res:
                    m=re.match(r'\s*(\d)\s*[°º-]\s*(.*)',str(c or ''))
                    if not m or not m.group(2).strip():continue
                    p=int(m.group(1));txt=m.group(2);code=ab(txt)
                    par=re.search(r'\(([^)]+)\)',txt)
                    cand=[x for x in crs if x['cl']==code and x['p'] is None]
                    if par and len(cand)>1:
                        cand=[x for x in cand if any(nz(par.group(1))[:5] in nz(r) for r in x['rw'])] or cand
                    if cand:cand[0]['p']=p
                if art3 and len(crs)==1:crs[0]['p']=1
                EV.append({'n':n,'hdr':hdr,'cr':crs})
                i=j+3
            i+=1
    return EV
def meta(h):
    hl=h.lower().replace('incial','inicial')
    mb=re.search(r'(\d)\s*([xX\-+])',h);b=(mb.group(1)+mb.group(2).lower()) if mb else '?'
    if '8+' in h:b='8+'
    g='F' if re.search(r'dama|femen',hl) else 'X' if 'mixto' in hl else 'M'
    c='?';x=''
    for k,v in sx.CAT:
        if k in hl:c=v;break
    if c=='senpl':c,x='sen','Peso ligero'
    if c=='int':c,x='sen','Intermedia'
    if c=='ini':c,x='sen','Inicial'
    if c=='b' and 'ligero' in hl:x='Peso ligero'
    if 'ligero' in hl and c=='sen':x='Peso ligero'
    mm=re.search(r'(\d{3,4})\s*M',h);m=int(mm.group(1)) if mm else 2000
    return b,c,g,x,m
if __name__=='__main__':
    for e in parse(sys.argv[1]):
        print('#',e['n'],meta(e['hdr']),e['hdr'][:60])
        for x in e['cr']:print('   ',x['p'],x['cl'],x['rw'])
