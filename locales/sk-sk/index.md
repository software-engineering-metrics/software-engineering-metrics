# Metriky softvérového inžinierstva

Pracovná kniha o dobrom meraní **softvérového inžinierstva**: ako vyberať
metriky, ktoré odrážajú skutočné výsledky, nie aktivitu, o rámcoch, na ktorých
táto kniha stavia (Flow Framework, rámec SPACE, teória hromadnej obsluhy a
metriky DORA), o rodinách metrík, na ktorých záleží, a o tom, ako prevádzkovať
program metrík, ktorý tím zlepšuje namiesto toho, aby ho policajne strážil.

Kniha pokrýva dodávanie a tok, skúsenosť vývojárov, kód a kvalitu, produktové a
obchodné výsledky, spoľahlivosť a bezpečnosť a to, ako generatívna AI mení
význam týchto čísel.

- **[Čo sú metriky softvérového inžinierstva?](uvodne-casti/what-are-software-engineering-metrics.md):** začnite tu
- **[Úvod](uvodne-casti/introduction.md):** čo táto kniha je a ako ju čítať
- **[Obsah](uvodne-casti/table-of-contents.md):** úplný zoznam tém

## Ako čítať túto knihu

Časti sú celé čísla; témy sú desatinné. Téma **N.0** uvádza každú časť;
**N.1, N.2, …** sú jej témy. Časť 9 zhromažďuje prílohy (slovník pojmov,
prehľad vzorcov, kontrolné zoznamy, šablóny, sebahodnotenie zrelosti, odkazy a
register). Každá téma o rodine metrík uvádza zásady, odporúčania, kompromisy,
pohľad podľa sektorov, príklady (podnik a štát), obchodné odôvodnenie
(ROI/TCO), antivzory, model zrelosti, otázky na diskusiu a odkazy a menuje, ako
sa metrika obchádza a aká ochranná metrika to zachytí. Prijímajte postupne;
nezavádzajte všetko naraz.

## Obsah

### Časť 1: Základy merania
- [1.0 Úvod](temy/01-00-uvod-do-casti-1-zaklady-merania.md)
- [1.1 Prečo merať softvérové inžinierstvo](temy/01-01-preco-merat-softverove-inzinierstvo.md)
- [1.2 Goodhartov zákon a psychológia metrík](temy/01-02-goodhartov-zakon-a-psychologia-metrik.md)
- [1.3 Výsledky pred výstupmi: výber toho, čo merať](temy/01-03-vysledky-pred-vystupmi-co-merat.md)
- [1.4 Správa a vlastníctvo metrík](temy/01-04-sprava-a-vlastnictvo-metrik.md)
- [1.5 Zdroje údajov a inštrumentácia](temy/01-05-zdroje-udajov-a-instrumentacia.md)
- [1.6 Štatistická gramotnosť pre inžinierske metriky](temy/01-06-statisticka-gramotnost-pre-inzinierske-metriky.md)

### Časť 2: Metriky toku
- [2.0 Úvod](temy/02-00-uvod-do-casti-2-metriky-toku.md)
- [2.1 Rámec Flow Framework](temy/02-01-ramec-flow-framework.md)
- [2.2 Položky toku: funkcie, chyby, riziká a dlh](temy/02-02-polozky-toku-funkcie-chyby-rizika-a-dlh.md)
- [2.3 Rýchlosť toku a rozdelenie toku](temy/02-03-rychlost-toku-a-rozdelenie-toku.md)
- [2.4 Čas toku a zaťaženie toku](temy/02-04-cas-toku-a-zatazenie-toku.md)
- [2.5 Efektivita toku a rozpracovaná práca](temy/02-05-efektivita-toku-a-rozpracovana-praca.md)
- [2.6 Cycle time a jeho zložky](temy/02-06-cycle-time-a-jeho-zlozky.md)
- [2.7 Teória radov](temy/02-07-teoria-radov.md)
- [2.8 Metriky hodnotového toku podľa Lean](temy/02-08-metriky-hodnotoveho-toku-podla-lean.md)
- [2.9 Metriky pull requestov a revízie kódu](temy/02-09-metriky-pull-requestov-a-revizie-kodu.md)
- [2.10 Rámec metrík DORA](temy/02-10-ramec-metrik-dora.md)

