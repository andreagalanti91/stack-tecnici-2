"""Sito di Fantacci Industrie. Uso: python3 _generatore/completi/fantacci.py (dalla radice del repository).
Nessuna animazione: solo foto e filmati. Fonti e dati da confermare: fantacci.md."""
import html, os, shutil

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'fantacci')
SITO = 'https://www.fantacci.it/'
UP = SITO + 'wp-content/uploads/'
e = html.escape

MENU = [
    ('Azienda', [('azienda.html', 'Chi siamo'), ('azienda.html#storia', 'La storia dal 1966'), ('news.html', 'Notizie e fiere'), ('contatti.html#visita', 'Vieni a trovarci'), ('finanziamenti.html', 'Progetti finanziati')]),
    ('Utensili', [('utensili.html', 'Tutti gli utensili'), ('turbolock.html', 'Turbolock'), ('fantalock.html', 'Fantalock'), ('servizi.html', 'Progetto e installazione'), ('servizi.html#ricambi', 'Inserti di ricambio')]),
    ('Finestre', [('sistemi.html', 'Sistemi Neodesign'), ('legno-alluminio.html', 'Legno e alluminio'), ('legno-alluminio.html#luminus', 'Luminus'), ('sistemi-legno.html', 'Sirio e Wood Mask')]),
    ('Sostenibilità', [('sostenibilita.html', 'Finestra+'), ('sostenibilita.html#energia', 'Il consumo di un utensile'), ('sostenibilita.html#legno', 'Meno legno per finestra')]),
    ('Risorse', [('video.html', 'Filmati'), ('documenti.html', 'Schede e cataloghi'), ('contatti.html', 'Contatti')]),
]
DIRETTI = [('azienda.html', 'Azienda'), ('utensili.html', 'Utensili'), ('sistemi.html', 'Finestre'), ('servizi.html', 'Servizi'), ('sostenibilita.html', 'Sostenibilità'), ('contatti.html', 'Contatti')]


def testata(r, qui):
    link = ''.join(f'<a href="{r}{u}"{" aria-current=page" if u == qui else ""}>{t}</a>' for u, t in DIRETTI)
    tutto = ''.join(f'<div><h2>{t}</h2>' + ''.join(f'<a href="{r}{u}">{n}</a>' for u, n in v) + '</div>' for t, v in MENU)
    logo = ''.join(f'<img class="{c}" src="{r}foto/{n}.webp" width="603" height="180" alt="Fantacci, pagina iniziale">' for c, n in (('b', 'logo-bianco'), ('c', 'logo')))
    return (f'<div class="testa"><a class="logo" href="{r}index.html">{logo}</a><nav aria-label="Principale">{link}</nav><button class="apri" aria-expanded="false" aria-controls="tutto">Menu</button></div>',
            f'<nav class="tutto" id="tutto" aria-label="Tutte le pagine" hidden><div class="g">{tutto}</div><div class="lingue"><span>Italiano</span><a href="{SITO}language/en/home-english/">English</a><a href="https://fantacci.fr/">Français</a><a href="{SITO}language/nb/home-norsk-bokmal/">Norsk</a></div></nav>')


def piede(r):
    return f'''<footer class="piede"><p class="grande">Hai una finestra in mente? Parliamone.</p><a class="gigante" href="tel:+390577937238">0577 937238</a>
<div class="g"><div><img src="{r}foto/logo-bianco.webp" width="613" height="190" loading="lazy" alt="Fantacci">Fantacci Industrie S.r.l.<br>Via Raffaello 4/8<br>53036 Poggibonsi (Siena)</div>
<div><a href="mailto:fantacci@fantacci.it">fantacci@fantacci.it</a><span>Lunedì-venerdì, 8:30-17:00</span><a href="https://www.facebook.com/Fantacci">Facebook</a><a href="https://www.youtube.com/@fantacciindustrie">YouTube</a></div>
<div><a href="{r}turbolock.html">Turbolock</a><a href="{r}fantalock.html">Fantalock</a><a href="{r}sistemi.html">Sistemi Neodesign</a><a href="{r}servizi.html">Servizi</a></div>
<div><a href="{r}documenti.html">Schede e cataloghi</a><a href="{r}finanziamenti.html">Progetti finanziati</a><a href="{SITO}privacy-policy/">Privacy e cookie</a></div></div>
<small>Fantacci Industrie S.r.l., partita IVA IT 00289800526</small></footer>'''


def video(r, nome, etichetta, classe='', cartella='video', subito=False):
    return f'<video{f" class={classe}" if classe else ""} src="{r}{cartella}/{nome}.mp4" poster="{r}{cartella}/{nome}.webp" muted loop playsinline preload="{"auto" if subito else "none"}" data-auto aria-label="{etichetta}"></video>'


def img(r, nome, alt, pigra=True, classe=''):
    from PIL import Image
    w, h = Image.open(os.path.join(OUT, 'foto', nome + '.webp')).size
    return f'<img src="{r}foto/{nome}.webp" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if pigra else ""}{f" class={classe}" if classe else ""}>'


def apertura(r, qui, sfondo, h1, testo, classe='', extra=''):
    t, m = testata(r, qui)
    return f'<header class="foto {classe}">{sfondo}{t}<div class="sopra"><h1>{h1}</h1><p>{testo}</p>{extra}</div></header>{m}'


def chiara(r, qui):
    t, m = testata(r, qui)
    return f'<header>{t}</header>{m}'


def azioni(*v):
    return '<div class="azioni">' + ''.join(f'<a class="bt{" v" if i else ""}" href="{u}">{t}</a>' for i, (u, t) in enumerate(v)) + '</div>'


def pagina(nome, titolo, descr, corpo):
    r = '../' * nome.count('/')
    doc = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descr)}">
