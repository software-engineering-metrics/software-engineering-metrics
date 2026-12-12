# 3.5 Metriky komunikácie a spolupráce

## Prehľad a motivácia

**Komunikácia a spolupráca**, písmeno C v SPACE (téma 3.1), meria, ako
informácie skutočne prúdia medzi ľuďmi a tímami: ako ľahko sa nájde
dokumentácia, ako rovnomerne sa v tíme šíria znalosti, ako dobre sa
koordinujú závislosti medzi tímami a ako sa noví členovia tímu zapájajú do
toku spoločného porozumenia. Tento rozmer býva z piatich najmenej
inštrumentovaný práve preto, že sa ťažšie pozoruje než údaje o dodávaní a je
menej osobný než údaje o spokojnosti, a táto medzera je chyba, pretože
zlyhania tu sú často koreňovou príčinou problémov, ktoré sa nesprávne
pripísané ukazujú vo všetkých ostatných rozmeroch.

Rastúca miera neúspešných zmien (téma 2.10), ktorá vyzerá ako problém s
testovaním, je niekedy v skutočnosti problémom komunikácie: tím nevedel o
zmene v závislosti, kým sa v produkcii nepokazila. Klesajúci trend
spokojnosti (téma 3.2), ktorý vyzerá ako problém so záťažou, je niekedy v
skutočnosti problémom izolácie: inžinier bol potichu vylúčený z rozhovorov, v
ktorých sa rozhoduje. Hlavným argumentom tejto témy je, že komunikácia a
spolupráca si zaslúžia priame meranie práve preto, že ich zlyhania sa maskujú
ako iné problémy, a tím, ktorý sa naháňa za nesprávnou koreňovou príčinou,
premrhá skutočné úsilie na oprave nesprávnej veci.

Pre veľké tímy sa tento rozmer udržiava štrukturálne ťažšie práve vtedy, keď
sa stáva dôležitejším. Koordinácia päťčlenného tímu sa deje každodennou
blízkosťou a takmer nepotrebuje zámerné meranie; organizácia s päťsto ľuďmi
rozptýlenými naprieč časovými pásmami a obchodnými jednotkami závisí od
dokumentácie, jej vyhľadateľnosti a mechanizmov koordinácie medzi tímami,
ktoré treba zámerne navrhnúť a aktívne monitorovať, pretože neformálne
kanály, ktoré fungovali v malom, jednoducho tak ďaleko nesiahajú.

## Kľúčové zásady

- **Zlyhania komunikácie sa často maskujú ako iné problémy.** Problém s
  kvalitou či spokojnosťou môže mať koreň v spolupráci.
- **Tento rozmer sa najťažšie inštrumentuje automaticky** a je pokušenie ho
  úplne preskočiť; tomuto pokušeniu zámerne odolajte.
- **Sústredenie znalostí je merateľné riziko, nie len vágna obava.** Sledujte,
  ako úzko sa drží kritická znalosť.
- **Trenie zo závislostí medzi tímami býva pre zainteresované tímy
  neviditeľné,** kým ho niekto priamo nezmeria.
- **Rýchlosť zapracovania je priamym a merateľným zástupným ukazovateľom toho,
  ako dobre v organizácii skutočne prúdi spoločné porozumenie.**

## Odporúčania

### Sústredenie znalostí merajte priamo

Sledujte, koľko ľudí dokáže kompetentne revidovať, upraviť či prevádzkovať
každú kritickú súčasť systému: súčasť s jediným kvalifikovaným človekom má
**[bus factor](https://en.wikipedia.org/wiki/Bus_factor)** jeden, čo je vážne a často neviditeľné riziko (téma o
udržiavaní dlhodobo žijúcich systémov v sesterskej knihe
`software-engineering-guide` to rozoberá podrobnejšie). Údaje o autorstve zo
správy verzií spolu so záznamami o pohotovostnej rotácii dokážu toto
sústredenie vyniesť automaticky: hľadajte súčasti, kde jeden autor alebo jeden
pohotovostný pracovník zodpovedá za neúmerný podiel zmien či reakcií na
incidenty za zmysluplné obdobie.

