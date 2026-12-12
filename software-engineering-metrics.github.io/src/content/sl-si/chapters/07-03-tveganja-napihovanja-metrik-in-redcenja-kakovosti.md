# 7.3 Tveganja napihovanja metrik in redčenja kakovosti

## Pregled in motivacija

Ta tema neposredno in konkretno poimenuje dva načina odpovedi, pred katerima se
mora, kot je svarila tema 7.1, varovati ves okvir knjige, ko razvoj ob pomoči UI
postane običajna praksa: **napihovanje metrik**, rast številk brez ustrezne
prave vrednosti, in **redčenje kakovosti**, postopno razjedanje kakovosti kode,
ki prehiteva trenutno zmožnost panoge, da ga z obstoječimi praksami pregledov in
testiranja zazna. To nista novi kategoriji tveganja, ki ju knjiga ni imenovala:
napihovanje metrik je Goodhartov zakon iz teme 1.2 in izigravanje z
nadomestkom iz teme 1.2 v velikem obsegu, redčenje kakovosti pa vrzel med
pokritostjo in učinkovitostjo iz teme 4.2 in skrb za ubežne napake iz teme 5.1,
oboje okrepljeno. Novo je, da generativna UI obe odpovedi hkrati ustvarja
hitreje in v večjem obsegu, kot jih je večina obstoječih varoval organizacij
zasnovanih za ujetje.

Konkretni mehanizem, ki ga ta tema obravnava, je subtilen: koda, ustvarjena z
UI, je zelo pogosto videti pravilna. Sledi znanim idiomom, uporablja verjetna
imena spremenljivk in površno branje prestane veliko zanesljiveje kot tipična
res malomarna človeška koda, prav zato, ker se je učila na ogromnem korpusu kode,
ki je bila videti pravilna. Zato so napake, ustvarjene z UI, za človeškega
pregledovalca težje ujemljive z vzorčnim prepoznavanjem »ali je to videti prav«,
ki ujame veliko človeških hroščev, ker je različica UI v statističnem pomenu
posebej optimizirana za videti prav, ne glede na to, ali res je.

Za velike ekipe se tveganja te teme z obsegom kopičijo na način, ki naj posebej
skrbi velika podjetja in javne organizacije: napihovanje metrik po desetinah
ekip hkrati lahko po vsej organizaciji ustvari lažni signal izboljšane
produktivnosti, ki ga je mogoče razplesti šele po precejšnjem času in analizi,
natanko kot je pokazal finančni primer iz teme 7.1. Redčenje kakovosti, ki
prehiteva zmožnost zaznavanja, je še resnejše v reguliranih, varnostno kritičnih
ali z javnim zaupanjem povezanih okoljih, kjer ima neodkrita napaka v produkciji
posledice daleč onkraj neposredne inženirske skrbi.

## Ključna načela

- **Napihovanje metrik in redčenje kakovosti sta okrepljeni različici tveganj, ki
  ju knjiga že imenuje,** ne povsem novi kategoriji; obstoječa varovala še
  veljajo, a morajo delati težje.
- **Lastnost »videti pravilno« kode, ustvarjene z UI, posebej oteži, da bi
  pregled z vzorčnim prepoznavanjem ujel subtilne napake.** To je ločeno tveganje
  od običajne človeške napake.
- **Hitrost premika lahko prehiti zmožnost organizacije, da prilagodi
  varovala,** kar ustvari pravo, časovno omejeno okno izpostavljenosti.
- **Obstoječe metrike kakovosti (del 4) ostajajo dragocene, a morda potrebujejo
  ponovno umeritev,** ne zamenjave, v luči novega profila tveganja.
- **V samo zmožnost zaznavanja je treba namerno vlagati,** ker so bile prakse
  pregledov in testiranja, ki jih knjiga obravnava, zasnovane, preden je to
  tveganje obstajalo v takem obsegu.

## Priporočila

### Za delo z veliko UI znova umerite pragove stopnje neuspešnih sprememb in ubežnih napak

