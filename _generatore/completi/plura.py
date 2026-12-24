"""Sito completo di Plura Design. Uso: python3 _generatore/completi/plura.py (dalla radice del repository).
Nessuna animazione: foto e filmati. Fonti e dati da confermare: plura-design.md. Foto: plura_foto.py."""
import os
from telaio import Sito, ico, campo, QUI
from aiuti import Aiuti, privacy, leggi
from plura_dati import MARCHI, PER, FOTO_MURO, GESTI, TEAM, CAT
from PIL import Image

LOGO = leggi('plura_logo.svg')
SHOW, SEDE = 'showroomneff.firenze@pluradesign.it', 'info@pluradesign.it'
MAPPA_F = 'https://www.google.com/maps/search/?api=1&query=Via+del+Proconsolo+1+Firenze'
MAPPA_P = 'https://www.google.com/maps/search/?api=1&query=Via+Piemonte+18+Poggibonsi'
MENU = [('Showroom', 'showroom/'), ('Marchi', 'marchi/', [(m['n'], f"marchi/{m['s']}/", '') for m in MARCHI] + [('Tutti i marchi', 'marchi/', '')]), ('Prodotti', 'prodotti/'),
        ('Esperienze', '', [('Tutte le esperienze', 'esperienze/', ''), ('Cooking class', 'cooking-class/', ''), ('Eventi privati e aziendali', 'eventi/', ''), ('Corsi per rivenditori', 'rivenditori/#corsi', '')]),
        ('Per chi', '', [('Privati', 'privati/', 'Stai rifacendo la cucina'), ('Architetti', 'architetti/', 'Hai un progetto da completare'), ('Rivenditori', 'rivenditori/', 'Vendi cucine ed elettrodomestici')]),
        ('Azienda', '', [('Chi siamo', 'azienda/', ''), ('Le persone', 'team/', ''), ('Contatti', 'contatti/', '')])]

def piede(s):
    l = lambda v: ''.join(f'<li><a href="{s.u(p)}">{t}</a></li>' for t, p in v)
    return f'''<footer class="piede"><div class="largo"><div class="due-sedi">
<address><h2>Firenze, lo showroom</h2><p>Via del Proconsolo 1, angolo via Dante Alighieri<br>50122 Firenze</p><p><a href="tel:+390550121062">055 0121062</a><br><a href="mailto:{SHOW}">{SHOW}</a></p><p>Da martedì a sabato, 10-19.<br>Il lunedì su appuntamento.</p></address>
<address><h2>Poggibonsi, la sede</h2><p>Via Piemonte 18<br>53036 Poggibonsi (Siena)</p><p><a href="tel:+390577933802">0577 933802</a><br><a href="mailto:{SEDE}">{SEDE}</a></p></address></div>
<div class="fondo"><a class="logo" href="{s.u()}">{LOGO}</a><ul>{l([('Showroom', 'showroom/'), ('Marchi', 'marchi/'), ('Prodotti', 'prodotti/'), ('Esperienze', 'esperienze/')])}</ul><ul>{l([('Privati', 'privati/'), ('Architetti', 'architetti/'), ('Rivenditori', 'rivenditori/'), ('Contatti', 'contatti/')])}</ul>
<ul><li><a href="https://www.instagram.com/pluradesignofficial">Instagram</a></li><li><a href="https://www.facebook.com/profile.php?id=61553589811711">Facebook</a></li><li><a href="https://www.linkedin.com/company/plura-design/">LinkedIn</a></li><li><a href="{s.u('privacy/')}">Privacy e cookie</a></li></ul></div>
<small>Plura Design S.r.l. P. IVA 01310710528. Capitale sociale 10.000 euro.</small></div></footer>'''

S = Sito('plura-design', 'Plura Design', '#005dac', 'P', leggi('plura.css'), leggi('plura.js'), MENU, piede, lambda s: LOGO,
         lambda s: f'<a class="btn" href="{s.u("contatti/")}">Prenota una visita</a>', 'redhatdisplay.woff2',
         {'@type': 'HomeAndConstructionBusiness', 'name': 'Plura Design S.r.l.', 'telephone': '+39 0577 933802', 'email': SEDE, 'vatID': 'IT01310710528', 'foundingDate': '2011',
          'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Piemonte 18', 'postalCode': '53036', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'addressCountry': 'IT'},
          'department': {'@type': 'Store', 'name': 'Neff Collection Showroom Firenze', 'telephone': '+39 055 0121062', 'email': SHOW, 'openingHours': 'Tu-Sa 10:00-19:00',
                         'address': {'@type': 'PostalAddress', 'streetAddress': 'Via del Proconsolo 1', 'postalCode': '50122', 'addressLocality': 'Firenze', 'addressRegion': 'FI', 'addressCountry': 'IT'}}})
A = Aiuti(S)
GRUPPI = {'voci': 0}

def logo_m(m):
    f = f"marchi-loghi/{m['s']}.{m['logo']}"
    dim = ''
    if m['logo'] == 'webp':
        w, h = Image.open(os.path.join(S.dir, f)).size; dim = f' width="{w}" height="{h}"'
    return f'<img class="lm lm-{m["s"]}" src="{S.up}{f}"{dim} alt="{m["n"]}" loading="lazy">'
def media(a, alt, sub=False):
    t, n = a.split(':')
    return A.video(n, alt) if t == 'v' else A.img(n, alt, '100vw', subito=sub)
