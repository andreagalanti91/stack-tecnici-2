"""Sito completo di Strambi Srl. Uso: python3 _generatore/completi/strambi.py (dalla radice del repository).
Solo testi, foto e filmati: nessuna scena disegnata o animata. Fonti e dati da confermare: strambi.md."""
import html, os, shutil

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'strambi')
e = html.escape
TEL, MAIL = '0577 979471', 'info@strambisrl.it'

MENU = [
    ('Azienda', [('azienda.html', 'Chi siamo'), ('storia.html', 'La storia, dal 1962'), ('partner.html', 'I marchi che trattiamo'), ('certificazioni.html', 'Certificazioni')]),
    ('Pannelli', [('prodotti.html', 'Tutte le famiglie'), ('truciolare.html', 'Truciolare'), ('mdf.html', 'MDF'), ('compensati-multistrati.html', 'Compensati e multistrati'), ('listellare.html', 'Listellare'), ('lamellare.html', 'Lamellare'), ('fibra-di-legno.html', 'Fibra di legno'), ('alveolari.html', 'Pannelli alveolari'), ('bordi.html', 'Bordi')]),
    ('Laminati e usi', [('laminati.html', 'Laminati Arpa e FENIX'), ('applicazioni.html', 'Dove si usano')]),
    ('Servizi', [('sezionatura.html', 'Sezionatura a misura'), ('sezionatura.html#lista', 'Lista di taglio'), ('servizi.html#logistica', 'Magazzino'), ('servizi.html#imballaggio', 'Imballaggio'), ('servizi.html#trasporto', 'Trasporto'), ('contatti.html', 'Contatti')]),
]
DIRETTI = [('azienda.html', 'Azienda'), ('prodotti.html', 'Pannelli'), ('laminati.html', 'Laminati'), ('sezionatura.html', 'Taglio a misura'), ('servizi.html', 'Servizi'), ('contatti.html', 'Contatti')]


def testata(qui):
    link = ''.join(f'<a href="{u}"{" aria-current=page" if u == qui else ""}>{t}</a>' for u, t in DIRETTI)
    tutto = ''.join(f'<div><h2>{t}</h2>' + ''.join(f'<a href="{u}">{n}</a>' for u, n in v) + '</div>' for t, v in MENU)
    return f'''<header class="testa"><a href="index.html"><img src="foto/logo.webp" width="900" height="213" alt="Strambi, pannelli per l’industria del mobile. Pagina iniziale"></a>
<nav aria-label="Principale">{link}</nav><a class="chiama" href="tel:+390577979471" aria-label="Chiama {TEL}">Chiama<i>{TEL}</i></a><button class="apri" aria-expanded="false" aria-controls="tutto">Menu</button></header>
<nav class="tutto" id="tutto" aria-label="Tutte le pagine" hidden><div class="g">{tutto}</div></nav>'''


PIEDE = f'''<footer class="piede nero"><p class="grande">Hai un progetto da tagliare? Chiamaci.</p><a class="gig" href="tel:+390577979471">{TEL}</a>
<div class="g"><div><img src="foto/logo-chiaro.webp" width="900" height="213" alt="Strambi">Strambi Srl<br>Loc. Pian dei Peschi, S.S. Cassia km 250<br>53036 Poggibonsi (Siena)</div>
<div><a href="mailto:{MAIL}">{MAIL}</a><span>Fax 0577 979317</span><br><span>8.30-12.30 e 14.00-18.00</span></div>
<div><a href="prodotti.html">Pannelli</a><a href="laminati.html">Laminati</a><a href="sezionatura.html">Taglio a misura</a><a href="servizi.html">Servizi</a></div>
<div><a href="certificazioni.html">Certificazioni</a><a href="documenti/GDPR-Strambi-Srl-Informativa-Privacy-Cookies.pdf">Privacy e cookie</a><a href="documenti/strambi-srl-attestazione-accessibilita-digitale.pdf">Accessibilità</a><a href="https://www.facebook.com/strambisrl/">Facebook</a><a href="https://www.youtube.com/channel/UCUHFyH5-5OmomdM6RQonjUw">YouTube</a></div></div>
<small>P. IVA 00654280528, CCIAA Siena 81715, capitale sociale 90.000 €</small></footer>'''


def video(n, etichetta, subito=False):
    return f'<video src="video/{n}.mp4" poster="video/{n}.webp" muted loop playsinline preload="{"auto" if subito else "none"}" data-auto aria-label="{e(etichetta)}"></video>'


def img(n, alt, subito=False):
    return f'<img src="foto/{n}.webp" alt="{e(alt)}"{"" if subito else " loading=lazy"}>'


def capo(h1, testo, figura, colore='nero', extra=''):
    return f'<section class="capo"><div class="{colore}"><h1>{h1}</h1><p class="grande">{testo}</p>{extra}</div><div class="figura">{figura}</div></section>'


def bt(u, t, v=False): return f'<a class="bt{" v" if v else ""}" href="{u}">{t}</a>'
def azioni(*b): return '<div class="azioni">' + ''.join(b) + '</div>'
def film(yt, foto, t): return f'<button type="button" data-yt="{yt}">{img(foto, "")}<span>{t}</span></button>'


FILM = {'azienda': film('JY-U0FB_KNg', 'yt-azienda', 'Il magazzino al lavoro'), 'verticale': film('wIN9PqUYv0U', 'yt-verticale', 'Il taglio verticale'), 'giben': film('UROBsnfPj6o', 'yt-giben', 'La sezionatrice Giben'),
        'reggia': film('glvugs9jS84', 'yt-reggiatura', 'La reggiatura'), 'filma': film('zkVG3zmiOKs', 'yt-filmatura', 'La filmatura'), 'pallet': film('K7u4g62_iaE', 'yt-pallet', 'Il pallet pronto')}


def pagina(nome, titolo, descr, corpo):
    doc = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descr)}">
<link rel="icon" href="foto/icona.png">
<link rel="preload" href="font/anybody.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="stile.css">
<script src="../shared/js/moto.js"></script>
</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
{testata(nome)}
<main id="contenuto">
{corpo}
</main>
{PIEDE}
<script src="sito.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, nome), 'w', encoding='utf-8').write(doc)


