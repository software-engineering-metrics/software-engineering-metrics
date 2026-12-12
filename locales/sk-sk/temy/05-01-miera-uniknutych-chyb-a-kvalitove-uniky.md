# 5.1 Miera uniknutých chýb a kvalitové úniky

## Prehľad a motivácia

**Miera uniknutých chýb** meria chyby, ktoré sa dostanú do produkcie a
zasiahnu skutočných používateľov, na rozdiel od chýb zachytených skôr
testovaním, revíziou kódu či statickou analýzou, ktorým sa venuje časť 4 tejto
knihy. Tento rozdiel má obrovský význam: oprava chyby zachytenej pri revízii
kódu stojí minúty a žiadny používateľ ju neuvidí; tá istá chyba, ak unikne do
produkcie, môže stáť hodiny reakcie na incident, skutočnú ujmu zákazníkov a
merateľnú stopu na dôvere. Táto metrika je vo veľmi skutočnom zmysle záverečným
vysvedčením pre všetko, čo pokrýva časť 4, pretože rastúca miera uniknutých
chýb napriek silným vnútorným metrikám kvality (zložitosť, pokrytie, statická
analýza) zvyčajne znamená, že tieto vnútorné signály v skutočnosti nezachytávajú
režimy zlyhania, na ktorých skutočným používateľom záleží.

Táto téma berie uniknuté chyby s vážnosťou, akú si zaslúži ich cena, a zároveň
odoláva pokušeniu brať surový počet ako jednoduchú tabuľu skóre. Nie všetky
chyby sú rovnaké: preklep v zriedka zobrazovanom texte pomocníka a chyba
poškodzujúca údaje v systéme finančných transakcií sú obe technicky uniknuté
chyby a zaobchádzať s nimi rovnako vytvára metriku, ktorá je buď priveľmi
zašumená na konanie, alebo horšie, aktívne zavádza o tom, kde je skutočné
riziko. Hlavné odporúčanie tejto témy, sledovanie vážené závažnosťou s dôsledným
dohľadom nad klasifikáciou chýb, mieri priamo na tento problém.

Pre veľké tímy je miera uniknutých chýb jedným z najjasnejších mostov medzi
vnútornými inžinierskymi metrikami tejto knihy a svetom zameraným na
zákazníkov, ktorého sa týka celá časť 5. Podniky ju využívajú na zdôvodnenie
investícií do testovacích a revíznych praktík z časti 4; štátne organizácie,
kde uniknutá chyba môže znamenať nesprávny výpočet dávky alebo zlyhanú
interakciu s verejnou službou, ju berú ako priamu mieru dôvery verejnosti a
právneho vystavenia, nie len ako vnútornú inžiniersku štatistiku.

## Kľúčové zásady

- **Miera uniknutých chýb je záverečným vysvedčením vnútornej praxe kvality.**
  Rastúca miera napriek silným metrikám časti 4 znamená, že tieto metriky
  nezachytávajú to podstatné.
- **Závažnosť má väčší význam než surový počet.** Chyby vážte podľa skutočného
  dopadu na zákazníkov či podnik, nezaobchádzajte s každým únikom rovnako.
- **Konzistencia klasifikácie je nevyhnutná.** Dva tímy klasifikujúce
  závažnosť rozdielne vytvárajú čísla, ktoré sa nedajú férovo porovnať.
- **Táto metrika je vystavená obchádzaniu cez definíciu,** presne ako miera
  neúspešných zmien (téma 2.10): zúženie toho, čo sa počíta ako „chyba“,
  zlepšuje číslo bez zníženia skutočnej ujmy zákazníkov.
- **Kategorizácia koreňových príčin mení počet na diagnostický nástroj.**
  Vedieť, *prečo* chyby unikajú, je použiteľnejšie než vedieť len koľko ich
  bolo.

## Odporúčania

### Uniknuté chyby vážte podľa závažnosti na konzistentnej zdokumentovanej škále

