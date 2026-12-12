# O tem projektu

Projektna dokumentacija knjige: kako je sestavljena, kako jo zgraditi in
preveriti ter kje je vir resnice. Za samo knjigo glejte
[kazalo](../index.md).

## Zemljevid projekta

- **Knjiga:** objavljena v številnih krajevnih različicah pod `locales/`; glejte
  [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).
  Ta različica, `en-gb-oxendict/topics/` (63 datotek), `en-gb-oxendict/front-matter/`
  in priloge v delu 9 so ročno napisan vir; `en-001`,
  `en-gb` in `en-us` so izpeljane iz njega.
- **Vir resnice:** `spec/` v korenu repozitorija (ni objavljen na
  spletišču). Zgradba je določena v `spec/structure.md`, pravila pisanja v
  `spec/conventions.md` in pravopis v `spec/oxford-spelling.md`.
  Vse drugo je zgrajeno, da se ujema.
- **Orodja:** `tools/localize.py` izpelje druge tri različice;
  `tools/gen_nav.py` ustvari navigacijo; `tests/validate.py` uveljavlja
  specifikacijo; `justfile` jih povezuje.
- **Napotki za prispevalce:**
  [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md)
  v korenu repozitorija in vodniki v razdelku
  [o prispevanju](../contributing/index.md).

## Gradnja in preverjanje

Preveritveni nabor teče na Pythonu 3 brez drugih odvisnosti in brez dostopa do
omrežja. Opravila tečejo prek [just](https://github.com/casey/just).

```sh
just test    # preveri zgradbo, slog, povezave in skladnost specifikacije z diskom
just nav     # znova ustvari ustvarjene navigacijske datoteke
just check   # nav, nato test
just stats   # število tem in besed
```

Ta repozitorij hrani vsebino in specifikacijo knjige. V spletišče jo upodablja
ločen repozitorij
[`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io).

## Kako tu deluje razvoj, voden s specifikacijo

Specifikacija je prva. `spec/structure.md` določa, katere teme obstajajo in
kako so oštevilčene. `spec/conventions.md` določa, kako morajo biti napisane.
Teme so napisane tako, da ustrezajo obema. `tools/gen_nav.py` izpelje
navigacijo iz tem, `tests/validate.py` pa rezultat preveri nazaj proti
specifikaciji. Če se teme in specifikacija kdaj razhajajo, testi ne uspejo, kar
je znak, da ju je treba uskladiti.

To preprečuje odmikanje: sprememba je »končana« šele, ko se specifikacija, teme,
ustvarjena navigacija in testi strinjajo.

## Oblikovalske odločitve, vredne poznavanja

- **Ploske, decimalno oštevilčene teme.** Datoteke so
  `locales/<locale>/topics/PP-CC-slug.md` z istim kratkim imenom v vsaki različici.
  Del je celo število, tema decimalka, N.0 pa uvod v del. To ohranja stabilne
  identifikatorje in orodjem omogoča razvrščanje in združevanje brez drevesa
  map.
- **Ena ročno pisana različica, tri izpeljane.** `en-gb-oxendict` je oxfordski
  pravopis, hišni slog večine mednarodnih standardizacijskih teles (glejte
  `spec/oxford-spelling.md`); `en-001`, `en-gb` in `en-us` so mehanično
  izpeljane iz njega, zato se prevod nikoli ne odmakne od vira.
- **Ustvarjena navigacija.** Kazalo, stran z vsebino in stvarno kazalo so
  ustvarjeni, zato se od tem nikoli ne odmaknejo.
- **Testi brez povezave in odvisnosti.** Nabor uporablja le standardno
  knjižnico, zato teče povsod, tudi v CI in kljukah pred commitom.
- **Navzkrižni sklici ostanejo golo besedilo.** Proza se na teme sklicuje z
  decimalno številko (»glej temo 2.1«), kot zahteva specifikacija; za pretvorbo
  teh sklicev v povezave je odgovorno spletišče.
- **Brez dolgih pomišljajev, po pravilu in testu.** Namerna slogovna izbira,
  uveljavljena, da ostane resnična z rastjo knjige.
- **Vsaka družina metrik imenuje svoj vzvod izigravanja.** To je edino pravilo v
  predlogi, ki nima ustreznice v sorodnem projektu
  `software-engineering-guide`: obstaja, ker je celotna snov te knjige merjenje,
  zato mora biti tveganje merjenja samega prvovrstno, ne neizrečeno.

## Nadaljnje branje

- [Pisanje tem](../contributing/authoring.md) : pisanje in urejanje tem.
- [Navigacija](../contributing/navigation.md) : kako delujejo ustvarjene datoteke.
- [Testiranje](../contributing/testing.md) : kaj testi preverjajo in kako odpraviti napake.
- [Primeri](../examples/index.md) : majhni, konkretni primeri.
- [Dnevnik sprememb](changelog.md) : zgodovina pomembnih sprememb.
