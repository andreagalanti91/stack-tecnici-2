"""Metalfin, Barberino Tavarnelle: sito istituzionale. Lancia: python3 _generatore/completi/metalfin.py
Fonti, immagini e dati da confermare: metalfin.md"""
import json, os
from telaio import Sito, QUI, ico, campo, h

leggi = lambda f: open(os.path.join(QUI, f), encoding='utf-8').read()
WP = 'https://www.metalfin-italy.it/wp-content/uploads/'
SEGN = 'https://segnalazioni.metalfin-italy.it/#/'
RJC = 'https://responsiblejewellery.com/?p=65424'
MAPPA = 'https://www.google.com/maps/search/?api=1&amp;query=Metalfin+Via+Leonardo+da+Vinci+61+Sambuca+Barberino+Tavarnelle'
MAPPAB = 'https://www.google.com/maps/search/?api=1&amp;query=Via+Antonio+Canova+26+Bologna'

# chiave, nome, da dove arriva, che cosa si cerca di solito
MATERIALI = [
 ('rottami', 'Rottami e verghe di oreficeria', 'Laboratori orafi, negozi, compro oro', 'Oro, argento, platino, palladio'),
 ('ceneri', 'Ceneri e spazzature orafe', 'Laboratori orafi e argentieri', 'Oro, argento, platino, palladio'),
 ('dentali', 'Scarti dentali', 'Dentisti e laboratori odontotecnici', 'Oro, platino, palladio, argento'),
 ('soluzioni', 'Soluzioni e fanghi', 'Galvaniche e reparti di finitura', 'Oro, argento, palladio'),
 ('crogioli', 'Crogioli e scorie di fusione', 'Laboratori orafi e fonderie', 'Oro, argento, platino'),
 ('catalizzatori', 'Catalizzatori esausti', 'Industria chimica, petrolchimica e farmaceutica', 'Platino, palladio'),
 ('marmitte', 'Marmitte catalitiche', 'Recupero auto e officine', 'Platino, palladio'),
 ('elettronici', 'Scarti elettronici', 'Produzione e recupero di schede e contatti', 'Oro, argento, palladio')]
FINITURA = [('galvanica', 'Prodotti per galvanica', 'Bagni decorativi e funzionali, pretrattamenti, passivazioni.', 'img01', 1),
 ('paste-abrasive', 'Paste abrasive', 'Liquide e solide, dal taglio alla super brillantatura.', 'paste', 0),
 ('dischi-cotone-sisal', 'Dischi in cotone e sisal', 'A fogli, plissettati, ventilati, ondulati, trapuntati.', 'dischi', 0),
 ('tessuto-non-tessuto', 'Tessuto non tessuto', 'Dischi, dischi ventilati, flap e ruote.', 'tnt', 0)]
PESI = [1000, 500, 250, 100, 50, 25, 20, 10, 5]
TITOLI = {'oro': [750, 585, 375, 916], 'argento': [925, 800], 'platino': [950, 900, 850], 'palladio': [950, 500]}
MENU = [('Azienda', 'azienda/'), ('Recupero e affinazione', 'recupero-affinazione/'), ('Analisi', 'analisi/'), ('Metalli e lingotti', 'metalli-lingotti/'),
        ('Finitura', None, [(n, f'finitura/{k}/', '') for k, n, *_ in FINITURA]), ('Filiera responsabile', 'filiera-responsabile/')]
MENU_EN = [('Recovery', 'en/#recovery'), ('Assay', 'en/#assay'), ('Metals and bars', 'en/#metals'), ('Responsible sourcing', 'en/#sourcing'), ('Contacts', 'en/#contacts')]

def piede(s):
    l = lambda v: ''.join(f'<li><a href="{s.u(p) if not p.startswith("http") else p}"{" target=_blank rel=noopener" if p.startswith("http") else ""}>{t}</a></li>' for t, p in v)
    en = s.lang == 'en'
    a = ('Services', [('Recovery and refining', 'en/#recovery'), ('Sampling and assay', 'en/#assay'), ('Metals and bars', 'en/#metals')]) if en else \
        ('Servizi', [('Recupero e affinazione', 'recupero-affinazione/'), ('Campionamento e analisi', 'analisi/'), ('Metalli e lingotti', 'metalli-lingotti/'), ('Prodotti per la finitura', 'finitura/')])
    b = ('Company', [('Responsible sourcing', 'en/#sourcing'), ('Whistleblowing', SEGN), ('Italian website', '')]) if en else \
        ('Azienda', [('Chi siamo', 'azienda/'), ('Filiera responsabile', 'filiera-responsabile/'), ('Segnalazioni', SEGN), ('Contatti', 'contatti/')])
    return f"""<footer><div class="largo"><div class="griglia">
<div><a class="logo" href="{s.u('en/' if en else '')}">Metalfin</a><address>Via Leonardo da Vinci 61-63, Sambuca<br>50028 Barberino Tavarnelle (Firenze)<br>Via Antonio Canova 26, Bologna</address></div>
<div><h2>{a[0]}</h2><ul>{l(a[1])}</ul></div><div><h2>{b[0]}</h2><ul>{l(b[1])}</ul></div>
<div><h2>{'Contacts' if en else 'Contatti'}</h2><ul><li><a href="tel:+390552336998">055 2336998</a></li><li><a href="tel:+390516014040">051 6014040 (Bologna)</a></li><li><a href="mailto:info@metalfin-italy.it">info@metalfin-italy.it</a></li></ul></div>
</div><div class="fine"><span>Metalfin Srl, P. IVA e C.F. 04525770485, capitale sociale 120.000 euro i.v.</span><a href="{s.u('privacy/')}">Privacy e cookie</a></div></div></footer>"""