# ---------------------------------------------------------------- pannelli
# versioni: dal sito attuale. chiavi per la scelta: acqua, fuoco, leggero, vista (legno a vista), finito (già rivestito), laccare, schienali
FAM = [
    ('truciolare', 'Truciolare', 'p-truciolato', 'Angolo di un pannello truciolare', 'Il punto di partenza di quasi ogni mobile', 'Particelle di legno pressate con resine. È stabile, piano e conveniente: per questo è la struttura di cucine, armadi e librerie.',
     [('Grezzo', ''), ('Nobilitato', 'finito'), ('Ignifugo', 'fuoco'), ('Idrofugo', 'acqua')],
     ['Fianchi, ripiani e strutture di mobili componibili', 'Ante e frontali già rivestiti, nella versione nobilitata', 'Arredi per locali pubblici, nella versione ignifuga'],
     'Il nobilitato è un truciolare rivestito con carte decorative melaminiche. In Toscana lo portiamo dal 1972, quando era appena nato.'),
    ('mdf', 'MDF', 'p-medium-density-fiberboard', 'Pannelli MDF di vari spessori disposti a ventaglio', 'Si fresa, si sagoma, si lacca', 'Medium density fiberboard: fibre di legno finissime, compatte in tutto lo spessore. Il bordo resta liscio anche dopo una fresatura.',
     [('Grezzo', 'laccare'), ('Light', 'leggero laccare'), ('Ultralight', 'leggero laccare'), ('Nobilitato', 'finito'), ('Laccato', 'finito'), ('Ignifugo', 'fuoco'), ('Idrofugo', 'acqua')],
     ['Ante pantografate e profili sagomati', 'Superfici da laccare', 'Elementi grandi e leggeri, con le versioni light e ultralight'],
     'Se il pezzo va verniciato, parti da qui. Se deve anche pesare poco, chiedici la versione light.'),
    ('compensati-multistrati', 'Compensati e multistrati', 'p-compensato-multistrato', 'Fogli di multistrato sovrapposti', 'Tanti strati sottili, uno contro l’altro', 'Fogli di legno incollati con le venature incrociate. Resistono alla flessione e tengono bene le viti, anche con spessori ridotti.',
     [('Pioppo', 'leggero vista'), ('Betulla', 'vista'), ('Abete', 'vista'), ('Pino', 'vista'), ('Speciali', ''), ('Placcati', 'vista finito'), ('Marini', 'acqua')],
     ['Sedute, cassetti e strutture sollecitate', 'Arredi con il bordo a vista', 'Ambienti umidi, con i compensati marini'],
     'Il pioppo è il più leggero, la betulla la più compatta. Dicci che carico deve portare e scegliamo insieme.'),
    ('listellare', 'Listellare', 'p-listellato', 'Sezione di pannelli listellari con MDF', 'Un’anima di legno, due facce lisce', 'Listelli di legno affiancati e chiusi tra due strati. Unisce la leggerezza del legno e una superficie pronta da rivestire.',
     [('Grezzo', ''), ('Con MDF', 'laccare'), ('Placcato', 'vista finito'), ('Lamellare Fromager', 'leggero')],
     ['Ante e ripiani di grandi dimensioni', 'Porte e pannellature', 'Mobili in cui il peso conta'],
     'Con le facce in MDF si lacca bene. Placcato, mostra il legno.'),
    ('lamellare', 'Lamellare', 'p-lamellato', 'Pannelli lamellari di abete con nodi a vista', 'Legno massello, in formato pannello', 'Lamelle di legno massello incollate tra loro. Ha la venatura e il calore del legno, con la praticità di un pannello.',
     [('Legno massello', 'vista'), ('Pioppo', 'vista leggero'), ('Abete', 'vista'), ('Tipo parquet, in legno pregiato', 'vista')],
     ['Piani di tavoli e scrivanie', 'Mensole e scale', 'Arredi in cui il legno si deve vedere e toccare'],
     'Il lamellare tipo parquet è in legno pregiato, pensato per l’arredamento.'),
    ('fibra-di-legno', 'Fibra di legno', 'p-fibra-di-legno', 'Pannelli in fibra di legno impilati', 'Il lato che non si vede', 'Pannelli in fibra di legno, grezzi o laccati. La versione laccata nasce per gli schienali dei mobili.',
     [('Grezza', ''), ('Laccata per schienali', 'schienali finito')],
     ['Schienali di armadi, basi e pensili', 'Fondi di cassetti', 'Riempimenti e pannellature leggere'],
     'Per gli schienali puoi ordinare la fibra laccata insieme agli altri pezzi del mobile.'),
    ('alveolari', 'Pannelli alveolari', 'p-alveolare', 'Struttura a nido d’ape di un pannello alveolare', 'Spessore senza peso', 'All’interno hanno una struttura a nido d’ape, quasi tutta aria. Permettono spessori importanti con un peso molto ridotto.',
     [('A nido d’ape', 'leggero')],
     ['Mensole e piani di grosso spessore', 'Porte e ante di grandi dimensioni', 'Arredi per fiere, negozi e allestimenti'],
     'Per i fissaggi servono accorgimenti diversi rispetto a un pannello pieno: ne parliamo prima dell’ordine.'),
    ('bordi', 'Bordi', 'p-bordi', 'Bordi decorativi per pannelli in vari colori', 'L’ultimo tocco al pannello', 'Il bordo chiude il pannello, lo protegge dagli urti e dall’umidità e completa il colore.',
     [('Melaminico', 'finito'), ('Laminato', 'finito'), ('PVC', 'finito acqua'), ('ABS', 'finito acqua'), ('Vero legno', 'vista')],
     ['Finitura di ripiani, fianchi e ante', 'Protezione degli spigoli più esposti', 'Bordi in vero legno per pannelli placcati'],
     'Porta il campione del pannello o dicci il codice del decoro: cerchiamo il bordo giusto.'),
]


