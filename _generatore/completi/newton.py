"""Sito completo di Newton Trasformatori. Uso: python3 _generatore/completi/newton.py (dalla radice del repository).
Nessuna animazione disegnata: solo filmati, foto e testi. Fonti e dati da confermare: newton-trasformatori.md."""
import html, json, os, re, shutil
from newton_dati import *

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'newton-trasformatori')
e = html.escape

MENU = [
    ('Trasformatori', [('trasformatori.html', 'Trova la macchina'), ('trasformatori-olio.html', 'In olio'), ('trasformatori-resina.html', 'In resina'), ('trasformatori-speciali.html', 'Speciali e di potenza'), ('applicazioni.html', 'Applicazioni')]),
    ('Azienda', [('azienda.html', 'Profilo e valori'), ('produzione.html', 'Come li costruiamo'), ('progetti.html', 'Progetti'), ('progetti.html#clienti', 'Clienti'), ('sociale.html', 'Newton per il sociale'), ('news.html', 'News')]),
    ('Garanzie', [('certificazioni.html#prodotto', 'Certificazioni di prodotto'), ('certificazioni.html#sistema', 'Certificazioni di sistema'), ('sostenibilita.html', 'Sostenibilità'), ('documenti.html', 'Schede e manuali'), ('documenti.html#politiche', 'Politiche e codice etico')]),
    ('Contatti', [('contatti.html#offerta', 'Richiedi un’offerta'), ('contatti.html', 'Telefono e indirizzi'), ('contatti.html#assistenza', 'Assistenza'), ('segnalazioni.html', 'Segnalazioni di illecito')]),
]
DIRETTI = [('trasformatori.html', 'Trasformatori'), ('applicazioni.html', 'Applicazioni'), ('progetti.html', 'Progetti'), ('azienda.html', 'Azienda'), ('sostenibilita.html', 'Sostenibilità'), ('contatti.html', 'Contatti')]


def testata(r, qui):
    link = ''.join(f'<a href="{r}{u}"{" aria-current=page" if u == qui else ""}>{t}</a>' for u, t in DIRETTI)
    tutto = ''.join(f'<div><h2>{t}</h2>' + ''.join(f'<a href="{r}{u}">{n}</a>' for u, n in v) + '</div>' for t, v in MENU)
    return (f'<div class="testa"><a href="{r}index.html"><img src="{r}media/logo.webp" width="290" height="74" alt="Newton Trasformatori, pagina iniziale"></a>'
            f'<nav aria-label="Principale">{link}</nav><a class="off-t" href="{r}contatti.html#offerta">Richiedi un’offerta</a><a class="tel-t" href="tel:+390577979681">Chiama</a><button class="apri" aria-expanded="false" aria-controls="tutto">Menu</button></div>',
            f'<nav class="tutto" id="tutto" aria-label="Tutte le pagine" hidden><div class="g">{tutto}</div><div class="lingue"><a href="{SITO}en/">English</a><a href="https://www.facebook.com/newtontrasformatori/">Facebook</a><a href="https://www.instagram.com/newtontrasformatori/">Instagram</a><a href="https://www.youtube.com/channel/UCRGyrp1yVo-pYDU_Gk0n0Cw">YouTube</a></div></nav>')


PADRE = {'trasformatori-olio.html': ('trasformatori.html', 'Trasformatori'), 'trasformatori-resina.html': ('trasformatori.html', 'Trasformatori'), 'trasformatori-speciali.html': ('trasformatori.html', 'Trasformatori'),
         'produzione.html': ('azienda.html', 'Azienda'), 'sociale.html': ('azienda.html', 'Azienda'), 'certificazioni.html': ('azienda.html', 'Azienda'), 'documenti.html': ('trasformatori.html', 'Trasformatori'), 'articolo': ('news.html', 'News')}


def piede(r):
    return f'''<footer class="piede"><p class="grande">Dicci tensione e potenza. Al resto pensiamo noi.</p><a class="n" href="tel:+390577979681">0577 979681</a>
<div class="g"><div><img src="{r}media/logo.webp" width="290" height="74" alt="Newton Trasformatori" loading="lazy">Newton Trasformatori S.p.A.<br>Via dei Gelsi 15, Pian dei Peschi<br>53036 Poggibonsi (Siena)</div>
<div><a href="mailto:info@newtontrasformatori.it">info@newtontrasformatori.it</a><a href="{r}contatti.html#offerta">Richiedi un’offerta</a><a href="{r}contatti.html#assistenza">Assistenza</a></div>
<div><a href="{r}trasformatori.html">Trasformatori</a><a href="{r}progetti.html">Progetti</a><a href="{r}documenti.html">Schede e manuali</a><a href="{r}news.html">News</a></div>
<div><a href="{r}documenti.html#politiche">Codice etico</a><a href="{r}segnalazioni.html">Segnalazioni</a><a href="{SITO}privacy-policy/">Privacy</a></div></div>
<small>P. IVA 00898060520. Capitale sociale 2.000.000 € i.v.</small></footer>'''


def video(r, nome, etichetta):
    return f'<video src="{r}media/{nome}.mp4" poster="{r}media/{nome}.webp" muted loop playsinline preload="none" aria-label="{etichetta}"></video>'


def img(r, nome, alt, pigra=True, sizes='(max-width:760px) 100vw, 60vw'):
    from PIL import Image
    p = os.path.join(OUT, 'foto', nome + '.webp')
    w, h = Image.open(p).size
    ss = f' srcset="{r}foto/{nome}-m.webp 800w, {r}foto/{nome}.webp {w}w" sizes="{sizes}"' if os.path.exists(p[:-5] + '-m.webp') else ''
    return f'<img src="{r}foto/{nome}.webp"{ss} width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if pigra else ""}>'


def media(r, m, alt, pigra=True):
    return video(r, m[2:], alt) if m.startswith('v:') else img(r, m, alt, pigra)


def apertura(r, qui, h1, testo='', m=None, alt='', extra='', piena=False):
    """Con m foto o filmato a tutta larghezza; senza, fascia blu."""
    t, tutto = testata(r, qui)
    p = f'<p>{testo}</p>' if testo else ''
    sotto = f'<div class="giu">{p}<div class="azioni">{extra}</div></div>' if piena else p + (f'<div class="azioni">{extra}</div>' if extra else '')
    if qui in PADRE: h1_ = f'<nav class="su" aria-label="Percorso"><a href="{r}index.html">Home</a><a href="{r}{PADRE[qui][0]}">{PADRE[qui][1]}</a></nav><h1>{h1}</h1>'
    else: h1_ = f'<h1>{h1}</h1>'
    return f'<header class="{"apre" if m else "semplice"}{" piena" if piena else ""}">{media(r, m, alt, False) if m else ""}{t}<div class="sopra">{h1_}{sotto}</div></header>{tutto}'


def fig(r, m, alt, did='', cl=''):
    return f'<figure{f" class={cl}" if cl else ""}>{media(r, m, alt)}{f"<figcaption>{did}</figcaption>" if did else ""}</figure>'


def fianco(r, m, alt, titolo, testo, inverso=False, cl='', id='', numero=''):
    return (f'<section class="fianco{" inverso" if inverso else ""}{" " + cl if cl else ""}"{f" id={id}" if id else ""}>{media(r, m, alt)}<div>'
            f'{f"<span class=n>{numero}</span>" if numero else ""}<h2>{titolo}</h2><div class="testo">{testo}</div></div></section>')


def righe(v, cl=''):
    return f'<ul class="righe {cl}">' + ''.join('<li>' + ''.join(f'<{"b" if i == 0 or (cl and i == 1) else "span"}>{x}</{"b" if i == 0 or (cl and i == 1) else "span"}>' for i, x in enumerate(q)) + '</li>' for q in v) + '</ul>'


def punti(v): return '<ul class="punti">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'


def doc(v): return '<div class="doc">' + ''.join(f'<a href="{u if u.startswith("http") else UP + u}">{t}<span>PDF</span></a>' for t, u in v) + '</div>'


def testi(*p): return ''.join(f'<p>{x}</p>' for x in p)


def mila(x): return re.sub(r'\B(?=(\d{3})+$)', '.', str(x))


