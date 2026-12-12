# 3.4 Metriky aktivity a ich limity

## Prehľad a motivácia

**Aktivita**, písmeno A v SPACE (téma 3.1), počíta objem inžinierskej práce
pozorovateľný zo systémovej telemetrie: commity, otvorené pull requesty,
zmenené riadky kódu, zanechané komentáre k revízii. Je to najľahšie
merateľný rozmer SPACE, pretože každá z týchto udalostí sa automaticky
zaznamenáva nástrojmi, ktoré inžinierske tímy denne používajú, a práve táto
ľahkosť merania robí z tohto rozmeru ten najnebezpečnejší na preváženie.
Aktivita je skutočný a legitímny signál, ak sa používa opatrne. Ako
samostatný zástupný ukazovateľ produktivity je to najviac obchádzaná a
najzavádzajúcejšia rodina metrík v celej histórii merania [softvérového inžinierstva](https://en.wikipedia.org/wiki/Software_engineering).

Jadrom problému je, že aktivita meria pohyb, nie hodnotu. Počet commitov
nerozlišuje medzi commitom, ktorý elegantne vyriešil ťažký problém, a
commitom, ktorý rozdelil jednu zmysluplnú zmenu na päť, aby vyzeral
produktívnejšie (substitučné obchádzanie z témy 1.2 uplatnené priamo na túto
rodinu metrík). Počet zmenených riadkov kódu odmeňuje rozvláčnosť pred oveľa
cennejšou zručnosťou mazať zbytočný kód. Inžinier, ktorý strávi celý deň
hlbokým a neprerušovaným premýšľaním, než napíše desať elegantných a dobre
otestovaných riadkov, vyzerá podľa týchto metrík menej „aktívny“ než ten, kto
každých dvadsať minút commituje plytké a neprevidené zmeny, hoci prvý veľmi
často vytvára oveľa viac skutočnej hodnoty.

Pre veľké tímy je pokušenie používať metriky aktivity na hodnotenie
jednotlivcov trvalé a dobre zdokumentované, pretože aktivitu je ľahké pripísať
konkrétnej osobe a ľahko automaticky spočítať, na rozdiel od ťažších a
poctivejších signálov v ostatných rozmeroch SPACE. Táto téma existuje práve
na to, aby toto pokušenie pomenovala a dala tímom jazyk a dôkazy, ako mu
odolať, pretože keď organizácia začne jednotlivo zoraďovať inžinierov podľa
počtu commitov či riadkov kódu, škody na spolupráci, kvalite kódu a morálke
sú dobre zdokumentované a ťažko zvrátiteľné.

## Kľúčové zásady

- **Aktivita meria pohyb, nie hodnotu.** Je to legitímny kontextový signál,
  nikdy samostatný zástupný ukazovateľ produktivity.
- **Je to historicky najčastejšie zneužívaná rodina metrík v meraní
  softvérového inžinierstva.** Berte túto históriu ako varovanie, nie ako
  náhodu.
- **Individuálne zoraďovanie podľa aktivity je takmer vždy škodlivé.**
  Poškodzuje spoluprácu, odmeňuje viditeľnú zaneprázdnenosť a takmer okamžite
  pozýva k obchádzaniu.
- **Údaje o aktivite sú najužitočnejšie v súhrne, ako kontext ostatných
  rozmerov,** nie ako nezávislý signál o ktoromkoľvek človeku či tíme.
- **Hlboká a cenná práca vyzerá na dashboarde aktivity často ticho.** Táto
  rodina metrík je štrukturálne zaujatá práve proti tomu druhu premýšľania,
  ktorý prináša najlepšie inžinierske výsledky.

## Odporúčania

### Nikdy jednotlivcov nezoraďujte ani nehodnoťte podľa surových počtov aktivity

Toto je najtvrdšie a najdôležitejšie pravidlo tejto témy. Počet commitov,
riadkov kódu a pull requestov by sa nikdy nemali objaviť v individuálnom
hodnotení výkonu, v porovnávacom rebríčku ani v žiadnom kontexte, kde od čísla
závisí odmeňovanie, postavenie či povesť inžiniera. Priamo to vyplýva zo
zásady vystavenia stimulom z témy 1.2: v okamihu, keď sa aktivita stane
stimulovanou individuálnou metrikou, obchádzanie nasleduje takmer okamžite a
výsledné správanie, nadúvanie commitov, triviálne delenie zmien, vyhýbanie sa
hlbokej a nenápadnej práci, ktorá vytvára málo viditeľných udalostí, aktívne
škodí organizácii.

### Údaje o aktivite používajte v súhrne ako kontext, nie ako verdikt

Údaje o aktivite sa stávajú skutočne užitočnými, keď sa agregujú na úrovni
tímu a čítajú popri ostatných rozmeroch SPACE: prudký pokles tímovej aktivity
commitov, ktorý sa zhoduje s nárastom spokojnosti, môže naznačovať, že tím
konečne dostal priestor hlboko premýšľať a splácať technický dlh, čo je
pozitívny, nie negatívny vzor. Ten istý pokles čítaný izolovane vyzerá
alarmujúco. Kontext z ostatných rozmerov je to, vďaka čomu sa údaje o
aktivite dajú vyložiť, a nie zavádzajú.

### Uprednostňujte signály aktivity bližšie ku kvalite pred surovým objemom

Kde sú údaje o aktivite vôbec užitočné, uprednostnite signály upravené o
kvalitu pred surovými počtami: veľkosť pull requestu vzhľadom na hĺbku
revízie (téma 2.9) alebo pomer nového kódu k odstránenému, ktorý môže
ukázať, či tím hromadí zložitosť, alebo aktívne zjednodušuje. Tieto upravené
signály sú stále údajmi rozmeru aktivity, ale odolávajú najhrubšiemu
obchádzaniu, ku ktorému pozývajú surové počty.

### V údajoch o aktivite osobitne sledujte vzor substitučného obchádzania

Najčastejší spôsob obchádzania metrík aktivity je práve substitučný vzor z
témy 1.2: delenie skutočne zmysluplnej práce na mnoho malých triviálnych
udalostí na nafúknutie počtu. Ak frekvencia commitov či pull requestov rastie,
kým zložitosť alebo veľkosť zmien prudko klesá, preskúmajte to skôr, než
prisúdite skutočné zlepšenie produktivity, s rovnakou diagnostickou
disciplínou, akú téma 2.10 odporúča pre frekvenciu nasadzovania.

### Výslovne pomenujte a odrádzajte od divadla aktivity

**Divadlo aktivity** je práca vykonávaná, vedome či nevedome, predovšetkým
preto, že je viditeľná a spočítateľná, nie preto, že je cenná: časté drobné
commity, nápadná nočná aktivita či viditeľná zaneprázdnenosť v spoločných
kanáloch. Výslovné pomenovanie tohto vzoru tímu a otvorenosť v tom, že vedenie
neposudzuje príspevok podľa surovej aktivity, odstráni veľkú časť stimulu, aby
sa vôbec objavil.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Individuálny rebríček aktivity | Jednoduchý, ľahko sa počíta, pôsobí priamo použiteľne | Obchádza sa takmer okamžite; poškodzuje spoluprácu a morálku; meria nesprávnu vec |
| Vôbec žiadne meranie aktivity | Úplne sa vyhne riziku zneužitia | Stráca skutočne užitočný kontextový signál na postrehnutie tímových vzorov |
| Súhrnná tímová aktivita čítaná v kontexte | Dáva užitočný kontext bez individuálneho rizika | Vyžaduje disciplínu výkladu popri ostatných rozmeroch, nie izolovane |
| Signály aktivity upravené o kvalitu | Odolávajú najhrubšiemu obchádzaniu surových počtov | Zložitejšie na výpočet a vysvetlenie než jednoduchý počet |

Hlavným napätím je **užitočnosť verzus riziko zneužitia**. Údaje o aktivite
čítané opatrne v súhrne a kontexte sú skutočne užitočné na postrehnutie vzorov,
napríklad neudržateľného tempa alebo tímu, ktorý potichu nachádza priestor na
technický dlh. Tie isté údaje použité ako individuálny scorecard sú takmer
jednotne škodlivé. Napätie nevyriešite tým, že sa údajom o aktivite úplne
vyhnete, ale tvrdým organizačným pravidlom proti individuálnemu použitiu spolu
s povolením a dokonca povzbudením premysleného tímového použitia v kontexte.

## Otázky na diskusiu s vaším tímom

1. **Bol niekedy niekto v našej organizácii hodnotený, formálne či neformálne,
   podľa surového počtu aktivity, napríklad commitov či riadkov kódu?**
   Opýtajte sa priamo a buďte pripravení na nepríjemnú, ale potrebnú odpoveď;
   toto zneužitie sa často deje potichu cez letmú poznámku manažéra bez toho,
   aby sa stalo oficiálnou politikou.

2. **Ako by u nás konkrétne vyzeralo divadlo aktivity a videli sme jeho
   náznaky?** Pomenovanie konkrétnej a hodnovernej podoby, akú by tento vzor
   mohol mať vo vašom tíme, oveľa uľahčí rozpoznať ho, ak sa začne objavovať.

3. **Keď sa pohnú naše tímové údaje o aktivite, vykladáme ich popri ostatných
   rozmeroch SPACE, alebo izolovane?** Pokles aktivity čítaný izolovane
   vyvoláva obavy; ten istý pokles čítaný popri zlepšení spokojnosti či výkonu
   môže vyzerať ako skutočne pozitívny vzor. Porovnajte skutočnú prax
   preverovania s týmto rozlíšením.

4. **Videli sme niekedy nárast frekvencie commitov či pull requestov spolu so
   zmenšujúcou sa priemernou veľkosťou zmien, čo naznačuje triviálne delenie
   namiesto skutočného zvýšenia produktivity?** Vytiahnite skutočné údaje a
   overte tento konkrétny vzor substitučného obchádzania.

5. **Ako dnes hovoríme o tom, „kto prispieva najviac“, a opiera sa ten
   rozhovor implicitne o údaje o aktivite aj bez formálnej metriky?**
   Neformálna a nemeraná zaujatosť v prospech viditeľnej zaneprázdnenosti môže
   formovať vnímanie a odmeňovanie aj bez výslovnej politiky založenej na
   aktivite; poctivo to vyneste na svetlo.

6. **Ako u nás vyzerá skutočne cenná, ale tichá práca, hlboké premýšľanie,
   starostlivý návrh, mentorovanie, a ako zabezpečíme, že bude uznaná napriek
   tomu, že vytvára málo viditeľných údajov o aktivite?** Táto otázka je
   pozitívnym doplnkom predchádzajúcich: pomenovanie toho, ako vyzerá dobrá
   tichá práca, ju chráni pred prehliadnutím v prospech hlasnejšej a lepšie
   spočítateľnej.

## Pohľad podľa sektorov

**Startup.** V malom tesne spolupracujúcom tíme sú údaje o aktivite zvyčajne
viditeľné bez dashboardu a riziko individuálneho rebríčka, pred ktorým táto
téma varuje, je menej pravdepodobné jednoducho preto, že všetci už vedia, na
čom pracujú ostatní. Rizikom je skôr to, že zakladateľ nevedome uprednostní
viditeľne „zaneprázdnené“ správanie pri skorých rozhodnutiach o nábore či
podieloch.

**Malá firma.** Údaje o aktivite z existujúcich nástrojov sa dajú pokojne
zbežne pozrieť na všeobecný pocit priepustnosti tímu, ale neodporúča sa nimi
priamo porovnávať jednotlivcov; skutočná hodnota malého tímu sa často
sústreďuje do niekoľkých ľudí robiacich tichú prácu s veľkou pákou, ktorú by
pohľad podľa počtu commitov systematicky podhodnotil.

**Podnik.** Tu je pokušenie individuálneho rebríčka najsilnejšie a
najškodlivejšie, pretože údaje o aktivite sú najľahším signálom pre proces
hodnotenia výkonu zahŕňajúci tisíce inžinierov a tlak nájsť *nejaký*
vyčísliteľný vstup je skutočný. Vytvorte výslovnú, oznámenú a vynucovanú
politiku proti individuálnemu zoraďovaniu podľa aktivity a pravidelne
auditujte prax hodnotení výkonu, aby ste potvrdili, že politika sa naozaj
dodržiava, nie len deklaruje.

**Štát.** Metriky aktivity môže byť lákavé citovať vo verejnej správe ako
dôkaz produktivity („desaťtisíc commitov tento rok“), ale taký titulok takmer
nič neznamená a môže pritiahnuť presne to nesprávne skúmanie, keď znalý
recenzent upozorní, že surová aktivita nehovorí nič o výsledkoch. Namiesto
toho vykazujte údaje o výsledkoch a výkone (téma 3.3) a v akejkoľvek
komunikácii navonok sa vyhýbajte počtom aktivít.

## Príklady

**Podnik.** Vedenie inžinierstva softvérovej firmy bez formálnej politiky
začalo neformálne odkazovať na individuálne údaje o frekvencii commitov v
rozhovoroch o povyšovaní. Interná kontrola, vyvolaná nesúvisiacim projektom
analýzy fluktuácie, zistila, že inžinieri pracujúci na najzložitejších a
najcennejších systémoch firmy, ktoré vyžadujú dlhé obdobia starostlivého
návrhu pred napísaním akéhokoľvek kódu, mali sústavne nižšie počty commitov
než inžinieri na jednoduchších a prírastkovo vyvíjaných systémoch, a tým boli
pri rozhovoroch o povýšení mierne znevýhodňovaní. Vedenie vydalo výslovnú a
oznámenú politiku zakazujúcu odkazy na počty aktivít v rozhovoroch o výkone a
povyšovaní a presunulo dôkazy pre povyšovanie k viacsignálovému prístupu k
výkonu z témy 3.3.

**Štát.** Agentúra digitálnych služieb, pod tlakom preukázať produktivitu
legislatívnemu dozornému výboru, pôvodne navrhla ako dôkaz dodanej hodnoty
vykazovať celkový počet commitov a napísaných riadkov kódu za svoj inžiniersky
program. Interný technický poradca namietol a správne upozornil, že toto
zarámovanie pozýva presne k nesprávnemu skúmaniu, pretože technicky znalý člen
výboru môže ľahko poukázať na to, že surový objem kódu nehovorí nič o tom, či
kód fungoval alebo mal význam. Revidovaná správa agentúry namiesto toho
použila metriky výsledkov (téma 5.3): pokles chýb hlásených občanmi a nárast
úspešne dokončenej samoobsluhy, ktoré pri otázkach výboru obstáli oveľa lepšie
než čísla aktivity.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom toho, že sa metriky aktivity použijú správne, teda v kontexte a nie
ako individuálne scorecardy, sú predídené škody: organizácie, ktoré
jednotlivo zoraďujú inžinierov podľa aktivity, spoľahlivo vidia obchádzanie,
menšiu spoluprácu (inžinieri chránia vlastný viditeľný výstup namiesto pomoci
kolegovi) a systematickú zaujatosť proti hlbokej práci s veľkou pákou, ktorá
často prináša najväčšiu hodnotu a vytvára najmenej viditeľnej aktivity.
Zvrátiť tieto škody, keď sa zakorenia v kultúre hodnotenia výkonu, je naozaj
ťažké a pomalé.

Celkové náklady vyhnutia sa tejto pasci sú najmä organizačnou disciplínou:
výslovnou a dôsledne vynucovanou politikou proti individuálnemu zoraďovaniu
podľa aktivity a záväzkom investovať do ťažšieho a poctivejšieho merania
výkonu opísaného v téme 3.3. Táto disciplína stojí menej než zle nasmerované
rozhodnutia o povýšení, poškodená spolupráca a obchádzanie, ktoré individuálne
metriky aktivity časom spoľahlivo prinášajú.

## Antivzory a úskalia

- **Individuálne zoraďovanie podľa počtu commitov či riadkov kódu:**
  najškodlivejšie a historicky najčastejšie zneužitie v celej tejto knihe.
- **Divadlo aktivity:** práca vykonávaná najmä pre viditeľnosť a nie pre
  hodnotu, úplne predvídateľná reakcia na hodnotenie podľa aktivity.
- **Výklad poklesu tímovej aktivity izolovane, bez kontroly ostatných rozmerov
  SPACE:** môže si pomýliť skutočne pozitívny vzor s nepriaznivým.
- **Citovanie surových počtov aktivít v komunikácii navonok či pre vedenie:**
  pozýva presne k nesprávnemu skúmaniu a hovorí málo o skutočnej hodnote.
- **Systematické podceňovanie hlbokej a starostlivej práce, ktorá vytvára málo
  viditeľných udalostí:** štrukturálna zaujatosť zapečená do celej tejto
  rodiny metrík.
- **Neformálna a neregulovaná zaujatosť podľa aktivity prenikajúca do
  rozhovorov o povýšení či hodnotení:** škodlivá aj bez oficiálnej metriky.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky aktivity sa formálne či neformálne
  používajú na hodnotenie či zoraďovanie jednotlivcov bez povedomia o riziku.
- **Úroveň 2, Rozvoj:** Existuje určité povedomie o riziku, ale žiadna
  výslovná politika nebráni, aby údaje o aktivite neformálne ovplyvňovali
  hodnotenia či rozhovory o povýšení.
- **Úroveň 3, Štandardizácia:** Výslovná a oznámená celoorganizačná politika
  zakazuje individuálne zoraďovanie podľa aktivity a údaje o aktivite sa
  používajú iba v súhrnnom tímovom kontexte.
- **Úroveň 4, Riadenie:** Prax hodnotenia výkonu a povyšovania sa pravidelne
  audituje na potvrdenie, že sa politika v praxi dodržiava, a kde sa údaje o
  aktivite vôbec používajú, surové počty nahrádzajú signály upravené o
  kvalitu.
- **Úroveň 5, Orchestrácia:** Organizácia preukázateľne posunula kultúru
  hodnotenia od metrík aktivity k viacsignálovému prístupu k výkonu z témy 3.3
  a dôkazom toho je viditeľné zlepšenie spolupráce a menej obchádzania.

## Námety na diskusiu

1. Cítil sa tu niekedy niekto hodnotený, hoci neformálne, podľa toho, ako „zaneprázdnene“ vyzerala jeho aktivita?
2. Ako by konkrétne u nás vyzeralo divadlo aktivity?
3. Máme výslovnú písomnú politiku proti individuálnemu zoraďovaniu podľa aktivity a naozaj sa dodržiava?
4. Ktorá tichá a cenná práca v našom tíme dnes vytvára najmenej viditeľných údajov o aktivite?
5. Ako by sme prepracovali dôkazy pre hodnotenie výkonu, aby sme úplne odstránili počty aktivít?

## Hlavné poznatky

- Aktivita meria **pohyb, nie hodnotu**; je historicky najčastejšie
  zneužívanou rodinou metrík v softvérovom inžinierstve.
- **Nikdy jednotlivcov nezoraďujte ani nehodnoťte** podľa surových počtov
  aktivity; je to najtvrdšie a najdôležitejšie pravidlo tejto témy.
- Údaje o aktivite používajte **v súhrne ako kontext** ostatných rozmerov
  SPACE, nikdy ako samostatný verdikt.
- V tejto rodine metrík osobitne sledujte **divadlo aktivity** a **vzor
  substitučného obchádzania** (téma 1.2).
- Hlboká a cenná práca často vytvára **najmenej viditeľných údajov o
  aktivite**; chráňte ju pred systematickým podceňovaním.

## Odkazy a ďalšie čítanie

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (argumenty proti meraniu inžinierov podľa viditeľnej
  zaneprázdnenosti).
- *Deep Work: Rules for Focused Success in a Distracted World*, by Cal
  Newport (hodnota tichej neprerušovanej práce, ktorú metriky aktivity
  systematicky podhodnocujú).
- *The Tyranny of Metrics*, by Jerry Z. Muller (fixácia na metriky a jej cena,
  priamo použiteľné na hodnotenie podľa aktivity).
