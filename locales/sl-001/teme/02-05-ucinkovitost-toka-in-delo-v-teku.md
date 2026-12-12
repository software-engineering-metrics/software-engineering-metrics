# 2.5 Učinkovitost toka in delo v teku

## Pregled in motivacija

**Učinkovitost toka** je razmerje med aktivnim in skupnim časom dela: če se
spremembo deset ur aktivno kodira, pregleduje in testira, na vsej poti pa skupaj
devetdeset ur čaka v vrstah, je učinkovitost toka 10 %. Večina cevovodov dostave
programske opreme, pošteno izmerjenih, pristane nekje med 10 % in 25 %
učinkovitosti toka, kar preseneti ljudi, ki pričakujejo, da prevladuje trud.
Prevladujoči strošek v večini dostavnih sistemov ni, kako dolgo traja delo
opraviti, temveč kako dolgo delo čaka na začetek.

**[Delo v teku](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) je število elementov, na katerih se v
določenem trenutku aktivno dela, v ekipi ali sistemu, ista količina, ki jo tema
2.4 imenuje »obremenitev toka«. Protiintuitivna ugotovitev za to temo, podprta z
desetletji raziskav operacijskega menedžmenta in formalizirana za programsko
opremo v kanbanu in teoriji čakalnih vrst, je, da omejevanje WIP pretočnost
navadno *poveča*, ne zmanjša, ker manj sočasnega dela pomeni manj preklapljanja
konteksta, krajše vrste in hitrejše dokončanje vsakega elementa, čeprav se zdi,
da bi manj sočasnega dela moralo dati manj izložka.

Za velike ekipe razumevanje učinkovitosti toka skoraj vsako težavo z dostavo
preoblikuje iz »ljudje morajo delati hitreje« v »delo mora manj čakati«. To
preoblikovanje šteje, ker prvo vabi pritisk na posameznike, prav past, pred
katero svari tema 2.6, drugo pa vabi k preiskavi zgradbe vrst, zmogljivosti
pregledov in količine sočasno začetega dela, kjer navadno živi resnično, vzdržno
izboljšanje. Velika podjetja z veliko hkratnimi pobudami v skupnih ekipah so
posebej nagnjena k visokemu WIP in nizki učinkovitosti toka, ker začenjanje
novega dela vedno deluje kot napredek, tudi ko tiho upočasnjuje vse, kar je že v
teku.

## Ključna načela

- **V večini dostavnih cevovodov prevladuje čakanje, ne aktivni trud.**
  Učinkovitost toka pod 25 % je običajna, ne znak pokvarjene ekipe.
- **Omejevanje dela v teku pretočnost navadno poveča,** ne zmanjša, z manj
  preklapljanja konteksta in krajšimi vrstami.
- **Začenjanje novega dela deluje kot napredek; dokončanje dela je tisto, kar
  dejansko dostavi vrednost.** To nista isti stvari in organizacije ju redno
  zamenjujejo.
- **Visok WIP je pogosto neviden, dokler ga ne izmerite.** Ekipa lahko žonglira
  z veliko več sočasnega dela, kot se posameznik zaveda.
- **To je metrika sistema, ne posameznika.** Uporaba omejitev WIP za kaznovanje
  posameznikov zgreši vse bistvo tehnike.

## Priporočila

### Preden predpostavite, da je ozko grlo trud, izmerite učinkovitost toka

Za reprezentativen vzorec nedavnih sprememb izračunajte razmerje med aktivnim in
skupnim preteklim časom s pomočjo podatkov o stopnjah cycle time iz teme 2.6.
Večina ekip, ki to meri prvič, je presenečena, kako nizka je številka, in to
presenečenje je samo po sebi dragoceno: pozornost preusmeri od »delajte trše« k
»zmanjšajte čakanje v vrstah«, kar je skoraj vedno produktivnejši vzvod.

### Postavite izrecno omejitev dela v teku in jo vidno uveljavljajte

Omejite število elementov, ki jih ima ekipa ali posameznik hkrati aktivno v
delu, vidno na skupni tabli (klasična izvedba je fizična ali digitalna kanban
tabla). Ko je meja dosežena, je naslednji korak ekipe pomagati dokončati nekaj,
kar je že v teku, ne začeti novo. Ta ena praksa, prevzeta iz vitke proizvodnje
in formalizirana v kanbanu, je ena najdosledneje učinkovitih izboljšav toka, ki
so ekipi programske opreme na voljo, in njena uvedba ne stane skoraj nič.

