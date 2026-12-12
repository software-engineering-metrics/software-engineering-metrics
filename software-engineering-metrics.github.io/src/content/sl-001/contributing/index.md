# Prispevanje

Hvala, da pomagate izboljšati to knjigo. Dobrodošli so prispevki vseh velikosti,
od popravka tipkarske napake do nove teme.

## Temeljna pravila

Knjiga sledi strogemu hišnemu slogu. Bistveno:

- Brez dolgih pomišljajev. Uporabite vejico, dvopičje, oklepaje ali dve povedi.
- Brez puhlih fraz (»not only ... but also«, »load-bearing« in podobne).
- Toplo, preprosto, neposredno pisanje. Bralca nagovarjajte z »vi«. Kratke
  povedi.
- Izraze definirajte ob prvi rabi. Ključne pojme ob prvi omembi povežite z
  Wikipedijo.
- Le resnični viri.
- Vsaka tema o družini metrik imenuje svoj vzvod izigravanja in varovalo.

Celotna pravila so v `spec/conventions.md` v korenu repozitorija, kratka različica
pa v [slogovnih pravilih](style-rules.md). Testi uveljavljajo mehanični del.

## Priprava

Potrebujete Python 3 in [just](https://github.com/casey/just). Ta repozitorij
hrani vsebino in specifikacijo knjige ter spletišče SvelteKit
(`software-engineering-metrics.github.io/`), ki jo upodobi v objavljeno
spletno stran.

```sh
just         # seznam opravil
just test    # zaženi preveritveni nabor
just nav     # znova ustvari ustvarjene navigacijske datoteke
just stats   # število tem in besed
```

## Kako spremeniti

1. Preberite ustrezni vodnik: [pisanje tem](authoring.md) za teme,
   [navigacija](navigation.md) za ustvarjene datoteke,
   [testiranje](testing.md) za teste.
2. Naredite najmanjšo spremembo, ki opravi delo.
3. Če ste temo dodali, odstranili, preimenovali ali preštevilčili, posodobite
   `spec/structure.md` v korenu repozitorija in zaženite `just nav`.
4. Zaženite `just test`. Mora uspeti.
5. Dodajte enovrstični vnos v [dnevnik sprememb](../project/changelog.md) pod **Unreleased**.

## Na čem delati

- Popravljajte napake, nejasne odlomke ali zastarele sklice.
- Izboljšujte primere, zlasti konkretne primere za velika podjetja in javno
  upravo.
- Preverjajte navedbe proti resničnim virom.
- Zapolnjujte vrzeli v pokritosti teme, ne da bi razbili predlogo.

## Čemu se izogibati

- Ne urejajte ročno ustvarjenih datotek (`README.md`, `index.md` posamezne
  različice, `front-matter/table-of-contents.md` in `topics/09-07-index.md`).
  Namesto tega spremenite teme in zaženite `just nav`.
- Ne urejajte neposredno `en-001`, `en-gb` ali `en-us`; iz
  `en-gb-oxendict` jih izpelje `tools/localize.py`.
- Ne dodajajte teme, ne da bi posodobili tudi `spec/structure.md`.
- Ne uvajajte dolgih pomišljajev ali prepovedanih fraz; testi ne bodo uspeli.

## Poročanje težav

Odprite zadevo z opisom težave, datoteko in temo ter, kjer je pomembno, pravilnim
virom ali sklicem. Po majhnih, konkretnih poročilih je najlažje ukrepati.
