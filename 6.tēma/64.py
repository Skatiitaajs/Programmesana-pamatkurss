"""6.4. Rezultātu saglabāšana, TOP 5 un dublikātu novēršana.

No 6.tēma mapes palaid: python 64.py
Var palaist arī no citas mapes; rezultātus saglabā blakus šai programmai.
"""

import json
from pathlib import Path

MAPE = Path(__file__).resolve().parent


def ielasit_rezultatus(cels):
    """Nolasa iepriekšējo rezultātu sarakstu."""
    try:
        with open(cels, "r", encoding="utf-8") as fails:
            return json.load(fails)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("JSON fails ir tukšs vai bojāts. Sākam ar tukšu sarakstu.")
        return []


def pievienot_rezultatu(top, vards, punkti):
    """Katram vārdam saglabā labāko rezultātu un atgriež TOP 5."""
    atrasts = False
    for ieraksts in top:
        if ieraksts["vards"] == vards:
            atrasts = True
            if punkti > ieraksts["punkti"]:
                ieraksts["punkti"] = punkti
            break

    if not atrasts:
        top.append({"vards": vards, "punkti": punkti})

    top.sort(key=lambda x: x["punkti"], reverse=True)
    return top[:5]


def saglabat_rezultatus(cels, top):
    """Pārraksta visu JSON sarakstu; vecie ieraksti jau ir ielasīti."""
    with open(cels, "w", encoding="utf-8") as fails:
        json.dump(top, fails, indent=4, ensure_ascii=False)


def galvena():
    cels = MAPE / "64_scores.json"
    top = ielasit_rezultatus(cels)
    print("Iepriekšējie rezultāti:", top)

    vards = input("Spēlētāja vārds: ").strip()
    while vards == "":
        vards = input("Ievadi vārdu, nevis tukšu tekstu: ").strip()

    while True:
        try:
            punkti = int(input("Punktu skaits: ").strip())
            if punkti >= 0:
                break
            print("Punktu skaits nevar būt negatīvs.")
        except ValueError:
            print("Ievadi veselu skaitli, piemēram, 120.")

    top = pievienot_rezultatu(top, vards, punkti)
    saglabat_rezultatus(cels, top)

    print("TOP 5:")
    for vieta, ieraksts in enumerate(top, 1):
        print(f"{vieta}. {ieraksts['vards']} — {ieraksts['punkti']} punkti")


if __name__ == "__main__":
    galvena()
