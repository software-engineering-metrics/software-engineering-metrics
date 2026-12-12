# 3.5 Metrike komunikacije in sodelovanja

## Pregled in motivacija

**Komunikacija in sodelovanje**, C v SPACE (tema 3.1), meri, kako informacije
dejansko tečejo med ljudmi in ekipami: kako odkrivna je dokumentacija, kako
enakomerno se znanje širi po ekipi, kako dobro se usklajujejo odvisnosti med
ekipami in kako se novi člani vključijo v tok skupnega razumevanja. Ta razsežnost
je pogosto najmanj instrumentirana od petih prav zato, ker jo je težje opazovati
kot podatke o dostavi in je manj osebna kot podatki o zadovoljstvu, in ta vrzel je
napaka, ker so motnje tu pogosto temeljni vzrok težav, ki se, napačno pripisane,
pokažejo v vsaki drugi razsežnosti.

Naraščajoča stopnja neuspešnih sprememb (tema 2.10), ki je videti kot težava s
testiranjem, je včasih v resnici težava s komunikacijo: ekipa ni vedela za
spremembo odvisnosti, dokler se ni zlomila v produkciji. Padajoč trend
zadovoljstva (tema 3.2), ki je videti kot težava z obremenitvijo, je včasih v
resnici težava z izolacijo: inženir, ki je bil tiho izključen iz pogovorov, kjer
se sprejemajo odločitve. Osrednji argument te teme je, da si komunikacija in
sodelovanje zaslužita neposredno merjenje prav zato, ker se njune odpovedi
preoblečejo v druge težave, ekipa, ki lovi napačen temeljni vzrok, pa zapravlja
resničen trud s popravljanjem napačne stvari.

Za velike ekipe je to razsežnost strukturno težje vzdrževati natanko takrat, ko
postaja pomembnejša. Usklajevanje petčlanske ekipe se zgodi z dnevno bližino in
skoraj ne potrebuje namernega merjenja; petstočlanska organizacija, razpršena po
časovnih pasovih in poslovnih enotah, je odvisna od dokumentacije, odkrivnosti in
mehanizmov usklajevanja med ekipami, ki jih je treba namenoma zasnovati in dejavno
spremljati, ker neformalni kanali, ki so delovali v malem obsegu, tako daleč
preprosto ne sežejo.

## Ključna načela

- **Motnje v komunikaciji se pogosto preoblečejo v druge težave.** Težava s
  kakovostjo ali zadovoljstvom ima lahko temeljni vzrok v sodelovanju.
- **To razsežnost je najtežje samodejno instrumentirati** in skušnjava je, da jo
  povsem preskočite; namenoma se ji uprite.
- **Koncentracija znanja je merljivo tveganje, ne le nejasna skrb.** Spremljajte,
  kako ozko je razporejeno kritično znanje.
- **Trenje odvisnosti med ekipami je vpletenim ekipam pogosto nevidno,** dokler ga
  kdo neposredno ne izmeri.
- **Hitrost uvajanja novincev je neposreden, merljiv nadomestek za to, kako dobro
  v resnici teče skupno razumevanje** v organizaciji.

## Priporočila

### Neposredno merite koncentracijo znanja