<link rel="icon" href="{r}media/icona.png">
<link rel="preload" href="{r}font/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}stile.css">
<script src="{r}../shared/js/moto.js"></script>
</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
{corpo(r).replace('<main', '<main id="contenuto"', 1)}
{piede(r)}
<script src="{r}sito.js"></script>
</body>
</html>
'''
    p = os.path.join(OUT, nome)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(doc)


# ---------------------------------------------------------------- notizie
NEWS = [
    ('tuscany-tech-2026', '16-30 aprile 2026', 'Tuscany Tech: due settimane di porte aperte', 'stand-utensile', 'Utensile Fantacci esposto su una base bianca',
     ['Dal 16 al 30 aprile 2026, nei giorni del Salone del Mobile di Milano, abbiamo aperto la sede di Poggibonsi insieme ad altre otto aziende toscane della lavorazione del legno: Omec, Cuspis, G3, Maggi, Makor, Putsch Meniconi, Vitap e Paolino Bacci.',
      'Chi è venuto da noi ha visitato la produzione, ha visto le prove di Turbolock su un centro di lavoro CNC e ha toccato con mano Luminus, il nostro sistema minimale in legno e in legno e alluminio.',
      'Per gli ospiti c’era anche una degustazione alla Tenuta Guardastelle.']),
    ('holz-handwerk-2026', '24-27 marzo 2026', 'Holz-Handwerk 2026, padiglione 9.0', 'fiera-turbo', 'Lo stand Fantacci con gli utensili Turbolock',
     ['Dal 24 al 27 marzo 2026 abbiamo partecipato a Holz-Handwerk, nel padiglione 9.0, stand 214.', 'La fiera riunisce chi costruisce macchine, utensili e impianti per la lavorazione del legno.']),
    ('eurobois-2026', '3-6 febbraio 2026', 'A Lione per Eurobois 2026', 'fiera-luminus', 'I campioni di finestra Luminus in fiera',
     ['Dal 3 al 6 febbraio 2026 ci siamo ritrovati a Lione, a Eurobois, stand 6B86.', 'In Francia lavoriamo dal 2011, con agenti e tecnici che seguono i serramentisti sul posto.']),
    ('epd-guardastelle', '14 novembre 2025', 'Il futuro della finestra in legno, discusso davanti a San Gimignano', 'convegno', 'Il pubblico dell’incontro alla Tenuta Guardastelle',
     ['Il 14 novembre 2025, alla Tenuta Guardastelle di San Gimignano, abbiamo riunito aziende, professionisti e partner insieme al Consorzio LegnoLegno.',
      'Al centro c’era la certificazione EPD, la dichiarazione che misura l’impatto ambientale di un serramento lungo tutta la sua vita. Le prime aziende che l’hanno ottenuta hanno raccontato come ci sono arrivate. L’EPD apre la strada alla pubblica amministrazione, alla progettazione evoluta e all’edilizia certificata.',
      '«Crediamo che la sostenibilità sia un’opportunità reale per il nostro settore, e oggi abbiamo voluto dimostrarlo con esempi concreti e con la forza della collaborazione», ha detto Simone Fantacci. «È il momento di costruire, insieme, un nuovo valore per il serramento in legno.»']),
    ('xylexpo-2024', '21-24 maggio 2024', 'Fantacci e Neodesign a Xylexpo', 'stand', 'Lo stand Fantacci e Neodesign a Xylexpo 2024',
     ['A Fiera Milano, dal 21 al 24 maggio 2024, abbiamo portato utensili e finestre nello stesso stand: da una parte Fantacci, dall’altra Neodesign.', 'È il modo più semplice per spiegare che cosa facciamo. L’utensile rosso taglia il profilo, e il profilo è lì accanto, già finestra.']),
    ('finestra-piu-2023', '15 giugno 2023', 'Finestra+ si presenta a H-Farm', 'campioni', 'Campioni di finestra allineati su un banco',
     ['Il 15 giugno 2023, nel campus H-Farm di Roncade, in provincia di Treviso, si è parlato di mercato, sostenibilità e direzione del serramento in legno.', 'Eravamo tra i partner dell’incontro, con altre aziende della filiera: legname, vetro, vernici, software e sistemi di posa.']),
]


def scheda_news(r, n):
    return f'<a href="{r}news/{n[0]}.html">{img(r, n[3], n[4])}<small>{n[1]}</small><h3>{n[2]}</h3></a>'


# ---------------------------------------------------------------- sistemi per finestre
S = {  # nome: (posa, testo, immagine 3D, disegno, vetro, Ug, Uf superiore, Uf inferiore, Uw)
    'luminus': ('Luminus', 'Posa nascosta, con effetto solo vetro', 'La più essenziale. Telaio e anta sono complanari, dentro e fuori, e dalla stanza si vede quasi soltanto il paesaggio. Si realizza in legno e alluminio o tutta in legno, per finestre, portefinestre con soglia da 20 mm e alzanti scorrevoli.', 'luminus', 'dis-luminus', '52', '0,60', '1,11', '1,17', '0,80'),
    'galileo': ('Galileo', 'Posa nascosta, a filo mazzetta', 'Il telaio sparisce nel muro e all’esterno resta il vetro. Per chi vuole più luce senza allargare il foro. I valori sono quelli della versione Galileo Gold.', 'galileo', 'dis-galileo', '52', '0,60', '1,18', '1,13', '0,90'),
    'donatello': ('Donatello', 'Posa in battuta', 'Il profilo minimale per la posa più tradizionale. Si monta in fretta, anche dove c’era già una finestra.', 'donatello', 'dis-donatello', '52', '0,60', '1,18', '1,13', '0,90'),
    'raffaello': ('Raffaello', 'Posa in luce', 'La stessa linea sottile di Donatello, pensata per la finestra posata dentro il vano murario.', 'raffaello', 'dis-raffaello', '52', '0,60', '1,18', '1,13', '0,90'),
    'sirio-68': ('Sirio 68', 'Finestra base in legno, 68 mm', 'La finestra in legno di sempre, con canale da 19 mm per la ferramenta e guarnizioni su anta, telaio o entrambi. Il disegno può riprendere le sagome di una finestra storica.', None, 'sirio-68', '28', '1,10', '1,28', '1,29', '1,28'),
    'sirio-92': ('Sirio 92', 'Finestra in legno fino a 92 mm', 'Più spessore e triplo vetro per i climi freddi. Il canale per la ferramenta passa a 25 mm e il traverso inferiore può avere il gocciolatoio in alluminio.', None, 'sirio-92', '52', '0,70', '1,05', '1,13', '0,95'),
    'mask-68': ('Wood Mask 68', 'Cornice esterna in legno, a clip', 'Una maschera in legno si aggancia alla finestra con una clip. Se si rovina, si stacca e si cambia soltanto quella.', None, 'mask-68', '32', '1,10', '1,33', '1,38', '1,29'),
    'mask-92': ('Wood Mask 92', 'Cornice a clip, con triplo vetro', 'La stessa idea su una finestra da 92 mm. Dentro non c’è più il listello fermavetro, e la linea resta pulita.', None, 'mask-92', '52', '0,70', '1,07', '1,12', '0,96'),
}


def sistema(r, k, gira=False):
    n, posa, testo, tre, dis, vetro, ug, us, ui, uw = S[k]
    im = (img(r, tre, f'Sezione tridimensionale di {n}', classe='p') if tre else '') + img(r, dis, f'Disegno tecnico quotato di {n}, nodo superiore e inferiore')
    d = f'<div class="dis">{im}</div>'
    t = f'''<div><h2>{n}</h2><p class="grande"><b>{posa}</b></p><p style="margin-top:14px">{testo}</p>
<div class="valori"><span class="uw">{uw}</span><span>W/m²K<br>trasmittanza della finestra (Uw)</span></div>
<table><tbody><tr><th scope="row">Vetro basso emissivo</th><td>{vetro} mm</td></tr><tr><th scope="row">Vetro (Ug)</th><td>{ug}</td></tr><tr><th scope="row">Nodo superiore (Uf)</th><td>{us}</td></tr><tr><th scope="row">Nodo inferiore (Uf)</th><td>{ui}</td></tr></tbody></table></div>'''
    return f'<section class="sistema" id="{k}">{d + t if gira else t + d}</section>'


FIN = [('luminus', 'Luminus', 'Solo vetro, complanare'), ('galileo', 'Galileo', 'A filo mazzetta'), ('donatello', 'Donatello', 'In battuta'), ('raffaello', 'Raffaello', 'In luce'), ('donatello-flat', 'Donatello Flat', 'Complanare')]


def finestre(r):
    return '<div class="finestre">' + ''.join(f'<a href="{r}legno-alluminio.html#{k}">{img(r, k, "Sezione della finestra " + n)}<div><h3>{n}</h3><p>{p}</p></div></a>' for k, n, p in FIN) + '</div>'


MACCHINE = ['Weinig', 'SCM', 'Biesse', 'Homag', 'Saomad', 'MAS', 'Felder']
def marche(): return '<p class="marche">' + ''.join(f'<span>{m}</span> ' for m in MACCHINE) + '</p>'


def confronto():
    v = [('Presentato', 'nel 2019', 'nel 1998'), ('Velocità di taglio', 'da 100 a 130 m/s', 'fino a 90 m/s'), ('Avanzamento', '15, 20 o 25 m/min', 'da 10 a 15 m/min'), ('Bloccaggio', 'Interferenza meccanica su coltello e tassello', 'Vite passante e spina di riferimento'),
         ('Cambio del coltello', 'Autoposizionante, viti sul retro', 'Autoposizionante, viti sul retro'), ('Ideale per', 'Linee veloci ad alta produttività', 'Ogni tipo di macchina, anche tradizionale')]
    return '<div class="scorri"><table><thead><tr><td></td><th scope="col">Turbolock</th><th scope="col">Fantalock</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in v) + '</tbody></table></div>'


# ---------------------------------------------------------------- pagine
def home(r):
    return apertura(r, 'index.html', video(r, 'hero', 'Un utensile rosso Turbolock gira lentamente in officina', cartella='media', subito=True), 'Una finestra nasce a 130 metri al secondo.',
                    'Dal 1966, a Poggibonsi, costruiamo gli utensili che danno forma alle finestre in legno.', 'piena lato', azioni((f'{r}utensili.html', 'Scopri gli utensili'), (f'{r}azienda.html', 'Conosci Fantacci'))) + f'''
