"""Eigenanzeige für das Schulwegposter (Projekt des Herausgebers, seit 27.12.2026).

  kasten()  – kleiner Kasten in der linken Spalte (alle Seiten), eingebunden in rahmen.spalte
  link(ort)  – Adresse mit Herkunft (ort = spalte, ratgeber); auch im Ratgeber „Schulweg üben“ benutzt

Linkziel, Texte und Bild nur hier ändern. Der Weg auf dem Bild ist erfunden (Beispielposter „Sophia“),
nie ein echtes Poster eines Kindes zeigen. Der Hinweis auf OpenStreetMap muss bleiben (Lizenz ODbL).
Eigene Anzeigen stehen nur in der linken Spalte, unter der Zeitung nur externe Händler (Herausgeber, 27.12.2026).
"""
ZIEL = "https://schulwegposter.de/"
BILD = "produkte/schulwegposter.jpg"
ALT = "Beispielposter „Sophias Schulweg“ mit Stadtplan von Frankfurt, orangem Weg, Bäcker, Spielplatz und Bagger"
KARTE = "Karte © OpenStreetMap-Mitwirkende"


def link(ort):
    return f"{ZIEL}?utm_source=gude-laune&amp;utm_medium=banner&amp;utm_campaign={ort}"


def kasten():
    return (f'<a class="gl-eigen" href="{link("spalte")}" target="_blank" rel="noopener"><img src="{BILD}" alt="{ALT}" style="object-position:top;height:200px" loading="lazy">'
            '<div><small>Anzeige</small><b>Der Schulweg als Poster</b><p>Von der Haustür bis zur Schule, zum Üben zu Hause. Gestalten ist kostenlos.</p>'
            f'<em>Poster gestalten</em><small>{KARTE}</small></div></a>')
