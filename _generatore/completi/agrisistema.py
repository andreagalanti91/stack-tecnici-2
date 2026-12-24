"""Sito completo di Agrisistema. Uso: python3 _generatore/completi/agrisistema.py (dalla radice del repository).
Solo filmati, foto e testi, nessuna animazione disegnata. Testi in agrisistema_dati.py. Fonti e dati da confermare: agrisistema.md."""
import html, os, shutil
from PIL import Image
from agrisistema_dati import S, FASI, OLIVI, CAL, MESI, MACCHINE, NEWS

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'agrisistema')
e = html.escape
PER = {x['s']: x for x in S}
VOCI = [('azienda.html', 'Azienda'), ('servizi.html', 'Servizi'), ('macchine.html', 'Macchine'), ('calendario.html', 'Calendario'), ('filmati.html', 'Filmati'), ('notizie.html', 'Notizie'), ('contatti.html', 'Contatti')]
TEL = '<a href="tel:+390578707842">0578 707842</a>'
CERCHIO = '<svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="26" fill="#fff"/><path d="M20 15v22l18-11z" fill="#14261a"/></svg>'

ALT = {  # descrizioni delle foto usate da sole
 '77': 'Escavatore che estirpa un vecchio vigneto', '206': 'Squadra Agrisistema in un vigneto appena impiantato', '211': 'Operatori Agrisistema al lavoro tra le viti in primavera',
 '43': 'Squadra al lavoro nella potatura invernale con forbici elettriche', '59': 'Vendemmiatrice tra i filari sotto un arcobaleno', '58': 'Rimorchio pieno di uva raccolta a macchina', '314': 'Vendemmia manuale, l’uva viene versata nei cassoni',
 '254': 'Trapiantatrice Wagner al lavoro su un campo', '297': 'Pressa piantapali che posa i pali di un vigneto', '282': 'Apripista guidato dalla livella laser', '273': 'Vendemmiatrice Pellenc con il marchio Agrisistema', '301': 'Operatori sulla trapiantatrice mentre preparano le barbatelle',
 '299': 'Schermo della guida satellitare sul trattore', '312': 'Escavatore che apre uno scavo', '326': 'Recinzione in legno e rete su un crinale', '128': 'Trattore per il diserbo tra le file', '287': 'Spollonatura meccanica tra le file', '236': 'Defogliatrice montata sul trattore',
 '195': 'Vigneto con arcobaleno vicino a Montepulciano', '57': 'Due vendemmiatrici al lavoro sotto Montepulciano', '147': 'Irroratrice scavallante tra le viti', '232': 'Cimatrice a doppia barra', '216': 'Trinciatrice interceppo tra i filari', '105': 'Dumper che scarica i sassi tolti dal campo',
 '240': 'Trattore con attrezzo interceppo tra le viti', '221': 'Escavatore con trinciatrice su una scarpata', '125': 'Prepotatrice al lavoro in un vigneto d’inverno', '293': 'Spandiconcime tra i filari in autunno', '313': 'Operatori accanto ai cassoni di raccolta', '318': 'Scelta dell’uva sul tavolo di cernita',
 '295': 'Stazione GPS di riferimento in vigna', '308': 'Strada aziendale tra gli olivi',
}
def alt(n):
    if n.startswith('yt-'): return next(t for x in S for v, t in x['v'] if v == n[3:])
    return ALT.get(n, '')

def img(r, n, testo=None, pigra=True, sizes=''):
    w, h = Image.open(os.path.join(OUT, 'foto', n + '.webp')).size
    return f'<img src="{r}foto/{n}.webp" width="{w}" height="{h}" alt="{e(alt(n) if testo is None else testo)}"{" loading=lazy decoding=async" if pigra else " fetchpriority=high"}>'

def video(r, n, descr):
    return f'<video src="{r}video/{n}.mp4" poster="{r}video/{n}.webp" muted loop playsinline preload="none" data-auto aria-label="{e(descr)}"></video>'

def film(r, v, t):
    return f'<a class="film" data-yt="{v}" href="https://www.youtube.com/watch?v={v}">{img(r, "yt-" + v, "")}<span>{CERCHIO}{t}</span></a>'

def fascia(r, n, descr, titolo, testo, h='h2', bassa=False, extra='', c=''):
    return f'<section class="fascia{" bassa" if bassa else ""}{c}">{video(r, n, descr)}<div><{h}>{titolo}</{h}><div class="grande"><p>{testo}</p>{extra}</div></div></section>'

