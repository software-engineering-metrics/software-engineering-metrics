# 2.5 Efektivita toku a rozpracovaná práca

## Prehľad a motivácia

**Efektivita toku** je pomer aktívneho času k celkovému času pri nejakom
kuse práce: ak sa zmena aktívne kóduje, reviduje a testuje desať hodín, ale
počas celej svojej cesty deväťdesiat hodín nečinne leží v radoch, efektivita
toku je 10 %. Väčšina pipeline dodávania softvéru, keď sa poctivo zmeria,
skončí niekde medzi 10 % a 25 % efektivity toku, čo prekvapí ľudí, ktorí
čakajú, že prevláda námaha. Dominantným nákladom väčšiny systémov dodávania
nie je to, ako dlho trvá prácu urobiť, ale ako dlho práca čaká, kým sa začne.

**[Rozpracovaná práca](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) je počet
položiek, na ktorých sa v tíme alebo systéme v danom okamihu aktívne
pracuje, tá istá veličina, ktorú téma 2.4 nazýva „zaťaženie toku“.
Protiintuitívne zistenie za touto témou, podložené desaťročiami výskumu
prevádzkového manažmentu a pre dodávanie softvéru formalizované cez kanban a
teóriu radov, je, že obmedzenie WIP priepustnosť zvyčajne *zvyšuje*, nie
znižuje, pretože menej práce naraz znamená menej prepínania kontextu, kratšie
rady a rýchlejšie dokončenie každej položky, hoci sa zdá, že menej súbežnej
práce by malo celkovo priniesť menší výstup.

Pre veľké tímy porozumenie efektivite toku prerámcuje takmer každý problém
dodávania z „ľudia musia pracovať rýchlejšie“ na „práca musí menej čakať“. Na
tomto prerámcovaní záleží, pretože prvé zarámovanie pozýva k tlaku na
jednotlivcov, presne do pasce, pred ktorou varuje téma 2.6, kým druhé pozýva
k skúmaniu štruktúry radov, kapacity revízie a toho, koľko práce sa začína
súbežne, a práve tam zvyčajne leží skutočné a udržateľné zlepšenie. Podniky,
ktoré naprieč spoločnými tímami žonglujú s mnohými iniciatívami, sú na
vysoký WIP a nízku efektivitu toku obzvlášť náchylné, pretože začatie novej
práce sa vždy zdá ako pokrok, aj keď potichu spomaľuje všetko, čo už beží.

## Kľúčové zásady

- **Vo väčšine pipeline dodávania prevláda čakanie, nie aktívna námaha.**
  Efektivita toku pod 25 % je typická, nie je to známka pokazeného tímu.
- **Obmedzenie rozpracovanej práce priepustnosť zvyčajne zvyšuje,** nie
  znižuje, tým, že znižuje prepínanie kontextu a skracuje rady.
- **Začatie novej práce sa zdá ako pokrok; hodnotu v skutočnosti prináša
  dokončenie práce.** Nie je to to isté a organizácie si to bežne mýlia.
- **Vysoký WIP býva neviditeľný, kým sa nezmeria.** Tím môže žonglovať s
  oveľa viac súbežnou prácou, než si ktokoľvek jednotlivo uvedomuje.
- **Je to metrika na úrovni systému, nie jednotlivca.** Uplatňovať limity
  WIP na trestanie jednotlivcov znamená nepochopiť celý zmysel techniky.

## Odporúčania

### Skôr než budete predpokladať, že úzkym hrdlom je námaha, zmerajte efektivitu toku

Vypočítajte pomer aktívneho času k celkovému uplynutému času na reprezentatívnej
vzorke nedávnych zmien pomocou údajov o etapách cycle time z témy 2.6. Väčšina
tímov, ktoré to merajú prvýkrát, je prekvapená, ako nízke číslo je, a toto
prekvapenie je samo cenné: presúva pozornosť od „pracujte tvrdšie“ k „skráťte
čakanie v radoch“, čo je takmer vždy produktívnejšia páka.

### Stanovte výslovný limit rozpracovanej práce a viditeľne ho vymáhajte

Obmedzte počet položiek, ktoré môže tím či jednotlivec mať naraz aktívne
rozpracované, viditeľne na spoločnej nástenke (klasickou implementáciou je
fyzická alebo digitálna kanban nástenka). Keď sa limit dosiahne, ďalším krokom
tímu je pomôcť dokončiť niečo, čo už beží, nie začať niečo nové. Táto jediná
prax prevzatá zo štíhlej výroby a formalizovaná v kanbane patrí k
najspoľahlivejšie účinným zlepšeniam toku, aké má softvérový tím k
dispozícii, a jej zavedenie nestojí takmer nič.

### Limit WIP berte ako systémové obmedzenie, nie ako individuálnu kvótu