### Trenie zo závislostí medzi tímami merajte priamym signálom

Sledujte, ako dlho trvá požiadavka medzi tímami, potrebná zmena API,
aktualizácia spoločnej knižnice, koordinované vydanie, od vznesenia po
vyriešenie, v duchu podobnom rozkladu cycle time z témy 2.6, no uplatnenom
výslovne na koordináciu medzi tímami, nie vnútri tímu. Tím, ktorý sústavne
týždne čaká na závislosť, ktorú vlastní iný tím, má problém so spoluprácou,
ktorý sa čisto neukáže vo vlastných metrikách dodávania ani jedného z nich.

### Ako signál používajte vyhľadateľnosť dokumentácie, nie len jej existenciu

Wiki plná zastaraných alebo nenájditeľných stránok nie je dôkazom dobrej
komunikácie len preto, že obsah technicky niekde existuje. Kde sa dá,
sledujte, ako často sa dokumentácia skutočne otvára, ako často nový člen tímu
hlási, že nenašiel odpoveď, ktorú potreboval, alebo ako často sa tá istá
otázka opakuje v chate, pretože zdokumentovaná odpoveď sa nedala nájsť.
Priamo to prepája kvalitu dokumentácie (téma 4.6) so starosťami o spoluprácu v
tomto rozmere.

### Čas zapracovania do produktívneho príspevku sledujte ako priamy zástupný ukazovateľ

Čas od nástupu nového člena tímu po jeho prvý zmysluplný samostatný príspevok
je silným a praktickým zástupným ukazovateľom toho, ako dobre v organizácii
skutočne prúdi spoločné porozumenie: tím, kde znalosti žijú výlučne v
hlavách ľudí, zapracúva pomaly a nepredvídateľne; tím so skutočne dobrou
dokumentáciou, jasným vlastníctvom a dostupným mentorovaním zapracúva
rýchlejšie a dôslednejšie. Túto metriku sledujte výslovne a dlhý či veľmi
premenlivý čas zapracovania berte ako signál spolupráce, nie len ako starosť
personálneho oddelenia.

### Skutočné komunikačné siete pravidelne mapujte, nie len organizačné schémy

Organizačná schéma opisuje, kto sa komu má zodpovedať; zriedka opisuje, kto s
kým v skutočnosti hovorí, aby sa práca urobila. Pravidelná ľahká analýza
komunikačných vzorov, sietí revízií kódu (kto reviduje koho prácu) či
prekryvov účasti na poradách dokáže odhaliť skutočnú štruktúru spolupráce,
ktorá sa od formálnej schémy výrazne líši, a často vynáša neformálne úzke
hrdlo (jeden človek, cez ktorého všetci idú) alebo izolovanú bunku (podtím,
ktorý sa odsunul z širšieho toku informácií), ktoré by inak ostali
neviditeľné.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadne priame meranie spolupráce | Nízka réžia | Koreňové príčiny sa pripisujú iným rozmerom; riziká ostávajú neviditeľné |
| Sledovanie sústredenia znalostí | Priamo vynáša skutočné a vážne riziko (bus factor) | Vyžaduje spájanie údajov z viacerých systémov (správa verzií, pohotovosť) |
| Sledovanie trenia zo závislostí medzi tímami | Odhalí problémy koordinácie neviditeľné vnútri jednotlivých tímov | Potrebuje zámernú inštrumentáciu; z existujúcich nástrojov nevzíde samo |
| Mapovanie komunikačnej siete | Odhalí skutočnú neformálnu štruktúru za organizačnou schémou | Môže pôsobiť vtieravo, ak sa s ňou nezaobchádza s rovnakou starostlivosťou ako s údajmi o spokojnosti |