def bt(u, t, c=''): return f'<a class="bt{" " + c if c else ""}" href="{u}">{t}</a>'

def pagina(nome, titolo, descr, corpo, fine=True):
    r = '../' * nome.count('/')
    testo = corpo(r)
    sopra = testo.lstrip().startswith('<section class="fascia')  # la testata sta sopra il filmato di apertura
    nav = ''.join(f'<a href="{r}{u}"{" aria-current=page" if u == nome or (u == "servizi.html" and nome.startswith("servizi/")) or (u == "notizie.html" and nome.startswith("notizie/")) else ""}>{t}</a>' for u, t in VOCI)
    fondo = f'<div class="cielo">{video(r, "tramonto", "Tramonto su un vigneto toscano")}<div><h2>Parliamo del vostro terreno.</h2><a class="tel" href="tel:+390578707842">0578 707842</a></div></div>' if fine else ''
    doc = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descr)}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{r}foto/icona.png">
<link rel="preload" href="{r}font/rokkitt.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}stile.css">
<script src="{r}../shared/js/moto.js"></script>
<script src="{r}sito.js" defer></script>
</head>
<body{' class=sopra' if sopra else ''}>
<a class="salta" href="#contenuto">Vai al contenuto</a>
<header class="testa"><a class="logo" href="{r}index.html"><img src="{r}foto/logo.webp" width="304" height="80" alt="Agrisistema Andrea Frangiosa, pagina iniziale">{f'<img class="chiaro" src="{r}foto/logo-chiaro.webp" width="304" height="80" alt="">' if sopra else ''}</a>
<nav id="menu" aria-label="Principale">{nav}<a class="solo" href="{r}servizi/olivicoltura.html">Olivicoltura</a></nav>
<a class="bt" href="tel:+390578707842"><span>Chiamate lo&nbsp;</span>0578 707842</a><button class="apri" type="button" aria-expanded="false" aria-controls="menu">Menu</button></header>
<main id="contenuto">
{testo}
</main>
<footer class="piede">{fondo}
<div class="g"><div><img src="{r}foto/logo-chiaro.webp" width="304" height="80" alt="Agrisistema">Agrisistema Srl di Frangiosa Andrea<br>Via Basilicata, 53045 Gracciano<br>Montepulciano (Siena)<br>P. IVA 01305040527</div>
<div><a href="tel:+390578707842">0578 707842</a><a href="mailto:info@agrisistema.it">info@agrisistema.it</a><a href="{r}contatti.html">Chiedete un preventivo</a></div>
<div><a href="{r}servizi.html">Tutti i servizi</a><a href="{r}servizi/olivicoltura.html">Olivicoltura</a><a href="{r}calendario.html">Calendario dei lavori</a><a href="{r}notizie.html">Notizie</a></div>
<div><a href="https://www.facebook.com/agrisistema">Facebook</a><a href="https://www.youtube.com/@AgrisistemaIt">YouTube</a><a href="https://www.agrisistema.it/en/home">English</a><a href="{r}privacy.html">Privacy e cookie</a></div></div></footer>
</body>
</html>
'''
    p = os.path.join(OUT, nome); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(doc)

def link_serv(r, s): return f'{r}servizi/{s}.html'

def conto(r):
    return f'''<section class="sez creta" id="quante"><div class="conto"><div><h2>Quante barbatelle servono?</h2>
