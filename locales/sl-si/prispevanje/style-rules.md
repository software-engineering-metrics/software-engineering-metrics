# Slogovna pravila (skupna, uveljavljiva)

Hišni slog na enem mestu. Postavke z oznako »(test)« uveljavlja
`tests/validate.py`; kršitev zruši gradnjo. Celotna pripovedna različica je
`spec/conventions.md` v korenu repozitorija.

## Trda pravila

- **Brez dolgih pomišljajev.** Znaka za dolgi pomišljaj (U+2014) nikoli ne
  uporabljajte. Uporabite vejico, dvopičje, oklepaje ali dve povedi. Kratki
  pomišljaj (U+2013) je dovoljen le v številskih razponih, kot sta `1–9` ali
  `2.1–2.8`. (test)
- **Brez puhlih fraz.** Ne uporabljajte »not only ... but also«, »but also« ali
  »load-bearing«. Izogibajte se »It's important to note«, »In today's fast-paced
  world«, »It's crucial to consider«, »It appears that«, »One could argue« in
  formuli »it's not just X, it's Y«. (test za prve tri)
- **Izraze definirajte ob prvi rabi.** Kratice razvežite in žargon definirajte,
  ko ga posamezna tema prvič uporabi, na primer »povprečni čas okrevanja
  (MTTR)«.
- **Ključne pojme povežite z Wikipedijo** ob prvi omembi, enkrat na temo, le v
  prozi. Oblika: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Nikoli
  v naslovih, tabelah, kodi ali razdelku virov. (oblika povezave je test)
- **Le resnični viri.** Avtor in naslov pristnih del. Brez izmišljenih naslovov,
  avtorjev ali URL-jev.
- **Imenujte vzvod izigravanja.** Tema o družini metrik navede, kako se metrika
  izigra in katero varovalo to ujame (tema 1.2).

## Glas

- Topel, neposreden, spodbuden. Bralca nagovarjajte z »vi«. Kratke povedi,
  preproste besede. Začnite s poanto.
- Z jasnim mnenjem in praktičen. Nevtralen do ponudnikov. Izdelke imenujte le
  kot dejanske primere.

## Zgradba (test)

- Vsebinske teme uporabljajo natančen vrstni red razdelkov iz
  [`chapter-template.md`](chapter-template.md).
- Prvi naslov je `# N.M Title` (številka teme s piko) in se ujema s predpono
  datoteke `PP-CC` z vodilnimi ničlami.
- Oštevilčenje znotraj vsakega dela je neprekinjeno in se začne pri N.0.

## Po urejanju

- Če ste spremenili nabor tem, posodobite `spec/structure.md` in zaženite
  `just nav`.
- Vedno zaženite `just test`.
