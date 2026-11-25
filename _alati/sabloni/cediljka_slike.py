# Papirne cediljke za boju: prazna ChatGPT cediljka (sablon-cediljka.webp, bez loga) + mikroni, savijeno po kupi.
# Koristi se za sve cediljke koje nemaju svoju pravu sliku (Mirka 125µ ima svoju: mirka-cediljka.png).
# Pokretanje iz korena projekta: python3 _alati/sabloni/cediljka_slike.py
import json, subprocess

S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
# kupa: sredina x 628, ivica se širi 0,64 px po px visine; donja ivica papira je elipsa (savijenost / poluprečnik = 0,37).
# Za red na y 870 krug kupe ima poluprečnik ~305, krajevi reda su ~113 px viši od sredine.
CYL = {"cx": 628, "r": 305, "b": [[800, 113], [950, 113]]}

JOBS = [
    ("190 MICRON", 'cediljka-190-micron.webp'),
]

if __name__ == '__main__':
    for tekst, out in JOBS:
        spec = {"lines": [[tekst, B, 66, [32, 32, 32], 870, 628, 420]], "band": [800, 950], "shade": False, "cyl": CYL}
        subprocess.run(['python3', S + 'sablon_tekst.py', S + 'sablon-cediljka.webp', OUT + out, json.dumps(spec)], check=True)
