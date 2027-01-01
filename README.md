# Gude Laune – Die Wochenzeitung für Frankfurter Familien

Wöchentliche Kinder-Events in Frankfurt als Zeitungsseite (WhatsApp-Bild) und Webseite.
Ein Angebot von [Nordend-Spieleverleih](https://nordend-spieleverleih.de/).

## So funktioniert's
1. `data/ausgabe.json` enthält die Termine der Woche (wird wöchentlich neu geschrieben).
2. Bei jeder Änderung baut GitHub automatisch (`.github/workflows/ausgabe.yml`):
   echtes Wetter von Open-Meteo holen, Bilder laden, `ausgabe.png` und `index.html` erzeugen.
3. Das Wochenbild liegt danach unter https://gude-laune.de/ausgabe.png

- **Kein Werbebanner mit wechselnden Spielen (Herausgeber, 27.12.2026, gilt dauerhaft):** Der blaue Kasten in der Zeitung (Cornhole, Mölkky, STAKK, Schnitzeljagd …) ist überall entfernt: im Wochenbild, in allen Posts (WhatsApp, Instagram, Facebook) und auf der Webseite, auch in alten Ausgaben. Nicht wieder einbauen. Für den Spieleverleih wirbt der Kasten in der linken Spalte.
- `data/anzeigen.json` und das Feld `anzeige` in `data/ausgabe.json` – ohne Wirkung seit 27.12.2026
- `produkte/` – Produktfotos aus dem Shop (früher `ads/` – umbenannt, weil Werbeblocker mit EasyList Germany/AdGuard Deutsch alles unter `*.de/ads/` blockieren; Ordner- und CSS-Klassennamen deshalb nie mit „ad“/„ads“/„werbung“ beginnen lassen)
- `img/` – Bilder der Wochenend-Tipps (nur freie Lizenzen oder eigene Fotos, mit Quellenangabe)
- `build/build.py` – die Vorlage

## Neu
- `archiv/` – jede Ausgabe wird automatisch dauerhaft gespeichert (Seite, Bild, Daten); Übersicht unter gude-laune.de/archiv/
- `impressum.html`, `datenschutz.html` – Rechtstexte (werden mitgebaut)
- `fonts/` – Schriften werden selbst ausgeliefert (keine Verbindung zu Google Fonts)
- Werbebanner für den Nordend-Spieleverleih auf der Webseite (Kästen in der linken Spalte und Leiste am Handy, `build/rahmen.py`), Link zum WhatsApp-Kanal: `WHATSAPP` in `build/rahmen.py`
- `data/partner.json` + `build/partner.py` + `produkte/partner/<name>/` – Partner-Banner (Kooperationen, aktuell little raised): rotiert alle 2 Sekunden unter den Nordend-Kacheln, stoppt bei Maus darüber, Links mit `rel="sponsored"` und UTM-Kennung. Die Kennzeichnung „Anzeige“ bleibt drin (Kooperation mit Gegenleistung = Werbung). Produkte ändern = Eintrag in `partner.json` + Bild (ca. 240 px breit) in den Ordner legen.
- **Aufteilung der Anzeigen (Herausgeber, 27.12.2026, gilt dauerhaft):** Eigene Projekte (Spieleverleih, Schnitzeljagd, Schulwegposter) stehen nur als Kästen in der linken Spalte. Ganz unten unter der Zeitung stehen nur externe Händler, aktuell little raised (`build/partner.py`). Keine waagerechten Eigenbanner unter die Zeitung setzen.
- `build/schulweg.py` + `produkte/schulwegposter.jpg` – Kasten für das Schulwegposter in der linken Spalte. Linkziel, Text und Bild nur dort ändern.
- `data/spiele.json` – alle Spiele des Spieleverleihs, der Bau lädt ihre Fotos nach `produkte/spiele/`. Das wechselnde Banner gibt es seit 27.12.2026 nicht mehr.
- Teilen-Button mit Menü (WhatsApp, Facebook, Telegram, E-Mail, Link kopieren, am Handy: Wochenbild direkt teilen)
- `data/bilder.json` + `img/bib/` – Bildbibliothek: frei lizenzierte Fotos (Wikimedia Commons) von Orten, die oft vorkommen (Museen, Parks, Palmengarten, Zoo, Oper …), mit Urheber und Lizenz. Für die Wochenend-Haupt-Tipps zuerst hier nachsehen.
- `build/illustrationen.py` + `data/illustrationen.json` + `img/illu/` – Illustrationen der kleinen Tipps, dazu `build/illu_bestand.py` und `data/illu_wunschliste.json` (ab Ausgabe 52/2026, siehe „Bilder-Regel“).
- `build/motive.py` – Piktogramme (SVG), seit Ausgabe 52 nur noch Rückfall: Jeder Tipp bekommt automatisch ein kleines Motiv (Laterne, Theater, Dino, Teddy …), passend zu Titel und Text. Optional per `"motiv": "<name>"` im Eintrag festlegen. Hat ein Wochenend-Tipp kein Foto, erscheint eine große Illustration.
- Das Wochenbild ist 800 px breit und mindestens 1130 px hoch; bei viel Text wird es länger (bis 1360 px), damit die Fußzeile nie abgeschnitten wird.

- Optionale Felder je Termin: `"bildpos"` = Bildausschnitt des Fotos (CSS-Position, z. B. `"85% 12%"`), `"instagram"` = Konto des Veranstalters (z. B. `"@theateremotion"`), wird in den Instagram-Texten als „Mit dabei: …“ genannt.

## Tages-Posts (vom Herausgeber, 17.12.2026)
- `build/tage.py` erzeugt nach jedem Bau: Tages-Storys (1080×1920), Karussellbilder (ein Bild je Tag, 1080×1350), `social/tage/plan-JJJJ-NN.json` (was wann mit welchem Text) und `heute.html`.
- Rhythmus: alles sonntags vorbereiten; sonntags 19 Uhr die Hauptausgabe, täglich 19 Uhr die Story für den NÄCHSTEN Tag, freitags 19 Uhr zusätzlich „Das Wochenende“. WhatsApp postet der Herausgeber selbst.
- **Die Hauptausgabe wird jeden Sonntag auf Instagram UND Facebook gepostet (Herausgeber, 22.12.2026), nie weglassen.** Instagram: `social/ausgabeNN-seite.png` (ganze Ausgabe auf einer Seite, 4:5, aus `build/social.py`), dahinter die einzelnen Tage. Facebook: `archiv/JJJJ-NN.png` als Einzelbild.
- `https://gude-laune.de/heute` ist der feste Link für die Instagram-Bio (zeigt immer die aktuellen Tage mit allen Links, nie ändern).
- Meldet `tage.py` „läuft über“: Texte des Tages kürzen.

## Bilder-Regel (vom Herausgeber, 16.12.2026) – gilt für jede Ausgabe
1. **Wochenend-Haupt-Tipps: echtes, aktuelles Foto, das die VERANSTALTUNG zeigt** – nicht nur den Ort und nie in der falschen Jahreszeit (keine grünen Palmen zu den Winterlichtern, kein Sommerpark im Dezember). Zuerst `data/bilder.json`, dann gezielt Wikimedia Commons nach Veranstaltungsname + Jahr (z. B. „Winterlichter Palmengarten“, „Frankfurter Weihnachtsmarkt 2026“), neueste Aufnahmen zuerst. Nur CC0, gemeinfrei, CC BY, CC BY-SA. Keine erkennbaren Gesichter. Keine KI-Fotos.
2. **Alle kleinen Tipps: eigene Illustration statt Piktogramm.** Seit 26.12.2026 kommt sie zuerst aus der **Bibliothek** (rund 150 Motive für das ganze Jahr, vom Herausgeber gewünscht: gut speichern und immer wieder nutzen). `python build/illu_bestand.py --vorschlag` zeigt je Tipp die besten Motive, `--setzen` trägt sie ein. Vorschläge kurz prüfen und bei Bedarf `"illu": "<id>"` von Hand ändern (`--suche <wort>` hilft).
3. **Abwechslung:** Passen mehrere Motive, nimmt das Programm das, das am längsten nicht zu sehen war. Der Verlauf steht in `archiv/*.json`, deshalb `"illu"` immer fest eintragen (`--setzen`).
4. **Neu zeichnen nur, was wirklich fehlt.** Canva Pro gibt es nur bis ca. 25.01.2027, das KI-Guthaben ist auch damit begrenzt (am 26.12.2026 gingen rund 20 Bögen am Stück, danach „cooling down“: etwa alle 8 bis 10 Minuten ein Bogen; Vergrößern meldete „Not enough AI credits“). Reihenfolge: Tipp ohne passendes Motiv, dann `data/illu_wunschliste.json` (Feste zuerst). Ohne Guthaben: Bibliothek, sonst zeigt der Bau ein Piktogramm auf einer Farbkachel. Die Ausgabe erscheint immer.
5. Unten steht automatisch „Illustrationen: mit KI erstellt“. Nicht entfernen.
6. **Wochenend-Haupt-Tipp ohne passendes Foto (Herausgeber, 27.12.2026):** keine alten Piktogramme mehr, sondern eine Bibliotheks-Illustration per `"illu": "<id>"` im Haupt-Tipp (z. B. Papageno → Theater-/Märchenbühne, Städel → Museums-/Gemälde-Motiv). Wiederkehrende Orte (Papageno, Städel) bekommen bei Gelegenheit ein eigenes Motiv. Haupt-Tipp-Illustrationen zählen für die Abwechslung mit.

**Wo alles liegt:** `img/illu/<id>.jpg` (400 px, Webseite und Wochenbild), `img/illu/gross/<id>.webp` (bis 1080 px, Storys und Karussell, automatisch), `data/illustrationen.json` (Stichworte, Monate, Canva-IDs), Original-Bögen in voller Größe im Branch `illustrationen-originale` und im Canva-Ordner „Gude Laune Illustrationen“.

**Ablauf Bogen (6 Motive, 3×2 – schärfer als die alten 4×2-Bögen):** Canva `generate-image` (`LANDSCAPE_3_2`, Stilvorlage = `stil_vorlage_canva` in `data/illustrationen.json`) → im Canva-Design `DAHd4nSUKEU` „Gude Laune Illustrationen Arbeitsblatt“ auf Seite 2 legen (2400×1600) und als PNG, 2400 px breit, exportieren → auf 2400×1600 zuschneiden → `python build/illu_schneiden.py bogen.png 3x2 id1 … id6` → jedes Motiv ansehen (Anzahl Kerzen, Jahreszeit, kein Alkohol, keine Schrift, nichts angeschnitten) → Wunschlisten-Motive mit `python build/illu_bestand.py --uebernehmen` eintragen, andere von Hand in `data/illustrationen.json` (id, datei, motiv, genau, stichworte, monate, erste_ausgabe). `upscale-image` kostet ebenfalls Guthaben, nur nutzen, wenn genug da ist. Bögen aus ChatGPT oder Gemini gehen genauso ab dem Schritt „schneiden“.

**Stil-Prompt (immer wörtlich gleich, nur die 6 Motive austauschen):**
> A clean 3 columns by 2 rows grid of six separate square editorial illustrations, all exactly equal size, separated by plain cream gutters, no text, no letters, no numbers anywhere. All six share exactly the same consistent style as the reference image: hand-made gouache and linocut print look like illustrations in a quality 1960s European children's picture book, visible paper grain, flat shapes, slightly imperfect edges, limited palette of warm cream, deep navy blue, coral red, dark forest green and mustard yellow. Warm, charming, calm, not glossy, not 3D. One clear large subject per square so it still reads at thumbnail size. Children with very simplified faces or seen from behind, with varied hair colours and skin tones. No logos, no known characters, no real people. Row 1: (1) … (2) … (3) … Row 2: (4) … (5) … (6) …

## Abwechslungs-Regel (vom Herausgeber, 16.12.2026) – gilt für jede Ausgabe
Auslöser: Die TechnoTHEK war in 6 von 7 Ausgaben, die KiBi mit bis zu 3 Tipps in einer Ausgabe.
- **Dasselbe Angebot höchstens alle 4 Wochen** – auch unter anderem Titel (TechnoTHEK, Vorlesegeschichten, Kinderbibliothek, offene Werkstätten, Dauerausstellungen, Kinder-Weihnachtsmarkt …).
- **Pro Ausgabe höchstens ein Tipp vom selben Ort/Veranstalter.**
- Möglichst: kein Ort in drei Ausgaben hintereinander, höchstens 2 Tipps pro Thema, mindestens 5 verschiedene Stadtteile, wechselnde Flohmärkte.
- **Lieber ein neuer, einmaliger Termin als ein bewährtes Dauerangebot.** Die Abwechslung geht auch vor der Robotik-Priorität: Neue oder besondere Robotik-/Coding-/KI-Termine haben weiter Vorrang, das wöchentliche Dauerangebot nicht.
- Ausnahmen nur für Merkliste, Orangerie und einmalige Sonderprogramme, im Eintrag begründet mit `"ausnahme": "…"`.
- Prüfung: `python build/abwechslung.py --gesperrt JJJJ-MM-TT` (Montag der neuen Woche) zeigt, was pausiert; `python build/abwechslung.py` prüft die fertige Ausgabe und muss **0 Fehler** melden.

## Flohmarkt-Regel (vom Herausgeber, 27.12.2026)
- Die Flohmarkt-Ecke soll jede Woche gefüllt sein, gern jede Woche ein anderer Flohmarkt, am besten mit **Fokus auf Kinder** (Kindersachen-Flohmärkte, Kinderkleiderbasare). Dafür im Netz suchen (frankfurtmitkind.de/frankfurt/kind/kinderflohmarkt/, kinderflohmarkt-frankfurt.de, kinderflohmarkt.com, kinderbasar-online.de, kindaling.de, Kitas, Kirchengemeinden).
- Oft gibt es Kinderflohmärkte im **Saalbau Bornheim** (Arnsburger Str. 24) oder in der **Martin-Luther-Kirche** (Luthergemeinde, Nordend, Kinder-Kleiderbasar). Ebenso **Hofflohmärkte im Nordend** (hofflohmaerkte.de): Diese Termine kommen mit **hoher Priorität** in die Ausgabe.
- Macht der große Flohmarkt am Mainufer (HFM, Schaumainkai/Lindleystraße) Pause, das in den Text schreiben („pausiert bis …“) und einen anderen Flohmarkt suchen; die Ecke nicht leer lassen.

## Redaktionelle Leitlinie
Vorrang haben pädagogisch wertvolle Angebote, die Kinder fördern – an erster Stelle Robotik, Coding und KI für Kinder, danach Mitmachen, Forschen, Lesen, Kreativ-Workshops, Natur und Sprache. Konzerte, reine Unterhaltung und Dauerangebote, die ohnehin jede Woche stattfinden, nur als Lückenfüller und nur nach der Abwechslungs-Regel.

**Saison-Regel (vom Herausgeber):** In den Wochen vor großen Festen haben saisonale Familien-Events Vorrang und kommen auf jeden Fall in die Ausgabe – im Dezember alles rund um Weihnachten (Kinder-Weihnachtsmärkte, Plätzchenbacken, Nikolaus- und Weihnachtsmann-Aktionen, Weihnachtsbaum-Aktionen, Lichter-Events wie die Winterlichter im Palmengarten, Sonderfahrten mit Dampflok oder historischer Straßenbahn), vor Ostern Oster-Events, vor St. Martin Laternenumzüge und Martinsfeuer, dazu Fasching, Halloween usw.

**Seltene Top-Termine (vom Herausgeber):** Die Familien-Termine in der **Orangerie im Günthersburgpark** (Nordend) sind selten, sehr begehrt und immer schnell ausgebucht – sie haben Vorrang und kommen auf jeden Fall in die Ausgabe, möglichst als Haupt-Tipp. Jede Woche prüfen: [MUSICA+ Programm](https://musica-plus.com/programm/) („+family MitMachKonzert“, meist sonntags 11 + 15 Uhr), [Kinderschutzbund Frankfurt – Wintersingen in der Orangerie](https://www.kinderschutzbund-frankfurt.de/wintersingen-in-der-orangerie/) und [nordendffm.de](https://www.nordendffm.de/). Termine der nächsten 6 Wochen sofort in `data/merkliste.json` eintragen und dem Herausgeber als Vorschau melden, damit rechtzeitig auf die Tickets hingewiesen werden kann. Schulklassenkonzerte (+kids/+teens) sind nicht öffentlich und gehören nicht in die Ausgabe.

## SEO-Ausbau (Dezember 2026)
- `data/stadtteile.json` – dauerhafte Texte für die Stadtteilseiten (Einleitung, feste Orte, Tipp). Nur Dinge, die das ganze Jahr stimmen. Stadtteile mit Text bekommen immer eine Seite.
- `build/ratgeber.py` – Ratgeberseiten zu Fragen, die Eltern jedes Jahr googeln (Kindergeburtstag, Weihnachtsferien …). Neue Seite = neuer Eintrag in `SEITEN`. Saisonseiten 4–6 Wochen vor der Saison anlegen; Ferientermine jedes Jahr anpassen.
- `schulweg-ueben-frankfurt.html` (seit 27.12.2026): Text in `build/ratgeber.py`, Zeichnung „Kinderaugen“ in `build/kinderaugen.py`. schulwegposter.de kommt nur einmal nebenbei im Text vor und ist als eigenes Projekt gekennzeichnet. Jedes Jahr im Januar Schulbeginn und Ferienbeginn anpassen, bei Preisänderung auch die 7,90 €.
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
