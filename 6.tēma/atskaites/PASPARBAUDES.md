# 6. tēmas pašpārbaudes testu atbildes

Sagatavots: 2026. gada 10. decembrī. Līmenis: 12. klase, Programmēšana I.

Pārbaudītas visas sešas nodarbību saites **Sākt testu**: katrā testā ir pieci jautājumi, kopā **30 jautājumi**. Katrs tests atkārto iepriekšējās nodarbības vielu. Tāpēc 6.1 nodarbības tests ir par 5.6 kāršu spēli, bet 6.6 nodarbības tests ir par 6.5 datu analīzi.

Šeit ir atbildes un pamatojumi. Testi vietnē nav iesniegti; tās iesniegšanas poga nosūta rezultātu skolotājam.

## Ātrā atbilžu tabula

Varianta numurs norāda pareizās atbildes vietu starp četriem piedāvātajiem variantiem pārbaudītajā lapā. Ja vietnē secība mainās, vadies pēc atbildes satura nākamajās sadaļās.

| Saite nodarbībā | Tests par | 1. jautājums | 2. jautājums | 3. jautājums | 4. jautājums | 5. jautājums |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 | 5.6 kāršu spēli | 2. variants | 3. variants | 4. variants | 1. variants | 2. variants |
| 6.2 | 6.1 failiem | 2. variants | 3. variants | 4. variants | 1. variants | 2. variants |
| 6.3 | 6.2 CSV un tabulu | 3. variants | 1. variants | 2. variants | 4. variants | 3. variants |
| 6.4 | 6.3 datu pārveidošanu | 2. variants | 1. variants | 3. variants | 4. variants | 2. variants |
| 6.5 | 6.4 rezultātu tabulu | 3. variants | 1. variants | 4. variants | 3. variants | 2. variants |
| 6.6 | 6.5 analīzi | 2. variants | 3. variants | 1. variants | 4. variants | 2. variants |

## 6.1 nodarbības saite: atkārtojums par 5.6

