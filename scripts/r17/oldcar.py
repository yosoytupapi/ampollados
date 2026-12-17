# Parser de los PDF "grilla" del CAR 2010-2012 (columnas Hora/Prueba/Bote/Categoría/Cancha/Club/Remero/Remero/Tiempo/Posición)
import pdfplumber,re,sys,json,collections
sys.path.insert(0,'/home/claude/trav/py')
from oldtrav import CODE,GN,norm
CODE.update({'CRCONC':'crcon','YCPM':'ycpm','CNMDP':'cnmp','LASCAÑAS':'lascanas','FEPARE':'fepare','COLONIA':'colonia','SAJONIA':'cdps','CB':'cbc','CNET':'cnet','RVT':'rvt','PNA':'pna','CSBA':'csdba','BC':'bigornia','PTO':'cdps','CRLP':'crlp','CRC':'crc','CMR':'cmr','RRC':'rrc','PRC':'prc','NRC':'nrc','CNZ':'cnz','TBC':'tbc','BARC':'barc','RCA':'rca','CRLM':'crlm','CSF':'csf','CNH':'cnh','CRA':'cra','CBC':'cbc','CRR':'crr','CRT':'crt','CCI':'cci','CRHA':'crha','CRE':'cre','LCR':'crl','CRSF':'crsf','CRSN':'crsn','CNVC':'cnvc','CNMP':'cnmp','CRAB':'crab','ACR':'acr','CAAA':'caaa','ATLANTIS':'caaa','EMRT':'emrt','CRCON':'crcon','CRAL':'cralb','CRALB':'cralb','CRB':'crb','MRC':'mrc','CRU':'cru','CPP':'cpp','UNLP':'unlp','CRM':'crmer','CRL':'crl','ACR.':'acr','CRS':'crsn','CRAS':'cras','CUPE':'cupe'})
import prog
KWX=[('mendoza','cmr'),('bigornia','bigornia'),('vila const','cnvc'),('villa const','cnvc'),('carmelo','carmelo'),('montevideo','mrc'),('tupa','tupa'),('las canas','lascanas'),('buenos aires','barc'),('corrientes','crc'),('mercedes','crmer'),('colonia','colonia'),('naval','escnaval'),('suizo','csdba'),('alberdi','cralb'),('america','cra'),('rowing club argentino','rca'),('el timon','cnet'),('tigre boat','tbc'),('campana','cbc'),('teutonia','crt'),('la plata','crlp'),('san fernando','csf'),('italiani','cci'),('hacoaj','cnh'),('marina','crlm')]
def FZ(t):
    n=prog.slug(t).replace('-',' ')
    for k,v in KWX+prog.KW:
        if k in n:return v
    return None
HK={'HORA','PRUEBA','BOTE','CATEGORIA','CATEGORÍA','CANCHA','CLUB','REMERO','TIEMPO','POSICIÓN','POSICION'}
def title(n):
    n=re.sub(r'\s+',' ',n).strip(' -')
    if n.isupper() or n.islower():n=' '.join(w.capitalize() if len(w)>2 or i==0 else w.lower() for i,w in enumerate(n.lower().split()))
    return n
def tsec(s):
    m=re.match(r'^(?:(\d+):)?(\d{1,2})[:,.](\d{2})(?:[,.](\d+))?$',s)
    if not m:return None
    if m[1]:return int(m[1])*60+int(m[2])+int(m[3])/100 if not m[4] else None
    return int(m[2])*60+int(m[3])+(int(m[4])/10**len(m[4]) if m[4] else 0)
