import sys,json,re,collections
sys.path.insert(0,'/home/claude/tvx');import px,pp
from oldtrav import GN,norm,nice
X='/home/claude/rar_ek/x/';O='/home/claude/rcar/out/'
SRC='Planillas oficiales de resultados del circuito de travesías, aportadas por Enrique Krupnik'
EXTRA={'CHA':'crha','CNAVAL':'cn','CRCU':'cru','CRSALTO':'salto','CPNSC':'cpnsc','CCH':'cch','CRET':'cret','CRCH':'crch','CNSE':'cnse','ALB':'albc','MSF':'msf'}
NEWC={'cpnsc':'CPNSC','cch':'CCH','cret':'CRET','crch':'CRCH','cnse':'CNSE','albc':'ALB','msf':'MSF'}
px.CODE.update(EXTRA)
import oldtrav
_of=oldtrav.fixname
def fixn(raw,fixed):
    t=[w for w in re.sub(r'\s+',' ',raw.strip()).split(' ') if w]
    if len(t)>=2 and GN.get(norm(t[0]),0)>=2 and GN.get(norm(t[0]),0)>3*GN.get(norm(t[-1]),0):
        return ' '.join(nice(w) for w in t)
    return fixed
L=[ # archivo, id, nombre, fecha, tipo
('2003/EdwardsInfResFinCat.pdf','travesia-tbc-2003','Travesía Tigre Boat Club · Copa Edward','2003-10-12','pdf'),
('2003/San Fernando InfResFinCat.pdf','travesia-csf-2003','Travesía Copa San Fernando','2003-11-02','pdf'),
('2003/Vuelta grande ResFinCat.pdf','travesia-crlm-2003','Travesía CRLM · Vuelta Grande','2003-08-17','pdf'),
('2003/Zarate_03_x_categor+¡a.pdf','zarate-tigre-2003','Regata Zárate-Tigre (CCI)','2003-06-15','pdf'),
('2003/primavera_InfResFinCat.pdf','travesia-cnh-2003','Travesía Club Náutico Hacoaj · Copa Primavera','2003-09-21','pdf'),
('2004/REGATA NRC 14-03-04.xls','travesia-nrc-2004','Travesía Copa Nahuel Rowing Club','2004-03-14','xls'),
('2004/Regata CRA 18-04-04.xls','travesia-cra-2004','Travesía Copa Club de Regatas América','2004-04-18','xls'),
('2004/Regata BARC 16-05-04.xls','travesia-barc-2004','Travesía BARC · Copa Miguel Estévez','2004-05-16','xls'),
('2004/Regata CCI - 13-06-04.xls','zarate-tigre-2004','Regata Zárate-Tigre (CCI)','2004-06-13','xls'),
('2004/Regata CRIT 09-07-04.xls','vuelta-isla-victoria-2004','Vuelta Isla Victoria (CRIT)','2004-07-09','xls'),
('2004/Regata CRLM - 15-08-04.xls','travesia-crlm-2004','Travesía CRLM · Vuelta Grande','2004-08-15','xls'),
('2004/Regata CNH 12-09-04.xls','travesia-cnh-2004','Travesía Club Náutico Hacoaj · Copa Primavera','2004-09-12','xls'),
('2004/Regata TBC 10-10-04.xls','travesia-tbc-2004','Travesía Tigre Boat Club · Copa Edward','2004-10-10','xls'),
('2004/Regata RCA 14-11-04.xls','travesia-rca-2004','Travesía RCA · Copa Mono Villa','2004-11-14','xls'),
('2005/Resultados Regata BARC 22-05-05.xls','travesia-barc-2005','Travesía BARC · Copa Miguel Estévez','2005-05-22','xls'),
('2005/Planillas de Resultados Regata TBC 20-06-05.xls','travesia-tbc-2005','Travesía Tigre Boat Club · Copa Edward','2005-06-20','xls'),
('2005/Resultados Regata CRIT 09-07-05.xls','vuelta-isla-victoria-2005','Vuelta Isla Victoria (CRIT)','2005-07-09','xls'),
('2005/Resultados Regata  CNH 18-09-05.xls','travesia-cnh-2005','Travesía Club Náutico Hacoaj · Copa Primavera','2005-09-18','xls'),
('2006/Resultados Regata NRC 12-03-06.xls','travesia-nrc-2006','Travesía Copa Nahuel Rowing Club','2006-03-12','xls'),
('2006/Resultados_Regata_CRA_-_02-04-06.xls','travesia-cra-2006','Travesía Copa Club de Regatas América','2006-04-02','xls'),
('2006/ResultadosRegataTBC19-06-06.xls','travesia-tbc-2006','Travesía Tigre Boat Club · Copa Edward','2006-06-19','xls'),
('2006/Resultados Regata CRLM 20-08-06.xls','travesia-crlm-2006','Travesía CRLM · Vuelta Grande','2006-08-20','xls'),
('2006/Resultados_Regata_CNH_17_09_06.xls','travesia-cnh-2006','Travesía Club Náutico Hacoaj · Copa Primavera','2006-09-17','xls'),
('2007/Resultados Regata NRC 18-03-07.xls','travesia-nrc-2007','Travesía Copa Nahuel Rowing Club','2007-03-18','xls'),
('2009/Resultados Regata RCA 08-11-09.xls','travesia-rca-2009','Travesía RCA · Copa Mono Villa','2009-11-08','xls'),
('2010/Resultados_Regata_NRC_21-03-10.xls','travesia-nrc-2010','Travesía Copa Nahuel Rowing Club','2010-03-21','xls'),
('2010/resultadosregataCNH260910.xls','travesia-cnh-2010','Travesía Club Náutico Hacoaj · Copa Primavera','2010-09-26','xls'),
('2011/Resultados Regata CSBA 10-07-11 -DEFINITIVOS-.xls','vuelta-isla-victoria-2011','Vuelta Isla Victoria (Club Suizo)','2011-07-10','xls'),
]
def fx(raw):return fixn(str(raw),_of(str(raw)))
px.fixname=fx;pp.fixname=fx
px.CATRE=re.compile(r'^([MFX])\s?(\d{2})$|^([A-O]|LV|MM|MV)$')
CATN={'LIBRE':'Libre','MENOR':'Menores'}
def events(rows):
    ev={}
    for r in rows.values():
        if r['g']=='X' and not r['c'].isdigit():key=('X','lib','Cat. '+CATN.get(r['c'],r['c']))
        else:key=(r['g'],r['c'],'')
        ev.setdefault(key,[]).append(r)
    def sk(k):
        g,c,x=k;xx=x[5:]
        return ({'F':0,'M':1,'X':2}[g],c,(len(xx)>1 and xx not in('Libre','Menores'),xx in('Libre','Menores'),xx))
    out=[]
    for (g,c,x),rs in sorted(ev.items(),key=lambda kv:sk(kv[0])):
        ok=sorted([r for r in rs if r['t'] and not r['st']],key=lambda r:r['t'])
        cr=[]
        for i,r in enumerate(ok):
            d={'cl':r['cl'],'l':'','t':r['t'],'p':i+1,'rw':r['rw'],'cox':''}
            if any(q!=r['cl'] for q in r['rc']):d['rc']=r['rc']
            cr.append(d)
        for r in rs:
            if r in ok:continue
            d={'cl':r['cl'],'l':'','t':None,'p':None,'rw':r['rw'],'cox':'','st':r['st'] or 'Sin tiempo'}
            if any(q!=r['cl'] for q in r['rc']):d['rc']=r['rc']
            cr.append(d)
        out.append({'n':len(out)+1,'b':'f','c':c,'g':g,'x':x,'fase':'','m':None,'cr':cr})
    return out
ids=[]
for f,id_,n,d,kind in L:
    if kind=='pdf':rows=pp.parse(X+f)
    else:rows,_=px.parse(X+f)
    # nombres: respetar orden nombre-apellido cuando el primero es un nombre de pila conocido
    for r in list(rows.values()):
        if 'AARA' in r.get('unk',[]):del rows[r.get('nro') or r.get('k')];continue
        r['rw']=[w for w in r['rw'] if w]
    R={'id':id_,'n':n,'d':d,'p':'Tigre','m':0,'k':'Travesía','fuente':SRC,'ev':events(rows)}
    json.dump(R,open(O+id_+'.json','w'),ensure_ascii=False,separators=(',',':'))
    ids.append(id_);print(id_,len(R['ev']),sum(len(e['cr']) for e in R['ev']))
open('/tmp/newtrav.txt','w').write(' '.join(ids))
json.dump(NEWC,open('/tmp/newclubs.json','w'))
