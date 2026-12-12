# 9.1 Slovník pojmov

Definície pojmov a skratiek používaných v knihe. Každé heslo menuje tému, v
ktorej sa pojem zavádza do hĺbky.

**Bus factor.** Počet ľudí, ktorí by sa museli stať nedostupnými, kým sa systém alebo znalosť stane neudržiavateľnou. Bus factor jedna je vážne riziko. Pozri tému 3.5.

**CVSS (Common Vulnerability Scoring System).** Štandardizovaná škála na hodnotenie závažnosti bezpečnostnej zraniteľnosti. Pozri tému 6.4.

**Cycle time.** Vnútorný rozpad lead time na fázy: programovanie, revízia, testovanie a nasadenie. Pozri tému 2.6.

**Cyklomatická zložitosť** (cyclomatic complexity). Počet nezávislých ciest v toku riadenia úseku kódu, ktorý v roku 1976 zaviedol Thomas J. McCabe. Pozri tému 4.1.

**Čas toku** (flow time). Celkový uplynutý čas od vstupu položky toku do hodnotového toku po jej dodanie, ktorý pokrýva celý hodnotový tok, nie len inžinierstvo. Pozri tému 2.4.

**DevEx (skúsenosť vývojárov).** Širšie príbuzné zarámovanie k SPACE, usporiadané okolo slučiek spätnej väzby, kognitívnej záťaže a stavu flow. Pozri tému 3.7.

**Efektivita toku** (flow efficiency). Pomer času aktívnej práce k celkovému uplynutému času pri práci prechádzajúcej pipeline dodávania. Pozri tému 2.5.

**FinOps.** Disciplína, ktorá prináša finančnú zodpovednosť do premenlivých výdavkov na cloudovú infraštruktúru. Pozri tému 5.4.

**Flow Framework.** Manažérsky model vytvorený Mikom Kerstenom, ktorý berie dodávanie softvéru ako hodnotový tok a meria ho štyrmi typmi položiek toku a piatimi metrikami toku. Pozri tému 2.1.

**Frekvencia nasadzovania** (deployment frequency). Ako často tím úspešne vydáva do produkcie. Jedna zo štyroch metrík DORA. Pozri tému 2.10.

