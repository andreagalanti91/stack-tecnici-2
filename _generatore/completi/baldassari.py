"""Sito completo di Baldassari Cavi. Uso: python3 _generatore/completi/baldassari.py (dalla radice del repository).
Nessuna animazione: solo foto e filmati. Fonti e dati da confermare: baldassari-cavi.md. Schede: baldassari_cavi.json."""
import json, os, re, html, shutil

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'baldassari-cavi')
CAVI = json.load(open(os.path.join(QUI, 'baldassari_cavi.json'), encoding='utf-8'))
# Refuso del catalogo 09/2025, pagina 39 (foglio 41 del PDF): FG16OR16 2x50 riporta 175 ohm/km. Tutte le altre formazioni da 50 mm² riportano 0,386.
for _t in next(c for c in CAVI if c['s'] == 'fg16or16-40')['tab']:
    for _r in _t['r']:
        if _r[0].replace(' ', '') == '2x50': _r[:] = ['0,386' if v == '175' else v for v in _r]
PER_S = {c['s']: c for c in CAVI}
SITO = 'https://www.baldassaricavi.it/'
UP = SITO + 'wp-content/uploads/'
CATALOGO = SITO + 'wp-content/themes/baldassaricavi/images/catalog_it.pdf'
e = html.escape

MENU = [
    ('Azienda', [('azienda.html', 'Chi siamo'), ('produzione.html', 'Come nasce un cavo'), ('sedi.html', 'Sedi'), ('lavora-con-noi.html', 'Lavora con noi'), ('news.html', 'News')]),
    ('Cavi', [('cavi.html', 'Catalogo dei cavi'), ('cavi.html?gamma=Nazionali', 'Cavi nazionali'), ('cavi.html?gamma=Armonizzati', 'Cavi armonizzati'), ('cavi.html?gamma=Estero', 'Cavi per l’estero'), ('applicazioni.html', 'Applicazioni'), ('documenti-tecnici.html', 'Documenti tecnici')]),
    ('Garanzie', [('cpr.html', 'Regolamento CPR e Repero®'), ('certificazioni.html#qualita', 'Qualità'), ('certificazioni.html#ambiente', 'Ambiente'), ('certificazioni.html#sicurezza', 'Sicurezza sul lavoro'), ('certificazioni.html#marchi', 'Marchi'), ('certificazioni.html#dichiarazioni', 'Dichiarazioni RoHS e REACH'), ('sostenibilita.html', 'Sostenibilità')]),
    ('Servizio', [('contatti.html', 'Contatti'), ('contatti.html#assistenza', 'Assistenza tecnica'), ('quotazione-rame.html', 'Quotazione del rame'), ('documenti-societari.html', 'Documenti societari')]),
]
DIRETTI = [('azienda.html', 'Azienda'), ('cavi.html', 'Cavi'), ('applicazioni.html', 'Applicazioni'), ('cpr.html', 'Sicurezza'), ('sostenibilita.html', 'Sostenibilità'), ('contatti.html', 'Contatti')]


def testata(r, qui):
    link = ''.join(f'<a href="{r}{u}"{" aria-current=page" if u == qui else ""}>{t}</a>' for u, t in DIRETTI)
    tutto = ''.join(f'<div><h2>{t}</h2>' + ''.join(f'<a href="{r}{u}">{n}</a>' for u, n in v) + '</div>' for t, v in MENU)
    return (f'<div class="testa"><a href="{r}index.html"><img src="{r}media/logo.webp" width="760" height="263" alt="Baldassari Cavi, pagina iniziale"></a>'
            f'<nav class="diretti" aria-label="Principale">{link}</nav><button class="apri" aria-expanded="false" aria-controls="tutto">Menu</button></div>',
            f'<nav class="tutto" id="tutto" aria-label="Tutte le pagine" hidden><div class="g">{tutto}</div><div class="lingue"><a href="#" aria-current="true">IT</a><a href="{SITO}en/">EN</a><a href="{SITO}fr/">FR</a></div></nav>')


def piede(r):
    return f'''<footer class="piede"><p>Un dubbio su un cavo? Rispondono i nostri tecnici.</p><a class="gigante" href="tel:+3905834352440">0583 4352440</a>
<div class="g"><div><img src="{r}media/logo.webp" width="760" height="263" alt="Baldassari Cavi">Bruno Baldassari &amp; F.lli S.p.A.<br>Viale Europa 118/120, 55013 Lammari<br>Capannori (Lucca)</div>
<div><a href="tel:+39058343521">0583 43521</a><a href="mailto:venditeit@baldassari.it">venditeit@baldassari.it</a><a href="mailto:export@baldassari.it">export@baldassari.it</a><a href="mailto:tecnilab@baldassari.it">tecnilab@baldassari.it</a></div>
<div><a href="{r}cavi.html">Catalogo dei cavi</a><a href="{r}documenti-tecnici.html">Documenti tecnici</a><a href="{r}quotazione-rame.html">Quotazione del rame</a><a href="{r}lavora-con-noi.html">Lavora con noi</a></div>
<div><a href="{r}documenti-societari.html#etico">Codice etico</a><a href="{r}documenti-societari.html#whistleblowing">Whistleblowing</a><a href="{r}documenti-societari.html#vendita">Condizioni di vendita</a><a href="{r}documenti-societari.html#privacy">Privacy e cookie</a></div></div>
<small>Società sottoposta ad attività di direzione e coordinamento del socio unico Baldassari Holding S.r.l.</small></footer>'''


def video(r, nome, etichetta, auto=True, poster=None, cartella='media'):
    return f'<video src="{r}{cartella}/{nome}.mp4" poster="{r}{poster or cartella + "/" + nome + ".webp"}" muted loop playsinline preload="none"{" data-auto" if auto else ""} aria-label="{etichetta}"></video>'


def img(r, nome, alt, pigra=True, cartella='foto'):
    return f'<img src="{r}{cartella}/{nome}.webp" alt="{alt}"{" loading=lazy" if pigra else ""}>'


def apertura(r, qui, sfondo, h1, testo, piena=False, extra=''):
    t, m = testata(r, qui)
    return f'<header class="foto{" piena" if piena else ""}">{sfondo}{t}<div class="sopra"><h1>{h1}</h1><div><p>{testo}</p>{extra}</div></div></header>{m}'


def pagina(nome, titolo, descr, corpo, script=''):
    r = '../' * nome.count('/')
    doc = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descr)}">
