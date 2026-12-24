"""Putsch Meniconi, Poggibonsi: sito istituzionale in italiano e inglese. Lancia: python3 _generatore/completi/putsch.py
Fonti, scelte e dati da confermare: putsch-meniconi.md"""
import json, os, re
from telaio import Sito, QUI, ico, h
import putsch_dati as D

leggi = lambda f: open(os.path.join(QUI, f), encoding='utf-8').read()
CART = os.path.abspath(os.path.join(QUI, '..', '..', 'putsch-meniconi'))
BLU = '#0077c8'
TEL, TELT, MAIL = '+390577903111', '0577 90311', 'info@putschmeniconi.com'
TEL = '+39057790311'
SITO = 'https://www.putschmeniconi.com/'
MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=Putsch+Meniconi+Via+Irlanda+1+Poggibonsi'
LOGO = re.search(r'<svg.*?</svg>', leggi('putsch_logo.svg'), re.S)[0].replace('<svg ', '<svg role="img" aria-label="Putsch Meniconi" ', 1)
EN = {'macchine': 'machines', 'materiali': 'materials', 'azienda': 'company', 'storia': 'history', 'persone': 'people', 'gruppo': 'group', 'etica': 'ethics', 'finanziamenti': 'public-funding',
      'storie': 'stories', 'assistenza': 'service', 'ricambi': 'spare-parts', 'notizie': 'news', 'documenti': 'downloads', 'contatti': 'contact', 'privacy': 'privacy',
      'legno': 'wood', 'plastica': 'plastics', 'compositi': 'composites', 'speciali': 'special', 'vetro': 'glass'}
en = lambda: s.lang == 'en'
t = lambda v, e=None: (v if e is None else (e if en() else v)) if isinstance(v, str) else v[1 if en() else 0]
def tr(p):
    """Indirizzo nella lingua della pagina: le parti note si traducono."""
    if p.startswith('http') or not en(): return p
    a, *b = re.split(r'(?=[?#])', p, maxsplit=1)
    return 'en/' + '/'.join(EN.get(x, x) for x in a.split('/')) + ''.join(b)
def u(p=''):
    return p if p.startswith('http') else s.u(tr(p))
FUORI = ' target="_blank" rel="noopener"'
MODELLI = {m[0]: m for m in D.MACCHINE}
FAM = {f[0]: f for f in D.FAMIGLIE}
nome = lambda m: t(m[2])
# nomi comuni in minuscolo quando stanno dentro una frase; sigle e marchi restano come sono
basso = lambda x: x if '®' in x or x[:2].isupper() else x[0].lower() + x[1:]
serie = lambda v: (lambda y: y[0].upper() + y[1:])(', '.join(basso(t(x)) for x in v))

# ---- testata e piede
def menu(it=True):
    f = lambda a, b: a if it else b
    p = lambda x: x if it else 'en/' + '/'.join(EN.get(y, y) for y in x.split('/'))
    k = 0 if it else 1
    fam = [(n, p('macchine/') + '#' + c, x[k]) for c, n, x, *_ in D.FAMIGLIE]
    return [(f('Macchine', 'Machines'), None, [(f('Tutte le macchine', 'All machines'), p('macchine/'), f('Trova quella giusta per il tuo pannello', 'Find the right one for your panel'))] + fam),
            (f('Materiali', 'Materials'), None, [(m[1][k], p(f'materiali/{m[0]}/'), '') for m in D.MATERIALI]),
            (f('Azienda', 'Company'), None, [(f('Chi siamo', 'About us'), p('azienda/'), ''), (f('Settant’anni di storia', 'Seventy years of history'), p('azienda/storia/'), ''), (f('Persone', 'People'), p('azienda/persone/'), ''),
                (f('Il gruppo Putsch', 'The Putsch group'), p('azienda/gruppo/'), ''), (f('Etica', 'Ethics'), p('azienda/etica/'), ''), (f('Notizie e fiere', 'News and fairs'), p('notizie/'), '')]),
            (f('Storie', 'Stories'), p('storie/')),
            (f('Assistenza', 'Service'), None, [(f('Assistenza tecnica', 'Technical service'), p('assistenza/'), ''), (f('Ricambi', 'Spare parts'), p('assistenza/ricambi/'), ''), (f('Cataloghi e schede', 'Catalogues and data sheets'), p('documenti/'), '')])]

def piede(_):
    l = lambda v: ''.join(f'<li><a href="{u(p)}"{FUORI if p.startswith("http") else ""}>{x}</a></li>' for x, p in v)
    return f"""<footer><div class="largo"><div class="griglia">
<div><a class="logo" href="{u()}">{LOGO}</a><address>Via Irlanda 1<br>53036 Poggibonsi (Siena){t('', ', Italy')}</address><p><a href="tel:{TEL}">{t(TELT, '+39 0577 90311')}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h2>{t('Macchine', 'Machines')}</h2><ul>{l([(f[1], 'macchine/#' + f[0]) for f in D.FAMIGLIE])}</ul></div>
<div><h2>{t('Azienda', 'Company')}</h2><ul>{l([(t('Chi siamo', 'About us'), 'azienda/'), (t('Storia', 'History'), 'azienda/storia/'), (t('Persone', 'People'), 'azienda/persone/'), (t('Gruppo Putsch', 'Putsch group'), 'azienda/gruppo/'), (t('Etica', 'Ethics'), 'azienda/etica/'), (t('Finanziamenti pubblici', 'Public funding'), 'azienda/finanziamenti/')])}</ul></div>
<div><h2>{t('Servizi', 'Services')}</h2><ul>{l([(t('Assistenza', 'Service'), 'assistenza/'), (t('Ricambi', 'Spare parts'), 'assistenza/ricambi/'), (t('Cataloghi', 'Catalogues'), 'documenti/'), (t('Storie', 'Stories'), 'storie/'), (t('Notizie', 'News'), 'notizie/'), (t('Contatti', 'Contact'), 'contatti/')])}</ul></div>
<div><h2>{t('Altre lingue', 'Other languages')}</h2><ul>{l([('Español', SITO + 'es/'), ('Français', SITO + 'fr/'), ('Deutsch', SITO + 'de/'), ('Русский', SITO + 'ru/')])}</ul><h2>{t('Seguici', 'Follow us')}</h2><ul>{l([('Facebook', 'https://www.facebook.com/putschmeniconi'), ('Instagram', 'https://www.instagram.com/putsch_meniconi_spa')])}</ul></div>
</div><div class="fine"><span>Putsch® Meniconi S.p.A., {t('società con socio unico. Capitale sociale € 300.000 i.v., REA Siena 34948, P. IVA', 'sole-shareholder company. Share capital € 300,000 fully paid, REA Siena 34948, VAT no. IT')}{t(' ', '')}00789800521, {t('C.F.', 'tax code')} 00269750105</span><a href="{u('privacy/')}">Privacy {t('e cookie', 'and cookies')}</a></div></div></footer>"""

class Putsch(Sito):
    """Il telaio punta il logo alla radice italiana: nelle pagine inglesi deve portare alla home inglese."""
    def _scrivi(s, p, x):
        if p.startswith('en/') and p.endswith('.html'):
            x = x.replace(f'<a class="logo" href="{s.up}">', f'<a class="logo" href="{s.up}en/">').replace('aria-label="Principale"', 'aria-label="Main"').replace('aria-label="Ferma il filmato"', 'aria-label="Pause video"')
        super()._scrivi(p, x)

s = Putsch('putsch-meniconi', 'Putsch Meniconi', BLU, 'P', leggi('putsch.css'), leggi('putsch.js'), menu(), piede, lambda s: LOGO,
           lambda s: f'<a class="btn" href="{u("contatti/")}">{t("Contatti", "Contact")}</a>', 'antonio.woff2',
           {'@type': 'Organization', 'name': 'Putsch Meniconi S.p.A.', 'foundingDate': '1956-10-05', 'vatID': 'IT00789800521', 'telephone': '+39 0577 90311', 'email': MAIL,
            'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Irlanda 1', 'postalCode': '53036', 'addressLocality': 'Poggibonsi', 'addressRegion': 'SI', 'addressCountry': 'IT'}})
s.lang = 'it'

# ---- pezzi
img = lambda n, alt='', sizes='100vw', c='', **k: s.img(n, alt, sizes, c, **k)
def video(n, it, eng, c=''):
    return s.video(n, t(it, eng)).replace('class="vid"', f'class="vid {c}"', 1)
btn = lambda p, x, c='': f'<a class="btn {c}" href="{u(p)}">{x}</a>'
va = lambda p, x: f'<a class="va" href="{u(p)}">{x}{ico("freccia")}</a>'
est = lambda p, x: f'<a class="va" href="{p}"{FUORI}>{x}{ico("doc")}</a>'
elenco = lambda v, c='elenco': f'<ul class="{c}">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
dl = lambda v, c='dati': f'<dl class="{c}">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in v) + '</dl>'
def briciole(voci):
    o = f'<li><a href="{u()}">Home</a></li>' + ''.join(f'<li><a href="{u(p)}">{x}</a></li>' if p else f'<li aria-current="page">{x}</li>' for x, p in voci)
    return f'<nav class="briciole" aria-label="{t("Percorso", "Breadcrumb")}"><ol>{o}</ol></nav>'