def tabella(titolo, righe_, olio=False):
    c = ['Potenza kVA', 'Tensione di c.c. %', 'Perdite a vuoto W', 'Perdite a carico W', 'Altezza mm', 'Lunghezza mm', 'Profondità mm'] + (['Olio kg'] if olio else []) + ['Peso totale kg']
    return (f'<div class="scorri" tabindex="0" role="region" aria-label="{e(titolo)}"><table><caption>{titolo}</caption><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in c) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{mila(x)}</td>' for x in q) + '</tr>' for q in righe_) + '</tbody></table></div>')


def chiama(r, testo, link, dove): return f'<section class="qui"><p>{testo}</p><a href="{r}{dove}">{link}</a></section>'


def finale(r, m, alt, titolo, testo, link, dove):
    return f'<section class="finale">{media(r, m, alt)}<div><h2>{titolo}</h2><p>{testo}</p><div class="azioni"><a class="bt" href="{r}{dove}">{link}</a></div></div></section>'


def schede(qui):
    return '<nav class="schede" aria-label="Tipi di trasformatore">' + ''.join(f'<a href="{u}"{" aria-current=page" if u == qui else ""}>{t}</a>' for u, t in (('trasformatori.html', 'Trova la macchina'), ('trasformatori-olio.html', 'In olio'), ('trasformatori-resina.html', 'In resina'), ('trasformatori-speciali.html', 'Speciali'))) + '</nav>'


PAGINE = []


def pagina(nome, titolo, descr, corpo):
    r = '../' * nome.count('/')
    doc_ = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{titolo}</title>
<meta name="description" content="{e(descr)}">
<meta name="theme-color" content="#0a2338">
<link rel="icon" href="{r}media/icona.png">
<link rel="preload" href="{r}font/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}stile.css">
<script src="{r}../shared/js/moto.js"></script>
</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
{corpo}
{piede(r)}
<script src="{r}sito.js"></script>
</body>
</html>
'''
    # il contenuto principale comincia dopo testata e menu
    doc_ = re.sub(r'(<nav class="tutto".*?</nav>)', r'\1<main id="contenuto">', doc_, count=1, flags=re.S).replace('<footer class="piede">', '</main><footer class="piede">', 1)
    p = os.path.join(OUT, nome)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(doc_)
    PAGINE.append(nome)


def notizie(r, quante=None):
    return '<div class="notizie">' + ''.join(
        f'<a href="{r}news/{s}.html">' + (f'<img src="{r}media/{m[2:]}.webp" alt="{alt}" loading="lazy">' if m.startswith('v:') else img(r, m, alt, True, '(max-width:760px) 100vw, 33vw'))
        + f'<small>{d}</small><h3>{t}</h3></a>' for s, d, t, m, alt, _ in NEWS[:quante]) + '</div>'




# ------------------------------------------------------------------ home
def home():
    r = ''
    c = apertura(r, 'index.html', 'Da 132.000 volt alla tua lampadina.', 'Progettiamo e costruiamo a Poggibonsi i trasformatori che portano l’energia dalla rete alle case, ai treni e alle fabbriche. Dal 1982.', 'v:hero',
                 'Tralicci al tramonto, lo stabilimento Newton, una città di notte e una lampada che si accende', '<a class="bt" href="trasformatori.html">Vedi i trasformatori</a><a class="bt v" href="contatti.html#offerta">Richiedi un’offerta</a>', True)
    c += f'''<section aria-label="Il viaggio della tensione">
<div class="volt">{video(r, 'cabina', 'Tecnici al lavoro in una sottostazione elettrica')}<div><h2 class="n">132.000<small>V</small></h2><p>L’energia arriva in città così. È una tensione che viaggia bene, ma che nessuna casa può usare.</p></div></div>
<div class="qui"><p>Primo salto. Un trasformatore di potenza la porta a 20.000 volt.</p><a href="trasformatori-speciali.html">Trasformatori di potenza</a></div>
<div class="volt b">{video(r, 'toscana', 'Case e uliveti della campagna toscana dall’alto')}<div><h2 class="n">20.000<small>V</small></h2><p>Così attraversa quartieri, campagne e zone industriali.</p></div></div>
<div class="qui"><p>Secondo salto. In cabina, un trasformatore in olio o in resina scende a 400 volt.</p><a href="trasformatori-olio.html">Trasformatori di distribuzione</a></div>
<div class="volt c">{video(r, 'lettura', 'Un padre legge un libro al figlio sul letto')}<div><h2 class="n">230<small>V</small></h2><p>E adesso serve a qualcosa. A leggere un’altra pagina, per esempio.</p></div></div></section>'''
    c += f'''<section class="dentro"><div class="capo sez"><h2>Dentro non si muove niente. Eppure la tensione cambia.</h2><p class="grande">Due avvolgimenti attorno a un nucleo di ferro. I due circuiti non si toccano: l’energia passa attraverso il campo magnetico.</p></div>
<div class="larga">{img(r, 'autoclave', 'Tre parti attive di trasformatore dentro l’autoclave illuminata', True, '100vw')}</div>
<div class="passi sez"><div><h3>La corrente entra</h3><p>Percorre il primo avvolgimento e magnetizza il ferro del nucleo.</p></div><div><h3>Il campo si inverte</h3><p>Cambia verso cento volte al secondo, senza un ingranaggio e senza un pezzo in movimento.</p></div><div><h3>Nasce una nuova corrente</h3><p>Il campo la genera nel secondo avvolgimento. Meno spire, meno tensione.</p></div></div></section>'''
    c += f'''<section class="sez cielo"><div class="capo"><h2>Tre famiglie, tutte costruite qui.</h2><p class="grande">Dalla cabina di un condominio alla sottostazione. Scegli la potenza e guarda <a class="link" href="trasformatori.html">misure, peso e perdite</a>.</p></div>
<div class="tipi"><a href="trasformatori-olio.html">{img(r, 'olio-fila', 'Trasformatori in olio in fila nello stabilimento')}<div><h2>In olio</h2><p>Per le reti di distribuzione e gli impianti all’aperto. Di serie da 50 a 3.150 kVA.</p></div></a>
<a href="trasformatori-resina.html">{img(r, 'resina-tre', 'Trasformatori in resina con le bobine rosse')}<div><h2>In resina</h2><p>Per ospedali, metropolitane, edifici. Di serie da 100 a 3.150 kVA.</p></div></a>
<a href="trasformatori-speciali.html">{img(r, 'speciale-06', 'Un trasformatore di potenza con conservatore in officina')}<div><h2>Speciali</h2><p>Quando a catalogo non c’è. Fino a 132.000 volt.</p></div></a></div></section>'''
    c += fianco(r, 'nucleo-sospeso', 'Un nucleo di 40 tonnellate sollevato dal carroponte', '40 tonnellate, appese a un gancio.', testi('È il nucleo di un trasformatore da 67 MVA, fotografato in stabilimento nell’aprile 2024. Migliaia di lamierini sovrapposti, uno spessore alla volta.', 'È uscito da Poggibonsi su un trasporto eccezionale. La macchina è destinata all’Arabia Saudita.', '<a class="link" href="news/nucleo-67-mva.html">La storia del nucleo</a>'), cl='scuro')
    c += '<section class="sez potenze"><div class="capo"><h2>Dalla cabina sotto casa alla fusione nucleare.</h2><p class="grande">La stessa azienda, le stesse mani. Cambia la potenza.</p></div><ol class="scala">'
    for i, (n, t, d, u) in enumerate(POTENZE):
        c += f'<li style="--k:{i / (len(POTENZE) - 1):.3f}"><a href="{u}"><span class="n">{n}</span><span><b>{t}</b>{d}</span></a></li>'
    c += f'''</ol></section><section class="larga">{video(r, 'sole', 'Il sole basso sull’orizzonte')}</section>'''
    c += f'''<section class="sez"><div class="capo"><h2>Il lamierino entra. Il trasformatore esce collaudato.</h2><p class="grande">Nucleo, avvolgimenti, cassa, montaggio e prove: il ciclo si svolge quasi tutto nello stabilimento di Poggibonsi.</p></div>
