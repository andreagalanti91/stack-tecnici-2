"""Sito completo di Hospital Consulting. Uso: python3 _generatore/completi/hospital.py (dalla radice del repository).
Solo filmati, foto e testi: nessuna grafica animata. Fonti e dati da confermare: hospital-consulting.md."""
import json, os, html, shutil
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'hospital-consulting')
LAVORI = json.load(open(os.path.join(QUI, 'hospital_lavoro.json'), encoding='utf-8'))
UP = 'https://hospital-consulting.it/wp-content/uploads/'
NEWS = 'https://hospital-consulting.it/news/'
e = html.escape

SERVIZI = [  # file, nome, riassunto, (tipo, media, descrizione)
    ('ingegneria-clinica', 'Ingegneria clinica', 'Collaudi, manutenzione, controlli di funzionamento e inventario di tutti gli apparecchi di un ospedale. È il lavoro da cui siamo partiti.', ('v', 'risonanza', 'Risonanza magnetica')),
    ('risk-management', 'Risk management', 'Convalida degli impianti di lavaggio e sterilizzazione, gestione del rischio, sicurezza di chi lavora in reparto.', ('v', 'ferri', 'Strumenti chirurgici')),
    ('consulenza', 'Consulenza', 'Accreditamento, acquisti, valutazione delle tecnologie, trasferimenti di intere strutture.', ('f', 'corsia-luce', 'Corridoio di ospedale illuminato dalle finestre')),
    ('progettazione', 'Progettazione di strutture sanitarie', 'Dallo studio di fattibilità alla direzione dei lavori: edificio, impianti, percorsi.', ('v', 'progetto', 'Tavole di progetto su un tavolo di lavoro')),
    ('cyber-security', 'Cyber security', 'Gli apparecchi collegati in rete vanno conosciuti, sorvegliati e difesi, uno per uno.', ('v', 'rete', 'Cavi di rete collegati a un armadio dati')),
    ('monitoraggio-ambienti', 'Monitoraggio degli ambienti', 'L’aria di sale operatorie, camere bianche e reparti protetti, misurata e tenuta sotto controllo.', ('v', 'camera-bianca', 'Operatore in tuta dentro una camera bianca')),
    ('laboratori', 'Servizi integrati per laboratori', 'Una squadra dedicata agli strumenti di agenzie per l’ambiente, istituti zooprofilattici e aziende farmaceutiche.', ('v', 'laboratorio', 'Linea di strumenti in un laboratorio di analisi')),
    ('assistenza-tecnica', 'Assistenza tecnica', 'Centro di assistenza per le apparecchiature Fresenius Kabi, con tecnici formati dal costruttore.', ('v', 'pompa', 'Pompa per infusione accanto a un letto di ospedale')),
    ('formazione', 'Formazione specializzata', 'Corsi in aula e a distanza per chi usa e per chi ripara le tecnologie sanitarie.', ('v', 'aula', 'Lezione in aula')),
    ('it-solutions', 'IT solutions', 'I programmi con cui lavoriamo ogni giorno: Biogest NT, HCTab ed Expert Eye.', ('f', 'tablet', 'Operatrice sanitaria con un tablet')),
]
PER_S = {s[0]: s for s in SERVIZI}

MENU = [
    ('Azienda', [('azienda.html', 'Chi siamo'), ('azienda.html#storia', 'La storia'), ('azienda.html#gruppo', 'Il gruppo Fresenius'), ('storie.html', 'Storie'), ('contatti.html', 'Contatti')]),
    ('Servizi', [('servizi.html', 'Tutti i servizi')] + [(f'servizi/{s[0]}.html', s[1]) for s in SERVIZI]),
    ('Garanzie', [('garanzie.html', 'Certificazioni'), ('garanzie.html#sistema', 'Sistema integrato aziendale'), ('garanzie.html#etico', 'Codice etico'), ('garanzie.html#modello', 'Modello organizzativo 231'), ('garanzie.html#whistleblowing', 'Whistleblowing'), ('garanzie.html#transparency', 'Transparency'), ('responsabilita-sociale.html', 'Responsabilità sociale e parità di genere'), ('privacy.html', 'Privacy policy')]),
    ('Persone', [('lavora-con-noi.html', 'Lavora con noi'), ('lavora-con-noi.html#posizioni', 'Posizioni aperte'), ('https://ego.hc-web.it/add/curricula/', 'Compila il tuo curriculum'), ('https://www.hc-web.it', 'HCWeb, area riservata')]),
]
DIRETTI = [('azienda.html', 'Azienda'), ('servizi.html', 'Servizi'), ('garanzie.html', 'Garanzie'), ('storie.html', 'Storie'), ('lavora-con-noi.html', 'Lavora con noi'), ('contatti.html', 'Contatti')]


def ind(r, u): return u if u.startswith('http') else r + u


def testata(r, qui):
    padre = 'servizi.html' if qui.startswith('servizi/') else 'lavora-con-noi.html' if qui.startswith('lavoro/') else 'storie.html' if qui.startswith('storie/') else 'garanzie.html' if qui in ('responsabilita-sociale.html', 'privacy.html') else qui
    link = ''.join(f'<a href="{r}{u}"{" aria-current=page" if u == padre else ""}>{t}</a>' for u, t in DIRETTI)
    tutto = ''.join(f'<div><h2>{t}</h2>' + ''.join(f'<a href="{ind(r, u)}">{n}</a>' for u, n in v) + '</div>' for t, v in MENU)
    return (f'<div class="testa"><a href="{r}index.html"><img src="{r}foto/logo.webp" width="1095" height="231" alt="Hospital Consulting, Fresenius Health Services: pagina iniziale"></a>'
            f'<nav class="diretti" aria-label="Principale">{link}</nav><button class="apri" aria-expanded="false" aria-controls="tutto">Menu</button></div>'
            f'<nav class="tutto" id="tutto" aria-label="Tutte le pagine" hidden><div class="g">{tutto}</div></nav>')


def piede(r):
    return f'''<footer class="piede">{img(r, "lampada-scura", "", cls="lampada")}<p>Risponde la nostra sede di Firenze.</p><a class="gigante" href="tel:+39055649851">055 649851</a>
<div class="g"><div><span class="marchio"><img src="{r}foto/logo.webp" width="1095" height="231" alt="Hospital Consulting, Fresenius Health Services"></span>Via di Scolivigne 60/1, Grassina<br>50012 Bagno a Ripoli (Firenze)</div>
<div><a href="mailto:info@hcspa.it">info@hcspa.it</a><a href="{r}contatti.html">Scrivici</a><a href="{r}lavora-con-noi.html">Lavora con noi</a><a href="https://www.hc-web.it">HCWeb, area riservata</a></div>
<div><a href="{r}servizi.html">Tutti i servizi</a><a href="{r}servizi/ingegneria-clinica.html">Ingegneria clinica</a><a href="{r}garanzie.html">Certificazioni</a><a href="{r}storie.html">Storie</a></div>
<div><a href="{r}garanzie.html#etico">Codice etico</a><a href="{r}garanzie.html#whistleblowing">Whistleblowing</a><a href="{r}garanzie.html#transparency">Transparency</a><a href="{r}privacy.html">Privacy policy</a><a href="{r}note.html">Note su foto e filmati</a></div></div>
<small>H.C. Hospital Consulting S.p.A., società unipersonale. Capitale sociale € 1.764.000,18 interamente versato. Partita IVA, codice fiscale e Registro Imprese di Firenze 03010380487, REA FI 293209.</small></footer>'''


def video(r, nome, etichetta):
    return f'<video src="{r}video/{nome}.mp4" poster="{r}video/{nome}.webp" muted loop playsinline preload="none" data-auto aria-label="{etichetta}"></video>'


def img(r, nome, alt, pigra=True, cls=''):
    w, h = Image.open(os.path.join(OUT, 'foto', nome + '.webp')).size
    mini = f' srcset="{r}foto/{nome}-m.webp 800w, {r}foto/{nome}.webp {w}w" sizes="(max-width:820px) 100vw, 60vw"' if os.path.exists(os.path.join(OUT, 'foto', nome + '-m.webp')) else ''
    return f'<img src="{r}foto/{nome}.webp"{mini} width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if pigra else ""}{f" class={cls}" if cls else ""}>'