def titolo(x, intro, voci, extra=''):
    return f'<section class="largo titolo">{briciole(voci)}<h1>{x}</h1><p class="intro">{intro}</p>{extra}</section>'
def capo(x, y='', extra=''):
    return f'<div class="capo"><h2>{x}</h2>{f"<div><p>{y}</p>{extra}</div>" if y or extra else ""}</div>'
def scheda(k, sizes='(max-width:700px) 92vw, 30vw'):
    """Riquadro di una macchina: foto, nome, frase."""
    m = MODELLI[k]
    return f'<a class="mac" href="{u(f"macchine/{k}/")}">{foto(k, sizes)}<h3>{nome(m)}</h3><p>{t(m[7])}</p></a>'
def foto(k, sizes='46vw', **o):
    n = nome(MODELLI[k])
    return f'<span class="tav{" scena" if k == "420-smartcut" else ""}">{img("smartcut" if k == "420-smartcut" else "m-" + k, n, sizes, **o)}</span>'
def intervista(f, n, chi):
    """Il filmato intero, con l'audio, parte solo quando lo chiedi: sta sul server dell'azienda."""
    x = t('Guarda il video con l’audio', 'Watch the video with sound')
    return f'<div class="intervista" data-film="{D.WP + f}"><img src="{s.up}video/{n}-2.webp" width="1280" height="720" alt="" loading="lazy"><button type="button">{ico("play")}<span>{x}<small>{h(chi)}</small></span></button></div>'
def campo(id, x, tipo='text', req=False, extra=''):
    st = '' if req else f' <small>({t("facoltativo", "optional")})</small>'; r = ' required' if req else ''
    c = f'<textarea id="{id}" name="{id}" rows="6"{r} aria-describedby="{id}-e" {extra}></textarea>' if tipo == 'area' else f'<input id="{id}" name="{id}" type="{tipo}"{r} aria-describedby="{id}-e" {extra}>'
    return f'<div class="campo"><label for="{id}">{x}{st}</label>{c}<span class="err" id="{id}-e"></span></div>'
def modulo(oggetto, campi, invia):
    n = t(f'Il modulo prepara un messaggio nel tuo programma di posta: lo rileggi e lo invii tu. Dettagli nella pagina <a href="{u("privacy/")}">Privacy e cookie</a>.', f'The form prepares a message in your email program: you check it and send it yourself. Details on the <a href="{u("privacy/")}">Privacy and cookies</a> page.')
    return f'<form data-mail="{MAIL}" data-oggetto="{h(oggetto)}">{campi}<p class="nota">{n}</p><button class="btn" type="submit">{invia}</button><p class="esito" role="status"></p></form>'
def recapiti():
    return f'<div class="coppia">{campo("nome", t("Nome e cognome", "Full name"), req=True, extra="autocomplete=name")}{campo("azienda", t("Azienda", "Company"), req=True, extra="autocomplete=organization")}</div><div class="coppia">{campo("email", "Email", "email", True, "autocomplete=email")}{campo("telefono", t("Telefono", "Phone"), "tel", extra="autocomplete=tel")}</div>'
def chiusura(x=None, y=None, p='contatti/', b=None):
    """Ultima fascia della pagina: un invito solo."""
    return f'<section class="chiusa"><div class="largo"><h2>{x or t("Dicci che cosa tagli.", "Tell us what you cut.")}</h2><div><p>{y or t("Materiale, misura del pannello, spazio che hai. Ti rispondiamo entro 48 ore con un preventivo.", "Material, panel size, the space you have. We reply with a quotation within 48 hours.")}</p>{btn(p, b or t("Scrivici", "Write to us"), "chiaro")}<a class="tel" href="tel:{TEL}">{t(TELT, "+39 0577 90311")}</a></div></div></section>'

MODI = {'m': ('Manuale', 'Manual'), 'a': ('Automatico', 'Automatic'), 'c': ('Controllo numerico', 'CNC')}
MIS = [('2500', '2,5 m', '2.5 m'), ('3200', '3,2 m', '3.2 m'), ('4200', '4,2 m', '4.2 m'), ('5300', '5,3 m', '5.3 m'), ('6500', '6,5 m', '6.5 m')]
MAXL = {'kopernic': 6500, 'vantage-95': 4500, 'svp-1080': 6980}
lung = lambda m: m[4]['L'] if m[4] else MAXL[m[0]]
def scelta(id, x, voci):
    return f'<div class="campo"><label for="{id}">{x}</label><select id="{id}" name="{id}">' + ''.join(f'<option value="{k}">{v}</option>' for k, v in voci) + '</select></div>'
def filtri():
    return (scelta('mat', t('Che cosa tagli', 'What do you cut'), [('', t('Qualsiasi materiale', 'Any material'))] + [(m[0], t(m[1])) for m in D.MATERIALI])
        + scelta('lun', t('Lunghezza del pannello', 'Panel length'), [('', t('Qualsiasi lunghezza', 'Any length'))] + [(k, t('fino a ', 'up to ') + t(a, b)) for k, a, b in MIS])
        + scelta('modo', t('Come vuoi lavorare', 'How you want to work'), [('', t('Manuale o automatico', 'Manual or automatic'))] + [(k, t(v)) for k, v in MODI.items()]))

