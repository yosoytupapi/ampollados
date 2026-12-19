import pdfplumber,re,json,glob,collections,unicodedata
def nz(s):return re.sub(r'[^a-z ]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip()
FN=collections.Counter();LN=collections.Counter();ALL=set()
for f in glob.glob('/home/claude/ampollados/public/data/*.json'):
    if f.endswith(('index.json','alias.json')):continue
    for e in json.load(open(f)).get('ev',[]):
        for x in e['cr']:
            for r in x['rw']:
                t=nz(r).split()
                if len(t)>=2:FN[t[0]]+=1;LN[t[-1]]+=1;ALL.add(' '.join(t))
def fix(n,cl=''):
    if cl=='cru':return re.sub(r'\s+',' ',n).strip(' .,')
    n=re.sub(r'\s+',' ',n.replace('¨','')).strip(' .,')
    if ',' in n:a,b=n.split(',',1);return (b.strip()+' '+a.strip()).strip()
    t=n.split()
    if len(t)<2:return n
    rot=' '.join(t[-1:]+t[:-1]);
    if nz(rot) in ALL:return rot
    if nz(n) in ALL:return n
    return rot
CLUB={'deportivo club america':'cdaf','federaciom':'cdaf','federacion':'cdaf','pescadores paysandu':'cpp','cr salto':'salto','crsalto':'salto','paysandu salto':'uru','parana rowing':'prc','parana rowing club':'prc','tupa':'tupa','cruruguay':'cru','cr uruguay':'cru','prefectura naval':'pna','cr gualeguaychu':'crg','c san nicolas':'crsn','crsanta fe':'crsf','cr santa fe':'crsf','teutonia':'crt','crconcordia':'crcon','c r concordia':'crcon','cr concordia':'crcon','rosario rowing':'rrc','rosario rowing club':'rrc'}
def club(s):
    k=nz(s.replace('.',' ').replace(':',' '));k=re.sub(r'\s+',' ',k)
    for a,b in CLUB.items():
        if k==a or k.replace(' ','')==a.replace(' ',''):return b
    return '?'+s
CAT={'sub 12':'s12','sub 14':'s14','sub.14':'s14','sub 16':'s16','cadete':'s14','libre':'lib','master':'mas','menor':'men','junior':'jun','senior':'sen','sub 23':'b'}
EV=[]
pdf=pdfplumber.open('/home/claude/r17/src/ACRER-20AGO2017.pdf')
for pg in pdf.pages:
    W=pg.extract_words(keep_blank_chars=False,x_tolerance=1.5)
    L=[];
    for w in sorted(W,key=lambda w:w['top']):
        if L and abs(L[-1][0]['top']-w['top'])<=2.5:L[-1].append(w)
        else:L.append([w])
    L=[sorted(v,key=lambda w:w['x0']) for v in L]
    cur=None;cols=None;buf=[]
    for ws in L:
        txt=' '.join(w['text'] for w in ws)
        if txt.startswith('Prueba') and not re.search(r'metros',txt):
            pend=txt;continue
        if 'pend' in dir() and pend and re.search(r'metros',txt) and not txt.startswith('Prueba'):
            txt=pend+' '+txt;pend=None
        if txt.startswith('Prueba'):
            pend=None
            m=re.match(r'Prueba\s+(\d+)(?:\.?\s*Serie\s*(\d))?\s+(\S+)\s+(\S+)\s+(\S+)\s+(.+?)\s+(\d+)\s+metros',txt,re.I)
            if not m:print('BAD',txt);cur=None;continue
            cur={'n':int(m.group(1)),'serie':m.group(2),'b':m.group(3).lower().replace('X','x'),'tipo':m.group(4),'g':m.group(5),'cat':m.group(6),'m':int(m.group(7)),'cr':[]};EV.append(cur);cols=None;buf=[];continue
        if cur is None:continue
        if txt.startswith('Cancha'):
            cols=[w['x0'] for w in ws if w['text']=='Cancha'];buf=[];continue
        if cols is None:continue
        if txt.startswith('Puesto'):
            # assign
            def ci(w):
                xc=(w['x0']+w['x1'])/2
                return max([i for i,c in enumerate(cols) if c-25<=xc] or [0])
            rows=[]
            for lw in buf:
                cells=collections.defaultdict(list)
                for w in lw:cells[ci(w)].append(w['text'])
                rows.append({k:' '.join(v) for k,v in cells.items()})
            pc=collections.defaultdict(list)
            for w in ws:pc[ci(w)].append(w['text'])
            for i in range(len(cols)):
                vals=[r.get(i,'') for r in rows if r.get(i,'').strip() and not re.fullmatch(r'[\d"\' ]+',r.get(i,''))]
                if not vals:continue
                pt=' '.join(pc.get(i,[]))
                mp=re.search(r'(\d)\s*[º°ª]',pt);st='NP' if 'NP' in pt else None
                cur['cr'].append({'club':vals[0],'names':vals[1:],'p':int(mp.group(1)) if mp else None,'st':st,'art3':'Art' in pt})
            cols=None;buf=[];continue
        buf.append(ws)
out=[]
for e in EV:
    g={'Femenino':'F','Damas':'F','Masculino':'M','MIXTO':'X'}.get(e['g'],e['g'])
    c=CAT.get(e['cat'].lower().strip(),'?'+e['cat'])
    x={'Paseo':'Paseo','Clinker':'Clinker'}.get(e['tipo'],'')
    if c=='mas' and e['n']==8:x='Serie '+str(sum(1 for o in out if o['n']==8)+1)
    elif e['serie']:x=(x+' ' if x else '')+'Serie '+e['serie']
    cr=[]
    for r in e['cr']:
        if r['st']=='NP' or not r['names']:continue
        nm=[];cox=None
        for n in r['names']:
            n=re.sub(r'\(\d+\)','',n)
            if '(Tim)' in n or n.lower().startswith('tim'):cox=fix(re.sub(r'\(?[Tt]im\)?\.?','',n),club(r['club']));continue
            nm.append(fix(n,club(r['club'])))
        cr.append({'cl':club(r['club']),'p':r['p'],'rw':nm,**({'cox':cox} if cox else {})})
    if cr:out.append({'n':e['n'],'b':e['b'].replace('X','x'),'c':c,'g':g,'x':x,'fase':'','m':e['m'],'cr':sorted(cr,key=lambda z:(z['p'] is None,z['p'] or 0))})
print('RAW',sorted(set(e['n'] for e in EV)))
json.dump(out,open('ev.json','w'),ensure_ascii=False,indent=0)
for e in out:
    print('#',e['n'],e['b'],e['c'],e['g'],e['x'],e['m'])
    for r in e['cr']:print('   ',r['p'],r['cl'],'|',' ; '.join(r['rw']))
