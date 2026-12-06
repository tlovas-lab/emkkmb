"""Az emkkmb statikus oldal generátora.
Közös fejléc/lábléc + oldaltartalmak -> ../emkkmb/<útvonal>/index.html
Futtatás: python3 build.py
"""
import os, random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

NAV = [
    ("", "Kezdőlap"),
    ("tajekoztatok/", "Tájékoztatók"),
    ("tanacsadas/", "Tanácsadó eszközök"),
    ("kepzok-kepzese/", "Képzők képzése"),
    ("felmeresek/", "Felmérések"),
    ("bizottsag/", "A Bizottság"),
]

def rel(depth, target):
    pre = "../" * depth
    return (pre + target) if (pre + target) else "./"

def header(path, depth, title, desc):
    nav = "".join(
        f'<a href="{rel(depth, p) or "./"}"{" aria-current=page" if p == path else ""}>{n}</a>'
        for p, n in NAV)
    return f"""<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="{rel(depth,'assets/site.css')}">
<link rel="icon" href="{rel(depth,'assets/favicon.svg')}" type="image/svg+xml">
</head>
<body>
<header class="site-top"><div class="wrap">
  <a class="brand" href="{rel(depth,'') or './'}"><span class="mark">ÉMK KMB</span><span class="full">Képzésfejlesztési és Minőségbiztosítási Bizottság</span></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="mainnav">Menü</button>
  <nav class="main" id="mainnav" aria-label="Fő menü">{nav}</nav>
</div></header>
<div class="testbar"><div class="wrap">Tesztüzem: a felület fejlesztés alatt áll, a tartalmak folyamatosan bővülnek. A hivatalos dokumentumok a <a href="https://epito.bme.hu">kari honlapon</a> érhetők el.</div></div>
"""

FOOT = """<footer class="site-foot"><div class="wrap">
  <div><b>BME Építőmérnöki Kar<br>Képzésfejlesztési és Minőségbiztosítási Bizottság</b><br>Tájékoztató és tanácsadó felület</div>
  <div>A határozatok, szabályzatok és hivatalos dokumentumok helye a kari honlap. Az itt közölt eszközök döntéstámogatást szolgálnak, a tanulmányi ügyekben a hatályos szabályzatok és a Tanulmányi Rendszer az irányadók.</div>
  <div>Az oldal nem használ sütiket és nem követi a látogatókat. A tanácsadó eszközök a beírt adatokat a böngészőben dolgozzák fel, szerverre nem küldik.</div>
</div></footer>
<script>{const b=document.querySelector('.menu-btn'),n=document.getElementById('mainnav');if(b)b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});}</script>
</body>
</html>
"""

def pagehead(depth, title, lead, crumb=None):
    c = ""
    if crumb:
        c = '<div class="crumb">' + " / ".join(
            f'<a href="{rel(depth,p) or "./"}">{n}</a>' for p, n in crumb) + "</div>"
    return f"""<section class="pagehead"><div class="wrap">{c}<h1>{title}</h1><p class="lead">{lead}</p></div></section>"""

def write(path, html):
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

# ---------- kezdőlap ábra: tantervi háló ----------
def network_svg():
    random.seed(7)
    W, H = 560, 380
    cols = [70, 165, 260, 355]
    rows = [5, 6, 6, 5]
    nodes = []
    for ci, (x, n) in enumerate(zip(cols, rows)):
        gap = (H - 80) / (n - 1)
        nodes.append([(x, 40 + i * gap) for i in range(n)])
    specs = [(485, 40 + i * 60) for i in range(6)]
    lines = []
    for ci in range(3):
        for (x1, y1) in nodes[ci]:
            for (x2, y2) in random.sample(nodes[ci + 1], 2):
                lines.append(f'<path d="M{x1},{y1:.0f} C{x1+45},{y1:.0f} {x2-45},{y2:.0f} {x2},{y2:.0f}" class="ln"/>')
    for (x1, y1) in nodes[3]:
        for (x2, y2) in random.sample(specs, 2):
            lines.append(f'<path d="M{x1},{y1:.0f} C{x1+60},{y1:.0f} {x2-60},{y2:.0f} {x2},{y2:.0f}" class="ln sp"/>')
    dots = []
    for ci, col in enumerate(nodes):
        for (x, y) in col:
            dots.append(f'<circle cx="{x}" cy="{y:.0f}" r="9" class="nd"/>')
    for (x, y) in specs:
        dots.append(f'<circle cx="{x}" cy="{y}" r="15" class="sp-nd"/>')
    labels = "".join(f'<text x="{x}" y="{H-6}" class="lb">{i+1}. félév</text>' for i, x in enumerate(cols))
    labels += f'<text x="485" y="{H-6}" class="lb">specializáció</text>'
    return f"""<svg viewBox="0 0 {W} {H}" role="img" aria-label="Tantervi háló: a négy félév tárgyai a hat specializáció felé vezetnek">
<style>.ln{{fill:none;stroke:rgba(255,255,255,.28);stroke-width:1.4}}.ln.sp{{stroke:rgba(255,255,255,.5)}}
.nd{{fill:#fff;opacity:.9}}.sp-nd{{fill:#f3c9d4;stroke:#fff;stroke-width:3}}.lb{{fill:rgba(255,255,255,.8);font:13px var(--sans);text-anchor:middle}}</style>
{''.join(lines)}{''.join(dots)}{labels}</svg>"""