<div class="fab">{fig(r, 'nucleo', 'La linea che taglia e avvolge il lamierino magnetico', '<b>Il ferro</b>Il lamierino magnetico diventa nucleo.')}{fig(r, 'v:scintille', 'Un saldatore al lavoro', '<b>La cassa</b>La saldiamo nella nostra carpenteria.')}{fig(r, 'avvolgitrice', 'La macchina avvolgitrice con le bobine appena finite', '<b>Il rame e l’alluminio</b>Spira dopo spira, sull’avvolgitrice.')}{fig(r, 'officina', 'La linea di montaggio in officina', '<b>Il montaggio</b>Nucleo e avvolgimenti diventano una macchina sola.')}</div>
<dl class="numeri"><div><dt>trasformatori all’anno, circa</dt><dd class="n">4.500</dd></div><div><dt>metri quadri di superficie</dt><dd class="n">18.000</dd></div><div><dt>persone, circa</dt><dd class="n">120</dd></div><div><dt>anno di fondazione</dt><dd class="n">1982</dd></div></dl><p style="margin-top:36px"><a class="link" href="produzione.html">Segui un trasformatore in fabbrica</a></p></section>'''
    c += fianco(r, 'v:bess', 'Un impianto di accumulo a batterie ripreso dal drone', 'Il sole di mezzogiorno, alle nove di sera.', testi('Un impianto di accumulo da circa 100 MWh tiene da parte l’energia rinnovabile e la restituisce quando serve.', 'Tra le batterie e la rete ci sono 13 trasformatori Newton in resina, per oltre 60 MVA.', '<a class="link" href="applicazioni.html#rinnovabili">Rinnovabili e accumulo</a>'), True, 'scuro')
    c += f'''<section class="sez cielo"><div class="due"><div><h2>Contiamo anche la CO₂.</h2><div class="testo">{testi('Abbiamo misurato l’impronta del nostro 400 kVA in olio, dalla materia prima al cancello della fabbrica. La dichiarazione ambientale è convalidata da SGS e registrata da EPDItaly.', 'Il prossimo obiettivo è la serie Super Green.', '<a class="link" href="sostenibilita.html">Come lo misuriamo</a>')}</div></div>{CO2}</div></section>'''
    c += '<section class="sez"><div class="capo"><h2>Chi ha scelto Newton</h2><p class="grande">Distributori di energia, ferrovie, cantieri navali, acciaierie.</p></div><div class="clienti">' + ''.join(f'<div><h3>{k}</h3><p>{v}</p></div>' for k, v in CLIENTI.items()) + '</div></section>'
    c += f'<section class="sez cielo"><div class="capo"><h2>Ultime notizie</h2><p><a class="link" href="news.html">Tutte le news</a></p></div>{notizie(r, 3)}</section>'
    c += finale(r, 'v:lampada', 'Una lampada si accende in salotto', 'Che cosa dobbiamo accendere?', 'Una cabina, un impianto, una fabbrica intera. Partiamo da tensione e potenza.', 'Richiedi un’offerta', 'contatti.html#offerta')
    pagina('index.html', 'Newton Trasformatori | Trasformatori elettrici, Poggibonsi', 'Newton Trasformatori progetta e costruisce a Poggibonsi trasformatori in olio, in resina e speciali, fino a 132.000 volt.', c)


CO2 = '<div class="co2"><div><span class="n">7.214 kg</span>CO₂ equivalente del trasformatore ECO OL da 400 kVA, dalla materia prima al cancello</div><div><span class="n">meno di 4.125 kg</span>L’obiettivo per il 400 kVA Super Green</div></div>'


# ------------------------------------------------------------------ prodotti
def prodotti():
    r = ''
    dati = {'olio': {'n': 'In olio', 'r': [x[:7] + x[8:] for x in OLIO if not (x[0] == '630' and x[1] == '4')]}, 'resina24': {'n': 'In resina', 'r': RESINA24}}
    persona = '<svg viewBox="0 0 60 175" aria-hidden="true"><g fill="#8fa3b1"><circle cx="30" cy="13" r="12"/><path d="M14 30h32q8 0 8 9v50h-9V48h-2v127H32v-72h-4v72H17V48h-2v41H6V39q0-9 8-9z"/></g></svg>'
    c = apertura(r, 'trasformatori.html', 'Trova la macchina.', 'Scegli il tipo e la potenza: vedi quanto è grande accanto a una persona, quanto pesa e quanta energia perde.')
    c += schede('trasformatori.html')
    c += f'''<section class="sez" id="misura" style="padding-top:clamp(40px,5vw,80px)"><div class="misura"><div class="palco">{persona}<img src="media/vista-olio.webp" alt=""><span>Persona di 175 cm</span></div>
<div class="comandi"><div class="scelta" role="group" aria-label="Tipo di trasformatore"><button data-serie="olio" aria-pressed="true">In olio, 24 kV</button><button data-serie="resina24" aria-pressed="false">In resina, 24 kV</button></div>
<div><output class="n" for="kva">400 kVA</output><label for="kva" style="margin:14px 0 0">Potenza</label><input id="kva" type="range" min="0" max="15" value="6"></div>
<dl class="dati">{''.join(f'<div><dt>{x}</dt><dd></dd></div>' for x in ('Altezza', 'Lunghezza', 'Profondità', 'Peso totale', 'Perdite a vuoto', 'Perdite a carico', 'Tensione di corto circuito'))}</dl>
<div><a class="bt" href="contatti.html#offerta">Chiedi un’offerta per questo</a></div></div></div>
<p style="margin-top:34px;max-width:70ch;color:var(--tenue)">Valori di catalogo 2022, serie A0-10AK Ecodesign, Regolamento UE 1783/2019. Dimensioni e pesi sono indicativi. Il disegno è la vista frontale di serie, adattata a lunghezza e altezza.</p>
<script type="application/json" id="tabelle">{json.dumps(dati, ensure_ascii=False, separators=(',', ':'))}</script></section>'''
    c += f'''<section class="sez cielo"><div class="capo"><h2>Olio o resina?</h2><p class="grande">Dipende da dove lo metti. Se hai un dubbio, chiama lo <a class="link" href="tel:+390577979681">0577 979681</a>.</p></div>{righe([('All’aperto o in cabina', 'In olio. La cassa è chiusa e l’olio raffredda e isola.'), ('Dentro un edificio', 'In resina. Non contiene liquidi e si installa vicino ai carichi.'), ('Ospedali, metropolitane, gallerie', 'In resina, dove il rischio d’incendio pesa sulla scelta.'), ('Fotovoltaico e accumulo', 'In resina a doppio secondario, da 250 a 1.000 V in uscita.'), ('Forni, trazione, laboratori di prova', 'Speciale, calcolato sul tuo impianto.')])}</section>
<section class="sez"><div class="tipi"><a href="trasformatori-olio.html">{img(r, 'olio-verde', 'Trasformatori in olio verdi')}<div><h2>In olio</h2><p>Tabelle, norme e accessori.</p></div></a><a href="trasformatori-resina.html">{img(r, 'resina-due', 'Trasformatori in resina')}<div><h2>In resina</h2><p>17,5 e 24 kV, doppia tensione primaria.</p></div></a><a href="trasformatori-speciali.html">{img(r, 'speciale-14', 'Parte attiva di un trasformatore speciale')}<div><h2>Speciali</h2><p>Formatori di neutro, forni, raddrizzatori.</p></div></a></div></section>'''
    pagina('trasformatori.html', 'Trasformatori: misure, pesi e perdite | Newton Trasformatori', 'Scegli tipo e potenza e guarda dimensioni, peso e perdite dei trasformatori Newton in olio e in resina.', c)

    offerta = lambda t, m, alt: finale(r, m, alt, 'Potenza, tensioni, quantità.', 'Bastano questi tre dati per cominciare.', 'Richiedi un’offerta', f'contatti.html?tipo={t}#offerta')
    c = apertura(r, 'trasformatori-olio.html', 'In olio. Per stare fuori, tutti i giorni.', 'Trasformatori trifase per la distribuzione, con raffreddamento naturale. Di serie da 50 a 3.150 kVA, su richiesta fino a 132 kV.', 'olio-testa', 'Isolatori e coperchi di trasformatori in olio in fila', '<a class="bt" href="contatti.html?tipo=In olio#offerta">Richiedi un’offerta</a><a class="bt v" href="#tabella">Vai alla tabella</a>')
    c += schede('trasformatori-olio.html')
    c += f'''<section class="sez"><div class="due"><div><h2>L’olio isola e porta via il calore.</h2><div class="testo">{testi('Nucleo e avvolgimenti sono immersi nell’olio, dentro una cassa d’acciaio. L’olio si scalda, sale lungo le alette, si raffredda e torna giù. Nessuna pompa, nessun ventilatore.', 'Li costruiamo ermetici o con conservatore, il serbatoio cilindrico che assorbe le variazioni di volume dell’olio.')}</div></div><div>{righe([('Tensione primaria', 'Fino a 22,8 kV nella serie, con regolazione ±2 x 2,5%'), ('Tensione secondaria', '420 V tra le fasi, con neutro'), ('Gruppo', 'Dyn 11, 5, 7 o 1'), ('Frequenza', '50 Hz'), ('Norme', 'CEI EN 60076-1:2015, CEI EN 50588-1:2018'), ('Ecodesign', 'A0-10AK, Regolamento UE 1783/2019')])}</div></div></section>
