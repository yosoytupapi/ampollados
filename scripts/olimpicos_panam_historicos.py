# Juegos Olímpicos 1924-1988 (Olympedia, Argentina in Rowing) y Panamericanos 1955/59/67/75/79 (Wikipedia, lista de medallistas)
import json,re
OUT='/home/claude/rcar/out/'
BOAT={'Single Sculls':'1x','Double Sculls':'2x','Quadruple Sculls':'4x','Coxless Pairs':'2-','Coxed Pairs':'2+','Coxless Fours':'4-','Coxed Fours':'4+','Eights':'8+'}
OLY={1924:('1924-07-17','París, Francia'),1928:('1928-08-10','Ámsterdam, Países Bajos'),1936:('1936-08-14','Berlín, Alemania'),1948:('1948-08-09','Londres, Gran Bretaña'),1952:('1952-07-23','Helsinki, Finlandia'),1960:('1960-09-03','Roma, Italia'),1964:('1964-10-15','Tokio, Japón'),1968:('1968-10-19','Ciudad de México, México'),1972:('1972-09-02','Múnich, Alemania'),1976:('1976-07-25','Montreal, Canadá'),1984:('1984-08-05','Los Ángeles, Estados Unidos'),1988:('1988-09-25','Seúl, Corea del Sur')}
O="""1924|Eights, Men|2 h1 r2/3|Julio Alles • Alberto Anderson • Francisco Borgonovo • Tomás Cerruti • Federico Lecot • David Nolting • Carlos Serantes • Armando Trabucco • Miguel Madero
1928|Eights, Men|2 h1 r4/7|Ernesto Black • Pedro Brisé • Armin Meyer • Lázaro Iturrieta • Federico Probst • Leonel Sutton • Irving Bond • Gustavo Lanusse • Alberto Errecalde
1936|Single Sculls, Men|6|Antonio Giorgio
1936|Coxless Pairs, Men|3|Horacio Podestá • Julio Curatella
1948|Single Sculls, Men|2 h1 r3/4|Tranquilo Capozzo
1948|Double Sculls, Men|3 h1 r2/4|Ángel Malvicino • Teodoro Nölting
1948|Coxless Pairs, Men|3 h2 r2/4|Óscar Moreno • Carlos Sambuceti
1948|Coxed Pairs, Men|2 h2 r3/4|Pedro Towers • Ramón Porcel de Peralta • Juan Parker
1948|Coxless Fours, Men|2 h1 r2/4|Julio Curatella • Alberto Madero • Óscar Zolezzi • Óscar Almirón
1948|Coxed Fours, Men|2 h4 r2/5|Carlos Semino • Carlos Crosta • Adolfo Yedro • Ítalo Sartori • Ricardo Boneo
1948|Eights, Men|2 h1 r2/4|Luis Pecchenino • Juan Ángel Aichino • Rubén Cabral • Cristian Bove • Enrique Lingenfelder • Carlos Amado Köhli • Pascual Batista • Mario Güerci • Manuel Fernández
1952|Double Sculls, Men|1|Tranquilo Capozzo • Eduardo Guerrero
1952|Coxless Pairs, Men|2 h2 r4/5|Alberto Madero • Óscar Almirón
1952|Coxed Fours, Men|3 h2 r4/5|Juan Ecker • Roberto Suárez • Alfredo Czerner • Jorge Schneider • Jorge Arripe
1960|Coxless Pairs, Men|6 h2 r3/4|Pablo Ferrero • Ricardo González
1960|Coxed Pairs, Men|3 h1 r2/3|Osvaldo Cavagnaro • Mario Maire • Jorge Somlay
1960|Coxless Fours, Men|4 h2 r2/3|Juan Huber • Héctor Moni • Ángel Pontarolo • Vicente Vansteenkiste
1964|Single Sculls, Men|4|Alberto Demiddi
1964|Double Sculls, Men|12|Juan Carlos Gómez • José María Robledo
1964|Coxless Pairs, Men|DNS r3/3|Carlos Montaldo • Ricardo Durán
1964|Coxed Pairs, Men|DNS r3/3|Natalio Rossi • Juan Pedro Lier • Óscar Rompani
1964|Coxless Fours, Men|4 h2 r2/3|Juan Francisco Zanassi • Atilio Ensunza • Jorge Meana • Juan Alberto Iannuzzi
1968|Single Sculls, Men|3|Alberto Demiddi
1968|Coxed Pairs, Men|11|Rostislav Peterka • Diego Nedelcu • Carlos Otero
1968|Coxed Fours, Men|8|Hugo Aberastegui • José María Robledo • Juan Carlos Gómez • Guillermo Segurado • Rolando Locatelli
1972|Single Sculls, Men|2|Alberto Demiddi
1972|Double Sculls, Men|3 h2 r2/4|Jorge Imaz • Ricardo Ibarra
1972|Coxed Pairs, Men|4 h3 r2/4|Pedro Iucciolino • Finfa Gabba • Raúl Mazerati
1972|Coxless Fours, Men|3 h2 r2/4|Óscar de Andrés • José Manuel Bugia • Luciano Wilk • Tomás Forray
1972|Eights, Men|11|Juan Carlos Estol • Ignacio Ruiz • Guillermo Segurado • Héctor Biassini • Ricardo José Rodríguez • Alfredo Martín • Óscar de Dios • Hugo Aberastegui • Raúl Mazerati
1976|Single Sculls, Men|6|Ricardo Ibarra
1976|Coxless Fours, Men|6 h1 r2/4|Jorge Molina • Marcelo Gismondi • Juan Tuma • Carlos Denari
1976|Coxed Fours, Men|4 h1 r2/4|Hugo Aberastegui • Gerardo Constantini • Ignacio Ruiz • Raúl Tettamanti • Jorge Segurado
1984|Single Sculls, Men|5|Ricardo Ibarra
1984|Coxless Pairs, Men|10|Rubén D'Andrilli • Claudio Guindón
1984|Quadruple Sculls, Men|10|Federico Lungwitz • Óscar Bonini • Omar Ferrari • Gustavo Calderón
1988|Coxless Pairs, Men|4 h3 r2/4|Claudio Águila • Daniel Scuri
1988|Quadruple Sculls, Men|12|Rubén D'Andrilli • Marcelo Fernández • Sergio Fernández • Claudio Guindón"""
def crew(b,names):
    cox=None
    if b.endswith('+'):cox=names[-1];names=names[:-1]
    x={'cl':'arg','rw':names}
    if cox:x['cox']=cox
    return x
