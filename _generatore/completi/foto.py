"""Prepara le immagini in WebP (grande e -m per il telefono). Uso: converti(origine, cartella, nome, larghezza, ritaglio)"""
import os
from PIL import Image, ImageOps
def converti(src, cart, nome, w=1600, box=None, q=80, formato=None):
    os.makedirs(cart, exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(src)); im = im.convert('RGBA' if im.mode in ('RGBA', 'P', 'LA') else 'RGB')
    if box: im = im.crop(box)
    if formato:
        a = formato[0] / formato[1]; W, H = im.size
        if W / H > a: n = round(H * a); im = im.crop(((W - n) // 2, 0, (W - n) // 2 + n, H))
        else: n = round(W / a); im = im.crop((0, (H - n) // 2, W, (H - n) // 2 + n))
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(f'{cart}/{nome}.webp', quality=q, method=5)
    if im.width > 640: im.resize((560, round(im.height * 560 / im.width)), Image.LANCZOS).save(f'{cart}/{nome}-m.webp', quality=q - 4, method=5)
