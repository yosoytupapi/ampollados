import json,glob,re
ST={'largó':'No largó','largo':'No largó','abandonó':'Abandonó','descalificado':'Descalificado'}
JUNK=re.compile(r'(?i)^(s/)?c(\s+(no\s+larg[oó]|abandon[oó]|descalificado))?$')
CODES={'crab','crha','cre','crt','cra','tbc','barc','rca','cci','crlm','cnh','csf','nrc','pnbe'}
CLN=sorted({v['n'] for v in json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes'].values() if v.get('n') and len(v['n'])>8},key=len,reverse=True)
def fix(n):
    for c in CLN:
        if c in n:n=n.replace(c,' ')
    st=None
    m=re.search(r'(?i)\b(no larg[oó]|abandon[oó]|descalif\w*)(\s+s\b)?',n)
    if m: st=m[1];n=n.replace(m[0],' ')
    n=re.sub(r'(?i)p+[áa]gina\b.*?(\(v\d\)|Resultados|de\s+\d{4}|de\b)(?=\s+[A-ZÁÉÍÓÚÑ])',' ',n)
    n=re.sub(r'(?i)p+[áa]gina\s+\d*\s*de\s*\d*',' ',n)
    n=re.sub(r'(?i)handicap\s*\+?\s*\d*"?',' ',n)
    n=re.sub(r'\([a-z]+\d+\)',' ',n)
    n=re.sub(r'([A-Za-záéíóúñ])\d+\b',r'\1',n)
    n=re.sub(r'\*+',' ',n)
    n=re.sub(r'\b\d{1,2}:\d{2}(:\d{2})?\b',' ',n)
    n=re.sub(r'\b\d+([.,]\d+)?"?',' ',n).replace('"',' ')
    n=re.sub(r'(?i)pesaje:.*?hs\.?',' ',n);n=re.sub(r'(?i)categ\.\s*\w\s*seg\.',' ',n);n=re.sub(r'\(cid:\s*\d*\)',' ',n).replace('Natal!','Natali').replace('Germаn','Germán')
    n=re.sub(r'(?i)programa de pruebas \w+',' ',n);n=re.sub(r'(?i)\bno finaliz[oó]\b',' ',n);n=re.sub(r'\(\w*|\)',' ',n);n=re.sub(r'\bDsc Art\b',' ',n)
    n=re.sub(r'(?i)\bno corri[oó]\b',' ',n);n=re.sub(r'\bResultados\b',' ',n);n=n.replace(';',' ').replace("Crl'a",' ')
    if len(n.split())>=6 and 'Regata' in n: n=re.sub(r'Regata\b.*\bde\b',' ',n)
    n=re.sub(r'\bAgus n\b','Agustín',n)
    n=n.replace('Adriлаn','Adrián').replace('M.Clara','María Clara')
    t=[w for w in n.split() if w.lower() not in CODES]
    if len(t)>=3: t=[w for w in t if w not in ('s','S')]
    t=[w for k,w in enumerate(t) if k==0 or w.lower()!=t[k-1].lower()]
    return ' '.join(t),st
tot=0
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','alias.json','meta.json')):continue
        d=json.load(open(f));ch=False
        if not isinstance(d,dict) or 'ev' not in d:continue
        for e in d['ev']:
            for x in e['cr']:
                new=[];st=None
                for r in x.get('rw',[]):
                    if JUNK.match(r.strip()):
                        m=re.search(r'(?i)(larg|abandon|descalif)',r)
                        if m: st={'larg':'No largó','abandon':'Abandonó','descalif':'Descalificado'}[m[1].lower()]
                        ch=True;tot+=1;continue
                    if re.match(r'^\d+$',r.strip()):ch=True;tot+=1;continue
                    r2,s2=fix(r)
                    if r2!=r:ch=True;tot+=1
                    st=st or s2
                    if r2:new.append(r2)
                if new!=x.get('rw',[]):x['rw']=new or ['(sin datos)']
                if x.get('cox') and JUNK.match(x['cox'].strip()):x.pop('cox');ch=True
                elif x.get('cox'):
                    c2,s2=fix(x['cox'])
                    if c2!=x['cox']:x['cox']=c2;ch=True;tot+=1
                if st and not x.get('p') and not x.get('st'):x['st']=ST.get(st.lower().split()[-1].replace('larg','largó'),st) if False else ('No largó' if 'larg' in st.lower() else 'Abandonó' if 'abandon' in st.lower() else 'Descalificado');ch=True
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('nombres corregidos',tot)
