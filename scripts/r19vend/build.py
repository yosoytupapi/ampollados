import json
ev=[];cur=None;n=0
for ln in open('tr.txt'):
    ln=ln.rstrip('\n')
    if not ln:continue
    if ln[0]=='#':
        p=ln[1:].split('|');n+=1
        cur={'n':n,'b':p[1],'c':p[2],'g':p[3],'x':p[4],'fase':p[5],'m':1000,'cr':[]};ev.append(cur);continue
    p=ln.split('|');cr={'cl':p[0],'p':int(p[1]),'rw':p[2].split(';')}
    if len(p)>3 and p[3]:cr['cox']=p[3]
    cur['cr'].append(cr)
out={'id':'regata-vendimia-2019','n':'Regata Internacional de la Vendimia','d':'2019-03-09','p':'Lago del Parque Gral. San Martín, Mendoza','k':'Oficial AARA','org':'Club Mendoza de Regatas','fuente':'Remo de Primera (resultadosregatas.blogspot.com): programa y resultados del Encuentro Máster y Menores, Club Mendoza de Regatas','ev':ev}
json.dump(out,open('/home/claude/rcar/out/regata-vendimia-2019.json','w'),ensure_ascii=False)
print(len(ev),sum(len(e['cr']) for e in ev))
