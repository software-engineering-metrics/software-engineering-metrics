# Navigácia: ako fungujú generované súbory

Pre každú lokalizáciu sa štyri navigačné artefakty generujú z jej tém, nepíšu
sa ručne (plus `README.md`, generovaný raz pre referenčnú lokalizáciu
`en-gb-oxendict`):

- `README.md` (obsah na domovskej stránke repozitára; len referenčná lokalizácia)
- `locales/<locale>/index.md` (domovská stránka publikovaného webu)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (vecný register s odkazmi)

Vytvára ich
[`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py).
Neupravujte ich ručne, pretože ďalšie generovanie vašu zmenu prepíše.

## Kedy pregenerovať

Spustite `just nav` (alebo `python3 tools/gen_nav.py`) vždy, keď:

- pridáte, odstránite, premenujete či prečíslujete tému, alebo
- zmeníte nadpis témy `# N.M Title` (obsah ho používa).

Ak ste zmenili niečo v `locales/en-gb-oxendict/`, najprv spustite
`python3 tools/localize.py`, aby boli témy ostatných troch lokalizácií (a ich
generované názvy) aktuálne skôr, než ich `gen_nav.py` prečíta; pozri
[`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Ako to funguje

Pre každú lokalizáciu `gen_nav.py` prečíta každý súbor
`locales/<locale>/topics/*.md`, zoradí ich podľa desatinného čísla, zoskupí
podľa častí a:

- z nadpisov H1 tém zostaví obsah po častiach,
- zapíše ho do `locales/<locale>/index.md` a
  `locales/<locale>/front-matter/table-of-contents.md` (a len pre
  referenčnú lokalizáciu do `README.md`),
- prehľadá obsahové témy (časti 1 až 8) na pevný zoznam hlavných pojmov a
  zapíše vecný register do `locales/<locale>/topics/09-07-index.md`.

Spoločný šablónový text (úvodný odsek, „Ako čítať túto knihu“, „Prierezové
témy“ a názvy častí) sa lokalizuje rovnako ako próza tém, cez funkcie
lokalizácií v `tools/localize.py`, takže generované stránky sa v každej
lokalizácii čítajú prirodzene.

Názvy častí žijú v slovníku `PART_TITLES` blízko začiatku skriptu.
Generátor používa nadpisy častí s dvojbodkou („Part 2: Delivery and Flow
Metrics“), nikdy dlhé pomlčky.

## Čoho sa nedotýka

Špecifikácia v koreni repozitára (`spec/index.md`, `spec/structure.md` a
sprievodné súbory) je ručne písaný zdroj pravdy. Generátor do nej nezapisuje a
nie je súčasťou publikovaného webu. Ak zmeníte štruktúru, aktualizujte
`spec/structure.md` sami, potom spustite `just nav` pre odvodené súbory a
`just test` na potvrdenie, že všetko sedí.
