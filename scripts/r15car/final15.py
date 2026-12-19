import json,re,unicodedata
d=json.load(open('raw15.json'))
IX=json.load(open('/home/claude/ampollados/public/data/index.json'))
def nz(s):return re.sub(r'[^a-z ]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip()
BYN={nz(v['n']):k for k,v in IX['clubes'].items()}
CM={'Club Náutico Zárate':'cnz','5lub Náutico Zárate':'cnz','Buenos Aires Rowing Club':'barc','Club San Fernando':'csf','Tigre Boat Club':'tbc','Club de Remo Teutonia':'crt',
'Club Mendoza de Regatas':None,'Carmelo Rowing Club (Uruguay)':'carmelo','Carmelo Rowing Club (URU)':'carmelo','Club De Regatas Lima (Perú)':'crlima','Club De Regatas Lima':'crlima',
'Náutico Mar del Plata':'cnmp','Club Regatas Rosario':'crr','Club Regatas La Marina':'crlm','Club De Regatas La Marina':'crlm','CDE Inger (Chile)':'inger','Yacht y Golf Club Paraguayo (PAR)':'ygcp',
'Paraná Rowing Club':None,'Rosario Rowing Club':'rrc','Club Act. Acuáticas Atlantis':'caaa','Club Act, Acuáticas Atlantis':'caaa','Club De Regatas Miramar (Chile)':'crmiramar',
'Club Regatas La Plata':'crlp','Club Remeros Alberdi':'cralb','Club Remeros Mercedes (URU)':'crmer','Club Regatas Santa Fe':None,'Club Villa Constitución':'cnvc',
'Botafogo De Futebol E Regatas (Brasil)':'botafogo','Botafogo De Futebol e Regatas':'botafogo','Botafogo De Futebol E Regatas':'botafogo','Club De Regatas Sausalito (Chile)':'sausalito',
'Escuela Tupá':'tupa','Campana Boat Club':'cbc','Club Náutico El Timón':'cnet','Club Nacional De Regatas (URU)':'cnruy','C.D. Puerto Sajonia (PAR)':'cdps','C. de Remo Canottieri Italiano Concepción: Chile':'crci',
'Club de Remo Canottieri Italiano Concepción; Chile':'crci','Club de Remo Canottieri Italiano':'crci','Club Náutico Hacoaj':'cnh','Rowing Club Argentino':'rca','GMS Rowing Centre (EE.UU)':'usa','Montevideo Rowing Club (URU)':'mrc','C. de Remo Canottieri Italiano':'crci',
'Club Canottieri Italiani':'cci','Club Canottieri Itallani':'cci','C. Regatas San Nicolás':'crsn','Clubes Combinados (URU) Fuera de programa.':'uru','Bigornia Club':'bigornia',
'Club Suizo Buenos Aires':'csdba','Club Regatas Uruguay (Entre Rios)':None,'Club Regatas Corrientes':'crc','Asociación Cordobesa de Remo':'acr','Prefectura Naval':'pna',
'Club Salvadoreño (El Salvador)':'csalv','Club San Fernando (Combinado) [corre fuera de programa]':'csf'}
FIX={'Sathya Rodrguez':'Sathya Rodríguez','lara Contreras':'Iara Contreras','Jessica lvette Hemández Blanco':'Jessica Ivette Hernández Blanco','Emesto César Mackinnon':'Ernesto César Mackinnon',
'Femando Gutierrez':'Fernando Gutierrez','Mika Kraljev':'Milka Kraljev','Rubén Abijio Ensunza':'Rubén Atilio Ensunza','Rubén Atillo Ensunza':'Rubén Atilio Ensunza','Ellas Plres':'Elías Pires',
'Elias Pires':'Elías Pires','Franoo Lattuca':'Franco Lattuca','Nazareno Glusti':'Nazareno Giusti','Joaquín twan':'Joaquín Iwan','Rodrigo Hernán Murilo':'Rodrigo Hernán Murillo',
'Rodrigo Hemán Murillo':'Rodrigo Hernán Murillo','Pablo Nejandro Copa':'Pablo Alejandro Copa','Lucía Femanda Palermo':'Lucía Fernanda Palermo','Lucas Femández':'Lucas Fernández',
'Camíía Lucero Valle Granados':'Camila Lucero Valle Granados','Bruno Rosatli':'Bruno Rosati','lan Macarthy':'Ian Macarthy','Esteban Emesto De Bonis':'Esteban Ernesto De Bonis','Dawid Gordo':'David Gordo',
'Rosati Bruno':'Bruno Rosati','Duttweller Federico':'Federico Duttweiler','Galdón Martin':'Martín Galdón','Favaccio Carmelo Flavio David':'Carmelo Flavio David Favaccio','Robles Fernando':'Fernando Robles',
'Robles Javier':'Javier Robles','Bignasco Juan Ignacio':'Juan Ignacio Bignasco','Hoyos Tulian Mauro Nahuel':'Mauro Nahuel Hoyos Tulian','Hernan Eduardo Galdeano':'Hernán Eduardo Galdeano',
'Ignacio G. Hrynkiewicz':'Ignacio González Hrynkiewicz','Rubén Darío Geuna':'Rubén Dario Geuna','Agustin Diaz':'Agustín Díaz','Martin Lasserre':'Martín Lasserre','Ivan Germán Carino':'Iván Germán Carino'}
RC={'CSF':'csf','TBC':'tbc','RCA':'rca','BARC':'barc','CRA':'cra'}
CATS={'MEN':('men',''),'CAD':('s14',''),'J':('jun',''),'B':('b',''),'BL':('b','Peso ligero'),'L':('sen','Peso ligero'),'INT':('sen','Intermedia'),'INI':('sen','Inicial'),'MAS':('mas',''),'':('sen','')}
SEATS={'1x':1,'2x':2,'2-':2,'4x':4,'4-':4,'4+':4,'8+':8}
def meta(key):
    n,raw=key.split('|',1);n=int(n);r=raw.strip()
    cats='';m=re.search(r'Categor\w*\s+([A-G](?:\s*(?:,|y)\s*[A-G])*)',r,re.I)
    if m:cats='+'.join(re.findall(r'[A-G]',m.group(1)))
    ser=re.search(r'serie\s*(\d)',r,re.I)
    code=r.split()[-1] if not ser or 'MasM4x' not in r else 'MasM4x'
    if 'AS W1x' in r:return n,'pr','',"F",'1x',''
    if '1x TA M' in r:return n,'pr','',"M",'1x',''
    if '1x AS M' in r:return n,'pr','',"M",'1x',''
    if '2x LTA Mix' in r:return n,'pr','',"X",'2x',''
    code=code.replace('MasMix','MASX').replace('MasM','MASM').replace('m1X','M1x').replace('4X','4x')
    m=re.match(r'(MEN|CAD|INT|INI|MAS|BL|J|B|L|)(M|W|X)(\d[xX\-+]|8\+)$',code);assert m,(key,code)
    c,x=CATS[m.group(1)];g={'W':'F'}.get(m.group(2),m.group(2));b=m.group(3).replace('X','x')
    if cats:x='Cat. '+cats
    elif c=='mas' and ser:x='Serie '+ser.group(1)
    return n,c,x,g,b,raw
EV=[];miss=set()
for key,imgs in d.items():
    n,c,x,g,b,raw=meta(key)
    groups={}
    for im in sorted(imgs,key=lambda i:(i['row'],i['ro'],i['col'])):
        groups.setdefault(im['pl'] if im['pl'] is not None else 'c%d'%im['col'],[]).append(im)
    cr=[]
    for gk,xs in groups.items():
        txt='\n'.join(i['txt'] for i in sorted(xs,key=lambda i:(i['row'],i['ro'])))
        club=None;rw=[];rc=[];cox=None;sec='r'
        for ln in txt.split('\n'):
            ln=ln.strip()
            if not ln or re.match(r'^(m?M\s*[:0]|DNI|Mo$|Nt|Concepci)',ln):continue
            if ln.startswith('Suplente'):sec='s';continue
            if ln.startswith('Timonel'):sec='t';continue
            m=re.match(r'^\d+\s*[.,:-]\s*(.+?)\s*[-–]\s*\d+\s*(?:\((\w+)\))?\s*$',ln) or re.match(r'^()(Sebastián Fernández) - 31$',ln)
            if m:
                nm_=m.group(1) if m.lastindex==2 and m.group(1) else m.group(2) if not m.group(1) else m.group(1)
                nm_=re.sub(r'\s+',' ',nm_).strip();nm_=FIX.get(nm_,nm_)
                if sec=='t':cox=nm_
                elif sec=='r':rw.append(nm_);rc.append(RC.get(m.group(2)) if m.lastindex==2 and m.group(2) and m.group(2) in RC else None)
                continue
            if club is None:club=ln
            elif not rw and not ln.startswith(('[','Fuera')):club+=' '+ln
            elif ln.startswith(('[','Fuera')):club+=' '+ln
        if club and 'Sausalito' in club and not rw:club='Club De Regatas Sausalito (Chile)';rw=['Sergio Humberto Cordova López'];rc=[None]
        if club:club=re.sub(r'\s*1\.$','',club).replace('Rosario Rowing Club 1.','Rosario Rowing Club')
        if not rw:continue
        code=CM.get(club,'?') 
        if code is None or code=='?':code=BYN.get(nz(club)) or {'Club Mendoza de Regatas':'cmr','Náutico Mar del Plata':'cnmp','Paraná Rowing Club':'prc','Club Regatas Santa Fe':'crsf','Club Regatas Uruguay (Entre Rios)':'cru'}.get(club)
        if not code:miss.add(club);code='?'
        e={'cl':code,'p':gk if isinstance(gk,int) else None,'rw':rw}
        if any(rc):e['rc']=[r or code for r in rc]
        if cox:e['cox']=cox
        if b.endswith('+') and not cox and len(rw)==SEATS[b]+1:e['cox']=rw.pop();e.pop('rc',None)
        if 'fuera de programa' in club.lower():e['p']=None;e['st']='F/P'
        cr.append(e)
    if n==69:cr.append({'cl':'gua','p':2,'rw':['Gunther Slowing']})
    cr.sort(key=lambda e:(e['p'] is None,e['p'] or 0))
    EV.append({'n':n,'b':b,'c':c,'g':g,'x':x,'fase':'','m':1000 if c in('mas','s14') else 2000,'cr':cr})
EV.sort(key=lambda e:(e['n'],e['x']))
print('miss',miss)
for e in EV:
    for cr in e['cr']:
        if len(cr['rw'])!=SEATS[e['b']]:print('seats',e['n'],e['b'],cr['cl'],cr['rw'])
d={'id':'campeonato-argentino-2015','n':'Campeonato Argentino de Remo 2015','d':'2015-10-17','d2':'2015-10-18','p':'Pista Nacional de Remo, Tigre','k':'Campeonato','m':2000,'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), resultados publicados por el organizador','ev':EV}
json.dump(d,open('car15.json','w'),ensure_ascii=False,indent=0)
print(len(EV),sum(len(e['cr']) for e in EV))