# ---------- KEZDŐLAP ----------
home = header("", 0, "ÉMK KMB – tájékoztató és tanácsadó felület",
              "A BME Építőmérnöki Kar Képzésfejlesztési és Minőségbiztosítási Bizottságának tájékoztató és tanácsadó felülete.") + f"""
<style>
.hero{{background:#8e1b3a;color:#fff}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:center;padding-top:clamp(32px,5vw,64px);padding-bottom:clamp(32px,5vw,64px)}}
.hero h1{{color:#fff;font-size:clamp(32px,4.8vw,50px);line-height:1.08}}
.hero p{{font-size:18px;opacity:.94}}
.hero .cta{{display:flex;gap:12px;flex-wrap:wrap;margin-top:8px}}
.hero .cta a{{display:inline-flex;align-items:center;min-height:46px;padding:0 18px;border-radius:10px;font-weight:600;text-decoration:none}}
.cta .pri{{background:#fff;color:#8e1b3a}}.cta .sec{{color:#fff;border:1px solid rgba(255,255,255,.6)}}
.hero svg{{width:100%;height:auto;display:block}}
@media(max-width:820px){{.hero .wrap{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<section class="hero"><div class="wrap">
  <div>
    <h1>Képzésfejlesztés, ami a hallgatóig és az oktatóig ér</h1>
    <p>A Bizottság itt közli tájékoztatóit, itt teszi elérhetővé hallgatói és oktatói tanácsadó eszközeit, és itt osztja meg a képzésfejlesztési felmérések összesített eredményeit.</p>
    <div class="cta"><a class="pri" href="tanacsadas/hallgatoi/">Hallgatói tanácsadó kipróbálása</a><a class="sec" href="tajekoztatok/">Tájékoztatók</a></div>
  </div>
  <div>{network_svg()}</div>
</div></section>
<main class="wrap">
<section class="band">
  <h2>Aktuális</h2>
  <div class="grid">
    <a class="card" href="tanacsadas/hallgatoi/"><span class="status beta">Tesztelés alatt</span><h3>Hallgatói haladás- és tanácsadó</h3><p>Erősség- és feladattípus-profil, kritikussá válható tárgyak, specializáció-ajánlás az építőmérnöki BSc 2025-ös képzési programja alapján.</p><span class="go">Megnyitás →</span></a>
    <a class="card" href="tajekoztatok/#mi-az-oktatasban"><span class="status live">Tájékoztató</span><h3>Mesterséges intelligencia az oktatásban</h3><p>Hallgatói és oktatói tudnivalók az MI-használat négy jelöléséről, a jelölés és az adatvédelem szabályairól.</p><span class="go">Részletek →</span></a>
    <a class="card" href="tajekoztatok/#kepzesfelulvizsgalat"><span class="status live">Tájékoztató</span><h3>Képzések felülvizsgálata 2026</h3><p>Mit vizsgál a felülvizsgálat, milyen mutatókra és adatforrásokra épül, és hogyan születnek a döntési javaslatok.</p><span class="go">Részletek →</span></a>
    <a class="card" href="kepzok-kepzese/"><span class="status">Előkészítés alatt</span><h3>Képzők képzése</h3><p>Anonim oktatói felmérések és azok összesített eredményei a módszertani fejlesztés támogatására.</p><span class="go">A programról →</span></a>
  </div>
</section>
<section class="band two">
  <div>
    <h2>Mire való ez a felület?</h2>
    <p>A kari honlap KMB-aloldala a hivatalos dokumentumok helye: határozatok, jelentések, szabályozók. Ez a felület ezt egészíti ki. Közérthető tájékoztatókat, kipróbálható tanácsadó eszközöket és a felmérések eredményeit gyűjti egy helyre, hallgatóknak és oktatóknak.</p>
    <p>Az eszközök átlátható, szabályalapú logikával működnek: minden javaslat mellett ott az indoklás, és a módszertan nyilvános.</p>
  </div>
  <div class="note"><p><b>Visszajelzést várunk.</b> A tanácsadó eszközök tesztüzemben működnek. Ha hibát találsz, vagy egy javaslat nem tűnik megalapozottnak, jelezd a Bizottságnak – a súlyokat és szabályokat oktatói és hallgatói visszajelzések alapján finomítjuk.</p></div>
</section>
</main>
""" + FOOT
write("", home)

