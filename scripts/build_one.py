import sys,json,subprocess,re,collections
sys.path.insert(0,'/home/claude/r26/py');sys.path.insert(0,'/home/claude/trav/py')
import trav as T,oldtrav,cab2
S='/home/claude/trav/src/';O='/home/claude/rcar/out/'
SRC='Calendario de Remo de Primera (resultadosregatas.blogspot.com), resultados publicados por el organizador'
MAPC={'cral':'cralb','crm':'crmer','mt':'emrt','lacr':'crl','lcr':'crl','csba':'csdba','escuelas técnicas raggio':'raggio','cral':'cral'}
# (clave, id, nombre, fecha, lugar, parser)
L=[('2015-nrc','travesia-nrc-2015','Travesía Copa Raúl Cassina (Nahuel Rowing Club)','2015-03-15','Tigre','old'),
('2015-cra','travesia-cra-2015','Travesía Copa Club de Regatas América','2015-04-19','Tigre','old'),
('2015-barc','travesia-barc-2015','Travesía BARC · Copa Miguel Estévez','2015-05-10','Tigre','old'),
('2015-csba','vuelta-isla-victoria-2015','Vuelta Isla Victoria (Club Suizo)','2015-07-09','Tigre','old'),
('2015-cnh','travesia-cnh-2015','Travesía Club Náutico Hacoaj · Copa Primavera','2015-09-20','Tigre','old'),
('2015-cci','zarate-tigre-2015','Regata Zárate-Tigre (CCI)','2015-10-11','Tigre','old'),
('2015-lcr','copa-jean-mermoz-2015',"Travesía Copa Jean Mermoz (L'Aviron)",'2015-11-08','Tigre','old'),
('2015-rca','travesia-rca-2015','Travesía RCA · Copa Mono Villa','2015-11-29','Tigre','old'),
('2016-nrc','travesia-nrc-2016','Travesía Copa Nahuel Rowing Club','2016-03-20','Tigre','old'),
('2016-cra','travesia-cra-2016','Travesía Copa Club de Regatas América','2016-05-15','Tigre','old'),
('2016-barc','travesia-barc-2016','Travesía BARC · Copa Miguel Estévez','2016-05-22','Tigre','old'),
('2016-tbc','travesia-tbc-2016','Travesía Tigre Boat Club · Copa Edward','2016-06-12','Tigre','old'),
('2016-csba','vuelta-isla-victoria-2016','Vuelta Isla Victoria (Club Suizo)','2016-07-10','Tigre','old'),
('2016-crlm','travesia-crlm-2016','Travesía CRLM · Vuelta Grande','2016-08-14','Tigre','old'),
('2016-cci','zarate-tigre-2016','Regata Zárate-Tigre (CCI)','2016-10-09','Tigre','old'),
('2016-rca','travesia-rca-2016','Travesía RCA · Copa Mono Villa','2016-11-27','Tigre','old'),
('2017-nrc','travesia-nrc-2017','Travesía Copa Nahuel Rowing Club','2017-03-19','Tigre','xls'),
('2017-cra','travesia-cra-2017','Travesía Copa Club de Regatas América','2017-04-23','Tigre','old'),
('2017-barc','travesia-barc-2017','Travesía BARC · Copa Miguel Estévez','2017-05-21','Tigre','xls'),
('2017-tbc','travesia-tbc-2017','Travesía Tigre Boat Club · Copa Edward','2017-06-11','Tigre','old'),
('2017-crha','travesia-crha-2017','Travesía CRHA · Copa Norberto Battaglia','2017-07-02','Tigre','xls'),
('2017-csba','vuelta-isla-victoria-2017','Vuelta Isla Victoria (Club Suizo)','2017-07-09','Tigre','old'),
('2017-crlm','travesia-crlm-2017','Travesía Copa Club de Regatas La Marina','2017-08-27','Tigre','old'),
('2017-lcr','copa-jean-mermoz-2017',"Travesía Copa Jean Mermoz (L'Aviron y CRE)",'2017-11-05','Tigre','old'),
('2017-cnh','travesia-cnh-2017','Travesía Club Náutico Hacoaj · Copa Primavera','2017-09-17','Tigre','old'),
('2017-mujer','regata-dia-de-la-mujer-rca-2017','Regata Día de la Mujer (RCA)','2017-03-05','Tigre','old'),
('2017-rca','travesia-rca-2017','Travesía RCA · Copa Mono Villa','2017-11-26','Tigre','old'),
('2019-nrc','travesia-nrc-2019','Travesía Copa Nahuel Rowing Club','2019-03-17','Tigre','new'),
('2019-cra','travesia-cra-2019','Travesía Copa Club de Regatas América','2019-04-14','Tigre','new'),
('2019-crha','travesia-crha-2019','Travesía CRHA · Copa Norberto Battaglia','2019-05-05','Tigre','new'),
('2019-cab','cabecera-de-rio-tbc-2019','Regata Cabecera de Río','2019-05-19','Tigre','cab'),
('2019-barc','travesia-barc-2019','Travesía BARC · Copa Miguel Estévez','2019-05-26','Tigre','new'),
('2019-tbc','travesia-tbc-2019','Travesía Tigre Boat Club · Copa Edward','2019-06-09','Tigre','new'),
('2019-csba','vuelta-isla-victoria-2019','Vuelta Isla Victoria (Club Suizo)','2019-07-09','Tigre','new'),
('2019-vam','vuelta-al-mundo-2019','Vuelta al Mundo (Club Remeros Alberdi)','2019-07-27','Rosario, Santa Fe','new'),
('2019-crlm','travesia-crlm-2019','Travesía CRLM · Copa Vuelta Grande','2019-08-18','Tigre','new'),
('2019-acr','vuelta-al-lago-2019','Vuelta al Lago','2019-09-01','Villa Carlos Paz, Córdoba','new'),
('2019-cbc','travesia-cbc-2019','Encuentro de Travesía Campana–Villa La Ñata (CBC)','2019-09-08','Campana, Buenos Aires','cbc'),
('2019-cnh','travesia-cnh-2019','Travesía Club Náutico Hacoaj · Copa Primavera','2019-09-15','Tigre','new'),
('2019-cre','encuentro-solidario-cre-2019','II Encuentro Solidario (Club de Remeros Escandinavos)','2019-09-22','Tigre','old'),
('2019-crsn','travesia-crsn-2019','Travesía 127° Aniversario CRSN','2019-09-29','San Nicolás, Buenos Aires','new'),
('2019-cci','zarate-tigre-2019','Regata Zárate-Tigre (CCI)','2019-10-13','Tigre','new'),
('2019-lcr','copa-jean-mermoz-2019',"Travesía Copa Jean Mermoz (L'Aviron)",'2019-11-18','Tigre','new'),
('2019-rca','travesia-rca-2019','Travesía RCA · Copa Mono Villa','2019-11-24','Tigre','new'),
('2019-cril','travesia-cril-2019','Travesía Centenario CRIL (Rosario–Villa Constitución)','2019-12-08','Villa Constitución, Santa Fe','new'),
('2020-dv8','doble-vuelta-del-ocho-2020','Doble Vuelta del Ocho (Paraná Rowing Club)','2020-02-23','Paraná, Entre Ríos','new'),
('2021-dv8','doble-vuelta-del-ocho-2021','Doble Vuelta del Ocho (Paraná Rowing Club)','2021-02-21','Paraná, Entre Ríos','new'),
('2021-nrc','travesia-nrc-2021','Travesía Copa Raúl Cassina (Nahuel Rowing Club)','2021-03-14','Tigre','new'),
('2021-cnma','travesia-cnma-2021','Travesía 37° Aniversario CNMA','2021-03-28','Rosario, Santa Fe','new'),
('2021-cra','travesia-cra-2021','Travesía Copa Club de Regatas América','2021-04-18','Tigre','new'),
('2021-cab','cabecera-de-rio-tbc-2021','Regata Cabecera de Río','2021-05-16','Tigre','cab'),
('2021-tbc','travesia-tbc-2021','Travesía Tigre Boat Club · Copa Edward','2021-06-13','Tigre','new'),
('2021-csba','vuelta-isla-victoria-2021','Vuelta Isla Victoria (Club Suizo)','2021-07-09','Tigre','new'),
('2021-crlm','travesia-crlm-2021','Travesía CRLM · Copa Jorge Petrecca','2021-08-15','Tigre','new'),
('2021-acr','vuelta-al-lago-2021','Vuelta al Lago','2021-08-29','Villa Carlos Paz, Córdoba','new'),
('2021-cnh','travesia-cnh-2021','Travesía Club Náutico Hacoaj · Copa Primavera','2021-09-05','Tigre','new'),
('2021-cbc','travesia-cbc-2021','Travesía Copa La Campanita (CBC)','2021-09-19','Campana, Buenos Aires','new'),
('2021-crsn','travesia-crsn-2021','Travesía 129° Aniversario CRSN · Vuelta por el Yaguarón','2021-09-26','San Nicolás, Buenos Aires','new'),
('2021-rca','travesia-rca-2021','Travesía RCA · Copa Mono Villa','2021-11-21','Tigre','new'),
('2021-vam','vuelta-al-mundo-2021','Vuelta al Mundo (Club Remeros Alberdi)','2021-12-05','Rosario, Santa Fe','new'),
('2021-lcr','copa-jean-mermoz-2021',"Travesía Copa Jean Mermoz (L'Aviron)",'2021-10-24','Tigre','new'),
('2013-nrc','travesia-nrc-2013','Travesía Copa Raúl Cassina (Nahuel Rowing Club)','2013-03-17','Tigre','xls'),
('2013-cra','travesia-cra-2013','Travesía Copa Club de Regatas América','2013-04-21','Tigre','old'),
('2013-barc','travesia-barc-2013','Travesía BARC · Copa Miguel Estévez','2013-05-12','Tigre','old'),
('2013-tbc','travesia-tbc-2013','Travesía Tigre Boat Club · Copa Edward','2013-06-30','Tigre','old'),
('2013-csba','vuelta-isla-victoria-2013','Vuelta Isla Victoria (Club Suizo)','2013-07-21','Tigre','old'),
('2013-crlm','travesia-crlm-2013','Travesía CRLM · Vuelta Grande','2013-08-18','Tigre','col'),
('2013-cnh','travesia-cnh-2013','Travesía Club Náutico Hacoaj · Copa Primavera','2013-09-01','Tigre','col'),
('2014-nrc','travesia-nrc-2014','Travesía Copa Raúl Cassina (Nahuel Rowing Club)','2014-03-16','Tigre','xls'),
('2014-cra','travesia-cra-2014','Travesía Copa Club de Regatas América','2014-04-06','Tigre','xls'),
('2014-barc','travesia-barc-2014','Travesía BARC · Copa Miguel Estévez','2014-05-11','Tigre','xls'),
('2014-tbc','travesia-tbc-2014','Travesía Tigre Boat Club · Copa Edward','2014-06-08','Tigre','xls'),
('2014-csba','vuelta-isla-victoria-2014','Vuelta Isla Victoria (Club Suizo)','2014-07-09','Tigre','xls'),
('2014-crlm','travesia-crlm-2014','Travesía CRLM · Vuelta Chica','2014-08-17','Tigre','xls'),
('2014-cnh','travesia-cnh-2014','Travesía Club Náutico Hacoaj · Copa Primavera','2014-09-21','Tigre','xls'),
('2014-cci','zarate-tigre-2014','Regata Zárate-Tigre (CCI)','2014-10-12','Tigre','xls'),
('2013-cci','zarate-tigre-2013','Regata Zárate-Tigre (CCI)','2013-10-13','Tigre','oldfix'),
('2013-rca','travesia-rca-2013','Travesía RCA · Copa Mono Villa','2013-11-24','Tigre','old'),
('2014-rca','travesia-rca-2014','Travesía RCA · Copa Mono Villa','2014-11-23','Tigre','old'),
('2005-cci','zarate-tigre-2005','Regata Zárate-Tigre (CCI)','2005-10-09','Tigre','xls'),
('2006-barc','travesia-barc-2006','Travesía BARC · Copa Miguel Estévez','2006-05-21','Tigre','xls'),
('2006-cci','zarate-tigre-2006','Regata Zárate-Tigre (CCI)','2006-10-08','Tigre','xls'),
('2006-rca','travesia-rca-2006','Travesía RCA · Copa Mono Villa','2006-11-12','Tigre','xls2'),
('2007-cra','travesia-cra-2007','Travesía Copa Club de Regatas América','2007-04-29','Tigre','old'),
('2007-barc','travesia-barc-2007','Travesía BARC · Copa Miguel Estévez','2007-05-27','Tigre','old'),
('2007-tbc','travesia-tbc-2007','Travesía Tigre Boat Club · Copa Edward','2007-06-18','Tigre','old'),
('2007-csba','vuelta-isla-victoria-2007','Vuelta Isla Victoria (Club Suizo)','2007-07-09','Tigre','old'),
('2007-crlm','travesia-crlm-2007','Travesía CRLM · Vuelta Grande Carlos Lando','2007-08-19','Tigre','old'),
('2007-cnh','travesia-cnh-2007','Travesía Club Náutico Hacoaj · Copa Primavera','2007-09-09','Tigre','old'),
('2007-cci','zarate-tigre-2007','Regata Zárate-Tigre (CCI)','2007-10-14','Tigre','old'),
('2007-rca','travesia-rca-2007','Travesía RCA · Copa Mono Villa','2007-11-11','Tigre','old'),
('2008-nrc','travesia-nrc-2008','Travesía Copa Raúl Cassina (Nahuel Rowing Club)','2008-03-30','Tigre','xls'),
('2008-cra','travesia-cra-2008','Travesía Copa Club de Regatas América','2008-04-27','Tigre','xls'),
('2008-barc','travesia-barc-2008','Travesía BARC · Copa Miguel Estévez','2008-05-25','Tigre','band'),
('2008-tbc','travesia-tbc-2008','Travesía Tigre Boat Club · Copa Edward','2008-06-16','Tigre','band'),
('2008-csba','vuelta-isla-victoria-2008','Vuelta Isla Victoria (Club Suizo)','2008-09-07','Tigre','band'),
('2008-crlm','travesia-crlm-2008','Travesía CRLM · Vuelta Grande','2008-08-17','Tigre','band'),
('2008-cnh','travesia-cnh-2008','Travesía Club Náutico Hacoaj · Copa Primavera','2008-09-14','Tigre','band'),
('2008-cci','zarate-tigre-2008','Regata Zárate-Tigre (CCI)','2008-10-12','Tigre','xls'),
('2008-lcr','copa-jean-mermoz-2008',"Travesía Copa Jean Mermoz (L'Aviron)",'2008-11-30','Tigre','xls'),
('2008-rca','travesia-rca-2008','Travesía RCA · Copa Mono Villa','2008-11-09','Tigre','band'),
('2009-nrc','travesia-nrc-2009','Travesía Copa Raúl Cassina (Nahuel Rowing Club)','2009-03-29','Tigre','xls'),
('2009-cra','travesia-cra-2009','Travesía Copa Club de Regatas América','2009-04-26','Tigre','xls'),
('2009-barc','travesia-barc-2009','Travesía BARC · Copa Miguel Estévez','2009-05-17','Tigre','xls'),
('2009-tbc','travesia-tbc-2009','Travesía Tigre Boat Club · Copa Edward','2009-06-15','Tigre','xls'),
('2009-csba','vuelta-isla-victoria-2009','Vuelta Isla Victoria (Club Suizo)','2009-08-30','Tigre','xls'),
('2009-crlm','travesia-crlm-2009','Travesía CRLM · Vuelta Grande','2009-08-16','Tigre','xls'),
('2009-cnh','travesia-cnh-2009','Travesía Club Náutico Hacoaj · Copa Primavera','2009-09-13','Tigre','xls'),
('2009-cci','zarate-tigre-2009','Regata Zárate-Tigre (CCI)','2009-10-11','Tigre','xls'),
('2009-lcr','copa-jean-mermoz-2009',"Travesía Copa Jean Mermoz (L'Aviron)",'2009-10-25','Tigre','xls'),
('2010-cra','travesia-cra-2010','Travesía Copa Challenger 88º Aniversario (Club de Regatas América)','2010-04-25','Tigre','xls'),
('2010-crlm','travesia-crlm-2010','Travesía CRLM · Copa Juan Pedro Cremer – Carlos Piñeiro','2010-08-15','Tigre','xls'),
('2010-lcr','copa-jean-mermoz-2010',"Travesía Copa Jean Mermoz (L'Aviron)",'2010-11-07','Tigre','xls'),
('2010-csba','vuelta-isla-victoria-2010','Vuelta Isla Victoria (Club Suizo)','2010-11-14','Tigre','xls'),
('2010-rca','travesia-rca-2010','Travesía RCA · Copa Mono Villa','2010-11-28','Tigre','xls'),
('2011-nrc','travesia-nrc-2011','Travesía Copa Nahuel Rowing Club','2011-03-20','Tigre','old'),
('2011-cra','travesia-cra-2011','Travesía Copa CRA 88º Aniversario','2011-04-17','Tigre','old'),
('2011-barc','travesia-barc-2011','Travesía BARC · Copa Miguel Estévez','2011-05-15','Tigre','xls'),
('2011-tbc','travesia-tbc-2011','Travesía Tigre Boat Club · Copa Edward','2011-06-20','Tigre','old'),
('2011-crlm','travesia-crlm-2011','Travesía CRLM · Vuelta Grande','2011-08-21','Tigre','xls'),
('2011-cnh','travesia-cnh-2011','Travesía Club Náutico Hacoaj · Copa Primavera','2011-09-11','Tigre','xls'),
('2011-cci','zarate-tigre-2011','Regata Zárate-Tigre (CCI)','2011-10-09','Tigre','xls'),
('2011-crsn','travesia-crsn-2011','Travesía CRSN · Vuelta al Paraná por el Yaguarón','2011-10-22','San Nicolás, Buenos Aires','xls'),
('2011-lcr','copa-jean-mermoz-2011',"Travesía Copa Jean Mermoz (L'Aviron)",'2011-11-06','Tigre','xls'),
('2011-rca','travesia-rca-2011','Travesía RCA · Copa Mono Villa','2011-11-20','Tigre','xls'),
('2012-nrc','travesia-nrc-2012','Travesía Copa Nahuel Rowing Club','2012-03-18','Tigre','old'),
('2012-cra','travesia-cra-2012','Travesía Copa Club de Regatas América','2012-04-22','Tigre','xls'),
('2012-barc','travesia-barc-2012','Travesía BARC · Copa Miguel Estévez','2012-05-13','Tigre','old'),
('2012-tbc','travesia-tbc-2012','Travesía Tigre Boat Club · Copa Edward','2012-06-20','Tigre','xls'),
('2012-csba','vuelta-isla-victoria-2012','Vuelta Isla Victoria (Club Suizo)','2012-07-08','Tigre','xls'),
('2012-crlm','travesia-crlm-2012','Travesía CRLM · Vuelta Grande','2012-08-19','Tigre','band'),
('2012-cnh','travesia-cnh-2012','Travesía Club Náutico Hacoaj · Copa Primavera','2012-09-09','Tigre','band'),
('2012-lcr','copa-jean-mermoz-2012',"Travesía Copa Jean Mermoz (L'Aviron)",'2012-09-23','Tigre','old'),
('2012-cci','zarate-tigre-2012','Regata Zárate-Tigre (CCI)','2012-10-07','Tigre','old'),
('2012-rca','travesia-rca-2012','Travesía RCA · Copa Mono Villa','2012-11-11','Tigre','xls'),
('2017-cci','zarate-tigre-2017','Regata Zárate-Tigre (CCI)','2017-10-15','Tigre','old')]
def cbc(path):
    txt=subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout
    rows={}
    for ln in txt.split('\n'):
        m=re.match(r'^\s*(\d+)\s+(\d+)\s+([A-Z/]+)\s+(.+?)\s{2,}(\d+)h\s*(\d+)min\s*(\d+)seg',ln)
        if not m:continue
        cls=[MAPC.get(c.lower(),c.lower()) for c in m[3].split('/')]
        names=[oldtrav.fixname(n.strip()) if n.strip().split()[0].isupper() else n.strip() for n in m[4].split(',')]
        # "Apellido Nombre" -> reordenar con fixname
        names=[oldtrav.fixname(n) for n in m[4].split(',') if n.strip()]
        t=int(m[5])*3600+int(m[6])*60+int(m[7])
        rows[int(m[2])]={'nro':int(m[2]),'g':'X','c':'lib','cl':cls[0],'rw':names,'rc':[cls[0]]*len(names),'cox':'','t':t,'st':'','pos':None}
    return rows
