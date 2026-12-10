"""6.2. Stāsta tabulas nolasīšana un abu izvēļu saišu pārbaude.

No 6.tēma mapes palaid: python 62.py
Var palaist arī no citas mapes; datu faili atrodas blakus šai programmai.
Eksperimentam izmanto 62_parbaude.csv, saglabājot sākotnējo tabulu.
"""

import csv
from pathlib import Path

MAPE = Path(__file__).resolve().parent


def ielasit_tabulu(cels):
    with open(cels, "r", encoding="utf-8", newline="") as fails:
        return list(csv.DictReader(fails))


def saglabat_tabulu(cels, rindas):
    galvenes = [
        "id", "nosaukums", "teksts", "izvele_a", "merkis_a",
        "izvele_b", "merkis_b",
    ]
    with open(cels, "w", encoding="utf-8", newline="") as fails:
        rakstitajs = csv.DictWriter(fails, fieldnames=galvenes)
        rakstitajs.writeheader()
        rakstitajs.writerows(rindas)


def parbaudit_saites(rindas):
    """Pārbauda unikālus ID un abu izvēļu mērķus. Atgriež kļūdu skaitu."""
    visi_id = []
    kludu_skaits = 0
    for rinda in rindas:
        if rinda["id"] in visi_id:
            print("BRĪDINĀJUMS: atkārtots id", rinda["id"])
            kludu_skaits += 1
        visi_id.append(rinda["id"])

    for rinda in rindas:
        for kolonna in ["merkis_a", "merkis_b"]:
            if rinda[kolonna] not in visi_id:
                print(
                    f"BRĪDINĀJUMS: lokācijas {rinda['id']} {kolonna} "
                    f"ved uz neesošu id {rinda[kolonna]}."
                )
                kludu_skaits += 1
    if kludu_skaits == 0:
        print("Visi id ir unikāli, un abu izvēļu mērķi eksistē.")
    return kludu_skaits


print("1. UN 2. UZDEVUMS: STĀSTA TABULA UN CSV NOLASĪŠANA")
rindas = ielasit_tabulu(MAPE / "62_pasaule.csv")
print("Ielādēto lokāciju skaits:", len(rindas))
for rinda in rindas:
    print(rinda)

print("\nPAPILDU UZDEVUMS: DIVAS IZVĒLES KATRAI VIETAI")
for rinda in rindas:
    print(f"\n{rinda['id']}. {rinda['nosaukums']}")
    print(rinda["teksts"])
    print(f"a) {rinda['izvele_a']} -> {rinda['merkis_a']}")
    print(f"b) {rinda['izvele_b']} -> {rinda['merkis_b']}")

print("\n3. UZDEVUMS: SAIŠU PĀRBAUDE")
parbaudit_saites(rindas)

# Katra vārdnīca tiek nokopēta, lai oriģinālā tabula nemainītos.
parbaudes_rindas = []
for rinda in rindas:
    parbaudes_rindas.append(rinda.copy())

print("\nApzināta kļūda: pirmās lokācijas merkis_a nomainīts uz 99.")
parbaudes_rindas[0]["merkis_a"] = "99"
saglabat_tabulu(MAPE / "62_parbaude.csv", parbaudes_rindas)
parbaudit_saites(ielasit_tabulu(MAPE / "62_parbaude.csv"))

print("\nLabojums: atjaunots sākotnējais mērķis.")
parbaudes_rindas[0]["merkis_a"] = rindas[0]["merkis_a"]
saglabat_tabulu(MAPE / "62_parbaude.csv", parbaudes_rindas)
parbaudit_saites(ielasit_tabulu(MAPE / "62_parbaude.csv"))

