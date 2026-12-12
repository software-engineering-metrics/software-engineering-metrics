# 7.2 Meranie vývoja softvéru s pomocou AI

## Prehľad a motivácia

Téma 7.1 vysvetlila, prečo viaceré existujúce metriky pri vývoji s pomocou AI
už spoľahlivo nemerajú to, čo merali. Táto téma je o tom, čo merať namiesto
toho: ako so skutočnými dôkazmi, nie z dojmu či marketingu dodávateľa, zistiť,
či AI asistencia pri kóde vašej organizácii naozaj pomáha a o koľko. Je to
skutočne dôležitá otázka so skutočnými rozpočtovými dôsledkami, licencie
nástrojov AI predstavujú skutočný priebežný náklad, disciplína jednotkovej
ekonomiky z témy 5.4 sa uplatňuje priamo, a organizácia, ktorá na ňu nevie
odpovedať s dôkazmi, buď preplácá nástroj, ktorý nepomáha, alebo málo investuje
do toho, ktorý pomáha.

Prístup tejto témy priamo čerpá zo zásady výsledkov pred výstupmi z témy 1.3,
teraz uplatnenej konkrétne na hodnotenie nástrojov AI. Naivný a najbežnejší
prístup meria vývoj s pomocou AI objemom výstupu, vygenerované riadky kódu,
prijaté návrhy, úspora času na úlohu podľa hlásenia vývojárov, teda presne
metriky, o ktorých téma 7.1 varovala, že sú tomuto posunu vystavené najviac.
Dôslednejší prístup odporúčaný touto témou meria výsledky: skrátila AI
asistencia skutočne cycle time bez zhoršenia kvality, skrátila čas venovaný
skutočne málo hodnotnej opakujúcej sa práci a uvoľnila kapacitu na hodnotnejšiu
prácu a merateľne ovplyvnila obchodné a produktové výsledky z časti 5.

Pre veľké tímy správne meranie určuje, či sa rozhodnutia o investíciách do
nástrojov AI prijímajú na základe dôkazov, alebo tvrdení dodávateľov a
organizačnej zotrvačnosti. Podniky vyjednávajúce rozsiahle zmluvy na nástroje
AI potrebujú skutočné dôkazy o hodnote na zdôvodnenie výdavkov a férové
porovnanie konkurenčných nástrojov; štátne organizácie, ktoré často čelia
osobitnému skúmaniu technologických výdavkov, potrebujú dôslednú a
obhájiteľnú metodiku hodnotenia skôr, než vyčlenia verejné prostriedky na
rozsiahle zavedenie nástrojov AI.

## Kľúčové zásady

- **AI asistenciu merajte výsledkom, nie objemom výstupu ani štatistikami
  používania od dodávateľa.** Disciplína témy 1.3 tu platí naplno.