Hlavným napätím je **náročnosť inštrumentácie verzus diagnostická hodnota**.
Tento rozmer sa naozaj ťažšie meria automaticky než dodávanie či aktivita, a
práve táto ťažkosť je dôvodom, prečo ho mnohé organizácie preskakujú, hoci
jeho zlyhania sú často skrytou koreňovou príčinou problémov pripisovaných iným
rozmerom. Napätie vyriešte tak, že začnete s najhodnotnejšími a
najzvládnuteľnejšími signálmi, sústredením znalostí a trením zo závislostí
medzi tímami, ktoré sa dajú z veľkej časti odvodiť z existujúcich údajov zo
správy verzií a sledovania úloh, skôr než sa pokúsite o ambicióznejšiu analýzu
komunikačnej siete.

## Otázky na diskusiu s vaším tímom

1. **Poznáme bus factor každej kritickej súčasti systému, alebo sa to dozvieme
   až tvrdou cestou, keď jediný človek, ktorý jej rozumie, nebude dostupný?**
   Vytiahnite údaje zo správy verzií a pohotovosti pre najkritickejšie systémy
   a poctivo overte, ako sústredená je znalosť.

2. **Ako dlho trvá typická požiadavka závislosti medzi tímami, a všimol by si
   toto trenie niektorý z oboch tímov bez zámerného merania?** Vyberte nedávnu
   závislosť medzi tímami a sledujte jej skutočný časový priebeh; odpoveď býva
   dlhšia a pre zainteresovaných menej viditeľná, než ktorýkoľvek tím
   predpokladal.

3. **Keď sme nedávno mali problém s kvalitou či spokojnosťou, mohlo byť
   súčasťou skutočnej koreňovej príčiny zlyhanie komunikácie či spolupráce?**
   Vráťte sa k nedávnemu incidentu či prepadu spokojnosti a túto otázku sa
   výslovne opýtajte namiesto prijatia prvého a zjavnejšieho vysvetlenia.

4. **Ako dlho trvá novému členovi tímu urobiť prvý zmysluplný samostatný
   príspevok a ako veľmi sa tento čas medzi ľuďmi líši?** Dlhý či veľmi
   premenlivý čas zapracovania je priamym a merateľným príznakom toho, ako
   dobre vo vašom tíme skutočne prúdi spoločné porozumenie.

5. **Zodpovedá naša neformálna komunikačná sieť formálnej organizačnej
   schéme, alebo vzniklo skryté úzke hrdlo či izolovaná bunka, ktorú nikto
   nepomenoval?** Ak ste sa na to nikdy priamo nepozreli, už samotná táto
   absencia stojí za diskusiu.

6. **Je naša dokumentácia naozaj vyhľadateľná, alebo len existuje niekde, kde
   sa ťažko hľadá?** Opýtajte sa nedávno nastúpeného člena tímu alebo sami
   zámerne skúste odpovedať na skutočnú otázku iba zo zdokumentovaných zdrojov
   a pozrite sa, ako tá skúsenosť dopadne.

## Pohľad podľa sektorov

**Startup.** V malom tíme komunikácia prebieha prirodzene cez blízkosť a
denné rozhovory a formálne meranie zvyčajne netreba. Rizikom, na ktoré si
treba dať pozor, je nebezpečné sústredenie bus factoru, keď tím prerastie
veľkosť, pri ktorej neformálne prenikanie znalostí ešte dosiahne všetkých,
často okolo ôsmich až dvanástich ľudí.

**Malá firma.** Jednoduchý, pravidelný a úprimný rozhovor, „kto je jediný,
kto tomuto systému rozumie“, často vynesie najkritickejšie riziká sústredenia
znalostí bez formálnej inštrumentácie. Ako prvé zdokumentujte dve či tri
najkrehkejšie a najsústredenejšie oblasti.

