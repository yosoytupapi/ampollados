# Ciudad (c) y año de fundación (f) de los clubes argentinos. Años verificados en fuentes públicas.
import json
BA='Buenos Aires';SF='Santa Fe';ER='Entre Ríos'
C={'barc':'Tigre, '+BA,'tbc':'Tigre, '+BA,'crlm':'Tigre, '+BA,'crt':'Tigre, '+BA,'rca':'Tigre, '+BA,'cci':'Tigre, '+BA,'cre':'Tigre, '+BA,
 'crha':'Tigre, '+BA,'nrc':'Tigre, '+BA,'csdba':'Tigre, '+BA,'cra':'Tigre, '+BA,'crl':'Tigre, '+BA,'cnh':'Tigre, '+BA,'emrt':'Tigre, '+BA,'cnd':'Nordelta, Tigre, '+BA,
 'csf':'San Fernando, '+BA,'cnsi':'San Isidro, '+BA,'cbc':'Campana, '+BA,'cnz':'Zárate, '+BA,'emz':'Zárate, '+BA,'crsn':'San Nicolás de los Arroyos, '+BA,
 'crlp':'Ensenada, '+BA,'cne':'Ensenada, '+BA,'enm':'Río Santiago, Ensenada, '+BA,'cnmp':'Mar del Plata, '+BA,'caaa':'Mar del Plata, '+BA,'crmiramar':'Miramar, '+BA,
 'ycpm':'Ciudad de Buenos Aires',
 'rrc':'Rosario, '+SF,'crr':'Rosario, '+SF,'cralb':'Rosario, '+SF,'cnr':'Rosario, '+SF,'carc':'Rosario, '+SF,'pnbe':'Rosario, '+SF,
 'crsf':'Santa Fe, '+SF,'avp':'Santa Fe, '+SF,'cnvc':'Villa Constitución, '+SF,'asrc':'Arroyo Seco, '+SF,'crcor':'Coronda, '+SF,'crvgg':'Villa Gobernador Gálvez, '+SF,
 'prc':'Paraná, '+ER,'cnp':'Paraná, '+ER,'crcon':'Concordia, '+ER,'cru':'Concepción del Uruguay, '+ER,'crg':'Gualeguaychú, '+ER,'cdaf':'Federación, '+ER,'lrc':'Pueblo Liebig, '+ER,
 'cnma':'Rosario, '+SF,'tupa':'Santa Fe, '+SF,'crab':'La Boca, Ciudad de Buenos Aires','cnet':'Jáuregui, Luján, '+BA,'bigornia':'Mendoza',
 'cnsa':'Rosario, '+SF,
 'crc':'Corrientes','cnrp':'Corrientes','cmr':'Mendoza','crb':'San Carlos de Bariloche, Río Negro','acr':'Villa Carlos Paz, Córdoba'}
F={'barc':1873,'crlm':1876,'rrc':1887,'tbc':1888,'crt':1890,'crsf':1892,'crsn':1892,'rca':1905,'cmr':1909,'cci':1910,'cnsi':1910,'cre':1912,'crha':1913,
 'nrc':1916,'prc':1917,'crr':1917,'cralb':1919,'cra':1920,'crl':1920,'csf':1923,'crc':1923,'cnmp':1925,'cnz':1928,'cnh':1935,'cre':1912,'cbc':1898,'cnma':1984,'tupa':2007,'crlp':1902,'cnvc':1934,'crcon':1906,'csdba':1913,'cnsa':1931,'cnp':1985,'carc':1889}
# cuentas de Instagram (la de remo cuando el club tiene una aparte)
IG={'crc':'remoycanotaje.crc','rrc':'rrc_remo','crsf':'crsf.remo','crb':'crbbariloche','tbc':'equipo.tbc','raggio':'remo.raggio.oficial','crr':'remo.crr',
 'prc':'remoparanarowingclub','cnmp':'remo_cnmp','crha':'remocrha','cnh':'hacoajremo','crl':'regataslaviron','nrc':'remo.nahuel','cnma':'remomalvinas',
 'cra':'americarowing','rca':'rowingclubargentino','crsn':'crsn.oficial','crlm':'clubderegataslamarina','cci':'club_canottieri','cbc':'remo.cbc',
 'crab':'regatas_brown','crt':'clubderemoteutonia','cnz':'nautico.zarate','cre':'remeros.escandinavos','cnet':'clubtimon','crlp':'remocrlp','cnvc':'cnvc_remo','pnbe':'remo_pnbe','carc':'remo.carc','csdba':'clubsuizo.bsas'}
