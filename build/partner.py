"""Partner-Banner (Kooperationen) für die Webseite, Daten in data/partner.json.

Rotierend (Intervall aus partner.json), Pause bei Maus/Tastatur-Fokus/Touch,
kein Wechsel bei „Bewegung reduzieren“. Kennzeichnung „Anzeige“ bleibt drin
(Kooperation = Gegenleistung = Werbung, Kennzeichnungspflicht).
Klassen beginnen bewusst mit „lrb“, nie mit „ad“ (Werbeblocker, siehe README).
"""
import json, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
e = lambda s: html.escape(str(s or ""))

CSS = """
.lrb{position:relative;margin:14px 0 0}
.lrb-w{display:grid;background:#fff;border:2px solid #1B3B73;border-radius:8px;overflow:hidden}
.lrb-s{grid-area:1/1;display:grid;grid-template-columns:120px 1fr;min-height:150px;color:inherit;text-decoration:none;opacity:0;visibility:hidden;transition:opacity .45s ease,visibility 0s linear .45s}
.lrb-s.is-on{opacity:1;visibility:visible;transition:opacity .45s ease}
.lrb-i{display:block;background:#F5F2EA;overflow:hidden}
.lrb-i img{display:block;width:100%;height:100%;object-fit:cover}
.lrb-t{display:flex;flex-direction:column;padding:12px 14px 22px}
.lrb-k{display:flex;justify-content:space-between;gap:8px;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#1B3B73}
.lrb-a{color:#8a8a8a;letter-spacing:.06em;font-weight:600;font-size:10px}
.lrb-h{font-weight:900;font-size:19px;line-height:1.15;margin:4px 0}
.lrb-x{font-size:13px;line-height:1.4}
.lrb-c{margin-top:8px;font-weight:800;font-size:13px;color:#E25D4A}
.lrb-c b{color:#161616}
.lrb-s:hover .lrb-h,.lrb-s:focus-visible .lrb-h{text-decoration:underline}
.lrb-d{position:absolute;left:134px;bottom:9px;display:flex;gap:5px}
.lrb-d button{width:7px;height:7px;padding:0;border:0;border-radius:50%;background:#D8D2C6;cursor:pointer}
.lrb-d button.is-on{background:#1B3B73}
@media (max-width:480px){.lrb-s{grid-template-columns:96px 1fr}.lrb-h{font-size:17px}.lrb-d{left:108px}}
"""

JS = """<script>(function(){
document.querySelectorAll('.lrb').forEach(function(box){
 var s=box.querySelectorAll('.lrb-s'),d=box.querySelector('.lrb-d'),i=0,t=null,dots=[],ms=+box.dataset.ms||2000;
 if(s.length<2)return;
 s.forEach(function(_,n){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Produkt '+(n+1)+' von '+s.length);b.onclick=function(){zeige(n);};d.appendChild(b);dots.push(b);});
 function zeige(n){s[i].classList.remove('is-on');s[i].setAttribute('aria-hidden','true');s[i].tabIndex=-1;dots[i].classList.remove('is-on');
  i=(n+s.length)%s.length;s[i].classList.add('is-on');s[i].removeAttribute('aria-hidden');s[i].removeAttribute('tabindex');dots[i].classList.add('is-on');}
 function stopp(){if(t){clearInterval(t);t=null;}}
 function start(){stopp();t=setInterval(function(){zeige(i+1);},ms);}
 dots[0].classList.add('is-on');
 box.addEventListener('mouseenter',stopp);box.addEventListener('mouseleave',start);
 box.addEventListener('focusin',stopp);box.addEventListener('focusout',start);
 box.addEventListener('touchstart',stopp,{passive:true});
 if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))start();
});})();</script>"""


def _daten():
    f = ROOT / "data/partner.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def banner(key="littleraised"):
    p = _daten().get(key)
    if not p or not p.get("produkte"):
        return ""
    slides = []
    for n, x in enumerate(p["produkte"]):
        aus = "" if n == 0 else ' tabindex="-1" aria-hidden="true"'
        slides.append(
            f'<a class="lrb-s{" is-on" if n == 0 else ""}" href="{e(p["basis"] + x["slug"] + p.get("utm", ""))}" target="_blank" rel="sponsored noopener"{aus}>'
            f'<span class="lrb-i"><img src="produkte/partner/{e(key)}/{e(x["bild"])}.jpg" alt="{e(x["alt"])}" loading="lazy" width="120" height="150"></span>'
            f'<span class="lrb-t"><span class="lrb-k"><span>{e(p["kicker"])}</span><span class="lrb-a">Anzeige</span></span>'
            f'<span class="lrb-h">{e(x["titel"])}</span><span class="lrb-x">{e(x["text"])}</span>'
            f'<span class="lrb-c"><b>{e(x["preis"])}</b> · Ansehen →</span></span></a>')
    return (f'<div class="lrb" data-ms="{int(p.get("intervall_ms", 2000))}" aria-roledescription="Karussell" aria-label="Produkte von {e(p["name"])}">'
            f'<div class="lrb-w">{"".join(slides)}</div><div class="lrb-d"></div></div>')
