# Prevod teksta sajta na crnogorski (ijekavica). Ne koristi se za podatke o proizvodima.
import re
WORDS = {
    'cena': 'cijena',
    'cene': 'cijene',
    'ceni': 'cijeni',
    'cenu': 'cijenu',
    'cenom': 'cijenom',
    'cenama': 'cijenama',
    'vreme': 'vrijeme',
    'mesto': 'mjesto',
    'mestu': 'mjestu',
    'mesta': 'mjesta',
    'deo': 'dio',
    'delu': 'dijelu',
    'dela': 'dijela',
    'pre': 'prije',
    'primer': 'primjer',
    'ceo': 'cijeli',
    'bela': 'bijela',
    'mešamo': 'miješamo',
    'mešanje': 'miješanje',
    'gde': 'gdje',
    'ovde': 'ovdje',
    'nalepnici': 'naljepnici',
    'proveriti': 'provjeriti',
    'evrima': 'eurima',
    'bezbednosni': 'bezbjednosni',
    'ponedeljak': 'ponedjeljak',
    'sreda': 'srijeda',
    'nedelja': 'nedjelja',
    'promena': 'promjena',
    'obezbeđuje': 'obezbjeđuje',
    'promenu': 'promjenu',
    'namjenjen': 'namijenjen',
    'namjenjeno': 'namijenjeno',
    'namenjen': 'namijenjen',
    'namenjena': 'namijenjena',
    'namenjeno': 'namijenjeno',
    'namenski': 'namjenski',
    'razređivač': 'razrjeđivač',
    'razređivači': 'razrjeđivači',
    'razređivača': 'razrjeđivača',
    'razređivanje': 'razrjeđivanje',
    'razređivače': 'razrjeđivače',
    'razređivačem': 'razrjeđivačem',
    'sprečava': 'sprječava',
    'cediljka': 'cjediljka',
    'delova': 'djelova',
    'delove': 'djelove',
    'seče': 'siječe',
    'sečenje': 'sječenje',
    'ravnomerno': 'ravnomjerno',
    'ravnomeran': 'ravnomjeran',
    'ravnomernog': 'ravnomjernog',
    'ravnomernu': 'ravnomjernu',
    'lepljenja': 'lijepljenja',
    'mešanja': 'miješanja',
    'lepka': 'ljepka',
    'vek': 'vijek',
    'samolepljivi': 'samoljepljivi',
    'primenu': 'primjenu',
    'nežna': 'nježna',
}
PAT = re.compile(r'\b(' + '|'.join(sorted(WORDS, key=len, reverse=True)) + r')\b', re.IGNORECASE)

def _case(src, dst):
    if src.isupper() and len(src) > 1:
        return dst.upper()
    if src[0].isupper():
        return dst[0].upper() + dst[1:]
    return dst

def cg(text):
    return PAT.sub(lambda m: _case(m.group(0), WORDS[m.group(0).lower()]), text)

if __name__ == '__main__':
    import sys
    for f in sys.argv[1:]:
        t = open(f, encoding='utf-8').read()
        n = cg(t)
        open(f, 'w', encoding='utf-8').write(n)
        print(f, 'izmena:', len(PAT.findall(t)))
