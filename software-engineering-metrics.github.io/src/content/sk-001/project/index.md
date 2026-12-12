# O tomto projekte

Projektová dokumentácia knihy: ako je zostavená, ako ju postaviť a
skontrolovať a kde žije zdroj pravdy. Samotnú knihu nájdete v
[obsahu](../index.md).

## Mapa projektu

- **Kniha:** vydávaná v viacerých lokalizáciách v `locales/`; pozri
  [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).
  Ručne písaným zdrojom je lokalizácia `en-gb-oxendict/topics/` (63 súborov),
  `en-gb-oxendict/front-matter/` a prílohy v časti 9; `en-001`,
  `en-gb` a `en-us` sa z nej odvodzujú.
- **Zdroj pravdy:** `spec/` v koreni repozitára (na web sa
  nepublikuje). Štruktúra je deklarovaná v `spec/structure.md`, pravidlá
  písania v `spec/conventions.md` a pravopis v
  `spec/oxford-spelling.md`. Všetko ostatné sa stavia tak, aby im
  zodpovedalo.
- **Nástroje:** `tools/localize.py` odvodzuje ďalšie tri lokalizácie;
  `tools/gen_nav.py` generuje navigáciu; `tests/validate.py`
  vynucuje špecifikáciu; `justfile` ich spája.
- **Usmernenia pre prispievateľov:**
  [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md)
  v koreni repozitára a príručky v
  [sekcii prispievania](../contributing/index.md).

## Zostavenie a kontrola

Overovacia sada beží na Pythone 3 bez ďalších závislostí a bez prístupu k
sieti. Úlohy sa spúšťajú cez [just](https://github.com/casey/just).

```sh
just test    # overí štruktúru, štýl, odkazy a zhodu spec s diskom
just nav     # pregeneruje generované navigačné súbory
just check   # nav a potom test
just stats   # počty tém a slov
```

Tento repozitár obsahuje text a špecifikáciu knihy. Na webovú stránku ho
vykresľuje samostatný repozitár
[`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io).

## Ako tu funguje vývoj riadený špecifikáciou

Špecifikácia má prednosť. `spec/structure.md` hovorí, aké témy
existujú a ako sú očíslované. `spec/conventions.md` hovorí, ako majú
byť napísané. Témy sa píšu tak, aby spĺňali oboje. `tools/gen_nav.py`
odvodzuje navigáciu z tém a `tests/validate.py` porovnáva výsledok so
špecifikáciou. Ak sa témy a špecifikácia niekedy rozídu, testy zlyhajú, čo je
signál na ich opätovné zosúladenie.

Tým sa bráni posunu: zmena je „hotová“ len vtedy, keď sa špecifikácia, témy,
vygenerovaná navigácia a testy zhodujú.

## Dizajnové rozhodnutia, ktoré stojí za to poznať

- **Ploché, desatinne číslované témy.** Súbory sú
  `locales/<locale>/topics/PP-CC-slug.md`, s rovnakým slugom v každej
  lokalizácii. Časť je celé číslo; téma je desatinná; N.0 je úvod časti. To
  udržiava stabilné identifikátory a umožňuje nástrojom triediť a zoskupovať
  bez stromu adresárov.
- **Jedna ručne písaná lokalizácia, tri odvodené.** `en-gb-oxendict` je
  oxfordský pravopis, zvyk väčšiny medzinárodných normalizačných orgánov (pozri
  `spec/oxford-spelling.md`); `en-001`, `en-gb` a
  `en-us` sa z neho odvodzujú mechanicky, takže preklad sa od zdroja
  nikdy neodkloní.
- **Generovaná navigácia.** Obsah, stránka obsahu a vecný register sa generujú,
  takže sa od tém nikdy neodklonia.
- **Testy bez závislostí a offline.** Sada používa len štandardnú knižnicu,
  takže beží všade, vrátane CI a pre-commit hookov.
- **Krížové odkazy ostávajú obyčajným textom.** Próza odkazuje na témy
  desatinným číslom („pozri tému 2.1“), ako vyžaduje špecifikácia; vykresľujúci
  web zodpovedá za ich premenu na odkazy.
- **Žiadne dlhé pomlčky, pravidlom aj testom.** Zámerná štylistická voľba,
  vynucovaná, aby platila aj s rastom knihy.
- **Každá rodina metrík menuje vlastný vektor obchádzania.** Je to jediné
  pravidlo šablóny bez obdoby v sesterskom projekte
  `software-engineering-guide`: existuje preto, že celým predmetom tejto
  knihy je meranie, takže riziko samotného merania musí byť plnohodnotné, nie
  nepriame.

## Ďalšie čítanie

- [Písanie](../contributing/authoring.md) : písanie a úprava tém.
- [Navigácia](../contributing/navigation.md) : ako fungujú generované súbory.
- [Testovanie](../contributing/testing.md) : čo testy kontrolujú a ako opraviť zlyhania.
- [Príklady](../examples/index.md) : malé konkrétne príklady.
- [Zoznam zmien](changelog.md) : história pozoruhodných zmien.