Kjer ekipa ali področje kode močno uporablja pomoč UI, uporabite po resnosti
obteženo spremljanje iz tem 2.10 in 5.1 s povečano občutljivostjo vsaj, dokler
organizacija ne zgradi dovolj dokazov (tema 7.2), ali zgodovinsko razmerje med
temi metrikami in pravim tveganjem za delo ob pomoči UI še velja nespremenjeno.
To ponovno umeritev obravnavajte kot začasno držo zbiranja dokazov, ne kot
trajno, nepreverjeno predpostavko v eno ali drugo smer.

### Vlagajte posebej v zmožnost zaznavanja, odporno na težavo »videti pravilno«

Običajen pregled kode, ki se močno opira na vzorčno prepoznavanje pregledovalca,
kaj je videti prav, je posebej oslabljen proti verjetni, a subtilno napačni kodi,
ustvarjeni z UI. Ustrezno več vlagajte v načine zaznavanja, ki se ne opirajo na
vizualno ujemanje vzorcev: [mutacijsko
testiranje](https://en.wikipedia.org/wiki/Mutation_testing) (tema 4.2), ki preizkusi dejansko vedenje namesto videza, in
testiranje na lastnostih ali invariantah, ki preverja logično pravilnost namesto
površinske verjetnosti, sta prav zaradi tega premika nesorazmerno vrednejša.

### Napihovanje metrik opazujte po vsem cevovodu dostave, ne le pri ustvarjanju kode

Napihovanje metrik zaradi razvoja z UI ni omejeno na fazo kodiranja; lahko se
širi po vsej verigi cycle time (tema 2.6): večji obseg pull requestov,
ustvarjenih z UI, lahko napihne metrike pretočnosti pull requestov (tema 2.9),
tudi ko koristni signal, ki ga je metrika izvirno zajemala, prava pretočnost
ekipe, ostaja raven ali se po upoštevanju bremena pregledov in stroška popravkov
celo zmanjša. Ta vzorec širjenja preglejte po celotnem naboru metrik, ne le pri
najočitnejših, neposredno z UI povezanih.

### Zgradite izrecen, časovno omejen načrt ponovne umeritve namesto trajne drže suma

Povečan nadzor, ki ga ta tema priporoča, je ustrezen v obdobju dejavnega
sprejemanja in negotovosti, a ne sme neomejeno postati trajen, nepreverjen davek
na delo ob pomoči UI. Ko organizacija z disciplino merjenja iz teme 7.2 zbira
prave dokaze, pragove in varovala popravljajte po tem, kar dokazi dejansko
pokažejo, zaostrite, kjer je tveganje potrjeno, sprostite, kjer ni, namesto da
tveganje povsem prezrete ali vsak del kode ob pomoči UI obravnavate s trajnim,
nerazlikujočim sumom ne glede na nabirajoče se dokaze.

### To tveganje sporočajte pregledno, ne kot razlog za upor sprejetju UI

Napotke te teme predstavite kot upravljanje tveganj res dragocene nove
zmogljivosti, ne kot argument proti razvoju ob pomoči UI nasploh. Organizacija, ki
ta konkretna, poimenovana tveganja jasno sporoča in proti njim zgradi sorazmerna
varovala, natanko kot knjiga priporoča pri vsaki drugi metriki in tehniki, pomoč
UI sprejme varneje in vzdržneje kot tista, ki tveganje prezre ali ga obravnava
kot razlog za splošen upor res koristnemu naboru orodij.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez ponovne umeritve, delo z UI obravnavati enako kot človeško | Preprosto, brez spremembe postopka | Spregleda konkreten, z dokazi nakazan povišan profil tveganja |
| Splošen, trajen povečan nadzor vse kode ob pomoči UI | Kratkoročno največje zmanjšanje tveganja | Nevzdržen davek na res dragoceno zmogljivost; prezre nabirajoče se dokaze |
| Časovno omejena, na dokazih utemeljena ponovna umeritev | Uravnoteži upravljanje tveganj in vzdržno sprejemanje | Zahteva tekočo disciplino merjenja (tema 7.2), da veste, kdaj sprostiti nadzor |
| Naložba v zaznavanje, odporno na napake, ki so videti pravilne | Neposredno in trajno obravnava konkretno novo tveganje | Zahteva vnaprejšnjo naložbo v infrastrukturo za mutacijsko testiranje in testiranje na lastnostih |

Osrednja napetost je **previdnost proti hitrosti sprejemanja**. Pretirana, trajna
previdnost zapravi velik del prave vrednosti razvoja ob pomoči UI; premalo
previdnosti tvega napihovanje metrik in redčenje kakovosti, ki ju tema imenuje,
morda v velikem obsegu, preden se zaznata. Napetost razrešite s časovno omejenim
pristopom na dokazih, ki ga ta tema priporoča: povečan nadzor zdaj, umerjen
navzdol ali navzgor, ko se nabirajo pravi dokazi iz discipline merjenja teme 7.2,
namesto trajne splošne politike ali nepreverjene predpostavke, da se nič ni
spremenilo.

## Vprašanja za razpravo z ekipo

1. **Smo pragove stopnje neuspešnih sprememb ali ubežnih napak za delo z veliko
   UI znova umerili ali nespremenjene uporabljamo pragove iz časa pred UI?** Če
   nespremenjene, se pogovorite, ali to odraža namerno, na dokazih utemeljeno
   odločitev ali preprosto odsotnost pozornosti vprašanju.

2. **Imamo metode zaznavanja, kot je mutacijsko testiranje, ki se ne opirajo na
   vizualno ujemanje vzorcev pregledovalca, ali je postopek pregledov povsem
   odvisen od človeških oči, ki presojajo, ali je koda »videti prav«?** To je
   konkretna ranljivost, ki jo ta tema prepozna; trenutno zmožnost zaznavanja
   pošteno ocenite proti njej.

3. **Se je napihovanje metrik razširilo onkraj faze kodiranja v metrike pull
   requestov ali uvajanj in ali bi to trenutno opazili?** Preglejte celotno verigo
   cycle time in iščite ta vzorec širjenja, ne le najočitnejše izvorne točke.

4. **Ali trenutni povečani nadzor kode ob pomoči UI, če obstaja, temelji na
   nabranih dokazih ali je nepreverjena, neomejena privzeta drža, ki je nikoli
   niste premislili?** Pogovorite se, kateri dokazi bi se morali nabrati, preden
   bi trenutna varovala sprostili ali dodatno zaostrili.

5. **Kako notranje sporočamo tveganja te teme: kot razlog za previdnost in
   sorazmerna varovala ali kot neizrečen argument proti sprejetju UI nasploh?**
   Bodite pošteni glede tega, kako pogovor v ekipi v resnici pristane, ker
   sporočilo, sprejeto kot splošen upor, redko rodi sorazmeren, na dokazih
   utemeljen odziv, ki ga tema priporoča.

6. **Kako bi bilo videti, če bi organizacija šele po precejšnjem obsegu odkrila,
   da sta napihovanje metrik in redčenje kakovosti potekala hkrati in neopažena?**
   Ta konkretni, nekoliko neprijetni scenarij je vredno izrecno imenovati kot
   konkretno odpoved, ki jo varovala te teme skušajo preprečiti.

## Pogled po sektorjih

**Startup.** Hitro sprejemanje ob omejeni zmogljivosti pregledov naredi tveganja
te teme posebej ostra za majhno ekipo; težavo zaznavanja »videti pravilno« je z
manj številnimi, manj specializiranimi pregledovalci težje ujeti. Zgodaj vlagajte
vsaj v lahko mutacijsko testiranje najbolj kritičnih poti, četudi celovita
pokritost še ni izvedljiva.

**Malo podjetje.** Formalni postopki ponovne umeritve so v tem obsegu verjetno
nepotrebni, a preprosto, izrecno zavedanje, da koda, ustvarjena z UI, zasluži
malo bolj skeptično branje kot običajno, prav zato, ker je navadno videti bolj
samozavestno pravilna, kot je v resnici, ne stane nič in neposredno obravnava
osrednjo skrb te teme.

**Veliko podjetje.** Napihovanje metrik in redčenje kakovosti se v obsegu
bistveno kopičita, ker je lažni signal ali neodkrita težava s kakovostjo po
desetinah ekip hkrati veliko posledičnejša in veliko težje razpletljiva kot ista
težava v eni ekipi. Namerno vlagajte v nadgradnje zmožnosti zaznavanja po
organizaciji (infrastruktura za mutacijsko testiranje, sprejetje testiranja na
lastnostih) in v časovno omejeno disciplino ponovne umeritve, ki jo tema
priporoča, centralno spremljano.

**Javna uprava.** Posledice neodkritega redčenja kakovosti so posebej resne v
reguliranih, varnostno kritičnih ali z javnim zaupanjem povezanih okoljih, pogostih
v vladnih sistemih. Povečan, na dokazih utemeljen nadzor uporabite posebej pri
spremembah ob pomoči UI na poteh kode z visokimi posledicami (tu podobno velja
logika obtežitve po izpostavljenosti in izkoristljivosti iz teme 6.4) in bodite
pripravljeni revizorju ali nadzornemu organu natančno pokazati, katera zmožnost
zaznavanja proti temu konkretnemu tveganju obstaja.

## Primeri

**Veliko podjetje.** Inženirska ekipa zavarovalnice za obravnavo zahtevkov je
široko sprejela programersko pomoč UI in šest mesecev pozneje opazila postopno,
a merljivo rast ubežnih napak posebej v zapleteni pogojni logiki, vrsti kode, kjer
je subtilno napačno obravnavo robnih primerov orodjem UI najlažje verjetno
ustvariti in pregledovalcu najtežje ujeti le z ogledom. Preiskava je potrdila
vzorec »videti pravilno«, ki ga tema opisuje: napakasta koda je dosledno
uporabljala idiomatske, znane vzorce, ki so prestali pregled, ne da bi sprožili
tak nadzor, kot bi ga morda sprožil očitno nenavaden ali neroden kos človeške
kode. Odziv ekipe je mutacijsko testiranje po vsem podjetju ciljal posebej na
zapleteno pogojno logiko, metodo zaznavanja, odporno na težavo površinske
verjetnosti, in v dveh četrtletjih izmeril občutno zmanjšanje prav te kategorije
napak.

**Javna uprava.** Davčna uprava, ki je razvoj ob pomoči UI preizkušala pri delu
vzdrževanja stroja za izračune, je od začetka vgradila časovno omejeno disciplino
ponovne umeritve, ki jo ta tema priporoča, z izrecnim šestmesečnim obdobjem
zbiranja dokazov s strožjimi zahtevami pregleda za spremembe logike izračunov ob
pomoči UI. Zbrani dokazi niso pokazali statistično pomembne razlike v stopnji
napak pri dobro zamejenih, ozkih spremembah, so pa potrdili povišano tveganje pri
širših, arhitekturno pomembnejših spremembah ob pomoči UI. Nastala politika
agencije je povečan nadzor za kategorijo ozkih sprememb sprostila, za
arhitekturno pomembne pa ga ohranila in celo okrepila, sorazmeren, na dokazih
utemeljen izid, ki ga ne »brez ponovne umeritve« ne »splošen trajni nadzor« ne bi
dala.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos namernega varovanja pred napihovanjem metrik in redčenjem kakovosti je
izogib natanko scenariju iz zgornjega primera zavarovalnice: neodkrita, postopno
kopičeča se težava s kakovostjo, ki jo odkriti in sanirati za nazaj stane veliko
več, kot bi proaktivno stala naložba v zaznavanje, infrastruktura za mutacijsko
testiranje, ciljana na najbolj tvegano kodo.

Skupni stroški lastništva zajemajo naložbo v zmožnost zaznavanja, ki jo ta tema
priporoča, in tekočo disciplino ponovne umeritve po dokazih namesto ene od
skrajnosti, trajnega suma ali trajne nepozornosti. Ta strošek je skromen in
časovno omejen glede na tveganje pomembne, obsežne težave s kakovostjo, ki
ostane neodkrita prav zato, ker je bila po naravi ustvarjanja kode v teh orodjih
oblikovana tako, da je proti obstoječim postopkom pregledov organizacije videti
pravilna.

## Protivzorci in pasti

- **Nespremenjena uporaba pragov in metod zaznavanja iz časa pred UI:** spregleda
  konkreten, z dokazi nakazan povišan profil tveganja.
- **Popolno zanašanje na pregled z vzorčnim prepoznavanjem za kodo, ustvarjeno z
  UI:** posebej ranljivo za težavo »videti pravilno«, ki jo tema prepozna.
- **Spregled širjenja napihovanja metrik onkraj točke ustvarjanja kode:** lažni
  signal se lahko neopažen razširi po vsem cevovodu dostave.
- **Trajen, nepreverjen splošen nadzor brez ponovne umeritve po dokazih:**
  nevzdržno zapravlja velik del prave vrednosti razvoja ob pomoči UI.
- **Sporočanje tveganj te teme kot splošnega upora sprejetju UI namesto
  sorazmernega upravljanja tveganj:** spodkopava tako varnost kot sprejetje.
- **Brez naložbe v zmožnost zaznavanja za ta novi profil tveganja:** pusti
  organizacijo odvisno od metod pregledov, za katere je tema pokazala, da so
  posebej oslabljene.

## Model zrelosti

- **Raven 1, Začetek:** Ni zavedanja o tveganju napihovanja metrik ali redčenja
  kakovosti pri razvoju ob pomoči UI; obstoječa varovala in metode zaznavanja se
  uporabljajo nespremenjeni.
- **Raven 2, Razvoj:** Nekaj zavedanja obstaja, ponovna umeritev pa je priložnostna
  in naložbe v zaznavanje za to tveganje ni.
- **Raven 3, Standardizacija:** Ponovno umerjeni pragovi in metode zaznavanja,
  odporne na težavo »videti pravilno« (mutacijsko testiranje in testiranje na
  lastnostih), se dosledno uporabljajo za delo ob pomoči UI.
- **Raven 4, Upravljanje:** Časovno omejena, na dokazih utemeljena disciplina
  ponovne umeritve dejavno prilagaja nadzor po nabranih podatkih, širjenje
  napihovanja metrik pa se dejavno spremlja po vsem cevovodu.
- **Raven 5, Orkestracija:** Organizacija ima zrelo, sorazmerno, nenehno
  razvijajočo se držo upravljanja tveganj razvoja ob pomoči UI, pregledno
  sporočano, ki ne zapravlja vrednosti s pretirano previdnostjo in organizacije ne
  izpostavlja neodkritemu redčenju kakovosti.

## Ideje za razpravo

1. Smo v lastni kodi, ustvarjeni z UI, videli zgodnje znake vzorca napak, ki so videti pravilne?
2. Katera metoda zaznavanja bi to konkretno tveganje pri nas obravnavala najneposredneje?
3. Se je napihovanje metrik zaradi pomoči UI razširilo v katero od metrik cevovoda v nadaljevanju?
4. Ali naš trenutni nadzor kode ob pomoči UI temelji na dokazih ali na nepreverjeni privzeti drži?
5. Kako ekipa napotke te teme dejansko sprejema: kot upravljanje tveganj ali kot upor sprejetju UI?

## Ključne ugotovitve

- Napihovanje metrik in redčenje kakovosti sta **okrepljeni različici tveganj, ki
  ju knjiga že imenuje,** in zahtevata, da obstoječa varovala delajo težje, ne
  povsem novih okvirov.
- Nagnjenost kode, ustvarjene z UI, k temu, da je **»videti pravilna«,** posebej
  slabi običajni pregled z vzorčnim prepoznavanjem.
- Vlagajte v **metode zaznavanja, odporne na površinsko verjetnost,** zlasti v
  mutacijsko testiranje in testiranje na lastnostih.
- Uporabite **časovno omejeno, na dokazih utemeljeno držo ponovne umeritve,** ne
  trajnega splošnega suma ali trajnega nepreverjenega zaupanja.
- **To tveganje sporočajte kot sorazmerno upravljanje tveganj,** ne kot argument
  proti sprejetju UI, da podprete tako varnost kot vzdržno rabo.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (disciplina parjenja hitrosti in stabilnosti, ki jo
  ta tema uporablja za novo kategorijo tveganja).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of
  Mutation Testing," *IEEE Transactions on Software Engineering* (2011): metoda
  zaznavanja, za katero ta tema trdi, da postane nesorazmerno dragocena.
- Raziskave GitHuba o programiranju v paru z UI in produktivnosti razvijalcev
  (panožni podatki o izidih in tveganjih razvoja ob pomoči UI).
- *The Tyranny of Metrics*, by Jerry Z. Muller (fiksacija na metrike in tveganje
  izigravanja, neposredno pomembna za skrb o napihovanju metrik, ki jo tema
  imenuje).
