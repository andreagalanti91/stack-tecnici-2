"""Pezzi comuni ai siti di F.P.V., Punto Mare e Oleificio Fusi, sopra telaio.py."""
import os
from telaio import Sito, QUI, ico, campo, h

def leggi(f): return open(os.path.join(QUI, f), encoding='utf-8').read()
CSS, JS = leggi('tre.css'), leggi('tre.js')

class Pezzi:
    def __init__(p, s): p.s = s
    def u(p, x=''): return p.s.u(x)
    def img(p, n, alt='', sizes='100vw', c='', **k): return p.s.img(n, alt, sizes, c, **k)
    def video(p, n, d, c=''):
        v = p.s.video(n, d)
        return v.replace('class="vid"', f'class="vid {c}"', 1) if c else v
    def btn(p, x, t, c=''): return f'<a class="btn{" " + c if c else ""}" href="{p.u(x)}">{t}</a>'
    def va(p, x, t): return f'<a class="va" href="{p.u(x)}">{t}{ico("freccia")}</a>'
    def titolo(p, t, x, voci, extra=''): return f'<section class="largo titolo">{p.s.briciole(voci)}<h1>{t}</h1><p class="intro">{x}</p>{extra}</section>'
    def capo(p, t, x='', extra=''): return f'<div class="capo"><h2>{t}</h2>' + (f'<div><p class="intro">{x}</p>{extra}</div>' if x or extra else '') + '</div>'
    def elenco(p, v): return '<ul class="elenco">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
    def dl(p, v, c=''): return f'<dl class="dati {c}">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in v) + '</dl>'
    def nm(p): return f'<p class="nota">Si apre il tuo programma di posta con il messaggio pronto: lo rileggi e lo invii tu. <a href="{p.u("privacy/")}">Privacy e cookie</a></p>'
    def lista(p, mail, oggetto, titolo, intro, vuota, voci, campi, extra=''):
        """Pagina con la lista della richiesta e il modulo che la spedisce."""
        return f"""{p.titolo(titolo, intro, voci)}
<section class="largo scrivi" style="padding-bottom:clamp(72px,8vw,136px)"><div><h2 class="sr">La tua lista</h2>
<div class="vuota t" id="lista-vuota" tabindex="-1">{vuota}</div>
<div id="lista-piena" hidden><ul class="lista-r" id="lista-righe"></ul><div class="fila" style="margin-top:20px"><button type="button" class="btn b" id="copia">Copia il testo</button><button type="button" class="btn b" id="svuota">Svuota</button></div></div>{extra}</div>
<form data-mail="{mail}" data-oggetto="{oggetto}"><h2>Invia la richiesta</h2><div class="campo" hidden><label for="righe">Lista</label><textarea id="righe" name="righe" data-nome="Lista"></textarea></div>{campi}<button class="btn" style="justify-self:start">Prepara l'email</button><p class="esito" role="status"></p>{p.nm()}</form></section>"""
    def privacy(p, ragione, sede, mail, extra=''):
        return f"""{p.titolo('Privacy e cookie', 'Che cosa succede ai tuoi dati quando usi questo sito.', [('Privacy e cookie', '')])}
<section class="largo testo" style="padding-bottom:clamp(72px,8vw,136px);margin-inline:auto"><h2>Chi tratta i dati</h2><p>{ragione}, {sede}. Per qualsiasi richiesta: <a href="mailto:{mail}">{mail}</a>.</p>
<h2>Moduli</h2><p>I moduli non inviano dati a questo sito: preparano un'email nel tuo programma di posta. I dati ci arrivano solo se la invii, e li usiamo per risponderti.</p>
<h2>Lista della richiesta</h2><p>I prodotti che aggiungi alla lista restano nella memoria del tuo browser, sul tuo dispositivo. Si cancellano quando svuoti la lista o i dati di navigazione.</p>
<h2>Cookie</h2><p>Questo sito non usa cookie di profilazione e non carica strumenti di statistica. Le mappe si aprono sul sito di Google solo se tocchi il collegamento.</p>
<h2>I tuoi diritti</h2><p>Puoi chiedere di vedere, correggere o cancellare i tuoi dati scrivendo all'indirizzo qui sopra. Puoi anche rivolgerti al Garante per la protezione dei dati personali.</p>{extra}</section>"""
