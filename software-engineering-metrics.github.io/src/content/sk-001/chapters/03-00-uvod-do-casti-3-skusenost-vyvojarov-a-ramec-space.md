# 3.0 Úvod do časti 3: Skúsenosť vývojárov a rámec SPACE

Časť 2 merala dodávanie zvonka: ako rýchlo a bezpečne sa kód presúva
pipeline. Táto časť meria skúsenosť ľudí, ktorí ten kód vytvárajú, a existuje
preto, že samotný súbor metrík dodávania môže vyzerať vynikajúco, kým sa
ľudia za ním vyhorievajú, topia sa v prerušeniach alebo sa potichu
odpútavajú. Organizácia, ktorá sleduje len metriky DORA, ich môže rok či dva
zlepšovať tvrdším stláčaním tímu, až kým fluktuácia, prepad kvality alebo
vyhorenie zisk naraz nezmažú. Táto časť je protiváhou.

Jej ústredným prvkom je [rámec SPACE](https://queue.acm.org/detail.cfm?id=3454124),
ktorý vyvinuli výskumníci z Microsoftu, GitHubu a University of Victoria
výslovne ako korekciu odborového zvyku merať produktivitu vývojárov jediným a
ľahko obchádzateľným zástupným ukazovateľom ako sú riadky kódu či počet
commitov. SPACE pokrýva päť rozmerov: spokojnosť a pohodu, výkon, aktivitu,
komunikáciu a spoluprácu a efektivitu a tok. Ústredná disciplína rámca, a
dôvod, prečo ho táto časť berie s rovnakou prísnosťou, akú časť 2 uplatňuje
na vlastné metriky toku, je, že žiadny rozmer sám nie je dôveryhodný; hodnota
pochádza práve z toho, že všetkých päť sa drží na očiach spolu, aby tím
nemohol dobre vyzerať na jednej osi tým, že potichu poškodzuje druhú.

Pre veľké tímy metriky skúsenosti vývojárov odpovedajú na otázku, na ktorú
DORA nevie: je tento výkon dodávania udržateľný a udrží si organizácia ľudí,
ktorí ho vytvárajú. Podniky, ktoré túto časť ignorujú, zvyčajne cenu objavia
cez údaje o fluktuácii a výstupné pohovory, dávno po spôsobenej škode;
štátne organizácie, často pôsobiace v platových obmedzeniach verejného
sektora, ktoré im bránia súťažiť len odmeňovaním, majú obzvlášť silné
dôvody brať skúsenosť vývojárov ako plnohodnotnú a aktívne riadenú záležitosť
a nie ako dodatočnú myšlienku.

## Témy v tejto časti

- **3.1 Rámec SPACE:** Päť rozmerov spolu, prečo žiadny sám nie je
  dôveryhodný a ako z nich zostaviť skutočne vyvážený súbor metrík.
- **3.2 Metriky spokojnosti a pohody:** Meranie naplnenia, frustrácie a
  rizika vyhorenia, rozmeru, ktorý žiadna systémová telemetria nemôže
  pozorovať priamo.
- **3.3 Metriky výkonu a zástupné ukazovatele výsledkov:** Rozmer
  najľahšie zameniteľný s aktivitou a ako namiesto toho merať skutočný
  príspevok k výsledkom.
- **3.4 Metriky aktivity a ich limity:** Počty commitov, riadky kódu a prečo
  je to najnebezpečnejší rozmer na preváženie.
- **3.5 Metriky komunikácie a spolupráce:** Ako informácie skutočne prúdia
  medzi ľuďmi a tímami a ako vyzerá zdravý vzor.
- **3.6 Efektivita a tok: hlboká práca a prerušenia:** Ochrana neprerušovaného
  času, ktorý skutočná inžinierska práca vyžaduje, a meranie trenia, ktoré ho
  rozrušuje.
- **3.7 Prieskumy skúsenosti vývojárov a metriky DevEx:** Ako viesť prieskum,
  ktorý dáva dôveryhodný signál namiesto súťaže obľúbenosti, a ako ho spojiť
  s objektívnymi údajmi.

## Ako tieto témy súvisia

Téma 3.1 predstavuje všetkých päť rozmerov SPACE spolu a témy 3.2 až 3.6
potom berú každý rozmer v skutočnej hĺbke, v poradí, v akom ich predstavujú
autori SPACE. Téma 3.7 uzatvára časť praktickou mechanikou návrhu
prieskumov, pretože spokojnosť, výkon aj spolupráca sa čiastočne opierajú o
údaje z vlastného hlásenia (rozlíšenie inštrumentácia verzus vlastné hlásenie
z témy 1.5 je v celej tejto časti priamo relevantné) a zle navrhnutý prieskum
podkopáva každú z predchádzajúcich tém.

Ústredná disciplína tejto časti, rovnováha naprieč rozmermi namiesto sily v
jednom, je v knihe najjasnejším spracovaným príkladom zásady výsledkov pred
výstupmi z témy 1.3 uplatnenej na ľudí a nie na pipeline dodávania. Aktivita
(téma 3.4) je rozmer SPACE najpodobnejší čisto výstupnej metrike a táto časť ho
tak aj berie: užitočný ako jeden vstup z piatich, nebezpečný ako samostatný
signál. Čítaná spolu s časťou 2 táto časť dopĺňa obraz, ktorý samotná DORA
nedokáže poskytnúť: nielen či sa softvér dodáva rýchlo a bezpečne, ale či
ľudia, ktorí ho dodávajú, toto tempo udržia.
