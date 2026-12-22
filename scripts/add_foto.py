#!/usr/bin/env python3
"""Agrega, reemplaza o saca la foto de un perfil.
Uso:  python3 scripts/add_foto.py ID_REMERO foto.jpg [x y lado]   (recorte opcional en px)
      python3 scripts/add_foto.py ID_REMERO --sacar
Solo con pedido del remero (o de su padre/madre/club si es menor)."""
import sys,re,os,time,json
from PIL import Image,ImageOps
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));H=R+'/public/index.html'
rid=sys.argv[1];s=open(H).read()
m=re.search(r'const FOTOS=(\{.*?\});',s);F=json.loads(m.group(1).replace("'",'"') or '{}')
dst=R+'/public/fotos/'+rid+'.jpg'
if sys.argv[2]=='--sacar':
    F.pop(rid,None)
    if os.path.exists(dst):os.remove(dst)
else:
    im=ImageOps.exif_transpose(Image.open(sys.argv[2])).convert('RGB')
    if len(sys.argv)>=6:x,y,l=map(int,sys.argv[3:6]);im=im.crop((x,y,x+l,y+l))
    else:
        l=min(im.size);x=(im.width-l)//2;y=max(0,(im.height-l)//4) if im.height>im.width else 0;im=im.crop((x,y,x+l,y+l))
    im.resize((400,400),Image.LANCZOS).save(dst,'JPEG',quality=82,progressive=True)
    F[rid]=int(time.time())
s=s.replace(m.group(0),'const FOTOS='+json.dumps(F,separators=(',',':'))+';',1);open(H,'w').write(s)
print('fotos:',len(F))
