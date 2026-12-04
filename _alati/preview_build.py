# Pravi kopiju sajta za pregled na claude.ai (bezbedna imena slika, glavna strana bez sopstvenog doctype/html/head/body).
import re, os, json, shutil, html, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]
pages = ['index.html', 'proizvodi.html', 'proizvod.html', 'boja-po-uzorku.html', 'o-nama.html', 'kontakt.html', 'porudzbina.html']
os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'scripts'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'styles'), exist_ok=True)

prod = open(os.path.join(ROOT, 'scripts/products.js'), encoding='utf-8').read()
refs = set(re.findall(r'"img": "([^"]+)"', prod))
for p in pages:
    t = open(os.path.join(ROOT, p), encoding='utf-8').read()
    for m in re.findall(r'src="(images/[^"]+)"', t):
        refs.add(html.unescape(m))
refs.discard('')

actual = {}
for d, _, fs in os.walk(os.path.join(ROOT, 'images')):
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/')
        actual[rel.lower()] = rel

mapping, used, new_imgs = {}, set(), []
for r in sorted(refs):
    real = r if os.path.exists(os.path.join(ROOT, r)) else actual.get(r.lower())
    if real is None:
        print('NE POSTOJI:', r)
        continue
    name, ext = os.path.splitext(os.path.basename(real))
    stem = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
    s, i = stem + ext.lower(), 2
    while s in used:
        s = f'{stem}-{i}{ext.lower()}'
        i += 1
    used.add(s)
    mapping[r] = 'img/' + s
    dst = os.path.join(OUT, 'img', s)
    if not os.path.exists(dst):
        new_imgs.append('img/' + s)
    shutil.copyfile(os.path.join(ROOT, real), dst)

prod2 = re.sub(r'"img": "([^"]+)"', lambda m: '"img": "' + mapping.get(m.group(1), m.group(1)) + '"', prod)
open(os.path.join(OUT, 'scripts/products.js'), 'w', encoding='utf-8').write(prod2)
for f in ['main.js', 'home.js', 'catalog.js', 'product.js', 'porudzbina.js']:
    shutil.copyfile(os.path.join(ROOT, 'scripts', f), os.path.join(OUT, 'scripts', f))
# pregled: adrese sa .html (nema .htaccess), a posebnih strana proizvoda nema, pa kartice vode na proizvod.html?id=
mj = open(os.path.join(OUT, 'scripts/main.js'), encoding='utf-8').read()
mj = mj.replace('var EXT = "";', 'var EXT = ".html";')
mj = mj.replace('return page("proizvod-" + encodeURIComponent(p.id));', 'return page("proizvod") + "?id=" + encodeURIComponent(p.id);')
assert '.html' in mj and 'page("proizvod") + "?id="' in mj, 'main.js se promenio: proveri preview_build.py'
open(os.path.join(OUT, 'scripts/main.js'), 'w', encoding='utf-8').write(mj)
shutil.copyfile(os.path.join(ROOT, 'styles/main.css'), os.path.join(OUT, 'styles/main.css'))

for p in pages:
    t = open(os.path.join(ROOT, p), encoding='utf-8').read()
    t = re.sub(r'src="(images/[^"]+)"', lambda m: 'src="' + mapping[html.unescape(m.group(1))] + '"', t)
    t = t.replace('    <meta property="og:image" content="./images/Supreme&amp;pro.png" />\n', '')
    t = re.sub(r'    <link rel="(icon|apple-touch-icon|canonical)"[^\n]*\n', '', t)
    t = re.sub(r'    <meta http-equiv="Content-Security-Policy"[^\n]*\n', '', t)  # pregled na claude.ai ima svoju zaštitu
    t = re.sub(r'<source [^>]*/>', '', t)  # u pregledu se koristi original (manje verzije su samo na sajtu)
    t = re.sub(r' (?:srcset|sizes)="[^"]*"', '', t)  # slike proizvoda: u pregledu samo jedna veličina
    t = re.sub(r'((?:href|action)=")\./(["#?])', r'\1index.html\2', t)  # linkovi bez .html -> sa .html
    t = re.sub(r'((?:href|action)=")(proizvodi|proizvod|boja-po-uzorku|o-nama|kontakt|porudzbina)([?#"])', r'\1\2.html\3', t)
    if p == 'index.html':
        t = re.sub(r'<title>[^<]*</title>', '<title>Supreme &amp; Pro</title>', t, count=1)
        t = re.sub(r'^<!DOCTYPE html>\s*<html[^>]*>\s*<head>\s*', '', t)
        t = re.sub(r'^\s*<meta charset="UTF-8" />\s*\n', '', t)
        t = t.replace('    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n', '')
        t = t.replace('  </head>\n  <body>\n', '').replace('  </body>\n</html>\n', '')
    open(os.path.join(OUT, p), 'w', encoding='utf-8').write(t)

print('slika:', len(mapping), '| novih slika:', new_imgs)
