# Artexport, Poggibonsi

Sito istituzionale completo in `artexport/`, noindex. 89 pagine: home, 13 pagine interne, 10 gamme, 58 schede di prodotto, 7 notizie.
`python3 _generatore/completi/artexport.py` scrive le pagine. Stile in `artexport.css`, script in `artexport.js`, prodotti e notizie in `artexport_dati.py`, istruzioni di montaggio in `artexport_istruzioni.json`. `artexport_media.py` rifà le immagini da una copia del sito attuale (percorsi di lavoro temporanei).

Claim: "Dentro la scatola c'è un ufficio." Dal 1959 l'azienda vende mobili smontati. Da qui il colore del cartone e l'etichetta con misure e colli nelle schede.
Nessuna animazione: solo filmati, foto e testi (revisione chiesta da Andrea il 24 dicembre 2026). Tolte la scrivania che si montava scorrendo, la trama di cartone, i segni di spedizione e le barre disegnate. Resta il colore del cartone.
Revisione: ricerca prodotti in testata, testata sempre visibile, gamme con il nome sotto la foto, finiture in piccolo nell'elenco, filtri che restano tornando indietro e si azzerano, documenti accanto alle finiture nella scheda.
Riferimenti per le sezioni: USM (gamme con nome sotto la foto, frasi brevi), Hem (ricerca in testata, foto grandi a coppie), Steelcase e Martex. Land-book blocca l'accesso automatico, Mobbin mostra solo l'indice senza iscrizione.

## Confronto con il sito attuale
| Sito attuale | Nuovo sito |
|---|---|
| Home con carosello e riquadri | index.html |
| Prodotti, menu su più livelli | prodotti.html con ricerca e filtri, gamme/*.html, prodotti/*.html |
| Azienda, Storia | azienda.html, storia.html |
| Produzione | produzione.html |
| Ecosostenibile | sostenibilita.html |
| Qualità, Politica per la qualità | qualita.html |
| News | news.html e 7 notizie |
| Listini, brochure | cataloghi.html e documenti in ogni scheda (PDF sul sito attuale) |
| Supporto, istruzioni, video, FAQ, avvertenze | supporto.html, ricerca su 338 istruzioni |
| Condizioni, accettazione consegne | condizioni.html, consegne.html |
| pCon, pronta consegna | rivenditori.html |
| Contatti | contatti.html (il modulo prepara un'email) |
| Privacy, cookie, inglese, francese | collegati al sito attuale |

## Concorrenti guardati
LAS Mobili: prodotti, progetti, designer, notizie, download, pCon, area riservata. Martex: collezioni, consegna rapida, materiali, progetti, sostenibilità, download. Di Quadrifoglio e Dieffebi solo menu e testi della home.
Preso da loro: ricerca per tipo e finitura, materiali in evidenza, documenti a portata di mano, pCon. Non hanno lo spazio in magazzino come argomento principale.

## Fonti
Foto dei prodotti, della fabbrica e dell'archivio: sito, brochure e catalogo Aurea 2026 dell'azienda (foto Aurea: Maurizio Sorvillo). Filmati di montaggio: azienda.
Filmati di repertorio, licenza gratuita Mixkit: apertura, camion, muletto, pannelli, bosco, colline, casa, riunione, montaggio in casa. Non mostrano l'azienda.
Colli, pesi e volumi: listini di settembre 2026. Carattere Mona Sans, licenza OFL.

## Da confermare con l'azienda
- Artarredi France ancora attiva; ISO 9001 e FSC ancora validi, con numero e data.
- "Decine di migliaia" di scrivanie Presto; ordine delle fasi in produzione; quali foto corrispondono a quali macchine.
- Nuovi Vestiaires 2625-2628: il listino riporta ancora 2623 e 2624.
- Altezza del tavolo Taxi: 73,5 o 74,1 cm secondo il documento.
- Articoli in "Ultimi pezzi" e disponibilità; tinta dei campioni disegnati (noce toscano, colori vivaci).
- Diritti su foto e filmati; versioni inglese e francese; spostamento dei PDF.
- Contatto personale dell'assistenza, presente sul sito attuale, non riportato.
