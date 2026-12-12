# 2.9 Metrike pull requestov in pregledov kode

## Pregled in motivacija

[Pregled kode](https://en.wikipedia.org/wiki/Code_review) je navadno največji posamezni prispevek k čakalnemu času v
razčlenitvi cycle time iz teme 2.6, hkrati pa stopnja, ki jo ima ekipa najbolj
neposredno v svojih rokah za izboljšanje, za razliko od skupnega ozkega grla
platforme ali zunanje odvisnosti. Ta tema obravnava konkretne metrike, ki živijo
znotraj stopnje pregleda: čas do prvega pregleda, velikost pull requesta, število
krogov pregleda in porazdelitev obremenitve pregledovalcev ter kako z njimi
pospešiti pregled, ne da bi žrtvovali dejansko korist za kakovost, ki naj bi jo
pregled prinesel.

Tveganju, na katero je ta tema najbolj pozorna, knjiga še ni posvetila
neposredno: optimiziranje hitrosti pregleda lahko ob nepazljivosti tiho razje
kakovost pregleda. Ekipa, ki prepolovi čas do prvega pregleda s tem, da vse
odobri z gumijasto štampiljko, je izboljšala metriko in uničila dejansko
vrednost prakse. Vsako priporočilo te teme je napisano z mislijo na ta
kompromis, ker so metrike pull requestov med najlažje izigrljivimi v knjigi na
način, ki je na plošči videti dobro, kodno zbirko pa merljivo poslabša.

Za velike ekipe metrike pregledov razkrijejo težave z razporejanjem obremenitve,
ki so sicer nevidne: majhno število starejših inženirjev, ki vsrka nesorazmeren
delež pregledov, določena ekipa ali področje kodne zbirke, kjer pregledi
dosledno zastajajo, ali vzorec prevelikih pull requestov, zaradi katerih je
temeljit pregled praktično nemogoč ne glede na vestnost pregledovalca. Ti vzorci
se v velikem obsegu kopičijo veliko bolj kot v majhni ekipi, kjer vsi
neravnovesje vidijo neposredno, brez metrike.

## Ključna načela

- **Največji vzvod je navadno čas do prvega pregleda, ne temeljitost pregleda.**
  Večina zamude izhaja iz čakanja, da pull request kdo pogleda, ne iz dolgega
  pogovora, ko se začne.
- **Manjši pull requesti so pregledani hitreje in temeljiteje, ne le hitreje.**
  Velikost je vzvod za hitrost in kakovost hkrati.
- **Hitrost in kakovost pregleda nista samodejno v nasprotju, a ju je mogoče
  nepazljivo zamenjati.** Pred tem kompromisom se izrecno zavarujte.
- **Neravnovesje obremenitve pregledovalcev je pogosto in brez metrike navadno
  nevidno.** Majhno število ljudi pogosto vsrka nesorazmeren delež.
- **Te metrike so izpostavljene tveganju gumijaste štampiljke.** Hitra odobritev
  brez pravega preverjanja izniči ves namen pregleda.

## Priporočila

### Kot primarno metriko hitrosti spremljajte čas do prvega pregleda

Merite interval od odprtja pull requesta do prvega vsebinskega komentarja ali
odobritve pregledovalca, samodejno instrumentiran iz platforme za nadzor
različic. To je navadno prevladujoči prispevek k čakanju v stopnji pregleda
(tema 2.5, tema 2.6) in njegovo izboljšanje z jasnejšimi normami dodeljevanja,
praksami obveščanja ali namenskimi bloki časa za pregled navadno prinese
največje posamezno izboljšanje skupnega cycle time, ki je ekipi na voljo.

### Spremljajte velikost pull requestov in dejavno spodbujajte manjše spremembe

Merite spremenjene vrstice ali dotaknjene datoteke na pull request in vztrajno
veliko mediano obravnavajte kot signal, vreden neposrednega ukrepa. Manjši pull
requesti so pregledani hitreje, temeljiteje (pregledovalec lahko res drži celo
spremembo v glavi) in jih je lažje razveljaviti, če gre kaj narobe, kar se
neposredno navezuje na načelo velikosti serije za pogostostjo uvajanja v temi
2.10. Spodbujajte razbijanje velikih sprememb na zaporedje manjših, neodvisno
pregledljivih pull requestov, kjer delo to dopušča.

### Izrecno spremljajte porazdelitev obremenitve pregledovalcev

Spremljajte število dokončanih pregledov na osebo v drsnem oknu in posebej pazite
na majhno število ljudi, ki vsrka nesorazmeren delež. Ta vzorec je pogost, pogosto
pade na najizkušenejše ali najbolj zaupanja vredne inženirje in ustvarja tako ozko
grlo (njihova razpoložljivost omejuje pretočnost pregledov vse ekipe) kot
tveganje izgorelosti (tema 3.2 metrike dobrega počutja obravnava podrobneje).
Odgovornost za preglede namenoma krožite, namesto da se privzeto zbira okoli
najhitreje odzivnega.

### Izrecno se zavarujte pred tveganjem gumijaste štampiljke

Čas do prvega pregleda parite s signalom kakovosti: stopnjo napak ali incidentov,
izsledenih do sprememb, odobrenih brez enega komentarja, ali stopnjo popravkov po
združitvi za nedavno pregledano kodo. Ekipa, ki hitrost pregleda izboljša z
odobravanjem brez pravega preverjanja, bi morala videti poslabšanje tega varovala,
natanko načelo parjenja iz teme 1.2 za to družino metrik. Hitrosti pregleda nikoli
ne lovite brez te protimetrike na očeh.

### Število krogov pregleda uporabite za odkrivanje trenja, ne za sojenje posameznikov

Število krogov pregleda, skozi katere gre pull request pred združitvijo, lahko
nakazuje resnično trenje, nejasne zahteve, nestrinjanje glede pristopa,
nedosledna pričakovanja glede sloga, vredno raziskave na ravni procesa.
Izogibajte se sojenju avtorjev ali pregledovalcev po tej številki; veliko število
krogov je pogosteje sistemski ali komunikacijski signal kot osebni in njegovo
obravnavanje kot individualne točkovnice tvega prav tisti ocenjevalni odmik,
pred katerim svari tema 1.1.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Optimizacija le za čas do prvega pregleda | Hiter, jasen signal, lahek za instrumentacijo | Brez varovala lahko spodbuja površen pregled z gumijasto štampiljko |
| Optimizacija le za manjše pull requeste | Hkrati izboljša hitrost in temeljitost | Vsega dela se ne da čisto razbiti na majhne korake |
| Enakomerno kroženje obremenitve pregledov | Zmanjša tveganje ozkega grla in izgorelosti | Lahko upočasni pregled specializirane, težko pregledljive kode s posebnim znanjem |
| Zbiranje pregledov pri starejših inženirjih | Dosledno uporabljeno globoko strokovno znanje | Sčasoma ustvari ozko grlo in tveganje izgorelosti |

Osrednja napetost je **hitrost proti globini preverjanja**. Vsaka tehnika te teme
za hitrejši pregled, hitrejši prvi odziv, manjši pull requesti, bolj porazdeljena
obremenitev, nosi nekaj tveganja, da se pravo preverjanje zamenja, če jo lovite
brez kakovostnega varovala, ki ga ta tema priporoča. Napetost razrešite s parjenjem
vsake metrike hitrosti s signalom kakovosti, spremljanim v istem obdobju, da ekipa
loči pravo izboljšanje procesa od tiho erodirajočega standarda pregleda.

## Vprašanja za razpravo z ekipo

1. **Kakšen je naš dejanski čas do prvega pregleda in koliko skupnega cycle time
   porabi stopnja pregleda?** Potegnite pravo številko namesto zanašanja na vtis;
   čakanje na pregled je pogosto večje, kot ekipe predpostavljajo, prav ker je
   čas čakanja namesto dela lahko podceniti.

2. **Kakšna je mediana velikosti pull requesta in koliko zamude pri pregledu bi
   izginilo, če bi se ta velikost zmanjšala?** Veliki pull requesti se pregledujejo
   počasneje in verjetneje površno preprosto zato, ker pregledovalec celote ne
   more držati v glavi. Poglejte dejansko porazdelitev velikosti, ne le mediane.

3. **Ali je obremenitev pregledov zbrana pri majhnem številu ljudi in kaj bi se
   zgodilo s pretočnostjo, če bi bil eden od njih dva tedna nedosegljiv?**
   Vprašanje hkrati razkrije tveganje ozkega grla in izgorelosti. Potegnite
   dejanske podatke o obremenitvi namesto zanašanja na vtis.

4. **Smo kdaj metriko hitrosti pregleda izboljšali tako, da je ob premisleku
   zmanjšala dejansko preverjanje?** Bodite iskreni; to je natanko tveganje
   gumijaste štampiljke, ki ga ta tema imenuje, in vanj je lahko zdrsniti brez
   namerne odločitve.

5. **Kaj veliko število krogov pregleda navadno nakazuje v naši ekipi: pravo
   nestrinjanje, nejasne zahteve ali nedosledna pričakovanja glede sloga?**
   Poglejte vzorec pull requestov z nenavadno veliko krogi in diagnosticirajte
   dejanski vzorec, namesto da predpostavite, da se odraža na avtorju ali
   pregledovalcu.

6. **Ali imamo ob metrikah hitrosti pregleda parno kakovostno varovalo ali hitrost
   spremljamo osamljeno?** Če je pošten odgovor, da takega varovala ni, je to po
   načelu parjenja iz teme 1.2 vrzel, ki jo je vredno zapreti pred nadaljnjim
   potiskanjem hitrosti.

## Pogled po sektorjih

**Startup.** Pregled je pri majhni ekipi pogosto privzeto hiter, včasih skoraj
prehiter, pregled z enim odobritveljem z minimalnim preverjanjem, ker vsi vsem
zaupajo. Tveganje, na katero paziti ob rasti ekipe, je, da kakovost pregleda ne
raste z njeno velikostjo, ker neformalno zaupanje, ki je delovalo pri petih
inženirjih, pri petdesetih ne deluje samodejno.

**Malo podjetje.** Večina platform za nadzor različic privzeto poroča čas do
združitve in število pregledov; uporabite to namesto lastne instrumentacije.
Glavna disciplina, vredna sprejema, je preprosto opaziti, ali se je obremenitev
pregledov ob rasti ekipe tiho zbrala pri enem ali dveh ljudeh.

**Veliko podjetje.** Neravnovesje obremenitve pregledovalcev in ozka grla
specializiranega znanja so tu posebej pogosta, kjer globoko strokovno znanje o
kritičnem sistemu odgovornost za preglede zbere pri majhni skupini ne glede na
velikost ekipe. Vlagajte v namerno deljenje znanja in kroženje pregledov za
razširjanje strokovnosti, s čimer zmanjšate ozko grlo in tveganje, da bi znanje
živelo pri premalo ljudeh.

**Javna uprava.** Postopki pregleda imajo tu poleg ciljev kakovosti pogosto težo
skladnosti, kar lahko pull requeste po zasnovi poveča in preglede upočasni. Kjer
prave zahteve skladnosti terjajo temeljit pregled, izboljšave usmerite v
skrajšanje čakanja (hitrejše dodeljevanje, jasnejše razvrščanje) namesto v
okrnjeno globino pregleda in kompromis izrecno dokumentirajte, če mora
preverjanje ostati težko iz regulativnih razlogov.

## Primeri

**Veliko podjetje.** Inženirska organizacija podjetja za kibernetsko varnost je
ugotovila, da peščica vodilnih inženirjev opravi več kot 40 % vseh pregledov
kode v dvestočlanski organizaciji, neravnovesje, ki ga nihče ni neposredno
izmeril, dokler niso potegnili podatkov o obremenitvi pregledovalcev. Ta
koncentracija je bila ozko grlo, ker je razpoložljivost teh inženirjev omejevala
pretočnost pregledov vse organizacije, in tveganje izgorelosti, ki ga je ločeno
označila anketa o vključenosti (tema 3.2). Organizacija je uvedla strukturiran
program kroženja pregledov s ciljnimi delavnicami deljenja znanja in v dveh
četrtletjih se je obremenitev razširila na veliko širšo skupino, čas do prvega
pregleda pa se je kot neposreden stranski učinek zmanjšanega ozkega grla
izboljšal.

**Javna uprava.** Inženirska ekipa davčne uprave si je pod pritiskom za hitrejšo
dostavo zadala prepoloviti čas do prvega pregleda. V enem četrtletju je cilj
dosegla, poznejša revizija kakovosti pa je ugotovila oster porast pull requestov
za popravke napak po združitvi, zgoščen v spremembah, odobrenih z enim samim
kratkim komentarjem. Popravek ekipe je cilj hitrosti pariral z izrecnim
kakovostnim varovalom, stopnjo popravkov po združitvi v dveh tednih po pregledu,
in ekipo na novo usposobil, kaj vsebinski pregled dejansko zahteva, s čimer je
obnovil pravo preverjanje in obdržal večino izboljšanja hitrosti, ki je prišlo iz
boljšega dodeljevanja in manjših pull requestov.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos dobro upravljanih metrik pregledov je hitrejša dostava brez žrtvovanja
kakovosti, redka kombinacija: večina izboljšav dostave nekje zamenja hitrost za
tveganje, izboljšave v stopnji pregleda, manjši pull requesti, boljša
porazdelitev obremenitve, hitrejši prvi odziv, pa ob iskanju s kakovostnim
varovalom, ki ga ta tema priporoča, res izboljšajo oboje hkrati. Zgornji varnostni
primer je tipičen: odprava ozkega grla je izboljšala hitrost, kakovost pregleda pa
se je z razširjanjem znanja, če sploh, izboljšala.

Skupni stroški lastništva so nizki: večina metrik pride neposredno iz obstoječih
podatkov platforme za nadzor različic z minimalno dodatno instrumentacijo,
spremembe procesa, h katerim kažejo, kroženje pregledov, spodbujanje manjših pull
requestov, pa stanejo predvsem disciplino, ne naložbe v orodja.

## Protivzorci in pasti

- **Optimizacija časa do prvega pregleda brez parnega kakovostnega varovala:**
  vabi k odobravanju z gumijasto štampiljko, ki izniči namen pregleda.
- **Prezrtje koncentracije obremenitve pregledovalcev:** ustvari ozko grlo in
  tveganje izgorelosti, ki ostane nevidno, dokler ga ne izmerite.
- **Obravnavanje števila krogov pregleda kot individualne točkovnice:** je
  pogosteje sistemski ali komunikacijski signal kot osebni.
- **Sprejemanje vztrajno velikih pull requestov kot neizogibnih:** večino velikih
  sprememb je mogoče razbiti bolj, kot ekipe sprva mislijo.
- **Enaka globina pregleda ne glede na tveganje spremembe:** zapravlja preverjanje
  na nizkotvegane spremembe in morebiti premalo preveri visokotvegane.
- **Merjenje hitrosti pregleda brez preverjanja, ali je ob njej upadlo pravo
  preverjanje:** najpogostejši način nenamernega izigravanja te družine metrik.

## Model zrelosti

- **Raven 1, Začetek:** Metrike pregledov se ne spremljajo; porazdelitev
  obremenitve in velikost pull requestov sta nevidni.
- **Raven 2, Razvoj:** Nekaj podatkov o hitrosti pregleda obstaja iz privzetih
  nastavitev platforme, ni pa kakovostnega varovala in dejavnega upravljanja
  obremenitve pregledovalcev.
- **Raven 3, Standardizacija:** Čas do prvega pregleda, velikost pull requestov
  in obremenitev pregledovalcev se dosledno spremljajo z izrecnim kakovostnim
  varovalom ob izboljšavah hitrosti.
- **Raven 4, Upravljanje:** Obremenitev pregledovalcev se dejavno uravnava s
  kroženjem in deljenjem znanja; vzorci števila krogov se preiskujejo na ravni
  procesa namesto posameznika.
- **Raven 5, Orkestracija:** Metrike stopnje pregleda neposredno informirajo
  naložbe v proces, organizacija pa lahko skozi daljše obdobje dokaže hkratno
  izboljšanje hitrosti pregleda in s pregledom povezanih izidov kakovosti.

## Ideje za razpravo

1. Kakšna je naša trenutna mediana časa do prvega pregleda in kam ta čas v resnici gre?
2. Je obremenitev pregledov zbrana pri majhnem številu ljudi in kakšno je tveganje, če je kdo nedosegljiv?
3. Smo kdaj izboljšali hitrost pregleda na račun pravega preverjanja, četudi nenamerno?
4. Kakšna je mediana velikosti pull requesta in koliko manjše bi lahko bile večina sprememb?
5. Ali veliko število krogov pregleda obravnavamo kot sistemski signal ali kot sodbo o posamezniku?

## Ključne ugotovitve

- **Čas do prvega pregleda** je navadno največji posamezni vzvod v stopnji
  pregleda, večji od same dolžine pogovora.
- **Manjši pull requesti** hkrati izboljšajo hitrost in temeljitost pregleda.
- **Neravnovesje obremenitve pregledovalcev** je pogosto in brez neposrednega
  merjenja navadno nevidno; ustvarja ozko grlo in tveganje izgorelosti.
- Vsako metriko hitrosti pregleda parite z izrecnim **kakovostnim varovalom**, da
  ujamete tveganje gumijaste štampiljke, h kateremu je ta družina posebej
  nagnjena.
- **Število krogov pregleda** uporabite za diagnozo sistemskega trenja, ne za
  sojenje posameznih avtorjev ali pregledovalcev.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (prakse pregleda kode in njihova povezava z
  uspešnostjo dostave).
- Raziskave *Modern Code Review* Alberta Bacchellija in Christiana Birda
  (empirična študija praks pregleda kode v velikem obsegu).
- *Peer Reviews in Software: A Practical Guide*, by Karl E. Wiegers (zasnova
  postopka pregleda in njegovi kompromisi).
- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (razmislek o velikosti serije, uporabljen pri velikosti pull requestov).
