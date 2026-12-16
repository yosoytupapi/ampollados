import json,re,collections,unicodedata,itertools
D='/home/claude/ampollados/public/data/'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower());return ''.join(c for c in s if unicodedata.category(c)!='Mn')
def slug(s):return re.sub(r'^-|-$','',re.sub(r'[^a-z0-9]+','-',norm(s)))
RNG={'s12':(8,12),'s14':(12,14),'s16':(14,16),'s18':(16,18),'men':(14,16),'jun':(16,18),'b':(18,23),'sen':(15,75),'mas':(27,95)}
def AGE(cat,k):
    if not cat:return None
    if cat.isdigit():
        n=int(cat);return (max(12,n-3),n+6) if n<=20 else (n-15,n+25)
    return RNG.get(cat)
ix=json.load(open(D+'index.json'));AL=json.load(open(D+'alias.json'))
P={}  # id -> {n,cl,c,g,years}
for rid in ix['regatas']:
    r=json.load(open(D+rid+'.json'));y=r['d'][:4]
    for e in r['ev']:
        for x in e['cr']:
            if x.get('np'):continue
            names=list(x.get('rw',[]))+([x['cox']] if x.get('cox') else [])
            rcs=x.get('rc') or []
            for k,n in enumerate(names):
                rc=(rcs[k] if k<len(rcs) and rcs[k] else None) or x['cl'];orc=rc
                v=AL.get(rc+'|'+slug(n))
                if isinstance(v,list):rc=v[1];n=v[0]
                elif v:n=v
                i=slug(n)+'-'+rc
                d=P.setdefault(i,{'n':n,'cl':rc,'c':0,'g':set(),'y':set(),'raw':collections.Counter(),'b':[-9999,9999]})
                ar=AGE(e.get('c'),r['k'])
                if ar and not (x.get('cox') and k==len(names)-1):
                    yy=int(y);d['b'][0]=max(d['b'][0],yy-ar[1]-1);d['b'][1]=min(d['b'][1],yy-ar[0]+1)
                d['c']+=1;d['y'].add(y);d['raw'][(orc,names[k])]+=1
                if e.get('g') in ('M','F') and not (x.get('cox') and k==len(names)-1): d['g'].add(e['g'])
def bok(A,B):
    lo=max(A['b'][0],B['b'][0]);hi=min(A['b'][1],B['b'][1]);return lo<=hi
def lev(a,b):
    if abs(len(a)-len(b))>2:return 9
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        q=[i]
        for j,cb in enumerate(b,1):q.append(min(p[j]+1,q[j-1]+1,p[j-1]+(ca!=cb)))
        p=q
    return p[-1]
BLOCK=[{'lucila','lucia'},{'edgardo','eduardo'},{'roberto','norberto'},{'maria','marina'},{'ariadna','ariana'},{'rosana','roxana'},{'eric','erica'},{'amelia','amalia'},{'oliva','olivia'},{'mario','maria'},{'marta','maria'},{'juan','juana'},{'julia','julio'},{'sofia','sonia'},{'pablo','paola'},{'carla','carlos'},{'mariano','mariana'},{'daniel','daniela'},{'gabriel','gabriela'},{'luciano','luciana'},{'martin','martina'},{'lucas','lucia'},{'diego','diana'},{'silvia','silvio'},{'andrea','andres'},{'fernando','fernanda'},{'adrian','adriana'},{'franco','francisco'},{'agustin','agustina'},{'valentin','valentina'},{'emiliano','emiliana'},{'florencia','florencio'},{'joaquin','joaquina'},{'santiago','santino'},{'mateo','matias'},{'ignacio','ignacia'},{'nicolas','nicolasa'},{'tomas','tomasa'},{'paula','paulo'},{'camilo','camila'},{'lautaro','lautaro'},{'ivan','ivana'},{'leandro','leandra'},{'gonzalo','gonzala'},{'federico','federica'},{'mauro','maura'},{'bruno','bruna'},{'alejandro','alejandra'},{'cristian','cristina'},{'victor','victoria'},{'manuel','manuela'},{'javier','javiera'},{'antonio','antonia'},{'marcelo','marcela'},{'sergio','sergia'},{'claudio','claudia'},{'mariela','mariel'},{'romina','romino'},{'ramiro','ramira'},{'pedro','petra'}]
def tokok(a,b):
    if a==b:return 0
    if {a,b} in BLOCK:return 9
    if len(a)==1 or len(b)==1:return 9
    if min(len(a),len(b))<4:return 9
    d=lev(a,b);lim=1 if max(len(a),len(b))<8 else 2
    return d if d<=lim else 9
