"""Artexport, Poggibonsi: sito istituzionale completo.  Uso, dalla radice del repository: python3 _generatore/completi/artexport.py
Le immagini si rifanno con artexport_media.py. Scelte, fonti e cose da confermare: artexport.md."""
import html, json, os, re, shutil, sys, unicodedata
from urllib.parse import quote

from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
from artexport_dati import E1, FILTRO_FIN, FIN, GAMME, NEWS, P, STORIA, ULTIMI

OUT = os.path.join(QUI, '..', '..', 'artexport')
OGGI = 'https://www.artexport.it/'      # sito attuale: ci restano PDF, privacy, versioni in altre lingue
ISTR = json.load(open(os.path.join(QUI, 'artexport_istruzioni.json'), encoding='utf-8'))
e = lambda s: html.escape(str(s), quote=True)
FATTE = []

SEGNI = '''<div class="segni" aria-hidden="true"><svg viewBox="0 0 34 34" fill="currentColor"><path d="M9 2 2 12h4.500v14h5V12H16zM25 2l-7 10h4.500v14h5V12H32zM2 29h30v3H2z"/></svg><svg viewBox="0 0 34 34" fill="currentColor"><path d="M8 2h18c1 9-2 15-7.300 16.500V28H25v4H9v-4h6.300v-9.500C10 17 7 11 8 2z"/></svg><svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="3"><path d="M17 5v22c0 5-7 5-7 0" /><path d="M2 17C4 7 11 5 17 5s13 2 15 12z" fill="currentColor"/></svg></div>'''
SCATOLA = '<svg viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="2.200" aria-hidden="true"><path d="M3 10 17 3l14 7v15l-14 7-14-7zM3 10l14 7 14-7M17 17v15M10 6.500l14 7v5"/></svg>'

MENU = [
    ('Prodotti', [('prodotti.html', 'Tutti i prodotti')] + [(f'gamme/{g[0]}.html', g[1]) for g in GAMME]),
    ('Azienda', [('azienda.html', 'Chi siamo'), ('storia.html', 'La nostra storia'), ('produzione.html', 'La produzione'), ('sostenibilita.html', 'Ambiente'), ('qualita.html', 'Qualità ISO 9001'), ('news.html', 'Notizie')]),
    ('Rivenditori', [('rivenditori.html', 'Lavorare con noi'), ('cataloghi.html', 'Cataloghi e listini'), ('rivenditori.html#pcon', 'Progettare con pCon'), ('consegne.html', 'Ricevere la merce'), ('condizioni.html', 'Condizioni di vendita')]),
    ('Assistenza', [('supporto.html', 'Istruzioni di montaggio'), ('supporto.html#video', 'Video'), ('supporto.html#domande', 'Domande frequenti'), ('supporto.html#avvertenze', 'Avvertenze di sicurezza'), ('contatti.html', 'Contatti')]),
]


def foto(src, alt, classe='', subito=False):
    """Immagine con misure reali, percorso relativo alla cartella del sito."""
    w, h = Image.open(os.path.join(OUT, src)).size
    return f'<img src="RAD{src}" alt="{e(alt)}" width="{w}" height="{h}"{" class=" + chr(34) + classe + chr(34) if classe else ""}{" fetchpriority=high" if subito else " loading=lazy"} decoding="async">'


def film(k, descr, poster=None):
    return f'<video src="RADvideo/{k}.mp4" poster="RADvideo/{poster or k}.webp" muted loop playsinline preload="none" data-auto aria-label="{e(descr)}"></video>'


def sfoto(k):
    return f'prodotti/foto/{k.replace("/", "_").replace(".png", "")}.webp'


def intera(src):
    """Le foto scontornate su bianco si mostrano intere, non tagliate."""
    i = Image.open(os.path.join(OUT, src)).convert('L')
    w, h = i.size
    punti = [(3, 3), (w - 4, 3), (3, h // 3), (w - 4, h // 3), (w // 2, 3)]
    return sum(i.getpixel(p) > 243 for p in punti) >= 4


def pagina(file, titolo, descr, corpo, qui=''):
    rad = '../' * file.count('/')
    voce = lambda u, n: f'<a href="RAD{u}"{" aria-current=page" if u == file else ""}>{e(n)}</a>'
    gruppi = ''.join(f'<div><h2>{e(t)}</h2>{"".join(voce(u, n) for u, n in v)}</div>' for t, v in MENU)
    diretti = ''.join(f'<a href="RAD{u}"{" aria-current=page" if qui == u or file == u else ""}>{n}</a>' for u, n in [('prodotti.html', 'Prodotti'), ('azienda.html', 'Azienda'), ('rivenditori.html', 'Rivenditori'), ('cataloghi.html', 'Cataloghi'), ('supporto.html', 'Assistenza'), ('contatti.html', 'Contatti')])
    t = f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descr)}">
<meta property="og:title" content="{e(titolo)}">
<meta property="og:description" content="{e(descr)}">
<meta property="og:image" content="https://andreagalanti91.github.io/stack-tecnici-2/artexport/foto/aurea-finestre.webp">
<link rel="icon" href="RADmedia/icona.svg" type="image/svg+xml">
<link rel="preload" href="RADfont/monasans.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
<script src="RAD../shared/js/moto.js"></script>
<script src="RADsito.js?v={VER}" defer></script>
</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
<header class="testa"><a href="RADindex.html" aria-label="Artexport, pagina iniziale"><img src="RADmedia/logo.svg" alt="Artexport" width="158" height="33"></a>
<nav class="diretti" aria-label="Principale">{diretti}</nav>
<button class="apri" type="button" aria-expanded="false" aria-controls="tutto">Menu</button></header>
<nav class="tutto cart" id="tutto" aria-label="Tutte le pagine" hidden><div class="g">{gruppi}</div>
<p class="lingue"><a href="{OGGI}eng/index.php" hreflang="en">English</a><a href="{OGGI}fra/index.php" hreflang="fr">Français</a></p></nav>
<main id="contenuto">
{corpo}
</main>
<footer class="piede cart taglio"><div class="dentro">
<p class="grande">Scrivici, rispondiamo dal lunedì al venerdì.</p>
<a class="grosso" href="mailto:info@artexport.it">info@artexport.it</a>
<div class="g">
<div><img src="RADmedia/logo.svg" alt="Artexport" width="200" height="42"><p>Artexport S.r.l.<br>P.IVA 00370230526</p></div>
<div><b>Sede e magazzino</b><br>Via Campania 1/6<br>53036 Poggibonsi (SI)<a href="tel:+390577935281">0577 935281</a>Lun-Ven 8-12, 13-17</div>
<div><a href="RADprodotti.html">Prodotti</a><a href="RADazienda.html">Azienda</a><a href="RADrivenditori.html">Rivenditori</a><a href="RADcataloghi.html">Cataloghi e listini</a><a href="RADnews.html">Notizie</a></div>
<div><a href="RADsupporto.html">Istruzioni di montaggio</a><a href="RADconsegne.html">Ricevere la merce</a><a href="RADcondizioni.html">Condizioni di vendita</a><a href="{PRIVACY}">Privacy</a><a href="{COOKIE}">Cookie</a></div>
</div>
<small>Proposta di nuovo sito. I documenti PDF e le versioni in inglese e francese sono quelli del sito attuale.</small>
</div></footer>
</body>
</html>
'''
    t = t.replace('RAD', rad)
    dst = os.path.join(OUT, file)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write(t)
    FATTE.append(file)


def capo(titolo, testo, media, briciole='', altro=''):
    b = f'<p class="briciole">{briciole}</p>' if briciole else ''
    return f'''<section class="capo"><div class="immagine">{media}</div>