Limit WIP určuje, koľko práce má *systém* (tím, spoločný rad na revíziu,
spoločné prostredie) naraz rozpracovanej, nie koľkých položiek sa môže
dotknúť jeden človek. Uplatňovať limit ako individuálnu výkonnostnú kvótu,
„smieš mať otvorené len dva tickety“, znamená techniku nesprávne použiť a
riskovať presne to individuálne obchádzanie, pred ktorým táto kniha všade
varuje. Limit má chrániť tok celým systémom a jeho vymáhanie má byť tímovou
normou, nie osobným stropom.

### Skúmajte, prečo práca leží nečinne, nie len ako dlho

Keď analýza efektivity toku odhalí dlhé čakacie časy, pýtajte sa konkrétne
prečo: čaká práca preto, že nie je k dispozícii recenzent, že spoločné
testovacie prostredie je obsadené, alebo že závislosť od iného tímu ešte
nedorazila? Každý z týchto prípadov má inú nápravu. Všeobecný pokyn
„skráťte čakanie“ bez tohto konkrétneho skúmania zvyčajne vyvolá všeobecné a
neúčinné reakcie.

### Sledujte, či sa WIP po počiatočnom zlepšení opäť nedvíha

Tímy, ktoré limit WIP úspešne zavedú, často vidia, ako sa časom rozplýva, keď
sa vracia tlak začínať nové iniciatívy, „len tentoraz musíme začať aj túto
naliehavú vec“. Každú výnimku z limitu berte ako zámerné a viditeľné
rozhodnutie s uvedeným dôvodom, nie ako tiché a rutinné obídenie, aby sa
disciplína limitu potichu nevrátila do pôvodného stavu.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadny limit WIP | Pôsobí pružne; žiadne trenie pri začatí novej práce | Prepínanie kontextu a čakanie potichu všetko spomaľujú |
| Limit WIP na úrovni tímu | Merateľne zlepšuje priepustnosť a efektivitu toku | Vyžaduje disciplínu vymáhania, najmä pod tlakom termínov |
| Individuálna kvóta WIP | Jednoducho sa vysloví | Nesprávne používa techniku; riskuje individuálne obchádzanie |
| Prísny a neúprosný limit WIP | Maximálny prínos pre efektivitu toku | Môže pôsobiť rigidne v skutočne naliehavých výnimočných situáciách |

Hlavným napätím je **pružnosť verzus tok**. Začať novú prácu vždy, keď sa zdá
naliehavá, pôsobí pohotovo, ale výskum efektivity toku a WIP sústavne ukazuje,
že táto pružnosť ide na úkor rýchleho dokončenia čohokoľvek, pretože viac
súbežnej práce znamená dlhšie rady a viac prepínania kontextu pre všetko, čo
už beží. Napätie vyriešte tak, že predvoleným nastavením bude limit WIP na
úrovni tímu so zámerným, viditeľným a zriedkavým procesom výnimiek pre
skutočné núdzové stavy, nie buď rigidné pravidlo bez výnimiek, alebo
neobmedzené pružné živelné konanie.

## Otázky na diskusiu s vaším tímom

1. **Aká je naša skutočná efektivita toku nameraná zo skutočných údajov o
   cycle time a prekvapí nás to číslo?** Väčšina tímov to nikdy nevypočítala
   a predpokladá, že je oveľa vyššia, než sa ukáže. Skôr než budete v tejto
   téme diskutovať o čomkoľvek inom, vezmite vzorku nedávnych zmien a pomer
   poctivo vypočítajte.

2. **Koľko rozpracovanej práce máme práve teraz v celom tíme a vedel to
   číslo niekto pred spočítaním?** Vysoký WIP býva neviditeľný, kým sa
   výslovne nezmeria, pretože každý vidí len svoj vlastný výsek. Spočítajte
   všetko rozpracované vrátane práce, ktorej sa dnes nikto aktívne nedotýka.

3. **Keby sme zaviedli limit WIP, čo by sa muselo zmeniť na tom, ako reagujeme
   na novú naliehavú požiadavku?** Táto otázka vynesie na svetlo skutočný
   organizačný návyk, reflexívne začínanie novej práce, ktorý má limit WIP
   prerušiť, a oplatí sa o ňom hovoriť predtým, nie po pokuse limit
   vymáhať.

4. **Keď práca v našej pipeline leží nečinne, aký je konkrétny dôvod a je to
   zakaždým ten istý?** Všeobecný pocit, že „veci niekde čakajú“, je menej
   užitočný než konkrétna opakujúca sa príčina: nedostupný recenzent,
   obsadené spoločné prostredie, závislosť medzi tímami. Pomenujte skutočný
   vzor z nedávnych príkladov.

