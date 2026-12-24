"""Sito completo di Malesci. Uso: python3 _generatore/completi/malesci.py (dalla radice del repository).
Fonti, filmati, confronto con il sito attuale e dati da confermare: malesci.md. Testi medici: malesci_aree.json, dal sito attuale."""
import html, json, os, re, unicodedata

QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, '..', '..', 'malesci')
AREE_TESTI = json.load(open(os.path.join(QUI, 'malesci_aree.json'), encoding='utf-8'))
S = 'https://www.malesci.it/'
DAM = S + 'content/dam/malesci/'
AIFA = 'https://www.aifa.gov.it/web/guest/content/segnalazioni-reazioni-avverse'
MODULO_EFFETTI = S + 'farmacovigilanza/segnala-un-effetto-collaterale.html'
MODULO_CONTATTI = S + 'chi-siamo/privacy-policy-contattaci.html'
LAVORO = 'https://menarini.wd103.myworkdayjobs.com/Menarini_Global_Careers?hiringCompany=e66ff58c8a5b100119cff600ddd10000'
e = html.escape

# chiave, nome, colore dell'etichetta, testo scuro, filmato, descrizione del filmato, di cosa parla la pagina
AREE = [
    ('cardiovascolare', 'Cardiovascolare', '--rosso', 0, 'pressione', 'Una persona misura la pressione al braccio, in casa', 'Ipertensione arteriosa e scompenso cardiaco'),
    ('respiratoria', 'Respiratoria', '--blu', 0, 'respiro', 'Una donna apre le braccia davanti al mare', 'Asma bronchiale'),
    ('gastroenterologica', 'Gastroenterologica', '--ocra', 0, 'cucina', 'Una famiglia prepara il pranzo in cucina', 'Ulcera, reflusso, colite, calcolosi biliare, intestino irritabile'),
    ('allergologica', 'Allergologica', '--giallo', 1, 'fiori', 'Rami di un albero in fiore', 'Rinocongiuntivite allergica e orticaria'),
    ('antibiotica', 'Antibiotica', '--verde', 0, 'petri', 'Mani con i guanti controllano una coltura in laboratorio', 'Uso corretto degli antibiotici e resistenza'),
    ('dolore', 'Dolore', '--prugna', 0, 'ginocchio', 'Un uomo si massaggia il ginocchio al parco', 'Dolore acuto e dolore cronico'),
    ('urologica', 'Urologica', '--petrolio', 0, 'coppia', 'Una coppia anziana passeggia in città', 'Ipertrofia prostatica benigna'),
]
MENU = [
    ('Azienda', [('chi-siamo.html', 'Chi siamo'), ('storia.html', 'La nostra storia'), ('archivio.html', 'Archivio storico'), ('valori.html', 'Valori, mission e vision'), ('carriere.html', 'Carriere'), ('contatti.html', 'Contatti')]),
    ('Salute', [('aree-terapeutiche.html', 'Tutte le aree terapeutiche')] + [(f'area-{k}.html', 'Area ' + n.lower()) for k, n, *_ in AREE]),
    ('Farmaco', [('ricerca.html', 'Innovazione e ricerca'), ('farmacovigilanza.html', 'Farmacovigilanza'), ('segnala.html', 'Segnala un effetto collaterale')]),
    ('Responsabilità', [('etica.html', 'Etica e compliance'), ('trasparenza.html', 'Trasparenza'), ('certificazione.html', 'Certificazione SGS Farmindustria'), ('fair-play.html', 'Fair Play Menarini'), ('privacy.html', 'Privacy')]),
]
DIRETTI = [('chi-siamo.html', 'Azienda'), ('storia.html', 'Storia'), ('aree-terapeutiche.html', 'Aree terapeutiche'), ('ricerca.html', 'Ricerca'), ('farmacovigilanza.html', 'Farmacovigilanza'), ('carriere.html', 'Carriere'), ('contatti.html', 'Contatti')]


def testata(qui, bianca=False):
    link = ''.join(f'<a href="{u}"{" aria-current=page" if u == qui else ""}>{t}</a>' for u, t in DIRETTI)
    logo = '<img src="foto/logo.svg" width="526" height="110" alt="Malesci, pagina iniziale">'
    if bianca: logo = '<img class="lb" src="foto/logo-b.svg" width="526" height="110" alt="">' + logo
    return (f'<div class="testa"><a href="index.html">{logo}</a>'
            f'<nav class="diretti" aria-label="Principale">{link}</nav><button class="apri" aria-expanded="false" aria-controls="tutto">Menu</button></div>')


def menu():
    g = ''.join(f'<div><h2>{t}</h2>' + ''.join(f'<a href="{u}">{n}</a>' for u, n in v) + '</div>' for t, v in MENU)
    return (f'<div class="tutto" id="tutto" role="dialog" aria-modal="true" aria-label="Tutte le pagine" hidden><div class="cima"><a href="index.html"><img src="foto/logo-b.svg" width="526" height="110" alt="Malesci, pagina iniziale"></a>'
            f'<button class="chiudi">Chiudi</button></div><nav class="g">{g}</nav></div>')


PIEDE = f'''<footer class="piede"><div class="g"><div><img src="foto/logo-b.svg" width="526" height="110" alt="Malesci">Malesci Istituto Farmacobiologico S.p.A.<br>Via Lungo l’Ema 7<br>50012 Bagno a Ripoli (Firenze)<a href="tel:+3905564941">055 64941</a></div>
<div><a href="chi-siamo.html">Chi siamo</a><a href="storia.html">Storia</a><a href="archivio.html">Archivio storico</a><a href="carriere.html">Carriere</a><a href="contatti.html">Contatti</a></div>
<div><a href="aree-terapeutiche.html">Aree terapeutiche</a><a href="ricerca.html">Ricerca</a><a href="farmacovigilanza.html">Farmacovigilanza</a><a href="segnala.html">Segnala un effetto collaterale</a></div>
<div><a href="etica.html">Etica e compliance</a><a href="trasparenza.html">Trasparenza</a><a href="certificazione.html">Certificazione SGS</a><a href="fair-play.html">Fair Play Menarini</a><a href="privacy.html">Privacy</a><a href="{S}privacy/cookie-policy.html">Cookie policy</a></div></div>
<small>Società soggetta all’attività di direzione e coordinamento di A. Menarini Industrie Farmaceutiche Riunite S.r.l. Codice fiscale e partita IVA 00408570489. Registro imprese FI-55452. Capitale i.v. € 255.000.<br>
Le scene d’epoca e le persone nei filmati sono immagini di repertorio. Le fotografie dell’archivio storico sono di Malesci.</small></footer>'''


