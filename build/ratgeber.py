"""Ratgeber-Seiten: dauerhafte Seiten zu Fragen, die Frankfurter Eltern jedes Jahr wieder googeln.

Jede Seite hat festen Text (unten) und kann zusätzlich passende Termine aus allen Ausgaben zeigen
(filter = Funktion, die für einen Termin True/False liefert).
'stand' = Datum der letzten inhaltlichen Änderung am festen Text (für die Sitemap).
Neue Seiten: einfach einen Eintrag in SEITEN ergänzen. Saisonseiten 4–6 Wochen vor der Saison anlegen.
"""

import ferien
import kinderaugen
import schulweg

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

SCHULWEG = f"""
<p>Bald allein zur Schule: Für Kinder ist das ein großer Schritt, für Eltern oft ein mulmiger. In Hessen geht die Schule nach den Sommerferien am <b>9. August 2027</b> wieder los. Wer den Schulweg jetzt schon ab und zu gemeinsam geht, hat bis dahin viel Zeit zum Üben. Am meisten hilft dabei, den Weg einmal so zu sehen, wie Ihr Kind ihn sieht.</p>

<h2>Den Schulweg mit Kinderaugen sehen</h2>
<p>Gehen Sie an jeder Stelle, an der Ihr Kind über die Straße muss, in die Hocke. Dazu rät auch die <a href="https://www.zdfheute.de/ratgeber/sicherer-schulweg-grundschule-kinder-tipps-eltern-100.html" rel="noopener">Deutsche Verkehrswacht</a>. Was von oben übersichtlich wirkt, ist auf Kinderhöhe oft eine Wand aus parkenden Autos, Mülltonnen und Hecken.</p>
{kinderaugen.GRAFIK}
<p>Es liegt nicht nur an der Größe. Kinder im Schulanfangsalter nehmen den Verkehr anders wahr als Erwachsene:</p>
<ul class="tipps">
<li><b>Tempo und Entfernung</b> können sie noch schlecht einschätzen. Ein Auto, das weit weg wirkt, ist schneller da als gedacht.</li>
<li><b>Von der Seite</b> bemerken sie weniger, weil ihr Blickfeld enger ist. Deshalb den Kopf wirklich drehen, nicht nur schielen.</li>
<li><b>Geräusche</b> können sie nicht sicher zuordnen. Sie hören ein Auto, wissen aber nicht, woher es kommt.</li>
<li><b>„Ich sehe das Auto, also sieht es mich auch“:</b> So denken viele Kinder. Üben Sie, auf den Blick des Fahrers zu achten und zu warten, bis das Auto steht.</li>
</ul>

<h2>Den passenden Weg aussuchen</h2>
<p>Der kürzeste Weg ist nicht immer der sicherste. Ein kleiner Umweg lohnt sich, wenn Ihr Kind dafür seltener über die Straße muss oder eine Ampel nutzen kann. Die Stadt Frankfurt hat dafür <a href="https://frankfurt.de/themen/arbeit-bildung-und-wissenschaft/bildung/schulen-in-frankfurt-am-main/schulweg-und-schuelerbefoerderung/schulwegplaene" rel="noopener">Schulwegpläne mit empfohlenen Fußwegen</a>. Schauen Sie dort zuerst nach oder fragen Sie im Sekretariat der Schule.</p>

<h2>So üben Sie den Weg</h2>
<ol class="schritte">
<li><b>An einem normalen Schulmorgen gehen.</b> Am Wochenende und in den Ferien ist viel weniger los. Die Sommerferien beginnen am 28. Juni 2027, bis dahin sollten Sie den Weg ein paarmal morgens gegangen sein.</li>
<li><b>Laut mitdenken.</b> „Hier halte ich an. Ich schaue in beide Richtungen. Es kommt kein Auto, jetzt gehe ich.“</li>
<li><b>Rollen tauschen.</b> Ihr Kind bringt Sie zur Schule und erklärt, worauf es achtet. So merken Sie schnell, was schon sitzt.</li>
<li><b>Abstand lassen.</b> Erst ein paar Schritte, später eine halbe Straße. Loben hilft mehr als ständiges Ermahnen.</li>
<li><b>Auch bei Regen und im Dunkeln üben.</b> Mit Kapuze und Schirm sieht der Weg ganz anders aus.</li>
</ol>

<h2>Diese drei Stellen brauchen besonders viel Übung</h2>
<p>Die Tipps dazu stammen aus dem <a href="https://frankfurt.de/-/media/frankfurtde/service-und-rathaus/verwaltung/aemter-und-institutionen/strassenverkehrsamt/pdf/36_10-schulweg-training.pdf" rel="noopener">Schulwegtraining der Frankfurter Verkehrserziehung</a>.</p>
<ul class="tipps">
<li><b>Einfahrten:</b> Davor stehen bleiben und schauen: in die Einfahrt, zur Straße und über die Schulter. Oft verrät schon ein anderes Pflaster auf dem Gehweg, dass hier Autos kreuzen.</li>
<li><b>Ampel und Zebrastreifen:</b> Auch bei Grün erst schauen, dann gehen. Am Zebrastreifen warten, bis die Räder stillstehen.</li>
<li><b>Parkende Autos:</b> Besser eine andere Stelle suchen. Geht es nicht anders, am Bordstein halten und prüfen, ob in den Autos jemand sitzt. Dann bis zur Ecke des Autos vorgehen, noch einmal stehen bleiben, in beide Richtungen schauen und erst bei freier Straße gehen.</li>
</ul>

<h2>Zu Hause weiterüben</h2>
<p>Straßennamen sagen einem Kind wenig. Der Bäcker an der Ecke, der Spielplatz und der gelbe Briefkasten schon eher. Suchen Sie unterwegs gemeinsam solche festen Punkte aus und malen Sie zu Hause eine Karte davon. Ihr Kind fährt den Weg mit dem Finger nach und erzählt, was als Nächstes kommt und wo es aufpassen muss.</p>
<p>Wer es schön gestaltet an die Wand hängen möchte: Auf <a href="{schulweg.link("ratgeber")}" target="_blank" rel="noopener">schulwegposter.de</a>, einem eigenen Projekt von uns, wird aus Ihrer Adresse und der Schule ein kindgerechter Stadtplan mit Bäcker, Spielplatz und Haltestelle. Den Weg können Sie so ändern, wie Sie ihn wirklich gehen. Das Gestalten ist kostenlos, ohne Wasserzeichen kostet die Datei zum Ausdrucken 7,90 €. Den Schulwegplan der Stadt ersetzt das Poster nicht.</p>

<h2>Gesehen werden</h2>
<p>Im Winter ist es morgens auf dem Schulweg noch dunkel. Ein dunkel gekleidetes Kind erkennen Autofahrer dann erst aus etwa 25 Metern, mit Reflektoren aus bis zu 140 Metern, so der <a href="https://presse.adac.de/regionalclubs/nordrhein-westfalen/adac-nordrhein-reflektoren-koennen-leben-retten.html" rel="noopener">ADAC</a>. Achten Sie auf Reflektoren an Jacke, Schuhen und Ranzen, und zwar rundherum.</p>

<h2>Wann kann mein Kind allein gehen?</h2>
<p>Das hängt vom Weg und vom Kind ab, die Entscheidung liegt bei Ihnen. Ein gutes Zeichen ist, wenn Sie alle Fragen mit Ja beantworten können:</p>
<ul class="tipps">
<li>Findet Ihr Kind den Weg, ohne zu fragen?</li>
<li>Bleibt es an jedem Bordstein von selbst stehen?</li>
<li>Klappt das auch, wenn eine Freundin auf der anderen Seite winkt?</li>
<li>Weiß es, wo es unterwegs Hilfe bekommt, zum Beispiel in der Apotheke?</li>
</ul>
<p>Bis dahin gibt es gute Zwischenlösungen: mit Kindern aus der Nachbarschaft gehen, im Wechsel von einem Elternteil begleitet, oder das Kind nur bis zur letzten schwierigen Stelle bringen. Wenn es ohne Auto nicht geht, lassen Sie Ihr Kind ein paar Hundert Meter vor der Schule aussteigen. Direkt vor dem Tor wird es durch die vielen Autos eng und unübersichtlich.</p>
<p class="klein">Weitere Quelle: <a href="https://www.adac.de/verkehr/verkehrssicherheit/kindersicherheit/schulweg/kinder-als-fussgaenger/" rel="noopener">ADAC, Sicherer Schulweg zu Fuß</a>. Den genauen Tag der Einschulung nennt Ihnen die Schule.</p>
"""

SEITEN = {
    "schulweg-ueben-frankfurt.html": {
        "kurz": "Schulweg üben",
        "titel": "Schulweg üben in Frankfurt: den Weg mit Kinderaugen sehen",
        "desc": "Schulweg üben in Frankfurt: was Kinder im Verkehr sehen und was nicht, Schulwegpläne der Stadt, fünf Schritte zum Üben und wann Ihr Kind allein gehen kann.",
        "stand": "2026-12-27",
        "css": kinderaugen.CSS,
        "html": SCHULWEG,
        "filter": None,
    },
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
