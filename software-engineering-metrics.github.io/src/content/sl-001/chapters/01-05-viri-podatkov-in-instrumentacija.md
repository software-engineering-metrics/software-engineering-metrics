# 1.5 Viri podatkov in instrumentacija

## Pregled in motivacija

Metrika je vredna zaupanja le toliko kot podatki pod njo, večina programov
metrik pa porabi veliko več truda za oblikovanje nadzornih plošč kot za
preverjanje cevovoda, ki jih napaja. To je narobe. Lepo oblikovan graf na
nedosledni, samoporočani ali tiho pokvarjeni instrumentaciji je slabši kot
nobenega grafa, ker je videti avtoritativen, čeprav je napačen. Ta tema govori o
neuglednem temelju, ki ga preostanek knjige predpostavlja: od kod inženirski
podatki v resnici prihajajo, kdaj avtomatizirani instrumentaciji zaupati bolj
kot samoporočanju in katere odpovedi kakovosti podatkov tiho razveljavijo
metriko, preden kdo opazi.

Podatki programskega inženirstva izvirajo iz peščice vrst virov z različno
zanesljivostjo. Sistem za nadzor različic in cevovodi [CI/CD](https://en.wikipedia.org/wiki/CI/CD) ustvarjajo
objektivne, časovno žigosane, težko ponarejljive zapise dogajanja. Sledilniki
nalog in orodja za vodenje projektov ustvarjajo zapise, ki so odvisni od tega,
da ljudje stanje posodabljajo pravilno in sproti, kar pogosto počnejo
nedosledno. Ankete ustvarjajo samoporočane podatke, neprecenljive za stvari, ki
jih noben sistem ne more opazovati, kot je zadovoljstvo, a podvržene
pristranskosti spomina in družbeni zaželenosti. Platforme za opazljivost
ustvarjajo sistemsko telemetrijo, ki je objektivna, a pokriva le
instrumentirano. Če veste, v katero kategorijo sodi podatek metrike, veste,
koliko mu zaupati in na katere odpovedi paziti.

V obsegu velikih podjetij in javne uprave se težave s kakovostjo podatkov
kopičijo, ker razdalja med izvorom podatka in njegovo končno rabo na plošči
raste skozi več sistemov, integracij in pretvorb. Polje, ki v izvornem sistemu
pomeni eno, lahko do poročevalske plasti pomeni nekaj subtilno drugega in nihče
naprej po verigi ne opazi, ker je številka še vedno videti verjetna. Prav
urejena instrumentacija je manj vznemirljiva od pravih okvirov, a je temelj, na
katerem stoji vse drugo v tej knjigi.

## Ključna načela

- **Instrumentacijo imejte raje kot samoporočanje povsod, kjer sistem dogodek
  lahko opazuje neposredno.** Časovni žig uvedbe iz cevovoda je zanesljivejši
  od števila uvedb, ki ga sporoči ekipa.
- **Samoporočanje uporabljajte le za tisto, česar ni mogoče opazovati
  neposredno.** Zadovoljstvo, zaznano trenje in dobro počutje nimajo sistema
  zapisov; vprašajte neposredno in anketo dobro zasnujte (tema 3.7).
  Samoporočanje prihranite prav za to kategorijo.
- **Podatki vsake metrike imajo izvorni sistem, metodo zbiranja in znan način
  odpovedi.** Dokumentirajte vse troje, ne le definicije.
- **Kakovost podatkov propada tiho.** Cevovod, ki je pred letom deloval
  pravilno, je danes morda tiho pokvarjen, plošča pa bo brez pritožbe še naprej
  prikazovala napačno številko.
- **Instrumentirajte na točki resnice, ne za prevodom.** Vsak skok med dogodkom
  in ploščo je priložnost, da se pomen odmakne.

## Priporočila

### Preden metriki zaupate, jo povežite z njenim dejanskim izvornim sistemom

Za vsako metriko na plošči imenujte konkretni sistem, ki ustvari osnovni
dogodek: cevovod CI/CD za uvedbe, gostitelj nadzora različic za commite in
združitve, sledilnik incidentov za izpade, anketno platformo za samoporočano
zadovoljstvo. Če natančnega sistema ne znate imenovati, v resnici ne veste, od
kod številka prihaja, in ne morete oceniti njene zanesljivosti. To povezovanje je
predpogoj za listino upravljanja iz teme 1.4, ne ločena vaja.

### Instrumentirajte pri dogodku, ne pri poročilu

Najzanesljivejši podatki dogodek zajamejo samodejno v trenutku, ko se zgodi:
cevovod zabeleži uvedbo takoj po zaključku, sistem za nadzor različic zabeleži
združitev takoj, ko pristane. Podatki, ki so odvisni od tega, da se človek
pozneje spomni posodobiti stanje, označiti nalogo kot »opravljeno« ali ročno
vpisati uvedbo v preglednico, izgubljajo točnost, dlje ko so od dejanskega
dogodka in bolj ko je odgovorni zaseden. Kjer obstaja avtomatiziran dogodek, ga
imejte raje kot človeško poročani nadomestek istega dejstva.

### Ankete prihranite za tisto, kar lahko pove le človek

Nekaterih stvari iz sistemske telemetrije res ni mogoče opazovati: ali se
inženirju njegovo delo zdi smiselno, ali je postopek frustrirajoč, ali tveganje
izgorelosti narašča. Za to je treba vprašati neposredno in dobro zasnovana
anketa (mehaniko obravnava tema 3.7) je pravo orodje. Napaka je uporabiti
samoporočanje za stvari, ki bi jih sistem lahko opazoval neposredno, na primer
prositi inženirje, naj ocenijo svojo pogostost uvajanja, namesto da jo potegnete
iz cevovoda, kar v podatke, ki bi lahko bili objektivni, vnese nepotreben šum in
pristranskost.

### Preverjanja kakovosti podatkov vgradite v sam cevovod

Cevovode metrik obravnavajte enako strogo kot produkcijsko kodo: dodajte
samodejna preverjanja, ki opozorijo, ko vir neha pošiljati podatke, ko se
porazdelitev polja nepričakovano premakne ali ko število nepričakovano pade na
nič. Plošča, ki tiho prikazuje zastarele ali pokvarjene podatke, kot da so
aktualni, je slabša od plošče, ki vidno pokaže »podatki niso na voljo«, ker
prva zaupanje razjeda neopazno, druga pa vsaj pove resnico o svojih omejitvah.

### Ob definiciji dokumentirajte tudi metodo zbiranja

Definicija metrike (»lead time za spremembe«) ni popolna brez metode zbiranja
(merjeno od časovnega žiga prvega commita v nadzoru različic do žiga
produkcijske uvedbe v cevovodu, brez vej za nujne popravke). Dve ekipi z enako
definicijo, a različnima metodama bosta še vedno ustvarili neprimerljivi
številki. Obe zapišite v listino metrik iz teme 1.4 in spremembo katerekoli
obravnavajte kot spremembo, ki zahteva enak dokumentiran pregled.

## Kompromisi: prednosti in slabosti

| Vrsta vira | Prednosti | Slabosti |
| --- | --- | --- |
| Avtomatizirana instrumentacija cevovoda (CI/CD, nadzor različic) | Objektivna, časovno žigosana, težko ponarejljiva, malo tekočega dela | Zahteva začetno inženirsko naložbo za gradnjo in vzdrževanje |
| Podatki sledilnika nalog in vodenja projektov | Široko dostopni, ekipam domači | Odvisni od človeške vestnosti; med ekipami pogosto nedosledni |
| Ankete in samoporočanje | Edini vir subjektivne izkušnje (zadovoljstvo, dobro počutje) | Pristranskost spomina, družbena zaželenost, utrujenost od odgovarjanja |
| Platforme za opazljivost in telemetrijo | Bogat sistemski signal v realnem času | Pokrivajo le izrecno instrumentirano; v velikem obsegu so lahko drage |

Osrednja napetost je **objektivnost proti pokritosti**. Avtomatizirana
instrumentacija je najzanesljivejši vir, a subjektivne izkušnje sploh ne more
opazovati, ankete pa sežejo natanko tja, kamor avtomatizacija ne more, a nosijo
resnično tveganje pristranskosti. Napetost razrešite z avtomatizirano
instrumentacijo povsod, kjer je dogodek mogoče neposredno opazovati,
samoporočanje pa prihranite izrecno in samo za tisto, kar res zahteva vprašati
človeka, nikoli kot len nadomestek podatkov, ki bi jih sistem lahko dal.

## Vprašanja za razpravo z ekipo

1. **Ali lahko za naših pet najpomembnejših metrik imenujemo natančen izvorni
   sistem in metodo zbiranja ali predpostavljamo definicijo, ne da bi vedeli, od
   kod podatki prihajajo?** To je presenetljivo pogosta vrzel: metriko prevzamejo
   iz okvira ali privzete plošče dobavitelja in nihče v ekipi ne ve, kateri
   sistem ustvarja podatke in kako. Kot skupinsko vajo izsledite vsako do izvora.

2. **Katere naše metrike se za nekaj, kar bi sistem lahko opazoval neposredno,
   zanašajo na samoporočanje in kaj bi bilo potrebno, da ga nadomestimo s pravo
   instrumentacijo?** Samoporočana števila uvedb, ure dela in lastne ocene cycle
   time so pogosti primeri napačnega vira za nekaj, kar avtomatizacija zajame
   zanesljiveje. Prepoznajte jih in najprej zamenjajte tiste z najvišjimi
   vložki.

3. **Kako bi vedeli, da se je eden od naših podatkovnih cevovodov tiho
   pokvaril?** Večina organizacij pokvarjen cevovod metrik odkrije šele, ko kdo
   opazi neverjetno številko, kar lahko traja mesece. Pogovorite se, ali imajo
   vaši cevovodi danes samodejna preverjanja zdravja, in če ne, kateri jih
   najbolj potrebujejo.

4. **Kje je prevod med sistemi spremenil pomen metrike, ne da bi se kdo tako
   namenoma odločil?** Polje, ki v izvornem sistemu pomeni eno, lahko po
   integraciji ali migraciji pomeni nekaj subtilno drugega, nastala številka pa
   je videti verjetna, čeprav je napačna. Preglejte celotno podatkovno pot
   najbolj posledične metrike in poiščite točke prevoda.

5. **Ali v listini metrik dokumentiramo metode zbiranja, ne le definicij?** Dve
   ekipi si lahko delita ime in definicijo metrike, a jo računata po različnih
   metodah, zato številke v resnici niso primerljive. Vzorec listin preglejte
   glede te vrzeli.

6. **Kako ločimo pravi trend od artefakta kakovosti podatkov, ko se številka
   nepričakovano premakne?** Nenaden premik je pogosto prvi znak resnične
   spremembe ali pokvarjenega cevovoda, razlikovanje pa zahteva dovolj dobro
   poznavanje vira za hitro preiskavo. Pogovorite se o dejanskem postopku ekipe
   ob zadnjem nepojasnjenem premiku.

## Pogled po sektorjih

**Startup.** Pri majhnem naboru orodij večina metrik lahko pride neposredno od
ponudnika CI/CD, gostitelja nadzora različic in lahkega anketnega orodja, brez
gradnje lastnih cevovodov. Tveganje je, da ekipa zaradi hitrosti preskoči celo
osnovna preverjanja; petminutno samodejno preverjanje, da vir še pošilja
dogodke, je poceni zavarovanje pred tihim letenjem na slepo.

**Malo podjetje.** Oprite se na vgrajeno poročanje obstoječih orodij namesto na
lastne cevovode, ki jih nimate zmogljivosti vzdrževati. Izrecno povejte, katere
številke prihajajo iz avtomatiziranih sistemov in katere so ocene, ki jih kdo
vtipka v preglednico, ker imajo zelo različno zanesljivost, tudi če končajo na
isti strani.

**Veliko podjetje.** Težave s kakovostjo podatkov se kopičijo čez integracije,
migracije in meje poslovnih enot. Vlagajte v centralizirane, dobro nadzorovane
podatkovne cevovode za najbolj posledične metrike, samodejna preverjanja
kakovosti uvedite kot standardno prakso in pri primerjavi metrik med enotami
revidirajte metode zbiranja, ne le definicij.

**Javna uprava.** Izvor podatkov ima lahko pravno in revizijsko težo:
objavljena številka o uspešnosti bo morda morala prestati zunanjo revizijo ne
le vrednosti, temveč celotne verige zbiranja. Rodovnik podatkov izrecno
dokumentirajte, zgodovinske zapise o metodah zbiranja hranite tudi po
spremembi metodologije in bodite pripravljeni natančno pokazati, kako je
številka nastala, ne le, kaj trenutno kaže.

## Primeri

**Veliko podjetje.** Inženirsko vodstvo finančne družbe je dve leti spremljalo
»lead time za spremembe«, preden je odkrilo, da je migracija podatkovnega
cevovoda pred osemnajstimi meseci tiho zamenjala vir časovnega žiga s prvega
commita na odprtje pull requesta in navidezni lead time v povprečju skrajšala
za več ur pri vseh ekipah, ne da bi kdo to opazil ali odobril. Popravek je
uvedel preverjanje kakovosti, ki porazdelitev vsake metrike primerja iz tedna v
teden in statistično nenavadne premike označi za človeški pregled, ter v
naslednjem letu ujel še dve tihi težavi v cevovodu.

**Javna uprava.** Javna plošča o zanesljivosti storitev prometne agencije se je
opirala na mešanico samodejne telemetrije senzorjev in ročno vnesenih poročil o
incidentih iz regionalnih pisarn. Revizija je pokazala, da regije z manj kadra
manjše incidente sistematično premalo poročajo, ne iz nepoštenosti, temveč ker
je ročni vnos tekmoval za čas z nujnejšim delom, zato je bila objavljena
zanesljivost boljša od resničnosti prav v regijah, ki si najmanj lahko
privoščijo, da bi podhranjeno vzdrževanje ostalo neopaženo. Agencija je ročni
vnos, kjer je bilo mogoče, nadomestila s samodejnim beleženjem, ki ga sprožijo
senzorji, ob objavljeni številki pa dodala dokumentirano oceno pokritosti
ročnega poročanja.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos trdne instrumentacije je zaupanje: vodstvo, ki zaupa podatkom, lahko
ukrepa odločno, ekipa, ki jo je opekel tiho pokvarjen cevovod, pa začne dvomiti
o vsaki številki, kar upočasni vsako odločitev, odvisno od metrik. Ta izguba
zaupanja je draga in težko popravljiva ter pogosto traja veliko dlje za obnovo,
kot bi stala izvirna naložba v instrumentacijo.

Skupni stroški lastništva dobre instrumentacije zajemajo začetno inženirsko
delo za zanesljive cevovode in tekoči strošek spremljanja kakovosti podatkov,
kar je oboje lahko premalo financirati, ker nobeno ne ustvari lastne vidne
ploščice. To premalo financiranje je lažno varčevanje: odkritje tiho
pokvarjenega cevovoda po mesecih odločitev na slabih podatkih stane veliko več
kot preverjanja zdravja, ki bi ga ujela prvi dan.

## Protivzorci in pasti

- **Zaupanje številki brez poznavanja izvornega sistema:** metrika, prevzeta iz
  okvira ali privzete nastavitve dobavitelja, ne da bi kdo izsledil, od kod
  podatki pridejo.
- **Samoporočanje tistega, kar bi sistem lahko opazoval neposredno:** v podatke,
  ki bi lahko bili objektivni, vnese nepotreben šum in pristranskost.
- **Brez samodejnih preverjanj kakovosti v cevovodu metrik:** tiho pokvarjen
  cevovod lahko mesece neopazno prikazuje napačne številke.
- **Dokumentiranje le definicije, ne metode zbiranja:** dve ekipi z enakim
  imenom metrike lahko računata neprimerljivi številki.
- **Plošča, ki prikazuje »0« ali zastarele podatke kot aktualne, brez znaka o
  odpovedi vira:** slabše od vidnega sporočila »podatki niso na voljo«.
- **Podhranjene regije ali ekipe, ki zaradi bremena ročnega vnosa sistematično
  premalo poročajo:** vrzel v kakovosti, ki se ujema prav s področji, ki
  potrebujejo največ pozornosti.

## Model zrelosti

- **Raven 1, Začetek:** Nihče metrike ne zna zanesljivo izslediti do izvornega
  sistema; cevovodi nimajo preverjanj zdravja in odpovedi ostanejo neopažene.
- **Raven 2, Razvoj:** Nekatere metrike imajo dokumentirane vire, metode
  zbiranja pa so nedosledne, preverjanja kakovosti pa v najboljšem primeru
  priložnostna.
- **Raven 3, Standardizacija:** Vsaka upravljana metrika dokumentira izvorni
  sistem in metodo zbiranja; kjer je dogodek mogoče neposredno opazovati, imajo
  avtomatizirani cevovodi prednost pred samoporočanjem.
- **Raven 4, Upravljanje:** Samodejna preverjanja kakovosti nadzorujejo vsak
  posledični cevovod in anomalije označujejo za pregled, rodovnik podatkov pa je
  dokumentiran in revizibilen.
- **Raven 5, Orkestracija:** Organizacija kakovost podatkov obravnava kot
  prvovrstno inženirsko disciplino z lastnim nadzorom in odzivom na incidente ter
  lahko na zahtevo dokaže celoten izvor vsake objavljene metrike.

## Ideje za razpravo

1. Bi lahko zdaj, v živo na tem sestanku, izsledili naše tri glavne metrike do natančnega izvornega sistema?
2. Katere trenutne metrike se za nekaj, kar bi sistem lahko izmeril neposredno, zanašajo na samoporočanje?
3. Ali ima kateri od naših cevovodov metrik danes samodejna preverjanja zdravja?
4. Kdaj smo nazadnje odkrili tiho pokvarjen cevovod in kako dolgo je bil napačen?
5. Kje ročni vnos podatkov ustvarja vrzel med poročano in dejansko resničnostjo?

## Ključne ugotovitve

- **Avtomatizirano instrumentacijo** imejte raje kot samoporočanje povsod, kjer
  sistem dogodek lahko neposredno opazuje; samoporočanje prihranite za res
  subjektivno izkušnjo.
- Vsaka metrika potrebuje dokumentiran **izvorni sistem in metodo zbiranja**,
  ne le definicije.
- Kakovost podatkov **propada tiho**; samodejna preverjanja vgradite v cevovod,
  namesto da okvaro odkrijete po naključju.
- Instrumentirajte **pri dogodku**, ne za prevodom, da zmanjšate odmik med
  dogajanjem in prikazom.
- Strošek tiho pokvarjenega cevovoda, mesecev odločitev na slabih podatkih, daleč
  presega strošek preverjanj, ki bi ga ujela.

## Viri in nadaljnje branje

- *Observability Engineering*, by Charity Majors, Liz Fong-Jones, and George
  Miranda (načela zasnove instrumentacije in telemetrije).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (pristop k instrumentaciji za metrikami DORA).
- *Data Quality: The Accuracy Dimension*, by Jack E. Olson (koncepti kakovosti
  podatkov, uporabni za cevovode metrik).
- *How to Measure Anything*, by Douglas W. Hubbard (merilne metode za količine,
  ki se zdijo težko neposredno opazljive).