regs={}
for line in O.split('\n'):
    y,ev,rk,nm=line.split('|');y=int(y);b=BOAT[ev.split(',')[0]];names=[n.strip() for n in nm.split('•')]
    d,p=OLY[y];rid='juegos-olimpicos-%d'%y
    r=regs.setdefault(rid,{'id':rid,'n':'Juegos Olímpicos %d (%s)'%(y,p),'d':d,'d2':d,'p':p,'k':'Internacional','m':2000,'fuente':'Olympedia (Argentina in Rowing): puesto final de cada bote argentino','ev':[]})
    x=crew(b,names);e={'n':len(r['ev'])+1,'b':b,'c':'sen','g':'M','x':'','m':2000}
    m=re.match(r'^(\d+)$',rk)
    if m: e['fase']='Final A';x['p']=int(m.group(1))
    else:
        h=re.match(r'^(\d+) h(\d+) r(\d+)/(\d+)$',rk)
        if h:
            rnd,tot=int(h.group(3)),int(h.group(4));e['fase']=('Eliminatoria %s'%h.group(2)) if rnd==1 else ('Semifinal %s'%h.group(2) if rnd==tot-1 else 'Repechaje %s'%h.group(2));x['p']=int(h.group(1))
        else: e['fase']='Eliminatoria';x['st']='No largó'
    e['cr']=[x];r['ev'].append(e)
