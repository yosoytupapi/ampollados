import sys,json,collections
sys.path.insert(0,'/home/claude/r17/py')
import b17,p16
S='/home/claude/r15/src/'
REG=[('cnvc-22marzo2015-oficial-resultados.pdf','oficial-cril-villa-constitucion-2015-03','Regata Oficial CRIL','2015-03-22','Villa Constitución, Santa Fe','Oficial AARA'),
('crit-17may2015-resultados.pdf','oficial-crit-2015-05','Regata Oficial CRIT','2015-05-17','Tigre','Oficial AARA'),
('cril-6y7jun2015-resultados.pdf','oficial-cril-santa-fe-2015','Regata Oficial CRIL y Regata de Velocidad','2015-06-07','Santa Fe','Oficial AARA'),
('crit-pna-12jul2015-resultados.pdf','oficial-crit-pna-2015','Regata Oficial CRIT en la Pista Nacional','2015-07-12','Pista Nacional de Remo, Tigre','Oficial AARA'),
('cralb-10may2015-resultados.pdf','promocional-cralb-2015','Regata Promocional Club Remeros Alberdi','2015-05-10','Rosario, Santa Fe','Promocional'),
('CNVC-28jun2015-promo.pdf','promocional-villa-constitucion-2015-06','Regata Promocional CNVC','2015-06-28','Villa Constitución, Santa Fe','Promocional'),
('crctes-16ago2015-promo-resultados.pdf','promocional-crc-2015','Regata Promocional Club de Regatas Corrientes','2015-08-16','Corrientes','Promocional'),
('CRSF-20SET2015-PROMO-MASTER.pdf','promocional-crsf-2015','Regata Promocional y Master CRSF','2015-09-20','Santa Fe','Promocional'),
('cnz-1nov2015-promo-resultados.pdf','promocional-cnz-2015','Regata Promocional CNZ','2015-11-01','Zárate, Buenos Aires','Promocional'),
('prc-12abr2015-promo.pdf','promocional-prc-2015','Regata Promocional Paraná Rowing Club','2015-04-12','Paraná, Entre Ríos','Promocional'),
('cci-promo-29mar2015-resultados.pdf','promocional-cci-2015','Regata Promocional CCI','2015-03-29','Tigre','Promocional'),
('cbc-28nov2015-promo-resultados.pdf','promocional-cbc-2015','Regata Promocional CBC','2015-11-28','Campana, Buenos Aires','Promocional')]
ids=[]
for f,id_,n,d,p,k in REG:
    ev,bad=p16.run(S+f);ev=b17.norm(ev)
    for e in ev:
        for x in e['cr']:
            if x.get('cox') is None:pass
    R={'id':id_,'n':n,'d':d,'p':p,'m':2000,'k':k,'fuente':b17.SRC,'ev':ev}
    json.dump(R,open('/home/claude/rcar/out/'+id_+'.json','w'),ensure_ascii=False,separators=(',',':'))
    ids.append(id_);print(id_,len(ev),sum(len(e['cr']) for e in ev),'bad',len(bad),[c for c,_ in collections.Counter(x['cl'] for e in ev for x in e['cr']).most_common(40)])
open('/tmp/ids15.txt','w').write(' '.join(ids))
