"""Artexport: prodotti, finiture, notizie. Misure e finiture dalle pagine del sito attuale e dai listini di settembre 2026."""

GAMME = [  # slug, nome, riga, testo, foto di apertura, filmato in fondo alla pagina
    ('direzionali', 'Uffici direzionali', 'Piani da 38 e 60 mm, legni scuri, gambe in metallo.', 'Per chi riceve, decide e firma. Sei linee con scrivanie da 180 a 210 cm, mobili di servizio e contenitori nella stessa finitura.', 'aurea-finestre', None),
    ('operativi', 'Uffici operativi', 'Dalla scrivania singola al bench per quattro.', 'Nove linee per gli uffici di tutti i giorni. Si combinano fra loro e con gli stessi armadi, così un ufficio cresce senza cambiare faccia.', 'bridge-bench', None),
    ('scrivanie-speciali', 'Scrivanie speciali', 'Si alzano, si ribaltano, poggiano su una libreria.', 'Scrivanie elettriche per lavorare seduti o in piedi, tavoli con ruote che si ribaltano in un gesto e postazioni con il mobile già sotto il piano.', 'elettrica', None),
    ('riunioni', 'Tavoli riunione', 'Da quattro persone a un tavolo lungo quanto serve.', 'Tavoli singoli, rotondi e modulari. I modulari si allungano aggiungendo un elemento centrale.', 'flex', None),
    ('reception', 'Reception e call center', 'Il primo mobile che vede chi entra.', 'Banconi componibili, autoportanti, con il modulo ad altezza 72 cm accessibile a chi è in sedia a rotelle.', 'musa', None),
    ('archiviazione', 'Armadi e archiviazione', 'Armadi, cassettiere, classificatori, spogliatoi.', 'Contenitori con serratura per documenti, posta e oggetti personali. Gli armadi 2898 vanno d’accordo con quasi tutte le linee ufficio.', 'armadi', None),
    ('librerie', 'Librerie', 'Ante scorrevoli, caselle colorate, metallo e legno.', 'Cinque sistemi componibili, dalla casella singola alla parete intera.', 'maxicolor', None),
    ('home-office', 'Home office', 'Un posto di lavoro in 70 centimetri di parete.', 'Scrivanie compatte, postazioni con libreria e mobili per computer e stampante, pensati per la casa e per i piccoli uffici.', 'casa-20070', 'casa'),
    ('ristoro', 'Tavoli alti e area ristoro', 'Per il caffè, la pausa, la riunione in piedi.', 'Tavoli alti 105 cm, punto caffè e carrelli per uffici, bar e sale di accoglienza.', 'tavoli-alti', None),
    ('acustica-sedute', 'Pannelli acustici e sedute', 'Meno rumore, più comodità.', 'Pannelli fonoassorbenti in feltro e tessuto, poltrone direzionali e sedie operative.', 'p:pannelli/stripes_03', 'riunione'),
]

# nome della finitura: file del campione oppure colore
FIN = {
    'Rovere canadese': 'rovere-canadese', 'Frassino toscano': 'frassino-toscano', 'Antracite': 'grigioantracite_ral7016', 'Rovere chiaro': 'rovere', 'Bianco cera': 'bianco', 'Bianco': 'bianco',
    'Faggio': 'faggio', 'Noce chiaro': 'nocechiaro', 'Grigio': 'grigio', 'Nero venato frassino': 'nerofrassino', 'Ciliegio arabis': 'ciliegio_arabis', 'Ciliegio': 'ciliegio_r', 'Noce toscano': '#6b5443',
    'Grigio alluminio': 'grigioallum', 'Bianco lucido': '#fbfbfb', 'Bianco opaco': 'biancoop_ral9010', 'Nero opaco': 'nero-op', 'Effetto cromato': 'cromato', 'Rovere massello': 'rovere', 'Vetro satinato': '#dfe7e8',
    'Azzurro': '#7fb0d6', 'Arancione': '#ee7f22', 'Prugna': '#6d2f55', 'Rosso': '#d3202c', 'Verde': '#a7cf2e', 'Viola': '#8b2c8f', 'Avorio': '#efe6cf', 'Pelle nera': '#1c1b1d', 'Tessuto blu': '#2436a8',
}
# finiture del legno che si possono filtrare nel catalogo
FILTRO_FIN = ['Rovere canadese', 'Rovere chiaro', 'Frassino toscano', 'Noce chiaro', 'Nero venato frassino', 'Ciliegio arabis', 'Faggio', 'Bianco', 'Grigio', 'Antracite']

E1 = 'Pannelli nobilitati melaminici in classe E1, antigraffio e antiriflesso.'
P = []


def p(slug, nome, gamma, riga, testo, misure, piani, foto, gambe=(), listino='', brochure='', istr='', punti=(), novita='', colli=''):
    P.append(dict(slug=slug, nome=nome, gamma=gamma, riga=riga, testo=testo.strip().split('\n'), misure=misure, piani=list(piani), gambe=list(gambe), foto=foto.split(), listino=listino, brochure=brochure, istr=istr, punti=list(punti), novita=novita, colli=colli))


# ------------------------------------------------------------ direzionali
p('aurea', 'Aurea', 'direzionali', 'Un piano spesso 38 mm e due modi di reggerlo: legno o metallo.',
  '''Aurea è la linea direzionale nata nel 2026. I piani hanno spigoli arrotondati e bordi in ABS da 2 mm. Sotto puoi scegliere fianchi in pannello da 38 mm oppure un telaio in metallo antracite da 70×30 mm.
Accanto alla scrivania vanno il ritorno da 90×60 cm o la console con cassetto, che si monta a destra o a sinistra. Armadi, cassettiera e tavolo riunioni hanno le stesse finiture.''',
  [('Scrivania', '180 o 200 × 90 × 74 cm'), ('Ritorno', '90 × 60 × 74 cm'), ('Console', '120 × 50 × 57 cm'), ('Tavolo riunioni', '120 × 110 cm, componibile'), ('Armadi', 'larghezza 90, profondità 46 cm, tre altezze')],
  ['Rovere canadese', 'Frassino toscano'], 'uffici2/aurea_03 uffici2/aurea_02 uffici2/aurea_01 uffici2/aurea_04a uffici2/aurea_06a uffici2/aurea_07 uffici2/aurea_05', ['Antracite'], 'aurea', 'catalogo_IT_2026Aurea', 'aurea',
  ['Legno riciclato oltre il 90%, riciclabile al 100%', 'Certificazione FSC-STD-40-004 V3.1', 'Passaggio dei cavi nei piani di scrivania e tavolo', 'Cassettiera già montata, con chiusura centralizzata'], 'Novità 2026', 'La scrivania da 180 cm con fianchi in legno viaggia in 2 scatole: 90 kg, 0,20 m³.')
p('flora', 'Flora', 'direzionali', 'Piano e fianchi da 38 mm, tutto nello stesso legno.',
  '''Flora è una scrivania piena, con piano e fianchi dello stesso spessore e dello stesso colore. Il mobile di servizio da 160 cm si aggancia a destra o a sinistra e ha due cassetti ampi, uno con serratura, e due vani aperti.
I contenitori sono in grigio alluminio, con ante in ciliegio o nero venato e serratura.''',
  [('Scrivania', '180 o 210 × 90 cm'), ('Mobile di servizio', '160 × 50 cm'), ('Contenitori', '80 × 43 cm, altezza 80, 118,4 o 156,8 cm'), ('Tavolo riunioni', '220 × 100 cm')],
  ['Nero venato frassino', 'Ciliegio arabis'], 'artex/sfondo_flora uffici/flora_06 uffici/flora_02 uffici/flora_03 uffici/flora_08 uffici/flora_07', listino='flora', brochure='4/flora', istr='flora')
