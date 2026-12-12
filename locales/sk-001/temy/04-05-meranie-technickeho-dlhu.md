# 4.5 Meranie technického dlhu

## Prehľad a motivácia

**[Technický dlh](https://en.wikipedia.org/wiki/Technical_debt)**, metafora,
ktorú zaviedol Ward Cunningham, opisuje nahromadenú cenu minulých skratiek,
účelových rozhodnutí, ktoré niečo dodali skôr, ale sťažili ďalšie zmeny kódovej
základne, podobne ako finančný dlh umožňuje míňať teraz za cenu úrokov neskôr.
Každá kódová základňa nesie určitý technický dlh a to samo nie je zlyhaním;
skutočná hodnota metafory je, že zarámuje dlh ako zvládnuteľný kompromis, nie
ako hanebné tajomstvo alebo nevyhnutnú trvalú záťaž. Táto téma je o tom, ako
tento kompromis zviditeľniť a zvládnuť meraním namiesto toho, aby ostal vágnou,
večne odsúvanou obavou, ktorú každý inžinier cíti, ale nikto na nej nevie konať
s dôkazmi.

Témy pred touto, zložitosť (4.1), pokrytie (4.2), obrat a horúce miesta
(4.3) a statická analýza (4.4), každá vynáša jednu stránku technického dlhu.
Úlohou tejto témy je syntéza: premeniť tieto oddelené signály spolu s
položkami, ktoré sa nikdy neobjavia v žiadnom automatickom skene
(nezdokumentovaná architektonická skratka, zámerne odložená migrácia), na
jediný prioritizovaný a viditeľný backlog, ktorý férovo súťaží o investície s
vývojom funkcií namiesto toho, aby túto súťaž predvolene prehrával len preto,
že k nemu nie je pripojená metrika a nemá zástancu na plánovacích poradách.

Pre veľké tímy sa neriadený technický dlh násobí spôsobom, ktorý je naozaj
nebezpečný a ľahko podceniteľný: každá nová skratka o niečo sťažuje ďalšiu
zmenu, čo vytvára tlak na ďalšie skratky, ktoré sa opäť násobia. Podniky a
štátne organizácie udržiavajúce systémy po mnoho rokov sú tomuto násobiacemu
efektu vystavené mimoriadne a hlavné odporúčanie tejto témy, viditeľný,
vyčíslený a prioritizovaný backlog dlhu, je mechanizmus, ktorý organizácii
umožňuje kompromis skutočne zámerne riadiť namiesto toho, aby sa unášala do
krízy.

## Kľúčové zásady

- **Technický dlh je zámerná metafora zvládnuteľného kompromisu, nie hanebné
  tajomstvo.** Časť vedome prevzatého dlhu je rozumným obchodným rozhodnutím.
- **Nezmeraný dlh predvolene prehráva prioritizačnú súťaž s vývojom
  funkcií,** nie preto, že by mal menší význam, ale preto, že nemá viditeľného
  zástancu.
- **Dlh vyčíslite v podobe, ktorú rozhodovatelia vedia zvážiť: cena opravy
  oproti cene jeho nosenia.** Vágne tvrdenie „kód je neporiadny“ zriedka
  obstojí voči konkrétnej požiadavke na funkciu.
- **Dlh sa násobí.** Každá nová skratka o niečo sťažuje budúce zmeny a tento
  účinok sa bez riadenia zrýchľuje.
- **Nie každý dlh treba splatiť.** Niektorý sa oplatí niesť donekonečna, ak cena
  opravy presahuje cenu života s ním.

## Odporúčania

### Vybudujte viditeľný jediný backlog technického dlhu

Zlúčte signály z predchádzajúcich tém tejto časti, odľahlé hodnoty zložitosti,
oblasti s nízkou mierou zabitia mutantov, horúce miesta, nevyriešené nálezy
statickej analýzy, spolu s položkami dlhu, ktoré vie určiť iba človek
(architektonická skratka, odložená aktualizácia závislosti, nezdokumentované
obchádzanie), do jediného viditeľného backlogu sledovaného s rovnakou
prísnosťou a viditeľnosťou ako backlog funkcií. Dlh, ktorý žije iba v pamäti
jednotlivých inžinierov alebo v roztrúsených komentároch kódu, na účely
prioritizácie v skutočnosti neexistuje.

### Pre každú položku dlhu vyčíslite cenu opravy a cenu nosenia

Pre každú položku odhadnite dve čísla: cenu opravy (inžiniersky čas, riziko
samotnej opravy) a cenu nosenia neopravenej (o koľko pomalšie ide súvisiaca
práca, aké dodatočné riziko chýb prináša, do akej miery blokuje inú prácu).
Toto zarámovanie, prevzaté priamo z logiky samotnej metafory finančného dlhu,
dáva rozhodovateľom skutočný základ na porovnanie s cenou a očakávanou hodnotou
vývoja funkcií namiesto abstraktnej nevyčíslenej sťažnosti.

### Prioritizujte podľa dopadu, nie podľa veku či najhlasnejšieho zástancu

Položky dlhu zoraďte podľa kombinácie ceny nosenia a frekvencie zásahov do
dotknutého kódu (údaje o obrate z témy 4.3 sú tu priamo užitočné): položka v
zriedka upravovanom kúte základne, hoci nepríjemná, má oveľa menší význam než
tá, ktorá stojí priamo v ceste najaktívnejšieho vývoja. Odolajte
prioritizovaniu podľa toho, ktorá položka je v backlogu najdlhšie alebo ktorý
inžinier ju presadzuje najvytrvalejšie, ani jedno spoľahlivo nekoreluje so
skutočným obchodným dopadom.

### Vyhraďte na nápravu dlhu vyhradenú a chránenú kapacitu

Backlog dlhu, ktorý musí v každom plánovacom cykle súťažiť položku po položke s
každou prichádzajúcou požiadavkou na funkciu, spravidla dôsledne prehráva,
pretože vývoj funkcií má zvyčajne jasnejšieho a bezprostrednejšieho
obchodného zástancu. Vyhraďte chránené percento inžinierskej kapacity, bežný
vzor je medzi 10 % a 20 %, výslovne na nápravu dlhu, rozhodnuté vopred, nie
vyjednávané nanovo v každom šprinte, aby sa dlh splácal samozrejme, nie až po
kríze.

### Niektorý dlh prijmite ako trvalý a povedzte to výslovne

Nie každá položka patrí do aktívneho plánu nápravy. Kde cena opravy naozaj
presahuje cenu nosenia položky donekonečna, najmä pri kóde v stabilnom,
zriedka menenom systéme, ktorý sa čoskoro vyradí, rozhodnutie výslovne
zdokumentujte a položku presuňte do zámerne odsunutej kategórie, namiesto toho,
aby donekonečna ležala v aktívnom backlogu, kde jej prítomnosť potichu
naznačuje prácu, ktorá sa nikdy neuskutoční.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadne formálne sledovanie dlhu | Bez réžie | Dlh predvolene prehráva prioritizáciu; násobí sa neviditeľne |
| Neformálne náhodné povedomie o dlhu | Nízka réžia, určitá viditeľnosť | Nedôsledné; závisí od pamäti a presadzovania jednotlivcov |
| Formálny vyčíslený backlog dlhu | Férovo súťaží o investície; umožňuje informované kompromisy | Vyžaduje priebežnú údržbu a disciplínu vyčíslovania |
| Chránená vyhradená kapacita na nápravu | Zabezpečuje dôsledné splácanie, nie len reaktívne | Krátkodobo znižuje kapacitu na vývoj funkcií |

Hlavným napätím je **bezprostredný tlak dodávania verzus dlhodobá
udržiavateľnosť**. Vývoj funkcií má takmer vždy jasnejšieho a
bezprostrednejšieho obchodného zástancu než náprava dlhu, čo vytvára
štrukturálny tlak, aby dlh prehral každé jednotlivé rozhodnutie o prioritách,
hoci jeho kumulatívna cena je vysoká. Napätie vyriešte tak, že nápravu dlhu z
položkovej súťaže úplne vyjmete cez chránenú vopred vyhradenú kapacitu, aby sa o
kompromise rozhodlo zámerne a vopred, nie sa v každom jednom plánovacom cykle
znova a zvyčajne neúspešne preberal.

## Otázky na diskusiu s vaším tímom

1. **Máme jediný viditeľný backlog technického dlhu, alebo povedomie o dlhu
   žije prevažne v hlavách jednotlivých inžinierov?** Ak je poctivá odpoveď to
   druhé, je to najväčšia medzera, ktorú táto téma odporúča zaplniť ako prvú.

2. **Dokázali by sme pre hlavnú položku dlhu uviesť cenu opravy a cenu nosenia
   dosť konkrétne na férové porovnanie s požiadavkou na funkciu?** Ak nie,
   precvičte si toto vyčíslenie spolu na skutočnej aktuálnej položke.

3. **Aké percento inžinierskej kapacity v skutočnosti ide na nápravu dlhu a
   rozhodlo sa o ňom zámerne, alebo je to len to, čo prežije po pridelení
   funkcií?** Pozrite sa na skutočné nedávne šprinty a vypočítajte reálne číslo
   namiesto spoliehania sa na dojem.

4. **Je náš backlog dlhu prioritizovaný podľa skutočného obchodného dopadu,
   alebo podľa toho, ktorá položka sa vytrvalejšie pripomínala či ležala
   najdlhšie?** Porovnajte súčasnú prioritizáciu s údajmi o obrate (téma 4.3) a
   pozrite sa, či sa zhodujú.

5. **Ktoré položky dlhu by sme mali výslovne prijať ako trvalé namiesto toho,
   aby donekonečna ležali v aktívnom backlogu?** Určite aspoň jednu skutočnú
   položku, kde cena opravy naozaj presahuje cenu nosenia, a prediskutujte jej
   presun do výslovne odsunutého stavu.

6. **Ako sa náš backlog dlhu za posledný rok zmenil, rastie, klesá, alebo
   stojí, a zhoduje sa ten trend s intuíciou?** Sledujte to v čase namiesto
   jedinej snímky; trend často vypovedá viac než absolútna veľkosť v danom
   okamihu.

## Pohľad podľa sektorov

**Startup.** Zámerný informovaný dlh je v tejto fáze často rozumnou
stratégiou: rýchle dodanie na overenie hypotézy s jasným plánom vrátiť sa ku
konkrétnym skratkám, ak sa produkt osvedčí, je legitímny obchod, nie zlyhanie.
Rizikom je stratiť prehľad o tom, ktoré skratky boli zámerné a zvrátiteľné a
ktoré sa potichu stali trvalými neskúmanými záväzkami, keď základňa rastie.

**Malá firma.** V tomto rozsahu zvyčajne stačí jednoduchý spoločný, hoci aj
neformálny zoznam pomenúvajúci známe skratky a ich približnú cenu opravy.
Hlavná disciplína, ktorú sa oplatí prijať, je pravidelne sa k zoznamu vracať
namiesto toho, aby potichu rástol a zo zvyku sa stal neviditeľným.

**Podnik.** Chránená vopred vyhradená kapacita na nápravu má najväčší význam
tu, pretože jednotlivá súťaž o priority medzi dlhom a funkciami bez
štrukturálnej protiváhy spoľahlivo uprednostňuje funkcie naraz v desiatkach
tímov. Zjednoťte prax vyčíslovania dlhu v celej organizácii, aby sa položky dali
férovo porovnávať naprieč tímami pri portfóliových investičných rozhodnutiach.

**Štát.** Dlhožijúce systémy hromadia dlh roky či desaťročia prírastkových,
jednotlivo rozumných zmien požiadaviek, často bez akéhokoľvek formálneho
sledovania dlhu, kým kríza vec nevynúti. Vyčíslený a viditeľný backlog dlhu je
naozaj presvedčivým nástrojom na zdôvodnenie rozpočtu na modernizáciu pred
dozornými orgánmi, pretože mení vágne tvrdenie „systém je starý“ na konkrétny
a vyčíslený argument za investíciu.

## Príklady

**Podnik.** Fakturačná platforma telekomunikačnej firmy nahromadila vyše
desaťročie neformálne uznávaného, ale nikdy formálne nesledovaného technického
dlhu a inžinieri na retrospektívach bežne opakovali, že „fakturačný systém je
chaos“, bez akéhokoľvek pokračovania. Nový riaditeľ inžinierstva požadoval, aby
každý tím vybudoval vyčíslený backlog dlhu s odhadom ceny opravy a ceny nosenia
pre každú položku, a vyhradil na nápravu dlhu do budúcnosti pevných 15 %
inžinierskej kapacity. Do roka bolo vyriešených päť položiek s najvyššou cenou
nosenia, ktoré tvorili malý zlomok backlogu podľa počtu, a miera neúspešných
zmien (téma 2.10) pri nasadeniach súvisiacich s fakturáciou sa merateľne
zlepšila, čo preukázalo neúmerný dopad cielenia najprv na položky s najvyššou
cenou nosenia namiesto prechádzania backlogu v ľubovoľnom poradí.

**Štát.** Jadrový systém spracovania údajov národnej štatistickej agentúry,
pôvodne postavený pred vyše dvadsiatimi rokmi, nikdy neprešiel formálnym
posúdením dlhu napriek rozšírenému neformálnemu uznaniu zamestnancov, že jeho
významné časti sú krehké a málo pochopené. Štruktúrované posúdenie dlhu, ktoré
spojilo nálezy statickej analýzy, údaje o horúcich miestach a rozhovory s tými
niekoľkými zvyšnými inžiniermi, ktorí rozumeli najstarším súčastiam, prinieslo
vyčíslený a prioritizovaný backlog, ktorý priamo podporil viacročnú
rozpočtovú požiadavku na modernizáciu. Zásadné je, že posúdenie zároveň
výslovne určilo niekoľko stabilných, zriedka menených zdedených súčastí ako
rozumné ponechať bez zmeny, čím sa predišlo zbytočne širokému a drahému
úplnému prepisu v prospech cielenej investície do konkrétnych oblastí, ktoré
podľa údajov niesli najvyššie priebežné náklady.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zámerného riadenia technického dlhu je predídená násobiaca sa cena:
každá neriešená skratka o niečo sťažuje budúce zmeny a účinok sa bez zásahu
zrýchľuje, až nakoniec vytvorí kódovú základňu takú krehkú, že aj jednoduché
zmeny sú pomalé a riskantné. Telekomunikačný príklad vyššie ukazuje návrat
konkrétne: zacielenie na malý počet položiek s najvyššou cenou nosenia
prinieslo merateľné zlepšenie dodávania a kvality neúmerné skromnému zlomku
backlogu, ktorý tieto položky predstavovali.

Celkové náklady vlastníctva sú chránená kapacita vyhradená na nápravu, zvyčajne
10 % až 20 % inžinierskeho času, čo je skutočný viditeľný náklad, ktorý
krátkodobo súťaží s rýchlosťou vývoja funkcií. Ten náklad sa oplatí, pretože
alternatíva, neriadený a násobiaci sa dlh, nakoniec stojí oveľa viac
spomaleným dodávaním a zvýšenou mierou chýb v celej kódovej základni, nie len
v konkrétnych neriešených položkách.

## Antivzory a úskalia

- **Žiadny viditeľný sledovaný backlog dlhu:** dlh predvolene prehráva
  prioritizačnú súťaž a násobí sa neviditeľne.
- **Vágne nevyčíslené tvrdenia o dlhu:** zriedka obstoja voči konkrétnym
  vyčísleným požiadavkám na funkcie pri plánovaní.
- **Prioritizovanie dlhu podľa veku či hlasnosti zástancu namiesto dopadu:**
  zle nasmeruje obmedzenú kapacitu na nápravu.
- **Žiadna chránená kapacita na nápravu:** dlh sa spláca len reaktívne po kríze
  namiesto bežnej zámernej praxe.
- **Brať každý dlh ako rovnako hodný opravy:** mrhá úsilím na položky s malým
  dopadom, kým položky s vysokou cenou nosenia ostávajú neriešené.
- **Nechávať dlh donekonečna v aktívnom backlogu bez rozhodnutia, že je
  trvalý:** naznačuje budúcu prácu, ktorá sa nikdy neuskutoční, a zahlcuje
  skutočnú prioritizáciu.

## Model zrelosti

- **Úroveň 1, Iniciácia:** O technickom dlhu sa hovorí neformálne bez
  sledovaného backlogu a vyčíslenia; dôsledne prehráva s vývojom funkcií.
- **Úroveň 2, Rozvoj:** Niektoré tímy dlh neformálne sledujú, ale chýba
  dôsledné vyčísľovanie, viditeľnosť naprieč tímami či chránená kapacita na
  nápravu.
- **Úroveň 3, Štandardizácia:** V celej organizácii existuje viditeľný
  vyčíslený backlog dlhu s dôsledne vyhradenou chránenou kapacitou na nápravu.
- **Úroveň 4, Riadenie:** Položky dlhu sú prioritizované podľa zmeraného
  dopadu (cena nosenia spojená s obratom) a trvalo prijatý dlh je výslovne
  zdokumentovaný namiesto toho, aby ostal nejasný.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne merateľné
  zlepšenia dodávania či kvality z cielenej nápravy dlhu a riadenie dlhu je
  bežným dôveryhodným vstupom inžinierskych investičných rozhodnutí popri
  funkciách.

## Námety na diskusiu

1. Ktorá je dnes naša položka dlhu s najvyššou cenou nosenia a vedeli by sme ju vyčísliť?
2. Aké percento kapacity dnes v skutočnosti ide na nápravu dlhu?
3. Ktorú položku dlhu by sme mali výslovne prijať ako trvalú namiesto nejasného státia v backlogu?
4. Rástol, klesal, alebo stál náš backlog dlhu za posledný rok?
5. Čo by odhalilo vyčíslené posúdenie dlhu, čo naše súčasné neformálne povedomie nevidí?

## Hlavné poznatky

- Technický dlh je **zvládnuteľný kompromis, nie hanebné tajomstvo**; vyčíslite
  ho namiesto toho, aby ostal vágnou a večne odsúvanou obavou.
- Pre každú položku **vyčíslite cenu opravy a cenu nosenia**, aby férovo
  súťažila s vývojom funkcií.
- **Prioritizujte podľa dopadu** (cena nosenia spojená s obratom), nie podľa
  veku či hlasnosti presadzovania.
- Vyhraďte **chránenú kapacitu na nápravu** rozhodnutú vopred, pretože dlh
  inak v súťaži položka po položke s funkciami spoľahlivo prehráva.
- **Niektorý dlh výslovne prijmite ako trvalý**, kde cena opravy presahuje cenu
  nosenia, namiesto toho, aby ostal nejasne v aktívnom backlogu.

## Odkazy a ďalšie čítanie

- Cunningham, Ward, "The WyCash Portfolio Management System" (OOPSLA
  experience report, 1992): pôvod metafory technického dlhu.
- *Managing Technical Debt: Reducing Friction in Software Development*, by
  Philippe Kruchten, Robert Nord, and Ipek Ozkaya (komplexné spracovanie
  merania a riadenia technického dlhu).
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (techniky nápravy, z ktorých backlog dlhu nakoniec čerpá).
- *Your Code as a Crime Scene*, by Adam Tornhill (analýza horúcich miest ako
  vstup do prioritizácie dlhu, téma 4.3).
