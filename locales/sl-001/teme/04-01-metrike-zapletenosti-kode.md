# 4.1 Metrike zapletenosti kode

## Pregled in motivacija

**[Ciklomatična zapletenost](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**,
ki jo je leta 1976 uvedel Thomas J. McCabe, šteje število neodvisnih poti skozi
potek nadzora dela kode: vsak `if`, zanka in veja prišteje k številu. Skoraj
petdeset let pozneje ostaja najbolj razširjena metrika zapletenosti kode skupaj s
sorodnicami, kot sta kognitivna zapletenost (ki gnezden in težko sledljiv potek
nadzora obteži bolj kot McCabeovo izvirno linearno štetje) in globina gnezdenja.
Te metrike delijo pravi, potrjen uvid: kodo z več neodvisnimi potmi je težje
povsem testirati, težje o njej sklepati in, po desetletjih empiričnih raziskav,
merljivo verjetneje vsebuje napake.

Ta tema ta uvid obravnava z resničnim spoštovanjem, a z enako resnostjo tudi
njegove meje. Metrike zapletenosti merijo eno konkretno lastnost kode in kodna
zbirka je lahko preprosta po vsaki metriki zapletenosti in še vedno slabo
zasnovana, slabo poimenovana ali vsebinsko neskladna na načine, ki jih noben
algoritem za štetje vej ne zazna. Po drugi strani nekatere neizogibno zapletene
težave res zahtevajo zapleteno kodo za pravilno rešitev in ekipa pod pritiskom za
zniževanje ocene zapletenosti lahko ustvari kodo, ki dobi dober rezultat, a je v
resnici težje razumljiva, ker bistveno zapletenost razširi po več datotekah in
plasteh posrednosti, namesto da bi jo zmanjšala.

Za velike ekipe si metrike zapletenosti zaslužijo mesto kot orodje za razvrščanje
po nujnosti: način, da med tisočimi datotekami najdete majhno podmnožico, ki se
ji bližji pogled najbolj splača, ne kot samostojna sodba o kakovosti kode. Velika
podjetja in javne organizacije, ki vzdržujejo kodne zbirke, prevelike, da bi jih
kdo prebral v celoti, so na to razvrščanje vezane pri usmerjanju redkega truda za
preoblikovanje in preglede tja, kjer bo naredil največ dobrega.

## Ključna načela

- **Metrike zapletenosti napovedujejo težavnost testiranja in napak; kakovosti ne
  merijo neposredno.** Obravnavajte jih kot en vhod, ne sodbo.
- **Oceno zapletenosti je mogoče izigrati z zakrivanjem, ne le z resničnim
  poenostavljanjem.** Razbitje zapletenosti po več datotekah lahko zniža oceno,
  ne da bi kodo res naredilo lažje razumljivo.
- **Nekaj zapletenosti je bistvene, ne naključne.** Res težka težava lahko zahteva
  res zapleteno kodo; cilj je zmanjšati naključno zapletenost, ne vse brez
  razlikovanja odpraviti.
- **Metrike zapletenosti uporabljajte za razvrščanje po nujnosti, ne kot
  točkovnico posameznika ali ekipe.** Kažejo, kam pogledati, ne koga kriviti.
- **Trend in osamelci štejejo več kot kakršenkoli absolutni prag.** Rastoč trend
  ali skrajni osamelec je uporabnejši kot eno povprečje ekipe.

## Priporočila

### Z metrikami zapletenosti razvrščajte trud za preglede in preoblikovanje

Analizo zapletenosti poženite po kodni zbirki in z rezultati določite prednosti,
kje se bližji človeški pregled ali naložba v preoblikovanje najbolj obrestuje:
funkcije ali datoteke z ocenami daleč nad tipičnim razponom zbirke so
najvrednejša mesta za prvi pogled. Ta raba za razvrščanje, iskanje, kam
pogledati, je najbolj obranljiva in dragocena uporaba metrik zapletenosti, veliko
bolj kot njihova raba kot absolutnih vrat uspeh/neuspeh.

### Pragove postavite glede na lastno kodno zbirko, ne po univerzalni številki

Absolutni pragovi zapletenosti, nekritično prevzeti iz industrijske konvencije
(ocena deset je pogosto navedeno praktično pravilo), so glede na domeno lahko
preblagi ali prestrogi: razčlenjevalnik ali stroj pravil ima lahko upravičeno
višjo izhodiščno zapletenost kot tipična storitev CRUD. Pragove umerite po
dejanski porazdelitvi zbirke in prekoračitev obravnavajte kot poziv k bližjemu
pogledu, ne kot samodejno neuspelo gradnjo, razen če je ekipa namenoma izbrala
strožjo politiko z zavedanjem njenih kompromisov.

### Pazite na izigravanje z razčlenitvijo brez resničnega poenostavljanja

Najpogostejši način izigravanja ocen zapletenosti je vzorec nadomestka iz teme
1.2, uporabljen na tej metriki: razbitje ene res zapletene funkcije v več manjših,
ki posamično dobro ocenijo, celotni sistem pa ostane enako težko razumljiv ali
včasih še težji, ker je logika zdaj raztresena po več datotekah z več
posrednosti med njimi. Metrike zapletenosti parite s kvalitativnim pregledom, ali
je razčlenitev kodo res razjasnila ali le premaknila zapletenost tja, kjer je
metrika ne vidi več.

### Pred odzivom ločite bistveno zapletenost od naključne

Preden visoko oceno zapletenosti obravnavate kot težavo za odpravo, vprašajte,
ali osnovna težava res zahteva toliko neodvisnih poti, logika izračuna davčnih
predpisov ima na primer upravičeno veliko vej, ali zapletenost izvira iz
izogibnih vzrokov: globoko gnezdenih pogojev, ki bi jih lahko sploščili,
podvojene logike, ki bi jo lahko združili, ali nejasnih meja odgovornosti, ki bi
jih lahko na novo potegnili. Le druga kategorija je prava težava kakovosti, ki naj
vas metrika spodbudi k popravku.

### Spremljajte trend in osamelce, ne le povprečnega posnetka

Povprečna ocena zapletenosti vse kodne zbirke, ki se malce premakne, redko
zahteva ukrep; ostro naraščanje zapletenosti konkretne datoteke čez več sprememb
ali majhno število skrajnih osamelcev v sicer lepo vzgojeni zbirki so veliko
koristnejši signali. Spremljajte tako trend skozi čas kot rep osamelcev in z njima
sprožite konkretno, ciljno preiskavo namesto široke, neosredotočene pobude za
zmanjšanje zapletenosti.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Absolutni univerzalni prag | Preprost, dosleden, lahek za avtomatizacijo | Prezre upravičene razlike domen; z razčlenitvijo ga je mogoče izigrati |
| Prag glede na kodno zbirko | Bolje umerjen na dejanski kontekst | Več priprave in občasna ponovna umeritev |
| Zapletenost kot avtomatizirana vrata gradnje | Uveljavlja doslednost brez režije človeškega pregleda | Lahko zapre upravičeno zapleteno, a dobro zasnovano kodo ali nagradi zakrito razčlenitev |
| Zapletenost kot signal za človeški pregled | Ujame prave težave kakovosti, ki bi jih sama razčlenitev spregledala | Zahteva več časa za človeški pregled kot polno avtomatizirana vrata |

Osrednja napetost je **avtomatizacija proti presoji**. Povsem avtomatizirana
vrata zapletenosti so poceni in dosledna, a lahko zaprejo upravičeno zapleteno,
dobro zasnovano kodo in nagradijo površno razčlenitev, ki oceno izigra brez
resničnega poenostavljanja. Napetost razrešite tako, da z avtomatizirano analizo
zapletenosti pridobite kandidate za pregled, samo presojo, ali je ta zapletenost
bistvena ali naključna, ali je preoblikovanje res razjasnilo ali le premaknilo
zapletenost, pa prihranite za človeškega pregledovalca namesto samih trdih
avtomatiziranih vrat.

## Vprašanja za razpravo z ekipo

1. **So naši pragovi zapletenosti umerjeni po dejanski porazdelitvi naše kodne
   zbirke ali nekritično prevzeti iz splošne industrijske konvencije?** Potegnite
   dejansko porazdelitev zapletenosti in preverite, ali so trenutni pragovi ob
   njej smiselni, namesto da predpostavite, da pogosto navedena številka
   univerzalno velja za vašo domeno.

2. **Smo kdaj videli funkcijo, razbito na več manjših, ne da bi nastala koda
   res postala lažje razumljiva?** To je najjasnejši znak vzorca izigravanja z
   razčlenitvijo, pred katerim tema svari. Poglejte nedavno preoblikovanje,
   motivirano predvsem z oceno zapletenosti, in pošteno ocenite, ali je
   izboljšalo pravo razumljivost.

3. **Kje v naši kodni zbirki je zapletenost bistvena za težavo in kje naključna
   in rešljiva?** Preglejte najvišje osamelce in jih izrecno razvrstite v ti dve
   kategoriji, ker le druga predstavlja pravo, uporabno težavo kakovosti.

4. **Ali z metrikami zapletenosti razvrščamo trud za preglede ali jih uporabljamo
   kot trda avtomatizirana vrata brez človeške presoje?** Pogovorite se, ali
   trenutni pristop pušča prostor za razlikovanje bistvenega in naključnega ali
   vsako prekoračitev obravnava enako ne glede na kontekst.

5. **Se je ocena zapletenosti kdaj, četudi neformalno, uporabila za sojenje
   kakovosti dela posameznega inženirja?** To tvega isto past ocenjevanja
   posameznikov, pred katero tema 3.4 svari za metrike dejavnosti, tu uporabljeno
   na metrikah kode, in vabi isti odziv z izigravanjem.

6. **Kako je videti trend zapletenosti v zadnjem letu za naše najbolj kritične,
   najpogosteje spreminjane datoteke?** To združite z analizo spreminjanja in
   vročih točk iz teme 4.3, ker datoteka, ki je hkrati zelo zapletena in pogosto
   spreminjana, zasluži pozornost veliko prej kot zapletena, a redko dotaknjena.

## Pogled po sektorjih

**Startup.** Metrike zapletenosti so v tem obsegu navadno manj nujne; kodna
zbirka je dovolj majhna, da neformalna domačnost pogosto nadomesti formalno
merjenje. Navada, vredna zgodnjega sprejema, je občasno pognati pregled
zapletenosti, da ujamete datoteko, ki tiho postaja neobvladljiva, preden ekipa
preraste zmožnost neformalnega zaznavanja.

**Malo podjetje.** Večina sodobnih orodij za statično analizo metrike
zapletenosti poroča v sklopu širše, brezplačne ali poceni nastavitve preverjanja
sloga; izhod uporabljajte kot občasni signal za razvrščanje namesto vlaganja v
namenska orodja. Pozornost najprej usmerite na najpogosteje spreminjane datoteke.

**Veliko podjetje.** Metrike zapletenosti so v velikem obsegu najvrednejše v
kombinaciji s podatki o spreminjanju (tema 4.3) za določanje prednosti naložb v
preoblikovanje po kodni zbirki, prevelike za ročni pregled. Pragove umerite po
storitvah ali domenah namesto ene organizacijske številke, ker se upravičena
zapletenost med vrstami sistemov močno razlikuje.

**Javna uprava.** Dolgoživi vladni sistemi pogosto v letih ali desetletjih
postopnih sprememb zahtev nabirajo zapletenost, revizija zapletenosti pa je lahko
prepričljivo, konkretno orodje za utemeljitev naložbe v posodobitev ali
preoblikovanje deležnikom, ki bi sicer videli sistem, ki preprosto »deluje« in
zato vanj ni vredno vlagati.

## Primeri

**Veliko podjetje.** Podjetje za obdelavo plačil je prvič opravilo revizijo
zapletenosti vse kodne zbirke in našlo eno samo funkcijo za preverjanje
transakcij s ciklomatično zapletenostjo, več kot desetkrat večjo od mediane
zbirke. Preiskava je pokazala, da je zapletenost skoraj povsem naključna: leta
postopno dodanih posebnih primerov za posamezne ponudnike plačil so se nabrala v
globoko gnezdene pogoje, ki jih je bilo mogoče preoblikovati v čistejši vzorec
strategije, ki loči logiko po ponudnikih. Preoblikovanje, določeno za prednost
prav zato, ker ga je revizija zapletenosti prepoznala kot najvrednejši cilj v
zbirki, je oceno zapletenosti funkcije zmanjšalo za več kot 80 % in, pomembneje,
v naslednjih dveh četrtletjih merljivo zmanjšalo stopnjo napak na tej poti kode.

**Javna uprava.** Desetletja star stroj za izračun prejemkov davčne uprave je
dobil zelo visoke ocene zapletenosti pri skoraj vsaki funkciji, kar je sprva
vodilo v predpostavko, da je treba ves sistem napisati znova. Natančnejši
pregled funkcije za funkcijo z ločevanjem bistvene od naključne zapletenosti je
pokazal, da večina zapletenosti res odraža zakonska pravila, ki imajo res toliko
upravičenih vej in posebnih primerov, predpisanih z zakonom, manjši del pa izhaja
iz izogibnega podvajanja po podobnih poteh izračuna. Ekipa je v preoblikovanje
zajela le del z naključno zapletenostjo, se izognila dragemu in tveganemu
popolnemu prepisu, a vseeno občutno izboljšala najbolj problematična področja
sistema.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos dobre rabe metrik zapletenosti je ciljna, visoko vredna naložba v
preoblikovanje: zgornji primer plačilnega podjetja kaže eno samo dobro ciljano
popravilo, prepoznano z analizo zapletenosti, ki je merljivo zmanjšalo napake na
natanko najtveganejši poti kode, za delček stroška široke neciljane pobude za
preoblikovanje.

Skupni stroški lastništva so nizki: večina sodobnih razvojnih verig metrike
zapletenosti izračuna samodejno v sklopu statične analize (tema 4.4), prava
naložba pa je čas človeške presoje za pravilno razlago rezultatov, ločevanje
bistvene od naključne zapletenosti in ujetje izigravanja z razčlenitvijo, ne
kakršenkoli večji strošek orodij.

## Protivzorci in pasti

- **Obravnavanje ocene zapletenosti kot neposredne sodbe o kakovosti:** meri eno
  konkretno lastnost, ne celotne kakovosti kode.
- **Razbijanje funkcije za izigravanje ocene brez resničnega poenostavljanja:**
  vzorec izigravanja z razčlenitvijo, ki ga ta tema izrecno imenuje.
- **Uporaba univerzalnega praga brez umeritve po lastni kodni zbirki:** glede na
  domeno da preblago ali prestrogo uveljavljanje.
- **Uporaba metrik zapletenosti za ocenjevanje posameznih inženirjev:** vabi
  izigravanje in zlorablja metriko, mišljeno za razvrščanje, ne sojenje.
- **Obravnavanje vse zapletenosti kot enako rešljive:** bistvena zapletenost iz
  res težke težave ni napaka za odpravo.
- **Prezrtje trenda in osamelcev v prid ravnemu povprečju vse zbirke:** spregleda
  najuporabnejši signal te družine metrik.

## Model zrelosti

- **Raven 1, Začetek:** Zapletenost se ne meri ali se meri z nepreverjenim
  splošnim univerzalnim pragom, uporabljenim nekritično.
- **Raven 2, Razvoj:** Metrike zapletenosti se zbirajo, a redko ukrepa po njih in
  ni razlikovanja med bistveno in naključno zapletenostjo.
- **Raven 3, Standardizacija:** Pragovi so umerjeni po porazdelitvi zbirke,
  metrike zapletenosti pa dosledno vodijo razvrščanje pregledov in
  preoblikovanja po vsej organizaciji.
- **Raven 4, Upravljanje:** Trend in osamelci zapletenosti se dejavno spremljajo
  in združujejo s podatki o spreminjanju (tema 4.3) za prednosti preoblikovanja;
  izigravanje z razčlenitvijo se dejavno opazuje.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretna, merljiva
  zmanjšanja stopnje napak, izsledena neposredno v preoblikovanje po
  zapletenosti, podatki o zapletenosti pa so redni, zaupanja vreden vhod v
  odločitve o inženirskih naložbah.

## Ideje za razpravo

1. Katera je naša najbolj zapletena funkcija ali datoteka in ali je njena zapletenost bistvena ali naključna?
2. Smo kdaj oceno zapletenosti izigrali z razčlenitvijo brez resnične poenostavitve?
3. So naši pragovi umerjeni po naši kodni zbirki ali nekritično prevzeti?
4. Kje se v naši zbirki trenutno prekrivata visoka zapletenost in veliko spreminjanje?
5. So podatki o zapletenosti kdaj informirali odločitev o naložbi v preoblikovanje ali ležijo neuporabljeni?

## Ključne ugotovitve

- Metrike zapletenosti, kot je **ciklomatična zapletenost**, napovedujejo
  težavnost testiranja in napak; celotne kakovosti kode ne merijo neposredno.
- Pred odzivom na visoko oceno ločite **bistveno zapletenost** (iz res težke
  težave) od **naključne** (izogibne z boljšo zasnovo).
- Pazite na **izigravanje z razčlenitvijo**: razbijanje kode za nižjo oceno brez
  resničnega poenostavljanja.
- Metrike zapletenosti uporabljajte za **razvrščanje po nujnosti**, usmerjanje
  človeškega pregleda in preoblikovanja, ne kot točkovnico posameznika ali togih
  avtomatiziranih vrat.
- Pragove umerite po **porazdelitvi lastne kodne zbirke** in spremljajte **trend
  in osamelce**, ne le ravnega povprečja.

## Viri in nadaljnje branje

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software
  Engineering* (1976): izvirni članek o ciklomatični zapletenosti.
- *Code Complete*, by Steve McConnell (praktični napotki za obvladovanje
  zapletenosti pri gradnji programja).
- *Working Effectively with Legacy Code*, by Michael Feathers (tehnike za varno
  zmanjševanje zapletenosti v obstoječi, težko spremenljivi kodi).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring
  Understandability" (SonarSource, 2018): metrika kognitivne zapletenosti in
  njena razlika od ciklomatične.
