# 2.8 Metriky hodnotového toku podľa Lean

## Prehľad a motivácia

Každá metrika, ktorú táto časť doteraz preberala, čas toku, zaťaženie toku,
cycle time, vyťaženie, pochádza z oveľa staršej sady nástrojov: z piatich
základných meraní klasického mapovania hodnotového toku podľa **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)**,
vyvinutých v Toyote a zovšeobecnených naprieč výrobou, prevádzkou a službami
dlho predtým, než ich prevzal softvér. **Lead time (LT)** je celkový hodinový
čas od vyžiadania práce po jej dodanie. **Procesný čas (PT)** je skutočný čas
ručnej práce na jednej jednotke. **Cycle time (CT)** je priemerný čas potrebný
na dokončenie jedného uzla alebo fázy v toku. **Percento úplnosti a presnosti
(%C/A)** je percento jednotiek, ktoré nadväzujúci tím dokáže spracovať bez
prerábky. **Takt time** je maximálny prijateľný čas na dokončenie jednotky,
aby presne zodpovedal dopytu zákazníkov.

Táto téma existuje preto, že softvérové inžinierstvo tieto myšlienky
nevymyslelo, požičalo si ich, a pri požičiavaní niekedy použilo tie isté
slová pre mierne odlišné veci. Vlastný cycle time tejto knihy (téma 2.6)
meria konkrétne inžinierske etapy zmeny, kódovanie, revíziu, testovanie,
nasadenie, kým klasický CT podľa Lean je všeobecnejší „priemerný čas na uzol“
uplatniteľný na každý proces. Čas toku (téma 2.4) je názov tejto knihy pre to,
čo Lean volá lead time. Poznať priradenie je dôležité, pretože čitateľ z
prostredia Lean Six Sigma, bežného vo výrobe, logistike, zdravotníctve a
štátnej správe, bude tieto presné pojmy používať v ich pôvodnom význame, a
softvérový tím, ktorý tým istým jazykom nehovorí, stráca ľahký a dôkazmi
podložený most ku kolegom mimo inžinierstva.

Pre veľké tímy je %C/A najnedocenenejšou metrikou tejto témy. Zachytáva to, čo
metriky toku z tém 2.3 a 2.4 nezachytávajú: koľko z toho, čo etapa vyprodukuje,
je pre ďalšiu etapu naozaj použiteľné bez vrátenia. Zhrnuté naprieč
viacetapovým hodnotovým tokom, koncept, ktorý výroba nazýva **zložená
priechodnosť** (rolled throughput yield), ukazuje %C/A, ako sa prerábka
neviditeľne znásobuje cez odovzdania, čo je vzor, na ktorý sú obzvlášť
náchylné podniky s dlhými viactímovými pipeline a štátne programy s viacerými
schvaľovacími bránami a ktorý zriedka merajú priamo.

## Kľúčové zásady

- **Týchto päť metrík je staršie než softvér a zovšeobecňuje sa za jeho
  hranice.** Sú to spoločný slovník, ktorým už plynule hovorí zainteresovaný
  so školením Lean Six Sigma, bežný vo veľkých podnikoch a štátnej prevádzke.
- **Kolízia pojmov je skutočná a stojí za výslovné pomenovanie.** Cycle time
  tejto knihy (téma 2.6) a klasický CT podľa Lean spolu súvisia, no nie sú
  totožné; priradenie zdokumentujte, aby sa rozhovory naprieč funkciami potichu
  nemíňali.
- **%C/A sa musí zhrnúť naprieč všetkými etapami, nie merať raz na konci.**
  Prerábka vnesená na začiatku toku a zachytená neskoro je pre metriku meranú
  len pri konečnom dodaní neviditeľná.
- **Takt time prerámcuje plánovanie kapacity okolo dopytu, nie námahy.**
  Otázka sa posúva od „ako rýchlo vieme ísť“ k „ako rýchlo potrebujeme ísť“,
  čo priamo nadväzuje na vyťaženie (téma 2.7) a zaťaženie toku (téma 2.4).
- **Sú to diagnostické, nie márnivé metriky.** Každá existuje na
  zodpovedanie konkrétnej prevádzkovej otázky, nie na vytvorenie pôsobivého
  čísla na dashboard.

