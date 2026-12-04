# Pravi HTML mejlova za supremeandpro.me tacno kao program forma_mail.py na serveru
import sys, json
sys.path.insert(0, '.')
import forma_mail as fm

POLJA = [("forma",30,"Forma"),("ime",60,"Ime i prezime"),("telefon",16,"Telefon"),("email",100,"E-mail"),
 ("firma",80,"Firma / servis"),("tema",30,"Tema"),("vozilo",60,"Marka i model vozila"),("godiste",4,"Godište"),
 ("kod",20,"Kod boje"),("kolicina",15,"Količina"),("dodatno",100,"Uz boju treba"),("pitanje",1000,"Poruka"),
 ("napomena",1000,"Napomena"),("porudzbina",10000,"Porudžbina")]
boja = sys.argv[1] if len(sys.argv) > 1 else "#a51d24"
sajt = {"posiljalac":"sajt@supremeandpro.me","primalac":"info@supremeandpro.me","naslov":"Poruka sa sajta supremeandpro.me","dugo_polje":"porudzbina","min_sekundi":3,"boja":boja,
        "polja":{i:(d,n) for i,d,n in POLJA}}

spisak = "\n".join([
 "Kreirana je porudžbina", "br. SP-0412-1601-12", "",
 "2 × H55 Bezbojni lak (ICR Sprint)", "Pakovanje: 1L", "Slika: /images/proizvodi/400/sprint-lak-h55-1l.webp", "",
 "1 × C02 Herter brzi (ICR Sprint)", "Pakovanje: 1L", "Slika: /images/proizvodi/400/sprint-hardener-1l.webp", "",
 "1 × 4185 / 4190 2K univerzalni filer 4:1 (4CR)", "Pakovanje: 1L", "Boja: Siva (4185)", "Slika: /images/proizvodi/400/4cr-4185.webp", "",
 "10 × Galaxy kružni papir (Mirka)", "Granulacija: P400", "Slika: /images/proizvodi/400/mirka-galaxy-disk-p150.webp", "",
 "1 × Rukavice nitril, 100 kom (CRS)", "Veličina: XL", "Slika: /images/proizvodi/400/crs-rukavice.webp"])

FORME = {
 "kontakt": {"forma":"Kontakt forma","ime":"Marko Petrović","telefon":"+382 67 123 456","email":"marko@primer.me",
   "firma":"Auto servis Petrović","tema":"Veleprodaja",
   "pitanje":"Dobar dan, da li imate na stanju H55 lak 5L i C02 herter? Treba nam po 3 komada. Hvala."},
 "boja": {"forma":"Boja po uzorku","ime":"Jelena Vuković","telefon":"069 555 123","email":"",
   "vozilo":"Volkswagen Golf 7","godiste":"2016","kod":"LC9A","kolicina":"1 L","dodatno":"Lak, Herter",
   "napomena":"Boja za prednji branik."},
 "porudzbina": {"forma":"Porudžbina","ime":"Marko Petrović","telefon":"+382 67 123 456","email":"marko@primer.me",
   "firma":"Auto servis Petrović","napomena":"Dolazim sutra oko 10h.","porudzbina":spisak},
}
for ime, podaci in FORME.items():
    p = dict(podaci); p["vreme"] = "8000"; p["website"] = ""
    cisto = fm.proveri(sajt, p)
    email = cisto.get("email","")
    tel = fm.TELEFON_UKRASI.sub("", cisto["telefon"])
    # za probu: sličice sa diska (na serveru program ih ugrađuje u mejl kao prilog sa Content-ID)
    src = lambda put: "file:///home/user/Supreme-Pro" + put
    open("mejl-%s.html" % ime, "w", encoding="utf-8").write(fm.napravi_html("supremeandpro.me", sajt, cisto, tel, email, src))
    msg = fm.napravi_mejl("supremeandpro.me", sajt, cisto)
    print(ime, "| Od:", msg["From"], "| Naslov:", msg["Subject"])
