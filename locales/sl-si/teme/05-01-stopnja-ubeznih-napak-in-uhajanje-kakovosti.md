# 5.1 Stopnja ubežnih napak in uhajanje kakovosti

## Pregled in motivacija

**Stopnja ubežnih napak** meri napake, ki pridejo v produkcijo in vplivajo na
prave uporabnike, za razliko od napak, ujetih prej s testiranjem, pregledom kode
ali statično analizo, ki jih obravnava del 4. Razlika šteje ogromno: napaka,
ujeta v pregledu kode, stane minute popravka in noben uporabnik je ne vidi; ista
napaka, če uide v produkcijo, lahko stane ure odziva na incident, pravo škodo
strankam in merljivo okrnjeno zaupanje. Ta metrika je v pravem pomenu končna
točkovnica za vse, kar obravnava del 4, ker naraščajoča stopnja ubežnih napak
kljub močnim notranjim metrikam kakovosti (zapletenost, pokritost, statična
analiza) navadno pomeni, da ti notranji signali v resnici ne ujamejo vrst
odpovedi, ki štejejo za prave uporabnike.

Ta tema ubežne napake obravnava z resnostjo, ki si jo zasluži njihova cena, in se
hkrati upira skušnjavi, da bi surovo število obravnavala kot preprosto
točkovnico. Vse napake niso enake: tipkarska napaka v redko gledanem besedilu
pomoči in napaka s kvarjenjem podatkov v sistemu finančnih transakcij sta obe
tehnično ubežni napaki, enaka obravnava pa daje metriko, ki je preveč šumna za
ukrepanje ali, še huje, dejavno zavaja, kje živi pravo tveganje. Osrednje
priporočilo te teme, po resnosti obteženo spremljanje s skrbno pozornostjo na to,
kako se napake razvrščajo, je naravnost usmerjeno v to težavo.

Za velike ekipe je stopnja ubežnih napak eden najjasnejših mostov med notranjimi
inženirskimi metrikami te knjige in svetom strank, s katerim se ukvarja ves peti
del. Velika podjetja z njo utemeljujejo naložbe v prakse testiranja in pregledov iz
dela 4; javne organizacije, kjer ubežna napaka lahko pomeni napačen izračun
prejemka ali neuspelo interakcijo javne storitve, jo obravnavajo kot neposredno
mero javnega zaupanja in pravne izpostavljenosti, ne le notranjo inženirsko
statistiko.

## Ključna načela

- **Stopnja ubežnih napak je končna točkovnica za notranjo prakso kakovosti.**
  Rast kljub močnim metrikam dela 4 pomeni, da te ne ujamejo, kar šteje.
- **Resnost šteje več kot surovo število.** Napake obtežite po dejanskem učinku
  na stranke ali podjetje, ne z enako obravnavo vsake ubežne.
- **Doslednost razvrščanja je bistvena.** Dve ekipi z različnim razvrščanjem
  resnosti ustvarjata številke, ki jih ni mogoče pošteno primerjati.
- **Ta metrika je izpostavljena izigravanju definicij,** natanko kot stopnja
  neuspešnih sprememb (tema 2.10): zoženje, kaj šteje za »napako«, olepša
  številko brez manjše prave škode strankam.
- **Razvrščanje po temeljnem vzroku število spremeni v diagnostično orodje.**
  Vedeti, *zakaj* napake uhajajo, je uporabnejše kot le, koliko jih je.

## Priporočila

### Ubežne napake obtežite po resnosti z dosledno, dokumentirano lestvico

Vsako ubežno napako razvrstite po fiksni lestvici resnosti (običajno kritična,
večja, manjša ali oštevilčena enakovredna) glede na dejanski učinek na stranke
ali podjetje: izguba ali kvarjenje podatkov, varnostna izpostavljenost in popolna
nedostopnost funkcije sodijo na vrh; kozmetična težava brez funkcionalnega
učinka na dno. Spremljajte po resnosti obtežen trend, ne le surovega števila, da
skok manjših težav vizualno ne preplavi manjšega, a veliko posledičnejšega
porasta kritičnih.

### Merila razvrščanja poenotite med ekipami

Različne ekipe, prepuščene same, bodo resnost razvrščale po razhajajočih se
standardih, ene konservativno, druge popustljivo, zaradi česar je medekipna
primerjava brez pomena, in, še huje, ustvarijo spodbudo za velikodušno
razvrščanje navzdol, da bi bile številke lastne ekipe videti boljše (različica
izigravanja definicij iz teme 1.2). Objavite jasna, s primeri podprta merila
razvrščanja in občasno revidirajte vzorec razvrstitev po ekipah glede
doslednosti.

