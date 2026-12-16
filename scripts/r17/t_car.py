import sys;sys.path.insert(0,'/home/claude/r17/py')
import ocrpdf,p17
f='/home/claude/r17/src/CAR2017-RESULTADOS-SABADO.pdf'
ocrpdf.install(f,True)
ev,bad=p17.run(f)
print(len(ev),'bad',len(bad),bad[:5])
for e in ev[:12]:print(e['n'],e['fase'],e['desc'][:30],[(x['cl'],x['p'],x['rw'][:2]) for x in e['cr']])
