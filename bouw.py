"""Bouwt de statische pagina's. Gebruik: python3 bouw.py"""
import json
B="www.veldman-fourage.nl/wp-content/uploads/2021/02/"
def foto(naam,alt,sizes="100vw",lcp=False):
    u=lambda w:f"https://images.weserv.nl/?url={B}{naam}-2048x1152.jpg&amp;w={w}&amp;output=webp&amp;q=78"
    extra='fetchpriority="high"' if lcp else 'loading="lazy"'
    return f'<img src="{u(1200)}" srcset="{u(700)} 700w, {u(1200)} 1200w, {u(2000)} 2000w" sizes="{sizes}" width="2048" height="1152" alt="{alt}" {extra} decoding="async">'
NAV=[("foliebalen.html","Foliebalen"),("hooi.html","Hooi"),("stro.html","Stro")]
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
<ul><li>KvK 09194467</li><li>Btw NL161976207B01</li><li><a href="http://www.veldman-fourage.nl/algemene-voorwaarden/">Algemene voorwaarden</a></li><li><a href="https://nl-nl.facebook.com/VeldmanFourage/">Veldman Fourage op Facebook</a></li></ul>
</div></footer>
</body>
</html>
''')

pagina("index.html","Hooi, stro en foliebalen kopen | Veldman Fourage Duiven","Hooi, stro en foliebalen in grote balen voor paarden, koeien, geiten en schapen. Van eigen land in Duiven en uit het buitenland. Bel voor een prijs.",f'''
<section class="hero">
<div class="in">
<h1>Hooi, stro en foliebalen uit Duiven</h1>
<div class="onder"><p>Grote balen voor paarden, koeien, geiten en schapen.</p>
<div class="acties"><a class="knop" href="#prijs">Vraag een prijs</a><a href="tel:+31621481474">Of bel 06 21 48 14 74</a></div></div>
</div>
<figure>{foto("balenGoed-1","Vrachtwagen met aanhanger vol lichtgroene foliebalen op het erf",lcp=True)}</figure>
</section>

<section class="sectie"><div class="in">
<h2>Wat er op de wagen ligt</h2>
<div class="stapel">
<div class="baal tekst folie b5"><div><h3>Foliebalen</h3><p>Rond en vierkant, geseald. Van eigen grond voor klanten in de buurt, en als groothandel door heel Nederland.</p></div><a href="foliebalen.html">Bekijk foliebalen</a></div>
<div class="baal foto b7">{foto("voor1","Trekker laadt vierkante foliebalen op een wagen","(max-width:42rem) 100vw, 58vw")}</div>
<div class="baal foto b4">{foto("IMG_20190625_185608Goed-1","Wagen met hooibalen achter een rode trekker","(max-width:42rem) 100vw, 34vw")}</div>
<div class="baal tekst hooi b8"><div><h3>Hooi</h3><p>Weidehooi, prairiehooi, gedorst hooi en ronde balen met een late maaidatum. Gesneden of ongesneden, wat u wilt.</p></div><a href="hooi.html">Bekijk de soorten hooi</a></div>
<div class="baal tekst strogeel b7"><div><h3>Stro</h3><p>Tarwe, gerst, haver en rogge in grote balen, vooral uit Frankrijk. Spaans gehakseld stro per volle vracht.</p></div><a href="stro.html">Bekijk de soorten stro</a></div>
<div class="baal tekst gras b5"><div><h3>Grasbrokken</h3><p>In big bags van 1000 kg en zakken van 15 kg. Per volle vracht, via wederverkopers.</p></div><a href="#prijs">Vraag naar grasbrokken</a></div>
</div>
</div></section>

