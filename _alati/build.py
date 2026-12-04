# Pravi HTML strane sajta (zajedničko zaglavlje i podnožje). Izlaz: obični statični HTML fajlovi u repozitorijumu.
import sys, os, re

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_V = "20261204g"
JS_V = "20261204g"

def svg(paths, size=18, sw="1.8", cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')

P = {
    "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "arrow_ur": '<path d="M7 17 17 7"/><path d="M8 7h9v9"/>',
    "arrow_l": '<path d="M19 12H5"/><path d="m11 18-6-6 6-6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "sliders": '<path d="M4 6h16"/><path d="M7 12h10"/><path d="M10 18h4"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    "list": '<rect x="4" y="5" width="5" height="5" rx="1.2"/><rect x="4" y="14" width="5" height="5" rx="1.2"/><path d="M12 7.5h8M12 16.5h8"/>',
    "medal": '<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
    "box": '<path d="M3 7h18v13H3z"/><path d="M8 7V4h8v3"/>',
    "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 8v5"/><path d="M12 16.5v.01"/>',
    "cart": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2.5 3h2.6l2.4 11.6a1.6 1.6 0 0 0 1.6 1.3h8.6a1.6 1.6 0 0 0 1.6-1.2L21 7H6"/>',
}

def ic(name, size=18, sw="1.8", cls=""):
    if name == "arrow" and not cls:
        cls = "i-arrow"
    return svg(P[name], size, sw, cls)

PHONE = "+382 67 725 776"
TEL = "tel:+38267725776"
MAIL = "info@supremeandpro.me"
MAPS = "https://maps.app.goo.gl/op6v86jpzHxA8kWA8"
FONTS = "https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap"

NAV = [
    ("index.html", "Početna"),
    ("proizvodi.html", "Proizvodi"),
    ("boja-po-uzorku.html", "Boja po uzorku"),
    ("o-nama.html", "O nama"),
    ("kontakt.html", "Kontakt"),
]


def head(title, meta, scripts):
    return f"""<!DOCTYPE html>
<html lang="sr-ME">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="geo.region" content="ME" />
    <meta name="geo.placename" content="Podgorica" />

    <title>{title}</title>

{meta}
    <meta name="author" content="Supreme &amp; Pro" />
    <meta name="theme-color" content="#ffffff" />

    <meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; form-action 'self'; base-uri 'self'; object-src 'none'" />
    <meta name="referrer" content="strict-origin-when-cross-origin" />
    <link rel="icon" href="favicon.ico" sizes="48x48" />
    <link rel="icon" href="icon-192.png" type="image/png" sizes="192x192" />
    <link rel="apple-touch-icon" href="apple-touch-icon.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="{FONTS}" rel="stylesheet" />
    <link rel="stylesheet" href="styles/main.css?v={CSS_V}" />
""" + "".join(f'    <script src="scripts/{s}?v={JS_V}" defer></script>\n' for s in scripts) + """  </head>
"""


def header(active):
    links = "\n".join(
        f'          <a class="menu__link" href="{href}"' + (' aria-current="page"' if href == active else "") + f">{label}</a>"
        for href, label in NAV
    )
    return f"""  <body>
    <a class="skip-link" href="#sadrzaj">Preskoči na sadržaj</a>

    <div class="topbar">
      <div class="container topbar__in">
        <span class="topbar__item">{ic("pin", 15)}<span>Dalmatinska 186, Tološi<span class="hide-sm">, Podgorica</span></span></span>
        <span class="topbar__item">{ic("clock", 15)}Pon – Sub, 08:00 – 16:00</span>
        <div class="topbar__right">
          <a class="topbar__item" href="{TEL}">{ic("phone", 15)}{PHONE}</a>
          <a class="topbar__item" href="mailto:{MAIL}">{ic("mail", 15)}{MAIL}</a>
        </div>
      </div>
    </div>

    <header class="header">
      <div class="container header__in">
        <a class="brand" href="index.html" aria-label="Supreme &amp; Pro, početna">
          <img src="images/Supreme&amp;Pro-logo.png" alt="Supreme &amp; Pro, auto boje i lakovi" width="196" height="33" />
        </a>
        <nav class="menu" id="glavni-meni" aria-label="Glavna navigacija">
{links}
          <div class="menu__extra">
            <a href="{TEL}">{PHONE}</a>
            <span>Pon – Sub, 08:00 – 16:00</span>
            <span>Dalmatinska 186, Tološi, Podgorica</span>
            <a class="btn btn--red btn--block" href="kontakt.html">Pošalji upit{ic("arrow")}</a>
          </div>
        </nav>
        <div class="header__actions">
          <a class="icon-btn" href="proizvodi.html#pretraga" aria-label="Pretraži katalog">{ic("search", 18, "2")}</a>
          <a class="icon-btn order-btn" href="porudzbina.html" data-order-link aria-label="Porudžbina" title="Porudžbina">{ic("cart", 20, "1.9")}<span class="order-btn__count" data-order-count hidden>0</span></a>
          <a class="btn btn--red btn--sm" href="kontakt.html">Pošalji upit</a>
          <button class="burger" type="button" aria-controls="glavni-meni" aria-expanded="false" aria-label="Otvori meni">
            <span></span><span></span>
          </button>
        </div>
      </div>
    </header>
"""


HOURS = [
    (1, "Ponedeljak", "08:00 – 16:00"),
    (2, "Utorak", "08:00 – 16:00"),
    (3, "Sreda", "08:00 – 16:00"),
    (4, "Četvrtak", "08:00 – 16:00"),
    (5, "Petak", "08:00 – 16:00"),
    (6, "Subota", "08:00 – 16:00"),
    (0, "Nedelja", None),
]

def hours_table():
    rows = "".join(
        f'<tr data-day="{d}"' + ('' if t else ' class="is-closed"') + f'><th scope="row">{name}</th><td>{t or "Ne radimo"}</td></tr>'
        for d, name, t in HOURS
    )
    return f'<table class="hours"><caption class="sr-only">Radno vreme po danima</caption><tbody>{rows}</tbody></table>'


def footer(show_info=True):
    return f"""
    <footer class="footer">
      <div class="container">
        <div class="footer__main">
          <div class="footer__brand">
            <img src="images/Supreme&amp;Pro-logo.png" alt="Supreme &amp; Pro" width="196" height="33" loading="lazy" />
            <p>Prodaja auto boja, lakova i pratećeg materijala. Pravljenje boja po uzorku za sve marke i modele vozila.</p>
          </div>
          <nav class="footer__col" aria-label="Podnožje">
            <h2 class="footer__title">Navigacija</h2>
            <a href="index.html">Početna</a>
            <a href="proizvodi.html">Katalog proizvoda</a>
            <a href="boja-po-uzorku.html">Boja po uzorku</a>
            <a href="o-nama.html">O nama</a>
            <a href="kontakt.html">Kontakt</a>
          </nav>
          <div class="footer__col">
            <h2 class="footer__title">Katalog</h2>
            <a href="proizvodi.html?kategorija=lak">Lakovi</a>
            <a href="proizvodi.html?kategorija=herter">Herteri</a>
            <a href="proizvodi.html?kategorija=prajmer,filer">Prajmeri i fileri</a>
            <a href="proizvodi.html?kategorija=brus%20papir">Brusni papir</a>
            <a href="proizvodi.html?kategorija=polir%20pasta">Polir paste</a>
            <a href="proizvodi.html?kategorija=alat,dodatna%20oprema">Alati i oprema</a>
          </div>
          <div class="footer__col">
            <h2 class="footer__title">Kontakt</h2>
            <span class="footer__text">Dalmatinska 186<br />Tološi, Podgorica</span>
            <a class="footer__strong" href="{TEL}">{PHONE}</a>
            <a class="footer__mail" href="mailto:{MAIL}">{MAIL}</a>
            <a class="footer__more" href="{MAPS}" target="_blank" rel="noopener">Otvori mapu{ic("arrow_ur", 14, "2")}</a>
          </div>
          <div class="footer__col">
            <h2 class="footer__title">Radno vreme</h2>
            <dl class="footer-hours">
              <div><dt>Ponedeljak – Subota</dt><dd>08:00 – 16:00</dd></div>
              <div class="is-closed"><dt>Nedelja</dt><dd>Ne radimo</dd></div>
            </dl>
          </div>
        </div>

        <div class="footer__bottom">
          <span>© <span data-year>2026</span> Supreme &amp; Pro. Sva prava zadržana.</span>
          <span>Auto boje i lakovi · Podgorica</span>
        </div>
      </div>
    </footer>
  </body>
</html>
"""

CHIPS = [
    ("#121315", "Crna perla"),
    ("#3b3e44", "Grafit"),
    ("#b7babf", "Srebrna"),
    ("#e9e5dc", "Biserno bela"),
    ("#1d3767", "Duboka plava"),
    ("#c9631e", "Narandžasta"),
    ("#a3141d", "Crvena metalik"),
]

def chips(indent="            "):
    rows = "\n".join(
        f'{indent}  <div class="chip" style="--c: {c}"><span class="chip__paint"></span><span class="chip__name">{n}</span></div>'
        for c, n in CHIPS
    )
    return f'{indent}<div class="chips">\n{rows}\n{indent}</div>'


MAP_ART = """<svg class="map-art" viewBox="0 0 400 280" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
                <rect width="400" height="280" fill="#eceef1" />
                <g fill="#e1e4e8">
                  <rect x="18" y="16" width="86" height="58" rx="8" />
                  <rect x="18" y="92" width="64" height="48" rx="8" />
                  <rect x="196" y="12" width="82" height="64" rx="8" />
                  <rect x="300" y="168" width="84" height="58" rx="8" />
                  <rect x="40" y="214" width="96" height="52" rx="8" />
                  <rect x="196" y="196" width="62" height="70" rx="8" />
                </g>
                <rect x="300" y="18" width="86" height="96" rx="12" fill="#dde6d9" />
                <g fill="none" stroke="#ffffff" stroke-linecap="round">
                  <path id="glavni-put" d="M-20 176 C 90 164 250 152 420 98" stroke-width="16" />
                  <path d="M150 -10 L 176 290" stroke-width="9" />
                  <path d="M-10 84 L 410 58" stroke-width="7" />
                  <path d="M286 -10 L 272 290" stroke-width="7" />
                  <path d="M-10 250 L 410 232" stroke-width="5" />
                </g>
                <text font-family="Manrope, Arial, sans-serif" font-size="9" font-weight="700" letter-spacing="1.5" fill="#8e949c">
                  <textPath href="#glavni-put" startOffset="62%">DALMATINSKA</textPath>
                </text>
              </svg>"""

def map_card():
    return f"""<a class="map-card" href="{MAPS}" target="_blank" rel="noopener" aria-label="Otvori lokaciju Supreme &amp; Pro u Google Maps">
            <span class="map-card__map">
              {MAP_ART}
              <span class="map-pulse"></span>
              <svg class="map-pin" width="44" height="44" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s-7.5-6.5-7.5-11.5a7.5 7.5 0 0 1 15 0C19.5 15.5 12 22 12 22z" fill="currentColor" /><circle cx="12" cy="10.5" r="2.8" fill="#ffffff" /></svg>
            </span>
            <span class="map-card__bar">
              <span><strong>Supreme &amp; Pro</strong><small>Dalmatinska 186, Tološi, Podgorica</small></span>
              <span class="map-card__open">Otvori u Google Maps{ic("arrow_ur", 16, "2")}</span>
            </span>
          </a>"""


def section_head(eyebrow, title, right="", h="h2", cls="title-lg", reveal=True):
    r = " data-reveal" if reveal else ""
    return f"""<div class="section-head"{r}>
            <div class="section-head__text">
              <p class="eyebrow">{eyebrow}</p>
              <{h} class="{cls}">{title}</{h}>
            </div>
            {right}
          </div>"""


def link_arrow(href, label):
    return f'<a class="link-arrow" href="{href}">{label}<span class="circle">{ic("arrow", 18)}</span></a>'


def checks(items):
    return "\n".join(f'              <li>{ic("check", 20, "2.2")}<span>{t}</span></li>' for t in items)


# ======================================================================
# POČETNA
# ======================================================================
BRANDS = [
    ("standox", "Standox"), ("ppg", "PPG Selemix"), ("nexa", "Nexa Autocolor"), ("nason", "Nason"),
    ("sprint", "ICR Sprint"), ("4cr", "4CR"), ("sagola", "Sagola"), ("rupes", "Rupes"), ("mirka", "Mirka"),
    ("3m", "3M"), ("farecla", "Farecla"), ("smirdex", "Smirdex"), ("crs", "CRS"), ("master", "Master"),
    ("fidea", "Fidea"), ("atlas", "Atlas"), ("ranal", "Ranal"),
]

def brand_strip(label, label_id):
    def items(dup):
        extra = ' tabindex="-1"' if dup else ''
        return "\n".join(
            f'              <li><a class="brand-name" href="proizvodi.html?proizvodjac={key}" data-brand-link="{key}"{extra}>{name}</a></li>'
            for key, name in BRANDS
        )
    return f"""<section class="brands" aria-labelledby="{label_id}">
        <div class="container brands__in">
          <h2 class="brands__label" id="{label_id}">{label}</h2>
          <div class="brands__marquee">
            <ul class="brands__track">
{items(False)}
            </ul>
            <ul class="brands__track" aria-hidden="true">
{items(True)}
            </ul>
          </div>
        </div>
      </section>"""


CATS = [
    ("lak", "Lakovi", "2K bezbojni lakovi za završni sloj i visok sjaj.", "images/proizvodi/400/h59-5l.webp"),
    ("herter", "Herteri", "Učvršćivači za akrilne i poliuretanske boje i lakove.", "images/proizvodi/400/sprint-hardener-2.5l.webp"),
    ("prajmer,filer", "Prajmeri i fileri", "Podloge i fileri za pripremu površine pre boje.", "images/proizvodi/400/sprint-f47.webp"),
    ("kit", "Kitovi", "Kitovi za popravke i izravnavanje površine.", "images/proizvodi/400/4cr-kit-2310.webp"),
    ("razredjivac,antisilikon", "Razređivači i antisilikoni", "Za razređivanje i odmašćivanje pre farbanja.", "images/proizvodi/400/sprint-razredjivac-1l.webp"),
    ("brus papir", "Brusni papir", "Abrazivi i brusni papir za pripremu površine.", "images/proizvodi/400/mirka-abralon.webp"),
    ("polir pasta", "Polir paste", "Paste za poliranje i završni sjaj.", "images/proizvodi/400/farecla-g3-extra-plus-1kg.webp"),
    ("alat,dodatna oprema", "Alati i oprema", "Pištolji, mašine i prateća oprema za lakirnice.", "images/proizvodi/400/sagola-4600.webp"),
]

def cat_tiles():
    out = []
    for key, name, desc, img in CATS:
        href = "proizvodi.html?kategorija=" + key.replace(" ", "%20")
        out.append(f"""            <li>
              <a class="cat-tile" href="{href}">
                <span class="cat-tile__text">
                  <span class="cat-tile__name">{name}</span>
                  <span class="cat-tile__count" data-count="{key}"></span>
                  <span class="cat-tile__go">Pogledaj{ic("arrow", 16)}</span>
                </span>
                <span class="cat-tile__img"><img src="{img}" alt="" loading="lazy" /></span>
              </a>
            </li>""")
    return "\n".join(out)


POINTS = [
    ("Poznati proizvođači", "Standox, PPG, Nexa Autocolor, Nason, ICR Sprint, Mirka, 3M i drugi."),
    ("Stručna pomoć", "Pomoći ćemo vam da izaberete pravi prajmer, boju, lak, herter i razređivač."),
    ("Boja po uzorku", "Pravimo boje za sve marke i modele vozila, po kodu ili po uzorku."),
    ("Maloprodaja i veleprodaja", "Prodajemo pojedincima, a za lakirnice i servise imamo posebne uslove."),
]

index_meta = """    <meta
      name="description"
      content="Boje i lakovi za auta u Podgorici: auto boje, lakovi, prajmeri, kitovi, brusni papir i sva oprema za farbanje auta. Pravljenje boja po uzorku. Supreme &amp; Pro, boje i lakovi Kico."
    />
    <meta
      name="keywords"
      content="boje i lakovi, auto boje, boje za auta, boje i lakovi Kico, oprema za farbanje auta, auto lakovi, farbanje auta, boje po uzorku, auto boje Podgorica"
    />
    <meta property="og:title" content="Auto boje i lakovi Podgorica | Supreme &amp; Pro" />
    <meta
      property="og:description"
      content="Boje i lakovi za auta, oprema za farbanje auta i pravljenje boja po uzorku za sve marke i modele vozila."
    />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="https://supremeandpro.me/" />
    <meta property="og:image" content="./images/Supreme&amp;pro.png" />"""

points_html = "\n".join(
    f"""            <li class="point">
              <span class="point__num">{i:02d}</span>
              <h3>{t}</h3>
              <p>{d}</p>
            </li>"""
    for i, (t, d) in enumerate(POINTS, 1)
)

index_main = f"""
    <main id="sadrzaj">
      <!-- NASLOVNI DEO -->
      <section class="hero">
        <div class="container hero__grid">
          <div class="hero__copy">
            <p class="eyebrow">Auto boje i lakovi</p>
            <h1 class="display">Sve za <em>farbanje auta</em> <span class="nowrap">na jednom mestu</span></h1>
            <p class="lead">Auto boje, lakovi, herteri, kitovi, brusni papir i oprema poznatih proizvođača. Boju pravimo i po uzorku, za svaku marku i model vozila.</p>
            <form class="hero-search" action="proizvodi.html" method="get" role="search">
              <label class="sr-only" for="hero-pretraga">Pretraga kataloga</label>
              {ic("search", 20, "2")}
              <input id="hero-pretraga" name="q" type="search" maxlength="60" data-guard="search" placeholder="Pretražite proizvode" autocomplete="off" />
              <button class="btn btn--red btn--sm" type="submit">Traži</button>
            </form>
          </div>

          <div class="hero__visual">
            <div class="hero__photo">
              <img src="images/background.png" alt="Limenke auto boje i crveno lakirano vozilo" width="1344" height="768" fetchpriority="high" />
            </div>
            <div class="float-card float-card--count">
              <strong><span data-total-items>200</span>+</strong>
              <small>proizvoda u katalogu</small>
            </div>
            <a class="float-card float-card--sample" href="boja-po-uzorku.html">
              <span class="swatch-dots" aria-hidden="true"><span style="background: #a3141d"></span><span style="background: #1d3767"></span><span style="background: #b7babf"></span><span style="background: #121315"></span></span>
              <span><strong>Boja po uzorku</strong><small>za sve marke i modele vozila</small></span>
              {ic("arrow", 18)}
            </a>
          </div>
        </div>

        <div class="container">
          <div class="facts">
            <div class="fact"><strong><span data-total-items>200</span>+</strong><span>proizvoda u ponudi</span></div>
            <div class="fact"><strong>15+</strong><span>različitih proizvođača auto boja, lakova i opreme</span></div>
            <div class="fact"><strong>20+</strong><span>godina iskustva u pravljenju boje po uzorku</span></div>
            <div class="fact"><strong>2000+</strong><span>zadovoljnih kupaca</span></div>
          </div>
        </div>
      </section>

      <!-- PROIZVOĐAČI -->
      {brand_strip("Proizvodi vodećih proizvođača", "naslov-proizvodjaci")}

      <!-- KATEGORIJE -->
      <section class="section" id="kategorije">
        <div class="container">
          {section_head("Asortiman", "Kategorije <em>proizvoda</em>", link_arrow("proizvodi.html", "Svi proizvodi"))}
          <ul class="cat-grid" data-reveal>
{cat_tiles()}
          </ul>
        </div>
      </section>

      <!-- BOJA PO UZORKU -->
      <section class="section section--soft" id="uzorak">
        <div class="container sample">
          <div class="sample__visual" aria-hidden="true" data-reveal>
{chips()}
          </div>
          <div class="sample__body" data-reveal>
            <p class="eyebrow">Usluga</p>
            <h2 class="title-lg">Pravljenje boja <em>po uzorku</em></h2>
            <p class="text">Pravimo boje po uzorku za sve marke i modele vozila. Dovoljno je da donesete deo vozila ili kod boje.</p>
            <ol class="steps">
              <li><span class="steps__num">01</span><div><strong>Donesite uzorak ili kod boje</strong><span>Može deo vozila, npr. poklopac rezervoara, ili kod boje sa pločice vozila.</span></div></li>
              <li><span class="steps__num">02</span><div><strong>Pravimo boju po recepturi</strong><span>Boju mešamo po recepturi i upoređujemo je sa vašim uzorkom.</span></div></li>
              <li><span class="steps__num">03</span><div><strong>Preuzimate gotovu boju</strong><span>Uz boju možete uzeti i lak, herter i razređivač.</span></div></li>
            </ol>
            <div class="btn-row">
              <a class="btn btn--red" href="boja-po-uzorku.html#upit">Pošaljite upit{ic("arrow")}</a>
              <a class="btn btn--line" href="boja-po-uzorku.html">Više o usluzi</a>
            </div>
          </div>
        </div>
      </section>

      <!-- IZDVOJENI PROIZVODI -->
      <section class="section">
        <div class="container">
          {section_head("Iz kataloga", "Izdvojeni <em>proizvodi</em>", link_arrow("proizvodi.html", "Svi proizvodi"))}
          <!-- Izdvojeni proizvodi se biraju u scripts/home.js (lista FEATURED) -->
          <div class="grid grid--4 grid--rail" id="featured-grid"></div>
        </div>
      </section>

      <!-- O NAMA -->
      <section class="section section--top0" id="o-nama">
        <div class="container">
          <div class="about about--photo" data-reveal>
            <figure class="about__photo">
              <img src="images/radnja-police.webp" alt="Police sa auto bojama, lakovima i opremom u radnji Supreme &amp; Pro" width="800" height="450" loading="lazy" />
            </figure>
            <div class="stack">
              <p class="eyebrow">O nama</p>
              <h2 class="title-lg">Prodavnica auto boja i <em>lakova</em></h2>
              <p class="lead">Supreme &amp; Pro je mesto gde ćete pronaći širok izbor auto boja i pratećih materijala poznatih proizvođača, uz stručnu podršku i povoljne cijene.</p>
              <p class="text">Kod nas možete naći sve što je potrebno za farbanje vozila: prajmere, kitove, lakove, hertere, razređivače, brusni papir, polir paste i alat.</p>
              {link_arrow("o-nama.html", "Više o nama")}
            </div>
          </div>
          <ol class="points" data-reveal>
{points_html}
          </ol>
        </div>
      </section>

      <!-- VELEPRODAJA -->
      <section class="section section--top0">
        <div class="container">
          <div class="promo" data-reveal>
            <div class="promo__media">
              <img src="images/28146.jpg" alt="Majstor brusi deo karoserije u lakirnici" width="1000" height="667" loading="lazy" />
            </div>
            <div class="promo__body">
              <p class="eyebrow eyebrow--light">Veleprodaja</p>
              <h2 class="title-lg">Saradnja sa lakirnicama i <em>servisima</em></h2>
              <p>Ukoliko vas zanimaju uslovi veleprodajne saradnje, javite nam se i poslaćemo vam ponudu.</p>
              <ul class="checks">
{checks(["Posebni uslovi za lakirnice i servise", "Stručna pomoć pri izboru materijala", "Boje po uzorku za sve marke i modele vozila"])}
              </ul>
              <div class="btn-row">
                <a class="btn btn--white" href="kontakt.html?tema=veleprodaja">Zatražite ponudu{ic("arrow")}</a>
                <a class="btn btn--outline-white" href="mailto:{MAIL}">{MAIL}</a>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>
"""

# ======================================================================
# KATALOG
# ======================================================================
catalog_meta = """    <meta
      name="description"
      content="Online katalog: auto boje i lakovi, boje za auta, prajmeri, kitovi, herteri, razređivači, brusni papir, polir paste i oprema za farbanje auta. Supreme &amp; Pro, Podgorica."
    />
    <meta
      name="keywords"
      content="boje i lakovi, auto boje, boje za auta, oprema za farbanje auta, auto lakovi, herter, prajmer, filer, kit, razređivač, brusni papir, polir pasta, Standox, Sprint, Mirka, 3M"
    />
    <meta property="og:title" content="Auto boje, lakovi i oprema za farbanje auta | Supreme &amp; Pro" />
    <meta property="og:description" content="Auto boje, lakovi i prateći materijal vodećih proizvođača." />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="https://supremeandpro.me/proizvodi.html" />
    <meta property="og:image" content="./images/Supreme&amp;pro.png" />"""

catalog_main = f"""
    <main id="sadrzaj">
      <div class="container catalog">
        <!-- Filteri: na računaru stoje levo, na telefonu se otvaraju sa strane -->
        <aside class="filters" id="filteri" aria-label="Filteri">
          <div class="filters__head">
            <h2>Filteri</h2>
            <button class="icon-btn" type="button" id="zatvori-filtere" aria-label="Zatvori filtere">{ic("x", 20, "2")}</button>
          </div>
          <div class="filters__body">
            <fieldset class="filters__group">
              <legend class="filters__title">Kategorija</legend>
              <div id="filter-kategorije"></div>
            </fieldset>
            <fieldset class="filters__group">
              <legend class="filters__title">Proizvođač</legend>
              <div id="filter-proizvodjaci"></div>
            </fieldset>
            <div class="filters__help">
              <strong>Ne nalazite proizvod?</strong>
              Pošaljite nam upit ili nas pozovite, pa ćemo proveriti.
              <br /><a href="kontakt.html">Pošalji upit →</a>
            </div>
          </div>
          <div class="filters__foot">
            <button class="btn btn--line" type="button" id="ponisti-filtere">Poništi</button>
            <button class="btn btn--red" type="button" id="primeni-filtere">Prikaži proizvode</button>
          </div>
        </aside>

        <div class="catalog__main">
          <h1 class="catalog__title page-title">Katalog proizvoda</h1>
          <div class="toolbar">
            <div class="search">
              {ic("search", 20, "2")}
              <label class="sr-only" for="pretraga">Pretraga proizvoda</label>
              <input class="input" type="search" id="pretraga" maxlength="60" data-guard="search" placeholder="Pretražite po nazivu, proizvođaču ili opisu" autocomplete="off" />
            </div>
            <button class="btn btn--line filter-toggle" type="button" id="otvori-filtere" aria-controls="filteri" aria-expanded="false">
              {ic("sliders", 18, "2")}Filteri
              <span class="filter-toggle__count" id="broj-filtera" hidden></span>
            </button>
            <div class="select-wrap">
              <label class="sr-only" for="sortiranje">Sortiranje</label>
              <select class="select" id="sortiranje">
                <option value="preporuceno">Preporučeno</option>
                <option value="cena-rastuce">Najniža cena</option>
                <option value="cena-opadajuce">Najviša cena</option>
                <option value="naziv">Naziv A–Ž</option>
              </select>
              {ic("chev", 18, "2")}
            </div>
            <div class="view-toggle" role="group" aria-label="Način prikaza">
              <button type="button" data-view="grid" aria-pressed="true" aria-label="Prikaz u mreži">{ic("grid", 18)}</button>
              <button type="button" data-view="list" aria-pressed="false" aria-label="Prikaz u listi">{ic("list", 18)}</button>
            </div>
          </div>

          <div class="active-filters" id="aktivni-filteri" aria-label="Aktivni filteri" hidden></div>

          <div class="results-bar">
            <span id="rezultati" aria-live="polite"></span>
            <span class="results-note">Cene su maloprodajne, u evrima</span>
          </div>

          <div class="grid" id="product-grid"></div>

          <div class="load-more" id="load-more" hidden>
            <div class="progress"><span id="progress-bar"></span></div>
            <span class="load-more__label" id="prikazano"></span>
            <button class="btn btn--line" type="button" id="ucitaj-jos">Prikaži još proizvoda</button>
          </div>

          <div class="empty-state" id="prazno" hidden>
            <span class="round-icon">{ic("search", 26, "2")}</span>
            <h2 class="title-md">Nema proizvoda za izabrane filtere</h2>
            <p>Probajte drugu kategoriju ili proizvođača. Ako ne nađete ono što tražite, pošaljite nam upit.</p>
            <div class="btn-row" style="justify-content: center">
              <button class="btn btn--line" type="button" id="ponisti">Poništi filtere</button>
              <a class="btn btn--red" href="kontakt.html">Pošalji upit</a>
            </div>
          </div>

          <noscript>
            <p class="text">Za prikaz kataloga potrebno je uključiti JavaScript u pregledaču. Možete nas kontaktirati na {PHONE}.</p>
          </noscript>
        </div>
      </div>
      <div class="scrim" id="scrim"></div>
    </main>
"""

# ======================================================================
# PROIZVOD
# ======================================================================
product_meta = """    <meta
      name="description"
      content="Auto boje, lakovi i prateći materijal poznatih proizvođača. Supreme &amp; Pro, Podgorica."
    />
    <meta name="robots" content="noindex, follow" />
    <meta property="og:type" content="product" />
    <meta property="og:image" content="./images/Supreme&amp;pro.png" />"""

product_main = f"""
    <main id="sadrzaj">
      <div class="crumbs-bar">
        <div class="container">
          <a class="back-link" href="proizvodi.html">{ic("arrow_l", 18)}Nazad na katalog</a>
        </div>
      </div>

      <!-- Sadržaj proizvoda se popunjava iz scripts/products.js -->
      <div id="product-root"></div>

      <section class="section section--soft" id="related-section" hidden>
        <div class="container">
          {section_head("Iz iste kategorije", "Slični <em>proizvodi</em>", '<a class="link-arrow" href="proizvodi.html" id="related-link">Pogledaj sve<span class="circle">' + ic("arrow", 18) + '</span></a>', reveal=False)}
          <div class="grid grid--4 grid--rail" id="related-grid"></div>
        </div>
      </section>
    </main>
"""

# ======================================================================
# BOJA PO UZORKU
# ======================================================================
sample_meta_src = open(os.path.join(ROOT, "boja-po-uzorku.html"), encoding="utf-8").read()

def extract_meta(src):
    # zadržava postojeće meta opise (description, keywords, og) iz stare strane
    start = src.index("<title>")
    end = src.index('<meta name="author"')
    block = src[start:end]
    title = block[len("<title>"):block.index("</title>")]
    meta = block[block.index("</title>") + len("</title>"):].strip("\n")
    # kanonsku adresu dodaje build (canonical()): stara se ne prenosi, inače se ponavlja pri svakom pokretanju
    meta = re.sub(r'[ \t]*<link rel="canonical"[^\n]*\n(?:[ \t]*\n)*', "", meta)
    return title, meta.rstrip()

sample_title, sample_meta = extract_meta(sample_meta_src)
onama_title, onama_meta = extract_meta(open(os.path.join(ROOT, "o-nama.html"), encoding="utf-8").read())
kontakt_title, kontakt_meta = extract_meta(open(os.path.join(ROOT, "kontakt.html"), encoding="utf-8").read())
kontakt_meta = kontakt_meta.replace("Pon - Sub 08h - 16h", "Pon – Sub 08:00 – 16:00").replace("Radno vrijeme", "Radno vreme").replace("Nova Dalmatinska, Tološi, Podgorica", "Dalmatinska 186, Tološi, Podgorica")
sample_meta = sample_meta.replace("Supreme &amp; Pro, Tološi, Podgorica.", "Supreme &amp; Pro, Podgorica.")
sample_title = "Auto boja po uzorku i kodu, Podgorica | Supreme &amp; Pro"
onama_title = "O nama, boje i lakovi Podgorica | Supreme &amp; Pro"
kontakt_title = "Kontakt, auto boje i lakovi Tološi | Supreme &amp; Pro"
onama_meta = onama_meta.replace("u Tološima, Podgorica", "u Podgorici").replace("prodavnica auto boja, Tološi, boje", "prodavnica auto boja, boje")

PROCESS = [
    ("tag", "Donesete uzorak ili kod", "Može deo vozila, npr. poklopac rezervoara, ili kod boje sa pločice vozila."),
    ("search", "Pronalazimo recepturu", "Na osnovu koda ili uzorka tražimo odgovarajuću recepturu."),
    ("drop", "Mešamo boju", "Boju mešamo po recepturi i poredimo je sa vašim uzorkom."),
    ("check", "Boja je spremna", "Preuzimate boju u količini koja vam treba."),
]

process_html = "\n".join(
    f"""            <li class="process__item">
              <div class="process__top"><span class="process__icon">{ic(icn, 24)}</span><span class="process__num" aria-hidden="true">{i:02d}</span></div>
              <h3>{t}</h3>
              <p>{d}</p>
            </li>"""
    for i, (icn, t, d) in enumerate(PROCESS, 1)
)

SYSTEM = [
    ("lak", "Lak", "images/proizvodi/400/h59-1l.webp"),
    ("herter", "Herter", "images/proizvodi/400/sprint-hardener-2.5l.webp"),
    ("razredjivac", "Razređivač", "images/proizvodi/400/sprint-razredjivac-1l.webp"),
    ("antisilikon", "Antisilikon", "images/proizvodi/400/4cr-0610-1l.webp"),
    ("brus%20papir", "Brusni papir", "images/proizvodi/400/mirka-abralon.webp"),
]

system_html = "\n".join(
    f"""            <a class="mini-tile" href="proizvodi.html?kategorija={k}">
              <span class="mini-tile__media"><img src="{img}" alt="" loading="lazy" /></span>
              <span class="mini-tile__foot">{n}{ic("arrow", 18)}</span>
            </a>"""
    for k, n, img in SYSTEM
)

sample_main = f"""
    <main id="sadrzaj">
      <!-- UVOD -->
      <section class="container sample-hero">
        <div class="stack stack--lg">
          <h1 class="display page-title">Boja po <em>uzorku</em></h1>
          <p class="lead">Pravimo boje po uzorku za sve marke i modele vozila, u nijansi vašeg automobila i u količini koja vam je potrebna.</p>
          <ul class="checks">
{checks(["Za sve marke i modele vozila", "Po kodu boje ili po uzorku sa vozila", "Uz boju možete uzeti lak, herter i razređivač"])}
          </ul>
          <div class="btn-row">
            <a class="btn btn--red" href="#upit">Pošaljite upit{ic("arrow")}</a>
            <a class="btn btn--line" href="{TEL}">{ic("phone", 16)}{PHONE}</a>
          </div>
        </div>
        <div class="sample-hero__visual" aria-hidden="true">
{chips("          ")}
        </div>
      </section>

      <!-- POSTUPAK -->
      <section class="section section--soft">
        <div class="container">
          {section_head("Kako radimo", "Kako izgleda <em>postupak</em>")}
          <ol class="process" data-reveal>
{process_html}
          </ol>
        </div>
      </section>

      <!-- KOD BOJE -->
      <section class="section">
        <div class="container code-help">
          <figure data-reveal>
            <div class="plate">
              <div class="plate__title"><span>Identifikaciona pločica vozila</span><span class="plate__dots" aria-hidden="true"><span></span><span></span><span></span></span></div>
              <div class="plate__row"><span>VIN</span><span>XXXXXXXXXXXXXXXXX</span></div>
              <div class="plate__row"><span>MODEL</span><span>XXXX XXX</span></div>
              <div class="plate__row plate__row--hl"><span>BOJA / PAINT</span><span>[ KOD ]</span></div>
              <div class="plate__row"><span>TRIM</span><span>XX</span></div>
            </div>
            <figcaption class="figure-caption">Primer pločice. Izgled se razlikuje od proizvođača do proizvođača.</figcaption>
          </figure>

          <div class="stack" data-reveal>
            <p class="eyebrow">Pomoć</p>
            <h2 class="title-lg">Gde se nalazi <em>kod boje</em>?</h2>
            <p class="text">Kod boje se nalazi na pločici ili nalepnici na vozilu. Najčešće je na jednom od ovih mesta:</p>
            <ol class="where">
              <li><span class="where__num">01</span>Na okviru vozačevih vrata</li>
              <li><span class="where__num">02</span>Ispod haube</li>
              <li><span class="where__num">03</span>U prtljažniku, ispod poda ili kod rezervnog točka</li>
              <li><span class="where__num">04</span>U servisnoj knjižici</li>
            </ol>
            <div class="callout callout--red">
              {ic("info", 22)}
              <span><strong>Ne možete da nađete kod?</strong> Donesite deo vozila, npr. poklopac rezervoara, i napravićemo boju po uzorku.</span>
            </div>
          </div>
        </div>
      </section>

      <!-- UZ BOJU -->
      <section class="section section--top0">
        <div class="container">
          {section_head("Uz boju", "Šta još možete uzeti <em>uz boju</em>", link_arrow("proizvodi.html", "Svi proizvodi"))}
          <div class="mini-grid" data-reveal>
{system_html}
          </div>
        </div>
      </section>

      <!-- UPIT ZA BOJU -->
      <section class="section section--soft" id="upit">
        <div class="container form-layout">
          <div class="stack">
            <p class="eyebrow">Upit</p>
            <h2 class="title-lg">Pošaljite upit <em>za boju</em></h2>
            <p class="text">Upišite podatke o vozilu i kod boje ako ga znate, pa ćemo vam se javiti. Možete i da svratite do nas sa uzorkom.</p>
            <div class="contact-lines">
              <a href="{TEL}">{ic("phone", 20)}{PHONE}</a>
              <a href="mailto:{MAIL}">{ic("mail", 20)}{MAIL}</a>
              <a href="{MAPS}" target="_blank" rel="noopener">{ic("pin", 20)}Dalmatinska 186, Tološi, Podgorica</a>
              <div>{ic("clock", 20)}Pon – Sub, 08:00 – 16:00</div>
            </div>
          </div>

          <!-- Napomena: forma još nije povezana sa slanjem e-maila (isto kao i na staroj verziji sajta) -->
          <form class="form-card" id="forma-boja" action="/posalji" method="post" data-form="upit">
            <!-- servis forma-mail na serveru: naziv forme u mejlu i skriveno polje protiv botova -->
            <input type="hidden" name="forma" value="Boja po uzorku" />
            <div class="hp" aria-hidden="true"><label for="website">Ne popunjavajte ovo polje</label><input type="text" id="website" name="website" tabindex="-1" autocomplete="off" /></div>
            <h3 class="form-step"><span>1</span>Podaci o vozilu</h3>
            <div class="form-grid">
              <div class="field">
                <label for="vozilo">Marka i model <span class="req">*</span></label>
                <input class="input" id="vozilo" name="vozilo" type="text" required maxlength="60" data-guard="vehicle" placeholder="npr. Volkswagen Golf 7" />
              </div>
              <div class="field">
                <label for="godiste">Godište</label>
                <input class="input" id="godiste" name="godiste" type="text" inputmode="numeric" maxlength="4" pattern="(19|20)[0-9]{{2}}" title="Unesite godinu sa četiri cifre, npr. 2016" data-guard="year" placeholder="npr. 2016" />
              </div>
              <div class="field">
                <label for="kod">Kod boje <span class="opt">(ako ga znate)</span></label>
                <input class="input mono" id="kod" name="kod" type="text" maxlength="20" data-guard="code" placeholder="sa pločice vozila" />
              </div>
              <div class="field">
                <label for="kolicina">Količina</label>
                <input class="input" id="kolicina" name="kolicina" type="text" maxlength="15" data-guard="qty" placeholder="npr. 1L" />
              </div>
            </div>

            <fieldset>
              <legend class="field-label" style="margin-bottom: 12px">Uz boju mi treba</legend>
              <div class="choices">
                <label class="choice"><input type="checkbox" name="dodatno" value="lak" />Lak</label>
                <label class="choice"><input type="checkbox" name="dodatno" value="herter" />Herter</label>
                <label class="choice"><input type="checkbox" name="dodatno" value="razredjivac" />Razređivač</label>
                <label class="choice"><input type="checkbox" name="dodatno" value="antisilikon" />Antisilikon</label>
              </div>
            </fieldset>

            <h3 class="form-step"><span>2</span>Vaši podaci</h3>
            <div class="form-grid">
              <div class="field">
                <label for="ime">Ime i prezime <span class="req">*</span></label>
                <input class="input" id="ime" name="ime" type="text" required minlength="2" maxlength="60" data-guard="name" autocomplete="name" placeholder="Vaše ime i prezime" />
              </div>
              <div class="field">
                <label for="telefon">Telefon <span class="req">*</span></label>
                <input class="input" id="telefon" name="telefon" type="tel" required maxlength="16" pattern="[+]?[0-9]{{6,15}}" title="Samo cifre i znak + na početku, npr. +38267123456" data-guard="phone" inputmode="tel" autocomplete="tel" placeholder="npr. +38267123456" />
              </div>
              <div class="field">
                <label for="email">Email adresa <span class="opt">(opciono)</span></label>
                <input class="input" id="email" name="email" type="email" maxlength="100" data-guard="email" inputmode="email" autocomplete="email" placeholder="Vaša email adresa" aria-describedby="email-napomena" />
                <p class="field-note" id="email-napomena">Odgovore na upite uglavnom šaljemo na e-mail, pa vam preporučujemo da ostavite i svoju adresu.</p>
              </div>
            </div>
            <div class="field">
              <label for="napomena">Napomena <span class="opt">(opciono)</span></label>
              <textarea class="textarea" id="napomena" name="napomena" rows="4" maxlength="500" data-guard="text" placeholder="npr. metalik, sedef, sprej ili limenka"></textarea>
            </div>
            <div class="form-foot">
              <span>Polja označena <span class="req">*</span> su obavezna.</span>
              <button class="btn btn--red" type="submit">Pošalji upit{ic("arrow")}</button>
            </div>
          </form>
        </div>
      </section>
    </main>
"""

# ======================================================================
# O NAMA
# ======================================================================
FEATURES = [
    ("medal", "Poznati proizvođači", "Standox, PPG, Nexa Autocolor, Nason, ICR Sprint, Mirka, 3M i drugi.", None),
    ("chat", "Stručna pomoć", "Pomoći ćemo vam da izaberete pravi prajmer, boju, lak, herter i razređivač.", None),
    ("drop", "Boja po uzorku", "Pravimo boje za sve marke i modele vozila, po kodu ili po uzorku.", "boja-po-uzorku.html"),
    ("box", "Maloprodaja i veleprodaja", "Prodajemo pojedincima, a za lakirnice i servise imamo posebne uslove.", None),
]

def features_html():
    out = []
    for icn, t, d, href in FEATURES:
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        more = f'<span class="feature__more">Više o usluzi{ic("arrow", 16)}</span>' if href else ""
        out.append(f"""            <{tag} class="feature"{attr}>
              <span class="feature__icon">{ic(icn, 24)}</span>
              <h3>{t}</h3>
              <p>{d}</p>
              {more}
            </{tag}>""")
    return "\n".join(out)

def offer_list():
    out = []
    for key, name, desc, img in CATS:
        href = "proizvodi.html?kategorija=" + key.replace(" ", "%20")
        out.append(f'              <li><a href="{href}"><span class="offer-list__thumb"><img src="{img}" alt="" loading="lazy" /></span>'
                   f'<span class="offer-list__name">{name}</span><span class="offer-list__count" data-count="{key}"></span>{ic("arrow", 16)}</a></li>')
    return "\n".join(out)

onama_main = f"""
    <main id="sadrzaj">
      <!-- UVOD -->
      <section class="about-hero">
        <div class="container about-hero__grid">
          <div class="about-hero__text">
            <p class="eyebrow">Supreme &amp; Pro</p>
            <h1 class="display page-title">O <em>nama</em></h1>
            <p class="lead">Supreme &amp; Pro je prodavnica auto boja i lakova u Podgorici. Prodajemo boje, lakove i prateći materijal poznatih proizvođača i pravimo boje po uzorku za sve tipove automobila.</p>
            <div class="btn-row">
              <a class="btn btn--red" href="proizvodi.html">Pogledaj proizvode{ic("arrow")}</a>
              <a class="btn btn--line" href="kontakt.html">Kontakt</a>
            </div>
          </div>
          <div class="about-hero__photo">
            <img src="images/radnja-pult.webp" alt="Pult u radnji Supreme &amp; Pro sa sistemom za mešanje boja" width="800" height="450" />
          </div>
        </div>
      </section>

      <!-- BROJKE -->
      <section>
        <div class="container">
          <div class="stats-band">
            <div><strong><span data-total-items>200</span>+</strong><span>proizvoda u ponudi</span></div>
            <div><strong>15+</strong><span>različitih proizvođača auto boja, lakova i opreme</span></div>
            <div><strong>20+</strong><span>godina iskustva u pravljenju boje po uzorku</span></div>
            <div><strong>2000+</strong><span>zadovoljnih kupaca</span></div>
          </div>
        </div>
      </section>

      <!-- ŠTA RADIMO -->
      <section class="section">
        <div class="container about-split">
          <div class="stack stack--lg" data-reveal>
            <p class="eyebrow">Ko smo mi</p>
            <h2 class="title-lg">Šta <em>radimo</em></h2>
            <div class="prose">
              <p>Kod nas ćete pronaći širok izbor auto boja i pratećih materijala poznatih proizvođača, uz stručnu podršku i povoljne cijene.</p>
              <p>Sarađujemo sa lakirnicama i servisima, ali radimo i sa pojedincima kojima treba boja za manju popravku. Pored gotovih proizvoda pravimo i boje po uzorku, po kodu boje ili po delu vozila.</p>
              <!-- Ovde možete dodati kratku priču o radnji: godina otvaranja, ko stoji iza radnje i šta vas izdvaja. -->
            </div>
          </div>
          <div class="offer-card" data-reveal>
            <h3 class="offer-card__title">U našoj ponudi</h3>
            <ul class="offer-list">
{offer_list()}
            </ul>
            <a class="btn btn--ink btn--block" href="proizvodi.html">Ceo katalog{ic("arrow")}</a>
          </div>
        </div>
      </section>

      <!-- ZAŠTO MI -->
      <section class="section section--soft">
        <div class="container">
          {section_head("Zašto mi", "Zašto kupovati <em>kod nas</em>")}
          <div class="feature-grid" data-reveal>
{features_html()}
          </div>
        </div>
      </section>

      <!-- PROIZVOĐAČI -->
      {brand_strip("Proizvođači sa kojima radimo", "naslov-proizvodjaci")}

      <!-- POZIV -->
      <section class="section">
        <div class="container">
          <div class="cta-band" data-reveal>
            <h2 class="title-xl">Imate <em>pitanje</em>?</h2>
            <p class="text">Pozovite nas ili pošaljite upit, rado ćemo vam pomoći.</p>
            <div class="btn-row">
              <a class="btn btn--red" href="kontakt.html">Pošalji upit{ic("arrow")}</a>
              <a class="btn btn--line" href="{TEL}">{ic("phone", 16)}{PHONE}</a>
            </div>
          </div>
        </div>
      </section>
    </main>
"""

# ======================================================================
# KONTAKT
# ======================================================================
kontakt_main = f"""
    <main id="sadrzaj">
      <section class="contact-hero">
        <div class="container contact-hero__grid">
          <div class="page-head__text">
            <h1 class="display page-title">Kako do <em>nas</em>?</h1>
            <p class="lead">
              Mesto gde ćete pronaći širok izbor auto boja i pratećih materijala poznatih proizvođača, uz stručnu podršku i povoljne cijene.
            </p>
            <p class="contact-hero__adr">{ic("pin", 20)}Dalmatinska 186, Tološi, Podgorica</p>
            <div class="btn-row">
              <a class="btn btn--red" href="{MAPS}" target="_blank" rel="noopener">Otvori mapu{ic("arrow_ur", 16, "2")}</a>
              <a class="btn btn--line" href="{TEL}">{ic("phone", 16)}{PHONE}</a>
            </div>
          </div>
          <figure class="contact-hero__photo">
            <img src="images/radnja-spolja.webp" alt="Radnja Supreme &amp; Pro spolja, Dalmatinska 186, Tološi" width="800" height="450" />
          </figure>
        </div>
      </section>

      <section>
        <div class="container">
          <div class="contact-cards">
            <a class="contact-card" href="mailto:{MAIL}">
              <span class="contact-card__icon">{ic("mail", 22)}</span>
              <span class="contact-card__label">Kontakt e-mail</span>
              <span class="contact-card__value">{MAIL}</span>
              <span class="contact-card__go">{ic("arrow_ur", 18, "2")}</span>
            </a>
            <a class="contact-card" href="{TEL}">
              <span class="contact-card__icon">{ic("phone", 22)}</span>
              <span class="contact-card__label">Kontakt telefon</span>
              <span class="contact-card__value">{PHONE}</span>
              <span class="contact-card__go">{ic("arrow_ur", 18, "2")}</span>
            </a>
            <a class="contact-card" href="{MAPS}" target="_blank" rel="noopener">
              <span class="contact-card__icon">{ic("pin", 22)}</span>
              <span class="contact-card__label">Adresa</span>
              <span class="contact-card__value">Dalmatinska 186</span>
              <span class="contact-card__sub">Tološi, Podgorica</span>
              <span class="contact-card__go">{ic("arrow_ur", 18, "2")}</span>
            </a>
            <div class="contact-card">
              <span class="contact-card__icon">{ic("clock", 22)}</span>
              <span class="contact-card__label">Radno vreme</span>
              <span class="contact-card__value">Pon – Sub</span>
              <span class="contact-card__sub">08:00 – 16:00</span>
            </div>
          </div>
        </div>
      </section>

      <section class="section">
        <div class="container contact-layout">
          <!-- Forma šalje na /posalji: nginx prosleđuje servisu forma-mail, on šalje mejl radnji -->
          <form class="form-card" id="forma" action="/posalji" method="post" data-form="upit">
            <!-- servis forma-mail na serveru: naziv forme u mejlu i skriveno polje protiv botova -->
            <input type="hidden" name="forma" value="Kontakt forma" />
            <div class="hp" aria-hidden="true"><label for="website">Ne popunjavajte ovo polje</label><input type="text" id="website" name="website" tabindex="-1" autocomplete="off" /></div>
            <div class="stack" style="gap: 10px">
              <h2 class="title-md">Kontakt forma</h2>
              <p class="text">Ukoliko želite detalje o proizvodima, maloprodajnim cenama ili uslovima veleprodajne saradnje, možete nas kontaktirati i putem forme.</p>
            </div>

            <fieldset>
              <legend class="field-label" style="margin-bottom: 12px">Tema upita</legend>
              <div class="choices">
                <label class="choice"><input type="radio" name="tema" value="maloprodaja" checked />Maloprodaja</label>
                <label class="choice"><input type="radio" name="tema" value="veleprodaja" />Veleprodaja</label>
                <label class="choice"><input type="radio" name="tema" value="uzorak" />Boja po uzorku</label>
                <label class="choice"><input type="radio" name="tema" value="ostalo" />Ostalo</label>
              </div>
            </fieldset>

            <div class="form-grid">
              <div class="field">
                <label for="ime">Ime i prezime <span class="req">*</span></label>
                <input class="input" id="ime" name="ime" type="text" required minlength="2" maxlength="60" data-guard="name" autocomplete="name" placeholder="Vaše ime" />
              </div>
              <div class="field">
                <label for="telefon">Telefon <span class="req">*</span></label>
                <input class="input" id="telefon" name="telefon" type="tel" required maxlength="16" pattern="[+]?[0-9]{{6,15}}" title="Samo cifre i znak + na početku, npr. +38267123456" data-guard="phone" inputmode="tel" autocomplete="tel" placeholder="npr. +38267123456" />
              </div>
              <div class="field">
                <label for="email">Email adresa <span class="opt">(opciono)</span></label>
                <input class="input" id="email" name="email" type="email" maxlength="100" data-guard="email" inputmode="email" autocomplete="email" placeholder="Vaša email adresa" aria-describedby="email-napomena" />
                <p class="field-note" id="email-napomena">Odgovore na upite uglavnom šaljemo na e-mail, pa vam preporučujemo da ostavite i svoju adresu.</p>
              </div>
              <div class="field">
                <label for="firma">Firma / servis <span class="opt">(opciono)</span></label>
                <input class="input" id="firma" name="firma" type="text" maxlength="80" data-guard="company" autocomplete="organization" placeholder="Naziv lakirnice ili servisa" />
              </div>
            </div>

            <div class="field">
              <label for="poruka">Poruka <span class="opt">(opciono)</span></label>
              <textarea class="textarea" id="poruka" name="pitanje" maxlength="1000" data-guard="text" rows="6" placeholder="Vaša poruka ili pitanje"></textarea>
            </div>

            <div class="form-foot">
              <span>Polja označena <span class="req">*</span> su obavezna.</span>
              <button class="btn btn--red" type="submit">Pošalji{ic("arrow")}</button>
            </div>
          </form>

          <div class="contact-aside">
            {map_card()}
            <div class="info-card info-card--line info-card--hours">
              <span class="info-card__icon">{ic("clock", 22)}</span>
              <h2 class="info-card__title">Radno vreme</h2>
              {hours_table()}
              <p class="info-card__note">Za boju po uzorku ponesite deo vozila ili kod boje.</p>
            </div>
          </div>
        </div>
      </section>
    </main>
"""

# ======================================================================
# PORUDŽBINA (lista proizvoda dodatih dugmetom sa kolicima; pravi je scripts/porudzbina.js)
# ======================================================================
porudzbina_title = "Porudžbina | Supreme &amp; Pro"
porudzbina_meta = """    <meta name="description" content="Spisak proizvoda koje ste izabrali u katalogu. Pošaljite nam porudžbinu i pripremićemo artikle u radnji Supreme &amp; Pro, Podgorica." />
    <meta name="robots" content="noindex, follow" />"""

porudzbina_main = f"""
    <main id="sadrzaj">
      <section class="container order-head">
        <h1 class="display page-title">Vaša <em>porudžbina</em></h1>
        <p class="lead">Ukoliko ne čekate pravljenje boje, već vam je potreban samo materijal, izaberite proizvode u katalogu i pošaljite nam spisak. Pripremićemo artikle, da ne biste čekali kad dođete u radnju.</p>
      </section>

      <section class="container order-layout">
        <div class="order-empty" id="order-empty" hidden>
          <span class="order-empty__icon">{ic("cart", 40, "1.4")}</span>
          <h2 class="title-md">Porudžbina je prazna</h2>
          <p class="text">U katalogu pritisnite dugme sa kolicima pored proizvoda i on će se pojaviti ovde.</p>
          <a class="btn btn--red" id="order-empty-link" href="proizvodi.html">Pogledajte katalog{ic("arrow")}</a>
        </div>

        <div class="order-empty order-done" id="order-done" hidden tabindex="-1">
          <span class="order-empty__icon">{ic("check", 40, "1.8")}</span>
          <h2 class="title-md">Porudžbina je poslata</h2>
          <p class="text">Broj porudžbine: <strong id="order-no"></strong></p>
          <p class="text">Hvala! Pripremićemo artikle, da ne biste čekali kad dođete u radnju.</p>
          <a class="btn btn--red" href="proizvodi.html">Nazad na katalog{ic("arrow")}</a>
        </div>

        <div class="order-box" id="order-box">
          <ul class="order-list" id="order-list" aria-label="Proizvodi u porudžbini"></ul>
          <div class="order-sum" id="order-sum"></div>
          <div class="order-actions">
            <a class="link-arrow" href="proizvodi.html">Dodajte još proizvoda<span class="circle">{ic("arrow", 18)}</span></a>
            <button class="order-clear" type="button" id="order-clear">Isprazni porudžbinu</button>
          </div>
        </div>

        <!-- Forma šalje na /posalji (servis forma-mail); ako slanje ne uspe, kupcu se nudi e-mail sa spiskom -->
        <form class="form-card" id="forma-porudzbina" action="/posalji" method="post" data-form="porudzbina">
          <!-- servis forma-mail na serveru: naziv forme u mejlu i skriveno polje protiv botova -->
          <input type="hidden" name="forma" value="Porudžbina" />
          <div class="hp" aria-hidden="true"><label for="website">Ne popunjavajte ovo polje</label><input type="text" id="website" name="website" tabindex="-1" autocomplete="off" /></div>
          <div class="stack" style="gap: 10px">
            <h2 class="title-md">Pošaljite <em>porudžbinu</em></h2>
            <p class="text">Ostavite ime i telefon, da vas možemo kontaktirati u vezi sa porudžbinom.</p>
          </div>
          <div class="form-grid">
            <div class="field">
              <label for="o-ime">Ime i prezime <span class="req">*</span></label>
              <input class="input" id="o-ime" name="ime" type="text" required minlength="2" maxlength="60" data-guard="name" autocomplete="name" placeholder="Vaše ime" />
            </div>
            <div class="field">
              <label for="o-telefon">Telefon <span class="req">*</span></label>
              <input class="input" id="o-telefon" name="telefon" type="tel" required maxlength="16" pattern="[+]?[0-9]{{6,15}}" title="Samo cifre i znak + na početku, npr. +38267123456" data-guard="phone" inputmode="tel" autocomplete="tel" placeholder="npr. +38267123456" />
            </div>
            <div class="field">
              <label for="o-email">Email adresa <span class="opt">(opciono)</span></label>
              <input class="input" id="o-email" name="email" type="email" maxlength="100" data-guard="email" inputmode="email" autocomplete="email" placeholder="Vaša email adresa" />
            </div>
            <div class="field">
              <label for="o-firma">Firma / servis <span class="opt">(opciono)</span></label>
              <input class="input" id="o-firma" name="firma" type="text" maxlength="80" data-guard="company" autocomplete="organization" placeholder="Naziv lakirnice ili servisa" />
            </div>
          </div>
          <div class="field">
            <label for="o-napomena">Napomena <span class="opt">(opciono)</span></label>
            <textarea class="textarea" id="o-napomena" name="napomena" maxlength="1000" data-guard="text" rows="4" placeholder="Npr. kada dolazite po artikle"></textarea>
          </div>
          <textarea id="o-spisak" name="porudzbina" hidden aria-hidden="true" tabindex="-1"></textarea>
          <div class="form-foot">
            <span>Polja označena <span class="req">*</span> su obavezna.</span>
            <button class="btn btn--red" type="submit">Pošalji porudžbinu{ic("arrow")}</button>
          </div>
        </form>
      </section>
    </main>
"""

# ======================================================================
# 404: stranica nije pronađena (nginx `error_page 404 /404.html;`, .htaccess `ErrorDocument 404 /404.html`).
# Otvara se na bilo kojoj adresi (i /a/b/c), zato dobija <base href="/"> da stilovi, slike i linkovi rade.
# ======================================================================
nf_title = "Stranica nije pronađena | Supreme &amp; Pro"
nf_meta = """    <meta name="description" content="Tražena stranica ne postoji. Pogledajte katalog auto boja, lakova i opreme za farbanje auta Supreme &amp; Pro, Podgorica." />
    <meta name="robots" content="noindex, follow" />"""

nf_main = f"""
    <main id="sadrzaj">
      <section class="container nf">
        <div class="order-empty nf__box">
          <span class="order-empty__icon">{ic("search", 40, "1.6")}</span>
          <p class="eyebrow">Greška 404</p>
          <h1 class="title-md">Stranica nije pronađena</h1>
          <p class="text">Stranica koju tražite ne postoji ili je premještena. Možda je adresa pogrešno upisana.</p>
          <form class="hero-search" action="proizvodi.html" method="get" role="search">
            <label class="sr-only" for="nf-pretraga">Pretraga kataloga</label>
            {ic("search", 20, "2")}
            <input id="nf-pretraga" name="q" type="search" maxlength="60" data-guard="search" placeholder="Pretražite proizvode" autocomplete="off" />
            <button class="btn btn--red btn--sm" type="submit">Traži</button>
          </form>
          <div class="nf__links">
            <a class="btn btn--red" href="proizvodi.html">Katalog proizvoda{ic("arrow")}</a>
            <a class="btn btn--line" href="index.html">Naslovna</a>
            <a class="btn btn--line" href="kontakt.html">Kontakt</a>
          </div>
        </div>
      </section>
    </main>
"""

PAGES = [
    ("index.html", "Auto boje i lakovi Podgorica | Supreme &amp; Pro", index_meta, ["products.js", "main.js", "home.js"], index_main),
    ("proizvodi.html", "Auto boje, lakovi i oprema za farbanje auta | Supreme &amp; Pro", catalog_meta, ["products.js", "main.js", "catalog.js"], catalog_main),
    ("proizvod.html", "Proizvod | Supreme &amp; Pro", product_meta, ["products.js", "main.js", "product.js"], product_main),
    ("boja-po-uzorku.html", sample_title, sample_meta, ["main.js"], sample_main),
    ("o-nama.html", onama_title, onama_meta, ["products.js", "main.js"], onama_main),
    ("kontakt.html", kontakt_title, kontakt_meta, ["main.js"], kontakt_main),
    ("porudzbina.html", porudzbina_title, porudzbina_meta, ["products.js", "main.js", "porudzbina.js"], porudzbina_main),
    ("404.html", nf_title, nf_meta, ["products.js", "main.js"], nf_main),
]

ACTIVE = {"proizvod.html": "proizvodi.html"}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cg import cg

# adresa sajta na GitHub Pages (za pregled linka u Viber-u, WhatsApp-u, Facebook-u)
SITE_URL = "https://supremeandpro.me/"
OG_BLOCK = (
    '    <meta property="og:site_name" content="Supreme &amp; Pro" />\n'
    f'    <meta property="og:image" content="{SITE_URL}images/og-image.png" />\n'
    '    <meta property="og:image:width" content="1200" />\n'
    '    <meta property="og:image:height" content="630" />\n'
    '    <meta property="og:image:alt" content="Supreme &amp; Pro, auto boje i lakovi" />\n'
    '    <meta name="twitter:card" content="summary_large_image" />\n'
)

# Adresa za deljenje linka (Viber, WhatsApp, Facebook): supremeandpro.me (4.12., sajt ide na server).
# Privremeno je bila GitHub Pages ("https://snezanamo.github.io/Supreme-Pro/"), dok sajt nije bio na serveru.
SHARE_URL = SITE_URL

def share_urls(html):
    for prop in ("og:url", "og:image"):
        html = html.replace(f'<meta property="{prop}" content="{SITE_URL}', f'<meta property="{prop}" content="{SHARE_URL}')
    # Viber prati i kanonsku adresu: dok je ona supremeandpro.me, slika se ne prikazuje
    html = html.replace(f'<link rel="canonical" href="{SITE_URL}', f'<link rel="canonical" href="{SHARE_URL}')
    return html

def og(html):
    html = html.replace('    <meta property="og:image" content="./images/Supreme&amp;pro.png" />\n', OG_BLOCK)
    html = html.replace('<meta property="og:url" content="https://supremeandpro.me/', '<meta property="og:url" content="' + SITE_URL)
    html = html.replace("https://snezanamo.github.io/Supreme-Pro/", SITE_URL)
    return html

sys.path.insert(0, os.path.join(ROOT, "alati"))
import slike as SL
from PIL import Image as _Image
import html as _html

def pictures(page_html):
    def repl(m):
        tag = m.group(0)
        path = _html.unescape(m.group(1))
        if path in SL.SKIP or path.startswith("images/proizvodi/") or path.startswith(SL.OUT_DIR + "/"):
            return tag
        with _Image.open(os.path.join(ROOT, path)) as im:
            mob, tab, desk = SL.widths_for(im.size[0])
        base = SL.out_base(path)
        for w in (mob, tab, desk):
            assert os.path.exists(os.path.join(ROOT, f"{base}-{w}.webp")), f"nema {base}-{w}.webp (pokreni alati/slike.py)"
        return (
            '<picture class="pic">'
            f'<source media="(max-width: 759px)" srcset="{base}-{mob}.webp" type="image/webp" />'
            f'<source media="(max-width: 1023px)" srcset="{base}-{tab}.webp" type="image/webp" />'
            f'<source srcset="{base}-{desk}.webp" type="image/webp" />'
            + tag + '</picture>'
        )
    return re.sub(r'<img [^>]*?src="(images/[^"]+)"[^>]*/>', repl, page_html)


# ---------------------------------------------------------------- SEO
import json as _json, datetime as _dt
from urllib.parse import quote as _quote

def bez_html(fname):
    # adresa strane bez „.html“ (server: .htaccess); naslovna je samo supremeandpro.me/
    return "" if fname == "index.html" else fname[:-5] if fname.endswith(".html") else fname

def canonical(fname):
    return f'    <link rel="canonical" href="{SITE_URL}{bez_html(fname)}" />\n'

_STRANE = r'(proizvodi|proizvod-[a-z0-9-]+|proizvod|boja-po-uzorku|o-nama|kontakt|porudzbina)'

def clean_links(html):
    """Linkovi i adrese na sajtu bez „.html“: href="proizvodi.html?x" -> href="proizvodi?x", index.html -> ./"""
    html = re.sub(r'((?:href|action)=")(?:\./)?index\.html', r'\1./', html)
    html = re.sub(r'((?:href|action)=")' + _STRANE + r'\.html', r'\1\2', html)
    html = re.sub(re.escape(SITE_URL) + r'index\.html', SITE_URL, html)
    html = re.sub('(' + re.escape(SITE_URL) + ')' + _STRANE + r'\.html', r'\1\2', html)
    return html

def ld_json(data):
    txt = _json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return '    <script type="application/ld+json">\n' + txt + "\n    </script>\n"

def abs_url(path):
    return SITE_URL + _quote(path)

# slike proizvoda u tri veličine (_alati/slike_proizvoda.py): u products.js je 800, pregledač bira 400/800/1200
PD_SIZES = "(max-width: 759px) 60vw, (max-width: 1023px) 45vw, 480px"

def img_size(path, w):
    return path.replace("images/proizvodi/800/", f"images/proizvodi/{w}/")

def img_attrs(path, sizes):
    if "images/proizvodi/800/" not in path:
        return f'src="{E(path)}"'
    srcset = ", ".join(f"{img_size(path, w)} {w}w" for w in (400, 800, 1200))
    return f'src="{E(path)}" srcset="{E(srcset)}" sizes="{E(sizes)}"'

# podaci o radnji za Google (adresa, telefon, radno vreme)
RADNJA = {
    "@context": "https://schema.org",
    "@type": "AutoPartsStore",
    "@id": SITE_URL + "#radnja",
    "name": "Supreme & Pro",
    "alternateName": ["Boje i lakovi Kico", "Supreme & Pro auto boje i lakovi"],
    "description": "Boje i lakovi za auta: auto boje, lakovi i oprema za farbanje auta u Podgorici. Pravljenje boja po uzorku.",
    "url": SITE_URL,
    "logo": abs_url("images/Supreme&Pro-logo.png"),
    "image": abs_url("images/og-image.png"),
    "telephone": "+382 67 725 776",
    "email": "info@supremeandpro.me",
    "address": {"@type": "PostalAddress", "streetAddress": "Dalmatinska 186, Tološi", "addressLocality": "Podgorica",
                "postalCode": "81000", "addressCountry": "ME"},
    "hasMap": MAPS,
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                   "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                   "opens": "08:00", "closes": "16:00"}],
    "areaServed": {"@type": "Country", "name": "Crna Gora"},
}

for fname, title, meta, scripts, main in PAGES:
    html = pictures(og(cg(head(title, meta, scripts) + header(ACTIVE.get(fname, fname)) + main + footer())))
    if fname not in ("proizvod.html", "404.html"):
        html = html.replace("</title>\n", "</title>\n" + canonical(fname), 1)
    if fname in ("index.html", "o-nama.html", "kontakt.html"):
        html = html.replace("  </head>", ld_json(RADNJA) + "  </head>", 1)
    html = share_urls(clean_links(html))
    if fname == "404.html":
        # sve adrese od korena sajta; skok na sadržaj bi sa <base> vodio na naslovnu, pa ga nema
        html = html.replace('<meta charset="UTF-8" />', '<meta charset="UTF-8" />\n    <base href="/" />', 1)
        html = html.replace('    <a class="skip-link" href="#sadrzaj">Preskoči na sadržaj</a>\n\n', "", 1)
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("napisano", fname, len(html))


# ---------------------------------------------------------------- posebna strana za svaki proizvod (za Google)
# Ime fajla: proizvod-<id>.html u korenu sajta. Sadržaj je već upisan u HTML (Google ga odmah vidi),
# a product.js ga posle zameni istom stranom sa izborom pakovanja i boje.
_src = open(os.path.join(ROOT, "scripts/products.js"), encoding="utf-8").read()
_a = _src.index("window.SP_PRODUCTS = [") + len("window.SP_PRODUCTS = [")
PRODUCTS = [_json.loads(l.strip().rstrip(",")) for l in _src[_a:_src.index("\n];", _a)].split("\n") if l.strip()]

def _js_obj(name):
    st = _src.index("window." + name + " = {")
    body = _src[st + len("window." + name + " = "):_src.index("};", st) + 1]
    return _json.loads(re.sub(r'([{,]\s*)([A-Za-z0-9_]+)\s*:', r'\1"\2":', body))

BRANDS, CATS = _js_obj("SP_BRANDS"), _js_obj("SP_CATEGORIES")
E = lambda t: _html.escape(str(t), quote=True)

def price_txt(n):
    if n == "provjeri":
        return "PROVJERI CIJENU"
    return (f"{n:.2f}".replace(".", ",") + " €") if isinstance(n, (int, float)) and n > 0 else "Na upit"

def price_of(p, si, ci):
    c = p["colors"][ci] if p.get("colors") else None
    if c and isinstance(c.get("prices"), list) and si < len(c["prices"]):
        return c["prices"][si]
    if c and "price" in c:
        return c["price"]
    return p["v"][si]["price"]

def first_img(p):
    c = p["colors"][0] if p.get("colors") else None
    if c and c.get("img"):
        return c["img"]
    return next((v["img"] for v in p["v"] if v.get("img")), "")

def short(t, n=150):
    t = " ".join(t.split())
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",.;:") + "…"

