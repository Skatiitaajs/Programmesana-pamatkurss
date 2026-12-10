"""
Viktorīna ar rezultātu tabulu.
Autors: Raivis Bisters. Datums: 2026-12-10.
Mērķis: nolasīt jautājumus no CSV un saglabāt TOP 5 JSON failā.

Parastajā režīmā ir astoņi jautājumi.
--pamata izmanto piecus uzdevumā dotos jautājumus.
--jaukt ieslēdz jautājumu sajaukšanu.
"""

import csv
import json
import random
import sys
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


def ielasit_rezultatus(cels):
    """Ielādē iepriekšējos rezultātus; ja faila nav, sāk tukšu sarakstu."""
    try:
        with open(cels, "r", encoding="utf-8") as fails:
            return json.load(fails)
    except FileNotFoundError:
        return []


def saglabat_rezultatus(cels, rezultati):
    """Ieraksta visu rezultātu sarakstu salasāmā JSON failā."""
    with open(cels, "w", encoding="utf-8") as fails:
        json.dump(rezultati, fails, ensure_ascii=False, indent=4)
        fails.write("\n")


def pec_punktiem(ieraksts):
    """Atgriež punktus, pēc kuriem kārtot rezultātus."""
    return ieraksts["punkti"]


def galvena():
    """Vada vienu spēli un papildina atbilstošā režīma TOP 5."""
    # Ceļu rēķina no programmas faila, lai strādātu arī no krātuves saknes.
    temas_mape = Path(__file__).resolve().parent.parent
    datu_mape = temas_mape / "dati"
    pamata = "--pamata" in sys.argv

    # Režīmu rezultātus glabā atsevišķi, lai nesalīdzinātu 5 un 8 punktu skalas.
    if pamata:
        jautajumu_cels = datu_mape / "jautajumi_66_pamata.csv"
        rezultatu_cels = datu_mape / "rezultati_66_pamata.json"
    else:
        jautajumu_cels = datu_mape / "jautajumi_66.csv"
        rezultatu_cels = datu_mape / "rezultati_66.json"

    try:
        jautajumi = ielasit_jautajumus(jautajumu_cels)
    except (FileNotFoundError, ValueError) as kluda:
        print(f"Jautājumus neizdevās nolasīt: {kluda}")
        return

    if len(jautajumi) == 0:
        print("Jautājumu fails ir tukšs. Vispirms pievieno jautājumus.")
        return

    try:
        rezultati = ielasit_rezultatus(rezultatu_cels)
    except json.JSONDecodeError:
        print("Rezultātu JSON ir bojāts. Izlabo failu un palaid spēli vēlreiz.")
        return

    if "--jaukt" in sys.argv:
        random.shuffle(jautajumi)

    print(f"Ielādēti {len(jautajumi)} jautājumi.")
    vards = input("Tavs vārds: ").strip()
    while vards == "":
        vards = input("Vārds nevar būt tukšs. Ievadi vārdu: ").strip()

    punkti = uzdot_jautajumus(jautajumi)
    print(f"\n{vards}, tev ir {punkti} no {len(jautajumi)} punktiem.")

    rezultati.append({"vards": vards, "punkti": punkti})
    rezultati.sort(key=pec_punktiem, reverse=True)
    rezultati = rezultati[:5]
    saglabat_rezultatus(rezultatu_cels, rezultati)

    print("\nTOP 5:")
    for vieta, ieraksts in enumerate(rezultati, start=1):
        print(f"{vieta}. {ieraksts['vards']} - {ieraksts['punkti']}")

    punktu_summa = 0
    for ieraksts in rezultati:
        punktu_summa += ieraksts["punkti"]
    print(f"Vidēji: {punktu_summa / len(rezultati):.1f}")


if __name__ == "__main__":
    galvena()
