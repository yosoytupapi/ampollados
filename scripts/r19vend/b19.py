import sys,json,re;sys.path.insert(0,'/home/claude/r23');import lay
_s=lay.segs
def segs(ln):
    out=[]
    for x,s in _s(ln):
        parts=re.split(r' (?=[1-9ST]: )',s);off=x
        for p in parts:out.append((off,p));off+=len(p)+1
    return out
lay.segs=segs
FIX={'Verónica María del Rodriguez':'Verónica María del Valle Rodriguez','María De Los Rodríguez':'María de los Ángeles Rodríguez','Enriquez Andresson':'Rodrigo Enriquez Andresson'}
def build(txtf,id_,n,d,p,k):
    ev=lay.events(open(txtf).read())
    for e in ev:
        for c in e['cr']:
            c['rw']=[FIX.get(x,x) for x in c['rw']]
            if c.get('t') is None:c.pop('t',None)
    R={'id':id_,'n':n,'d':d,'p':p,'m':2000,'k':k,'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), resultados publicados por el organizador','ev':ev}
    json.dump(R,open('/home/claude/rcar/out/'+id_+'.json','w'),ensure_ascii=False)
    return ev
if __name__=='__main__':
    ev=build('cril.txt','oficial-cril-villa-constitucion-2019-07','Regata Oficial CRIL N° 245','2019-07-14','Villa Constitución, Santa Fe','Oficial AARA')
    print(len(ev),sum(len(e['cr']) for e in ev))
    for e in ev:
        if e['n'] in(19,54,45,11,44):print(e['n'],e['fase'],[(c['cl'],c['p'],c['rw']) for c in e['cr']])
