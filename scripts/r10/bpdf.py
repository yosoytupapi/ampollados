import json,sys,re
sys.path.insert(0,'.');import sp
C=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
def build(f,i,n,d,p,k):
    ev=sp.norm(sp.parse(f));out=[];drop=[]
    for e in ev:
        if e['c']=='?' or e['b'] not in sp.S:drop.append(('cat',e['n'],e['_h'][:50]));continue
        crs=[]
        for x in e['cr']:
            if x['cl'] not in C:drop.append(('club',x['cl']));continue
            if any(re.search(r'Timonel|Suplente|Prueba|Cancha|Serie',r) for r in x['rw']):drop.append(('junk',e['n'],x['rw']));continue
            if len(x['rw'])<sp.S[e['b']]:drop.append(('rw',e['n'],x['rw']));continue
            x['rw']=x['rw'][:sp.S[e['b']]];crs.append(x)
        ps=[x['p'] for x in crs if x['p']]
        if not ps or len(ps)!=len(set(ps)) or 1 not in ps:drop.append(('pos',e['n']));continue
        e['cr']=sorted(crs,key=lambda z:(z['p'] is None,z['p'] or 0));e.pop('_h');out.append(e)
    from collections import Counter
    cnt=Counter((e['n'],e['fase']) for e in out);seen=Counter()
    for e in out:
        if cnt[(e['n'],e['fase'])]>1:seen[(e['n'],e['fase'])]+=1;e['fase']='Serie %d'%seen[(e['n'],e['fase'])]
    json.dump({'id':i,'n':n,'d':d,'p':p,'k':k,'m':2000,'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del sistema de sorteo de la AARA','ev':out},open('/home/claude/rcar/out/'+i+'.json','w'),ensure_ascii=False,separators=(',',':'))
    print(i,len(out),sum(len(e['cr']) for e in out),'drop',len(drop));return drop
if __name__=='__main__':
    for x in build(*sys.argv[1:7]):print('  ',x)
