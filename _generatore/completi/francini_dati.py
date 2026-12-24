"""Gamma Francini: schede tecniche lette da francinirimorchi.it il 24/12/2026 (francini_origine.json), riordinate per famiglia.
Ogni famiglia raccoglie le schede dello stesso rimorchio con ruote e freni diversi."""
import json, os, re
O = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'francini_origine.json'), encoding='utf-8'))

# categoria: (indirizzo, nome, foto ritagliata, sommario)
CAT = [
 ('trilaterali', 'Trilaterali', 98, "Scaricano a destra, a sinistra e dietro."),
 ('posteriori', 'Posteriori', 99, "Scaricano dietro, con meno meccanica da mantenere."),
 ('doppio-uso', 'Doppio uso', 100, "Ribaltano il raccolto e caricano il cingolato."),
 ('carrelloni', 'Carrelloni', 102, "Cingolati, miniescavatori, balloni e bins."),
 ('meccanici-motrici', 'Meccanici e motrici', 101, "Per le aziende piccole e per le pendenze forti."),
 ('portabins-botti', 'Portabins, botti e rimorchietti', 103, "Cassette, acqua e motocoltivatore."),
 ('pianalini-pale', 'Pianalini e pale', 105, "Si attaccano ai tre punti del trattore."),
 ('serie-uva', 'Serie uva', 106, "Inox a tenuta stagna, anche con scarico a vibrazione."),
 ('giardino-irroranti', 'Giardino e irroranti', 107, "Per trattorini, quad e trattamenti."),
]
# famiglia: (categoria, indirizzo, nome, testo, schede, foto, carichi)
F = [
 ('trilaterali', 'monoasse', 'Trilaterale monoasse', "Il rimorchio di tutti i giorni. Un asse, pianale da 2,10 a 5 metri, e tre lati da cui scaricare: dove il trattore non riesce a girare, ribalti di fianco.", [20, 14, 68, 8, 39, 69], [77, 78, 79, 80], 'raccolto legna'),
 ('trilaterali', 'due-assi', 'Trilaterale a due assi ravvicinati', "Piccolo e gentile. I due assi vicini assorbono buche e sobbalzi: per uva e frutta delicata è la differenza tra un carico intero e uno ammaccato.", [11], [81], 'raccolto uva'),
 ('trilaterali', 'tandem', 'Trilaterale tandem', "Due assi con sospensioni a balestra cantilever e 10 tonnellate di massa omologata, per chi fa grandi quantità.", [78, 80, 82, 81], [82, 83], 'raccolto'),
 ('posteriori', 'monoasse', 'Posteriore monoasse', "Se scarichi sempre dallo stesso lato, il ribaltamento posteriore fa quello che serve e pesa sulla manutenzione meno di un trilaterale.", [10, 32, 70, 38, 3, 71], [84, 86, 85, 78], 'raccolto legna'),
 ('posteriori', 'due-assi', 'Posteriore a due assi ravvicinati', "Pianale di 2,70 metri per 1,60 e due assi vicini, che riducono al minimo gli scuotimenti sui prodotti delicati.", [34], [81], 'raccolto uva'),
 ('doppio-uso', 'monoasse', 'Doppio uso monoasse', "Ribalta su tre lati come un trilaterale. Poi un martinetto idraulico porta a terra la parte posteriore, e il cingolato sale da solo.", [16, 31, 72], [92, 91], 'raccolto cingolato'),
 ('doppio-uso', 'tandem', 'Doppio uso tandem', "La stessa idea su due assi con balestre cantilever, per masse fino a 14 tonnellate. Le rampette di salita sono di serie.", [5, 33, 29, 7], [90, 93, 95, 96], 'raccolto cingolato'),
 ('carrelloni', 'portaballoni', 'Carrellone per cingolati e balloni', "Pianale largo e libero, da inclinare con un pistone a doppio effetto. Con i supporti e le catene diventa un portaballoni.", [96, 97, 98, 4, 37, 73], [137, 138, 139, 140], 'cingolato balloni'),
 ('carrelloni', 'portabins', 'Carrellone per bins, cingolati e balloni', "Come il carrellone, con le sponde basse da 10 centimetri che tengono fermi bins e cassoni.", [90, 91, 92, 93, 94, 95], [104, 135, 136], 'cingolato balloni bins'),
 ('carrelloni', 'tandem', 'Carrellone tandem', "Due assi con sospensioni a balestra e fino a 6,20 metri di pianale, per i mezzi pesanti.", [84, 83, 85, 86], [141, 142], 'cingolato balloni'),
 ('carrelloni', 'portacingolati', 'Portacingolati a ruote esterne', "Le ruote stanno fuori dal pianale, che così resta basso: si sale con meno pendenza e si viaggia con il baricentro più vicino a terra.", [28, 22, 87, 88], [145, 144, 147], 'cingolato'),
 ('carrelloni', 'portaminiescavatori', 'Portaminiescavatori', "Pianali stretti e bassi, con le ruote esterne, per miniescavatori e piccoli mezzi.", [75, 74], [146, 143], 'miniescavatore'),
 ('meccanici-motrici', 'meccanici', 'Ribaltabile meccanico', "Il ribaltamento è meccanico, senza impianto idraulico. Costa poco, si usa facilmente e va bene con i trattori piccoli.", [23, 36], [148, 170], 'raccolto legna'),
 ('meccanici-motrici', 'motrici', 'Rimorchio a ruote motrici', "Le ruote del rimorchio spingono insieme al trattore. Dove il terreno sale davvero, o nel bosco, è quello che ti fa arrivare in cima.", [12], [149], 'raccolto legna pendenza'),
 ('portabins-botti', 'portabins', 'Portabins', "Pianale basso, fisso o inclinabile, con le ruote sotto o all'esterno. In vendemmia i bins salgono e scendono in fretta.", [65, 1], [151, 150], 'bins'),
 ('portabins-botti', 'carri-botte', 'Carro botte per acqua', "Cisterna zincata da 3.000 o 4.000 litri, per portare acqua dove l'impianto non arriva.", [15], [152], 'acqua'),
 ('portabins-botti', 'rimorchietti', 'Rimorchietto per motocoltivatore', "Ha il sedile per chi guida, una sponda apribile e il ribaltamento a mano.", [2], [153], 'raccolto'),
 ('pianalini-pale', 'pianalini', 'Pianalino', "Si aggancia ai tre punti, ha tutte le sponde apribili e si ribalta a mano. Per i trasporti brevi basta e avanza.", [40], [154], 'raccolto legna'),
 ('pianalini-pale', 'pale-ribaltabili', 'Pala ribaltabile', "Terra, ghiaia, letame: si carica, si solleva con i tre punti e si ribalta, a mano o con il comando idraulico.", [43, 79], [155], 'terra'),
 ('pianalini-pale', 'kit-legna', 'Kit legna per pale', "Una gabbia da imbullonare sulla pala: in pochi minuti porti la legna invece della terra.", [99], [156], 'legna'),
 ('serie-uva', 'vibrazione', 'Cassone a vibrazione MFV', "L'uva scende da sola, senza coclea che la rompe. Il tavolo vibrante inox la accompagna fuori, e il cassone si alza fino a scaricare a oltre 2,5 metri da terra.", [100], [158], 'uva'),
 ('serie-uva', 'cassone-inox', 'Rimorchio con cassone inox', "Tenuta stagna e ribaltamento posteriore, da 1,9 a 10 metri cubi. Per uva e olive, ma anche per i cereali.", [6, 17, 41, 76, 35, 13, 89], [160, 161, 162, 163, 164], 'uva olive'),
 ('serie-uva', 'cassoni', 'Cassone senza rimorchio', "Lo appoggi sul pianale che hai già e lo fissi con i suoi supporti. In inox oppure in lamiera verniciata.", [30], [165], 'uva olive'),
 ('serie-uva', 'coclea', 'Cassone con coclea', "Cassone a tenuta stagna con portella e coclea di scarico, mossa da un riduttore di giri.", [25], [168], 'uva'),
 ('serie-uva', 'dumper', 'Dumper', "Cassone a tenuta stagna e ribaltamento idraulico posteriore: svuota in un colpo.", [18], [166], 'uva olive'),
 ('serie-uva', 'muletti', 'Muletto con vasca', "Prende la vasca da terra e la rovescia di lato fino a 3,40 metri di altezza, direttamente nel rimorchio.", [19], [167], 'uva'),
 ('serie-uva', 'spandiletame', 'Spandiletame', "Pianale in lamiera e due o quattro rulli verticali, secondo la misura.", [27], [169], 'terra'),
 ('giardino-irroranti', 'rimorchietti', 'Rimorchietto per trattorini e quad', "Portata da giardino e quattro tipi di attacco: occhione, forcella, palla e palla con maniglia.", [77], [171], 'giardino'),
 ('giardino-irroranti', 'gruppi-irroranti', 'Gruppo irrorante portato', "Cisterna in polietilene da 200 a 600 litri, da sola o con pompa Comet. Barre, lance e avvolgitubo si scelgono a parte.", [62], [172], 'trattamenti'),
]
CARICHI = [('raccolto', 'Raccolto e materiali'), ('uva', 'Uva'), ('olive', 'Olive'), ('cingolato', 'Un cingolato'), ('miniescavatore', 'Un miniescavatore'), ('balloni', 'Balloni'), ('bins', 'Bins'), ('legna', 'Legna'), ('acqua', 'Acqua')]

