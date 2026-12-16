# Travesías transcriptas a mano desde imágenes/escaneos (2015-2020)
import json,re
OUT='/home/claude/rcar/out/';PH='/home/claude/ampollados/public/data/'
CL={'CNMA':'cnma','CRAlb':'cralb','CRR':'crr','RRC':'rrc','PNBE':'pnbe','CCI':'cci','CRA':'cra','NRC':'nrc','CRLM':'crlm','CSF':'csf','CRHA':'crha','RCA':'rca','TBC':'tbc','CNH':'cnh','BARC':'barc','CSBA':'csdba','CRE':'cre','LCR':'crl','CRL':'crl','CBC':'cbc','PRC':'prc','CRC':'crc','RVT':'rvt','EM':'emrt'}
def ts(s):
    if not s:return None
    p=[int(x) for x in s.split(':')];return float(p[0]*3600+p[1]*60+p[2])
def boat(spec,dcl):
    # "Nombre Apellido/CLUB; ..." club optional
    rw=[];rc=[]
    for part in spec.split(';'):
        part=part.strip()
        if not part:continue
        if '/' in part:n,c=part.split('/');c=CL[c.strip()]
        else:n,c=part,dcl
        rw.append(n.strip());rc.append(c)
    return rw,rc
def mk(cl,spec,t=None,p=None,st=None):
    if p is None and st is None and t is None:pass
    dcl=CL[cl] if cl in CL else None
    rw,rc=boat(spec,dcl)
    if not dcl:dcl=max(set(rc),key=rc.count) if len(set(rc))<len(rc) else rc[0]
    x={'cl':dcl,'l':'','t':ts(t),'p':p,'rw':rw}
    if any(c!=dcl for c in rc):x['rc']=rc
    if st:x['st']=st
    return x
def build(id,evs,meta=None,new=None):
    if new:R=dict(new)
    else:
        ph=json.load(open(PH+id+'.json'));R={k:v for k,v in ph.items() if k not in('ev','sd','org')}
    R.update(meta or {})
    ev=[]
    for k,(g,c,xx,m,boats) in enumerate(evs):
        cr=[mk(*b) for b in boats]
        if all(x['p'] is None for x in cr):
            a=sorted([x for x in cr if x['t']],key=lambda x:x['t']);b=[x for x in cr if not x['t']]
            for j,x in enumerate(a):x['p']=j+1
            cr=a+b
        ev.append({'n':k+1,'b':'f','c':c,'g':g,'x':xx,'fase':'','m':m,'cr':cr})
    R['ev']=ev;R['id']=id
    json.dump(R,open(OUT+id+'.json','w'),ensure_ascii=False,separators=(',',':'))
    print(id,len(ev),sum(len(e['cr']) for e in ev))