def product_page_url(p):
    return f"proizvod-{p['id']}.html"

# naziv izbora na kartici (products.js "opt"), isto kao OPTS u main.js
OPT_PLURAL = {"granulacija": "Granulacije", "velicina": "Veličine", "sirina": "Širine",
              "dimenzija": "Dimenzije", "model": "Modeli"}

def product_static(p, brand, cat1):
    img = first_img(p)
    sizes = [v["size"] for v in p["v"] if v.get("size")]
    p0 = price_of(p, 0, 0)
    rows = [("Proizvođač", brand), ("Kategorija", cat1), ("Šifra / naziv", p["name"])]
    if sizes:
        rows.append((OPT_PLURAL.get(p.get("opt"), "Pakovanja"), " · ".join(sizes)))
    if p.get("colors"):
        rows.append(("Boje", " · ".join(c["n"] for c in p["colors"])))
    own = p.get("colors") and any(isinstance(c.get("prices"), list) or "price" in c for c in p["colors"])
    for si, v in enumerate(p["v"]):
        if own:
            for ci, c in enumerate(p["colors"]):
                rows.append((f"Cijena ({v['size'] + ', ' if v.get('size') else ''}{c['n']})", price_txt(price_of(p, si, ci))))
        else:
            rows.append(("Cijena" + (f" ({v['size']})" if v.get("size") else ""), price_txt(v["price"])))
    media = f'<img id="pd-img" {img_attrs(img, PD_SIZES)} alt="{E(p["name"])}">' if img else '<span class="no-image"><span>Slika uskoro</span></span>'
    return (
        '<section class="container pd">'
        f'<div class="pd__gallery"><div class="pd__stage">{media}<span class="tag">{E(cat1)}</span></div></div>'
        '<div class="pd__info"><div class="stack" style="gap: 12px">'
        f'<div class="pd__meta"><span class="pd__brand">{E(brand)}</span>'
        f'<a class="tag" href="proizvodi.html?kategorija={_quote(p["cat"])}">{E(cat1)}</a></div>'
        f'<h1 class="pd__title">{E(p["name"])}</h1>'
        + (f'<p class="pd__desc">{E(p["desc"])}</p>' if p.get("desc") else "") +
        '</div><div class="buy"><div class="buy__price"><div class="price-block">'
        f'<span class="price-label">{"Maloprodajna cijena" if price_txt(p0) != "Na upit" else "Cijena"}</span>'
        f'<span class="price">{price_txt(p0)}</span></div></div>'
        '<p class="buy__note">Pozovite nas: <a href="tel:+38267725776">+382 67 725 776</a></p></div></div></section>'
        '<section class="container pd-details">'
        '<div class="panel panel--opis"><h2 class="title-md">O <em>proizvodu</em></h2>'
        f'<p>{E(p.get("desc") or "Za više informacija o ovom proizvodu pošaljite nam upit ili nas pozovite.")}</p></div>'
        '<div class="panel panel--spec"><h2 class="title-md">Specifikacija</h2><table class="spec-table"><tbody>'
        + "".join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td></tr>' for a, b in rows) +
        "</tbody></table></div></section>"
    )

