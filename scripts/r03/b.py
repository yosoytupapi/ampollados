import re,json,glob,unicodedata,collections
D='/home/claude/ampollados/public/data/'
def nz(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
pool=collections.Counter()
for f in glob.glob(D+'*.json'):
    try:d=json.load(open(f))
    except:continue
    if not isinstance(d,dict):continue
    for e in d.get('ev',[]):
        for c in e['cr']:
            for n in c.get('rw',[]):pool[n]+=1
pn={}
for n,k in pool.items():
    if nz(n) not in pn or pool[pn[nz(n)]]<k:pn[nz(n)]=n
FIX={'BUSTAMANETE ROXANA':'Roxana Bustamante','LUSARRETA A. DE':None,'DEARAUJO LIMA CLARICE':'Clarice De Araujo Lima','MORENO M. CARMEN':'María del Carmen Moreno','RODRIGUEZ FONTENLA':None,'PERSICO J.C.':'Juan Carlos Persico'}
def name(s):
    s=s.strip()
    if s in FIX:return FIX[s]
    t=s.split()
    for k in range(1,len(t)):
        cand=' '.join(t[k:]+t[:k])
        if nz(cand) in pn:return pn[nz(cand)]
    if len(t)<2 or '.' in s:return None
    return ' '.join(w.capitalize() for w in t[1:]+t[:1])
CM={'csba':'csdba','lcr':'crl','cnaval':'cn'}
rows=[]
for ln in open('t.txt'):
    m=re.match(r'^\s*([A-Z]{1,2})\s{2,}(.+?)\s{2,}([A-Z]{2,6})\s{2,}(.+?)\s{2,}([A-Z]{2,6})\s+(\d+)\s+([A-Z]{2,6})\s+(\d\d:\d\d:\d\d,\d\d)',ln)
    if not m:continue
    cat,n1,c1,n2,c2,_,cl,t=m.groups()
    h,mi,s=t.split(':');secs=round(int(h)*3600+int(mi)*60+float(s.replace(',','.')),2)
    rw=[];rc=[]
    for n,c in((n1,c1),(n2,c2)):
        x=name(n)
        if x:rw.append(x);rc.append(CM.get(c.lower(),c.lower()))
    if not rw:continue
    cl=rc[0] if cl=='MIXTO' else cl
    cr={'cl':CM.get(cl.lower(),cl.lower()),'l':'','t':secs,'p':0,'rw':rw,'cox':''}
    if len(set(rc))>1:cr['rc']=rc
    rows.append((cat,cr))
print(len(rows))
ev=collections.OrderedDict()
for cat,cr in rows:ev.setdefault(cat,[]).append(cr)
E=[]
for i,cat in enumerate(sorted(ev,key=lambda c:(len(c),c))):
    crs=sorted(ev[cat],key=lambda c:c['t'])
    for j,c in enumerate(crs):c['p']=j+1
    E.append({'n':i+1,'b':'f','c':'lib','g':'X','x':'Cat. '+cat,'fase':'','m':0,'cr':crs})
out={'id':'travesia-rca-2003','n':'Travesía RCA · Copa Mono Villa','d':'2003-11-23','p':'Tigre','m':0,'k':'Travesía','fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), resultados publicados por el organizador','ev':E}
json.dump(out,open('/home/claude/rcar/out/travesia-rca-2003.json','w'),ensure_ascii=False)
cls={c['cl'] for e in E for c in e['cr']}
idx=json.load(open(D+'index.json'))['clubes'];print('unk',[c for c in cls if c not in idx])
print(len(E),sum(len(e['cr']) for e in E))
for e in E[:3]:print(e['x'],[(c['p'],c['cl'],c['rw']) for c in e['cr'][:3]])
