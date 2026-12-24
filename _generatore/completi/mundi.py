"""Mundi, Siena: sito completo. Lancia: python3 _generatore/completi/mundi.py
Fonti, codici dei filmati e dati da confermare: manetti-mundi.md"""
import json, os
from telaio import Sito, QUI, ico, campo, h
from mundi_dati import REPARTI, MESI, SINTOMI, STORIA

TEL, TEL2, MAIL, SHOP = '0577 236600', '0577 50534', 'info@mundi.it', 'https://shop.mundi.it/it'
GG = ['Domenica', 'Lunedì', 'Martedì', 'Mercoledì', 'Giovedì', 'Venerdì', 'Sabato']
fer = lambda *f: [[]] + [list(f[:2])] * 5 + [list(f[2:])]
# id, nome, indirizzo, nota, orari (minuti, da domenica), telefono, tabella
NEGOZI = [('vico-alto', 'Vico Alto', 'Strada di Vico Alto 55, Siena', 'Sede dell’azienda', fer([480, 780], [900, 1140], [480, 750]), TEL, [('Da lunedì a venerdì', '8–13, 15–19'), ('Sabato', '8–12:30'), ('Domenica', 'Chiuso')]),
          ('viale-europa', 'Viale Europa', 'Viale Europa 51, località Due Ponti, Siena', 'Magazzino e ritiro degli ordini online', fer([480, 780], [900, 1155], [510, 780]), TEL2, [('Da lunedì a venerdì', '8–13, 15–19:15'), ('Sabato', '8:30–13'), ('Domenica', 'Chiuso')])]
mappa = lambda i: 'https://www.google.com/maps/search/?api=1&amp;query=' + ('Mundi+' + i.split(',')[0]).replace(' ', '+') + '+Siena'
t2 = lambda n: '+39' + n.replace(' ', '')

MENU = [('Reparti', None, [(r[1], f'reparti/{r[0]}/', '') for r in REPARTI] + [('Tutti i reparti', 'reparti/', '')]),
        ('Agronomi', 'agronomi/'), ('Calendario', 'calendario/'), ('Fai il conto', 'calcolatori/'), ('Negozi', 'negozi/'), ('Chi siamo', 'chi-siamo/'), ('Contatti', 'contatti/')]
def logo(s, c=''): return f'<img src="{s.up}img/logo{c}.svg" width="186" height="51" alt="Mundi">'
def azione(s): return f'<a class="btn" href="{SHOP}" target="_blank" rel="noopener">Negozio online</a>'
def piede(s):
    neg = ''.join(f'<div><h2>{n[1]}</h2><address>{n[2].replace(", ", "<br>", 1)}</address><ul><li><a href="tel:{t2(n[5])}">{n[5]}</a></li><li><a href="{s.u("negozi/")}#{n[0]}">Orari</a></li></ul></div>' for n in NEGOZI)
    return f"""<footer><div class="largo"><div class="griglia"><div><a class="logo" href="{s.u()}">{logo(s, '-bianco')}</a></div>{neg}
<div><h2>In più</h2><ul><li><a href="{s.u('compra-online/')}">Comprare online</a></li><li><a href="{s.u('marchi/')}">Marchi</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="https://www.facebook.com/Mundi.SAS" target="_blank" rel="noopener">Facebook</a></li></ul></div></div>
<div class="fine"><span>Mundi Srl, Strada di Vico Alto 55, Siena, P. IVA 00374700524</span><span>Foto e filmati sono in parte illustrativi. <a href="{s.u('privacy/')}">Privacy e cookie</a></span></div></div></footer>"""
LD = {'@type': 'Organization', 'name': 'Mundi Srl', 'foundingDate': '1948', 'telephone': '+39 ' + TEL, 'email': MAIL, 'vatID': 'IT00374700524', 'sameAs': [SHOP, 'https://www.facebook.com/Mundi.SAS'],
      'address': {'@type': 'PostalAddress', 'streetAddress': 'Strada di Vico Alto 55', 'postalCode': '53100', 'addressLocality': 'Siena', 'addressRegion': 'SI', 'addressCountry': 'IT'}}
leggi = lambda f: open(os.path.join(QUI, f), encoding='utf-8').read()
s = Sito('mundi', 'Mundi', '#39651b', 'M', leggi('mundi.css'), leggi('mundi.js'), MENU, piede, logo, azione, 'bricolage.woff2', LD)
u, img, video = s.u, s.img, s.video

