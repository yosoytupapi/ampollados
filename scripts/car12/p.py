import pdfplumber,re,json
R=[]
for f,day in (('/home/claude/rcar/src/CAR2012Result-1.pdf','S'),('/home/claude/rcar/src/CAR2012Result-2.pdf','D')):
    pdf=pdfplumber.open(f)
    for pi,pg in enumerate(pdf.pages):
        for t in pg.extract_tables():
            if not t or not t[0] or t[0][0]!='HORA':continue
            hdr=t[0];cur=None
            for r in t[1:]:
                if r[1]:cur={'f':day,'pg':pi+1,'n':r[1],'b':r[2],'cat':(r[3] or '').replace('\n',' '),'cr':[]};R.append(cur)
                if cur is None:continue
                d=dict(zip(hdr,r))
                cells=[c for c in r[5:] ]
                club=r[5] if len(r)>5 else ''
                rem=[c for i,c in enumerate(r) if i>5 and (hdr[i] is None or 'REMERO' in (hdr[i] or '') or 'imonel' in (hdr[i] or ''))]
                pos=r[-1]
                if not (club or any(rem)):continue
                cur['cr'].append({'club':(club or '').replace('\n',' '),'rem':[(x or '').replace('\n',' ') for x in rem],'pos':pos,'hdr':hdr})
json.dump(R,open('raw.json','w'),ensure_ascii=False,indent=0)
print(len(R),sum(len(e['cr']) for e in R))
import collections
print(collections.Counter(tuple(e['cr'][0]['hdr']) if e['cr'] else None for e in R))
