"""Dati di Newton Trasformatori: tabelle tecniche (PDF ed. 2022), notizie, clienti, documenti. Fonti: newton-trasformatori.md."""
SITO = 'https://www.newtontrasformatori.it/'
UP = SITO + 'wp-content/uploads/'

# kVA, Vcc %, P0 W, Pk W, altezza, lunghezza, profondità mm, [olio kg,] peso totale kg
def _t(s): return [r.split() for r in s.strip().splitlines()]
OLIO = _t('''
50 4 81 750 1320 1050 650 130 655
100 4 130 1250 1320 930 685 140 810
160 4 189 1750 1330 970 760 150 980
200 4 225 1989 1440 1065 795 200 1180
250 4 270 2350 1440 1040 800 210 1220
315 4 324 2800 1550 1105 825 265 1510
400 4 387 3250 1620 1150 860 290 1880
500 4 459 3900 1610 1255 890 350 2250
630 4 540 4600 1750 1300 905 390 2590
630 6 540 4600 1690 1405 1005 460 2640
800 6 585 6000 1770 1390 985 470 2930
1000 6 693 7600 1840 1455 1055 510 3400
1250 6 855 9500 1850 1405 1235 600 3760
1600 6 1080 12000 1980 1555 1235 735 4480
2000 6 1305 15000 2045 1720 1315 860 5520
2500 6 1575 18500 2120 1925 1425 1060 6660
3150 6 1980 23000 2125 2215 1435 1160 7170''')
RESINA17 = _t('''
100 6 252 1800 1070 650 730 690
160 6 360 2600 1350 1130 730 920
200 6 408 2956 1475 1145 740 1070
250 6 468 3400 1430 1220 760 1250
315 6 558 3877 1570 1295 850 1520
400 6 675 4500 1590 1340 850 1720
500 6 812 5630 1640 1370 870 1820
630 6 990 7100 1660 1430 870 2050
800 6 1170 8000 1880 1445 870 2400
1000 6 1395 9000 1955 1550 870 2930
1250 6 1620 11000 2075 1655 1000 3380
1600 6 1980 13000 2155 1730 1000 3920
2000 6 2340 16000 2285 1805 1270 4640
2500 6 2790 19000 2295 1919 1270 5670
3150 6 3420 22000 2526 2105 1270 6530''')
RESINA24 = _t('''
100 6 252 1800 1185 1145 740 790
160 6 360 2600 1350 1175 750 990
200 6 408 2956 1475 1235 750 1180
250 6 468 3400 1450 1265 850 1150
315 6 558 3877 1610 1370 850 1690
400 6 675 4500 1635 1385 860 1810
500 6 812 5630 1705 1415 865 1980
630 6 990 7100 1705 1460 875 2160
800 6 1170 8000 1945 1550 885 2740
1000 6 1395 9000 2015 1625 1000 3220
1250 6 1620 11000 2135 1700 990 3720
1600 6 1980 13000 2260 1820 1015 4450
2000 6 2340 16000 2345 1880 1270 5080
2500 6 2790 19000 2235 1985 1270 5870
3150 8 3420 22000 2570 2285 1270 7590''')
RESINADTP = _t('''
100 6 290 1980 1220 1070 730 680
160 6 414 2860 1350 1205 755 1050
200 6 469 3251 1350 1250 755 1100
250 6 538 3740 1470 1265 750 1260
315 6 641 4264 1560 1325 850 1530
400 6 776 4950 1600 1355 855 1660
500 6 933 6193 1730 1370 860 1860
630 6 1139 7810 1750 1400 860 1970
800 6 1346 8800 1920 1490 880 2460
1000 6 1604 9900 1945 1580 990 2820
1250 6 1863 12100 2085 1655 990 3310
1600 6 2277 14300 2205 1745 990 3990
2000 6 2691 17600 2375 1775 1270 4420
2500 6 3209 20900 2365 1910 1270 6410''')

