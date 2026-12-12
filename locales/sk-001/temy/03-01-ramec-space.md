# 3.1 Rámec SPACE

## Prehľad a motivácia

[Rámec SPACE](https://queue.acm.org/detail.cfm?id=3454124), ktorý v roku 2021
zverejnili výskumníci Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila,
Thomas Zimmermann, Brian Houck a Jenna Butler, vznikol ako odpoveď na
konkrétny problém: jednočíselné metriky [produktivity](https://en.wikipedia.org/wiki/Productivity) vývojárov,
riadky kódu, počet commitov, story pointy, sa dajú triviálne obísť a bežne
zavádzajú. SPACE namiesto toho navrhuje merať v piatich rozmeroch:
**spokojnosť a pohoda**, **výkon**, **aktivita**, **komunikácia a
spolupráca** a **efektivita a tok**. Žiadne jedno písmeno nemá stáť samo;
skutočným prínosom rámca je disciplína držať všetkých päť na očiach spolu, aby
tím nemohol vyzerať produktívne na jednej osi a potichu poškodzovať inú.

Je to dôležité, pretože produktivita vývojárov nie je jedna vec. Tím môže byť
vysoko aktívny (veľa commitov, veľa pull requestov) a pritom slabo výkonný
(práca nehýbe výsledkami, na ktorých záleží). Tím môže krátkodobo dosahovať
dobrý výkon, kým spokojnosť prudko klesá, predbiehajúci ukazovateľ fluktuácie
a prepadu kvality, ktoré sa ukážu o mesiace neskôr. Poznatok SPACE, ktorý
priamo nadväzuje na témy 1.2 a 1.3 tejto knihy, je, že ktorýkoľvek z týchto
rozmerov sledovaný ako samostatný cieľ bude obchádzaný na úkor ostatných a
rámec existuje práve preto, aby tento kompromis zviditeľnil skôr, než
spôsobí skutočnú škodu.

Pre veľké tímy SPACE dáva vedeniu spoločný slovník pre rozhovor, ktorý inak
predvolene skĺzne k rozmeru, ktorý sa najľahšie meria, takmer vždy k aktivite.
Podniky porovnávajúce produktivitu mnohých tímov potrebujú rámec, ktorý
odoláva ťahu k počítaniu commitov; štátne organizácie čeliace tlaku na nábor a
udržanie ľudí na konkurenčnom trhu práce potrebujú údaje o spokojnosti a
pohode rovnako vážne ako údaje o dodávaní, pretože strata skúseného inžiniera
pre vyhorenie stojí oveľa viac, než ušetril výstup ktoréhokoľvek šprintu.

## Kľúčové zásady

- **Žiadny rozmer SPACE nie je dôveryhodný izolovane.** Hodnota rámca pochádza
  práve z merania viacerých spolu.
- **Aspoň jedna metrika aspoň z troch rozmerov, so zmesou subjektívnych a
  objektívnych zdrojov, je minimum pre vyvážený obraz.** Súbor metrík
  vytiahnutý úplne z jedného rozmeru či jedného typu údajov SPACE v skutočnosti
  nepoužíva.
- **Aktivita je rozmer najnáchylnejší na zneužitie ako samostatný zástupný
  ukazovateľ.** Meria sa najľahšie a sama osebe najmenej reprezentuje skutočnú
  hodnotu.
- **Meranie na úrovni tímu a jednotlivca si vyžaduje rozdielne zaobchádzanie.**
  SPACE bol navrhnutý predovšetkým na poznatky o tíme a systéme, nie na
  individuálne scorecardy.
- **Päť rozmerov sa navzájom ovplyvňuje.** Zmena, ktorá jeden zlepší, môže iný
  zhoršiť, a rámec existuje, aby tento kompromis zachytil.

## Odporúčania

### Skôr než svojmu súboru metrík uveríte, zostavte ho aspoň z troch rozmerov

SPACE neprijímajte tak, že vyberiete jeden obľúbený rozmer, zvyčajne aktivitu
či výkon, a budete považovať vec za hotovú. Zámerne vyberte aspoň jednu
metriku aspoň z troch z piatich rozmerov so zmesou objektívnej inštrumentácie
(téma 1.5) a subjektívnych údajov z prieskumov (téma 3.7) skôr, než
predložíte akýkoľvek záver o produktivite tímu. Práve táto minimálna skladba
bráni, aby sa SPACE zrútil späť do problému jediného zástupného ukazovateľa,
ktorý mal vyriešiť.

### Metriky aktivity berte ako kontext, nikdy ako titulok

Počty commitov, riadky kódu a počty pull requestov sú legitímne údaje rozmeru
aktivity v SPACE, ale nikdy by nemali byť primárnou či jedinou metrikou o
produktivite tímu. Údaje o aktivite použite na dodanie kontextu ostatným
rozmerom, napríklad na postreh, že pokles aktivity sa zhodoval s nárastom
spokojnosti, lebo tím konečne dostal priestor splatiť technický dlh, a nie ako
nezávislý verdikt. Konkrétne riziká tohto rozmeru hlbšie rozoberá téma 3.4.

### SPACE uplatňujte na úrovni tímu a systému, nie jednotlivca

Pôvodný výskum SPACE aj jeho neskoršie prijatie v odbore berú rámec ako
šošovku na pochopenie produktivity tímu a organizácie, nie ako scorecard
výkonu jednotlivca. Uplatňovanie rozmerov SPACE na zoradenie ľudí, najmä
rozmeru aktivity, obnovuje presne to riziko obchádzania, pred ktorým varuje
téma 1.2, a nesprávne používa rámec, ktorý na takýto účel nebol nikdy overený.

### Sledujte kompromisy medzi rozmermi, nie len pohyb v rámci jedného

Skutočná diagnostická sila rámca pochádza zo sledovania toho, ako sa rozmery
hýbu vzájomne. Rastúca metrika výkonu popri klesajúcej spokojnosti je varovný
signál na okamžité preskúmanie, ktorý môže naznačovať neudržateľné tempo.
Rastúca metrika aktivity popri stagnujúcom či klesajúcom výkone naznačuje
prácu na okrasu namiesto skutočného pokroku. Preverujte všetkých päť rozmerov
spolu v pevnom rytme výslovne preto, aby ste tieto vzory naprieč rozmermi
zachytili, nie len aby ste skontrolovali každé číslo samostatne.

### Rytmus merania prispôsobte jednotlivým rozmerom

Niektoré rozmery SPACE sa menia pomaly a najlepšie sa merajú periodicky
(spokojnosť, zvyčajne v štvrťročných cykloch prieskumu); iné sa menia rýchlo
a prospieva im častejšie automatizované sledovanie (aktivita, efektivita a
tok, oboje prevažne inštrumentovateľné z existujúcich systémov). Rytmus
merania prispôsobte prirodzenej rýchlosti zmeny každého rozmeru namiesto
toho, aby ste všetky metriky vtlačili do toho istého harmonogramu
vykazovania.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Súbor metrík z jediného rozmeru (zvyčajne aktivity) | Jednoduchý, lacný, známy | Ľahko sa obchádza, prehliada ľudskú cenu neudržateľných praktík |
| Plné prijatie všetkých piatich rozmerov SPACE | Vyvážené, odoláva obchádzaniu jednej osi, zachytáva kompromisy | Vyžaduje viac investícií do inštrumentácie a prieskumov |
| SPACE na úrovni tímu | Zodpovedá overenému použitiu rámca a chráni jednotlivcov pred zneužitím | Nevie odpovedať na otázky o jednotlivcoch, ktoré vedenie niekedy chce |
| SPACE na úrovni jednotlivca | Niektorým manažérom pôsobí priamo použiteľne | Nesprávne používa rámec; silné riziko obchádzania a morálky |

Hlavným napätím je **úplnosť merania verzus náklady a zložitosť**. Plná a
vyvážená implementácia SPACE vyžaduje viac inštrumentácie, viac úsilia pri
návrhu prieskumov a viac disciplíny pri spoločnom preverovaní piatich
rozmerov než jednoduchý dashboard aktivity. Napätie vyriešte tak, že začnete
skutočne minimálnym, ale vyváženým súborom, aspoň jednou metrikou aspoň z
troch rozmerov, namiesto toho, aby ste disciplínu rámca preskočili úplne
alebo sa hneď v prvý deň pokúsili o ohromujúcu plne inštrumentovanú verziu
všetkých piatich.

## Otázky na diskusiu s vaším tímom

1. **Čerpá náš súčasný súbor metrík produktivity aspoň z troch rozmerov SPACE,
   alebo ho ovládajú len údaje o aktivite?** Výslovne porovnajte dashboard s
   piatimi rozmermi; väčšina organizácií je pri poctivom posúdení oveľa viac
   zameraná na aktivitu, než si uvedomuje.

2. **Videli sme niekedy, že sa jeden rozmer SPACE zlepšil, kým iný potichu
   upadol, a všimli sme si to vtedy?** Presne tento kompromis má rámec
   zachytiť. Pozrite sa na uplynulý rok na obdobie, keď sa metriky dodávania
   zlepšili, a opýtajte sa, čo v tom istom okne ukazovali údaje o spokojnosti
   či pohode.

3. **Používajú sa údaje SPACE niekedy, hoci neformálne, na hodnotenie či
   porovnávanie jednotlivcov namiesto tímov?** To rámec nesprávne používa a
   pozýva k obchádzaniu. Buďte úprimní v tom, ako sa o týchto metrikách v
   praxi naozaj hovorí, nie len v tom, ako by sa podľa pravidiel mali
   používať.

4. **Ako by sme si všimli, keby tím zlepšil metriky výkonu za cenu
   neudržateľného tempa?** Bez údajov o spokojnosti a pohode preverovaných
   popri údajoch o výkone je takýto kompromis neviditeľný, kým sa o mesiace
   neskôr neukáže ako fluktuácia či prepad kvality.

5. **Aký je náš rytmus merania pre každý z piatich rozmerov a zodpovedá tomu,
   ako rýchlo sa každý skutočne mení?** Štvrťročný prieskum spokojnosti
   spárovaný s údajmi o aktivite v reálnom čase je primeraný nesúlad rytmu;
   rovnaký rytmus pre všetkých päť bez premýšľania nie.

6. **Keby zajtra nastúpil nový inžiniersky manažér a pozrel sa len na náš
   dashboard, dostal by vyvážený obraz produktivity tímu, alebo skreslený?**
   Je to praktický test, či súbor metrík skutočne dosiahol rovnováhu SPACE,
   alebo na rámec len gestikuluje a v praxi ostáva ovládaný aktivitou.

## Pohľad podľa sektorov

**Startup.** Plná implementácia piatich rozmerov je zvyčajne prehnaná pre
hŕstku inžinierov, ktorí sa denne rozprávajú a spokojnosť a zdravie
spolupráce cítia priamo. Jediný návyk, ktorý sa oplatí prijať už teraz, je
odolať ťahu k metrikám iba o aktivite, keď tím začne prerastať veľkosť, pri
ktorej neformálny prehľad pokryje všetko.

**Malá firma.** Bez vyhradenej funkcie analytiky ľudí to držte jednoducho:
spárujte akékoľvek údaje o dodávaní, ktoré už máte (téma 2.10), s krátkou,
neformálnou a pravidelnou kontrolou spokojnosti, hoci aj jednoduchým
jednootázkovým pulzným prieskumom. Toto minimálne párovanie už zachytáva
základnú disciplínu rámca oveľa lepšie než dashboard iba o aktivite.

**Podnik.** Tu si plný rámec zarobí na svoju zložitosť. Zaveďte naprieč tímami
vyvážený súbor metrík SPACE, aby vedenie mohlo produktivitu porovnávať férovo
namiesto toho, aby sa predvolene riadilo tímom s najpôsobivejším grafom
commitov, a investujte do infraštruktúry prieskumov z témy 3.7, aby údaje o
spokojnosti a spolupráci boli rovnako spoľahlivé ako objektívna
inštrumentácia.

**Štát.** Tlak na nábor a udržanie ľudí, najmä tam, kde platy verejného
sektora nedokážu vždy súťažiť so súkromným, robí údaje o spokojnosti a pohode
skutočne strategickou záležitosťou, nie mäkkým doplnkom. Berte SPACE v
plánovaní pracovnej sily a zdôvodňovaní rozpočtu rovnako vážne ako metriky
dodávania, pretože cena straty skúseného inžiniera pre vyhorenie sa meria v
mesiacoch inštitucionálnych znalostí, ktoré náhrada nedokáže okamžite dodať.

## Príklady

**Podnik.** Vedenie inžinierstva softvérovej firmy roky sledovalo ako hlavný
signál produktivity počty commitov a dokončené story pointy. Po prijatí
úplnejšieho súboru metrík SPACE vrátane štvrťročného prieskumu spokojnosti a
analýzy siete spolupráce (téma 3.5) zistilo, že tím s najvyššími číslami
aktivity mal zároveň najnižšie skóre spokojnosti a v nasledujúcom roku
najvyššiu dobrovoľnú fluktuáciu. Samotné čísla aktivity aktívne zavádzali;
úplnejší obraz viedol k zámernému zníženiu súbežnej záťaže toho tímu (zásada
WIP z témy 2.5 uplatnená na ľudskej úrovni) a k merateľnému zotaveniu
spokojnosti aj napokon udržateľného výkonu.

**Štát.** Národná agentúra pre digitálne služby, ktorá o inžinierske talenty
súťažila so súkromnými platmi, ktoré nedokázala dorovnať, prijala vyvážený
súbor metrík SPACE práve na to, aby obhájila nepeňažné investície do udržania
ľudí: lepšie nástroje, chránený čas sústredenia a menšie procesné trenie.
Údaje z prieskumu spokojnosti spolu s metrikami efektivity a toku (téma 3.6)
ukázali, že najsilnejším predpovedačom úmyslu odísť podľa údajov z výstupných
pohovorov bola frekvencia prerušení, nie odmeňovanie. Následná investícia
agentúry do politiky chráneného času sústredenia, zdôvodnená priamo týmito
údajmi SPACE, korelovala s merateľným zlepšením udržania ľudí v nasledujúcich
osemnástich mesiacoch.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom plného prijatia SPACE je predídená fluktuácia a predídený prepad
kvality z vyhorenia, čo je oboje oveľa drahšie než inštrumentačné náklady
rámca. Súbor metrík iba o aktivite môže rok či dva vyzerať vynikajúco, až kým
ľudská cena nedobehne naraz, a vtedy cena náhrady stratenej odbornosti a
obnovy zdravia tímu zatieni akýkoľvek zisk produktivity, ktorý úzky súbor
metrík zdanlivo ukazoval.

Celkové náklady vlastníctva zahŕňajú infraštruktúru prieskumov (téma 3.7) a
disciplínu preverovať všetkých päť rozmerov spolu namiesto toho, ktorý je
najľahší. Ten náklad sa skutočne oplatí: podnikový príklad vyššie ukazuje
skutočný a odhaliteľný vzor, vysoká aktivita maskujúca vysoké riziko
fluktuácie, ktorý by užší súbor metrík nevyniesol na svetlo, kým by už nebolo
po škode.

## Antivzory a úskalia

- **Prijatie SPACE len podľa mena a v praxi ostať ovládaný aktivitou:**
  najčastejší režim zlyhania, ktorý marí celý účel rámca.
- **Uplatňovanie rozmerov SPACE na individuálne scorecardy:** nesprávne
  používa rámec overený na poznatky o tíme a systéme.
- **Preverovanie rozmerov izolovane namiesto sledovania kompromisov naprieč
  nimi:** prehliadne vzor, ktorý má SPACE výslovne zachytiť.
- **Vtlačenie všetkých rozmerov do rovnakého rytmu merania:** mrhá námahou na
  pomaly sa meniace rozmery a podmeriava rýchlo sa meniace.
- **Považovanie jediného skóre spokojnosti za postačujúce bez objektívnych
  údajov:** stráca rovnováhu medzi subjektívnymi a objektívnymi zdrojmi,
  ktorú rámec žiada.
- **Ignorovanie zhoršujúceho sa trendu v jednom rozmere, lebo iný vyzerá
  dobre:** presne to zlyhanie, ktorému má disciplína rámca naprieč rozmermi
  predísť.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Produktivita sa meria len metrikami aktivity bez
  údajov o spokojnosti, spolupráci či efektivite.
- **Úroveň 2, Rozvoj:** Niektoré ďalšie rozmery sa merajú neformálne, ale
  chýba dôsledné preverovanie naprieč rozmermi aj štandard minimálnej skladby.
- **Úroveň 3, Štandardizácia:** Na úrovni tímov sa v celej organizácii
  dôsledne uplatňuje vyvážený súbor metrík aspoň z troch rozmerov SPACE.
- **Úroveň 4, Riadenie:** Všetkých päť rozmerov sa v pravidelnom rytme
  preveruje spolu, kompromisy naprieč rozmermi sa aktívne skúmajú a rámec
  formuje skutočné personálne a procesné rozhodnutia.
- **Úroveň 5, Orchestrácia:** Údaje SPACE priamo formujú plánovanie pracovnej
  sily a investície do udržania ľudí a organizácia vie ukázať konkrétne zásahy
  opreté o vzory naprieč rozmermi, ktoré merateľne zlepšili dodávanie aj pohodu
  vývojárov spolu.

## Námety na diskusiu

1. Ktorý rozmer SPACE je v našom súčasnom súbore metrík najviac podmeraný?
2. Videli sme niekedy, že aktivita tímu rástla, kým spokojnosť potichu klesala?
3. Ako by sme dnes zachytili tím, ktorý vymieňa dlhodobú udržateľnosť za krátkodobý výstup?
4. Používajú sa dnes niektoré údaje príbuzné SPACE na hodnotenie jednotlivcov namiesto tímov?
5. Ako by u nás konkrétne vyzeral skutočne vyvážený dashboard produktivity?

## Hlavné poznatky

- SPACE pokrýva päť rozmerov, **spokojnosť a pohodu, výkon, aktivitu,
  komunikáciu a spoluprácu a efektivitu a tok**, a žiadny sám nie je
  dôveryhodný.
- Súbor metrík zostavte **aspoň z troch rozmerov** so zmesou objektívnych a
  subjektívnych zdrojov údajov.
- **Metriky aktivity berte ako kontext**, nikdy ako titulkový signál
  produktivity (téma 3.4).
- SPACE uplatňujte na **úrovni tímu a systému**, nie ako individuálny
  scorecard.
- Rozmery preverujte spolu a sledujte **kompromisy naprieč nimi**, nie len
  pohyb v rámci jedného.

## Odkazy a ďalšie čítanie

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021): pôvodný článok o rámci SPACE.
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (výskumný základ spoločný s metrikami DORA).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (klasické argumenty, že produktivita vývojárov je ľudská, nie čisto
  mechanická otázka).
- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink
  (výskum motivácie relevantný pre meranie spokojnosti a pohody).