def product_ld(p, brand, cat1, url):
    d = {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "sku": p["id"],
         "brand": {"@type": "Brand", "name": brand}, "category": cat1, "url": url}
    if p.get("desc"):
        d["description"] = p["desc"]
    imgs = []
    for v in p["v"]:
        if v.get("img") and abs_url(img_size(v["img"], 1200)) not in imgs:
            imgs.append(abs_url(img_size(v["img"], 1200)))
    for c in p.get("colors", []):
        if c.get("img") and abs_url(img_size(c["img"], 1200)) not in imgs:
            imgs.append(abs_url(img_size(c["img"], 1200)))
    if imgs:
        d["image"] = imgs
    prices = sorted({price_of(p, si, ci) for si in range(len(p["v"])) for ci in range(max(1, len(p.get("colors", []))))
                     if isinstance(price_of(p, si, ci), (int, float)) and price_of(p, si, ci) > 0})
    seller = {"@type": "Organization", "name": "Supreme & Pro"}
    if len(prices) == 1:
        d["offers"] = {"@type": "Offer", "price": f"{prices[0]:.2f}", "priceCurrency": "EUR", "url": url, "seller": seller}
    elif prices:
        d["offers"] = {"@type": "AggregateOffer", "lowPrice": f"{prices[0]:.2f}", "highPrice": f"{prices[-1]:.2f}",
                       "offerCount": len(prices), "priceCurrency": "EUR", "url": url, "seller": seller}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Početna", "item": SITE_URL},
        {"@type": "ListItem", "position": 2, "name": "Katalog", "item": SITE_URL + "proizvodi.html"},
        {"@type": "ListItem", "position": 3, "name": cat1, "item": SITE_URL + "proizvodi.html?kategorija=" + _quote(p["cat"])},
        {"@type": "ListItem", "position": 4, "name": p["name"], "item": url}]}
    return ld_json(d) + ld_json(crumbs)

