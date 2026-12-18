# Limpia caracteres basura en nombres (º ° "Promedio =") en todos los archivos de regatas
import json,glob,re
HOMO=str.maketrans({'а':'a','е':'e','о':'o','с':'c','р':'p','х':'x','л':'','Ä':'Á','ä':'á'})
JUNK=re.compile(r'\b(Puesto:?|Árbitro:?|Arbitro:?|Copa:|Inicial|Preoficial|Masculino|Femenino)(?=\s|$)',re.I)
def c(n):
    n=n.translate(HOMO);n=JUNK.sub('',n)
    n=re.sub(r'[º°]','',n);n=re.sub(r'\bPromedio\s*=?\s*','',n,flags=re.I);n=n.replace('=','').replace('/',' ');n=re.sub(r'\bCateg\.?\s*\w\b','',n,flags=re.I)
    return re.sub(r'\s+',' ',n).strip()
k=0
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','alias.json','moved.json')):continue
        d=json.load(open(f));ch=False
        for e in d.get('ev',[]):
            for x in e.get('cr',[]):
                rw=[c(n) for n in x.get('rw',[])]
                if rw!=x.get('rw',[]):x['rw']=rw;ch=True;k+=1
                if x.get('cox') and c(x['cox'])!=x['cox']:x['cox']=c(x['cox']);ch=True;k+=1
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('limpiados',k)
