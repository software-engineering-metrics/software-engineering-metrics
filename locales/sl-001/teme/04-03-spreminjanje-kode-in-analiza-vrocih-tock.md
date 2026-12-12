# 4.3 Spreminjanje kode in analiza vročih točk

## Pregled in motivacija

**Spreminjanje kode** (churn) meri, kako pogosto se datoteka ali modul skozi čas
spreminja, dodane, spremenjene in izbrisane vrstice po zaporednih commitih. Samo
zase je precej šibek signal: nekatere datoteke se spreminjajo pogosto, ker so v
dejavnem, zdravem razvoju, nekatere redko, ker so stabilne in pravilne, ne ker so
zanemarjene. Prava diagnostična moč pristopa te teme izhaja iz združevanja
spreminjanja z zapletenostjo (tema 4.1): datoteka, ki je hkrati pogosto
spreminjana in zelo zapletena, **vroča točka**, je nesorazmerno verjetneje vir
napak in zavora hitrosti ekipe, empirične raziskave pa to dosledno potrjujejo po
veliko kodnih zbirkah in organizacijah.

**Analiza vročih točk**, ki jo je populariziralo delo Adama Tornhilla o analitiki
programja, je posebej dragocena, ker za iskanje ciljev ne potrebuje ročne ankete
ali subjektivne presoje. Zgodovina [nadzora različic](https://en.wikipedia.org/wiki/Version_control) že vsebuje vse potrebno
za samodejni izračun tako spreminjanja kot, v kombinaciji z orodji za statično
analizo, zapletenosti za vsako datoteko v kodni zbirki. To ekipi ali
organizaciji omogoča, da s pravimi dokazi namesto anekdot ali najglasnejše
pritožbe na retrospektivi ugotovi, kateri majhen delež kodne zbirke zasluži
preoblikovanje najprej.

Za velike ekipe analiza vročih točk reši resnično težavo razporejanja: kodna
zbirka s stotisoči vrstic ima veliko več kode, kot si jo katerakoli ekipa lahko
privošči celovito preoblikovati, intuicija o tem, kje so najhujše težave, pa je
pogosto napačna, popačena po tem, kdo se je nazadnje pritožil ali katero datoteko
kak starejši inženir slučajno ne mara. Velika podjetja in javne organizacije z
velikimi, dolgoživimi kodnimi zbirkami so na to podatkovno prednostno razvrščanje
vezane pri usmerjanju res redkega proračuna za preoblikovanje v kodo z največjim
donosom.

## Ključna načela

- **Samo spreminjanje je šibek signal; spreminjanje z zapletenostjo je močan.**
  Kombinacija, ne posamezna metrika, prepozna pravo vročo točko.
- **Analiza vročih točk ne zahteva ročne ankete.** Zgodovina nadzora različic že
  vsebuje vse za samodejni izračun.
- **Vroča točka je signal za prednost, ne samodejna sodba.** Še vedno je potrebna
  človeška presoja o ukrepu.
- **Pogosto spreminjanje samo po sebi ni slabo.** Del spreminjanja odraža zdrav,
  dejaven razvoj, ne težave s kakovostjo.
- **Ta analiza se prilagaja obsegu natanko tam, kjer intuicija odpove**: v velikih
  kodnih zbirkah, prevelikih, da bi jih kdo pregledal in razvrstil po občutku.

## Priporočila

### Spreminjanje in zapletenost izračunajte skupaj in razvrstite po kombinaciji

Iz zgodovine nadzora različic za smiselno okno, navadno šest mesecev do enega
leta, izluščite pogostost sprememb po datotekah in jo parite z mero zapletenosti
(tema 4.1) za iste datoteke. Datoteke razvrstite po kombinaciji, navadno zmnožku
spreminjanja in zapletenosti, namesto po eni sami metriki, ker prav to
kombinacijo osnovne raziskave dosledno povezujejo z višjimi stopnjami napak in
stroški vzdrževanja.

### Pred ukrepom najvišje vroče točke preiščite s človeško presojo

Razvrščen seznam vročih točk prepozna kandidate za pozornost, ne samodejnega
seznama ukrepov. Vsako od najvišjih preglejte s človeškimi očmi: je to res slabo
zasnovana koda, ki potrebuje preoblikovanje, ali datoteka, ki upravičeno
potrebuje pogoste spremembe, ker sedi v središču dejavne, razvijajoče se poslovne
logike, in je prednost morda boljše testiranje ali jasnejša dokumentacija namesto
strukturnega prepisa. To zrcali razlikovanje med bistveno in naključno
zapletenostjo iz teme 4.1, tu uporabljeno na skupnem signalu spreminjanja in
zapletenosti.

### Vroče točke navzkrižno preverite s podatki o incidentih in napakah

Kjer so na voljo, preverite, ali se prepoznane vroče točke ujemajo z dejanskimi
produkcijskimi incidenti (tema 6.2) ali podatki o ubežnih napakah (tema 5.1).
Močna korelacija potrdi, da analiza za vašo kodno zbirko res napoveduje, in
okrepi poslovno utemeljitev ukrepanja; šibka ali odsotna nakazuje težavo s
kakovostjo podatkov ali pa, da spreminjanje in zapletenost v vašem kontekstu
nista prava kombinacija signalov.

### Spremljajte trend vročih točk skozi zaporedne analize, ne le en posnetek

Analizo vročih točk občasno ponovite, četrtletje je običajno, in spremljajte, ali
se prej prepoznane izboljšujejo, slabšajo ali so rešene in ali se pojavljajo
nove. Vroča točka, ki vztraja čez več ciklov kljub večkratnemu označevanju,
kaže, da sanacija ni bila dejansko izvedena ali da prejšnji poskus ni zadel
pravega temeljnega vzroka.

### Podatke o vročih točkah uporabljajte za informiranje, ne nadomeščanje razprav o prednostih

Analizo vročih točk predstavite kot dokaz v razpravi o prednostih, ne kot
samodejni ukaz, ki povozi presojo ekipe o tem, kaj je trenutno najpomembnejše.
Ekipa ima lahko dobre, upravičene razloge, da znano vročo točko začasno odloži,
prihajajoči načrtovani prepis na primer naredi postopno preoblikovanje zapravljen
trud, analiza pa naj to razpravo informira, ne nadomesti.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Prednosti po intuiciji | Hitro, brez orodij, izkorišča kontekstno znanje ekipe | Popačeno s svežino, osebnimi nagnjenji in najglasnejšo pritožbo |
| Samo spreminjanje | Preprosto za izračun | Samo zase šibek signal; pogosto spreminjanje ni nujno slabo |
| Spreminjanje in zapletenost (analiza vročih točk) | Močno, na dokazih, samodejno iz obstoječih podatkov | Zahteva združevanje dveh virov in razlago s presojo |
| Vroče točke, preverjene s podatki o incidentih | Potrjene, najmočnejši dokaz za prednost | Zahteva zanesljivo povezavo incidentov s kodo, ki je nima vsaka organizacija |

Osrednja napetost je **dokaz proti kontekstu**. Analiza vročih točk da objektiven,
prilagodljiv dokaz, ki ga prednosti po intuiciji pri velikosti velike, neznane ali
dolgožive zbirke ne dosežejo, a nima kontekstne presoje, ki jo ima ekipa o tem,
zakaj določena vroča točka trenutno šteje ali ne. Napetost razrešite tako, da
analizo obravnavate kot podlago dokazov za razpravo o prednostih, združeno s
presojo ekipe o času in kompromisih, nikoli namesto nje.

## Vprašanja za razpravo z ekipo

1. **Katere so naše najvišje pet vročih točk po spreminjanju in zapletenosti in
   ali bi ta razvrstitev ustrezala intuiciji ekipe o tem, kje so naše najhujše
   težave?** Poženite analizo in rezultat primerjajte s tem, kar bi ekipa uganila
   pred ogledom podatkov; razlike so pogosto najdragocenejša ugotovitev.

2. **Ali se prepoznane vroče točke ujemajo z dejanskimi produkcijskimi incidenti
   ali podatki o ubežnih napakah?** Če imate podatke za preverjanje, to
   neposredno storite; če jih nimate, je ta vrzel sama vredna poimenovanja kot
   nekaj, k čemur gradite.

3. **Je pri naši trenutni najvišji vroči točki osnovna težava bistvena
   zapletenost, ki upravičeno zahteva pogoste spremembe, ali naključna, ki bi jo
   preoblikovanje res popravilo?** Datoteko preglejte skupaj in to presodite
   izrecno, namesto da predpostavite katerikoli odgovor.

4. **Je prej prepoznana vroča točka vztrajala čez več analiz kljub
   označevanju?** Če je, pošteno preiščite zakaj: sanacije nikoli niste poskusili
   ali prejšnji poskus ni zadel pravega vzroka.

5. **Ali trenutno delo preoblikovanja razvrščamo po dokazih ali po tem, kdo se je
   nazadnje ali najglasneje pritožil?** Bodite pošteni glede dejanskega
   postopka prednosti in tega, kako se primerja s tem, kar bi predlagala analiza
   vročih točk.

6. **Koliko bi nas stalo, v stopnji napak ali upočasnitvi dostave, če bi
   trenutno najvišjo vročo točko še eno leto pustili neobravnavano?** To
   vprašanje izsili konkretno oceno stroška, ki lahko zasidra odločitev o
   prednosti, namesto da vroča točka ostane abstraktna, lahko odložljiva skrb.

## Pogled po sektorjih

**Startup.** Formalna analiza vročih točk je pri majhni, mladi zbirki, ki jo cela
ekipa še skupaj drži v glavi, navadno nepotrebna. Tehnika postane dragocena prav
ko zbirka preraste velikost, kjer posameznik najhujša področja zanesljivo prepozna
le iz spomina, pogosto nekje v prvem ali drugem letu vztrajne rasti.

**Malo podjetje.** Brezplačna ali poceni orodja lahko podatke o spreminjanju
izluščijo neposredno iz obstoječe zgodovine nadzora različic z minimalno
pripravo; združite jih s podatki o zapletenosti, ki jih obstoječe orodje za
preverjanje sloga ali statično analizo že poroča, namesto vlaganja v namensko
komercialno programje.

**Veliko podjetje.** Analiza vročih točk prinese največ tam, kjer intuicija res
odpove, pri zbirki s stotinami storitev in tisoči datotek. Vlagajte v redno
izvajanje po vsej zbirki in navzkrižno preverjanje s podatki o incidentih, da
zgradite potrjeno, obranljivo utemeljitev naložbe v preoblikovanje.

**Javna uprava.** Dolgoživi sistemi, včasih stari desetletja, so naravno primerni
za analizo vročih točk, ker nakopičena zgodovina nadzora različic daje bogat,
dolgoročen signal o tem, kateri deli so se skozi čas res izkazali za težavne. Ta
pristop na dokazih je tudi prepričljivo, konkretno orodje za utemeljitev naložbe
v posodobitev deležnikom, ki za odobritev sredstev potrebujejo več kot
neformalno mnenje inženirja.

## Primeri

**Veliko podjetje.** Platforma za obravnavo zahtevkov zavarovalnice z več kot
dvema milijonoma vrstic v desetinah storitev je leta nabirala neformalne
pritožbe, da je »modul za preverjanje zahtevkov« težaven, a iz pritožb nikoli ni
sledilo formalno razvrščanje. Analiza vročih točk, ki je združila šest mesecev
podatkov o spreminjanju z ocenami zapletenosti, je kot dejansko najvišjo vročo
točko prepoznala povsem drugo datoteko, skupni pripomoček za pretvorbo valut,
zakopan v redko obravnavani odvisnosti, ki se ni nikoli pojavil v nobeni
pritožbi na retrospektivi. Navzkrižno preverjanje s podatki o incidentih je
potrdilo, da je bil ta pripomoček vpleten v nesorazmeren delež napak pri
finančnih izračunih v preteklem letu, ciljno preoblikovanje prav tega
pripomočka namesto modula, ki so ga vsi neformalno krivili, pa je v naslednjem
četrtletju merljivo zmanjšalo povezane incidente.

**Javna uprava.** Desetletja star sistem za izdajo dovoljenj državne agencije za
motorna vozila je v sklopu poslovne utemeljitve posodobitve prestal analizo
vročih točk. Analiza je prepoznala majhen skupek datotek, manj kot 3 % zbirke,
odgovoren za nesorazmeren delež spreminjanja in zapletenosti, navzkrižno
preverjanje z dnevnikom incidentov agencije pa je pokazalo, da isti skupek
pokriva skoraj 40 % vseh sporočenih napak sistema v prejšnjih treh letih. Ta
konkretna, na dokazih utemeljena ugotovitev, veliko prepričljivejša od splošne
trditve, da je »sistem star in potrebuje posodobitev«, je postala jedro uspešne
prošnje za proračun za ciljno, postopno posodobitev prav tega skupka namesto
veliko dražje popolne zamenjave sistema.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos analize vročih točk je ciljna, na dokazih utemeljena naložba: oba primera
kažeta, kako je formalna analiza preoblikovalno pozornost preusmerila stran od
tja, kamor jo je usmerjala neformalna pritožba, tja, kjer so podatki dejansko
pokazali težavo, z merljivo boljšim donosom, kot bi ga dala neciljana ali
intuitivna naložba.

Skupni stroški lastništva so nizki, ker podatki o spreminjanju pridejo neposredno
iz obstoječe zgodovine nadzora različic, podatki o zapletenosti pa so navadno že
na voljo iz orodij za statično analizo (tema 4.4); glavna naložba je občasni trud
z analizo in čas človeške presoje za razlago rezultatov in odločitev o ukrepu za
vsako prepoznano vročo točko.

## Protivzorci in pasti

- **Uporaba samega spreminjanja brez zapletenosti:** šibek signal, ki lahko
  zdravo, dejavno razvijano kodo lažno označi.
- **Obravnavanje razvrstitve vročih točk kot samodejnega seznama ukrepov brez
  človeške presoje:** spregleda razlikovanje bistvene in naključne zapletenosti,
  ki določa pravi odziv.
- **Razvrščanje preoblikovanja po najglasnejši pritožbi namesto po dokazih:**
  pogosto preusmeri trud stran od tam, kjer podatki kažejo težavo.
- **Nikoli navzkrižno preverjanje vročih točk s podatki o incidentih ali
  napakah:** spregleda korak potrditve, ki krepi utemeljitev ukrepanja.
- **Enkratna analiza brez ponovitve:** ne razkrije, ali sanacija sčasoma res
  deluje.
- **Prezrtje vztrajno označene vroče točke brez preiskave, zakaj se sanacija ni
  prijela:** zapravi diagnostično vrednost ponovljene analize.

## Model zrelosti

- **Raven 1, Začetek:** Prednosti preoblikovanja določa intuicija ali število
  pritožb, brez podatkov o spreminjanju ali zapletenosti.
- **Raven 2, Razvoj:** Nekatere ekipe neformalno preverjajo podatke o
  spreminjanju ali zapletenosti, ni pa dosledne prakse analize vročih točk za vso
  organizacijo.
- **Raven 3, Standardizacija:** Analiza vročih točk, ki združuje spreminjanje in
  zapletenost, teče redno in dosledno informira prednosti preoblikovanja po
  organizaciji.
- **Raven 4, Upravljanje:** Vroče točke se navzkrižno preverjajo s podatki o
  incidentih in napakah za potrditev analize, trend skozi zaporedne cikle pa se
  dejavno spremlja.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretna, merljiva
  izboljšanja stopnje napak ali dostave zaradi preoblikovanja po vročih točkah,
  analiza pa je redni, zaupanja vreden vhod v odločitve o inženirskih naložbah.

## Ideje za razpravo

1. Kakšen bi bil naš seznam najvišjih vročih točk, če bi analizo pognali danes?
2. Bi se seznam ujemal z neformalnim občutkom ekipe o najhujših področjih ali mu nasprotoval?
3. Imamo podatke za navzkrižno preverjanje vročih točk z dejanskimi incidenti?
4. Je znano problematično področje vztrajalo kljub prejšnjim poskusom popravka in zakaj?
5. Koliko bi nas stalo, da trenutno najvišjo vročo točko še eno leto pustimo neobravnavano?

## Ključne ugotovitve

- **Spreminjanje z zapletenostjo** prave vroče točke prepozna veliko zanesljiveje
  kot posamezna metrika.
- Analiza vročih točk **ne zahteva ročne ankete**; samodejno se izračuna iz
  obstoječih podatkov nadzora različic in statične analize.
- Razvrstitev vročih točk obravnavajte kot **dokaz za prednosti**, ne kot
  samodejno sodbo; človeška presoja ostaja potrebna.
- **Vroče točke navzkrižno preverite s podatki o incidentih in napakah**, da
  potrdite analizo in okrepite utemeljitev ukrepanja.
- Vroče točke spremljajte **skozi zaporedne cikle analize**, da potrdite, da
  sanacija res deluje, ne le enkrat kot posnetek.

## Viri in nadaljnje branje

- *Your Code as a Crime Scene*, by Adam Tornhill (temeljno delo o analizi vročih
  točk s spreminjanjem in zapletenostjo iz podatkov nadzora različic).
- *Software Design X-Rays*, by Adam Tornhill (nadaljnje tehnike vedenjske analize
  kode z zgodovino nadzora različic).
- Nagappan, Nachiappan, and Thomas Ball, "Use of Relative Code Churn
  Measures to Predict System Defect Density," *ICSE* (2005): empirična
  raziskava razmerja med spreminjanjem in gostoto napak.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (tehnike za obravnavo naključne zapletenosti, ko je prepoznana).
