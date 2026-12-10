# 6.1.–6.3. uzdevumu atbildes un novērojumi

Programmas paredzētas Python 3. No `6.tēma` mapes tās palaiž ar `python 61.py`, `python 62.py` un `python 63.py`. No GitHub krātuves saknes izmanto, piemēram, `python "6.tēma/62.py"`. Papildu bibliotēkas nav jāinstalē. Visām teksta datu darbībām norādīts UTF-8 kodējums.

Katrā programmā `MAPE = Path(__file__).resolve().parent` nosaka pašas programmas mapi. Izteiksme `MAPE / "62_pasaule.csv"` izveido pilnu ceļu uz blakus esošo datu failu. Tāpēc datus nolasa un saglabā `6.tēma` iekšpusē arī tad, ja terminālis atrodas citur. Programmas nemaina termināļa darba mapi.

## 6.1. Failu lasīšana un rakstīšana

### 1. uzdevums. Teksta fails

Programma izveido `61_dati.txt` un ieraksta vienu rindu. Pēc tam fails tiek nolasīts ar `read()`, un terminālī parādās tas pats saturs. `with open(...)` beigās fails tiek automātiski aizvērts, arī tad, ja blokā rodas izņēmums.

### 2. uzdevums. Režīmu salīdzinājums

| Darbība | Prognoze | Pārbaudītais rezultāts |
| --- | --- | --- |
| Pirmais ieraksts režīmā `w` | Viena rinda | Viena rinda |
| Vēl divas rakstīšanas reizes režīmā `w` | Viena rinda pēc katras reizes | Viena rinda pēc katras reizes |
| Divas pievienošanas reizes režīmā `a` | Vispirms divas, tad trīs rindas | Vispirms divas, tad trīs rindas |
| Neesoša faila atvēršana režīmā `r` | Kļūda | `FileNotFoundError` |

**Secinājums:** `w` pārraksta iepriekšējo saturu, bet `a` pievieno jauno saturu beigās. `r` tikai lasa un neizveido trūkstošu failu. Programmā abas atkārtotās rakstīšanas reizes izpilda cikls, lai eksperimenta rezultātu var redzēt vienā palaišanā. Visa programma sāk eksperimentu no jauna, tādēļ tās beigās `61_dati.txt` ir trīs rindas.

### 3. uzdevums. Spēles dati JSON formātā

Vārdnīcā ir spēlētāja vārds, **120 punkti** un materiālu saraksts. Pēc saglabāšanas un nolasīšanas punktu skaits joprojām ir 120.

- `indent=4` sakārto JSON tekstu ar četru atstarpju atkāpēm katram ligzdojuma līmenim, lai struktūru būtu vieglāk lasīt.
- `ensure_ascii=False` ļauj failā tieši redzēt latviešu burtus. Bez šī parametra, piemēram, `ķ` tiek pierakstīts kā `\u0137`.
- Šī atšķirība maina faila teksta izskatu. `json.load()` abus variantus nolasa vienādās Python vērtībās.

Salīdzinājumam pievienoti `61_save.json` un `61_save_ascii.json`. Galvenajā failā saglabāts salasāmais variants ar `ensure_ascii=False`.

### Papildu uzdevums. Piecu rindu nolasīšana

Atsevišķajam failam `61_rindas.txt` katrā palaišanā tiek pievienoti pieci vārdi. Cikls nolasa un saskaita visas faila rindas. Tīrā mapē pēc pirmās palaišanas bija **5 rindas**, pēc otrās — **10 rindas**.

`strip()` noņem tukšuma simbolus no teksta sākuma un beigām, arī rindas beigu simbolu `\n`. Tāpēc `print(rinda.strip())` nerada papildu tukšu rindu starp vārdiem. Tas nenoņem atstarpes teikuma vidū.

Komplektā iekļauts pirmās palaišanas piemēra fails ar piecām rindām. Palaižot programmu šajā jau sagatavotajā mapē, to skaits palielināsies līdz desmit.

## 6.2. Stāsta tabula un CSV

### 1. uzdevums. Trīs lokācijas

Izveidots savs stāsts par pazudušu observatoriju. Tabulas saturs ir failā `62_pasaule.csv`; tas ir arī izklājlapā importējamais datu fails.

| ID | Lokācija | A izvēles mērķis | B izvēles mērķis |
| --- | --- | --- | --- |
| 1 | Upes krasts | 2 | 3 |
| 2 | Meža taka | 3 | 1 |
| 3 | Observatorijas tornis | 2 | 1 |

Visi trīs ID ir unikāli. Pilnajā CSV ir galvenes `id`, `nosaukums`, `teksts`, `izvele_a`, `merkis_a`, `izvele_b`, `merkis_b`, kā arī apraksti un izvēļu nosaukumi.

### 2. uzdevums. CSV nolasīšana

`csv.DictReader` katru datu rindu pārvērš par vārdnīcu, izmantojot pirmo rindu kā atslēgu nosaukumus. Programma izdrukā **trīs vārdnīcas**. Nolasītie ID un mērķi šajā uzdevumā ir teksts, tāpēc salīdzināts tiek teksts ar tekstu.

`list(csv.DictReader(fails))` saglabā visas rindas sarakstā. Tas ļauj pa tām iet vairākas reizes. Pats `DictReader` ir iterators: pēc nolasīšanas līdz beigām otrs cikls vairs neko neizlasīs.

Stāsta tekstos ir komati. CSV failā šie lauki ir pēdiņās, un `csv` modulis tos pareizi atpazīst kā vienu lauku. Tāpēc tabulas nolasīšanai neder vienkārša dalīšana ar `split(',')`.