Každú uniknutú chybu klasifikujte na pevnej škále závažnosti (bežne kritická,
vážna, drobná alebo očíslovaný ekvivalent) podľa skutočného dopadu na
zákazníkov či podnik: strata alebo poškodenie údajov, bezpečnostné vystavenie a
úplná nedostupnosť funkcie sú na vrchu; kozmetický problém bez funkčného dopadu
na spodku. Sledujte trend vážený závažnosťou, nie len surový počet, aby nárast
drobných problémov vizuálne neprekryl menší, ale oveľa závažnejší nárast
kritických.

### Zjednoťte kritériá klasifikácie naprieč tímami

Rôzne tímy klasifikujúce závažnosť nezávisle sa posunú k rôznym štandardom,
niektoré konzervatívne, iné zhovievavé, čím sa porovnávanie medzi tímami stáva
bezvýznamným a, horšie, vzniká stimul klasifikovať veľkoryso smerom nadol, aby
vlastné čísla tímu vyzerali lepšie (variant obchádzania cez definíciu z témy
1.2). Zverejnite jasné kritériá klasifikácie s príkladmi a pravidelne auditujte
vzorku klasifikácií naprieč tímami na konzistenciu.

### Sledujte [koreňovú príčinu](https://en.wikipedia.org/wiki/Root_cause_analysis), nie len počet a závažnosť

Pri každej uniknutej chybe zaznamenajte, prečo unikla: medzera v testovaní,
prehliadnutý okrajový prípad v požiadavkách, rozdiel prostredí medzi stagingom
a produkciou, revízia, ktorá problém nezachytila. Údaje o koreňových príčinách
v čase agregujte na nájdenie systémových vzorov; ak medzi únikmi dominuje
konkrétna kategória (povedzme chyby z rozdielu prostredí), ukazuje to priamo na
konkrétnu opraviteľnú medzeru v procese namiesto vágnej všeobecnej výzvy
„testovať viac“.

### Uniknuté chyby spätne prepojte s vnútornými signálmi kvality

Kde sa dá, vystopujte uniknutú chybu k oblasti kódu, z ktorej pochádza, a
overte, či táto oblasť v metrikách časti 4 vykazovala varovné signály: bola to
horúce miesto zložitosti (téma 4.1, téma 4.3), mala nízku mieru zabitia
mutantov (téma 4.2), označila statická analýza niečo v okolí (téma 4.4). Toto
prepojenie overuje, či vaše vnútorné metriky kvality naozaj predpovedajú
skutočné chyby u zákazníkov, alebo merajú niečo, čo vo vašom konkrétnom kontexte
nekoreluje s tým, čo zákazníci skutočne zažívajú.

### Chráňte sa pred tým, aby sa klasifikácia chýb stala hľadaním vinníka

Analýzu koreňových príčin chýb výslovne zarámujte ako otázku systému, podľa
diagnostického zarámovania z témy 1.1, nie ako hľadanie vinníka. Tím, ktorý sa
obáva viny za uniknutú chybu, má silný stimul nedostatočne hlásiť,
klasifikovať nadol alebo odolávať dôkladnej analýze príčin, a to všetko
poškodzuje práve údaje, od ktorých táto téma závisí. Prax retrospektív po
incidentoch bez obviňovania, podrobnejšie v téme 6.2, sa tu priamo uplatňuje.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Surový počet uniknutých chýb | Jednoduché vykazovanie | Zaobchádza s preklepom a chybou poškodzujúcou údaje rovnako; zašumený a zavádzajúci |
| Sledovanie vážené závažnosťou | Presnejšie odráža skutočný dopad na zákazníkov | Vyžaduje konzistentnú disciplinovanú klasifikáciu |
| Tímovo nezávislé štandardy klasifikácie | Pružné, nízka koordinačná réžia | Vytvára neporovnateľné čísla naprieč tímami; pozýva k zhovievavému posunu |
| Zjednotená auditovaná klasifikácia | Férová, porovnateľná, odoláva obchádzaniu | Vyžaduje priebežnú správu a pravidelné auditovanie |

