# 1.4 Správa a vlastníctvo metrík

## Prehľad a motivácia

Metrika bez vlastníka je spor, ktorý len čaká, kedy vypukne. Dva tímy
počítajú „aktívnych používateľov“ inak a strávia poradu zosúlaďovaním čísel
namiesto riadenia trendu; dlaždica na dashboarde, ktorú nikto neudržiava,
potichu mesiace zastaráva, kým si to niekto všimne; metriku pôvodne
postavenú na diagnostiku jedného tímu prevezme iný tím na účel, na ktorý jej
pôvodná definícia nebola nikdy navrhnutá. Nič z toho nie je problém merania v
štatistickom zmysle. Je to problém správy a dá sa vyriešiť tou istou
disciplínou, akú organizácie už uplatňujú na kód: výslovným vlastníctvom,
zdokumentovaným [jediným zdrojom pravdy](https://en.wikipedia.org/wiki/Single_source_of_truth)
a procesom kontroly.

Správa nie je byrokracia sama pre seba. Je to to, vďaka čomu program metrík
prežije stret s veľkosťou organizácie. Jeden tím môže mať definície metrík v
niekoho hlave a posun opravovať každodenným rozhovorom. Organizácia s
desiatkami tímov, z ktorých každý metriky vytvára aj spotrebúva, to
nedokáže. Bez správy sa definície potichu rozchádzajú, metriky sa množia bez
toho, aby ich niekto prerezával, a keď si vedenie všimne, že dve správy si
odporujú, cena zosúladenia už bola mnohonásobne zaplatená premárnenými
poradami a narušenou dôverou.

Pre podniky a štátne organizácie nesie správa ďalšiu váhu, pretože metriky
čoraz viac vstupujú do rozhodnutí so skutočnými dôsledkami, rozdelenie
rozpočtu, verejné správy o výkonnosti, zmluvy s dodávateľmi, ktoré prežijú
každého jednotlivca, čo pôvodný dashboard postavil. Charta metrík, ktorá
prežije fluktuáciu zamestnancov a ktorú si môže prečítať a pochopiť každý nový
člen tímu, je to, vďaka čomu čísla organizácie znamenajú o päť rokov to isté
čo dnes.

## Kľúčové zásady

- **Každá metrika má práve jedného vlastníka.** Spoločné vlastníctvo je žiadne
  vlastníctvo; keď definíciu vlastnia všetci, neudržiava ju nikto.
- **Metrika má jeden zdroj pravdy.** Dva systémy, ktoré tú istú metriku
  počítajú rôzne, sú zlyhaním správy, ktoré len čaká na odhalenie.
- **Správa je zapísaná, nie je to ústne tradovaná znalosť.** Charta metrík,
  ktorá žije len v niekoho pamäti, neprežije jeho odchod.
- **Vyradenie je rovnako dôležité ako prijatie.** Zdravý program metrík
  prerezáva rovnako zámerne, ako rastie.
- **Správa sa škáluje podľa dôsledkov, nie podľa počtu metrík.** Metrika,
  ktorá vstupuje do verejnej správy, potrebuje prísnejšiu správu než tá,
  ktorú jeden tím používa na ladenie vlastného šprintu.

## Odporúčania

### Napíšte chartu metrík pre každý súbor metrík, ktorý presahuje hranicu tímu

**Charta metrík** je krátky živý dokument, ktorý uvádza účel súboru metrík,
jeho výslovné necieľe (patrí sem rozlíšenie diagnostická verzus hodnotiaca z
témy 1.1), vlastníka a zdroj pravdy každej metriky a rytmus kontroly. Udržte
ju na jednej strane. Súbor [metrics-charter-example.md](../examples/metrics-charter-example.md) v
sprievodnom repozitári tejto knihy ukazuje jej tvar. Takto krátka charta sa
číta; charta, ktorá sa rozrastie do politického dokumentu, nie.

### Priraďte každej metrike menovaného vlastníka, nie tím

„Túto metriku vlastní platformový tím“ rozptyľuje zodpovednosť, až ju
napokon nikto neudržiava. Pomenujte človeka alebo konkrétnu zodpovednú rolu.
Tento vlastník zodpovedá za to, že definícia metriky ostane presná, že jej
inštrumentácia bude zdravá, a za odpoveď na otázku „prečo toto číslo vyzerá
zle“, keď nevyhnutne príde. Vlastníctvo sa môže a má striedať, keď ľudia
menia role, ale charta by mala vždy menovať aktuálneho vlastníka a toto pole
nikdy nenechať prázdne.

### Stanovte pre každú metriku jeden zdroj pravdy a zakážte paralelný výpočet

Keď dva systémy počítajú rovnako nazvanú metriku rôzne, napríklad „aktívni
používatelia“ jedného tímu rátajú prihlásenia a druhého volania API, výsledný
nesúlad stojí na poradách oveľa viac, než by stála dohoda na jednom zdroji
pravdy vopred. V charte pomenujte smerodajný systém pre každú metriku a
akýkoľvek iný výpočet tej istej metriky považujte buď za chybu na opravu,
alebo za inak pomenovanú metriku, ktorú treba premenovať.

### Zabudujte kontrolu vyraďovania do rytmu správy

Program metrík, ktorý metriky iba pridáva, hromadí rozrastené dashboardy, na
ktorých nikto nedokáže konať (téma 1.1). Pri každej kontrole správy sa popri
navrhovaní nových metrík opýtajte, ktoré existujúce za posledné dva cykly
neinformovali žiadne rozhodnutie a sú kandidátmi na vyradenie. Vyradenie nie
je zlyhanie; je to tá istá disciplína, akú zdravá kódová báza uplatňuje na
mŕtvy kód.

### Prísnosť správy škálujte podľa dôsledkov, nie podľa objemu

Nie každá metrika potrebuje rovnaký proces. Metrika, ktorú si tím vymyslí na
ladenie vlastného šprintu, takmer nepotrebuje inú správu než to, že tím vie,
čo znamená. Metrika, ktorá vstupuje do scorecardu pre vedenie, do verejnej
správy o výkonnosti alebo do odmeny jednotlivca, potrebuje zdokumentovanú
definíciu, menovaného vlastníka, auditnú stopu a schválenie pred nasadením.
Váhu procesu prispôsobte dôsledkom toho, že by metrika bola nesprávna, nie
počtu existujúcich metrík.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadna formálna správa | Rýchle, nízka réžia pre malé tímy | Definície sa rozchádzajú; vlastníctvo sa rozptyľuje; dashboardy sa nekontrolovane rozrastajú |
| Ľahká charta pre každý súbor metrík | Lacná, čitateľná, rastie s organizáciou | Vyžaduje disciplínu, aby ostala aktuálna; pod tlakom termínov sa dá preskočiť |
| Ťažká centrálna rada pre správu metrík | Silná konzistencia, silná auditná stopa | Pomalé schvaľovanie nových metrík; môže sa stať úzkym hrdlom, ktoré tímy obchádzajú |
| Správa škálovaná podľa dôsledkov | Zodpovedá úsilie skutočnému riziku | Vyžaduje úsudok na správne zatriedenie dôsledkov; dá sa obísť podcenením stávok |

Hlavným napätím je **konzistencia verzus rýchlosť**. Ťažká centrálna správa
prináša dôveryhodné a konzistentné metriky, ale brzdí tím práve vtedy, keď
chce niečo rýchlo inštrumentovať a odpovedať na naliehavú otázku. Napätie
vyriešte škálovaním váhy správy podľa dôsledkov: tímy nech voľne
inštrumentujú na vlastnú diagnostiku a plnú disciplínu charty, vlastníctva a
schvaľovania vyžadujte až vtedy, keď metrika prekročí hranicu tímu alebo
vstúpi do hodnotiaceho či verejného použitia.

## Otázky na diskusiu s vaším tímom

1. **Má každá metrika, ktorá presahuje hranicu tímu, menovaného vlastníka, a
   spoznal by sa v tejto zodpovednosti, keby sa ho dnes opýtali?** „Vlastní
   ju platformový tím“ nie je odpoveď; konkrétny človek alebo rola áno.
   Skontrolujte metriky naprieč tímami a overte, či menovaný vlastník, ak
   vôbec existuje, naozaj vie, že túto zodpovednosť nesie.

2. **Kde dnes počítame rovnako nazvanú metriku dvoma rôznymi spôsobmi a koľko
   času sme strávili zosúlaďovaním nesúladu?** Je to jedno z najdrahších a
   najčastejších zlyhaní správy vo veľkých organizáciách a dá sa mu úplne
   predísť zdokumentovaným jediným zdrojom pravdy. Ak máte skutočný príklad,
   prineste ho a vyčíslite jeho cenu.

3. **Kedy sme naposledy vyradili metriku a čo toto rozhodnutie spustilo?**
   Organizácia, ktorá vie opísať len to, ako metriky pridáva, nie ako ich
   odstraňuje, hromadí dlh v dashboardoch. Ak si nespomeniete na žiadne
   vyradenie, už samotná táto absencia je odpoveďou.

4. **Je náš proces správy úmerný dôsledkom, alebo každá metrika prechádza
   rovnako ťažkou kontrolou bez ohľadu na stávky?** Príliš ťažká správa
   pri tímovej metrike s nízkymi stávkami brzdí prácu bez prínosu pre
   bezpečnosť; príliš ľahká správa pri metrike vstupujúcej do verejnej správy
   či rozhodnutia o odmene je skutočné riziko. Zmapujte metriky podľa
   dôsledkov a poctivo porovnajte váhu procesu.

5. **Čo sa stane s vlastníctvom metriky, keď jej autor zmení rolu alebo
   odíde?** Charta metrík, ktorá existuje len v hlave jedného človeka, s ním
   zmizne. Vyskúšajte to tak, že vyberiete metriku a opýtate sa, či by nový
   zamestnanec len z písomnej dokumentácie pochopil jej definíciu, zdroj
   pravdy a účel.

6. **Ako by sme zistili, že sa definícia metriky potichu zmenila?** Zmena
   spôsobu výpočtu bez zmeny názvu či poznámky v histórii je takmer
   neviditeľná, kým niekto neporovná staré a nové údaje a nenájde
   nevysvetliteľný zlom. Prediskutujte, či vaše metriky dnes majú nejakú
   formu záznamu zmien.

## Pohľad podľa sektorov

**Startup.** Formálna správa je zvyčajne prehnaná pre päťčlenný tím, v
ktorom každý vie, čo ktoré číslo znamená. Jedinú disciplínu sa však oplatí
prijať už teraz: písomne menovať jedného vlastníka každej metriky, pretože to
nestojí takmer nič a predíde sa zmätku, keď sa prví noví ľudia začnú pýtať,
čo číslo znamená.

**Malá firma.** Správa tu znamená najmä zvoliť si jeden nástroj ako zdroj
pravdy pre každú metriku a držať sa ho, namiesto toho, aby sa tabuľky a
vstavaný dashboard platformy potichu rozchádzali. Napíšte chartu ako jeden
zdieľaný dokument, hoci aj neformálny, aby si nový zamestnanec vedel zistiť,
čo číslo znamená, bez obchádzania kolegov.

**Podnik.** Tu si správa zarobí na svoje miesto. Zjednoťte definície naprieč
obchodnými jednotkami, vyžadujte chartu pre všetko, čo vstupuje do scorecardu
pre vedenie, a zabudujte kontrolu vyraďovania do opakujúceho sa rytmu správy,
pretože rozrastené dashboardy sa v takom rozsahu rýchlo stávajú drahými, na
údržbe aj na strate dôveryhodnosti, keď dve divízie vykazujú o tej istej veci
protichodné čísla.

**Štát.** Správa tu často má právny alebo auditný rozmer: zverejňované
ukazovatele výkonnosti môžu musieť spĺňať zákonné požiadavky na vykazovanie
a zmena definície môže mať skutočné politické dôsledky. Metodiku verejne
zdokumentujte, definície zmrazte naprieč vykazovacími obdobiami, ak zmena
sama nie je verejne odôvodnená, a nezávislý audit definície metriky, nielen
jej aktuálnej hodnoty, berte ako stálu prax správy.

## Príklady

**Podnik.** Nadnárodná softvérová firma počas integrácie po akvizícii
zistila, že jej dve najväčšie obchodné jednotky definujú „frekvenciu
nasadzovania“ rôzne: jedna počítala každé odoslanie do testovacieho
prostredia, druhá len produkčné vydania. Vedenie porovnávalo výkonnosť
dodávania oboch jednotiek vyše roka pomocou čísel, ktoré v skutočnosti
porovnateľné neboli. Riešením bola celofiremná rada pre správu metrík, ktorá
zverejnila jeden slovník definícií metrík (zrkadlený v téme 9.2 tejto knihy),
vyžadovala od každého tímu potvrdenie súladu a do jedného štvrťroka vyradila
nejednoznačné lokálne definície.

**Štát.** Národný štatistický úrad zodpovedný za zverejňovanie dashboardu
výkonnosti digitálnych služieb zistil, že zmena spôsobu výpočtu ukazovateľa
„vyriešené v rámci SLA“, potichu vykonaná inžinierskym tímom, ktorý opravoval
to, čo považoval za chybu, posunula hlavný údaj o súlade o niekoľko
percentuálnych bodov bez akejkoľvek verejnej dokumentácie zmeny. Úrad
zaviedol formálny proces riadenia zmien pre každú definíciu metriky
vstupujúcu do verejnej správy: navrhované zmeny vyžadujú zdokumentované
zdôvodnenie, porovnanie pred a po zverejnené spolu so zmenou a schválenie
menovaného zodpovedného funkcionára, čím sa uzavrela medzera, ktorá dovolila
predchádzajúcej zmene prejsť bez povšimnutia.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom správy sú predídené náklady na zosúlaďovanie. Každá hodina porady,
na ktorej sa dva tímy hádajú, čie číslo je správne, je hodina, ktorej by
disciplinovaná správa, jeden zdroj pravdy a menovaný vlastník, úplne
predišli. V podnikovom meradle sa tento náklad znásobuje naprieč desiatkami
tímov a môže spotrebovať skutočne významný podiel pozornosti vedenia na
problém, ktorému by jednostranová charta pre každý súbor metrík predišla.

Celkové náklady vlastníctva ľahkej praxe správy, charta, menovaný vlastník,
pravidelná kontrola, sú skromné a väčšinou vopred. Alternatíva, teda zistenie
po roku veľkej iniciatívy, že čísla, ktorým vedenie verilo, nikdy neboli
porovnateľné, stojí dramaticky viac, na premárnenej analýze aj na škodách na
dôveryhodnosti pri dodatočnej oprave verejného či interného záznamu.

## Antivzory a úskalia

- **Vlastníctvo tímu namiesto menovanej osoby:** rozptyľuje zodpovednosť, až
  definíciu nikto neudržiava.
- **Paralelný výpočet tej istej nominálnej metriky:** zaručuje skorší či
  neskorší nesúlad a drahé zosúlaďovanie.
- **Charta, ktorá existuje len v niekoho hlave:** zmizne v okamihu, keď
  dotyčný zmení rolu.
- **Program metrík, ktorý iba pridáva a nikdy nevyraďuje:** vedie k
  rozrasteným dashboardom, na ktorých nikto nedokáže konať.
- **Rovnaká váha správy bez ohľadu na dôsledky:** brzdí prácu s nízkymi
  stávkami a zároveň nedostatočne chráni metriky s vysokými stávkami
  viazané na verejnosť či odmenu.
- **Tiché zmeny definícií:** význam metriky sa posunie bez záznamu zmien a
  historické porovnania potichu prestanú platiť.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky nemajú formálnych vlastníkov; definície
  žijú v individuálnej pamäti a potichu sa medzi tímami rozchádzajú.
- **Úroveň 2, Rozvoj:** Niektoré tímy píšu neformálnu dokumentáciu k vlastným
  metrikám, ale neexistuje spoločný formát charty ani konzistencia naprieč
  tímami.
- **Úroveň 3, Štandardizácia:** Každá metrika presahujúca hranicu tímu má
  zdokumentovanú chartu, menovaného vlastníka a jeden dohodnutý zdroj pravdy,
  vynucované v celej organizácii.
- **Úroveň 4, Riadenie:** Opakujúci sa rytmus správy preveruje ďalšiu
  relevantnosť metrík, vyraďuje tie, ktoré si už nezarábajú na miesto, a
  sleduje zmeny definícií s viditeľnou históriou.
- **Úroveň 5, Orchestrácia:** Správa je úmerná dôsledkom, automatizovaná,
  kde sa dá (katalóg metrík upozorňujúci na nezdokumentované či nevlastnené
  metriky), a organizácia vie na požiadanie preukázať úplný pôvod akéhokoľvek
  zverejneného čísla.

## Námety na diskusiu

1. Vedel by nový zamestnanec len z dokumentácie zistiť, čo naše tri najdôležitejšie metriky skutočne znamenajú?
2. Ktoré z našich metrík dnes dva rôzne systémy počítajú rôzne?
3. Kedy sme naposledy vyradili metriku a ako sme sa rozhodli?
4. Je náš proces správy prísnejší tam, kde sú dôsledky najväčšie, alebo je rovnaký všade?
5. Kto menom vlastní najzávažnejšiu verejnú metriku našej organizácie?

## Hlavné poznatky

- Každá metrika potrebuje **jedného menovaného vlastníka**, nie tím, a
  **jeden zdroj pravdy**, nie paralelný výpočet.
- Pre každý súbor metrík, ktorý presahuje hranicu tímu, napíšte krátku živú
  **chartu metrík** s účelom, necieľmi, vlastníctvom a rytmom kontroly.
- **Vyraďovanie** je rovnako dôležitá disciplína správy ako prijímanie;
  prerezávajte zámerne.
- Prísnosť správy škálujte podľa **dôsledkov**, nie podľa počtu metrík:
  ťažší proces pre verejné, hodnotiace alebo na odmenu viazané metriky.
- Definícia metriky sa môže potichu posunúť; sledujte zmeny s viditeľnou
  históriou, aby dôvera v číslo prežila fluktuáciu zamestnancov.

## Odkazy a ďalšie čítanie

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data
  Governance Program*, by John Ladley (štruktúry správy použiteľné na
  programy metrík).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (organizačná dysfunkcia okolo vlastníctva a používania metrík).
- *Key Performance Indicators*, by David Parmenter (vlastníctvo metrík,
  disciplína definícií a rytmus kontroly).
- Usmernenia U.S. Government Accountability Office (GAO) k meraniu
  výkonnosti a GPRA Modernization Act: správa metrík a riadenie zmien vo
  verejnom sektore.