def scena(fondo, h1, testo, azioni='', c=''):
    """Apertura a tutta larghezza con il testo sopra l'immagine."""
    return f'<section class="scena {c}"><div class="fondo-s">{fondo}</div><div class="largo sopra"><h1>{h1}</h1><p>{testo}</p>{f"<div class=fila>{azioni}</div>" if azioni else ""}</div></section>'
def striscia(m, alt, didascalia='', c=''):
    return f'<figure class="striscia {c}">{media(m, alt)}{f"<figcaption class=largo>{didascalia}</figcaption>" if didascalia else ""}</figure>'
def coppia(testo, m, alt, inv=False, c=''):
    return f'<section class="largo sez"><div class="duo {"inv" if inv else ""} {c}"><div class="t">{testo}</div><div class="m">{media(m, alt)}</div></div></section>'
def muro():
    """Parete dei marchi: logo e foto alternati, come le cementine del bancone di Firenze."""
    return '<ul class="muro">' + ''.join(f'<li><a href="{S.u("marchi/" + m["s"] + "/")}"><span class="tl">{logo_m(m)}</span><span class="tf">{A.img(FOTO_MURO[m["s"]], "", "(max-width:700px) 50vw, 17vw")}</span></a></li>' for m in MARCHI) + '</ul>'
def elenca(v): return ' e '.join([', '.join(v[:-1]), v[-1]] if len(v) > 1 else v)
def nomi(v): return elenca([f'<a href="{S.u("marchi/" + x + "/")}">{PER[x]["n"]}</a>' for x in v])
def invito(t='Vieni a cucinare con noi', x='Dicci quando passi: ti aspettiamo in via del Proconsolo con i forni accesi.'):
    return f'<section class="invito"><div class="largo"><h2>{t}</h2><div><p>{x}</p><div class="fila">{A.btn("contatti/", "Prenota una visita", "bianco")}<a class="btn filo-b" href="tel:+390550121062">055 0121062</a></div></div></div></section>'
def gesti():
    return '<ul class="gesti">' + ''.join(f'<li>{A.video(v, d)}<a href="{S.u("prodotti/")}#{i}"><h3>{t}</h3><p>{f}</p></a></li>' for i, t, v, d, f, _, _ in GESTI) + '</ul>'

VAPORE = [('piano', 'Nel piano', 'Il vapore scende', 'La presa d’aria è dentro il piano cottura. Cattura il vapore appena esce dalla pentola e lo porta sotto il mobile. Sopra non resta niente: è la scelta giusta per un’isola o davanti a una finestra.', ['neff', 'gaggenau', 'falmec']),
          ('mensola', 'Nella mensola', 'Il vapore sale poco', 'La cappa è nascosta in una mensola di legno o di metallo, con la luce sul piano di lavoro. Il vapore fa poca strada e sopra puoi appoggiare quello che usi ogni giorno.', ['falmec']),
          ('soffitto', 'A soffitto', 'Il vapore sale fino in cima', 'La cappa è a filo del soffitto e quasi non si vede. Il vapore fa più strada, quindi serve una superficie più ampia del piano cottura: conviene deciderlo prima di chiudere il controsoffitto.', ['falmec', 'gaggenau'])]
