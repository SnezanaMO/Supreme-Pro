# forma-mail: prima POST /posalji od nginx-a i salje mejl preko SMTP-a (port 587, STARTTLS).
# Samo standardna biblioteka Pythona. Slusa samo na 127.0.0.1.
# Podesavanja: /etc/forma-mail/<sajt>.conf (chmod 600), jedan fajl po sajtu.

import configparser
import html
import json
import os
import re
import smtplib
import ssl
import sys
import threading
import unicodedata
from email.headerregistry import Address
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ADRESA = "127.0.0.1"
PORT = 8790
PUTANJA = "/posalji"
FOLDER = "/etc/forma-mail"
NAJVISE_BAJTOVA = 65536      # nginx svakako propusta manje (client_max_body_size)
NAJVISE_ISTOVREMENO = 4      # najvise istovremenih slanja
SMTP_TIMEOUT = 20
NAJVISE_SLIKA = 60           # najvise sličica u jednom mejlu
NAJVISE_BAJTOVA_SLIKE = 150000
OBAVEZNA = ("ime", "telefon")
SKRIVENO_POLJE = "website"   # honeypot: covek ga ne vidi, bot ga popuni
POLJE_VREME = "vreme"        # milisekunde od otvaranja stranice do slanja

KONTROLNI = re.compile(r"[\x00-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]")
KONTROLNI_OSIM_REDA = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]")
TELEFON = re.compile(r"\+?[0-9]{6,15}")
TELEFON_UKRASI = re.compile(r"[ \-/.()]")
EMAIL = re.compile(
    r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}"
)
IME_SAJTA = re.compile(r"[a-z0-9.-]{1,100}")
BOJA = re.compile(r"#[0-9a-fA-F]{6}")
STAVKA = re.compile(r"(\d{1,4}) ?[×x]\s+(\S.*)")
# sličica uz stavku: samo putanja na istom sajtu (bez "..", samo slova, brojevi, / _ . -).
# Sličica se UGRAĐUJE u mejl (prilog sa Content-ID), čita se iz fascikle sajta na disku
# (koren u .conf, podrazumevano /var/www/<sajt>/html), pa je programi za poštu prikazuju odmah.
SLIKA = re.compile(r"Slika: (/(?![/.])(?!.*(?:\.\.|//))[A-Za-z0-9/_.-]{1,200}\.(?:jpg|png|webp))")


def zapisi(poruka):
    # ide u journald; nikad ne upisujemo podatke iz forme
    print(poruka, file=sys.stderr, flush=True)


def ocisti_red(tekst):
    # jedan red: bez novih redova i kontrolnih znakova
    tekst = unicodedata.normalize("NFC", tekst)
    tekst = tekst.replace("\u2028", " ").replace("\u2029", " ")
    tekst = KONTROLNI.sub(" ", tekst)
    return " ".join(tekst.split())


def ocisti_tekst(tekst):
    # duzi tekst: novi redovi dozvoljeni, ostali kontrolni znakovi ne
    tekst = unicodedata.normalize("NFC", tekst)
    tekst = tekst.replace("\r\n", "\n").replace("\r", "\n")
    tekst = tekst.replace("\u2028", "\n").replace("\u2029", "\n").replace("\t", " ")
    tekst = KONTROLNI_OSIM_REDA.sub("", tekst)
    redovi = [red.rstrip() for red in tekst.split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(redovi)).strip()


def domen(adresa):
    return adresa.rsplit("@", 1)[-1].lower()


