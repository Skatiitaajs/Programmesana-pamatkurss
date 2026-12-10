"""6.5. Punktu analīze, biežumi un stabiņu diagrammas terminālī.

No 6.tēma mapes palaid: python 65.py
Var palaist arī no citas mapes; JSON ceļu nosaka programmas atrašanās vieta.
Papildu bibliotēkas nav jāinstalē.
"""

import json
from pathlib import Path

MAPE = Path(__file__).resolve().parent


def analizet_punktus(top):
    """Aprēķina summu, vidējo un katra vārda parādīšanās biežumu."""
    kopa = 0
    biezumi = {}
    for ieraksts in top:
        kopa += ieraksts["punkti"]
        vards = ieraksts["vards"]
        if vards not in biezumi:
            biezumi[vards] = 0
        biezumi[vards] += 1

    print("Ierakstu skaits:", len(top))
    print("Punktu summa:", kopa)
    if len(top) > 0:
        videjais = kopa / len(top)
        print(f"Vidējais punktu skaits: {videjais:.1f}")
    else:
        videjais = None
        print("Vidējo nevar aprēķināt: saraksts ir tukšs.")

    print("Vārdu biežumi:")
    for vards, skaits in biezumi.items():
        print(f"{vards}: {skaits}")
    return kopa, videjais, biezumi


def galvena():
    # 1. uzdevums: nolasa desmit rezultātus ar nepersoniskiem apzīmējumiem.
    with open(MAPE / "65_scores.json", "r", encoding="utf-8") as fails:
        top = json.load(fails)

    print("VISI DOTIE IERAKSTI")
    analizet_punktus(top)

    # Izlaiž tikai īpaši atzīmēto testa ierakstu TESTS.
    # Īsta spēlētāja 0 punktus nedrīkst automātiski izmest.
    tirie_dati = []
    for ieraksts in top:
        if ieraksts["vards"] != "TESTS":
            tirie_dati.append(ieraksts)

    print("\nBEZ TESTA IERAKSTA TESTS")
    analizet_punktus(tirie_dati)

    # 2. uzdevums: salīdzina diagrammu ar kolonnas platumu un bez tā.
    statistika = {"Mežs": 15, "Ala": 8, "Pils": 3}
    print("\nDIAGRAMMA AR NOSAUKUMA PLATUMU 10")
    for vieta, skaits in statistika.items():
        stabins = "#" * skaits
        print(f"{vieta:10} {stabins} ({skaits})")

    print("\nDIAGRAMMA BEZ NORĀDĪTA PLATUMA")
    for vieta, skaits in statistika.items():
        print(f"{vieta} {'#' * skaits} ({skaits})")

    # 3. uzdevums: atrod lielāko biežumu un kopējo gadījumu skaitu.
    popularaka = ""
    lielakais = -1
    gadijumu_skaits = 0
    for vieta, skaits in statistika.items():
        gadijumu_skaits += skaits
        if skaits > lielakais:
            popularaka = vieta
            lielakais = skaits

    print("\nSECINĀJUMS")
    if gadijumu_skaits > 0:
        procenti = lielakais / gadijumu_skaits * 100
        print(
            f"Visbiežāk izvēlētā vieta ir {popularaka}: "
            f"{lielakais} no {gadijumu_skaits} gadījumiem jeb {procenti:.1f} %."
        )
        print("Šie skaitļi rāda izvēļu biežumu, bet vieni paši neizskaidro iemeslu.")
        print(
            "Ieteikums: papildināt pili ar jaunu uzdevumu un pēc tam "
            "salīdzināt tās apmeklējumu īpatsvaru ar iepriekšējo."
        )
    else:
        print("Nav gadījumu, tāpēc īpatsvaru nevar aprēķināt.")

    # Papildu uzdevums: lielākais stabiņš ir pirmais.
    print("\nDIAGRAMMA DILSTOŠĀ SECĪBĀ")
    sakartoti = sorted(statistika.items(), key=lambda x: x[1], reverse=True)
    for vieta, skaits in sakartoti:
        print(f"{vieta:10} {'#' * skaits} ({skaits})")
    print("Kopā:", gadijumu_skaits)


if __name__ == "__main__":
    galvena()