<section class="fab sez cielo">{fig(r, 'olio-gru', 'Un trasformatore in olio sollevato dalla gru', '<b>Montaggio</b>La parte attiva è già nella cassa.')}{fig(r, 'olio-conservatore', 'Trasformatori con conservatore d’olio', '<b>Con conservatore</b>Il cilindro in alto compensa il volume dell’olio.')}</section>
<section class="sez" id="tabella">{tabella('Serie 24 kV, perdite ridotte A0-10AK', OLIO, True)}<p style="margin-top:24px;color:var(--tenue)">Perdite a carico riferite a 75 °C. Il 630 kVA è disponibile con tensione di corto circuito del 4% o del 6%.</p></section>
<section class="sez scuro"><div class="due"><div><h2>Accessori</h2><p class="grande">Di serie su tutte le macchine, tranne quelli segnati per i modelli con conservatore.</p></div>{punti(['Golfari di sollevamento', 'Isolatori in porcellana, media e bassa tensione', 'Pozzetto per il termometro', 'Piastra di messa a terra in acciaio inox', 'Valvola di scarico rapido', 'Commutatore esterno, da manovrare a macchina spenta', 'Olio di primo riempimento', 'Predisposizione per relè Buchholz, RIS, DGPT2 o DMCR', 'Carrello con ruote orientabili a 90°', 'Con conservatore: essiccatore d’aria, scarico, indicatore di livello'])}</div></section>
<section class="sez"><div class="due"><h2>Schede tecniche</h2>{doc([('Caratteristiche generali', '2023/01/01-Caratteristiche-Trasformatori-Olio-ED2022-R1.pdf'), ('Serie A0-10AK', '2023/01/03-Olio-A0-10AK-ED2022-R3.pdf'), ('Accessori', '2023/01/04-Accessori-Olio-ED2022-R1.pdf')])}</div></section>{offerta('In olio', 'v:pali', 'Tralicci al tramonto')}'''
    pagina('trasformatori-olio.html', 'Trasformatori in olio da 50 a 3.150 kVA | Newton Trasformatori', 'Trasformatori trifase in olio da 50 a 3.150 kVA: tabella con perdite, dimensioni e pesi, accessori e schede tecniche.', c)

    c = apertura(r, 'trasformatori-resina.html', 'In resina. Per stare vicino alle persone.', 'Trasformatori a secco con avvolgimenti inglobati in resina epossidica. Di serie da 100 a 3.150 kVA.')
    c += schede('trasformatori-resina.html')
    c += f'''<section class="ritratti griglia">{img(r, 'resina-rossa', 'Trasformatore in resina con bobine rosse')}{img(r, 'resina-alta', 'Trasformatore in resina pronto per il collaudo')}{img(r, 'resina-colonna', 'Colonne di avvolgimenti in resina')}</section>
