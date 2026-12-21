import json
N={'ferrer ferrero':'Santiago Ferrer Ferrero','calderón':'Emiliano Oscar Calderon','arana':'Matias Arana','laesprella':'Laesprella','paredes':'Tomás Paredes','menin':'Santino Menin','de luz':'Santino De Luz','scenna':'Agustín Matías Scenna','olay':'Tobías Olay','enríquez':'Rodrigo Enriquez Andresson','gonzález':'Facundo Gonzalez','lanusse':'Joaquín Lanusse Tunstall','mamani':'Nestor Ignacio Mamani','lópez':'Agustín Lopez','battilana':'Emilio Genaro Battilana','aversso':'Valentino Aversso',
'mazzoni':'Lara Mazzoni','bethular':'Luisina Bethular','palavecino':'Jazmín Alejandra Palavecino','surueta':'Valentina Luján Surueta','fernández_tbc_F':'Ana Fernandez','mancino':'Camila Mancino','prados':'Felicitas Prados','mongelot':'Luna Nicole Mongelot','ayala':'Angeles Ayala','cummins corengia':'Mercedes Cummins Corengia','corengia gaido':'Anna Julia Corengia Gaido','nani':'Carla Nani','pezzuchi':'Lourdes Pezzuchi','orellana_F':'Alma Orellana','orellana_M':'Marco Gonzalo Orellana','ochoa':'Sofía Ochoa Sperle','pedelaborde':'María Luján Pedelaborde',
'galfré':'Clara Galfre','salas':'Maria Guadalupe Salas','baluzzo, sonia':'Sonia Baluzzo Chiaruzzo','baluzzo, katia':'Katia Baluzzo Chiaruzzo','silvestro':'Evelyn Silvestro','deandrea':'Catalina Deandrea','leverone':'Marcos Federico Leverone','duarte':'Florencia Duarte','delucchi':'Juana Delucchi','sánchez':'Emanuel Gonzalo Sanchez','maia':'Lola Maia','aquino':'Josefina Aquino','pinardi':'Danisa Pinardi','pérez':'Andres Perez Croce','ríos':'Benjamín Nehuen Ríos','varela':'Juliana Varela','heidenreich':'Felipe Nicolás Heidenreich','carmona':'Andrés Carmona Fredes','molina, carola':'Carola Molina','molina, carmela':'Carmela Pilar Molina','wingord':'Mateo Wingord','gabba':'Agustin Gabba',
'ravacio':'Francisco Ravacio Ravera','sosa':'Pedro Sosa','paré':'Joaquín Ezequiel Paré','fritches':'Fritches','isach, bautista':'Bautista Isach','isach, juan cruz':'Juan Cruz Isach','fernández_cnmp_M':'Emilio Fernandez','arrausi':'Felipe Manuel Arrausi','magalú':'Felipe Nicolás Magalú','bazán':'Ignacio Bazan','naab bunzeck':'Oliver Naab Bunzeck','mc nally':'José Ignacio Mc Nally','roldán':'Dylan Roldan','loitegui':'Benjamín Loitegui','avero':'Santiago Leonel Avero','masino':'Enzo Lisandro Masino','álvarez, susana':'Susana Abigail Alvarez','álvarez, sofía':'Sofía Antonella Alvarez','riveros':'Victoria Riveros','manzotti':'Agostina Manzotti','castelli':'Martina Castelli','galarza':'Julián Galarza'}
CLUB={'CNMP':'cnmp','CRR':'crr','Bigornia':'bigornia','CNZ':'cnz','CNH':'cnh','CRT':'crt','BARC':'barc','TBC':'tbc','CCI':'cci','CRC':'crc','CRE':'cre','RCA':'rca','CBC':'cbc','CRA':'cra','RRC':'rrc','CNET':'cnet'}
def nm(s,cl,g):
    k=s.lower()
    for key in (k+'_'+cl.lower()+'_'+g,k+'_'+g,k):
        if key in N:return N[key]
    raise Exception('falta '+s+' '+cl+' '+g)