# Panamericanos (solo podios, Wikipedia)
PAN={1955:('1955-03-20','Ciudad de México, México'),1959:('1959-08-30','Chicago, Estados Unidos'),1967:('1967-08-01','Winnipeg, Canadá'),1975:('1975-10-20','Ciudad de México, México'),1979:('1979-07-10','San Juan, Puerto Rico')}
EVB={"Men's single sculls":'1x',"Men's double sculls":'2x',"Men's coxless pair":'2-',"Men's coxed pair":'2+',"Men's coxless four":'4-',"Men's coxed four":'4+',"Men's eight":'8+'}
P="""1955;Men's double sculls;2;Carlos Pineiro, Juan Cremer
1967;Men's double sculls;3;Alberto Dulce, Héctor Ferreira
1955;Men's coxless pair;1;Jorge Glusman, Eduardo Glusman
1959;Men's coxless pair;3;Carlos Castillo, Julio Citta
1975;Men's coxless pair;2;Jorge Molina, Juan Tuma
1955;Men's coxed pair;1;Osvaldo Allegretti, Ricardo Bratschi, Juan Vega
1959;Men's coxed pair;2;Ricardo González, Jorge Somlay, Osvaldo Cavagnaro
1967;Men's coxed pair;2;Vicente Dean, Rafael Gabbs, Aldo Pravia
1979;Men's coxed pair;2;Alfredo Pereyra, Jorge Pereyra, Victor Yuri
1955;Men's coxless four;1;Rubén Cossettini, Guido Mazzotta, Juan Gómez, Luis Pecchenino
1959;Men's coxless four;2;Juan Huber, Pablo Ferrero, Héctor Moni, Mario Maire
1975;Men's coxless four;2;José Czcy, Osvaldo Quiroga, Carlos Denari, Pablo Velázquez
1955;Men's coxed four;1;Jorge Schneider, Alfredo Czerner, Juan Ecker, Emilio Czerner, Gerardo Santos
1959;Men's coxed four;2;Juan Pedro Lier, Roberto Parsoglio, Oscar Rompani, Jorge Somlay, Osvaldo Cavagnaro
1967;Men's coxed four;2;Hugo Aberastegui, Guillermo Segurado, Juan Gómez, José María Robledo, Rolando Locatelli
1955;Men's eight;2;Juan Ecker, Alfredo Czerner, Jorge Schneider, Emilio Czerner, Gerardo Santos
1959;Men's eight;3;Pablo Ferrero, Ricardo González, Juan Huber, Juan Pedro Lier, Mario Maire, Héctor Moni, Roberto Parsoglio, Jorge Somlay, Osvaldo Cavagnaro
1975;Men's eight;3;Gerardo Constantini, Miguel Castro, Ricardo Rodríguez, Guillermo Pedernera, José Pechechino, Hugo Aberastegui, Gustavo Lindfelder, Raúl Tettamanti, Jorge Segurado"""
for line in P.split('\n'):
    y,ev,pos,nm=line.split(';');y=int(y);b=EVB[ev];names=[n.strip() for n in nm.split(',')]
    d,p=PAN[y];rid='juegos-panamericanos-%d'%y
    r=regs.setdefault(rid,{'id':rid,'n':'Juegos Panamericanos %d (%s)'%(y,p),'d':d,'d2':d,'p':p,'k':'Internacional','m':2000,'parcial':1,'fuente':'Wikipedia (List of Pan American Games medalists in rowing): solo los podios argentinos','ev':[]})
    if b=='8+' and len(names)<9: x={'cl':'arg','rw':names[:-1],'cox':names[-1]}
    else: x=crew(b,names)
    x['p']=int(pos);r['ev'].append({'n':len(r['ev'])+1,'b':b,'c':'sen','g':'M','x':'','m':2000,'fase':'Final A','cr':[x]})
FIX={'Ricardo Ibarra':'Ricardo Daniel Ibarra','Juan Pedro Lier':'Pedro Juan Lier','Natalio Rossi':'Natalio Pablo Rossi'}
for r in regs.values():
    for e in r['ev']:
        for x in e['cr']:
            x['rw']=[FIX.get(n,n) for n in x['rw']]
            if x.get('cox'):x['cox']=FIX.get(x['cox'],x['cox'])
            if r['id']=='juegos-panamericanos-1967' and e['b']=='4+':x['rw']=['Juan Carlos Gómez' if n=='Juan Gómez' else n for n in x['rw']]
for rid,r in regs.items():
    json.dump(r,open(OUT+rid+'.json','w'),ensure_ascii=False,indent=0)
print(' '.join(sorted(regs)))