### Spremljajte [temeljni vzrok](https://en.wikipedia.org/wiki/Root_cause_analysis), ne le števila in resnosti

Za vsako ubežno napako zabeležite, zakaj je ušla: vrzel v testiranju, spregledan
robni primer v zahtevah, razlika okolij med pripravljalnim in produkcijskim,
pregled, ki je spregledal težavo. Podatke o temeljnih vzrokih skozi čas
združujte, da najdete sistemske vzorce; če določena kategorija (denimo napake
zaradi razlik okolij) prevladuje med vašimi ubežnimi, to neposredno pokaže na
konkretno, popravljivo vrzel v postopku namesto nejasnega splošnega poziva k
»več testiranja«.

### Ubežne napake povežite nazaj z izvornimi notranjimi signali kakovosti

Kjer je mogoče, ubežno napako izsledite do območja kode, iz katerega izvira, in
preverite, ali je to območje kazalo opozorilne znake v metrikah dela 4: ali je
bilo vroča točka zapletenosti (temi 4.1 in 4.3), ali je imelo nizko stopnjo
ubitih mutantov (tema 4.2), ali je statična analiza karkoli označila v bližini
(tema 4.4). Ta povezava potrdi, ali notranje metrike kakovosti res napovedujejo
prave napake, ki jih vidijo stranke, ali merijo nekaj, kar v vašem kontekstu ne
sovpada s tem, kar stranke dejansko doživijo.

### Preprečite, da razvrščanje napak postane vaja iskanja krivde

Analizo temeljnih vzrokov napak izrecno uokvirite kot vprašanje sistema, po
diagnostičnem okviru iz teme 1.1, ne kot iskanje krivde posameznika. Ekipa, ki se
boji krivde za ubežno napako, ima močno spodbudo, da premalo poroča, razvršča
navzdol ali se upira temeljiti analizi vzroka, kar vse pokvari prav podatke, od
katerih je tema odvisna. Praksa analiz po incidentu brez obtoževanja, podrobneje v
temi 6.2, tu velja neposredno.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Surovo število ubežnih napak | Preprosto za poročanje | Tipkarsko napako in kvarjenje podatkov obravnava enako; šumno in zavajajoče |
| Spremljanje, obteženo po resnosti | Točneje odraža dejanski učinek na stranke | Zahteva dosledno, disciplinirano razvrščanje |
| Od ekipe neodvisni standardi razvrščanja | Prožni, malo režije usklajevanja | Neprimerljive številke med ekipami; vabi popustljivo drsenje |
| Poenoteno, revidirano razvrščanje | Pošteno, primerljivo, se upira izigravanju | Zahteva tekoče upravljanje in občasno revidiranje |

Osrednja napetost je **lokalna prožnost proti medekipni primerljivosti**. Če
vsaka ekipa resnost razvršča, kot ji ustreza, je to preprosteje, a daje številke,
ki jih ni mogoče pošteno primerjati ali združevati na ravni organizacije, in
ustvarja tiho spodbudo, da ekipa razvršča velikodušno za zaščito lastnih metrik.
Napetost razrešite z naložbo v poenotena, dokumentirana merila in občasne
medekipne revizije in to obravnavajte kot upravljavsko delo (tema 1.4), vredno
naložbe glede na neposredno povezavo te metrike s pravim učinkom na stranke.

## Vprašanja za razpravo z ekipo

1. **Ali ubežne napake spremljamo po resnosti ali surovo število manjšo
   kozmetično težavo obravnava enako kot kritično težavo s podatki?** Potegnite
   dejansko nadzorno ploščo in preverite; če obteževanja po resnosti še ni, je to
   najdragocenejša sprememba, ki jo ta tema priporoča.

2. **Bi dve različni ekipi resnost iste napake razvrstili enako ali se je
   razvrščanje po organizaciji razhajalo?** Izberite pravo, dvoumno pretekla
   napako in jo naj predstavniki dveh ekip razvrstijo neodvisno; rezultata
   pošteno primerjajte.

3. **Kateri je naš najpogostejši temeljni vzrok ubežnih napak in ali ga trenutni
   postopek res obravnava ali se le odzivamo na posamezne incidente, ko
   nastanejo?** Podatke o temeljnih vzrokih za zadnjih nekaj mesecev združite in
   poiščite prevladujoči vzorec.

4. **So se ubežne napake izsledile do področij, ki so jih notranje metrike
   kakovosti (zapletenost, pokritost, statična analiza) že označile kot
   tvegana?** Ta povezava potrdi, ali metrike dela 4 res napovedujejo v vašem
   kontekstu ali spregledajo vrste odpovedi, ki v resnici štejejo.

