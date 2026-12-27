# Ciudad (c) y año de fundación (f) de los clubes argentinos. Años verificados en fuentes públicas.
import json
BA='Buenos Aires';SF='Santa Fe';ER='Entre Ríos'
C={'barc':'Tigre, '+BA,'tbc':'Tigre, '+BA,'crlm':'Tigre, '+BA,'crt':'Tigre, '+BA,'rca':'Tigre, '+BA,'cci':'Tigre, '+BA,'cre':'Tigre, '+BA,
 'crha':'Tigre, '+BA,'nrc':'Tigre, '+BA,'csdba':'Tigre, '+BA,'cra':'Tigre, '+BA,'crl':'Tigre, '+BA,'cnh':'Tigre, '+BA,'emrt':'Tigre, '+BA,'cnd':'Nordelta, Tigre, '+BA,
 'csf':'San Fernando, '+BA,'cnsi':'San Isidro, '+BA,'cbc':'Campana, '+BA,'cnz':'Zárate, '+BA,'emz':'Zárate, '+BA,'crsn':'San Nicolás de los Arroyos, '+BA,
 'crlp':'Ensenada, '+BA,'cne':'Ensenada, '+BA,'enm':'Río Santiago, Ensenada, '+BA,'cnmp':'Mar del Plata, '+BA,'caaa':'Mar del Plata, '+BA,'crmiramar':'Miramar, '+BA,
 'ycpm':'Ciudad de Buenos Aires',
 'rrc':'Rosario, '+SF,'crr':'Rosario, '+SF,'cralb':'Rosario, '+SF,'cnr':'Rosario, '+SF,'carc':'Rosario, '+SF,'pnbe':'Rosario, '+SF,
 'crsf':'Santa Fe, '+SF,'avp':'Santa Fe, '+SF,'cnvc':'Villa Constitución, '+SF,'asrc':'Arroyo Seco, '+SF,'crcor':'Coronda, '+SF,'crvgg':'Villa Gobernador Gálvez, '+SF,
 'prc':'Paraná, '+ER,'cnp':'Paraná, '+ER,'crcon':'Concordia, '+ER,'cru':'Concepción del Uruguay, '+ER,'crg':'Gualeguaychú, '+ER,'cdaf':'Federación, '+ER,'lrc':'Pueblo Liebig, '+ER,
 'cnma':'Rosario, '+SF,'tupa':'Santa Fe, '+SF,'crab':'La Boca, Ciudad de Buenos Aires','cnet':'Jáuregui, Luján, '+BA,'bigornia':'Mendoza',
 'cnsa':'Rosario, '+SF,
 'crc':'Corrientes','cnrp':'Corrientes','cmr':'Mendoza','crb':'San Carlos de Bariloche, Río Negro','acr':'Villa Carlos Paz, Córdoba'}
F={'barc':1873,'crlm':1876,'rrc':1887,'tbc':1888,'crt':1890,'crsf':1892,'crsn':1892,'rca':1905,'cmr':1909,'cci':1910,'cnsi':1910,'cre':1912,'crha':1913,
 'nrc':1916,'prc':1917,'crr':1917,'cralb':1919,'cra':1920,'crl':1920,'csf':1923,'crc':1923,'cnmp':1925,'cnz':1928,'cnh':1935,'cre':1912,'cbc':1898,'cnma':1984,'tupa':2007,'crlp':1902,'cnvc':1934,'crcon':1906,'csdba':1913,'cnsa':1931,'cnp':1985,'carc':1889}
# cuentas de Instagram (la de remo cuando el club tiene una aparte)
IG={'crc':'remoycanotaje.crc','rrc':'rrc_remo','crsf':'crsf.remo','crb':'crbbariloche','tbc':'equipo.tbc','raggio':'remo.raggio.oficial','crr':'remo.crr',
 'prc':'remoparanarowingclub','cnmp':'remo_cnmp','crha':'remocrha','cnh':'hacoajremo','crl':'regataslaviron','nrc':'remo.nahuel','cnma':'remomalvinas',
 'cra':'americarowing','rca':'rowingclubargentino','crsn':'crsn.oficial','crlm':'clubderegataslamarina','cci':'club_canottieri','cbc':'remo.cbc',
 'crab':'regatas_brown','crt':'clubderemoteutonia','cnz':'nautico.zarate','cre':'remeros.escandinavos','cnet':'clubtimon','crlp':'remocrlp','cnvc':'cnvc_remo','pnbe':'remo_pnbe','carc':'remo.carc','csdba':'clubsuizo.bsas'}
for d in ['/home/claude/ampollados/public/data','/home/claude/paladas/data']:
    f=d+'/index.json';x=json.load(open(f))
    for k,v in C.items():
        if k in x['clubes']:x['clubes'][k]['c']=v
    for k,v in F.items():
        if k in x['clubes']:x['clubes'][k]['f']=v
    for k,v in IG.items():
        if k in x['clubes']:x['clubes'][k]['ig']=v
    json.dump(x,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('club_info',len(C),len(F))
