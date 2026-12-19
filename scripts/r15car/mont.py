import json,sys
from PIL import Image,ImageDraw
d=json.load(open('raw15.json'))
def mont(keys,out):
    xs=[];
    for k in keys:
        for x in d[k]:xs.append((k,x))
    r0=min(x['row'] for k,x in xs)
    W=1100;H=max((x['row']-r0)*22+x['ro']//9525+80 for k,x in xs)+40
    im=Image.new('RGB',(W,H),'white');dr=ImageDraw.Draw(im)
    for k,x in xs:
        tag='s' if k.split('|')[0] and int(k.split('|')[0])<=42 else 'd'
        p=Image.open(('/tmp/c15/xs' if tag=='s' else '/tmp/c15/xd')+'/xl/media/'+x['img'])
        px=x['col']*150+x['co']//9525;py=(x['row']-r0)*22+x['ro']//9525+20
        im.paste(p,(px,py));dr.text((px,py-12),f"{k[:12]} p{x['pl']}",fill='red')
    im.save(out)
mont(sys.argv[2:],sys.argv[1])
