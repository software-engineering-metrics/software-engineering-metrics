# 4.2 Pokritost s testi in učinkovitost testov

## Pregled in motivacija

**[Pokritost s testi](https://en.wikipedia.org/wiki/Code_coverage)** meri
odstotek kode, ki jo izvede testni nabor: pokritost vrstic, vej ali strožja
pokritost poti. Je ena najbolj spremljanih metrik v vsej knjigi, poceni za
izračun, lahka za prikaz kot en odstotek in zato ena najpogosteje izigranih,
natanko tako, kot tema 1.2 napoveduje za vsako metriko, ki postane cilj. Testni
nabor lahko doseže visoko pokritost in ne preveri skoraj ničesar smiselnega, ker
pokritost meri, ali se je koda med testom izvedla, ne ali je test res preveril,
da se koda obnaša pravilno.

Ta vrzel med pokritostjo in pravo učinkovitostjo testov ni obrobna opomba; je
osrednja skrb te teme. Test, ki pokliče funkcijo in o rezultatu ne trdi ničesar,
pokritost poveča enako kot test, ki vedenje funkcije temeljito preveri po robnih
primerih. Popravek, ki ga ta tema priporoča, **mutacijsko testiranje**, namenoma
vnaša majhne umetne napake v kodo in preverja, ali jih testni nabor res ujame,
je neposreden odgovor na to vrzel in ta tema ga obravnava kot nujno dopolnilo
pokritosti, ne neobvezen dodatek.

Za velike ekipe se cilji pokritosti pogosto sprejmejo po vsej organizaciji kot
vrata kakovosti, natanko vrsta spodbujene, zelo vidne metrike, za katero tema 1.2
svari, da je najbolj izpostavljena izigravanju. Velika podjetja in javne
organizacije, ki predpišejo splošen odstotek pokritosti brez parnega preverjanja
učinkovitosti, v bistvu spodbujajo natanko vzorec izigravanja praga, ki ga ta
knjiga opisuje: trivialne teste, napisane izključno za dosego številke, brez
ustreznega izboljšanja pri preprečevanju napak.

## Ključna načela

- **Pokritost meri izvajanje, ne preverjanja.** To, da test vrstico požene, ne
  pove nič o tem, ali je o njej preveril kaj smiselnega.
- **Cilj pokritosti brez preverjanja učinkovitosti je šolska nastavitev za
  Goodhartov zakon** (tema 1.2): številka se izboljšuje, prava kakovost pa ne.
- **Mutacijsko testiranje je nujno dopolnilo pokritosti,** ne nadomestek;
  uporabljajte oboje skupaj.
- **Pokritost je koristnejša kot tla kot cilj za maksimiziranje.** Nizka številka
  razkrije res netestirano kodo; lov na 100 % pogosto daje padajoče ali negativne
  donose.
- **Pokritost kritičnih poti šteje več kot enakomerna, splošna pokritost.** Vsa
  koda ob odpovedi ne nosi enakega tveganja.

## Priporočila

### Pokritost uporabljajte za iskanje netestirane kode, ne kot cilj za maksimiziranje

Poročilo o pokritosti obravnavajte predvsem kot zemljevid tega, kar sploh nima
testa, kar je res koristna informacija, namesto kot rezultat, ki ga potiskate
proti 100 %. Koda z ničelno pokritostjo je prava vrzel, vredna zapolnitve;
mejna vrednost dviga pokritosti z 85 % na 95 % je navadno veliko manjša in se
truda pogosto ne splača, zlasti če trud ustvari malovredne teste le za višjo
številko.

### Vsak cilj pokritosti parite z mutacijskim testiranjem

Orodja za **mutacijsko testiranje** v kodo samodejno vnesejo majhne napake,
obrnejo primerjalni operator, spremenijo robni pogoj, in nato testni nabor
poženejo proti vsaki mutirani različici. Testni nabor, ki »ubije« (na njem pade)
večino mutantov, vedenje res preverja; nabor z visoko pokritostjo vrstic, a
nizko stopnjo ubitih mutantov, kodo izvaja brez smiselnega preverjanja. To
parjenje je najučinkovitejše posamezno varovalo proti izigravanju cilja
pokritosti in ta knjiga ga priporoča kot običajno prakso, ne kot napredno ali
neobvezno tehniko.

### Pokritost in mutacijsko testiranje najprej usmerite na kritične poti

Vsa koda ne nosi enakega tveganja. Pot obdelave plačil, preverjanje pristnosti
ali skripta za selitev podatkov zasluži veliko strožje testiranje kot redko
uporabljeno administrativno poročilo. Namesto zasledovanja enakomerne pokritosti
po vsej kodni zbirki poiščite poti z največjim tveganjem in posledicami in
pokritost ter mutacijsko testiranje najprej zgostite tam, nižjo pokritost na res
malo tvegani kodi pa sprejmite kot namerni, informiran kompromis namesto
spregleda.

### Pazite na konkretne vzorce izigravanja pokritosti

Najpogostejši načini izigravanja pokritosti, ko postane cilj, so: testi, ki
pokličejo funkcijo in o rezultatu ne trdijo ničesar smiselnega (izigravanje praga
iz teme 1.2, uporabljeno na tej metriki), onemogočanje ali brisanje
neuspešnih testov namesto popravka osnovne težave ter popolno izključevanje
težko testljive kode iz izračuna pokritosti namesto obravnave razloga, zakaj jo
je težko testirati. Občasno neposredno revidirajte vzorec testov in preberite
njihove dejanske trditve, namesto da zaupate le odstotku pokritosti.

### V cevovodu CI postavite tla pokritosti, ne stropa

Cevovod gradnje nastavite tako, da gradnja spodleti, če pokritost nove kode pade
pod dogovorjena tla, s čimer preprečite nazadovanje, namesto da zahtevate, da
vsaka sprememba skupno številko potisne višje. To razlikovanje šteje: tla
ščitijo pred drsenjem nazaj brez neusmiljenega pritiska navzgor, ki rojeva
malovredne teste, napisane le za drobno dviganje številke.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Samo odstotek pokritosti | Poceni, preprost, široko podprt v orodjih | Lahko izigran; meri izvajanje, ne preverjanja |
| Pokritost in mutacijsko testiranje | Preveri, da testi res preverjajo vedenje, upira se izigravanju | Računsko dražje; zahteva naložbo v orodja |
| Enoten cilj pokritosti po kodni zbirki | Preprost za navedbo in uveljavljanje | Zapravlja trud na malo tvegani kodi; drugje premalo vlaga glede na tveganje |
| Pokritost po tveganju, kritične poti najprej | Trud zgosti tja, kjer šteje | Zahteva presojo za pravilno prepoznavo res kritičnih poti |

Osrednja napetost je **preprostost proti poštenosti**. En odstotek pokritosti je
lahko poročati in lahko postaviti kot cilj, a prav ta preprostost ga naredi tako
lahko izigranega, ko postane spodbujena številka. Napetost razrešite tako, da
dodatno zapletenost mutacijskega testiranja in prednostno razvrščanje po tveganju
sprejmete kot ceno poštenega signala in ekipi izrecno pojasnite, zakaj je nižja
skupna pokritost, pravilno zgoščena na kritičnih poteh in podprta z visoko
stopnjo ubitih mutantov, vrednejša od višje, enakomerneje razporejene, a slabše
preverjene.

## Vprašanja za razpravo z ekipo

1. **Kakšna je naša stopnja ubitih mutantov na najbolj tveganih poteh kode in
   kako se primerja z odstotkom pokritosti na isti kodi?** Velik razmik med
   visoko pokritostjo in nizko stopnjo ubitih mutantov je najjasnejši možni
   znak, da vam pokritost sama ne pove tistega, kar mislite, da vam pove.

2. **Smo kdaj napisali test predvsem za dvig pokritosti, z malo premisleka o tem,
   kaj naj preveri?** Bodite iskreni; to se zgodi pogosteje, kot ekipe rade
   priznajo, zlasti pod pritiskom roka, ko vrata pokritosti blokirajo združitev.

3. **Je naš trud za pokritost zgoščen na najbolj tveganih poteh ali enakomerno
   razporejen ne glede na posledice odpovedi?** Trenutno porazdelitev pokritosti
   primerjajte s pošteno oceno tveganja kodne zbirke in poiščite neskladje.

4. **Smo kdaj neuspešen test onemogočili ali izbrisali, namesto da bi popravili
   težavo, ki jo je razkril?** To je ena najškodljivejših oblik izigravanja
   pokritosti, ker dejavno odstrani pravo zaščito, sporočena številka pa se komaj
   premakne.

5. **Ali naš cevovod CI uveljavlja tla pokritosti za novo kodo ali sili v vedno
   višji strop ne glede na padajoče donose?** Pogovorite se, ali trenutna zasnova
   vrat ustvarja pravo spodbudo, zaščito pred nazadovanjem, ali napačno,
   neusmiljen pritisk navzgor, ki nagrajuje malovredno polnjenje testov.

6. **Katera koda je izključena iz izračuna pokritosti in ali je izključitev
   upravičena ali skriva pravo vrzel v testiranju?** Preglejte dejansko
   nastavitev izključitev; pogosto seznam tiho raste, ne da bi kdo preveril, ali
   je vsaka izključitev še upravičena.

## Pogled po sektorjih

**Startup.** Formalni cilji pokritosti so tako zgodaj pogosto nepotrebni; trud za
pisanje testov usmerite neposredno na najbolj tvegane in poslovno kritične poti
(navadno plačila ali logiko jedrnega poteka dela) namesto splošnega odstotka po
kodni zbirki, ki se še hitro spreminja in jo boste morda kmalu v veliki meri
napisali znova.

**Malo podjetje.** Večina platform CI pokritost poroča samodejno ob minimalnem
strošku postavitve; z njo predvsem odkrivajte povsem netestirano kritično kodo,
ne lovite določenega ciljnega odstotka, mutacijsko testiranje pa razmislite šele,
ko imate inženirsko zmogljivost za ukrepanje po tem, kar razkrije.

**Veliko podjetje.** Splošni cilji pokritosti za vso organizacijo so v tem obsegu
pogosta in posledična napaka, ker hkrati po desetinah ekip spodbujajo natanko
izigravanje, ki ga ta tema opisuje. Postavite pričakovanja pokritosti po tveganju,
ki se razlikujejo glede na kritičnost storitve, in vlagajte v infrastrukturo za
mutacijsko testiranje prav za najbolj tvegane sisteme.

**Javna uprava.** Zahteve po pokritosti se včasih pojavijo v dokumentaciji
naročanja ali skladnosti kot top, lahko opredeljiv nadomestek za zagotavljanje
kakovosti. Kjer je mogoče, pogodbeno zahtevani odstotek pokritosti parite z
zahtevo po mutacijskem testiranju ali učinkovitosti glede na napake, da
pogodbena spodbuda po nesreči ne nagradi prav tistega malovrednega polnjenja
testov, pred katerim tema svari.

## Primeri

**Veliko podjetje.** Vodstvo platforme za e-trgovino je za vso novo kodo
predpisalo 95-odstotno pokritost po vsem podjetju kot trda vrata CI. Revizija dve
leti pozneje, ki jo je sprožil val produkcijskih napak v domnevno dobro testirani
kodi, je po večjem delu zbirke ugotovila stopnjo ubitih mutantov pod 40 %: ekipe
so pisale teste, ki so poti kode izvajali brez smiselnih trditev o vedenju, zgolj
da bi ob pritisku rokov zadostili vratom. Podjetje je splošno zahtevo po
pokritosti zamenjalo s politiko po stopnjah tveganja: strogo pokritost z obveznim
mutacijskim testiranjem nad pragom 80 % ubitih mutantov za plačila in
preverjanje pristnosti ter veliko lažja tla pokritosti za malo tvegana notranja
orodja, kar je hkrati zmanjšalo zapravljen trud s testi in merljivo izboljšalo
stopnje napak na res kritičnih poteh.

**Javna uprava.** Sistem za upravičenost do prejemkov javnozdravstvene agencije
je po pogodbi z razvojnim dobaviteljem moral ohranjati 90-odstotno pokritost s
testi. Pregled po incidentu, ki ga je sprožila pomembna napaka pri izračunu
upravičenosti, dostavljena kljub izpolnjeni zahtevi, je ugotovil, da je odgovorna
funkcija pokritost v celoti dosegla s testi, ki so jo klicali z veljavnimi vhodi,
a nikoli niso preverili robnih pogojev ali neveljavnih vhodov, natanko tam, kjer
se je napaka pojavila. Popravljena pogodba agencije zdaj ob pokritosti za vso
kodo izračuna upravičenosti zahteva dokumentirano oceno mutacijskega testiranja
in s tem zapira vrzel, ki je dopuščala, da skladno, a neučinkovito testiranje
zadosti pogodbi.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos parjenja pokritosti z mutacijskim testiranjem je ujetje vrzeli med
navidezno in dejansko kakovostjo testov, preden stane produkcijsko napako. Zgornji
primer e-trgovine jasno kaže vzorec: sama zahteva po pokritosti je dajala lažen
občutek varnosti, ki ga je val napak nazadnje razkril po veliko višji ceni, kot
bi jo stala naložba v mutacijsko testiranje, ki bi vrzel ujela prej.

Skupni stroški lastništva zajemajo računski strošek mutacijskega testiranja, ki
je dražje za izvajanje od preproste instrumentacije pokritosti in je zato navadno
prihranjeno za kodo na kritičnih poteh namesto za vso zbirko, ter inženirski čas
za razlago in ukrepanje po rezultatih. Ta strošek je upravičen prav pri najbolj
tvegani kodi, kjer je cena neodkrite vrzeli v učinkovitosti testov najvišja.

## Protivzorci in pasti

- **Obravnavanje odstotka pokritosti kot neposredne sodbe o kakovosti:** meri
  izvajanje, ne preverjanja.
- **Pisanje testov predvsem za zadostitev vratom pokritosti:** ustvarja natanko
  malovredni vzorec izigravanja praga, pred katerim tema 1.2 svari.
- **Onemogočanje ali brisanje neuspešnih testov namesto popravka osnovne
  težave:** odstrani pravo zaščito, sporočene številke pa komaj premakne.
- **Enoten cilj pokritosti ne glede na tveganje kode:** zapravlja trud na malo
  tvegani kodi in premalo vlaga v res kritične poti.
- **Tiho raztezanje seznama izključitev:** za tehnično točno, a zavajajočo
  številko pokritosti skriva prave vrzeli v testiranju.
- **Zasledovanje stropa namesto tal pokritosti:** ustvarja neusmiljen pritisk
  navzgor, ki nagrajuje polnjenje testov namesto pravega preverjanja.

## Model zrelosti

- **Raven 1, Začetek:** Pokritost se ne meri ali se meri nedosledno, brez tal,
  cilja ali preverjanja učinkovitosti.
- **Raven 2, Razvoj:** Cilj pokritosti obstaja in se spremlja, a mutacijsko
  testiranje ali prednostno razvrščanje po tveganju ne usmerja truda.
- **Raven 3, Standardizacija:** Tla pokritosti se v CI dosledno uveljavljajo,
  prednostno razvrščanje po tveganju pa usmerja, kje se trud zgošča.
- **Raven 4, Upravljanje:** Mutacijsko testiranje teče na kodi kritičnih poti z
  nadzorovanim pragom ubitih mutantov, ki mora biti izpolnjen ob pokritosti,
  sezname izključitev pa se občasno revidira.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretna zmanjšanja
  napak, izsledena v prednostno razvrščanje po mutacijskem testiranju, podatki o
  pokritosti in učinkovitosti pa skupaj neposredno informirajo naložbe v
  testiranje.

## Ideje za razpravo

1. Kakšna je naša stopnja ubitih mutantov na edini najbolj kritični poti kode in ali jo sploh poznamo?
2. Smo kdaj napisali malovreden test zgolj za zadostitev vratom pokritosti?
3. Je naš trud za pokritost zgoščen tam, kjer je tveganje največje, ali enakomerno razporejen?
4. Katera koda je trenutno izključena iz izračuna pokritosti in ali je izključitev še upravičena?
5. Bi se naložba v mutacijsko testiranje najbolj tveganega sistema splačala glede na računski strošek?

## Ključne ugotovitve

- Pokritost s testi meri **izvajanje, ne preverjanja**; pokrita vrstica ne pove,
  ali je bila smiselno preverjena.
- Pokritost parite z **mutacijskim testiranjem**, da preverite, ali testi res
  ujamejo prave napake in ne le poženejo kode.
- Trud za testiranje zgostite na **kritičnih, tveganih poteh** namesto
  zasledovanja enakomerne pokritosti po vsej zbirki.
- Pokritost uporabljajte kot **tla za zaščito pred nazadovanjem**, ne strop, ki
  ga neusmiljeno maksimirate.
- Pazite na konkretne vzorce izigravanja pokritosti: **malovredne teste,
  onemogočene neuspešne teste in tiho rastoče sezname izključitev**.

## Viri in nadaljnje branje

- *Working Effectively with Legacy Code*, by Michael Feathers (strategija
  pokritosti s testi za obstoječe, težko testljive kodne zbirke).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of
  Mutation Testing," *IEEE Transactions on Software Engineering* (2011):
  celovit pregled tehnik mutacijskega testiranja in njihove učinkovitosti.
- *xUnit Test Patterns*, by Gerard Meszaros (vzorci zasnove testov za pisanje
  res učinkovitih, ne le pokritosti zadoščajočih testov).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (razmerje med praksami testiranja in uspešnostjo
  dostave).
