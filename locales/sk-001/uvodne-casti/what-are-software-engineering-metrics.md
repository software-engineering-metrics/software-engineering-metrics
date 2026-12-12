# Čo sú metriky softvérového inžinierstva?

[Metriky softvérového inžinierstva](https://en.wikipedia.org/wiki/Software_metric)
sú kvantitatívne miery používané na hodnotenie, sledovanie a zlepšovanie
kvality, efektivity a vplyvu procesov, produktov a tímov vývoja softvéru.
Urobené dobre fungujú ako systémové diagnostické nástroje: odhaľujú
prevádzkové úzke hrdlá, zdôvodňujú splácanie technického dlhu a zosúlaďujú
inžiniersku činnosť s konkrétnymi obchodnými výsledkami. Urobené zle skresľujú
správanie, poškodzujú dôveru a odmeňujú presne nesprávne veci.

Táto kniha existuje, pretože väčšina tímov siahne po metrikách skôr, než sa
rozhodne, *na čo* metrika slúži. Dashboard sa zaplní všetkým, čo sa ľahko
spočíta, vedenie sa začne pýtať „je toto číslo vyššie, alebo nižšie“ a do
štvrťroka tím optimalizuje číslo namiesto výsledku, ktorý malo predstavovať.
Toto zlyhanie má meno,
[Goodhartov zákon](https://en.wikipedia.org/wiki/Goodhart%27s_law): keď sa z
merania stane cieľ, prestáva byť dobrým meraním. Každá téma v tejto knihe je
napísaná s týmto zákonom za chrbtom.

## Dva základné rámce

Odvetvie sa prevažne zhodlo na dvoch výskumne podložených rámcoch na meranie
inžinierskeho dodávania a zdravia tímu.

**[Metriky DORA](https://dora.dev/guides/dora-metrics/)** (z programu DevOps
Research and Assessment) merajú priepustnosť a stabilitu systému: frekvenciu
nasadzovania, lead time zmien, mieru neúspešných zmien a čas obnovy po
neúspešnom nasadení. Časť 2 knihy pokrýva všetky štyri vo vyhradenej
referenčnej téme popri Flow Framework, ktorý používa na širšie usporiadanie
metrík dodávania a toku, pretože DORA dobre meria mechaniku pipeline, ale
nehovorí nič o tom, aký druh hodnoty ňou prechádza.

**[Rámec SPACE](https://queue.acm.org/detail.cfm?id=3454124)**, vytvorený
výskumníkmi z Microsoftu, GitHubu a University of Victoria, vyvažuje surovú
priepustnosť skúsenosťou vývojárov v piatich rozmeroch: spokojnosť a pohoda,
výkon, aktivita, komunikácia a spolupráca a efektivita a flow. Do hĺbky ho
rozoberá časť 3.

Okrem týchto dvoch rámcov tímy sledujú lokalizované metriky zoskupené podľa
domény: metriky kódu a kvality (časť 4), produktové a obchodné metriky (časť
5) a metriky spoľahlivosti, prevádzky a bezpečnosti (časť 6). Časť 7 sa
venuje posunu, ktorý už prebieha: nástroje generatívnej AI urobili surový
výstup kódu takmer bezplatným, a preto viaceré metriky, na ktoré sa odvetvie
spoliehalo desaťročie, už neznamenajú to, čo znamenali.

## Pre koho je

Hlavným publikom sú ľudia, ktorí vyberajú, čo tím meria a prečo: vedúci
inžinierstva, staff a principal inžinieri, platformové a DevOps tímy a
programoví a produktoví manažéri, ktorí budujú dashboard či scorecard metrík
po prvý raz alebo opravujú taký, ktorý začal skresľovať správanie. Druhotným
publikom je každý inžinier, ktorý chce pochopiť, prečo jeho organizácia
sleduje to, čo sleduje, a ako sa ozvať, keď sa metrika zneužíva.

## Ako ju čítať

Začnite tu a potom si prečítajte [úvod](introduction.md) o usporiadaní knihy
alebo skočte rovno na [obsah](table-of-contents.md). Každá téma stojí sama:
najprv uvádza zásady, dáva konkrétne odporúčania, menuje, ako sa jej metrika
obchádza, a končí modelom zrelosti, otázkami na diskusiu a odkazmi. Na
používanie knihy ju netreba čítať od začiatku do konca.