def ucitaj_sajt(putanja):
    stat = os.stat(putanja)
    if stat.st_mode & 0o077:
        raise ValueError("fajl mora imati chmod 600")
    cp = configparser.ConfigParser(interpolation=None)
    cp.optionxform = str
    with open(putanja, encoding="utf-8") as fajl:
        cp.read_file(fajl)
    f = cp["forma"]
    sajt = {
        "server": f["server"].strip(),
        "port": int(f.get("port", "587")),
        "korisnik": f["korisnik"].strip(),
        "lozinka": f["lozinka"],
        "posiljalac": f["posiljalac"].strip(),
        "primalac": f["primalac"].strip(),
        "naslov": ocisti_red(f.get("naslov", "Poruka sa sajta")),
        "dugo_polje": f.get("dugo_polje", "poruka").strip(),
        "min_sekundi": float(f.get("min_sekundi", "3")),
        "boja": f.get("boja", "#c8963e").strip(),
        "koren": f.get("koren", "").strip(),
        "polja": {},
    }
    if not BOJA.fullmatch(sajt["boja"]):
        raise ValueError("boja mora biti u obliku #c8963e")
    for adresa in (sajt["posiljalac"], sajt["primalac"]):
        if not EMAIL.fullmatch(adresa):
            raise ValueError("neispravna adresa: " + adresa)
    if domen(sajt["posiljalac"]) != domen(sajt["primalac"]):
        raise ValueError("posiljalac i primalac moraju biti na istom domenu")
    for ime, vrednost in cp["polja"].items():
        duzina, _, naziv = vrednost.partition(",")
        sajt["polja"][ime] = (int(duzina), ocisti_red(naziv) or ime)
    for ime in OBAVEZNA:
        if ime not in sajt["polja"]:
            raise ValueError("u [polja] nedostaje: " + ime)
    if sajt["dugo_polje"] not in sajt["polja"]:
        sajt["dugo_polje"] = ""
    return sajt


def ucitaj_sve():
    sajtovi = {}
    for ime_fajla in sorted(os.listdir(FOLDER)):
        if not ime_fajla.endswith(".conf"):
            continue
        ime = ime_fajla[:-5]
        if not IME_SAJTA.fullmatch(ime):
            zapisi("preskacem fajl sa neispravnim imenom: " + ime_fajla)
            continue
        try:
            sajtovi[ime] = ucitaj_sajt(os.path.join(FOLDER, ime_fajla))
        except Exception as e:
            sys.exit("greska u " + ime_fajla + ": " + str(e))
    if not sajtovi:
        sys.exit("nema nijednog fajla podesavanja u " + FOLDER)
    return sajtovi


class Odbijeno(Exception):
    pass


def proveri(sajt, podaci):
    if not isinstance(podaci, dict):
        raise Odbijeno("neispravan zahtev")
    dozvoljena = set(sajt["polja"]) | {SKRIVENO_POLJE, POLJE_VREME}
    for kljuc, vrednost in podaci.items():
        if kljuc not in dozvoljena:
            raise Odbijeno("nepoznato polje")
        if not isinstance(vrednost, (str, int)) or isinstance(vrednost, bool):
            raise Odbijeno("neispravan zahtev")

    if str(podaci.get(SKRIVENO_POLJE, "")).strip():
        return None  # bot: pravimo se da je poslato

    vreme = str(podaci.get(POLJE_VREME, ""))
    if not re.fullmatch(r"[0-9]{1,12}", vreme) or int(vreme) < sajt["min_sekundi"] * 1000:
        raise Odbijeno("prebrzo poslato")

    cisto = {}
    for ime, (duzina, _) in sajt["polja"].items():
        sirovo = podaci.get(ime, "")
        sirovo = sirovo if isinstance(sirovo, str) else str(sirovo)
        if len(sirovo) > duzina * 2:
            raise Odbijeno("preduga\u010dko polje: " + ime)
        vrednost = ocisti_tekst(sirovo) if ime == sajt["dugo_polje"] else ocisti_red(sirovo)
        if len(vrednost) > duzina:
            raise Odbijeno("preduga\u010dko polje: " + ime)
        cisto[ime] = vrednost

    for ime in OBAVEZNA:
        if not cisto[ime]:
            raise Odbijeno("obavezno polje: " + ime)
    if not TELEFON.fullmatch(TELEFON_UKRASI.sub("", cisto["telefon"])):
        raise Odbijeno("neispravan telefon")
    return cisto


def e(tekst):
    # sav tekst iz forme ide u HTML samo ovako (bez ubacivanja HTML-a)
    return html.escape(tekst, quote=True)


def tamna(boja):
    # tamna boja sajta (npr. bordo): bela slova se bolje citaju od tamnih
    def kanal(x):
        x = int(x, 16) / 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = (kanal(boja[i:i + 2]) for i in (1, 3, 5))
    svetlina = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return 1.05 / (svetlina + 0.05) > (svetlina + 0.05) / 0.0645