CHE = {'acqua': 'Resiste meglio all’umidità', 'fuoco': 'Reagisce meglio al fuoco', 'leggero': 'Pesa poco', 'laccare': 'Si lacca bene', 'finito': 'Già rivestito', 'vista': 'Mostra il legno', 'schienali': 'Per gli schienali'}
FILMATO = {'truciolare': ('lama', 'Una lama taglia un pannello nobilitato'), 'mdf': ('cnc', 'Una fresa lavora un pannello'), 'compensati-multistrati': ('multistrato', 'Due pannelli di legno appoggiati sul banco'), 'listellare': ('pannelli', 'Pannelli in piedi in un magazzino'),
           'lamellare': ('tagli', 'Listelli di legno tagliati in serie'), 'fibra-di-legno': ('cassetto', 'Un cassetto si chiude piano'), 'alveolari': ('ristorante', 'Il tavolo di un ristorante'), 'bordi': ('cucina', 'Una cucina con le ante rifinite')}


def salti(v): return '<nav class="schede" aria-label="In questa pagina">' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in v) + '</nav>'


def carte(v):
    return '<div class="carte">' + ''.join(f'<a href="{u}">{m}<b>{t}</b><span>{d}</span></a>' for u, m, t, d in v) + '</div>'


def scheda(i):
    s, n, f, alt, tit, d, tipi, usi, cons = FAM[i]
    ogg = f'Richiesta: {n}'.replace(' ', '%20')
    schede = ''.join(f'<a href="{x[0]}.html"{" aria-current=page" if x[0] == s else ""}>{x[1]}</a>' for x in FAM)
    versioni = ''.join(f'<li>{t}<span>{", ".join(CHE[k] if j == 0 else CHE[k].lower() for j, k in enumerate(c.split()))}</span></li>' for t, c in tipi)
    altre = [FAM[(i + k) % len(FAM)] for k in (1, 2, 3)]
    return f'''<nav class="schede" aria-label="Famiglie di pannelli">{schede}</nav>
<section class="scheda"><div class="foto">{img(f, alt, True)}</div><div><h1>{n}</h1><p class="grande">{d}</p>
<h2 class="mini">Le versioni che trattiamo</h2><ul class="versioni">{versioni}</ul>
{azioni(bt(f"mailto:{MAIL}?subject={ogg}", "Chiedi disponibilità e prezzo"), bt("sezionatura.html#lista", "Fallo tagliare a misura", True))}</div></section>
<section class="scena">{video(*FILMATO[s])}<div class="nero"><h2>{tit}</h2><ul class="punti grande">{"".join(f"<li>{u}</li>" for u in usi)}</ul></div></section>
<section class="sez due"><h2>Un consiglio</h2><p class="grande">{cons}</p></section>
<section class="sez" style="padding-top:0"><h2 class="medio">Confronta con</h2>{carte([(x[0] + ".html", img(x[2], ""), x[1], x[4]) for x in altre])}</section>'''


USI = [('cucina', 'cucina', 'v', 'Cucine', 'Vapore, calore, ante aperte cento volte al giorno', 'Una cucina con top chiaro e pensili',
        'Qui il pannello lavora più che altrove. Per le strutture va bene un truciolare nobilitato, idrofugo vicino al lavello. Per ante e piani si sceglie un laminato resistente o una superficie opaca che non tiene le impronte.', [('truciolare.html', 'Truciolare idrofugo'), ('laminati.html', 'Laminati Arpa e FENIX'), ('bordi.html', 'Bordi in ABS')]),
       ('casa', 'libri', 'v', 'Librerie e soggiorni', 'Ripiani che portano peso per anni', 'Una mano prende un libro da uno scaffale',
        'I libri pesano e il ripiano non deve piegarsi. Contano lo spessore, la luce tra i fianchi e il tipo di pannello. Il multistrato regge bene, il listellare alleggerisce i pezzi grandi.', [('compensati-multistrati.html', 'Multistrato di betulla'), ('listellare.html', 'Listellare placcato'), ('lamellare.html', 'Lamellare')]),
       ('camere', 'cassetto', 'v', 'Armadi e cassettiere', 'Cassetti che si chiudono dritti', 'Un cassetto si chiude piano',
        'Il cassetto scorre se i pezzi sono in squadra. Per questo li tagliamo a controllo numerico, tutti uguali. Per gli schienali c’è la fibra di legno già laccata.', [('mdf.html', 'MDF laccato'), ('fibra-di-legno.html', 'Fibra per schienali'), ('sezionatura.html', 'Taglio a misura')]),
       ('hotel', 'hotel', 'v', 'Hotel', 'La stessa stanza, ripetuta cento volte', 'Una camera d’albergo con arredi in legno',
        'Servono tanti pezzi uguali, consegnati in ordine. Nei locali aperti al pubblico possono essere richiesti pannelli ignifughi: li abbiamo in truciolare e in MDF.', [('truciolare.html', 'Truciolare ignifugo'), ('mdf.html', 'MDF ignifugo'), ('servizi.html#imballaggio', 'Imballaggio')]),
       ('locali', 'ristorante', 'v', 'Ristoranti e negozi', 'Banconi, boiserie, tavoli', 'Un tavolo apparecchiato in un ristorante',
        'Il banco si pulisce ogni sera e prende urti ogni giorno. I laminati ad alta pressione resistono, gli alveolari permettono spessori importanti senza appesantire.', [('laminati.html', 'Laminati ad alta pressione'), ('alveolari.html', 'Pannelli alveolari'), ('lamellare.html', 'Lamellare tipo parquet')])]

MARCHI = [('arpa-industriale', 'Arpa Industriale'), ('fenix-ntm', 'FENIX NTM'), ('kaindl', 'Kaindl'), ('gruppo-mauro-saviola', 'Gruppo Mauro Saviola'), ('gruppo-frati', 'Gruppo Frati'), ('finsa', 'Finsa'), ('bipan', 'Bipan'), ('panguaneta', 'Panguaneta'), ('vigolungo', 'E. Vigolungo'), ('industria-compensati-colorno', 'Industria Compensati Colorno'), ('icl', 'ICL'), ('dainese', 'Dainese'), ('nordex', 'Nordex'), ('piarotto-legno', 'Piarotto Legno'), ('saveplanc', 'Saveplac'), ('sifar', 'Sifar Placcati'), ('taglio-legno', 'Taglio Legno')]
marchi = lambda: '<ul class="marchi">' + ''.join(f'<li>{img("m-" + f, n)}</li>' for f, n in MARCHI) + '</ul>'