# ---- pagine: ogni funzione scrive il corpo nella lingua corrente
def home():
    fam = ''.join(f'<li><a href="{u("macchine/")}#{k}"><span class="nome">{n}</span><span class="per">{t(x)}</span><span class="dove">{img("m-" + f, "", "(max-width:700px) 60vw, 300px")}</span></a></li>' for k, n, x, _, f in D.FAMIGLIE)
    mats = [('m-truciolare', 'legno'), ('m-policarbonato', 'plastica'), ('m-composito', 'compositi'), ('m-cartongesso', 'speciali'), ('vetro', 'vetro')]
    M = {m[0]: m for m in D.MATERIALI}
    mt = ''.join(f'<li><a href="{u(f"materiali/{k}/")}"><h3>{t(M[k][1])}</h3><p>{serie(M[k][4][:3])}</p></a>{video(v, "Taglio di un pannello: " + M[k][1][0].lower(), "Cutting a panel: " + M[k][1][1].lower())}</li>' for v, k in mats)
    st = ''.join(f'<li><a href="{u(f"storie/{x[0]}/")}"><b>{t(x[1])}</b><span>{t(x[4])}</span></a></li>' for x in D.STORIE if x[0] in ('stampa-piu', 'papercut', 'sikaniawood', 'alu-italia', 'accademia-venezia'))
    nw = ''.join(f'<li><a href="{u(p)}">{img(f, "", "(max-width:700px) 92vw, 30vw")}<span class="data">{t(d)}</span><h3>{t(a)}</h3><p>{t(x)}</p></a></li>' for d, a, x, f, p in D.NOTIZIE[:3])
    return f"""<section class="hero">{video('venezia', 'Una sezionatrice verticale SVP 133 viaggia in piedi su una barca nella laguna di Venezia', 'An SVP 133 vertical panel saw travels upright on a boat across the Venice lagoon')}
<div class="largo"><h1{t('', ' class="en"')}>{t('In piedi<br>dal 1964.', 'Upright<br>since 1964.')}</h1><div class="lato"><p>{t('Costruiamo sezionatrici verticali: il pannello sta in piedi, fermo, e si muove la lama. Nascono a Poggibonsi e lavorano in più di 75 Paesi.', 'We build vertical panel saws: the panel stands still, upright, and the blade does the moving. They are made in Poggibonsi, Tuscany, and work in more than 75 countries.')}</p><div class="bottoni">{btn('macchine/', t('Trova la tua macchina', 'Find your machine'), 'chiaro')}</div></div></div></section>
<p class="dida largo">{t('Nel filmato, una SVP 133 attraversa Venezia per raggiungere il laboratorio di scultura dell’Accademia di Belle Arti.', 'In the film, an SVP 133 crosses Venice on its way to the sculpture workshop of the Academy of Fine Arts.')} <a href="{u('storie/accademia-venezia/')}">{t('Leggi la storia', 'Read the story')}</a></p>

<section class="largo inizio"><div><h2>{t('Il pannello si tagliava sdraiato. Noi lo abbiamo alzato.', 'Panels used to be cut lying down. We stood them up.')}</h2>
<p class="intro">{t('Nel 1956 facevamo macchine per gli zuccherifici. Nel 1964, mentre il mercato tagliava in orizzontale, abbiamo costruito la nostra prima sezionatrice verticale.', 'In 1956 we built machines for sugar factories. In 1964, while the market was cutting horizontally, we built our first vertical panel saw.')}</p>
<p>{t('Quando in Italia la produzione di zucchero è crollata, quella macchina ha tenuto in piedi l’azienda. Oggi è il nostro mestiere: per il legno, la plastica, l’alluminio composito, il vetro antifuoco.', 'When sugar production collapsed in Italy, that machine kept the company standing. Today it is our trade: for wood, plastics, aluminium composite and fire-resistant glass.')}</p>{va('azienda/storia/', t('Settant’anni di storia', 'Seventy years of history'))}</div>
{video('manuale', 'Un operatore taglia un pannello con una sezionatrice verticale', 'An operator cuts a panel on a vertical saw', 'alto')}</section>

<section class="spazio" id="spazio"><div class="largo"><h2>{t('Un’officina libera. La macchina sta alla parete.', 'A clear workshop. The machine stands by the wall.')}</h2></div>
<div class="pieno">{video('showroom', 'Due sezionatrici verticali lungo le pareti dello showroom di Poggibonsi', 'Two vertical panel saws along the walls of the Poggibonsi showroom')}</div>
<div class="largo confronto"><p class="intro">{t('Per squadrare un pannello da 4,2 × 2,2 metri su una macchina orizzontale bisogna farlo girare per l’officina, in due. In piedi resta fermo, e basta una persona.', 'To square a 4.2 × 2.2 metre panel on a horizontal machine you have to turn it around the workshop, with two people. Standing up it stays still, and one person is enough.')}</p>{dl([(t('attorno a una squadratrice, con il pannello in movimento', 'around a sliding table saw, with the panel in motion'), t('60 m²', '60 m²')), (t('per una sezionatrice verticale', 'for a vertical panel saw'), t('8 m²', '8 m²'))], 'metri')}
<p class="nota">{t('Misure dal catalogo Putsch Meniconi: 7,2 × 8,6 metri contro 5,6 × 1,5.', 'Measurements from the Putsch Meniconi catalogue: 7.2 × 8.6 metres against 5.6 × 1.5.')}</p></div></section>

<section class="largo gamma">{capo(t('Quanto è grande il tuo pannello?', 'How big is your panel?'), t('Ventitré macchine, dalla Baby che sta su quattro metri di parete alla 950 che taglia cinque metri e trenta. Tre risposte e resta quella giusta.', 'Twenty-three machines, from the Baby that fits on four metres of wall to the 950 that cuts five metres thirty. Three answers and the right one is left.'))}
<form class="trova" action="{u('macchine/')}" method="get">{filtri()}<button class="btn" type="submit">{t('Mostra le macchine', 'Show the machines')}</button></form>
<ul class="stecche">{fam}</ul></section>

<section class="fabbrica">{video('officina', 'Officina Putsch Meniconi: saldatura dei telai, montaggio e collaudo', 'Putsch Meniconi workshop: frame welding, assembly and testing')}<div class="largo"><h2>{t('Il telaio lo saldiamo noi.', 'We weld the frame ourselves.')}</h2><p>{t('Una sezionatrice è precisa se il telaio non si muove. Per questo progettazione, saldatura, montaggio e collaudo stanno sotto lo stesso tetto, a Poggibonsi.', 'A panel saw is precise only if its frame does not move. That is why design, welding, assembly and testing are all under one roof, in Poggibonsi.')}</p>{va('azienda/', t('Entra in officina', 'Step into the workshop'))}</div></section>
<div class="largo">{dl([(t('di officina a Poggibonsi', 'of workshop in Poggibonsi'), t('9.000 m²', '9,000 m²')), (t('Paesi in cui lavorano le nostre macchine', 'countries where our machines work'), t('più di 75', 'over 75')), (t('di tolleranza per metro di taglio', 'tolerance per metre of cut'), t('0,1 mm', '0.1 mm')), (t('articoli nel magazzino ricambi', 'items in the spare parts store'), t('oltre 20.000', 'over 20,000'))], 'numeri')}</div>

<section class="largo materie">{capo(t('Cinque materiali, una sola posizione.', 'Five materials, one position.'), t('Il pannello sta in piedi e fermo, qualunque cosa sia.', 'The panel stands still, whatever it is made of.'), va('materiali/', t('Tutti i materiali', 'All materials')))}<ul class="strisce">{mt}</ul></section>

<section class="blu"><div class="largo due"><div><blockquote><p>{t('«Non si guasta mai, lavora bene ed è sempre precisa.»', '“It never breaks down, it works well and it is always precise.”')}</p><footer>{t('Il signor Marianelli, della sezionatrice comprata nel 1977', 'Mr Marianelli, about the panel saw he bought in 1977')}</footer></blockquote><p>{t('L’ha cambiata nel 2025, dopo 48 anni. Con un’altra delle nostre.', 'He replaced it in 2025, after 48 years. With another one of ours.')}</p>{va('storie/marianelli/', t('La storia della SVP 831', 'The story of the SVP 831'))}</div>{video('marianelli', 'La vecchia SVP 831 del 1977 e la nuova sezionatrice alla Marianelli Imballaggi', 'The old SVP 831 from 1977 and the new panel saw at Marianelli Imballaggi')}</div></section>

<section class="largo lavori">{video('lavori', 'Lettere in rilievo, cassettoni, pannelli stampati e decorazioni realizzati dai clienti', 'Raised letters, window units, printed panels and decorations made by our customers')}<div><h2>{t('Che cosa ne esce', 'What comes out')}</h2><p>{t('Arredi, insegne, serramenti, allestimenti. Li fanno i nostri clienti, e qui raccontano come.', 'Furniture, signs, window units, displays. Our customers make them, and here they tell you how.')}</p><ul class="righe">{st}</ul>{va('storie/', t('Tutte le storie', 'All stories'))}</div></section>

<section class="dopo"><div class="largo">{capo(t('I pezzi ci sono anche per una macchina di vent’anni.', 'We have parts even for a twenty-year-old machine.'), t('Montiamo la sezionatrice, la mettiamo a punto, formiamo chi la userà. Poi restiamo raggiungibili.', 'We install the saw, set it up and train the people who will use it. Then we stay within reach.'), va('documenti/', t('Cataloghi e schede', 'Catalogues and data sheets')))}</div>
<ul class="coppia"><li>{video('montaggio', 'Montaggio di una sezionatrice verticale dal cliente', 'Installing a vertical panel saw at a customer’s site')}<a href="{u('assistenza/')}"><h3>{t('Assistenza', 'Service')}</h3><p>{t('Descrivi il problema, ti richiamiamo', 'Describe the problem, we call you back')}</p></a></li><li>{video('magazzino', 'Il magazzino ricambi: scaffali e un pezzo etichettato', 'The spare parts store: shelves and a labelled part')}<a href="{u('assistenza/ricambi/')}"><h3>{t('Ricambi', 'Spare parts')}</h3><p>{t('Oltre 20.000 articoli, spediti in tutto il mondo', 'Over 20,000 items, shipped worldwide')}</p></a></li></ul></section>

<section class="largo nuove">{capo(t('Settant’anni, e poi', 'Seventy years, and on'), '', va('notizie/', t('Tutte le notizie', 'All news')))}<ul class="tre">{nw}</ul></section>
{chiusura()}"""

def macchine():
    o = ''
    for k, n, x, d, _ in D.FAMIGLIE:
        sc = ''.join(f'<li data-mat="{" ".join(m[5])}" data-lun="{lung(m)}" data-modo="{m[3]}">{scheda(m[0], "(max-width:700px) 92vw, 30vw")}</li>' for m in D.MACCHINE if m[1] == k)
        o += f'<section class="fam" id="{k}"><div class="capo"><h2>{n}</h2><div><p><strong>{t(x)}.</strong> {t(d)}</p></div></div><ul class="griglia-mac">{sc}</ul></section>'
    r = ''.join(f'<tr><th scope="row"><a href="{u(f"macchine/{m[0]}/")}">{nome(m)}</a></th><td>{m[4]["L"]} × {m[4]["H"]}</td><td>{m[4]["P"]}</td><td>{" × ".join(map(str, m[4]["ing"])) if m[4]["ing"] else t("a richiesta", "on request")}</td><td>{str(m[4]["hp"]).replace(".", t(",", "."))}</td><td>{m[4]["lama"]}</td><td>{t(m[4]["piano"])}</td><td>{t(MODI[m[3]])}</td></tr>' for m in D.MACCHINE if m[4])
    return (titolo(t('Ventitré macchine', 'Twenty-three machines'), t('Scegli che cosa tagli e quanto è lungo il pannello: restano solo le macchine adatte.', 'Choose what you cut and how long the panel is: only the suitable machines remain.'), [(t('Macchine', 'Machines'), '')])
        + f'<div class="largo"><form class="trova" id="trova">{filtri()}<p class="conta" role="status" data-uno="{t("1 macchina adatta", "1 suitable machine")}" data-piu="{t("# macchine adatte", "# suitable machines")}" data-zero="{t("Nessuna macchina di serie con queste misure: scrivici, le facciamo anche su richiesta.", "No standard machine with these sizes: write to us, we also build to order.")}">{len(D.MACCHINE)} {t("macchine", "machines")}</p></form>{o}</div>'
        + f'<section class="grigio"><div class="largo">{capo(t("Le verticali a confronto", "Vertical saws compared"), t("Misure in millimetri, dal catalogo generale.", "Sizes in millimetres, from the general catalogue."))}<div class="scorri" tabindex="0" role="region" aria-label="{t("Tabella di confronto", "Comparison table")}"><table><thead><tr><th scope="col">{t("Modello", "Model")}</th><th scope="col">{t("Taglio, L × H", "Cut, L × H")}</th><th scope="col">{t("Profondità", "Depth")}</th><th scope="col">{t("Ingombro, L × H × P", "Footprint, L × H × D")}</th><th scope="col">HP</th><th scope="col">{t("Lama", "Blade")}</th><th scope="col">{t("Piano spostabile", "Shifting frame")}</th><th scope="col">{t("Taglio", "Cutting")}</th></tr></thead><tbody>{r}</tbody></table></div></div></section>' + chiusura())