- **Kde sa dá, použite skutočnú [porovnávaciu skupinu](https://en.wikipedia.org/wiki/Treatment_and_control_groups),** nie len porovnanie
  pred a po, ktoré by mohol skresliť rastúci celoodvetvový základ.
- **Úspora času z vlastného hlásenia je sama slabým signálom.** Spárujte ju s
  objektívnymi údajmi o cycle time a kvalite.
- **Merajte úplné náklady vrátane času revízie a opráv,** nie len rýchlosť
  generovania.
- **Rôzne úlohy a rôzni inžinieri môžu z AI asistencie vidieť veľmi rozdielnu
  hodnotu.** Vyhnite sa jedinému zmiešanému celoorganizačnému číslu, ktoré túto
  rôznorodosť skrýva.

## Odporúčania

### Vytvorte skutočné porovnanie, nie len snímku pred a po

Kde sa dá, porovnávajte výsledky skupiny s AI asistenciou a porovnateľnej
skupiny bez nej v tom istom období namiesto porovnávania len vlastných čísel
pred a po, ktoré nevedia odlíšiť účinok AI asistencie od akejkoľvek inej
súbežnej zmeny (priamo tu platí opatrnosť pred skresľujúcimi premennými z témy
1.6). Kde je skutočná porovnávacia skupina nepraktická, porovnávajte aspoň s
dlhším historickým základom (regulačný diagram podľa témy 1.6) namiesto jedinej
snímky pred a po, zraniteľnej voči regresii k priemeru či nesúvisiacim
súbežným zmenám.

### Cycle time a kvalitu merajte spolu, nikdy samotné tvrdenie o rýchlosti

Priamo uplatnite disciplínu tém 2.6 a 2.10: sledujte, či práca s pomocou AI
prechádza fázami cycle time rýchlejšie a zároveň či sa miera neúspešných zmien
alebo uniknutých chýb (téma 5.1) tejto práce nehýbe zlým smerom. Skutočný zisk
produktivity ukazuje rýchlejší cycle time so stabilnou či lepšou kvalitou;
falošný zisk ukazuje rýchlejší cycle time s horšou kvalitou, presne ten obchod,
pred ktorým varovala téma 7.1, odhalený tu rovnakou disciplínou párovaných
metrík, akú táto kniha uplatňuje všade.

### Do účtovania úplných nákladov zahrňte čas revízie a opráv

Kód vygenerovaný AI, ktorý sa vytvorí rýchlejšie, ale reviduje pomalšie alebo
po počiatočnom vygenerovaní vyžaduje viac opráv a prepracovania, nemusí po
zmeraní celej pipeline ukázať žiadne čisté skrátenie cycle time, hoci
počiatočné vygenerovanie kódu pôsobilo na jednotlivého inžiniera dramaticky
rýchlejšie. Merajte celý reťazec cycle time (téma 2.6), nie len fázu
programovania, aby ste to zachytili poctivo namiesto prisudzovania zásluh AI
asistencii na základe pociťovaného, ale neúplného dojmu rýchlosti.

### Úsporu času z vlastného hlásenia berte ako východiskovú hypotézu, nie záver

Hlásenie vývojára „toto mi ušetrilo hodinu“ je užitočné ako počiatočný signál a
kvalitatívny kontext (platí tu aj spojený kvantitatívno-kvalitatívny prístup
témy 5.3), ale podlieha tým istým skresleniam zapamätania a žiaducosti, pred
ktorými téma 1.5 varuje pri akýchkoľvek údajoch z vlastného hlásenia, a
nehovorí nič o následných nákladoch na revíziu a opravy. Vlastné hlásenie
použite na vytvorenie hypotéz o tom, kde AI asistencia pomáha najviac, a pred
pevným záverom tieto hypotézy overte voči objektívnym údajom o cycle time a
kvalite.

### Meranie segmentujte podľa typu úlohy a vyhnite sa jedinému zmiešanému číslu

AI asistencia pri kóde pravdepodobne prináša veľmi rozdielnu hodnotu pri
šablónových dobre pochopených úlohách a pri skutočne nových zložitých
problémoch. Merajte a vykazujte podľa kategórie úloh namiesto jediného
zmiešaného celoorganizačného priemeru, ktorý môže skryť, že asistencia v jednej
kategórii prináša silnú hodnotu a v inej malú alebo dokonca zápornú, informáciu,
ktorú by zmiešané číslo úplne zakrylo.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Len úspora času z vlastného hlásenia | Rýchle, ľahko sa zbiera | Slabý signál; podlieha skresleniu; ignoruje následné náklady na revíziu |
| Len porovnanie pred a po | Jednoducho sa nastaví | Skreslené akoukoľvek súbežnou zmenou či celoodvetvovým trendom |
| Skutočná porovnávacia skupina | Najsilnejšie, najobhájiteľnejšie dôkazy | Ťažšie zariadiť; pri plošnom zavedení nemusí byť realizovateľná |
| Meranie výsledkov segmentované podľa úloh | Odhaľuje, kde sa hodnota skutočne sústreďuje | Vyžaduje podrobnejšie sledovanie a kategorizáciu |

Hlavným napätím je **dôslednosť merania verzus praktická realizovateľnosť**.
Skutočná kontrolovaná porovnávacia skupina je najsilnejším dôkazom, ale často
je nepraktická, keď sa nástroj zaviedol v celej organizácii bez ponechanej
kontrolnej skupiny; dojmy z vlastného hlásenia sú rýchle a ľahké, ale samy
slabé. Napätie vyriešte tak, že použijete najsilnejší porovnávací dizajn, aký
vaše skutočné zavedenie dovoľuje, skutočnú kontrolnú skupinu v ranej pilotnej
fáze, ak je to možné, inak historický regulačný diagram, a vlastné hlásenie
budete brať ako nástroj tvorby hypotéz namiesto posledného slova bez ohľadu na
to, ktorý dizajn nakoniec použijete.

## Otázky na diskusiu s vaším tímom

1. **Mali sme, alebo by sme ešte mohli vytvoriť, skutočnú porovnávaciu skupinu
   na hodnotenie zavedenia nástrojov AI, alebo sa spoliehame úplne na porovnanie
   pred a po?** Ak sa skutočná porovnávacia skupina nikdy nezaviedla,
   prediskutujte, či by historický regulačný diagram mohol stále poskytnúť
   primerane dôslednú alternatívu.

2. **Zmerali sme pri práci s pomocou AI cycle time a kvalitu spolu, alebo máme
   len tvrdenie o rýchlosti bez zodpovedajúcej kontroly kvality?** Vytiahnite
   akékoľvek existujúce údaje a overte toto konkrétne párovanie; ak neexistuje,
   táto medzera je najvyššou prioritou opravy tejto témy.

3. **Zahŕňa naše meranie cycle time pri práci s pomocou AI čas revízie a opráv,
   alebo len krok počiatočného generovania?** Tvrdenie o rýchlosti založené len
   na čase generovania bez následných nákladov na revíziu hrozí pascou
   neúplného účtovania, pred ktorou táto téma priamo varuje.

4. **Aké tvrdenia o úspore času z vlastného hlásenia sme zozbierali a overili
   sme niektoré voči objektívnym údajom?** Vyberte konkrétne často opakované
   tvrdenie a overte, či ho objektívne údaje naozaj podporujú.

5. **Zlučuje naše súčasné meranie všetky typy úloh do jedného čísla, alebo
   vieme, ktoré konkrétne kategórie práce vidia najsilnejšiu hodnotu AI
   asistencie?** Ak zlučuje, prediskutujte, čo by mohol rozpis podľa úloh
   odhaliť, čo súčasné číslo skrýva.

6. **Keby sme dnes museli pred skeptickým finančným zainteresovaným obhájiť
   investíciu do nástrojov AI dôkazmi, nie dojmom, čo by sme mu v skutočnosti
   dokázali ukázať?** Táto konkrétna skúška odhaľuje medzeru medzi tým, čo
   organizácia o hodnote AI asistencie verí, a tým, čo vie preukázať dôkazmi.

## Pohľad podľa sektorov

**Startup.** Formálna štúdia s porovnávacou skupinou je v malom rozsahu
zvyčajne nepraktická, ale aj jednoduchý poctivý pohľad na cycle time a mieru
chýb pred a po namiesto spoliehania sa čisto na to, o koľko rýchlejšia práca
pôsobí, dáva zmysluplne spoľahlivejší signál než samotný dojem.

**Malá firma.** Meracie úsilie najprv sústreďte na najhodnotnejšiu a
najopakovanejšiu kategóriu úloh, kde bude hodnota AI asistencie
najpravdepodobnejšie jasná a merateľná, namiesto pokusu o komplexné hodnotenie
všetkých druhov práce, ktoré váš malý tím robí.

**Podnik.** Skutočné kontrolované porovnanie počas ranej pilotnej fázy pred
plošným zavedením v celej organizácii je tu často dosiahnuteľné a oplatí sa ho
zámerne zariadiť, pretože dáva oveľa obhájiteľnejšie dôkazy pre veľké
investičné rozhodnutie o nástrojoch, ktoré po úspešnom pilote zvyčajne
nasleduje.

**Štát.** Rozhodnutia o verejných technologických výdavkoch vrátane
obstarávania nástrojov AI často čelia osobitnému skúmaniu a môžu vyžadovať
formálne zdôvodnenie nákladov a prínosov (téma 5.5). Meraciu disciplínu
odporúčanú touto témou zabudujte do každej pilotnej fázy od začiatku, pretože
dôsledná zdokumentovaná metodika hodnotenia výrazne posilňuje prípadný argument
za financovanie či obstarávanie.

## Príklady

**Podnik.** Softvérová firma zaviedla AI asistenta na písanie kódu pre polovicu
inžinierskych tímov ako zámerný pilot a druhú polovicu jeden štvrťrok pred
plošným zavedením ponechala ako porovnávaciu skupinu. Pilotná skupina ukázala
skutočné štatisticky zmysluplné skrátenie cycle time pri dobre vymedzených
šablónových úlohách, ale žiadne merateľné zlepšenie a mierne zvýšený počet
iterácií revízie (téma 2.9) pri zložitej novej architektonickej práci. Toto
zistenie segmentované podľa úloh, viditeľné len vďaka skutočnému porovnávaciemu
dizajnu a rozpisu kategórií úloh, viedlo firmu k tomu, že komunikáciu a
školenie pri zavádzaní AI asistencie cielene nasmerovala na kategórie úloh, kde
preukázateľne pomáhala, namiesto jej predkladania ako rovnomerného zvýšenia
produktivity vo všetkej práci.

**Štát.** Federálna agentúra pilotujúca AI asistenciu pri kóde pre podmnožinu
tímov modernizačného programu sa najprv spoliehala na prieskumy úspory času z
vlastného hlásenia, ktoré ukázali nadšené a jednotne kladné odpovede. Následná
objektívna analýza porovnávajúca cycle time a mieru uniknutých chýb pilotných
tímov a porovnateľnej nepilotnej kohorty pracujúcej na podobných súčastiach
systému zistila, že objektívne skrátenie cycle time je skutočné, ale citeľne
menšie, než naznačovali odhady z vlastného hlásenia, a identifikovala mierny,
ale skutočný nárast času revízie, ktorý vyvažoval časť zisku v rýchlosti
generovania, zistenie, ktoré údaje z vlastného hlásenia úplne minuli. Tento
presnejší obraz založený na dôkazoch priamo informoval skromnejší a
obhájiteľnejší obchodný prípad pre pokračujúce a rozšírené obstarávanie
nástroja.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dôsledného merania vývoja s pomocou AI sú sebaisté investičné
rozhodnutia založené na dôkazoch: organizácia, ktorá presne vie, kde AI
asistencia skutočne pomáha, ju tam môže rozširovať a vyhnúť sa preplácaniu
licencií v kategóriách úloh, kde prináša málo, presne ten poznatok o
segmentácii úloh, ktorý ukazuje príklad softvérovej firmy vyššie. Priamo to
súvisí s jednotkovou ekonomikou z témy 5.4 a disciplínou ROI z témy 5.5,
pretože náklady na nástroje AI, často licencované na miesto, potrebujú rovnako
dôsledné zaobchádzanie s nákladmi a prínosmi, aké táto kniha uplatňuje na
akúkoľvek inú veľkú inžiniersku investíciu.

Celkové náklady vlastníctva sú analytické úsilie vytvárať skutočné porovnania,
merať úplný cycle time vrátane revízie a opráv a segmentovať podľa typu úlohy,
čo je viac práce než prijatie štatistík od dodávateľa či dojmov z vlastného
hlásenia na slovo. To úsilie je priamo opodstatnené rozsahom nákladov na
licencie nástrojov AI vo veľkej organizácii a rizikom slabo podloženého,
drahého celoorganizačného záväzku na základe dojmu, nie údajov.

## Antivzory a úskalia

- **Meranie AI asistencie iba objemom výstupu či štatistikami používania od
  dodávateľa:** priamo opakuje hlavné varovanie témy 7.1.
- **Úplné spoliehanie sa na úsporu času z vlastného hlásenia:** slabý signál
  zraniteľný voči skresleniu a slepý voči následným nákladom na revíziu a
  opravy.
- **Meranie len kroku rýchlosti generovania bez úplného cycle time:** vytvára
  neúplné a potenciálne zavádzajúce účtovanie skutočného účinku na
  produktivitu.
- **Vykazovanie jediného zmiešaného celoorganizačného čísla:** skrýva skutočné
  rozdiely v hodnote medzi kategóriami úloh.
- **Žiadna porovnávacia skupina ani historický základ:** nedá sa odlíšiť
  skutočný účinok AI asistencie od akejkoľvek inej súbežnej zmeny.
- **Brať nadšený výsledok prieskumu z vlastného hlásenia ako postačujúci dôkaz
  pre veľké investičné rozhodnutie:** hrozí presne tá medzera, ktorú federálna
  agentúra vyššie objavila až po vybudovaní dôslednejšieho porovnania.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Hodnota vývoja s pomocou AI sa posudzuje, ak vôbec,
  len z dojmov z vlastného hlásenia a štatistík od dodávateľa.
- **Úroveň 2, Rozvoj:** Existujú niektoré údaje o cycle time či kvalite, ale
  chýba skutočná porovnávacia skupina či historický základ a analýza podľa
  úloh.
- **Úroveň 3, Štandardizácia:** Skutočný porovnávací dizajn (kontrolná skupina
  či historický základ) s párovaným meraním cycle time a kvality sa dôsledne
  uplatňuje so segmentáciou podľa typu úlohy.
- **Úroveň 4, Riadenie:** Sleduje sa úplný cycle time vrátane času revízie a
  opráv; tvrdenia z vlastného hlásenia sa systematicky overujú voči
  objektívnym údajom.
- **Úroveň 5, Orchestrácia:** Organizácia má zrelé porozumenie založené na
  dôkazoch o tom, kde presne AI asistencia skutočne pomáha, ktoré informuje
  cielené zavádzanie, investície do školenia a obstarávacie rozhodnutia s
  preukázateľnou obhájiteľnou návratnosťou.

## Námety na diskusiu

1. Aké skutočné porovnanie, ak nejaké, máme pre súčasné zavedenie nástrojov AI?
2. Zmerali sme cycle time a kvalitu spolu, alebo len tvrdenie o rýchlosti?
3. Ktoré tvrdenie o AI asistencii z vlastného hlásenia by sme mali overiť voči objektívnym údajom?
4. Ktorá konkrétna kategória úloh u nás ukazuje najsilnejší dôkaz skutočnej hodnoty AI asistencie?
5. Vedeli by sme dnes obhájiť investíciu do nástrojov AI dôkazmi pred skeptickým finančným zainteresovaným?

## Hlavné poznatky

- Vývoj s pomocou AI merajte **výsledkom**, nie objemom výstupu ani
  štatistikami používania od dodávateľa.
- Použite **skutočnú porovnávaciu skupinu alebo historický základ**, nie len
  snímku pred a po zraniteľnú voči skresleniam.
- Merajte **cycle time a kvalitu spolu** vrátane celej pipeline, času revízie a
  opráv, nie len rýchlosť generovania.
- **Úsporu času z vlastného hlásenia berte ako hypotézu**, nie záver, a overte
  ju voči objektívnym údajom.
- **Segmentujte podľa typu úlohy**; jediné zmiešané číslo skrýva, kde sa hodnota
  skutočne sústreďuje a kde nie.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (disciplína merania výsledkov, ktorú táto téma
  uplatňuje na hodnotenie nástrojov AI).
- Výskum GitHub o párovom programovaní s AI a produktivite vývojárov
  (empirický výskum výsledkov vývoja s pomocou AI v odvetvovom rozsahu).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021) (viacrozmerová disciplína merania, ktorú
  táto téma uplatňuje na konkrétnu novú kategóriu nástrojov).
- *How to Measure Anything*, by Douglas W. Hubbard (konštrukcia obhájiteľných
  porovnaní a vyčíslenie hodnoty pri skutočnej neistote).