<form id="conto"><label for="c-ha">Superficie<output class="v" id="o-ha" for="c-ha">1,0 ettaro</output><input id="c-ha" name="ha" type="range" min="0.5" max="20" step="0.5" value="1"></label>
<label for="c-file">Distanza tra le file<output class="v" id="o-file" for="c-file">2,50 m</output><input id="c-file" name="file" type="range" min="1.8" max="3" step="0.05" value="2.5"></label>
<label for="c-fila">Distanza tra le viti<output class="v" id="o-fila" for="c-fila">0,80 m</output><input id="c-fila" name="fila" type="range" min="0.6" max="1.4" step="0.05" value="0.8"></label></form>
<dl class="esito"><div><dt>barbatelle</dt><dd id="e-viti">5.000</dd></div><div><dt>di filare</dt><dd id="e-metri">4,0 km</dd></div></dl>
<p class="nota">È un calcolo teorico, senza le capezzagne e le tare del campo. Il numero esatto lo definiamo con il sopralluogo.</p></div>
<figure>{img(r, "245", "Barbatelle appena piantate in file dritte")}<figcaption>Un impianto giovane: la distanza tra le file e tra le viti si decide prima di piantare.</figcaption></figure></div></section>'''

def mesi(r, h='h2'):
    bb = ''.join(f'<button type="button" data-n="{m}" aria-pressed="false">{m[:3].capitalize()}</button>' for m in MESI)
    ll = ''.join(f'<li data-m="{" ".join(map(str, m))}"><a href="{link_serv(r, s)}">{n}</a></li>' for n, s, m in CAL)
    return f'<div class="mesi" role="group" aria-label="Scegliete il mese">{bb}</div><div class="mese" aria-live="polite"><div><div class="slab" id="mese">In vigna</div><p class="grande">I lavori che seguiamo in questo mese.</p></div><ul class="lavori">{ll}</ul></div>'

STAGIONI = [  # (nome, foto, frase, mesi, lavori in CAL)
 ('Inverno', '43', 'La vigna dorme, le forbici no.', (12, 1, 2), ['Potatura secca', 'Prepotatura meccanica', 'Trinciatura dei residui', 'Estirpazione dei vecchi impianti']),
 ('Primavera', '47', 'Si piantano le barbatelle e si seguono i primi germogli.', (3, 4, 5), ['Impianto e trapianto', 'Armatura del vigneto', 'Concimazioni', 'Spollonatura']),
 ('Estate', '237', 'Luce e aria ai grappoli, giorno dopo giorno.', (6, 7, 8), ['Cimatura', 'Defogliatura', 'Difesa fitosanitaria', 'Diradamento']),
 ('Autunno', '57', 'Quando l’uva è pronta, siamo in campo.', (9, 10, 11), ['Vendemmia manuale', 'Vendemmia meccanica', 'Concimazioni']),
]

def home(r):
    filmato = {'preparare': 'Una macchina muove terra e sassi', 'piantare': 'Un trattore traccia le file, visto dall’alto', 'curare': 'Un filare di vite in estate', 'raccogliere': 'Grappoli maturi'}
    def fase(k, n, t):
        xx = [x for x in S if x['f'] == k]; primi = xx if len(xx) < 6 else xx[:4]
        return f'<div><a class="quadro" href="servizi.html#{k}">{video(r, "f-" + k, filmato[k])}<h3>{n}</h3></a><p>{t}</p><ul>' + ''.join(f'<li><a href="{link_serv(r, x["s"])}">{x["n"]}</a></li>' for x in primi) + (f'<li><a class="tutti" href="servizi.html#{k}">Tutti i {len(xx)} lavori</a></li>' if len(primi) < len(xx) else '') + '</ul></div>'
    lavori = {n: (s, m) for n, s, m in CAL}
    def stagione(n, f, t, mm, ll):
        assert all(set(lavori[l][1]) & set(mm) for l in ll), n
        return f'<div class="stagione">{img(r, f)}<div><h3>{n}</h3><p class="grande">{t}</p></div><ul>' + ''.join(f'<li><a href="{link_serv(r, lavori[l][0])}">{l}</a></li>' for l in ll) + '</ul></div>'
    return f'''{fascia(r, "hero", "Volo sopra un vigneto toscano, verso un casale con i cipressi", "Dal primo sasso<br>all’ultimo grappolo.", "Realizziamo e gestiamo vigneti e oliveti. Prepariamo il terreno, piantiamo la vigna, la seguiamo tutto l’anno e la vendemmiamo.", "h1", extra='<div class="azioni">' + bt("contatti.html", "Chiedete un sopralluogo") + bt("servizi.html", "Tutti i servizi", "b") + '</div>', c=" intera")}