<link rel="preload" href="{r}font/sofiaxv.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}stile.css">
<script src="{r}../shared/js/moto.js"></script>
</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
{corpo(r).replace('<main', '<main id="contenuto"', 1)}
{piede(r)}
<script src="{r}sito.js"></script>{script.replace('RAD', r)}
</body>
</html>
'''
    p = os.path.join(OUT, nome)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(doc)


def cavo_url(r, s): return f'{r}cavi/{s}.html'
def nome_cavo(c): return e(c['n'])
LINEA = {'Repero': 'Repero®', 'Plus': 'Repero® Plus', 'Ultra': 'Repero® Ultra', '': ''}


def formazioni(c):
    f = [x[t['c'].index(next(k for k in t['c'] if k.startswith(('Formazione', 'Sezione'))))] for t in c['tab'] for x in t['r']]
    p = lambda s: re.sub(r'\s*x\s*', '×', s).rstrip('*').strip()
    return f'{p(f[0])} … {p(f[-1])}', len(f)


# ---------------------------------------------------------------- notizie
NEWS = [
    ('conai-2025', '27 novembre 2025', 'Metà plastica vergine nel film delle matasse, premiati da CONAI', 'f-matassa', 'Matassa di cavo confezionata sulla linea',
     ['Bruno Baldassari & Fratelli S.p.A. è tra le aziende premiate nel 2025 dal Bando CONAI per l’ecodesign degli imballaggi.', 'Il riconoscimento riguarda il film termoretraibile che avvolge le matasse di cavo. Abbiamo ridotto del 50% la materia prima vergine e aumentato la quota di materiale riciclato, così l’imballo consuma meno risorse e si ricicla meglio.', 'Il bando distribuisce 550.000 euro tra i casi premiati. La nostra quota andrà tutta in ricerca, per imballaggi ancora più leggeri.'], 'bruno-baldassari-fratelli-s-p-a-premiata-al-bando-conai-2025-ecodesign-degli-imballaggi/'),
    ('cam-dnsh', '10 marzo 2026', 'Cavi elettrici: conformità CAM e DNSH', 'quadro', 'Un tecnico regola un quadro elettrico',
     ['I nostri cavi per l’edilizia rientrano nel Regolamento Prodotti da Costruzione e sono accompagnati dai documenti che servono per le gare pubbliche e per gli interventi con requisiti ambientali.', 'I CAM, Criteri Ambientali Minimi, sono requisiti definiti dal Ministero dell’Ambiente e della Sicurezza Energetica. Riguardano tutto il ciclo di vita di un’opera, dalla progettazione al fine vita, e nei bandi diventano requisiti obbligatori o criteri premianti.', 'Il decreto CAM Edilizia del 23 giugno 2022, n. 256, non prevede per i cavi elettrici un contenuto minimo di materiale riciclato né altre prestazioni ambientali dedicate, salvo richieste aggiuntive del singolo capitolato.', 'Per la documentazione di una gara scrivi a <a href="mailto:qhse@baldassari.it">qhse@baldassari.it</a>.'], 'cavi-elettrici-conformita-cam-dnsh-e-linee-guida-anie/'),
    ('nuovo-cpr', '8 gennaio 2026', 'Il nuovo CPR 2024/3110 e il passaporto digitale del prodotto', 'f-anime', 'Anime colorate avvolte su una bobina',
     ['Il Regolamento (UE) 2024/3110 sui prodotti da costruzione è in vigore dal 7 gennaio 2025 e si applica dall’8 gennaio 2026. Sostituisce il precedente CPR (UE) 305/2011 ed è valido in tutti gli Stati membri senza recepimento nazionale.', 'Le novità principali sono i dati di prodotto in formato digitale, requisiti ambientali più forti e il passaporto digitale del prodotto, che raccoglie conformità, sicurezza, prestazioni ambientali e informazioni utili al riciclo.', 'L’attuazione sarà graduale: seguirà gli atti delegati e l’aggiornamento delle norme armonizzate di prodotto.'], 'nuova-cpr-2024-3110-gestione-dei-dati-ambientali-dei-cavi-bt/'),
    ('ponte-serchio', '26 febbraio 2025', 'I nostri cavi nel nuovo ponte sul fiume Serchio', 'citta', 'Luci di una città di notte',
     ['I cavi elettrici del nuovo ponte sul fiume Serchio li abbiamo forniti noi.', 'Il ponte migliora i collegamenti della nostra zona e accorcia gli spostamenti di chi ci vive e ci lavora. Per un’opera così i cavi devono durare a lungo, resistere all’ambiente esterno e chiedere poca manutenzione.', 'È un’infrastruttura che i nostri colleghi vedono ogni giorno andando al lavoro.'], 'i-cavi-elettrici-per-il-nuovo-ponte-sul-fiume-serchio/'),
    ('allegra-brigata', '17 febbraio 2026', 'Con L’Allegra Brigata ai Giochi Europei in Estonia', 'toscana', 'Colline toscane viste dall’alto',
     ['Quattro atleti lucchesi rappresentano l’Italia ai Giochi Europei di sci di fondo Special Olympics, a Otepää, in Estonia. Baldassari Cavi sostiene L’Allegra Brigata in questa trasferta.', 'Accompagniamo la squadra da anni, perché crediamo nello sport come strumento di crescita e autonomia. Un nostro collega e amico ne fa parte: forza Giovanni!'], 'baldassari-cavi-al-fianco-de-lallegra-brigata-ai-giochi-europei-in-estonia/'),
    ('boldini', '11 dicembre 2025', 'Sosteniamo la mostra di Giovanni Boldini a Lucca', 'toscana', 'Colline toscane viste dall’alto',
     ['Baldassari Cavi sostiene la grande mostra dedicata a Giovanni Boldini, in programma a Lucca nel 2026.', '«Sostenere la mostra di Boldini significa contribuire a un progetto che unisce arte, storia e bellezza. È un impegno che rispecchia i nostri valori e il nostro modo di essere parte attiva della comunità.»', 'La mostra propone ritratti e opere del pittore ferrarese, tra i maestri del ritratto tra Ottocento e Novecento.'], 'baldassari-cavi-e-giovanni-boldini/'),
    ('logistico', '5 agosto 2021', 'A Salanetti il 60% dei bancali si muove con i robot', 'magazzino', 'Carrelli a guida laser nel centro logistico',
     ['Nel centro logistico di Salanetti i robot a controllo laser assicurano il 60% della movimentazione di bancali e bobine. Stoccano la merce e preparano le spedizioni in sicurezza, con meno spazi vuoti e meno attese.', 'La trasformazione è iniziata nel 2015 e unisce macchinari nuovi e formazione delle persone. Ci permette di seguire ordini sempre più piccoli, urgenti e personalizzati.', 'Anche il trasporto pesa meno: riempiamo meglio i camion e scegliamo soluzioni di viaggio più pulite.'], 'il-logistico-di-baldassari-cavi-sempre-piu-4-0-nel-rispetto-dellambiente/'),
    ('carrelli-elettrici', '30 settembre 2021', 'Via i motori termici dalla movimentazione interna', 'carrello', 'Carrello elettrico accanto alle bobine',
     ['Abbiamo eliminato tutti i mezzi di movimentazione interna con motore termico.', 'Nei nostri reparti e nei magazzini si lavora con meno fumi e meno rumore.'], 'continua-il-processo-di-rinnovamento/'),
]
MESI = 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre'.split()
def quando(d): g, m, a = d.split(); return int(a), MESI.index(m), int(g)
NEWS.sort(key=lambda n: quando(n[1]), reverse=True)
ALTRE = [
    ('9 giugno 2026', 'Il futuro degli impianti elettrici: continua il tour di convegni', 'il-futuro-degli-impianti-elettrici-2/'),
    ('20 aprile 2026', 'Il futuro degli impianti elettrici: norme tecniche e intelligenza artificiale', 'il-futuro-degli-impianti-elettrici/'),
    ('23 gennaio 2026', 'Bando CONAI per l’ecodesign 2025', 'baldassari-cavi-al-bando-conai-per-lecodesign-2025/'),
    ('19 gennaio 2026', 'Convegno istituzionale CEI a Milano', 'convegno-istituzionale-cei/'),
    ('9 settembre 2025', 'Bando della Regione Toscana per il picking robotizzato', 'bando-regione-toscana-finaziato-dallue/'),
    ('10 aprile 2025', 'Il Parlamento Europeo Giovani a Lucca', '56esima-sessione-nazionale-del-parlamento-europeo-giovani/'),
    ('28 marzo 2025', 'La nuova edizione della norma CEI 64-8, convegno a Napoli', 'la-nuova-edizione-della-norma-cei-64-8/'),
    ('1 marzo 2024', 'Materiale riciclato: ammessi al credito d’imposta del MASE', 'baldassari-cavi-premiata-per-materiale-riciclato-dal-mase-il-nostro-impegno-per-lambiente/'),
    ('4 agosto 2023', 'Il cavo H1Z2Z2-K ottiene il marchio TÜV SÜD', 'h1z2z2-k-tuv-sud/'),
    ('11 aprile 2023', 'Guida AICE per il corretto uso dei cavi', 'guida-per-il-corretto-uso-dei-cavi/'),
    ('19 gennaio 2022', 'Fusti in cartone riciclato, senza plastica', 'i-fusti-di-baldassari-cavi-sempre-piu-ecosostenibili-grazie-al-cartone-riciclato/'),
    ('17 dicembre 2021', 'Certificato PRS Green Label 2021', 'certificato-prs-green-label-2021/'),
]
RAME = [('Agosto 2025', 8493), ('Settembre 2025', 8679), ('Ottobre 2025', 9395), ('Novembre 2025', 9542), ('Dicembre 2025', 10277), ('Gennaio 2026', 11425), ('Febbraio 2026', 11240), ('Marzo 2026', 11092), ('Aprile 2026', 11286), ('Maggio 2026', 11876), ('Giugno 2026', 12064), ('Luglio 2026', 12128), ('Agosto 2026', 12659), ('Settembre 2026', 12861), ('Ottobre 2026', 13261), ('Novembre 2026', 12185)]
mila = lambda n: f'{n:,}'.replace(',', '.')


def grafico():
    top = max(v for _, v in RAME)
    return (f'<div class="grafico" role="img" aria-label="Da {mila(RAME[0][1])} euro per tonnellata di {RAME[0][0].lower()} a {mila(RAME[-1][1])} di {RAME[-1][0].lower()}">'
            + ''.join(f'<i style="--h:{v / top * 100:.1f}%"></i>' for _, v in RAME)
            + f'</div><div class="assi"><span>{RAME[0][0]}, {mila(RAME[0][1])} €</span><span>{RAME[-1][0]}, {mila(RAME[-1][1])} €</span></div>')


def scheda_news(r, n):
    return f'<a href="{r}news/{n[0]}.html">{img(r, n[3], n[4])}<small>{n[1]}</small><h3>{n[2]}</h3></a>'


CERCA = '<form class="cerca" action="{r}cavi.html"><input type="search" name="q" aria-label="Sigla del cavo" placeholder="Scrivi una sigla, per esempio FG16OR16" autocomplete="off"><button class="bt">Cerca</button></form>'
ultra, plus, base = PER_S['fg18om16'], PER_S['fg16om16-58'], PER_S['fg16or16-40']


def tre_linee(r):
    v = [(base, 'Repero®', 'Guaina grigia', 'Per alimentare case, uffici, industrie e opere civili limitando la diffusione di fuoco e fumo.'),
         (plus, 'Repero® Plus', 'Guaina verde', 'Senza alogeni e con pochi fumi. Per uffici, scuole, cinema e luoghi con molte persone.'),
         (ultra, 'Repero® Ultra', 'Guaina nera', 'La classe più alta della nostra gamma, per i luoghi in cui il rischio in caso d’incendio è maggiore.')]
    return '<ul class="cavi3">' + ''.join(f'<li><div class="testo"><h3 class="gigante">{t}</h3><p class="classe">{g}, classe {c["c"]}</p><p>{d}</p><p><a class="link" href="{cavo_url(r, c["s"])}">Scheda del cavo {c["n"]}</a></p></div>{img(r, c["p"], "Cavo " + c["n"] + ", " + g.lower(), cartella="disegni")}</li>' for c, t, g, d in v) + '</ul>'


# ---------------------------------------------------------------- pagine
def home(r):
    dove = [('casa', 'cena', 'Case', 'Dalla presa della cucina alla lampada sul comodino'), ('pubblici', 'scuola', 'Scuole', 'E ospedali, teatri, uffici: dove le persone sono tante'),
            ('sole', 'pannelli', 'Sole', 'Impianti fotovoltaici e ricarica dei veicoli'), ('industria', 'sala', 'Industria', 'Energia, segnalamento e comando'), ('reti', 'rete', 'Reti', 'Cavi per le aziende elettriche')]
    fab = [('f-rame', 'Il rame, a Marlia', 'Nella nostra trafileria diventa filo sottile.'), ('silos', 'Le mescole, a Lammari', 'Isolanti e guaine partono da ricette nostre.'),
           ('f-anime', 'Le anime', 'Ogni colore ha un compito, uguale in tutta Europa.'), ('f-operatore', 'Il controllo', 'Ogni cavo si misura prima di partire.')]
    return apertura(r, 'index.html', f'<video src="{r}media/hero.mp4" poster="{r}media/hero.webp" muted loop playsinline preload="auto" data-auto aria-label="Rame, anime e guaina negli stabilimenti Baldassari"></video>',
        'Entra rame.<br>Esce cavo.', 'Dal 1963 trafiliamo il rame e produciamo cavi elettrici di bassa tensione a Capannori, alle porte di Lucca.', True,
        f'<div class="azioni"><a class="bt" href="{r}cavi.html">Trova il cavo</a><a class="bt v" href="{r}azienda.html">Conosci l’azienda</a></div>') + f'''
