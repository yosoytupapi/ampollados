# Escudos que pasó Manuel -> public/escudos/<id>.png (fondo transparente donde el fondo es liso, 160 px)
import sys
from PIL import Image,ImageChops
U='/mnt/user-data/uploads/';D='/home/claude/ampollados/public/escudos/'
M=[('b93a7ec0','barc',None,False),('d0fb6e46','rca',(116,10,384,490),False),('3af3302c','crlm',(90,15,375,345),True),('b27e2a80','crt',None,True),
   ('49520800','crha',None,True),('c05ed455','cci',None,True),('5efbfb5d','crl',None,True),('603267b6','cnh',None,True),('b4f9d09a','cbc',None,True),('254dfa0f','csf',None,True),('1e0c20cf','prc',None,True)]
def bg_to_alpha(im,cid=''):
    # flood-fill desde los bordes: solo el fondo blanco exterior se vuelve transparente
    im=im.convert('RGBA');w,h=im.size;px=im.load()
    from collections import deque
    seen=set();q=deque([(x,y) for x in range(w) for y in (0,h-1)]+[(x,y) for y in range(h) for x in (0,w-1)])
    while q:
        x,y=q.popleft()
        if (x,y) in seen or not(0<=x<w and 0<=y<h):continue
        seen.add((x,y));r,g,b,a=px[x,y]
        if (r>215 and g>215 and b>215) or (r<40 and g<40 and b<40 and cid=='cci'):
            px[x,y]=(r,g,b,0);q.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
    return im
for f,cid,crop,white in M:
    im=Image.open(U+f+'-image.png').convert('RGB')
    if crop:im=im.crop(crop)
    im=bg_to_alpha(im,cid) if white else im.convert('RGBA')
    bb=im.getbbox();im=im.crop(bb) if bb else im
    s=max(im.size);c=Image.new('RGBA',(s,s),(0,0,0,0));c.paste(im,((s-im.width)//2,(s-im.height)//2),im)
    c.resize((160,160),Image.LANCZOS).save(D+cid+'.png',optimize=False)
    print(cid,im.size)
# Además (Wikipedia/Commons): csdba (banderín Club Suizo), cnmp (banderín CN Mar del Plata), rrc (escudo Rosario Rowing Club)
