# 6. tēma — datu pastāvība un analīze

**Autors: Raivis.** Sagatavots 2026. gada 10. decembrī.

Risinājumi [ebSkola Programmēšana I 6. tēmai](https://ebskola.lv/programmesana1/prog1_6/prog1_6main): visas sešas nodarbības, papildu uzdevumi, rakstiskie secinājumi un pašpārbaudes jautājumu atbildes. Kods rakstīts 12. klases līmenim ar funkcijām, cikliem, sarakstiem, vārdnīcām un kļūdu apstrādi. Vajadzīgs **Python 3**; papildu pakotnes nav jāinstalē.

## Kā sākt

Atver repozitoriju VS Code. Terminālī ieej šīs tēmas mapē:

```bash
cd "6.tēma"
```

Tad palaid vajadzīgo programmu:

```bash
python 61.py
python 62.py
python 63.py
python 64_pamatdarbs.py
python 64.py
python 65.py
python uzdevumi/66.py
```

Komandas izpilda pa vienai. Ja datorā Python saucas `python3`, tā vietā lieto `python3`. Programmas atrod datus attiecībā pret sava faila atrašanās vietu. Tāpēc no visas krātuves galvenās mapes var palaist, piemēram:

```bash
python "6.tēma/62.py"
python "6.tēma/uzdevumi/66.py"
```

## Kas ir izpildīts

| Nodarbība | Programma | Darbība un papildu uzdevums |
| --- | --- | --- |
| 6.1. Failu lasīšana un rakstīšana | [61.py](61.py) | TXT nolasīšana, `w` un `a` salīdzinājums, neesoša faila kļūda, JSON saglabāšana un atjaunošana, piecu rindu pievienošana un saskaitīšana. |
| 6.2. Digitālais rīks | [62.py](62.py) | Trīs lokāciju CSV ar divām izvēlēm katrai; `DictReader`; abu izvēļu mērķu pārbaude; apzinātās kļūdas `99` atrašana un izlabošana pārbaudes kopijā. |
| 6.3. Datu transformācija | [63.py](63.py) | Atstarpju tīrīšana, ID pārveidošana par skaitli, vārdnīca pēc ID, meklēšanas salīdzinājums, bojātu ID izlaišana ar brīdinājumu. |
| 6.4. Rezultātu tabulas | [64.py](64.py) | JSON nolasīšana, jauns rezultāts, TOP 5 dilstošā secībā un viena vārda labākā rezultāta saglabāšana. |
| 6.4. Sākotnējais eksperiments | [64_pamatdarbs.py](64_pamatdarbs.py) | Atsevišķs pamata variants: katra palaišana pievieno ierakstu ar `append`; trīs palaišanas rada trīs ierakstus. |
| 6.5. Datu analīze | [65.py](65.py) | Summa, vidējie, vārdu biežumi, termināļa diagrammas, procenti, secinājums, ieteikums un diagrammas kārtošana. |
| 6.6. Noslēguma projekts | [uzdevumi/66.py](uzdevumi/66.py) | Viktorīna ar CSV jautājumiem, ievades pārbaudi, JSON TOP 5, vidējo un jautājumu sajaukšanu. |

## 6.2. Google Sheets stāsta tabula

[Atvērt eksportēto stāsta tabulu CSV formātā](62_pasaule.csv)

Tabulā ir trīs paša izveidotas lokācijas: **Upes krasts**, **Meža taka**, **Observatorijas tornis**. Katrai ir divas izvēles, kas ved uz esošu lokāciju. Dati tiešām eksportēti no Google Sheets un salīdzināti ar [62_pasaule.csv](62_pasaule.csv). CSV kopija ļauj izpildīt programmu arī bez pieejas Google kontam.

Ja maini stāstu izklājlapā, lejupielādē jaunu CSV, pārsauc to par `62_pasaule.csv`, ievieto blakus `62.py` un palaid programmu. Pilns izveides un pārbaudes pieraksts ir [62. izklājlapas atskaitē](atskaites/62_izklajlapa.md).

## 6.6. Viktorīnas režīmi

| Komanda no `6.tēma` mapes | Kas notiek |
| --- | --- |
| `python uzdevumi/66.py` | Astoņi jautājumi no `dati/jautajumi_66.csv`. |
| `python uzdevumi/66.py --pamata` | Pieci uzdevumā dotie jautājumi sākotnējo pārbaudes piemēru atkārtošanai. |
| `python uzdevumi/66.py --jaukt` | Astoņi jautājumi nejaušā secībā. |
| `python uzdevumi/66.py --pamata --jaukt` | Pieci pamata jautājumi nejaušā secībā. |

Parastajā variantā ir pieci dotie un trīs papildināti jautājumi. Programma pieņem atbildes ar lielajiem burtiem un atstarpēm. Ja ievadīts kas cits nekā `a`, `b` vai `c`, to pašu atbildi prasa atkārtoti. Par nepareizu atbildi parāda pareizo variantu.

Pēc spēles programma saglabā piecus labākos rezultātus un izdrukā to vidējo ar vienu ciparu aiz komata. Piecu un astoņu jautājumu rezultātiem ir atsevišķi faili, jo maksimālais punktu skaits atšķiras.

| Jautājumu fails | Rezultātu fails | Pareizās atbildes bez sajaukšanas |
| --- | --- | --- |
| [dati/jautajumi_66.csv](dati/jautajumi_66.csv) | [dati/rezultati_66.json](dati/rezultati_66.json) | b, a, b, c, c, b, a, c |
| [dati/jautajumi_66_pamata.csv](dati/jautajumi_66_pamata.csv) | [dati/rezultati_66_pamata.json](dati/rezultati_66_pamata.json) | b, a, b, c, c |

Viktorīnas rezultātu failos ir **demonstrācijas spēles**: `Raivis` — 8 un `Spēlētājs 2` — 2 punkti parastajā režīmā; `Raivis` — 5 un `Spēlētājs 2` — 1 punkts pamata režīmā. Izmantots tikai piemēra vārds un nepersonisks spēlētāja apzīmējums. Ja rezultātu JSON izdzēš, programma nākamās spēles beigās to izveido no jauna. Ja fails eksistē, bet nav derīgs JSON, programma paziņo par kļūdu un to nepārraksta.

## Rakstiskās atbildes un secinājumi

- [6.1.–6.3. uzdevumu atbildes](atskaites/61_63_atbildes.md) — failu režīmi, JSON parametri, CSV saites, atstarpes, datu tipi un meklēšana.
- [6.4.–6.5. uzdevumu atbildes](atskaites/64_65_atbildes.md) — rezultātu papildināšana, TOP 5, dublikāti, statistika un secinājums.
- [6.6. uzdevumu skaidrojums](atskaites/66_atbildes.md) — piecu funkciju lomas, aizpildāmās vietas, režīmi un papildu uzdevums.
- [Visas 30 pašpārbaudes atbildes](atskaites/PASPARBAUDES.md) — pareizā varianta numurs un īss skaidrojums katram jautājumam. Katras nodarbības sākuma tests atkārto iepriekšējās nodarbības vielu.

Pašpārbaudes ir atrisinātas šajos failos. Vietnes veidlapas nav iesniegtas, un rezultāti skolotājam nav nosūtīti.

## Galvenie aprēķinu rezultāti

6.5. dotajām desmit spēlēm:

| Rādītājs | Rezultāts |
| --- | ---: |
| Punktu summa | 915 |
| Vidējais ar visiem 10 ierakstiem | 91,5 |
| Vidējais bez zināmā testa ieraksta `TESTS` | 101,7 |
| Apzīmējuma `Raivis` ierakstu skaits | 3 |
| Apzīmējumu `Spēlētājs 2`, `Spēlētājs 3` un `Spēlētājs 4` ierakstu skaits katram | 2 |
| Visu lokāciju apmeklējumu summa | 26 |
| Meža apmeklējumu īpatsvars | 15/26 ≈ 57,7 % |

Secinājums: mežs šajos datos ir apmeklēts visbiežāk. No apmeklējumu skaita vien nevar noteikt iemeslu. Var izmēģināt padarīt pils izvēli pievilcīgāku un pēc izmaiņas savākt jaunus datus salīdzinājumam.

## Pārbaudes

Programmas ir reāli palaistas. Pārbaudīta `w` un `a` atšķirība, CSV mērķa `99` atpazīšana, kļūdaino ID izlaišana, TOP 5 un dublikāti, uzdevumā prasītā statistika un viktorīnas darbība starp vairākām palaišanām.

Viktorīnai veikta **21 pārbaude**, tostarp:

- `" B "`, `a`, `b`, `c`, `c` pamata režīmā dod **5/5**;
- visas atbildes `a` pamata režīmā dod **1/5**;
- astoņas pareizas atbildes dod **8/8**;
- nederīgu atbildi prasa atkārtoti;
- pēc septiņām spēlēm saglabājas tikai labākie pieci rezultāti;
- `--jaukt` saglabā katru jautājumu un pareizo atbildi;
- CSV pievienots devītais jautājums darbojas bez programmas izmaiņām.

Pārbaužu pieraksti:

- [6.1.–6.3. faktiskā izvade](atskaites/61_63_palaisanas.txt)
- [6.4.–6.5. pārbaudes](atskaites/64_65_parbaudes.txt)
- [6.6. pārbaudes](atskaites/66_parbaudes.txt)
- [Failu ceļu pārbaude](atskaites/celu_parbaude.txt)

## Uzdevumu avoti

1. [6.1. Failu I/O](https://ebskola.lv/programmesana1/prog1_6/prog1_61)
2. [6.2. Digitālais rīks](https://ebskola.lv/programmesana1/prog1_6/prog1_62)
3. [6.3. Datu transformācija](https://ebskola.lv/programmesana1/prog1_6/prog1_63)
4. [6.4. Rezultātu tabulas](https://ebskola.lv/programmesana1/prog1_6/prog1_64)
5. [6.5. Analīze un vizualizācija](https://ebskola.lv/programmesana1/prog1_6/prog1_65)
6. [6.6. Viktorīna ar rezultātu tabulu un vērtēšanas kritēriji](https://ebskola.lv/programmesana1/prog1_6/prog1_66)

Dotie pieci viktorīnas jautājumi un 6.5. statistikas punktu vērtības pārņemti no uzdevuma, lai pārbaudes atbilstu prasītajiem piemēriem. Personvārdi datu piemēros aizstāti ar `Raivis` un nepersoniskiem spēlētāju apzīmējumiem; testa ieraksts nosaukts `TESTS`. Punktu vērtības un atkārtojumu skaits ir saglabāti. Pārējie dati un programmu papildinājumi sagatavoti šim risinājumam.
