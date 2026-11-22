import json, subprocess, sys
import os
S = os.path.dirname(os.path.abspath(__file__))
B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
CX = 627
os.makedirs(f'{S}/izlaz', exist_ok=True)
def make(out, num, name, sub, eng, size):
    lines = [
        [num, B, 124, [24, 24, 24], 682, CX, 300],
        [name, B, 40, [240, 240, 240], 852, CX, 320],
        [sub, R, 28, [222, 222, 222], 894, CX, 320],
        [eng, R, 21, [180, 180, 180], 936, CX, 300],
        [size, B, 46, [240, 240, 240], 1108, CX],
    ]
    spec = {"lines": lines, "band": [810, 1150]}
    subprocess.run(['python3', f'{S}/sablon_tekst.py', f'{S}/sablon-4cr-flasa.webp', f'{S}/izlaz/{out}', json.dumps(spec)], check=True)
for boja, de, en in [('bijela', 'weiß', 'white'), ('siva', 'grau', 'grey'), ('crna', 'schwarz', 'black')]:
    make(f'4cr-flasa-5400-{boja}.webp', '5400', 'Steinschlagschutz', f'überlackierbar – {de}', f'Stone Chip Protection paintable {en}', '1000 ml')
make('4cr-flasa-5300.webp', '5300', 'Hohlraumkonservierung', 'braun', 'Cavity Protection brown', '1000 ml')
