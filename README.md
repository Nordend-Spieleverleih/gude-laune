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
- Werbebanner für den Nordend-Spieleverleih auf der Webseite (Kästen in der linken Spalte und Leiste am Handy, `build/rahmen.py`), Link zum WhatsApp-Kanal: `WHATSAPP` in `build/rahmen.py`
- `data/partner.json` + `build/partner.py` + `produkte/partner/<name>/` – Partner-Banner (Kooperationen, aktuell little raised): rotiert alle 2 Sekunden unter den Nordend-Kacheln, stoppt bei Maus darüber, Links mit `rel="sponsored"` und UTM-Kennung. Die Kennzeichnung „Anzeige“ bleibt drin (Kooperation mit Gegenleistung = Werbung). Produkte ändern = Eintrag in `partner.json` + Bild (ca. 240 px breit) in den Ordner legen.
- `data/spiele.json` – alle Spiele des Spieleverleihs für das wechselnde Werbebanner (alle 5 Sekunden ein anderes Spiel, nur auf der Webseite). Fotos lädt der Bau nach `produkte/spiele/`.
- Teilen-Button mit Menü (WhatsApp, Facebook, Telegram, E-Mail, Link kopieren, am Handy: Wochenbild direkt teilen)
- `data/bilder.json` + `img/bib/` – Bildbibliothek: frei lizenzierte Fotos (Wikimedia Commons) von Orten, die oft vorkommen (Museen, Parks, Palmengarten, Zoo, Oper …), mit Urheber und Lizenz. Für die Wochenend-Haupt-Tipps zuerst hier nachsehen.
- `build/illustrationen.py` + `data/illustrationen.json` + `img/illu/` – Illustrationen der kleinen Tipps (ab Ausgabe 52/2026, siehe „Bilder-Regel“).
- `build/motive.py` – Piktogramme (SVG), seit Ausgabe 52 nur noch Rückfall: Jeder Tipp bekommt automatisch ein kleines Motiv (Laterne, Theater, Dino, Teddy …), passend zu Titel und Text. Optional per `"motiv": "<name>"` im Eintrag festlegen. Hat ein Wochenend-Tipp kein Foto, erscheint eine große Illustration.
- Das Wochenbild ist 800 px breit und mindestens 1130 px hoch; bei viel Text wird es länger (bis 1360 px), damit Anzeige und Fußzeile nie abgeschnitten werden.

## Tages-Posts (vom Herausgeber, 17.12.2026)
- `build/tage.py` erzeugt nach jedem Bau: Tages-Storys (1080×1920), Karussellbilder (ein Bild je Tag, 1080×1350), `social/tage/plan-JJJJ-NN.json` (was wann mit welchem Text) und `heute.html`.
- Rhythmus: alles sonntags vorbereiten; sonntags 19 Uhr die Hauptausgabe, täglich 19 Uhr die Story für den NÄCHSTEN Tag, freitags 19 Uhr zusätzlich „Das Wochenende“. WhatsApp postet der Herausgeber selbst.
- **Die Hauptausgabe wird jeden Sonntag auf Instagram UND Facebook gepostet (Herausgeber, 22.12.2026), nie weglassen.** Instagram: `social/ausgabeNN-seite.png` (ganze Ausgabe auf einer Seite, 4:5, ohne Anzeige, aus `build/social.py`), dahinter die einzelnen Tage. Facebook: `archiv/JJJJ-NN.png` als Einzelbild.
- `https://gude-laune.de/heute` ist der feste Link für die Instagram-Bio (zeigt immer die aktuellen Tage mit allen Links, nie ändern).
- Meldet `tage.py` „läuft über“: Texte des Tages kürzen.

## Bilder-Regel (vom Herausgeber, 16.12.2026) – gilt für jede Ausgabe
1. **Wochenend-Haupt-Tipps: echtes, aktuelles Foto, das die VERANSTALTUNG zeigt** – nicht nur den Ort und nie in der falschen Jahreszeit (keine grünen Palmen zu den Winterlichtern, kein Sommerpark im Dezember). Zuerst `data/bilder.json`, dann gezielt Wikimedia Commons nach Veranstaltungsname + Jahr (z. B. „Winterlichter Palmengarten“, „Frankfurter Weihnachtsmarkt 2026“), neueste Aufnahmen zuerst. Nur CC0, gemeinfrei, CC BY, CC BY-SA. Keine erkennbaren Gesichter. Keine KI-Fotos.
2. **Alle kleinen Tipps: eigene Illustration statt Piktogramm**, jede Woche passend zu den Terminen gezeichnet. Ein Canva-KI-Bild pro Woche reicht: ein Bogen mit 4×2 Feldern = 8 Motive. Im Eintrag `"illu": "<id>"` setzen.
3. Kein KI-Guthaben? Dann passende Motive aus `data/illustrationen.json` wiederverwenden (geht auch automatisch über die Stichworte); was übrig bleibt, zeigt das Piktogramm auf einer Farbkachel. Die Ausgabe erscheint immer.
4. Unten steht automatisch „Illustrationen: mit KI erstellt“. Nicht entfernen.

