import json,re,unicodedata,collections
d=json.load(open('worldrowing_arg.json'));O=d['OUT']
PA={'AIN':'Atletas neutrales','ALB':'Albania','ALG':'Argelia','ANG':'Angola','ARG':'Argentina','ARM':'Armenia','AUS':'Australia','AUT':'Austria','AZE':'Azerbaiyán','BAH':'Bahamas','BEL':'Bélgica','BEN':'Benín','BER':'Bermudas','BLR':'Bielorrusia','BRA':'Brasil','BUL':'Bulgaria','CAN':'Canadá','CHI':'Chile','CHN':'China','COL':'Colombia','CRO':'Croacia','CUB':'Cuba','CYP':'Chipre','CZE':'República Checa','DEN':'Dinamarca','EGY':'Egipto','ESA':'El Salvador','ESP':'España','EST':'Estonia','FIN':'Finlandia','FRA':'Francia','FRG':'Alemania Occidental','GBR':'Gran Bretaña','GEO':'Georgia','GER':'Alemania','GRE':'Grecia','GUA':'Guatemala','HKG':'Hong Kong','HUN':'Hungría','INA':'Indonesia','INB':'India B','IND':'India','IRI':'Irán','IRL':'Irlanda','IRQ':'Irak','ISL':'Islandia','ISR':'Israel','ITA':'Italia','JPN':'Japón','KAZ':'Kazajistán','KEN':'Kenia','KOR':'Corea del Sur','KSA':'Arabia Saudita','LAT':'Letonia','LBA':'Libia','LBN':'Líbano','LTU':'Lituania','MAR':'Marruecos','MAS':'Malasia','MDA':'Moldavia','MEX':'México','MKD':'Macedonia del Norte','MON':'Mónaco','NCA':'Nicaragua','NED':'Países Bajos','NGR':'Nigeria','NOR':'Noruega','NZL':'Nueva Zelanda','PAK':'Pakistán','PAN':'Panamá','PAR':'Paraguay','PER':'Perú','PHI':'Filipinas','PLE':'Palestina','POL':'Polonia','POR':'Portugal','PRK':'Corea del Norte','PUR':'Puerto Rico','QAT':'Catar','ROU':'Rumania','RSA':'Sudáfrica','RUS':'Rusia','SCG':'Serbia y Montenegro','SEN':'Senegal','SGP':'Singapur','SLO':'Eslovenia','SRB':'Serbia','SRI':'Sri Lanka','SUI':'Suiza','SVK':'Eslovaquia','SWE':'Suecia','TCH':'Checoslovaquia','THA':'Tailandia','TOG':'Togo','TPE':'Taipéi Chino','TTO':'Trinidad y Tobago','TUN':'Túnez','TUR':'Turquía','UAE':'Emiratos Árabes','UGA':'Uganda','UKR':'Ucrania','URS':'Unión Soviética','URU':'Uruguay','USA':'Estados Unidos','UZB':'Uzbekistán','VAN':'Vanuatu','VEN':'Venezuela','VIE':'Vietnam','YUG':'Yugoslavia','ZAM':'Zambia','ZIM':'Zimbabue'}
def slug(s):return re.sub(r'[^a-z0-9]+','-',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).strip('-')
PART={'de','la','del','los','las','da','dos','van','der','y'}
def tc(w):return '-'.join(p.capitalize() for p in w.split('-'))
def person(n):
    if not n:return None
    if ',' in n:s,g=n.split(',',1)
    else:
        t=n.split();s=' '.join(x for x in t if x.isupper() and len(x)>1);g=' '.join(x for x in t if not(x.isupper() and len(x)>1))
    s=' '.join(tc(w.lower()) if True else w for w in s.split());g=' '.join(tc(w.lower()) if w.isupper() else w for w in g.split())
    return (g.strip()+' '+s.strip()).strip()
def tsec(t):
    if not t or not re.match(r'^\d{2}:\d{2}:\d{2}\.\d+$',t):return None
    h,m,s=t.split(':');v=int(h)*3600+int(m)*60+float(s);return round(v,2) if v>0 else None
def boat(ev):
    e=ev.lower()
    for k,b in [('quadruple sculls','4x'),('double sculls','2x'),('single sculls','1x'),('coxed pair','2+'),('coxed four','4+'),('eight','8+'),('pair','2-'),('four','4-')]:
        if k in e:return b
def gen(ev):return 'X' if re.search(r'mixed',ev,re.I) else 'F' if re.search(r"women",ev,re.I) else 'M'
def cat(ev,comp):
    if re.search(r'\b(PR\d|AS|TA|LTA)\b',ev):return 'pr'
    if re.search(r'U23|Under 23|U-23',ev+' '+comp):return 'b'
    if re.search(r'U19|Junior|Under 19|Youth',ev+' '+comp):return 'jun'
    return 'sen'
