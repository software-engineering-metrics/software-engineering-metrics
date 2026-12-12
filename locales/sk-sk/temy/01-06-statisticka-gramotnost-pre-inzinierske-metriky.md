# 1.6 Štatistická gramotnosť pre inžinierske metriky

## Prehľad a motivácia

Na dobré vedenie programu metrík nepotrebujete titul zo štatistiky, musíte sa
však vyhnúť niekoľkým konkrétnym a bežným chybám, pre ktoré sa inak dobre
spravované a inštrumentované metriky stávajú aktívne zavádzajúcimi. Tím môže
urobiť všetko správne, pomenovať jasné rozhodnutie, vyhnúť sa Goodhartovmu
zákonu, nakloniť sa k výsledkom, riadiť vlastníctvo, spoľahlivo
inštrumentovať, a napriek tomu vyvodiť nesprávny záver, lebo čítal priemer
tam, kde potreboval percentil, pomýlil si šum s trendom alebo naletel na
náhodnú zhodu prezlečenú za príčinu. Táto téma je minimálny štatistický
úsudok, o ktorom táto kniha predpokladá, že ho čitateľ každej neskoršej témy
už má.

Jadrom problému je, že inžinierske metriky sú podľa meradiel formálnej
štatistiky zvyčajne zašumené, vychýlené a z malých vzoriek. Týždenný počet
nasadení jedného tímu nie je hladká zvonovitá krivka; je to hŕstka údajových
bodov s občasnými veľkými odľahlými hodnotami (veľké vydanie, séria vrátení
zmien po incidente). Uplatňovanie naivných intuícií postavených pre veľké a
dobre sa správajúce súbory údajov na takéto údaje pravidelne vedie k
sebavedomým a nesprávnym záverom. Naučiť sa rozpoznať, kedy je číslo priveľmi
zašumené na dôveru, kedy vám priemer klame a kedy súčasný pohyb dvoch vecí
nehovorí nič o príčinnosti, nie je voliteľná prísnosť; je to to, čo oddeľuje
program metrík, ktorý organizáciu naučí niečo pravdivé, od programu, ktorý ju
naučí niečo hodnoverne znejúce a nepravdivé.

V podnikovom a štátnom meradle sa štatistické chyby znásobujú, pretože
zavádzajúci záver, ktorý vedenie raz prijme, sa uplatní v mnohých tímoch
skôr, než niekoho napadne preskúmať pôvodnú analýzu. Štatisticky naivné
porovnanie dvoch divízií alebo stavu pred a po veľkej reorganizácii môže roky
formovať rozhodnutia o zdrojoch na základe ničoho viac než šumu alebo
rušivého faktora, ktorý nikto nekontroloval. Táto téma existuje, aby takéto
zlyhanie bolo menej pravdepodobné.

## Kľúčové zásady

- **Medián alebo percentil vám zvyčajne povie viac než priemer.** Inžinierske
  údaje bývajú vychýlené odľahlými hodnotami, ktoré priemery pohltia a
  percentily nie.
- **Malé vzorky vytvárajú zašumené čísla.** Percento vypočítané z hŕstky
  udalostí divoko kolíše z dôvodov, ktoré so skutočnou zmenou nesúvisia.
- **Regresia k priemeru ľudí neustále klame.** Po nezvyčajne dobrej či zlej
  hodnote zvyčajne nasleduje normálnejšia, so zásahom alebo bez neho.
- **Korelácia nie je kauzalita a rušivé premenné sú všade.** Dve metriky,
  ktoré sa hýbu spolu, môžu mať spoločnú skrytú tretiu príčinu a nie jedna
  poháňať druhú.
