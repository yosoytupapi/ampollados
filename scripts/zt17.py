import re,subprocess,json,sys
sys.path.insert(0,'/home/claude/trav/py');sys.path.insert(0,'/home/claude/r26/py')
import oldtrav
from trav import events
f='/home/claude/trav/src/2017-cci.pdf'
rows,bad=oldtrav.parse(f)
txt=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
G={}
for l in txt.split('\n'):
    m=re.search(r'\s(\d{1,3})\s+[A-Z]{2,6}\s+(\d{1,2}):(\d{2}(?:\.\d)?)\s+(\d+)º\s*$',l)
    if m and 'GRAL' not in l:G.setdefault(int(m[1]),(int(m[2])*60+float(m[3]),int(m[4])))
h=4;prev=0
for nro,(s,pg) in sorted(G.items(),key=lambda kv:kv[1][1]):
    while s+h*3600<prev-1:h+=1
    t=s+h*3600;prev=t
    if nro in rows:rows[nro]['t']=round(t,1);rows[nro]['st']=''
ev=events(rows,None)
for e in ev:
    for x in e['cr']:
        r=rows[x['nro']]
        if any(c!=x['cl'] for c in r['rc']):x['rc']=r['rc']
R={'id':'zarate-tigre-2017','n':'Regata Zárate-Tigre (CCI)','d':'2017-10-15','p':'Tigre','m':0,'k':'Travesía','fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del organizador. La planilla omite las horas en los tiempos; se completaron por el orden de llegada (el primero llegó en 4:52:33).','ev':ev}
json.dump(R,open('/home/claude/rcar/out/zarate-tigre-2017.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(G),len(rows),[(e['c'],e['g'],[(x['p'],round(x['t'] or 0)) for x in e['cr'][:2]]) for e in ev[:5]])
