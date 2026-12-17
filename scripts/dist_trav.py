# Distancias de travesía (datos de Manuel, dic 2026). Se aplican a la regata y a las pruebas sin distancia propia.
import json,glob,re,os
D=[(r'^regata-dia-de-la-mujer-rca-',14000),(r'^travesia-csf-',16000),(r'^travesia-cnh-',21000),(r'^travesia-hacoaj-',21000),
   (r'^travesia-barc-',22500),(r'^copa-alberto-madero-',22500),(r'^travesia-tbc-',23800),(r'^zarate-tigre-',64000)]
n=0
for base in ['/home/claude/ampollados/public/data/','/home/claude/paladas/data/','/home/claude/rcar/out/']:
    for f in glob.glob(base+'*.json'):
        rid=os.path.basename(f)[:-5]
        m=next((d for p,d in D if re.match(p,rid)),None)
        if not m:continue
        r=json.load(open(f))
        if r.get('k')!='Travesía':continue
        ch=r.get('m')!=m
        r['m']=m
        for e in r.get('ev',[]):
            if not e.get('m'):e['m']=m;ch=True
        if ch:json.dump(r,open(f,'w'),ensure_ascii=False,separators=(',',':'));n+=1
print('distancias travesía actualizadas',n)
