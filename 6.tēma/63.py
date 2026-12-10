"""6.3. CSV datu tīrīšana, vārdnīcas veidošana un meklēšana.

No 6.tēma mapes palaid: python 63.py
Var palaist arī no citas mapes; CSV ceļu nosaka programmas atrašanās vieta.
63_pasaule.csv apzināti satur atstarpes ap id 2 un divus bojātus ID.
"""

import csv
from pathlib import Path

MAPE = Path(__file__).resolve().parent


with open(MAPE / "63_pasaule.csv", "r", encoding="utf-8", newline="") as fails:
    rindas = list(csv.DictReader(fails))

print("1. UZDEVUMS: STRIP UN INT")
pasaules_karte = {}
for rinda in rindas:
    print("Sākotnējais id:", repr(rinda["id"]))
    tirs_id = rinda["id"].strip()
    print("Pēc strip():", repr(tirs_id))
    try:
        id_skaitlis = int(tirs_id)
    except ValueError:
        print("BRĪDINĀJUMS: nederīgs id; izlaižu rindu:", repr(rinda["id"]))
        continue

    print("Vērtība un tips:", id_skaitlis, type(id_skaitlis))
    if id_skaitlis in pasaules_karte:
        print("BRĪDINĀJUMS: atkārtots id; izlaižu rindu:", id_skaitlis)
        continue
    pasaules_karte[id_skaitlis] = rinda

print("\nPrognoze: int atgriezīs 2; teksta salīdzinājums būs False.")
print(int(" 2 "), " 2 " == "2")
print("Pēc strip() salīdzinājums:", " 2 ".strip() == "2")

print("\n2. UZDEVUMS: VĀRDNĪCA PĒC ID")
if 2 in pasaules_karte:
    print("Otrās lokācijas teksts:", pasaules_karte[2]["teksts"])
print("Ielādēto derīgo lokāciju skaits:", len(pasaules_karte))

print("\n3. UZDEVUMS: MEKLĒŠANA SARAKSTĀ UN VĀRDNĪCĀ")
parbaudes = 0
atrasta_lokacija = None
for rinda in rindas:
    parbaudes += 1
    if rinda["id"].strip() == "3":
        atrasta_lokacija = rinda
        break
if atrasta_lokacija is not None:
    print("Sarakstā atrasta:", atrasta_lokacija["nosaukums"])
    print("Sarakstā pārbaudītas rindas:", parbaudes)
else:
    print("Sarakstā lokācija nav atrasta.")

if 3 in pasaules_karte:
    print("No vārdnīcas:", pasaules_karte[3]["nosaukums"])
    print("Viena tieša piekļuve pēc atslēgas; saraksta pārlases cikla nav.")

print("\nPAPILDU UZDEVUMS: BOJĀTU DATU PĀRBAUDE")
for teksts in ["abc", ""]:
    try:
        int(teksts)
    except ValueError:
        print(f"int({teksts!r}) izraisa ValueError.")
print("Augstāk bojātās CSV rindas tika izlaistas, bet derīgās saglabātas.")

