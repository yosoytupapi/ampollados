import json,re,pandas as pd
x=pd.read_excel('/home/claude/trav/src/2017-dv8.xls',header=None)
CL={'T.B.C.':'tbc','TBC':'tbc','LA MARINA':'crlm','Teutonia':'crt','CRA':'cra','America':'cra','CRC del U':'crcu','P.R.C.':'prc','A.C.R.':'acr','Canotieri':'cci','Mercedes':'crmer','Alberdi':'cralb'}
CAT={'DAMAS':('F','',''),'MIXTO fenenino MAYOR':('X','','Femenino mayor'),'MIXTO fenenino MENOR':('X','','Femenino menor'),'MIXTO masculino':('X','','Masculino'),'MASCULINO + 60':('M','60',''),'MASCULINO + 45':('M','45',''),'MASCULINO - 23':('M','','Menores de 23'),'SEÑORS':('M','','Senior'),'MASCULINO MAYORES 43':('M','43','')}
def tsec(s):
    m=re.match(r'(\d)\.(\d+)´(\d+)',s.strip());return int(m[1])*3600+int(m[2])*60+int(m[3])
def nice(n):return ' '.join(w[:1].upper()+w[1:] for w in n.split())
FIX={'Chisthian Leveroni':'Christian Leveroni','Evangenlina Pucheta':'Evangelina Pucheta','Tom Dieuasaert':'Tom Dieussaert'}
evs={};cur=None;crew=[]
rows=[[str(a).strip() for a in r.tolist()] for _,r in x.iterrows()]
for r in rows:
    v=[a for a in r if a!='nan']
    if not v:continue
    if len(v)==1 and v[0] in CAT:cur=v[0];continue
    if v[0]=='N°' or v[0].startswith('POR ORDEN') or v[0]=='DAMAS':
        if v[0]=='DAMAS':cur='DAMAS'
        continue
    name=r[1];club=r[4]
    crew.append((nice(FIX.get(name,name)),CL[club]))
    if r[5]!='nan':t=tsec(r[5]);p=int(re.sub(r'\D','',r[6]));evs.setdefault(cur,[]).append({'t':t,'p':p,'c':crew})
    if len(crew)==3 and r[5]=='nan' and crew and 'pend' in locals():pass
    if len(crew)==3:
        if not evs.get(cur) or evs[cur][-1]['c'] is not crew:
            pass
        crew=[]
# timed row is the middle; crew list collected 3 rows; attach completed crew
ev=[]
for k,(cat,l) in enumerate(evs.items()):
    g,c,xx=CAT[cat];cr=[]
    for b in sorted(l,key=lambda b:b['t']):
        cls=[c2 for _,c2 in b['c']];cl=max(set(cls),key=cls.count)
        o={'cl':cl,'l':'','t':float(b['t']),'p':b['p'],'rw':[n for n,_ in b['c']]}
        if any(c2!=cl for c2 in cls):o['rc']=cls
        cr.append(o)
    ev.append({'n':k+1,'b':'f','c':c,'g':g,'x':xx,'fase':'','m':0,'cr':cr})
ph=json.load(open('/home/claude/ampollados/public/data/doble-vuelta-del-ocho-2017.json'))
R={k:v for k,v in ph.items() if k not in('ev','sd','org')}
R.update(fuente='Calendario de Remo de Primera (resultadosregatas.blogspot.com), planilla publicada por el organizador (Paraná Rowing Club).',ev=ev)
json.dump(R,open('/home/claude/rcar/out/doble-vuelta-del-ocho-2017.json','w'),ensure_ascii=False,separators=(',',':'))
for e in ev:print(e['g'],e['c'],e['x'],[(x['p'],x['cl'],x['rw'],x['t']) for x in e['cr']])
