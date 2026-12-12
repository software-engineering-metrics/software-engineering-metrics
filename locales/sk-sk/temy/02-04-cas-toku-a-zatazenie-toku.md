# 2.4 Čas toku a zaťaženie toku

## Prehľad a motivácia

**Čas toku** je celkový uplynutý čas od vstupu položky toku (téma 2.2) do
hodnotového toku po jej dodanie a meria schopnosť reagovať naprieč celou
cestou od identifikácie obchodnej potreby po zákazníka, ktorý dostane
hodnotu. **Zaťaženie toku** je celkový počet položiek toku, ktoré sú v
ktoromkoľvek okamihu aktívne alebo čakajú v hodnotovom toku; tak rámec Flow
Framework nazýva to, čo téma 2.5 označuje ako rozpracovanú prácu. Spolu sú to
dve metriky rámca, ktoré sa najpriamejšie viažu na matematiku radov, pretože
zaťaženie toku s časom toku nielen koreluje, ale ho matematicky určuje.

Tým vzťahom je **[Littlov zákon](https://en.wikipedia.org/wiki/Little%27s_law)**,
dôkaz z teórie radov (téma 2.7 ho rozoberá podrobne), ktorý hovorí, že
priemerný počet položiek v stabilnom systéme sa rovná priemernej rýchlosti
príchodu vynásobenej priemerným časom, ktorý každá položka v systéme strávi.
Tu to znamená: zaťaženie toku sa rovná rýchlosti príchodu krát čas toku. Je
to najužitočnejší jednotlivý fakt tejto témy, pretože mení argument, ktorý bol
predtým kvalitatívny, „sme preťažení, veci trvajú pridlho“, na
preukázateľný a kvantitatívny, ktorý lídrovi biznisu nie je ľahké odbiť: ak
zaťaženie toku stále rastie a rýchlosť príchodu ostáva rovnaká, čas toku
matematicky musí rásť tiež, nie len pravdepodobne.

Pre veľké tímy je to často najpresvedčivejšie číslo celého rámca. Líder
biznisu, ktorý sa bráni myšlienke odmietnuť novú prácu, lebo každá
požiadavka sa zdá sama o sebe odôvodnená, často prijme, že preťaženie
hodnotového toku preukázateľne spomaľuje každú položku, ktorá v ňom už je,
keď sa zaťaženie toku sleduje a jeho vzťah k času toku sa ukáže priamo a nie
sa len abstraktne tvrdí. Podniky s mnohými súbežnými strategickými
iniciatívami aj štátne programy s desiatkami paralelných pracovných prúdov sa
opierajú o tento dôkaz, nie len o intuíciu za ním, keď zdôvodňujú, prečo
nezačať viac práce naraz.

## Kľúčové zásady

- **Zaťaženie toku matematicky určuje čas toku cez Littlov zákon.** Nie je to
  korelácia; je to dôkaz platný pre každý stabilný hodnotový tok.
- **Čas toku pokrýva celý hodnotový tok, nie len inžinierstvo.** Začína sa v
  okamihu identifikácie obchodnej potreby, nie keď inžinierstvo prácu
  prevezme, a cycle time z témy 2.6 ho potom ďalej rozkladá.
- **Rastúce zaťaženie toku je najskorším varovaním rastúceho času toku.**
  Keďže vzťah je preukázateľný, zaťaženie možno sledovať ako predbiehajúci
  ukazovateľ, nie ho objaviť až po zhoršení času toku.
- **Vstupný bod hodnotového toku musí byť pevný a zdokumentovaný.** To, kde
  sa hodiny času toku spustia, je definičná voľba vystavená rovnakému riziku
  obchádzania ako každá iná hranica metriky v tejto knihe.
- **Líder biznisu môže konať priamo na zaťažení toku.** Na rozdiel od času
  toku, ktorý je zaostávajúcim meraním, je zaťaženie pákou: odmietnuť začatie
  novej práce je krok dostupný už dnes.

## Odporúčania

### Skôr než meriate čas toku, upevnite a zdokumentujte vstupný bod hodnotového toku

Výslovne rozhodnite, či sa čas toku začína, keď sa obchodná potreba prvýkrát
identifikuje, keď sa formálne schváli alebo keď inžinierstvo začne pracovať, a
toto rozhodnutie zdokumentujte tak, ako téma 1.4 odporúča pre každú chartu
metrík. Toto jediné rozhodnutie určuje, či čas toku meria skutočnú odozvu od
začiatku do konca, alebo len jej užší výsek, ktorý ovláda inžinierstvo, a
neoznámená neskoršia zmena definície je hlavným rizikom obchádzania tejto
témy.

### Zaťaženie toku sledujte priebežne, nie periodicky

Keďže zaťaženie toku je podľa Littlovho zákona predbiehajúcim ukazovateľom
budúceho času toku, sledujte ho ako živé, priebežne aktualizované číslo, nie
ako periodickú snímku. Zaťaženie, ktoré v čase kontroly už týždne stúpalo, po
rovnaký čas potichu predlžovalo čas toku neviditeľne, kým metrika dobehla.

### Pri argumentovaní za limit WIP či zvýšenie kapacity používajte Littlov zákon výslovne

Keď obhajujete menej súbežnej práce alebo viac kapacity, predložte samotnú
rovnicu, nie len odporúčanie: zaťaženie toku sa rovná rýchlosti príchodu krát
čas toku, takže ak je rýchlosť príchodu približne pevná, zníženie zaťaženia
matematicky zaručuje skrátenie času toku. Je to voči skeptickému
zainteresovanému podstatne silnejší argument než nevyčíslené tvrdenie, že
„sme príliš zaneprázdnení“, pretože sa dá dokázať, nie len tvrdiť.

### Skôr než navrhnete nápravu, oddeľte čas toku od príčin zaťaženia

Keď je zaťaženie toku vysoké, preskúmajte, ktorý typ položky toku (téma 2.2)
ho skutočne spôsobuje: priveľa súbežne začatých funkcií, backlog
neriešených chýb alebo práca na rizikách uviaznutá v čakaní na spoločné
schválenie. Každá príčina znamená inú nápravu a brať „zaťaženie je vysoké“
ako jediný nerozlíšený problém zvyčajne vedie k všeobecnej a neúčinnej
reakcii.

### Porovnajte čas toku s cycle time, aby ste určili, kde zdržanie skutočne vzniká

Keďže čas toku pokrýva celý hodnotový tok a cycle time (téma 2.6) len jeho
inžiniersku časť, porovnajte ich priamo. Veľká medzera medzi nimi znamená,
že väčšina zdržania nastáva skôr, než inžinierstvo prácu vôbec uvidí, v
schvaľovacích radoch, backlogoch prioritizácie alebo v odovzdaniach medzi
tímami, čo ukazuje na úplne inú nápravu než medzera sústredená vnútri samého
inžinierstva.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Meranie času toku len od prevzatia inžinierstvom | Jednoduché, zodpovedá existujúcej inštrumentácii cycle time | Prehliadne zdržanie pred inžinierstvom, podhodnocuje skutočnú odozvu |
| Meranie času toku od skutočnej identifikácie obchodnej potreby | Zachytáva skutočnú odozvu od začiatku do konca | Vyžaduje inštrumentáciu etáp mimo priamej kontroly inžinierstva |
| Periodické snímky zaťaženia toku | Lacné na občasný výpočet | Stráca hodnotu predbiehajúceho ukazovateľa; rastúce zaťaženie ostáva pridlho nepovšimnuté |
| Priebežné sledovanie zaťaženia toku | Živý a použiteľný predbiehajúci ukazovateľ | Vyžaduje priebežnú integráciu nástrojov, nie len občasný výkaz |

Hlavným napätím je **rozsah verzus dosah inštrumentácie**. Meranie času toku
len od prevzatia inžinierstvom je oveľa ľahšie inštrumentovať, pretože
využíva údaje o cycle time, ktoré téma 2.6 už zbiera, ale potichu
podhodnocuje skutočnú odozvu, pretože ignoruje všetko, čo sa deje pred tým,
než inžinierstvo prácu uvidí. Napätie vyriešte tak, že začnete s užším
meraním v rozsahu inžinierstva, ak je to všetko, čo dnes dokážete
inštrumentovať, ale posun začiatku merania proti prúdu, k identifikácii
obchodnej potreby a určovaniu priorít, berte ako blízku prioritu, nie ako
trvalé obmedzenie.

## Otázky na diskusiu s vaším tímom

1. **Kde sa dnes skutočne spúšťajú hodiny času toku a zhodujú sa všetci v
   organizácii, že je to správny východiskový bod?** Nesúlad medzi tým, kde
   sa hodiny podľa zainteresovaných spúšťajú, a kde sa spúšťajú naozaj, je
   častým a tichým zdrojom nedôvery v metriku. Overte, že zdokumentovaná
   definícia zodpovedá spoločnému chápaniu.

2. **Overili sme niekedy, či naše namerané zaťaženie toku, rýchlosť príchodu a
   čas toku skutočne spĺňajú Littlov zákon?** Ak sa približne nerovnajú,
   jedno z troch čísel sa meria nedôsledne. Prejdite skutočné čísla spolu
   namiesto predpokladu, že kontrola by prešla.

3. **Sleduje sa zaťaženie toku priebežne, alebo by ustálený nárast ostal
   týždne nepovšimnutý, kým by ho niekto skontroloval?** Predbiehajúci
   ukazovateľ vás chráni, len ak ho niekto takmer v reálnom čase naozaj
   sleduje, nie ak sa len prehodnotí v štvrťročnej správe.

4. **Keď zaťaženie toku rastie, vieme povedať, ktorý typ položky ho skutočne
   spôsobuje, alebo sa číta ako jedno nerozlíšené číslo?** Všeobecná diagnóza
   „sme preťažení“ vedie k všeobecnej, často neúčinnej reakcii. Overte, či
   vaša súčasná inštrumentácia dokáže nárast priradiť ku konkrétnej príčine.

5. **Aká veľká je medzera medzi naším časom toku a cycle time a naznačuje, že
   väčšina zdržania vzniká pred tým, než prácu uvidí inžinierstvo, alebo po
   ňom?** Toto porovnanie často odhalí, že najväčšia príležitosť na zlepšenie
   leží úplne mimo kontroly samotného inžinierstva.

6. **Zúžil niekedy niekto potichu náš začiatok času toku, aby číslo vyzeralo
   lepšie, bez toho, aby zmenu zdokumentoval alebo oznámil?** Je to hlavné
   riziko obchádzania tejto témy vyslovené priamo. Poctivo sa opýtajte, či sa
   vaša definícia niekedy takto posunula.

## Pohľad podľa sektorov

**Startup.** Zaťaženie toku je zvyčajne nízke jednoducho preto, že niet dosť
ľudí na súbežné začatie veľkého množstva práce, ale ten istý matematický
vzťah platí v okamihu, keď sa zakladateľ či vedúci inžinier stane osobným
úzkym hrdlom mnohých súbežných iniciatív. Sledujte zaťaženie toku neformálne
aj bez vyhradených nástrojov, pretože Littlov zákon platí v každom rozsahu.

**Malá firma.** Jednoduchý spoločný zoznam všetkého, čo je práve aktívne,
zvyčajne stačí na výpočet zaťaženia toku bez vyhradeného softvéru na
riadenie hodnotového toku. Užitočným návykom je kontrolovať ho dosť často,
aby sa rastúce číslo zachytilo včas, nie až keď sa čas toku už viditeľne
zhoršil.

**Podnik.** Tu si Littlov zákon zarobí na svoje miesto ako argument, nielen
metrika: veľká organizácia s desiatkami súbežných strategických iniciatív
môže preukázateľný vzťah medzi zaťažením a časom toku použiť na dôkazmi
podložený argument za zoradenie práce za sebou, čo čisto kvalitatívne „sme
príliš zaneprázdnení“ voči odhodlanému tlaku zainteresovaných dosahuje
zriedka.

**Štát.** Viacročné programy bežne hromadia veľké implicitné zaťaženie
naprieč mnohými pracovnými prúdmi, každý sám odôvodnený, bez
celoorganizačnej viditeľnosti súčtu. Predloženie Littlovho zákona priamo, s
ukázaním, že rast času toku programu sa matematicky vysvetľuje jeho vlastným
rastúcim zaťažením, je často najjasnejším a najpresvedčivejším dôkazom, ktorý
máte na zoradenie prúdov za sebou namiesto ich nekonečného paralelného
behu.

## Príklady

**Podnik.** Platformová organizácia mediálnej technologickej firmy súbežne
viedla dvadsaťdva strategických iniciatív s kapacitou reálnou približne pre
dvanásť, čo nikto nevyčíslil, kým nový viceprezident pre inžinierstvo priamo
nepožiadal o zaťaženie toku. Čas toku mediánovej iniciatívy za predošlý rok
narástol o 40 %, a tento trend vedenie pripisovalo tomu, že „práca je
ťažšia“. Predloženie Littlovho zákona spolu so skutočnými číslami zaťaženia a
rýchlosti príchodu ukázalo, že nárast úplne vysvetľuje samotné rastúce
zaťaženie a na jeho vysvetlenie netreba nijakú zmenu náročnosti práce.
Organizácia zoradila iniciatívy tak, aby klesla na udržateľné zaťaženie, a
mediánový čas toku do dvoch štvrťrokov klesol takmer o tretinu.

**Štát.** Modernizačný program federálnej agentúry pre správu grantov
nahromadil zaťaženie toku naprieč desiatkami paralelných prúdov bez jediného
sledovaného súčtu, pričom každý sponzor prúdu veril, že jeho iniciatíva je
sama primerane zabezpečená. Analýza programovej kancelárie pomocou Littlovho
zákona ukázala, že súhrnný čas toku programu, čas od schválenia prúdu po jeho
dodanie, sa dá takmer presne predpovedať len zo súhrnného zaťaženia, a toto
zistenie presvedčilo sponzorov, ktorí vyše roka odolávali argumentom za
zníženie priority. Program prijal výslovný strop zaťaženia toku a nové prúdy
teraz vstupujú do radu namiesto okamžitého začatia bez ohľadu na aktuálne
zaťaženie.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom súčasného sledovania zaťaženia a času toku je preukázateľný, nie
len presvedčivý argument za zoradenie práce namiesto behu všetkého
paralelne. Príklad z mediálnej technológie vyššie, keď sa celé zhoršenie času
toku vysvetlilo len zaťažením, je vzor, ktorý táto kombinácia spoľahlivo
prináša: konkrétny kvantitatívny argument uspeje tam, kde kvalitatívny poukaz
na „priveľkú zaneprázdnenosť“ predtým zlyhal voči skutočnému organizačnému
tlaku začínať viac práce.

Celkové náklady vlastníctva sú v porovnaní s presvedčivou silou nízke:
zaťaženie toku vyžaduje len živý počet aktívnych a čakajúcich položiek a čas
toku inštrumentáciu vstupného bodu hodnotového toku, a táto práca sa zaplatí
prvýkrát, keď organizácii zabráni zaviazať sa k viacerým súbežným
iniciatívam, než jej skutočná kapacita unesie.

## Antivzory a úskalia

- **Tiché zúženie začiatku času toku, aby číslo vyzeralo lepšie:** vektor
  obchádzania v jadre tejto témy. Posunutie začiatku hodín od skutočnej
  identifikácie obchodnej potreby k neskoršiemu bodu, prevzatiu
  inžinierstvom či formálnemu schváleniu, zmenší čas toku bez akejkoľvek
  zmeny skutočnej odozvy a môže prebehnúť natoľko postupne, že žiadna
  jednotlivá zmena nevyzerá ako zámerná manipulácia. Ochrannou metrikou je
  vstupný bod výslovne zdokumentovaný v charte metrík (téma 1.4) a
  pravidelne auditovaný voči zdokumentovanej definícii, rovnakou disciplínou,
  akú táto kniha žiada pre každú hranicu metriky.
- **Meranie zaťaženia toku len periodicky:** stráca hodnotu predbiehajúceho
  ukazovateľa, pretože ustálený nárast môže týždne ostať nepovšimnutý.
- **Považovanie zaťaženia toku za jedno nerozlíšené číslo:** prehliadne, ktorý
  typ položky preťaženie skutočne spôsobuje, a vedie k všeobecnej namiesto
  cielenej reakcie.
- **Ignorovanie medzery medzi časom toku a cycle time:** prehliadne, či je
  zdržanie sústredené pred inžinierstvom alebo po ňom, čo znamená veľmi
  odlišné nápravy.
- **Argumentovanie za menej súbežnej práce bez výslovného Littlovho zákona:**
  kvalitatívny poukaz zainteresovaný odmietne oveľa ľahšie než
  kvantitatívny a preukázateľný vzťah.
- **Predpoklad, že Littlov zákon platí len vo veľkom rozsahu:** platí pre každý
  stabilný systém bez ohľadu na veľkosť vrátane jediného preťaženého
  človeka.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Čas toku ani zaťaženie toku sa nesledujú;
  zdržanie sa preberá anekdoticky bez podporných údajov.
- **Úroveň 2, Rozvoj:** Čas toku sa sleduje len od prevzatia inžinierstvom a
  zaťaženie toku sa kontroluje periodicky, nie priebežne.
- **Úroveň 3, Štandardizácia:** Čas toku sa meria od zdokumentovaného
  celoorganizačného vstupného bodu hodnotového toku a zaťaženie sa sleduje
  priebežne ako predbiehajúci ukazovateľ.
- **Úroveň 4, Riadenie:** Littlov zákon sa výslovne používa na zdôvodnenie
  rozhodnutí o kapacite a poradí a rastúce zaťaženie sa pred návrhom nápravy
  priradí ku konkrétnemu typu položky toku.
- **Úroveň 5, Orchestrácia:** Organizácia stanovuje výslovné stropy
  zaťaženia v hodnotových tokoch a vie ukázať konkrétne rozhodnutia o poradí,
  opreté o Littlov zákon, ktoré merateľne skrátili čas toku.

## Námety na diskusiu

1. Kde sa náš čas toku skutočne spúšťa a posunula sa niekedy táto definícia bez dokumentácie?
2. Spĺňajú naše namerané zaťaženie toku, rýchlosť príchodu a čas toku približne Littlov zákon?
3. Sleduje sa zaťaženie toku dosť priebežne na to, aby sa ustálený nárast zachytil za dni, nie mesiace?
4. Aká je medzera medzi naším časom toku a cycle time a čo nám hovorí o tom, kde zdržanie skutočne vzniká?

## Hlavné poznatky

- **Zaťaženie toku matematicky určuje čas toku** cez Littlov zákon:
  zaťaženie sa rovná rýchlosti príchodu krát čas toku pre každý stabilný
  hodnotový tok.
- **Čas toku pokrýva celý hodnotový tok**, od identifikácie obchodnej potreby
  po dodanie, teda viac než inžiniersky rozsah cycle time (téma 2.6).
- Hlavným vektorom obchádzania je **tiché zúženie začiatku času toku**;
  ochranou je zdokumentovaná a auditovaná definícia vstupného bodu.
- **Zaťaženie toku sledujte priebežne**, nie periodicky, aby fungovalo ako
  skutočný predbiehajúci ukazovateľ a nie oneskorený objav.
- Littlov zákon používajte **výslovne**, nie len ako intuíciu, keď argumentujete
  za limit WIP, zvýšenie kapacity či zoradenie súbežnej práce.

## Odkazy a ďalšie čítanie

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