def btn(p, t, c=''): return f'<a class="btn {c}" href="{u(p)}">{t}</a>'
def fuori(p, t, c='btn'): return f'<a class="{c}" href="{p}" target="_blank" rel="noopener">{t}{ico("freccia") if c == "va" else ""}</a>'
def va(p, t): return f'<a class="va" href="{u(p)}">{t}{ico("freccia")}</a>'
def capo(t, x=''): return f'<div class="capo"><h2>{t}</h2>{f"<p>{x}</p>" if x else ""}</div>'
def titolo(t, intro, br, az=''): return f'<section class="titolo largo">{s.briciole(br)}<h1>{t}</h1><div class="sotto-t"><p class="intro">{intro}</p>{f"<div>{az}</div>" if az else ""}</div></section>'
def fig(n, a, c=''): return f'<figure class="{c}">{img(n, a, "(max-width:1000px) 100vw, 52vw")}</figure>'
def testo(t, *p): return f'<div class="t"><h2>{t}</h2>{"".join(x if x.startswith("<") else f"<p>{x}</p>" for x in p)}</div>'
def duo(a, b, gira=False): return f'<div class="duo{" gira" if gira else ""}">{a}{b}</div>'
orari = lambda n: h(json.dumps(n[4], separators=(',', ':')))

def negozi_ora(): return '<section class="aperti" aria-label="I negozi adesso">' + ''.join(f'<div class="neg" data-orari="{orari(n)}"><h2>{n[1]}</h2><p>{n[2]}</p><p class="stato">Lunedì-venerdì {n[6][0][1]}</p><div class="fila"><a class="va" href="tel:{t2(n[5])}">{n[5]}</a>{fuori(mappa(n[2]), "Portami lì", "va")}</div></div>' for n in NEGOZI) + '</section>'
def mosaico(tranne=None, quanti=9): return '<ul class="mosaico">' + ''.join(f'<li><a href="{u("reparti/" + r[0] + "/")}">{img(r[2], "", "(max-width:700px) 100vw, 50vw")}<div><h3>{r[1]}</h3><p>{r[4]}</p></div></a></li>' for r in [r for r in REPARTI if r[0] != tranne][:quanti]) + '</ul>'
SIN = {'Recinzioni': 'rete paletti', 'Terricci da 7 a 80 litri': 'terra sacchi', 'Cani': 'cane crocchette cibo', 'Gatti': 'gatto crocchette cibo', 'Galline e animali da cortile': 'pollo pollaio conigli granaglie', 'Shampoo e antiparassitari': 'pulci zecche', 'Tosaerba': 'rasaerba prato', 'Barbecue': 'griglia brace carbone', 'Articoli per il focolare': 'camino stufa', 'Insetticidi per la casa': 'zanzare formiche mosche', 'Trappole': 'topi', 'Damigiane': 'vino', 'Prodotti per il vino': 'solfiti lieviti', 'Dispositivi di protezione': 'dpi casco occhiali mascherina', 'Viti, tasselli e minuteria': 'chiodi bulloni', 'Anticrittogamici': 'funghi peronospora oidio rame zolfo', 'Insetticidi': 'afidi cocciniglia', 'Diserbanti': 'erbacce'}
def trova():
    v = [[i, g, 0, r[0], r[1] + ' ' + SIN.get(i, '')] for r in REPARTI for g, vv in r[6] for i in vv]
    v = [[a, f'{next(r[1] for r in REPARTI if r[0] == e)}, {b.lower()}', c, e, f] for a, b, c, e, f in v]
    return f'<form class="trova" id="trova" role="search"><div><label for="cerca">Che cosa cerchi?</label><div class="riga">{ico("cerca")}<input id="cerca" type="search" autocomplete="off" placeholder="Per esempio damigiana, stivali, crocchette" aria-describedby="conta"></div></div><div><p id="conta" class="nota" aria-live="polite"></p><ul id="esiti"></ul></div></form><script type="application/json" id="voci">{json.dumps(v, ensure_ascii=False)}</script>'