<main>
<section class="foto piena">{video(r, 'luce', 'Una mamma dà il bacio della buonanotte alla figlia, accanto a una lampada accesa', poster='foto/luce.webp', cartella='video')}
<div class="sopra"><h2 class="gigante" style="font-size:clamp(64px,11vw,190px);line-height:.82">E una luce resta accesa.</h2><p>Il cavo è dentro il muro e nessuno lo guarda. Per questo deve essere fatto bene: ci dormiamo accanto tutti.</p></div></section>
<section class="sez"><div class="testata"><h2>Tutto il cavo, dal filo alla spedizione</h2><p class="grande">Trafiliamo il rame, prepariamo le mescole, produciamo il cavo e lo spediamo. Lo facciamo in tre sedi, tutte nel comune di Capannori.</p></div>
<div class="fabbrica">{''.join(f"<figure>{img(r, f, t)}<figcaption><b>{t}</b>{d}</figcaption></figure>" for f, t, d in fab)}</div>
<div class="azioni" style="margin-top:40px"><a class="bt" href="{r}produzione.html">Guarda come nasce un cavo</a></div></section>
<section aria-label="Dove arrivano i nostri cavi"><div class="sez" style="padding-top:0;padding-bottom:clamp(34px,4vw,60px)"><h2>Dove arriva la corrente, ci siamo già</h2></div>
<div class="dove">{''.join(f'<a href="{r}applicazioni.html#{i}">{img(r, f, "")}<span><b class="gigante">{t}</b><small>{d}</small></span></a>' for i, f, t, d in dove)}</div></section>
<section class="sez nebbia"><h2>Cerca il tuo cavo</h2>{CERCA.format(r=r)}
<div class="famiglie"><a href="{r}cavi.html?gamma=Nazionali"><span class="gigante">Nazionali</span>Energia, segnalamento e comando a norma CEI, con la linea Repero® e i cavi per le aziende elettriche.<b>{sum(c['g'] == 'Nazionali' for c in CAVI)} cavi</b></a>
<a href="{r}cavi.html?gamma=Armonizzati"><span class="gigante">Armonizzati</span>Dal cordone per la lampada al cavo fotovoltaico, validi in tutta Europa.<b>{sum(c['g'] == 'Armonizzati' for c in CAVI)} cavi</b></a>
<a href="{r}cavi.html?gamma=Estero"><span class="gigante">Estero</span>Costruiti sulle norme di Austria, Belgio, Francia, Germania e Spagna.<b>{sum(c['g'] == 'Estero' for c in CAVI)} cavi</b></a></div></section>
<section class="sez sfila"><div class="testata" style="padding:0 var(--m)"><h2>Se scoppia un incendio, il cavo conta</h2><p class="grande">Non deve portare le fiamme da una stanza all’altra. Repero® è la nostra linea per il regolamento europeo CPR, con tre livelli di sicurezza riconoscibili dal colore.</p></div>{tre_linee(r)}
<div class="azioni" style="padding:20px var(--m) 0"><a class="bt" href="{r}cpr.html">Come si legge la classe di un cavo</a></div></section>
<section class="scuro larga">{video(r, 'aerea', 'Gli stabilimenti di Capannori visti dall’alto')}<div class="sez"><div class="testata" style="margin:0"><h2>Nati qui nel 1963, cresciuti qui</h2><p class="grande">Siamo un’azienda di Capannori e ci siamo rimasti, mentre i nostri cavi arrivavano in Austria, Belgio, Francia, Germania e Spagna.</p></div>
<dl class="numeri"><div><dt>anno di fondazione</dt><dd>1963</dd></div><div><dt>metri quadrati, in tre sedi</dt><dd>111.500</dd></div><div><dt>cavi a catalogo</dt><dd>{len(CAVI)}</dd></div><div><dt>marchi di qualità, dall’IMQ al VDE</dt><dd>12</dd></div></dl>
<div class="azioni" style="margin-top:44px"><a class="bt" href="{r}sedi.html">Le nostre sedi</a><a class="bt v" href="{r}certificazioni.html">Certificazioni e marchi</a></div></div></section>
<section class="meta nebbia">{img(r, 'toscana', 'Colline toscane viste dall’alto')}<div><h2>Fatto pensando a chi viene dopo</h2><ul class="punti"><li>Fusti in cartone riciclato per il 70%, senza plastica.</li><li>Nessun motore termico nella movimentazione interna.</li><li>Metà materia prima vergine nel film delle matasse, premiato da CONAI nel 2025.</li></ul><div class="azioni"><a class="bt" href="{r}sostenibilita.html">I nostri impegni</a></div></div></section>
<section class="meta"><div><h2>Un lavoro che si vede ogni sera</h2><p class="grande">Cerchiamo un manutentore meccanico e un manutentore elettrico per lo stabilimento di Lammari.</p><div class="azioni"><a class="bt" href="{r}lavora-con-noi.html">Lavora con noi</a></div></div>{img(r, 'f-ufficio', 'Colleghi al lavoro negli uffici di Lammari')}</section>
<section class="sez"><div class="testata"><h2>Notizie</h2><p><a class="link" href="{r}news.html">Tutte le notizie</a></p></div><div class="notizie">{''.join(scheda_news(r, n) for n in NEWS if n[0] in ('cam-dnsh', 'conai-2025', 'ponte-serchio'))}</div></section>
<section class="sez quota"><div class="testata"><output class="gigante">{mila(RAME[-1][1])}</output><p class="grande"><b>Euro per tonnellata.</b> È la quotazione media del rame di {RAME[-1][0].lower()}. La pubblichiamo ogni mese. <a href="{r}quotazione-rame.html">Tutti i mesi</a></p></div>{grafico()}</section>
</main>'''


def azienda(r):
    return apertura(r, 'azienda.html', img(r, 'f-aerea2', 'Lo stabilimento Baldassari visto dall’alto', False), 'Una sola cosa, dal 1963', 'Produciamo cavi elettrici di bassa tensione. Non facciamo altro, e oggi siamo tra le principali aziende italiane del settore.') + f'''
