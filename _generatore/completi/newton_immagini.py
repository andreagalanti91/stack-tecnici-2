"""Foto di Newton Trasformatori: ritaglia e converte in WebP gli originali scaricati dal sito attuale.
Uso: python3 newton_immagini.py <cartella con gli originali> (nomi: anno_mese_file). Serve Pillow."""
import os, sys
from PIL import Image, ImageOps

DA = sys.argv[1]
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'newton-trasformatori', 'foto')
O, R, S, F, C = ('2023_01_trasformatori_olio-oil_immersed-transformers-', '2023_01_trasformatori_resina-cast_resin_transformers-',
                 '2023_01_trasformatori-speciali-special-components-', '2023_01_newton-officina-assembly-testing-0', '2023_01_carpenteria-tanks-manufacture-')
# nome: (originale, larghezza massima, qualità)
FOTO = {
    'autoclave': (O + '17.jpg', 1500, 80), 'olio-fila': (O + '14.jpg', 1500, 78), 'olio-testa': (O + '19.jpg', 1500, 78), 'olio-gru': (O + '20.jpg', 1500, 78),
    'olio-camion': (O + '23.jpg', 1500, 78), 'olio-verde': (O + '22.jpg', 1500, 78), 'olio-singolo': (O + '13.jpg', 800, 80), 'olio-isolatori': (O + '12.jpg', 533, 80),
    'olio-potenza': (O + '05.jpg', 800, 80), 'olio-conservatore': (O + '18.jpg', 1500, 76), 'olio-sala': (O + '03.jpg', 800, 80), 'gru-esterna': (O + '16.jpg', 1001, 76),
    'forno-coppia': (O + '15.jpg', 1001, 76), 'camion': (O + '07.jpg', 800, 80), 'cassonetto': (O + '02.jpg', 800, 80),
    'resina-alta': (R + '11.jpg', 1000, 78), 'resina-rossa': (R + '10.jpg', 1000, 78), 'resina-tre': (R + '08.jpg', 800, 82), 'resina-due': (R + '02.jpg', 800, 80),
    'resina-dettaglio': (R + '03.jpg', 800, 80), 'resina-colonna': (R + '12.jpg', 1001, 76), 'resina-operaio': (R + '05.jpg', 533, 80), 'resina-pronta': (R + '09.jpg', 1000, 74),
    'nucleo': (F + '02.jpg', 1500, 78), 'avvolgitrice': (F + '04.jpg', 1500, 78), 'bobine': (F + '08.jpg', 1500, 76), 'forno': (F + '09.jpg', 1500, 78), 'officina': (F + '06.jpg', 1500, 76),
    'magazzino-olio': (F + '05.jpg', 1500, 76), 'parte-attiva': (F + '14.jpg', 612, 84), 'sala-prove': (F + '26.jpg', 800, 82), 'finiti': (F + '25.jpg', 800, 80), 'capannone': (F + '21.jpg', 800, 80),
    'piazzale': (F + '16.jpg', 800, 80), 'avvolgimenti': (F + '20.jpg', 800, 80), 'grande-olio': (F + '13.jpg', 612, 84),
    'sede': ('2023_01_newton-sede-headquarter-03.jpg', 1500, 78), 'riunioni': ('2023_01_newton-sede-headquarter-06.jpg', 1500, 76), 'reception': ('2023_01_newton-sede-headquarter-09.jpg', 1500, 76),
    'nucleo-sospeso': ('2024_04_25.jpg', 2048, 78), 'nucleo-uomo': ('2024_04_24.jpg', 2048, 76), 'nucleo-camion': ('2024_04_14.jpg', 1600, 76), 'nucleo-parte': ('2024_04_10.jpg', 1600, 76),
    'potenza-camion': ('2024_04_1oTruck-3.jpg', 1800, 74), 'potenza-fila': ('2024_04_IMG_4538.png', 2040, 78), 'potenza-fila2': ('2024_04_IMG_4536.png', 1800, 76),
    'fiera': ('2025_04_DSF8570-Migliorato-NR-scaled.jpg', 1800, 78), 'bruxelles': ('2026_07_WEB_ARTICOLO_1.jpeg', 1100, 76), 'bruxelles-newton': ('2026_07_WEB_ARTICOLO_3.jpeg', 1100, 76),
}
FOTO.update({f'speciale-{n}': (S + f'{n}.jpg', 1500, 78) for n in '01 04 06 10 14 22'.split()})
FOTO.update({f'carpenteria-{n}': (C + f'{n}.jpg', 1500, 80) for n in '02 04 12 13 15 16 17 20 21'.split()})
FOTO.update({f'mototerapia-{n}': (f'2022_11_Nannelli-Riders-Accadmi-0{n}.jpg', 1400, 76) for n in (2,)})
os.makedirs(A, exist_ok=True)
for nome, (f, largo, q) in FOTO.items():
    p = os.path.join(DA, f)
    if not os.path.exists(p): print('manca', f); continue
    im = Image.open(p)
    if im.format == 'JPEG': im.draft('RGB', (largo, largo))
    im = ImageOps.exif_transpose(im).convert('RGB')
    im.thumbnail((largo, 4000))
    im.save(os.path.join(A, nome + '.webp'), quality=q, method=4)
    if im.width > 900:
        im.thumbnail((800, 4000)); im.save(os.path.join(A, nome + '-m.webp'), quality=q, method=4)