<section class="band"><div class="in">
<h2>Alleen grote balen, geen kleine pakjes</h2>
<table class="tabel">
<thead><tr><th scope="col">Product</th><th scope="col">Hoe het komt</th><th scope="col">Waar we leveren</th></tr></thead>
<tbody>
<tr><th scope="row">Foliebalen</th><td>Grote ronde en vierkante balen, geseald</td><td>Heel Nederland. Balen van eigen grond blijven in de buurt</td></tr>
<tr><th scope="row">Stro</th><td>Grote balen</td><td>Rechtstreeks van het land van herkomst naar u</td></tr>
<tr><th scope="row">Gehakseld stro</th><td>Uitsluitend per volle vracht</td><td>Heel Nederland</td></tr>
<tr><th scope="row">Grasbrokken</th><td>Big bag of zak, per volle vracht</td><td>Via wederverkopers</td></tr>
</tbody></table>
</div></section>

<section class="sectie"><div class="in verhaal">
<figure>{foto("20140515_185233goed-1","Trekker maait gras bij laagstaande zon","(max-width:60rem) 100vw, 56vw")}</figure>
<div><h2>Al zeker 180 jaar boer op deze plek</h2>
<p>Onze voorouders hadden hier al een landbouwbedrijf. Mijn vader molk koeien, en dat heb ik zelf ook jaren gedaan.</p>
<p>Door uitbreidingsplannen van de gemeente zijn we overgestapt op het winnen en verkopen van voer. Ik weet dus wat er speelt op een melkveebedrijf. Ook veel maneges halen hier hun voer en stro.</p></div>
</div></section>

<section class="donker"><div class="in">
<div><h2>Geschikt voor melkveebedrijven</h2><p>Onze bedrijfsaansprakelijkheidsverzekering voldoet aan de voorwaarden van FrieslandCampina.</p></div>
<dl class="keur">
<div><dt>GMP+</dt><dd>Gecertificeerd</dd></div>
<div><dt>HACCP</dt><dd>Gecertificeerd</dd></div>
<div><dt>SecureFeed</dt><dd>Gecertificeerd</dd></div>
<div><dt>NZO</dt><dd>Op de witte lijst van de zuivelorganisatie</dd></div>
</dl>
</div></section>

<section class="sectie" id="prijs"><div class="in aanvraag">
<div><h2>Vraag een prijs</h2><p>Vul in wat u zoekt. Uw e-mailprogramma opent met een ingevuld bericht, dat u zelf verstuurt.</p>
<form id="aanvraag" action="mailto:info@veldman-fourage.nl" method="post" enctype="text/plain">
<div><label for="product">Product</label><select id="product" name="Product"><option>Foliebalen</option><option>Hooi</option><option>Stro</option><option>Gehakseld stro</option><option>Grasbrokken</option></select></div>
<div><label for="hoeveel">Hoeveel ongeveer?</label><input id="hoeveel" name="Hoeveelheid" placeholder="20 balen of een volle vracht" required></div>
<div><label for="plaats">Plaats van levering</label><input id="plaats" name="Plaats" autocomplete="address-level2" required></div>
<div><label for="dieren">Voor welke dieren?</label><input id="dieren" name="Dieren" placeholder="Paarden"></div>
<div class="vol"><label for="vraag">Verder nog iets?</label><textarea id="vraag" name="Opmerking"></textarea></div>
<div class="vol"><button class="knop" type="submit">Open de e-mail</button></div>
</form></div>
<div class="adres"><h3>Liever bellen?</h3>
<a class="tel" href="tel:+31621481474">06 21 48 14 74</a><br>
<a href="mailto:info@veldman-fourage.nl">info@veldman-fourage.nl</a>
<address>HTJ Veldman<br>Engsestraat 32<br>6921 PR Duiven</address>
<p><a href="https://www.google.com/maps/search/?api=1&amp;query=Engsestraat+32+Duiven">Open de route in Google Maps</a></p></div>
</div></section>
<script>
document.getElementById("aanvraag").addEventListener("submit",function(e){{
  e.preventDefault();
  var r=[];new FormData(this).forEach(function(v,k){{if(v)r.push(k+": "+v)}});
  location.href="mailto:info@veldman-fourage.nl?subject="+encodeURIComponent("Prijsaanvraag "+this.product.value)+"&body="+encodeURIComponent(r.join("\\n"));
}});
</script>''',ld=True)

def sub(bestand,titel,oms,h1,zin,f,kop,soorten,slot):
    items="".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a,b in soorten)
    pagina(bestand,titel,oms,f'''