<main><section class="sez due"><h2>Il cavo non si vede. Il lavoro sì.</h2><div class="testo grande"><p>Baldassari Cavi nasce a Capannori nel 1963. Da allora sono cresciuti gli stabilimenti e la gamma, e siamo ancora qui.</p><p>Selezioniamo le materie prime, le trasformiamo nei nostri stabilimenti e produciamo cavi che superano i requisiti delle norme. Lo confermano le omologazioni ottenute negli anni, in Italia e all’estero.</p><p>Lavoriamo con una produzione snella e puntuale, per seguire il mercato senza farlo aspettare.</p></div></section>
<section class="scuro sez"><div class="testata"><h2>Il film dei nostri sessant’anni</h2><p class="grande">Due minuti dentro la fabbrica: il rame, le macchine, le persone, il magazzino.</p></div><video src="{r}video/film.mp4" poster="{r}foto/f-bobine-rame.webp" controls playsinline preload="none" style="width:100%;height:auto;aspect-ratio:1280/570;object-fit:cover;background:#000" aria-label="Film aziendale dei sessant’anni"></video></section>
<section class="sez"><div class="testata"><h2>Che cosa produciamo</h2><p><a class="link" href="{r}cavi.html">Apri il catalogo</a></p></div><div class="due"><ul class="punti testo"><li>Cavi nazionali ed europei per trasporto di energia, segnalamento e comando, per uso civile e industriale.</li><li>Cavi armonizzati per installazioni interne ed esterne, cablaggi e applicazioni speciali.</li><li>Cavi per impianti fotovoltaici.</li></ul><ul class="punti testo"><li>Cavi senza alogeni, a ridotta tossicità e basso sviluppo di fumi (LS0H).</li><li>Cavi speciali resistenti a oli e idrocarburi, per basse e alte temperature.</li></ul></div></section>
<section class="meta nebbia">{img(r, 'f-ufficio', 'Colleghi al lavoro negli uffici di Lammari')}<div><h2>Regole chiare, per tutti</h2><p>Il codice etico e il modello organizzativo previsto dal decreto 231/2001 guidano il nostro modo di lavorare con colleghi, clienti e fornitori.</p><div class="azioni"><a class="bt" href="{r}documenti-societari.html">Codice etico e documenti</a></div></div></section>
<section class="meta"><div><h2>Con chi ci sta intorno</h2><p>Sosteniamo gli atleti Special Olympics de L’Allegra Brigata, la mostra di Boldini a Lucca e i convegni di formazione del CEI per chi progetta e installa impianti.</p><div class="azioni"><a class="bt" href="{r}news.html">Leggi le notizie</a></div></div>{img(r, 'toscana', 'Colline toscane viste dall’alto')}</section></main>'''


def produzione(r):
    F = [('#e9b795', 'Rame', 1, 'rame', 'Il rame arriva in rotoli. A Marlia lo trafiliamo in fili sottili, che poi si cordano insieme: così il conduttore resta flessibile.'), ('#9ccbea', 'Isolante', 2, 'isola', 'Le mescole le produciamo noi. Per questo cavo serve gomma HEPR, che lavora fino a 90 °C.'),
         ('#f3d64b', 'Anime', 3, 'corda', 'Sono cinque: blu, marrone, nero, grigio e giallo/verde. I colori sono quelli della norma, così in cantiere nessuno si sbaglia.'), ('#8fc9a4', 'Riempitivo', 4, 'guaina', 'Chiude gli spazi tra le anime e rende il cavo tondo, pronto per l’ultimo passaggio.'),
         ('#c9d1d4', 'Guaina', 5, 'controllo', 'Grigia, con nome, sezione, classe di reazione al fuoco e tracciabilità stampati lungo il cavo. Ora si chiama FG16OR16.')]
    alt = ['Corda di rame rosso', 'Conduttore rivestito di isolante marrone', 'Cinque anime colorate unite a elica', 'Cavo con il riempitivo bianco', 'Cavo FG16OR16 finito, con guaina grigia']
    return apertura(r, 'produzione.html', img(r, 'f-rame', 'Filo di rame avvolto nei cesti', False), 'Come nasce un cavo', 'Cinque passaggi, dal rame alla guaina. Il cavo di esempio è l’FG16OR16, uno dei più usati negli impianti italiani.') + '<main>' + ''.join(
        f'<section class="fase" style="--f:{c}"><h2>{t}</h2><img src="{r}media/B-{i}.webp" width="1700" height="940" alt="{alt[i - 1]}" loading="lazy"><div><p>{d}</p>{video(r, v, t + " in reparto")}</div></section>' for c, t, i, v, d in F) + f'''
<section class="meta scuro">{img(r, 'silos', 'I silos delle materie prime a Lammari')}<div><h2>Le mescole sono nostre</h2><p class="grande">Isolanti e guaine decidono quanto un cavo resiste al calore, all’olio e al fuoco. Per questo le produciamo in casa, partendo da materie prime selezionate.</p></div></section>
<section class="meta"><div><h2>Prima di partire si misura</h2><p class="grande">Diametro, spessori, resistenza elettrica: i controlli accompagnano tutta la produzione. Il sistema qualità è certificato dal 1996.</p><div class="azioni"><a class="bt" href="{r}certificazioni.html">Certificazioni</a></div></div>{img(r, 'f-operatore', 'Un operatore controlla un campione di cavo')}</section>
<section class="meta nebbia">{img(r, 'magazzino', 'Carrelli a guida laser nel centro logistico di Salanetti')}<div><h2>E poi si spedisce</h2><p class="grande">A Salanetti i robot a guida laser muovono il 60% di bancali e bobine. Gli ordini piccoli e urgenti partono insieme a quelli grandi.</p><div class="azioni"><a class="bt" href="{r}sedi.html">Le tre sedi</a></div></div></section></main>'''


def sedi(r):
    S = [('Lammari', 'Sede centrale e produzione', 'Viale Europa 118/120, 55013 Lammari, Capannori (Lucca)', '65.500', '25.000', 'f-lammari', 'Direzione, uffici, mescole e fabbricazione dei cavi.'),
         ('Marlia', 'Trafileria', 'Viale San Martino 79, 55014 Marlia, Capannori (Lucca)', '21.000', '9.700', 'f-trafileria-a', 'Qui il rame diventa filo.'),
         ('Salanetti', 'Centro logistico', 'Località Salanetti, 55012 Capannori (Lucca)'.replace('55012', '55010'), '25.000', '10.000', 'f-logistico', 'Stoccaggio e spedizioni, con un software che segue ogni bobina.')]
    return apertura(r, 'sedi.html', video(r, 'aerea', 'Gli stabilimenti di Capannori visti dall’alto'), 'Tre sedi, un solo comune', 'Trafileria, produzione e logistica sono tutte a Capannori, a pochi minuti l’una dall’altra.') + '<main>' + ''.join(
        f'<section class="meta{" nebbia" if i % 2 else ""}">' + (lambda a, b: a + b if i % 2 == 0 else b + a)(img(r, f, f'La sede di {n}'), f'<div><h2>{n}</h2><p class="grande"><b>{t}.</b> {d}</p><ul class="righe" style="margin-top:26px"><li>Superficie totale<b>{a} m²</b></li><li>Superficie coperta<b>{c} m²</b></li></ul><p style="margin-top:20px">{ind}<br><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query={ind.replace(" ", "+").replace("(", "").replace(")", "")}">Apri la mappa</a></p></div>') + '</section>' for i, (n, t, ind, a, c, f, d) in enumerate(S)) + f'<section class="larga">{img(r, "corsia-alta", "Una corsia del magazzino")}</section></main>'


def catalogo(r):
    righe = []
    for c in CAVI:
        f, n = formazioni(c)
        chiave = ' '.join([c['n'], c['g'], c['u'], c['e'], LINEA[c['l']], c['c'], c['v'], c['d'], c['i']]).lower()
        linea = LINEA[c['l']]
        det = ', '.join(x for x in [linea, c['u'], c['e']] if x)
        righe.append(f'<li data-k="{e(chiave)}" data-g="{c["g"]}" data-u="{c["u"]}" data-v="{e(c["v"])}" data-l="{c["l"]}"><a href="{cavo_url(r, c["s"])}"><b>{nome_cavo(c)}</b><small>{e(det)}<br>{f} mm²</small><span>{e(c["v"].replace(", ", " e ")) or "Terra"}</span><span class="t">{e(c["c"]) or "&nbsp;"}</span>{img(r, c["p"], "", cartella="disegni")}</a></li>')
    volt = sorted({x.strip() for c in CAVI for x in c['v'].split(',') if '1/1' not in x and x.strip() and not (x.strip().isdigit())}, key=lambda s: s)
    volt = [v for v in ['300/300 V', '300/500 V', '450/750 V', '0,6/1 kV'] if any(v in c['v'] for c in CAVI)]
    sel = lambda n, t, o: f'<label>{t}<select name="{n}"><option value="">Tutti</option>' + ''.join(f'<option value="{a}">{b}</option>' for a, b in o) + '</select></label>'
    return testata_chiara(r, 'cavi.html') + f'''<main><section class="sez" style="padding-top:40px;padding-bottom:0"><h1>Catalogo dei cavi</h1>