# ---------- TÁJÉKOZTATÓK ----------
taj = header("tajekoztatok/", 1, "Tájékoztatók – ÉMK KMB", "A KMB közérthető tájékoztatói hallgatóknak és oktatóknak.") + pagehead(1,
  "Tájékoztatók", "Közérthető összefoglalók a Bizottság munkájához kapcsolódó szabályokról és folyamatokról. Eltérés esetén mindig a hivatalos dokumentum az irányadó.") + """
<main class="wrap">
<section class="band" id="mi-az-oktatasban">
  <h2>Mesterséges intelligencia az oktatásban</h2>
  <p>A BME rektori irányelve az MI-használatot tantárgyanként, feladattípusonként szabályozza. A megengedett szintet a tantárgykövetelmény rögzíti, a kurzusleírás és a feladatkiírás pontosíthatja. Négy jelölés létezik:</p>
  <div class="levels">
    <div class="lv0"><b>MI nem használható</b>A feladatban MI-eszköz nem használható.</div>
    <div class="lv1"><b>Támogató</b>Ötletelés, magyarázat, vázlat, visszajelzés; a tartalom a hallgatóé.</div>
    <div class="lv2"><b>Alkotó</b>MI-vel készült tartalmi részek is lehetnek, ellenőrizve.</div>
    <div class="lv3"><b>Előírt</b>Az MI-használat a feladat része; díjmentes vagy egyetemi eszközzel is teljesíthető.</div>
  </div>
  <div class="two">
    <div>
      <h3>Hallgatóknak</h3>
      <ul class="list">
        <li>A Támogató, Alkotó és Előírt használatot jelölni kell; helyesírás-, stílus- és formázásjavításhoz nem.</li>
        <li>A megengedett szint túllépése meg nem engedett segédeszköz használatának számít (TVSZ 137. §).</li>
        <li>Személyes adatot, nem nyilvános zh- és vizsgafeladatot, védett ipari vagy kutatási adatot nem szabad nyilvános MI-eszközbe bevinni.</li>
        <li>A leadott munkáért a hallgató felel; az oktató szóbeli tisztázást kérhet.</li>
      </ul>
    </div>
    <div>
      <h3>Oktatóknak</h3>
      <ul class="list">
        <li>Az MI-szint rögzítése minden tantárgynál javasolt, és kötelező, ha eltér az alapértelmezéstől vagy értékelt feladatnál MI használható.</li>
        <li>Félév közben csak a hallgatóra kedvező irányban módosítható.</li>
        <li>MI-detektor eredménye önmagában nem alapozhat meg szabálytalanságot.</li>
        <li>Fizetős eszköz nem írható elő; az akadálymentesítési célú használat nem számít túllépésnek.</li>
      </ul>
    </div>
  </div>
  <!-- TODO: a hallgatói és oktatói infografika PDF-je ide tölthető fel: assets/docs/... -->
  <p class="muted small">Forrás: a BME „MI használati irányelvek az oktatásban” rektori irányelv kivonata (2026. november). A teljes szöveg a kari és egyetemi honlapon érhető el.</p>
</section>
<section class="band" id="kepzesfelulvizsgalat">
  <h2>Képzések felülvizsgálata 2026</h2>
  <div class="two">
    <div>
      <p>A felülvizsgálat minden képzésnél ugyanabban a szerkezetben készül, hogy a karok és szakok eredményei összevethetők legyenek. A jelentések célokat fogalmaznak meg, ezekhez mérhető mutatókat (KPI) rendelnek bázis- és célértékkel, majd elemzések alapján megállapításokat és döntési opciókat adnak.</p>
      <ul class="list">
        <li><b>Mutatók</b> – például ütemes kreditelőrehaladás, korai lemorzsolódás, hallgatói leterheltség, kritikus tárgyak száma, ajánlási hajlandóság (NPS).</li>
        <li><b>Adatforrások</b> – Neptun- és eredményességi adatok, OMHV, gólya-, hallgatói és alumni-felmérések.</li>
        <li><b>Elemzések</b> – trendek, szegmentáció, benchmark, kritikus tárgyak és tanulmányi utak.</li>
        <li><b>Döntési opciók</b> – várható hatással, erőforrásigénnyel, ütemezéssel és kockázatkezeléssel.</li>
      </ul>
    </div>
    <div class="note"><p>A kar képzéseinek felülvizsgálati jelentései és a kapcsolódó határozatok a kari honlap KMB-aloldalán jelennek meg. Itt a folyamat közérthető összefoglalója és – a jelentések elfogadása után – a hallgatók és oktatók számára fontos megállapítások kerülnek közlésre.</p></div>
  </div>
</section>
</main>
""" + FOOT
write("tajekoztatok", taj)