- **[Regulačný diagram](https://en.wikipedia.org/wiki/Control_chart) poráža jedno porovnanie pred a po.** Vidieť
  normálny rozsah variácie je to, čo vám dovolí rozlíšiť skutočný posun od
  šumu.

## Odporúčania

### Pri vychýlených údajoch používajte predvolene mediány a percentily

Časové inžinierske metriky, lead time, čas zotavenia z incidentu, latencia
odozvy, sú takmer vždy vychýlené doprava: väčšina hodnôt sa zhlukuje nízko s
dlhým chvostom občasných veľkých odľahlých hodnôt. Priemer ťahaný týmto
chvostom môže vykresliť obraz, ktorý žiadny typický prípad v skutočnosti
nevyzerá tak. Uvádzajte **medián** (stredná hodnota, polovica pozorovaní je
nad a polovica pod ňou) spolu s **90.** alebo **95. percentilom** (hodnota, pod
ktorou leží 90 % alebo 95 % pozorovaní), ktoré spolu ukazujú typický prípad aj
najhorší chvost, ktorý tím skutočne zažíva. Téma o KPI v sesterskej knihe
`software-engineering-guide` a každá téma o metrikách dodávania v časti 2
tejto knihy tento návyk všade predpokladajú.

### Vedzte, kedy je vzorka primalá na dôveru

Miera neúspešných zmien vypočítaná z troch nasadení v pomalom týždni nie je
zmysluplný signál; jedno zlyhanie posunie percento cez noc z 0 % na 33 % z
dôvodov, ktoré nemusia súvisieť s rizikom pod ním. Skôr než zareagujete na
percentuálnu metriku, skontrolujte podkladový počet. Ako praktické pravidlo
berte mieru vypočítanú z menej než približne dvadsiatich až tridsiatich
udalostí ako zašumenú a vyžadujúcu dlhšie pozorovacie okno pred vyvodením
záveru a na dashboarde to výslovne uveďte, namiesto toho, aby ste kolísavé
percento z malej vzorky prezentovali s rovnakou istotou ako stabilné z veľkej.

### Pred pripísaním zásluh zásahu dajte pozor na regresiu k priemeru

Keď po historicky najhoršom týždni tímu z hľadiska incidentov nasleduje
pozornosť vedenia a následné zlepšenie, je lákavé pripísať zásluhu zásahu.
Časť zlepšenia by často nastala aj tak, pretože po nezvyčajne extrémnej
hodnote zvyčajne nasleduje typickejšia čisto ako štatistický artefakt, jav
nazývaný **regresia k priemeru**. Chráňte sa porovnaním s dlhšou historickou
základnou líniou namiesto jediného extrémneho bodu, ktorý spustil pozornosť,
a buďte primerane skromní v tom, koľko z pozorovaného zlepšenia pripisujete
konkrétnemu kroku.

### Skôr než poviete, že metrika spôsobila výsledok, hľadajte rušivé premenné

Keď sa dve metriky hýbu spolu, frekvencia nasadzovania rastie popri
spokojnosti zákazníkov, odolajte reflexu tvrdiť, že jedna spôsobila druhú,
kým nezvážite **rušivú premennú**: skrytý tretí faktor, ktorý poháňa obe.
Spustenie novej funkcie môže nezávisle zvýšiť frekvenciu nasadzovania (viac
následných opráv) aj spokojnosť (samotná funkcia) bez akejkoľvek príčinnej
väzby medzi oboma metrikami. Skôr než koreláciu predložíte ako dôkaz
kauzality, aktívne sa opýtajte, čo ďalšie sa v tom istom čase zmenilo a mohlo
by vysvetliť oba pohyby.

### Používajte regulačný diagram, nie jednu snímku pred a po

**Regulačný diagram** zobrazuje metriku v čase s výslovne vyznačeným
normálnym rozsahom variácie, zvyčajne ako pásma okolo stredného priemeru.
Umožňuje rozlíšiť skutočný posun, bod alebo pretrvávajúcu sériu mimo
normálneho rozsahu, od bežného šumu, ktorý jedno porovnanie pred a po
nerozozná. Skôr než vyhlásite „po zmene sa číslo zlepšilo“, zakreslite dosť
historických údajov na to, aby ste videli, ako vyzerá normálna variácia, a
overte, či hodnota po zmene skutočne leží mimo nej.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Priemery | Jednoduché, známe, ľahko sa počítajú | Na vychýlených inžinierskych údajoch ich skresľujú odľahlé hodnoty |
| Mediány a percentily | Odolné voči odľahlým hodnotám, ukazujú typický prípad aj chvost | Pre netechnické publikum o niečo menej známe |
| Jedno porovnanie pred a po | Rýchle, intuitívne, ľahko sa prezentuje | Zraniteľné voči regresii k priemeru a šumu |
| Regulačné diagramy a dlhšie základné línie | Spoľahlivo rozlíšia skutočné posuny od šumu | Vyžadujú viac historických údajov a viac vysvetľovania netechnickému publiku |

Hlavným napätím je **jednoduchosť verzus prísnosť**. Priemery a jednorazové
porovnania pred a po sa ľahšie počítajú a vysvetľujú, a preto práve
dominujú bežnému vykazovaniu, ale sú to zároveň dve techniky, ktoré na
zašumených a vychýlených údajoch metrík tejto knihy najpravdepodobnejšie
vyprodukujú sebavedomý a nesprávny záver. Napätie vyriešte tak, že pri každom
rozhodnutí so skutočnými dôsledkami použijete predvolene prísnejšie
techniky, mediány, percentily a regulačné diagramy, a jednoduchšie
ponecháte pre nízkostávkové prieskumné pohľady, kde chybné čítanie stojí
málo.

## Otázky na diskusiu s vaším tímom

1. **Ktoré dlaždice na dashboarde uvádzajú priemer tam, kde by medián či
   percentil povedal pravdivejší príbeh?** Časové inžinierske metriky sú
   takmer vždy vychýlené a priemer na vychýlených údajoch môže vyzerať v
   poriadku, kým typický prípad alebo najhorší chvost hovoria celkom iné.
   Skontrolujte časové dlaždice práve na túto zámenu.

2. **Aká malá je vzorka za našimi percentuálnymi metrikami a zaobchádzame s
   metrikou z desiatich udalostí s rovnakou istotou ako s metrikou z
   tisíca?** Kolísavá miera z malej vzorky predložená bez podkladového počtu
   pozýva k prehnanej reakcii na šum. Skontrolujte dlaždice miery
   neúspešných zmien a podobné percentá.

3. **Pripísali sme niekedy zásahu zlepšenie, ktoré by regresia k priemeru
   priniesla aj tak?** Je to jedna z najľahších štatistických chýb a jedna z
   najťažšie postrehnuteľných, pretože zásah aj zlepšenie sa naozaj stali v
   tomto poradí. Vráťte sa k nedávnemu príbehu „opravili sme to“ a poctivo sa
   opýtajte, či bola základná línia dosť dlhá na vylúčenie tohto.

4. **Kde sme predpokladali, že jedna metrika spôsobila druhú, bez kontroly
   rušivej premennej?** Súčasný pohyb dvoch vecí je bežný; to, že jedna
   spôsobuje druhú, je silnejšie tvrdenie, ktoré potrebuje viac dôkazov.
   Vyberte koreláciu, ktorej váš tím dnes verí, a skúste pomenovať
   hodnoverný rušivý faktor, ktorý by ju vysvetlil bez akejkoľvek príčinnej
   väzby.

5. **Máme dosť historických údajov, aby sme vedeli, ako vyzerá normálna
   variácia najdôležitejších metrík, alebo porovnávame jednotlivé body?**
   Bez predstavy o normálnom rozsahu vyzerá každá hodnota alarmujúco alebo
   upokojivo podľa nálady, nie podľa dôkazov. Prediskutujte, či vaša
   najsledovanejšia metrika bola niekedy zakreslená ako regulačný diagram a
   nie ako jediné číslo.

6. **Ako dnes komunikujeme neistotu netechnickým zainteresovaným stranám a
   nenaznačuje náš dashboard väčšiu presnosť, než údaje skutočne
   podporujú?** Graf bez náznaku normálnej variácie či veľkosti vzorky môže
   viesť vedenie k prehnanej reakcii na šum alebo rovnako často k odmietnutiu
   skutočného signálu ako šumu. Prediskutujte, ako by vaše vykazovanie mohlo
   toto čestne komunikovať bez toho, aby sa stalo nečitateľným.

## Pohľad podľa sektorov

**Startup.** Malé tímy vytvárajú malé vzorky takmer všade, takže opatrnosť
voči malým vzorkám z tejto témy platí neustále. Odolajte vyvodzovaniu silných
záverov z jedného zlého či skvelého týždňa; pri hŕstke údajových bodov je
poctivá odpoveď na otázku „je to trend“ často „zatiaľ nevieme“.

**Malá firma.** Vstavané dashboardy hotových nástrojov často používajú
predvolene priemery a porovnania jedného obdobia, pretože sa najľahšie
počítajú a zobrazujú. Kde to nástroj dovolí, prejdite pri časových
metrikách na mediány a buďte skeptickí voči každému titulku „tento mesiac o
40 % viac“ vypočítanému z malého počtu.

**Podnik.** Štatistické chyby sa v tomto rozsahu zapekajú do rozhodnutí o
zdrojoch a reorganizáciách, ktoré sa týkajú stoviek ľudí. Investujte do
analytikov alebo zabudovaných dátových odborníkov, ktorí dokážu zostaviť
poriadne regulačné diagramy a preveriť rušivé faktory skôr, než sa porovnanie
obchodných jednotiek alebo stavu pred a po veľkej zmene predloží vedeniu ako
hotový fakt.

**Štát.** Štatisticky naivné porovnanie vstupujúce do verejnej správy alebo
zdôvodnenia rozpočtu môže mať neúmerne veľké reálne dôsledky a priťahuje
presne také skúmanie, ktoré verejne odhalí nedbalú analýzu. Prísnejšie
techniky, regulačné diagramy, zdokumentované veľkosti vzoriek a kontroly
rušivých faktorov, uplatňujte ako stálu prax pri všetkom, čo sa zverejňuje
navonok, nie len ako občasné úsilie.

## Príklady

**Podnik.** Vedenie softvérovej firmy oslavovalo 25-percentné zlepšenie miery
neúspešných zmien mesiac po zavedení novej politiky revízie kódu a pripísalo
ho priamo politike. Bližší pohľad ukázal, že mesiac „pred“ bol nezvyčajne
zlý pre nevydarenú migráciu jedného tímu a veľkosť vzorky v oboch mesiacoch
bola pod tridsať nasadení v celej firme. Regulačný diagram s dvanásťmesačnou
históriou ukázal, že nová hodnota je dobre v rámci normálnej variácie, nie
skutočný skokový posun, a že účinok politiky, hoci skutočný, bol oveľa menší,
než naznačovalo hlavné číslo.

**Štát.** Verejná dopravná agentúra vykázala veľké medziročné zlepšenie
dochvíľnosti nového digitalizovaného systému grafikonu porovnaním jedného
štvrťroka „pred“ a jedného „po“. Nezávislá kontrola zistila, že štvrťrok
„pred“ sa zhodoval s nesúvisiacou stavebnou uzávierou, ktorá stlačila
výkonnosť celej siete, a dlhšia základná línia ukázala, že dochvíľnosť sa
zotavovala už pred spustením nového systému. Revidovaná správa agentúry
použila úplný viacročný regulačný diagram a priamo novému systému pripísala
skromnejšie, ale lepšie obhájiteľné zlepšenie.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom štatistickej gramotnosti je predídené nesprávne nasmerovanie:
organizácia, ktorá zlepšenie správne pripíše alebo šum správne rozpozná ako
šum, investuje ďalšie prostriedky tam, kde skutočne pomôžu, namiesto naháňania
fantómového efektu. Maloobchodný príklad vyššie je typický: firma, ktorá
verila, že samotná politika revízie priniesla 25-percentné zlepšenie, by mohla
podinvestovať iné skutočné faktory alebo nadhodnotiť hodnotu politiky tak, že
to zavádza budúce rozhodnutia.

Celkové náklady štatistickej prísnosti sú najmä zmenou návyku, nie novými
nástrojmi: medián namiesto priemeru, kontrola veľkosti vzorky pred reakciou,
dlhšia základná línia pred vyhlásením víťazstva. Tieto návyky sa osvoja lacno
a predchádzajú oveľa väčším a ťažšie zistiteľným nákladom rozhodnutí
prijatých na sebavedomých nesprávnych záveroch.

## Antivzory a úskalia

- **Uvádzanie priemeru pri vychýlených časových údajoch:** skryje typický
  prípad aj chvost za jedno zavádzajúce číslo.
- **Reakcia na percento bez viditeľnej veľkosti vzorky:** berie šum z hŕstky
  udalostí ako stabilný a zmysluplný trend.
- **Pripisovanie zásluh zásahu bez vylúčenia regresie k priemeru:** bežná,
  ľahko urobená a ťažko postrehnuteľná chyba.
- **Tvrdenie o kauzalite z korelácie bez zváženia rušivých faktorov:**
  zveličuje to, čo údaje skutočne podporujú.
- **Porovnanie jedinej snímky pred a po namiesto dlhšej základnej línie:**
  nedokáže rozlíšiť skutočný posun od bežnej variácie.
- **Naznačovanie väčšej presnosti, než údaje podporujú, v správach pre
  vedenie:** pozýva k prehnanej reakcii na šum alebo k odmietnutiu skutočného
  signálu.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky sa uvádzajú ako surové priemery a
  jednorazové snímky pred a po bez ohľadu na veľkosť vzorky, vychýlenie či
  variáciu základnej línie.
- **Úroveň 2, Rozvoj:** Niektorí analytici neformálne používajú mediány alebo
  percentily, ale neexistuje dôsledná prax v organizácii a rušivé faktory sa
  zriedka preverujú.
- **Úroveň 3, Štandardizácia:** Mediány a percentily sú predvolené pre
  vychýlené časové metriky; veľkosti vzoriek sa v celej organizácii
  zobrazujú popri percentuálnych metrikách.
- **Úroveň 4, Riadenie:** Regulačné diagramy s historickými základnými líniami
  sú štandardnou praxou pre každé tvrdenie o skutočnom posune; rušivé
  premenné sa aktívne zvažujú pred kauzálnymi tvrdeniami vo výkazoch.
- **Úroveň 5, Orchestrácia:** Štatistická prísnosť je zabudovaná do samotných
  nástrojov, dashboardy predvolene zobrazujú percentily a regulačné pásma a
  organizácia vie preukázať, že konkrétne minulé rozhodnutie bolo opravené,
  pretože štatisticky naivné čítanie zachytili skôr, než ovplyvnilo
  stratégiu.

## Námety na diskusiu

1. Ktoré z titulkov nášho dashboardu by vyzerali inak, keby sme priemer nahradili mediánom?
2. Zmenili sme niekedy rozhodnutie preto, že percento vychádzalo z oveľa menšej vzorky, než sme predpokladali?
3. Ktorý nedávny príbeh „túto metriku sme zlepšili“ by sme mali preveriť na regresiu k priemeru?
4. Kde môžu byť dve naše metriky korelované cez skrytú tretiu príčinu a nie tak, že jedna poháňa druhú?
5. Ukazujú naše najdôležitejšie grafy normálny rozsah variácie, alebo len jednu trendovú čiaru?

## Hlavné poznatky

- Pri vychýlených časových inžinierskych metrikách uprednostňujte **mediány a
  percentily** pred priemermi.
- **Percento z malej vzorky** berte ako zašumené a povedzte to výslovne,
  namiesto reakcie ako na stabilný trend.
- Pred pripísaním zásluhy zásahu za zlepšenie po nezvyčajne zlej hodnote si
  dajte pozor na **regresiu k priemeru**.
- **Korelácia nie je kauzalita**; pred kauzálnym tvrdením aktívne hľadajte
  rušivé premenné.
- Na rozlíšenie skutočného posunu od bežného šumu používajte **regulačný
  diagram so skutočnou historickou základnou líniou**, nie jedinú snímku pred
  a po.

## Odkazy a ďalšie čítanie

- *The Signal and the Noise*, by Nate Silver (rozlíšenie skutočného signálu
  od šumu v nedokonalých údajoch).
- *How to Measure Anything*, by Douglas W. Hubbard (štatistické uvažovanie pre
  meranie v organizáciách).
- *Understanding Variation: The Key to Managing Chaos*, by Donald J.
  Wheeler (regulačné diagramy a rozlíšenie variácie zo všeobecných a
  osobitných príčin).
- *Thinking, Fast and Slow*, by Daniel Kahneman (kognitívne skreslenia vrátane
  regresie k priemeru a ilúzie kauzálneho príbehu).
- *The Visual Display of Quantitative Information*, by Edward R. Tufte
  (poctivé a integritné zobrazovanie kvantitatívnych údajov).
