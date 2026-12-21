import json,sys
L={'barc':{'w':'https://barc.com.ar','ig':'buenosairesrowingclub'},
'cnh':{'w':'https://www.hacoaj.org.ar','ig':'hacoajoficial'},
'crha':{'w':'https://www.crha.org.ar','ig':'clubrha'},
'rca':{'w':'https://rowingclubargentino.com.ar'},
'tupa':{'ig':'tuparemo'},'tbc':{'ig':'tigreboatclub'},'acr':{'ig':'remoacr'},'cbc':{'ig':'campanaboatclub'}}
L.update({
'csf':{'w':'https://clubsanfernando.org.ar','ig':'csf_oficial'},'crl':{'w':'https://www.clublaviron.com.ar','ig':'regataslaviron'},
'crlm':{'w':'https://www.crlm.org.ar','ig':'clubderegataslamarina'},'crsn':{'w':'https://crsn.com.ar','ig':'club_de_regatas_san_nicolas'},
'cnmp':{'w':'https://cnmp.org.ar','ig':'clubnauticomardelplata'},'crlp':{'w':'https://www.crlp.com.ar'},'cnet':{'w':'https://clubeltimon.com.ar','ig':'clubtimon'},
'cbc':{'w':'https://cbc.org.ar','ig':'campanaboatclub'},'cnsi':{'w':'https://cnsi.org.ar','ig':'cnsi_oficial'},'raggio':{'w':'http://www.escuelaraggio.edu.ar'},
'rrc':{'w':'https://rosariorowingclub.com.ar'},'carc':{'w':'https://rosariocentral.com/deportes-amateurs/'},'crr':{'w':'https://www.clubderegatasrosario.com.ar'},
'cralb':{'w':'https://clubremerosalberdi.com.ar','ig':'remerosalberdi'},'cnvc':{'w':'https://cnvc.com.ar'},'tupa':{'w':'https://www.escuelatupa.com.ar','ig':'tuparemo'},
'cnsa':{'w':'https://cnsa.com.ar'},'pnbe':{'w':'https://pnbe.com.ar/wp/'},'cnr':{'w':'https://clubnauticorosario.com.ar'},
'prc':{'w':'https://www.paranarowingclub.com.ar','ig':'paranarowingclub'},'cru':{'w':'https://clubregatasuruguay.com.ar','ig':'clubregatasuruguay'},
'crg':{'w':'https://clubregatas.com.ar','ig':'clubregatasgchu'},'cnp':{'w':'https://www.clubnauticoparana.com','ig':'clubnauticoparana'},
'cmr':{'w':'https://regatasmendoza.com.ar','ig':'regatasmendoza'},'acr':{'w':'https://acr.com.ar','ig':'remoacr'},
'crc':{'w':'https://crc.org.ar/w/','ig':'clubderegatascorrientes'},'cra':{'ig':'clubderegatasamerica'},'enm':{'w':'https://www.escuelanaval.mil.ar'}})
for d in ['/home/claude/ampollados/public/data','/home/claude/paladas/data']:
    f=d+'/index.json';x=json.load(open(f))
    for k,v in L.items():
        if k in x['clubes']:x['clubes'][k].update(v)
    json.dump(x,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('ok',len(L))
