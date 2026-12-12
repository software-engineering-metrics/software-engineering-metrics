# Selle projekti kohta

Raamatu projektidokumentatsioon: kuidas see on kokku pandud, kuidas seda ehitada ja kontrollida ning kus asub tõe allikas. Raamatu enda jaoks vaadake [sisukorda](../index.md).

## Projekti kaart

- **Raamat:** avaldatud paljudes lokaatides kaustas `locales/`; vt [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). See lokaat, `en-gb-oxendict/topics/` (63 faili), `en-gb-oxendict/front-matter/` ja 9. osa lisad on käsitsi kirjutatud lähe; `en-001`, `en-gb` ja `en-us` tuletatakse sellest.
- **Tõe allikas:** `spec/` hoidla juurkaustas (ei avaldata saidil). Struktuur on deklareeritud failis `spec/structure.md`, kirjutamisreeglid failis `spec/conventions.md` ja õigekiri failis `spec/oxford-spelling.md`. Kõik muu ehitatakse nende järgi.
- **Tööriistad:** `tools/localize.py` tuletab teised kolm lokaati; `tools/gen_nav.py` genereerib navigatsiooni; `tests/validate.py` jõustab spetsifikatsiooni; `justfile` seob need kokku.
- **Kaastöö juhised:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) hoidla juurkaustas ja juhendid [kaastöö jaotises](../contributing/index.md).

## Ehitamine ja kontrollimine

Valideerimiskomplekt töötab Python 3 peal ilma muude sõltuvusteta ja ilma võrguühenduseta. Ülesandeid käivitab [just](https://github.com/casey/just).

```sh
just test    # validate structure, style, links, and spec-vs-disk
just nav     # regenerate the generated navigation files
just check   # nav, then test
just stats   # topic and word counts
```

See hoidla sisaldab raamatu sisu ja spetsifikatsiooni. Veebisaidiks renderdab selle eraldi hoidla [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io).

## Kuidas siin toimib spetsifikatsioonil põhinev arendus

Spetsifikatsioon on esikohal. `spec/structure.md` ütleb, millised teemad on olemas ja kuidas need on nummerdatud. `spec/conventions.md` ütleb, kuidas need tuleb kirjutada. Teemad kirjutatakse mõlemat järgides. `tools/gen_nav.py` tuletab teemadest navigatsiooni ja `tests/validate.py` kontrollib tulemust spetsifikatsiooni vastu. Kui teemad ja spetsifikatsioon kunagi lahknevad, testid ebaõnnestuvad, mis on märk neid taas kooskõlla viia.

See hoiab triivi eemal: muudatus on „valmis" ainult siis, kui spetsifikatsioon, teemad, genereeritud navigatsioon ja testid kõik klapivad.

## Teadmist väärt kujundusotsused

- **Lamedad kümnendnumbritega teemad.** Failid on `locales/<locale>/topics/PP-CC-slug.md`, sama slug igas lokaadis. Osa on täisarv; teema on kümnendkoht; N.0 on osa sissejuhatus. See hoiab identifikaatorid stabiilsed ja laseb tööriistadel sorteerida ja rühmitada ilma kaustapuuta.
- **Üks käsitsi kirjutatud lokaat, kolm tuletatud.** `en-gb-oxendict` on Oxfordi õigekiri, enamiku rahvusvaheliste standardiorganite majastiil (vt `spec/oxford-spelling.md`); `en-001`, `en-gb` ja `en-us` tuletatakse sellest mehaaniliselt, nii et tõlge ei triivi kunagi lähtest.
- **Genereeritud navigatsioon.** Sisukord, sisukorra leht ja aineregister genereeritakse, nii et need ei triivi kunagi teemadest.
- **Võrguühenduseta sõltuvusteta testid.** Komplekt kasutab ainult standardteeki, nii et see töötab igal pool, sealhulgas CI-s ja eel-commit'i haakides.
- **Ristviited jäävad lihttekstiks.** Jooksev tekst viitab teemadele kümnendnumbriga („vt teema 2.1"), nagu spetsifikatsioon nõuab; nende viidete linkideks muutmise eest vastutab renderdav sait.
- **Mitte ühtegi em-kriipsu, reegli ja testiga.** Teadlik stiilivalik, mida jõustatakse, et see kehtiks ka raamatu kasvades.
- **Iga mõõdikuperekond nimetab oma mängimise vektori.** See on malli üks reegel, millel pole vastet sõsarprojektis `software-engineering-guide`: see on olemas, sest raamatu kogu teema on mõõtmine, seega peab mõõtmise enda risk olema esmaklassiline, mitte vaikimisi.

## Lisalugemine

- [Kirjutamine](../contributing/authoring.md) : teemade kirjutamine ja muutmine.
- [Navigeerimine](../contributing/navigation.md) : kuidas genereeritud failid töötavad.
- [Testimine](../contributing/testing.md) : mida testid kontrollivad ja kuidas ebaõnnestumisi parandada.
- [Näited](../examples/index.md) : väikesed konkreetsed näited.
- [Muudatuste logi](changelog.md) : oluliste muudatuste ajalugu.
