# 4.4 Statická analýza a metriky zápachov kódu

## Prehľad a motivácia

Nástroje **[statickej analýzy](https://en.wikipedia.org/wiki/Static_program_analysis)**
prechádzajú zdrojový kód bez jeho spustenia a označujú vzory, o ktorých je
známe, že korelujú s chybami, bezpečnostnými zraniteľnosťami či problémami
udržiavateľnosti: nedosiahnuteľný kód, neuzavreté zdroje, podozrivé
pretypovania, duplicitnú logiku a širšiu kategóriu **zápachov kódu** (code
smells), štrukturálnych vzorov, ktoré nemusia byť chybami, ale spravidla
sťažujú porozumenie, testovanie či bezpečnú zmenu kódu. Statická analýza je
automatizovaná a priebežná vrstva pod cielenejšími metrikami ostatných tém
tejto časti, beží pri každom commite a vynáša problémy v okamihu ich zavedenia
namiesto čakania na pravidelný audit.

Hlavnou starosťou tejto témy je medzera medzi tým, čo nástroje statickej
analýzy hlásia, a tým, na čom skutočne záleží. Nástroj môže vo veľkej kódovej
základni označiť tisíce nálezov a samotný počet nálezov je zlou metrikou,
pretože zmiešava triviálne štylistické preferencie so skutočným vážnym rizikom
a dá sa znížiť potlačovaním rovnako ľahko ako skutočnými opravami. Hodnota
statickej analýzy nepramení zo surového počtu nálezov, ale z toho, ako dobre
organizácia triedi závažnosť, predchádza regresii a odoláva pokušeniu brať
úsudok nástroja ako náhradu ľudskej revízie namiesto jej doplnku.

Pre veľké tímy je statická analýza jediným praktickým spôsobom, ako vynútiť
základnú úroveň kvality kódu a bezpečnostnej hygieny v základni väčšej, než
akú ktorýkoľvek tím dokáže celú ručne skontrolovať. Podniky a štátne
organizácie, ktoré často čelia požiadavkám súladu ohľadom praktík bezpečného
programovania, sa na statickú analýzu spoliehajú ako na zdokumentovaný a
auditovateľný dôkaz, že sa základná úroveň kontroly uplatnila dôsledne, nie len
vtedy, keď si problém náhodou všimol ľudský recenzent.

## Kľúčové zásady

- **Samotný surový počet nálezov je zlá metrika.** Zmiešava triviálne a vážne
  problémy a dá sa obchádzať potlačovaním namiesto skutočných opráv.
- **Triedenie závažnosti má väčší význam než objem.** Malý počet kritických
  nálezov si zaslúži viac pozornosti než veľký počet triviálnych.
- **Statická analýza dopĺňa ľudskú revíziu; nenahrádza ju.** Nástroje
  zachytávajú vzory; nerozumejú zámeru ani obchodnému kontextu.
- **Trend „novozavedených problémov“ je použiteľnejší než celkový počet v
  backlogu.** Hovorí, či sa súčasná prax zlepšuje alebo zhoršuje.
- **Falošne pozitívne nálezy rozrušujú dôveru v nástroj.** Neriadená miera
  falošne pozitívnych vedie tímy k paušálnemu ignorovaniu nálezov vrátane
  skutočných.

## Odporúčania

### Sledujte nálezy vážené podľa závažnosti, nie surový počet

Nástroje statickej analýzy nastavte tak, aby nálezy triedili podľa závažnosti
(kritická, vysoká, stredná, nízka alebo ekvivalentná škála), a sledujte trend
vážený závažnosťou namiesto plochého celkového počtu. Kódová základňa s nula
kritickými nálezmi a päťsto štylistickými návrhmi nízkej závažnosti je v
úplne inom stave než základňa s päťdesiatimi kritickými nálezmi a žiadnymi
štylistickými problémami, a surový počet ich berie ako zhruba rovnocenné, hoci
nie sú.

### Bránu nastavte na novozavedené nálezy, nie na celý historický backlog

Väčšina zavedených kódových základní nesie zdedený backlog nálezov, ktorý
predchádza súčasnej praxi a opraviť ho naraz by bolo neúnosne drahé. Namiesto
blokovania všetkej práce, kým sa celý backlog nevyčistí, nastavte bránu CI
podľa toho, či konkrétna zmena zavádza nové nálezy nad dohodnutý prah
závažnosti, a nechajte backlog postupne klesať bežnou údržbou pri zabránení
ďalšiemu hromadeniu. Toto rozlíšenie zrkadlí odporúčanie podlahy pokrytia z
témy 4.2: chráňte pred regresiou namiesto požiadavky nereálnej opravy naraz.

### Aktívne riaďte mieru falošne pozitívnych

Pravidelne prezrite vzorku nálezov, najmä kategóriu s veľkým objemom, a
overte, koľko z nich je skutočne falošne pozitívnych, teda prípadov, keď
nástroj označil vzor, ktorý v kontexte problémom nie je. Konfiguráciu pravidiel
upravte tak, aby potlačila skutočne šumivé kategórie s nízkou hodnotou,
namiesto toho, aby si tímy zvykli výstup nástroja paušálne ignorovať, lebo je
v ňom priveľa šumu. Vysoká neriadená miera falošne pozitívnych je najrýchlejším
spôsobom, ako zničiť dôveryhodnosť programu statickej analýzy.

### Nálezy berte ako podnet na revíziu, nie automatický verdikt

Ani legitímny nález, ktorý nie je falošne pozitívny, nevyžaduje vždy
automatickú povinnú opravu; niektoré označené vzory sú prijateľné vzhľadom na
konkrétny kontext, ktorý nástroj nevidí. Zaveďte ľahký proces, v ktorom človek
nález preverí a buď opraví, alebo ho výslovne a viditeľne zamietne so
zdokumentovaným dôvodom, namiesto slepého vynucovania každého nálezu ako
povinného alebo dovoľovania tichého nezdokumentovaného potláčania, ktoré časom
rozrušuje hodnotu nástroja.

### Statickú analýzu spájajte s ostatnými metrikami kvality kódu tejto časti

Nálezy statickej analýzy, skóre zložitosti (téma 4.1) a údaje o horúcich
miestach (téma 4.3) sú doplnkovými dôkazmi, nie súperiacimi metrikami. Súbor s
vysokou koncentráciou nevyriešených nálezov statickej analýzy, ktorý je
zároveň horúcim miestom obratu a zložitosti, je mimoriadne silným kandidátom
na prioritnú pozornosť, pretože viaceré nezávislé signály sa zbiehajú k
rovnakému záveru.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Surový počet nálezov ako metrika | Jednoduché vykazovanie | Zmiešava triviálne a vážne problémy; ľahko sa obchádza potlačovaním |
| Trend vážený závažnosťou | Presnejšie odráža skutočné riziko | Vyžaduje priebežnú údržbu klasifikácie závažnosti |
| Brána na celý historický backlog | Maximalizuje konečnú čistotu kódu | Pre zavedené základne často nepraktická; môže zastaviť všetku prácu |
| Brána len na nové nálezy | Praktická, bráni regresii, backlog môže postupne klesať | Zdedené problémy pretrvávajú dlhšie bez zámerného plánu nápravy |

Hlavným napätím je **dôkladnosť verzus praktickosť**. Politika statickej
analýzy, ktorá požaduje vyriešiť celý historický backlog pred akoukoľvek novou
prácou, je dôkladná, ale pre každú základňu so skutočnou históriou zvyčajne
nepraktická a tímy pod tým tlakom majú sklon nálezy paušálne potláčať namiesto
skutočnej opravy. Napätie vyriešte tak, že bránu nastavíte prísne na nové
nálezy a popri tom spustíte samostatné, zámerne dávkované úsilie o nápravu
zdedeného backlogu, prioritizované technikami závažnosti a porovnávania, ktoré
odporúča táto téma a téma 4.3.

## Otázky na diskusiu s vaším tímom

1. **Sledujeme trend vážený závažnosťou, alebo len surový celkový počet
   nálezov?** Pozrite sa na skutočný dashboard; surový počet býva v mnohých
   nástrojoch predvolený a správne vynesenie závažnosti často vyžaduje zámernú
   konfiguráciu.

2. **Aký je náš súčasný zdedený backlog nevyriešených nálezov a máme zámerný
   dávkovaný plán jeho znižovania, alebo sa len donekonečna hromadí?**
   Neriešený, potichu rastúci backlog je bežný a stojí za poctivé pomenovanie
   namiesto ponechania bez preskúmania.

3. **Aký je náš odhad miery falošne pozitívnych pri kategóriách nálezov s
   najväčším objemom a upravili sme podľa toho konfiguráciu pravidiel?** Ak
   ste to nikdy neoverili, odoberte vzorku z najšumivejšej kategórie a
   poctivo posúďte, koľko nálezov je skutočne riešiteľných.

4. **Dôverujú inžinieri v tíme nálezom statickej analýzy, alebo sa ich
   naučili vypínať, lebo je výstup priveľmi zašumený?** Priama a poctivá
   otázka na pocit tímu, ktorú sa oplatí položiť, pretože ignorovaný nástroj
   neprináša skutočnú hodnotu bez ohľadu na teoretické schopnosti.

5. **Ako dnes riešime legitímny nález, ktorý chce tím vzhľadom na konkrétny
   kontext zamietnuť?** Overte, či z toho proces robí viditeľné a
   zdokumentované rozhodnutie, alebo sa to deje tichým nezdokumentovaným
   potlačením, ktoré časom rozrušuje signál nástroja.

6. **Kde sa nálezy statickej analýzy, skóre zložitosti a údaje o horúcich
   miestach zbiehajú k rovnakému súboru či modulu?** Tieto tri signály
   výslovne porovnajte; zhoda viacerých nezávislých metrík je silnejší signál
   na prioritizáciu než ktorákoľvek jednotlivá.

## Pohľad podľa sektorov

**Startup.** Ľahký bezplatný nástroj statickej analýzy zaradený do CI od
začiatku je lacná poistka a zachytí skutočné problémy skoro, skôr než sa vôbec
stihne nahromadiť zdedený backlog. Súbor pravidiel udržiavajte zameraný na
skutočne hodnotné a málo šumivé kategórie namiesto okamžitého zapnutia všetkých
dostupných pravidiel.

**Malá firma.** Väčšina moderných jazykových ekosystémov obsahuje schopné
bezplatné nástroje statickej analýzy; ich zapnutie v CI s rozumnou predvolenou
sadou pravidiel vyžaduje malú investíciu. Sústreďte sa na bránu pre nové
nálezy namiesto pokusu vyriešiť naraz akýkoľvek existujúci backlog.

**Podnik.** Zámerné riadenie miery falošne pozitívnych a triedenia závažnosti
sa v tomto rozsahu stáva nevyhnutným, pretože zle vyladený nástroj, ktorý v
desiatkach tímov produkuje nadmerný šum, bude ignorovaný v celej organizácii.
Investujte do vyhradeného vlastníka konfigurácie nástrojov statickej analýzy a
ladenie pravidiel berte ako priebežnú disciplínu, nie jednorazovú úlohu pri
nastavení.

**Štát.** Nálezy statickej analýzy, najmä bezpečnostné, sú často priamo
relevantné pre súlad a audit. Udržiavajte zdokumentovaný a auditovateľný
proces triedenia, opráv či formálneho zamietnutia nálezov so zaznamenaným
odôvodnením, pretože práve táto dokumentácia býva to, čo bude chcieť vidieť
externý audítor.

## Príklady

**Podnik.** Dashboard statickej analýzy softvérovej firmy po niekoľkých rokoch
bez triedenia podľa závažnosti nahromadil vyše štyridsaťtisíc nevyriešených
nálezov v kódovej základni, číslo také veľké, že inžinieri sa na dashboard
väčšinou prestali pozerať. Revidovaný prístup roztriedil nálezy podľa
závažnosti, zistil, že skutočne kritických je menej než dvesto, a nastavil
bránu CI výslovne na nové kritické a vysoko závažné nálezy, pričom backlog
nízkej závažnosti nechal postupne klesať bežnou údržbou kódu. Do šiestich
mesiacov klesol počet kritických nálezov na jednociferné číslo a, čo je
dôležitejšie, údaje z prieskumu inžinierov ukázali obnovenú dôveru vo výstup
nástroja, keď teraz vynášal zvládnuteľný a skutočne riešiteľný signál namiesto
zahlcujúceho ignorovaného backlogu.

**Štát.** Politika bezpečnosti dodávateľského reťazca softvéru obrannej
agentúry vyžadovala pred každým vydaním statickú analýzu s nulovými
nevyriešenými nálezmi, politika, ktorá v praxi viedla vývojové tímy k
potlačeniu veľkého počtu nálezov vrátane niektorých skutočných bezpečnostných
problémov len preto, aby pod nezvládnuteľnou bránou všetko alebo nič splnili
termíny vydaní. Revidovaná politika vyžadovala nula nových kritických či
vysoko závažných nálezov zavedených ktorýmkoľvek vydaním spolu so
zdokumentovaným a sledovaným plánom a časovým rámcom nápravy zdedeného
backlogu, ktorý štvrťročne kontrolovala bezpečnostná riadiaca rada. Tento
praktický postupný prístup obnovil skutočnú bezpečnostnú kontrolu nového kódu
aj dosiahol za osemnásť mesiacov skutočný merateľný pokrok voči zdedenému
backlogu, na rozdiel od predchádzajúcej nezvládnuteľnej politiky, ktorá väčšinou
plodila potláčanie namiesto skutočných opráv.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dobre riadenej statickej analýzy je zachytenie skutočných chýb a
bezpečnostných zraniteľností skôr, než sa dostanú do produkcie, za oveľa nižšiu
cenu, než akú by na rovnaké pokrytie vyžadovalo ekvivalentné ľudské revízne
úsilie. Príklad obrannej agentúry vyššie ukazuje cenu chyby: nezvládnuteľná
politika všetko alebo nič v skutočnosti znížila reálnu bezpečnostnú kontrolu
tým, že viedla k potláčaniu, teda k opaku svojho zámeru.

Celkové náklady vlastníctva zahŕňajú samotné nástroje, pre bežné jazykové
ekosystémy často bezplatné či lacné, a priebežnú disciplínu triedenia
závažnosti, riadenia falošne pozitívnych a plánovania nápravy zdedeného
backlogu. Táto priebežná disciplína, viac než samotný nástroj, určuje, či
program statickej analýzy prináša skutočnú a dôveryhodnú hodnotu, alebo sa
zmení na ignorovaný šum.

## Antivzory a úskalia

- **Brať surový počet nálezov ako metriku:** zmiešava triviálne a vážne
  problémy a ľahko sa obchádza potlačovaním.
- **Požadovať vyriešenie celého historického backlogu pred novou prácou:**
  zvyčajne nepraktické a vedie k potláčaniu namiesto skutočných opráv.
- **Ignorovanie miery falošne pozitívnych:** neriadená úroveň šumu vedie tímy k
  úplnému vypnutiu pozornosti voči výstupu nástroja vrátane skutočných
  nálezov.
- **Tiché nezdokumentované potlačenie legitímnych nálezov:** rozrušuje signál
  nástroja a nezanecháva auditnú stopu pre účely súladu.
- **Brať nález statickej analýzy ako automatický verdikt bez ľudskej
  revízie:** prehliadne kontext, ktorý nástroj nevidí.
- **Nikdy neporovnať nálezy so zložitosťou a horúcimi miestami:** prehliadne
  silnejší signál na prioritizáciu, ktorý poskytujú zbiehajúce sa dôkazy.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Statická analýza sa nespúšťa alebo sa nálezy
  hromadia neriadene bez triedenia závažnosti a sledovania trendu.
- **Úroveň 2, Rozvoj:** V CI beží určitá statická analýza, ale triedenie
  závažnosti je nedôsledné a miera falošne pozitívnych sa neriadi.
- **Úroveň 3, Štandardizácia:** Nálezy sú vážené podľa závažnosti a CI má v
  celej organizácii bránu na nové kritické a vysoko závažné nálezy.
- **Úroveň 4, Riadenie:** Miera falošne pozitívnych sa aktívne ladí, zdedený
  backlog má zdokumentovaný dávkovaný plán nápravy a zamietnutia sú viditeľné
  a zdokumentované.
- **Úroveň 5, Orchestrácia:** Nálezy statickej analýzy, údaje o zložitosti a o
  horúcich miestach sa bežne porovnávajú na prioritizáciu investícií a
  organizácia vie ukázať konkrétne merateľné zlepšenia chýb či bezpečnosti
  vystopované k programu.

## Námety na diskusiu

1. Aký je náš súčasný trend vážený závažnosťou a zlepšuje sa, alebo zhoršuje?
2. Aký veľký je náš zdedený backlog nálezov a máme zámerný plán jeho znižovania?
3. Aký je náš odhad miery falošne pozitívnych pri najšumivejšej kategórii?
4. Dôverujú dnes inžinieri v tíme výstupu statickej analýzy, alebo ho ignorujú?
5. Kde sa v našej základni zbiehajú nálezy statickej analýzy so zložitosťou či horúcimi miestami?

## Hlavné poznatky

- Sledujte **trend vážený závažnosťou**, nie surový počet nálezov, ktorý
  zmiešava triviálne a vážne problémy.
- Bránu CI nastavte na **novozavedené nálezy**, nie na celý historický backlog,
  aby ste zabránili regresii bez požiadavky nepraktickej opravy naraz.
- Aktívne riaďte **mieru falošne pozitívnych**; neriadený šum ničí dôveru v
  nástroj a vedie k paušálnemu ignorovaniu nálezov.
- Nálezy berte ako **podnet na ľudskú revíziu** s viditeľnými a
  zdokumentovanými zamietnutiami, nie ako automatický verdikt či tiché
  potlačenie.
- Statickú analýzu porovnávajte s údajmi o **zložitosti a horúcich miestach**
  (témy 4.1, 4.3), aby ste získali zbiehajúce sa a silnejšie dôkazy na
  prioritizáciu.

## Odkazy a ďalšie čítanie

- *Static Program Analysis*, by Anders Møller and Michael I. Schwartzbach
  (teoretické a praktické základy techník statickej analýzy).
- Usmernenie OWASP o statickom testovaní bezpečnosti aplikácií (SAST),
  súčasť širších zdrojov nadácie OWASP o praktikách bezpečného vývoja softvéru.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (katalóg zápachov kódu, z ktorého čerpá veľká časť nástrojov statickej
  analýzy).
- *Working Effectively with Legacy Code*, by Michael Feathers (zvládanie
  zdedeného backlogu problémov kvality v zavedenej kódovej základni).