<form id="filtri" action="cavi.html"><div class="cerca"><input type="search" name="q" aria-label="Sigla, uso o paese" placeholder="Sigla, uso o paese" autocomplete="off"><button class="bt">Cerca</button></div>
<div class="filtri">{sel('gamma', 'Gamma', [(g, g) for g in ('Nazionali', 'Armonizzati', 'Estero')])}{sel('uso', 'Uso', [(u, u) for u in ('Energia', 'Segnalamento e comando', 'Fotovoltaico', 'Aziende elettriche')])}{sel('volt', 'Tensione', [(v, v) for v in volt])}{sel('linea', 'Linea CPR', [('Repero', 'Repero®'), ('Plus', 'Repero® Plus'), ('Ultra', 'Repero® Ultra')])}</div></form>
<p class="conto" id="conto" aria-live="polite">{len(CAVI)} cavi</p></section>
<ul class="lista" id="lista">{''.join(righe)}</ul>
<section class="sez due"><h2>Preferisci sfogliarlo?</h2><div class="testo"><p class="grande">Il catalogo completo, edizione settembre 2025, è in PDF. Contiene tutte le tabelle, gli imballi e le informazioni tecniche.</p><div class="azioni"><a class="bt" href="{CATALOGO}">Scarica il catalogo</a><a class="bt v" href="{r}documenti-tecnici.html">Documenti tecnici</a></div></div></section></main>'''


def testata_chiara(r, qui):
    t, m = testata(r, qui)
    return f'<header>{t}</header>{m}'


def scheda(c):
    def corpo(r):
        lin = LINEA[c['l']]
        doppio = c['p'] in (84, 116, 122, 184, 194)
        sig = [('Tensione nominale', c['v'].replace(', ', ' e ')), ('Temperatura di esercizio', c['t'] and c['t'] + ' °C'), ('Reazione al fuoco', c['c']), ('Dichiarazione di prestazione', '<br>'.join('DoP ' + x.replace('mm2', 'mm²') for x in c['dop']))]
        if c['u'] == 'Fotovoltaico': sig[0] = ('Tensione massima', '1800 V c.c.<br>1200 V c.a.')
        riga = lambda s: s.partition(':')
        car = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b.strip()).replace("mm2", "mm²").replace("mm 2", "mm²")}</dd></div>' for a, _, b in map(riga, c['x']))
        cost = ''.join(f'<div><dt>{a}</dt><dd>{e(b).replace("mm2", "mm²")}</dd></div>' for a, b in c['k'])
        nor = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c['norme'])
        tab = ''.join('<div class="scorri" tabindex="0" role="region" aria-label="Dimensioni"><table class="dati"><thead><tr>' + ''.join(f'<th scope="col">{e(x)}</th>' for x in t['c']) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{e(re.sub(" *x *", "×", x)) if i < 2 else e(x)}</td>' for i, x in enumerate(q)) + '</tr>' for q in t['r']) + '</tbody></table></div>' for t in c['tab'])
        simili = [x for x in CAVI if x is not c and x['g'] == c['g'] and x['u'] == c['u'] and x['e'] == c['e'] and x['l'] == c['l']][:4]
        oggetto = f'Richiesta per il cavo {c["n"]}'.replace(' ', '%20').replace('&', '%26')
        return testata_chiara(r, 'cavi.html') + f'''<main class="scheda"><div class="su"><div><p class="briciole"><a href="{r}cavi.html">Catalogo</a>, <a href="{r}cavi.html?gamma={c['g']}">cavi {'per l’estero' if c['g'] == 'Estero' else c['g'].lower()}</a></p><h1>{nome_cavo(c)}</h1></div><div class="testo"><p class="grande">{e(c['d'])}</p>{f"<p><b>{lin}</b></p>" if lin else ''}</div></div>
<div class="disegno{' doppio' if doppio else ''}">{img(r, c['p'], 'Disegno del cavo ' + e(c['n']), False, 'disegni')}</div>
<dl class="sigle" style="margin-top:clamp(30px,4vw,60px)">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in sig if b)}</dl>
<section class="sez due"><div><h2>Dove si usa</h2><p class="grande testo">{e(c['i'])}</p><div class="azioni"><a class="bt" href="mailto:venditeit@baldassari.it?subject={oggetto}">Chiedi un’offerta</a><a class="bt v" href="{CATALOGO}#page={c['p']}">Scheda in PDF</a></div></div><div><h2>Come è fatto</h2><dl class="def">{cost}</dl></div></section>
<section class="sez nebbia due"><div><h2>Caratteristiche</h2><dl class="def">{car}</dl></div><div><h2>Norme</h2><dl class="def">{nor}</dl></div></section>
<section class="sez"><h2>Dimensioni e portate</h2>{tab}<p style="margin-top:22px;font-size:17px" class="testo">Valori del catalogo 09/2025. Le condizioni di calcolo delle portate sono nella <a href="{CATALOGO}#page={c['p'] + 1}">pagina del catalogo</a>. Per un dimensionamento chiedi ai nostri tecnici: <a href="tel:+3905834352440">0583 4352440</a>.</p></section>
{('<section class="sez" style="padding-top:0"><h2>Cavi simili</h2><div class="elenco">' + ''.join(f'<a href="{x["s"]}.html"><b>{nome_cavo(x)}</b><span>{e(x["d"])}{" Classe " + x["c"] + "." if x["c"] else ""}</span></a>' for x in simili) + '</div></section>') if simili else ''}</main>'''
    return corpo


def applicazioni(r):
    A = [('casa', 'luce', 'Case', 'Una mamma dà il bacio della buonanotte alla figlia, accanto a una lampada accesa', 'Nei muri, nelle canaline, dietro gli elettrodomestici. Qui servono cavi facili da infilare, con i colori giusti e una classe di reazione al fuoco adatta all’edificio.', ['fs17', 'fg16or16-40', 'h05vv-f', 'h03vvh2-f']),
         ('pubblici', 'scuola', 'Scuole, teatri, uffici', 'Bambini in classe durante una lezione', 'Dove ci sono molte persone il fumo è pericoloso quanto le fiamme. I cavi senza alogeni ne fanno poco e non rilasciano gas corrosivi.', ['fg16om16-58', 'fg18om16', 'fg18m16', 'fg17']),
         ('emergenza', 'citta', 'Emergenza', 'Luci di una città di notte', 'Luci di sicurezza, allarmi, aerazione, rilevazione incendi: devono funzionare proprio quando c’è il fuoco. Questi cavi resistono 120 minuti a 820 °C.', ['ftg18om16', 'ftg18m16']),
         ('sole', 'pannelli', 'Sole e ricarica', 'Due installatori montano un pannello fotovoltaico', 'Il cavo H1Z2Z2-K sta all’aperto per anni, dal pannello all’inverter. L’H07BZ5-F porta l’energia ai veicoli elettrici.', ['h1z2z2-k-142', 'h1z2z2-k-144', 'h1z2z2-k-146', 'h07bz5-f']),
         ('industria', 'sala', 'Industria', 'Operai con il casco lungo una linea industriale', 'Macchinari, linee di montaggio, cantieri. Cavi che sopportano olio, abrasione e disturbi elettromagnetici.', ['cabloil-jz-oz', 'fg16oh2r16', 'fs18or18', 'h07bq-f']),
         ('reti', 'rete', 'Reti elettriche', 'Una linea elettrica al tramonto', 'Linee aeree e distribuzione in bassa tensione. Cavi costruiti sulle specifiche delle aziende elettriche.', ['are4-e4-x', 'are4-e-are4-ex', 'are4-rx', 're4-rx'])]
    s = ''
    for i, (k, f, t, alt, d, cc) in enumerate(A):
        el = ''.join(f'<li><a class="link" href="{cavo_url(r, x)}">{nome_cavo(PER_S[x])}</a><span>{PER_S[x]["c"] or PER_S[x]["v"]}</span></li>' for x in cc)
        a, b = img(r, f, alt), f'<div><h2>{t}</h2><p class="grande">{d}</p><ul class="righe" style="margin-top:28px">{el}</ul></div>'
        s += f'<section class="meta{" nebbia" if i % 2 else ""}" id="{k}">{a + b if i % 2 == 0 else b + a}</section>'
    return apertura(r, 'applicazioni.html', video(r, 'sole', 'Un campo fotovoltaico visto dall’alto, con il riflesso del sole', poster='foto/sole.webp', cartella='video'), 'Dove arriva la corrente', 'Ogni luogo chiede un cavo diverso. Parti da dove lo userai, poi controlla la scheda.') + f'''<main>{s}<section class="sez scuro due"><h2>Non sai quale scegliere?</h2><div class="testo grande"><p>Descrivi l’impianto ai nostri tecnici: lunghezza, potenza, tipo di posa e luogo. Ti rispondono con il cavo e la sezione.</p><div class="azioni"><a class="bt" href="tel:+3905834352440">Chiama 0583 4352440</a><a class="bt v" href="mailto:tecnilab@baldassari.it">Scrivi ai tecnici</a></div></div></section></main>'''


def cpr(r):
    return apertura(r, 'cpr.html', img(r, 'scuola', 'Bambini in classe durante una lezione', False), 'Se scoppia un incendio', 'I cavi corrono in tutto l’edificio. Il regolamento europeo CPR stabilisce come devono comportarsi quando arriva il fuoco.') + f'''