### Omejitev WIP obravnavajte kot omejitev sistema, ne individualno kvoto

Omejitev WIP ureja, koliko dela ima hkrati v teku *sistem* (ekipa, skupna vrsta
pregledov, skupno okolje), ne koliko se sme dotikati posamezna oseba. Uporaba
omejitve kot individualne kvote uspešnosti, »odprti smete imeti le dve nalogi«,
tehniko zlorablja in tvega prav tisto individualno izigravanje, pred katerim ta
knjiga svari. Omejitev obstaja za zaščito toka skozi ves sistem in njeno
uveljavljanje naj bo norma ekipe, ne osebni strop.

### Raziščite, zakaj delo čaka, ne le, kako dolgo

Ko analiza učinkovitosti toka razkrije dolge čakalne čase, vprašajte konkretno,
zakaj: ali delo čaka, ker pregledovalec ni na voljo, ker je skupno testno okolje
zasedeno, ker odvisnost od druge ekipe še ni pristala. Vsak vzrok ima drug
popravek. Splošna direktiva »skrajšajte čakanje« brez te preiskave navadno da
splošne, neučinkovite odzive.

### Pazite, da se WIP po začetnem izboljšanju ne prikrade nazaj

Ekipe, ki uspešno uvedejo omejitev WIP, pogosto vidijo, da jo sčasoma razje
pritisk k začenjanju novih pobud, »samo tokrat moramo začeti še to nujno
stvar«. Vsako izjemo od omejitve obravnavajte kot namerno, vidno odločitev z
navedenim razlogom, ne kot tihi, rutinski obvod, da disciplina ne propade
neopazno nazaj v prejšnje stanje.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez omejitve WIP | Deluje prožno; brez trenja pri začenjanju dela | Preklapljanje in čakanje v vrstah vse tiho upočasnita |
| Omejitev WIP na ravni ekipe | Merljivo izboljša pretočnost in učinkovitost toka | Uveljavljanje zahteva disciplino, zlasti pod pritiskom rokov |
| Individualna kvota WIP | Preprosta za ubeseditev | Zlorablja tehniko; tvega individualno izigravanje |
| Stroga, neupogljiva omejitev WIP | Največja korist učinkovitosti toka | V resnično nujnih, izjemnih primerih lahko deluje toga |

Osrednja napetost je **prožnost proti toku**. Začeti novo delo, kadarkoli se zdi
nujno, deluje odzivno, raziskave o učinkovitosti toka in WIP pa dosledno
kažejo, da ta prožnost stane hitrost dokončevanja, ker več sočasnega dela pomeni
daljše vrste in več preklapljanja za vse že v teku. Napetost razrešite z
omejitvijo WIP na ravni ekipe kot privzetim pravilom in namernim, vidnim, redkim
postopkom izjem za prave izredne razmere, namesto s togim pravilom brez izjem ali
neomejeno prosto igro.

## Vprašanja za razpravo z ekipo

1. **Kakšna je naša dejanska učinkovitost toka, izmerjena iz resničnih podatkov
   cycle time, in ali nas številka preseneti?** Večina ekip je nikoli ni
   izračunala in predpostavlja, da je veliko višja. Potegnite vzorec nedavnih
   sprememb in pošteno izračunajte razmerje, preden razpravljate o čemerkoli
   drugem iz te teme.

2. **Koliko dela v teku imamo dejansko zdaj v vsej ekipi in je kdo to številko
   poznal pred štetjem?** Visok WIP je pogosto neviden, dokler ga izrecno ne
   izmerite, ker vsak vidi le svoj kos. Preštejte vse trenutno v teku, tudi delo,
   ki se ga danes nihče ne dotika.

3. **Če bi uvedli omejitev WIP, kaj bi se moralo spremeniti v odzivu na novo
   nujno prošnjo?** To vprašanje razkrije resnično organizacijsko navado,
   refleksivno začenjanje novega dela, ki jo omejitev WIP prekinja, in ga je
   vredno obravnavati pred uveljavljanjem meje, ne po njem.

4. **Ko delo v cevovodu čaka, kaj je konkretni razlog in ali je vsakič isti?**
   Splošen občutek, »da stvari čakajo«, je manj koristen kot konkreten,
   ponavljajoč se vzrok: nedosegljiv pregledovalec, zasedeno skupno okolje,
   medekipna odvisnost. Iz resničnih nedavnih primerov poimenujte vzorec.

