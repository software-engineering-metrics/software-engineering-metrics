# Pravidlá štýlu (spoločné, vynútiteľné)

Redakčný štýl na jednom mieste. Body označené „(test)“ vynucuje
`tests/validate.py`; porušenie zhodí zostavenie. Úplná rozprávacia verzia
je `spec/conventions.md` v koreni repozitára.

## Tvrdé pravidlá

- **Žiadne dlhé pomlčky.** Nikdy nepoužívajte dlhú pomlčku (U+2014). Použite
  čiarku, dvojbodku, zátvorky alebo dve vety. En-dash (U+2013) je povolená len v
  číselných rozsahoch, ako `1–9` či `2.1–2.8`. (test)
- **Žiadne otrepané frázy.** Nepoužívajte „nielen ... ale aj“, „ale aj“ ani
  „load-bearing“. Vyhýbajte sa obratom „je dôležité poznamenať“, „v dnešnom
  uponáhľanom svete“, „je kľúčové zvážiť“, „zdá sa, že“, „dalo by sa namietať“ a
  vzorcu „nie je to len X, je to Y“. (test pre prvé tri)
- **Pojmy definujte pri prvom použití.** Skratky rozpíšte a žargón definujte,
  keď ho téma použije po prvý raz, napríklad „stredný čas do obnovy (MTTR)“.
- **Hlavné pojmy prepojte na Wikipédiu** pri prvej zmienke, raz na tému, len v
  próze. Tvar: `[pojem](https://en.wikipedia.org/wiki/Article_Title)`.
  Nikdy v nadpisoch, tabuľkách, kóde ani v časti odkazov. (tvar odkazu je test)
- **Len skutočné odkazy.** Autor a názov skutočných diel. Žiadne vymyslené
  názvy, autori ani URL.
- **Pomenujte vektor obchádzania.** Téma o rodine metrík uvádza, ako sa metrika
  obchádza a aká ochranná metrika to zachytí (téma 1.2).

## Hlas

- Vrelý, priamy, povzbudivý. Čitateľa oslovujte „vy“. Krátke vety, jednoduché
  slová. Začnite pointou.
- S názorom a prakticky. Neutrálne voči dodávateľom. Produkty menujte len ako
  faktické príklady.

## Štruktúra (test)

- Obsahové témy používajú presne poradie častí zo
  [`chapter-template.md`](chapter-template.md).
- Prvý nadpis je `# N.M Title` (číslo témy s bodkou) a zodpovedá prefixu
  súboru `PP-CC` s nulami.
- Číslovanie v každej časti je súvislé a začína od N.0.

## Po úprave

- Ak ste zmenili sadu tém, aktualizujte `spec/structure.md` a spustite
  `just nav`.
- Vždy spustite `just test`.