s = Sito('metalfin', 'Metalfin', '#7c1322', 'M', leggi('metalfin.css'), leggi('metalfin.js'), MENU, piede, lambda s: 'Metalfin',
         lambda s: f'<a class="lingua" href="{s.u("" if s.lang == "en" else "en/")}" lang="{"it" if s.lang == "en" else "en"}">{"Italiano" if s.lang == "en" else "English"}</a><a class="btn" href="{s.u("en/#contacts" if s.lang == "en" else "contatti/")}">{"Contact us" if s.lang == "en" else "Contatti"}</a>', 'schibsted.woff2',
         {'@type': 'Organization', 'name': 'Metalfin Srl', 'foundingDate': '1994-01-07', 'vatID': 'IT04525770485', 'telephone': '+39 055 2336998', 'email': 'info@metalfin-italy.it',
          'address': {'@type': 'PostalAddress', 'streetAddress': 'Via Leonardo da Vinci 61-63, Loc. Sambuca', 'postalCode': '50028', 'addressLocality': 'Barberino Tavarnelle', 'addressRegion': 'FI', 'addressCountry': 'IT'}})
u = s.u
img = lambda n, alt='', sizes='100vw', c='', **k: s.img(n, alt, sizes, c, **k)
btn = lambda p, t, c='': f'<a class="btn{" " + c if c else ""}" href="{u(p)}">{t}</a>'
va = lambda p, t: f'<a class="va" href="{u(p)}">{t}{ico("freccia")}</a>'
est = lambda url, t: f'<a href="{url}" target="_blank" rel="noopener">{t}</a>'
lista = lambda v, c='elenco': f'<ul class="{c}">' + ''.join(f'<li>{x}</li>' for x in v) + '</ul>'
dl = lambda v, c='dati': f'<dl class="{c}">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in v) + '</dl>'
passi = lambda v: '<ol class="passi">' + ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in v) + '</ol>'
def titolo(t, x, voci, extra=''): return f'<section class="largo titolo">{s.briciole(voci)}<h1>{t}</h1><p class="intro">{x}</p>{extra}</section>'
def capo(t, x=''): return f'<div class="capo"><h2>{t}</h2>{f"<p class=intro>{x}</p>" if x else ""}</div>'
def testfoto(n, alt): return f'<div class="testfoto">{img(n, alt, "100vw", subito=True)}</div>'
def invito(t, x, p='contatti/', b='Scriveteci'):
    return f'<section class="sez stretta grigia"><div class="largo invito"><div><h2>{t}</h2><p class="intro">{x}</p></div><div class="fila">{btn(p, b)}<a class="btn b" href="tel:+390552336998">055 2336998</a></div></div></section>'
def quattro(testi):
    alt = ('Granuli d’oro', 'Granuli d’argento', 'Limatura di platino', 'Limatura di palladio')
    return '<ul class="quattro">' + ''.join(f'<li>{img(f"metallo-{i+1}", alt[i], "(max-width:760px) 50vw, 25vw")}<div><h3>{n}</h3><p>{x}</p></div></li>' for i, (n, x) in enumerate(testi)) + '</ul>'
def calcolo():
    nomi = [('oro', 'Oro'), ('argento', 'Argento'), ('platino', 'Platino'), ('palladio', 'Palladio')]
    return f"""<div class="calc" data-calc='{json.dumps(TITOLI)}'><div class="com">
<fieldset><legend>Metallo</legend><div class="seg">{''.join(f'<label><input type="radio" name="c-met" value="{k}" data-nome="{n.lower()}"{" checked" if i == 0 else ""}><span>{n}</span></label>' for i, (k, n) in enumerate(nomi))}</div></fieldset>
<div class="campo"><label for="c-peso">Peso in grammi</label><input id="c-peso" data-peso inputmode="decimal" autocomplete="off" value="100" aria-describedby="c-peso-e"><span class="err" id="c-peso-e"></span></div>
<div><div class="campo"><label for="c-mill">Titolo in millesimi</label><input id="c-mill" data-mill inputmode="decimal" autocomplete="off" value="750" aria-describedby="c-mill-e"><span class="err" id="c-mill-e"></span></div>
<fieldset><legend class="sr">Titoli più comuni</legend><div class="seg" data-titoli></div></fieldset></div></div>
<div class="esce"><div><p>Metallo fino contenuto</p><output for="c-peso c-mill" aria-live="polite">75,00 g</output></div><div><div class="quota" style="--q:.75"><i></i></div><p class="leg"><span data-f></span><span data-l></span></p></div>
<p class="nota">È un conto teorico, peso per titolo. Il titolo vero del vostro materiale lo stabilisce l'analisi, e un lotto reale può contenere pietre, saldature e altri metalli.</p></div></div>"""
def film(): return f'<div class="film">{img("filmato", "", "(max-width:900px) 92vw, 760px")}<button type="button" class="btn">{ico("play")}Guarda il filmato su YouTube</button></div>'
def finitura(attiva=''):
    return '<ul class="quat">' + ''.join(f'<li><a href="{u(f"finitura/{k}/")}">{img(f, "", "(max-width:420px) 92vw, (max-width:980px) 46vw, 24vw", "pieno" if p else "")}<h3>{n}</h3><p>{x}</p></a></li>' for k, n, x, f, p in FINITURA if k != attiva) + '</ul>'
def docs(v): return '<ul class="docs">' + ''.join(f'<li><a href="{l}" target="_blank" rel="noopener">{ico("doc")}<span>{t}<small>{x}</small></span>{ico("freccia")}</a></li>' for t, x, l in v) + '</ul>'
def sedi(): return f"""<div class="sedi"><div><h3>Barberino Tavarnelle</h3><p>Sede e stabilimento<br>Via Leonardo da Vinci 61-63, loc. Sambuca<br>50028 Barberino Tavarnelle (Firenze)</p><p><a class="tel" href="tel:+390552336998">055 2336998</a></p><p>{est(MAPPA, 'Apri la mappa')}</p></div>
<div><h3>Bologna</h3><p>Filiale<br>Via Antonio Canova 26<br>Bologna</p><p><a class="tel" href="tel:+390516014040">051 6014040</a></p><p>Fax 051 6027430<br>{est(MAPPAB, 'Apri la mappa')}</p></div></div>"""
def registri(en=False):
    v = [('Bank of Italy register, professional gold operator', 'no. 5000377'), ('Italian register of gold buyers', 'OPO355'), ('RJC Code of Practices', '0000 5480'), ('RJC Chain of Custody', 'C0000 5483')] if en else \
        [('Operatore professionale in oro, Banca d’Italia', 'n. 5000377'), ('Registro operatori compro oro', 'OPO355'), ('Certificazione RJC Code of Practices', '0000 5480'), ('Certificazione RJC Chain of Custody', 'C0000 5483')]
    return f'<div class="largo">{dl(v, "reg")}</div>'
