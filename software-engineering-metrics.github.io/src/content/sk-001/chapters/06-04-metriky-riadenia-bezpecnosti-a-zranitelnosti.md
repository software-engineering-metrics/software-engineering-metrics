# 6.4 Metriky riadenia bezpečnosti a zraniteľností

## Prehľad a motivácia

Táto téma uzatvára časť 6 rozšírením tej istej disciplíny spoľahlivosti, ktorú
táto časť vybudovala, stanovovania cieľov, párovania s ochrannými metrikami a
poctivého hlásenia incidentov, na odlišné, ale úzko súvisiace riziko: nie či
systém zlyhá sám od seba, ale či ho niekto zámerne zlyhať prinúti alebo
zneužije. Metriky **riadenia zraniteľností** merajú, ako dobre organizácia
nachádza a opravuje bezpečnostné slabiny skôr, než sa zneužijú: koľko
zraniteľností existuje, aké sú vážne a, čo je zásadné, ako rýchlo sa po objavení
odstránia, pretože známa, ale neopravená zraniteľnosť je trvalé vyčísliteľné
riziko, ktoré sa organizácia rozhodla niesť, zámerne alebo zanedbaním.

Hlavná starosť tejto témy priamo zrkadlí prístup témy 4.4 k nálezom statickej
analýzy: surový počet zraniteľností je zlá metrika, ktorá zmiešava triviálne a
kritické problémy, a je vystavená presne tým istým rizikám obchádzania, zúženiu
definície, potlačovaniu a obchádzaniu prahov, ktoré téma 1.2 opisuje všeobecne.
Konkrétnym doplnkom, ktorý bezpečnostné metriky vyžadujú, je čas do nápravy
sledovaný voči závažnosti, pretože kritická zraniteľnosť ležiaca neopravená
mesiace predstavuje zásadne iné riziko než tá istá zraniteľnosť zachytená a
opravená do jedného dňa, informácia, ktorú samotný počet nevie vyjadriť.

Pre veľké tímy bezpečnostné metriky nesú následky nad rámec okamžitého
technického rizika: podniky čelia zmluvnému a reputačnému vystaveniu pri úniku a
štátne organizácie čelia následkom pre národnú bezpečnosť, právo a dôveru
verejnosti, vďaka ktorým sú bezpečnostné metriky otázkou skutočného verejného
záujmu, nie len vnútornou inžinierskou starosťou. Táto téma berie riadenie
zraniteľností s rovnakou prísnosťou a disciplínou párovania s ochrannými
metrikami, akú táto kniha uplatňuje všade, pretože bezpečnostné metriky sú
vystavené každému riziku obchádzania, ktoré kniha opisuje, so zodpovedajúco
vyššími stávkami, keď obchádzanie uspeje.

## Kľúčové zásady

- **Čas do nápravy podľa závažnosti má väčší význam než surový počet
  zraniteľností.** Kritický problém neopravený mesiace je zásadne iné riziko
  než ten istý problém rýchlo zachytený a opravený.
- **Bezpečnostné metriky sú vystavené tým istým rizikám obchádzania ako
  nálezy statickej analýzy** (téma 4.4), s vyššími stávkami, keď obchádzanie
  uspeje.
- **Klasifikácia závažnosti potrebuje vonkajšie štandardizované kritériá**
  všade, kde sa dá, nie čisto vnútorný úsudok, ktorý sa môže posunúť k
  zhovievavosti.
- **Zraniteľnosť nahlásená a rýchlo opravená je znakom zdravého procesu, nie
  zlyhaním na skrývanie.** Trestanie nahlásenia odrádza od hlásenia, od ktorého
  celý systém závisí.
- **Bezpečnostný dlh je kategóriou technického dlhu** (téma 4.5) a mal by o
  prioritizovanú kapacitu na nápravu súťažiť na tom istom výslovnom
  vyčíslenom základe.

## Odporúčania

### Ako hlavnú metriku sledujte čas do nápravy podľa závažnosti

