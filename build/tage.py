"""Tagesbilder für Instagram und Facebook, die Link-Seite /heute und der Post-Plan der Woche.

  social/tage/JJJJ-MM-TT-story.jpg  – Story 1080×1920 je Tag (geht am VORABEND um 19 Uhr online)
  social/tage/JJJJ-MM-TT.jpg        – Karussellbild 1080×1350 je Tag
  social/tage/JJJJ-NN-woche.jpg     – Wochenüberblick (Reserve, seit 22.12.2026 nicht mehr im Sonntagspost)
  social/tage/plan-JJJJ-NN.json     – was wann mit welchem Text gepostet wird
  heute.html                        – feste Adresse für den Link in der Instagram-Bio

Regeln: eine Schrift (Nunito, nur das Logo ist kursiv), drei Schriftgrößen, eine Textfarbe.
Auf den Bildern steht das Datum und nie „heute“ oder „morgen“, weil die Story über Nacht läuft.

Aufruf nach build.py:  python build/tage.py [--nur-seite]
"""
import datetime
import json
import re
import sys
from zoneinfo import ZoneInfo

import build as G  # gleiche Daten, Farben und Helfer wie die Zeitung
import illustrationen
import motive

ROOT, D, e, d = G.ROOT, G.D, G.e, G.d
OUT = ROOT / "social" / "tage"
KEY = f'{D["jahr"]}-{D["nr"]:02d}'
BASIS = "https://gude-laune.de/social/tage/"
UHR = datetime.time(19, 0)
TZ = ZoneInfo("Europe/Berlin")
ZU = illustrationen.zuordnen({**D, "von": max(D["von"], illustrationen.AB)})


def datum(t, wt=True):
    x = d(t)
    return (f"{G.WD[x.weekday()]}, " if wt else "") + f"{x.day}. {G.MON[x.month]}"


def tage():
    """Alle Termine je Tag: [(datum, [haupttipp, weitere …])]"""
    out = {}
    for ev in D["woche"]:
        out.setdefault(ev["datum"], []).append(ev)
    bis = d(D["bis"])
    for name, x in (("samstag", bis - datetime.timedelta(1)), ("sonntag", bis)):
        ev = D["wochenende"][name]
        out.setdefault(x.isoformat(), []).extend([ev] + ev.get("weitere", []))
    for ev in D.get("flohmarkt", []):
        if ev["datum"] in out:
            out[ev["datum"]].append(ev)
    return sorted(out.items())


def bild(ev):
    if ev.get("bild"):
        return f'<div class="foto" style="background-image:url({e(ev["bild"])});background-position:{e(ev.get("bildpos") or "center")}"></div>', ev.get("bildquelle", "")
    x = ZU.get(id(ev))
    if x:
        return f'<div class="illu"><img src="{illustrationen.gross(x)}" alt=""></div>', "Illustration: mit KI erstellt"
    n = motive.motiv_name(ev)
    return f'<div class="illu" style="background:{motive.FLAECHE.get(n, "#FBE3DE")}">{motive.svg(n, 200, "ki")}</div>', ""


def txt(ev):
    """Uhrzeiten nicht am Zeilenende trennen (17–21 Uhr)."""
    s = re.sub(r"(\d)–(\d)", "\\1\u2060–\u2060\\2", e(ev["text"]))
    return re.sub(r"(\d) (Uhr|J\.)", "\\1\u00a0\\2", s)


def gratis(ev):
    return '<span class="gratis">gratis</span>' if ev.get("gratis") else ""