<main><section class="sez due"><h2>Che cosa chiede il CPR</h2><div class="testo grande"><p>Il Regolamento Prodotti da Costruzione riguarda tutto ciò che resta installato in modo permanente in edifici e opere di ingegneria civile: case, uffici, ospedali, scuole, metropolitane. Per i cavi elettrici è obbligatorio dal 1° luglio 2017.</p><p>Ogni cavo riceve una classe di reazione al fuoco, da Aca a Fca, in base a quanto calore rilascia e a quanto propaga la fiamma. Altre tre lettere descrivono fumo, gocce incandescenti e gas acidi.</p><p>Dall’8 gennaio 2026 si applica il nuovo regolamento (UE) 2024/3110. <a href="{r}news/nuovo-cpr.html">Leggi che cosa cambia</a></p></div></section>
<section class="sez scuro"><div class="testata"><h2>Come si legge una classe</h2><p class="grande">Sulla guaina la trovi stampata dopo il nome del cavo.</p></div>
<dl class="numeri" style="margin:0"><div><dt>reazione al fuoco: calore rilasciato e propagazione della fiamma</dt><dd>B2ca</dd></div><div><dt>fumo: quanto è denso e opaco</dt><dd>s1a</dd></div><div><dt>gocce o particelle incandescenti</dt><dd>d1</dd></div><div><dt>acidità dei gas</dt><dd>a1</dd></div></dl></section>
<section class="sez sfila"><div class="testata" style="padding:0 var(--m)"><h2>Repero®: tre livelli, tre colori</h2><p class="grande">Il nome viene da «reperire»: ogni linea si riconosce subito, sul cavo e sull’imballo.</p></div>{tre_linee(r)}<div class="azioni" style="padding:20px var(--m) 0"><a class="bt" href="{r}cavi.html?linea=Repero">Cavi Repero®</a><a class="bt" href="{r}cavi.html?linea=Plus">Cavi Repero® Plus</a><a class="bt" href="{r}cavi.html?linea=Ultra">Cavi Repero® Ultra</a></div></section>
<section class="sez nebbia due"><h2>Per approfondire</h2><div class="doc"><a href="{UP}2020/10/WEB_Baldassari_AICE-1.pdf">Guida completa al Regolamento Prodotti da Costruzione<span>PDF</span></a><a href="mailto:cpr.repero@baldassari.it">Domande sul CPR e su Repero®<span>cpr.repero@baldassari.it</span></a></div></section></main>'''


def certificazioni(r):
    M = [('IMQ', 'Istituto Italiano Marchio di Qualità', 'Italia'), ('IMQ-EFP', 'Euro Fire Performance', 'Italia'), ('HAR', 'Marchio di armonizzazione', 'Europa'), ('ÖVE', 'Österreichischer Verband für Elektrotechnik', 'Austria'), ('CEBEC', 'Comité Électrotechnique Belge', 'Belgio'), ('LCIE', 'Laboratoire Central des Industries Électriques', 'Francia'), ('VDE', 'Verband Deutscher Elektrotechniker', 'Germania'), ('TÜV', 'Technischer Überwachungsverein', 'Germania'), ('AENOR', 'Asociación Española de Normalización y Certificación', 'Spagna'), ('Lloyd’s Register', 'Lloyd’s Register Foundation', 'Regno Unito'), ('CCC', 'China Compulsory Certification', 'Cina'), ('EAC', 'EurAsian Conformity', 'Russia')]
    return apertura(r, 'certificazioni.html', img(r, 'linea', 'Linea di confezionamento delle bobine', False), 'Messi alla prova', 'Enti indipendenti controllano i nostri cavi e il nostro modo di lavorare, in Italia e all’estero.') + f'''
<nav class="ancore" aria-label="In questa pagina"><a href="#qualita">Qualità</a><a href="#ambiente">Ambiente</a><a href="#sicurezza">Sicurezza</a><a href="#marchi">Marchi</a><a href="#dichiarazioni">RoHS e REACH</a><a href="{r}cpr.html">Regolamento CPR</a></nav>
<main><section class="sez due" id="qualita"><h2>Qualità, dal 1996</h2><div class="testo"><p class="grande">Il nostro sistema di gestione della qualità è certificato dal 1996, oggi secondo la norma UNI EN ISO 9001:2015.</p><p>Applichiamo i principi della lean production a tutta la catena, dalla materia prima alla consegna, e misuriamo i risultati per migliorare. L’obiettivo è un prodotto sicuro e affidabile, con un’assistenza tecnica, commerciale e logistica prima e dopo la vendita.</p><div class="azioni"><a class="bt" href="{UP}2025/01/Certificato-ISO-9001.pdf">Certificato ISO 9001</a></div></div></section>
<section class="sez nebbia due" id="ambiente"><h2>Ambiente</h2><div class="testo"><p class="grande">Dal 2013 abbiamo un sistema di gestione ambientale, certificato secondo la norma UNI EN ISO 14001:2015.</p><ul><li>Processi più efficienti, per consumare meno energia, acqua e materia.</li><li>Meno scarti e rifiuti, con il recupero immediato o a destino.</li><li>Fornitori valutati su qualità e sicurezza ambientale.</li><li>Formazione e partecipazione di tutto il personale.</li><li>Obiettivi misurati e rivisti ogni anno.</li></ul><div class="azioni"><a class="bt" href="{UP}2026/06/Certificato_9191.BBAL_EN-1.pdf">Certificato ISO 14001</a><a class="bt v" href="{r}sostenibilita.html">Sostenibilità</a></div></div></section>
<section class="sez due" id="sicurezza"><h2>Sicurezza sul lavoro</h2><div class="testo"><p class="grande">Il sistema di gestione della sicurezza segue le linee guida OHSAS 18001.</p><ul><li>Preveniamo incidenti, infortuni e malattie professionali in ogni attività e in ogni cambiamento.</li><li>Informiamo e formiamo il personale, perché partecipi in modo attivo.</li><li>Studiamo soluzioni organizzative per eliminare le situazioni di pericolo.</li></ul></div></section>
<section class="sez scuro" id="marchi"><div class="testata"><h2>Dodici marchi di qualità</h2><p class="grande">I nostri cavi seguono le principali norme tecniche e portano il marchio IMQ o quello di altri istituti nazionali e internazionali, anche su richiesta del cliente.</p></div><div class="due" style="gap:0 clamp(32px,6vw,100px)">{''.join('<ul class="righe">' + ''.join(f'<li><span><b>{a}</b><small>{b}</small></span><span>{c}</span></li>' for a, b, c in M[k:k + 6]) + '</ul>' for k in (0, 6))}</div></section>
<section class="sez due" id="dichiarazioni"><h2>RoHS e REACH</h2><div class="testo"><h3 style="margin-top:0">Direttiva RoHS 2011/65</h3><p>Limita le sostanze pericolose nelle apparecchiature elettriche ed elettroniche. Il nostro reparto ricerca e sviluppo garantisce componenti e materie prime senza le sostanze vietate dalla direttiva.</p><h3>Regolamento REACH 1907/2006</h3><p>Riguarda la registrazione delle sostanze chimiche. Baldassari Cavi è un utilizzatore a valle: non produce, non importa e non vende sostanze chimiche. La registrazione spetta ai nostri fornitori, e noi verifichiamo la conformità dei nostri articoli.</p></div></section></main>'''


def sostenibilita(r):
    return apertura(r, 'sostenibilita.html', img(r, 'toscana', 'Colline toscane viste dall’alto', False), 'Il paesaggio è di tutti', 'Produciamo in mezzo a questo territorio. Misuriamo il nostro impatto e lavoriamo per ridurlo, un passo verificabile alla volta.') + f'''
