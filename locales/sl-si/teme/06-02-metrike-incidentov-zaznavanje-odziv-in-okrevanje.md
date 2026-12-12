# 6.2 Metrike incidentov: zaznavanje, odziv in okrevanje

## Pregled in motivacija

Ta tema meri, kaj se zgodi, ko se proračun napak iz teme 6.1 porabi z dejansko
odpovedjo: **incidentom**, nenačrtovanim dogodkom, ki poslabša ali prekine
storitev. Štiri metrike tvorijo običajno besedišče za merjenje, kako dobro
organizacija to obvladuje: **povprečni čas do zaznavanja (MTTD)**, koliko časa
mine, preden organizacija opazi, da je nekaj narobe; **povprečni čas do
potrditve (MTTA)**, koliko časa, preden kdo prevzame odgovornost za odziv;
**povprečni čas do odprave** ali **okrevanja (MTTR)**, koliko časa do obnovitve
storitve, isti koncept, ki ga je tema 2.10 obravnavala posebej za odpovedi
zaradi uvajanj, zdaj posplošen na vsak incident ne glede na vzrok; in
**pogostost incidentov**, preprosto kako pogosto sploh nastajajo.

Osrednja skrb te teme, ki odmeva obravnavo stopnje neuspešnih sprememb v temi
2.10, je, da so te številke zaupanja vredne le toliko kot organizacijska kultura
okoli poštenega poročanja in razvrščanja incidentov. Ekipa, ki se boji krivde za
incident, ima vse spodbude, da premalo poroča, odlaša s potrditvijo, da ne bi
bila »na uri«, ali resen dogodek razvrsti kot manjši za zaščito lastnih metrik.
Praksa analiz po incidentu **[brez obtoževanja](https://en.wikipedia.org/wiki/Just_culture)**, ki so jo začele organizacije, kot je
Etsy, in jo formalizirala Googlova literatura o SRE, obstaja prav za odstranitev
te spodbude, ta tema pa jo obravnava kot predpogoj za zaupanja vredne podatke o
incidentih, ne neobvezno kulturno prijetnost na vrhu metrik.

Za velike ekipe metrike incidentov razkrijejo, ali zmožnost zaznavanja in
odziva organizacije, med drugimi naložbami orodja za povrnitev iz teme 2.10, res
deluje v resničnih, raznolikih razmerah, ne le v posebnem primeru odpovedi
zaradi uvajanja iz tiste teme. Velika podjetja in javne organizacije s kritično
infrastrukturo so na te metrike vezane tako notranje, za pravo operativno
izboljšanje, kot zunanje, da strankam, regulatorjem ali javnosti dokažejo, da se
incidenti obravnavajo kompetentno in se sčasoma izboljšujejo.

## Ključna načela

- **Kultura brez obtoževanja je predpogoj za zaupanja vredne podatke o
  incidentih,** ne neobvezen dodatek; strah pred krivdo enako kvari poročanje,
  hitrost potrjevanja in razvrščanje resnosti.
- **Zaznavanje, potrditev in odprava so ločene faze z ločenimi popravki.** Počasen
  skupni čas okrevanja lahko skriva zelo različne težave glede na to, katera
  faza je dejansko počasna.
- **Pogostost incidentov in MTTR sta parni signal,** podobno kot stopnja
  neuspešnih sprememb in čas okrevanja po DORA (tema 2.10): sam zase noben ne
  pove cele zgodbe.
- **Razvrščanje resnosti zahteva isto strogost kot razvrščanje ubežnih napak**
  (tema 5.1): dosledna, dokumentirana merila, ne priložnostne presoje.
- **Vrednost analize po incidentu je v sistemskem učenju, ne v ustvarjanju
  številke.** Metrika je stranski proizvod dobre prakse, ne njen cilj.

## Priporočila

### Čas odziva na incident razčlenite na ločene faze

Merite in poročajte čas zaznavanja (od dejanskega začetka odpovedi do trenutka,
ko jo kdo opazi), čas potrditve (od obvestila do prevzema odgovornosti) in čas
odprave (od prevzema do pravega okrevanja) ločeno, ne le kot eno mešano
skupno vrednost. Vsaka faza kaže na drug popravek: počasno zaznavanje na vrzel v
nadzoru in opozarjanju, počasna potrditev na težavo v dežurnem postopku ali
stopnjevanju, počasna odprava pa na vrzel v orodjih, operativnih navodilih ali
diagnostični zmožnosti (tema 2.10 to obravnava posebej za odpovedi zaradi
uvajanj).

### Zgradite in varujte res neobtoževalen postopek analize po incidentu

**Analiza po incidentu brez obtoževanja** preiskuje, kaj se je zgodilo in zakaj
je sistem to dopustil, izrecno pa se izogiba pripisovanju krivde posamezniku za
napako, ki bi jo vsaka razumna oseba v enakih okoliščinah in z enakimi podatki
verjetno lahko naredila. To disciplino dejavno varujte: vodstvo z zgledom
nekaznovalnih odzivov, izrecna pisna politika in navada vprašanja »kaj v našem
sistemu je to dopustilo« namesto »kdo je to naredil« so vse nujne, tekoče
naložbe, ne enkratna izjava o politiki.

### Resnost razvrščajte z doslednimi, dokumentiranimi, revidiranimi merili

Pri razvrščanju resnosti incidentov uporabite isto disciplino, ki jo tema 5.1
priporoča za ubežne napake: fiksno, dokumentirano lestvico po dejanskem učinku na
stranke ali podjetje, dosledno uporabljeno med ekipami, občasno revidirano glede
drsenja. Nedosledno razvrščanje, ene ekipe velikodušne, druge stroge, naredi
organizacijske podatke o incidentih enako nezanesljive za primerjavo kot
nedosledno razvrščeni podatki o napakah.

### Pogostost incidentov in MTTR spremljajte skupaj, nikoli ločeno

Izboljšujoč se MTTR ob naraščajoči pogostosti lahko nakazuje ekipo, ki postaja
boljša pri gašenju, medtem ko se zanesljivost sistema v resnici slabša; padajoča
pogostost ob slabšajočem se MTTR pa, da redkejše, a hujše in težje
diagnosticirljive odpovedi nadomeščajo pogoste manjše. Preglejte oboje skupaj,
natanko po disciplini parjenja hitrosti in stabilnosti iz metrik DORA v delu 2,
da dobite pošteno skupno sliko.

### Iz analiz po incidentu pridobivajte in spremljajte sistemske ukrepe, ne le metrik

Prava vrednost postopka analize so konkretni sistemski ukrepi, ki jih ustvari:
dodano manjkajoče opozorilo, izboljšano operativno navodilo, odstranjena
posamezna točka odpovedi. Te ukrepe do zaključka spremljajte z isto disciplino
kot zaostanek tehničnega dolga iz teme 4.5, ker analiza, ki rodi uvid brez
nadaljevanja, zapravi organizacijsko učenje, ki ga postopek namerava zajeti.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Ena mešana metrika časa odziva | Preprosta za poročanje | Skriva, katera faza, zaznavanje, potrditev, odprava, je dejanska težava |
| Po fazah razčlenjene metrike incidentov | Diagnostične, neposredno kažejo na pravi popravek | Zahtevajo skrbnejšo instrumentacijo vsakega prehoda faz |
| Pregled incidenta, usmerjen v krivdo | Deluje odgovorno, zadosti želji po dodelitvi odgovornosti | Kvari iskrenost prihodnjega poročanja in redko popravi dejanski sistemski vzrok |
| Praksa analiz brez obtoževanja | Ustvarja poštene podatke in prave sistemske popravke | Zahteva trajno kulturno naložbo in disciplino vodstva |

Osrednja napetost je **privlačnost osebne odgovornosti proti praktični potrebi po
poštenem poročanju**. Kriviti posameznika po incidentu lahko deluje
zadovoljujoče in je videti odločno vodenje, a zanesljivo pokvari podatke vsakega
prihodnjega incidenta, ker ljudje, ko se bojijo osebnih posledic, premalo
poročajo, odlašajo s potrditvijo ali napačno razvrstijo resnost. Napetost
namenoma in dosledno razrešite v prid praksi brez obtoževanja ob razumevanju, da
prava odgovornost izhaja iz popravljanja sistema, ki je dopustil odpoved, ne iz
kaznovanja posameznika, ki je bil slučajno prisoten.

## Vprašanja za razpravo z ekipo

1. **Ali čas odziva na incident razčlenimo na faze zaznavanja, potrditve in
   odprave ali spremljamo le eno mešano številko?** Če obstaja le mešana,
   izberite nedaven pomemben incident in poskusite razčlenitev rekonstruirati za
   nazaj, da vidite, kaj bi razkrila.

2. **Ali bi ekipa res verjela, da je naš postopek analize neobtoževalen, ali
   strah pred posledicami še oblikuje, kako se incidenti sporočajo in
   obravnavajo?** To vprašajte neposredno in pošteno; zapisana politika brez
   obtoževanja, ki se v praksi ne živi, ne daje zaupanja vrednih podatkov.

3. **Bi dve različni ekipi resnost istega incidenta razvrstili enako?** Izberite
   pravi, dvoumni pretekli incident in ga naj predstavniki različnih ekip
   razvrstijo neodvisno, nato rezultate primerjajte.

4. **Ali pogostost incidentov in MTTR pregledujemo skupaj ali ima eden več
   pozornosti kot drugi?** Dejansko prakso poročanja in pregledov preverite glede
   te parnosti, ki zrcali disciplino, ki jo tema 2.10 priporoča za stabilnostne
   metrike DORA.

5. **Kolikšen odstotek ukrepov iz analiz po incidentu v zadnjih šestih mesecih je
   bil dejansko izveden?** Če tega trenutno ne spremljate, je to vrzel, vredna
   poimenovanja; postopek z nizko stopnjo dokončanja ukrepov rodi uvid brez
   nadaljevanja.

6. **Je strah pred krivdo kdaj povzročil, da je kdo odlašal s poročanjem ali
   potrditvijo incidenta?** To je neprijetno, a pomembno vprašanje; pošten »da,
   in evo, kaj se je zgodilo« je za zdravje postopka veliko dragocenejši kot
   refleksivni »ne«.

## Pogled po sektorjih

**Startup.** Odziv na incidente je pri majhni ekipi pogosto neformalen po sili
razmer in formalna razčlenitev faz je sprva morda nepotrebna. Navada, vredna
zgodnjega sprejema, so norme pogovora brez obtoževanja od prvega incidenta, ker
je zgodaj postavljene kulturne navade veliko lažje ohraniti kot jih uvajati
nazaj, ko se uveljavi vzorec iskanja krivde.

**Malo podjetje.** Preprost, skupni dnevnik incidentov, tudi neformalen, z
osnovnim razvrščanjem resnosti in kratko neobtoževalno retrospektivo za vse
pomembno, zajame večino vrednosti te teme brez prefinjenih orodij ali namenske
platforme za upravljanje incidentov.

**Veliko podjetje.** Dosledno razvrščanje resnosti in prava, trajna kultura brez
obtoževanja sta v obsegu težje vzdržljivi in obe bistveni za zaupanja vredne,
primerljive podatke po desetinah ekip. Vlagajte v dokumentirana merila
razvrščanja, občasne revizije in dejaven zgled vodstva pri neobtoževalnem odzivu,
ker se kulturno drsenje k iskanju krivde brez namerne tekoče protiuteži prikrade
postopoma.

**Javna uprava.** Incidenti, ki prizadenejo javne storitve ali kritično
infrastrukturo, pogosto čakajo zunanje preverjanje, medijsko pozornost ali
formalno preiskavo, kar ustvarja močan pritisk k iskanju krivca, ki lahko
neposredno spodkoplje notranjo prakso brez obtoževanja, če ni dejavno
upravljan. Vzdržujte jasno notranjo disciplino brez obtoževanja za pravo
sistemsko učenje, ločeno od morebitnega zunanjega postopka odgovornosti po resnem
incidentu, in to razliko jasno sporočite osebju.

## Primeri

**Veliko podjetje.** Inženirska kultura plačilnega podjetja je leta neformalno
obravnavala incidente kot nekaj, pri čemer naj se potrditev čim dlje odlaša, da
ne bi videti odgovoren, kar je vodilo v dosledno slabe čase zaznavanja in
potrditve, ki jih je vodstvo sprva pripisalo neustreznim orodjem za nadzor.
Kulturni premik k res neobtoževalnim analizam, vključno s tem, da je vodstvo
javno in izrecno pohvalilo hitro, iskreno potrditev incidenta namesto le hitre
odprave, je v dveh četrtletjih merljivo izboljšal tako čas zaznavanja kot
potrditve in razkril, da je bilo izvirno ozko grlo kulturno, strah pred krivdo,
ne tehnično, neustrezna orodja, kot so sprva mislili.

**Javna uprava.** Operativni center agencije za javni prevoz je zgodovinsko
skoraj vsako motnjo storitve v notranjem dnevniku incidentov razvrstil kot
»manjšo«, vzorec, ki se je novemu direktorju za varnost zdel sumljiv ob
vztrajnih neformalnih pritožbah terenskega osebja o resnih ponavljajočih se
težavah. Preiskava je razkrila, da se je s klasifikacijo »manjša« bilo mogoče
izogniti obremenjujočemu formalnemu postopku poročanja za višje resnosti, kar je
ustvarilo nenamerno spodbudo za prenizko razvrščanje. Agencija je formalne
zahteve poročanja za vse resnosti poenostavila in osebje izrecno zaščitila pred
krivdo za pošteno sporočanje resnosti, poznejši podatki o incidentih pa so
pokazali točnejšo in bistveno višjo stopnjo res pomembnih motenj, ki je vodstvu
končno dala pošteno sliko za razvrščanje naložb v infrastrukturo.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos res neobtoževalnih, dobro razvrščenih, po fazah razčlenjenih metrik
incidentov so pošteni podatki, ki res poganjajo sistemsko izboljšanje, namesto
tolažilne, a lažne slike, ki jo ustvarita prenizko poročanje iz strahu ali
napačno razvrščanje. Zgornji primer plačilnega podjetja to kaže konkretno:
kulturni popravek, ne naložba v orodja, je razrešil to, kar je vodstvo napačno
diagnosticiralo kot tehnično težavo zaznavanja.

Skupni stroški lastništva so večinoma kulturna in postopkovna naložba: trajna
zaveza vodstva k praksi brez obtoževanja, dokumentirana in revidirana merila
razvrščanja resnosti in disciplina spremljanja ukrepov iz analiz do zaključka. Ta
naložba stane manj kot nadomestek, program metrik incidentov, ki daje
samozavestno napačne podatke, ker je strah pokvaril vsak vhod.

## Protivzorci in pasti

- **Pregled incidenta, usmerjen v krivdo:** kvari iskrenost poročanja, hitrost
  potrjevanja in razvrščanje resnosti vsakega prihodnjega incidenta.
- **Spremljanje le mešane številke časa odziva:** skriva, katera faza,
  zaznavanje, potrditev ali odprava, je dejansko težava.
- **Nedosledno razvrščanje resnosti med ekipami:** naredi organizacijske podatke
  o incidentih nezanesljive za primerjavo.
- **Pregledovanje pogostosti in MTTR osamljeno:** spregleda skupno, pošteno
  sliko, ki jo da parni signal.
- **Postopek analize, ki rodi uvid brez dokončanih ukrepov:** zapravi
  organizacijsko učenje, ki ga postopek namerava zajeti.
- **Zapisana politika brez obtoževanja, ki je vodstvo v praksi ne živi:**
  povzroči enako s strahom pokvarjene podatke kot odkrito obtoževalna kultura.

## Model zrelosti

- **Raven 1, Začetek:** Odziv na incidente je neformalen, poročanje nedosledno,
  kultura iskanja krivde pa dejavno odvrača pošteno poročanje.
- **Raven 2, Razvoj:** Nekaj spremljanja incidentov obstaja, a razvrščanje
  resnosti je nedosledno in praksa brez obtoževanja je razglašena, ne pa
  dosledno živeta.
- **Raven 3, Standardizacija:** Po vsej organizaciji se spremljajo po fazah
  razčlenjene metrike incidentov z doslednim, dokumentiranim razvrščanjem
  resnosti in res neobtoževalno prakso analiz.
- **Raven 4, Upravljanje:** Pogostost incidentov in MTTR se pregledujeta skupaj,
  ukrepi iz analiz se spremljajo do zaključka, razvrščanje pa se občasno revidira
  glede doslednosti.
- **Raven 5, Orkestracija:** Organizacija ima dokazljivo, trajno zgodovino prakse
  brez obtoževanja, ki daje poštene podatke in prave sistemske popravke, metrike
  incidentov pa neposredno in zanesljivo informirajo naložbe v zanesljivost.

## Ideje za razpravo

1. Bi naš postopek analize prestal pošten preizkus, ali je res neobtoževalen?
2. Kakšna je razčlenitev faz, zaznavanje, potrditev, odprava, našega najpočasnejšega nedavnega incidenta?
3. Bi dve ekipi resnost našega zadnjega pomembnega incidenta razvrstili enako?
4. Kolikšen odstotek nedavnih ukrepov iz analiz je bil dejansko izveden?
5. Je strah pred krivdo kdaj oblikoval, kako se je incident v naši ekipi sporočil ali obravnaval?

## Ključne ugotovitve

- **Kultura analiz brez obtoževanja je predpogoj** za zaupanja vredne podatke o
  incidentih; strah pred krivdo enako kvari poročanje, hitrost potrjevanja in
  razvrščanje.
- Čas odziva razčlenite na **faze zaznavanja, potrditve in odprave**, od katerih
  vsaka kaže na drug popravek.
- Resnost razvrščajte z **doslednimi, dokumentiranimi, revidiranimi merili**, ki
  zrcalijo disciplino ubežnih napak iz teme 5.1.
- **Pogostost incidentov in MTTR** pregledujte skupaj, nikoli ločeno, z isto
  disciplino parjenja kot stabilnostne metrike DORA.
- **Ukrepe iz analiz po incidentu spremljajte do zaključka**; metrika je stranski
  proizvod dobre prakse, ne njen cilj.

## Viri in nadaljnje branje

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (praksa analiz brez obtoževanja in metrike incidentov).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktični napotki
  za odziv na incidente in analize).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker (temeljni
  argument za sistemsko preiskovanje odpovedi brez obtoževanja).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy
  Engineering Blog (2012): zgodnja, vplivna formulacija prakse brez
  obtoževanja v delovanju programja.
