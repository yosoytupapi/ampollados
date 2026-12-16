import json,re,subprocess,sys,collections
sys.path.insert(0,'/home/claude/trav/py')
from oldtrav import GN,norm
src='/home/claude/trav/src/2021-mujer.pdf'
T=subprocess.run(['pdftotext','-layout','-f','1','-l','1',src,'-'],capture_output=True,text=True).stdout
CODES={'BARC':'barc','RCA':'rca','CSBA':'csdba','TBC':'tbc','CRLM':'crlm','ACR':'acr','NRC':'nrc','CRHA':'crha','CRSF':'crsf','CRC':'crc','CSF':'csf','CRM':'crmer','L´Aviron':'crl','CRE':'cre','CRT':'crt','CRA':'cra'}
FULL={'Buenos Aires Rowing Club':'barc','Rowing Club Argentino':'rca','Club Suizo':'csdba','Tigre Boat Club':'tbc','Club de Regatas La Marina':'crlm','Asociación Cordobesa de Remo':'acr','Nahuel Rowing Club':'nrc','Club de Regatas Hispano Argentino':'crha','Club Remeros Alberdi':'cralb','Club de remeros Santa Fe':'crsf','Club de Regatas América':'cra','Club de Regatas Corrientes':'crc','Club de Remeros Mercedes':'crmer',"Club de regatas L'avirón":'crl'}
cre='|'.join(re.escape(k) for k in sorted(CODES,key=len,reverse=True))
lines=T.split('\n');h=[l for l in lines if l.startswith('N° Cat')][0]
n1=h.find('Nombre');n2=h.find('Nombre',n1+5);n3=h.find('Nombre',n2+5)
def order(n):
    t=n.split()
    if len(t)<2:return n
    g=lambda w:GN.get(norm(w).rstrip('.'),0)
    if g(t[0])>=2:return n
    k=len(t)
    while k>1 and g(t[k-1])>=2:k-=1
    return ' '.join(t[k:]+t[:k]) if k<len(t) else n
def tsec(s):
    p=[float(x) for x in s.split(':')];return p[0]*3600+p[1]*60+p[2]
out={}
i=0
while i<len(lines):
    l=lines[i];m=re.match(r'\s*(\d+)\s+F(\d\d)\s+',l)
    if not m:i+=1;continue
    cat=m.group(2);rest=l[m.end():]
    if not re.search(r'\d+\.\d\d\s',l):rest=rest.strip()+' '+lines[i+1].strip();i+=1
    i+=1
    bc=[f for f in sorted(FULL,key=len,reverse=True) if rest.startswith(f)][0];rest=rest[len(bc):].strip()
    mt=re.search(r'(\d+\.\d\d)\s+(\S+)?\s+(\d+:\d\d:\d\d)\s*(.*)$',rest);obs=mt.group(4);corr=mt.group(3);rest=rest[:mt.start()]
    parts=re.split(r'\s*('+cre+r')(?=\s|$)',rest.strip())
    rw=[];rc=[]
    for j in range(0,len(parts)-1,2):
        nm=re.sub(r'\s+',' ',parts[j]).strip().strip(',').replace(',','')
        cd=parts[j+1]
        if not nm:continue
        rw.append(order(nm));rc.append('cralb' if cd=='CRA' and FULL[bc]=='cralb' else CODES[cd])
    cl=FULL[bc]
    x={'cl':cl,'l':'','t':None if 'Sin medici' in obs else tsec(corr),'p':None,'rw':rw}
    if any(c!=cl for c in rc):x['rc']=rc
    out.setdefault(cat,[]).append(x)
FIX={'Martinez Marina Gabriela':'Marina Gabriela Martinez','Guerra Dinorah':'Dinorah Guerra','Díaz Patricia':'Patricia Díaz','De Zuppinger Jutta Boge':'Jutta Boge de Zuppinger','Adrian Rosas Rosalbina Del':'Rosalbina del Adrián Rosas'}
for cr in out.values():
    for x in cr:
        x['rw']=[FIX.get(n,n) for n in x['rw']]
        if x['rw']==['Beraldo Pissinis','Alicia Sarmiento']:x['rw']=['A. Christoddoulou']+x['rw']
ev=[]
for k,cat in enumerate(sorted(out)):
    cr=out[cat];a=sorted([x for x in cr if x['t']],key=lambda x:x['t']);b=[x for x in cr if not x['t']]
    for j,x in enumerate(a):x['p']=j+1
    for x in b:x['st']='Sin medición'
    ev.append({'n':k+1,'b':'f','c':cat,'g':'F','x':'','fase':'','m':14000,'cr':a+b})
ph=json.load(open('/home/claude/ampollados/public/data/regata-dia-de-la-mujer-rca-2021.json'))
R={k:v for k,v in ph.items() if k not in('ev','sd','org')}
R.update(n='Regata Homenaje Día Internacional de la Mujer',m=14000,fuente='Calendario de Remo de Primera (resultadosregatas.blogspot.com), resultados publicados por el organizador (Rowing Club Argentino). Recorrido de 14 km medido con GPS; se usa el tiempo corregido por distancia.',ev=ev)
json.dump(R,open('/home/claude/rcar/out/regata-dia-de-la-mujer-rca-2021.json','w'),ensure_ascii=False,separators=(',',':'))
for e in ev:
  for x in e['cr']:print(e['c'],x['p'],x['cl'],x.get('rc') or '',x['rw'],x['t'])
