"""Bilder für Instagram und Facebook zum Ferienkalender (Daten: data/ferien.json).

  social/ferien/karussell-1.jpg … -8.jpg  – Upgrade mit Gruß, Kachelkalender, sechs Bilder mit Tipps (1080×1350)
  social/ferien/story-ferien.jpg          – Story zum Kalender (1080×1920)
Aufruf von Hand:  python build/ferien_social.py
"""
import io, json
from pathlib import Path
import ferien as K

ROOT = K.ROOT; OUT = ROOT / "social" / "ferien"; e, T = K.e, K.TAGE
KI = "Illustration: mit KI erstellt"
bib = {b["id"]: b for b in json.loads((ROOT / "data/bilder.json").read_text(encoding="utf-8"))["bilder"]}
foto = lambda i: (bib[i]["datei"], bib[i]["bildquelle"])
illu = lambda i: (f"img/illu/{i}.jpg", KI)
# (Überschrift, Tage von, bis, Bild)
SEITEN = [("Rund um Weihnachten", 0, 3, illu("krippenspiel-buehne")), ("Zwischen den Jahren", 3, 7, foto("senckenberg-atrium"), "center top"),
          ("Rund um Silvester", 7, 10, foto("palmengarten-winterlichter")), ("Ins neue Jahr", 10, 14, illu("maerchenbuehne")),
          ("Die Hessenwoche", 14, 17, foto("papageno")), ("Die Hessenwoche", 17, 21, illu("museum-fuehrung-familie"), "center 12%")]
CSS = K.FARBEN + """*{box-sizing:border-box;margin:0}body{width:540px;background:#F5F2EA;color:#161616;font-family:Nunito;font-size:19px;line-height:1.34;overflow:hidden}
.f{height:675px;display:flex;flex-direction:column;padding:28px 32px 22px}.f.s{height:960px;padding:112px 36px 150px}
.l{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid;padding-bottom:9px}.l em{font:italic 400 32px/1 Fraunces;color:#14452F}
h1{font-size:48px;line-height:1.04;font-weight:900;margin:16px 0 6px}
.gi{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin:auto 0 12px}.gi p{grid-column:1/-1;font-weight:800;line-height:1.1;margin-top:5px}.gi div{border-radius:4px;aspect-ratio:1/.92;padding:6px 8px;display:flex;flex-direction:column;justify-content:space-between}.gi i,.q i{font-style:normal;font-weight:700;font-size:14px;line-height:1}.gi b{font-weight:900;font-size:29px;line-height:1}
.le{display:flex;justify-content:space-between;font-weight:700;margin-bottom:auto}.le i{display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:7px;vertical-align:-1px}
.u{border-top:3px solid;padding-top:9px;font-weight:800;display:flex;justify-content:space-between}
.t{position:relative;margin:-28px -32px 0;height:250px;background-size:cover;background-position:center 42%}.t h2{position:absolute;left:32px;bottom:-1px;background:#F5F2EA;font-size:34px;font-weight:900;line-height:1;padding:13px 18px 5px 0;box-shadow:-32px 0 #F5F2EA}
.c{font-size:10.5px;line-height:1.2;color:#555;margin:5px 0 2px}
.z{flex:1;display:grid;grid-template-columns:58px minmax(0,1fr);gap:15px;align-items:center;border-bottom:1.5px solid #CFC9BA}.z.e{border:0}.q{border-radius:4px;height:58px;padding:7px 8px;display:flex;flex-direction:column;justify-content:space-between}.q b{font-size:25px;font-weight:900;line-height:1}
.z p{font-size:17px;line-height:1.26}.z p b{font-size:21px;font-weight:900}.v .z p{font-size:15.5px;line-height:1.24}.v .z p b{font-size:19px}.v .t{height:196px}.g{font-size:13px;font-weight:800;color:#fff;background:#1B3B73;border-radius:3px;padding:1px 7px;margin-left:7px;vertical-align:2px}
.gr{background:#14452F;color:#fff}.gr .l em{color:#fff}.gr .d{position:relative;height:232px;margin:14px 0 0}.gr .d img{position:absolute;border-radius:6px;box-shadow:0 10px 26px rgba(0,0,0,.4)}
.gr p{font-size:20px;line-height:1.36;margin-top:12px}.gr h2{font-size:28px;font-weight:900;line-height:1.1;margin:10px 0 auto}"""
KOPF = '<div class="l"><em>Gude Laune</em><span>Weihnachtsferien 2026/27</span></div>'
TITEL = '<h1>21 Ferientage,<br>21 Ideen</h1><div>Weihnachtsferien und Hessenwoche mit Kindern in Frankfurt, Tag für Tag.</div>'


