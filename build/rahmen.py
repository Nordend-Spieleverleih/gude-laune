"""Der Rahmen der Webseite gude-laune.de: Kopf mit Menü, linke Spalte, Fußbereich (seit 22.12.2026).

Gilt für ALLE Seiten der Webseite, aber nie für das Wochenbild (ausgabe.html/ausgabe.png) und die Social-Bilder.
build.py füllt einmal den STAND (Themen, Ausgaben, Tipps je Stadtteil), danach liefern die Funktionen fertiges HTML:

  kopf(aktiv)   – Zeitungskopf, Menüleiste, am Handy Menü-Knopf und Stadtteil-Leiste
  spalte()      – linke Spalte: Stadtteile, Eigenanzeigen, letzte Ausgaben
  fuss()        – Fußbereich mit allen Links
  seite(...)    – komplette Unterseite mit allem

Neue Themen-, Ratgeber- und Stadtteilseiten erscheinen automatisch in Menü, Spalte und Fußbereich.
CSS-Klassen beginnen mit „gl-“, nie mit „ad“, „ads“ oder „werbung“ (Werbeblocker, siehe README).
"""
import html
import json

e = lambda s: html.escape(str(s or "")).replace(" €", "\u00a0€")
B, A, PAPER, LOGO = "#1B3B73", "#E25D4A", "#F5F2EA", "#14452F"
ROT = "#B93A28"  # dunkleres Korallenrot für kleine Schrift auf hellem Grund (besser lesbar)
SITE = "https://gude-laune.de/"
NV = "https://nordend-spieleverleih.de/"
WHATSAPP = "https://whatsapp.com/channel/0029VbDjF5W4inos5DFyo101"
INSTAGRAM = "https://www.instagram.com/gude_laune_frankfurt/"
FACEBOOK = "https://www.facebook.com/profile.php?id=61596598190734"

# themen: datei -> (kurzname, datum, art) · ausgaben: neueste zuerst [{key, nr, jahr, zeit, sa, so, bild}]
STAND = {"themen": {}, "ausgaben": [], "aktuell": "", "je_stadtteil": {}, "reihenfolge": [], "tipps": 0, "gratis": 0,
         "fonts": "", "beacon": ""}