5. **Ali je postopek razvrščanja napak občuten kot varen ali se inženirji bojijo
   krivde pri poročanju ali razvrščanju napake, povezane z njimi?** Kultura
   iskanja krivde sistematično kvari te podatke s prenizkim poročanjem in
   popustljivim razvrščanjem; glede trenutne kulture bodite pošteni.

6. **Se je stopnja ubežnih napak kdaj sumljivo hitro izboljšala brez ustrezne
   spremembe v praksi testiranja ali pregledov?** Enako kot pri stopnji
   neuspešnih sprememb (tema 2.10) je to najjasnejši znak, da so se premaknila
   merila razvrščanja, ne pravo tveganje.

## Pogled po sektorjih

**Startup.** Formalno razvrščanje po resnosti je pri majhnem obsegu napak in
majhni ekipi, ki se o vsaki lahko neposredno pogovori, pogosto nepotrebno.
Navada, vredna zgodnjega sprejema, je dosledno spremljanje napak od začetka, tudi
neformalno, da zgodovinski podatki obstajajo, ko ekipa zraste dovolj za
formalnejšo analizo.

**Malo podjetje.** Preprosta, skupna lestvica resnosti, tudi tristopenjska
(kritična, večja, manjša), ki jo dosledno uporablja, kdorkoli obravnava podporo
in triažo hroščev, zajame večino vrednosti te teme brez prefinjenih orodij ali
namenske funkcije kakovosti.

**Veliko podjetje.** Doslednost razvrščanja med ekipami je tu najbolj vzvodna
naložba, ker neskladni standardi po desetinah ekip primerjavo kakovosti po
organizaciji naredijo brez pomena. Vlagajte v dokumentirana, s primeri podprta
merila in občasno revidiranje ter ubežne napake sistematično povežite nazaj z
notranjimi signali kakovosti dela 4, da potrdite, kateri od njih v vaši
organizaciji res napovedujejo.

**Javna uprava.** Ubežna napaka v javno dostopnem sistemu ali sistemu za izračun
prejemkov poleg inženirskih stroškov nosi pravno težo in težo javnega zaupanja.
Razvrščanje po resnosti pri napakah, ki prizadenejo storitve za državljane,
obravnavajte posebej strogo in bodite pripravljeni na zunanje preverjanje
odločitev o razvrščanju, kar močno govori v prid dokumentiranim, revidiranim,
doslednim merilom namesto priložnostnih presoj.

## Primeri

**Veliko podjetje.** Število ubežnih napak programskega podjetja z naročninami je
dve četrtletji raslo in prva skrb se je osredotočila na surovo številko. Analiza,
obtežena po resnosti, je pokazala, da je porast skoraj povsem v manjših,
kozmetičnih težavah in sovpada z nedavno prenovo uporabniškega vmesnika,
kritične in večje napake pa so se v istem obdobju celo rahlo zmanjšale. Analiza
temeljnega vzroka skoka manjših težav je pokazala na vrzel v testiranju
vizualnih regresij prav za nove komponente vmesnika, ciljni, poceni popravek, ki
bi bil povsem spregledan, če bi se ekipa na surovo, neobteženo število odzvala
kot na neločeno krizo kakovosti.

**Javna uprava.** Sistem za izračun prejemkov državne agencije za brezposelnost
je imel ubežno napako, ki je več mesecev pred odkritjem napačno zavrnila majhen
odstotek sicer upravičenih zahtevkov. Preiskava temeljnega vzroka je
ugotovila, da napaka izvira iz območja kode, ki ga je notranji pregled kakovosti
osemnajst mesecev prej označil kot vročo točko zapletenosti (temi 4.1 in 4.3),
a vroča točka nikoli ni bila postavljena v prednost za sanacijo, ker še ni bilo
napake, ki bi tveganje naredila konkretno. Popravljen postopek agencije zdaj
označena področja vročih točk izrecno obteži višje pri prednostih testiranja in
pregledov prav zaradi te dokazane, potrjene povezave med notranjimi signali
zapletenosti in pravim tveganjem ubežnih napak.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos strogega spremljanja stopnje ubežnih napak z obteževanjem po resnosti in
analizo temeljnih vzrokov je zmožnost usmeriti naložbo v kakovost tja, kjer bo
res zmanjšala škodo strankam, namesto odziva na neločeno število, ki brez
razlikovanja meša trivialne in hude težave. Zgornji primer programskega podjetja
z naročninami to jasno kaže: odziv na surovo število bi sprožil široko,
neosredotočeno pobudo za kakovost, po resnosti obtežen, na temeljnem vzroku
utemeljen odziv pa je prepoznal konkretno, poceni, ciljno popravilo.