FOGLIA = """<svg class="f" viewBox="0 0 500 500" data-s="macchie" role="img" aria-label="Disegno di una foglia con il sintomo scelto"><defs><clipPath id="lamina"><path d="M250 40C380 110 430 240 250 440C70 240 120 110 250 40z"/></clipPath></defs>
<g class="tutta"><path d="M250 300V492" stroke="#6f9a37" stroke-width="10" stroke-linecap="round"/><path class="lam" d="M250 40C380 110 430 240 250 440C70 240 120 110 250 40z" fill="#7ca743"/>
<g clip-path="url(#lamina)"><g class="s secca"><path d="M250 40C380 110 430 240 250 440C70 240 120 110 250 40z" fill="none" stroke="#8a5a2b" stroke-width="58"/><path d="M250 40C380 110 430 240 250 440C70 240 120 110 250 40z" fill="none" stroke="#5f3a18" stroke-width="22"/></g><path d="M250 60V430M250 140L332 92M250 140L168 92M250 205L364 148M250 205L136 148M250 272L368 214M250 272L132 214M250 336L338 288M250 336L162 288" stroke="#4d7a22" stroke-width="5" fill="none" stroke-linecap="round"/></g>
<g class="s macchie" stroke-linejoin="round"><g fill="#6d4118" stroke="#b9a43a" stroke-width="7"><path d="M170 172q8-24 32-18t18 30-22 26-30-12z"/><path d="M288 226q12-30 40-22t26 38-30 30-38-16z"/><path d="M206 312q10-18 26-10t8 28-24 14-14-16z"/><path d="M280 116q8-14 20-6t4 20-20 6-6-12z"/><path d="M160 244q8-10 18-4t2 16-18 2z"/></g><g fill="#3d220b"><path d="M184 176q8-10 18-4t2 16-18 4z"/><path d="M306 230q10-14 24-4t0 24-22 0z"/></g></g>
<g class="s buchi" fill="BUCO"><path d="M168 170q22-26 46-4t2 40q-30 18-48-4t0-32z"/><path d="M296 224q30-22 52 6t-8 48q-34 14-50-12t6-42z"/><path d="M200 292q20-14 34 4t-6 32q-22 6-30-10t2-26z"/><path d="M286 116q14-10 26 2t-4 24q-18 6-24-6t2-20z"/><path d="M372 160q-34 0-34 26t40 26z"/></g>
<g class="s bianca" fill="#fff"><circle cx="188" cy="176" r="38" opacity=".75"/><circle cx="222" cy="150" r="26" opacity=".7"/><circle cx="312" cy="238" r="46" opacity=".78"/><circle cx="280" cy="268" r="28" opacity=".62"/><circle cx="222" cy="322" r="32" opacity=".72"/><circle cx="296" cy="122" r="24" opacity=".7"/></g>
<g class="s arricciata"><path d="M250 40C380 110 430 240 250 440C350 250 330 130 250 40z" fill="#4d7a22"/><path d="M250 40C120 110 70 240 250 440C150 250 170 130 250 40z" fill="#5f8f2c"/></g></g></svg>"""
def foglia(t, x, fondo='#193417', az=''):
    b = ''.join(f'<button type="button" data-s="{a}" data-t="{h(c)}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (a, n, c) in enumerate(SINTOMI))
    return f'<div class="foglia">{FOGLIA.replace("BUCO", fondo)}<div><h2>{t}</h2><p class="intro" style="margin-top:20px">{x}</p><div class="sintomi" role="group" aria-label="Sintomo">{b}</div><p class="dice" aria-live="polite">{SINTOMI[0][2]}</p>{az}</div></div>'
def mese(i, link=True, tag='h3'):
    n, f, c, r = MESI[i]; nome = next(x[1] for x in REPARTI if x[0] == r)
    return f'<div class="mese" id="{n.lower()}"><div class="t"><{tag}>{n}</{tag}><p>{f}</p>{va("reparti/" + r + "/", nome)}</div><ul class="fare">{"".join(f"<li>{x}</li>" for x in c)}</ul></div>'
def mesi():
    return '<div id="mesi"><div class="mesi" role="group" aria-label="Mese">' + ''.join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}">{m[0]}</button>' for i, m in enumerate(MESI)) + '</div>' + ''.join(mese(i).replace('class="mese"', 'class="mese" hidden' if i else 'class="mese"') for i in range(12)) + '</div>'
CONTI = [('terriccio', 'Quanto terriccio?'), ('prato', 'Quanto seme per il prato?'), ('recinzione', 'Quanti paletti e quanta rete?'), ('bottiglie', 'Quante bottiglie e tappi?'), ('galline', 'Quanto mangiano le galline?')]
def online(): return f'<section class="sez tenue"><div class="largo">{duo(testo("Se non puoi passare, te lo spediamo", "Il negozio online ha una parte del nostro assortimento. Paghi come preferisci e ricevi a casa, oppure ritiri in Viale Europa.", f"<div class=fila>{fuori(SHOP, "Vai al negozio online")}{btn("compra-online/", "Spedizioni e pagamenti", "b")}</div>"), fig("bimba", "Una bambina seduta sotto un melo con stivali rossi e attrezzi da giardino"))}</div></section>'

