# Correcciones puntuales de la auditoría de perfiles (idempotente)
import json,os
BASES=['/home/claude/ampollados/public/data/','/home/claude/paladas/data/','/home/claude/rcar/out/']
# (regata, condicion de prueba, nombre a quitar del bote)
QUITAR=[('campeonato-argentino-2019',{'c':'jun'},'Claudio Massaccesi'),('campeonato-argentino-2019',{'c':'jun'},'Gustavo Oscar Calderón'),
('campeonato-argentino-2019',{'c':'jun'},'Mario Norberto Prado'),('campeonato-argentino-2016',{'c':'mas'},'Patricio César Tardieu'),
('oficial-crit-2016-04',{'c':'mas'},'Marcos Uguelli'),('velocidad-villa-constitucion-2026-03',{'c':'mas'},'Antonio Daniel Méndez'),
('campeonato-argentino-2011',{'c':'mas'},'Mariano Rodriguez'),('campeonato-argentino-2012',{'c':'mas'},'Mariano Rodriguez'),
('campeonato-argentino-2012',{'c':'mas'},'Andres Fernandez'),('campeonato-argentino-2019',{'c':'s16'},'Ruben Dario Sosa'),
('promocional-crc-integracion-2014',{'c':'mas'},'Jorge Centurion')]
CAR18={'F':{'Luchiapuig':'Josefina Luchia Puig','Amador':'Catalina Amador','Lopezleon':'Alexia Lopez Leon'},'M':{'Luchiapuig':'Agustin Luchia Puig'}}
for b in BASES:
    p=b+'campeonato-argentino-2018.json'
    if os.path.exists(p):
        d=json.load(open(p));k=0
        for e in d['ev']:
            for x in e['cr']:
                if x['cl']!='barc':continue
                m=CAR18.get(e.get('g'),{})
                nw=[m.get(r,r) for r in x['rw']]
                if nw!=x['rw']:x['rw']=nw;k+=1
        if k:json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'));print('car2018 luchia',k)
    p=b+'oficial-crit-2016-04.json'
    if os.path.exists(p):
        t=open(p).read();t2=t.replace('"M. Gil Diaz","De Vivar F.Baldonado"','"M. Gil Díaz de Vivar","F. Baldonado"')
        if t2!=t:open(p,'w').write(t2);print('crit-2016 Gil Díaz de Vivar')
    for f in sorted({q[0] for q in QUITAR}|{'promocional-prc-2015'}):
        p=b+f+'.json'
        if not os.path.exists(p):continue
        d=json.load(open(p));ch=0
        for e in d['ev']:
            for rid,cond,name in QUITAR:
                if rid!=f or any(e.get(k)!=v for k,v in cond.items()):continue
                for x in e['cr']:
                    if name in x['rw']:
                        i=x['rw'].index(name);x['rw'].pop(i)
                        if x.get('rc') and i<len(x['rc']):x['rc'].pop(i)
                        ch+=1
            if f=='promocional-prc-2015':
                # Paseo de damas abierto (Sub 16 y master juntas): va como Libre
                if str(e['n'])=='7' and e['b']=='paseo' and e['c'] in('s16','mas') and e['g']=='F':e['c']='lib';ch+=1
                # bote master femenino del PRC metido en el 4x Sub 16 varones
                if str(e['n'])=='22' and e['b']=='4x' and e['c']=='s16':
                    n0=len(e['cr']);e['cr']=[x for x in e['cr'] if not ('Vanesa Sanchez' in x['rw'] and x['cl']=='prc')];ch+=n0-len(e['cr'])
        if ch:json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'));print(b.split('/')[3],f,ch)