p('flora-metal', 'Flora Metal', 'direzionali', 'Lo stesso piano di Flora, su un anello di metallo lucido.',
  '''Le gambe ad anello, in profilo da 70×20 mm con effetto cromo lucido, alleggeriscono un piano da 38 mm. Travi in metallo, bordi in spessore.
Mobile di servizio e contenitori sono quelli della linea Flora e si montano a destra o a sinistra.''',
  [('Scrivania', '180 o 210 × 90 cm'), ('Mobile di servizio', '160 × 50 cm'), ('Contenitori', '80 × 43 cm, altezza 80, 118,4 o 156,8 cm'), ('Tavolo riunioni', '220 × 100 cm')],
  ['Nero venato frassino', 'Ciliegio arabis'], 'copertina/floram_h1280 uffici/floram_01 uffici/floram_02 uffici/floram_03 uffici/floram_04', ['Effetto cromato'], 'flora', '4/flora-metal', 'flora')
p('flora-quattro', 'Flora Quattro', 'direzionali', 'Quattro gambe in acciaio quadro da 70 mm.',
  '''La versione più grafica di Flora: piano da 38 mm e gambe in acciaio a sezione quadrata da 70×70 mm, bianche o nere.
C’è come scrivania singola, con mobile di servizio a destra o a sinistra e come tavolo riunioni a sei gambe.''',
  [('Scrivania', '180 o 210 × 90 cm'), ('Tavolo riunioni', '220 × 100 cm, 6 gambe'), ('Contenitori', '80 × 43 cm, altezza 80, 118,4 o 156,8 cm')],
  ['Nero venato frassino', 'Ciliegio arabis'], 'uffici/flora90611_01 uffici/flora90611_02 uffici/flora90611_03', ['Bianco lucido', 'Nero opaco'], 'flora', '4/flora-quattro', 'flora')
p('giunone', 'Giunone', 'direzionali', 'Fianchi da 100 mm, piano da 60. In noce toscano.',
  '''Piano da 60 mm, fianchi da 100 mm, bordi arrotondati in softforming e un solo colore, il noce toscano. Giunone riempie una stanza da sola.
Il mobile di servizio ha tre cassetti, uno con serratura, un vano aperto e uno chiuso con antina. Contenitori con ante, serratura e ripiani da 25 mm.''',
  [('Scrivania', '180 o 210 × 90 cm'), ('Mobile di servizio', '120 × 55 cm'), ('Contenitori', '90 × 45 cm, altezza 73 o 124,4 cm')],
  ['Noce toscano'], 'banner/sfondo-giunone uffici/giunone_01 uffici/giunone_02 uffici/giunone_03', listino='giunone', brochure='4/giunone', istr='giunone')
p('presto-plus-direction', 'Presto Plus Direction', 'direzionali', 'Piano bicolore, sagomato verso chi siede davanti.',
  '''Una direzionale compatta, con il piano in frassino toscano e avorio e un’ampia curva sul fronte. Si può avere con il mobile di servizio integrato oppure indipendente, su due fianchi.
Il mobile ha due vani e un’anta scorrevole e si monta a destra o a sinistra.''',
  [('Scrivania', '180 × 87 × 74 cm'), ('Con mobile di servizio', '180 × 142 × 74 cm'), ('Mobile di servizio', '130 × 48 cm'), ('Contenitori', '80 × 35 cm, altezza 72, 120 o 180 cm')],
  ['Frassino toscano', 'Avorio'], 'copertina/presto-plus-direction uffici/17130_01 uffici/17130_02 uffici/17130_04 uffici/17130_05 uffici/17130_07', listino='prestoplus-direction', istr='presto-direction', punti=[E1, 'Ante in legno con serratura oppure in vetro'])
# ------------------------------------------------------------ operativi
p('bridge', 'Bridge', 'operativi', 'Gamba quadra da 50 mm, piano da 25. Per chi lavora in gruppo.',
  '''Bridge nasce singola e diventa un bench: quando le scrivanie si uniscono, la gamba centrale arretra e lascia libere le ginocchia di tutti.
Due passacavi per piano, pannello divisorio tra i posti, modesty in metallo e un ritorno da 80×60 cm. Si abbina agli armadi 2898 e ai mobili Flex.''',
  [('Scrivania', '120, 140, 160 o 180 × 80 × 74,6 cm'), ('Bench', 'profondità gamba 168 cm'), ('Ritorno', '80 × 60 cm'), ('Tavolo riunioni', '160 × 120 cm')],
  ['Rovere chiaro', 'Rovere canadese', 'Faggio', 'Bianco cera'], 'uffici/bridge_12 uffici/bridge_10_bianco-gambeantracite uffici/bridge_09_rovere-gambeantracite uffici/bridge_08_bianco-gambeantracite uffici/bridge_01_bianco_gambebianche uffici/bridge_05_rovere uffici/bridge_03_gambebianche uffici/bridge_02', ['Grigio alluminio', 'Bianco lucido', 'Antracite'], 'bridge', '4/bridge', 'bridge',
  [E1, 'Divisorio fonoassorbente alto 39 cm, in vari colori', 'Certificazione ISO 9001'], colli='La scrivania da 160 cm viaggia in 3 scatole: 35,6 kg, 0,17 m³.')
p('blade', 'Blade', 'operativi', 'Un filo d’acciaio da 20 mm e un pannello di legno.',
  '''La gamba di Blade è metà metallo e metà legno: leggera da guardare, rigida da usare. La cassettiera può fare da gamba al ritorno e diventare un mobile di servizio.
Le librerie in acciaio hanno la stessa sezione da 20×20 mm. Vanno sopra i mobili bassi oppure a terra, su piedini regolabili.''',
  [('Scrivania', '120, 140, 160 o 180 × 80 × 74,4 cm'), ('Scrivania stretta', '120 o 140 × 60 cm'), ('Tavolo riunioni', '180 × 110 o 120 × 110 cm'), ('Mobili', 'larghezza 90, altezza 85 o 200 cm'), ('Librerie in acciaio', '90 × 44 cm, altezza 80 o 119 cm')],
  ['Bianco cera', 'Rovere chiaro', 'Antracite'], 'uffici/blade_01 uffici/blade_02 uffici/blade_03 uffici/blade_04 uffici/blade_05_v uffici/blade_07 uffici/blade_06b', ['Antracite', 'Bianco opaco'], 'blade', '4/blade', 'blade')
p('presto', 'Presto', 'operativi', 'Decine di migliaia di scrivanie fatte. Otto finiture, quattro tipi di gamba.',
  '''Presto è la linea più ampia del nostro listino: otto colori di legno, gambe in pannello, a L o tutte in metallo, scrivanie dritte e compact, ritorni, cassettiere e armadi.
Se devi arredare un ufficio intero con un solo listino, parti da qui.''',
  [('Scrivania', '80, 120, 140, 160 o 180 × 80 × 72 cm'), ('Compact', '160 × 100 cm'), ('Ritorno', '80 × 60 cm'), ('Mobili', '80 × 35 cm, altezza 72, 120 o 180 cm')],
  ['Noce chiaro', 'Rovere chiaro', 'Nero venato frassino', 'Bianco', 'Faggio', 'Grigio', 'Frassino toscano', 'Rovere canadese'], 'copertina/presto_rovere_canadese uffici/presto_34 uffici/presto_21 uffici/presto_23 uffici/presto_26 uffici/presto_28 uffici/presto_19 uffici/presto_31 uffici/presto_17 uffici/presto_ritorno_gamba67111_01', ['Grigio alluminio', 'Antracite', 'Bianco opaco', 'Effetto cromato'], 'presto', '4/presto', 'presto',
  [E1, 'Schienale dei mobili nello stesso colore della struttura', 'Ante in pannello o in vetro', 'Imballi in cartone riciclato'], colli='La scrivania da 120 cm con fianchi in legno viaggia in 2 scatole: 36,5 kg, 0,09 m³.')
