"""
Viktorīna ar rezultātu tabulu.
Autors: Raivis Bisters. Datums: 2026-12-10.
Mērķis: jautājumi no CSV faila; rezultātu saglabāšanu pievieno nākamajā posmā.
"""

import csv
from pathlib import Path


def ielasit_jautajumus(cels):
    """Nolasa CSV jautājumus un notīra pareizās atbildes burtu."""
    jautajumi = []
    with open(cels, "r", encoding="utf-8", newline="") as fails:
        lasitajs = csv.DictReader(fails)
        vajadzigi = ["jautajums", "a", "b", "c", "pareiza"]
        if lasitajs.fieldnames != vajadzigi:
            raise ValueError("CSV galvenei jābūt: jautajums,a,b,c,pareiza")

        for rinda in lasitajs:
            # Pārbaude palīdz pamanīt nepilnu rindu pirms spēles sākuma.
            if None in rinda or any(rinda[atslega] is None for atslega in vajadzigi):
                raise ValueError("CSV rindā nav tieši piecu aizpildāmu kolonnu.")
            for atslega in vajadzigi:
                rinda[atslega] = rinda[atslega].strip()
            rinda["pareiza"] = rinda["pareiza"].lower()
            if rinda["pareiza"] not in ("a", "b", "c"):
                raise ValueError("CSV pareizajai atbildei jābūt a, b vai c.")
            if any(rinda[atslega] == "" for atslega in vajadzigi):
                raise ValueError("CSV jautājumam un atbilžu variantiem jābūt aizpildītiem.")
            jautajumi.append(rinda)
    return jautajumi


def uzdot_jautajumus(jautajumi):
    """Uzdod jautājumus, pārbauda ievadi un atgriež punktu skaitu."""
    punkti = 0
    for numurs, jautajums in enumerate(jautajumi, start=1):
        print(f"\n{numurs}. {jautajums['jautajums']}")
        print(f"   a) {jautajums['a']}")
        print(f"   b) {jautajums['b']}")
        print(f"   c) {jautajums['c']}")
        atbilde = input("Tava atbilde (a/b/c): ").strip().lower()

        # Prasām vēlreiz, lai nejauša ievades kļūda neatņemtu punktu.
        while atbilde not in ("a", "b", "c"):
            print("Ievadi tikai a, b vai c!")
            atbilde = input("Tava atbilde (a/b/c): ").strip().lower()

        if atbilde == jautajums["pareiza"]:
            print("Pareizi!")
            punkti += 1
        else:
            pareiza = jautajums["pareiza"]
            print(f"Nepareizi. Pareizā atbilde: {pareiza}) {jautajums[pareiza]}")
    return punkti


if __name__ == "__main__":
    temas_mape = Path(__file__).resolve().parent.parent
    jautajumi = ielasit_jautajumus(temas_mape / "dati" / "jautajumi_66.csv")
    print(f"Ielādēti {len(jautajumi)} jautājumi.")
    vards = input("Tavs vārds: ").strip()
    while vards == "":
        vards = input("Ievadi vārdu: ").strip()
    punkti = uzdot_jautajumus(jautajumi)
    print(f"{vards}, tev ir {punkti} no {len(jautajumi)} punktiem.")
