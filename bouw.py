"""Bouwt de statische pagina's. Gebruik: python3 bouw.py"""
import json
B="www.veldman-fourage.nl/wp-content/uploads/2021/02/"
def foto(naam,alt,sizes="100vw",lcp=False):
    u=lambda w:f"https://images.weserv.nl/?url={B}{naam}-2048x1152.jpg&amp;w={w}&amp;output=webp&amp;q=78"
    extra='fetchpriority="high"' if lcp else 'loading="lazy"'
    return f'<img src="{u(1200)}" srcset="{u(700)} 700w, {u(1200)} 1200w, {u(2000)} 2000w" sizes="{sizes}" width="2048" height="1152" alt="{alt}" {extra} decoding="async">'
from PIL import Image
def eigen(naam,alt,lcp=False):
    w,h=Image.open(f"foto/{naam}.webp").size
    return f'<img src="foto/{naam}.webp" width="{w}" height="{h}" alt="{alt}" {'fetchpriority="high"' if lcp else 'loading="lazy"'} decoding="async">'
NAV=[("foliebalen.html","Foliebalen"),("hooi.html","Hooi"),("stro.html","Stro"),("houtbriketten.html","Briketten"),("houtpellets.html","Pellets")]
from urllib.parse import quote
def wa(tekst="Hallo, ik heb een vraag."): return "https://wa.me/31621481474?text="+quote(tekst)
CATALOGUS="https://wa.me/c/31621481474"
LD={"@context":"https://schema.org","@type":"LocalBusiness","name":"Veldman Fourage","url":"http://www.veldman-fourage.nl/","telephone":"+31621481474","email":"info@veldman-fourage.nl","address":{"@type":"PostalAddress","streetAddress":"Engsestraat 32","postalCode":"6921 PR","addressLocality":"Duiven","addressCountry":"NL"},"areaServed":{"@type":"Country","name":"Nederland"},"sameAs":["https://nl-nl.facebook.com/VeldmanFourage/"]}
def pagina(bestand,titel,oms,inhoud,ld=False):
    nav="".join(f'<li><a href="{h}"{" aria-current=page" if h==bestand else ""}>{t}</a></li>' for h,t in NAV)
    s=f'<script type="application/ld+json">{json.dumps(LD,ensure_ascii=False)}</script>' if ld else ''
    open(bestand,"w").write(f'''<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{oms}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{oms}">
<meta property="og:locale" content="nl_NL">
<link rel="preload" href="fonts/sofia-sans-condensed-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="icoon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
{s}
</head>
<body>
<a class="skip" href="#inhoud">Naar de inhoud</a>
<div class="concept"><p class="in">Ontwerpvoorstel. Dit is niet de officiële website van Veldman Fourage.</p></div>
<header class="kop"><div class="in">
<a class="merk" href="index.html">Veldman Fourage</a>
<nav aria-label="Producten"><ul>{nav}</ul></nav>
<a class="bel" href="tel:+31621481474">06 21 48 14 74</a>
</div></header>
<main id="inhoud">
{inhoud}
</main>
<footer><div class="in">
<div><a class="merk" href="index.html">Veldman Fourage</a><p>Engsestraat 32<br>6921 PR Duiven</p></div>
<ul>{nav}<li><a href="index.html#prijs">Prijs aanvragen</a></li></ul>
<ul><li><a href="{CATALOGUS}">Catalogus in WhatsApp</a></li><li>KvK 09194467</li><li>Btw NL161976207B01</li><li><a href="http://www.veldman-fourage.nl/algemene-voorwaarden/">Algemene voorwaarden</a></li><li><a href="https://nl-nl.facebook.com/VeldmanFourage/">Veldman Fourage op Facebook</a></li></ul>
</div></footer>
</body>
</html>
''')