CSS = f"""
*{{box-sizing:border-box}}
html{{scroll-padding-top:70px}}
body{{margin:0;background:#E9E4D8;font-family:Nunito,system-ui,sans-serif;color:#161616;-webkit-text-size-adjust:100%}}
.gl-in{{max-width:1200px;margin:0 auto;padding:0 20px}}
.gl-sprung{{position:absolute;left:-9999px}} .gl-sprung:focus{{left:12px;top:12px;z-index:60;background:#fff;color:{B};padding:10px 14px;font-weight:800}}
.gl-kopf a,.gl-nav a,.gl-sp a,.gl-fuss a,.gl-leiste a{{text-decoration:none}}
.gl-kopf :focus-visible,.gl-sp :focus-visible,.gl-leiste :focus-visible,.gl-haupt :focus-visible{{outline:3px solid {B};outline-offset:2px}}
.gl-nav :focus-visible,.gl-fuss :focus-visible{{outline:3px solid #fff;outline-offset:-3px}}

.gl-kopf{{background:{PAPER}}}
.gl-kopf .gl-in{{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:20px;padding-top:20px;padding-bottom:18px}}
.gl-marke{{text-align:center;color:{LOGO};display:block}}
.gl-marke b{{display:block;font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:400;font-size:66px;line-height:1;letter-spacing:-1.5px;white-space:nowrap}}
.gl-marke span{{display:block;font-weight:700;font-size:15px;margin-top:6px}}
.gl-klein .gl-marke b{{font-size:48px}} .gl-klein .gl-marke span{{font-size:14px;margin-top:3px}} .gl-klein .gl-kopf .gl-in{{padding-top:14px;padding-bottom:12px}}
.gl-ohr{{font-size:15px;line-height:1.35}} .gl-ohr b{{font-weight:800}} .gl-ohr a{{color:inherit}} .gl-ohr a:hover b{{text-decoration:underline}}
.gl-wa{{justify-self:end;background:#1A7F4B;color:#fff!important;font-weight:800;font-size:15px;padding:11px 16px;border-radius:6px;white-space:nowrap}} .gl-wa:hover{{background:{LOGO}}}
.gl-knopf{{display:none}}

.gl-nav{{background:{LOGO};position:sticky;top:0;z-index:40}}
.gl-nav ul{{list-style:none;margin:0;padding:0}}
.gl-nav .gl-in>ul{{display:flex;justify-content:space-between}}
.gl-nav .gl-in>ul>li{{position:relative}}
.gl-nav .gl-in>ul>li>a,.gl-nav summary{{display:block;color:#fff;font-weight:700;font-size:16px;line-height:24px;padding:12px 12px;cursor:pointer;white-space:nowrap;list-style:none;box-shadow:inset 0 0 0 transparent}}
.gl-nav .gl-in>ul>li:first-child>a{{margin-left:-12px}} .gl-nav .gl-in>ul>li:last-child>a{{margin-right:-12px}}
.gl-nav summary::-webkit-details-marker{{display:none}}
.gl-nav summary::after{{content:"";display:inline-block;width:7px;height:7px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg);margin:0 2px 3px 9px}}
.gl-nav details[open] summary::after{{transform:rotate(225deg);margin-bottom:-1px}}
.gl-nav .gl-in>ul>li>a:hover,.gl-nav summary:hover,.gl-nav details[open] summary{{background:#0D3221}}
.gl-nav .gl-in>ul>li>a.gl-an,.gl-nav summary.gl-an{{box-shadow:inset 0 -4px 0 {A}}}
.gl-klapp{{position:absolute;left:0;top:100%;background:#fff;box-shadow:0 10px 28px rgba(20,40,30,.22);padding:10px;border-radius:0 0 6px 6px}}
.gl-klapp ul{{display:grid;grid-template-columns:1fr}} .gl-klapp.gl-zwei ul{{grid-template-columns:1fr 1fr;min-width:380px}}
.gl-klapp a{{display:block;padding:9px 12px;border-radius:4px;color:#161616;font-weight:700;font-size:16px;white-space:nowrap}}
.gl-klapp a:hover,.gl-klapp a.gl-an{{background:{PAPER};color:{LOGO}}}
.gl-klapp .gl-alle{{border-top:1px solid #D8D2C6;border-radius:0;margin-top:6px;padding-top:12px;color:{B};font-weight:800}}
.gl-klapp a:focus-visible{{outline-color:{B}}}
.gl-leiste,.gl-band{{display:none}}

.gl-raster{{display:grid;grid-template-columns:264px minmax(0,1fr);gap:28px;padding-top:24px;padding-bottom:56px;align-items:start}}
.gl-raster.gl-ohne{{grid-template-columns:minmax(0,1fr)}}
.gl-haupt{{min-width:0}} .gl-haupt:focus{{outline:0}}
.gl-sp h2{{font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:400;font-size:25px;line-height:1.1;color:{LOGO};margin:0;padding-bottom:8px;border-bottom:3px solid #161616}}
.gl-sp section{{margin-bottom:30px}}
.gl-sp ul{{list-style:none;margin:0;padding:0}}
.gl-orte li a{{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:8px 0;border-bottom:1px solid #CFC8B8;color:#161616;font-weight:700;font-size:16.5px}}
.gl-orte li a:hover,.gl-orte a.gl-an{{color:{ROT}}} .gl-orte span{{font-weight:600;font-size:13.5px;color:#5A554A}}
.gl-mehr{{display:inline-block;margin-top:12px;color:{B};font-weight:800;font-size:15px}} .gl-mehr:hover{{text-decoration:underline!important}}
.gl-eigen{{display:block;background:#fff;color:#161616;border-radius:4px;overflow:hidden;margin-bottom:14px}}
.gl-eigen img{{display:block;width:100%;height:140px;object-fit:cover}}
.gl-eigen div{{padding:10px 14px 14px}} .gl-eigen small{{font-size:12.5px;color:#666}} .gl-eigen b{{display:block;font-weight:800;font-size:18px;line-height:1.2;margin:2px 0 4px}}
.gl-eigen p{{margin:0;font-size:14.5px;line-height:1.4}} .gl-eigen em{{display:block;font-style:normal;font-weight:800;font-size:14.5px;color:{B};margin-top:8px}} .gl-eigen:hover em{{text-decoration:underline}}
.gl-alt li a{{display:grid;grid-template-columns:58px 1fr;gap:12px;padding:12px 0;border-bottom:1px solid #CFC8B8;color:#161616}}
.gl-alt img{{width:58px;height:76px;object-fit:cover;object-position:top;display:block;background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.2)}}
.gl-alt b{{display:block;font-weight:800;font-size:15.5px}} .gl-alt li a:hover b{{color:{ROT}}} .gl-alt span{{display:block;font-size:13.5px;line-height:1.35;color:#4A463D;margin-top:2px}}

.gl-krumen{{font-size:14px;color:#5A554A;margin:0 0 10px}} .gl-krumen a{{color:{B};font-weight:700;text-decoration:none}} .gl-krumen a:hover{{text-decoration:underline}} .gl-krumen i{{font-style:normal;margin:0 7px}}
.r{{background:{PAPER};padding:32px 40px 36px;line-height:1.6;font-size:16.5px;box-shadow:0 2px 18px rgba(0,0,0,.06)}}
.r>p,.r>ul.tipps,.r>dl,.r form{{max-width:720px}}
.r h1{{font-size:34px;line-height:1.15;font-weight:900;margin:0 0 12px;text-wrap:balance}} .r h2{{font-size:22px;line-height:1.25;font-weight:800;margin:32px 0 8px}} .r a{{color:{B}}}
.gl-foto{{margin:0 0 22px}} .gl-foto img{{display:block;width:100%;height:270px;object-fit:cover}} .gl-foto figcaption{{font-size:12px;color:#666;margin-top:4px}}

.gl-fuss{{background:{LOGO};color:#E8EEE9;font-size:15.5px}}
.gl-fuss .gl-in{{padding-top:38px;padding-bottom:30px}}
.gl-spalten{{display:grid;grid-template-columns:1.3fr 1.5fr 1fr 1fr;gap:32px}}
.gl-fuss b.gl-n{{display:block;font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:400;font-size:38px;line-height:1;color:#fff;margin-bottom:10px}}
.gl-fuss p{{margin:0 0 10px;line-height:1.5}} .gl-fuss h2{{font-size:16px;font-weight:800;color:#fff;margin:6px 0 8px}}
.gl-fuss ul{{list-style:none;margin:0;padding:0}} .gl-fuss .gl-zw{{columns:2;column-gap:20px}}
.gl-fuss a{{color:#E8EEE9;display:inline-block;padding:4px 0}} .gl-fuss a:hover{{color:#fff;text-decoration:underline}}
.gl-unten{{border-top:1px solid rgba(255,255,255,.25);margin-top:28px;padding-top:16px;display:flex;flex-wrap:wrap;gap:4px 24px;font-size:14px;align-items:center}} .gl-unten span{{padding:4px 0;margin-right:auto}}

@media (max-width:1040px){{
 .gl-raster{{grid-template-columns:minmax(0,1fr);gap:36px;padding-top:16px}}
 .gl-haupt{{order:1}} .gl-sp{{order:2;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:0 28px}} .gl-sp section{{margin-bottom:26px}}
 .gl-kopf{{position:sticky;top:0;z-index:45;border-bottom:3px solid {LOGO}}}
 .gl-kopf .gl-in,.gl-klein .gl-kopf .gl-in{{display:flex;justify-content:space-between;padding-top:9px;padding-bottom:9px;height:64px}}
 .gl-ohr,.gl-kopf .gl-wa{{display:none}}
 .gl-marke,.gl-klein .gl-marke{{text-align:left}} .gl-marke b,.gl-klein .gl-marke b{{font-size:33px;letter-spacing:-.8px}} .gl-marke span,.gl-klein .gl-marke span{{font-size:11.5px;margin-top:1px;white-space:nowrap}}
 .gl-knopf{{display:flex;align-items:center;gap:9px;background:{LOGO};color:#fff;border:0;border-radius:6px;font:800 16px Nunito,system-ui,sans-serif;padding:0 14px;height:44px;cursor:pointer}}
 .gl-knopf i{{display:block;width:18px;height:12px;border:solid #fff;border-width:2px 0;position:relative}} .gl-knopf i::after{{content:"";position:absolute;left:0;right:0;top:3px;height:2px;background:#fff}}
 .gl-knopf[aria-expanded=true] i{{border-width:0 0 2px;height:7px;margin-bottom:5px}} .gl-knopf[aria-expanded=true] i::after{{display:none}}
 .gl-nav{{display:none;position:fixed;top:64px;left:0;right:0;bottom:0;overflow:auto;overscroll-behavior:contain;z-index:44}} .gl-nav.gl-auf{{display:block}}
 .gl-nav .gl-in>ul{{display:block;padding:8px 0 40px}} .gl-nav .gl-in>ul>li{{border-bottom:1px solid rgba(255,255,255,.2)}}
 .gl-nav .gl-in>ul>li>a,.gl-nav summary{{font-size:19px;padding:14px 4px;margin:0!important}}
 .gl-nav .gl-in>ul>li>a.gl-an,.gl-nav summary.gl-an{{box-shadow:inset 4px 0 0 {A};padding-left:14px}}
 .gl-klapp{{position:static;background:none;box-shadow:none;padding:0 0 12px}} .gl-klapp.gl-zwei ul{{min-width:0}}
 .gl-klapp a{{color:#fff;font-size:17px;padding:10px 14px}} .gl-klapp a:hover,.gl-klapp a.gl-an{{background:#0D3221;color:#fff}} .gl-klapp .gl-alle{{color:#fff;border-color:rgba(255,255,255,.2)}} .gl-klapp a:focus-visible{{outline-color:#fff}}
 .gl-leiste{{display:flex;gap:8px;overflow-x:auto;padding:12px 16px 2px;scrollbar-width:none;-webkit-overflow-scrolling:touch}} .gl-leiste::-webkit-scrollbar{{display:none}}
 .gl-leiste a{{flex:none;background:#fff;color:#161616;font-weight:700;font-size:15px;padding:9px 14px;border-radius:4px}} .gl-leiste a:first-child{{background:{LOGO};color:#fff}} .gl-leiste a.gl-an{{background:{B};color:#fff}}
 .gl-band{{display:block;background:{B};color:#fff;font-weight:700;font-size:15px;line-height:1.35;padding:11px 14px;margin-bottom:14px;text-decoration:none;border-radius:4px}} .gl-band small{{font-size:12px;font-weight:600;display:block;opacity:.85}}
 .gl-spalten{{grid-template-columns:1fr 1fr}}
}}
@media (max-width:640px){{
 .gl-in{{padding-left:16px;padding-right:16px}} .gl-raster{{padding-left:8px;padding-right:8px}} .gl-sp{{padding:0 8px}}
 .r{{padding:22px 16px 28px;font-size:16px}} .r h1{{font-size:27px}} .r h2{{font-size:20px}} .gl-foto img{{height:190px}} .gl-krumen{{padding:0 8px}}
 .gl-spalten{{grid-template-columns:1fr;gap:22px}}
}}
@media print{{.gl-nav,.gl-sp,.gl-fuss,.gl-leiste,.gl-band,.gl-wa,.gl-knopf{{display:none!important}} .gl-raster{{display:block}}}}
"""