p('flex', 'Flex', 'operativi', 'Operativa e direzionale nella stessa linea.',
  '''Con Flex arredi la stanza del titolare e l’ufficio accanto senza cambiare linea: scrivanie dritte da 80 a 180 cm, compact, e una direzionale sagomata da 190 cm in rovere.
Le gambe possono essere in pannello, a L con piede in legno o a L tutte in metallo. Si completa con tavoli riunione modulari e tondi, e con una credenza ad ante scorrevoli larga 185 cm.''',
  [('Scrivania', '80, 120, 140, 160 o 180 × 80 × 73 cm'), ('Compact', '160 o 180 × 120 cm'), ('Direzionale', '190 × 96 cm, solo rovere'), ('Armadi', '80 × 46 cm, altezza 73, 136 o 182 cm')],
  ['Rovere chiaro', 'Bianco cera'], 'artex/sfondo_flex uffici/flex_01 uffici/flex_04 uffici/flex_17 uffici/flex_02 uffici/flex_03 uffici/flex_12 uffici/flex_09', ['Grigio alluminio'], 'flex', '4/flex', 'flex', [E1, 'Serratura su ante e cassettiere', 'Piedini regolabili su tutti i fianchi'])
p('skinny', 'Skinny', 'operativi', 'Gambe inclinate in metallo, bordo in rovere.',
  '''Una scrivania che sta bene anche in uno studio o in casa. Le gambe tonde da 50 mm sono bianche o nere, il bordo del piano è sempre in rovere chiaro.
Ci sono anche i tavoli tondi, il ritorno, il bench per due e la versione alta 105 cm. Sul piano si monta il pannello acustico Moody.''',
  [('Scrivania', '80, 120, 140, 160 o 180 × 80 × 74,4 cm'), ('Tavolo tondo', 'diametro 80 o 100 cm'), ('Ritorno', '80 × 60 cm')],
  ['Rovere chiaro', 'Bianco cera', 'Nero venato frassino'], 'uffici/k67_06 uffici/k67_01 uffici/k67_05 uffici/k67_02 uffici/k67_24 uffici/k67_21 uffici/k67_08 uffici/k67_23', ['Bianco opaco', 'Nero opaco'], 'K67-skinny', '4/skinny', 'skinny-woody', colli='La scrivania da 160 cm viaggia in 3 scatole: 0,10 m³.')
p('woody', 'Woody', 'operativi', 'Le stesse linee di Skinny, su gambe di rovere massello.',
  '''Woody ha le gambe in legno vero: sono inclinate, in massello color rovere chiaro, sotto un piano da 22 mm con bordo in rovere.
Si combina con i mobili Flex e Presto, con le librerie ad ante scorrevoli e con i pannelli Moody. C’è anche alta 105 cm.''',
  [('Scrivania', '80, 120, 140, 160 o 180 × 80 × 74,4 cm'), ('Tavolo tondo', 'diametro 80 o 100 cm'), ('Ritorno', '80 × 60 cm')],
  ['Rovere chiaro', 'Bianco cera', 'Nero venato frassino'], 'uffici/k143_04 uffici/k143_01 uffici/k143_02 uffici/k143_03 uffici/k143_06 uffici/k143_07', ['Rovere massello'], 'K143-woody', '4/woody', 'skinny-woody')
p('k73', 'K73', 'operativi', 'Gamba inclinata a sezione trapezoidale, in metallo o con il rovere.',
  '''Due versioni della stessa scrivania: K73 Metal, tutta in metallo bianco, e K73 Wood, metallo bianco con massello di rovere.
Piani da 25 mm, bench a due o più posti e tavolo riunioni da 160×120 cm. Si abbina agli armadi 2898 e alle cassettiere Flex.''',
  [('Scrivania', '80, 120, 140, 160 o 180 × 80 × 72 cm'), ('Allungo', '80 × 60 cm'), ('Tavolo riunioni', '160 × 120 cm')],
  ['Rovere chiaro', 'Bianco cera', 'Faggio'], 'uffici/k73-bench_01 uffici/k73_01 uffici/k73_02 uffici/k73-riunioni_01 uffici/k73-riunioni_02', ['Bianco opaco', 'Rovere massello'], 'K73-metal', '4/k73', 'k73')
p('venere', 'Venere', 'operativi', 'Gamba quadra da 40 mm e nessuna gamba in mezzo.',
  '''Il ritorno si fissa alla struttura della scrivania senza gambe centrali, quindi chi lavora si muove liberamente. Bordi antiurto da 2 mm e piedini regolabili.
Venere si monta anche in file di bench e in postazioni per call center. Esiste profonda 60 cm, per la casa.''',
  [('Scrivania', '140, 160 o 180 × 80 cm')],
  ['Noce chiaro', 'Bianco', 'Nero venato frassino', 'Grigio', 'Faggio', 'Rovere canadese'], 'banner/venere-faggio uffici/venere_18 uffici/venere_12 uffici/venere_13 uffici/venere_15 uffici/venere_17 uffici/venere_04', ['Grigio alluminio'], 'venere-presto4g', '4/venere', '1')
p('venere-inclinata', 'Venere Inclinata', 'operativi', 'La stessa struttura, con le gambe che si aprono verso l’esterno.',
  '''Gambe in metallo bianco da 40×40 mm, inclinate. Il ritorno si aggancia direttamente alla scrivania e i posti si uniscono in bench.
Si completa con i mobili Presto o con gli armadi componibili 2898.''',
  [('Scrivania', '120, 140, 160 o 180 × 80 cm')],
  ['Noce chiaro', 'Bianco', 'Nero venato frassino', 'Grigio', 'Faggio', 'Rovere canadese'], 'uffici/flow_02 uffici/flow_01 uffici/flow_03 uffici/flow_04', ['Bianco opaco'], 'venere-inclinata', '', 'venere-inclinata')
# ------------------------------------------------------------ speciali
p('scrivanie-elettriche', 'Buel, scrivanie elettriche', 'scrivanie-speciali', 'Da 59,5 a 127 cm premendo un tasto.',
  '''Due motori a basso consumo alzano e abbassano il piano in silenzio. Lavori seduto la mattina, in piedi dopo pranzo, e la stessa postazione va bene per persone di altezza diversa.
La versione Top ha display, memoria delle altezze, bluetooth per regolare dal telefono e un promemoria che ti ricorda di alzarti. La versione Base ha due pulsanti. Tutte e due si fermano se incontrano un ostacolo.''',
  [('Piano', '120, 140, 160 o 180 × 80 cm'), ('Altezza', 'da 59,5 a 127 cm'), ('Bench', '2 posti ad altezza indipendente')],
  ['Bianco', 'Rovere chiaro', 'Faggio', 'Rovere canadese'], 'tavoli/scrivania-elettrica-k211_01 tavoli/scrivania-elettrica-k211_bench_01 tavoli/scrivania-elettrica-k211_bench_02 tavoli/scrivania-elettrica-k211_02 tavoli/scrivania-elettrica-k211_bench_03 tavoli/scrivania-elettrica-k201_05 tavoli/scrivania-elettrica-k211_pulsanti.png tavoli/scrivania-elettrica-k211_dimensioni.png', ['Bianco opaco', 'Nero opaco'], 'scrivanie-elettriche-buel', '2/scrivanie-elettriche', '3',
  ['Versione Top certificata UNI EN 527', 'Due motori da 800 N', 'Sensore anticollisione', 'Vano per i cavi sotto il piano'])
