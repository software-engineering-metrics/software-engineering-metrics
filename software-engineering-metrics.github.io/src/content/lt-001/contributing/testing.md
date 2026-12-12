# Testavimas: patikros rinkinys

## Paleiskite

```sh
just test
# arba
python3 tests/validate.py
```

Jis veikia iš bet kur ir reikalauja tik Python 3 (jokių trečiųjų šalių paketų, jokio tinklo). Jis išspausdina vieną eilutę kiekvienai patikrai ir išeina su ne nuliniu kodu, jei kuri nors patikra nepavyksta, todėl veikia CI ir kaip pre-commit kabliukas.

## Ką jis tikrina

- **Laukiamą temų skaičių** (konstanta skripto viršuje).
- **Nepertraukiamą numeraciją** kiekvienoje dalyje, pradedant nuo N.0.
- **H1 atitinka failo pavadinimo** dešimtainį numerį kiekvienai temai.
- **H1 pavadinimai atitinka `spec/structure.md`** simbolis po simbolio, o ne tik pradinį dešimtainį numerį.
- **Privalomi skyriai** yra kiekvienoje turinio temoje (1–8 dalys, tema N.1 ir aukščiau), **tiksliai šablono tvarka**.
- **Mažiausias žodžių skaičius** kiekvienai turinio temai (1 500 žodžių), su skripte esančiu leidžiamųjų išimčių sąrašu sąmoningoms išimtims.
- **Jokių ilgųjų brūkšnių** jokiame Markdown faile.
- **Trumpieji brūkšniai tik tarp skaitmenų**, todėl „2.1–2.8“ praeina, o viskas kita nepraeina.
- **Jokių draudžiamų frazių** („not only“, „but also“, „load-bearing“).
- **Visos vidinės `.md` nuorodos veikia.**
- **Kryžminės nuorodos tekste rodo į tikras temas**: nuoroda į temos numerį be atitinkamo failo diske nepraeina, naudojant tą patį nuorodos šabloną, kurį naudoja paskelbtos svetainės automatinis temų susiejimas.
- **Vikipedijos nuorodos yra tinkamos formos** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` atitinka failus diske**, abiem kryptimis.
- **README, pagrindinis puslapis ir turinio puslapis susieja kiekvieną temą.**

## Kai patikra nepavyksta

Nepavykusi eilutė nurodo failą ir problemą. Dažni sprendimai:

- Rastas ilgasis brūkšnys: performuluokite sakinį, kad jį pašalintumėte. Nepašalinkite tiesiog brūkšnio.
- Trūksta skyriaus: pridėkite trūkstamą `##` skyrių iš temos šablono.
- Struktūros neatitikimas: pridėjote ar pervadinote temą neatnaujinę `spec/structure.md`, arba atvirkščiai. Suderinkite juos.
- Sugedusi nuoroda: ištaisykite kelią arba atnaujinkite jį po pervadinimo.
- Numeracijos spraga: perženklinkite taip, kad dalis būtų nepertraukiama nuo N.0.

## Be patikros rinkinio

- `just spell` paleidžia [codespell](https://github.com/codespell-project/codespell) per visą saugyklą. Konfigūracija, įskaitant klaidingai teigiamų atvejų ignoravimo sąrašą, yra `[tool.codespell]` skiltyje `pyproject.toml`.
- `just stats` išspausdina Markdown ataskaitą (temų žodžių skaičius, plonos temos, Vikipedijos nuorodos, šaltinių įrašai) iš `tools/stats.py`.

## Nuolatinė integracija

- `.github/workflows/test.yml` veikia kiekvienai sujungimo užklausai ir įkėlimams į ne pagrindines šakas: patikros rinkinys ir codespell. Ši saugykla nekuria ir nediegia svetainės; atvaizdavimas vyksta atskiroje `software-engineering-metrics.github.io` saugykloje.
- `.github/workflows/links.yml` kas savaitę tikrina išorines nuorodas naudodamas [lychee](https://github.com/lycheeverse/lychee) (ignoravimo šablonai `.lycheeignore`) ir laiko rezultatus vienoje „Link checker report“ problemoje. Išorinės nuorodos sąmoningai neįtraukiamos į sujungimo užklausų kelią.

## Ko testai neaprėpia

Rinkinys tikrina struktūrą ir stilių, o ne tiesą. Jis negali pasakyti, ar šaltinis tikras, ar tekstas tikslus. Tikrinkite citatas ir faktus rankomis arba tyrimo perėjimu. Vikipedijos nuorodos egzistavimui (priešingai nei nuorodos formai) taip pat reikia tinklo patikros, kurios rinkinys sąmoningai neatlieka, kad galėtų veikti neprisijungus.
