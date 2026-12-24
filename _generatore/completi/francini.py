"""Francini Macchine Agricole, Barberino Tavarnelle: sito completo. Lancia: python3 _generatore/completi/francini.py"""
import json, re
from telaio import Sito, ico, campo, h
from blocchi import CSS, Blocchi, leggi, persona, scelte, privacy
from francini_dati import CAT, F, S, CARICHI, ACC, O, mis, num

MAIL, TEL = 'info@francinirimorchi.it', '+390558077551'
MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=Francini+Macchine+Agricole+Via+dell%27Artigianato+50+Barberino+Tavarnelle'
MENU = [('Rimorchi', None, [('Cerca per carico e portata', 'gamma/', 'Tutti i modelli, con i filtri')] + [(n, k + '/', x) for k, n, _, x in CAT]),
        ('Doppio uso', 'doppio-uso/'), ('Serie uva', 'serie-uva/'), ('Accessori', 'accessori/'), ('Azienda', 'azienda/')]
def logo(s): return f'<img src="{s.up}img/logo.svg" width="360" height="78" alt="Francini Rimorchi Agricoli">'
def piede(s):
    l = lambda v: ''.join(f'<li><a href="{s.u(p)}">{t}</a></li>' for t, p in v)
    return f'''<footer><div class="largo"><div class="griglia"><div><span class="logo">{logo(s)}</span><address>Via dell'Artigianato 50<br>50028 Barberino Tavarnelle (Firenze)</address></div>
<div><h2>Rimorchi</h2><ul>{l([(n, k + '/') for k, n, _, _ in CAT[:5]])}</ul></div><div><h2>E anche</h2><ul>{l([(n, k + '/') for k, n, _, _ in CAT[5:]] + [('Accessori', 'accessori/')])}</ul></div>
<div><h2>Contatti</h2><ul><li><a href="tel:{TEL}">055 8077551</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="{s.u('contatti/')}">Dove siamo</a></li><li><a href="{s.u('azienda/')}">Azienda</a></li></ul></div></div>
<div class="fine"><span>Francini Macchine Agricole S.r.l., P. IVA IT04221130489, REA FI-427648, capitale sociale 80.000 € i.v.</span><a href="{s.u('privacy/')}">Privacy e cookie</a></div></div></footer>'''
s = Sito('francini-rimorchi', 'Francini', '#b32c12', 'F', CSS + leggi('francini.css'), leggi('francini.js'), MENU, piede, logo, lambda s: f'<a class="btn" href="{s.u("contatti/")}">Contatti</a>', 'archivo.woff2',
         {'@type': 'Organization', 'name': 'Francini Macchine Agricole S.r.l.', 'vatID': 'IT04221130489', 'telephone': '+39 055 8077551', 'email': MAIL, 'address': {'@type': 'PostalAddress', 'streetAddress': "Via dell'Artigianato 50", 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'}})
b = Blocchi(s); u, btn, va, titolo, capo = s.u, b.btn, b.va, b.titolo, b.capo
def img(n, alt='', sizes='100vw', c='', **k): return s.img(str(n), alt, sizes, c, **k)
def punti(n): return f'{n:,}'.replace(',', '.')
MEZZA = '(max-width:900px) 92vw, 46vw'
NCAT = {k: n for k, n, _, _ in CAT}
def url(f): return f'{f[0]}/{f[1]}/'
MODELLI = sorted({m['t'] for x in S.values() for m in x['mod'] if m['t'] and not m['t'].startswith('Kit')})

COL = {'dimensione pianale e sponde mt.': 'Pianale e sponde (m)', 'dimensione pianale mt.': 'Pianale (m)', 'dimensione cassone mt.': 'Cassone (m)', 'Tara Kg.': 'Tara (kg)', 'massa omol. compl.': 'Massa omologata (kg)', 'massa compl.': 'Massa complessiva (kg)', 'Contenuto mc.': 'Contenuto (m³)', 'Contenuto lt.': 'Contenuto (l)', 'Contenuto hi. / Kg.': 'Contenuto (hl / kg)', 'Cisterna lt.': 'Cisterna (l)', 'Litri': 'Cisterna (l)', 'larghezza mt.': 'Larghezza (m)', 'profondità cm.': 'Profondità (cm)', 'altezza spalliera cm.': 'Spalliera (cm)', 'larg. Ingombro max mt.': 'Ingombro (m)', 'altezza di carico mt.': 'Carico (m)', 'altezza di scarico mt.': 'Scarico (m)'}
def portata(m):
    d = m['d']; o, t = num(d.get('massa omol. compl.', '') or d.get('massa compl.', '')), num(d.get('Tara Kg.', '')); return o - t if o and t else 0
def cella(c, v):
    if c.startswith('dimens'): return mis(v)
    return '/'.join(punti(int(x)) if x.strip().isdigit() and int(x) > 999 else x for x in v.split('/'))
def tabella(x):
    if x['i'] == 62:  # stesse cisterne per ogni pompa: una riga per allestimento
        g = {}
        for m in x['mod']: g.setdefault(re.sub(r'\b(aps|bp)\b', lambda k: k[0].upper(), m['nota']), []).append(m['d']['Litri'])
        return b.tabella(['Allestimento', 'Cisterna (litri)'], [(k, ', '.join(v)) for k, v in g.items()], '', x['h'])
    cols = [c for c in COL if any(c in m['d'] for m in x['mod'])]
    po, go = any(portata(m) for m in x['mod']), any(m['g'] for m in x['mod'])
    note = {m['nota'] for m in x['mod']}; una = len(note) == 1
    vn = not una and any(note); mo = any(m['t'] for m in x['mod'])
    t = (['Modello'] if mo else []) + [COL[c] for c in cols] + (['Portata utile (kg)'] if po else []) + (['Ruote'] if go else []) + (['Note'] if vn else [])
    R = []
    for m in x['mod']:
        g = ''
        if m['g']:
            g = '<ul class="gomme">' + ''.join(f'<li>{a}{f"<small>fino a {punti(q)} kg</small>" if q else ""}</li>' for a, q in m['g']) + '</ul>'
            if len(m['g']) > 2: g = f'<details><summary>{len(m["g"])} gommature</summary>{g}</details>'
        R.append(([m['t']] if mo else []) + [cella(c, m['d'].get(c, '')) for c in cols] + ([f'<b>{punti(portata(m))}</b>' if portata(m) else ''] if po else []) + ([g] if go else []) + ([m['nota']] if vn else []))
    n = next(iter(note)) if una else ''
    return b.tabella(t, R, 'schede', x['h']) + (f'<p class="nota">{n[0].upper() + n[1:]}.</p>' if n else '')
def variante(x):
    v = [('ruote ' + x['ruote']) if x['ruote'] else '', ('freno ' + x['freno'].replace('meccanica', 'meccanico').replace('idraulica', 'idraulico').replace('pneumatica', 'pneumatico')) if x['freno'] else '']
    return ', '.join(a for a in v if a)
# schede della stessa famiglia che differiscono per altro: come si inclina, timone, comando
ALTRO = {28: 'inclinazione meccanica', 87: 'inclinazione meccanica', 22: 'inclinazione idraulica', 88: 'inclinazione idraulica', 74: 'inclinazione idraulica', 75: 'inclinazione meccanica', 23: 'timone diritto', 36: 'timone a V', 65: 'pianale fisso', 1: 'pianale inclinabile, ruote esterne', 43: 'ribaltamento meccanico', 79: 'ribaltamento idraulico', 17: 'due assi ravvicinati'}
def etichetta(x):
    if x['i'] in (65, 1, 23, 36, 43, 79): return ALTRO[x['i']].capitalize()
    return ', '.join(a for a in (variante(x), ALTRO.get(x['i'], '')) if a).capitalize()
def minmax(f, fn):
    v = [q for i in f[4] for m in S[i]['mod'] for q in [fn(m)] if q]; return (min(v), max(v)) if v else None
def riga(f):
    q = minmax(f, portata); n = len({m['t'] for i in f[4] for m in S[i]['mod'] if m['t']})
    p = f'{n} modelli' if n > 1 else ''
    if q: p += (', ' if p else '') + (f'portata da {punti(q[0])} a {punti(q[1])} kg' if q[0] != q[1] else f'portata {punti(q[0])} kg')
    return p[0].upper() + p[1:] if p else ''
def scheda(f, cat=False):
    return f'<li><a href="{u(url(f))}"><span class="im">{img(f[5][0], f[2], "(max-width:620px) 92vw, (max-width:1000px) 46vw, 31vw")}</span><h3>{f[2]}</h3><p>{riga(f)}</p></a></li>'
def cate(c):
    k, n, i, x = c
    return f'<li><a href="{u(k + "/")}"><span class="rit">{img(i, "", "240px")}</span><span><h3>{n}</h3><p>{x}</p></span></a></li>'
def fine(t, x, q=''): return f'<section class="sez rossa"><div class="largo chiama"><h2>{t}</h2><div><p class="intro">{x}</p><div class="fila">{btn("contatti/" + q, "Scrivici", "bianco")}<a class="btn vuoto" href="tel:{TEL}">055 8077551</a></div></div></div></section>'

def scena():
    r = ''.join(f'<path d="M{x} 224V280"/>' for x in range(500, 920, 42))
    cing = '<g id="cing"><g transform="scale(1.22)"><path class="fumo" d="M-34 -78v-34"/><path class="cor" d="M-66 -34V-66Q-66 -76 -56 -76H-6V-58H8V-62H50Q58 -62 58 -52V-34Z"/><path class="cofano" d="M-58 -64H-20M-58 -54H-20"/><path class="tetto" d="M2 -128H56M8 -126L4 -62M50 -126V-64"/><path class="fumo" d="M34 -62V-84M10 -66L18 -82"/><rect class="cing" x="-72" y="-36" width="144" height="36" rx="18"/><g class="rulli"><circle cx="-52" cy="-18" r="12"/><circle cx="-18" cy="-13" r="8"/><circle cx="16" cy="-13" r="8"/><circle cx="52" cy="-18" r="12"/></g><rect class="maglie" x="-70" y="-34" width="140" height="32" rx="16"/></g></g>'
    return f'''<svg id="scena" viewBox="0 -30 1400 460" aria-hidden="true" focusable="false"><rect class="terra" x="-600" y="400" width="2600" height="200"/>
<g id="uva"></g><g id="tram"><path class="acciaio" d="M922 344H1112L1090 400H944Z"/></g>
<g id="rim"><path class="telaio" d="M286 322L430 296H700"/><circle class="occhio" cx="280" cy="323" r="9"/><path class="piede" d="M396 300V396M382 398h28"/>
<path class="pist" id="pist"/><g id="sotto"><path class="telaio" d="M440 293H925"/><g id="casse"><path class="piano" d="M470 284H930"/><g id="sponde"><rect class="sponda" x="470" y="222" width="460" height="62"/><g class="nerv">{r}</g><rect class="targa" x="600" y="240" width="118" height="26"/><text x="659" y="259">francini</text></g><path class="rampa" id="rampa" d="M0 0H64"/></g></g>
<g id="ruota" transform="translate(680 352)"><circle class="gomma" r="48"/><circle class="cerchio" r="25"/><path class="dadi" d="M0 -17V17M-17 0H17"/></g></g>{cing}</svg>'''

# ---------------------------------------------------------------- Home
s.pagina('', "Francini, rimorchi agricoli a Barberino Tavarnelle", "Rimorchi agricoli costruiti a Barberino Tavarnelle: trilaterali, posteriori, doppio uso, carrelloni, portabins e cassoni inox per uva. Cerca per carico e portata.", lambda: f'''
<section class="apre">{s.video('vendemmia', 'La vendemmia a mano, poi un trattore al lavoro tra i filari', True)}<div class="largo"><h1>Oggi l'uva,<br>domani il cingolato</h1><div class="sotto-t"><p class="intro">Lo stesso rimorchio ribalta il raccolto su tre lati e poi si abbassa fino a terra per far salire il trattore. Lo costruiamo a Barberino Tavarnelle, insieme a tutti gli altri.</p><div class="fila">{btn('gamma/', 'Trova il tuo rimorchio', 'bianco')}{btn('doppio-uso/', 'Il doppio uso', 'vuoto')}</div></div></div></section>
<section class="sez"><div class="largo"><div class="capo"><h2>Due lavori, un rimorchio</h2><div><p class="intro">Sono due foto dello stesso doppio uso. A sinistra scarica, a destra aspetta il cingolato: un martinetto idraulico ha portato a terra il fondo del pianale.</p></div></div><div class="due">{img(92, 'Rimorchio doppio uso con il pianale ribaltato', MEZZA)}{img(91, 'Lo stesso rimorchio con la parte posteriore a terra per caricare un cingolato', MEZZA)}</div><p style="margin-top:26px">{va('doppio-uso/', 'Come funziona il doppio uso')}</p></div></section>
<section class="sez su"><div class="largo">{capo('Che cosa devi caricare?', f"Parti da lì. Ti mostriamo i modelli adatti, con portata, freni e ruote.")}<ul class="carichi">{''.join(f'<li><a href="{u("gamma/")}?c={k}">{n}{ico("freccia")}</a></li>' for k, n in CARICHI)}</ul></div></section>
<section class="sez chiara"><div class="largo">{capo(f'{len(MODELLI)} modelli, nove famiglie', "Dal rimorchietto per il motocoltivatore al tandem da 14 tonnellate. Quasi tutti si scelgono con ruote singole o gemellate e con il freno che chiede il tuo trattore.")}<ul class="cate">{''.join(cate(c) for c in CAT)}</ul></div></section>
<section class="vig">{s.video('chianti', 'Vigne sulle colline del Chianti')}<div class="largo"><h2>In vendemmia l'uva deve arrivare intera</h2><p class="intro">Siamo in mezzo al Chianti: una linea per l'uva non poteva mancare. Cassoni inox a tenuta stagna, e un tavolo vibrante che scarica senza schiacciare.</p>{btn('serie-uva/', 'La serie uva', 'bianco')}</div></section>
<section class="sez"><div class="largo duo">{img('paolo', 'Paolo Francini sorride alla guida di un trattore', MEZZA, 'nat')}<div class="t"><h2>Una scelta senza sorprese</h2><p class="intro">Pezzi curati uno per uno, materiali certificati, sistemi costruttivi provati per decenni. E qualcuno che ti risponde, prima e dopo l'acquisto.</p><p>{va('azienda/', "L'azienda")}</p></div></div></section>
{fine('Dicci che cosa trasporti', "E con quale trattore. Ti proponiamo il modello giusto, le ruote e gli accessori che servono davvero.")}''')

# ---------------------------------------------------------------- Ricerca
def righe():
    o = []
    for n, f in enumerate(F):
        for i in f[4]:
            x = S[i]
            for m in x['mod']:
                d = m['d']; dim = next((mis(d[c]) for c in d if c.startswith('dimens')), '')
                if not dim and 'Cisterna lt.' in d: dim = 'cisterna da ' + punti(num(d['Cisterna lt.'])) + ' litri'
                if portata(m): o.append([n, i, m['t'], dim, portata(m), num(d.get('massa omol. compl.', '') or d.get('massa compl.', '')), ''.join(v[0] for v in x['freno'].split(' e ') if v), x['ruote'][:1]])
    return o
RIGHE = righe(); PMAX = max(r[4] for r in RIGHE)
DATI = lambda: json.dumps({'f': [{'n': f[2], 'u': u(url(f)), 'c': f[6].split(), 'i': u(f'img/{f[5][0]}.webp'), 't': NCAT[f[0]]} for f in F], 'e': {i: etichetta(S[i]) for f in F for i in f[4]}, 'r': RIGHE}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
s.pagina('gamma/', 'Cerca il rimorchio per carico e portata', f'Cerca tra tutti i rimorchi Francini per carico, portata utile, freno e ruote.', lambda: f'''{titolo('Trova il tuo rimorchio', "Che cosa carichi e quanto pesa: il resto lo filtriamo noi.", [('Rimorchi', '')])}
<section class="largo trova"><form class="filtri" id="trova" aria-label="Filtri"><fieldset><legend>Che cosa carichi</legend><div class="chips">{''.join(f'<label class="ch"><input type="radio" name="c" value="{k}"{" checked" if k=="raccolto" else ""}>{n}</label>' for k, n in CARICHI)}</div></fieldset>
<div class="curs"><label for="kg"><span>Peso da portare</span><output id="kg-o" for="kg"></output></label><input id="kg" type="range" min="200" max="{PMAX // 100 * 100}" step="100" value="2000"></div>
<fieldset><legend>Freno</legend><div class="chips">{''.join(f'<label class="ch"><input type="radio" name="fr" value="{v}"{" checked" if not v else ""}>{t}</label>' for v, t in [('', 'Qualsiasi'), ('m', 'Meccanico'), ('i', 'Idraulico'), ('p', 'Pneumatico')])}</div></fieldset>
<fieldset><legend>Ruote</legend><div class="chips">{''.join(f'<label class="ch"><input type="radio" name="ru" value="{v}"{" checked" if not v else ""}>{t}</label>' for v, t in [('', 'Qualsiasi'), ('s', 'Singole'), ('g', 'Gemellate')])}</div></fieldset></form>
<div><p class="conta" role="status" id="tr-n"></p><ul class="esiti" id="tr-l"></ul><button type="button" class="btn filo" id="tr-p" hidden>Mostra altri modelli</button><div id="tr-a" class="anche" hidden><p>Per questo carico abbiamo anche questi, che si scelgono per capienza:</p><ul></ul></div><p class="nota">La portata utile è la massa complessiva omologata meno la tara, ricavata dalle schede tecniche. Dipende da allestimento e accessori: la confermiamo nel preventivo.</p><noscript><p>Per usare la ricerca serve JavaScript. Trovi tutti i modelli nelle pagine qui sotto.</p></noscript></div></section>
<script type="application/json" id="dati-r">{DATI()}</script>
<section class="sez chiara"><div class="largo"><h2 class="sp">Oppure sfoglia le famiglie</h2><ul class="cate">{''.join(cate(c) for c in CAT)}</ul></div></section>''', briciole=[('Rimorchi', '')])

# ---------------------------------------------------------------- Categorie
def tre(): return '<ul class="versi">' + ''.join(f'<li><svg viewBox="0 0 220 170" aria-hidden="true"><path class="suolo" d="M0 158h220"/>{v}</svg><h3>{t}</h3><p>{x}</p></li>' for t, x, v in [
    ('A sinistra', 'Lungo il filare o il fosso.', '<g class="cassa a"><path d="M40 60h140v44H40z"/></g><path class="tel" d="M62 110h96"/><circle cx="70" cy="136" r="22"/><circle cx="150" cy="136" r="22"/>'),
    ('A destra', 'Senza girare il trattore.', '<g class="cassa b"><path d="M40 60h140v44H40z"/></g><path class="tel" d="M62 110h96"/><circle cx="70" cy="136" r="22"/><circle cx="150" cy="136" r="22"/>'),
    ('Dietro', 'In tramoggia, in cantina o nel mucchio.', '<g class="cassa c"><path d="M30 66h160v38H30z"/></g><path class="tel" d="M4 122l40-12h132"/><circle cx="128" cy="136" r="22"/>')]) + '</ul>'
TESTI = {
 'trilaterali': ("Tre lati per scaricare", "Dove lo spazio è poco, non serve manovrare: si sceglie il lato e si ribalta. È il rimorchio agricolo più versatile, e va bene per prodotti di ogni genere.", lambda: f'<section class="sez chiara"><div class="largo"><h2 class="sp">Da che parte scarichi?</h2>{tre()}</div></section>'),
 'posteriori': ("Scaricare dietro, semplicemente", "Un solo movimento, per prodotti di ogni genere. Stesse misure e stesse ruote dei trilaterali.", None),
 'doppio-uso': ("Oggi l'uva, domani il cingolato", "Per chi porta il raccolto ma deve anche spostare il cingolato da un campo all'altro. Con un rimorchio solo.", lambda: f'''<section class="palco gial">{scena()}</section><section class="sez"><div class="largo"><h2 class="sp">Che cosa succede</h2><ol class="passi quattro"><li><b>Ribalta su tre lati.</b> Come un trilaterale, con la valvola di fine corsa di serie.</li><li><b>Si abbassa dietro.</b> Un martinetto idraulico porta a terra la parte posteriore del pianale.</li><li><b>Il cingolato sale.</b> Trova la rampa, e davanti un supporto a cui appoggiarsi.</li><li><b>Si torna in piano.</b> E si parte: è omologato per la strada.</li></ol></div></section>'''),
 'carrelloni': ("Per i mezzi che non vanno su strada", "Cingolati, miniescavatori, balloni, bins. Il pianale si inclina, il mezzo sale, il pianale torna orizzontale.", None),
 'meccanici-motrici': ("Piccoli, oppure capaci di spingere", "Da una parte i rimorchi più semplici che facciamo. Dall'altra quelli con le ruote motrici, per boschi e pendenze dove gli altri si fermano.", None),
 'portabins-botti': ("Quello che completa l'azienda", "Portabins per la vendemmia, botti zincate per l'acqua, rimorchietti per il motocoltivatore.", None),
 'pianalini-pale': ("Attaccati ai tre punti", "Quando un rimorchio è troppo: pianalini da 1 a 1,90 metri e pale da 1 a 2 metri, che seguono il trattore ovunque.", None),
 'serie-uva': ("Dal filare alla cantina, intera", "Cassoni inox a tenuta stagna per uva e olive, in tante misure. E la serie MFV, che scarica con la vibrazione.", lambda: f'<section class="vig bassa">{s.video("chianti", "Vigne sulle colline del Chianti")}<div class="largo"><h2>Oltre 2,5 metri da terra</h2><p class="intro">Gli snodi della serie MFV alzano il cassone fino al bordo della tramoggia. Poi il tavolo vibrante fa scendere l’uva, poco alla volta.</p>{btn("serie-uva/vibrazione/", "Il cassone a vibrazione", "bianco")}</div></section>'),
 'giardino-irroranti': ("Per il giardino e per i trattamenti", "Rimorchietti per trattorini, tosaerba, quad e ATV. E gruppi irroranti portati, con la pompa oppure senza.", None),
}
for k, n, i, x in CAT:
    def corpo(k=k, n=n, i=i):
        t, tx, ex = TESTI[k]; fs = [f for f in F if f[0] == k]
        return f'''<section class="cat-t"><div class="largo">{s.briciole([('Rimorchi', 'gamma/'), (n, '')])}<div class="cat-g"><div><h1>{t}</h1><p class="intro">{tx}</p></div>{img(i, n, '420px')}</div></div></section>{ex() if ex else ''}
<section class="sez{' su' if ex and k == 'doppio-uso' else ''}"><div class="largo">{'<h2 class="sp">I modelli</h2>' if ex else ''}<ul class="gamma n{min(len(fs), 4)}">{''.join(scheda(f) for f in fs)}</ul></div></section>{fine('Non sai quale scegliere?', "Dicci che cosa carichi, con che trattore e su che strade. Te lo diciamo noi.")}'''
    s.pagina(k + '/', n, TESTI[k][1], corpo, briciole=[('Rimorchi', 'gamma/'), (n, '')])

# ---------------------------------------------------------------- Famiglie
for f in F:
    def corpo(f=f):
        xs = [S[i] for i in f[4]]; q = minmax(f, portata); fatti = []
        n = len({m['t'] for x in xs for m in x['mod'] if m['t']})
        if n > 1: fatti.append(('Modelli', str(n)))
        if q: fatti.append(('Portata utile', f'{punti(q[0])}-{punti(q[1])} kg' if q[0] != q[1] else f'{punti(q[0])} kg'))
        o = minmax(f, lambda m: num(m['d'].get('massa omol. compl.', '')))
        if o: fatti.append(('Massa omologata', f'{punti(o[0])}-{punti(o[1])} kg' if o[0] != o[1] else f'{punti(o[0])} kg'))
        fr = [v for k, v in [('meccanica', 'meccanico'), ('idraulica', 'idraulico'), ('pneumatica', 'pneumatico')] if any(k in x['freno'] for x in xs)]
        if fr: fatti.append(('Freno', ', '.join(fr)))
        if any(x['ruote'] for x in xs): fatti.append(('Ruote', ', '.join(dict.fromkeys(x['ruote'] for x in xs if x['ruote']))))
        sce = ''
        if len(xs) > 1: sce = f'<fieldset class="varianti"><legend>Scegli la versione</legend><div class="chips">{"".join(f"""<label class="ch"><input type="radio" name="v" value="{x["i"]}"{" checked" if j == 0 else ""}>{etichetta(x)}</label>""" for j, x in enumerate(xs))}</div></fieldset>'
        def blocco(x):
            pc = x['pc']; ul = ''
            if x['i'] == 100:
                j = pc.index('Per MFV2/3'); ul = f'<div class="duo alto"><div><h3>Compreso nella MFV 1</h3><ul class="spunte">{"".join(f"<li>{v}</li>" for v in pc[1:j])}</ul></div><div><h3>Compreso in MFV 2 e MFV 3</h3><ul class="spunte">{"".join(f"<li>{v}</li>" for v in pc[j+1:])}</ul></div></div>'
            elif pc: ul = f'<h3>Compreso di serie</h3><ul class="spunte due-c">{"".join(f"<li>{v}</li>" for v in pc)}</ul>'
            es = b.tabella(['Accessorio', 'Tipo', 'Misura'], [(a, c, d) for a, d, c in x['extra']], '', 'Attacchi e sovrasponde') if x['extra'] else ''
            t = f'<h3 class="v-t">{etichetta(x)}</h3>' if len(xs) > 1 else ''
            return f'<div class="versione" data-v="{x["i"]}">{t}{tabella(x)}{f"<div class=pc>{ul}</div>" if ul else ""}{es}</div>'
        altre = [g for g in F if g[0] == f[0] and g is not f][:3] or [F[0], F[5]]
        return f'''<section class="largo fam">{s.briciole([('Rimorchi', 'gamma/'), (NCAT[f[0]], f[0] + '/'), (f[2], '')])}<div class="fam-g"><div class="fotos n{len(f[5])}">{''.join(f'<button type="button" class="foto">{img(j, f[2] if z == 0 else f"{f[2]}, foto {z+1}", "(max-width:900px) 92vw, 52vw" if z == 0 else "(max-width:900px) 30vw, 17vw", subito=z==0)}</button>' for z, j in enumerate(f[5]))}</div>
<div class="lato"><h1>{f[2]}</h1><p class="intro">{f[3]}</p><dl class="fatti">{''.join(f'<div><dt>{a}</dt><dd>{c}</dd></div>' for a, c in fatti)}</dl><div class="fila"><a class="btn" id="chiedi" href="{u('contatti/')}?m={f[0]}/{f[1]}">Chiedi un preventivo</a><a class="btn filo" href="tel:{TEL}">055 8077551</a></div></div></div></section>
<section class="sez chiara"><div class="largo"><h2 class="sp">Scheda tecnica</h2>{sce}{''.join(blocco(x) for x in xs)}<p class="nota">{'Portata utile: massa omologata meno tara. Il peso accanto alle ruote è la massa potenziale del rimorchio con quella gommatura. ' if q else ''}Dati del listino pubblicato dall'azienda: le caratteristiche finali sono quelle del preventivo. <a href="{u('accessori/')}">Vedi gli accessori</a></p></div></section>
<section class="sez"><div class="largo"><h2 class="sp">Della stessa famiglia</h2><ul class="gamma n3">{''.join(scheda(g) for g in altre)}</ul></div></section>'''
    s.pagina(url(f), f'{f[2]}', f[3], corpo, briciole=[('Rimorchi', 'gamma/'), (NCAT[f[0]], f[0] + '/'), (f[2], '')])

# ---------------------------------------------------------------- Accessori
GRUPPI = [('Per tutti i rimorchi', [45], ''), ('Carrelloni e portacingolati', [46, 58], ''), ('Motrici e tandem', [47, 51], ''), ('Portabins e botti', [48, 49], ''), ('Serie uva', [67, 53], ''), ('Muletti', [52], ''), ('Rimorchietti e spandiletame', [50, 55], ''), ('Gruppi irroranti', [54, 57], '')]
PER = {48: 'per portabins', 49: 'per carri botte', 67: 'per cassoni inox', 53: 'per cassoni con coclea', 47: 'per rimorchi motrici', 51: 'per tandem', 50: 'per rimorchietti', 55: 'per spandiletame'}
def voci(ks):
    o = []
    for k in ks:
        for a, t in ACC[k]:
            if 'prezzo' in t.lower(): continue
            if t.startswith('Apertura sotto-sopra sponde laterali'): t = 'Apertura sotto-sopra delle sponde laterali'
            t = re.sub(r'\s*\((cad|uso interno azienda|solo interno azienda)\)', '', t)
            t = re.sub(r'^per (C 50S|C 70S).*', lambda m: f"Sponde da 50 cm per carrelloni da {m[1][:4]} a {'C 65L' if m[1][2] == '5' else 'C 85L'}", t)
            t = re.sub(r'^sponde sfilabili cm\. (\d+)', r'sponde sfilabili da \1 cm', t, flags=re.I)
            t = re.sub(r'^Barra diserbante mt\. (\d+)', r'Barra diserbante da \1 metri', t)
            t = re.sub(r'^Tubo (\d+) x (\d+) (\d+) bar al mt', r'Tubo \1 × \2 mm, \3 bar, al metro', t)
            for x, y in [('Maggiorazione variazione altezza', 'Altezza diversa dell\''), ('dell\' occhione', 'dell\'occhione'), ('Maggiorazione fuori standard pianale', 'Pianale fuori misura standard'), ('Schiumogeno lt. 5', 'Schiumogeno da 5 litri'), ('Tubo pescaggio 5 mt.', 'Tubo di pescaggio da 5 metri'), ('anzichè', 'anziché'), (' ed innesti', ' e innesti'), ('posteriore rinforzata cm. 40', 'posteriore rinforzata da 40 cm,'), (' a richiesta', '')]: t = t.replace(x, y)
            t = t[0].upper() + t[1:] + (' ' + PER[k] if k in PER else '')
            if t not in o: o.append(t)
    return o
MISURE = list(dict.fromkeys(mis(r[1]) for r in O['44']['rows'] if r[1]))
s.pagina('accessori/', 'Accessori per rimorchi', 'Sponde, rampe, verricelli, supporti per balloni, piedini, barre e lance: gli accessori per i rimorchi Francini.', lambda: f'''{titolo('Il rimorchio si finisce qui', "Sponde, rampe, supporti, verricelli. Ogni rimorchio si adatta al tuo lavoro, entro quello che prevede l'omologazione.", [('Accessori', '')])}
<section class="largo acc">{''.join(f'<details name="acc"{" open" if i == 0 else ""}><summary><h2>{t}</h2><span>{len(voci(k))} {"voci" if len(voci(k)) > 1 else "voce"}</span>{ico("giu")}</summary><ul class="spunte due-c">{"".join(f"<li>{v}</li>" for v in voci(k))}</ul></details>' for i, (t, k, _) in enumerate(GRUPPI))}<details name="acc"><summary><h2>Sponde e sovrasponde</h2><span>{len(MISURE)} misure</span>{ico('giu')}</summary><p>Lunghezza, larghezza e altezza in metri. A richiesta sono zincate.</p><ul class="misure">{''.join(f'<li>{d}</li>' for d in MISURE)}</ul></details></section>{fine('Hai già un Francini?', "Mandaci il modello e una foto: ti diciamo che cosa si può aggiungere.", '?m=accessori')}''', briciole=[('Accessori', '')])

# ---------------------------------------------------------------- Azienda
s.pagina('azienda/', "L'azienda", 'Francini costruisce rimorchi agricoli a Barberino Tavarnelle, tra le vigne e gli olivi del Chianti.', lambda: f'''{titolo("Rimorchi fatti dove si usano", "Siamo a Barberino Tavarnelle, tra vigne e olivi. Qui un rimorchio lavora tutto l'anno: uva, olive, legna, cingolati.", [('Azienda', '')])}
<section class="largo">{img('storia', 'Foto d’epoca: molte persone su due carri trainati da un cavallo', '92vw', 'pano')}</section>
<section class="sez"><div class="largo duo"><div class="t"><h2>Attrezzature che resistono</h2><p class="intro">Usiamo sistemi costruttivi provati per decenni e materiali certificati di prima scelta. Ogni pezzo passa un controllo prima di diventare un rimorchio.</p><p>Tutti i rimorchi sono omologati per la circolazione su strada. Gli allestimenti si possono personalizzare, restando dentro l'omologazione.</p></div><div class="vq">{s.video('officina', 'Scintille durante una saldatura in officina')}</div></div></section>
<section class="sez chiara"><div class="largo"><h2 class="sp">Che cosa ti serve sapere</h2><dl class="valori"><div><dt>Una gamma larga</dt><dd>{len(MODELLI)} modelli: dal carrellino per il giardino al tandem da 14 tonnellate.</dd></div><div><dt>Risposte rapide</dt><dd>Chiami e parli con chi i rimorchi li costruisce.</dd></div><div><dt>Prima e dopo</dt><dd>Ti aiutiamo a scegliere, e restiamo raggiungibili quando il rimorchio lavora.</dd></div></dl></div></section>
<section class="sez"><div class="largo duo">{img('paolo', 'Paolo Francini sorride alla guida di un trattore', MEZZA, 'nat')}<div class="t"><h2>Paolo Francini</h2><p class="intro">Dietro il nome sul rimorchio c'è una persona. L'azienda aderisce ad Assomao, l'associazione dei costruttori di macchine per l'agricoltura che fa parte di FederUnacoma.</p><p>{va('contatti/', 'Contatti e indicazioni')}</p></div></div></section>''', briciole=[('Azienda', '')])

# ---------------------------------------------------------------- Contatti e privacy
NOMI = dict({f'{f[0]}/{f[1]}': f[2] for f in F}, accessori='Accessori')
s.pagina('contatti/', 'Contatti', 'Telefono, email e indirizzo di Francini Macchine Agricole a Barberino Tavarnelle.', lambda: f'''{titolo('Dicci che cosa trasporti', "Il carico, il trattore, le strade che fai. Con queste tre cose ti proponiamo il rimorchio giusto.", [('Contatti', '')])}
<section class="largo scrivi" style="padding-bottom:clamp(68px,8vw,130px)" data-nomi="{h(json.dumps(NOMI, ensure_ascii=False))}"><div>{b.dati([('Telefono', f'<a href="tel:{TEL}">055 8077551</a>'), ('Email', f'<a href="mailto:{MAIL}">{MAIL}</a>'), ('Fax', '055 8077086'), ('Dove', f'<a href="{MAPPA}" target="_blank" rel="noopener">Via dell&#39;Artigianato 50, 50028 Barberino Tavarnelle (Firenze)</a>')])}</div>
{b.modulo(MAIL, 'Richiesta dal sito', scelte('Richiesta', 'Di che cosa hai bisogno?', ['Preventivo', 'Un consiglio', 'Accessori', 'Assistenza']) + campo('modello', 'Rimorchio o accessorio') + '<div class="coppia">' + campo('trattore', 'Il tuo trattore') + campo('freno', 'Freno del trattore', aiuto='Meccanico, idraulico o pneumatico') + '</div>' + campo('note', 'Che cosa devi trasportare?', 'area', True) + persona())}</section>''', briciole=[('Contatti', '')])
s.pagina('privacy/', 'Privacy e cookie', 'Come Francini Macchine Agricole tratta i dati e quali cookie usa il sito.', lambda: f'''{titolo('Privacy e cookie', 'In breve: il sito non raccoglie i tuoi dati.', [('Privacy e cookie', '')])}<section class="largo" style="padding-bottom:110px"><div class="testo">{privacy('Francini Macchine Agricole S.r.l.', "Via dell'Artigianato 50, 50028 Barberino Tavarnelle (Firenze)", MAIL)}</div></section>''', briciole=[('Privacy e cookie', '')])
print(len(s.pagine), 'pagine')