def media(r, m, pigra=True): return video(r, m[1], m[2]) if m[0] == 'v' else img(r, m[1], m[2], pigra)


def apertura(r, m, h1, testo, piena=False, extra=''):
    return f'<header class="foto{" piena" if piena else ""}">{media(r, m, False)}<div class="sopra"><h1>{h1}</h1><div><p>{testo}</p>{extra}</div></div></header>'


def seguente(r, u, sopra, sotto): return f'<a class="seguente" href="{r}{u}">{sopra}<strong>{sotto}</strong></a>'
def lista(v, cls='punti'): return f'<ul class="{cls}">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
def righe(v): return '<div class="righe">' + ''.join(f'<div><h3>{t}</h3>{x if x.startswith("<") else f"<p>{x}</p>"}</div>' for t, x in v) + '</div>'
def docs(v): return '<div class="docs">' + ''.join(f'<a href="{u}">{t}<span>{k}</span></a>' for t, u, k in v) + '</div>'


def pagina(nome, titolo, descr, corpo):
    r = '../' * nome.count('/')
    doc = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descr)}">
<link rel="icon" href="{r}foto/hc.svg">
<link rel="preload" href="{r}font/mona.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}stile.css">
<script src="{r}../shared/js/moto.js"></script>
</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
{testata(r, nome)}
{corpo(r).replace('<main', '<main id="contenuto"', 1)}
{piede(r)}
<script src="{r}sito.js"></script>
</body>
</html>
'''
    p = os.path.join(OUT, nome)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(doc)


CERT = [
    ('ISO 9001', 'Gestione della qualità'), ('ISO 13485', 'Qualità per i dispositivi medici'), ('ISO 14001', 'Gestione ambientale'), ('ISO 45001', 'Salute e sicurezza sul lavoro'),
    ('ISO 27001', 'Sicurezza delle informazioni'), ('ISO 18295', 'Centri di contatto con i clienti'), ('ISO 37001', 'Prevenzione della corruzione'), ('SA8000', 'Responsabilità sociale'),
    ('PdR 125', 'Parità di genere'), ('F-GAS', 'Gas fluorurati, Regolamento UE 2067/2015 e DPR 146/2018'),
]
def cert(): return '<ul class="cert">' + ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in CERT) + '</ul>'


def dove(j): return j['luogo'] if j['luogo'] == j['prov'] else f'{j["luogo"]}, {j["prov"]}'
def posti(r, v, breve=False):
    return f'<ul class="posti{" breve" if breve else ""}">' + ''.join(f'<li data-ruolo="{e(j["ruolo"].rsplit(" ", 1)[0] if j["ruolo"].startswith("Tecnico") else j["ruolo"])}"><a href="{r}lavoro/{j["slug"]}.html"><b>{j["ruolo"]}</b><span>{dove(j)}</span>{"" if breve else f"<span>{paga(j)}</span>"}</a></li>' for j in v) + '</ul>'


def paga(j):
    """La fascia di retribuzione scritta nell'annuncio, senza modificarla."""
    import re
    t = next((p for _, b in j['sez'] for x in b if isinstance(x, list) for p in x if 'etribu' in p and '€' in p), '')
    n = re.findall(r'\d{2}\.\d{3}', t)
    return f'da {n[0]} a {n[1]} euro lordi l’anno' if len(n) == 2 else ''


def griglia(r, v): return '<ul class="servizi">' + ''.join(f'<li><a href="{r}servizi/{s}.html"><div class="q">{media(r, m)}</div><div><h3>{n}</h3><p>{t}</p></div></a></li>' for s, n, t, m in v) + '</ul>'


def vetrina(r):
    quadri = ''.join(media(r, m).replace(' data-auto', ' data-auto class="su"' if i == 0 else '').replace('<img ', '<img class="su" ' if i == 0 else '<img ') for i, (_, _, _, m) in enumerate(SERVIZI))
    mini = lambda m: f'<img class="mini" src="{r}{"video" if m[0] == "v" else "foto"}/{m[1]}{"" if m[0] == "v" else "-m"}.webp" alt="" loading="lazy">'
    voci = ''.join(f'<li><a href="{r}servizi/{s}.html"{" class=su" if i == 0 else ""}>{mini(m)}<h3>{n}</h3><p>{t}</p></a></li>' for i, (s, n, t, m) in enumerate(SERVIZI))
    return f'<div class="vetrina"><ul class="indice">{voci}</ul><div class="quadri">{quadri}</div></div>'


def affianco(r, m, titolo, v): return f'<section class="sez"><div class="affianco"><div class="fermo">{media(r, m)}</div><div><h2>{titolo}</h2>{righe(v)}</div></div></section>'
def altri(r, qui): return '<section class="sez chiaro"><div class="due"><h2>Tutti i servizi</h2><nav class="altri" aria-label="Servizi">' + ''.join(f'<a href="{r}servizi/{s[0]}.html"{" aria-current=page" if s[0] == qui else ""}>{s[1]}</a>' for s in SERVIZI) + '</nav></div></section>'


# ---------------------------------------------------------------- storie
ORIG = 'Leggi il testo originale'
STORIE = [
    ('covid-testimonianza', '27 marzo 2020', 'Un tecnico entra nel reparto Covid', ('v', 'corridoio', 'Persona che cammina in un corridoio di ospedale'),
     'Marzo 2020. Una centrale di monitoraggio si ferma in un reparto Covid e serve qualcuno che la ripari. Un nostro collega ha raccontato quel turno. Qui ne riportiamo alcuni passaggi.',
     ['<h2>La porta</h2>', '«Non sono un sanitario, non ho studiato niente che riguarda la cura delle persone. Sono un Perito tecnico elettronico. Il mio pane quotidiano sono i volt, gli ampere, i diodi i condensatori. […] Eppure sono lì serve per quanto impensabile un tecnico per riparare una centrale di monitoraggio.»',
      '<h2>Il reparto di sempre</h2>', '«Ho qualche attimo per fermarmi e guardarmi intorno. Sono 13 anni che passo in quel reparto, mi sembra di essere in un posto dove non sono mai stato. Un medico che passa di lì mi guarda, lo guardo. Ci riconosciamo, in 13 anni abbiamo sempre mantenuto i rapporti formali, da professionisti in pratica. Si ferma mi guarda da capo e piedi e mi sistema la tuta. Un rapido sguardo, un sorriso che interpreto solo dagli occhi e torna a lavoro.»',
      '<h2>Dopo undici ore e mezza</h2>', '«Finisce il turno di 11 ore e mezza ma prima di uscire vado nel reparto “recupero” e riassemblo un fonendo… non salverà il mondo ma meglio uno in più che uno in meno..»', '«Torno a casa da moglie e figlia. Ma sono distante sia con la testa che con il corpo. La figlia vuole giocare è normale… la moglie capisce.»'], 'covid19-testimonianza/'),
    ('policlinico-celio', '24 febbraio 2021', 'Un leone d’oro dal Policlinico Militare Celio', ('v', 'ferri', 'Strumenti chirurgici'),
     'Il Policlinico Militare di Roma “Celio” è nostro cliente dal 2011. Nel 2021 il Generale Comandante ci ha consegnato una targa con il leone d’oro, simbolo del Policlinico, riservata a riconoscimenti di particolare rilievo.',
     ['L’occasione è stata l’inaugurazione del nuovo Servizio di Sterilizzazione, dedicato alla sala operatoria di Chirurgia Generale del Padiglione 5.', 'I nostri tecnici residenti in ospedale hanno riorganizzato gli spazi, progettato la disposizione e coordinato i lavori insieme ai colleghi della sede.', 'Il ringraziamento va a tutto il Servizio di Ingegneria Clinica del Celio.'], 'targa_celio_2021/'),
    ('expert-eye', '24 febbraio 2023', 'L’esperto è lontano, ma vede quello che vedi tu', ('v', 'tecnico', 'Tecnico al lavoro su un componente elettronico'),
     'Un tecnico è davanti a un guasto difficile. Con Expert Eye si collega a un collega che conosce bene quell’apparecchio e che lo guida a distanza, a voce e disegnando sulle immagini.',
     ['La richiesta passa da una cabina di regia, che in base al guasto e al tipo di apparecchio cerca l’esperto disponibile. Tutti i nostri tecnici possono candidarsi a fare da esperti, e per ogni intervento significativo è previsto un compenso.', 'Nel 2022 il 70% dei casi seguiti così si è risolto senza chiamare una ditta esterna.', 'Gli interventi si possono registrare. Così la soluzione trovata in un ospedale serve a formare i colleghi di tutti gli altri.'], 'realtaaumentata/'),
    ('ospedale-del-futuro', '11 ottobre 2019', 'Abbiamo ridisegnato l’ospedale', ('f', 'forum-2020', 'Intervista sul palco del Forum Sistema Salute di Firenze, novembre 2020'),
     'Al Forum della Salute di Firenze abbiamo presentato l’Ospedale del Futuro, un progetto realizzato con CSPE, Centro Studi Progettazione Edilizia, e con Teorema Holding.',
     ['Marisa Giampaoli, allora amministratore delegato, lo descriveva così: «Il progetto ottimizza l’organizzazione sanitaria e la fruibilità dei servizi, introduce una flessibilità – anche edile – dell’ospedale stesso e ottimizza i costi di gestione».', 'Un anno dopo, nel novembre 2020, il tema è tornato al Forum Sistema Salute con una domanda in più: come gestire nello stesso edificio un’emergenza e la vita di ogni giorno. La foto è di quell’incontro.'], 'forumleopolda2019-ospedaledelfuturo/'),
    ('formazione-continua', '10 maggio 2023', 'Diecimila ore per restare aggiornati', ('v', 'aula', 'Lezione in aula'),
     'Nel 2022 abbiamo dedicato 10.000 ore alla formazione tecnica, soprattutto in videoconferenza e in presenza nella sede di Firenze.',
     ['Da marzo 2022 c’è anche una piattaforma di corsi a distanza. I primi cinque accompagnano chi entra in azienda e nei primi mesi li hanno seguiti circa 700 partecipanti.', 'Circa 80 apprendisti lavoravano accanto a un tutor esperto al momento dell’articolo. Collaboriamo con agenzie formative e con A.N.TE.V., l’Associazione Nazionale Tecnici Verificatori: i nostri tecnici più esperti fanno da docenti, e chi studia viene da noi in tirocinio.'], 'formazione/'),
    ('infezioni-ospedaliere', '14 dicembre 2021', 'Contro le infezioni che si prendono in ospedale', ('v', 'provette', 'Strumento con provette in un laboratorio di analisi'),
     'Le infezioni correlate all’assistenza sono un problema serio per gli ospedali italiani. Ne abbiamo parlato ad Arezzo, al Forum Risk Management.',
     ['Prevenzione, controllo e sorveglianza richiedono un lavoro organizzato. Per questo affianchiamo le strutture sanitarie con sistemi di gestione, analisi dei processi e un software dedicato. Si comincia con un quadro della situazione, poi si riorganizzano le attività.', '«Per combattere questo fenomeno dobbiamo andare oltre le intenzioni e approfondire il tema in maniera seria e concreta», ha detto l’ingegner Giovanni Ricci.'], 'forumarezzo2021/'),
    ('pet-therapy', '26 febbraio 2018', 'Un anno di pet therapy in pediatria', ('f', 'corsia-luce', 'Corridoio di ospedale illuminato dalle finestre'),
     'Abbiamo contribuito a un anno di pet therapy nella pediatria dell’ospedale Santissima Annunziata di Ponte a Niccheri, a pochi minuti dalla nostra sede.',
     ['L’iniziativa è nata con la onlus “Vorrei prendere il treno” e con l’Accademia Cinofila Fiorentina, per portare un sorriso ai pazienti più piccoli.'], 'pet-therapy-ringraziamento/'),
]


# ---------------------------------------------------------------- pagine
def home(r):
    lavori = [LAVORI[i] for i in (0, 2, 4, 9, 14)]
    return f'''{apertura(r, ('v', 'hero', 'Lampade chirurgiche accese in una sala operatoria'), 'Curiamo le macchine che curano.', 'Dal 1980 collaudiamo, controlliamo e ripariamo gli apparecchi di ospedali e laboratori in tutta Italia.', True, f'<a class="bt" href="{r}servizi.html">Vedi i servizi</a>')}