Skupni stroški lastništva zajemajo disciplino razvrščanja (dosledna merila,
občasne revizije) in trud s spremljanjem temeljnih vzrokov, oboje pretežno
naložbi v postopek, ne v orodja. Ta naložba se povrne neposredno v strošku
škode strankam in odziva na incidente, ki se mu izognete z usmerjanjem truda za
kakovost na dejanske, potrjene vire tveganja ubežnih napak.

## Protivzorci in pasti

- **Obravnavanje surovega števila napak kot metrike:** zlije trivialne in hude
  težave in zamegli pravi signal.
- **Nedosledno razvrščanje resnosti med ekipami:** medekipno primerjavo naredi
  brez pomena in vabi popustljivo drsenje razvrščanja.
- **Brez spremljanja temeljnih vzrokov:** število spremeni v številko brez
  diagnostične vrednosti in sistemske vzorce pusti nevidne.
- **Kultura poročanja, ki išče krivce:** kvari podatke s prenizkim poročanjem in
  popustljivim razvrščanjem, natanko tveganje izpostavljenosti spodbudam iz teme
  1.2.
- **Nikoli povezovanje ubežnih napak nazaj z notranjimi signali kakovosti:**
  zamudi priložnost, da napovedne metrike dela 4 potrdite ali ovržete ob pravih
  izidih.
- **Sumljivo hitro izboljšanje brez spremembe postopka v ozadju:** najjasnejši
  znak, da so se premaknila merila razvrščanja, ne pravo tveganje.

## Model zrelosti

- **Raven 1, Začetek:** Ubežne napake se spremljajo, če sploh, kot surovo število
  brez obteževanja po resnosti ali analize temeljnih vzrokov.
- **Raven 2, Razvoj:** Nekaj razvrščanja po resnosti obstaja, a se standardi med
  ekipami razlikujejo in spremljanje temeljnih vzrokov je nedosledno.
- **Raven 3, Standardizacija:** Razvrščanje po resnosti je po vsej organizaciji
  poenoteno in dokumentirano, razvrščanje po temeljnih vzrokih pa se dosledno
  uporablja.
- **Raven 4, Upravljanje:** Ubežne napake se sistematično izsledijo nazaj do
  notranjih signalov kakovosti za potrditev njihove napovedne vrednosti,
  razvrščanje pa se občasno revidira glede doslednosti.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretna, merljiva
  zmanjšanja stopnje ubežnih napak zaradi ciljne naložbe v kakovost na podlagi
  temeljnih vzrokov, potrjene ob notranjih signalih kakovosti.

## Ideje za razpravo

1. Bi naša najhujša ubežna napaka prejšnjega četrtletja v drugi ekipi dobila enako razvrstitev?
2. Kateri je naš najpogostejši temeljni vzrok ubežnih napak in ali ga res obravnavamo?
3. Se je ubežna napaka kdaj izsledila do področja, ki so ga notranje metrike že označile?
4. Ali se ekipa počuti varno pri poročanju in poštenem razvrščanju napake, ki jo je povzročila?
5. Kaj bi po resnosti obtežen pogled na trenutno število napak razkril, česar surovo število ne?

## Ključne ugotovitve

- Stopnja ubežnih napak je **končna točkovnica** za notranjo prakso kakovosti;
  rast kljub močnim metrikam dela 4 pomeni, da te ne ujamejo, kar šteje.
- **Obtežite po resnosti** z dosledno, dokumentirano, revidirano lestvico, nikoli
  le s surovim številom.
- Spremljajte **temeljni vzrok**, ne le števila in resnosti, da metriko
  spremenite v pravo diagnostično orodje.
- **Ubežne napake povežite z notranjimi signali kakovosti** (zapletenost,
  pokritost, statična analiza), da potrdite, ali ti res napovedujejo.
- Varujte se **kulture iskanja krivde**, ki poročanje in razvrščanje kvari s
  prenizkim poročanjem in popustljivim drsenjem.

## Viri in nadaljnje branje

- *Site Reliability Engineering*, by Betsy Beyer, Chris Jones, Jennifer
  Petoff, and Niall Richard Murphy, eds. (praksa analiz po incidentu brez
  obtoževanja, uporabna pri analizi temeljnih vzrokov napak).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (razmerje med praksami dostave in izidi kakovosti).
- *Code Complete*, by Steve McConnell (prakse razvrščanja napak in analize
  temeljnih vzrokov).
- *The Field Guide to Understanding Human Error*, by Sidney Dekker (sistemski,
  brez obtoževanja uokvirjen pogled na preiskovanje odpovedi).
