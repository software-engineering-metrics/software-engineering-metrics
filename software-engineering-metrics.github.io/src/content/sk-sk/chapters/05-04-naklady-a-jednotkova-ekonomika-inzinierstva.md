# 5.4 Náklady a jednotková ekonomika inžinierstva

## Prehľad a motivácia

Táto téma obracia časť 5 výslovne k financiám: ako vyjadriť inžinierske
náklady v pojmoch, ktoré finančný zainteresovaný vie priamo použiť, a ako
vybudovať **jednotkovú ekonomiku**, náklady vyjadrené na zmysluplnú jednotku
výstupu či používania, namiesto nepriehľadnej súhrnnej rozpočtovej položky
oddelenia. Inžinierske náklady sú v softvérom poháňanej organizácii zvyčajne
najväčšou ovplyvniteľnou výdavkovou položkou a napriek tomu im finančná
funkcia často rozumie najmenej, pretože sa vykazujú ako jediné veľké číslo s
malou viditeľnosťou toho, čo ho poháňa a ako sa škáluje s rastom. Táto téma
existuje na zaplnenie tejto medzery, pretože vedúci inžinierstva, ktorý v
konkrétnych finančných pojmoch nevie odpovedať na otázku „koľko nás stojí
prevádzkovať tento systém“ alebo „ako sa naše náklady škálujú s rastom“, je v
každom rozpočtovom rozhovore v skutočnej nevýhode.

Konkrétna disciplína, ktorú táto téma odporúča, jednotková ekonomika, znamená
vyjadrovať náklady na nasadenie, na obslúženého zákazníka, na spracovanú
transakciu alebo na inú jednotku, na ktorej podniku skutočne záleží, namiesto
len celkových nákladov na ľudí či celkových výdavkov za cloud. Toto
prerámcovanie priamo súvisí so zásadou výsledkov pred výstupmi z témy 1.3:
klesajúce celkové náklady nie sú automaticky dobré, ak pochádzajú z obsluhy
menšieho počtu zákazníkov, a rastúce celkové náklady nie sú automaticky zlé,
ak pochádzajú z obsluhy úmerne oveľa väčšieho počtu. Jednotková ekonomika
robí trendy nákladov vyložiteľnými, nie len viditeľnými.

Pre veľké tímy je táto disciplína tým, čo mení inžinierske financie z čiernej
skrinky na čitateľný a riaditeľný systém. Podniky používajú jednotkovú
ekonomiku na férové porovnanie nákladovej efektivity rôznych produktov,
platforiem či tímov; štátne organizácie používajú tú istú disciplínu na
preukázanie fiškálnej zodpovednosti a na dôkazový argument za investíciu do
infraštruktúry, ktorá časom zníži náklady na obslúženého občana.

## Kľúčové zásady

- **Samotné celkové náklady sa bez menovateľa nedajú vyložiť.** Jednotková
  ekonomika, náklady na zmysluplnú jednotku, mení nepriehľadné číslo na
  použiteľný trend.
- **Vyberte jednotku, ktorá odráža skutočnú obchodnú či misijnú hodnotu,** nie
  svojvoľný či ľahko obchádzateľný menovateľ.
- **Náklady majú viacero zložiek: ľudí, infraštruktúru a nástroje.** Sledujte
  ich samostatne, pretože každá má iný nákladový ťahač a inú páku.
- **Praktiky FinOps prinášajú do nákladov na cloud tú istú prísnosť, akú táto
  kniha prináša do metrík dodávania a kvality.** Náklady berte ako merateľné a
  riadiťelné, nie ako nevyhnutnú nepriehľadnú danosť.
- **Klesajúce celkové náklady nie sú automaticky dobré a rastúce nie sú
  automaticky zlé** bez overenia, čo sa súčasne stalo s jednotkovou mierou.

## Odporúčania

### Vyberte jednotku odrážajúcu skutočne dodanú hodnotu, nie svojvoľný menovateľ

