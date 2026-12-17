import sys,json,collections
sys.path.insert(0,'/home/claude/r17/py')
import b17,p16,p17
S='/home/claude/r16/src/'
REG=[(p16,'CRIT-24abr2016-resultados.pdf','oficial-crit-2016-04','Regata Oficial CRIT','2016-04-24','Tigre','Oficial AARA'),
(p16,'CRIL-20-03-16-RESULTADOS.pdf','oficial-cril-la-plata-2016','Regata Oficial CRIL N° 237','2016-03-20','La Plata, Buenos Aires','Oficial AARA'),
(p16,'crit-8may2016-promo-rersultados.pdf','promocional-crit-2016-05','Regata Promocional CRIT','2016-05-08','Tigre','Promocional'),
(p17,'CRIT-4SET2016-resultados.pdf','promocional-crit-barc-2016','Regata Promocional CRIT-BARC','2016-09-04','Tigre','Promocional'),
(p17,'CNZ-PROMO-5NOV2016-RESULTADOS.pdf','promocional-cnz-2016','Regata Promocional 88° Aniversario CNZ','2016-11-06','Zárate, Buenos Aires','Promocional'),
(p17,'carrizal-20ago2016-especial.pdf','especial-carrizal-2016','Sprint Bicentenario (Club Mendoza de Regatas)','2016-08-20','El Carrizal, Mendoza','Oficial AARA')]
ids=[]
for mod,f,id_,n,d,p,k in REG:
    ev,bad=mod.run(S+f);ev=b17.norm(ev)
    R={'id':id_,'n':n,'d':d,'p':p,'m':2000,'k':k,'fuente':b17.SRC,'ev':ev}
    json.dump(R,open('/home/claude/rcar/out/'+id_+'.json','w'),ensure_ascii=False,separators=(',',':'))
    ids.append(id_);print(id_,len(ev),sum(len(e['cr']) for e in ev),'bad',len(bad),collections.Counter(x['cl'] for e in ev for x in e['cr']).most_common(30))
open('/tmp/ids16.txt','w').write(' '.join(ids))
