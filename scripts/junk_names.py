# Saca marcadores sueltos que quedaron como remeros (F, M, X, L, T, una letra) y basura de OCR. Idempotente.
import json,glob
J={'¡madre'}
n=0
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','moved.json','alias.json')):continue
        d=json.load(open(f));ch=False
        for e in d.get('ev',[]) if isinstance(d,dict) else []:
            for x in e['cr']:
                rw=x.get('rw') or [];rc=x.get('rc')
                keep=[k for k,r in enumerate(rw) if not (len(r.strip())<=1 or r.strip() in J)]
                if len(keep)!=len(rw):
                    x['rw']=[rw[k] for k in keep]
                    if rc: x['rc']=[rc[k] for k in keep if k<len(rc)]
                    ch=True;n+=len(rw)-len(keep)
        if ch: json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('junk_names',n)