IMG='Calendario de Remo de Primera (resultadosregatas.blogspot.com). Resultados leídos de una imagen publicada por el organizador: puede haber algún nombre mal escrito.'
# ---- Vuelta al Mundo 2015
build('vuelta-al-mundo-2015',[
 ('F','','',0,[('CNMA','Diana Faggionatto;Zaira Fernández;Ivana Silva',None,1),('CRAlb','Rosario Tolosa;Sara Muro;Agustina Cusumano',None,2),('CRAlb','Mariel Parodi;Ivana Garcia;Marisa Robledo',None,3)]),
 ('M','','Master',0,[('CRR','Daniel Arroyo;Esteban Debonis;Ricardo Podgornik',None,1),('CRAlb','Gustavo Trenzin;Fernando Acevedo',None,2),('CRAlb','Diego Acevedo;Guillermo Belloti',None,3),('NRC','Liberman;Rodolfo Cazon;Luis Jovenich',None,4),('CRAlb','Gustavo Abate;Miguel Carbajo;Gustavo Brustia',None,5),('CRAlb','Gabriel Diaz;Gustavo Medina;C. Casenave',None,6)]),
 ('M','','Libre',0,[('CRR','Ivo Perpiña;David Gordo;Ulises Ausili',None,1),('CNMA','Paul Pietra;Rodrigo Ludueña;Augusto Robert',None,2),('RRC','Angel Baschini;Marcelo Geremia;Martin Fidelibus',None,3)]),
],{'n':'Vuelta al Mundo','d2':'2015-12-13','fuente':IMG+' Solo se publicaron los puestos, sin tiempos; en dos botes faltan nombres.'})
for e in []:pass
# fix m '' -> 0
# ---- Vuelta al Mundo 2016
build('vuelta-al-mundo-2016',[
 ('F','','',0,[('CNMA','Silva;Nicolás;Panzzeri',None,1),('CRAlb','Dota;Muro;Fabbri',None,2),('CRR','Jijón;Coronel;Suárez',None,3)]),
 ('M','','Junior',0,[('CRAlb','Cóceres;Fogliato;Ricardi',None,1),('CRR','Coronel;Cain;Mendez',None,2),('CRAlb','Alegre;Bovedin;Fogliato',None,3),('CRAlb','Alvarez;Bogado;Desinano',None,4)]),
 ('M','','Master',0,[('CNMA','Robert;Ludueña;Pietra',None,1),('CRA','Elgieser;Fitó;Trnka',None,2),('CRA','Liberman;Gonzalez;Jovenich',None,3)]),
 ('M','','Libre',0,[('CRR','Dotta;De Moya;Lingenfelder',None,1),('CRR','Gordo;Ausilli;Perpiñá',None,2),('CRAlb','Oviedo;Valenti;Abbate',None,3),('CRAlb','Goset;Debonis;Arroyo',None,4),('CRAlb','Goset;Francucci;Linaro',None,5),('CNMA','Robert;Chiuratto;Pietra',None,6),('CRA','Elgieser;Fitó;Trnka',None,7)]),
],{'n':'Vuelta al Mundo','fuente':IMG+' Solo se publicaron los puestos y los apellidos.'})
# ---- Vuelta al Mundo 2017 (30 km; botes de bancada fija 17 km)
build('vuelta-al-mundo-2017',[
 ('F','','Bancada fija · 17 km',17000,[('CNMA','Virginia Nicolas;Ivana Silva;María E. Panzeri',None,1),('CRAlb','Camila Coronel;Julieta Lamanna;Sol Kumm',None,2)]),
 ('M','','Junior · bancada fija · 17 km',17000,[('CRAlb','Guillermo Coceres;Ignacio Coronel;Pedro Fogliato',None,1),('CRAlb','Angel Martin;Ignacio Alegre;Juan I. Rojas',None,2),('CRAlb','Ivan Lobos;Jonas Ledesma;Joaquin Brufman',None,3)]),
 ('M','','Libre · bancada fija',30000,[('CRR','C. Dotta;K. Lingenfelder;A. De Moya','2:22:54',1),('RRC','Maxi Cota da Costa;Rodrigo Catalano;Fco. Sarmiento','2:51:09',2)]),
 ('F','','',30000,[('CRAlb','M. Parodi;Sara Muro;Melanie Robles','3:18:40',1)]),
 ('M','','Junior',30000,[('CRAlb','Guillermo Coceres;Ignacio Coronel;Pedro Fogliato','2:14:21',1)]),
 ('M','30','',30000,[('PNBE','Joel Gustaffson;Ismael Sánchez;Cristian Ganem','2:07:26',1),('CRR','Hernan Zulaica;Federico Barbona;Tuten Santos','2:44:29',2)]),
 ('M','40','',30000,[('CRA','Pablo Pasman;Gustavo Perez;Hernan Cersosimo','2:04:00',1),('CRAlb','J. Goset;D. Arroyo;E. Goset','2:12:17',2),('PNBE','Guillermo Juster;Marcos Disciani;Fernando Maumus','2:24:59',3),('CRAlb','J. Rodas;M. Bonini;N. Sartori','3:02:21',4)]),
 ('M','50','',30000,[('CCI','Gerardo Fajardin;Oscar Morales;Daniel Brousson','2:12:40',1),('CNMA','Rodrigo Ludueña;Leandro Ferreira;Ernesto Paniagua','2:25:46',2),('PNBE','Fernando Molina;Omar Funes;Domingo Thedy','2:30:41',3)]),
 ('M','60','',30000,[('CRA','Eduardo Elgieser;Walter Vultaggio;Luis Jovenich','2:29:00',1),('CRR','Gustavo Carrizo;Rubén Guerrini;Lorenzo Camaraza','2:37:25',2)]),
 ('X','50','',30000,[('CRA','Ricardo Fitó;María Esquivel;Marcela Romero','2:38:10',1)]),
 ('X','60','',30000,[('CRA','Alberto Gonzalez;Nora Mason;María B. Tapia','2:39:16',1)]),
],{'n':'Vuelta al Mundo','m':30000,'fuente':IMG})
# ---- Regata de la Mujer RCA 2016 (14 km)
M16=[('F40','CRLM','María Rosa Toledo;Daniela Bottini;Silvia Andrea Elías','1:28:32'),('F20','CSF','Antonella Arias Romano;Daniela Girardi;Martina A. Melgar','1:29:36'),('F45','CRA','Nora Masson;Carla Marchionini;Myriam Mumbach','1:31:48'),
('F30','X','Roxana Simcic/CRHA;Verónica Polito/CRHA;Manuela Messina/CSF','1:37:25'),('F20','RCA','Florencia Bendrich;Gabriela Basilico;Vanina Cesario','1:38:41'),('F30','RCA','María Florencia Guth;Patricia Medina;Verónica Piscione','1:39:09'),
('F50','TBC','Solange Rousseau Portalis;Karen Chapman;Miriam Picco','1:39:53'),('F50','CNH','Miriam Galicer;Vivian Gorojovsky;Daniela Nussenbaum','1:39:59'),('F20','RCA','Camila Carrizo;Florencia Carrizo;Andrea Bisignano','1:40:27'),
('F55','RCA','Miriam Strancar;Elisa Hidalgo;Valentina Pérez Olmedo','1:41:34'),('F40','BARC','Carolina Mari;Manuela Gamarra;María Shakespear','1:43:38'),('F50','BARC','Irene Sörenson;Clara Schoo;Sofía Schoo','1:43:43'),
('F50','CRHA','Marcela Magenta;Claudia Perez;Blanca Gonzalez','1:45:58'),('F30','RCA','María Laura Sibils;Florencia Di Rado;Silvia Kristelevicius','1:46:34'),('F40','BARC','Cecilia Galeano;Alejandra Lora;Mariana Frutos','1:47:51'),
('F40','CSBA','Mónica Schpilberg;María Paula Russo;María Eugenia Casanova','1:50:39'),('F50','X','Patricia Perelman/CRLM;Patricia Diaz/CRE;Juliana Robledo Puch/CRE','1:51:02'),('F50','BARC','Beatriz Lleonard;Mariana Browne;Fernández Madero','1:51:03'),
('F50','CNH','Mirian Kaufman;Patricia Saal;Natalia Dranovsky','1:51:42'),('F60','BARC','María Susana Ruiz Panelo;Liliana De Lusarreta;Leonor de Highton','1:54:39'),('F55','LCR','Beatriz Gabrielli;Mora Piñeiro;Patricia Moret','1:56:50'),
('F60','X','María Teresa Pedalino/BARC;Flavia Schweitser/BARC;Mirta Ucelli/CBC','1:58:24'),('F60','RCA','María Albarellos;Esposito Narduchi;Angela Madormo','1:58:26'),('F50','BARC','Andrea Garriga;María C. Clavijo;Margarita Willemyns','1:58:41'),
('F55','CNH','Mariana Inés Kossoy;Claudia Saidman;Alicia Kriner','1:59:22'),('F70','X','Margarita Speck/CSBA;Marta Remy/CSBA;Graciela Romano/CRA','2:00:22'),('F45','BARC','Alejandra Franzini;Solana Santangelo;Gonzalez Bonorino','2:02:27'),
('F65','BARC','Adriana Gonzalez;Ana María Silvestre;María Rita Carrillo','2:05:06'),('F55','CRLM','Marina Toscano;Mercedes Carmen Diaz;Alejandra Barrionuevo','2:08:13'),('F50','RCA','Mónica Cantoni;María De Garate;Cecilia Pietrini','2:17:42'),
('F55','CRA','Cecilia Blay;Nora Busti;Fabiana Molina','2:20:50'),('F70','X','Elizabeth Mieckiewicz/RCA;Inés Williams/BARC;Ana Mailhe/BARC','2:20:51'),('F55','RCA','Alejandra Albanese;Silvia Peralta;Luisa Tomkinson','2:24:01'),
('F65','RCA','Lili Morrison;Cyntia Montenegro;Diana Walter','2:29:06'),('F65','BARC','Ruiz de los Llanos;Alicia Sarmiento;Susana Neira','2:55:10')]
def bycat(rows,m):
    cats={}
    for c,cl,s,t in rows:cats.setdefault(c[1:],[]).append((cl,s,t))
    return [('F',c,'',m,v) for c,v in sorted(cats.items())]
