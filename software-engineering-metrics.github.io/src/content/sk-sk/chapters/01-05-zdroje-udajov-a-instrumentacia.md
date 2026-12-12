# 1.5 Zdroje údajov a inštrumentácia

## Prehľad a motivácia

Metrika je len taká dôveryhodná ako údaje pod ňou a väčšina programov metrík
vynakladá oveľa viac úsilia na návrh dashboardov než na overovanie pipeline,
ktorá ich napája. Je to naopak. Nádherne navrhnutý graf postavený na
nekonzistentnej, samohlásenej alebo potichu pokazenej inštrumentácii je horší
než žiadny graf, pretože vyzerá smerodajne a pritom sa mýli. Táto téma je o
nenápadných základoch, ktoré zvyšok knihy predpokladá: odkiaľ inžinierske
údaje skutočne pochádzajú, kedy dôverovať automatizovanej inštrumentácii pred
vlastným hlásením, a o zlyhaniach kvality údajov, ktoré potichu znehodnotia
metriku skôr, než si to niekto všimne.

Údaje o softvérovom inžinierstve pochádzajú z niekoľkých typov zdrojov s
rôznou spoľahlivosťou. Správa verzií a pipeline [CI/CD](https://en.wikipedia.org/wiki/CI/CD)
vytvárajú objektívne, časovo označené a ťažko falšovateľné záznamy o tom, čo
sa skutočne stalo. Systémy na sledovanie úloh a nástroje riadenia projektov
vytvárajú záznamy závislé od toho, že ľudia stav aktualizujú správne a
včas, čo často robia nedôsledne. Prieskumy vytvárajú samohlásené údaje,
neoceniteľné pre veci, ktoré žiadny systém nepozoruje, ako je spokojnosť, no
podliehajú skresleniu pamäti a spoločenskej želateľnosti. Platformy
observability vytvárajú systémovú telemetriu, ktorá je objektívna, ale
pokrýva len to, čo bolo inštrumentované. Keď viete, do ktorej kategórie
údaje danej metriky patria, viete, ako veľmi im dôverovať a na aké zlyhania
dávať pozor.

V podnikovom a štátnom meradle sa problémy s kvalitou údajov znásobujú,
pretože vzdialenosť medzi vznikom údaju a jeho konečným použitím na
dashboarde rastie cez viaceré systémy, integrácie a transformácie. Pole,
ktoré v zdrojovom systéme znamená jednu vec, môže v reportovacej vrstve
znamenať niečo mierne iné, a nikto ďalej v reťazci si to nevšimne, pretože
číslo vyzerá hodnoverne. Správna inštrumentácia je menej vzrušujúca než
správne rámce, ale je to základ, na ktorom stojí všetko ostatné v tejto
knihe.

## Kľúčové zásady

- **Uprednostňujte inštrumentáciu pred vlastným hlásením všade, kde systém
  dokáže udalosť priamo pozorovať.** Časová značka nasadenia z pipeline je
  dôveryhodnejšia než počet nasadení, ktorý tím sám nahlási.
- **Vlastné hlásenie používajte len na to, čo sa nedá priamo pozorovať.**
  Spokojnosť, vnímané trenie a pohoda nemajú náhradu v systéme záznamov;
  pýtajte sa priamo a prieskum dobre navrhnite (téma 3.7). Vlastné
  hlásenie vyhraďte práve pre túto kategóriu.
- **Údaje každej metriky majú zdrojový systém, spôsob zberu a známy režim
  zlyhania.** Zdokumentujte všetky tri, nie len definíciu.
- **Kvalita údajov sa kazí potichu.** Pipeline, ktorá pred rokom fungovala
  správne, môže byť dnes potichu pokazená a dashboard bude bez sťažností
  ďalej zobrazovať nesprávne číslo.
- **Inštrumentujte v mieste pravdy, nie za prekladom.** Každý skok medzi
  udalosťou a dashboardom je príležitosťou na posun významu.

## Odporúčania

### Skôr než metrike uveríte, priraďte ju k jej skutočnému zdrojovému systému

Pri každej metrike na dashboarde pomenujte konkrétny systém, ktorý vytvára
podkladovú udalosť: pipeline CI/CD pre udalosti nasadenia, hosting správy
verzií pre commity a zlúčenia, systém sledovania incidentov pre záznamy o
výpadkoch, platformu prieskumov pre samohlásenú spokojnosť. Ak neviete
konkrétny systém pomenovať, v skutočnosti neviete, odkiaľ číslo pochádza, a
nedokážete posúdiť jeho spoľahlivosť. Toto priradenie je predpokladom charty
správy z témy 1.4, nie samostatným cvičením.

### Inštrumentujte pri udalosti, nie pri správe

Najspoľahlivejšie údaje zachytávajú udalosť automaticky v okamihu, keď
nastane: pipeline zaznamená nasadenie v momente jeho dokončenia, systém
správy verzií zaznamená zlúčenie v momente, keď dopadne. Údaje závislé od
toho, že si človek spomenie dodatočne aktualizovať stavové pole, označiť
ticket ako „hotový“, ručne zapísať nasadenie do tabuľky, strácajú presnosť
tým viac, čím ďalej sú od samotnej udalosti a čím je zodpovedný človek
zaneprázdnenejší. Kde existuje automatizovaná udalosť, uprednostnite ju pred
ľudským hlásením tej istej skutočnosti.

### Prieskumy vyhraďte na to, čo vie povedať iba človek

Niektoré veci sa zo systémovej telemetrie skutočne nedajú pozorovať: či
inžinier cíti, že jeho práca má zmysel, či je proces frustrujúci, či rastie
riziko vyhorenia. Na to sa treba priamo opýtať a správnym nástrojom je dobre
navrhnutý prieskum (mechaniku rozoberá téma 3.7). Chybou je používať vlastné
hlásenie na veci, ktoré by systém pozoroval priamo, napríklad žiadať
inžinierov o odhad ich vlastnej frekvencie nasadzovania namiesto jej
vytiahnutia z pipeline, čo do údajov, ktoré mohli byť objektívne, vnáša
zbytočný šum a skreslenie.

### Zabudujte kontroly kvality údajov do samotnej pipeline

S pipeline metrík zaobchádzajte rovnako prísne ako s produkčným kódom:
pridajte automatické kontroly, ktoré upozornia, keď zdroj prestane posielať
údaje, keď sa nečakane posunie rozdelenie poľa alebo keď počet nečakane
klesne na nulu. Dashboard, ktorý potichu zobrazuje zastarané či pokazené
údaje, akoby boli aktuálne, je horší než dashboard, ktorý viditeľne ukazuje
„údaje nie sú k dispozícii“, pretože prvý neviditeľne rozrušuje dôveru,
kým druhý aspoň hovorí pravdu o vlastných obmedzeniach.

### Zdokumentujte spôsob zberu popri definícii

Definícia metriky („lead time zmien“) nie je úplná bez spôsobu zberu
(meraný od časovej značky prvého commitu v správe verzií po časovú značku
produkčného nasadenia v pipeline, bez hotfix vetiev). Dva tímy s rovnakou
definíciou, ale rôznym spôsobom zberu budú stále produkovať neporovnateľné
čísla. Zaznamenajte oboje do charty metrík z témy 1.4 a zmenu ktoréhokoľvek z
nich považujte za zmenu, ktorá vyžaduje rovnakú zdokumentovanú kontrolu.

## Kompromisy: výhody a nevýhody

| Typ zdroja | Výhody | Nevýhody |
| --- | --- | --- |
| Automatizovaná inštrumentácia pipeline (CI/CD, správa verzií) | Objektívna, časovo označená, ťažko falšovateľná, nízka priebežná námaha | Vyžaduje počiatočnú inžiniersku investíciu do vybudovania a údržby |
| Údaje zo sledovania úloh a riadenia projektov | Široko dostupné, tímom známe | Závisia od ľudskej starostlivosti; medzi tímami často nekonzistentné |
| Prieskumy a vlastné hlásenie | Jediný zdroj subjektívnej skúsenosti (spokojnosť, pohoda) | Skreslenie pamäti, spoločenská želateľnosť, únava z odpovedania |
| Platformy observability a telemetrie | Bohatý systémový signál v reálnom čase | Pokrývajú len to, čo bolo výslovne inštrumentované; vo veľkom môžu byť drahé |

Hlavným napätím je **objektivita verzus pokrytie**. Automatizovaná
inštrumentácia je najdôveryhodnejší zdroj, ale subjektívnu skúsenosť
nepozoruje vôbec, kým prieskumy dosiahnu presne to, čo automatizácia
nedokáže, no nesú skutočné riziko skreslenia. Napätie vyriešte tak, že
automatizovanú inštrumentáciu použijete všade, kde sa udalosť dá priamo
pozorovať, a vlastné hlásenie vyhradíte výlučne na to, čo skutočne vyžaduje
opýtať sa človeka, nikdy ako lenivú náhradu za údaje, ktoré mohol dodať
systém.

## Otázky na diskusiu s vaším tímom

1. **Vieme pri našich piatich najdôležitejších metrikách pomenovať presný
   zdrojový systém a spôsob zberu, alebo predpokladáme definíciu bez toho, aby
   sme vedeli, odkiaľ údaje skutočne pochádzajú?** Je to prekvapivo častá
   medzera: metrika sa prevezme z rámca alebo z predvoleného dashboardu
   dodávateľa a nikto v súčasnom tíme nevie, ktorý systém podkladové údaje
   vytvára a ako. Ako skupinové cvičenie dohľadajte pôvod každej z nich.

2. **Ktoré z našich metrík sa spoliehajú na vlastné hlásenie pri niečom, čo
   by systém pozoroval priamo, a čo by stálo nahradiť ho skutočnou
   inštrumentáciou?** Samohlásené počty nasadení, samohlásené odpracované
   hodiny a samoodhadovaný cycle time sú bežné príklady zlého zdroja údajov
   pre niečo, čo by automatizácia zachytila spoľahlivejšie. Identifikujte
   ich a uprednostnite náhradu tých s najvyššími stávkami.

3. **Ako by sme zistili, že sa niektorá naša dátová pipeline potichu
   pokazila?** Väčšina organizácií objaví pokazenú pipeline metrík až vtedy,
   keď niekto spozoruje, že číslo vyzerá nepravdepodobne, čo môže trvať
   mesiace. Prediskutujte, či niektoré z vašich pipeline majú dnes
   automatické kontroly zdravia, a ak nie, ktoré ich potrebujú ako prvé.

4. **Kde preklad medzi systémami zmenil význam metriky bez toho, aby to
   niekto zámerne rozhodol?** Pole, ktoré v zdrojovom systéme znamená jednu
   vec, môže po integrácii či migrácii znamenať niečo mierne iné a výsledné
   číslo môže vyzerať hodnoverne a byť nesprávne. Prejdite celú dátovú cestu
   najzávažnejšej metriky a hľadajte miesta prekladu.

5. **Dokumentujeme v charte metrík spôsoby zberu, nie len definície?** Dva
   tímy môžu mať spoločný názov aj definíciu metriky a počítať ju rôznymi
   spôsobmi zberu, čím vznikajú čísla, ktoré v skutočnosti porovnateľné nie
   sú. Skontrolujte vzorku chárt práve z tohto hľadiska.

6. **Ako pri nečakanom pohybe čísla rozlíšime skutočný trend od artefaktu
   kvality údajov?** Náhly posun metriky je často prvým znakom buď skutočnej
   zmeny, alebo pokazenej pipeline a rozlíšenie oboch vyžaduje poznať zdroj
   údajov dosť dobre na rýchle preskúmanie. Prediskutujte, aký bol váš
   skutočný postup pri poslednom nevysvetlenom posune metriky.

## Pohľad podľa sektorov

**Startup.** Pri malom stacku môže väčšina metrík pochádzať priamo od vášho
poskytovateľa CI/CD, hostingu správy verzií a ľahkého nástroja na
prieskumy, bez budovania vlastných pipeline. Rizikom je preskočiť aj základné
kontroly zdravia, lebo tím napreduje rýchlo; päťminútová automatická kontrola,
že zdroj údajov stále posiela udalosti, je lacná poistka proti tichému
letu naslepo.

**Malá firma.** Oprite sa o vstavané reporty existujúcich nástrojov namiesto
budovania vlastných dátových pipeline, na ktorých údržbu nemáte kapacitu.
Výslovne uveďte, ktoré čísla pochádzajú z automatizovaných systémov a ktoré
sú odhady, ktoré niekto píše do tabuľky, pretože ich spoľahlivosť je veľmi
rozdielna, aj keď skončia na tej istej stránke.

**Podnik.** Problémy s kvalitou údajov sa znásobujú naprieč integráciami,
migráciami a hranicami obchodných jednotiek. Investujte do centralizovaných a
dobre monitorovaných dátových pipeline pre najzávažnejšie metriky,
automatické kontroly kvality údajov zaveďte ako štandardnú prax a pri
porovnávaní metrík medzi obchodnými jednotkami auditujte spôsoby zberu, nie
len definície.

**Štát.** Pôvod údajov môže mať právnu a auditnú váhu: zverejnený údaj o
výkonnosti môže musieť obstáť pri externom audite nielen svojej hodnoty, ale
celého reťazca zberu. Výslovne dokumentujte rodokmeň údajov, historické
záznamy o spôsobe zberu uchovávajte aj po zmene metodiky a buďte pripravení
presne preukázať, ako číslo vzniklo, nie len jeho aktuálnu hodnotu.

## Príklady

**Podnik.** Vedenie inžinierstva firmy finančných služieb dva roky sledovalo
„lead time zmien“, kým zistilo, že migrácia dátovej pipeline spred
osemnástich mesiacov potichu prepla zdroj časovej značky z prvého commitu na
vytvorenie pull requestu a skrátila zdanlivý lead time v každom tíme v
priemere o niekoľko hodín bez toho, aby si zmenu niekto všimol alebo ju
schválil. Náprava zaviedla kontrolu kvality údajov, ktorá týždeň čo týždeň
porovnáva rozdelenie každej metriky a štatisticky nezvyčajné posuny posiela
na ľudské preskúmanie, a v nasledujúcom roku zachytila ďalšie dva tiché
problémy v pipeline.

**Štát.** Verejný dashboard spoľahlivosti služieb dopravnej agentúry sa
opieral o zmes automatizovanej senzorovej telemetrie a ručne zadávaných
hlásení o incidentoch z regionálnych pobočiek. Audit zistil, že regióny s
menšou personálnou kapacitou systematicky podhlasovali drobné incidenty, nie
z nepoctivosti, ale jednoducho preto, že ručné zadávanie súťažilo o čas s
naliehavejšou prácou, a tak bol zverejnený údaj o spoľahlivosti lepší než
skutočnosť práve v regiónoch, kde si najmenej mohli dovoliť prehliadnuť
nedofinancovanú údržbu. Agentúra nahradila ručné zadávanie incidentov
automatickým zaznamenávaním spúšťaným senzormi všade, kde to bolo možné, a k
zverejnenému údaju pridala zdokumentovaný odhad pokrytia ručným hlásením.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom solídnej inštrumentácie je istota: vedenie, ktoré dôveruje svojim
údajom, podľa nich dokáže konať rozhodne, kým tím, ktorého popálila potichu
pokazená pipeline, začne spochybňovať každé číslo, a to spomaľuje každé
rozhodnutie závislé od metrík. Táto strata istoty je drahá a ťažko sa
napravuje, obnova často trvá oveľa dlhšie, než by bola stála pôvodná
investícia do inštrumentácie.

Celkové náklady vlastníctva dobrej inštrumentácie zahŕňajú počiatočnú
inžiniersku prácu na spoľahlivých pipeline a priebežné náklady na
monitorovanie kvality údajov; oboje sa ľahko podfinancuje, pretože ani jedno
nevytvorí vlastnú viditeľnú dlaždicu. Toto podfinancovanie je falošná
úspora: cena zistenia potichu pokazenej pipeline po mesiacoch rozhodovania
na zlých údajoch je oveľa vyššia než cena kontrol zdravia, ktoré by ju
zachytili v prvý deň.

## Antivzory a úskalia

- **Dôvera v číslo bez znalosti jeho zdrojového systému:** metrika prevzatá
  z rámca či predvoleného nastavenia dodávateľa bez toho, aby niekto
  dohľadal, odkiaľ údaje skutočne pochádzajú.
- **Vlastné hlásenie toho, čo by systém pozoroval priamo:** vnáša zbytočný
  šum a skreslenie do údajov, ktoré mohli byť objektívne.
- **Žiadne automatické kontroly kvality údajov na pipeline metrík:** potichu
  pokazená pipeline môže mesiace nepozorovane zobrazovať nesprávne čísla.
- **Dokumentovanie iba definície, nie spôsobu zberu:** dva tímy s rovnakým
  názvom metriky stále môžu počítať neporovnateľné čísla.
- **Dashboard, ktorý zobrazuje „0“ alebo zastarané údaje ako aktuálne bez
  náznaku zlyhania zdroja:** horší než viditeľná správa „údaje nie sú k
  dispozícii“.
- **Nedofinancované regióny či tímy, ktoré pre záťaž ručného zadávania
  systematicky podhlasujú:** medzera v kvalite údajov, ktorá koreluje práve s
  oblasťami, ktoré potrebujú najviac pozornosti.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Nikto nedokáže spoľahlivo dohľadať metriku k jej
  zdrojovému systému; pipeline nemajú kontroly zdravia a zlyhania ostávajú
  nepovšimnuté.
- **Úroveň 2, Rozvoj:** Niektoré metriky majú zdokumentované zdroje, ale
  spôsoby zberu sú nekonzistentné a kontroly kvality nanajvýš náhodné.
- **Úroveň 3, Štandardizácia:** Každá riadená metrika dokumentuje zdrojový
  systém a spôsob zberu; automatizované pipeline majú prednosť pred vlastným
  hlásením všade, kde sa udalosť dá priamo pozorovať.
- **Úroveň 4, Riadenie:** Automatické kontroly kvality údajov monitorujú
  každú závažnú pipeline, upozorňujú na anomálie a rodokmeň údajov je
  zdokumentovaný a auditovateľný.
- **Úroveň 5, Orchestrácia:** Organizácia berie kvalitu údajov ako
  plnohodnotnú inžiniersku disciplínu s vlastným monitorovaním a reakciou na
  incidenty a vie na požiadanie preukázať úplný pôvod akejkoľvek zverejnenej
  metriky.

## Námety na diskusiu

1. Vedeli by sme teraz, naživo na tejto porade, dohľadať naše tri hlavné metriky k presnému zdrojovému systému?
2. Ktoré z našich súčasných metrík sa spoliehajú na vlastné hlásenie pri niečom, čo by systém meral priamo?
3. Majú niektoré naše pipeline metrík dnes automatické kontroly zdravia?
4. Kedy sme naposledy objavili potichu pokazenú dátovú pipeline a ako dlho bola nesprávna?
5. Kde ručné zadávanie údajov vytvára medzeru medzi hlásenou a skutočnou realitou?

## Hlavné poznatky

- Uprednostňujte **automatizovanú inštrumentáciu** pred vlastným hlásením
  všade, kde systém dokáže udalosť priamo pozorovať; vlastné hlásenie
  vyhraďte na skutočne subjektívnu skúsenosť.
- Každá metrika potrebuje zdokumentovaný **zdrojový systém a spôsob zberu**,
  nie len definíciu.
- Kvalita údajov sa **kazí potichu**; automatické kontroly zabudujte priamo
  do pipeline namiesto objavovania porúch náhodou.
- Inštrumentujte **pri udalosti**, nie za prekladom, aby ste minimalizovali
  posun medzi tým, čo sa stalo, a tým, čo ukazuje dashboard.
- Cena potichu pokazenej pipeline, mesiace rozhodnutí na zlých údajoch,
  ďaleko presahuje cenu kontrol zdravia, ktoré by ju zachytili.

## Odkazy a ďalšie čítanie

- *Observability Engineering*, by Charity Majors, Liz Fong-Jones, and George
  Miranda (zásady návrhu inštrumentácie a telemetrie).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (prístup k inštrumentácii za metrikami DORA).
- *Data Quality: The Accuracy Dimension*, by Jack E. Olson (pojmy kvality
  údajov použiteľné na pipeline metrík).
- *How to Measure Anything*, by Douglas W. Hubbard (metódy merania veličín,
  ktoré sa zdajú ťažko priamo pozorovateľné).