FILM = {'accademia': ('Una SVP 133 Baby S al lavoro', 'An SVP 133 Baby S at work'), 'manuale': ('Taglio manuale di un pannello su una sezionatrice verticale', 'Manual cutting on a vertical panel saw'), 'persone': ('Montaggio e collaudo in officina', 'Assembly and testing in the workshop'),
        'papercut': ('Taglio di pannelli stampati', 'Cutting printed panels'), 'sikaniawood': ('SVP 145 Plus da Sikaniawood', 'SVP 145 Plus at Sikaniawood'), 'aluitalia': ('Lavorazione alla Alu Italia', 'At work at Alu Italia'), 'legno': ('Taglio del legno, dal pannello al mobile finito', 'Cutting wood, from panel to finished furniture'),
        'svp420': ('Una sezionatrice della serie SVP 420 al lavoro', 'A 420 series panel saw at work'), 'kopernic': ('CNC Kopernic in lavorazione', 'CNC Kopernic machining'), 'vantage': ('La sezionatrice orizzontale Vantage 95', 'The Vantage 95 horizontal beam saw'), 'vetro': ('Taglio del vetro con una SVP 1080', 'Cutting glass with an SVP 1080')}
ALTI = ('manuale', 'legno', 'montaggio')
DIDA = {'papercut': ('Una nostra sezionatrice da Papercut, Catania.', 'One of our panel saws at Papercut, Catania.'), 'sikaniawood': ('SVP 145 Plus da Sikaniawood.', 'SVP 145 Plus at Sikaniawood.'), 'aluitalia': ('Una nostra sezionatrice alla Alu Italia.', 'One of our panel saws at Alu Italia.'),
        'accademia': ('SVP 133 Baby S all’Accademia di Belle Arti di Venezia.', 'SVP 133 Baby S at the Venice Academy of Fine Arts.'), 'persone': ('Nella nostra officina di Poggibonsi.', 'In our Poggibonsi workshop.'), 'svp420': ('Una sezionatrice della serie 420, in officina.', 'A 420 series panel saw, in our workshop.'), 'vetro': ('SVP 1080 alla Vetreria Valpesana.', 'SVP 1080 at Vetreria Valpesana.'),
        'manuale': ('Taglio manuale su una sezionatrice verticale.', 'Manual cutting on a vertical panel saw.'), 'legno': ('Dal pannello al mobile finito.', 'From panel to finished furniture.'), 'kopernic': ('CNC Kopernic in lavorazione.', 'The CNC Kopernic at work.'), 'vantage': ('La Vantage 95 in officina.', 'The Vantage 95 in our workshop.')}

def macchina(m):
    k, fam, _, modo, v, mats, film, frase, testo, punti, pdf = m; n = nome(m)
    if v:
        nf = lambda x: str(x).replace('.', t(',', '.'))
        d = [(t('Lunghezza di taglio', 'Cutting length'), f'{v["L"]} mm'), (t('Altezza di taglio verticale', 'Vertical cutting height'), f'{v["H"]} mm'), (t('Altezza di taglio orizzontale', 'Horizontal cutting height'), f'{v["hor"]} mm'), (t('Profondità di taglio', 'Cutting depth'), f'{v["P"]} mm'),
             (t('Ingombro, L × H × P', 'Footprint, L × H × D'), (' × '.join(map(str, v['ing'])) + ' mm' + (f'<small>{t(v["note"])}</small>' if v['note'] else '')) if v['ing'] else t('nella scheda PDF', 'see the PDF data sheet')),
             (t('Motore', 'Motor'), nf(v['hp']) + ' HP'), (t('Lama', 'Blade'), f'{v["lama"]} mm, 5300 {t("giri/min", "rpm")}'), (t('Piano spostabile', 'Shifting frame'), t(v['piano'])), (t('Taglio', 'Cutting'), t(MODI[modo]).lower())]
    else: d = [(t(a), t(b)) for a, b in D.EXTRA[k]]
    nomi = {x[0]: t(x[1]) if x[0] != 'speciali' else t('Materiali speciali', 'Special materials') for x in D.MATERIALI}
    vicine = [x[0] for x in D.MACCHINE if x[1] == fam and x[0] != k][:3] or {'univer-620': ['145-plus', '145-automatica', '420-automatica'], 'kopernic': ['145-alu', '420-smartcut', '950-automatica'], 'vantage-95': ['420-smartcut', '950-automatica', 'kopernic'], 'svp-1080': ['kopernic', '950-manuale', '420-touch']}[k]
    if len(vicine) < 3: vicine += [x for x in ('145-plus', '420-smartcut', '133-plus', 'kopernic') if x != k and x not in vicine][:3 - len(vicine)]
    fl = ''
    if film: fl = f'<figure class="film{" stretto" if film in ALTI else ""}">{video(film, *FILM[film], c="alto" if film in ALTI else "")}<figcaption>{t(DIDA[film])}</figcaption></figure>'
    elif k == 'univer-620': fl = f'<figure class="film">{img("m-univer-storica", t("La Univer degli anni Ottanta", "The Univer of the Eighties"), "(max-width:900px) 92vw, 46vw")}<figcaption>{t("La Univer di allora.", "The original Univer.")}</figcaption></figure>'
    opz = '' if fam not in ('133', '145', '320', '420', '950') else f'<section class="grigio"><div class="largo">{capo(t("Quello che si può aggiungere", "What you can add"), t("Gli accessori cambiano da modello a modello: la scheda indica quali sono di serie.", "Accessories vary from model to model: the data sheet shows which ones are standard."))}{elenco([t(*x) for x in OPZ], "elenco col")}</div></section>'
    return f"""<section class="largo macchina">{briciole([(t('Macchine', 'Machines'), 'macchine/'), (n, '')])}<div class="testo"><h1>{n}</h1><p class="intro">{t(frase)}</p><p>{t(testo)}</p><div class="bottoni">{btn(f'contatti/?macchina={k}', t('Chiedi un preventivo', 'Ask for a quotation'))}{''.join(est(p, t(x)) for x, p in pdf)}</div></div>{foto(k, '(max-width:900px) 92vw, 60vw', subito=True)}</section>
<section class="largo due dettagli"><div><h2>{t('Dati tecnici', 'Technical data')}</h2>{dl(d)}<p class="nota">{t('Dati dal catalogo Putsch Meniconi. Il costruttore può modificarli senza preavviso.', 'Data from the Putsch Meniconi catalogue. The manufacturer may change them without notice.')}</p></div><div><h2>{t('Com’è fatta', 'How it is built')}</h2>{elenco([t(x) for x in punti])}<p>{t('Taglia', 'It cuts')} {t(' e ', ' and ').join([', '.join(f'<a href="{u(f"materiali/{x}/")}">{nomi[x].lower()}</a>' for x in mats[:-1]), f'<a href="{u(f"materiali/{mats[-1]}/")}">{nomi[mats[-1]].lower()}</a>']) if len(mats) > 1 else f'<a href="{u(f"materiali/{mats[0]}/")}">{nomi[mats[0]].lower()}</a>'}.</p></div></section>
<section class="largo coppia-fig una">{fl}</section>
{opz}<section class="largo vicine"><h2>{t('Guarda anche', 'See also')}</h2><ul class="griglia-mac">{''.join(f'<li>{scheda(x)}</li>' for x in vicine)}</ul></section>{chiusura(t(f'Parliamo {"del" if k == "kopernic" else "della"} {n}.', f'Let’s talk about the {n}.'), p=f'contatti/?macchina={k}')}"""
OPZ = [('Battente supplementare e battente elettronico Posi-System', 'Extra stop and Posi-System electronic stop'), ('Dispositivo per pezzi corti', 'Short-piece device'), ('Tagli orizzontali ripetitivi', 'Repeated horizontal cuts'), ('Incisore a coltelli o a due lame', 'Knife or twin-blade scoring unit'), ('Lettori digitali delle quote', 'Digital readouts'), ('Appoggio scorrevole per pezzi stretti', 'Sliding support for narrow pieces'), ('Convogliatore polvere TRK per i tagli orizzontali', 'TRK dust collector for horizontal cuts'), ('Dispositivo per tagli inclinati', 'Angled cutting device'), ('Kit Alu per i compositi', 'Alu kit for composites')]

