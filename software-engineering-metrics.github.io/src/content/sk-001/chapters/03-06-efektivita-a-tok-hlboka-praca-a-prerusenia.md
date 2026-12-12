# 3.6 Efektivita a tok: hlboká práca a prerušenia

## Prehľad a motivácia

**Efektivita a tok**, posledný rozmer SPACE (téma 3.1), meria absenciu trenia a
schopnosť udržať neprerušovanú sústredenú prácu. Tento rozmer leží na
pomedzí metrík toku dodávania z časti 2 (efektivita toku z témy 2.5 meria,
ako práca prechádza systémom tímu) a niečoho osobnejšieho: individuálnej
kognitívnej skúsenosti hlbokej a sústredenej inžinierskej práce a toho, ako
často túto skúsenosť rozbijú prerušenia. Softvérové inžinierstvo sa viac než
väčšina znalostnej práce opiera o udržiavanie veľkého množstva kontextu v
pracovnej pamäti naraz, preto je voči cene prerušenia mimoriadne zraniteľné.

Výskum tejto ceny je konzistentný a vytriezvujúci: obnovenie sústredenia na
hlbokú a zložitú prácu po prerušení netrvá sekundy, bežne to zaberie mnoho
minút, niekedy takmer pol hodiny, kým sa plne znovu vybuduje [pracovná
pamäť](https://en.wikipedia.org/wiki/Working_memory), ktorú inžinier držal pred
prerušením. Inžinier, ktorého deň je rozbitý na pätnásťminútové bloky
poradami, upozorneniami a prepínaním kontextu, môže ukazovať množstvo aktivity
(téma 3.4) a pritom urobiť oveľa menej skutočne náročnej práce, než by
dokázal ten istý inžinier s dvoma chránenými neprerušovanými hodinami. Tento
rozmer existuje práve na to, aby tento neviditeľný náklad zviditeľnil.

Pre veľké tímy sa cena prerušení znásobuje štrukturálne: viac porád, väčšia
koordinačná réžia medzi tímami, viac kanálov Slacku a upozornení, viac
procesných kontrolných bodov, z ktorých každý sa samostatne zdá rozumný, no
spolu deň zle rozdrobia. Podniky a štátne organizácie so svojimi ťažšími
potrebami správy a koordinácie sú k tejto fragmentácii obzvlášť náchylné a
tento rozmer dáva vedeniu konkrétny spôsob, ako ju merať a brániť sa jej,
namiesto toho, aby „čas na sústredenie“ bral ako vágnu kultúrnu ambíciu,
ktorú v skutočnosti nikto nechráni.

## Kľúčové zásady

- **Prepínanie kontextu má skutočnú a merateľnú, nie len pociťovanú cenu.**
  Obnovenie sústredenia po prerušení bežne trvá mnoho minút, nie sekundy.
- **Zaťaženie poradami a frekvencia prerušení sú merateľné, nie len
  anekdotické.** Údaje z kalendára a nástrojov dokážu oboje priamo vyniesť.
- **Chránený neprerušovaný čas je vzácny zdroj, ktorý treba zámerne
  brániť,** nie ten, ktorý predvolene prežije, keď organizácia rastie.
- **Tento rozmer často vysvetľuje medzeru medzi aktivitou a výkonom**
  (témy 3.3 a 3.4): vysoká aktivita pri nízkom výkone niekedy pochádza z
  rozdrobených dní plných prerušení.
- **Individuálne rozdiely v potrebe sústredenia sú skutočné** a tento rozmer
  by mal formovať tímové normy, nie vnucovať všetkým rovnaký rigidný rozvrh.

## Odporúčania

### Zaťaženie poradami a fragmentáciu merajte priamo z údajov kalendára

Vypočítajte počet a dĺžku neprerušovaných blokov aspoň dvoch hodín, ktoré má
inžinier v typickom týždni, z údajov kalendára. Toto jediné číslo, niekedy
nazývané **čas sústredenia** alebo **čas tvorcu** (maker time), je priamym a
inštrumentovateľným zástupným ukazovateľom tohto rozmeru a často sa ukáže, že
nominálne plne vyťažený inžinier nemá v typickom týždni po zarátaní porad
takmer žiadne také bloky, a toto zistenie zvyčajne prekvapí vedenie viac než
samotných inžinierov.

### Frekvenciu prerušení sledujte z údajov nástrojov, kde sú k dispozícii

Objem upozornení, frekvencia prichádzajúcich správ v pracovných hodinách a
rýchlosť prepínania medzi úlohami sa dajú približne odvodiť z existujúcich
nástrojov na spoluprácu. Tieto údaje používajte v súhrne na úrovni tímu podľa
tej istej zásady ako údaje o aktivite (téma 3.4): nikdy ako mechanizmus
individuálneho dohľadu, vždy ako tímový signál o tom, či koordinačná réžia
organizácie neprerástla to, čo chráni skutočné sústredenie.

### Chráňte výslovné bloky času na sústredenie ako tímovú či organizačnú normu

Najúčinnejší zásah, na ktorý tento rozmer ukazuje, je jednoduchý a lacný:
vyhraďte konkrétne chránené časové bloky, bežne dopoludnie alebo popoludnie v
určité dni, počas ktorých sa porady predvolene neplánujú. To vyžaduje
podporu organizácie nad rámec kontroly jediného tímu, pretože porady sa často
plánujú naprieč hranicami tímov, ale tam, kde sa to zavedie dôsledne, je to
jeden z najvýnosnejších a najlacnejších zásahov v celej tejto knihe.

### Údaje o toku korelujte s medzerou medzi aktivitou a výkonom

Keď tím ukazuje vysokú aktivitu (téma 3.4), ale stagnujúci či klesajúci výkon
(téma 3.3), skôr než budete predpokladať, že medzera odráža problém so
schopnosťami jednotlivca či tímu, skontrolujte údaje o toku a prerušeniach.
Silno rozdrobený rozvrh môže vyvolať presne tento vzor: množstvo viditeľného
pohybu a málo skutočne náročnej dokončenej práce, pretože náročná práca si
vyžaduje trvalé sústredenie, ktoré fragmentácia ničí.

### Rešpektujte individuálne rozdiely namiesto vnucovania jediného rigidného
rozvrhu

Nie každý inžinier potrebuje rovnaké vzory sústredenia ani s nimi pracuje
najlepšie; niekto naozaj premýšľa najlepšie v kratších zábleskoch, iný
potrebuje dlhé neprerušované úseky. Údaje tohto rozmeru použite na tímové
normy a predvoľby, chránené bloky, z ktorých sa dá odhlásiť, nie povinné,
namiesto jediného vynucovaného rozvrhu, ktorý predpokladá rovnaké potreby u
všetkých.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadna ochrana času na sústredenie | Maximálna pružnosť pri plánovaní porád | Rozdrobené dni znižujú kapacitu na skutočne náročnú prácu |
| Chránené bloky sústredenia na úrovni tímu | Lacné, vysoko výnosné, priamo chránia hlbokú prácu | Vyžaduje koordinačnú podporu nad rámec jedného tímu |
| Celoorganizačné obdobia bez porád | Najsilnejšia ochrana, najťažšie sa rozrušuje | Vyžaduje široký organizačný záväzok a pri rolách s väčšou potrebou koordinácie môže pôsobiť rigidne |
| Individuálne dobrovoľné plánovanie sústredenia | Rešpektuje individuálne rozdiely v štýle práce | Slabšia predvolená ochrana; pod tlakom plánovania sa ľahko rozplynie |

Hlavným napätím je **potreba koordinácie verzus ochrana sústredenia**. Veľké
organizácie skutočne potrebujú porady a koordináciu medzi tímami, aby
fungovali, a táto potreba ťahá priamo proti neprerušovanému času, ktorý hlboká
inžinierska práca vyžaduje. Napätie nevyriešite odstránením koordinácie, ale
tým, že čas na sústredenie bude výslovnou a chránenou predvoľbou, nie tým, čo
náhodou zostane po vybavení každej požiadavky na poradu, teda ochranu
sústredenia berte ako zdroj na zámernú obranu, nie ako zvyšok.

## Otázky na diskusiu s vaším tímom

1. **Koľko neprerušovaných dvojhodinových blokov má typický inžinier v našom
   tíme za týždeň, namerané zo skutočných údajov kalendára?** Väčšina tímov to
   nikdy priamo neoverila a odpoveď po zmeraní býva nižšia, než by ktokoľvek
   odhadol z dojmu.

2. **Videli sme niekedy medzeru medzi aktivitou a výkonom, ktorú by vysvetlili
   údaje o toku?** Pozrite sa na obdobie, keď tím vyzeral zaneprázdnene, ale
   na skutočne náročnej práci dodal menej, a overte, či medzeru nevysvetľuje
   zaťaženie poradami či fragmentácia.

3. **Čo by stálo zaviesť pre náš tím chránený blok bez porád a čo tomu dnes
   bráni?** Pomenujte konkrétnu prekážku, návyky plánovania naprieč tímami,
   očakávanie vedenia neustálej dostupnosti, a prediskutujte, či je naozaj
   taká pevná, ako sa zdá.

4. **Rešpektujeme individuálne rozdiely v potrebe sústredenia, alebo náš
   súčasný rozvrh predpokladá, že všetci pracujú rovnako?** Opýtajte sa členov
   tímu priamo, ako si sústredenú prácu radi organizujú, namiesto predpokladu
   jedného vzoru pre všetkých.

5. **Ako sa za posledný rok zmenilo naše zaťaženie poradami a všimol si niekto
   ten trend pred touto diskusiou?** Fragmentácia sa často vkráda postupne,
   jedna rozumne pôsobiaca opakujúca sa porada za druhou, a zriedka je
   výsledkom jediného zámerného rozhodnutia.

6. **Keby sme v celej organizácii chránili dve celé popoludnia týždenne pre
   hlbokú prácu, čomu by sme museli povedať nie a stálo by to za to?** Táto
   konkrétna kompromisná otázka vytiahne napätie medzi koordináciou a
   sústredením na svetlo, namiesto toho, aby ostalo abstraktnou ambíciou.

## Pohľad podľa sektorov

**Startup.** Zaťaženie poradami je pri malom tíme zvyčajne prirodzene nízke a
rizikom je skôr prepínanie kontextu z nosenia mnohých klobúkov naraz než
naplánované porady. Čas na sústredenie chráňte zámerne už v malom rozsahu,
pretože návyk sa ľahšie zavedie skoro než sa dorába neskôr.

**Malá firma.** Jednoduchá neformálna norma, napríklad žiadne interné porady
do poludnia, zachytí väčšinu prínosu tohto rozmeru aj bez nástrojov na
analytiku kalendára. V tomto rozsahu má disciplína väčší význam než meranie.

**Podnik.** Zaťaženie poradami a koordinačná réžia medzi tímami sa tu zle
škálujú a fragmentácia sa často vkráda cez mnoho jednotlivo rozumných
opakujúcich sa porad, na ktoré nikto súhrnne nepozrel. Dostupnosť času na
sústredenie merajte priamo z údajov kalendára v celej organizácii a chránené
bloky berte ako celoorganizačnú politiku, nie ako voľbu jednotlivých tímov,
ktorú prebíjajú návyky plánovania naprieč tímami.

**Štát.** Ťažké požiadavky na správu a koordináciu bežné vo verejnom sektore
robia zámernú ochranu tohto rozmeru obzvlášť dôležitou, pretože prirodzený ťah
k viac procesu a viac revíznym poradám je silný. Ochranu času na sústredenie
zarámujte výslovne ako investíciu do produktivity, keď argumentujete pred
zainteresovanými, ktorí môžu znižovanie porad vnímať ako znižovanie dohľadu
namiesto ochrany skutočnej inžinierskej kapacity.

## Príklady

**Podnik.** Vedenie inžinierstva finančnej technologickej firmy si všimlo
pretrvávajúcu medzeru medzi aktivitou commitov a schopnosťou tímu dodávať
načas skutočne zložité funkcie. Analýza kalendára zistila, že mediánový
inžinier má za týždeň menej než tri hodiny neprerušovaných dvojhodinových
blokov, rozdrobených rozvrhom opakujúcich sa stavových porad, z ktorých mnohé
pribudli postupne za dva roky bez jediného rozhodnutia pridať toľko
poradového zaťaženia. Firma zaviedla dve povinné celoorganizačné popoludnia
bez porad týždenne a následný prieskum a kontrola metrík dodávania o šesť
mesiacov ukázali lepšie skóre spokojnosti aj merateľné skrátenie cycle time
(téma 2.6) najmä pri zložitých viacdňových funkciách.

**Štát.** Inžiniersky tím federálnej agentúry pôsobiaci pod ťažkými
požiadavkami správy zistil na základe auditu kalendára po tom, čo niekoľko
inžinierov vyjadrilo obavy vo výstupných pohovoroch, že inžinieri trávia takmer
40 % pracovného času na stavových poradách a poradách o súlade. Namiesto
odstránenia požiadaviek správy, ktoré slúžili skutočným dozorným účelom, tím
zlúčil duplicitné stavové porady do jednej týždennej kontroly a bežné kontroly
súladu presunul z porad na asynchrónnu kontrolu dokumentácie, čím zaťaženie
poradami znížil takmer na polovicu a zachoval podkladovú dozornú funkciu, a
následné údaje z prieskumu ukázali zmysluplné zlepšenie nahláseného času na
sústredenie.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návrat z ochrany času na sústredenie je neúmerný jeho cene: príklad z
finančných technológií vyššie ukazuje merateľné zlepšenie dodávania zo zmeny,
ktorá nestála nič okrem disciplíny plánovania, dvoch popoludní bez porad
týždenne. Keďže hlboká a zložitá práca výslovne závisí od trvalej
neprerušovanej pozornosti, aj skromné zvýšenie dostupnosti skutočného času na
sústredenie môže priniesť neúmerne veľké zlepšenie schopnosti organizácie na
najťažšiu a najcennejšiu prácu.

Celkové náklady vlastníctva sú takmer celé organizačnou disciplínou, nie
investíciou do nástrojov: údaje kalendára sú zvyčajne už k dispozícii a
samotný zásah, ochrana konkrétnych blokov, nestojí na zavedenie nič okrem
ochoty odmietnuť plánovanie porad v nich. Hlavným priebežným nákladom je obrana
chráneného času pred postupným rozrušovaním, keď sa nevyhnutne objavia nové
potreby koordinácie.

## Antivzory a úskalia

- **Brať rozdrobené dni ako nevyhnutnú cenu veľkosti:** znásobuje sa postupne
  a zriedka je výsledkom jediného zámerného rozhodnutia, preto sa ľahko
  necháva neriešené.
- **Zamieňanie vysokej aktivity s vysokým výkonom bez kontroly údajov o
  toku:** rozdrobený rozvrh môže vyvolať presne tento zavádzajúci vzor.
- **Vnucovanie jediného rigidného rozvrhu sústredenia všetkým:** ignoruje
  skutočné individuálne rozdiely v tom, ako ľudia pracujú najlepšie.
- **Používanie údajov o prerušeniach či upozorneniach ako individuálneho
  dohľadu:** opakuje presne to riziko zneužitia, pred ktorým téma 3.4 varuje
  pri údajoch o aktivite.
- **Nechať chránený čas na sústredenie postupne sa rozplynúť cez výnimky:** to
  isté riziko rozplývania, pred ktorým téma 2.5 varuje pri limitoch WIP,
  uplatnené na ochranu sústredenia.
- **Pridávanie požiadaviek správy či koordinácie bez merania ich kumulatívnej
  ceny v poradách:** fragmentácia sa vkráda po jednom rozumne pôsobiacom
  doplnku.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Čas na sústredenie ani cena prerušení sa nemerajú
  ani nechránia; zaťaženie poradami rastie bez toho, aby niekto sledoval jeho
  kumulatívny účinok.
- **Úroveň 2, Rozvoj:** Existuje určité neformálne povedomie o fragmentácii,
  ale neanalyzujú sa údaje kalendára a formálne sa nezavádza chránený čas.
- **Úroveň 3, Štandardizácia:** Dostupnosť času na sústredenie sa meria z
  údajov kalendára a chránené bloky bez porad sú zavedené ako tímová či
  organizačná norma.
- **Úroveň 4, Riadenie:** Údaje o toku sa aktívne korelujú s medzerami medzi
  aktivitou a výkonom na diagnostiku nedostatočného výkonu spôsobeného
  fragmentáciou a chránený čas sa monitoruje na rozplývanie.
- **Úroveň 5, Orchestrácia:** Organizácia berie ochranu času na sústredenie
  ako plnohodnotnú investíciu do produktivity, vie ukázať konkrétne zlepšenia
  dodávania a spokojnosti z nej vyplývajúce a proaktívne ju bráni pred
  postupným prírastkovým tlakom, ktorý by ju inak rozrušil.

## Námety na diskusiu

1. Koľko skutočne neprerušovaných hodín mal každý z nás minulý týždeň?
2. Narástlo naše zaťaženie poradami postupne bez toho, aby o tom niekto zámerne rozhodol?
3. Kde môže byť nedávna medzera medzi aktivitou a výkonom v skutočnosti problémom toku?
4. Ktorú jedinú opakujúcu sa poradu by sme zrušili ako prvú, keby sme mali znížiť fragmentáciu?
5. Čo by nás v skutočnosti stálo zaviesť dve chránené popoludnia bez porad týždenne?

## Hlavné poznatky

- Efektivita a tok merajú **absenciu trenia** a schopnosť udržať
  **neprerušovanú sústredenú prácu**, od ktorej softvérové inžinierstvo závisí
  nezvyčajne silno.
- **Prepínanie kontextu má skutočnú a merateľnú cenu**, na opätovné
  sústredenie často mnoho minút, nie sekundy.
- **Dostupnosť času na sústredenie merajte priamo z údajov kalendára**;
  výsledok zvyčajne prekvapí vedenie.
- Tento rozmer často **vysvetľuje medzeru medzi aktivitou a výkonom**, ktorá by
  inak bola diagnostikovaná nesprávne.
- **Chránené bloky času na sústredenie** sú lacným a vysoko výnosným zásahom,
  ale vyžadujú zámernú obranu pred postupným rozplývaním.

## Odkazy a ďalšie čítanie

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Deep Work: Rules for Focused Success in a Distracted World*, by Cal
  Newport (cena prepínania kontextu a hodnota chráneného času sústredenia).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (cena prerušení a návrh prostredí, ktoré chránia sústredenie).
- Mark, Gloria, Daniela Gudith, and Ulrich Klocke, "The Cost of Interrupted
  Work: More Speed and Stress" (2008): empirický výskum času zotavenia po
  prerušení.