def ugradjene_slike(koren):
    # vraca (slike, src): src(putanja) ugradi sličicu i vrati "cid:...", ili "" ako je nema
    slike = {}
    koren = os.path.realpath(koren)

    def src(putanja):
        if putanja in slike:
            return "cid:" + slike[putanja][0][1:-1]
        if len(slike) >= NAJVISE_SLIKA:
            return ""
        pun = os.path.realpath(os.path.join(koren, putanja.lstrip("/")))
        if not pun.startswith(koren + os.sep):
            return ""
        try:
            with open(pun, "rb") as fajl:
                podaci = fajl.read(NAJVISE_BAJTOVA_SLIKE + 1)
        except OSError:
            return ""
        if not podaci or len(podaci) > NAJVISE_BAJTOVA_SLIKE:
            return ""
        podtip = {"jpg": "jpeg", "png": "png", "webp": "webp"}[putanja.rsplit(".", 1)[1]]
        cid = make_msgid(domain="slika.local")
        slike[putanja] = (cid, podaci, podtip)
        return "cid:" + cid[1:-1]
    return slike, src


def dugi_tekst(tekst, boja, font, slika_src=None):
    # pasusi odvojeni praznim redom; pasus koji pocinje sa "2 × ..." je stavka.
    # Ako ima stavki (porudzbina): tekst pre prve stavke je naslov, stavke su spisak
    # za pakovanje (kolicina, sličica, naziv, ispod pakovanje i boja).
    # Vraca (html, ima_stavke).
    pasusi = [p.split("\n") for p in tekst.split("\n\n")]
    ima = any(STAVKA.fullmatch(p[0]) for p in pasusi)
    # kolona za sličice postoji ako bar jedna stavka ima red "Slika:" (onda je imaju svi redovi, da budu poravnati)
    kolona_slika = bool(slika_src) and any(
        STAVKA.fullmatch(p[0]) and any(SLIKA.fullmatch(r.strip()) for r in p[1:]) for p in pasusi)
    if not ima:
        # obican tekst (npr. kabine.me): isto kao ranije, novi red = <br>
        return e(tekst).replace("\n", "<br>"), False
    delovi, redovi_spiska, posle = [], [], False
    for redovi in pasusi:
        stavka = STAVKA.fullmatch(redovi[0])
        if not stavka:
            stil = ("font-size:15px;line-height:1.6;color:#2a2520;margin:16px 0 0;" if posle else
                    "font-size:19px;line-height:1.35;font-weight:bold;color:#2a2520;margin:0 0 14px;")
            (redovi_spiska if posle else delovi).append(
                ('<tr><td colspan="3" style="padding:0;">' if posle else "")
                + '<div style="' + stil + '">' + "<br>".join(e(r) for r in redovi) + "</div>"
                + ("</td></tr>" if posle else ""))
            continue
        posle = True
        slika = ""
        vec = False
        ostalo = []
        for r in redovi[1:]:
            m = SLIKA.fullmatch(r.strip())
            if m:
                if kolona_slika and not vec:
                    vec = True
                    slika = slika_src(m.group(1))
            elif r.strip():
                ostalo.append(r)
        detalji = "".join('<div style="font-size:14px;line-height:1.5;color:#5f554b;margin-top:2px;">'
                          + e(r) + "</div>" for r in ostalo)
        celija_slike = (
            '<td style="width:58px;padding:12px 0 12px 12px;border-top:1px solid #e7dfd3;vertical-align:middle;">'
            + ('<img src="' + e(slika) + '" width="56" height="56" alt="" style="display:block;width:56px;'
               'height:56px;object-fit:contain;border:1px solid #e7dfd3;border-radius:8px;background:#ffffff;">'
               if slika else
               '<div style="width:56px;height:56px;border:1px solid #e7dfd3;border-radius:8px;background:#ffffff;"></div>')
            + "</td>"
            if kolona_slika else "")
        redovi_spiska.append(
            '<tr><td style="width:1%;padding:14px 0;border-top:1px solid #e7dfd3;vertical-align:middle;'
            'white-space:nowrap;color:#2a2520;">'
            '<span style="font-size:30px;line-height:1;font-weight:bold;vertical-align:middle;">' + e(stavka.group(1)) + "</span>"
            '<span style="font-size:16px;line-height:1;color:#5f554b;padding-left:5px;vertical-align:middle;">\u00d7</span></td>'
            + celija_slike +
            '<td style="padding:14px 0 14px ' + ("12px" if kolona_slika else "16px") + ';border-top:1px solid #e7dfd3;vertical-align:middle;">'
            '<div style="font-size:16px;line-height:1.35;font-weight:bold;color:#2a2520;">'
            + e(stavka.group(2).strip()) + "</div>" + detalji + "</td></tr>")
    spisak = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-family:'
              + font + ';border-bottom:1px solid #e7dfd3;">' + "".join(redovi_spiska) + "</table>")
    return '<div style="font-family:' + font + ';">' + "".join(delovi) + "</div>" + spisak, True


