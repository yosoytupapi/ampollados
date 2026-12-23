# Escudos v2: todos desde los originales, fondo afuera, sin halos, recorte parejo, 256 px
from PIL import Image,ImageDraw,ImageFilter
from collections import deque
U='/mnt/user-data/uploads/';G='/home/claude/esc/';D='/home/claude/ampollados/public/escudos/'
def flood(im,test):
    im=im.convert('RGBA');w,h=im.size;px=im.load();seen=bytearray(w*h)
    q=deque([(x,y) for x in range(w) for y in (0,h-1)]+[(x,y) for y in range(h) for x in (0,w-1)])
    while q:
        x,y=q.popleft()
        if not(0<=x<w and 0<=y<h) or seen[y*w+x]:continue
        seen[y*w+x]=1;r,g,b,a=px[x,y]
        if a==0 or test(r,g,b):px[x,y]=(r,g,b,0);q.extend([(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
    return im
white=lambda r,g,b:r>205 and g>205 and b>205
dark=lambda r,g,b:r<50 and g<50 and b<50
def near(c,t=48):return lambda r,g,b:abs(r-c[0])+abs(g-c[1])+abs(b-c[2])<t
gray=lambda r,g,b:max(r,g,b)-min(r,g,b)<22 and r<175
def defringe(im,test):
    # saca 2 pasadas de píxeles del borde que todavía se parecen al fondo (halo)
    for _ in range(2):
        px=im.load();w,h=im.size;kill=[]
        for y in range(h):
            for x in range(w):
                r,g,b,a=px[x,y]
                if a and test(r,g,b) and any(0<=x+dx<w and 0<=y+dy<h and px[x+dx,y+dy][3]==0 for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):kill.append((x,y))
        for x,y in kill:r,g,b,a=px[x,y];px[x,y]=(r,g,b,0)
    return im
def soften(im):
    a=im.getchannel('A').filter(ImageFilter.GaussianBlur(0.6));im.putalpha(a);return im
def save(cid,im,pad=.03):
    bb=im.getchannel('A').point(lambda v:255 if v>24 else 0).getbbox();im=im.crop(bb)
    s=int(max(im.size)*(1+2*pad));c=Image.new('RGBA',(s,s),(0,0,0,0));c.paste(im,((s-im.width)//2,(s-im.height)//2),im)
    c.resize((256,256),Image.LANCZOS).save(D+cid+'.png')
def up(im,f=2):return im.resize((im.width*f,im.height*f),Image.LANCZOS)
J=[]
def job(cid,path,test,crop=None,scale=1,poly=None):J.append((cid,path,test,crop,scale,poly))
# los que pasó Manuel
job('barc',U+'b93a7ec0-image.png',near((40,50,112),70))
job('rca',U+'d0fb6e46-image.png',lambda r,g,b:max(r,g,b)-min(r,g,b)<22 and 14<=r<175)
job('crlm',U+'3af3302c-image.png',white,crop=(90,15,375,345))
for cid,f in [('crt','b27e2a80'),('crha','49520800'),('cci','c05ed455'),('crl','5efbfb5d'),('cnh','603267b6'),('cbc','b4f9d09a'),('csf','254dfa0f'),('prc','1e0c20cf')]:
    job(cid,U+f+'-image.png',(lambda r,g,b:white(r,g,b) or dark(r,g,b)) if cid=='cci' else white,scale=3 if cid in('cci','crl','cnh','cbc') else 1)
# Wikipedia
job('csdba',G+'wiki/csdba.png',white);job('cnmp',G+'wiki/cnmp.png',white);job('rrc',G+'wiki/rrc.jpg',white,scale=2)
# Instagram (150 px: se agrandan antes de limpiar)
for cid in ['cnz','crg','crc','nrc','cre','crr','crlp']:job(cid,G+'ig/'+cid+'.jpg',white,scale=3)
job('tbc',G+'ig/tbc.jpg',dark,scale=3)
job('crcon',G+'ig/crcon.jpg',None,scale=3,poly=[(14,0),(128,0),(128,96),(116,124),(71,149),(26,124),(14,96)])
def rca_top(im):
    px=im.load()
    for y in range(0,70):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if (r+g+b<60 and (y<14 or x<165 or x>285)) or (r+g+b<24 and y<66):px[x,y]=(r,g,b,0)
    return im
for cid,path,test,crop,scale,poly in J:
    im=Image.open(path).convert('RGB')
    if crop:im=im.crop(crop)
    if scale>1:im=up(im,scale)
    if poly:
        im=im.convert('RGBA');m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([(x*scale,y*scale) for x,y in poly],fill=255);im.putalpha(m)
    else:
        im=flood(im,test)
        if cid=='rca':im=rca_top(im)
        im=defringe(im,test)
    save(cid,soften(im))
    print(cid,end=' ')