def vapore():
    """Sezione animata: come lavora l'aspirazione nelle tre posizioni."""
    t = ('<pattern id="cem" width="104" height="104" patternUnits="userSpaceOnUse"><rect width="104" height="104" fill="#e6ddd0"/><path d="M0 0h52v52H0z" fill="#c98a63"/><path d="M0 0l52 52H0z" fill="#e6ddd0"/><path d="M52 52h52v52H52z" fill="#44596b"/><circle cx="78" cy="78" r="17" fill="#e6ddd0"/><circle cx="78" cy="78" r="8" fill="#c98a63"/><path d="M52 0h52L78 26zM52 52h52L78 26z" fill="#8fa9b8"/><path d="M0 52q26 0 26 26T52 104H0z" fill="#d8b36a"/></pattern>')
    svg = (f'<svg viewBox="-1400 0 4000 620" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>{t}</defs><rect x="-1400" width="4000" height="620" fill="#3c4a55"/><path d="M-1400 0h4000v26h-4000z" fill="#dfe6ea"/>'
           '<g class="m-soffitto"><path d="M450 8h300v26H450z" fill="#fff"/><path d="M470 28h260v6H470z" fill="#10181e"/></g>'
           '<g class="m-mensola"><path d="M400 168h400v24H400z" fill="#b98352"/><path d="M430 192h340v5H430z" fill="#ffe9b8"/><path d="M440 122h34v46h-34z" fill="#d8b36a"/><path d="M486 104h20v64h-20z" fill="#7f9c5b"/><path d="M690 140h70v28h-70z" fill="#e6ddd0"/><path d="M700 130h50v10h-50z" fill="#8fa9b8"/></g>'
           '<path d="M300 462h600v158H300z" fill="url(#cem)"/><path d="M280 438h640v26H280z" fill="#c4915d"/><path d="M500 434h290v7H500z" fill="#10181e"/>'
           '<g class="m-piano"><path d="M712 432h40v10h-40z" fill="#9fb0bc"/><path d="M718 464h28v112H470v-26h248z" fill="#10181e" opacity=".88"/><path d="M430 532h64v62h-64z" fill="#10181e"/><path d="M440 544h44M440 556h44M440 568h44M440 580h44" stroke="#9fb0bc" stroke-width="3"/></g>'
           '<path d="M532 392h136v30q0 12-12 12H544q-12 0-12-12z" fill="#0b1116"/><path d="M526 387h148v8H526z" fill="#9fb0bc"/><path d="M510 402h22v9h-22zM668 402h22v9h-22z" fill="#9fb0bc"/></svg>')
    b = ''.join(f'<button type="button" value="{k}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n, *_ ) in enumerate(VAPORE))
    x = ''.join(f'<div data-testo="{k}"{" hidden" if i else ""}><h3>{h}</h3><p>{p}</p><p class="chi">{"Lo fanno" if len(m) > 1 else "Lo fa"} {nomi(m)}.</p></div>' for i, (k, _, h, p, m) in enumerate(VAPORE))
    return f'<section class="vapore"><div class="largo">{A.capo("Dove va il vapore?", "In una cucina aperta è la prima domanda da farsi. Ci sono tre risposte: guardale lavorare.")}<div class="modi" role="group" aria-label="Posizione dell’aspirazione">{b}</div></div><div class="cucina" data-modo="piano">{svg}<canvas aria-hidden="true"></canvas></div><div class="largo testi" aria-live="polite">{x}</div></section>'

# ------------------------------------------------------------ home
def home():
    porte = [('privati/', 'tavolata', 'Ospiti sedute alla lunga tavola dello showroom', 'Privati', 'Stai pensando alla cucina nuova. Tocchi, accendi, chiedi e ti fai un’idea chiara prima di decidere.'),
             ('architetti/', 'gaggenau-4', 'Isola in pietra scura in una casa aperta sul bosco', 'Architetti', 'Porti un progetto. Trovi dodici marchi da combinare e qualcuno che ne conosce misure e limiti.'),
             ('rivenditori/', 'corso', 'Rivenditori seduti a un corso nello showroom', 'Rivenditori', 'Vendi cucine. Hai alle spalle una rete commerciale, corsi e uno showroom da usare.')]
    return (scena(A.video('fiamma', 'Verdure saltate in padella sulla fiamma'), 'Prima si cucina.<br>Poi si sceglie.', 'A Firenze gli elettrodomestici di alta gamma si provano dal vivo, a due passi da Piazza della Signoria.', A.btn('contatti/', 'Prenota una visita', 'bianco') + A.btn('showroom/', 'Lo showroom', 'filo-b'), 'alta')
     + f'<section class="largo sez manifesto"><p>Siamo il distributore ufficiale di <a href="{S.u("marchi/neff/")}">Neff</a> e <a href="{S.u("marchi/gaggenau/")}">Gaggenau</a> per la Toscana. Accanto a loro abbiamo scelto altri dieci marchi per cuocere, aspirare, lavare, raffreddare e stappare.</p></section>'
     + gesti() + vapore()
     + f'<section class="sez sala"><div class="largo testa-sala"><h2>Una cucina aperta sulla strada</h2><div><p class="intro">Il Neff Collection Showroom sta in via del Proconsolo, nel centro di Firenze. C’è una tavola lunga per sedersi, un bancone per provare e, al piano di sotto, una cucina con sei postazioni.</p>{A.va("showroom/", "Entra nello showroom")}</div></div>'
     + f'<div class="tre-foto"><figure>{A.img("sala", "Lo showroom di Firenze: la tavola apparecchiata, il bancone di cementine e il pavimento di vetro", "(max-width:900px) 100vw, 66vw")}</figure><figure>{A.img("piastrelle", "Il bancone rivestito di cementine colorate, con due sgabelli in legno", "(max-width:900px) 50vw, 33vw")}</figure><figure>{A.img("chef", "Due cuochi impiattano nella cucina dello showroom", "(max-width:900px) 50vw, 33vw")}</figure></div></section>'
     + f'<section class="scavi">{A.img("scavi", "I resti antichi sotto il pavimento di vetro dello showroom", "100vw")}<div class="largo"><h2>Sotto il vetro, un’altra Firenze</h2><p>Una parte del pavimento è di vetro. Sotto si vedono le pietre antiche venute alla luce con gli scavi, lungo la strada che segue le mura orientali della Florentia romana.</p></div></section>'
     + f'<section class="sez"><div class="largo">{A.capo("Dodici marchi, una parete", "Ognuno ha scelto di fare bene una cosa. Noi li conosciamo tutti e ti aiutiamo a metterli insieme.")}</div>{muro()}</section>'
     + '<section class="largo sez su"><h2 class="h-porte">Da dove cominci?</h2><ul class="porte">' + ''.join(f'<li><a href="{S.u(p)}"><span class="foto">{A.img(i, al, "(max-width:820px) 92vw, 31vw")}</span><h3>{t}</h3><p>{x}</p></a></li>' for p, i, al, t, x in porte) + '</ul></section>'
     + scena(A.video('impiatto', 'Un cuoco rifinisce un piatto con le mani'), 'Si impara a tavola', 'Cooking class con gli chef, cene private, incontri aziendali e corsi per chi vende. Lo showroom si accende anche di sera.', A.btn('esperienze/', 'Le esperienze', 'bianco'), 'media').replace('<h1>', '<h2>').replace('</h1>', '</h2>')
     + coppia(f'<h2>È cominciato tutto da un’amicizia</h2><p>Quella tra Angelo Moni, imprenditore, e Marco Bucciarelli, che negli elettrodomestici lavorava da trent’anni. Nel 2011 hanno fondato Plura Design a Poggibonsi. Oggi la guidano Marco Bucciarelli e Caterina Moni.</p>{A.va("azienda/", "La nostra storia")}', 'f:amici', 'Quattro persone sorridono in cucina durante una serata nello showroom')
     + invito())
S.pagina('', 'Plura Design | Elettrodomestici di alta gamma in Toscana, showroom a Firenze', 'Distributore ufficiale Neff e Gaggenau per la Toscana. A Firenze, in via del Proconsolo, gli elettrodomestici da incasso si provano dal vivo.', home, c='su')

# ------------------------------------------------------------ showroom
def showroom():
    gal = [('forni', 'La parete dei forni, davanti alla vetrina'), ('muschio', 'La parete di muschio accanto al pavimento di vetro'), ('tavolo', 'La tavola apparecchiata con piatti colorati'), ('colonna', 'Cantina, macchina del caffè e piano a induzione'), ('accoglienza', 'L’ingresso con la tavola pronta per una serata'), ('dettaglio', 'Forni a scomparsa e piano a induzione'), ('apparecchiata', 'La tavola con i fiori, prima di un laboratorio'), ('bancone', 'Il piano di lavoro in legno e la parete di muschio'), ('festa', 'Ospiti al bancone durante un’inaugurazione')]
    return (scena(A.img('sala', 'Lo showroom di Firenze visto dall’ingresso', '100vw', subito=True), 'La nostra cucina a Firenze', 'Il Neff Collection Showroom, in via del Proconsolo 1. Dal 2024 è il posto dove gli elettrodomestici si accendono prima di comprarli.', A.btn('contatti/', 'Prenota una visita', 'bianco'), 'alta')
     + f'<section class="largo sez pratico">{A.dl([("Dove", f"Via del Proconsolo 1, angolo via Dante Alighieri, Firenze. <a href={chr(34)}{MAPPA_F}{chr(34)}>Apri la mappa</a>"), ("Quando", "Da martedì a sabato, dalle 10 alle 19. Il lunedì su appuntamento."), ("Telefono", "<a href=tel:+390550121062>055 0121062</a>"), ("Email", f"<a href=mailto:{SHOW}>{SHOW}</a>")])}</section>'
     + coppia('<h2>Social kitchen</h2><p>Una tavola lunga, sedie tutte diverse, piatti di ogni colore. È il posto in cui ci si siede, si assaggia e si parla di cucina. Neff la chiama social table: per noi è la tavola di casa, un po’ più grande.</p>', 'f:tavolo-alto', 'La tavola lunga in legno con sedie colorate e lampadine', c='verticale')
     + coppia('<h2>Area bistrot</h2><p>Un bancone ampio, rivestito di cementine, con forni e piani a induzione pronti all’uso. Ti accomodi sullo sgabello e provi dal vivo le funzioni della gamma Neff Collection, con qualcuno accanto che risponde alle domande.</p>', 'f:bistrot', 'Il bancone di cementine, i forni e la parete di muschio', True)
     + striscia('v:brindisi', 'Due calici di vino rosso si toccano sopra i piatti')
     + coppia(f'<h2>Area training</h2><p>Si scende una scala e si arriva sotto le volte. Qui c’è una cucina attiva con sei postazioni, dove rivenditori e appassionati imparano a usare le tecnologie Neff cucinando.</p>{A.va("esperienze/", "Che cosa succede qui")}', 'f:training', 'La cucina con sei postazioni sotto la volta bianca')
     + f'<section class="scavi">{A.img("scavi", "I resti antichi conservati sotto lo showroom", "100vw")}<div class="largo"><h2>Cammini sopra la storia</h2><p>Via del Proconsolo segue il lato orientale delle mura della Florentia romana. Nell’edificio all’angolo con via Dante gli scavi hanno riportato alla luce strutture antiche: dal nostro pavimento di vetro le vedi sotto i tuoi piedi.</p></div></section>'
     + f'<section class="largo sez">{A.capo("Dentro lo showroom")}{A.gal(gal)}</section>' + invito('Passa a trovarci', 'Se ci dici prima che cosa ti interessa, prepariamo la postazione giusta.'))
S.pagina('showroom/', 'Showroom Neff Collection a Firenze', 'Neff Collection Showroom di Firenze, via del Proconsolo 1: social kitchen, area bistrot e cucina con sei postazioni. Da martedì a sabato, 10-19.', showroom, c='su')

# ------------------------------------------------------------ prodotti
def prodotti():
    o = A.titolo('Cinque gesti, dodici marchi', 'Una cucina si costruisce partendo da quello che ci farai. Scegli il gesto, poi guarda chi lo fa meglio.', [('Prodotti', '')], '<nav class="salti" aria-label="Gesti">' + ''.join(f'<a href="#{g[0]}">{g[1]}</a>' for g in GESTI) + '</nav>')
    for i, t, v, d, f, x, mm in GESTI:
        o += f'<section class="gesto" id="{i}">{A.video(v, d)}<div class="largo"><h2>{t}</h2><div><p class="intro">{x}</p><ul class="loghi">' + ''.join(f'<li><a href="{S.u("marchi/" + k + "/")}">{logo_m(PER[k])}</a></li>' for k in mm) + '</ul></div></div></section>'
    return o + invito('Il gesto si prova meglio dal vivo', 'Nello showroom di Firenze trovi la gamma Neff Collection accesa. Per gli altri marchi ti diciamo noi dove vederli.')
S.pagina('prodotti/', 'Forni, piani, cappe, lavelli e cantinette', 'Elettrodomestici da incasso, lavelli e miscelatori divisi per gesto: cuocere, aspirare, lavare, raffreddare, stappare.', prodotti)

# ------------------------------------------------------------ marchi
def marchi():
    r = [('Alta specializzazione', 'Ogni azienda si concentra su un tipo di prodotto e ci mette tutto quello che sa.'), ('Innovazione', 'Ricercatori e progettisti portano nelle case tecnologie nate per le cucine professionali.'), ('Ascolto', 'I prodotti rispondono anche alle richieste più particolari, compreso il su misura.'), ('Assistenza', 'La garanzia e il servizio dopo la vendita sono delle case madri, e ti seguono nel tempo.')]
    return (A.titolo('I marchi', 'Dodici aziende della fascia alta, tedesche e italiane. Di Neff e Gaggenau siamo distributori ufficiali per la Toscana.', [('Marchi', '')])
     + muro() + striscia('v:taglio', 'Un cuoco taglia la carne su un piano nero, tra verdure fresche')
     + f'<section class="largo sez">{A.capo("Perché proprio questi")}<ul class="quattro">' + ''.join(f'<li><h3>{t}</h3><p>{x}</p></li>' for t, x in r) + '</ul></section>' + invito())
S.pagina('marchi/', 'I marchi', 'Gaggenau, Neff, Bosch, Falmec, Foster, Gessi, Irinox, Mavesteel, Nevada, Steel, Tasca e Vittinox in Toscana con Plura Design.', marchi)

def scheda(k):
    m, pre, suc = MARCHI[k], MARCHI[k - 1], MARCHI[(k + 1) % len(MARCHI)]
    g = [x for x in GESTI if m['s'] in x[6]]
    extra = {'irinox': ('v:acqua', 'Acqua versata in un bicchiere, in una cucina luminosa'), 'mavesteel': ('v:insalata', 'Mani che lavano l’insalata sotto l’acqua corrente'), 'vittinox': ('v:taglio', 'Un cuoco lavora la carne sul piano'), 'gaggenau': ('v:frutti', 'Cozze e vongole che cuociono in padella'), 'neff': ('v:pane', 'Due pani che crescono nel forno'), 'falmec': ('v:fumo', 'Un cuoco salta la pasta in padella tra il vapore'), 'foster': ('v:fiamma', 'Verdure saltate sulla fiamma'), 'tasca': ('v:insalata', 'Mani che lavano l’insalata sotto l’acqua corrente')}.get(m['s'])
    docs = ''.join(f'<li><a class="va" href="{CAT}{f}" target="_blank" rel="noopener">{t} (PDF, {mb} MB){ico("doc")}</a></li>' for t, f, mb in m['k'])
    foto = '<div class="largo coppia-foto n%d">' % len(m['f']) + ''.join(f'<figure>{A.img(n, t, "(max-width:820px) 92vw, 46vw")}</figure>' for n, t in m['f']) + '</div>' if m['f'] else ''
    return (f'<section class="largo titolo tm">{S.briciole([("Marchi", "marchi/"), (m["n"], "")])}<div class="riga-m"><h1><small>{m["n"]}</small>{m["h"]}</h1>{logo_m(m)}</div></section>'
     + striscia(m['a'], m['alt'])
     + f'<section class="largo sez scheda"><div class="testo-m">' + ''.join(f'<p>{x}</p>' for x in m['p']) + f'<div class="fila">{A.btn("contatti/", "Chiedi di " + m["n"])}</div></div><aside><h2>Che cosa trovi</h2>{A.lista(m["c"])}<ul class="docs">{docs}<li><a class="va" href="{m["w"]}" target="_blank" rel="noopener">Sito ufficiale {m["n"]}{ico("freccia")}</a></li></ul></aside></section>'
     + foto + (striscia(*extra) if extra else '<div class="spazio"></div>')
     + f'<section class="largo sez legami"><p>{m["n"]} serve per {elenca(["<a href=%s%s#%s%s>%s</a>" % (chr(34), S.u("prodotti/"), x[0], chr(34), x[1].lower()) for x in g])}.</p><nav aria-label="Altri marchi"><a href="{S.u("marchi/" + pre["s"] + "/")}"><small>Marchio precedente</small>{pre["n"]}</a><a href="{S.u("marchi/" + suc["s"] + "/")}"><small>Marchio successivo</small>{suc["n"]}</a></nav></section>')
for k, m in enumerate(MARCHI):
    S.pagina(f"marchi/{m['s']}/", f"{m['n']} in Toscana", m['d'], lambda k=k: scheda(k), briciole=[('Marchi', 'marchi/'), (m['n'], '')])

# ------------------------------------------------------------ esperienze
def esperienze():
    v = [('cooking-class/', 'laboratorio', 'Un laboratorio attorno alla tavola dello showroom', 'Cooking class', 'Gli chef cucinano con te e ti insegnano a usare forni e piani al meglio.'), ('eventi/', 'servizio', 'Ospiti al bancone durante una serata', 'Eventi privati e aziendali', 'Cene, riunioni, presentazioni: la sala è tua, la cucina è accesa.'), ('rivenditori/#corsi', 'corso', 'Rivenditori a un corso di formazione', 'Corsi per rivenditori', 'Formazione e live cooking riservati ai partner Neff Collection e Gaggenau.')]
    return (scena(A.video('salto', 'Verdure saltate in una padella avvolta dalle fiamme'), 'Qui la cucina si usa', 'Uno showroom di elettrodomestici, di solito, si guarda. Il nostro si riempie di gente che cucina.', '', 'alta')
     + '<section class="largo sez"><ul class="porte">' + ''.join(f'<li><a href="{S.u(p)}"><span class="foto">{A.img(i, al, "(max-width:820px) 92vw, 31vw")}</span><h2>{t}</h2><p>{x}</p></a></li>' for p, i, al, t, x in v) + '</ul></section>'
     + f'<section class="largo sez su">{A.capo("Serate passate")}{A.gal([("risotto", "Risotto al bancone dello showroom"), ("gruppo", "Foto di gruppo dietro il bancone"), ("chef-2", "Uno chef rifinisce gli antipasti"), ("festa", "La sala piena durante una serata"), ("tavolata", "Ospiti a tavola durante un laboratorio"), ("brindisi-foto", "Un brindisi nella cucina dello showroom")])}</section>' + invito('Realizziamo qualcosa insieme', 'Raccontaci l’idea: una cena, un corso, una presentazione. Al resto pensiamo noi.'))
S.pagina('esperienze/', 'Cooking class, eventi e corsi a Firenze', 'Nello showroom Plura Design di Firenze: cooking class con gli chef, eventi privati e aziendali, corsi per rivenditori.', esperienze, c='su')

S.pagina('cooking-class/', 'Cooking class a Firenze', 'Cooking class con chef nello showroom di via del Proconsolo a Firenze, in una cucina attiva con sei postazioni.', lambda: (
    A.titolo('Cooking class', 'Una cucina attiva con sei postazioni, gli chef accanto e le mani in pasta.', [('Esperienze', 'esperienze/'), ('Cooking class', '')], f'<div class="fila">{A.btn("contatti/", "Chiedi le prossime date")}</div>')
    + striscia('v:tavola', 'Una coppia prepara la tavola mentre in cucina si cucina')
    + coppia('<h2>Come funziona</h2><p>Gli chef ti guidano tra ricette, tecniche e tendenze della cucina di oggi, con consigli da professionisti che poi ritrovi a casa. Intanto prendi confidenza con il vapore, l’induzione e i programmi automatici.</p><p>Le lezioni si tengono nell’area training, al piano inferiore dello showroom.</p>', 'f:chef', 'Due chef impiattano nella cucina dello showroom')
    + coppia('<h2>Per chi è</h2><p>Per chi ama cucinare, per chi vuole cominciare e per chi ha appena comprato un forno nuovo e ne usa solo due funzioni. Se siete un gruppo, scrivicelo: troviamo la formula adatta.</p>', 'f:laboratorio', 'Partecipanti al lavoro attorno alla tavola dello showroom', True)
    + invito('Quando si cucina?', 'Il calendario cambia durante l’anno. Scrivici e ti diciamo le prossime date e i posti liberi.')), briciole=[('Esperienze', 'esperienze/'), ('Cooking class', '')])
S.pagina('eventi/', 'Eventi privati e aziendali a Firenze', 'Cene private, riunioni ed eventi aziendali nello showroom Plura Design, nel centro di Firenze.', lambda: (
    A.titolo('Eventi privati e aziendali', 'Una sala nel centro di Firenze, con la cucina già accesa.', [('Esperienze', 'esperienze/'), ('Eventi', '')], f'<div class="fila">{A.btn("contatti/", "Parlaci del tuo evento")}</div>')
    + striscia('f:sera', 'Lo showroom illuminato durante una serata, visto da via del Proconsolo')
    + coppia('<h2>Una cena, una riunione, una presentazione</h2><p>Lo spazio si presta a una cena tra pochi, a un incontro di lavoro o a una serata con i clienti. Ti aiutiamo a organizzare ogni dettaglio, dalla disposizione della sala alla cucina.</p>', 'f:accoglienza', 'La tavola lunga apparecchiata per una serata')
    + coppia('<h2>Due piani, due atmosfere</h2><p>Di sopra la tavola, il bancone e le vetrine sulla strada. Di sotto le volte, le sedute per una platea e uno schermo per le presentazioni.</p>', 'f:aula', 'La sala al piano inferiore, sotto le volte, con le sedie pronte', True)
    + striscia('v:brindisi', 'Due calici si toccano sopra i piatti')
    + invito('Dicci la data', 'Quante persone siete e che cosa volete fare: ti rispondiamo con una proposta.')), briciole=[('Esperienze', 'esperienze/'), ('Eventi', '')])

# ------------------------------------------------------------ per chi
S.pagina('privati/', 'Per chi sta scegliendo la cucina', 'Stai rifacendo la cucina? A Firenze provi forni e piani prima di sceglierli, con una consulenza tecnica.', lambda: (
    A.titolo('Stai per scegliere la cucina', 'Un forno resta con te per molti anni. Un’ora per provarlo è ben spesa.', [('Privati', '')], f'<div class="fila">{A.btn("contatti/", "Prenota una visita")}</div>')
    + striscia('v:forno', 'Un pollo si dora nel forno, visto dall’interno')
    + f'<section class="largo sez">{A.capo("Come ti aiutiamo")}{A.fasi([("Vieni a Firenze", "Porta le misure, una piantina o anche solo un’idea. Parliamo di come cucini, di quanti siete e di quanto spazio hai."), ("Provi", "Accendi il forno, sposti le pentole sull’induzione, ascolti quanto fa rumore la cappa. Le domande vengono da sole."), ("Scegli con calma", "Ti indichiamo i modelli adatti e il rivenditore con cui completare la cucina, in tutta la Toscana.")])}</section>'
    + coppia(f'<h2>Che cosa vuoi fare in cucina?</h2><p>Abbiamo diviso i prodotti per gesto: cuocere, aspirare, lavare, raffreddare, stappare. È un buon punto da cui partire anche dal divano.</p>{A.va("prodotti/", "Guarda i prodotti")}', 'f:falmec-3', 'Cucina verde salvia con mensola in legno e rami fioriti', True)
    + invito()), briciole=[('Privati', '')])
S.pagina('architetti/', 'Per architetti e progettisti', 'Dodici marchi da combinare, consulenza tecnica e uno showroom a Firenze dove portare il cliente.', lambda: (
    A.titolo('Il progetto è tuo. Gli incassi li conosciamo noi', 'Dodici marchi, un solo interlocutore e un posto a Firenze dove portare il cliente.', [('Architetti', '')], f'<div class="fila">{A.btn("contatti/", "Parliamo del progetto")}</div>')
    + striscia('f:gaggenau-3', 'Isola in marmo chiaro davanti a una vetrata sul bosco')
    + coppia('<h2>Un interlocutore per tutta la cucina</h2><p>Cottura, aspirazione, lavelli, rubinetteria, freddo e vino arrivano da aziende diverse. Noi le seguiamo tutte e ti aiutiamo a combinarle, tenendo d’occhio misure, finiture e allacci.</p>', 'f:gessi-2', 'Miscelatore in rame su un piano in pietra')
    + coppia('<h2>Porta il cliente in via del Proconsolo</h2><p>Un disegno si capisce, un piano acceso si ricorda. Prenota un’ora allo showroom: il cliente prova, tu verifichi dal vivo finiture e proporzioni.</p>', 'f:bancone', 'Il piano di lavoro in legno e la parete di muschio dello showroom', True)
    + f'<section class="largo sez su">{A.capo("Cataloghi da scaricare", "Le raccolte complete dei marchi, in PDF.")}<ul class="cataloghi">' + ''.join(f'<li><a href="{CAT}{f}" target="_blank" rel="noopener"><span>{t.replace("Catalogo ", "")}</span><small>PDF, {mb} MB</small></a></li>' for m in MARCHI for t, f, mb in m['k']) + '</ul></section>'
    + striscia('f:vittinox-1', 'Lunga isola in acciaio su misura in una cucina aperta sul salotto') + invito('Hai un progetto aperto?', 'Mandaci la pianta o chiamaci: guardiamo insieme che cosa ci sta.')), briciole=[('Architetti', '')])
S.pagina('rivenditori/', 'Per i rivenditori', 'Distribuzione Neff e Gaggenau in Toscana, rete vendita e corsi di formazione per rivenditori nello showroom di Firenze.', lambda: (
    A.titolo('Vendi cucine in Toscana?', 'Copriamo tutto il territorio con una rete vendita preparata, una sede a Poggibonsi e uno showroom a Firenze.', [('Rivenditori', '')], f'<div class="fila">{A.btn("contatti/", "Lavoriamo insieme")}</div>')
    + striscia('v:frutti', 'Cozze e vongole che cuociono in padella')
    + coppia('<h2>Distributori ufficiali, dal 2011</h2><p>Plura Design distribuisce in Toscana Neff e Gaggenau, marchi del gruppo BSH, insieme ad altre aziende di fascia alta. La rete vendita copre l’intero territorio e segue da vicino ogni punto vendita.</p>', 'f:sede', 'La sede di Plura Design a Poggibonsi', c='sede')
    + f'<div id="corsi"></div>' + coppia('<h2>Corsi e live cooking</h2><p>Organizziamo corsi per i rivenditori di elettrodomestici da incasso e per i professionisti della cucina. Alla parte tecnica segue il live cooking: gli apparecchi Neff e Gaggenau si provano ai fornelli, con uno chef.</p><p>Gli incontri sono riservati ai rivenditori Neff Collection Partner e Gaggenau.</p>', 'f:corso', 'Rivenditori seguono un corso nella sala dello showroom', True)
    + coppia('<h2>Uno showroom anche per i tuoi clienti</h2><p>Quando un cliente è indeciso, fissate insieme una visita in via del Proconsolo. Vede e prova la gamma Neff Collection, poi conclude da te.</p>', 'f:forni', 'La parete dei forni Neff davanti alla vetrina')
    + invito('Parliamone', 'Scrivici dove si trova il tuo punto vendita: ti chiama l’agente di zona.').replace('tel:+390550121062', 'tel:+390577933802').replace('055 0121062', '0577 933802')), briciole=[('Rivenditori', '')])

# ------------------------------------------------------------ azienda
S.pagina('azienda/', 'Chi siamo', 'Plura Design nasce nel 2011 a Poggibonsi dall’amicizia tra Angelo Moni e Marco Bucciarelli. Distribuisce Neff e Gaggenau in Toscana.', lambda: (
    A.titolo('La storia di una grande amicizia', 'Angelo Moni era un imprenditore. Marco Bucciarelli conosceva gli elettrodomestici da trent’anni. Da amici, hanno deciso di lavorare insieme.', [('Chi siamo', '')])
    + striscia('f:firenze', 'Firenze al tramonto, vista dall’alto')
    + coppia('<h2>Da Poggibonsi a tutta la Toscana</h2><p>Plura Design nasce nel 2011 e in poco tempo diventa un punto di riferimento per gli elettrodomestici da incasso di alta gamma. Oggi è il distributore ufficiale di Neff e Gaggenau, marchi del gruppo BSH, per tutto il territorio toscano.</p><p>Lavoriamo con professionisti del design e con una rete vendita preparata, che segue da vicino ogni provincia.</p>', 'f:sede', 'La sede di Plura Design in via Piemonte a Poggibonsi', c='sede')
    + f'<section class="largo sez su">{A.storia([("2011", "Angelo Moni e Marco Bucciarelli fondano Plura Design a Poggibonsi."), ("2024", "Apre a Firenze il Neff Collection Showroom, in via del Proconsolo."), ("Oggi", "Dodici marchi, una sede a Poggibonsi, uno showroom a Firenze. Alla guida ci sono Marco Bucciarelli e Caterina Moni.")])}</section>'
    + striscia('v:impiatto', 'Un cuoco rifinisce un piatto con le mani')
    + coppia(f'<h2>Le persone</h2><p>Chi risponde al telefono, chi viene a trovarti, chi prepara la consegna: siamo una squadra piccola e ci metti poco a conoscerci tutti.</p>{A.va("team/", "Ecco chi siamo")}', 'f:gruppo', 'Foto di gruppo dietro il bancone dello showroom', True) + invito()), briciole=[('Chi siamo', '')])
S.pagina('team/', 'Le persone', 'La squadra di Plura Design: vendite, showroom, amministrazione, magazzino e logistica.', lambda: (
    A.titolo('Le persone', 'Nove facce, un numero di telefono: 0577 933802.', [('Chi siamo', 'azienda/'), ('Le persone', '')])
    + '<section class="largo"><ul class="team">' + ''.join(f'<li>{A.img("team-" + f, n, "(max-width:700px) 46vw, 30vw")}<h2>{n}</h2><p>{r}</p></li>' for f, n, r in TEAM) + '</ul></section>' + invito('Ci vediamo in showroom?')), briciole=[('Chi siamo', 'azienda/'), ('Le persone', '')])

# ------------------------------------------------------------ contatti
def contatti():
    sc = lambda nome, leg, v, k='value': f'<fieldset data-nome="{leg}"><legend>{leg}</legend><div class="scelte">' + ''.join(f'<label><input type="radio" name="{nome}" value="{t}"{f" data-reparto={chr(34)}{r}{chr(34)}" if r else ""}{" checked" if i == 0 else ""}>{t}</label>' for i, (t, r) in enumerate(v)) + '</div></fieldset>'
    return (A.titolo('Quando passi?', 'Scrivici che cosa ti serve. Ti risponde una persona, dallo showroom o dalla sede.', [('Contatti', '')])
     + f'''<section class="largo contatti"><form data-mail="{SHOW}" data-oggetto="Richiesta dal sito Plura Design">
{sc('motivo', 'Che cosa ti serve', [('Visitare lo showroom', SHOW), ('Cooking class o evento', SHOW), ('Informazioni su un marchio', SEDE), ('Lavorare con voi', SEDE)])}
{sc('chi', 'Chi sei', [('Privato', ''), ('Architetto', ''), ('Rivenditore', '')])}
<div class="coppia">{campo('nome', 'Nome e cognome', req=True, extra='autocomplete="name"')}{campo('azienda', 'Azienda', extra='autocomplete="organization"')}</div>
<div class="coppia">{campo('email', 'Email', 'email', True, 'autocomplete="email"')}{campo('telefono', 'Telefono', 'tel', extra='autocomplete="tel"')}</div>
{campo('messaggio', 'Messaggio', 'area', True, aiuto='Per una visita, indica il giorno e l’ora che preferisci.')}
<div><button class="btn" type="submit">Prepara il messaggio</button></div><p class="esito" role="status"></p>{A.nota_modulo()}</form>
<div class="luoghi"><address>{A.img('vetro', 'Lo showroom di Firenze con il bancone e il pavimento di vetro sui resti antichi', '(max-width:900px) 92vw, 38vw')}<h2>Showroom, Firenze</h2><p>Via del Proconsolo 1, angolo via Dante Alighieri<br>50122 Firenze</p><p><a href="tel:+390550121062">055 0121062</a><br><a href="mailto:{SHOW}">{SHOW}</a></p><p>Da martedì a sabato, 10-19. Il lunedì su appuntamento.</p><a class="va" href="{MAPPA_F}" target="_blank" rel="noopener">Apri la mappa{ico('freccia')}</a></address>
<address><h2>Sede, Poggibonsi</h2><p>Via Piemonte 18<br>53036 Poggibonsi (Siena)</p><p><a href="tel:+390577933802">0577 933802</a><br><a href="mailto:{SEDE}">{SEDE}</a></p><a class="va" href="{MAPPA_P}" target="_blank" rel="noopener">Apri la mappa{ico('freccia')}</a></address></div></section>''')
S.pagina('contatti/', 'Contatti e prenotazioni', 'Prenota una visita allo showroom di Firenze o scrivi alla sede di Poggibonsi.', contatti, briciole=[('Contatti', '')])
S.pagina('privacy/', 'Privacy e cookie', 'Come Plura Design tratta i dati e quali cookie usa il sito.', lambda: A.titolo('Privacy e cookie', 'Poche righe chiare su dati e cookie.', [('Privacy e cookie', '')]) + privacy('Plura Design S.r.l., via Piemonte 18, 53036 Poggibonsi (Siena), P. IVA 01310710528.', f'<a href="mailto:{SEDE}">{SEDE}</a>'))
print(len(S.pagine), 'pagine')