<main>
<section class="foto piena quieta">{video(r, 'tramonto', 'Una donna seduta sul davanzale guarda il tramonto da una finestra in legno')}<div class="sopra"><h2>Poi sta ferma per una vita.</h2><p>Ci si appoggia chi aspetta, ci passa il sole, tiene fuori l’inverno. Se dura e chiude bene, è perché il primo taglio era giusto.</p></div></section>
<section class="sez"><p class="frase">Siamo un’azienda di famiglia. Progettiamo la finestra, costruiamo l’utensile che la taglia e lo montiamo sulla tua macchina.</p>
<dl class="numeri"><div><dt>l’anno in cui abbiamo iniziato</dt><dd>1966</dd></div><div><dt>macchine equipaggiate in Europa</dt><dd>oltre 2.000</dd></div><div><dt>la velocità di taglio di Turbolock</dt><dd>130 m/s</dd></div></dl></section>
<section class="coppia" aria-label="I nostri utensili"><article class="ferro"><h2>Turbolock</h2><p class="grande">Per chi deve produrre di più. Taglia fino a 130 metri al secondo, 468 chilometri all’ora, con la stessa finitura.</p>{azioni((f'{r}turbolock.html', 'Guarda Turbolock'))}{img(r, 'turbolock', 'Utensile Turbolock completo, sei elementi rossi su un albero', classe='tool')}</article>
<article class="blu"><h2>Fantalock</h2><p class="grande">Il nostro bloccaggio, dal 1998. Il coltello si cambia in fretta e torna al suo posto, al centesimo.</p>{azioni((f'{r}fantalock.html', 'Guarda Fantalock'))}<img src="{r}foto/fantalock.webp" width="900" height="1378" loading="lazy" class="tool sotto" alt="Utensile Fantalock visto dall’alto"></article></section>
<section class="nasce" aria-label="Come un utensile dà forma alla finestra"><div class="palco"><div><h2>Da un quadrato a una finestra</h2><ol>
<li class="ora"><b>Arriva un pezzo di legno squadrato.</b> Lo guardiamo di taglio, come se la finestra fosse segata a metà.</li>
<li><b>L’utensile ha il profilo della finestra, al contrario.</b> Dove lui sporge, il legno si incava.</li>
<li><b>Dall’altro lato si apre la sede del vetro.</b> Qui il legno fa posto alle lastre.</li>
<li><b>Anta, telaio e vetro si incastrano.</b> L’aria resta fuori.</li></ol></div>
<svg viewBox="110 20 1000 720" role="img" aria-label="Sezione di una finestra in legno: due utensili tagliano il profilo dell’anta, poi si aggiungono telaio e vetro"></svg></div></section>
<section class="meta blu"><div><h2>Il legno non perdona</h2><p class="grande">Un coltello fuori posto lascia il segno su ogni finestra. Per questo i nostri si posizionano da soli e restano fermi mentre tutto intorno gira.</p></div>{video(r, 'trucioli', 'Trucioli di legno saltano da una macchina in lavorazione')}</section>
<section class="meta">{img(r, 'profili', 'Profili di finestra in legno appena tagliati')}<div><h2>Prima la tua finestra. Poi l’utensile.</h2><p class="grande">Partiamo dal profilo che vuoi produrre, anche con disegni in tre dimensioni.</p><ul class="punti" style="margin-top:28px"><li>Sviluppiamo il progetto dell’infisso con te.</li><li>Costruiamo e installiamo l’utensile sulla macchina.</li><li>Forniamo gli inserti di ricambio, sempre.</li></ul>{azioni((f'{r}servizi.html', 'Come lavoriamo con te'))}</div></section>
<section class="sez"><div class="testata"><h2>Finestre già pensate, pronte da produrre</h2><p class="grande">Con Neodesign progettiamo sistemi in legno e in legno e alluminio e forniamo i componenti. Siamo utensilieri e sistemisti nella stessa azienda.</p></div>{finestre(r)}{azioni((f'{r}sistemi.html', 'Tutti i sistemi'))}</section>
<section class="rosso sez"><div class="testata"><h2>Che macchina hai?</h2><p class="grande">Equipaggiamo i centri di lavoro e le linee dei principali costruttori.</p></div>{marche()}{azioni((f'{r}video.html', 'Guarda gli utensili al lavoro'), (f'{r}contatti.html', 'Chiedi per la tua macchina'))}</section>
<section class="foto quieta">{video(r, 'bosco', 'Il sole filtra tra i rami di un bosco')}<div class="sopra"><h2>43% di legno in meno.</h2><p>È il risparmio del nostro sistema H46 rispetto a una finestra tradizionale in legno e alluminio. Anche la potenza che serve per tagliarlo scende del 65%. <a href="{r}sostenibilita.html">Come ci riusciamo</a></p></div></section>
<section class="meta ferro"><div><h2>Cominciò un ragazzo di 19 anni</h2><p class="grande">Nel 1966 il fondatore lascia un’officina meccanica di Firenze e si mette a costruire utensili per il legno. Oggi alla guida c’è il figlio Simone.</p>{azioni((f'{r}azienda.html#storia', 'Leggi la nostra storia'))}</div>{img(r, 'catena', 'Utensili Fantacci in fila nel magazzino di una macchina')}</section>
<section class="sez"><div class="testata"><h2>Dove ci siamo visti</h2><p><a class="link" href="{r}news.html">Tutte le notizie</a></p></div><div class="notizie">{''.join(scheda_news(r, NEWS[i]) for i in (0, 3, 4))}</div></section>
</main>'''


def azienda(r):
    st = [('1966', 'A 19 anni, dopo l’esperienza in un’officina meccanica di Firenze, il fondatore progetta e costruisce i primi utensili per il legno.'),
          ('1973', 'Nasce il primo utensile elicoidale saldobrasato con rompitruciolo. Serve a lavorare il sughero e il legno degli zoccoli.'),
          ('1977', 'Arriva la testa per piallare elicoidale a più coltelli. Per la prima volta il taglio è completamente frazionato.'),
          ('1995', 'Il figlio Simone prende la guida e l’azienda si dedica agli utensili per finestre e porte in legno.'),
          ('1998', 'Presentiamo Fantalock, il bloccaggio autoposizionante con fissaggio posteriore. Nello stesso anno iniziamo a produrre frese in diamante per parquet, multistrato, truciolare e MDF.'),
          ('2011', 'Apriamo il lavoro in Francia, con agenti e tecnici sul posto.'),
          ('2015', 'Nasce Neodesign, la divisione che progetta sistemi per serramenti in legno e alluminio e ne fornisce i componenti.'),
          ('2019', 'Alla fiera di Hannover presentiamo Turbolock, che porta la velocità di taglio a 130 metri al secondo.'),
          ('2022', 'Entriamo in Cuspis, l’azienda di Certaldo che produce frese integrali, utensili in diamante e a inserti.')]
    return apertura(r, 'azienda.html', img(r, 'coltello', 'Un coltello montato su un utensile rosso Turbolock', False), 'Di famiglia, dal 1966', 'Facciamo utensili per finestre e porte in legno. A Poggibonsi, per i serramentisti di tutta Europa.') + f'''
<main><section class="sez"><p class="frase">Dal vecchio acciaio rapido al widia, fino al diamante. Il materiale è cambiato, la domanda è sempre la stessa: come si taglia meglio il legno?</p></section>
<section class="meta blu">{video(r, 'giostra', 'Un utensile Turbolock gira lentamente nella nostra officina')}<div><h2>Utensilieri e sistemisti</h2><p class="grande">Chi compra un utensile di solito ha già la finestra disegnata da qualcun altro. Noi facciamo tutte e due le cose.</p><p style="margin-top:18px">Fantacci costruisce l’utensile. Neodesign progetta il serramento e fornisce i componenti. Così il disegno è libero, e siamo sicuri che si possa produrre.</p>{azioni((f'{r}sistemi.html', 'Scopri Neodesign'))}</div></section>
<section class="sez" id="storia"><h2 style="margin-bottom:clamp(38px,4.6vw,76px)">Sessant’anni di tagli</h2><ol class="storia">{''.join(f'<li><b>{a}</b><p>{t}</p></li>' for a, t in st)}</ol></section>
<section class="foto quieta">{video(r, 'vigna', 'Le vigne del Chianti viste dall’alto')}<div class="sopra"><h2>Siamo di qui.</h2><p>Lavoriamo a Poggibonsi e accogliamo clienti e partner alla Tenuta Guardastelle, tra le vigne davanti a San Gimignano.</p></div></section>
<section class="meta ferro"><div><h2>Le persone con cui cresciamo</h2><p class="grande">Agenti e tecnici in Italia e all’estero, un consorzio di serramentisti, aziende vicine di casa. Il 14 novembre 2025 eravamo tutti qui.</p>{azioni((f'{r}news/epd-guardastelle.html', 'Leggi dell’incontro'))}</div>{img(r, 'convegno', 'L’incontro sulla finestra sostenibile alla Tenuta Guardastelle')}</section></main>'''


def utensili(r):
    return apertura(r, 'utensili.html', img(r, 'taglio', 'Un utensile rosso profila un pezzo di legno', False), 'Rossi, veloci, precisi', 'Utensili a fissaggio meccanico per profilare finestre e porte in legno, su ogni tipo di macchina.') + f'''