## Odporúčania

### Skôr než prijmete softvérový rámec, zmapujte hodnotový tok všetkými piatimi metrikami Lean

Vypočítajte lead time, procesný čas, cycle time, %C/A a takt time na
reprezentatívnej vzorke práce, ktorá preteká vaším hodnotovým tokom, skôr než
na to navrstvíte vlastné metriky Flow Framework (témy 2.3 a 2.4). Dá vám to
základ, ktorý každý zainteresovaný znalý Lean Six Sigma okamžite pochopí, a
často vynesie na svetlo tú istú prevahu čakacieho času, akú opisuje téma 2.5,
vyjadrenú slovníkom starším a trvácnejším než ktorýkoľvek softvérový rámec.

### Percento úplnosti a presnosti zhrňte multiplikatívne naprieč všetkými etapami

Zmerajte %C/A v každej etape samostatne a etapové percentá vynásobte, čím
získate zloženú priechodnosť hodnotového toku. Tri etapy, každá samostatne na
90 % úplnosti a presnosti, sa spoja na približne 73 % celkom, číslo, ktoré
nevyzerá ako vlastná správa žiadnej etapy a zvyčajne je poctivejšie. Tento
jediný výpočet je najrýchlejším spôsobom, ako odhaliť, koľko prerábky
viacetapová pipeline skutočne pohlcuje.

### Takt time stanovte výslovne zo skutočných údajov o dopyte, nie z kapacity

Vypočítajte takt time ako dostupný pracovný čas delený dopytom zákazníkov za
to obdobie, zámerne nezávisle od toho, ako rýchlo váš tím dnes náhodou
dokáže pracovať. Namerané procesný čas a cycle time porovnajte s týmto
číslom: procesný čas pohodlne pod takt time naznačuje zdravú rezervu, kým
cycle time nad takt time je konkrétnym a vyčísleným dôkazom nedostatku
kapacity, nie len pocitom, že veci zaostávajú.

### Zdokumentujte priradenie medzi pojmami Lean a slovníkom tejto knihy

Kde vaša organizácia už mimo softvéru vedie program Lean Six Sigma alebo kde
sa inžinierstvo zodpovedá vedeniu plynulému v tomto slovníku, priradenie
výslovne zapíšte v charte metrík (téma 1.4): čas toku tejto knihy je lead time
podľa Lean, cycle time tejto knihy (téma 2.6) je konkrétnym uplatnením
všeobecnejšieho CT podľa Lean a aktívny čas tejto knihy (téma 2.5) je procesný
čas podľa Lean. Tento jediný dokument predchádza opakujúcemu sa a málo
hodnotnému sporu o to, čie čísla sú „skutočné“.

### %C/A používajte ako ochrannú metriku popri rýchlosti toku, nie ako jej náhradu

Zloženú priechodnosť spárujte s rýchlosťou toku (téma 2.3) tak, ako táto kniha
páruje každú metriku rýchlosti s ochrannou metrikou stability. Rastúci počet
položiek pri klesajúcej zloženej %C/A znamená, že hodnotový tok dodáva viac
jednotiek, ktoré čoraz častejšie neskôr potrebujú prerábku, presne ten druh
vzoru rýchlosti bez kvality, pred ktorým téma 1.2 varuje každú rodinu metrík.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Iba klasické metriky Lean (LT, PT, CT, %C/A, takt time) | Univerzálny slovník; funguje pre softvérové aj nesoftvérové tímy | Nie sú softvérovo špecifické; pre inžinierske etapy treba preklad |
| Iba metriky Flow Framework (témy 2.3, 2.4) | Šité na mieru softvérovým hodnotovým tokom a viditeľnosti typov položiek | Neznáme zainteresovaným so školením Lean Six Sigma mimo inžinierstva |
| Oboje s výslovne zdokumentovaným priradením | Hovorí oboma slovníkmi; najsilnejší most naprieč funkciami | Vyžaduje vopred disciplínu zapísať priradenie a udržiavať ho aktuálne |
| %C/A merané len pri konečnom dodaní | Jednoduché, jedno číslo | Skrýva prerábku vnesenú a zachytenú skôr v toku |