<div class="cart taglio"><div class="fronte"><div>{b}<h1>{titolo}</h1></div><div><p class="grande">{testo}</p>{altro}</div></div></div></section>'''


def par(*righe):
    return ''.join(f'<p>{r}</p>' for r in righe)


def bt(u, t, v=False):
    return f'<a class="bt{" v" if v else ""}" href="{u if ":" in u else "RAD" + u}">{t}</a>'


def scheda_lista(p):
    src = sfoto(p['foto'][0])
    cerca = unicodedata.normalize('NFD', ' '.join([p['nome'], p['slug'], p['riga'], NOMI[p['gamma']], ' '.join(p['piani']), p['listino']]).lower())
    cerca = re.sub('[\u0300-\u036f]', '', cerca)
    fin = '|'.join('Bianco' if f == 'Bianco cera' else f for f in p['piani'])
    n = f'<span class="n">{e(p["novita"])}</span>' if p['novita'] else ''
    return f'<li data-k="{e(cerca)}" data-g="{p["gamma"]}" data-f="{e(fin)}"><a href="RADprodotti/{p["slug"]}.html"><div class="q{" intera" if intera(src) else ""}">{foto(src, p["nome"])}{n}</div><b>{e(p["nome"])}</b><small>{e(p["riga"])}</small></a></li>'


def gfoto(k): return sfoto(k[2:]) if k.startswith('p:') else f'foto/{k}.webp'
def pdf_listino(p): return f'{OGGI}listino/{p["listino"]}-set2026.pdf' if p['listino'] else ''
def pdf_brochure(p): return f'{OGGI}brochure/{p["brochure"]}.pdf' if p['brochure'] else ''


def carta_news(n):
    slug, data, tit, f = n[:4]
    src = sfoto(f[2:]) if f.startswith('p:') else f'foto/{f}.webp'
    return f'<li><a href="RADnews/{slug}.html">{foto(src, "")}<small>{data}</small><h3>{e(tit)}</h3></a></li>'


NOMI = {g[0]: g[1] for g in GAMME}
CSS = open(os.path.join(QUI, 'artexport.css'), encoding='utf-8').read()
CSS = re.sub(r'/\*.*?\*/', '', CSS, flags=re.S).replace('\n', '')
JS = open(os.path.join(QUI, 'artexport.js'), encoding='utf-8').read()
VER = len(JS)
PRIVACY = OGGI + 'privacy-policy.php'
COOKIE = OGGI + 'cookie-policy.php'


# ------------------------------------------------------------ pagina iniziale
def home():
    passi = [(0, 'Arriva su un bancale.', 'Una scrivania Bridge parte da Poggibonsi così: piatta, reggiata, una sull’altra.'),
             (10, 'Le gambe sono qui dentro.', 'Nella stessa scatola ci sono la ferramenta e le istruzioni.'),
             (29, 'Due gambe, in metallo da 50 mm.', 'Escono già pronte. Si mettono in piedi, una di fronte all’altra.'),
             (43, 'Una trave le tiene insieme.', 'Si avvita da una gamba all’altra e la struttura è fatta.'),
             (59, 'Poi si appoggia il piano.', 'Ha uno spessore di 25 mm e il passacavi è già al suo posto.'),
             (75, 'Ed ecco la scrivania.', 'Il giorno che l’ufficio cambia sede, si smonta e torna nella scatola.')]
    vol = [('Aurea, 180 × 90 cm', 1.20, .20, '2', '90 kg'), ('Bridge, 160 × 80 cm', .95, .17, '3', '35,6 kg'), ('Presto, 120 × 80 cm', .69, .09, '2', '36,5 kg'), ('Armadio 2898 basso con ante', .35, .10, '2', '46,8 kg')]
    n2 = lambda x: f'{x:.2f}'.replace('.', ',')
    righe = ''.join(f'<tr><td>{a}</td><td><div class="barra" aria-hidden="true"><i style="--p:{b / 1.2 * 100:.0f}"></i><i style="--p:{c / 1.2 * 100:.0f}"></i></div></td><td>{n2(b)} m³</td><td>{n2(c)} m³</td><td>{d}</td><td>{k}</td></tr>' for a, b, c, d, k in vol)
    gamme = ''.join(f'<a href="RADgamme/{s}.html">{foto(gfoto(f), "")}<span><b>{e(n)}</b><small>{e(r)}</small></span></a>' for s, n, r, _, f, v in GAMME)
    legni = ''.join(f'<a href="RADprodotti.html?finitura={quote(q)}">{foto(sfoto(k), "Parete di armadi 2898 in " + q.lower())}<span>{q}</span></a>' for k, q in [('archiv/2898_antracite_01', 'Antracite'), ('archiv/2898_rovere_21', 'Rovere chiaro'), ('archiv/2898_bianco_21', 'Bianco')])
    arch = ''.join(f'<figure>{foto(f"foto/storia-{k}.webp", d)}<figcaption>{d}</figcaption></figure>' for k, d in [('murano_1', 'Carrello TV, anni 70'), ('mobile-hifi-h720_1', 'Mobile Hi-Fi, anni 80'), ('mobile-pc-cd64_1', 'Mobile per computer, fine anni 80'), ('mobile-tv-stage', 'Mobile TV, anni 90'), ('s300_w', 'Direzionale S-300, verso il 2000')])
    corpo = f'''<section class="scatola"><div class="film"><video id="apertura" poster="RADvideo/hero.webp" muted loop playsinline preload="metadata" data-auto aria-label="Un ufficio vuoto, un corriere con le scatole, due persone che portano un tavolo, l’ufficio arredato"><source src="RADvideo/hero-m.mp4" type="video/mp4" media="(max-width:760px)"><source src="RADvideo/hero.mp4" type="video/mp4"></video></div>
<div class="cart taglio"><div class="fronte"><h1>Dentro la scatola <br>c’è un ufficio.</h1><div>{SEGNI}<p class="grande">Mobili per ufficio progettati e fatti in Toscana. Smontati dal 1959, così viaggiano meglio.</p><div class="azioni">{bt("prodotti.html", "Guarda i prodotti")}{bt("rivenditori.html", "Sei un rivenditore?", 1)}</div></div></div></div></section>

<section class="monta" id="monta" data-n="80" data-dir="RADmontaggio/" aria-label="Come si monta una scrivania Bridge"><div class="fermo"><ol>{"".join(f'<li data-da="{a}"><h3>{t}</h3><p>{x}</p></li>' for a, t, x in passi)}</ol><canvas width="1120" height="630" role="img" aria-label="Una scrivania Bridge esce dalla scatola e si monta"></canvas></div></section>

<section class="sez cart taglio" style="padding-top:0"><div class="testata" style="padding-top:var(--v)"><h2>In magazzino una scrivania occupa fino a sette volte meno.</h2><p class="grande">Da montata è soprattutto aria. Nella scatola restano legno e metallo: meno spazio sugli scaffali e sul camion.</p></div>
<div class="scorri" tabindex="0" role="region" aria-label="Volumi dei prodotti"><table class="volumi"><thead><tr><th>Prodotto</th><th>Confronto</th><th>Montato</th><th style="color:#8d0321">In scatola</th><th>Scatole</th><th>Peso</th></tr></thead><tbody>{righe}</tbody></table></div>
<p style="margin-top:18px">Colli, pesi e volumi dai listini di settembre 2026. Il volume da montato è larghezza per profondità per altezza.</p></section>