<main><section class="sez"><div class="testata"><h2>Quello che abbiamo già fatto</h2><p class="grande">Quattro scelte che si possono toccare con mano, nei reparti e sugli scaffali.</p></div><div class="due" style="gap:0 clamp(32px,6vw,100px)"><dl class="def"><div><dt>Fusti</dt><dd>In cartone riciclato per il 70%, certificato. Senza plastica.</dd></div><div><dt>Matasse</dt><dd>Metà materia prima vergine nel film che le avvolge. Premiato dal bando CONAI 2025.</dd></div></dl><dl class="def"><div><dt>Carrelli</dt><dd>Dal 2021 nessun motore termico nella movimentazione interna.</dd></div><div><dt>Trasporti</dt><dd>Camion riempiti meglio, per fare meno viaggi.</dd></div></dl></div></section>
<section class="meta scuro">{img(r, 'sole', 'Un campo fotovoltaico visto dall’alto, con il riflesso del sole')}<div><h2>Le emissioni, voce per voce</h2><dl class="def"><div><dt>Scope 1</dt><dd>Impianti più efficienti e mezzi aziendali a basse emissioni.</dd></div><div><dt>Scope 2</dt><dd>Passaggio progressivo a energia elettrica da fonti rinnovabili certificate.</dd></div><div><dt>Scope 3</dt><dd>Lavoro con i fornitori, logistica più pulita e prodotti con un’impronta minore.</dd></div></dl></div></section>
<section class="sez due"><h2>Come misuriamo</h2><div class="testo"><ul><li><b>LCA</b>, la valutazione del ciclo di vita dei prodotti, secondo ISO 14040 e 14044.</li><li><b>Impronta di carbonio dell’organizzazione</b>, secondo ISO 14064.</li><li><b>Piattaforme ESG</b>: IntegrityNext, EcoVadis e Synesgy.</li><li><b>Bilancio di sostenibilità</b>: dal 2028 pubblicheremo quello riferito al 2027, secondo gli standard europei ESRS.</li></ul></div></section>
<section class="sez nebbia due" id="epd"><h2>Le EPD dei nostri cavi</h2><div class="testo"><p class="grande">L’EPD è la dichiarazione ambientale di prodotto. Racconta l’impatto di un cavo per tutta la sua vita, dalla materia prima allo smaltimento, ed è verificata da un ente terzo.</p><p>Le stiamo sviluppando per i nostri cavi. Servono a chi partecipa a gare con requisiti ambientali e a chi vuole confrontare prodotti diversi con lo stesso metodo.</p><div class="azioni"><a class="bt" href="{SITO}epd-prodotti/">EPD disponibili</a><a class="bt v" href="mailto:qhse@baldassari.it">Scrivi a qhse@baldassari.it</a></div></div></section>
<section class="meta"><div><h2>Le persone, prima</h2><p class="grande">Formazione continua, sicurezza, pari opportunità e iniziative per la comunità locale.</p><div class="azioni"><a class="bt" href="{r}lavora-con-noi.html">Lavora con noi</a></div></div>{img(r, 'f-ufficio', 'Colleghi al lavoro negli uffici')}</section></main>'''


def quotazione(r):
    ult, anno = RAME[-1][1], RAME[-13][1]
    righe = ''.join(f'<tr><td>{m}</td><td>{mila(v)}</td><td>{"" if i == 0 else f"{(v / RAME[i - 1][1] - 1) * 100:+.1f}%".replace(".", ",").replace("-", "−")}</td></tr>' for i, (m, v) in reversed(list(enumerate(RAME))))
    return testata_chiara(r, 'quotazione-rame.html') + f'''<main><section class="sez quota" style="padding-top:50px"><h1 style="font-size:clamp(44px,5vw,80px);margin-bottom:34px">Quotazione media del rame</h1><div class="testata"><output class="gigante">{mila(ult)}</output><p class="grande"><b>Euro per tonnellata, {RAME[-1][0].lower()}.</b> Rispetto a un anno prima è {(ult / anno - 1) * 100:.0f}% in più.</p></div>{grafico()}</section>
<section class="sez due"><h2>Mese per mese</h2><div><table><thead><tr><th scope="col">Mese</th><th scope="col">Euro per tonnellata</th><th scope="col">Sul mese prima</th></tr></thead><tbody>{righe}</tbody></table></div></section></main>'''


def documenti(r):
    D = [('Sigle di designazione CEI-UNEL 35011', '2020/01/sigle_designazione_ceiunel35011.pdf'), ('Sigle di designazione CEI 20-27', '2020/01/sigle_designazione_cei20_27.pdf'), ('Principali norme di riferimento', '2020/01/principali_norme_di_riferimento.pdf'), ('Colori distintivi delle anime dei cavi', '2020/01/colori_distintivi_anime_dei_cavi.pdf'), ('Portate di corrente e fattori di correzione', '2020/01/portata_di_corrente_fattori_di_correzione.pdf'), ('Caduta di tensione', '2020/01/caduta_di_tensione.pdf'), ('Contenuto di cavo per bobina', '2022/03/contenuto-cavo-bobina.pdf'), ('Dimensioni delle bobine di legno, norme ANIE', '2024/09/dimensioni-bobine-di-legno.pdf'), ('Movimentazione e stoccaggio dei cavi', '2022/03/movimentazione-e-stoccaggio.pdf')]
    return apertura(r, 'documenti-tecnici.html', img(r, 'f-bobine-rame', 'Bobine di rame in magazzino', False), 'Documenti tecnici', 'Tutto ciò che serve per scegliere, dimensionare e conservare un cavo.') + f'<main><section class="sez due"><h2>Da tenere in cantiere</h2><div class="doc"><a href="{CATALOGO}">Catalogo completo, settembre 2025<span>PDF</span></a>' + ''.join(f'<a href="{UP}{u}">{t}<span>PDF</span></a>' for t, u in D) + f'<a href="{UP}2020/10/WEB_Baldassari_AICE-1.pdf">Guida al Regolamento Prodotti da Costruzione<span>PDF</span></a></div></section><section class="sez nebbia"><h2>Cerca la scheda di un cavo</h2>{CERCA.format(r=r)}</section></main>'


def societari(r):
    G = [('etico', 'Codice etico', [('Codice etico e di comportamento', '2026/02/CodiceEticoBrunoBaldassariFlliSpA.pdf'), ('Opuscolo informativo sul decreto 231/2001', '2024/04/opuscolo-informativo-231.pdf')]),
         ('whistleblowing', 'Whistleblowing', [('Circolare', '2025/10/Circolare-Whistleblowing.pdf'), ('Regolamento', '2025/06/Regolamento-Whistleblowing.pdf'), ('Informativa sui dati personali', '2023/11/Informativa-sul-trattamento-dei-dati-personali-Whistleblowing.pdf')]),
         ('vendita', 'Condizioni di vendita', [('Condizioni generali di vendita 2025', '2025/04/Condizioni-generali-di-vendita-2025.pdf')]),
         ('privacy', 'Privacy e cookie', [('Privacy e cookie policy', '2022/04/Privacy-e-Cookies-policy-2022.pdf'), ('Informativa per i visitatori', '2020/06/Allegato-n°-6-Informativa-visitatori.pdf'), ('Informativa sulla videosorveglianza', '2020/06/Allegato-n°-3-Informativa-completa-visitatori-videosorveglianza.pdf'), ('Informativa per i fornitori', '2020/06/Allegato-n°-7-Informativa_Fornitori.pdf'), ('Informativa per chi si candida', '2026/05/Informativa-Privacy-Lavora-Con-Noi.pdf')])]
    return testata_chiara(r, 'documenti-societari.html') + '<main><section class="sez" style="padding-top:40px;padding-bottom:0"><h1>Documenti societari</h1></section>' + ''.join(f'<section class="sez due" id="{k}" style="padding-bottom:0"><h2 style="font-size:clamp(42px,5vw,80px)">{t}</h2><div class="doc">' + ''.join(f'<a href="{UP}{u}">{n}<span>PDF</span></a>' for n, u in v) + '</div></section>' for k, t, v in G) + '<div style="height:var(--v)"></div></main>'


def news(r):
    voci = sorted([(n[1], n[2], f'{r}news/{n[0]}.html') for n in NEWS[3:]] + [(d, t, SITO + u) for d, t, u in ALTRE], key=lambda x: quando(x[0]), reverse=True)
    return testata_chiara(r, 'news.html') + f'''<main><section class="sez" style="padding-top:40px"><h1 style="margin-bottom:clamp(30px,4vw,60px)">Notizie</h1><div class="notizie">{''.join(scheda_news(r, n) for n in NEWS[:3])}</div></section>