# stare posebne strane proizvoda koje više ne postoje se brišu
_ids = {p["id"] for p in PRODUCTS}
for f in os.listdir(ROOT):
    if f.startswith("proizvod-") and f.endswith(".html") and f[len("proizvod-"):-5] not in _ids:
        os.remove(os.path.join(ROOT, f))

for p in PRODUCTS:
    brand = BRANDS.get(p["brand"], p["brand"])
    cat1 = CATS.get(p["cat"], [p["cat"], p["cat"]])[1]
    fname = product_page_url(p)
    url = SITE_URL + bez_html(fname)
    title = f'{p["name"]}, {brand} | Supreme & Pro'
    if p.get("desc"):
        desc = short(p["desc"], 120) + f" {brand}, Supreme & Pro Podgorica."
    else:
        desc = f'{p["name"]} ({brand}), {cat1.lower()}. Auto boje, lakovi i oprema za farbanje auta, Supreme & Pro Podgorica.'
    img = first_img(p)
    meta = (
        '    <meta name="description" content="@@DESC@@" />\n'
        '    <meta property="og:title" content="@@TITLE@@" />\n'
        '    <meta property="og:description" content="@@DESC@@" />\n'
        '    <meta property="og:type" content="product" />\n'
        f'    <meta property="og:url" content="{url}" />\n'
        '    <meta property="og:site_name" content="Supreme &amp; Pro" />\n'
        f'    <meta property="og:image" content="{abs_url(img_size(img, 1200)) if img else SITE_URL + "images/og-image.png"}" />\n'
        '    <meta name="twitter:card" content="summary_large_image" />'
    )
    main = product_main.replace('<div id="product-root"></div>', f'<div id="product-root" data-id="{E(p["id"])}">@@STATIC@@</div>')
    html = pictures(og(cg(head("@@TITLE@@", meta, ["products.js", "main.js", "product.js"]) + header("proizvodi.html") + main + footer())))
    html = (html.replace("@@TITLE@@", E(title)).replace("@@DESC@@", E(desc))
                .replace("@@STATIC@@", product_static(p, brand, cat1)))
    html = html.replace("</title>\n", "</title>\n" + canonical(fname), 1)
    html = html.replace("  </head>", product_ld(p, brand, cat1, url) + "  </head>", 1)
    html = share_urls(clean_links(html))
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
print("napisano strana proizvoda:", len(PRODUCTS))

