"""Eigene Illustrationen (Kinderbuch-Druck-Stil) für die kleinen Tipps.

Bibliothek: data/illustrationen.json + img/illu/*.jpg
Reihenfolge je Tipp:
  1. "illu": "<id>" im Eintrag (so macht es die Wochenproduktion – jede Ausgabe bekommt eigene Motive)
  2. sonst ein passendes Motiv aus der Bibliothek (Stichworte, Saison; kein Motiv doppelt in einer Ausgabe)
  3. sonst das gezeichnete Piktogramm aus motive.py auf einer gleich großen Farbkachel
"""
import json, re
from pathlib import Path
import motive

ROOT = Path(__file__).resolve().parent.parent
AB = "2026-12-21"  # ab Ausgabe 52/2026; ältere Ausgaben im Archiv behalten ihre Piktogramme
KACHEL = {"#1B3B73": "#1B3B73"}

def bibliothek():
    f = ROOT / "data/illustrationen.json"
    if not f.exists():
        return []
    return [x for x in json.loads(f.read_text(encoding="utf-8"))["illustrationen"] if (ROOT / x["datei"]).exists()]

BIB = bibliothek()
NACH_ID = {x["id"]: x for x in BIB}

def kleine_tipps(D):
    w = D["wochenende"]
    return w["samstag"].get("weitere", []) + w["sonntag"].get("weitere", []) + D["woche"]

def zuordnen(D):
    """Gibt {id(eintrag): illustration} zurück. Vor AB: leer (Piktogramme wie früher)."""
    if D["von"] < AB:
        return {}
    tipps, out, benutzt = kleine_tipps(D), {}, set()
    for ev in tipps:
        x = NACH_ID.get(ev.get("illu"))
        if x:
            out[id(ev)] = x; benutzt.add(x["id"])
    monat = int(D["von"][5:7])
    for ev in tipps:
        if id(ev) in out or ev.get("illu") == "":
            continue
        s = (ev["titel"] + " " + ev["text"]).lower()
        best = (0, None)
        for x in BIB:
            if x["id"] in benutzt or x.get("nur_mit_id") or (x.get("monate") and monat not in x["monate"]):
                continue
            p = sum(len(w) for w in x["stichworte"] if re.search(r"\b" + re.escape(w), s))
            if p > best[0]:
                best = (p, x)
        if best[1]:
            out[id(ev)] = best[1]; benutzt.add(best[1]["id"])
    return out

def bild(ev, D, zu, klasse):
    """Illustration oder Piktogramm-Kachel (ab AB), davor das kleine Piktogramm."""
    if D["von"] < AB:
        return motive.icon(ev, 30 if klasse == "kl" else 32)
    x = zu.get(id(ev))
    if x:
        return f'<img class="il {klasse}" src="{x["datei"]}" alt="" loading="lazy">'
    n = motive.motiv_name(ev)
    return f'<span class="il {klasse} kachel" style="background:{motive.FLAECHE.get(n, "#FBE3DE")}">{motive.svg(n, 56 if klasse == "gr" else 46, "ki")}</span>'

CSS = """
.il{float:right;display:block;border-radius:4px;object-fit:cover;margin:2px 0 4px 12px} .il.gr{width:92px;height:92px} .il.kl{width:74px;height:74px}
.il.kachel{display:flex;align-items:center;justify-content:center}
.neu .more:after,.neu .wk:after{content:'';display:block;clear:both}
.neu .pic,.neu .pic img,.neu .pic .illu{height:165px}
"""
