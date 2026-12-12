# 7.0 Úvod do časti 7: Metriky vo veku AI

Každá metrika v tejto knihe doteraz bola postavená pre svet, v ktorom bolo
písanie kódu vzácnym a namáhavým zdrojom. Nástroje generatívnej AI zmenili
tento predpoklad rýchlejšie, než ho stihli dobehnúť metriky väčšiny
organizácií. Keď nástroj vyrobí hodnoverne vyzerajúci pull request za niekoľko
sekúnd, viaceré metriky z predchádzajúcich častí, najpriamejšie počty aktivity
(téma 3.4) a do značnej miery aj surová frekvencia nasadzovania (téma 2.10) a
dokonca pokrytie testmi (téma 4.2), ak sa naháňa neopatrne, prestávajú merať
to, čo merali. Táto časť existuje preto, že program metrík, ktorý sa s týmto
posunom výslovne nevyrovná, riskuje sebavedomé vykazovanie čísel, ktoré
potichu stratili význam alebo, horšie, aktívne škodia.

Štyri témy tejto časti majú zámerný oblúk. Téma 7.1 posun priamo pomenúva a
vysvetľuje, prečo je to zmena paradigmy, nie postupná úprava. Téma 7.2 rozoberá,
ako v skutočnosti merať, či vývoj s pomocou AI pomáha, pomocou disciplíny
výsledkov pred výstupmi, ktorú téma 1.3 zaviedla od samého začiatku knihy. Téma
7.3 menuje konkrétne nové riziká, ktoré posun prináša: metriky, ktoré sa
nafukujú bez zodpovedajúcej hodnoty, a zrieďovanie kvality, ktoré predbieha
súčasnú schopnosť odvetvia ho odhaliť. Téma 7.4 uzatvára časť odpoveďou tejto
knihy na celý posun: zámerným obratom k telemetrii výsledkov ako metrikám,
na ktorých záleží najviac, práve preto, že objem výstupu, ako táto časť všade
tvrdí, nikdy nebol tým správnym cieľom optimalizácie a generatívna AI
jednoducho spôsobila, že túto pravdu už nemožno ignorovať.

Pre veľké tímy je táto časť naliehavá, nie špekulatívna. Podniky, ktoré vo
veľkom zavádzajú AI asistentov na písanie kódu, potrebujú rýchlo vedieť, či ich
súčasné metriky stále znamenajú to, čo si myslia; štátne organizácie, ktoré pri
zavádzaní AI často postupujú opatrnejšie, ale čelia tomu istému posunu
nástrojov v širšom odvetví, z ktorého získavajú ľudí a s ktorým sa porovnávajú,
potrebujú usmernenie tejto časti, aby správne vyložili odvetvové benchmarky, keď
sa tie samy pod rovnakým tlakom posúvajú.

## Témy v tejto časti

- **7.1 Zmena paradigmy generatívnej AI:** Prečo ide o zásadnú zmenu toho, čo
  merajú viaceré existujúce metriky, nie len o nový nástroj do sady.
- **7.2 Meranie vývoja softvéru s pomocou AI:** Ako merať, či pomoc AI naozaj
  pomáha, na základe údajov o výsledkoch namiesto objemu výstupu.
- **7.3 Riziká inflácie metrík a zrieďovania kvality:** Konkrétne nové riziká
  obchádzania a kvality, ktoré posun prináša, a ako sa pred nimi chrániť.
- **7.4 Telemetria výsledkov ako nová vodiaca hviezda:** Odpoveď tejto knihy na
  celý posun: zámerný trvalý obrat k metrikám výsledkov, keď výstup lacnie.

## Ako tieto témy súvisia

Téma 7.1 vysvetľuje, prečo táto časť vôbec existuje; téma 7.2 dáva praktické
usmernenie k meraniu, ktoré posun vyžaduje; téma 7.3 menuje konkrétne režimy
zlyhania, pred ktorými sa organizácia musí chrániť pri zavádzaní vývoja s
pomocou AI; a téma 7.4 zovšeobecňuje poučenie na trvalú zásadu, ktorá prežije
akýkoľvek konkrétny nástroj či dodávateľa. Táto časť je menej samostatnou
rodinou metrík, ako časti 2 až 6, z ktorých každá pokrýva odlišnú doménu, a
viac šošovkou priloženou na celú knihu: metriky aktivity, výstupu a dokonca
niektoré metriky výsledkov z každej predchádzajúcej témy treba znova preveriť
cez otázky tejto časti, keďže vývoj s pomocou AI sa stáva štandardnou, nie
výnimočnou praxou.

Táto časť sa najpriamejšie viaže späť na zásadu výsledkov pred výstupmi z témy
1.3 a na varovanie pred metrikami aktivity z témy 3.4, oboje táto časť považuje
za správne od začiatku a teraz naliehavo potvrdené technologickým posunom,
ktorý robí z ich opaku, merania objemom, niečo aktívne nebezpečné, nie len
suboptimálne. Pripravuje aj praktické usmernenie časti 8 k budovaniu programu
metrík, pretože dashboard navrhnutý pred týmto posunom potrebuje vzhľadom na to,
čo táto časť preberá, zámerné prehodnotenie, nie len postupnú úpravu.
