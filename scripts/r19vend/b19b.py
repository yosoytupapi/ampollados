import sys,json;sys.path.insert(0,'/home/claude/r19');from b19 import build
M=[('txt_CRIL-14JUL2019-VEL.txt','velocidad-cril-2019','VIII Regata de Velocidad CRIL','2019-07-13','Villa Constitución, Santa Fe','Oficial AARA'),
('txt_CNVC-23032019-OFICIALES-RESULTADOS.txt','oficial-cril-villa-constitucion-2019-03','Regata Oficial CRIL N° 243','2019-03-24','Villa Constitución, Santa Fe','Oficial AARA'),
('txt_CNVC-23032019-PROMO-RESULTADOS.txt','promocional-villa-constitucion-2019','Regata Promocional CNVC','2019-03-23','Villa Constitución, Santa Fe','Promocional'),
('txt_CRALB-2019-PROMO-RESULTADOS.txt','especial-cralb-2019','Regata Especial Centenario Club Remeros Alberdi','2019-04-14','Rosario','Promocional')]
for a in M:
    ev=build(*a)
    bad=[(e['n'],c['rw']) for e in ev for c in e['cr'] for r in c['rw'] if ':' in r or len(r.split())<2]
    print(a[1],len(ev),sum(len(e['cr']) for e in ev),sorted({c['cl'] for e in ev for c in e['cr']}),bad[:6])
    print('  ',sorted({(e['c'],e['g'],e['x']) for e in ev})[:30])
p='/home/claude/rcar/out/'
d=json.load(open(p+'oficial-cril-villa-constitucion-2019-03.json'))
for e in d['ev']:
    for c in e['cr']:
        if c['cl']=='Club de Remo Atlantis':c['cl']='caaa'
        if c['cl']=='Club':c['cl']='crsn';c['rw']=['Agustín Fernández Perlo']
json.dump(d,open(p+'oficial-cril-villa-constitucion-2019-03.json','w'),ensure_ascii=False)
d=json.load(open(p+'especial-cralb-2019.json'));d['k']='Oficial AARA'
json.dump(d,open(p+'especial-cralb-2019.json','w'),ensure_ascii=False)