Hlavným napätím je **miestna pružnosť verzus porovnateľnosť naprieč tímami**.
Nechať každý tím klasifikovať závažnosť chýb podľa vlastného kontextu je
jednoduchšie zaviesť, ale vytvára čísla, ktoré sa na úrovni organizácie nedajú
férovo porovnať ani agregovať, a tichý stimul, aby tím klasifikoval veľkoryso
na ochranu vlastných metrík. Napätie vyriešte investíciou do zjednotených
zdokumentovaných kritérií klasifikácie a pravidelných auditov naprieč tímami,
pričom to berte ako prácu správy metrík (téma 1.4), ktorá sa oplatí vzhľadom na
to, ako priamo sa táto metrika viaže na skutočný dopad na zákazníkov.

## Otázky na diskusiu s vaším tímom

1. **Sledujeme uniknuté chyby podľa závažnosti, alebo surový počet berie
   drobný kozmetický problém rovnako ako kritický problém s údajmi?**
   Pozrite sa na skutočný dashboard; ak váženie závažnosťou ešte nie je
   zavedené, je to jediná najhodnotnejšia zmena, ktorú táto téma odporúča.

2. **Klasifikovali by dva rôzne tímy závažnosť tej istej chyby rovnako, alebo
   sa klasifikácia v organizácii rozišla?** Vyberte skutočnú nejednoznačnú
   minulú chybu, nechajte zástupcov dvoch tímov klasifikovať ju nezávisle a
   poctivo porovnajte výsledky.

3. **Aká je naša najčastejšia koreňová príčina uniknutých chýb a rieši ju náš
   súčasný proces naozaj, alebo len stále reagujeme na jednotlivé incidenty?**
   Agregujte údaje o príčinách za posledné mesiace a hľadajte dominantný vzor.

4. **Dajú sa naše uniknuté chyby vystopovať k oblastiam, ktoré vnútorné
   metriky kvality (zložitosť, pokrytie, statická analýza) už označili ako
   rizikové?** Toto prepojenie overuje, či sú metriky časti 4 vo vašom kontexte
   skutočne prediktívne, alebo prehliadajú režimy zlyhania, na ktorých skutočne
   záleží.

5. **Pôsobí náš proces klasifikácie chýb bezpečne, alebo sa inžinieri boja viny
   pri hlásení či klasifikácii chyby, s ktorou súvisia?** Kultúra hľadania
   vinníka systematicky poškodzuje tieto údaje nedostatočným hlásením a
   zhovievavou klasifikáciou; buďte úprimní o súčasnej kultúre.

6. **Zlepšila sa niekedy naša miera uniknutých chýb podozrivo rýchlo bez
   zodpovedajúcej zmeny v testovacej či revíznej praxi?** Rovnako ako pri miere
   neúspešných zmien (téma 2.10) je to najjasnejší znak, že sa posunuli
   kritériá klasifikácie, nie skutočné riziko.

## Pohľad podľa sektorov

**Startup.** Formálna klasifikácia závažnosti je pri malom objeme chýb a malom
tíme, ktorý vie každú prediskutovať priamo, často zbytočná. Návyk, ktorý sa
oplatí prijať skoro, je jednoducho sledovať chyby dôsledne od začiatku, hoci
neformálne, aby historické údaje existovali, keď tím prerastie veľkosť, pri
ktorej potrebuje formálnejšiu analýzu.

**Malá firma.** Jednoduchá spoločná škála závažnosti, hoci len tri úrovne
(kritická, vážna, drobná), dôsledne uplatňovaná tým, kto rieši podporu a
triedenie chýb, zachytí väčšinu hodnoty tejto témy bez sofistikovaných
nástrojov či vyhradenej funkcie kvality.

