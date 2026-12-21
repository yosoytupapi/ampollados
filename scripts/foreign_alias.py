# no mezclar remeros entre clubes argentinos y extranjeros (ext/pais)
import json
C=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
FOR={k for k,v in C.items() if (v.get('ext') or v.get('pais')) and k!='arg'}
for f in ['/home/claude/ampollados/public/data/alias.json','/home/claude/paladas/data/alias.json']:
    A=json.load(open(f));n=0
    for k,v in list(A.items()):
        if isinstance(v,list):
            src=k.split('|')[0];dst=v[1]
            if dst in FOR and src not in FOR:A[k]=v[0];n+=1
    json.dump(A,open(f,'w'),ensure_ascii=False,separators=(',',':'));print('alias extranjeros deshechos',n)