p('taxi', 'Taxi', 'scrivanie-speciali', 'Si ribalta di 90 gradi e si mette via.',
  '''Finito il convegno, il piano si ribalta e i tavoli si accostano uno dentro l’altro. Le ruote hanno il freno, il montaggio è semplice.
Per sale corsi, sale stampa, catering e per ogni stanza che deve cambiare uso nella stessa giornata.''',
  [('Tavolo aperto', '120, 140 o 160 × 80 × 74,1 cm')], ['Rovere chiaro', 'Bianco cera'], 'tavoli/tavolo_taxi_05 tavoli/tavolo_taxi_02 tavoli/tavolo_taxi_03 tavoli/tavolo_taxi_01 tavoli/tavolo_taxi_06', ['Bianco opaco'], 'taxi', '2/taxi', '3', ['Ribaltamento frizionato, con sforzo regolabile', 'Ruote con freno', 'Kit di ganci per unire i piani'], colli='Il tavolo da 120 cm viaggia in 3 scatole: 26,5 kg, 0,08 m³.')
p('19130', '19130', 'scrivanie-speciali', 'La scrivania che poggia sulla sua libreria.',
  '''Da una parte due gambe inclinate, in rovere massello o in metallo. Dall’altra una libreria ad ante scorrevoli che regge il piano e tiene in ordine le carte.
Per uno spazio più piccolo c’è la 20080, con piano da 130×60 cm.''',
  [('Piano', '160 × 80 × 81 cm'), ('Libreria', '120 × 35 × 79 cm'), ('Profondità totale', '140 cm')], ['Bianco cera', 'Rovere chiaro'], 'prodotti/19130_k143 prodotti/19130_k67', ['Rovere massello', 'Bianco opaco', 'Nero opaco'], '19130', '2/19130', '3')
# ------------------------------------------------------------ riunioni
p('tavolo-aurea', 'Tavolo Aurea', 'riunioni', 'Quattro persone, un piano da 38 mm.',
  '''Il tavolo per i colloqui e le riunioni brevi, accanto alla scrivania Aurea. Passacavi centrale di serie.
Accostando più tavoli ottieni la lunghezza che ti serve.''',
  [('Tavolo', '120 × 110 × 74 cm')], ['Frassino toscano', 'Rovere canadese'], 'tavoli/aurea_tavolo_01 tavoli/aurea_tavolo_02 tavoli/aurea_tavolo_03', listino='aurea', brochure='catalogo_IT_2026Aurea', istr='aurea', novita='Novità 2026')
p('tavolo-bridge', 'Tavolo Bridge 15021', 'riunioni', 'Da 120 a 480 cm con la stessa gamba.',
  '''Piano da 25 mm e gambe in metallo da 50×50 mm. Con la gamba intermedia arretrata i tavoli si uniscono in lunghezze da 240, 320, 360 o 480 cm.
Il tavolo da 160 cm ha al centro un passacavi rettangolare da 41×10 cm.''',
  [('Tavolo', '160 × 120 o 120 × 120 cm'), ('Composizioni', '240, 320, 360 o 480 × 120 cm')], ['Rovere chiaro', 'Bianco cera', 'Rovere canadese'], 'uffici/bridge_15021-120_x2 uffici/bridge_15021_x2_rovere uffici/bridge_15021_x2_bianco uffici/bridge_15021_rovere uffici/bridge_15021-120_rovere', ['Grigio alluminio', 'Bianco lucido', 'Antracite'], 'bridge', '2/tavolo-15021', 'bridge')
p('tavolo-flora', 'Tavolo Flora', 'riunioni', 'Due metri e venti, per la sala del consiglio.',
  '''Piano da 38 mm, con gambe nello stesso legno oppure ad anello in metallo lucido, come nella linea Flora Metal.
Si abbina a scrivanie e contenitori della stessa linea.''',
  [('Tavolo', '220 × 100 × 74 cm')], ['Nero venato frassino', 'Ciliegio arabis'], 'uffici/flora_07 uffici/floram_04 uffici/floram_05 uffici/flora_05 uffici/flora90611_03', ['Effetto cromato', 'Bianco lucido', 'Nero opaco'], 'flora', '2/tavolo-riunioni-flora', 'flora')
p('tavoli-presto', 'Tavoli Presto', 'riunioni', 'Si allungano di 110 cm alla volta.',
  '''Il TR-220 parte da 220 cm. Inserendo moduli centrali arriva a 330, 440 e oltre.
Il 60121 è rotondo, 120 cm di diametro, per quattro persone.''',
  [('TR-220', '220 × 110 × 72 cm'), ('Modulo centrale', '110 × 110 cm'), ('60121', 'diametro 120 cm')], ['Noce chiaro', 'Nero venato frassino', 'Grigio', 'Bianco', 'Faggio', 'Rovere chiaro', 'Frassino toscano', 'Rovere canadese'], 'prodotti/tr220_01 prodotti/tr220_02 prodotti/tr220_03 prodotti/60121_01 prodotti/60121_02', listino='presto', brochure='2/tavoli-riunioni-presto', istr='2', punti=['Rovere e frassino solo sul tavolo rotondo 60121'])
p('pr-10', 'Tavoli rotondi PR', 'riunioni', 'Una base a disco e un piano da 80, 100 o 120.',
  '''Per una riunione in tre, per la pausa caffè, per la sala d’attesa. Base a tulipano in grigio alluminio per tutte le misure, oppure gambe in pannello a croce sui diametri 100 e 120.
Si abbina alle linee Flex e Bridge.''',
  [('Piano', 'diametro 80, 100 o 120 cm')], ['Rovere chiaro', 'Bianco cera'], 'prodotti/PR10_rovere prodotti/PR10_bianco prodotti/PR10_PRPC_rovere', ['Grigio alluminio'], 'flex', '2/tavoli-riunioni-flex-tondi', 'flex')
# ------------------------------------------------------------ reception
p('musa', 'Musa', 'reception', 'Ogni modulo sta in piedi da solo.',
  '''Ogni elemento di Musa è autoportante: aggiungi un modulo, giri l’angolo, sposti tutto dopo un anno.
Tra piano di lavoro e appoggio superiore ci sono 42,8 cm, abbastanza per monitor grandi. Il modulo ad altezza 72 cm accoglie anche chi arriva in sedia a rotelle.''',
  [('Moduli', 'larghezza 80, 120 o 140 cm, più angolo'), ('Profondità', '76 cm'), ('Altezza', '117 cm, modulo basso 72 cm')], ['Nero venato frassino', 'Ciliegio arabis', 'Bianco'], 'copertina/musa-bianca prodotti/musa_05 prodotti/musa_04 prodotti/musa_07_bianca prodotti/musa_03 prodotti/musa_06', listino='receptionmusa', brochure='2/musa', istr='2', punti=['Piani da 22 mm con bordi in spessore', 'Piedini regolabili in altezza'])
p('17110', 'Bancone 17110', 'reception', 'Un bancone intero in 142 cm.',
  '''Per il negozio, lo studio, il piccolo ingresso. Piano di lavoro sagomato da 25 mm, sopralzo, contenitore con anta e serratura, passaggio dei cavi già predisposto.''',
  [('Bancone', '142,5 × 83 × 117 cm')], ['Frassino toscano', 'Rovere chiaro', 'Bianco cera'], 'prodotti/17110_13 prodotti/17110_04 prodotti/17110_02 prodotti/17110_11 prodotti/17110_09_rovere prodotti/17110_10_rovere', listino='17110', brochure='2/bancone-17110', istr='2')
