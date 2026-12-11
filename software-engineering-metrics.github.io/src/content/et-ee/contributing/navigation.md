# Navigeerimine: kuidas genereeritud failid töötavad

Iga lokaadi kohta genereeritakse selle lokaadi teemadest neli navigatsiooniartefakti, neid ei kirjutata käsitsi (lisaks `README.md`, mis genereeritakse ainult viitelokaadi `en-gb-oxendict` jaoks):

- `README.md` (sisukord hoidla avalehel; ainult viitelokaat)
- `locales/<locale>/index.md` (avaldatud saidi avaleht)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (aineregister koos linkidega)

Neid toodab [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py). Ärge muutke neid käsitsi, sest järgmine genereerimine kirjutab teie muudatuse üle.

## Millal uuesti genereerida

Käivitage `just nav` (või `python3 tools/gen_nav.py`) alati, kui:

- lisate, eemaldate, nimetate ümber või nummerdate ümber teema, või
- muudate teema pealkirja `# N.M Title` (sisukord kasutab seda).

Käivitage kõigepealt `python3 tools/localize.py`, kui muutsite midagi kaustas `locales/en-gb-oxendict/`, et teise kolme lokaadi teemad (ja nende genereeritud pealkirjad) oleksid ajakohased enne, kui `gen_nav.py` neid loeb; vt [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Kuidas see töötab

Iga lokaadi puhul loeb `gen_nav.py` kõik failid `locales/<locale>/topics/*.md`, sorteerib kümnendnumbri järgi, rühmitab osade kaupa ning:

- koostab iga teema H1 pealkirjadest osade kaupa sisukorra,
- kirjutab selle faili `locales/<locale>/index.md` ja `locales/<locale>/front-matter/table-of-contents.md` (ja ainult viitelokaadi puhul faili `README.md`),
- läbib sisulised teemad (1. kuni 8. osa) kindla põhiterminite loendi suhtes ja kirjutab aineregistri faili `locales/<locale>/topics/09-07-index.md`.

Ühine standardtekst (sissejuhatav lõik, „Kuidas seda raamatut lugeda", „Läbivad teemad" ja osade pealkirjad) lokaliseeritakse samamoodi kui teemade tekst, skripti `tools/localize.py` lokaadifunktsioonidega, nii et genereeritud lehed kõlavad igas lokaadis loomulikult.

Osade pealkirjad on sõnastikus `PART_TITLES` skripti alguse lähedal. Generaator kasutab kooloniga osapäiseid („Part 2: Delivery and Flow Metrics"), mitte kunagi em-kriipse.

## Mida see ei puuduta

Hoidla juurkausta spetsifikatsioon (`spec/index.md`, `spec/structure.md` ja kaaslased) on käsitsi kirjutatud tõe allikas. Generaator ei kirjuta seda ja see ei kuulu avaldatud saidile. Kui muudate struktuuri, uuendage `spec/structure.md` ise, seejärel käivitage tuletatud failide jaoks `just nav` ja `just test`, et kinnitada, et kõik klapib.
