import re,subprocess,json,sys
sys.path.insert(0,'/home/claude/trav/py')
from oldtrav import CODE,fixname
f='/home/claude/r17/src/TBC-CABECERA-2015.pdf'
txt=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
CLS=['CRT/CSF','Parana RC','ESC TUPÁ','C. Regatas Rosario','Esc. Tupa','ATLANTIS','BIGORNIA','C. Mendoza','CRLP','CNZ','CSF','CRT','CRLM','TBC','CCI','PNA','BARC','CRR','CNMP','CBC','NRC','CNH','CRA','RCA','CRHA','CRE','CSBA','LCR','CRSN','CMR','CNET','CRAB','CRL','EMRT','CRSF','CRAlb']
CM={'Parana RC':'prc','ESC TUPÁ':'actrt','C. Regatas Rosario':'crr','ATLANTIS':'caaa','BIGORNIA':'bigornia','Esc. Tupa':'actrt','PNA':'pna','CSBA':'csdba','LCR':'crl','CRAlb':'cralb','C. Mendoza':'cmr'}
cre='|'.join(re.escape(c) for c in sorted(CLS,key=len,reverse=True))
R=re.compile(r'^\s*(\d+)\s+(.+?)\s+('+cre+r')\s+(.+?)\s*$')
rows=[];bad=[]
for l in txt.split('\n'):
    if not re.match(r'^\s*\d+\s+\S',l):continue
    m=R.match(l)
    if not m:bad.append(l);continue
    nro,ct,cl,rest=m.groups()
    if 'no participa' in rest.lower():continue
    pos=None;tf=None
    mt=re.search(r'\s(\d\d:\d\d:\d\d)\s',' '+rest+' ')
    names=rest[:mt.start()] if mt else rest
    tail=rest[mt.start():] if mt else ''
    m2=re.search(r'(\d+:\d\d,\d+)(?:\s+(\d+)\s+\d+)?\s*$',tail)
    if m2:tf=m2[1];pos=m2[2]
    m3=re.search(r'\s(\d+)\s+\d+\s*$',names)
    if m3 and not mt:pos=m3[1];names=names[:m3.start()]
    names=re.sub(r'\.?\s*Sup:.*$','',names);names=re.sub(r'\(\d+\)','',names).strip()
    rows.append((nro,ct,cl,names,tf,pos))
def cat(s):
    s0=s;s=s.replace(' ','')
    b=re.match(r'(1x|2x|2-|2\+|4x|4-|4\+|8\+)',s,re.I)[1].lower();r=s[len(b):]
    g='F' if re.search(r'D(?!e)|Dama|Muj|F(?!i)',r) and not r.startswith('H') else 'M'
    if re.search(r'mixt',s0,re.I):g='X'
    rl=r.lower()
    c='sen'
    for k,v in [('junior','jun'),('sub23','b'),('u23','b'),('sb','b'),('cadete','s16'),('menor','men'),('master','mas'),('sa','sen')]:
        if k in rl:c=v;break
    x='Peso ligero' if 'pl' in rl else ''
    return b,c,g,x,s0.strip()
def tt(s):
    m,r=s.split(':');return round(int(m)*60+float(r.replace(',','.')),2)
evs={}
for nro,ct,cl,names,tf,pos in rows:
    b,c,g,x,lab=cat(ct)
    cls=cl.split('/');ids=[CM.get(k) or CODE.get(k.upper()) or k.lower() for k in cls]
    nm=[n.strip() for n in names.split('/')]
    seats={'1x':1,'2x':2,'2-':2,'2+':2,'4x':4,'4-':4,'4+':4,'8+':8}[b]
    if len(nm)==1 and seats==1:rw=[nm[0]]
    else:rw=nm
    rw=[(lambda a,b:(b.strip()+' '+a.strip()).strip())(*n.split(',',1)) if ',' in n else n for n in rw]
    o={'cl':ids[0],'l':'','t':tt(tf) if tf else None,'p':int(pos) if pos and not tf else None,'rw':rw}
    if len(ids)>1 and len(ids)==len(rw):o['rc']=ids
    evs.setdefault((b,c,g,x),[]).append(o)
ev=[]
for k,((b,c,g,x),cr) in enumerate(sorted(evs.items(),key=lambda kv:min([o['t'] for o in kv[1] if o['t']] or [9e9]))):
    if any(o['t'] for o in cr):
        a=sorted([o for o in cr if o['t']],key=lambda o:o['t']);bb=[o for o in cr if not o['t']]
        for i,o in enumerate(a):o['p']=i+1
        for o in bb:o['st']='Sin tiempo'
        cr[:]=a+bb
    else:cr.sort(key=lambda o:o['p'] or 99)
    ev.append({'n':k+1,'b':b,'c':c,'g':g,'x':x,'fase':'','m':6000,'cr':cr})
ph=json.load(open('/home/claude/ampollados/public/data/cabecera-de-rio-tbc-2015.json'))
Rg={k:v for k,v in ph.items() if k not in('ev','sd','org')}
Rg.update(m=6000,fuente='Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del organizador (Tigre Boat Club). Tiempo final con la corrección por vuelta.',ev=ev)
json.dump(Rg,open('/home/claude/rcar/out/cabecera-de-rio-tbc-2015.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(rows),'bad',len(bad));[print(' B',b[:120]) for b in bad[:12]]
for e in ev:print(e['b'],e['c'],e['g'],e['x'],len(e['cr']),e['cr'][0]['cl'],e['cr'][0]['rw'],e['cr'][0]['t'])