out=[];rep=[]
L=[x for x in L if x[0] in __import__("os").environ.get("ONLY","").split(",")] or L
for k,id_,n,d,p,kind in L:
    f=S+k+('.pdf' if kind!='xls' else ('.xlsx' if __import__('os').path.exists(S+k+'.xlsx') else '.xls'))
    if kind=='xls2':f=S+k+'.xls'
    if kind=='band' and not __import__('os').path.exists(f):f=S+k+'.pdf'
    rcmap={}
    if kind=='new':
        rows,bad=T.parse(subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout,{})
        ev=T.events(rows,None)
    elif kind in ('old','xls','cbc','oldfix'):
        rows,bad=(oldtrav.parse(f) if kind in ('old','oldfix') else oldtrav.parse_xls(f) if kind=='xls' else (cbc(f),[]))
        if kind=='oldfix':
            import coltrav;print('fix',coltrav.repair_fixed(rows,json.load(open('/tmp/full1314.json'))))
        ev=T.events(rows,None)
        for e in ev:
            for x in e['cr']:
                r=rows[x['nro']]
                if any(c!=x['cl'] for c in r['rc']):x['rc']=r['rc']
    elif kind=='col':
        import coltrav
        rows,bad=coltrav.parse(f);coltrav.repair2(rows,json.load(open('/tmp/full1314.json')))
        ev=T.events(rows,None)
        for e in ev:
            for x in e['cr']:
                r=rows[x['nro']]
                if any(c!=x['cl'] for c in r['rc']):x['rc']=r['rc']
    elif kind in ('band','xls2'):
        import coltrav
        rows,bad=coltrav.band(f) if kind=='band' else coltrav.xls2(f)
        fake=False
        if all(r['t'] is None for r in rows.values()):
            fake=True
            for r in rows.values():
                if r['pos']:r['t']=float(r['pos']);r['st']=''
        ev=T.events(rows,None)
        for e in ev:
            for x in e['cr']:
                r=rows[x['nro']]
                if fake:x['t']=None
                if any(c!=x['cl'] for c in r['rc']):x['rc']=r['rc']
    elif kind=='cab':
        ev,nr,unk=cab2.build(f)
    for e in ev:
        for x in e['cr']:
            x['cl']=MAPC.get(x['cl'],x['cl'])
            if x.get('rc'):x['rc']=[MAPC.get(c,c) for c in x['rc']]
            x.pop('nro',None)
    R={'id':id_,'n':n,'d':d,'p':p,'m':6000 if kind=='cab' else 0,'k':'Travesía','fuente':SRC,'ev':ev}
    json.dump(R,open(O+id_+'.json','w'),ensure_ascii=False,separators=(',',':'))
    out.append(id_);rep.append((id_,len(ev),sum(len(e['cr']) for e in ev)))
open('/tmp/travids.txt','w').write(' '.join(out))
for r in rep:print(r)
