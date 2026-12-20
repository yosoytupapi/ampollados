import json,glob,re,unicodedata,collections,sys
D='/home/claude/ampollados/public/data/'
def nz(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
pool=collections.Counter();pcl=collections.defaultdict(set)
for f in glob.glob(D+'*.json'):
    if f.endswith(('index.json','alias.json','meta.json','moved.json')):continue
    try:d=json.load(open(f))
    except:continue
    for e in d.get('ev',[]):
        for c in e.get('cr',[]):
            for n in c.get('rw',[])+([c['cox']] if c.get('cox') else []):
                pool[n]+=1;pcl[n].add(c.get('cl'))
CM={'csba':'csdba','lcr':'crl','cral':'cralb','cnaval':'cn'}
FB={'nicola':'Nicolás','gast':'Gastón','mauri':'Mauricio','guillerm':'Guillermo','guiller':'Guillermo','guille':'Guillermo','fernand':'Fernando','gabrie':'Gabriel','marce':'Marcelo','santia':'Santiago','marcel':'Marcela','marian':'Mariana','francisc':'Francisco','gilbert':'Gilberto','alejandr':'Alejandra','alejand':'Alejandro','serg':'Sergio','sebas':'Sebastián','joaq':'Joaquín','eduar':'Eduardo','edu':'Eduardo','celest':'Celeste','marti':'Martina','car':'Carlos','sant':'Santiago','carol':'Carolina','cesar':'Cesar','lilia':'Liliana','mart':'Martín','robi':'Roberto','jorg':'Jorge','simo':'Simón','ber':'Bernardo'}
unres=[];LOG=set()
def resolve(sur,first,cl):
    if sur=='-':return None
    sur=sur.strip();first=first.strip()
    trunc=first.endswith('*');f=first.rstrip('*').strip()
    ns=nz(sur)
    if trunc or not f:
        pref=nz(f)
        cands=[n for n in pool if nz(n).endswith(' '+ns) and nz(n)[:-len(ns)-1].startswith(pref.split()[0] if pref else '') and nz(n)[:-len(ns)-1].replace('.','').startswith(pref.replace('.',''))]
        if cands:
            cands.sort(key=lambda n:(cl not in pcl[n],-pool[n]))
            return cands[0]
        toks=f.split();last=nz(toks[-1]) if toks else ''
        if last in FB:toks[-1]=FB[last]
        elif len(toks)>1:toks=toks[:-1]
        else:unres.append((sur,first,cl));toks=[toks[0].title()] if toks else []
        f=' '.join(toks)
    f=f.replace('Ma. ','María ').title().replace('María ','María ')
    nm=(f+' '+sur).strip()
    nm=' '.join(w if w.isupper() and len(w)<=1 else w for w in nm.split())
    # prefer existing accented/known variant
    k=nz(nm);hit=[n for n in pool if nz(n)==k]
    if hit:hit.sort(key=lambda n:-pool[n]);return hit[0]
    return nm
REG={'barc':('travesia-barc-2010','Travesía BARC · Copa Miguel Estévez','2010-05-16',22500,'Tigre'),
     'tbc':('travesia-tbc-2010','Travesía Tigre Boat Club · Copa Edward','2010-06-21',23800,'Tigre'),
     'cci':('travesia-cci-2010','Travesía Zárate-Tigre · Club Canottieri Italiani','2010-10-10',0,'Zárate - Tigre')}
def secs(t):h,m,s=t.split(':');return round(int(h)*3600+int(m)*60+float(s.replace(',','.')),2)
for key,(rid,name,date,m,p) in REG.items():
    ev=collections.OrderedDict()
    for ln in open(key+'.txt'):
        ln=ln.strip()
        if not ln:continue
        P=ln.split('|');cat=P[0];t=secs(P[1])
        rw=[];rc=[]
        for x in P[2:]:
            s,f,c=x.split(',');c=CM.get(c,c)
            n=resolve(s,f,c)
            if f.endswith('*') or s=='Moldavsky':LOG.add((s,f,c,n))
            if n:rw.append(n);rc.append(c)
        if len(rw)<2:continue
        cl=collections.Counter(rc).most_common(1)[0][0] if len(set(rc))>1 else rc[0]
        if collections.Counter(rc).most_common(1)[0][1]==1:cl=rc[0]
        cr={'cl':cl,'l':'','t':t,'p':0,'rw':rw,'cox':''}
        if len(set(rc))>1:cr['rc']=rc
        ev.setdefault((cat[0],cat[1:]),[]).append(cr)
    evs=[];order=sorted(ev,key=lambda k:(k[0]!='F',int(k[1])))
    for i,k in enumerate(order):
        crs=sorted(ev[k],key=lambda c:c['t'])
        for j,c in enumerate(crs):c['p']=j+1
        evs.append({'n':i+1,'b':'f','c':k[1],'g':k[0],'x':'','fase':'','m':m,'cr':crs})
    out={'id':rid,'n':name,'d':date,'p':p,'m':m,'k':'Travesía','fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), resultados publicados por el organizador (planilla escaneada)','ev':evs}
    json.dump(out,open('/home/claude/rcar/out/'+rid+'.json','w'),ensure_ascii=False)
    print(rid,len(evs),sum(len(e['cr']) for e in evs))
print('UNRES',unres)
for x in sorted(LOG):print(x)