Na výpočet jednotkovej ekonomiky zvoľte jednotku, ktorá naozaj sleduje obchodnú
či misijnú hodnotu: náklady na obslúženého zákazníka, na spracovanú transakciu,
na nasadenie alebo na vybavenú interakciu občana pri verejnej službe. Vyhnite
sa menovateľu, ktorý sa priveľmi ľahko nafúkne, aby pomer vyzeral lepšie,
napríklad vnútornému prevažne ľubovoľnému počtu, ktorý nezodpovedá žiadnej
skutočnej vonkajšej jednotke dodanej hodnoty.

### Oddeľte náklady na ľudí, infraštruktúru a nástroje

Inžinierske náklady majú aspoň tri odlišné zložky s rôznymi ťahačmi a rôznymi
pákami: náklady na ľudí (platy, benefity, krátkodobo prevažne fixné), náklady
na infraštruktúru (výdavky za cloud, prevažne premenlivé podľa používania a
priamo optimalizovateľné inžinierskou praxou) a náklady na nástroje a licencie
(často fixné na miesto alebo stupňovité podľa používania). Sledujte ich
samostatne namiesto jedného zmiešaného súčtu, pretože rastúci súčet poháňaný
infraštruktúrou rastúcou so skutočným rastom vyžaduje úplne inú reakciu než
rovnaký nárast poháňaný neriadeným bujnením nástrojov.

### Na náklady cloudovej infraštruktúry uplatnite disciplínu FinOps