<section class="sez"><div class="due"><div><h2>Niente olio, niente vasca di raccolta.</h2><div class="testo">{testi('L’isolamento è solido: gli avvolgimenti sono colati in resina. Non ci sono liquidi da controllare o da raccogliere, e la macchina può stare dentro l’edificio che alimenta.', 'È la scelta per ospedali, metropolitane, centri commerciali, navi e impianti fotovoltaici.')}</div></div><div>{righe([('Classe di isolamento', '17,5 o 24 kV, anche con doppia tensione primaria'), ('Tensione secondaria', '420 V con neutro'), ('Per il fotovoltaico', 'Doppio secondario, da 250 a 1.000 V'), ('Controllo termico', 'Tre sonde PT100 negli avvolgimenti'), ('Norme', 'CEI EN 60076-11:2019, CEI EN 50588-1:2018'), ('Ecodesign', 'A0-10AK, Regolamento UE 1783/2019')])}</div></div></section>
<section class="sez cielo" id="tabella">{tabella('Serie 24 kV', RESINA24)}<div style="height:64px"></div>{tabella('Serie 17,5 kV', RESINA17)}<div style="height:64px"></div>{tabella('Serie 24 kV con doppia tensione primaria', RESINADTP)}<p style="margin-top:24px;color:var(--tenue)">Perdite a carico riferite a 120 °C.</p></section>
<section class="sez"><div class="due"><div><h2>Accessori</h2><p class="grande">Su richiesta forniamo anche il box di protezione.</p></div>{punti(['Golfari di sollevamento', 'Tre sonde PT100, con cassetta per la centralina', 'Barre di collegamento in media tensione', 'Morsettiera di regolazione ±2 x 2,5%', 'Piastre di bassa tensione', 'Piastra di messa a terra in acciaio inox', 'Carrello con ruote orientabili'])}</div></section>
<section class="sez cielo"><div class="due"><h2>Schede tecniche</h2>{doc([('Caratteristiche generali', '2023/01/05-Caratteristiche-Trasformatori-Resina-ED2022-R1.pdf'), ('Serie A0-10AK, 17,5 kV', '2023/01/07-Resina-A0-10AK-17-ED2022-R3.pdf'), ('Serie A0-10AK, 24 kV', '2023/01/08-Resina-A0-10AK-ED2022-R3.pdf'), ('Accessori', '2023/01/08-Accessori-Resina-ED2022-R1.pdf'), ('Box di protezione', '2023/01/2022-Box-R1.pdf')])}</div></section>{offerta('In resina', 'v:citta', 'Una città di notte')}'''
    pagina('trasformatori-resina.html', 'Trasformatori in resina da 100 a 3.150 kVA | Newton Trasformatori', 'Trasformatori a secco in resina da 100 a 3.150 kVA, 17,5 e 24 kV: tabelle con perdite, dimensioni e pesi.', c)

    c = apertura(r, 'trasformatori-speciali.html', 'A catalogo non c’è? Lo progettiamo.', 'Trasformatori di potenza e macchine speciali da 1,1 a 132 kV, a 50 o 60 Hz.', 'potenza-fila', 'Trasformatori di potenza in fila nello stabilimento', '<a class="bt" href="contatti.html?tipo=Speciale#offerta">Parlane con noi</a>')
    c += schede('trasformatori-speciali.html')
    c += f'''<section class="sez"><div class="capo"><h2>Sette problemi che risolviamo da anni.</h2><p class="grande">Trifase, monofase o autotrasformatori. In olio o a secco.</p></div>{righe([
        ('Formatori di neutro', 'Creano il punto di neutro nelle reti che non ce l’hanno. Fino a 125 kV e 1.000 A verso terra, secondo IEC 60076-6.'),
        ('Per raddrizzatori e cicloconvertitori', 'Fino a 125 kV e 25.000 A, con 3, 6, 12 o 24 fasi. In olio o a secco. Alimentano trazione elettrica e azionamenti.'),
        ('Per forni elettrici e per il vetro', 'Con tensione regolabile a gradini, fino a 10 MVA, 36 kV e 5.000 A.'),
        ('Reattori e shunt', 'Fino a 5 MVAR e 36 kV.'),
        ('Regolatori di tensione', 'Regolazione continua sotto carico, senza contatti in movimento. Fino a 5.000 kVA e 36 kV.'),
        ('Elevatori per prove di isolamento', 'Monofase, fino a 750.000 V e 5.000 kVA, esenti da scariche parziali.'),
        ('Bobine di Petersen', 'Compensano la corrente di guasto a terra nelle reti di media tensione.')])}</section>'''
    c += fianco(r, 'speciale-01', 'Un trasformatore speciale in carpenteria', 'Si parte dal tuo impianto.', testi('Tensioni, correnti, cicli di carico, spazio a disposizione, temperatura del luogo. Il nostro ufficio tecnico calcola la macchina su questi dati e la segue fino al collaudo.', 'Per le prove speciali ci appoggiamo ai laboratori CESI, KEMA ed Elektra.'), cl='cielo')
    c += f'''<section class="sez"><div class="griglia">{img(r, 'speciale-10', 'Parte attiva di un trasformatore speciale')}{img(r, 'speciale-22', 'Isolatori di un trasformatore speciale')}{img(r, 'speciale-04', 'Cassa di un trasformatore di potenza')}</div></section>'''
    c += fianco(r, 'v:sole', 'Il sole sull’orizzonte', '85 MVA per tenere fermo un pezzo di sole.', testi('Per il tokamak COMPASS-U di Praga abbiamo preso in ordine quattro trasformatori a secco, due da 85 e due da 53 MVA. I più grandi danno tutto in sette secondi, poi riposano per venticinque minuti.', '<a class="link" href="progetti.html#praga">Il progetto</a>'), True, 'scuro')
    c += f'''<section class="sez"><div class="due"><h2>Scheda tecnica</h2>{doc([('Componenti speciali', '2023/01/Componenti-Speciali.pdf')])}</div></section>{offerta('Speciale', 'potenza-fila2', 'Trasformatori di potenza nello stabilimento')}'''
    pagina('trasformatori-speciali.html', 'Trasformatori speciali e di potenza fino a 132 kV | Newton Trasformatori', 'Formatori di neutro, trasformatori per forni, raddrizzatori e prove di isolamento, reattori: progettati su richiesta fino a 132 kV.', c)


# ------------------------------------------------------------------ applicazioni e progetti
def lavori():
    r = ''
    c = apertura(r, 'applicazioni.html', 'Dove lavorano adesso.', 'Cabine, treni, forni, impianti da sci, acquedotti. Un trasformatore Newton di solito non si vede. Si vede quello che fa.', 'v:citta', 'Una città illuminata di notte')
    A = [
        ('reti', 'v:pali', 'Linee ad alta tensione al tramonto', 'Reti elettriche', ('Trasformatori di distribuzione, formatori di neutro e bobine di Petersen per chi porta l’energia nelle case.', 'E-Distribuzione è nostra cliente da anni: ha omologato i nostri trasformatori in olio e in resina. Lavoriamo anche per Acea, Ireti, Edyna, Endesa ed Ellevio.'), 'In olio, in resina, speciali'),
        ('ferrovie', 'v:treno', 'Un treno sul viadotto', 'Ferrovie e tram', ('Nel 2008 abbiamo fornito 32 trasformatori per l’alta velocità Roma-Milano. Nel 2018 è toccato al tram 15 di Milano.', 'Con Rete Ferroviaria Italiana il lavoro continua, con un contratto di sei anni e sei tipi di macchina.'), 'Trazione, in olio, in resina'),
        ('rinnovabili', 'v:solare', 'Pannelli fotovoltaici dall’alto', 'Rinnovabili e accumulo', ('Pannelli e batterie lavorano a bassa tensione, la rete no. In mezzo serve un trasformatore, spesso con due secondari.', 'Li abbiamo forniti a Enel Green Power per impianti in Italia, Spagna, Grecia e Romania, e a un accumulo da circa 100 MWh.'), 'In resina a doppio secondario'),
        ('industria', 'v:saldatura', 'Saldatura in officina', 'Industria e forni', ('Acciaierie, vetrerie e cantieri navali chiedono correnti altissime e tensioni che cambiano a gradini.', 'Fino a 5.000 A per i forni e 25.000 A per i raddrizzatori.'), 'Speciali'),
        ('montagna', 'v:neve', 'Una pista da sci tra i boschi innevati', 'Montagna e neve', ('Cannoni e seggiovie si accendono tutti insieme, a quote dove il freddo mette alla prova ogni componente.', 'A Cortina ne lavorano cinque, da 1.250 a 1.600 kVA.'), 'In olio, in resina'),
        ('servizi', 'resina-operaio', 'Un tecnico tra due trasformatori in resina', 'Acqua, ospedali, servizi', ('Quando l’impianto non può fermarsi: l’acqua di Roma dal lago di Bracciano, le celle frigo dei vaccini a Pratica di Mare, il calore della centrale di Mirafiori Nord.',), 'In resina'),
    ]
    c += '<nav class="schede" aria-label="Settori">' + ''.join(f'<a href="#{x[0]}">{x[3]}</a>' for x in A) + '</nav>'
    for i, (id_, m, alt, t, p, tipo) in enumerate(A):
        c += fianco(r, m, alt, t, testi(*p, f'<b>{tipo}</b>'), i % 2 == 1, 'cielo' if i % 2 else '', id_)
    c += finale(r, 'v:scintille', 'Un saldatore al lavoro', 'Il tuo caso non c’è?', 'Raccontacelo: le macchine speciali nascono così.', 'Scrivi all’ufficio tecnico', 'contatti.html#offerta')
    pagina('applicazioni.html', 'Applicazioni: reti, ferrovie, rinnovabili, industria | Newton Trasformatori', 'Dove lavorano i trasformatori Newton: reti elettriche, ferrovie, fotovoltaico e accumulo, forni, impianti da sci, acquedotti.', c)

    c = apertura(r, 'progetti.html', 'Partono da Poggibonsi.', 'Dieci lavori, da Cortina al Medio Oriente.', 'potenza-camion', 'Un trasformatore di potenza imballato su un camion davanti allo stabilimento')
    P = [
        ('praga', 'v:sole', 'Il sole sull’orizzonte', '85 MVA', 'La fusione nucleare a Praga', ('COMPASS-U è un tokamak: confina il plasma con campi magnetici fortissimi, per pochi istanti. Servono correnti enormi, a impulsi.', 'In ordine nel 2020: due trasformatori a secco da 85 MVA e due da 53 MVA. I più grandi lavorano sette secondi ogni venticinque minuti.')),
        ('arabia', 'nucleo-camion', 'Il nucleo da 40 tonnellate legato sul rimorchio', '67 MVA', 'Una città lineare in Arabia Saudita', ('Il nucleo pesa 40 tonnellate. È partito nell’aprile 2024 su un rimorchio ribassato.', '<a class="link" href="news/nucleo-67-mva.html">Leggi la notizia</a>')),
        ('accumulo', 'v:bess', 'L’impianto di accumulo dal drone', '60 MVA', 'Accumulo a batterie da circa 100 MWh', ('Tredici trasformatori in resina a doppio secondario, collegati ai Tesla Megapack. Insieme superano i 60 MVA.', '<a class="link" href="news/bess-100-mwh.html">Leggi la notizia</a>')),
        ('iraq', 'v:deserto', 'Un altopiano arido dall’alto', '25 MVA', 'Tre impianti fotovoltaici in Iraq', ('Cinquantasei trasformatori per i siti Eni di Hammar, Zubair e Rafidiya, da 75 kVA a 25 MVA. Forniti nel 2013 attraverso IMESA.',)),
        ('libia', 'potenza-fila2', 'Trasformatori da 20 MVA in stabilimento', '20 MVA', 'Quattro macchine per la Libia', ('Costruite e collaudate a Poggibonsi, spedite nell’aprile 2024.',)),
        ('capo-verde', 'v:eolico', 'Colline aride con pale eoliche', '5.800 kVA', 'La centrale di Palmeira, Capo Verde', ('Quattro trasformatori per l’isola di Sal, con Bouygues Construction, nel 2018.',)),
        ('torino', 'resina-pronta', 'Un trasformatore in resina imballato', '2.500 kVA', 'Il calore di Torino', ('Due trasformatori in resina per l’accumulo di calore della centrale Iren di Mirafiori Nord, collegata al teleriscaldamento cittadino.',)),
        ('cortina', 'v:neve', 'Piste innevate dall’alto', '1.600 kVA', 'Le piste di Cortina', ('Cinque trasformatori da 1.250 a 1.600 kVA, tra il 2018 e il 2019, per l’innevamento delle piste e gli impianti di risalita del Monte Tofana.',)),
        ('svezia', 'resina-dettaglio', 'Dettaglio di un trasformatore in resina', '1.600 kVA', 'Ottantadue macchine per Stoccolma', ('Trasformatori in resina da 800, 1.000 e 1.600 kVA per il distributore svedese Ellevio, nel 2016. L’anno dopo, due da 20 MVA per Infratek.',)),
        ('milano', 'v:citta', 'Una città di notte', '1.300 kVA', 'Il tram 15 di Milano', ('Due trasformatori da trazione per il prolungamento della linea verso Rozzano, nel 2018.',)),
    ]
    P[8] = P[8][:4] + ('Ottantadue macchine per la Svezia',) + P[8][5:]
    id_, m, alt, n, t, p = P[0]
    c += f'<section class="volt b" id="{id_}">{media(r, m, alt)}<div><span class="n">{n}</span><h2>{t}</h2><div class="testo">{testi(*p)}</div></div></section><section class="sez"><div class="fab lavori">'
    for id_, m, alt, n, t, p in P[1:]:
        c += f'<article id="{id_}">{media(r, m, alt)}<span class="n">{n}</span><h2>{t}</h2>{testi(*p)}</article>'
    c += '</div></section>'
    c += '<section class="sez" id="clienti"><div class="capo"><h2>I clienti</h2><p class="grande">Alcune delle aziende che hanno installato trasformatori Newton.</p></div><div class="clienti">' + ''.join(f'<div><h3>{k}</h3><p>{v}</p></div>' for k, v in CLIENTI.items()) + '</div><p style="margin-top:40px;color:var(--tenue)">I filmati di paesaggi, treni e città sono immagini di repertorio.</p></section>'
    c += finale(r, 'potenza-camion', 'Un trasformatore di potenza sul camion', 'Il prossimo dove va?', 'Dicci dove deve lavorare e quanta potenza serve.', 'Richiedi un’offerta', 'contatti.html#offerta')
    pagina('progetti.html', 'Progetti e clienti | Newton Trasformatori', 'Dai tram di Milano alla fusione nucleare di Praga: i lavori e i clienti di Newton Trasformatori.', c)


# ------------------------------------------------------------------ azienda
def azienda():
    r = ''
    c = apertura(r, 'azienda.html', 'Sempre avanti, un traguardo alla volta.', 'Newton Trasformatori nasce nel 1982 a Poggibonsi, da un’idea dell’ingegner Guglielmo Montagnani.', 'sede', 'La sede di Newton Trasformatori a Poggibonsi')
    c += f'''<section class="sez"><div class="due"><h2>Un ingegnere, un prodotto solo, quarant’anni.</h2><div class="testo grande">{testi('Fin dal primo giorno l’azienda fa una cosa sola: progetta, produce e vende trasformatori elettrici. Quelli in olio, quelli in resina e quelli che nessuno ha ancora a catalogo.', 'Oggi siamo circa 120 persone e costruiamo circa 4.500 trasformatori all’anno. Il nostro presidente è ancora chi ha fondato l’azienda.')}</div></div>
