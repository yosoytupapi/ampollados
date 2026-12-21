import json,sys
L={'barc':{'w':'https://barc.com.ar','ig':'buenosairesrowingclub'},
'cnh':{'w':'https://www.hacoaj.org.ar','ig':'hacoajoficial'},
'crha':{'w':'https://www.crha.org.ar','ig':'clubrha'},
'rca':{'w':'https://rowingclubargentino.com.ar'},
'tupa':{'ig':'tuparemo'},'tbc':{'ig':'tigreboatclub'},'acr':{'ig':'remoacr'},'cbc':{'ig':'campanaboatclub'}}
for d in ['/home/claude/ampollados/public/data','/home/claude/paladas/data']:
    f=d+'/index.json';x=json.load(open(f))
    for k,v in L.items():
        if k in x['clubes']:x['clubes'][k].update(v)
    json.dump(x,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('ok',len(L))