<section class="sez"><div class="capo"><h2>Quattro fasi, dal terreno nudo alla vendemmia.</h2><p class="grande">Potete affidarci un solo lavoro oppure la gestione completa del vigneto.</p></div>
<div class="fasi">{"".join(fase(*f) for f in FASI)}</div></section>
<section class="meta vino">{img(r, "211")}<div><h2>Chi vi cura la vigna ne ha una sua.</h2><p class="grande">Andrea Frangiosa produce Vino Nobile di Montepulciano. Agrisistema nasce dalla sua esperienza e dalla passione che gli ha trasmesso il padre.</p><blockquote>«Un ottimo vino e un armonico olio sono l’espressione perfetta della passione e del rispetto che dedichiamo alla pianta e al suo terreno.»<cite>Andrea Frangiosa</cite></blockquote><div class="azioni">{bt("azienda.html", "Conoscete l’azienda", "b")}</div></div></section>
<section class="sez"><div class="capo"><h2>Il satellite tiene dritta la fila.</h2><p class="grande">Trapiantatrice e piantapali lavorano con guida GPS, l’apripista con il laser. Ogni vite e ogni palo finiscono dove li ha messi il progetto.</p></div>
<div class="gps"><figure>{img(r, "yt-VGKGguQNdoQ", "Trapiantatrice al lavoro in un vigneto nuovo")}<figcaption><b>Trapiantatrice Wagner</b>Le barbatelle vanno in terra con le radici intere.</figcaption></figure><figure>{img(r, "301")}<figcaption><b>Le mani sulle barbatelle</b>Gli operatori caricano la macchina, che le posa alla distanza giusta.</figcaption></figure>
<figure>{img(r, "297")}<figcaption><b>Pressa piantapali</b>Pali in squadro sul filare e sulle diagonali.</figcaption></figure><figure>{img(r, "282")}<figcaption><b>Livella laser</b>La pendenza giusta prima di piantare.</figcaption></figure><figure>{img(r, "299")}<figcaption><b>Guida satellitare</b>In cabina si vede la fila prima di farla.</figcaption></figure></div>
<div class="azioni">{bt("macchine.html", "Tutte le macchine")}{bt("servizi/trapianto-con-gps.html#quante", "Calcolate quante barbatelle servono", "c")}</div></section>
{fascia(r, "olivi", "Volo sopra un oliveto toscano", "E poi ci sono gli olivi.", "Potatura, concimazione, lavorazioni del terreno: seguiamo l’oliveto con la stessa cura della vigna.", extra='<div class="azioni">' + bt("servizi/olivicoltura.html", "Olivicoltura", "b") + '</div>')}
<section class="sez"><div class="capo"><h2>La vigna chiede lavoro dodici mesi l’anno.</h2><p class="grande">Ogni stagione ha i suoi interventi. <a href="calendario.html">Il calendario mese per mese</a></p></div>{"".join(stagione(*x) for x in STAGIONI)}</section>
<section class="raccolta" aria-label="La vendemmia">{img(r, "59")}{img(r, "314")}{img(r, "58")}</section>
<section class="sez scuro"><div class="capo"><h2>Guardateci lavorare.</h2><p class="grande">I nostri campi, le nostre macchine, la nostra gente. <a href="filmati.html">Tutti i 20 filmati</a></p></div>
<div class="pellicole">{film(r, "tw9sFRtRIxo", "Vendemmia meccanica vista dall’alto")}{film(r, "kX4Tyj6Q9wM", "Movimento terra")}{film(r, "VGKGguQNdoQ", "Trapianto con GPS")}{film(r, "ahGDj8E3dTg", "Cimatura")}{film(r, "l19KU5BqLO4", "Interceppo")}</div></section>'''

pagina('index.html', 'Agrisistema, realizzazione e gestione di vigneti e oliveti a Montepulciano', 'Dal primo sasso all’ultimo grappolo: Agrisistema prepara il terreno, pianta la vigna con guida GPS, la cura tutto l’anno e la vendemmia. Gracciano di Montepulciano, Siena.', home)

def azienda(r):
    return f'''{fascia(r, "colline", "Un vigneto toscano con le colline sullo sfondo", "Siamo nati in vigna.", "Agrisistema è un’iniziativa di Andrea Frangiosa, produttore di Vino Nobile di Montepulciano.", "h1")}