<section class="sez" style="padding-top:0"><div class="elenco">{''.join(f'<a href="{u}"><span>{d}</span><b>{t}</b></a>' for d, t, u in voci)}</div></section></main>'''


def articolo(n):
    def corpo(r):
        altri = [x for x in NEWS if x is not n][:3]
        return apertura(r, 'news.html', img(r, n[3], n[4], False), f'<span style="font-size:.62em;line-height:.9;display:block">{n[2]}</span>', n[1]) + f'<main><section class="sez due"><p><a class="link" href="{r}news.html">Tutte le notizie</a></p><div class="testo grande">{"".join(f"<p>{p}</p>" for p in n[5])}</div></section><section class="sez nebbia"><h2 style="margin-bottom:34px">Altre notizie</h2><div class="notizie">{"".join(scheda_news(r, x) for x in altri)}</div></section></main>'.replace('& F', '&amp; F')
    return corpo


def lavora(r):
    p = lambda t: f'<a href="mailto:personale@baldassari.it?subject=Candidatura%20{t.replace(" ", "%20")}">{t}<span>Lammari, reparto manutenzioni</span></a>'
    return apertura(r, 'lavora-con-noi.html', img(r, 'f-operatore', 'Un operatore controlla un cavo in reparto', False), 'Accendi il tuo lavoro', 'Meccanici, elettricisti, tecnici, impiegati: un cavo lo fanno le persone, prima delle macchine.') + f'''
<main><section class="sez due"><h2>Posizioni aperte</h2><div class="doc">{p('Manutentore meccanico')}{p('Manutentore elettrico')}</div></section>
<section class="meta nebbia">{img(r, 'carrello', 'Un carrello elettrico nel magazzino di Salanetti')}<div><h2>Non c’è il tuo ruolo?</h2><p class="grande">Mandaci il curriculum lo stesso, con oggetto «Candidatura spontanea».</p><div class="azioni"><a class="bt" href="mailto:personale@baldassari.it?subject=Candidatura%20spontanea">Scrivi a personale@baldassari.it</a></div><p style="margin-top:20px"><a href="{UP}2026/05/Informativa-Privacy-Lavora-Con-Noi.pdf">Informativa sulla privacy</a></p></div></section></main>'''


def contatti(r):
    C = [('Vendite Italia', 'venditeit@baldassari.it'), ('Vendite estero', 'export@baldassari.it'), ('Assistenza tecnica', 'tecnilab@baldassari.it'), ('Amministrazione', 'amministrazione@baldassari.it'), ('Qualità, ambiente ed EPD', 'qhse@baldassari.it'), ('Domande sul CPR', 'cpr.repero@baldassari.it'), ('Lavoro', 'personale@baldassari.it')]
    return apertura(r, 'contatti.html', img(r, 'carico', 'Carico delle bobine su un camion', False), 'Parla con noi', 'Lammari, Capannori (Lucca). Centralino 0583 43521.', extra='<div class="azioni"><a class="bt" href="tel:+39058343521">Chiama 0583 43521</a></div>') + f'''
<main><section class="sez due"><h2>A chi scrivere</h2><ul class="righe">{''.join(f'<li>{a}<a class="link" href="mailto:{b}">{b}</a></li>' for a, b in C)}</ul></section>
<section class="sez scuro due" id="assistenza"><h2>Assistenza tecnica</h2><div class="testo grande"><p>I nostri tecnici ti aiutano a scegliere il cavo, a leggere una scheda e a dimensionare una linea.</p><ul class="righe" style="margin-top:24px"><li>Numero diretto<a class="link" href="tel:+3905834352440">0583 4352440</a></li><li>Cellulare<a class="link" href="tel:+393386560828">338 6560828</a></li><li>Email<a class="link" href="mailto:tecnilab@baldassari.it">tecnilab@baldassari.it</a></li></ul></div></section>
<section class="sez due"><h2>Il centralino, tasto per tasto</h2><ul class="righe"><li>Ufficio commerciale<b>1</b></li><li>Ufficio spedizioni<b>2</b></li><li>Ufficio acquisti<b>3</b></li><li>Ufficio amministrazione<b>4</b></li><li>Manutenzione<b>5</b></li><li>Altre richieste<b>resta in linea</b></li></ul></section>
<section class="meta nebbia">{img(r, 'f-lammari', 'Lo stabilimento di Lammari visto dall’alto')}<div><h2>Dove siamo</h2><p class="grande">Bruno Baldassari &amp; F.lli S.p.A.<br>Viale Europa 118/120<br>55013 Lammari, Capannori (Lucca)</p><p style="margin-top:14px">Fax 0583 4352235</p><div class="azioni"><a class="bt" href="https://www.google.com/maps/search/?api=1&amp;query=Viale+Europa+118+Lammari+Capannori">Apri la mappa</a><a class="bt v" href="{r}sedi.html">Le tre sedi</a></div></div></section></main>'''


JS = '''/* Menu, filmati e filtri del catalogo. Nessuna animazione. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !d.documentElement.classList.contains('calmo')) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  var f = d.getElementById('filtri');
  if (!f) return;
  var righe = [].slice.call(d.querySelectorAll('#lista li')), conto = d.getElementById('conto'), q = new URLSearchParams(location.search), campi = { gamma: 'g', uso: 'u', volt: 'v', linea: 'l' };
  [].forEach.call(f.elements, function (c) { if (c.name && q.get(c.name)) c.value = q.get(c.name); });
  function filtra() {
    var parole = f.q.value.toLowerCase().split(/\\s+/).filter(Boolean), n = 0;
    righe.forEach(function (r) {
      var ok = parole.every(function (p) { return r.dataset.k.indexOf(p) >= 0; });
      Object.keys(campi).forEach(function (c) { var v = f[c].value, x = r.dataset[campi[c]]; if (v && (c === 'volt' ? x.indexOf(v) < 0 : x !== v)) ok = false; });
      r.hidden = !ok; n += ok;
    });
    conto.textContent = n ? (n === 1 ? '1 cavo' : n + ' cavi') : 'Nessun cavo con questi criteri. Prova con le prime lettere della sigla, oppure chiama i tecnici allo 0583 4352440.';
  }
  f.addEventListener('input', filtra);
  f.addEventListener('submit', function (e) { e.preventDefault(); filtra(); });
  filtra();
})();
'''


def tutto():
    for c in ('cavi', 'news'):
        shutil.rmtree(os.path.join(OUT, c), ignore_errors=True)
    open(os.path.join(OUT, 'stile.css'), 'w', encoding='utf-8').write(open(os.path.join(QUI, 'baldassari.css'), encoding='utf-8').read().replace('RAD', ''))
    open(os.path.join(OUT, 'sito.js'), 'w', encoding='utf-8').write(JS)
    N = 'Baldassari Cavi'
    pagina('index.html', f'{N}, cavi elettrici di bassa tensione dal 1963', 'Dal 1963 trafiliamo il rame e produciamo cavi elettrici di bassa tensione a Capannori, Lucca.', home)
    for f, t, de, c in [
        ('azienda.html', 'Chi siamo', 'Produciamo cavi elettrici di bassa tensione a Capannori dal 1963.', azienda), ('produzione.html', 'Come nasce un cavo', 'Dal rame alla guaina: i cinque passaggi di un cavo elettrico.', produzione),
        ('sedi.html', 'Sedi', 'Lammari, Marlia e Salanetti: produzione, trafileria e logistica a Capannori.', sedi), ('cavi.html', 'Catalogo dei cavi', 'Cerca tra 79 cavi elettrici per sigla, uso, tensione e classe CPR.', catalogo),
        ('applicazioni.html', 'Applicazioni', 'Cavi per case, scuole, emergenza, fotovoltaico, industria e reti elettriche.', applicazioni), ('cpr.html', 'Regolamento CPR e Repero®', 'Come si legge la classe di reazione al fuoco di un cavo e le tre linee Repero®.', cpr),
        ('certificazioni.html', 'Certificazioni e marchi', 'ISO 9001, ISO 14001, marchi di qualità, RoHS e REACH.', certificazioni), ('sostenibilita.html', 'Sostenibilità', 'Emissioni, imballi, EPD e impegni ESG di Baldassari Cavi.', sostenibilita),
        ('quotazione-rame.html', 'Quotazione del rame', 'La quotazione media mensile del rame in euro per tonnellata.', quotazione), ('documenti-tecnici.html', 'Documenti tecnici', 'Portate, cadute di tensione, sigle, colori e norme dei cavi.', documenti),
        ('documenti-societari.html', 'Documenti societari', 'Codice etico, whistleblowing, condizioni di vendita e privacy.', societari), ('news.html', 'Notizie', 'Le notizie di Baldassari Cavi.', news),
        ('lavora-con-noi.html', 'Lavora con noi', 'Posizioni aperte e candidature spontanee.', lavora), ('contatti.html', 'Contatti', 'Telefono, email, assistenza tecnica e sede di Baldassari Cavi.', contatti)]:
        pagina(f, f'{t}, {N}', de, c)
    for c in CAVI: pagina(f'cavi/{c["s"]}.html', f'{c["n"]}, {N}', c['d'][:155], scheda(c))
    for n in NEWS: pagina(f'news/{n[0]}.html', f'{n[2]}, {N}', re.sub('<.*?>', '', n[5][0])[:155], articolo(n))
    print(sum(f.endswith('.html') for _, _, x in os.walk(OUT) for f in x), 'pagine')


if __name__ == '__main__':
    tutto()
