# 4.4 Statična analiza in metrike smradov kode

## Pregled in motivacija

Orodja za **[statično analizo](https://en.wikipedia.org/wiki/Static_program_analysis)**
pregledujejo izvorno kodo brez izvajanja in označujejo vzorce, za katere je
znano, da so povezani z napakami, varnostnimi ranljivostmi ali težavami z
vzdržljivostjo: nedosegljivo kodo, nezaprte vire, sumljive pretvorbe tipov,
podvojeno logiko in širšo kategorijo **smradov kode**, strukturnih vzorcev, ki
niso nujno napake, a kodo navadno naredijo težje razumljivo, preizkusljivo ali
varno spremenljivo. Statična analiza je avtomatizirana, neprekinjena plast pod
bolj ciljnimi metrikami drugih tem tega dela, ki teče ob vsakem commitu in
težave pokaže v trenutku vnosa, namesto da čaka na občasno revizijo.

Osrednja skrb te teme je vrzel med tem, kar orodja za statično analizo
poročajo, in tem, kar v resnici šteje. Orodje lahko v veliki kodni zbirki
označi tisoče ugotovitev in število ugotovitev samo je slaba metrika, ker zlije
trivialne slogovne preference s pravim, hudim tveganjem in ga je mogoče znižati
z utišanjem enako zlahka kot s pravimi popravki. Vrednost statične analize ne
izhaja iz surovega števila ugotovitev, temveč iz tega, kako dobro organizacija
razvršča po resnosti, preprečuje nazadovanje in se upira skušnjavi, da bi
presojo orodja obravnavala kot nadomestek za človeški pregled namesto kot
dopolnilo.

Za velike ekipe je statična analiza edini praktičen način uveljavljanja
izhodiščne kakovosti kode in varnostne higiene po kodni zbirki, večji, kot jo
katerakoli ekipa lahko v celoti ročno pregleda. Velika podjetja in javne
organizacije, ki se pogosto srečujejo z zahtevami skladnosti glede praks varnega
kodiranja, se na statično analizo opirajo kot na dokumentiran, revidiran dokaz,
da je bila izhodiščna stopnja nadzora uporabljena dosledno, ne le, ko je
človeški pregledovalec slučajno opazil težavo.

## Ključna načela

- **Surovo število ugotovitev je samo slaba metrika.** Zlije trivialne in hude
  težave in ga je mogoče izigrati z utišanjem namesto pravih popravkov.
- **Razvrščanje po resnosti šteje več kot količina.** Majhno število kritičnih
  ugotovitev zasluži več pozornosti kot veliko trivialnih.
- **Statična analiza dopolnjuje človeški pregled; ne nadomesti ga.** Orodja
  ujamejo vzorce; namena ali poslovnega konteksta ne razumejo.
- **Trend »novo vnesenih težav« je uporabnejši od skupnega števila
  zaostanka.** Pove, ali se trenutna praksa izboljšuje ali nazaduje.
- **Lažne pozitive razjedajo zaupanje v orodje.** Neupravljana stopnja lažnih
  pozitivov vodi ekipe v množično prezrtje ugotovitev, tudi pravih.

## Priporočila

### Spremljajte ugotovitve, obtežene po resnosti, ne surovega števila

Orodja za statično analizo nastavite tako, da ugotovitve razvrščajo po resnosti
(kritična, visoka, srednja, nizka ali enakovredna lestvica), in spremljajte po
resnosti obtežen trend namesto ravnega skupnega števila. Kodna zbirka brez
kritičnih ugotovitev in s petsto slogovnimi predlogi nizke resnosti je v povsem
drugem stanju kot zbirka s petdesetimi kritičnimi ugotovitvami in brez slogovnih
težav, surovo število pa ju obravnava približno enako, čeprav nista.

### Vrata postavite na novo vnesene ugotovitve, ne na ves zgodovinski zaostanek

Večina uveljavljenih kodnih zbirk nosi zaostanek ugotovitev iz preteklosti, ki
je starejši od trenutne prakse in bi ga bilo naenkrat nedopustno drago
popraviti. Namesto blokiranja vsega dela, dokler ves zaostanek ni odpravljen,
vrata CI postavite na to, ali določena sprememba vnaša nove ugotovitve nad
dogovorjenim pragom resnosti, pri tem pa naj se zaostanek postopoma krči z
običajnim vzdrževanjem ob preprečenem nadaljnjem kopičenju. To razlikovanje
zrcali priporočilo o tleh pokritosti iz teme 4.2: zaščitite pred nazadovanjem
namesto zahtevanja nerealnega popravka vsega naenkrat.

### Dejavno upravljajte stopnjo lažnih pozitivov

Občasno preglejte vzorec ugotovitev, zlasti vsake kategorije z veliko količino,
in preverite, koliko je pravih lažnih pozitivov, primerov, ko je orodje
označilo vzorec, ki v kontekstu ni težava. Nastavitve pravil uglasite tako, da
posebej utišate res šumne, malovredne kategorije pravil, namesto da ekipe
razvijejo navado prezrtja celotnega izhoda, ker je preveč šuma. Visoka,
neupravljana stopnja lažnih pozitivov je najhitrejši način za uničenje
verodostojnosti programa statične analize.

### Ugotovitve statične analize uporabljajte kot poziv k pregledu, ne samodejno sodbo

Tudi upravičena ugotovitev, ki ni lažni pozitiv, ne zahteva vedno samodejnega,
obveznega popravka; nekateri označeni vzorci so ob določenem kontekstu, ki ga
orodje ne vidi, sprejemljivi. Zgradite lahek postopek, po katerem človek
ugotovitev pregleda in jo popravi ali izrecno, vidno opusti z dokumentiranim
razlogom, namesto slepega uveljavljanja vsake ugotovitve kot obvezne ali
tihega, nedokumentiranega utišanja, ki sčasoma razje vrednost orodja.

### Statično analizo združite z drugimi metrikami kakovosti kode tega dela

Ugotovitve statične analize, ocene zapletenosti (tema 4.1) in podatki o vročih
točkah (tema 4.3) so dopolnjujoči se dokazi, ne tekmujoče metrike. Datoteka z
visoko zgoščenostjo nerešenih ugotovitev statične analize, ki je hkrati vroča
točka spreminjanja in zapletenosti, je posebej močan kandidat za prednostno
pozornost, ker več neodvisnih signalov vodi k istemu sklepu.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Surovo število ugotovitev kot metrika | Preprosto za poročanje | Zlije trivialne in hude težave; lahko izigran z utišanjem |
| Trend, obtežen po resnosti | Točneje odraža dejansko tveganje | Zahteva tekoče vzdrževanje razvrščanja po resnosti |
| Vrata na celotni zgodovinski zaostanek | Na dolgi rok največja čistost kode | Pri uveljavljenih zbirkah pogosto nepraktično; lahko ustavi vse delo |
| Vrata le na nove ugotovitve | Praktično, preprečuje nazadovanje, zaostanek se postopoma krči | Starejše težave brez namernega načrta sanacije ostanejo dlje |

Osrednja napetost je **temeljitost proti praktičnosti**. Politika statične
analize, ki zahteva odpravo vsega zgodovinskega zaostanka pred vsakim novim
delom, je temeljita, a za vsako zbirko s pravo zgodovino navadno nepraktična,
ekipe pod tem pritiskom pa ugotovitve raje množično utišajo, kot jih res
popravijo. Napetost razrešite z doslednimi vrati na nove ugotovitve ob ločenem,
namenoma odmerjenem sanacijskem naporu proti starejšemu zaostanku, prednostno
urejenem z razvrščanjem po resnosti in navzkrižnim preverjanjem, ki ga
priporočata ta tema in tema 4.3.

## Vprašanja za razpravo z ekipo

1. **Ali spremljamo trend, obtežen po resnosti, ali le surovo skupno število
   ugotovitev?** Potegnite dejansko nadzorno ploščo in preverite; surovo število
   je pri mnogih orodjih privzeto in za prikaz resnosti je pogosto potrebna
   namerna nastavitev.

2. **Kakšen je naš trenutni starejši zaostanek nerešenih ugotovitev in imamo
   nameren, odmerjen načrt za njegovo zmanjšanje ali se le neomejeno kopiči?**
   Neobravnavan, tiho rastoč zaostanek je pogost in vreden poštenega
   poimenovanja namesto neraziskanega puščanja.

3. **Kakšna je naša ocenjena stopnja lažnih pozitivov za kategorije z največ
   ugotovitvami in smo nastavitve pravil temu prilagodili?** Če tega nikoli niste
   preverili, vzorčite nekaj ugotovitev iz najbolj šumne kategorije in pošteno
   ocenite, koliko je res uporabnih.

4. **Ali inženirji v ekipi ugotovitvam statične analize zaupajo ali so se jih
   naučili izklapljati, ker je preveč izhoda šum?** To je neposredno, iskreno
   vprašanje občutka, vredno zastaviti ekipi, ker orodje, ki ga prezrejo, ne
   prinaša prave vrednosti, ne glede na teoretično zmožnost.

5. **Kako trenutno obravnavamo upravičeno ugotovitev, za katero ekipa meni, da
   jo je ob določenem kontekstu treba opustiti?** Preverite, ali je v postopku
   to vidna, dokumentirana odločitev ali se zgodi s tihim, nedokumentiranim
   utišanjem, ki sčasoma razje signal orodja.

6. **Kje se ugotovitve statične analize, ocene zapletenosti in podatki o vročih
   točkah stekajo v isto datoteko ali modul?** Te tri signale izrecno navzkrižno
   preverite; skladnost več neodvisnih metrik je močnejši signal za prednost
   kot katerakoli posamezna.

## Pogled po sektorjih

**Startup.** Lahko, brezplačno orodje za statično analizo, vključeno v CI od
začetka, je poceni zavarovanje in resnične težave ujame zgodaj, preden se sploh
lahko nabere starejši zaostanek. Nabor pravil ohranite osredotočen na res
visokovredne, malo šumne kategorije namesto takojšnjega vklopa vseh
razpoložljivih pravil.

**Malo podjetje.** Večina sodobnih jezikovnih ekosistemov vključuje zmogljiva
brezplačna orodja za statično analizo; vklop v CI z razumnim privzetim naborom
pravil zahteva malo naložbe. Osredotočite se na vrata na nove ugotovitve namesto
poskusa odprave obstoječega zaostanka naenkrat.

**Veliko podjetje.** Namerno upravljanje stopnje lažnih pozitivov in razvrščanja
po resnosti postane v tem obsegu bistveno, ker slabo uglašeno orodje s
pretiranim šumom po desetinah ekip bo prezrto po vsej organizaciji. Vlagajte v
namenskega lastnika nastavitev orodja in uglaševanje pravil obravnavajte kot
tekočo disciplino, ne enkratno nalogo postavitve.

**Javna uprava.** Ugotovitve statične analize, zlasti varnostne, so pogosto
neposredno pomembne za zahteve skladnosti in revizij. Vzdržujte dokumentiran,
revidiran postopek, kako se ugotovitve razvrščajo, popravljajo ali formalno
opuščajo z zabeleženo utemeljitvijo, ker je prav ta dokumentacija pogosto tisto,
kar zunanji revizor želi videti.

## Primeri

**Veliko podjetje.** Nadzorna plošča statične analize programskega podjetja je po
več letih brez razvrščanja po resnosti nabrala več kot štirideset tisoč
nerešenih ugotovitev po kodni zbirki, tako veliko številko, da so inženirji
ploščo v veliki meri prenehali gledati. Popravljen pristop je ugotovitve
razvrstil po resnosti, ugotovil, da je res kritičnih manj kot dvesto, in vrata
CI postavil posebej na nove kritične in visoko resne ugotovitve, zaostanek nizke
resnosti pa pustil, da se z običajnim vzdrževanjem kode postopoma krči. V šestih
mesecih so kritične ugotovitve padle na enomestne številke in, pomembneje,
podatki ankete med inženirji so pokazali obnovljeno zaupanje v izhod orodja,
ker je zdaj kazal obvladljiv, res uporaben signal namesto preobremenjujočega,
prezrtega zaostanka.

**Javna uprava.** Politika varnosti dobavne verige programja obrambne agencije je
zahtevala statično analizo brez nerešenih ugotovitev pred vsako izdajo, politika,
ki je v praksi razvojne ekipe vodila v utišanje velikega števila ugotovitev,
tudi nekaterih pravih varnostnih težav, zgolj zato, da bi pod neizvedljivimi
vrati vse ali nič ujele roke izdaj. Popravljena politika je zahtevala nič novih
kritičnih ali visoko resnih ugotovitev v vsaki izdaji ob dokumentiranem,
spremljanem načrtu in časovnici sanacije starejšega zaostanka, ki ju četrtletno
pregleduje svet za varnostno upravljanje. Ta praktični, fazni pristop je hkrati
obnovil pravi varnostni nadzor nad novo kodo in v osemnajstih mesecih dosegel
resničen, merljiv napredek proti starejšemu zaostanku, za razliko od
neizvedljive prejšnje politike, ki je večinoma rodila utišanje namesto pravih
popravkov.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos dobro upravljane statične analize je ujetje pravih napak in varnostnih
ranljivosti pred produkcijo za veliko nižjo ceno, kot bi jo enakovreden trud
človeškega pregleda zahteval za isto pokritost. Zgornji primer obrambne agencije
kaže strošek napake: neizvedljiva politika vse ali nič je v resnici zmanjšala
pravi varnostni nadzor, ker je spodbudila utišanje, nasprotno od svojega namena.

Skupni stroški lastništva zajemajo orodje samo, za pogoste jezikovne ekosisteme
pogosto brezplačno ali poceni, ter tekočo disciplino razvrščanja po resnosti,
upravljanja lažnih pozitivov in načrtovanja sanacije starejšega zaostanka. Ta
tekoča disciplina, bolj kot orodje samo, določa, ali program statične analize
daje pravo, zaupanja vredno vrednost ali propade v prezrt šum.

## Protivzorci in pasti

- **Obravnavanje surovega števila ugotovitev kot metrike:** zlije trivialne in
  hude težave in ga je lahko izigrati z utišanjem.
- **Zahteva po odpravi celotnega zgodovinskega zaostanka pred vsakim novim
  delom:** navadno nepraktična in vodi v utišanje namesto pravih popravkov.
- **Prezrtje stopnje lažnih pozitivov:** neupravljan šum ekipe vodi v popolno
  izklapljanje izhoda orodja, tudi pravih ugotovitev.
- **Tiho, nedokumentirano utišanje upravičenih ugotovitev:** razje signal orodja
  in ne pusti revizijske sledi za namene skladnosti.
- **Obravnavanje ugotovitve statične analize kot samodejne sodbe brez
  človeškega pregleda:** spregleda kontekst, ki ga orodje ne vidi.
- **Nikoli navzkrižno preverjanje ugotovitev s podatki o zapletenosti in vročih
  točkah:** spregleda močnejši signal za prednost, ki ga dajo skladni dokazi.

## Model zrelosti

- **Raven 1, Začetek:** Statična analiza ne teče ali se ugotovitve kopičijo
  neupravljane brez razvrščanja po resnosti ali spremljanja trenda.
- **Raven 2, Razvoj:** Nekaj statične analize teče v CI, razvrščanje po resnosti
  pa je nedosledno, stopnja lažnih pozitivov neupravljana.
- **Raven 3, Standardizacija:** Ugotovitve so obtežene po resnosti in vrata CI
  po vsej organizaciji ustavljajo nove kritične in visoko resne.
- **Raven 4, Upravljanje:** Stopnja lažnih pozitivov se dejavno uglašuje,
  starejši zaostanek ima dokumentiran, odmerjen načrt sanacije, opustitve pa so
  vidne in dokumentirane.
- **Raven 5, Orkestracija:** Ugotovitve statične analize, podatki o
  zapletenosti in vroče točke se redno navzkrižno preverjajo za prednosti
  naložb, organizacija pa lahko pokaže konkretna, merljiva izboljšanja napak ali
  varnosti, izsledena v program.

## Ideje za razpravo

1. Kakšen je naš trenutni po resnosti obtežen trend in ali se izboljšuje ali slabša?
2. Kako velik je naš starejši zaostanek ugotovitev in imamo nameren načrt za njegovo zmanjšanje?
3. Kakšna je naša ocenjena stopnja lažnih pozitivov za najbolj šumno kategorijo?
4. Ali inženirji v ekipi izhodu statične analize trenutno zaupajo ali ga prezirajo?
5. Kje se ugotovitve statične analize v naši zbirki stekajo s podatki o zapletenosti ali vročih točkah?

## Ključne ugotovitve

- Spremljajte **po resnosti obtežen trend**, ne surovega števila, ki zlije
  trivialne in hude težave.
- Vrata CI postavite na **novo vnesene ugotovitve**, ne na ves zgodovinski
  zaostanek, da preprečite nazadovanje brez nepraktične zahteve po popravku
  vsega naenkrat.
- Dejavno upravljajte **stopnjo lažnih pozitivov**; neupravljan šum uniči
  zaupanje v orodje in vodi v množično prezrtje ugotovitev.
- Ugotovitve obravnavajte kot **poziv k človeškemu pregledu** z vidnimi,
  dokumentiranimi opustitvami, ne kot samodejno sodbo ali tiho utišanje.
- Statično analizo navzkrižno preverite s podatki o **zapletenosti in vročih
  točkah** (temi 4.1 in 4.3) za skladne, močnejše dokaze za prednost.

## Viri in nadaljnje branje

- *Static Program Analysis*, by Anders Møller and Michael I. Schwartzbach
  (teoretične in praktične podlage tehnik statične analize).
- Napotki OWASP o statičnem testiranju varnosti aplikacij (SAST), del širših
  virov fundacije OWASP o praksah varnega razvoja programja.
- *Refactoring: Improving the Design of Existing Code*, by Martin Fowler
  (katalog smradov kode, na katerega se opira veliko orodij za statično
  analizo).
- *Working Effectively with Legacy Code*, by Michael Feathers (upravljanje
  starejšega zaostanka težav s kakovostjo v uveljavljeni kodni zbirki).