Hlavným napätím je **univerzálnosť verzus špecifickosť**. Klasické metriky Lean
sú okamžite čitateľné pre každého so skúsenosťou z výroby, prevádzky alebo Six
Sigma, ale neboli navrhnuté s ohľadom na špecifické etapy softvéru, revíziu
kódu, automatizované testovanie, schvaľovanie nasadenia. Napätie vyriešte tak,
že metriky Lean budete používať ako spoločný základný slovník pre rozhovory
naprieč funkciami a s vedením a vlastné metriky Flow Framework (témy 2.3 a
2.4) pre softvérovo špecifickú diagnostickú prácu, ktorú inžinierske tímy
robia denne.

## Otázky na diskusiu s vaším tímom

1. **Vedeli by sme dnes pre náš hodnotový tok vypočítať všetkých päť klasických
   metrík Lean, alebo máme len niektoré?** Väčšina softvérových tímov má
   ekvivalenty času toku a cycle time, ale procesný čas, %C/A a takt time
   nikdy výslovne nevypočítala. Identifikujte, ktoré z piatich naozaj chýbajú,
   skôr než predpokladáte, že medzera je malá.

2. **Zhrnuli sme niekedy %C/A naprieč všetkými etapami hodnotového toku, alebo
   sme ju merali len pri konečnom dodaní?** Jediné meranie na konci toku skryje
   presne to znásobovanie prerábok, ktoré má odhaliť výpočet zloženej
   priechodnosti z tejto témy. Skúste výpočet na skutočných údajoch.

3. **Poznáme svoj takt time vypočítaný zo skutočného dopytu zákazníkov a ako sa
   s ním porovnáva náš nameraný cycle time?** Väčšina tímov toto porovnanie
   nikdy neurobila výslovne, a preto rozhovory o kapacite ostávajú anekdotické
   namiesto vyčíslených.

4. **Keby sa na náš cycle time opýtal zainteresovaný so školením Lean Six
   Sigma mimo inžinierstva, boli by sme si istí, že myslíme to isté?** Cycle
   time tejto knihy (téma 2.6) a klasický CT podľa Lean spolu súvisia, no nie
   sú totožné. Prediskutujte, či toto rozlíšenie niekedy spôsobilo vo vašej
   organizácii skutočné nedorozumenie.

5. **Bola naša zložená priechodnosť niekedy výrazne nižšia než %C/A, ktorú
   hlási ktorákoľvek jednotlivá etapa?** Ak ste zhrnutie nikdy nevypočítali,
   prediskutujte, čo by ste očakávali, a potom to overte na skutočných
   údajoch.

6. **Prevádzkuje naša organizácia mimo softvéru program Lean alebo Six Sigma, s
   ktorým by sme sa mohli zosúladiť namiesto udržiavania samostatného a
   odpojeného slovníka?** Mnohé podniky a štátne úrady už túto infraštruktúru
   majú; overte, či sa na ňu inžinierstvo niekedy naozaj napojilo.

## Pohľad podľa sektorov

**Startup.** Plné mapovanie hodnotového toku podľa Lean v tomto rozsahu
zriedka stojí za obradnosť, ale takt time sa oplatí chápať neformálne: vedieť
približne, ako rýchlo tím naozaj potrebuje ísť, aby zodpovedal skutočnému
dopytu, a nie svojvoľnému vnútornému tempu, predchádza predčasnému
prebudovaniu kapacity aj jej nedostatku, keď príde rast.

**Malá firma.** %C/A je tu zo všetkých piatich metrík najbezprostrednejšie
užitočná, pretože priamo odpovedá na otázku „koľko z toho, čo dodáme, treba
prerobiť“, ktorú majitelia a malé tímy pociťujú ostro bez toho, aby k nej vždy
mali číslo. Sledujte ju neformálne pri jednom či dvoch kritických procesoch
skôr, než budete investovať do niečoho zložitejšieho.

**Podnik.** Práve tu si klasický slovník Lean zarobí, pretože veľké podniky
veľmi často už vedú program Lean Six Sigma v prevádzke, v útvaroch blízkych
výrobe alebo v zdieľaných službách, a inžinierstvo, ktoré hovorí tým istým
jazykom, získa okamžitý a dôveryhodný most k týmto funkciám namiesto toho,
aby muselo od nuly obhajovať samostatný čisto softvérový súbor metrík.