def apre(h1, x, b): return f"""<section class="apre"><picture><source media="(max-width:1100px)" srcset="{s.up}img/apertura-t.webp" width="1200" height="730"><img src="{s.up}img/apertura.webp" srcset="{s.up}img/apertura-m.webp 1200w, {s.up}img/apertura.webp 2400w" sizes="100vw" width="2400" height="1120" fetchpriority="high" alt="{'Gold filings next to a one kilogram Metalfin bar' if s.lang == 'en' else 'Limatura d’oro accanto a un lingotto Metalfin da un chilo'}"></picture>
<div class="t"><div class="largo"><div><h1>{h1}</h1><p class="intro">{x}</p><div class="fila">{b}</div></div></div></div></section>"""

# ------------------------------------------------------------------ Home
s.pagina('', "Metalfin, recupero e affinazione di metalli preziosi", "Dal 1994 recuperiamo, analizziamo e affiniamo oro, argento, platino e palladio per orafi, argentieri, odontotecnici e industria. Barberino Tavarnelle e Bologna.", lambda: f"""
{apre('Dalla polvere del&nbsp;banco al&nbsp;lingotto 999,9', 'Dal 1994 recuperiamo, analizziamo e affiniamo oro, argento, platino e palladio per chi li lavora ogni giorno.', btn('contatti/?r=recupero', 'Avete metallo da recuperare?') + btn('recupero-affinazione/', 'Come lavoriamo', 'b'))}
{registri()}
<section class="sez"><div class="largo duo"><div class="t ferma"><h2>Quello che resta sul banco ha ancora il suo valore</h2><p class="intro">Limature, ceneri, crogioli, bagni esausti: in quello che un laboratorio scarta il metallo prezioso c'è ancora. Noi lo separiamo e lo riportiamo alla purezza con cui si può tornare a lavorarlo.</p>{va('recupero-affinazione/','Tutti i materiali e le fasi')}{img('limatura','Una persona lima un anello sul banco da orafo','(max-width:900px) 92vw, 42vw','fg larga')}</div>
<ul class="mat">{''.join(f'<li><a href="{u("recupero-affinazione/#" + k)}"><h3>{n}</h3><p>{d}</p>{ico("freccia")}</a></li>' for k, n, d, _ in MATERIALI)}</ul></div></section>
<section class="fascia">{img('coppelle','Sei coppelle in ceramica porosa con il bottone di metallo rimasto dopo il saggio','(max-width:900px) 100vw, 50vw')}<div class="t"><h2>Al campionamento potete esserci anche voi</h2><p class="intro">Il valore di un lotto si decide quando si preleva il campione. Per questo il cliente può fare tutte le verifiche che vuole mentre lo preleviamo.</p><p>Poi il campione va in laboratorio, dove il contenuto si misura per coppellazione e assorbimento atomico.</p>{va('analisi/','Campionamento e analisi')}</div></section>
<section class="sez grigia"><div class="largo">{capo('Quanto fino c’è nel vostro metallo?','Scegliete il metallo, scrivete il peso e il titolo: il conto è lo stesso che si fa al banco.')}{calcolo()}</div></section>
<section class="sez" style="padding-bottom:clamp(36px,4vw,56px)"><div class="largo duo"><h2>Lingotti da&nbsp;5&nbsp;grammi a&nbsp;un&nbsp;chilo</h2><div class="t"><p class="intro">Li produciamo in nove pesi, anche per investitori privati. Alle aziende consegniamo il metallo in varie forme e quantità, in ogni parte del mondo e in condizioni di massima sicurezza.</p>{va('metalli-lingotti/','Acquisto e vendita di metalli')}</div></div></section>
<div class="formati">{img('formati','Nove lingotti d’oro Metalfin in fila, da 1000 a 5 grammi, in proporzione tra loro')}</div>
<section class="sez"><div class="largo">{capo('Per finire bene un gioiello','Accanto ai metalli forniamo i prodotti per lucidare, satinare e rivestire le superfici.')}{finitura()}</div></section>
<section class="sez grigia"><div class="largo duo inv centro">{film()}<div class="t"><h2>Tra Firenze e Siena, con una filiale a Bologna</h2><p class="intro">Forni, laboratorio e uffici sono alla Sambuca, nel comune di Barberino Tavarnelle.</p><p>Il filmato mostra lo stabilimento, i forni e le persone al lavoro.</p>{va('azienda/','Conoscere Metalfin')}</div></div></section>
<section class="sez"><div class="largo"><div class="invito" style="margin-bottom:56px"><div><h2>Parliamo del vostro metallo</h2><p class="intro">Diteci che materiale avete e quanto: vi spieghiamo come farlo arrivare e che cosa serve per iniziare.</p></div><div class="fila">{btn('contatti/','Scriveteci')}</div></div>{sedi()}</div></section>
""")

