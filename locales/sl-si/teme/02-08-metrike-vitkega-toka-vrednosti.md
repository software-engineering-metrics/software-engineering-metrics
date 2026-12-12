# 2.8 Metrike vitkega toka vrednosti

## Pregled in motivacija

Vsaka metrika, ki jo je ta del doslej obravnaval, čas toka, obremenitev toka,
cycle time, izkoriščenost, izhaja iz veliko starejšega nabora orodij: petih
izhodiščnih meritev klasičnega **[vitkega](https://en.wikipedia.org/wiki/Lean_manufacturing)**
mapiranja toka vrednosti, razvitega v Toyoti in posplošenega na proizvodnjo,
operacije in storitve dolgo preden ga je sprejelo programje. **Lead time (LT)**
je skupni čas po uri od trenutka, ko je delo zahtevano, do dostave. **Čas
obdelave (PT)** je dejanski praktični čas dela na eni enoti. **Cycle time (CT)**
je povprečni čas, potreben za dokončanje enega vozlišča ali faze v toku. **Odstotek
popolnega in točnega (%C/A)** je delež enot, ki jih ekipa naprej po toku lahko
obdela brez predelave. **Takt** je najdaljši sprejemljivi čas za dokončanje enote,
da se čisto ujema s povpraševanjem strank.

Ta tema obstaja, ker programsko inženirstvo teh idej ni izumilo, temveč si jih je
sposodilo, in sposojanje je včasih iste besede uporabilo za nekoliko različne
stvari. Cycle time te knjige (tema 2.6) meri prav inženirske stopnje spremembe,
kodiranje, pregled, test, uvedbo, klasični CT vitkosti pa je splošnejši
»povprečni čas na vozlišče« za katerikoli postopek. Čas toka (tema 2.4) je ime te
knjige za to, kar vitkost imenuje lead time. Poznavanje preslikave šteje, ker
bo bralec iz ozadja vitke metodologije Six Sigma, pogostega v proizvodnji,
logistiki, zdravstvu in javni upravi, uporabljal prav te izraze z izvirnimi
pomeni, programska ekipa, ki istega jezika ne govori, pa izgubi preprost, z
dokazi podprt most do kolegov zunaj inženirstva.

Za velike ekipe je %C/A najbolj premalo uporabljena metrika te teme. Zajame nekaj,
česar metriki toka iz tem 2.3 in 2.4 ne: koliko tega, kar stopnja proizvede, je
naslednja dejansko lahko uporabila brez vračanja. Zmnožen po vseh stopnjah toka
vrednosti, pojem, ki ga proizvodnja imenuje **kumulativni izkoristek pretočnosti**
(rolled throughput yield), %C/A razkrije, kako se predelava neopazno kopiči po
predajah, vzorec, ki so mu posebej podvržena velika podjetja z dolgimi
večekipnimi cevovodi in javni programi z več vrati odobritve in ga redko merijo
neposredno.

## Ključna načela

- **Teh pet metrik je starejših od programja in splošnejših od njega.** So skupni
  besednjak, ki ga deležnik, izurjen v vitki metodologiji Six Sigma, pogost v
  velikih podjetjih in javni upravi, že tekoče govori.
- **Trk terminologije je resničen in ga je vredno izrecno imenovati.** Cycle time
  te knjige (tema 2.6) in klasični CT vitkosti sta sorodna, a nista enaka;
  preslikavo dokumentirajte, da medfunkcijski pogovori ne tečejo drug mimo
  drugega.
- **%C/A je treba zmnožiti po vseh stopnjah, ne izmeriti enkrat na koncu.**
  Predelava, vnesena zgodaj in ujeta pozno, je metriki, merjeni le ob končni
  dostavi, nevidna.
- **Takt preoblikuje načrtovanje zmogljivosti okoli povpraševanja, ne truda.**
  Vprašanje se premakne od »kako hitro lahko gremo« k »kako hitro moramo iti«,
  kar se neposredno veže na izkoriščenost (tema 2.7) in obremenitev toka (tema
  2.4).
- **To so diagnostične metrike, ne ničevne.** Vsaka obstaja, da odgovori na
  konkretno operativno vprašanje, ne da bi dala impresivno številko za ploščo.

## Priporočila

### Pred sprejemom programsko specifičnega okvira zarišite tok vrednosti z vsemi petimi vitkimi metrikami

Za reprezentativen vzorec dela v vašem toku vrednosti izračunajte lead time, čas
obdelave, cycle time, %C/A in takt, preden nadenj položite metriki okvira Flow
(temi 2.3 in 2.4). To vam da izhodišče, ki ga vsak deležnik, domač v vitki
metodologiji, takoj razume, in pogosto razkrije isto prevlado čakalnega časa, ki
jo opisuje tema 2.5, izraženo v besednjaku, ki je starejši in trajnejši od
kateregakoli programskega okvira.

### Odstotek popolnega in točnega zmnožite multiplikativno po vseh stopnjah

%C/A izmerite v vsaki stopnji posebej, nato odstotke stopenj zmnožite, da
dobite kumulativni izkoristek toka vrednosti. Tri stopnje, vsaka po 90 %
popolnega in točnega, se skupaj zmnožijo na približno 73 %, kar ni podobno
poročilu nobene posamezne stopnje in je navadno poštenejše. Ta en izračun je
najhitrejši način, da razkrijete, koliko predelave večstopenjski cevovod res
vsrkava.

### Takt izrecno določite iz resničnih podatkov o povpraševanju, ne iz zmogljivosti

Takt izračunajte kot razpoložljivi delovni čas, deljen s povpraševanjem strank v
tem obdobju, namenoma neodvisno od tega, kako hitro ekipa danes dejansko lahko
dela. Izmerjeni čas obdelave in cycle time primerjajte s to številko: čas
obdelave udobno pod taktom kaže zdravo rezervo, cycle time nad taktom pa je
konkreten, kvantificiran dokaz primanjkljaja zmogljivosti, ne le občutek, da
zaostajamo.

### Dokumentirajte preslikavo med vitkimi izrazi in besednjakom te knjige

Kjer organizacija že vodi vitki program Six Sigma zunaj programja ali inženirstvo
poroča vodstvu, domačemu v tem besednjaku, preslikavo izrecno zapišite v listino
metrik (tema 1.4): čas toka te knjige je vitki lead time, cycle time te knjige
(tema 2.6) je posebna uporaba splošnejšega vitkega CT, aktivni čas te knjige
(tema 2.5) pa je vitki čas obdelave. Ta en dokument prepreči ponavljajoč se,
malovreden spor o tem, čigave številke so »prave«.

### %C/A uporabite kot varovalo ob hitrosti toka, ne kot nadomestilo

Kumulativni izkoristek parite s hitrostjo toka (tema 2.3) na isti način, kot ta
knjiga vsako hitrostno metriko pari s stabilnostnim varovalom. Rastoče število
elementov ob padajočem kumulativnem %C/A pomeni, da tok vrednosti dostavlja več
enot, ki vse bolj potrebujejo poznejšo predelavo, natanko vzorec hitrosti brez
kakovosti, pred katerim tema 1.2 opozarja vsako družino metrik.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Samo klasične vitke metrike (LT, PT, CT, %C/A, takt) | Univerzalen besednjak; deluje za programske in neprogramske ekipe | Niso programsko specifične; inženirske stopnje potrebujejo prevod |
| Samo metrike okvira Flow (temi 2.3, 2.4) | Zgrajene za programske tokove vrednosti in vidnost vrst elementov | Deležnikom, izurjenim v Six Sigma, zunaj inženirstva neznane |
| Oboje z dokumentirano preslikavo | Govori oba besednjaka; najmočnejši medfunkcijski most | Zahteva vnaprejšnjo disciplino zapisa in ažurnosti preslikave |
| %C/A merjen le ob končni dostavi | Preprosto, ena številka | Skrije predelavo, vneseno in ujeto prej v toku |

Osrednja napetost je **univerzalnost proti specifičnosti**. Klasične vitke metrike
so takoj berljive vsakomur z izkušnjami v proizvodnji, operacijah ali Six Sigma,
a niso bile zasnovane za posebne stopnje programja, pregled kode, avtomatizirano
testiranje, odobritev uvedbe. Napetost razrešite z vitkimi metrikami kot skupnim
izhodiščnim besednjakom za medfunkcijske in vodstvene pogovore, z metrikami okvira
Flow (temi 2.3 in 2.4) pa za programsko specifično diagnostično delo inženirskih
ekip iz dneva v dan.

## Vprašanja za razpravo z ekipo

1. **Bi lahko danes izračunali vseh pet klasičnih vitkih metrik za naš tok
   vrednosti ali imamo le nekatere?** Večina programskih ekip ima ustreznike časa
   toka in cycle time, a časa obdelave, %C/A ali takta nikoli ni izrecno
   izračunala. Ugotovite, kateri od petih res manjkajo, preden predpostavite, da
   je vrzel majhna.

2. **Smo kdaj zmnožili %C/A po vseh stopnjah toka vrednosti ali smo ga merili le
   ob končni dostavi?** Ena meritev na koncu toka skrije prav kopičenje
   predelave, ki ga izračun kumulativnega izkoristka razkrije. Poskusite izračun
   z resničnimi podatki.

3. **Ali poznamo takt, izračunan iz dejanskega povpraševanja strank, in kako se
   z njim primerja izmerjeni cycle time?** Večina ekip te primerjave nikoli ni
   naredila izrecno, zato pogovori o zmogljivosti ostanejo anekdotični namesto
   kvantificirani.

4. **Če bi nas deležnik zunaj inženirstva, izurjen v Six Sigma, vprašal o cycle
   time, ali bi bili prepričani, da mislimo isto?** Cycle time te knjige (tema
   2.6) in klasični CT vitkosti sta sorodna, a ne enaka. Pogovorite se, ali je
   razlika v organizaciji kdaj povzročila pravi nesporazum.

5. **Je bil naš kumulativni izkoristek kdaj občutno nižji od %C/A, ki ga sporoča
   katerakoli posamezna stopnja?** Če ga nikoli niste izračunali, se pogovorite,
   kaj pričakujete, in nato preverite z resničnimi podatki.

6. **Ali naša organizacija že vodi vitki program ali Six Sigma zunaj programja, s
   katerim bi se lahko uskladili, namesto da vzdržujemo ločen, nepovezan
   besednjak?** Veliko podjetij in javnih agencij to infrastrukturo že ima;
   preverite, ali se je inženirstvo z njo kdaj povezalo.

## Pogled po sektorjih

**Startup.** Polno vitko mapiranje toka vrednosti v tem obsegu redko upraviči
obred, takt pa je vredno razumeti neformalno: vedeti približno, kako hitro se mora
ekipa res premikati, da zadosti dejanskemu povpraševanju namesto poljubnemu
notranjemu tempu, prepreči tako prezgodnje preveliko graditev zmogljivosti kot
premajhno, ko pride rast.

**Malo podjetje.** %C/A je med petimi metrikami tu takoj najkoristnejši, ker
neposredno odgovori na »koliko tega, kar dostavljamo, je treba ponoviti«,
vprašanje, ki ga lastniki in male ekipe občutijo živo, a brez pripete številke.
Neformalno ga spremljajte za enega ali dva kritična postopka, preden vlagate v kaj
zahtevnejšega.

**Veliko podjetje.** Tu si klasični vitki besednjak zasluži kruh, ker velika
podjetja zelo pogosto že vodijo vitki program Six Sigma v operacijah, oddelkih
blizu proizvodnje ali skupnih storitvah, inženirstvo, ki govori isti jezik, pa
dobi takojšen, verodostojen most do njih, namesto da od začetka utemeljuje ločen,
le programski nabor metrik.

**Javna uprava.** Vladne agencije, zlasti s koreninami v regulatornih,
proizvodnji sorodnih ali logističnih funkcijah, imajo pogosto obstoječe vitke
mandate ali mandate za izboljšave postopkov. Uokviriti tok vrednosti digitalne
storitve v iste klasične izraze, lead time, čas obdelave, %C/A, takt, ki jih
pisarna agencije za izboljšave že uporablja, je pogosto najhitrejša pot do
pristne institucionalne podpore za posodobitev programja.

## Primeri

**Veliko podjetje.** Notranji programski oddelek proizvodnega podjetja se je leta
trudil, da bi vodstvo operacij, domačo v vitki metodologiji Six Sigma s tovarne,
resno jemalo njegove inženirske metrike. Preoblikovanje dostavnega cevovoda
oddelka z istimi petimi klasičnimi metrikami, z izračunom lead time, časa
obdelave, cycle time, %C/A in takta za programski tok vrednosti, je številke
oddelka prvič takoj naredilo berljive vodstvu operacij. Izračun kumulativnega
izkoristka po štirih stopnjah cevovoda je razkril dejanski %C/A 61 %, daleč pod
številko, ki jo je sporočala katerakoli posamezna stopnja, in to je postala
dokazna podlaga za pobudo zmanjšanja predelave, ki jo je vodstvo operacij
financiralo v istem četrtletju.

**Javna uprava.** Ekipa za digitalna dovoljenja prometnega ministrstva zvezne
države, podrejena agenciji z dolgoletno pisarno za vitko izboljšavo postopkov, te
pisarne nikoli ni vključila, ker so njene metrike uporabljale programski jezik,
ki ga pisarna ni prepoznala. Po prevodu toka vrednosti dovoljenj v lead time, čas
obdelave in %C/A je pisarna ugotovila, da resnična omejitev ekipe ni inženirska
hitrost, temveč stopnja pravnega pregleda naprej, ki teče daleč pod lastnim
dejanskim taktom glede na povpraševanje po dovoljenjih, ugotovitev, na katero je
pisarna lahko takoj ukrepala, ker je bila v domačih izrazih.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos klasičnega vitkega besednjaka ob programsko specifičnih metrikah te knjige
je verodostojen, takojšen most do strokovnega znanja in financiranja za izboljšave
postopkov, ki v veliki organizaciji pogosto že obstajata drugje. Zgornji
proizvodni primer, financiranje zmanjšanja predelave še istega četrtletja, ko je
preoblikovanje naredilo primer berljiv, je vzorec, ki ga ta pristop zanesljivo da:
uvid ni bil nov, besednjak, zaradi katerega je pravo občinstvo nanj lahko
ukrepalo, pa je bil.

Skupni stroški lastništva so nizki: te metrike ne potrebujejo nove
instrumentacije poleg tega, kar teme od 2.4 do 2.6 že zbirajo, in razvrstitev
predelave za %C/A, ki je navadno preprost dodatek k obstoječemu spremljanju napak
in elementov toka (tema 2.2). Glavna naložba je prevod, zapis preslikave med
izrazi te knjige in klasičnimi vitkimi, ki se povrne prvič, ko prepreči
medfunkcijski nesporazum.

## Protivzorci in pasti

- **Merjenje %C/A le ob končni dostavi:** vektor izigravanja v središču te teme.
  Ekipa lahko poroča visok %C/A zadnje stopnje, medtem ko prejšnje tiho
  ustvarjajo predelavo, ki se popravi, preden jo kdo izmeri, in ves tok vrednosti
  je videti bolj zdrav, kot je. Varovalo je multiplikativno množenje %C/A po vseh
  stopnjah, izračun kumulativnega izkoristka, in občasna revizija definicije
  »popolnega in točnega« vsake stopnje, da se sčasoma ne more tiho zožiti.
- **Predpostavka, da sta cycle time te knjige in klasični CT vitkosti povsem
  isto:** ob srečanju besednjakov brez dokumentirane preslikave ustvari pravo
  medfunkcijsko zmedo.
- **Določanje takta iz trenutne zmogljivosti namesto resničnega povpraševanja:**
  izniči namen metrike, ki je razkriti vrzel med povpraševanjem in zmogljivostjo,
  ne potrditi obstoječega tempa.
- **Obravnavanje klasičnih vitkih metrik kot zastarelih po sprejemu programsko
  specifičnega okvira:** zavrže verodostojen, z dokazi podprt most do strokovnega
  znanja o izboljšavah, ki v organizaciji morda že obstaja.
- **Prezrtje obstoječega vitkega programa Six Sigma drugje v organizaciji:**
  odpove se financiranju, znanju in institucionalni verodostojnosti, ki bi jih
  lahko odklenilo preoblikovanje metrik v skupni jezik.
- **Poročanje %C/A brez para s hitrostjo toka:** omogoča, da rastoča številka
  pretočnosti skrije padajočo stopnjo predelave, ista vrzel v varovalu, pred
  katero knjiga svari po vsej dolžini.

## Model zrelosti

- **Raven 1, Začetek:** Nobena od petih klasičnih vitkih metrik se ne izračunava;
  o dostavi se razpravlja brez sklica na lead time, čas obdelave ali %C/A.
- **Raven 2, Razvoj:** Lead time in cycle time se neformalno spremljata, čas
  obdelave, %C/A in takt pa se ne izračunavajo in preslikave na besednjak knjige
  ni.
- **Raven 3, Standardizacija:** Vseh pet klasičnih metrik se dosledno
  izračunava, preslikava na besednjak toka in cycle time knjige pa je
  dokumentirana v skupni listini metrik.
- **Raven 4, Upravljanje:** Kumulativni izkoristek se izračunava po vseh
  stopnjah toka vrednosti, takt pa se primerja z izmerjenim cycle time, da se
  vrzeli zmogljivosti izrecno kvantificirajo.
- **Raven 5, Orkestracija:** Organizacija je metrike dostave programja povezala z
  obstoječim vitkim programom ali Six Sigma drugje v podjetju in lahko pokaže
  konkretne naložbe ali procesne odločitve, sprejete, ker je skupni besednjak
  uvid naredil uporaben za neinženirsko občinstvo.

## Ideje za razpravo

1. Bi lahko danes izračunali lead time, čas obdelave, cycle time, %C/A in takt za naš tok vrednosti?
2. Kakšen bi bil naš kumulativni izkoristek, če bi zmnožili %C/A vseh stopenj?
3. Ali organizacija že vodi vitki program ali Six Sigma, s katerim inženirskih metrik nikoli nismo povezali?
4. Kako se naš izmerjeni cycle time primerja s taktom, izračunanim iz dejanskega povpraševanja strank?

## Ključne ugotovitve

- Pet klasičnih vitkih metrik, **lead time, čas obdelave, cycle time, odstotek
  popolnega in točnega ter takt**, je starejših od programja in ostaja skupni
  besednjak deležnikov, izurjenih v vitki metodologiji Six Sigma.
- **Čas toka in cycle time te knjige se preslikata na, a nista enaka** vitkemu
  lead time in klasičnemu CT; preslikavo izrecno dokumentirajte, da se izognete
  medfunkcijski zmedi.
- Osrednji vektor izigravanja je **merjenje %C/A le ob končni dostavi**; varovalo
  je množenje po vseh stopnjah kot kumulativni izkoristek.
- **Takt preoblikuje zmogljivost okoli resničnega povpraševanja**, ne
  obstoječega tempa, in se neposredno pari z izkoriščenostjo (tema 2.7) in
  obremenitvijo toka (tema 2.4).
- Preoblikovanje dostave programja v klasične vitke izraze je pogosto
  najhitrejši način povezave z **obstoječim znanjem in financiranjem za
  izboljšave postopkov** v veliki organizaciji.

## Viri in nadaljnje branje

- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., and Daniel T. Jones. *Lean Thinking: Banish Waste and
  Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, and Daniel Roos. *The Machine That
  Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and
  Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill,
  2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*.
  Productivity Press, 1988.