# ---------------------------------------------------------------- Home
def pan(v, r, b, t, a): return f'<div class="pan">{video(v, a)}<a href="{u("reparti/" + r + "/")}"><b>{b}</b><span>{t}</span></a></div>'
s.pagina('', 'Mundi Siena, agraria e casalinghi dal 1948', 'A Siena dal 1948: orto, animali, vino, ferramenta e casa in due negozi. Agronomi in negozio, orari aggiornati e negozio online.', lambda: f"""
<section class="apre"><div class="largo su"><h1>Se <span>cresce</span>, <span>abbaia</span> o <span>fermenta</span>, è da Mundi.</h1><div><p class="intro">Due negozi a Siena per la terra, gli animali, la cantina e la casa. Dal 1948.</p></div></div>
<div class="pannelli">{pan('cresce', 'orto-e-giardino', 'Cresce', 'Orto e giardino', 'Una persona annaffia piante di pomodoro')}{pan('abbaia', 'animali', 'Abbaia', 'Animali', 'Un cane marrone e bianco guarda verso di noi')}{pan('fermenta', 'enologia', 'Fermenta', 'Enologia e birra', 'Un uomo cammina tra le botti di una cantina')}</div></section>
{negozi_ora()}
<section class="sez"><div class="largo">{capo('Tutto il resto è qui', 'Nove reparti. Se non sai dove guardare, scrivi cosa ti serve.')}{trova()}<div style="margin-top:clamp(36px,4vw,64px)">{mosaico()}</div></div></section>
<section class="sez buio"><div class="largo">{foglia('Portaci la foglia', 'In negozio ci sono tre agronomi. Scegli quello che vedi sulla tua pianta e scopri cosa controllare.', az=f'<div class="fila">{btn("agronomi/", "Chiedi agli agronomi")}</div>')}</div></section>
<section class="sez"><div class="largo">{capo('Cosa si fa adesso', 'I lavori del mese in orto, giardino, cantina e pollaio.')}{mesi()}</div></section>
<section class="sez buio"><div class="largo">{capo('Prima il conto, poi la spesa', 'Cinque calcoli rapidi per comprare la quantità giusta.')}<ul class="etichette">{''.join(f'<li><a href="{u("calcolatori/")}#{a}">{b}</a></li>' for a, b in CONTI)}</ul></div></section>
<section class="sez"><div class="largo">{duo(fig('galline', 'Galline intorno a una mangiatoia rossa'), testo('Abbiamo iniziato dal mangime', 'Nel 1948 Federigo Fieni e Roberto Mundi vendevano cereali e mangimi. Poi sono arrivati i semi, i concimi, gli attrezzi, le pentole.', 'La famiglia Mundi è ancora in negozio.', va('chi-siamo/', 'La nostra storia')))}</div></section>
{online()}""")

# ---------------------------------------------------------------- Reparti
s.pagina('reparti/', 'Reparti', 'I nove reparti di Mundi a Siena: orto, animali, enologia, fitofarmaci, biologico, macchinari, ferramenta, abbigliamento e casalinghi.', lambda: f"""
{titolo('Nove reparti', 'Scrivi quello che cerchi e ti diciamo in quale reparto si trova.', [('Reparti', '')])}
<section class="largo" style="padding-bottom:clamp(72px,8vw,140px)">{trova()}<h2 class="sr">Elenco dei reparti</h2><div style="margin-top:clamp(36px,4vw,64px)">{mosaico()}</div></section>""", briciole=[('Reparti', '')])
MEDIA = {'orto-e-giardino': ('v', 'orto', 'Mani che piantano una piantina nella terra'), 'animali': ('v', 'galline', 'Galline e gallo che beccano granaglie'), 'enologia': ('v', 'fermenta', 'Un uomo cammina tra le botti di una cantina'),
         'fitofarmaci-e-fertilizzanti': ('v', 'serra', 'Una persona cammina in una serra con un annaffiatoio'), 'tutto-biologico': ('v', 'trapianto', 'Mani che trapiantano una piantina'), 'attrezzi-e-macchinari': ('v', 'tosa', 'Un tosaerba lavora su un prato alto'),
         'ferramenta': ('i', 'utensili', 'Parete di pinze, cacciaviti e dischi da taglio'), 'calzature-e-indumenti': ('i', 'stivali-due', 'Stivali di gomma di un adulto e di un bambino nell’acqua'), 'casalinghi': ('i', 'bbq', 'Un uomo cuoce sul barbecue in muratura')}