def toks(n):return [t for t in re.sub(r'[^a-z ]',' ',norm(n)).split() if t not in ('de','del','la','los','y')]
def gok(A,B):return (not A['g'] or not B['g'] or bool(A['g']&B['g'])) and bok(A,B)
def rel(A,B):
    a,b=toks(A['n']),toks(B['n'])
    if not a or not b or a==b:return 'igual' if a==b and a else None
    if ''.join(a)==''.join(b):return 'espacios'
    if sorted(a)==sorted(b):return 'orden'
    if len(a)==len(b)==1:return None
    if len(a)==len(b):
        sa,sb=sorted(a),sorted(b)
        for x,y in ((a,b),(sa,sb)):
            dd=[(p,q) for p,q in zip(x,y) if p!=q]
            if len(dd)==1 and tokok(*dd[0])<9:return 'error'
        return None
    s,l=(a,b) if len(a)<len(b) else (b,a)
    if len(s)==1:return None
    used=set()
    for t in s:
        mm=[i for i,u in enumerate(l) if i not in used and tokok(t,u)<9]
        if not mm:return None
        ex=[i for i in mm if l[i]==t];used.add((ex or mm)[0])
    # given name or surname must coincide
    if not (tokok(s[0],l[0])<9 or tokok(s[-1],l[-1])<9):return None
    return 'doble nombre'
def run():
    ids=list(P)
    byclub=collections.defaultdict(list)
    for i in ids:byclub[P[i]['cl']].append(i)
    out=[]
    # same club pairs
    for cl,L in byclub.items():
        for i,j in itertools.combinations(L,2):
            A,B=P[i],P[j]
            if not gok(A,B):continue
            r=rel(A,B)
            if r and r!='igual':out.append((r,i,j))
        # surname only
        for i in L:
            t=toks(P[i]['n'])
            if len(t)!=1 or len(t[0])<4:continue
            sok=lambda j:len(P[i]['g'])==1 and P[i]['g']==P[j]['g'] and gok(P[i],P[j]) and P[i]['b']!=[-9999,9999]
            c=[j for j in L if j!=i and len(toks(P[j]['n']))>=2 and toks(P[j]['n'])[-1]==t[0] and sok(j)]
            c2=[j for j in L if j!=i and len(toks(P[j]['n']))>=2 and t[0] in toks(P[j]['n'])[1:] and sok(j)]
            fam=[j for j in L if j!=i and len(toks(P[j]['n']))>=2 and t[0] in toks(P[j]['n'])[1:]]
            if len(fam)>1 and not c: continue
            c=c or c2
            if len(c)==1:out.append(('apellido solo',i,c[0]))
    # cross-club: by token signature
    sig=collections.defaultdict(list)
    for i in ids:
        t=toks(P[i]['n'])
        if len(t)>=2:sig[' '.join(sorted(t))].append(i)
    for k,L in sig.items():
        for i,j in itertools.combinations(L,2):
            if P[i]['cl']!=P[j]['cl'] and gok(P[i],P[j]):out.append(('otro club',i,j))
    # otro club con variantes (tipeo, orden, doble nombre): mismo apellido final, sexo conocido e igual
    sb=collections.defaultdict(list)
    for i in ids:
        t=toks(P[i]['n'])
        if len(t)>=2:
            for w in set(t[1:]):
                if len(w)>=4:sb[w].append(i)
    seen=set()
    for w,L in sb.items():
        if len(L)>60:continue
        for i,j in itertools.combinations(L,2):
            if P[i]['cl']==P[j]['cl'] or (i,j) in seen:continue
            seen.add((i,j))
            A,B=P[i],P[j]
            if not (A['g'] and B['g'] and A['g']==B['g'] and len(A['g'])==1 and bok(A,B)):continue
            if sorted(toks(A['n']))==sorted(toks(B['n'])):continue
            r=rel(A,B)
            if r and r!='igual':out.append(('otro club '+r,i,j))
    return out
if __name__=='__main__':
    out=run()
    print(len(P),collections.Counter(o[0] for o in out))
    json.dump([[r,i,j,P[i]['n'],P[i]['cl'],P[i]['c'],P[j]['n'],P[j]['cl'],P[j]['c']] for r,i,j in out],open('/home/claude/dedup/cands.json','w'),ensure_ascii=False)
