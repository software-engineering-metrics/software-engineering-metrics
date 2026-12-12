# 7.3 Riziká inflácie metrík a zrieďovania kvality

## Prehľad a motivácia

Táto téma priamo a konkrétne menuje dva režimy zlyhania, pred ktorými sa podľa
témy 7.1 musí celý rámec tejto knihy chrániť, keď sa vývoj s pomocou AI stáva
štandardnou praxou: **infláciu metrík**, čísla rastúce bez zodpovedajúcej
skutočnej hodnoty, a **zrieďovanie kvality**, postupné rozrušovanie kvality
kódu, ktoré predbieha súčasnú schopnosť odvetvia ho odhaliť existujúcimi
praktikami revízie a testovania. Nejde o nové kategórie rizika, ktoré by kniha
ešte nepomenovala, inflácia metrík je Goodhartov zákon z témy 1.2 a substitučné
obchádzanie z tej istej témy uplatnené vo veľkom a zrieďovanie kvality je
medzera účinnosti pokrytia z témy 4.2 a starosť o uniknuté chyby z témy 5.1,
obe zosilnené. Nová je rýchlosť a rozsah, v akom generatívna AI dokáže oba
režimy zlyhania vyrábať súčasne, rýchlejšie, než boli existujúce ochranné
opatrenia väčšiny organizácií navrhnuté zachytiť.

Konkrétny mechanizmus, o ktorý táto téma ide, je jemný: kód vygenerovaný AI
veľmi často vyzerá správne. Drží sa známych idiómov, používa hodnoverné názvy
premenných a pri povrchnom čítaní prejde oveľa spoľahlivejšie než naozaj
nedbalý kód od človeka, práve preto, že bol trénovaný na rozsiahlom korpuse
kódu, ktorý správne vyzeral. To sťažuje ľudskému recenzentovi zachytiť chyby od
AI spôsobom porovnávania vzorov „vyzerá to správne?“, ktorý zachytí mnoho chýb
od ľudí, pretože verzia vygenerovaná AI je v štatistickom zmysle výslovne
optimalizovaná tak, aby vyzerala správne bez ohľadu na to, či správna je.

Pre veľké tímy sa riziká tejto témy násobia s rozsahom spôsobom, ktorý by mal
znepokojovať najmä podniky a štátne organizácie: inflácia metrík v desiatkach
tímov naraz môže vytvoriť celoorganizačný falošný signál zlepšenej
produktivity, ktorého rozmotanie vyžaduje značný čas a analýzu, presne ako
ukázal príklad finančných technológií z témy 7.1. Zrieďovanie kvality, ktoré
predbieha schopnosť detekcie, je ešte vážnejšie v regulovaných,
bezpečnostne kritických či na dôvere verejnosti založených kontextoch, kde cena
neodhalenej chyby v produkcii nesie následky ďaleko nad rámec okamžitej
inžinierskej starosti.

## Kľúčové zásady

- **Inflácia metrík a zrieďovanie kvality sú zosilnené verzie rizík, ktoré
  táto kniha už pomenovala,** nie úplne nové kategórie; existujúce ochranné
  opatrenia stále platia, ale musia pracovať usilovnejšie.
- **Vlastnosť kódu od AI „vyzerá správne“ špecificky sťažuje porovnávaniu vzorov
  pri ľudskej revízii zachytiť jemné chyby.** Je to odlišné riziko než bežná
  ľudská chyba.
- **Rýchlosť tohto posunu môže predbehnúť schopnosť organizácie prispôsobiť
  ochranné opatrenia** a vytvára skutočné časovo obmedzené okno vystavenia.
- **Existujúce metriky kvality (časť 4) ostávajú cenné, ale môžu potrebovať
  prekalibrovanie,** nie nahradenie, vzhľadom na nový profil rizika.
- **Aj schopnosť detekcie potrebuje zámernú investíciu,** pretože praktiky
  revízie a testovania, ktorými sa kniha zaoberá, boli navrhnuté skôr, než toto
  konkrétne riziko v takom rozsahu existovalo.

## Odporúčania

### Prekalibrujte prahy miery neúspešných zmien a uniknutých chýb pre prácu s veľkým podielom AI