<main><section class="coppia"><article class="ferro"><h2>Turbolock</h2><p class="grande">Alta velocità per le linee che non si fermano. Brevetto internazionale.</p>{azioni((f'{r}turbolock.html', 'Guarda Turbolock'))}{img(r, 'turbolock', 'Utensile Turbolock completo', False, 'tool')}</article>
<article class="blu"><h2>Fantalock</h2><p class="grande">Il sistema originale, dal 1998. Preciso e semplice da mantenere.</p>{azioni((f'{r}fantalock.html', 'Guarda Fantalock'))}{img(r, 'fantalock', 'Utensile Fantalock visto dall’alto', False, '"tool sotto"')}</article></section>
<section class="sez"><h2 style="margin-bottom:44px">Quale scegliere</h2>{confronto()}{azioni((f'{r}contatti.html', 'Chiedi a un tecnico'))}</section>
<section class="meta ferro">{img(r, 'rastrelliera-alta', 'Utensili Fantacci montati nel magazzino di una macchina')}<div><h2>Frese in diamante</h2><p class="grande">Quando il materiale è più duro del legno, il widia non basta. Dal 1998 produciamo frese in diamante per parquet, multistrato, truciolare e MDF.</p>{azioni((f'{r}contatti.html', 'Chiedi una fresa in diamante'))}</div></section>
<section class="rosso sez"><div class="testata"><h2>Li montiamo qui</h2><p class="grande">Oltre 2.000 macchine equipaggiate in Europa.</p></div>{marche()}</section></main>'''


def turbolock(r):
    return apertura(r, 'utensili.html', video(r, 'disco', 'Primo piano di un elemento Turbolock in rotazione', subito=True), 'Turbolock. Taglio adrenalinico.', 'Da 100 a 130 metri al secondo. Un brevetto internazionale nato per le linee ad alta produttività.', 'piena', azioni((UP + '2024/05/DEPLIANT_TURBOLOCK_2024_ITA_lowres.pdf', 'Scarica la scheda'), (f'{r}contatti.html', 'Parla con un tecnico'))) + f'''
<main><section class="sez due" style="align-items:center"><div><h2>Più veloce, senza rovinare la superficie</h2><div class="testo grande" style="margin-top:26px"><p>Per produrre di più bisogna far avanzare il legno più in fretta. Si possono aggiungere taglienti, ma resta meno spazio per il truciolo e il corpo dell’utensile si indebolisce.</p><p>Noi abbiamo scelto l’altra strada: farlo girare più veloce. A 130 metri al secondo il legno può avanzare a 15, 20 o 25 metri al minuto con la stessa finitura.</p></div></div>{img(r, 'turbolock', 'Utensile Turbolock completo')}</section>
<section class="blu sez"><h2 style="margin-bottom:clamp(38px,4.6vw,76px)">A quella velocità, tutto vuole volare via</h2><div class="motivi"><div><h3>Il coltello resta fermo</h3><p>È bloccato per interferenza meccanica e non si muove nemmeno alla massima velocità.</p></div><div><h3>La sede non si deforma</h3><p>La forza centrifuga spinge verso l’esterno il tassello e la sua vite. Qui anche il tassello è incastrato nel corpo, e la vite non soffre.</p></div><div><h3>Il truciolo se ne va</h3><p>Le viti sono dietro. Davanti al tagliente c’è solo spazio libero, e le teste non si intasano.</p></div><div><h3>La stessa facilità di Fantalock</h3><p>La spina centra il coltello e il tassello resta attaccato alla fresa, così il cambio è rapido. Su richiesta, piccoli magneti trattengono le viti.</p></div></div></section>
<section class="meta ferro" id="calettamento">{img(r, 'calettamento', 'Turbolock visto dall’alto, con l’albero al centro', classe='intera')}<div><h2>Montato con il calore</h2><p class="grande">Il foro dell’utensile è circa un decimo di millimetro più piccolo dell’albero. Scaldiamo il corpo, il foro si allarga, l’albero entra. Raffreddandosi, i due diventano uno.</p><ul class="punti" style="margin-top:28px"><li>Nessun gioco tra albero e foro.</li><li>Centraggio perfetto.</li><li>Equilibratura costante nel tempo.</li><li>Tenuta calcolata per sforzi di taglio fino a 300 kg.</li></ul></div></section>
<section class="sez"><div class="testata"><h2>Veloce anche nei conti</h2><p class="grande">Una linea ad alta produttività deve ripagarsi. Il costo di ogni inserto di ricambio resta quasi lo stesso.</p></div><div class="motivi"><div><h3>Inserti standard</h3><p>Usa inserti standard, fissati con elementi di serraggio aggiuntivi.</p></div><div><h3>Coltelli riaffilabili</h3><p>I coltelli piani da 2 mm si affilano una volta, con attrezzatura convenzionale.</p></div><div><h3>Due coltelli, un lavoro</h3><p>Sullo stesso corpo, uno sgrossa con il rompitruciolo e l’altro rifinisce.</p></div><div><h3>Rivestimento diamantato</h3><p>È opzionale e allunga la vita degli inserti del 50%.</p></div></div></section>
<section class="sez ferro"><h2 style="margin-bottom:38px">Guardalo girare</h2><video src="{r}video/film.mp4" poster="{r}video/film.webp" controls playsinline preload="none" style="width:100%;height:auto;aspect-ratio:16/9;background:#111a22" aria-label="Filmato Turbolock"></video>{azioni((f'{r}video.html', 'Turbolock sulle macchine dei clienti'))}</section>
<section class="sez"><h2 style="margin-bottom:44px">Accanto a Fantalock</h2>{confronto()}</section></main>'''


def fantalock(r):
    return apertura(r, 'utensili.html', img(r, 'coppia-legno', 'Un utensile Fantalock accanto a una sezione di finestra', False), 'Fantalock, dal 1998', 'Il coltello che si mette a posto da solo. Il nostro sistema di bloccaggio, montato su più di mille macchine in Europa.', '', azioni((UP + '2022/09/FANTALOK-_Italiano.pdf', 'Scarica la scheda'), (f'{r}contatti.html', 'Parla con un tecnico'))) + f'''
<main><section class="sez"><div class="testata"><h2>Tre pezzi, un incastro</h2><p class="grande">Una spina, un tassello e una vite che attraversa il coltello al centro.</p></div><div class="tre"><div>{img(r, 'lock-2', 'Disegno del coltello con la spina di riferimento blu')}<h3>Si posiziona da solo</h3><p>La spina di riferimento porta il coltello nel punto esatto, in altezza e in profondità, con precisione centesimale.</p></div><div>{img(r, 'lock-3', 'Disegno del tassello fissato al corpo dell’utensile')}<h3>Si cambia in fretta</h3><p>Il tassello resta fissato al corpo con una spina. Togli il coltello, metti quello nuovo e riparti.</p></div><div>{img(r, 'lock-4', 'Disegno della vite che attraversa il coltello')}<h3>Non può scappare</h3><p>La vite passa dentro il coltello e ne impedisce l’espulsione accidentale. Un errore di serraggio non lo sposta.</p></div></div></section>
<section class="rosso sez due" style="align-items:center"><h2>Una vite al centro stringe tutto</h2><div class="testo grande"><p>È il principio della leva. La forza di serraggio si distribuisce su tutta la superficie della placchetta, lungo l’intero profilo di taglio.</p><p>Il fissaggio è sul retro, quindi davanti c’è un ampio vano per il truciolo. Il tagliente dura di più e la finitura ne guadagna.</p></div></section>
<section class="meta">{img(r, 'taglio-alto', 'Un utensile Fantacci profila un pezzo di legno')}<div><h2>Fino a 90 metri al secondo</h2><p class="grande">Con un avanzamento tra 10 e 15 metri al minuto. È la scelta giusta per chi lavora su macchine di ogni tipo e vuole un utensile affidabile, facile da mantenere.</p>{azioni((f'{r}servizi.html', 'Progetto e installazione'))}</div></section>
<section class="sez"><h2 style="margin-bottom:44px">Accanto a Turbolock</h2>{confronto()}{azioni((f'{r}turbolock.html', 'Guarda Turbolock'))}</section></main>'''


def servizi(r):
    return apertura(r, 'servizi.html', img(r, 'rastrelliera', 'Una macchina equipaggiata con utensili rossi Fantacci', False), 'Dal disegno alla prima finestra', 'Ti seguiamo per tutto il percorso: il progetto, l’utensile, il montaggio e i ricambi.') + f'''
<main><section class="meta">{img(r, 'clip-alluminio', 'Disegno tridimensionale di un profilo in alluminio agganciato al telaio')}<div><h2>Disegniamo insieme</h2><p class="grande">Ci racconti la finestra che vuoi produrre. Noi sviluppiamo il profilo, anche con disegni tridimensionali, e verifichiamo che si possa fare davvero.</p></div></section>
<section class="meta blu"><div><h2>Costruiamo l’utensile</h2><p class="grande">Lo progettiamo con un software di calcolo sviluppato con la Facoltà di Ingegneria Meccanica di Pisa. Prima di produrlo sappiamo già quanta energia assorbirà.</p>{azioni((f'{r}sostenibilita.html#energia', 'Vedi i consumi'))}</div>{video(r, 'acciaio', 'Una punta entra nel metallo e solleva un truciolo')}</section>
<section class="meta">{img(r, 'catena', 'Utensili in fila nel magazzino di una macchina')}<div><h2>Lo montiamo sulla macchina</h2><p class="grande">I nostri tecnici installano l’utensile da te, in Italia e all’estero. Lo consegniamo pronto a produrre.</p>{azioni((f'{r}video.html', 'Guarda i montaggi'))}</div></section>
<section class="meta ferro" id="ricambi"><div><h2>Restiamo dopo</h2><p class="grande">Forniamo direttamente gli inserti di ricambio per ogni tipo di utensile. Chiamaci, oppure scrivici il codice.</p>{azioni(('tel:+390577937238', 'Chiama 0577 937238'), ('mailto:fantacci@fantacci.it?subject=Richiesta%20inserti%20di%20ricambio', 'Ordina via email'))}</div>{img(r, 'coltello', 'Un coltello montato su un utensile rosso')}</section>
<section class="rosso sez"><div class="testata"><h2>Lavoriamo con</h2><p class="grande">Centri di lavoro e linee dei principali costruttori.</p></div>{marche()}</section></main>'''


def sistemi(r):
    return apertura(r, 'sistemi.html', video(r, 'coppia', 'Una coppia abbracciata davanti a una finestra sul verde', subito=True), 'Finestre che lasciano spazio alla luce', 'Neodesign è la nostra divisione dedicata ai sistemi per serramenti. Dal 2015 li progetta e ne fornisce i componenti.', 'piena') + f'''