**Ablauf Bogen:** Canva `generate-image` (Seitenverhältnis `LANDSCAPE_2_1`, Stilvorlage = Media-ID aus `stil_vorlage_canva` in `data/illustrationen.json`) → in voller Auflösung holen (Vorschau hat nur 200 px: Bild im Canva-Design `DAHd4nSUKEU` „Gude Laune Illustrationen Arbeitsblatt“ auf Seite 2 legen und diese Seite als PNG, 2400 px breit, exportieren) → `python build/illu_schneiden.py bogen.png 4x2 id1 … id8` → jedes Motiv ansehen → in `data/illustrationen.json` eintragen (id, datei, motiv, stichworte, monate, erste_ausgabe).

**Stil-Prompt (immer wörtlich gleich, nur die 8 Motive austauschen):**
> A clean 4 columns by 2 rows grid of eight separate square editorial illustrations, all exactly equal size, separated by plain cream gutters, no text, no letters, no numbers anywhere. All eight share exactly the same consistent style as the reference image: hand-made gouache and linocut print look like illustrations in a quality 1960s European children's picture book, visible paper grain, flat shapes, slightly imperfect edges, limited palette of warm cream, deep navy blue, coral red, dark forest green and mustard yellow. Warm, charming, calm, not glossy, not 3D. One clear large subject per square so it still reads at thumbnail size. Children with very simplified faces or seen from behind. No logos, no known characters, no real people. Row 1: (1) … (2) … (3) … (4) … Row 2: (5) … (6) … (7) … (8) …

## Abwechslungs-Regel (vom Herausgeber, 16.12.2026) – gilt für jede Ausgabe
Auslöser: Die TechnoTHEK war in 6 von 7 Ausgaben, die KiBi mit bis zu 3 Tipps in einer Ausgabe.
- **Dasselbe Angebot höchstens alle 4 Wochen** – auch unter anderem Titel (TechnoTHEK, Vorlesegeschichten, Kinderbibliothek, offene Werkstätten, Dauerausstellungen, Kinder-Weihnachtsmarkt …).
- **Pro Ausgabe höchstens ein Tipp vom selben Ort/Veranstalter.**
- Möglichst: kein Ort in drei Ausgaben hintereinander, höchstens 2 Tipps pro Thema, mindestens 5 verschiedene Stadtteile, wechselnde Flohmärkte.
- **Lieber ein neuer, einmaliger Termin als ein bewährtes Dauerangebot.** Die Abwechslung geht auch vor der Robotik-Priorität: Neue oder besondere Robotik-/Coding-/KI-Termine haben weiter Vorrang, das wöchentliche Dauerangebot nicht.
- Ausnahmen nur für Merkliste, Orangerie und einmalige Sonderprogramme, im Eintrag begründet mit `"ausnahme": "…"`.
- Prüfung: `python build/abwechslung.py --gesperrt JJJJ-MM-TT` (Montag der neuen Woche) zeigt, was pausiert; `python build/abwechslung.py` prüft die fertige Ausgabe und muss **0 Fehler** melden.

## Redaktionelle Leitlinie
Vorrang haben pädagogisch wertvolle Angebote, die Kinder fördern – an erster Stelle Robotik, Coding und KI für Kinder, danach Mitmachen, Forschen, Lesen, Kreativ-Workshops, Natur und Sprache. Konzerte, reine Unterhaltung und Dauerangebote, die ohnehin jede Woche stattfinden, nur als Lückenfüller und nur nach der Abwechslungs-Regel.

**Saison-Regel (vom Herausgeber):** In den Wochen vor großen Festen haben saisonale Familien-Events Vorrang und kommen auf jeden Fall in die Ausgabe – im Dezember alles rund um Weihnachten (Kinder-Weihnachtsmärkte, Plätzchenbacken, Nikolaus- und Weihnachtsmann-Aktionen, Weihnachtsbaum-Aktionen, Lichter-Events wie die Winterlichter im Palmengarten, Sonderfahrten mit Dampflok oder historischer Straßenbahn), vor Ostern Oster-Events, vor St. Martin Laternenumzüge und Martinsfeuer, dazu Fasching, Halloween usw.

