# Pravi _alati/proizvodi.xlsx iz scripts/products.js: spisak proizvoda, oznaka da li ima sliku i cijena.
# Pokretanje: python3 _alati/napravi_excel.py
import json, os, re, datetime
from openpyxl import Workbook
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
INPUT_FILL = PatternFill('solid', fgColor='FFF2B3')
GREY = '6B7280'
PRICE_FMT = '#,##0.00 "€"'

brand_label = lambda k: BRANDS.get(k, k)
order = {p['id']: i for i, p in enumerate(products)}
products_sorted = sorted(products, key=lambda p: (p['brand'] == 'ostalo', brand_label(p['brand']).lower(), order[p['id']]))

wb = Workbook()
wp = wb.active
wp.title = 'Proizvodi'

TITLES = ['Proizvođač', 'Naziv', 'Pakovanje', 'Boje', 'Kategorija', 'Ima sliku?', 'Cijena (€)', 'Napomena', 'Šifra (ne mijenjati)']
WIDTHS = [13, 34, 12, 24, 15, 11, 12, 30, 30]
for i, (t, w) in enumerate(zip(TITLES, WIDTHS), 1):
    c = wp.cell(row=1, column=i, value=t)
    c.font = Font(name=FONT, bold=True, color='FFFFFF', size=10)
    c.fill = PatternFill('solid', fgColor='1F2A37')
    c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    c.border = BORDER
    wp.column_dimensions[get_column_letter(i)].width = w
wp.row_dimensions[1].height = 30
wp.freeze_panes = 'A2'

r = 2
for p in products_sorted:
    for v in p['v']:
        has_img = bool(v.get('img') or any(x.get('img') for x in p['v']))
        vals = [brand_label(p['brand']), p['name'], v['size'] or '',
                ', '.join(c['n'] for c in p.get('colors', [])), CATS.get(p['cat'], p['cat']),
                'Ima' if has_img else 'Nema', ('PROVJERI CIJENU' if v['price'] == 'provjeri' else v['price']) if v['price'] is not None else 'na upit', None, p['id']]
        for col, val in enumerate(vals, 1):
            c = wp.cell(row=r, column=col, value=val)
            c.border = BORDER
            c.font = Font(name=FONT, size=10)
            c.alignment = Alignment(vertical='center')
        wp.cell(row=r, column=6).alignment = Alignment(horizontal='center', vertical='center')
        pc = wp.cell(row=r, column=7)
        pc.number_format = PRICE_FMT
        pc.alignment = Alignment(horizontal='right', vertical='center')
        pc.font = Font(name=FONT, size=10, bold=True, color='0000FF' if v['price'] is not None else GREY,
                       italic=v['price'] is None)
        for col in (7, 8):
            wp.cell(row=r, column=col).fill = INPUT_FILL
        wp.cell(row=r, column=9).font = Font(name=FONT, size=8, color=GREY)
        r += 1
LAST = r - 1
wp.auto_filter.ref = f'A1:{get_column_letter(len(TITLES))}{LAST}'
rng = f'F2:F{LAST}'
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
wu = wb.create_sheet('Uputstvo')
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
rows = [('Ukupno redova', f'=COUNTA(Proizvodi!I2:I{LAST})'),
        ('Bez slike', f'=COUNTIF(Proizvodi!F2:F{LAST},"Nema")'),
        ('Bez cijene (na upit)', f'=COUNTIF(Proizvodi!G2:G{LAST},"na upit")')]
for i, (lab, f) in enumerate(rows, 4):
    put(f'A{i}', lab)
    c = put(f'B{i}', f, bold=True)
    c.number_format = '0'
    c.alignment = Alignment(horizontal='right')
notes = ['Cijenu mijenjate direktno u koloni „Cijena (€)“ (žuto). Samo broj, npr. 12,50.',
         'Ne mijenjajte kolonu „Šifra“ — po njoj se izmjene vraćaju na sajt.']
for i, s in enumerate(notes, 8):
    put(f'A{i}', s)

wb.save(OUT)
print('sačuvano', OUT, '| redova:', LAST - 1)
