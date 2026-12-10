# 6.4. un 6.5. uzdevumu atbildes

No `6.tēma` mapes programmas palaiž ar `python 64.py`, `python 64_pamatdarbs.py` un `python 65.py`. No GitHub krātuves saknes izmanto, piemēram, `python "6.tēma/65.py"`. Katrā programmā konstante `MAPE = Path(__file__).resolve().parent` nosaka pašas programmas mapi, tāpēc JSON failus vienmēr nolasa un saglabā blakus tai. Programmas nemaina termināļa darba mapi.

## 6.4. Rezultātu tabulas

Risinājuma gala programma ir `64.py`. Tā prasa spēlētāja vārdu un punktu skaitu, nolasa saglabātos rezultātus un atjaunina labāko piecinieku. Punktus ievada kā veselu, nenegatīvu skaitli. Vārdu salīdzināšana šajā vienkāršajā variantā ir reģistrjutīga: `Raivis` un `raivis` tiek uztverti kā atšķirīgi spēlētāju apzīmējumi.

### 1. uzdevums. Faila nolasīšana

Ja `64_scores.json` vēl nav izveidots, nolasīšana bez kļūdu apstrādes izraisa `FileNotFoundError`. Ar `try` un `except FileNotFoundError` programma tā vietā izveido `top = []`. Pirmajā palaišanā no tukšas darba mapes pārbaudē izdrukājās `Iepriekšējie rezultāti: []`.

Ja fails eksistē, bet tajā nav derīga JSON, rodas `json.JSONDecodeError`. Šis gadījums ir apstrādāts atsevišķi: programma paskaidro problēmu un sāk jaunu sarakstu. Šajā mācību variantā pēc jauna rezultāta ievades bojātais fails tiek pārrakstīts.

### 2. uzdevums. Pievienošana un saglabāšana

Šī posma programma ir `64_pamatdarbs.py`. Tā katrā palaišanā pievieno vienu parauga ierakstu ar vārdu `Raivis` un 120 punktiem. Lai nesajauktu šo eksperimentu ar gala TOP 5, tā izmanto atsevišķu failu `64_pamatdarbs_scores.json`.

Pārbaudē, sākot bez datu faila, pēc pirmās palaišanas bija **1**, pēc otrās **2**, pēc trešās **3** ieraksti. Komplektā iekļautajā failā jau ir šo trīs palaišanu rezultāts. Nākamā palaišana tam pievienos ceturto ierakstu.

Rakstīšanai izmanto `"w"`, jo JSON failā jāieraksta viens pilns atjaunināts saraksts. Vecie dati pirms tam tiek nolasīti atmiņā un papildināti. Ja ar `"a"` vienkārši pievienotu vēl vienu sarakstu aiz pirmā, iegūtu vairākus atsevišķus JSON objektus, kurus `json.load()` kā vienu dokumentu nenolasītu.

### 3. uzdevums. TOP 5

`key=lambda x: x["punkti"]` kārtošanai izvēlas katra ieraksta punktu skaitu. `reverse=True` sakārto dilstoši. Piemēram, pārbaudē sešu spēlētāju rezultāti bija 120, 95, 145, 60, 90 un 200; pēc kārtošanas un pirmo piecu izvēles failā palika **200, 145, 120, 95, 90**.

Ar `reverse=False` šos piecus punktu skaitus iegūst augošā secībā: **90, 95, 120, 145, 200**. Rezultātu tabulai tas nederētu, jo pirmais būtu zemākais rezultāts. Gala programmā atjaunots `True`.

`top[:5]` izveido sarakstu ar pirmajiem, ne vairāk kā pieciem elementiem. Ja ir tikai trīs ieraksti, rezultātā paliek visi trīs; kļūda nerodas. `enumerate(top, 1)` piešķir vietu numurus, sākot ar 1.

### Papildu uzdevums. Atkārtots vārds

Gala programmā cikls pārbauda, vai šis vārds jau ir saglabāts. Ja ir, punktus maina tikai tad, ja jaunais skaits ir lielāks. Ja vārda vēl nav, pievieno jaunu vārdnīcu.

Pārbaudē ar apzīmējumu `Raivis` ievadīti **120**, pēc tam **150**, pēc tam **80** punkti. Palika viens šī spēlētāja ieraksts ar **150** punktiem. Vienādu punktu gadījumā agrākais ieraksts nemainās.

Komplektā esošais `64_scores.json` satur pārbaudes rezultātus ar anonimizētiem spēlētāju apzīmējumiem:

| Vieta | Spēlētājs | Punkti |
| --- | --- | ---: |
| 1 | Spēlētājs 5 | 200 |
| 2 | Raivis | 150 |
| 3 | Spēlētājs 3 | 145 |
| 4 | Spēlētājs 2 | 95 |
| 5 | Spēlētājs 6 | 90 |

Tie demonstrē faila saglabāšanos pēc programmas aizvēršanas. Programmā nav visu agrāko spēļu arhīva: tā saglabā tikai pašreizējo labāko piecinieku.

## 6.5. Analīze un vizualizācija

