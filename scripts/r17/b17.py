import sys,json,re,collections
sys.path.insert(0,'/home/claude/r17/py')
from p17 import run
SRC='Calendario de Remo de Primera (resultadosregatas.blogspot.com), PDF de resultados del organizador'
S='/home/claude/r17/src/'
REG=[('CNVC-OFICIAL-12MAR17-RESULTADOS.pdf','oficial-cril-villa-constitucion-2017-03','Regata Oficial CRIL N° 239','2017-03-12','Villa Constitución, Santa Fe','Oficial AARA'),
('CNVC-PROMO-11MAR17-RESULTADOS.pdf','promocional-villa-constitucion-2017-03','Regata Promocional CNVC','2017-03-11','Villa Constitución, Santa Fe','Promocional'),
('CNVC-15JUL17-OFICIAL-RESULTADOS.pdf','oficial-cril-villa-constitucion-2017-07','Regata Oficial CRIL','2017-07-15','Villa Constitución, Santa Fe','Oficial AARA'),
('CRIT-25JUN17-RESULTADOS.pdf','oficial-crit-2017-06','Regata Oficial CRIT','2017-06-25','Tigre','Oficial AARA'),
('CRT-5AGO17-RESULTADOS1.pdf','promocional-crt-2017','Regata Promocional CRT','2017-08-05','Pista Nacional de Remo, Tigre','Promocional')]
def norm(ev):
    by=collections.defaultdict(set)
    for e in ev:by[(e['n'],e['desc'])].add(e['fase'])
    out=[]
    for e in ev:
        if any('Club de' in r or 'Rowing Club' in r for x in e['cr'] for r in x['rw']):continue
        f=e['fase'] or ''
        fs=by[(e['n'],e['desc'])]
        if f in('Final','Final A') or (f=='Serie 1' and not any(z.startswith(('Serie 2','Final','Repechaje')) for z in fs if z!='Serie 1')):f=''
        f=re.sub(r'\s+',' ',f).strip()
        cr=[]
        for x in e['cr']:
            if x['cl']=='lmbtpmc' or (not x['rw'] and re.fullmatch(r'c+',x['cl'])):continue
            x['cl']={'crm':'crmer','bc':'bigornia','etrt':'tupa','ectrt':'tupa','actrt':'tupa','mt':'emrt','arc':'barc','rc':'prc','caa':'caaa','ca':'caaa','cvc':'cnvc','et':'tupa','csba':'csdba','cem':'mbigua','cemjrm':'mbigua','us':'usal','cc':'cbc','bar':'barc','cprc':'prc','mcacr':'acr','cr':'cmr','crfl':'cmr','cmrac':'cmr','mrbthc':'cmr','cmrimmv':'cmr'}.get(x['cl'],x['cl'])
            o={'cl':x['cl'],'l':x.get('l',''),'t':x['t'],'p':x['p'],'rw':x['rw']}
            if x.get('cox'):o['cox']=x['cox']
            st=x.get('st') or ''
            if st=='NP':st='N/P'
            if st:o['st']=st
            cr.append(o)
        out.append({'n':e['n'] if isinstance(e['n'],int) else int(re.sub(r'\D','',str(e['n'])) or 0),'b':e['b'],'c':e['c'],'g':e['g'],'x':e['x'],'fase':f,'m':e['m'],'cr':cr})
    return out
def main():
  ids=[]
  for f,id_,n,d,p,k in REG:
      ev,bad=run(S+f);ev=norm(ev)
      R={'id':id_,'n':n,'d':d,'p':p,'m':2000,'k':k,'fuente':SRC,'ev':ev}
      json.dump(R,open('/home/claude/rcar/out/'+id_+'.json','w'),ensure_ascii=False,separators=(',',':'))
      ids.append(id_);print(id_,len(ev),sum(len(e['cr']) for e in ev),'bad',len(bad),collections.Counter(x['cl'] for e in ev for x in e['cr']).most_common(40))
  open('/tmp/ids17.txt','w').write(' '.join(ids))

if __name__=='__main__':main()