# ------------------------------------------------------------------ Azienda
s.pagina('azienda/', 'Azienda', "Metalfin Srl, nata nel 1994, recupera e affina metalli preziosi a Barberino Tavarnelle. Storia, sedi, organizzazione e dati societari.", lambda: f"""
{titolo('Dal 1994 lavoriamo l’oro degli altri','Metalfin recupera e affina metalli preziosi, li compra e li vende. I clienti sono soprattutto aziende orafe e argentiere, negozi di oreficeria e numismatica, dentisti e laboratori odontotecnici.',[('Azienda','')])}
{testfoto('forno','Forno rotativo per la fusione, con la struttura in acciaio gialla')}
<section class="sez"><div class="largo duo"><h2>Dal recupero al mercato internazionale</h2><div class="t"><p class="intro">Abbiamo cominciato recuperando i preziosi dagli scarti di lavorazione degli orafi, e il recupero resta il centro del nostro lavoro.</p><p>Negli anni abbiamo investito in ricerca, impianti e laboratorio. Più di recente ci siamo impegnati, con mezzi e logistica, anche nell'approvvigionamento diretto di oro e argento. Sono cresciuti i volumi scambiati e la nostra presenza sui mercati internazionali.</p></div></div></section>
<section class="sez grigia"><div class="largo">{capo('Su che cosa potete contare')}<div class="tre"><div><h3>Verifiche aperte</h3><p>Durante il campionamento il cliente può fare tutti i controlli che ritiene utili.</p></div><div><h3>Tempi concordati</h3><p>Il metallo torna come prodotto finito dopo poche settimane di lavorazione, entro la data stabilita con voi.</p></div><div><h3>Purezza 99,99%</h3><p>È il grado di purezza a cui portiamo il metallo affinato.</p></div></div></div></section>
<section class="sez"><div class="largo duo inv centro">{film()}<div class="t"><h2>Lo stabilimento in un filmato</h2><p>I forni, la colata e il laboratorio della Sambuca. Il filmato è su YouTube e si carica solo se lo avviate.</p></div></div></section>
<section class="sez stretta"><div class="largo duo"><div class="t ferma"><h2>Dati societari</h2><p>L'attività è seguita da un Consiglio di Amministrazione, con un revisore unico per i conti e un modello organizzativo secondo il D.Lgs. 231/2001.</p>{va('filiera-responsabile/','Certificazioni e documenti')}</div>{dl([('Ragione sociale','Metalfin Srl'),('Costituzione','7 gennaio 1994'),('Capitale sociale','120.000 euro interamente versati'),('Partita IVA e codice fiscale','04525770485'),('Registro delle Imprese','Firenze, dall’8 marzo 1994'),('Sede e stabilimento','Via Leonardo da Vinci 61-63, Barberino Tavarnelle (Firenze)'),('Depositi','Via Fontana 1 e Via Cimabue 2, Barberino Tavarnelle'),('Filiale','Via Antonio Canova 26, Bologna')])}</div></section>
{invito('Venite a trovarci','Chiamate prima, così troviamo il momento giusto per ricevervi.')}
""", briciole=[('Azienda', 'azienda/')])

# ------------------------------------------------------------------ Recupero
s.pagina('recupero-affinazione/', 'Recupero e affinazione', "Recupero di oro, argento, platino e palladio da ceneri, rottami, spazzature orafe, scarti dentali, catalizzatori e fanghi. Materiali accettati e fasi di lavorazione.", lambda: f"""
{titolo('Il metallo c’è ancora, basta saperlo separare','Recuperiamo e affiniamo oro, argento, platino, palladio e altri metalli preziosi dagli scarti di lavorazione di laboratori e industrie.',[('Recupero e affinazione','')])}
{testfoto('crogiolo','Metallo fuso in un crogiolo sotto la fiamma')}
<section class="sez"><div class="largo">{capo('I materiali che trattiamo','Se il vostro non è in elenco, chiedeteci lo stesso: spesso basta una descrizione e una foto.')}
<table class="tab"><thead><tr><th scope="col">Materiale</th><th scope="col">Da dove arriva</th><th scope="col">Che cosa contiene di solito</th><th scope="col"><span class="sr">Richiesta</span></th></tr></thead><tbody>{''.join(f'<tr id="{k}"><th scope="row">{n}</th><td data-n="Da">{d}</td><td data-n="Contiene">{c}</td><td><a class="va" href="{u("contatti/?r=recupero&amp;m=" + k)}" style="min-height:32px">Chiedete<span class="sr"> per {n.lower()}</span>{ico("freccia")}</a></td></tr>' for k, n, d, c in MATERIALI)}</tbody></table></div></section>
<section class="sez grigia"><div class="largo">{capo('Dal vostro lotto al metallo finito','Ogni commessa di affinazione è seguita singolarmente nel nostro sistema, così resta tracciabile dall’arrivo alla consegna.')}
{passi([('Accordo','Ci dite che materiale è e quanto ne avete. La prima volta compilate un questionario e condividete la nostra politica sulla provenienza dei metalli. Insieme fissiamo i tempi.'),('Fusione e campionamento','Il lotto viene reso omogeneo, di solito con la fusione, e se ne preleva il campione. Potete assistere e fare le vostre verifiche.'),('Analisi','Il laboratorio misura il contenuto di metallo prezioso con la coppellazione e l’assorbimento atomico.'),('Affinazione','Si separano i metalli non preziosi e si porta il fino al 99,99%.'),('Consegna','Ricevete il metallo come prodotto finito, dopo poche settimane ed entro i tempi stabiliti.')])}</div></section>
<section class="sez"><div class="largo duo centro">{img('banco','Un orafo scalda un anello con il cannello sul banco','(max-width:900px) 92vw, 44vw','fg larga')}<div class="t"><h2>Meno scavo, più recupero</h2><p class="intro">L'oro recuperato da uno scarto torna nel ciclo produttivo con le stesse qualità di prima.</p><p>Le nostre fonti sono fabbricanti, compro oro e banchi metalli. Nel 2025 non abbiamo comprato metallo da miniere.</p>{va('filiera-responsabile/','Come controlliamo la provenienza')}</div></div></section>
{invito('Avete un lotto da valutare?','Scriveteci materiale, quantità e provenienza. Vi rispondiamo con i passi da fare.','contatti/?r=recupero')}
""", briciole=[('Recupero e affinazione', 'recupero-affinazione/')])

