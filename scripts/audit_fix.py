# Auditoría dic-2026: unifica perfiles duplicados y separa nombres pegados (por club). Idempotente.
import json,glob
R={
 ('crlp','Cadaa Lalinde Lola'):'Lola Cadaa Lalinde',('crlp','Gauna Selena'):'Selena Gauna',
 ('cnma','Edith Virginia Nicolas'):'Virginia Edith Nicolas',
 ('cnh','Ines Marina Spadini'):'Marina Ines Spadini',('cnh','Maria Ines Spadini'):'Marina Ines Spadini',
 ('crlp','Romina Anduelo'):'Angela Romina Anduelo',
 ('tbc','Venancio Ozino Caligaris'):'Juan Venancio Ozino Caligaris',
 ('crlm','Yago Rodriguez Juan Rossin'):['Yago Rodriguez','Juan Rossin'],
 ('barc','B Martin Lavecchia'):'Martin Lavecchia',('barc','A Santiago Raleigh'):'Santiago Raleigh',
 ('crsn','Sol Ordas'):'María Sol Ordas',
 ('cci','Donato Papeo Adolfo Belliard'):['Donato Papeo','Adolfo Belliard'],
 ('cnh','Ignacio Sartori'):'Juan Ignacio Sartori',('nrc','Lucas Lauro'):'Martin Lucas Lauro',
 ('csf','Pilar Castro'):'María del Pilar Castro',('csf','Antonia Geraci'):'Maria Antonia Geraci',
 ('csf','Pilar Castro Antonia Geraci'):['María del Pilar Castro','Maria Antonia Geraci'],
 ('crt','Baluzzo Chiaruzzo'):'Sonia Baluzzo Chiaruzzo',('cnz','Agustin Silvestro'):'Nicolás Agustín Silvestro',
 ('cnz','Macarena Gonzalez Melisa Consoli'):['Macarena Gonzalez','Melisa Consoli'],
 ('tupa','Carla Fantín'):'Lilian Carla Fantin',('cnet','Paula Kise'):'María Paula Kise',
 ('cra','Ma Teresa Marchelli'):'María Teresa Marchelli',('cra','Ma Laura Smachetti'):'Maria Laura Smachetti',
 ('cra','Alb Garcia Carlos'):'Carlos Alberto Garcia',('cra','Alber Garcia Carlos'):'Carlos Alberto Garcia',
 ('cra','Gladys Gilbertoni'):'Gladys Gibertoni',
 ('tbc','Sola Rousseau Portalis'):'Solange Rousseau Portalis',('tbc','Guillerm Vazquez'):'Guillermina Vazquez',('tbc','Milka Kraklev'):'Milka Kraljev',
 ('crlm','Carolina Morh'):'Carolina Mohr',('crlm','Horaci Micelli Carlos'):'Carlos Horacio Micelli',('crlm','Hor Micelli Carlos'):'Carlos Horacio Micelli',
 ('crlm','Merce Romano Paula'):'Paula Mercedes Romano',('crlm','Mercede Romano Paula'):'Paula Mercedes Romano',
 ('crha','Rafael Vallet'):'Rafael Valet',
 ('barc','Guillerm Vons Stecher'):'Guillermina Von Stecher',('barc','Ma Susana Ruiz Panelo'):'María Susana Ruiz Panelo',
 ('barc','Goncazo Van Gelderen'):'Gonzalo Van Gelderen',('barc','Fla Marleta Olivieri'):'Flavia Marletta Olivieri',
 ('barc','Guille Bellovard'):'Guillermo Bellovard',('barc','Caro Gonzalez Hren'):'Carolina Gonzalez Hren',
 ('crsn','Gian Lucas Bernardotti'):'Gianluca Bernardotti',('crsf','Guilermo Bianchini'):'Guillermo Bianchini',
 ('cnh','And Es : Glikson'):'Andrés Glikson',('nrc','Ma Fernanda Marcial'):'Maria Fernanda Marcial',
 ('csf','Julieta Porche O'):'Julieta Porchetto',('csf','Patricia Smidth'):'Patricia Schmidt',('csf','Juana Demasi'):'Juana De Masi',
 ('rca','Valent Perez Olmedo'):'Valentina Pérez Olmedo',('cmr','Federico Khar'):'Federico Kahr',
}
R.update({('cra', 'Magenta'): 'Marcela Magenta', ('tbc', 'Leverone'): 'Marcos Federico Leverone', ('cbc', 'Modarelli'): 'Felipe Modarelli', ('crr', 'Jijón'): 'Agustina Jijón', ('cralb', 'Cóceres'): 'Guillermo Gabriel Coceres', ('crr', 'Pederzini'): 'Luka Pederzini', ('cralb', 'Monteferrante'): 'Federico Monteferrante', ('crsn', 'Guerrina'): 'Lautaro Guerrina', ('crlm', 'Gulluni'): 'Agustin Santino Gulluni', ('cci', 'Occhiuzzo'): 'Jorge Occhiuzzo', ('cmr', 'Pettina'): 'Victoria Pettina', ('csf', 'Dalfarra'): 'Franco Dalfarra', ('cci', 'Durrutti'): 'Santiago Durrutti', ('caaa', 'Lavarello'): 'Facundo Lavarello', ('caaa', 'Avalle'): 'Guido Avalle', ('cre', 'Gabba'): 'Agustín Gabba'})
n=0
for base in ('/home/claude/ampollados/public/data/','/home/claude/paladas/data/'):
    for f in glob.glob(base+'*.json'):
        if f.endswith(('index.json','moved.json')):continue
        d=json.load(open(f));ch=False
        if f.endswith('alias.json'):
            for k,v in list(d.items()):
                cl=k.split('|')[0];nm=v[0] if isinstance(v,list) else v;c2=v[1] if isinstance(v,list) else cl
                new=R.get((c2,nm))
                if isinstance(new,str):d[k]=[new,v[1]] if isinstance(v,list) else new;ch=True;n+=1
            if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
            continue
        for e in d.get('ev',[]):
            for x in e['cr']:
                rc=x.get('rc');out=[];orc=[]
                for k,r in enumerate(x['rw']):
                    c=rc[k] if rc and k<len(rc) else x['cl'];new=R.get((c,r))
                    if new is None:out.append(r);orc.append(c);continue
                    ch=True;n+=1
                    for z in ([new] if isinstance(new,str) else new):out.append(z);orc.append(c)
                if ch:
                    x['rw']=out
                    if rc:x['rc']=orc
                if x.get('cox'):
                    new=R.get((x.get('rcx') or x['cl'],x['cox']))
                    if isinstance(new,str):x['cox']=new;ch=True;n+=1
        if ch:json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('audit_fix',n)
