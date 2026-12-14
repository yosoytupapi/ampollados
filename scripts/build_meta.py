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
rw={};clubs={};meta={}
for r in regs:
    nrem=set();
    for e in r['ev']:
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
            for k,n in enumerate(names):
                i=slug(n)+'-'+rc[k];o=rw.setdefault(i,{'n':n,'cl':rc[k],'reg':set(),'m':{},'pr':0})
                o['reg'].add(r['id']);o['pr']+=1;nrem.add(i)
                if med:o['m'].setdefault(circ,[0,0,0])[med-1]+=1
            if x.get('cox'):
                cc=x.get('rcx') or x['cl'];v=AL.get(cc+'|'+slug(x['cox']));n=x['cox']
                if isinstance(v,list):cc=v[1];n=v[0]
                elif v:n=v
                i=slug(n)+'-'+cc;o=rw.setdefault(i,{'n':n,'cl':cc,'reg':set(),'m':{},'pr':0,'tim':1});o['reg'].add(r['id']);o['pr']+=1
            c=clubs.setdefault(x['cl'],{'reg':set(),'m':[0,0,0]});c['reg'].add(r['id'])
            if med and CIR(r)=='oficial':c['m'][med-1]+=1
    fecha=r['d'];place=(', '+r['p']) if r.get('p') else ''
    meta['regatas/'+r['id']]={'t':r['n']+' '+r['d'][:4],'d':'Resultados de '+r['n']+' ('+fecha+place+'): '+str(len(r['ev']))+' pruebas, tiempos y tripulaciones.'}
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
    meta['remeros/'+i]={'t':o['n']+' · '+cls(o['cl']),'d':d}
for c,v in clubs.items():
    if (CL.get(c) or {}).get('pais'):continue
    d=cln(c)+': resultados, medallas, figuras y plantel en '+str(len(v['reg']))+' regatas'+('; en el circuito oficial '+mtxt(v['m']) if sum(v['m']) else '')+'.'
    meta['clubes/'+c]={'t':cln(c),'d':d}
json.dump(meta,open(os.path.join(ROOT,'public','meta.json'),'w'),ensure_ascii=False,separators=(',',':'))
base=['','resultados','campeones','rankings','clubes','seleccion','buscar']
urls=['https://ampollados.com.ar/'+u for u in base]+['https://ampollados.com.ar/'+k for k in sorted(meta)]
open(os.path.join(ROOT,'public','sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
print('paginas',len(meta),'remeros',sum(1 for k in meta if k.startswith('remeros/')))