<section class="aurea rosso"><div><div><p class="grande">Novità 2026</p><h2>Aurea</h2></div><div><p class="grande">Linea direzionale con piani da 38 mm, in rovere canadese o frassino toscano. Sotto, fianchi in legno o telaio in metallo antracite.</p><div class="azioni">{bt("prodotti/aurea.html", "Scopri Aurea")}</div></div></div>{foto("foto/aurea-finestre.webp", "Due scrivanie Aurea in un ufficio con grandi finestre")}</section>

<section><div class="sez" style="padding-bottom:clamp(30px,4vw,60px)"><div class="testata" style="margin:0"><h2>Tutto l’ufficio, dal bancone d’ingresso alla sala riunioni.</h2><div><p class="grande">{len(P)} linee e modelli in dieci gamme. Armadi e finiture si combinano da una linea all’altra.</p><div class="azioni">{bt("prodotti.html", "Cerca nel catalogo")}</div></div></div></div><div class="gamme">{gamme}</div></section>

<section class="sez"><div class="testata"><h2>Tagliato a Barberino, imballato a Poggibonsi.</h2><div><p class="grande">Taglio, bordatura, foratura, imballo: li facciamo noi, in due stabilimenti a pochi chilometri l’uno dall’altro.</p><div class="azioni">{bt("produzione.html", "Entra in produzione")}</div></div></div>
<div class="mosaico"><figure class="g">{film("pannelli", "Pannelli in legno impilati")}<figcaption><b>I pannelli</b>Arrivano già nobilitati e vengono sezionati a misura.</figcaption></figure>
<figure>{foto("foto/bordatura.webp", "Macchina per la bordatura")}<figcaption><b>I bordi</b>Ogni lato a vista viene rivestito.</figcaption></figure>
<figure>{foto("foto/linea.webp", "Linea di lavorazione dei pannelli")}<figcaption><b>La linea</b>Squadratura e foratura per il montaggio.</figcaption></figure>
<figure>{foto("foto/magazzino.webp", "Scatole Artexport in magazzino")}<figcaption><b>Le scatole</b>Pronte sui bancali, con etichetta e codice.</figcaption></figure>
<figure>{film("muletto", "Un operatore guida un carrello elevatore")}<figcaption><b>Il carico</b>Il magazzino di spedizione è a Poggibonsi.</figcaption></figure></div></section>

<section class="nebbia" style="padding-bottom:var(--v)"><div class="sez" style="padding-bottom:clamp(30px,4vw,60px)"><div class="testata" style="margin:0"><h2>Stessa parete, tre caratteri.</h2><p class="grande">È sempre l’armadio 2898, con le stesse ante. Cambia la finitura, cambia la stanza. Scegline una e guarda dove la trovi.</p></div></div><div class="legni">{legni}</div></section>

<section class="sez"><div class="testata"><h2>Un mobile per ogni cosa nuova.</h2><div><p class="grande">Il televisore, lo stereo, il primo computer. Dal 1959 facciamo il mobile che serve quando in casa o in ufficio arriva qualcosa che prima non c’era.</p><div class="azioni">{bt("storia.html", "La nostra storia")}</div></div></div><div class="archivio">{arch}</div></section>

<section class="meta scuro">{film("bosco", "Luce fra gli alberi di un bosco")}<div><h2>Almeno il 90% del legno è riciclato.</h2><p class="grande">I pannelli nascono da legno recuperato. Il cartone è tutto riciclabile. E un mobile che si smonta si ripara: cambi il pezzo, tieni il resto.</p><div class="azioni">{bt("sostenibilita.html", "Come lavoriamo per l’ambiente")}</div></div></section>

<section class="sez"><div class="due"><div><h2>Vendi mobili per ufficio?</h2><p class="grande" style="margin-top:20px">Lavoriamo solo con i rivenditori. Gran parte degli articoli è disponibile a magazzino, e sopra i 500 euro la consegna è in porto franco.</p><div class="azioni">{bt("rivenditori.html", "Lavorare con noi")}{bt("cataloghi.html", "Scarica i listini", 1)}</div></div>
<div class="doc"><a href="RADcataloghi.html">Listini di settembre 2026<span>PDF</span></a><a href="RADrivenditori.html#pcon">Progettare in 3D con pCon<span>gratuito</span></a><a href="RADconsegne.html">Come controllare la merce in arrivo<span>guida</span></a><a href="RADcondizioni.html">Condizioni di vendita<span>testo completo</span></a></div></div></section>

<section class="sez cart taglio" style="padding-top:0"><div style="padding-top:var(--v)"><h2>Hai già un mobile Artexport?</h2><p class="grande" style="margin-top:16px;max-width:46ch">Scrivi il codice stampato sulla scatola o il nome della linea. Trovi le istruzioni di montaggio in PDF.</p>
<form class="cerca" action="RADsupporto.html" role="search"><input name="q" aria-label="Codice o nome del mobile" placeholder="Per esempio 2898 o Bridge" autocomplete="off"><button class="bt">Cerca</button></form></div></section>

<section class="sez"><div class="testata"><h2>Notizie</h2><p><a href="RADnews.html">Tutte le notizie</a></p></div><ul class="notizie">{"".join(carta_news(n) for n in NEWS[:3])}</ul></section>'''
    pagina('index.html', 'Artexport, mobili per ufficio smontati dal 1959', 'Scrivanie, tavoli, reception, armadi e librerie per ufficio. Progettati e prodotti in Toscana, venduti smontati ai rivenditori.', corpo)


# ------------------------------------------------------------ prodotti
def prodotti():
    opz = lambda v: ''.join(f'<option value="{e(a)}">{e(b)}</option>' for a, b in v)
    corpo = f'''<section class="cart"><div class="sez" style="padding-top:clamp(40px,6vw,90px);padding-bottom:clamp(30px,4vw,56px)"><h1>Prodotti</h1>
<form class="filtri" id="filtri" role="search" style="margin-top:30px"><label>Cerca<input name="q" type="search" placeholder="Nome, codice, tipo di mobile" autocomplete="off"></label><label>Gamma<select name="gamma"><option value="">Tutte</option>{opz([(g[0], g[1]) for g in GAMME])}</select></label><label>Finitura<select name="finitura"><option value="">Tutte</option>{opz([(f, f) for f in FILTRO_FIN])}</select></label></form></div></section>
<section class="sez" style="padding-top:10px"><p class="conto" id="conto" role="status">{len(P)} prodotti</p><ul class="lista" id="lista">{"".join(scheda_lista(p) for p in P)}</ul></section>
<section class="sez nebbia"><div class="due stretta"><div><h2>Ultimi pezzi</h2><p class="grande" style="margin-top:16px">Articoli che escono dal catalogo o temporaneamente non disponibili. Chiedi se ce n’è ancora.</p><div class="azioni">{bt("contatti.html?prodotto=Ultimi%20pezzi", "Chiedi la disponibilità")}</div></div><ul class="punti">{"".join(f"<li><b>{e(a)}</b>, {e(b)}</li>" for a, b in ULTIMI)}</ul></div></section>'''
    pagina('prodotti.html', 'Prodotti, Artexport', 'Il catalogo Artexport: scrivanie, tavoli riunione, reception, armadi, librerie, home office, pannelli acustici. Cerca per nome, gamma o finitura.', corpo)

    for s, n, riga, testo, f, v in GAMME:
        voci = [p for p in P if p['gamma'] == s]
        altre = ''.join(f'<a href="RADgamme/{g[0]}.html">{e(g[1])}<span>{sum(p["gamma"] == g[0] for p in P)} prodotti</span></a>' for g in GAMME if g[0] != s)
        media = foto(gfoto(f), n, subito=True)
        corpo = capo(e(n), e(testo), media, '<a href="RADprodotti.html">Prodotti</a>') + f'''