<main><section class="sez"><div class="testata"><h2>Legno dentro, alluminio fuori</h2><p class="grande">Il calore del legno nella stanza, una pelle di alluminio contro pioggia e sole. Cinque modi di posarla nel muro.</p></div>{finestre(r)}{azioni((f'{r}legno-alluminio.html', 'Vedi disegni e valori'))}</section>
<section class="foto quieta">{video(r, 'neve', 'Una donna beve un caffè davanti a un paesaggio innevato')}<div class="sopra"><h2>Fuori nevica. Qui no.</h2><p>Luminus arriva a una trasmittanza di 0,80 W/m²K con il triplo vetro. Più il numero è basso, meno calore esce.</p></div></section>
<section class="meta ferro">{img(r, 'clip-legno', 'La clip nera che aggancia la cornice in legno alla finestra')}<div><h2>Tutto legno, con una maschera che si cambia</h2><p class="grande">Wood Mask è una cornice esterna in legno, fissata alla finestra con una clip. Si smonta per la manutenzione e può avere un’essenza o un colore diverso da quello interno.</p>{azioni((f'{r}sistemi-legno.html', 'Guarda Sirio e Wood Mask'))}</div></section>
<section class="sez due"><h2>Per chi produce finestre</h2><div><ul class="punti grande"><li>I disegni dei profili, già verificati.</li><li>Gli utensili per produrli.</li><li>I componenti e i rivestimenti esterni in alluminio.</li><li>L’assistenza dei nostri tecnici.</li></ul>{azioni((f'{r}contatti.html?tema=Sistemi+per+finestre', 'Chiedi informazioni'))}</div></section></main>'''


def legno_alluminio(r):
    return apertura(r, 'sistemi.html', img(r, 'luminus-casa', 'Una casa in pietra con una grande finestra illuminata', False), 'Si vede il fuori. La finestra quasi no.', 'Sistemi Neodesign in legno e alluminio: Luminus, Galileo, Donatello e Raffaello.') + f'''
<main>{sistema(r, 'luminus')}{sistema(r, 'galileo', True)}{sistema(r, 'donatello')}{sistema(r, 'raffaello', True)}
<section class="sistema" id="donatello-flat"><div><h2>Donatello Flat</h2><p class="grande"><b>Sistema complanare</b></p><p style="margin-top:14px">La versione di Donatello con anta e telaio sullo stesso piano. Per disegni e valori scrivi ai nostri tecnici.</p>{azioni((f'{r}contatti.html?tema=Sistemi+per+finestre', 'Chiedi il disegno'))}</div><div class="dis">{img(r, 'donatello-flat', 'Sezione tridimensionale di Donatello Flat', classe='p')}</div></section>
<section class="sez ferro"><p class="testo">I valori di trasmittanza vengono dal nostro catalogo e si riferiscono a una finestra a due ante di 1,23 × 1,48 metri.</p></section>
<section class="meta blu">{img(r, 'campioni', 'Campioni di finestra in legno e alluminio allineati')}<div><h2>Guarda come si montano</h2><p class="grande">Un filmato mostra l’aggancio a clip dei profili in alluminio sul telaio. Te lo mandiamo su richiesta.</p>{azioni((f'{r}contatti.html?tema=Filmato+legno+e+alluminio', 'Chiedi il filmato'))}</div></section></main>'''


def legno(r):
    return apertura(r, 'sistemi.html', video(r, 'bambina', 'Una bambina con le trecce guarda fuori da una finestra in legno', subito=True), 'Il legno, com’è sempre stato', 'Sirio è la nostra finestra in legno. Wood Mask le mette una cornice che si può cambiare.') + f'''
<main>{sistema(r, 'sirio-68')}{sistema(r, 'sirio-92', True)}
<section class="meta ferro">{img(r, 'clip-legno', 'La clip nera che aggancia la cornice in legno alla finestra')}<div><h2>Una clip, una cornice</h2><p class="grande">La maschera in legno si monta e si smonta in un attimo.</p><ul class="punti" style="margin-top:28px"><li>La manutenzione è semplice.</li><li>Dentro e fuori possono avere essenze e colori diversi.</li><li>Senza listello fermavetro interno, si spende meno e la linea è più pulita.</li></ul>{azioni((f'{r}contatti.html?tema=Filmato+Wood+Mask', 'Chiedi il filmato'))}</div></section>
{sistema(r, 'mask-68')}{sistema(r, 'mask-92', True)}
<section class="sez ferro"><p class="testo">I valori di trasmittanza vengono dal nostro catalogo e si riferiscono a una finestra a due ante di 1,23 × 1,48 metri.</p></section></main>'''


def sostenibilita(r):
    b = [('8 m/min', 13, '13 kW'), ('10 m/min', 16, '16 kW'), ('15 m/min', 20.1, '20,1 kW'), ('20 m/min', 29, '29 kW')]
    return apertura(r, 'sostenibilita.html', video(r, 'bosco', 'Il sole filtra tra i rami di un bosco', subito=True), 'Il legno si rispetta tagliandolo bene', 'Utensili che consumano meno energia e finestre che usano meno materia. Con Finestra+ lavoriamo per rendere misurabile la sostenibilità del serramento.') + f'''
<main><section class="sez" id="legno"><div class="testata"><h2>Meno legno, stessa finestra</h2><p class="grande">Il confronto è con i sistemi tradizionali in legno e alluminio.</p></div><div class="scorri"><table><thead><tr><td></td><th scope="col">Sistema H55</th><th scope="col">Sistema H46</th></tr></thead><tbody class="grande"><tr><th scope="row">Legno impiegato</th><td><b class="gigante" style="font-size:clamp(46px,7vw,124px);line-height:1;color:var(--rosso)">−32%</b></td><td><b class="gigante" style="font-size:clamp(46px,7vw,124px);line-height:1;color:var(--rosso)">−43%</b></td></tr><tr><th scope="row">Potenza di taglio</th><td>−15%</td><td>−65%</td></tr></tbody></table></div></section>
<section class="ferro sez" id="energia"><div class="testata"><h2>Quanta energia serve a una finestra</h2><p class="grande">Potenza teorica assorbita durante la profilatura del pino lamellare, al crescere della velocità di avanzamento.</p></div><div class="barre">{''.join(f'<div><span>{a}</span><i style="--l:{v / 29 * 100:.1f}%">{t}</i></div>' for a, v, t in b)}</div><p class="testo" style="margin-top:34px">I calcoli vengono da un software sviluppato con la Facoltà di Ingegneria Meccanica di Pisa. Li abbiamo controllati nel tempo su centinaia di installazioni.</p></section>
<section class="sez"><h2 style="margin-bottom:clamp(38px,4.6vw,76px)">Quattro scelte che fanno risparmiare</h2><div class="motivi"><div><h3>Taglio progressivo</h3><p>Un forte angolo assiale fa entrare il coltello nel legno poco alla volta, come un’elica. I picchi di assorbimento si riducono.</p></div><div><h3>Truciolo diviso</h3><p>Ogni tagliente porta via una sezione più piccola e fatica meno.</p></div><div><h3>Corpo leggero e chiuso</h3><p>Pesa meno, quindi serve meno energia per farlo girare. La forma circolare chiusa riduce attrito e turbolenze.</p></div><div><h3>Montaggio a caldo</h3><p>Senza gioco tra albero e foro, l’utensile resta equilibrato a lungo. <a href="{r}turbolock.html#calettamento">Come funziona</a></p></div></div></section>
<section class="meta blu">{video(r, 'acciaio', 'Una punta solleva un truciolo di metallo')}<div><h2>Il metallo torna metallo</h2><p class="grande">Acciaio, ergal e widia che avanzano dalla produzione li rivendiamo ai produttori, che li rifondono. Lo facciamo da sempre. Fanno eccezione solo i liquidi dei trattamenti superficiali.</p></div></section>
<section class="meta ferro"><div><h2>Finestra+, insieme alla filiera</h2><p class="grande">Con il Consorzio LegnoLegno e altri partner sosteniamo le aziende che vogliono certificare le loro finestre con l’EPD, la dichiarazione ambientale di prodotto.</p>{azioni((f'{r}news/epd-guardastelle.html', 'L’incontro di San Gimignano'), (UP + '2026/01/Articolo-Efficienza-energetica.pdf', 'Scarica l’articolo'))}</div>{img(r, 'convegno2', 'Un intervento durante l’incontro sulla sostenibilità')}</section></main>'''


def filmati(r):
    F = [('H6gLNse6y5g', 'Turbolock su Saomad', 'giostra'), ('L-Wn91xvajs', 'Turbolock su Biesse', 'disco'), ('4oD736vI25Q', 'Turbolock su Logos Life Evo', 'film'), ('9GFNknV0A7c', 'Turbolock su Masterwood 4win', 'stand-utensile'), ('gUj3UAhm4ts', 'Il filmato francese di Turbolock', 'hero')]
    def y(k, t, p):
        c = {'hero': 'media', 'stand-utensile': 'foto'}.get(p, 'video')
        return f'<figure><button class="yt" data-yt="{k}" aria-label="Guarda: {t}"><img src="{r}{c}/{p}.webp" alt="" loading="lazy"><span>Guarda</span></button><figcaption><h3>{t}</h3></figcaption></figure>'
    return chiara(r, 'video.html') + f'''<main><section class="sez" style="padding-top:clamp(30px,4vw,60px)"><h1>Guardali al lavoro</h1><p class="grande testo" style="margin:22px 0 48px">Gli utensili si capiscono quando girano. Qui sono sulle macchine dei costruttori con cui lavoriamo.</p><div class="filmati">{''.join(y(*f) for f in F)}</div><p style="margin-top:44px">I filmati si aprono da YouTube. Altri sono sul <a href="https://www.youtube.com/@fantacciindustrie">nostro canale</a>.</p></section>
