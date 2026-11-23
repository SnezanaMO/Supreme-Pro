# Pravi Sprint slike proizvoda iz praznih šablona (tekst savijen po valjku limenke).
# Pokretanje iz korena projekta: python3 _alati/sabloni/sprint_slike.py
import json, subprocess

B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
S = '_alati/sabloni/'
OUT = 'images/proizvodi/'
K = [38, 38, 40]; G = [70, 75, 80]

# kit limenka: raspored kao na originalnoj Sprint etiketi
# levo dole ispod pruga: šifra i težina; desno ispod oznake PUTTY: naziv i prevod
CYL_KIT = {"cx": 632.5, "r": 474.5, "b": [[755, 127], [1216, 194]]}
def kit(code, name, sub, kg):
    L = [[code, B, 72, K, 1078, 430, 220], [kg, B, 30, K, 1136, 430], [name, B, 30, K, 1010, 870, 370]]
    if sub:
        L.append([sub, R, 22, G, 1045, 870, 360])
    return ('sablon-sprint-kit.webp', CYL_KIT, L)

JOBS = {
    'sprint-kit-s99.webp': kit("S99", "UNISOFT PUTTY WHITE", "Light Putty · Leichte Spachtelmasse", "1,35 kg"),
    'sprint-kit-sc9.webp': kit("SC9", "SPS CREAMY PUTTY YELLOW", None, "2 kg"),
    'sprint-kit-p50.webp': kit("P50", "FIBERGLASS PUTTY", None, "2,5 kg"),
}

if __name__ == '__main__':
    for out, (tpl, cyl, lines) in JOBS.items():
        spec = {"lines": lines, "band": [900, 1150], "shade": False, "cyl": cyl}
        subprocess.run(['python3', S + 'sablon_tekst.py', S + tpl, OUT + out, json.dumps(spec, ensure_ascii=False)], check=True)