<section class="sez"><div class="due"><h2>Conosciamo il vostro lavoro perché è il nostro.</h2><div class="testo grande"><p>Andrea Frangiosa ha imparato il mestiere dal padre, nella propria azienda vitivinicola. Da quell’esperienza è nata Agrisistema, che oggi offre alle aziende agricole tutti i servizi per la viticoltura e l’olivicoltura.</p><p>Affianchiamo chi produce vino e olio dalla preparazione del terreno alla raccolta. Potete affidarci un solo lavoro oppure la gestione completa.</p></div></div></section>
<section class="raccolta" aria-label="Le squadre">{img(r, "206")}{img(r, "43")}{img(r, "301")}</section>
<section class="sez creta"><div class="tre"><div><h3>Il preventivo resta quello</h3><p>Vi diciamo prima quanto costa il lavoro, e quella cifra è certa.</p></div><div><h3>Arriviamo quando serve</h3><p>In vigna un intervento in ritardo costa caro. Organizziamo squadre e macchine per essere tempestivi.</p></div><div><h3>Un tecnico sempre in campo</h3><p>Il personale è qualificato, seguito ogni giorno dal titolare e da uno staff di tecnici specializzati.</p></div></div></section>
<section class="meta vino">{img(r, "57")}<div><h2>Lavoriamo dove nasce il Vino Nobile.</h2><p class="grande" style="margin-top:26px">La nostra sede è a Gracciano di Montepulciano. Da qui partono le squadre e le macchine per i vigneti e gli oliveti che ci affidate.</p></div></section>
<section class="sez"><div class="capo"><h2>Come prepariamo un vigneto</h2><p class="grande">Apripista, scavi e terra che si muove, in un filmato girato nei nostri cantieri.</p></div>{film(r, "kX4Tyj6Q9wM", "Opere di movimento terra per preparare i vigneti")}</section>'''
pagina('azienda.html', 'L’azienda | Agrisistema', 'Agrisistema nasce da Andrea Frangiosa, produttore di Vino Nobile di Montepulciano. Servizi per viticoltura e olivicoltura, preventivi certi e tecnici in campo.', azienda)

def scheda(r, x, c=''):
    return f'<a href="{link_serv(r, x["s"])}"{c}>{img(r, x["t"], "")}<h3>{x["n"]}</h3><p>{x["b"]}</p></a>'

def servizi(r):
    o = fascia(r, 'filari', 'Vigneto visto dall’alto', 'Tutta la vigna, un solo interlocutore.', 'Venti servizi in quattro fasi. Potete chiederci un singolo intervento o affidarci l’intero vigneto.', 'h1', True)
    o += '<nav class="ancore" aria-label="Le fasi">' + ''.join(f'<a href="#{k}">{n}</a>' for k, n, _ in FASI) + '<a href="#olivi">Olivi</a></nav>'
    for k, n, t in FASI:
        xx = [x for x in S if x['f'] == k]; resto = len(xx) % 3
        o += f'<section class="sez" id="{k}"><div class="capo"><h2>{n}</h2><p class="grande">{t}</p></div><div class="schede">' + ''.join(scheda(r, x, ' class="larga"' if (resto == 2 and i == 0) or (resto == 1 and i in (0, 3)) else '') for i, x in enumerate(xx)) + '</div></section>'
    return o + f'<div id="olivi">{fascia(r, "olivi", "Volo sopra un oliveto toscano", "Olivicoltura", OLIVI["b"], extra=chr(60) + "div class=azioni>" + bt("servizi/olivicoltura.html", "Che cosa facciamo", "b") + "</div>")}</div>'
pagina('servizi.html', 'Servizi per vigneti e oliveti | Agrisistema', 'I venti servizi di Agrisistema: movimento terra, impianto con GPS, armatura, potatura, cimatura, difesa, vendemmia manuale e meccanica, olivicoltura.', servizi)

DIALOGO = '<dialog aria-label="Foto ingrandita"><img src="data:," alt=""><button class="x" type="button">Chiudi</button><button class="prima" type="button">Precedente</button><button class="dopo" type="button">Successiva</button></dialog>'

def servizio(x, i):
    def corpo(r):
        fase = next(n for k, n, _ in FASI if k == x['f'])
        a, b = S[i - 1], S[(i + 1) % len(S)]
        o = f'<section class="serv"><div><nav class="briciole" aria-label="Percorso"><a href="{r}servizi.html">Servizi</a> / <a href="{r}servizi.html#{x["f"]}">{fase}</a></nav><h1>{x["n"]}</h1><p class="grande">{x["b"]}</p><div class="azioni">{bt(r + "contatti.html?lavoro=" + x["s"], "Chiedete un preventivo")}</div></div>{img(r, x["t"], pigra=False)}</section>'
        o += f'<section class="sez"><div class="due"><div class="testo grande">{"".join(f"<p>{p}</p>" for p in x["p"])}</div><div><ul class="punti">{"".join(f"<li>{l}</li>" for l in x["l"])}</ul>'
        if x['m']:
            o += '<h3 style="margin-top:38px">Quando si fa</h3><div class="dodici" role="img" aria-label="Periodo indicativo: ' + ', '.join(MESI[m - 1] for m in x['m']) + '">' + ''.join(f'<span{" class=si" if n + 1 in x["m"] else ""}>{m[:3]}</span>' for n, m in enumerate(MESI)) + '</div>'
        o += '</div></div></section>'
        if x.get('x'): o += '<section class="sez creta"><div class="tre">' + ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in x['x']) + '</div></section>'
        if x['v']: o += f'<section class="sez scuro"><h2 style="margin-bottom:36px">In campo</h2><div class="griglia2">' + ''.join(film(r, v, t) for v, t in x['v']) + '</div></section>'
        if x.get('calc'): o += conto(r)
        gg = [g for g in x['g'] if g != x['t']]
        if gg:
            o += '<section class="sez"><h2 style="margin-bottom:36px">I nostri cantieri</h2><div class="galleria">' + ''.join(f'<button type="button">{img(r, g, ALT.get(g) or f"{x["n"]}, foto {k + 1} di {len(gg)}")}</button>' for k, g in enumerate(gg)) + f'</div></section>{DIALOGO}'
        return o + f'<nav class="vicini" aria-label="Altri servizi"><a href="{a["s"]}.html">{img(r, a["t"], "")}<span>Prima<b>{a["n"]}</b></span></a><a href="{b["s"]}.html">{img(r, b["t"], "")}<span>Dopo<b>{b["n"]}</b></span></a></nav>'
    return corpo
for i, x in enumerate(S):
    pagina(f'servizi/{x["s"]}.html', f'{x["n"]} | Agrisistema', f'{x["b"]} {x["p"][0]}'[:300].rsplit('. ', 1)[0].rstrip('.') + '.', servizio(x, i))

def olivi(r):
    return f'''{fascia(r, "olivi", "Volo sopra un oliveto toscano", OLIVI["n"], OLIVI["b"], "h1", extra='<div class="azioni">' + bt(r + "contatti.html?lavoro=olivicoltura", "Chiedete un preventivo", "b") + '</div>')}
