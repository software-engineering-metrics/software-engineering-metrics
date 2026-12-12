# 8.5 Postupná mapa zavádzania

## Prehľad a motivácia

Táto téma uzatvára časť 8 a obsahovú časť tejto knihy otázkou, ktorú si
pravdepodobne kladie každý čitateľ, ktorý došiel až sem: keď kniha pokrýva to
všetko, štyridsaťsedem tém o dodávaní, skúsenosti vývojárov, kvalite kódu,
obchodných výsledkoch, spoľahlivosti, bezpečnosti a posune éry AI, kde má
organizácia vlastne začať? Poctivá odpoveď tejto témy znie: nie všade naraz.
Zavádzanie celého rozsahu knihy štýlom
[big bang](https://en.wikipedia.org/wiki/Big_bang_adoption), naraz, priamo
porušuje hlavné usmernenie témy 8.3, pretože rozsiahly komplexný program metrík
zavedený zo dňa na deň je presne ten druh zmeny, ktorý namiesto dôvery vyvolá
strach a obchádzanie.

Táto téma namiesto toho ponúka konkrétnu fázovanú postupnosť postavenú na
jednoduchej dôslednej zásade, ktorá sa v knihe opakuje: začnite základmi,
preukážte hodnotu v úzkom rozsahu a potom zámerne rozširujte, bez toho, aby ste
preskočili správu a budovanie kultúrnej dôvery z témy 1.4 a témy 8.3 v prospech
skoku priamo k sofistikovaným komplexným metrikám. Toto poradie nie je
náhodné; sleduje štruktúru závislostí, ktorú zakladajú samotné časti knihy,
základy z časti 1 skutočne musia prísť ako prvé, pretože každá neskoršia časť
predpokladá správu, orientáciu na výsledky a štatistickú gramotnosť zavedené v
témach 1.1 až 1.6.

Pre veľké tímy práve fázovaná mapa robí celý rozsah tejto knihy dosiahnuteľným
namiesto zahlcujúceho. Podniky môžu podľa poradia tejto témy naplánovať
skutočne viacštvrťročné či viacročné zavádzanie programu metrík s reálnymi
míľnikmi; štátne organizácie, ktoré investíciu do metrík často musia rozpočtovému
či dozornému procesu zdôvodňovať postupne, nie jedinou veľkou žiadosťou, môžu
fázy tejto témy použiť ako prirodzené kontrolné body na preukázanie hodnoty a
žiadosť o pokračujúcu investíciu.

## Kľúčové zásady

- **Vždy najprv základy.** Správu (téma 1.4), orientáciu na výsledky (téma 1.3)
  a budovanie kultúrnej dôvery (téma 8.3) nemožno preskočiť v prospech skoku k
  sofistikovaným metrikám.
- **Pred rozšírením preukážte hodnotu v úzkom rozsahu.** Jeden tím či jedna
  rodina metrík urobená dobre a dôveryhodne je silnejším základom než komplexné
  zavádzanie urobené zle.
- **Poradie určujte podľa závislostí, nie vnímanej dôležitosti.** Niektoré
  rodiny metrík v knihe závisia od prípravy, ktorú najprv zakladajú iné témy.
- **Každá fáza má priniesť preukázateľný vykázateľný výsledok,** ktorý
  zdôvodní pokračujúcu investíciu do ďalšej fázy.
- **Je to mapa na prispôsobenie, nie strnulý univerzálny predpis.** Skutočné
  tempo má formovať konkrétne východisko a priority vašej organizácie.

## Odporúčania

### Fáza 1: Základy a správa (časť 1)

Skôr než inštrumentujete čo len jedinú rodinu metrík, zaveďte disciplínu správy
opísanú témou 1.4: šablónu charty metrík, jasnú politiku diagnostického a
hodnotiaceho použitia (téma 1.1) a základy štatistickej gramotnosti z témy 1.6
zdieľané medzi všetkými, ktorí budú údaje vykladať. Táto fáza ešte neprináša
dashboardy; prináša organizačnú prípravu, od ktorej závisí každá neskoršia fáza.
Preskočiť ju v záujme rýchlosti je najčastejší spôsob, ako sa usmernenie tejto
knihy v praxi podkope, pretože každá neskoršia metrika dedí takú kvalitu správy,
alebo jej absenciu, akú táto fáza zaviedla.

### Fáza 2: Jeden pilotný tím, metriky DORA, len diagnosticky (časť 2)

Vyberte jeden tím, ideálne ochotný a zapojený, nie prikázaný, a v čisto
diagnostickom režime podľa usmernenia témy 8.3 o budovaní dôvery mu
inštrumentujte metriky DORA z časti 2 pomocou automatizovanej inštrumentácie
(téma 1.5) namiesto vlastného hlásenia. Prevádzkujte to aspoň celý štvrťrok pred
rozšírením a využite to ako skúšobnú pôdu pre šablónu charty správy aj prístup k
návrhu dashboardu (téma 8.1) skôr, než sa k niektorému zaviažete v širšom
rozsahu.

### Fáza 3: Rozšírte metriky dodávania na celú organizáciu a pridajte skúsenosť vývojárov (časti 2, 3)

Keď pilot preukázal skutočnú hodnotu a, čo je zásadné, trvalú dôveru (žiadne
incidenty zneužitia alebo jeden dobre zvládnutý podľa usmernenia témy 8.3),
rozšírte inštrumentáciu DORA na ďalšie tímy a zaveďte prvý prieskum skúsenosti
vývojárov (téma 3.7) v celej organizácii. V tejto fáze disciplína diagnostického
a hodnotiaceho použitia po prvý raz čelí skutočnej skúške vo veľkom a jej
starostlivé udržanie tu určí tón všetkého ďalšieho.

### Fáza 4: Metriky kvality kódu a výsledkov (časti 4, 5)

Keď sú základy dodávania a skúsenosti vývojárov zavedené a dôveryhodné, pridajte
metriky kvality kódu z časti 4 s prioritou analýzy horúcich miest (téma 4.3) a
sledovania technického dlhu (téma 4.5) ako východísk s najväčšou pákou a začnite
budovať infraštruktúru telemetrie výsledkov, o ktorej téma 7.4 tvrdí, že má byť
nakoniec ťažiskom programu, počnúc mierou uniknutých chýb (téma 5.1) a prijatím
funkcií (téma 5.2) ako výsledkovými metrikami, ktoré sa inštrumentujú
najschodnejšie.

### Fáza 5: Spoľahlivosť, bezpečnosť a prekalibrovanie pre éru AI (časti 6, 7)

Pre najkritickejšie služby zaveďte formálne SLO a rozpočty chýb (téma 6.1),
vybudujte prax metrík incidentov bez obviňovania (téma 6.2) a, ak organizácia
prijala či prijíma nástroje na vývoj s pomocou AI, urobte audit metrík pre éru
AI odporúčaný témou 7.1. Táto fáza často beží čiastočne súbežne s fázou 4, nie
striktne po nej, pretože práca na spoľahlivosti a bezpečnosti máva vlastnú
nezávislú naliehavosť.

### Priebežne: zjednotené hodnotenie zrelosti a pokračujúca investícia

Keď sú hlavné fázy zavedené, prijmite zjednotené hodnotenie zrelosti z témy 8.4
ako opakujúcu sa ročnú prax a jeho zistenia používajte na smerovanie priebežnej
investície namiesto toho, aby ste mapu brali ako dokončenú, keď sa každej fázy
technicky dotklo. Program metrík je trvalou organizačnou schopnosťou, nie
projektom s určeným koncom, a táto priebežná fáza to priamo odráža.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Komplexné zavádzanie štýlom big bang | Rýchle komplexné pokrytie od začiatku | Vysoké riziko strachu a obchádzania (téma 8.3); žiadny overený základ správy |
| Fázované zavádzanie, najprv základy | Buduje dôveru a správu pred rozšírením rozsahu; každá fáza sa preukáže | Pomalšie dosiahne úplné pokrytie; vyžaduje trvalý viacštvrťročný záväzok |
| Fázované zavádzanie, najprv metriky (bez správy) | Rýchlejšie prvé výsledky na dashboarde | Slabú správu dedí každá neskoršia fáza; vyššie dlhodobé riziko |
| Náhodné príležitostné prijímanie bez mapy | Pružné, reaguje na okamžité potreby | Vytvára nekonzistentné, ťažko spravovateľné pokrytie a opakuje chyby fázu po fáze |

Hlavným napätím je **rýchlosť ku komplexnému pokrytiu verzus poradie s
prednosťou základov**. Organizácie pod tlakom ukázať rýchle výsledky sú v
pokušení preskočiť správu z fázy 1 a skočiť rovno k inštrumentácii metrík, ale
súhrnný argument tejto knihy od disciplíny správy v téme 1.4 po usmernenie o
budovaní dôvery v téme 8.3 znie, že preskočenie základu vytvorí rýchlejší, ale
zásadne slabší program. Napätie vyriešte záväzkom k fázovanej postupnosti a
tým, že preukázateľný výsledok každej fázy použijete na zdôvodnenie pokračujúcej
investície namiesto pokusu ukázať komplexné výsledky skôr, než ich základ
unesie.

## Otázky na diskusiu s vaším tímom

1. **Kde v tejto fázovanej postupnosti pri poctivom posúdení naša organizácia
   práve teraz stojí?** Priamo porovnajte súčasný stav s piatimi fázami; mnohé
   organizácie pri poctivom posúdení zistia, že majú inštrumentované metriky z
   neskoršej fázy bez toho, aby skutočne dokončili základné skoršie.

2. **Preskočili sme základ správy z fázy 1 v prospech priamej inštrumentácie, a
   ak áno, čo nás to stálo?** Priamo to súvisí s hodnotením zrelosti z témy
   8.4; slabý základ správy objavený neskoro sa dopĺňa draho.

3. **Ako by vyzeral skutočný ochotný pilotný tím u nás, ak sme ho ešte
   nespustili?** Identifikujte konkrétneho skutočného kandidáta namiesto
   abstrakcie a prediskutujte, prečo by bol dobrou voľbou.

4. **Aký preukázateľný výsledok skutočne priniesla každá dokončená fáza a
   použili sme ho na zdôvodnenie investície do ďalšej?** Ak neviete ukázať
   konkrétny komunikovaný výsledok dokončenej fázy, túto medzeru sa oplatí
   pomenovať.

5. **Bežia u nás fázy 4 a 5 primerane súbežne, alebo jedna zanedbáva v prospech
   druhej?** Prediskutujte, či váš konkrétny rizikový profil, viac zameraný na
   dodávanie, alebo na spoľahlivosť, má toto súbežné poradie formovať inak než
   predvolený postup tejto témy.

6. **Zaviedli sme priebežnú opakujúcu sa prax hodnotenia zrelosti z témy 8.4,
   alebo sa naša mapa fakticky končí, keď sú počiatočné fázy technicky
   dokončené?** Mapa bez tejto priebežnej fázy riskuje, že s programom metrík
   sa bude zaobchádzať ako s dokončeným projektom namiesto trvalej schopnosti,
   akou podľa tejto knihy musí byť.

## Pohľad podľa sektorov

**Startup.** Túto úplnú viacfázovú mapu možno pravdepodobne výrazne skrátiť,
pretože malá organizácia prejde základnou správou a pilotom za týždne, nie
štvrťroky. Fázu 1 ani v malom rozsahu úplne nepreskakujte, pretože zvyky správy
zavedené skoro sa oveľa ľahšie udržiavajú než dodatočne dopĺňajú, keď
organizácia rastie.

**Malá firma.** Tempo mapy prispôsobte skutočnej kapacite namiesto pokusu o
každú fázu v poradí tejto témy; malá firma môže rozumne skončiť po fáze 2 alebo
3 s metrikami dodávania a skúsenosti vývojárov a sofistikovanejšiu prácu na
výsledkoch a spoľahlivosti z častí 4 až 6 odložiť, kým organizácia dosť
nevyrastie, aby ju skutočne potrebovala a uniesla.

**Podnik.** Túto mapu výslovne naplánujte ako viacštvrťročný či viacročný
program s reálnymi míľnikmi a preukázateľný výsledok každej fázy použite ako
formálny kontrolný bod na udržanie podpory vedenia a rozpočtu namiesto pokusu
zdôvodniť celý rozsah vopred jediným obchodným prípadom.

**Štát.** Fázy tejto témy použite ako prirodzené postupné kontrolné body pre
rozpočtové či dozorné vykazovanie a na každej hranici fázy žiadajte o
pokračujúcu investíciu na základe preukázaného zdokumentovaného výsledku
predchádzajúcej fázy namiesto jedinej veľkej vopred podanej žiadosti, ktorá
môže naraziť na väčšiu skepsu či obstarávacie ťažkosti.

## Príklady

**Podnik.** Firma zdravotníckych technológií prijala túto mapu výslovne ako
štruktúrujúci rámec programu metrík, za šesť týždňov dokončila základ správy z
fázy 1, celý štvrťrok viedla pilot DORA v jednom tíme a až potom vo fáze 3
rozšírila na úplné organizačné pokrytie metrík dodávania, zhruba päť mesiacov od
začiatku. Týmto zámerným tempom sa firma vyhla vzoru obchádzania zo strachu,
ktorý téma 8.3 opisuje ako riziko rýchlejších menej disciplinovaných
zavádzaní, a pilotný tím z fázy 2 sa výslovne stal neformálnym vnútorným
zástancom rozšírenia programu, keďže na vlastnej koži zažil, že záväzok k čisto
diagnostickému použitiu sa počas celého pilotného štvrťroka skutočne dodržal.

**Štát.** Technologická agentúra štátnej správy použila fázovanú štruktúru tejto
témy výslovne na zoradenie rozpočtových žiadostí pre dozorný výbor: najprv
požiadala o financovanie fáz 1 a 2 ako skromnej pilotnej investície a potom sa k
výboru vrátila so zdokumentovanými výsledkami fázy 2, lepšou frekvenciou
nasadzovania a stabilnou mierou neúspešných zmien pilotného tímu, ako
konkrétnym dôkazom na podporu väčšej žiadosti o financovanie fáz 3 a 4 v
ďalšom rozpočtovom cykle. Tento postupný, na dôkazoch založený prístup uspel
tam, kde bola skoršia komplexnejšia vopred podaná žiadosť o celý rozsah
programu metrík agentúry zamietnutá ako príliš veľká a nedostatočne
zdôvodnená preukázanými výsledkami.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom fázovanej mapy s prednosťou základov je program metrík, ktorý naozaj
funguje, dôveryhodný, dobre spravovaný, skutočne používaný na rozhodovanie,
namiesto komplexne vyzerajúceho, ale strachom skazeného či zle spravovaného
programu, ktorý hrozí pri rýchlejšom zavádzaní. Príklad zdravotníckych
technológií vyššie to ukazuje priamo: zámerné tempo vytvorilo skutočnú dôveru a
vnútorných zástancov, ktorých by rýchlejšie zavádzanie pravdepodobne
podkopalo.

Celkové náklady vlastníctva sú čas: dosiahnuť plný rozsah touto mapou skutočne
trvá dlhšie než zavádzanie štýlom big bang. Tá časová cena je priamou
nevyhnutnou cenou za základ dôvery a správy, o ktorý sa celá kniha zasadzuje od
úvodných tém, a štátny príklad vyššie ukazuje skutočný praktický vedľajší
prínos: postupné fázy založené na dôkazoch sa často ľahšie financujú a
zdôvodňujú než jediná veľká neoverená vopred podaná žiadosť.

## Antivzory a úskalia

- **Komplexné zavádzanie štýlom big bang naraz:** porušuje hlavné usmernenie
  témy 8.3 a od začiatku hrozí strachom a obchádzaním.
- **Preskočenie základu správy z fázy 1 v záujme rýchlosti:** slabú správu dedí
  každá neskoršia fáza a dopĺňa sa draho.
- **Výber neochotného či prikázaného pilotného tímu pre fázu 2:** podkopáva
  účel budovania dôvery, ktorému má skutočný pilot slúžiť.
- **Nevytvorenie či nekomunikovanie preukázateľného výsledku z každej fázy:**
  stráca sa dôkazná základňa na zdôvodnenie investície do ďalšej fázy.
- **Brať mapu ako dokončenú, keď sa každej fázy technicky dotklo:** unikne
  priebežná prax hodnotenia zrelosti, ktorú téma 8.4 odporúča ako trvalú, nie
  jednorazovú disciplínu.
- **Strnulé dodržiavanie predvoleného poradia bez ohľadu na skutočný rizikový
  profil organizácie:** mapu treba prispôsobiť, nie mechanicky uplatniť bez
  úsudku.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Mapa neexistuje; prijímanie metrík, ak vôbec, je
  náhodné a bez poradia.
- **Úroveň 2, Rozvoj:** O niektoré fázy sa pokúsili, ale základná práca na
  správe sa preskočila či ostala neúplná a výsledky fáz sa systematicky
  nedokumentujú.
- **Úroveň 3, Štandardizácia:** Fázovaná mapa s prednosťou základov podľa tejto
  témy je zdokumentovaná a aktívne sa dodržiava a každá fáza prináša
  preukázateľný výsledok.
- **Úroveň 4, Riadenie:** Výsledky fáz sa systematicky používajú na
  zdôvodnenie pokračujúcej investície a mapa sa zámerne prispôsobuje
  konkrétnemu rizikovému profilu a prioritám organizácie.
- **Úroveň 5, Orchestrácia:** Organizácia dokončila celú mapu a udržiava
  priebežnú prax hodnotenia zrelosti z témy 8.4 ako trvalú schopnosť s
  preukázanou viacročnou históriou fázovanej investície do metrík budujúcej
  dôveru.

## Námety na diskusiu

1. Kde v tejto fázovanej postupnosti práve teraz naozaj stojíme?
2. Preskočili či skrátili sme základnú fázu správy a čo nás to stálo?
3. Ako by vyzeral skutočný ochotný pilotný tím pre naše ďalšie rozšírenie?
4. Ktorý preukázateľný výsledok z našej poslednej fázy by mohol zdôvodniť ďalšiu investičnú žiadosť?
5. Zaviedli sme priebežnú prax hodnotenia zrelosti, alebo sa naša mapa fakticky končí?

## Hlavné poznatky

- Usmernenie tejto knihy prijímajte **po fázach, najprv základy**, nikdy
  zavádzaním štýlom big bang, ktoré hrozí strachom a obchádzaním.
- **Fázu 1 (správu) nemožno preskočiť**; každá neskoršia fáza dedí takú kvalitu
  správy, akú táto fáza zaviedla.
- Pred rozšírením na celú organizáciu použite **skutočný ochotný pilotný tím**
  na preukázanie hodnoty a budovanie dôvery.
- Každá fáza má priniesť **preukázateľný vykázateľný výsledok**, ktorý zdôvodní
  investíciu do ďalšej.
- Dokončenie mapy berte ako začiatok **priebežnej trvalej praxe** (opakujúce sa
  hodnotenie zrelosti z témy 8.4), nie ako dokončený projekt.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (dôkazná základňa pre rodiny metrík, ktoré táto mapa
  zoraďuje).
- *Leading Change*, by John P. Kotter (zásady riadenia organizačnej zmeny
  použiteľné na fázované zavádzanie programu metrík).
- *The Lean Startup*, by Eric Ries (cyklus vytvor, zmeraj, pouč sa, z ktorého
  čerpá fázovaný prístup „preukáž hodnotu a potom rozširuj“).
- Usmernenia Úradu vládnej zodpovednosti USA (GAO) k meraniu výkonnosti a zákon
  GPRA Modernization Act: prax postupného financovania programov verejného
  sektora založená na dôkazoch.
