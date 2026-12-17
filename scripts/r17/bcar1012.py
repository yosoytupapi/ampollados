import sys,json,re,collections
sys.path.insert(0,'/home/claude/r17/py')
import oldcar
S='/home/claude/rcar/src/'
SRC='Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del organizador (AARA)'
CMAP={'clubmendozaderegatas':'cmr','prefectura':'pna','esctupá':'tupa','montevideorowingclub':'mrc','carmelorowingclub':'carmelo','clubvilaconstitución':'cnvc','nrmont':'mrc','cn':'cnet','crconc':'crcon','crconc1':'crcon','clubregatassantafe':'crsf','onas':'cnh'}
def clean(ev):
    out=[]
    for e in ev:
        f=e['fase'] or ''
        if f in('Final A','Final'):f=''
        cr=[]
        for x in e['cr']:
            cl=re.sub(r'"[ab]"$','',x['cl']);cl=re.sub(r'\d.*$','',cl)
            cl=CMAP.get(cl,cl)
            if cl.startswith('bigornia'):cl='bigornia'
            if cl.startswith('escuelatup') or cl.startswith('esctup'):cl='tupa'
            if cl.startswith('clubmendoza'):cl='cmr'
            rw=[r for r in x['rw'] if not re.search(r'[(),"]',r) and 1<=len(r.split())<=4]
            o=dict(x,cl=cl,rw=rw)
            if o.get('cox') and re.search(r'[(),"]',o['cox']):o.pop('cox')
            cr.append(o)
        out.append(dict(e,fase=f,cr=cr))
    return out
REG=[(['CAR-2010-resultados-dia1.pdf','CAR-2010-resultados-dia2.pdf'],'campeonato-argentino-2010','Campeonato Argentino de Remo 2010','2010-10-02','2010-10-03',''),
     (['ResultCAR2011Dia1.pdf'],'campeonato-argentino-2011','Campeonato Argentino de Remo 2011','2011-11-11','2011-11-13','Solo se publicaron los resultados del primer día.'),
     (['CAR2012Result-1.pdf','CAR2012Result-2.pdf'],'campeonato-argentino-2012','Campeonato Argentino de Remo 2012','2012-11-24','2012-11-25','')]
C=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
for files,id_,n,d,d2,note in REG:
    ev=[]
    for f in files:
        e,b=oldcar.parse(S+f);ev+=clean(e)
    R={'id':id_,'n':n,'d':d,'d2':d2,'p':'','m':2000,'k':'Campeonato','fuente':SRC+('. '+note if note else ''),'ev':ev}
    json.dump(R,open('/home/claude/rcar/out/'+id_+'.json','w'),ensure_ascii=False,separators=(',',':'))
    u=collections.Counter(x['cl'] for e in ev for x in e['cr'] if x['cl'] not in C)
    print(id_,len(ev),sum(len(e['cr']) for e in ev),u.most_common(20))
