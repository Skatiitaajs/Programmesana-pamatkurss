# 6.6. Viktorīna ar rezultātu tabulu

Uzdevuma avots: https://ebskola.lv/programmesana1/prog1_6/prog1_66

## Izveidotie faili

- `uzdevumi/66.py` — programma ar piecām prasītajām funkcijām un funkciju `galvena()`.
- `dati/jautajumi_66.csv` — astoņi jautājumi: pieci dotie un trīs papildināti jautājumi.
- `dati/jautajumi_66_pamata.csv` — tieši pieci uzdevumā dotie jautājumi sākotnējo pārbaužu atkārtošanai.
- `dati/rezultati_66.json` — astoņu jautājumu spēles TOP 5.
- `dati/rezultati_66_pamata.json` — piecu jautājumu izmēģinājumu rezultāti.

Failu ceļus programma izveido attiecībā pret pašu `66.py`, tāpēc strādā arī tad, ja to palaiž no GitHub krātuves saknes. Datu faili joprojām atrodas atsevišķā `dati` mapē tēmas iekšpusē.

## 1. uzdevums: CSV nolasīšana

`ielasit_jautajumus(cels)` atver CSV ar `with open`, izmanto `csv.DictReader` un izveido sarakstu ar vārdnīcām. Atslēgas ir `jautajums`, `a`, `b`, `c`, `pareiza`. Atbilžu burtus notīra un pārveido par mazajiem burtiem, lai, piemēram, `" B "` un `"b"` tiktu salīdzināti vienādi.

Pamata failā ir 5 jautājumi, paplašinātajā failā — 8. Pirmās rindas dati abos ir vienādi: 7 × 8 pareizais variants ir **b**, jo atbilde ir **56**. Programmai nav jāmaina jautājumu cikls, lai nolasītu lielāku jautājumu skaitu.

## 2. uzdevums: jautājumi un punkti

Trūkstošā vārdnīcas atslēga ir `pareiza`. Par pareizu atbildi pieskaita vienu punktu. Par nepareizu atbildi punktus nepieskaita un parāda pareizo variantu. `return punkti` atrodas pēc cikla, lai tiktu uzdoti visi jautājumi.

Pamata jautājumu pareizās atbildes secībā: **b, a, b, c, c**. Ar `" B "`, `a`, `b`, `c`, `c` iegūst **5/5**. Atbildot visur `a`, iegūst **1/5**. Paplašinātajā failā pareizās atbildes ir **b, a, b, c, c, b, a, c**, un maksimālais rezultāts ir **8/8**.

Nederīga ievade, piemēram, `x` vai tukša atbilde, netiek vērtēta: `while` cikls prasa atbildi vēlreiz. Tukšu spēlētāja vārdu arī prasa ievadīt atkārtoti.

## 3. uzdevums: TOP 5 un datu saglabāšana

Trūkstošā `reverse` vērtība ir `True`, jo tabulas sākumā jābūt lielākajam punktu skaitam. Programma nolasa agrākos rezultātus, pievieno jauno, sakārto, atstāj pirmos piecus un saglabā visu JSON failu no jauna.

`FileNotFoundError` apstrāde ļauj pirmo spēli sākt ar tukšu sarakstu. `indent=4` veido četras atstarpes atkāpēm, bet `ensure_ascii=False` saglabā latviešu burtus tieši redzamā formā. Ja fails eksistē, bet ir bojāts JSON, programma par to paziņo un apstājas pirms spēles, nepārrakstot failu.

Pēc TOP 5 programma aprēķina **tieši saglabāto rezultātu** vidējo. Tas nav visu agrāko spēļu vidējais, jo ārpus TOP 5 palikušie ieraksti netiek saglabāti. Piecu un astoņu jautājumu režīmu rezultāti glabājas dažādos failos, jo tiem ir dažāds maksimālais punktu skaits.

## Papildu uzdevums un padziļinātais līmenis

Palaišanas parametrs `--jaukt` aktivizē `random.shuffle(jautajumi)`. Jautājums un tā atbilžu varianti paliek vienā vārdnīcā, tāpēc pareizā atbilde nepazūd. Numurus katrā spēlē veido no jauna ar `enumerate(..., start=1)`. Nejauša sajaukšana var arī atkārtot iepriekšējo secību — tā negarantē atšķirīgu secību katrās divās palaišanās.

Padziļinātajā variantā ir vismaz astoņi jautājumi, atkārtota nederīgas ievades prasīšana un TOP 5 vidējais ar vienu ciparu aiz komata. Funkcijām ir apraksti un kodā ir komentāri, kuri paskaidro lēmumu iemeslus.

## Palaišana no `6.tēma` mapes

```bash
python uzdevumi/66.py
python uzdevumi/66.py --pamata
python uzdevumi/66.py --jaukt
python uzdevumi/66.py --pamata --jaukt
```

No visas GitHub krātuves saknes var palaist, piemēram:

```bash
python "6.tēma/uzdevumi/66.py"
```

## Versiju vēsture un iesniegšana

Uzdevuma tehniskā pabeigšana prasa failus GitHub un vismaz trīs skaidri nosauktus darba posmu commit padziļinātajam līmenim. Publicēšanas faktisko statusu skatīt tēmas `README.md`. Skolotājam paredzēto saiti iesniedz viņa norādītajā sistēmā; atbilžu failu izveide pati par sevi nav iesniegšana.
