#!/bin/bash
# Rezervne kopije sajtova. Pokreće se svaki dan u 3h (crontab: 0 3 * * *).
# Čuva: 7 dnevnih, 3 nedeljne (od ponedeljka, srede i petka) i 3 mesečne (od 1., 10. i 20. u mesecu).

BACKUP_ROOT="/home/itsadmin/backup"
SITES_DIR="/var/www"
DNEVNIH=7
NEDELJNIH=3
MESECNIH=3

DATE=$(date +%Y-%m-%d)
DAN_U_NEDELJI=$(date +%u)   # 1 = ponedeljak, 3 = sreda, 5 = petak
DAN_U_MESECU=$(date +%d)    # 01 .. 31

DNEVNA="$BACKUP_ROOT/dnevne/$DATE"
mkdir -p "$DNEVNA" "$BACKUP_ROOT/nedeljne" "$BACKUP_ROOT/mesecne"

# Arhiviranje svakog sajta posebno
GRESKA=0
for putanja in "$SITES_DIR"/*/; do
    site=$(basename "$putanja")
    tar -czf "$DNEVNA/${site}.tar.gz" -C "$SITES_DIR" "$site" || GRESKA=1
done

# Backup nginx konfiguracija
tar -czf "$DNEVNA/nginx_conf.tar.gz" -C /etc/nginx/sites-available . || GRESKA=1

# Ako nešto nije uspelo, ništa se ne briše
if [ "$GRESKA" -ne 0 ]; then
    echo "$DATE GRESKA: kopija nije potpuna, stare kopije nisu brisane" >> "$BACKUP_ROOT/kopije.log"
    exit 1
fi

# Ponedeljak, sreda i petak: kopija ide i u nedeljne
if [ "$DAN_U_NEDELJI" = "1" ] || [ "$DAN_U_NEDELJI" = "3" ] || [ "$DAN_U_NEDELJI" = "5" ]; then
    mkdir -p "$BACKUP_ROOT/nedeljne/$DATE"
    cp -a "$DNEVNA"/. "$BACKUP_ROOT/nedeljne/$DATE"/
fi

# 1., 10. i 20. u mesecu: kopija ide i u mesecne
if [ "$DAN_U_MESECU" = "01" ] || [ "$DAN_U_MESECU" = "10" ] || [ "$DAN_U_MESECU" = "20" ]; then
    mkdir -p "$BACKUP_ROOT/mesecne/$DATE"
    cp -a "$DNEVNA"/. "$BACKUP_ROOT/mesecne/$DATE"/
fi

# Brisanje: u svakoj fascikli ostaje samo zadati broj najnovijih kopija
obrisi_starije() {
    ls -1d "$1"/????-??-?? 2>/dev/null | sort | head -n -"$2" | while read -r stara; do
        rm -rf "$stara"
    done
}
obrisi_starije "$BACKUP_ROOT/dnevne"   "$DNEVNIH"
obrisi_starije "$BACKUP_ROOT/nedeljne" "$NEDELJNIH"
obrisi_starije "$BACKUP_ROOT/mesecne"  "$MESECNIH"

echo "$DATE OK" >> "$BACKUP_ROOT/kopije.log"