# (potenza, grandezza del numero 0-1, titolo, testo, pagina)
POTENZE = [
    ('50 kVA', 'La cabina di un gruppo di case', 'Trasformatore in resina omologato da E-Distribuzione.', 'trasformatori-resina.html'),
    ('1.300 kVA', 'Il tram 15 tra Milano e Rozzano', 'Due trasformatori da trazione per Metropolitana Milanese.', 'progetti.html#milano'),
    ('1.600 kVA', 'La neve di Cortina', 'Cinque macchine, da 1.250 a 1.600 kVA, per l’innevamento delle piste.', 'progetti.html#cortina'),
    ('5.800 kVA', 'Un’isola di Capo Verde', 'Quattro trasformatori per la centrale di Palmeira.', 'progetti.html#capo-verde'),
    ('20 MVA', 'Destinazione Libia', 'Quattro trasformatori di potenza partiti nella primavera del 2024.', 'progetti.html#libia'),
    ('67 MVA', 'Una città nel deserto', 'Per l’Arabia Saudita. Il solo nucleo pesa 40 tonnellate.', 'progetti.html#arabia'),
    ('85 MVA', 'La fusione nucleare', 'Due macchine a secco per il tokamak COMPASS-U di Praga.', 'progetti.html#praga'),
]

CLIENTI = {
    'Reti e distribuzione': 'E-Distribuzione, Endesa, Enel Distributie Muntenia, Acea Distribuzione, Iren e Ireti, Agsm Verona, Edyna Bolzano, Deval Aosta, ASM Terni, ASSM Tolentino, Ellevio, Infratek Sverige, Veo',
    'Energia e rinnovabili': 'Enel Green Power, Eni Saipem, Q8 Kuwait Petroleum Italia, Elpro Energo, Enertech Hungaria, Sampol, Gruppo Megawatt, Niger Delta PHC',
    'Ferrovie e trasporti': 'Rete Ferroviaria Italiana, Atac Roma, EAV Circumvesuviana',
    'Industria e costruzioni': 'Siemens, ABB, Schneider, Sonepar Italia, Fincantieri, Acciai Speciali Terni, Bouygues Construction, Gruppo PSC, West Africa Trading Company, Plangeria, Marina Militare di Taranto',
}

