"""Eigenanzeige für das Schulwegposter (Projekt des Herausgebers, seit 27.12.2026).

  banner()  – Banner unter der Zeitung (Startseite und alle Ausgaben), eingebunden in build.seite_web
  kasten()  – kleiner Kasten in der linken Spalte (alle Seiten), eingebunden in rahmen.spalte

Linkziel, Texte und Bild nur hier ändern. Der Weg auf dem Bild ist erfunden (Beispielposter „Sophia“),
nie ein echtes Poster eines Kindes zeigen. Der Hinweis auf OpenStreetMap muss bleiben (Lizenz ODbL).
CSS-Klassen beginnen mit „swp-“, nie mit „ad“ (Werbeblocker, siehe README).
"""
ZIEL = "https://schulwegposter.de/"
NAME = "schulwegposter.de"
BILD = "produkte/schulwegposter.jpg"
ALT = "Beispielposter „Sophias Schulweg“ mit Stadtplan von Frankfurt, orangem Weg, Bäcker, Spielplatz und Bagger"
KARTE = "Karte © OpenStreetMap-Mitwirkende"


def _link(ort):
    return f"{ZIEL}?utm_source=gude-laune&amp;utm_medium=banner&amp;utm_campaign={ort}"


# Gleiche Größe wie das little-raised-Banner darunter (Wunsch des Herausgebers, 27.12.2026): Maße siehe partner.CSS
CSS = """
.swp{display:grid;grid-template-columns:120px minmax(0,1fr);min-height:174px;margin:14px 0 0;background:#E0A13C;color:#0E2338;border-radius:8px;overflow:hidden;text-decoration:none}
.swp-b{display:block;position:relative;overflow:hidden;background:#FFFDF8} .swp-b img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.swp-t{display:flex;flex-direction:column;padding:14px 16px 12px}
.swp-o{display:flex;justify-content:space-between;gap:8px;font-size:12px;font-weight:700;line-height:1.35}
.swp-h{font-weight:900;font-size:19px;line-height:1.15;margin:4px 0}
.swp-x{font-size:13px;font-weight:600;line-height:1.4}
.swp-c{margin-top:8px;font-weight:800;font-size:13px}
.swp-q{margin-top:auto;padding-top:6px;font-size:10.5px;font-weight:600;line-height:1.3}
.swp:hover .swp-h{text-decoration:underline}
.swp:focus-visible{outline:3px solid #0E2338;outline-offset:3px}
@media (max-width:480px){.swp{grid-template-columns:96px minmax(0,1fr)}.swp-b img{object-fit:contain;object-position:center}.swp-h{font-size:17px}.swp-t{padding:12px 14px 10px}}
@media (max-width:1040px){body:not(.gl-klein) .swp-weg{display:none!important}}
"""


def banner():
    return (f'<a class="swp" href="{_link("zeitung")}" target="_blank" rel="noopener">'
            f'<span class="swp-b"><img src="{BILD}" alt="{ALT}" loading="lazy" width="560" height="792"></span>'
            f'<span class="swp-t"><span class="swp-o"><span>{NAME}</span><span>Anzeige</span></span>'
            '<span class="swp-h">Der Schulweg als Poster fürs Kinderzimmer</span>'
            '<span class="swp-x">Von der Haustür bis zur Schule, zum Üben zu Hause. Gestalten ist kostenlos.</span>'
            f'<span class="swp-c">Poster gestalten →</span><span class="swp-q">{KARTE}</span></span></a>')


def kasten():
    """Am Handy auf Ausgabenseiten ausgeblendet (swp-weg), dort steht kurz davor schon das Banner."""
    return (f'<a class="gl-eigen swp-weg" href="{_link("spalte")}" target="_blank" rel="noopener"><img src="{BILD}" alt="{ALT}" style="object-position:top;height:200px" loading="lazy">'
            '<div><small>Anzeige</small><b>Der Schulweg als Poster</b><p>Von der Haustür bis zur Schule, zum Üben zu Hause. Gestalten ist kostenlos.</p>'
            f'<em>Poster gestalten</em><small>{KARTE}</small></div></a>')