<main>
<section class="sez premessa"><p>Ogni giorno, in ospedale, qualcuno si affida a una macchina di cui non sa nulla. Noi la conosciamo pezzo per pezzo.</p>
<dl class="numeri"><div><dt>l’anno in cui abbiamo iniziato</dt><dd>1980</dd></div><div><dt>persone in azienda</dt><dd>686</dd></div><div><dt>regioni italiane</dt><dd>15</dd></div><div><dt>dispositivi in gestione<br>(dato 2022)</dt><dd>300.000</dd></div></dl></section>

<section class="nascita"><div class="testata"><h2>Una nascita, vista dalle macchine.</h2><p class="grande">Nessuno le ricorda, il giorno dopo. Eppure c’erano tutte, dal primo controllo alla prima notte.</p></div>
<div class="eco">{video(r, 'ecografia', 'Immagine ecografica di un bambino')}<div class="did"><h3>L’ecografo</h3><p>La prima foto di famiglia è fatta di ultrasuoni. Per leggerla bene, sonda e schermo devono essere in ordine.</p></div></div>
<div class="scene"><figure>{video(r, 'sala', 'Équipe al lavoro in sala operatoria')}<figcaption class="did"><h3>La sala operatoria</h3><p>Lampade, monitor, ventilatore, pompe. Se il parto è un cesareo, lavorano tutti nello stesso momento.</p></figcaption></figure>
<figure>{img(r, 'fototerapia', 'Culla sotto la luce blu della fototerapia')}<figcaption class="did"><h3>La fototerapia</h3><p>La luce blu cura l’ittero dei neonati. Con le ore la lampada perde forza anche se sembra accesa come prima, perciò va misurata.</p></figcaption></figure></div>
<div class="foto mano">{video(r, 'mano', 'La mano di un neonato stringe un dito')}<div class="sopra"><h2>Prima del suo primo respiro, siamo passati noi.</h2></div></div></section>

<section class="sez chiaro"><div class="testata"><h2>Un ospedale ha bisogno di molte cure</h2><p class="grande">Dagli apparecchi all’aria, dalla rete informatica al progetto dell’edificio.</p></div>{vetrina(r)}</section>

<section class="dietro"><div class="foto">{video(r, 'monitor', 'Monitor con i parametri vitali di un paziente')}<div class="sopra"><h2>Di questo numero il medico si deve fidare.</h2><div><p>Un monitor accompagna ogni letto. Prima di arrivarci, e per tutti gli anni in cui resterà acceso, passa dalle nostre mani.</p></div></div></div>
<div class="fasi"><div>{img(r, 'multimetro', 'Misure elettriche con un multimetro')}<h3>Il collaudo</h3><p>All’arrivo lo proviamo, ne misuriamo la sicurezza elettrica e lo registriamo in inventario.</p></div><div>{video(r, 'ventilatore', 'Pannello di un ventilatore polmonare')}<h3>Il controllo</h3><p>A scadenza confrontiamo ciò che segna con un valore conosciuto.</p></div><div>{img(r, 'riparazione', 'Riparazione di una scheda elettronica')}<h3>La riparazione</h3><p>Troviamo il guasto e ripetiamo le prove prima di riconsegnarlo.</p></div><div>{img(r, 'terapia-intensiva', 'Paziente collegato a un monitor in terapia intensiva')}<h3>L’avviso di sicurezza</h3><p>Se il costruttore segnala un difetto, dall’inventario risaliamo a tutti gli apparecchi coinvolti.</p></div></div></section>