def materiali():
    v = {'legno': 'm-laminato', 'plastica': 'm-policarbonato', 'compositi': 'm-composito-o', 'speciali': 'm-cartongesso', 'vetro': 'vetro'}
    r = ''.join(f'<li><a href="{u(f"materiali/{m[0]}/")}"><h2>{t(m[1])}</h2><p>{t(m[2])}</p><p class="nota">{serie(m[4])}</p></a>{video(v[m[0]], "Taglio: " + m[1][0].lower(), "Cutting " + m[1][1].lower())}</li>' for m in D.MATERIALI)
    return titolo(t('Che cosa si taglia in piedi', 'Every material, upright'), t('Legno, plastica, compositi, materiali speciali e vetro. Per ciascuno, le macchine che consigliamo.', 'Wood, plastics, composites, special materials and glass. For each one, the machines we suggest.'), [(t('Materiali', 'Materials'), '')]) + f'<section class="largo"><ul class="fasce">{r}</ul></section>' + chiusura()
def materiale(m):
    k, n, fr, x, el, film, cons = m
    alt = {'m-truciolare': ('Truciolare, taglio verticale', 'Chipboard, vertical cut'), 'm-laminato': ('Laminato, taglio verticale', 'Laminate, vertical cut'), 'm-laminato-o': ('Laminato, taglio orizzontale', 'Laminate, horizontal cut'), 'm-policarbonato': ('Policarbonato, taglio verticale', 'Polycarbonate, vertical cut'), 'm-composito': ('Alluminio composito, taglio verticale', 'Aluminium composite, vertical cut'), 'm-composito-o': ('Alluminio composito, taglio orizzontale', 'Aluminium composite, horizontal cut'), 'm-cartongesso': ('Cartongesso, taglio verticale', 'Plasterboard, vertical cut'), 'vetro': ('Vetro stratificato, SVP 1080', 'Laminated glass, SVP 1080')}
    altro = {'legno': 'legno', 'plastica': 'papercut', 'compositi': 'aluitalia', 'speciali': 'stampapiu'}.get(k)
    fg = ''.join(f'<figure>{video(f, *alt[f])}<figcaption>{t(alt[f])}</figcaption></figure>' for f in film)
    if altro: fg += f'<figure>{video(altro, *FILM.get(altro, ("Lavorazione con CNC Kopernic da Stampa Più", "CNC Kopernic at work at Stampa Più")))}<figcaption>{t(DIDA.get(altro, ("CNC Kopernic da Stampa Più, Modica.", "CNC Kopernic at Stampa Più, Modica.")))}</figcaption></figure>'
    return (titolo(t(n), t(fr), [(t('Materiali', 'Materials'), 'materiali/'), (t(n), '')]) + f'<section class="largo filmini n{len(film) + bool(altro)}">{fg}</section><section class="largo due"><p class="intro">{t(x)}</p><div><h2 class="piccolo">{t("Che cosa lavorano", "What they handle")}</h2>{elenco([t(y) for y in el], "elenco col")}</div></section>'
        + f'<section class="largo vicine"><h2>{t("Le macchine che consigliamo", "The machines we suggest")}</h2><ul class="griglia-mac">{"".join(f"<li>{scheda(y)}</li>" for y in cons)}</ul></section>' + (f'<p class="largo nota marchi">{t("I marchi citati appartengono ai rispettivi proprietari.", "The trademarks mentioned belong to their respective owners.")}</p>' if any('®' in t(y) for y in el) else '') + chiusura())

def azienda():
    rep = [(('Ufficio tecnico', 'Engineering'), ('Progetta le macchine, le modella in 3D, segue i brevetti.', 'Designs the machines, models them in 3D and handles patents.')), (('Saldatura', 'Welding'), ('Salda i telai e ne controlla stabilità e precisione.', 'Welds the frames and checks their stability and precision.')), (('Montaggio', 'Assembly'), ('Assembla i componenti fatti in casa e quelli acquistati.', 'Assembles the parts made in house and those bought in.')),
           (('Magazzino', 'Warehouse'), ('Custodisce i componenti e prepara le spedizioni per l’Italia e per l’estero.', 'Stores the components and prepares shipments for Italy and abroad.')), (('Customer care', 'Customer care'), ('Risponde ai clienti e organizza l’assistenza.', 'Answers customers and organises service.')), (('Amministrazione', 'Administration'), ('Tiene i conti e segue il personale.', 'Keeps the accounts and looks after the staff.'))]
    return (titolo(t('Una fabbrica di macchine, a Poggibonsi', 'A machine factory in Poggibonsi'), t('Siamo la società italiana del gruppo tedesco Putsch. Progettiamo, saldiamo, montiamo e collaudiamo sezionatrici in uno stabilimento di 9.000 metri quadri tra le colline senesi.', 'We are the Italian company of the German Putsch group. We design, weld, assemble and test panel saws in a 9,000 square metre plant in the Sienese hills.'), [(t('Azienda', 'Company'), '')])
        + f'<div class="pieno">{video("sede", "La sede di Poggibonsi vista dal drone", "The Poggibonsi headquarters from above")}</div><section class="largo due"><div><h2>{t("Il mestiere sta nel telaio", "The craft is in the frame")}</h2></div><div><p class="intro">{t("Se il telaio è stabile, la lama taglia dritto per anni. Una sezionatrice montata dai nostri tecnici, in condizioni corrette, tiene una tolleranza di 0,1 millimetri per metro.", "If the frame is stable, the blade cuts straight for years. A panel saw installed by our technicians in proper conditions holds a tolerance of 0.1 millimetres per metre.")}</p><p>{t("Una parte di quello che guadagniamo torna ogni anno in ricerca: materiali, elettronica, sicurezza. Il distributore di zeppe per il vetro, per esempio, è un nostro brevetto.", "Every year part of what we earn goes back into research: materials, electronics, safety. The shim dispenser for glass, for example, is our own patent.")}</p></div></section>'
        + f'<div class="pieno">{video("officina", "Saldatura, montaggio e collaudo in officina", "Welding, assembly and testing in the workshop")}</div><section class="largo">{capo(t("Sei reparti, sotto lo stesso tetto", "Six departments under one roof"))}{dl([(t(a), t(b)) for a, b in rep], "reparti")}</section>'
        + f'<section class="grigio"><div class="largo due"><div>{video("persone", "Le persone al lavoro in officina", "People at work in the workshop")}</div><div><h2>{t("Continua da qui", "Carry on from here")}</h2><ul class="righe"><li><a href="{u("azienda/storia/")}"><b>{t("Storia", "History")}</b><span>{t("Dallo zucchero ai pannelli", "From sugar to panels")}</span></a></li><li><a href="{u("azienda/persone/")}"><b>{t("Persone", "People")}</b><span>{t("Chi risponde nel tuo Paese", "Who answers in your country")}</span></a></li><li><a href="{u("azienda/gruppo/")}"><b>{t("Il gruppo Putsch", "The Putsch group")}</b><span>{t("Da Hagen al resto del mondo", "From Hagen to the rest of the world")}</span></a></li><li><a href="{u("azienda/etica/")}"><b>{t("Etica", "Ethics")}</b><span>{t("Le regole che ci diamo", "The rules we set ourselves")}</span></a></li></ul></div></div></section>' + chiusura())