# ---------------------------------------------------------------- sitemap.xml i robots.txt
_today = _dt.date.today().isoformat()
_urls = [SITE_URL] + [SITE_URL + bez_html(f) for f in ("proizvodi.html", "boja-po-uzorku.html", "o-nama.html", "kontakt.html")]
_urls += [SITE_URL + bez_html(product_page_url(p)) for p in PRODUCTS]
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in _urls:
        f.write(f"  <url><loc>{E(u)}</loc><lastmod>{_today}</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
print("napisano sitemap.xml (", len(_urls), "adresa) i robots.txt")

# ---------------------------------------------------------------- .htaccess (adrese bez .html na serveru)
HTACCESS = """# Supreme & Pro: adrese strana bez .html (supremeandpro.me/proizvodi umesto /proizvodi.html)
# Pravi ga _alati/build.py. Ovaj fajl MORA na server (u isti folder gde je index.html).
Options -MultiViews
DirectoryIndex index.html
ErrorDocument 404 /404.html
RewriteEngine On

# stare adrese sa .html trajno vode na nove (i Google ih tako upamti)
RewriteCond %{THE_REQUEST} \\s/+index\\.html[\\s?] [NC]
RewriteRule ^ / [R=301,L]
RewriteCond %{THE_REQUEST} \\s/+([^?\\s]+?)\\.html[\\s?] [NC]
RewriteRule ^ /%1 [R=301,L,NE]

# adresa bez .html otvara odgovarajući .html fajl
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{REQUEST_FILENAME}.html -f
RewriteRule ^(.+?)/?$ $1.html [L]
"""
with open(os.path.join(ROOT, ".htaccess"), "w", encoding="utf-8") as f:
    f.write(HTACCESS)
print("napisano .htaccess")
