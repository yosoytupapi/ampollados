# Variante para formatos 2016 ("Prueba 1 FINAL "A" 09:07 1x Hombre Menor 2000 mts", "PRUEBA 1 HORA: 10:30 ...")
import sys,re,inspect
sys.path.insert(0,'/home/claude/r17/py')
import p17,prog
from oldtrav import GN,norm
src=inspect.getsource(prog.parse_pdf)
src=src.replace("heads=sorted([w for w in W if w['text']=='Prueba' and any(v['text'].startswith('Nro') and abs(v['top']-w['top'])<2 for v in W)],key=lambda w:w['top'])",
 "heads=sorted([w for w in W if w['text'].upper()=='PRUEBA' and any((v['text'].startswith('Nro') or re.match(r'^\\d+$',v['text'])) and 0<v['x0']-w['x1']<25 and abs(v['top']-w['top'])<2 for v in W)],key=lambda w:w['top'])")
src=src.replace("pz=","pz=") 
ns=dict(prog.__dict__);exec(src,ns);parse_pdf=ns['parse_pdf']
H3=re.compile(r'Prueba\s*(?:Nro\.?)?\s*(\d+)\s*((?:Serie|Final|Repechaje)\s*"?[A-Z0-9]?"?(?:\s+\d+(?![\d:]))?)?\s*(?:(?:HORA:?\s*)?\d{1,2}:\d{2}\s+)?((?:1x|2x|2-|2\+|4x|4-|4\+|8\+).+?)(?:\s+(\d{3,4})\s*(?:mts?|m)\b|\s*$)',re.I)
class H:
    def search(s,t):
        m=H3.search(t)
        if not m:return None
        class M:
            def groups(_):return (m[1],(m[2] or '').replace('"','').title(),m[3],m[4] or '0')
        return M()
def desc(d):
    m=re.match(r'\s*(1x|2x|2-|2\+|4x|4-|4\+|8\+)\s*(.*)',d,re.I)
    if not m:return prog.desc(d)
    b=m[1].lower();r=m[2];rl=r.lower()
    if 'paseo' in rl and b=='1x':b='paseo'
    g='X' if 'mixt' in rl else 'F' if re.search(r'dama|femen|mujer',rl) else 'M'
    c='sen'
    for k,v in [('sub 12','s12'),('sub 14','s14'),('sub 16','s16'),('sub 18','s18'),('sub 23','b'),('menor','men'),('junior','jun'),('cadete','s16'),('novicio','nov'),('master','mas'),('libre','lib'),('senior','sen'),('intermedi','sen'),('inicial','sen')]:
        if k in rl:c=v;break
    x=[]
    if re.search(r'ligero|liviano|\bpl\b',rl):x.append('Peso ligero')
    if 'clinker' in rl:x.append('Clinker')
    if 'intermedi' in rl:x.append('Intermedia')
    if 'inicial' in rl:x.append('Inicial')
    return b,c,g,' '.join(x)
def splitnames(s,n):
    t=s.split()
    if n<=1 or len(t)<4:return [s]
    out=[];cur=[]
    for i,w in enumerate(t):
        if cur and GN.get(norm(w),0)>=3 and GN.get(norm(cur[-1]),0)<3 and len(cur)>=2:out.append(' '.join(cur));cur=[]
        cur.append(w)
    out.append(' '.join(cur));return out
def run(f):
    ns['HEAD2']=H();ns['desc2']=desc
    old=prog.parse_pdf;prog.parse_pdf=parse_pdf
    try:ev,bad=p17.run(f)
    finally:prog.parse_pdf=old
    SE={'1x':1,'paseo':1,'2x':2,'2-':2,'2+':2,'4x':4,'4-':4,'4+':4,'8+':8}
    for e in ev:
        for x in e['cr']:
            rw=[]
            for r in x['rw']:
                r=re.sub(r'^\s*-\s*|\s*-\s*\d*\s*$','',r).strip()
                if re.match(r'^(Á|A)rbitro',r,re.I) or r.lower().startswith('suplente'):continue
                rw+= splitnames(r,SE.get(e['b'],1)) if len(x['rw'])==1 else [r]
            x['rw']=[re.sub(r'\s+',' ',r).strip(' -') for r in rw if r.strip(' -')][:SE.get(e['b'],9)]
    return ev,bad
if __name__=='__main__':
    ev,bad=run(sys.argv[1]);print(len(ev),'bad',len(bad),bad[:3])
    for e in ev[:25]:print(e['n'],e['fase'],e['b'],e['c'],e['g'],e['x'],e['m'],[(x['cl'],x['p'],x['rw'],x.get('st')) for x in e['cr']][:4])
