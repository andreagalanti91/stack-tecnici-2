"""Pezzi comuni ad Autoetruria, Sapi Impianti e Francini: pulsanti, titoli, moduli, privacy e misure di base.
L'aspetto (colori, carattere, forme) resta nel CSS di ogni sito."""
import os
from telaio import QUI, ico, campo, h

leggi = lambda f: open(os.path.join(QUI, f), encoding='utf-8').read()

CSS = """
.fila{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.sez{padding-block:clamp(68px,8vw,136px)}.sez.su{padding-top:0}
.intro{font-size:clamp(18px,1.35vw,22px);line-height:1.5;max-width:40em}
.nota{font-size:15px;color:var(--tenue);max-width:52em}
.titolo{padding-block:clamp(20px,2vw,34px) clamp(36px,4vw,64px)}.titolo h1{margin-top:clamp(24px,3vw,48px);max-width:15em}.titolo .intro{margin-top:20px}.titolo .fila{margin-top:26px}
.capo{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:16px clamp(28px,6vw,96px);align-items:end;margin-bottom:clamp(30px,3.6vw,56px)}.capo>:only-child{grid-column:1/-1}
.duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,5.6vw,96px);align-items:center}.duo.alto{align-items:start}
.duo .t>*+*{margin-top:18px}.duo .t>.fila{margin-top:28px}.duo>img,.duo .vid{width:100%}.duo .vid{aspect-ratio:4/3}
.scrivi{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(36px,6vw,100px);align-items:start}
.rec dt{color:var(--tenue);font-size:15px;margin-top:18px}.rec dt:first-child{margin-top:0}.rec dd{margin:2px 0 0;font-size:19px;font-weight:600;line-height:1.4;overflow-wrap:anywhere}.rec a{text-underline-offset:5px;text-decoration-thickness:1px}
.testo{max-width:44em}.testo>*+*{margin-top:16px}.testo h2{font-size:clamp(22px,1.8vw,30px);margin-top:38px}.testo a{text-underline-offset:4px}
.tab th,.tab td{text-align:left;padding:13px 18px 13px 0;border-bottom:1px solid var(--filo);vertical-align:top;font-variant-numeric:tabular-nums}.tab thead th{border-bottom:2px solid var(--ink);font-weight:650;white-space:nowrap}.tab tbody th{font-weight:650;white-space:nowrap}
input[type=range]{width:100%;height:44px;accent-color:var(--acc);margin:0}
.curs label{display:flex;justify-content:space-between;gap:16px;font-weight:600}.curs output{font-variant-numeric:tabular-nums}
.gal{columns:3;column-gap:14px}.gal .foto{break-inside:avoid;margin-bottom:14px}.gal .foto img{height:auto}
footer{padding-block:clamp(50px,6vw,88px) 30px;font-size:16px}
footer .griglia{display:grid;grid-template-columns:1.5fr 1fr 1fr 1.2fr;gap:40px clamp(24px,4vw,64px)}footer address{margin-top:20px}footer h2{font-size:17px;letter-spacing:0;margin-bottom:8px}
footer li a{display:inline-flex;min-height:36px;align-items:center;text-decoration:none;overflow-wrap:anywhere}footer a:hover{text-decoration:underline}
footer .fine{border-top:1px solid rgba(255,255,255,.2);margin-top:44px;padding-top:20px;display:flex;flex-wrap:wrap;gap:8px 28px;font-size:15px}
@media (max-width:900px){.capo,.duo,.scrivi{grid-template-columns:1fr}.capo{align-items:start}footer .griglia{grid-template-columns:1fr 1fr}.gal{columns:2}}
@media (max-width:520px){footer .griglia{grid-template-columns:1fr}footer li a{min-height:44px}}
"""

