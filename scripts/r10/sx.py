# Parser de planillas "sorteo-oficiales" (AARA) en xls/xlsx, 2010-2012
import re,sys,json,unicodedata,openpyxl,xlrd
IX=json.load(open('/home/claude/ampollados/public/data/index.json'))
def nz(s):return re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower()).strip()
CN={nz(v['n']):k for k,v in IX['clubes'].items()}
ALIAS={'club nautico zarate':'cnz','club remeros escandinavos':'cre','club de remo teutonia':'crt','club regatas la plata':'crlp','club regatas rosario':'crr','club regatas la marina':'crlm',
'club regatas america':'cra','club regatas hispano americano':'crha','club regatas santa fe':'crsf','club regatas corrientes':'crc','club regatas concordia':'crcon','club regatas san nicolas':'crsn',
'club regatas bariloche':'crb','club regatas uruguay':'cru','club regatas gualeguaychu':'crg','prefectura naval argentina':'pna','escuela naval militar':'enm','yacht club puerto madero':'ycpm',
'club nautico el timon':'cnet','club nautico hacoaj':'cnh','club canottieri italiani':'cci','club suizo de buenos aires':'csdba','club suizo buenos aires':'csdba','club de remeros mercedes':'crmer',
'club remeros alberdi':'cralb','club de remeros alberdi':'cralb','asociacion cordobesa de remo':'acr','club nautico villa constitucion':'cnvc','escuela tupa':'tupa','club villa constitucion':'cnvc','nautico mar del plata':'cnmp','c n villa constitucion':'cnvc','escuela de remo tupa':'tupa',
'club act acuaticas atlantis':'caaa','club de actividades acuaticas atlantis':'caaa','bigornia club':'bigornia','club nautico mar del plata':'cnmp','club mendoza de regatas':'cmr','parana rowing club':'prc',
'rosario rowing club':'rrc','nahuel rowing club':'nrc','rowing club argentino':'rca','buenos aires rowing club':'barc','tigre boat club':'tbc','campana boat club':'cbc','club san fernando':'csf',
'colonia rowing club':'colonia','c regatas san nicolas':'crsn','yacht club pto madero':'ycpm','club regatas san nicolas':'crsn','escuela tupa':'tupa','montevideo rowing club':'mrc','carmelo rowing club':'carmelo','club nautico ensenada':'cne','club de regatas lima':'crlima','club regatas olimpo':'cro'}
def club(s):
    k=nz(re.sub(r'\b(NO|ART.*|"?[AB]"?)$','',str(s).strip()))
    k=re.sub(r'\s+',' ',k)
    for a,b in sorted(ALIAS.items(),key=lambda t:-len(t[0])):
        if k.startswith(a):return b
    if k in CN:return CN[k]
    for n,c in CN.items():
        if n and (k.startswith(n) or n.startswith(k) and len(k)>10):return c
    return None
CAT=[('menor','men'),('junior','jun'),('juvenil','jun'),('sub 23','b'),('sub23','b'),('peso ligero','senpl'),('senior b','b'),('senior','sen'),('master','mas'),('veterano','mas'),('intermedia','int'),('inicial','ini'),('sub 16','s16'),('sub-16','s16'),('sub16','s16'),('sub 14','s14'),('sub-14','s14'),('sub14','s14'),('sub 12','s12'),('libre','lib'),('adaptado','pr'),('cadete','s14'),('novicio','nov'),('novicios','nov')]
def rows_of(f):
    if f.endswith('xlsx'):
        wb=openpyxl.load_workbook(f,data_only=True);ws=wb[wb.sheetnames[0]]
        return [list(r) for r in ws.iter_rows(values_only=True)]
    b=xlrd.open_workbook(f);s=b.sheet_by_index(0);return [s.row_values(i) for i in range(s.nrows)]
