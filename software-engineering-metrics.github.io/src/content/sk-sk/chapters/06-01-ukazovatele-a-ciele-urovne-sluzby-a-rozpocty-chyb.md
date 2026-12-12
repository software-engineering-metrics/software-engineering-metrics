# 6.1 Ukazovatele a ciele úrovne služby a rozpočty chýb

## Prehľad a motivácia

**[Inžinierstvo spoľahlivosti systémov](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**,
disciplína, ktorú priekopnícky zaviedol Google a zdokumentovala kniha *Site
Reliability Engineering*, priniesla slovník, na ktorom táto téma priamo stavia:
**ukazovateľ úrovne služby (SLI)** je priamo meraný signál zdravia služby,
latencia požiadaviek, miera chýb, dostupnosť. **Cieľ úrovne služby (SLO)** je
cieľový rozsah tohto ukazovateľa, napríklad 99,9 % požiadaviek uspeje do 200
milisekúnd. A **rozpočet chýb** je povolený deficit, 0,1 % požiadaviek, ktoré
smú zlyhať, braný nie ako chyba na odstránenie, ale ako spotrebovateľný zdroj,
ktorý sa dá zámerne použiť na prijatie rizika: dodať riskantnú zmenu, spustiť
experiment alebo jednoducho prijať, že dokonalá spoľahlivosť nie je
dosiahnuteľná ani, za určitým bodom, nestojí za svoju cenu.

Táto posledná myšlienka, rozpočet chýb ako spotrebovateľný zdroj namiesto
čísla, ktoré treba minimalizovať k nule, je najdôležitejším konceptom tejto
témy a azda celej tejto časti. Rieši napätie, ktoré trápi mnohé organizácie:
inžinierstvo chce dodávať funkcie a prijímať rozumné riziká; prevádzka chce
maximálnu stabilitu. Bez spoločného vyčísleného rozpočtu chýb sa to mení na
nekonečné politicky nabité vyjednávanie. S ním sa to mení na jednoduché
objektívne pravidlo: kým rozpočet zostáva, míňajte voľne; keď sa vyčerpá,
automaticky spomaľte a uprednostnite prácu na stabilite. Filozofický spor sa
tak mení na aritmetický.

Pre veľké tímy sú SLO a rozpočty chýb tým, čo robí spoľahlivosť merateľnou a
vyjednateľnou namiesto nedosiahnuteľného nevysloveného absolútna, ktoré každý
tím potichu nespĺňa a má pritom z toho nejasný pocit viny. Podniky používajú
SLO na stanovenie jasných zmluvných očakávaní medzi tímami a so zákazníkmi;
štátne organizácie prevádzkujúce kritickú verejnú infraštruktúru ich používajú
na stanovenie obhájiteľných verejne zdôvodniteľných cieľov spoľahlivosti
namiesto nemožného štandardu dokonalosti, ktorý žiadny skutočný systém
neudrží.

## Kľúčové zásady

- **100 % spoľahlivosť je nesprávnym cieľom takmer pre každý systém.** Obvykle
  je nedosiahnuteľná a jej naháňanie za určitým bodom aktívne obetuje rýchlosť
  bez zmysluplného prínosu pre používateľa.
- **SLO by mal odrážať to, čo používatelia skutočne vnímajú a na čom im
  záleží,** nie ľubovoľné okrúhle číslo zvolené, lebo znie upokojivo.
- **Rozpočet chýb mení spoľahlivosť na spotrebovateľný zdroj** a dáva
  inžinierstvu aj prevádzke spoločné objektívne pravidlo, kedy dodávať rýchlo a
  kedy spomaliť.
- **SLI treba merať zo skutočnej skúsenosti používateľa** všade, kde sa dá, nie
  len zo sebahodnotenia zdravia vnútorného systému.
- **Vyčerpanie rozpočtu chýb spúšťa vopred určenú dohodnutú reakciu,** nie
  zakaždým náhodnú hádku.

## Odporúčania

### Vyberte SLI odrážajúce skutočnú skúsenosť používateľa

Vyberte ukazovatele merané čo najbližšie k skutočnej skúsenosti používateľa:
úspešnosť a latenciu požiadaviek meranú na okraji či vyvažovači záťaže, nie len
vnútorné kontroly zdravia služby, ktoré môžu hlásiť „zdravá“, kým používatelia
zažívajú skutočné problémy. SLI meriaci niečo, čo používateľ v skutočnosti nikdy
nevníma, vnútorná súčasť technicky beží, hoci celá požiadavka stále zlyháva,
meria nesprávnu vec, nech sa inštrumentuje akokoľvek ľahko.

### Cieľ SLO stanovte podľa skutočných potrieb používateľov, nie podľa ľubovoľného okrúhleho čísla

Odolajte reflexu nastaviť cieľ ako „99,99 % dostupnosť“ len preto, že znie
pôsobivo prísne. Namiesto toho zistite, akú úroveň spoľahlivosti používatelia
naozaj vnímajú a na čom im záleží, na základe historických údajov o
incidentoch, výskumu používateľov a preukázanej ceny každého ďalšieho
prírastku spoľahlivosti, pretože posun z 99,9 % na 99,99 % často stojí oveľa
viac inžinierskeho úsilia než posun z 99 % na 99,9 % a prináša klesajúci a
nakoniec zanedbateľný používateľsky vnímateľný prínos.

### Rozpočet chýb berte ako spotrebovateľný zdroj s vopred určenou reakciou na vyčerpanie

Rozpočet chýb vypočítajte priamo zo SLO (cieľ 99,9 % dostupnosti za 30 dní
povoľuje približne 43 minút povoleného výpadku) a priebežne sledujte míňanie
voči nemu. Vopred a ešte pred akýmkoľvek konkrétnym incidentom sa dohodnite, čo
sa stane, keď sa rozpočet vyčerpá: bežná účinná politika je, že práca na
funkciách sa pozastaví a priorita tímu sa automaticky presunie na prácu na
spoľahlivosti, kým sa rozpočet neobnoví. Toto vopred určené pravidlo odstraňuje
potrebu znovu preberať kompromis pod tlakom pri každom jednotlivom incidente.

### Rozpočet chýb používajte na zámerné informované rozhodnutia o riziku

Zdravý nevyčerpaný rozpočet chýb nie je niečo na hromadenie; je povolením
prijímať rozumné riziká, dodať zmenu so zvýšeným, ale prijateľným rizikom,
spustiť experiment chaos engineeringu (priamo sa tomu venuje téma o chaos
engineeringu v sesterskej knihe `software-engineering-guide`) alebo prijať
riskantnejšiu zmenu architektúry, pretože rozpočet existuje práve na to, aby sa
zámerne míňal, nie uchovával nedotknutý. Rozpočet chýb, ktorý sa nikdy
neminie, naznačuje buď priveľmi opatrný tím, alebo SLO nastavený priveľmi voľne
vzhľadom na skutočne dosiahnutú spoľahlivosť; oboje stojí za preskúmanie.

### SLO pravidelne preverujte a upravujte na základe dôkazov, nie zotrvačnosti

SLO nastavený pred rokmi už nemusí zodpovedať súčasným očakávaniam
používateľov, architektúre systému či obchodným prioritám. SLO preverujte v
pravidelnom rytme: historicky dosiahnutú spoľahlivosť, spätnú väzbu
používateľov a to, či cieľ stále predstavuje zmysluplný bod kompromisu, nie buď
ľahko splnený cieľ, ktorý by sa dal sprísniť a tým umožniť inde väčšiu
rýchlosť, alebo nereálny, na ktorého splnenie tím fakticky rezignoval.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadne formálne SLO (implicitne „tak spoľahlivé, ako sa dá“) | Žiadna réžia na zavedenie | Nekonečné nepodložené vyjednávanie rýchlosti a stability; žiadne spoločné pravidlo |
| Ambiciózne veľmi vysoké SLO (99,99 %+) | Signalizuje vážnosť k spoľahlivosti | Často zbytočné náklady; klesajúce výnosy za tým, čo používatelia naozaj vnímajú |
| SLO založené na dôkazoch a skúsenosti používateľa | Odráža skutočnú hodnotu; obhájiteľné a dosiahnuteľné | Vyžaduje skutočné údaje a analýzu na správne nastavenie |
| Rozpočet chýb s vopred určenou reakciou na vyčerpanie | Odstraňuje náhodné vyjednávanie; objektívne rýchle rozhodovanie | Vyžaduje podporu organizácie a disciplínu vopred určené pravidlo naozaj dodržať |

Hlavným napätím je **ambícia verzus dosiahnuteľnosť**. Vysoké ambiciózne SLO
pôsobí ako signál vážnosti ku kvalite, ale naháňanie spoľahlivosti nad rámec
toho, čo používatelia naozaj vnímajú, obetuje skutočnú rýchlosť bez skutočného
prínosu a nereálny cieľ, ktorý tím nikdy nesplní, učí všetkých prestať SLO brať
vážne. Napätie vyriešte ukotvením SLO v skutočných dôkazoch, čo používatelia
vnímajú, čo systém historicky dosiahol, čo stojí každý ďalší prírastok, nie v
ambícii či túžbe vyzerať prísne na scorecarde.

## Otázky na diskusiu s vaším tímom

1. **Je naše súčasné SLO ukotvené v dôkazoch o tom, čo používatelia naozaj
   vnímajú, alebo bolo nastavené ambiciózne, lebo vysoké číslo pôsobilo
   primerane vážne?** Ak viete, vystopujte pôvod súčasného cieľa a poctivo
   posúďte, či odráža skutočný výskum používateľov, alebo len inžiniersku
   intuíciu.

2. **Máme vopred určenú dohodnutú reakciu na vyčerpanie rozpočtu chýb, alebo
   sa kompromis preberá zakaždým znova?** Ak je poctivá odpoveď to druhé, túto
   medzeru sa oplatí zaplniť skôr, než ďalší incident vynúti hádku pod tlakom.

3. **Míňa sa náš rozpočet chýb niekedy naozaj zámerne, na vypočítané riziko či
   experiment, alebo sa spotrebúva len náhodne cez incidenty?** Rozpočet, ktorý
   sa nikdy nemíňa zámerne, môže naznačovať priveľmi opatrný tím, ktorému
   unikajú legitímne príležitosti, kvôli ktorým rozpočet existuje.

4. **Meriame SLI zo skutočnej skúsenosti používateľa, alebo zo zdravia
   vnútorného systému, ktoré nemusí odrážať, čo používatelia skutočne
   zažívajú?** Overte súčasnú inštrumentáciu voči tomuto konkrétnemu
   rozlíšeniu; je to bežná medzera aj v inak zrelých programoch spoľahlivosti.

5. **Kedy sme naposledy preverili SLO voči súčasným dôkazom a zmenilo sa niečo,
   očakávania používateľov, architektúra, obchodné priority, čo by zdôvodnilo
   úpravu?** Ak si nedávne preverenie nevybavíte, už sama táto absencia stojí
   za diskusiu.

6. **Čo by nás stálo, v inžinierskom úsilí, posunúť súčasné SLO o jednu ďalšiu
   „deviatku“ spoľahlivosti a bola by tá cena opodstatnená nejakým skutočným
   prínosom pre používateľa?** Toto konkrétne zarámovanie nákladov a prínosov
   pomáha ukotviť napätie ambície a dosiahnuteľnosti v skutočných číslach
   namiesto abstraktnej preferencie.

## Pohľad podľa sektorov

**Startup.** Formálne SLO sú veľmi skoro často zbytočné, keď tím dokáže na
problémy spoľahlivosti reagovať priamo a neformálne. Aspoň hrubé neformálne SLO
zaveďte, keď máte skutočných platiacich zákazníkov závislých od dostupnosti,
pretože disciplína výslovného cieľa, hoci voľne sledovaného, pomáha
prioritizovať prácu na spoľahlivosti voči tlaku na funkcie skôr, než si na to
väčšina mladých firiem spomenie.

**Malá firma.** Väčšina moderných platforiem hostingu a observability vykazuje
základné údaje o dostupnosti a latencii s minimálnym nastavením; použite ich na
jednoduché dosiahnuteľné SLO namiesto ambiciózneho, ktoré s obmedzenou
prevádzkovou kapacitou realisticky nedokážete sledovať ani naň reagovať.

**Podnik.** SLO v tomto rozsahu často tvoria základ zmluvných dohôd o úrovni
služieb so skutočnými finančnými následkami, preto sú stanovovanie cieľov na
základe dôkazov a disciplinované riadenie rozpočtu chýb obzvlášť dôležité.
Investujte do SLI skutočne ukotvených v skúsenosti používateľa namiesto
pohodlných vnútorných kontrol zdravia a politiku reakcie na vyčerpanie zaveďte
formálne s podporou vedenia skôr, než ju budete potrebovať pod tlakom.

**Štát.** Ciele spoľahlivosti verejnej kritickej infraštruktúry niekedy nesú
právnu či regulačnú váhu a nereálny nesplnený cieľ odhalený pri audite alebo
verejnom incidente výrazne poškodí dôveryhodnosť inštitúcie. Ciele stanovte na
základe skutočnej zdokumentovanej potreby používateľov a misie a o zámernom
kompromise, ktorý rozpočet chýb predstavuje, buďte verejne transparentní
namiesto naznačovania nedosiahnuteľného štandardu dokonalosti.

## Príklady

**Podnik.** Firma cloudového úložiska roky cielila na „maximálnu dostupnosť“
bez formálneho SLO, čo viedlo k chronickému neriešenému napätiu medzi
produktovým tímom (chcel rýchlo dodávať funkcie) a tímom infraštruktúry (chcel
maximálnu opatrnosť), prejednávanému nanovo na každom plánovacom stretnutí
vydaní. Prijatie formálneho SLO dostupnosti 99,95 % s výslovným rozpočtom chýb
a vopred určenou politikou, práca na funkciách sa pri vyčerpaní rozpočtu
automaticky pozastaví, opakované vyjednávanie úplne vyriešilo: oba tímy videli
to isté číslo a zhodli sa na tom istom pravidle a firma hlásila merateľný
nárast dodaných funkcií v obdobiach zdravého rozpočtu popri merateľnom a
zámernom spomalení počas dvoch období v nasledujúcom roku, keď bol rozpočet
naozaj vyčerpaný, presne ako politika zamýšľala.

**Štát.** Verejný systém výstrah národnej meteorologickej služby roky fungoval
pod neformálnym očakávaním „vždy dostupný“ bez zdokumentovaného cieľa a s
výrazným neriešeným prevádzkovým stresom pohotovostného tímu, ktorý sa snažil
splniť nevyslovený a fakticky nemožný štandard. Novoprijaté formálne SLO,
dostupnosť 99,9 % s jasne oznámeným verejným vysvetlením rozpočtu chýb, dalo
prevádzkovému tímu výslovné obhájiteľné povolenie plánovať okná údržby v rámci
rozpočtu, čo predchádzajúce nevyslovené očakávanie „vždy dostupný“ politicky
sťažovalo, aj keď to bolo pre dlhodobé zdravie systému naozaj potrebné.
Verejná komunikácia, ktorá koncept rozpočtu chýb vysvetlila priamo, namiesto
jeho skrývania, bola prijatá priaznivo ako znak poctivej a zrelej prevádzkovej
praxe, nie ako oslabenie záväzku ku kvalite služby.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom formálneho prijatia SLO a rozpočtov chýb je vyriešenie inak
nekonečného a politicky nákladného vyjednávania medzi rýchlosťou a stabilitou
jedným spoločným objektívnym pravidlom. Príklad cloudového úložiska vyššie to
ukazuje konkrétne: roky opakovaného neriešeného napätia medzi dvoma tímami
vyriešil jediný formálny cieľ a vopred určená politika a uvoľnil značnú
organizačnú energiu, ktorá predtým šla na opakované preberanie toho istého
kompromisu.

Celkové náklady vlastníctva zahŕňajú analytické úsilie na správne nastavenie
cieľa založeného na dôkazoch a disciplínu dodržať vopred určenú reakciu na
vyčerpanie aj pod tlakom dodať napriek tomu nejakú mimoriadne žiadanú funkciu.
Táto cena disciplíny je skutočná, ale je oveľa nižšia než priebežná cena
neriešeného chronického vyjednávania, ktoré neobmedzene spotrebúva organizačnú
energiu v každom plánovacom cykle.

## Antivzory a úskalia

- **Nastavenie ambiciózneho SLO bez dôkazov:** vytvára nereálny cieľ, ktorý tím
  prestane brať vážne, alebo zbytočne drahý, ktorý naháňa prínos, ktorý
  používatelia nevnímajú.
- **Žiadna vopred určená reakcia na vyčerpanie rozpočtu chýb:** vynucuje tú
  istú ťažkú hádku o kompromise pod tlakom zakaždým znova.
- **Meranie SLI zo zdravia vnútorného systému namiesto skutočnej skúsenosti
  používateľa:** môže hlásiť „zdravé“, kým používatelia majú skutočné
  problémy.
- **Nikdy zdravý rozpočet chýb zámerne neminúť:** môže naznačovať prílišnú
  opatrnosť a premárnenú legitímnu príležitosť.
- **Cieľ nastaviť raz a nikdy sa k nemu nevrátiť:** SLO môže zastarať, keď sa
  menia očakávania používateľov, architektúra a priority.
- **Brať politiku rozpočtu chýb ako voliteľnú pod tlakom:** vopred určené
  pravidlo, ktoré sa prebíja, kedykoľvek je nepohodlné, neposkytuje skutočnú
  rozhodovaciu hodnotu.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Ciele spoľahlivosti sú implicitné alebo ambiciózne
  bez formálneho SLO, SLI či rozpočtu chýb.
- **Úroveň 2, Rozvoj:** Niektoré služby majú neformálne SLO, ale SLI nemusia
  odrážať skutočnú skúsenosť používateľa a chýba vopred určená politika
  vyčerpania.
- **Úroveň 3, Štandardizácia:** SLO založené na dôkazoch so skutočnými SLI
  skúsenosti používateľa a vopred určenou politikou vyčerpania rozpočtu chýb sú
  dôsledne zavedené pre kritické služby.
- **Úroveň 4, Riadenie:** Rozpočty chýb sa aktívne a zámerne míňajú na
  vypočítané riskovanie a SLO sa preverujú a upravujú v pravidelnom rytme
  založenom na dôkazoch.
- **Úroveň 5, Orchestrácia:** SLO a rozpočty chýb sú v celej organizácii
  integrované ako spoločný objektívny mechanizmus vyvažovania rýchlosti a
  stability a organizácia vie ukázať konkrétne rozhodnutia, ktoré rámec umožnil
  a ktoré by nepodložené vyjednávanie tak účinne nevyriešilo.

## Námety na diskusiu

1. Je naše súčasné SLO ukotvené v dôkazoch, alebo v ambícii?
2. Máme vopred určenú reakciu na vyčerpanie rozpočtu chýb, ktorú by sme pod tlakom naozaj dodržali?
3. Kedy sme naposledy zámerne minuli zdravý rozpočet chýb na vypočítané riziko?
4. Merajú naše SLI skutočnú skúsenosť používateľa, alebo pohodlné vnútorné kontroly zdravia?
5. Čo by nás stálo zvýšiť SLO o jednu ďalšiu „deviatku“ a bola by tá cena opodstatnená?

## Hlavné poznatky

- **Ukazovateľ úrovne služby (SLI)** meria skutočnú skúsenosť používateľa;
  **cieľ úrovne služby (SLO)** je jeho cieľ založený na dôkazoch; **rozpočet
  chýb** je zámerne spotrebovateľný povolený deficit.
- **100 % spoľahlivosť býva nesprávnym cieľom**; SLO ukotvite v tom, čo
  používatelia skutočne vnímajú a čo naozaj stojí každý ďalší prírastok.
- Rozpočet chýb berte ako **spotrebovateľný zdroj s vopred určenou reakciou na
  vyčerpanie**, čím odpadne potreba zakaždým pod tlakom znovu preberať rýchlosť
  verzus stabilitu.
- SLI merajte zo **skutočnej skúsenosti používateľa**, nie len z pohodlných
  vnútorných kontrol zdravia.
- **SLO pravidelne preverujte a upravujte** na základe dôkazov, pretože
  zastaraný cieľ stráca užitočnosť, keď sa systém a jeho používatelia menia.

## Odkazy a ďalšie čítanie

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (základný text definujúci SLI, SLO a rozpočty chýb).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktické
  usmernenie na zavádzanie SLO a rozpočtov chýb).
- *Implementing Service Level Objectives*, by Alex Hidalgo (komplexná
  príručka pre praktikov na navrhovanie a zavádzanie SLO).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (vzťah medzi praxou spoľahlivosti a výkonom
  dodávania).