<section class="sez"><ul class="lista">{"".join(scheda_lista(p) for p in voci)}</ul></section>
{'<section class="larga">' + film(v, "Persone al lavoro") + "</section>" if v else ""}<section class="sez nebbia"><div class="due stretta"><h2>Le altre gamme</h2><div class="doc">{altre}</div></div></section>'''
        pagina(f'gamme/{s}.html', f'{n}, Artexport', f'{riga} {testo}'[:155].rsplit(' ', 1)[0], corpo, 'prodotti.html')

    for i, p in enumerate(P):
        srcs = [sfoto(k) for k in p['foto']]
        col = lambda f: f'<li><i style="{"background-image:url(RADmedia/f-" + FIN[f] + ".webp)" if FIN[f][0] != "#" else "background:" + FIN[f]}"></i>{e(f)}</li>'
        eti = f'<div><dt>Articolo</dt><dd>{e(p["nome"])}</dd></div>' + ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in p['misure'])
        colli = f'<div class="colli">{SCATOLA}<span>{e(p["colli"])}</span></div>' if p['colli'] else ''
        mini = ''.join(f'<button type="button" data-intera="{int(intera(s))}" aria-pressed="{"true" if not k else "false"}" aria-label="Foto {k + 1}">{foto(s, p["nome"] + ", foto " + str(k + 1))}</button>' for k, s in enumerate(srcs)) if len(srcs) > 1 else ''
        doc = ''
        if p['listino']: doc += f'<a href="{pdf_listino(p)}">Listino settembre 2026<span>PDF</span></a>'
        if p['brochure']: doc += f'<a href="{pdf_brochure(p)}">Scheda del prodotto<span>PDF</span></a>'
        if p['istr']: doc += f'<a href="RADsupporto.html?q={quote(cerca_istr(p))}">Istruzioni di montaggio<span>PDF</span></a>'
        doc += f'<a href="RADcontatti.html?prodotto={quote(p["nome"])}">Chiedi informazioni<span>modulo</span></a>'
        fin = ''
        if p['piani']: fin += f'<h2>Finiture</h2><ul class="campioni" style="margin-top:26px">{"".join(col(f) for f in p["piani"])}</ul>'
        if p['gambe']: fin += f'<h3 style="margin-top:30px">{"Struttura e particolari" if p["piani"] else "Colori"}</h3><ul class="campioni">{"".join(col(f) for f in p["gambe"])}</ul>'
        fin = fin or '<h2>Colori</h2><p style="margin-top:16px">La cartella dei colori disponibili è nel listino, oppure chiedila a info@artexport.it.</p>'
        punti = f'<ul class="punti" style="margin-top:28px">{"".join(f"<li>{e(x)}</li>" for x in p["punti"])}</ul>' if p['punti'] else ''
        vicini = [q for q in P if q['gamma'] == p['gamma'] and q is not p]
        k = [q for q in P if q['gamma'] == p['gamma']].index(p)
        vicini = (vicini[k:] + vicini[:k])[:3]
        nov = f'<p><b>{e(p["novita"])}</b></p>' if p['novita'] else ''
        corpo = f'''<section class="scheda cart"><div><div class="vista{" intera" if intera(srcs[0]) else ""}">{foto(srcs[0], p["nome"], subito=True)}</div>{'<div class="miniature">' + mini + "</div>" if mini else ""}</div>
<div class="lato"><div><p class="briciole"><a href="RADprodotti.html">Prodotti</a> / <a href="RADgamme/{p["gamma"]}.html">{e(NOMI[p["gamma"]])}</a></p>{nov}<h1>{e(p["nome"])}</h1><p class="riga" style="margin-top:14px">{e(p["riga"])}</p></div>
<dl class="etichetta">{eti}{colli}</dl>
<div class="azioni" style="margin:0">{bt("contatti.html?prodotto=" + quote(p["nome"]), "Chiedi informazioni")}</div></div></section>
<section class="sez"><div class="due"><div><div class="testo grande">{par(*map(e, p["testo"]))}</div>{punti}</div><div>{fin}</div></div></section>
<section class="sez nebbia"><div class="due stretta"><h2>Documenti</h2><div class="doc">{doc}</div></div></section>
<section class="sez"><h2 style="margin-bottom:36px">Nella stessa gamma</h2><ul class="lista">{"".join(scheda_lista(q) for q in vicini)}</ul></section>'''
        pagina(f'prodotti/{p["slug"]}.html', f'{p["nome"]}, {NOMI[p["gamma"]].lower()}, Artexport', f'{p["nome"]}: {p["riga"]} Misure, finiture, listino e istruzioni di montaggio.', corpo, 'prodotti.html')


def cerca_istr(p):
    """Parola che nella pagina delle istruzioni apre il gruppo giusto."""
    if p['slug'] == '60006': return 'portacomputer'
    if p['slug'][:4].isdigit(): return re.match(r'\d+', p['slug']).group()
    speciali = {'scrivanie-elettriche': 'elettrica', 'reception-presto': 'reception', 'cassettiere': 'cassettiera', 'armadi-2898': '2898', 'filing': '2764', 'multifunzione': 'multifunzione', 'pr-10': 'PR 80/10/12', 'musa': '2824', 'cons': 'cons', 'punto-ristoro': '2872', 'echo-140': 'portacomputer'}
    if p['slug'] in speciali: return speciali[p['slug']]
    parola = {'tavolo-aurea': 'aurea', 'tavolo-bridge': '15021', 'tavolo-flora': 'flora', 'tavoli-presto': 'riunioni', 'venere-p60': 'venere', 'presto-plus-direction': 'direction', 'flora-metal': 'flora', 'flora-quattro': 'flora', 'skinny-alti': 'skinny', 'woody-alti': 'woody', 'venere-inclinata': 'inclinata', 'call-center': 'call'}
    return parola.get(p['slug'], p['slug'])


# ------------------------------------------------------------ azienda
def azienda():
    corpo = capo('Mobilieri di Valdelsa, dal 1959.', 'Artexport fa arredi per ufficio a Poggibonsi e a Barberino Tavarnelle. Fin dall’inizio li vende smontati.', film('toscana', 'Le colline toscane viste dall’alto')) + f'''
