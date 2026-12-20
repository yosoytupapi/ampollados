import json,sys,re
sys.path.insert(0,'.')
import sx
C=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
REG=[('VC260812_resul_oficiales.xls','oficial-cril-villa-constitucion-2012-08','Regata Oficial CRIL','2012-08-26','Villa Constitución, Santa Fe'),
('ResultadosOficial22ago2010.xls','oficial-tigre-2010-08','Regata Oficial','2010-08-22','Tigre'),
('ProgrOficiales30oct2011.xlsx','oficial-rio-santiago-2011','Regata Oficial Río Santiago','2011-10-30','Río Santiago, Ensenada')]
ONLY=sys.argv[1:] 
for f,i,n,d,p in REG:
    if ONLY and i not in ONLY:continue
    ev=sx.norm(sx.parse('/home/claude/r10/src/'+f))
    bad=[]
    for e in ev:
        e.pop('_h',None)
        if e['c']=='?':bad.append(('cat',e['n']))
        for x in e['cr']:
            if x['cl'].startswith('?') or x['cl'] not in C:bad.append(('club',x['cl']))
    ev=[e for e in ev if e['c']!='?' and e['cr']]
    for e in ev:e['cr']=[x for x in e['cr'] if x['cl'] in C]
    out={'id':i,'n':n,'d':d,'p':p,'k':'Oficial AARA','m':2000,'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), planilla de resultados del sistema de sorteo de la AARA','ev':ev}
    json.dump(out,open('/home/claude/rcar/out/'+i+'.json','w'),ensure_ascii=False,separators=(',',':'))
    print(i,len(ev),sum(len(e['cr']) for e in ev),'bad',bad)