def napravi_html(ime_sajta, sajt, cisto, telefon, email, slika_src=None):
    boja = sajt["boja"]
    if tamna(boja):
        zaglavlje, naziv_boja, podnaslov_boja, slova_dugmeta = boja, "#ffffff", "#f6dcdd", "#ffffff"
    else:
        zaglavlje, naziv_boja, podnaslov_boja, slova_dugmeta = "#231f1b", boja, "#c9bfb1", "#231f1b"
    font = "Arial,Helvetica,sans-serif"
    dugmad = []
    dugme = ("display:inline-block;padding:12px 22px;margin:0 8px 8px 0;border-radius:999px;"
             "font:bold 14px " + font + ";text-decoration:none;")
    dugmad.append('<a href="tel:' + e(telefon) + '" style="' + dugme + "background:" + boja
                  + ';color:' + slova_dugmeta + ';">Pozovi ' + e(cisto["telefon"]) + "</a>")
    if email:
        dugmad.append('<a href="mailto:' + e(email) + '" style="' + dugme + "background:#ffffff;color:#231f1b;"
                      + "border:2px solid " + boja + ';">Odgovori na e-mail</a>')

    redovi = []
    for ime, (_, naziv) in sajt["polja"].items():
        if ime in ("ime", sajt["dugo_polje"]) or not cisto[ime]:
            continue
        redovi.append(
            '<tr><td style="padding:11px 12px 11px 0;border-bottom:1px solid #efe8dd;color:#6f6459;'
            'width:38%;vertical-align:top;">' + e(naziv) + "</td>"
            '<td style="padding:11px 0;border-bottom:1px solid #efe8dd;color:#2a2520;font-weight:bold;'
            'overflow-wrap:anywhere;">' + e(cisto[ime]).replace("@", "@<wbr>") + "</td></tr>")

    dugo = sajt["dugo_polje"]
    poruka = ""
    if dugo and cisto[dugo]:
        sadrzaj, stavke = dugi_tekst(cisto[dugo], boja, font, slika_src)
        poruka = (
            '<tr><td style="padding:8px 28px 28px;font-family:' + font + ';">'
            '<div style="font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#6f6459;'
            'margin-bottom:8px;">' + e(sajt["polja"][dugo][1]) + "</div>"
            + (sadrzaj if stavke else
               '<div style="background:#faf7f2;border-left:4px solid ' + boja + ';border-radius:6px;'
               'padding:16px 18px;font-size:15px;line-height:1.6;color:#2a2520;word-break:break-word;">'
               + sadrzaj + "</div>") + "</td></tr>")

    napomena = "Poruka je poslata preko forme na sajtu " + e(ime_sajta) + "."
    if email:
        napomena += " Odgovorom na ovaj mejl pi\u0161ete direktno kupcu."

    return (
        '<\x21DOCTYPE html><html lang="sr"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light">'
        "<title>" + e(sajt["naslov"]) + "</title></head>"
        '<body style="margin:0;padding:0;background:#f3ede4;">'
        '<div style="display:none;max-height:0;overflow:hidden;">' + e(cisto["ime"]) + ", "
        + e(cisto["telefon"]) + "</div>"
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f3ede4;">'
        '<tr><td align="center" style="padding:24px 12px;">'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;'
        'background:#ffffff;border:1px solid #e7dfd3;border-radius:12px;overflow:hidden;">'
        '<tr><td style="background:' + zaglavlje + ';padding:22px 28px;">'
        '<div style="font-family:Georgia,\'Times New Roman\',serif;font-size:24px;color:' + naziv_boja + ';">'
        + e(ime_sajta) + "</div>"
        '<div style="font-family:' + font + ';font-size:12px;letter-spacing:2px;text-transform:uppercase;'
        'color:' + podnaslov_boja + ';margin-top:6px;">Novi upit sa sajta</div></td></tr>'
        '<tr><td style="height:4px;line-height:4px;font-size:0;background:' + boja + ';">&nbsp;</td></tr>'
        '<tr><td style="padding:28px 28px 6px;font-family:' + font + ';">'
        '<div style="font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#6f6459;">Kupac</div>'
        '<div style="font-family:Georgia,\'Times New Roman\',serif;font-size:26px;line-height:1.3;'
        'color:#2a2520;margin-top:4px;word-break:break-word;">' + e(cisto["ime"]) + "</div></td></tr>"
        '<tr><td style="padding:14px 28px 4px;">' + "".join(dugmad) + "</td></tr>"
        '<tr><td style="padding:8px 28px 20px;">'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-family:'
        + font + ';font-size:15px;">' + "".join(redovi) + "</table></td></tr>"
        + poruka +
        '<tr><td style="background:#faf7f2;border-top:1px solid #e7dfd3;padding:16px 28px;font-family:'
        + font + ';font-size:12px;line-height:1.5;color:#6f6459;">' + napomena + "</td></tr>"
        "</table></td></tr></table></body></html>"
    )