def cat(txt,boat):
    t=txt.upper();x=[]
    g='X' if 'MIXT' in t else 'F' if re.search(r'FEM|DAMA|MUJER|\bW\b',t) else 'M'
    c='sen'
    for k,v in [('SENIOR B','b'),('SUB 23','b'),('SUB23','b'),('U23','b'),('SUB-23','b'),('MENOR','men'),('JUNIOR','jun'),('CADETE','s16'),('SUB 16','s16'),('NOVICIO','nov'),('MASTER','mas'),('ESCUELA','esc'),('SENIOR','sen'),('INTERMEDI','sen'),('PROMOC','sen'),('ADAPT','pr')]:
        if k in t:c=v;break
    if re.search(r'LIGERO|LIVIANO|\bPL\b|P\.L',t):x.append('Peso ligero')
    if 'INTERMEDI' in t:x.append('Intermedia')
    if c=='mas':
        m=re.search(r'MASTER\b.*?"?\s*([A-J](?:\s*[-+]\s*[A-J])*)\s*"?(?:\s|$)',t)
        if m:x.append('Cat. '+m[1].replace(' ',''))
    if c=='esc':c='sen';x.append('Escuela de remo')
    f=''
    m=re.search(r'FINAL\s*"?([A-D])"?',t)
    if m:f='Final '+m[1]
    elif re.search(r'\bFINAL\b',t):f='Final A'
    m=re.search(r'(SERIE|ELIMINATORIA|REPECHAJE|REPESCA|SEMI ?FINAL)\s*(\d*)',t)
    if m:f={'SERIE':'Serie','ELIMINATORIA':'Serie','REPECHAJE':'Repechaje','REPESCA':'Repechaje'}.get(m[1],'Semifinal')+(' '+m[2] if m[2] else '')
    return c,g,' '.join(x),f
