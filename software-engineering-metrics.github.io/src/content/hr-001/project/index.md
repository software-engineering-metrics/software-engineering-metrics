# O ovom projektu

Projektna dokumentacija knjige: kako je sastavljena, kako je izgraditi i provjeriti te gdje živi izvor istine. Za samu knjigu vidi [sadržaj](../index.md).

## Karta projekta

- **Knjiga:** objavljena u više lokalizacija pod `locales/`; vidi [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Lokalizacija `en-gb-oxendict/topics/` (63 datoteke), `en-gb-oxendict/front-matter/` i dodaci u 9. dijelu ručno su pisani izvor; `en-001`, `en-gb` i `en-us` izvedeni su iz njega.
- **Izvor istine:** `spec/` u korijenu repozitorija (ne objavljuje se na stranici). Struktura je deklarirana u `spec/structure.md`, pravila pisanja u `spec/conventions.md`, a pravopis u `spec/oxford-spelling.md`. Sve ostalo je građeno da odgovara.
- **Alati:** `tools/localize.py` izvodi ostale tri lokalizacije; `tools/gen_nav.py` generira navigaciju; `tests/validate.py` provodi specifikaciju; `justfile` ih povezuje.
- **Smjernice za suradnike:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) u korijenu repozitorija i vodiči u [odjeljku o doprinosu](../contributing/index.md).

## Izgradnja i provjera

Paket za provjeru radi na Pythonu 3 bez drugih ovisnosti i bez pristupa mreži. Zadaci se pokreću putem [just](https://github.com/casey/just).

```sh
just test    # validate structure, style, links, and spec-vs-disk
just nav     # regenerate the generated navigation files
just check   # nav, then test
just stats   # topic and word counts
```

Ovaj repozitorij sadrži sadržaj i specifikaciju knjige. Prikazuje se kao web-mjesto putem zasebnog repozitorija [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io).

## Kako ovdje radi razvoj vođen specifikacijom

Specifikacija je na prvom mjestu. `spec/structure.md` kaže koje teme postoje i kako su numerirane. `spec/conventions.md` kaže kako se moraju pisati. Teme se pišu da zadovolje oboje. `tools/gen_nav.py` izvodi navigaciju iz tema, a `tests/validate.py` provjerava rezultat prema specifikaciji. Ako se teme i specifikacija ikad ne slažu, testovi padaju, što je znak da ih treba vratiti u sklad.

Time se sprječava odlutanje: promjena je "gotova" tek kad se slažu specifikacija, teme, generirana navigacija i testovi.

## Odluke o dizajnu koje vrijedi znati

- **Ravne teme s decimalnim brojevima.** Datoteke su `locales/<locale>/topics/PP-CC-slug.md`, isti slug u svakoj lokalizaciji. Dio je cijeli broj; tema je decimala; N.0 je uvod u dio. Time se zadržavaju stabilni identifikatori i alati mogu sortirati i grupirati bez stabla direktorija.
- **Jedna ručno pisana lokalizacija, tri izvedene.** `en-gb-oxendict` je oxfordski pravopis, kućni stil većine međunarodnih normizacijskih tijela (vidi `spec/oxford-spelling.md`); `en-001`, `en-gb` i `en-us` strojno su izvedeni iz njega, pa prijevod nikad ne odluta od izvora.
- **Generirana navigacija.** Sadržaj, stranica sadržaja i predmetno kazalo generiraju se, pa nikad ne odlutaju od tema.
- **Testovi izvan mreže i bez ovisnosti.** Paket koristi samo standardnu biblioteku pa radi svugdje, uključujući CI i pre-commit hookove.
- **Upućivanja ostaju običan tekst.** Proza upućuje na teme decimalnim brojem ("vidi temu 2.1"), kako specifikacija traži; web-mjesto koje prikazuje odgovorno je za pretvaranje tih upućivanja u poveznice.
- **Bez dugih crta (em-dash), pravilom i testom.** Namjeran odabir stila, provođen da ostane istinit kako knjiga raste.
- **Svaka obitelj metrika imenuje vlastiti vektor igranja.** To je jedno pravilo u predlošku koje nema ekvivalenta u srodnom projektu `software-engineering-guide`: postoji jer je cijela tema ove knjige mjerenje, pa rizik samog mjerenja mora biti prvoklasan, a ne podrazumijevan.

## Dodatna literatura

- [Autorstvo](../contributing/authoring.md) : pisanje i uređivanje tema.
- [Navigacija](../contributing/navigation.md) : kako rade generirane datoteke.
- [Testiranje](../contributing/testing.md) : što testovi provjeravaju i kako popraviti neuspjehe.
- [Primjeri](../examples/index.md) : mali, konkretni primjeri.
- [Popis promjena](changelog.md) : povijest značajnih promjena.
