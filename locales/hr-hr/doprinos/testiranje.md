# Testiranje: paket za provjeru

## Pokretanje

```sh
just test
# or
python3 tests/validate.py
```

Radi odasvuda i treba samo Python 3 (bez paketa trećih strana, bez mreže). Ispisuje jedan redak po provjeri i izlazi s ne-nula kodom ako bilo koja provjera padne, pa radi u CI-ju i kao pre-commit hook.

## Što provjerava

- **Očekivani broj tema** (konstanta pri vrhu skripte).
- **Neprekinuto numeriranje** unutar svakog dijela, počevši od N.0.
- **H1 se podudara s decimalom naziva datoteke** za svaku temu.
- **H1 naslovi se podudaraju sa `spec/structure.md`** znak po znak, a ne samo vodeća decimala.
- **Potrebni odjeljci** prisutni su u svakoj sadržajnoj temi (dijelovi od prvog do osmog, tema N.1 i više), **točno predloškim redoslijedom**.
- **Minimalni broj riječi** za svaku sadržajnu temu (1 500 riječi), s popisom dopuštenih iznimki u skripti za namjerne izuzetke.
- **Bez dugih crta (em-dash)** ni u jednoj Markdown datoteci.
- **Kratke crtice (en-dash) samo između znamenki**, pa "2.1–2.8" prolazi, a sve ostalo pada.
- **Bez zabranjenih fraza** ("not only", "but also", "load-bearing").
- **Sve interne `.md` poveznice se razrješuju.**
- **Prozna upućivanja pokazuju na stvarne teme**: upućivanje na broj teme bez odgovarajuće datoteke na disku pada, koristeći isti obrazac upućivanja kao automatsko povezivanje tema na objavljenoj stranici.
- **Wikipedijine poveznice su ispravno oblikovane** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` odgovara datotekama na disku**, u oba smjera.
- **README, početna stranica i stranica sadržaja povezuju svaku temu.**

## Kad provjera padne

Neuspjeli redak imenuje datoteku i problem. Uobičajeni popravci:

- Pronađena duga crta: preoblikujte rečenicu da uklonite crtu. Nemojte je samo izbrisati.
- Nedostaje odjeljak: dodajte odjeljak `##` koji nedostaje iz predloška teme.
- Nepodudaranje strukture: dodali ste ili preimenovali temu bez ažuriranja `spec/structure.md`, ili obratno. Vratite ih u sklad.
- Neispravna poveznica: popravite putanju ili je ažurirajte nakon preimenovanja.
- Praznina u numeriranju: ponovno numerirajte tako da je dio neprekinut od N.0.

## Osim paketa za provjeru

- `just spell` pokreće [codespell](https://github.com/codespell-project/codespell) nad repozitorijem. Konfiguracija, uključujući popis lažno pozitivnih za zanemarivanje, je odjeljak `[tool.codespell]` u `pyproject.toml`.
- `just stats` ispisuje Markdown izvještaj (broj riječi po temi, tanke teme, Wikipedijine poveznice, unosi referenci) iz `tools/stats.py`.

## Kontinuirana integracija

- `.github/workflows/test.yml` radi na svakom pull requestu i pri pushevima na grane koje nisu main: paket za provjeru i codespell. Ovaj repozitorij ne gradi ni ne postavlja web-mjesto; prikaz se odvija u zasebnom repozitoriju `software-engineering-metrics.github.io`.
- `.github/workflows/links.yml` tjedno provjerava vanjske poveznice pomoću [lychee](https://github.com/lycheeverse/lychee) (obrasci za zanemarivanje u `.lycheeignore`) i drži rezultate u jednom issueu "Link checker report". Vanjske poveznice namjerno su izvan puta pull requesta.

## Nije pokriveno testovima

Paket provjerava strukturu i stil, a ne istinitost. Ne može reći je li referenca stvarna ni je li proza točna. Provjerite citate i činjenice ručno ili istraživačkim prolazom. Postojanje Wikipedijine poveznice (za razliku od oblika poveznice) također traži mrežnu provjeru, koju paket namjerno izostavlja da bi mogao raditi izvan mreže.
