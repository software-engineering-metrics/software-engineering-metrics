# 7.4 Telemetrija izidov kot nova severnica

## Pregled in motivacija

Ta tema sklene del 7 in v pravem pomenu sklene argument, ki ga ta knjiga gradi od
teme 1.3, z eno samo neposredno trditvijo: ko generativna UI surov izložek
naredi poceni, **[telemetrija](https://en.wikipedia.org/wiki/Telemetry) izidov**,
neprekinjeno, instrumentirano merjenje pravih izidov namesto dejavnosti ali
izložka, preneha biti le ena dobra praksa med več in postane organizirajoče
načelo, okoli katerega mora biti zgrajen program metrik. To ni nova zamisel, prvič
predstavljena tu. To je zamisel, ki jo je tema 1.3 uvedla v uvodnem delu knjige,
zdaj predstavljena kot nujen, ne le zaželen odziv na tehnološki premik, ki je
vse nadomestke naredil nevarnejše, kot so bili.

Logika je neposredna. Pred generativno UI je bil obseg izložka nepopoln, a ne
ničvreden nadomestek truda in ohlapno vrednosti; ekipa, ki je dostavila več
funkcij, je opravila vsaj več dela, čeprav to delo ni bilo vedno pravo.
Generativna UI pretrga celo to ohlapno vez: obseg izložka ne nakazuje več
zanesljivo truda, ker ga orodje ustvari v sekundah, in gotovo ne nakazuje
vrednosti, ker je tema 7.3 pokazala, da lahko napihnjen izložek sobiva s
slabšajočo se kakovostjo. Metrike, ki ta premik preživijo nedotaknjene, so
natanko tiste, h katerim je knjiga poudarjeno gradila že od uvodnih tem: stopnja
ubežnih napak (tema 5.1), prevzem funkcij (tema 5.2), izidi za stranke in
podjetje (tema 5.3), zanesljivost (del 6) in dobro počutje razvijalcev (del 3).
Nobena od njih ni odvisna od tega, kako je nastala osnovna koda; vse merijo, kaj
se je zaradi nje dejansko zgodilo.

Za velike ekipe ima argument te teme neposredne, praktične posledice za to,
kako naj se program metrik gradi in prezida naprej. Velika podjetja, ki
prenavljajo inženirske nadzorne plošče v luči sprejemanja UI, naj naložbo
obtežijo posebej proti infrastrukturi za telemetrijo izidov, ki jo ta tema
opisuje; javne organizacije, ki vrednotijo tako orodja UI kot širše
tehnološke programe, v katere so vpeta, naj obema postavijo isto merilo
telemetrije izidov, ki ga ta tema priporoča kot osnovo vsakega verodostojnega,
prihodnosti odpornega vrednotenja.

## Ključna načela

- **Telemetrija izidov postane nujna, ne le zaželena, ko je izložek poceni.** To
  je ustanovno načelo teme 1.3, zdaj nujno namesto ambiciozno.
- **Metrike, ki ta premik preživijo, so tiste, h katerim knjiga ves čas
  gradi**: ubežne napake, prevzem, poslovni izidi, zanesljivost in dobro
  počutje.
- **Program metrik, zgrajen predvsem okoli metrik izložka, je zdaj obveznost,
  ne le neoptimalna izbira.** Metrike izložka je mogoče poceni in hitro
  napihniti v velikem obsegu.
- **Telemetrija izidov zahteva pravo naložbo,** instrumentacijo, potrpljenje za
  počasnejši signal in organizacijsko disciplino, da se upre vleku hitrejših,
  cenejših, a zdaj nezanesljivih metrik izložka.
- **To načelo preživi vsako konkretno orodje UI ali ponudnika.** Je trajen odziv
  na trajen premik v tem, kaj izložek pomeni, ne začasna prilagoditev minljivemu
  trendu.

## Priporočila

### Revidirajte razmerje naložb v metrike: telemetrija izidov proti sledenju izložka

Grobo izračunajte, kolikšen delež trenutne infrastrukture metrik, truda z
instrumentacijo, prostora na nadzornih ploščah in časa pregledov gre za metrike
izidov (del 5, del 6, dobro počutje razvijalcev iz dela 3) v primerjavi z
metrikami izložka in dejavnosti (število uvajanj, obseg commitov, pretočnost
pull requestov). Če sledenje izložka prevladuje, je to razmerje samo zdaj
obveznost glede na argument te teme, njegovo uravnoteženje pa je najvzvodnejša
sprememba, ki jo ta tema priporoča.

### V infrastrukturo za telemetrijo izidov vlagajte namerno, kot v prvovrstno inženirsko naložbo

Merjenje izidov, spremljanje prevzema funkcij, povezovanje poslovnih izidov
(tema 5.3), instrumentacija zanesljivosti (del 6), zahteva pravo, tekočo
inženirsko naložbo, ki so ji mnoge organizacije zgodovinsko namenjale premalo v
primerjavi z razmeroma poceni in lahkimi metrikami izložka, ki danes
prevladujejo na mnogih ploščah. To naložbo v infrastrukturo obravnavajte z isto
resnostjo, kot jo knjiga uporablja pri vsaki drugi pomembni inženirski
zmogljivosti, ne kot postransko skrb za naložbo v orodja UI samo.

### Sprejmite in sporočite, da je telemetrija izidov počasnejša, in v pričakovanja organizacije vgradite potrpljenje zanjo

Metrike izidov so že po naravi bolj zaostale in šumne kot metrike izložka
(razlikovanje vodilnih in zaostalih iz teme 1.3, statistična previdnost iz teme
1.6). Organizacija, vajena hitrih, zadovoljujočih povratnih informacij ob
gledanju rasti številke izložka, mora zgraditi pravo potrpljenje za počasnejši,
poštenejši signal, ki ga daje telemetrija izidov, vodstvo pa mora to potrpljenje
dejavno sporočati in ga zgledovati, namesto da pod pritiskom po hitrih
rezultatih refleksivno seže po hitrejšem, zdaj nezanesljivem nadomestku.

### Ta premik izkoristite za upokojitev res zastarelih metrik izložka, ne le za dodajanje metrik izidov

Po disciplini upokojevanja metrik, ki se ne izplačajo več, iz teme 1.1 ta
trenutek uporabite kot nameren povod za odstranitev metrik izložka in
dejavnosti, ki jih je premik posebej razvrednotil, namesto preprostega
dodajanja metrik izidov na nespremenjeno obstoječo nadzorno ploščo. Plošča, ki
ohrani vsako staro metriko izložka in prišraufa nove metrike izidov, postane
napihnjena namesto res izboljšana.

### Naložbo v telemetrijo izidov obravnavajte kot trajno, neodvisno od konkretnega orodja UI ali odnosa s ponudnikom

Infrastrukturo za telemetrijo izidov zgradite kot trajno organizacijsko
zmogljivost, ne kot reakcijo na orodje UI, ki ga organizacija slučajno uporablja
letos. To načelo in infrastruktura, ki jo zahteva, preživita vsak odnos s
ponudnikom ali generacijo orodij, trajna zmogljivost pa program metrik zaščiti
pred naslednjim tehnološkim premikom enako kot pred sedanjim.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Plošča s prevlado metrik izložka | Hitre, poceni povratne informacije; večini organizacij znana | Zaradi vpliva generativne UI na ceno izložka zdaj dejavno nezanesljiva |
| Plošča s prevlado telemetrije izidov | Odporna na ta premik; meri, kar res šteje | Počasnejši, šumnejši signal; zahteva pravo naložbo v instrumentacijo |
| Dodajanje metrik izidov ob nespremenjene metrike izložka | Postopno, manj moteče | Ustvari napihnjeno ploščo namesto pravega izboljšanja |
| Popolno, namerno uravnoteženje k telemetriji izidov | Premik obravnava neposredno in v celoti | Zahteva največjo organizacijsko in naložbeno spremembo |

Osrednja napetost je v pravem pomenu ista, s katero je knjiga začela v temi 1.3,
zdaj priostrena do najnujnejše oblike: **hitre, znane povratne informacije proti
počasnejšemu, poštenemu signalu**. Metrike izložka je bilo vedno lažje in
hitreje ustvariti; argument te teme je, da je generativna UI ta kompromis iz
zgolj neoptimalnega premaknila v dejavno nevarnega. Napetost razrešite tako, kot
knjiga priporoča od uvodne teme: odločno obtežite proti izidom, sprejmite
počasnejše povratne informacije, ki pridejo s pravim merjenjem vrednosti, in
nelagodje teh počasnejših informacij obravnavajte kot pošteno ceno merjenja
nečesa resničnega namesto le priročnega.

## Vprašanja za razpravo z ekipo

1. **Kolikšen delež trenutne infrastrukture metrik in pozornosti na ploščah gre
   za metrike izidov v primerjavi z metrikami izložka in dejavnosti?** To
   razmerje pošteno izračunajte; večina organizacij pri prvi presoji ugotovi, da
   je bolj obteženo z izložkom, kot bi uganila.

2. **Katero konkretno naložbo v infrastrukturo za telemetrijo izidov smo
   odlagali v prid hitrejšemu, cenejšemu sledenju izložka?** Imenujte konkreten
   primer, instrumentacijo prevzema funkcij, orodja za povezovanje poslovnih
   izidov, in se pogovorite, kaj bi bilo potrebno za dejansko gradnjo.

3. **Je organizacija zgradila pravo potrpljenje za počasnejše povratne
   informacije telemetrije izidov ali nas pritisk po hitrih rezultatih vleče
   nazaj k hitrejšim, a zdaj nezanesljivim metrikam izložka?** Bodite pošteni
   glede tega vzorca v lastnem nedavnem poročanju in na pregledih.

4. **Katera metrika izložka ali dejavnosti na trenutni plošči je res kandidatka za
   upokojitev, zdaj ko argument te teme velja posebej zanjo?** Poiščite vsaj eno
   in se pogovorite, kaj bi jo moralo nadomestiti, namesto da preprosto pustite
   vrzel.

5. **Če bi se ponudnik naših orodij UI ali sedanja generacija programerskih
   pomočnikov prihodnje leto dramatično spremenila, bi program metrik še
   vzdržal?** To preizkusi, ali je naložba v telemetrijo izidov res trajna,
   zgrajena kot stalna zmogljivost, ali le reakcija, lastna trenutnemu stanju
   orodij.

6. **Kako bi bilo videti, če bi se organizacija v celoti zavezala argumentu te
   teme in naložbo v metrike odločno preuravnotežila k izidom namesto
   postopoma?** To konkretno skicirajte namesto da ostane abstraktno; vrzel med
   trenutnim stanjem in to vizijo je dejanski načrt organizacije za odziv na
   premik.

## Pogled po sektorjih

**Startup.** Zgodnjo gradnjo telemetrije izidov, preden so se metrike izložka
globoko zakoreninile v navado organizacije, je res lažje kot poznejšo predelavo.
Mlado podjetje, ki od začetka sprejme programersko pomoč UI, ima pravo priložnost
program metrik zgraditi z izidi na prvem mestu, namesto da bi moralo razgrajevati
obstoječo kulturo prevlade metrik izložka.

**Malo podjetje.** Naložbo v telemetrijo izidov usmerite na edino metriko izida,
ki najneposredneje odraža preživetje in rast (tema 5.3), namesto poskusa
celovite instrumentacije po vsaki kategoriji izidov iz te knjige. Skromna,
osredotočena naložba v telemetrijo izidov premaga celovito ploščo izložka, ki jo
je argument te teme zdaj posebej razvrednotil.

**Veliko podjetje.** Uravnoteženje, ki ga ta tema priporoča, je v tem obsegu
resnična, pomembna organizacijska sprememba, ki verjetno zahteva pokroviteljstvo
vodstva in večletni, večletrtletni načrt naložb. Obravnavajte ga z isto
resnostjo kot katerokoli drugo večjo naložbo v infrastrukturo iz te knjige in s
konkretnimi primeri iz tem 7.1 in 7.3, napihovanje metrik in redčenje kakovosti,
ki bi ju uravnotežena plošča ujela prej, zgradite notranjo utemeljitev naložbe.

**Javna uprava.** Vladni tehnološki programi, vrednoteni predvsem po metrikah
dostave in izložka (dostavljene funkcije, po urniku), so vse bolj ranljivi za
prav skepso, ki jo je opisala tema 5.3, argument te teme pa to ranljivost še
zaostri, ko sprejemanje orodij UI prodira v širšo panogo, iz katere vladne
agencije zaposlujejo in s katero se primerjajo. Telemetrijo izidov zgradite kot
primarno podlago javnega poročanja in utemeljevanja proračuna ter organizacijo
postavite pred, ne za ta premik.

## Primeri

**Veliko podjetje.** Inženirsko vodstvo programskega podjetja je, neposredno po
skoraj-zgrešenem primeru napihovanja metrik iz finančnega primera teme 7.1,
opravilo popolno revizijo razmerja naložb v metrike in ugotovilo, da je skoraj
70 % prostora na ploščah in truda z instrumentacijo namenjenega metrikam izložka
in dejavnosti, v telemetrijo izidov pa le skromna, nedosledna naložba. V
naslednjem letu je podjetje razmerje namerno preuravnotežilo, upokojilo več
metrik izložka, ki jih je revizija po temi 7.1 označila kot najbolj
izpostavljene, in sproščeno zmogljivost vložilo v instrumentacijo prevzema
funkcij in poslovnih izidov (temi 5.2 in 5.3). Nastalo ploščo, predstavljeno na
sestanku uprave naslednje leto, je isti prej skeptični član uprave izrecno
priznal kot občutno bolj zaupanja vredno podlago za vrednotenje inženirske
naložbe od prejšnje, z izložkom obtežene različice.

**Javna uprava.** Državna agencija za digitalne storitve, ki je nov inženirski
program metrik gradila iz nič prav zato, ker je prejšnja, z izložkom
prevladujoča plošča vzbujala vztrajno zakonodajno skepso, je to načelo izrecno
sprejela kot ustanovno odločitev zasnove: telemetrija izidov, čakalni čas
državljanov, stopnja dokončanja storitev, stopnja ubežnih napak, bo primarna
podlaga vsega javnega poročanja, metrike izložka in dostave pa ostanejo le
notranja diagnostična orodja, nikoli naslovni dokaz navzven. Ta zasnova z izidi
na prvem mestu, zgrajena namerno v luči premika generativne UI, ki ga ta del
opisuje, je poročanju agencije dala trajnost in verodostojnost pri nadzornem
odboru, ki ju predhodni program, zgrajen na predpostavkah prejšnje generacije
o izložku, nikoli ni dosegel.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos odločne zaveze telemetriji izidov je program metrik, ki ostane zaupanja
vreden in verodostojen skozi trenutni tehnološki premik in karkoli pride za
njim, namesto takega, ki ob naslednji pocenitvi izložka zaradi kake prihodnje
tehnologije potrebuje novo obsežno prenovo. Zgornji primer programskega podjetja
to kaže konkretno: uravnotežena plošča je neposredno popravila verodostojnost, ki
jo je prejšnja, z izložkom obtežena različica resnično ogrozila.

Skupni stroški lastništva so naložba v infrastrukturo za telemetrijo izidov, ki
jo ta tema priporoča, res pomembno, večletrtletno delo za veliko organizacijo,
tehtano proti trajnemu, dolgoročnemu tveganju programa metrik, ki postaja vse
manj zaupanja vreden, ko izložek še naprej postaja cenejši. Knjiga vas tega
stroška ne prosi sprejeti na lahko; je neposredna, nujna posledica, da argument
teme 1.3 vzamete tako resno, kot vas prosi ta zadnji del knjige.

## Protivzorci in pasti

- **Obravnavanje premika kot zahteve le po postopni prilagoditvi namesto po
  pravem uravnoteženju:** podcenjuje obseg spremembe, ki jo je generativna UI
  vnesla v pomen metrik izložka.
- **Dodajanje metrik izidov ob nespremenjen, še prevladujoč nabor metrik
  izložka:** ustvari napihnjeno ploščo namesto pravega uravnoteženja, za
  katerega se zavzema ta tema.
- **Gradnja naložbe v telemetrijo izidov kot reakcije na konkretno trenutno
  orodje UI namesto kot trajne zmogljivosti:** organizacijo pusti enako
  izpostavljeno naslednjemu tehnološkemu premiku.
- **Neizgrajeno organizacijsko potrpljenje za počasnejše povratne informacije
  telemetrije izidov:** tvega vrnitev k hitrejšim, a zdaj nezanesljivim metrikam
  izložka pod pritiskom po hitrih rezultatih.
- **Upokojitev metrik izložka brez prave nadomestne telemetrije izidov:** pusti
  merilno vrzel namesto pravega izboljšanja.
- **Predstavitev premika deležnikom le kot odziva na orodja UI namesto kot
  uresničitve ustanovnega načela knjige:** podcenjuje trajnost in splošnost
  argumenta.

## Model zrelosti

- **Raven 1, Začetek:** Plošča ostaja s prevlado metrik izložka brez namernega
  odziva na premik, ki ga ta del opisuje.
- **Raven 2, Razvoj:** Nekaj metrik izidov je dodanih, a skupno razmerje naložb
  ostaja obteženo z izložkom in nobena metrika ni bila namerno upokojena.
- **Raven 3, Standardizacija:** Po vsej organizaciji sta opravljeni namerna
  revizija in uravnoteženje k telemetriji izidov z upokojenimi res zastarelimi
  metrikami izložka.
- **Raven 4, Upravljanje:** Infrastruktura za telemetrijo izidov se obravnava
  kot prvovrstna, tekoča inženirska naložba, organizacijsko potrpljenje za
  njene počasnejše povratne informacije pa se dejavno goji in varuje.
- **Raven 5, Orkestracija:** Program metrik organizacije trajno, kot stalno
  načelo zasnove, vodi telemetrija izidov, dokazano odporen skozi trenutni
  tehnološki premik in izrecno zgrajen, da ostane odporen skozi naslednje.

## Ideje za razpravo

1. Kakšno je dejansko trenutno razmerje naložb med metrikami izidov in izložka?
2. Katero metriko izložka bi morali to četrtletje upokojiti in katera metrika izida naj jo nadomesti?
3. Kje nas je nepotrpežljivost organizacije nedavno potegnila nazaj k hitrejšim, a manj zaupanja vrednim metrikam izložka?
4. Je naša naložba v telemetrijo izidov trajna ali vezana na trenutno stanje orodij UI?
5. Kaj bi bilo potrebno, da bi se v celoti zavezali argumentu te teme namesto postopnega prilagajanja?

## Ključne ugotovitve

- Telemetrija izidov postane **nujna, ne le zaželena,** ko generativna UI
  izložek naredi poceni; to je ustanovno načelo teme 1.3, zdaj nujno.
- Metrike, ki **preživijo ta premik,** so tiste, h katerim knjiga ves čas gradi:
  ubežne napake, prevzem, poslovni izidi, zanesljivost in dobro počutje.
- Namerno **revidirajte in preuravnotežite razmerje naložb v metrike** z
  upokojitvijo res zastarelih metrik izložka, ne le z dodajanjem metrik izidov.
- Zgradite organizacijsko **potrpljenje za počasnejše povratne informacije
  telemetrije izidov** in se uprite vleku nazaj k hitrejšim, a zdaj
  nezanesljivim metrikam izložka.
- To naložbo zgradite kot **trajno zmogljivost,** neodvisno od konkretnega orodja
  ali ponudnika UI, ki program metrik ščiti pred prihodnjimi in sedanjim
  premikom.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (podlaga merjenja po izidih, na kateri gradita vsa
  knjiga in ta sklepna tema dela 7).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (razlikovanje
  uporabnih in nečimrnih metrik, ki ga argument te teme razširi v dobo UI).
- *The Innovator's Dilemma*, by Clayton M. Christensen (splošni vzorec, kako
  uveljavljene metrike in prakse ob prelomnem tehnološkem premiku postanejo
  obveznosti).
- *Measure What Matters*, by John Doerr (zastavljanje ciljev po izidih kot
  organizirajoče načelo programa metrik, model, za katerega ta tema trdi, da bi
  moral biti zdaj privzeti, ne izjema).
