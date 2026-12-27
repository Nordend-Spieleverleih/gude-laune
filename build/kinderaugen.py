"""Zeichnung und Zusatz-CSS für den Ratgeber „Schulweg üben“ (schulweg-ueben-frankfurt.html).

Die Zeichnung ist maßstäblich (100 Einheiten = 1 Meter): Erwachsene Person 1,72 m, Kind 1,20 m,
parkendes Auto 1,45 m hoch. Bewusst ohne Schrift im Bild, damit sie am Handy lesbar bleibt (Erklärung steht darunter).
"""
NAVY, KORALLE, GRUEN, SENF, HAUT = "#1B3B73", "#E25D4A", "#1A7F4B", "#D9A23B", "#E9BE98"


def _auto(x, dach, farbe, glas, licht):
    """Auto von vorn/hinten, 180 breit, steht auf y=280."""
    return (f'<rect x="{x+12}" y="252" width="26" height="28" rx="5" fill="#222"/><rect x="{x+142}" y="252" width="26" height="28" rx="5" fill="#222"/>'
            f'<path d="M{x+4} 262V206q0-12 10-16l20-{190-dach-6}q3-6 11-6h90q8 0 11 6l20 {190-dach-6}q10 4 10 16v56q0 6-6 6H{x+10}q-6 0-6-6z" fill="{farbe}"/>'
            f'<path d="M{x+27} 188l15-{188-dach-12}q1-3 5-3h86q4 0 5 3l15 {188-dach-12}z" fill="{glas}"/>'
            f'<rect x="{x+12}" y="208" width="28" height="14" rx="6" fill="{licht}"/><rect x="{x+140}" y="208" width="28" height="14" rx="6" fill="{licht}"/>'
            f'<rect x="{x+62}" y="228" width="56" height="13" rx="2" fill="#fff"/>')


GRAFIK = f"""<figure class="auge">
<svg viewBox="30 78 690 222" role="img" aria-label="Zeichnung: Eine erwachsene Person und ein Kind stehen am Bordstein hinter einem parkenden Auto. Der Blick der erwachsenen Person geht über das Autodach zum fahrenden Auto, der Blick des Kindes endet am parkenden Auto.">
<rect x="30" y="280" width="690" height="20" fill="#5B6068"/><path d="M30 268h190v32H30z" fill="#CFC6B2"/><path d="M212 268h8v32h-8z" fill="#A89F8B"/>
{_auto(236, 135, "#8C97A8", "#4E5B70", "#B93A28")}
{_auto(524, 133, KORALLE, "#F3DCD3", "#FFE9A8")}
<g><path d="M82 200h13l-1 62h-12zM97 200h13l2 62h-12z" fill="{NAVY}"/><path d="M80 260h16v8H78q0-6 2-8zM99 260h13q6 2 7 8H99z" fill="#222"/>
<path d="M82 128q14-8 28 0l3 76H79z" fill="{GRUEN}"/><path d="M95 134q8-2 9 6l3 42q0 5-5 5t-5-5z" fill="#14603A"/><circle cx="102" cy="188" r="5" fill="{HAUT}"/>
<path d="M91 112h11v14H91z" fill="{HAUT}"/><circle cx="98" cy="108" r="12" fill="{HAUT}"/><path d="M85 112q-3-17 13-17 10 0 12 8-9 0-14 3 0 8-5 12-5 0-6-6z" fill="#4A3324"/><circle cx="106" cy="107" r="1.7" fill="#161616"/></g>
<g><path d="M164 228h10v34h-10zM176 228h10v34h-10z" fill="{NAVY}"/><path d="M163 260h12v8h-13zM176 260h9q5 2 6 8h-15z" fill="#222"/>
<rect x="146" y="184" width="22" height="36" rx="6" fill="{KORALLE}"/><rect x="146" y="204" width="22" height="5" fill="#fff"/>
<path d="M164 184q12-6 22 0l3 48h-27z" fill="{SENF}"/><path d="M174 190q6-1 7 5l2 22q0 4-4 4t-4-4z" fill="#B9852A"/><circle cx="179" cy="222" r="4" fill="{HAUT}"/>
<path d="M170 172h9v10h-9z" fill="{HAUT}"/><circle cx="176" cy="162" r="13" fill="{HAUT}"/><path d="M162 167q-4-19 14-19 11 0 13 9-10-1-15 2 0 9-6 13-5 0-6-5z" fill="#7A4A21"/><circle cx="184" cy="161" r="1.8" fill="#161616"/></g>
<path d="M112 107L574 148" stroke="{GRUEN}" stroke-width="4" stroke-dasharray="11 7" fill="none"/><path d="M570 139l17 10-19 8z" fill="{GRUEN}"/>
<path d="M192 162h60" stroke="#B93A28" stroke-width="4" stroke-dasharray="11 7" fill="none"/><path d="M247 153l18 18M265 153l-18 18" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M247 153l18 18M265 153l-18 18" stroke="#B93A28" stroke-width="5" stroke-linecap="round"/>
</svg>
<figcaption><span><i style="background:{GRUEN}"></i>Auf Ihrer Höhe geht der Blick über das parkende Auto hinweg. Das rote Auto ist zu sehen.</span>
<span><i style="background:#B93A28"></i>Auf Kinderhöhe endet er am parkenden Auto. Umgekehrt sieht auch der Fahrer das Kind nicht.</span></figcaption></figure>"""

CSS = """
.auge{margin:20px 0 26px;max-width:720px} .auge svg{display:block;width:100%;height:auto;background:#fff;border-radius:4px 4px 0 0}
.auge figcaption{background:#fff;border-top:1px solid #D8D2C6;border-radius:0 0 4px 4px;padding:14px 18px 16px;display:grid;grid-template-columns:1fr 1fr;gap:10px 28px;font-size:15px;line-height:1.45}
.auge figcaption span{display:block;padding-left:22px;position:relative} .auge i{position:absolute;left:0;top:5px;width:12px;height:12px;border-radius:50%}
.r ol.schritte{max-width:720px;padding-left:24px;margin:10px 0} .r ol.schritte li{border:0;padding:5px 0 5px 4px} .r ol.schritte li::marker{font-weight:800;color:#B93A28}
@media (max-width:640px){.auge figcaption{grid-template-columns:1fr}}"""
