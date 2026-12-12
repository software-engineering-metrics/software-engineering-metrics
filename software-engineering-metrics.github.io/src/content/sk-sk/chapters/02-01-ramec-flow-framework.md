# 2.1 Rámec Flow Framework

## Prehľad a motivácia

**Flow Framework** je manažérsky a štrukturálny model, ktorý vytvoril Mik
Kersten a zverejnil v knihe *Project to Product* z roku 2018. Existuje, aby
odpovedal na otázku, na ktorú čisté metriky pipeline nedokážu: nielen ako
rýchlo a bezpečne sa kód presúva od commitu do produkcie, ale aký druh
hodnoty vôbec pipeline preteká a či táto zmes zodpovedá skutočnej stratégii
firmy. Rámec chápe dodávanie softvéru ako
**[hodnotový tok](https://en.wikipedia.org/wiki/Value_stream)**, teda
súvislý sled činností, ktorý mení nápad na hodnotu, ktorú dostane zákazník,
a priamo si požičiava z tradície mapovania hodnotového toku v štíhlej
výrobe.

Táto kniha používa Flow Framework ako organizačnú štruktúru časti 2. Téma 2.2
predstavuje jeho štyri položky toku, témy 2.3 a 2.4 jeho päť metrík toku,
téma 2.8 sleduje tieto metriky k ich pôvodu v klasickom mapovaní hodnotového
toku Lean a téma 2.10 preberá metriky DORA ako užší, na pipeline zameraný
referenčný rámec, ktorým táto časť už nezačína. Je to zámerná voľba, nie
odmietnutie výskumu DORA. DORA meria priepustnosť a stabilitu systému so
skutočnou štatistickou prísnosťou, ale mlčí o otázke, na ktorej lídrovi
biznisu záleží najviac: z toho všetkého, čo inžinierska organizácia tento
štvrťrok dodala, koľko bolo novej hodnoty pre zákazníka a koľko potichu
spotrebovali opravy chýb, riadenie rizík či splácanie dlhu. Flow Framework
existuje práve na to, aby túto zmes zviditeľnil.

Pre veľké tímy toto rozlíšenie nie je akademické. Platformová organizácia s
desiatkami hodnotových tokov môže mať vynikajúce čísla DORA, rýchle, časté a
stabilné nasadenia, kým sa jej skutočný produktový výstup potichu posunul
takmer k čistej údržbe, čo je vzor neviditeľný pre dashboard, ktorý meria
len mechaniku pipeline. Podniky a štátne organizácie, ktoré musia
zdôvodňovať inžinierske investície zainteresovaným stranám, čo uvažujú v
obchodných a nie v pipeline pojmoch, potrebujú slovník, ktorý prepája
dodávanie so strategickým zámerom. Presne to tento rámec poskytuje.

## Kľúčové zásady

- **Jednotkou merania je hodnotový tok, nie tím ani pipeline.** Siaha od
  potreby zákazníka či biznisu k dodanému výsledku a prechádza všetkými
  hranicami tímov, ktorými práca skutočne prechádza.
- **Položky toku zviditeľňujú „čo“, nie len „ako rýchlo“.** Štyri kategórie
  z témy 2.2, funkcie, chyby, riziká a dlh, menia implicitné rozhodnutie o
  prioritách na explicitné a merateľné.
- **Rozdelenie kapacity medzi položky toku má nulový súčet.** Kapacita
  minutá na jeden typ nie je dostupná pre ostatné; rámec tento kompromis
  zviditeľňuje namiesto ponechania v implicitnej rovine.
- **Päť metrík toku odpovedá na obchodné, nie len inžinierske otázky.** Sú
  navrhnuté tak, aby sa prezentovali netechnickému zainteresovanému, nie aby
  ostali v inžinierskom tíme.
- **Riadenie hodnotového toku má byť priebežné, nie jednorazové mapovanie.**
  Statické mapy hodnotového toku zastarávajú; rámec je stavaný na to, aby sa
  inštrumentoval z nástrojov, ktoré tímy už používajú.

## Odporúčania

### Skôr než čokoľvek inštrumentujete, zmapujte svoj hodnotový tok

Pred prijatím akejkoľvek metriky toku prejdite skutočnú cestu, ktorou prácu
ide od identifikácie obchodnej potreby po zákazníka, ktorý dostáva hodnotu, a
pomenujte každú etapu a každé odovzdanie medzi tímami. Je to klasické
cvičenie [mapovania hodnotového toku](https://en.wikipedia.org/wiki/Value_stream_mapping)
prevzaté zo štíhlej výroby a jeho preskočenie je najčastejším dôvodom, prečo
zavedenie Flow Framework vyprodukuje čísla, ktorým nikto neverí: metriky
počítané voči nepreskúmanému, neformálne chápanému procesu zriedka
zodpovedajú tomu, čo sa skutočne deje.

### Prepojte metriky toku s nástrojmi, ktoré vaše tímy už používajú

Flow Framework je stavaný na priebežné a automatizované riadenie hodnotového
toku, nie na periodické ručné mapovanie. Sledovanie položiek toku zapojte
priamo do nástrojov, ktorými práca už prechádza, Jira, Azure DevOps, GitHub,
namiesto budovania paralelného systému, ktorý tímy musia aktualizovať ručne.
Stav položky toku by sa mal aktualizovať sám, keď sa pohne podkladový ticket
či pull request, to je tá istá disciplína inštrumentácie pred vlastným
hlásením, ktorú téma 1.5 odporúča pre každú metriku v tejto knihe.

### Rozdelenie toku prezentujte priamo obchodným partnerom, nie len vedeniu inžinierstva

Najväčšia premárnená príležitosť pri tomto rámci je zaobchádzať s ním ako s
interným inžinierskym nástrojom. Rozdelenie toku, podiel práce na funkciách
verzus chybách, rizikách a dlhu (téma 2.3), je výslovne navrhnuté ako
rozhovor, ktorý vediete s vedením produktu a biznisu, pretože implicitné
rozhodnutie o prioritách, koľko kapacity ide na novú hodnotu a koľko na
udržiavanie chodu, robí explicitným a predmetom dohody namiesto predpokladu.

### Štyri položky toku berte ako skutočnú taxonómiu, nie formalitu

Vyžadujte, aby bola každá jednotka práce zatriedená práve do jedného zo
štyroch typov položiek toku pri prijatí, nie spätne. Zatriedenie urobené
dodatočne alebo voľne, „lebo je to v podstate funkcia“, ničí celú hodnotu
taxonómie, pretože jej zmyslom je poctivý a dôsledný záznam, kam kapacita
skutočne išla.

### Mapu hodnotového toku prehodnoťte pri zmene organizácie, nie v pevnom harmonograme

Mapa hodnotového toku zastará v okamihu, keď sa zmysluplne zmenia hranice
tímov, nástroje alebo samotný produkt, nie v nejakom ľubovoľnom ročnom
rytme. Reorganizáciu, veľkú migráciu nástrojov alebo výraznú zmenu smeru
produktu berte ako spúšťač na nové prejdenie hodnotového toku, pretože metrika
toku počítaná voči zastaranej mape potichu meria nesprávnu vec.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Iba metriky pipeline (DORA, téma 2.10) | Jednoduché, dobre overené, lacné na inštrumentáciu z existujúcich údajov CI/CD | Mlčia o tom, aký druh hodnoty sa dodáva |
| Plné zavedenie Flow Framework | Spája dodávanie s obchodnou stratégiou; zmes hodnoty robí viditeľnou a predmetom dohody | Vyžaduje poctivú mapu hodnotového toku a dôslednú disciplínu klasifikácie položiek toku |
| Statické jednorazové mapovanie hodnotového toku | Lacné, rýchlo sa urobí ako workshop | Rýchlo zastará; dá snímku, nie živú metriku |
| Priebežné riadenie hodnotového toku prepojené s nástrojmi | Živé a vždy aktuálne údaje; škáluje sa na mnoho tokov | Vyžaduje vopred skutočnú integračnú prácu |

Hlavným napätím je **obchodná čitateľnosť verzus námaha na inštrumentáciu**.
Metriky pipeline sú lacné, pretože pipeline údaje už vytvára; metriky
hodnotového toku vyžadujú poctivú mapu celého procesu a disciplinovaný návyk
klasifikácie pri prijatí, ktorý metriky pipeline nikdy nežiadali. Napätie
vyriešte tak, že začnete s jedným hodnotovým tokom, nie s celou organizáciou
naraz, poriadne ho zmapujete a až potom zapojíte sledovanie položiek toku do
existujúcich nástrojov, namiesto veľkého nasadenia vo všetkých tímoch
súčasne.

## Otázky na diskusiu s vaším tímom

1. **Vedeli by sme teraz nakresliť presnú mapu hodnotového toku nášho
   najdôležitejšieho produktu, alebo by sme pri niekoľkých odovzdaniach
   hádali?** Väčšina organizácií túto cestu nikdy celú neprešla. Skúste
   cvičenie poctivo a zapíšte každé miesto, kde sa skupina nezhodne, čo sa
   skutočne deje, pretože samotný nesúlad je diagnostický.

2. **Keby sme všetko, čo náš tím dodal minulý štvrťrok, zatriedili na
   funkcie, chyby, riziko a dlh, prekvapil by výsledok naše produktové
   vedenie?** Väčšina tímov toto rozdelenie nikdy neurobila výslovne a
   odpoveď často odhalí záťaž údržby alebo dlhový problém, ktoré v jednoduchom
   počte „dodaných story pointov“ neboli vidieť.

3. **Máme skutočný, s nástrojmi prepojený spôsob sledovania položiek toku,
   alebo by to vyžadovalo, aby niekto ručne klasifikoval a preklasifikoval
   prácu?** Ručný systém pri skutočnej záťaži rýchlo upadá, prepojený nie.
   Poctivo posúďte, ktorý z nich ste skutočne pripravení udržiavať.

4. **Kedy sa naposledy zmenila naša mapa hodnotového toku a aktualizovali sme
   metriky tak, aby to odrážali?** Reorganizácie a migrácie nástrojov
   potichu znehodnocujú mapu hodnotového toku a máloktorá organizácia si ju
   v takej chvíli spomenie prehodnotiť.

5. **Predkladáme niekedy metriky toku priamo obchodným alebo produktovým
   zainteresovaným, alebo ostávajú v inžinierstve?** Najväčšou výhodou rámca
   oproti metrikám iba z pipeline je práve tento rozhovor a jeho
   preskočením sa väčšina hodnoty rámca stráca.

6. **Čo by stačilo na to, aby niekto obišiel našu klasifikáciu položiek toku
   bez toho, že by na papieri urobil niečo nepoctivé?** Prejdite, ako by tím
   pod tlakom na dodanie potichu preznačil dlh či riziko na funkcie, aby
   vyzeral produktívnejšie, a prediskutujte, či by ste si to dnes všimli.

## Pohľad podľa sektorov

**Startup.** Úplná mapa hodnotového toku je zvyčajne prehnaná pre päťčlenný
tím, v ktorom každý pozná celý proces spamäti. Užitočný návyk v tomto
rozsahu je jednoducho nahlas pomenovať štyri typy položiek toku pri
plánovaní, aby dlh a riziko potichu nezmizli z dohľadu v okamihu, keď sa
blíži termín funkcie.

**Malá firma.** Klasifikáciu položiek toku zaveďte v akomkoľvek ľahkom
nástroji, ktorý už používate, cez označený stĺpec alebo vlastné pole, nie cez
vyhradený produkt na riadenie hodnotového toku. Disciplína dôslednej
klasifikácie má oveľa väčší význam než prepracovanosť nástrojov za ňou.

**Podnik.** Tu si rámec zarobí na svoje miesto, pretože veľká organizácia s
desiatkami hodnotových tokov naprieč mnohými produktovými líniami nemá iný
spoľahlivý spôsob, ako na jednom mieste vidieť, ako sa inžinierska kapacita
skutočne rozdeľuje medzi funkcie, chyby, riziko a dlh. Investujte do
integrácie nástrojov; ručná alternatíva stret so skutočným rozsahom
neprežije.

**Štát.** Rozdelenie toku dáva inžinierskej organizácii vo verejnom sektore
obhájiteľnú a obchodne čitateľnú odpoveď na otázku „prečo sa nedodáva viac
novej funkcionality“, keď poctivou odpoveďou je rastúci podiel kapacity
venovaný bezpečnostným nápravám či starému dlhu. Zviditeľniť tento kompromis
namiesto tichého vstrebávania tlaku je často najužitočnejšia vec, ktorú
rámec ponúka technologickému lídrovi vo verejnej správe.

## Príklady

**Podnik.** Platformová organizácia veľkej poisťovne pre likvidáciu poistných
udalostí verila podľa správ o rýchlosti šprintov, že dodáva najmä nové
funkcie. Prvé mapovanie hodnotového toku a klasifikácia položiek toku
odhalili, že práca na dlhu a rizikách, z veľkej časti nezdokumentovaný
technický dlh z desaťročného jadrového systému, spotrebovala takmer polovicu
celkovej inžinierskej kapacity, čo žiadne skoršie vykazovanie neukázalo,
pretože táto práca sa vždy zahrnula do všeobecných „inžinierskych úloh“.
Predloženie tohto rozdelenia výkonnému výboru zabezpečilo prvý vyhradený
rozpočet na znižovanie dlhu v histórii platformy, namiesto toho, aby práca na
dlhu ďalej potichu súťažila s každou požiadavkou na funkciu.

**Štát.** Divízia digitálnych služieb národného daňového úradu použila
mapovanie hodnotového toku na diagnostiku toho, prečo vlajková funkcia pre
občanov bola „rozpracovaná“ vyše roka napriek stabilnému dokončovaniu
šprintov. Mapa odhalila, že hodnotový tok v skutočnosti prechádza piatimi
samostatnými tímami s tromi odovzdaniami, ktoré organizačná štruktúra
neodrážala, a klasifikácia položiek toku ukázala, že skutočný inžiniersky čas
funkcie bol malým zlomkom jej celkového času toku a zvyšok pohltili
zdržania pri odovzdávaní medzi tímami, ktoré metriky žiadneho jednotlivého
tímu nevideli. Divízia sa pre túto produktovú líniu preskupila okolo
hodnotového toku namiesto organizačnej schémy a za dva štvrťroky čas toku
výrazne skrátila.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zavedenia Flow Framework je obhájiteľná a obchodne čitateľná
odpoveď na otázku, na ktorú metriky pipeline odpovedať nedokážu: je
inžinierska kapacita rozdelená tak, ako si vedenie myslí? Príklad z
poisťovne vyššie, v ktorom sa ukázalo, že takmer polovica kapacity ide na
dovtedy neviditeľný dlh, je bežný vzor, keď organizácia svoju prácu prvýkrát
poctivo zatriedi, a táto viditeľnosť pravidelne uvoľní investíciu, akú vágne
„potrebujeme viac času na technický dlh“ nikdy nedosiahne.

Celkové náklady vlastníctva sa sústreďujú na dvoch miestach: úvodné
mapovanie hodnotového toku, ktoré si na poctivé vykonanie vyžaduje skutočný
čas facilitácie, a integrácia nástrojov potrebná na udržiavanie údajov o
položkách toku aktuálnych bez ručnej údržby. Po dobrom vykonaní sú oba
náklady jednorazové alebo s nízkou údržbou, takže rámec je udržať oveľa
lacnejšie než ho zaviesť.

## Antivzory a úskalia

- **Brať mapovanie hodnotového toku ako jednorazový workshop, ku ktorému sa
  nevracia:** mapa zastará v okamihu zmeny organizácie a metrika počítaná
  voči zastaranej mape meria nesprávnu vec.
- **Budovať paralelný, ručne udržiavaný systém sledovania položiek toku:**
  pri skutočnej záťaži rýchlo upadá; namiesto toho ho zapojte do existujúcich
  nástrojov.
- **Klasifikovať položky toku spätne namiesto pri prijatí:** vektor
  obchádzania v jadre tejto témy. Pod tlakom na dodanie môže tím potichu
  dodatočne preznačiť dlh či riziko na funkcie, aby vyzeral produktívnejšie
  pred zainteresovanými, ktorí vidia iba graf rozdelenia toku, bez toho, aby
  niekto urobil výslovné a viditeľné rozhodnutie. Ochrannou metrikou je
  vyžadovať klasifikáciu pri prijatí, skôr než je známy výsledok, a
  pravidelne auditovať vzorku zatriedených položiek voči tomu, čo podkladová
  zmena skutočne urobila, rovnakou auditnou disciplínou, akú téma 1.2 žiada
  pre každú metriku v tejto knihe.
- **Ponechať metriky toku iba v inžinierstve:** premárni hlavnú výhodu rámca,
  spoločný slovník s obchodnými zainteresovanými.
- **Mapovať organizačnú schému namiesto skutočného hodnotového toku:** skryje
  odovzdania medzi tímami, ktoré sú často najväčším zdrojom zdržania.
- **Zaviesť rámec v celej organizácii skôr, než sa overí na jednom hodnotovom
  toku:** riskuje veľkú investíciu do metrík, ktorým nikto neverí, pretože
  podkladovú mapu nikto nepotvrdil.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Žiadna mapa hodnotového toku neexistuje; práca sa
  sleduje ako všeobecné tickety bez klasifikácie položiek toku.
- **Úroveň 2, Rozvoj:** Jeden hodnotový tok je zmapovaný a položky toku sa
  klasifikujú neformálne, ale sledovanie je ručné a nedôsledné.
- **Úroveň 3, Štandardizácia:** Klasifikácia položiek toku je zapojená do
  existujúcich nástrojov a uplatňuje sa dôsledne pri prijatí v hlavných
  hodnotových tokoch.
- **Úroveň 4, Riadenie:** Rozdelenie toku sa pravidelne preberá s obchodnými
  partnermi a mapy hodnotového toku sa aktívne udržiavajú aktuálne so zmenami
  organizácie.
- **Úroveň 5, Orchestrácia:** Organizácia zámerne rozdeľuje inžinierske
  investície medzi hodnotové toky podľa údajov o toku a vie ukázať konkrétne
  strategické rozhodnutia, rozpočet na znižovanie dlhu, preskupenie tímu,
  prijaté preto, že rámec zviditeľnil dovtedy skrytý kompromis.

## Námety na diskusiu

1. Vedeli by sme dnes nakresliť presnú mapu hodnotového toku nášho vlajkového produktu bez hádania?
2. Aké percento kapacity minulého štvrťroka by poctivá klasifikácia položiek toku pripísala dlhu a rizikám oproti funkciám?
3. Dostávajú sa dnes naše metriky toku k obchodným zainteresovaným, alebo ostávajú v inžinierstve?
4. Aké je najväčšie odovzdanie medzi tímami v našom hodnotovom toku, ktoré organizačná schéma neodráža?

## Hlavné poznatky

- **Flow Framework** z knihy Mika Kerstena *Project to Product* meria, aký
  druh hodnoty preteká pipeline dodávania, nie len to, ako rýchlo beží
  samotná pipeline.
- Jednotkou merania rámca je **hodnotový tok**, nie tím ani pipeline, a jeho
  poctivé zmapovanie predchádza akejkoľvek inštrumentácii.
- **Klasifikácia položiek toku pri prijatí, nie dodatočne**, je ochranou
  proti hlavnému vektoru obchádzania tejto témy: tichému preznačovaniu dlhu
  či rizika na funkcie kvôli zdaniu produktivity.
- **Metriky toku pripojte na existujúce nástroje**, Jira, Azure DevOps,
  GitHub, nie na paralelný ručný systém, ktorý skutočnú záťaž neprežije.
- Údaje o toku predkladajte **priamo obchodným zainteresovaným**; práve tento
  rozhovor, nie interný inžiniersky dashboard, je hlavnou výhodou rámca oproti
  metrikám iba z pipeline.

## Odkazy a ďalšie čítanie

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of
  Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