def napravi_mejl(ime_sajta, sajt, cisto):
    msg = EmailMessage()
    msg["From"] = Address(display_name="Upit sa sajta", addr_spec=sajt["posiljalac"])
    msg["To"] = sajt["primalac"]
    email = cisto.get("email", "")
    if not (email and len(email) <= 254 and EMAIL.fullmatch(email)):
        email = ""
    if email:
        try:
            msg["Reply-To"] = Address(addr_spec=email)
        except Exception:
            email = ""  # neispravan e-mail: bez Reply-To i bez dugmeta
    naslov = cisto["ime"][:60] + " \u2013 " + ime_sajta
    msg["Subject"] = ocisti_red(naslov)
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid(domain=domen(sajt["posiljalac"]))

    # obican tekst (za programe koji ne prikazuju HTML)
    redovi = ["Poruka sa sajta " + ime_sajta, ""]
    for ime, (_, naziv) in sajt["polja"].items():
        if ime != sajt["dugo_polje"] and cisto[ime]:
            redovi.append(naziv + ": " + cisto[ime])
    dugo = sajt["dugo_polje"]
    if dugo and cisto[dugo]:
        tekst = "\n".join(r for r in cisto[dugo].split("\n") if not SLIKA.fullmatch(r.strip()))
        redovi += ["", sajt["polja"][dugo][1] + ":", tekst]
    msg.set_content("\n".join(redovi) + "\n", subtype="plain", charset="utf-8")

    # uredna verzija (HTML); sličice porudžbine su ugrađene u mejl (multipart/related)
    telefon = TELEFON_UKRASI.sub("", cisto["telefon"])
    slike, slika_src = ugradjene_slike(sajt.get("koren") or os.path.join("/var/www", ime_sajta, "html"))
    msg.add_alternative(napravi_html(ime_sajta, sajt, cisto, telefon, email, slika_src),
                        subtype="html", charset="utf-8")
    if slike:
        html_deo = msg.get_payload()[1]
        for putanja, (cid, podaci, podtip) in slike.items():
            html_deo.add_related(podaci, maintype="image", subtype=podtip, cid=cid,
                                 disposition="inline", filename=os.path.basename(putanja))
    return msg