<dl class="numeri"><div><dt>anno di fondazione</dt><dd class="n">1982</dd></div><div><dt>persone, circa</dt><dd class="n">120</dd></div><div><dt>metri quadri di superficie</dt><dd class="n">18.000</dd></div><div><dt>trasformatori all’anno, circa</dt><dd class="n">4.500</dd></div></dl></section>'''
    c += fianco(r, 'potenza-fila2', 'Trasformatori di potenza pronti alla spedizione', '«Alzavano ulteriormente l’asticella.»', testi('«Ci siamo sempre posti dei traguardi raggiungibili e, una volta raggiunti, non ci siamo mai fermati, ponendocene altri altrettanto raggiungibili ma che alzavano ulteriormente l’asticella.»', 'Così il fondatore racconta la crescita all’Osservatorio sul Merito, nel 2025. L’asticella di oggi sono l’alta tensione e le grandi potenze.'), cl='scuro')
    c += f'''<section class="sez"><div class="capo"><h2>Quello in cui crediamo</h2><p class="grande">Un mondo sano, pulito, verde e confortevole da lasciare ai nostri figli. Tutti, senza distinzioni.</p></div>{righe([('Onestà', 'Correttezza e onestà intellettuale, dentro e fuori dall’azienda.'), ('Ascolto', 'Prima di calcolare una macchina bisogna capire a cosa serve.'), ('Competenza', 'Tecnica, qualità e rispetto delle norme.'), ('Parola data', 'I termini del contratto si rispettano.'), ('Ricerca', 'Prodotti nuovi e consumi più bassi, anno dopo anno.'), ('Tempi brevi', 'Flessibilità, risposte rapide e un giusto rapporto tra qualità e prezzo.')])}</section>
<section class="sez cielo"><div class="capo"><h2>Le tappe</h2><p><a class="link" href="news.html">Tutte le news</a></p></div>{righe([('1982', 'Guglielmo Montagnani fonda Newton Trasformatori.'), ('2008', '32 trasformatori per l’alta velocità Roma-Milano.'), ('2013', 'Arrivano gli impianti in Iraq e il mercato del Nord Europa.'), ('2017', '54 formatori di neutro per le cabine primarie di Enel Distribuzione.'), ('2020', 'In ordine quattro macchine per la fusione nucleare a Praga.'), ('2023', 'Prima dichiarazione ambientale EPD, sul 400 kVA in olio.'), ('2024', 'Il nucleo da 40 tonnellate e i 20 MVA per la Libia.'), ('2025', 'La stampa racconta il contratto di sei anni con Rete Ferroviaria Italiana.')])}</section>
<section class="griglia">{img(r, 'reception', 'L’ingresso della sede')}{img(r, 'riunioni', 'La sala riunioni')}{img(r, 'piazzale', 'Il piazzale dello stabilimento')}</section>'''
    c += chiama(r, 'Vieni a vederli nascere: segui un trasformatore dal lamierino al collaudo.', 'Come li costruiamo', 'produzione.html')
    pagina('azienda.html', 'Azienda | Newton Trasformatori, Poggibonsi dal 1982', 'Storia, numeri e valori di Newton Trasformatori, fondata a Poggibonsi nel 1982 da Guglielmo Montagnani.', c)

    c = apertura(r, 'produzione.html', 'Segui un trasformatore.', 'Ferro, conduttore, isolante, acciaio. Entrano separati e escono come una macchina sola, collaudata.', 'autoclave', 'Tre parti attive dentro l’autoclave illuminata')
    c += fianco(r, 'nucleo', 'La linea che lavora il lamierino magnetico', 'Il nucleo', testi('Tutto comincia dal lamierino magnetico, sottile e isolato. Lo tagliamo e lo componiamo strato su strato: più il ferro è curato, meno energia si perde a vuoto.'))
    c += fianco(r, 'avvolgitrice', 'L’avvolgitrice con le bobine finite', 'Gli avvolgimenti', testi('Le bobine nascono sulle avvolgitrici, spira dopo spira, con l’isolante tra uno strato e l’altro. Il numero di spire decide la tensione che uscirà.'), True, 'cielo')
    c += fianco(r, 'v:scintille', 'Saldatura di una cassa', 'La cassa', testi('Abbiamo una carpenteria nostra. Taglio, saldatura e verniciatura di casse e strutture si fanno in casa, con personale specializzato.'), cl='scuro')
    c += f'<section class="griglia">{img(r, "carpenteria-13", "Un operaio controlla una cassa in cabina di verniciatura")}{img(r, "carpenteria-15", "Una cassa di grandi dimensioni in carpenteria")}{img(r, "carpenteria-20", "Una cassa nella vasca di trattamento")}{img(r, "carpenteria-04", "Saldatura di una struttura")}{img(r, "carpenteria-12", "Una sezione cilindrica in acciaio")}{img(r, "carpenteria-21", "Una cassa appesa alla linea di verniciatura")}</section>'
    c += fianco(r, 'officina', 'La linea di montaggio in officina', 'Il montaggio', testi('Nucleo e avvolgimenti si incontrano in officina e diventano la parte attiva. Seguono collegamenti, essiccazione e, per le macchine in olio, il riempimento.'), True)
    c += fianco(r, 'sala-prove', 'I banchi di comando della sala prove', 'Il collaudo', testi('Ogni trasformatore passa dalla sala prove prima di uscire. Per le prove speciali ci rivolgiamo a CESI, KEMA ed Elektra.', '<a class="link" href="certificazioni.html">Le certificazioni</a>'), cl='cielo')
    c += f'<section class="larga">{fig(r, "olio-camion", "Trasformatori in olio caricati su un camion", "L’ultimo passo: il carico.")}</section>' + chiama(r, 'Hai un ordine in corso? Chiedi a che punto è.', 'orderstatus@newtontrasformatori.it', 'contatti.html#assistenza')
    pagina('produzione.html', 'Come costruiamo un trasformatore | Newton Trasformatori', 'Nucleo, avvolgimenti, carpenteria, montaggio e collaudo: il ciclo di produzione nello stabilimento Newton di Poggibonsi.', c)

    c = apertura(r, 'sociale.html', 'Un giro in moto può cambiare una giornata.', 'Da anni sosteniamo la mototerapia: ragazze e ragazzi con disabilità in sella, insieme a piloti professionisti.', 'v:moto', 'Un motociclista con il casco parte in controluce')
    c += f'''<section class="sez"><div class="due"><h2>Con Gianluca Nannelli e Vanni Oddera.</h2><div class="testo grande">{testi('La Nannelli Riders Academy porta i ragazzi in pista e la moto anche dove non te l’aspetti. Nel 2018 è entrata all’ospedale Regina Margherita di Torino.', 'Nel febbraio 2025 abbiamo contribuito a «Tutti in pista», una giornata sulle moto aperta a tutti.')}</div></div></section>