5. **Zaviedli sme niekedy limit WIP a potom sledovali, ako sa potichu
   rozplýva cez výnimky?** Je to mimoriadne bežné a stojí za poctivú
   diskusiu: aký tlak vyvolal prvú výnimku a stali sa výnimky novou normou bez
   toho, aby o tom niekto výslovne rozhodol.

6. **Mal by sa limit WIP v našom prípade uplatňovať na úrovni jednotlivca,
   tímu alebo spoločného zdroja (napríklad radu na revíziu či testovacieho
   prostredia)?** Rôzne úzke hrdlá si vyžadujú limity na rôznych úrovniach a
   limit na nesprávnej úrovni, individuálne kvóty namiesto stropu spoločného
   radu, môže celú techniku nesprávne použiť.

## Pohľad podľa sektorov

**Startup.** S malým počtom ľudí je WIP často prirodzene nízky jednoducho
preto, že niet dosť inžinierov na súbežné začatie veľkého množstva práce.
Riziko je opačné: zakladateľ alebo vedúci inžinier osobne žongluje s oveľa
viac súbežnými iniciatívami, než si uvedomuje, čo sa oplatí zmerať aj bez
formálnych kanban nástrojov.

**Malá firma.** Jednoduchá viditeľná nástenka, fyzická alebo základný
digitálny nástroj, s výslovným limitom na stĺpec stačí na získanie väčšiny
prínosu bez investície do sofistikovaných nástrojov na metriky toku. Začnite
s veľkorysým limitom a postupne ho sprísňujte, keď si tím na disciplínu
zvykne.

**Podnik.** Vysoký WIP je tu obzvlášť častý a obzvlášť drahý, pretože mnohé
súbežné strategické iniciatívy súťažia o tú istú spoločnú inžiniersku
kapacitu a začatie novej vždy vyzerá ako pokrok pre toho, kto ju sponzoruje.
Zviditeľnite WIP na úrovni portfólia, nie len tímu, aby vedenie videlo cenu
začatia ďalšej iniciatívy pred dokončením súčasných.

**Štát.** Viacročné programy často hromadia obrovský implicitný WIP naprieč
mnohými pracovnými prúdmi, každý samostatne odôvodnený, bez
celoorganizačnej viditeľnosti súčtu. Zavedenie viditeľnosti WIP na úrovni
portfólia, hoci aj neformálne, je často najpresvedčivejším jednotlivým
argumentom za zoradenie práce namiesto behu všetkého paralelne, pretože cena
vysokého WIP pre efektivitu toku sa po zmeraní viditeľne znásobuje.

## Príklady

**Podnik.** Platformový tím firmy finančných služieb žongloval s osemnástimi
súbežnými iniciatívami iba s dvanástimi inžiniermi, pomer WIP ku kapacite,
ktorý nikto nevypočítal, kým sa naň priamo neopýtal nový riaditeľ
inžinierstva. Efektivita toku práce tímu bola nameraná pod 12 %. Tím prijal
výslovný limit WIP jednej aktívnej iniciatívy na dvoch inžinierov a zámerne
pozastavil niekoľko iniciatív s nižšou prioritou namiesto ďalšieho
rozmieňania kapacity. Priepustnosť meraná počtom skutočne dokončených
iniciatív za štvrťrok sa do dvoch štvrťrokov viac než zdvojnásobila, hoci tím
v ktoromkoľvek okamihu viditeľne „robil menej“.

**Štát.** Digitálny transformačný program národnej agentúry pre
infraštruktúru nahromadil v portfóliu vyše štyridsať súbežných pracovných
prúdov, každý s vlastným sponzorom a zdôvodnením, bez jediného pohľadu na
celkovú rozpracovanú prácu. Kontrola efektivity toku na úrovni programu
zistila, že mediánový prúd strávil menej než 15 % uplynutého času aktívnym
vývojom a zvyšok čakaním na spoločné zdroje: malý centrálny tím pre revíziu
architektúry, spoločné testovacie prostredie a schválenie naprieč agentúrami.
Program zaviedol výslovné limity WIP na úrovni portfólia a namiesto behu
všetkých štyridsiatich paralelne ich zoradil, a vlastné sledovanie agentúry
ukázalo merateľne rýchlejšie dokončenie aktívnych prúdov, hoci celkový počet
súbežne bežiacich prudko klesol.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návrat zámerného riadenia efektivity toku a WIP je protiintuitívny, ale dobre
doložený: priepustnosť zvyčajne stúpa, nie klesá, keď organizácia robí menej
naraz, pretože menej prepínania kontextu a kratšie rady znamenajú, že sa
každá jednotlivá práca dokončí rýchlejšie. Príklad z finančných služieb
vyššie, zdvojnásobenie priepustnosti zámerným znížením súbežnej práce, je
bežný vzor, keď organizácie efektivitu toku skutočne zmerajú a konajú na nej
namiesto predpokladu, že viac paralelnej práce vždy znamená viac pokroku.

