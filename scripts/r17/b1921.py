import sys,json
sys.path.insert(0,'/home/claude/r17/py')
import b17
S='/home/claude/r1921/src/'
REG=[('ACR-OFICIAL-25MAY2019-RESULTS.pdf','oficial-cril-villa-carlos-paz-2019','Regata Oficial CRIL N° 244','2019-05-25','Villa Carlos Paz, Córdoba','Oficial AARA'),
('PRC-12MAY2019-RESULTADOS.pdf','especial-prc-2019','Regata Especial 102° Aniversario Paraná Rowing Club','2019-05-12','Paraná, Entre Ríos','Oficial AARA'),
('CRSF-5oct2019-RESULTADOS.pdf','especial-crsf-2019','Regata Especial 127° Aniversario CRSF','2019-10-06','Santa Fe','Oficial AARA'),
('cnz-esp-19oct2019-results.pdf','especial-cnz-2019','Regata Especial 91° Aniversario CNZ','2019-10-19','Zárate, Buenos Aires','Oficial AARA'),
('CRIL OFICIAL-MAR2021-RESULTS.pdf','oficial-cril-villa-constitucion-2021-03','Regata Oficial CRIL N° 246 (Centenario CRIL)','2021-03-21','Villa Constitución, Santa Fe','Oficial AARA'),
('CNVC-MAR2021-PROMO-RESULTS.pdf','promocional-villa-constitucion-2021-03','Regata Promocional CNVC','2021-03-20','Villa Constitución, Santa Fe','Promocional'),
('ACR-24ABR21-OFICIAL-RESULTS.pdf','oficial-cril-villa-carlos-paz-2021','Regata Oficial CRIL N° 247','2021-04-24','Villa Carlos Paz, Córdoba','Oficial AARA'),
('CRU-15AGO2021-RESULTADOS.pdf','especial-cru-2021','Regata Especial 117° Aniversario CRU','2021-08-15','Concepción del Uruguay, Entre Ríos','Oficial AARA'),
('CRSF-ESPECIAL-129ANIV-3oct21-RESULTS.pdf','especial-crsf-2021','Regata Especial 129° Aniversario CRSF','2021-10-03','Santa Fe','Oficial AARA'),
('CNZ-ESPECIAL-23oct2021.pdf','especial-cnz-2021','Regata Especial 93° Aniversario CNZ','2021-10-23','Zárate, Buenos Aires','Oficial AARA')]
b17.S=S;b17.REG=REG

b17.main()
