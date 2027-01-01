"""Genera public/meta.json (títulos y descripciones por página) y public/sitemap.xml.
Replica la lógica de la página: alias de nombres, ids de remeros, puestos y medallas."""
import json,glob,re,unicodedata,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=os.path.join(ROOT,'public','data')
def norm(s):
    s=unicodedata.normalize('NFD',str(s or ''));s=''.join(c for c in s if not ('̀'<=c<='ͯ'));return s.lower().strip()
def slug(s):return re.sub(r'^-|-$','',re.sub(r'[^a-z0-9]+','-',norm(s)))
ix=json.load(open(os.path.join(D,'index.json')));CL=ix['clubes'];AL=json.load(open(os.path.join(D,'alias.json')))
cln=lambda c:(CL.get(c) or {}).get('n') or c.upper()
cls=lambda c:(CL.get(c) or {}).get('s') or c.upper()
CIR=lambda r:{'Promocional':'promocional','Travesía':'travesia','Internacional':'internacional'}.get(r['k'],'oficial')
scoring=lambda e:not e.get('fase') or re.match(r'^(Final A|Serie)',e.get('fase') or '')
regs=sorted([json.load(open(os.path.join(D,i+'.json'))) for i in ix['regatas']],key=lambda r:r['d'])
rw={};clubs={};meta={};REGD={};RWE={};CLR={}
BN={'1x':'Single','2x':'Doble par','2-':'Dos sin timonel','2+':'Dos con timonel','4x':'Cuádruple par','4x+':'Cuádruple par con timonel','4-':'Cuatro sin timonel','4+':'Cuatro con timonel','8+':'Ocho','c1x':'Coastal single','c2x':'Coastal doble','c4x+':'Coastal cuádruple'}
CN={'men':'Menores','jun':'Junior','b':'Sub 23','sen':'Senior','mas':'Master','s16':'Sub 16','inf':'Infantiles'}
GN={'F':'Mujeres','M':'Varones','X':'Mixto'}
def evn(e):
    return ' '.join(s for s in [BN.get(e.get('b'),e.get('b') or 'Bote'),CN.get(e.get('c'),e.get('c') or ''),e.get('x') or '',GN.get(e.get('g'),'')] if s)
for r in regs:
    nrem=set();REGD[r['id']]=[]
    for e in r['ev']:
        pod=[]
        if not any(x.get('p') is not None for x in e['cr']):
            for j,x in enumerate(sorted([x for x in e['cr'] if x.get('t') is not None],key=lambda x:x['t'])):x['p']=j+1
        sc=scoring(e)
        for x in e['cr']:
            if x.get('np'):continue
            rc=[(x.get('rc') or [None]*99)[k] or x['cl'] for k in range(len(x.get('rw',[])))]
            names=[]
            for k,n in enumerate(x.get('rw',[])):
                v=AL.get(rc[k]+'|'+slug(n))
                if isinstance(v,list):rc[k]=v[1];n=v[0]
                elif v:n=v
                names.append(n)
            med=x['p'] if sc and x.get('p') and x['p']<=3 else 0
            circ=CIR(r)
            if x.get('p') and x['p']<=3: pod.append((x['p'],x['cl'],[(n,slug(n)+'-'+rc[k]) for k,n in enumerate(names)],x.get('t')))
            for k,n in enumerate(names):
                i=slug(n)+'-'+rc[k];RWE.setdefault(i,[]).append((r['d'],r['id'],r['n'],evn(e),e.get('fase') or '',x.get('p'),x.get('t'),[nn for j,nn in enumerate(names) if j!=k]+([x['cox']+' (timonel)'] if x.get('cox') else [])));o=rw.setdefault(i,{'n':n,'cl':rc[k],'reg':set(),'m':{},'pr':0})
                o['reg'].add(r['id']);o['pr']+=1;nrem.add(i)
                if med:o['m'].setdefault(circ,[0,0,0])[med-1]+=1
            if x.get('cox'):
                cc=x.get('rcx') or x['cl'];v=AL.get(cc+'|'+slug(x['cox']));n=x['cox']
                if isinstance(v,list):cc=v[1];n=v[0]
                elif v:n=v
                i=slug(n)+'-'+cc;o=rw.setdefault(i,{'n':n,'cl':cc,'reg':set(),'m':{},'pr':0,'tim':1});o['reg'].add(r['id']);o['pr']+=1
            c=clubs.setdefault(x['cl'],{'reg':set(),'m':[0,0,0]});c['reg'].add(r['id']);CLR.setdefault(x['cl'],set()).update(slug(n)+'-'+rc[k] for k,n in enumerate(names))
            if med and CIR(r)=='oficial':c['m'][med-1]+=1
        REGD[r['id']].append((evn(e),e.get('fase') or '',sorted(pod,key=lambda z:z[0])))
    fecha=r['d'];place=(', '+r['p']) if r.get('p') else ''
    meta['regatas/'+r['id']]={'o':{'k':'g','n':r['n'],'f':r['d'],'p':r.get('p') or '','e':len(r['ev']),'c':r.get('k') or ''},'t':r['n']+('' if r['d'][:4] in r['n'] else ' '+r['d'][:4]),'d':'Resultados de '+r['n']+' ('+fecha+place+'): '+str(len(r['ev']))+' pruebas, tiempos y tripulaciones.'}