def video(nome, etichetta):
    return f'<video src="video/{nome}.mp4" poster="video/{nome}.webp" muted loop playsinline preload="none" data-auto aria-label="{etichetta}"></video>'


def foto(nome, alt, w, h, didascalia=''):
    return (f'<figure><button class="ingrandisci" type="button" aria-label="Ingrandisci: {alt}"><img src="archivio/{nome}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy"></button>'
            f'{f"<figcaption>{didascalia}</figcaption>" if didascalia else ""}</figure>')


def etichetta(h1, testo, film, alt, colore='--blu', chiara=0, su='', extra=''):
    return (f'<div class="etichetta{" chiara" if chiara else ""}" style="--c:var({colore})"><div><p class="su">{su}</p><div><h1>{h1}</h1><p style="margin-top:22px">{testo}</p>{extra}</div></div>{video(film, alt)}</div>')


def bottoni(*b):
    return '<div class="azioni">' + ''.join(f'<a class="bt{" v" if i else ""}" href="{u}">{t}</a>' for i, (u, t) in enumerate(b)) + '</div>'


def IMG(n, a, w, h): return f'<img src="archivio/{n}.webp" width="{w}" height="{h}" alt="{a}" loading="lazy">'
def paragrafi(l): return ''.join(f'<p>{e(x, quote=False)}</p>' for x in l)
def ancora(t): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()).strip('-')
def sezione(titolo, corpo): return f'<section class="lungo" id="{ancora(titolo)}"><h2>{titolo}</h2><div class="testo">{corpo}</div></section>'
def indice(*voci): return '<nav class="indice" aria-label="In questa pagina">' + ''.join(f'<a href="#{ancora(v)}">{v}</a>' for v in voci) + '</nav>'
def documenti(*d): return '<div class="doc">' + ''.join(f'<a href="{u}">{t}<span>{n}</span></a>' for u, t, n in d) + '</div>'


def pagina(nome, titolo, descr, corpo, cinema=False):
    doc = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(titolo)}</title>
<meta name="description" content="{e(descr)}">
<link rel="icon" href="foto/icona.svg" type="image/svg+xml">
<link rel="preload" href="font/schibsted.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="stile.css">
<script src="../shared/js/moto.js"></script>
</head>
<body>
<a class="salta" href="#contenuto">Vai al contenuto</a>
{'' if cinema else '<header>' + testata(nome) + '</header>'}
<main id="contenuto">{corpo}</main>
{PIEDE}
{menu()}
<script src="sito.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, nome), 'w', encoding='utf-8').write(doc)


def tessere(escludi='', filmati=True):
    if filmati:
        return '<div class="aree">' + ''.join(f'<a href="area-{k}.html" style="--c:var({c})"{" class=chiara" if ch else ""}>{video(v, a)}<span><b>{n}</b>{d}</span></a>' for k, n, c, ch, v, a, d in AREE) + '</div>'
    return '<div class="altre">' + ''.join(f'<a href="area-{k}.html" style="--c:var({c})"{" class=chiara" if ch else ""}><img src="video/{v}.webp" width="1280" height="720" alt="" loading="lazy"><span>{n}</span></a>' for k, n, c, ch, v, *_ in AREE if k != escludi) + '</div>'


RACCOLTA = [
    ('ferro-1893', 'Pubblicità in bianco e nero del Ferro Malesci', 1017, 1500, 'Ferro Malesci, pubblicità del 1893'),
    ('aminomal', 'Tre confezioni di Aminomal', 1000, 1000, 'Aminomal'),
    ('cartolina-1907', 'Cartolina postale dell’Iperbiotina Malesci scritta a mano', 1000, 671, 'Cartolina dell’Iperbiotina, 1907'),
    ('lavoratrici', 'Lavoratrici con cuffia e camice ai banchi', 1000, 998, 'Al lavoro in Malesci'),
    ('pectamol', 'Manifesto dello sciroppo Pectamol', 838, 1309, 'Manifesto del Pectamol'),
    ('medaglia', 'Medaglia in rame con scritte del Ferro Malesci', 1000, 1000, 'Medaglia del Ferro Malesci'),
    ('fillina', 'Confezioni di Jodo-metil-fillina, Canfofillina e Uabafillina', 1000, 1000, 'Jodo-metil-fillina, Canfofillina, Uabafillina'),
    ('stand', 'Stand fieristico con insegna Malesci', 1500, 1103, 'Lo stand Malesci'),
    ('iperbiotina', 'Pubblicità in spagnolo dell’Iperbiotina', 1000, 1450, 'Iperbiotina, pubblicità in spagnolo'),
    ('ritmocor', 'Confezioni di Aminomal, Coroxin e Ritmocor', 1000, 1000, 'Aminomal, Coroxin, Ritmocor'),
    ('aminofillina', 'Confezioni di Aminofillina su fondo azzurro', 427, 629, 'Aminofillina'),
    ('sciroppi', 'Confezioni di Pectamol, Aricodil e Jodo-metil-fillina', 615, 611, 'Pectamol, Aricodil, Jodo-metil-fillina'),
    ('il-farmacista', 'Rivista Il Farmacista con la pubblicità dell’Aminofillina', 431, 629, 'L’Aminofillina sulla rivista «Il Farmacista»'),
]


PASSI = [
    ('Circa 4 anni', 'Ricerca preclinica', 'In laboratorio si individua la malattia da curare e si studiano nuove molecole.', 'provette', 'Due ricercatori al lavoro tra microscopio e provette'),
    ('Circa 6 anni', 'Sviluppo clinico', 'Tre fasi di test verificano il farmaco, cercano il giusto dosaggio e ne controllano l’efficacia su gruppi sempre più ampi.', 'medico', 'Un medico ascolta una paziente'),
    ('1-2 anni', 'Autorizzazione', 'Le autorità di ogni paese decidono se il farmaco può essere prodotto e messo in commercio.', 'fascicolo', 'Due persone controllano i fogli di un fascicolo'),
    ('Sempre', 'Farmacovigilanza', 'Il farmaco arriva in farmacia e resta sotto osservazione. Ogni segnalazione viene raccolta e analizzata.', 'farmacista', 'Un farmacista parla con una cliente'),
]