CSS = f"""*{{box-sizing:border-box;margin:0}}
body{{width:540px;background:{G.PAPER};color:#161616;font-family:Nunito,sans-serif;font-size:19px;line-height:1.36}}
.f{{width:540px;display:flex;flex-direction:column;overflow:hidden}}
.story{{height:960px;padding:112px 36px 150px}} .post{{height:675px;padding:26px 32px 24px}}
.logo{{font-family:'Libre Caslon Text',serif;font-style:italic;font-size:30px;line-height:1;color:{G.LOGO}}}
.kopf{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #161616;padding-bottom:10px}}
h1{{font-size:38px;line-height:1.1;font-weight:900;margin:14px 0 14px}}
.foto,.illu{{flex:1 1 0;min-height:120px;border-radius:8px;overflow:hidden;background:#fff center/cover}}
.illu{{display:flex;align-items:center;justify-content:center;background:#F3E4CF}} .illu img{{height:100%;aspect-ratio:1;object-fit:cover}}
.quelle{{font-size:11px;margin:4px 0 8px;min-height:15px;opacity:.75}}
h2{{font-size:27px;line-height:1.15;font-weight:900;margin-bottom:3px}}
.post h1{{margin:12px 0}} .post{{font-size:17.5px}}
.story .illu img{{width:100%;height:100%;aspect-ratio:auto}}
.story.voll{{font-size:17px;padding-top:104px;padding-bottom:140px}} .post.voll{{font-size:15.5px;line-height:1.3;padding:20px 32px 16px}}
.post.voll h1{{margin:8px 0;font-size:34px}} .voll .mehr{{margin-top:8px;padding-top:7px}} .voll .fuss{{margin-top:9px;padding-top:8px}} .voll .quelle{{margin-bottom:4px}} .voll .gratis{{font-size:13px;padding:3px 8px 4px}}
b.o{{font-weight:800}}
.mehr{{border-top:1.5px solid #161616;margin-top:11px;padding-top:9px}}
.mehr b{{font-weight:900}}
.gratis{{display:inline-block;background:{G.B};color:#fff;font-size:15px;font-weight:800;line-height:1;padding:5px 9px 6px;border-radius:5px;margin-left:8px;vertical-align:middle}}
.fuss{{border-top:3px solid #161616;margin-top:14px;padding-top:10px;font-weight:800;display:flex;justify-content:space-between}}
.zeile{{flex:1;display:grid;grid-template-columns:52px 1fr;align-items:center;border-top:1.5px solid #cfc9ba}}
.zeile:first-child{{border-top:0}} .zeile b{{font-weight:900}} .liste{{flex:1;display:flex;flex-direction:column}}
"""


def folie(t, evs, story):
    h, rest = evs[0], evs[1:]
    b, quelle = bild(h)
    voll = " voll" if len(evs) >= 4 else ""
    mehr = "".join(f'<div class="mehr"><b>{e(x["titel"])}</b> · {e(x["stadtteil"])}{gratis(x)}<br>{txt(x)}</div>' for x in rest)
    fuss = ("<span>Alle Links</span><span>gude-laune.de/heute</span>" if story
            else "<span>Speichern &amp; weiterleiten</span><span>gude-laune.de/heute</span>")
    return (f'<div class="f {"story" if story else "post"}{voll}"><div class="kopf"><span class="logo">Gude Laune</span><span>Kinder-Tipps Frankfurt</span></div>'
            f'<h1>{datum(t)}</h1>{b}<div class="quelle">{e(quelle)}</div>'
            f'<h2>{e(h["titel"])}{gratis(h)}</h2><div><b class="o">{e(h["stadtteil"])}.</b> {txt(h)}</div>{mehr}<div class="fuss">{fuss}</div></div>')


def ueberblick():
    z = "".join(f'<div class="zeile"><b>{G.WDS[d(t).weekday()]}</b><span><b>{e(evs[0]["titel"])}</b> · {e(evs[0]["stadtteil"])}{gratis(evs[0])}'
                + (f'<br>+ {len(evs) - 1} weitere{"r" if len(evs) == 2 else ""} Tipp{"s" if len(evs) > 2 else ""}' if len(evs) > 1 else "")
                + "</span></div>" for t, evs in tage())
    v, b = d(D["von"]), d(D["bis"])
    von = f"{v.day}." if v.month == b.month else f"{v.day}. {G.MON[v.month]}"
    return (f'<div class="f post"><div class="kopf"><span class="logo">Gude Laune</span><span>Nr. {D["nr"]}</span></div>'
            f'<h1>Frankfurt mit Kindern, {von}–{b.day}. {G.MON[b.month]}</h1><div class="liste">{z}</div>'
            f'<div class="fuss"><span>Wischen: jeder Tag einzeln →</span></div></div>')


