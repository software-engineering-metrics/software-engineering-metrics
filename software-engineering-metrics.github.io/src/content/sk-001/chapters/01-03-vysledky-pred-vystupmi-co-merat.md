# 1.3 Výsledky pred výstupmi: výber toho, čo merať

## Prehľad a motivácia

Každá inžinierska metrika patrí do jednej z troch kategórií a ich zámena je
druhým najčastejším zlyhaním v tejto knihe, hneď po úplnom ignorovaní
[Goodhartovho zákona](https://en.wikipedia.org/wiki/Goodhart%27s_law).
**Vstupná metrika** meria vynaložené úsilie: inžinierske hodiny, vynaložené
peniaze, prisľúbené story pointy. **Metrika výstupu** meria, čo systém
vyprodukoval: dodané funkcie, zlúčené pull requesty, uzavreté tickety.
**Metrika výsledku** meria zmenu, na ktorej skutočne záležalo: udržané
príjmy, predídené incidenty, čas ušetrený používateľovi. Tímy tiahnu k
vstupom a výstupom, pretože sa ľahko počítajú a sú plne pod ich kontrolou.
Hodnota je však takmer vždy vo výsledkoch, ktoré sa objavujú pomalšie, merajú
sa hlučnejšie a ťažšie sa pripisujú práci jedného tímu.

Táto téma je o tom, ako tejto príťažlivosti zámerne odolať. Dashboard
postavený čisto na vstupoch a výstupoch môže pôsobiť pôsobivo zaneprázdnene a
pritom neprinášať žiadnu skutočnú hodnotu: tím môže dodať desiatky funkcií,
ktoré nikto nepoužíva, uzavrieť stovky ticketov, ktoré sa o týždeň znovu
otvoria, alebo trafiť každý odhad story pointov, kým skutočné výsledky
produktu, udržanie, spokojnosť, príjmy, stagnujú alebo klesajú. Na
dashboarde orientovanom iba na výstupy sa nič z toho neprejaví ako problém,
pretože nie je stavaný na to, aby to videl.

V podnikovom a štátnom meradle toto rozlíšenie určuje, či vedenie dokáže
rozoznať produktívny tím od tímu, ktorý je len aktívny. Divízia môže roky
vykazovať vynikajúce čísla výstupov, dodané funkcie, uzavreté šprinty, kým
výsledok, na ktorom investorovi alebo parlamentu skutočne záleží, udržané
príjmy či kratšie čakanie občanov, pod povrchom potichu upadá. „Dodali sme
roadmapu“ nie je to isté tvrdenie ako „roadmapa veci zlepšila“, a len súbor
metrík zameraný na výsledky dokáže tieto dve rozlíšiť.

## Kľúčové zásady

- **Vstupy a výstupy sú zástupné ukazovatele; výsledky sú vec sama.** Súbor
  metrík nakloňte k výsledkom všade, kde sa k nim dostanete.
- **Ľahkosť merania nie je dôvodom niečo merať.** Najľahšie sa počítajú
  zvyčajne vstupy a výstupy, nie preto, že by na nich záležalo najviac, ale
  preto, že sa mechanicky ľahko zachytávajú.
- **Pripisovanie sťažuje sa, čím viac sa blížite k výsledkom.** Tento
  kompromis prijmite zámerne namiesto ústupu k výstupom preto, že výsledky
  sa ťažšie pripisujú.
- **Tím ovláda svoje vstupy a výstupy, výsledky iba ovplyvňuje.** Podľa toho
  navrhnite zodpovednosť: tímy nech zodpovedajú za to, čo skutočne ovládajú,
  a výsledky sledujte ako spoločné signály naprieč tímami.
- **Jedna polárka výsledku s malým súborom hnacích faktorov porazí stenu
  dlaždíc výstupov.** Pokrytie má vychádzať zo štruktúry, nie z objemu
  dashboardu.

## Odporúčania

### Zatrieďte každú metriku skôr, než ju prijmete

Pri každej kandidátskej metrike sa opýtajte, do ktorej z troch kategórií
patrí. „Pull requesty zlúčené za týždeň“ je výstup. „Percento zlúčených pull
requestov, ktoré do týždňa spôsobili produkčný incident“ je bližšie k
výsledku, pretože meria dôsledok, nie objem. Toto zatriedenie trvá tridsať
sekúnd a malo by byť povinné pred pridaním metriky na akýkoľvek tímový či
organizačný dashboard, pretože je to najrýchlejší spôsob, ako zachytiť
dashboard, ktorý sa potichu plní ľahko počítateľnými výstupmi a verí, že
meria hodnotu.

### Postavte strom metrík pod jedným výsledkom

Nesledujte plochý zoznam. Usporiadajte metriky do **stromu metrík** (niekedy
nazývaného strom KPI): hlavná metrika výsledku rozložená na hnacie faktory,
ktoré ju príčinne alebo matematicky napájajú, až po operačné ukazovatele
výstupov a vstupov, ktoré jednotlivé tímy skutočne vlastnia. Keď sa pohne
hlavný výsledok, strom vám povie, ktorý faktor na nižšej úrovni skúmať, a
zmení „číslo klesá“ na „príčinou je tento konkrétny krok v pipeline“.
Pomenujte na vrchole jedinú **polárkovú metriku** všade, kde to vaša oblasť
umožňuje: ukazovateľ, ktorý najlepšie zachytáva dodanú hodnotu, frekvencia
nasadzovania spárovaná s mierou neúspešných zmien pre platformový tím alebo
týždenné aktívne používanie jadrovej funkcie pre produktový tím.

### Vážte výsledky pri vyhodnocovaní, nie len na dashboarde

Strom metrík je len taký dobrý, ako sa používa v praxi. Na hodnoteniach
šprintov, štvrťročných obchodných poradách a v správach pre vedenie začínajte
číslom na úrovni výsledku a metriky výstupov a vstupov pod ním používajte len
na vysvetlenie pohybu, nie ako náhradu. Tím, ktorý oznámi „tento šprint sme
uzavreli 40 ticketov“ bez akéhokoľvek kontextu výsledkov, vám nepovedal nič o
tom, či práca mala význam; tím, ktorý oznámi „uniknuté chyby klesli o 30 % a
toto je investícia do testovania, ktorá to spôsobila“, vám povedal niečo
skutočné.

### Prijmite pomalšiu spätnú väzbu metrík výsledkov a spárujte ich s rýchlejšími
predbiehajúcimi ukazovateľmi

Metriky výsledkov často zaostávajú: potvrdzujú výsledok až po dosť dlhom čase
na istotu. Toto oneskorenie je skutočný náklad, pretože spomaľuje učenie.
Spárujte každú metriku výsledku aspoň s jedným predbiehajúcim ukazovateľom,
metrikou, ktorá sa pohne skôr a výsledok predpovedá, aby tím mohol
korigovať kurz skôr, než príde pomalé a smerodajné číslo. Frekvencia
nasadzovania je predbiehajúci ukazovateľ pre výsledky dodávania; rastúci trend
uniknutých chýb je predbiehajúci ukazovateľ blížiaceho sa problému so
spoľahlivosťou. Predbiehajúce ukazovatele používajte na skoré konanie a
zaostávajúce metriky výsledkov na potvrdenie, že ste mali pravdu.

## Kompromisy: výhody a nevýhody

| Kategória | Výhody | Nevýhody |
| --- | --- | --- |
| Vstupné metriky | Plne pod kontrolou tímu, ľahko sa počítajú | Najslabšia väzba na skutočnú hodnotu; ľahko sa obchádzajú objemom |
| Metriky výstupov | Ľahko sa počítajú, jasné vlastníctvo, rýchla spätná väzba | Odmeňujú aktivitu pred dopadom; môžu rásť, kým hodnota klesá |
| Metriky výsledkov | Priamo odrážajú, na čom záleží; ťažko sa lacno obchádzajú | Pomalé, hlučné a ťažko pripísateľné jednému tímu |
| Štruktúra stromu metrík | Prepája dennú prácu so strategickou hodnotou; pomáha pri diagnostike | Vyžaduje skutočnú analytickú prácu na správne zostavenie a údržbu |

Hlavným napätím je **ovládateľnosť verzus hodnota**. Vstupy a výstupy sú plne
pod kontrolou tímu, preto je lákavé tímy za ne brať na zodpovednosť; výsledky
nesú hodnotu, ale sú len čiastočne pod vplyvom jediného tímu, pretože aj dobrá
funkcia môže zlyhať z dôvodov mimo inžinierstva. Vyriešte to tak, že tímy
budú zodpovedať za vstupy a výstupy, ktoré plne ovládajú, a výsledky budete
sledovať ako spoločné signály, ktoré vlastní celá organizácia a sú prepojené
výslovným stromom metrík, nie ako nevysvetlenú medzeru medzi „urobili sme
prácu“ a „pomohlo to“.

## Otázky na diskusiu s vaším tímom

1. **Je každá metrika na našom dashboarde vstup, výstup alebo výsledok, a
   rozpráva rovnováha medzi nimi poctivý príbeh?** Väčšina dashboardov sa pri
   poctivom audite ukáže ako takmer celá zo vstupov a výstupov, pretože tie
   nástroje vykazujú predvolene. Zatrieďte každú dlaždicu a spočítajte
   rozdelenie; dashboard bez jedinej dlaždice výsledkov meria aktivitu a
   prezentuje ju ako výkon.

2. **Aká je naša jedna polárková metrika výsledku a vieme ju sledovať cez
   strom metrík až k niečomu, čo každý tím skutočne vlastní?** Bez tejto
   spojovacej štruktúry pohyblivé hlavné číslo nedá žiadnu nápovedu, kde
   hľadať, a tímy nevidia, ako sa ich denné metriky výstupov spájajú s
   čímkoľvek dôležitým. Prineste svoju súčasnú hlavnú metriku, ak ju máte, a
   skúste strom postaviť naživo.

3. **Kde robíme tím zodpovedným za výsledok, ktorý môže iba ovplyvniť, nie
   ovládať?** Je to častý zdroj frustrácie a tichého obchádzania, pretože
   tím potrestaný za výsledok formovaný faktormi mimo jeho kontroly má
   všetky dôvody chrániť sa namiesto zlepšovania skutočného systému.
   Identifikujte tieto nesúlady a buď upravte zodpovednosť, alebo doplňte
   chýbajúce páky.

4. **Aký predbiehajúci ukazovateľ máme pre každú zaostávajúcu metriku
   výsledku a ako ďaleko dopredu ju predpovedá?** Čisto zaostávajúci súbor
   metrík znamená, že sa o omyle dozviete až vtedy, keď je neskoro lacno
   zmeniť kurz. Prineste metriky výsledkov a overte, či pre každú existuje
   skutočný predbiehajúci ukazovateľ, alebo medzi vykazovacími obdobiami
   letíte naslepo.

5. **Koľko z toho, čo oslavujeme na hodnoteniach a retrospektívach, je
   výstup („dodali sme X“) a koľko výsledok („X zmenilo Y k lepšiemu“)?**
   Jazyk, ktorým tímy oslavujú prácu, formuje to, na čo časom optimalizujú,
   často viac než dashboard. Počúvajte vlastné porady jeden šprint a
   rozdelenie poctivo spočítajte.

6. **Keby sa naše hlavné metriky výstupov cez noc zdvojnásobili, zlepšili by
   sa nevyhnutne aj metriky výsledkov, alebo by sa mohli zhoršiť?** Tento
   myšlienkový experiment odhalí metriky výstupov, ktoré sa odpojili od
   výsledkov, ktorým mali slúžiť, alebo im priamo odporujú, napríklad objem
   funkcií, ktorý zvyšuje záťaž údržby rýchlejšie než adopciu.

## Pohľad podľa sektorov

**Startup.** Vyberte jeden výsledok, zvyčajne zástupný ukazovateľ toho, či
zákazníci ďalej dostávajú hodnotu, napríklad týždenné udržanie alebo
aktiváciu, a od prvého dňa ho berte ako polárku. Odolajte lákaniu márnivých
metrík výstupov, ako je kumulatívny počet funkcií, ktoré sa dobre
prezentujú investorom, no nepovedia nič o tom, či produkt komukoľvek
skutočne funguje.

**Malá firma.** Vaše existujúce nástroje, pokladňa, helpdesk, analytika,
zvyčajne už hlásia číslo blízke výsledku, mieru opakovaného nákupu, mieru
znovuotvorených ticketov. Využite ich namiesto budovania vlastnej
inštrumentácie výsledkov, ktorú nemáte kapacitu udržiavať, a odolajte pokušeniu
vrátiť sa k hrubým počtom aktivity len preto, že sú predvoleným zobrazením.

**Podnik.** Dominantným zlyhaním je portfólio tímov, z ktorých každý
optimalizuje vlastné metriky výstupov, ktoré sa nesčítajú do žiadneho
koherentného organizačného výsledku. Strom metrík budujte zámerne,
zjednoťte definície výsledkov naprieč obchodnými jednotkami a od každej väčšej
iniciatívy vyžadujte pred financovaním hypotézu o výsledku, nielen plán
výstupov.

**Štát.** Dozorné orgány aj verejnosť čoraz lepšie rozumejú rozdielu medzi
„dodali sme zadanie“ a „zlepšili sme výsledok“ a správa iba o výstupoch
presne takéto skúmanie pozýva. Všade, kde je to právne a prakticky možné,
definujte úspech ako výsledok pre občana (čas čakania, chybovosť,
spokojnosť) a výslovne uveďte, keď je k dispozícii iba metrika výstupu a
prečo.

## Príklady

**Podnik.** Inžinierska divízia logistickej firmy dva roky vykazovala stále
rastúci počet „dodaných funkcií za štvrťrok“, kým kľúčové skóre spokojnosti
zákazníkov potichu stagnovalo. Nový viceprezident pre inžinierstvo postavil
strom metrík zakorenený v miere včasného doručenia, skutočnom obchodnom
výsledku, rozloženom cez čas státia v uzloch a úspešnosť poslednej míle až po
inžinierske výstupy na úrovni tímov. Už v jednom vykazovacom cykle sa ukázalo,
že niekoľko tímov s vysokými výstupmi dodáva funkcie v oblastiach bez
merateľného vplyvu na polárkovú metriku, a investície sa presunuli k
faktorom, o ktorých strom ukázal, že skutočne majú význam.

**Štát.** Digitálny tím národnej zdravotnej služby pri viacročnom programe
modernizácie pacientskych záznamov vykazoval „moduly dodané podľa zadania“.
Dozorný výbor položil inú otázku: strávili lekári menej času administratívnym
zadávaním údajov. Tím dodatočne zaviedol metriku výsledku, mediánový počet
minút administratívneho času na jedno stretnutie s pacientom, a zistil, že
prvé moduly tento čas v skutočnosti zvýšili kvôli treniu v pracovnom toku,
hoci splnili každý míľnik dodania. Neskoršie moduly boli prepracované priamo
podľa metriky výsledku a verejné vykazovanie programu sa posunulo od
kontrolného zoznamu dodávok k porovnaniu výsledkov pred a po.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom váženia výsledkov je predídené plytvanie: organizácia, ktorá takmer
v reálnom čase vidí, že prúd výstupov nehýbe žiadnym výsledkom, dokáže
investíciu presmerovať skôr, než celý rozpočtový cyklus stratí na tom, aby to
zistila tvrdou cestou. Dominantným skrytým nákladom veľkých inžinierskych
organizácií nie je podinvestovanie, ale dobre vykonaná práca, ktorá nemala
byť nikdy financovaná, pretože bola odpojená od akéhokoľvek skutočného
výsledku, a dashboard iba s výstupmi toto odpojenie vôbec nevidí.

Celkové náklady vlastníctva merania výsledkov sú vyššie než pri meraní
výstupov, pretože výsledky sa skutočne ťažšie definujú, pripisujú a
inštrumentujú a vybudovanie skutočného stromu metrík vyžaduje zámernú
analytickú prácu namiesto prijatia toho, čo nástroj exportuje predvolene. Ten
náklad sa oplatí pri každej iniciatíve nad skromnou veľkosťou, pretože
alternatíva, teda dodatočné zistenie, že rok sebavedomo vykazovaných výstupov
nepriniesol skutočnú hodnotu, stojí oveľa viac než analýza vopred.

## Antivzory a úskalia

- **Dashboard zložený iba z dlaždíc výstupov:** meria aktivitu a prezentuje
  ju ako výkon.
- **Brať tím na plnú zodpovednosť za výsledok, ktorý nedokáže ovládať:**
  plodí frustráciu a pozýva k obchádzaniu na ochranu pred nespravodlivým
  obvinením.
- **Žiadny predbiehajúci ukazovateľ pre zaostávajúci výsledok:** tím sa o
  omyle dozvie až vtedy, keď je náprava pridrahá.
- **Oslavovanie jazyka výstupov na hodnoteniach pri tvrdení, že si ceníte
  výsledky:** deklarovaná priorita a žitý stimul sa rozchádzajú a žitý
  stimul vyhráva.
- **Plochý zoznam metrík bez stromovej štruktúry:** pohyblivé hlavné číslo
  nedá nápovedu, kde hľadať.
- **Považovať meranie výsledkov za príliš ťažké na to, aby sa oň pokúsilo:**
  organizácia sa natrvalo vracia k ľahko počítateľným vstupom a výstupom.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky sú takmer výlučne vstupy a výstupy; nikto
  nevie pomenovať metriky výsledkov organizácie ani k nim viesť čiaru.
- **Úroveň 2, Rozvoj:** Niektoré tímy neformálne identifikovali metriky
  výsledkov, ale neexistuje spoločný strom metrík ani dôsledné predbiehajúce
  ukazovatele.
- **Úroveň 3, Štandardizácia:** Zdokumentovaný strom metrík spája spoločný
  polárkový výsledok s výstupmi, ktoré vlastnia tímy, a uplatňuje sa
  dôsledne v celej organizácii.
- **Úroveň 4, Riadenie:** Predbiehajúce aj zaostávajúce ukazovatele sa
  sledujú a posudzujú spolu; tímy zodpovedajú iba za to, čo ovládajú, a
  meranie výsledkov je aktívne zabezpečené zdrojmi.
- **Úroveň 5, Orchestrácia:** Meranie výsledkov je priamo zapojené do
  rozhodnutí o financovaní a prioritách; organizácia bežne presmerúva
  investície od práce s vysokým výstupom a nízkym výsledkom skôr, než uplynie
  celý rozpočtový cyklus.

## Námety na diskusiu

1. Pomenujte najdôležitejšiu metriku výsledku našej organizácie. Dokážu sa na nej všetci zhodnúť?
2. Aká je naša najväčšia súčasná investícia do výstupu, ktorý zatiaľ nevieme priviesť k žiadnemu výsledku?
3. Kde naša štruktúra zodpovednosti trestá tím za výsledok, ktorý nedokáže ovládať?
4. Ako by vyzeral náš dashboard, keby sme zmazali každú čisto výstupovú dlaždicu?
5. Ako dlho nám dnes trvá zistiť, či dodaná funkcia skutočne pomohla?

## Hlavné poznatky

- Zatrieďte každú metriku ako **vstup, výstup alebo výsledok** a súbor
  zámerne nakloňte k výsledkom.
- Postavte **strom metrík** pod jedinou **polárkovou metrikou**, aby pohyblivé
  hlavné číslo ukazovalo na príčinu.
- Tímy nech zodpovedajú za to, čo **ovládajú** (vstupy, výstupy); výsledky
  sledujte ako spoločné signály, ktoré organizácia ovplyvňuje spolu.
- Spárujte každú zaostávajúcu **metriku výsledku** s rýchlejším
  **predbiehajúcim ukazovateľom**, aby ste mohli korigovať kurz skôr, než
  pomalé číslo potvrdí váš omyl.
- Dashboard iba s výstupmi meria aktivitu a nazýva ju výkonom; berte to ako
  varovný signál, nie ako útechu.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (meranie dodávania založené na výsledkoch).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (metrika One
  Metric That Matters a rozlíšenie vstup, výstup, výsledok v prostredí
  startupov).
- *Measure What Matters*, by John Doerr (stanovovanie cieľov zamerané na
  výsledky a dôraz rámca OKR na výsledky pred aktivitou).
- *The Lean Startup*, by Eric Ries (použiteľné verzus márnivé metriky a
  overovanie výsledkov).
- *Key Performance Indicators*, by David Parmenter (budovanie stromu KPI či
  metrík pod polárkovou mierou).