JS = """<script>(function(){
var k=document.querySelector('.gl-knopf'),n=document.querySelector('.gl-nav'),ds=[].slice.call(document.querySelectorAll('.gl-nav details'));
var klein=window.matchMedia('(max-width:1040px)');
function menue(auf){n.classList.toggle('gl-auf',auf);k.setAttribute('aria-expanded',auf);k.querySelector('span').textContent=auf?'Schließen':'Menü';document.documentElement.style.overflow=auf?'hidden':'';}
k.addEventListener('click',function(){menue(!n.classList.contains('gl-auf'));});
klein.addEventListener('change',function(){menue(false);});
ds.forEach(function(x){x.addEventListener('toggle',function(){if(x.open&&!klein.matches)ds.forEach(function(y){if(y!==x)y.open=false;});});});
document.addEventListener('click',function(ev){if(!klein.matches)ds.forEach(function(x){if(!x.contains(ev.target))x.open=false;});});
document.addEventListener('keydown',function(ev){if(ev.key!=='Escape')return;ds.forEach(function(x){if(x.open){x.open=false;x.querySelector('summary').focus();}});if(n.classList.contains('gl-auf')){menue(false);k.focus();}});
var an=document.querySelector('.gl-leiste .gl-an');if(an&&an.offsetLeft>200)an.parentNode.scrollLeft=an.offsetLeft-16;
})();</script>"""