def rendern():
    import io
    from PIL import Image
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    grenze = (d(D["von"]) - datetime.timedelta(14)).isoformat()
    for alt in OUT.glob("20??-??-??*.jpg"):  # alte Tagesbilder aufräumen
        if alt.name[:10] < grenze:
            alt.unlink()
    auftraege = [(f"{KEY}-woche.jpg", ueberblick(), 675)]
    for t, evs in tage():
        auftraege += [(f"{t}-story.jpg", folie(t, evs, True), 960), (f"{t}.jpg", folie(t, evs, False), 675)]
    tmp = ROOT / "_tage.html"
    with sync_playwright() as p:
        try:
            br = p.chromium.launch()
        except Exception:
            br = p.chromium.launch(channel="chrome")
        pg = br.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
        for name, inhalt, h in auftraege:
            tmp.write_text(f'<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="fonts/fonts.css"><style>{CSS}</style>{inhalt}', encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(250)
            zuviel = pg.evaluate("(()=>{const f=document.querySelector('.f');return f.scrollHeight-f.clientHeight})()")
            if zuviel > 1:
                print(f"ACHTUNG: {name} läuft um {zuviel} px über – Texte kürzen")
            png = pg.screenshot(clip={"x": 0, "y": 0, "width": 540, "height": h})
            Image.open(io.BytesIO(png)).convert("RGB").save(OUT / name, quality=92, subsampling=0)
            print("Tagesbild:", name)
        br.close()
    tmp.unlink()


def utc(tag):
    return datetime.datetime.combine(tag, UHR, TZ).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def plan():
    import social
    alle, start = tage(), d(D["von"]) - datetime.timedelta(1)
    tags = social.hashtags()
    tags = " ".join((tags.split() if isinstance(tags, str) else tags)[:12])
    zeilen = "\n".join(f'{G.WDS[d(t).weekday()]}: {evs[0]["titel"]} ({evs[0]["stadtteil"]})' for t, evs in alle)
    kopf = f'Gude Laune Nr. {D["nr"]}: die Kinder-Tipps für Frankfurt vom {datum(D["von"], False)} bis {datum(D["bis"], False)}.\n\n{zeilen}\n\n'
    # Feld "instagram" im Eintrag (z. B. "@theateremotion"): Veranstalter wird in den Instagram-Texten genannt.
    def dabei(evs):
        k = list(dict.fromkeys(x["instagram"] for x in evs if x.get("instagram")))
        return f'Mit dabei: {", ".join(k)}\n\n' if k else ""
    # Sonntags immer die HAUPTAUSGABE (Herausgeber, 22.12.2026): Instagram ganze Seite im 4:5-Format, dahinter die Tage;
    # Facebook die komplette Zeitungsseite als Einzelbild (in einem Album würde sie zur Kachel beschnitten).
    posts = [{"art": "karussell", "kanal": "instagram", "zeit": utc(start),
              "bilder": [f"https://gude-laune.de/social/ausgabe{D['nr']}-seite.png"] + [f"{BASIS}{t}.jpg" for t, _ in alle],
              "text": kopf + f"Alle Uhrzeiten und Links: gude-laune.de/heute (Link in der Bio). Gern in die Kita-Gruppe weiterleiten!\n\n{dabei([x for _, evs in alle for x in evs])}{tags}"},
             {"art": "fotos", "kanal": "facebook", "zeit": utc(start),
              "bilder": [f"https://gude-laune.de/archiv/{KEY}.png"],
              "text": kopf + "Alle Uhrzeiten und Links: https://gude-laune.de/heute"}]
    for t, _ in alle:
        for k in ("instagram", "facebook"):
            posts.append({"art": "story", "kanal": k, "zeit": utc(d(t) - datetime.timedelta(1)), "fuer": t, "bilder": [f"{BASIS}{t}-story.jpg"]})
    we = [(t, evs) for t, evs in alle if d(t).weekday() >= 5]
    txt = "Das Wochenende in Frankfurt mit Kindern:\n\n" + "\n\n".join(
        datum(t) + "\n" + "\n".join(f'• {x["titel"]} ({x["stadtteil"]}): {x["text"]}' for x in evs) for t, evs in we)
    links = "\n".join(f'{x["titel"]}: {x["link"]}' for _, evs in we for x in evs if x.get("link"))
    fr = utc(d(D["bis"]) - datetime.timedelta(2))
    b = [f"{BASIS}{t}.jpg" for t, _ in we]
    posts += [{"art": "karussell", "kanal": "instagram", "zeit": fr, "bilder": b, "text": f"{txt}\n\nAlle Links: gude-laune.de/heute (Link in der Bio)\n\n{dabei([x for _, evs in we for x in evs])}{tags}"},
              {"art": "fotos", "kanal": "facebook", "zeit": fr, "bilder": b, "text": f"{txt}\n\nLinks:\n{links}"}]
    (OUT / f"plan-{KEY}.json").write_text(json.dumps({"ausgabe": KEY, "posts": posts}, ensure_ascii=False, indent=1), encoding="utf-8")


def seite():
    """gude-laune.de/heute: heutiger Tag zuerst, ab 19 Uhr der nächste. Ohne JavaScript: ganze Woche."""
    bl = ""
    for t, evs in tage():
        k = "".join(f'<a class="k" href="{e(x.get("link") or "/")}" rel="noopener"><b>{e(x["titel"])}</b>{gratis(x)}<br>{e(x["stadtteil"])}. {e(x["text"])}<span>Details beim Veranstalter</span></a>' for x in evs)
        bl += f'<section data-t="{t}"><h2>{datum(t)}</h2>{k}</section>'
    ausgaben = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "archiv").glob("*.json"))]
    G.themen_seiten(ausgaben, schreiben=False)  # füllt Menü und Fußbereich
    css = f""".h{{max-width:640px;margin:0 auto}}.h h1{{font-size:28px;line-height:1.15;font-weight:900;margin:0;padding-bottom:12px;border-bottom:3px solid}}.h h2{{font-size:23px;line-height:1.15;font-weight:900;margin:24px 0 10px}}
.h .k{{display:block;background:#fff;border-radius:4px;padding:15px 18px;margin-bottom:10px;color:inherit;text-decoration:none;font-size:17px;line-height:1.45}}.h .k b{{font-weight:900;font-size:19px}}.h .k span:last-child{{display:block;font-weight:800;margin-top:6px;color:{G.B}}}
.gratis{{background:{G.B};color:#fff;font-size:14px;font-weight:800;padding:2px 8px;border-radius:4px;margin-left:8px}}.h .u{{margin-top:26px;border-top:1px solid #C9C4B8;padding-top:8px}}.h .u a{{color:{G.B};font-weight:800;display:block;padding:8px 0}}[hidden]{{display:none!important}}@media (max-width:640px){{.h{{padding:6px 8px 0}}}}"""
    js = """var n=new Date(),z=new Date(n.getTime()+(n.getHours()>=19?864e5:0)),s=z.getFullYear()+'-'+('0'+(z.getMonth()+1)).slice(-2)+'-'+('0'+z.getDate()).slice(-2);
var l=[].slice.call(document.querySelectorAll('section[data-t]')),o=l.filter(function(x){return x.dataset.t>=s});if(o.length)l.forEach(function(x){x.hidden=x.dataset.t<s});"""
    (ROOT / "heute.html").write_text(G.rahmen.seite("Heute mit Kindern in Frankfurt", "Die Kinder-Tipps für Frankfurt nach Tagen, mit Links zu allen Veranstaltern.",
        f'<div class="h">{G.ferien.band() if D["von"] <= G.ratgeber.FERIEN_BIS else ""}<h1>Heute und in den nächsten Tagen</h1>{bl}<div class="u"><a href="./">Zur ganzen Wochenausgabe</a><a href="{G.WHATSAPP}">WhatsApp-Kanal folgen</a>'
        f'<a href="https://nordend-spieleverleih.de/">Anzeige: Spiele leihen beim Nordend-Spieleverleih</a></div></div><script>{js}</script>',
        aktiv="heute", css=css, mit_spalte=False).replace('<meta name="viewport"', '<meta name="robots" content="noindex,follow"><meta name="viewport"', 1), encoding="utf-8")


if __name__ == "__main__":
    seite()
    if "--nur-seite" not in sys.argv:
        rendern()
        plan()
