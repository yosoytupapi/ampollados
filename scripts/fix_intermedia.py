# Marca las pruebas "Intermedia" del Campeonato Argentino (no son títulos de campeón argentino)
import json,re,subprocess,sys,glob
sys.path.insert(0,'/home/claude/r25/py')
N={}
for y,f in [(2016,'/home/claude/rcar/src/Resultados CAR2016.pdf'),(2022,'/home/claude/rcar/src/CAR-2022-RESULTADOS.pdf'),(2024,'/home/claude/r24/src/CAR 2024-RESULTADOS.pdf'),(2025,'/home/claude/r25/src/CAR 2025-RESULTADOS.pdf')]:
    t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    N[y]={int(m[1]) for m in re.finditer(r'Prueba\s*(?:Nro\.?|#)\s*(\d+)[^\n]*Intermedia',t,re.I)}
try:
    import ocrweb
    for y in (2019,2021,2023):
        raw=ocrweb.parse(sorted(glob.glob(f'/home/claude/rcar/img{y}/t-*')))
        N[y]={int(r['n']) for r in raw if 'ntermed' in r['desc']}
except Exception as ex:print('ocr',ex)
n=0
for base in ['/home/claude/ampollados/public/data/','/home/claude/paladas/data/','/home/claude/rcar/out/']:
    for y,s in N.items():
        p=f'{base}campeonato-argentino-{y}.json'
        try:d=json.load(open(p))
        except FileNotFoundError:continue
        ch=False
        for e in d['ev']:
            if e['n'] in s and e.get('x')!='Intermedia':e['x']='Intermedia';ch=True;n+=1
        if ch:json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'))
print({y:sorted(s) for y,s in N.items()},'pruebas marcadas',n)