def percorso(testo, extra=''):
    li = ''.join(f'<li>{video(v, a)}<div><p class="tempo">{t}</p><div><h3>{n}</h3><p>{x}</p></div></div></li>' for t, n, x, v, a in PASSI)
    return (f'<section class="sez percorso"><div class="fermo"><h2>Tra milioni di molecole, una sola diventa un farmaco.</h2>{testo}{extra}'
            f'<p class="nota">Tempi pubblicati dal Gruppo Menarini.</p></div><ol>{li}</ol></section>')


def striscia(*nomi):
    f = {x[0]: x for x in RACCOLTA}
    return ('<div class="striscia" tabindex="0" role="region" aria-label="Immagini dell’archivio storico">' + ''.join(foto(*f[n]) for n in nomi)
            + '<a class="fine" href="archivio.html">Vedi tutto l’archivio</a></div>')


def porte():
    def porta(classe, titolo, testo, voci): return f'<div class="{classe}"><div><h2>{titolo}</h2><p>{testo}</p></div><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in voci) + '</ul></div>'
    return ('<section class="porte">' + porta('tinta', 'Per i pazienti', 'Capire una malattia, segnalare un effetto collaterale.', [('segnala.html', 'Segnala un effetto collaterale'), ('aree-terapeutiche.html', 'Informazioni sulle patologie'), (S + 'pazienti-salute.html', 'I film su allergia e reflusso'), ('contatti.html', 'Scrivi o telefona')])
            + porta('scuro', 'Per medici e farmacisti', 'Sicurezza dei farmaci, regole e informazione scientifica.', [('farmacovigilanza.html', 'Farmacovigilanza'), ('certificazione.html', 'Informazione scientifica certificata'), ('trasparenza.html', 'Trasparenza e codice EFPIA'), ('privacy.html', 'Informative per medici e farmacisti')]) + '</section>')


# ------------------------------------------------------------------ home
home = f'''<div class="cinema">{video('banco', 'Una farmacista d’altri tempi consegna una boccetta a una cliente, al banco')}{testata('index.html', True)}
<div class="sopra"><h1>Nati al banco di&nbsp;una&nbsp;farmacia.</h1><div><p>Firenze, 1850. Pietro Malesci apre una drogheria e farmacia in Borgo Santi Apostoli. Da quella bottega nasce un istituto farmaceutico.</p>{bottoni(('storia.html', 'La nostra storia'), ('aree-terapeutiche.html', 'Le aree terapeutiche'))}</div></div></div>
<section class="sez"><div class="due centro"><figure class="bottega"><img src="archivio/bottega.webp" width="552" height="413" alt="Interno della farmacia Malesci, con gli scaffali pieni di boccette e la scritta Iperbiotina Malesci sul banco"><figcaption>La farmacia Malesci. Sul banco, la scritta dell’Iperbiotina, il ricostituente della casa.</figcaption></figure>
<div><h2>Il nostro banco era questo.</h2><div class="testo grande"><p>Pietro era un chimico farmacista. Nel 1896 suo figlio Carlo apre accanto alla bottega un’officina farmaceutica, per preparati galenici e specialità medicinali.</p><p>Da lì arrivano i farmaci per il cuore e per il respiro, e una sede nuova a Campo di Marte.</p></div></div></div></section>
<section class="sez nebbia arc"><div class="capo"><h2>Un secolo di scatole, manifesti e medaglie.</h2><div class="frecce" hidden><button type="button" aria-label="Immagini precedenti"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 4l-8 8 8 8"/></svg></button><button type="button" aria-label="Immagini successive"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 4l8 8-8 8"/></svg></button></div></div>
{striscia('ferro-1893', 'medaglia', 'iperbiotina', 'cartolina-1907', 'lavoratrici', 'aminofillina', 'pectamol', 'fillina', 'stand')}
<p class="nota" style="margin-top:22px">Materiali storici. Le indicazioni che vi si leggono appartengono alla loro epoca e non descrivono medicinali in commercio.</p></section>
<section class="fascia">{video('arno', 'L’Arno e il Ponte Vecchio in controluce')}<div><h2>Due volte abbiamo ricominciato.</h2><div class="date"><div><h3>Settembre 1943</h3><p>La sede di Campo di Marte è appena finita quando i bombardamenti la distruggono. La produzione torna in Borgo Santi Apostoli.</p></div><div><h3>Novembre 1966</h3><p>L’alluvione entra negli stabilimenti e nei laboratori, vicino a Santa Maria Novella. Dirigenti, ricercatori, impiegati e operai li rimettono in funzione insieme.</p></div></div></div></section>
<section class="sez"><div class="capo"><h2>Sette aree terapeutiche, a fianco dei medici.</h2><p class="grande">Lavoriamo sulle patologie più diffuse, quelle che entrano nella vita quotidiana di chi ne soffre e della sua famiglia.</p></div>{tessere()}</section>
{porte()}
{percorso('<p class="grande">La ricerca cresce dentro il Gruppo Menarini, di cui facciamo parte dal 1978, con il lavoro di Menarini Ricerche.</p>', bottoni(('ricerca.html', 'Innovazione e ricerca')))}
<section class="sez"><div class="due"><h2>Competenza, etica, dedizione, collaborazione, apertura al nuovo.</h2><div class="testo grande"><p>Sono i valori che accompagnano Malesci da sempre. Li trovi nel codice etico, nella formazione dei nostri informatori scientifici e nella certificazione SGS sulle linee guida Farmindustria.</p><p><a href="valori.html">Valori, mission e vision</a><br><a href="etica.html">Etica e compliance</a><br><a href="certificazione.html">La certificazione</a></p></div></div></section>
<section class="meta inv">{video('microscopio', 'Una ricercatrice prende appunti al microscopio')}<div class="nebbia"><h2>Lavora con noi.</h2><p class="grande">Cerchiamo persone che vogliono misurarsi con obiettivi ambiziosi. Le posizioni aperte, anche per informatori scientifici, sono sul portale carriere.</p>{bottoni(('carriere.html', 'Carriere'))}</div></section>
<section class="fascia">{video('farmacia', 'Una farmacia di oggi: due farmacisti al banco con una cliente')}<div><h2>Dall’altra parte del banco c’è ancora una persona.</h2><p class="grande" style="margin-top:24px">Promuovere la salute e migliorare la qualità di vita è il nostro obiettivo dal 1850.</p></div></section>'''
pagina('index.html', 'Malesci | Nati al banco di una farmacia, Firenze 1850', 'Malesci Istituto Farmacobiologico: dal 1850 ricerca, produzione farmaceutica e informazione scientifica. La storia, le aree terapeutiche, la farmacovigilanza.', home, True)

