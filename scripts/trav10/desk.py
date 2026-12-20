import cv2,numpy as np,sys,glob
for p in sorted(glob.glob('/tmp/t10/*-[0-9].png')):
    im=cv2.imread(p);g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    bw=cv2.threshold(g,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)[1]
    hl=cv2.morphologyEx(bw,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(200,1)))
    L=cv2.HoughLinesP(hl,1,np.pi/1800,300,minLineLength=800,maxLineGap=20)
    angs=[np.degrees(np.arctan2(int(l[3])-int(l[1]),int(l[2])-int(l[0]))) for l in (L.reshape(-1,4) if L is not None else [])]
    a=float(np.median(angs)) if angs else 0
    H,W=g.shape;M=cv2.getRotationMatrix2D((W/2,H/2),a,1)
    out=cv2.warpAffine(im,M,(W,H),borderValue=(255,255,255))
    cv2.imwrite(p.replace('.png','.d.png'),out);print(p,round(a,2),len(angs))
