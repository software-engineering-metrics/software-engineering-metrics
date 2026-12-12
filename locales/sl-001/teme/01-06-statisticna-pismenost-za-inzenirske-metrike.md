# 1.6 Statistična pismenost za inženirske metrike

## Pregled in motivacija

Za dobro vodenje programa metrik ne potrebujete diplome iz statistike, morate
pa se izogniti majhnemu številu konkretnih, pogostih napak, zaradi katerih
sicer dobro upravljane in dobro instrumentirane metrike dejavno zavajajo.
Ekipa lahko naredi vse prav, imenuje jasno odločitev, se izogne Goodhartovemu
zakonu, težo da izidom, uredi lastništvo, zanesljivo instrumentira in še vedno
potegne napačen sklep, ker je prebrala povprečje, kjer bi potrebovala
percentil, zamenjala šum za trend ali nasedla naključju, preoblečenemu v vzrok.
Ta tema je najmanjša statistična presoja, ki jo knjiga pri bralcu vsake poznejše
teme že predpostavlja.

Bistvo težave je, da so inženirske metrike po merilih formalne statistike
navadno šumne, asimetrične in majhnih vzorcev. Tedensko število uvedb ene ekipe
ni gladka zvonasta krivulja; je peščica podatkovnih točk z občasnimi velikimi
osamelci (velika izdaja, val razveljavitev po incidentu). Naivne intuicije,
zgrajene za velike in lepo vzgojene nabore podatkov, na takih podatkih redno
dajejo samozavestne, napačne sklepe. Naučiti se opaziti, kdaj je številka
prešumna za zaupanje, kdaj vam povprečje laže in kdaj skupno gibanje dveh stvari
ne pove nič o vzročnosti, ni neobvezna strogost; to loči program metrik, ki
organizacijo nauči nekaj resničnega, od tistega, ki jo nauči nekaj verjetno
zvenečega in napačnega.

V obsegu velikih podjetij in javne uprave se statistične napake kopičijo, ker se
na zavajajoč sklep, ko ga vodstvo enkrat sprejme, odzove veliko ekip, preden kdo
pomisli ponovno preveriti analizo. Statistično naivna primerjava dveh oddelkov
ali stanja pred in po veliki reorganizaciji lahko leta oblikuje razporejanje
virov na podlagi šuma ali motečega dejavnika, ki ga nihče ni nadzoroval. Ta tema
obstaja, da je taka odpoved manj verjetna.

## Ključna načela

- **Mediana ali percentil vam navadno pove več kot povprečje.** Inženirski
  podatki so redno asimetrični zaradi osamelcev, ki jih povprečje vsrka,
  percentili pa ne.
- **Majhni vzorci dajejo šumne številke.** Odstotek iz peščice dogodkov divje
  niha iz razlogov, ki nimajo nič z resnično spremembo.
- **Regresija k povprečju nenehno vara ljudi.** Nenavadno dobremu ali slabemu
  odčitku navadno sledi običajnejši, z ukrepom ali brez njega.
- **Korelacija ni vzročnost in moteče spremenljivke so povsod.** Dve metriki, ki
  se gibljeta skupaj, imata lahko skriti tretji vzrok, namesto da bi ena gnala
  drugo.
