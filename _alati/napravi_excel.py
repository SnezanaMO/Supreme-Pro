# Pravi _alati/proizvodi.xlsx iz scripts/products.js: spisak proizvoda sa sličicom, oznakom slike i cijenom.
# Pokretanje: python3 _alati/napravi_excel.py
import io, json, os, re, datetime
from PIL import Image as PILImage
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import TwoCellAnchor, AnchorMarker
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_alati', 'proizvodi.xlsx')

src = open(os.path.join(ROOT, 'scripts', 'products.js'), encoding='utf-8').read()
start = src.index('window.SP_PRODUCTS = [') + len('window.SP_PRODUCTS = [')
end = src.index('\n];', start)
products = [json.loads(l.strip().rstrip(',')) for l in src[start:end].strip('\n').split('\n')]


def js_object(name):
    m = re.search(r'window\.' + name + r' = \{(.*?)\};', src, re.S)
    pairs = re.findall(r'"?([\w ]+)"?\s*:\s*(?:\["([^"]+)"|"([^"]+)")', m.group(1))
    return {k.strip(): a or b for k, a, b in pairs}


BRANDS = js_object('SP_BRANDS')
CATS = js_object('SP_CATEGORIES')

FONT = 'Arial'
GRID = Side(style='thin', color='D9DCE1')
BORDER = Border(left=GRID, right=GRID, top=GRID, bottom=GRID)
HEAD_FILL = PatternFill('solid', fgColor='1F2A37')
INPUT_FILL = PatternFill('solid', fgColor='FFF2B3')
GREY = '6B7280'
PRICE_FMT = '#,##0.00 "€"'
THUMB = 76   # sličica u px
ROW_H = 62   # visina reda u pt

_cache = {}


def thumb(path):
    if path not in _cache:
        im = PILImage.open(os.path.join(ROOT, path)).convert('RGBA')
        bg = PILImage.new('RGBA', im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        im = bg.convert('RGB')
        bbox = PILImage.eval(im, lambda v: 255 - v).getbbox()
        if bbox:
            im = im.crop(bbox)
        im.thumbnail((THUMB, THUMB), PILImage.LANCZOS)
        canvas = PILImage.new('RGB', (THUMB, THUMB), (255, 255, 255))
        canvas.paste(im, ((THUMB - im.size[0]) // 2, (THUMB - im.size[1]) // 2))
        buf = io.BytesIO()
        canvas.save(buf, 'PNG', optimize=True)
        _cache[path] = buf.getvalue()
    return io.BytesIO(_cache[path])


def place_image(ws, path, row, col):
    img = XLImage(thumb(path))
    img.width = img.height = THUMB
    off = 4 * 9525  # slika se pomjera i sakriva zajedno sa redom (filter, sortiranje)
    img.anchor = TwoCellAnchor(editAs='twoCell',
                               _from=AnchorMarker(col=col - 1, colOff=off, row=row - 1, rowOff=off),
                               to=AnchorMarker(col=col - 1, colOff=off + THUMB * 9525, row=row - 1, rowOff=off + THUMB * 9525))
    ws.add_image(img)


brand_label = lambda k: BRANDS.get(k, k)
order = {p['id']: i for i, p in enumerate(products)}
products_sorted = sorted(products, key=lambda p: (p['brand'] == 'ostalo', brand_label(p['brand']).lower(), order[p['id']]))

wb = Workbook()
wu = wb.active
wu.title = 'Uputstvo'
wp = wb.create_sheet('Proizvodi')

TITLES = ['Slika', 'Proizvođač', 'Naziv', 'Pakovanje', 'Boje', 'Kategorija', 'Ima sliku?',
          'Cijena (€)', 'Napomena', 'Šifra (ne mijenjati)']
WIDTHS = [12, 13, 30, 12, 22, 15, 11, 12, 30, 22]
for i, (t, w) in enumerate(zip(TITLES, WIDTHS), 1):
    c = wp.cell(row=1, column=i, value=t)
    c.font = Font(name=FONT, bold=True, color='FFFFFF', size=10)
    c.fill = HEAD_FILL
    c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    c.border = BORDER
    wp.column_dimensions[get_column_letter(i)].width = w
wp.row_dimensions[1].height = 30
wp.freeze_panes = 'A2'

r = 2
for p in products_sorted:
    for v in p['v']:
        img = v.get('img') or next((x['img'] for x in p['v'] if x.get('img')), '')
        vals = [None, brand_label(p['brand']), p['name'], v['size'] or '',
                ', '.join(c['n'] for c in p.get('colors', [])), CATS.get(p['cat'], p['cat']),
                'Ima' if img else 'Nema', v['price'] if v['price'] is not None else 'na upit', None, p['id']]
        wp.row_dimensions[r].height = ROW_H
        for col, val in enumerate(vals, 1):
            c = wp.cell(row=r, column=col, value=val)
            c.border = BORDER
            c.font = Font(name=FONT, size=10)
            c.alignment = Alignment(vertical='center', wrap_text=True)
        wp.cell(row=r, column=3).font = Font(name=FONT, size=10, bold=True)
        wp.cell(row=r, column=7).alignment = Alignment(horizontal='center', vertical='center')
        pc = wp.cell(row=r, column=8)
        pc.number_format = PRICE_FMT
        pc.alignment = Alignment(horizontal='right', vertical='center')
        for col in (8, 9):
            wp.cell(row=r, column=col).fill = INPUT_FILL
        pc.font = Font(name=FONT, size=10, bold=True, color='0000FF' if v['price'] is not None else GREY,
                       italic=v['price'] is None)
        wp.cell(row=r, column=10).font = Font(name=FONT, size=8, color=GREY)
        if img:
            place_image(wp, img, r, 1)
        r += 1
LAST = r - 1
wp.auto_filter.ref = f'A1:{get_column_letter(len(TITLES))}{LAST}'
rng = f'G2:G{LAST}'
wp.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Nema"'],
                              fill=PatternFill('solid', fgColor='FFC7CE'), font=Font(name=FONT, color='9C0006', bold=True)))
wp.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Ima"'],
                              fill=PatternFill('solid', fgColor='D7F0DD'), font=Font(name=FONT, color='1E6B34')))