**Podnik.** Trenie zo závislostí medzi tímami aj sústredenie znalostí sa tu
zle škálujú, pretože viac tímov znamená väčší povrch koordinácie a viac
kritických systémov, ktoré môžu skončiť u zmenšujúcej sa skupiny skúsených
odborníkov. Investujte zámerne do inštrumentácie, ktorú táto téma odporúča,
pretože neformálny prehľad organizáciu v takom rozsahu skutočne nepokryje.

**Štát.** Dlhožijúce systémy a dlhé pracovné pomery bežné vo verejnej správe
môžu vytvárať vážne riziko bus factoru skryté za zdanlivou stabilitou,
pretože systém, ktorý desať rokov nezmenil ruky, môže úplne závisieť od
jedného či dvoch ľudí pred odchodom do dôchodku. Meranie sústredenia znalostí
berte ako otázku kontinuity prevádzky, nie len ako inžiniersku jemnosť.

## Príklady

**Podnik.** Platformový tím logistickej firmy zistil až po kritickom incidente
počas dovolenky kľúčového inžiniera, že jadrový smerovací algoritmus má
faktický bus factor jeden: história správy verzií ukázala, že jediný človek
napísal vyše 90 % nedávnych zmien súčasti, a záznam pohotovosti ukázal, že
ten istý človek za predchádzajúce dva roky osobne riešil každý súvisiaci
incident. Tím zaviedol zámerný program šírenia znalostí, párové sedenia a
striedanie vlastníctva súvisiacich incidentov a následná analýza o osem
mesiacov ukázala, že bus factor stúpol na štyri, pričom pôvodný inžinier bol
uvoľnený na novú prácu s väčšou pákou namiesto toho, aby ostal trvalým
jediným bodom zlyhania.

**Štát.** Inžiniersky tím štátneho úradu sociálnych dávok po opakovaných
neformálne postrehnutých zdržaniach v spoločnej službe overovania nároku po
prvýkrát zmeral trenie zo závislostí medzi tímami. Údaje ukázali, že
mediánové čakanie na zmenu závislosti od tímu spoločnej služby je jedenásť
dní, oveľa viac, než ktorýkoľvek tím pri neformálnej otázke predpokladal, a
koreňovou príčinou bol nejasný a nezdokumentovaný proces požiadaviek, nie
nedostatok kapacity. Zverejnenie jasného a jednoduchého procesu požiadaviek a
záväzného cieľa času odozvy spoločnej služby za štvrťrok znížilo mediánové
čakanie pod dva dni bez potreby ďalších ľudí.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom priameho merania komunikácie a spolupráce je zachytenie koreňových
príčin, ktoré ostatné rozmery pripisujú nesprávne: problém s kvalitou, ktorý
vyzerá ako medzera v testoch, ale je v skutočnosti zlyhaním komunikácie,
mrhá úsilím, keď ho tím skúša opraviť pridaním testov namiesto opravy
koordinačného zlyhania. Príklad s bus factorom vyššie ukazuje najvýraznejšiu
podobu tohto návratu: organizácia, ktorá proaktívne objaví a opraví vážne
riziko sústredenia znalostí, sa vyhne katastrofálnej cene jeho objavenia počas
skutočnej krízy, keď jediný človek, ktorý kritickému systému rozumel, naozaj
nie je dostupný.

Celkové náklady vlastníctva sú najmä námaha s inštrumentáciou, spájanie údajov
zo správy verzií, pohotovosti a sledovania úloh spôsobmi, ktoré nie sú
automatické od začiatku, plus pravidelná disciplína výslovne preverovať
sústredenie znalostí a trenie zo závislostí. Ten náklad je skromný v porovnaní
s cenou skutočnej krízy bus factoru alebo chronického neriešeného zlyhania
koordinácie medzi tímami.

## Antivzory a úskalia

- **Preskočenie tohto rozmeru, lebo sa ťažko inštrumentuje automaticky:**
  nechá koreňové príčiny nesprávne pripísané iným, ľahšie merateľným
  rozmerom.
