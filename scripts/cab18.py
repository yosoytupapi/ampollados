import re,subprocess,json,sys
sys.path.insert(0,'/home/claude/trav/py')
from oldtrav import CODE,GN,norm
def order(n):
    t=n.split()
    if len(t)<2:return n
    g=lambda w:GN.get(norm(w).rstrip('.'),0)
    if g(t[0])>=2:return n
    k=len(t)
    while k>1 and g(t[k-1])>=2:k-=1
    return ' '.join(t[k:]+t[:k]) if k<len(t) else n
f='/home/claude/r18/src/TBC-CABECERA2018-RESULTADOS(2).pdf'
T=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout.split('\n')
CODE.update({'ETR':'etr','EMRT':'emrt','CSBA':'csdba'})
def tt(s):
    m=re.match(r'(?:(\d+):)?(\d+):(\d\d),(\d+)',s);return round((int(m[1] or 0))*3600+int(m[2])*60+int(m[3])+int(m[4])/100,2)
def cat(s,b):
    s0=s;s=s.replace('8+','').strip()
    g='X' if 'Mixto' in s else 'F' if 'Fem' in s else 'M'
    c='sen';x=''
    for k,v in [('Sub-14','s14'),('Sub-16','s16'),('Sub-23','b'),('Junior','jun'),('Menor','men'),('Master','mas'),('Libre','lib'),('Senior','sen'),('Promoc','sen')]:
        if k in s:c=v;break
    if 'PL' in s:x='Peso ligero'
    if 'Promoc' in s:x=(x+' ' if x else '')+'Promocional'
    m=re.search(r'([<>]\s*\d+)',s)
    if m:x=(x+' ' if x else '')+m[1].replace(' ','')
    if 'Promoc' in s and c=='sen':c='lib' if 'Libre' in s else 'sen'
    return b,c,g,x
evs={};sec=None;seen=set()
for l in T:
    if 'Clasificación General "single"' in l:sec='1x';continue
    if 'Clasificación General "bote 8+"' in l:sec='8+';continue
    if 'Clasificación por' in l:sec=None;continue
    if not sec:continue
    if sec=='1x':
        m=re.match(r'^\s*(\d+)\s+(.+?)\s{2,}([A-Z][A-Za-z-]{1,12})\s+(.+?1X)\s+(\d+:\d\d:\d\d,\d+|No largó|Abandonó|\S+)\s*(\d+)?\s*$',l)
        if not m:continue
        nro,nm,cl,ct,tm,pos=m.groups()
        if nro in seen:continue
        seen.add(nro);k=cat(ct.replace('1X',''),'1x')
        t=tt(tm) if re.match(r'\d',tm) else None
        evs.setdefault(k,[]).append({'cl':CODE.get(cl.upper(),cl.lower()),'l':'','t':t,'p':None,'rw':[order(nm.strip())]}|({} if t else {'st':tm}))
    else:
        m=re.match(r'^\s*(.+?)\s+(\d+)\s+([A-Z][A-Z-]+)\s+(\d+:\d\d,\d+|No largó)\s',l)
        if not m:continue
        ct,nro,cl,tm=m.groups()
        k=cat(ct,'8+');cls=[CODE.get(c,c.lower()) for c in cl.split('-')]
        t=tt(tm) if tm[0].isdigit() else None
        o={'cl':cls[0],'l':'','t':t,'p':None,'rw':[]}
        if len(cls)>1:o['eq']=cls
        if not t:o['st']=tm
        evs.setdefault(k,[]).append(o)
ev=[]
for i,(k,cr) in enumerate(sorted(evs.items(),key=lambda kv:(kv[0][0]=='8+',min([o['t'] for o in kv[1] if o['t']] or [9e9])))):
    a=sorted([o for o in cr if o['t']],key=lambda o:o['t']);b=[o for o in cr if not o['t']]
    for j,o in enumerate(a):o['p']=j+1
    b0,c,g,x=k
    ev.append({'n':i+1,'b':b0,'c':c,'g':g,'x':x,'fase':'','m':6000,'cr':a+b})
ph=json.load(open('/home/claude/ampollados/public/data/cabecera-de-rio-tbc-2018.json'))
R={k:v for k,v in ph.items() if k not in('ev','sd','org')}
R.update(m=6000,k='Travesía',fuente='Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del organizador (Tigre Boat Club). En los ochos el PDF no trae los nombres de los remeros.',ev=ev)
json.dump(R,open('/home/claude/rcar/out/cabecera-de-rio-tbc-2018.json','w'),ensure_ascii=False,separators=(',',':'))
for e in ev:print(e['b'],e['c'],e['g'],e['x'],len(e['cr']),e['cr'][0]['cl'],e['cr'][0]['rw'],e['cr'][0]['t'])