Celkové náklady zavedenia tejto disciplíny sú najmä organizačné, nie
technické: viditeľná nástenka, dohodnutý limit WIP a disciplína odmietnuť
začatie novej práce pri dosiahnutí limitu. Túto disciplínu je ťažšie udržať
než prijať, preto je odporúčanie „sledujte, či sa WIP opäť nedvíha“ vyššie
rovnako dôležité ako samotné úvodné zavedenie.

## Antivzory a úskalia

- **Predpoklad, že čas dodávania ovláda aktívna námaha, bez merania efektivity
  toku:** zvyčajne nesprávny a nasmeruje zlepšovanie na nesprávnu páku.
- **Uplatňovanie limitu WIP ako individuálnej kvóty namiesto systémového
  obmedzenia:** techniku používa nesprávne a riskuje individuálne
  obchádzanie.
- **Reflexívne začínanie novej práce, lebo sa zdá ako pokrok:** základný
  návyk, ktorý majú efektivita toku a limity WIP prerušiť.
- **Nechať výnimky z limitu WIP stať sa rutinnými a neviditeľnými:**
  disciplína sa vráti do pôvodného stavu bez toho, aby o tom niekto zámerne
  rozhodol.
- **Meranie WIP len na úrovni tímu a prehliadanie preťaženia na úrovni
  portfólia:** časté vo veľkých organizáciách s mnohými súbežnými
  strategickými iniciatívami.
- **Považovanie nízkej efektivity toku za znak zlého tímu:** je typická pre
  väčšinu pipeline dodávania a je východiskom skúmania, nie verdiktom.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Rozpracovaná práca sa nesleduje; tímy začínajú novú
  prácu reflexívne bez viditeľnosti celkového súbežného zaťaženia.
- **Úroveň 2, Rozvoj:** Niektoré tímy používajú neformálnu nástenku, ale
  limity WIP sa nevymáhajú dôsledne a efektivita toku sa nikdy nepočíta.
- **Úroveň 3, Štandardizácia:** Tímy majú výslovné a viditeľné limity WIP na
  úrovni systému a efektivita toku sa pravidelne meria zo skutočných údajov o
  cycle time.
- **Úroveň 4, Riadenie:** Výnimky z limitu WIP sa sledujú ako zámerné a
  viditeľné rozhodnutia; efektivita toku sa monitoruje na postupné
  rozplývanie a pri poklese preveruje.
- **Úroveň 5, Orchestrácia:** WIP je viditeľný a riadený na úrovni portfólia,
  nie len tímu, a organizácia vie ukázať konkrétne zlepšenia priepustnosti
  vyplývajúce zo zámerného zníženia súbežnej práce.

## Námety na diskusiu

1. Aká je naša skutočná efektivita toku vypočítaná poctivo zo skutočných údajov?
2. Koľko rozpracovanej práce máme dnes, ktorú pred touto diskusiou nikto nespočítal?
3. Čomu by sme museli povedať nie, aby sme vymohli skutočný limit WIP?
4. Aký je najčastejší dôvod, prečo práca v našej pipeline leží nečinne?
5. Kde v našej organizácii je WIP na úrovni portfólia neviditeľný a pravdepodobne privysoký?

## Hlavné poznatky

- **Efektivita toku**, pomer aktívneho času k celkovému, je v skutočných
  pipeline dodávania zvyčajne pod 25 %; prevláda čakanie, nie námaha.
- **Obmedzenie rozpracovanej práce priepustnosť zvyčajne zvyšuje**, nie
  znižuje, lebo obmedzuje prepínanie kontextu a skracuje rady.
- **Limit WIP uplatňujte ako systémové obmedzenie**, nikdy ako individuálnu
  kvótu.
- Skúmajte **konkrétny dôvod**, prečo práca leží nečinne, namiesto
  všeobecného pokynu „skráťte čakanie“.
- Sledujte, či sa limity WIP **nerozplývajú cez rutinné výnimky**; každú
  výnimku berte ako zámerné a viditeľné rozhodnutie.
- Téma 2.4 nazýva túto veličinu **zaťaženie toku** a téma 2.7 formalizuje
  vzťah ako Littlov zákon: rozpracovaná práca sa rovná rýchlosti príchodu krát
  cycle time pre každý stabilný rad.

## Odkazy a ďalšie čítanie

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (teória radov, veľkosť dávky a limity WIP vo vývoji produktov).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, by
  David J. Anderson (základný text o limitoch WIP a toku pre softvérové
  tímy).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti
  (meranie efektivity toku a prognózovanie založené na toku).
- *The Goal*, by Eliyahu M. Goldratt (teória obmedzení a protiintuitívny vzťah
  medzi lokálnou zaneprázdnenosťou a priepustnosťou systému).
