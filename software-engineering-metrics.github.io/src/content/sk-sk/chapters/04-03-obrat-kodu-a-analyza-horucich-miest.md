# 4.3 Obrat kódu a analýza horúcich miest

## Prehľad a motivácia

**Obrat kódu** (code churn) meria, ako často sa súbor či modul v čase mení:
pridané, upravené a zmazané riadky v po sebe idúcich commitoch. Sám osebe je
obrat pomerne slabý signál: niektoré súbory sa menia často, pretože sa na nich
aktívne a zdravo pracuje, a niektoré sa menia zriedka, pretože sú stabilné a
správne, nie zanedbané. Skutočná diagnostická sila prístupu tejto témy
pochádza zo spojenia obratu so zložitosťou (téma 4.1): súbor, ktorý sa zároveň
často mení aj je veľmi zložitý, **horúce miesto** (hotspot), je neúmerne
pravdepodobným zdrojom chýb a brzdou rýchlosti tímu a empirický výskum to
dôsledne potvrdzuje v mnohých kódových základniach a organizáciách.

**Analýza horúcich miest**, spopularizovaná prácou Adama Tornhilla o
softvérovej analytike, je cenná práve tým, že na nájdenie svojich cieľov
nepotrebuje ručný prieskum ani subjektívny úsudok. História [správy verzií](https://en.wikipedia.org/wiki/Version_control)
už obsahuje všetko potrebné na automatický výpočet obratu aj, spolu s
nástrojmi statickej analýzy, zložitosti pre každý súbor kódovej základne.
To tímu či organizácii umožňuje so skutočnými dôkazmi, nie anekdotou či
najhlasnejšou sťažnosťou na retrospektíve, presne určiť, ktorý malý zlomok
kódovej základne si ako prvý zaslúži pozornosť refaktoringu.

Pre veľké tímy analýza horúcich miest rieši skutočný problém prideľovania:
kódová základňa so státisícmi riadkov má oveľa viac kódu, než si ktorýkoľvek
tím môže dovoliť komplexne refaktorovať, a intuícia o tom, kde sú najhoršie
problémy, sa často mýli, skreslená tým, kto sa naposledy sťažoval, alebo tým,
ktorý súbor skúsený inžinier náhodou nemá rád. Podniky a štátne organizácie
spravujúce veľké dlhožijúce kódové základne sa na túto prioritizáciu založenú
na údajoch spoliehajú, aby skutočne vzácny rozpočet na refaktoring smeroval ku
kódu s najväčším návratom.

## Kľúčové zásady

- **Samotný obrat je slabý signál; obrat spojený so zložitosťou je silný.**
  Skutočné horúce miesto určuje kombinácia, nie ktorákoľvek metrika sama.
- **Analýza horúcich miest nevyžaduje ručný prieskum.** História správy verzií
  už obsahuje všetko na automatický výpočet.
- **Horúce miesto je signál na prioritizáciu, nie automatický verdikt.** O tom,
  aký krok konkrétne miesto vyžaduje, stále rozhoduje ľudský úsudok.
- **Častá zmena nie je sama zlá.** Časť obratu odráža zdravý aktívny vývoj, nie
  problém kvality.
- **Táto analýza sa škáluje presne tam, kde intuícia zlyháva**: vo veľkých
  kódových základniach, ktoré nikto nevie prejsť a prioritizovať po pocite.

## Odporúčania

### Obrat a zložitosť počítajte spolu a zoraďujte podľa ich kombinácie

Z histórie správy verzií získajte frekvenciu zmien na súbor za zmysluplné
obdobie, zvyčajne šesť mesiacov až rok, a spárujte ju s mierou zložitosti
(téma 4.1) pre tie isté súbory. Súbory zoraďte podľa kombinácie, bežne
súčinu obratu a zložitosti, nie podľa jednej z metrík samotnej, pretože práve
túto kombináciu podkladový výskum dôsledne spája so zvýšenou mierou chýb a
nákladmi na údržbu.

### Hlavné horúce miesta preskúmajte ľudským úsudkom skôr, než budete konať

Zoradený zoznam horúcich miest určuje kandidátov na pozornosť, nie automatický
zoznam krokov. Každé z hlavných miest preskúmajte ľudským okom: je to
skutočne zle navrhnutý kód, ktorý potrebuje refaktoring, alebo súbor, ktorý sa
legitímne musí často meniť, lebo je v centre aktívnej a vyvíjajúcej sa
obchodnej logiky, pričom vtedy môže byť prioritou lepšie testy či jasnejšia
dokumentácia namiesto štrukturálneho prepisu. Zrkadlí to rozlíšenie
podstatnej a náhodnej zložitosti z témy 4.1, uplatnené na spojený signál
obratu a zložitosti.

### Horúce miesta porovnávajte s údajmi o incidentoch a chybách

Kde sú k dispozícii, overte, či určené horúce miesta korelujú so skutočnými
produkčnými incidentmi (téma 6.2) alebo údajmi o uniknutých chybách (téma
5.1). Silná korelácia potvrdzuje, že analýza je pre vašu konkrétnu základňu
skutočne prediktívna, a posilňuje obchodné odôvodnenie konania; slabá či
žiadna korelácia naznačuje buď problém s kvalitou údajov, alebo že obrat a
zložitosť vo vašom kontexte nie sú správnou kombináciou signálov na
prioritizáciu.

### Trend horúcich miest sledujte v po sebe idúcich analýzach, nie len v jednej snímke

Analýzu horúcich miest opakujte pravidelne, bežne štvrťročne, a sledujte, či sa
predtým určené miesta zlepšujú, zhoršujú alebo sú vyriešené a či vznikajú
nové. Horúce miesto, ktoré pretrváva cez viacero cyklov analýzy napriek
opakovanému označeniu, naznačuje, že sa nápravné úsilie v skutočnosti
neuplatnilo alebo že predchádzajúci pokus neriešil skutočný podkladový
problém.

### Údaje o horúcich miestach používajte ako podklad tímových rozhovorov o
prioritách, nie ako náhradu

Analýzu horúcich miest predkladajte ako dôkaz do diskusie o prioritách, nie
ako automatický príkaz, ktorý prebíja kontextový úsudok tímu o tom, čo je
práve najdôležitejšie. Tím môže mať dobré a legitímne dôvody známe horúce
miesto dočasne odsunúť, napríklad blížiaci sa plánovaný prepis robí postupný
refaktoring zbytočným, a analýza má tento rozhovor informovať, nie nahrádzať.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Prioritizácia podľa intuície | Rýchla, bez nástrojov, využíva kontextovú znalosť tímu | Skreslená nedávnosťou, osobnou preferenciou a tým, kto sa najhlasnejšie sťažuje |
| Samotný obrat | Jednoducho sa počíta | Sám slabý signál; častá zmena nie je sama zlá |
| Obrat spojený so zložitosťou (analýza horúcich miest) | Silný, dôkazový, automaticky z existujúcich údajov | Vyžaduje spojenie dvoch zdrojov údajov a výklad s úsudkom |
| Analýza porovnaná s údajmi o incidentoch | Overená, najsilnejší dôkaz na prioritizáciu | Vyžaduje spoľahlivé prepojenie incidentu s kódom, ktoré nemá každá organizácia |

Hlavným napätím je **dôkaz verzus kontext**. Analýza horúcich miest poskytuje
objektívne a škálovateľné dôkazy, ktorým sa intuitívna prioritizácia vo veľkej,
neznámej či dlhožijúcej základni nevyrovná, ale chýba jej kontextový úsudok
tímu o tom, prečo dané horúce miesto práve teraz má alebo nemá význam. Napätie
vyriešte tak, že analýzu budete brať ako dôkazový základ rozhovoru o
prioritách, spojený s vlastným kontextovým úsudkom tímu o načasovaní a
kompromisoch, nikdy ho nenahrádzajúci.

## Otázky na diskusiu s vaším tímom

1. **Aké je našich päť hlavných horúcich miest podľa obratu a zložitosti spolu
   a zhodovalo by sa to poradie s intuíciou tímu, kde sú najhoršie problémy?**
   Spustite analýzu a porovnajte výsledok s tým, čo by tím hádal pred videním
   údajov; rozdiely bývajú najcennejším zistením.

2. **Korelujú určené horúce miesta so skutočnými produkčnými incidentmi či
   údajmi o uniknutých chybách?** Ak máte údaje na overenie, urobte to priamo;
   ak nie, už táto medzera sama stojí za pomenovanie ako cieľ na vybudovanie.

3. **Je podkladovým problémom nášho súčasného hlavného horúceho miesta
   podstatná zložitosť, ktorá legitímne vyžaduje časté zmeny, alebo náhodná,
   ktorú by refaktoring skutočne opravil?** Prejdite súbor spolu a tento úsudok
   urobte výslovne namiesto predpokladu ktorejkoľvek odpovede.

4. **Pretrvalo niektoré predtým určené horúce miesto cez viacero cyklov
   analýzy napriek označeniu?** Ak áno, poctivo preskúmajte prečo: náprava sa
   nikdy v skutočnosti neskúsila, alebo predchádzajúci pokus neriešil skutočnú
   príčinu.

5. **Prioritizujeme dnes refaktoring na základe dôkazov, alebo podľa toho, kto
   sa naposledy či najhlasnejšie sťažoval?** Buďte úprimní o skutočnom
   súčasnom procese prioritizácie a o tom, ako sa porovnáva s tým, čo by
   navrhla analýza horúcich miest založená na dôkazoch.

6. **Čo by nás stálo, na miere chýb či spomalení dodávania, nechať súčasné
   hlavné horúce miesto ďalší rok neriešené?** Táto otázka vynucuje konkrétny
   odhad nákladov, o ktorý sa dá rozhodnutie o prioritách oprieť, namiesto
   toho, aby horúce miesto ostalo abstraktnou a ľahko odsúvanou obavou.

## Pohľad podľa sektorov

**Startup.** Formálna analýza horúcich miest je pri malej mladej kódovej
základni, ktorú celý tím kolektívne drží v hlave, zvyčajne zbytočná. Technika
sa stáva cennou práve vtedy, keď základňa prerastie veľkosť, pri ktorej
ktokoľvek dokáže spoľahlivo určiť najhoršie miesta iba z pamäti, často niekde
v prvom či druhom roku trvalého rastu.

**Malá firma.** Bezplatné alebo lacné nástroje dokážu údaje o obrate získať
priamo z existujúcej histórie správy verzií s minimálnym nastavením; spojte ich
s akýmikoľvek údajmi o zložitosti, ktoré už vykazuje existujúci linter či
nástroj statickej analýzy, namiesto investície do vyhradeného komerčného
softvéru na analýzu horúcich miest v tomto rozsahu.

**Podnik.** Práve tu prioritizácia založená na dôkazoch prináša najväčší
návrat, pretože intuícia v rozsahu základne so stovkami služieb a tisíckami
súborov skutočne zlyháva. Investujte do pravidelného spúšťania tejto analýzy v
celej základni a porovnávania s údajmi o incidentoch, aby ste vybudovali
overené a obhájiteľné odôvodnenie investície do refaktoringu.

**Štát.** Dlhožijúce, niekedy desiatky rokov staré systémy sú prirodzene
vhodné na analýzu horúcich miest, pretože nahromadená história správy verzií
dáva bohatý dlhodobý signál o tom, ktoré časti systému sa časom naozaj
ukázali problematické. Tento dôkazový prístup je zároveň presvedčivým a
konkrétnym nástrojom na zdôvodnenie investície do modernizácie pred
zainteresovanými, ktorým na schválenie financií nestačí neformálny názor
inžiniera.

## Príklady

**Podnik.** Platforma spracovania poistných udalostí poisťovne, s vyše dvoma
miliónmi riadkov kódu v desiatkach služieb, nahromadila roky neformálnych
sťažností na „modul overovania nárokov“ ako problematický, ale z týchto
sťažností nikdy nevzišla formálna prioritizácia. Analýza horúcich miest
spájajúca šesť mesiacov údajov o obrate so skóre zložitosti určila ako
skutočné hlavné horúce miesto úplne iný súbor, spoločnú utilitu na prepočet
mien zahrabanú hlboko v málo rozoberanej závislosti, ktorá sa nikdy
neobjavila v žiadnej sťažnosti na retrospektíve. Porovnanie s údajmi o
incidentoch potvrdilo, že táto utilita bola za predchádzajúci rok zapletená do
neúmerného podielu chýb finančných výpočtov, a cielený refaktoring práve tejto
utility namiesto modulu, ktorý všetci neformálne obviňovali, priniesol v
nasledujúcom štvrťroku merateľný pokles súvisiacich incidentov.

**Štát.** Desiatky rokov starý systém vodičských preukazov štátnej agentúry
motorových vozidiel prešiel analýzou horúcich miest v rámci obchodného
odôvodnenia modernizácie. Analýza určila malý zhluk súborov predstavujúcich
menej než 3 % celej základne, zodpovedný za neúmerný podiel obratu aj
zložitosti, a porovnanie so záznamom incidentov agentúry ukázalo, že ten istý
zhluk stál za takmer 40 % všetkých nahlásených chýb systému za predchádzajúce
tri roky. Toto konkrétne a dôkazové zistenie, oveľa presvedčivejšie než
všeobecné tvrdenie, že „systém je starý a treba ho modernizovať“, sa stalo
ústredným bodom úspešnej rozpočtovej požiadavky na cielené postupné
modernizačné úsilie zamerané práve na tento zhluk namiesto oveľa drahšej
úplnej výmeny systému.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom analýzy horúcich miest je cielená investícia založená na dôkazoch:
oba príklady vyššie ukazujú prípad, keď formálna analýza presmerovala
pozornosť refaktoringu z miesta, na ktoré ju sústredili neformálne sťažnosti,
na miesto, kde údaje skutočne ukázali problém, a priniesla merateľne lepší
návrat než nezacielená či intuitívna investícia.

Celkové náklady vlastníctva sú nízke, pretože údaje o obrate pochádzajú
priamo z existujúcej histórie správy verzií a údaje o zložitosti sú zvyčajne
už dostupné z nástrojov statickej analýzy (téma 4.4); hlavnou investíciou je
úsilie o pravidelnú analýzu a čas ľudského úsudku na výklad výsledkov a
rozhodnutie o kroku, ktorý si každé určené horúce miesto zaslúži.

## Antivzory a úskalia

- **Používanie samotného obratu bez zložitosti:** sám slabý signál, ktorý môže
  zdravý aktívne vyvíjaný kód označiť ako falošne pozitívny.
- **Brať poradie horúcich miest ako automatický zoznam krokov bez ľudského
  úsudku:** prehliadne rozlíšenie podstatnej a náhodnej zložitosti, ktoré
  určuje správnu reakciu.
- **Prioritizovať refaktoring podľa najhlasnejšej sťažnosti namiesto dôkazov:**
  často odvedie úsilie preč od miesta, kde údaje skutočne ukazujú problém.
- **Nikdy neporovnať horúce miesta s údajmi o incidentoch či chybách:**
  prehliadne overovací krok, ktorý posilňuje argument konať podľa analýzy.
- **Spustiť analýzu raz a nikdy ju neopakovať:** unikne, či nápravné úsilie v
  čase naozaj funguje.
- **Ignorovať opakovane označené horúce miesto bez skúmania, prečo náprava
  nezabrala:** premrhá diagnostickú hodnotu opakovanej analýzy.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Priority refaktoringu určuje intuícia či objem
  sťažností bez údajov o obrate či zložitosti.
- **Úroveň 2, Rozvoj:** Niektoré tímy neformálne kontrolujú údaje o obrate či
  zložitosti, ale chýba dôsledná celoorganizačná prax analýzy horúcich miest.
- **Úroveň 3, Štandardizácia:** Analýza horúcich miest spájajúca obrat a
  zložitosť beží pravidelne a dôsledne informuje prioritizáciu refaktoringu v
  celej organizácii.
- **Úroveň 4, Riadenie:** Horúce miesta sa na overenie analýzy porovnávajú s
  údajmi o incidentoch a chybách a trend v po sebe idúcich cykloch sa aktívne
  sleduje.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne merateľné
  zlepšenia miery chýb či dodávania z investície do refaktoringu na základe
  horúcich miest a analýza je bežným dôveryhodným vstupom inžinierskych
  investičných rozhodnutí.

## Námety na diskusiu

1. Ako by vyzeral zoznam našich hlavných horúcich miest, keby sme analýzu spustili dnes?
2. Zhodoval by sa ten zoznam s neformálnym pocitom tímu o najhorších miestach, alebo by mu odporoval?
3. Máme údaje na porovnanie horúcich miest so skutočnými incidentmi?
4. Pretrval známy problémový úsek napriek predchádzajúcim pokusom o opravu a prečo?
5. Čo by nás stálo nechať súčasné hlavné horúce miesto ďalší rok neriešené?

## Hlavné poznatky

- **Obrat spojený so zložitosťou** určuje skutočné horúce miesta oveľa
  spoľahlivejšie než ktorákoľvek metrika sama.
- Analýza horúcich miest nevyžaduje **ručný prieskum**; vypočíta sa automaticky
  z existujúcich údajov správy verzií a statickej analýzy.
- Poradie horúcich miest berte ako **dôkaz na prioritizáciu**, nie automatický
  verdikt; ľudský úsudok je stále potrebný.
- Horúce miesta **porovnajte s údajmi o incidentoch a chybách**, aby ste
  analýzu overili a posilnili argument konať.
- Horúce miesta sledujte **v po sebe idúcich cykloch analýzy**, aby ste
  potvrdili, že náprava naozaj funguje, nie len ako jednorazovú snímku.

## Odkazy a ďalšie čítanie

- *Your Code as a Crime Scene*, by Adam Tornhill (základný text o analýze
  horúcich miest spájajúcej obrat a zložitosť z údajov správy verzií).
- *Software Design X-Rays*, by Adam Tornhill (ďalšie techniky behaviorálnej
  analýzy kódu z histórie správy verzií).
- Nagappan, Nachiappan, and Thomas Ball, "Use of Relative Code Churn
  Measures to Predict System Defect Density," *ICSE* (2005): empirický výskum
  vzťahu medzi obratom a hustotou chýb.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (techniky na riešenie náhodnej zložitosti po jej určení).
