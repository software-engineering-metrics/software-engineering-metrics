# 3.3 Metriky výkonu a zástupné ukazovatele výsledkov

## Prehľad a motivácia

**Výkon**, písmeno P v SPACE (téma 3.1), je rozmer najčastejšie zamieňaný s
aktivitou a práve tomu má táto téma zabrániť. Výkon sa pýta, či práca
inžiniera alebo tímu skutočne priniesla dobrý [výsledok](https://en.wikipedia.org/wiki/Outcome_(probability)):
funkciu, ktorá sa dodala a fungovala, systém, ktorý ostal spoľahlivý, zmenu,
ktorá posunula obchodnú či používateľskú metriku správnym smerom. Aktivita
(téma 3.4) sa pýta len, koľko sa hýbalo. Tím môže byť veľmi aktívny a slabo
výkonný, keď neustále dodáva malé zmeny, ktoré nikdy nepohnú žiadnym
výsledkom, a rovnako možný je opak: tím, ktorý dodáva zriedka, ale jeho zmeny
spoľahlivo trafia presne.

Ťažkosť tohto rozmeru je, že výsledok sa často nedá pripísať jedinému
človeku ani tímu; softvérové výsledky vznikajú zo spolupráce, z rozhodnutí
urobených o mesiace skôr ľuďmi, ktorí medzitým prešli na iné projekty, z
trhových podmienok, ktoré žiadny inžinier neovláda. Autori SPACE to povedali
výslovne: výkon sa má merať na úrovni systému či tímu pomocou viacerých
zbiehajúcich sa signálov, nie zredukovať na jediné číslo a už vôbec nie
pripisovať jednotlivému inžinierovi izolovane. Táto téma tento pokyn berie
vážne a pripisovanie výkonu jednotlivcovi považuje za pascu, ktorej sa treba
aktívne vyhýbať, nie za skratku, ktorú možno vziať, keď sa to hodí.

Pre veľké tímy správne meranie výkonu oddeľuje program metrík, ktorý skutočne
zlepšuje výsledky, od programu, ktorý len odmeňuje viditeľnú zaneprázdnenosť.
Podniky porovnávajúce výkon mnohých tímov potrebujú signály odolné voči
obchádzaniu surovým objemom výstupu; štátne organizácie, ktoré musia dozorným
orgánom zdôvodňovať technologické investície, musia preukázať, že
inžinierske úsilie prinieslo skutočné výsledky a nie len dodané artefakty, čo
je presne zásada výsledkov pred výstupmi z témy 1.3 uplatnená na tento
rozmer.

## Kľúčové zásady

- **Výkon meria, či práca priniesla dobrý výsledok, nie koľko práce sa
  urobilo.** To je základný rozdiel oproti rozmeru aktivity.
- **Používajte viacero zbiehajúcich sa signálov, nikdy jediné číslo výkonu.**
  Žiadny jednotlivý zástupný ukazovateľ nie je dosť spoľahlivý na to, aby stál
  sám.
- **Merajte na úrovni tímu či systému.** Pripisovanie výsledkov jednotlivcom
  je zvyčajne nespoľahlivé a pozýva presne k obchádzaniu, pred ktorým táto
  kniha všade varuje.
- **Kvalita je súčasťou výkonu, nie samostatnou starosťou.** Práca, ktorá sa
  dodá, ale niečo iné pokazí, v skutočnosti dobre neslúžila.
- **Signál výkonu bez priradeného rozhodnutia je dekorácia**, presne podľa
  všeobecnej zásady z témy 1.1 uplatnenej na tento rozmer.

## Odporúčania

### Namiesto jedného skóre výkonu kombinujte viacero zbiehajúcich sa signálov

Dôkazy o výkone čerpajte z viacerých zdrojov: mieru neúspešných zmien (téma
2.10) a mieru uniknutých chýb (téma 5.1) pre kvalitu, výsledky nasadení viazané
na skutočné prijatie funkcií (téma 5.2) pre to, či práca mala význam, a
kvalitatívne hodnotenie kolegov či manažéra o príspevku tímu k strategickým
cieľom pre kontext, ktorý čistá metrika nezachytí. Žiadny z nich sám nie je
spoľahlivý; spolu, keď sa zhodnú na rovnakom závere, sú oveľa dôveryhodnejšie,
než by mohlo byť ktorékoľvek jediné číslo.

### Merajte na úrovni tímu a odolajte pripisovaniu jednotlivcom

Softvérové výsledky sú zriedka prácou jedného človeka; vznikajú z
dizajnových rozhodnutí, spätnej väzby z revízií, predchádzajúcej práce ľudí,
ktorí možno tím medzitým opustili, a spolupráce naprieč hranicami. Pripísať
výsledok jedinému inžinierovi je zvyčajne falošná presnosť, ktorá túto
skutočnosť ignoruje a vytvára silný stimul, aby si jednotlivci chránili
zásluhy namiesto voľnej spolupráce, presne ten druh skreslenia stimulov, pred
ktorým varuje téma 1.2.

### Kvalitu začleňte priamo do definície výkonu

Funkcia, ktorá sa dodá načas, ale spôsobí vlnu produkčných incidentov, dobre
neslúžila, hoci naivný pohľad iba na výstupy by ju započítal ako dodanú.
Mieru neúspešných zmien, mieru uniknutých chýb a údaje o incidentoch po
vydaní zabudujte priamo do toho, ako výkon hodnotíte, namiesto toho, aby ste
kvalitu brali ako samostatnú odpojenú starosť meranú len v častiach 4 a 6 tejto
knihy.

### Údaje o výkone používajte na rozhodnutia o investíciách a procesoch, nie na
rebríčky jednotlivcov

Produktívne využitie údajov o výkone je rozhodovanie, kam investovať ďalej
(tím, ktorý sústavne prináša silné výsledky, si zaslúži viac zdrojov a
autonómie) a kde skúmať (tím, ktorého práca sústavne nedopadá, si zaslúži
pomoc, nie obvinenie, podľa diagnostického zarámovania témy 1.1). Zoraďovanie
jednotlivcov či tímov proti sebe podľa údajov o výkone pozýva presne k
obchádzaniu a poškodeniu morálky, pred ktorými táto kniha varuje, a zriedka
prináša lepšie výsledky než diagnostické použitie.

### Buďte úprimní o hraniciach pripisovania, najmä pri platformových a
podporných tímoch

Tímy, ktoré budujú spoločnú infraštruktúru, interné nástroje či platformové
schopnosti (priamo to rozoberá téma o platformovom inžinierstve v sesterskej
knihe `software-engineering-guide`), majú často príspevok k výsledkom viacero
krokov vzdialený od akejkoľvek metriky viazanej na zákazníka. Výkon týchto
tímov merajte cez ich účinok na tímy, ktoré podporujú, prijatie ich platformy,
zníženie trenia hlásené využívajúcimi tímami, namiesto vnucovania nevhodnej
metriky priameho výsledku práci, ktorá je zo svojej podstaty nepriama.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Jedno skóre výkonu na tím | Jednoduché na prezentáciu a porovnanie | Falošná presnosť; skrýva, ktorý podkladový signál skóre skutočne určil |
| Viacero zbiehajúcich sa signálov | Dôveryhodnejšie, odoláva obchádzaniu jednej metriky | Ťažšie zhrnúť do jedného čísla; vyžaduje viac kontextu na výklad |
| Meranie výkonu na úrovni tímu | Zodpovedá tomu, ako softvérové výsledky skutočne vznikajú | Nevie priamo odpovedať na otázky o príspevku jednotlivcov |
| Pripisovanie výkonu jednotlivcom | Pôsobí priamo použiteľnejšie pri hodnoteniach | Zvyčajne falošná presnosť; silné riziko obchádzania a chránenia zásluh |

Hlavným napätím je **presnosť verzus úprimnosť**. Jedno číslo výkonu na tím,
alebo horšie, na jednotlivca, sa ľahko porovnáva a zoraďuje, ale táto presnosť
je zvyčajne falošná a za upraveným číslom skrýva skutočnú neistotu o
pripisovaní a kvalite. Napätie vyriešte tak, že prijmete menej uhladený
viacsignálový obraz ako ten poctivý a odoláte tlaku vedenia či procesov
hodnotenia výkonu zrútiť ho späť do jediného falošne presného skóre.

## Otázky na diskusiu s vaším tímom

1. **Kombinuje naše súčasné meranie výkonu viacero zbiehajúcich sa signálov,
   alebo sa opiera o jediné číslo, ktoré pôsobí presnejšie, než je?**
   Skontrolujte všetko, čo dnes nazývate „metrikou výkonu“, a overte, koľko
   nezávislých zbiehajúcich sa signálov ju naozaj napája.

2. **Pripísali sme niekedy výkon tímu či jednotlivca bez zohľadnenia toho, že
   výsledok vznikol v spolupráci a naprieč tímami?** Vyberte nedávny úspech a
   sledujte, koľko z neho záviselo od ľudí, rozhodnutí či predchádzajúcej
   práce mimo tímu či jednotlivca, ktorému sa pripísal.

3. **Zahŕňa naše meranie výkonu aj kvalitu, alebo len rýchlosť a objem
   výstupu?** Dodaná funkcia, ktorá neskôr spôsobila významné produkčné
   incidenty, by nemala skórovať ako vysoký výkon; overte, či by to vaše
   súčasné meranie vôbec zachytilo.

4. **Ako meriame výkon platformových či podporných tímov, ktorých príspevok k
   výsledkom je nepriamy?** Ak je poctivá odpoveď „dobre nemeriame“, túto
   medzeru sa oplatí pomenovať a riešiť namiesto toho, aby tieto tímy ostali
   fakticky nemerané alebo neférovo merané voči metrikám viazaným na
   zákazníka, ktoré ich práci nesedia.

5. **Použili sa niekedy údaje o výkone na zoradenie jednotlivcov proti sebe,
   formálne či neformálne?** Tento posun, podobný riziku údajov o spokojnosti
   z témy 3.2, poškodzuje úprimnosť údajov aj ochotu tímu otvorene
   spolupracovať.

6. **Keď sa zbiehajúce sa signály rozchádzajú, napríklad vysoká rýchlosť
   dodávania, ale rastúca miera chýb, čo z toho vyvodzujeme a zvláda to náš
   proces dobre?** Nezhoda medzi signálmi je sama cennou informáciou;
   prediskutujte, či ju váš tím berie ako šum na ignorovanie alebo ako
   skutočné zistenie, ktoré stojí za preskúmanie.

## Pohľad podľa sektorov

**Startup.** Výkon je zvyčajne vidieť priamo: funkcia fungovala, zákazníci ju
prijali, metrika sa pohla. Formálne viacsignálové meranie je v tomto rozsahu
často zbytočné; rizikom je skôr priveľmi rýchle pripísanie úspechu či zlyhania
jednému človeku v rýchlom a silno spolupracujúcom malom tíme, kde zásluhy a
vina zriedka patria len jednému.

**Malá firma.** Kombinujte akékoľvek údaje o dodávaní a kvalite, ktoré už máte
(téma 2.10, téma 5.1), s priamym a úprimným rozhovorom o tom, či nedávna práca
podniku naozaj pomohla, namiesto budovania formálnej viacsignálovej
inštrumentácie, na ktorej údržbu nemáte kapacitu.

**Podnik.** Tu si disciplína merania na úrovni tímu s viacerými signálmi zarobí
na svoju investíciu, pretože tlak zredukovať výkon na jediné porovnateľné číslo
naprieč desiatkami tímov je tu najsilnejší a škoda z falošnej presnosti sa
znásobuje v rozhodnutiach o zdrojoch celej organizácie. Tomuto tlaku
výslovne odolajte a vybudujte viacsignálový argument, prečo na tom záleží.

**Štát.** Preukázanie, že inžinierska investícia priniesla skutočné výsledky a
nie len dodané artefakty, je často ústrednou otázkou dozorného orgánu.
Viacsignálové meranie výkonu výslovne viazané na metriky výsledkov (téma 5.3)
namiesto zástupných ukazovateľov dodávania dáva oveľa silnejšiu a
obhájiteľnejšiu odpoveď než samotný počet aktivít či dodávok.

## Príklady

**Podnik.** Vedenie maloobchodnej technologickej firmy neformálne zoraďovalo
inžinierske tímy podľa story pointov dokončených za šprint a bralo to ako
zástupný ukazovateľ výkonu. Po prijatí viacsignálového prístupu, ktorý
skombinoval údaje o dodávaní, mieru neúspešných zmien a prijatie funkcií po
vydaní, vedenie zistilo, že tím s najvyšším dokončovaním story pointov mal
najnižšiu mieru prijatia funkcií vo firme: dodával rýchlo, ale staval veci,
ktoré zákazníci nepoužívali. Prerozdelenie priorít roadmapy tohto tímu na
základe úplnejšieho obrazu výkonu namiesto zavádzajúceho jednočíselného
rebríčka presmerovalo za štvrťrok významnú inžiniersku kapacitu na prácu s
väčším dopadom.

**Štát.** Inžiniersky program národného daňového úradu musel dozornému výboru
preukázať, že veľká investícia do systémov zlepšila výkon, nielen dodala
zmluvný rozsah. Namiesto samotného vykazovania story pointov či míľnikov
program predložil zbiehajúci sa súbor signálov: nižšiu mieru chýb pri
spracovaní, kratší mediánový čas spracovania a vyššiu mieru úspešne
dokončenej samoobsluhy, všetko viazané na konkrétne dodané systémové
komponenty. Viacsignálová prezentácia viazaná na výsledky uspokojila skúmanie
výboru spôsobom, akým rok predtým jednoduchá správa „dodané podľa
harmonogramu“ z predchádzajúceho programu neuspela.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom merania výkonu pomocou zbiehajúcich sa signálov viazaných na
výsledky namiesto falošne presného jediného čísla sú lepšie rozhodnutia o
zdrojoch: organizácia, ktorá vidí, ktorých tímov práca skutočne hýbe
výsledkami, môže investovať tam, kde to má význam, a skúmať tam, kde nie,
namiesto odmeňovania tímu, ktorý vyzerá najzaneprázdnenejšie. Maloobchodný
príklad vyššie je typický: zavádzajúci jednočíselný rebríček odvádzal
investičnú pozornosť preč od miesta, kde by skutočne pomohla.

Celkové náklady vlastníctva sú vyššie než pri prístupe s jedinou metrikou,
pretože vyžadujú spájanie údajov z viacerých zdrojov (dodávanie, kvalita,
výsledky) a odolávanie organizačnému tlaku zrútiť obraz späť do jediného
porovnateľného čísla. Ten náklad sa oplatí, pretože alternatíva, falošne
presné jediné skóre, aktívne zavádza rozhodnutia o zdrojoch, ktoré majú údaje o
výkone informovať.

## Antivzory a úskalia

- **Zamieňanie aktivity s výkonom:** najčastejšia chyba, ktorej má tento rozmer
  výslovne predchádzať.
- **Pripisovanie výkonu jednotlivcom pri výsledkoch vznikajúcich v spolupráci
  a naprieč tímami:** zvyčajne falošná presnosť, ktorá odrádza od spolupráce.
- **Vylúčenie kvality z definície výkonu:** odmeňuje prácu, ktorá sa dodá, ale
  pokazí niečo iné.
- **Vnucovanie metriky priameho výsledku platformovým či podporným tímom:**
  meria nesprávnu vec pri práci, ktorá je zo svojej podstaty nepriama.
- **Zrútenie viacerých zbiehajúcich sa signálov do jediného falošne presného
  čísla pod organizačným tlakom:** stráca úprimnosť, ktorú mal viacsignálový
  prístup poskytnúť.
- **Používanie údajov o výkone na konkurenčné zoraďovanie jednotlivcov:**
  poškodzuje úprimnosť údajov aj spoluprácu v tíme.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Výkon sa zamieňa s aktivitou či objemom výstupu a
  meria sa jediným nepreskúmaným číslom.
- **Úroveň 2, Rozvoj:** Popri výstupe sa zvažujú niektoré signály kvality, ale
  chýba dôsledný viacsignálový prístup a pripisovanie jednotlivcom sa stále
  deje neformálne.
- **Úroveň 3, Štandardizácia:** Výkon sa meria na úrovni tímu pomocou
  viacerých zbiehajúcich sa signálov vrátane kvality dôsledne v celej
  organizácii.
- **Úroveň 4, Riadenie:** Nezhody medzi zbiehajúcimi sa signálmi sa aktívne
  skúmajú; platformové a podporné tímy majú primerane nepriame ukazovatele
  výkonu vhodné pre ich skutočnú prácu.
- **Úroveň 5, Orchestrácia:** Údaje o výkone priamo formujú rozhodnutia o
  zdrojoch a investíciách a organizácia vie ukázať konkrétne prerozdelenia,
  ktoré umožnil viacsignálový pohľad a ktoré by jedno číslo prehliadlo.

## Námety na diskusiu

1. Ktoré jediné číslo dnes používame ako zástupný ukazovateľ výkonu a mali by sme ho nahradiť zbiehajúcim sa súborom?
2. Pripísali sme niekedy výsledok nesprávnemu tímu či človeku pre nejasné pripisovanie?
3. Ako dnes meriame výkon platformového či podporného tímu?
4. Ako by to vyzeralo, keby sa naše zbiehajúce signály budúci štvrťrok rozchádzali?
5. Kde nám rebríček podľa story pointov či počtu dodávok zle nasmeroval investičnú pozornosť?

## Hlavné poznatky

- Výkon meria, či práca priniesla **dobrý výsledok**, nie koľko sa hýbalo;
  nezamieňajte ho s aktivitou (téma 3.4).
- Používajte **viacero zbiehajúcich sa signálov**, nikdy jediné číslo výkonu, a
  buďte podozrievaví voči falošnej presnosti.
- Merajte na **úrovni tímu či systému**; pripisovanie výsledkov jednotlivcom je
  zvyčajne nespoľahlivé a poškodzuje spoluprácu.
- **Kvalita je súčasťou výkonu**, nie samostatnou odpojenou starosťou.
- Platformovým a podporným tímom dajte **primerane nepriame** ukazovatele
  výkonu namiesto vnucovania nevhodnej metriky priameho výsledku.

## Odkazy a ďalšie čítanie

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (meranie výkonu založené na výsledkoch).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (štruktúry
  platformových a podporných tímov a ako merať ich príspevok).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (riziká falošne presných metrík výkonu).