<section class="sez"><div class="due"><h2>Un’idea sola, tenuta per più di sessant’anni.</h2><div class="testo grande">{par("Nell’agosto del 1959 nasce Artarredi, con un’idea insolita per l’epoca: vendere mobili in scatola, da montare. I primi sono piccoli mobili bar.", "Due anni dopo l’azienda esporta già in Francia e negli Stati Uniti. In Francia lavora ancora oggi con una società di distribuzione, Artarredi France.", "Da allora i prodotti sono cambiati molte volte. Le due regole di partenza no: mobili completamente smontati e disponibilità a produrre anche su disegno del cliente.")}<div class="azioni">{bt("storia.html", "La storia, decennio per decennio")}</div></div></div></section>
<section class="larga">{foto("foto/sede.webp", "La sede Artexport di Poggibonsi con la grande insegna rossa")}</section>
<section class="sez"><h2 style="margin-bottom:46px">Due stabilimenti, una sola produzione.</h2><div class="mosaico"><figure class="m">{foto("foto/barberino.webp", "Lo stabilimento di Barberino Tavarnelle dall’alto")}<figcaption><b>Barberino Tavarnelle, 7.500 m² coperti</b>Qui i pannelli vengono sezionati, squadrati e forati.</figcaption></figure><figure class="m">{foto("foto/poggibonsi.webp", "La sede di Poggibonsi dall’alto")}<figcaption><b>Poggibonsi, 40.000 m² di cui 12.500 coperti</b>Qui si montano le parti, si imballa, si tiene il magazzino e si spedisce.</figcaption></figure></div><div class="azioni">{bt("produzione.html", "Entra in produzione")}</div></section>
<section class="meta cart"><div><h2>Disegnati da noi.</h2><div class="testo">{par("Gli arredi si progettano all’interno dell’azienda. Chi disegna un mobile sa anche come verrà tagliato, forato e messo in scatola.", "Controllare tutto il processo permette di studiare soluzioni su misura, quando un cliente ha un’esigenza particolare.")}</div></div>{foto("foto/aurea-metallo.webp", "Scrivania Aurea con telaio in metallo")}</section>
<section class="sez"><div class="due stretta"><h2>Come lavoriamo</h2><div class="doc"><a href="RADqualita.html">Qualità certificata ISO 9001 dal 1998<span>rinnovo 2025</span></a><a href="RADsostenibilita.html">Legno riciclato almeno al 90%<span>ambiente</span></a><a href="RADrivenditori.html">Vendita attraverso i rivenditori<span>come funziona</span></a><a href="RADcontatti.html">Orari, telefoni e indirizzi<span>contatti</span></a></div></div></section>'''
    pagina('azienda.html', 'Azienda, Artexport', 'Artexport produce arredi per ufficio in Toscana dal 1959, in due stabilimenti a Barberino Tavarnelle e Poggibonsi.', corpo)

    voci = ''
    extra = {'1959': f'<div class="fila una">{film("toscana", "Colline toscane")}</div>', '2026': f'<div class="fila una">{foto("foto/aurea-luce.webp", "Scrivanie Aurea in una sala luminosa")}</div>'}
    for anni, tit, testo, ff in STORIA:
        fila = f'<div class="fila{" una" if len(ff) == 1 else ""}">{"".join(foto(f"foto/storia-{k}.webp", tit) for k in ff)}</div>' if ff else extra.get(anni, '')
        voci += f'<li><p class="grosso">{anni}</p><div><h2>{e(tit)}</h2><p class="testo grande">{e(testo)}</p>{fila}</div></li>'
    corpo = capo('Un mobile per ogni cosa nuova.', 'Prima il bar in salotto, poi il televisore, lo stereo, il computer. La nostra storia si legge negli oggetti che i mobili dovevano contenere.', foto('foto/sede.webp', 'La sede Artexport di Poggibonsi', subito=True), '<a href="RADazienda.html">Azienda</a>') + f'<section class="sez"><ol class="anni">{voci}</ol></section><section class="sez rosso"><h2 style="max-width:16ch">Oggi la scatola contiene un ufficio intero.</h2><div class="azioni">{bt("prodotti.html", "Guarda i prodotti")}</div></section>'
    pagina('storia.html', 'La nostra storia, Artexport', 'Dal 1959 a oggi: mobili bar, carrelli TV, mobili Hi-Fi, portacomputer, scrivanie. La storia di Artexport e Artarredi, a Poggibonsi.', corpo, 'azienda.html')

    fasi = [('ventose', 'Ventose che sollevano un pannello', 'Il pannello', 'Si parte da pannelli nobilitati melaminici in classe E1, resistenti ai graffi e senza riflessi.'), ('linea', 'Linea di lavorazione', 'Taglio e squadratura', 'A Barberino i pannelli vengono sezionati a misura e squadrati.'), ('bordatura', 'Bordatura di un pannello', 'Bordatura', 'I bordi a vista vengono rivestiti, in ABS sulle linee che lo prevedono.'), ('pressa', 'Macchina con pannelli in lavorazione', 'Foratura', 'Ogni foro nasce in fabbrica. Per questo chi monta avvita e basta.'), ('pannelli', 'Pile di pannelli bianchi', 'Montaggio delle parti', 'A Poggibonsi si preparano i componenti che escono già assemblati, come molte cassettiere.'), ('magazzino', 'Scatole pronte in magazzino', 'Scatola ed etichetta', 'Pannelli, gambe e ferramenta entrano nel cartone. Codice e lotto restano stampati fuori.')]
    corpo = capo('Da un pannello a una scatola.', 'Taglio, bordatura, foratura e imballo si fanno tutti nei nostri reparti, fra Barberino Tavarnelle e Poggibonsi.', film('pannelli', 'Pannelli di legno impilati'), '<a href="RADazienda.html">Azienda</a>') + f'''
<section class="sez"><div class="testata"><h2>Il giro completo</h2><p class="grande">Sono le macchine e i magazzini dei nostri due stabilimenti.</p></div><div class="mosaico">{"".join(f'<figure>{foto(f"foto/{k}.webp", a)}<figcaption><b>{t}</b>{x}</figcaption></figure>' for k, a, t, x in fasi)}</div></section>
<section class="meta scuro"><div><h2>Dal reparto al camion.</h2><p class="grande">Gli articoli finiti si conservano a Poggibonsi, pronti per partire. La sede occupa 40.000 metri quadri, 12.500 al coperto.</p></div>{film("muletto", "Un operatore sul carrello elevatore")}</section>
<section class="sez"><div class="due"><h2>Serve qualcosa che non c’è a catalogo?</h2><div class="testo grande">{par("Produciamo anche su disegno del cliente. Raccontaci cosa ti serve, con misure e quantità: ti diciamo se possiamo farlo.")}<div class="azioni">{bt("contatti.html?chi=Progettista", "Raccontaci il progetto")}</div></div></div></section>'''
    pagina('produzione.html', 'La produzione, Artexport', 'Taglio, bordatura, foratura, montaggio e imballo nei due stabilimenti Artexport di Barberino Tavarnelle e Poggibonsi.', corpo, 'azienda.html')

    corpo = capo('Un mobile che si smonta si ripara.', 'Legno recuperato, cartone riciclabile, pezzi che si sostituiscono uno alla volta. L’ambiente entra nel modo in cui i mobili sono fatti.', film('bosco', 'Luce fra gli alberi'), '<a href="RADazienda.html">Azienda</a>') + f'''
<section class="sez"><ol class="anni"><li><p class="grosso">90%</p><div><h2>Legno riciclato, come minimo</h2><p class="testo grande">I pannelli che usiamo recuperano materiale legnoso di riciclo, almeno per il 90%. Meno rifiuti in discarica, meno alberi tagliati. Sono in classe E1 per le emissioni.</p></div></li><li><p class="grosso">75%</p><div><h2>Metallo di recupero, al massimo</h2><p class="testo grande">Anche le parti in metallo vengono in buona parte da rottami e scarti di lavorazione. La quota può arrivare al 75%.</p></div></li><li><p class="grosso">100%</p><div><h2>Cartone riciclabile</h2><p class="testo grande">La scatola e le protezioni interne sono in cartone, ricavato in gran parte da materiale di recupero. Si ricicla per intero.</p></div></li></ol></section>
<section class="meta cart"><div><h2>Montare, smontare, rimontare.</h2><div class="testo">{par("Quasi tutti i nostri mobili viaggiano smontati. Occupano meno volume e chiedono meno trasporto.", "Il montaggio è reversibile: puoi rifarlo da solo dopo un trasloco. Le linee componibili cambiano disposizione insieme all’ufficio.", "Se un pezzo si rompe, si cambia quel pezzo. Il resto del mobile rimane al suo posto.")}</div></div>{film("insieme", "Due persone montano un mobile in casa")}</section>
<section class="sez"><div class="due"><h2>Dentro i reparti</h2><div class="testo grande">{par("La produzione avviene nei nostri stabilimenti. Curiamo la sicurezza sul lavoro, le emissioni, il recupero degli scarti e l’energia che serve a ogni lavorazione, con personale formato.", "A fine vita separa legno, metallo e plastica prima di smaltire il mobile. Se è ancora buono, meglio donarlo.")}<div class="azioni">{bt("produzione.html", "La produzione", 1)}{bt("qualita.html", "La qualità", 1)}</div></div></div></section>'''
    pagina('sostenibilita.html', 'Ambiente, Artexport', 'Pannelli con almeno il 90% di legno riciclato, metallo recuperato fino al 75%, cartone riciclabile al 100% e mobili che si smontano e si riparano.', corpo, 'azienda.html')

    corpo = capo('Qualità certificata dal 1998.', 'Il nostro sistema di gestione segue la norma ISO 9001:2015. L’ultimo rinnovo del certificato è del 2025.', foto('foto/aurea-armadi.webp', 'Ufficio direzionale con la linea Aurea', subito=True), '<a href="RADazienda.html">Azienda</a>', f'<div class="azioni">{bt(OGGI + "images/certificato-iso9001.pdf", "Scarica il certificato")}</div>') + f'''
