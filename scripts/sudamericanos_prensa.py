import json
SRC='Notas de prensa (Los Andes, Argentina Amateur Deporte, El Marplatense, Río Negro, Télam, ENARD, Gobierno de Mendoza, El Ciudadano, El Deportero, El Observador). Solo los podios argentinos que se publicaron; pueden faltar medallas y tripulantes.'
def T(s):
    m,r=s.split(':');return round(int(m)*60+float(r),2)
# (b, c, g, x, puesto, rw, cox, t)
E={
'campeonato-sudamericano-2013':('Campeonato Sudamericano de Remo 2013','2013-04-27','2013-04-28','Río de Janeiro, Brasil',2000,[
 ('2-','sen','M','Peso ligero',1,['Carlo Lauro Gracia','Nicolai Fernández'],None,'7:11.04'),
 ('8+','sen','M','',1,[],'Joel Infante',None),
 ('2-','jun','M','',2,['Rodrigo Gili'],None,None),
 ('4-','sen','M','Peso ligero',2,['Nicolai Fernández','Carlo Lauro Gracia','Pablo Mahnic','Diego Gallina'],None,None),
 ('4-','jun','M','',3,['Rodrigo Gili'],None,None),
 ('2x','jun','F','',3,['Michelle Etchebaster'],None,None)]),
'campeonato-sudamericano-2021':('Campeonato Sudamericano de Remo 2021','2021-12-17','2021-12-19','Asunción, Paraguay',2000,[
 ('2x','jun','F','',1,['Ana Vallerin','Julieta González Ricciuti'],None,None),
 ('1x','jun','M','',1,['Santino Menin'],None,None),
 ('8+','sen','M','',1,['Agustín Scenna'],None,None),
 ('2x','sen','M','Peso ligero',2,['Alejandro Colomino','Peter Dickson'],None,None),
 ('2-','jun','M','',2,['Martín Mansilla','Facundo Tersoglio'],None,None),
 ('2-','sen','M','',2,['Lautaro Barrios','Franco Calvo'],None,None),
 ('1x','sen','F','Peso ligero',2,['Sonia Baluzzo'],None,None),
 ('2-','jun','F','',3,['Catalina Deandrea','María Matilde Juárez'],None,None),
 ('4x','sen','M','',3,['Agustín Scenna'],None,None)]),
'campeonato-sudamericano-junior-sub-23-2022':('Campeonato Sudamericano Junior y Sub 23 2022','2022-03-26','2022-03-27','Porto Alegre, Brasil',1500,[
 ('1x','pr','F','PR1',1,['Brenda Sardón'],None,None),
 ('1x','b','M','Peso ligero',1,['Peter Dickson'],None,None),
 ('1x','pr','M','PR1',1,['Alejandro Magno Vera'],None,None),
 ('4-','jun','F','',1,['Susana Álvarez','Carmela Molina','Catalina Deandrea','María Matilde Juárez'],None,None),
 ('1x','b','M','',1,['Agustín Scenna'],None,None),
 ('2-','jun','M','',1,['Franco Balasch','Gastón Bardini'],None,None),
 ('2x','jun','M','',1,['Alex Pastorino','Simón Martínez'],None,None),
 ('2x','b','F','Peso ligero',1,['Clara Galfre','Julieta González Ricciuti'],None,'5:42.65'),
 ('4x','jun','F','',1,['Carmela Molina','Ingrid Marcipar','María Matilde Juárez','Catalina Deandrea'],None,None),
 ('4x','b','M','',1,['Emiliano Calderón','Agustín Scenna','Ignacio Pacheco','Santiago Deandrea'],None,None),
 ('8+','jun','F','',1,['Sofia Massa Andreotti','Elena Cerrudo','Catalina Deandrea','Ingrid Marcipar','Carmela Molina','María Matilde Juárez','Susana Álvarez','Catalina Rodríguez'],'Guadalupe Louzao',None),
 ('2x','jun','F','',2,['María Matilde Juárez','Catalina Deandrea'],None,None),
 ('4-','jun','M','',2,['Alejandro Nuñez','Gastón Regolta','Nicolás Peralta','Gastón Bardini'],None,None),
 ('1x','b','F','Peso ligero',2,['Julieta González Ricciuti'],None,'6:10.52'),
 ('2x','b','M','',2,['Ignacio Pacheco','Santiago Deandrea'],None,None),
 ('4x','jun','M','',2,['Tobías Viera','Simón Martínez','Alex Pastorino','Agustín Annese'],None,None),
 ('2x','pr','X','',2,['Blanca Nunhez','Luis Salas'],None,None),
 ('1x','pr','M','',2,['Julián García'],None,None),
 ('8+','jun','M','',2,['Franco Balasch','Juan Ignacio Jijón','Alejandro Nuñez','Fernando Gabriel Alvarez','Nicolás Peralta','Gastón Bardini','Felipe Zárate','Gastón Regolta'],'Guadalupe Louzao',None),
 ('1x','jun','M','',3,['Tobías Viera'],None,None),
 ('2-','jun','F','',3,['Catalina Rodríguez','Elena Cerrudo'],None,None),
 ('2x','b','M','Peso ligero',3,['Santino Menin','Peter Dickson'],None,None)]),
'campeonato-sudamericano-junior-sub-23-2023':('Campeonato Sudamericano Junior y Sub 23 2023','2023-04-22','2023-04-23','San Pedro de la Paz, Chile',2000,[
 ('4-','jun','F','',1,['Candela Cappa'],None,None),
 ('2-','b','M','Peso ligero',2,['Franco Balasch','Gastón Bardini'],None,None),
 ('4x','b','M','',2,['Facundo Tersoglio','Martín Mansilla','Santiago Deandrea','Emiliano Calderón'],None,None),
 ('8+','jun','F','',2,['Candela Cappa'],None,None),
 ('2-','jun','F','',2,['Candela Cappa','Catalina Tersoglio'],None,None),
 ('2-','b','F','',2,[],None,None),
 ('2x','b','M','',2,[],None,None)]),
'campeonato-sudamericano-2024':('Campeonato Sudamericano de Remo 2024','2024-03-17','2024-03-20','Río de Janeiro, Brasil',2000,[
 ('1x','sen','F','Peso ligero',1,['Sonia Baluzzo'],None,'8:09.44'),
 ('4x','jun','M','',1,['Francisco Moreira Rosas','Valentino Aversso','Emilio Battilana','Lautaro Galdeano'],None,'6:28.76'),
 ('4x','jun','F','',2,['Candela Cappa','Elena Cerrudo','Anika Fucile','Sofia Massa Andreotti'],None,None),
 ('1x','sen','M','Peso ligero',2,['Peter Dickson'],None,None),
 ('4x','sen','M','Peso ligero',2,['Francisco Moreira Rosas','Santino Menin','Alejandro Colomino','Peter Dickson'],None,None),
 ('4x','sen','F','',2,['María Sol Amaya','Julieta González Ricciuti','Sonia Baluzzo','Evelyn Silvestro'],None,None),
 ('1x','pr','F','PR1',2,['Brenda Sardón'],None,None),
 ('1x','jun','F','',3,['Elena Cerrudo'],None,None),
 ('2-','sen','F','',3,['Olivia Peralta','Oriana Ruiz'],None,None),
 ('2x','sen','M','',3,['Agustín Scenna','Santiago Deandrea'],None,None),
 ('2x','pr','X','PR3',3,['Sol Nahir Pavía','Luis Salas'],None,None),
 ('2x','jun','M','',3,['Valentino Aversso','Lautaro Galdeano'],None,None),
 ('4x','sen','M','',3,['Axel Haack','Joaquín Riveros','Agustín Scenna','Santiago Deandrea'],None,None)]),
'campeonato-sudamericano-2025':('Campeonato Sudamericano de Remo 2025','2025-03-25','2025-03-26','Asunción, Paraguay',2000,[
 ('1x','sen','F','Peso ligero',1,['Clara Galfre'],None,None),
 ('4x','jun','M','',1,['Santiago Ferrer Ferrero','Tomás Tibaldi','Valentino Aversso','Joaquín Migueles'],None,None),
 ('1x','jun','F','',1,[],None,None),
 ('2x','sen','F','Peso ligero',2,['Clara Galfre','Sonia Baluzzo'],None,None),
 ('4x','sen','M','',2,['Agustín Scenna','Emiliano Calderón','Ignacio Pacheco','Santiago Deandrea'],None,'5:54.99'),
 ('1x','sen','M','Peso ligero',2,['Santino Menin'],None,None),
 ('2x','jun','M','',2,[],None,None),
 ('2-','jun','F','',2,[],None,None)]),
}
for rid,(n,d,d2,p,m,L) in E.items():
    ev=[]
    for i,(b,c,g,x,pos,rw,cox,t) in enumerate(L):
        cr={'cl':'arg','p':pos,'rw':rw}
        if cox:cr['cox']=cox
        if t:cr['t']=T(t)
        ev.append({'n':i+1,'b':b,'c':c,'g':g,'x':x,'fase':'Final A','m':m,'cr':[cr],'nota':'Solo podio argentino' })
    r={'id':rid,'n':n+' ('+p+')','d':d,'d2':d2,'p':p,'k':'Internacional','m':m,'fuente':SRC,'parcial':1,'ev':ev}
    json.dump(r,open('/home/claude/rcar/out/'+rid+'.json','w'),ensure_ascii=False)
print(' '.join(E))