def storia():
    cr = ''.join(f'<li><b>{a}</b><p>{t(x)}</p></li>' for a, x in D.CRONO)
    return (titolo(t('Settant’anni in piedi', 'Seventy years standing'), t('Siamo nati per lo zucchero. Ci ha salvati un’idea del 1964.', 'We were born to serve the sugar industry. An idea from 1964 saved us.'), [(t('Azienda', 'Company'), 'azienda/'), (t('Storia', 'History'), '')])
        + f'<section class="largo due foto2"><figure>{img("mani-foto", t("Due persone guardano vecchie fotografie dell’azienda", "Two people looking at old company photographs"), "(max-width:900px) 92vw, 60vw", subito=True)}</figure><figure>{img("tre-operai", t("Tre operai in officina, fotografia d’epoca", "Three workers in the workshop, vintage photograph"), "(max-width:900px) 92vw, 34vw")}</figure></section>'
        + f'<section class="largo due"><h2>{t("Dallo zucchero ai pannelli", "From sugar to panels")}</h2><div><p class="intro">{t("Nel 1956 l’esperienza del gruppo tedesco Putsch, che costruiva macchine per l’industria dello zucchero, incontrò la manifattura italiana. Successe a Poggibonsi, il 5 ottobre.", "In 1956 the experience of the German Putsch group, a builder of machines for the sugar industry, met Italian manufacturing. It happened in Poggibonsi, on 5 October.")}</p><p>{t("Otto anni dopo, accanto alle macchine per lo zucchero, nacque la prima sezionatrice verticale. Alla fine degli anni Settanta arrivò la Univer, la più venduta dei due decenni successivi. Quando nel 2004 la produzione italiana di zucchero si ridusse quasi a niente, l’azienda si reinventò intorno a quella macchina.", "Eight years later, alongside the sugar machinery, the first vertical panel saw was born. At the end of the Seventies came the Univer, our best seller for the next two decades. When sugar production in Italy shrank in 2004, the company reinvented itself around that machine.")}</p></div></section>'
        + f'<section class="blu"><div class="largo"><ol class="crono">{cr}</ol></div></section><section class="largo allora"><figure>{img("sede-1970", t("La sede di Bellavista negli anni Settanta", "The Bellavista headquarters in the Seventies"), "(max-width:900px) 92vw, 46vw")}<figcaption>{t("Bellavista, dopo il trasferimento del 1970.", "Bellavista, after the 1970 move.")}</figcaption></figure><figure>{img("sede", t("La sede di oggi con la facciata in vetro", "Today’s headquarters with the glass façade"), "(max-width:900px) 92vw, 46vw")}<figcaption>{t("La stessa sede oggi.", "The same site today.")}</figcaption></figure></section>'
        + f'<section class="grigio"><div class="largo">{capo(t("La festa dei settant’anni", "The seventieth birthday"), t("Ottobre 2026: ci siamo ritrovati in azienda, tra le sezionatrici.", "October 2026: we met at the company, among the panel saws."))}<div class="festa">{"".join(f"<button type=button class=foto>{img(a, t(b), c)}</button>" for a, b, c in [("festa70", ("Foto di gruppo per i 70 anni, tra le macchine", "Group photo for the 70th anniversary, among the machines"), "(max-width:900px) 92vw, 62vw"), ("torta", ("Il taglio della torta dei 70 anni", "Cutting the 70th anniversary cake"), "(max-width:900px) 46vw, 30vw"), ("pergamena", ("La consegna della pergamena", "Presenting the certificate"), "(max-width:900px) 46vw, 30vw")])}</div></div></section>' + chiusura(t('Il prossimo pezzo di storia è il tuo.', 'The next chapter is yours.')))
def persone():
    r = ''.join(f'<li><div><h3>{n}</h3><p>{t(a)}</p></div><p>{t(b)}</p><a href="mailto:{m}@putschmeniconi.com">{m}@putschmeniconi.com</a></li>' for n, a, b, m in D.PERSONE)
    return (titolo(t('Chi ti risponde', 'Who answers you'), t('Ogni Paese ha una persona di riferimento. Trova la tua e scrivile direttamente.', 'Every country has its contact person. Find yours and write to them directly.'), [(t('Azienda', 'Company'), 'azienda/'), (t('Persone', 'People'), '')])
        + f'<section class="largo"><ul class="persone">{r}</ul></section><section class="largo"><figure class="grande">{img("ligna", t("Il gruppo Putsch Meniconi alla fiera Ligna 2025", "The Putsch Meniconi team at the Ligna 2025 fair"), "92vw")}<figcaption>Ligna 2025, {t("Hannover", "Hanover")}.</figcaption></figure></section><section class="grigio"><div class="largo due"><div>{video("persone", "Al lavoro in officina", "At work in the workshop")}</div><div><h2>{t("E chi la costruisce", "And who builds it")}</h2><p class="intro">{t("Progettisti, saldatori, montatori, magazzinieri. La macchina che compri passa dalle loro mani, tutte a Poggibonsi.", "Designers, welders, fitters, warehouse staff. The machine you buy passes through their hands, all of them in Poggibonsi.")}</p></div></div></section>' + chiusura())
def gruppo():
    v = [('Hagen', ('Germania, sede centrale', 'Germany, headquarters')), ('Poggibonsi', ('Italia, Putsch Meniconi', 'Italy, Putsch Meniconi')), ('Asheville', ('Stati Uniti, Putsch & Company', 'United States, Putsch & Company')), ('Valladolid', ('Spagna, Putsch Nerva', 'Spain, Putsch Nerva')), ('Aachen', ('Germania, Fontaine', 'Germany, Fontaine')), ('Zeven', ('Germania, Putsch CST', 'Germany, Putsch CST')), ('Bergen', ('Norvegia, Putsch Stord', 'Norway, Putsch Stord')), (t('Nové Město', 'Nové Město'), ('Repubblica Ceca', 'Czech Republic')), (t('Russia', 'Russia'), ('Putsch Russia', 'Putsch Russia'))]
    return (titolo(t('Il gruppo Putsch', 'The Putsch group'), t('Una famiglia di aziende di macchine nata ad Hagen, in Germania. Noi siamo quella dei pannelli.', 'A family of engineering companies from Hagen, Germany. We are the panel people.'), [(t('Azienda', 'Company'), 'azienda/'), (t('Gruppo', 'Group'), '')])
        + f'<section class="largo due"><div><p class="intro">{t("L’azienda di Poggibonsi nasce nel 1956 dall’incontro con il gruppo tedesco Putsch, di cui fa parte ancora oggi. Nel gruppo si costruiscono macchine per l’industria dello zucchero e per altri settori: il taglio dei pannelli si fa qui.", "The Poggibonsi company was born in 1956 from the meeting with the German Putsch group, and is still part of it today. The group builds machines for the sugar industry and other sectors: panel cutting is done here.")}</p></div><div>{dl([(a, t(b)) for a, b in v])}</div></section><div class="pieno">{video("sede", "Lo stabilimento di Poggibonsi", "The Poggibonsi plant")}</div>' + chiusura())
def etica():
    v = [(('Le persone', 'People'), ('Vogliamo collaboratori partecipi, che crescono con l’azienda. Sicurezza e formazione vengono prima della fretta.', 'We want people who take part and grow with the company. Safety and training come before haste.')), (('I clienti', 'Customers'), ('Ascoltiamo la richiesta, proponiamo la macchina adatta e restiamo accanto dopo la vendita.', 'We listen to the request, suggest the right machine and stay close after the sale.')),
         (('Le regole', 'Rules'), ('Ogni macchina esce con la dichiarazione di conformità alle norme nazionali e alle direttive europee.', 'Every machine leaves with its declaration of conformity to national rules and European directives.')), (('L’ambiente', 'The environment'), ('Meno sfrido significa meno materiale buttato: lo misuriamo anche nel software della SmartCut.', 'Less waste means less material thrown away: that is what the SmartCut software is for.'))]
    return titolo(t('Le regole che ci diamo', 'The rules we set ourselves'), t('Tradizione artigiana, rispetto di chi lavora, impegno verso chi compra. Le mettiamo per iscritto.', 'Craft tradition, respect for those who work, commitment to those who buy. We put it in writing.'), [(t('Azienda', 'Company'), 'azienda/'), (t('Etica', 'Ethics'), '')]) + f'<section class="largo">{dl([(t(a), t(b)) for a, b in v], "reparti")}</section>' + chiusura()
def finanz():
    a = [(t('Obiettivo', 'Aim'), t('Consolidare la presenza sui mercati esteri: fiere internazionali, promozione, software per integrare gestione e produzione.', 'Strengthening our presence on foreign markets: international fairs, promotion, software to integrate management and production.')), (t('Periodo', 'Period'), t('aprile 2025 – luglio 2026', 'April 2025 – July 2026')), (t('Budget totale', 'Total budget'), t('125.700,00 euro', '€ 125,700.00')), (t('Cofinanziamento Regione Toscana', 'Co-funding by Regione Toscana'), t('42.224,00 euro', '€ 42,224.00'))]
    b = [(t('Obiettivo', 'Aim'), t('Nuovo gestionale, cloud, cybersicurezza e tracciabilità, per rendere più efficiente la produzione.', 'New management software, cloud, cybersecurity and traceability, to make production more efficient.')), (t('Bando', 'Call'), t('PR Toscana FESR 2021-2027, OP1 OS1, Azione 1.1.3 “Servizi per l’innovazione”, bando Impresa Digitale', 'PR Toscana FESR 2021-2027, OP1 OS1, Action 1.1.3 “Services for innovation”, Impresa Digitale call')), (t('Periodo', 'Period'), t('aprile 2024 – maggio 2025', 'April 2024 – May 2025')), (t('Budget totale', 'Total budget'), t('150.000 euro', '€ 150,000')), (t('Cofinanziamento Regione Toscana', 'Co-funding by Regione Toscana'), t('79.875 euro', '€ 79,875'))]
    return titolo(t('Finanziamenti pubblici', 'Public funding'), t('Due progetti cofinanziati dalla Regione Toscana con il Programma regionale FESR 2021-2027.', 'Two projects co-funded by Regione Toscana under the ERDF Regional Programme 2021-2027.'), [(t('Azienda', 'Company'), 'azienda/'), (t('Finanziamenti pubblici', 'Public funding'), '')]) + f'<section class="largo due"><div><h2>Putsch International</h2>{dl(a)}</div><div><h2>Sicur-Putsch</h2>{dl(b)}</div></section><p class="largo">{est(D.PF + "sicur-putsch-programma-regionale-toscana-fesr-2021-2027/", t("La pagina originale con i loghi dei finanziatori", "The original page with the funders’ logos"))}</p>'
