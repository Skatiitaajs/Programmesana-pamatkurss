# 6.2. Stāsta izklājlapa

Izveidota 2026. gada 10. decembrī.

[Atvērt stāsta tabulu Google Sheets](https://docs.google.com/spreadsheets/d/19UDOeoLn1ZL8NLox55_SRH2-bbrNJP8Ty1MPG-kA8Zw/edit)

Darblapā **Pasaule** ir trīs lokācijas: Upes krasts, Meža taka un Observatorijas tornis. Datu apgabals ir **A1:G4**. Pirmajā rindā ir tieši uzdevumam vajadzīgās galvenes:

`id,nosaukums,teksts,izvele_a,merkis_a,izvele_b,merkis_b`

Abām izvēlēm katrā lokācijā ir norādīts esošas lokācijas identifikators. Visi trīs lokāciju identifikatori ir atšķirīgi. Tabulā ir arī papildu uzdevuma otrā izvēle.

## Kas pārbaudīts

- Izveidotais fails ir īsta Google Sheets izklājlapa.
- Nolasītās 28 šūnu vērtības sakrīt ar projekta failu `62_pasaule.csv`.
- Tabula eksportēta CSV formātā; atkārtoti nolasot abus CSV failus, sakrīt visas galvenes un visi dati.
- Teksti ar komatiem saglabājas vienā laukā, un latviešu burti ir pareizi.
- Pēc pārveidošanas saglabāts tabulas izkārtojums un salasāmas galvenes. Vizuālā pārbaude veikta no Google Sheets eksportētā faila priekšskatījumā, jo tiešā pārlūka piekļuve šajā sesijā nebija pieejama.

Ja stāstu vēlāk maini Google Sheets, izvēlies **Fails → Lejupielādēt → Komatatdalītās vērtības (.csv)** un saglabā jauno failu ar nosaukumu `62_pasaule.csv` tajā pašā projekta mapē. Tad no šīs mapes palaid `python 62.py`, lai nolasītu izmaiņas un pārbaudītu abas izvēles.