### Časť 3: Skúsenosť vývojárov a rámec SPACE
- [3.0 Úvod](temy/03-00-uvod-do-casti-3-skusenost-vyvojarov-a-ramec-space.md)
- [3.1 Rámec SPACE](temy/03-01-ramec-space.md)
- [3.2 Metriky spokojnosti a pohody](temy/03-02-metriky-spokojnosti-a-pohody.md)
- [3.3 Metriky výkonu a zástupné ukazovatele výsledkov](temy/03-03-metriky-vykonu-a-zastupne-ukazovatele-vysledkov.md)
- [3.4 Metriky aktivity a ich limity](temy/03-04-metriky-aktivity-a-ich-limity.md)
- [3.5 Metriky komunikácie a spolupráce](temy/03-05-metriky-komunikacie-a-spoluprace.md)
- [3.6 Efektivita a tok: hlboká práca a prerušenia](temy/03-06-efektivita-a-tok-hlboka-praca-a-prerusenia.md)
- [3.7 Prieskumy skúsenosti vývojárov a metriky DevEx](temy/03-07-prieskumy-skusenosti-vyvojarov-a-metriky-devex.md)

### Časť 4: Metriky kódu a kvality
- [4.0 Úvod](temy/04-00-uvod-do-casti-4-metriky-kodu-a-kvality.md)
- [4.1 Metriky zložitosti kódu](temy/04-01-metriky-zlozitosti-kodu.md)
- [4.2 Pokrytie testmi a účinnosť testov](temy/04-02-pokrytie-testmi-a-ucinnost-testov.md)
- [4.3 Obrat kódu a analýza horúcich miest](temy/04-03-obrat-kodu-a-analyza-horucich-miest.md)
- [4.4 Statická analýza a metriky zápachov kódu](temy/04-04-staticka-analyza-a-metriky-zapachov-kodu.md)
- [4.5 Meranie technického dlhu](temy/04-05-meranie-technickeho-dlhu.md)
- [4.6 Metriky dokumentácie a znalostí](temy/04-06-metriky-dokumentacie-a-znalosti.md)

### Časť 5: Produktové a obchodné metriky
- [5.0 Úvod](temy/05-00-uvod-do-casti-5-produktove-a-obchodne-metriky.md)
- [5.1 Miera uniknutých chýb a kvalitové úniky](temy/05-01-miera-uniknutych-chyb-a-kvalitove-uniky.md)
- [5.2 Metriky prijatia a používania funkcií](temy/05-02-metriky-prijatia-a-pouzivania-funkcii.md)
- [5.3 Metriky zákazníckych a obchodných výsledkov](temy/05-03-metriky-zakaznickych-a-obchodnych-vysledkov.md)
- [5.4 Náklady a jednotková ekonomika inžinierstva](temy/05-04-naklady-a-jednotkova-ekonomika-inzinierstva.md)
- [5.5 Návratnosť investícií do inžinierskych iniciatív](temy/05-05-navratnost-investicii-do-inzinierskych-iniciativ.md)

### Časť 6: Metriky spoľahlivosti, prevádzky a bezpečnosti
- [6.0 Úvod](temy/06-00-uvod-do-casti-6-spolahlivost-prevadzka-a-bezpecnost.md)
- [6.1 Ukazovatele a ciele úrovne služby a rozpočty chýb](temy/06-01-ukazovatele-a-ciele-urovne-sluzby-a-rozpocty-chyb.md)
- [6.2 Metriky incidentov: detekcia, reakcia a obnova](temy/06-02-metriky-incidentov-detekcia-reakcia-a-obnova.md)
- [6.3 Metriky pohotovosti, kapacity a prevádzkovej záťaže](temy/06-03-metriky-pohotovosti-kapacity-a-prevadzkovej-zataze.md)
- [6.4 Metriky riadenia bezpečnosti a zraniteľností](temy/06-04-metriky-riadenia-bezpecnosti-a-zranitelnosti.md)