<section class="sez"><div class="due"><h2>La nostra politica per la qualità</h2><div class="testo grande">{par("Dal 1959 la forza dell’azienda è stare attenta a come cambia il mercato e a quello che chiede il cliente. Per la direzione contano quattro cose.")}<ul style="margin-top:22px"><li>Dinamismo e professionalità</li><li>Creatività e progettualità</li><li>Centralità delle esigenze del cliente</li><li>Rapidità nei servizi</li></ul></div></div></section>
<section class="sez nebbia"><div class="due"><h2>Cosa ci impegniamo a fare</h2><ul class="punti grande"><li>Offrire un prodotto innovativo, con un buon rapporto fra qualità e prezzo.</li><li>Individuare e gestire le non conformità, per migliorare nel tempo.</li><li>Aggiornare tutti gli addetti con riunioni periodiche.</li><li>Misurare gli obiettivi, guardare lo scostamento e correggere.</li></ul></div></section>'''
    pagina('qualita.html', 'Qualità ISO 9001, Artexport', 'Artexport è certificata ISO 9001 dal 1998. Politica per la qualità e certificato ISO 9001:2015 da scaricare.', corpo, 'azienda.html')


# ------------------------------------------------------------ notizie
def notizie():
    corpo = f'<section class="cart"><div class="sez" style="padding-top:clamp(40px,6vw,90px);padding-bottom:clamp(30px,4vw,56px)"><h1>Notizie</h1></div></section><section class="sez" style="padding-top:clamp(36px,4vw,60px)"><ul class="notizie" style="row-gap:54px">{"".join(carta_news(n) for n in NEWS)}</ul></section>'
    pagina('news.html', 'Notizie, Artexport', 'Nuove linee, nuovi moduli e aggiornamenti da Artexport.', corpo)
    for i, (slug, data, tit, f, pp, link, etic) in enumerate(NEWS):
        src = sfoto(f[2:]) if f.startswith('p:') else f'foto/{f}.webp'
        w = Image.open(os.path.join(OUT, src)).size[0]
        altre = [n for n in NEWS if n[0] != slug][:3]
        corpo = f'''<section class="cart"><div class="sez" style="padding-top:clamp(36px,5vw,76px);padding-bottom:clamp(30px,4vw,56px)"><p class="briciole"><a href="RADnews.html">Notizie</a> / {data}</p><h1 style="max-width:16ch">{e(tit)}</h1></div></section>
<section class="sez"><div class="due">{foto(src, tit, subito=True)}<div class="testo grande">{par(*map(e, pp))}<div class="azioni">{bt(link, etic)}</div></div></div></section>
<section class="sez nebbia"><h2 style="margin-bottom:36px">Altre notizie</h2><ul class="notizie">{"".join(carta_news(n) for n in altre)}</ul></section>'''
        pagina(f'news/{slug}.html', f'{tit}, Artexport', pp[0][:155], corpo, 'news.html')


# ------------------------------------------------------------ rivenditori, documenti, assistenza
def servizi():
    corpo = capo('Mobili che entrano nel tuo magazzino.', 'Vendiamo solo attraverso i rivenditori, in negozio e online. Smontati, i nostri mobili costano meno da tenere e da spedire.', film('camion', 'Un camion parte dal magazzino'), '', f'<div class="azioni">{bt("contatti.html?chi=Rivenditore", "Diventa rivenditore")}</div>') + f'''
<section class="sez"><ol class="anni"><li><p class="grosso">Pronti</p><div><h2>Articoli a magazzino</h2><p class="testo grande">Gran parte degli articoli a catalogo è disponibile a magazzino. Partono da Poggibonsi.</p></div></li><li><p class="grosso">500 €</p><div><h2>Sopra, il trasporto è compreso</h2><p class="testo grande">Oltre 500 euro netti la consegna è in porto franco, a livello strada. Sotto questa cifra il contributo è di 40 euro. Facchinaggio, sponda idraulica e montaggio si concordano caso per caso.</p></div></li><li><p class="grosso">Su disegno</p><div><h2>Anche fuori catalogo</h2><p class="testo grande">Possiamo studiare soluzioni specifiche per un tuo cliente o per una fornitura.</p></div></li></ol></section>
<section class="meta nebbia pcon" id="pcon"><div><h2>I nostri mobili dentro il tuo progetto 3D.</h2><div class="testo">{par("Gli articoli più rappresentativi sono su pCon, nelle applicazioni Planner, Box e Basket. È una suite professionale gratuita per progettare e configurare interni.", "Trascini una scrivania nella stanza, scegli la finitura e mostri al cliente come verrà.")}</div><div class="azioni">{bt("https://login.pcon-solutions.com/it/catalog/6A2W8P", "Apri il catalogo su pCon")}</div></div>{foto("foto/pcon.webp", "pCon Planner con gli arredi Artexport")}</section>
<section class="sez"><div class="due stretta"><h2>Quello che ti serve ogni giorno</h2><div class="doc"><a href="RADcataloghi.html">Cataloghi, schede e listini di settembre 2026<span>PDF</span></a><a href="RADconsegne.html">Come controllare la merce in arrivo<span>guida</span></a><a href="RADcondizioni.html">Condizioni generali di vendita<span>testo completo</span></a><a href="RADsupporto.html">Istruzioni di montaggio e ricambi<span>ricerca</span></a></div></div></section>'''
    pagina('rivenditori.html', 'Rivenditori, Artexport', 'Vendere arredi per ufficio Artexport: articoli a magazzino, porto franco sopra 500 euro, listini, catalogo pCon per progettare in 3D.', corpo)

    righe = ''
    for g in GAMME:
        for p in [p for p in P if p['gamma'] == g[0] and (p['listino'] or p['brochure'])]:
            sc = f'<a href="{pdf_brochure(p)}">Scheda</a>' if p['brochure'] else ''
            li = f'<a href="{pdf_listino(p)}">Listino</a>' if p['listino'] else ''
            iz = f'<a href="RADsupporto.html?q={quote(cerca_istr(p))}">Istruzioni</a>' if p['istr'] else ''
            righe += f'<tr><td><a href="RADprodotti/{p["slug"]}.html">{e(p["nome"])}</a></td><td>{e(g[1])}</td><td>{sc}</td><td>{li}</td><td>{iz}</td></tr>'
    corpo = capo('Cataloghi e listini', 'Scarica il catalogo intero, la scheda di una linea o il listino in vigore dal 1° settembre 2026.', foto('foto/parete.webp', 'Parete attrezzata con libreria e armadi', subito=True), '', f'<div class="azioni">{bt(OGGI + "brochure/catalogo_IT_2026Aurea.pdf", "Catalogo Aurea 2026")}{bt(OGGI + "brochure/Catalogo_Artexport.pdf", "Catalogo generale", 1)}</div>') + f'''