# file, data, titolo, foto (o filmato con v:), descrizione della foto, paragrafi
NEWS = [
    ('bruxelles', '1 luglio 2026', 'A Bruxelles, ambasciatori della Val d’Elsa', 'bruxelles', 'La sala della residenza dell’Ambasciatore d’Italia in Belgio durante l’evento',
     ['Siamo stati ospiti della residenza dell’Ambasciatore d’Italia in Belgio, Federica Favi, per l’evento dedicato alle eccellenze di Casole d’Elsa. Lo hanno promosso l’Ambasciata e l’amministrazione comunale, con il sindaco Andrea Pieragnoli e l’assessore al turismo Daniela Mariani.',
      'Cresciamo in Val d’Elsa da oltre quarant’anni. I nostri trasformatori arrivano in molti Paesi, le radici restano qui.',
      'Portare a Bruxelles il nome di Casole d’Elsa ha voluto dire raccontare insieme un’industria, un territorio e le persone che ci lavorano.']),
    ('formazione', '8 giugno 2026', 'Un finanziamento per la formazione di chi lavora con noi', 'officina', 'Una postazione dell’officina di Poggibonsi',
     ['Abbiamo ottenuto un finanziamento per la formazione continua, dedicata all’innovazione tecnologica e alla transizione digitale ed ecologica.', 'Servirà a sviluppare le competenze delle persone e a rinnovare i processi di produzione.']),
    ('bess-100-mwh', '11 maggio 2026', 'Dentro un accumulo da circa 100 MWh', 'v:bess', 'Ripresa dal drone dell’impianto di accumulo',
     ['Un impianto di accumulo a batterie da circa 100 MWh, ripreso dal drone.', 'Ci abbiamo messo 13 trasformatori in resina a doppio secondario, per una potenza complessiva di oltre 60 MVA. Lavorano insieme ai Tesla Megapack: caricano le batterie quando l’energia abbonda e la restituiscono alla rete quando serve.']),
    ('osservatorio-merito', '23 giugno 2025', 'I protagonisti del 2025, con l’Osservatorio sul Merito', 'potenza-fila2', 'Trasformatori di potenza pronti nello stabilimento',
     ['L’Osservatorio sul Merito, uscito con il Corriere della Sera, dedica una pagina a Newton e al nostro fondatore, l’ingegner Guglielmo Montagnani.',
      '«Ci siamo sempre posti dei traguardi raggiungibili e, una volta raggiunti, non ci siamo mai fermati, ponendocene altri altrettanto raggiungibili ma che alzavano ulteriormente l’asticella.»',
      '<a href="https://www.corriere.it/promotion/Golfarelli/2025/06/20/Merito-Giu-25-RCS.pdf">Leggi l’articolo (PDF)</a>']),
    ('key-2025', '8 aprile 2025', 'A Rimini per KEY, la fiera della transizione energetica', 'fiera', 'Lo stand Newton alla fiera KEY di Rimini',
     ['Dal 5 al 7 marzo 2025 eravamo a KEY, The Energy Transition Expo, a Rimini. La fiera ha superato i mille espositori, il 30% dall’estero, con il 20% di presenze in più sull’anno precedente.', 'Allo stand abbiamo parlato di reti, accumulo e rinnovabili con chi li progetta e con chi li costruisce. Grazie a tutte le persone che sono passate a trovarci.']),
    ('rfi', '11 febbraio 2025', 'Sei anni di trasformatori per la rete ferroviaria', 'v:treno', 'Un treno attraversa un viadotto tra i boschi',
     ['La stampa locale racconta il contratto con Rete Ferroviaria Italiana: sei anni di forniture, 180 milioni di euro, sei tipi di trasformatore.', 'Il presidente Guglielmo Montagnani ha annunciato anche nuove assunzioni nello stabilimento di Pian dei Peschi.',
      f'<a href="{UP}2025/02/Newton-RFI-Valdelsa.jpg">Leggi l’articolo</a>']),
    ('nucleo-67-mva', '30 aprile 2024', 'È partito il nucleo da 40 tonnellate', 'nucleo-uomo', 'Il nucleo del trasformatore da 67 MVA sollevato dal carroponte, con i tecnici accanto',
     ['Comincia la produzione di un trasformatore da 67 MVA. Il suo nucleo pesa 40 tonnellate ed è uscito dallo stabilimento su un trasporto eccezionale.', 'La macchina andrà in Arabia Saudita, per la città lineare in costruzione nel deserto.']),
    ('libia-20-mva', '19 aprile 2024', 'Quattro trasformatori da 20 MVA per la Libia', 'potenza-fila', 'Quattro trasformatori di potenza in fila nello stabilimento',
     ['Abbiamo spedito quattro trasformatori di potenza da 20 MVA, destinazione Libia.', 'Sono usciti da Poggibonsi imballati, uno per camion, su rimorchi ribassati.']),
    ('co2', '27 marzo 2023', 'Misurare la CO₂ di un trasformatore, dalla materia prima al cancello', 'v:solare', 'Pannelli solari ripresi dall’alto',
     ['Per ridurre le emissioni bisogna prima contarle. Lo facciamo con l’analisi del ciclo di vita (LCA), che segue un prodotto dalle materie prime allo smaltimento.', 'SGS Italia ha convalidato la dichiarazione ambientale EPD del nostro trasformatore da 400 kVA in olio, serie ECO OL. È registrata da EPDItaly con il numero 427.', '<a href="../sostenibilita.html">Leggi i numeri</a>']),
    ('quarant-anni', '8 novembre 2022', 'Quarant’anni di attività, senza una pausa', 'sede', 'La sede di Newton Trasformatori a Pian dei Peschi, Poggibonsi',
     ['Nel 2022 abbiamo compiuto 40 anni. Quarant’anni di ampliamenti, di ricerca e di lavoro per fare meglio il prodotto.', 'Grazie ai clienti che si sono affidati a noi e ai fornitori che ci hanno aiutato. Senza di loro non ci saremmo arrivati.']),
    ('covid', '16 dicembre 2020', 'Energia per le celle frigo dei vaccini', 'v:cabina', 'Tecnici in una sottostazione elettrica',
     ['Abbiamo costruito in tempi brevissimi i trasformatori per le celle frigo che conservavano le dosi del vaccino contro il Covid-19, all’aeroporto militare di Pratica di Mare.']),
]
ARCHIVIO = [
    ('Ottobre 2020', 'COMPASS-U, Praga', 'In ordine quattro trasformatori a secco per il tokamak: due da 85 MVA e due da 53 MVA.'),
    ('Luglio 2019', 'Cortina', 'Cinque trasformatori da 1.250 a 1.600 kVA per l’innevamento delle piste e gli impianti di risalita.'),
    ('Gennaio 2019', 'E-Distribuzione', 'Contratto triennale da 20 milioni di euro per trasformatori in olio, più 2,2 milioni per la Romania.'),
    ('Gennaio 2019', 'Enel Green Power', 'Secondo contratto triennale per trasformatori ECO RESIN destinati agli impianti rinnovabili europei.'),
    ('Novembre 2018', 'Caserma Piave, Roma', 'Cinque macchine in resina per la sede del Comando Generale della Guardia di Finanza.'),
    ('Novembre 2018', 'Lago di Bracciano', 'Tre trasformatori in resina per l’impianto di Grottarossa di Acea Ato 2, che garantisce acqua a Roma.'),
    ('Novembre 2018', 'Capo Verde', 'Quattro trasformatori da 5.800 kVA per la centrale di Palmeira, con Bouygues Construction.'),
    ('Febbraio 2018', 'Iren, Torino', 'Due trasformatori in resina da 2.500 kVA per l’accumulo di calore della centrale di Mirafiori Nord.'),
    ('Febbraio 2018', 'Tram 15, Milano', 'Due trasformatori da trazione da 1.300 kVA per il prolungamento verso Rozzano.'),
    ('Maggio 2017', 'Deval, Valle d’Aosta', 'Contratto per trasformatori in olio con il distributore regionale.'),
    ('Marzo 2017', 'Enel Green Power', 'Contratto da 1,5 milioni per impianti fotovoltaici, eolici, idroelettrici e a biomasse in Italia, Spagna e Grecia.'),
    ('Febbraio 2017', 'Infratek, Svezia', 'Due trasformatori in olio da 20 MVA.'),
    ('Gennaio 2017', 'Enel Distribuzione', '54 formatori di neutro da 500 ampere per le cabine primarie italiane.'),
    ('Ottobre 2016', 'Enel Distribuzione', 'Contratto da 10,8 milioni per trasformatori in olio da 50 a 630 kVA.'),
    ('Settembre 2016', 'Ellevio, Svezia', '82 trasformatori in resina da 800, 1.000 e 1.600 kVA.'),
    ('Marzo 2014', 'Romania', 'Apre a Cluj-Napoca la filiale Newton Est Europe.'),
    ('Giugno 2013', 'Iraq', '56 trasformatori, da 75 kVA a 25 MVA, per tre impianti fotovoltaici realizzati da Eni.'),
    ('Maggio 2013', 'Nord Europa', 'Svezia, Norvegia e Finlandia entrano tra i mercati serviti, con il partner SWEAB Elteknik.'),
    ('Marzo 2010', 'Endesa, Spagna', '73 trasformatori di distribuzione in olio.'),
    ('Aprile 2008', 'Alta velocità', '32 trasformatori in olio e in resina per la linea Roma-Milano.'),
]