<section class="meta ferro">{img(r, 'clip-alluminio', 'Disegno tridimensionale di un profilo in alluminio agganciato al telaio')}<div><h2>Montaggio dei sistemi</h2><p class="grande">I filmati di Wood Mask e dei sistemi in legno e alluminio li mandiamo su richiesta, a chi produce serramenti.</p>{azioni((f'{r}contatti.html?tema=Filmati+di+montaggio', 'Chiedi i filmati'))}</div></section></main>'''


def documenti(r):
    D = [('Turbolock, scheda tecnica', [('Italiano', '2024/05/DEPLIANT_TURBOLOCK_2024_ITA_lowres.pdf'), ('English', '2024/05/DEPLIANT_TURBOLOCK_2024_EN_lowres.pdf'), ('Français', '2024/05/DEPLIANT_TURBOLOCK_2024_FRA_OK.pdf')]),
         ('Fantalock e sistemi per finestre, catalogo', [('Italiano', '2022/09/FANTALOK-_Italiano.pdf'), ('English', '2022/09/FANTALOK_English.pdf'), ('Français', '2022/09/FANTALOK_Fran%C3%A7ais.pdf'), ('Nederlands', '2022/09/FANTALOK_Nederlands.pdf'), ('Norsk', '2022/09/FANTALOK_Norsk.pdf')]),
         ('Libertà di design sostenibile, Finestra+', [('Italiano', '2023/10/Utensili_finestra.pdf')]),
         ('Efficienza energetica negli utensili, articolo', [('Italiano', '2026/01/Articolo-Efficienza-energetica.pdf')])]
    return chiara(r, 'documenti.html') + '<main><section class="sez due" style="padding-top:clamp(30px,4vw,60px)"><div><h1>Schede e cataloghi</h1><p class="grande" style="margin-top:22px">Tutti in PDF, nella lingua che ti serve.</p></div><div class="doc">' + ''.join(f'<div><b>{t}</b><span>' + ''.join(f'<a href="{UP}{u}">{l}</a>' for l, u in v) + '</span></div>' for t, v in D) + f'</div></section><section class="meta ferro">{img(r, "macro-alto", "Dettaglio di un utensile Turbolock")}<div><h2>Cerchi un disegno?</h2><p class="grande">Se ti serve il disegno di un profilo o il codice di un inserto, scrivici: ti risponde un tecnico.</p>{azioni((r + "contatti.html?tema=Disegni+e+codici", "Scrivi a un tecnico"))}</div></section></main>'


def finanziamenti(r):
    return chiara(r, 'finanziamenti.html') + f'''<main><section class="sez" style="padding-top:clamp(30px,4vw,60px);padding-bottom:0"><h1>Progetti finanziati</h1></section>
<section class="sez due"><h2 style="font-size:clamp(32px,3.6vw,60px)">Internazionalizzazione 2023-2024</h2><div class="testo"><p>In questa azienda si è realizzato il progetto «Internazionalizzazione 2023_2024 per Fantacci Industrie srl», finanziato nel quadro del Programma Regionale Toscana FESR 2021-2027, OP1 OS1.</p><p>Codice CUP: 14629.05072023.002011232_584</p><p>Con il progetto abbiamo rafforzato la nostra presenza commerciale in Svizzera, Gran Bretagna e Norvegia. Abbiamo partecipato a fiere, preparato cataloghi in inglese, curato la comunicazione sul web, cercato partner esteri e avviato servizi per l’efficienza ambientale.</p>{img(r, 'loghi-fesr', 'Coesione Italia Toscana, Unione europea, Repubblica Italiana, Regione Toscana', classe='loghi')}</div></section>
<section class="sez due ferro"><h2 style="font-size:clamp(32px,3.6vw,60px)">Alla ricerca dell’eccellenza due</h2><div class="testo"><p>Un investimento in un macchinario di fabbrica 4.0, per aumentare capacità e qualità produttiva. A parità di volumi, le nuove attrezzature consumano meno energia.</p><p>Codice CUP ST: 14508.17092020.172000532</p>{img(r, 'loghi-por', 'POR CReO, Unione europea, Repubblica Italiana, Regione Toscana', classe='loghi')}</div></section>
<section class="sez due"><h2 style="font-size:clamp(32px,3.6vw,60px)">Aiuti di Stato</h2><p class="testo">In ottemperanza agli obblighi della legge 124/2017 (articolo 1, commi 125-129), modificata dal decreto legge 34/2019 convertito con la legge 58/2019, per l’elenco delle erogazioni pubbliche ricevute si rimanda al <a href="https://www.rna.gov.it">Registro nazionale degli aiuti di Stato</a>.</p></section></main>'''


def news(r):
    return chiara(r, 'news.html') + f'<main><section class="sez" style="padding-top:clamp(30px,4vw,60px)"><h1 style="margin-bottom:clamp(34px,4.6vw,70px)">Notizie e fiere</h1><div class="notizie">{"".join(scheda_news(r, n) for n in NEWS)}</div></section></main>'


def articolo(n):
    def corpo(r):
        altri = [x for x in NEWS if x is not n][:3]
        foto = img(r, 'gruppo', 'I partecipanti all’incontro, con le torri di San Gimignano sullo sfondo') if n[0] == 'epd-guardastelle' else ''
        return apertura(r, 'news.html', img(r, n[3], n[4], False), f'<span style="font-size:.74em;line-height:1;display:block;max-width:15em">{n[2]}</span>', n[1]) + f'<main><section class="sez due"><p><a class="link" href="{r}news.html">Tutte le notizie</a></p><div class="testo grande">{"".join(f"<p>{p}</p>" for p in n[5])}{"<div style=margin-top:32px>" + foto + "</div>" if foto else ""}</div></section><section class="sez ferro"><h2 style="margin-bottom:38px">Altre notizie</h2><div class="notizie">{"".join(scheda_news(r, x) for x in altri)}</div></section></main>'
    return corpo


def contatti(r):
    T = ['Utensili', 'Inserti di ricambio', 'Sistemi per finestre', 'Visita in azienda', 'Altro']
    return apertura(r, 'contatti.html', img(r, 'taglio', 'Un utensile rosso profila un pezzo di legno', False), 'Raccontaci la tua finestra', 'Via Raffaello 4/8, Poggibonsi. Dal lunedì al venerdì, dalle 8:30 alle 17:00.', '', azioni(('tel:+390577937238', 'Chiama 0577 937238'), ('mailto:fantacci@fantacci.it', 'fantacci@fantacci.it'))) + f'''
