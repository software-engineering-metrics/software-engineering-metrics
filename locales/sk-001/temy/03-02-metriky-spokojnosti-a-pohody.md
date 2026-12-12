# 3.2 Metriky spokojnosti a pohody

## Prehľad a motivácia

**Spokojnosť a pohoda**, písmeno S v SPACE (téma 3.1), je rozmer, ktorý žiadna
systémová telemetria nemôže pozorovať priamo. Či inžinier považuje svoju
prácu za zmysluplnú, či sa cíti podporovaný tímom, či smeruje k vyhoreniu, nič
z toho nezanecháva stopu v zázname správy verzií ani v pipeline CI. Musí sa na
to opýtať. Táto téma je o tom, ako sa pýtať dobre: navrhovať meranie, ktoré
dáva dôveryhodný signál o skutočne subjektívnom a skutočne dôležitom stave, a
nie číslo, ktoré vyzerá presne, ale nemeria takmer nič skutočné.

Tento rozmer je dôležitý preto, že je predbiehajúcim ukazovateľom nákladov,
ktoré sa inde prejavia oveľa neskôr a oveľa drahšie. Klesajúca spokojnosť
predpovedá fluktuáciu skôr než výstupný pohovor. Rastúce riziko vyhorenia
predpovedá prepad kvality skôr, než ho ukáže miera chýb. Organizácia, ktorá
sleduje len metriky dodávania a aktivity, sa o probléme s pohodou dozvie až
vtedy, keď sa už zmenil na odchod, incident alebo tichý a trvalý pokles
výkonu, ktorého diagnostika trvá mesiace. Priame meranie spokojnosti a pohody
kupuje organizácii čas na to, aby konala skôr.

Pre veľké tímy je tento rozmer zároveň miestom, kde na rozlíšení diagnostického
a hodnotiaceho použitia z témy 1.1 záleží najostrejšie. Údaje o spokojnosti
použité na pochopenie a zlepšenie podmienok tímu sú cenné a nízkorizikové. Tie
isté údaje použité na porovnávanie tímov alebo, horšie, jednotlivcov medzi
sebou takmer okamžite znehodnotia nástroj prieskumu, pretože ľudia prestanú
odpovedať úprimne v okamihu, keď tušia, že odpoveď bude použitá proti nim
alebo ich tímu. Podniky a štátne organizácie so svojimi formálnymi cyklami
hodnotenia výkonu sú k tomuto posunu obzvlášť náchylné a musia sa pred ním
výslovne chrániť.

## Kľúčové zásady

- **Spokojnosť a pohodu nemožno pozorovať zo systémovej telemetrie.** Na tento
  rozmer sa treba zámerne a dobre opýtať.
- **Anonymita nie je voliteľná.** Akákoľvek vnímaná väzba medzi úprimnou
  odpoveďou a osobným dôsledkom ničí signál.
- **Tento rozmer je predbiehajúci, nie zaostávajúci ukazovateľ.** Predpovedá
  fluktuáciu a problémy s kvalitou skôr, než sa prejavia inde.
- **Vyhorenie je konkrétny a rozpoznateľný vzor, nie len všeobecná
  nespokojnosť.** Merajte ho výslovne namiesto spoliehania sa na vágne skóre
  spokojnosti.
- **Trend má väčší význam než jednotlivá hodnota.** Jediné skóre spokojnosti
  je snímka; skutočným signálom je trend v po sebe idúcich prieskumoch.

## Odporúčania

### Použite overené nástroje prieskumu namiesto vymýšľania vlastných