**Štát.** Štátne úrady, najmä tie s koreňmi v regulačných, výrobe blízkych či
logistických funkciách, často majú existujúce mandáty Lean alebo zlepšovania
procesov. Zarámovať hodnotový tok digitálnej služby do tých istých klasických
pojmov, lead time, procesný čas, %C/A, takt time, ktoré úrad už používa vo
svojej kancelárii pre zlepšovanie procesov, je často najrýchlejší spôsob, ako
získať skutočnú inštitucionálnu podporu pre softvérovú modernizáciu.

## Príklady

**Podnik.** Interná softvérová divízia výrobnej firmy sa roky márne snažila,
aby jej inžinierske metriky bralo vážne vedenie prevádzky plynulé v Lean Six
Sigma z výrobnej haly. Prerámcovanie pipeline dodávania divízie pomocou tých
istých piatich klasických metrík, výpočet lead time, procesného času, cycle
time, %C/A a takt time pre jej softvérový hodnotový tok, okamžite po prvýkrát
sprístupnilo čísla divízie vedeniu prevádzky. Výpočet zloženej priechodnosti
naprieč štyrmi etapami pipeline odhalil skutočnú %C/A 61 %, hlboko pod číslom,
ktoré hlásila ktorákoľvek etapa, a stal sa dôkazovým základom iniciatívy na
zníženie prerábok, ktorú vedenie prevádzky financovalo ešte v tom istom
štvrťroku.

**Štát.** Tím digitálneho povoľovania štátneho dopravného rezortu, ktorý sa
zodpovedá úradu s dlhodobou kanceláriou zlepšovania procesov podľa Lean, túto
kanceláriu nikdy nezapojil, pretože jeho metriky používali softvérový jazyk,
ktorý kancelária nepoznala. Po preložení povoľovacieho hodnotového toku na
lead time, procesný čas a %C/A kancelária zistila, že skutočným obmedzením
tímu nie je rýchlosť inžinierstva, ale nadväzujúca etapa právnej kontroly
bežiaca vzhľadom na dopyt po povoleniach ďaleko pod vlastným efektívnym takt
time, a toto zistenie dokázala kancelária hneď riešiť, lebo bolo zarámované v
známych pojmoch.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom prijatia klasického slovníka Lean popri softvérových metrikách tejto
knihy je dôveryhodný a okamžitý most k odbornosti a financovaniu zlepšovania
procesov, ktoré vo veľkej organizácii často už inde existujú. Príklad výrobnej
firmy vyššie, získanie financovania na zníženie prerábok v tom istom
štvrťroku, keď prerámcovanie urobilo prípad čitateľným, je vzor, ktorý prístup
tejto témy spoľahlivo prináša: poznatok nebol nový, nový bol slovník, ktorý ho
urobil použiteľným pre správne publikum.

Celkové náklady vlastníctva sú nízke: týchto päť metrík nevyžaduje novú
inštrumentáciu nad to, čo už zbierajú témy 2.4 až 2.6, a k tomu
klasifikáciu prerábok pre %C/A, ktorá je zvyčajne jednoduchým doplnkom k
existujúcemu sledovaniu chýb a položiek toku (téma 2.2). Hlavnou investíciou
je preklad, zapísanie priradenia medzi pojmami tejto knihy a klasickými
pojmami Lean, ktoré sa zaplatí prvýkrát, keď predíde nedorozumeniu naprieč
funkciami.

## Antivzory a úskalia

- **Meranie %C/A len pri konečnom dodaní:** vektor obchádzania v jadre tejto
  témy. Tím môže vykazovať vysokú %C/A v poslednej etape, kým skoršie etapy
  potichu produkujú prerábky, ktoré sa opravia skôr, než ich niekto zmeria, a
  celý hodnotový tok vyzerá zdravšie, než je. Ochranou je zhrnutie %C/A
  multiplikatívne cez všetky etapy, teda výpočet zloženej priechodnosti, a
  pravidelný audit definície „úplné a presné“ v každej etape, aby sa potichu
  nezužovala.
- **Predpoklad, že cycle time tejto knihy a klasický CT podľa Lean znamenajú
  presne to isté:** vyvoláva skutočný zmätok naprieč funkciami, keď sa oba
  slovníky stretnú bez zdokumentovaného priradenia.