<section class="sez cielo"><div class="due"><h2>Cinque squadre a Casole d’Elsa</h2><div class="testo grande">{testi('Lo sport si fa vicino a casa. Sosteniamo cinque squadre di calcio di Casole d’Elsa, il paese dove molti di noi vivono o hanno vissuto.')}</div></div></section>'''.replace(', il paese dove molti di noi vivono o hanno vissuto', '')
    pagina('sociale.html', 'Newton per il sociale | Newton Trasformatori', 'La mototerapia con la Nannelli Riders Academy e lo sport a Casole d’Elsa.', c)


# ------------------------------------------------------------------ garanzie
def garanzie():
    r = ''
    c = apertura(r, 'certificazioni.html', 'Provato da noi. Verificato da altri.', 'Omologazioni E-Distribuzione, sistemi di gestione certificati SGS, dichiarazioni ambientali registrate.')
    c += f'''<section class="larga">{img(r, 'finiti', 'Trasformatori finiti in attesa di spedizione')}</section>
<section class="sez" id="prodotto"><div class="due"><div><h2>Sul prodotto</h2><p class="grande">Sono omologati da E-Distribuzione i nostri trasformatori in olio, quelli in resina e i formatori di neutro.</p></div><div class="testo"><h3 style="margin-top:0">Omologazioni E-Distribuzione</h3>{doc([('Trasformatori in olio, matricole 113611, 113622, 113638', '2023/01/LETTERA-OMOLOGAZIONE-ECO-OL-matricola-113611-113622-113638.pdf'), ('Trasformatori in olio, più matricole', '2023/01/LETTERA-OMOLOGAZIONE-ECO-OL-pluri-matricola.pdf'), ('Trasformatore in resina', '2023/01/LETTERA-OMOLOGAZIONE-ECO-RES-matricola-11336.pdf'), ('Formatore di neutro TFN', '2023/01/LETTERA-OMOLOGAZIONE-TFN-matricola-119070.pdf')])}
<h3>Dichiarazioni ambientali di prodotto</h3>{doc([('EPD, trasformatore 400 kVA', '2024/01/EPD_400KVA_110082_2023-03-03.pdf'), ('EPD, formatore di neutro TFN', '2024/01/EPD_TFN_EPDITALY0586_def.pdf'), ('Impronta di carbonio, bobina di Petersen', '2024/01/CFP-PETERSEN.pdf')])}</div></div></section>
<section class="sez cielo" id="sistema"><div class="due"><div><h2>Sul modo di lavorare</h2><p class="grande">Per il certificato in vigore scrivi a <a class="link" href="mailto:info@newtontrasformatori.it">info@newtontrasformatori.it</a>.</p></div>{doc([('ISO 9001:2015, qualità', '2025/04/SGS_ISO-9001_2015_ITCE_000588_IT.pdf'), ('ISO 14001:2015, ambiente', '2024/01/SGS-ISO-14001-2015-it-scad-10_06_2024.pdf'), ('ISO 45001, salute e sicurezza sul lavoro', '2024/01/SGS-ISO-45001-it-scad_16_10_2026.pdf'), ('Qualificazione Enel, trasformatori in olio', '2023/01/ENEL-certificato-qualificazione-OLIO.pdf'), ('Qualificazione Enel, trasformatori in resina', '2023/01/ENEL-certificato-qualificazione-RESINA.pdf')])}</div></section>'''
    c += fianco(r, 'sala-prove', 'La sala prove', 'E in sala prove', testi('Le prove di accettazione si fanno in stabilimento, macchina per macchina. Le prove speciali passano dai laboratori CESI, KEMA ed Elektra.'), cl='scuro')
    pagina('certificazioni.html', 'Certificazioni e omologazioni | Newton Trasformatori', 'Omologazioni E-Distribuzione, certificati di sistema SGS e dichiarazioni EPD dei trasformatori Newton.', c)

    c = apertura(r, 'sostenibilita.html', 'Quanto pesa un trasformatore sul clima?', 'Lo abbiamo misurato. Adesso lavoriamo per abbassare il numero.', 'v:eolico', 'Pale eoliche sulle colline')
    c += f'''<section class="sez"><div class="due"><div><h2>Da 7.214 a meno di 4.125.</h2><div class="testo">{testi('Il conto comprende l’estrazione delle materie prime, il trasporto e la produzione. Si ferma quando la macchina esce dal cancello.', 'La dichiarazione è convalidata da SGS Italia e registrata da EPDItaly con il numero 427.')}</div></div>{CO2}</div></section>'''
    c += fianco(r, 'v:solare', 'Pannelli fotovoltaici', 'Le perdite contano più di tutto.', testi('Un trasformatore resta acceso giorno e notte per decenni. Ogni watt perso a vuoto si moltiplica per tutte quelle ore.', 'Per questo la serie A0-10AK abbassa le perdite ai limiti del Regolamento europeo 1783/2019. Un 400 kVA in olio ne perde 387 a vuoto.', 'In stabilimento produciamo energia anche con il nostro impianto fotovoltaico.'), cl='cielo')
    c += f'''<section class="sez"><div class="due"><div><h2>I documenti</h2><p class="grande">Impronte di carbonio secondo ISO 14067 e dichiarazioni EPD.</p></div>{doc([(f'Impronta di carbonio, {k} kVA', f'2024/01/IT21.411308.{i}_NEWTON-TRASFORMATORI-SPA_{"-" if k == 400 else ""}{k}kVA' + '_rev2.pdf') for i, k in enumerate((100, 160, 250, 400, 630), 1)] + [('Impronta di carbonio, bobina di Petersen', '2024/01/CFP-PETERSEN.pdf'), ('EPD 400 kVA', '2024/01/EPD_400KVA_110082_2023-03-03.pdf'), ('EPD formatore di neutro', '2024/01/EPD_TFN_EPDITALY0586_def.pdf'), ('Politica ambientale 2025', '2025/04/POLITICA-AMBIENTALE-2025.pdf')])}</div></section>'''
    pagina('sostenibilita.html', 'Sostenibilità, EPD e impronta di carbonio | Newton Trasformatori', 'L’impronta di CO₂ del trasformatore da 400 kVA, l’obiettivo Super Green e i documenti EPD di Newton Trasformatori.', c)

    c = apertura(r, 'documenti.html', 'Schede, manuali, garanzia.', 'Tutto quello che serve prima e dopo l’acquisto.')
    c += f'''<section class="sez" id="schede"><div class="due"><h2>Schede tecniche</h2><div class="testo"><h3 style="margin-top:0">In olio</h3>{doc([('Caratteristiche generali', '2023/01/01-Caratteristiche-Trasformatori-Olio-ED2022-R1.pdf'), ('Serie PNPN', '2023/01/02-Olio-PNPN-ED2022-R1.pdf'), ('Serie A0-10AK', '2023/01/03-Olio-A0-10AK-ED2022-R3.pdf'), ('Accessori', '2023/01/04-Accessori-Olio-ED2022-R1.pdf')])}<h3>In resina</h3>{doc([('Caratteristiche generali', '2023/01/05-Caratteristiche-Trasformatori-Resina-ED2022-R1.pdf'), ('Serie PNPN', '2023/01/06-Resina-PNPN-ED2022-R1.pdf'), ('Serie A0-10AK, 17,5 kV', '2023/01/07-Resina-A0-10AK-17-ED2022-R3.pdf'), ('Serie A0-10AK, 24 kV', '2023/01/08-Resina-A0-10AK-ED2022-R3.pdf'), ('Accessori', '2023/01/08-Accessori-Resina-ED2022-R1.pdf'), ('Box di protezione', '2023/01/2022-Box-R1.pdf')])}<h3>Speciali</h3>{doc([('Componenti speciali', '2023/01/Componenti-Speciali.pdf')])}</div></div></section>
