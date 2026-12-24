"""Prepara foto e loghi di Plura Design. Uso: python3 _generatore/completi/plura_foto.py <cartella con gli originali scaricati da pluradesign.com>"""
import os, shutil, sys
from PIL import Image
from foto import converti
QUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(QUI, '..', '..', 'plura-design')
SRC = sys.argv[1]
FOTO = {  # nome: (originale, larghezza, ritaglio)
 'sala': ('Plura-Design-Neff-Gaggenau-Toscana.jpg', 2000, None), 'scavi': ('Showroom-scavi.jpg', 2000, None),
 'sera': ('Plura-Design-Showroom-Firenze-per-eventi.jpg', 1600, None), 'training': ('Cooking-classes-a-Firenze.jpg', 2000, None),
 'bistrot': ('Piani-di-cottura-Neff-induzione-a-Firenze.jpg', 1800, None), 'bancone': ('Piani-di-cottura-induzione-a-Firenze.jpg', 1600, None),
 'vetro': ('Firenze-ha-il-suo-Showroom-Neff-e-Gaggenau.jpg', 1066, None), 'piastrelle': ('Arredare-una-cucina-con-stile.jpg', 1066, None),
 'tavolo': ('Plura-Design-Showroom-Firenze-social-table.jpg', 1600, None), 'tavolo-alto': ('Cooking-Classes-di-prestigio-a-Firenze.jpg', 1066, None),
 'forni': ('Forni-Neff-a-Firenze.jpg', 1600, None), 'muschio': ('Eventi-aziendali-in-Showroom.jpg', 1066, None), 'colonna': ('Elettrodomestici-di-qualita.jpg', 1066, None),
 'laboratorio': ('Social-Kitchen-Plura-Design-neff-Firenze.jpg', 1600, None), 'tavolata': ('Plura-Design-Social-kitchen-Firenze.jpg', 1600, None),
 'apparecchiata': ('Plura-Design-Showroom-Firenze.jpg', 1600, None), 'fiori': ('Plura-Design-Showroom.jpg', 1600, None), 'accoglienza': ('Plura-Design-kitchen-neff.jpg', 1600, None),
 'chef': ('Plura-Design-Firenze-Training-chef.jpg', 1600, None), 'chef-2': ('Plura-Design-Firenze-Training.jpg', 1600, None),
 'risotto': ('PLURA-DESIGN-BISTROT-NEFF.jpg', 1600, None), 'servizio': ('PLURA-DESIGN-BISTROT.jpg', 1600, None), 'festa': ('Showroom-a-Firenze-per-eventi.jpg', 1600, None),
 'gruppo': ('Plura-Design-Neff-Gaggenau-eventi.jpg', 1600, None), 'amici': ('Plura-Design-Eventi-in-Showroom-a-Firenze.jpg', 1600, None), 'brindisi-foto': ('Plura-design-eventi.jpg', 1600, None),
 'corso': ('Showroom-corsi-Neff-Gaggenau.jpg', 1600, None), 'aula': ('Plura-Design-sala-per-corsi-Neff-Gaggenau.jpg', 1600, None),
 'sede': ('pluradesign-sede.jpg', 800, None), 'dettaglio': ('pluradesign-sede-dettagli.jpg', 900, None), 'firenze': ('Vendita-elettrodomestici-Neff-Gaggenau-firenze.jpg', 2000, None),
 'gaggenau-1': ('GG_GL_ExpressiveSeries.jpg', 1600, None), 'gaggenau-2': ('pluradesign-showroom-gaggenau-firenze.jpg', 1600, None), 'gaggenau-3': ('showroom-gaggenau-firenze.jpg', 1600, None), 'gaggenau-4': ('cucine-gaggenau-rivenditori-a-firenze.jpg', 1600, None),
 'neff-1': ('Neff-passione-per-la-cucina.jpg', 1600, None), 'neff-2': ('showroom-neff-firenze.jpg', 1600, None), 'neff-3': ('cucine-neff-rivenditori-a-firenze.jpg', 1600, None),
 'bosch-1': ('26336054_Home_Bosch_DesktopStage_3200x1240-scaled.webp', 1800, (0, 0, 2200, 992)),
 'falmec-1': ('Plura-Design-Cucina-Eur-Air.jpg', 1600, None), 'falmec-2': ('showroom-falmec-firenze.jpg', 1600, None), 'falmec-3': ('cucine-falmec-rivenditori-a-firenze.jpg', 1600, None),
 'foster-1': ('foster-1.jpg', 1800, None), 'foster-2': ('FOSTER.jpg', 1800, None),
 'gessi-1': ('GESSI_ARTFORCHEFS.jpg', 1600, None), 'gessi-2': ('GESSI_ARTFORCHEFS_HABITO.jpg', 1600, None), 'gessi-3': ('showroom-gessi-firenze.jpg', 1600, None),
 'irinox-1': ('irinox.jpg', 1800, None), 'mavesteel-1': ('mavesteel.jpg', 1800, None),
 'nevada-1': ('showroom-cucine-Nevada-a-Firenze.jpg', 1600, None), 'nevada-2': ('PLURA-DESIGN-FIRENZE-NEVADA.jpg', 1800, None),
 'steel-1': ('steel-background.jpg', 1800, None), 'steel-2': ('STEEL.jpg', 1800, None),
 'tasca-1': ('showroom-tasca-firenze.jpg', 1600, None), 'tasca-2': ('cucine-tasca-rivenditori-a-firenze.jpg', 1600, None), 'vittinox-1': ('showroom-vittinox-firenze.jpg', 1800, None),
}
TEAM = ['marco_bucc', 'caterina_m-1', 'simone_o', 'rebecca_b', 'sara_b', 'paolo_m', 'alessio_m', 'tommaso_c', 'federico_dc']
for n, (f, w, box) in FOTO.items(): converti(os.path.join(SRC, f), OUT + '/img', n, w, box, 76)
for t in TEAM: converti(os.path.join(SRC, t + '.png'), OUT + '/img', 'team-' + t.split('_')[0], 400, None, 82)
for n, f in {'gaggenau': 'gaggenau.jpg', 'neff': 'neff-logo.jpg', 'gessi': 'gessi.jpg', 'falmec': 'falmec.jpg', 'vittinox': 'vittinox.jpg', 'nevada': 'nevada.png', 'tasca': 'tasca.png', 'foster': 'foster.png', 'mavesteel': 'mavesteel.png'}.items():
    im = Image.open(os.path.join(SRC, f)).convert('RGBA'); b = Image.new('RGBA', im.size, 'white'); b.alpha_composite(im); im = b.convert('L')
    box = im.point(lambda p: 255 if p < 235 else 0).getbbox(); b.convert('RGB').crop(box).save(f'{OUT}/marchi-loghi/{n}.webp', quality=90)
for n, f in {'bosch': 'bosch.777c3df3.svg', 'irinox': 'IrinoxLogo2022.svg', 'steel': 'steel.svg'}.items(): shutil.copy(os.path.join(SRC, f), f'{OUT}/marchi-loghi/{n}.svg')
