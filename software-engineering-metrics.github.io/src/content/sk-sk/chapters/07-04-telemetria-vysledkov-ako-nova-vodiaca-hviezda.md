# 7.4 Telemetria výsledkov ako nová vodiaca hviezda

## Prehľad a motivácia

Táto téma uzatvára časť 7 a v skutočnom zmysle aj argument, ktorý celá kniha
buduje od témy 1.3, jediným priamym tvrdením: keď generatívna AI zlacňuje
surový výstup, **[telemetria](https://en.wikipedia.org/wiki/Telemetry) výsledkov**, priebežné inštrumentované meranie
skutočných výsledkov namiesto aktivity či výstupu, prestáva byť jednou z
viacerých dobrých praktík a stáva sa organizačným princípom, okolo ktorého
treba program metrík postaviť. Nejde o novú myšlienku predstavenú tu po prvý
raz. Je to myšlienka, ktorú téma 1.3 zaviedla v úvodnej časti knihy, teraz
predložená ako nevyhnutná, nie len vhodnejšia, odpoveď na technologický posun,
ktorý urobil každú alternatívu nebezpečnejšou, než bývala.

Logika je priama. Pred generatívnou AI bol objem výstupu nedokonalým, ale nie
bezcenným zástupným ukazovateľom úsilia a voľne aj hodnoty; tím, ktorý dodal
viac funkcií, urobil prinajmenšom viac práce, hoci nie vždy tú správnu.
Generatívna AI prerušuje aj toto voľné spojenie: objem výstupu už spoľahlivo
neukazuje úsilie, keďže ho nástroj vygeneruje za sekundy, a určite neukazuje
hodnotu, keďže téma 7.3 ukázala, že nafúknutý výstup môže existovať popri
zhoršujúcej sa kvalite. Metriky, ktoré tento posun prežijú neporušené, sú
presne tie, ktorých budovanie táto kniha zdôrazňovala od úvodných tém: miera
uniknutých chýb (téma 5.1), prijatie funkcií (téma 5.2), zákaznícke a obchodné
výsledky (téma 5.3), spoľahlivosť (časť 6) a pohoda vývojárov (časť 3). Žiadna z
nich nezávisí od toho, ako základný kód vznikol; všetky merajú, čo sa v
dôsledku skutočne stalo.

Pre veľké tímy má argument tejto témy priame praktické dôsledky pre to, ako sa
má program metrík budovať a prebudovávať. Podniky, ktoré prepracúvajú
inžinierske dashboardy vzhľadom na zavedenie AI, by mali investície vážiť
výslovne k infraštruktúre telemetrie výsledkov opísanej touto témou; štátne
organizácie hodnotiace nástroje AI aj širšie technologické programy, do ktorých
sú zasadené, by mali na oboje uplatňovať ten istý štandard telemetrie
výsledkov, ktorý táto téma odporúča ako základ akéhokoľvek dôveryhodného a
budúcnosti odolného hodnotenia.

## Kľúčové zásady

- **Keď je výstup lacný, telemetria výsledkov sa stáva nevyhnutnou, nie len
  vhodnejšou.** Je to zakladajúca zásada témy 1.3, teraz naliehavá, nie len
  ambiciózna.
- **Metriky, ktoré tento posun prežijú, sú tie, ku ktorým kniha celý čas
  smerovala:** uniknuté chyby, prijatie, obchodné výsledky, spoľahlivosť a
  pohoda.
- **Program metrík postavený predovšetkým na výstupných metrikách je teraz
  záťažou, nie len suboptimálnou voľbou.** Výstupné metriky sa dajú lacno a
  rýchlo vo veľkom nafúknuť.
- **Telemetria výsledkov vyžaduje skutočnú investíciu,** inštrumentáciu,
  trpezlivosť s pomalším signálom a organizačnú disciplínu odolať ťahu k
  rýchlejším, lacnejším, ale teraz nespoľahlivým výstupným metrikám.
- **Táto zásada prežije akýkoľvek konkrétny nástroj AI či dodávateľa.** Je
  trvalou odpoveďou na trvalý posun vo význame výstupu, nie dočasnou úpravou na
  prechodný trend.

## Odporúčania

### Auditujte pomer investícií do metrík: telemetria výsledkov verzus sledovanie výstupu

Zhruba spočítajte, aký podiel súčasnej infraštruktúry metrík, úsilia o
inštrumentáciu, plochy dashboardu a času na revíznych stretnutiach ide na
metriky výsledkov (časť 5, časť 6, pohoda vývojárov z časti 3) a aký na metriky
výstupu a aktivity (počet nasadení, objem commitov, priepustnosť pull
requestov). Ak prevažuje sledovanie výstupu, samotný tento pomer je vzhľadom na
argument tejto témy záťažou a jeho prevyváženie je zmenou s najväčšou pákou,
ktorú táto téma odporúča.

### Do infraštruktúry telemetrie výsledkov investujte zámerne ako do plnohodnotnej inžinierskej investície

Meranie výsledkov, sledovanie prijatia funkcií, korelácia s obchodnými
výsledkami (téma 5.3), inštrumentácia spoľahlivosti (časť 6), vyžaduje
skutočnú priebežnú inžiniersku investíciu, na ktorú mnohé organizácie
historicky dávali málo zdrojov v porovnaní s pomerne lacnými a ľahkými
výstupnými metrikami, ktoré dnes ovládajú mnohé dashboardy. Na túto investíciu
do infraštruktúry sa pozerajte rovnako vážne, ako táto kniha pristupuje k
akejkoľvek inej významnej inžinierskej schopnosti, nie ako k druhoradej
starosti za samotnou investíciou do nástrojov AI.

### Prijmite a komunikujte, že telemetria výsledkov je pomalšia, a zapracujte trpezlivosť do očakávaní organizácie

Metriky výsledkov sú takmer z povahy oneskorenejšie a hlučnejšie než metriky
výstupu (rozlíšenie predstihových a oneskorených ukazovateľov z témy 1.3,
štatistická opatrnosť z témy 1.6). Organizácia zvyknutá na rýchlu uspokojivú
spätnú väzbu rastúceho výstupného čísla potrebuje vybudovať skutočnú
trpezlivosť s pomalším a poctivejším signálom telemetrie výsledkov a vedenie ju
musí aktívne komunikovať a ukazovať na príklade namiesto reflexívneho siahania
po rýchlejšej, ale teraz nespoľahlivej alternatíve pod tlakom ukázať rýchle
výsledky.

### Tento posun využite ako príležitosť vyradiť skutočne zastarané výstupné metriky, nie len pridať metriky výsledkov

Podľa disciplíny vyraďovania metrík, ktoré si už nezarábajú na svoje miesto, z
témy 1.1, využite tento okamih ako zámernú príležitosť odstrániť metriky
výstupu a aktivity, ktoré tento posun výslovne znehodnotil, namiesto
jednoduchého pridania metrík výsledkov nad nezmenený dashboard. Dashboard,
ktorý si nechá každú starú výstupnú metriku a priskrutkuje k nej nové
výsledkové, sa nafukuje namiesto toho, aby sa skutočne zlepšil.

### Investíciu do telemetrie výsledkov berte ako trvalú, nezávislú od konkrétneho nástroja AI či dodávateľa

Infraštruktúru telemetrie výsledkov budujte ako trvalú organizačnú schopnosť,
nie ako reakciu na nástroj AI, ktorý organizácia tento rok práve používa. Táto
zásada a infraštruktúra, ktorú si žiada, prežijú každý konkrétny vzťah s
dodávateľom či generáciu nástrojov a ich vybudovanie ako trvalej schopnosti
chráni program metrík proti ďalšiemu technologickému posunu rovnako ako proti
súčasnému.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Dashboard s prevahou výstupných metrík | Rýchla lacná spätná väzba; známa väčšine organizácií | Teraz aktívne nespoľahlivý pre vplyv generatívnej AI na cenu výstupu |
| Dashboard s prevahou telemetrie výsledkov | Odolný voči tomuto posunu; meria, na čom skutočne záleží | Pomalší a hlučnejší signál; vyžaduje skutočnú investíciu do inštrumentácie |
| Pridanie metrík výsledkov popri nezmenených výstupných | Postupné, menej rušivé | Vytvára nafúknutý dashboard namiesto skutočného zlepšenia |
| Úplné zámerné prevyváženie k telemetrii výsledkov | Priamo a úplne rieši posun | Vyžaduje najväčšiu organizačnú a investičnú zmenu |

Hlavným napätím je v skutočnom zmysle to isté, ktorým táto kniha začínala v
téme 1.3, teraz vyostrené do najnaliehavejšej podoby: **rýchla známa spätná
väzba verzus pomalší poctivý signál**. Výstupné metriky sa vždy vytvárali
ľahšie a rýchlejšie; argument tejto témy je, že generatívna AI posunula tento
kompromis z čisto suboptimálneho na aktívne nebezpečný. Napätie vyriešte tak,
ako táto kniha odporúča od úvodnej témy: rozhodne vážte k výsledkom, prijmite
pomalšiu spätnú väzbu, ktorá prichádza so skutočným meraním hodnoty, a s
nepohodlím tej pomalšej spätnej väzby zaobchádzajte ako s poctivou cenou za
meranie niečoho skutočného, nie len pohodlného.

## Otázky na diskusiu s vaším tímom

1. **Aký podiel súčasnej infraštruktúry metrík a pozornosti dashboardu ide na
   metriky výsledkov oproti metrikám výstupu a aktivity?** Tento pomer poctivo
   vypočítajte; väčšina organizácií ho pri prvom posúdení nájde vážený k
   výstupu viac, než by hádala.

2. **Ktorú konkrétnu investíciu do infraštruktúry telemetrie výsledkov sme
   odkladali v prospech rýchlejšieho a lacnejšieho sledovania výstupu?**
   Menujte konkrétny príklad, inštrumentáciu prijatia funkcií či nástroje
   korelácie s obchodnými výsledkami, a prediskutujte, čo by stálo ho skutočne
   vybudovať.

3. **Vybudovala si naša organizácia skutočnú trpezlivosť s pomalšou spätnou
   väzbou telemetrie výsledkov, alebo nás tlak na rýchle výsledky stále ťahá
   späť k rýchlejším, ale teraz nespoľahlivým výstupným metrikám?** Buďte o
   tomto vzore úprimní vo vlastnom nedávnom vykazovaní a na revíznych
   stretnutiach.

4. **Ktorá výstupná či aktivitná metrika na súčasnom dashboarde je skutočným
   kandidátom na vyradenie teraz, keď sa na ňu argument tejto témy konkrétne
   vzťahuje?** Identifikujte aspoň jednu a prediskutujte, čo by ju muselo
   nahradiť namiesto ponechania medzery.

5. **Keby sa náš dodávateľ nástrojov AI či súčasná generácia asistentov na kód
   budúci rok dramaticky zmenili, obstál by náš program metrík?** Táto skúška
   overuje, či je vaša investícia do telemetrie výsledkov skutočne trvalá,
   postavená ako trvalá schopnosť, alebo len reakcia na súčasnú situáciu s
   nástrojmi.

6. **Ako by vyzeralo, keby sa naša organizácia plne oddala argumentu tejto témy
   a prevyvážila investície do metrík rozhodne k výsledkom namiesto
   postupných krokov?** Načrtnite to konkrétne; medzera medzi súčasným stavom a
   touto víziou je skutočnou cestovnou mapou organizácie pre reakciu na tento
   posun.

## Pohľad podľa sektorov

**Startup.** Vybudovať telemetriu výsledkov skoro, skôr než sa výstupné metriky
stihnú hlboko zakoreniť ako organizačný zvyk, je skutočne ľahšie než ju
dodatočne doplniť. Mladá firma, ktorá od začiatku prijíma AI asistenciu pri
kóde, má skutočnú príležitosť postaviť program metrík najprv na výsledkoch
namiesto potreby rozmotávať existujúcu kultúru s prevahou výstupných metrík.

**Malá firma.** Investíciu do telemetrie výsledkov sústreďte na jedinú
výsledkovú metriku, ktorá najpriamejšie odráža prežitie a rast (téma 5.3),
namiesto pokusu o komplexnú inštrumentáciu všetkých kategórií výsledkov, ktoré
kniha pokrýva. Skromná cielená investícia do telemetrie výsledkov poráža
komplexný dashboard výstupných metrík, ktorý argument tejto témy výslovne
znehodnotil.

**Podnik.** Prevyváženie odporúčané touto témou je v tomto rozsahu skutočnou
významnou organizačnou zmenou, ktorá pravdepodobne vyžaduje podporu vrcholového
vedenia a viacštvrťročný investičný plán. Zaobchádzajte s ním rovnako vážne ako
s akoukoľvek inou veľkou infraštruktúrnou investíciou v tejto knihe a na
vybudovanie vnútorného argumentu použite konkrétne príklady z tém 7.1 a 7.3,
infláciu metrík a zrieďovanie kvality, ktoré by prevyvážený dashboard zachytil
skôr.

**Štát.** Štátne technologické programy hodnotené predovšetkým podľa dodávania
a výstupných metrík (dodané funkcie, podľa harmonogramu) sú čoraz
zraniteľnejšie presne voči skepse, ktorú opísala téma 5.3, a argument tejto
témy túto zraniteľnosť ďalej zostruje, ako sa zavádzanie nástrojov AI šíri
širším odvetvím, z ktorého štátne agentúry získavajú ľudí a s ktorým sa
porovnávajú. Telemetriu výsledkov budujte ako hlavný základ verejného
vykazovania a zdôvodňovania rozpočtu, čím organizáciu postavíte pred tento
posun, nie zaň.

## Príklady

**Podnik.** Vedenie inžinierstva softvérovej firmy, podnietené priamo takmer
nehodou s infláciou metrík opísanou v príklade finančných technológií z témy
7.1, vykonalo úplný audit pomeru investícií do metrík a zistilo, že takmer
70 % plochy dashboardu a úsilia o inštrumentáciu venovalo metrikám výstupu a
aktivity a len skromne a nekonzistentne investovalo do telemetrie výsledkov. Za
nasledujúci rok firma tento pomer zámerne prevyvážila, vyradila viaceré
výstupné metriky, ktoré audit témy 7.1 označil za najvystavenejšie, a uvoľnenú
kapacitu investovala do inštrumentácie prijatia funkcií a obchodných výsledkov
(témy 5.2, 5.3). Výsledný dashboard predstavený na budúcoročnom zasadnutí
predstavenstva výslovne ocenil ten istý predtým skeptický člen predstavenstva
ako zmysluplne dôveryhodnejší základ na hodnotenie inžinierskych investícií než
verzia s prevahou výstupu, ktorú nahradil.

**Štát.** Národná agentúra digitálnych služieb, ktorá budovala nový program
inžinierskych metrík od nuly práve preto, že jej predchádzajúci dashboard s
prevahou výstupných metrík vyvolal trvalú skepsu zákonodarcov, prijala zásadu
tejto témy výslovne ako zakladajúce dizajnové rozhodnutie: telemetria
výsledkov, čakacia doba občanov, miera dokončenia služby, miera uniknutých
chýb, bude hlavným základom všetkého verejného vykazovania, pričom metriky
výstupu a dodávania ostanú len vnútornými diagnostickými nástrojmi a nikdy
titulnými dôkazmi prezentovanými navonok. Tento dizajn s prednosťou výsledkov,
zámerne postavený vzhľadom na posun generatívnej AI opísaný v tejto časti, dal
vykazovaniu agentúry trvácnosť a dôveryhodnosť pred dozorným výborom, akú jej
predchádzajúci program, postavený na predpokladoch výstupných metrík skoršej
generácie, nikdy nedosiahol.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom rozhodného záväzku k telemetrii výsledkov je program metrík, ktorý
ostáva dôveryhodný cez súčasný technologický posun aj cez to, čo príde po ňom,
namiesto programu, ktorý bude vyžadovať ďalšiu významnú prestavbu, keď výstup
najbližšie zlacnie vďaka nejakej budúcej technologickej zmene. Príklad
softvérovej firmy vyššie to ukazuje konkrétne: prevyvážený dashboard priamo
napravil dôveryhodnosť, ktorú skoršia verzia s prevahou výstupu skutočne
ohrozila.

Celkové náklady vlastníctva sú investícia do infraštruktúry telemetrie
výsledkov odporúčaná touto témou, skutočne významná viacštvrťročná práca pre
veľkú organizáciu, zvážená voči trvalému dlhodobému riziku programu metrík,
ktorý sa stáva čoraz menej dôveryhodným, ako výstup ďalej lacnie. Táto kniha
nežiada, aby ste tú cenu prijali ľahkovážne; je priamym nevyhnutným dôsledkom
toho, že zakladajúci argument témy 1.3 beriete tak vážne, ako od vás táto
záverečná časť knihy žiada.

## Antivzory a úskalia

- **Brať tento posun ako niečo, čo vyžaduje len postupnú úpravu namiesto
  skutočného prevyváženia:** podceňuje rozsah zmeny, ktorú generatívna AI
  priniesla do významu výstupných metrík.
- **Pridávanie metrík výsledkov popri nezmenenej, stále dominantnej sade
  výstupných metrík:** vytvára nafúknutý dashboard namiesto skutočného
  prevyváženia, o ktoré sa táto téma zasadzuje.
- **Investícia do telemetrie výsledkov ako reakcia na konkrétny súčasný
  nástroj AI namiesto trvalej schopnosti:** nechá organizáciu rovnako
  vystavenú ďalšiemu technologickému posunu.
- **Nevybudovaná organizačná trpezlivosť s pomalšou spätnou väzbou telemetrie
  výsledkov:** hrozí návrat k rýchlejším, ale teraz nespoľahlivým výstupným
  metrikám pod tlakom na rýchle výsledky.
- **Vyradenie výstupných metrík bez skutočnej náhrady telemetriou
  výsledkov:** zanechá medzeru v meraní namiesto skutočného zlepšenia.
- **Predkladanie tohto posunu zainteresovaným len ako reakcie na nástroje AI
  namiesto naplnenia zakladajúcej zásady knihy:** podceňuje trvácnosť a
  všeobecnosť argumentu.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Dashboard ostáva s prevahou výstupných metrík bez
  zámernej reakcie na posun opísaný v tejto časti.
- **Úroveň 2, Rozvoj:** Pridali sa niektoré metriky výsledkov, ale celkový
  pomer investícií je stále vážený k výstupu a žiadne metriky sa zámerne
  nevyradili.
- **Úroveň 3, Štandardizácia:** V celej organizácii prebehol zámerný audit a
  prevyváženie k telemetrii výsledkov s vyradením skutočne zastaraných
  výstupných metrík.
- **Úroveň 4, Riadenie:** Infraštruktúra telemetrie výsledkov sa berie ako
  plnohodnotná priebežná inžinierska investícia a organizačná trpezlivosť s jej
  pomalšou spätnou väzbou sa aktívne pestuje a chráni.
- **Úroveň 5, Orchestrácia:** Program metrík organizácie vedie telemetria
  výsledkov ako trvalá dizajnová zásada, preukázateľne odolná cez súčasný
  technologický posun a výslovne postavená tak, aby ostala odolná cez to, čo
  príde.

## Námety na diskusiu

1. Aký je náš skutočný súčasný pomer investícií do výsledkových a výstupných metrík?
2. Ktorú jedinú výstupnú metriku by sme mali tento štvrťrok vyradiť a ktorá výsledková ju má nahradiť?
3. Kde nás organizačná netrpezlivosť nedávno stiahla späť k rýchlejším, ale menej dôveryhodným výstupným metrikám?
4. Je naša investícia do telemetrie výsledkov trvalá, alebo viazaná konkrétne na súčasnú situáciu s nástrojmi AI?
5. Čo by stálo plne sa oddať argumentu tejto témy namiesto postupnej úpravy?

## Hlavné poznatky

- Keď generatívna AI zlacňuje výstup, telemetria výsledkov sa stáva
  **nevyhnutnou, nie len vhodnejšou**; je to zakladajúca zásada témy 1.3, teraz
  naliehavá.
- Metriky, ktoré **tento posun prežijú**, sú tie, ku ktorým kniha celý čas
  smeruje: uniknuté chyby, prijatie, obchodné výsledky, spoľahlivosť a pohoda.
- **Pomer investícií do metrík zámerne auditujte a prevyvážte** a skutočne
  zastarané výstupné metriky vyraďte namiesto len pridávania výsledkových.
- Budujte organizačnú **trpezlivosť s pomalšou spätnou väzbou telemetrie
  výsledkov** a pod tlakom odolajte ťahu späť k rýchlejším, ale nespoľahlivým
  výstupným metrikám.
- Túto investíciu budujte ako **trvalú schopnosť**, nezávislú od konkrétneho
  nástroja AI či dodávateľa, ktorá chráni program metrík pred budúcimi
  technologickými posunmi rovnako ako pred súčasným.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (základ merania založeného na výsledkoch, na ktorom
  stojí celá táto kniha aj záverečná téma časti 7).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (rozlíšenie
  použiteľných a márnivých metrík, ktoré argument tejto témy rozširuje do éry
  AI).
- *The Innovator's Dilemma*, by Clayton M. Christensen (všeobecný vzor, ako sa
  zavedené metriky a praktiky pri prevratnom technologickom posune stávajú
  záťažou).
- *Measure What Matters*, by John Doerr (stanovovanie cieľov orientované na
  výsledky ako organizačný princíp programu metrík, model, ktorý by mal byť
  podľa tejto témy teraz predvolený, nie výnimočný).
