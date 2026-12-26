"""Motiv-Bibliothek ansehen, durchsuchen und für die Wochenausgabe vorschlagen.

python build/illu_bestand.py                       Bestand je Monat, nie genutzte Motive, offene Wunschliste
python build/illu_bestand.py --suche theater märchen   Motive zu Wörtern (Monat und letzte Nutzung dabei)
python build/illu_bestand.py --vorschlag           beste 3 Motive je kleinem Tipp der aktuellen Ausgabe
python build/illu_bestand.py --setzen              trägt fehlende "illu" in data/ausgabe.json ein
python build/illu_bestand.py --uebernehmen         fertig gezeichnete Wunschlisten-Motive (Bild liegt in img/illu/) in die Bibliothek übernehmen
python build/illu_bestand.py --uebersicht bild.jpg [monat]   Kontaktbogen zum Ansehen
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import illustrationen as I

MON = "Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez".split()
AUSGABE = I.ROOT / "data/ausgabe.json"
wann = lambda x: "ganzjährig" if not x.get("monate") else " ".join(MON[m - 1] for m in x["monate"])

def main():
    a, alt = sys.argv[1:], I.verlauf("9999")
    if not a:
        print(f"{len(I.BIB)} Motive, davon {sum(not x.get('monate') for x in I.BIB)} ganzjährig, {len(I.BIB) - len(alt)} noch nie benutzt")
        for m in range(1, 13):
            print(f"  {MON[m - 1]}: {sum(not x.get('monate') or m in x['monate'] for x in I.BIB)} verwendbar, {sum(m in x.get('monate', []) for x in I.BIB)} saisonal")
        ohne = [x["id"] for x in json.loads((I.ROOT / "data/illustrationen.json").read_text(encoding="utf-8"))["illustrationen"] if not (I.ROOT / x["datei"]).exists()]
        if ohne: print("FEHLER, Bilddatei fehlt:", ", ".join(ohne))
        w = I.ROOT / "data/illu_wunschliste.json"
        if w.exists():
            w = json.loads(w.read_text(encoding="utf-8"))
            print(f"Wunschliste: {len(w['fertige_eintraege'])} Einzelmotive, {len(w['weitere_boegen'])} weitere Bögen (Canva Pro bis {w['canva_pro_bis']})")
    elif a[0] == "--suche":
        ev = dict(titel=" ".join(a[1:]), text="")
        for p, x in sorted(((I.punkte(x, ev), x) for x in I.BIB), key=lambda y: -y[0]):
            if p or any(w.lower() in x["motiv"].lower() for w in a[1:]):
                print(f"{x['id']:28} {wann(x):24} zuletzt {alt.get(x['id'], 'nie'):11} {x['motiv']}")
    elif a[0] in ("--vorschlag", "--setzen"):
        D = json.loads(AUSGABE.read_text(encoding="utf-8")); zu = I.zuordnen(D); al = I.verlauf(D["von"])
        for ev in I.kleine_tipps(D):
            x = zu.get(id(ev))
            k = [y["id"] for y in I.kandidaten(ev, D["von"], alt=al)[:3]]
            print(f"{ev['titel'][:38]:40} -> {x['id'] if x else 'PIKTOGRAMM':28} {'(fest)' if ev.get('illu') else 'möglich: ' + ', '.join(k)}")
            if a[0] == "--setzen" and x and not ev.get("illu"):
                ev["illu"] = x["id"]
        if a[0] == "--setzen":
            AUSGABE.write_text(json.dumps(D, ensure_ascii=False, indent=2), encoding="utf-8")
    elif a[0] == "--uebernehmen":
        fw, fb = I.ROOT / "data/illu_wunschliste.json", I.ROOT / "data/illustrationen.json"
        w, b = (json.loads(f.read_text(encoding="utf-8")) for f in (fw, fb))
        D = json.loads(AUSGABE.read_text(encoding="utf-8")); da = {x["id"] for x in b["illustrationen"]}; rest = []
        for x in w["fertige_eintraege"]:
            datei = f"img/illu/{x['id']}.jpg"
            if x["id"] in da or not (I.ROOT / datei).exists():
                if x["id"] not in da: rest.append(x)
                continue
            neu = {"id": x["id"], "datei": datei, **{k: v for k, v in x.items() if k not in ("id", "motiv_en")}, "erste_ausgabe": f"{D['jahr']}-{D['nr']:02d}"}
            b["illustrationen"].append(neu); print("übernommen:", x["id"])
        w["fertige_eintraege"] = rest
        for f, j in ((fw, w), (fb, b)):
            f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(len(rest), "Motive noch offen")
    elif a[0] == "--uebersicht":
        from PIL import Image, ImageDraw
        m = int(a[2]) if len(a) > 2 else 0
        L = [x for x in I.BIB if not m or m in x.get("monate", [m])]
        n = 10; W = Image.new("RGB", (n * 204 + 4, -(-len(L) // n) * 222 + 4), "white"); d = ImageDraw.Draw(W)
        for i, x in enumerate(L):
            o = (i % n * 204 + 4, i // n * 222 + 4)
            W.paste(Image.open(I.ROOT / x["datei"]).convert("RGB").resize((200, 200)), o); d.text((o[0] + 2, o[1] + 203), x["id"], fill="black")
        W.save(a[1], quality=88); print(len(L), "Motive ->", a[1])
    else:
        sys.exit(__doc__)

if __name__ == "__main__":
    main()