- **Brať organizačnú schému ako presný obraz skutočných komunikačných
  vzorov:** často nesprávne a práve v tej medzere žijú skryté úzke hrdlá.
- **Ignorovanie bus factoru, kým objavenie nevynúti kríza:**
  najškodlivejší režim zlyhania, pred ktorým táto téma varuje.
- **Predpoklad, že existencia dokumentácie znamená jej užitočnosť:** zastaraný
  alebo nenájditeľný obsah má malú skutočnú komunikačnú hodnotu.
- **Meranie trenia medzi tímami bez konania na jasnej a opraviteľnej
  koreňovej príčine po jej zistení:** premrhá diagnostickú investíciu.
- **Brať pomalé a premenlivé zapracovanie čisto ako personálnu záležitosť
  namiesto signálu inžinierskej spolupráce:** prehliadne skutočne užitočný
  merateľný zástupný ukazovateľ.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Komunikácia a spolupráca sa vôbec nemerajú; bus
  factor a trenie medzi tímami sa objavia až v kríze.
- **Úroveň 2, Rozvoj:** Existuje určité neformálne povedomie o sústredení
  znalostí, ale chýba dôsledné meranie či proaktívne skúmanie.
- **Úroveň 3, Štandardizácia:** Bus factor a trenie zo závislostí medzi tímami
  sa dôsledne merajú pre kritické systémy a spoločné služby v celej
  organizácii.
- **Úroveň 4, Riadenie:** Mapovanie komunikačnej siete pravidelne odhaľuje
  skryté úzke hrdlá a izolované bunky a čas zapracovania sa sleduje ako priamy
  zástupný ukazovateľ zdravia spoločného porozumenia.
- **Úroveň 5, Orchestrácia:** Organizácia proaktívne znižuje riziko sústredenia
  znalostí a trenie medzi tímami skôr, než spôsobia incidenty, a vie ukázať
  konkrétne zásahy, zámerné šírenie znalostí, vyjasnené procesy závislostí,
  ktoré tento rozmer merateľne zlepšili.

## Námety na diskusiu

1. Aký je poctivo bus factor nášho jediného najkritickejšieho systému?
2. Ktorá závislosť medzi tímami spôsobila za posledný štvrťrok najväčšie trenie a zmerali sme ju?
3. Našiel by nový člen tímu našu dokumentáciu, alebo by len zistil, že niekde technicky existuje?
4. Zodpovedá naša neformálna komunikačná sieť organizačnej schéme?
5. Ktorý problém s kvalitou či spokojnosťou môže mať v skutočnosti koreň v spolupráci, ktorý sme nepreskúmali?

## Hlavné poznatky

- Zlyhania komunikácie a spolupráce sa často **maskujú ako iné problémy**;
  koreňová príčina pripísaná nesprávnemu rozmeru mrhá úsilím.
- **Sústredenie znalostí (bus factor)** sledujte priamo z údajov zo správy
  verzií a pohotovosti, namiesto čakania, kým ho odhalí kríza.
- **Trenie zo závislostí medzi tímami** merajte výslovne; pre zainteresované
  tímy býva neviditeľné, kým sa nezmeria.
- **Čas zapracovania do produktívneho príspevku** používajte ako priamy a
  praktický zástupný ukazovateľ toho, ako dobre prúdi spoločné porozumenie.
- Pravidelne mapujte **skutočné komunikačné siete**, pretože sa od formálnej
  organizačnej schémy často výrazne líšia.

## Odkazy a ďalšie čítanie

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (spôsoby interakcie
  tímov a návrh závislostí medzi tímami).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (neformálne komunikačné štruktúry a ich vplyv na produktivitu).
- Conway, Melvin E., "How Do Committees Invent?" (1968): pôvod Conwayovho
  zákona o vzťahu medzi komunikačnou a systémovou štruktúrou.