FORC={k for k,v in CL.items() if v.get('ext') or (v.get('pais') and k!='arg')}
for _i in [i for i,o in rw.items() if o['cl'] in FORC]:rw.pop(_i)
def mtxt(m):
    t=[]
    if m[0]:t.append(f"{m[0]} {'oro' if m[0]==1 else 'oros'}")
    if m[1]:t.append(f"{m[1]} {'plata' if m[1]==1 else 'platas'}")
    if m[2]:t.append(f"{m[2]} {'bronce' if m[2]==1 else 'bronces'}")
    return ', '.join(t)
for i,o in rw.items():
    tot=[sum(v[k] for v in o['m'].values()) for k in range(3)]
    d=o['n']+(' (timonel)' if o.get('tim') else '')+', '+cln(o['cl'])+'. '+str(len(o['reg']))+(' regata' if len(o['reg'])==1 else ' regatas')+' y '+str(o['pr'])+(' prueba' if o['pr']==1 else ' pruebas')
    d+=('; '+mtxt(tot) if sum(tot) else '')+'. Historial, tiempos y compañeros de bote en Ampollados.'
    meta['remeros/'+i]={'t':o['n']+' · '+cls(o['cl']),'d':d,'o':{'k':'r','n':o['n'],'c':cln(o['cl']),'m':tot,'r':len(o['reg']),'p':o['pr'],'x':1 if o.get('tim') else 0}}
for c,v in clubs.items():
    if (CL.get(c) or {}).get('pais'):continue
    ci=(CL.get(c) or {}).get('c') or '';fu=(CL.get(c) or {}).get('f')
    pre=cln(c)+(' ('+ci+(', desde '+str(fu) if fu else '')+')' if ci else (' (desde '+str(fu)+')' if fu else ''))
    d=pre+': resultados, medallas, figuras y plantel en '+str(len(v['reg']))+' regatas'+('; en el circuito oficial '+mtxt(v['m']) if sum(v['m']) else '')+'.'
    meta['clubes/'+c]={'t':cln(c)+(' ('+cls(c)+')' if cls(c) and cls(c).lower()!=cln(c).lower() else '')+(' · remo en '+ci.split(',')[0] if ci else ' · remo'),  'd':d,'o':{'k':'c','n':cln(c),'m':v['m'],'r':len(v['reg'])}}
json.dump(meta,open(os.path.join(ROOT,'public','meta.json'),'w'),ensure_ascii=False,separators=(',',':'))