# ------------------------------------------------------------------ azienda
pagina('chi-siamo.html', 'Chi siamo | Malesci', 'Malesci opera dal 1850 nella ricerca, nella produzione farmaceutica e nell’informazione scientifica.',
    etichetta('Dalla bottega all’istituto farmaceutico.', 'Un’azienda italiana che dal 1850 lavora nella ricerca, nella produzione farmaceutica e nell’informazione scientifica.', 'mortaio', 'Una mano pesta una preparazione in un mortaio', su='Chi siamo')
    + f'''<section class="sez">{sezione('Cosa facciamo', '<p>Il nostro obiettivo è promuovere la salute e migliorare la qualità di vita delle persone.</p><p>Negli anni abbiamo maturato una competenza approfondita in gastroenterologia, cardiologia e pneumologia. Oggi siamo presenti in sette <a href="aree-terapeutiche.html">aree terapeutiche</a>.</p>')}
</section>
<section class="meta">{IMG('stand', 'Stand Malesci in una fiera, con insegna luminosa', 1500, 1103)}<div class="nebbia"><h2>Con i medici.</h2><div class="testo"><p>Collaboriamo ogni giorno con la classe medica. Da questo lavoro sono nate riviste, corsi e iniziative di formazione che hanno diffuso conoscenza clinica e terapeutica, per gestire meglio le patologie più comuni.</p><p>Dedichiamo molte ore alla formazione dei nostri informatori scientifici, perché chi parla con un medico deve essere preparato.</p></div></div></section>
<section class="fascia">{video('pontevecchio', 'Il Ponte Vecchio e l’Arno visti dall’alto')}<div><h2>Siamo nati a due passi dal Ponte Vecchio.</h2><div class="date"><p class="grande">Borgo Santi Apostoli 18 è l’indirizzo della prima bottega. Oggi siamo a Bagno a Ripoli, alle porte di Firenze.</p><div>{bottoni(('storia.html', 'La nostra storia'), ('archivio.html', 'Archivio storico'))}</div></div></div></section>
<section class="sez">{sezione('Il Gruppo Menarini', '<p>Dal 1978 Malesci fa parte del Gruppo Menarini, fondato nel 1886 e presente oggi in 140 paesi.</p><p><a href="https://www.menarini.com/it-it.html">Visita il sito del Gruppo</a></p>')}
{sezione('Per approfondire', documenti(('valori.html', 'Valori, mission e vision', ''), ('etica.html', 'Etica e compliance', ''), ('certificazione.html', 'Certificazione SGS Farmindustria', ''), ('carriere.html', 'Carriere', '')))}</section>''')

pagina('valori.html', 'Valori, mission e vision | Malesci', 'I valori di Malesci, la mission e la vision.',
    etichetta('Ciò che ci tiene insieme.', 'Più di 280 persone lavorano ogni giorno per garantire ai pazienti soluzioni terapeutiche di alto livello.', 'flaconi', 'Mani sistemano flaconi di vetro su un banco di farmacia', '--petrolio', su='Valori, mission e vision')
    + f'''<section class="meta">{IMG('lavoratrici', 'Lavoratrici con cuffia e camice ai banchi della Malesci', 1000, 998)}<div><h2>I nostri valori.</h2><ul class="valori"><li>Competenza professionale</li><li>Eticità</li><li>Dedizione al lavoro</li><li>Spirito di collaborazione</li><li>Apertura all’innovazione</li></ul><p class="testo" style="margin-top:26px">Premiamo il merito e il lavoro in team. Rispetto e condivisione valgono a tutti i livelli.</p></div></section>
<section class="sez nebbia">{sezione('Mission', '<p class="grande">Unire i risultati della ricerca scientifica alla diffusione della conoscenza sulle patologie e sui farmaci, in dialogo continuo con la classe medica.</p><p>Ascoltiamo i cambiamenti del mercato e adottiamo sempre comportamenti etici, nel pieno rispetto delle regole.</p><p>Verso i pazienti questa responsabilità ha due forme: standard elevati di qualità e sicurezza nella produzione, e il controllo costante di eventuali effetti avversi. È la base della nostra <a href="farmacovigilanza.html">farmacovigilanza</a>.</p>')}</section>
<section class="fascia">{video('mare', 'Una coppia cammina abbracciata verso le dune')}<div><h2>Essere il partner ideale per il medico e per il paziente.</h2><p class="grande" style="margin-top:24px;max-width:46ch">È la nostra vision. Guardiamo al futuro con le nostre competenze tecniche e le nostre risorse, per rispondere al crescente bisogno di salute del Paese.</p></div></section>''')


def anno(a, titolo, testo, figura='<div></div>'):
    return f'<section class="anno" id="{ancora(a)}"><h2 class="gr">{a}</h2><div class="testo"><h3 style="margin-top:0">{titolo}</h3>{testo}</div>{figura}</section>'


def clip(n, a): return f'<figure>{video(n, a)}</figure>'


