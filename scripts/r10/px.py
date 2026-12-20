# Promocionales en planilla por columnas (CANCHA 1..6): club / nombres / puesto
import re,sys,json,xlrd,openpyxl,unicodedata
sys.path.insert(0,'/home/claude/r10/sorteo');sys.path.insert(0,'/home/claude/r10/crico')
import sx,cr
C=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
EXTRA={'cmr tigre':'emrt','cmrtigre':'emrt','emrt':'emrt','ycpm':'ycpm','cn zarate':'cnz','cr concordia':'crcon','crconc':'crcon','c b campana':'cbc','cr la marina':'crlm','nahuel rc':'nrc','atlantis':'caaa','prc':'prc','cnvc':'cnvc','crc':'crc','tupa':'tupa','crsn':'crsn','csf':'csf','crt':'crt','barc':'barc','tbc':'tbc','cnh':'cnh','cbc':'cbc','crlm':'crlm','nrc':'nrc','cnz':'cnz','crlp':'crlp','rca':'rca','cci':'cci','cnet':'cnet','crr':'crr','rrc':'rrc','cralb':'cralb','pna':'pna','enm':'enm','crsf':'crsf','cra':'cra','acr':'acr'}
def club(s):
    t=re.sub(r'"[A-Z]"|\([^)]*\)','',str(s)).strip()
    k=re.sub(r'[^a-z ]','',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()).strip()
    k=re.sub(r'\s+',' ',k)
    if k in EXTRA:return EXTRA[k]
    if k.replace(' ','') in EXTRA:return EXTRA[k.replace(' ','')]
    return sx.club(t) or cr.ab(t)
def tc(n):
    n=re.sub(r'\s+',' ',n.replace('\xa0',' ')).strip(' .,')
    if ',' in n:a,b=n.split(',',1);n=b.strip()+' '+a.strip()
    return ' '.join(w.capitalize() if (w.isupper() or w.islower()) and len(w)>1 else w for w in n.split())
def meta(h):
    h=re.sub(r'^Prueba\s*N?º?\s*\d+\s*(-?\s*\d?\s*º?\s*Serie\s*\d|\d\s*º\s*S)?','',h,flags=re.I)
    h=re.sub(r'Hora:?\s*(\d{1,2}:\d{2}(:\d{2})?)?','',h,flags=re.I)
    hl=h.lower()
    mb=re.search(r'(\d)\s*([xX\-+])',h);b=(mb.group(1)+mb.group(2).lower()) if mb else '?'
    if re.search(r'c\s*/\s*t|\+',h,re.I) and b in('2x','4x','1x'):b=b[0]+'x+' if b!='1x' else b
    g='F' if re.search(r'dama|fem|\dxf|\d x f',hl) else 'X' if 'mixt' in hl else 'M'
    c='?'
    for k,v in [('infantil','s12'),('sub 12','s12'),('sub12','s12'),('cadete','s14'),('sub 14','s14'),('sub14','s14'),('juvenil','s16'),('sub 16','s16'),('sub16','s16'),('univers','lib'),('libre','lib'),('master','mas'),('menor','men'),('escuela','sen')]:
        if k in hl:c=v;break
    x='Paseo' if 'paseo' in hl else 'Clinker' if 'clinker' in hl or 'clincker' in hl else ''
    if 'escuela' in hl:x='Escuela'
    mm=re.search(r'(\d{3,4})(?:\.0)?\s*(?:m|$)',h);m=int(mm.group(1)) if mm else 500
    return b,c,g,x,m
def pdfrows(f):
    import pdfplumber
    R=[]
    for pg in pdfplumber.open(f).pages:
        W=pg.extract_words(x_tolerance=1.5);L=[]
        for w in sorted(W,key=lambda w:(round(w['top']),w['x0'])):
            if L and abs(L[-1][0]['top']-w['top'])<=2.5:L[-1].append(w)
            else:L.append([w])
        cols=None
        for l in L:
            l=sorted(l,key=lambda w:w['x0']);t=' '.join(w['text'] for w in l)
            if t.upper().startswith('CANCHA'):
                xs=[w['x0'] for w in l if w['text'].upper()=='CANCHA'];cols=xs
                R.append(['CANCHA %d'%(i+1) for i in range(len(xs))]);continue
            if t.startswith('Prueba') or cols is None:R.append([t]);continue
            row=['']*len(cols)
            for w in l:
                xc=(w['x0']+w['x1'])/2
                k=min(range(len(cols)),key=lambda i:abs((cols[i]+30)-xc))
                row[k]=(row[k]+' '+w['text']).strip()
            R.append(row)
    return R