<section class="sez"><div class="due"><h2>Un olivo ben tenuto ripaga per generazioni.</h2><ul>{"".join(f'<li style="border-top:1px solid var(--riga);padding:18px 0 22px"><h3>{t}</h3><p style="margin-top:6px">{p}</p></li>' for t, p in OLIVI["l"])}</ul></div></section>
<section class="fascia bassa">{video(r, "olive", "Olive verdi sul ramo")}<div><h2>Dalla pianta all’olio.</h2><p class="grande">Un armonico olio nasce dal rispetto per la pianta e per il suo terreno. Diteci quanti olivi avete e in che stato sono: veniamo a vederli.</p></div></section>'''
pagina('servizi/olivicoltura.html', 'Olivicoltura | Agrisistema', 'Potatura, spollonatura, concimazione localizzata, controllo delle infestanti e lavorazioni del terreno per il vostro oliveto.', olivi)

def macchine(r):
    prima, resto = MACCHINE[:2], MACCHINE[2:]
    sc = lambda m: f'<a href="{link_serv(r, m[3])}">{img(r, m[2], "")}<h3>{m[0]}</h3><p>{m[1]}</p></a>'
    return f'''{fascia(r, "solchi", "Un trattore al lavoro visto dall’alto", "Macchine giuste, mani esperte.", "Tecnologia satellitare, laser e vendemmiatrici di ultima generazione, guidate da chi le usa ogni giorno.", "h1", True)}
