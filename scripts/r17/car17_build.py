import json,re,unicodedata,sys
IX=json.load(open('/home/claude/ampollados/public/data/index.json'))
def nz(s):return re.sub(r'[^a-z ]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip()
BYN={nz(v['n']):k for k,v in IX['clubes'].items()}
MAN={}
try:MAN=json.load(open('clubmap.json'))
except:pass
CAT={'MEN':('men',''),'CAD':('s14',''),'J':('jun',''),'B':('b',''),'BL':('b','Peso ligero'),'L':('sen','Peso ligero'),'INT':('sen','Intermedia'),'INI':('sen','Inicial'),'MAS':('mas',''),'AS':('pr',''),'':('sen','')}
def parse(code):
    m=re.match(r'(MEN|CAD|INT|INI|MAS|AS|BL|J|B|L|)(M|F|X)(\d[x\-+]|8\+)$',code)
    assert m,code
    c,x=CAT[m.group(1)];return c,x,m.group(2),m.group(3)
miss=set();EV=[]
for fn,day in (('sab.txt','2017-11-18'),('dom.txt','2017-11-19')):
    cur=None
    for ln in open(fn,encoding='utf8'):
        ln=ln.strip()
        if not ln:continue
        if ln.startswith('#'):
            n,fase,code=ln[1:].split('|')
            c,x,g,b=parse(code)
            cats=fase[3:].strip()
            if cats:x='Cat. '+cats.replace(',','+')
            cur={'n':int(n),'b':b,'c':c,'g':g,'x':x,'fase':'','m':1000 if c=='mas' or code.startswith('CAD') else 2000,'cr':[]};EV.append(cur);continue
        p=ln.split('|');cl=p[0];pl=p[1];rw=p[2].split(';');cox=p[3] if len(p)>3 else None
        code=MAN.get(cl) or BYN.get(nz(cl))
        if not code:miss.add(cl);code='?'
        x={'cl':code,'p':int(pl) if pl else None,'rw':rw}
        if cox:x['cox']=cox
        cur['cr'].append(x)
for e in EV:e['cr'].sort(key=lambda x:(x['p'] is None,x['p'] or 0))
print('faltan',sorted(miss))
d={'id':'campeonato-argentino-2017','n':'Campeonato Argentino de Remo 2017','d':'2017-11-18','d2':'2017-11-19','p':'Pista Nacional de Remo, Tigre','k':'Campeonato','m':2000,'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), resultados publicados por el organizador','ev':EV}
if not miss:json.dump(d,open('/home/claude/rcar/out/campeonato-argentino-2017.json','w'),ensure_ascii=False,separators=(',',':'));print('ok',len(EV),sum(len(e['cr']) for e in EV))