<section class="sez"><div class="testata"><h2>Una sola salute</h2><p class="grande">Persone, animali e ambiente si ammalano e guariscono insieme. È l’idea di One Health, e i nostri tecnici lavorano in tutti e tre i campi.</p></div>
<div class="salute"><div>{video(r, 'sala-risonanza', 'Sala di risonanza magnetica')}<h3>Le persone</h3><p>Ospedali e strutture sanitarie, pubbliche e private.</p></div><div>{video(r, 'acqua', 'Campione d’acqua prelevato con un contagocce, accanto a un microscopio')}<h3>L’ambiente</h3><p>Gli strumenti delle agenzie che analizzano aria, acqua e suolo.</p></div><div>{video(r, 'veterinario', 'Un animale durante una visita veterinaria')}<h3>Gli animali</h3><p>I laboratori degli istituti zooprofilattici.</p></div></div>
<div class="azioni"><a class="link" href="{r}servizi/laboratori.html">I servizi per i laboratori</a></div></section>

<section class="foto voce">{video(r, 'corridoio', 'Persona che cammina in un corridoio di ospedale')}<blockquote><p>«Sono un Perito tecnico elettronico. Il mio pane quotidiano sono i volt, gli ampere, i diodi i condensatori.»</p><p>«Sono 13 anni che passo in quel reparto, mi sembra di essere in un posto dove non sono mai stato.»</p><footer>Un nostro collega, dopo il primo turno in un reparto Covid. Marzo 2020.<br><a class="link" href="{r}storie/covid-testimonianza.html">Leggi il suo racconto</a></footer></blockquote></section>

<section class="sez chiaro origine"><div><h2>Un’idea del professor Dubini</h2><p>Un apparecchio vale per quello che fa nella cura di una persona. Silvano Dubini, pioniere dell’ingegneria clinica in Italia, fondò l’azienda nel 1980 su questo principio, insieme a Marisa Giampaoli. Fu la prima società italiana di consulenza sulla sicurezza delle tecnologie biomediche.</p><div class="azioni"><a class="link" href="{r}azienda.html">La nostra storia</a></div></div><figure>{img(r, 'fondatori', 'Silvano Dubini e Marisa Giampaoli, fondatori di Hospital Consulting')}<figcaption>Silvano Dubini e Marisa Giampaoli</figcaption></figure></section>

<section class="sez"><div class="testata"><h2>Chi controlla, è controllato</h2><p class="grande">Qualità, sicurezza, ambiente, dati, persone: enti esterni verificano come lavoriamo.</p></div>{cert()}<div class="azioni"><a class="link" href="{r}garanzie.html">Certificazioni e documenti</a></div></section>

<section class="foto notte">{video(r, 'notte', 'Tecnico al lavoro di notte in un laboratorio elettronico')}<div class="sopra"><h2>Un mestiere che quasi nessuno conosce</h2><div><p>Diplomati, laureati, frigoristi, supervisori. Cerchiamo persone da Trento a Genova, e a chi comincia insegniamo il lavoro sul campo.</p></div></div></section>
<section class="sez scuro">{posti(r, lavori, True)}<div class="azioni"><a class="bt" href="{r}lavora-con-noi.html">Tutte le {len(LAVORI)} posizioni aperte</a></div></section>
</main>'''


def azienda(r):
    return f'''{apertura(r, ('v', 'colline', 'Colline toscane viste dall’alto'), 'Da Firenze, dentro gli ospedali d’Italia.', 'Siamo 686 persone in quindici regioni. I nostri tecnici lavorano sul posto, accanto ai reparti.')}
<main><section class="sez due"><h2>Quello che ci sta a cuore</h2><div class="testo"><p class="grande">Il paziente deve poter avere una diagnosi in tempo e una terapia corretta. Perché succeda, gli apparecchi devono essere pronti, precisi e sicuri.</p><p>Chi lavora con noi conosce la macchina e conosce il reparto in cui viene usata. Sa che cosa significa fermarla un’ora e sa quando non si può aspettare.</p><p>Lavoriamo per enti e strutture sanitarie e ambientali, pubbliche e private.</p></div></section>
<section class="larga">{video(r, 'tecnico', 'Tecnico al lavoro su un componente elettronico')}</section>
<section class="sez" id="storia"><div class="testata"><h2>La storia</h2><p class="grande">Comincia con un professore che vedeva la tecnologia dalla parte del paziente.</p></div>
<ol class="tempo"><li><b>1980</b><div><h3>Nasce Hospital Consulting</h3><p>La fonda il professor Silvano Dubini, pioniere dell’ingegneria clinica in Italia, con Marisa Giampaoli. È la prima società italiana di consulenza sulla sicurezza delle tecnologie biomediche.</p></div></li>
<li><b>2012</b><div><h3>Entra un socio tedesco</h3><p>Hermed, società tedesca controllata da Fresenius, acquisisce il 93% dell’azienda.</p></div></li>
<li><b>2019</b><div><h3>Diventiamo una grande impresa</h3><p>Con 53,1 milioni di euro di ricavi l’azienda rientra tra le società di grandi dimensioni.</p></div></li>
<li><b>2024</b><div><h3>Il passaggio di testimone</h3><p>Marisa Giampaoli lascia la guida. Le succede l’ingegner Giovanni Ricci, che di Dubini è stato allievo. L’ingegner Giuseppe Viliani è vicepresidente.</p></div></li>
<li><b>2025</b><div><h3>Fresenius Health Services</h3><p>Hospital Consulting entra nella nuova Fresenius Health Services, controllata direttamente da Fresenius SE.</p></div></li></ol></section>
<section class="sez chiaro origine"><div><h2>I fondatori</h2><p>Silvano Dubini voleva un gruppo di professionisti capace di dare agli ospedali tutto ciò che serve, a parte la cura medica. Marisa Giampaoli ha portato avanti quel progetto fino al 2024.</p></div><figure>{img(r, 'fondatori', 'Silvano Dubini e Marisa Giampaoli')}<figcaption>Silvano Dubini e Marisa Giampaoli</figcaption></figure></section>
<section class="sez scuro due" id="gruppo"><h2>Parte di Fresenius</h2><div class="testo"><p class="grande">Fresenius è un gruppo tedesco della sanità, conosciuto in tutto il mondo.</p><p>Per noi significa lavorare con una rete internazionale e restare un’azienda italiana, con sede a Bagno a Ripoli e tecnici sul posto.</p><div class="azioni"><a class="link" href="https://www.fresenius.com/">fresenius.com</a><a class="link" href="http://www.hermed.de/">hermed.de</a></div></div></section>
<section class="sez"><div class="testata"><h2>I numeri</h2><p>Persone: bilancio SA8000, dati al 31 dicembre 2025. Strutture, dispositivi e posti letto: profilo aziendale, marzo 2022.</p></div>
<dl class="cifre"><div><dt>persone</dt><dd>686</dd></div><div><dt>ore di formazione nel 2025</dt><dd>7.042</dd></div><div><dt>assunzioni a tempo indeterminato</dt><dd>99%</dd></div><div><dt>strutture gestite, circa</dt><dd>140</dd></div><div><dt>dispositivi e strumenti in gestione, circa</dt><dd>300.000</dd></div><div><dt>posti letto, circa</dt><dd>38.400</dd></div></dl></section>
{seguente(r, 'servizi.html', 'Vai a', 'Servizi')}</main>'''


def servizi(r):
    return f'''{apertura(r, ('v', 'monitor', 'Monitor con i parametri vitali di un paziente'), 'Tutto quello che tiene in piedi un ospedale.', 'Dieci servizi, da scegliere uno alla volta o da affidarci insieme.')}