5. **Smo kdaj uvedli omejitev WIP in nato gledali, kako jo tiho razjedajo
   izjeme?** To je zelo pogosto in vredno poštene razprave: kateri pritisk je
   povzročil prvo izjemo in ali so izjeme postale nova norma, ne da bi se kdo
   tako izrecno odločil.

6. **Ali bi morali omejitev WIP pri nas uporabiti na ravni posameznika, ekipe ali
   skupnega vira (kot je vrsta pregledov ali testno okolje)?** Različna ozka grla
   zahtevajo meje na različnih ravneh, napačna raven, individualne kvote namesto
   meje skupne vrste, pa lahko zlorabi vso tehniko.

## Pogled po sektorjih

**Startup.** Pri maloštevilnih je WIP pogosto naravno nizek preprosto zato, ker
ni dovolj inženirjev za veliko sočasnega začenjanja. Tveganje je nasprotno:
ustanovitelj ali vodilni inženir osebno žonglira z veliko več hkratnimi
pobudami, kot se zaveda, kar je vredno izmeriti tudi brez formalnih orodij
kanban.

**Malo podjetje.** Preprosta vidna tabla, fizična ali osnovno digitalno orodje,
z izrecno omejitvijo stolpca zadošča za večino koristi brez naložbe v
prefinjena orodja za metrike toka. Začnite z radodarno mejo in jo postopoma
zaostrujte, ko se ekipa privadi discipline.

**Veliko podjetje.** Visok WIP je tu posebej pogost in drag, ker veliko hkratnih
strateških pobud tekmuje za isto skupno inženirsko zmogljivost, začetek nove pa
se sponzorju vedno zdi napredek. WIP naredite viden na ravni portfelja, ne le
ekipe, da vodstvo vidi strošek začetka še ene pobude pred dokončanjem trenutnih.

**Javna uprava.** Večletni programi pogosto nabirajo ogromen implicitni WIP po
številnih delovnih tokovih, vsak posamično upravičen, brez pregleda seštevka na
ravni organizacije. Uvedba vidnosti WIP na ravni portfelja, četudi neformalne,
je pogosto najprepričljivejši argument za zaporedno izvajanje namesto vsega
vzporedno, ker se strošek učinkovitosti toka pri visokem WIP vidno kopiči, ko ga
izmerite.

## Primeri

**Veliko podjetje.** Platformna ekipa finančne družbe je z dvanajstimi inženirji
žonglirala z osemnajstimi hkratnimi pobudami, razmerje WIP in zmogljivosti, ki
ga nihče ni izračunal, dokler nov direktor inženirstva ni neposredno vprašal po
njem. Učinkovitost toka dela ekipe je bila pod 12 %. Ekipa je uvedla izrecno
mejo WIP ene aktivne pobude na dva inženirja in namenoma začasno ustavila več
pobud z nižjo prednostjo, namesto da bi še naprej na tanko raztezala
zmogljivost. Pretočnost, merjena kot dejansko dokončane pobude na četrtletje, se
je v dveh četrtletjih več kot podvojila, čeprav je ekipa v vsakem trenutku vidno
»delala manj«.

**Javna uprava.** Program digitalne preobrazbe državne agencije za
infrastrukturo je po portfelju nabral več kot štirideset hkratnih delovnih
tokov, vsak s svojim sponzorjem in utemeljitvijo, brez enotnega pogleda na
skupno delo v teku. Pregled učinkovitosti toka na ravni programa je pokazal, da
mediani tok manj kot 15 % preteklega časa preživi v aktivnem razvoju, preostalo
pa čaka na skupne vire: majhno osrednjo ekipo za pregled arhitekture, skupno
testno okolje in medagencijske potrditve. Program je uvedel izrecne omejitve WIP
na ravni portfelja in tokove razvrstil v zaporedje namesto vseh štiridesetih
vzporedno, lastno spremljanje agencije pa je pokazalo merljivo hitrejše
dokončanje aktivnih tokov, čeprav je skupno število hkrati tekočih močno padlo.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos premišljenega upravljanja učinkovitosti toka in WIP je protiintuitiven, a
dobro dokumentiran: pretočnost navadno raste, ne pada, ko organizacija naenkrat
počne manj, ker manj preklapljanja in krajše vrste pomenijo hitrejše dokončanje
vsakega dela. Zgornji finančni primer, podvojena pretočnost zaradi namernega
zmanjšanja sočasnega dela, je pogost vzorec, ko organizacije učinkovitost toka
res izmerijo in na njej ukrepajo namesto predpostavke, da več vzporednega dela
vedno pomeni več napredka.

