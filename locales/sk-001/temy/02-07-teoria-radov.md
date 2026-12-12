# 2.7 Teória radov

## Prehľad a motivácia

**[Teória radov](https://en.wikipedia.org/wiki/Queueing_theory)** je matematické
skúmanie čakacích radov. Do knihy o metrikách softvérového inžinierstva sa
zdá zvláštnym prírastkom, kým si neuvedomíte, koľko z pipeline dodávania
sú v skutočnosti rady: pull request čakajúci na recenzenta, commit čakajúci
na CI runner, ticket čakajúci na prevzatie, správa zákazníckej podpory čakajúca
na odpoveď. Téma 2.4 už predstavila zaťaženie a čas toku a ukázala, že
preťaženie hodnotového toku prudko spomaľuje dodávanie, a témy 2.5 a 2.6
ukázali, že väčšina času dodávania je čakanie, nie práca. Teória radov je
podkladová matematika, ktorá vysvetľuje, prečo je toto všetko pravda, nie
len pozorovaný vzor.

Najužitočnejším jednotlivým výsledkom je **[Littlov zákon](https://en.wikipedia.org/wiki/Little%27s_law)**,
veta dokázaná výskumníkom operačného výskumu Johnom Littlom v roku 1961:
priemerný počet položiek v stabilnom systéme sa rovná priemernej rýchlosti,
ktorou položky prichádzajú, vynásobenej priemerným časom, ktorý každá
položka v systéme strávi. Téma 2.4 tento výsledok už použila pod vlastnými
názvami rámca Flow Framework, zaťaženie toku sa rovná rýchlosti príchodu krát
čas toku. V širšom slovníku knihy sa číta aj tak, že rozpracovaná práca (téma
2.5) sa rovná rýchlosti príchodu novej práce vynásobenej cycle time (téma
2.6). Nie je to praktické pravidlo ani korelácia pozorovaná v niekoľkých
štúdiách. Je to dôkaz platný pre každý stabilný rad bez ohľadu na to, čo rad
spracúva a ako sa rozhoduje, na čom pracovať ďalej.

Pre veľký tím je práve tá všeobecnosť zmyslom. Littlov zákon dáva kontrolu
rozumnosti, ktorá funguje rovnako, či je radom kanban nástenka, sprostredkovateľ
správ alebo spoločná pipeline CI. Ak namerané rozpracované položky, rýchlosť
príchodu a cycle time rovnicu približne nespĺňajú, jedno z troch čísel je
nesprávne, zvyčajne pre nedôslednú definíciu toho, čo sa počíta ako
„rozpracované“ či „prišlo“. Podniky a štátne organizácie prevádzkujú desiatky
takých radov naraz, spoločné okruhy revízie kódu, spoločné testovacie
prostredia, spoločné schvaľovacie rady, a Littlov zákon je najlacnejším
dostupným nástrojom na zachytenie zlej definície metriky skôr, než povedie k
zlému personálnemu či procesnému rozhodnutiu.

## Kľúčové zásady

- **Littlov zákon je dôkaz, nie heuristika.** Rozpracovaná práca sa rovná
  rýchlosti príchodu krát cycle time pre každý stabilný rad a je rýchlou
  kontrolou, či sú vaše metriky dodávania vnútorne konzistentné.
- **Vyťaženie neškáluje s čakacím časom lineárne.** Keď sa spoločný zdroj
  blíži k plnému vyťaženiu, zdržanie v rade rastie prudko, nie postupne.
  Zdroj bežiaci na 95 % často čaká mnohonásobne dlhšie než zdroj na 80 %, nie
  len „o niečo horšie“.
- **Priemer radu skrýva najhorší prípad.** Uvádzanie len priemerného času
  čakania zakrýva dlhý a bolestivý chvost blízko kapacity, presne to, pred čím
  varuje téma 1.6 pri používaní percentilov namiesto priemerov.
- **Definíciu radu možno obísť rovnako ľahko ako každú inú metriku.** Či sa
  niečo počíta ako „prišlo“, „rozpracované“ či „obslúžené“, je voľba, ktorú
  možno vyladiť tak, aby lichotila dashboardu bez zmeny toho, čo sa s prácou
  skutočne deje.
- **Pipeline je zvyčajne rad radov.** Pipeline dodávania reťazí viacero etáp a
  najpomalšia z nich udáva tempo celému reťazcu bez ohľadu na to, ako rýchlo
  bežia ostatné.

## Odporúčania

### Skôr než svojim číslam uveríte, preverte ich Littlovým zákonom

Vezmite nameraný priemer rozpracovaných položiek tímu, priemernú týždennú
rýchlosť príchodu nových položiek a priemerný cycle time a overte, či sa
rozpracovaná práca približne rovná rýchlosti príchodu krát cycle time. Keď
nerovná, nepredpokladajte, že sa mýli teória. Hľadajte skutočnú príčinu:
nedôsledne počítanú hranicu etapy, prácu, ktorá je „zablokovaná“, ale stále sa
počíta ako rozpracovaná, alebo rýchlosť príchodu meranú za iné okno než cycle
time. Táto jediná kontrola zachytí viac zlej inštrumentácie, než väčšina tímov
nájde akýmkoľvek iným spôsobom.

### Vyťaženie každého spoločného zdroja s obmedzenou kapacitou sledujte priamo

Identifikujte zdroje, ktoré vaša pipeline dodávania zdieľa medzi mnohými
tímami, okruh revízie kódu, klaster CI, testovacie prostredie, a skôr než
plánujete, že budú bežať pri hranici, zmerajte, ako vyťažený je každý ako
podiel dostupnej kapacity. Spoločná skupina recenzentov bežiaca takmer na
plnej kapacite vytvára čakacie časy v rade revízií, ktoré rastú oveľa
rýchlejšie než skromný nárast dopytu, ktorý ich spôsobil, presne tá
dynamika za radou témy 2.9 sledovať čas do prvej revízie ako predbiehajúci
ukazovateľ.

### Oddeľte rýchlosť príchodu, mieru úspechu, mieru zlyhania a mieru preskočenia

Odolajte zlučovaniu všetkého, čo opustí rad, do jedného čísla „priepustnosti“
či „rýchlosti obsluhy“. Sledujte štyri veci samostatne: ako rýchlo práca
prichádza, koľko jej úspešne skončí, koľko zlyhá a vyžaduje prerábku a koľko
sa opustí alebo potichu zahodí skôr, než ju niekto dokončí. Pipeline, ktorá
vyzerá rýchlo, pretože jej miera preskočenia potichu stúpla, v skutočnosti
nedodáva viac, a ukáže vám to len samostatné sledovanie týchto štyroch mier.

### Viacetapové pipeline modelujte ako rad radov

Pipeline dodávania alebo akýkoľvek viacetapový proces, životný cyklus
incidentu, náborovú pipeline, berte ako reťaz radov, nie ako jednu nerozlíšenú
hmotu „času“. Celkovú rýchlosť príchodu určuje prvá etapa, celkovú rýchlosť
dokončenia posledná a celkové počty chýb a preskočení pipeline sú súčtom za
jednotlivé etapy. Toto zarámovanie hneď povie, do ktorej etapy sa oplatí
investovať: do tej s najhoršou kombináciou vysokého vyťaženia a vysokej miery
zlyhania či preskočenia, nie do tej, ktorú je náhodou najľahšie
inštrumentovať.

### Personál a limity WIP nastavujte s ohľadom na vyťaženie, nie len na priepustnosť

Keď rozhodujete, koľko recenzentov či CI runnerov tím potrebuje, nedimenzujte
kapacitu presne na priemernú rýchlosť príchodu. Rad bežiaci v priemere na
100 % vyťaženia má v praxi prakticky nekonečný čakací čas, pretože skutočné
príchody sú nerovnomerné, nie dokonale hladké. Zámerne plánujte rezervu a
vetu „naši recenzenti sú takmer stále zaneprázdnení“ berte ako varovný signál
budúcich čakacích časov, nie ako dôkaz efektívneho využitia zdrojov.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadny formálny model radov, personál podľa pocitu | Rýchle na začiatok; tím nepotrebuje nový slovník | Sústavne podceňuje, ako prudko rastie čakací čas pri plnej kapacite |
| Littlov zákon ako kontrola rozumnosti existujúcich metrík | Lacný, nevyžaduje nové nástroje, rýchlo zachytí zlé definície | Kontroluje len konzistenciu, sám neurčí príčinu |
| Plná simulácia radov (rozdelenia príchodov, viacero obsluhujúcich) | Najpresnejšia predpoveď správania čakacieho času pod zaťažením | Vyžaduje skutočnú štatistickú zručnosť a údržbu, ktorú väčšina tímov neudrží |
| Sledovanie vyťaženia spoločných zdrojov bez hlbšieho modelovania | Jednoduché, použiteľné, zachytí najväčšiu príčinu utekajúcich čakacích časov | Nehovorí nič o tom, prečo je vyťaženie vysoké a čo s podkladovou príčinou robiť |

Hlavným napätím je **prísnosť verzus prijatie**. Plná simulácia radov dá
najpresnejšiu odpoveď, ale takmer žiadny inžiniersky tím ju nevybuduje ani
neudrží, a model, ktorému nikto neverí a ktorý nikto neaktualizuje, je horší
než žiadny. Littlov zákon a základné sledovanie vyťaženia sa vzdávajú časti
presnosti, ale nevyžadujú špecializovanú štatistickú zručnosť a priamo sa
hodia k metrikám, ktoré tím už zbiera pre témy 2.4 až 2.6. Predvolene
používajte tieto lacné a ľahko prijateľné kontroly a plnú simuláciu vyhraďte
pre zriedkavý prípad, keď je jediný spoločný zdroj, veľká flotila CI alebo
špecializovaný okruh revízie, dosť drahý na to, aby investíciu odôvodnil.

## Otázky na diskusiu s vaším tímom

1. **Spĺňajú naše namerané rozpracované položky, rýchlosť príchodu a cycle
   time skutočne Littlov zákon, a ak nie, prečo?** Je to najrýchlejšia
   dostupná diagnostika zlej definície metriky. Prejdite spolu skutočné
   čísla a ak rovnica približne neplatí, dohľadajte nesúlad k konkrétnej
   definičnej nedôslednosti namiesto odmietnutia kontroly.

2. **Ktoré spoločné zdroje v našej pipeline dodávania bežia blízko plného
   vyťaženia a poznáme naozaj ich číslo vyťaženia?** Väčšina tímov vie
   pomenovať zdroj, ktorý sa „vždy zdá zaneprázdnený“, ale jeho vyťaženie
   nikdy priamo nezmerala. Identifikujte dva či tri najobmedzenejšie spoločné
   zdroje a získajte pre každý skutočné číslo.

3. **Zlievame úspech, zlyhanie a preskočenie do jedného čísla priepustnosti a
   čo by sme videli, keby sme ich rozdelili?** Jediný počet „dokončených
   položiek“ môže rásť, aj keď kvalita klesá alebo sa práca potichu opúšťa.
   Prepočítajte priepustnosť nedávneho obdobia ako tri samostatné čísla a
   prediskutujte, čo rozpad odhalil a zlúčené číslo skrývalo.

4. **Kde v našej pipeline je skutočné úzke hrdlo, najpomalšia etapa, ktorá
   udáva tempo všetkému za ňou?** Tímy často investujú do zrýchlenia etapy,
   ktorá sa dá najľahšie zlepšiť, namiesto tej, ktorá skutočne obmedzuje
   celkovú priepustnosť. Identifikujte etapu s najhoršou kombináciou vysokého
   vyťaženia a vysokej miery zlyhania či preskočenia.

5. **Keby sme pridali kapacitu najobmedzenejšiemu spoločnému zdroju, zlepšil
   by sa čakací čas naozaj, alebo by sa dopyt jednoducho rozrástol a zaplnil
   ju?** Táto otázka oddeľuje skutočný nedostatok kapacity od problému
   dopytu a od odpovede závisí, či je správnou nápravou viac ľudí, limit WIP
   alebo zmena spôsobu, akým sa práca pred vstupom do radu prioritizuje.

6. **Predefinovali sme niekedy, čo sa počíta ako „rozpracované“ či „prišlo“,
   tak, aby dashboard vyzeral lepšie bez zmeny toho, čo sa s prácou naozaj
   dialo?** Oplatí sa na to poctivo a konkrétne opýtať, so skutočnými
   príkladmi z posledného roka, a nebrať to len ako hypotetickú obavu.

## Pohľad podľa sektorov

**Startup.** Pri hŕstke inžinierov je väčšina radov dosť krátka na to, aby
bola formálna analýza radov prehnaná. Užitočný návyk je skromnejší: všimnúť
si, keď sa jeden človek, často najskúsenejší inžinier, stal faktickým
spoločným zdrojom, na ktorom všetko ostatné čaká, a brať to ako problém
vyťaženia, ktorý stojí za pomenovanie aj bez formálneho modelu.

**Malá firma.** Tím v malej firme zriedka potrebuje niečo sofistikovanejšie
než sledovať vyťaženie jedného či dvoch skutočne spoločných zdrojov, často
jediného recenzenta či jedinej pipeline nasadenia, a sledovať bod, keď sa
„zvyčajne dostupný“ potichu zmení na „zvyčajne úzke hrdlo“. Stačí tabuľka;
vyhradené nástroje v tomto rozsahu nie sú potrebné.

**Podnik.** Spoločné zdroje sa v podnikovom meradle rýchlo množia: centrálny
platformový tím, spoločná rada bezpečnostnej revízie, spoločná flotila CI
slúžiaca desiatkam produktových tímov. Práve pri týchto zdrojoch si sledovanie
vyťaženia zarobí, pretože jediný preťažený spoločný zdroj môže potichu
zhoršovať čas dodávania každému tímu, ktorý od neho závisí, a vlastné metriky
žiadneho tímu neodhalia príčinu, ktorá žije mimo jeho pipeline.

**Štát.** Programy dodávania s viacerými agentúrami a dodávateľmi často vedú
prácu cez spoločné schvaľovacie rady, spoločné procesy bezpečnostnej
akreditácie a spoločné testovacie prostredia, ktoré žiadny jednotlivý tím
neovláda ani nedokáže sám zväčšiť. Analýza radov týchto spoločných brán,
rýchlosť príchodu, kapacita, vyťaženie, je často najjasnejším dostupným
dôkazom pre obchodné zdôvodnenie pridania kapacity alebo zmeny spôsobu, akým
sa práca pred bránou dávkuje.

## Príklady

**Podnik.** Interný platformový tím poskytovateľa cloudovej infraštruktúry si
všimol, že lead time zmien (téma 2.10) postupne narástol v každom produktovom
tíme závislom od jeho spoločnej flotily CI, hoci žiadny tím nezmenil spôsob
práce. Analýza vyťaženia zistila, že flotila v pracovných hodinách beží nad
90 %, ďaleko za bodom, kde teória radov predpovedá, že čakací čas rastie
prudko, nie postupne. Platformový tím pridal kapacitu CI a zaviedol
spravodlivé plánovanie, aby nápor jediného tímu nemohol monopolizovať rad.
Mediánový čas čakania na CI za mesiac klesol o viac než polovicu, čo dokázalo,
že úzkym hrdlom bol po celý čas spoločný neviditeľný rad.

**Štát.** Tím digitálnych služieb národnej povoľovacej agentúry dva roky
sledoval spracovanie žiadostí ako jediné číslo priepustnosti „uzavreté prípady
za týždeň“ a číslo vyzeralo stabilne. Bližšia analýza, ktorá číslo rozdelila
na schválené, zamietnuté a žiadateľmi po dlhom čakaní opustené prípady,
zistila, že miera opustenia sa za to isté obdobie takmer strojnásobila, kým
schválenia ostali rovnaké. Littlov zákon uplatnený na rad pracovníkov ukázal,
že rozpracované prípady narástli ďaleko nad to, čo naznačoval uvádzaný
priemerný čas spracovania, teda prípady sa potichu hromadili v stave, ktorý sa
nepočítal ako „čakanie“. Agentúra prestavala definície sledovania prípadov
tak, aby poctivo počítali každý otvorený prípad, a pridala kapacitu
pracovníkov dimenzovanú na udržanie vyťaženia pod 85 %, čo sa teraz sleduje
ako stály prevádzkový cieľ popri čísle priepustnosti.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom základnej analýzy radov je, že mení „pipeline pôsobí pomaly“ na
konkrétne a obhájiteľné rozhodnutie, pridať rezervu tomuto spoločnému zdroju,
rozdeliť túto zlúčenú metriku na skutočné zložky, namiesto vágneho tlaku
„pracujte rýchlejšie“, ktorý míňa skutočnú príčinu. Príklad z cloudovej
infraštruktúry vyššie, polovičný čakací čas vďaka náprave kapacity a
plánovania namiesto zmeny správania tímov, je vzor, ktorý táto analýza
spoľahlivo prináša: náprava je takmer vždy lacnejšia než žiadať od všetkých
nadväzujúcich tímov, aby sa pohybovali rýchlejšie okolo úzkeho hrdla, ktoré
nevidia.

Celkové náklady zavedenia sú skutočne nízke. Littlov zákon a sledovanie
vyťaženia nepotrebujú nové nástroje nad rámec toho, čo už od vás žiadajú témy
2.4 až 2.6: rýchlosť príchodu, rozpracovanú prácu a cycle time. Investícia je
najmä analytická disciplína, preverovanie čísel navzájom a pravidelná kontrola
vyťaženia spoločných zdrojov skôr, než sa stanú ďalším nevysvetleným
zhoršením lead time organizácie.

## Antivzory a úskalia

- **Dimenzovanie kapacity spoločného zdroja presne na priemernú rýchlosť
  príchodu:** zaručuje vysoké vyťaženie a utekajúce čakacie časy vždy, keď je
  dopyt čo len krátko nerovnomerný.
- **Uvádzanie len priemerného času čakania, nikdy percentilu:** skrýva dlhý
  chvost, na ktorom ľuďom čakajúcim v ňom záleží najviac.
- **Zlievanie úspechu, zlyhania a preskočenia do jedného čísla
  priepustnosti:** vektor obchádzania v jadre tejto témy. Tím pod tlakom môže
  priepustnosti dodať zdravý vzhľad tým, že potichu nechá rásť mieru
  preskočenia, opustené tickety, potichu zahodené požiadavky, prácu, ktorá sa
  nikdy nezapočíta ako zlyhanie. Ochrannou metrikou je sledovať príchody,
  úspech, zlyhanie a preskočenie ako štyri samostatné viditeľné čísla, rovnakou
  disciplínou, akú téma 1.2 žiada pre každú metriku v tejto knihe, aby sa
  rastúca miera preskočenia nemohla skryť za plochý graf priepustnosti.
- **Brať „naši ľudia sú stále zaneprázdnení“ ako pochvalu:** je to príznak
  vysokého vyťaženia, hlavnej príčiny dlhých a nepredvídateľných čakacích
  časov.
- **Prevymedzenie „rozpracované“ na tiché zníženie rozpracovanej práce:**
  presunie prácu do nepočítaného stavu, „zablokované“, „pozastavené“, bez
  zmeny toho, ako dlho trvá jej dokončenie, a porušuje kontrolu Littlovým
  zákonom, ktorá by to inak zachytila.
- **Predpoklad, že model radov po vybudovaní nepotrebuje údržbu:** vzory
  príchodov a kapacita sa neustále menia a zastaraný model dáva sebavedomo
  nesprávne predpovede.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Žiadny rad sa výslovne nemeria; o čakaní sa hovorí
  anekdoticky ako „veci pôsobia pomaly“.
- **Úroveň 2, Rozvoj:** Rýchlosť príchodu, rozpracovaná práca a cycle time sa
  sledujú pre aspoň jednu pipeline, ale nikdy sa nepreverujú Littlovým
  zákonom ani voči vyťaženiu spoločných zdrojov.
- **Úroveň 3, Štandardizácia:** Littlov zákon je bežná kontrola konzistencie v
  pipeline dodávania a vyťaženie sa výslovne sleduje pri najvýznamnejších
  spoločných zdrojoch.
- **Úroveň 4, Riadenie:** Úspech, zlyhanie a preskočenie sa sledujú samostatne
  pre každý významný rad a kapacitné rozhodnutia používajú ciele vyťaženia,
  nie len priemerný dopyt.
- **Úroveň 5, Orchestrácia:** Organizácia modeluje svoje hlavné pipeline ako
  rady radov, systematicky identifikuje skutočné úzke hrdlá a vie ukázať
  konkrétne kapacitné či procesné zmeny urobené na základe analýzy radov s
  nameraným zlepšením čakacieho času.

## Námety na diskusiu

1. Vyberte jednu našu pipeline dodávania a overte, či jej čísla dnes spĺňajú Littlov zákon.
2. Pomenujte jediný spoločný zdroj v organizácii, o ktorom by väčšina povedala, že je „stále zaneprázdnený“, a zistite jeho skutočné vyťaženie.
3. Ako by vyzeral náš graf priepustnosti, keby sme ho za posledný štvrťrok rozdelili na mieru úspechu, zlyhania a preskočenia?
4. Keby sme tento rok museli pridať kapacitu práve jednému spoločnému zdroju, ktorému a akým dôkazom by sme to zdôvodnili?

## Hlavné poznatky

- **Littlov zákon**, rozpracovaná práca sa rovná rýchlosti príchodu krát cycle
  time, je dôkaz, nie heuristika, a je najlacnejšou dostupnou kontrolou, či sú
  vaše metriky dodávania vnútorne konzistentné.
- **Čakací čas rastie prudko, nie postupne, keď sa vyťaženie blíži k plnej
  kapacite.** „Stále zaneprázdnení“ berte ako varovný signál, nie ako pochvalu.
- Sledujte **rýchlosť príchodu, mieru úspechu, zlyhania a preskočenia**
  samostatne; ich zliatie do jedného čísla priepustnosti je hlavným vektorom
  obchádzania tejto témy.
- Viacetapovú pipeline modelujte ako **rad radov** a investujte do etapy s
  najhoršou kombináciou vysokého vyťaženia a vysokej miery zlyhania či
  preskočenia, nie do tej, ktorá sa najľahšie zlepšuje.
- Uprednostnite lacné a ľahko prijateľné kontroly, **Littlov zákon a sledovanie
  vyťaženia**, pred plnou simuláciou radov, ktorú máloktorý tím udrží.

## Odkazy a ďalšie čítanie

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*.
  Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and
  Solve Performance Problems on the Computer Systems You Work With*.
  CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
