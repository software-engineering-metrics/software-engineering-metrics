# Prisidėjimas

Dėkojame, kad padedate tobulinti šią knygą. Laukiami visokio dydžio indėliai, nuo rašybos klaidos ištaisymo iki naujos temos parašymo.

## Pagrindinės taisyklės

Knyga laikosi griežto namų stiliaus. Esminiai dalykai:

- Jokių ilgųjų brūkšnių (em-dash). Naudokite kablelį, dvitaškį, skliaustus ar du sakinius.
- Jokių šabloninių frazių („not only ... but also“, „load-bearing“ ir panašių).
- Šiltas, paprastas, tiesus rašymas. Kreipkitės į skaitytoją „jūs“. Trumpi sakiniai.
- Apibrėžkite terminus pirmą kartą pavartoję. Pirmą kartą paminėdami susiekite pagrindines sąvokas su Vikipedija.
- Tik tikri šaltiniai.
- Kiekviena metrikų šeimos tema įvardija savo manipuliavimo vektorių ir apsauginę tvorą.

Pilnos taisyklės yra `spec/conventions.md` saugyklos šaknyje, o trumpa versija yra [stiliaus taisyklės](stiliaus-taisykles.md). Testai užtikrina mechanines dalis.

## Paruošimas

Jums reikia Python 3 ir [just](https://github.com/casey/just). Šioje saugykloje yra knygos turinys ir specifikacija bei SvelteKit svetainė (`software-engineering-metrics.github.io/`), kuri jį paverčia paskelbta svetaine.

```sh
just         # list tasks
just test    # run the validation suite
just nav     # regenerate the generated navigation files
just stats   # topic and word counts
```

## Pakeitimo atlikimas

1. Perskaitykite atitinkamą vadovą: [rašymas](rasymas.md) temoms, [navigacija](navigacija.md) sugeneruotiems failams, [testavimas](testavimas.md) testams.
2. Atlikite mažiausią pakeitimą, kuris padaro darbą.
3. Jei pridėjote, pašalinote, pervadinote ar perkėlėte temą, atnaujinkite `spec/structure.md` saugyklos šaknyje ir paleiskite `just nav`.
4. Paleiskite `just test`. Jis turi praeiti.
5. Pridėkite vienos eilutės įrašą į [pakeitimų žurnalą](../projektas/pakeitimu-zurnalas.md) skiltyje **Unreleased**.

## Prie ko dirbti

- Taisyti klaidas, neaiškias pastraipas ar pasenusias nuorodas.
- Tobulinti pavyzdžius, ypač konkrečius įmonių ir valdžios sektoriaus.
- Tikrinti citatas pagal tikrus šaltinius.
- Užpildyti temos aprėpties spragas nelaužant šablono.

## Ko vengti

- Neredaguokite sugeneruotų failų rankomis (`README.md`, kiekvienos kalbos versijos `index.md`, `front-matter/table-of-contents.md` ir `topics/09-07-index.md`). Vietoj to keiskite temas ir paleiskite `just nav`.
- Neredaguokite `en-001`, `en-gb` ar `en-us` tiesiogiai; jie išvedami iš `en-gb-oxendict` naudojant `tools/localize.py`.
- Nepridėkite temos neatnaujinę `spec/structure.md`.
- Nenaudokite ilgųjų brūkšnių ar draudžiamų frazių; testai nepraeis.

## Problemų pranešimas

Atidarykite problemą (issue), aprašančią sutrikimą, failą ir temą bei, jei aktualu, teisingą šaltinį ar nuorodą. Mažus, konkrečius pranešimus lengviausia apdoroti.