pagina("index.html","Fouragehandel in Duiven: hooi, stro en foliebalen | Veldman","Fouragehandel in Gelderland met hooi, stro en foliebalen voor paarden en vee. Ook houtbriketten en houtpellets, af te halen in Duiven.",f'''
<section class="hero">
<figure>{foto("voor2goed-1","Wagens vol hooibalen op een veld onder een blauwe lucht",lcp=True)}</figure>
<div class="in">
<h1>Hooi, stro en<br>foliebalen uit Duiven</h1>
<div class="onder"><p>Fouragehandel met grote balen voor paarden, koeien, geiten en schapen.</p>
<div class="acties"><a class="knop" href="#prijs">Vraag een prijs</a><a href="{wa()}">Of stuur een WhatsApp</a></div></div>
</div>
</section>

<section class="sectie"><div class="in">
<h2>Voor de stal en voor de kachel</h2>
<div class="waren">
<a class="waar w12" href="foliebalen.html">{foto("balenGoed-1","Vrachtwagen met aanhanger vol lichtgroene foliebalen")}<div><h3>Foliebalen</h3><p>Rond en vierkant, geseald. Van eigen grond voor de buurt, als groothandel door heel Nederland.</p><span>Bekijk foliebalen</span></div></a>
<a class="waar w6" href="hooi.html">{foto("IMG_20190625_185608Goed-1","Wagen met hooibalen achter een rode trekker","(max-width:42rem) 100vw, 50vw")}<div><h3>Hooi</h3><p>Weidehooi, graszaadhooi, prairiehooi en ronde balen met een late maaidatum.</p><span>Bekijk de soorten hooi</span></div></a>
<a class="waar w6" href="stro.html">{foto("20140519_202725goed-1","Drie hoog geladen wagens met balen bij avondlicht","(max-width:42rem) 100vw, 50vw")}<div><h3>Stro</h3><p>Tarwe, gerst, haver en rogge, vooral uit Frankrijk. Ook Spaans gehakseld stro.</p><span>Bekijk de soorten stro</span></div></a>
<a class="waar w6" href="houtbriketten.html">{eigen("nestro-briketten-loods","Pallets met ronde houtbriketten in de loods")}<div><h3>Houtbriketten</h3><p>RUF van zacht hout of Nestro van eikenhout. Per zak van 10 kg of per pallet.</p><span>Bekijk briketten en prijzen</span></div></a>
<a class="waar w6" href="houtpellets.html">{eigen("houtpellets-loods","Pallets met zakken houtpellets, drie hoog gestapeld")}<div><h3>Houtpellets</h3><p>Van 100% naaldhout. Per zak van 15 kg of per pallet van 70 zakken.</p><span>Bekijk pellets en prijzen</span></div></a>
</div>
</div></section>

<section class="band"><div class="in">
<h2>Hooi en stro alleen in grote balen</h2>
<table class="tabel">
<thead><tr><th scope="col">Product</th><th scope="col">Hoe het komt</th><th scope="col">Waar we leveren</th></tr></thead>
<tbody>
<tr><th scope="row">Foliebalen</th><td>Grote ronde en vierkante balen, geseald</td><td>Heel Nederland. Balen van eigen grond blijven in de buurt</td></tr>
<tr><th scope="row">Stro</th><td>Grote balen</td><td>Rechtstreeks van het land van herkomst naar u</td></tr>
<tr><th scope="row">Gehakseld stro</th><td>Uitsluitend per volle vracht</td><td>Heel Nederland</td></tr>
</tbody></table>
</div></section>

<section class="sectie"><div class="in verhaal">
<figure>{foto("20140515_185233goed-1","Trekker maait gras bij laagstaande zon","(max-width:60rem) 100vw, 56vw")}</figure>
<div><h2>Al zeker 180 jaar boer op deze plek</h2>
<p>Onze voorouders hadden hier al een landbouwbedrijf. Mijn vader molk koeien, en dat heb ik zelf ook jaren gedaan.</p>
<p>Door uitbreidingsplannen van de gemeente zijn we overgestapt op het winnen en verkopen van voer. Ik weet dus wat er speelt op een melkveebedrijf. Ook veel maneges halen hier hun voer en stro.</p></div>
</div></section>

<section class="sectie" id="prijs"><div class="in aanvraag">
<div><h2>Vraag een prijs</h2><p>Vul in wat u zoekt. WhatsApp of uw e-mail opent met een ingevuld bericht, dat u zelf verstuurt.</p>
<form id="aanvraag" action="mailto:info@veldman-fourage.nl" method="post" enctype="text/plain">
<div><label for="product">Product</label><select id="product" name="Product"><option>Foliebalen</option><option>Hooi</option><option>Stro</option><option>Gehakseld stro</option><option>Houtbriketten</option><option>Houtpellets</option></select></div>
<div><label for="hoeveel">Hoeveel ongeveer?</label><input id="hoeveel" name="Hoeveelheid" placeholder="20 balen, een pallet, een vracht" required></div>
<div><label for="plaats">Plaats van levering</label><input id="plaats" name="Plaats" autocomplete="address-level2" required></div>
<div><label for="dieren">Voor welke dieren?</label><input id="dieren" name="Dieren" placeholder="Paarden"></div>
<div class="vol"><label for="vraag">Verder nog iets?</label><textarea id="vraag" name="Opmerking"></textarea></div>
<div class="vol"><div class="acties"><button class="knop" type="submit" value="whatsapp">Open WhatsApp</button><button class="knop tweede" type="submit" value="mail">Open de e-mail</button></div></div>
</form></div>
<div class="adres"><h3>Liever direct contact?</h3>
<a class="tel" href="tel:+31621481474">06 21 48 14 74</a>
<ul><li><a href="{wa()}">Stuur een WhatsApp</a></li><li><a href="{CATALOGUS}">Bekijk de catalogus in WhatsApp</a></li><li><a href="mailto:info@veldman-fourage.nl">info@veldman-fourage.nl</a></li></ul>
<address>HTJ Veldman<br>Engsestraat 32<br>6921 PR Duiven</address>
<h3 class="afhaal">Briketten en pellets afhalen</h3><p>Zaterdagochtend van 8.45 tot 12.30 uur, andere dagen op afspraak. In de zomertijd alleen op afspraak.</p>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Engsestraat+32+Duiven">Open de route in Google Maps</a></p></div>
</div></section>
<script>
document.getElementById("aanvraag").addEventListener("submit",function(e){{
  e.preventDefault();
  var r=[];new FormData(this).forEach(function(v,k){{if(v)r.push(k+": "+v)}});
  var t=r.join("\\n"),s="Prijsaanvraag "+this.product.value;
  location.href=e.submitter&&e.submitter.value==="mail"
    ?"mailto:info@veldman-fourage.nl?subject="+encodeURIComponent(s)+"&body="+encodeURIComponent(t)
    :"https://wa.me/31621481474?text="+encodeURIComponent(s+"\\n"+t);
}});
</script>''',ld=True)

