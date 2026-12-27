"""Eigenanzeige für den Nordend-Spieleverleih: Banner unter der Zeitung (Wunsch des Herausgebers, 27.12.2026).

Gleiche Größe und gleicher Aufbau wie das Schulwegposter-Banner, die Grundform (.swp) steht in schulweg.CSS.
Nur auf der Webseite (build.seite_web), nie im Wochenbild oder in Posts. Preis bei Änderungen im Shop anpassen.
Auf dem Foto darf kein Gesicht erkennbar sein.
"""
ZIEL = "https://nordend-spieleverleih.de/?utm_source=gude-laune&amp;utm_medium=banner&amp;utm_campaign=zeitung"
NAME = "nordend-spieleverleih.de"
BILD = "produkte/spiele/leitergolf.jpg"
ALT = "Kind von hinten beim Leitergolf auf einer Wiese"

CSS = """
.swp-nv{background:#477C6E;color:#fff}
.swp.swp-nv .swp-b img{object-fit:cover;object-position:center}
.swp-nv:focus-visible{outline-color:#1B3B73}
"""


def banner():
    return (f'<a class="swp swp-nv" href="{ZIEL}" target="_blank" rel="noopener">'
            f'<span class="swp-b"><img src="{BILD}" alt="{ALT}" loading="lazy" width="120" height="174"></span>'
            f'<span class="swp-t"><span class="swp-o"><span>{NAME}</span><span>Anzeige</span></span>'
            '<span class="swp-h">Große Spiele für kleine und große Feste</span>'
            '<span class="swp-x">4, 7 oder 10 Outdoor-Spiele aussuchen, abholen oder liefern lassen. Ab 75\u00a0€ pro Tag.</span>'
            '<span class="swp-c">Spiele ausleihen →</span></span></a>')