# ------------------------------------------------------------------ Analisi
s.pagina('analisi/', 'Campionamento e analisi', "Saggi e analisi di metalli preziosi per coppellazione e assorbimento atomico. Il cliente può verificare il campionamento. Calcolo del fino.", lambda: f"""
{titolo('Prima si misura, poi si parla di valore','Il nostro laboratorio determina quanto metallo prezioso c’è in un materiale. Il risultato dipende da un buon campione, e al prelievo potete assistere.',[('Campionamento e analisi','')])}
{testfoto('coppelle-l','Coppelle in ceramica porosa con il bottone di metallo')}
<section class="sez"><div class="largo">{capo('Due metodi, uno accanto all’altro','Affianchiamo un metodo classico, riconosciuto da tutti, e uno strumentale.')}
<div class="sedi"><div><h3>Coppellazione</h3><p>Il campione si scalda con il piombo in una coppella, una piccola tazza porosa. I metalli comuni si ossidano e vengono assorbiti. Resta un bottone di metallo prezioso, che si pesa.</p></div><div><h3>Assorbimento atomico</h3><p>Il campione, portato in soluzione, viene atomizzato e attraversato da una luce. Ogni elemento assorbe la propria lunghezza d'onda: da quanta ne assorbe si ricava la concentrazione.</p></div></div></div></section>
<section class="sez grigia" id="calcolo"><div class="largo">{capo('Quanto fino c’è nel vostro metallo?','I titoli proposti sono quelli più comuni in oreficeria. Potete scriverne un altro.')}{calcolo()}</div></section>
<section class="sez"><div class="largo duo centro"><div class="t"><h2>Che cosa potete farci analizzare</h2><p class="intro">Leghe, verghe, limature, ceneri, soluzioni e altri materiali che contengono metalli preziosi.</p><p>Potete chiedere un'analisi da sola, oppure farla rientrare in una lavorazione di recupero.</p><div class="fila">{btn('contatti/?r=analisi','Chiedete un’analisi')}</div></div>{img('laboratorio','Due persone in camice lavorano con burette e soluzioni in un laboratorio chimico','(max-width:900px) 92vw, 50vw','fg larga')}</div></section>
""", briciole=[('Campionamento e analisi', 'analisi/')])

# ------------------------------------------------------------------ Metalli
s.pagina('metalli-lingotti/', 'Metalli e lingotti', "Acquisto e vendita di oro, argento, platino e palladio. Lingotti Metalfin da 5 grammi a 1 chilo, per aziende e investitori privati.", lambda: f"""
{titolo('Compriamo e vendiamo oro, argento, platino e palladio','Lavoriamo con aziende, negozi e privati, alle quotazioni di mercato. Siamo iscritti come operatore professionale in oro presso la Banca d’Italia.',[('Metalli e lingotti','')])}
<h2 class="sr">I quattro metalli</h2>{quattro([('Oro','Per investimento e per uso industriale.'),('Argento','Per argentieri, orafi e galvaniche.'),('Platino','Per oreficeria, odontotecnica e industria.'),('Palladio','Per leghe, oreficeria e industria.')])}
<section class="sez" style="padding-bottom:clamp(36px,4vw,56px)"><div class="largo duo"><h2>Nove pesi, la stessa forma</h2><div class="t"><p class="intro">I lingotti per investitori privati vanno da 5 a 1000 grammi, con il nome Metalfin, il titolo e il peso impressi.</p>{lista([f'{p} g' for p in PESI],'pesi" style="margin-top:26px')}</div></div></section>
<div class="formati">{img('formati','Nove lingotti d’oro Metalfin in fila, da 1000 a 5 grammi, in proporzione tra loro')}</div>
<div class="largo"><p class="nota" style="margin-top:16px">Immagine illustrativa. Le proporzioni tra i pesi sono calcolate a parità di forma.</p></div>
<section class="sez"><div class="largo">{capo('Come lavoriamo con voi')}<div class="tre"><div><h3>Aziende</h3><p>Forniamo metallo in varie forme e quantità e lo consegniamo in ogni parte del mondo, in condizioni di massima sicurezza.</p></div><div><h3>Negozi e compro oro</h3><p>Ritiriamo rottami e verghe e ne misuriamo il contenuto nel nostro laboratorio.</p></div><div><h3>Privati</h3><p>Siamo autorizzati anche all'acquisto di preziosi da privati, con l'iscrizione OPO355 al registro degli operatori compro oro.</p></div></div></div></section>
<section class="sez grigia"><div class="largo duo"><div class="t ferma"><h2>Comprare oro da investimento: che cosa dice la legge</h2><p class="nota">Riferimenti: {est('https://www.normattiva.it/eli/id/2000/01/21/000G0033/CONSOLIDATED','legge 7/2000')} e art. 10, n. 11, DPR 633/1972. Verificati a dicembre 2026.</p></div>
{dl([('Che cos’è','Lingotti o placchette di peso superiore a 1 grammo, con purezza di almeno 995 millesimi'),('IVA','Le cessioni di oro da investimento sono di norma esenti'),('Dichiarazione','Le operazioni da 10.000 euro in su vanno dichiarate all’Unità di informazione finanziaria (UIF)'),('Chi la presenta','Chi cede l’oro. Se interviene un operatore professionale, l’obbligo riguarda anche lui')])}</div></section>
{invito('Volete una quotazione?','Il prezzo segue il mercato e cambia durante la giornata: chiamateci e ve lo diciamo al momento.','contatti/?r=lingotti')}
""", briciole=[('Metalli e lingotti', 'metalli-lingotti/')])

# ------------------------------------------------------------------ Finitura
G = {'Decorativa': 'Argento|Bronzo|Coloriture|Cromo nero|Cromo trivalente|Nichel lucido|Nichel nero|Nichel satinato|Oro|Ottone|Passivante per ottone e rame|Rame|Stagno-cobalto|Stagno-nichel|Stagno-rame',
     'Funzionale': 'Bruniture|Cromo a spessore|Nichel chimico|Passivazioni per alluminio|Passivazioni per zinco esavalenti|Passivazioni per zinco trivalenti|Passivazioni per zinco-ferro|Passivazioni per zinco-nichel|Sigillanti|Stagno|Zinco acido|Zinco alcalino al cianuro|Zinco alcalino senza cianuro|Zinco-nichel',
     'Pretrattamenti': 'Additivi per sgrassature|Decapanti|Sgrassature a immersione|Sgrassature elettrolitiche',
     'Altri prodotti': 'Antischiuma|Cementazione per alluminio|Oli protettivi|Smetallizzanti|Svernicianti|Vernici'}