# ---------------------------------------------------------------- pagine
BISOGNI = [('acqua', 'Resistere all’umidità'), ('fuoco', 'Reagire bene al fuoco'), ('leggero', 'Pesare poco'), ('laccare', 'Farsi laccare'), ('finito', 'Arrivare già rivestito'), ('vista', 'Mostrare il legno'), ('schienali', 'Fare da schienale')]


def home():
    fog = [(0, 'Per la struttura di quasi ogni mobile'), (3, ''), (1, 'Da fresare e laccare'), (4, ''), (5, ''), (2, 'Pioppo, betulla, abete, pino'), (7, ''), (6, '')]
    foglio = ''.join(f'<a class="f{i + 1}" href="{FAM[k][0]}.html">{img(FAM[k][2], "")}<span>{FAM[k][1]}{f"<small>{t}</small>" if t else ""}</span></a>' for i, (k, t) in enumerate(fog))
    usi = ''.join(f'<a href="applicazioni.html#{i}"{" class=si" if n == 0 else ""}>{video(v, alt)}<span>{t}<small>{s}</small></span></a>' for n, (i, v, _, t, s, alt, _, _) in enumerate(USI))
    return f'''<section class="prima">{video('hero', 'Una famiglia fa colazione in una cucina con ante e tavolo in legno', True)}
<div class="sopra"><h1 class="gig">Prima era un pannello.</h1><div><p class="grande">Pannelli e laminati per chi costruisce mobili. A Poggibonsi, dal 1962.</p><div class="azioni">{bt('prodotti.html', 'Scegli il pannello')}{bt('sezionatura.html#lista', 'Manda la lista di taglio', True)}</div></div></div></section>
<section class="piena">{img('sede', 'La sede di Strambi a Poggibonsi, con l’insegna sulla facciata')}<div class="fascia arancio"><h2 class="gig">E prima ancora era qui.</h2>
<div class="sotto"><p class="grande testo">Teniamo i pannelli in magazzino, li tagliamo a misura e li consegniamo in tutta la Toscana e in Umbria.</p><dl class="numeri"><div><dt>metri quadrati coperti, circa</dt><dd>8.000</dd></div><div><dt>autocarri di proprietà</dt><dd>4</dd></div><div><dt>persone</dt><dd>14</dd></div></dl></div></div></section>
<section class="sez" style="padding-bottom:clamp(30px,4vw,60px)"><div class="intro" style="margin:0"><h2>Otto famiglie di pannelli, un solo magazzino</h2><p class="grande">Grezzi, nobilitati, laccati, ignifughi, idrofughi. Anche in piccole quantità.</p></div></section>
<section class="foglio" aria-label="Famiglie di pannelli">{foglio}</section>
<section class="sez aiuto"><h2 class="medio">Non sai quale? Il pannello deve…</h2><div class="bisogni">{"".join(f'<a href="prodotti.html?serve={k}">{t}</a>' for k, t in BISOGNI)}</div></section>
<section class="scena alta">{video('lama', 'Una lama taglia un pannello nobilitato')}<div class="nero"><h2>Tagliato qui, montato da te</h2><p class="grande">Due sezionatrici a controllo numerico, con lame e incisori al diamante. Tagliano fino a 6 metri di lunghezza e circa 50 metri cubi di pannelli al giorno.</p>{azioni(bt('sezionatura.html', 'La sezionatura a misura'))}</div></section>
<section class="terna">{img('pinze', 'Le pinze della sezionatrice tengono fermo il pannello')}{img('verticale', 'Un operatore al lavoro sulla sezionatrice verticale')}{img('reggiatura', 'Un pallet di pezzi tagliati viene reggiato')}</section>
<section class="sfalsa menta"><div class="grandefoto">{img('parete', 'La parete di campioni di laminato nella sede di Strambi')}</div><div class="parole"><h2>I colori si scelgono dal vivo</h2><p class="grande">I laminati vanno visti alla luce e toccati. Nella nostra sala campioni trovi i decorativi Arpa, che rappresentiamo dal 1978, e le superfici FENIX.</p>{azioni(bt('laminati.html', 'Laminati e superfici'), bt('contatti.html', 'Vieni a trovarci', True))}</div><div class="piccola">{video('campioni2', 'Una mano sposta campioni di materiali su un tavolo')}</div></section>
<section class="sez" style="padding-bottom:clamp(30px,4vw,60px)"><div class="intro" style="margin:0"><h2>Poi il pannello sparisce, e resta la casa</h2><p class="grande">Nessuno guarda un ripiano. Ci si appoggiano i libri, i piatti, la colazione del giorno dopo.</p></div></section>
<section class="usi" aria-label="Dove si usano i pannelli">{usi}</section>
<section class="meta"><div class="documento rovere" style="align-self:stretch">{img('atto-1962', 'Il documento della Camera di Commercio di Siena intestato a Silvano Strambi, 1962')}</div><div><h2>Silvano Strambi, 1962</h2><p class="grande">Comincia da solo, come rappresentante di cartoni e laminati plastici. Poggibonsi in quegli anni è famosa per i suoi mobili, e agli artigiani serve qualcuno che abbia i pannelli pronti.</p>{azioni(bt('storia.html', 'Leggi la storia'))}</div></section>
<section class="meta nero"><div><h2>Consegniamo con i nostri camion</h2><p class="grande">Quattro autocarri di varie portate partono da Poggibonsi per la Toscana e l’Umbria. Se hai fretta dillo subito: cerchiamo la soluzione più rapida.</p>{azioni(bt('servizi.html#trasporto', 'Magazzino e consegne'))}</div>{img('mezzi', 'I camion e i carrelli elevatori di Strambi davanti alla seconda unità')}</section>
<section class="sez"><div class="intro"><h2>I produttori che abbiamo scelto</h2><p class="grande">Italiani ed europei, per avere sempre il pannello adatto al lavoro.</p></div>{marchi()}</section>'''


