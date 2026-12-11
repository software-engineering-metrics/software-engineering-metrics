# Doprinos

Hvala što pomažete poboljšati ovu knjigu. Doprinosi svih veličina su dobrodošli, od ispravka tipfelera do pisanja nove teme.

## Osnovna pravila

Knjiga slijedi strogi kućni stil. Bitno:

- Bez dugih crta (em-dash). Koristite zarez, dvotočku, zagrade ili dvije rečenice.
- Bez otrcanih fraza ("not only ... but also", "load-bearing" i slično).
- Toplo, jednostavno, izravno pisanje. Obraćajte se čitatelju s "vi". Kratke rečenice.
- Definirajte pojmove pri prvoj uporabi. Povežite ključne pojmove na Wikipediju pri prvom spomenu.
- Samo stvarne reference.
- Svaka tema obitelji metrika imenuje svoj vektor igranja i svoju zaštitnu ogradu.

Cjelovita pravila su u `spec/conventions.md` u korijenu repozitorija, a kratka verzija su [pravila stila](pravila-stila.md). Testovi provode mehanički dio.

## Postavljanje

Trebate Python 3 i [just](https://github.com/casey/just). Ovaj repozitorij sadrži sadržaj i specifikaciju knjige, plus SvelteKit stranicu (`software-engineering-metrics.github.io/`) koja je prikazuje kao objavljeno web-mjesto.

```sh
just         # list tasks
just test    # run the validation suite
just nav     # regenerate the generated navigation files
just stats   # topic and word counts
```

## Izrada promjene

1. Pročitajte odgovarajući vodič: [autorstvo](autorstvo.md) za teme, [navigaciju](navigacija.md) za generirane datoteke, [testiranje](testiranje.md) za testove.
2. Napravite najmanju promjenu koja obavlja posao.
3. Ako ste dodali, uklonili, preimenovali ili ponovno numerirali temu, ažurirajte `spec/structure.md` u korijenu repozitorija i pokrenite `just nav`.
4. Pokrenite `just test`. Mora proći.
5. Dodajte jednoretčani unos u [popis promjena](../projekt/popis-promjena.md) pod **Unreleased**.

## Na čemu raditi

- Ispravite pogreške, nejasne odlomke ili zastarjele reference.
- Poboljšajte primjere, osobito konkretne primjere iz poduzeća i vlade.
- Provjerite citate prema stvarnim izvorima.
- Popunite praznine u pokrivenosti teme bez narušavanja predloška.

## Čega se kloniti

- Ne uređujte generirane datoteke ručno (`README.md`, `index.md` svake lokalizacije, `front-matter/table-of-contents.md` i `topics/09-07-index.md`). Umjesto toga promijenite teme i pokrenite `just nav`.
- Ne uređujte `en-001`, `en-gb` ni `en-us` izravno; izvedeni su iz `en-gb-oxendict` pomoću `tools/localize.py`.
- Ne dodajte temu bez ažuriranja `spec/structure.md`.
- Ne uvodite duge crte (em-dash) ni zabranjene fraze; testovi će pasti.

## Prijava problema

Otvorite issue koji opisuje problem, datoteku i temu te, gdje je relevantno, ispravan izvor ili referencu. Male, specifične prijave najlakše je obraditi.
