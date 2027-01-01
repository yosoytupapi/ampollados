# Correcciones manuales de nombres (reportadas por usuarios). Se aplican a los datos y al alias.
import json,glob,sys
RULES=[  # (club, nombre en datos, condicion, nombre correcto)
 ('barc','Pedro Dickson',lambda e:True,'Peter Dickson'),
 ('arg','Rodrigo Enriquez',lambda e:e.get('_r','')>'' and not e.get('_r','').endswith('1992'),'Rodrigo Enriquez Andresson'),  # el de 1992 es el padre
 ('arg','Pedro Dickson',lambda e:True,'Peter Dickson'),
 ('arg','Felicity Dickson',lambda e:True,'Felicitas Lourdes Dickson'),
 ('barc','Dickson',lambda e:e.get('g') in ('M','X'),'Peter Dickson'),
 ('barc','Dickson',lambda e:e.get('g')=='F','Felicitas Dickson'),
 # Corrección de Manuel Schoo (CAR 2018): el doble par junior fue Duncan Dickson con Manuel Schoo; el dos sin timonel, Peter Dickson con Francisco Schoo
 ('barc','Peter Dickson',lambda e:e.get('_r')=='campeonato-argentino-2018' and e['n']==21,'Duncan Alan Kirk Dickson'),
 ('barc','Schoo',lambda e:e.get('_r')=='campeonato-argentino-2018' and e['n']==21,'Manuel Schoo'),
 ('barc','Schoo',lambda e:e.get('_r')=='campeonato-argentino-2018' and e['n'] in (14,57),'Francisco Schoo'),
 # Confirmado por Manuel: Sol Ordás y Sol Amaya son la misma remera (Amaya es el apellido materno)
 ('*','María Sol Amaya',lambda e:True,'María Sol Ordás'),
 ('*','Maria Sol Amaya',lambda e:True,'María Sol Ordás'),
 ('*','María Sol Ordas',lambda e:True,'María Sol Ordás'),
 ('*','Maria Sol Ordas',lambda e:True,'María Sol Ordás'),
 ('*','Sol Ordas',lambda e:True,'María Sol Ordás'),
]
n=0
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','alias.json')):continue
        d=json.load(open(f));ch=False
        if not isinstance(d,dict):continue
        for e in d.get('ev',[]):
            e['_r']=d.get('id')
            for x in e['cr']:
                for cl,old,cond,new in RULES:
                    if (cl=='*' or x.get('cl')==cl) and cond(e):
                        if old in x['rw']:x['rw']=[new if r==old else r for r in x['rw']];ch=True;n+=1
                        if x.get('cox')==old:x['cox']=new;ch=True;n+=1
        for e in d.get('ev',[]):e.pop('_r',None)
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
M=json.load(open('/home/claude/dedup/manual.json'))
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
    a=json.load(open(base+'alias.json'));a.update(M);json.dump(a,open(base+'alias.json','w'),ensure_ascii=False,separators=(',',':'))
print('reemplazos',n)