### 3. uzdevums. Saišu pārbaude

Sākumā programma apkopo visus ID un pēc tam pārbauda abus katras lokācijas mērķus. Sākotnējā tabulā kļūdu nav.

Eksperimentā izveidota tabulas kopija `62_parbaude.csv`, un pirmās lokācijas A mērķis nomainīts uz **99**. Pēc faila saglabāšanas un atkārtotas nolasīšanas programma pamanīja, ka šāda lokācija nepastāv. Tad kopijā tika atjaunots pareizais mērķis **2**, fails saglabāts vēlreiz, un brīdinājums pazuda. Gala kopijā dati sakrīt ar sākotnējo CSV.

**Secinājums:** izmaiņas izklājlapā Python redz tikai pēc jauna CSV eksporta un faila nolasīšanas. Jāpārbauda gan precīzs faila nosaukums, gan tas, vai eksportēta jaunākā tabulas versija.

### Papildu uzdevums. Otra izvēle

Katrai vietai pievienota B izvēle, programma izdrukā abu izvēļu nosaukumus un pārbauda abus mērķus. Atsevišķā pārbaudē arī `merkis_b = 99` tika atpazīts kā kļūda.

## 6.3. Datu tīrīšana un pārveidošana

### 1. uzdevums. Atstarpes un datu tips

`63_pasaule.csv` veidots no iepriekšējās tabulas. Otrās vietas ID apzināti ierakstīts ar atstarpēm: ` 2 `.

| Izteiksme | Rezultāts |
| --- | --- |
| `repr(" 2 ")` | `' 2 '` — atstarpes ir redzamas |
| `repr(" 2 ".strip())` | `'2'` |
| `int(" 2 ".strip())` | `2` |
| `type(int(" 2 ".strip()))` | `<class 'int'>` |
| `int(" 2 ")` | `2` |
| `" 2 " == "2"` | `False` |
| `" 2 ".strip() == "2"` | `True` |

**Secinājums:** `int()` pieļauj atstarpes skaitļa sākumā un beigās, bet precīzs teksta salīdzinājums tās ņem vērā. Tāpēc `strip()` ir vajadzīgs tīrai un vienādai teksta salīdzināšanai.

### 2. uzdevums. Vārdnīca pēc ID

Vārdnīcas `pasaules_karte` atslēgas ir veseli skaitļi. Ar `pasaules_karte[2]["teksts"]` iegūst otrās vietas aprakstu, neizmantojot meklēšanas ciklu. Apraksts sakrīt ar CSV, un vārdnīcā ir **3 derīgas lokācijas**. Pašā rindas vārdnīcā dati joprojām ir CSV teksts; skaitliska ir ārējās vārdnīcas atslēga.

### 3. uzdevums. Meklēšana

ID 3 atrodas saraksta trešajā rindā, tādēļ programma līdz tā atrašanai pārbauda **3 rindas**. Vārdnīcā izmanto vienu tiešu piekļuvi pēc atslēgas `pasaules_karte[3]`. Tas nenozīmē, ka dators neveic nevienu darbību; vienkārši nav jāpārlasa saraksts.

Ja ir 50 lokācijas un vajadzīgā atrodas saraksta beigās, secīgai meklēšanai vajadzīgas **50 pārbaudes**. Ja vajadzīgā ir sākumā, pietiek ar vienu. Vārdnīcas piekļuve pēc atslēgas parasti neprasa visu iepriekšējo elementu pārskatīšanu.

**Kad izvēlēties sarakstu?** Saraksts ir piemērots, ja vajag iziet cauri visiem ierakstiem noteiktā secībā vai saglabāt vairākus vienādus ierakstus. Vārdnīca ir piemērota, ja ieraksti bieži jāatrod pēc unikāla ID. Vārdnīcas izveidei sākumā vienreiz jāapstrādā visas rindas.

### Papildu uzdevums. Bojāti ID

Tabulai pievienotas divas pārbaudes rindas: vienā ID ir `abc`, otrā — tukša vērtība. Abas pārvēršanas ar `int()` rada `ValueError`. Programma šo kļūdu noķer ar `try` un `except ValueError`, izdrukā brīdinājumu un ar `continue` pāriet pie nākamās rindas. Derīgās lokācijas ielādējas, un programma turpina darbu.

**Precizējums par mainīgajiem:** Python `with` bloks un `for` cikls paši par sevi neveido jaunu mainīgo darbības apgabalu. Vārdnīcu tomēr izveido pirms cikla, jo `pasaules_karte = {}` cikla iekšpusē katrā atkārtojumā izdzēstu jau uzkrātos ierakstus.

## Veiktā pārbaude

Visas trīs programmas izpildītas ar Python 3 atsevišķā pagaidu mapē. Pārbaudīti failu faktiskie dati, JSON vienādība, rindu skaits pēc atkārtotas palaišanas, abi neesošo mērķu varianti un bojātu CSV rindu apstrāde. Visas pārbaudes izdevās. Pirmās palaišanas pilnās izvades anonimizēta kopija ir `atskaites/61_63_palaisanas.txt`. Pēc failu ceļu precizēšanas katra programma vēlreiz palaista no citas darba mapes; pārbaude aprakstīta `atskaites/celu_parbaude.txt`.

## Uzdevumu avoti

- [6.1. Failu I/O](https://ebskola.lv/programmesana1/prog1_6/prog1_61)
- [6.2. Digitālais rīks](https://ebskola.lv/programmesana1/prog1_6/prog1_62)
- [6.3. Datu transformācija](https://ebskola.lv/programmesana1/prog1_6/prog1_63)