# ---------- TANÁCSADÓ ESZKÖZÖK ----------
tan = header("tanacsadas/", 1, "Tanácsadó eszközök – ÉMK KMB", "Hallgatói és oktatói tanácsadó eszközök.") + pagehead(1,
  "Tanácsadó eszközök", "Önkiszolgáló, átlátható logikájú eszközök hallgatóknak és oktatóknak. Tanácsot adnak, nem döntenek helyetted – és nem küldenek adatot szerverre.") + """
<main class="wrap">
<section class="band">
  <h2>Hallgatóknak</h2>
  <div class="grid">
    <a class="card" href="hallgatoi/"><span class="status beta">Tesztelés alatt</span><h3>Haladás- és specializációs tanácsadó</h3><p>Építőmérnöki BSc, 1–4. félév. Add meg a jegyeidet, és megkapod az erősségprofilodat, a kritikussá válható tárgyakat és a hat specializáció indokolt rangsorát.</p><span class="go">Megnyitás →</span></a>
    <div class="card"><span class="status">Tervezett</span><h3>Mesterképzési irányválasztó</h3><p>Az MSc-képzések és specializációk összevetése a BSc-ben kialakult erősségprofil alapján.</p></div>
  </div>
</section>
<section class="band">
  <h2>Oktatóknak</h2>
  <div class="grid">
    <div class="card"><span class="status">Tervezett</span><h3>MI-szint választó a tantárgyhoz</h3><p>Néhány kérdés alapján javaslat a tantárgykövetelményben rögzítendő MI-jelölésre, a hozzá illő értékelési formákkal.</p></div>
    <div class="card"><span class="status">Tervezett</span><h3>Kreditterhelés-ellenőrző</h3><p>A tantárgy óraszámai, feladatai és kreditértéke közötti összhang gyors önellenőrzése.</p></div>
  </div>
</section>
</main>
""" + FOOT
write("tanacsadas", tan)

# ---------- KÉPZŐK KÉPZÉSE ----------
kk = header("kepzok-kepzese/", 1, "Képzők képzése – ÉMK KMB", "A kari képzők képzése program.") + pagehead(1,
  "Képzők képzése", "Oktatásmódszertani fejlesztés a kar oktatóinak – az oktatók tapasztalataira és igényeire építve.") + """
<main class="wrap">
<section class="band two">
  <div>
    <h2>A program</h2>
    <p>A program célja, hogy az oktatók a saját tárgyaikhoz igazított módszertani támogatást kapjanak: aktív tanulási formák, értékelés és visszajelzés, MI a tanításban, hallgatói terhelés tervezése.</p>
    <p>A tematikát a résztvevők igényei alakítják. Ezeket rövid, anonim felmérésekkel gyűjtjük, az összesített eredményeket pedig itt tesszük közzé.</p>
    <!-- TODO: alkalmak, időpontok, jelentkezés -->
  </div>
  <div class="note"><p><b>Előkészítés alatt.</b> Az első igényfelmérés és az alkalmak időpontjai hamarosan itt jelennek meg.</p></div>
</section>
<section class="band">
  <h2>Felmérések a programhoz</h2>
  <p>A program felmérései és azok eredményei a <a href="../felmeresek/">Felmérések</a> oldalon érhetők el. Az anonimitás szabályai mindegyikre érvényesek.</p>
</section>
</main>
""" + FOOT
write("kepzok-kepzese", kk)

