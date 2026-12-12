# 2.7 Teorija čakalnih vrst

## Pregled in motivacija

**[Teorija čakalnih vrst](https://en.wikipedia.org/wiki/Queueing_theory)** je
matematična veda o čakalnih vrstah. Zdi se čuden gost v knjigi o metrikah
programskega inženirstva, dokler ne opazite, koliko cevovoda dostave je v resnici
vrsta: pull request, ki čaka na pregledovalca, commit, ki čaka na izvajalca CI,
naloga, ki čaka na prevzem, sporočilo podpori strankam, ki čaka na odgovor. Tema
2.4 je že uvedla obremenitev in čas toka in pokazala, da preobremenitev toka
vrednosti ostro upočasni dostavo, temi 2.5 in 2.6 pa, da je večina časa dostave
čakanje, ne delo. Teorija čakalnih vrst je matematika v ozadju, ki pojasni, zakaj
vse to drži, ne le opažen vzorec.

Najkoristnejši rezultat je **[Littlov zakon](https://en.wikipedia.org/wiki/Little%27s_law)**,
izrek, ki ga je leta 1961 dokazal operacijski raziskovalec John Little: povprečno
število elementov v stabilnem sistemu je enako povprečni stopnji prihajanja,
pomnoženi s povprečnim časom, ki ga vsak element preživi v sistemu. Tema 2.4 je
ta rezultat že uporabila pod imeni okvira Flow, obremenitev toka je stopnja
prihajanja krat čas toka. V širšem besednjaku knjige se bere tudi kot delo v teku
(tema 2.5) je enako stopnji prihajanja novega dela krat cycle time (tema 2.6).
To ni praktično pravilo ali korelacija iz nekaterih študij. Je dokaz, ki drži za
vsako stabilno vrsto, ne glede na to, kaj vrsta obdeluje ali kako odloča, kaj bo
obdelala naslednje.

Za veliko ekipo je prav ta splošnost bistvo. Littlov zakon vam da preverjanje
razumnosti, ki deluje enako, ne glede na to, ali je vrsta kanban tabla, posrednik
sporočil ali skupen cevovod CI. Če izmerjeno delo v teku, stopnja prihajanja in
cycle time enačbe približno ne izpolnjujejo, je ena od treh številk napačna,
navadno zaradi nedosledne definicije, kaj šteje za »v delu« ali »prispelo«.
Velika podjetja in javne organizacije hkrati vodijo desetine takih vrst, skupne
skupine za pregled kode, skupna testna okolja, skupne odbore za odobritev, in
Littlov zakon je najcenejše orodje, ki slabo definicijo metrike ujame, preden
sproži slabo kadrovsko ali procesno odločitev.

## Ključna načela

- **Littlov zakon je dokaz, ne hevristika.** Delo v teku je stopnja prihajanja
  krat cycle time za vsako stabilno vrsto in je hitro preverjanje notranje
  skladnosti dostavnih metrik.
- **Izkoriščenost se s čakalnim časom ne povečuje linearno.** Ko se skupni vir
  bliža polni izkoriščenosti, zamuda v vrsti raste ostro, ne postopno. Vir, ki je
  95 % zaseden, pogosto čaka mnogokrat dlje kot pri 80 %, ne le »malo slabše«.
- **Povprečje vrste skrije najslabši primer.** Poročanje le povprečnega čakanja
  zakrije dolgi, boleči rep blizu zmogljivosti, natanko to, pred čimer svari tema
  1.6 glede percentilov namesto povprečij.
- **Definicijo vrste je mogoče izigrati enako zlahka kot vsako drugo metriko.**
  Ali nekaj šteje za »prispelo«, »v delu« ali »obdelano«, je izbira in jo je
  mogoče naravnati v prid plošči, ne da bi se z delom karkoli dejansko
  spremenilo.
- **Cevovod je navadno vrsta vrst.** Cevovod dostave veže več stopenj in
  najpočasnejša določa tempo vse verige, ne glede na hitrost drugih.

## Priporočila

### Z Littlovim zakonom preverite lastne številke, preden jim zaupate

Vzemite izmerjeno povprečno delo v teku, povprečno tedensko stopnjo prihajanja
novih elementov in povprečni cycle time ter preverite, ali delo v teku grobo
ustreza stopnji prihajanja krat cycle time. Če ne, ne predpostavite, da je
teorija napačna. Poiščite dejanski vzrok: nedosledno štet mejnik stopnje, delo,
ki je »blokirano«, a še šteto kot v delu, ali stopnjo prihajanja, merjeno v
drugačnem oknu kot cycle time. To eno preverjanje ujame več slabe
instrumentacije, kot jo večina ekip najde kako drugače.

### Neposredno spremljajte izkoriščenost vsakega skupnega vira z omejeno zmogljivostjo

Prepoznajte vire, ki jih cevovod dostave deli med veliko ekipami, skupino za
pregled kode, gručo CI, pripravljalno okolje, in izmerite, kako zaseden je vsak
kot delež razpoložljive zmogljivosti, preden ga načrtujete voditi blizu meje.
Skupna skupina pregledovalcev blizu polne zmogljivosti ustvarja čakalne čase v
vrsti za pregled, ki rastejo veliko hitreje kot skromno povečanje povpraševanja,
ki jih je povzročilo, natanko dinamika za nasvetom teme 2.9, da spremljate čas do
prvega pregleda kot vodilni kazalnik.

### Ločite stopnjo prihajanja, stopnjo uspeha, stopnjo odpovedi in stopnjo preskoka

Uprite se združevanju vsega, kar zapusti vrsto, v eno številko »pretočnosti« ali
»stopnje obdelave«. Spremljajte štiri stvari ločeno: kako hitro delo prihaja,
koliko se ga uspešno dokonča, koliko spodleti in potrebuje predelavo in koliko se
ga opusti ali tiho zavrže, preden ga kdo dokonča. Cevovod, ki je videti hiter,
ker je stopnja preskoka tiho zrasla, v resnici ne dostavlja več, in to vam pokaže
le ločeno spremljanje teh štirih stopenj.

### Večstopenjske cevovode modelirajte kot vrsto vrst

Cevovod dostave ali vsak večstopenjski postopek, življenjski cikel incidenta,
zaposlovalni cevovod, obravnavajte kot verigo vrst namesto ene nerazčlenjene
gmote »časa«. Skupno stopnjo prihajanja določa prva stopnja, skupno stopnjo
dokončanja zadnja, skupna števila napak in preskokov cevovoda pa so vsota vseh
stopenj. Ta okvir takoj pove, v katero stopnjo se splača vlagati: tisto z
najslabšo kombinacijo visoke izkoriščenosti in visoke stopnje odpovedi ali
preskoka, ne tisto, ki jo je slučajno najlažje instrumentirati.

### Kadrovanje in meje WIP določajte z mislijo na izkoriščenost, ne le pretočnost

Ko odločate, koliko pregledovalcev ali izvajalcev CI potrebuje ekipa, zmogljivosti
ne prikrojite natanko povprečni stopnji prihajanja. Vrsta pri povprečno
100-odstotni izkoriščenosti ima v praksi neskončen čakalni čas, ker so resnični
prihodi neenakomerni, ne popolnoma gladki. Namenoma načrtujte rezervo in »naši
pregledovalci so skoraj vedno zasedeni« obravnavajte kot opozorilo o prihajajočih
čakalnih časih, ne kot dokaz učinkovite rabe virov.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez formalnega modela vrst, kadrovanje po občutku | Hitro začnete; ekipi ni treba novega besednjaka | Dosledno podcenjuje, kako čakalni čas eksplodira blizu polne zmogljivosti |
| Littlov zakon kot preverjanje obstoječih metrik | Poceni, brez novih orodij, hitro ujame slabe definicije | Preverja le skladnost, vzroka sam ne diagnosticira |
| Polna simulacija vrst (porazdelitve prihodov, več strežnikov) | Najnatančnejša napoved vedenja čakanja pod obremenitvijo | Zahteva resnično statistično znanje in vzdrževanje, ki ga večina ekip ne bo zmogla |
| Spremljanje izkoriščenosti skupnih virov brez globljega modeliranja | Preprosto, uporabno, ujame največji posamezni vzrok pobeglih čakalnih časov | Ne pove, zakaj je izkoriščenost visoka ali kaj storiti z vzrokom |

Osrednja napetost je **strogost proti sprejemu**. Polna simulacija vrst da
najnatančnejši odgovor, a skoraj nobena inženirska ekipa je ne bo zgradila in
vzdrževala, model, ki mu nihče ne zaupa ali ga ne posodablja, pa je slabši kot
noben. Littlov zakon in osnovno spremljanje izkoriščenosti žrtvujeta nekaj
natančnosti, a ne zahtevata posebnega statističnega znanja in se neposredno
prilegata metrikam, ki jih ekipa že zbira za teme od 2.4 do 2.6. Privzemite ta
poceni, sprejemljiva preverjanja, polno simulacijo pa prihranite za redki primer,
ko je posamezen skupni vir, velika flota CI, specializirana skupina za pregled,
dovolj drag, da upraviči naložbo.

## Vprašanja za razpravo z ekipo

1. **Ali naše izmerjeno delo v teku, stopnja prihajanja in cycle time res
   izpolnjujejo Littlov zakon in če ne, zakaj?** To je najhitrejša diagnoza za
   slabo definicijo metrike. Skupaj preglejte dejanske številke in če enačba
   grobo ne drži, neskladje izsledite do konkretne definicijske nedoslednosti
   namesto da preverjanje odpravite.

2. **Kateri skupni viri v našem cevovodu tečejo blizu polne izkoriščenosti in ali
   njihovo številko sploh poznamo?** Večina ekip zna imenovati vir, ki »je vedno
   zaseden«, a izkoriščenosti nikoli neposredno ni izmerila. Prepoznajte dva ali
   tri najbolj omejene skupne vire in za vsakega pridobite pravo številko.

3. **Ali uspeh, odpoved in preskok mešamo v eno številko pretočnosti in kaj bi
   videli, če bi jih razdelili?** Eno število »dokončanih elementov« lahko raste,
   medtem ko kakovost pada ali se delo tiho opušča. Pretočnost nedavnega obdobja
   preračunajte kot tri ločene številke in se pogovorite, kaj delitev razkrije,
   česar je zmes skrivala.

4. **Kje v cevovodu je pravo ozko grlo, najpočasnejša stopnja, ki določa tempo
   vsemu za njo?** Ekipe pogosto vlagajo v pospeševanje stopnje, ki jo je
   najlažje izboljšati, namesto tiste, ki dejansko omejuje skupno pretočnost.
   Prepoznajte stopnjo z najslabšo kombinacijo visoke izkoriščenosti in visoke
   stopnje odpovedi ali preskoka.

5. **Če bi dodali zmogljivost najbolj omejenemu skupnemu viru, ali bi se
   čakalni čas res izboljšal ali bi povpraševanje zgolj zraslo, da jo zapolni?**
   To vprašanje loči pravi primanjkljaj zmogljivosti od težave s
   povpraševanjem, odgovor pa določa, ali je pravi popravek več ljudi, meja WIP
   ali sprememba določanja prednosti, preden delo vstopi v vrsto.

6. **Ali smo kdaj na novo opredelili, kaj šteje za »v delu« ali »prispelo«, tako
   da je bila plošča videti bolje, ne da bi se z delom karkoli dejansko
   spremenilo?** To je vredno pošteno in konkretno vprašati, z resničnimi primeri
   iz zadnjega leta, namesto obravnavati kot hipotetično skrb.

## Pogled po sektorjih

**Startup.** Pri peščici inženirjev je večina vrst dovolj kratkih, da je
formalna analiza vrst pretirana. Koristna navada je manjša: opazite, kdaj je en
človek, pogosto najizkušenejši inženir, postal dejanski skupni vir, na katerega
čaka vse drugo, in to obravnavajte kot vredno imenovanja težavo izkoriščenosti
tudi brez formalnega modela.

**Malo podjetje.** Ekipa malega podjetja redko potrebuje kaj zahtevnejšega od
spremljanja izkoriščenosti enega ali dveh res skupnih virov, pogosto enega
pregledovalca ali enega cevovoda uvajanja, in opazovanja trenutka, ko »navadno na
voljo« tiho postane »navadno ozko grlo«. Preglednica zadošča; namenska orodja v
tem obsegu niso potrebna.

**Veliko podjetje.** Skupni viri se v tem obsegu hitro množijo: osrednja
platformna ekipa, skupni odbor za varnostni pregled, skupna flota CI za desetine
produktnih ekip. Prav pri teh si spremljanje izkoriščenosti zasluži kruh, ker en
sam preobremenjen skupni vir lahko tiho poslabša čas dostave vsem odvisnim
ekipam, lastne metrike posamezne ekipe pa vzroka, ki živi zunaj njenega
cevovoda, ne bodo razkrile.

**Javna uprava.** Večagencijski in večdobaviteljski dostavni programi delo pogosto
usmerjajo skozi skupne odbore za odobritev, skupne postopke varnostne
akreditacije in skupna testna okolja, ki jih nobena ekipa sama ne nadzoruje ali
more povečati. Analiza vrst teh skupnih vrat, stopnja prihajanja, zmogljivost,
izkoriščenost, je pogosto najjasnejši dokaz za poslovno utemeljitev dodane
zmogljivosti ali spremembe, kako se delo združuje, preden doseže vrata.

## Primeri

**Veliko podjetje.** Notranja platformna ekipa ponudnika oblačne infrastrukture je
opazila, da lead time za spremembe (tema 2.10) leze navzgor pri vseh produktnih
ekipah, odvisnih od skupne flote CI, čeprav nobena ekipa ni spremenila načina
dela. Analiza izkoriščenosti je pokazala, da flota v osrednjih urah teče prek 90 %
zasedenosti, daleč čez točko, kjer teorija vrst napoveduje ostro namesto
postopne rasti čakanja. Platformna ekipa je dodala zmogljivost CI in uvedla
razporejanje s pravičnim deležem, da noben val ene ekipe ne more monopolizirati
vrste. Mediana čakanja na CI je v mesecu dni padla za več kot polovico, dokaz,
da je bilo ozko grlo ves čas skupna, nevidna vrsta.

**Javna uprava.** Ekipa za digitalne storitve državne agencije za dovoljenja je
obdelavo vlog dve leti spremljala kot eno številko pretočnosti »zaprti primeri na
teden«, številka pa je bila videti stabilna. Natančnejša analiza z delitvijo te
številke na odobrene, zavrnjene in po dolgih zamudah od vlagateljev opuščene
primere je ugotovila, da se je stopnja opustitev v istem času skoraj potrojila,
odobritve pa so ostale ravne. Littlov zakon za vrsto referentov je pokazal, da je
delo v teku zraslo daleč čez to, kar je nakazoval naveden povprečni čas obdelave,
torej so se primeri tiho kopičili v stanju, ki ni štelo za »čakanje«. Agencija je
prenovila definicije spremljanja primerov, da pošteno šteje vsak odprt primer, in
dodala zmogljivost referentov, prikrojeno za izkoriščenost pod 85 %, ki se zdaj
spremlja kot stalen operativni cilj ob številki pretočnosti.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos osnovne analize vrst je, da »cevovod se zdi počasen« spremeni v konkretno,
obranljivo odločitev, dodajte rezervo temu skupnemu viru, razdelite to zmešano
metriko na prave sestavine, namesto v nejasen poziv k »hitrejšemu delu«, ki
zgreši dejanski vzrok. Zgornji primer oblačne infrastrukture, prepolovljen čas
čakanja s popravkom zmogljivosti in razporejanja brez spremembe vedenja
posameznih ekip, je vzorec, ki ga ta analiza zanesljivo da: popravek je skoraj
vedno cenejši od zahteve vsem ekipam naprej, naj se hitreje premikajo okoli ozkega
grla, ki ga ne vidijo.

Skupni strošek uvedbe je res nizek. Littlov zakon in spremljanje izkoriščenosti
ne potrebujeta novih orodij poleg tega, kar teme od 2.4 do 2.6 že zahtevajo:
stopnjo prihajanja, delo v teku in cycle time. Naložba je večinoma analitična
disciplina, preverjanje številk druge proti drugi in občasni pregled
izkoriščenosti skupnih virov, preden postanejo naslednje nepojasnjeno
nazadovanje lead time organizacije.

## Protivzorci in pasti

- **Prikrojena zmogljivost skupnega vira natanko povprečni stopnji prihajanja:**
  zagotavlja visoko izkoriščenost in pobegle čakalne čase, ko je povpraševanje
  le za hip neenakomerno.
- **Poročanje le povprečnega čakanja, nikoli percentila:** skrije dolgi rep, ki
  najbolj šteje ljudem, ki v njem čakajo.
- **Mešanje uspeha, odpovedi in preskoka v eno številko pretočnosti:** vektor
  izigravanja v središču te teme. Ekipa pod pritiskom lahko pretočnost naredi
  videti zdravo z dopuščanjem rasti stopnje preskoka, opuščene naloge, tiho
  zavržene prošnje, delo, ki nikoli ni šteto kot odpoved. Varovalo je spremljanje
  stopenj prihajanja, uspeha, odpovedi in preskoka kot štirih ločenih, vidnih
  številk, ista disciplina, ki jo tema 1.2 zahteva pri vsaki metriki v tej
  knjigi, da rastoča stopnja preskoka ne more ostati skrita za ravnim grafom
  pretočnosti.
- **Obravnavanje »naši ljudje so vedno zasedeni« kot pohvale:** je simptom visoke
  izkoriščenosti, glavnega vzroka dolgih, nepredvidljivih čakalnih časov.
- **Nova definicija »v delu« za tiho zmanjšanje dela v teku:** delo premakne v
  neštevno stanje, »blokirano«, »na čakanju«, ne da bi spremenil, koliko časa
  traja dokončanje, in pokvari preverjanje z Littlovim zakonom, ki bi ga sicer
  ujelo.
- **Predpostavka, da model vrst po izgradnji ne potrebuje vzdrževanja:** vzorci
  prihodov in zmogljivosti se nenehno spreminjajo, zastarel model pa daje
  samozavestno napačne napovedi.

## Model zrelosti

- **Raven 1, Začetek:** Nobena vrsta se ne meri izrecno; o čakalnem času se
  razpravlja anekdotično kot o tem, »da se stvari zdijo počasne«.
- **Raven 2, Razvoj:** Stopnja prihajanja, delo v teku in cycle time se
  spremljajo za vsaj en cevovod, a se nikoli ne preverijo z Littlovim zakonom ali
  izkoriščenostjo skupnih virov.
- **Raven 3, Standardizacija:** Littlov zakon je redno preverjanje skladnosti po
  cevovodih, izkoriščenost pa se izrecno spremlja za najpomembnejše skupne vire.
- **Raven 4, Upravljanje:** Stopnje uspeha, odpovedi in preskoka se za vsako
  pomembno vrsto spremljajo ločeno, odločitve o zmogljivosti pa uporabljajo cilje
  izkoriščenosti, ne le povprečno povpraševanje.
- **Raven 5, Orkestracija:** Organizacija glavne cevovode modelira kot vrste
  vrst, sistematično prepoznava prava ozka grla in lahko pokaže konkretne
  spremembe zmogljivosti ali postopkov, sprejete zaradi analize vrst, z
  izmerjenim izboljšanjem čakalnih časov.

## Ideje za razpravo

1. Izberite enega od naših cevovodov dostave in preverite, ali njegove številke danes izpolnjujejo Littlov zakon.
2. Poimenujte en skupni vir v organizaciji, za katerega bi večina rekla, da je »vedno zaseden«, in poiščite dejansko izkoriščenost.
3. Kakšen bi bil naš graf pretočnosti, če bi ga za zadnje četrtletje razdelili na stopnje uspeha, odpovedi in preskoka?
4. Če bi morali letos dodati zmogljivost natanko enemu skupnemu viru, kateremu in kateri dokaz bi to upravičil?

## Ključne ugotovitve

- **Littlov zakon**, delo v teku je stopnja prihajanja krat cycle time, je dokaz,
  ne hevristika, in najcenejše preverjanje notranje skladnosti dostavnih metrik.
- **Čakalni čas raste ostro, ne postopno, ko se izkoriščenost bliža polni
  zmogljivosti.** »Vedno zaseden« obravnavajte kot opozorilo, ne pohvalo.
- **Stopnje prihajanja, uspeha, odpovedi in preskoka** spremljajte ločeno;
  njihovo mešanje v eno številko pretočnosti je osrednji vektor izigravanja te
  teme.
- Večstopenjski cevovod modelirajte kot **vrsto vrst** in vlagajte v stopnjo z
  najslabšo kombinacijo visoke izkoriščenosti in visoke stopnje odpovedi ali
  preskoka, ne v tisto, ki jo je najlažje izboljšati.
- Prednost dajte poceni, sprejemljivim preverjanjem, **Littlovemu zakonu in
  spremljanju izkoriščenosti**, pred polno simulacijo vrst, ki jo le malo ekip
  zmore vzdrževati.

## Viri in nadaljnje branje

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*.
  Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and
  Solve Performance Problems on the Computer Systems You Work With*.
  CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