**Goodhartov zákon** (Goodhart's law). Zásada, že keď sa z merania stane cieľ, prestane byť dobrým meraním. Hlavná riadiaca myšlienka tejto knihy. Pozri tému 1.2.

**Hodnotový tok** (value stream). Celková postupnosť činností, ktorá mení myšlienku na hodnotu, ktorú dostane zákazník, jednotka merania vo Flow Framework. Pozri tému 2.1.

**Horúce miesto** (hotspot). Súbor či modul, ktorý sa často mení (vysoký obrat kódu) a zároveň je veľmi zložitý, identifikovaný analýzou horúcich miest. Pozri tému 4.3.

**Jednotková ekonomika** (unit economics). Náklady vyjadrené na zmysluplnú jednotku dodanej hodnoty (na zákazníka, na transakciu) namiesto nepriehľadného úhrnu. Pozri tému 5.4.

**Kumulovaná výťažnosť** (rolled throughput yield). Súčin percent úplných a presných všetkých fáz hodnotového toku, ktorý ukazuje, ako sa prepracovanie násobí vo viacfázovej pipeline. Pozri tému 2.8.

**Lead time zmien** (lead time for changes). Čas od prvého commitu zmeny kódu po jej úspešné nasadenie do produkcie. Jedna zo štyroch metrík DORA. Pozri tému 2.10.

**Littleov zákon** (Little's law). Dôkaz, že priemerný počet položiek v stabilnom rade sa rovná priemernej intenzite príchodov vynásobenej priemerným časom, ktorý položka strávi v systéme. Pri dodávaní sa rozpracovaná práca rovná intenzite príchodov krát cycle time. Pozri tému 2.7.

**Márnivá metrika** (vanity metric). Metrika, ktorá spoľahlivo rastie, vyzerá pôsobivo a nemení žiadne rozhodnutie. Pozri tému 1.1.

**Metrika aktivity** (activity metric). Počet inžinierskeho pohybu (commity, pull requesty, riadky kódu), ktorý meria objem, nie hodnotu. Pozri tému 3.4.

**Metrika vodiacej hviezdy** (north-star metric). Jediná miera, ktorá najlepšie vystihuje hlavnú hodnotu, ktorú organizácia dodáva, a stojí na vrchole stromu metrík. Pozri tému 1.3.

**Metriky DORA** (DORA metrics). Štyri metriky programu DevOps Research and Assessment: frekvencia nasadzovania, lead time zmien, miera neúspešných zmien a čas obnovy po neúspešnom nasadení. Pozri tému 2.10.

**Miera neúspešných zmien** (change failure rate). Percento nasadení, ktoré spôsobia produkčné zlyhanie vyžadujúce nápravu. Jedna zo štyroch metrík DORA. Pozri tému 2.10.

**MTTA (stredný čas do potvrdenia).** Čas od upozornenia na incident po prevzatie zodpovednosti za reakciu. Pozri tému 6.2.

**MTTD (stredný čas do odhalenia).** Čas od skutočného vzniku incidentu po okamih, keď si ho niekto všimne. Pozri tému 6.2.

**MTTR (stredný čas do obnovy či vyriešenia).** Čas do úplnej obnovy služby po zlyhaní. Používa sa pri zlyhaniach spôsobených nasadením (téma 2.10) aj pri incidentoch všeobecne (téma 6.2).

**Mutačné testovanie** (mutation testing). Technika, ktorá do kódu zámerne vnáša malé umelé chyby, aby sa overilo, či ich testovacia sada skutočne zachytí, ako doplnok pokrytia. Pozri tému 4.2.

**Ochranná metrika** (guardrail metric). Párová protimetrika, ktorá sa nesmie zhoršiť, kým sa stimulovaná metrika zlepšuje, navrhnutá na zachytenie obchádzania. Pozri tému 1.2.

**Percento úplných a presných** (%C/A). Percento jednotiek, ktoré nadväzujúci tím dokáže spracovať bez prepracovania, z klasického mapovania hodnotového toku v Lean. Pozri tému 2.8.

**Položka toku** (flow item). Jednotka práce vo Flow Framework: funkcia, chyba, riziko alebo dlh, klasifikovaná pri prijatí. Pozri tému 2.2.

**Procesný čas** (process time, PT). Skutočný čas priamej práce na jedinej jednotke, odlíšený od času čakania, z klasického mapovania hodnotového toku v Lean. Pozri tému 2.8.

**Rámec SPACE** (SPACE framework). Päťrozmerný rámec produktivity vývojárov: spokojnosť a pohoda, výkon, aktivita, komunikácia a spolupráca, efektivita a flow. Pozri tému 3.1.

**Regulačný diagram** (control chart). Graf zobrazujúci bežný rozsah kolísania metriky v čase, ktorý slúži na odlíšenie skutočného posunu od obyčajného šumu. Pozri tému 1.6.

**ROI (návratnosť investície).** Finančný výnos iniciatívy v pomere k jej nákladom, tu zostavený zo zdokumentovaných dôkazov o nákladoch a výsledkoch, nie z predpokladov. Pozri tému 5.5.

**Rozdelenie toku** (flow distribution). Podiel dokončených položiek toku patriacich k jednotlivým typom položiek v danom období. Pozri tému 2.3.

**Rozpočet chýb** (error budget). Povolený schodok medzi cieľom úrovne služby a 100 % spoľahlivosťou, s ktorým sa zaobchádza ako s míňateľným zdrojom. Pozri tému 6.1.

**Rozpracovaná práca** (work in process, WIP). Počet položiek, na ktorých sa v jednom okamihu v tíme či systéme aktívne pracuje. Pozri tému 2.5.

**Rýchlosť toku** (flow velocity). Počet položiek toku dokončených za dané obdobie, miera priepustnosti vo Flow Framework. Pozri tému 2.3.

**SLI (ukazovateľ úrovne služby).** Priamo meraný signál zdravia služby, napríklad latencia či miera chybovosti. Pozri tému 6.1.

**SLO (cieľ úrovne služby).** Cieľový rozsah ukazovateľa úrovne služby. Pozri tému 6.1.

**SRE (inžinierstvo spoľahlivosti).** Disciplína, ktorej priekopníkom bol Google a ktorá na prevádzku a spoľahlivosť uplatňuje prístupy softvérového inžinierstva. Pozri tému 6.1.

**Strom metrík** (metric tree). Štruktúra spájajúca výsledkovú metriku najvyššej úrovne cez jej hybné sily až po prevádzkové metriky, ktoré vlastnia jednotlivé tímy. Pozri tému 1.3.

**Takt time.** Najdlhší prijateľný čas na dokončenie jednotky práce, aby sa presne pokryl dopyt zákazníkov, z klasického mapovania hodnotového toku v Lean. Pozri tému 2.8.

**TCO (celkové náklady vlastníctva).** Úplné náklady iniciatívy či systému počas celej životnosti vrátane priebežnej údržby a infraštruktúry, nie len počiatočné náklady. Pozri tému 5.5.

**Technický dlh** (technical debt). Nahromadené náklady minulých skratiek v kóde, metafora zvládnuteľného kompromisu, nie hanebné tajomstvo. Pozri tému 4.5.

**Telemetria výsledkov** (outcome telemetry). Priebežné inštrumentované meranie skutočných výsledkov namiesto aktivity či výstupu. Pozri tému 7.4.

**Teória hromadnej obsluhy** (queueing theory). Matematické štúdium radov čakajúcich, uplatnené na pipeline dodávania na vysvetlenie, ako rozpracovaná práca, intenzita príchodov a využitie určujú čakaciu dobu. Pozri tému 2.7.

**Uniknutá chyba** (escaped defect). Chyba, ktorá sa dostane do produkcie a zasiahne skutočného používateľa, na rozdiel od chyby zachytenej pri revízii či testovaní. Pozri tému 5.1.

**Využitie** (utilization). Podiel dostupnej kapacity zdroja, ktorý je obsadený, vypočítaný ako intenzita príchodov delená intenzitou obsluhy. Čakacia doba rastie prudko, nie postupne, keď sa využitie blíži k plnej kapacite. Pozri tému 2.7.

**Zaťaženie toku** (flow load). Celkový počet položiek toku, ktoré sú práve aktívne alebo čakajú v hodnotovom toku, názov Flow Framework pre rozpracovanú prácu. Pozri tému 2.4.
