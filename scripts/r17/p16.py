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
H3=re.compile(r'Prueba\s*(?:Nro\.?|N[º°])?\s*(\d+)\s*((?:Serie|Final|Repechaje)\s*"?[A-Z0-9]?"?(?:\s+\d+(?![\d:]))?)?\s*(?:(?:HORA:?\s*)?\d{1,2}:\d{2}\s+)?((?:1x|2x|2-|2\+|4x|4-|4\+|8\+).+?)(?:\s+(\d{3,4})\s*(?:mts?|m)?\b|\s*$)',re.I)
H4=re.compile(r'Prueba\s*(?:Nro\.?|N[º°])?\s*(\d+)\s*((?:Serie|Final|Semifinal|Repechaje)\s*"?[A-Z0-9]?"?(?:\s+\d+(?![\d:]))?)?\s*((?:[A-Za-zÁÉÍÓÚáéíóú]+\s+){0,2}?)(?:HORA:?\s*)?\d{1,2}:\s?\d{2}\s+(?:CAT\.?\s*\w+\s+)?([A-Z]*?\d*(?:MIXTO|[MWX])(?:1x|2x|2-|2\+|4x|4-|4\+|8\+)[A-Z]?)(?=\s|\().*?(\d[\d.]*)\s*metros',re.I)
class H:
    def search(s,t):
        m=H4.search(t)
        if m:
            class M4:
                def groups(_):return (m[1],(m[2] or '').replace('"','').title(),'CODE:'+m[4]+'|'+(m[3] or '').strip(),str(int(m[5].replace('.',''))) if m[5].replace('.','').isdigit() else '0')
            return M4()
        m=H3.search(t)
        if not m:return None
        class M:
            def groups(_):return (m[1],(m[2] or '').replace('"','').title(),m[3],m[4] or '0')
        return M()
CC=[('SUB12','s12'),('SUB14','s14'),('SUB16','s16'),('SUB18','s18'),('SUB23','b'),('MEN','men'),('JUN','jun'),('CAD','s16'),('NOV','nov'),('MAS','mas'),('LIB','lib'),('SEN','sen'),('INT','sen'),('INI','sen'),('PRE','sen'),('B','b'),('S','sen'),('A','sen'),('ADP','sen')]
def desc(d):
    if d.startswith('CODE:'):
        c0,_,extra=d[5:].partition('|');m=re.match(r'([A-Z]*?\d*)(MIXTO|[MWX])(1x|2x|2-|2\+|4x|4-|4\+|8\+)([A-Z]?)$',c0,re.I)
        if m:
            pre,gg,b,suf=m.groups();b=b.lower();pre=pre.upper();suf=suf.upper()
            c=next((v for k,v in CC if pre.startswith(k)),'sen')
            x=[]
            if pre.startswith('INT'):x.append('Intermedia')
            if pre.startswith('INI'):x.append('Inicial')
            if suf=='C':x.append('Clinker')
            if suf=='L':x.append('Peso ligero')
            if suf=='P' and b=='1x':b='paseo'
            elif suf=='P':x.append('Paseo')
            if extra and extra.lower() not in ('hora',):x.insert(0,extra.title())
            if 'univers' in extra.lower():c='sen'
            return b,c,{'M':'M','W':'F','X':'X','MIXTO':'X'}[gg.upper()],' '.join(x)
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
                r=re.sub(r'\s*-\s*Art\b.*$','',r,flags=re.I)
                if re.search(r'\bTimonel\b',r,re.I):
                    x['cox']=re.sub(r'\s*-?\s*[MF]?\s*Timonel.*$','',r,flags=re.I).strip(' -');continue
                r=re.sub(r'\s*-\s*[MF]?\s*\d*\s*$','',r).strip()
                r=re.sub(r'^\s*-\s*','',r).strip()
                if re.match(r'^(Á|A)rbitro',r,re.I) or r.lower().startswith('suplente'):continue
                rw+= splitnames(r,SE.get(e['b'],1)) if len(x['rw'])==1 else [r]
            x['rw']=[re.sub(r'\s+',' ',r).strip(' -') for r in rw if r.strip(' -')][:SE.get(e['b'],9)]
    return ev,bad
if __name__=='__main__':
    ev,bad=run(sys.argv[1]);print(len(ev),'bad',len(bad),bad[:3])
    for e in ev[:25]:print(e['n'],e['fase'],e['b'],e['c'],e['g'],e['x'],e['m'],[(x['cl'],x['p'],x['rw'],x.get('st')) for x in e['cr']][:4])