### Časť 7: Metriky vo veku AI
- [7.0 Úvod](temy/07-00-uvod-do-casti-7-metriky-vo-veku-ai.md)
- [7.1 Zmena paradigmy generatívnej AI](temy/07-01-zmena-paradigmy-generativnej-ai.md)
- [7.2 Meranie vývoja softvéru s pomocou AI](temy/07-02-meranie-vyvoja-softveru-s-pomocou-ai.md)
- [7.3 Riziká inflácie metrík a zrieďovania kvality](temy/07-03-rizika-inflacie-metrik-a-zriedovania-kvality.md)
- [7.4 Telemetria výsledkov ako nová vodiaca hviezda](temy/07-04-telemetria-vysledkov-ako-nova-vodiaca-hviezda.md)

### Časť 8: Budovanie programu metrík
- [8.0 Úvod](temy/08-00-uvod-do-casti-8-budovanie-programu-metrik.md)
- [8.1 Návrh dashboardu inžinierskych metrík](temy/08-01-navrh-dashboardu-inzinierskych-metrik.md)
- [8.2 Prehľad nástrojov: postaviť verzus kúpiť](temy/08-02-prehlad-nastrojov-postavit-verzus-kupit.md)
- [8.3 Zavádzanie metrík bez šírenia strachu](temy/08-03-zavadzanie-metrik-bez-sirenia-strachu.md)
- [8.4 Model zrelosti programov inžinierskych metrík](temy/08-04-model-zrelosti-programov-inzinierskych-metrik.md)
- [8.5 Postupná mapa zavádzania](temy/08-05-postupna-mapa-zavadzania.md)

### Časť 9: Prílohy
- [9.0 Úvod](temy/09-00-prilohy.md)
- [9.1 Slovník pojmov](temy/09-01-slovnik-pojmov.md)
- [9.2 Prehľad definícií a vzorcov metrík](temy/09-02-prehlad-definicii-a-vzorcov-metrik.md)
- [9.3 Kontrolné zoznamy](temy/09-03-kontrolne-zoznamy.md)
- [9.4 Šablóny](temy/09-04-sablony.md)
- [9.5 Sebahodnotenie zrelosti](temy/09-05-sebahodnotenie-zrelosti.md)
- [9.6 Odkazy a ďalšie čítanie](temy/09-06-odkazy-a-dalsie-citanie.md)
- [9.7 Register](temy/09-07-register.md)

## Prierezové témy

[Goodhartov zákon](https://en.wikipedia.org/wiki/Goodhart%27s_law) riadi každú
tému: meranie, z ktorého sa stane cieľ, prestáva byť dobrým meraním, a preto
každá rodina metrík tu prichádza so svojím vektorom obchádzania a ochrannou
metrikou. Výsledky sa všade vážia viac než výstup a aktivita. Povinnosti
vykazovania štátu a podnikov sa berú ako vstupy do návrhu, nie dodatočné
dovetky, a posun ku generatívnej AI sa berie ako dôvod prehodnotiť, čo tieto
metriky znamenajú, nie len ako nový stĺpec na dashboarde.

## Nad rámec tém

- **[Príklady](priklady/index.md):** malé konkrétne príklady myšlienok knihy v praxi.
- **[O tomto projekte](projekt/index.md):** ako sa kniha stavia, kontroluje a vydáva.
- **[Prispievanie](prispievanie/index.md):** ako pomôcť a pravidlá štýlu.
