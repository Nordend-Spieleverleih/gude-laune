"""Prüft die Abwechslungs-Regel (vom Herausgeber festgelegt am 16.12.2026).

Aufruf vor jedem Commit einer neuen Ausgabe:  python build/abwechslung.py
Vergleicht data/ausgabe.json mit den Ausgaben der letzten Wochen in archiv/.

FEHLER (Ausgabe so nicht veröffentlichen):
  1. Dasselbe Angebot war in einer der 3 vorigen Ausgaben (= höchstens alle 4 Wochen).
  2. Mehr als ein Tipp vom selben Ort/Veranstalter in einer Ausgabe.
HINWEIS (möglichst ändern):
  3. Ein Ort war schon in beiden vorigen Ausgaben dabei.
  4. Mehr als 2 Tipps zum selben Thema.
  5. Weniger als 5 verschiedene Stadtteile.
  6. Derselbe Flohmarkt wie in der Vorwoche.

Ausnahme nur mit Begründung im Eintrag: "ausnahme": "…" (z. B. Merkliste, Orangerie, einmaliges Sonderprogramm).
Optionales Feld "ort" im Eintrag = Ort/Veranstalter, falls er nicht im Text steht.
"""
import collections, datetime, difflib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import motive

ROOT = Path(__file__).resolve().parent.parent
SPERRE = 3

# Dauerangebote, die unter wechselnden Titeln laufen
SERIEN = {
    "TechnoTHEK": r"technothek",
    "Vorlesegeschichten (KiBi/Bibliotheken)": r"vorlesegeschichten",
    "Kinderbibliothek Holzhausenschlösschen": r"kinderbibliothek.*holzhausen|holzhausen.*kinderb",
    "Offene Kinderwerkstatt (Museum für Kommunikation)": r"kinderwerkstatt|museum für kommunikation",
    "Offene Werkstatt (Junges Museum)": r"junge[sn]? museum",
    "Forschungswerkstatt Senckenberg": r"forschungswerkstatt",
    "Dauerausstellung Senckenberg": r"dinosaurier im senckenberg|familienführung senckenberg",
    "Kinder-Weihnachtsmarkt Mainkai": r"kinder-?weihnachtsmarkt|weihnachtsschiff",
}
ORTE = {
    "KiBi": r"\bkibi\b", "Senckenberg": r"senckenberg", "Papageno-Theater": r"papageno",
    "Junges Museum": r"junge[sn]? museum", "Museum für Kommunikation": r"museum für kommunikation",
    "Struwwelpeter-Museum": r"struwwelpeter", "Zoo": r"\bzoo\b|grzimek", "Holzhausenschlösschen": r"holzhausen",
    "Weihnachtsmarkt Mainkai": r"mainkai|weihnachtsschiff", "Titusforum": r"titusforum",
    "Abenteuerspielplatz/Spielmobil": r"spielmobil|abenteuerspielplatz", "Städel": r"städel", "Schirn": r"schirn",
    "Palmengarten": r"(?:winterlichter|tropen\w*|im) (?:im )?(?:gesellschaftshaus )?palmengarten", "Zentralbibliothek": r"zentralbibliothek",
    "Experiminta": r"experiminta", "Orangerie": r"orangerie",
}
THEMEN = {"buch": "Lesen", "kino": "Lesen", "theater": "Theater", "musik": "Musik", "basteln": "Basteln", "roboter": "Technik",
          "forschen": "Forschen", "museum": "Museum", "dino": "Museum", "tier": "Tiere", "baum": "Natur", "palme": "Natur", "eis": "Sport"}
LESEN = re.compile(r"vorles|bilderbuch|bücher|bibliothek|storytime|kamishibai|lesestoff")

def tipps(D):
    w = D["wochenende"]
    return [w["samstag"], w["sonntag"]] + w["samstag"].get("weitere", []) + w["sonntag"].get("weitere", []) + D["woche"]

