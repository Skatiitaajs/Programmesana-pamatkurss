"""6.1. Teksta failu un JSON lasīšana un rakstīšana.

No 6.tēma mapes palaid: python 61.py
Var palaist arī no citas mapes; datu failu ceļus nosaka programmas atrašanās vieta.
61_dati.txt demonstrācijā tiek pārrakstīts, bet 61_rindas.txt papildināts.
"""

import json
from pathlib import Path

MAPE = Path(__file__).resolve().parent


def saskaitit_rindas(cels):
    """Nolasa failu un saskaita tā rindas."""
    skaits = 0
    with open(cels, "r", encoding="utf-8") as fails:
        for rinda in fails:
            skaits += 1
    return skaits


print("1. UZDEVUMS: TEKSTA FAILA IZVEIDE UN NOLASĪŠANA")
with open(MAPE / "61_dati.txt", "w", encoding="utf-8") as fails:
    fails.write("Pirmā rinda\n")

with open(MAPE / "61_dati.txt", "r", encoding="utf-8") as fails:
    saturs = fails.read()
print(saturs, end="")  # Tekstam jau ir jaunās rindas simbols.

print("\n2. UZDEVUMS: REŽĪMU SALĪDZINĀŠANA")
print("Prognoze: ar w pēc abām reizēm būs viena rinda.")
for reize in range(1, 3):
    with open(MAPE / "61_dati.txt", "w", encoding="utf-8") as fails:
        fails.write("Pirmā rinda\n")
    print(f"w, atkārtojums {reize}: {saskaitit_rindas(MAPE / '61_dati.txt')} rinda")

print("Prognoze: ar a vienai rindai pievienosies divas; kopā būs trīs.")
for reize in range(1, 3):
    with open(MAPE / "61_dati.txt", "a", encoding="utf-8") as fails:
        fails.write(f"Pievienotā rinda {reize}\n")
    print(f"a, atkārtojums {reize}: {saskaitit_rindas(MAPE / '61_dati.txt')} rindas")

try:
    with open(MAPE / "61_nav.txt", "r", encoding="utf-8") as fails:
        print(fails.read())
except FileNotFoundError:
    print("Neesoša faila lasīšanas kļūda: FileNotFoundError")

print("\n3. UZDEVUMS: JSON DATU SAGLABĀŠANA")
dati = {
    "vards": "Rimpalds",
    "punkti": 120,
    "materiali": ["koks", "virve", "marķieris"],
}
with open(MAPE / "61_save.json", "w", encoding="utf-8") as fails:
    json.dump(dati, fails, indent=4, ensure_ascii=False)

# Salīdzinājumam saglabā to pašu atsevišķā failā bez ensure_ascii=False.
with open(MAPE / "61_save_ascii.json", "w", encoding="utf-8") as fails:
    json.dump(dati, fails, indent=4)
with open(MAPE / "61_save_ascii.json", "r", encoding="utf-8") as fails:
    print("Faila teksts bez ensure_ascii=False:")
    print(fails.read())

with open(MAPE / "61_save.json", "r", encoding="utf-8") as fails:
    ielade = json.load(fails)
print("Ielādētie punkti:", ielade["punkti"])
print("Ielādētie materiāli:", ielade["materiali"])
with open(MAPE / "61_save_ascii.json", "r", encoding="utf-8") as fails:
    ascii_ielade = json.load(fails)
print("Abu JSON failu ielādētie dati sakrīt:", ielade == ascii_ielade)
print("indent=4 veido atkāpes; ensure_ascii=False saglabā burtus salasāmi.")

print("\nPAPILDU UZDEVUMS: NOLASĪŠANA PA RINDĀM")
vardi = ["Saule", "Mēness", "Zeme", "Marss", "Jupiters"]
with open(MAPE / "61_rindas.txt", "a", encoding="utf-8") as fails:
    for vards in vardi:
        fails.write(vards + "\n")

rindu_skaits = 0
with open(MAPE / "61_rindas.txt", "r", encoding="utf-8") as fails:
    for rinda in fails:
        print(rinda.strip())
        rindu_skaits += 1
print("Rindu skaits:", rindu_skaits)
print("strip() noņem tukšuma simbolus teksta sākumā un beigās, arī \\n.")

