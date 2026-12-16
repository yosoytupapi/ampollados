import re,subprocess,json,sys
sys.path.insert(0,'/home/claude/trav/py')
from oldtrav import split_crew,fixname,CODE
f='/home/claude/r18/src/RCA-REGATA-MUJER 2018-RESULTADOS.pdf'
T=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
CODE.update({'CSBA':'csdba','COMBINADO':None,'COMB':None})
R=re.compile(r'^\s*(\d+)\s+(.+?)\s+([A-Z][A-Za-z./]{1,20}|COMBINADO)\s+F(\d\d)\s+(\d+:\d\d:\d\d,\d+|\S.*?)(?:\s+(\d+))?\s*$')
rows={};bad=[]
for l in T.split('\n'):
    m=R.match(l)
    if not m:
        if re.match(r'^\s*\d+\s+[A-Z]',l):bad.append(l)
        continue
    nro,mid,cl,c,tm,pos=m.groups()
    crew=split_crew(mid)
    rw=[fixname(n) for n,_ in crew];rc=[x for _,x in crew]
    main=(None if '/' in cl else CODE.get(cl.upper())) or max(set([x for x in rc if x]),key=rc.count)
    t=None
    mt=re.match(r'(\d+):(\d\d):(\d\d),(\d+)',tm)
    if mt:t=round(int(mt[1])*3600+int(mt[2])*60+int(mt[3])+int(mt[4])/100,2)
    o={'cl':main,'l':'','t':t,'p':None,'rw':rw}
    if any(x and x!=main for x in rc):o['rc']=[x or main for x in rc]
    if not t:o['st']=tm.strip()
    if nro not in rows:rows[nro]=(c,o)
ev={}
for c,o in rows.values():ev.setdefault(c,[]).append(o)
E=[]
for i,c in enumerate(sorted(ev)):
    cr=ev[c];a=sorted([o for o in cr if o['t']],key=lambda o:o['t']);b=[o for o in cr if not o['t']]
    for j,o in enumerate(a):o['p']=j+1
    E.append({'n':i+1,'b':'f','c':c,'g':'F','x':'','fase':'','m':14000,'cr':a+b})
ph=json.load(open('/home/claude/ampollados/public/data/regata-dia-de-la-mujer-rca-2018.json'))
Rg={k:v for k,v in ph.items() if k not in('ev','sd','org')}
Rg.update(n='Regata Día Internacional de la Mujer',m=14000,fuente='Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del organizador (Rowing Club Argentino)',ev=E)
json.dump(Rg,open('/home/claude/rcar/out/regata-dia-de-la-mujer-rca-2018.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(rows),'bad',len(bad));[print(' B',b[:150]) for b in bad[:8]]
for e in E:print(e['c'],len(e['cr']),[(o['p'],o['cl'],o['rw'],o.get('rc')) for o in e['cr'][:2]])
