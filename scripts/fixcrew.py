# Arregla botes con más nombres que asientos: repetidos, timonel marcado con "T", timonel cargado como remero
import json,glob,re,sys
SEATS={'1x':1,'paseo':1,'2x':2,'2-':2,'2+':2,'4x':4,'4-':4,'4+':4,'4x+':4,'8+':8,'8x+':8}
COX={'2+','4+','4x+','8+','8x+'}
def strip(n):
    n=re.sub(r'\s*-\s*[MF]\.?$','',n);n=re.sub(r'\s+[MF]$','',n)
    return n.strip()
tot={'rep':0,'tim':0,'cox':0,'marca':0}
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/','/home/claude/rcar/out/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','alias.json','moved.json')):continue
        d=json.load(open(f));ch=False;trav=d.get('k')=='Travesía'
        for e in d.get('ev',[]):
            s=SEATS.get(e.get('b'))
            for x in e.get('cr',[]):
                rw=x.get('rw',[]);rc=x.get('rc')
                new=[];nrc=[]
                for k,n in enumerate(rw):
                    m=strip(n)
                    if m!=n:tot['marca']+=1;ch=True
                    if m in new:tot['rep']+=1;ch=True;continue
                    if re.match(r'^T\.?\s+[A-ZÁÉÍÓÚÑ]',m) and not trav and not x.get('cox') and (e.get('b') in COX or e.get('c') in('s12','s14')):
                        x['cox']=m[2:].strip();tot['tim']+=1;ch=True;continue
                    new.append(m)
                    if rc and k<len(rc):nrc.append(rc[k])
                if s and not trav and len(new)==s+1 and not x.get('cox') and e.get('b') not in('1x','paseo') and e.get('c') in('s12','s14'):
                    x['cox']=new.pop();nrc=nrc[:len(new)];tot['cox']+=1;ch=True
                x['rw']=new
                if rc:x['rc']=nrc
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('botes',tot)
