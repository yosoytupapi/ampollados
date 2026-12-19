import json
EV=json.load(open('ev.json'))
F={'Valentna Galvan':'Valentina Galvan','justina Judgar':'Justina Jugdar','Bernadita Uribe':'Bernardita Uribe','Erica Michelou':'Erica Micheloud','Erika Micheloud':'Erica Micheloud','Florencia Satler':'Florencia Sattler',
'natalia Derudi':'Natalia Derudi','Cruz Sione Juan':'Juan Cruz Sione','Juaquín Carena':'Joaquin Carena','Gaspar Pérez M.':'Gaspar Pérez','matías López':'Matías López','Maias Lopez':'Matías López',
'Fernandez Yair':'Yair Fernandez','tomas Demarco':'Tomas Demarco','Toso Thomas':'Thomas Toso','Fernandez Javier':'Javier Fernandez','Almeda Ignacio':'Ignacio Almeda','Machado Valentin':'Valentin Machado',
'Ignacio Prieto Juan':'Juan Ignacio Prieto','Hornus Patricia':'Patricia Hornus','Racigh Veronica':'Veronica Racigh','Ali Margarita':'Margarita Ali','Galli Laura':'Laura Galli','Chiozza Maria':'Maria Chiozza',
'Riquelme Monica':'Monica Riquelme','Alfredo Eptein':'Alfredo Epstein','Verronica Galdon':'Veronica Galdon','Andrada Diego':'Diego Andrada','Praderio Mariela':'Mariela Praderio','Esquivel Maria':'Maria Esquivel',
'oscar Hesler':'Oscar Hesler','Marcelo Geremias':'Marcelo Geremia','Italo Dario - Gomez':'Italo Dario Gomez','A Costa Dario':'Dario Acosta','Federico Dugwailer':'Federico Duttweiler','Jakelina Ferrero':'Jaquelina Ferrero'}
S={'1x':1,'2x':2,'4x':4,'4+':4,'8+':8,'2-':2,'4-':4}
out=[];seen={}
for e in EV:
    if e['n']==37:
        seen[37]=seen.get(37,0)+1;e['x']='Serie %d'%seen[37]
    cr=[]
    for r in e['cr']:
        r['rw']=[F.get(n,n) for n in r['rw']]
        if r.get('cox'):r['cox']=F.get(r['cox'],r['cox'])
        k=S[e['b']]
        if e['b'].endswith('+') and len(r['rw'])==k+1 and not r.get('cox'):r['cox']=r['rw'].pop()
        r['rw']=r['rw'][:k]
        if len(r['rw'])<k:continue
        cr.append(r)
    if cr:e['cr']=cr;out.append(e)
d={'id':'especial-cru-2017','n':'2ª Regata Especial ACRER y 1er Campeonato Entrerriano','d':'2017-08-20','p':'Concepción del Uruguay, Entre Ríos','m':None,'k':'Oficial','org':'Asociación de Clubes de Remo de Entre Ríos','fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del organizador','ev':out}
json.dump(d,open('/home/claude/rcar/out/especial-cru-2017.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),sum(len(e['cr']) for e in out))