FOTO2 = {'orto-e-giardino': ('terriccio', 'Terriccio versato nei vasi di coccio', 1), 'animali': ('chioccia', 'Una chioccia con i pulcini', 0), 'enologia': ('bottiglie', 'Bottiglie impilate in una vecchia cantina', 1), 'fitofarmaci-e-fertilizzanti': ('olivo', 'Olive verdi sul ramo', 1), 'tutto-biologico': ('carote', 'Carote appena raccolte lavate all’aperto', 0),
         'attrezzi-e-macchinari': ('bordi', 'Un uomo rifinisce il prato con il tagliabordi', 0), 'ferramenta': ('banco', 'Banco da lavoro con attrezzi e legno', 0), 'calzature-e-indumenti': ('dpi', 'Casco, occhiali, cuffie e guanti da lavoro', 0), 'casalinghi': ('brace', 'Carbone acceso in un barbecue', 0)}
PATENTINO = '<div class="avviso" style="margin-top:clamp(36px,4vw,60px)"><h3>Per i prodotti professionali serve il patentino</h3><p>I prodotti fitosanitari a uso professionale si vendono solo a chi ha il certificato di abilitazione, come previsto dal decreto legislativo 150 del 2012. Portalo con te. Per l’orto e il giardino di casa esistono prodotti destinati agli utilizzatori non professionali.</p></div>'
def reparto(i, r):
    k, n, f, a, br, intro, gruppi, marchi, (nt, nx, nl, ne) = r; m = MEDIA[k]; f2, a2, alta = FOTO2[k]; pre, dop = REPARTI[i - 1], REPARTI[(i + 1) % 9]
    return f"""{titolo(n, intro, [('Reparti', 'reparti/'), (n, '')])}
<div class="panor">{video(m[1], m[2]) if m[0] == 'v' else img(m[1], m[2], '100vw', subito=True)}</div>
<section class="sez"><div class="largo">{capo('Cosa trovi', 'Un elenco per orientarti. In negozio c’è di più: se manca qualcosa, chiedi.')}<ul class="voci">{''.join(f'<li><h3>{g}</h3><ul>{"".join(f"<li>{x}</li>" for x in v)}</ul></li>' for g, v in gruppi)}</ul>{PATENTINO if k == 'fitofarmaci-e-fertilizzanti' else ''}</div></section>
<section class="sez buio"><div class="largo">{duo(fig(f2, a2, 'alta' if alta else ''), testo(nt, nx, f'<div class="fila">{btn(nl, ne)}</div>'), i % 2 == 1)}</div></section>
{f'<section class="sez"><div class="largo">{capo("Marchi")}<ul class="marchi">{"".join(f"<li>{x}</li>" for x in marchi)}</ul></div></section>' if marchi else ''}
{negozi_ora()}<nav class="largo avanti" aria-label="Altri reparti" style="padding-block:36px 48px"><a class="va" href="{u('reparti/' + pre[0] + '/')}">{pre[1]}</a>{va('reparti/' + dop[0] + '/', dop[1])}</nav>"""
for i, r in enumerate(REPARTI):
    s.pagina(f'reparti/{r[0]}/', r[1], f'{r[1]} da Mundi a Siena: ' + ', '.join(g.lower() for g, _ in r[6]) + '.', lambda: reparto(i, r), briciole=[('Reparti', ''), (r[1], '')])

# ---------------------------------------------------------------- Agronomi
NOTA = '<p class="nota">Il pulsante apre il tuo programma di posta con il messaggio pronto. Il sito non conserva niente.</p>'
s.pagina('agronomi/', 'Agronomi', 'Tre agronomi in negozio da Mundi a Siena. Descrivi il problema della tua pianta e manda le foto.', lambda: f"""
{titolo('Una pianta sta male? Falla vedere.', 'Alessandro Borghi, Francesco Guerri e Tommaso Rabazzi sono i nostri agronomi. Porta una foglia in negozio oppure manda una foto.', [('Agronomi', '')], '<a class="btn" href="#scrivi">Descrivi il problema</a>')}
<section class="sez buio"><div class="largo">{foglia('Che cosa vedi?', 'Il disegno mostra il sintomo. Sotto trovi cosa controllare prima di scriverci.')}</div></section>
<section class="sez" id="scrivi"><div class="largo modulo"><form data-mail="{MAIL}" data-oggetto="Pianta malata, richiesta agli agronomi"><h2>Raccontaci la pianta</h2><div class="coppia">{campo('pianta', 'Che pianta è?', req=True, extra='placeholder="Olivo, limone, pomodoro"')}{campo('sintomo', 'Cosa vedi?', req=True, extra='value="Macchie"')}</div>
<fieldset data-nome="Dove si trova"><legend>Dove si trova?</legend><div class="scelte"><label><input type="radio" name="dove" value="In vaso" checked>In vaso</label><label><input type="radio" name="dove" value="In piena terra">In piena terra</label><label><input type="radio" name="dove" value="In serra">In serra</label></div></fieldset>
{campo('quando', 'Da quando?', extra='placeholder="Da una settimana, dopo la grandine"')}{campo('racconto', 'Cosa hai già provato?', 'area')}<div class="coppia">{campo('nome', 'Nome', req=True, extra='autocomplete="name"')}{campo('telefono', 'Telefono', 'tel', extra='autocomplete="tel"')}</div><button class="btn">Prepara l’email</button><p class="esito" aria-live="polite"></p>{NOTA}</form>
<div class="t"><h3>Prima di inviare, allega tre foto</h3><ul class="fare"><li>La pianta intera, per capire dove vive.</li><li>La foglia davanti, con luce naturale.</li><li>La foglia dietro: spesso il problema è lì.</li></ul><p>Le indicazioni di questa pagina sono generali. La diagnosi la fa l’agronomo guardando la pianta.</p><p><a class="va" href="tel:{t2(TEL)}">{TEL}</a></p></div></div></section>""", briciole=[('Agronomi', '')])

