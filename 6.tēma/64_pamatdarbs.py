"""6.4. 1. un 2. uzdevuma sākotnējais variants bez dublikātu pārbaudes.

Palaid trīs reizes, sākot bez 64_pamatdarbs_scores.json: būs 3 ieraksti.
Izmanto atsevišķu failu, lai nemainītu gala programmas 64.py rezultātus.
Var palaist no citas mapes; rezultātu fails vienmēr atrodas blakus programmai.
"""

import json
from pathlib import Path

MAPE = Path(__file__).resolve().parent


def galvena():
    cels = MAPE / "64_pamatdarbs_scores.json"
    try:
        with open(cels, "r", encoding="utf-8") as fails:
            top = json.load(fails)
    except (FileNotFoundError, json.JSONDecodeError):
        top = []

    print("Pirms papildināšanas:", top)
    jauns = {"vards": "Drosmīgais", "punkti": 120}
    top.append(jauns)

    with open(cels, "w", encoding="utf-8") as fails:
        json.dump(top, fails, indent=4, ensure_ascii=False)

    print("Ierakstu skaits pēc saglabāšanas:", len(top))


if __name__ == "__main__":
    galvena()
