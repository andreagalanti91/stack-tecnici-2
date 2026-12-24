"""Prepara foto e copertine dei filmati di Artexport. Uso: python3 artexport_media.py <cartella con le immagini scaricate> <cartella con le foto del catalogo Aurea>
Le foto dei prodotti restano alla misura originale del sito attuale (fino a 1920 px)."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
import artexport_dati as D

SRC, HR = sys.argv[1], sys.argv[2]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'artexport')
os.makedirs(OUT + '/foto', exist_ok=True)
os.makedirs(OUT + '/prodotti/foto', exist_ok=True)


def sito(f): return f'{SRC}/images_' + (f if f.endswith('.png') else f + '.jpg').replace('/', '_')


def salva(src, dst, lato=1920, q=80, taglio=None):
    m = Image.open(src).convert('RGB')
    if taglio: m = m.crop(tuple(int(v * (m.width if i % 2 == 0 else m.height)) for i, v in enumerate(taglio)))
    if m.width > lato: m = m.resize((lato, round(m.height * lato / m.width)), Image.LANCZOS)
    m.save(dst, quality=q, method=4)


L = [(sito(f), f'{OUT}/prodotti/foto/{os.path.splitext(f)[0].replace("/", "_")}.webp', 1200, 80) for x in D.P for f in x['foto']]
L += [(sito('storia/' + f), f'{OUT}/foto/storia-{f}.webp', 900, 80) for s in D.STORIA for f in s[3]]
L += [(f'{HR}/{n}.jpg', f'{OUT}/foto/aurea-{n}.webp', 2200, 80) for n in ('finestre', 'armadi', 'luce', 'metallo')]
L += [(sito(a), f'{OUT}/foto/{b}.webp', 1920, 80) for a, b in {
    'copertina/bridge_gantracite': 'bridge-bench', 'copertina/musa-bianca': 'musa', 'banner/armadi_5': 'armadi', 'artex/sfondo_maxicolor': 'maxicolor', 'banner/tavoli-alti': 'tavoli-alti',
    'tavoli/scrivania-elettrica-k211_bench_01': 'elettrica', 'artex/artexport-alto_2': 'poggibonsi', 'artex/artexport-barberino-alto_2': 'barberino', 'artex/lavorazione_06': 'linea', 'artex/lavorazione_07': 'ventose',
    'artex/lavorazione_08': 'pressa', 'artex/lavorazione_linea': 'bordatura', 'artex/lavorazione_pannelli_04': 'pannelli', 'artex/magazzino3': 'magazzino', 'artex/sede_1920x800': 'sede', 'artex/montaggio_1': 'cacciavite',
    'artex/sfondo_flex': 'flex', 'artex/pcon-artexport_600.png': 'pcon', 'copertina/2898_frassino': 'parete', 'copertina/presto_rovere_canadese': 'presto', 'home-office/20070_01': 'casa-20070'}.items()]
L += [(f'{SRC}/notizie_wp-content_uploads_2025_12_vestiaires_novita-1-930x620.jpg', OUT + '/foto/vestiaires.webp', 1200, 80)]
assert all(os.path.exists(x[0]) for x in L), [x[0] for x in L if not os.path.exists(x[0])]
with ThreadPoolExecutor(4) as t: list(t.map(lambda x: salva(*x), L))
# campioni di finitura
for v in set(D.FIN.values()):
    if v[0] != '#': Image.open(sito('colori/' + v)).convert('RGB').crop((2, 2, 58, 58)).resize((112, 112), Image.LANCZOS).save(f'{OUT}/media/f-{v}.webp', quality=85)
# cartone: fibre e ondulazione leggera
r = np.random.default_rng(4); W, H = 1400, 700
g = r.normal(0, 1, (H, W)).astype('float32')
fib = np.asarray(Image.fromarray(r.normal(128, 40, (H, W // 28)).clip(0, 255).astype('uint8')).resize((W, H), Image.BICUBIC), 'float32') / 128 - 1
onde = np.sin(np.arange(W) / 7.0) * .013
t = 1 + g * .022 + fib * .018 + onde
c = (np.stack([t * 203, t * 163, t * 114], -1)).clip(0, 255).astype('uint8')
Image.fromarray(c).save(OUT + '/media/cartone.webp', quality=62, method=4)
# copertine dei filmati
quando = {'hero': 0, 'pannelli': 7, 'muletto': 5, 'camion': 5, 'montaggio-bridge': 14, 'montaggio-tavolo': 15}
for f in os.listdir(OUT + '/video'):
    n = f[:-4]
    if f.endswith('.mp4') and n != 'hero-m':
        j = f'/tmp/{n}.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(quando.get(n, 2)), '-i', f'{OUT}/video/{f}', '-frames:v', '1', j], check=True)
        salva(j, f'{OUT}/video/{n}.webp', 1280, 76)