def azienda():
    return capo('Il cliente ha uno spazio tutto suo', 'Lavoriamo con falegnami, artigiani e industrie del mobile. Teniamo il materiale in casa, lo tagliamo e lo consegniamo.', img('ingresso', 'L’ingresso della sede, con il pannello di campioni colorati', True)) + f'''
<section class="sez due"><h2>Cerchiamo la soluzione insieme</h2><div class="testo grande"><p>Da noi il cliente viene prima di tutto. Per questo in sede c’è uno spazio dedicato ai suoi progetti, con i campioni da toccare e i materiali più recenti.</p><p>Trattiamo pannelli in legno e derivati, grezzi e decorativi. Ogni giorno investiamo per migliorare il servizio.</p></div></section>
<section class="meta">{img('accoglienza', 'La reception, con un vecchio banco da falegname')}<div class="menta" style="align-self:stretch;display:flex;flex-direction:column;justify-content:center"><h2>Un banco da falegname in ingresso</h2><p class="grande">È lì per ricordare da dove veniamo. Accanto ci sono i cataloghi, i campioni e qualcuno che risponde.</p></div></section>
<section class="sez nero"><div class="intro"><h2>Al lavoro, senza copione</h2><p class="grande">Tre filmati girati nei nostri reparti. Si aprono con YouTube.</p></div><div class="film">{FILM['azienda']}{FILM['giben']}{FILM['filma']}</div></section>
<section class="sez"><div class="intro"><h2>Due unità, a 200 metri l’una dall’altra</h2><p class="grande">La prima è sulla Cassia, la seconda in via dei Gelsi. Entrambe in località Pian dei Peschi, a Poggibonsi.</p></div>
<div class="due" style="gap:var(--lama)"><figure>{img('sede', 'La sede sulla Cassia').replace('<img', '<img style="width:100%;aspect-ratio:3/2;object-fit:cover"')}<figcaption>Unità 1, S.S. Cassia km 250.</figcaption></figure><figure>{img('unita-due', 'La seconda unità in via dei Gelsi').replace('<img', '<img style="width:100%;aspect-ratio:3/2;object-fit:cover"')}<figcaption>Unità 2, via dei Gelsi. Costruita nel 2007 per il secondo impianto di taglio.</figcaption></figure></div></section>
<section class="sez chiaro"><dl class="numeri"><div><dt>metri quadrati coperti, circa</dt><dd>8.000</dd></div><div><dt>metri quadrati di piazzali</dt><dd>12.000</dd></div><div><dt>sezionatrici a controllo numerico</dt><dd>2</dd></div><div><dt>carrelli elevatori</dt><dd>5</dd></div></dl></section>
<section class="sez"><h2 class="medio">Conoscici meglio</h2>{carte([('storia.html', img('corsia-1991', ''), 'La storia, dal 1962', 'Dal primo magazzino a oggi'), ('partner.html', img('segno', ''), 'I marchi che trattiamo', f'{len(MARCHI)} produttori'), ('certificazioni.html', video('bosco', ''), 'Certificazioni', 'FSC®, dal 2021')])}</section>'''


def storia():
    A = [('1962', 'Si comincia', 'Silvano Strambi apre una ditta individuale: rappresenta cartoni e laminati plastici. Dopo una breve esperienza con le scatole da scarpe capisce che la sua strada sono i pannelli per l’arredamento. Parte dai laminati Decopon, poi passa a quelli della Formica.', 'atto-1962', 'Documento della Camera di Commercio di Siena, 1962'),
         ('1969', 'Il primo magazzino', 'Quasi 200 metri quadrati in affitto nel centro di Poggibonsi, perché gli artigiani hanno bisogno di pannelli subito, anche pochi. I camion li scarica a mano la carovana dei facchini.', None, ''),
         ('1972', 'Arriva il nobilitato', 'Nasce il truciolare rivestito con carte melaminiche. Silvano ottiene la rappresentanza della Fiberlegno per la Toscana. Negli anni seguenti la nostra regione assorbirà il 40% della sua produzione.', None, ''),
         ('1978', 'Arpa Industriale', 'Inizia la rappresentanza dei laminati ad alta pressione Arpa. Continua ancora oggi.', 'ventaglio', 'Campioni di laminato aperti a ventaglio'),
         ('1991', 'Quattromila metri quadrati', 'Compriamo un fabbricato di circa 4.000 m². C’è posto per tutta la gamma e arrivano i mezzi nostri, per consegnare in Toscana e in Umbria.', 'corsia-1991', 'Una corsia del magazzino con pile di pannelli'),
         ('2000', 'I pannelli già tagliati', 'Apriamo il centro di sezionatura. Da quel momento il cliente può ricevere i pezzi a misura.', 'sezionatrice-2000', 'La prima sezionatrice'),
         ('2007', 'Raddoppiamo', 'A 200 metri dalla sede costruiamo un secondo fabbricato di circa 3.500 m², con un nuovo impianto di taglio.', 'unita-due', 'La seconda unità, in via dei Gelsi'),
         ('2013', 'Entra FENIX', 'Arpa presenta FENIX NTM, una superficie opaca mai vista prima. Sono gli anni difficili della crisi: le scelte fatte in passato ci aiutano a guardare avanti.', 'fenix', 'Campioni FENIX nella sala campioni'),
         ('2021', 'La certificazione FSC®', 'Otteniamo la certificazione di catena di custodia del Forest Stewardship Council®.', None, '')]
    return capo('Tutto comincia con delle scatole da scarpe', 'La storia di Strambi, dal 1962 a oggi.', video('campioni', 'Mani che confrontano campioni di materiali su un tavolo', True), 'arancio') + f'''
<section class="sez"><ol class="anni">{"".join(f'<li><b class="gig">{a}</b><div><h3>{t}</h3><p class="grande">{d}</p></div>{img(f, alt) if f else ""}</li>' for a, t, d, f, alt in A)}</ol></section>
<section class="piena">{video('pannelli', 'Pannelli di legno in piedi, attraversati dalla luce')}</section>
<section class="sez due"><h2>Oggi</h2><div><p class="grande">Circa 8.000 m² coperti, due sezionatrici a controllo numerico, quattro camion. E gli artigiani che continuano a chiederci un pannello, anche uno solo.</p>{azioni(bt('azienda.html', 'Conosci l’azienda'), bt('contatti.html', 'Contattaci', True))}</div></section>'''


