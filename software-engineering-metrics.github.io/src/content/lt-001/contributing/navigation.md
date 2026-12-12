# Navigacija: kaip veikia sugeneruoti failai

Kiekvienai kalbos versijai keturi navigacijos artefaktai generuojami iš tos versijos temų, o ne rašomi rankomis (plius `README.md`, kuris generuojamas vieną kartą pamatinei kalbos versijai `en-gb-oxendict`):

- `README.md` (turinys saugyklos pagrindiniame puslapyje; tik pamatinė kalbos versija)
- `locales/<locale>/index.md` (paskelbtos svetainės pagrindinis puslapis)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (dalykinė rodyklė su nuorodomis)

Jie sukuriami naudojant [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py). Nerašykite jų rankomis, nes kitas generavimas perrašys jūsų pakeitimą.

## Kada generuoti iš naujo

Paleiskite `just nav` (arba `python3 tools/gen_nav.py`), kai tik:

- pridedate, šalinate, pervadinate ar perkeliate temą, arba
- keičiate temos `# N.M Title` antraštę (turinys ją naudoja).

Jei pakeitėte ką nors `locales/en-gb-oxendict/` viduje, pirmiausia paleiskite `python3 tools/localize.py`, kad kitų trijų kalbos versijų temos (ir jų sugeneruoti pavadinimai) būtų atnaujintos, kol `gen_nav.py` jas skaito; žr. [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Kaip tai veikia

Kiekvienai kalbos versijai `gen_nav.py` perskaito kiekvieną `locales/<locale>/topics/*.md` failą, surūšiuoja pagal dešimtainį numerį, sugrupuoja pagal dalį ir:

- sukuria dalimis suskirstytą turinį iš kiekvienos temos H1 pavadinimo,
- įrašo jį į `locales/<locale>/index.md` ir `locales/<locale>/front-matter/table-of-contents.md` (o tik pamatinei kalbos versijai ir į `README.md`),
- peržiūri esmines temas (1–8 dalys) ieškodamas fiksuoto pagrindinių terminų sąrašo ir įrašo dalykinę rodyklę į `locales/<locale>/topics/09-07-index.md`.

Bendras šabloninis tekstas (įžanginė pastraipa, „Kaip skaityti šią knygą“, „Skersinės temos“ ir dalių pavadinimai) lokalizuojamas taip pat kaip temų tekstas, per `tools/localize.py` kalbos funkcijas, kad sugeneruoti puslapiai kiekvienoje kalbos versijoje skambėtų natūraliai.

Dalių pavadinimai yra `PART_TITLES` žodyne skripto viršuje. Generatorius naudoja dvitaškio stiliaus dalių antraštes („Part 2: Delivery and Flow Metrics“), niekada ilgųjų brūkšnių.

## Ko jis neliečia

Specifikacija saugyklos šaknyje (`spec/index.md`, `spec/structure.md` ir jos papildiniai) yra ranka rašytas tiesos šaltinis. Generatorius jos nerašo ir ji nėra paskelbtos svetainės dalis. Jei keičiate struktūrą, patys atnaujinkite `spec/structure.md`, tada paleiskite `just nav` išvestiniams failams ir `just test`, kad patvirtintumėte, jog viskas sutampa.
