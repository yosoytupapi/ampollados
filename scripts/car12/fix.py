import json,re,unicodedata,sys
R=json.load(open('raw.json'))
def nz(s):return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
def names(cells):
    out=[]
    for c in cells:
        for p in re.split(r'\s*[‐–-]\s+|\s+[‐–-]\s*',c):
            p=re.sub(r'^\s*\d+\s*[.)]\s*','',p).strip()
            if not p or re.fullmatch(r'[\d.,()]+',p):continue
            p=re.sub(r'\s+',' ',p).strip(' .').replace('Blankenhor n','Blankenhorn')
            if p.isupper() or p.islower():p=' '.join(w.capitalize() for w in p.split())
            else:p=' '.join(w.capitalize() if w.isupper() and len(w)>2 else w for w in p.split())
            out.append(p)
    return out
D='/home/claude/ampollados/public/data/campeonato-argentino-2012.json'
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else D))
S={'1x':1,'2x':2,'2-':2,'4x':4,'4-':4,'4+':4,'8+':8}
ch=0
for e in d['ev']:
    for x in e['cr']:
        if len(x['rw'])==S.get(e['b'],0):continue
        cands=[]
        for r in R:
            if r['n']!=str(e['n']) and not (e['n']==23 and r['n']=='62'):continue
            for c in r['cr']:
                if str(c['pos']).strip()==str(x['p'] or '').strip() or (x['p'] is None and not str(c['pos']).strip().isdigit()):
                    nm=names(c['rem'])
                    cands.append((c,nm,r['cat']))
        # pick cand sharing most name tokens
        def score(t):
            a=set(nz(w) for n in x['rw'] for w in n.split());b=set(nz(w) for n in t[1] for w in n.split());return len(a&b)
        cands.sort(key=score,reverse=True)
        if cands and score(cands[0])>0:
            c,nm,cat=cands[0];k=S[e['b']]
            cox=None
            tims=[n for n in nm if n.lower().startswith('tim')]
            nm=[n for n in nm if not n.lower().startswith('tim')]
            if tims:cox=re.sub(r'^[Tt]im\.?\s*','',tims[0])
            elif e['b'].endswith('+') and len(nm)>k:cox=nm[k]
            print(e['n'],e['b'],x['cl'],x['p'],x['rw'],'->',nm[:k],cox,'|',c['club'],cat)
            x['rw']=nm[:k];ch+=1
            if cox:x['cox']=cox
            x.pop('rc',None)
        else:print('NOFIX',e['n'],e['b'],x['cl'],x['p'],x['rw'])
for e in d['ev']:
    e['cr']=[x for x in e['cr'] if x['rw'] and not (e['n']==12 and x['cl']=='crc' and x['p']==4)]
json.dump(d,open('fixed.json','w'),ensure_ascii=False,separators=(',',':'))
print('cambios',ch)