<section class="hero sub"><div class="in"><h1>{h1}</h1>
<div class="onder"><p>{zin}</p><div class="acties"><a class="knop" href="index.html#prijs">Vraag een prijs</a><a href="tel:+31621481474">Of bel 06 21 48 14 74</a></div></div></div>
<figure>{foto(f[0],f[1],lcp=True)}</figure></section>
<section class="sectie"><div class="in"><h2>{kop}</h2><div class="soorten">{items}</div></div></section>
<section class="band"><div class="in slot"><h2>{slot}</h2><a class="knop" href="index.html#prijs">Vraag een prijs</a></div></section>''')

sub("hooi.html","Hooi kopen in grote balen | Veldman Fourage Duiven","Weidehooi, Frans prairiehooi, gedorst hooi en ronde balen met uitgestelde maaidatum. Gesneden of ongesneden, van eigen land en uit het buitenland.",
"Hooi in grote balen","Van eigen land in Duiven en uit de landen eromheen.",("voor2goed-1","Wagens vol hooibalen op een veld onder een blauwe lucht"),"Vier soorten hooi",
[("Weidehooi","Hooi van grasland. Vraag wat er nu ligt en waar het vandaan komt."),("Prairiehooi","Komt uit Frankrijk."),("Gedorst hooi","Uit Nederland, Frankrijk en Denemarken. Het graszaad is er al uit gedorst."),("Uitgestelde maaidatum","Ronde balen van gras dat pas vanaf 15 juni is gemaaid.")],
"Gesneden of ongesneden, u kiest")
sub("stro.html","Stro kopen in grote balen | Veldman Fourage Duiven","Tarwestro, gerstestro, haverstro en roggestro in grote balen, vooral uit Frankrijk. Spaans gehakseld stro per volle vracht door heel Nederland.",
"Stro in grote balen","Geladen in het buitenland en rechtstreeks bij u afgeleverd.",("IMG_20190626_200644Goed-1","Twee trekkers voor wagens met grote balen"),"Vier soorten, en gehakseld",
[("Tarwestro en gerstestro","Grote balen. Het meeste stro dat we leveren komt uit Frankrijk."),("Haverstro en roggestro","Ook in grote balen. We laden daarnaast in Duitsland, Denemarken en Engeland."),("Spaans gehakseld stro","Alleen per volle vracht, geleverd door heel Nederland."),("Kleine balen","Die hebben we niet. We laden uitsluitend grote balen.")],
"Weten wat een vracht kost?")
sub("foliebalen.html","Foliebalen kopen, rond en vierkant | Veldman Fourage Duiven","Grote gesealde foliebalen, rond en vierkant. Van eigen grond voor klanten rond Duiven en als groothandel geleverd door heel Nederland.",
"Foliebalen, rond en vierkant","Van eigen grond voor de buurt, als groothandel door heel Nederland.",("IMG_20200821_101312goed-1","Erf met rijen ronde en vierkante foliebalen naast de schuur"),"Waar de balen vandaan komen",
[("Van eigen grond","We maken zelf foliebalen. Die gaan naar klanten in de buurt van Duiven."),("Uit de groothandel","Grote ronde en vierkante balen, geseald. Die leveren we door heel Nederland."),("Voor welke dieren","Paarden, koeien, geiten en schapen. Zeg erbij waarvoor het is als u belt."),("Kleine balen","Die zijn er niet. Alle foliebalen zijn groot formaat.")],
"Zeg hoeveel balen u zoekt")
open("icoon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="5" fill="#a3cfb1"/><path d="M7 8h5l4 12 4-12h5l-7 17h-4z" fill="#b3261e"/></svg>')
