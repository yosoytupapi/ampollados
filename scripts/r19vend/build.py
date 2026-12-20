import json
def rd(fn,ev):
    cur=None
    for ln in open(fn):
        ln=ln.rstrip('\n')
        if not ln:continue
        if ln[0]=='#':
            p=ln[1:].split('|')
            cur={'n':len(ev)+1,'b':p[1],'c':p[2],'g':p[3],'x':p[4],'fase':p[5],'m':1000,'cr':[]};ev.append(cur);continue
        p=ln.split('|');cr={'cl':p[0],'p':int(p[1]),'rw':p[2].split(';')}
        if len(p)>3 and p[3]:
            cx,_,rc=p[3].partition(';')
            if cx:cr['cox']=cx
            if rc:cr['rc']=rc.split(',')
        cur['cr'].append(cr)
ev=[];rd('tr.txt',ev);rd('tr2.txt',ev)
out={'id':'regata-vendimia-2019','n':'Regata Internacional de la Vendimia','d':'2019-03-09','d2':'2019-03-10','p':'Lago del Parque Gral. San Martín, Mendoza','k':'Oficial AARA','org':'Club Mendoza de Regatas','fuente':'Remo de Primera (resultadosregatas.blogspot.com): resultados del Encuentro Máster y Menores (sábado) y de las Finales (domingo), Club Mendoza de Regatas','ev':ev}
json.dump(out,open('/home/claude/rcar/out/regata-vendimia-2019.json','w'),ensure_ascii=False)
print(len(ev),sum(len(e['cr']) for e in ev))
