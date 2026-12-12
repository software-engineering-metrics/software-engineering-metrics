# 5.5 Návratnosť investícií do inžinierskych iniciatív

## Prehľad a motivácia

Táto téma uzatvára časť 5 spojením všetkého, čo merali predchádzajúce štyri
témy, kvality, prijatia, výsledkov a nákladov, do jediného finančného
zarámovania, ktoré nakoniec riadi väčšinu veľkých rozhodnutí o inžinierskych
investíciách: **[návratnosti investícií](https://en.wikipedia.org/wiki/Return_on_investment) (ROI)**. Či
organizácia rozhoduje o financovaní modernizácie platformy, veľkého
refaktoringu alebo nového produktového radu, niekto nakoniec musí odpovedať na
otázku vo finančných pojmoch: stojí to za to, čo to stojí. Táto téma je o tom,
ako na ňu odpovedať poctivo pomocou metrík, ktoré táto kniha už vybudovala,
namiesto toho, aby sa otázke vyhýbalo (čím sa vplyv na investičné rozhodnutia
prenecháva ľuďom horšie vybaveným na dobrú odpoveď) alebo aby sa na ňu
odpovedalo nafúknutým neudržateľným prípadom, ktorý poškodí dôveryhodnosť, keď
neobstojí.

Disciplína odporúčaná touto témou priamo čerpá z jednotkovej ekonomiky z témy
5.4 pre nákladovú stranu rovnice a z metrík výsledkov témy 5.3 s ich poctivým
zaobchádzaním s neistotou pripisovania pre stranu prínosov. ROI prípad
postavený takto je nevyhnutne skromnejší a opatrnejší než jednoduché lákavé
titulkové číslo, ale má rozhodujúcu výhodu, ktorú táto kniha zdôrazňuje
všade: obstojí pri preverovaní a organizácia, ktorá dôsledne buduje
obhájiteľné ROI prípady, si získa viac dôvery, a teda viac autonómie v
budúcich investičných rozhodnutiach, než tá, ktorá občas prisľúbi priveľa.

Pre veľké tímy je disciplína ROI tým, čo oddeľuje inžiniersku organizáciu
braná ako strategického partnera od tej, ktorá sa berie ako nákladové
stredisko, ktorého výdavky sa trpia, nie aktívne investujú. Podniky používajú
dôsledné ROI prípady na úspešnú súťaž o kapitál s inými obchodnými
investíciami; štátne organizácie používajú ekvivalentnú disciplínu, často
prerámcovanú ako analýzu nákladov a prínosov, na zabezpečenie a udržanie
verejného technologického financovania proti politickému a rozpočtovému tlaku,
ktorý má málo trpezlivosti s vágnymi nepodloženými sľubmi.

## Kľúčové zásady

- **Poctivý ROI prípad sa stavia z ostatných metrík tejto knihy,** nevymýšľa
  sa zvlášť; náklady z témy 5.4, prínos z tém 5.1 až 5.3.
- **Na nákladovú stranu patria celkové náklady vlastníctva, nie len počiatočné
  náklady.** Priebežná údržba, podpora a náklady na infraštruktúru sa počas
  životnosti systému násobia.
- **Odhady prínosov nesú neistotu; uveďte ju výslovne** namiesto predkladania
  jediného falošne presného čísla.
- **Záporné či hraničné zistenie ROI je legitímny a užitočný výsledok.**
  Disciplína existuje, aby poctivo informovala rozhodnutia, nie aby
  ospravedlňovala už prijaté.
- **Sledujte skutočnú ROI dodatočne, nie len projektovaný prípad vopred.**
  Projekcia, ktorá sa nikdy neporovná so skutočnosťou, organizáciu nič
  nenaučí.

## Odporúčania

### Nákladovú stranu postavte na celkových nákladoch vlastníctva, nie len na počiatočnej investícii

Zahrňte nielen počiatočné náklady vývoja, ale celé **[celkové náklady vlastníctva](https://en.wikipedia.org/wiki/Total_cost_of_ownership) (TCO)**:
priebežnú údržbu, infraštruktúru (jednotková ekonomika z témy 5.4 je tu priamo
užitočná), podporu a náklady obetovanej príležitosti inžinierskej kapacity,
ktorú iniciatíva spotrebuje a ktorá mohla ísť na alternatívnu prácu. Projekt,
ktorý vyzerá lacno podľa počiatočných nákladov, môže byť počas celej životnosti
drahý, keď sa poctivo započíta priebežné bremeno údržby.

### Stranu prínosov postavte na zdokumentovaných poctivých dôkazoch o výsledkoch

Odhady prínosov čerpajte z disciplíny merania výsledkov z tém 5.1 až 5.3:
zlepšenia kvality preložené na nižšie náklady na incidenty a podporu, údaje o
prijatí preložené na hodnotu plynúcu z používania a korelácie s obchodnými
výsledkami vybudované poctivým prístupom reťazca príčin s preverenými
skresleniami z témy 5.3. Nevymýšľajte odhad prínosu z prvých princípov či
optimistického predpokladu, ak sú na jeho podloženie k dispozícii skutočné
namerané alebo porovnateľné historické údaje.

### Neistotu uveďte výslovne a použite rozpätie namiesto jediného čísla

ROI odhady predkladajte ako rozpätie (konzervatívny a optimistický prípad)
namiesto jediného falošne presného čísla a vysvetlite, čo rozpätie poháňa: ktorý
konkrétny predpoklad, ak sa ukáže optimistický či pesimistický, by výsledok
posunul najviac. Zrkadlí to priamo zásadu štatistickej gramotnosti z témy 1.6
uplatnenú na finančnú projekciu a chráni dôveryhodnosť prípadu, pretože jediný
bodový odhad, ktorý sa ukáže nesprávny, poškodí dôveru oveľa viac než dobre
vysvetlené rozpätie, do ktorého skutočný výsledok spadne.

### Záporné či hraničné zistenie berte ako legitímny výsledok

Proces ROI analýzy vybudujte tak, aby naozaj dokázal dospieť k záveru „neoplatí
sa to“, a tento záver, ak ho dôkazy podporujú, berte ako hodnotný výsledok, nie
ako zlyhanie analýzy. Organizácia známa tým, že vždy vyprodukuje len kladné
ROI prípady bez ohľadu na iniciatívu, rýchlo stráca dôveryhodnosť, pretože
zainteresovaní správne usúdia, že analýza v skutočnosti nie je nezávislá od
rozhodnutia, ktoré má informovať.

### Skutočné výsledky sledujte voči projektovanému prípadu a verejne uzavrite slučku

Po dokončení iniciatívy alebo po dosiahnutí zmysluplného míľnika porovnajte
skutočné namerané výsledky s pôvodným projektovaným rozpätím a porovnanie
zverejnite vrátane miest, kde bola projekcia nesprávna. Táto disciplína
uzavretia slučky, podobná odporúčaniu témy 3.7 pre následné kroky po
prieskume, buduje dlhodobú dôveryhodnosť organizácie v prognózovaní ROI a
zlepšuje presnosť budúcich odhadov tým, že vytvára skutočnú viditeľnú spätnú
väzbu.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Jednoduché jednočíselné tvrdenie o ROI | Pôsobivé, ľahko sa komunikuje | Falošne presné; hrozí chyba a poškodenie dôveryhodnosti |
| ROI s rozpätím a uvedenou neistotou | Obhájiteľné, obstojí pri preverovaní, poctivé o tom, čo rozpätie poháňa | Zložitejšie na prezentáciu; vyžaduje viac analytického úsilia |
| Analýza len počiatočných nákladov | Jednoduchá, rýchlo sa vyrobí | Podhodnocuje skutočné náklady vynechaním priebežnej údržby a podpory |
| Úplná analýza celkových nákladov vlastníctva | Presný a úplný obraz skutočnej investičnej ceny | Vyžaduje viac zberu údajov, najmä na projekciu priebežných nákladov |

Hlavným napätím je **presvedčivá jednoduchosť verzus obhájiteľná
poctivosť**, to isté napätie, ktoré téma 5.3 pomenovala pre tvrdenia o
výsledkoch všeobecne, teraz uplatnené konkrétne na finančný prípad. Jednoduché
sebavedomé jednočíselné tvrdenie o ROI sa rozhodovateľovi v danej chvíli ľahšie
predá, ale poctivý prípad s rozpätím, výslovnou neistotou a úplným
započítaním celkových nákladov vlastníctva je to, čo naozaj obstojí počas
životnosti investície a chráni dôveryhodnosť organizácie pre ďalší prípad,
ktorý bude potrebovať predložiť.

## Otázky na diskusiu s vaším tímom

1. **Započítali sme pri našom poslednom veľkom investičnom prípade celkové
   náklady vlastníctva, alebo len počiatočné náklady vývoja?** Vráťte sa k
   pôvodnému prípadu a overte, či zahŕňal priebežnú údržbu a infraštruktúru, a
   ak nie, odhadnite, čo by pridali.

2. **Vychádzal náš odhad prínosu zo zdokumentovaných nameraných dôkazov o
   výsledkoch, alebo z optimistického predpokladu?** Vystopujte stranu prínosov
   nedávneho prípadu k skutočnému zdroju dôkazov a poctivo posúďte, ako
   podložená naozaj bola.

3. **Predložili sme niekedy odhad ROI ako jediné číslo, keď by rozpätie bolo
   poctivejšie?** Prediskutujte, ako by rozpätie vyzeralo pri nedávnom prípade
   a ktorý konkrétny predpoklad určoval jeho šírku.

4. **Dospel niekedy náš proces ROI analýzy k záveru, že iniciatívu sa neoplatí
   robiť, a ako bol ten záver prijatý?** Ak všetky minulé analýzy skončili
   kladne, poctivo prediskutujte, či to odráža skutočne dobrý výber iniciatív,
   alebo proces, ktorý vždy produkuje len odpoveď, akú chcú zainteresovaní
   počuť.

5. **Vrátili sme sa niekedy pri dokončenej iniciatíve k porovnaniu skutočných
   výsledkov s pôvodným projektovaným prípadom?** Ak nie, vyberte skutočnú
   dokončenú iniciatívu a urobte toto porovnanie teraz ako skupinové cvičenie,
   nech je medzera medzi projekciou a skutočnosťou akokoľvek nepríjemná.

6. **Čo by stálo, aby bol náš budúci veľký ROI prípad obhájiteľný pred
   skutočným skeptickým skúmaním niekoho mimo inžinierstva?** Prejdite váš
   ďalší plánovaný prípad a určite najslabší článok jeho súčasného reťazca
   dôkazov skôr, než sa dostane k rozhodovateľovi.

## Pohľad podľa sektorov

**Startup.** Formálna analýza ROI býva menej relevantná než jednoduchšia
otázka prežitia a rastu: pomôže nám táto investícia dosiahnuť ďalší míľnik či
kolo financovania. Aj tak uplatnite tú istú zásadu poctivosti, odolajte
nafukovaniu prípadu na ospravedlnenie rozhodnutia, ku ktorému sa tím už citovo
zaviazal, pretože skúmanie investorov nakoniec uplatní tú istú skepsu, ktorú
táto téma odporúča najprv uplatniť interne.

**Malá firma.** Analýzu ROI udržiavajte primeranú veľkosti rozhodnutia; veľká
viacročná investícia do platformy si zaslúži plnú disciplínu odporúčanú touto
témou, malý nákup nástroja rovnakú prísnosť nevyžaduje. Formálne analytické
úsilie sústreďte na svojich niekoľko najväčších a najdôsledkovejších
rozhodnutí.

**Podnik.** Disciplína ROI v tomto rozsahu určuje, či inžinierstvo úspešne
súťaží o kapitál s inými obchodnými investíciami so zavedenejšími tradíciami
finančnej analýzy. Vybudujte plnú disciplínu celkových nákladov vlastníctva a
rozpätí odporúčanú touto témou ako štandardnú prax a investujte do sledovania
uzatvárania slučky, ktoré buduje dlhodobú dôveryhodnosť prognóz.

**Štát.** Analýza nákladov a prínosov, verejnosektorový ekvivalent ROI, býva
formálnou povinnou súčasťou zdôvodnenia rozpočtu a poctivosť o neistote a
celkových nákladoch vlastníctva je obzvlášť dôležitá tam, kde zistenia môžu
čeliť vonkajšiemu auditu či legislatívnemu skúmaniu. Analýza, ktorá
preceňovala prínos či podceňovala náklady, po odhalení trvalo poškodí
dôveryhodnosť programu u jeho financujúceho orgánu.

## Príklady

**Podnik.** Vedenie inžinierstva firmy s logistickými technológiami navrhlo
veľkú investíciu do migrácie zdedeného monolitu na architektúru mikroslužieb a
pôvodne predložilo jediné optimistické číslo ROI postavené hlavne na
projektovaných zlepšeniach frekvencie nasadzovania. Skeptické otázky
finančného zainteresovaného odhalili, že prípad nezapočítal značnú priebežnú
prevádzkovú zložitosť a náklady na infraštruktúru, ktoré nová architektúra
zavedie. Revidovaný prípad postavený na plných celkových nákladoch vlastníctva
a rozpätí odrážajúcom konzervatívny aj optimistický scenár zlepšenia dodávania
ukázal skromnejší, ale stále kladný očakávaný návrat, a čo je zásadné, obstál
pri skúmaní finančného tímu a získal financovanie tam, kde pôvodný prehnaný
prípad pravdepodobne nie.

**Štát.** Program digitalizácie súdnych spisov štátnej správy postavil
počiatočný prípad nákladov a prínosov iba na úsporách administratívnych
nákladov s jediným presným číslom ROI. Nezávislá kontrola rozpočtového úradu
zistila, že projekcia nezapočítala úspory času na strane občanov ani nižšiu
chybovosť v súdnych konaniach, prínosy skutočné, ale vynechané, pretože sa
ťažšie vyčísľovali než administratívne náklady. Revidovaná analýza tieto
prínosy zahrnula s výslovne uvedeným rozpätím odrážajúcim skutočnú neistotu
merania, čím vznikol silnejší a, čo je dôležité, obhájiteľnejší prípad, ktorý
rozpočtový úrad nakoniec schválil práve preto, že bol transparentný v tom, čo
vie a čo nevie s istotou.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dôslednej disciplíny ROI je, trochu rekurzívne, dôveryhodnosť samotnej
tejto disciplíny: organizácia, ktorá dôsledne buduje poctivé obhájiteľné
prípady vrátane občasného záveru, že iniciatívu sa neoplatí robiť, si získa
väčšiu dôveru, a teda viac autonómie v budúcich investičných rozhodnutiach, než
tá, ktorej prípady sa berú so skepsou, pretože predtým preceňovala. Príklad
logistickej firmy vyššie to ukazuje priamo: revidovaný skromnejší, ale poctivý
prípad uspel tam, kde by nafúknutý originál pod skúmaním pravdepodobne
zlyhal.

Celkové náklady vlastníctva tejto disciplíny sú analytické úsilie o úplné
odhady celkových nákladov vlastníctva, podloženie odhadov prínosov skutočnými
dôkazmi, výslovné uvedenie neistoty a dodatočné sledovanie skutočných
výsledkov. Toto úsilie je naozaj viac práce než rýchly sebavedomý jednočíselný
návrh a oplatí sa práve preto, že alternatíva ohrozuje dôveryhodnosť
organizácie pre každý budúci prípad, ktorý bude potrebovať predložiť.

## Antivzory a úskalia

- **Analýza len počiatočných nákladov bez celkových nákladov vlastníctva:**
  podhodnocuje skutočné investičné náklady, najmä pri dlhožijúcich systémoch.
- **Vymýšľanie odhadov prínosov z optimistického predpokladu namiesto
  zdokumentovaných dôkazov:** vytvára prípad, ktorý neobstojí pri preverovaní.
- **Predkladanie jediného falošne presného čísla ROI namiesto uvedeného
  rozpätia:** poškodzuje dôveryhodnosť, keď sa skutočný výsledok líši od
  bodového odhadu.
- **Analytický proces, ktorý vždy produkuje len kladné závery:** zainteresovaní
  ho správne čítajú ako dôkaz, že proces nie je naozaj nezávislý.
- **Nikdy nesledovať skutočné výsledky voči pôvodnej projekcii:** stráca sa
  spätná väzba, ktorá by zlepšila presnosť budúcich prognóz.
- **Budovanie prípadu na ospravedlnenie rozhodnutia, ku ktorému sa už citovo
  zaviazali, namiesto skutočného informovania rozhodnutia:** koreňová príčina
  väčšiny nafúknutých ROI prípadov.

## Model zrelosti

- **Úroveň 1, Iniciácia:** ROI prípady sú neformálne, nepodložené
  zdokumentovanými dôkazmi a takmer vždy končia kladne bez ohľadu na
  iniciatívu.
- **Úroveň 2, Rozvoj:** Niektoré prípady obsahujú odhady nákladov a prínosov,
  ale celkové náklady vlastníctva sa uplatňujú nedôsledne a neistota sa zriedka
  uvádza výslovne.
- **Úroveň 3, Štandardizácia:** ROI prípady v celej organizácii dôsledne
  používajú plné celkové náklady vlastníctva, zdokumentované dôkazy prínosov a
  uvedené rozpätie odrážajúce skutočnú neistotu.
- **Úroveň 4, Riadenie:** Skutočné výsledky sa po dokončení sledujú voči
  pôvodným projekciám a porovnanie sa zverejňuje a využíva na zlepšenie
  budúcich prognóz.
- **Úroveň 5, Orchestrácia:** Organizácia má preukázanú viacročnú históriu
  presných a poctivých prognóz ROI vrátane prípadov, ktoré správne usúdili, že
  iniciatívu sa neoplatí robiť, a táto história získava inžinierstvu dôveryhodné
  miesto v strategických investičných rozhodnutiach.

## Námety na diskusiu

1. Aký je náš najväčší súčasný investičný prípad a obstál by dnes pri skutočne skeptickom skúmaní?
2. Sledovali sme niekedy skutočný výsledok dokončenej iniciatívy voči pôvodnej projekcii ROI?
3. Čo by sa v našom analytickom procese muselo zmeniť, aby naozaj dokázal dospieť k záveru „neoplatí sa“?
4. Ktorá zložka celkových nákladov vlastníctva najčastejšie chýba v našich súčasných odhadoch?
5. Aký je najslabší článok dôkazov v našom ďalšom plánovanom veľkom investičnom prípade?

## Hlavné poznatky

- ROI prípady stavajte z **ostatných metrík** tejto knihy, náklady z
  jednotkovej ekonomiky (téma 5.4), prínos zo zdokumentovaných dôkazov o
  výsledkoch (témy 5.1 až 5.3), nie z vymyslených predpokladov.
- Zahrňte **celkové náklady vlastníctva**, nie len počiatočné, a odhady prínosov
  uvádzajte ako **rozpätie s výslovnou neistotou**, nie jediné falošne presné
  číslo.
- Vybudujte proces naozaj schopný dospieť k záveru, že iniciatívu **sa neoplatí
  robiť**; analýza, ktorá vždy produkuje len kladné závery, nie je dôveryhodná.
- Po dokončení **sledujte skutočné výsledky voči projekcii** a porovnanie
  zverejnite, aby ste budovali dlhodobú dôveryhodnosť prognóz.
- Poctivá a obhájiteľná disciplína ROI časom získava inžinierstvu **dôveryhodné
  miesto** v strategických investičných rozhodnutiach.

## Odkazy a ďalšie čítanie

- *How to Measure Anything*, by Douglas W. Hubbard (vyčíslenie neistej hodnoty
  a budovanie obhájiteľných odhadov s rozpätím).
- *Cloud FinOps*, by J.R. Storment and Mike Fuller (disciplína celkových
  nákladov vlastníctva pre investície do cloudovej infraštruktúry).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (výskumný základ prepojenia investícií do praktík
  dodávania s obchodným návratom).
- U.S. Office of Management and Budget Circular A-94, usmernenie o analýze
  nákladov a prínosov pre federálne programy (disciplína ROI vo verejnom
  sektore).
