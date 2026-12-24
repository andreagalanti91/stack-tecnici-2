"""Ossatura dei siti completi (piu pagine): testata, piede, immagini, video, moduli.
Ogni sito porta il proprio CSS, le proprie voci di menu e i propri testi."""
import json, os, re
from html import escape as h
from urllib.parse import quote
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(QUI, '..', '..'))

_I = {
 'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
 'chiudi': '<path d="M5 5l14 14M19 5L5 19"/>',
 'giu': '<path d="M6 9l6 6 6-6"/>',
 'freccia': '<path d="M4 12h16M13 5l7 7-7 7"/>',
 'pausa': '<path d="M8 5v14M16 5v14" stroke-width="2.6"/>',
 'play': '<path d="M7 4.5v15l12-7.5z"/>',
 'cerca': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'doc': '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6"/>',
}
def ico(n):
    return f'<svg class="i i-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_I[n]}</svg>'

BASE = open(os.path.join(QUI, 'base.css'), encoding='utf-8').read()
BASEJS = open(os.path.join(QUI, 'base.js'), encoding='utf-8').read()

class Sito:
    def __init__(s, slug, nome, colore, lettera, css, js, menu, piede, logo, azione, font, ld):
        s.slug, s.nome, s.colore, s.lettera = slug, nome, colore, lettera
        s.menu, s.piede, s.logo, s.azione, s.font, s.ld = menu, piede, logo, azione, font, ld
        s.dir = os.path.join(ROOT, slug); s.up = ''; s.pagine = []
        s._scrivi('stile.css', BASE + css); s._scrivi('sito.js', BASEJS + js)

    def _scrivi(s, p, t):
        p = os.path.join(s.dir, p); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(t)

    def u(s, p=''):
        """Indirizzo interno, relativo alla pagina che si sta scrivendo."""
        return (s.up + p) or './'

    def img(s, n, alt='', sizes='100vw', c='', subito=False, est='webp'):
        w, hh = Image.open(os.path.join(s.dir, 'img', n + '.' + est)).size
        try: wm = Image.open(os.path.join(s.dir, 'img', n + '-m.webp')).size[0]
        except FileNotFoundError: wm = 0
        ss = f' srcset="{s.u()}img/{n}-m.webp {wm}w, {s.u()}img/{n}.webp {w}w" sizes="{sizes}"' if wm and wm < w else ''
        ss = ss.replace('./img', 'img') if not s.up else ss
        src = f'{s.up}img/{n}.{est}'
        return f'<img src="{src}"{ss} width="{w}" height="{hh}" alt="{h(alt)}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{" fetchpriority=high" if subito else " loading=lazy decoding=async"}>'

    def video(s, n, descr, subito=False):
        """Filmato muto in ciclo, con pulsante per fermarlo."""
        v = f'{s.up}video/{n}'
        return (f'<div class="vid" data-video="{v}"><video muted loop playsinline preload="none" poster="{v}.webp" width="1920" height="1080" aria-label="{h(descr)}"></video>'
                f'<button type="button" aria-label="Ferma il filmato" hidden>{ico("pausa")}{ico("play")}</button></div>')

    def _voci(s, attiva, menu=None):
        o = ''
        for v in menu or s.menu:
            if len(v) == 2:
                o += f'<li><a href="{s.u(v[1])}"{" aria-current=page" if v[1] == attiva else ""}>{v[0]}</a></li>'
            else:
                sotto = ''.join(f'<li><a href="{s.u(p)}"{" aria-current=page" if p == attiva else ""}>{t}{f"<small>{d}</small>" if d else ""}</a></li>' for t, p, d in v[2])
                dentro = any(p == attiva for _, p, _ in v[2])
                o += f'<li class="tendina"><button type="button" aria-expanded="false"{" class=attiva" if dentro else ""}>{v[0]}{ico("giu")}</button><ul class="sotto">{sotto}</ul></li>'
        return o

    def pagina(s, path, titolo, descr, corpo, lang='it', c='', altra='', briciole=None, menu=None):
        s.up = '../' * path.count('/'); s.lang = lang
        s.pagine.append(path)
        corpo = corpo() if callable(corpo) else corpo
        salta = {'en': 'Skip to content', 'de': 'Zum Inhalt'}.get(lang, 'Vai al contenuto')
        icona = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='6' fill='{s.colore}'/><text x='32' y='46' font-family='Arial,sans-serif' font-size='40' font-weight='700' fill='#fff' text-anchor='middle'>{s.lettera}</text></svg>"
        ld = [dict({'@context': 'https://schema.org'}, **s.ld)] if path in ('', 'contatti/', 'en/', 'de/') else []
        if briciole:
            ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t} for i, (t, _) in enumerate([('Home', '')] + briciole)]})
        lds = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>\n' for x in ld)
        t = f'{titolo} | {s.nome}' if path else titolo
        html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{h(t)}</title>
<meta name="description" content="{h(descr)}">
<meta property="og:title" content="{h(t)}">
<meta property="og:description" content="{h(descr)}">
<meta property="og:type" content="website">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#ffffff">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="data:image/svg+xml,{quote(icona)}">
<link rel="preload" href="{s.up}font/{s.font}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{s.up}stile.css">
{lds}<script src="{s.up}../shared/js/moto.js"></script>
<script src="{s.up}sito.js" defer></script>
</head>
<body class="{c}" data-radice="{s.up or './'}" data-sito="{s.slug}">
<a class="salta" href="#main">{salta}</a>
<header class="testa"><div class="largo">
<a class="logo" href="{s.u()}">{s.logo(s)}</a>
<nav id="menu" aria-label="Principale"><ul>{s._voci(path, menu)}</ul><div class="azioni">{altra}{s.azione(s)}</div></nav>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menu">{ico("menu")}{ico("chiudi")}</button>
</div></header>
<main id="main" tabindex="-1">
{corpo}
</main>
{s.piede(s)}
</body>
</html>
"""
        # apostrofi tipografici, solo nel testo visibile
        testa, coda = html.split('</head>', 1)
        coda = re.sub(r'>[^<]+<', lambda m: re.sub(r"(?<=\w)'(?=\w)", '’', m[0]), coda)
        s._scrivi(path + 'index.html', testa + '</head>' + coda)

    def briciole(s, voci):
        """Percorso della pagina: [(testo, indirizzo)], l'ultima voce e la pagina stessa."""
        o = f'<li><a href="{s.u()}">Home</a></li>' + ''.join(f'<li><a href="{s.u(p)}">{t}</a></li>' if p else f'<li aria-current="page">{t}</li>' for t, p in voci)
        return f'<nav class="briciole" aria-label="Percorso"><ol>{o}</ol></nav>'

def campo(id, label, tipo='text', req=False, extra='', aiuto=''):
    r = ' required' if req else ''; st = '' if req else ' <small>(facoltativo)</small>'
    a = f'<small id="{id}-a">{aiuto}</small>' if aiuto else ''
    d = f'aria-describedby="{id}-e{f" {id}-a" if aiuto else ""}"'
    c = f'<textarea id="{id}" name="{id}" rows="6"{r} {d} {extra}></textarea>' if tipo == 'area' else f'<input id="{id}" name="{id}" type="{tipo}"{r} {d} {extra}>'
    return f'<div class="campo"><label for="{id}">{label}{st}</label>{a}{c}<span class="err" id="{id}-e"></span></div>'