p('reception-presto', 'Reception Presto', 'reception', 'Il bancone che si aggiunge alle scrivanie Presto.',
  '''Frontali e sopralzi da montare davanti a una scrivania Presto. L’angolo ha il frontale in lamiera verniciata grigio alluminio, il top è spesso 28 mm.''',
  [('Moduli', 'larghezza 80, 140 o 160 cm, più angolo')], ['Noce chiaro', 'Grigio'], 'prodotti/reception_02 prodotti/reception_03 prodotti/reception_04 prodotti/reception_05', listino='receptionpresto', brochure='2/reception-presto', istr='2')
p('call-center', 'Call Center', 'reception', 'Postazioni affiancate, una accanto all’altra.',
  '''Per centralini, assistenza e accoglienza. Fianchi sagomati alti 120 cm che separano i posti senza chiuderli. Si abbina alla linea Presto.''',
  [('Postazione', '90 o 125 × 80 × 120 cm')], ['Noce chiaro', 'Grigio'], 'prodotti/callcenter_01 prodotti/callcenter_02', listino='callcenter', istr='2')
# ------------------------------------------------------------ archiviazione
p('armadi-2898', 'Armadi 2898', 'archiviazione', 'Tre altezze, otto colori di ante, ripiani da 25 mm.',
  '''L’armadio che completa quasi tutte le nostre linee. Struttura da 18 mm, ripiani da 25, schienale rigido da 10: è fatto per i raccoglitori pieni.
Le ante sono in legno con serratura o in vetro satinato e si combinano con cinque colori di struttura. Dal 2025 ci sono anche l’altezza media da 123 cm e la struttura antracite.''',
  [('Armadi', '90 × 46 cm, altezza 85, 123 o 200 cm'), ('Armadio stretto', '45 × 46 × 200 cm'), ('Sopralzo', 'altezza 40 cm')], ['Bianco cera', 'Noce chiaro', 'Rovere chiaro', 'Grigio', 'Antracite', 'Faggio', 'Rovere canadese', 'Frassino toscano', 'Vetro satinato'],
  'archiv/2898_antracite_01 archiv/2898_rovere_21 archiv/2898_bianco_21 archiv/2898_roverecanadese archiv/2898_armb_roverecanadese archiv/2898_antracite_02 copertina/2898_frassino archiv/2898_noce', listino='armadi-componibili-2898', brochure='4/armadi2898', istr='armadi', punti=['Raccoglitori fino a 36 cm di altezza', 'Struttura in bianco, noce chiaro, rovere chiaro, grigio o antracite', 'Piedini regolabili'], colli='L’armadio basso con ante viaggia in 2 scatole: 46,8 kg, 0,10 m³.')
p('cons', 'Cons', 'archiviazione', 'Un mobile di servizio che regge la scrivania.',
  '''Sta da solo o fa da gamba a una scrivania Bridge o K73, a destra o a sinistra. Con due Cons si costruisce un bench.
Tre vani, un’antina che si monta dove preferisci, piedini alti 15 cm.''',
  [('Mobile', '140 × 50 × 57 cm')], ['Bianco cera'], 'prodotti/cons_01b prodotti/cons_02 prodotti/cons_04 prodotti/cons_03 prodotti/cons_07 prodotti/cons_05', listino='cons', istr='bridge')
p('maximail', 'Maximail', 'archiviazione', 'Una casella per ogni collega.',
  '''Mobile a caselle con antine e serratura. Nella parte alta dell’anta c’è una fessura per infilare i documenti, come in una buca delle lettere.
Tre, sei o nove caselle, con le ante anche colorate.''',
  [('9 caselle', '119 × 40 × 121,6 cm'), ('6 caselle', '80 × 40 × 121,6 cm'), ('3 caselle', '41 × 40 × 121,6 cm')], ['Bianco', 'Grigio alluminio', 'Rovere chiaro', 'Rosso', 'Verde', 'Viola'], 'librerie/maximail_01 librerie/maximail_02 librerie/maximail_rosso librerie/maximail_violetto', listino='maximail', brochure='2/maximail', istr='maximail')
p('filing', 'Filing 2764', 'archiviazione', 'Cartelle sospese, un cassetto alla volta.',
  '''Classificatore a due, tre o quattro cassetti per cartelle sospese con interasse 33 o 39 cm. La serratura chiude tutto insieme e il sistema antiribaltamento lascia aprire un solo cassetto per volta.''',
  [('Classificatore', '49 × 55 cm, 2, 3 o 4 cassetti')], ['Noce chiaro', 'Faggio'], 'archiv/2764_01 archiv/2764_05 archiv/2764_03_faggio archiv/2764_04_faggio', listino='2764', brochure='2/2764', istr='6')
p('cassettiere', 'Cassettiere', 'archiviazione', 'Con ruote, ad altezza scrivania, già montate o in kit.',
  '''La 17020 ha tre cassetti, oppure un cassetto e un classificatore con quinta ruota antiribaltamento. Il primo cassetto ha la serratura e i frontali possono essere colorati.
Le cassettiere Presto, Flex e Flora hanno le finiture delle loro linee. Alcune hanno la stessa altezza della scrivania e la allungano.''',
  [('17020', '41 × 50 × 52,2 cm'), ('Presto con ruote', '43 × 52 × 59,5 cm'), ('Presto altezza scrivania', '43 × 60 o 80 × 72 cm'), ('Flex con ruote', '40 × 60 × 60 cm'), ('Flex altezza scrivania', '40 × 80 × 73 cm')], ['Faggio', 'Ciliegio', 'Grigio', 'Bianco', 'Rovere chiaro', 'Rosso', 'Verde', 'Prugna'],
  'cassettiere/17020-3T-rovere cassettiere/17020-3T-bianco-rosso cassettiere/17020-3T-bianco-verde cassettiere/17020-3T-faggio cassettiere/17020-2T-bianco cassettiere/17020-3T-bianco-prugna', listino='cassettiere17020', istr='6')
p('vestiaire', 'Vestiaire', 'archiviazione', 'L’armadietto dello spogliatoio, in legno.',
  '''Per spogliatoi, palestre, centri benessere e magazzini. Bastone appendiabiti, vano per le scarpe, serratura e schienale forato perché l’aria circoli. Più armadi si uniscono in fila.
Nel 2026 arrivano quattro versioni nuove, da una a quattro ante, con struttura bianca e ante in bianco, rovere chiaro, faggio o rovere canadese, alte 184,8 cm.''',
  [('2623, due posti', '40 × 52 × 185 cm'), ('2624, un posto', '33 × 52 × 185 cm')], ['Noce chiaro', 'Grigio'], 'archiv/2623-2624_tuttonoce archiv/2624_01 archiv/2623_grigio archiv/2624_grigio_aperto archiv/2623_tuttonoce', listino='vestiaires', brochure='2/2623-2624', istr='6', novita='Nuovi modelli', colli='L’armadio a due posti viaggia in 2 scatole: 60,5 kg, 0,14 m³.')
# ------------------------------------------------------------ librerie
p('tetris', 'Tetris', 'librerie', 'Ante che scorrono dove vuoi tu.',
  '''Cinque, tre o due ante scorrevoli su una struttura bianca o in rovere. Le sposti e la parete cambia disegno ogni volta.
La versione bassa, da 79 cm, è la stessa che regge le scrivanie 19130 e 20080.''',
  [('17060, 5 ante', '120 × 35 × 190,6 cm'), ('17065, 3 ante', '120 × 35 × 116,2 cm'), ('17066, 2 ante', '120 × 35 × 79 cm')], ['Bianco cera', 'Rovere chiaro', 'Antracite'], 'librerie/17060-65_01 librerie/17060_05 librerie/17065_04 librerie/17066_05 librerie/17060_06 librerie/17065_03', listino='tetris', brochure='2/tetris', istr='librerie')