pagina('storia.html', 'La storia di Malesci, dal 1850', 'Dalla drogheria e farmacia di Pietro Malesci in Borgo Santi Apostoli a oggi.',
    etichetta('Una bottega in Borgo Santi Apostoli.', 'Comincia al numero 18, a Firenze, nel 1850.', 'bilancia', 'Una bilancia da farmacista sul banco', '--prugna', su='La nostra storia')
    + indice('1850', '1896', '1943', '1946', '1966', 'Anni ’60', '1978', '1990', '2005', '2012', '2019', '2025')
    + anno('1850', 'Drogheria e farmacia', '<p>Al numero 18 di Borgo Santi Apostoli apre la bottega di Pietro Malesci, chimico farmacista con spiccate capacità imprenditoriali e uno sguardo lungo. Da quella porta comincia tutto.</p>', foto('bottega', 'Interno della farmacia Malesci', 552, 413))
    + anno('1896', 'L’officina di Carlo', '<p>Carlo, figlio di Pietro, inaugura un’officina farmaceutica accanto alla vecchia bottega. Si affinano le tecniche per i preparati galenici e le specialità medicinali.</p><p>Tra queste c’è l’Iperbiotina Malesci, un tonico ricostituente che si diffonde in Italia e in America Latina.</p>', foto('iperbiotina', 'Pubblicità in spagnolo dell’Iperbiotina Malesci, con il ritratto di una donna', 1000, 1450, 'Pubblicità in lingua spagnola dell’Iperbiotina'))
    + anno('1943', 'La sede distrutta', '<p>La scelta di produrre farmaci per le malattie cardiovascolari porta a costruire una nuova sede a Campo di Marte. È appena completata quando i bombardamenti di settembre la distruggono.</p><p>Negli anni seguenti si continua a produrre in Borgo Santi Apostoli.</p>', clip('firenze', 'Firenze vista dalle colline'))
    + anno('1946', 'Il respiro', '<p>Malesci registra per la prima volta in Italia un preparato xantinico, l’aminofillina. Con i suoi derivati diventerà un farmaco fondamentale nel trattamento delle crisi asmatiche.</p>', foto('aminofillina', 'Confezioni d’epoca di Aminofillina', 427, 629))
    + f'''<section class="fascia" id="1966">{video('arno', 'L’Arno e il Ponte Vecchio in controluce')}<div><h2>1966, l’acqua nei laboratori.</h2><div class="date"><p class="grande">A novembre l’alluvione di Firenze colpisce gli stabilimenti e i laboratori di ricerca, da alcuni anni vicino alla stazione di Santa Maria Novella.</p><p class="grande">Tutti si danno da fare, dai dirigenti ai ricercatori, dagli impiegati agli operai. L’azienda riparte presto.</p></div></div></section>'''
    + anno('Anni ’60', 'Scienza da condividere', '<p>L’azienda consolida il suo ruolo in cardiologia e pneumologia. Promuove la rivista «Cardiologia pratica» e «Le giornate scientifiche Malesci», e brevetta nuove molecole, tra cui antiaritmici e teofilline.</p>', foto('stand', 'Stand Malesci in una fiera, con insegna luminosa', 1500, 1103))
    + anno('1978', 'Con Menarini', '<p>Malesci si collega al Gruppo Menarini, primo gruppo farmaceutico in Italia e tra i più importanti a livello internazionale.</p>', clip('laboratorio', 'Due colleghi al microscopio in laboratorio'))
    + anno('1990', 'La gastroenterologia', '<p>Dagli anni Novanta il listino si arricchisce di nuove classi di farmaci. Tra queste gli inibitori della pompa protonica, per le patologie legate all’acidità.</p><p>Nel 2002 arriva il primo inibitore di seconda generazione.</p>', clip('cucina', 'Una famiglia prepara il pranzo in cucina'))
    + anno('2005', 'Il cuore, ancora', '<p>Malesci commercializza un sartano, un antagonista dell’angiotensina II, per l’ipertensione arteriosa.</p>', clip('pressione', 'Una persona misura la pressione al braccio, in casa'))
    + anno('2012', 'Le allergie', '<p>L’impegno in area respiratoria continua con un antistaminico per la rinite allergica e l’orticaria.</p>', clip('fiori', 'Rami di un albero in fiore'))
    + anno('2019', 'Una molecola Menarini', '<p>Arriva un beta bloccante di terza generazione, molecola di ricerca Menarini, indicato per l’ipertensione arteriosa e lo scompenso cardiaco.</p>', clip('coppia', 'Una coppia anziana passeggia in città'))
    + f'''<section class="fascia" id="2025">{video('duomo', 'La cupola del Duomo di Firenze dall’alto')}<div><h2>2025, centosettantacinque anni.</h2><div class="date"><p class="grande">Una storia costruita giorno dopo giorno da persone che hanno creduto nella scienza, nell’etica e nella cura.</p><div>{bottoni((S + '175-anniversario-malesci.html', 'Guarda il film dei 175 anni'), ('archivio.html', 'Archivio storico'))}</div></div></div></section>''')

pagina('archivio.html', 'Archivio storico | Malesci', 'Manifesti, confezioni, medaglie e fotografie dall’archivio Malesci.',
    etichetta('L’archivio storico.', 'Manifesti, confezioni, medaglie e fotografie di oltre un secolo di farmacia.', 'libri', 'Due farmacisti consultano vecchi libri sul banco', '--ocra', su='Azienda')
    + f'''<section class="sez"><p class="testo" style="margin-bottom:clamp(36px,4vw,64px)">Questi materiali sono documenti storici. Le indicazioni che vi si leggono appartengono alla loro epoca e non descrivono medicinali in commercio.</p><div class="raccolta">{''.join(foto(*f) for f in RACCOLTA)}</div></section>''')

# ------------------------------------------------------------------ aree terapeutiche
AVVISO = '<p class="nota" style="margin-top:44px">Fonte: Harrison, Principi di medicina interna, 16ª edizione. Queste informazioni non sostituiscono il parere del medico. Per sintomi, diagnosi e terapie rivolgiti al tuo medico curante.</p>'
pagina('aree-terapeutiche.html', 'Aree terapeutiche | Malesci', 'Le sette aree terapeutiche di Malesci.',
    f'''<section class="sez" style="padding-top:clamp(40px,5vw,80px)"><div class="capo"><h1>Sette aree terapeutiche.</h1><p class="grande">Per ognuna spieghiamo le patologie principali, i sintomi e quando parlarne con il medico.</p></div>{tessere()}</section>
<section class="sez nebbia">{sezione('Due film per capire meglio', documenti((S + 'pazienti-salute.html', 'Allergia stagionale', 'sul sito Malesci'), (S + 'pazienti-salute.html', 'Reflusso gastroesofageo', 'sul sito Malesci')))}</section>''')


def titolo_area(t):
    t = t[0] + t[1:].lower()
    for a, b in [('L’asma', 'L’asma'), ('La sindrome', 'La sindrome')]: t = t.replace(a, b)
    return t


SEGNALA = f'<section class="sez tinta riga"><h2>Un farmaco ti ha dato problemi?</h2><div><p class="grande">Parlane con il tuo medico. Puoi anche segnalarlo tu.</p>{bottoni(("segnala.html", "Come segnalarlo"))}</div></section>'
INTRO = {'allergologica': 'Cosa sono le allergie', 'antibiotica': 'Perché se ne parla', 'cardiovascolare': 'Ipertensione arteriosa', 'dolore': 'Cos’è il dolore'}
for k, n, c, ch, v, a, d in AREE:
    titoli = [titolo_area(t) if t else INTRO[k] for t, p in AREE_TESTI[k]]
    corpo = ''.join(sezione(t, paragrafi(p)) for t, (_, p) in zip(titoli, AREE_TESTI[k]))
    pagina(f'area-{k}.html', f'Area {n.lower()} | Malesci', f'{d}. Informazioni per i pazienti a cura di Malesci.',
        etichetta(f'Area {n.lower()}.', d + '.', v, a, c, ch, su='<a href="aree-terapeutiche.html">Aree terapeutiche</a>')
        + (indice(*titoli) if len(titoli) > 1 else '')
        + f'<section class="sez">{corpo}<div class="lungo"><div></div><div class="testo">{AVVISO}</div></div></section>{SEGNALA}<section class="sez nebbia"><h2 style="margin-bottom:34px">Le altre aree</h2>{tessere(k, False)}</section>')

