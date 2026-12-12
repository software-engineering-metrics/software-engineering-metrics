# 2.2 Položky toku: funkcie, chyby, riziká a dlh

## Prehľad a motivácia

**Položka toku** je jednotka práce rámca Flow Framework a každá patrí práve do
jedného zo štyroch typov: **funkcie**, nová obchodná hodnota či schopnosť
dodaná zákazníkovi; **chyby**, opravy kvality pre defekty nájdené
používateľmi či testovaním; **riziká**, práca na bezpečnosti, súlade,
súkromí a správe, ktorá chráni firmu; a **dlh**,
[technický dlh](https://en.wikipedia.org/wiki/Technical_debt), zlepšovanie
architektúry a infraštruktúry, ktorá umožňuje rýchlosť v budúcnosti. Téma 2.1
predstavila rámec, do ktorého tieto štyri kategórie patria; táto téma ide
hlbšie do samotnej taxonómie, pretože kategórie prinášajú hodnotu len vtedy,
keď tím do nich svoju prácu triedi poctivo a dôsledne.

Určujúcou vlastnosťou položiek toku je, že rozdelenie medzi štyri typy je
**hra s nulovým súčtom**: v každom období existuje pevné množstvo
inžinierskej kapacity a každá hodina venovaná funkcii je hodinou, ktorá nejde
na dlh, riziko ani chyby. Nie je to nový fakt o dodávaní softvéru, každý
vedúci inžinierstva vie, že kapacita je konečná, ale väčšina organizácií nemá
dôsledný a poctivý spôsob, ako vidieť skutočné rozdelenie. Rýchlosť šprintov
počíta story pointy bez ohľadu na typ; vypálený backlog vyzerá rovnako, či
za ním stojí nový pokladničný tok alebo tri mesiace nenápadnej bezpečnostnej
nápravy. Položky toku existujú práve na to, aby tento neviditeľný rozpad
zviditeľnili.

Pre veľké tímy táto viditeľnosť mení povahu rozhovoru o zdrojoch. Namiesto
toho, aby vedúci inžinierstva predkladal nevyčíslený argument, že
„potrebujeme viac času na technický dlh“, klasifikácia položiek toku
vyprodukuje skutočné číslo, dlh spotreboval 30 % kapacity minulého štvrťroka,
o ktorom sa dá s obchodnými partnermi diskutovať, obhájiť ho a zámerne ho
upraviť. Podniky s mnohými súbežnými produktovými líniami a štátne úrady
vyvažujúce novú funkcionalitu pre občanov s rizikom starých systémov sa o
tento obhájiteľný, vyčíslený kompromis opierajú oveľa viac než o súkromný a
neformálny pocit, že „na údržbu míňame priveľa času“.

## Kľúčové zásady

- **Každá položka toku patrí práve do jedného typu.** Vynútiť jedinú
  klasifikáciu namiesto zmiešanej či nejednoznačnej je to, vďaka čomu sa
  taxonómia dá použiť na súhrnné vykazovanie.
- **Rozdelenie má nulový súčet, nie je aditívne.** Viac kapacity na funkcie
  je nevyhnutne menej na chyby, riziko a dlh v tom istom období.
- **Univerzálne zdravé rozdelenie neexistuje.** Mladý produkt v rastovej fáze
  sa oprávnene kloní k funkciám; zrelý systém so skutočným technickým rizikom
  sa oprávnene kloní k dlhu a rizikám.
- **Práca na dlhu a rizikách sa bez tejto disciplíny chronicky
  podhlasuje.** Deje sa potichu a rozpúšťa sa vo všeobecných „inžinierskych
  úlohách“, kým ju klasifikácia položiek toku nevynesie na svetlo.
- **Kvalita klasifikácie určuje celú hodnotu taxonómie.** Taxonómia
  uplatňovaná nedôsledne alebo dodatočne obchádzaná vytvára čísla, ktoré
  aktívne zavádzajú namiesto informovania.

## Odporúčania

### Triedte každú položku pri prijatí podľa písomnej definície každého typu

Dohodnite sa na stručnej písomnej definícii toho, čo sa vo vašom kontexte
počíta ako funkcia, chyba, riziko a dlh, a vyžadujte, aby sa každá nová práca
zatriedila podľa tejto definície v okamihu vstupu do hodnotového toku, nie po
dokončení. Vopred dohodnutá definícia odoláva pokušeniu klasifikovať spätne
podľa toho, ako práca napokon vyzerala, a to je presne riziko obchádzania,
ktoré táto téma pomenúva priamo nižšie.

### Rozdelenie toku vykazujte ako trend, nie ako jednu snímku

Rozdelenie jedného obdobia povie menej než trend za niekoľko období.
Ustálený posun k jednému typu, funkcie rastú, kým dlh potichu klesá štvrťrok
za štvrťrokom, je oveľa silnejší signál než číslo ktoréhokoľvek jednotlivého
obdobia a zvyčajne je to vzor, ktorý sa oplatí predložiť zainteresovaným
skôr, než sa stane krízou.

### Cieľové rozdelenie stanovte zámerne s obchodnými partnermi, nie len s inžinierstvom

Spolu s vedením produktu a biznisu rozhodnite, ako vyzerá zdravé rozdelenie
pre súčasnú fázu konkrétneho hodnotového toku, a cieľ pravidelne
prehodnocujte namiesto toho, aby sa posúval sám od seba. Mladý produkt v
rastovej fáze a zrelý systém vo fáze stability majú oprávnene rôzne zdravé
ciele a samotný cieľ má byť dohodnutým obchodným rozhodnutím, nie niečím, čo
si inžinierstvo potichu určí samo.

### Klasifikáciu položiek toku preverujte voči nezávislým dôkazom

Pravidelne porovnávajte rozdelenie toku s metrikami, ktoré nezávisia od
vlastného zatriedenia: mierou uniknutých chýb (téma 5.1), meraním technického
dlhu (téma 4.5) a metrikami riadenia zraniteľností (téma 6.4). Ak chyby alebo
zraniteľnosti rastú, kým podiely položiek „chyby“ a „riziko“ stagnujú či
klesajú, tento nesúlad je najjasnejším signálom, že klasifikácia sa vzdialila
od skutočnosti.

### Osobitne sledujte vzor továrne na funkcie

Keď rozdelenie toku ukazuje, že funkcie štvrťrok za štvrťrokom pohlcujú takmer
celú kapacitu a práca na dlhu a rizikách nikdy nepresiahne symbolický podiel,
tento vzor (niekedy nazývaný „továreň na funkcie“) zvyčajne znamená, že dlh a
riziká hladujú po kapacite, nie že systém naozaj nepotrebuje údržbu. Vzor je
krátkodobo pohodlný a neskôr drahý a napokon sa prejaví ako kríza kvality či
bezpečnosti, ktorá príde bez varovania v grafe rozdelenia toku, pretože
podkladové hromadenie nebolo nikdy vidieť.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadna formálna klasifikácia (všeobecný backlog) | Žiadna procesná réžia | Dlh, riziko a chyby ostávajú neviditeľné; ťažko obhájiť rozhodnutia o zdrojoch |
| Klasifikácia položiek toku so štyrmi typmi | Rozdelenie kapacity robí viditeľným a predmetom dohody | Vyžaduje disciplínu pri prijatí a písomnú dohodnutú definíciu každého typu |
| Jemnejšia klasifikácia (veľa podtypov) | Viac diagnostických detailov | Viac námahy s klasifikáciou; viac čísel na vysvetľovanie |
| Spätná klasifikácia | Ľahšie sa zavádza, netreba meniť proces | Silno vystavená obchádzaniu; klasifikácia sa posúva k tomu, čo vyzerá najlepšie |

Hlavným napätím je **disciplína klasifikácie verzus procesná réžia**.
Štvortypová taxonómia je zámerne hrubá, dosť hrubá na to, aby zatriedenie
trvalo sekundy a nie bolo predmetom sporu, ale táto hrubosť vydrží len vtedy,
ak sa disciplína klasifikácie pri prijatí podľa písomnej definície naozaj
dodržiava. Napätie vyriešte tak, že taxonómiu ponecháte presne takto
jednoduchú, štyri typy a nie viac, a akúkoľvek ďalšiu prísnosť vložíte do
kroku auditu (preverovanie voči nezávislým dôkazom) namiesto zložitejšej
schémy klasifikácie, ktorá pri skutočnej záťaži upadne.

## Otázky na diskusiu s vaším tímom

1. **Keby sme zatriedili všetko, čo náš tím minulý štvrťrok dodal, ako by
   vyzeralo skutočné rozdelenie medzi funkcie, chyby, riziko a dlh a
   prekvapilo by to zainteresované strany?** Väčšina tímov toto cvičenie nikdy
   poctivo neurobila. Skúste ho na skutočných údajoch skôr, než
   predpokladáte, že odpoveď už poznáte.

2. **Máme písomnú dohodnutú definíciu toho, čo sa v našom kontexte počíta ako
   funkcia, dlh a riziko, alebo zatriedenie závisí od toho, kto práve
   ticket označuje?** Neformálna a nedôsledná definícia vytvára čísla, ktoré
   vyzerajú presne, ale medzi obdobiami porovnateľné nie sú.

3. **Posunulo sa naše rozdelenie toku niekedy sústavne k jednému typu bez
   toho, aby o tom niekto zámerne rozhodol?** Pomalý posun sa obdobie po
   období ľahko prehliadne, ale na trende je zjavný. Ak máte údaje za
   niekoľko období, vytiahnite ich a poctivo tento vzor hľadajte.

4. **Ako by vyzeralo zdravé rozdelenie toku pre súčasnú fázu nášho produktu a
   dohodli sme tento cieľ s obchodnými partnermi?** Väčšina organizácií cieľ
   nikdy výslovne neurčila, takže neexistuje spoločný základ na to, aby si
   niekto všimol, keď sa skutočné rozdelenie od neho vzdiali.

5. **Zodpovedá naše rozdelenie toku nezávislým dôkazom, napríklad miere
   uniknutých chýb či počtu otvorených zraniteľností, alebo tu je nesúlad na
   preskúmanie?** Nesúlad je najjasnejším znakom, že sa klasifikácia
   vzdialila od toho, čím práca skutočne je.

6. **Mohol by niekto v tíme pod tlakom na dodanie potichu preznačiť položku
   dlhu či rizika na funkciu a všimli by sme si to dnes?** Je to hlavné
   riziko obchádzania tejto témy vyslovené priamo. Prediskutujte, či by to váš
   súčasný proces skutočne zachytil, nielen či by to niekto zámerne urobil.

## Pohľad podľa sektorov

**Startup.** Formálna klasifikácia sa často zdá réžiou, keď celý tím vie, na
čom kto pracuje. Užitočné minimum v tomto rozsahu je nahlas pomenovať štyri
kategórie pri plánovaní, aby sa práca na dlhu a rizikách potichu
neodsúvala zakaždým, keď termín funkcie vytvorí tlak, čo sa zle znásobuje,
keď rastie kódová báza aj tím.

**Malá firma.** Na zachytenie typu položky toku stačí jedno vlastné pole či
štítok v existujúcom nástroji bez vyhradenej investície do nástrojov.
Disciplína dôslednej klasifikácie pri prijatí má oveľa väčší význam než
akákoľvek prepracovanosť nástrojov.

**Podnik.** Práve tu klasifikácia položiek toku zarába svoju hodnotu v
rozsahu, pretože veľká organizácia s mnohými súbežnými hodnotovými tokmi nemá
iný spoľahlivý súhrnný spôsob, ako vidieť rozdelenie kapacity medzi funkcie,
chyby, riziko a dlh. Investujte do klasifikácie prepojenej s nástrojmi a do
pravidelného preverovania voči nezávislým dôkazom; ručná a náhodná
klasifikácia skutočný organizačný rozsah neprežije.

**Štát.** Rozdelenie toku dáva technologickému lídrovi vo verejnom sektore
obhájiteľnú a vyčíslenú odpoveď na otázku, prečo sa nedodáva viac nových
funkcií pre občanov, keď poctivou odpoveďou je, že rizikové a dlhové bremeno
starého systému spotrebúva oprávnený a skutočný podiel kapacity. Výslovne
dohodnutý kompromis namiesto tichého vstrebávania zvyčajne buduje s dozornými
orgánmi viac dôvery než nevyčíslený poukaz na „technickú nevyhnutnosť“.

## Príklady

**Podnik.** Tím e-commerce platformy veľkej maloobchodnej firmy veril podľa
rýchlosti šprintov, že dodáva stabilný objem funkcií. Prvá poctivá
klasifikácia položiek toku ukázala, že „funkcie“ tvoria len 40 % dokončenej
práce a dlh, z veľkej časti viazaný na starnúci pokladničný systém,
spotrebúva takmer tretinu kapacity bez toho, aby sa tak niekedy predtým v
akomkoľvek výkaze nazval. Predloženie tohto rozdelenia vedeniu produktu spolu
s rastúcou mierou uniknutých chýb, ktorá dlhové bremeno potvrdzovala,
zabezpečilo vyhradený rozpočet na modernizáciu, o ktorý tím dva roky márne
žiadal iba kvalitatívnymi argumentmi.

**Štát.** Tím digitálnych vodičských preukazov štátneho úradu motorových
vozidiel po verejnom výpadku, ktorý pritiahol pozornosť k stabilite
podkladového systému, po prvýkrát zatriedil svoj backlog. Cvičenie ukázalo,
že práca na „rizikách“, najmä bezpečnostné záplaty opakovane odsúvané v
prospech viditeľných funkcií pre občanov, klesla za predchádzajúci rok pod
5 % kapacity, čo v štandardnom vykazovaní tímu nikdy nebolo vidieť. Vedenie
úradu na základe zistenia zaviedlo minimálny podiel práce na rizikách do
budúcnosti, opretý o údaje o rozdelení toku a nie len o všeobecné vyhlásenie
politiky.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom klasifikácie položiek toku je obhájiteľný a vyčíslený základ pre
rozhodnutia o zdrojoch, o ktorých sa predtým argumentovalo kvalitatívne a
často sa prehrávalo v prospech práce, ktorú zainteresovaní videli najviac.
Maloobchodný príklad vyššie, získanie rozpočtu na modernizáciu pomocou
skutočných údajov o kapacite namiesto všeobecnej žiadosti, je vzor, ktorý
táto disciplína spoľahlivo prináša: konkrétne číslo sa odmietne oveľa ťažšie
než všeobecný dojem, že „potrebujeme viac času na údržbu“.

Po dohodnutí taxonómie a definícií sú celkové náklady vlastníctva nízke:
klasifikácia pridá pri prijatí sekundy, nie zmysluplné procesné zaťaženie, a
integrácia nástrojov na jej sledovanie je zvyčajne jediné vlastné pole či
štítok. Skutočným priebežným nákladom je disciplína udržiavania poctivej
klasifikácie pod tlakom na dodanie, a preto pravidelné preverovanie voči
nezávislým dôkazom záleží rovnako ako úvodné zavedenie.

## Antivzory a úskalia

- **Klasifikovanie práce spätne, keď je výsledok známy:** vektor obchádzania
  v jadre tejto témy. Pod tlakom na dodanie môže tím potichu dodatočne
  označiť prácu na dlhu či riziku za funkciu alebo nejednoznačnú položku
  zaokrúhliť k typu, ktorý v grafe rozdelenia vyzerá lepšie, bez toho, aby
  ktorékoľvek rozhodnutie samo o sebe vyzeralo nepoctivo. Ochrannou metrikou
  je klasifikácia pri prijatí podľa písomnej definície spojená s pravidelnými
  auditmi porovnávajúcimi rozdelenie toku s nezávislými dôkazmi, ako je miera
  uniknutých chýb (téma 5.1) a metriky zraniteľností (téma 6.4), rovnakou
  disciplínou auditu voči nezávislým dôkazom, akú téma 1.2 žiada pre každú
  metriku v tejto knihe.
- **Nechať funkcie sústavne pohlcovať takmer celú kapacitu (továreň na
  funkcie):** potichu vyhladuje prácu na dlhu a rizikách, kým sa neprejaví
  ako kríza.
- **Brať rozdelenie jedného obdobia ako celý obraz:** prehliadne pomalý
  kumulatívny posun, ktorý pohľad na trend jasne odhalí.
- **Stanoviť cieľové rozdelenie bez obchodných partnerov:** premárni hlavnú
  hodnotu rámca, spoločné a dohodnuté chápanie kompromisu.
- **Používať nedôslednú či nezdokumentovanú definíciu typov:** vytvára čísla,
  ktoré vyzerajú presne, ale v čase porovnateľné nie sú.
- **Prekomplikovať taxonómiu množstvom podtypov:** pridá réžiu klasifikácie,
  ktorá rozrušuje disciplínu bez primeraného prínosu poznania.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Práca sa sleduje všeobecne bez klasifikácie
  položiek toku; práca na dlhu a rizikách je vo vykazovaní neviditeľná.
- **Úroveň 2, Rozvoj:** Niektoré tímy klasifikujú položky toku neformálne,
  ale definície sú nedôsledné a klasifikácia sa často robí spätne.
- **Úroveň 3, Štandardizácia:** Všetky tímy klasifikujú pri prijatí podľa
  spoločnej písomnej definície a rozdelenie toku sa sleduje ako trend.
- **Úroveň 4, Riadenie:** Rozdelenie toku sa pravidelne preveruje voči
  nezávislým dôkazom a cieľové rozdelenia sa stanovujú zámerne s obchodnými
  partnermi.
- **Úroveň 5, Orchestrácia:** Údaje o položkách toku priamo formujú
  rozhodnutia o zdrojoch a investíciách v celej organizácii a vedenie vie
  ukázať konkrétne rozhodnutia prijaté preto, že klasifikácia zviditeľnila
  dovtedy skrytý kompromis.

## Námety na diskusiu

1. Čo by ukázalo poctivé rozdelenie položiek toku za prácu minulého štvrťroka a prekvapilo by to niekoho?
2. Máme pre každý zo štyroch typov položiek toku písomnú definíciu, alebo zatriedenie závisí od toho, kto prácu označuje?
3. Posunulo sa naše rozdelenie toku niekedy k jednému typu bez zámerného rozhodnutia?
4. Voči akým nezávislým dôkazom by sme dnes mohli preveriť naše rozdelenie toku?

## Hlavné poznatky

- **Položka toku** patrí práve do jedného zo štyroch typov, funkcie, chyby,
  riziká alebo dlh, a rozdelenie kapacity medzi ne má **nulový súčet**.
- **Univerzálne zdravé rozdelenie neexistuje**; správna zmes závisí od fázy
  produktu a mala by byť zámerným, s obchodnými partnermi dohodnutým cieľom.
- Hlavným vektorom obchádzania je **spätná klasifikácia**, tiché preznačenie
  dlhu či rizika na funkciu; ochranou je klasifikácia pri prijatí plus
  pravidelné audity voči nezávislým dôkazom.
- Osobitne sledujte **vzor továrne na funkcie**, keď funkcie sústavne
  pohlcujú takmer celú kapacitu a vyhladujú dlh a riziká, kým sa neprejavia
  ako kríza.
- Rozdelenie toku je najcennejšie ako **trend** a najväčší prínos má jeho
  priame zdieľanie s obchodnými zainteresovanými.

## Odkazy a ďalšie čítanie

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