**Seltene Top-Termine (vom Herausgeber):** Die Familien-Termine in der **Orangerie im Günthersburgpark** (Nordend) sind selten, sehr begehrt und immer schnell ausgebucht – sie haben Vorrang und kommen auf jeden Fall in die Ausgabe, möglichst als Haupt-Tipp. Jede Woche prüfen: [MUSICA+ Programm](https://musica-plus.com/programm/) („+family MitMachKonzert“, meist sonntags 11 + 15 Uhr), [Kinderschutzbund Frankfurt – Wintersingen in der Orangerie](https://www.kinderschutzbund-frankfurt.de/wintersingen-in-der-orangerie/) und [nordendffm.de](https://www.nordendffm.de/). Termine der nächsten 6 Wochen sofort in `data/merkliste.json` eintragen und dem Herausgeber als Vorschau melden, damit rechtzeitig auf die Tickets hingewiesen werden kann. Schulklassenkonzerte (+kids/+teens) sind nicht öffentlich und gehören nicht in die Ausgabe.

## SEO-Ausbau (Dezember 2026)
- `data/stadtteile.json` – dauerhafte Texte für die Stadtteilseiten (Einleitung, feste Orte, Tipp). Nur Dinge, die das ganze Jahr stimmen. Stadtteile mit Text bekommen immer eine Seite.
- `build/ratgeber.py` – Ratgeberseiten zu Fragen, die Eltern jedes Jahr googeln (Kindergeburtstag, Weihnachtsferien …). Neue Seite = neuer Eintrag in `SEITEN`. Saisonseiten 4–6 Wochen vor der Saison anlegen; Ferientermine jedes Jahr anpassen.
- `termin-melden.html` – Formular für Veranstalter, Versand über FormSubmit an info@nordend-spieleverleih.de (beim allerersten Absenden kommt eine Bestätigungsmail von FormSubmit, einmal bestätigen). Danke-Seite `termin-danke.html` (noindex).
- Sitemap: `lastmod` ist jetzt das echte Änderungsdatum (Ausgabe-Datum bzw. `stand`), nicht mehr das Build-Datum.
- Alle Themen-, Ratgeber- und Stadtteilseiten verlinken sich gegenseitig („Mehr bei Gude Laune“) und haben einen WhatsApp-Kanal-Hinweis.

## Rahmen der Webseite (seit 22.12.2026, Wunsch des Herausgebers: richtiger Header, linke Spalte)
- `build/rahmen.py` – Zeitungskopf, Menüleiste, linke Spalte (Stadtteile mit Tipps dieser Woche, Eigenanzeigen, letzte Ausgaben), Fußbereich, Brotkrumen. Gilt für alle Seiten inklusive `/heute`. Farben, Links und Menü nur hier ändern.
- Neue Stadtteil-, Themen- und Ratgeberseiten erscheinen automatisch in Menü, Spalte und Fußbereich. Ab 5 Themen wandern die übrigen in ein Aufklappmenü „Mehr Themen“.
- `stadtteile.html` – Übersicht aller Stadtteile. Reihenfolge = Reihenfolge in `data/stadtteile.json`. Kopffotos der Stadtteilseiten: `STADTTEIL_FOTO` in `build/build.py` (ids aus `data/bilder.json`).
- `archiv/index.html` – „Alle Ausgaben“ mit Titelseiten; kleine Vorschauen liegen in `archiv/vorschau/` und entstehen automatisch aus den Wochenbildern.
- Auf der Webseite ist der heutige Tag markiert, vergangene Tage der Woche sind blasser.
- **Das Wochenbild und die Social-Bilder haben mit dem Rahmen nichts zu tun**: `ausgabe.html` wird weiter ohne Rahmen gebaut (`WEB = False`).
- Ist der Wetterdienst nicht erreichbar, bleibt das zuletzt gespeicherte Wetter der Ausgabe stehen.
- `partner-werden.html` + roter Aufruf über dem Fußbereich jeder Seite (`ruf()` in `build/rahmen.py`): Einladung zu Partnerschaften, Kontakt per E-Mail an info@nordend-spieleverleih.de. Im Menü unter „Mitmachen“.
- Zeichen für WhatsApp, Instagram und Facebook im Fußbereich: Simple Icons (CC0), `ICONS` in `build/rahmen.py`.
- `data/ferien.json` + `build/ferien.py` – Ferienkalender „21 Ferientage, 21 Ideen“ als farbige Kacheln auf der Weihnachtsferien-Seite, Hinweis auf der Startseite bis Ferienende. `build/ferien_social.py` erzeugt daraus die Bilder für Instagram/Facebook (`social/ferien/`).
