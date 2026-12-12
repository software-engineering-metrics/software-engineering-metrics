# 3.7 Prieskumy skúsenosti vývojárov a metriky DevEx

## Prehľad a motivácia

Táto téma uzatvára časť 3 praktickou mechanikou, vďaka ktorej sa dá veriť
údajom z vlastného hlásenia vo všetkých predchádzajúcich témach: ako navrhnúť
prieskum skúsenosti vývojárov (DevEx), ktorý dáva skutočný signál namiesto
súťaže obľúbenosti, a ako spojiť údaje z prieskumu s objektívnou
inštrumentáciou do súboru metrík, na ktorom organizácia skutočne dokáže
konať. Každá téma tejto časti sa opiera o nejakú formu vlastného hlásenia,
najpriamejšie spokojnosť a pohoda (téma 3.2), ale dobre navrhnutý prieskum
prospieva aj výkonu, komunikácii a toku a zle navrhnutý prieskum podkopáva
hodnotu všetkých naraz.

**Skúsenosť vývojárov (DevEx)** je širšie a novšie zarámovanie, ktoré vzniklo
okolo tej istej myšlienky, ktorú formalizoval SPACE: skutočná každodenná
skúsenosť inžinierov s vykonávaním práce, trenie, nástroje, kognitívna záťaž,
spätnoväzbové slučky, je sama merateľná a zlepšiteľná vec, nie len mäkká
kultúrna starosť. Výskum DevEx, najmä rámec navrhnutý autormi Abi Noda,
Margaret-Anne Storey, Nicole Forsgren a Michaela Greiler, usporadúva túto
skúsenosť okolo troch rozmerov: spätnoväzbových slučiek, kognitívnej záťaže a
stavu toku, ktoré úzko zodpovedajú rozmerom SPACE, ktoré táto časť už podrobne
prebrala, a rozširujú ich.

Pre veľké tímy rozdiel medzi prieskumom, ktorý dáva dôveryhodný signál, a
tým, ktorý vytvára šum alebo, horšie, aktívne zavádzajúce údaje, spočíva úplne
v detailoch návrhu, ktoré táto téma preberá: znenie otázok, voľba
hodnotiacej škály, vzorkovanie a rytmus a spôsob, ako sa výsledky oznamujú
respondentom. Podniky a štátne organizácie vykonávajúce takéto prieskumy vo
veľkom, medzi tisíckami inžinierov, si nemôžu dovoliť sa pomýliť, pretože
chybný nástroj v takom rozsahu vyprodukuje sebavedomo nesprávne závery, ktoré
formujú skutočné rozhodnutia o zdrojoch.

## Kľúčové zásady

- **Kvalita návrhu prieskumu určuje dôveryhodnosť údajov oveľa viac než jeho
  dĺžka či sofistikovanosť.** Krátky a dobre navrhnutý prieskum porazí dlhý a
  zle navrhnutý zakaždým.
- **Návratnosť je sama signálom,** nie len metrikou zberu údajov; klesajúca
  hodnota často naznačuje rozrušujúcu sa dôveru v proces.
- **Údaje z prieskumu spájajte s objektívnou inštrumentáciou** všade, kde sa
  dá, podľa zásady inštrumentácie z témy 1.5; údaje z prieskumu používajte
  výslovne na to, čo objektívne údaje nezachytia.
- **Uzavrite slučku s respondentmi.** Prieskum, ktorý nikdy viditeľne nevedie
  k zmene, učí ľudí prestať ho brať vážne.
- **DevEx a SPACE sú komplementárne zarámovania tej istej starosti,** nie
  súperiace rámce, medzi ktorými treba vyberať.

## Odporúčania

### Otázky navrhujte jasne a vyhýbajte sa sugestívnym a dvojitým
formuláciám