Kde tím či oblasť kódu intenzívne prijali AI asistenciu, uplatnite sledovanie
vážené závažnosťou z témy 2.10 a témy 5.1 so zvýšenou citlivosťou aspoň dovtedy,
kým organizácia nenazbiera dosť dôkazov (téma 7.2), aby vedela, či historický
vzťah medzi týmito metrikami a skutočným rizikom stále platí aj pre prácu s
pomocou AI. Toto prekalibrovanie berte ako dočasný postoj zberu dôkazov, nie
ako trvalý neskúmaný predpoklad v ktoromkoľvek smere.

### Investujte výslovne do schopnosti detekcie odolnej voči problému „vyzerá správne“

Tradičná revízia kódu, ktorá sa výrazne opiera o rozpoznávanie vzorov
recenzentom, čo vyzerá správne, je voči hodnoverne vyzerajúcemu, ale jemne
nesprávnemu kódu od AI špecificky oslabená. Zodpovedajúco viac investujte do
metód detekcie, ktoré sa neopierajú o vizuálne porovnávanie vzorov:
[mutačné testovanie](https://en.wikipedia.org/wiki/Mutation_testing) (téma 4.2), ktoré testuje skutočné správanie, nie vzhľad,
a testovanie založené na vlastnostiach či invariantoch, ktoré overuje logickú
správnosť, nie povrchnú hodnovernosť, sa práve kvôli tomuto posunu stávajú
neúmerne cennejšími.

### Infláciu metrík sledujte v celej pipeline dodávania, nie len v mieste generovania kódu

Inflácia metrík z vývoja s pomocou AI sa neobmedzuje na fázu programovania;
môže sa šíriť celým reťazcom cycle time (téma 2.6): väčší objem pull requestov
od AI môže nafúknuť metriky priepustnosti pull requestov (téma 2.9), zatiaľ čo
užitočný signál, ktorý mala metrika pôvodne zachytiť, skutočná priepustnosť
tímu, ostáva plochý či dokonca klesá, keď sa poriadne započíta bremeno revízie
a náklady na opravy. Auditujte celú sadu metrík na tento vzor šírenia, nie len
najzrejmejšie priame metriky súvisiace s AI.

### Vytvorte výslovný časovo ohraničený plán prekalibrovania namiesto trvalého postoja podozrievavosti

Zvýšená kontrola odporúčaná touto témou je primeraná počas aktívneho obdobia
zavádzania a neistoty, ale nemala by sa stať trvalou neskúmanou daňou z práce s
pomocou AI. Keď organizácia prostredníctvom meracej disciplíny z témy 7.2
nazbiera skutočné dôkazy, prahy a ochranné opatrenia upravte podľa toho, čo
dôkazy skutočne ukazujú, sprísnite tam, kde sa riziko potvrdí, uvoľnite tam,
kde sa nepotvrdí, namiesto toho, aby ste riziko úplne ignorovali alebo s každým
kusom kódu od AI zaobchádzali s trvalým nerozlišujúcim podozrením bez ohľadu na
hromadiace sa dôkazy.

### Toto riziko komunikujte transparentne, nie ako dôvod odolávať zavedeniu AI

Usmernenie tejto témy zarámujte ako riadenie rizika pre skutočne hodnotnú novú
schopnosť, nie ako argument proti vývoju s pomocou AI vo všeobecnosti.
Organizácia, ktorá tieto konkrétne pomenované riziká jasne oznámi a vybuduje
voči nim primerané ochranné opatrenia, presne ako táto kniha odporúča pre
každú inú metriku a techniku, zavedie AI asistenciu bezpečnejšie a
udržateľnejšie než tá, ktorá riziko buď ignoruje, alebo z neho robí dôvod na
paušálny odpor voči skutočne užitočnej sade nástrojov.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadne prekalibrovanie, práca s pomocou AI sa berie ako kód od ľudí | Jednoduché, bez zmeny procesu | Prehliadne konkrétny, dôkazmi naznačený zvýšený profil rizika |
| Paušálna trvalá zvýšená kontrola všetkého kódu od AI | Krátkodobo maximalizuje zníženie rizika | Neudržateľná daň zo skutočne hodnotnej schopnosti; ignoruje hromadiace sa dôkazy |
| Časovo ohraničené prekalibrovanie riadené dôkazmi | Vyvažuje riadenie rizika s udržateľným zavedením | Vyžaduje priebežnú meraciu disciplínu (téma 7.2), aby sa vedelo, kedy kontrolu uvoľniť |
| Investícia do metód detekcie odolných voči chybám „vyzerá správne“ | Priamo a trvalo rieši konkrétne nové riziko | Vyžaduje počiatočnú investíciu do infraštruktúry mutačného testovania a testovania vlastností |

Hlavným napätím je **opatrnosť verzus rýchlosť zavádzania**. Prílišná trvalá
opatrnosť premárni veľkú časť skutočnej hodnoty vývoja s pomocou AI;
nedostatočná opatrnosť riskuje infláciu metrík a zrieďovanie kvality, ktoré
táto téma menuje, potenciálne vo významnom rozsahu pred odhalením. Napätie
vyriešte časovo ohraničeným prístupom riadeným dôkazmi, ktorý táto téma
odporúča: zvýšená kontrola teraz, prekalibrovaná nadol či nahor podľa toho,
ako sa hromadia skutočné dôkazy z meracej disciplíny témy 7.2, namiesto trvalej
paušálnej politiky alebo neskúmaného predpokladu, že sa nič nezmenilo.

## Otázky na diskusiu s vaším tímom

1. **Prekalibrovali sme prahy miery neúspešných zmien či uniknutých chýb pre
   prácu s veľkým podielom AI, alebo uplatňujeme prahy spred éry AI bez
   zmeny?** Ak bez zmeny, prediskutujte, či to odráža zámerné rozhodnutie na
   základe dôkazov, alebo jednoducho absenciu pozornosti k otázke.

2. **Máme metódy detekcie, ako mutačné testovanie, ktoré sa neopierajú o
   vizuálne porovnávanie vzorov recenzentom, alebo náš revízny proces úplne
   závisí od ľudských očí posudzujúcich, či kód „vyzerá správne“?** Toto je
   konkrétna zraniteľnosť, ktorú táto téma identifikuje; poctivo voči nej
   posúďte súčasnú schopnosť detekcie.

3. **Rozšírila sa inflácia metrík z fázy programovania do našich metrík pull
   requestov či nasadzovania a všimli by sme si to dnes?** Prejdite celý
   reťazec cycle time a hľadajte tento vzor šírenia, nie len najzrejmejší bod
   vzniku.

4. **Je naša súčasná zvýšená kontrola kódu od AI, ak nejaká, založená na
   nahromadených dôkazoch, alebo ide o neskúmanú neobmedzenú predvoľbu, ktorá
   sa nikdy neprehodnotila?** Prediskutujte, aké dôkazy by sa museli nahromadiť,
   kým by ste zvážili uvoľnenie či ďalšie sprísnenie súčasných opatrení.

5. **Ako riziká tejto témy komunikujeme interne: ako dôvod na opatrnosť a
   primerané opatrenia, alebo ako nepriamy argument proti zavedeniu AI vo
   všeobecnosti?** Buďte úprimní o tom, ako tento rozhovor na tím v skutočnosti
   dopadá, pretože posolstvo prijaté ako paušálny odpor zriedka vyvolá
   primeranú, dôkazmi podloženú reakciu, ktorú táto téma odporúča.

6. **Ako by vyzeralo, keby naša organizácia až po významnom rozsahu zistila, že
   inflácia metrík a zrieďovanie kvality prebiehali súčasne a nepozorovane?**
   Tento konkrétny a trochu nepríjemný scenár sa oplatí výslovne pomenovať ako
   konkrétne zlyhanie, ktorému majú ochranné opatrenia tejto témy predchádzať.

## Pohľad podľa sektorov

**Startup.** Rýchle zavedenie pri obmedzenej kapacite revízie robí riziká tejto
témy pre malý tím obzvlášť naliehavými; problém „vyzerá správne“ sa s menším
počtom menej špecializovaných recenzentov zachytáva ťažšie. Investujte skoro
aspoň do ľahkého mutačného testovania na najkritickejších cestách kódu, hoci
komplexné pokrytie ešte nie je realizovateľné.

**Malá firma.** Formálne procesy prekalibrovania sú v tomto rozsahu
pravdepodobne zbytočné, ale jednoduché výslovné povedomie, že kód od AI si
zaslúži o niečo skeptickejšie čítanie než zvyčajne, práve preto, že býva
sebavedomo vyzerajúcejšie správny, než v skutočnosti môže byť, nestojí nič a
priamo rieši hlavnú starosť tejto témy.

**Podnik.** Inflácia metrík aj zrieďovanie kvality sa vo veľkom výrazne
násobia, pretože falošný signál či neodhalený problém kvality v desiatkach
tímov naraz má oveľa väčšie následky a oveľa ťažšie sa rozmotáva než ten istý
problém v jednom tíme. Investujte zámerne do celoorganizačného vylepšenia
schopnosti detekcie (infraštruktúra mutačného testovania, zavedenie testovania
vlastností) a do časovo ohraničenej disciplíny prekalibrovania odporúčanej
touto témou, sledovanej centrálne.

**Štát.** Následky neodhaleného zrieďovania kvality sú obzvlášť vážne v
regulovaných, bezpečnostne kritických a na dôvere verejnosti založených
kontextoch bežných v štátnych systémoch. Na zmeny s pomocou AI v cestách kódu s
vážnymi následkami uplatnite zvýšenú kontrolu riadenú dôkazmi (obdobne tu platí
logika váženia vystavenia a zneužiteľnosti z témy 6.4) a buďte pripravení
preukázať audítorovi či dozornému orgánu, aká presne schopnosť detekcie proti
tomuto konkrétnemu riziku existuje.

## Príklady

**Podnik.** Inžiniersky tím spracovania poistných udalostí poisťovne široko
prijal AI asistenciu pri kóde a o šesť mesiacov zaznamenal postupný, ale
merateľný nárast uniknutých chýb konkrétne v zložitej podmienkovej logike, teda
v druhu kódu, kde nástroje AI najľahšie vygenerujú hodnoverné, ale jemne
nesprávne ošetrenie okrajových prípadov a recenzent ho len prehliadnutím
zachytí najťažšie. Vyšetrovanie potvrdilo vzor „vyzerá správne“, ktorý táto
téma opisuje: chybný kód dôsledne používal idiomatické, známo vyzerajúce vzory,
ktoré prešli revíziou bez toho, aby vyvolali takú kontrolu, akú by mohol
vyvolať zjavne nezvyčajný či neohrabaný kus kódu od človeka. Reakcia tímu
zacielila mutačné testovanie konkrétne na zložitú podmienkovú logiku v celej
firme, metódu detekcie odolnú voči problému povrchnej hodnovernosti, a za dva
štvrťroky nameral výrazné zníženie tejto konkrétnej kategórie chýb.

**Štát.** Daňový úrad pilotujúci vývoj s pomocou AI pri časti údržby
výpočtového jadra zabudoval od začiatku časovo ohraničenú disciplínu
prekalibrovania odporúčanú touto témou a stanovil výslovné šesťmesačné obdobie
zberu dôkazov so zvýšenými požiadavkami revízie pre zmeny výpočtovej logiky s
pomocou AI. Zozbierané dôkazy neukázali štatisticky zmysluplný rozdiel v miere
chýb pri dobre vymedzených úzkych zmenách, ale potvrdili zvýšené riziko pri
širších, architektonicky významnejších zmenách s pomocou AI. Výsledná politika
agentúry uvoľnila zvýšenú kontrolu pre kategóriu úzkych zmien a zároveň ju pre
architektonicky významné zmeny zachovala, ba posilnila, primeraný výsledok
riadený dôkazmi, ktorý by neprinieslo ani „žiadne prekalibrovanie“, ani
„paušálna trvalá kontrola“.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zámernej ochrany pred infláciou metrík a zrieďovaním kvality je
predídenie presne tomu scenáru, ktorý ukazuje príklad poisťovne vyššie:
neodhalený postupne sa násobiaci problém kvality, ktorého objavenie a náprava
dodatočne stojí oveľa viac, než by proaktívne stála investícia do detekcie,
infraštruktúry mutačného testovania zacielenej na najrizikovejší kód.

Celkové náklady vlastníctva zahŕňajú investíciu do schopnosti detekcie
odporúčanú touto témou a priebežnú disciplínu prekalibrovania na základe dôkazov
namiesto ktoréhokoľvek extrému, trvalého podozrenia či trvalej nepozornosti. Tá
cena je skromná a časovo ohraničená v porovnaní s rizikom, že významný
rozšírený problém kvality ostane nepozorovaný práve preto, že bol z povahy
spôsobu, akým tieto nástroje generujú kód, skonštruovaný tak, aby revíznym
procesom, ktoré organizácia už mala, vyzeral správne.

## Antivzory a úskalia

- **Uplatňovanie prahov a metód detekcie spred éry AI bez zmeny:** prehliadne
  konkrétny, dôkazmi naznačený zvýšený profil rizika.
- **Úplné spoliehanie sa na ľudské porovnávanie vzorov pri revízii kódu od
  AI:** špecificky zraniteľné voči problému „vyzerá správne“, ktorý táto téma
  identifikuje.
- **Prehliadnutie šírenia inflácie metrík za miesto generovania kódu:** falošný
  signál sa môže nepozorovane rozšíriť celou pipeline dodávania.
- **Trvalá neskúmaná paušálna kontrola bez prekalibrovania na základe
  dôkazov:** neudržateľne premárni veľkú časť skutočnej hodnoty vývoja s
  pomocou AI.
- **Komunikovanie rizík tejto témy ako paušálneho odporu voči zavedeniu AI
  namiesto primeraného riadenia rizika:** podkopáva bezpečnosť aj zavedenie.
- **Žiadna investícia do schopnosti detekcie zameranej na tento nový profil
  rizika:** necháva organizáciu závislú od revíznych metód, o ktorých táto téma
  ukázala, že sú proti nemu špecificky oslabené.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Chýba povedomie o riziku inflácie metrík či
  zrieďovania kvality špecifickom pre vývoj s pomocou AI; existujúce ochranné
  opatrenia a metódy detekcie sa uplatňujú bez zmeny.
- **Úroveň 2, Rozvoj:** Existuje určité povedomie, ale prekalibrovanie je
  náhodné a investícia do detekcie zameranej na toto riziko sa neurobila.
- **Úroveň 3, Štandardizácia:** Prekalibrované prahy a metódy detekcie odolné
  voči problému „vyzerá správne“ (mutačné testovanie a testovanie vlastností)
  sa dôsledne uplatňujú na prácu s pomocou AI.
- **Úroveň 4, Riadenie:** Časovo ohraničená disciplína prekalibrovania riadená
  dôkazmi aktívne upravuje kontrolu podľa nahromadených údajov a šírenie
  inflácie metrík sa aktívne monitoruje v celej pipeline.
- **Úroveň 5, Orchestrácia:** Organizácia má zrelý, primeraný, priebežne sa
  vyvíjajúci postoj riadenia rizika k vývoju s pomocou AI, transparentne
  komunikovaný, ktorý ani nepremrhá jeho hodnotu prílišnou opatrnosťou, ani
  nevystaví organizáciu neodhalenému zrieďovaniu kvality.

## Námety na diskusiu

1. Videli sme nejaké prvé dôkazy vzoru chýb „vyzerá správne“ vo vlastnom kóde s pomocou AI?
2. Ktorá metóda detekcie by u nás najpriamejšie riešila konkrétne riziko tejto témy?
3. Rozšírila sa inflácia metrík z AI asistencie do niektorej našej nadväzujúcej metriky pipeline?
4. Je naša súčasná kontrola kódu od AI založená na dôkazoch, alebo ide o neskúmanú predvoľbu?
5. Ako usmernenie tejto témy náš tím v skutočnosti prijíma: ako riadenie rizika, alebo ako odpor voči zavedeniu AI?

## Hlavné poznatky

- Inflácia metrík a zrieďovanie kvality sú **zosilnené verzie rizík, ktoré
  kniha už pomenovala**; vyžadujú, aby existujúce ochranné opatrenia pracovali
  usilovnejšie, nie úplne nové rámce.
- Sklon kódu od AI **„vyzerať správne“** špecificky oslabuje tradičnú ľudskú
  revíziu založenú na porovnávaní vzorov.
- Investujte do **metód detekcie odolných voči povrchnej hodnovernosti**, najmä
  mutačného testovania a testovania vlastností.
- Uplatnite **časovo ohraničené prekalibrovanie riadené dôkazmi**, nie trvalé
  paušálne podozrenie ani trvalú neskúmanú dôveru.
- **Toto riziko komunikujte ako primerané riadenie rizika**, nie ako argument
  proti zavedeniu AI, na podporu bezpečnosti aj udržateľného používania.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (disciplína párovania rýchlosti a stability, ktorú
  táto téma uplatňuje na novú kategóriu rizika).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of
  Mutation Testing," *IEEE Transactions on Software Engineering* (2011): metóda
  detekcie, ktorá sa podľa tejto témy stáva neúmerne cennou.
- Výskum GitHub o párovom programovaní s AI a produktivite vývojárov
  (odvetvové údaje o výsledkoch a rizikách vývoja s pomocou AI).
- *The Tyranny of Metrics*, by Jerry Z. Muller (fixácia na metriky a riziko
  obchádzania, priamo relevantné pre starosť o infláciu metrík, ktorú táto
  téma menuje).
