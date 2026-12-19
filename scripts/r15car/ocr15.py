import re,json,subprocess,xlrd,sys,os
from PIL import Image
def run(xls,xdir,tag):
    s=xlrd.open_workbook(xls).sheet_by_index(0)
    H=[];P={}
    for r in range(s.nrows):
        vals=[(c,str(s.cell_value(r,c)).strip()) for c in range(s.ncols)]
        for c,v in vals:
            m=re.match(r'Pr[a-z]*\s*(\d+)',v)
            if m:
                code=[w for cc,w in vals if w and cc>c][0] if [w for cc,w in vals if w and cc>c] else ''
                H.append((r,int(m.group(1)),code.strip()))
            m2=re.match(r'([1-6])\s*°',v)
            if m2:P.setdefault(r,[]).append((c,int(m2.group(1))))
    d=open(xdir+'/xl/drawings/drawing1.xml').read()
    rel=dict(re.findall(r'Id="(rId\d+)"[^>]*Target="../media/([^"]+)"',open(xdir+'/xl/drawings/_rels/drawing1.xml.rels').read()))
    A=re.findall(r'<xdr:from><xdr:col>(\d+)</xdr:col><xdr:colOff>(\d+)</xdr:colOff><xdr:row>(\d+)</xdr:row><xdr:rowOff>(\d+)</xdr:rowOff>.*?r:embed="(rId\d+)"',d,re.S)
    EV={}
    for col,co,row,ro,rid in A:
        col,row=int(col),int(row)
        hs=[h for h in H if h[0]<=row]
        if not hs:continue
        h=hs[-1];nxt=[x[0] for x in H if x[0]>h[0]];end=nxt[0] if nxt else 10**6
        prow=[r for r in P if h[0]<r<end]
        pl=None
        if prow:
            cells=P[prow[0]]
            b=min(cells,key=lambda x:abs(x[0]-col)) if cells else None
            pl=b[1] if b and abs(b[0]-col)<=1 else None
            # tolerance: image col must be near
        img=xdir+'/xl/media/'+rel[rid]
        big='/tmp/c15/ocr_'+tag+rel[rid]
        if not os.path.exists(big+'.txt'):
            im=Image.open(img).convert('L');im=im.resize((im.width*4,im.height*4),Image.LANCZOS);im.save(big)
            t=subprocess.run(['tesseract',big,'-','--psm','6','-l','spa'],capture_output=True,text=True).stdout
            open(big+'.txt','w').write(t)
        t=open(big+'.txt').read()
        EV.setdefault((h[1],h[2]),[]).append({'col':col,'co':int(co),'row':row,'ro':int(ro),'pl':pl,'txt':t,'img':rel[rid]})
    return EV
out={}
for xls,xd,tag in (('/tmp/c15/sab.xls','/tmp/c15/xs','s'),('/tmp/c15/dom.xls','/tmp/c15/xd','d')):
    for k,v in run(xls,xd,tag).items():out['%d|%s'%k]=v
json.dump(out,open('raw15.json','w'),ensure_ascii=False,indent=0)
print(len(out))
