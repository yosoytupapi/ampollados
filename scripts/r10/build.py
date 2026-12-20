import json,re,sys
sys.path.insert(0,'.');import cr
import openpyxl
S={'1x':1,'2x':2,'2-':2,'4x':4,'4-':4,'4+':4,'8+':8}
C=json.load(open('/home/claude/ampollados/public/data/index.json'))['clubes']
def run(f,sheet='Programa'):
    wb=openpyxl.load_workbook(f,data_only=True)
    # parse only first sheet
    for sn in wb.sheetnames[1:]:del wb[sn]
    wb.save('/tmp/_one.xlsx')
    out=[];drop=[]
    for e in cr.parse('/tmp/_one.xlsx'):
        b,c,g,x,m=cr.meta(e['hdr'])
        if 'DESIERTA' in e['hdr'].upper() or c=='?' or b not in S:drop.append(e['n']);continue
        crs=[]
        for k in e['cr']:
            rw=[re.sub(r'^[:\s]+','',r) for r in k['rw']];cox=None
            rw=[(r.split(',',1)[1].strip()+' '+r.split(',',1)[0].strip()) if r.count(',')==1 else r for r in rw]
            t=[r for r in rw if r.lower().startswith('timonel')]
            if t:cox=re.sub(r'^timonel\s*:?\s*','',t[0],flags=re.I);rw=[r for r in rw if r not in t]
            if len(rw)!=S[b] or k['cl'] not in C:drop.append((e['n'],k['cl'],rw));continue
            crs.append({'cl':k['cl'],'p':k['p'],'rw':rw,**({'cox':cox} if cox else {})})
        if not any(z['p'] for z in crs):drop.append(('sinpuestos',e['n']));continue
        ps=[z['p'] for z in crs if z['p']]
        if len(ps)!=len(set(ps)):drop.append(('dup',e['n']));continue
        ms=re.search(r'(\d)\s*[ªº°]?\s*Serie',e['hdr'],re.I)
        out.append({'n':e['n'],'b':b,'c':c,'g':g,'x':x,'fase':('Serie '+ms.group(1)) if ms else '','m':m if c!='mas' else 1000 if m==1000 else m,'cr':sorted(crs,key=lambda z:(z['p'] is None,z['p'] or 0))})
    return out,drop
if __name__=='__main__':
    f,i,n,d,p,k=sys.argv[1:7]
    ev,drop=run(f)
    json.dump({'id':i,'n':n,'d':d,'p':p,'k':k,'m':2000,'fuente':'Calendario de Remo de Primera (resultadosregatas.blogspot.com), planilla de resultados del organizador','ev':ev},open('/home/claude/rcar/out/'+i+'.json','w'),ensure_ascii=False,separators=(',',':'))
    print(i,len(ev),sum(len(e['cr']) for e in ev),'descartado',drop)
