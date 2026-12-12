# 6.2 Metriky incidentov: detekcia, reakcia a obnova

## Prehľad a motivácia

Táto téma meria, čo sa deje, keď sa rozpočet chýb z témy 6.1 míňa skutočným
zlyhaním: **incidentom**, neplánovanou udalosťou, ktorá zhorší alebo preruší
službu. Štandardný slovník na meranie toho, ako to organizácia zvláda, tvoria
štyri metriky: **priemerný čas detekcie (MTTD)**, ako dlho trvá, kým si
organizácia všimne, že niečo nie je v poriadku; **priemerný čas potvrdenia
(MTTA)**, ako dlho trvá, kým niekto prevezme zodpovednosť za reakciu;
**priemerný čas vyriešenia** či **obnovy (MTTR)**, ako dlho trvá obnovenie
služby, ten istý koncept, ktorý téma 2.10 rozoberala konkrétne pre zlyhania
spôsobené nasadením, teraz zovšeobecnený na akýkoľvek incident bez ohľadu na
príčinu; a **frekvencia incidentov**, jednoducho ako často sa incidenty vôbec
vyskytujú.

Hlavnou starosťou tejto témy, ozvenou prístupu témy 2.10 k miere neúspešných
zmien, je, že tieto čísla sú dôveryhodné len natoľko, nakoľko je dôveryhodná
organizačná kultúra okolo poctivého hlásenia a klasifikácie incidentov. Tím,
ktorý sa obáva viny za incident, má všetky stimuly nedostatočne hlásiť,
zdržiavať potvrdenie, aby nebol „na časomiere“, alebo klasifikovať vážnu
udalosť ako drobnú na ochranu vlastných metrík. Prax retrospektív po
incidentoch **[bez obviňovania](https://en.wikipedia.org/wiki/Just_culture)**, ktorú priekopnícky zaviedli
organizácie ako Etsy a formalizovala literatúra SRE od Google, existuje práve
na odstránenie tohto stimulu a táto téma ju berie ako predpoklad dôveryhodných
údajov o incidentoch, nie ako voliteľnú kultúrnu jemnosť navrch metrík.

Pre veľké tímy metriky incidentov odhaľujú, či schopnosť organizácie zlyhania
odhaliť a reagovať na ne, okrem iného vrátane nástrojov na rollback z témy
2.10, skutočne funguje v reálnych a rozmanitých podmienkach, nie len v
konkrétnom scenári zlyhania spôsobeného nasadením, ktorému sa tá téma venovala.
Podniky a štátne organizácie prevádzkujúce kritickú infraštruktúru sa na tieto
metriky spoliehajú vnútorne, aby poháňali skutočné prevádzkové zlepšenie, aj
navonok, aby zákazníkom, regulátorom či verejnosti preukázali, že incidenty sa
riešia kompetentne a časom sa zlepšujú.

## Kľúčové zásady

- **Kultúra bez obviňovania je predpokladom dôveryhodných údajov o
  incidentoch,** nie voliteľným doplnkom; strach z viny poškodzuje hlásenie,
  rýchlosť potvrdenia aj klasifikáciu závažnosti.
- **Detekcia, potvrdenie a vyriešenie sú odlišné fázy s odlišnými opravami.**
  Pomalý celkový čas obnovy môže skrývať veľmi rôzne podkladové problémy podľa
  toho, ktorá fáza je skutočne pomalá.
- **Frekvencia incidentov a MTTR sú párovaný signál,** podobne ako miera
  neúspešných zmien a čas obnovy z DORA (téma 2.10): ani jeden sám nehovorí
  celý príbeh.
- **Klasifikácia závažnosti potrebuje rovnakú prísnosť ako klasifikácia
  uniknutých chýb** (téma 5.1): konzistentné zdokumentované kritériá, nie
  náhodný úsudok.
- **Hodnota retrospektívy je v systémovom učení, nie vo výrobe čísla.** Metrika
  je vedľajším produktom dobrej praxe, nie jej cieľom.

## Odporúčania

### Čas reakcie na incident rozložte na jednotlivé fázy

Merajte a vykazujte čas detekcie (od skutočného začiatku zlyhania po to, že si
ho niekto všimne), čas potvrdenia (od upozornenia po prevzatie zodpovednosti) a
čas vyriešenia (od prevzatia po skutočnú obnovu) samostatne namiesto jediného
zlúčeného súčtu. Každá fáza ukazuje na inú opravu: pomalá detekcia na medzeru v
monitorovaní a upozorňovaní, pomalé potvrdenie na problém pohotovostného
procesu či eskalácie a pomalé vyriešenie na medzeru v nástrojoch, runbookoch
alebo diagnostických schopnostiach (téma 2.10 sa tomu venuje konkrétne pri
zlyhaniach spôsobených nasadením).

### Budujte a chráňte skutočne neobviňujúci proces retrospektív

**Retrospektíva bez obviňovania** skúma, čo sa stalo a prečo to systém
dovolil, a výslovne sa vyhýba pripisovaniu viny jednotlivcovi za chybu, ktorú
by v rovnakých okolnostiach s rovnakými informáciami mohol hodnoverne urobiť
ktorýkoľvek rozumný človek. Túto disciplínu aktívne chráňte: vedenie, ktoré
dáva príklad netrestajúcej reakcie na incidenty, výslovná písomná politika a
zvyk pýtať sa „čo v našom systéme to dovolilo“ namiesto „kto to urobil“ sú
všetko nevyhnutné priebežné investície, nie jednorazové vyhlásenie politiky.

### Závažnosť klasifikujte konzistentnými, zdokumentovanými a auditovanými kritériami

Na klasifikáciu závažnosti incidentov uplatnite rovnakú disciplínu, akú téma
5.1 odporúča pre uniknuté chyby: pevnú zdokumentovanú škálu založenú na
skutočnom dopade na zákazníkov či podnik, uplatňovanú konzistentne naprieč
tímami a pravidelne auditovanú na posun. Nekonzistentná klasifikácia, niektoré
tímy veľkorysé, iné prísne, robí celoorganizačné údaje o incidentoch rovnako
nespoľahlivými na porovnanie, ako by boli nekonzistentne klasifikované údaje o
chybách.

### Frekvenciu incidentov a MTTR sledujte spolu, nikdy izolovane

Zlepšujúce sa MTTR popri rastúcej frekvencii incidentov môže znamenať tím,
ktorý sa zlepšuje v hasení požiarov, kým podkladová spoľahlivosť systému v
skutočnosti klesá; klesajúca frekvencia popri zhoršujúcom sa MTTR môže znamenať
zriedkavejšie, ale závažnejšie a ťažšie diagnostikovateľné zlyhania, ktoré
nahrádzajú časté drobné. Obe preverujte spolu, presne podľa disciplíny
párovania rýchlosti a stability z metrík DORA časti 2, aby ste dostali poctivý
spoločný obraz.

### Z retrospektív vyťahujte a sledujte systémové akčné položky, nie len metriky

Skutočnou hodnotou procesu retrospektív sú konkrétne systémové akčné položky,
ktoré prináša: doplnené chýbajúce upozornenie, zlepšený runbook, odstránený
jediný bod zlyhania. Tieto položky sledujte do dokončenia s rovnakou
disciplínou ako backlog technického dlhu z témy 4.5, pretože retrospektíva,
ktorá prinesie poznanie bez pokračovania, premrhá organizačné učenie, ktoré má
proces zachytiť.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Jediná zlúčená metrika času reakcie na incident | Jednoduché vykazovanie | Skrýva, ktorá konkrétna fáza, detekcia, potvrdenie, vyriešenie, je skutočným problémom |
| Metriky incidentov rozložené po fázach | Diagnostické, ukazujú priamo na správnu opravu | Vyžaduje starostlivejšiu inštrumentáciu každého prechodu fázy |
| Revízia incidentov zameraná na vinu | Pôsobí zodpovedne, uspokojuje túžbu prideliť zodpovednosť | Poškodzuje budúcu úprimnosť hlásení a zriedka opraví skutočnú systémovú príčinu |
| Prax retrospektív bez obviňovania | Prináša poctivé údaje a skutočné systémové opravy | Vyžaduje trvalú kultúrnu investíciu a disciplínu vedenia na udržanie |

Hlavným napätím je **príťažlivosť individuálnej zodpovednosti verzus praktická
potreba poctivého hlásenia**. Obviniť jednotlivca po incidente môže pôsobiť
uspokojivo a vyzerať ako rázne vedenie, ale spoľahlivo to poškodí údaje každého
budúceho incidentu, pretože ľudia začnú nedostatočne hlásiť, zdržiavať
potvrdenie či zle klasifikovať závažnosť, keď sa obávajú osobných následkov.
Napätie vyriešte v prospech praxe bez obviňovania zámerne a dôsledne s vedomím,
že skutočná zodpovednosť pochádza z opravy systému, ktorý zlyhanie dovolil, nie
z potrestania jednotlivca, ktorý bol pri ňom náhodou prítomný.

## Otázky na diskusiu s vaším tímom

1. **Rozkladáme čas reakcie na incident na fázy detekcie, potvrdenia a
   vyriešenia, alebo sledujeme len jedno zlúčené číslo?** Ak existuje len
   zlúčené číslo, vyberte nedávny významný incident a skúste rozpis fáz
   dodatočne zrekonštruovať, aby ste videli, čo by ukázal.

2. **Naozaj by tím veril, že náš proces retrospektív je bez obviňovania, alebo
   strach z následkov stále formuje, ako sa incidenty hlásia a preberajú?**
   Opýtajte sa priamo a poctivo; vyhlásená politika bez obviňovania, ktorá sa v
   skutočnosti nežije, neprináša dôveryhodné údaje.

3. **Klasifikovali by dva rôzne tímy závažnosť toho istého incidentu rovnako?**
   Vyberte skutočný nejednoznačný minulý incident, nechajte zástupcov rôznych
   tímov klasifikovať ho nezávisle a výsledky porovnajte.

4. **Preverujeme frekvenciu incidentov a MTTR spolu, alebo jedno z nich dostáva
   viac pozornosti?** Overte skutočnú prax vykazovania a preverovania tohto
   párovania, ktorá zrkadlí disciplínu odporúčanú témou 2.10 pre metriky
   stability DORA.

5. **Aké percento akčných položiek z retrospektív za posledných šesť mesiacov
   sa naozaj dokončilo?** Ak to dnes nesledujete, túto medzeru sa oplatí
   pomenovať; proces retrospektív s nízkou mierou dokončenia akčných položiek
   prináša poznanie bez pokračovania.

6. **Spôsobil niekedy strach z viny, že niekto zdržal hlásenie či potvrdenie
   incidentu?** Je to nepríjemná, ale dôležitá otázka; poctivá odpoveď „áno a
   stalo sa toto“ je pre zdravie procesu incidentov oveľa cennejšia než
   reflexné „nie“.

## Pohľad podľa sektorov

**Startup.** Reakcia na incidenty býva v malom tíme z nevyhnutnosti neformálna
a formálny rozpis fáz môže byť spočiatku zbytočný. Návyk, ktorý sa oplatí
prijať skoro, sú normy diskusie bez obviňovania od prvého incidentu, pretože
skoro nastavené kultúrne návyky sa udržiavajú oveľa ľahšie, než sa dorábajú, keď
sa už ujal vzor obviňovania.

**Malá firma.** Jednoduchý spoločný denník incidentov, hoci aj neformálny, so
základnou klasifikáciou závažnosti a krátkou neobviňujúcou retrospektívou pri
čomkoľvek významnom zachytí väčšinu hodnoty tejto témy bez sofistikovaných
nástrojov či vyhradenej platformy na správu incidentov.

**Podnik.** Konzistentná klasifikácia závažnosti a skutočná trvalá kultúra bez
obviňovania sa vo veľkom udržiavajú ťažšie a obe sú nevyhnutné pre dôveryhodné
a porovnateľné údaje o incidentoch naprieč desiatkami tímov. Investujte do
zdokumentovaných klasifikačných kritérií, pravidelného auditovania a aktívneho
príkladu vedenia v neobviňujúcej reakcii, pretože kultúrny posun k obviňovaniu
sa bez zámerného priebežného protitlaku vkráda postupne.

**Štát.** Incidenty ovplyvňujúce verejné služby či kritickú infraštruktúru
často čelia vonkajšiemu skúmaniu, pozornosti médií či formálnemu vyšetrovaniu,
čo vytvára silný tlak na hľadanie vinníkov, ktorý bez aktívneho riadenia môže
priamo podkopať vnútornú prax bez obviňovania. Udržiavajte jasnú vnútornú
disciplínu bez obviňovania na skutočné systémové učenie oddelene od
akéhokoľvek procesu vonkajšej zodpovednosti, ktorý môže po vážnom incidente
nasledovať, a toto rozlíšenie jasne oznámte zamestnancom.

## Príklady

**Podnik.** Inžinierska kultúra platobnej firmy roky neformálne brala incidenty
ako niečo, pri čom treba čo najmenej rýchlo priznávať, aby človek nevyzeral
zodpovedne, čo viedlo k sústavne zlým časom detekcie a potvrdenia, ktoré
vedenie najprv pripisovalo nedostatočným nástrojom monitorovania. Kultúrny
posun k skutočne neobviňujúcim retrospektívam vrátane toho, že vedenie verejne a
konkrétne chválilo rýchle a poctivé potvrdenie incidentu namiesto chválenia
iba rýchleho vyriešenia, priniesol za dva štvrťroky merateľné zlepšenie času
detekcie aj potvrdenia a ukázal, že pôvodné úzke hrdlo bolo kultúrne, strach z
viny, nie technické, nedostatočné nástroje, ako sa pôvodne predpokladalo.

**Štát.** Operačné centrum verejného dopravného podniku historicky
klasifikovalo takmer každé narušenie služby ako „drobné“ vo vnútornom denníku
incidentov, vzor, ktorý sa novému riaditeľovi bezpečnosti zdal podozrivý
vzhľadom na pretrvávajúce neformálne sťažnosti terénnych pracovníkov na vážne
opakujúce sa problémy. Vyšetrovanie ukázalo, že klasifikácia „drobné“ sa
vyhýbala zaťažujúcemu formálnemu procesu hlásenia vyžadovanému pri vyšších
závažnostiach, čím vznikol neúmyselný stimul podhodnocovať. Agentúra
zjednodušila požiadavky formálneho hlásenia pre všetky závažnosti a výslovne
chránila zamestnancov pred vinou za poctivé hlásenie závažnosti a následné
údaje o incidentoch ukázali presnejšiu a podstatne vyššiu mieru skutočne
významných narušení, čo vedeniu konečne dalo poctivý obraz na prioritizáciu
investícií do infraštruktúry.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom skutočne neobviňujúcich, dobre klasifikovaných a po fázach rozložených
metrík incidentov sú poctivé údaje, ktoré skutočne poháňajú systémové
zlepšenie, namiesto upokojivého, ale falošného obrazu vytvoreného
nedostatočným hlásením či zlou klasifikáciou zo strachu. Príklad platobnej
firmy vyššie to ukazuje konkrétne: kultúrna oprava, nie investícia do
nástrojov, vyriešila to, čo vedenie nesprávne diagnostikovalo ako technický
problém detekcie.

Celkové náklady vlastníctva sú najmä investície do kultúry a procesu: trvalý
záväzok vedenia k praxi bez obviňovania, zdokumentované a auditované kritériá
klasifikácie závažnosti a disciplína sledovať akčné položky retrospektív do
dokončenia. Táto investícia stojí menej než alternatíva, program metrík
incidentov, ktorý produkuje sebavedomo nesprávne údaje, pretože strach poškodil
každý vstup doňho.

## Antivzory a úskalia

- **Revízia incidentov zameraná na vinu:** poškodzuje úprimnosť hlásenia,
  rýchlosť potvrdenia a klasifikáciu závažnosti každého budúceho incidentu.
- **Sledovanie len zlúčeného času reakcie:** skrýva, ktorá konkrétna fáza,
  detekcia, potvrdenie, vyriešenie, je skutočným problémom.
- **Nekonzistentná klasifikácia závažnosti naprieč tímami:** robí
  celoorganizačné údaje o incidentoch nespoľahlivými na porovnanie.
- **Preverovanie frekvencie incidentov a MTTR izolovane:** prehliadne spoločný
  poctivý obraz, ktorý párovaný signál poskytuje.
- **Proces retrospektív, ktorý prináša poznanie bez dokončených akčných
  položiek:** premrhá organizačné učenie, ktoré má proces zachytiť.
- **Vyhlásená politika bez obviňovania, ktorú vedenie v skutočnosti nežije:**
  vytvára rovnaké poškodenie údajov zo strachu ako otvorene obviňujúca kultúra.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Reakcia na incidenty je neformálna, hlásenie
  nedôsledné a kultúra náchylná na obviňovanie aktívne odrádza od poctivého
  hlásenia.
- **Úroveň 2, Rozvoj:** Existuje určité sledovanie incidentov, ale klasifikácia
  závažnosti je nekonzistentná a prax bez obviňovania je vyhlásená, no nežije
  sa dôsledne.
- **Úroveň 3, Štandardizácia:** Metriky incidentov rozložené po fázach s
  konzistentnou zdokumentovanou klasifikáciou závažnosti sa sledujú v celej
  organizácii so skutočne neobviňujúcou praxou retrospektív.
- **Úroveň 4, Riadenie:** Frekvencia incidentov a MTTR sa preverujú spolu,
  akčné položky retrospektív sa sledujú do dokončenia a klasifikácia sa
  pravidelne audituje na konzistenciu.
- **Úroveň 5, Orchestrácia:** Organizácia má preukázanú trvalú históriu praxe
  bez obviňovania, ktorá prináša poctivé údaje a skutočné systémové opravy, a
  metriky incidentov priamo a spoľahlivo informujú rozhodnutia o investíciách do
  spoľahlivosti.

## Námety na diskusiu

1. Obstál by náš proces retrospektív pri poctivej skúške, či je naozaj neobviňujúci?
2. Aký je rozpis fáz, detekcia, potvrdenie, vyriešenie, nášho najpomalšieho nedávneho incidentu?
3. Klasifikovali by dva tímy závažnosť nášho posledného významného incidentu rovnako?
4. Aké percento našich nedávnych akčných položiek z retrospektív sa naozaj dokončilo?
5. Formoval niekedy strach z viny to, ako sa incident v našom tíme hlásil či preberal?

## Hlavné poznatky

- **Kultúra retrospektív bez obviňovania je predpokladom** dôveryhodných údajov
  o incidentoch; strach z viny poškodzuje hlásenie, rýchlosť potvrdenia aj
  klasifikáciu.
- Čas reakcie rozložte na fázy **detekcie, potvrdenia a vyriešenia**, z ktorých
  každá ukazuje na inú opravu.
- Závažnosť klasifikujte **konzistentnými, zdokumentovanými a auditovanými
  kritériami**, ktoré zrkadlia disciplínu uniknutých chýb z témy 5.1.
- **Frekvenciu incidentov a MTTR** preverujte spolu, nikdy izolovane, rovnakou
  disciplínou párovania ako metriky stability DORA.
- **Akčné položky retrospektív sledujte do dokončenia**; metrika je vedľajším
  produktom dobrej praxe, nie jej cieľom.

## Odkazy a ďalšie čítanie

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (prax retrospektív bez obviňovania a metriky incidentov).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktické
  usmernenie k reakcii na incidenty a retrospektívam).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker (základný
  argument za systémové vyšetrovanie zlyhaní bez obviňovania).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy
  Engineering Blog (2012): skorá a vplyvná formulácia praxe bez obviňovania v
  prevádzke softvéru.