def pulisci(t):
    t = re.sub(r'inox (\d{3,4})x(\d{3,4})', r'inox \1 × \2 mm', t)
    t = re.sub(r'\s+', ' ', t).strip(' .;•')
    return re.sub(r'\bn\. ?2\b', 'due', t)
def mis(t): return re.sub(r'(\d)\.(\d)', r'\1,\2', re.sub(r'\s*x\s*', ' × ', t)).strip()
def num(t):
    t = re.sub(r'\D', '', t.split('/')[0]); return int(t) if t else 0
def gomma(t): return re.sub(r'\s*-\s*', '-', t).replace('14pr', '14PR').replace('18pr', '18PR')
def ruote(h):
    return 'gemellate' if 'gemellate' in h else 'singole' if 'singole' in h else ''
def freno(h):
    m = re.search(r'Frenatura (meccanica e idraulica|meccanica|idraulica|pneumatica)', h); return m[1] if m else ''

def scheda(i):
    """Una scheda dell'azienda, con le righe raccolte per modello."""
    x = O[str(i)]; hd = x['hd']; h = x['h1']; mod, extra = [], []
    for r in x['rows']:
        d = {c: v.strip() for c, v in zip(hd, r) if c and v.strip()}; nota = pulisci(r[-1]) if len(r) > 8 else ''
        if i == 77 and r[0] in ('Attacco', 'Sovrasponde'): extra.append((r[0], (mis(r[1]) + ' m' if r[1] else ''), nota)); continue
        if i in (62,): d = {'Litri': r[2]}; nota = re.sub(r'\bcomet\b', 'Comet', nota.replace('NUDI ', '').replace('CON POMPA', 'Con pompa')).replace('Bp', 'BP')
        if i == 99: d = {'tipo': r[1].replace('KIT', 'Kit')}
        k = (d.get('tipo', ''), tuple(v for c, v in d.items() if c not in ('tipo', 'ruote', 'massa potenz. compl.')), nota if i != 100 else nota.split('•')[0].split('Tubi')[0].strip())
        if not mod or mod[-1]['k'] != k: mod.append({'k': k, 't': d.get('tipo', ''), 'd': d, 'nota': k[2], 'g': []})
        if d.get('ruote'): mod[-1]['g'].append((gomma(d['ruote']), num(d.get('massa potenz. compl.', ''))))
    pc = []
    for v in (pulisci(v) for _, l in x['pc'] for v in l):
        if v.startswith(('Eventuali differenze', 'i prezzi')): continue  # riguardano il listino
        if v == 'speciali' and pc: pc[-1] += ' speciali'
        elif v: pc.append(v[0].upper() + v[1:].replace('motovibratori compl. kw 0,70 v. 400 50 hz', 'motovibratori da 0,70 kW, 400 V, 50 Hz').replace('motovibratori co', 'motovibratori') if not v.endswith('motovibratori co') else 'Due motovibratori')

    return {'i': i, 'h': h, 'h2': x['h2'], 'ruote': ruote(h), 'freno': freno(h), 'mod': mod, 'pc': pc, 'extra': extra}
S = {i: scheda(i) for f in F for i in f[4]}
ACC = {k: [(r[0], pulisci(r[-1]) or r[1]) for r in O[str(k)]['rows']] for k in (45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 67)}
