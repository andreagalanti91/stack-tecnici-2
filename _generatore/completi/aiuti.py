"""Pezzi di pagina comuni a Gelli Plast, Telegroup e Officine di Castelfiorentino."""
import os
from telaio import QUI, ico
leggi = lambda f: open(os.path.join(QUI, f), encoding='utf-8').read()
CSS = leggi('comune.css')

class Aiuti:
    def __init__(a, s): a.s = s
    def img(a, n, alt='', sizes='100vw', c='', **k): return a.s.img(n, alt, sizes, c, **k)
    def meta(a, n, alt='', c='fg'): return a.img(n, alt, '(max-width:900px) 92vw, 46vw', c)
    def video(a, n, d, c=''): return a.s.video(n, d).replace('class="vid"', f'class="vid {c}"', 1) if c else a.s.video(n, d)
    def btn(a, p, t, c=''): return f'<a class="btn{" " + c if c else ""}" href="{a.s.u(p)}">{t}</a>'
    def va(a, p, t): return f'<a class="va" href="{a.s.u(p)}">{t}{ico("freccia")}</a>'
    def est(a, url, t, i='doc'): return f'<a class="va" href="{url}" target="_blank" rel="noopener">{t}{ico(i)}</a>'
    def titolo(a, t, x, voci, extra=''): return f'<section class="largo titolo">{a.s.briciole(voci)}<h1>{t}</h1><p class="intro">{x}</p>{extra}</section>'
    def capo(a, t, x='', extra=''): return f'<div class="capo"><h2>{t}</h2>{f"<div><p class={chr(34)}intro{chr(34)}>{x}</p>{extra}</div>" if x or extra else ""}</div>'
    def lista(a, v): return '<ul class="elenco">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
    def fasi(a, v): return '<ol class="fasi">' + ''.join(f'<li><h3>{t}</h3><p>{x}</p></li>' for t, x in v) + '</ol>'
    def storia(a, v, c='storia'): return f'<ol class="{c}">' + ''.join(f'<li><b>{t}</b><div><p>{x}</p></div></li>' for t, x in v) + '</ol>'
    def dl(a, v, c=''): return f'<dl class="dati {c}">' + ''.join(f'<div><dt>{t}</dt><dd>{x}</dd></div>' for t, x in v) + '</dl>'
    def gal(a, ff, c=''): return f'<div class="gal {c}">' + ''.join(f'<button type="button" class="foto">{a.img(n, t, "(max-width:820px) 46vw, 31vw")}</button>' for n, t in ff) + '</div>'
    def voci(a, v): return ''.join(f'<li><a href="{a.s.u(p)}">{t}</a></li>' for t, p in v)
    def nota_modulo(a): return f'<p class="nota">Il modulo prepara un messaggio nel tuo programma di posta: lo rileggi e lo invii tu. Dettagli nella pagina <a href="{a.s.u("privacy/")}">Privacy e cookie</a>.</p>'
    def cursore(a, id, t, mn, mx, v, passo=1, u=''): return f'<div class="curs"><label for="{id}"><span>{t}</span><output for="{id}" id="{id}-o">{v} {u}</output></label><input type="range" id="{id}" min="{mn}" max="{mx}" step="{passo}" value="{v}"></div>'
    def seg(a, nome, legenda, v, sel=0): return f'<fieldset><legend>{legenda}</legend><div class="seg">' + ''.join(f'<label><input type="radio" name="{nome}" value="{k}"{" checked" if i == sel else ""}>{t}{f"<small>{d}</small>" if d else ""}</label>' for i, (k, t, d) in enumerate(v)) + '</div></fieldset>'

def privacy(titolare, contatto):
    """Testo di base della pagina privacy: da far verificare al titolare prima di andare online."""
    return f"""<section class="largo testo" style="padding-bottom:var(--aria)"><h2>Titolare</h2><p>{titolare}</p><h2>Che cosa succede quando compili un modulo</h2><p>Il sito non registra e non spedisce i dati. Il modulo prepara un messaggio nel tuo programma di posta: lo leggi, lo completi e decidi tu se inviarlo. Se lo invii, usiamo i dati solo per risponderti e per gestire la richiesta.</p><h2>Cookie</h2><p>Questo sito non usa cookie di profilazione né strumenti di statistica. I collegamenti a siti esterni, per esempio le mappe, seguono le regole di quei siti.</p><h2>I tuoi diritti</h2><p>Puoi chiedere accesso, correzione o cancellazione dei tuoi dati, limitarne l'uso o opporti, come previsto dal Regolamento UE 2016/679, scrivendo a {contatto}. Puoi anche rivolgerti al Garante per la protezione dei dati personali.</p></section>"""