Skupni strošek uvedbe te discipline je večinoma organizacijski, ne tehničen:
vidna tabla, dogovorjena meja WIP in disciplina reči ne novemu delu, ko je meja
dosežena. To disciplino je težje vzdrževati kot sprejeti, zato je zgornje
priporočilo »pazite, da se WIP ne prikrade nazaj« enako pomembno kot začetna
uvedba.

## Protivzorci in pasti

- **Predpostavka, da v času dostave prevladuje aktivni trud, brez merjenja
  učinkovitosti toka:** navadno napačna in usmeri izboljšave na napačen vzvod.
- **Uporaba omejitve WIP kot individualne kvote namesto omejitve sistema:**
  zlorablja tehniko in tvega individualno izigravanje.
- **Refleksivno začenjanje novega dela, ker deluje kot napredek:** osrednja
  navada, ki jo učinkovitost toka in omejitve WIP prekinjajo.
- **Dopuščanje, da izjeme od meje WIP postanejo rutinske in nevidne:** disciplino
  razje nazaj v izhodiščno stanje, ne da bi se kdo namenoma odločil.
- **Merjenje WIP le na ravni ekipe in spregledana preobremenitev portfelja:**
  pogosto v velikih organizacijah z veliko hkratnimi pobudami.
- **Obravnavanje nizke učinkovitosti toka kot znaka slabe ekipe:** je značilna za
  večino cevovodov in izhodišče za preiskavo, ne sodba.

## Model zrelosti

- **Raven 1, Začetek:** Delo v teku se ne spremlja; ekipe refleksivno začenjajo
  novo delo brez vpogleda v skupno sočasno obremenitev.
- **Raven 2, Razvoj:** Nekatere ekipe uporabljajo neformalno tablo, a meje WIP se
  ne uveljavljajo dosledno in učinkovitost toka se nikoli ne izračuna.
- **Raven 3, Standardizacija:** Ekipe imajo izrecne, vidne meje WIP na ravni
  sistema, učinkovitost toka pa se občasno meri iz resničnih podatkov cycle time.
- **Raven 4, Upravljanje:** Izjeme od meje WIP se spremljajo kot namerne, vidne
  odločitve; učinkovitost toka se nadzira glede erozije in ob padcu preiskuje.
- **Raven 5, Orkestracija:** WIP je viden in upravljan na ravni portfelja, ne le
  ekipe, organizacija pa lahko pokaže konkretna izboljšanja pretočnosti, ki so
  sledila namernemu zmanjšanju sočasnega dela.

## Ideje za razpravo

1. Kakšna je naša dejanska učinkovitost toka, pošteno izračunana iz resničnih podatkov?
2. Koliko dela v teku imamo trenutno, ki ga pred to razpravo nihče ni preštel?
3. Čemu bi morali reči ne, da bi uveljavili pravo mejo WIP?
4. Kateri je najpogostejši razlog, da delo v našem cevovodu čaka?
5. Kje v organizaciji je WIP na ravni portfelja neviden in verjetno previsok?

## Ključne ugotovitve

- **Učinkovitost toka**, razmerje med aktivnim in skupnim časom, je v resničnih
  cevovodih navadno pod 25 %; prevladuje čakanje, ne trud.
- **Omejevanje dela v teku pretočnost navadno poveča**, ne zmanjša, z manj
  preklapljanja in krajšimi vrstami.
- **Mejo WIP uporabljajte kot omejitev sistema**, nikoli kot individualno kvoto.
- Raziščite **konkretni razlog**, da delo čaka, namesto splošne direktive
  »skrajšajte čakanje«.
- Pazite, da meje WIP **ne razjedo rutinske izjeme**; vsako obravnavajte kot
  namerno, vidno odločitev.
- Tema 2.4 to količino imenuje **obremenitev toka**, tema 2.7 pa razmerje
  formalizira kot Littlov zakon: delo v teku je stopnja prihajanja krat cycle
  time za vsako stabilno vrsto.

## Viri in nadaljnje branje

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (teorija čakalnih vrst, velikost serij in meje WIP pri razvoju izdelkov).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, by
  David J. Anderson (temeljno besedilo o mejah WIP in toku za ekipe programske
  opreme).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti
  (merjenje učinkovitosti toka in napovedovanje na podlagi toka).
- *The Goal*, by Eliyahu M. Goldratt (teorija omejitev in protiintuitivno
  razmerje med lokalno zaposlenostjo in pretočnostjo sistema).
