# 6.3 Metrike dežurstva, zmogljivosti in operativne obremenitve

## Pregled in motivacija

Zanesljivost, ki jo je uvedla tema 6.1, in odziv na incidente, ki ga je merila
tema 6.2, sta oba odvisna od človeškega sistema, ki ga ta tema meri neposredno:
dežurne rotacije, inženirjev, ki nosijo pozivnik in se odzovejo, ko se kaj
pokvari, ter zmogljivosti infrastrukture, ki določa, koliko obremenitve sistem
prenese, preden se sploh začne lomiti. Organizacija ima lahko odlične SLO, dobro
zasnovane proračune napak in res neobtoževalno kulturo incidentov ter še vedno
izgori dežurne inženirje z nevzdržnim bremenom, ki sčasoma poslabša prav
zanesljivost, ki so jo te prakse gradile za zaščito.

Ta tema operativno breme obravnava kot samostojno družino metrik, neposredno
povezano z merjenjem dobrega počutja in [izgorelosti](https://en.wikipedia.org/wiki/Occupational_burnout) iz teme 3.2, a
posebej za posebni, akutni stres nošenja pozivnika: prekinjen spanec,
psihološko ceno dežurstva, tudi ko se nič ne zgodi, in skupni davek pogostega,
slabo razporejenega bremena incidentov. Organizacija, ki natančno meri
zanesljivost svojih sistemov, nikoli pa vzdržnosti ljudi, ki jo ohranjajo, meri
le polovico slike in neizmerjena polovica se sčasoma navadno pokaže kot odhodi,
slabši odziv na incidente zaradi izčrpanih odzivnikov ali oboje.

Za velike ekipe metrike dežurstva in zmogljivosti razkrijejo težave
uravnoteženja bremena, ki zrcalijo skrbi glede koncentracije znanja iz teme 3.5:
majhno število inženirjev vsrka nesorazmeren delež pozivov, pogosto najbolj
izkušenih prav zato, ker incidente odpravijo najhitreje, kar hkrati ustvarja
tveganje izgorelosti in faktorja avtobusa. Velika podjetja in javne
organizacije z neprekinjenimi kritičnimi storitvami so na metrike te teme vezane
za vzdržno zasedbo dežurnih rotacij, namesto da bi pravo ceno odkrile šele z
odhodi.

## Ključna načela

- **Dežurno breme je merljiv, obvladljiv vir,** ne neizogibno, neomejeno breme, ki
  ga inženirji preprosto morajo vsrkati.
- **Pogostost in razporeditev pozivov sta obe pomembni.** Povprečje ekipe lahko
  skrije hudo zgoščenost na majhnem številu posameznikov.
- **Prekinitev med dežurstvom ima ceno, tudi ko incidenta ni,** psihološko težo
  dosegljivosti in odgovornosti.
- **Načrtovanje zmogljivosti in dežurno breme sta povezana.** Premalo zagotovljena
  infrastruktura ustvari več pozivov in neposredno poveča breme.
- **Vzdržen dežurni sistem varuje zanesljivost samo,** ker izčrpani odzivniki
  med incidenti odločajo počasneje in z več napakami.

## Priporočila

### Spremljajte pogostost in razporeditev pozivov, ne le povprečja ekipe

Merite, koliko pozivov prejme vsak posamezni dežurni inženir, ne le povprečja
ekipe, ki lahko skrije hudo zgoščenost. Podobno kot pri faktorju avtobusa iz teme
3.5 in obremenitvi pregledovalcev iz teme 2.9 se dežurno breme pogosto zgosti na
majhnem številu izkušenih ljudi, ki incidente odpravijo najhitreje, natanko
vzorec, ki ustvarja tako tveganje izgorelosti kot nevarno posamezno točko
odpovedi. Ko se ta zgoščenost pojavi, rotacije namenoma uravnotežite.

### Merite psihološko ceno dežurstva, ne le časa aktivnih incidentov

Dežurstvo ima resnično ceno tudi med izmeno brez enega samega poziva: slabši
spanec ob pričakovanju možne prekinitve, omejene osebne dejavnosti in stalni
tihi stres odgovornosti. Kjer je izvedljivo, to zajemite z anketnimi podatki
(tema 3.7) posebej o izkušnji dežurstva, ločeno od splošnega zadovoljstva, ker
ekipa lahko sporoči razumno splošno zadovoljstvo, medtem ko dežurstvo posebej
tiho razjeda dobro počutje.

### Postavite izrecne meje vzdržne pogostosti dežurstva

Določite največjo razumno pogostost, kako pogosto naj bo katerikoli posameznik
dežuren, običajno največ en teden od štirih ali petih, in dejansko pogostost
rotacije spremljajte proti tej meji. Rotacija z nazivno dovolj ljudmi, ki se
zaradi vrzeli v znanju ali razpoložljivosti dejansko opira na dva ali tri, meje
v resnici ne dosega, ne glede na to, kar kaže nazivni urnik.

### Načrtovanje zmogljivosti neposredno povežite z dežurnim bremenom

Premalo zagotovljena infrastruktura, premalo rezerve za konice prometa,
neustrezna nastavitev samodejnega prilagajanja obsega, po definiciji ustvarja več
pozivov in neposredno povečuje dežurno breme. Spremljajte izkoriščenost
zmogljivosti infrastrukture in jo povežite s pogostostjo pozivov: storitev, ki
redno teče blizu zgornje meje zmogljivosti in ustvarja nesorazmeren delež
pozivov, je neposreden, ovrednoten argument za naložbo v zmogljivost, ne le
nejasna operativna pritožba.

### Metrike dežurstva uporabljajte za odločitve o kadrih in zaposlovanju, ne za ocenjevanje posameznikov

Podatke o dežurnem bremenu združite na ravni ekipe za utemeljitev dodatnih
zaposlitev, boljših orodij za manj lažnih pozivov ali arhitekturne naložbe za
manj pravih incidentov. Po doslednem napotku te knjige za vsako metriko, ki se
neposredno dotika posameznikov (temi 1.2 in 3.4), metrik odziva na pozive
posameznikov nikoli ne uporabljajte za ocenjevanje uspešnosti konkretnega
inženirja; cilj je vzdržna zasedba in zasnova sistema, ne posamezna točkovnica.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez formalnega spremljanja dežurnega bremena | Brez režije | Izgorelost in zgoščenost faktorja avtobusa ostaneta nevidni, dokler se ne pokažeta kot odhodi |
| Samo povprečje ekipe po pogostosti pozivov | Preprosto za izračun | Skriva hudo zgoščenost pri posameznikih |
| Spremljanje razporeditve pozivov po posameznikih | Neposredno razkrije zgoščenost in tveganje izgorelosti | Zahteva skrb, da se uporablja le združeno, nikoli za ocenjevanje posameznikov |
| Naložba v zmogljivost za manj pozivov pri viru | Odpravlja temeljni vzrok, vzdržno zmanjša breme | Zahteva vnaprejšnjo naložbo v infrastrukturo |

Osrednja napetost je **sprejemanje proti naložbi**. Veliko pozivov je lahko
obravnavati kot preprosto neizogibno ceno zanesljive storitve in dežurne
inženirje prositi, naj jo vsrkajo, a to sprejemanje organizacijo sčasoma stane z
odhodi in slabšim odzivom izčrpanih odzivnikov. Napetost razrešite tako, da
povišano dežurno breme obravnavate kot signal, ki kliče po pravi naložbi,
izboljšanje zmogljivosti, boljše opozarjanje za manj lažnih pozivov, širša
zasedba rotacije, ne kot neizogibno breme za neomejeno prenašanje.

## Vprašanja za razpravo z ekipo

1. **Kakšna je dejanska razporeditev pozivov po posameznikih v rotaciji, ne le
   povprečje ekipe?** Potegnite prave podatke po posameznikih; razumno videti
   povprečje ekipe lahko skrije enega ali dva, ki vsrkata dramatično
   nesorazmeren delež.

2. **Smo kdaj psihološko ceno dežurstva merili ločeno od splošnega
   zadovoljstva?** Če ne, se pogovorite, ali bi namensko, kratko anketno
   vprašanje posebej o izkušnji dežurstva razkrilo kaj, česar splošna anketa o
   zadovoljstvu (tema 3.2) trenutno ne vidi.

3. **Ali nazivni urnik dežurne rotacije odraža resničnost ali se zaradi vrzeli v
   znanju ali razpoložljivosti dejansko opira le na dva ali tri?** Bodite pošteni;
   urnik z osmimi imeni, ki se dejansko opira na dva, ne dosega nobene razumne
   meje vzdržnosti.

4. **Katera storitev ustvarja nesorazmeren delež pozivov glede na rezervo
   zmogljivosti in ali bi dodatna naložba v infrastrukturo to breme neposredno
   zmanjšala?** Pogostost pozivov izrecno navzkrižno preverite s podatki o
   izkoriščenosti zmogljivosti, da utemeljitev zgradite s pravimi dokazi.

5. **So se podatki o dežurnem bremenu kdaj, četudi neformalno, uporabili za
   ocenjevanje uspešnosti posameznika namesto za informiranje kadrovskih in
   arhitekturnih odločitev?** To tvega isto past ocenjevanja posameznikov, pred
   katero tema 3.4 svari za podatke o dejavnosti, tu uporabljeno na operativnem
   bremenu.

6. **Koliko bi nas stalo izgubiti najbolj klicanega dežurnega inženirja zaradi
   izgorelosti ali odhoda in kako se to primerja s stroškom uravnoteženja
   rotacije ali naložbe v popravke temeljnih vzrokov zdaj?** Ta konkretna
   primerjava pogosto močneje utemelji proaktivno naložbo kot sam abstraktni
   poziv k vzdržnosti.

## Pogled po sektorjih

**Startup.** Dežurstvo je po sili razmer pogosto neformalno in zgoščeno pri
ustanoviteljih ali majhni zgodnji inženirski ekipi. Tveganje je normalizacija
nevzdržnega tempa zgodaj, preden se sploh kdo namenoma loti zasnove rotacije,
kar je veliko težje razveljaviti, ko postane privzeto pričakovanje novih
zaposlenih.

**Malo podjetje.** Preprost, izrecen urnik rotacije z jasno mejo vzdržnosti
(na primer največ en teden od štirih) je dosegljiv tudi brez namenskih orodij za
dežurstvo. Glavna disciplina je preprosto narediti rotacijo in njeno pravičnost
vidno in izrecno namesto neformalne, neizrečene ureditve.

**Veliko podjetje.** Zgoščenost razporeditve pozivov in z njo tveganja
izgorelosti in faktorja avtobusa se tu slabo obnašata z obsegom, ker več storitev
in zapletenosti navadno pomeni več možnih pozivov, zgoščenost strokovnosti pa
težavo še poslabša. Vlagajte v spremljanje bremena po posameznikih (uporabljeno le
združeno za kadrovske odločitve), v zmogljivost za manj pozivov pri viru in v
namerno uravnoteženje rotacij.

**Javna uprava.** Kritična javna infrastruktura pogosto zahteva neprekinjeno
dežurno pokritost s pravimi posledicami ob zamujenem odzivu, kar povečuje tako
pomen vzdržne zasedbe kot težavnost, da jo dosežete ob tipičnih kadrovskih
omejitvah javnega sektorja. S podatki o dežurnem bremenu izrecno in neposredno
utemeljujte kadrovske prošnje in vzdržno dežurno zmogljivost predstavite kot
neposredno, ovrednoteno zahtevo zanesljivosti namesto diskrecijske kadrovske
preference.

## Primeri

**Veliko podjetje.** Podjetje za oblačno infrastrukturo je, ko je prvič
potegnilo podatke o pozivih po posameznikih, ugotovilo, da sta dva starejša
inženirja iz petnajstčlanske dežurne rotacije v preteklem letu osebno obravnavala
več kot 60 % vseh pozivov, ker sta najhitreje odpravljala zapletene incidente in
ker so se drugi člani rotacije naučili neformalno prepuščati njima namesto
samega poskusa odprave. Oba inženirja sta v anketi podjetja o dobrem počutju
(tema 3.2) sporočala pomembne simptome izgorelosti, ne da bi vodstvo ta signal
prej povezalo s konkretnimi, ovrednotenimi podatki o zgoščenosti dežurstva.
Namerni napor uravnoteženja, vključno s ciljnim usposabljanjem za samozavest
odprave po širši rotaciji in formalno omejitvijo zaporednih pozivov, ki jih lahko
prejme posameznik, je v šestih mesecih znižal delež obeh na manj kot 25 % z
ustreznim izboljšanjem sporočenega dobrega počutja.

**Javna uprava.** Dežurna inženirska ekipa regionalnega vodovodnega podjetja je
delovala z nazivno štiričlansko rotacijo za nadzor kritične infrastrukture,
podatki o izkoriščenosti zmogljivosti pa so pokazali, da ena sama starajoča se
črpalna postaja, ki teče dosledno blizu operativne zgornje meje, ustvarja skoraj
polovico vseh pozivov v vsej rotaciji. Nadgradnja zmogljivosti te postaje,
financirana neposredno z razmerjem med pogostostjo pozivov in zmogljivostjo kot
konkretnim podpornim dokazom v proračunski prošnji, je v naslednjem letu skupno
količino pozivov po organizaciji zmanjšala za približno 40 % in pokazala, da je
bilo dežurno breme v veliki meri preoblečena težava zmogljivosti, ne le kadrov ali
postopka.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos namernega upravljanja dežurnega bremena in zmogljivosti so preprečeni
odhodi in preprečeno poslabšanje zanesljivosti zaradi izčrpanih odzivnikov, ki
odločajo počasneje in z več napakami. Zgornji primer oblačne infrastrukture
neposredno kaže kopičeče se tveganje: neupravljana zgoščenost je hkrati ustvarila
izpostavljenost izgorelosti in faktorju avtobusa, ki ju je preprost, na podatkih
utemeljen napor uravnoteženja razrešil po skromnem strošku v primerjavi s
tveganjem izgube enega od starejših inženirjev.

Skupni stroški lastništva zajemajo instrumentacijo za spremljanje razporeditve
pozivov po posameznikih (uporabljeno skrbno, le združeno) in, kjer je nakazano,
pravo naložbo v zmogljivost za manj pozivov pri viru. Vodovodni primer kaže, da se
ta naložba lahko povrne neposredno in merljivo, ker je en dobro ciljan popravek
zmogljivosti bistveno zmanjšal operativno breme po vsej organizaciji.

## Protivzorci in pasti

- **Spremljanje le povprečnega števila pozivov ekipe:** skriva hudo zgoščenost
  pri posameznikih, ki poganja tako izgorelost kot tveganje faktorja avtobusa.
- **Obravnavanje nazivnega urnika rotacije kot slike resničnosti:** urnik, ki se
  dejansko opira na dva ali tri, ni vzdržen, naj navaja še toliko imen.
- **Uporaba podatkov o odzivu posameznikov na pozive za ocenjevanje
  uspešnosti:** ponovi past ocenjevanja posameznikov, pred katero knjiga svari,
  tu uporabljeno na operativnem bremenu.
- **Sprejemanje velike količine pozivov kot neizogibne cene zanesljivosti namesto
  preiskave zmogljivosti kot temeljnega vzroka:** spregleda pogosto razpoložljiv,
  neposreden popravek.
- **Nikoli povezovanje podatkov o dežurnem bremenu z anketnimi podatki o dobrem
  počutju:** zamudi priložnost, da prepoznate kopičeče se tveganje izgorelosti
  in ukrepate, preden se pokaže kot odhodi.
- **Prezrtje psihološke cene dežurstva brez enega samega poziva:** podcenjuje
  pravo breme rotacije.

## Model zrelosti

- **Raven 1, Začetek:** Dežurno breme se sploh ne spremlja ali le kot povprečje
  ekipe, ki skriva zgoščenost posameznikov.
- **Raven 2, Razvoj:** Nekaj podatkov o pozivih po posameznikih obstaja, a niso
  povezani z anketnimi podatki o dobrem počutju ali odločitvami o naložbah v
  zmogljivost.
- **Raven 3, Standardizacija:** Razporeditev pozivov po posameznikih in razmerje
  z izkoriščenostjo zmogljivosti se dosledno spremljata z izrecnimi mejami
  vzdržne pogostosti rotacije.
- **Raven 4, Upravljanje:** S podatki o dežurnem bremenu se dejavno poganjajo
  naložbe v zmogljivost in uravnoteženje rotacij ob izrecni povezavi s signali
  ankete o dobrem počutju.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretna, merljiva
  izboljšanja operativnega bremena in dobrega počutja zaradi ciljne naložbe v
  zmogljivost in prenove rotacij, vzdržna zasedba dežurstva pa je redni, dobro
  utemeljen vhod v načrtovanje kadrov in infrastrukture.

## Ideje za razpravo

1. Kako je trenutno videti dejanska razporeditev pozivov po posameznikih?
2. Ali nazivni urnik rotacije odraža, kdo v resnici odpravi večino incidentov?
3. Katera posamezna naložba v zmogljivost bi najbolj zmanjšala trenutno količino pozivov?
4. Smo kdaj podatke o dežurnem bremenu povezali s signali ankete o dobrem počutju?
5. Koliko bi nas stalo izgubiti najbolj klicanega inženirja zaradi izgorelosti?

## Ključne ugotovitve

- Dežurno breme je **merljiv, obvladljiv vir**; spremljajte razporeditev po
  posameznikih, ne le povprečja ekipe, ki lahko skrije hudo zgoščenost.
- Dežurstvo ima **psihološko ceno, tudi ko pozivov ni**; merite jo ločeno od
  splošnega zadovoljstva.
- **Načrtovanje zmogljivosti in dežurno breme sta neposredno povezana**; premalo
  zagotovljena infrastruktura ustvari več pozivov in več bremena.
- Podatke o dežurstvu uporabljajte za **kadrovske in zmogljivostne odločitve**,
  nikoli za ocenjevanje uspešnosti posameznika.
- Vzdržen dežurni sistem **varuje zanesljivost samo**, ker izčrpani odzivniki
  odločajo počasneje in z več napakami.

## Viri in nadaljnje branje

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (dežurna praksa in vzdržno operativno breme).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktični napotki
  za zasnovo dežurnih rotacij).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve
  Wellbeing*, by Christina Maslach and Michael P. Leiter (organizacijski vzroki
  in posegi pri izgorelosti, uporabni za stres dežurstva).
- *Seeking SRE: Conversations About Running Production Systems at Scale*,
  edited by David N. Blank-Edelman (praktični pogledi na vzdržno delovanje).