class Blocchi:
    """Scorciatoie legate a un sito."""
    def __init__(b, s): b.s = s
    def btn(b, p, t, c=''): return f'<a class="btn{" " + c if c else ""}" href="{b.s.u(p)}">{t}</a>'
    def va(b, p, t): return f'<a class="va" href="{b.s.u(p)}">{t}{ico("freccia")}</a>'
    def titolo(b, t, x, voci, extra=''): return f'<section class="largo titolo">{b.s.briciole(voci)}<h1>{t}</h1><p class="intro">{x}</p>{extra}</section>'
    def capo(b, t, x='', extra=''): return f'<div class="capo"><h2>{t}</h2>{f"<div><p class=intro>{x}</p>{extra}</div>" if x or extra else ""}</div>'
    def nota_modulo(b, en=False):
        if en: return f'<p class="nota">This form prepares a message in your own email program: you read it again and send it yourself. Details in <a href="{b.s.u("en/privacy/")}">Privacy and cookies</a>.</p>'
        return f'<p class="nota">Il modulo prepara un messaggio nel tuo programma di posta: lo rileggi e lo invii tu. Dettagli in <a href="{b.s.u("privacy/")}">Privacy e cookie</a>.</p>'
    def modulo(b, mail, oggetto, campi, invia='Prepara il messaggio', en=False, id=''):
        return f'<form data-mail="{mail}" data-oggetto="{h(oggetto)}"{f" id={id}" if id else ""}>{campi}<div class="fila"><button class="btn" type="submit">{invia}</button></div><p class="esito" role="status"></p>{b.nota_modulo(en)}</form>'
    def dati(b, v): return '<dl class="rec">' + ''.join(f'<dt>{a}</dt><dd>{c}</dd>' for a, c in v) + '</dl>'
    def tabella(b, testa, righe, c='', didascalia=''):
        return f'<div class="scorri" tabindex="0" role="region" aria-label="{h(didascalia or "Tabella")}"><table class="tab {c}"><thead><tr>{"".join(f"<th scope=col>{x}</th>" for x in testa)}</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<th scope="row">{x}</th>' if i == 0 else f'<td>{x}</td>' for i, x in enumerate(r)) + '</tr>' for r in righe) + '</tbody></table></div>'

def persona(en=False, tel=True):
    if en: return '<div class="coppia">' + campo('nome', 'Name and company', req=True, extra='autocomplete="organization"') + campo('email', 'Email', 'email', True, 'autocomplete="email"') + '</div>'
    return '<div class="coppia">' + campo('nome', 'Nome e cognome', req=True, extra='autocomplete="name"') + campo('telefono', 'Telefono', 'tel', tel, 'autocomplete="tel"') + '</div>' + campo('email', 'Email', 'email', not tel, 'autocomplete="email"')

def scelte(nome, legenda, voci, tipo='radio', prima=True, valori=None):
    """Gruppo di scelte che finisce nel messaggio con il nome indicato."""
    return f'<fieldset data-nome="{h(nome)}"><legend>{legenda}</legend><div class="scelte">' + ''.join(f'<label><input type="{tipo}" name="{h(nome)}" value="{h(v)}"{" checked" if prima and i == 0 and tipo == "radio" else ""}{(" " + valori[i]) if valori else ""}>{v}</label>' for i, v in enumerate(voci)) + '</div></fieldset>'

def privacy(titolare, indirizzo, mail, en=False, extra=''):
    if en: return f"""<h2>Who handles the data</h2><p>{titolare}, {indirizzo}. For any request write to <a href="mailto:{mail}">{mail}</a>.</p><h2>Forms</h2><p>The forms on this site do not send or store anything: they open your email program with a message already written. We receive your data only if you send that message, and we use it to reply to you.</p><h2>Cookies</h2><p>This site uses no profiling or statistics cookies. {extra}</p><h2>Links to other sites</h2><p>Maps open on Google Maps, in a new tab, only when you click.</p><h2>Your rights</h2><p>You can ask to see, correct or delete your data, or object to its use, by writing to the address above. You can also lodge a complaint with the Italian data protection authority (garanteprivacy.it).</p>"""
    return f"""<h2>Chi tratta i dati</h2><p>{titolare}, {indirizzo}. Per ogni richiesta scrivi a <a href="mailto:{mail}">{mail}</a>.</p><h2>I moduli</h2><p>I moduli di questo sito non inviano e non salvano niente: aprono il tuo programma di posta con un messaggio già scritto. Riceviamo i tuoi dati solo se decidi di spedirlo, e li usiamo per risponderti.</p><h2>I cookie</h2><p>Il sito non usa cookie di profilazione né statistiche. {extra}</p><h2>Collegamenti ad altri siti</h2><p>Le mappe si aprono su Google Maps, in una nuova scheda, solo se fai clic.</p><h2>I tuoi diritti</h2><p>Puoi chiedere di vedere, correggere o cancellare i tuoi dati, oppure opporti al loro uso, scrivendo all'indirizzo qui sopra. Puoi anche presentare reclamo al Garante per la protezione dei dati personali (garanteprivacy.it).</p>"""
