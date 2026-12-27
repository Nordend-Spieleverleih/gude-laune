"""Ratgeber-Seiten: dauerhafte Seiten zu Fragen, die Frankfurter Eltern jedes Jahr wieder googeln.

Jede Seite hat festen Text (unten) und kann zusätzlich passende Termine aus allen Ausgaben zeigen
(filter = Funktion, die für einen Termin True/False liefert).
'stand' = Datum der letzten inhaltlichen Änderung am festen Text (für die Sitemap).
Neue Seiten: einfach einen Eintrag in SEITEN ergänzen. Saisonseiten 4–6 Wochen vor der Saison anlegen.
"""

import ferien

NV = "https://nordend-spieleverleih.de/"

# Weihnachtsferien Hessen 2026/27 laut Hessischem Kultusministerium: 23.12.2026 – 12.01.2027
FERIEN_VON, FERIEN_BIS = "2026-12-23", "2027-01-12"

KINDERGEBURTSTAG = f"""
<p>Ein Kindergeburtstag in Frankfurt muss weder teuer noch kompliziert sein. Die Stadt hat große Parks, Museen mit Kinderprogramm und viele Orte, an denen eine Gruppe Kinder einen Nachmittag lang glücklich ist. Hier haben wir zusammengestellt, was sich bei Frankfurter Familien bewährt hat – draußen, drinnen und mit wenig Aufwand.</p>

<h2>Draußen feiern: im Park</h2>
<p>Von April bis Oktober ist ein Geburtstag im Park die entspannteste Lösung: viel Platz, kein Aufräumen in der Wohnung, und die Kinder können sich austoben. Beliebt sind zum Beispiel der <a href="stadtteil-nordend.html">Günthersburgpark im Nordend</a>, der <a href="stadtteil-westend.html">Grüneburgpark im Westend</a> und der <a href="stadtteil-ostend.html">Ostpark</a>. Ein paar Tipps:</p>
<ul class="tipps">
<li>Früh da sein und einen Platz mit Schatten und Nähe zum Spielplatz suchen.</li>
<li>Decken, Getränke, Müllbeutel und eine Bluetooth-Box für Musik einpacken.</li>
<li>Grillen nur dort, wo es ausdrücklich erlaubt ist – vorher bei der Stadt nachsehen.</li>
<li>Eine Ersatzplanung für Regen bereithalten (siehe unten).</li>
</ul>

<h2>Spiele, die immer funktionieren</h2>
<p>Am meisten Spaß machen Spiele, bei denen alle mitmachen können und die Regeln in einer Minute erklärt sind:</p>
<ul class="tipps">
<li><b>Für die Kleinen (3–6 Jahre):</b> <a href="{NV}schwungtuch-spielregeln/">Schwungtuch</a>, <a href="{NV}froebelturm-spielregeln/">Fröbelturm</a>, Sackhüpfen und Topfschlagen.</li>
<li><b>Für Grundschulkinder:</b> <a href="{NV}cornhole-spielregeln/">Cornhole</a>, <a href="{NV}leitergolf-spielregeln/">Leitergolf</a>, Mölkky, Kubb und <a href="{NV}jenga-spielregeln/">Riesen-Jenga</a>.</li>
<li><b>Für Größere:</b> <a href="{NV}spikeball-spielregeln/">Spikeball</a>, <a href="{NV}stakk-spielregeln/">STAKK</a> oder eine Schnitzeljagd mit Rätseln.</li>
</ul>
<p>Wer die großen Outdoor-Spiele nicht selbst kaufen will: Der Nordend-Spieleverleih verleiht Cornhole, Mölkky, Kubb, Riesen-Jenga und mehr als Paket, ab 75 €, mit Abholung im Nordend oder Lieferung in den Park. Welche Spiele in welchem Alter passen und wie der Nachmittag ablaufen kann, steht hier: <a href="{NV}kindergeburtstag-frankfurt/">Spiele mieten für den Kindergeburtstag in Frankfurt</a>.</p>

<h2>Schnitzeljagd im Park</h2>
<p>Eine Schnitzeljagd ist der Klassiker für Kinder ab etwa 5 Jahren. Für zwei Frankfurter Parks gibt es fertige Hefte zum Ausdrucken, mit Stationen, Rätseln und Lösungen für die Eltern: <a href="{NV}schnitzeljagd/">Schnitzeljagd Günthersburgpark und Wasserpark</a>. Als PDF kostet der Günthersburgpark 12,90 €, der Wasserpark ist kostenlos. Ausdrucken, Stifte einpacken, los geht's.</p>

<h2>Drinnen feiern: Museen und mehr</h2>
<p>Im Winter oder bei unsicherem Wetter lohnt sich ein Blick auf die Museen mit Kinderprogramm. Mehrere Frankfurter Häuser bieten Führungen oder Workshops für Kindergruppen an, etwa das <a href="stadtteil-altstadt.html">Junge Museum und das Struwwelpeter-Museum in der Altstadt</a> oder das Senckenberg Naturmuseum mit seinen Dinosauriern. Fragen Sie dort direkt nach Geburtstagsangeboten, Terminen und Preisen – beliebte Samstage sind oft Wochen im Voraus vergeben.</p>
<p>Weitere Ideen für drinnen stehen auf unserer Seite <a href="regentag-mit-kind-frankfurt.html">Mit Kind bei Regen in Frankfurt</a>.</p>

<h2>Kleine Checkliste</h2>
<ul class="tipps">
<li>4–6 Wochen vorher: Ort festlegen, bei Museen oder Spieleverleih reservieren.</li>
<li>3 Wochen vorher: Einladungen verteilen (mit Ort, Uhrzeit, Abholzeit und Telefonnummer).</li>
<li>1 Woche vorher: Wetterbericht im Blick behalten, Regen-Plan festlegen.</li>
<li>Am Tag: Pflaster, Feuchttücher, Sonnencreme und Wasser für alle.</li>
</ul>
"""