- **Stanovenie takt time zo súčasnej kapacity namiesto skutočného dopytu:**
  marí zmysel metriky, ktorým je odhaliť medzeru medzi dopytom a kapacitou, nie
  potvrdiť tempo, ktoré už existuje.
- **Brať klasické metriky Lean za zastarané po prijatí softvérového rámca:**
  zahadzuje dôveryhodný a dôkazmi podložený most k odbornosti v zlepšovaní
  procesov, ktorá v organizácii už môže existovať.
- **Ignorovanie existujúceho programu Lean Six Sigma inde v organizácii:**
  stráca financovanie, odbornosť a inštitucionálnu dôveryhodnosť, ktoré by
  mohlo uvoľniť prerámcovanie metrík dodávania do spoločného jazyka.
- **Uvádzanie %C/A bez spárovania s rýchlosťou toku:** dovolí, aby rastúce
  číslo priepustnosti skrylo rastúcu mieru prerábok, tá istá medzera v
  ochranných metrikách, pred ktorou kniha všade varuje.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Žiadna z piatich klasických metrík Lean sa nepočíta;
  dodávanie sa preberá bez odkazu na lead time, procesný čas či %C/A.
- **Úroveň 2, Rozvoj:** Lead time a cycle time sa sledujú neformálne, ale
  procesný čas, %C/A a takt time sa nepočítajú a priradenie k slovníku tejto
  knihy neexistuje.
- **Úroveň 3, Štandardizácia:** Všetkých päť klasických metrík sa počíta
  dôsledne a priradenie k slovníku toku a cycle time je zdokumentované v
  spoločnej charte metrík.
- **Úroveň 4, Riadenie:** Zložená priechodnosť sa počíta cez všetky etapy
  hodnotového toku a takt time sa porovnáva s nameraným cycle time na výslovné
  vyčíslenie medzier v kapacite.
- **Úroveň 5, Orchestrácia:** Organizácia prepojila metriky dodávania softvéru
  s existujúcim programom Lean alebo Six Sigma inde v podniku a vie ukázať
  konkrétne investičné či procesné rozhodnutia prijaté preto, že spoločný
  slovník urobil poznatok použiteľným pre netechnické publikum.

## Námety na diskusiu

1. Vedeli by sme dnes pre náš hodnotový tok vypočítať lead time, procesný čas, cycle time, %C/A a takt time?
2. Aká by bola naša zložená priechodnosť, keby sme vynásobili %C/A všetkých etáp?
3. Prevádzkuje naša organizácia program Lean alebo Six Sigma, na ktorý sme inžinierske metriky nikdy nenapojili?
4. Ako sa náš nameraný cycle time porovnáva s takt time vypočítaným zo skutočného dopytu zákazníkov?

## Hlavné poznatky

- Päť klasických metrík Lean, **lead time, procesný čas, cycle time, percento
  úplnosti a presnosti a takt time**, je staršie než softvér a ostáva
  spoločným slovníkom zainteresovaných so školením Lean Six Sigma.
- Vlastný **čas toku a cycle time** tejto knihy sa priraďujú k lead time a
  klasickému CT podľa Lean, **no nie sú s nimi totožné**; priradenie výslovne
  zdokumentujte, aby nevznikal zmätok naprieč funkciami.
- Hlavným vektorom obchádzania je **meranie %C/A len pri konečnom dodaní**;
  ochranou je jej multiplikatívne zhrnutie cez všetky etapy ako zložená
  priechodnosť.
- **Takt time prerámcuje kapacitu okolo skutočného dopytu zákazníkov**, nie
  existujúceho tempa, a priamo nadväzuje na vyťaženie (téma 2.7) a zaťaženie
  toku (téma 2.4).
- Prerámcovanie dodávania softvéru do klasických pojmov Lean je často
  najrýchlejším spôsobom, ako sa napojiť na **existujúcu odbornosť a
  financovanie zlepšovania procesov**, ktoré vo veľkej organizácii už sú.

## Odkazy a ďalšie čítanie

- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., and Daniel T. Jones. *Lean Thinking: Banish Waste and
  Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, and Daniel Roos. *The Machine That
  Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and
  Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill,
  2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*.
  Productivity Press, 1988.
