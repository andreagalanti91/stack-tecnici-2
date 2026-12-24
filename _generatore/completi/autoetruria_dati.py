"""Vetture di Autoetruria, lette dal sito attuale il 24/12/2026. Testi riscritti; prezzi, chilometri e dotazioni come pubblicati."""
import json, os, re
_o = {c['id']: c for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'autoetruria_origine.json'), encoding='utf-8'))}
# id: (indirizzo, nome, versione, testo, neopatentati, 4x4, nota sul prezzo)
T = {
 '1941': ('fiat-panda-easy-2019', 'Fiat Panda', '1.2 69 CV Easy', "Un solo proprietario, ben tenuta. Va bene come seconda auto o per chi ha appena preso la patente.", 1, 0, ''),
 '1940': ('opel-mokka-4x4-2014', 'Opel Mokka', '1.7 CDTI 130 CV 4x4 Cosmo', "Quattro ruote motrici in poco spazio. Un solo proprietario, sempre revisionata e tagliandata: non ci sono lavori da fare.", 1, 1, ''),
 '1902': ('lancia-ypsilon-hybrid-2023', 'Lancia Ypsilon', '1.0 Hybrid 70 CV Silver', "Pochi chilometri, consumi bassi e costi di gestione contenuti. Molto ben tenuta.", 0, 0, ''),
 '1929': ('fiat-panda-4x4-wild-2022', 'Fiat Panda', '4x4 Wild', "Una delle ultime 4x4 prodotte. Pochi chilometri, tagliandata e garantita: d'inverno, sulle strade bianche, non si ferma.", 1, 1, ''),
 '1942': ('fiat-panda-hybrid-cross', 'Fiat Panda', 'Hybrid Cross', "La Pandina in versione Cross, con molti accessori. Comoda in città e come seconda auto.", 1, 0, ''),
 '1926': ('citroen-c3-you', 'Citroën C3', '1.2 100 CV You', "Compatta fuori, spaziosa dentro. Semplice e versatile, adatta anche a chi ha appena preso la patente.", 1, 0, ''),
 '1938': ('peugeot-208-style-gialla', 'Peugeot 208', 'Turbo 100 Style, gialla', "Scattante, piacevole da guidare e sicura. In giallo metallizzato.", 1, 0, 'Prezzo valido con pagamento rateale. Senza finanziamento: 18.350 euro.'),
 '1930': ('jeep-renegade-business-2023', 'Jeep Renegade', 'Multijet 130 Business', "Un solo proprietario, ottime condizioni. Compatta ma spaziosa, con il motore Multijet II che consuma poco.", 1, 0, ''),
 '1931': ('peugeot-208-style-bianca', 'Peugeot 208', 'Turbo 100 Style, bianca', "Scattante, piacevole da guidare e sicura. In bianco Okenite.", 1, 0, 'Prezzo valido con pagamento rateale. Senza finanziamento: 19.350 euro.'),
 '1927': ('citroen-c3-aircross-you', 'Citroën C3 Aircross', '1.2 100 CV You', "Comoda e spaziosa, pensata per la famiglia. Consumi e costi di gestione contenuti.", 0, 0, ''),
 '1939': ('fiat-grande-panda-elettrica', 'Fiat Grande Panda', 'elettrica La Prima', "Elettrica, nell'allestimento più ricco. Costa 9.000 euro meno del listino ufficiale, e poco da mantenere.", 1, 0, ''),
 '1880': ('citroen-c5-aircross-2022', 'Citroën C5 Aircross', 'BlueHDi 130 Shine', "SUV comodo, con l'allestimento Shine completo. Molto ben tenuta, tagliandata, economica nei consumi.", 1, 0, ''),
 '1866': ('jeep-renegade-limited-2022', 'Jeep Renegade', '1.6 Multijet II 130 CV Limited', "Ottime condizioni e allestimento Limited, elegante e completo. Compatta ma spaziosa, consuma poco.", 1, 0, ''),
 '1932': ('peugeot-boxer-trasporto-disabili', 'Peugeot Boxer', 'Combi L2H2 130, trasporto disabili', "Nove posti con sedili su binari, che si spostano e si tolgono con uno sgancio rapido. Pedana laterale e sollevatore posteriore elettroidraulico Braunability. Omologato per il trasporto speciale.", 0, 0, "Al prezzo va aggiunta l'IVA: 22%, oppure 4% per chi ne ha diritto."),
 '1862': ('jeep-avenger-altitude', 'Jeep Avenger', '1.2 100 CV Altitude', "SUV compatto e ben accessoriato, che tiene bene il valore nel tempo. Mai usata, di provenienza ufficiale Jeep.", 1, 0, "Garanzia del costruttore di 24 mesi dall'immatricolazione."),
 '1937': ('opel-grandland-phev-2025', 'Opel Grandland', 'GS PHEV 225 CV', "Ibrida ricaricabile alla presa: consumi bassi ogni giorno, prestazioni brillanti quando servono. Seminuova, con garanzia ufficiale Opel.", 0, 0, ''),
 '1934': ('fiat-doblo-van-xl', 'Fiat Doblò Van', 'XL 1.5 100 CV', "Furgone comodo quanto un'auto, con doppia porta laterale e un allestimento completo.", 0, 0, 'IVA esposta: 21.300 euro più IVA.'),
 '1935': ('jeep-compass-e-hybrid', 'Jeep Compass', 'e-Hybrid 145 CV Altitude', "La nuova Compass: spaziosa, comoda e tecnologica, tutta rinnovata, con motore e-Hybrid.", 1, 0, ''),
 '1917': ('mercedes-x250d-2020', 'Mercedes-Benz X 250 d', 'Automatic Progressive', "Pickup full optional, molto ben tenuto. Pneumatici nuovi Pirelli Scorpion su cerchi OZ Rally; i cerchi originali sono compresi.", 0, 1, ''),
}
MESI = 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre'.split()
CAT = {'Km. Zero': 'Km zero', 'Usato Garantito': 'Usato garantito', 'Veicoli Commerciali': 'Veicoli commerciali'}
ALIM = {'Benzina-elettrico': 'Ibrida', 'Elettrica': 'Elettrica', 'Benzina': 'Benzina', 'Diesel': 'Diesel'}
# scritte come nel gestionale, rimesse in ordine
ACC = {'Abs': 'ABS', 'Esp': 'ESP', 'Apple car play': 'Apple CarPlay', 'Android auto': 'Android Auto', 'Autoradio mp3': 'Autoradio MP3', 'Porta usb': 'Presa USB', 'Vivavoce bluetooth': 'Vivavoce Bluetooth', 'Fari full led': 'Fari full LED', 'Fari led': 'Fari LED'}
def intero(x): return int(re.sub(r'\D', '', x.split(',')[0]) or 0)
def punti(n): return f'{n:,}'.replace(',', '.')
AUTO = []
for i, (k, n, v, t, neo, q, nota) in T.items():
    c = _o[i]; me, an = [int(x) for x in c['ma'].split(' - ')]
    AUTO.append(dict(id=i, k=k, nome=n, ver=v, testo=t, neo=neo, q=q, nota=nota, prezzo=intero(c['prezzo']), cat=CAT[c['cat']], al=ALIM[c['al']], anno=an, mese=MESI[me - 1], km=intero(c['km']) if c['km'] else 0,
        cc=c['cc'], col=c['col'].replace(' met.', ' metallizzato').replace(' met', ' metallizzato').replace('metallizzatoallizzato', 'metallizzato').replace('/tetto', ', tetto').replace('Blue Shade', 'Blue Shade'), gar='Autoetruria' if 'Autoetruria' in c['gar'] else 'Ufficiale ' + {'JEEP': 'Jeep', 'Citroen': 'Citroën'}.get(c['gar'].split()[-1], c['gar'].split()[-1]),
        auto='Cambio automatico' in c['acc'], acc=[ACC.get(a, a) for a in c['acc']], opt=c['opt'].lstrip(': '), foto=c['foto']))
AUTO.sort(key=lambda a: a['prezzo'])