<section class="sez"><h2 style="margin-bottom:34px">Linea per linea</h2><div class="scorri" tabindex="0" role="region" aria-label="Documenti per prodotto"><table class="carte"><thead><tr><th>Prodotto</th><th>Gamma</th><th>Scheda</th><th>Listino</th><th>Montaggio</th></tr></thead><tbody>{righe}</tbody></table></div><p style="margin-top:20px">I prezzi dei listini sono in euro, IVA esclusa.</p></section>'''
    pagina('cataloghi.html', 'Cataloghi e listini, Artexport', 'Catalogo generale, catalogo Aurea 2026, schede di prodotto e listini di settembre 2026 in PDF.', corpo)

    gruppi = ''
    for k, (tit, voci) in sorted(ISTR.items(), key=lambda x: x[1][0]):
        li = ''.join(f'<li><a href="{OGGI}istruzioni/{quote(u)}">{e(re.sub(r"[ ]+", " ", n).strip(chr(34) + " "))}</a></li>' for n, u in voci)
        gruppi += f'<details><summary>{e(tit)}</summary><ul>{li}</ul></details>'
    faq = [('Dove sono prodotti i vostri mobili?', 'In Italia. I componenti in legno si fabbricano nei nostri stabilimenti in Toscana, dove avvengono anche montaggio, imballo e stoccaggio.'),
           ('Posso comprare direttamente da voi?', 'Non vendiamo al consumatore privato. Trovi i nostri arredi nelle rivendite di mobili per ufficio, anche online. Per sapere dove, scrivi a info@artexport.it.'),
           ('I mobili arrivano smontati?', 'Quasi tutti, comprese scrivanie, tavoli e banconi. Si montano seguendo le istruzioni che trovi nella scatola.'),
           ('Non trovo la ferramenta nella scatola del piano.', 'Se l’articolo ha più scatole, la ferramenta può essere tutta in una sola. Nelle scrivanie di solito è con i fianchi o le gambe. Controlla bene i cartoni prima di buttarli.'),
           ('Il dietro del mobile spinge fuori i ripiani.', 'Quando il pannello posteriore ha una fresatura, la parte fresata va verso il retro del mobile. Così i ripiani hanno lo spazio per entrare.'),
           ('Nella cassettiera montata mancano le ruote.', 'Sono fissate dentro un cassetto. Se non ci sono, guarda nello spazio fra i cassetti e il dietro della cassettiera.'),
           ('A chi chiedo un ricambio?', 'Prima al venditore da cui hai comprato il mobile. Poi a support@artexport.it, con il codice dell’articolo e il lotto stampato sulla scatola.')]
    tot = sum(len(v[1]) for v in ISTR.values())
    corpo = f'''<section class="cart"><div class="sez" style="padding-top:clamp(40px,6vw,90px);padding-bottom:clamp(40px,5vw,72px)"><h1>Che mobile devi montare?</h1><p class="grande" style="margin-top:18px;max-width:52ch">Scrivi il codice stampato sulla scatola, il nome della linea o il pezzo che cerchi. Ci sono {tot} istruzioni in PDF.</p>
<form class="cerca" id="istruzioni" role="search"><input name="q" type="search" aria-label="Codice o nome del mobile" placeholder="Per esempio 2898 o gambe Venere" autocomplete="off"><button class="bt">Cerca</button></form><p id="esito" role="status" style="margin-top:16px;font-weight:650;min-height:1.6em"></p></div></section>
<section class="sez" style="padding-top:clamp(30px,4vw,60px)"><div class="gruppi">{gruppi}</div></section>
<section class="sez nebbia" id="video"><h2 style="margin-bottom:36px">Guarda come si fa</h2><div class="mosaico"><figure class="m"><video src="RADvideo/montaggio-bridge.mp4" poster="RADvideo/montaggio-bridge.webp" controls playsinline preload="none" style="background:#fff;object-fit:contain" aria-label="Montaggio di una scrivania Bridge"></video><figcaption><b>Scrivania Bridge</b>Dalla scatola al piano montato.</figcaption></figure><figure class="m"><video src="RADvideo/montaggio-tavolo.mp4" poster="RADvideo/montaggio-tavolo.webp" controls playsinline preload="none" style="background:#fff;object-fit:contain" aria-label="Montaggio di un tavolo riunioni Bridge"></video><figcaption><b>Tavolo riunioni Bridge 15021</b>Struttura, elemento intermedio e piani.</figcaption></figure></div></section>
<section class="sez" id="domande"><div class="due stretta"><h2>Domande frequenti</h2><div class="gruppi">{"".join(f'<div style="padding:20px 0;border-top:1px solid var(--riga)"><h3>{a}</h3><p style="margin-top:6px" class="testo">{b}</p></div>' for a, b in faq)}</div></div></section>
<section class="sez nebbia" id="avvertenze"><div class="due stretta"><div><h2>Prima di montare</h2><dl class="etichetta" style="margin-top:30px"><div><dt>Scrivanie e tavoli</dt><dd>massimo 50 kg</dd></div><div><dt>Ripiani</dt><dd>massimo 8 kg</dd></div><div><dt>Cassetti</dt><dd>massimo 5 kg</dd></div><div class="colli"><span>Carichi distribuiti in modo uniforme</span></div></dl></div>
<ul class="punti grande"><li>Controlla la ferramenta con l’elenco dei pezzi e prepara gli utensili.</li><li>Lavora su una superficie morbida: va bene anche il cartone della scatola.</li><li>Fatti aiutare da un’altra persona quando serve.</li><li>Fissa gli armadi alla parete. Solo così sono del tutto stabili.</li><li>Non salire sui mobili e non usarli come sgabello.</li><li>Solleva i mobili senza ruote, non trascinarli.</li><li>Conserva le istruzioni e annota il lotto stampato sulla scatola.</li><li>Per pulire basta un panno appena umido, senza abrasivi o solventi.</li></ul></div><div class="azioni">{bt(OGGI + "avvertenze-sicurezza.php", "Avvertenze complete", 1)}</div></section>
<section class="sez rosso"><div class="due"><h2>Serve una mano?</h2><div class="grande"><p>Chiama l’assistenza al montaggio dal lunedì al venerdì, dalle 8 alle 12.30 e dalle 13.30 alle 17. Tieni vicino la scatola con il codice.</p><div class="azioni">{bt("tel:+390577984298", "0577 984298")}{bt("tel:+390577984299", "0577 984299")}{bt("mailto:support@artexport.it", "support@artexport.it", 1)}</div></div></div></section>'''
    pagina('supporto.html', 'Istruzioni di montaggio e assistenza, Artexport', f'Cerca fra {tot} istruzioni di montaggio Artexport per codice o nome. Video, domande frequenti, avvertenze e telefoni dell’assistenza.', corpo)

    corpo = capo('Controlla prima di firmare.', 'Tre verifiche davanti al corriere, una nota scritta bene. Così un reclamo per danni può essere accettato.', film('muletto', 'Un operatore scarica la merce'), '<a href="RADrivenditori.html">Rivenditori</a>') + f'''
