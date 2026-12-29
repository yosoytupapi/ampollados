# Correcciones de alias confirmadas a mano (se aplican al final, pisan lo automático)
import json
FIX={
 # María Sol Ordás (CRSN): figura como "María Sol Amaya" en el seleccionado y desde 2022
 'arg|maria-sol-amaya':['María Sol Ordás','crsn'],'crsn|maria-sol-amaya':'María Sol Ordás','crsn|maria-sol-ordas':'María Sol Ordás',
 'crsn|sol-ordas':'María Sol Ordás','barc|sol-ordas':['María Sol Ordás','crsn'],'crt|maria-sol-ordas':['María Sol Ordás','crsn'],
 'barc|maria-sol-ordas':['María Sol Ordás','crsn'],'cci|maria-sol-ordas':['María Sol Ordás','crsn'],
 # Santino De Luz: desde 2025 en Náutico Zárate (antes Campana Boat Club). "Deluz" es él (aviso del propio remero)
 'cbc|santino-de-luz':['Santino De Luz','cnz'],'cnz|santino-de-luz':'Santino De Luz','cnz|de-luz-santino':'Santino De Luz',
 'cnz|deluz':'Santino De Luz','cbc|deluz':['Santino De Luz','cnz'],'arg|santino-de-luz':['Santino De Luz','cnz'],
}
for f in ['/home/claude/ampollados/public/data/alias.json','/home/claude/paladas/data/alias.json']:
    A=json.load(open(f));A.update(FIX);json.dump(A,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('alias_fix',len(FIX))