def prodotti():
    B = [('', 'Mostra tutto')] + BISOGNI
    fam = ''.join(f'<li><a class="foto" href="{s}.html" tabindex="-1" aria-hidden="true">{img(f, alt)}</a><div><h2><a href="{s}.html">{n}</a></h2><p class="grande">{d}</p><ul class="tipi" aria-label="Versioni">{"".join(f"""<li data-k="{k}">{t}</li>""" for t, k in tipi)}</ul></div></li>' for s, n, f, alt, _, d, tipi, _, _ in FAM)
    return capo('Che cosa deve fare il tuo pannello?', 'Parti dal bisogno e ti mostriamo le famiglie e le versioni adatte. Oppure scorrile tutte.', video('multistrato', 'Due pannelli di legno appoggiati sul banco', True), 'rovere') + f'''
<section class="sez aiuto"><h2 class="medio">Il pannello deve…</h2><div class="bisogni" id="bisogni">{"".join(f'<button type="button" data-k="{k}" aria-pressed="{"false" if k else "true"}">{t}</button>' for k, t in B)}</div><p class="conto" id="conto" aria-live="polite">Tutte le 8 famiglie.</p></section>
<ul class="fam">{fam}</ul>
<section class="sez due"><h2>Cerchi anche il laminato?</h2><div><p class="grande">I decorativi Arpa e le superfici FENIX hanno una pagina loro. Per i prodotti certificati chiedici l’elenco aggiornato.</p>{azioni(bt('laminati.html', 'Laminati Arpa e FENIX'), bt('certificazioni.html', 'Certificazioni', True))}</div></section>'''


def laminati():
    return capo('La superficie è la parte che si tocca', 'Laminati decorativi ad alta pressione e superfici opache, da vedere nella nostra sala campioni di Poggibonsi.', img('parete', 'La parete di campioni di laminato nella sede di Strambi', True), 'menta') + f'''
<section class="sez due"><h2>Arpa, con noi dal 1978</h2><div class="testo grande"><p>Arpa Industriale produce laminati decorativi ad alta pressione, chiamati anche HPL. Sono fogli sottili e resistenti che si incollano sul pannello.</p><p>Li rappresentiamo da quasi cinquant’anni. Tinte unite, legni, pietre: portaci un’idea di colore e cerchiamo il decoro più vicino.</p><div class="azioni">{bt('https://www.arpaindustriale.com', 'Sito di Arpa')}</div></div></section>
<section class="piena">{video('campioni2', 'Campioni di materiali su un tavolo di legno')}</section>
<section class="meta nero">{img('fenix', 'Campioni FENIX nella sala campioni di Strambi')}<div><h2>FENIX, opaco e morbido</h2><ul class="punti grande"><li>Molto opaco, riflette poca luce.</li><li>Morbido al tatto.</li><li>Non trattiene le impronte.</li><li>I micrograffi superficiali si riparano con il calore.</li></ul><p style="margin-top:18px">Adatto a cucine, tavoli, bagni, porte e arredi. Caratteristiche dichiarate dal produttore.</p>{azioni(bt('https://www.fenixforinteriors.com', 'Sito di FENIX'))}</div></section>
<section class="meta"><div><h2>La sala campioni</h2><p class="grande">Un tavolo grande, la luce giusta e i campioni a portata di mano. Vieni con il cliente, il progetto o soltanto con un dubbio.</p>{azioni(bt('tel:+390577979471', 'Chiama e passa a trovarci'))}</div>{img('sala-campioni', 'La sala campioni, con il tavolo e il pannello dei colori FENIX')}</section>
<section class="sez chiaro due"><h2>Dal foglio al piano finito</h2><div><p class="grande">Il laminato ha bisogno di un buon supporto e di un bordo coordinato. Possiamo fornirti tutti e tre.</p><ul class="righe" style="margin-top:22px"><li>Supporto<b><a href="truciolare.html">Truciolare</a> o <a href="mdf.html">MDF</a></b></li><li>Bordo<b><a href="bordi.html">Laminato, ABS, PVC, vero legno</a></b></li></ul></div></section>'''


def sezionatura():
    mat = ''.join(f'<optgroup label="{n}">' + ''.join(f'<option>{n}, {t.lower() if t not in ("PVC", "ABS", "Con MDF") else t}</option>' for t, _ in tipi) + '</optgroup>' for s, n, _, _, _, _, tipi, _, _ in FAM if s != 'bordi')
    return capo('Tu disegni, noi tagliamo', 'Ricevi i pannelli già squadrati, nelle misure del tuo progetto. Risparmi spazio, tempo e scarti in laboratorio.', video('lama', 'Una lama taglia un pannello nobilitato', True), 'arancio', azioni(bt('#lista', 'Prepara la lista di taglio')).replace('azioni"', 'azioni" style="margin-top:6px"')) + f'''
<section class="sez"><dl class="numeri"><div><dt>sezionatrici a controllo numerico</dt><dd>2</dd></div><div><dt>lunghezza massima di taglio</dt><dd>6 m</dd></div><div><dt>pannelli tagliati al giorno, circa</dt><dd>50 m³</dd></div><div><dt>il primo centro di taglio</dt><dd>2000</dd></div></dl></section>
<section class="meta nero">{img('prisma', 'La sezionatrice Prisma 6000 con un pannello sul piano')}<div><h2>Lame e incisori al diamante</h2><p class="grande">L’incisore segna la faccia inferiore, poi passa la lama. Così anche il bordo di un nobilitato esce pulito.</p></div></section>
<section class="piena">{video('disco', 'Una lama circolare gira sul banco')}</section>
<section class="meta"><div><h2>Un pezzo o cento</h2><p class="grande">La macchina a controllo numerico ripete la stessa misura quante volte serve. Per i tagli singoli c’è la sezionatrice verticale.</p></div>{img('verticale', 'Un operatore al lavoro sulla sezionatrice verticale')}</section>
<section class="sez chiaro" id="lista"><div class="intro"><h2>La tua lista di taglio</h2><p class="grande">Scrivi le misure in millimetri. Vedi subito come stanno nel pannello e quanti pannelli servono, circa.</p></div>
<form id="distinta" class="distinta"><div><div class="campi"><label class="tutta">Materiale<select name="materiale">{mat}</select></label><label>Spessore, mm<input name="spessore" inputmode="decimal" placeholder="18"></label><label>Decoro o finitura<input name="finitura" placeholder="Rovere, bianco, codice"></label><label>Pannello intero, lunghezza<input name="L" inputmode="numeric" value="2800"></label><label>Pannello intero, larghezza<input name="H" inputmode="numeric" value="2070"></label></div>
<table class="pezzi"><thead><tr><th scope="col">Lunghezza</th><th scope="col">Larghezza</th><th scope="col">Quantità</th><th><span style="position:absolute;left:-999px">Togli</span></th></tr></thead><tbody id="pezzi"></tbody></table>
<button type="button" class="bt v" id="aggiungi">Aggiungi un pezzo</button>
<label class="spunta"><input type="checkbox" name="vena" checked>Rispetta il verso della venatura, lungo la lunghezza</label>
<div class="campi" style="margin-top:22px"><label class="tutta">Note<textarea name="note" rows="3"></textarea></label><label class="tutta">Nome e telefono<input name="nome" autocomplete="name"></label></div>
<div class="azioni"><button class="bt">Invia la lista a Strambi</button><button type="button" class="bt v" id="copia">Copia la lista</button></div><p class="nota">Si apre il tuo programma di posta con la lista già scritta. Non salviamo nulla sul sito.</p></div>
<div class="schema"><p class="esito" id="esito" aria-live="polite">Lo schema compare qui.</p><div id="schema"></div><p class="nota">Schema indicativo, con 4 mm di lama. L’ottimizzazione vera, i formati disponibili e il prezzo li confermiamo noi.</p></div></form></section>
<section class="sez nero"><div class="intro"><h2>Guarda le macchine</h2><p class="grande">Filmati girati nei nostri reparti. Si aprono con YouTube.</p></div><div class="film">{FILM['giben']}{FILM['verticale']}{FILM['reggia']}</div></section>'''