def _art(art):
    """[(datei, kurzname)] einer Art; Stadtteile in der Reihenfolge aus data/stadtteile.json (nah am Nordend zuerst)."""
    x = [(f, v[0]) for f, v in STAND["themen"].items() if v[2] == art]
    if art == "stadtteil":
        r = STAND["reihenfolge"]
        x.sort(key=lambda p: (r.index(p[1]) if p[1] in r else 99, p[1]))
    return x


def _a(ziel, text, aktiv, klasse=""):
    k = " ".join(filter(None, [klasse, "gl-an" if ziel == aktiv else ""]))
    return f'<a href="{e(ziel)}"{f" class={chr(34)}{k}{chr(34)}" if k else ""}{" aria-current=page" if ziel == aktiv else ""}>{e(text)}</a>'


def _klapp(name, links, aktiv, alle=None, zwei=False):
    an = aktiv in [f for f, _ in links] + ([alle[0]] if alle else [])
    li = "".join(f"<li>{_a(f, t, aktiv)}</li>" for f, t in links)
    return (f'<li><details><summary{" class=gl-an" if an else ""}>{e(name)}</summary><div class="gl-klapp{" gl-zwei" if zwei else ""}"><ul>{li}</ul>'
            + (_a(alle[0], alle[1], aktiv, "gl-alle") if alle else "") + "</div></details></li>")