p('maxicolor', 'Maxicolor', 'librerie', 'Caselle da riempire di libri, o di colore.',
  '''Moduli da tre, sei o nove caselle, più uno scalare, che si sovrappongono. Dentro ogni casella puoi mettere un’antina o un cassetto, scegliendo fra dodici colori e il vetro satinato.
Ospita raccoglitori commerciali fino a 32,4 cm.''',
  [('Moduli', '3, 6 o 9 caselle, 6 scalare')], ['Bianco', 'Noce chiaro', 'Grigio alluminio', 'Faggio', 'Nero venato frassino', 'Rovere chiaro', 'Azzurro', 'Arancione', 'Prugna', 'Rosso', 'Verde', 'Viola', 'Vetro satinato'], 'artex/sfondo_maxicolor librerie/maxicolor_06 librerie/maxicolor_01 librerie/maxicolor_09_700 librerie/maxicolor_10_700 librerie/maxicolor_04 librerie/maxicolor_05', listino='maxicolor', brochure='2/maxicolor', istr='librerie', punti=['Struttura e schienali in sei colori, antine e cassetti in dodici'])
p('doe', 'Doe', 'librerie', 'Un telaio da 20 mm, tre altezze, infinite pareti.',
  '''Tubolare d’acciaio, ripiani in legno. Le librerie Doe si uniscono con un fianco intermedio, anche quando le altezze sono diverse. Lo schienale si mette nel vano che preferisci.''',
  [('Doe 200', '90 × 44 × 200 cm'), ('Doe 161', '90 × 44 × 161 cm'), ('Doe 122', '90 × 44 × 122 cm')], ['Bianco cera', 'Rovere chiaro', 'Antracite'], 'librerie/doe-compo-1 librerie/doe-compo-2 librerie/doe200_03 librerie/doe161_02 librerie/doe122_01 librerie/doe200_03x2', ['Antracite', 'Bianco opaco'], 'librerie-doe', '', 'librerie-doe')
p('protocollo', 'Protocollo', 'librerie', 'Ripiani da 22 mm per i classificatori alti.',
  '''Trentasei centimetri fra un ripiano e l’altro, la misura dei classificatori tipo protocollo. Si aggiungono due cassetti, ante alte o basse con serratura.''',
  [('Alta', '76 o 40 × 32 × 196 cm'), ('Bassa', '76 o 40 × 32 × 81,5 cm')], ['Noce chiaro', 'Bianco'], 'librerie/protocollo_13 librerie/protocollo_11 librerie/protocollo_10 librerie/protocollo_12', listino='protocollo', istr='librerie')
p('15110', '15110 e 15115', 'librerie', 'Un metro di larghezza, schienale da 18 mm.',
  '''Librerie a giorno per l’ufficio e per la casa. Ripiani fissi bianchi, schienale pieno nel colore della libreria e antine opzionali. Stanno bene con le scrivanie Presto.''',
  [('15110', '100 × 38,6 × 198 cm'), ('15115', '100 × 38,6 × 123,6 cm')], ['Rovere chiaro', 'Bianco'], 'librerie/15110_compo_700 librerie/15110_rovere_700 librerie/15110_bianco_700 librerie/15115_rovere_700', listino='librerie-15110-15115', brochure='2/15110-15115', istr='librerie')
# ------------------------------------------------------------ home office
p('20060', '20060', 'home-office', 'Due cassetti, quattro gambe inclinate.',
  '''Una scrivania leggera, che sta bene anche in soggiorno. Piano bianco e rovere da 22 mm, due cassetti sotto il piano, gambe in massello o in metallo.''',
  [('Scrivania', '120 × 68 × 74 cm')], ['Bianco', 'Rovere chiaro'], 'home-office/20060_01 home-office/20060_02', ['Rovere massello', 'Bianco opaco', 'Nero opaco'], '20060', '2/20060', '4')
p('20070', '20070', 'home-office', 'Con il ripiano per il monitor.',
  '''Il ripiano rialzato porta lo schermo all’altezza degli occhi e libera il piano. Sotto ci sono due cassettini e un vano aperto.''',
  [('Scrivania', '120 × 60 × 74 cm')], ['Bianco', 'Rovere chiaro'], 'home-office/20070_01 home-office/20070_02', ['Rovere massello', 'Bianco opaco', 'Nero opaco'], '20070', '2/20070', '4')
p('21050', '21050', 'home-office', 'Cinquanta centimetri di profondità, due cassetti.',
  '''Linee dritte e pulite per un ingresso, una camera, un angolo del soggiorno. I cassetti corrono su guide metalliche.''',
  [('Scrivania', '120 × 50 × 74 cm')], ['Rovere chiaro', 'Bianco'], 'home-office/21050_bianco home-office/21050_rovere home-office/21050_03 home-office/21050_04', listino='21050', brochure='2/21050', istr='4')
p('20080', '20080', 'home-office', 'Scrivania e libreria in un mobile solo.',
  '''La sorella piccola della 19130. Il piano da 130 cm poggia su una libreria ad ante scorrevoli, dall’altra parte ci sono due gambe inclinate.''',
  [('Piano', '130 × 60 × 81 cm'), ('Libreria', '120 × 35 × 79 cm'), ('Profondità totale', '120 cm')], ['Bianco', 'Rovere chiaro'], 'prodotti/19130_k67 prodotti/19130_k143', ['Rovere massello', 'Bianco opaco', 'Nero opaco'], '20080', '2/20080', '3', ['Le foto mostrano la 19130, uguale nella forma e più grande'])
p('20150-bx', '20150 BX', 'home-office', 'Chiusa è una libreria. Aperta è una scrivania.',
  '''Un piano scorrevole e ribaltabile su una piccola libreria in metallo nero. A fine giornata lo chiudi e restano 37 centimetri di mobile.''',
  [('Chiusa', '70 × 37,2 × 72,4 cm'), ('Aperta', '70 × 70 × 72,4 cm')], ['Bianco', 'Rovere chiaro'], 'home-office/20150_rovere_aperto home-office/20150_04 home-office/20150_05 home-office/20150_03 home-office/20150_06', ['Nero opaco'], '20150BX', '', '4')
p('2767-bx', '2767 BX', 'home-office', 'Un piano di legno che entra in una libreria di metallo.',
  '''Postazione compatta con la libreria a fianco, a portata di mano. Struttura in metallo nero da 20×20 mm, due ripiani, piedini regolabili.''',
  [('Postazione', '140 × 69 × 72,4 cm')], ['Bianco', 'Rovere chiaro', 'Nero venato frassino'], 'home-office/2767bx_01 home-office/2767bx_02 home-office/2767bx_03', ['Nero opaco'], '2767BX', '2/2767-bx', '4')
p('2767', '2767', 'home-office', 'La scrivania che esce da una libreria Maxicolor.',
  '''Il piano si fissa con staffe in metallo a una libreria Maxicolor da sei o nove caselle. Antine e cassetti si scelgono nei colori Maxicolor.''',
  [('Scrivania', '140 × 69 × 72 cm')], ['Nero venato frassino', 'Bianco', 'Rovere chiaro'], 'home-office/2767_amb_01 home-office/2767_07 home-office/2767_02 home-office/2767_10 home-office/2767_09 home-office/2767_05', listino='2767', brochure='2/2767', istr='4')