wp.page_setup.orientation = 'landscape'
wp.page_setup.fitToWidth = 1
wp.page_setup.fitToHeight = 0
wp.sheet_properties.pageSetUpPr.fitToPage = True
wp.print_title_rows = '1:1'

# Uputstvo
wu.sheet_view.showGridLines = False
wu.column_dimensions['A'].width = 40
wu.column_dimensions['B'].width = 10


def put(cell, val, **f):
    c = wu[cell]
    c.value = val
    c.font = Font(name=FONT, **({'size': 10} | f))
    return c


put('A1', 'Supreme & Pro — proizvodi sa sajta', size=16, bold=True)
put('A2', 'Stanje na dan ' + datetime.date.today().strftime('%d.%m.%Y.'), color=GREY)
rows = [('Ukupno redova', f'=COUNTA(Proizvodi!J2:J{LAST})'),
        ('Bez slike', f'=COUNTIF(Proizvodi!G2:G{LAST},"Nema")'),
        ('Bez cijene (na upit)', f'=COUNTIF(Proizvodi!H2:H{LAST},"na upit")')]
for i, (lab, f) in enumerate(rows, 4):
    put(f'A{i}', lab)
    c = put(f'B{i}', f, bold=True)
    c.number_format = '0'
    c.alignment = Alignment(horizontal='right')
notes = ['Cijenu mijenjate direktno u koloni „Cijena (€)“ (žuto). Samo broj, npr. 12,50.',
         'Ne mijenjajte kolonu „Šifra“ — po njoj se izmjene vraćaju na sajt.']
for i, s in enumerate(notes, 8):
    put(f'A{i}', s)

wb.move_sheet('Proizvodi', offset=-1)
wb.active = 0
wb.save(OUT)
print('sačuvano', OUT, '| redova:', LAST - 1)