<main><section class="sez">{griglia(r, SERVIZI)}</section>{seguente(r, 'contatti.html', 'Hai una struttura da seguire?', 'Parliamone')}</main>'''


def blocco(titolo, corpo, classe=''): return f'<section class="sez {classe}"><div class="due"><h2>{titolo}</h2><div>{corpo}</div></div></section>'
def largo(r, m): return f'<section class="larga">{media(r, m)}</section>'
def intro(grande, *p): return '<div class="testo"><p class="grande">' + grande + '</p>' + ''.join(f'<p>{x}</p>' for x in p) + '</div>'


CORPI = {
 'ingegneria-clinica': ('Ogni apparecchio ha qualcuno che lo segue.', 'Dal giorno in cui entra in ospedale fino a quando viene dismesso.', ('v', 'risonanza', 'Risonanza magnetica'), lambda r: [
    blocco('Il metodo', intro('Lo chiamiamo Evidence Based Maintenance: decidiamo come e quando intervenire partendo da ciò che i dati dicono di ogni apparecchio.', 'I protocolli seguono le indicazioni dei costruttori e quelle nazionali ed europee. Un ventilatore e una bilancia non hanno bisogno delle stesse attenzioni.')),
    largo(r, ('v', 'ventilatore', 'Ventilatore polmonare in funzione')),
    f'<section class="sez"><div class="testata"><h2>Che cosa facciamo</h2><p class="grande">Il servizio può coprire tutto il parco macchine di una struttura.</p></div>' + righe([
        ('Collaudo e inventario', 'Verifichiamo gli apparecchi al loro arrivo e li registriamo. Da quel momento ognuno ha una sua storia, sempre consultabile.'),
        ('Manutenzione programmata', 'Interventi preventivi a scadenza, prima che un componente ceda.'),
        ('Manutenzione correttiva', 'Ricerca del guasto, riparazione e nuovi controlli prima della riconsegna.'),
        ('Taratura e controlli di qualità', 'Controlliamo che ciò che si legge sullo schermo corrisponda alla realtà.'),
        ('Avvisi e richiami', 'Quando un costruttore segnala un problema, rintracciamo gli apparecchi interessati e seguiamo la correzione.'),
        ('Messa in servizio e addestramento', 'Prepariamo gli apparecchi nuovi e chi dovrà usarli.')]) + '</section>',
    '<section class="sez chiaro">' + f'<div class="due alta"><div>{img(r, "multimetro", "Misure elettriche con un multimetro")}</div><div class="testo"><h2>Persone, animali, ambiente</h2><p>One Health è l’approccio che lega la salute umana a quella degli animali e degli ecosistemi. Curiamo gli strumenti di chi lavora in tutti e tre i campi, con lo stesso metodo.</p><div class="azioni"><a class="link" href="https://www.iss.it/one-health">One Health, Istituto Superiore di Sanità</a></div></div></div></section>']),
 'risk-management': ('Il pericolo si cerca prima.', 'Convalide, controlli e valutazione dei rischi per chi viene curato e per chi cura.', ('v', 'ferri', 'Strumenti chirurgici'), lambda r: [
    blocco('Sterile vuol dire dimostrato', intro('Uno strumento chirurgico passa da una persona all’altra. In mezzo ci sono lavaggio e sterilizzazione, e quel passaggio va provato con le misure.', 'Convalidiamo le apparecchiature e i processi, e consegniamo la documentazione a chi ne risponde.')),
    largo(r, ('f', 'lampade', 'Lampade di una sala operatoria')),
    '<section class="sez"><div class="testata"><h2>Dove interveniamo</h2></div>' + righe([
        ('Ambienti sanitari', 'Monitoraggio delle sale operatorie e degli altri ambienti critici.'),
        ('Lavaggio e sterilizzazione', 'Convalida delle apparecchiature che lavano, disinfettano e sterilizzano.'),
        ('Gestione del rischio', 'Analisi dei processi e misure per ridurre la probabilità che un errore arrivi al paziente.'),
        ('Sicurezza di chi lavora', 'Valutazione dei rischi nei luoghi di lavoro secondo il DLgs 81/08.')]) + f'<div class="azioni"><a class="link" href="{r}storie/infezioni-ospedaliere.html">Il nostro lavoro sulle infezioni ospedaliere</a></div></section>']),
 'consulenza': ('Prima di decidere, i numeri giusti.', 'Affianchiamo le direzioni sanitarie, tecniche e amministrative nelle scelte che pesano per anni.', ('f', 'corsia-luce', 'Corridoio di ospedale illuminato dalle finestre'), lambda r: [
    blocco('Una tecnologia nuova conviene davvero?', intro('L’Health Technology Assessment risponde con metodo. Mette sul tavolo efficacia, sicurezza, costi e conseguenze sull’organizzazione.', 'Così chi compra può spiegare perché ha scelto quell’apparecchio e non un altro.')),
    affianco(r, ('v', 'tac', 'Paziente durante una TAC'), 'Quando ci chiamano', [
        ('Per aprire o accreditare', 'Supporto alle pratiche di autorizzazione e accreditamento delle strutture sanitarie.'),
        ('Per acquistare', 'Consulenza sull’acquisto delle apparecchiature e analisi di costo ed efficacia.'),
        ('Per traslocare', 'Trasferimento di strutture sanitarie, con la programmazione di ogni passaggio.'),
        ('Per organizzarsi meglio', 'Analisi dei processi e dei flussi di lavoro, piani di manutenzione, misura delle prestazioni.'),
        ('Per fare ordine nei dati', 'Armonizzazione delle codifiche dei dispositivi medici.')])]),
 'progettazione': ('Un ospedale si progetta dal letto in fuori.', 'Architettura, strutture e impianti pensati per chi cura e per chi viene curato.', ('v', 'progetto', 'Tavole di progetto su un tavolo di lavoro'), lambda r: [
    blocco('Chi progetta conosce le macchine', intro('Una risonanza pesa tonnellate, scalda e disturba ciò che le sta intorno. Una sala operatoria ha bisogno di aria pulita. Sono cose che sappiamo perché quegli apparecchi li seguiamo ogni giorno.')),
    affianco(r, ('f', 'magnete', 'Risonanza magnetica nella sua sala'), 'Dal primo studio al cantiere', [
        ('Fattibilità', 'Studi preliminari e progettazione funzionale di reparti e servizi.'),
        ('Edificio', 'Progetto architettonico, strutturale e integrato.'),
        ('Impianti', 'Elettrici, meccanici, idrici, gas e impianti speciali.'),
        ('Antincendio', 'Progettazione della sicurezza contro gli incendi.'),
        ('Cantiere', 'Direzione dei lavori e coordinamento della sicurezza, in progettazione e in esecuzione.')]) + f'<section class="sez stretta"><a class="link" href="{r}storie/ospedale-del-futuro.html">L’Ospedale del Futuro</a></section>']),
 'cyber-security': ('Anche una pompa è un computer.', 'Gli apparecchi medici collegati in rete vanno protetti come il resto dell’ospedale, senza fermare la cura.', ('v', 'rete', 'Cavi di rete collegati a un armadio dati'), lambda r: [
    blocco('Si parte da un elenco', intro('Nessuno può difendere ciò che non sa di avere. Il sistema trova da solo i dispositivi medici collegati alla rete e ne analizza il traffico in tempo reale.', 'Quando qualcosa si comporta in modo strano, lo si vede.')),
    '<section class="sez scuro"><div class="testata"><h2>Quattro passaggi</h2></div><ol class="quattro"><li><h3>Censimento</h3><p>Tutti gli apparecchi in rete, uno per uno.</p></li><li><h3>Valutazione</h3><p>Il rischio di ognuno, individuato e misurato.</p></li><li><h3>Trattamento</h3><p>Le misure per ridurlo, in ordine di urgenza.</p></li><li><h3>Sorveglianza</h3><p>Un centro operativo di sicurezza (SOC) continua a controllare.</p></li></ol></section>',
    '<section class="sez">' + f'<div class="due alta"><div class="testo"><h2>Con chi usa gli apparecchi</h2><p>Aggiornare un dispositivo medico richiede attenzione: in quel momento potrebbe servire a un paziente. Per questo le difese si decidono insieme a chi conosce il reparto, con un supporto continuo.</p></div><div>{img(r, "consolle", "Consolle di comando in una sala di diagnostica")}</div></div></section>']),
 'monitoraggio-ambienti': ('Anche l’aria si misura.', 'Sale operatorie, reparti protetti e camere bianche, controllati con metodo.', ('v', 'camera-bianca', 'Operatore in tuta dentro una camera bianca'), lambda r: [
    blocco('Quello che non si vede', intro('Polveri, vapori, microbi, temperatura, umidità. In un ambiente protetto bastano piccole variazioni per creare un rischio.', 'Misuriamo, confrontiamo con i limiti e indichiamo che cosa migliorare.')),
    affianco(r, ('f', 'piastre', 'Piastre per analisi microbiologiche'), 'I controlli', [
        ('Chimici', 'Le sostanze presenti nell’aria di lavoro.'), ('Microclimatici', 'Temperatura, umidità e ricambio dell’aria.'), ('Microbiologici', 'La presenza di microrganismi nell’aria e negli ambienti.'),
        ('Ambienti protetti', 'Verifica periodica delle condizioni di progetto in sanità e nell’industria farmaceutica.')])]),
 'laboratori': ('Dietro un’analisi c’è uno strumento tarato.', 'Seguiamo i laboratori che controllano acqua, aria, alimenti, farmaci e salute degli animali.', ('v', 'laboratorio', 'Linea di strumenti in un laboratorio di analisi'), lambda r: [
    blocco('Una squadra per i laboratori', intro('Abbiamo tecnici dedicati agli strumenti di laboratorio, che lavorano insieme ai costruttori.', 'Seguiamo agenzie regionali per l’ambiente (ARPA), istituti zooprofilattici e aziende farmaceutiche.')),
    '<section class="sez chiaro"><div class="salute">' + f'<div>{video(r, "acqua", "Campione d’acqua prelevato con un contagocce, accanto a un microscopio")}<h3>Agenzie per l’ambiente</h3></div><div>{video(r, "veterinario", "Un animale durante una visita veterinaria")}<h3>Istituti zooprofilattici</h3></div><div>{video(r, "provette", "Strumento con provette in un laboratorio di analisi")}<h3>Aziende farmaceutiche</h3></div>' + '</div></section>',
    '<section class="sez"><div class="testata"><h2>Che cosa è compreso</h2></div>' + righe([
        ('Collaudi', 'Prove di accettazione degli strumenti nuovi.'), ('Manutenzione', 'Programmata e correttiva, con i nostri tecnici e con i costruttori.'), ('Tarature e controlli', 'Verifica del funzionamento e della sicurezza elettrica.'), ('Gestione informatica', 'Scadenze, interventi e documenti in un solo sistema.')]) + '</section>']),
 'assistenza-tecnica': ('Formati da chi le costruisce.', 'Siamo Service Center per le apparecchiature Fresenius Kabi.', ('v', 'pompa', 'Pompa per infusione accanto a un letto di ospedale'), lambda r: [
    blocco('Goccia dopo goccia', intro('Una pompa per infusione deve dare la dose giusta per ore, anche di notte, anche quando nessuno la guarda.', 'I nostri tecnici sono formati e certificati dal costruttore.')),
    affianco(r, ('f', 'terapia-intensiva', 'Paziente collegato a un monitor in terapia intensiva'), 'Il servizio', [
        ('Riparazione', 'Manutenzione correttiva per conto di Fresenius Kabi Italia.'), ('Manutenzione programmata', 'La svolgiamo direttamente negli ospedali.'), ('Sicurezza elettrica', 'Verifiche periodiche su ogni apparecchio.')])]),
 'formazione': ('Chi sa usarla, la usa meglio.', 'Corsi per personale sanitario e tecnico, in aula e a distanza.', ('v', 'aula', 'Lezione in aula'), lambda r: [
    blocco('Corsi su misura', intro('Partiamo dagli apparecchi e dai problemi di chi seguirà il corso. I docenti sono persone che quel lavoro lo fanno.', 'Pensiamo noi a tutta l’organizzazione, dal programma alle iscrizioni.')),
    '<section class="sez chiaro"><div class="testata"><h2>Due modi per seguirli</h2></div>' + righe([('In presenza', 'In aula o direttamente nella tua struttura.'), ('A distanza', 'Lezioni online sulla nostra piattaforma, da seguire quando si può.')]) + f'<div class="azioni"><a class="link" href="{r}storie/formazione-continua.html">Come formiamo i nostri tecnici</a></div></section>',
    largo(r, ('v', 'ecografo', 'Operatore che usa un ecografo'))]),
 'it-solutions': ('La storia di ogni apparecchio, sempre a portata di mano.', 'Tre strumenti informatici che i nostri tecnici usano ogni giorno.', ('f', 'tablet', 'Operatrice sanitaria con un tablet'), lambda r: [
    '<section class="sez"><div class="righe">' + ''.join(f'<div id="{i}"><h2>{t}</h2><div class="testo"><p class="grande">{g}</p><p>{p}</p></div></div>' for i, t, g, p in [
        ('biogest', 'Biogest NT', 'L’archivio di tutto il parco macchine.', 'È un’applicazione web sviluppata da noi per gestire le apparecchiature biomedicali: inventario, scadenze, interventi, documenti.'),
        ('hctab', 'HCTab', 'Il rapporto si scrive sul posto.', 'Con il tablet il tecnico registra l’intervento mentre è ancora accanto all’apparecchio.'),
        ('expert-eye', 'Expert Eye', 'Un esperto accanto, anche a distanza.', 'Un collega specializzato vede quello che vede il tecnico e lo guida con voce e immagini. Nel 2022 il 70% dei casi si è risolto senza interventi esterni.')]) + f'</div><div class="azioni"><a class="link" href="{r}storie/expert-eye.html">Come funziona Expert Eye</a></div></section>',
    largo(r, ('f', 'riparazione', 'Riparazione di una scheda elettronica'))]),
}


def servizio(i):
    s, n, _, _ = SERVIZI[i]
    h1, testo, m, sez = CORPI[s]
    return lambda r: f'''{apertura(r, m, h1, f"<b>{n}.</b> {testo}", extra=f'<a class="bt" href="{r}contatti.html?tema={s}">Scrivici</a>')}