WEIHNACHTSFERIEN = f"""
<p>Die Weihnachtsferien in Hessen dauern vom <b>23. Dezember 2026 bis zum 12. Januar 2027</b>. Am Ende liegt die <b>Hessenwoche vom 6. bis 12. Januar</b>, wenn in vielen anderen Bundesländern schon wieder Schule ist. Hier steht für jeden Ferientag eine Idee, was Kinder in Frankfurt machen können, mit Uhrzeit, Alter und Stadtteil.</p>
{ferien.inhalt()}

<h2>Ideen, die in den Ferien immer gehen</h2>
<ul class="tipps">
<li><b>Museen:</b> Die städtischen Museen sind für Kinder und Jugendliche unter 18 Jahren in der Regel kostenlos. Für Familien besonders schön: das <a href="stadtteil-altstadt.html">Junge Museum</a>, das Senckenberg Naturmuseum und die Häuser am <a href="stadtteil-sachsenhausen.html">Museumsufer</a>.</li>
<li><b>Palmengarten:</b> Die Tropenhäuser sind auch im Winter warm und grün, und an manchen Abenden leuchten die Winterlichter (<a href="stadtteil-westend.html">mehr im Westend</a>).</li>
<li><b>Zoo:</b> Das Grzimekhaus mit nachtaktiven Tieren ist ein guter Plan für graue Tage (<a href="stadtteil-ostend.html">Ostend</a>).</li>
<li><b>Bibliotheken:</b> Viele Stadtteilbibliotheken haben auch in den Ferien geöffnet und bieten Vorlesen oder Bilderbuchkino an, teilweise mit Anmeldung.</li>
<li><b>Schwimmbad:</b> Hallenbäder wie das Panoramabad Bornheim oder die Titus Thermen sind eine gute Adresse für Regentage – vorher die Ferien-Öffnungszeiten prüfen.</li>
<li><b>Draußen:</b> Ein Winterspaziergang im Stadtwald mit Spielplatz-Stopp am Goetheturm oder im Günthersburgpark.</li>
</ul>
<p>Mehr Ideen für schlechtes Wetter: <a href="regentag-mit-kind-frankfurt.html">Mit Kind bei Regen in Frankfurt</a> · Kostenlose Angebote: <a href="gratis-kinder-events-frankfurt.html">Gratis-Kinder-Events</a>.</p>
"""

SEITEN = {
    "kindergeburtstag-frankfurt.html": {
        "kurz": "Kindergeburtstag",
        "titel": "Kindergeburtstag in Frankfurt – Ideen, Orte und Spiele",
        "desc": "Kindergeburtstag in Frankfurt feiern: die besten Parks, Spiele für jedes Alter, Schnitzeljagd zum Ausdrucken, Museen für drinnen und eine Checkliste.",
        "stand": "2026-12-17",
        "html": KINDERGEBURTSTAG,
        "filter": None,
    },
    "weihnachtsferien-frankfurt-mit-kindern.html": {
        "kurz": "Weihnachtsferien",
        "titel": "Weihnachtsferien und Hessenwoche in Frankfurt: 21 Ferientage, 21 Ideen",
        "desc": "Weihnachtsferien 2026/27 und Hessenwoche mit Kindern in Frankfurt: für jeden Tag vom 23. Dezember bis 12. Januar eine Idee mit Uhrzeit, Alter und Stadtteil.",
        "stand": "2026-12-22",
        "css": ferien.CSS,
        "html": WEIHNACHTSFERIEN,
        "filter": lambda t: FERIEN_VON <= t["datum"] <= FERIEN_BIS and not any(t["datum"] == x[0] and t["titel"] == x[2] for x in ferien.TAGE),
        "termine_titel": "Weitere Termine in den Ferien",
    },
}