Spremljajte, koliko ljudi lahko usposobljeno pregleduje, spreminja ali upravlja
vsako kritično sistemsko komponento: komponenta z enim samim usposobljenim
človekom ima **[faktor avtobusa](https://en.wikipedia.org/wiki/Bus_factor)** ena,
hudo in pogosto nevidno tveganje (tema o vzdrževanju dolgoživih sistemov v
sorodni knjigi `software-engineering-guide` to obravnava podrobneje). Podatki
»blame« iz nadzora različic skupaj z zapisi o kroženju dežurstev to koncentracijo
lahko samodejno razkrijejo: poiščite komponente, kjer en avtor ali en dežurni
pokriva nesorazmeren delež sprememb ali odzivov na incidente v smiselnem obdobju.

### Trenje odvisnosti med ekipami merite z neposrednim signalom

Spremljajte, koliko časa prošnja med ekipami, potrebna sprememba API, posodobitev
skupne knjižnice, usklajena izdaja, potrebuje od vložitve do rešitve, po duhu
podobno razčlenitvi cycle time iz teme 2.6, a uporabljeno na usklajevanju med
ekipami namesto znotraj ene. Ekipa, ki dosledno tedne čaka na odvisnost, ki je v
lasti druge, ima težavo s sodelovanjem, ki se v notranjih dostavnih metrikah
nobene ekipe ne bo čisto pokazala.

### Kot signal uporabite odkrivnost dokumentacije, ne le njenega obstoja

Wiki, poln zastarelih ali neizsledljivih strani, ni dokaz dobre komunikacije
zgolj zato, ker vsebina tehnično nekje obstaja. Kjer je mogoče, spremljajte, kako
pogosto se dokumentacija dejansko bere, kako pogosto novi član sporoči, da ni
našel potrebnega odgovora, ali kako pogosto se isto vprašanje ponavlja v
klepetalnem kanalu, ker odgovora, čeprav dokumentiran, ni bilo mogoče najti. To
kakovost dokumentacije (tema 4.6) neposredno povezuje s skrbmi te razsežnosti
glede sodelovanja.

### Kot neposreden nadomestek spremljajte čas uvajanja do produktivnega prispevka

Čas od vstopa novega člana do prvega smiselnega, samostojnega prispevka je močan
praktični nadomestek za to, kako dobro v organizaciji v resnici teče skupno
razumevanje: ekipa, kjer znanje živi povsem v glavah, uvaja počasi in
nepredvidljivo; ekipa z res dobro dokumentacijo, jasnim lastništvom in dostopnim
mentorstvom uvaja hitreje in dosledneje. To metriko spremljajte izrecno in dolg
ali zelo spremenljiv čas uvajanja obravnavajte kot signal sodelovanja, ne le
kadrovsko skrb.

### Občasno zarišite dejanska komunikacijska omrežja, ne le organigramov

Organigram opisuje, kdo naj komu poroča; redko opiše, kdo se s kom dejansko
pogovarja, da delo steče. Občasna lahka analiza komunikacijskih vzorcev, omrežij
pregleda kode (kdo pregleduje čigavo delo) ali prekrivanja udeležbe na sestankih
lahko razkrije dejansko strukturo sodelovanja, ki se bistveno razlikuje od
formalnega organigrama in pogosto pokaže neformalno ozko grlo (ena oseba, prek
katere gre vse) ali izoliran žep (podekipo, ki je zdrsnila iz širšega toka
informacij), ki bi sicer ostala nevidna.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez neposrednega merjenja sodelovanja | Malo režije | Temeljni vzroki se pripišejo drugim razsežnostim; tveganja ostanejo nevidna |
| Spremljanje koncentracije znanja | Neposredno razkrije resnično, hudo tveganje (faktor avtobusa) | Zahteva združevanje podatkov iz več sistemov (nadzor različic, dežurstva) |
| Spremljanje trenja odvisnosti med ekipami | Razkrije težave usklajevanja, nevidne znotraj ekip | Potrebuje namerno instrumentacijo; iz obstoječih orodij ne pride samo |
| Mapiranje komunikacijskih omrežij | Razkrije pravo, neformalno strukturo za organigramom | Brez enake skrbi kot pri podatkih o zadovoljstvu lahko deluje vsiljivo |

Osrednja napetost je **težavnost instrumentacije proti diagnostični vrednosti**.
To razsežnost je res težje samodejno meriti kot dostavo ali dejavnost, in prav ta
težavnost je razlog, da jo mnoge organizacije preskočijo, čeprav so njene odpovedi
pogosto skriti temeljni vzrok težav, pripisanih drugim razsežnostim. Napetost
razrešite z začetkom pri najvrednejših in najbolj obvladljivih signalih,
koncentraciji znanja in trenju odvisnosti med ekipami, ki ju lahko večinoma
izpeljete iz obstoječih podatkov nadzora različic in sledilnika nalog, preden
poskusite ambicioznejšo analizo komunikacijskih omrežij.

## Vprašanja za razpravo z ekipo

1. **Ali poznamo faktor avtobusa za vsako kritično sistemsko komponento ali bi ga
   izvedeli šele po težji poti, ko edina oseba, ki jo razume, ni na voljo?**
   Potegnite podatke nadzora različic in dežurstev za najbolj kritične sisteme in
   pošteno preverite, kako zgoščeno je znanje.

2. **Koliko časa traja tipična prošnja za odvisnost med ekipami in ali bi
   katerakoli ekipa to trenje opazila brez namernega merjenja?** Izberite
   nedavno medekipno odvisnost in izsledite njen dejanski časovni potek; odgovor
   je pogosto daljši in manj viden vpletenim, kot so mislili.

3. **Ko smo nedavno imeli težavo s kakovostjo ali zadovoljstvom, je motnja v
   komunikaciji ali sodelovanju lahko bila del pravega temeljnega vzroka?**
   Poglejte nedaven incident ali padec zadovoljstva in to vprašanje zastavite
   izrecno, namesto da sprejmete prvo, očitnejšo razlago.

4. **Koliko časa potrebuje novi član do prvega smiselnega, samostojnega
   prispevka in koliko se ta čas med ljudmi razlikuje?** Dolg ali zelo
   spremenljiv čas uvajanja je neposreden, merljiv simptom tega, kako dobro v
   resnici teče skupno razumevanje.

5. **Ali se naše neformalno komunikacijsko omrežje ujema s formalnim
   organigramom ali se je razvilo skrito ozko grlo ali izoliran žep, ki ga nihče
   ni poimenoval?** Če tega nikoli niste neposredno pogledali, je ta odsotnost
   sama vredna razprave.

6. **Ali je naša dokumentacija res odkrivna ali le obstaja nekje, kjer jo je
   težko najti?** Vprašajte nedavnega novinca ali namenoma poskusite na resnično
   vprašanje odgovoriti le z dokumentiranimi viri in poglejte, kako gre.

## Pogled po sektorjih

**Startup.** Komunikacija v majhni ekipi poteka naravno z bližino in dnevnim
pogovorom in formalno merjenje je navadno nepotrebno. Tveganje, na katero
paziti, je, da se faktor avtobusa nevarno zgošča, ko ekipa preraste velikost,
kjer neformalna osmoza še doseže vse, pogosto pri osmih do dvanajstih ljudeh.

**Malo podjetje.** Preprost, občasen, iskren pogovor, »kdo je edini, ki razume ta
sistem«, pogosto razkrije najbolj kritična tveganja koncentracije znanja brez
formalne instrumentacije. Prednost dajte dokumentiranju dveh ali treh
najkrhkejših in najbolj zgoščenih področij znanja.

**Veliko podjetje.** Trenje odvisnosti med ekipami in koncentracija znanja se tu
slabo obnašata z obsegom, ker več ekip pomeni več površine usklajevanja in več
kritičnih sistemov, ki lahko pristanejo pri krčeči se skupini dolgoletnih
strokovnjakov. Namenoma vlagajte v instrumentacijo, ki jo ta tema priporoča, ker
neformalna ozaveščenost organizacije tega obsega res ne more pokriti.

**Javna uprava.** Dolgoživi sistemi in dolga zaposlenost, pogosta v javnih
organizacijah, lahko ustvarijo hudo tveganje faktorja avtobusa, skrito za
navidezno stabilnostjo, ker je sistem, ki desetletje ni zamenjal rok, lahko
odvisen od enega ali dveh ljudi pred upokojitvijo. Merjenje koncentracije znanja
obravnavajte kot skrb za neprekinjenost delovanja, ne le inženirsko prijetnost.

## Primeri

**Veliko podjetje.** Platformna ekipa logističnega podjetja je šele po kritičnem
incidentu med dopustom ključnega inženirja odkrila, da ima osrednji algoritem za
usmerjanje dejanski faktor avtobusa ena: zgodovina nadzora različic je pokazala,
da je en človek avtor več kot 90 % nedavnih sprememb komponente, zapis dežurstev
pa, da je isti človek osebno rešil vsak povezan incident v zadnjih dveh letih.
Ekipa je uvedla namerni program širjenja znanja, delo v parih in kroženje
lastništva povezanih incidentov, poznejša analiza čez osem mesecev pa je
pokazala, da je faktor avtobusa zrasel na štiri, izvirni inženir pa se je
osvobodil za novo, bolj vzvodno delo, namesto da bi ostal trajna posamezna točka
odpovedi.

**Javna uprava.** Inženirska ekipa državne agencije za socialne prejemke je po
večkrat neformalno opaženih zamudah v skupni storitvi preverjanja upravičenosti
prvič izmerila trenje odvisnosti med ekipami. Podatki so pokazali, da je mediano
čakanje na spremembo odvisnosti od ekipe skupne storitve enajst dni, veliko dlje,
kot je katerakoli ekipa neformalno ocenila, temeljni vzrok pa je bil nejasen,
nedokumentiran postopek prošenj namesto pomanjkanja zmogljivosti. Objava jasnega,
preprostega postopka prošenj in zavezanega ciljnega časa odziva je mediano
čakanje v enem četrtletju znižala pod dva dni brez dodatnega kadra.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos neposrednega merjenja komunikacije in sodelovanja je ujetje temeljnih
vzrokov, ki jih druge razsežnosti napačno pripišejo: težava s kakovostjo, ki je
videti kot vrzel v testiranju, je pa v resnici motnja v komunikaciji, zapravlja
trud, ko ekipa dodaja teste namesto da popravi napako usklajevanja. Zgornji primer
s faktorjem avtobusa kaže najostrejšo obliko tega donosa: organizacija, ki hudo
tveganje koncentracije znanja odkrije in popravi proaktivno, se izogne
katastrofalnemu strošku odkritja med dejansko krizo, ko edina oseba, ki je
razumela kritični sistem, res ni na voljo.

Skupni stroški lastništva so večinoma delo z instrumentacijo, združevanje podatkov
nadzora različic, dežurstev in sledilnika nalog na načine, ki iz škatle ne
pridejo sami, ter občasna disciplina izrecnega pregleda koncentracije znanja in
trenja odvisnosti. Ta strošek je skromen v primerjavi s stroškom prave krize
faktorja avtobusa ali kronične, neobravnavane napake usklajevanja med ekipami.

## Protivzorci in pasti

- **Preskakovanje te razsežnosti, ker jo je težko samodejno instrumentirati:**
  temeljne vzroke pusti napačno pripisane drugim, lažje merljivim razsežnostim.
- **Obravnavanje organigrama kot točne slike dejanske komunikacije:** pogosto
  napačna, vrzel pa je natanko tam, kjer živijo skrita ozka grla.
- **Prezrtje faktorja avtobusa, dokler odkritja ne izsili kriza:**
  najškodljivejša odpoved, pred katero tema svari.
- **Predpostavka, da obstoj dokumentacije pomeni njeno koristnost:** zastarela
  ali neizsledljiva vsebina daje malo prave komunikacijske vrednosti.
- **Merjenje trenja med ekipami brez ukrepanja po najdenem jasnem, rešljivem
  vzroku:** zapravi diagnostično naložbo.
- **Obravnavanje počasnega, spremenljivega uvajanja zgolj kot kadrovske zadeve
  namesto signala inženirskega sodelovanja:** spregleda res koristen, merljiv
  nadomestek.

## Model zrelosti

- **Raven 1, Začetek:** Komunikacija in sodelovanje se sploh ne merita; faktor
  avtobusa in medekipno trenje se odkrijeta le v krizi.
- **Raven 2, Razvoj:** Nekaj neformalnega zavedanja o koncentraciji znanja
  obstaja, ni pa doslednega merjenja ali proaktivne preiskave.
- **Raven 3, Standardizacija:** Faktor avtobusa in trenje odvisnosti med ekipami
  se po vsej organizaciji dosledno merita za kritične sisteme in skupne
  storitve.
- **Raven 4, Upravljanje:** Mapiranje komunikacijskih omrežij občasno razkriva
  skrita ozka grla in izolirane žepe, čas uvajanja pa se spremlja kot neposreden
  nadomestek zdravja skupnega razumevanja.
- **Raven 5, Orkestracija:** Organizacija tveganje koncentracije znanja in
  medekipno trenje zmanjša proaktivno, preden povzročita incidente, in lahko
  pokaže konkretne posege, namerno širjenje znanja, razjasnjene postopke
  odvisnosti, ki so to razsežnost merljivo izboljšali.

## Ideje za razpravo

1. Kakšen je pošteno naš faktor avtobusa za edini najbolj kritičen sistem?
2. Katera medekipna odvisnost je v zadnjem četrtletju povzročila največ trenja in ali smo jo izmerili?
3. Bi novi član našel našo dokumentacijo ali le ugotovil, da nekje tehnično obstaja?
4. Ali se naše neformalno komunikacijsko omrežje ujema z organigramom?
5. Katera težava s kakovostjo ali zadovoljstvom ima morda temeljni vzrok v sodelovanju, ki ga nismo raziskali?

## Ključne ugotovitve

- Odpovedi komunikacije in sodelovanja se pogosto **preoblečejo v druge težave**;
  temeljni vzrok, pripisan napačni razsežnosti, zapravlja trud.
- **Koncentracijo znanja (faktor avtobusa)** spremljajte neposredno s podatki
  nadzora različic in dežurstev, ne da čakate, da jo razkrije kriza.
- **Trenje odvisnosti med ekipami** merite izrecno; vpletenim ekipam je navadno
  nevidno, dokler ni izmerjeno.
- **Čas uvajanja do produktivnega prispevka** uporabite kot neposreden praktičen
  nadomestek za tok skupnega razumevanja.
- Občasno zarišite **dejanska komunikacijska omrežja**, ker se pogosto bistveno
  razlikujejo od formalnega organigrama.

## Viri in nadaljnje branje

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (načini interakcije ekip
  in zasnova odvisnosti med ekipami).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (neformalne komunikacijske strukture in njihov učinek na
  produktivnost).
- Conway, Melvin E., "How Do Committees Invent?" (1968): izvor Conwayevega
  zakona o razmerju med komunikacijsko in sistemsko strukturo.