<section class="sez"><ol class="anni"><li><p class="grosso">Conta</p><div><h2>Il numero dei colli</h2><p class="testo grande">Deve essere lo stesso scritto sul documento di trasporto.</p></div></li><li><p class="grosso">Leggi</p><div><h2>Le etichette</h2><p class="testo grande">Destinatario e descrizione della merce sono su tutti i nostri imballi. Devono coincidere con il documento.</p></div></li><li><p class="grosso">Guarda</p><div><h2>Le scatole</h2><p class="testo grande">Cerca ammaccature, strappi, cartone bagnato, bancali sconnessi, scatole richiuse con il nastro del corriere.</p></div></li></ol></section>
<section class="sez cart"><div class="due"><h2>Qualcosa non va? Scrivilo sul documento.</h2><div><p class="grande">Sulla copia che resta al corriere scrivi “Riserva di controllo” e il motivo preciso. Una riserva senza motivo non viene accettata.</p><dl class="etichetta" style="margin-top:26px"><div><dt>Esempio</dt><dd>Riserva di controllo per Art. 003/3, imballo bagnato</dd></div><div><dt>Allega</dt><dd>foto del difetto e dell’etichetta sulla scatola</dd></div><div><dt>Entro</dt><dd>8 giorni dal ricevimento, per iscritto</dd></div></dl><div class="azioni">{bt("mailto:info@artexport.it?subject=Segnalazione%20sulla%20consegna", "Segnala un problema")}{bt("condizioni.html", "Condizioni di vendita", 1)}</div></div></div></section>'''
    pagina('consegne.html', 'Ricevere la merce, Artexport', 'Come controllare i colli Artexport alla consegna, come scrivere la riserva di controllo ed entro quando segnalare un danno.', corpo, 'rivenditori.html')

    voci = ['I listini non costituiscono offerta di vendita e possono essere soggetti a modifiche di prezzo anche senza preavviso.', 'Artexport S.r.l. si riserva il diritto di apportare modifiche di qualunque natura ai propri prodotti, anche senza preavviso.', 'L’accettazione degli ordini è sempre subordinata all’approvazione di Artexport S.r.l.', 'Artexport S.r.l. declina ogni responsabilità per eventuali inesattezze od errori contenuti nel listino. I termini di consegna, se specificati, sono indicativi e non impegnano Artexport S.r.l. La mancata o ritardata consegna non dà diritto ad alcuna forma di indennizzo.', 'I prezzi indicati nei listini si intendono espressi in euro, IVA esclusa.', 'I prezzi non comprendono montaggio, trasporto ai piani o qualsivoglia servizio aggiuntivo.', 'Artexport S.r.l. declina ogni responsabilità per errori od anomalie nel montaggio dei propri prodotti.', 'La consegna è in porto franco (a livello strada, sponda camion) per ordini di importo netto imponibile superiore a 500,00 euro; per ordini di importo netto imponibile inferiore a 500,00 euro il contributo per il trasporto è di 40,00 euro.', 'Le tariffe per l’eventuale facchinaggio, sponda idraulica e/o montaggio verranno determinate, ove richiesta, caso per caso.', 'Qualsiasi reclamo dovrà essere comunicato per iscritto ad Artexport S.r.l. entro 8 giorni dal ricevimento della merce.', 'La merce viaggia a rischio e pericolo del committente, anche se venduta in porto franco.', 'Eventuali danni attribuibili al trasporto devono essere segnalati dall’acquirente sul D.D.T. al momento della consegna, che va firmato con riserva e restituito ad Artexport S.r.l. Qualunque deroga è esclusa.', 'L’acquirente non ha diritto ad alcuna forma di indennizzo per difetti o danneggiamenti della merce.', 'Si riconoscono validi solo i pagamenti effettuati direttamente ad Artexport S.r.l.', 'Per qualsiasi controversia il Foro competente sarà quello di Siena.']
    corpo = f'<section class="cart"><div class="sez" style="padding-top:clamp(40px,6vw,90px);padding-bottom:clamp(30px,4vw,56px)"><p class="briciole"><a href="RADrivenditori.html">Rivenditori</a></p><h1>Condizioni generali di vendita</h1></div></section><section class="sez"><ul class="punti" style="max-width:72ch">{"".join(f"<li>{v}</li>" for v in voci)}</ul><div class="azioni">{bt("consegne.html", "Regole per ricevere la merce", 1)}</div></section>'
    pagina('condizioni.html', 'Condizioni di vendita, Artexport', 'Condizioni generali di vendita di Artexport S.r.l.: ordini, prezzi, consegna, reclami, foro competente.', corpo, 'rivenditori.html')

    mappa = lambda q: 'https://www.google.com/maps/search/?api=1&query=' + quote(q)
    corpo = capo('Parliamone.', 'Per prodotti, preventivi e rivendite scrivi o chiama la sede di Poggibonsi. Per il montaggio c’è un numero dedicato.', foto('foto/sede.webp', 'La sede Artexport di Poggibonsi', subito=True)) + f'''
<section class="sez"><div class="due"><div><h2>Scrivici</h2><form class="campi" id="modulo" style="margin-top:28px"><label>Chi sei<select name="chi"><option>Rivenditore</option><option>Progettista</option><option>Azienda o ente</option><option>Privato</option></select></label><label>Nome e cognome<input name="nome" required autocomplete="name"></label><label>Azienda<input name="azienda" autocomplete="organization"></label><label>Telefono<input name="telefono" type="tel" autocomplete="tel"></label><label>Messaggio<textarea name="messaggio" required></textarea></label><div><button class="bt">Prepara l’email</button><p style="margin-top:12px;font-weight:400;font-size:16px">Si apre il tuo programma di posta con il messaggio già scritto per info@artexport.it.</p></div></form></div>
<div class="dati"><h2>Sede e magazzino</h2><dl style="margin:24px 0 50px"><div><dt>Indirizzo</dt><dd>Via Campania 1/6, 53036 Poggibonsi (SI)<br><a href="{mappa("Artexport Via Campania 1 53036 Poggibonsi")}">Apri la mappa</a></dd></div><div><dt>Telefono</dt><dd><a href="tel:+390577935281">0577 935281</a></dd></div><div><dt>Email</dt><dd><a href="mailto:info@artexport.it">info@artexport.it</a></dd></div><div><dt>Orari</dt><dd>Lunedì-venerdì, 8-12 e 13-17</dd></div></dl>
<h2>Assistenza al montaggio</h2><dl style="margin:24px 0 50px"><div><dt>Telefono</dt><dd><a href="tel:+390577984298">0577 984298</a><br><a href="tel:+390577984299">0577 984299</a></dd></div><div><dt>Email</dt><dd><a href="mailto:support@artexport.it">support@artexport.it</a></dd></div><div><dt>Orari</dt><dd>Lunedì-venerdì, 8-12.30 e 13.30-17</dd></div></dl>
<h2>Unità produttiva</h2><dl style="margin-top:24px"><div><dt>Indirizzo</dt><dd>Via Pisana 37, 50028 Barberino Tavarnelle (FI)<br><a href="{mappa("Via Pisana 37 50028 Barberino Tavarnelle")}">Apri la mappa</a></dd></div><div><dt>Telefono</dt><dd><a href="tel:+390558078266">055 8078266</a></dd></div><div><dt>Orari</dt><dd>Lunedì-venerdì, 8-12 e 12.30-16.30</dd></div></dl></div></div></section>'''
    pagina('contatti.html', 'Contatti, Artexport', 'Artexport S.r.l., Via Campania 1/6, Poggibonsi. Telefono 0577 935281, info@artexport.it. Assistenza al montaggio 0577 984298.', corpo)


if __name__ == '__main__':
    for d in ('gamme', 'news'): shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
    open(os.path.join(OUT, 'sito.js'), 'w', encoding='utf-8').write(JS)
    open(os.path.join(OUT, 'media', 'icona.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#cba372" d="M2 9 16 2l14 7v14l-14 7-14-7z"/><path fill="none" stroke="#231f20" stroke-width="2" d="m2 9 14 7 14-7M16 16v14"/><path stroke="#ed1443" stroke-width="4" d="m9 5.500 14 7v5"  fill="none"/></svg>')
    home(); prodotti(); azienda(); notizie(); servizi()
    print(len(FATTE), 'pagine')