<main>{"".join(sez(r))}{altri(r, s)}{seguente(r, f'contatti.html?tema={s}', n, 'Parliamo della tua struttura')}</main>'''


def garanzie(r):
    return f'''{apertura(r, ('f', 'lampada-scura', 'Lampada chirurgica nella penombra'), 'Le carte in regola, tutte da leggere.', 'Certificazioni, regole e documenti a cui ci atteniamo. Li trovi qui, senza doverli chiedere.')}
<main><div class="sez guida"><nav class="lato" aria-label="In questa pagina"><a href="#certificazioni" class="qui">Certificazioni</a><a href="#sistema">Sistema integrato</a><a href="#etico">Codice etico</a><a href="#modello">Modello 231</a><a href="#whistleblowing">Whistleblowing</a><a href="#transparency">Transparency</a></nav><div><section id="certificazioni"><h2>Certificazioni</h2>{cert()}<p class="nota">Nel 2026 stiamo lavorando anche alla ISO 30415, su diversità e inclusione.</p></section>
<section id="sistema"><h2>Sistema integrato aziendale</h2><div class="testo"><p>Qualità, ambiente, sicurezza, dati, anticorruzione, responsabilità sociale e parità di genere fanno parte di un unico sistema. La politica aziendale ne stabilisce i principi e gli obiettivi.</p>{docs([('Politica del sistema integrato', UP + '2026/11/PoliticaSistemaIntegrato_Rev.8.pdf', 'PDF')])}</div></section>
<section id="etico"><h2>Codice etico</h2><div class="testo"><p>Dice come ci comportiamo con i pazienti, i clienti, i colleghi, i fornitori e le istituzioni. Vale per chiunque lavori con noi o per noi.</p>{docs([('Codice etico', UP + '2025/03/CodiceEtico_DOCHC05.pdf', 'PDF')])}</div></section>
<section id="modello"><h2>Modello organizzativo 231</h2><div class="testo"><p>Dal 2007 abbiamo un Modello di organizzazione, gestione e controllo secondo il DLgs 231/2001. Lo abbiamo aggiornato nel 2012, nel 2016 e nel 2021. Un Organismo di Vigilanza controlla che venga rispettato.</p></div></section>
<section id="whistleblowing"><h2>Whistleblowing</h2><div class="testo"><p>Chi viene a conoscenza di un illecito può segnalarlo in modo riservato attraverso una piattaforma dedicata. Chi segnala è protetto dalla legge.</p>{docs([('Fai una segnalazione', 'https://digitalroom.bdo.it/HOSPITALCONSULTING/home.aspx', 'Piattaforma'), ('Domande e risposte', UP + '2025/03/DOMANDE-E-RISPOSTE-SUL-WHISTLEBLOWING.pdf', 'PDF'), ('Procedura', UP + '2026/02/PCD-HC-75-Whistleblowing.pdf', 'PDF'), ('Linee guida ANAC, delibera 311 del 2023', 'https://www.anticorruzione.it/-/del.311.2023.linee.guida.whistleblowing', 'ANAC'), ('Linee guida ANAC, delibera 478 del 2025', 'https://www.anticorruzione.it/-/del.n.478-26.11.2025.llgg.wb', 'ANAC')])}</div></section>
<section id="transparency"><h2>Transparency</h2><div class="testo"><p>I rapporti con gli operatori sanitari seguono regole scritte. Per domande: <a href="mailto:transparency@hcspa.it">transparency@hcspa.it</a>.</p>{docs([('Dati sulla trasparenza, 30 giugno 2022', UP + '2022/06/2022-06-30_Trasparenza.pdf', 'PDF'), ('Transparency Guideline', UP + '2025/03/Transparency_Guideline.pdf', 'PDF')])}</div></section></div></div>
{seguente(r, 'responsabilita-sociale.html', 'Continua con', 'Responsabilità sociale')}</main>'''


def sociale(r):
    return f'''{apertura(r, ('f', 'culla', 'Infermiera accanto a un’incubatrice'), 'Per ogni figlio che nasce, un albero.', 'Un buono per le spese dei primi mesi, un percorso di coaching per i genitori e un albero piantato a suo nome con Treedom.')}