**[FinOps](https://en.wikipedia.org/wiki/FinOps)** je disciplína vnášajúca
finančnú zodpovednosť do premenlivých výdavkov za cloud prostredníctvom
spolupráce inžinierstva, financií a obchodných tímov naprieč funkciami.
Priamo uplatnite jej základné praktiky: označujte cloudové zdroje podľa tímu a
služby na priradenie nákladov, pravidelne porovnávajte výdavky s rozpočtom a
nákladovú efektivitu infraštruktúry (náklady na jednotku skutočného
používania) berte ako inžiniersku metriku, ktorú sa oplatí zámerne
optimalizovať, nie ako nevyhnutnú fixnú réžiu, ktorú treba jednoducho prijať.

### Sledujte trend jednotkových nákladov v čase a pohyb výslovne preskúmajte

Jediná snímka jednotkových nákladov je menej užitočná než ich trend: klesajú
náklady na obslúženého zákazníka, keď platforma dozrieva a rastie (znak
skutočných ziskov efektivity), alebo rastú (znak hromadiacej sa neefektivity,
technického dlhu zvyšujúceho náklady na údržbu alebo posunu v zmesi
obsluhovaných zákazníkov k náročnejším segmentom). Výraznú zmenu trendu
jednotkových nákladov výslovne preskúmajte namiesto vykázania čísla bez
vysvetlenia.

### Údaje o nákladoch prepájajte s metrikami technického dlhu a kvality z iných častí knihy

Rastúce náklady na infraštruktúru či údržbu na jednotku sú niekedy priamym a
merateľným dôsledkom nahromadeného technického dlhu (téma 4.5) alebo množenia
horúcich miest zložitosti (téma 4.1, téma 4.3): neefektívne cesty kódu,
redundantná infraštruktúra a zle optimalizované dopyty sa nakoniec všetky
prejavia ako zvýšené jednotkové náklady. Rastúce jednotkové náklady použite
ako jeden vstup, popri signáloch obratu a zložitosti z časti 4, do diskusie o
prioritách dlhu, pretože položka dlhu s preukázaným merateľným dopadom na
náklady má silnejší argument za investíciu do nápravy než samotná nevyčíslená
sťažnosť na kvalitu.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Vykazovanie len celkových nákladov | Jednoduché, zodpovedá bežnému prideľovaniu rozpočtu | Bez menovateľa sa nedá vyložiť; skrýva trendy efektivity |
| Jednotková ekonomika s dobre zvoleným menovateľom | Vyložiteľná, použiteľná, porovnateľná v čase a naprieč tímami | Vyžaduje starostlivosť pri výbere skutočne zmysluplnej a ťažko obchádzateľnej jednotky |
| Zmiešané vykazovanie (ľudia, infraštruktúra, nástroje spolu) | Jednoduché jediné číslo | Zahmlieva, ktorý nákladový ťahač sa skutočne mení a prečo |
| Oddelené zložky nákladov | Odhalí správnu páku pre daný trend nákladov | Vyžaduje podrobnejšiu infraštruktúru na priradenie a sledovanie nákladov |

Hlavným napätím je **jednoduchosť verzus použiteľnosť**. Jediné číslo
celkových nákladov sa ľahko vykazuje a zodpovedá tomu, ako mnohé organizácie
prideľujú rozpočet, ale zahmlieva to, čo zmeny nákladov poháňa, aj to, či
tieto zmeny odrážajú skutočnú efektivitu alebo skutočný rast. Napätie vyriešte
investíciou do o niečo zložitejšej jednotkovej ekonomiky a oddeleného
vykazovania zložiek, ktoré táto téma odporúča, pretože výsledná použiteľnosť,
presné vedomie, ktorou pákou potiahnuť, keď sa náklady pohnú, stojí za skromné
dodatočné úsilie o sledovanie pre každú organizáciu nad rámec najmenšieho
rozsahu.

## Otázky na diskusiu s vaším tímom

1. **Sledujeme inžinierske náklady na zmysluplnú jednotku (zákazník,
   transakcia, nasadenie), alebo len ako nepriehľadný súčet?** Ak existuje len
   súčet, určite, ktorá jednotka by náš trend nákladov urobila skutočne
   vyložiteľným, a prediskutujte, čo by stálo začať ju sledovať.

2. **Vieme súčasné náklady rozdeliť na zložky ľudí, infraštruktúry a nástrojov
   a vieme, ktorá poháňa akúkoľvek nedávnu zmenu?** Pozrite sa na skutočný
   rozpis nákladov, ak existuje, a overte, či je dosť podrobný na sebaistú
   odpoveď.

3. **Uplatnili sme na náklady cloudovej infraštruktúry praktiky FinOps,
   označovanie a priraďovanie, alebo je to jediná nepriradená položka?** Ak
   výdavky nemožno priradiť konkrétnym tímom či službám, prediskutujte, ako by
   vyzeral prvý krok ku skutočnému priradeniu.

4. **Pohol sa nedávno náš trend jednotkových nákladov výrazne jedným či druhým
   smerom a vieme prečo?** Preskúmajte skutočný nedávny pohyb, ak existuje, a
   zistite, či ho viete s istotou vysvetliť, alebo ostáva záhadou.

5. **Koreluje súčasný trend nákladov na infraštruktúru s niektorým signálom
   technického dlhu či horúcich miest zložitosti z časti 4?** Tieto zdroje
   údajov výslovne porovnajte a pozrite sa, či sa objaví prepojenie, ktoré by
   mohlo posilniť odôvodnenie nápravy dlhu.

6. **Keby sa nás zajtra finančný zainteresovaný opýtal „koľko nás stojí
   obslúžiť ešte jedného zákazníka“, vedeli by sme s istotou odpovedať?** Táto
   konkrétna praktická otázka overuje, či je jednotková ekonomika skutočne
   vybudovaná a pripravená, alebo len teoretická ambícia.

## Pohľad podľa sektorov

**Startup.** Jednotková ekonomika má obrovský význam skoro, pretože investori aj
zakladatelia potrebujú vedieť, či náklady na obsluhu každého ďalšieho zákazníka
smerujú k udržateľnosti, alebo k obchodnému modelu, ktorý sa nedá škálovať.
Sledujte to od veľmi skorej fázy, hoci aj hrubými odhadmi, namiesto čakania,
kým firma narastie dosť na zdôvodnenie formálnych nástrojov FinOps.

**Malá firma.** Fakturačné dashboardy poskytovateľov cloudu zvyčajne dávajú
dosť základnej viditeľnosti nákladov bez vyhradených nástrojov FinOps; hlavnou
disciplínou je zvoliť rozumnú jednotku (náklady na zákazníka či transakciu) a
pravidelne kontrolovať trend namiesto pohľadu len na celkový účet izolovane.

**Podnik.** Prax FinOps a sledovanie oddelených zložiek nákladov sú v tomto
rozsahu nevyhnutné, pretože výdavky za cloud môžu predstavovať veľmi veľkú a
často málo preverovanú rozpočtovú položku roztrúsenú medzi mnohými tímami.
Investujte do poriadneho označovania na priradenie nákladov a vyhradeného rytmu
kontroly nákladov a jednotkovú ekonomiku použite na férové porovnanie nákladovej
efektivity medzi produktovými radmi či platformami.

**Štát.** Fiškálna zodpovednosť a preukázateľná nákladová efektivita priamo
súvisia so zdôvodnením rozpočtu a verejnou zodpovednosťou. Jednotková
ekonomika vyjadrená ako náklady na obslúženého občana či spracovanú transakciu
je pre rozpočtové výbory často oveľa presvedčivejšou a vyložiteľnejšou metrikou
než surový celkový výdavok a priamo podporuje odôvodnenie investície do
infraštruktúry, ktorá časom zníži náklady na jednotku.

## Príklady

**Podnik.** Finančný tím firmy poskytujúcej softvér ako službu znepokojovalo
niekoľko štvrťrokov po sebe rastúce celkové výdavky za cloudovú
infraštruktúru a pôvodne predpokladal neefektivitu či plytvanie. Analýza
jednotkovej ekonomiky, náklady na aktívneho zákazníka, ukázala, že jednotkové
náklady v skutočnosti stabilne klesali, hoci celkové výdavky rástli, pretože
počet zákazníkov rástol rýchlejšie než náklady na infraštruktúru, teda
skutočné zlepšenie efektivity zakryté pohľadom len na súčet. Toto
prerámcovanie posunulo finančný rozhovor z „prečo inžinierstvo míňa viac“ na
„ako túto efektívnu škálovateľnosť udržať“, čo je podstatne produktívnejšia
diskusia, ktorá predišla zbytočnému a potenciálne škodlivému príkazu na
škrtanie nákladov, ktorý by zasiahol skutočne zdravé výdavky poháňané rastom.

**Štát.** Agentúru digitálnych služieb štátnej správy požiadali, aby zdôvodnila
pokračujúcu investíciu do cloudovej infraštruktúry rozpočtovému výboru, ktorý
porovnával náklady so zdedeným lokálnym systémom, ktorý nahrádza. Analýza
jednotkovej ekonomiky, náklady na spracovanú transakciu občana, ukázala, že
jednotkové náklady nového cloudového systému sú podstatne nižšie než pri
zdedenom, napriek vyššiemu nominálnemu súčtu, pretože nový systém spracúval
oveľa väčší objem transakcií s rovnakým či nižším celkovým rozpočtom na
infraštruktúru. Toto porovnanie jednotkových nákladov namiesto ťažšie
vyložiteľného porovnania súčtov sa stalo ústredným dôkazom v úspešnom argumente
za pokračujúcu a rozšírenú investíciu do cloudu.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dôslednej jednotkovej ekonomiky je obhájiteľná a vyložiteľná odpoveď
na otázku, ktorú sa nakoniec opýta každý finančný zainteresovaný: je toto
míňanie efektívne a škáluje sa udržateľne. Podnikový príklad vyššie ukazuje
riziko chyby: pohľad len na celkové výdavky takmer spustil zbytočný a
kontraproduktívny príkaz na škrtanie nákladov proti míňaniu, ktoré sa na
jednotkovom základe stávalo efektívnejším, nie menej.

Celkové náklady vlastníctva zahŕňajú nástroje na priradenie nákladov (praktiky
označovania FinOps) a analytickú disciplínu oddeľovať zložky nákladov a
sledovať jednotkové trendy v čase. Táto investícia je skromná v porovnaní s
rizikom významného rozpočtového rozhodnutia, škrtnutia výdavkov, ktoré boli
v skutočnosti efektívne, alebo nezachytenia výdavkov, ktoré sa naozaj stávali
neefektívnymi, na základe nedostatočne informovaného pohľadu len na súčet.

## Antivzory a úskalia

- **Vykazovanie celkových nákladov bez menovateľa:** nedá sa vyložiť a skrýva,
  či sa náklady škálujú efektívne.
- **Voľba ľahko obchádzateľnej či svojvoľnej jednotky na výpočet nákladov:**
  vytvára pomer, ktorý lichotí namiesto informovania.
- **Zmiešanie nákladov na ľudí, infraštruktúru a nástroje do jedného čísla:**
  zahmlieva, ktorý ťahač sa skutočne mení a ktorá páka ho rieši.
- **Žiadne priradenie nákladov na cloud (označovanie FinOps):** necháva
  výdavky za infraštruktúru fakticky neriadené a bez zodpovednosti na úrovni
  tímu či služby.
- **Reakcia na zmenu celkových nákladov bez kontroly jednotkového trendu:**
  môže spustiť zbytočný príkaz na škrtanie proti skutočne efektívnym výdavkom
  poháňaným rastom.
- **Nikdy neprepojiť trendy nákladov s údajmi o technickom dlhu či
  zložitosti:** prehliadne vyčíslený a posilnený argument za investíciu do
  nápravy dlhu.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Inžinierske náklady sa vykazujú len ako
  nepriehľadný súčet bez jednotkovej ekonomiky či oddelenia zložiek.
- **Úroveň 2, Rozvoj:** Existuje určitý rozpis nákladov, ale jednotková
  ekonomika je nedôsledná a priradenie nákladov na cloud prevažne chýba.
- **Úroveň 3, Štandardizácia:** Jednotková ekonomika s dobre zvoleným
  menovateľom sa dôsledne sleduje s nákladmi rozdelenými na ľudí,
  infraštruktúru a nástroje v celej organizácii.
- **Úroveň 4, Riadenie:** Sú zavedené praktiky priradenia a kontroly FinOps a
  trendy jednotkových nákladov sa aktívne skúmajú a prepájajú so signálmi
  technického dlhu a kvality.
- **Úroveň 5, Orchestrácia:** Organizácia vie s istotou odpovedať na podrobné
  otázky finančných zainteresovaných o jednotkových nákladoch a údaje o
  nákladoch priamo informujú inžinierske investičné rozhodnutia aj zdôvodnenie
  rozpočtu na najvyššej úrovni.

## Námety na diskusiu

1. Ktorá jednotka by náš trend nákladov urobila skutočne vyložiteľným a sledujeme ju?
2. Vedeli by sme nedávnu zmenu nákladov rozdeliť na zložky ľudí, infraštruktúry a nástrojov?
3. Je niektorá časť našich výdavkov na infraštruktúru dnes nepriradená konkrétnemu tímu či službe?
4. Pohol sa nedávno náš trend jednotkových nákladov a vieme prečo?
5. Kde môžu byť rastúce jednotkové náklady príznakom neriešeného technického dlhu?

## Hlavné poznatky

- **Jednotková ekonomika**, náklady na zmysluplnú jednotku hodnoty, mení
  nepriehľadné číslo celkových nákladov na vyložiteľný a použiteľný trend.
- Vyberte jednotku odrážajúcu **skutočnú obchodnú či misijnú hodnotu** a
  vyhnite sa ľahko obchádzateľnému či svojvoľnému menovateľu.
- Rozdeľte náklady na zložky **ľudí, infraštruktúry a nástrojov**, pretože
  každá má iný ťahač a inú páku.
- Na náklady cloudovej infraštruktúry uplatnite **disciplínu FinOps** vrátane
  označovania na priradenie a pravidelnej kontroly.
- Klesajúce celkové náklady nie sú **automaticky dobré** a rastúce **nie sú
  automaticky zlé** bez overenia jednotkového trendu popri nich.

## Odkazy a ďalšie čítanie

- *Cloud FinOps*, by J.R. Storment and Mike Fuller (základný text o praktikách
  FinOps na riadenie nákladov na cloud).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (vzťah medzi efektivitou dodávania a nákladmi).
- *Site Reliability Engineering*, by Betsy Beyer, Chris Jones, Jennifer
  Petoff, and Niall Richard Murphy, eds. (náklady ako výslovný kompromis pri
  inžinierstve spoľahlivosti).
- FinOps Framework nadácie FinOps Foundation, [finops.org](https://www.finops.org/) (praktické usmernenie
  a model zrelosti pre riadenie financií cloudu).