def storie():
    r = ''
    for x in D.STORIE:
        md = video(x[7], x[4][0], x[4][1])
        r += f'<li>{md}<a href="{u(f"storie/{x[0]}/")}"><span class="data">{t(x[1])}{", " + x[2] if x[2] else ""}</span><h2>{t(x[4])}</h2></a></li>'
    return titolo(t('Chi le usa, e da quanto', 'Who uses them, and for how long'), t('Dieci storie girate nelle officine dei clienti: falegnami, vetrai, stampatori, un’accademia d’arte.', 'Ten stories filmed at our customers’ premises: joiners, glass makers, printers, an art academy.'), [(t('Storie', 'Stories'), '')]) + f'<section class="largo"><ul class="storie">{r}</ul></section>' + chiusura()
def storia1(i):
    x = D.STORIE[i]; k, chi, dove, mac, tit, par, cit, film, inter = x; poi = D.STORIE[(i + 1) % len(D.STORIE)]
    c = f'<blockquote><p>{t("«" + cit[0] + "»", "“" + cit[1] + "”")}</p></blockquote>' if cit else ''
    q = f'<aside><h2 class="piccolo">{t("La macchina", "The machine")}</h2>{scheda(mac, "(max-width:900px) 92vw, 30vw")}</aside>' if mac else ''
    return f"""<section class="largo titolo">{briciole([(t('Storie', 'Stories'), 'storie/'), (t(chi), '')])}<h1>{t(tit)}</h1><p class="intro">{t(chi)}{', ' + dove if dove else ''}</p></section>
<div class="pieno">{video(film, tit[0], tit[1])}</div>
<section class="largo racconto{'' if q else ' solo'}"><div>{''.join(f'<p>{t(p)}</p>' for p in par)}{c}{intervista(inter, film, t(chi))}</div>{q}</section>
<a class="poi" href="{u(f'storie/{poi[0]}/')}"><div class="largo"><span>{t('La prossima storia', 'Next story')}</span><b>{t(poi[4])}</b></div></a>"""

def mod_macchina(x):
    r = f'<fieldset data-nome="{t("Incisore", "Scoring unit")}"><legend>{t("Incisore", "Scoring unit")} <small>({t("facoltativo", "optional")})</small></legend><div class="scelte">' + ''.join(f'<label><input type="radio" name="incisore" value="{a}">{a}</label>' for a in (t('con incisore', 'with scoring unit'), t('senza incisore', 'without scoring unit'))) + '</div></fieldset>'
    return recapiti() + f'<div class="coppia">{campo("matricola", t("Numero di matricola", "Serial number"), req=True)}{campo("modello", t("Modello", "Model"), extra="list=modelli")}</div><datalist id="modelli">{"".join(f"<option value={chr(34)}{nome(m)}{chr(34)}>" for m in D.MACCHINE)}</datalist>{r}{campo("messaggio", x, "area", True)}'
def assistenza():
    return (titolo(t('Una macchina ferma costa. Chiamaci.', 'A stopped machine costs money. Call us.'), t('Scrivi matricola e problema: ti ricontattiamo noi.', 'Send us the serial number and the problem: we will get back to you.'), [(t('Assistenza', 'Service'), '')], f'<div class="bottoni"><a class="btn" href="tel:{TEL}">{t("Chiama lo 0577 90311", "Call +39 0577 90311")}</a>{va("assistenza/ricambi/", t("Ti serve un ricambio?", "Need a spare part?"))}</div>')
        + f'<section class="largo due modulo"><div>{video("montaggio", "Un tecnico monta una sezionatrice", "A technician installs a panel saw", "alto")}</div><div><h2>{t("Richiesta di assistenza", "Service request")}</h2>{modulo(t("Richiesta di assistenza", "Service request"), mod_macchina(t("Che cosa succede", "What is happening")), t("Prepara la richiesta", "Prepare the request"))}<p class="nota">{t("Una foto aiuta: allegala al messaggio prima di inviarlo.", "A photo helps: attach it to the message before sending.")}</p></div></section>'
        + f'<section class="grigio"><div class="largo">{capo(t("Dal primo giorno in poi", "From day one onwards"))}{dl([(t("Montaggio", "Installation"), t("I nostri tecnici o i rivenditori autorizzati installano la macchina e la mettono a punto.", "Our technicians or authorised dealers install the machine and set it up.")), (t("Conformità", "Conformity"), t("All’installazione consegniamo la dichiarazione di conformità alle direttive europee CE.", "On installation we hand over the declaration of conformity to EC directives.")), (t("Ricambi", "Spare parts"), t("Oltre 20.000 articoli in magazzino, anche per macchine di venti o più anni fa.", "Over 20,000 items in stock, even for machines twenty or more years old.")), (t("Da remoto", "Remotely"), t("La SVP 1080 si collega a internet per la diagnosi e gli aggiornamenti.", "The SVP 1080 connects to the internet for diagnosis and updates."))], "reparti")}</div></section>')
def ricambi():
    return (titolo(t('Il pezzo che cerchi, probabilmente, ce l’abbiamo', 'We probably have the part you need'), t('Oltre 20.000 articoli in magazzino, spediti in tutto il mondo. Anche per sezionatrici di venti o più anni fa.', 'Over 20,000 items in stock, shipped worldwide. Even for panel saws twenty or more years old.'), [(t('Assistenza', 'Service'), 'assistenza/'), (t('Ricambi', 'Spare parts'), '')])
        + f'<section class="largo due modulo"><div>{video("magazzino", "Il magazzino ricambi: scaffali e un pezzo etichettato", "The spare parts store: shelves and a labelled part", "alto")}</div><div><h2>{t("Richiesta di ricambi", "Spare parts request")}</h2><p>{t("La matricola è sulla targhetta della macchina: con quella troviamo il pezzo giusto.", "The serial number is on the machine’s plate: with that we can find the right part.")}</p>{modulo(t("Richiesta di ricambi", "Spare parts request"), mod_macchina(t("Quale pezzo ti serve", "Which part do you need")), t("Prepara la richiesta", "Prepare the request"))}</div></section>')
def notizie():
    a = ''.join(f'<li><a href="{u(p)}">{img(f, "", "(max-width:700px) 92vw, 30vw")}<span class="data">{t(d)}</span><h2>{t(n)}</h2><p>{t(x)}</p></a></li>' for d, n, x, f, p in D.NOTIZIE if f)
    b = ''.join(f'<li><a href="{p}"{FUORI}><b>{t(n)}</b><span>{t(d)}. {t(x)}</span></a></li>' for d, n, x, f, p in D.NOTIZIE if not f)
    return titolo(t('Notizie e fiere', 'News and fairs'), t('Dove siamo stati e che cosa è cambiato in azienda.', 'Where we have been and what has changed at the company.'), [(t('Notizie', 'News'), '')]) + f'<section class="largo nuove"><ul class="tre">{a}</ul><ul class="righe">{b}</ul></section>' + chiusura()
def documenti():
    W = D.WP; g = [(('Catalogo generale, italiano e francese', 'General catalogue, Italian and French'), '2022/07/catalogo-generale-ita-fra-2022.pdf'), (('Catalogo generale, inglese e spagnolo', 'General catalogue, English and Spanish'), '2022/07/catalogo-generale-eng-spa-2022-putsch-meniconi.pdf'), (('Catalogo, inglese e tedesco', 'Catalogue, English and German'), '2026/12/Catalogo-rev-16_eng-tedesco_rev2-.pdf')]
    g[0] = (g[0][0], '2022/06/catalogo-generale-ita-fra-2022.pdf')
    r = ''.join(f'<li><h3><a href="{u(f"macchine/{m[0]}/")}">{nome(m)}</a></h3><p>{"".join(est(p, t(x)) for x, p in m[10])}</p></li>' for m in D.MACCHINE)
    return titolo(t('Cataloghi e schede', 'Catalogues and data sheets'), t('Tutti i documenti in PDF, da scaricare senza lasciare i tuoi dati.', 'Every document in PDF, to download without leaving your details.'), [(t('Cataloghi', 'Catalogues'), '')]) + f'<section class="largo due"><h2>{t("I cataloghi", "The catalogues")}</h2><div class="colonna">{"".join(est(W + p, t(x)) for x, p in g)}</div></section><section class="grigio"><div class="largo"><h2>{t("Modello per modello", "Model by model")}</h2><ul class="schede">{r}</ul></div></section>'
