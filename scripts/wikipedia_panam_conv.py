import json,re,collections,unicodedata,sys
d=json.load(open('/home/claude/wk/wiki_panam.json'));M=d['main'];E=d['ev']
def slug(s):return re.sub(r'[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).strip('-')
CODES=set(json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes'])
CN={'Argentina':'ARG','Brazil':'BRA','Chile':'CHI','Canada':'CAN','Cuba':'CUB','Mexico':'MEX','United States':'USA','United States of America':'USA','Uruguay':'URU','Peru':'PER','Paraguay':'PAR','Venezuela':'VEN','Colombia':'COL','Guatemala':'GUA','Ecuador':'ECU','El Salvador':'ESA','Puerto Rico':'PUR','Trinidad and Tobago':'TTO','Bolivia':'BOL','Panama':'PAN','Dominican Republic':'DOM','Nicaragua':'NCA'}
def clean_link(s):
    s=re.sub(r'<ref.*?(</ref>|/>)','',s,flags=re.S)
    s=re.sub(r"'''?",'',s)
    return s
def names(cell):
    c=clean_link(cell);cox=None;out=[]
    # quitar plantillas de bandera
    c=re.sub(r'\{\{[Ff]lag\w*\s*\|\s*[A-Z]{3}[^}]*\}\}','',c)
    c=re.sub(r'\{\{[A-Z]{3}\}\}','',c)
    parts=re.split(r'<br\s*/?>|,| & | and |\n',c)
    for p in parts:
        iscox='cox' in p.lower() or '(c)' in p
        m=re.search(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]',p)
        if m:n=(m.group(2) or m.group(1)).strip()
        else:
            n=re.sub(r'\{\{[^}]*\}\}|\(.*?\)','',p).strip(" '|\t")
            if not re.match(r"^[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ .'\-]+$",n or ''):continue
        n=re.sub(r'\s*\(.*?\)','',n).strip()
        if not n or n in CN or n.lower() in('details','no medal','and') or '#' in n:continue
        if iscox:cox=n
        else:out.append(n)
    return out,cox
def code(cell):
    m=re.search(r'\{\{\s*flag\w*\s*\|\s*([A-Z]{3})\s*[|}]',cell,re.I) or re.search(r'\{\{\s*flag\w*medalist\s*\|.*?\|\s*([A-Z]{3})\s*[|}]',cell,re.I|re.S) or re.search(r'\{\{([A-Z]{3})\}\}',cell)
    return m.group(1) if m else None
def boat(lbl):
    l=lbl.lower().replace('-oared shells','').replace('shells','')
    lw='lightweight' in l
    for k,b in [('quadruple','4x'),('quad','4x'),('double','2x'),('single','1x'),('coxed pair','2+'),('coxless pair','2-'),('coxed four','4+'),('coxless four','4-'),('eight','8+'),('pairs','2-'),('pair','2-'),('fours','4-'),('four','4-')]:
        if k in l:return b,lw
    m=re.search(r'\b[mw]?(1x|2x|4x|2-|2−|2\+|4-|4−|4\+|8\+)',l)
    if m:return m.group(1).replace('−','-'),lw
    return None,lw
def gen(lbl,ctx):
    for s in (lbl.lower(),ctx.lower()):
        if 'mixed' in s:return 'X'
        if re.search(r"\bwomen|\bw\d",s):return 'F'
        if re.search(r"\bmen\b|\bmen's|\bm\d",s):return 'M'
    s=''
    if 'mixed' in s:return 'X'
    if "women" in s or re.search(r'\bw\d',lbl.lower()):return 'F'
    return 'M'
def tsec(t):
    t=(t or '').strip().replace(',','.')
    t=re.sub(r'^(\d+):(\d{2}):(\d{2})$',r'\1:\2.\3',t)
    m=re.match(r'^(\d+):(\d{2}(?:\.\d+)?)$',t)
    return round(int(m.group(1))*60+float(m.group(2)),2) if m else None
def rank(c):
    c=c.strip();m=re.search(r'(gold|silver|bronze)0?(\d)',c,re.I)
    if m:return int(m.group(2))
    m=re.match(r'^(\d+)',re.sub(r'^align=\w+\s*\|','',c).strip())
    return int(m.group(1)) if m else None
def cells(row):
    out=[]
    for line in row.split('\n'):
        line=line.strip()
        if not line or line.startswith('|-') or line.startswith('|}') or line.startswith('{|') or line.startswith('|+'):continue
        if line[0] in '|!':
            for c in re.split(r'\|\||!!',line[1:]):out.append(c)
        elif out:out[-1]+='\n'+line
    # quitar atributos tipo align=left|
    res=[]
    for c in out:
        m=re.match(r'^\s*(?:align|style|bgcolor|colspan|rowspan)[^|\[{]*\|(.*)$',c,re.S)
        res.append(m.group(1) if m else c)
    return res
def phase(h):
    h=h.strip();hl=h.lower()
    m=re.match(r'heat\s*(\d+)',hl)
    if m:return 'Eliminatoria '+m.group(1)
    if hl in('heats','heat'):return 'Eliminatoria'
    m=re.match(r'repechages?\s*(\d+)?',hl)
    if m:return 'Repechaje'+(' '+m.group(1) if m.group(1) else '')
    m=re.match(r'semifinals?\s*([a-f/]+)?\s*(\d+)?',hl)
    if m:return ('Semifinal '+((m.group(1) or '').upper()+' '+(m.group(2) or '')).strip()).strip()
    m=re.match(r'finals?\s*([a-f])?$',hl)
    if m:return 'Final '+(m.group(1) or 'A').upper()
    if 'race for lanes' in hl or 'preliminary' in hl:return 'Preliminar'
    return None
def parse_event_page(w):
    evs=[];cur=None
    for blk in re.split(r'(^={2,4}[^=\n]+={2,4}\s*$)',w,flags=re.M):
        m=re.match(r'^={2,4}\s*([^=]+?)\s*={2,4}',blk)
        if m:cur=phase(m.group(1));continue
        if not cur:continue
        for tb in re.findall(r'\{\|.*?\n\|\}',blk,re.S):
            rows=re.split(r'\n\|-[^\n]*',tb)
            hdr=[];crs=[]
            for r in rows:
                cs=cells(r)
                if not cs:continue
                if '!' in r.split('\n')[0] or (r.strip().startswith('!') ) or any(x.strip().lower() in('rank','rowers','country','time','notes','athletes','nation') for x in cs) and not code(r):
                    if any(x.strip().lower() in ('rank','time') for x in cs):hdr=[x.strip().lower() for x in cs]
                    continue
                if not hdr:continue
                def col(*ns):
                    for n in ns:
                        if n in hdr:i=hdr.index(n);return cs[i] if i<len(cs) else ''
                    return ''
                cc=code(r)
                if not cc:continue
                rw,cox=names(col('rowers','athletes','rower','athlete','name'))
                x={'cl':{'NIC':'NCA'}.get(cc,cc).lower(),'p':rank(col('rank','place','pos')),'rw':rw}
                t=tsec(re.sub(r'<.*?>|\{\{.*?\}\}|\[\[.*?\]\]','',col('time')))
                if t:x['t']=t
                if cox:x['cox']=cox
                nt=col('notes').strip()
                if re.search(r'\bDNS\b|\bDNF\b|\bDSQ\b|\bDQ\b',nt+col('time')):x['st']=re.search(r'DNS|DNF|DSQ|DQ',nt+col('time')).group(0);x.pop('p',None) if x.get('p') is None else None
                crs.append(x)
            if crs:evs.append((cur,crs))
    return evs
def medal_table(w):
    """filas de MedalistTable -> [(label,gender_ctx,[cell1,cell2,cell3], times)]"""
    out=[]
    for tm in re.finditer(r'\{\|\s*\{\{MedalistTable.*?\n\|\}',w,re.S):
        tb=tm.group(0);hs=[h for h in re.findall(r'^=+\s*([^=\n]+?)\s*=+\s*$',w[:tm.start()],re.M) if re.search(r'\b(men|women|mixed)\b',h,re.I)];ctx=hs[-1] if hs else ''
        sub=''
        for r in re.split(r'\n\|-[^\n]*',tb)[1:]:
            if 'colspan' in r and re.search(r"Men|Women|Mixed",r):
                sub=re.search(r"(Women|Men|Mixed)",r).group(1);continue
            lines=r.strip()
            if not lines:continue
            # celdas: separar por líneas que arrancan con | o !, y || inline
            cs=[];
            for line in lines.split('\n'):
                line=line.strip()
                if not line:continue
                if line[0] in '|!':cs+=re.split(r'\s*\|\|\s*',line[1:])
                elif cs:cs[-1]+='\n'+line
            cs=[c for c in cs if c.strip()!='' or True]
            if len(cs)<2:continue
            lbl=re.sub(r'\{\{DetailsLink.*?\}\}|<ref.*?(</ref>|/>)|\{\{abbr\|[^|]*\|([^}]*)\}\}','\\2',cs[0],flags=re.S)
            lbl=re.sub(r"\[\[[^\]|]*\|details\]\]|''+|<br\s*/?>|\[\[|\]\]|\{\{Nowrap\|([^}]*)\}\}",' \\1 ',lbl,flags=re.I);lbl=re.sub(r'\s+',' ',lbl).strip()
            rest=cs[1:];times=[None]*3
            # formato con tiempos (2022): celda, tiempo, celda, tiempo...
            if len(rest)>=6 and all(tsec(rest[i].strip()) or rest[i].strip()=='' for i in (1,3,5)):
                times=[tsec(rest[i].strip()) for i in (1,3,5)];rest=[rest[0],rest[2],rest[4]]
            out.append((lbl,(sub if sub else '')+' '+ctx if sub else ctx,rest[:3],times))
    return out
COMP=[]
def add(rid,name,date,venue,evs,src):
    COMP.append({'id':rid,'n':name+(' ('+venue+')' if venue else ''),'d':date,'d2':date,'p':venue,'k':'Internacional','m':2000,'fuente':src,'ev':evs})
VEN={1951:('Buenos Aires, Argentina','1951-02-25'),1963:('São Paulo, Brasil','1963-04-20'),1971:('Cali, Colombia','1971-07-30'),1983:('Caracas, Venezuela','1983-08-14'),1987:('Indianápolis, Estados Unidos','1987-08-08'),1991:('La Habana, Cuba','1991-08-02'),1995:('Mar del Plata, Argentina','1995-03-11'),1999:('Winnipeg, Canadá','1999-07-23'),2003:('Santo Domingo, República Dominicana','2003-08-01'),2007:('Río de Janeiro, Brasil','2007-07-14'),2011:('Guadalajara, México','2011-10-15'),2015:('Toronto, Canadá','2015-07-11'),2019:('Lima, Perú','2019-08-06'),2023:('Santiago, Chile','2023-10-21'),2010:('Medellín, Colombia','2010-03-19'),2014:('Santiago, Chile','2014-03-07'),2022:('Asunción, Paraguay','2022-10-01')}
stats=collections.Counter()
for k,v in M.items():
    if not v:continue
    y=int(re.search(r'\d{4}',k).group(0));pan='Pan American' in k
    venue,date=VEN[y]
    evs=[];seen=set();n=0
    for lbl,ctx,cl,times in medal_table(v['w']):
        b,lw=boat(lbl)
        if not b:stats['nolbl '+lbl[:40]]+=1;continue
        g=gen(lbl,ctx)
        # página de la prueba
        det=None
        for cand in [x for x in v['l'] if ' – ' in x]:
            t=cand.split(' – ')[1].lower()
            if cand.split(' – ')[0]!=k:continue
            bb,ll=boat(t);gg=gen(t,'')
            if bb==b and ll==lw and gg==g and cand in E and 'MedalistTable' not in E[cand][:4000]:det=cand;break
        key=(b,lw,g)
        if key in seen:continue
        seen.add(key)
        base={'b':b,'c':'sen','g':g,'x':'Peso ligero' if lw else '','m':2000}
        if det:
            pe=parse_event_page(E[det])
            if pe and any(f.startswith('Final A') for f,_ in pe):
                for f,crs in pe:
                    n+=1;evs.append({'n':n,**base,'fase':f,'cr':crs})
                stats['full']+=1;continue
        crs=[]
        for i,c in enumerate(cl):
            cc=code(c)
            if not cc:
                m=re.search(r'\[\[([A-Z][a-z]+(?: [A-Z][a-z]+)*)\]\]',c)
                cc=CN.get(m.group(1)) if m else None
            if not cc:continue
            rw,cox=names(c)
            x={'cl':cc.lower(),'p':i+1,'rw':rw}
            if times[i]:x['t']=times[i]
            if cox:x['cox']=cox
            crs.append(x)
        if crs:n+=1;evs.append({'n':n,**base,'fase':'Final A','cr':crs});stats['podio']+=1
    if pan:add('juegos-panamericanos-'+str(y),'Juegos Panamericanos '+str(y),date,venue,evs,'Wikipedia (Rowing at the '+str(y)+' Pan American Games) y sus páginas por prueba')
    else:add('juegos-odesur-'+str(y),'Juegos Suramericanos ODESUR '+str(y),date,venue,evs,'Wikipedia (Rowing at the '+str(y)+' South American Games)')
FIXN={'Augusin Matias':'Agustín Matías Scenna','Sergio Abel Fernández':'Sergio Fernandez Gonzalez','Elina de Lourdes Urbano':'Elina Urbano','Joel Ajejandro':'Joel Alejandro Romero','Caludio Aguilla':'Claudio Aguilla','Natalia Pablo Rossi':'Natalio Pablo Rossi','Pedro Dickson':'Peter Dickson','Felicity Dickson':'Felicitas Lourdes Dickson','Marcos César Morales':'Marcos César Morales Sarmiento','Gustavo Pacheco':'Gustavo Pacheco Maestre'}
for c in COMP:
    for e in c['ev']:
        for x in e['cr']:
            x['rw']=[FIXN.get(n,n) for n in x['rw']]
            if x['cl']=='arg' and 'Infante' in x['rw'] and x.get('cox')=='Suarez':x['rw']=[n for n in x['rw'] if n!='Infante']+['Ariel Suárez'];x['cox']='Joel Infante'
SEATS={'1x':1,'2x':2,'2-':2,'2+':2,'4x':4,'4-':4,'4+':4,'8+':8}
for c in COMP:
    for e in c['ev']:
        for x in e['cr']:
            if '+' in e['b'] and not x.get('cox') and len(x['rw'])==SEATS[e['b']]+1:x['cox']=x['rw'].pop()
        if all(x.get('p') is None for x in e['cr']) and any(x.get('t') for x in e['cr']):
            for i,x in enumerate(sorted([x for x in e['cr'] if x.get('t')],key=lambda x:x['t'])):x['p']=i+1
        for x in e['cr']:
            if x.get('p') is None:x.pop('p',None);x.setdefault('st','N/P') if not x.get('t') else None
print(stats.most_common(20))
for c in COMP:
    ar=[(e['b'],e['g'],e['x'],e['fase'],x.get('p'),x['rw']) for e in c['ev'] for x in e['cr'] if x['cl']=='arg']
    print(c['id'],len(c['ev']),'ARG',len(ar),sum(1 for a in ar if a[3]=='Final A' and a[4] in(1,2,3)))
json.dump(COMP,open('/home/claude/wk/comps.json','w'),ensure_ascii=False)