def servizi():
    return capo('Dal nostro magazzino al tuo banco', 'Stoccaggio, taglio, imballaggio e consegna. Seguiamo il pannello finché non arriva da te.', img('piazzale', 'Un carrello elevatore sposta pannelli nel magazzino', True)) + salti([('logistica', 'Magazzino'), ('taglio', 'Sezionatura'), ('imballaggio', 'Imballaggio'), ('trasporto', 'Trasporto')]) + f'''
<section class="meta" id="logistica">{img('cataste', 'Pile di pannelli nel magazzino')}<div><h2>Magazzino</h2><p class="grande">Circa 8.000 m² coperti e 12.000 m² di piazzali. Il materiale è qui, quindi puoi ordinare anche quantità ridotte.</p><ul class="righe" style="margin-top:24px"><li>Carrelli elevatori<b>5</b></li><li>Persone<b>14</b></li></ul></div></section>
<section class="meta rovere" id="taglio"><div><h2>Sezionatura a misura</h2><p class="grande">Due sezionatrici a controllo numerico, fino a 6 metri di lunghezza e circa 50 metri cubi al giorno.</p>{azioni(bt('sezionatura.html', 'Come funziona'), bt('sezionatura.html#lista', 'Lista di taglio', True))}</div>{img('pinze', 'Le pinze di una sezionatrice viste da vicino')}</section>
<section class="meta" id="imballaggio">{img('reggiatura', 'Un operatore reggia un pallet di pannelli tagliati')}<div><h2>Imballaggio</h2><p class="grande">Un pezzo tagliato bene deve arrivare intero. Reggiamo e filmiamo i pallet con macchine automatiche, così i pannelli viaggiano fermi e protetti.</p></div></section>
<section class="nero sez"><h2 class="medio" style="margin-bottom:clamp(20px,2vw,32px)">Guarda come lo prepariamo</h2><div class="film">{FILM['reggia']}{FILM['filma']}{FILM['pallet']}</div></section>
<section class="meta" id="trasporto"><div><h2>Trasporto</h2><p class="grande">Quattro autocarri di proprietà, di varie portate, per la Toscana e l’Umbria. Le richieste arrivano spesso dalla sera alla mattina: facciamo il possibile per rispettare anche quei tempi.</p>{azioni(bt('tel:+390577979471', 'Chiedi una consegna'))}</div>{img('camion-carico', 'Un carrello carica pannelli su un camion Strambi')}</section>
<section class="piena">{video('strada', 'Una strada toscana tra gli ulivi, vista dall’alto')}</section>'''


def applicazioni():
    s = ''
    for i, (k, v, _, t, sub, alt, d, link) in enumerate(USI):
        b = f'<div><h2>{t}</h2><p class="grande">{d}</p><ul class="punti" style="margin-top:22px">{"".join(f"""<li><a href="{u}">{n}</a></li>""" for u, n in link)}</ul></div>'
        s += f'<section class="meta{["", " chiaro", "", " nero", ""][i]}" id="{k}">{video(v, alt) + b if i % 2 == 0 else b + video(v, alt)}</section>'
    return capo('Dove finiscono i nostri pannelli', 'Ogni stanza chiede un materiale diverso. Parti da dove andrà il mobile.', video('bimbi', 'Un padre e due bambini fanno colazione al tavolo', True), 'menta') + salti([(x[0], x[3]) for x in USI]) + s + f'''<section class="sez arancio due"><h2>Il tuo caso è diverso?</h2><div><p class="grande">Raccontaci dove andrà il mobile, che peso deve portare e chi lo userà. Ti diciamo che pannello useremmo.</p>{azioni(bt('tel:+390577979471', 'Chiama ' + TEL), bt('contatti.html', 'Scrivici', True))}</div></section>'''


def partner():
    return capo('I marchi che trattiamo', 'Produttori italiani ed europei di pannelli, compensati, laminati e placcati.', img('segno', 'Un marchio impresso su un pannello di legno', True), 'chiaro') + f'''
<section class="sez">{marchi()}</section>
<section class="sez nero due"><h2>Cerchi un articolo preciso?</h2><div><p class="grande">Mandaci il codice o una foto del campione. Controlliamo la disponibilità e ti rispondiamo.</p>{azioni(bt('mailto:' + MAIL + '?subject=Richiesta%20articolo', 'Scrivi a ' + MAIL))}</div></section>'''


