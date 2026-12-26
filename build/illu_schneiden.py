"""Zerlegt einen Illustrations-Bogen (Raster mit cremefarbenen Stegen) in einzelne Motive.

Aufruf:  python build/illu_schneiden.py bogen.png SPALTENxZEILEN id1 id2 id3 …
Die ids in Leserichtung; "-" überspringt ein Feld.
Ergebnis: img/illu/<id>.jpg (400×400, Webseite und Wochenbild) und, wenn das Motiv im Bogen mindestens
600 px groß ist, img/illu/gross/<id>.webp (höchstens 1080×1080, für die Storys und Karussellbilder).
Danach jedes Motiv ANSEHEN und in data/illustrationen.json eintragen.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

ROOT = Path(__file__).resolve().parent.parent

def trimmen(z, steg, anteil=.80):
    """Schneidet Ränder weg, die überwiegend aus der Stegfarbe bestehen (höchstens 12 % je Seite)."""
    nah = (np.abs(z.astype(int) - steg).sum(axis=2) < 60)
    h, w = nah.shape
    sp, ze = nah.mean(axis=0) > anteil, nah.mean(axis=1) > anteil
    def lauf(v, n):
        # letzte Steg-Zeile innerhalb der äußeren 12 %
        t = np.nonzero(v[:n])[0]
        return int(t[-1]) + 1 if len(t) else 0
    l, r = lauf(sp, int(w * .12)), lauf(sp[::-1], int(w * .12))
    o, u = lauf(ze, int(h * .12)), lauf(ze[::-1], int(h * .12))
    return l, o, w - r, h - u

def main():
    pfad, raster, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
    sp, ze = (int(x) for x in raster.lower().split("x"))
    im = Image.open(pfad).convert("RGB"); W, H = im.size
    ecke = np.asarray(im.crop((0, 0, max(4, W // 200), max(4, H // 200))))
    steg = np.median(ecke.reshape(-1, 3), axis=0).astype(int)
    ziel = ROOT / "img/illu"; ziel.mkdir(parents=True, exist_ok=True)
    if len(ids) > sp * ze:
        sys.exit("Mehr ids als Felder")
    for n, name in enumerate(ids):
        if name == "-":
            continue
        x, y = n % sp, n // sp
        z = im.crop((x * W // sp, y * H // ze, (x + 1) * W // sp, (y + 1) * H // ze))
        l, o, r, u = trimmen(np.asarray(z), steg)
        rand = max(3, round((r - l) * .018))  # ausgefranste Druckkante weg
        z = z.crop((l + rand, o + rand, r - rand, u - rand))
        w, h = z.size; s = min(w, h)
        z = z.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))
        if s < 190:
            print(f"WARNUNG: {name} hat nur {s} px – Bogen in höherer Auflösung holen!")
        z.resize((400, 400), Image.LANCZOS).save(ziel / f"{name}.jpg", quality=86)
        if s >= 600:
            (ziel / "gross").mkdir(exist_ok=True)
            z.resize((min(s, 1080),) * 2, Image.LANCZOS).save(ziel / "gross" / f"{name}.webp", quality=74, method=5)
        print(f"img/illu/{name}.jpg  (aus {s} px)")

if __name__ == "__main__":
    main()
