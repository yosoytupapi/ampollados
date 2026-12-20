# Parser PDF del sistema de sorteo AARA por columnas (Cancha k)
import pdfplumber,re,sys,json
sys.path.insert(0,'.');import sx
def lines(pg):
    W=pg.extract_words(x_tolerance=1.5,keep_blank_chars=False);L=[]
    for w in sorted(W,key=lambda w:(round(w['top']),w['x0'])):
        if L and abs(L[-1][0]['top']-w['top'])<=2.5:L[-1].append(w)
        else:L.append([w])
    return [sorted(l,key=lambda w:w['x0']) for l in L]
def parse(f):
    EV=[];cur=None;cols=None;blk=None
    def close():
        if blk and cur is not None:cur['blocks'].append(blk)
    pdf=pdfplumber.open(f);prev=''
    for pg in pdf.pages:
        for l in lines(pg):
            t=' '.join(w['text'] for w in l)
            m=re.match(r'Prueba\s+(\d+)',t)
            if m:
                close();blk=None
                cur={'n':int(m.group(1)),'hdr':(prev+' '+t) if '(' in prev else t,'blocks':[]};EV.append(cur);cols=None;prev='';continue
            prev=t
            if cur is None:continue
            if t.startswith('Cancha'):
                close()
                cols=[w['x0'] for w in l if w['text']=='Cancha']
                ser=re.search(r'Serie\s*(\d)',t)
                blk={'cols':cols,'serie':ser.group(1) if ser else None,'txt':['' for _ in cols]};continue
            if blk is None:
                if not cur['blocks'] and not t.startswith('Arbitro'):cur['hdr']+=' '+t
                continue
            if re.match(r'^(Arbitro|Árbitro)',t):close();blk=None;continue
            for w in l:
                xc=w['x0']
                k=max([i for i,c in enumerate(blk['cols']) if c-12<=xc] or [0])
                blk['txt'][k]+=' '+w['text']
            for k in range(len(blk['cols'])):blk['txt'][k]+=' |'
    close()
    return EV
S={'1x':1,'2x':2,'2-':2,'4x':4,'4-':4,'4+':4,'8+':8}
def crew(txt):
    t=re.sub(r'\s*\|\s*',' | ',txt)
    t=re.sub(r'(M\s*:\s*\d*|DNI\s*:?\s*[\d.]+|C\.?\s*I\.?\s*:?\s*[\d.\-]+)','',t)
    pl=re.findall(r'\b(\d)\s*°',t)
    tm=re.findall(r'\b(\d{1,2}):(\d{2})\b',t)
    m=re.search(r'(\d)\s*[.,]\s*[A-Za-zÁÉÍÓÚÑáéíóúñ]',t)
    club=t[:m.start()] if m else t
    club=re.sub(r'\|','',club);club=re.sub(r'\s+',' ',club).strip()
    rest=t[m.start():] if m else ''
    rest=re.sub(r'\|',' ',rest)
    names=[]
    for part in re.split(r'\b\d\s*[.,]\s*(?=[A-Za-zÁÉÍÓÚÑáéíóúñ])',rest):
        part=re.sub(r'-\s*\d+.*$','',part).strip()
        part=re.sub(r'\b\d+\b|°|Elim.*$|Repech.*$|>.*$|Final [A-C]|:','',part).strip(' -')
        part=part.replace(' - ',' ')
        part=re.sub(r'\s+',' ',part)
        if len(part.split())>=2:names.append(' '.join(w.capitalize() if (w.isupper() or w.islower()) and len(w)>1 else w for w in part.split()))
    cox=None
    tt=re.search(r'\bT(?:im)?\.?\s*:?\s+([A-ZÁÉÍÓÚ][^\d|]+?)\s*-\s*\d',t)
    return club,names,(int(pl[-1]) if pl else None),cox
sys.path.insert(0,'/home/claude/r10/crico')
import cr as _cr
def abbr(t):
    k=re.sub(r'[^A-Za-z]','',t).lower()
    M={'tbc':'tbc','cnz':'cnz','cbc':'cbc','crc':'crc','rrc':'rrc','crlm':'crlm','csf':'csf','crlp':'crlp','barc':'barc','crt':'crt','nrc':'nrc','cnet':'cnet','cnh':'cnh','prc':'prc','crr':'crr','cnvc':'cnvc','pna':'pna','cralb':'cralb','cra':'cra','rca':'rca','cmr':'cmr','crsn':'crsn','crsf':'crsf','cci':'cci','acr':'acr','crcon':'crcon','cre':'cre','tupa':'tupa','csba':'csdba','crconc':'crcon','crcdia':'crcon','crm':'crmer','mrc':'mrc','crmer':'crmer','cralberdi':'cralb','ccr':'acr'}
    return M.get(k) or _cr.ab(t)
def norm(EV):
    out=[]
    for e in EV:
        h=e['hdr']
        allt=' '.join(' '.join(b['txt']) for b in e['blocks'])
        PU=[(int(a),b.strip()) for a,b in re.findall(r'Puesto\s*(\d+)\s*:\s*([A-Z][A-Z.\s]*?)(?=\s*\||\s*Tiempo|\s*Puesto|$)',allt)]
        if PU:
            fake=sx.norm([{'n':e['n'],'hdr':h,'cols':[0],'cr':{},'plc':[],'serie':None}])[0]
            crs=[]
            for b in e['blocks']:
                for txt in b['txt']:
                    txt=re.split(r'Puesto\s*\d',txt)[0]
                    club,nm,p,cox=crew(txt)
                    if not nm:continue
                    if re.search(r'NO PARTICIP',txt):continue
                    crs.append({'cl':sx.club(club) or '?'+club,'p':None,'rw':nm})
            for p,a in sorted(PU):
                code=abbr(a)
                cand=[x for x in crs if x['cl']==code and x['p'] is None]
                if cand:cand[0]['p']=p
            if len(crs)==1 and crs[0]['p'] is None and re.search(r'ART',allt):crs[0]['p']=1
            out.append({'n':e['n'],'b':fake['b'],'c':fake['c'],'g':fake['g'],'x':fake['x'],'fase':'','m':fake['m'],'cr':crs,'_h':h})
            continue
        fake=sx.norm([{'n':e['n'],'hdr':h,'cols':[0],'cr':{},'plc':[],'serie':None}])[0]
        nser=len(e['blocks'])
        for bi,b in enumerate(e['blocks']):
            crs=[]
            for txt in b['txt']:
                club,nm,p,cox=crew(txt)
                if not club and not nm:continue
                cl=sx.club(club)
                crs.append({'cl':cl or '?'+club,'p':p,'rw':nm})
            if len(crs)==1 and crs[0]['p'] is None and re.search(r'ART',' '.join(b['txt'])):crs[0]['p']=1
            fase='' if nser==1 else 'Serie %d'%(bi+1)
            if re.search(r'Final\s*B',h,re.I):fase='Final B'
            out.append({'n':e['n'],'b':fake['b'],'c':fake['c'],'g':fake['g'],'x':fake['x'],'fase':fase,'m':fake['m'],'cr':crs,'_h':h})
    return out
if __name__=='__main__':
    for e in norm(parse(sys.argv[1])):
        print('#',e['n'],e['b'],e['c'],e['g'],e['x'],e['fase'],e['m'],'|',e['_h'][:80])
        for x in e['cr']:print('    ',x['p'],x['cl'],x['rw'])
