# Navigacija: kako rade generirane datoteke

Po lokalizaciji, četiri navigacijska artefakta generiraju se iz tema te lokalizacije, a ne pišu se ručno (plus `README.md`, generiran jednom za referentnu lokalizaciju, `en-gb-oxendict`):

- `README.md` (sadržaj na početnoj stranici repozitorija; samo referentna lokalizacija)
- `locales/<locale>/index.md` (početna stranica objavljenog web-mjesta)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (predmetno kazalo, s poveznicama)

Proizvodi ih [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py). Ne uređujte ih ručno jer će sljedeće generiranje prepisati vašu promjenu.

## Kada ponovno generirati

Pokrenite `just nav` (ili `python3 tools/gen_nav.py`) kad god:

- dodate, uklonite, preimenujete ili ponovno numerirate temu, ili
- promijenite naslov teme `# N.M Title` (sadržaj ga koristi).

Najprije pokrenite `python3 tools/localize.py` ako ste mijenjali bilo što pod `locales/en-gb-oxendict/`, tako da su teme ostalih triju lokalizacija (i njihovi generirani naslovi) ažurne prije nego ih `gen_nav.py` pročita; vidi [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Kako radi

Za svaku lokalizaciju `gen_nav.py` čita svaku datoteku `locales/<locale>/topics/*.md`, sortira po decimalnom broju, grupira po dijelu i:

- gradi sadržaj dio po dio iz H1 naslova svake teme,
- upisuje ga u `locales/<locale>/index.md` i `locales/<locale>/front-matter/table-of-contents.md` (a samo za referentnu lokalizaciju i u `README.md`),
- skenira sadržajne teme (dijelovi od prvog do osmog) tražeći fiksni popis ključnih pojmova i upisuje predmetno kazalo u `locales/<locale>/topics/09-07-index.md`.

Zajednički tekst (uvodni odlomak, "Kako čitati ovu knjigu", "Presječne teme" i naslovi dijelova) lokalizira se na isti način kao proza tema, putem lokalizacijskih funkcija `tools/localize.py`, tako da generirane stranice zvuče prirodno u svakoj lokalizaciji.

Naslovi dijelova žive u rječniku `PART_TITLES` pri vrhu skripte. Generator koristi zaglavlja dijelova s dvotočkom ("Part 2: Delivery and Flow Metrics"), nikad duge crte.

## Što ne dira

Specifikacija u korijenu repozitorija (`spec/index.md`, `spec/structure.md` i prateće datoteke) ručno je pisan izvor istine. Generator je ne piše i nije dio objavljenog web-mjesta. Ako promijenite strukturu, sami ažurirajte `spec/structure.md`, zatim pokrenite `just nav` za izvedene datoteke i `just test` da potvrdite da je sve usklađeno.