EV=[
('c1x','sen','M',[('Ferrer Ferrero','CNMP'),('Calderón','CRR'),('Arana','CNMP'),('Laesprella','Bigornia'),('Paredes','CNZ'),('Menin','CNH'),('De Luz','CNZ'),('Scenna','CNZ'),('Olay','CRT'),('Enríquez','BARC'),('González','CNMP'),('Lanusse','CRT'),('Mamani','TBC'),('López','CNMP'),('Battilana','CRR'),('Aversso','CCI')]),
('c1x','sen','F',[('Baluzzo, Katia','CRA'),('Silvestro','CNZ'),('Álvarez, Susana','CBC'),('Aquino','CNMP'),('Riveros','TBC'),('Baluzzo, Sonia','CRT'),('Molina, Carmela','BARC'),('Galfré','CNMP'),('Pinardi','CNZ'),('Maia','CRA'),('Delucchi','CNMP'),('Salas','CNMP'),('Manzotti','BARC'),('Molina, Carola','BARC'),('Castelli','CRE'),('Álvarez, Sofía','CBC')]),
('c1x','jun','M',[('Ravacio','CCI'),('Sosa','CNZ'),('Paré','TBC'),('Fritches','CRT'),('Isach, Bautista','RRC'),('Fernández','CNMP'),('Arrausi','CNET'),('Isach, Juan Cruz','RRC'),('Magalú','CNZ'),('Bazán','CBC'),('Naab Bunzeck','CRT'),('Mc Nally','CNZ'),('Roldán','CBC'),('Loitegui','BARC'),('Avero','CCI'),('Masino','CBC')]),
('c1x','jun','F',[('Mazzoni','BARC'),('Bethular','CNMP'),('Palavecino','CNZ'),('Surueta','CNZ'),('Fernández','TBC'),('Mancino','CNZ'),('Prados','CCI'),('Mongelot','CNZ'),('Ayala','CRC'),('Cummins Corengia','CRE'),('Corengia Gaido','CRE'),('Nani','CBC'),('Pezzuchi','CRE'),('Orellana','RCA'),('Ochoa','CRE'),('Pedelaborde','RCA')]),
('c2x','sen','X',[('Ferrer Ferrero|M-Galfré|F','CNMP'),('Arana|M-Salas|F','CNMP'),('Olay|M-Baluzzo, Sonia|F','CRT'),('Scenna|M-Silvestro|F','CNZ'),('Enríquez|M-Deandrea|F','BARC'),('Leverone|M-Duarte|F','TBC'),('López|M-Delucchi|F','CNMP'),('Sánchez|M-Maia|F','CRA'),('González|M-Aquino|F','CNMP'),('De Luz|M-Pinardi|F','CNZ'),('Mazzoni|F-Pérez|M','BARC'),('Ríos|M-Varela|F','BARC'),('Heidenreich|M-Carmona|M','CRE'),('Orellana|M-Orellana|F','RCA'),('Molina, Carola|F-Wingord|M','BARC'),('Gabba|M-Corengia Gaido|F','CRE')]),
('c2x','jun','X',[('Fernández|M-Bethular|F','CNMP'),('Ravacio|M-Prados|F','CCI'),('Galarza|M-Ayala|F','CRC'),('Mc Nally|M-Surueta|F','CNZ'),('Magalú|M-Palavecino|F','CNZ'),('Sosa|M-Mancino|F','CNZ'),('Paré|M-Fernández|F','TBC'),('Carmona|M-Cummins Corengia|F','CRE')]),
]
ev=[]
for i,(b,c,g,L) in enumerate(EV):
    cr=[]
    for p,(s,cl) in enumerate(L):
        if '|' in s:rw=[nm(a.split('|')[0],cl,a.split('|')[1]) for a in s.split('-')]
        else:rw=[nm(s,cl,g)]
        cr.append({'cl':CLUB[cl],'p':p+1,'rw':rw})
    ev.append({'n':i+1,'b':b,'c':c,'g':g,'x':'Beach sprint','fase':'Final A','m':250,'cr':cr})
r={'id':'coastal-nacional-beach-sprint-2026','n':'Campeonato Nacional Coastal Beach Sprint 2026','d':'2026-12-19','d2':'2026-12-20','p':'Club Náutico Mar del Plata, Mar del Plata','k':'Coastal','m':250,'fuente':'Ranking final por categoría publicado por la AARA (sin tiempos)','ev':ev}
json.dump(r,open('/home/claude/rcar/out/'+r['id']+'.json','w'),ensure_ascii=False)
print(len(ev),sum(len(e['cr']) for e in ev))