Avots: [5.6 atkārtojuma tests](https://ebskola.lv/programmesana1/prog1_6/testi/prog1_61_test).

| Nr. | Pareizā atbilde un skaidrojums |
| --- | --- |
| 1. | **Kārtīm izmanto sarakstu, savukārt spēles rādītājiem — vārdnīcu.** Kāršu pozīcijas nosaka indeksi; mēģinājumu skaitu un citus rādītājus var ērti iegūt pēc to atslēgām. |
| 2. | **`random.shuffle(klajs)` pārkārto esošā saraksta elementus nejauši.** Kāršu skaits un kāršu vērtības paliek tās pašas. |
| 3. | **`2`.** Sākotnējai nullei divas reizes pieskaita vienu. |
| 4. | **`True`.** Spēlētāja 1. un 4. pozīcija atbilst indeksiem 0 un 3; abās vietās glabājas vienāda vērtība. |
| 5. | **`statuss["atrasti_pari"] == 4`.** Uzvarai jāatrod visi četri pāri; mēģinājumu skaits var būt lielāks. |

## 6.2 nodarbības saite: atkārtojums par 6.1

Avots: [6.1 atkārtojuma tests](https://ebskola.lv/programmesana1/prog1_6/testi/prog1_62_test).

| Nr. | Pareizā atbilde un skaidrojums |
| --- | --- |
| 1. | **`"w"`.** Šajā režīmā esošais fails tiek iztukšots, pirms tajā sāk ierakstīt jauno saturu. |
| 2. | **3 rindas.** Sākumā ir viena; katra no divām palaišanām ar `"a"` pievieno vēl vienu. |
| 3. | **`FileNotFoundError`.** Lasīšanas režīms neveido trūkstošu failu. |
| 4. | **`with` nodrošina faila aizvēršanu pēc tā bloka izpildes.** Aizvēršana notiek arī izņēmuma gadījumā. |
| 5. | **`indent=4` veido pārskatāmu JSON izkārtojumu ar četru atstarpju atkāpēm katram ligzdojuma līmenim.** Tas nemaina saglabāto datu vērtības. |

## 6.3 nodarbības saite: atkārtojums par 6.2

Avots: [6.2 atkārtojuma tests](https://ebskola.lv/programmesana1/prog1_6/testi/prog1_63_test).

| Nr. | Pareizā atbilde un skaidrojums |
| --- | --- |
| 1. | **Izvēles A galamērķa identifikators.** Lauks `merkis_a` pasaka, kura lokācija būs nākamā. |
| 2. | **Lai atsevišķi mainītu spēles saturu.** Jaunu stāsta tekstu vai lokāciju pievieno tabulā, saglabājot to pašu vispārīgo nolasīšanas kodu. |
| 3. | **Vārdnīca ar galvenēm kā atslēgām.** Piemēram, aprakstu nolasa ar `rinda["teksts"]`. |
| 4. | **Izdrukā brīdinājumu par neesošu lokāciju 99.** Nosacījums ir patiess, jo sarakstā ir tikai identifikatori 1, 2 un 3. |
| 5. | **Testā izvēlies projekta mapi pie `62.py`.** Šajā uzdevumā programmu palaiž no tās pašas mapes. Precīzi: relatīvo ceļu Python rēķina no pašreizējās darba mapes, nevis vienmēr no programmas faila atrašanās vietas. |

Precizējuma avots: [Python funkcijas `open` dokumentācija](https://docs.python.org/3/library/functions.html#open).

## 6.4 nodarbības saite: atkārtojums par 6.3

Avots: [6.3 atkārtojuma tests](https://ebskola.lv/programmesana1/prog1_6/testi/prog1_64_test).

| Nr. | Pareizā atbilde un skaidrojums |
| --- | --- |
| 1. | **`"2"`.** `strip()` noņem atstarpes abos galos; rezultāta tips joprojām ir `str`. |
| 2. | **`str`.** Parastajā `DictReader` lietojumā skaitlis no CSV tiek nolasīts kā teksts; par veselu skaitli to pārveido ar `int()`. |
| 3. | **`ValueError`.** Teksts `2a` nav derīgs vesela skaitļa pieraksts. |
| 4. | **`Mežs`.** Pēc pārveidošanas atslēga ir vesels skaitlis 2, un tai piesaistīta otrā rinda. |
| 5. | **Vārdnīcā datus iegūst pēc atslēgas.** Nav jāraksta secīgs visu rindu pārmeklēšanas cikls. Sarakstā meklēšanai pēc ieraksta ID šāds cikls ir vajadzīgs. |

## 6.5 nodarbības saite: atkārtojums par 6.4

Avots: [6.4 atkārtojuma tests](https://ebskola.lv/programmesana1/prog1_6/testi/prog1_65_test).

| Nr. | Pareizā atbilde un skaidrojums |
| --- | --- |
| 1. | **Nolasīt → mainīt → ierakstīt.** Esošos rezultātus vispirms ievieto atmiņā, papildina sarakstu un saglabā visu atjaunoto sarakstu. |
| 2. | **`[]`.** Trūkstošais fails izraisa izņēmumu, kuru apstrādā `except`; programma sāk ar tukšu rezultātu sarakstu. |
| 3. | **Vienā failā vajadzīgs viens derīgs JSON dokuments ar rezultātu sarakstu.** Ar `"a"` pievienojot vēl vienu pilnu sarakstu, iegūtu divus blakus novietotus sarakstus un nederīgu JSON dokumentu. |
| 4. | **3. variants — spēlētājs ar 145 punktiem.** Tas ir lielākais dotais rezultāts, tāpēc dilstošā secībā šis ieraksts ir pirmais. |
| 5. | **3 atkārtojumi bez kļūdas.** Šķēlums `[:5]` paņem ne vairāk kā piecus pieejamos elementus. |

## 6.6 nodarbības saite: atkārtojums par 6.5

Avots: [6.5 atkārtojuma tests](https://ebskola.lv/programmesana1/prog1_6/testi/prog1_66_test).

| Nr. | Pareizā atbilde un skaidrojums |
| --- | --- |
| 1. | **`120.0`.** Vidējais ir `(120 + 95 + 145) / 3 = 120`; formatējums pievieno vienu ciparu aiz punkta. |
| 2. | **`2`.** Dotajā piemērā attiecīgais spēlētājs parādās divas reizes, tāpēc biežumu vārdnīcā viņa skaitītājs tiek palielināts divas reizes. |
| 3. | **`###`.** Virknes reizināšana ar 3 atkārto to trīs reizes. |
| 4. | **Nosaukumam atvēl vismaz 10 rakstzīmju platu lauku.** Īsāku tekstu papildina ar atstarpēm, tāpēc stabiņus var izlīdzināt. Garāks nosaukums netiek nogriezts. |
| 5. | **`58%`.** `15 / 26 × 100 = 57,6923…%`; formatējums `:.0f` noapaļo līdz veselam procentu skaitam. |

## Darba tvēruma pārbaude

Noslēguma vērtēšanas tabula: [6.6 projekts](https://ebskola.lv/programmesana1/prog1_6/prog1_66).

- Noslēguma darba pamatā ir viktorīnas programma, jautājumu CSV un rezultātu JSON.
- Jāpārbauda punktu skaitīšana, ievades tīrīšana, datu saglabāšana starp palaišanām un darbs bez iepriekšēja rezultātu faila.
- Padziļinātajā līmenī ir vismaz astoņi jautājumi, trīs paša izdomāti jautājumi, atkārtota nederīgas atbildes ievade un saglabātā TOP 5 vidējais.
- Papildu daļā paredzēta jautājumu sajaukšana. Sākotnējā piecu jautājumu pārbaude jāveic pirms šīs paplašināšanas vai ar atsevišķu piecu jautājumu datu kopu.
- Vērtē arī Git vēsturi: vismaz divus attiecīgās dienas saglabājumus; augstākajā līmenī — vismaz trīs jēgpilnus saglabājumus. Vajadzīgs nosūtīts saturs un krātuves saites iesniegšana.
- Katras funkcijas apraksts, autora vārds un datums, atstarpes starp funkcijām un saprotami nosaukumi ir daļa no prasībām.

## Precizējumi, lai neiemācītos nepareizu darbības principu

1. **Faila meklēšana.** `open("fails.csv")` izmanto pašreizējo darba mapi. Programmas mape un darba mape sakrīt tikai tad, ja tā programma ir palaista. Avots: [Python `open`](https://docs.python.org/3/library/functions.html#open).
2. **Mainīgie un `with`.** `with` neveido atsevišķu mainīgo tvērumu. Tajā izveidots saraksts vai vārdnīca pēc bloka joprojām ir pieejama tajā pašā funkcijā vai modulī. Vārdnīcas izveide katrā cikla atkārtojumā gan dzēstu iepriekš uzkrāto saturu. Avots: [Python izpildes modelis](https://docs.python.org/3/reference/executionmodel.html#naming-and-binding).
3. **Nepilnīga CSV rinda.** Parastās lauku vērtības ir virknes, taču iztrūkstošai kolonnai `DictReader` pēc noklusējuma var dot `None`. Tukšs, bet klātesošs lauks dod `""`. Avots: [Python `csv.DictReader`](https://docs.python.org/3/library/csv.html#csv.DictReader).
4. **Tukšas CSV rindas.** Pilnīgi tukšu rindu `DictReader` parasti izlaiž. Tā automātiski neveido vēl vienu jautājumu; nepilnīga rinda ar atdalītājiem ir cits gadījums. Tas pārbaudīts ar īsu Python piemēru.
5. **Statistikas secinājums.** 15 no 26 gadījumiem pierāda aptuveni 58% īpatsvaru. Bez datu nozīmes un papildu novērojumiem tas nepierāda, ka attiecīgā spēles vieta ir pārāk sarežģīta vai pārāk viegla.
6. **Nejauša secība.** Jautājumu sajaukšana var nejauši dot arī to pašu secību. Tāpēc pareizi ir teikt, ka secība tiek izvēlēta nejauši, nevis garantēt atšķirīgu secību katrā palaišanā.