# ---- contenido pre-renderizado para buscadores (SSR liviano) ----
import html as H
E_=H.escape
def ft(t):
    if t is None: return ''
    m=int(t//60);s=t-m*60;return f'{m}:{s:05.2f}'
SS=os.path.join(ROOT,'public','ssr');import shutil;shutil.rmtree(SS,ignore_errors=True);os.makedirs(SS,exist_ok=True)
for sub in ('remeros','clubes','regatas'): os.makedirs(os.path.join(SS,sub),exist_ok=True)
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'
def W(key,head,body):
    open(os.path.join(SS,key+'.html'),'w').write(head+'<!--BODY-->'+'<div class="wrap ssr">'+body+'</div>')
BASE='https://ampollados.com.ar'
RB={r['id']:r for r in regs}
for r in regs:
    rows=''.join('<li><b>'+E_(n)+('' if not f else ' · '+E_(f))+'</b>: '+'; '.join(f"{p}º {E_(cln(c))} ({', '.join(('<a href=\"/remeros/'+E_(i)+'\">'+E_(nn)+'</a>') if i in rw else E_(nn) for nn,i in ppl)}){(' '+ft(t)) if t else ''}" for p,c,ppl,t in pod)+'</li>' for n,f,pod in REGD[r['id']] if pod)
    head=ld({'@context':'https://schema.org','@type':'SportsEvent','name':r['n'],'startDate':r['d'],'endDate':r.get('d2') or r['d'],'sport':'Remo','location':{'@type':'Place','name':r.get('p') or 'Argentina','address':{'@type':'PostalAddress','addressCountry':'AR','addressLocality':r.get('p') or ''}},'url':BASE+'/regatas/'+r['id'],'eventStatus':'https://schema.org/EventScheduled','organizer':{'@type':'Organization','name':'Remo argentino'}})
    W('regatas/'+r['id'],head,'<h1>'+E_(r['n'])+'</h1><p>'+E_(r['d'])+(' · '+E_(r['p']) if r.get('p') else '')+' · '+str(len(r['ev']))+' pruebas. Resultados completos, tiempos y tripulaciones.</p><h2>Podios</h2><ul>'+rows+'</ul>')
for i,o in rw.items():
    L=sorted(RWE.get(i,[]),key=lambda z:(z[0],z[1]),reverse=True)[:80]
    rows=''.join('<li>'+E_(d[:4])+' · <a href="/regatas/'+E_(rid)+'">'+E_(rn)+'</a> · '+E_(en)+(' ('+E_(f)+')' if f else '')+(f' · {p}º puesto' if p else '')+(' · '+ft(t) if t else '')+(' · con '+E_(', '.join(tm[:-1])+(' y ' if len(tm)>1 else '')+tm[-1]) if tm else '')+'</li>' for d,rid,rn,en,f,p,t,tm in L)
    head=ld({'@context':'https://schema.org','@type':'Person','name':o['n'],'url':BASE+'/remeros/'+i,'memberOf':{'@type':'SportsOrganization','name':cln(o['cl']),'url':BASE+'/clubes/'+o['cl']},'knowsAbout':'Remo'})
    W('remeros/'+i,head,'<h1>'+E_(o['n'])+'</h1><p>'+E_(meta['remeros/'+i]['d'])+'</p><p>Club: <a href="/clubes/'+E_(o['cl'])+'">'+E_(cln(o['cl']))+'</a></p><h2>Historial de regatas</h2><ul>'+rows+'</ul>')
for c,v in clubs.items():
    if 'clubes/'+c not in meta: continue
    regl=sorted(v['reg'],key=lambda x:RB[x]['d'],reverse=True)
    mem=sorted(CLR.get(c,set()),key=lambda i:-rw[i]['pr'] if i in rw else 0)[:120]
    head=ld({'@context':'https://schema.org','@type':'SportsOrganization','name':cln(c),'sport':'Remo','url':BASE+'/clubes/'+c})
    _hi=CL.get(c,{}).get('hi') or {}
    if _hi and _hi.get('h'):
        os.makedirs(os.path.join(SS,'historia'),exist_ok=True)
        meta['historia/'+c]={'t':'Historia de '+cln(c),'d':('Historia de '+cln(c)+': '+' '.join(str(y)+', '+x for y,x in _hi['h'][:2]))[:158]}
        W('historia/'+c,ld({'@context':'https://schema.org','@type':'SportsOrganization','name':cln(c),'sport':'Remo','url':BASE+'/clubes/'+c,'foundingDate':str(CL[c].get('f') or '')}),'<h1>Historia de '+E_(cln(c))+'</h1><ol>'+''.join('<li>'+E_(str(y))+': '+E_(x)+'</li>' for y,x in _hi['h'])+'</ol>'+(('<h2>Autoridades y entrenadores</h2><ul>'+''.join('<li>'+E_(r)+': '+E_(n)+' '+E_(pp[0] if pp else '')+'</li>' for r,n,*pp in _hi.get('a',[])+_hi.get('e',[]))+'</ul>') if _hi.get('a') or _hi.get('e') else '')+'<p><a href="/clubes/'+E_(c)+'">Resultados de '+E_(cln(c))+'</a> · <a href="/aara">Historia del remo argentino</a></p>')
    _hs=('<p><a href="/clubes/'+E_(c)+'/historia">Historia de '+E_(cln(c))+'</a></p>') if _hi and _hi.get('h') else ''
    _unused=('<h2>Historia</h2><ul>'+''.join('<li>'+E_(str(y))+': '+E_(x)+'</li>' for y,x in _hi.get('h',[]))+''.join('<li>'+E_(r)+': '+E_(n)+'</li>' for r,n,*_ in _hi.get('a',[])+_hi.get('e',[]))+'</ul>') if _hi else ''
    W('clubes/'+c,head,'<h1>'+E_(cln(c))+'</h1><p>'+E_(meta['clubes/'+c]['d'])+'</p>'+_hs+'<h2>Regatas</h2><ul>'+''.join('<li><a href="/regatas/'+E_(x)+'">'+E_(RB[x]['n'])+'</a> ('+E_(RB[x]['d'])+')</li>' for x in regl)+'</ul><h2>Remeros</h2><ul>'+''.join('<li><a href="/remeros/'+E_(i)+'">'+E_(rw[i]['n'])+'</a></li>' for i in mem if i in rw)+'</ul>')
# páginas generales
regl=sorted(regs,key=lambda r:r['d'],reverse=True)
reglist='<ul>'+''.join('<li><a href="/regatas/'+E_(r['id'])+'">'+E_(r['n'])+'</a> · '+E_(r['d'])+(' · '+E_(r['p']) if r.get('p') else '')+'</li>' for r in regl)+'</ul>'
home_ld=ld({'@context':'https://schema.org','@type':'Organization','name':'Ampollados','url':BASE+'/','logo':BASE+'/icon-512.png','email':'contacto@ampollados.com.ar','sameAs':['https://www.instagram.com/ampollados.ar/','https://www.facebook.com/ampollados.ar/']})+ld({'@context':'https://schema.org','@type':'WebSite','name':'Ampollados','alternateName':'Ampollados · Resultados de remo argentino','url':BASE+'/','inLanguage':'es-AR','potentialAction':{'@type':'SearchAction','target':BASE+'/buscar?q={q}','query-input':'required name=q'}})
W('home',home_ld,'<h2>Ampollados · Resultados de remo argentino</h2><p>Todos los resultados del remo argentino en un solo lugar: Campeonato Argentino, regatas oficiales y promocionales de la AARA, travesías, coastal y competencias internacionales. Buscá cualquier remero o club y mirá su historial, sus medallas y con quién remó.</p><p><a href="/campeones">Campeones argentinos</a> · <a href="/resultados">Resultados</a> · <a href="/rankings">Rankings</a> · <a href="/clubes">Clubes</a></p><h2>Últimas regatas</h2>'+(reglist if len(reglist)<=20000 else reglist[:reglist.rfind('</li>',0,20000)+5])+'</ul>')
W('resultados','', '<h1>Resultados de regatas de remo</h1><p>Resultados de todas las regatas de remo de Argentina: oficiales, promocionales, travesías, coastal e internacionales.</p>'+reglist)
cars=[r for r in regl if r['k']=='Campeonato']
cb=''
EXTC={k for k,v in CL.items() if v.get('ext') or v.get('pais')}
for r in cars:
    cb+='<h2>Campeones argentinos '+r['d'][:4]+'</h2><ul>'+''.join('<li>'+E_(n)+': '+E_(cln(pa[0][1]))+' ('+', '.join('<a href="/remeros/'+E_(i)+'">'+E_(nn)+'</a>' for nn,i in pa[0][2])+')</li>' for n,f,pod in REGD[r['id']] for pa in [[z for z in pod if z[1] not in EXTC]] if (not f or f.startswith('Final A')) and pa)+'</ul>'
W('campeones','','<h1>Campeones argentinos de remo</h1><p>Todos los ganadores del Campeonato Argentino de Remo, año por año: títulos por club, multicampeones y prueba por prueba.</p>'+cb+'<p><a href="/aara">Historia del remo argentino y de la AARA</a></p>')
cl_list='<ul>'+''.join('<li><a href="/clubes/'+E_(c)+'">'+E_(cln(c))+'</a></li>' for c in sorted(clubs,key=lambda c:cln(c)) if 'clubes/'+c in meta)+'</ul>'
W('clubes','','<h1>Clubes de remo de Argentina</h1><p>Resultados, medallas y remeros de cada club. <a href="/aara">Historia del remo argentino y de la AARA</a>.</p>'+cl_list)
import datetime as _dt
_hoy=_dt.date.today().isoformat()
W('faltan','','<h1>Regatas que nos faltan</h1><p>Regatas que se corrieron y todavía no tienen resultados cargados.</p><ul>'+''.join('<li><a href="/regatas/'+E_(r['id'])+'">'+E_(r['n'])+'</a> ('+E_(r['d'])+')</li>' for r in sorted(regs,key=lambda r:r['d'],reverse=True) if not r['ev'] and r['d']<=_hoy)+'</ul>')
W('previa','','<h1>Camino al Campeonato Argentino</h1><p>Quién defiende el título en cada prueba del Campeonato Argentino de Remo y quiénes llegan mejor según los podios de la temporada en regatas oficiales.</p>')
W('calendario','','<h1>Calendario de regatas</h1><ul>'+''.join('<li>'+E_(r['d'])+': <a href="/regatas/'+E_(r['id'])+'">'+E_(r['n'])+'</a></li>' for r in sorted([r for r in regs if r['d'][:4]==_hoy[:4] and r['d']<=_hoy],key=lambda r:r['d']))+'</ul>')
GEN={'':('Ampollados · Resultados de remo argentino','Resultados del remo argentino: Campeonato Argentino, regatas oficiales, promocionales, travesías y coastal. Perfiles de remeros y clubes, rankings y campeones.'),
 'resultados':('Resultados de regatas de remo','Todas las regatas de remo de Argentina con resultados, tiempos y tripulaciones.'),
 'campeones':('Campeones argentinos de remo','Ganadores del Campeonato Argentino de Remo año por año: títulos por club, multicampeones y prueba por prueba.'),
 'rankings':('Rankings de remo argentino','Rankings de remeros y clubes, récords y curiosidades del remo argentino.'),
 'clubes':('Clubes de remo de Argentina','Medallero y resultados de todos los clubes de remo de Argentina.'),
 'colabora':('Colaborá con Ampollados','Mandanos archivos de regatas, correcciones, faltantes e ideas para el sitio de resultados del remo argentino.'),
 'previa':('Camino al Campeonato Argentino de Remo','Quién defiende el título en cada prueba del Campeonato Argentino de Remo y quiénes llegan mejor según los resultados de la temporada.'),
 'calendario':('Calendario de regatas de remo','Calendario de regatas de remo de Argentina: oficiales, promocionales, travesías, master y coastal, con links a los resultados de cada una.'),
 'faltan':('Regatas que nos faltan','Regatas de remo de Argentina que se corrieron pero todavía no tienen resultados en Ampollados. Si tenés la planilla, mandánosla.'),
 'seleccion':('Seleccionado argentino de remo','Resultados del seleccionado argentino de remo en competencias internacionales.')}

# más páginas generales con contenido real
for sub in ('resultados','rankings'): os.makedirs(os.path.join(SS,sub),exist_ok=True)
RESK={'oficial':('Regatas oficiales de remo','Oficial'),'promocional':('Regatas promocionales de remo','Promocional'),'travesia':('Travesías de remo','Travesía'),'coastal':('Regatas de coastal rowing','Coastal'),'internacional':('Competencias internacionales de remo','Internacional')}
def rk_of(r):
    k=r.get('k') or ''
    if k=='Promocional':return 'promocional'
    if k=='Travesía':return 'travesia'
    if k=='Coastal':return 'coastal'
    if k=='Internacional':return 'internacional'
    return 'oficial'
def rlist(L): return '<ul>'+''.join('<li><a href="/regatas/'+E_(r['id'])+'">'+E_(r['n'])+'</a> · '+E_(r['d'])+(' · '+E_(r['p']) if r.get('p') else '')+'</li>' for r in L)+'</ul>'
for k,(t,_) in RESK.items():
    L=[r for r in regl if rk_of(r)==k]
    W('resultados/'+k,'','<h1>'+E_(t)+'</h1><p>'+str(len(L))+' regatas con resultados, tiempos y tripulaciones.</p>'+rlist(L))
    GEN['resultados/'+k]=(t,t+' de Argentina: '+str(len(L))+' regatas con resultados, tiempos y tripulaciones en Ampollados.')
ML=[r for r in regl if re.search(r'master',r['n'],re.I) or any(e.get('c')=='mas' for e in r['ev'])]
W('master','','<h1>Remo master</h1><p>Regatas con pruebas master: resultados, tiempos y tripulaciones.</p>'+rlist(ML))
GEN['master']=('Remo master: regatas y resultados','Regatas de remo master de Argentina: resultados, tiempos y tripulaciones de cada prueba.')
IL=[r for r in regl if r.get('k')=='Internacional']
W('seleccion','','<h1>Seleccionado argentino de remo</h1><p>Resultados de los remeros argentinos en Juegos Olímpicos, mundiales, panamericanos, sudamericanos y otras competencias internacionales.</p>'+rlist(IL))
W('colabora','','<h1>Colaborá con Ampollados</h1><p>Ampollados se arma con planillas, fotos y correcciones que manda la comunidad del remo. Si tenés resultados de una regata que no está cargada, encontraste un error en un perfil o querés sumar la foto de un remero, escribinos a contacto@ampollados.com.ar.</p><p>Mirá las <a href="/faltan">regatas que nos faltan</a>.</p>')
# rankings: los más ganadores del circuito oficial
top_rw=sorted(((o.get('m',{}).get('oficial',[0,0,0]),i) for i,o in rw.items()),key=lambda z:(-z[0][0],-z[0][1],-z[0][2]))[:50]
top_cl=sorted(((v['m'],c) for c,v in clubs.items() if 'clubes/'+c in meta),key=lambda z:(-z[0][0],-z[0][1],-z[0][2]))[:30]
rk_body='<h1>Rankings del remo argentino</h1><p>Los remeros y clubes con más medallas en el circuito oficial y el Campeonato Argentino.</p><h2>Remeros con más medallas</h2><ol>'+''.join('<li><a href="/remeros/'+E_(i)+'">'+E_(rw[i]['n'])+'</a> ('+E_(cls(rw[i]['cl']))+'): '+E_(mtxt(m))+'</li>' for m,i in top_rw if sum(m))+'</ol><h2>Clubes con más medallas</h2><ol>'+''.join('<li><a href="/clubes/'+E_(c)+'">'+E_(cln(c))+'</a>: '+E_(mtxt(m))+'</li>' for m,c in top_cl if sum(m))+'</ol>'
W('rankings','',rk_body)
for k,t in {'records':'Récords del remo argentino','campeones':'Historial de campeones argentinos','clubes':'Ranking de clubes de remo','curiosidades':'Curiosidades del remo argentino'}.items():
    W('rankings/'+k,'',rk_body.replace('<h1>Rankings del remo argentino</h1>','<h1>'+E_(t)+'</h1>',1))
    GEN['rankings/'+k]=(t,t+': medallas, títulos y datos de remeros y clubes de Argentina.')
W('privacidad','','<h1>Política de privacidad</h1><p>Cómo usa Ampollados los datos de quienes visitan el sitio y comentan en el blog.</p>')
GEN['privacidad']=('Política de privacidad','Política de privacidad de Ampollados.')
W('blog','','<h1>Blog de Ampollados</h1><p>Notas, historias y datos del remo argentino.</p>')
W('aara','','<h1>Historia del remo argentino y de la AARA</h1><p>Desde la primera regata en el río Luján en 1873 y la fundación de la Asociación Argentina de Remo en 1901 hasta hoy: hitos, medallas olímpicas, grandes remeros y los campeones del Campeonato Argentino y de travesía.</p><h2>Grandes remeros</h2><p>Horacio Podestá y Julio Curatella, Tranquilo Capozzo y Eduardo Guerrero, Alberto Demiddi, Ricardo Ibarra, Sergio y Santiago Fernández, Ariel Suárez y Cristian Rosso, entre otros.</p>')
GEN['aara']=('Historia del remo argentino y de la AARA','Hitos del remo argentino desde 1873, la fundación de la AARA en 1901, medallas olímpicas, grandes remeros y campeones del Campeonato Argentino y de travesía.')
GEN['blog']=('Blog de remo argentino','Notas, historias y datos del remo argentino en Ampollados.')
W('buscar','','<h1>Buscar remeros, clubes y regatas</h1><p>Encontrá a cualquier remero, club o regata del remo argentino.</p>')
W('cara-a-cara','','<h1>Cara a cara entre remeros</h1><p>Elegí dos remeros y mirá cuántas veces corrieron la misma prueba y quién terminó adelante.</p>')
W('cara-a-cara-clubes','','<h1>Cara a cara entre clubes</h1><p>Elegí dos clubes y compará sus resultados.</p>')
GEN['buscar']=('Buscar remeros y clubes','Buscá a cualquier remero o club del remo argentino.')
GEN['cara-a-cara']=('Cara a cara entre remeros','Compará a dos remeros del remo argentino: carreras en común y quién ganó más veces.')
GEN['cara-a-cara-clubes']=('Cara a cara entre clubes','Compará a dos clubes de remo de Argentina.')
for k,(t,d) in GEN.items(): meta['page/'+k]={'t':t,'d':d}
json.dump(meta,open(os.path.join(ROOT,'public','meta.json'),'w'),ensure_ascii=False,separators=(',',':'))

# título y descripción dentro de cada archivo pre-renderizado (el worker no necesita cargar meta.json entero)
for k,v in meta.items():
    if k.startswith('page/'): f=os.path.join(SS,(k[5:] or 'home')+'.html')
    else: f=os.path.join(SS,k+'.html')
    if not os.path.exists(f): continue
    mm={'t':v['t'],'d':v['d']}
    if 'o' in v: mm['o']=v['o']
    c=open(f).read(); open(f,'w').write('<!--M:'+json.dumps(mm,ensure_ascii=False).replace('-->','--\\u003e')+'-->'+c)

base=['','resultados','campeones','rankings','clubes','seleccion','colabora','faltan','calendario','previa','master','blog','aara']+['resultados/'+k for k in RESK]+['rankings/'+k for k in ('records','campeones','clubes','curiosidades')]
LM={'regatas/'+r['id']:(r.get('d2') or r['d']) for r in regs}
urls=[('https://ampollados.com.ar/'+u,None) for u in base]+[('https://ampollados.com.ar/'+('clubes/'+k[9:]+'/historia' if k.startswith('historia/') else k),LM.get(k)) for k in sorted(meta) if not k.startswith('page/')]
open(os.path.join(ROOT,'public','sitemap-main.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc>'+(f'<lastmod>{d}</lastmod>' if d and '1970'<=d<=_hoy else '')+'</url>\n' for u,d in urls)+'</urlset>\n')
open(os.path.join(ROOT,'public','sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <sitemap><loc>https://ampollados.com.ar/sitemap-main.xml</loc><lastmod>'+_hoy+'</lastmod></sitemap>\n  <sitemap><loc>https://ampollados.com.ar/sitemap-blog.xml</loc></sitemap>\n</sitemapindex>\n')
print('paginas',len(meta),'remeros',sum(1 for k in meta if k.startswith('remeros/')))

# ---- paquete único con todas las regatas (una sola descarga en vez de una por regata) ----
import hashlib
_all=[json.load(open(os.path.join(D,i+'.json'))) for i in ix['regatas']]
_txt=json.dumps(_all,ensure_ascii=False,separators=(',',':'))
open(os.path.join(D,'all.json'),'w').write(_txt)
_v=hashlib.md5((_txt+open(os.path.join(D,'alias.json')).read()+open(os.path.join(D,'index.json')).read()).encode()).hexdigest()[:10]
open(os.path.join(D,'version.txt'),'w').write(_v)
print('all.json',len(_txt),'v',_v)
# versiones comprimidas: el CDN no comprime /data, así que el navegador baja el .gz y lo descomprime
import gzip
for _n in ('all.json','alias.json'):
    _b=open(os.path.join(D,_n),'rb').read()
    open(os.path.join(D,_n+'.gz'),'wb').write(gzip.compress(_b,9,mtime=0))
print('gz listo')