def phase(n,ev):
    t=n.replace(ev,'').strip()
    t=re.sub(r"^.*?(Heat|Repechage|Final|Semifinal)",r"\1",t) if ' - ' in t else t
    m=re.match(r'^(?:Heat\s*)?[HE]?\s*(\d+)$',t) or re.match(r'^Heat\s*[HE]?\s*(\d+)$',t)
    if re.match(r'^(H|Heat\s*E?|Heat\s*H)\s*\d+$',t):return 'Eliminatoria '+re.findall(r'\d+',t)[0]
    if re.match(r'^(R|Repechage)(\s*R?\s*\d+)?$',t):k=re.findall(r'\d+',t);return 'Repechaje'+(' '+k[0] if k else '')
    if re.match(r'^(Q|Quarterfinal)\s*\d+$',t):return 'Cuartos de final '+re.findall(r'\d+',t)[0]
    m=re.match(r'^(?:S|Semifinal\s*)([A-F](?:/[A-F])*)?\s*(\d+)?$',t)
    if m and t[0]=='S':return 'Semifinal '+((m.group(1) or '')+' '+(m.group(2) or '')).strip()
    m=re.match(r'^(?:Final\s*F?|F)([A-F])?$',t)
    if m:return 'Final '+(m.group(1) or 'A')
    if t in('X',) or t.startswith('Preliminary'):return 'Preliminar'
    if t=='TT':return 'Contrarreloj'
    return t or 'Final A'
def compname(n,y):
    if re.search(r'Youth Olympic',n):return 'Juegos Olímpicos de la Juventud'
    if re.search(r'Paralympic Games|Paralympics',n):return 'Juegos Paralímpicos'
    if re.search(r'Olympic Games',n):return 'Juegos Olímpicos'
    if re.search(r'Americas Olympic',n):return 'Preolímpico de las Américas'
    if re.search(r'Final Paralympic',n):return 'Preparalímpico mundial'
    if re.search(r'Olympic.*Qualification|Qualification.*Olympic',n):return 'Preolímpico mundial'
    if re.search(r'Cup\s*(I{1,3}|IV|V)\b',n):return 'Copa del Mundo '+re.search(r'Cup\s*(I{1,3}|IV|V)\b',n).group(1)
    if re.search(r'Under 23|U-23|U23',n):return 'Mundial Sub 23'
    if re.search(r'Junior|Under 19',n):return 'Mundial Sub 19'
    if re.search(r'International Competitions',n):return 'Mundial de categorías no olímpicas'
    if re.search(r'World Rowing Championships',n):return 'Mundial de Remo'
    return None
out=[];skip=collections.Counter()
for c in O:
    base=compname(c['n'],c['y'])
    if not base:skip[c['n']]+=1;continue
    yn=re.match(r'(\d{4})',c['n']).group(1)
    name=base+' '+yn;rid=slug(name)
    venue=c['n'].split(' - ',1)[1].split('/')[-1].strip() if ' - ' in c['n'] else ''
    evs=[];n=0
    races=sorted(c['races'],key=lambda r:r['d'] or '')
    for r in races:
        if re.search(r'Coastal|Solo',r['ev']):continue
        b=boat(r['ev'])
        if not b:skip['bote '+r['ev']]+=1;continue
        n+=1;e={'n':n,'b':b,'c':cat(r['ev'],c['n']),'g':gen(r['ev']),'x':'Peso ligero' if 'Lightweight' in r['ev'] else (re.search(r'\b(PR\d|AS|TA|LTA)\b',r['ev']).group(1) if cat(r['ev'],c['n'])=='pr' else ''),'fase':phase(r['n'],r['ev']),'m':(1000 if ('Youth' in c['n'] and yn in('2010','2014')) or (cat(r['ev'],c['n'])=='pr' and int(yn)<=2016) else 500 if 'Youth' in c['n'] else 2000),'dia':(r['d'] or '')[:10],'cr':[]}
        for bt in sorted(r['b'],key=lambda x:(x['r'] or 99)):
            code=bt['c'] or '???'
            x={'cl':code.lower(),'l':str(bt['l'] or ''),'p':bt['r'] if bt['r'] else None,'rw':[]}
            t=tsec(bt['t']);
            if t:x['t']=t
            if not x['p']:x['st']='N/P'
            if code=='ARG' and bt.get('a'):
                for pos,nm in sorted(bt['a'],key=lambda a:(a[0]=='c',str(a[0]))):
                    p=person(nm)
                    if not p:continue
                    if pos=='c':x['cox']=p
                    else:x['rw'].append(p)
            evs.append(e) if False else None
            e['cr'].append(x)
        evs.append(e)
    if not evs:continue
    R={'id':rid,'n':name+(' ('+venue+')' if venue else ''),'d':c['s'][:10],'d2':(c['e'] or c['s'])[:10],'p':venue,'k':'Internacional','m':2000,'fuente':'World Rowing (worldrowing.com), resultados oficiales de la federación internacional','ev':evs}
    out.append(R)
ids=collections.Counter(r['id'] for r in out);print('dup ids',[k for k,v in ids.items() if v>1])
print(len(out),sum(len(r['ev']) for r in out),skip)
json.dump(out,open('regs.json','w'),ensure_ascii=False)
ph=collections.Counter(e['fase'] for r in out for e in r['ev']);print(ph.most_common(30))
r=[r for r in out if r['id']=='mundial-de-remo-2023'][0];print(r['n'],r['d']);e=r['ev'][0];print({k:v for k,v in e.items() if k!='cr'},[x for x in e['cr'] if x['cl']=='arg'])
