# Písanie: tvorba a úprava tém

## Skôr než začnete písať

- Prečítajte si [pravidlá štýlu](style-rules.md) a `spec/conventions.md` v
  koreni repozitára.
- V `spec/structure.md` v koreni repozitára zistite, kam téma patrí a aké
  číslo má dostať.

## Písanie novej témy

1. Vyberte časť a ďalšie voľné desatinné číslo v nej. Číslovanie je súvislé,
   takže nová téma zvyčajne dostane číslo po poslednej téme svojej časti.
2. Vytvorte `locales/en-gb-oxendict/topics/PP-CC-slug.md` (prefix s nulami
   a pomlčkami, napríklad `02-01-...`) zo [šablóny témy](chapter-template.md).
   Píšte v oxfordskom pravopise (pozri `spec/oxford-spelling.md`); ostatné
   tri lokalizácie nikdy neupravujte priamo.
3. Píšte podľa šablóny. Každá obsahová téma potrebuje všetky svoje časti:
   prehľad, kľúčové zásady, odporúčania, kompromisy (s tabuľkou), otázky na
   diskusiu, pohľad podľa sektorov (startup, malá firma, podnik, štát),
   príklady (jeden podnikový a jeden štátny), obchodné odôvodnenie, antivzory,
   päťúrovňový model zrelosti, námety na diskusiu, hlavné poznatky a odkazy.
4. Pomenujte vektor obchádzania. Každá rodina metrík potrebuje výslovnú
   odpoveď na otázku „ako tím vylepší toto číslo bez zlepšenia toho, čo meria,
   a aká ochranná metrika to zachytí“ (pozri tému 1.2).
5. Pojmy definujte pri prvom použití. Hlavným pojmom pri prvej zmienke pridajte
   odkazy na Wikipédiu, len v próze.
6. Na súvisiace témy odkazujte desatinným číslom, napríklad „(téma 2.1)“.
7. Pridajte tému do `spec/structure.md`.
8. Ak úvod časti (N.0) vymenúva jej témy, pridajte tam odrážku.
9. Spustite `python3 tools/localize.py` na odvodenie témy do `en-001`,
   `en-gb` a `en-us`.
10. Spustite `just nav` a potom `just test`.

## Úprava existujúcej témy

- Zachovajte poradie častí a nadpisy. Testy kontrolujú, či obsahové témy stále
  majú každú povinnú časť.
- Zachovajte definície v texte, odkazy na Wikipédiu, tabuľky a zoznam odkazov,
  ak sa úprava netýka práve ich.
- Nezavádzajte dlhé pomlčky ani zakázané frázy. Ak preformulúvate, prepíšte
  vetu namiesto vloženia pomlčky.
- Potom spustite `python3 tools/localize.py`, aby sa z upraveného zdroja
  `en-gb-oxendict` znova odvodili `en-001`, `en-gb` a `en-us`.

## Premenovanie a prečíslovanie

- Premenujte súbor v `locales/en-gb-oxendict/`, aktualizujte jeho nadpis
  `# N.M Title`, aktualizujte `spec/structure.md` a každý krížový odkaz
  na staré číslo.
- Spustite `python3 tools/localize.py`, aby sa súbor premenoval aj v
  ostatných troch lokalizáciách (všetky štyri odvodzuje z rovnakých
  relatívnych ciest).
- Spustite `just nav` a `just test`. Testy označia nesúlad medzi H1 a
  názvom súboru, medzeru v číslovaní, lokalizáciu odklonenú od zdroja či
  nefunkčný odkaz.

## Pripomienka k tónu

Píšte ako skúsený kolega, ktorý čitateľovi praje úspech. Vrelo, jasne, priamo a
užitočne. Krátke vety. Žiadna vata.