<main><section class="sez premessa"><p>Chi si prende cura delle macchine ha bisogno, a sua volta, di lavorare bene.</p><dl class="numeri"><div><dt>uomini</dt><dd>480</dd></div><div><dt>donne</dt><dd>206</dd></div><div><dt>persone assunte nel 2025</dt><dd>66</dd></div><div><dt>padri in congedo di paternità nel 2025</dt><dd>13</dd></div></dl></section>
<section class="sez chiaro"><div class="testata"><h2>Tempo per vivere</h2></div>{righe([('Orario flessibile', 'Quando le mansioni e l’organizzazione lo consentono.'), ('Lavoro a distanza', 'Per i ruoli che lo permettono, con giorni in più per i neogenitori.'), ('Part time reversibile', 'Si può ridurre l’orario e poi tornare indietro.'), ('Stage e scuola', 'Nel 2025 abbiamo attivato 16 tirocini e 11 percorsi con le scuole.')])}</section>
<section class="sez due"><h2>SA8000 e parità di genere</h2><div class="testo"><p>Il nostro sistema di gestione segue lo standard SA8000 sulla responsabilità sociale e la prassi UNI/PdR 125 sulla parità di genere. Riguarda, tra l’altro, salute e sicurezza, libertà di associazione, orario, retribuzione, divieto di discriminazione, lavoro minorile e lavoro forzato.</p>{docs([('Bilancio di responsabilità sociale, aprile 2026', UP + '2026/10/BilancioResponsabilitaSociale.pdf', 'PDF'), ('Standard SA8000:2014', UP + '2025/03/Standard-SA8000_2014.pdf', 'PDF')])}</div></section>
<section class="sez chiaro due"><h2>Segnalazioni e reclami</h2><div class="testo"><p>Chiunque può scrivere al nostro Social Performance Team. Ci si può rivolgere anche direttamente all’ente che ci certifica o a chi lo controlla.</p>{docs([('sa8000.spt@hcspa.it', 'mailto:sa8000.spt@hcspa.it', 'HC'), ('info@ciseonweb.it', 'mailto:info@ciseonweb.it', 'CISE, Forlì'), ('saas@saasaccreditation.org', 'mailto:saas@saasaccreditation.org', 'SAAS')])}</div></section>
{seguente(r, 'lavora-con-noi.html', 'Vuoi lavorare qui?', 'Posizioni aperte')}</main>'''


def lavora(r):
    ruoli = sorted({j['ruolo'].rsplit(' ', 1)[0] if j['ruolo'].startswith('Tecnico') else j['ruolo'] for j in LAVORI})
    return f'''{apertura(r, ('v', 'notte', 'Tecnico al lavoro di notte in un laboratorio elettronico'), 'Il tuo lavoro lo sentirà qualcuno che non incontrerai mai.', f'Oggi cerchiamo persone per {len(LAVORI)} posizioni, con esperienza o al primo impiego.', extra='<a class="bt" href="#posizioni">Vedi le posizioni</a>')}
<main><section class="sez due"><h2>Si impara accanto a chi sa</h2><div class="testo"><p class="grande">I primi tempi si lavora in affiancamento. Poi arrivano i corsi, in media dieci ore a testa nel 2025, e colleghi esperti da chiamare quando un guasto non si trova.</p><p>Il 99% delle assunzioni è a tempo indeterminato. Il contratto è quello dei metalmeccanici.</p></div></section>
<section class="larga">{video(r, 'tecnico', 'Tecnico al lavoro su un componente elettronico')}</section>
<section class="sez" id="posizioni"><div class="testata"><h2>Posizioni aperte</h2><p>Aggiornate al 24 dicembre 2026.</p></div><div class="filtro"><label for="zona">Che lavoro cerchi?</label><select id="zona"><option value="">Tutti i ruoli</option>{"".join(f"<option>{x}</option>" for x in ruoli)}</select><span id="conto" aria-live="polite">{len(LAVORI)} posizioni</span></div>{posti(r, LAVORI)}</section>
<section class="sez chiaro due"><h2>Non trovi il tuo ruolo?</h2><div class="testo"><p>Lascia il curriculum lo stesso. Valutiamo le candidature in base al merito, senza distinzioni di genere, età, origine o religione.</p><div class="azioni"><a class="bt" href="https://ego.hc-web.it/add/curricula/">Compila il curriculum</a><a class="link" href="mailto:ufficio.personale@hcspa.it">ufficio.personale@hcspa.it</a></div></div></section></main>'''


def lavoro(j):
    def f(r):
        c = ''
        for t, b in j['sez']:
            c += (f'<h2>{e(t)}</h2>' if t else '') + ''.join(lista([e(x.replace('(manutenzioni preventive, VSE e controlli funzionali;', '(manutenzioni preventive, VSE e controlli funzionali);')) for x in p], '') if isinstance(p, list) else f'<p>{e(p)}</p>' for p in b)
        g, m, a = j['data'][8:], j['data'][5:7], j['data'][:4]
        mail = f'mailto:ufficio.personale@hcspa.it?subject={__import__("urllib.parse").parse.quote(j["ogg"])}'
        return f'''<main><section class="sez"><p><a class="link" href="{r}lavora-con-noi.html#posizioni">Tutte le posizioni</a></p><h1 class="titolo">{j["ruolo"]}, {j["luogo"]}</h1>
<div class="annuncio"><div class="testo">{c}</div><aside><dl><dt>Dove</dt><dd>{dove(j)}</dd><dt>Retribuzione</dt><dd>{paga(j)}</dd><dt>Orario</dt><dd>Tempo pieno, 40 ore</dd><dt>Pubblicata il</dt><dd>{int(g)}/{int(m)}/{a}</dd></dl><a class="bt" href="{mail}">Candidati via email</a><p>L’email si apre già con l’oggetto giusto. Allega il curriculum.</p></aside></div></section></main>'''
    return f


def storie(r):
    return f'''<main><section class="sez"><div class="testata"><h1 class="titolo">Storie dal nostro lavoro</h1><p class="grande">Reparti, colleghi, progetti. Dal 2018 in poi.</p></div>