# ------------------------------------------------------------------ farmaco
pagina('ricerca.html', 'Innovazione e ricerca | Malesci', 'La ricerca del Gruppo Menarini e il percorso di un farmaco, dal laboratorio alla farmacia.',
    etichetta('La ricerca, con Menarini.', 'L’impegno in ricerca e sviluppo è cresciuto nel tempo con Menarini Ricerche S.p.A., che riunisce ricercatori di primo piano in Italia e nel mondo.', 'ricercatrice', 'Una ricercatrice osserva al microscopio', su='Innovazione e ricerca')
    + percorso('')
    + f'''<section class="meta inv">{video('microscopio', 'Una ricercatrice prende appunti al microscopio')}<div class="nebbia"><h2>Oltre dieci anni di lavoro.</h2><p class="grande">Tanto serve per creare un nuovo farmaco. E dopo dieci anni la ricerca può dover ricominciare da capo.</p></div></section>
<section class="meta">{video('linea', 'Tubetti in fila su una macchina di riempimento')}<div><h2>Oltre un milione di analisi l’anno.</h2><p class="grande">Quando un farmaco è autorizzato, la qualità si verifica di continuo. Sono i controlli eseguiti ogni anno dal Gruppo Menarini.</p></div></section>
<section class="sez nebbia">{sezione('Informazione scientifica', '<p>L’informazione ai medici è costante, e accompagna il farmaco per tutta la sua vita. Le nostre procedure sono <a href="certificazione.html">certificate da SGS</a> secondo le linee guida Farmindustria.</p>')}{sezione('Le fonti', documenti((S + 'innovazione-ricerca.html', 'Infografica sul percorso del farmaco', 'sito Malesci'), ('https://www.menarini.com/it-it.html', 'Gruppo Menarini', 'menarini.com')))}</section>''')

PASSI_FV = ['<p>Una persona ha un problema legato a un farmaco.</p>', '<p>Lo riferisce al medico curante, all’autorità sanitaria o all’azienda. Il medico trasmette il caso all’autorità sanitaria e può contattare anche direttamente l’azienda.</p>',
    '<p>Ogni segnalazione che arriva in Malesci è presa in carico subito dalla Farmacovigilanza. Entra in una banca dati aziendale collegata a quella dell’EMA, l’Agenzia europea per i medicinali.</p>', '<p>Le informazioni raccolte sono analizzate di continuo, per individuare e prevenire i problemi di sicurezza.</p>']
pagina('farmacovigilanza.html', 'Farmacovigilanza | Malesci', 'Come Malesci controlla la sicurezza dei farmaci dopo l’immissione in commercio.',
    etichetta('Un farmaco si segue anche dopo.', 'Continuiamo a controllare la sicurezza dei farmaci quando sono già in commercio, dalla prescrizione all’assunzione e anche oltre.', 'medico', 'Un medico ascolta una paziente', '--verde', su='Farmacovigilanza', extra=bottoni(('segnala.html', 'Segnala un effetto collaterale')))
    + f'''<section class="sez">{sezione('Cos’è', '<p>La farmacovigilanza individua, valuta, comprende e previene i problemi di sicurezza legati a un farmaco.</p><p>Raccoglie le informazioni sulle sospette reazioni avverse da segnalazioni, letteratura e altre fonti, per tutti i farmaci commercializzati nel mondo da Menarini.</p><p>Nel Gruppo Menarini se ne occupano più di 200 persone, in maggioranza laureate in materie scientifiche, spesso medici.</p>')}
<section class="lungo"><h2>Cosa succede a una segnalazione</h2><ol class="fasi testo">{''.join(f'<li>{p}</li>' for p in PASSI_FV)}</ol></section>
{sezione('Chi può segnalare', '<p>Medici, farmacisti e infermieri. E anche i pazienti, o chi per loro: sono parte di questo sistema di controllo.</p>')}</section>
<section class="sez tinta"><div class="due centro"><h2>Segnala un effetto collaterale</h2><div><p class="grande">All’autorità sanitaria oppure a Malesci.</p>{bottoni((AIFA, 'AIFA'), ('segnala.html', 'Malesci'))}</div></div></section>
<section class="sez" lang="en">{sezione('In English', f'<p>Malesci monitors the safety of a drug even after it is marketed. Patients and healthcare professionals can report a side effect to the competent Health Authority or to the Company.</p><p><a href="{MODULO_EFFETTI}">Report a side effect to Malesci</a><br><a href="{AIFA}">Report to the Health Authority (AIFA)</a></p>')}</section>''')

pagina('segnala.html', 'Segnala un effetto collaterale | Malesci', 'Come segnalare un sospetto effetto collaterale a Malesci o all’AIFA.',
    etichetta('Segnala un effetto collaterale.', 'Puoi farlo come paziente o come operatore sanitario.', 'farmacista', 'Un farmacista parla con una cliente', '--verde', su='<a href="farmacovigilanza.html">Farmacovigilanza</a>', extra=bottoni((MODULO_EFFETTI, 'Apri il modulo Malesci'), (AIFA, 'Segnala all’AIFA')))
    + f'''<section class="sez">{sezione('Se stai male adesso', '<p class="grande">Contatta subito il tuo medico. In caso di emergenza chiama il <a href="tel:112">112</a>.</p>')}
{sezione('Cosa tenere a portata di mano', '<h3 style="margin-top:0">Il farmaco</h3><p>Nome, forma farmaceutica, dosaggio e modalità di assunzione.</p><h3>Il problema</h3><p>Cosa è successo e quando.</p><h3>Il paziente</h3><p>Iniziali di nome e cognome, data di nascita, età o gruppo di età.</p>')}
{sezione('Per telefono', '<p>Centralino Malesci, <a href="tel:+3905564941">055 64941</a>.</p>')}
{sezione('I tuoi dati', f'<p>I dati che comunichi, anche quelli sulla salute, sono trattati per gli adempimenti di farmacovigilanza. <a href="{S}privacy/informativa-privacy-sul-trattamento-dei-dati-di-farmacovigilanza.html">Leggi l’informativa</a></p>')}</section>''')

