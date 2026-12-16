# OCR de tablas en imagen: detecta líneas de la grilla, las borra y arma filas/columnas
import cv2,numpy as np,subprocess,sys,io,csv,collections
def table(path,scale=1.0):
    im=cv2.imread(path);g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    if scale!=1:g=cv2.resize(g,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    bw=cv2.adaptiveThreshold(255-g,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,15,-2)
    H,W=g.shape
    hl=cv2.morphologyEx(bw,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(W//30,1)))
    vl=cv2.morphologyEx(bw,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(1,H//40)))
    clean=g.copy();clean[(hl>0)|(vl>0)]=255
    # columnas: x de líneas verticales
    vx=np.where(vl.sum(axis=0)>H*0.15*255)[0]
    cols=[];
    for x in vx:
        if not cols or x-cols[-1][-1]>3:cols.append([x])
        else:cols[-1].append(x)
    cx=[int(np.mean(c)) for c in cols]
    hy=np.where(hl.sum(axis=1)>W*0.3*255)[0]
    rows=[]
    for y in hy:
        if not rows or y-rows[-1][-1]>3:rows.append([y])
        else:rows[-1].append(y)
    ry=[int(np.mean(r)) for r in rows]
    cv2.imwrite('/tmp/_clean.png',clean)
    out=subprocess.run(['tesseract','/tmp/_clean.png','-','-l','spa','--psm','6','tsv'],capture_output=True,text=True).stdout
    R=list(csv.DictReader(io.StringIO(out),delimiter='\t',quoting=csv.QUOTE_NONE))
    cells=collections.defaultdict(list)
    for w in R:
        if not w.get('text') or not w['text'].strip() or w['conf']=='-1':continue
        x=int(w['left'])+int(w['width'])//2;y=int(w['top'])+int(w['height'])//2
        ci=sum(1 for c in cx if c<x);ri=sum(1 for r in ry if r<y)
        cells[(ri,ci)].append((int(w['left']),w['text']))
    table=[]
    for ri in range(len(ry)+1):
        row=[' '.join(t for _,t in sorted(cells.get((ri,ci),[]))) for ci in range(len(cx)+1)]
        if any(row):table.append(row)
    return table
if __name__=='__main__':
    t=table(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else 1.0)
    for r in t[:15]:print(r)
    print(len(t))