<ul class="storie">{"".join(f'<li><a href="{r}storie/{s}.html">' + (img(r, m[1], m[2]) if m[0] == 'f' else f'<img src="{r}video/{m[1]}.webp" alt="{m[2]}" loading="lazy">') + f'<small>{d}</small><h3>{t}</h3></a></li>' for s, d, t, m, *_ in STORIE)}</ul></section></main>'''


def storia(i):
    s, d, t, m, su, corpo, orig = STORIE[i]
    dopo = STORIE[(i + 1) % len(STORIE)]
    return lambda r: f'''{apertura(r, m, t, d)}
<main><article class="sez articolo"><p class="grande">{su}</p><div class="testo">{"".join(x if x.startswith("<") else f"<p>{x}</p>" for x in corpo)}</div><div class="azioni"><a class="link" href="{NEWS}{orig}">{ORIG}</a><a class="link" href="{r}storie.html">Tutte le storie</a></div></article>{seguente(r, f'storie/{dopo[0]}.html', 'La prossima storia', dopo[2])}</main>'''


def contatti(r):
    temi = ''.join(f'<option data-s="{s[0]}">{s[1]}</option>' for s in SERVIZI)
    return f'''<main><section class="sez"><h1 class="titolo">Che cosa possiamo fare per la tua struttura?</h1>
<div class="due contatti"><div><p class="grande"><a href="tel:+39055649851">055 649851</a><br><a href="mailto:info@hcspa.it">info@hcspa.it</a></p>{righe([('Sede', '<p>Via di Scolivigne 60/1, località Grassina<br>50012 Bagno a Ripoli (Firenze)<br><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query=Hospital+Consulting+Via+di+Scolivigne+60%2F1+Bagno+a+Ripoli">Apri in Google Maps</a></p>'), ('Lavoro', '<p><a href="mailto:ufficio.personale@hcspa.it">ufficio.personale@hcspa.it</a></p>'), ('Privacy', '<p><a href="mailto:dpo@hcspa.it">dpo@hcspa.it</a></p>'), ('Transparency', '<p><a href="mailto:transparency@hcspa.it">transparency@hcspa.it</a></p>'), ('Responsabilità sociale', '<p><a href="mailto:sa8000.spt@hcspa.it">sa8000.spt@hcspa.it</a></p>')])}</div>
<form class="modulo" id="modulo"><label>Nome e cognome<input name="nome" autocomplete="name" required></label><label>Struttura o azienda<input name="ente" autocomplete="organization" required></label><label>Telefono, se vuoi essere richiamato<input name="telefono" type="tel" autocomplete="tel"></label><label>Argomento<select name="tema"><option>Informazioni generali</option>{temi}</select></label><label>Messaggio<textarea name="testo" rows="6" required></textarea></label><button class="bt">Prepara l’email</button><small id="esito" aria-live="polite">Il messaggio si apre nel tuo programma di posta, pronto da inviare. Il sito non conserva i tuoi dati.</small></form></div></section>
<section class="larga">{video(r, 'colline', 'Colline toscane viste dall’alto')}</section></main>'''


def privacy(r):
    return f'''<main><section class="sez"><h1 class="titolo">Privacy policy</h1><div class="testo"><p class="grande">Il titolare del trattamento è H.C. Hospital Consulting S.p.A., Via di Scolivigne 60/1, 50012 Bagno a Ripoli (Firenze), telefono 055 649851.</p>
<h2>Responsabile della protezione dei dati</h2><p>Puoi scrivere al Data Protection Officer a <a href="mailto:dpo@hcspa.it">dpo@hcspa.it</a>, oppure per posta all’indirizzo della sede.</p>
<h2>Che cosa succede quando ci scrivi</h2><p>Il modulo dei contatti prepara un’email nel tuo programma di posta. I dati arrivano a noi solo se la invii, e li usiamo per risponderti.</p>
<h2>Cookie</h2><p>Queste pagine non usano cookie di profilazione né di terze parti.</p>
<h2>I tuoi diritti</h2><p>Puoi chiedere di consultare, correggere o cancellare i tuoi dati, di limitarne l’uso, di riceverli in un formato leggibile e di opporti al trattamento. Puoi ritirare il consenso quando vuoi. Se pensi che qualcosa non vada, puoi rivolgerti al Garante per la protezione dei dati personali.</p>
<h2>Documenti</h2>{docs([('Informativa per i fornitori', UP + '2025/07/Informativa_Privacy_fornitori_rev2.pdf', 'PDF'), ('Informativa completa del sito attuale', 'https://hospital-consulting.it/qualita-e-ambiente-2/#privacy', 'Pagina')])}</div></section></main>'''


def note(r):
    return f'''<main><section class="sez"><h1 class="titolo">Note su foto e filmati</h1><div class="testo"><p class="grande">Le immagini di queste pagine raccontano il settore. Non mostrano ospedali clienti, dipendenti o pazienti di Hospital Consulting.</p><p>Foto e filmati vengono da Pexels, con licenza libera. Fanno eccezione il ritratto dei fondatori, la foto del Forum Sistema Salute 2020 e i marchi, che appartengono all’azienda e al gruppo Fresenius.</p></div></section></main>'''


def main():
    shutil.copy(os.path.join(QUI, 'hospital.css'), os.path.join(OUT, 'stile.css'))
    shutil.copy(os.path.join(QUI, 'hospital.js'), os.path.join(OUT, 'sito.js'))
    H = ' | Hospital Consulting'
    pagina('index.html', 'Hospital Consulting | Ingegneria clinica dal 1980', 'Dal 1980 Hospital Consulting collauda, controlla e ripara gli apparecchi di ospedali e laboratori in tutta Italia. Sede a Bagno a Ripoli, Firenze.', home)
    pagina('azienda.html', 'Chi siamo e la nostra storia' + H, 'Fondata nel 1980 dal professor Silvano Dubini, oggi parte di Fresenius Health Services: 686 persone in quindici regioni.', azienda)
    pagina('servizi.html', 'Servizi per ospedali e laboratori' + H, 'Ingegneria clinica, risk management, consulenza, progettazione, cyber security, monitoraggi, laboratori, assistenza, formazione, IT.', servizi)
    for i, s in enumerate(SERVIZI): pagina(f'servizi/{s[0]}.html', s[1] + H, s[2], servizio(i))
    pagina('garanzie.html', 'Certificazioni e documenti' + H, 'Certificazioni, codice etico, modello 231, whistleblowing e transparency di Hospital Consulting.', garanzie)
    pagina('responsabilita-sociale.html', 'Responsabilità sociale e parità di genere' + H, 'SA8000, UNI/PdR 125, sostegno ai genitori, orari flessibili.', sociale)
    pagina('lavora-con-noi.html', 'Lavora con noi' + H, f'{len(LAVORI)} posizioni aperte per tecnici biomedicali, di laboratorio, frigoristi e supervisori.', lavora)
    for j in LAVORI: pagina(f'lavoro/{j["slug"]}.html', f'{j["ruolo"]}, {j["luogo"]}' + H, f'{j["ruolo"]} a {dove(j)}: attività, requisiti e retribuzione.', lavoro(j))
    pagina('storie.html', 'Storie' + H, 'Reparti, colleghi e progetti raccontati da Hospital Consulting.', storie)
    for i, s in enumerate(STORIE): pagina(f'storie/{s[0]}.html', s[2] + H, s[4][:155], storia(i))
    pagina('contatti.html', 'Contatti' + H, 'Telefono 055 649851, info@hcspa.it. Via di Scolivigne 60/1, Bagno a Ripoli, Firenze.', contatti)
    pagina('privacy.html', 'Privacy policy' + H, 'Informativa sulla protezione dei dati personali.', privacy)
    pagina('note.html', 'Note su foto e filmati' + H, 'Provenienza delle immagini usate nel sito.', note)
    print(sum(f.endswith('.html') for _, _, v in os.walk(OUT) for f in v), 'pagine')


if __name__ == '__main__':
    main()
