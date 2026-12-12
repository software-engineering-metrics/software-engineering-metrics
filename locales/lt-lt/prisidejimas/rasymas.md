# Rašymas: temų rašymas ir redagavimas

## Prieš rašant

- Perskaitykite [stiliaus taisykles](stiliaus-taisykles.md) ir `spec/conventions.md` saugyklos šaknyje.
- Patikrinkite `spec/structure.md` saugyklos šaknyje, kad pamatytumėte, kur tema telpa ir kokį numerį turėtų gauti.

## Naujos temos rašymas

1. Pasirinkite dalį ir kitą laisvą dešimtainį numerį toje dalyje. Numeracija yra nepertraukiama, todėl nauja tema paprastai gauna kitą numerį po paskutinės savo dalies temos.
2. Sukurkite `locales/en-gb-oxendict/topics/PP-CC-slug.md` (užpildytas nuliais, brūkšneliais atskirtas prefiksas, pavyzdžiui, `02-01-...`) iš [temos šablono](temos-sablonas.md). Rašykite Oksfordo rašyba (žr. `spec/oxford-spelling.md`); niekada neredaguokite kitų trijų kalbų versijų tiesiogiai.
3. Rašykite pagal šabloną. Kiekviena turinio tema turi turėti visus savo skyrius: apžvalgą, pagrindinius principus, rekomendacijas, kompromisus (su lentele), klausimus diskusijai, sektorių perspektyvą (startuolis, maža įmonė, didelė įmonė, valdžios sektorius), pavyzdžius (vieną įmonės ir vieną valdžios), verslo pagrindimą, antišablonus, penkių lygių brandos modelį, idėjas diskusijai, pagrindines išvadas ir šaltinius.
4. Įvardykite manipuliavimo vektorių. Kiekviena metrikų šeima turi aiškiai atsakyti į klausimą „kaip komanda gali padaryti šį skaičių gerą nepagerindama to, ką jis matuoja, ir kokia apsauginė tvora tai pagauna“ (žr. 1.2 temą).
5. Apibrėžkite terminus pirmą kartą pavartoję. Pridėkite Vikipedijos nuorodas prie pagrindinių sąvokų pirmą kartą paminėjus, tik tekste.
6. Susiekite susijusias temas pagal dešimtainį numerį, pavyzdžiui, „(2.1 tema)“.
7. Pridėkite temą į `spec/structure.md`.
8. Jei dalies įvadas (N.0) išvardija savo temas, ten pridėkite punktą.
9. Paleiskite `python3 tools/localize.py`, kad tema būtų išvesta į `en-001`, `en-gb` ir `en-us`.
10. Paleiskite `just nav`, tada `just test`.

## Esamos temos redagavimas

- Išlaikykite skyrių tvarką ir antraštes. Testai tikrina, kad turinio temos vis dar turi kiekvieną privalomą skyrių.
- Išsaugokite įterptus apibrėžimus, Vikipedijos nuorodas, lenteles ir šaltinių sąrašą, nebent redagavimas būtent apie juos.
- Nenaudokite ilgųjų brūkšnių ar draudžiamų frazių. Jei performuluojate, performuluokite, o ne įmeskite brūkšnį.
- Po to paleiskite `python3 tools/localize.py`, kad iš redaguoto `en-gb-oxendict` šaltinio iš naujo išvestumėte `en-001`, `en-gb` ir `en-us`.

## Pervadinimas ar perkėlimas

- Pervadinkite failą `locales/en-gb-oxendict/`, atnaujinkite jo `# N.M Title` antraštę, atnaujinkite `spec/structure.md` ir kiekvieną kryžminę nuorodą, rodančią į seną numerį.
- Paleiskite `python3 tools/localize.py`, kad failas būtų pervadintas ir kitose trijose kalbose (jis išveda visas keturias iš tų pačių santykinių kelių).
- Paleiskite `just nav` ir `just test`. Testai pažymės neatitikimą tarp H1 ir failo pavadinimo, numeracijos spragą, nuo šaltinio nutolusią kalbą ar sugedusią nuorodą.

## Tono priminimas

Rašykite kaip patyręs kolega, norintis, kad skaitytojas pasisektų. Šiltai, paprastai, tiesiai ir naudingai. Trumpi sakiniai. Jokio užpildo.
