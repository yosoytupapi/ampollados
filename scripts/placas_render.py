# Placas de Instagram de Ampollados (1080x1350). Datos de /tmp/placas.json (scrapeados de la web).
import json,re,html,sys
from playwright.sync_api import sync_playwright
D=json.load(open('/tmp/placas.json'))
LOGO=open('/home/claude/placas/logo.svg').read()
E=html.escape
CSS='''
@font-face{font-family:BC;src:url(bc700.woff);font-weight:700}
@font-face{font-family:B6;src:url(b600.woff);font-weight:600}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#0b2350;color:#fff;font-family:Inter,sans-serif;position:relative;overflow:hidden}
.top{position:absolute;left:72px;right:72px;top:56px;display:flex;align-items:center;gap:16px}
.top svg{width:64px;height:64px}
.top b{font:700 40px BC;letter-spacing:.5px}
.top span{margin-left:auto;font:600 24px B6;color:#75aadb}
.blade{position:absolute;left:0;right:0;top:150px;height:18px;background:linear-gradient(#75aadb 0 35%,#fff 35% 65%,#75aadb 65%)}
.sun{position:absolute;top:150px;left:72px;width:18px;height:18px;border-radius:50%;background:#f6b40e}
h1{position:absolute;left:72px;right:72px;top:205px;font:700 86px/0.95 BC;text-transform:none}
.sub{position:absolute;left:72px;right:72px;font:600 28px/1.3 B6;color:#c9dcf0}
.list{position:absolute;left:72px;right:72px}
.row{display:flex;align-items:center;height:70px;border-bottom:2px solid #ffffff1a;gap:22px}
.row .p{width:58px;font:700 54px BC;color:#75aadb;text-align:right}
.row.t1 .p{color:#f6b40e}
.row .n{flex:1;min-width:0}
.row .n b{display:block;font:600 31px/1.1 B6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.row .n i{font:600 20px B6;color:#9fb3cf;font-style:normal}
.row .v{font:700 58px BC;min-width:80px;text-align:right}
.row .v small{font:600 20px B6;color:#9fb3cf;display:block;text-align:right;margin-top:-6px}
.med{display:flex;gap:18px;font:700 44px BC}
.med span{min-width:62px;text-align:right}
.hdr{display:flex;justify-content:flex-end;gap:18px;font:600 20px B6;color:#9fb3cf;margin-bottom:6px;padding-right:0}
.hdr span{min-width:62px;text-align:right}
.foot{position:absolute;left:72px;right:72px;bottom:58px;display:flex;align-items:center;justify-content:space-between;font:600 26px B6}
.foot .u{background:#75aadb;color:#0b2350;padding:14px 24px;border-radius:14px;font:700 34px BC}
.note{position:absolute;left:72px;right:72px;bottom:140px;font:600 21px/1.35 B6;color:#9fb3cf}
'''
def page(body):
    return '<!doctype html><html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body><div class="top">'+LOGO+'<b>AMPOLLADOS</b><span>@ampollados.ar</span></div><div class="blade"></div><div class="sun"></div>'+body+'</body></html>'
def split(s):  # "Franco Calvo CNZ · Senior" -> (nombre, sigla)
    m=re.match(r'(.+?)\s+([A-ZÁÉÍÓÚ][A-Za-z]{1,6}|Tupá)\s+·',s)
    return (m[1],m[2]) if m else (s,'')
def placa1():
    rows=''
    for r in D['rk'][:10]:
        n,sig=split(r[1])
        rows+=f'<div class="row{" t1" if r[0]=="1" else ""}"><div class="p">{r[0]}</div><div class="n"><b>{E(n)}</b><i>{E(sig)}</i></div><div class="v">{r[2]}</div></div>'
    return page('<h1>Los más ganadores<br>del remo argentino</h1><div class="sub" style="top:395px">Oros en el circuito oficial · ranking histórico</div><div class="list" style="top:448px"><div class="hdr"><span>Oros</span></div>'+rows+'</div>'
      '<div class="foot"><span>Buscá tu nombre en</span><span class="u">ampollados.com.ar</span></div>')
def placa2():
    rows='<div class="hdr"><span>Oro</span><span>Plata</span><span>Bronce</span></div>'
    for r in D['car'][:10]:
        m=re.match(r'(.+?)\s+([A-Z]{2,6})\s+·',r[1]);n,sig=(m[1],m[2]) if m else (r[1],'')
        rows+=f'<div class="row{" t1" if r[0]=="1" else ""}"><div class="p">{r[0]}</div><div class="n"><b>{E(n)}</b><i>{E(sig)}</i></div><div class="med"><span style="color:#f6b40e">{r[2]}</span><span style="color:#d9e2ee">{r[3]}</span><span style="color:#d9935b">{r[4]}</span></div></div>'
    return page('<h1>Medallero histórico<br>del Campeonato Argentino</h1><div class="sub" style="top:395px">Finales A · 2013 a 2026 · solo botes argentinos</div><div class="list" style="top:448px">'+rows+'</div>'
      '<div class="foot"><span>Mirá el de tu club en</span><span class="u">ampollados.com.ar</span></div>')
def placa3():
    items=[('Campeonato Argentino 2017','solo tenemos el sábado, en imágenes'),('Campeonatos Argentinos 2010 a 2012 y 2015','todavía sin resultados completos'),('Regatas de 2014 para atrás','oficiales, promocionales y travesías'),('Fotos de planillas y escaneos','de cualquier año y cualquier club')]
    lis=''.join(f'<div class="row" style="height:118px"><div class="p" style="font-size:44px">●</div><div class="n"><b style="white-space:normal">{E(a)}</b><i>{E(b)}</i></div></div>' for a,b in items)
    return page('<h1>Ayudanos a completar<br>la historia del remo</h1><div class="sub" style="top:395px">Ampollados junta los resultados de todas las regatas argentinas. Nos faltan, entre otras:</div><div class="list" style="top:520px">'+lis+'</div>'
      '<div class="note">¿Tenés una planilla, un PDF o una foto de resultados? Mandanos un mensaje por Instagram o escribinos a contacto@ampollados.com.ar</div>'
      '<div class="foot"><span>Colaborá en</span><span class="u">ampollados.com.ar</span></div>')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,f in enumerate([placa1,placa2,placa3],1):
        open(f'/home/claude/placas/p{i}.html','w').write(f())
        pg.goto(f'file:///home/claude/placas/p{i}.html');pg.wait_for_timeout(400)
        pg.screenshot(path=f'/home/claude/placas/ampollados-placa-{i}.png')
print('ok')