# ------------------------------------------------------------------ responsabilità
pagina('etica.html', 'Etica e compliance | Malesci', 'Codice etico, modello organizzativo 231 e canali di segnalazione di Malesci.',
    etichetta('Integrità ed etica in ciò che facciamo.', 'Sono la nostra forza, verso medici, pazienti, istituzioni, dipendenti e fornitori.', 'firenze', 'Firenze vista dalle colline', '--petrolio', su='Etica e compliance')
    + indice('Il codice etico', 'Il modello 231', 'Segnalazioni', 'Documenti')
    + f'''<section class="sez">{sezione('Il codice etico', '<p>Lavoriamo in un settore complesso, che comporta una grande responsabilità sociale e morale. Per questo ci fondiamo su eticità, trasparenza, correttezza negli affari, qualità professionale e orientamento al servizio.</p><p>Il codice etico mette per iscritto questi principi. Ogni dipendente è tenuto a rispettarlo e a farlo rispettare.</p>')}
{sezione('Il modello 231', '<p>Abbiamo adottato il Modello di organizzazione, gestione e controllo previsto dal D.Lgs. 231/2001 e lo teniamo aggiornato. Un Organismo di Vigilanza autonomo ne controlla il funzionamento e l’osservanza.</p>')}
<section class="lungo" id="segnalazioni"><h2>Segnalare una violazione</h2><div><p class="testo">Puoi scrivere all’Organismo di Vigilanza se pensi che ci sia stata una violazione del modello o un illecito rilevante per il D.Lgs. 231/2001. La segnalazione è gestita con la massima riservatezza e chi la fa in buona fede è protetto da ogni ritorsione.</p><dl class="rec" style="margin-top:34px"><div><dt>Email</dt><dd><a href="mailto:odvmalesci@malesci.it">odvmalesci@malesci.it</a></dd></div><div><dt>PEC</dt><dd><a href="mailto:odvmalesci@legalmail.it">odvmalesci@legalmail.it</a></dd></div></dl><p class="testo">Per posta: Organismo di Vigilanza, Malesci Istituto Farmacobiologico S.p.A., Via Lungo l’Ema 7, 50012 Bagno a Ripoli (FI).</p></div></section>
{sezione('Documenti', documenti((DAM + '1/Malesci_CodiceEtico_0807217807036580168210059.pdf', 'Codice etico', 'PDF'), (DAM + 'assets/documents/malesci_code-of-ethics_eng_0.pdf', 'Code of Ethics', 'PDF, inglese'), (DAM + '1/Malesci_ParteGenerale_2104212914220218634571542.pdf', 'Principi generali di comportamento', 'PDF'), (DAM + 'assets/documents/malesci_general-principles-of-conduct_eng_0.pdf', 'General Principles of Conduct', 'PDF, inglese'), (DAM + '1/cod%20deontologico%202025-FEBBRAIO.pdf', 'Codice deontologico Farmindustria', 'PDF'), (S + '231complianceoda.html', 'Clausola 231 per i fornitori', 'sito Malesci'), ('https://www.menarini.com/it-it/chi-siamo/business-ethics-compliance.html', 'Business Ethics e Codice di condotta globale', 'menarini.com')))}</section>''')

pagina('trasparenza.html', 'Trasparenza | Malesci', 'I rapporti tra Malesci, operatori e organizzazioni sanitarie secondo il Codice EFPIA.',
    etichetta('Trasparenza.', 'Pubblichiamo i dati sui rapporti tra Malesci, gli operatori sanitari e le organizzazioni sanitarie, e quelli su ricerca e sviluppo.', 'carte', 'Un uomo legge dei documenti a un tavolo di riunione', '--ocra', su='<a href="etica.html">Etica e compliance</a>')
    + indice('Il report', 'Come collaboriamo con i medici', 'Le regole', 'Come leggere i dati')
    + f'''<section class="sez">{sezione('Il report', '<p>I dati riferiti al 2025 sono disponibili dal 30 giugno. Li pubblichiamo secondo il Codice sulla disclosure di Farmindustria, che attua il Codice EFPIA, la federazione europea delle industrie farmaceutiche.</p>' + bottoni((S + 'etica-e-compliance/efpia-transparency-code.html', 'Consulta il report')))}
{sezione('Come collaboriamo con i medici', '<ul><li>Ricerca e sviluppo di nuovi farmaci, con studi in ospedali, università e strutture sanitarie pubbliche e private</li><li>Consulenze scientifiche</li><li>Seminari e convegni scientifici</li><li>Supporto a congressi e corsi ECM organizzati da strutture pubbliche, università, società scientifiche e provider accreditati</li></ul>')}
{sezione('Le regole', '<p>Questi rapporti seguono norme nazionali e internazionali e il codice deontologico di Farmindustria, con controlli affidati a organismi terzi.</p>')}
{sezione('Come leggere i dati', '<ul><li>Gli importi sono in euro, al netto dell’IVA e al lordo della ritenuta d’acconto.</li><li>Gli importi seguono il principio contabile di competenza.</li><li>I dati dei singoli professionisti sono pubblicati con il loro consenso. Tutti gli altri sono in forma aggregata.</li><li>Sono compresi i trasferimenti di valore dalle filiali del Gruppo verso soggetti italiani.</li></ul>')}</section>''')

pagina('certificazione.html', 'Certificazione SGS Farmindustria | Malesci', 'La certificazione SGS delle procedure di informazione scientifica di Malesci.',
    etichetta('Informazione scientifica certificata.', 'SGS ha verificato le nostre procedure di informazione scientifica secondo le linee guida Farmindustria.', 'fascicolo', 'Due persone controllano i fogli di un fascicolo', '--prugna', su='<a href="etica.html">Etica e compliance</a>')
    + f'''<section class="sez"><div class="due"><dl class="rec"><div><dt>Certificato</dt><dd>IT14/0165</dd></div><div><dt>Riferimento</dt><dd>Linee guida Farmindustria, edizione 2022</dd></div><div><dt>Valido dal</dt><dd>25 febbraio 2026</dd></div><div><dt>Fino al</dt><dd>24 febbraio 2027</dd></div><div><dt>Certificati dal</dt><dd>26 febbraio 2014</dd></div><div><dt>Emissione</dt><dd>13</dd></div></dl>
<div class="testo"><p>Il certificato riguarda le procedure con cui portiamo l’informazione scientifica ai medici e la loro conformità al Codice deontologico Farmindustria.</p>{bottoni((DAM + 'assets/documents/SGS_Farmindustria_IT140165_IT.pdf', 'Apri il certificato (PDF)'))}</div></div></section>''')