def rows(f):
    if f.endswith('pdf'):return pdfrows(f)
    if f.endswith('xls'):
        b=xlrd.open_workbook(f);s=b.sheet_by_index(0);return [[str(c) for c in s.row_values(i)] for i in range(s.nrows)]
    wb=openpyxl.load_workbook(f,data_only=True);ws=wb[wb.sheetnames[0]];return [[str(c) if c is not None else '' for c in r] for r in ws.iter_rows(values_only=True)]
PL=re.compile(r'^\s*(\d)\s*[°º]?\s*$|^\s*N/?P\s*$|^\s*°\s*$',re.I)
def parse(f):
    R=rows(f);EV=[];i=0
    while i<len(R):
        line=' '.join(c for c in R[i] if c.strip())
        m=re.match(r'Prueba\s*N?º?\s*(\d+)',line)
        if m:
            hdr=line;j=i+1
            while j<len(R) and j<i+3 and not any('CANCHA' in c.upper() for c in R[j]):j+=1
            if j>=len(R) or not any('CANCHA' in c.upper() for c in R[j]):i+=1;continue
            cols=[k for k,c in enumerate(R[j]) if 'CANCHA' in c.upper()]
            clubs=R[j+1];crs={k:{'club':clubs[k] if k<len(clubs) else '','rw':[],'cox':None,'p':None} for k in cols}
            k2=j+2;art='ART' in ' '.join(R[j+1]).upper()
            while k2<len(R):
                r=R[k2];t=' '.join(c for c in r if c.strip())
                if re.match(r'Prueba',t) or 'CANCHA' in t.upper():break
                if 'ART' in t.upper():art=True
                vals=[(k,r[k].strip()) for k in cols if k<len(r) and r[k].strip()]
                PT=re.compile(r'^\s*(\d)\s*[°º]\s*:?\s*(\S.*)$')
                if vals and all(PT.match(v) for _,v in vals) and len(vals)>=1 and any(PT.match(v).group(2) for _,v in vals):
                    def key(t):
                        suf=re.search(r'"\s*([A-Z])\s*"|\s([A-D])\s*$',t);return (club(t),(suf.group(1) or suf.group(2)) if suf else '')
                    for _,v in vals:
                        mm=PT.match(v);kk=key(mm.group(2))
                        cand=[x for x in crs.values() if key(x['club'])==kk and x['p'] is None] or [x for x in crs.values() if key(x['club'])[0]==kk[0] and x['p'] is None]
                        if cand:cand[0]['p']=int(mm.group(1))
                    k2+=1;break
                if vals and all(PL.match(v) for _,v in vals):
                    for k,v in vals:
                        mm=re.match(r'\s*(\d)',v)
                        if mm:crs[k]['p']=int(mm.group(1))
                    k2+=1;break
                for k,v in vals:
                    if re.match(r'^(art\.?\s*3|°)',v,re.I):continue
                    if re.match(r'^tim',v,re.I):crs[k]['cox']=tc(re.sub(r'^tim\.?\s*:?\s*','',v,flags=re.I))
                    else:crs[k]['rw'].append(tc(v))
                k2+=1
            out=[x for x in crs.values() if x['club'].strip() and x['rw']]
            if art and len(out)==1:out[0]['p']=1
            EV.append({'n':int(m.group(1)),'hdr':hdr,'cr':out});i=k2;continue
        i+=1
    return EV
def build(f,i,n,d,p):
    out=[];drop=[]
    for e in parse(f):
        b,c,g,x,m=meta(e['hdr'])
        ms=re.search(r'Serie\s*(\d)',e['hdr'],re.I)
        crs=[]
        for k in e['cr']:
            cl=club(k['club'])
            if not cl or cl not in C:drop.append(('club',k['club']));continue
            crs.append({'cl':cl,'p':k['p'],'rw':k['rw'],**({'cox':k['cox']} if k['cox'] else {})})
        if c=='?' or b=='?':drop.append(('cat',e['hdr']));continue
        ps=[z['p'] for z in crs if z['p']]
        if not ps or 1 not in ps:drop.append(('pos',e['n']));continue
        out.append({'n':e['n'],'b':b,'c':c,'g':g,'x':x,'fase':('Serie '+ms.group(1)) if ms else '','m':m,'cr':sorted(crs,key=lambda z:(z['p'] is None,z['p'] or 0))})
    json.dump({'id':i,'n':n,'d':d,'p':p,'k':'Promocional','m':500,'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), planilla de resultados del organizador','ev':out},open('/home/claude/rcar/out/'+i+'.json','w'),ensure_ascii=False,separators=(',',':'))
    print(i,len(out),sum(len(e['cr']) for e in out),'drop',drop[:15])
if __name__=='__main__':build(*sys.argv[1:6])
