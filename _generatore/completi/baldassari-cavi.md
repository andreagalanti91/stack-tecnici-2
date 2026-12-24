# Baldassari Cavi, tre proposte di homepage

Cartella `baldassari-cavi/`: `index.html` (scelta), `a/`, `b/`, `c/`. Pagine scritte a mano, noindex, solo homepage.

- A "La sigla": Dentro ogni sigla c'è un cavo fatto a Lucca. Ricerca sui 79 cavi (`prodotti.js`, dal catalogo 09/2025).
- B "Dal rame al cavo": Entra rame. Esce cavo. Video dal film aziendale, cavo costruito in cinque fasi.
- C "Un colore per ogni sezione": colori delle etichette del catalogo.

Cavi e matasse sono render nostri, fatti con Blender in Python (`baldassari_cavo.py`, bpy 5.1.2). Video e foto vengono dal film e dal sito dell'azienda.

Da confermare con l'azienda: film originale (online solo a 720p), logo vettoriale, etichette colorate ancora in uso, ordine delle fasi di produzione, spiegazione delle sigle.

# Sito completo (dicembre 2026)

Andrea ha scelto la proposta B, con la ricerca per sigla della A: sito istituzionale, emozionale, foto e filmati, nessuna animazione.
`python3 _generatore/completi/baldassari.py` scrive 105 pagine in `baldassari-cavi/`. Stile in `baldassari.css`, cavi in `baldassari_cavi.json`.
Le tre proposte restano in `proposte.html`, `a/`, `b/`, `c/`.
Il JSON e i disegni vengono dal catalogo PDF 09/2025 con `baldassari_tab.py`, `baldassari_sch.py`, `baldassari_estrai.py`, `baldassari_disegni.py` (percorsi di lavoro temporanei, da adattare; nell'uso originale si chiamavano tab, sch, estrai, disegni).

## Confronto con il sito attuale
| Sito attuale | Nuovo sito |
|---|---|
| Società | azienda.html |
| Sedi | sedi.html |
| Catalogo: Nazionali, Armonizzati, Estero | cavi.html con filtri, cavi/*.html (79 schede) |
| Documenti tecnici | documenti-tecnici.html |
| Regolamento CPR | cpr.html |
| Qualità, Ambiente, Sicurezza, Marchi, Dichiarazioni | certificazioni.html |
| Sustainability, EPD | sostenibilita.html |
| News | news.html, 8 articoli riscritti, 12 collegati al sito attuale |
| Quotazione rame | quotazione-rame.html |
| Assistenza tecnica, Contatti | contatti.html |
| People & Career | lavora-con-noi.html |
| Codice etico, Whistleblowing, Condizioni, Privacy | documenti-societari.html |
| non c'era | applicazioni.html, produzione.html, ricerca per sigla |

## Immagini
Foto e film della fabbrica: Baldassari Cavi. Repertorio: Pexels, licenza che ammette l'uso commerciale (https://www.pexels.com/license/):
luce 5801275, cena 6603157, scuola 5198167, sole 7044793, quadro 28886877, sala 6921181, rete 31008623, citta 33637800, toscana 36746026, pannelli 8853529.
Il 24 dicembre 2026 hanno sostituito dieci filmati Mixkit con "Restricted License", solo per uso personale.

## Da confermare con l'azienda
- Refuso del catalogo, pagina 39 (foglio 41 del PDF): FG16OR16 2x50 riporta una resistenza di 175 ohm/km. Sul sito c'è 0,386, come in tutte le altre formazioni da 50 mm².
- Sicurezza sul lavoro: il sito attuale cita OHSAS 18001, sostituita dalla ISO 45001.
- Marchi ancora validi, in particolare EAC (Russia).
- Ordine delle fasi di produzione, film originale, logo vettoriale.
- Posizioni aperte, versioni inglese e francese (ora portano al sito attuale), EPD disponibili.
- Pagine e documenti PDF sono ancora collegati al sito attuale: da spostare quando il nuovo va in linea.