def s(ev): return (ev["titel"] + " " + ev.get("text", "")).lower()
def serie(ev): return next((n for n, rx in SERIEN.items() if re.search(rx, s(ev))), None)
def ort(ev): return ev.get("ort") or next((n for n, rx in ORTE.items() if re.search(rx, s(ev))), None)
def norm(t): return re.sub(r"[^a-zäöüß ]", "", t.lower()).strip()

def thema(ev):
    if LESEN.search(s(ev)): return "Lesen"
    return THEMEN.get(motive.motiv_name(ev))

def gleich(a, b):
    if serie(a) and serie(a) == serie(b): return serie(a)
    if difflib.SequenceMatcher(None, norm(a["titel"]), norm(b["titel"])).ratio() >= .82: return b["titel"]
    return None

def pruefen(D, alte):
    """alte = frühere Ausgaben, neueste zuerst. Gibt (fehler, hinweise) zurück."""
    fehler, hinweise, T = [], [], tipps(D)
    for ev in T:
        if ev.get("ausnahme"):
            hinweise.append(f'Ausnahme „{ev["titel"]}“: {ev["ausnahme"]}'); continue
        for A in alte[:SPERRE]:
            g = next((g for b in tipps(A) if (g := gleich(ev, b))), None)
            if g:
                fehler.append(f'„{ev["titel"]}“ lief schon in Nr. {A["nr"]} ({g}) – frühestens 4 Wochen danach wieder.'); break
    o = collections.defaultdict(list)
    for ev in T:
        if ort(ev) and not ev.get("ausnahme"): o[ort(ev)].append(ev["titel"])
    for n, t in o.items():
        if len(t) > 1: fehler.append(f'{len(t)} Tipps vom selben Ort ({n}): {", ".join(t)} – nur einer pro Ausgabe.')
        if len(alte) > 1 and all(any(ort(x) == n for x in tipps(A)) for A in alte[:2]):
            hinweise.append(f"{n} war schon in beiden vorigen Ausgaben dabei.")
    for n, k in collections.Counter(filter(None, map(thema, T))).items():
        if k > 2: hinweise.append(f"{k} Tipps zum Thema {n} – höchstens 2.")
    st = {ev["stadtteil"] for ev in T}
    if len(st) < 5: hinweise.append(f"Nur {len(st)} Stadtteile: {', '.join(sorted(st))}.")
    if alte:
        vor = {norm(f["titel"]) for f in alte[0].get("flohmarkt", [])}
        hinweise += [f'Flohmarkt „{f["titel"]}“ war schon in der Vorwoche dabei.' for f in D.get("flohmarkt", []) if norm(f["titel"]) in vor]
    return fehler, hinweise

def archiv(vor):
    """Frühere Ausgaben (Datum vor `vor`), neueste zuerst; nur innerhalb der letzten 4 Wochen gesperrt."""
    al = [json.loads(f.read_text(encoding="utf-8")) for f in (ROOT / "archiv").glob("*.json")]
    grenze = (datetime.date.fromisoformat(vor) - datetime.timedelta(weeks=SPERRE)).isoformat()
    return sorted((a for a in al if grenze <= a["von"] < vor), key=lambda a: a["von"], reverse=True)

def gesperrt(vor):
    g = {}
    for A in archiv(vor):
        for ev in tipps(A):
            g.setdefault(serie(ev) or ev["titel"], A["nr"])
    return g

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--gesperrt":  # Montag der neuen Woche, JJJJ-MM-TT
        print("Diese Angebote pausieren (zuletzt in Nr.):")
        for n, nr in sorted(gesperrt(sys.argv[2]).items()): print(f"  - {n} ({nr})")
        sys.exit()
    D = json.loads((ROOT / "data/ausgabe.json").read_text(encoding="utf-8"))
    f, h = pruefen(D, archiv(D["von"]))
    for x in f: print("FEHLER:", x)
    for x in h: print("HINWEIS:", x)
    print(f'Ausgabe {D["nr"]}: {len(f)} Fehler, {len(h)} Hinweise.' + ("" if f else " Abwechslung in Ordnung."))
    sys.exit(1 if f else 0)
