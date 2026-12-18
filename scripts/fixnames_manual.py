# Nombres de varias personas pegadas o con basura del PDF, corregidos a mano (idempotente)
import json,glob
F={
"Felicity Dixon":["Felicitas Lourdes Dickson"],
"Mat Gil D":["Matías Gil Díaz de Vivar"],"Vivar M Gil Diaz De":["Matías Gil Díaz de Vivar"],"Vivar M. Gil Diaz De":["Matías Gil Díaz de Vivar"],
"Gustavo Cnsi Dsc Nores de Ezcurra":["Gustavo Nores de Ezcurra"],"Gustavo Cnsi Nores Ezcurra":["Gustavo Nores de Ezcurra"],
"Segundo Erramouspe Saravia Iñaki Echagüe":["Segundo Echagüe","Iñaki Erramouspe Saravia"],"Segundo Erramouspe Saravia":["Iñaki Erramouspe Saravia"],"Iñaki Echagüe":["Segundo Echagüe"],
"Ebarc Rodriguez Traverso":[],"Alicia Viviana Acr Ratou":["Alicia Viviana Ratou"],"Marisa Norma Acr Chiapero":["Marisa Norma Chiapero"],
"Gustavo Norberto Prc Cbc Bragan":["Gustavo Norberto Bragan"],"Mar elo Adrián : Korn lau":["Marcelo Adrián Kornblau"],"Ma elo Ad ian : Ko n lau":["Marcelo Adrián Kornblau"],
"He to Chaskiel e g":["Héctor Chaskielberg"],"Flo en ia : Bend i h":["Florencia Bendrich"],"Ni olas Eze uiel Bend i h":["Nicolás Ezequiel Bendrich"],
"Gustavo Raul L'arc Mayo":["Gustavo Raúl Mayo"],"Gustavo Crl Mayo":["Gustavo Raúl Mayo"],"Gustavo Eduardo Crr Carrizo":["Gustavo Eduardo Carrizo"],
"Carmelo Flavio D. Favaccio - M Prom.":["Carmelo Flavio David Favaccio"],"Carmelo Flavio D. Favaccio":["Carmelo Flavio David Favaccio"],"Carmelo Flavio Favaccio":["Carmelo Flavio David Favaccio"],
"Ebarc M. Perez Moreno":["Verónica M. Pérez Moreno"],"Verónica M. Perez Moreno Ebarc Posado":["Verónica M. Pérez Moreno"],
"Adriana Albornoz Monica A Virginillo":["Adriana Albornoz","Mónica A. Virginillo"],"Carmen M. Albornoz Monica A Moreno":["Carmen M. Albornoz","Mónica A. Moreno"],
"Tomas A. Chaparro Javier Hcrha Chaparro":["Tomás A. Chaparro","Javier Chaparro"],"Sebastian Chaparro Tomas A Pedace":["Sebastián Chaparro","Tomás A. Pedace"],
"Milagros Ayelen Rambaud - F p":["Milagros Ayelén Rambaud"],"Peso ligero Sanchez F p Sub":[],"Eduardo Pardo - NO SE Corrio":["Eduardo Pardo"],
"Emanuel Marcelino Dns Coringrato Chavez":["Emanuel Marcelino Coringrato Chávez"],"Martín Agustín Garcia Federico Troglia":["Martín Agustín García","Federico Troglia"],
"Guillermo Massaccesi Tim Gimena Massaccesi":["Guillermo Massaccesi","Gimena Massaccesi"],"Martín Andres Garcia Nazareno Giusti":["Martín Andrés García","Nazareno Giusti"],
"Martín Andres Garcia Marcos Sanchez Nazareno Giusti":["Martín Andrés García","Marcos Sánchez","Nazareno Giusti"],"Melisa Antunez x Peso Ligero, Senior":["Melisa Antúnez"],
"Luna Martina Lopez - x Shell Cancha":["Luna Martina López"],"Ignacio Mendaño - x Shell Cancha C. Regatas San Nicolás":["Ignacio Mendaño"],
"Alejo Tomas Barrientos - Sub Cancha":["Alejo Tomás Barrientos"],"Juana Ferrario - Tim. Mateo Bricco":["Juana Ferrario","Mateo Bricco"],
"Luciana Crl Bonifacini":["Luciana Bonifacini"],"Florencia Crl Farias":["Florencia Farías"],"Mnrc Cornagria Julian":["Julián Cornagria"],
"Cristian Cornagria Julian Mnrc Castro":["Cristian Cornagria"],"Oscar Snarski Alejandro F Calvelo":["Oscar Snarski","Alejandro F. Calvelo"],
"Karen T. Snarski Alejandro Fbc Chapman":["Karen T. Snarski","Alejandro Chapman"],"Cristia C. F. Snarski Alejandro Rlm Del Moral":["Cristian C. F. Snarski","Alejandro Del Moral"],
"Ariel Rodriguez Traverso Ebarc Bartolini":["Ariel Rodríguez Traverso"],"Guillermo Adrian Bolson Fernando Ugarte":["Guillermo Adrián Bolson","Fernando Ugarte"],
"Peso ligero Andres Rocatagliatta - Sub":["Andrés Rocatagliatta"],"Peso ligero Guadalupe Palacio - Sub":["Guadalupe Palacio"],"peso ligero Walter Navarro - Senior":["Walter Navarro"],
"Federico Valenzuela - NO Dio EL Peso":["Federico Valenzuela"],"Ruben Caggianessa Jose Ltbc Ensunza":["Rubén Caggianessa","José Ensunza"],
"Elisa Jacobo Magaldi - M Intervalo Minutos":["Elisa Jacobo Magaldi"],"Edgar David Colman - M Intervalo Minutos":["Edgar David Colmán"],
"Lawrence Benjamin Haleski Zevallos - Ortiz":["Lawrence Benjamin Haleski Zevallos"],"Juan Ignacio Binasco - Tim Prom. + Senior Libre":["Juan Ignacio Binasco"],
"Caterina NO SE Corrió Bodetto":["Caterina Bodetto"],"Ignacio Pasó a la prueba Pezzente":["Ignacio Pezzente"],"Guadalupe sin tiemp o Gadda Thompson":["Guadalupe Gadda Thompson"],
"Leandro Daniel D'Ipoli o":["Leandro Daniel D'Ipolito"],"Mumbach Coste Myriam Liliana Beron Sonia Maria":["Myriam Liliana Mumbach Coste","Sonia María Berón"],
"Iara Escuela Técnica Raggio Simonitti":["Iara Simonitti"],"Ycpm Famadas Micaela":["Micaela Famadas"],"Lnrc Casper Federico Gcsba Caggianessa Jose":["Federico Casper","José Caggianessa"],
"Franco B. Vangelderen Tomas Arc Artuffo":["Tomás Van Gelderen"],"Franco Concordia se adjudicó la Copa Delgado":[],"Lucas Challenger Santomauro La Paz":[],
"Joaquin N Vazquez Della Rocca":["Joaquín Vázquez Della Rocca"],"Juan José N Piccini Lopez":["Juan José Piccini López"],
}
n=0
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/','/home/claude/rcar/out/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','alias.json','moved.json')):continue
        d=json.load(open(f));ch=False
        for e in d.get('ev',[]):
            for x in e.get('cr',[]):
                if x.get('cox') in F:
                    v=F[x['cox']];x['cox']=v[0] if v else '';ch=True;n+=1
                if not any(r in F for r in x.get('rw',[])):continue
                rw=[];rc=[]
                for k,r in enumerate(x['rw']):
                    c=x['rc'][k] if x.get('rc') and k<len(x['rc']) else x['cl']
                    for v in (F[r] if r in F else [r]):rw.append(v);rc.append(c)
                x['rw']=rw
                if x.get('rc'):x['rc']=rc
                ch=True;n+=1
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('botes corregidos',n)