Píšte otázky, ktoré sa pýtajú presne na jednu vec, jednoduchým jazykom, bez
zabudovaného predpokladu v samotnej otázke. „Ako ste spokojní s našimi
nástrojmi a dokumentáciou?“ je dvojitá otázka, ktorá mieša dve potenciálne
veľmi odlišné odpovede do jednej mätúcej. Rozdeľte ju na dve samostatné.
Vyhýbajte sa sugestívnym formuláciám ako „nakoľko naša nedávna investícia do
nástrojov zlepšila vašu skúsenosť?“, ktoré predpokladajú, že zlepšenie
nastalo, namiesto neutrálnej otázky, či nastalo.

### Používajte konzistentné škály odpovedí a nové otázky pilotujte pred
širokým nasadením

Zjednoťte konzistentnú škálu odpovedí (bežná a dobre preskúmaná je päť- alebo
sedembodová [Likertova](https://en.wikipedia.org/wiki/Likert_scale) škála) v celom nástroji prieskumu, aby boli
odpovede porovnateľné medzi otázkami aj v čase. Každú novú otázku pilotujte s
malou skupinou skôr, než ju nasadíte v celej organizácii, aby ste zachytili
nejednoznačné znenie či nečakaný výklad skôr, než znehodnotí celý súbor
údajov.

### Návratnosť berte ako samostatný diagnostický signál

Sledujte návratnosť prieskumu v po sebe idúcich cykloch a klesajúcu hodnotu
berte ako varovný signál, ktorý stojí za priame preskúmanie, podobne ako
signál dôvery z témy 3.2. Klesajúca návratnosť často naznačuje únavu z
prieskumov, rozrušujúcu sa dôveru, že výsledky vedú ku krokom, alebo rastúce
podozrenie, že anonymita nie je skutočne chránená, a každý z týchto dôvodov si
zaslúži priame skúmanie namiesto odbavenia ako nepríjemnosti zberu údajov.

### Údaje z prieskumu spojte s objektívnou inštrumentáciou DevEx

Subjektívne odpovede z prieskumu spárujte s objektívnymi signálmi tam, kde
existujú: časom buildu, časom behu sady testov, časom nastavenia lokálneho
vývojového prostredia a údajmi o čase toku a prerušeniach z témy 3.6.
Odpoveď „náš build je príliš pomalý“ sa stáva oveľa použiteľnejšou, keď sa
spáruje so skutočne nameraným trendom času buildu, a táto kombinácia zachytáva
prípady, keď sa vnímanie a objektívna skutočnosť rozchádzajú v ktoromkoľvek
smere, čo samo stojí za preskúmanie.

### Uzavrite slučku: zverejňujte výsledky a viditeľné následné kroky

Po každom cykle prieskumu zverejnite poctivé zhrnutie výsledkov vrátane tých,
ktoré by vedenie najradšej nezdôrazňovalo, a verejne sa zaviažte aspoň k
jednému konkrétnemu kroku v reakcii. Prieskum, ktorý nevedie k viditeľnému
pokračovaniu, učí respondentov, že ich úprimný príspevok nemá význam, čo
zhoršuje návratnosť aj úprimnosť odpovedí v každom ďalšom cykle. Táto
disciplína uzavretia slučky je často najväčším jednotlivým faktorom toho, či
program prieskumov DevEx ostane užitočný viac rokov, alebo sa pomaly zmení na
formalitu.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Dlhý komplexný prieskum | Bohaté a podrobné údaje o mnohých témach | Nižšia návratnosť, väčšia únava, viac priestoru na zle navrhnuté otázky |
| Krátky cielený prieskum | Vyššia návratnosť, ľahšie sa dobre navrhne | Menšie pokrytie; môže prehliadnuť vznikajúci problém mimo zvoleného zamerania |
| Samotné údaje z prieskumu | Priamo zachytávajú subjektívnu skúsenosť | Zraniteľné voči skresleniu a nedajú sa overiť voči objektívnej skutočnosti |
| Prieskum spojený s objektívnou inštrumentáciou | Zachytí rozpor medzi vnímaním a skutočnosťou, použiteľnejší | Vyžaduje viac úsilia na integráciu údajov |

Hlavným napätím je **pokrytie verzus kvalita odpovedí**. Dlhší a
komplexnejší prieskum zachytí viac, ale zhorší návratnosť a zvýši riziko, že
prekĺznu zle navrhnuté otázky; krátky cielený prieskum prinesie kvalitnejšie
odpovede, ale riskuje, že mimo jeho záberu unikne niečo dôležité. Napätie
vyriešte tak, že základný opakujúci sa prieskum ponecháte krátky a dobre
pilotovaný a pre konkrétne témy, ktoré potrebujú podrobnejšie skúmanie,
použijete občasné jasne označené hĺbkové prieskumy, namiesto snahy pokryť
všetko v každom cykle.

## Otázky na diskusiu s vaším tímom

1. **Pilotovali sme niekedy novú otázku prieskumu s malou skupinou pred
   širokým nasadením, alebo idú nové otázky rovno do plného prieskumu?**
   Preskočenie pilotu je bežný spôsob, ako nejednoznačné či dvojité otázky
   znehodnotia celý súbor údajov skôr, než si niekto všimne nejasné znenie.

2. **Ako sa vyvíjala naša návratnosť za posledné cykly prieskumu a
   preskúmali sme pokles, ak nastal?** Tento trend berte ako skutočný signál
   na diskusiu, nie len ako nepríjemnosť zberu údajov na okrajovú poznámku.

3. **Spájame údaje z prieskumu s akoukoľvek objektívnou inštrumentáciou,
   alebo subjektívne vnímanie stojí vo vykazovaní úplne samo?** Nájdite aspoň
   jedno miesto, kde by párovanie otázky prieskumu s objektívnymi údajmi,
   časom buildu či frekvenciou nasadzovania, urobilo výsledok použiteľnejším.

4. **Aký konkrétny krok sme urobili ako priamy a viditeľný výsledok
   posledného cyklu prieskumu a oznámili sme ho respondentom?** Ak je poctivá
   odpoveď „nič viditeľné“, táto medzera pravdepodobne už rozrušuje dôveru v
   nástroj, bez ohľadu na to, či sa prejavila v návratnosti.

5. **Sú niektoré naše súčasné otázky sugestívne alebo dvojité a všimli by sme
   si to?** Ako skupinové cvičenie preverte skutočné súčasné otázky voči tomuto
   konkrétnemu testu.

6. **Ako sa údaje z prieskumu DevEx či SPACE porovnávajú s objektívnymi
   signálmi, keď si zdanlivo odporujú, a čo nám táto nezhoda hovorí?** Prípad,
   keď sa vnímanie a objektívne údaje rozchádzajú, je často diagnosticky
   cennejší než prípad zhody, pretože samotná medzera nesie informáciu.

## Pohľad podľa sektorov

**Startup.** Jednoduchý veľmi krátky pulzný prieskum, niekedy len jedna či dve
otázky, vykonávaný neformálne a často, v tomto rozsahu zvyčajne stačí a
prísnosť formálneho návrhu nástroja má menší význam, keď zakladateľ vie stále
pravidelne priamo hovoriť takmer so všetkými.

**Malá firma.** Bezplatný či lacný nástroj prieskumu s krátkym prispôsobeným
súborom otázok, vykonávaný štvrťročne, zachytí väčšinu hodnoty bez potreby
vyhradenej odbornosti v návrhu prieskumov. Uprednostnite disciplínu uzavretia
slučky pred sofistikovanosťou; aj malý tím ťaží z viditeľného konania na tom,
čo krátky prieskum odhalí.

**Podnik.** Kvalita návrhu prieskumu má vo veľkom rozsahu obrovský význam,
pretože chybná otázka či porušená záruka anonymity znehodnotí údaje tisícov
respondentov naraz a výsledné sebavedomo nesprávne závery môžu zle nasmerovať
významné rozhodnutia o zdrojoch. Investujte do skutočnej odbornosti v návrhu
prieskumov alebo spolupracujte so zavedenou platformou na meranie DevEx
namiesto budovania náhodného nástroja interne.

**Štát.** Návratnosť a dôvera sú obzvlášť krehké v organizáciách, kde môžu byť
zamestnanci už ostražití voči tomu, ako sa údaje interne používajú. Investujte
viac do transparentných záruk anonymity a viditeľných následných krokov práve
preto, aby ste vybudovali dôveru, vďaka ktorej je úprimná návratnosť
dosiahnuteľná v prostredí, kde skepsa voči použitiu údajov môže byť vyššia než
v typickom súkromnom sektore.

## Príklady

**Podnik.** Úvodný prieskum DevEx softvérovej firmy obsahoval otázku, v ktorej
inžinieri hodnotili „spokojnosť s nástrojmi a procesom“, dvojitú otázku
miešajúcu dve veľmi odlišné starosti. Keď zlúčené skóre vyšlo priemerne,
vedenie nevedelo povedať, či je problémom nástroje, proces alebo oboje, a
úvodné nápravné snahy dva štvrťroky mierili na nesprávnu oblasť. Rozdelenie
otázky v nasledujúcej revízii ukázalo, že skóre nástrojov je v skutočnosti
silné a skóre procesu slabé, čo presmerovalo investíciu k zjednodušeniu
ťažkopádneho procesu schvaľovania vydaní a za štvrťrok prinieslo merateľné
zlepšenie spokojnosti, na rozdiel od skorších snáh zameraných na nástroje,
ktoré mali malý účinok.

**Štát.** Prvý prieskum DevEx národnej digitálnej agentúry mal návratnosť pod
30 % a interná kontrola zistila, že zamestnanci všeobecne verili, ako sa
ukázalo správne, že jednotliví manažéri videli, kto odpovedal a kto nie, hoci
súhrnné výsledky mali byť anonymné. Agentúra prešla na skutočne nezávislú
platformu prieskumov od tretej strany s overenou anonymitou, zmenu výslovne a
opakovane oznámila a zverejnila jasné zhrnutie výsledkov predchádzajúceho cyklu
spolu s tromi konkrétnymi krokmi v reakcii. Návratnosť do dvoch cyklov stúpla
nad 70 % a vedenie agentúry výslovne pripísalo obnovenie dôvery v nástroj
kombinácii skutočnej anonymity a viditeľných následných krokov.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dobre navrhnutého programu prieskumov DevEx sú dôveryhodné a
použiteľné údaje o rozmere, skúsenosti vývojárov, ktorý inak ostáva
neviditeľný, kým sa neprejaví ako fluktuácia či spomalenie dodávania. Príklad
softvérovej firmy vyššie ukazuje cenu chybného návrhu: dva štvrťroky zle
nasmerovaného nápravného úsilia, pretože jediná zle formulovaná otázka
zmiešala dve odlišné starosti.

Celkové náklady vlastníctva zahŕňajú nástroje prieskumu, disciplínu návrhu a
pilotovania, ktorú táto téma odporúča, a priebežný záväzok v každom cykle
uzavrieť slučku viditeľným následným krokom. Tento záväzok, viac než akýkoľvek
náklad na nástroje, určuje, či program prieskumov ostane užitočný roky, alebo
sa zmení na formalitu, ktorá časom dáva čoraz menej dôveryhodné údaje.

## Antivzory a úskalia

- **Dvojité alebo sugestívne otázky:** miešajú odlišné starosti alebo
  skresľujú odpovede a bez pilotovania často ostanú nepovšimnuté.
- **Preskakovanie pilotu pri nových otázkach:** nechá nejednoznačné znenie
  znehodnotiť celý súbor údajov v plnom rozsahu.
- **Ignorovanie klesajúcej návratnosti:** prehliadne sám osebe dôležitý signál
  dôvery.
- **Nikdy neuzavrieť slučku viditeľným následným krokom:** učí respondentov,
  že ich úprimný príspevok nemá význam, a zhoršuje kvalitu budúcich údajov.
- **Brať údaje z prieskumu ako postačujúce bez objektívneho potvrdenia:**
  prehliadne prípady, keď sa vnímanie a skutočnosť rozchádzajú v ktoromkoľvek
  smere.
- **Slabé alebo neoveriteľné záruky anonymity:** najrýchlejší spôsob, ako zrútiť
  návratnosť aj úprimnosť odpovedí.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Otázky prieskumu sú náhodné a nepilotované,
  návratnosť sa nesleduje ako signál a výsledky zriedka vedú k viditeľným
  krokom.
- **Úroveň 2, Rozvoj:** Existuje určitá disciplína návrhu, ale pilotovanie je
  nedôsledné a slučka s respondentmi sa spoľahlivo neuzatvára.
- **Úroveň 3, Štandardizácia:** Otázky sa pred nasadením pilotujú, návratnosť
  sa sleduje a pri poklese preveruje a výsledky sa dôsledne zverejňujú s aspoň
  jedným konkrétnym následným krokom.
- **Úroveň 4, Riadenie:** Údaje z prieskumu sa systematicky spájajú s
  objektívnou inštrumentáciou a rozpor medzi nimi sa aktívne skúma ako
  diagnostický signál.
- **Úroveň 5, Orchestrácia:** Organizácia má zrelý, dôveryhodný a viacročný
  program prieskumov s trvalo vysokou návratnosťou, preukázateľným viditeľným
  krokom z každého cyklu a históriou zachytenia a opravy zle navrhnutých
  otázok skôr, než znehodnotili údaje.

## Námety na diskusiu

1. Zmiatla alebo zaviedla niekedy niektorá súčasná otázka nášho nástroja respondenta?
2. Aký bol posledný konkrétny krok, ktorý sme urobili ako priamy výsledok údajov z prieskumu?
3. Ako by sme zistili, že naša záruka anonymity bola porušená, hoci náhodne?
4. Kde sa naše údaje z prieskumu zhodujú či nezhodujú s objektívnou inštrumentáciou a čo nám to hovorí?
5. Čo by stálo zdvojnásobiť súčasnú návratnosť?

## Hlavné poznatky

- **Kvalita návrhu** prieskumu, jasné, jednokonceptové a neskreslené otázky,
  má väčší význam než dĺžka či sofistikovanosť.
- **Návratnosť je sama signálom**; pokles skúmajte namiesto odbavenia ako
  nepríjemnosti.
- **Údaje z prieskumu spájajte s objektívnou inštrumentáciou**, aby ste
  zachytili rozpor medzi vnímaním a skutočnosťou.
- **Uzavrite slučku**: v každom cykle zverejnite výsledky a viditeľné následné
  kroky, inak dôvera v nástroj upadne.
- **DevEx a SPACE sú komplementárne**, nie súperiace, zarámovania tej istej
  starosti o skúsenosť vývojárov.

## Odkazy a ďalšie čítanie

- Noda, Abi, Margaret-Anne Storey, Nicole Forsgren, and Michaela Greiler,
  "DevEx: What Actually Drives Productivity," *ACM Queue* (2023): rámec DevEx
  spätnoväzbových slučiek, kognitívnej záťaže a stavu toku.
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Ask Your Developer: How to Harness the Power of Software Developers and
  Win in the 21st Century*, by Jeff Lawson (organizačná investícia do
  skúsenosti vývojárov).
- *Designing and Conducting Survey Research: A Comprehensive Guide*, by
  Louis M. Rea and Richard A. Parker (všeobecná metodika návrhu prieskumov
  použiteľná na nástroje DevEx).