def tag(t, letzter):
    x = K.d(t[0])
    return (f'<div class="z{" e" if letzter else ""}"><div class="q a-{t[1]}"><i>{K.WDS[x.weekday()]}</i><b>{x.day}</b></div><p><b>{e(t[2])}</b>{"<span class=g>gratis</span>" if t[5] else ""}<br>{e(t[3])}. {e(t[4])}</p></div>')


def seiten():
    fuss = lambda a, b: f'<div class="u"><span>{a}</span><span>{b}</span></div>'
    out = [("karussell-1", f'<div class="f gr">{KOPF.replace("Weihnachtsferien 2026/27", "Kinder-Tipps Frankfurt")}<h1>Ein Upgrade<br>für Gude Laune</h1><div class="d"><img src="_d.png" style="left:0;top:0;width:476px;height:187px;object-fit:cover;object-position:top"><img src="_p.png" style="right:18px;top:22px;width:116px;height:208px;object-fit:cover;object-position:top;border:5px solid #161616;border-radius:18px"></div>'
            '<p>Weil Gude Laune bei euch so gut ankommt, hat unsere Seite ein Upgrade bekommen. 2027 wollen wir weiter wachsen.</p><h2>Wir wünschen frohe Weihnachten!</h2>' + fuss("Weiter wischen", "gude-laune.de") + "</div>", 675),
           ("karussell-2", f'<div class="f">{KOPF}{TITEL}{K.gitter(False)}{K.legende()}{fuss("Speichern und weiterleiten", "gude-laune.de")}</div>', 675)]
    for n, (titel, a, b, (bild, quelle), *lage) in enumerate(SEITEN):
        ts = T[a:b]
        out.append((f"karussell-{n + 3}", f'<div class="f{" v" if len(ts) > 3 else ""}"><div class="t" style="background-image:url({bild}){f";background-position:{lage[0]}" if lage else ""}"><h2>{e(titel)}</h2></div><div class="c">{e(quelle)}</div>'
                    + "".join(tag(t, t is ts[-1]) for t in ts) + fuss(K.spanne(ts[0][0], ts[-1][0]), "gude-laune.de") + "</div>", 675))
    out.append(("story-ferien", f'<div class="f s">{KOPF}{TITEL}{K.gitter(False)}{K.legende()}{fuss("Alle Links", "gude-laune.de")}</div>', 960))
    return out


if __name__ == "__main__":
    import sys
    from PIL import Image
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True); tmp = ROOT / "_ferien.html"
    with sync_playwright() as p:
        br = p.chromium.launch(**({"executable_path": sys.argv[1]} if len(sys.argv) > 1 else {}))
        for name, w, h, handy in (("_d.png", 1100, 606, False), ("_p.png", 390, 760, True)):  # die echte Webseite als Bild
            pg = br.new_context(viewport={"width": w, "height": h}, timezone_id="Europe/Berlin", is_mobile=handy, device_scale_factor=2).new_page()
            pg.goto((ROOT / ("weihnachtsferien-frankfurt-mit-kindern.html" if handy else "index.html")).as_uri()); pg.wait_for_timeout(500); pg.screenshot(path=str(ROOT / name))
        pg = br.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
        for name, inhalt, h in seiten():
            tmp.write_text(f'<!DOCTYPE html><html lang="de"><meta charset="utf-8"><link rel="stylesheet" href="fonts/fonts.css"><style>{CSS}</style>{inhalt}', encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
            z = pg.evaluate("(()=>{const f=document.querySelector('.f');return f.scrollHeight-f.clientHeight})()")
            print(name, "läuft über: %d px" % z if z > 1 else "ok")
            Image.open(io.BytesIO(pg.screenshot(clip={"x": 0, "y": 0, "width": 540, "height": h}))).convert("RGB").save(OUT / f"{name}.jpg", quality=93, subsampling=0)
    for f in ("_ferien.html", "_d.png", "_p.png"): (ROOT / f).unlink(missing_ok=True)