build('regata-dia-de-la-mujer-rca-2016',bycat(M16,14000),{'n':'Regata de la Mujer','fuente':IMG})
# ---- Regata de la Mujer RCA 2020
M20=[('F20','CSF','Martina Melgar;Agustina Gricolo;Duarte','1:18:03'),('F45','CRLM','Andrea Elías;Valeria Alvarez;Natalia Roth','1:21:12'),('F40','CRLM','Valeria Pérez Olmedo;María Castilla Sastre;Valeria Franco','1:21:30'),
('F45','CRA','Verónica Gaito;Marcela Magenta;Nivia Sosa Henri','1:22:34'),('F30','CRLM','Rosario Ruiz;Florencia Bendrich;María Paula Rompani','1:24:17'),('F45','TBC','Patricia Mathews;Fernanda Antih;Florencia Gonzalez Gainza','1:25:41'),
('F50','X','María Belén Tapia/CRA;Liliana Maldonado/CCI;Del Valle Corona/PRC','1:27:20'),('F60','CRA','Miriam Galicer;Nora Masson;Ursula Gerstner','1:28:19'),('F60','X','Alicia Graciela Müller/RCA;Barbara Bielski/RCA;Elba Angela Tarragó/CRC','1:29:10'),
('F40','NRC','Roxana Carina Peralta;Pilar Morán;Marina Gabriela Martinez','1:30:01'),('F45','PRC','Vanesa E. Sanchez;Diana Hilda Troncoso;Viviana Silvia Aguilar','1:30:27'),('F50','X','Valeria Ritucci/CRLM;Patricia Andrea Mazzoni/CRLM;Cecilia Diaz/CCI','1:31:43'),
('F40','RCA','Ivana Villa;Sandra Zarate;Andrea Donamari','1:32:37'),('F20','RCA','Marina Barisone;Sarah Gonzales;Jasmin Borenstein Storey','1:32:39'),('F45','CRA','Milena Rodriguez;Beatriz Giustozzi;Monica Fehman','1:33:13'),
('F30','X','Clara Lecaroz/RVT;Natalia Palacios/RVT;María Salinas/NRC','1:33:26'),('F45','RCA','Lorena Bembibre;Mercedes Garriga;Hebe Gaido','1:33:31'),('F40','TBC','Marcela Sarmoria;Anna Van Der Heijden;Priscila Silberbeib','1:33:38'),
('F30','EM','Magdalena Arias;Solange Agata Gonzalez;Susana Normi Birgino','1:34:41'),('F65','X','Adriana Gonzalez/RVT;María Pedalino/RVT;Solange Rousseau Portalis/TBC','1:34:52'),('F45','CRLM','Fernanda García;Claudia García Dos Santos;Marina Torres','1:35:52'),
('F45','PRC','Verónica Bombechi;Sara Del Porto;Patricia Vilche','1:36:21'),('F60','CRA','Marcela Kemmerer;Alejandra Manno;Alicia Etcheverria','1:36:40'),('F30','BARC','Verónica Posado;Patricia Leonardi;Belén Bukowski','1:37:42'),
('F55','CRA','Silvia I. Hernandez;Ana María Kuckiewicz;Marcela Romero','1:38:00'),('F45','BARC','Manuela Gamarra;María Shakespear;Lucía de la Barra','1:38:21'),('F30','CSBA','Paula Reyes;Mariela Cuadro;Antonela Milano Gil','1:38:46'),
('F55','RCA','Florencia Isola;Mónica De Benedeto;Adriana Narducci','1:40:06'),('F45','TBC','Inés Abeledo;María José Zavalla;Abril Martin','1:40:39'),('F50','BARC','María Clara Lisdero;Alejandra Gonzalez;Anita Bachmann','1:41:06'),
('F60','CRA','Marite Marchelli;María Jacques;Edith Villagra','1:41:34'),('F20','CRLM','Mariana García Calvi;Luciana Solimano;Paula Premat','1:43:27'),('F30','BARC','Carola Chevallier;Jimena Fernandez;Macarena Fernandez','1:43:47'),
('F30','BARC','Beatriz Grandi;Mercedes Lleonart;Inés Lleonart','1:44:38'),('F65','BARC','Elizabeth Mickiewicz;Alejandra Lora;Virginia Sansot','1:45:08'),('F50','BARC','Flavia Marieta;Estela Burone Risso;Lucía Battle','1:45:37'),
('F45','RCA','Luisa Tomkinson;Ana Lía Tomidocoro;Florencia Torrilla','1:46:41'),('F60','RCA','Alejandra Albanese;Victoria Forgione;Estela Brañas','1:48:50'),('F45','RCA','Silvia Peralta;Sofía Peralta;Julia Peralta','1:49:06'),
('F65','RCA','Mariana Hidalgo;Elisa Agusti;Gisela Seeger','1:50:04'),('F70','BARC','Ana Silvestre;Alicia Sarmiento;Inés Sanguinetti','1:50:22'),('F70','CRA','Elvira Rojas;Noemí Pini;Susana Soldan','1:51:45'),
('F30','RCA','Angela Tesón;María Sol Figueroa;María Angélica Tesón','1:53:48'),('F60','CRLM','Beatriz Margarita Ceron;Mariel Araceli Caruso;Adriana Dolores Coppola','1:55:10'),('F40','CSBA','Mónica Schpilberg;María Paula Russo;María Eugenia Casanova','1:55:12'),
('F75','X','Angela Madormo/RCA;Liliana Garro/RCA;Margarita Speck/CSBA','1:58:35'),('F55','CRA','Andrea Bartos;María del Carmen Garate;Cecilia Pietrini','2:02:20'),('F65','CRL','Patricia Moret;María Buyo;Sandra Marota','2:03:11'),
('F50','X','Jutta Boge de Zuppinger/CSBA;María Paz Lemos/CSBA;Valeria R. Salvini/CSF','2:12:30'),('F50','TBC','Karen Chapman;Valeria Mandra;Mercedes Landa',None)]
ev20=bycat(M20,14000)
build('regata-dia-de-la-mujer-rca-2020',ev20,{'n':'Regata de la Mujer','fuente':IMG})
d=json.load(open(OUT+'regata-dia-de-la-mujer-rca-2020.json'))
for e in d['ev']:
    for x in e['cr']:
        if not x['t']:x['st']='Abandonó'