pagina('fair-play.html', 'Premio Internazionale Fair Play Menarini | Malesci', 'Il Premio Internazionale Fair Play Menarini, dal 1997.',
    etichetta('Fair Play Menarini.', 'Dal 1997 il premio internazionale mette in luce il lato migliore dello sport: gioco corretto, rispetto dell’avversario, non violenza e non discriminazione.', 'sport', 'Due squadre si danno la mano sul campo', '--verde', su='Responsabilità', extra=bottoni(('https://www.fairplaymenarini.com/', 'Vai al sito del premio')))
    + f'''<section class="sez">{sezione('Perché Menarini', '<p>Il premio è nato per far riflettere i giovani sul valore di vincere con le proprie forze, nel rispetto delle regole. Il Gruppo Menarini si riconosce in questi principi e nell’ultimo decennio ha legato il proprio nome al premio.</p>')}
{sezione('Chi viene premiato', '<p>I grandi campioni e chi si nota meno: studenti che eccellono nello sport e nello studio, atleti che in un momento difficile hanno teso la mano all’avversario, giornalisti che raccontano lo sport con garbo e rispetto.</p>')}
{sezione('Gli ambasciatori', '<p>Tra gli ambasciatori del premio ci sono Zico, Valentina Vezzali, Gabriel Batistuta, Giancarlo Fisichella, Carolina Kostner, George Weah, i fratelli Abbagnale e Giusy Versace.</p>')}</section>''')

INFO = [('informativa-privacy', 'Privacy policy del sito'), ('cookie-policy', 'Cookie policy'), ('informativa-privacy-classe-medica', 'Informativa per la classe medica'), ('informativa-privacy-ai-farmacisti', 'Informativa per i farmacisti'), ('informativa-privacy-per-gli-utenti-del-centralino', 'Informativa per chi chiama il centralino'), ('informativa-privacy-per-gli-utenti-di-social-network', 'Informativa per gli utenti dei social network'), ('informativa-privacy-sul-trattamento-dei-dati-di-farmacovigilanza', 'Dati di farmacovigilanza'), ('informativa-privacy-sul-trattamento-dei-dati-di-vigilanza-sui-prodotti-non-farmaceutici', 'Vigilanza sui prodotti non farmaceutici'), ('Netiquette', 'Netiquette')]
pagina('privacy.html', 'Privacy | Malesci', 'Le informative privacy di Malesci.',
    f'''<section class="sez" style="padding-top:clamp(40px,5vw,80px)"><div class="capo"><h1>Privacy.</h1><p class="grande">Tutte le informative, divise per chi sei e per come ci contatti.</p></div>
{sezione('Informative', documenti(*[(f'{S}privacy/{u}.html', t, 'sito Malesci') for u, t in INFO]))}
{sezione('Titolare e DPO', '<p>Il titolare del trattamento è Malesci Istituto Farmacobiologico S.p.A., Via Lungo l’Ema 7, 50012 Bagno a Ripoli (FI).</p><p>Il responsabile della protezione dei dati risponde a <a href="mailto:dpo@menarini.com">dpo@menarini.com</a>.</p>')}</section>''')

# ------------------------------------------------------------------ carriere e contatti
pagina('carriere.html', 'Carriere | Malesci', 'Lavorare in Malesci: posizioni aperte e candidature.',
    etichetta('Il prossimo nome della nostra storia.', 'Cerchiamo persone che vogliono misurarsi con obiettivi ambiziosi, in un ambiente dinamico.', 'laboratorio', 'Due colleghi al microscopio in laboratorio', '--giallo', 1, su='Carriere', extra=bottoni((LAVORO, 'Posizioni aperte')))
    + f'''<section class="sez">{sezione('Come candidarsi', f'<p>Le offerte di lavoro sono sul portale carriere del Gruppo Menarini, già filtrato su Malesci. Scegli la posizione e compila il modulo.</p><p>Vuoi diventare informatore scientifico? La candidatura passa dalla <a href="{LAVORO}">stessa pagina</a>.</p><p>Le ricerche sono rivolte a persone di ogni genere.</p>')}
{sezione('Attenzione alle false offerte', '<p>Alcune persone si presentano come dipendenti o intermediari di Malesci e propongono lavori inesistenti, spesso con urgenza e tramite email o messaggi.</p><p>Non chiediamo mai denaro in cambio di un colloquio o di un’assunzione. Se ricevi una proposta sospetta, non rispondere, avvisaci e segnalala alla polizia.</p>')}</section>
<section class="meta">{video('microscopio', 'Una ricercatrice prende appunti al microscopio')}<div class="nebbia"><h2>Cosa conta qui.</h2><p class="grande">Merito, lavoro in team, rispetto e condivisione a tutti i livelli.</p>{bottoni(('valori.html', 'I nostri valori'))}</div></section>''')

pagina('contatti.html', 'Contatti | Malesci', 'Indirizzo, telefono e moduli di contatto di Malesci.',
    etichetta('Parliamone.', 'Siamo a Bagno a Ripoli, alle porte di Firenze.', 'pontevecchio', 'Il Ponte Vecchio e l’Arno visti dall’alto', su='Contatti', extra=bottoni(('tel:+3905564941', 'Chiama lo 055 64941')))
    + f'''<section class="sez"><div class="due"><dl class="rec"><div><dt>Centralino</dt><dd><a href="tel:+3905564941">055 64941</a></dd></div><div><dt>Fax</dt><dd>055 645599</dd></div><div><dt>Sede</dt><dd>Via Lungo l’Ema 7<br>50012 Bagno a Ripoli (FI)</dd></div><div><dt>Come arrivare</dt><dd><a href="https://www.google.com/maps/search/?api=1&amp;query=Malesci+Via+Lungo+l%27Ema+7+Bagno+a+Ripoli">Apri la mappa</a></dd></div></dl>
<div><h2 style="font-size:clamp(32px,3.1vw,52px)">Di cosa hai bisogno?</h2>{documenti((MODULO_CONTATTI, 'Scrivere a Malesci', 'modulo'), ('segnala.html', 'Segnalare un effetto collaterale', ''), ('carriere.html', 'Candidarmi', ''), ('etica.html#segnalazioni', 'Segnalare una violazione', ''), ('privacy.html', 'Esercitare i miei diritti sulla privacy', ''))}</div></div></section>''')

for f, o in (('malesci.css', 'stile.css'), ('malesci.js', 'sito.js')):
    open(os.path.join(OUT, o), 'w', encoding='utf-8').write(open(os.path.join(QUI, f), encoding='utf-8').read().replace('RADfont', 'font'))