<main><section class="sez due"><div><h2>Scrivici</h2><p class="grande" style="margin-top:22px">Se hai già un disegno, dillo nel messaggio e allegalo all’email.</p></div><form id="scrivi"><label>Nome e cognome<input name="nome" autocomplete="name" required></label><label>Azienda<input name="azienda" autocomplete="organization"></label><label>Email<input name="email" type="email" autocomplete="email" required></label><label>Telefono<input name="tel" type="tel" autocomplete="tel"></label><label class="t">Argomento<select name="tema">{''.join(f'<option>{t}</option>' for t in T)}</select></label><label class="t">Messaggio<textarea name="testo" required></textarea></label><button class="bt">Prepara l’email</button><small>Si apre il tuo programma di posta con il messaggio già scritto. <a href="{SITO}privacy-policy/">Informativa sulla privacy</a></small></form></section>
<section class="meta blu" id="visita"><div><h2>Vieni a trovarci</h2><p class="grande">Ti mostriamo la produzione e proviamo gli utensili insieme. Se vieni da lontano, ti aiutiamo a organizzare il viaggio e il pernottamento.</p>{azioni((f'{r}contatti.html?tema=Visita+in+azienda#scrivi', 'Prenota una visita'), ('https://www.google.com/maps/search/?api=1&amp;query=Fantacci+Industrie+Via+Raffaello+4+Poggibonsi', 'Apri la mappa'))}</div>{video(r, 'giostra', 'Un utensile Turbolock gira nella nostra officina')}</section>
<section class="sez due"><h2>In Francia</h2><div class="testo grande"><p>In Francia lavoriamo dal 2011. Il referente è Massimo Pagnotta.</p><p><a class="link" href="mailto:info.france@fantacci.it">info.france@fantacci.it</a></p><p><a class="link" href="https://fantacci.fr/">fantacci.fr</a></p></div></section></main>'''


JS = '''/* Menu, filmati, modulo e, in home, la sezione che mostra come nasce il profilo. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !d.documentElement.classList.contains('calmo')) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  /* YouTube si carica solo dopo il clic */
  d.querySelectorAll('[data-yt]').forEach(function (t) {
    t.onclick = function () {
      var c = d.createElement('div'), f = d.createElement('iframe');
      c.className = 'yt'; f.src = 'https://www.youtube-nocookie.com/embed/' + t.dataset.yt + '?autoplay=1&rel=0'; f.allow = 'autoplay; fullscreen'; f.allowFullscreen = true; f.title = t.getAttribute('aria-label');
      c.appendChild(f); t.replaceWith(c); f.focus();
    };
  });

  var nasce = d.querySelector('.nasce');
  if (nasce) profilo(nasce);

  /* Sezione dell'anta vista di taglio: fuori in alto, dentro in basso. Tutto dipende da quanto si è scesi nella pagina (0-1);
     solo i coltelli girano da soli, e solo mentre l'utensile è in vista. */
  function profilo(sez) {
    var svg = sez.querySelector('svg'), passi = sez.querySelectorAll('li'), ferma = d.documentElement.classList.contains('calmo');
    var X = 650, S = 180, SU = 130, GIU = 630;                       /* il pezzo squadrato */
    var DX = [[130, 520], [228, 520], [228, 498], [262, 498], [262, 560], [372, 560], [380, 568], [380, 600], [470, 600], [470, 582], [492, 582], [492, 600], [530, 600], [530, 642], [538, 650], [630, 650]];
    var SX = [[130, 180], [206, 180], [206, 292], [630, 292]];
    var NS = 'http://www.w3.org/2000/svg';
    function el(tipo, att, padre) { var x = d.createElementNS(NS, tipo); for (var k in att) x.setAttribute(k, att[k]); (padre || svg).appendChild(x); return x; }
    function linea(p) { return 'M' + p.map(function (q) { return q[0].toFixed(1) + ' ' + q[1]; }).join('L') + 'Z'; }
    function tra(p, a, b) { p = Math.min(1, Math.max(0, (p - a) / (b - a))); return p * p * (3 - 2 * p); }

    var defs = el('defs', {});
    function sfuma(id, passi) { var g = el('linearGradient', { id: id }, defs); passi.forEach(function (c, i) { el('stop', { offset: i / (passi.length - 1), 'stop-color': c }, g); }); }
    sfuma('g-rosso', ['#7d0a12', '#c1121c', '#e2404a', '#c1121c', '#8d0b14', '#5f070d']);
    sfuma('g-ferro', ['#77828c', '#c9d1d8', '#f4f6f8', '#aab4bd', '#66717b']);
    function ritaglio(id) { return el('path', {}, el('clipPath', { id: id }, defs)); }
    var tAnta = ritaglio('t-anta'), tTelaio = ritaglio('t-telaio');

    /* legno lamellare: tre strati con gli anelli girati in versi diversi */
    function legno(clip, x, larga, base, segno) {
      var g = el('g', { 'clip-path': 'url(#' + clip + ')' });
      [[130, 297], [297, 463], [463, 630]].forEach(function (s, i) {
        var id = clip + i; el('rect', { x: x, y: s[0], width: larga, height: s[1] - s[0] }, el('clipPath', { id: id }, defs));
        var h = el('g', { 'clip-path': 'url(#' + id + ')' }, g);
        el('rect', { x: x, y: s[0], width: larga, height: s[1] - s[0], fill: base[i] }, h);
        var cx = x + larga * [.35, .7, .45][i], cy = i % 2 ? s[0] - 90 : s[1] + 90;
        for (var r = 60; r < 620; r += 13 + (r * 7) % 9) el('circle', { cx: cx, cy: cy, r: r, fill: 'none', stroke: segno, 'stroke-width': 1.4 + (r % 5) * .7, opacity: .5 }, h);
        if (i) el('path', { d: 'M' + x + ' ' + s[0] + 'h' + larga, stroke: '#8a5a2b', 'stroke-width': 1.6, opacity: .6 }, h);
      });
      return g;
    }

    /* vetro triplo e fermavetro */
    var vetro = el('g', {});
    [[216, 20], [280, 14], [338, 20]].forEach(function (v) { el('rect', { x: -80, y: v[0], width: 362, height: v[1], fill: '#9cc7d6', stroke: '#4d8397', 'stroke-width': 1.5 }, vetro); });
    [[236, 44], [294, 44]].forEach(function (v) { el('rect', { x: 256, y: v[0], width: 18, height: v[1], fill: '#2c3a45' }, vetro); });
    var listello = el('path', { d: 'M180 372L290 372L290 630L204 630L180 596Z', fill: '#d9a765', stroke: '#8a5a2b', 'stroke-width': 1.6 });

    /* il telaio è il negativo dell'anta, con l'aria per aprire e chiudere */
    var telaio = el('g', {}), TX = DX.filter(function (q) { return q[0] < 520; }).map(function (q) { return [Math.max(q[1], q[0] > 225 && q[0] < 265 ? 520 : q[0] > 465 ? 600 : 0) + 12, q[0]]; });
    tTelaio.setAttribute('d', linea(TX.concat([[612, 520], [980, 520], [980, 130]])));
    telaio.appendChild(legno('t-telaio', 500, 490, ['#c98f4d', '#c08443', '#c98f4d'], '#9a6430'));
    [[571, 318], [611, 425]].forEach(function (q) { el('rect', { x: q[0] - 13, y: q[1] - 17, width: 16, height: 34, rx: 8, fill: '#1c2730' }, telaio); });

    legno('t-anta', 170, 500, ['#e6bb7c', '#dfb06d', '#e6bb7c'], '#b98243');
    var bordo = el('path', { fill: 'none', stroke: '#8a5a2b', 'stroke-width': 2.4 });

    /* un utensile: dischi impilati su un albero, coltelli in acciaio; il contorno copia il profilo */
    function utensile(prof, asse, verso) {
      var g = el('g', {}), t = el('g', {}, g), dischi = [];
      el('rect', { x: asse - 34, y: 10, width: 68, height: 760, fill: 'url(#g-ferro)' }, t);
      for (var i = 0; i < prof.length - 1; i++) {
        if (prof[i][0] === prof[i + 1][0] || prof[i + 1][0] - prof[i][0] < 9) continue;
        var y = prof[i][0], h = prof[i + 1][0] - y, r = Math.abs(asse - prof[i][1]);
        if (prof === SX && i === 0) continue;
        el('rect', { x: asse - r + 9, y: y, width: 2 * r - 18, height: h, fill: 'url(#g-rosso)', stroke: '#5f070d', 'stroke-width': 1.5 }, t);
        for (var k = 0; k < 4; k++) dischi.push({ r: r, f: k * Math.PI / 2 + i * .55, e: el('rect', { y: y + 2, height: h - 4, fill: '#dfe5ea', stroke: '#5c6872', 'stroke-width': 1 }, t) });
      }
      [84, 646].forEach(function (y) { el('rect', { x: asse - 62, y: y, width: 124, height: 30, fill: 'url(#g-ferro)', stroke: '#66717b' }, t); });
      return { gira: function (a) { dischi.forEach(function (c) {
          var s = Math.sin(a + c.f), z = Math.cos(a + c.f), l = 5 + 17 * Math.abs(z);
          c.e.setAttribute('x', (asse + s * c.r - (s > 0 ? l : 0)).toFixed(1)); c.e.setAttribute('width', l.toFixed(1)); c.e.style.display = z > -.12 ? '' : 'none'; }); },
        metti: function (q) { g.setAttribute('transform', 'translate(' + (verso * q).toFixed(1) + ' 0)'); g.style.display = q > 640 ? 'none' : ''; } };
    }
    var uno = utensile(DX, 890, 1), due = utensile(SX, 40, -1);

    /* trucioli: ognuno parte in un punto preciso del taglio e ricade */
    var trucioli = [], caso = 7; function a01() { caso = (caso * 16807) % 2147483647; return caso / 2147483647; }
    for (var n = 0; n < 84; n++) { var destra = n < 54; trucioli.push({ d: destra, t: destra ? .2 + a01() * .16 : .55 + a01() * .09, y: destra ? 150 + a01() * 440 : 230 + a01() * 380, vx: 120 + a01() * 420, vy: -340 + a01() * 260, g: a01() * 360, w: a01() * 900 - 450,
      e: el('path', { d: 'M-13 0Q0 ' + (-7 - a01() * 7).toFixed(1) + ' 13 0', fill: 'none', stroke: ['#d9a765', '#c98f4d', '#e6bb7c'][n % 3], 'stroke-width': 5, 'stroke-linecap': 'round' }) }); }

    var fuori = el('text', { x: 700, y: 92 }), dentro = el('text', { x: 700, y: 610 });
    fuori.textContent = 'Fuori'; dentro.textContent = 'Dentro';

    function disegna(p) {
      var q1 = p < .37 ? 330 * (1 - tra(p, .08, .2)) + 160 * (1 - (Math.min(1, Math.max(0, (p - .18) / .18)))) : 660 * tra(p, .38, .47);
      if (p < .08) q1 = 660 - 170 * tra(p, 0, .08);
      var q2 = p < .65 ? 560 * (1 - tra(p, .45, .54)) + 125 * (1 - Math.min(1, Math.max(0, (p - .53) / .11))) : 660 * tra(p, .66, .74);
      uno.metti(q1); due.metti(q2);
      svg.setAttribute('viewBox', (110 - 210 * (tra(p, .45, .53) - tra(p, .68, .77))).toFixed(1) + ' 20 1000 720');
      var a = p < .37 ? q1 : 0, b = p < .65 ? q2 : 0;
      var contorno = DX.map(function (v) { return [Math.min(X, v[1] + a), v[0]]; }).concat(SX.slice().reverse().map(function (v) { return [Math.max(S, v[1] - b), v[0]]; }));
      var forma = linea(contorno); tAnta.setAttribute('d', forma); bordo.setAttribute('d', forma);
      trucioli.forEach(function (c) {
        var t = (p - c.t) / .075, si = t > 0 && t < 1; c.e.style.display = si ? '' : 'none'; if (!si) return;
        var x = (c.d ? 600 : 250) + (c.d ? 1 : -1) * c.vx * t * .75, y = c.y + c.vy * t + 620 * t * t;
        c.e.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + (c.g + c.w * t).toFixed(0) + ')'); c.e.setAttribute('opacity', Math.min(1, (1 - t) * 3).toFixed(2));
      });
      telaio.setAttribute('transform', 'translate(' + (640 * (1 - tra(p, .75, .87))).toFixed(1) + ' 0)');
      vetro.setAttribute('transform', 'translate(' + (-420 * (1 - tra(p, .78, .89))).toFixed(1) + ' 0)');
      listello.setAttribute('transform', 'translate(0 ' + (640 * (1 - tra(p, .85, .94))).toFixed(1) + ')');
      fuori.setAttribute('opacity', tra(p, .87, .93)); dentro.setAttribute('opacity', tra(p, .87, .93));
      var ora = p < .12 ? 0 : p < .46 ? 1 : p < .74 ? 2 : 3;
      passi.forEach(function (x, i) { x.classList.toggle('ora', !ferma && i === ora); });
    }

    if (ferma || !('IntersectionObserver' in window)) { ferma = true; sez.classList.add('ferma'); disegna(1); return; }
    var vista = false, giro = 0, vecchio = -1;
    function passo(t) {
      if (!vista) { giro = 0; return; }
      var r = sez.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight)));
      if (p !== vecchio) { disegna(p); vecchio = p; }
      if (p < .75) { uno.gira(t / 420); due.gira(-t / 420); }
      giro = requestAnimationFrame(passo);
    }
    disegna(0); uno.gira(0); due.gira(0);
    new IntersectionObserver(function (l) { vista = l[l.length - 1].isIntersecting; if (vista && !giro) giro = requestAnimationFrame(passo); }).observe(sez);
  }

  var m = d.getElementById('scrivi');
  if (!m) return;
  var tema = new URLSearchParams(location.search).get('tema');
  if (tema) { if (![].some.call(m.tema.options, function (x) { return x.value === tema; })) m.tema.add(new Option(tema, tema), 0); m.tema.value = tema; }
  m.addEventListener('submit', function (e) {
    e.preventDefault();
    var t = m.testo.value + '\\n\\n' + [m.nome.value, m.azienda.value, m.email.value, m.tel.value].filter(Boolean).join('\\n');
    location.href = 'mailto:fantacci@fantacci.it?subject=' + encodeURIComponent(m.tema.value) + '&body=' + encodeURIComponent(t);
  });
})();
'''


def tutto():
    shutil.rmtree(os.path.join(OUT, 'news'), ignore_errors=True)
    shutil.copy(os.path.join(QUI, 'fantacci.css'), os.path.join(OUT, 'stile.css'))
    open(os.path.join(OUT, 'sito.js'), 'w', encoding='utf-8').write(JS)
    N = 'Fantacci'
    pagina('index.html', f'{N}, utensili per finestre in legno dal 1966', 'Dal 1966, a Poggibonsi, costruiamo gli utensili che danno forma alle finestre in legno: Turbolock, Fantalock e i sistemi Neodesign.', home)
    for f, t, de, c in [
        ('azienda.html', 'Chi siamo', 'Azienda di famiglia, dal 1966 costruiamo utensili per finestre e porte in legno a Poggibonsi.', azienda),
        ('utensili.html', 'Utensili per finestre in legno', 'Turbolock, Fantalock e frese in diamante per profilare finestre e porte in legno.', utensili),
        ('turbolock.html', 'Turbolock, utensile ad alta velocità', 'Turbolock taglia fino a 130 metri al secondo. Brevetto internazionale Fantacci.', turbolock),
        ('fantalock.html', 'Fantalock, bloccaggio autoposizionante', 'Dal 1998 il coltello che si posiziona da solo, con precisione centesimale.', fantalock),
        ('servizi.html', 'Progetto, installazione e ricambi', 'Sviluppiamo il profilo, costruiamo l’utensile, lo montiamo sulla macchina e forniamo i ricambi.', servizi),
        ('sistemi.html', 'Sistemi per finestre Neodesign', 'Sistemi in legno e in legno e alluminio: disegni, utensili e componenti.', sistemi),
        ('legno-alluminio.html', 'Sistemi in legno e alluminio', 'Luminus, Galileo, Donatello, Raffaello: disegni tecnici e valori di trasmittanza.', legno_alluminio),
        ('sistemi-legno.html', 'Sirio e Wood Mask, sistemi in legno', 'Finestre in legno da 68 a 92 mm e cornici esterne a clip.', legno),
        ('sostenibilita.html', 'Sostenibilità e Finestra+', 'Utensili che consumano meno energia e finestre che usano meno legno.', sostenibilita),
        ('video.html', 'Filmati', 'Turbolock al lavoro sulle macchine di Saomad, Biesse, Logos e Masterwood.', filmati),
        ('documenti.html', 'Schede e cataloghi', 'Schede tecniche e cataloghi Fantacci in PDF.', documenti),
        ('finanziamenti.html', 'Progetti finanziati', 'Progetti di Fantacci Industrie finanziati dalla Regione Toscana e dall’Unione europea.', finanziamenti),
        ('news.html', 'Notizie e fiere', 'Fiere, incontri e novità di Fantacci.', news),
        ('contatti.html', 'Contatti', 'Fantacci Industrie, via Raffaello 4/8, Poggibonsi. Telefono 0577 937238.', contatti)]:
        pagina(f, f'{t} | {N}', de, c)
    for n in NEWS:
        pagina(f'news/{n[0]}.html', f'{n[2]} | {N}', n[5][0][:150], articolo(n))


if __name__ == '__main__':
    tutto()