s.pagina('finitura/', 'Prodotti per la finitura', "Prodotti per galvanica, paste abrasive, dischi in cotone e sisal, abrasivi in tessuto non tessuto per oreficeria e lavorazione dei metalli.", lambda: f"""
{titolo('Quello che serve dopo la fusione','Prodotti per lucidare, satinare e rivestire oro, argento e altri metalli, per l’oreficeria e per l’industria.',[('Finitura','')])}
<section class="largo" style="padding-bottom:var(--v)"><h2 class="sr">Le quattro famiglie di prodotti</h2>{finitura()}</section>
{invito('Che superficie volete ottenere?','Diteci il metallo, la macchina e il risultato che cercate: vi indichiamo il prodotto.','contatti/?r=finitura')}
""", briciole=[('Finitura', 'finitura/')])
def pag_fin(k, t, x, corpo, descr):
    n = dict((a, b) for a, b, *_ in FINITURA)[k]
    s.pagina(f'finitura/{k}/', n, descr, lambda: f"""{titolo(t, x, [('Finitura','finitura/'),(n,'')])}{corpo()}
<section class="sez stretta"><div class="largo">{capo('Gli altri prodotti per la finitura')}<div class="tri">{finitura(k)}</div></div></section>
{invito('Vi serve un consiglio o un prezzo?','Diteci il metallo, la macchina e il risultato che cercate.','contatti/?r=finitura')}""", briciole=[('Finitura', 'finitura/'), (n, f'finitura/{k}/')])
def duofoto(f, alt, dentro): return f'<section class="largo duo" style="padding-bottom:var(--v)"><div class="ferma">{img(f, alt, "(max-width:900px) 92vw, 42vw", "fg")}</div><div>{dentro}</div></section>'
pag_fin('galvanica', 'Bagni e prodotti per la galvanica', 'Per rivestimenti decorativi e per protezioni funzionali, dai pretrattamenti alle passivazioni.',
        lambda: '<section class="largo gruppi" style="padding-bottom:var(--v)">' + ''.join(f'<div><h2>{a}</h2>{lista(b.split("|"), "cols")}</div>' for a, b in G.items()) + '</section>', "Prodotti per galvanica decorativa e funzionale: bagni di oro, argento, nichel, cromo, rame, zinco, pretrattamenti, passivazioni e sigillanti.")
pag_fin('paste-abrasive', 'Paste abrasive, dal taglio alla brillantatura', 'Liquide per gli impianti automatici, solide per il lavoro con le ruote.',
        lambda: duofoto('paste', 'Cinque paste abrasive solide di colori diversi', '<div class="gruppi"><div><h2>Paste liquide</h2><p>Emulsioni o saponificazioni, per la prefinitura e la brillantatura. Si applicano con pistole ad alta e bassa pressione e si usano soprattutto sui grandi impianti automatici.</p>' + dl([('Fusti in cartone', '25 e 50 kg'), ('Fusti in plastica', 'da 150 a 200 kg')]).replace('class="dati"', 'class="dati" style="margin-top:22px"') + '</div><div><h2>Paste solide</h2>' +
        dl([('Da taglio', 'A base di allumine selezionate, per sgrossare tutti i metalli con ruote in sisal e cotone. Le versioni con farine fossili amorfe sono adatte ai metalli non ferrosi.'), ('Da brillantare', 'Allumine ad alta selezione, da usare con ruote in cotone. Anche a base di ossido di ferro, di triossido di cromo o di allumine speciali per oreficeria.'), ('Super brillantatura', 'Rein Alfa, pasta bianca per tutte le superfici: toglie le ultime imperfezioni nella lappatura.'), ('Satin', 'Composto solido senza grassi per satinare, in grane da 120 a 400.')]) + '</div></div>'), "Paste abrasive liquide e solide per lucidatura: taglio, brillantatura, super brillantatura Rein Alfa e composto Satin per satinatura.")
pag_fin('dischi-cotone-sisal', 'Dischi in cotone e in sisal', 'Il sisal per il taglio, il cotone per la lucidatura, in costruzioni diverse secondo il pezzo e la macchina.',
        lambda: duofoto('dischi', 'Dischi in cotone e sisal di diverse misure e colori con alcune paste abrasive', '<div class="gruppi"><div><h2>In cotone</h2>' + lista(['A fogli interi', 'Plissettato', 'Ventilato', 'Ondulato']) + '</div><div><h2>In sisal</h2>' + lista(['Trapuntato sisal e cotone', 'Trapuntato solo sisal', 'Trapuntato solo sisal, compatto', 'Ventilato in sisal e cotone', 'Ondulato', 'Plissettato']) + '</div></div>'), "Dischi per lucidatura in cotone e sisal: a fogli interi, plissettati, ventilati, ondulati e trapuntati.")
pag_fin('tessuto-non-tessuto', 'Abrasivi in tessuto non tessuto', 'Per satinare, pulire e uniformare le superfici.',
        lambda: duofoto('tnt', 'Due dischi abrasivi in tessuto non tessuto, uno giallo e uno marrone', '<h2 style="margin-bottom:18px">La gamma</h2>' + lista(['Dischi T/K', 'Dischi ventilati T/K', 'Flap T/K', 'Ruote a volte'])), "Abrasivi in tessuto non tessuto: dischi T/K, dischi ventilati, flap e ruote.")