**Podnik.** Konzistencia klasifikácie naprieč tímami je tu investíciou s
najväčšou pákou, pretože nekonzistentné štandardy v desiatkach tímov robia
celoorganizačné porovnanie kvality bezvýznamným. Investujte do zdokumentovaných
kritérií s príkladmi a pravidelných auditov a uniknuté chyby systematicky
spätne prepájajte s vnútornými signálmi kvality z časti 4, aby ste overili,
ktoré z nich sú pre vašu organizáciu skutočne prediktívne.

**Štát.** Uniknutá chyba vo verejnom systéme či systéme výpočtu dávok nesie
právnu a dôveryhodnostnú váhu nad rámec inžinierskych nákladov. Klasifikáciu
závažnosti chýb ovplyvňujúcich služby pre občanov berte mimoriadne prísne a
buďte pripravení na vonkajšie skúmanie klasifikačných rozhodnutí, čo je silný
argument pre zdokumentované, auditované a konzistentné kritériá namiesto
náhodných úsudkov.

## Príklady

**Podnik.** Počet uniknutých chýb softvérovej firmy s predplatným dva
štvrťroky stúpal a pôvodná obava sa sústredila na surové číslo. Analýza vážená
závažnosťou odhalila, že nárast bol takmer úplne v drobných kozmetických
problémoch zhodujúcich sa s nedávnym prepracovaním používateľského rozhrania,
kým kritické a vážne chyby v tom istom období mierne klesli. Analýza príčin
nárastu drobných problémov ukázala na medzeru vo vizuálnom regresnom testovaní
práve pre nové súčasti rozhrania, cielenú a lacnú opravu, ktorú by tím úplne
prehliadol, keby reagoval na surový nevážený počet ako na nerozlíšenú krízu
kvality.

**Štát.** Systém výpočtu dávok štátnej agentúry pre nezamestnanosť mal uniknutú
chybu, ktorá niekoľko mesiacov pred odhalením nesprávne zamietala malé percento
inak oprávnených žiadostí. Vyšetrovanie koreňovej príčiny zistilo, že chyba
vznikla v oblasti kódu, ktorá bola o osemnásť mesiacov skôr v internej kontrole
kvality označená ako horúce miesto zložitosti (téma 4.1, téma 4.3), ale nikdy
nebola prioritizovaná na nápravu, pretože dovtedy sa neobjavila žiadna chyba,
ktorá by riziko konkretizovala. Revidovaný proces agentúry teraz v prioritách
testovania a revízií výslovne váži vyššie oblasti označené ako horúce miesta
práve preto, že toto prepojenie medzi vnútornými signálmi zložitosti a
skutočným rizikom uniknutých chýb bolo preukázané a overené.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom prísneho sledovania miery uniknutých chýb s vážením závažnosti a
analýzou príčin je schopnosť nasmerovať investície do kvality tam, kde naozaj
znížia ujmu zákazníkov, namiesto reakcie na nerozlíšený počet, ktorý mieša
triviálne a vážne problémy bez rozdielu. Príklad softvéru s predplatným vyššie
to ukazuje jasne: reakcia na surový počet by spustila širokú nezameranú
iniciatívu kvality, kým reakcia vážená závažnosťou a informovaná príčinami
určila konkrétnu lacnú cielenú opravu.

Celkové náklady vlastníctva zahŕňajú klasifikačnú disciplínu (konzistentné
kritériá, pravidelné audity) a úsilie o sledovanie príčin, obe prevažne
investície do procesu, nie náklady na nástroje. Tá investícia sa priamo zaplatí
v predídenej ujme zákazníkov a nákladoch na reakciu na incidenty vďaka
nasmerovaniu úsilia o kvalitu k skutočným overeným zdrojom rizika uniknutých
chýb.

## Antivzory a úskalia

- **Brať surový počet chýb ako metriku:** zmiešava triviálne a vážne problémy a
  zahmlieva skutočný signál.