Programma `65.py` nolasa `65_scores.json`. Tajā saglabātas visu desmit uzdevuma ierakstu punktu vērtības un atkārtošanās biežumi; spēlētāju apzīmējumi ir anonimizēti. Vispirms tiek analizēts pilnais saraksts, pēc tam variants bez zināmā testa ieraksta `TESTS`.

### 1. uzdevums. Summa, vidējais un biežumi

Punktu summa:

`120 + 95 + 145 + 80 + 60 + 110 + 135 + 70 + 0 + 100 = 915`.

Pilnajā sarakstā ir 10 ieraksti, tāpēc vidējais ir **915 / 10 = 91,5 punkti**. Terminālis lieto decimālo punktu un izdrukā `91.5`.

| Vārds | Biežums |
| --- | ---: |
| Raivis | 3 |
| Spēlētājs 2 | 2 |
| Spēlētājs 3 | 2 |
| Spēlētājs 4 | 2 |
| TESTS | 1 |

Izņemot tikai testa ierakstu `TESTS`, paliek 9 ieraksti. Punktu summa nemainās, bet vidējais ir **915 / 9 = 101,666…**, noapaļojot **101,7**. Tas ir aptuveni par **10,2 punktiem** lielāks nekā sākumā. Šeit izņemam `TESTS`, jo ar šo apzīmējumu saglabāts uzdevumā norādītais testa ieraksts. Īsta spēlētāja nulles rezultāts būtu jāsaglabā.

`:.1f` parāda skaitli ar vienu ciparu aiz decimālzīmes. Pirms dalīšanas programma pārbauda ierakstu skaitu. Tukšam sarakstam vidējais nav definēts, tāpēc tiek izdrukāts paskaidrojums; `ZeroDivisionError` nerodas.

### 2. uzdevums. Diagramma

Vienam `#` atbilst viens gadījums. Meža stabiņā ir 15 simboli, alas stabiņā 8, pils stabiņā 3. Programma izdrukā abus noformējuma variantus.

`{vieta:10}` rezervē tekstam vismaz 10 rakstzīmju platu lauku, vajadzības gadījumā pievienojot atstarpes labajā pusē. Tā kā visi trīs nosaukumi ir īsāki par 10 rakstzīmēm, stabiņi sākas vienā kolonnā. Bez `:10` katrs stabiņš sākas tūlīt pēc sava nosaukuma, tāpēc tie nav izlīdzināti. Garākus nosaukumus šis formatējums nesaīsina.

### 3. uzdevums. Secinājums un ieteikums

Visbiežāk izvēlēts **Mežs — 15 gadījumi**. Kopā ir **15 + 8 + 3 = 26 gadījumi**, tāpēc meža īpatsvars ir **15 / 26 × 100 ≈ 57,7 %**.

**Secinājums:** šajos datos mežs veido vairāk nekā pusi no reģistrētajām vietu izvēlēm, savukārt pils izvēlēta 3 no 26 gadījumiem jeb aptuveni 11,5 %. No šiem skaitļiem nevar droši noteikt, kāpēc spēlētāji izvēlas vienu vietu biežāk.

**Ieteikums:** pilī pievienot jaunu uzdevumu, savākt nākamos spēļu datus un pārbaudīt, vai pils izvēļu īpatsvars pieaug. Tas būtu konkrēts spēles līdzsvarošanas eksperiments.

**Pašpārbaude:** spēles līdzsvarošana jeb *Game Balancing* ir spēles noteikumu, grūtības un izvēļu pielāgošana, izmantojot spēlēšanas datus.

### Papildu uzdevums. Sakārtota diagramma

Kārtojot pēc biežuma dilstoši, secība ir **Mežs (15), Ala (8), Pils (3)**. Zem diagrammas izdrukājas **Kopā: 26**. Sākotnējā vārdnīcā elementi jau ir šajā secībā, tāpēc attēls nemainās, tomēr kārtošana nodrošina pareizu secību arī pēc skaitļu maiņas.

## Pārbaudes

Programmas patiešām palaistas atsevišķā pagaidu mapē. Pārbaudīta pirmā palaišana, trīs atkārtotas saglabāšanas, seši atšķirīgi spēlētāji, labāks un sliktāks atkārtots rezultāts, tukša un nederīga ievade, tukšs un bojāts JSON, abi statistikas varianti un tukšs datu saraksts. Pārbaužu rezultāti un anonimizēta pilnās `65.py` izdrukas kopija ir `64_65_parbaudes.txt` šajā pašā atskaišu mapē. Pēc failu ceļu precizēšanas visas trīs programmas palaistas arī no citas darba mapes; rezultāti ir `celu_parbaude.txt`.

## Uzdevumu avoti

- [6.4. Rezultātu tabulas](https://ebskola.lv/programmesana1/prog1_6/prog1_64)
- [6.5. Analīze un vizualizācija](https://ebskola.lv/programmesana1/prog1_6/prog1_65)

Risinājumi un paskaidrojumi sagatavoti 2026. gada 10. decembrī.
