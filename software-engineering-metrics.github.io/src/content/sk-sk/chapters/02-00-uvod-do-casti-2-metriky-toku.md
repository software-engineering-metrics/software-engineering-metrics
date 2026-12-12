# 2.0 Úvod do časti 2: Metriky toku

Ak je časť 1 filozofiou merania, v časti 2 sa táto filozofia stretáva so
samotným dodávaním: s metrikami, ktoré opisujú nielen to, ako rýchlo a ako
bezpečne tím presúva kód od nápadu k bežiacemu systému, ale aj aký druh
hodnoty vôbec touto pipeline preteká. Táto časť je usporiadaná okolo
**Flow Framework**, modelu, ktorý vytvoril Mik Kersten v knihe *Project to
Product* z roku 2018 a ktorý chápe dodávanie softvéru ako hodnotový tok a
dáva tomuto toku spoločný slovník: štyri typy položiek toku a päť metrík
toku, ktoré spájajú inžiniersku činnosť s obchodnou stratégiou v pojmoch,
ktoré netechnický zainteresovaný naozaj vie použiť.

Voľba tohto organizujúceho rámca je zámerná. Metriky DORA, frekvencia
nasadzovania, lead time, miera neúspešných zmien a čas zotavenia, sú skutočne
overené výskumom a patria medzi najlepšie doložené rámce dodávania, no merajú
mechaniku pipeline, nie to, čo ňou preteká. Tím môže vykazovať vynikajúce
čísla DORA, kým sa jeho skutočne dodávaná hodnota potichu posunula k
prerábkam alebo preč od práce na dlhu a rizikách, ktorá chráni budúcnosť
systému. Táto časť preberá DORA v plnom rozsahu, ale ako jednu súhrnnú
referenčnú tému na konci (téma 2.10), pretože naliehavejšou a častejšie
chýbajúcou otázkou vo väčšine organizácií nie je „aká rýchla je naša
pipeline“, ale „čo naša pipeline vlastne dodáva“. Každá téma v tejto časti
naďalej dodržiava disciplínu zavedenú v časti 1: pomenovať metriku, pomenovať,
ako sa obchádza, a spárovať ju s ochrannou metrikou, ktorá toto obchádzanie
zachytí.

Pre veľké tímy umožňujú metriky toku porovnávať tímy bez straty zreteľa na
hodnotu. Platformový tím, mobilný tím a dátový tím nemusia mať v každodennej
práci takmer nič spoločné, ale rýchlosť toku a rozdelenie toku, počítané
dôsledne, umožňujú vedeniu položiť férovú otázku naprieč všetkými tromi:
dodáva tento tím ten druh hodnoty, ktorý si jeho súčasná fáza vyžaduje.
Podniky a štátne organizácie sa na metriky z tejto časti spoliehajú pri
zdôvodňovaní investícií do platforiem, pri porovnávaní návratnosti
súperiacich modernizačných snáh a pri preukazovaní s dôkazmi namiesto
anekdot, že inžinierska kapacita je rozdelená tak, ako si vedenie myslí.

## Témy v tejto časti

- **2.1 Rámec Flow Framework:** Pôvod rámca, jeho model hodnotového toku a
  prečo ho táto kniha používa namiesto samotnej DORA na usporiadanie metrík
  dodávania a toku.
- **2.2 Položky toku: funkcie, chyby, riziká a dlh:** Štvortypová taxonómia
  rámca, jeho rozdelenie kapacity s nulovým súčtom a ako sa dá klasifikácia
  obísť, ak sa priraďuje spätne.
- **2.3 Rýchlosť toku a rozdelenie toku:** Koľko sa dodalo a aký druh
  hodnoty to bol, vždy čítané spolu.
- **2.4 Čas toku a zaťaženie toku:** Ako Littlov zákon dokazuje, že preťažený
  hodnotový tok sa matematicky, nie len pravdepodobne, spomaľuje.
- **2.5 Efektivita toku a rozpracovaná práca:** Prečo zaneprázdnený neznamená
  rýchly a ako obmedzenie rozpracovanej práce paradoxne zlepšuje
  priepustnosť.
- **2.6 Cycle time a jeho zložky:** Rozloženie inžinierskeho času zmeny na
  jednotlivé etapy, aby tím presne vedel, kam čas skutočne ide.
- **2.7 Teória radov:** Matematika pod zaťažením toku, časom toku, cycle time
  a rozpracovanou prácou a prečo čas čakania na spoločný zdroj prudko rastie,
  keď sa vyťaženie blíži k hranici.
- **2.8 Metriky hodnotového toku podľa Lean:** Klasická sada nástrojov Lean,
  lead time, procesný čas, cycle time, percento úplnosti a presnosti a takt
  time, z ktorej vychádzajú softvérovo špecifické metriky tejto časti, a ako
  preklenúť oba slovníky.
- **2.9 Metriky pull requestov a revízie kódu:** Metriky, ktoré žijú vnútri
  jednej etapy pipeline dodávania, a ako pri neopatrnom použití skresľujú
  kvalitu revízie.
- **2.10 Rámec metrík DORA:** Štyri metriky DORA v plnom rozsahu, zámerne na
  konci, pretože merajú pipeline, nie hodnotu, ktorá ňou preteká.

## Ako tieto témy súvisia

Téma 2.1 predstavuje Flow Framework ako celok; téma 2.2 dáva jeho taxonómiu
položiek toku a témy 2.3 a 2.4 spolu pokrývajú jeho päť metrík toku,
rýchlosť s rozdelením a potom čas so zaťažením, pričom zaťaženie a čas sú
priamo previazané s Littlovým zákonom. Témy 2.5 až 2.7 sa približujú k
mechanike pod časom toku a cycle time: efektivita toku a rozpracovaná práca
vysvetľujú, prečo sú inžinierske etapy často pomalšie, než vyzerajú, cycle
time rozkladá túto inžiniersku časť na etapy a teória radov formalizuje v
dokázateľných matematických pojmoch, prečo sú tvrdenia predchádzajúcich tém
o zaťažení, čase čakania a vyťažení pravdivé. Téma 2.8 ustupuje o krok a
sleduje toto všetko k jeho pôvodu v klasickom mapovaní hodnotového toku
Lean, spoločnom slovníku, z ktorého softvérovo špecifické metriky tejto časti
zovšeobecňujú. Téma 2.9 pokrýva jedinú etapu pipeline, ktorú väčšina tímov
dokáže zlepšiť najrýchlejšie. Téma 2.10 uzatvára časť metrikami DORA v plnom
rozsahu, predstavenými ako dobre doložená, ale užšia referenčná vrstva, keď
už je na očiach širší, obchodne orientovaný obraz z predchádzajúcich tém.

Disciplína ochranných metrík v tejto časti priamo nadväzuje na tému 1.2:
rýchlosť toku sa nikdy neuvádza bez rozdelenia toku vedľa seba a metriky
rýchlosti DORA ostávajú spárované s metrikami stability, aby tím nemohol
zlepšiť číslo rýchlosti tým, že potichu dodáva rizikovejší kód alebo užšiu
zmes hodnoty. Toto párovanie nie je náhodné v žiadnom z rámcov; je to ich
ústredný poznatok a metriky spoľahlivosti z časti 6 rozširujú tú istú
stabilitnú polovicu párovania na produkčnú prevádzku, keď už je kód dodaný.
