# 6.3 Metriky pohotovosti, kapacity a prevádzkovej záťaže

## Prehľad a motivácia

Spoľahlivosť zavedená v téme 6.1 aj reakcia na incidenty meraná v téme 6.2
závisia od ľudského systému, ktorý táto téma meria priamo: od pohotovostnej
rotácie, inžinierov s pagerom, ktorí reagujú, keď sa niečo pokazí, a od
kapacity infraštruktúry, ktorá určuje, akú záťaž systém unesie, kým sa vôbec
začne lámať. Organizácia môže mať výborné SLO, dobre navrhnuté rozpočty chýb a
skutočne neobviňujúcu kultúru incidentov, a napriek tomu vyčerpať pohotovostných
inžinierov neudržateľnou záťažou, ktorá nakoniec zhorší práve tú spoľahlivosť,
ktorú mali ostatné praktiky chrániť.

Táto téma berie prevádzkovú záťaž ako samostatnú rodinu metrík, priamo
prepojenú s meraním pohody a [vyhorenia](https://en.wikipedia.org/wiki/Occupational_burnout) z témy 3.2, ale špecifickú pre
osobitný akútny stres z nosenia pageru: prerušený spánok, psychickú cenu
pohotovosti aj keď sa nič nedeje a kumulatívnu daň z častej a zle rozloženej
záťaže incidentov. Organizácia, ktorá úzkostlivo meria spoľahlivosť systémov a
nikdy nemeria udržateľnosť ľudí, ktorí tieto systémy spoľahlivými udržiavajú,
meria len polovicu obrazu a nemeraná polovica sa nakoniec zvyčajne prejaví ako
fluktuácia, zhoršená kvalita reakcie na incidenty od vyčerpaných ľudí alebo
oboje.

Pre veľké tímy metriky pohotovosti a kapacity odhaľujú problémy vyvažovania
záťaže, ktoré zrkadlia starosti o sústredenie znalostí z témy 3.5: malý počet
inžinierov vstrebáva neúmerný podiel upozornení, často práve tí najskúsenejší,
pretože vedia incidenty vyriešiť najrýchlejšie, čo súčasne vytvára riziko
vyhorenia aj riziko bus factoru. Podniky a štátne organizácie prevádzkujúce
nepretržité kritické služby sa na metriky tejto témy spoliehajú, aby
pohotovostné rotácie obsadili udržateľne namiesto toho, aby skutočnú cenu
objavili až cez fluktuáciu.

## Kľúčové zásady

- **Pohotovostná záťaž je merateľný a riaditeľný zdroj,** nie nevyhnutné
  neobmedzené bremeno, ktoré inžinieri jednoducho musia vstrebať.
- **Frekvencia aj rozloženie upozornení sú dôležité.** Tímový priemer môže
  skryť vážne sústredenie na malom počte ľudí.
- **Prerušenie počas pohotovosti má cenu, aj keď žiadny incident nenastane,**
  psychickú váhu dosiahnuteľnosti a zodpovednosti.
- **Plánovanie kapacity a pohotovostná záťaž súvisia.** Poddimenzovaná
  infraštruktúra generuje viac upozornení a priamo zvyšuje pohotovostné
  bremeno.
- **Udržateľný pohotovostný systém chráni samotnú spoľahlivosť,** pretože
  vyčerpaní ľudia robia počas incidentov pomalšie a chybovejšie rozhodnutia.

## Odporúčania

### Sledujte frekvenciu a rozloženie upozornení, nie len tímový priemer

Merajte, koľko upozornení dostane každý jednotlivý pohotovostný inžinier, nie
len tímový priemer, ktorý môže skryť vážne sústredenie. Podobne ako pri
starostiach o bus factor z témy 3.5 a o záťaž recenzentov z témy 2.9 sa
pohotovostná záťaž často sústreďuje na malý počet skúsených ľudí, ktorí
incidenty vyriešia najrýchlejšie, presne vzor, ktorý vytvára riziko vyhorenia aj
nebezpečný jediný bod zlyhania. Keď sa toto sústredenie objaví, rotácie
zámerne prevyvážte.

### Merajte psychickú cenu pohotovosti, nie len čas aktívneho incidentu

Pohotovosť nesie skutočnú cenu aj pri zmene s nulovými upozorneniami: horší
spánok z očakávania možného prerušenia, obmedzené osobné aktivity a mierny
stres z priebežnej zodpovednosti. Kde sa dá, zachyťte to údajmi z prieskumu
(téma 3.7) zameranými výslovne na skúsenosť s pohotovosťou, oddelene od
všeobecnej spokojnosti, pretože tím môže hlásiť prijateľnú všeobecnú
spokojnosť, kým konkrétne pohotovosť potichu rozrušuje pohodu.

### Stanovte výslovné limity udržateľnej frekvencie pohotovosti

Stanovte maximálnu rozumnú frekvenciu, ako často môže byť ktokoľvek v
pohotovosti, bežne nie viac než jeden týždeň zo štyroch či piatich, a skutočnú
frekvenciu rotácie sledujte voči tomuto limitu. Rotácia, ktorá má na zozname
technicky dosť ľudí, ale pre medzery v zručnostiach či obmedzenia dostupnosti
sa v skutočnosti opiera o dvoch či troch, limit v praxi nespĺňa, nech nominálny
rozvrh ukazuje čokoľvek.

### Plánovanie kapacity priamo prepojte s pohotovostnou záťažou

Poddimenzovaná infraštruktúra, nedostatočná rezerva na špičky prevádzky,
neprimeraná konfigurácia automatického škálovania, z definície generuje viac
upozornení a priamo zvyšuje pohotovostné bremeno. Sledujte využitie kapacity
infraštruktúry a korelujte ho s frekvenciou upozornení: služba, ktorá bežne
beží blízko stropu kapacity a generuje neúmerný podiel upozornení, je priamym a
vyčísliteľným argumentom za investíciu do kapacity, nie len vágnou
prevádzkovou sťažnosťou.

### Metriky pohotovosti používajte na rozhodnutia o obsadení a nábore, nie na hodnotenie jednotlivcov

Súhrnné údaje o pohotovostnej záťaži na úrovni tímu použite na argument za
ďalšie pracovné miesta, lepšie nástroje na zníženie falošne pozitívnych
upozornení alebo investíciu do architektúry na zníženie skutočnej frekvencie
incidentov. Podľa dôsledného usmernenia tejto knihy pre každú metriku priamo
sa dotýkajúcu jednotlivcov (témy 1.2, 3.4) nikdy nepoužívajte individuálne
metriky reakcie na upozornenia na hodnotenie výkonu konkrétneho inžiniera;
cieľom je udržateľné obsadenie a návrh systému, nie vedenie individuálneho
skóre.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadne formálne sledovanie pohotovostnej záťaže | Bez réžie | Riziko vyhorenia a sústredenia bus factoru ostáva neviditeľné, kým sa neprejaví ako fluktuácia |
| Len tímový priemer frekvencie upozornení | Jednoducho sa počíta | Skrýva vážne individuálne sústredenie |
| Sledovanie rozloženia upozornení na úrovni jednotlivcov | Priamo odhaľuje sústredenie a riziko vyhorenia | Vyžaduje opatrnosť, aby sa používalo len v súhrne, nikdy na individuálne hodnotenie |
| Investícia do kapacity na zníženie objemu upozornení pri zdroji | Rieši koreňovú príčinu, udržateľne znižuje bremeno | Vyžaduje počiatočnú investíciu do infraštruktúry |

Hlavným napätím je **prijatie verzus investícia**. Vysoký objem upozornení sa
ľahko berie ako jednoducho nevyhnutná cena prevádzky spoľahlivej služby a od
pohotovostných inžinierov sa žiada, aby ho vstrebali, ale toto prijatie
nakoniec organizáciu stojí cez fluktuáciu a zhoršenú kvalitu reakcie od
vyčerpaných ľudí. Napätie vyriešte tak, že zvýšenú pohotovostnú záťaž budete
brať ako signál žiadajúci skutočnú investíciu, zlepšenie kapacity, lepšie
upozorňovanie na zníženie falošne pozitívnych, rozšírené obsadenie rotácie, nie
ako nevyhnutné bremeno, ktoré treba donekonečna znášať.

## Otázky na diskusiu s vaším tímom

1. **Aké je naše skutočné rozloženie upozornení medzi jednotlivcami v
   rotácii, nie len tímový priemer?** Vytiahnite skutočné údaje na úrovni
   jednotlivcov; rozumne pôsobiaci tímový priemer môže skryť jedného či dvoch
   ľudí vstrebávajúcich dramaticky neúmerný podiel.

2. **Zmerali sme niekedy psychickú cenu pohotovosti oddelene od všeobecnej
   spokojnosti?** Ak nie, prediskutujte, či by vyhradená krátka otázka
   prieskumu výslovne o skúsenosti s pohotovosťou vyniesla niečo, čo všeobecný
   prieskum spokojnosti (téma 3.2) dnes prehliada.

3. **Zodpovedá náš nominálny rozvrh pohotovostnej rotácie skutočnosti, alebo
   sa v praxi opiera len o dvoch či troch ľudí pre medzery v zručnostiach či
   dostupnosti?** Buďte úprimní; rozvrh s ôsmimi menami, ktorý sa v skutočnosti
   opiera o dve, nespĺňa žiadny rozumný limit udržateľnosti.

4. **Ktorá z našich služieb generuje neúmerný podiel upozornení vzhľadom na
   rezervu kapacity a znížila by dodatočná investícia do infraštruktúry túto
   záťaž priamo?** Frekvenciu upozornení výslovne porovnajte s údajmi o
   využití kapacity, aby ste tento argument podložili skutočnými dôkazmi.

5. **Použili sa niekedy údaje o pohotovostnej záťaži, hoci neformálne, na
   hodnotenie výkonu jednotlivca namiesto informovania rozhodnutí o obsadení a
   architektúre?** Hrozí tu tá istá pasca individuálneho hodnotenia, pred
   ktorou téma 3.4 varuje pri údajoch o aktivite, uplatnená na prevádzkovú
   záťaž.

6. **Čo by nás stálo stratiť nášho najčastejšie upozorňovaného pohotovostného
   inžiniera pre vyhorenie či fluktuáciu a ako sa to porovnáva s cenou
   prevyváženia rotácie či investície do opráv koreňových príčin teraz?** Toto
   konkrétne porovnanie býva silnejším argumentom za proaktívnu investíciu než
   abstraktný apel na udržateľnosť.

## Pohľad podľa sektorov

**Startup.** Pohotovosť je často neformálna a z nevyhnutnosti sústredená na
zakladateľoch či malom skorom inžinierskom tíme. Rizikom je, že sa neudržateľné
tempo znormalizuje skoro, ešte než sa vôbec zváži zámerný návrh rotácie, čo sa
oveľa ťažšie odmotáva, keď sa už stane predvoleným očakávaním pre neskôr
nastupujúcich.

**Malá firma.** Jednoduchý výslovný rozvrh rotácie s jasným limitom
udržateľnosti (napríklad nie viac než jeden týždeň zo štyroch) je
dosiahnuteľný aj bez vyhradených nástrojov na pohotovosť. Hlavnou disciplínou
je urobiť rotáciu a jej spravodlivosť viditeľnou a výslovnou namiesto
neformálnej nevyslovenej dohody.

**Podnik.** Sústredenie rozloženia upozornení a s ním spojené riziká
vyhorenia a bus factoru sa tu zle škálujú, pretože viac služieb a zložitosti
znamená viac možných upozornení a sústredenie odbornosti problém znásobuje.
Investujte do sledovania záťaže na úrovni jednotlivcov (používaného len v
súhrne na rozhodnutia o obsadení), do kapacity na zníženie objemu upozornení
pri zdroji a do zámerného prevyvažovania rotácie.

**Štát.** Kritická verejná infraštruktúra často vyžaduje nepretržité
pohotovostné pokrytie so skutočnými následkami pri oneskorenej reakcii, čo
zvyšuje dôležitosť udržateľného obsadenia aj ťažkosť jeho dosiahnutia pri
typických personálnych obmedzeniach verejného sektora. Údaje o pohotovostnej
záťaži použite výslovne a priamo na zdôvodnenie personálnych požiadaviek a
udržateľnú pohotovostnú kapacitu zarámujte ako priamu vyčísliteľnú požiadavku
spoľahlivosti, nie ako voliteľnú personálnu preferenciu.

## Príklady

**Podnik.** Firma cloudovej infraštruktúry po prvom vytiahnutí údajov o
upozorneniach na úrovni jednotlivcov zistila, že dvaja skúsení inžinieri z
pätnásťčlennej pohotovostnej rotácie za predchádzajúci rok osobne vybavili vyše
60 % všetkých upozornení, pretože zložité incidenty riešili najrýchlejšie aj
preto, že ostatní členovia rotácie sa naučili neformálne im ich prenechávať
namiesto vlastného pokusu o riešenie. Obaja inžinieri v prieskume pohody firmy
(téma 3.2) hlásili výrazné príznaky vyhorenia bez toho, aby vedenie predtým
tento signál prieskumu spojilo s konkrétnymi vyčísliteľnými údajmi o
sústredení pohotovosti. Zámerné prevyvažovacie úsilie vrátane cieleného
školenia na budovanie istoty pri riešení v širšej rotácii a formálneho stropu
na počet po sebe idúcich upozornení pridelených jednému človeku znížilo podiel
oboch inžinierov do šiestich mesiacov pod 25 % so zodpovedajúcim zlepšením ich
hlásenej pohody.

**Štát.** Pohotovostný inžiniersky tím regionálnej vodárne fungoval s
nominálnou štvorčlennou rotáciou pre dohľad nad kritickou infraštruktúrou, ale
údaje o využití kapacity odhalili, že jedna konkrétna starnúca prečerpávacia
stanica, ktorá sústavne bežala blízko prevádzkového stropu, generovala takmer
polovicu všetkých upozornení celej rotácie. Modernizácia kapacity tejto jedinej
stanice, financovaná s priamym použitím korelácie frekvencie upozornení a
kapacity ako konkrétneho podporného dôkazu v rozpočtovej požiadavke, znížila
za nasledujúci rok celoorganizačný objem upozornení približne o 40 % a
ukázala, že pohotovostné bremeno bolo z veľkej časti problémom kapacity v
prestrojení, nie čisto personálnym či procesným problémom.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zámerného riadenia pohotovostnej a kapacitnej záťaže sú predídená
fluktuácia a predídené zhoršenie spoľahlivosti od vyčerpaných ľudí, ktorí
robia pomalšie a chybovejšie rozhodnutia. Príklad cloudovej infraštruktúry
vyššie ukazuje násobiace sa riziko priamo: neriadené sústredenie súčasne
vytvorilo vystavenie vyhoreniu aj bus factoru, ktoré priamočiare údajmi
podložené prevyvažovacie úsilie vyriešilo za skromné náklady v porovnaní s
rizikom straty ktoréhokoľvek zo skúsených inžinierov.

Celkové náklady vlastníctva zahŕňajú inštrumentáciu na sledovanie rozloženia
upozornení na úrovni jednotlivcov (používanú opatrne a len v súhrne) a tam,
kde je to indikované, skutočnú investíciu do kapacity na zníženie objemu
upozornení pri zdroji. Príklad vodárne ukazuje, že táto investícia sa môže
zaplatiť priamo a merateľne, pretože jediná dobre zacielená oprava kapacity
výrazne znížila celoorganizačné prevádzkové bremeno.

## Antivzory a úskalia

- **Sledovanie len tímového priemeru počtu upozornení:** skrýva vážne
  individuálne sústredenie, ktoré poháňa vyhorenie aj riziko bus factoru.
- **Brať nominálny rozvrh rotácie ako obraz skutočnosti:** rozvrh, ktorý sa v
  praxi opiera o dvoch či troch ľudí, nie je udržateľný bez ohľadu na počet
  uvedených mien.
- **Používanie individuálnych údajov o reakcii na upozornenia na hodnotenie
  výkonu:** opakuje pascu individuálneho hodnotenia, pred ktorou kniha všade
  varuje, uplatnenú na prevádzkovú záťaž.
- **Prijímanie vysokého objemu upozornení ako nevyhnutnej ceny spoľahlivosti
  namiesto skúmania kapacity ako koreňovej príčiny:** prehliadne často
  dostupnú priamu opravu.
- **Nikdy neprepojiť údaje o pohotovostnej záťaži s údajmi z prieskumu
  pohody:** unikne šanca rozpoznať a riešiť násobiace sa riziko vyhorenia skôr,
  než sa prejaví ako fluktuácia.
- **Ignorovanie psychickej ceny pohotovosti s nulovými upozorneniami:**
  podceňuje skutočné bremeno rotácie.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Pohotovostná záťaž sa vôbec nesleduje alebo len ako
  tímový priemer, ktorý skrýva individuálne sústredenie.
- **Úroveň 2, Rozvoj:** Existujú niektoré údaje o upozorneniach na úrovni
  jednotlivcov, ale nie sú prepojené s prieskumom pohody či rozhodnutiami o
  investícii do kapacity.
- **Úroveň 3, Štandardizácia:** Rozloženie upozornení na úrovni jednotlivcov a
  korelácia s využitím kapacity sa dôsledne sledujú s výslovnými limitmi
  udržateľnosti frekvencie rotácie.
- **Úroveň 4, Riadenie:** Údaje o pohotovostnej záťaži aktívne poháňajú
  investície do kapacity a prevyvažovanie rotácie a sú výslovne prepojené so
  signálmi z prieskumu pohody.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne merateľné
  zlepšenia prevádzkovej záťaže aj pohody z cielenej investície do kapacity a
  prepracovania rotácie a udržateľné pohotovostné obsadenie je bežným dobre
  zdôvodneným vstupom do plánovania pracovných miest a infraštruktúry.

## Námety na diskusiu

1. Ako dnes vyzerá naše skutočné rozloženie upozornení na úrovni jednotlivcov?
2. Zodpovedá náš nominálny rozvrh rotácie tomu, kto v skutočnosti rieši väčšinu incidentov?
3. Ktorá jediná investícia do kapacity by najviac znížila náš súčasný objem upozornení?
4. Prepojili sme niekedy údaje o pohotovostnej záťaži so signálmi z prieskumu pohody?
5. Čo by nás stálo stratiť nášho najviac upozorňovaného inžiniera pre vyhorenie?

## Hlavné poznatky

- Pohotovostná záťaž je **merateľný a riaditeľný zdroj**; sledujte rozloženie na
  úrovni jednotlivcov, nie len tímový priemer, ktorý môže skryť vážne
  sústredenie.
- Pohotovosť nesie **psychickú cenu aj pri nulových upozorneniach**; merajte ju
  oddelene od všeobecnej spokojnosti.
- **Plánovanie kapacity a pohotovostná záťaž priamo súvisia**; poddimenzovaná
  infraštruktúra generuje viac upozornení a väčšie bremeno.
- Údaje o pohotovosti používajte na **rozhodnutia o obsadení a kapacite**, nikdy
  na individuálne hodnotenie výkonu.
- Udržateľný pohotovostný systém **chráni samotnú spoľahlivosť**, pretože
  vyčerpaní ľudia robia pomalšie a chybovejšie rozhodnutia.

## Odkazy a ďalšie čítanie

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (prax pohotovosti a udržateľná prevádzková záťaž).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktické
  usmernenie k návrhu pohotovostnej rotácie).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve
  Wellbeing*, by Christina Maslach and Michael P. Leiter (organizačné príčiny a
  zásahy pri vyhorení použiteľné na pohotovostný stres).
- *Seeking SRE: Conversations About Running Production Systems at Scale*,
  edited by David N. Blank-Edelman (pohľady praktikov na udržateľnú prevádzku).