json.dump(d,open(OUT+'regata-dia-de-la-mujer-rca-2020.json','w'),ensure_ascii=False,separators=(',',':'))
# ---- Vuelta al Ocho escuelas PRC 2015
build('vuelta-al-ocho-escuelas-prc-2015',[
 ('X','','Escuela de adultos',0,[('PRC','Elisa Llanos;Stella Gervasoni;Verónica Bombechi','1:06:21'),('PRC','Evangelina Pucheta;Juan Carlos Dettler;Nico Dabriux','1:10:11'),('PRC','Román Llorones;Beatriz Dagostino;Viviana Aguilar','1:11:41'),('PRC','Roberto Torres;Carina Schonals;Raquel Gvoker','1:12:56'),('PRC','Celina Petenati;Sara Del Porto;Leo Kitay',None)]),
 ('X','','Escuela de menores',0,[('PRC','Matías López René;Emiliano Calderón;Aracelli Dorsch','1:04:33'),('PRC','Nico Dabriux;Valentino Benavento','1:12:13'),('PRC','Gaspar Aguilar;Esteban Mac Intyre;Lucas Blanzaco','1:22:20')]),
],new={'n':'Vuelta al Ocho (escuelas del Paraná Rowing Club)','d':'2015-09-05','p':'Paraná, Entre Ríos','m':0,'k':'Travesía','fuente':'Blog del Paraná Rowing Club. Regata interna de las escuelas de remo del club, en botes de paseo doble par con timonel.'})
d=json.load(open(OUT+'vuelta-al-ocho-escuelas-prc-2015.json'))
d['ev'][0]['cr'][-1]['st']='Sin tiempo'
json.dump(d,open(OUT+'vuelta-al-ocho-escuelas-prc-2015.json','w'),ensure_ascii=False,separators=(',',':'))
# ---- Doble Vuelta del Ocho 2018 (planilla xls del PRC, transcripta; sin DNI ni fechas de nacimiento)
CL.update({'CRU':'cru','CON':'crcon','CDA':'cdaf','CPP':'cpp','CRT':'crt','ACR':'acr','PRC':'prc'})
def tt3(s):return s
build('doble-vuelta-del-ocho-2018',[
 ('F','','',0,[('PNBE','Soledad Carrozza;Florencia Garay;Victoria Funes','2:02:09',1)]),
 ('X','','Femenino',0,[('CRU','Diego Fabián Andrada;Margarita Ali;Mariela Praderio','2:14:13',1),('CRU','Patricia Hornus;Adrián Navoni;Verónica Racigh','2:18:13',2),('PRC','Sara Del Porto;Vanesa Sanchez;Luis Largui',None,None,'Abandonó')]),
 ('X','','Masculino',0,[('PNBE','Cristian Ganem;Joel Gustaffson;Mailén Serrano','1:37:58',1),('ACR','Marcelo Flamarique;Santiago Martin;Claudia Elizabeth Nieva','1:41:09',2),('CRLM','Miguel Carrere;Ayelén Loinaz;Juan Rodriguez','1:52:49',3)]),
 ('M','33','',0,[('CCI','Gerardo Fajardin;Gustavo Rinaldi;Ramiro Grano Cortinez','1:37:08',1),('CDA','Emanuel Moretti;Guillermo Perez;Hernán Garcia','1:45:37',2),('CRR','Ignacio Alegre;Santos Tuten;Gustavo Carrizo','1:53:35',3)]),
 ('M','45','',0,[('CRA','Pablo Pasman;Rubén Ensunza;Gustavo Perez','1:28:52',1),('TBC','Tom Dieussaert;Ramiro Gonzalez Gainza;Félix Snarski','1:37:58',2),('CON','Pablo Fassi;José Luis Nalivaiko;Guillermo Busch','1:49:01',3),('PNBE','Omar Funes;Domingo Thedy;Guillermo Juster','1:50:15',4),('PRC','Roberto Torres;Osvaldo Guidoni;Gerardo Denardi','1:51:28',5),('PRC','Leopoldo Markoswky;Octavio Zampronio;Cristian Rocca','2:11:18',6)]),
 ('M','55','',0,[('X','Luis Marcelo Jovenich/CRA;Cristóbal Gonzalez/CRA;Guillermo Gasparro/CRT','1:47:26',1),('ACR','Martín Alfredo López;Rubén Aníbal Seibel;Walter Fabián Bocchio','1:48:57',2)]),
 ('M','','Junior',0,[('PRC','Emiliano Calderón;Luciano Moreyra;Caetano Merlo','1:37:00',1),('CPP','Ivo Tabarez;Felipe Silva;Sebastián Ruppel','1:51:14',2)]),
 ('M','','Senior',0,[('PRC','Juan Magnano;Esteban Alfaro;Pablo Tech',None,1)]),
],{'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), planilla publicada por el organizador (Paraná Rowing Club).'})