- **[Kontrolna karta](https://en.wikipedia.org/wiki/Control_chart) premaga enkratno primerjavo prej in pozneje.** Videti
  običajni razpon nihanja je tisto, kar omogoča ločiti resničen premik od šuma.

## Priporočila

### Pri asimetričnih podatkih privzemite mediane in percentile

Časovne inženirske metrike, lead time, čas okrevanja po incidentu, latenca
odziva, so skoraj vedno desno asimetrične: večina vrednosti se zbira nizko, z
dolgim repom občasnih velikih osamelcev. Povprečje, ki ga ta rep potegne, lahko
naslika sliko, ki je ne kaže noben tipičen primer. Poročajte **mediano**
(srednjo vrednost, pri kateri je polovica opažanj nad njo in polovica pod njo)
skupaj z **90.** ali **95. percentilom** (vrednostjo, pod katero pade 90 % ali
95 % opažanj), ki skupaj pokažeta tipičen primer in najslabši rep, ki ga ekipa
v resnici doživlja. Tema KPI sorodne knjige
`software-engineering-guide` in vsaka tema o metrikah dostave v delu 2 te
knjige to navado predpostavljata.

### Vedite, kdaj je vzorec premajhen za zaupanje

Stopnja neuspešnih sprememb, izračunana iz treh uvedb v počasnem tednu, ni
smiseln signal; ena sama napaka odstotek čez noč premakne z 0 % na 33 % iz
razlogov, ki morda nimajo nič z osnovnim tveganjem. Preden se odzovete na
odstotkovno metriko, preverite osnovno število. Kot praktično pravilo stopnjo iz
manj kot približno dvajset do trideset dogodkov obravnavajte kot šumno, ki
zahteva daljše opazovalno okno pred sklepom, in to izrecno povejte na plošči,
namesto da nestabilen odstotek majhnega vzorca predstavite z enako gotovostjo kot
stabilnega iz velikega.

### Pazite na regresijo k povprečju, preden pripišete zaslugo ukrepu

Če najslabšemu tednu ekipe po incidentih sledi pozornost vodstva in nato
izboljšanje, je mikavno zaslugo pripisati ukrepu. Pogosto bi se del izboljšanja
zgodil tako ali tako, ker nenavadno skrajnemu odčitku navadno sledi bolj
običajen zgolj kot statistični artefakt, pojav, imenovan **regresija k
povprečju**. Pred njim se zavarujte s primerjavo z daljšim zgodovinskim
izhodiščem namesto z eno samo skrajno točko, ki je sprožila pozornost, in s
primerno skromnostjo glede tega, koliko opaženega izboljšanja pripisati
konkretnemu dejanju.

### Preden trdite, da je metrika povzročila izid, poiščite moteče spremenljivke

Ko se dve metriki gibljeta skupaj, pogostost uvajanja raste ob zadovoljstvu
strank, se uprite refleksu, da bi trdili, da ena povzroča drugo, preden
pomislite na **motečo spremenljivko**: skriti tretji dejavnik, ki žene obe. Nova
funkcija lahko neodvisno dvigne pogostost uvajanja (več nadaljnjih popravkov) in
zadovoljstvo (funkcija sama), brez vsake vzročne vezi med metrikama. Preden
korelacijo predstavite kot dokaz vzročnosti, dejavno vprašajte, kaj se je
istočasno še spremenilo in bi lahko pojasnilo obe gibanji.

### Uporabite kontrolno karto, ne enkratnega posnetka prej in pozneje

**Kontrolna karta** metriko izriše skozi čas z izrecno prikazanim običajnim
razponom nihanja, navadno kot pasove okoli osrednjega povprečja. S tem ločite
resničen premik, točko ali daljše zaporedje zunaj običajnega razpona, od
navadnega šuma, ki ga ena primerjava prej in pozneje ne loči. Preden razglasite
»po spremembi se je številka izboljšala«, izrišite dovolj zgodovinskih podatkov,
da vidite običajno nihanje, in preverite, ali odčitek po spremembi res pade
zunaj njega.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Povprečja | Preprosta, domača, lahka za izračun | Popačena z osamelci na asimetričnih inženirskih podatkih |
| Mediane in percentili | Odporni proti osamelcem, skupaj pokažejo tipičen primer in rep | Netehničnemu občinstvu nekoliko manj domači |
| Enkratna primerjava prej in pozneje | Hitra, intuitivna, lahka za predstavitev | Ranljiva za regresijo k povprečju in šum |
| Kontrolne karte in daljša izhodišča | Zanesljivo ločijo resnične premike od šuma | Zahtevajo več zgodovinskih podatkov in več razlage netehničnemu občinstvu |

Osrednja napetost je **preprostost proti strogosti**. Povprečja in enkratne
primerjave prej in pozneje je lažje izračunati in razložiti, zato v priložnostnem
poročanju prevladujejo, a sta to prav tisti tehniki, ki na šumnih, asimetričnih
podatkih iz metrik te knjige najverjetneje dasta samozavesten, napačen sklep.
Napetost razrešite tako, da pri vsaki odločitvi z resničnimi posledicami
privzamete strožje tehnike, mediane, percentile in kontrolne karte, preprostejše
pa prihranite za raziskovalne poglede z nizkimi vložki, kjer napačno branje
stane malo.

## Vprašanja za razpravo z ekipo

1. **Katere ploščice na naši plošči poročajo povprečje, kjer bi mediana ali
   percentil povedala resničnejšo zgodbo?** Časovne metrike so skoraj vedno
   asimetrične, povprečje pa je lahko videti v redu, medtem ko tipičen primer ali
   najslabši rep pripoveduje povsem drugo zgodbo. Časovne ploščice preglejte
   prav glede te zamenjave.

2. **Kako majhen je vzorec za našimi odstotkovnimi metrikami in ali metriko iz
   desetih dogodkov obravnavamo enako samozavestno kot iz tisoč?** Nestabilna
   stopnja iz majhnega vzorca brez osnovnega števila vabi k pretiranemu odzivu
   na šum. Preverite ploščico s stopnjo neuspešnih sprememb in podobne.

3. **Ali smo kdaj ukrepu pripisali izboljšanje, ki bi ga regresija k povprečju
   dala tako ali tako?** To je ena najlažjih in najteže opaznih statističnih
   napak, ker sta se ukrep in izboljšanje res zgodila v tem vrstnem redu.
   Poglejte nedavno zgodbo »to smo popravili« in pošteno vprašajte, ali je bilo
   izhodišče dovolj dolgo, da to izključi.

4. **Kje smo predpostavili, da ena metrika povzroča drugo, ne da bi preverili
   moteče spremenljivke?** Skupno gibanje je pogosto; da ena povzroča drugo, je
   močnejša trditev, ki zahteva več dokazov. Izberite korelacijo, v katero ekipa
   trenutno verjame, in poskusite imenovati verjeten moteči dejavnik, ki bi jo
   pojasnil brez vzročne vezi.

5. **Ali imamo dovolj zgodovinskih podatkov, da poznamo običajno nihanje
   najpomembnejših metrik, ali primerjamo posamezne točke?** Brez občutka za
   običajni razpon je vsak odčitek videti zaskrbljujoč ali pomirjujoč glede na
   razpoloženje, ne dokaze. Pogovorite se, ali je bila najbolj spremljana
   metrika kdaj izrisana kot kontrolna karta namesto ene številke.

6. **Kako trenutno sporočamo negotovost netehničnim deležnikom in ali naša
   plošča nakazuje več natančnosti, kot jo podatki v resnici podpirajo?** Graf
   brez znaka o običajnem nihanju ali velikosti vzorca lahko vodstvo požene v
   pretiran odziv na šum ali, enako pogosto, v odpis resničnega signala kot
   šuma. Pogovorite se, kako bi to pošteno sporočali brez neberljivosti.

## Pogled po sektorjih

**Startup.** Majhne ekipe skoraj povsod ustvarjajo majhne vzorce, zato je
previdnost pri njih iz te teme nenehno pomembna. Uprite se močnim sklepom iz
enega slabega ali enega odličnega tedna; pri peščici podatkovnih točk je pošten
odgovor na »je to trend« pogosto »še ne vemo«.

**Malo podjetje.** Vgrajene plošče gotovih orodij pogosto privzamejo povprečja in
primerjave enega obdobja, ker jih je najlažje izračunati in prikazati. Kjer
orodje dopušča, pri časovnih metrikah preklopite na mediane in bodite skeptični
do vsakega naslova »za 40 % več ta mesec« iz majhnega osnovnega števila.

**Veliko podjetje.** Statistične napake se v tem obsegu vtisnejo v odločitve o
virih in reorganizacijah, ki prizadenejo stotine ljudi. Vlagajte v analitike ali
vgrajene podatkovne strokovnjake, ki znajo graditi prave kontrolne karte in
preveriti moteče dejavnike, preden se primerjava med poslovnimi enotami ali pred
in po veliki spremembi vodstvu predstavi kot ustaljeno dejstvo.

**Javna uprava.** Statistično naivna primerjava, ki napaja javno poročilo ali
proračunsko utemeljitev, ima lahko nesorazmerne resnične posledice in vabi prav
tisto preverjanje, ki malomarno analizo razkrije javnosti. Strožje tehnike,
kontrolne karte, dokumentirane velikosti vzorcev, preverjanje motečih
dejavnikov, uporabljajte kot stalno prakso pri vsem, kar objavite navzven, ne le
kot občasen najboljši poskus.

## Primeri

**Veliko podjetje.** Vodstvo programskega podjetja je mesec po uvedbi nove
politike pregleda kode praznovalo 25-odstotno izboljšanje stopnje neuspešnih
sprememb in zaslugo pripisalo politiki. Natančnejši pogled je pokazal, da je bil
mesec »prej« nenavadno slab zaradi ponesrečene migracije ene ekipe in da je bil
osnovni vzorec v obeh mesecih manjši od trideset uvedb v celem podjetju.
Kontrolna karta z dvanajstmesečno zgodovino je pokazala, da je novi odčitek
povsem v običajnem nihanju in ne pravi skok, dejanski učinek politike, čeprav
resničen, pa je bil veliko manjši, kot je nakazovala naslovna številka.

**Javna uprava.** Javna prometna agencija je za novo digitaliziran sistem
voznih redov poročala veliko medletno izboljšanje točnosti in primerjala eno
četrtletje »prej« z enim »pozneje«. Neodvisen pregled je ugotovil, da je
četrtletje »prej« sovpadlo z nepovezano gradbeno zaporo, ki je znižala
uspešnost vsega omrežja, daljše izhodišče pa je pokazalo, da se je točnost že
pred zagonom novega sistema popravljala. Popravljeno poročilo agencije je
uporabilo večletno kontrolno karto in novemu sistemu pripisalo skromnejše, a
obranljivejše izboljšanje.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos statistične pismenosti je preprečena napačna usmeritev: organizacija, ki
izboljšanje pravilno pripiše ali šum pravilno prepozna kot šum, naslednjo
naložbo porabi tam, kjer bo res pomagala, namesto da lovi prividni učinek.
Zgornji primer politike pregleda je tipičen: podjetje, ki verjame, da je
25-odstotno izboljšanje povzročila sama politika, lahko premalo vlaga v druge
resnične prispevke ali vrednost politike preceni tako, da zavede prihodnje
odločitve.

Skupni strošek statistične strogosti je večinoma sprememba navade, ne nova
orodja: izbrati mediano namesto povprečja, preveriti velikost vzorca pred
odzivom, izrisati daljše izhodišče pred razglasitvijo zmage. Te navade stane
malo sprejeti in preprečijo veliko večji, teže opazen strošek odločitev na
samozavestnih, napačnih sklepih.

## Protivzorci in pasti

- **Poročanje povprečja na asimetričnih časovnih podatkih:** tipičen primer in rep
  skrije za eno zavajajočo številko.
- **Odziv na odstotek brez vidne velikosti vzorca:** šum iz peščice dogodkov
  obravnava kot stabilen, smiseln trend.
- **Pripisovanje zasluge ukrepu brez izključitve regresije k povprečju:** pogosta,
  lahka in težko opazna napaka.
- **Trditev o vzročnosti iz korelacije brez upoštevanja motečih dejavnikov:**
  precenjuje, kar podatki v resnici podpirajo.
- **Primerjava enega posnetka prej in pozneje namesto daljšega izhodišča:** ne
  more ločiti resničnega premika od običajnega nihanja.
- **Nakazovanje večje natančnosti, kot jo podatki podpirajo, v poročilih za
  vodstvo:** vabi k pretiranemu odzivu na šum ali odpisu resničnega signala.

## Model zrelosti

- **Raven 1, Začetek:** Metrike se poročajo kot surova povprečja in enkratni
  posnetki prej in pozneje brez pozornosti do velikosti vzorca, asimetrije ali
  izhodiščnega nihanja.
- **Raven 2, Razvoj:** Nekateri analitiki neformalno uporabljajo mediane ali
  percentile, ni pa dosledne organizacijske prakse in moteči dejavniki se redko
  preverjajo.
- **Raven 3, Standardizacija:** Mediane in percentili so privzeti za
  asimetrične časovne metrike; velikosti vzorcev so po vsej organizaciji
  prikazane ob odstotkovnih metrikah.
- **Raven 4, Upravljanje:** Kontrolne karte z zgodovinskimi izhodišči so
  standard za vsako trditev o pravem premiku; moteče spremenljivke se dejavno
  pretehtajo pred vzročnimi trditvami v poročilih.
- **Raven 5, Orkestracija:** Statistična strogost je vgrajena v orodja, plošče
  privzeto prikazujejo percentile in kontrolne pasove, organizacija pa lahko
  pokaže, da je bila konkretna pretekla odločitev popravljena, ker so naivno
  branje ujeli, preden je oblikovalo strategijo.

## Ideje za razpravo

1. Kateri od trenutnih naslovov na naši plošči bi bil videti drugače, če bi povprečje zamenjali z mediano?
2. Smo kdaj spremenili odločitev, ker se je odstotek izkazal za izračunanega iz veliko manjšega vzorca, kot smo mislili?
3. Katero nedavno zgodbo »to metriko smo izboljšali« bi morali znova preveriti glede regresije k povprečju?
4. Kje sta lahko dve naši metriki korelirani prek skritega tretjega vzroka, namesto da bi ena gnala drugo?
5. Ali naši najpomembnejši grafi kažejo običajni razpon nihanja ali le eno trendno črto?

## Ključne ugotovitve

- Pri asimetričnih, časovnih inženirskih metrikah imejte **mediane in
  percentile** raje kot povprečja.
- **Odstotek iz majhnega vzorca** obravnavajte kot šumen in to izrecno povejte,
  namesto da se odzivate nanj kot na stabilen trend.
- Pred pripisom zasluge ukrepu za izboljšanje po nenavadno slabem odčitku pazite
  na **regresijo k povprečju**.
- **Korelacija ni vzročnost**; pred vzročno trditvijo dejavno iščite moteče
  spremenljivke.
- Za ločitev pravega premika od šuma uporabite **kontrolno karto z resničnim
  zgodovinskim izhodiščem**, ne enkratnega posnetka prej in pozneje.

## Viri in nadaljnje branje

- *The Signal and the Noise*, by Nate Silver (ločevanje resničnega signala od
  šuma v nepopolnih podatkih).
- *How to Measure Anything*, by Douglas W. Hubbard (statistično sklepanje za
  organizacijsko merjenje).
- *Understanding Variation: The Key to Managing Chaos*, by Donald J.
  Wheeler (kontrolne karte in razlika med nihanjem zaradi splošnih in posebnih
  vzrokov).
- *Thinking, Fast and Slow*, by Daniel Kahneman (kognitivne pristranskosti, med
  njimi regresija k povprečju in iluzija vzročne pripovedi).
- *The Visual Display of Quantitative Information*, by Edward R. Tufte
  (poštena in celovita predstavitev kvantitativnih podatkov).