# ---------- FELMÉRÉSEK ----------
fel = header("felmeresek/", 1, "Felmérések – ÉMK KMB", "Anonim felmérések és összesített eredményeik.") + pagehead(1,
  "Felmérések és eredmények", "Anonim felmérések a képzésfejlesztéshez, és azok összesített eredményei – mindenki számára visszakereshetően.") + """
<main class="wrap">
<section class="band">
  <h2>Futó felmérések</h2>
  <div class="grid">
    <div class="card"><span class="status">Hamarosan</span><h3>Képzők képzése – igényfelmérés</h3><p>Milyen oktatásmódszertani témák és formák segítenék a munkádat? Kb. 5 perc, anonim.</p></div>
  </div>
</section>
<section class="band">
  <h2>Eredmények</h2>
  <p class="muted">Az első felmérés lezárása után itt jelennek meg az összesített eredmények.</p>
</section>
<section class="band two">
  <div>
    <h2>Így védjük az anonimitást</h2>
    <ul class="list">
      <li>Nem kérünk nevet, Neptun-kódot vagy e-mail-címet, és nem tároljuk az IP-címet.</li>
      <li>Eredményt csak összesítve közlünk, és csak olyan csoportra, amelyben legalább öt válasz érkezett.</li>
      <li>Szöveges válaszokból csak olyat idézünk, amelyből a válaszadó nem azonosítható.</li>
      <li>Minden felmérésnél jelezzük az adatkezelés célját, idejét és felelősét.</li>
    </ul>
  </div>
  <div class="note"><p>Kérdésed van egy felmérés adatkezelésével kapcsolatban? Fordulj a Bizottsághoz.</p></div>
</section>
</main>
""" + FOOT
write("felmeresek", fel)

# ---------- A BIZOTTSÁG ----------
biz = header("bizottsag/", 1, "A Bizottság – ÉMK KMB", "A Képzésfejlesztési és Minőségbiztosítási Bizottság.") + pagehead(1,
  "A Bizottság", "A BME Építőmérnöki Kar Képzésfejlesztési és Minőségbiztosítási Bizottsága.") + """
<main class="wrap">
<section class="band two">
  <div>
    <h2>Feladatkör</h2>
    <ul class="list">
      <li>A kar képzéseinek fejlesztése és a tantervek gondozása.</li>
      <li>A képzések minőségbiztosítása és rendszeres felülvizsgálata.</li>
      <li>Hallgatói és oktatói felmérések, elemzések előkészítése és értékelése.</li>
      <li>Tájékoztatás és tanácsadás hallgatóknak és oktatóknak.</li>
    </ul>
  </div>
  <div>
    <h2>Elnök</h2>
    <p>Dr. Lovas Tamás<br><span class="muted">Fotogrammetria és Térinformatika Tanszék</span></p>
    <!-- TODO: tagok listája, titkár, kapcsolati e-mail -->
    <p class="muted small">A Bizottság tagjai és a hivatalos dokumentumok a kari honlap KMB-aloldalán érhetők el.</p>
  </div>
</section>
</main>
""" + FOOT
write("bizottsag", biz)

# ---------- 404 (abszolút hivatkozásokkal) ----------
import re
p404 = header("x", 0, "Az oldal nem található – ÉMK KMB", "") + pagehead(0, "Az oldal nem található", 'Lehet, hogy az oldal elköltözött. <a href="/">Vissza a kezdőlapra</a>.') + FOOT
p404 = re.sub(r'href="(?!https?:|/|#)\.?/?', 'href="/', p404)
with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(p404)
print("kész")