def kopf(aktiv=""):
    """aktiv = Adresse der gerade offenen Seite, z. B. './', 'archiv/', 'stadtteil-nordend.html'."""
    themen = _art("thema")
    direkt, rest = (themen, []) if len(themen) <= 4 else (themen[:3], themen[3:])  # Platz im Menü ist begrenzt
    menue = (f"<li>{_a('./', 'Diese Woche', aktiv)}</li><li>{_a('heute', 'Heute', aktiv)}</li>"
             + _klapp("Stadtteile", _art("stadtteil"), aktiv, ("stadtteile.html", "Alle Stadtteile im Überblick"), True)
             + "".join(f"<li>{_a(f, t, aktiv)}</li>" for f, t in direkt)
             + (_klapp("Mehr Themen", rest, aktiv) if rest else "")
             + _klapp("Ratgeber", _art("ratgeber"), aktiv)
             + f"<li>{_a('archiv/', 'Alle Ausgaben', aktiv)}</li><li>{_a('termin-melden.html', 'Termin melden', aktiv)}</li>")
    leiste = _a("stadtteile.html", "Stadtteile", aktiv) + "".join(_a(f, t, aktiv) for f, t in _art("stadtteil"))
    g = STAND["gratis"]
    return f"""<a class="gl-sprung" href="#inhalt" onclick="document.getElementById('inhalt').focus();return false">Zum Inhalt springen</a>
<header class="gl-kopf"><div class="gl-in">
<div class="gl-ohr"><a href="./"><b>Diese Woche {STAND["tipps"]} Tipps</b>{f"<br>davon {g} gratis" if g else ""}</a></div>
<a class="gl-marke" href="./"><b>Gude Laune</b><span>Die Wochenzeitung für Frankfurter Familien</span></a>
<a class="gl-wa" href="{WHATSAPP}">WhatsApp-Kanal folgen</a>
<button class="gl-knopf" type="button" aria-expanded="false" aria-controls="gl-menue"><i aria-hidden="true"></i><span>Menü</span></button>
</div></header>
<nav class="gl-nav" id="gl-menue" aria-label="Hauptmenü"><div class="gl-in"><ul>{menue}</ul></div></nav>
<nav class="gl-leiste" aria-label="Stadtteile">{leiste}</nav>"""


BAND = (f'<a class="gl-band" href="{NV}kindergeburtstag-frankfurt/"><small>Anzeige</small>Kindergeburtstag geplant? Spiele ausleihen beim Nordend-Spieleverleih</a>')


def spalte(aktiv="", ohne=""):
    """Linke Spalte. ohne = Schlüssel der gerade gezeigten Ausgabe (steht dann nicht in „Letzte Ausgaben“)."""
    je = STAND["je_stadtteil"]
    def ort(f, t):
        n = je.get(t, 0)
        an = ' class="gl-an" aria-current="page"' if f == aktiv else ""
        return f'<li><a href="{f}"{an}>{e(t)}{f"<span>{n} Tipp{chr(115) if n > 1 else str()}</span>" if n else ""}</a></li>'
    orte = "".join(ort(f, t) for f, t in _art("stadtteil"))
    alt = "".join(f'<li><a href="archiv/{a["key"]}.html"><img src="{a["bild"]}" alt="" width="58" height="76" loading="lazy">'
                  f'<span><b>{e(a["zeit"])}</b><span>{e(a["sa"])}, {e(a["so"])}</span></span></a></li>'
                  for a in [x for x in STAND["ausgaben"] if x["key"] not in (STAND["aktuell"], ohne)][:4])
    return f"""<aside class="gl-sp" aria-label="Stadtteile und ältere Ausgaben">
<section class="gl-orte"><h2>Tipps nach Stadtteil</h2><ul>{orte}</ul><a class="gl-mehr" href="stadtteile.html">Alle Stadtteile im Überblick</a></section>
<section><a class="gl-eigen" href="{NV}kindergeburtstag-frankfurt/"><img src="produkte/cornhole.jpg" alt="Cornhole-Spiel vom Nordend-Spieleverleih" loading="lazy"><div><small>Anzeige</small><b>Kindergeburtstag geplant?</b><p>Cornhole, Mölkky, Kubb und mehr im Paket ab 75 €.</p><em>Spiele ausleihen</em></div></a>
<a class="gl-eigen" href="{NV}schnitzeljagd/"><img src="produkte/schnitzeljagd-cover.jpg" alt="Titelseite der Schnitzeljagd für den Günthersburgpark" style="object-position:top" loading="lazy"><div><small>Anzeige</small><b>Schnitzeljagd für den Park</b><p>Günthersburgpark und Wasserpark, zum Ausdrucken für 12,90 €.</p><em>Schnitzeljagd ansehen</em></div></a></section>
<section class="gl-alt"><h2>Letzte Ausgaben</h2><ul>{alt}</ul><a class="gl-mehr" href="archiv/">Alle Ausgaben ansehen</a></section>
</aside>"""