def parse(f):
    R=rows_of(f);EV=[];cur=None
    def flush():
        if cur and cur.get('cols'):EV.append(cur)
    i=0
    while i<len(R):
        r=['' if c is None else c for c in R[i]];txt=[str(c).strip() for c in r]
        line=' '.join(t for t in txt if t)
        m=re.search(r'Prueba\s*N?º?\s*(\d+)',line)
        if m and ('metros' in line or re.search(r'\(|[MWX]\d[x\-+]|\d[xX\-+]\s*[mfMF]',line)):
            flush();cur={'n':int(m.group(1)),'hdr':line,'cols':None,'cr':{},'pl':{},'plc':[]};i+=1;continue
        if cur is None:i+=1;continue
        mf=re.search(r'(FINAL\s*[A-D]|SERIE\s*\d|\d\s*°\s*SERIE|REPECHAJE)',line,re.I) or (re.match(r'^HORA\b',line,re.I) and len(line)<40 and re.match(r'HORA',line,re.I))
        if mf and cur.get('cols') and cur['cr'] and any(v['rw'] for v in cur['cr'].values()) and not any(t.startswith('Cancha') for t in txt):
            cols=cur['cols'];flush();ft=mf.group(1) if hasattr(mf,'group') and mf.lastindex else 'SERIE %d'%(int(re.search(r'(\d)',cur.get('fasetxt') or 'SERIE 1').group(1))+1);cur={'n':cur['n'],'hdr':cur['hdr'],'cols':cols,'cr':{},'pl':{},'plc':[],'fasetxt':ft}
            i+=1
            while i<len(R) and not any(str(c or '').strip() for c in R[i]):i+=1
            r2=['' if c is None else str(c).strip() for c in R[i]]
            if any(t.startswith('Cancha') for t in r2):continue
            for j in cols:cur['cr'][j]={'club':r2[j] if j<len(r2) else '','rw':[],'p':None,'art3':False,'t':None}
            i+=1;continue
        if mf and hasattr(mf,'lastindex') and mf.lastindex and not cur.get('fasetxt'):cur['fasetxt']=mf.group(1)
        if re.fullmatch(r'Serie\s*\d',line.strip(),re.I) and not cur.get('fasetxt'):cur['fasetxt']=line.strip()
        if any(t.startswith('Cancha') for t in txt):
            cur['cols']=[j for j,t in enumerate(txt) if t.startswith('Cancha')]
            cur['serie']=re.search(r'Serie\s*(\d)',line).group(1) if re.search(r'Serie\s*(\d)',line) else cur.get('serie')
            # siguiente fila: clubes
            i+=1
            while i<len(R) and (not any(str(c or '').strip() for c in R[i]) or all(str(c or '').strip().startswith('Cancha') or not str(c or '').strip() for c in R[i])):i+=1
            r2=['' if c is None else str(c).strip() for c in R[i]] if i<len(R) else []
            for k,j in enumerate(cur['cols']):
                v=r2[j] if j<len(r2) else ''
                cur['cr'][j]={'club':v,'rw':[],'p':None,'art3':'ART' in ' '.join(r2).upper() and len(cur['cols'])==1,'t':None}
            i+=1;continue
        if cur['cols']:
            for j in cur['cols']:
                v=txt[j] if j<len(txt) else ''
                if not v:continue
                mm=re.match(r'^(\d)\.\s*(.+)$',v) or re.match(r'^T\.\s*(.+)$',v)
                if re.match(r'^(\d)\.\s',v):
                    nm=re.sub(r'\s*-\s*\d+\s*$','',re.sub(r'^\d\.\s*','',v)).strip()
                    for part in re.split(r';\s*\d\.\s*|\s+\d\.\s+',nm):cur['cr'][j]['rw'].append(re.sub(r'\s*-\s*\d+.*$','',part).strip())
                elif re.match(r'^(T|Tim)\.?\s*:?\s*\S',v) and not v.startswith('Tiempo'):cur['cr'][j]['cox']=re.sub(r'\s*-\s*\d+.*$','',re.sub(r'^(T|Tim)\.?\s*:?\s*','',v)).strip()
                elif re.match(r'^Puesto\s*:\s*(\d+)',v):cur['cr'][j]['p']=int(re.match(r'^Puesto\s*:\s*(\d+)',v).group(1))
                elif re.match(r'^Puesto\s*:\s*(N/?F|N/?P|NO|DES|AB)',v,re.I):cur['cr'][j]['st']=v.split(':')[1].strip()
                elif re.match(r'^Puesto\s*(\d)\s*:\s*(.+)$',v):
                    mp=re.match(r'^Puesto\s*(\d)\s*:\s*(.+)$',v);cur['plc'].append((int(mp.group(1)),mp.group(2)))
                elif re.fullmatch(r'(\d)\s*[°º]',v):cur['cr'][j]['p']=int(v[0])
                elif re.match(r'^(\d)\s*[°º-]\s*\S',v):cur['plc'].append((int(v[0]),re.sub(r'^\d\s*[°º-]\s*','',v)))
                elif re.fullmatch(r'0\.\d+',v):cur['cr'][j]['t']=round(float(v)*86400/60,2)
            # place cells not under cancha columns
            for j,v in enumerate(txt):
                if j in cur['cols']:continue
                if re.match(r'^Puesto\s*(\d)\s*:\s*(.+)$',v):
                    mp=re.match(r'^Puesto\s*(\d)\s*:\s*(.+)$',v);cur['plc'].append((int(mp.group(1)),mp.group(2)))
        i+=1
    flush()
    return EV