# ------------------------------------------------------------------ Filiera
s.pagina('filiera-responsabile/', 'Filiera responsabile', "Certificazioni RJC Code of Practices e Chain of Custody, iscrizioni, controllo della provenienza dei metalli, documenti e segnalazioni.", lambda: f"""
{titolo('Sapere da dove arriva l’oro','Verifichiamo chi ci fornisce il metallo prima di trattarlo, e facciamo controllare il nostro metodo da un ente esterno.',[('Filiera responsabile','')])}
<section class="largo" style="padding-bottom:var(--v)"><table class="tab"><thead><tr><th scope="col">Iscrizione o certificato</th><th scope="col">Che cosa garantisce</th><th scope="col">Numero</th></tr></thead><tbody>
<tr><th scope="row">Operatore professionale in oro</th><td>Autorizza al commercio di oro da investimento e industriale (legge 7/2000, elenco Banca d'Italia)</td><td data-n="Numero"><b>5000377</b></td></tr>
<tr><th scope="row">Operatore compro oro</th><td>Autorizza l'acquisto di preziosi da privati (D.Lgs. 92/2017)</td><td data-n="Numero"><b>OPO355</b></td></tr>
<tr><th scope="row">RJC Code of Practices</th><td>Etica, diritti umani, lavoro, ambiente. Valido dal 23 ottobre 2024 al 23 ottobre 2027</td><td data-n="Numero"><b>0000 5480</b></td></tr>
<tr><th scope="row">RJC Chain of Custody</th><td>Tracciabilità del metallo lungo la catena di custodia. Valido dal 23 ottobre 2024 al 23 ottobre 2027</td><td data-n="Numero"><b>C0000 5483</b></td></tr></tbody></table>
<p class="nota" style="margin-top:20px">I certificati si possono controllare sulla {est(RJC,'scheda Metalfin del Responsible Jewellery Council')}.</p></section>
<section class="sez grigia"><div class="largo">{capo('Come controlliamo la provenienza','Seguiamo le linee guida OCSE sulle catene di fornitura dei minerali da zone di conflitto o ad alto rischio.')}
{passi([('Regole scritte','Manuali e procedure su antiriciclaggio, etica e approvvigionamento. Ogni commessa di affinazione è tracciata nel sistema interno.'),('Conoscere chi fornisce','Ogni controparte, cliente o fornitore, compila un questionario e condivide la nostra politica. Consultiamo banche dati internazionali ed elenchi delle sanzioni.'),('Fermarsi se c’è un dubbio','Se nasce un sospetto fondato sospendiamo le operazioni con quella fonte e avvisiamo le autorità.'),('Farsi verificare','La nostra due diligence è controllata periodicamente da terzi.'),('Rendere conto','Ogni anno pubblichiamo un rapporto. Nel 2025 tutte le transazioni sono risultate a rischio accettabile, nessuna da miniere o da controparti non verificate.')])}</div></section>
<section class="sez"><div class="largo duo"><div class="t ferma"><h2>Documenti</h2><p>Si aprono in PDF.</p></div>{docs([('Rapporto annuale sulla due diligence 2025','23 febbraio 2026',WP+'2026/02/Report_annuale_2025.pdf'),('General Policy','In inglese, 25 marzo 2024',WP+'2024/04/General-Policy-rev.-00-25.03.2024.pdf'),('Codice etico','D.Lgs. 231/2001',WP+'2025/12/CODICE_ETICO_231_METALFIN_Srl.pdf'),('Modello organizzativo, parte generale','D.Lgs. 231/2001',WP+'2025/12/MOG-231_Parte_Generale-METALFIN_Srl.pdf')])}</div></section>
<section class="sez stretta grigia"><div class="largo invito"><div><h2>Avete visto qualcosa che non va?</h2><p class="intro">Dipendenti, clienti e fornitori possono segnalarlo sulla piattaforma dedicata. Per un reclamo sulla catena di fornitura scrivete a info@metalfin-italy.it.</p></div><div class="fila"><a class="btn" href="{SEGN}" target="_blank" rel="noopener">Fate una segnalazione</a></div></div></section>
""", briciole=[('Filiera responsabile', 'filiera-responsabile/')])

# ------------------------------------------------------------------ Contatti
MOTIVI = [('recupero', 'Recupero e affinazione'), ('analisi', 'Analisi'), ('lingotti', 'Acquisto o vendita di metalli'), ('finitura', 'Prodotti per la finitura'), ('altro', 'Altro')]
s.pagina('contatti/', 'Contatti', "Contatti Metalfin: Via Leonardo da Vinci 61-63, Barberino Tavarnelle (Firenze), telefono 055 2336998. Filiale di Bologna, telefono 051 6014040.", lambda: f"""
{titolo('Parliamo del vostro metallo','Per una quotazione telefonate. Per un lotto da valutare, il modulo ci dà già quello che serve per rispondervi.',[('Contatti','')])}
<section class="largo" style="padding-bottom:var(--v)"><h2 class="sr">Le sedi</h2>{sedi()}</section>
<section class="sez grigia"><div class="largo duo"><div class="t ferma"><h2>Scriveteci</h2><p>Oppure direttamente a <a href="mailto:info@metalfin-italy.it">info@metalfin-italy.it</a>.</p><p class="nota" style="margin-top:16px">Il modulo prepara un messaggio nel vostro programma di posta: lo rileggete e lo inviate voi. Dettagli nella pagina <a href="{u('privacy/')}">Privacy e cookie</a>.</p></div>
<form data-mail="info@metalfin-italy.it" data-oggetto="Richiesta dal sito">
<fieldset data-nome="Richiesta"><legend>Di che cosa si tratta?</legend><div class="scelte">{''.join(f'<label><input type="radio" name="motivo" id="r-{k}" value="{t}">{t}</label>' for k, t in MOTIVI)}</div></fieldset>
<fieldset data-nome="Materiali"><legend>Che materiale avete? <small>(facoltativo)</small></legend><div class="scelte">{''.join(f'<label><input type="checkbox" id="m-{k}" value="{n}">{n}</label>' for k, n, *_ in MATERIALI)}</div></fieldset>
<div class="coppia">{campo('nome','Nome e cognome',req=True,extra='autocomplete="name"')}{campo('azienda','Azienda',extra='autocomplete="organization"')}</div>
<div class="coppia">{campo('email','Email','email',True,'autocomplete="email"')}{campo('telefono','Telefono','tel',extra='autocomplete="tel"')}</div>
{campo('messaggio','Messaggio','area',True,aiuto='Se avete un lotto, scrivete quantità e provenienza.')}
<div><button class="btn" type="submit">Preparate il messaggio</button></div><p class="esito" role="status"></p></form></div></section>
""", briciole=[('Contatti', 'contatti/')])