Pre pohodu a vyhorenie existujú zavedené a overené meracie nástroje, najmä
[Maslach Burnout Inventory](https://en.wikipedia.org/wiki/Maslach_Burnout_Inventory),
ktorý meria vyhorenie v troch uznávaných rozmeroch: emocionálne vyčerpanie,
depersonalizácia či cynizmus a znížený pocit osobného úspechu. Prevzatie
zavedeného a overeného nástroja, hoci aj v skrátenej prispôsobenej verzii,
dáva dôveryhodnejšie údaje než náhodný súbor otázok vymyslených interne, pretože
overené nástroje už boli otestované na to, či naozaj merajú to, čo tvrdia.

### Zaručte skutočnú anonymitu a buďte transparentní v tom, ako

Výslovne uveďte, a myslite to vážne, že jednotlivé odpovede sa nedajú
vystopovať k osobe, najmä v malých tímoch, kde by sa inak dalo z vzorov
odpovedí usudzovať. Používajte nástroj prieskumu od tretej strany, ktorý si
organizácia sama nemôže deanonymizovať, zverejňujte súhrnné výsledky len od
minimálnej veľkosti skupiny (bežne päť a viac respondentov), aby sa
zabránilo usudzovaniu v malých tímoch, a túto politiku jasne oznámte skôr, než
niekoho požiadate o účasť. Jediný prípad porušenia anonymity, hoci aj náhodný,
zničí dôveru v každý ďalší prieskum.

### Sledujte trend v čase, nie jedinú hodnotu izolovane

Jediné skóre spokojnosti má samo obmedzenú diagnostickú hodnotu; klesajúci
trend v troch po sebe idúcich cykloch prieskumu je oveľa silnejší a
použiteľnejší signál. Prieskum vykonávajte v dôslednom a miernom rytme, bežný
je štvrťročný, a výsledky vždy predkladajte spolu s historickým trendom, nie
ako izolované číslo, aby čitatelia aj respondenti vedeli porovnávať so
skutočnou zmenou a nie s jednorazovým šumom.

### Odlíšte všeobecnú spokojnosť od konkrétneho rizika vyhorenia

Všeobecná otázka o spokojnosti („nakoľko ste spokojní so svojou prácou?“) a
otázka špecifická pre vyhorenie („cítite sa prácou emocionálne vyčerpaní?“)
merajú súvisiace, no odlišné veci a tím môže pri prvej dopadnúť primerane a
pri druhej ukazovať skutočné varovné signály. Do návrhu prieskumu zahrňte
obe a varovný signál špecifický pre vyhorenie berte ako niečo, čo vyžaduje
rýchlejšiu a priamejšiu reakciu než všeobecný pokles spokojnosti.

### Údaje z prieskumu opatrne spárujte s objektívnymi potvrdzujúcimi signálmi

Tam, kde sú k dispozícii, potvrďte trendy spokojnosti objektívnymi signálmi,
ktoré s pohodou hodnoverne súvisia: mierou dobrovoľnej fluktuácie, trvalými
vzormi práce po pracovnom čase alebo rastúcim podielom nevyčerpanej
dovolenky. Používajte ich ako potvrdenie, nikdy ako náhradu priamej otázky, a
dbajte na to, aby sa toto potvrdzovanie nestalo mechanizmom dohľadu, ktorý
sám poškodzuje dôveru a, ironicky, aj spokojnosť.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Náhodné interné otázky prieskumu | Rýchle na zostavenie, šité na mieru kontextu | Neoverené; nie je jasné, či naozaj merajú to, čo tvrdia |
| Overený nástroj (napr. Maslach Burnout Inventory, prispôsobený) | Otestovaný, porovnateľný, dôveryhodnejší signál | Vyžaduje viac prípravy a môže potrebovať prispôsobenie inžinierskemu kontextu |
| Časté krátke pulzné prieskumy | Nízka únava respondentov, signál takmer v reálnom čase | Menšia hĺbka na prieskum; riziko šumu pri nadinterpretácii |
| Zriedkavé hĺbkové prieskumy | Bohatý a podrobný signál | Pomalšie zachytia rýchlo sa rozvíjajúci problém, napríklad akútne vyhorenie |

Hlavným napätím je **hĺbka verzus frekvencia**. Hĺbkový a overený prieskum
vykonávaný štvrťročne dáva dôveryhodný a podrobný obraz, ale môže prehliadnuť
rýchlo sa rozvíjajúci problém medzi cyklami; časté krátke pulzné prieskumy
zachytia problémy rýchlejšie, ale riskujú plytšie a zašumenejšie údaje a
únavu respondentov pri nadmernom používaní. Napätie vyriešte tak, že ako
hlavný nástroj budete vykonávať hlbší overený prieskum štvrťročne a doplníte
ho veľmi krátkou a voliteľnou pulznou kontrolou (jedna či dve otázky) častejšie
ako včasné varovanie bez toho, aby ste zakaždým žiadali rovnakú hĺbku
zapojenia.

## Otázky na diskusiu s vaším tímom

1. **Používame overený nástroj prieskumu, alebo otázky, ktoré sme si vymysleli
   sami bez dôkazu, že naozaj merajú spokojnosť či vyhorenie?** Ak váš
   súčasný prieskum vznikol náhodne, zvážte, či by prispôsobenie zavedeného
   nástroja, napríklad Maslach Burnout Inventory, neprinieslo dôveryhodnejšie
   údaje.

2. **Vieme poctivo zaručiť anonymitu vrátane malých tímov, kde by sa vzory
   odpovedí inak dali odvodiť?** Prejdite skutočné nástroje a prax agregácie
   prieskumu a overte, či by odhodlaný manažér v praxi nedokázal odvodiť
   odpovede jednotlivca, aj keď podľa politiky by nemal.

3. **Videli sme niekedy, že údaje o spokojnosti predznamenali nárast
   fluktuácie alebo problém s kvalitou, ktorý sa neskôr ukázal v iných
   metrikách?** Porovnajte históriu prieskumov s údajmi o fluktuácii a
   incidentoch a pozrite sa, či je spätne viditeľný vzor predbiehajúceho
   ukazovateľa. Ak ste to nikdy neoverili, už to samo stojí za diskusiu.

4. **Rozlišujeme v prieskume všeobecnú spokojnosť od konkrétneho rizika
   vyhorenia, alebo sa spoliehame na jednu zmiešanú otázku?** Tím môže vyzerať
   v poriadku pri všeobecnej spokojnosti a pod ňou ukazovať skutočné varovné
   signály vyhorenia; overte, či by váš súčasný nástroj tento rozdiel vôbec
   zachytil.

5. **Použili sa niekedy údaje o spokojnosti, hoci neformálne, na porovnávanie
   či zoraďovanie tímov?** Tento posun k hodnotiacemu použitiu znehodnotí
   nástroj takmer okamžite, pretože respondenti menia odpovede, keď tušia
   súťažný dôsledok.

6. **Aká je naša skutočná návratnosť a čo by nám hovorila jej klesajúca
   hodnota?** Klesajúca návratnosť v po sebe idúcich prieskumoch je sama
   signálom, často rozrušujúcej sa dôvery v proces či únavy z prieskumov, a
   zaslúži si samostatné skúmanie namiesto odbavenia ako nepríjemnosti zberu
   údajov.

## Pohľad podľa sektorov

**Startup.** Pri hŕstke ľudí môžu formálne anonymné prieskumy pôsobiť zbytočne
a priamy rozhovor často vynesie problémy so spokojnosťou rýchlejšie než
štvrťročný nástroj. Riziko je, že zakladateľ si pomýli absenciu sťažností s
absenciou problému; zaveďte hoci aj ľahkú anonymnú kontrolu, keď tím prerastie
veľkosť, pri ktorej sa všetci denne rozprávajú.

**Malá firma.** Jednoduchý bezplatný či lacný anonymný nástroj prieskumu,
vykonávaný štvrťročne s krátkym prispôsobeným súborom overených otázok, je
dosiahnuteľný aj bez vyhradenej funkcie analytiky ľudí. Odolajte pokušeniu
preskočiť záruky anonymity, lebo tím pôsobí súdržne; práve táto blízkosť
sťažuje priame vyslovenie úprimnej negatívnej spätnej väzby.

**Podnik.** Infraštruktúra prieskumov v tomto rozsahu potrebuje skutočnú
investíciu: poriadny nástroj od tretej strany, politiku minimálnej veľkosti
skupiny pri agregácii a jasnú a dôsledne oznamovanú politiku
nehodnotiaceho použitia. Prínos je úmerne väčší, pretože zachytenie trendu
vyhorenia v organizácii s veľkým počtom ľudí skôr, než povedie k fluktuácii,
chráni oveľa väčší objem inštitucionálnych znalostí.

**Štát.** Tlak na udržanie ľudí pre platové obmedzenia verejného sektora robí
tento rozmer strategicky dôležitým, nie voliteľným. Údaje o pohode môžu priamo
zdôvodniť rozpočtové požiadavky na nepeňažné investície do udržania
(nástroje, chránený čas, riadenie záťaže), ktoré samotné obmedzenia
odmeňovania nedokážu vyriešiť, za predpokladu, že samotný zber údajov je dosť
dôveryhodný, aby sa dal s istotou citovať.

## Príklady

**Podnik.** Platformový tím firmy cloudovej infraštruktúry vyše roka dosahoval
dobré skóre všeobecnej spokojnosti, kým otázka špecifická pre vyhorenie,
prispôsobená z podškály emocionálneho vyčerpania Maslach Burnout Inventory,
ukazovala stály pokles v štyroch po sebe idúcich štvrťrokoch. Vedenie, ktoré
najprv chcelo obavu odbiť, lebo číslo všeobecnej spokojnosti vyzeralo v
poriadku, po druhom štvrťroku poklesu preskúmalo vec ďalej a zistilo, že tím
takmer rok po zmrazení náboru niesol neudržateľnú pohotovostnú záťaž (téma
6.3). Obnovenie primeraného obsadenia pohotovosti trend vyhorenia do dvoch
štvrťrokov zvrátilo dávno predtým, než sa zmenil na nárast fluktuácie, o
ktorom údaje firmy ukazovali, že je typickým následkom tohto vzoru.

**Štát.** IT agentúra štátnej vlády, ktorá dlhodobo ťažko súťažila so
súkromnými zamestnávateľmi v platoch, použila údaje z prieskumu pohody práve na
vybudovanie rozpočtového prípadu pre politiku chráneného času sústredenia
namiesto zvýšenia platu, ktoré si zabezpečiť nevedela. Prieskum ukázal, že
najsilnejšími predpovedačmi úmyslu odísť u respondentov, ktorí uviedli, že si
aktívne hľadajú prácu, sú frekvencia prerušení a zaťaženie poradami, nie
odmeňovanie. Výsledná politika, ktorá vyhradila dva neprerušované popoludňajšie
bloky týždenne na sústredenú inžiniersku prácu, korelovala s merateľným
zlepšením skóre spokojnosti aj dobrovoľného udržania ľudí v nasledujúcom roku
za zlomok nákladov, ktoré by si vyžiadalo konkurenčné zvýšenie platu.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom priameho merania spokojnosti a pohody je včasné varovanie:
organizácia, ktorá zachytí trend vyhorenia celý rok pred tým, než sa zmení na
fluktuáciu, môže zasiahnuť za zlomok nákladov na nábor a zapracovanie náhrady,
ktorej zvyčajne trvá mesiace dosiahnuť plnú produktivitu aj po nástupe.
Dobrovoľný odchod skúseného inžiniera stojí organizáciu oveľa viac než
infraštruktúra prieskumu, ktorá mohla varovanie poskytnúť.

Celkové náklady vlastníctva zahŕňajú nástroje prieskumu, disciplínu zaručovať a
udržiavať skutočnú anonymitu a organizačný záväzok konať podľa toho, čo údaje
ukazujú, namiesto ich zbierania a ignorovania nepríjemných výsledkov. Tento
posledný náklad, ochota konať, je často skutočným úzkym hrdlom, nie samotné
meranie; prieskum, ktorý odhalí problém, ktorý nikto nerieši, rozrušuje dôveru
v nástroj rovnako isto ako porušená záruka anonymity.

## Antivzory a úskalia

- **Náhodné neoverené otázky prieskumu:** vytvárajú údaje nejasnej
  spoľahlivosti.
- **Slabé alebo porušené záruky anonymity:** zničia úprimnosť odpovedí aj
  dôveru v nástroj, často natrvalo.
- **Reakcia na jedinú hodnotu namiesto sledovania trendu:** prehnane reaguje
  na šum alebo prehliadne skutočný pomalý pokles.
- **Zmiešavanie všeobecnej spokojnosti s otázkami o vyhorení:** môže skryť
  skutočný varovný signál vo vnútri priemeru, ktorý vyzerá v poriadku.
- **Používanie údajov o spokojnosti na zoraďovanie či porovnávanie tímov:**
  hodnotiaci posun, ktorý znehodnocuje úprimné odpovede.
- **Zbieranie údajov bez konania na nepríjemnom výsledku:** rozrušuje dôveru v
  prieskum rovnako dôkladne ako porušený sľub anonymity.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Spokojnosť a pohoda sa vôbec nemerajú, alebo len
  cez neformálny neštruktúrovaný rozhovor.
- **Úroveň 2, Rozvoj:** Existuje náhodný prieskum bez overenia, dôsledného
  rytmu či silnej záruky anonymity.
- **Úroveň 3, Štandardizácia:** Overený či prispôsobený nástroj prieskumu beží
  v dôslednom rytme so silnou a oznámenou zárukou anonymity v celej
  organizácii.
- **Úroveň 4, Riadenie:** Trendy sa aktívne sledujú v po sebe idúcich cykloch,
  signály špecifické pre vyhorenie sa odlišujú od všeobecnej spokojnosti a
  organizácia má zdokumentovaný proces konania pri varovných signáloch.
- **Úroveň 5, Orchestrácia:** Údaje o pohode priamo formujú plánovanie
  pracovnej sily a investície do udržania, opatrne potvrdzované objektívnymi
  signálmi, a organizácia vie ukázať konkrétne zásahy, ktoré nameraný pokles
  zvrátili skôr, než sa stal fluktuáciou či problémom kvality.

## Námety na diskusiu

1. Obstál by náš súčasný nástroj prieskumu pri skúmaní ako skutočne anonymný?
2. Predpovedal niekedy trend spokojnosti či vyhorenia problém, ktorý sa neskôr ukázal inde?
3. Aký je náš proces konania na výsledku prieskumu, ktorý nechceme počuť?
4. Rozlišujeme dnes v meraní riziko vyhorenia od všeobecnej spokojnosti?
5. Ktorú nepeňažnú investíciu by dnes najlepšie zdôvodnili naše údaje o pohode?

## Hlavné poznatky

- Na spokojnosť a pohodu sa treba **priamo opýtať**; tento rozmer žiadna
  systémová telemetria nepozoruje.
- Kde sa dá, použite **overený nástroj** a zaručte skutočnú a dobre oznámenú
  **anonymitu**.
- Tento rozmer je **predbiehajúcim ukazovateľom** fluktuácie a problémov s
  kvalitou, ktoré by sa inak ukázali oveľa neskôr a drahšie.
- Odlíšte **všeobecnú spokojnosť od konkrétneho rizika vyhorenia** a sledujte
  **trend v čase**, nie jedinú hodnotu.
- Tieto údaje nikdy nepoužívajte na **zoraďovanie či porovnávanie tímov**; tento
  posun znehodnotí úprimné odpovede takmer okamžite.

## Odkazy a ďalšie čítanie

- Maslach, Christina, and Susan E. Jackson, *Maslach Burnout Inventory*
  (overený a široko používaný nástroj na meranie vyhorenia v troch
  rozmeroch).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink
  (výskum motivácie a spokojnosti relevantný pre návrh prieskumov).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve
  Wellbeing*, by Christina Maslach and Michael P. Leiter (organizačné príčiny
  a zásahy pri vyhorení).