def posalji(sajt, msg):
    kontekst = ssl.create_default_context()
    kontekst.minimum_version = ssl.TLSVersion.TLSv1_2
    with smtplib.SMTP(sajt["server"], sajt["port"], timeout=SMTP_TIMEOUT) as smtp:
        smtp.ehlo()
        smtp.starttls(context=kontekst)
        smtp.ehlo()
        smtp.login(sajt["korisnik"], sajt["lozinka"])
        smtp.send_message(msg, from_addr=sajt["posiljalac"], to_addrs=[sajt["primalac"]])


class Obrada(BaseHTTPRequestHandler):
    server_version = "forma-mail"
    sys_version = ""
    timeout = 15

    def log_message(self, format, *args):
        pass  # bez podrazumevanog dnevnika (adrese, putanje)

    def odgovori(self, status, telo):
        podaci = json.dumps(telo, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(podaci)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(podaci)

    def nije_dozvoljeno(self):
        self.odgovori(405, {"ok": False, "greska": "nije dozvoljeno"})

    do_GET = do_HEAD = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = nije_dozvoljeno

    def do_POST(self):
        if self.path.split("?", 1)[0] != PUTANJA:
            return self.odgovori(404, {"ok": False, "greska": "nema"})
        oznake = self.headers.get_all("X-Sajt") or []
        ime_sajta = oznake[0].strip().lower() if len(oznake) == 1 else ""
        sajt = SAJTOVI.get(ime_sajta)
        if sajt is None:
            zapisi("odbijeno: nepoznat sajt")
            return self.odgovori(400, {"ok": False, "greska": "nepoznat sajt"})

        try:
            duzina = int(self.headers.get("Content-Length", ""))
        except ValueError:
            duzina = -1
        if duzina < 0 or duzina > NAJVISE_BAJTOVA:
            zapisi(ime_sajta + ": odbijeno (velicina)")
            return self.odgovori(413, {"ok": False, "greska": "prevelik zahtev"})
        vrsta = self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
        if vrsta != "application/json":
            zapisi(ime_sajta + ": odbijeno (vrsta sadrzaja)")
            return self.odgovori(415, {"ok": False, "greska": "neispravan zahtev"})

        try:
            podaci = json.loads(self.rfile.read(duzina).decode("utf-8"))
            cisto = proveri(sajt, podaci)
        except Odbijeno as e:
            zapisi(ime_sajta + ": odbijeno (" + str(e) + ")")
            return self.odgovori(400, {"ok": False, "greska": str(e)})
        except (ValueError, UnicodeDecodeError, RecursionError):
            zapisi(ime_sajta + ": odbijeno (neispravan JSON)")
            return self.odgovori(400, {"ok": False, "greska": "neispravan zahtev"})

        if cisto is None:
            zapisi(ime_sajta + ": spam (skriveno polje)")
            return self.odgovori(200, {"ok": True})

        if not SLANJA.acquire(blocking=False):
            zapisi(ime_sajta + ": odbijeno (zauzeto)")
            return self.odgovori(503, {"ok": False, "greska": "zauzeto, poku\u0161ajte ponovo"})
        try:
            posalji(sajt, napravi_mejl(ime_sajta, sajt, cisto))
        except Exception as e:
            kod = getattr(e, "smtp_code", "")
            zapisi(ime_sajta + ": slanje nije uspelo (" + type(e).__name__ + " " + str(kod) + ")")
            return self.odgovori(502, {"ok": False, "greska": "slanje nije uspelo"})
        finally:
            SLANJA.release()
        zapisi(ime_sajta + ": poslato")
        self.odgovori(200, {"ok": True})


class Server(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 16

    def handle_error(self, request, client_address):
        # samo vrsta greske, bez detalja (u detaljima mogu biti podaci iz forme)
        zapisi("neocekivana greska: " + type(sys.exc_info()[1]).__name__)


if __name__ == "__main__":
    SAJTOVI = ucitaj_sve()
    SLANJA = threading.BoundedSemaphore(NAJVISE_ISTOVREMENO)
    zapisi("pokrenut na " + ADRESA + ":" + str(PORT) + ", sajtovi: " + ", ".join(SAJTOVI))
    Server((ADRESA, PORT), Obrada).serve_forever()