p('venere-p60', 'Venere P60', 'home-office', 'Venere, profonda 60 centimetri.',
  '''La scrivania con gamba quadra da 40 mm, ridotta per le stanze piccole. Piano bianco in melaminico antibatterico e ritorno opzionale con piede centrale.''',
  [('Scrivania', '120 o 140 × 60 × 73 cm'), ('Ritorno', '60 × 35 cm')], ['Bianco'], 'home-office/venere-p60_01 home-office/venere-p60_02', ['Bianco opaco'], 'venere60', '2/venere-p60', '1')
p('2773', '2773', 'home-office', 'Scrivania, ritorno e cassettiera, tutto compreso.',
  '''Un ufficio completo in un articolo: scrivania da 120 cm, ritorno da 120 e cassettiera con ruote.''',
  [('Scrivania', '120 × 60 × 72 cm'), ('Ritorno', '120 × 50 cm'), ('Ingombro', '170 × 120 cm')], ['Rovere chiaro', 'Frassino toscano'], 'home-office/2773_rovere home-office/2773_frassino', listino='2773', istr='4')
p('2730', '2730', 'home-office', 'Una postazione ad angolo in due scatole.',
  '''Scrivania, angolo sagomato e ritorno, con due cassetti sotto il piano. Ritorno e cassettiera si montano a destra o a sinistra.''',
  [('Ingombro', '183 × 132 × 72 cm'), ('Scrivania', '123 × 60 × 72 cm'), ('Ritorno', '72 × 60 × 72 cm')], ['Noce chiaro'], 'home-office/2728_02', listino='2730', istr='4', colli='Tutta la composizione viaggia in 2 scatole.')
p('echo-140', 'Echo 140', 'home-office', 'Postazione per computer con cassetto e vano chiuso.',
  '''Piano da 140 cm, ripiano estraibile per la tastiera, posto per il computer e un vano con anta.''',
  [('Postazione', '140 × 57 × 75 cm')], ['Frassino toscano', 'Noce chiaro', 'Bianco', 'Arancione', 'Verde'], 'pcomp/echo140_fr pcomp/echo140_noce pcomp/echo140_bianco-verde pcomp/echo140_bianco-arancio', listino='workstation', brochure='2/echo140', istr='pcomputer')
p('60006', 'Portacomputer 60006', 'home-office', 'Computer, schermo e stampante su quattro ruote.',
  '''Il discendente diretto dei primi mobili per computer che abbiamo fatto alla fine degli anni Ottanta. Ripiano estraibile per la tastiera, posto per il computer e per la stampante.''',
  [('Mobile', '92 × 45 × 76 cm')], ['Noce chiaro', 'Nero venato frassino', 'Grigio'], 'pcomp/60006 pcomp/60006_nero pcomp/60006_grigio', listino='workstation', brochure='2/portacomputer-60006', istr='pcomputer')
p('multifunzione', 'Mobili per stampante 2454 e CD 621', 'home-office', 'Un posto per la stampante, con le ruote.',
  '''Il 2454 ha due vani aperti per stampante, scanner e classificatori. Il CD 621 è un mobile chiuso da due ante, robusto abbastanza per una fotocopiatrice.''',
  [('2454', '56 × 60 × 70,5 cm'), ('CD 621', '68 × 53 × 60 cm')], ['Noce chiaro', 'Grigio'], 'pcomp/2454_01 pcomp/2454_02 pcomp/cd621noce pcomp/cd621gr', listino='workstation', brochure='2/2454', istr='pcomputer')
# ------------------------------------------------------------ ristoro
p('skinny-alti', 'Tavoli alti Skinny', 'ristoro', 'Un metro e cinque, per lavorare in piedi.',
  '''Gli stessi piani di Skinny su gambe in metallo più lunghe. Per una riunione veloce, un posto di lavoro alternativo, un bar o una sala comune.''',
  [('Tavolo', '80, 120, 140, 160 o 180 × 80 × 105 cm'), ('Tondo', 'diametro 80 o 100 cm')], ['Bianco', 'Rovere chiaro', 'Nero venato frassino'], 'uffici/k67_13 uffici/k67_12 uffici/k67_11 uffici/k67_15 uffici/k67_14', ['Bianco opaco', 'Nero opaco'], 'K67-skinny-tavolialti', '2/tavoli-alti-skinny', 'skinny-woody')
p('woody-alti', 'Tavoli alti Woody', 'ristoro', 'Alti 105 cm, con le gambe in rovere.',
  '''La versione calda del tavolo alto: gambe inclinate in massello color rovere chiaro. Rettangolare o tondo.''',
  [('Tavolo', '80, 120, 140, 160 o 180 × 80 × 105 cm'), ('Tondo', 'diametro 80 o 100 cm')], ['Bianco', 'Rovere chiaro', 'Nero venato frassino'], 'uffici/k143_11 uffici/k143_12 uffici/k143_13 uffici/k143_14', ['Rovere massello'], 'K143-woody-tavolialti', '2/tavoli-alti-woody', 'skinny-woody')
p('15093', 'Tavoli alti 15093 e 15092', 'ristoro', 'Sei o quattro posti, con la barra per i piedi.',
  '''Piano e fianchi pieni da 25 mm, bordo antiurto e barra poggiapiedi in metallo. Per bar, bistrot e mense.''',
  [('15093, 6 posti', '160 × 70 × 105 cm'), ('15092, 4 posti', '110 × 70 × 105 cm')], ['Bianco cera', 'Faggio'], 'prodotti/15093-15092_bianco prodotti/15093-15092_faggio', listino='tavoli-alti-15092-93', brochure='2/tavoli-alti-15092', istr='ristorazione')
p('punto-ristoro', 'Punto Ristoro 2872', 'ristoro', 'L’angolo del caffè, con la serratura.',
  '''Un mobile per macchina del caffè, bicchieri e bottiglie, con cassetto e sportello. Si allunga e si alza con due elementi in più. Accanto ci sta il carrello 2851, con le ruote.''',
  [('Punto Ristoro', '60 × 45 × 84 cm'), ('Allungo', '60 × 45 × 84 cm'), ('Sopralzo', '60 × 24 × 50 cm'), ('Carrello 2851', '70 × 44 × 73 cm')], ['Noce chiaro', 'Bianco'], 'prodotti/ristorazione_03 prodotti/2872puntoristoro prodotti/2872conallungo prodotti/2872consopralzo prodotti/carrello', listino='punto-ristoro', brochure='2/punto-ristoro', istr='ristorazione')
# ------------------------------------------------------------ acustica e sedute
p('moody', 'Moody', 'acustica-sedute', 'Spegne il rumore fra una scrivania e l’altra.',
  '''Pannelli fonoassorbenti in fibra di poliestere, fatti con materiale riciclato e rivestiti in tessuto o feltro. Si fissano alla scrivania, alla parete o al soffitto.
Le cartelle colore sono due, Feltro e Mirage.''',
  [('Per scrivania', '120, 140 o 160 × 40 cm'), ('Piccolo', '80 × 29,5 cm')], [], 'prodotti/moody_04 prodotti/moody_07 prodotti/moody_06 prodotti/moody_01 prodotti/moody_10 prodotti/moody_11 prodotti/moody_08 pannelli/finiture-moody-feltro2026 pannelli/finiture-moody-mirage2026', listino='moody', istr='moody')
p('stripes', 'Stripes', 'acustica-sedute', 'Feltro a righe, dal PET riciclato.',
  '''Uno schermo acustico in feltro ricavato in buona parte da PET riciclato. Va sulle scrivanie singole e sui bench. La versione a terra divide gli spazi senza costruire pareti.''',
  [('Per scrivania', 'altezza 40 cm')], [], 'pannelli/stripes_03 pannelli/stripes_01 pannelli/stripes_04 pannelli/stripes_02 pannelli/stripes_08 pannelli/stripes_06', istr='moody')
