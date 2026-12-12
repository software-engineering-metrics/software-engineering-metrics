# Stiliaus taisyklės (bendros, privalomos)

Namų stilius vienoje vietoje. Punktus, pažymėtus „(testas)“, užtikrina `tests/validate.py`; pažeidimas sugriauna kūrimą. Pilna naratyvinė versija yra `spec/conventions.md` saugyklos šaknyje.

## Griežtos taisyklės

- **Jokių ilgųjų brūkšnių (em-dash).** Niekada nenaudokite ilgojo brūkšnio (U+2014). Naudokite kablelį, dvitaškį, skliaustus ar du sakinius. Trumpieji brūkšniai (en-dash) „–“ leidžiami tik skaitiniuose intervaluose, pavyzdžiui, `1–9` ar `2.1–2.8`. (testas)
- **Jokių šabloninių frazių.** Nenaudokite „not only ... but also“, „but also“ ar „load-bearing“. Venkite „It's important to note“, „In today's fast-paced world“, „It's crucial to consider“, „It appears that“, „One could argue“ ir formulės „it's not just X, it's Y“. (testas, pirmoms trims)
- **Apibrėžkite terminus pirmą kartą pavartoję.** Išplėskite akronimus ir apibrėžkite žargoną pirmą kartą, kai kiekviena tema juos naudoja, pavyzdžiui, „vidutinis atkūrimo laikas (MTTR)“.
- **Susiekite pagrindines sąvokas su Vikipedija** pirmą kartą paminėjus, vieną kartą per temą, tik tekste. Forma: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Niekada antraštėse, lentelėse, kode ar šaltinių skyriuje. (nuorodos forma yra testas)
- **Tik tikri šaltiniai.** Tikrų darbų autorius ir pavadinimas. Jokių išgalvotų pavadinimų, autorių ar URL.
- **Įvardykite manipuliavimo vektorių.** Metrikų šeimos tema nurodo, kaip metrika manipuliuojama ir kokia apsauginė tvora tai pagauna (1.2 tema).

## Balsas

- Šiltas, tiesus, padrąsinantis. Kreipkitės į skaitytoją „jūs“. Trumpi sakiniai, paprasti žodžiai. Pradėkite nuo esmės.
- Turintis nuomonę ir praktiškas. Neutralus tiekėjų atžvilgiu. Produktus įvardykite tik kaip faktinius pavyzdžius.

## Struktūra (testas)

- Turinio temos naudoja tikslią skyrių tvarką iš [`temos-sablonas.md`](chapter-template.md).
- Pirma antraštė yra `# N.M Title` (dešimtainis temos numeris) ir ji atitinka failo užpildytą nuliais `PP-CC` prefiksą.
- Numeracija kiekvienoje dalyje yra nepertraukiama ir prasideda nuo N.0.

## Po redagavimo

- Jei pakeitėte temų rinkinį, atnaujinkite `spec/structure.md` ir paleiskite `just nav`.
- Visada paleiskite `just test`.
