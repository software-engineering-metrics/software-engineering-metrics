# Apie šį projektą

Projekto dokumentacija knygai: kaip ji sudaryta, kaip ją sukurti ir patikrinti bei kur yra tiesos šaltinis. Pačiai knygai žr. [turinį](../index.md).

## Projekto žemėlapis

- **Knyga:** paskelbta keturiomis anglų kalbos versijomis ir daugybe vertimų `locales/` kataloge; žr. [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Ši kalbos versija, `en-gb-oxendict/topics/` (63 failai), `en-gb-oxendict/front-matter/` ir 9 dalies priedai yra ranka rašytas šaltinis; `en-001`, `en-gb` ir `en-us` išvedami iš jo.
- **Tiesos šaltinis:** `spec/` saugyklos šaknyje (nepaskelbiamas svetainėje). Struktūra deklaruojama `spec/structure.md`, rašymo taisyklės `spec/conventions.md`, rašyba `spec/oxford-spelling.md`. Viskas kita sukurta taip, kad atitiktų.
- **Įrankiai:** `tools/localize.py` išveda kitas tris kalbos versijas; `tools/gen_nav.py` generuoja navigaciją; `tests/validate.py` užtikrina specifikaciją; `justfile` jas sujungia.
- **Patarimai prisidedantiesiems:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) saugyklos šaknyje ir vadovai [prisidėjimo skyriuje](../prisidejimas/apzvalga.md).

## Kūrimas ir tikrinimas

Patikros rinkinys veikia su Python 3 be kitų priklausomybių ir be prieigos prie tinklo. Užduotys vykdomos per [just](https://github.com/casey/just).

```sh
just test    # validate structure, style, links, and spec-vs-disk
just nav     # regenerate the generated navigation files
just check   # nav, then test
just stats   # topic and word counts
```

Šioje saugykloje yra knygos turinys ir specifikacija. Į svetainę ją paverčia atskira [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io) saugykla.

## Kaip čia veikia specifikacija grįstas kūrimas

Specifikacija yra pirmiausia. `spec/structure.md` nurodo, kokios temos egzistuoja ir kaip jos sunumeruotos. `spec/conventions.md` nurodo, kaip jos turi būti parašytos. Temos rašomos taip, kad atitiktų abu. `tools/gen_nav.py` išveda navigaciją iš temų, o `tests/validate.py` tikrina rezultatą pagal specifikaciją. Jei temos ir specifikacija kada nors nesutampa, testai nepraeina, o tai yra signalas juos vėl suderinti.

Taip išvengiama nukrypimo: pakeitimas yra „baigtas“ tik tada, kai specifikacija, temos, sugeneruota navigacija ir testai visi sutampa.

## Projektiniai sprendimai, kuriuos verta žinoti

- **Plokščios, dešimtainiais numeruotos temos.** Failai yra `locales/<locale>/topics/PP-CC-slug.md`, tas pats slug kiekvienoje kalbos versijoje. Dalis yra sveikasis skaičius; tema yra dešimtainis; N.0 yra dalies įvadas. Tai išlaiko pastovius identifikatorius ir leidžia įrankiams rūšiuoti ir grupuoti be katalogų medžio.
- **Viena ranka rašyta kalbos versija, trys išvestos.** `en-gb-oxendict` yra Oksfordo rašyba, daugumos tarptautinių standartų organizacijų namų stilius (žr. `spec/oxford-spelling.md`); `en-001`, `en-gb` ir `en-us` mechaniškai išvedami iš jos, todėl vertimas niekada nenukrypsta nuo šaltinio.
- **Sugeneruota navigacija.** Turinys, turinio puslapis ir dalykinė rodyklė yra sugeneruoti, todėl niekada nenukrypsta nuo temų.
- **Testai neprisijungus ir be priklausomybių.** Rinkinys naudoja tik standartinę biblioteką, todėl veikia bet kur, įskaitant CI ir pre-commit kabliukus.
- **Kryžminės nuorodos lieka paprastu tekstu.** Tekste temos nurodomos dešimtainiu numeriu („žr. 2.1 temą“), kaip reikalauja specifikacija; atvaizduojanti svetainė atsakinga už tų nuorodų pavertimą saitais.
- **Jokių ilgųjų brūkšnių, pagal taisyklę ir pagal testą.** Sąmoningas stiliaus pasirinkimas, užtikrinamas, kad išliktų tiesa knygai augant.
- **Kiekviena metrikų šeima įvardija savo manipuliavimo vektorių.** Tai vienintelė šablono taisyklė, neturinti atitikmens susijusiame `software-engineering-guide` projekte: ji egzistuoja todėl, kad visa šios knygos tema yra matavimas, todėl paties matavimo rizika turi būti pirmaeilė, o ne numanoma.

## Papildoma literatūra

- [Rašymas](../prisidejimas/rasymas.md) : temų rašymas ir redagavimas.
- [Navigacija](../prisidejimas/navigacija.md) : kaip veikia sugeneruoti failai.
- [Testavimas](../prisidejimas/testavimas.md) : ką tikrina testai ir kaip taisyti nesėkmes.
- [Pavyzdžiai](../pavyzdziai/apzvalga.md) : nedideli, konkretūs pavyzdžiai.
- [Pakeitimų žurnalas](pakeitimu-zurnalas.md) : svarbių pakeitimų istorija.