# ---------------------------------------------------------------- Calendario
s.pagina('calendario/', 'Calendario dei lavori', 'Cosa fare mese per mese in orto, giardino, oliveto, cantina e pollaio nella campagna senese.', lambda: f"""
{titolo('Dodici mesi in campagna', 'Un promemoria per orto, olivi, cantina e animali. Le date cambiano con il tempo e con l’altitudine: se hai un dubbio, passa a chiedere.', [('Calendario', '')])}
<nav class="largo mesi" aria-label="Vai al mese">{''.join(f'<a class="va" style="margin-right:14px" href="#{m[0].lower()}">{m[0]}</a>' for m in MESI)}</nav>
<section class="largo anno" style="padding-bottom:clamp(72px,8vw,140px)">{''.join(mese(i, tag='h2').replace('<h2>', '<h2 style="font-size:clamp(48px,6.4vw,104px)">') for i in range(12))}</section>""", briciole=[('Calendario', '')])

# ---------------------------------------------------------------- Calcolatori
def nr(n, l, v, a=1, b=100000, st='any', c=''): return f'<label class="{c}"><span class="{"primo" if n == "a" else ""}">{l}</span><input type="number" name="{n}" value="{v}" min="{a}" max="{b}" step="{st}" inputmode="decimal"></label>'
def sel(n, l, v): return f'<label><span>{l}</span><select name="{n}">{"".join(f"<option value={a}>{b}</option>" for a, b in v)}</select></label>'
def conto(k, t, x, campi, l): return f'<section class="conto" id="{k}" data-conto="{k}"><div class="t"><h2>{t}</h2><p>{x}</p>{va(*l)}</div><div><div class="campi">{campi}</div><div class="cartellino" aria-live="polite"><b></b><span></span></div></div></section>'
s.pagina('calcolatori/', 'Fai il conto', 'Calcola terriccio, seme per il prato, recinzione, bottiglie e mangime per le galline prima di venire in negozio.', lambda: f"""
{titolo('Fai il conto', 'Metti le tue misure e leggi il cartellino. Sono quantità indicative, da confermare in negozio.', [('Fai il conto', '')])}
<div class="largo conti" style="padding-bottom:clamp(72px,8vw,140px)">
{conto('terriccio', 'Terriccio', 'Per vasi, fioriere e cassoni. Se il vaso si stringe in basso ne servirà un po’ meno.', sel('forma', 'Forma', [('retto', 'Rettangolare'), ('tondo', 'Rotonda')]) + nr('a', 'Lunghezza, cm', 80, 5, 2000) + nr('b', 'Larghezza, cm', 40, 5, 2000, c='lato') + nr('h', 'Altezza, cm', 35, 5, 200) + nr('n', 'Quanti?', 2, 1, 500, 1) + nr('sacco', 'Litri per sacco', 80, 7, 80), ('reparti/orto-e-giardino/', 'Orto e giardino'))}
{conto('prato', 'Seme per il prato', 'Per un prato nuovo, su terreno già preparato.', nr('mq', 'Superficie, mq', 120, 1, 100000), ('reparti/orto-e-giardino/', 'Orto e giardino'))}
{conto('recinzione', 'Recinzione', 'Il perimetro è chiuso. I paletti si mettono di solito ogni due o tre metri.', nr('m', 'Perimetro, m', 60, 4, 10000) + nr('p', 'Tra i paletti, m', 2.5, 1, 5) + nr('r', 'Metri per rotolo', 25, 5, 100) + nr('c', 'Cancelli', 1, 0, 20, 1) + nr('l', 'Larghezza cancello, m', 1, .5, 8), ('reparti/ferramenta/', 'Ferramenta'))}
{conto('bottiglie', 'Imbottigliare', 'Dal vino o dalla birra che hai pronti, senza contare il fondo.', nr('l', 'Litri da imbottigliare', 108, 1, 20000), ('reparti/enologia/', 'Enologia e birra'))}
{conto('galline', 'Mangime per galline', 'Un mese di scorta, per non restare senza la domenica.', nr('n', 'Quante galline?', 6, 1, 2000, 1), ('reparti/animali/', 'Animali'))}
</div>""", briciole=[('Fai il conto', '')])