<section class="sez cielo" id="manuali"><div class="due"><h2>Manuali e garanzia</h2>{doc([('Uso e manutenzione, italiano', '2023/01/it_libretto.pdf'), ('Uso e manutenzione, tedesco', '2023/01/de_libretto.pdf'), ('Uso e manutenzione, francese', '2023/01/fr_libretto.pdf'), ('Uso e manutenzione, spagnolo', '2023/01/es_libretto.pdf'), ('Condizioni generali di garanzia', '2023/01/Condizioni_Generali_garanzia.pdf')])}</div></section>
<section class="sez" id="politiche"><div class="due"><div><h2>Politiche e codice etico</h2><p class="grande">Il codice etico fissa gli impegni verso dipendenti, clienti, azionisti, fornitori e ambiente.</p></div>{doc([('Codice etico, inglese', '2024/05/codice-etico-pg-01-E0-rev2-en.pdf'), ('Politica per la qualità 2025', '2025/04/NEWTON-Politica-per-la-qualita-2025.pdf'), ('Politica ambientale 2025', '2025/04/POLITICA-AMBIENTALE-2025.pdf'), ('Politica della sicurezza 2025', '2025/04/Politica-della-sicurezza-2025.pdf')])}</div></section>'''
    pagina('documenti.html', 'Schede tecniche, manuali e garanzia | Newton Trasformatori', 'Schede tecniche, manuali d’uso, condizioni di garanzia, politiche aziendali e codice etico.', c)


# ------------------------------------------------------------------ news e contatti
def servizio():
    r = ''
    c = apertura(r, 'news.html', 'News', 'Cantieri, spedizioni, fiere e qualche soddisfazione.')
    c += f'<section class="sez">{notizie(r)}</section><section class="sez cielo"><div class="capo"><h2>Archivio</h2><p class="grande">Forniture e contratti dal 2008 al 2020.</p></div>{righe(ARCHIVIO, "tre")}</section>'
    pagina('news.html', 'News | Newton Trasformatori', 'Forniture, fiere e notizie di Newton Trasformatori.', c)
    for i, (s, d, t, m, alt, p) in enumerate(NEWS):
        q = '../'
        n = NEWS[(i + 1) % len(NEWS)]
        ritratto = s == 'bruxelles'
        corpo = f'<p style="color:var(--tenue)">{d}</p>' + testi(*p)
        c = apertura(q, 'articolo', t, '', None if ritratto else m, alt)
        if ritratto: c += f'<section class="sez"><div class="due"><div class="testo grande">{corpo}</div><div class="griglia ritratti" style="grid-template-columns:1fr 1fr">{img(q, "bruxelles", alt)}{img(q, "bruxelles-newton", "Newton Trasformatori all’evento di Bruxelles")}</div></div></section>'
        else: c += f'<section class="sez"><div class="testo grande">{corpo}</div></section>'
        if s == 'nucleo-67-mva': c += f'<section class="griglia">{img(q, "nucleo-sospeso", "Il nucleo sollevato dal carroponte")}{img(q, "nucleo-parte", "Il nucleo in partenza sul rimorchio")}{img(q, "nucleo-camion", "Il nucleo legato sul rimorchio")}</section>'
        if s == 'libia-20-mva': c += f'<section class="larga">{img(q, "potenza-camion", "Uno dei trasformatori imballato sul camion")}</section>'
        c += chiama(q, n[2], 'La prossima notizia', f'news/{n[0]}.html')
        pagina(f'news/{s}.html', f'{t} | Newton Trasformatori', re.sub('<[^>]+>', '', p[0])[:155], c)

    c = apertura(r, 'contatti.html', 'Parla con chi li costruisce.', 'Via dei Gelsi 15, zona industriale Pian dei Peschi, 53036 Poggibonsi (Siena).', extra='<a class="bt" href="tel:+390577979681">0577 979681</a><a class="bt v" href="mailto:info@newtontrasformatori.it">info@newtontrasformatori.it</a>')
    campo = lambda n, et, t='text', x='', cl='': f'<label{f" class={cl}" if cl else ""}>{et}<input type="{t}" name="{n}" data-n="{et}" {x}></label>'
    c += f'''<section class="sez" id="offerta"><div class="due"><div><h2>Richiedi un’offerta</h2><p class="grande">Con questi dati l’ufficio tecnico può risponderti subito nel merito. Quelli che non hai, lasciali in bianco.</p></div>
<form class="off" id="offerta-modulo">{campo('nome', 'Nome e cognome', x='required autocomplete="name"')}{campo('azienda', 'Azienda', x='autocomplete="organization"')}{campo('email', 'Email', 'email', 'required autocomplete="email"')}{campo('telefono', 'Telefono', 'tel', 'autocomplete="tel"')}
<label>Tipo<select name="tipo" data-n="Tipo"><option value="">Non so ancora</option><option>In olio</option><option>In resina</option><option>Speciale</option></select></label>{campo('kva', 'Potenza in kVA', 'number', 'min="1" inputmode="numeric"')}{campo('tensioni', 'Tensioni, primaria e secondaria', x='placeholder="20.000 / 400 V"')}{campo('pezzi', 'Quantità', 'number', 'min="1" inputmode="numeric"')}
<label class="tutta">Dove lavorerà<textarea name="note" data-n="Dove lavorerà" rows="4"></textarea></label><button class="bt">Prepara l’email</button><p class="tutta">Si apre il tuo programma di posta con la richiesta già scritta. Controllala e inviala tu: il sito non conserva nessun dato.</p></form></div></section>
<section class="sez cielo" id="assistenza"><div class="due"><h2>L’indirizzo giusto</h2>{righe([('Informazioni', '<a href="mailto:info@newtontrasformatori.it">info@newtontrasformatori.it</a>'), ('Stato di un ordine', '<a href="mailto:orderstatus@newtontrasformatori.it">orderstatus@newtontrasformatori.it</a>'), ('Spedizioni', '<a href="mailto:logistic@newtontrasformatori.it">logistic@newtontrasformatori.it</a>'), ('Assistenza', '<a href="mailto:service@newtontrasformatori.it">service@newtontrasformatori.it</a>')])}</div></section>
<section class="larga">{img(r, 'sede', 'La sede di Newton Trasformatori')}</section>'''
    c += chiama(r, 'Siamo a Pian dei Peschi, la zona industriale di Poggibonsi.', 'Apri in Google Maps', 'MAPPA').replace(f'{r}MAPPA', 'https://www.google.com/maps/search/?api=1&amp;query=Newton+Trasformatori+Via+dei+Gelsi+15+Poggibonsi')
    c = c.replace('id="offerta-modulo"', 'id="modulo"')
    pagina('contatti.html', 'Contatti e richiesta di offerta | Newton Trasformatori', 'Telefono 0577 979681, info@newtontrasformatori.it. Richiedi un’offerta per il tuo trasformatore.', c)

    c = apertura(r, 'segnalazioni.html', 'Segnalazioni di illecito', 'Un canale riservato, previsto dal decreto legislativo 24 del 10 marzo 2023.', extra='<a class="bt" href="https://www.newtontrasformatori.it/segnalazioni/">Istruzioni e canale di segnalazione</a>')
    c += f'''<section class="sez"><div class="due"><h2>Chi segnala è protetto.</h2><div class="testo grande">{testi('Il decreto attua la direttiva europea 2019/1937 e tutela le persone che segnalano violazioni di cui sono venute a conoscenza sul lavoro.', 'Il canale è gestito su una piattaforma esterna.')}</div></div></section>'''
    pagina('segnalazioni.html', 'Segnalazioni di illecito | Newton Trasformatori', 'Il canale riservato per le segnalazioni di illecito di Newton Trasformatori.', c)


if __name__ == '__main__':
    for f in ('css', 'js'): shutil.copy(os.path.join(QUI, 'newton.' + f), os.path.join(OUT, {'css': 'stile.css', 'js': 'sito.js'}[f]))
    home(); prodotti(); lavori(); azienda(); garanzie(); servizio()
    print(len(PAGINE), 'pagine')