def sub(bestand,titel,oms,h1,zin,f,kop,soorten,slot,duo=""):
    items="".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in soorten)
    pagina(bestand,titel,oms,f'''
<section class="hero sub"><figure>{foto(f[0],f[1],lcp=True)}</figure><div class="in"><h1>{h1}</h1>
<div class="onder"><p>{zin}</p><div class="acties"><a class="knop" href="index.html#prijs">Vraag een prijs</a><a href="{wa("Hallo, ik heb een vraag over "+bestand[:-5]+".")}">Of stuur een WhatsApp</a></div></div></div></section>
<section class="sectie"><div class="in"><h2>{kop}</h2><div class="soorten">{items}</div>{duo}</div></section>
<section class="band"><div class="in slot"><h2>{slot}</h2><a class="knop" href="index.html#prijs">Vraag een prijs</a></div></section>''')

sub("hooi.html","Hooi kopen voor paarden en vee, grote balen | Veldman Duiven","Weidehooi, graszaadhooi, Frans prairiehooi en ronde balen met uitgestelde maaidatum. Gesneden of ongesneden, van eigen land en uit het buitenland.",
"Hooi kopen in grote balen","Hooi voor paarden en vee, van eigen land en uit het buitenland.",("IMG_0694goed","Rij wagens vol hooibalen met een rode trekker"),"Vier soorten hooi",
[("Weidehooi","Hooi van grasland. Vraag wat er nu ligt en waar het vandaan komt."),("Prairiehooi","Komt uit Frankrijk."),("Graszaadhooi","Ook wel gedorst hooi, omdat het graszaad er al uit is. Uit Nederland, Frankrijk en Denemarken."),("Uitgestelde maaidatum","Ronde balen van gras dat pas vanaf 15 juni is gemaaid.")],
"Gesneden of ongesneden, u kiest",
f'<div class="duo"><figure>{eigen("hooi-dichtbij","Los hooi van dichtbij")}</figure><figure>{foto("20140516_160451Goed-1","Trekker schudt het gemaaide gras","(max-width:42rem) 100vw, 50vw")}</figure></div>')
sub("stro.html","Stro kopen in grote balen, ook gehakseld | Veldman Duiven","Tarwestro, gerstestro, haverstro en roggestro in grote balen, vooral uit Frankrijk. Spaans gehakseld stro per volle vracht door heel Nederland.",
"Stro kopen in grote balen","Geladen in het buitenland en rechtstreeks bij u afgeleverd.",("IMG_20190626_200644Goed-1","Twee trekkers voor wagens met grote balen"),"Vier soorten, en gehakseld",
[("Tarwestro en gerstestro","Grote balen. Het meeste stro dat we leveren komt uit Frankrijk."),("Haverstro en roggestro","Ook in grote balen. We laden daarnaast in Duitsland, Denemarken en Engeland."),("Spaans gehakseld stro","Alleen per volle vracht, geleverd door heel Nederland."),("Alleen grote strobalen","We laden uitsluitend grote balen. Kleine strobalen hebben we niet.")],
"Weten wat een vracht kost?")
sub("foliebalen.html","Foliebalen en kuilbalen, rond en vierkant | Veldman Duiven","Grote foliebalen of kuilbalen te koop, rond en vierkant. Van eigen grond voor klanten rond Duiven en als groothandel geleverd door heel Nederland.",
"Foliebalen, rond en vierkant","Van eigen grond voor de buurt, als groothandel door heel Nederland.",("IMG_20200821_101312goed-1","Erf met rijen ronde en vierkante foliebalen naast de schuur"),"Waar de balen vandaan komen",
[("Van eigen grond","We maken zelf foliebalen, ook wel kuilbalen genoemd. Die gaan naar klanten in de buurt van Duiven."),("Uit de groothandel","Grote ronde en vierkante balen, geseald. Die leveren we door heel Nederland."),("Voor welke dieren","Paarden, koeien, geiten en schapen. Zeg erbij waarvoor het is als u belt."),("Kleine balen","Die zijn er niet. Alle foliebalen zijn groot formaat.")],
"Zeg hoeveel balen u zoekt",
f'<div class="duo"><figure>{eigen("foliebalen-vierkant-erf","Vierkante foliebalen, vier hoog gestapeld op het erf")}</figure><figure>{eigen("foliebalen-rond-wagens","Wagens vol ronde foliebalen op het erf")}</figure></div>')
def hout(bestand,titel,oms,h1,zin,f,rijen,kop,soorten,duo=""):
    t="".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a,b,c,d in rijen)
    items="".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in soorten)
    pagina(bestand,titel,oms,f'''
<section class="hero sub loods"><figure>{eigen(f[0],f[1],lcp=True)}</figure><div class="in"><h1>{h1}</h1>
<div class="onder"><p>{zin}</p><div class="acties"><a class="knop" href="tel:+31621481474">Bel 06 21 48 14 74</a><a href="{wa("Hallo, ik heb een vraag over "+bestand[:-5]+".")}">Of stuur een WhatsApp</a></div></div></div></section>
<section class="band"><div class="in"><h2>Prijzen, afgehaald in Duiven</h2>
<table class="tabel"><thead><tr><th scope="col">Soort</th><th scope="col">Hout</th><th scope="col">Per zak</th><th scope="col">Volle pallet</th></tr></thead><tbody>{t}</tbody></table>
<p class="uitleg">Prijzen van december 2026. Bel even voor de prijs van vandaag.</p></div></section>
<section class="sectie"><div class="in"><h2>{kop}</h2><div class="soorten">{items}</div>{duo}</div></section>
<section class="band"><div class="in slot"><div><h2>Afhalen op zaterdagochtend</h2><p>Van 8.45 tot 12.30 uur aan de Engsestraat 32 in Duiven. Andere dagen op afspraak. In de zomertijd alleen op afspraak.</p></div><a class="knop" href="tel:+31621481474">Bel voor een afspraak</a></div></section>''')

