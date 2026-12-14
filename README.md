# Gude Laune – Die Wochenzeitung für Frankfurter Familien

Wöchentliche Kinder-Events in Frankfurt als Zeitungsseite (WhatsApp-Bild) und Webseite.
Ein Angebot von [Nordend-Spieleverleih](https://nordend-spieleverleih.de/).

## So funktioniert's
1. `data/ausgabe.json` enthält die Termine der Woche (wird wöchentlich neu geschrieben).
2. Bei jeder Änderung baut GitHub automatisch (`.github/workflows/ausgabe.yml`):
   echtes Wetter von Open-Meteo holen, Bilder laden, `ausgabe.png` und `index.html` erzeugen.
3. Das Wochenbild liegt danach unter https://gude-laune.de/ausgabe.png

- `data/anzeigen.json` – die Anzeigen für den Spieleverleih (wechseln wöchentlich)
- `produkte/` – Produktfotos aus dem Shop (früher `ads/` – umbenannt, weil Werbeblocker mit EasyList Germany/AdGuard Deutsch alles unter `*.de/ads/` blockieren; Ordner- und CSS-Klassennamen deshalb nie mit „ad“/„ads“/„werbung“ beginnen lassen)
- `img/` – Bilder der Wochenend-Tipps (nur freie Lizenzen oder eigene Fotos, mit Quellenangabe)
- `build/build.py` – die Vorlage

## Neu
- `archiv/` – jede Ausgabe wird automatisch dauerhaft gespeichert (Seite, Bild, Daten); Übersicht unter gude-laune.de/archiv/
- `impressum.html`, `datenschutz.html` – Rechtstexte (werden mitgebaut)
- `fonts/` – Schriften werden selbst ausgeliefert (keine Verbindung zu Google Fonts)
- Werbebanner für den Nordend-Spieleverleih auf der Webseite (Funktion `banner()` in `build/build.py`), Link zum WhatsApp-Kanal: `WHATSAPP` in `build/build.py`
- `data/partner.json` + `build/partner.py` + `produkte/partner/<name>/` – Partner-Banner (Kooperationen, aktuell little raised): rotiert alle 2 Sekunden unter den Nordend-Kacheln, stoppt bei Maus darüber, Links mit `rel="sponsored"` und UTM-Kennung. Die Kennzeichnung „Anzeige“ bleibt drin (Kooperation mit Gegenleistung = Werbung). Produkte ändern = Eintrag in `partner.json` + Bild (ca. 240 px breit) in den Ordner legen.
- `data/spiele.json` – alle Spiele des Spieleverleihs für das wechselnde Werbebanner (alle 5 Sekunden ein anderes Spiel, nur auf der Webseite). Fotos lädt der Bau nach `produkte/spiele/`.
- Teilen-Button mit Menü (WhatsApp, Facebook, Telegram, E-Mail, Link kopieren, am Handy: Wochenbild direkt teilen)
- `data/bilder.json` + `img/bib/` – Bildbibliothek: frei lizenzierte Fotos (Wikimedia Commons) von Orten, die oft vorkommen (Museen, Parks, Palmengarten, Zoo, Oper …), mit Urheber und Lizenz. Für die Wochenend-Haupt-Tipps zuerst hier nachsehen.
- `build/motive.py` – eigene Illustrationen (SVG): Jeder Tipp bekommt automatisch ein kleines Motiv (Laterne, Theater, Dino, Teddy …), passend zu Titel und Text. Optional per `"motiv": "<name>"` im Eintrag festlegen. Hat ein Wochenend-Tipp kein Foto, erscheint eine große Illustration.
- Das Wochenbild ist 800 px breit und mindestens 1130 px hoch; bei viel Text wird es länger (bis 1360 px), damit Anzeige und Fußzeile nie abgeschnitten werden.

## Redaktionelle Leitlinie
Vorrang haben pädagogisch wertvolle Angebote, die Kinder fördern – an erster Stelle Robotik, Coding und KI für Kinder, danach Mitmachen, Forschen, Lesen, Kreativ-Workshops, Natur und Sprache. Konzerte, reine Unterhaltung und Dauerangebote, die ohnehin jede Woche stattfinden, nur als Lückenfüller.

**Saison-Regel (vom Herausgeber):** In den Wochen vor großen Festen haben saisonale Familien-Events Vorrang und kommen auf jeden Fall in die Ausgabe – im Dezember alles rund um Weihnachten (Kinder-Weihnachtsmärkte, Plätzchenbacken, Nikolaus- und Weihnachtsmann-Aktionen, Weihnachtsbaum-Aktionen, Lichter-Events wie die Winterlichter im Palmengarten, Sonderfahrten mit Dampflok oder historischer Straßenbahn), vor Ostern Oster-Events, vor St. Martin Laternenumzüge und Martinsfeuer, dazu Fasching, Halloween usw.

**Seltene Top-Termine (vom Herausgeber):** Die Familien-Termine in der **Orangerie im Günthersburgpark** (Nordend) sind selten, sehr begehrt und immer schnell ausgebucht – sie haben Vorrang und kommen auf jeden Fall in die Ausgabe, möglichst als Haupt-Tipp. Jede Woche prüfen: [MUSICA+ Programm](https://musica-plus.com/programm/) („+family MitMachKonzert“, meist sonntags 11 + 15 Uhr), [Kinderschutzbund Frankfurt – Wintersingen in der Orangerie](https://www.kinderschutzbund-frankfurt.de/wintersingen-in-der-orangerie/) und [nordendffm.de](https://www.nordendffm.de/). Termine der nächsten 6 Wochen sofort in `data/merkliste.json` eintragen und dem Herausgeber als Vorschau melden, damit rechtzeitig auf die Tickets hingewiesen werden kann. Schulklassenkonzerte (+kids/+teens) sind nicht öffentlich und gehören nicht in die Ausgabe.

## SEO-Ausbau (Dezember 2026)
- `data/stadtteile.json` – dauerhafte Texte für die Stadtteilseiten (Einleitung, feste Orte, Tipp). Nur Dinge, die das ganze Jahr stimmen. Stadtteile mit Text bekommen immer eine Seite.
- `build/ratgeber.py` – Ratgeberseiten zu Fragen, die Eltern jedes Jahr googeln (Kindergeburtstag, Weihnachtsferien …). Neue Seite = neuer Eintrag in `SEITEN`. Saisonseiten 4–6 Wochen vor der Saison anlegen; Ferientermine jedes Jahr anpassen.
- `termin-melden.html` – Formular für Veranstalter, Versand über FormSubmit an info@nordend-spieleverleih.de (beim allerersten Absenden kommt eine Bestätigungsmail von FormSubmit, einmal bestätigen). Danke-Seite `termin-danke.html` (noindex).
- Sitemap: `lastmod` ist jetzt das echte Änderungsdatum (Ausgabe-Datum bzw. `stand`), nicht mehr das Build-Datum.
- Alle Themen-, Ratgeber- und Stadtteilseiten verlinken sich gegenseitig („Mehr bei Gude Laune“) und haben einen WhatsApp-Kanal-Hinweis.
