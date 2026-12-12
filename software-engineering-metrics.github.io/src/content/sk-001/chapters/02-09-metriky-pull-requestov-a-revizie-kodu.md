# 2.9 Metriky pull requestov a revízie kódu

## Prehľad a motivácia

[Revízia kódu](https://en.wikipedia.org/wiki/Code_review) je zvyčajne najväčším jednotlivým zdrojom čakacieho času v
rozpade cycle time z témy 2.6 a je to zároveň etapa, ktorú má tím na
zlepšenie najpriamejšie vo vlastných rukách, na rozdiel od spoločného úzkeho
hrdla platformy či vonkajšej závislosti. Táto téma preberá konkrétne metriky,
ktoré žijú vnútri etapy revízie: čas do prvej revízie, veľkosť pull requestu,
počet kôl revízie a rozdelenie záťaže recenzentov, a ako ich použiť na
zrýchlenie revízie bez obetovania skutočného prínosu pre kvalitu, ktorý má
revízia prinášať.

Riziko, voči ktorému je táto téma najostražitejšia, kniha doteraz priamo
nepreberala: optimalizácia rýchlosti revízie môže pri neopatrnom postupe
potichu rozrušiť kvalitu revízie. Tím, ktorý skráti čas do prvej revízie na
polovicu tým, že všetko schvaľuje bez čítania, zlepšil metriku a zničil
skutočnú hodnotu praxe. Každé odporúčanie v tejto téme je napísané s týmto
kompromisom na očiach, pretože metriky pull requestov patria v knihe k
najľahšie obchádzateľným spôsobom, ktorý vyzerá na dashboarde dobre a kódovú
bázu merateľne zhoršuje.

Pre veľké tímy metriky revízie odhaľujú problémy s rozdelením záťaže, ktoré
sú inak neviditeľné: malý počet skúsených inžinierov, ktorí nesú neúmerný
podiel revízií, konkrétny tím či oblasť kódu, kde sa revízie sústavne
zasekávajú, alebo vzor priveľkých pull requestov, pri ktorých je dôkladná
revízia prakticky nemožná bez ohľadu na starostlivosť recenzenta. Tieto vzory
sa v rozsahu znásobujú oveľa viac než v malom tíme, kde nerovnováhu každý vidí
priamo bez metriky.

## Kľúčové zásady

- **Čas do prvej revízie je zvyčajne najväčšou pákou, nie samotná dôkladnosť
  revízie.** Väčšina zdržania vzniká tým, že pull request čaká na pohľad, nie
  tým, že rozhovor o revízii trvá dlho, keď sa začne.
- **Menšie pull requesty sa revidujú nielen rýchlejšie, ale aj dôkladnejšie.**
  Veľkosť je pákou na rýchlosť aj kvalitu súčasne.
- **Rýchlosť a kvalita revízie si nemusia automaticky protirečiť, ale dajú sa
  neopatrne vymeniť.** Proti takej výmene sa výslovne chráňte.
- **Nerovnováha záťaže recenzentov je bežná a bez metriky zvyčajne
  neviditeľná.** Malý počet ľudí často nesie neúmerný podiel.
- **Tieto metriky sú vystavené riziku schvaľovania bez čítania.** Rýchle
  schválenie bez skutočného preskúmania marí celý zmysel revízie.

## Odporúčania

### Ako hlavnú metriku rýchlosti sledujte čas do prvej revízie

Merajte interval od otvorenia pull requestu po prvý vecný komentár alebo
schválenie recenzenta, inštrumentovaný automaticky z platformy správy verzií.
Zvyčajne je to dominantný zdroj čakania v etape revízie (téma 2.5, téma 2.6)
a jeho zlepšenie, jasnejšími pravidlami prideľovania revízií, praxou
upozorňovania alebo vyhradenými časovými blokmi na revíziu, typicky prináša
najväčšie jednotlivé zlepšenie celkového cycle time, aké má tím k dispozícii.

### Sledujte veľkosť pull requestov a aktívne podporujte menšie zmeny

Merajte zmenené riadky či dotknuté súbory na pull request a pretrvávajúco
veľký medián berte ako signál, ktorý stojí za priame riešenie. Menšie pull
requesty sa revidujú rýchlejšie, dôkladnejšie (recenzent si naozaj udrží celú
zmenu v hlave) a ľahšie sa vrátia, ak sa niečo pokazí, čo priamo nadväzuje na
zásadu veľkosti dávky za frekvenciou nasadzovania v téme 2.10. Všade, kde to
práca dovolí, povzbudzujte rozdelenie veľkých zmien na postupnosť menších,
samostatne revidovateľných pull requestov.

### Rozdelenie záťaže recenzentov monitorujte výslovne

Sledujte počet dokončených revízií na osobu v posuvnom okne a osobitne
dávajte pozor na to, či neúmerný podiel nesie malý počet ľudí. Tento vzor je
bežný, často dopadá na najskúsenejších či najdôveryhodnejších inžinierov a
vytvára úzke hrdlo (ich dostupnosť je stropom priepustnosti revízií celého
tímu) aj riziko vyhorenia (metriky pohody rozoberá podrobnejšie téma 3.2).
Zodpovednosť za revízie zámerne striedajte, namiesto toho, aby sa samovoľne
sústreďovala u toho, kto odpovedá najrýchlejšie.

### Výslovne sa chráňte pred rizikom schvaľovania bez čítania

Čas do prvej revízie spárujte so signálom kvality: mierou chýb či incidentov
vystopovaných k zmenám schváleným bez jediného komentára, alebo mierou opráv
po zlúčení potrebných pri nedávno revidovanom kóde. Tím, ktorý zrýchli revíziu
schvaľovaním bez skutočného preskúmania, by mal vidieť zhoršenie tejto
ochrannej metriky, čo je presne zásada párovania z témy 1.2 uplatnená na túto
rodinu metrík. Nikdy sa nenaháňajte za rýchlosťou revízie bez tejto
protimetriky na očiach.

### Počet kôl revízie používajte na odhalenie trenia, nie na posudzovanie ľudí

Počet kôl revízie, ktorými pull request prejde pred zlúčením, môže signalizovať
skutočné trenie, nejasné požiadavky, nesúhlas o prístupe, nekonzistentné
očakávania štýlu, čo stojí za skúmanie na úrovni procesu. Nepoužívajte toto
číslo na priame hodnotenie jednotlivých autorov či recenzentov; vysoký počet
kôl je častejšie systémový či komunikačný signál než osobný a brať ho ako
individuálny scorecard riskuje presne ten hodnotiaci posun, pred ktorým varuje
téma 1.1.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Optimalizácia čisto na čas do prvej revízie | Rýchly a jasný signál, ľahko sa inštrumentuje | Bez ochrany môže motivovať povrchnú revíziu bez čítania |
| Optimalizácia čisto na zmenšenie pull requestov | Zlepšuje rýchlosť aj dôkladnosť súčasne | Nie každá práca sa čisto delí na malé prírastky |
| Rovnomerné striedanie záťaže revízií | Znižuje úzke hrdlo a riziko vyhorenia | Môže spomaliť revíziu špecializovaného, ťažko revidovateľného kódu vyžadujúceho konkrétnu odbornosť |
| Sústredenie revízií u skúsených inžinierov | Hlboká odbornosť uplatňovaná dôsledne | Časom vytvára úzke hrdlo a riziko vyhorenia |

Hlavným napätím je **rýchlosť verzus hĺbka preskúmania**. Každá technika tejto
témy na zrýchlenie revízie, rýchlejšia prvá odozva, menšie pull requesty,
rozloženejšia záťaž recenzentov, nesie určité riziko, že sa skutočné
preskúmanie vymení, ak sa ide bez ochrannej metriky kvality, ktorú táto téma
odporúča. Napätie vyriešte tak, že každú metriku rýchlosti spárujete so
signálom kvality sledovaným za to isté obdobie, aby tím dokázal odlíšiť
skutočné zlepšenie procesu od potichu sa rozrušujúceho štandardu revízie.

## Otázky na diskusiu s vaším tímom

1. **Aký je náš skutočný čas do prvej revízie a koľko z celkového cycle time
   spotrebuje etapa revízie?** Vytiahnite skutočné číslo, nespoliehajte sa na
   dojem; čakanie na revíziu býva väčšie, než tímy predpokladajú, práve preto,
   že čas strávený čakaním sa ľahko podcení oproti aktívnej práci.

2. **Aká je naša mediánová veľkosť pull requestu a o koľko by sa naše
   zdržanie pri revízii zmenšilo, keby klesla?** Veľké pull requesty sa
   revidujú pomalšie a pravdepodobnejšie povrchne jednoducho preto, že
   recenzent si celú vec naraz v hlave neudrží. Pozrite sa na skutočné
   rozdelenie veľkostí, nie len na medián.

3. **Je záťaž revízií sústredená u malého počtu ľudí a čo by sa stalo s
   priepustnosťou revízií, keby jeden z nich dva týždne nebol dostupný?** Táto
   otázka vynesie na svetlo riziko úzkeho hrdla aj vyhorenia naraz.
   Vytiahnite skutočné údaje o záťaži recenzentov namiesto spoliehania sa na
   dojem.

4. **Zlepšili sme niekedy metriku rýchlosti revízie spôsobom, ktorý po
   zamyslení znížil skutočné preskúmanie?** Buďte úprimní; presne toto je
   riziko schvaľovania bez čítania, ktoré táto téma pomenúva, a ľahko sa doň
   skĺzne bez akéhokoľvek zámerného rozhodnutia.

5. **Čo u nás zvyčajne signalizuje vysoký počet kôl revízie: skutočný
   nesúhlas, nejasné požiadavky alebo nekonzistentné očakávania štýlu?**
   Pozrite sa na vzorku pull requestov s nezvyčajne vysokým počtom kôl a
   diagnostikujte skutočný vzor namiesto predpokladu, že vrhá zlé svetlo na
   autora alebo recenzenta.

6. **Máme k metrikám rýchlosti revízie spárovanú ochrannú metriku kvality,
   alebo sledujeme rýchlosť izolovane?** Ak je poctivá odpoveď, že taká
   ochrana neexistuje, je to medzera, ktorú sa oplatí zaplniť skôr, než budete
   rýchlosť revízie ďalej tlačiť, podľa zásady párovania z témy 1.2.

## Pohľad podľa sektorov

**Startup.** Revízia je pri malom tíme často predvolene rýchla, niekedy až
príliš rýchla, jediný schvaľujúci s minimom preskúmania, pretože všetci všetkým
dôverujú. Riziko, na ktoré si treba dať pozor pri raste tímu, je, že kvalita
revízie neškáluje s veľkosťou tímu, pretože neformálna dôvera, ktorá fungovala
piatim inžinierom, nefunguje automaticky päťdesiatim.

**Malá firma.** Väčšina platforiem správy verzií vykazuje čas do zlúčenia a
počty revízií už v základe; použite ich namiesto budovania vlastnej
inštrumentácie. Hlavnou disciplínou, ktorú sa oplatí prijať, je jednoducho si
všimnúť, či sa záťaž revízií s rastom tímu potichu nesústredila na jedného či
dvoch ľudí.

**Podnik.** Nerovnováha záťaže recenzentov a úzke hrdlá špecializovaných
znalostí sú tu obzvlášť časté, keď hlboká odbornosť v kritickom systéme môže
sústrediť zodpovednosť za revízie do malej skupiny bez ohľadu na veľkosť tímu.
Investujte do zámerného zdieľania znalostí a striedania recenzentov, aby sa
odbornosť rozšírila a znížilo sa úzke hrdlo aj riziko, že odbornosť žije v
príliš málo ľuďoch.

**Štát.** Procesy revízie tu často nesú popri cieľoch kvality aj váhu súladu,
čo môže zo svojej podstaty zväčšovať pull requesty a spomaľovať revízie. Kde
skutočné požiadavky súladu vyžadujú dôkladnú revíziu, sústreďte zlepšovanie na
skrátenie čakania (rýchlejšie prideľovanie revízií, jasnejšie triedenie),
namiesto znižovania skutočnej hĺbky revízie, a ak preskúmanie musí z
regulačných dôvodov ostať náročné, tento kompromis výslovne zdokumentujte.

## Príklady

**Podnik.** Inžinierska organizácia firmy v oblasti kybernetickej bezpečnosti
zistila, že hŕstka hlavných inžinierov dokončuje vyše 40 % všetkých revízií
kódu v dvestočlennej organizácii, nerovnováha, ktorú nikto priamo nezmeral,
kým sa údaje o záťaži recenzentov nevytiahli. Toto sústredenie bolo úzkym
hrdlom, pretože dostupnosť týchto inžinierov bola stropom priepustnosti
revízií celej organizácie, a zároveň rizikom vyhorenia, ktoré samostatne
upozornil prieskum angažovanosti (téma 3.2). Organizácia zaviedla
štruktúrovaný program striedania revízií spolu s cielenými sedeniami na
zdieľanie znalostí a do dvoch štvrťrokov sa záťaž rozložila na oveľa širšiu
skupinu, pričom čas do prvej revízie sa zlepšil ako priamy vedľajší účinok
odstráneného úzkeho hrdla.

**Štát.** Inžiniersky tím daňového úradu, pod tlakom zrýchliť dodávanie,
stanovil cieľ znížiť čas do prvej revízie na polovicu. Do štvrťroka cieľ
dosiahol, ale následný audit kvality zistil prudký nárast pull requestov na
opravu chýb po zlúčení sústredený v zmenách schválených jediným stručným
komentárom. Náprava tímu spárovala cieľ rýchlosti s výslovnou ochrannou
metrikou kvality, mierou opráv po zlúčení potrebných do dvoch týždňov od
revízie, a preškolila tím v tom, čo vecná revízia vlastne vyžaduje, čím obnovila
skutočné preskúmanie a ponechala väčšinu zrýchlenia, ktoré pochádzalo z
lepšieho prideľovania revízií a menších pull requestov.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dobre riadených metrík revízie je rýchlejšie dodávanie bez
obetovania kvality, čo je zriedkavá kombinácia: väčšina zlepšení dodávania
niekde vymieňa rýchlosť za riziko, ale zlepšenia v etape revízie, menšie pull
requesty, lepšie rozdelenie záťaže, rýchlejšia prvá odozva, ak sa robia s
ochrannou metrikou kvality, ktorú táto téma odporúča, skutočne zlepšujú oboje
súčasne. Príklad z kybernetickej bezpečnosti vyššie je typický: odstránenie
úzkeho hrdla zlepšilo rýchlosť a samotná kvalita revízie sa, ak vôbec,
zlepšila, keď sa odbornosť rozšírila.

Celkové náklady vlastníctva sú nízke: väčšina týchto metrík pochádza priamo z
existujúcich údajov platformy správy verzií s minimom dodatočnej
inštrumentácie a procesné zmeny, na ktoré ukazujú, striedanie revízií,
podpora menších pull requestov, stoja najmä disciplínu, nie investíciu do
nástrojov.

## Antivzory a úskalia

- **Optimalizácia času do prvej revízie bez spárovanej ochrannej metriky
  kvality:** pozýva k schvaľovaniu bez čítania, ktoré marí zmysel revízie.
- **Ignorovanie sústredenia záťaže recenzentov:** vytvára úzke hrdlo aj riziko
  vyhorenia, ktoré ostáva neviditeľné, kým sa nezmeria.
- **Brať počet kôl revízie ako individuálny scorecard:** častejšie je to
  systémový či komunikačný signál než osobný.
- **Prijímanie sústavne veľkých pull requestov ako nevyhnutnosti:** väčšina
  veľkých zmien sa dá rozdeliť viac, než tímy spočiatku predpokladajú.
- **Uplatňovanie rovnakej hĺbky revízie bez ohľadu na riziko zmeny:** plytvá
  preskúmaním na nízkorizikové zmeny a môže nedostatočne preskúmať
  vysokorizikové.
- **Meranie rýchlosti revízie bez kontroly, či popri tom neklesá skutočné
  preskúmanie:** najčastejší spôsob, ako sa táto rodina metrík neúmyselne
  obchádza.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky revízie sa nesledujú; rozdelenie záťaže
  revízií a veľkosť pull requestov sú neviditeľné.
- **Úroveň 2, Rozvoj:** Z predvolieb platformy existujú niektoré údaje o
  rýchlosti revízie, ale chýba ochranná metrika kvality a aktívne riadenie
  záťaže recenzentov.
- **Úroveň 3, Štandardizácia:** Čas do prvej revízie, veľkosť pull requestov a
  záťaž recenzentov sa sledujú dôsledne s výslovnou ochrannou metrikou kvality
  spárovanou so zlepšeniami rýchlosti.
- **Úroveň 4, Riadenie:** Záťaž recenzentov sa aktívne vyvažuje striedaním a
  zdieľaním znalostí; vzory počtu kôl sa skúmajú na úrovni procesu, nie
  jednotlivca.
- **Úroveň 5, Orchestrácia:** Metriky etapy revízie priamo formujú investície
  do procesu a organizácia vie preukázať súčasné zlepšenie rýchlosti revízie aj
  výsledkov kvality viazaných na revíziu za dlhšie obdobie.

## Námety na diskusiu

1. Aký je náš súčasný mediánový čas do prvej revízie a kam ten čas skutočne ide?
2. Je naša záťaž revízií sústredená u malého počtu ľudí a aké je riziko, ak jeden nebude dostupný?
3. Zlepšili sme niekedy rýchlosť revízie na úkor skutočného preskúmania, hoci neúmyselne?
4. Aká je naša mediánová veľkosť pull requestu a o koľko menšia by realisticky mohla byť väčšina zmien?
5. Berieme vysoký počet kôl revízie ako systémový signál alebo ako hodnotenie jednotlivca?

## Hlavné poznatky

- **Čas do prvej revízie** je zvyčajne najväčšou jednotlivou pákou v etape
  revízie, väčšou než samotná dĺžka rozhovoru o revízii.
- **Menšie pull requesty** zlepšujú rýchlosť aj dôkladnosť revízie súčasne.
- **Nerovnováha záťaže recenzentov** je bežná a bez priameho merania zvyčajne
  neviditeľná; vytvára úzke hrdlo aj riziko vyhorenia.
- Každú metriku rýchlosti revízie spárujte s výslovnou **ochrannou metrikou
  kvality**, ktorá zachytí riziko schvaľovania bez čítania, na ktoré je táto
  rodina metrík obzvlášť náchylná.
- **Počet kôl revízie** používajte na diagnostiku trenia na úrovni systému, nie
  na posudzovanie jednotlivých autorov či recenzentov.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (praktiky revízie kódu a ich vzťah k výkonnosti
  dodávania).
- Výskum *Modern Code Review* autorov Alberta Bacchelliho a Christiana Birda
  (empirická štúdia praktík revízie kódu vo veľkom rozsahu).
- *Peer Reviews in Software: A Practical Guide*, by Karl E. Wiegers (návrh
  procesu revízie a jeho kompromisy).
- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (uvažovanie o veľkosti dávky uplatnené na veľkosť pull requestov).