# ---------------------------------------------------------------- Negozi, azienda, marchi, online, contatti
def sedi(): return '<div class="sedi">' + ''.join(f'<div id="{n[0]}" data-orari="{orari(n)}"><h2>{n[1]}</h2><p>{n[2]}</p><p class="nota">{n[3]}</p><p class="stato">Orari qui sotto</p><table><tbody>{"".join(f"<tr><th scope=row>{a}</th><td>{b}</td></tr>" for a, b in n[6])}</tbody></table><div class="fila"><a class="btn" href="tel:{t2(n[5])}">Chiama {n[5]}</a><a class="btn b" href="{mappa(n[2])}" target="_blank" rel="noopener">Apri la mappa</a></div></div>' for n in NEGOZI) + '</div>'
s.pagina('negozi/', 'Negozi e orari', 'I due negozi Mundi a Siena: Strada di Vico Alto 55 e Viale Europa 51. Orari, telefono e mappa.', lambda: f"""
{titolo('Due negozi a Siena', 'Uno a Vico Alto, uno in Viale Europa ai Due Ponti. Scegli il più vicino.', [('Negozi', '')])}
<section class="largo" style="padding-bottom:clamp(72px,8vw,140px)">{sedi()}<p class="nota" style="margin-top:34px">Nei giorni festivi e a ridosso delle feste gli orari possono cambiare. Telefona prima di metterti in macchina.</p></section>
<div class="panor" style="padding-bottom:8px">{video('prato', 'Un prato verde')}</div>""", briciole=[('Negozi', '')])
s.pagina('chi-siamo/', 'Chi siamo', 'La storia di Mundi: dal 1948 a Siena, dai cereali e mangimi ai due negozi di oggi.', lambda: f"""
{titolo('Dal sacco di mangime a nove reparti', 'Dal 1948 cambiamo assortimento e restiamo a Siena. Il mestiere è rimasto lo stesso: sapere cosa serve a chi entra.', [('Chi siamo', '')])}
<div class="panor">{img('olivo-cielo', 'Rami di olivo contro il cielo', '100vw', subito=True)}</div>
<section class="sez"><div class="largo">{capo('Le date')}<ul class="anni">{''.join(f'<li><b>{a}</b><h3>{t}</h3><p>{x}</p></li>' for a, t, x in STORIA)}</ul></div></section>
<section class="sez tenue"><div class="largo">{capo('Chi trovi', 'Una famiglia, tre agronomi e una squadra che conosce i reparti a memoria.')}<ul class="righe">{''.join(f'<li><div><h3>{a}</h3><p>{b}</p></div></li>' for a, b in [('Stefano Mundi e Marisa Ciccorossi', 'Titolari'), ('Barbara Mundi', 'Responsabile del negozio di Vico Alto'), ('Valentina Mundi', 'Responsabile del negozio di Viale Europa'), ('Alessandro Borghi, Francesco Guerri, Tommaso Rabazzi', 'Agronomi')])}</ul><div class="fila">{btn('agronomi/', 'Chiedi agli agronomi')}{btn('negozi/', 'Vieni a trovarci', 'b')}</div></div></section>""", briciole=[('Chi siamo', '')])
s.pagina('marchi/', 'Marchi', 'I marchi trattati da Mundi a Siena, reparto per reparto.', lambda: f"""
{titolo('Marchi', 'Una selezione, divisa per reparto. Se cerchi un marchio che non vedi, chiedici.', [('Marchi', '')])}
<section class="largo" style="padding-bottom:clamp(72px,8vw,140px)">{''.join(f'<div style="padding:clamp(24px,2.6vw,42px) 0;border-top:1px solid var(--filo)"><h2 style="font-size:20px;letter-spacing:0;margin-bottom:14px"><a href="{u("reparti/" + r[0] + "/")}">{r[1]}</a></h2><ul class="marchi">{"".join(f"<li>{m}</li>" for m in r[7])}</ul></div>' for r in REPARTI if r[7])}</section>""", briciole=[('Marchi', '')])
s.pagina('compra-online/', 'Comprare online', 'Come funziona il negozio online di Mundi: spedizioni, ritiro in Viale Europa e pagamenti.', lambda: f"""
{titolo('Il negozio che ti segue a casa', 'Il negozio online è su shop.mundi.it. Qui trovi in breve come funziona.', [('Comprare online', '')], fuori(SHOP, 'Vai al negozio online'))}
<section class="largo" style="padding-bottom:clamp(72px,8vw,140px)"><h2 class="sr">Come funziona</h2><ul class="righe">{''.join(f'<li><div><h3>{a}</h3><p>{b}</p></div></li>' for a, b in [('Spedizione', 'Gratuita sopra i 50 euro, esclusi gli articoli ingombranti e le isole. La consegna è con Poste Italiane, in due giorni lavorativi.'), ('Ritiro in negozio', 'Puoi ritirare l’ordine in Viale Europa 51.'), ('Pagamenti', 'Carta, PayPal, Satispay, bonifico o contrassegno.'), ('Assistenza', 'Per un ordine già fatto chiama il <a href="tel:+393452448693">345 2448693</a> o scrivi ad <a href="mailto:acquisti@mundi.it">acquisti@mundi.it</a>.')])}</ul><p class="nota" style="margin-top:28px">Valgono sempre le condizioni pubblicate sul negozio online al momento dell’ordine.</p></section>
<div class="panor" style="padding-bottom:8px">{img('vaso', 'Una persona annaffia una pianta in vaso', '100vw')}</div>""", briciole=[('Comprare online', '')])
s.pagina('contatti/', 'Contatti', 'Contatta Mundi a Siena: 0577 236600, info@mundi.it. Strada di Vico Alto 55 e Viale Europa 51.', lambda: f"""
{titolo('Contatti', 'Per sapere se un articolo c’è, telefonare è la via più veloce. Per il resto scrivici.', [('Contatti', '')])}
<section class="largo" style="padding-bottom:clamp(72px,8vw,140px)"><div class="modulo"><form data-mail="{MAIL}" data-oggetto="Richiesta dal sito"><fieldset data-nome="Argomento"><legend>Di cosa hai bisogno?</legend><div class="scelte">{''.join(f'<label><input type="radio" name="arg" value="{x}"{" checked" if i == 0 else ""}>{x}</label>' for i, x in enumerate(['Disponibilità di un articolo', 'Ordine di animali vivi', 'Fornitura per aziende', 'Altro']))}</div></fieldset><div class="coppia">{campo('nome', 'Nome', req=True, extra='autocomplete="name"')}{campo('telefono', 'Telefono', 'tel', extra='autocomplete="tel"')}</div>{campo('email', 'Email', 'email', True, 'autocomplete="email"')}{campo('messaggio', 'Messaggio', 'area', True)}<button class="btn">Prepara l’email</button><p class="esito" aria-live="polite"></p>{NOTA}</form>
<dl class="recapiti">{''.join(f'<div><dt>{n[1]}</dt><dd><a href="tel:{t2(n[5])}">{n[5]}</a></dd><dd style="font-size:17px;font-weight:400">{n[2]}</dd></div>' for n in NEGOZI)}<div><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div><dt>Ordini online</dt><dd><a href="tel:+393452448693">345 2448693</a></dd><dd><a href="mailto:acquisti@mundi.it">acquisti@mundi.it</a></dd></div></dl></div></section>""", briciole=[('Contatti', '')])
s.pagina('privacy/', 'Privacy e cookie', 'Come vengono trattati i dati su questo sito.', lambda: f"""{titolo('Privacy e cookie', 'Questo sito non usa cookie e non raccoglie statistiche.', [('Privacy e cookie', '')])}<section class="largo prosa" style="padding-bottom:110px"><h2>Moduli</h2><p>I moduli preparano un messaggio nel tuo programma di posta. I dati ci arrivano solo se invii l’email.</p><h2>Negozio online</h2><p>Il negozio online è un sito separato, con la propria informativa.</p><h2>Titolare</h2><p>Mundi Srl, Strada di Vico Alto 55, Siena, {MAIL}. Il testo definitivo dell’informativa va fornito dall’azienda.</p></section>""", briciole=[('Privacy e cookie', '')])
print('mundi:', len(s.pagine), 'pagine')