def contatti():
    op = ''.join(f'<option value="{m[0]}">{nome(m)}</option>' for m in D.MACCHINE)
    return (titolo(t('Dicci che cosa tagli', 'Tell us what you cut'), t('Con materiale, misura del pannello e spazio disponibile possiamo già consigliarti la macchina. Il preventivo arriva entro 48 ore.', 'With the material, the panel size and the space available we can already suggest a machine. The quotation arrives within 48 hours.'), [(t('Contatti', 'Contact'), '')])
        + f"""<section class="largo due modulo"><div><h2>{t('Dove siamo', 'Where we are')}</h2>{dl([(t('Indirizzo', 'Address'), f'Via Irlanda 1, 53036 Poggibonsi (Siena){t("", ", Italy")}<br><a href="{MAPPA}"{FUORI}>{t("Apri la mappa", "Open the map")}</a>'), (t('Telefono', 'Phone'), f'<a href="tel:{TEL}">{t(TELT, "+39 0577 90311")}</a>'), ('Email', f'<a href="mailto:{MAIL}">{MAIL}</a>'), (t('Vendite', 'Sales'), f'<a href="{u("azienda/persone/")}">{t("Chi segue il tuo Paese", "Who covers your country")}</a>')])}{img('sede', t('La sede di Putsch Meniconi a Poggibonsi', 'The Putsch Meniconi headquarters in Poggibonsi'), '(max-width:900px) 92vw, 46vw')}</div>
<div><h2>{t('Chiedi un preventivo', 'Ask for a quotation')}</h2>{modulo(t('Richiesta di preventivo', 'Quotation request'), recapiti() + f'<div class="campo"><label for="macchina">{t("Macchina", "Machine")} <small>({t("facoltativo", "optional")})</small></label><select id="macchina" name="macchina"><option value="">{t("Consigliatemi voi", "Please advise me")}</option>{op}</select></div>' + f'<div class="coppia">{campo("materiale", t("Materiale", "Material"))}{campo("pannello", t("Misura del pannello", "Panel size"), extra="placeholder=" + t("4200x2200", "4200x2200"))}</div>' + campo('messaggio', t('La tua richiesta', 'Your request'), 'area', True), t('Prepara la richiesta', 'Prepare the request'))}</div></section>""")
def privacy():
    v = [(('Titolare', 'Data controller'), (f'Putsch Meniconi S.p.A., Via Irlanda 1, 53036 Poggibonsi (Siena), {MAIL}.', f'Putsch Meniconi S.p.A., Via Irlanda 1, 53036 Poggibonsi (Siena), Italy, {MAIL}.')),
         (('Che cosa succede quando compili un modulo', 'What happens when you fill in a form'), ('Il sito non registra e non spedisce i dati. Il modulo prepara un messaggio nel tuo programma di posta: lo leggi, lo completi e decidi tu se inviarlo. Se lo invii, usiamo i dati solo per risponderti e per gestire la richiesta.', 'The site does not store or send your data. The form prepares a message in your email program: you read it, complete it and decide whether to send it. If you do, we use the data only to reply and to handle your request.')),
         (('Cookie e contenuti esterni', 'Cookies and external content'), ('Questo sito non usa cookie di profilazione né strumenti di statistica. I video con l’audio partono solo quando premi il pulsante e arrivano dal server di putschmeniconi.com. Mappe, social e documenti PDF si aprono sui rispettivi siti.', 'This site uses no profiling cookies and no analytics. Videos with sound start only when you press the button and come from the putschmeniconi.com server. Maps, social media and PDF documents open on their own sites.')),
         (('I tuoi diritti', 'Your rights'), (f'Puoi chiedere accesso, correzione o cancellazione dei tuoi dati, limitarne l’uso o opporti, come previsto dal Regolamento UE 2016/679, scrivendo a {MAIL}. Puoi anche rivolgerti al Garante per la protezione dei dati personali.', f'You can ask to access, correct or delete your data, restrict or object to its use, as provided by Regulation (EU) 2016/679, by writing to {MAIL}. You can also contact the Italian data protection authority.'))]
    return titolo(t('Privacy e cookie', 'Privacy and cookies'), t('Poche righe, tutte vere.', 'A few lines, all of them true.'), [(t('Privacy', 'Privacy'), '')]) + '<section class="largo testo">' + ''.join(f'<h2>{t(a)}</h2><p>{t(b)}</p>' for a, b in v) + '</section>'

# ---- scrittura: ogni pagina due volte, con il collegamento alla gemella
T0 = ('Sezionatrici verticali per legno, compositi e vetro | Putsch Meniconi, Poggibonsi', 'Vertical panel saws for wood, composites and glass | Putsch Meniconi')
P = [('', T0, ('Sezionatrici verticali e orizzontali, centri di lavoro CNC e macchine per il taglio del vetro. Costruite a Poggibonsi dal 1964.', 'Vertical and horizontal panel saws, CNC machining centres and glass saws. Built in Poggibonsi, Tuscany, since 1964.'), home),
     ('macchine/', ('Tutte le macchine', 'All machines'), ('Ventitré macchine per il taglio dei pannelli, da filtrare per materiale, lunghezza e modo di lavorare.', 'Twenty-three panel cutting machines, filtered by material, length and way of working.'), macchine)]
P += [(f'macchine/{m[0]}/', (m[2] if isinstance(m[2], str) else m[2][0], m[2] if isinstance(m[2], str) else m[2][1]), (f'{m[7][0]} Dati tecnici, schede e preventivo.', f'{m[7][1]} Technical data, data sheets and quotation.'), (lambda m=m: macchina(m))) for m in D.MACCHINE]
P += [('materiali/', ('Materiali', 'Materials'), ('Legno, plastica, compositi, materiali speciali e vetro: che cosa si taglia con una sezionatrice verticale.', 'Wood, plastics, composites, special materials and glass: what a vertical panel saw can cut.'), materiali)]
P += [(f'materiali/{m[0]}/', (f'Taglio {m[1][0].lower()}', f'Cutting: {m[1][1].lower()}'), m[2], (lambda m=m: materiale(m))) for m in D.MATERIALI]
P += [('azienda/', ('Azienda', 'Company'), ('Progettazione, saldatura, montaggio e collaudo di sezionatrici in 9.000 metri quadri a Poggibonsi.', 'Design, welding, assembly and testing of panel saws in 9,000 square metres in Poggibonsi.'), azienda),
      ('azienda/storia/', ('Storia', 'History'), ('Dal 1956 a oggi: dalle macchine per lo zucchero alle sezionatrici verticali.', 'From 1956 to today: from sugar machinery to vertical panel saws.'), storia),
      ('azienda/persone/', ('Persone', 'People'), ('Direzione e referenti commerciali, Paese per Paese.', 'Management and sales contacts, country by country.'), persone),
      ('azienda/gruppo/', ('Il gruppo Putsch', 'The Putsch group'), ('Le sedi del gruppo Putsch nel mondo.', 'The Putsch group around the world.'), gruppo),
      ('azienda/etica/', ('Etica', 'Ethics'), ('Persone, clienti, regole, ambiente.', 'People, customers, rules, environment.'), etica),
      ('azienda/finanziamenti/', ('Finanziamenti pubblici', 'Public funding'), ('Progetti cofinanziati dalla Regione Toscana, PR FESR 2021-2027.', 'Projects co-funded by Regione Toscana, ERDF 2021-2027.'), finanz),
      ('storie/', ('Storie dei clienti', 'Customer stories'), ('Dieci clienti raccontano le loro sezionatrici Putsch Meniconi.', 'Ten customers talk about their Putsch Meniconi panel saws.'), storie)]
P += [(f'storie/{x[0]}/', (f'{t(x[1])}', x[1] if isinstance(x[1], str) else x[1][1]), x[4], (lambda i=i: storia1(i))) for i, x in enumerate(D.STORIE)]
P += [('assistenza/', ('Assistenza tecnica', 'Technical service'), ('Richiesta di assistenza per sezionatrici Putsch Meniconi.', 'Service request for Putsch Meniconi panel saws.'), assistenza),
      ('assistenza/ricambi/', ('Ricambi', 'Spare parts'), ('Oltre 20.000 articoli, anche per macchine di venti anni fa.', 'Over 20,000 items, even for twenty-year-old machines.'), ricambi),
      ('notizie/', ('Notizie e fiere', 'News and fairs'), ('Fiere, macchine nuove e vita dell’azienda.', 'Fairs, new machines and company life.'), notizie),
      ('documenti/', ('Cataloghi e schede', 'Catalogues and data sheets'), ('Cataloghi e schede tecniche in PDF.', 'Catalogues and data sheets in PDF.'), documenti),
      ('contatti/', ('Contatti', 'Contact'), ('Via Irlanda 1, Poggibonsi. Telefono 0577 90311.', 'Via Irlanda 1, Poggibonsi, Italy. Phone +39 0577 90311.'), contatti),
      ('privacy/', ('Privacy e cookie', 'Privacy and cookies'), ('Come trattiamo i dati.', 'How we handle data.'), privacy)]
for p, tt, de, fn in P:
    for k, l in enumerate(('it', 'en')):
        s.lang = l; q = tr(p); s.up = '../' * q.count('/')
        s.lang = 'it' if k else 'en'; gemella = s.u(tr(p)); s.lang = l
        altra = f'<a class="lingua" href="{gemella}" hreflang="{"en" if l == "it" else "it"}" lang="{"en" if l == "it" else "it"}">{"English" if l == "it" else "Italiano"}</a>'
        s.pagina(q, tt[k], de[k], fn, lang=l, menu=menu(l == 'it'), altra=altra, c='home' if not p else '')
print(len(s.pagine), 'pagine')
