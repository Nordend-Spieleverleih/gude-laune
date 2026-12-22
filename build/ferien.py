"""Ferienkalender „21 Ferientage, 21 Ideen“ (seit Weihnachtsferien 2026/27): ein Tipp je Ferientag, als Kacheln.

Daten: data/ferien.json. Die Seite baut ratgeber.py/build.py (weihnachtsferien-frankfurt-mit-kindern.html),
die Bilder für Instagram und Facebook baut build/ferien_social.py (von Hand starten).
Für andere Ferien: data/ferien.json neu füllen und den Eintrag in ratgeber.SEITEN anpassen.
"""
import datetime, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
F = json.loads((ROOT / "data/ferien.json").read_text(encoding="utf-8"))
TAGE = F["tage"]
ART = {"theater": ("Theater", "#E25D4A", "#161616"), "museum": ("Museum", "#1B3B73", "#fff"),
       "mitmachen": ("Mitmachen", "#E3AE3B", "#161616"), "ausflug": ("Ausflug", "#14452F", "#fff")}
WDS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
MON = ["", "Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
d = datetime.date.fromisoformat
FARBEN = "".join(f".a-{k}{{background:{v[1]};color:{v[2]}}}" for k, v in ART.items())


def e(s):
    """Sicher ausgeben; Uhrzeiten, Altersangaben und Preise nie am Zeilenende trennen."""
    s = html.escape(str(s)).replace(" €", "\u00a0€").replace("ab ", "ab\u00a0")
    s = re.sub(r"(\d) (Uhr|Jahre|Jahren|Januar)", "\\1\u00a0\\2", s)
    return re.sub(r"(\d)–(\d)", "\\1\u2060–\u2060\\2", s)


def spanne(a, b):
    x, y = d(a), d(b)
    return f"{x.day}.–{y.day}. {MON[y.month]}" if x.month == y.month else f"{x.day}. {MON[x.month]} – {y.day}. {MON[y.month]}"


def wochen():
    """[(Name, Zeitraum, sieben Tage)]"""
    return [(n, spanne(TAGE[a][0], TAGE[a + 6][0]), TAGE[a:a + 7]) for n, a in F["wochen"]]


def gitter(links=True):
    def kachel(t):
        x = d(t[0]); innen = f"<i>{WDS[x.weekday()]}</i><b>{x.day}</b>"
        return (f'<a class="a-{t[1]}" href="#t{t[0]}" title="{e(t[2])}">{innen}</a>' if links else f'<div class="a-{t[1]}">{innen}</div>')
    return '<div class="gi">' + "".join(f"<p>{e(n)}</p>" + "".join(kachel(t) for t in ts) for n, _, ts in wochen()) + "</div>"


def legende():
    return '<div class="le">' + "".join(f'<span><i class="a-{k}"></i>{v[0]}</span>' for k, v in ART.items()) + "</div>"


CSS = FARBEN + """.r .gi{display:grid;grid-template-columns:repeat(7,1fr);gap:8px;margin:22px 0 16px;max-width:none} .r .gi p{grid-column:1/-1;margin:8px 0 -2px;font-weight:800;line-height:1.2}
.r .gi a{text-decoration:none;border-radius:4px;aspect-ratio:1/.86;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between} .r .gi a:hover{outline:3px solid #161616;outline-offset:1px}
.gi i{font-style:normal;font-weight:700;font-size:15px;line-height:1} .gi b{font-weight:900;font-size:36px;line-height:1} .r .gi a.a-theater,.r .gi a.a-mitmachen{color:#161616} .r .gi a.a-museum,.r .gi a.a-ausflug{color:#fff}
.le{display:flex;flex-wrap:wrap;gap:6px 22px;font-weight:700;font-size:15.5px} .le i{display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:8px;vertical-align:-1.5px}
.r h2.wo{font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:400;font-size:32px;color:#14452F;margin:42px 0 0;padding-bottom:8px;border-bottom:3px solid #161616;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:2px 16px} .wo span{font:700 16px Nunito,system-ui,sans-serif;color:#161616}
.ta{display:grid;grid-template-columns:66px minmax(0,1fr);gap:18px;padding:16px 0;border-bottom:1px solid #C9C4B8;scroll-margin-top:70px} .ta:target{background:#fff;box-shadow:0 0 0 12px #fff}
.ta .q{border-radius:4px;height:66px;padding:8px 9px;display:flex;flex-direction:column;justify-content:space-between} .q i{font-style:normal;font-weight:700;font-size:13px;line-height:1} .q b{font-weight:900;font-size:27px;line-height:1}
.r .ta h3{margin:0;font-weight:800;font-size:20px;line-height:1.25;hyphens:auto;overflow-wrap:break-word} .r .ta h3 a{color:#161616;text-decoration-color:#B9B3A6;text-underline-offset:3px} .r .ta p{margin:3px 0 0;line-height:1.5} .ta p b{color:#1B3B73} .ta .g{vertical-align:2px;margin-left:8px}
@media (max-width:640px){.r .gi{gap:4px} .r .gi a{padding:5px 6px;aspect-ratio:1} .gi i{font-size:12px} .gi b{font-size:21px} .r h2.wo{font-size:28px}}"""


def zeile(t):
    x = d(t[0])
    return (f'<div class="ta" id="t{t[0]}"><div class="q a-{t[1]}"><i>{WDS[x.weekday()]}</i><b>{x.day}</b></div><div>'
            f'<h3><a href="{html.escape(t[6])}" rel="nofollow">{e(t[2])}</a>{" <span class=g>gratis</span>" if t[5] else ""}</h3><p><b>{e(t[3])}.</b> {e(t[4])}</p></div></div>')


def inhalt():
    return gitter() + legende() + "".join(f'<h2 class="wo">{e(n)} <span>{z}</span></h2>' + "".join(zeile(t) for t in ts) for n, z, ts in wochen())


def band():
    """Hinweis auf der Startseite, solange die Ferien laufen (Aufruf in build.seite_web)."""
    farben = "".join(f'<i class="a-{t[1]}"></i>' for t in TAGE[:7])
    return (f'<style>{FARBEN}.fb{{display:flex;align-items:center;justify-content:space-between;gap:14px;background:#fff;border-radius:4px;padding:14px 18px;margin-bottom:14px;color:#161616;line-height:1.3;text-decoration:none!important}}.fb b{{display:block;font-weight:900;font-size:20px}}'
            f'.fb:hover b{{text-decoration:underline}}.fb span:last-child{{display:grid;grid-template-columns:repeat(4,16px);gap:4px;flex:none}}.fb i{{height:16px;border-radius:3px}}</style>'
            f'<a class="fb" href="weihnachtsferien-frankfurt-mit-kindern.html"><span><b>{e(F["titel"])}</b>Weihnachtsferien und Hessenwoche mit Kindern in Frankfurt</span><span aria-hidden="true">{farben}<i style="background:#161616"></i></span></a>')
