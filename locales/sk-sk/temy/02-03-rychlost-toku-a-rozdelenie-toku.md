# 2.3 Rýchlosť toku a rozdelenie toku

## Prehľad a motivácia

**Rýchlosť toku** je počet položiek toku (téma 2.2) dokončených za dané
obdobie, teda miera [priepustnosti](https://en.wikipedia.org/wiki/Throughput)
rámca Flow Framework. **Rozdelenie toku** je podiel jednotlivých typov
položiek toku, funkcií, chýb, rizík a dlhu, medzi položkami dokončenými v tom
istom období. Obe metriky sú navrhnuté tak, aby sa čítali spolu: samotná
rýchlosť odpovedá na „koľko sme dodali“ a samotné rozdelenie na „aká to bola
práca“, no ani jedna otázka bez druhej veľa neznamená. Tím môže zvýšiť
rýchlosť, kým sa rozdelenie potichu posúva od funkcií k prepracovávaniu chýb,
čo na grafe rýchlosti vyzerá ako zrýchlenie a v skutočnosti je príznakom
klesajúcej kvality.

Toto párovanie je tá istá disciplína, akú téma 1.2 žiada pre každú rodinu
metrík v tejto knihe: nikdy neuvádzajte číslo rýchlosti bez ochrannej
metriky, ktorá ukáže, čo tá rýchlosť stála. Rýchlosť toku je najpriamejším
zovšeobecnením metriky priepustnosti v tejto časti, duchom bližším k
frekvencii nasadzovania (téma 2.10) než ktorémukoľvek inému číslu v knihe, no
vníma typ položky tak, ako frekvencia nasadzovania nikdy nevnímala.
Frekvencia nasadzovania povie, ako často sa kód dostáva do produkcie;
rýchlosť toku spárovaná s rozdelením povie, ako často sa do produkcie dostáva
hodnota a aký druh hodnoty to je.

Pre veľké tímy s mnohými súbežnými hodnotovými tokmi toto párovanie odhalí
vzor, ktorý jediné číslo priepustnosti úplne skryje: hodnotový tok, ktorého
rýchlosť vyzerá zdravo, kým sa rozdelenie potichu posunulo takmer k čistej
práci na funkciách a potichu vyhladuje kapacitu na dlh a riziko, ktorú podľa
témy 2.2 treba zámerne chrániť. Podniky porovnávajúce priepustnosť medzi
produktovými líniami aj štátne úrady vykazujúce výstup dodávania dozorným
orgánom potrebujú toto párovanie, aby si surový výstup nepomýlili so
skutočným a udržateľným pokrokom.

## Kľúčové zásady

- **Rýchlosť bez rozdelenia skrýva, čo sa skutočne dodalo.** Rastúci počet
  položiek nehovorí nič o tom, či je zdravý, obchádzaný alebo potichu
  vychýlený k najľahšej dostupnej práci.
- **Rozdelenie bez rýchlosti skrýva rozsah.** Zdravo vyzerajúce percentuálne
  rozdelenie znamená málo, ak neviete, koľko celkovej práce predstavuje.
- **Obe metriky sa musia vykazovať spolu, vždy.** Je to priame uplatnenie
  zásady párovania s ochrannou metrikou z témy 1.2 na údaje o toku.
- **Rýchlosť je vystavená rovnakému substitučnému obchádzaniu ako každá
  metrika počtu položiek.** Rozdelenie ťažkej práce na mnoho malých a ľahkých
  položiek nafúkne počet bez toho, aby prinieslo primerane viac hodnoty.
- **Zdravé rozdelenie závisí od kontextu, nie je to pevný cieľ.** Téma 2.2 to
  rozoberá podrobne; rýchlosť a rozdelenie treba vždy vykladať voči cieľu,
  ktorý ten kontext naznačuje.

## Odporúčania

### Rýchlosť toku uvádzajte ako trendovú čiaru, nikdy ako číslo jedného obdobia

Počet položiek jedného obdobia je zašumený a ľahko sa vyloží zle. Zakreslite
rýchlosť toku za niekoľko po sebe idúcich období a pozerajte sa na trend, nie
na jednotlivý bod, rovnako ako téma 1.6 odporúča pre každú metriku v
časovom rade náchylnú na prirodzenú variáciu.

### Nikdy nepredkladajte rýchlosť toku bez rozdelenia vedľa nej

Berte to ako tvrdé pravidlo pre každý dashboard či správu, nie ako príjemný
doplnok. Graf rýchlosti zobrazený osamote pozýva presne k tomu chybnému
čítaniu, ktorým sa táto téma začína: rastúca priepustnosť, ktorá je v
skutočnosti rastúcim podielom prerábok alebo ľahkých funkcií vytláčajúcich
kapacitu na dlh a riziko. Oboje dajte na to isté zobrazenie, vždy.

### Vážte rýchlosť veľkosťou alebo zložitosťou, keď sa veľkosti položiek veľmi líšia

Surový počet položiek považuje jednoriadkovú zmenu konfigurácie a
niekoľkotýždňovú migráciu architektúry za rovnocenné, čo pozýva k tomu istému
substitučnému obchádzaniu, ktoré táto kniha už pomenovala pri frekvencii
nasadzovania (téma 2.10): rozdelenie ťažkej práce na mnoho malých položiek
nafúkne počet bez primerane väčšieho dodania. Kde sa veľkosti veľmi líšia,
vážte rýchlosť hrubým odhadom veľkosti či zložitosti alebo sledujte popri
počte aj priemernú veľkosť položky, aby zmenšujúci sa priemer vedľa rastúceho
počtu bol viditeľný a nie skrytý.

### Sledujte posun rozdelenia toku, nie len jeho aktuálnu snímku

Najužitočnejším signálom v rozdelení toku sú zriedka presné percentá
aktuálneho obdobia; je ním smer zmeny za niekoľko období. Ustálený posun,
funkcie rastú, kým dlh a riziko potichu klesajú, sa oplatí predložiť
zainteresovaným dlho predtým, než sa stane problémom kvality či
bezpečnosti, o ktorom téma 2.2 varuje, že sa pri vzore továrne na funkcie
hromadí neviditeľne.

### Rýchlosť toku medzi hodnotovými tokmi porovnávajte len so skutočnou opatrnosťou

Dva hodnotové toky s rôznou granularitou položiek, veľkosťou tímov či fázou
produktu nie sú priamo porovnateľné len podľa surovej rýchlosti, je to ten
istý problém férovosti, ktorý téma 2.10 pomenúva pre frekvenciu nasadzovania
medzi tímami. Rýchlosť používajte najprv na vlastný trend hodnotového toku a o
porovnanie medzi tokmi sa pokúste až po overení, že definície a granularita
položiek sú skutočne porovnateľné.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Samotná surová rýchlosť počtu položiek | Jednoduchá na výpočet aj vysvetlenie | Vystavená substitučnému obchádzaniu; skrýva, aká hodnota sa dodala |
| Rýchlosť spárovaná s rozdelením | Ukazuje spolu rozsah aj zmes hodnoty | Na zmysluplnosť vyžaduje disciplinovanú klasifikáciu položiek toku (téma 2.2) |
| Rýchlosť vážená veľkosťou | Odoláva substitučnému obchádzaniu cez delenie veľkostí | Vyžaduje dôslednú a dohodnutú metódu odhadu v celom tíme |
| Porovnanie rýchlosti medzi hodnotovými tokmi | Užitočné pri investičných rozhodnutiach na úrovni portfólia | Ľahko neférové bez overenia skutočne porovnateľných definícií |

Hlavným napätím je **jednoduchosť verzus odolnosť voči obchádzaniu**. Surový
počet položiek je najľahšie vypočítateľné a vysvetliteľné číslo, ale zároveň
ho najľahšie nafúknuť rozdelením ťažkej práce na mnoho malých kúskov.
Napätie vyriešte tak, že hlavnú metriku ponecháte jednoduchú, surovú rýchlosť
spárovanú s rozdelením, a váženie veľkosťou vyhradíte pre hodnotové toky, kde
je známe, že sa veľkosti položiek líšia natoľko, že jednoduchý počet začal
aktívne zavádzať.

## Otázky na diskusiu s vaším tímom

1. **Keď uvádzame rýchlosť toku, je vedľa nej vždy rozdelenie toku, alebo
   rýchlosť niekedy stojí sama?** Číslo rýchlosti bez rozdelenia je podľa
   ústrednej zásady tejto témy neúplný obraz. Skontrolujte na túto medzeru
   skutočné dashboardy a správy.

2. **Zmenila sa priemerná veľkosť položky popri rastúcej rýchlosti a
   dozvedeli by sme sa to?** Zmenšujúci sa priemer vedľa rastúceho počtu je
   typickým podpisom substitučného obchádzania pri položkách toku. Vytiahnite
   skutočné údaje namiesto predpokladu, že vzor nenastal.

3. **Porovnali sme niekedy našu rýchlosť s rýchlosťou iného tímu bez overenia,
   že definície a granularita položiek sa naozaj zhodujú?** Neférové
   porovnanie môže tím tlačiť k obchádzaniu vlastných čísel, len aby vyzeral
   porovnateľne, a opakuje riziko, ktoré kniha už pomenovala pri frekvencii
   nasadzovania.

4. **Posunulo sa za posledné obdobia rozdelenie toku jedným smerom a
   rozhodol o tom niekto zámerne?** Pomalý posun sa obdobie po období ľahko
   prehliadne. Zakreslite viacero období spolu a poctivo hľadajte trend skôr,
   než predpokladáte, že súčasný rozpad je stabilný.

5. **Keby chcel niekto nafúknuť rýchlosť toku bez väčšieho množstva
   skutočnej práce, aký by bol najľahší spôsob a zachytilo by to naše
   súčasné vykazovanie?** Prejdite konkrétnu mechaniku delenia ťažkých
   položiek na ľahké a prediskutujte, či by dashboard tento vzor naozaj
   odhalil.

6. **Dostávajú sa rýchlosť a rozdelenie k obchodným zainteresovaným niekedy
   spolu, alebo hore putuje len titulok rýchlosti?** Zásada párovania chráni
   pred chybným čítaním len vtedy, keď obe polovice naozaj vidia ľudia, ktorí
   z údajov rozhodujú.

## Pohľad podľa sektorov

**Startup.** Rýchlosť toku sa v tomto rozsahu zvyčajne ľahko sleduje
neformálne, keďže celý tím má o priepustnosti približnú predstavu. Užitočnou
disciplínou je spárovať ju s rozdelením aj neformálne, aby si zakladateľ
nepomýlil rastúci počet uzavretých ticketov so skutočným pokrokom funkcií,
keď počet v skutočnosti ovláda opravovanie chýb z ranej fázy.

**Malá firma.** Rýchlosť a rozdelenie sledujte spolu v akomkoľvek ľahkom
nástroji, ktorý už používate na klasifikáciu položiek toku (téma 2.2);
vyhradená analytická platforma v tomto rozsahu nie je potrebná. Návyk vždy
ich vidieť vedľa seba má väčší význam než prepracovanosť nástrojov.

**Podnik.** Porovnanie rýchlosti medzi hodnotovými tokmi je v tomto rozsahu
lákavé pri určovaní priorít portfólia a práve tam je riziko neférovosti
najväčšie, pretože rôzne produktové línie majú oprávnene veľmi rozdielnu
granularitu položiek. Skôr než porovnaniami rýchlosti zdôvodníte investičné
rozhodnutia medzi tímami, investujte do overenia porovnateľných definícií.

**Štát.** Rýchlosť toku spárovaná s rozdelením dáva technologickému lídrovi vo
verejnom sektore oveľa silnejší dôkazový základ na vykazovanie výstupu
dozorným orgánom než samotná surová priepustnosť, pretože ukáže nielen koľko
sa dodalo, ale aj to, že zmes odráža zámerné a obhájiteľné rozdelenie medzi
novú funkcionalitu, nápravu chýb a riadenie rizík.

## Príklady

**Podnik.** Platformový tím dodávateľa softvéru vykazoval tri štvrťroky po
sebe stabilne rastúcu rýchlosť toku, trend, ktorý vedenie oslavovalo ako
zrýchľovanie dodávania. Bližší pohľad na rozdelenie toku, vyžiadaný až po
eskalácii zákazníka kvôli opakujúcim sa chybám, odhalil, že podiel „funkcií“
v tejto rastúcej rýchlosti v tom istom období v skutočnosti klesol zo 70 % na
45 % a medzeru vyplnili opravy chýb. Tím dodával viac položiek, ale čoraz
menší podiel z nich bol novou hodnotou; zvyšok bola prerábka, ktorú samotný
graf rýchlosti úplne zakryl.

**Štát.** Tím dátovej platformy národného štatistického úradu sledoval
rýchlosť toku ako hlavnú metriku dodávania do výročnej správy pre dozornú
radu. Keď sa člen rady opýtal, aký podiel tejto rýchlosti predstavuje novú
verejnú funkcionalitu, tím zistil, že číslo nikdy nerozdelil podľa typu
položky toku a nevedel priamo odpovedať. Úrad následne zaviedol spárované
vykazovanie rýchlosti a rozdelenia, ktoré ukázalo, že práca na rizikách a
súlade vyvolaná novou reguláciou ochrany údajov oprávnene spotrebovala
rastúci podiel kapacity; rada toto obhájiteľné rozdelenie ochotne prijala,
keď bolo výslovne ukázané a nie ponechané v nevysvetlenom poklese rýchlosti.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom párovania rýchlosti s rozdelením je poctivejší a lepšie
obhájiteľný obraz výstupu dodávania, než ktorýkoľvek údaj dáva sám. Príklad s
dodávateľom softvéru vyššie, zistenie, že rastúca rýchlosť v skutočnosti
odrážala klesajúci výstup funkcií, je presne to chybné čítanie, ktorému
párovanie predchádza, a zachytiť tento vzor včas je oveľa lacnejšie než ho
objaviť až po tom, čo otázku vynúti problém kvality viditeľný pre
zákazníkov.

Keď je klasifikácia položiek toku (téma 2.2) už zavedená, celkové náklady
vlastníctva sú minimálne: rozdelenie je priamočiare zhrnutie už zatriedených
položiek a disciplína zobrazovať obe metriky spolu je konvencia vykazovania,
nie technická investícia. Väčšinu nákladov odporúčaní tejto témy organizácia
zaplatila už vtedy, keď zaviedla poctivú klasifikáciu položiek toku.

## Antivzory a úskalia

- **Vykazovanie rýchlosti toku bez rozdelenia:** vektor obchádzania v jadre
  tejto témy. Tím pod tlakom na dodanie môže zvýšiť počet položiek tým, že
  uprednostní malé a ľahké funkcie a vyhne sa ťažším položkám dlhu, rizík či
  chýb, alebo rozdelí veľké položky na mnoho malých, a graf rýchlosti
  zobrazený osamote to prečíta ako zrýchlenie namiesto skutočného posunu v
  tom, čo sa dodáva. Ochrannou metrikou je tá istá disciplína párovania, akú
  téma 1.2 žiada v celej knihe: nikdy neukazujte rýchlosť bez rozdelenia a
  pravidelne kontrolujte popri počte aj priemernú veľkosť položky, aby ste
  zachytili práve delenie.
- **Porovnávanie rýchlosti medzi hodnotovými tokmi s rôznou granularitou:**
  vedie k neférovému a zavádzajúcemu porovnaniu.
- **Považovanie rozdelenia jedného obdobia za stabilné:** prehliadne pomalý a
  zmysluplný posun, ktorý odhalí len pohľad na trend.
- **Nechať k obchodným zainteresovaným dôjsť len titulok rýchlosti:**
  premárni celú ochrannú hodnotu zásady párovania.
- **Ignorovanie priemernej veľkosti položky pri oslavovaní rastúcej
  rýchlosti:** prehliadne typický podpis substitučného obchádzania.
- **Stanovenie cieľa rýchlosti bez odkazu na rozdelenie:** pozýva presne k
  obchádzaniu, pred ktorým táto téma menovite varuje.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Rýchlosť toku, ak sa sleduje, sa uvádza sama bez
  údajov o rozdelení a nikto neoveril substitučné obchádzanie.
- **Úroveň 2, Rozvoj:** Niektoré tímy sledujú rozdelenie, ale pri vykazovaní
  sa nedôsledne páruje s rýchlosťou a neposudzuje sa ako trend.
- **Úroveň 3, Štandardizácia:** Rýchlosť a rozdelenie sa vždy uvádzajú spolu a
  sledujú ako trendy, pričom sa monitoruje priemerná veľkosť položky na
  zachytenie substitučného obchádzania.
- **Úroveň 4, Riadenie:** Posun rozdelenia sa preveruje proaktívne skôr, než
  sa stane problémom kvality či bezpečnosti, a porovnania rýchlosti medzi
  hodnotovými tokmi sa robia až po overení skutočne porovnateľných
  definícií.
- **Úroveň 5, Orchestrácia:** Rýchlosť a rozdelenie priamo formujú investičné
  rozhodnutia na úrovni portfólia a organizácia vie ukázať konkrétne prípady,
  keď bol posun rozdelenia zachytený a napravený skôr, než spôsobil
  viditeľné zlyhanie.

## Námety na diskusiu

1. Obsahuje naše vykazovanie rýchlosti toku vždy aj rozdelenie, alebo sme niekedy ukázali jedno bez druhého?
2. Posunula sa nedávno priemerná veľkosť položky toku spolu so zmenou rýchlosti?
3. Vedeli by sme, keby sa naše rozdelenie toku v posledných štvrťrokoch sústavne posúvalo?
4. Čo by stačilo na to, aby niekto nafúkol našu rýchlosť bez väčšej skutočnej hodnoty, a všimli by sme si to?

## Hlavné poznatky

- **Rýchlosť toku** meria priepustnosť; **rozdelenie toku** meria, aký druh
  práce táto priepustnosť predstavuje. Uvádzajte ich spolu, vždy.
- Toto párovanie je priamym uplatnením **zásady ochrannej metriky** z témy
  1.2: nikdy neukazujte číslo rýchlosti bez kontextu toho, čo stálo.
- Hlavným vektorom obchádzania je **uvádzanie samotnej rýchlosti**, ktoré
  môže skryť posun k ľahkým funkciám alebo deleniu položiek, ktoré nafukuje
  počet bez primeranej hodnoty.
- **Posun rozdelenia** je najviditeľnejší ako trend za niekoľko období, nie v
  snímke jedného obdobia.
- **Porovnania rýchlosti medzi hodnotovými tokmi** vyžadujú na férovosť
  skutočne porovnateľné definície položiek; bez nich viac zavádzajú než
  informujú.

## Odkazy a ďalšie čítanie

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