- **Nekonzistentná klasifikácia závažnosti naprieč tímami:** robí porovnanie
  medzi tímami bezvýznamným a pozýva k zhovievavému posunu klasifikácie.
- **Žiadne sledovanie koreňovej príčiny:** mení počet na číslo bez
  diagnostickej hodnoty a necháva systémové vzory neviditeľné.
- **Kultúra hlásenia náchylná na obviňovanie:** poškodzuje údaje nedostatočným
  hlásením a zhovievavou klasifikáciou, presne riziko vystavenia stimulom,
  pred ktorým varuje téma 1.2.
- **Nikdy neprepojiť uniknuté chyby s vnútornými signálmi kvality:** prehliadne
  šancu overiť či vyvrátiť prediktívne metriky časti 4 voči skutočným
  výsledkom.
- **Podozrivo rýchle zlepšenie bez zmeny procesu:** najjasnejší znak, že sa
  posunuli kritériá klasifikácie, nie skutočné riziko.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Uniknuté chyby sa sledujú, ak vôbec, ako surový
  počet bez váženia závažnosti a analýzy príčin.
- **Úroveň 2, Rozvoj:** Existuje určitá klasifikácia závažnosti, ale štandardy
  sa medzi tímami líšia a sledovanie príčin je nedôsledné.
- **Úroveň 3, Štandardizácia:** Klasifikácia závažnosti je v celej organizácii
  zjednotená a zdokumentovaná a kategorizácia príčin sa uplatňuje dôsledne.
- **Úroveň 4, Riadenie:** Uniknuté chyby sa systematicky spätne prepájajú s
  vnútornými signálmi kvality na overenie ich prediktívnej hodnoty a
  klasifikácia sa pravidelne audituje na konzistenciu.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne merateľné
  zníženia miery uniknutých chýb z cielenej investície do kvality založenej na
  analýze príčin a overenej voči vnútorným signálom kvality.

## Námety na diskusiu

1. Klasifikoval by iný tím našu hlavnú uniknutú chybu z minulého štvrťroka rovnako?
2. Aká je naša najčastejšia koreňová príčina uniknutých chýb a naozaj ju riešime?
3. Dala sa niekedy uniknutá chyba vystopovať k oblasti, ktorú vnútorné metriky už označili?
4. Cíti sa náš tím bezpečne pri hlásení a poctivom klasifikovaní chyby, ktorú spôsobil?
5. Čo by odhalil pohľad na súčasný počet chýb vážený závažnosťou, čo surový počet skrýva?

## Hlavné poznatky

- Miera uniknutých chýb je **záverečným vysvedčením** vnútornej praxe kvality;
  rastúca miera napriek silným metrikám časti 4 znamená, že tieto metriky
  nezachytávajú to podstatné.
- **Vážte podľa závažnosti** na konzistentnej, zdokumentovanej a auditovanej
  klasifikačnej škále, nikdy nie len surovým počtom.
- Sledujte **koreňovú príčinu**, nie len počet a závažnosť, aby sa metrika
  stala skutočným diagnostickým nástrojom.
- **Uniknuté chyby prepojte s vnútornými signálmi kvality** (zložitosť,
  pokrytie, statická analýza), aby ste overili, či sú tieto signály naozaj
  prediktívne.
- Chráňte sa pred **kultúrou náchylnou na obviňovanie**, ktorá poškodzuje
  hlásenie a klasifikáciu nedostatočným hlásením a zhovievavým posunom.

## Odkazy a ďalšie čítanie

- *Site Reliability Engineering*, by Betsy Beyer, Chris Jones, Jennifer
  Petoff, and Niall Richard Murphy, eds. (prax retrospektív bez obviňovania
  použiteľná na analýzu koreňových príčin chýb).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (vzťah medzi praktikami dodávania a výsledkami
  kvality).
- *Code Complete*, by Steve McConnell (klasifikácia chýb a praktiky analýzy
  koreňových príčin).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker
  (systémové zarámovanie vyšetrovania zlyhaní bez obviňovania).