<section class="sez"><div class="griglia2 schede" style="margin-bottom:clamp(26px,3vw,46px)">{"".join(map(sc, prima))}</div><div class="schede" id="altre">{"".join(map(sc, resto))}{f'<a href="{r}contatti.html" class="larga"><img src="{r}foto/153.webp" width="800" height="600" alt="" loading="lazy"><h3>Vi serve una macchina per un solo intervento?</h3><p>Chiamateci: veniamo con la macchina e con chi la sa usare.</p></a>'}</div></section>'''
pagina('macchine.html', 'Le macchine | Agrisistema', 'Trapiantatrice Wagner e piantapali con GPS, livella laser, vendemmiatrici Pellenc, cimatrici, defogliatrici e attrezzi interceppo.', macchine)

def calendario(r):
    cls = lambda s: 'p' if s in ('trapianto-con-gps', 'armatura-con-gps', 'preparazione-del-terreno', 'estirpazione-vecchi-impianti') else 'r' if s.startswith('vendemmia') else ''
    righe = ''.join(f'<tr class="{cls(s)}"><th scope="row"><a href="{link_serv(r, s)}">{n}</a></th>' + ''.join(f'<td>{f"<i></i><span class=salta>{MESI[k]}</span>" if k + 1 in m else ""}</td>' for k in range(12)) + '</tr>' for n, s, m in CAL)
    testa = ''.join(f'<th scope="col" aria-label="{m}"><b>{m[0].upper()}</b>{m[1:3]}</th>' for m in MESI)
    return f'''{fascia(r, "foglie", "Foglie di vite in controluce", "Dodici mesi in vigna.", "Il calendario dei lavori che seguiamo per voi, dalla potatura d’inverno alla vendemmia.", "h1", True)}
<section class="sez">{mesi(r)}</section>
<section class="sez" style="padding-top:0"><h2 style="margin-bottom:30px">Tutto l’anno</h2><p class="legenda"><span class="p"><i></i>Preparare e piantare</span><span><i></i>Curare</span><span class="r"><i></i>Raccogliere</span></p><table class="anno"><thead><tr><th scope="col">Lavoro</th>{testa}</tr></thead><tbody>{righe}</tbody></table><p class="nota">Periodi indicativi per la Toscana. Le date cambiano con l’annata, la varietà e l’altitudine: le decidiamo insieme, guardando la vigna.</p></section>'''
pagina('calendario.html', 'Calendario dei lavori in vigna | Agrisistema', 'Che cosa si fa in vigna mese per mese: potatura, impianto, concimazioni, cimatura, defogliatura e vendemmia.', calendario)

def filmati(r):
    vv, gia = [], set()
    for x in S:
        for v, t in x['v']:
            if v not in gia: gia.add(v); vv.append((x['f'], v, t))
    assert len(vv) == 20, len(vv)
    vv.sort(key=lambda z: z[1] != 'tw9sFRtRIxo')
    o = f'<section class="sez scuro"><div class="capo"><h1>Guardateci lavorare.</h1><p class="grande">Venti filmati girati nei nostri cantieri. Partono da YouTube quando li toccate.</p></div>{film(r, vv[0][1], vv[0][2])}</section>'
    for k, n, _ in FASI:
        q = [(v, t) for f, v, t in vv[1:] if f == k]
        if q: o += f'<section class="sez"><h2 style="margin-bottom:36px">{n}</h2><div class="{"griglia3" if len(q) > 2 else "griglia2"}">' + ''.join(film(r, v, t) for v, t in q) + '</div></section>'
    return o
pagina('filmati.html', 'Filmati | Agrisistema', 'Venti filmati di Agrisistema al lavoro: movimento terra, trapianto con GPS, interceppo, cimatura, difesa e vendemmia meccanica.', filmati)

def notizie(r):
    return '<section class="sez"><div class="capo"><h1>Notizie dalla vigna</h1><p class="grande">Novità sulle macchine e consigli per le stagioni.</p></div><div class="elenco">' + ''.join(f'<a href="notizie/{n[0]}.html">{img(r, n[3], "")}<div><small>{n[1]}</small><h2>{n[2]}</h2></div></a>' for n in NEWS) + '</div></section>'
pagina('notizie.html', 'Notizie | Agrisistema', 'Novità di Agrisistema e consigli su impianto, potatura, cimatura e gestione del vigneto.', notizie)
for n in NEWS:
    def corpo(r, n=n):
        s = PER[n[7]]
        o = f'<section class="serv"><div><nav class="briciole" aria-label="Percorso"><a href="{r}notizie.html">Notizie</a> / {n[1]}</nav><h1>{n[2]}</h1></div>{img(r, n[3], pigra=False)}</section><section class="sez"><div class="articolo testo grande">{"".join(f"<p>{p}</p>" for p in n[4])}<div class="azioni">{bt(link_serv(r, n[7]), s["n"])}</div></div></section>'
        if n[6]: o += f'<section class="sez" style="padding-top:0">{film(r, n[6], next(t for v, t in s["v"] if v == n[6]))}</section>'
        if n[5]: o += '<section class="sez" style="padding-top:0"><div class="galleria">' + ''.join(f'<button type="button">{img(r, g, ALT.get(g) or n[2])}</button>' for g in n[5]) + f'</div></section>{DIALOGO}'
        return o
    pagina(f'notizie/{n[0]}.html', f'{n[2]} | Agrisistema', n[4][0].replace('<b>', '').replace('</b>', '')[:200], corpo)

def contatti(r):
    lav = ''.join(f'<option data-s="{x["s"]}">{x["n"]}</option>' for x in S) + '<option data-s="olivicoltura">Olivicoltura</option><option data-s="lavoro">Vorrei lavorare con voi</option>'
    def c(i, t, tipo='text', req='', ex=''):
        et = t if req else t + ' (facoltativo)'
        q = f' required data-err="{req}" aria-describedby="{i}-e"' if req else ''
        return f'<label for="{i}">{et}<input id="{i}" name="{i}" type="{tipo}" data-n="{t}"{q} {ex}>' + (f'<span class="err" id="{i}-e"></span>' if req else '') + '</label>'
    return f'''<section class="serv"><div><h1>Raccontateci il vostro terreno.</h1><p class="grande">Diteci dove si trova, quanto è grande e che cosa vi serve. Vi richiamiamo per fissare il sopralluogo.</p><div class="azioni"><a class="bt" href="tel:+390578707842">Chiamate lo 0578 707842</a></div></div>{img(r, "239", "Vigneto in estate sulle colline", pigra=False)}</section>
