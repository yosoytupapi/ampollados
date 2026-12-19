import json,re,unicodedata
d=json.load(open('raw15.json'))
def ev_meta(key):
    n,rest=key.split('|',1);n=int(n);r=rest.strip()
    code=r.split()[-1] if r.split() else ''
    cats=''
    m=re.search(r'Categor[ií]a\s+([A-G](?:\s*(?:,|y)\s*[A-G])*)',r,re.I)
    if m:cats='+'.join(re.findall(r'[A-G]',m.group(1)))
    return n,code,cats,r
def nm(s):
    s=s.replace('lgnacio','Ignacio').replace('Clvetta','Civetta')
    return re.sub(r'\s+',' ',s).strip()
OUT=[]
for key,imgs in d.items():
    n,code,cats,raw=ev_meta(key)
    groups={}
    for x in sorted(imgs,key=lambda x:(x['row'],x['ro'],x['col'])):
        g=x['pl'] if x['pl'] is not None else 'c%d'%x['col']
        groups.setdefault(g,[]).append(x)
    crews=[]
    for g,xs in groups.items():
        # split by column clusters if same place has images far apart
        txt='\n'.join(x['txt'] for x in sorted(xs,key=lambda x:(x['row'],x['ro'])))
        club=None;rw=[];cox=None
        for ln in txt.split('\n'):
            ln=ln.strip()
            if not ln or re.match(r'^(m?M\s*:|DNI|Mo$|Nt)',ln):continue
            m=re.match(r'^(T|\d+)\s*[.,:-]\s*(.+?)\s*[-–]\s*\d+\s*$',ln)
            if m:
                if m.group(1)=='T':cox=nm(m.group(2))
                else:rw.append(nm(m.group(2)))
                continue
            if club is None:club=ln
            elif not rw: club+=' '+ln
        crews.append({'club':club,'p':g if isinstance(g,int) else None,'rw':rw,'cox':cox,'cols':[x['col'] for x in xs]})
    OUT.append({'n':n,'code':code,'cats':cats,'raw':raw,'cr':crews})
OUT.sort(key=lambda e:(e['n'],e['raw']))
json.dump(OUT,open('ev15.json','w'),ensure_ascii=False,indent=1)
for e in OUT:
    print('#',e['n'],e['code'],e['cats'])
    for c in e['cr']:print('   ',c['p'],c['club'],'|',';'.join(c['rw']),'|',c['cox'],c['cols'])