def certificazioni():
    return capo('Da dove viene il legno', 'La catena di custodia segue il legno dal bosco al pannello, passaggio dopo passaggio.', video('bosco', 'Un bosco di conifere', True), 'nero') + f'''
<section class="sez due"><h2>FSC®, dal 2021</h2><div class="testo grande"><p>Nel novembre 2021 abbiamo ottenuto la certificazione di catena di custodia del Forest Stewardship Council®, per il commercio di legno e prodotti in legno.</p><p>La certificazione vale per i prodotti venduti come certificati, e la dicitura deve comparire nei documenti di vendita. Prima di un ordine chiedici l’elenco dei prodotti certificati disponibili e il certificato in corso di validità.</p>{azioni(bt('mailto:' + MAIL + '?subject=Prodotti%20certificati%20FSC', 'Chiedi l’elenco e il certificato'))}</div></section>
<section class="sez chiaro due"><h2>Altri documenti</h2><div class="elenco"><a href="documenti/GDPR-Strambi-Srl-Informativa-Privacy-Cookies.pdf">Informativa privacy e cookie<span>PDF</span></a><a href="documenti/strambi-srl-attestazione-accessibilita-digitale.pdf">Attestazione di accessibilità<span>PDF</span></a></div></section>'''


def contatti():
    return capo('Vieni a toccarli', 'Siamo a Poggibonsi, lungo la Cassia. Per vedere i campioni chiamaci e fissiamo un momento.', img('sala-campioni', 'La sala campioni di Strambi', True), 'arancio') + f'''
<section class="sez due"><div><h2>Parla con noi</h2><ul class="righe grande" style="margin-top:26px"><li>Telefono<b><a href="tel:+390577979471">{TEL}</a></b></li><li>Email<b><a href="mailto:{MAIL}">{MAIL}</a></b></li><li>Fax<b>0577 979317</b></li><li>Orari<b>8.30-12.30<br>14.00-18.00</b></li></ul>{azioni(bt('mailto:' + MAIL, 'Scrivi un’email'), bt('sezionatura.html#lista', 'Manda una lista di taglio', True))}</div>
<div><h2>Dove siamo</h2><ul class="righe" style="margin-top:26px"><li>Unità&nbsp;1<b>Loc. Pian dei Peschi, S.S. Cassia km 250<br>53036 Poggibonsi (Siena)</b></li><li>Unità&nbsp;2<b>Loc. Pian dei Peschi, via dei Gelsi<br>53036 Poggibonsi (Siena)</b></li></ul>{azioni(bt('https://www.google.com/maps/search/?api=1&amp;query=Strambi+Srl+Pian+dei+Peschi+Poggibonsi', 'Apri la mappa'))}</div></section>
<section class="meta nero">{img('unita-due', 'La seconda unità di Strambi, con un cipresso all’angolo')}<div><h2>Come arrivare</h2><ol class="punti grande"><li>Dalla Firenze-Siena esci a Colle di Val d’Elsa Nord, direzione Staggia Senese.</li><li>Gira a destra verso Poggibonsi e prosegui per circa 3 km.</li><li>Alla grande rotatoria gira a destra, direzione Siena.</li><li>Dopo circa 1,8 km gira a sinistra: sei allo stabilimento principale.</li></ol></div></section>'''


def main():
    from PIL import Image
    os.makedirs(OUT, exist_ok=True)
    shutil.copy(os.path.join(QUI, 'strambi.css'), os.path.join(OUT, 'stile.css'))
    shutil.copy(os.path.join(QUI, 'strambi.js'), os.path.join(OUT, 'sito.js'))
    logo = Image.open(os.path.join(OUT, 'foto', 'logo.webp')).convert('RGBA').crop((0, 0, 164, 213))
    ic = Image.new('RGBA', (213, 213)); ic.paste(logo, (24, 0)); ic.resize((96, 96), Image.LANCZOS).save(os.path.join(OUT, 'foto', 'icona.png'))
    P = [('index.html', 'Strambi, pannelli per l’industria del mobile a Poggibonsi', 'Pannelli in legno, nobilitati, MDF, multistrati e laminati. Taglio a misura e consegna in Toscana e Umbria, dal 1962.', home),
         ('azienda.html', 'Chi siamo | Strambi', 'Strambi Srl, Poggibonsi: magazzino, sala campioni e due unità per rifornire chi costruisce mobili.', azienda),
         ('storia.html', 'La storia dal 1962 | Strambi', 'Da Silvano Strambi, rappresentante di cartoni e laminati, al centro di taglio di oggi.', storia),
         ('prodotti.html', 'Pannelli | Strambi', 'Truciolare, MDF, compensati, listellare, lamellare, fibra di legno, alveolari e bordi. Scegli in base al bisogno.', prodotti),
         ('laminati.html', 'Laminati Arpa e FENIX | Strambi', 'Laminati decorativi ad alta pressione Arpa e superfici FENIX nella sala campioni di Poggibonsi.', laminati),
         ('sezionatura.html', 'Taglio a misura | Strambi', 'Sezionatura di pannelli a controllo numerico fino a 6 metri. Prepara online la tua lista di taglio.', sezionatura),
         ('servizi.html', 'Servizi | Strambi', 'Magazzino, sezionatura, imballaggio e trasporto di pannelli in Toscana e Umbria.', servizi),
         ('applicazioni.html', 'Dove si usano | Strambi', 'Pannelli per cucine, librerie, armadi, hotel, ristoranti e negozi.', applicazioni),
         ('partner.html', 'Marchi | Strambi', 'I produttori di pannelli e laminati trattati da Strambi.', partner),
         ('certificazioni.html', 'Certificazioni | Strambi', 'Certificazione FSC di catena di custodia dal 2021.', certificazioni),
         ('contatti.html', 'Contatti | Strambi', 'Strambi Srl, Pian dei Peschi, Poggibonsi. Telefono 0577 979471.', contatti)]
    for n, t, d, f in P: pagina(n, t, d, f())
    for i, x in enumerate(FAM): pagina(x[0] + '.html', x[1] + ' | Strambi', x[5], scheda(i))
    print(len(P) + len(FAM), 'pagine')


if __name__ == '__main__': main()
