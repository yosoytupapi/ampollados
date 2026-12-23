# Escudos desde fotos de perfil de Instagram de cada club (150 px) -> public/escudos/<id>.png
from PIL import Image,ImageDraw
from collections import deque
D='/home/claude/ampollados/public/escudos/'
def flood(im,th=225):
    im=im.convert('RGBA');w,h=im.size;px=im.load();seen=set()
    q=deque([(x,y) for x in range(w) for y in (0,h-1)]+[(x,y) for y in range(h) for x in (0,w-1)])
    while q:
        x,y=q.popleft()
        if (x,y) in seen or not(0<=x<w and 0<=y<h):continue
        seen.add((x,y));r,g,b,a=px[x,y]
        if r>th and g>th and b>th:px[x,y]=(r,g,b,0);q.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
    return im
def save(cid,im):
    bb=im.getbbox();im=im.crop(bb);s=max(im.size);c=Image.new('RGBA',(s,s),(0,0,0,0));c.paste(im,((s-im.width)//2,(s-im.height)//2),im)
    c.resize((160,160),Image.LANCZOS).save(D+cid+'.png')
U='/home/claude/esc/ig/'
for cid,f in [('cnz','cnz'),('crg','crg'),('crc','crc'),('nrc','nrc'),('cre','cre'),('crr','crr'),('crlp','crlp')]:
    save(cid,flood(Image.open(U+f+'.jpg').convert('RGB')))
# Concordia: escudo sobre foto, recorte con forma de escudo
im=Image.open(U+'crcon.jpg').convert('RGBA');m=Image.new('L',im.size,0)
ImageDraw.Draw(m).polygon([(14,0),(128,0),(128,96),(116,124),(71,149),(26,124),(14,96)],fill=255)
im.putalpha(m);save('crcon',im)
# Tigre Boat Club (cuenta equipo.tbc): fondo negro afuera del escudo
def flood_dark(im,th=45):
    im=im.convert('RGBA');w,h=im.size;px=im.load();seen=set()
    q=deque([(x,y) for x in range(w) for y in (0,h-1)]+[(x,y) for y in range(h) for x in (0,w-1)])
    while q:
        x,y=q.popleft()
        if (x,y) in seen or not(0<=x<w and 0<=y<h):continue
        seen.add((x,y));r,g,b,a=px[x,y]
        if r<th and g<th and b<th:px[x,y]=(r,g,b,0);q.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
    return im
save('tbc',flood_dark(Image.open(U+'tbc.jpg').convert('RGB')))