hout("houtbriketten.html","RUF en Nestro houtbriketten kopen | Veldman Duiven","RUF briketten van zacht hout en Nestro briketten van eikenhout, voor kachel en open haard. Per zak van 10 kg of per volle pallet van 960 kg, af te halen in Duiven.",
"Houtbriketten kopen per zak of pallet","RUF en Nestro briketten, op voorraad in de loods in Duiven.",("nestro-briketten-loods","Pallets met ronde houtbriketten in de loods"),
[("RUF briketten","Dennen en grenen","10 kg voor € 6,95","Ca. 960 kg voor € 460"),("Nestro briketten","Eikenhout zaagsel","10 kg voor € 6,20","960 kg, 96 zakken, voor € 460")],
"Welke briket past bij u?",[("RUF voor snelle warmte","Rechthoekige briketten van zacht hout. Ze geven snel warmte en laten weinig as achter. 5,2 kWh per kilo."),("Nestro voor lang branden","Ronde briketten van eikenhout, voor de kachel en de open haard. 0,3% as en 5,2 tot 5,6% vocht."),("Zo stookt u ze","Leg eerst een blokje hout in de kachel. Brandt dat goed, dan legt u de briketten erop."),("Per pallet meenemen","Wij laden de pallet met de heftruck. Betalen kan met pin.")],
f'<div class="duo"><figure>{eigen("ruf-briketten-pallet","Heftruck met een pallet RUF briketten voor de loods")}</figure><figure>{eigen("ruf-briketten-dichtbij","RUF briketten van dichtbij, met de naam in het hout geperst")}</figure></div>')
hout("houtpellets.html","Houtpellets kopen in Duiven, per zak of pallet | Veldman Fourage","Pellets kopen voor uw pelletkachel: 100% naaldhout in zakken van 15 kg. Per zak of per volle pallet van 70 zakken, 1050 kg. Af te halen in Duiven.",
"Houtpellets kopen per zak of pallet","Zakken van 15 kg, van 100% naaldhout.",("houtpellets-loods","Pallets met zakken houtpellets, drie hoog gestapeld"),
[("The Powerful Grizzly","100% naaldhout","15 kg voor € 8,50","1050 kg voor € 550"),("Excellent","100% naaldhout, ENplus A1","15 kg voor € 8,50","1050 kg voor € 550")],
"Goed om te weten",[("70 zakken op een pallet","Samen 1050 kg. Let daar op als u prijzen vergelijkt, want veel pallets hebben 65 zakken."),("The Powerful Grizzly","Pellets van 6 mm dik. Meer dan 5 kWh per kilo en minder dan 6,4% vocht."),("Excellent","Voor pelletkachels. Zonder hardhout of schors."),("Per pallet meenemen","Wij laden de pallet met de heftruck.")])
open("icoon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="5" fill="#a3cfb1"/><path d="M7 8h5l4 12 4-12h5l-7 17h-4z" fill="#b3261e"/></svg>')