# historia, autoridades y entrenadores (solo datos con fuente)
HI={
'barc':{'h':[[1873,'Se funda el 16 de diciembre. Es el club de remo más antiguo del país.'],[1876,'Instala su primera sede en Tigre.'],[1885,'El 25 de octubre compra el terreno de Tigre donde sigue hoy su sede.'],[1887,'Tiene su primer presidente argentino, Virgilio M. Tedín.'],[1901,'Es uno de los seis clubes que fundan la Asociación Argentina de Remo.'],[1912,'Inaugura su sede de estilo Tudor en Tigre, obra del arquitecto Robert H. Lomax.'],[1930,'Construye el galpón de botes y los dormitorios de remeros.'],[1938,'Compra la isla del río Sarmiento que hoy lleva el nombre de Rufino de Elizalde.'],[1946,'Rafael Panelo y Ergasto Chaufen ganan el doble par en la Henley Royal Regatta.'],[1973,'Inaugura el gimnasio y el tanque de entrenamiento de remo.']],
 'p':[['1873–1878','Lionel Sackville West'],['1878–1879, 1880–1882 y 1885–1886','Ronald Bridgett'],['1879–1880','Francis C. Ford'],['1882–1884','William B. Pauli'],['1884–1885','Nicolás Bouwer'],['1886–1887','William G. Parry'],['1887–1891','Virgilio M. Tedín'],['1891–1892','Amancio N. Williams'],['1892–1898','Roberto M. Ramsay'],['1898–1915','Eduardo B. Madero'],['1915–1919','Carlos F. Alcobendas'],['1919–1920','Carlos A. Aldao'],['1920–1928','Marcelo Viñas'],['1928–1929','Luis Gómez Molina'],['1929–1935','Roberto Lanusse'],['1935–1936','Leandro E. Curuchet'],['1936–1937','Lorenzo A. Barros'],['1937–1942','Rufino de Elizalde'],['1942–1945','José R. Lastra'],['1945–1947','Alejandro E. Shaw'],['1947–1957','Miguel Madero'],['1957–1963','Luis Agote Robertson'],['1963–1967','Carlos E. Cisneros'],['1967–1978','Fernando Madero'],['1978–1983','Adolfo A. Kuker'],['1983–1997','Diógenes de Urquiza Anchorena'],['1997–2007','José María Gassó'],['2007–2015','Alberto Madero']],
 's':[['Historia del BARC','https://barc.com.ar/en/history/'],['La Nación','https://www.lanacion.com.ar/lifestyle/de-1873-el-club-que-nacio-del-deseo-de-un-procer-donde-solo-se-hablaba-ingles-y-fue-pionero-en-abrir-nid06062023/'],['Wikipedia','https://en.wikipedia.org/wiki/Buenos_Aires_Rowing_Club']]},
'tbc':{'h':[[1888,'Lo fundan remeros británicos que se separan del Buenos Aires Rowing Club.'],[1901,'Es uno de los seis clubes que fundan la Asociación Argentina de Remo.'],[2025,'Su ocho es subcampeón argentino senior, detrás de Mendoza.']],
 's':[['Wikipedia','https://en.wikipedia.org/wiki/Rowing_Club_Argentino'],['Diario Uno','https://www.diariouno.com.ar/ovacion/polideportivo/el-club-mendoza-regatas-se-consagro-pentacampeon-el-campeonato-argentino-senior-remo-n1503234']]},
'crlm':{'h':[[1876,'Se funda el 18 de julio en Buenos Aires, con su primera sede en la Vuelta de Rocha, sobre el Riachuelo.'],[1901,'Es uno de los seis clubes que fundan la Asociación Argentina de Remo.'],[1912,'Inaugura su primera sede en Tigre, de madera, en el terreno que ocupa hoy sobre el río Luján.'],[1927,'Inaugura su edificio actual en Tigre, con la presencia del presidente Marcelo T. de Alvear.'],[1952,'Dos de las cuatro medallas olímpicas del remo argentino, ambas en botes de dos remeros, tienen relación directa con el club.'],[2026,'Cumple 150 años.']],
 'a':[['Presidente','Gustavo Louzao','desde julio de 2026']],
 's':[['Tiempo Argentino','https://www.tiempoar.com.ar/ta_article/club-de-regatas-la-marina-del-delta-para-el-mundo-un-icono-del-remo-nacional-que-cumplio-150-anos/']]},
'crt':{'h':[[1890,'Lo funda la comunidad alemana de Buenos Aires con el nombre de Ruder Verein Teutonia.'],[1901,'Es uno de los seis clubes que fundan la Asociación Argentina de Remo.'],[2024,'Sonia Baluzzo lo representa en los Juegos Olímpicos de París.']],
 's':[['World Rowing','https://worldrowing.com/2019/05/28/what-name-rowing-club-names-around-the-world/'],['Olympedia','https://www.olympedia.org/affiliations/270057']]},
'cnz':{'h':[[1928,'Se funda el 28 de noviembre en Zárate.'],[2019,'Evelyn Silvestro y Franco Calvo ganan el oro en cuádruple con timonel de remo coastal en los Juegos Suramericanos de Playa de Rosario.'],[2026,'Agustín Scenna y Juan Martín Mancino reman con el seleccionado en la Royal Canadian Henley Regatta.']],
 's':[['Municipio de Zárate','https://sibom.slyt.gba.gob.ar/bulletins/15747/contents/2442166'],['Código Plural','https://www.codigoplural.com.ar/blog/categories/remo/page/13']]},
'crr':{'h':[[1917,'Se funda el 16 de abril en Pueblo Alberdi, por un grupo de remeros que venían del Rosario Rowing Club.'],[1968,'Hugo Aberastegui rema en los Juegos Olímpicos de México; vuelve a estar en Múnich 1972 y Montreal 1976.'],[2013,'Llega a más de 1.600 regatas oficiales ganadas y a representantes en ocho Juegos Olímpicos.'],[2023,'En el Campeonato Argentino gana el cuatro sin senior, el cuádruple senior, el cuádruple Sub 23 y el single menor femenino.']],
 'e':[['Entrenador','Gustavo Pacheco','2026'],['Entrenador','David Gordo','2026']],
 's':[['La Capital','https://www.lacapital.com.ar/edicion-impresa/el-club-regatas-rosario-festeja-96-anos-n573144.html'],['Conclusión','https://www.conclusion.com.ar/deportes/regatas-rosario-un-club-con-mas-de-cien-anos-y-una-huella-firme-en-el-remo-nacional/12/2026/'],['La Capital','https://www.lacapital.com.ar/ovacion/remo-regatas-rosario-siempre-esta-el-podio-n10104882.html']]},
'cmr':{'h':[[1909,'Se funda el 17 de noviembre, impulsado por el gobernador Emilio Civit.'],[1911,'El 11 de mayo la comisión directiva crea la actividad de remo.'],[1922,'Una tripulación del club corre por primera vez la regata internacional de Tigre.'],[1945,'Organiza la primera Regata Vendimia, la regata más importante del oeste del país.'],[2021,'Gana por primera vez el ocho senior del Campeonato Argentino, 112 años después de su fundación.'],[2025,'Se consagra pentacampeón argentino en ocho senior, con cinco títulos seguidos desde 2021.']],
 's':[['Los Andes','https://www.losandes.com.ar/regatas-el-club-de-los-sportmans/'],['Los Andes','https://www.losandes.com.ar/remo-por-coraje-y-disciplina'],['Gobierno de Mendoza','https://www.mendoza.gov.ar/prensa/regatas-se-consagro-campeon-argentino-de-remo-en-santa-fe/'],['Diario Uno','https://www.diariouno.com.ar/ovacion/polideportivo/el-club-mendoza-regatas-se-consagro-pentacampeon-el-campeonato-argentino-senior-remo-n1503234']]},
'rca':{'h':[[1905,'Se funda el 14 de abril en Buenos Aires, por socios que venían del Buenos Aires Rowing Club y del Tigre Boat Club.'],[1908,'Corre su primera regata oficial, el 11 de noviembre.'],[1910,'Jorge Casares asume la presidencia, que ocupa durante 40 años.'],[1922,'Inaugura su segundo edificio, en el mismo lugar que el primero.'],[1930,'El 1º de junio organiza la primera regata de larga distancia del país: 25 km por el Luján, el canal Arias y el Carapachay.']],
 's':[['Wikipedia','https://en.wikipedia.org/wiki/Rowing_Club_Argentino']]},
'cnh':{'h':[[1935,'Se funda el 24 de diciembre como Club Náutico Israelita, el primer club donde la comunidad judía podía practicar remo.'],[1936,'Cambia su nombre a Club Náutico Hacoaj, en homenaje al Hakoah de Viena.']],
 's':[['Wikipedia','https://en.wikipedia.org/wiki/N%C3%A1utico_Hacoaj']]},
'crsf':{'h':[[1892,'Se funda el 16 de septiembre en el sur de la ciudad de Santa Fe.'],[1909,'Se muda a un terreno cerca del puerto.'],[1933,'Es el primer club que lleva el Campeonato Argentino fuera de la Capital Federal.'],[1948,'Tiene remeros olímpicos en Londres 1948, Helsinki 1952 y Roma 1960.']],
 's':[['El Litoral','https://www.ellitoral.com/deportes/club-regatas-santa-fe-dramatico-capitulo-historia_0_Nq4Byo9B4V.html'],['Aire de Santa Fe','https://www.airedesantafe.com.ar/deportes/club-regatas-santa-fe-cuna-del-deporte-n49302']]},
'crsn':{'h':[[1892,'Se funda el 22 de octubre en San Nicolás de los Arroyos, por iniciativa del periodista Dámaso Valdés.'],[1964,'Ricardo Durán y Carlos Montaldo lo representan en los Juegos Olímpicos de Tokio.']],
 's':[['Historia del club','https://crsn.com.ar/nuestra-historia'],['Olympedia','https://www.olympedia.org/affiliations/15832']]},
'rrc':{'h':[[1887,'Se funda el 30 de junio. Es el primer club de remo del interior del país y el más antiguo de Rosario.'],[1940,'Se corre por primera vez el Cruce del Río, su tradicional prueba de natación.']],
 's':[['La Capital','https://www.lacapital.com.ar/ovacion/rosario-rowing-club-el-decano-los-remos-n10020293.html']]},
'cralb':{'h':[[1919,'Se funda en Alberdi (Rosario), dedicado en sus comienzos al remo y la natación. El 11 de noviembre ya compite en las regatas internacionales del Tigre.'],[1924,'Justo Pellejero (hijo), socio del club, integra la primera delegación argentina en los Juegos Olímpicos de París.']],
 's':[['La Capital','https://www.lacapital.com.ar/ovacion/cien-anos-junto-al-rio-n1744540.html']]},
'cci':{'h':[[1910,'Se funda en Tigre.'],[1921,'Inaugura su sede, un palacio de estilo veneciano proyectado por el arquitecto Gaetano Moretti.'],[1952,'Tranquilo Capozzo gana el oro olímpico en doble par en Helsinki, junto a Eduardo Guerrero: la única medalla dorada del remo argentino.']],
 's':[['Billiken','https://billiken.lat/interesante/canottieri-italiani-un-asombroso-palacio-en-tigre/'],['Legislatura bonaerense','https://normas.gba.gob.ar/documentos/VG5nLbTM.html']]},
'crha':{'h':[[1913,'Se funda el 10 de abril en Buenos Aires.'],[1947,'Reforma su estatuto en la asamblea del 12 de junio.']],
 's':[['Estatuto del club','https://www.crha.org.ar/img/files/610da62e326c53b173b6db7eb.pdf']]},
'nrc':{'h':[[1916,'Se funda el 9 de junio en Tigre como Nacional Rowing Club. Más tarde pasa a llamarse Nahuel, nombre mapuche del tigre, y conserva las iniciales. Hoy su sede es la casona donde veraneaba la familia Urquiza.']],
 's':[['Flags of the World','https://www.fotw.info/flags/ar~nrc.html'],['Página/12','https://www.pagina12.com.ar/diario/suplementos/turismo/subnotas/436-444-2004-08-01.html']]},
'cbc':{'h':[[1898,'Se funda en Campana.'],[1901,'Es uno de los seis clubes que fundan la Asociación Argentina de Remo.']],
 's':[['Wikipedia','https://en.wikipedia.org/wiki/Rowing_Club_Argentino']]},
'prc':{'h':[[1917,'Se funda el 24 de abril a orillas del río Paraná. Su primer presidente es el ingeniero Miguel Izaguirre.'],[2025,'Gana su primer título argentino en remo femenino, en Sub 23.']],
 'a':[['Presidente','Adolfo Cislaghi','reelecto en julio de 2026']],
 'e':[['Entrenador','Ángel Cottonaro','2025']],
 's':[['Análisis Digital','https://www.analisisdigital.com.ar/edicion-impresa/2017/04/26/el-club-que-nacio-con-el-parque'],['Elonce','https://www.elonce.com/uid-880916'],['Elonce','https://www.elonce.com/uid-856475']]},
'crc':{'h':[[1923,'Se funda el 27 de septiembre, pensado para el remo y la natación. Su primer presidente es José Chapo.']],
 's':[['El Gráfico','https://www.elgrafico.com.ar/articulo/%28sin-categoria%29/4795/regatas-campeon-de-la-liga-nacional'],['Wikipedia','https://en.wikipedia.org/wiki/Regatas_Corrientes']]},
'csf':{'h':[[1905,'Se funda el Club Atlético San Fernando, antecesor del club actual.'],[1923,'El 3 de marzo, socios del Social Unión y del Atlético San Fernando firman el acta que da origen al Club San Fernando.']],
 's':[['Cámara de Diputados','https://www4.hcdn.gob.ar/dependencias/dsecretaria/Periodo2023/PDF2023/TP2023/2315-D-2023.pdf']]},
'cra':{'h':[[1920,'Se funda el 30 de junio en Tigre.']],
 's':[['Flags of the World','https://www.fotw.info/flags/ar~cra.html']]},
'cre':{'h':[[1912,'Lo funda un grupo de escandinavos en Tigre.']],
 's':[['Hear The Boat Sing','https://heartheboatsing.com/2010/06/14/scandinavian-rowing-in-south-america']]},
'crl':{'h':[[1920,'Lo funda la comunidad francesa en Tigre.']],
 's':[['Andrew Cusack','https://www.andrewcusack.com/?p=570'],['Welcome Argentina','https://www.welcomeargentina.com/tigre/remo-argentino.html']]},
'csdba':{'h':[[1913,'Lo funda la comunidad suiza. Su sede de Tigre es un edificio casi centenario.']],
 's':[['Andrew Cusack','https://www.andrewcusack.com/?p=570'],['Página/12','https://www.pagina12.com.ar/diario/suplementos/turismo/subnotas/436-444-2004-08-01.html']]},
'tupa':{'h':[[2007,'Abre en septiembre como escuela de remo y triatlón en Santa Fe.'],[2024,'Tiene un destacado Campeonato Argentino en Tigre.']],
 's':[['El Litoral','https://www.ellitoral.com/deportes/tupa-remo-campeonato-car-single-categoria-subcampeon-entrenador-selectivo-panamericano_0_I0uKdirq6v.html']]},
'cnsi':{'h':[[1910,'El 5 de febrero Benjamín Nazar Anchorena, Juan María Obarrio y José María Pirán imaginan el club; el 26 de febrero queda fundado.'],[2010,'Cumple 100 años.']],
 's':[['La Nación','https://www.lanacion.com.ar/sociedad/el-club-nautico-san-isidro-y-un-festejo-centenario-nid1229754/'],['Wikipedia','https://en.wikipedia.org/wiki/Club_N%C3%A1utico_San_Isidro']]},
'crb':{'h':[[2013,'Dos remeros juveniles del club integran la selección nacional junior.'],[2020,'Inaugura su gimnasio propio de 300 m², sobre el brazo Campanario del lago Nahuel Huapi.']],
 's':[['ANBariloche','https://www.anbariloche.com.ar/noticias/2020/01/07/72832-el-club-de-regatas-ya-cuenta-con-su-propio-gimnasio'],['ANBariloche','https://www.anbariloche.com.ar/noticias/2013/02/04/33805-dos-remeros-barilochenses-a-la-seleccion-nacional'],['Río Negro','https://www.rionegro.com.ar/?p=836620']]},
'cnma':{'h':[[2014,'Suma el remo a sus actividades; hasta entonces en Rosario solo remaban Rowing, Regatas y Remeros Alberdi.'],[2024,'Es uno de los clubes fundadores de la Asociación Rosarina de Remo, creada el 31 de agosto.']],'s':[['La Capital','https://www.lacapital.com.ar/la-ciudad/actividad-nautica-expansion-buscan-potenciar-el-crecimiento-del-remo-local-n10230487.html'],['La Capital','https://www.lacapital.com.ar/ovacion/con-el-campeonato-promocional-los-clubes-remo-rosario-tienen-ahora-un-calendario-propio-n10180447.html']]},
'pnbe':{'h':[[2014,'Empieza con el remo, junto con el Náutico Malvinas Argentinas.'],[2024,'Es uno de los clubes fundadores de la Asociación Rosarina de Remo, creada el 31 de agosto.']],'s':[['La Capital','https://www.lacapital.com.ar/la-ciudad/actividad-nautica-expansion-buscan-potenciar-el-crecimiento-del-remo-local-n10230487.html'],['La Capital','https://www.lacapital.com.ar/ovacion/con-el-campeonato-promocional-los-clubes-remo-rosario-tienen-ahora-un-calendario-propio-n10180447.html']]},
'cnr':{'h':[[2023,'Pone en marcha su escuela de remo.'],[2024,'Es uno de los clubes fundadores de la Asociación Rosarina de Remo, creada el 31 de agosto.']],'s':[['La Capital','https://www.lacapital.com.ar/la-ciudad/actividad-nautica-expansion-buscan-potenciar-el-crecimiento-del-remo-local-n10230487.html'],['La Capital','https://www.lacapital.com.ar/ovacion/con-el-campeonato-promocional-los-clubes-remo-rosario-tienen-ahora-un-calendario-propio-n10180447.html']]},
'cnmp':{'h':[[1925,'Se funda en marzo para acercar a la gente al mar, como club de remo y de navegación a vela y motor, impulsado por el intendente Teodoro Bronzini.'],[1952,'Su cuatro con timonel es designado para los Juegos Olímpicos de Helsinki, aunque después cae ante Regatas Rosario en la regata de definición.'],[2026,'Santiago Ferrer Ferrero y Clara Galfré compiten con la selección en los Juegos Suramericanos; Galfré es además campeona argentina de remo indoor senior peso ligero.']],
 's':[['La Capital de Mar del Plata','https://lacapitalmdp.com/contenidos/fotosfamilia/fotos/7256'],['El Gráfico','https://www.elgrafico.com.ar/articulo/%C2%A1habla-memoria!/34851/1952-una-carrera-compensatoria'],['La Capital de Mar del Plata','https://www.lacapitalmdp.com/clara-galfre-se-corono-campeona-argentina/']]},
'carc':{'h':[[2020,'Pone en marcha su escuela de remo.'],[2024,'Es uno de los clubes fundadores de la Asociación Rosarina de Remo, creada el 31 de agosto.']],'s':[['La Capital','https://www.lacapital.com.ar/la-ciudad/actividad-nautica-expansion-buscan-potenciar-el-crecimiento-del-remo-local-n10230487.html'],['La Capital','https://www.lacapital.com.ar/ovacion/con-el-campeonato-promocional-los-clubes-remo-rosario-tienen-ahora-un-calendario-propio-n10180447.html']]},
'cnsa':{'h':[[2024,'Pone en marcha su escuela de remo y se suma a la Asociación Rosarina de Remo.']],'s':[['La Capital','https://www.lacapital.com.ar/la-ciudad/actividad-nautica-expansion-buscan-potenciar-el-crecimiento-del-remo-local-n10230487.html'],['La Capital','https://www.lacapital.com.ar/ovacion/con-el-campeonato-promocional-los-clubes-remo-rosario-tienen-ahora-un-calendario-propio-n10180447.html']]},
}
for d in ['/home/claude/ampollados/public/data','/home/claude/paladas/data']:
    f=d+'/index.json';x=json.load(open(f))
    for k,v in C.items():
        if k in x['clubes']:x['clubes'][k]['c']=v
    for k,v in F.items():
        if k in x['clubes']:x['clubes'][k]['f']=v
    for k,v in IG.items():
        if k in x['clubes']:x['clubes'][k]['ig']=v
    for k,v in HI.items():
        if k in x['clubes']:x['clubes'][k]['hi']=v
    json.dump(x,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('club_info',len(C),len(F))
