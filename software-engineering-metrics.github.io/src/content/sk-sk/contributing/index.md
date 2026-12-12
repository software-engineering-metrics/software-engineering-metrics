# Prispievanie

Ďakujeme, že pomáhate túto knihu zlepšovať. Vítané sú príspevky každej
veľkosti, od opravy preklepu po napísanie novej témy.

## Základné pravidlá

Kniha sa riadi prísnym redakčným štýlom. To podstatné:

- Žiadne dlhé pomlčky. Použite čiarku, dvojbodku, zátvorky alebo dve vety.
- Žiadne otrepané frázy („nielen ... ale aj“, „load-bearing“ a podobné).
- Vrelé, jasné a priame písanie. Čitateľa oslovujte „vy“. Krátke vety.
- Pojmy definujte pri prvom použití. Hlavné pojmy pri prvej zmienke prepojte
  na Wikipédiu.
- Len skutočné odkazy.
- Každá téma o rodine metrík menuje svoj vektor obchádzania a ochrannú metriku.

Úplné pravidlá sú v `spec/conventions.md` v koreni repozitára a ich krátka
podoba v [pravidlách štýlu](style-rules.md). Mechanické časti vynucujú testy.

## Príprava

Potrebujete Python 3 a [just](https://github.com/casey/just). Tento repozitár
obsahuje text a špecifikáciu knihy spolu so stránkou v SvelteKite
(`software-engineering-metrics.github.io/`), ktorá ju vykresľuje na
publikovaný web.

```sh
just         # zoznam úloh
just test    # spustí overovaciu sadu
just nav     # pregeneruje generované navigačné súbory
just stats   # počty tém a slov
```

## Ako urobiť zmenu

1. Prečítajte si príslušnú príručku: [písanie](authoring.md) pre témy,
   [navigácia](navigation.md) pre generované súbory, [testovanie](testing.md)
   pre testy.
2. Urobte najmenšiu zmenu, ktorá splní účel.
3. Ak ste pridali, odstránili, premenovali či prečíslovali tému, aktualizujte
   `spec/structure.md` v koreni repozitára a spustite `just nav`.
4. Spustite `just test`. Musí prejsť.
5. Pridajte jednoriadkový záznam do [zoznamu zmien](../project/changelog.md)
   pod **Unreleased**.

## Na čom pracovať

- Opravujte chyby, nejasné pasáže a zastarané odkazy.
- Zlepšujte príklady, najmä konkrétne podnikové a štátne.
- Overujte citácie voči skutočným zdrojom.
- Dopĺňajte medzery v pokrytí tém bez porušenia šablóny.

## Čomu sa vyhnúť

- Generované súbory neupravujte ručne (`README.md`, `index.md` každej
  lokalizácie, `front-matter/table-of-contents.md` a
  `topics/09-07-index.md`). Zmeňte témy a spustite `just nav`.
- `en-001`, `en-gb` a `en-us` neupravujte priamo; odvodzuje ich
  `tools/localize.py` z `en-gb-oxendict`.
- Nepridávajte tému bez aktualizácie `spec/structure.md`.
- Nezavádzajte dlhé pomlčky ani zakázané frázy; testy zlyhajú.

## Hlásenie problémov

Otvorte issue s opisom problému, súborom a témou a, ak je to relevantné, so
správnym zdrojom či odkazom. Na malé a konkrétne hlásenia sa reaguje
najľahšie.
