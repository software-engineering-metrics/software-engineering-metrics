# 1.1 Prečo merať softvérové inžinierstvo

## Prehľad a motivácia

Softvérové inžinierstvo sa bráni meraniu spôsobom, akým sa mu nebráni
výroba. Výrobná linka produkuje rovnaké kusy, takže ich počítanie vám povie
niečo skutočné. Softvérová práca vytvára jedinečné artefakty pri neustále sa
meniacich požiadavkách, takže naivný počet commitov, riadkov či uzavretých
ticketov vám o dodanej hodnote nepovie takmer nič. V medzere medzi
náročnosťou merania softvérovej práce a veľmi skutočnou potrebou vedieť, či
sa jej darí, žije celá táto kniha. Táto téma je o tom, ako tú medzeru
poctivo preklenúť: nie predstieraním, že softvérová práca sa dá počítať ako
súčiastky, ale presným pomenovaním toho, čo meranie pre inžiniersku
organizáciu dokáže a čo nie.

Meranie existuje na to, aby odpovedalo na otázky, na ktoré organizácia inak
nedokáže odpovedať s istotou: zrýchľuje sa naše dodávanie alebo spomaľuje,
zlepšuje sa kvalita alebo upadá, vyhárajú inžinieri, vypláca sa táto
investícia. Bez metrík na tieto otázky odpovedá ten, kto v miestnosti hovorí
najsebavedomejšie, zvyčajne najskúsenejší alebo najpresvedčivejší človek, a
tá odpoveď je často nesprávna. Tímy [softvérového inžinierstva](https://en.wikipedia.org/wiki/Software_engineering),
ktoré meranie preskočia, sa nevyhnú posudzovaniu vlastného výkonu. Len ho
posudzujú podľa pocitov, anekdot a skreslenia nedávnosťou namiesto dôkazov.

Pre veľké tímy to prestáva byť príjemným doplnkom a stáva sa štrukturálnou
potrebou. Šesťčlenný tím môže zdieľať predstavu o tom, ako sa veci majú,
prostredníctvom každodenných rozhovorov. Oddelenie so šesťsto ľuďmi
rozptýlenými naprieč časovými pásmami a obchodnými jednotkami to nedokáže.
V takom rozsahu je spoločný a dôveryhodný súbor čísel jedinou praktickou
náhradou za neformálny prehľad, ktorý má malý tím zadarmo. Vedenie podniku
potrebuje metriky na rozdelenie investícií medzi desiatky tímov, ktoré
súťažia o rovnaký rozpočet. Štátne inžinierske organizácie potrebujú
metriky, aby parlamentu a verejnosti preukázali, že pridelené prostriedky
priniesli skutočnú schopnosť, nie len aktivitu. V oboch prostrediach „tvrdo
sme pracovali“ nie je dôkaz; obhájiteľné číslo áno.

## Kľúčové zásady

- **Merajte, aby ste sa učili, nie aby ste súdili.** Hlavným účelom
  inžinierskej metriky je informovať rozhodnutie, nie bodovať človeka či tím.
- **Číslo bez priradeného rozhodnutia je dekorácia.** Ak by žiadna hodnota
  metriky nezmenila to, čo urobíte ďalej, na dashboard nepatrí.
- **Meranie je prostriedok, nie cieľ.** Cieľom je lepší softvér, dodávaný
  spoľahlivejšie, udržateľným tímom. Metriky existujú len na to, aby tomuto
  cieľu slúžili.
- **Každá metrika niečo stojí.** Inštrumentácia, čas na vyhodnocovanie a
  riziko skreslenia správania z témy 1.2 majú svoju cenu. Metrika si ju musí
  zaslúžiť späť.
- **Aj mlčanie je rozhodnutie.** Voľba niečo nemerať je voľba s dôsledkami,
  nie neutrálny predvolený stav.

## Odporúčania

### Začnite rozhodnutím, nie dashboardom

Skôr než čokoľvek inštrumentujete, pomenujte rozhodnutie, ktoré metrika
podporí. „Chceme vedieť, či naša nová nasadzovacia pipeline znížila počet
incidentov“ je otázka v tvare rozhodnutia; „sledujme všetko, čo nástroj dokáže
exportovať“ nie je. Postup odzadu od rozhodnutia udržiava súbor metrík malý a
každú dlaždicu obhájiteľnú, keď sa niekto opýta, prečo existuje. Ak neviete
pomenovať rozhodnutie, ktoré by metrika informovala, zatiaľ ju nestavajte.
Téma 1.3 ide hlbšie do verzie tejto disciplíny zameranej na výsledky pred
výstupmi.

### Oddeľte diagnostické použitie od hodnotiaceho

Metrika použitá na diagnostiku systémového problému (prečo nám rastie lead
time) sa správa úplne inak než tá istá metrika použitá na hodnotenie človeka
alebo tímu (kto má najhorší lead time). Prvé pozýva k skúmaniu a zlepšovaniu.
Druhé pozýva k zatajovaniu a obchádzaniu, pretože číslo teraz nesie reputačný
alebo finančný dôsledok. Výslovne a písomne rozhodnite, na aké použitie je
metrika určená, a nikdy nenechajte diagnostickú metriku skĺznuť do
hodnotiaceho použitia bez zámerného prehodnotenia rizika. Toto rozlíšenie sa
v knihe neustále vracia a je formalizované v časti o necieľoch v charte
metrík opísanej v téme 1.4.

### Berte meranie ako hypotézu, nie ako fakt

Metrika je zástupný ukazovateľ niečoho, na čom vám skutočne záleží, nie tá
vec sama. Frekvencia nasadzovania zastupuje schopnosť dodávať, nie je to
samotná schopnosť dodávať. Každú metriku berte ako priebežne testovanú
hypotézu: stále toto číslo sleduje to, na čom nám záleží, alebo sa svet
posunul a zástupný ukazovateľ zaostal? Vracajte sa k tejto otázke v pevnom
rytme namiesto predpokladu, že metrika dobre zvolená pred dvoma rokmi je
dobre zvolená aj dnes, najmä keď sa mení náradie, štruktúra tímu alebo
(pozri časť 7) povaha samotnej práce.

### Zviditeľnite absenciu merania

Vo veľkých organizáciách nie je najrizikovejšou medzerou zlá metrika, ale
oblasť, ktorú nikto nemeria vôbec, pretože sa ťažko inštrumentuje:
skúsenosť vývojárov, trenie zo závislostí medzi tímami, erózia
inštitucionálnych znalostí. Tieto medzery výslovne pomenujte v charte metrík
namiesto toho, aby ostali neviditeľné. Organizácia, ktorá vie, čo nemeria a
prečo, je na tom oveľa lepšie než tá, ktorá potichu zabudla, že tieto oblasti
existujú.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Rozsiahla inštrumentácia, veľa metrík | Široký prehľad, menej slepých miest | Únava z dashboardov, väčší priestor na obchádzanie, vyššie náklady na údržbu |
| Minimálne metriky riadené rozhodnutiami | Sústredenie, nízka réžia, každá metrika obhájiteľná | Riziko prehliadnutia vznikajúceho problému mimo vybraného súboru |
| Metriky iba na diagnostiku | Podporuje poctivé hlásenie a skúmanie | Vedenie ich môže aj tak neformálne používať na hodnotenie |
| Metriky viazané na individuálne hodnotenie | Pôsobí zodpovedne, ľahko sa vysvetľuje vedeniu | Silný podnet na obchádzanie; poškodzuje dôveru; zvyčajne meria nesprávnu vec |

Hlavným napätím je **pokrytie verzus sústredenie**, ktoré ešte vyostruje
**diagnostika verzus posudzovanie**. Pri príliš malom počte metrík vzniknú
slepé miesta, ktoré sa prejavia až ako kríza; pri príliš veľkom počte nikto
nedokáže konať na žiadnej z nich a každá, ktorej priradíte hodnotiacu váhu,
pozýva k skresleniu. Vyriešte to tak, že začnete minimálne a od rozhodnutí,
pridáte metriku len vtedy, keď ju potrebuje konkrétne pomenované rozhodnutie,
a hranicu čisto diagnostického použitia výslovne chránite v práci na správe z
témy 1.4 namiesto toho, aby sa potichu rozplynula.

## Otázky na diskusiu s vaším tímom

1. **Pri každej metrike na našom aktuálnom dashboarde: aké rozhodnutie by
   spustila dobrá a aké zlá hodnota?** Ak obe hodnoty vedú k rovnakému kroku
   alebo k žiadnemu, metrika je dekorácia. Prejdite dashboard dlaždicu po
   dlaždici a pri každej si vynúťte poctivú odpoveď. Toto cvičenie bežne na
   jedno posedenie zmenší nafúknutý dashboard na polovicu, pretože väčšina
   rozrastania pochádza z metrík, ktoré nikto nikdy neodstráni, nie z
   metrík, ktoré niekto zámerne pridal z dôvodu, ktorý stále platí.

2. **Ktoré z našich metrík sa používajú diagnosticky a ktoré sa potichu
   stali hodnotiacimi?** Metrika postavená na pochopenie systémového
   obmedzenia môže skĺznuť k porovnávaniu tímov alebo jednotlivcov bez toho,
   aby to niekto zámerne rozhodol, často cez poznámku na porade, z ktorej sa
   stane zvyk. Keď k tomu dôjde, číslo prestáva byť dôveryhodné, pretože
   ľudia majú teraz dôvod, aby vyzeralo dobre, a nie aby bolo presné.
   Zapíšte zamýšľané použitie každej metriky a porovnajte ho so skutočnou
   praxou.

3. **Čo nemeriame preto, že sa to ťažko inštrumentuje, a čo nás táto medzera
   stojí?** Najnebezpečnejšie slepé miesta sú tie, ktoré sa na dashboard
   nikdy nedostanú práve preto, že sa bránia jednoduchému meraniu: trenie zo
   závislostí medzi tímami, erózia inštitucionálnych znalostí alebo tiché
   hromadenie krehkých obchádzok. Prineste zoznam vecí, ktorých sa všetci v
   súkromí obávajú, ale nikto ich nesleduje, a buďte úprimní v tom, prečo.

4. **Keby sme túto metriku zajtra zmazali, kto by si to všimol a čo by
   stratil?** Metrika, ktorá by nikomu nechýbala, neinformuje žiadne
   rozhodnutie. Táto otázka odhalí dlaždice na okrasu, ktoré prežívajú len
   zo zotrvačnosti. Pre veľkú organizáciu s desiatkami tímových dashboardov
   je toto prerezávanie rovnako dôležité ako disciplína pri pridávaní nových
   metrík.

5. **Koľko nás každá metrika na dashboarde skutočne stojí na vytvorení a
   údržbe vrátane inžinierskeho času na inštrumentáciu?** Metriky nie sú
   zadarmo. Pipeline, dashboardy aj čas na diskusiu o čísle majú opakujúce
   sa náklady, ktoré sa ľahko podcenia, lebo sú rozložené do množstva malých
   úloh a nie do jednej viditeľnej položky. Prineste skutočné úsilie na
   inštrumentáciu a údržbu a porovnajte ho s hodnotou pre rozhodovanie z
   otázky 1.

6. **Kde sa meranie stalo náhradou za úsudok a kde sa úsudok stal náhradou za
   meranie?** Obe zlyhania sú skutočné. Tím, ktorý prenechá každé rozhodnutie
   dashboardu, stráca kontextový úsudok, ktorý zachytí to, čo číslu uniká;
   tím, ktorý ignoruje dostupné údaje v prospech najhlasnejšieho hlasu v
   miestnosti, opakuje práve problém, ktorým sa táto téma začína. Cieľom sú
   metriky, ktoré úsudok informujú, nie ho nahrádzajú.

## Pohľad podľa sektorov

**Startup.** Pri hŕstke inžinierov sa väčšine toho, pred čím táto téma
varuje, posunu k hodnotiacemu použitiu, slepým miestam a nafúknutým
dashboardom, dá ľahko vyhnúť jednoducho preto, že sa všetci denne rozprávajú.
Riziko je opačné: úplne preskočiť meranie, pretože sa javí ako réžia, ktorú
si tím nemôže dovoliť. Vyberte dve alebo tri otázky v tvare rozhodnutia
(dodávame dosť rýchlo, drží sa kvalita) a inštrumentujte len tie.

**Malá firma.** Bez vyhradeného platformového alebo dátového tímu sa oprite o
to, čo už vaše existujúce nástroje hlásia, namiesto budovania vlastnej
inštrumentácie. Dashboard platobného procesora, metriky odozvy nástroja
podpory a história buildov vášho poskytovateľa CI zvyčajne pokryjú
najdôležitejšie rozhodnutia. Odolajte pokušeniu kúpiť si vyhradenú platformu
na inžiniersku analytiku skôr, než preukážete, že budete konať podľa toho, čo
vám povie.

**Podnik.** Hlavným rizikom sú metriky, ktoré potichu skĺzavajú od
diagnostiky k hodnoteniu, ako sa zhŕňajú cez vrstvy manažmentu, a
dashboardy, ktoré rastú nabaľovaním, pretože nikto nemá za úlohu ich
prerezávať. Správa (téma 1.4) v takom rozsahu nie je voliteľná. Zjednoťte
definície naprieč obchodnými jednotkami a zabudujte pravidelnú kontrolu
vyraďovania do samotného programu metrík.

**Štát.** Metriky tu často nesú zákonnú alebo rozpočtovú váhu, čo zvyšuje aj
hodnotu toho, aby boli správne, aj cenu chýb. Číslo predložené parlamentu
alebo dozornému orgánu potrebuje zdokumentovanú metodiku, stabilnú definíciu
naprieč vykazovacími obdobiami a úprimnosť o svojich obmedzeniach. Vetu „toto
zatiaľ nemeriame“ berte ako odpoveď, ktorú možno budete musieť obhájiť, nie
ako súkromné zlyhanie, ktoré treba skryť.

## Príklady

**Podnik.** Inžinierska organizácia globálnej poisťovne narástla na viac než
šesťdesiat scrumových tímov, každý s vlastným neformálnym dashboardom, z
ktorých žiadny nebol porovnateľný s iným. Vedenie nedokázalo odpovedať na
základnú otázku: ktorá z našich desiatich strategických investícií do
platforiem skutočne prináša rýchlejší softvér. Riešením neboli ďalšie
metriky, ale menej a lepších: organizácia definovala spoločné jadro metrík
DORA riadené rozhodnutiami (téma 2.10), počítané všade rovnako z tých istých
údajov pipeline, vyradila štyridsať tímových dashboardov a do dvoch štvrťrokov
dokázala konečne porovnávať oblasti investícií na spoločnom základe.

**Štát.** Tím digitálnych služieb národného daňového úradu dostal od
dozorného výboru za úlohu preukázať návratnosť viacročného modernizačného
programu. Existujúce metriky tímu boli čisto interné a založené na aktivite:
dokončené story pointy, uzavreté šprinty. Nič z toho neodpovedalo na skutočnú
otázku výboru. Tím namiesto toho vytvoril malý súbor metrík výsledkov,
mediánový čas vyriešenia problému s podaním občana, mieru využívania
digitálneho kanála a mieru uniknutých chýb v novom systéme, a štvrťročne ich
vykazoval so zdokumentovanou metodikou. Otázky výboru sa presunuli od
„dokážte, že pracujete“ k „ako to zopakujeme v ďalšom úrade“, čo je presne
výsledok, ktorý má dobre zvolený súbor metrík priniesť.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zámerného merania je kvalita rozhodnutí. Organizácia, ktorá dokáže s
dôkazmi povedať „po investícii do platformy sa náš lead time zlepšil o 30 %“,
môže túto investíciu obhájiť, zopakovať, čo fungovalo, a zastaviť to, čo
nefungovalo. Organizácia spoliehajúca sa na anekdoty nič z toho nedokáže s
istotou a skončí pri opakovanom prejednávaní tých istých sporov v každom
rozpočtovom cykle, pretože nikto nevie ukázať na číslo, ktorému veria obe
strany.

Nákladom merania nie je dashboard. Je to priebežná disciplína:
inštrumentácia, údržba definícií a pravidelné prerezávanie, ktoré táto téma
odporúča. Tieto celkové náklady vlastníctva sú skutočné, ale skromné v
porovnaní s cenou alternatívy, ktorou je veľká organizácia, ktorá robí
technologické rozhodnutia za milióny dolárov podľa toho, kto v miestnosti
argumentoval najpresvedčivejšie. Návratom programu metrík nie sú metriky
samy, ale rozhodnutia, ktoré vďaka nim vyjdú lepšie.

## Antivzory a úskalia

- **Meranie všetkého, čo nástroj exportuje:** mení dashboard na šum a pozýva
  k obchádzaniu na obrovskej ploche bez zodpovedajúcej hodnoty pre
  rozhodovanie.
- **Metriky bez pomenovaného rozhodnutia:** dekorácia, ktorá stojí údržbu a
  nikomu nepovie nič použiteľné.
- **Tichý posun od diagnostického k hodnotiacemu použitiu:** najrýchlejší
  spôsob, ako zničiť dôveru v číslo.
- **Brať metriku ako fakt, nie ako hypotézu:** zástupný ukazovateľ, ktorý bol
  správny pred dvoma rokmi, môže byť dnes nesprávny a nikto to nekontroluje.
- **Zamieňať absenciu zlého čísla za prítomnosť dobrého:** metrika, na ktorú
  sa nikdy nepozriete, vám nemôže povedať, že je niečo zle.
- **Budovanie meracej schopnosti skôr, než sa rozhodne, čo rozhodovať:**
  inštrumentácia hľadajúca otázku mrhá skutočným inžinierskym časom.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky, ak vôbec existujú, sú náhodné, osobné pre
  toho, kto ich postavil, a nikto nevie povedať, aké rozhodnutie
  informujú.
- **Úroveň 2, Rozvoj:** Pre niektoré tímy existuje základný súbor metrík,
  väčšinou skopírovaný z rámca alebo z predvolieb nástroja bez jasnej väzby
  na rozhodnutie.
- **Úroveň 3, Štandardizácia:** Každá sledovaná metrika má zdokumentovaný účel
  a výslovnú klasifikáciu diagnostická verzus hodnotiaca, uplatňovanú
  dôsledne v celej organizácii.
- **Úroveň 4, Riadenie:** Metriky sa v pevnom rytme posudzujú voči
  rozhodnutiam, ktoré informujú; metriky, ktoré si prestali zarábať na
  miesto, sa vyraďujú a celý súbor sa hodnotí podľa nákladov aj hodnoty.
- **Úroveň 5, Orchestrácia:** Meranie je živá schopnosť: organizácia bežne
  identifikuje vlastné slepé miesta, testuje, či jej zástupné ukazovatele
  stále sledujú realitu, a k samotnému programu metrík pristupuje ako k
  niečomu, čo treba zlepšovať, nie len udržiavať.

## Námety na diskusiu

1. Ktorú metriku na našom dashboarde by sme dnes najťažšie obhájili, keby sa niekto opýtal?
2. Aké rozhodnutie sme v poslednom štvrťroku prijali na základe metriky, nie názoru?
3. Kde v našej organizácii sa diagnostická metrika potichu stala hodnotiacou?
4. Čo sa bojíme merať a prečo?
5. Keby náš program metrík zajtra zmizol, ktoré rozhodnutia by sa zhoršili?

## Hlavné poznatky

- Meranie existuje, aby slúžilo **rozhodnutiam**, nie samo pre seba; metrika
  bez priradeného rozhodnutia je dekorácia.
- **Diagnostické** použitie držte písomne oddelené od **hodnotiaceho** a
  sledujte tichý posun medzi nimi.
- Každú metriku berte ako **hypotézu** o tom, čo predstavuje, nie ako hotový
  fakt, a pravidelne sa k nej vracajte.
- Mlčanie, voľba niečo nemerať, je samo rozhodnutím s dôsledkami;
  zviditeľnite slepé miesta.
- Celkové náklady programu metrík sú skutočné; výslovne ich zvážte voči
  hodnote pre rozhodovanie, ktorú každá metrika prináša.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (výskumný základ merania inžinierstva založeného
  na výsledkoch).
- *How to Measure Anything*, by Douglas W. Hubbard (všeobecný rámec na
  kvantifikáciu vecí, ktoré sa zdajú nemerateľné).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (základná analýza dysfunkcie, ktorú meranie môže do organizácie vniesť).
- *Thinking, Fast and Slow*, by Daniel Kahneman (kognitívne skreslenia, pre
  ktoré je neopretý úsudok nespoľahlivou náhradou merania).
- Program DevOps Research and Assessment (DORA) od Googlu, [dora.dev](https://dora.dev/)
  (priebežný výskum State of DevOps, o ktorý sa táto kniha opiera).