Pri každej objavenej zraniteľnosti zaznamenajte závažnosť (kde sa dá, na
štandardizovanej škále ako [Common Vulnerability Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS) a
sledujte čas od objavenia po skutočnú nápravu, nie po zatvorenie tiketu či po
zlúčenie opravy, ktorá ešte nebola nasadená. Stanovte výslovné ciele času
nápravy podľa závažnosti, pri kritických problémoch bežne meraných v dňoch a pri
menej závažných v týždňoch, a ako hlavnú metriku bezpečnostného zdravia
sledujte plnenie týchto cieľov namiesto surového neváženého počtu
zraniteľností.

### Používajte štandardizované hodnotenie závažnosti namiesto čisto vnútorného úsudku

Kde existuje štandardizovaný vonkajší systém hodnotenia ako CVSS, používajte ho
ako hlavný základ klasifikácie závažnosti namiesto úplného spoliehania sa na
vnútorný a potenciálne nekonzistentný úsudok. Zrkadlí to disciplínu
klasifikácie uniknutých chýb z témy 5.1 a klasifikácie incidentov z témy 6.2,
uplatnenú na bezpečnosť, a odoláva tomu istému riziku zhovievavého posunu, pred
ktorým tie témy varujú, pretože externe ukotvené skóre sa potichu predefinovať
nadol ťažšie než čisto vnútorné.

### Budujte skutočne netrestajúcu kultúru nahlasovania zraniteľností a vnútorných hlásení

Zásadu retrospektív bez obviňovania z témy 6.2 priamo uplatnite na
bezpečnosť: inžinier, ktorý objaví a nahlási zraniteľnosť, ktorú sám zaviedol,
alebo výskumník, ktorý zodpovedne oznámi zraniteľnosť nájdenú zvonka, by sa mali
brať ako poskytovatelia cennej služby, nie ako priznávajúci zlyhanie. Trestanie
nahlásenia, vnútorne či od externých výskumníkov, spoľahlivo odrádza presne od
toho hlásenia, od ktorého celý systém riadenia zraniteľností závisí, a
skutočné riziko zaháňa do podzemia namiesto do riadeného procesu nápravy.

### Bezpečnostný dlh berte ako kategóriu v backlogu technického dlhu

Známe zraniteľnosti s prijatým rizikom, ktoré sa zámerne ešte neopravili pre
súperiace priority, začleňte do toho istého viditeľného vyčísleného backlogu
technického dlhu opísaného v téme 4.5 s rovnakým zarámovaním ceny opravy oproti
cene nosenia. Tým sa zabráni, aby bezpečnostné riziko buď zmizlo do
neviditeľného nezdokumentovaného stavu „vieme o tom“, alebo neférovo súťažilo s
vývojom funkcií bez výslovného vyčísleného argumentu za svoju prioritu.

### Metriky zraniteľností spájajte s kontextom vystavenia a zneužiteľnosti

Nie každá zraniteľnosť s rovnakým nominálnym skóre závažnosti nesie rovnaké
skutočné riziko: kritická zraniteľnosť vnútorného nástroja bez vonkajšieho
sieťového vystavenia je iné riziko než rovnaká nominálna závažnosť v službe
prístupnej z internetu spracúvajúcej údaje zákazníkov. Kde sa dá, prioritizáciu
vážte skutočným kontextom vystavenia a zneužiteľnosti, nie len skóre
závažnosti, aby sa kapacita na nápravu sústredila najprv na skutočne
najrizikovejšie položky.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Surový počet zraniteľností | Jednoduché vykazovanie | Zmiešava triviálne a kritické problémy; ľahko sa obchádza potlačovaním |
| Sledovanie času do nápravy vážené závažnosťou | Odráža skutočné vystavenie riziku v čase | Vyžaduje disciplinovanú konzistentnú klasifikáciu a sledovanie |
| Čisto vnútorný úsudok závažnosti | Pružný, prispôsobený kontextu | Náchylný na zhovievavý posun a nekonzistentnosť medzi tímami |
| Štandardizované vonkajšie hodnotenie (napr. CVSS) plus váženie kontextom | Konzistentné, externe ukotvené, odoláva obchádzaniu | Na skutočne presnú prioritizáciu vyžaduje dodatočnú analýzu kontextu |

Hlavným napätím je **konzistentnosť verzus kontext**. Čisto štandardizovaný
prístup hodnotenia je konzistentný a odolný voči obchádzaniu, ale môže minúť
skutočný kontext, vystavenie a zneužiteľnosť, ktorý určuje skutočné riziko; čisto
kontextový vnútorne posudzovaný prístup zachytí nuansy, ale je náchylný na to
isté riziko zhovievavého posunu, pred ktorým táto kniha varuje pri každej inej
metrike závislej od klasifikácie. Napätie vyriešte ukotvením v štandardizovanom
hodnotení ako konzistentnom základe a potom na ňom uplatnite zdokumentované
auditovateľné váženie kontextom namiesto ktoréhokoľvek extrému samostatne.

## Otázky na diskusiu s vaším tímom

1. **Sledujeme čas do nápravy podľa závažnosti, alebo len surový počet
   zraniteľností?** Pozrite sa na skutočnú súčasnú metriku a overte, či
   rozlišuje kritický problém neopravený mesiace od opraveného do dňa, pretože
   surový počet zaobchádza s týmito veľmi rôzne rizikovými situáciami rovnako.

2. **Používame štandardizovaný vonkajší systém hodnotenia závažnosti, alebo sa
   klasifikácia opiera o čisto vnútorný a potenciálne nekonzistentný úsudok?**
   Ak čisto vnútorný, prediskutujte, čo by na súčasnej praxi klasifikácie
   zmenilo prijatie štandardu ako CVSS.

3. **Cítil by sa inžinier, ktorý zaviedol a potom nahlásil zraniteľnosť,
   bezpečne, alebo by sa obával trestu?** Je to priama bezpečnostná verzia
   otázky o kultúre bez obviňovania z témy 6.2 a poctivá odpoveď tu má obrovský
   význam pre to, či sa údajom o zraniteľnostiach vôbec dá veriť.

4. **Máme viditeľný vyčíslený backlog známych zraniteľností s prijatým rizikom,
   alebo sa stav „vieme o tom“ časom potichu stáva neviditeľným a neriešeným?**
   Overte, či sa bezpečnostný dlh sleduje s rovnakou prísnosťou ako všeobecný
   backlog technického dlhu (téma 4.5).

5. **Zohľadňuje naša prioritizácia nápravy skutočné vystavenie a zneužiteľnosť,
   alebo sa opiera čisto o nominálne skóre závažnosti bez ohľadu na kontext?**
   Vyberte skutočný príklad, keď dve zraniteľnosti s podobnou nominálnou
   závažnosťou niesli veľmi rozdielne skutočné riziko, a prediskutujte, či by
   ich súčasný proces zoradil správne.

6. **Posunula sa niekedy klasifikácia závažnosti zraniteľnosti časom nadol bez
   jasného zdôvodnenia?** Zrkadlí to vzor obchádzania cez definíciu, pred
   ktorým varujú témy 1.2 aj 6.2; auditujte vzorku nedávnych klasifikácií na
   toto konkrétne riziko.

## Pohľad podľa sektorov

**Startup.** Formálne procesy riadenia zraniteľností sú veľmi skoro často
zbytočné, ale zavedenie základného automatizovaného skenovania závislostí a
jednoduchej poctivej normy vnútorného hlásenia od začiatku stojí málo a bráni
neviditeľnému hromadeniu bezpečnostného dlhu skôr, než má tím kapacitu riešiť
ho systematicky.

**Malá firma.** Väčšina moderných vývojových platforiem obsahuje bezplatné
alebo lacné automatizované skenovanie zraniteľností závislostí; zapnite ho skoro
a sledujte čas do nápravy pri všetkom označenom ako kritické, aj bez vyhradenej
bezpečnostnej funkcie či sofistikovaných nástrojov.

**Podnik.** Konzistentné štandardizované hodnotenie závažnosti a skutočne
netrestajúca kultúra nahlasovania sú nevyhnutné a obe sa vo veľkom udržiavajú
ťažšie, keďže nekonzistentnosť v desiatkach tímov a kultúrny posun k hľadaniu
vinníka po vážnom incidente sú stálym rizikom. Investujte do vyhradenej funkcie
správy bezpečnosti na udržiavanie konzistentnosti klasifikácie a aktívnu ochranu
kultúry nahlasovania.

**Štát.** Bezpečnostné metriky sa tu často priamo prelínajú s národnou
bezpečnosťou, regulačným súladom a dôverou verejnosti a vážna zle zvládnutá
zraniteľnosť môže mať následky ďaleko nad rámec typického úniku v súkromnom
sektore. Udržiavajte prísnu externe ukotvenú klasifikáciu závažnosti, aktívne
chráňte vnútornú aj vonkajšiu kultúru nahlasovania a s bezpečnostným dlhom
zaobchádzajte s transparentnosťou a prísnosťou prioritizácie odporúčanou touto
témou, pretože nezdokumentovaná potichu prijatá kritická zraniteľnosť vo
verejnej infraštruktúre je skutočne vážne auditovateľné riziko.

## Príklady

**Podnik.** Bezpečnostný tím softvérovej firmy roky vykazoval vedeniu len surový
počet zraniteľností, číslo, ktoré bolo ploché a dávalo falošný pocit
stability. Revidovaná analýza času do nápravy vážená závažnosťou odhalila, že
hoci celkový počet bol plochý, náprava kritických zraniteľností trvala v
priemere vyše deväťdesiat dní, ďaleko za rozumným cieľom, pretože v každom
plánovacom cykle neúspešne súťažili s vývojom funkcií bez akejkoľvek vyhradenej
chránenej kapacity. Zavedenie tvrdého sedemdňového cieľa nápravy kritických
zraniteľností podloženého chránenou kapacitou na nápravu bezpečnostného dlhu,
ktorá zrkadlila model prideľovania technického dlhu z témy 4.5, znížilo za dva
štvrťroky priemerný čas nápravy kritických zraniteľností pod päť dní.

**Štát.** Národná agentúra pre infraštruktúru po externom bezpečnostnom audite
zistila, že vnútorní inžinieri sa neformálne vyhýbali nahlasovaniu zraniteľností
objavených vo vlastnom kóde v obave, že sa to nepriaznivo odrazí na ich
hodnotení výkonu, jasná paralela s obviňovaním poháňaným nedostatočným hlásením
incidentov z témy 6.2. Agentúra zaviedla výslovnú verejne oznámenú politiku,
ktorá chránila vnútorných ohlasovateľov zraniteľností pred akýmikoľvek
následkami pre výkon, priamo podľa praxe reakcie na incidenty bez obviňovania, a
počet vnútorných hlásení zraniteľností sa za nasledujúci rok výrazne zvýšil,
čo vedenie agentúry správne vyložilo ako dôkaz zlepšenej detekcie a poctivého
hlásenia, nie zhoršujúcej sa kvality kódu, a vyhlo sa prirodzenému, ale mylnému
záveru, že rastúce číslo musí znamenať zhoršenie.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dôsledného, dobre klasifikovaného a poctivo hláseného riadenia
zraniteľností je predídená cena úniku, ktorá pri vážnom bezpečnostnom incidente
často mnohonásobne prevyšuje cenu proaktívnej nápravy, popri predídených
regulačných, zmluvných a reputačných škodách. Príklad softvérovej firmy vyššie
ukazuje konkrétny mechanizmus: bezpečnostný dlh roky potichu prehrával
prioritizačnú súťaž s vývojom funkcií, presne vzor, pred ktorým téma 4.5 varuje
pre technický dlh všeobecne, kým ho priamo neopravila chránená kapacita na
nápravu.

Celkové náklady vlastníctva zahŕňajú nástroje automatizovaného skenovania,
chránenú kapacitu na nápravu, ktorú táto téma odporúča vyhradiť, a trvalú
kultúrnu investíciu do netrestajúcej praxe nahlasovania. Tá cena je skromná v
porovnaní s cenou vážnej úspešne zneužitej zraniteľnosti, ktorú by proaktívna a
dobre prioritizovaná náprava zachytila a opravila dávno pred tým, než sa mohla
zneužiť.

## Antivzory a úskalia

- **Sledovanie len surového počtu zraniteľností:** zmiešava triviálne a
  kritické problémy a dáva falošný pocit stability či krízy bez ohľadu na
  skutočné riziko.
- **Čisto vnútorná neštandardizovaná klasifikácia závažnosti:** náchylná na
  zhovievavý posun a nekonzistentnosť medzi tímami.
- **Trestanie nahlásenia zraniteľností, vnútorného či vonkajšieho:** zaháňa
  skutočné riziko do podzemia namiesto do riadeného procesu nápravy.
- **Bezpečnostný dlh bez viditeľného vyčísleného backlogu:** predvolene prehráva
  prioritizačnú súťaž s vývojom funkcií.
- **Prioritizovanie len podľa nominálneho skóre závažnosti bez ohľadu na
  vystavenie a zneužiteľnosť:** zle nasmeruje obmedzenú kapacitu na nápravu.
- **Výklad rastúceho počtu hlásení zraniteľností ako dôkaz klesajúcej kvality
  bez overenia, či sa nezlepšilo samotné hlásenie:** konkrétny prípad pasce
  skresľujúcej premennej z témy 1.6.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Zraniteľnosti sa sledujú, ak vôbec, ako surový počet
  bez váženia závažnosti, sledovania času nápravy a s trestajúcou kultúrou
  nahlasovania.
- **Úroveň 2, Rozvoj:** Existuje určitá klasifikácia závažnosti, ale štandardy
  sú nekonzistentné a čas nápravy sa nesleduje voči výslovným cieľom.
- **Úroveň 3, Štandardizácia:** Štandardizované externe ukotvené hodnotenie
  závažnosti a výslovné ciele času nápravy podľa závažnosti sa uplatňujú
  dôsledne so skutočne netrestajúcou kultúrou nahlasovania.
- **Úroveň 4, Riadenie:** Bezpečnostný dlh sa sleduje vo viditeľnom vyčíslenom
  backlogu s chránenou kapacitou na nápravu; prioritizácia zohľadňuje kontext
  vystavenia a zneužiteľnosti, nie len závažnosť.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne merateľné
  skrátenie času nápravy kritických zraniteľností a preukázať trvalú
  dôveryhodnú kultúru nahlasovania, ktorá prináša poctivé a úplné údaje o
  zraniteľnostiach.

## Námety na diskusiu

1. Aký je náš súčasný priemerný čas nápravy kritických zraniteľností a spĺňa výslovný cieľ?
2. Cítil by sa inžinier, ktorý zaviedol zraniteľnosť, bezpečne, keby ju sám nahlásil?
3. Máme viditeľný vyčíslený backlog známeho bezpečnostného dlhu s prijatým rizikom?
4. Zohľadňuje naša prioritizácia nápravy skutočné vystavenie, alebo len nominálnu závažnosť?
5. Posunula sa niekedy klasifikácia závažnosti časom nadol bez jasného zdôvodnenia?

## Hlavné poznatky

- Ako hlavnú metriku bezpečnostného zdravia sledujte **čas do nápravy podľa
  závažnosti**, nie surový počet zraniteľností.
- Ako konzistentný základ používajte **štandardizované vonkajšie hodnotenie
  závažnosti** (napr. CVSS), odolné voči riziku zhovievavého posunu, ktoré
  pozýva čisto vnútorný úsudok.
- Budujte skutočne **netrestajúcu kultúru nahlasovania**; trestanie hlásenia
  zaháňa skutočné riziko do podzemia.
- **Bezpečnostný dlh berte ako kategóriu technického dlhu** (téma 4.5), ktorá
  férovo súťaží o chránenú kapacitu na nápravu.
- Prioritizáciu vážte **skutočným vystavením a zneužiteľnosťou**, nie len skóre
  závažnosti.

## Odkazy a ďalšie čítanie

- Špecifikácia Common Vulnerability Scoring System (CVSS) od FIRST.org:
  štandardizovaný rámec hodnotenia závažnosti spomínaný v celej tejto téme.
- Zdroje nadácie OWASP o riadení zraniteľností a praxi životného cyklu
  bezpečného vývoja softvéru.
- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (zásady kultúry bez obviňovania, ktoré táto téma uplatňuje na nahlasovanie
  bezpečnosti).
- NIST Special Publication 800-40, *Guide to Enterprise Patch Management
  Planning*: smerodajné usmernenie k praxi nápravy zraniteľností.