def norm(EV):
    out=[]
    for e in EV:
        h=e['hdr'];desc=h.lower()
        mb=re.search(r'\b(\d)\s*([xX\-+])\s*([mfMFwW])?\b',h) or re.search(r'(?:MEN|JUN|INI|INT|SEN|MAS|BL|B|L|SUB\d\d|S\d\d)?[MWX](\d)([x\-+])',h)
        b=(mb.group(1)+mb.group(2).lower()) if mb else '?'
        if b=='8+' or '8+' in h:b='8+'
        g='F' if re.search(r'femen|damas|\b\d[x\-+]\s*f\b|W\d',h,re.I) else 'X' if re.search(r'mixto',h,re.I) else 'M'
        c='?'
        for k,v in CAT:
            if k in desc:c=v;break
        x=''
        if c=='senpl':c,x='sen','Peso ligero'
        if c=='int':c,x='sen','Intermedia'
        if c=='ini':c,x='sen','Inicial'
        if 'escuela' in desc and c in ('?','sen'):c,x='sen','Escuela'
        if c=='b' and 'ligero' in desc:x='Peso ligero'
        if c=='mas':
            mc=re.search(r'Categ\w*\s*([A-G](?:\s*[,y+]\s*[A-G])*)|"([A-G][^"]*)"',h)
            if mc:x='Cat. '+'+'.join(re.findall(r'[A-G]',mc.group(0)))
        mm=re.search(r'([\d.]+)\s*metros',h);m=int(mm.group(1).replace('.','')) if mm else None
        crs=[]
        for j,x_ in e['cr'].items():
            cl=club(x_['club'])
            if not x_['rw']:continue
            def tc(n):
                n=re.sub(r'\s+',' ',n).strip()
                return ' '.join(w.capitalize() if (w.isupper() or w.islower()) and len(w)>1 else w for w in n.split())
            x_['rw']=[tc(n) for n in x_['rw'] if n]
            if x_.get('cox'):x_['cox']=tc(x_['cox'])
            crs.append({'cl':cl or '?'+x_['club'],'p':x_['p'],'rw':x_['rw'],**({'cox':x_['cox']} if x_.get('cox') else {}),**({'t':x_['t']} if x_.get('t') else {}),'_raw':x_['club'],'_st':x_.get('st')})
        for p,name in e['plc']:
            cl=club(name)
            cand=[c_ for c_ in crs if c_['cl']==cl and not c_['p']]
            if len(cand)>=1:cand[0]['p']=p
        if len(crs)==1 and not crs[0]['p']:crs[0]['p']=1
        ft=(e.get('fasetxt') or '').upper()
        fase=''
        if re.search(r'FINAL\s*([B-D])',ft):fase='Final '+re.search(r'FINAL\s*([B-D])',ft).group(1)
        elif re.search(r'SERIE',ft):fase='Serie '+re.search(r'(\d)',ft).group(1)
        elif 'REPECH' in ft:fase='Repechaje'
        elif e.get('serie'):fase='Serie '+e['serie']
        if not fase and re.search(r'ELIMINATORIA',h,re.I):fase='Serie 1'
        for c_ in crs:c_.pop('_raw');c_.pop('_st')
        out.append({'n':e['n'],'b':b,'c':c,'g':g,'x':x,'fase':fase,'m':m,'cr':sorted(crs,key=lambda z:(z['p'] is None,z['p'] or 0)),'_h':h})
    # serie única => final
    from collections import Counter
    cnt=Counter(e['n'] for e in out)
    for e in out:
        if cnt[e['n']]==1 and e['fase'].startswith('Serie'):e['fase']=''
    return out
if __name__=='__main__':
    ev=norm(parse(sys.argv[1]))
    for e in ev:
        print('#',e['n'],e['b'],e['c'],e['g'],e['x'],e['fase'],e['m'],'|',e['_h'][:70])
        for x in e['cr']:print('    ',x['p'],x['cl'],x['rw'],x.get('cox',''))