# ------------------------------------------------------------------ Privacy
s.pagina('privacy/', 'Privacy e cookie', "Come questo sito tratta i dati di chi lo visita e di chi scrive a Metalfin.", lambda: f"""
{titolo('Privacy e cookie','Il sito non usa cookie, statistiche o strumenti di profilazione.',[('Privacy e cookie','')])}
<section class="largo testo" style="padding-bottom:var(--v)"><h2 style="margin-top:0">Chi tratta i dati</h2><p>Metalfin Srl, Via Leonardo da Vinci 61-63, loc. Sambuca, 50028 Barberino Tavarnelle (Firenze), P. IVA 04525770485. Per ogni richiesta: <a href="mailto:info@metalfin-italy.it">info@metalfin-italy.it</a>.</p>
<h2>Quando ci scrivete</h2><p>Il modulo dei contatti non invia dati a questo sito: prepara un messaggio nel vostro programma di posta. Usiamo quello che ci mandate solo per rispondervi e per gestire il rapporto che ne nasce.</p>
<h2>Servizi esterni</h2><p>Il filmato è ospitato da YouTube e si carica solo se lo avviate: da quel momento valgono le regole di Google. Lo stesso accade se aprite la mappa.</p>
<h2>I vostri diritti</h2><p>Potete chiedere di vedere, correggere o cancellare i dati che vi riguardano, limitarne l'uso od opporvi, e rivolgervi al {est('https://www.garanteprivacy.it/','Garante per la protezione dei dati personali')}. L'informativa completa dell'azienda è sul {est('https://www.metalfin-italy.it/privacy-policy/','sito attuale')}.</p></section>
""", briciole=[('Privacy e cookie', 'privacy/')])

# ------------------------------------------------------------------ Inglese
s.pagina('en/', 'Precious metals recovery and refining', "Since 1994 Metalfin has recovered, assayed and refined gold, silver, platinum and palladium for goldsmiths, dental laboratories and industry. Near Florence, Italy.", lambda: f"""
{apre('From bench dust to&nbsp;999.9 bars', 'Since 1994 we have recovered, assayed and refined gold, silver, platinum and palladium for the people who work with them every day.', btn('en/#contacts', 'Talk to us') + btn('en/#recovery', 'How we work', 'b'))}
{registri(True)}
<section class="sez" id="recovery"><div class="largo duo"><div class="t ferma"><h2>What is left on the bench still has its value</h2><p class="intro">We separate precious metals from workshop and industrial scrap and bring them back to 99.99% purity. The finished metal is returned within a few weeks, on the date agreed with you.</p></div>
{lista(['Jewellery scrap and bars','Ashes and jewellers’ sweeps','Dental scrap','Solutions and sludges','Crucibles and slag','Spent catalysts from the chemical, petrochemical and pharmaceutical industries','Automotive catalytic converters','Electronic scrap'])}</div></section>
<section class="fascia" id="assay">{img('coppelle','Six porous ceramic cupels, each holding the metal bead left after assay','(max-width:900px) 100vw, 50vw')}<div class="t"><h2>You can be there when we take the sample</h2><p class="intro">The value of a lot is decided when the sample is drawn, so customers are free to run every check they wish while we do it.</p><p>Our laboratory then measures the content by cupellation and atomic absorption.</p></div></section>
<section class="sez" id="metals" style="padding-bottom:clamp(36px,4vw,56px)"><div class="largo duo"><h2>Bars from 5 grams to one kilogram</h2><div class="t"><p class="intro">We buy and sell gold, silver, platinum and palladium at market prices. Our bars come in nine weights, for private investors too. Companies can order metal in various forms and quantities, delivered securely worldwide.</p></div></div></section>
<div class="formati">{img('formati','Nine Metalfin gold bars in a row, from 1000 to 5 grams, to scale with each other')}</div>
<section class="sez" id="sourcing"><div class="largo duo"><div class="t ferma"><h2>Knowing where the gold comes from</h2><p class="intro">We vet every counterparty before trading, following the OECD due diligence guidance. In 2025 no metal came from mines or from unverified counterparties.</p><p>Both our Responsible Jewellery Council certificates are valid until 23 October 2027. {est(RJC,'Check them on the RJC website')}.</p></div>
{docs([('General Policy','PDF in English',WP+'2024/04/General-Policy-rev.-00-25.03.2024.pdf'),('Due diligence report 2025','PDF in Italian',WP+'2026/02/Report_annuale_2025.pdf'),('Code of ethics','PDF in Italian',WP+'2025/12/CODICE_ETICO_231_METALFIN_Srl.pdf')])}</div></section>
<section class="sez grigia" id="contacts"><div class="largo"><div class="invito" style="margin-bottom:52px"><div><h2>Tell us about your metal</h2><p class="intro">What it is, how much you have and where it comes from: we will explain the next steps.</p></div><div class="fila"><a class="btn" href="mailto:info@metalfin-italy.it">info@metalfin-italy.it</a></div></div>
<div class="sedi"><div><h3>Head office and plant</h3><p>Via Leonardo da Vinci 61-63, Sambuca<br>50028 Barberino Tavarnelle (Florence), Italy</p><p><a class="tel" href="tel:+390552336998">+39 055 2336998</a></p></div><div><h3>Bologna branch</h3><p>Via Antonio Canova 26<br>Bologna, Italy</p><p><a class="tel" href="tel:+390516014040">+39 051 6014040</a></p></div></div></div></section>
""", lang='en', menu=MENU_EN)
print(len(s.pagine), 'pagine')
