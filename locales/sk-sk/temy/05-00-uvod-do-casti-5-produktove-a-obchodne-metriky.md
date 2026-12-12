# 5.0 Úvod do časti 5: Produktové a obchodné metriky

Prvé štyri časti tejto knihy merajú vnútorný svet inžinierstva: dodávanie,
skúsenosť vývojárov a kvalitu kódu. Táto časť prekračuje tú hranicu a kladie
otázku, ktorej v konečnom dôsledku slúži každá inžinierska metrika, priamo či
cez niekoľko krokov: pomohla táto práca naozaj podniku a ľuďom, ktorí používajú
to, čo vytvára. Téma 1.3 na začiatku knihy zaviedla zásadu výsledkov pred
výstupmi ako riadiacu; v tejto časti sa táto zásada stretáva so svojou
najtvrdšou skúškou, pretože produktové a obchodné výsledky sú najďalej od
priamej kontroly ktoréhokoľvek jedného inžiniera a najťažšie sa čisto
pripisujú inžinierskemu úsiliu.

Práve táto ťažkosť je dôvodom, prečo je táto časť dôležitá. Organizácia, ktorá
nikdy neprepojí metriky dodávania a kvality s produktovými a obchodnými
výsledkami, riskuje, že bude krásne optimalizovať nesprávnu vec: rýchlo dodávať
s výborným pokrytím testmi funkciu, ktorú nikto nepoužíva, alebo udržiavať
bezchybnú kvalitu kódu v systéme, ktorého hlavná hodnota pre zákazníkov
potichu prestala mať význam. Päť tém tejto časti, uniknuté chyby, prijatie
funkcií, zákaznícke a obchodné výsledky, jednotková ekonomika a návratnosť
investícií, dáva vedeniu inžinierstva slovník pre toto prepojenie a vedeniu
podniku spôsob, ako posudzovať inžinierske investície v pojmoch, na ktorých im
skutočne záleží.

Pre veľké tímy je táto časť často miestom, kde sa získa alebo stratí
dôveryhodnosť celého programu metrík u vrcholových zainteresovaných. Vedenie
podniku schvaľujúce viacmiliónové investície do platformy a štátne dozorné
orgány schvaľujúce verejné technologické rozpočty potrebujú odpovede
formulované v obchodných či občianskych výsledkoch, nie vo frekvencii
nasadzovania či pokrytí testmi, nech sa tieto vnútorné metriky riadia
akokoľvek dobre. V tejto časti sa ostatné starostlivo strážené metriky knihy
konečne spájajú s týmto vonkajším rozhovorom o výsledkoch.

## Témy v tejto časti

- **5.1 Miera uniknutých chýb a kvalitové úniky:** Metrika kvality, ktorá
  najpriamejšie odráža skúsenosť zákazníkov, na rozdiel od vnútorných metrík
  kvality z časti 4.
- **5.2 Metriky prijatia a používania funkcií:** Či sa to, čo inžinierstvo
  postavilo, naozaj používa, a konkrétne spôsoby, ako sa údaje o prijatí
  nesprávne vykladajú.
- **5.3 Metriky zákazníckych a obchodných výsledkov:** Prepojenie
  inžinierskej práce s výsledkami, na ktorých podniku či verejnej misii
  skutočne záleží.
- **5.4 Náklady a jednotková ekonomika inžinierstva:** Vyjadrenie
  inžinierskych nákladov v pojmoch, ktoré finančný zainteresovaný vie priamo
  použiť.
- **5.5 Návratnosť investícií do inžinierskych iniciatív:** Vybudovanie
  obhájiteľného a poctivého ROI prípadu pre veľkú inžiniersku investíciu a
  rovnaká poctivosť, keď prípad neobstojí.

## Ako tieto témy súvisia

Téma 5.1 začína najbližšie domovu, kvalitou, akú zákazníci priamo zažívajú, a
je prirodzeným mostom od vnútorných metrík kvality časti 4. Téma 5.2 kladie
ďalšiu otázku po vyriešení kvality: používa vôbec niekto to, čo sa postavilo.
Téma 5.3 rozširuje záber na celé spektrum zákazníckych a obchodných výsledkov,
na ktorých organizácii záleží, pričom používanie je len jedným z viacerých
signálov. Témy 5.4 a 5.5 potom celú časť otáčajú k financiám: vyjadrujú
inžinierske náklady a návratnosť v pojmoch priamo prepojených s rozpočtom a
investičnými rozhodnutiami a uzatvárajú okruh, ktorý časť otvorila otázkou, či
inžinierske úsilie naozaj pomohlo.

Témy tejto časti sa obzvlášť opierajú o štatistickú gramotnosť z témy 1.6,
pretože obchodné a produktové výsledky sú často zašumené, ovplyvnené trhovými
podmienkami a pomaly sa potvrdzujú, presne v podmienkach, keď chyby, pred
ktorými téma 1.6 varuje, najpravdepodobnejšie vyprodukujú sebavedomý a
nesprávny záver. Čítajte túto časť spolu s časťou 7, kde posun k generatívnej AI
zvyšuje stávky na správne meranie výsledkov práve preto, že objem výstupu, ako
témy tejto časti vo všeobecnosti tvrdia, nikdy nebol tým správnym cieľom
optimalizácie.
