"""Eigene Illustrationen (Kinderbuch-Druck-Stil) für die kleinen Tipps.

Bibliothek: data/illustrationen.json + img/illu/*.jpg
Reihenfolge je Tipp:
  1. "illu": "<id>" im Eintrag (so macht es die Wochenproduktion – jede Ausgabe bekommt eigene Motive)
  2. sonst ein passendes Motiv aus der Bibliothek (Stichworte, Saison; kein Motiv doppelt in einer Ausgabe).
     Passen mehrere ähnlich gut, kommt das, das am längsten nicht zu sehen war (Verlauf: "illu" in archiv/*.json).
     Vorschläge fest eintragen: python build/illu_bestand.py --setzen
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

def haupt_tipps(D):
    """Wochenend-Haupt-Tipps ohne Foto, die per "illu" eine Bibliotheks-Illustration bekommen (Herausgeber, 27.12.2026)."""
    w = D["wochenende"]
    return [ev for ev in (w["samstag"], w["sonntag"]) if not ev.get("bild") and ev.get("illu")]

def kleine_tipps(D):
    w = D["wochenende"]
    return w["samstag"].get("weitere", []) + w["sonntag"].get("weitere", []) + D["woche"]

def verlauf(von):
    """{motiv-id: letzte Woche}, nur Ausgaben vor der Woche „von“ – so bleibt die Auswahl einer Woche immer gleich."""
    out = {}
    for f in sorted((ROOT / "archiv").glob("20*.json")):
        A = json.loads(f.read_text(encoding="utf-8"))
        if A["von"] < von:
            for ev in haupt_tipps(A) + kleine_tipps(A):
                if ev.get("illu"):
                    out[ev["illu"]] = max(A["von"], out.get(ev["illu"], ""))
    return out

def punkte(x, ev):
    """Wie gut passt Motiv x zum Tipp? Titel zählt dreifach, eindeutige Wörter („genau“) weit mehr als Themen."""
    treffer = lambda w, s: bool(re.search(r"\b" + re.escape(w), s))
    titel, text = ev["titel"].lower(), ev["text"].lower()
    p = sum(len(w) * (3 * treffer(w, titel) + treffer(w, text)) for w in x["stichworte"])
    p += max([100 * treffer(w, titel) + 40 * treffer(w, text) for w in x.get("genau", [])], default=0)
    return p

def kandidaten(ev, von, benutzt=(), alt=None):
    """Passende Motive, bestes zuerst. Ähnlich gute (ab 70 % der besten Punktzahl) rotieren."""
    monat, alt = int(von[5:7]), verlauf(von) if alt is None else alt
    r = [(punkte(x, ev), x) for x in BIB if x["id"] not in benutzt and not x.get("nur_mit_id")
         and (not x.get("monate") or monat in x["monate"])]
    r = [(p, x) for p, x in r if p]
    if not r:
        return []
    best = max(p for p, _ in r)
    return [x for p, x in sorted(r, key=lambda y: (y[0] < .7 * best, alt.get(y[1]["id"], ""), -y[0]))]

def zuordnen(D):
    """Gibt {id(eintrag): illustration} zurück. Vor AB: leer (Piktogramme wie früher)."""
    if D["von"] < AB:
        return {}
    tipps, out, benutzt = kleine_tipps(D), {}, set()
    for ev in haupt_tipps(D) + tipps:
        x = NACH_ID.get(ev.get("illu"))
        if x:
            out[id(ev)] = x; benutzt.add(x["id"])
    offen = [ev for ev in tipps if id(ev) not in out and ev.get("illu") != ""]
    if offen:
        alt = verlauf(D["von"])
        # eindeutigste Tipps zuerst, damit z. B. „Rotkäppchen“ sein Motiv sicher bekommt
        offen.sort(key=lambda ev: -max([punkte(x, ev) for x in BIB], default=0))
        for ev in offen:
            k = kandidaten(ev, D["von"], benutzt, alt)
            if k:
                out[id(ev)] = k[0]; benutzt.add(k[0]["id"])
    return out

def gross(x):
    """Pfad der großen Fassung (1080 px) für Storys und Karussell, sonst die normale."""
    g = f'img/illu/gross/{x["id"]}.webp'
    return g if (ROOT / g).exists() else x["datei"]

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