def fuss():
    li = lambda x: "".join(f'<li><a href="{f}">{e(t)}</a></li>' for f, t in x)
    return f"""<footer class="gl-fuss"><div class="gl-in"><div class="gl-spalten">
<div><b class="gl-n">Gude Laune</b><p>Jede Woche ausgesuchte Kinder-Events, Flohmärkte und Ausflugstipps für Frankfurt.</p>
<ul><li><a href="{WHATSAPP}">WhatsApp-Kanal</a></li><li><a href="{INSTAGRAM}">Instagram</a></li><li><a href="{FACEBOOK}">Facebook</a></li></ul></div>
<div><h2>Stadtteile</h2><ul class="gl-zw">{li(_art("stadtteil"))}</ul></div>
<div><h2>Themen</h2><ul>{li(_art("thema"))}{li(_art("ratgeber"))}</ul></div>
<div><h2>Zeitung</h2><ul>{li([("./", "Diese Woche"), ("heute", "Heute in Frankfurt"), ("archiv/", "Alle Ausgaben"), ("termin-melden.html", "Termin melden")])}</ul></div>
</div><div class="gl-unten"><span>Ein Angebot von <a href="{NV}">Nordend-Spieleverleih</a>. Alle Angaben ohne Gewähr.</span><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></div></div></footer>"""


def krumen(weg):
    """Brotkrumen: weg = [(Name, Adresse), …, (Name der Seite, '')]. Liefert (HTML, strukturierte Daten für Google)."""
    teile = [("Start", "./")] + weg
    h = "<i>›</i>".join(f'<a href="{e(z)}">{e(n)}</a>' if z else f"<span>{e(n)}</span>" for n, z in teile)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        dict({"@type": "ListItem", "position": i + 1, "name": n}, **({"item": SITE + z.replace("./", "")} if z else {}))
        for i, (n, z) in enumerate(teile)]}
    return (f'<nav class="gl-krumen" aria-label="Pfad">{h}</nav>',
            '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>")


def seite(titel, desc, inhalt, aktiv="", weg=None, css="", kopfdaten="", base="", canonical="", noindex=False, mit_spalte=True):
    """Komplette Unterseite. aktiv = Adresse für die Markierung im Menü, weg = Brotkrumen."""
    k_html, k_ld = krumen(weg) if weg else ("", "")
    robots = '<meta name="robots" content="noindex">' if noindex else k_ld
    can = f'<link rel="canonical" href="{canonical}"><meta property="og:title" content="{e(titel)}"><meta property="og:url" content="{canonical}"><meta property="og:type" content="website"><meta property="og:image" content="{SITE}marke/gude-laune-profilbild.png">' if canonical else ""
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{f'<base href="{base}">' if base else ""}<title>{e(titel)} | Gude Laune</title>{f'<meta name="description" content="{e(desc)}">' if desc else ""}{can}{robots}{kopfdaten}
{STAND["fonts"]}<style>{CSS}{css}</style></head><body class="gl-klein">{kopf(aktiv)}
<div class="gl-in gl-raster{"" if mit_spalte else " gl-ohne"}">{spalte(aktiv) if mit_spalte else ""}<main class="gl-haupt" id="inhalt" tabindex="-1">{k_html}{inhalt}</main></div>
{fuss()}{JS}{STAND["beacon"]}</body></html>"""