DBG=[];RAW=[]
def parse(f):
    out=[];bad=0
    with pdfplumber.open(f) as P:
        for pg in P.pages:
            pg=pg.dedupe_chars(tolerance=1.5)
            W=pg.extract_words(keep_blank_chars=False,x_tolerance=1.5)
            heads=sorted({round(w['top']) for w in W if w['text'].upper()=='CANCHA'})
            for hi,ht in enumerate(heads):
                end=heads[hi+1]-30 if hi+1<len(heads) else pg.height
                hw=[w for w in W if abs(w['top']-ht)<3 and w['text'].upper() in HK]
                col={}
                for w in sorted(hw,key=lambda w:w['x0']):
                    k=w['text'].upper().replace('Í','I').replace('Ó','O')
                    if k=='REMERO' and 'REMERO' in col:k='REMERO2'
                    col.setdefault(k,w['x0'])
                if not {'CANCHA','CLUB','REMERO','TIEMPO'}<=set(col):continue
                B=[w for w in W if ht+4<w['top']<end]
                xc=col['CANCHA'];xcl=col['CLUB'];xr=col['REMERO'];xt=col['TIEMPO'];xp=col.get('POSICION',xt+40)
                lanes=sorted([w for w in B if xc-8<=w['x0']<xcl-12 and re.fullmatch(r'\d',w['text'])],key=lambda w:w['top'])
                left=' '.join(w['text'] for w in sorted([w for w in B if w['x0']<xc-6],key=lambda w:(round(w['top']/4),w['x0'])))
                right=' '.join(w['text'] for w in B if w['x0']>=xp-5 and not re.fullmatch(r'\d+|DNS|DNF|DSQ|NP|N/P|-',w['text']))
                left=left.replace('‐','-').replace('–','-')
                toks=left.split()
                bt=[t for t in toks if re.fullmatch(r'(1X|2X|2-|2\+|4X|4-|4\+|8\+)',t,re.I)]
                nt=[t for t in toks if re.fullmatch(r'\d{1,3}',t)]
                if not bt or not nt:
                    bad+=1;DBG.append(left[:150]);continue
                num,boat=int(nt[0]),bt[0].lower()
                ctext=re.sub(r'\d{1,2}:\d{2}|--:--|\b\d+[/\d]*\b|1X|2X|2-|2\+|4X|4-|4\+|8\+|ARBITRO:?.*$','',left,flags=re.I)
                c,g,x,fase=cat(ctext+' '+right,boat)
                ys=[l['top'] for l in lanes]
                cr=[]
                for i,l in enumerate(lanes):
                    y0=(ys[i-1]+l['top'])/2 if i else l['top']-14
                    y1=(ys[i+1]+l['top'])/2 if i+1<len(ys) else l['top']+16
                    row=[w for w in B if y0<=w['top']+w['bottom']-w['top']<y1+1 and xcl-6<=w['x0']]
                    xmid=(xcl+xr)/2+8
                    row=[w for w in B if y0<=(w['top']+w['bottom'])/2<y1 and w['x0']>=l['x1']+4]
                    clw=[w['text'] for w in sorted([w for w in row if w['x0']<xmid],key=lambda w:(round(w['top']/3),w['x0']))]
                    if not clw:continue
                    names1=' '.join(w['text'] for w in sorted([w for w in row if xr-8<=w['x0']<col.get('REMERO2',xt)-6],key=lambda w:(round(w['top']),w['x0'])))
                    names2=' '.join(w['text'] for w in sorted([w for w in row if col.get('REMERO2',xt)-6<=w['x0']<xt-4],key=lambda w:(round(w['top']),w['x0'])))
                    tt=[w['text'] for w in row if xt-6<=w['x0']<xp-4]
                    pp=[w['text'] for w in row if w['x0']>=xp-5]
                    clt=' '.join(clw).upper().replace('.','');RAW.append(clt)
                    cl=CODE.get(clt) or next((CODE[z] for z in re.sub(r'[^A-ZÑ ]',' ',clt).split() if z in CODE),None) or FZ(clt) or clt.lower().replace(' ','')
                    seats={'1x':1,'2x':2,'2-':2,'2+':2,'4x':4,'4-':4,'4+':4,'8+':8}.get(boat,1)
                    nw=sorted([w for w in row if xmid<=w['x0']<xt-4],key=lambda w:(round(w['top']/3),w['x0']))
                    s0=' '.join(w['text'] for w in nw).replace('‐','-')
                    xr2=col.get('REMERO2',xt)-6
                    if '-' in s0 and any(w['x0']>=xr2 for w in nw):
                        c1=' '.join(w['text'] for w in nw if w['x0']<xr2);c2=' '.join(w['text'] for w in nw if w['x0']>=xr2)
                        s0=(c1+' - '+c2).replace('‐','-')
                    s0=re.sub(r'\(\s*\d+\s*\)|\b\d+\.|\b\d+\b','',s0)
                    parts=[p.strip(' -.,') for p in re.split(r'\s*-\s*',s0) if p.strip(' -.,')]
                    cox=None
                    for p in list(parts):
                        if re.search(r'\bTim\b\.?',p,re.I):
                            q=re.split(r'\s*\bTim\b\.?\s*',p,flags=re.I)
                            parts.remove(p)
                            # el timonel es el nombre pegado a "Tim."
                            if q[0].strip():cox=q[0].strip()
                            if len(q)>1 and q[1].strip():parts.append(q[1].strip())
                    while len(parts)<seats:
                        k=max(range(len(parts)),key=lambda i:len(parts[i].split())) if parts else None
                        if k is None:break
                        tk=parts[k].split()
                        if len(tk)<3:break
                        cut=None
                        for z in range(len(tk)-1,0,-1):
                            if GN.get(norm(tk[z]),0)>=3 and GN.get(norm(tk[z-1]),0)<3 and z>=1 and len(tk)-z>=1:
                                cut=z;break
                        if cut is None:cut=len(tk)//2
                        parts[k:k+1]=[' '.join(tk[:cut]),' '.join(tk[cut:])]
                    fx=[]
                    for p in parts:
                        if fx and (re.search(r'\b(De|Del|La|Da|Di|Van|Von)$',fx[-1],re.I) or (len(fx[-1].split())==1 and GN.get(norm(fx[-1]),0)>=3)):
                            fx[-1]=fx[-1]+' '+p
                        else:fx.append(p)
                    names=[title(p) for p in fx if not re.fullmatch(r'[\d:,.\s]+',p)]
                    t=None
                    for z in tt:
                        t=tsec(z)
                        if t:break
                    p=None;st=''
                    for z in pp:
                        if re.fullmatch(r'\d+',z):p=int(z);break
                        if z.upper() in('DNS','DNF','DSQ','NP','N/P'):st={'DNS':'N/L','NP':'N/L','N/P':'N/L','DNF':'Abandonó','DSQ':'Descalificado'}[z.upper()]
                    o={'cl':cl,'l':l['text'],'t':t,'p':p,'rw':names}
                    if cox:o['cox']=title(cox)
                    if st:o['st']=st
                    cr.append(o)
                if cr:out.append({'n':num,'b':boat,'c':c,'g':g,'x':x,'fase':fase,'m':2000,'cr':cr})
    return out,bad
if __name__=='__main__':
    ev,bad=parse(sys.argv[1]);print(len(ev),'bad',bad)
    for e in ev[:int(sys.argv[2]) if len(sys.argv)>2 else 12]:print(e['n'],e['b'],e['c'],e['g'],e['x'],e['fase'],[(x['cl'],x['p'],x['t'],x['rw'],x.get('st')) for x in e['cr']][:4])
