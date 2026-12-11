# Kirjutamine: teemade kirjutamine ja muutmine

## Enne kirjutamist

- Lugege [stiilireegleid](style-rules.md) ja hoidla juurkausta faili `spec/conventions.md`.
- Vaadake hoidla juurkausta failist `spec/structure.md`, kuhu teema sobib ja mis number sellel peaks olema.

## Uue teema kirjutamine

1. Valige osa ja selle osa järgmine vaba kümnendnumber. Numeratsioon on järjestikune, seega võtab uus teema tavaliselt oma osa viimasele järgneva numbri.
2. Looge fail `locales/en-gb-oxendict/topics/PP-CC-slug.md` (nullidega täidetud, sidekriipsudega eesliide, näiteks `02-01-...`) [teema mallist](chapter-template.md). Kirjutage Oxfordi õigekirjas (vt `spec/oxford-spelling.md`); ärge muutke teisi kolme lokaati kunagi otse.
3. Kirjutage malli järgi. Iga sisuteema vajab kõiki oma jaotisi: ülevaade, põhiprintsiibid, soovitused, kompromissid (tabeliga), aruteluküsimused, sektori vaade (idufirma, väikeettevõte, suurettevõte, valitsus), näited (üks ettevõttest ja üks valitsusest), ärianalüüs, antimustrid, viietasemeline küpsusmudel, arutelu ideed, peamised järeldused ja viited.
4. Nimetage mängimise vektor. Iga mõõdikuperekond vajab selget vastust küsimusele „kuidas meeskond paneb selle numbri hea välja nägema, parandamata asja, mida see mõõdab, ja milline kaitsemõõdik selle tabab" (vt teema 1.2).
5. Defineerige terminid esmakordsel kasutamisel. Lisage põhimõistetele Wikipedia lingid esmamainimisel, ainult jooksvas tekstis.
6. Viidake seotud teemadele kümnendnumbriga, näiteks „(teema 2.1)".
7. Lisage teema faili `spec/structure.md`.
8. Kui osa sissejuhatus (N.0) loetleb oma teemad, lisage sinna loendipunkt.
9. Käivitage `python3 tools/localize.py`, et tuletada teema lokaatidesse `en-001`, `en-gb` ja `en-us`.
10. Käivitage `just nav`, seejärel `just test`.

## Olemasoleva teema muutmine

- Hoidke jaotiste järjekord ja pealkirjad puutumata. Testid kontrollivad, et sisuteemadel on endiselt kõik nõutud jaotised.
- Säilitage reasisesed definitsioonid, Wikipedia lingid, tabelid ja viidete loend, kui muudatus pole just neid puudutav.
- Ärge lisage em-kriipse ega keelatud fraase. Ümber sõnastades sõnastage ümber, mitte ärge pistke sisse kriipsu.
- Käivitage pärast `python3 tools/localize.py`, et tuletada `en-001`, `en-gb` ja `en-us` uuesti muudetud `en-gb-oxendict` lähtest.

## Ümbernimetamine või ümbernummerdamine

- Nimetage fail kaustas `locales/en-gb-oxendict/` ümber, uuendage selle pealkirja `# N.M Title`, uuendage `spec/structure.md` ja uuendage kõik ristviited, mis osutavad vanale numbrile.
- Käivitage `python3 tools/localize.py`, et nimetada fail ümber ka teises kolmes lokaadis (see tuletab kõik neli samadest suhtelistest radadest).
- Käivitage `just nav` ja `just test`. Testid märgivad lahknevuse H1 ja failinime vahel, numeratsiooni lünga, lähtest triivinud lokaadi või katkise lingi.

## Tooni meeldetuletus

Kirjutage nagu kogenud kolleeg, kes tahab, et lugejal õnnestuks. Soe, lihtne, otsene ja kasulik. Lühikesed laused. Ei mingit täitematerjali.
