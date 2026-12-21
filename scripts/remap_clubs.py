# Unifica clubes duplicados (idempotente)
import json,glob,os
MAP={'etrt':'tupa','csba':'csdba','crm':'crmer','lcr':'crl','crcdia':'crcon','crpl':'crlp','escnaval':'enm','etr':'raggio','n2124':'cn2124','cslv':'csalv','crcol':'colonia','tba':'tbc','crmur':'crmuru','ccr':'colonia','?':'barc'}
NAMES={'crb':{'s':'CRB','n':'Club de Regatas Bariloche'},'raggio':{'s':'Raggio','n':'Escuelas Técnicas Raggio'},'cn':{'s':'CN','n':'Centro Naval'},'emrt':{'s':'EMRT','n':'Escuela Municipal de Remo de Tigre'},'cril':{'s':'CRIL','n':'Comisión Internacional de Remo del Litoral'}}
k=0
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/','/home/claude/rcar/out/'):
    for f in glob.glob(base+'*.json'):
        n=os.path.basename(f)
        if n in('alias.json','moved.json'):continue
        d=json.load(open(f))
        if n=='index.json':
            C=d['clubes'];ch=False
            for a in MAP:
                if a in C:del C[a];ch=True
            for a,v in NAMES.items():
                if a in C and C[a].get('n')!=v['n']:C[a].update(v);ch=True
            if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
            continue
        ch=False
        for e in d.get('ev',[]):
            for x in e.get('cr',[]):
                if x.get('cl') in MAP:x['cl']=MAP[x['cl']];ch=True;k+=1
                if x.get('rc') and any(c in MAP for c in x['rc']):x['rc']=[MAP.get(c,c) for c in x['rc']];ch=True
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
m=json.load(open('/home/claude/dedup/manual.json'));mm={}
for key,v in m.items():
    cl,s=key.split('|',1);cl=MAP.get(cl,cl)
    if isinstance(v,list):v=[v[0],MAP.get(v[1],v[1])]
    mm[cl+'|'+s]=v
json.dump(mm,open('/home/claude/dedup/manual.json','w'),ensure_ascii=False)
print('botes reasignados',k)