<section class="sez"><div class="due"><dl class="recapiti"><dt>Telefono</dt><dd>{TEL}</dd><dt>Email</dt><dd><a href="mailto:info@agrisistema.it">info@agrisistema.it</a></dd><dt>Fax</dt><dd>0578 707828</dd><dt>Dove siamo</dt><dd>Via Basilicata<br>53045 Gracciano<br>Montepulciano (Siena)</dd><dt></dt><dd style="margin-top:-8px"><a class="bt" style="font:700 19px Hanken" href="https://www.google.com/maps/search/?api=1&amp;query=Agrisistema+Via+Basilicata+Gracciano+Montepulciano">Apri la mappa</a></dd></dl>
<form class="modulo" id="richiesta" novalidate>{c("nome", "Nome e cognome", req="Scrivete il vostro nome.", ex="autocomplete=name")}{c("azienda", "Azienda agricola", ex="autocomplete=organization")}{c("telefono", "Telefono", "tel", "Scrivete un numero a cui richiamarvi.", "autocomplete=tel")}{c("comune", "Comune del terreno")}{c("ettari", "Ettari", ex="inputmode=decimal")}
<label for="lavoro">Di che cosa avete bisogno?<select id="lavoro" name="lavoro" data-n="Lavoro"><option>Gestione completa del vigneto</option>{lav}</select></label>
<label class="w" for="note">Messaggio (facoltativo)<textarea id="note" name="note" rows="6" data-n="Messaggio"></textarea></label>
<div class="w"><button class="bt" type="submit">Preparate il messaggio</button><p class="nota" id="fatto" role="status">Il modulo apre un messaggio nel vostro programma di posta. Lo rileggete e lo inviate voi. <a href="privacy.html">Privacy</a></p></div></form></div></section>'''
pagina('contatti.html', 'Contatti e preventivi | Agrisistema', 'Agrisistema, Via Basilicata, Gracciano di Montepulciano (Siena). Telefono 0578 707842, info@agrisistema.it.', contatti)

def privacy(r):
    from aiuti import privacy as testo
    return '<section class="sez" style="padding-bottom:0"><h1>Privacy e cookie</h1></section>' + testo('Agrisistema Srl di Frangiosa Andrea, Via Basilicata, 53045 Gracciano di Montepulciano (SI), P. IVA 01305040527.', '<a href="mailto:info@agrisistema.it">info@agrisistema.it</a>').replace('class="largo testo" style="padding-bottom:var(--aria)"', 'class="sez privacy"').replace("l'uso", 'l’uso').replace('I collegamenti a siti esterni', 'I filmati si caricano da YouTube solo quando li fate partire. I collegamenti a siti esterni')
pagina('privacy.html', 'Privacy e cookie | Agrisistema', 'Informazioni su privacy e cookie del sito Agrisistema.', privacy, False)

for a, b in (('agrisistema.css', 'stile.css'), ('agrisistema.js', 'sito.js')): shutil.copyfile(os.path.join(QUI, a), os.path.join(OUT, b))
