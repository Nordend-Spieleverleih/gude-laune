"""Baut die Gude-Laune-Wochenausgabe.

Liest data/ausgabe.json + data/anzeigen.json und erzeugt:
  ausgabe.html  – Zeitungsseite 800 x 1130 (Vorlage für das Bild)
  ausgabe.png   – das WhatsApp-Wochenbild (nur mit --png)
  index.html    – die Webseite gude-laune.de

Optionen:
  --wetter   holt die Tagestemperaturen von Open-Meteo (braucht Internet)
  --bilder   lädt Bilder mit http-Adresse herunter nach img/
  --png      rendert ausgabe.png mit Playwright
"""
import json, urllib.parse, sys, datetime, html, re, urllib.request, hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import motive
import illustrationen
import ratgeber
import ferien
import nordend
import partner
import rahmen
import schulweg

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data/ausgabe.json").read_text(encoding="utf-8"))
ADS = json.loads((ROOT / "data/anzeigen.json").read_text(encoding="utf-8"))
SPIELE = json.loads((ROOT / "data/spiele.json").read_text(encoding="utf-8"))["spiele"] if (ROOT / "data/spiele.json").exists() else []
ARGS = set(sys.argv[1:])

B, A, PAPER = "#1B3B73", "#E25D4A", "#F5F2EA"
LOGO = "#14452F"  # Dunkelgrün aus dem Profilbild (Schriftzug Gude Laune)
WD = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
WDS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
MON = ["", "Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
e = lambda s: html.escape(str(s or "")).replace(" €", "\u00a0€")  # Betrag und € nie trennen
d = datetime.date.fromisoformat
WEB = False  # True, solange die Webseite gebaut wird (dann ohne Zeitungskopf, der steht im Rahmen); beim Wochenbild immer False

def fest(t):
    """Tag und Monat nicht am Zeilenende trennen."""
    return re.sub(r"(\d\.) (?=[A-ZÄÖÜ])", "\\1\u00a0", t)

def spanne(von, bis):
    """'21.–27. Dezember 2026', über Monats- und Jahreswechsel hinweg richtig."""
    a, b = d(von), d(bis)
    if a.year != b.year: return f"{a.day}. {MON[a.month]} {a.year} – {b.day}. {MON[b.month]} {b.year}"
    if a.month != b.month: return f"{a.day}. {MON[a.month]} – {b.day}. {MON[b.month]} {b.year}"
    return f"{a.day}.–{b.day}. {MON[b.month]} {b.year}"

# ---------------------------------------------------------------- Wetter
def wetter_holen():
    url = ("https://api.open-meteo.com/v1/forecast?latitude=50.11&longitude=8.68"
           "&daily=temperature_2m_max,weather_code&timezone=Europe%2FBerlin"
           f"&start_date={D['von']}&end_date={D['bis']}")
    with urllib.request.urlopen(url, timeout=20) as r:
        j = json.load(r)
    def sym(c):
        if c in (0, 1): return "sonne"
        if c == 2: return "heiter"
        if c in (3, 45, 48): return "wolke"
        if c in (71, 73, 75, 77, 85, 86): return "schnee"
        return "regen"
    D["wetter"] = [{"datum": t, "temp": round(x), "symbol": sym(c)}
                   for t, x, c in zip(j["daily"]["time"], j["daily"]["temperature_2m_max"], j["daily"]["weather_code"])]
    D["wetter_echt"] = True

def wetter_aus_archiv():
    """Wetterdienst nicht erreichbar oder Bau ohne --wetter: das zuletzt gespeicherte echte Wetter dieser Ausgabe behalten."""
    f = ROOT / "archiv" / f'{D["jahr"]}-{D["nr"]:02d}.json'
    if D.get("wetter_echt") or not f.exists(): return
    alt = json.loads(f.read_text(encoding="utf-8"))
    if alt.get("wetter_echt") and alt.get("von") == D["von"]:
        D["wetter"], D["wetter_echt"] = alt["wetter"], True

# ---------------------------------------------------------------- Bilder
def spiele_laden():
    """Lädt die Fotos aller Spiele vom Spieleverleih nach produkte/spiele/ (verkleinert)."""
    from io import BytesIO
    from PIL import Image
    ziel = ROOT / "produkte" / "spiele"; ziel.mkdir(parents=True, exist_ok=True)
    for sp in SPIELE:
        f = ziel / f'{sp["id"]}.jpg'
        if not sp.get("quelle") or f.exists(): continue
        try:
            req = urllib.request.Request(sp["quelle"], headers={"User-Agent": "GudeLauneBot/1.0 (gude-laune.de)"})
            with urllib.request.urlopen(req, timeout=40) as r:
                im = Image.open(BytesIO(r.read())).convert("RGB")
            im.thumbnail((700, 700)); im.save(f, quality=82, optimize=True)
        except Exception as ex:
            print("Spiel-Foto nicht geladen:", sp["id"], ex)

def bilder_laden():
    (ROOT / "img").mkdir(exist_ok=True)
    for tag in ("samstag", "sonntag"):
        ev = D["wochenende"][tag]
        src = ev.get("bild", "")
        if src.startswith("http"):
            name = "img/" + hashlib.sha1(src.encode()).hexdigest()[:12] + ".jpg"
            req = urllib.request.Request(src, headers={"User-Agent": "GudeLauneBot/1.0 (gude-laune.de)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                (ROOT / name).write_bytes(r.read())
            ev["bild"] = name

# ---------------------------------------------------------------- Bausteine
def wicon(kind):
    sun = f'<circle cx="16" cy="13" r="6" fill="{A}"/><g stroke="{A}" stroke-width="2" stroke-linecap="round"><path d="M16 2v3M16 21v3M5 13h3M24 13h3M8 5l2 2M22 19l2 2M24 5l-2 2M10 19l-2 2"/></g>'
    cloud = '<path d="M8 24h16a5 5 0 0 0 0-10 7 7 0 0 0-13 2 4 4 0 0 0-3 8z" fill="#FFFFFF" stroke="#161616" stroke-width="1.5"/>'
    cloud_hi = '<path d="M8 21h16a5 5 0 0 0 0-10 7 7 0 0 0-13 2 4 4 0 0 0-3 8z" fill="#FFFFFF" stroke="#161616" stroke-width="1.5"/>'
    drops = f'<g stroke="{B}" stroke-width="2" stroke-linecap="round"><path d="M11 25l-1 4M17 25l-1 4M23 25l-1 4"/></g>'
    flakes = f'<g fill="{B}"><circle cx="11" cy="27" r="1.6"/><circle cx="17" cy="28" r="1.6"/><circle cx="23" cy="27" r="1.6"/></g>'
    body = {"sonne": sun, "wolke": cloud, "regen": cloud_hi + drops, "schnee": cloud_hi + flakes,
            "heiter": f'<circle cx="12" cy="11" r="6" fill="{A}"/>' + cloud}.get(kind, cloud)
    return f'<svg class="wi" width="30" height="30" viewBox="0 0 32 32" aria-label="{e(kind)}" role="img">{body}</svg>'

def gratis(flag):
    return ' <span class="gratis">GRATIS</span>' if flag else ""

def link(ev, inner):
    return f'<a href="{e(ev["link"])}">{inner}</a>' if ev.get("link") else inner

def tag_attr(datum):
    """Nur auf der Webseite: Datum am Element, damit der heutige Tag hervorgehoben werden kann."""
    return f' data-t="{datum}"' if WEB else ""

def wetterleiste():
    out = []
    for w in D["wetter"]:
        dt = d(w["datum"]); we = dt.weekday() >= 5
        out.append(f'<div class="wt{" we" if we else ""}"{tag_attr(w["datum"])}><div class="wd">{WDS[dt.weekday()]} <span>{dt.day}.{dt.month}.</span></div>'
                   f'<div class="tp">{w["temp"]}°</div>{wicon(w["symbol"])}</div>')
    return "".join(out)

def haupt_illu(ev):
    """Haupt-Tipp ohne Foto: Bibliotheks-Illustration (per "illu"), sonst die alte große Piktogramm-Illustration."""
    x = illustrationen.zuordnen(D).get(id(ev))
    if x:
        return (f'<div class="pic"><img src="{illustrationen.gross(x)}" alt="" style="object-fit:cover;object-position:center 45%"></div>'
                f'<div class="credit">Illustration: Gude Laune</div>')
    return f'<div class="pic">{motive.illustration(ev)}</div><div class="credit">Illustration: Gude Laune</div>'

def wochenend_spalte(tag, ev, dt):
    weitere = "".join(f'<div class="more">{illustrationen.bild(x, D, illustrationen.zuordnen(D), "kl")}<div class="mt">{link(x, e(x["titel"]))}{(" <span style='font-weight:600;color:#666;font-size:13px'>· " + e(x["stadtteil"]) + "</span>") if x.get("stadtteil") else ""}</div><div class="mx">{e(x["text"])}</div></div>' for x in ev.get("weitere", []))
    bild = (f'<div class="pic"><img src="{e(ev["bild"])}" alt="{e(ev["titel"])}"></div><div class="credit">{e(ev.get("bildquelle"))}</div>'
            if ev.get("bild") else haupt_illu(ev))
    return (f'<div class="wcol"><div class="k acc">{tag} · {e(ev["stadtteil"])}</div>{bild}'
            f'<div class="wh">{link(ev, e(ev["titel"]))}{gratis(ev.get("gratis"))}</div>'
            f'<div class="t">{e(ev["text"])}</div>{weitere}</div>')

def woche_eintrag(ev):
    dt = d(ev["datum"])
    return (f'<div class="wk"{tag_attr(ev["datum"])}>{illustrationen.bild(ev, D, illustrationen.zuordnen(D), "gr")}<div class="k blue">{WD[dt.weekday()]} · {e(ev["stadtteil"])}</div>'
            f'<div class="kh">{link(ev, e(ev["titel"]))}{gratis(ev.get("gratis"))}</div><div class="kx">{e(ev["text"])}</div></div>')

def flohmarkt():
    rows = "".join(f'<div class="fh">{WDS[d(f["datum"]).weekday()]} {d(f["datum"]).day}.{d(f["datum"]).month}. · {link(f, e(f["titel"]))}</div><div class="fx">{e(f["text"])}</div>' for f in D.get("flohmarkt", []))
    return f'<div class="floh">{motive.svg("teddy", 30)}<div class="k acc">Flohmarkt-Ecke</div>{rows}<div class="fx">Weitere Flohmärkte auf gude-laune.de</div></div>' if rows else ""

def anzeige():
    """Werbebanner mit den Spielen: NUR auf der Webseite, nie im Wochenbild/Post (Herausgeber, 27.12.2026)."""
    key = D.get("anzeige") or ADS["reihenfolge"][D["nr"] % len(ADS["reihenfolge"])]
    a = ADS["anzeigen"][key]
    ziel = a.get("link", "https://nordend-spieleverleih.de/")
    return (f'<a class="anz" href="{e(ziel)}"><div class="anzbild" role="img" aria-label="{e(a["alt"])}" style="background-image:url({e(a["bild"])})"></div>'
            f'<div class="anztx"><div class="k" style="opacity:.8">Anzeige · Nordend-Spieleverleih</div>'
            f'<div class="anzh">{e(a["titel"])}</div><div class="anzx">{e(a["text"])}</div>'
            f'<div class="anzl">{e(a.get("linktext", "nordend-spieleverleih.de"))}</div></div></a>')

def zaehlen(a):
    """(Anzahl Tipps, davon gratis) einer Ausgabe."""
    t = alle_termine(a)
    return len(t), sum(1 for x in t if x.get("gratis"))

def zeitung():
    von, bis = d(D["von"]), d(D["bis"])
    sa, so = D["wochenende"]["samstag"], D["wochenende"]["sonntag"]
    n_tipps, n_gratis = zaehlen(D)
    woche = D["woche"]
    half = (len(woche) + 1) // 2
    hinweis_wetter = "" if D.get("wetter_echt") else "Wetter: Beispielwerte · "
    neu = D["von"] >= illustrationen.AB
    ki = "Illustrationen: mit KI erstellt · " if illustrationen.zuordnen(D) else ""
    kopf = f'''<h1 class="titel">Kinder-Events in Frankfurt, {fest(spanne(D["von"], D["bis"]))}</h1>''' if WEB else f'''<div class="mast">
<div class="ear"><div class="k blue">Diese Woche</div><div class="ex">{n_tipps} Tipps,<br>davon {n_gratis} gratis</div></div>
<div class="logo-wrap"><div class="logo">Gude Laune</div><div class="claim">Die Wochenzeitung für Frankfurter Familien</div></div>
<div class="ear r"><div class="k blue">Gratis</div><div class="ex">zum Weiterleiten in die Kita-Gruppe</div></div>
</div>'''
    vonmonat = f" {MON[von.month]}" if von.month != bis.month else ""
    return f'''<div class="paper{" neu" if neu else ""}">
{kopf}
<div class="dateline"><span>Ausgabe Nr. {D["nr"]} / {D["jahr"]}</span><span>{WD[von.weekday()]}, {von.day}.{vonmonat} bis {WD[bis.weekday()]}, {bis.day}. {MON[bis.month]} {bis.year}</span><span>Frankfurt am Main</span></div>
<div class="weather">{wetterleiste()}</div>
<div class="weekend">
<div class="wehead"><span class="brush">Das Wochenende</span><span class="k">Samstag, {(bis - datetime.timedelta(days=1)).day}. &amp; Sonntag, {bis.day}. {MON[bis.month]}</span></div>
<div class="wgrid">{wochenend_spalte("Samstag", sa, bis)}{wochenend_spalte("Sonntag", so, bis)}</div>
</div>
<div class="week">
<div class="weekhead"><span class="h">Unter der Woche</span><span class="k grey">Montag bis Freitag</span></div>
<div class="wkgrid"><div>{"".join(woche_eintrag(x) for x in woche[:half])}</div><div>{"".join(woche_eintrag(x) for x in woche[half:])}{flohmarkt()}</div></div>
</div>
{anzeige() if WEB else ""}
<div class="foot"><span>Alle Termine: gude-laune.de</span><span>{hinweis_wetter}{ki}Angaben ohne Gewähr</span></div>
</div>'''

CSS = f'''
*{{box-sizing:border-box}}
body{{margin:0;font-family:Nunito,system-ui,sans-serif;color:#161616}}
a{{color:inherit;text-decoration:none}}
.paper{{background:{PAPER};padding:30px 40px;display:flex;flex-direction:column}}
.k{{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}}
.blue{{color:{B}}} .acc{{color:{A}}} .grey{{color:#666}}
.mast{{display:grid;grid-template-columns:140px 1fr 140px;align-items:center;gap:14px}}
.ear{{border:1px solid #161616;border-radius:4px;padding:8px 10px}} .ear.r{{text-align:right}}
.ex{{font-size:13px;line-height:1.35;margin-top:4px}}
.logo-wrap{{text-align:center}}
.logo{{font-family:'Fraunces',Georgia,serif;font-style:italic;font-weight:400;font-size:68px;line-height:1;color:{LOGO};display:inline-block;letter-spacing:-1.5px;white-space:nowrap}}
.claim{{font-family:Nunito,system-ui,sans-serif;font-weight:800;font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:{LOGO};border-top:1.5px solid {LOGO};display:inline-block;padding-top:6px;margin-top:6px}}
.dateline{{margin-top:12px;border-top:3px solid #161616;border-bottom:1px solid #161616;padding:5px 0;display:flex;justify-content:space-between;font-size:12px;font-weight:700;gap:8px}}
.weather{{margin-top:10px;display:grid;grid-template-columns:repeat(7,1fr);gap:4px;border-bottom:1px solid #161616;padding-bottom:8px}}
.wt{{text-align:center;padding:6px 0;border-radius:4px}} .wt.we{{background:#FBE3DE}}
.wd{{font-size:12px;font-weight:800}} .wd span{{font-weight:400}} .wt.we .wd{{color:{A}}}
.tp{{font-size:17px;font-weight:800;margin:2px 0}} .wi{{display:block;margin:0 auto}}
.weekend{{margin-top:14px;border:2.5px solid {A};border-radius:6px;background:#fff;padding-bottom:14px}}
.wehead{{background:{A};color:#fff;padding:6px 14px;display:flex;justify-content:space-between;align-items:baseline;gap:8px}}
.brush{{font-family:'Fraunces',Georgia,serif;font-style:italic;font-weight:400;font-size:32px;line-height:1}}
.wgrid{{display:grid;grid-template-columns:1fr 1fr;padding:12px 14px 0}}
.wcol:first-child{{padding-right:14px}} .wcol+.wcol{{padding-left:14px;border-left:1px solid #D8D2C6}}
.pic{{margin:6px 0 4px;border-radius:4px;overflow:hidden;height:120px}} .pic img{{width:100%;height:120px;object-fit:cover;display:block}}
.credit{{font-size:9.5px;color:#777;margin-bottom:6px}}
.wh{{font-weight:800;font-size:21px;line-height:1.15}}
.t{{font-size:13.5px;line-height:1.45;margin-top:4px}}
.more{{border-top:1px dashed #B9B3A6;margin-top:10px;padding-top:8px}} .mt{{font-weight:800;font-size:16px;line-height:1.2}} .mx{{font-size:13px;line-height:1.4}}
.mo{{float:right;margin:0 0 2px 8px}} .pic .illu{{width:100%;height:120px;display:block}}
{illustrationen.CSS}.gratis{{font-size:11px;font-weight:800;color:#fff;background:{B};border-radius:3px;padding:2px 6px;vertical-align:3px;letter-spacing:.04em}}
.week{{margin-top:14px;margin-bottom:10px}}
.weekhead{{display:flex;align-items:baseline;gap:10px;border-bottom:2px solid #161616;padding-bottom:4px}} .weekhead .h{{font-weight:800;font-size:19px}}
.wkgrid{{display:grid;grid-template-columns:1fr 1fr;column-gap:22px}}
.wk{{padding:7px 0;border-bottom:1px solid #C9C4B8}} .kh{{font-weight:800;font-size:17px;line-height:1.2;margin:3px 0 2px}} .kx{{font-size:13px;line-height:1.4}}
.floh{{margin-top:9px;background:#EFEAE0;border-radius:4px;padding:9px 11px}} .fh{{font-weight:800;font-size:15px;line-height:1.25;margin:3px 0 2px}} .fx{{font-size:12.5px;line-height:1.4}}
.anz{{flex-shrink:0;margin-top:auto;background:{B};color:#fff;border-radius:4px;display:grid;grid-template-columns:150px 1fr;overflow:hidden}}
.anzbild{{background-size:cover;background-position:center;min-height:118px}}
.anztx{{padding:12px 16px}} .anzh{{font-weight:800;font-size:23px;line-height:1.1;margin:5px 0}} .anzx{{font-size:13.5px;line-height:1.4}} .anzl{{font-weight:800;font-size:12.5px;margin-top:6px;color:#FFC9BF}}
.week+.foot{{margin-top:auto;padding-top:8px}}
.foot{{margin-top:8px;display:flex;justify-content:space-between;font-size:11px;color:#555;gap:8px}}
'''
GOOGLE_CSS = "https://fonts.googleapis.com/css2?family=Caveat+Brush&family=Fraunces:ital,wght@1,400&family=Libre+Caslon+Text:ital@1&family=Nunito:wght@400;600;700;800;900&display=swap"

def fonts_laden():
    """Lädt die Schriften einmalig nach fonts/ – danach werden sie von gude-laune.de selbst ausgeliefert (keine Verbindung zu Google)."""
    ua = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"}
    with urllib.request.urlopen(urllib.request.Request(GOOGLE_CSS, headers=ua), timeout=30) as r:
        css = r.read().decode()
    (ROOT / "fonts").mkdir(exist_ok=True)
    def ersetze(m):
        url = m.group(1)
        name = hashlib.sha1(url.encode()).hexdigest()[:12] + ".woff2"
        ziel = ROOT / "fonts" / name
        if not ziel.exists():
            with urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=30) as r:
                ziel.write_bytes(r.read())
        return f"url({name})"
    css = re.sub(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", ersetze, css)
    (ROOT / "fonts" / "fonts.css").write_text(css, encoding="utf-8")

def fonts_link():
    if (ROOT / "fonts" / "fonts.css").exists():
        return '<link href="fonts/fonts.css" rel="stylesheet">'
    return f'<link href="{GOOGLE_CSS}" rel="stylesheet">'

# Markenzeichen: Browser-Symbol (GL) und iPhone-Symbol (Profilbild), liegen im Hauptordner
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="any">'
         '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png">'
         '<meta name="theme-color" content="#14452F">')

FONTS = fonts_link() + ICONS

def seite_bild():
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">{FONTS}<style>{CSS}
body{{width:800px}} .paper{{width:800px;min-height:1130px}}</style></head><body>{zeitung()}{EINPASSEN}</body></html>'''

# Die Zeitungsseite ist 800 px breit und mindestens 1130 px hoch; bei viel Text wächst sie mit
# (bis 1360 px, ab Ausgabe 52/2026 mit Illustrationen bis 1480 px). Erst darüber werden Bilder flacher und Schriften etwas kleiner.
EINPASSEN = '''<script>window.einpassen=function(){
var p=document.querySelector('.paper'),ft=document.querySelector('.foot')||document.querySelector('.anz');
function voll(){return p.getBoundingClientRect().height>(p.classList.contains('neu')?1480:1360);}
var els=[].slice.call(document.querySelectorAll('.t,.mx,.kx,.fx,.mt,.kh,.wh,.fh'));
var orig=els.map(function(x){if(!x.dataset.fs)x.dataset.fs=parseFloat(getComputedStyle(x).fontSize);return +x.dataset.fs;});
els.forEach(function(x,i){x.style.fontSize=orig[i]+'px';});
document.querySelectorAll('.pic,.pic img,.pic .illu').forEach(function(x){x.style.height='';});
var n=0;
while(voll()&&n<12){n++;
 if(n<=3){document.querySelectorAll('.pic,.pic img,.pic .illu').forEach(function(x){x.style.height=((p.classList.contains('neu')?165:120)-n*10)+'px';});continue;}
 var f=1-0.02*(n-3);els.forEach(function(x,i){x.style.fontSize=(orig[i]*f)+'px';});}
document.body.setAttribute('data-einpassen',n);return voll()?-n:n;};
(document.fonts?document.fonts.ready:Promise.resolve()).then(function(){window.einpassen();});</script>'''


WHATSAPP = rahmen.WHATSAPP

# Cloudflare Web Analytics: cookielose Besucherzählung (Token aus dem Cloudflare-Dashboard)
CF_TOKEN = "d1abfce8b4194aa8856f39a2c10128ce"
BEACON = (f"""<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{CF_TOKEN}"}}'></script>""" if CF_TOKEN else "")

def rechtsseite(titel, inhalt, datei):
    return rahmen.seite(titel, "", f'<article class="r">{inhalt}</article>', aktiv=datei, weg=[(titel, "")], noindex=True)

IMPRESSUM = """<h1>Impressum</h1>
<h2>Angaben gemäß § 5 DDG</h2>
<p>Sebastian Widuch<br>Nordend-Spieleverleih<br>Vogelsbergstraße 18<br>60316 Frankfurt am Main</p>
<h2>Kontakt</h2>
<p>Telefon: 069-87201148<br>E-Mail: <a href="mailto:info@nordend-spieleverleih.de">info@nordend-spieleverleih.de</a><br>Website: <a href="https://nordend-spieleverleih.de/">www.nordend-spieleverleih.de</a></p>
<h2>Steuerangaben</h2>
<p>W-IdNr.: DE465238783<br>Umsatzsteuer wird aufgrund der Kleinunternehmerregelung gemäß § 19 UStG nicht ausgewiesen.</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>Sebastian Widuch, Vogelsbergstraße 18, 60316 Frankfurt am Main</p>
<h2>Hinweis zu den Terminen</h2>
<p>Alle Termine werden sorgfältig recherchiert, trotzdem ohne Gewähr. Maßgeblich sind die Angaben der jeweiligen Veranstalter, auf deren Seiten wir verlinken. Für die Inhalte verlinkter Seiten sind ausschließlich deren Betreiber verantwortlich.</p>
<h2>Bildnachweise</h2>
<p>Fotos zu Veranstaltungen stammen, soweit angegeben, von Wikimedia Commons und stehen unter der jeweils genannten freien Lizenz (Urheber und Lizenz stehen direkt am Bild). Produktfotos: Nordend-Spieleverleih. Die Illustrationen im Kinderbuch-Stil sind mit KI erstellt.</p>"""

DATENSCHUTZ = """<h1>Datenschutzerklärung</h1>
<p>Stand: Dezember 2026</p>
<h2>1. Verantwortlicher</h2>
<p>Sebastian Widuch, Nordend-Spieleverleih, Vogelsbergstraße 18, 60316 Frankfurt am Main<br>E-Mail: <a href="mailto:info@nordend-spieleverleih.de">info@nordend-spieleverleih.de</a>, Telefon: 069-87201148</p>
<h2>2. Das Wichtigste in Kürze</h2>
<p>gude-laune.de ist eine reine Informationsseite. Wir setzen keine Cookies und keine Werbenetzwerke ein und erstellen keine Nutzerprofile. Um zu wissen, wie viele Menschen die Seite lesen, nutzen wir eine cookielose Reichweitenmessung (siehe Abschnitt 4). Es gibt keine Benutzerkonten. Das einzige Formular ist „Termin melden“ für Veranstalter (siehe Abschnitt 6). Schriften und Bilder werden direkt von dieser Seite geladen, nicht von Drittanbietern.</p>
<h2>3. Hosting und Server-Logfiles</h2>
<p>Die Seite wird über GitHub Pages bereitgestellt (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA, ein Unternehmen der Microsoft Corporation). Beim Aufruf der Seite verarbeitet GitHub technisch notwendige Daten wie Ihre IP-Adresse, Datum und Uhrzeit des Abrufs, die aufgerufene Seite und Angaben zum Browser, um die Seite auszuliefern und die Sicherheit des Dienstes zu gewährleisten. Rechtsgrundlage ist unser berechtigtes Interesse an einer sicheren und zuverlässigen Bereitstellung der Seite (Art. 6 Abs. 1 lit. f DSGVO). Dabei kann eine Übermittlung in die USA erfolgen; GitHub ist nach dem EU-US Data Privacy Framework zertifiziert. Weitere Informationen: <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung von GitHub</a>.</p>
<h2>4. Reichweitenmessung mit Cloudflare Web Analytics</h2>
<p>Wir nutzen Cloudflare Web Analytics der Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA. Beim Aufruf einer Seite lädt Ihr Browser ein kleines Skript von Cloudflare, das anonym erfasst, welche Seite aufgerufen wurde, von welcher Seite Sie kamen, ungefähre Herkunft (Land), Browser- und Gerätetyp sowie Ladezeiten. Dabei verarbeitet Cloudflare technisch bedingt Ihre IP-Adresse; sie wird nach Angaben von Cloudflare nicht für die Auswertung gespeichert. Es werden keine Cookies gesetzt, keine Daten im Browser gespeichert und kein Fingerprinting verwendet, um Sie wiederzuerkennen; wir sehen nur zusammengefasste Zahlen, nicht einzelne Personen.</p>
<p>Zweck ist, die Reichweite der Seite zu messen und das Angebot zu verbessern. Rechtsgrundlage ist unser berechtigtes Interesse daran (Art. 6 Abs. 1 lit. f DSGVO). Dabei kann eine Übermittlung in die USA erfolgen; Cloudflare ist nach dem EU-US Data Privacy Framework zertifiziert. Sie können der Messung widersprechen, etwa indem Sie Skripte von static.cloudflareinsights.com mit einem Inhaltsblocker sperren. Weitere Informationen: <a href="https://www.cloudflare.com/de-de/privacypolicy/">Datenschutzerklärung von Cloudflare</a>.</p>
<h2>5. Kontakt per E-Mail oder Telefon</h2>
<p>Wenn Sie uns kontaktieren, verarbeiten wir Ihre Angaben nur, um Ihre Anfrage zu beantworten (Art. 6 Abs. 1 lit. b bzw. f DSGVO), und löschen sie, sobald sie dafür nicht mehr benötigt werden und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<h2>6. Formular „Termin melden“</h2>
<p>Über das Formular unter <a href="termin-melden.html">gude-laune.de/termin-melden.html</a> können Veranstalter und Eltern uns Termine für Kinder vorschlagen. Dabei verarbeiten wir die Angaben zur Veranstaltung sowie Ihren Namen und Ihre E-Mail-Adresse, damit wir bei Rückfragen antworten können. Die Angaben zur Veranstaltung können in Gude Laune veröffentlicht werden; Name und E-Mail-Adresse veröffentlichen wir nicht.</p>
<p>Für den Versand des Formulars per E-Mail nutzen wir den Dienst FormSubmit (formsubmit.co). Beim Absenden werden die eingegebenen Daten und Ihre IP-Adresse an die Server von FormSubmit übertragen und von dort als E-Mail an uns weitergeleitet. Dabei kann eine Übermittlung in Länder außerhalb der EU, insbesondere in die USA, erfolgen. Rechtsgrundlage ist Ihre Einwilligung, die Sie vor dem Absenden erteilen (Art. 6 Abs. 1 lit. a DSGVO, bei Übermittlung in Drittländer Art. 49 Abs. 1 lit. a DSGVO). Sie können die Einwilligung jederzeit per E-Mail an uns widerrufen. Wir löschen Ihre Angaben, sobald die Anfrage erledigt ist und keine gesetzlichen Aufbewahrungspflichten bestehen. Weitere Informationen: <a href="https://formsubmit.co/">formsubmit.co</a>.</p>
<h2>7. WhatsApp-Kanal, Instagram, Facebook und externe Links</h2>
<p>Auf dieser Seite verlinken wir auf unseren WhatsApp-Kanal, auf unsere Profile bei Instagram und Facebook sowie auf Seiten von Veranstaltern und auf nordend-spieleverleih.de. Erst wenn Sie einen solchen Link anklicken, werden Daten an den jeweiligen Anbieter übertragen; dafür gelten dessen Datenschutzbestimmungen. Für den WhatsApp-Kanal ist das die WhatsApp Ireland Limited (Meta), für Instagram und Facebook die Meta Platforms Ireland Limited. Als Betreiber des Kanals sehen wir die Telefonnummern der Abonnenten nicht.</p>
<h2>8. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit sowie Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 15–21 DSGVO). Wenden Sie sich dazu an die oben genannte Kontaktadresse. Außerdem können Sie sich bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel beim Hessischen Beauftragten für Datenschutz und Informationsfreiheit, Gustav-Stresemann-Ring 1, 65189 Wiesbaden.</p>"""


SITE = "https://gude-laune.de/"

def slug(t):
    t = t.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def alle_termine(ausgabe):
    """Alle Termine einer Ausgabe als flache Liste (mit Art)."""
    out = []
    for tag in ("samstag", "sonntag"):
        h = ausgabe["wochenende"][tag]
        datum = ausgabe["bis"] if tag == "sonntag" else (d(ausgabe["bis"]) - datetime.timedelta(days=1)).isoformat()
        out.append(dict(h, datum=h.get("datum", datum), art="wochenende"))
        for w in h.get("weitere", []):
            out.append(dict(w, datum=w.get("datum", datum), stadtteil=w.get("stadtteil", h.get("stadtteil", "")), art="wochenende"))
    out += [dict(x, art="woche") for x in ausgabe.get("woche", [])]
    out += [dict(x, art="flohmarkt", stadtteil=x.get("stadtteil", "")) for x in ausgabe.get("flohmarkt", [])]
    return out

def jsonld():
    """Strukturierte Daten (schema.org/Event) für Google."""
    items = []
    for t in alle_termine(D):
        ev = {"@type": "Event", "name": t["titel"], "startDate": t["datum"], "description": t.get("text", ""),
              "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
              "location": {"@type": "Place", "name": f'{t.get("stadtteil") or "Frankfurt"}, Frankfurt am Main',
                           "address": {"@type": "PostalAddress", "addressLocality": "Frankfurt am Main", "addressRegion": "Hessen", "addressCountry": "DE"}}}
        ev["endDate"] = t.get("ende") or t["datum"]
        if t.get("link"): ev["url"] = t["link"]
        # Veranstalter: aus den Daten, sonst aus der Webseite des Termins abgeleitet
        if t.get("veranstalter"):
            org = {"@type": "Organization", "name": t["veranstalter"]}
            if t.get("link"): org["url"] = t["link"]
        elif t.get("link"):
            host = urllib.parse.urlparse(t["link"]).netloc.removeprefix("www.")
            org = {"@type": "Organization", "name": host, "url": f"https://{urllib.parse.urlparse(t['link']).netloc}/"}
        else:
            org = {"@type": "Organization", "name": f'{t.get("stadtteil") or "Frankfurt"}, Frankfurt am Main'}
        ev["organizer"] = org
        ev["performer"] = {"@type": "PerformingGroup", "name": t.get("mitwirkende") or org["name"]}
        offer = {"@type": "Offer", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "validFrom": t["datum"]}
        if t.get("link"): offer["url"] = t["link"]
        if t.get("gratis"):
            ev["isAccessibleForFree"] = True; offer["price"] = 0
        elif t.get("preis") is not None:
            offer["price"] = t["preis"]
        ev["offers"] = offer
        bild = t.get("bild")
        ev["image"] = bild if bild and str(bild).startswith("http") else SITE + (bild or "marke/gude-laune-profilbild.png")
        items.append(ev)
    data = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Gude Laune", "url": SITE,
             "description": "Die Wochenzeitung für Frankfurter Familien: Kinder-Events, Flohmärkte und Wetter."}]
    data.append({"@context": "https://schema.org", "@type": "ItemList", "name": f'Kinder-Events in Frankfurt, Ausgabe {D["nr"]}/{D["jahr"]}',
                 "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": ev} for i, ev in enumerate(items)]})
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

THEMEN = {}  # wird in archivieren() gefüllt: datei -> (titel, ...)

STADTTEILE = json.loads((ROOT / "data/stadtteile.json").read_text(encoding="utf-8"))["stadtteile"] if (ROOT / "data/stadtteile.json").exists() else {}

def weitere_links(aktuell):
    """Querverweise auf alle anderen Themen-, Ratgeber- und Stadtteilseiten (interne Verlinkung)."""
    def gruppe(art, name):
        links = " ".join(f'<a href="{f}">{e(v[0])}</a>' for f, v in THEMEN.items() if v[2] == art and f != aktuell)
        return f"<b>{name}:</b> {links}<br>" if links else ""
    return ('<h2>Mehr bei Gude Laune</h2><p class="mehr">' + gruppe("ratgeber", "Ratgeber")
            + gruppe("thema", "Themen") + gruppe("stadtteil", "Stadtteile") + "</p>")

def im(st):
    """'im Nordend', 'in der Altstadt', 'in Bornheim'."""
    if st in ("Nordend", "Westend", "Ostend", "Gallus"): return f"im {st}"
    if st in ("Altstadt", "Innenstadt", "Nordweststadt"): return f"in der {st}"
    return f"in {st}"

# Fotos für den Kopf der Stadtteilseiten (ids aus data/bilder.json); ohne Eintrag bleibt die Seite ohne Foto
STADTTEIL_FOTO = {"Nordend": "guenthersburgpark", "Westend": "palmengarten-weiher", "Altstadt": "kaiserdom",
                  "Sachsenhausen": "staedel", "Ostend": "zoo-gesellschaftshaus", "Innenstadt": "oper"}

def stadtteil_foto(st):
    bib = json.loads((ROOT / "data/bilder.json").read_text(encoding="utf-8"))["bilder"]
    b = next((x for x in bib if x["id"] == STADTTEIL_FOTO.get(st)), None)
    return (f'<figure class="gl-foto"><img src="{e(b["datei"])}" alt="{e(b["ort"])}"><figcaption>{e(b["ort"])}. {e(b["bildquelle"])}</figcaption></figure>' if b else "")

def rahmen_fuellen(ausgaben):
    """Gibt dem Rahmen (Menü, linke Spalte, Fußbereich) die Daten; braucht das gefüllte THEMEN."""
    n, g = zaehlen(D)
    je = {}
    for t in alle_termine(D):
        if t.get("stadtteil"): je[t["stadtteil"]] = je.get(t["stadtteil"], 0) + 1
    liste = []
    for a in sorted(ausgaben, key=lambda a: a["von"], reverse=True):
        k = f'{a["jahr"]}-{a["nr"]:02d}'
        liste.append(dict(key=k, nr=a["nr"], jahr=a["jahr"], zeit=fest(spanne(a["von"], a["bis"])), sa=a["wochenende"]["samstag"]["titel"],
                          so=a["wochenende"]["sonntag"]["titel"], bild=vorschau(k), tipps=zaehlen(a)[0]))
    rahmen.STAND.update(themen=dict(THEMEN), ausgaben=liste, aktuell=f'{D["jahr"]}-{D["nr"]:02d}', je_stadtteil=je,
                        reihenfolge=list(STADTTEILE), tipps=n, gratis=g, fonts=FONTS, beacon=BEACON)

def vorschau(k):
    """Kleine Titelseite (420 px breit) für Archiv und linke Spalte; wird neu gerechnet, wenn sich das Wochenbild ändert."""
    gross, klein = ROOT / "archiv" / f"{k}.png", ROOT / "archiv" / "vorschau" / f"{k}.jpg"
    marke = klein.with_suffix(".txt")
    if not gross.exists(): return "marke/gude-laune-profilbild.png"
    stand = hashlib.sha1(gross.read_bytes()).hexdigest()
    if not klein.exists() or not marke.exists() or marke.read_text() != stand:
        try:
            from PIL import Image
            klein.parent.mkdir(exist_ok=True)
            im = Image.open(gross).convert("RGB"); im = im.resize((420, round(im.height * 420 / im.width)), Image.LANCZOS)
            im.save(klein, quality=80); marke.write_text(stand)
        except Exception as ex:
            print("Vorschau nicht erzeugt:", k, ex)
            if not klein.exists(): return f"archiv/{k}.png"
    return f"archiv/vorschau/{k}.jpg"

def themen_seiten(ausgaben, schreiben=True):
    """Dauerhafte Themenseiten, die mit jeder Ausgabe wachsen. schreiben=False füllt nur Menü und Spalte (für tage.py)."""
    heute = datetime.date.today().isoformat()
    alle = []
    seen = set()
    for a in ausgaben:
        for t in alle_termine(a):
            k = (t["datum"], t["titel"])
            if k in seen: continue
            seen.add(k); alle.append(dict(t, _von=a["von"]))
    alle.sort(key=lambda t: t["datum"])
    def liste(ts, titel_kommend="Demnächst"):
        kommend = [t for t in ts if t["datum"] >= heute]
        vorbei = [t for t in reversed(ts) if t["datum"] < heute][:15]
        def li(t):
            dt_ = d(t["datum"])
            titel = f'<a href="{e(t["link"])}" rel="nofollow">{e(t["titel"])}</a>' if t.get("link") else e(t["titel"])
            return (f'<li><span class="dt">{WD[dt_.weekday()]}, {dt_.day}.{dt_.month}.{dt_.year}</span> · <b>{titel}</b>'
                    f'{" <span class=g>gratis</span>" if t.get("gratis") else ""}<br><span class="st">{e(t.get("stadtteil",""))}</span> – {e(t.get("text",""))}</li>')
        h = f'<h2>{e(titel_kommend)}</h2><ul>' + ("".join(li(t) for t in kommend) or "<li>Neue Termine erscheinen jeden Montag mit der neuen Ausgabe.</li>") + "</ul>"
        if vorbei: h += '<h2>Zuletzt bei Gude Laune</h2><ul class="alt">' + "".join(li(t) for t in vorbei) + "</ul>"
        return h
    seiten = {
        "flohmaerkte-frankfurt.html": dict(kurz="Flohmärkte", titel="Kinderflohmärkte in Frankfurt – aktuelle Termine",
            desc="Kinderflohmärkte und Flohmärkte mit Kindersachen in Frankfurt am Main: Termine nach Datum, mit Stadtteil.",
            intro="<p>Kinderkleidung, Spielzeug, Bücher und Fahrräder aus zweiter Hand: Hier sammeln wir jede Woche die Kinder- und Kindersachen-Flohmärkte in Frankfurt – von Kita-Basaren bis zum großen Flohmarkt am Mainufer.</p>",
            ts=[t for t in alle if t["art"] == "flohmarkt"], extra=""),
        "gratis-kinder-events-frankfurt.html": dict(kurz="Gratis", titel="Kostenlose Kinder-Events in Frankfurt",
            desc="Kostenlose Veranstaltungen für Kinder und Familien in Frankfurt am Main – jede Woche neu zusammengestellt.",
            intro="<p>Gute Ausflüge müssen nichts kosten: Museen mit freiem Eintritt für Kinder, Feste, Bibliotheken und Mitmach-Aktionen in Frankfurt, bei denen der Eintritt frei ist.</p>",
            ts=[t for t in alle if t.get("gratis")], extra=""),
    }
    drinnen = [t for t in alle if t.get("drinnen")]
    if drinnen:
        seiten["regentag-mit-kind-frankfurt.html"] = dict(kurz="Bei Regen", titel="Mit Kind bei Regen in Frankfurt – Indoor-Tipps",
            desc="Was tun mit Kindern bei Regenwetter in Frankfurt? Indoor-Veranstaltungen, Museen und Theater für Familien.",
            intro="<p>Wenn es draußen grau ist: Theater, Museen, Werkstätten und Konzerte für Kinder in Frankfurt, die drinnen stattfinden.</p>", ts=drinnen, extra="")
    stadtteile = sorted({t.get("stadtteil") for t in alle if t.get("stadtteil")} | set(STADTTEILE))
    for st in stadtteile:
        ts = [t for t in alle if t.get("stadtteil") == st]
        info = STADTTEILE.get(st)
        if len(ts) < 2 and not info: continue
        if info:
            intro = "".join(f"<p>{e(x)}</p>" for x in info["intro"])
            extra = (f'<h2>Mit Kindern {e(im(st))}: Orte, die man kennen sollte</h2><dl class="orte">'
                     + "".join(f"<dt>{e(n)}</dt><dd>{e(t)}</dd>" for n, t in info["orte"]) + "</dl>"
                     + (f'<p class="tipp">{info["tipp"]}</p>' if info.get("tipp") else ""))
            desc = f"Kinder-Events und Familien-Tipps für Frankfurt-{st}: aktuelle Termine, Parks, Spielplätze, Bibliotheken und Museen – jede Woche neu von Gude Laune."
        else:
            intro = f"<p>Was ist los mit Kindern {e(im(st))}? Hier stehen alle Tipps aus Frankfurt-{e(st)}, die bei Gude Laune erschienen sind – Theater, Museen, Feste und Flohmärkte.</p>"
            extra = ""
            desc = f"Veranstaltungen für Kinder und Familien in Frankfurt-{st}: aktuelle Termine von Gude Laune."
        seiten[f"stadtteil-{slug(st)}.html"] = dict(kurz=st, titel=f"Kinder-Events {im(st)} – Frankfurt mit Kind", desc=desc,
            intro=intro, ts=ts, extra=extra, stand=(info or {}).get("stand", ""), art="stadtteil", foto=stadtteil_foto(st))
    for datei, r in ratgeber.SEITEN.items():
        ts = [t for t in alle if r["filter"](t)] if r.get("filter") else None
        seiten[datei] = dict(kurz=r["kurz"], titel=r["titel"], desc=r["desc"], intro=r["html"], ts=ts, extra="",
                             stand=r["stand"], art="ratgeber", css=r.get("css", ""), termine_titel=r.get("termine_titel", "Demnächst"))
    THEMEN.clear()
    for datei, p in seiten.items():
        ts = p["ts"]
        THEMEN[datei] = (p["kurz"], max([p.get("stand") or ""] + [t["_von"] for t in (ts or [])]) or heute, p.get("art", "thema"))
    _sortiert = sorted(THEMEN.items(), key=lambda kv: (["ratgeber", "thema", "stadtteil"].index(kv[1][2]), kv[1][0]))
    THEMEN.clear(); THEMEN.update(_sortiert)
    rahmen_fuellen(ausgaben)
    if not schreiben: return
    stadtteil_uebersicht(alle, heute)
    for datei, p in seiten.items():
        kurz, titel, desc, ts = p["kurz"], p["titel"], p["desc"], p["ts"]
        intro = p["intro"]
        termine = "" if ts is None else liste(ts, p.get("termine_titel", "Demnächst"))
        mehr = weitere_links(datei)
        art = p.get("art", "thema")
        weg = [("Stadtteile", "stadtteile.html"), (kurz, "")] if art == "stadtteil" else [(kurz, "")]
        (ROOT / datei).write_text(rahmen.seite(titel, desc, f"""<article class="r"><h1>{e(titel)}</h1>{p.get("foto", "")}{intro}{termine}{p.get("extra","")}
<div class="cta"><b>Jede Woche die neuen Kinder-Events für Frankfurt aufs Handy.</b> <a href="{WHATSAPP}">WhatsApp-Kanal folgen</a></div>
{mehr}<p class="klein">Alle Angaben ohne Gewähr. Maßgeblich sind die Seiten der Veranstalter.</p></article>""",
            aktiv=datei, weg=weg, css=THEMEN_CSS + p.get("css", ""), canonical=SITE + datei), encoding="utf-8")

THEMEN_CSS = f""".r ul{{list-style:none;padding:0}} .r li{{padding:13px 0;border-bottom:1px solid #D8D2C6;line-height:1.5}} .r .alt li{{color:#4A463D}}
.r li b a{{color:inherit;text-decoration-color:#B9B3A6;text-underline-offset:3px}} .r li b a:hover{{color:{B}}}
.r ul.tipps{{list-style:disc;padding-left:20px}} .r ul.tipps li{{border:0;padding:4px 0}}
.orte dt{{font-weight:800;margin-top:14px}} .orte dd{{margin:2px 0 0}} .tipp{{background:#fff;padding:14px 18px;border-radius:4px}}
.r .cta{{background:{B};color:#fff;border-radius:4px;padding:16px 20px;margin-top:28px}} .r .cta a{{color:#fff;font-weight:800;margin-left:6px}}
.mehr{{line-height:2}} .mehr a{{margin-right:12px}} .klein{{font-size:13.5px;color:#5A554A;margin-top:26px}}
.dt{{color:{rahmen.ROT};font-weight:800}} .st{{font-weight:800;color:{B}}} .g{{font-size:13px;font-weight:800;color:#fff;background:{B};border-radius:3px;padding:1px 7px;margin-left:4px}}"""

def stadtteil_uebersicht(alle, heute):
    """stadtteile.html: alle Stadtteile auf einen Blick, mit bekannten Orten und den nächsten Terminen."""
    ab = D["von"]
    bl = ""
    for datei, st in rahmen._art("stadtteil"):
        info = STADTTEILE.get(st)
        orte = ", ".join(n for n, _ in info["orte"]) if info else ""
        nah = [t for t in alle if t.get("stadtteil") == st and t["datum"] >= ab][:2]
        zeilen = "".join(f'<li><span class="dt">{WDS[d(t["datum"]).weekday()]}, {d(t["datum"]).day}.{d(t["datum"]).month}.</span> {e(t["titel"])}</li>' for t in nah)
        bl += (f'<section><h2><a href="{datei}">{e(st)}</a></h2>' + (f"<p>{e(orte)}</p>" if orte else "")
               + (f"<ul>{zeilen}</ul>" if zeilen else "") + "</section>")
    css = f""".ue{{display:grid;grid-template-columns:1fr 1fr;column-gap:40px;margin-top:22px;border-top:3px solid #161616}}
.ue section{{border-bottom:1px solid #C9C4B8;padding:18px 0 20px}} .r .ue h2{{margin:0;font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:400;font-size:30px;line-height:1.1}}
.ue h2 a{{color:{LOGO};text-decoration:none}} .ue h2 a:hover{{text-decoration:underline;text-decoration-thickness:2px}} .ue p{{margin:6px 0 0;line-height:1.45}}
.ue ul{{list-style:none;margin:8px 0 0;padding:0}} .ue li{{line-height:1.45}} .dt{{color:{rahmen.ROT};font-weight:800;margin-right:4px}}
@media (max-width:640px){{.ue{{grid-template-columns:1fr}}}}"""
    titel = "Kinder-Events nach Stadtteil in Frankfurt"
    (ROOT / "stadtteile.html").write_text(rahmen.seite(titel,
        "Kinder-Events, Parks, Spielplätze und Museen in Frankfurt nach Stadtteil: Nordend, Bornheim, Westend, Sachsenhausen, Ostend und mehr.",
        f'<article class="r"><h1>{titel}</h1><p>Was ist in der Nähe los? Zu jedem Stadtteil gibt es eine eigene Seite mit aktuellen Terminen und den Orten, die man mit Kindern kennen sollte.</p><div class="ue">{bl}</div></article>',
        aktiv="stadtteile.html", weg=[("Stadtteile", "")], css=css, canonical=SITE + "stadtteile.html"), encoding="utf-8")

TERMIN_STAND = "2026-12-14"
FORM_ZIEL = "https://formsubmit.co/info@nordend-spieleverleih.de"

def termin_seiten():
    """Formular 'Termin melden' (Versand per FormSubmit an info@nordend-spieleverleih.de) und Danke-Seite."""
    stadtteile = sorted(set(STADTTEILE) | {"Bockenheim", "Gallus", "Höchst", "Niederrad", "Rödelheim", "Bonames", "Ginnheim", "Eschersheim", "Fechenheim", "Seckbach", "Riedberg", "Schwanheim", "Sossenheim", "Griesheim", "Preungesheim", "Heddernheim"})
    opts = "".join(f"<option>{e(x)}</option>" for x in stadtteile) + "<option>Anderer Stadtteil / außerhalb</option>"
    form = f"""<p>Sie veranstalten etwas für Kinder in Frankfurt – ein Theaterstück, einen Workshop, ein Fest, eine Lesung oder einen Kinderflohmarkt? Oder Sie haben als Mama oder Papa einen Tipp, der bei uns fehlt? Schicken Sie uns den Termin. Jeden Montag erscheint eine neue Ausgabe von Gude Laune, die Eltern in Frankfurter Kita- und Eltern-Gruppen weiterleiten.</p>
<p>Die Aufnahme ist kostenlos. Wir wählen jede Woche die Termine aus, die am besten zu Familien passen; Vorrang haben Angebote, bei denen Kinder mitmachen, forschen und etwas lernen. Termine bitte mindestens eine Woche vorher melden.</p>
<form class="tf" action="{FORM_ZIEL}" method="POST">
<input type="hidden" name="_subject" value="Gude Laune: neuer Termin gemeldet">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_next" value="{SITE}termin-danke.html">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name der Veranstaltung *<input name="Veranstaltung" required maxlength="150"></label>
<div class="zwei"><label>Datum *<input type="date" name="Datum" required></label>
<label>Uhrzeit<input name="Uhrzeit" placeholder="z. B. 15–17 Uhr" maxlength="60"></label></div>
<div class="zwei"><label>Stadtteil *<select name="Stadtteil" required><option value="">Bitte wählen</option>{opts}</select></label>
<label>Ort / Adresse *<input name="Ort" required maxlength="200" placeholder="Name des Ortes, Straße und Hausnummer"></label></div>
<div class="zwei"><label>Alter<input name="Alter" placeholder="z. B. ab 4 Jahren" maxlength="60"></label>
<label>Preis<input name="Preis" placeholder="z. B. gratis oder 6 €" maxlength="60"></label></div>
<label>Link zur Veranstaltung<input type="url" name="Link" placeholder="https://" maxlength="300"></label>
<label>Kurzbeschreibung *<textarea name="Beschreibung" required rows="5" maxlength="1500" placeholder="Was erwartet die Kinder? Anmeldung nötig?"></textarea></label>
<div class="zwei"><label>Ihr Name *<input name="Name" required maxlength="100"></label>
<label>Ihre E-Mail *<input type="email" name="email" required maxlength="150"></label></div>
<label class="cb"><input type="checkbox" name="Einwilligung" value="ja" required><span>Ich bin einverstanden, dass meine Angaben zur Bearbeitung über den Dienst FormSubmit per E-Mail an Gude Laune übermittelt werden (auch in die USA). Details in der <a href="datenschutz.html">Datenschutzerklärung</a>. *</span></label>
<button class="btn" type="submit">Termin senden</button>
<p class="klein">* Pflichtfeld. Angaben ohne Gewähr auf Veröffentlichung. Lieber per E-Mail? <a href="mailto:info@nordend-spieleverleih.de?subject=Termin%20f%C3%BCr%20Gude%20Laune">info@nordend-spieleverleih.de</a></p>
</form>"""
    css = f"""
.tf label{{display:block;font-weight:800;font-size:14px;margin:12px 0 0}}
.tf input,.tf select,.tf textarea{{display:block;width:100%;margin-top:4px;padding:10px;border:1px solid #BDB6A8;border-radius:6px;font:inherit;font-weight:400;background:#fff}}
.tf .zwei{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.tf .cb{{font-weight:400;display:flex;gap:10px;align-items:flex-start}} .tf .cb input{{width:auto;margin-top:4px}}
.tf .hp{{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}}
.btn{{margin-top:16px;background:{B};color:#fff;font:inherit;font-weight:800;font-size:16px;padding:12px 22px;border:0;border-radius:8px;cursor:pointer}}
.klein{{font-size:12.5px;color:#555}}
@media (max-width:640px){{.tf .zwei{{grid-template-columns:1fr;gap:0}}}}"""
    (ROOT / "termin-melden.html").write_text(rahmen.seite("Kinder-Event melden – Termin für Frankfurt eintragen",
        "Sie veranstalten etwas für Kinder in Frankfurt? Melden Sie Ihren Termin kostenlos für Gude Laune, die Wochenzeitung für Frankfurter Familien.",
        f'<article class="r"><h1>Termin melden</h1>{form}</article>', aktiv="termin-melden.html", weg=[("Termin melden", "")],
        css=css, canonical=SITE + "termin-melden.html"), encoding="utf-8")
    (ROOT / "termin-danke.html").write_text(rahmen.seite("Danke für Ihren Termin", "Danke für Ihren Termin.",
        f"""<article class="r"><h1>Danke!</h1><p>Ihr Termin ist bei uns angekommen. Wir schauen ihn uns für die nächste Ausgabe an und melden uns bei Rückfragen per E-Mail.</p>
<p>Damit Sie sehen, wann Ihr Termin erscheint: <a href="{WHATSAPP}">Folgen Sie Gude Laune im WhatsApp-Kanal</a> – jeden Montag um 9:30 Uhr kommt die neue Ausgabe.</p></article>""", noindex=True), encoding="utf-8")

PARTNER_STAND = "2026-12-22"

def partner_seite():
    """partner-werden.html: Einladung zu Kooperationen, Kontakt per E-Mail."""
    q = urllib.parse.quote
    mail = (f"mailto:{rahmen.MAIL}?subject={q('Partnerschaft mit Gude Laune')}&amp;body="
            + q("Hallo Gude-Laune-Team,\n\nwir sind: \nUnsere Webseite / Instagram: \nUnsere Idee: \n\nViele Grüße\n"))
    css = THEMEN_CSS + f""".knopf{{display:inline-block;background:{B};color:#fff!important;font-weight:800;font-size:17px;padding:14px 22px;border-radius:6px;text-decoration:none}} .knopf:hover{{background:{LOGO}}}
.kontakt{{background:#fff;border-radius:4px;padding:22px 24px 24px;margin-top:30px}} .kontakt h2{{margin:0 0 6px}} .kontakt p{{margin:0 0 16px;max-width:640px}} .kontakt p:last-child{{margin:14px 0 0}}"""
    (ROOT / rahmen.PARTNER).write_text(rahmen.seite("Partner werden – Kooperation mit Gude Laune",
        "Gude Laune ist offen für Partnerschaften: Läden, Marken, Museen und Veranstalter für Frankfurter Familien können uns für Kooperationen anschreiben.",
        f"""<article class="r"><h1>Partner werden</h1>
<p>Gude Laune ist die Wochenzeitung für Frankfurter Familien, mit ausgesuchten Kinder-Events, Flohmärkten und Ausflugstipps. Wir sind offen für Partnerschaften und freuen uns über jede Idee, die Familien in der Stadt etwas bringt.</p>
<h2>Wer gut zu uns passt</h2>
<ul class="tipps"><li>Läden, Cafés und Marken aus Frankfurt mit Angeboten für Kinder und Eltern</li>
<li>Museen, Theater, Vereine und Veranstalter mit Familienprogramm</li>
<li>Kurse und Werkstätten, in denen Kinder etwas ausprobieren und lernen</li>
<li>Blogs und Kanäle, die sich an Frankfurter Familien richten</li></ul>
<h2>Was wir zusammen machen können</h2>
<ul class="tipps"><li>Ihr Angebot als Banner auf gude-laune.de, so wie aktuell mit <a href="https://littleraised.de/" rel="sponsored noopener">little raised</a></li>
<li>eine gemeinsame Verlosung oder Aktion</li>
<li>gegenseitige Empfehlungen, zum Beispiel auf Instagram und Facebook</li>
<li>etwas ganz anderes: Schreiben Sie uns einfach Ihre Idee</li></ul>
<p>Werbung ist bei uns immer als Anzeige gekennzeichnet. Einzelne Termine für Kinder brauchen keine Partnerschaft, die können Sie kostenlos <a href="termin-melden.html">hier melden</a>.</p>
<div class="kontakt"><h2>Schreiben Sie uns</h2><p>Ein paar Zeilen reichen: wer Sie sind, was Sie anbieten und was Sie sich vorstellen. Ansprechpartner ist Sebastian Widuch.</p>
<a class="knopf" href="{mail}">E-Mail schreiben</a><p>Oder direkt an <a href="mailto:{rahmen.MAIL}">{rahmen.MAIL}</a></p></div></article>""",
        aktiv=rahmen.PARTNER, weg=[("Partner werden", "")], css=css, canonical=SITE + rahmen.PARTNER), encoding="utf-8")

def sitemap(archiv_keys, archiv_von):
    """lastmod = echtes Datum der letzten inhaltlichen Änderung, nicht das Build-Datum."""
    neu = max([D["von"]] + list(archiv_von.values()))
    urls = [(SITE, D["von"], "weekly", "1.0"), (SITE + "archiv/", neu, "weekly", "0.6"),
            (SITE + "stadtteile.html", neu, "weekly", "0.8"), (SITE + "termin-melden.html", TERMIN_STAND, "yearly", "0.5"),
            (SITE + rahmen.PARTNER, PARTNER_STAND, "yearly", "0.5")]
    urls += [(SITE + f, v[1], "weekly", "0.9" if v[2] == "ratgeber" else "0.8") for f, v in THEMEN.items()]
    urls += [(SITE + f"archiv/{k}.html", archiv_von[k], "yearly", "0.4") for k in archiv_keys]
    body = "".join(f"<url><loc>{u}</loc><lastmod>{m}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>" for u, m, c, p in urls)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /ausgabe.html\nDisallow: /data/\nDisallow: /build/\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")

def archivieren(png_vorhanden):
    """Speichert die aktuelle Ausgabe dauerhaft unter archiv/ und baut die Archiv-Übersicht."""
    global D
    arch = ROOT / "archiv"; arch.mkdir(exist_ok=True)
    key = f'{D["jahr"]}-{D["nr"]:02d}'
    (arch / f"{key}.json").write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")
    if png_vorhanden and (ROOT / "ausgabe.png").exists():
        (arch / f"{key}.png").write_bytes((ROOT / "ausgabe.png").read_bytes())
    aktuell = D
    ausgaben = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(arch.glob("*.json"))]
    themen_seiten(ausgaben)
    keys = []
    archiv_von = {}
    dateien = sorted(arch.glob("*.json"), reverse=True)
    for i, f in enumerate(dateien):
        D = json.loads(f.read_text(encoding="utf-8"))
        k = f.stem
        png = f"archiv/{k}.png" if (arch / f"{k}.png").exists() else "ausgabe.png"
        keys.append(k); archiv_von[k] = D["von"]
        (arch / f"{k}.html").write_text(seite_web(base="../", png=png, canonical=f"{SITE}archiv/{k}.html", key=k,
            davor=dateien[i + 1].stem if i + 1 < len(dateien) else "", danach=dateien[i - 1].stem if i else ""), encoding="utf-8")
    D = aktuell
    (ROOT / "index.html").write_text(seite_web(key=key, davor=dateien[1].stem if len(dateien) > 1 else ""), encoding="utf-8")
    termin_seiten()
    partner_seite()
    sitemap(keys, archiv_von)
    archiv_seite()
    (ROOT / "impressum.html").write_text(rechtsseite("Impressum", IMPRESSUM, "impressum.html"), encoding="utf-8")
    (ROOT / "datenschutz.html").write_text(rechtsseite("Datenschutz", DATENSCHUTZ, "datenschutz.html"), encoding="utf-8")
    (ROOT / "404.html").write_text(rahmen.seite("Seite nicht gefunden", "", """<article class="r"><h1>Diese Seite gibt es nicht mehr</h1>
<p>Vielleicht ist sie umgezogen. Die aktuellen Tipps stehen in der <a href="./">Ausgabe dieser Woche</a>, ältere Wochen unter <a href="archiv/">Alle Ausgaben</a>.</p></article>""",
        base="/", noindex=True), encoding="utf-8")

def archiv_seite():
    """archiv/index.html: alle Ausgaben mit Titelseite, nach Jahren."""
    bl, jahr = "", None
    for a in rahmen.STAND["ausgaben"]:
        if a["jahr"] != jahr:
            bl += ("</div>" if jahr else "") + f'<h2>{a["jahr"]}</h2><div class="ti">'
            jahr = a["jahr"]
        neu = a["key"] == rahmen.STAND["aktuell"]
        bl += (f'<a href="{"./" if neu else "archiv/" + a["key"] + ".html"}"><img src="{a["bild"]}" alt="Titelseite Ausgabe {a["nr"]}/{a["jahr"]}" width="420" height="560" loading="lazy">'
               f'<b>{e(a["zeit"])}</b><span>{"Aktuelle Ausgabe, " if neu else ""}Nr. {a["nr"]} mit {a["tipps"]} Tipps</span><span>{e(a["sa"])}, {e(a["so"])}</span></a>')
    bl += "</div>" if jahr else ""
    css = f""".ti{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:30px 26px;margin-top:14px}} .r .ti a{{color:#161616;text-decoration:none;line-height:1.4}}
.ti img{{display:block;width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;object-position:top;box-shadow:0 2px 10px rgba(0,0,0,.18);margin-bottom:12px}}
.ti b{{display:block;font-weight:800;font-size:17px}} .ti span{{display:block;font-size:14.5px;color:#4A463D}} .ti a:hover b{{color:{rahmen.ROT}}}
@media (max-width:640px){{.ti{{grid-template-columns:1fr 1fr;gap:24px 14px}} .ti b{{font-size:15.5px}} .ti span{{font-size:13.5px}}}}"""
    (ROOT / "archiv" / "index.html").write_text(rahmen.seite("Alle Ausgaben",
        "Alle bisherigen Ausgaben von Gude Laune, der Wochenzeitung für Frankfurter Familien.",
        f'<article class="r"><h1>Alle Ausgaben</h1><p>Jede Woche eine Zeitungsseite, hier zum Nachlesen. Viele Orte und Angebote lohnen sich auch später noch.</p>{bl}</article>',
        aktiv="archiv/", weg=[("Alle Ausgaben", "")], css=css, base="../", canonical=SITE + "archiv/"), encoding="utf-8")

def teilen_menue(url, png):
    text = urllib.parse.quote(f"Gude Laune – die Kinder-Events der Woche in Frankfurt: {url}")
    u = urllib.parse.quote(url, safe="")
    return f"""<div class="sharebox"><button class="btn share" type="button" aria-haspopup="true" aria-expanded="false" id="teilen">Teilen</button>
<div class="sharemenu" id="teilenmenue" role="menu">
<button type="button" role="menuitem" id="bildteilen" hidden>Wochenbild teilen (Handy) …</button>
<a role="menuitem" href="https://wa.me/?text={text}" target="_blank" rel="noopener">In einem WhatsApp-Chat teilen</a>
<a role="menuitem" href="https://www.facebook.com/sharer/sharer.php?u={u}" target="_blank" rel="noopener">Auf Facebook teilen</a>
<a role="menuitem" href="https://t.me/share/url?url={u}&amp;text={urllib.parse.quote('Gude Laune – Kinder-Events in Frankfurt')}" target="_blank" rel="noopener">Bei Telegram teilen</a>
<a role="menuitem" href="mailto:?subject={urllib.parse.quote('Kinder-Events in Frankfurt diese Woche')}&amp;body={text}">Per E-Mail teilen</a>
<button type="button" role="menuitem" id="linkkopieren">Link kopieren</button>
<small>Für Instagram: „Wochenbild herunterladen“ und als Story posten – oder am Handy „Wochenbild teilen“.</small>
</div></div>"""

def rotation_js(png):
    """Wechselndes Werbebanner (alle 5 Sekunden ein anderes Spiel) + Teilen-Menü."""
    spiele = [dict(id=sp["id"], name=sp["name"], text=sp["text"], alt=sp["alt"], bild=f'produkte/spiele/{sp["id"]}.jpg')
              for sp in SPIELE if (ROOT / "produkte" / "spiele" / f'{sp["id"]}.jpg').exists()]
    return f"""<script>
(function(){{
var SP={json.dumps(spiele, ensure_ascii=False)};
var ad=document.querySelector('.anz');
if(ad&&SP.length>1){{
 for(var i=SP.length-1;i>0;i--){{var j=Math.floor(Math.random()*(i+1));var t=SP[i];SP[i]=SP[j];SP[j]=t;}}
 SP.forEach(function(s){{var im=new Image();im.src=s.bild;}});
 var n=0,pause=false;ad.addEventListener('mouseenter',function(){{pause=true}});ad.addEventListener('mouseleave',function(){{pause=false}});
 ad.href='https://nordend-spieleverleih.de/spieleauswahl/';
 setInterval(function(){{
  if(pause||document.hidden)return;var s=SP[n++%SP.length];ad.classList.add('wechsel');
  setTimeout(function(){{var b=ad.querySelector('.anzbild');b.style.backgroundImage='url('+s.bild+')';b.setAttribute('aria-label',s.alt);
   ad.querySelector('.anzh').textContent=s.name;ad.querySelector('.anzx').textContent=s.text+' Im Paket mit weiteren Spielen ab 75 €.';var l=ad.querySelector('.anzl');if(l)l.textContent='nordend-spieleverleih.de/spieleauswahl';ad.classList.remove('wechsel');}},350);
 }},5000);
}}
var btn=document.getElementById('teilen'),m=document.getElementById('teilenmenue');
if(btn){{
 btn.addEventListener('click',function(ev){{ev.stopPropagation();var o=m.classList.toggle('offen');btn.setAttribute('aria-expanded',o);}});
 document.addEventListener('click',function(){{m.classList.remove('offen');btn.setAttribute('aria-expanded','false');}});
 var url=document.querySelector('link[rel=canonical]').href;
 document.getElementById('linkkopieren').addEventListener('click',function(ev){{ev.stopPropagation();
  (navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(function(){{ev.target.textContent='Link kopiert ✓';}},function(){{window.prompt('Link kopieren:',url);}});}});
 var bt=document.getElementById('bildteilen');
 if(navigator.share){{bt.hidden=false;bt.addEventListener('click',function(ev){{ev.stopPropagation();
  fetch('{png}').then(function(r){{return r.blob()}}).then(function(bl){{var f=new File([bl],'gude-laune-wochenausgabe.png',{{type:'image/png'}});
   var d={{title:'Gude Laune',text:'Die Kinder-Events der Woche in Frankfurt: '+url}};
   if(navigator.canShare&&navigator.canShare({{files:[f]}}))d.files=[f];else d.url=url;return navigator.share(d);}}).catch(function(){{}});}});}}
}}
}})();
</script>"""

HEUTE_JS = """<script>(function(){var n=new Date(),h=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2);
if(!document.querySelector('.wt[data-t="'+h+'"]'))return;
document.querySelectorAll('[data-t]').forEach(function(x){if(x.dataset.t===h)x.classList.add('heute');else if(x.dataset.t<h)x.classList.add('vorbei');});})();</script>"""

def seite_web(base='', png='ausgabe.png', canonical=SITE, key='', davor='', danach=''):
    """Webseite einer Ausgabe. key = eigene Nummer (JJJJ-NN), davor/danach = Nachbarausgaben zum Blättern."""
    global WEB
    titel = f"Gude Laune – Kinder-Events in Frankfurt, {spanne(D['von'], D['bis'])}"
    alt = bool(base) and key != rahmen.STAND["aktuell"]
    WEB = True
    blatt = zeitung()
    WEB = False
    hinweis = f'''<p class="aelter">Das ist eine ältere Ausgabe. <a href="./">Zur Ausgabe dieser Woche</a></p>''' if alt else ""
    blaettern = ('<nav class="blaettern" aria-label="Ausgaben blättern">' + (f'<a href="archiv/{davor}.html">‹ Vorige Woche</a>' if davor else "<span></span>")
                 + '<a href="archiv/">Alle Ausgaben</a>'
                 + (f'<a href="{"./" if danach == rahmen.STAND["aktuell"] else f"archiv/{danach}.html"}">Nächste Woche ›</a>' if danach else "<span></span>") + "</nav>")
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{f'<base href="{base}">' if base else ""}<title>{e(titel)}</title>
<meta name="description" content="Was ist los mit Kindern in Frankfurt? Die Wochenzeitung für Frankfurter Familien: Kinder-Events, Flohmärkte und Wetter – jede Woche neu, nach Stadtteilen.">
<link rel="canonical" href="{canonical}"><meta property="og:title" content="{e(titel)}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE}{png}">
<script type="application/ld+json">{jsonld()}</script>
{FONTS}<style>{CSS}{rahmen.CSS}
.paper{{padding:26px 36px 30px}} .titel{{font-weight:900;font-size:30px;line-height:1.15;margin:0;text-wrap:balance}}
.dateline{{font-size:14px}} .k{{font-size:12.5px;letter-spacing:.06em}} .wd{{font-size:14px}} .tp{{font-size:19px}} .credit{{font-size:11.5px;color:#666}}
.t,.mx,.kx{{font-size:15.5px;line-height:1.45}} .fx{{font-size:14.5px}} .wh{{font-size:24px}} .mt,.kh{{font-size:18px}} .fh{{font-size:16.5px}} .anzx{{font-size:15px}} .foot{{font-size:12.5px}}
.weekend{{overflow:hidden}} .paper .acc{{color:{rahmen.ROT}}} .paper .pic,.paper .pic img,.paper .pic .illu{{height:190px}} .weekhead .h{{font-size:22px}}
.wt.heute{{background:{B};color:#fff}} .wt.heute .wd{{color:#fff}} .wt.heute .wi{{background:#fff;border-radius:50%;padding:3px}} .vorbei{{opacity:.55}}
.wk.heute{{background:#fff;margin:0 -12px;padding:12px;border-radius:4px}} .wk.heute .k::before{{content:"Heute";background:{B};color:#fff;border-radius:3px;padding:2px 7px;margin-right:8px;text-transform:none;letter-spacing:0}}
.aelter{{background:#fff;margin:0 0 14px;padding:12px 18px;border-radius:4px;font-weight:700}} .aelter a{{color:{B}}}
.blaettern{{display:grid;grid-template-columns:1fr auto 1fr;gap:12px;margin:18px 0 0;font-weight:800}} .blaettern a{{color:{B};padding:8px 0}} .blaettern a:last-child{{text-align:right}} .blaettern a:hover{{text-decoration:underline}}
.paper{{box-shadow:0 2px 18px rgba(0,0,0,.08)}}
.anz{{margin-top:16px}}
.dl{{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:18px 12px 0}}
.btn{{background:{B};color:#fff;font-weight:800;padding:11px 18px;border-radius:8px;border:0;font:inherit;font-weight:800;font-size:16px;cursor:pointer}} .btn.alt{{background:#1A7F4B}} .btn.share{{background:#fff;color:{B};box-shadow:inset 0 0 0 2px {B}}}
.sharebox{{position:relative;display:inline-block}}
.sharemenu{{display:none;position:absolute;left:50%;transform:translateX(-50%);bottom:calc(100% + 8px);background:#fff;border:1px solid #D8D2C6;border-radius:10px;box-shadow:0 8px 24px rgba(0,0,0,.15);padding:6px;min-width:230px;z-index:10;text-align:left}}
.sharemenu.offen{{display:block}} .sharemenu [hidden]{{display:none}}
.sharemenu a,.sharemenu button{{display:block;width:100%;text-align:left;padding:10px 12px;border-radius:6px;font:inherit;font-weight:700;font-size:15px;color:#161616;background:none;border:0;cursor:pointer}}
.sharemenu a:hover,.sharemenu button:hover{{background:#F5F2EA}}
.sharemenu small{{display:block;padding:6px 12px 4px;color:#777;font-size:11.5px;line-height:1.35}}
.anz{{transition:opacity .35s}} .anz.wechsel{{opacity:.15}}
.wk a:hover,.wh a:hover,.mt a:hover{{text-decoration:underline}}
{partner.CSS}{schulweg.CSS}{nordend.CSS}
@media (max-width:640px){{
 .paper{{padding:18px 14px}} .titel{{font-size:25px}} .paper .dateline{{flex-direction:row}} .dateline span:nth-child(2){{display:none}} .wehead{{flex-direction:column;gap:3px;padding:9px 14px}} .wehead .k{{letter-spacing:0;text-transform:none;font-size:14.5px}} .paper .pic,.paper .pic img,.paper .pic .illu{{height:200px}}
 .dateline{{flex-direction:column;align-items:center;text-align:center}} .weather{{gap:1px}} .wd span{{display:block}}
 .wgrid,.wkgrid{{grid-template-columns:1fr}} .wcol+.wcol{{padding-left:0;border-left:0;border-top:1px solid #D8D2C6;margin-top:12px;padding-top:12px}} .wcol:first-child{{padding-right:0}}
 .anz{{grid-template-columns:110px 1fr}} .wk.heute{{margin:0 -8px;padding:10px 8px}} .dl .btn,.sharebox{{width:100%;text-align:center}} .sharemenu{{left:0;right:0;transform:none}}
}}
</style></head><body>{rahmen.kopf("" if base else "./")}
<div class="gl-in gl-raster">{rahmen.spalte(ohne=key)}<main class="gl-haupt" id="inhalt" tabindex="-1">{rahmen.BAND}{ferien.band() if not alt and D["von"] <= ratgeber.FERIEN_BIS else ""}{hinweis}
{blatt}
{blaettern}
<div class="dl"><a class="btn" href="{png}" download>Wochenbild herunterladen</a><a class="btn alt" href="{WHATSAPP}">WhatsApp-Kanal folgen</a>{teilen_menue(canonical, png)}</div>
{schulweg.banner()}
{nordend.banner()}
{partner.banner()}
</main></div>
{rahmen.fuss()}{rotation_js(png)}{partner.JS}{rahmen.JS}{"" if alt else HEUTE_JS}{BEACON}</body></html>'''

if __name__ == "__main__":
    if "--wetter" in ARGS:
        try: wetter_holen()
        except Exception as ex: print("Wetter nicht geladen:", ex)
    wetter_aus_archiv()
    if "--fonts" in ARGS:
        try: fonts_laden(); FONTS = fonts_link() + ICONS
        except Exception as ex: print("Schriften nicht geladen:", ex)
    if "--bilder" in ARGS:
        bilder_laden()
        spiele_laden()
    (ROOT / "ausgabe.html").write_text(seite_bild(), encoding="utf-8")
    if "--png" in ARGS:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 800, "height": 1130}, device_scale_factor=2)
            pg.goto((ROOT / "ausgabe.html").as_uri())
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            stufe = pg.evaluate("window.einpassen()")
            if stufe < 0:
                print("WARNUNG: ZU VIEL TEXT – das Bild wird sehr lang. Texte kürzen oder Tipps streichen!")
            elif stufe > 3:
                print(f"Hinweis: Schrift wurde verkleinert (Stufe {stufe}) – lieber Texte kürzen.")
            else:
                print("Einpassen-Stufe:", stufe)
            pg.wait_for_timeout(200)
            pg.screenshot(path=str(ROOT / "ausgabe.png"), full_page=True)
            b.close()
    archivieren("--png" in ARGS)
    print("Ausgabe", D["nr"], "gebaut")