p('sedute', 'Sedute', 'acustica-sedute', 'Dalla poltrona in pelle alla sedia impilabile.',
  '''Andromeda è la poltrona direzionale in pelle, con elevazione a gas e schienale oscillante. Titan e Saturno sono le operative, con schienale regolabile e braccioli compresi. Titan ha anche il supporto lombare e il meccanismo syncro.
Daisy è la sedia per visitatori e riunioni: struttura in acciaio nero, impilabile, con o senza braccioli.''',
  [], ['Pelle nera', 'Tessuto blu'], 'sedute/andromeda sedute/titan sedute/saturno sedute/daisy-br sedute/daisy')

# sul sito attuale sono segnati come in esaurimento o a disponibilità limitata
ULTIMI = [('Mercurio', 'linea operativa in ciliegio e grigio alluminio'), ('Zen', 'scrivanie da 120 e 140 × 60 cm, rovere e bianco'), ('Librerie Eco', 'altezza 73 e 123 cm, noce chiaro o bianco'), ('Banco 17050', 'banco da studio per ragazzi, in quattro colori'), ('Angolo Maxicolor', 'elemento ad angolo, noce chiaro'), ('Divisori Free Standing', 'pareti divisorie in tessuto sfoderabile')]

STORIA = [  # anni, titolo, testo, foto
    ('1959', 'Nasce Artarredi', 'Ad agosto, a Poggibonsi, mentre la Valdelsa diventa una terra di mobilieri. I primi prodotti sono piccoli mobili bar. Si vendono già smontati.', []),
    ('1961', 'La Francia e gli Stati Uniti', 'Due anni dopo la fondazione partono le prime esportazioni. Un mobile smontato occupa poco spazio e arriva lontano.', []),
    ('Anni 70', 'Il televisore vuole le ruote', 'Ci specializziamo nei carrelli porta TV in metallo, legno e vetro, e nei piccoli mobili con le antine.', ['rivoli_1', 'murano_1']),
    ('Anni 80', 'Arriva l’Hi-Fi', 'Giradischi, amplificatore, piastra: gli impianti si dividono in pezzi e chiedono un mobile che li contenga. Per diversi anni è una parte importante della nostra produzione.', ['mobile-hifi-ar721_1', 'mobile-hifi-h720_1', 'mobile-hifi-idea', 'mobile-hifi_ac213']),
    ('Fine anni 80', 'Il primo mobile per il computer', 'Compaiono i primissimi computer e disegniamo un mobiletto adatto. Seguono decine di modelli, con il posto per monitor, tastiera, stampante e casse. Li facciamo ancora.', ['mobile-pc-cd64_1', 'porta-pc-cd200', 'cdonda', 'cd300']),
    ('Anni 90', 'Televisore, videoregistratore, lettore', 'Artexport nasce per distribuire i mobili Artarredi. In casa gli apparecchi si moltiplicano e i mobili TV crescono, laccati e in melaminico, per tenerli tutti insieme.', ['mobile-tv-stage', 'mobile-tv-fos_1', 'mobile-tv-logo_1', 'mobile-tv-best']),
    ('Verso il 2000', 'Dalla casa all’ufficio', 'Scrivanie con ritorno, cassettiere, contenitori. Con macchine nuove nascono le prime serie per ufficio, poi la direzionale S-300. Nel 1998 arriva la certificazione ISO 9001.', ['s300_w', 'ufficio_s25_w', 'ufficio_01_noce', 'ufficio_s23_1']),
    ('Anni 2000', 'Presto', 'La linea operativa più longeva: ne abbiamo fatte decine di migliaia. È ancora a listino, in otto finiture.', ['presto']),
    ('Dal 2010', 'Flora, Bridge, Musa, Taxi', 'Direzionali con piani da 38 mm, scrivanie bench, reception autoportanti, tavoli che si ribaltano. Il catalogo copre l’ufficio intero.', ['flora', 'bridge_rovere', 'musa', 'tavolo_taxi']),
    ('2026', 'Aurea', 'L’ultima linea direzionale, in rovere canadese o frassino toscano. La scrivania con i fianchi in legno arriva in due scatole.', []),
]

NEWS = [
    ('aurea', '10 luglio 2026', 'Aurea, la nuova linea direzionale', 'aurea-metallo', ['Aurea unisce piani da 38 mm e linee essenziali. È pensata per la stanza di chi dirige.', 'Le scrivanie sono profonde 90 cm e lunghe 180 o 200, alte 74. La struttura può essere in legno o in metallo antracite.'], 'prodotti/aurea.html', 'Vedi la linea Aurea'),
    ('pcon', '16 dicembre 2025', 'I nostri mobili sono su pCon', 'aurea-luce', ['Gli articoli più rappresentativi di Artexport sono ora sulla piattaforma pCon, nelle applicazioni Planner, Box e Basket.', 'pCon è una suite professionale gratuita per progettare e configurare interni in 3D. Rivenditori e progettisti possono inserire i nostri arredi nei loro ambienti in autonomia.'], 'rivenditori.html#pcon', 'Come usare pCon'),
    ('vestiaires', '1 dicembre 2025', 'In arrivo quattro nuovi armadi spogliatoio', 'vestiaires', ['Nel 2026 escono i nuovi Vestiaires: modelli 2625, 2626, 2627 e 2628, a una, due o quattro ante, in modulo singolo o doppio.', 'La struttura è bianca, le ante sono in bianco, rovere chiaro, faggio o rovere canadese. Altezza 184,8 cm.'], 'prodotti/vestiaire.html', 'Vedi gli armadi Vestiaire'),
    ('tavolo-bridge-120', '27 novembre 2025', 'Tavolo riunioni Bridge, ora anche 120 × 120', 'p:uffici/bridge_15021-120_x2', ['Il tavolo riunioni Bridge 15021 si aggiunge nella misura 120 × 120 cm, senza il passacavi rettangolare al centro.', 'La struttura è la stessa, in metallo da 50 × 50 mm. Con la versione intermedia si uniscono più tavoli.'], 'prodotti/tavolo-bridge.html', 'Vedi il tavolo Bridge'),
    ('armadi-2898', '26 giugno 2025', 'Armadi 2898, due moduli nuovi e l’antracite', 'p:archiv/2898_antracite_01', ['La serie 2898 si allarga con l’armadio medio alto 123 cm e con l’armadio alto largo 45 cm.', 'Strutture e ante sono disponibili anche in antracite.'], 'prodotti/armadi-2898.html', 'Vedi gli armadi 2898'),
    ('stripes', '12 novembre 2024', 'Pannelli divisori Stripes', 'p:pannelli/stripes_03', ['Stripes è un pannello acustico per scrivania in feltro, ricavato in buona parte da PET riciclato.', 'Quelli alti 40 cm si montano sulle scrivanie singole e sui bench. C’è anche la versione autoportante a terra.'], 'prodotti/stripes.html', 'Vedi i pannelli Stripes'),
    ('doe', '9 luglio 2024', 'Doe, librerie componibili in metallo', 'p:librerie/doe-compo-1', ['Tre altezze, 200, 161 e 122 cm, e un profilo in acciaio da 20 × 20 mm. Le librerie Doe si uniscono con un fianco intermedio anche quando le altezze sono diverse.', 'Gli schienali si mettono in qualsiasi vano.'], 'prodotti/doe.html', 'Vedi le librerie Doe'),
]
