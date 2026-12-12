# 7.2 Merjenje razvoja programja ob pomoči UI

## Pregled in motivacija

Tema 7.1 je vzpostavila, zakaj več obstoječih metrik ob razvoju s pomočjo UI ne
meri več zanesljivo, kar je merilo. Ta tema govori o tem, kaj meriti namesto
tega: kako z resničnimi dokazi namesto z vtisom ali trženjem ponudnikov
ugotoviti, ali programerska pomoč UI organizaciji res pomaga in koliko. To je res
pomembno vprašanje z resničnimi proračunskimi posledicami, licence za orodja UI
so pravi, tekoči strošek, disciplina ekonomike na enoto iz teme 5.4 velja
neposredno, organizacija, ki nanj ne more odgovoriti z dokazi, pa bodisi
preplačuje orodje, ki ne pomaga, bodisi premalo vlaga v orodje, ki res pomaga.

Pristop te teme se neposredno opira na načelo izidov pred izložki iz teme 1.3,
zdaj posebej uporabljeno pri vrednotenju orodij UI. Naiven, najpogostejši pristop
meri razvoj ob pomoči UI z obsegom izložka, ustvarjenimi vrsticami, sprejetimi
predlogi, prihranjenim časom na nalogo po samoporočanju razvijalcev, natanko
metrikami, za katere je tema 7.1 svarila, da so temu premiku najbolj
izpostavljene. Strožji pristop, ki ga ta tema priporoča, meri izide: ali je pomoč
UI res skrajšala cycle time brez poslabšanja kakovosti, ali je zmanjšala čas za
res malovredno, ponavljajoče se delo in sprostila zmogljivost za vrednejše delo
in ali je merljivo vplivala na poslovne in produktne izide iz dela 5.

Za velike ekipe pravilno merjenje določa, ali se odločitve o naložbah v orodja UI
sprejemajo na dokazih ali na trditvah ponudnikov in organizacijskem zagonu.
Velika podjetja pri pogajanjih o obsežnih pogodbah za orodja UI potrebujejo prave
dokaze vrednosti za utemeljitev izdatka in pošteno primerjavo tekmujočih orodij;
javne organizacije, pogosto pod posebnim nadzorom tehnološke porabe, potrebujejo
strogo, obranljivo metodologijo vrednotenja, preden javna sredstva zavežejo
obsežnemu sprejetju orodij UI.

## Ključna načela

- **Pomoč UI merite po izidu, ne po obsegu izložka ali statistiki rabe, ki jo
  poroča ponudnik.** Disciplina teme 1.3 tu velja v polni meri.
- **Kjer je izvedljivo, uporabite pravo [primerjalno
  skupino](https://en.wikipedia.org/wiki/Treatment_and_control_groups),** ne le primerjave prej in potem, ki jo lahko zmede rastoča
  panožna osnova.
- **Samoporočani prihranki časa so sami šibek signal.** Parite jih z objektivnimi
  podatki o cycle time in kakovosti.
- **Merite celotni strošek, vključno s časom pregleda in popravljanja,** ne le
  hitrosti ustvarjanja.
- **Različne naloge in različni inženirji lahko od pomoči UI prejmejo zelo
  različno vrednost.** Izogibajte se enotni mešani številki za vso organizacijo,
  ki te razlike skriva.

## Priporočila

### Zgradite pravo primerjavo, ne le posnetka prej in potem

Kjer je izvedljivo, v istem obdobju primerjajte izide skupine s pomočjo UI in
primerljive skupine brez nje, namesto da primerjate le lastne številke
organizacije prej in potem, ki učinka pomoči UI ne ločijo od drugih sočasnih
sprememb (opozorilo o motečih dejavnikih iz teme 1.6 velja neposredno). Kjer je
prava primerjalna skupina nepraktična, primerjajte vsaj z daljšo zgodovinsko
osnovo (kontrolnim diagramom po temi 1.6) namesto z enim posnetkom prej in potem,
ranljivim za regresijo k povprečju ali nepovezane sočasne spremembe.

### Cycle time in kakovost merite skupaj, nikoli le trditve o hitrosti pomoči UI

Neposredno uporabite disciplino tem 2.6 in 2.10: spremljajte, ali delo ob pomoči
UI hitreje potuje skozi faze cycle time in hkrati, ali se stopnja neuspešnih
sprememb ali stopnja ubežnih napak (tema 5.1) tega dela premika v napačno smer.
Pravi dobiček produktivnosti kaže krajši cycle time ob stabilni ali boljši
kakovosti; lažni dobiček kaže krajši cycle time ob slabšajoči se kakovosti,
natanko menjava, pred katero je svarila tema 7.1, tu odkrita z isto disciplino
parnih metrik, ki jo knjiga uporablja ves čas.

### V celotno obračunavanje stroškov vključite čas pregleda in popravljanja

Koda, ustvarjena z UI, ki nastane hitreje, a se počasneje pregleduje ali po
prvotnem ustvarjanju potrebuje več popravkov in predelav, lahko po merjenju
celotnega cevovoda ne kaže neto izboljšanja cycle time, čeprav je posameznemu
inženirju korak ustvarjanja deloval dramatično hitrejši. Merite celotno verigo
cycle time (tema 2.6), ne le faze kodiranja, da to pošteno zajamete, namesto da
pomoči UI pripišete zasluge po občutenem, a nepopolnem občutku hitrosti.

### Samoporočane prihranke časa obravnavajte kot izhodiščno hipotezo, ne sklep

Samoporočanje razvijalca »to mi je prihranilo uro« je koristno kot začetni signal
in kakovostni kontekst (tu velja tudi združeni količinsko-kakovostni pristop iz
teme 5.3), a je podvrženo istim pristranskostim spomina in zaželenosti, o katerih
tema 1.5 svari pri vseh samoporočanih podatkih, in o strošku nadaljnjega pregleda
ali popravkov ne pove nič. S samoporočanjem tvorite hipoteze, kje pomoč UI pomaga
najbolj, nato pa te hipoteze potrdite z objektivnimi podatki o cycle time in
kakovosti, preden potegnete trden sklep.

### Merjenje razčlenite po vrsti naloge in se izogibajte enotni mešani številki

Programerska pomoč UI verjetno daje zelo različno vrednost pri ponavljajočih se,
dobro razumljenih nalogah in pri res novem, zapletenem reševanju težav. Merite in
poročajte po kategorijah nalog namesto ene mešane povprečne številke za vso
organizacijo, ki lahko skrije, da pomoč v eni kategoriji daje veliko vrednost, v
drugi pa malo ali celo negativno, podatek, ki bi ga mešana številka povsem
zameglila.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Le samoporočani prihranki časa | Hitro, lahko zbrati | Šibek signal; podvržen pristranskosti; prezre strošek pregleda |
| Le primerjava prej in potem | Preprosta priprava | Zmedena s katerokoli sočasno spremembo ali panožnim trendom |
| Prava primerjalna skupina | Najmočnejši, najobranljivejši dokaz | Težje urediti; pri popolnem uvajanju morda neizvedljivo |
| Merjenje izidov po kategorijah nalog | Razkrije, kje se vrednost res zgošča | Zahteva podrobnejše spremljanje in razvrščanje |

Osrednja napetost je **strogost merjenja proti praktični izvedljivosti**. Prava,
nadzorovana primerjalna skupina je najmočnejši dokaz, a je pogosto nepraktična,
ko je orodje že uvedeno po vsej organizaciji brez zadržane nadzorne skupine;
samoporočani vtisi so hitri in lahki, a sami šibki. Napetost razrešite z
najmočnejšo primerjalno zasnovo, ki jo dejansko uvajanje dopušča, pravo nadzorno
skupino v zgodnji pilotni fazi, če je mogoče, sicer kontrolnim diagramom
zgodovinske osnove, samoporočanje pa obravnavajte kot orodje za tvorjenje
hipotez, ne zadnjo besedo, ne glede na to, katero zasnovo uporabite.

## Vprašanja za razpravo z ekipo

1. **Smo za vrednotenje sprejetja orodij UI imeli ali bi še lahko sestavili pravo
   primerjalno skupino ali se povsem zanašamo na primerjavo prej in potem?** Če
   prava primerjalna skupina ni bila nikoli vzpostavljena, se pogovorite, ali bi
   kontrolni diagram zgodovinske osnove še lahko dal razumno strog nadomestek.

2. **Smo pri delu ob pomoči UI cycle time in kakovost merili skupaj ali imamo le
   trditev o hitrosti brez ustreznega preverjanja kakovosti?** Potegnite
   obstoječe podatke in preverite ta par; če ne obstaja, je ta vrzel popravek z
   najvišjo prednostjo te teme.

3. **Ali merjenje cycle time za delo ob pomoči UI vključuje čas pregleda in
   popravkov ali le začetni korak ustvarjanja?** Trditev o hitrosti le po času
   ustvarjanja brez stroška nadaljnjega pregleda tvega past nepopolnega
   obračuna, pred katero tema neposredno svari.

4. **Katere samoporočane trditve o prihranku časa smo zbrali in ali smo katero
   potrdili z objektivnimi podatki?** Izberite konkretno, pogosto ponovljeno
   trditev in preverite, ali jo objektivni podatki res podpirajo.

5. **Ali trenutno merjenje zliva vse vrste nalog v eno številko ali vemo, katere
   kategorije dela vidijo največjo vrednost pomoči UI?** Če je zlito, se
   pogovorite, kaj bi razčlenitev po kategorijah razkrila, česar trenutna
   številka ne.

6. **Če bi morali danes skeptičnemu finančnemu deležniku z dokazi namesto z
   vtisom braniti naložbo v orodja UI, kaj bi lahko dejansko pokazali?** Ta
   konkretni preizkus razkrije vrzel med tem, kar organizacija verjame o vrednosti
   pomoči UI, in tem, kar lahko z dokazi res prikaže.

## Pogled po sektorjih

**Startup.** Formalna študija s primerjalno skupino je v majhnem obsegu navadno
nepraktična, a že preprost, pošten pogled na cycle time in stopnjo napak prej in
potem, namesto zanašanja zgolj na občutek, koliko hitreje delo gre, da bistveno
zanesljivejši signal kot sam vtis.

**Malo podjetje.** Trud z merjenjem najprej usmerite na najvrednejšo,
najpogosteje ponavljajočo se kategorijo nalog, kjer je vrednost pomoči UI
najverjetneje jasna in merljiva, namesto poskusa celovitega vrednotenja vsakega
dela, ki ga opravlja majhna ekipa.

**Veliko podjetje.** Prava, nadzorovana primerjava v zgodnji pilotni fazi pred
popolnim uvajanjem po organizaciji je tu pogosto dosegljiva in se splača
namerno urediti, ker daje veliko obranljivejše dokaze za obsežno naložbeno
odločitev, ki uspešnemu pilotu navadno sledi.

**Javna uprava.** Odločitve o javni tehnološki porabi, vključno z naročanjem
orodij UI, pogosto čaka poseben nadzor in morda zahtevajo formalno utemeljitev
stroškov in koristi (tema 5.5). Disciplino merjenja iz te teme vgradite v vsako
pilotno fazo od začetka, ker strogo, dokumentirano vrednotenje bistveno okrepi
končno utemeljitev financiranja ali naročila.

## Primeri

**Veliko podjetje.** Programsko podjetje je programerskega pomočnika UI kot
namerni pilot uvedlo v polovico inženirskih ekip, drugo polovico pa eno
četrtletje pred polnim uvajanjem zadržalo kot primerjalno skupino. Pilotna
skupina je pokazala pravo, statistično pomembno izboljšanje cycle time pri dobro
opredeljenih, ponavljajočih se nalogah, pri zapletenem, novem arhitekturnem delu
pa nobenega merljivega izboljšanja in rahlo povišano število iteracij pregleda
(tema 2.9). Ta po nalogah razčlenjena ugotovitev, vidna le zaradi prave
primerjalne zasnove in razčlenitve po kategorijah, je podjetje vodila k temu, da
sporočila in usposabljanje ob uvajanju pomoči UI ciljano usmeri na kategorije, kjer
je dokazano pomagala, namesto predstavljanja kot enakomernega pospeška
produktivnosti pri vsem delu.

**Javna uprava.** Zvezna agencija, ki je programersko pomoč UI preizkušala pri
delu ekip programa posodobitve, se je sprva opirala na samoporočane ankete o
prihranku časa, ki so kazale navdušene, enotno pozitivne odgovore. Nadaljnja
objektivna analiza, ki je primerjala cycle time in stopnjo ubežnih napak med
pilotnimi ekipami in primerljivo kohorto brez pilota na podobnih komponentah, je
ugotovila, da je objektivno izboljšanje cycle time resnično, a opazno manjše, kot
so nakazovale samoporočane ocene, in prepoznala skromno, a resnično povečanje
časa pregleda, ki je izničevalo del dobička hitrosti ustvarjanja, ugotovitev, ki
jo sami podatki samoporočanja povsem spregledajo. Ta točnejša, na dokazih
utemeljena slika je neposredno informirala skromnejšo in obranljivejšo poslovno
utemeljitev nadaljnjega, razširjenega naročanja orodja.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos strogega merjenja razvoja ob pomoči UI so samozavestne, na dokazih
utemeljene naložbene odločitve: organizacija, ki natančno ve, kje pomoč UI res
pomaga, lahko vlaga v njeno širjenje tam in se izogne preplačevanju licenc v
kategorijah nalog, kjer daje malo vrednosti, natanko uvid razčlenitve po nalogah,
ki ga kaže zgornji primer programskega podjetja. To se neposredno navezuje na
ekonomiko na enoto iz teme 5.4 in disciplino ROI iz teme 5.5, ker strošek orodij
UI, pogosto licenciranih na sedež, potrebuje isto strogo obravnavo stroškov in
koristi, ki jo knjiga uporablja pri vsaki večji inženirski naložbi.

Skupni stroški lastništva so analitični trud za gradnjo pravih primerjav, merjenje
celotnega cycle time s pregledom in popravki in razčlenitev po vrstah nalog, kar
je več dela kot sprejemanje statistik rabe ponudnikov ali samoporočanih vtisov
po nominalni vrednosti. Ta trud neposredno upravičuje obseg stroškov licenc
orodij UI v veliki organizaciji in tveganje slabo utemeljene, drage zaveze po
vsej organizaciji na podlagi vtisa namesto podatkov.

## Protivzorci in pasti

- **Merjenje pomoči UI le po obsegu izložka ali statistiki rabe ponudnika:**
  neposredno ponovi osrednje opozorilo teme 7.1.
- **Popolno zanašanje na samoporočane prihranke časa:** šibek signal, ranljiv za
  pristranskost in slep za strošek nadaljnjega pregleda in popravkov.
- **Merjenje le koraka hitrosti ustvarjanja brez celotnega cycle time:** ustvari
  nepopoln, potencialno zavajajoč obračun dejanskega učinka na produktivnost.
- **Poročanje ene mešane številke za vso organizacijo:** skriva prave razlike v
  vrednosti po kategorijah nalog.
- **Brez primerjalne skupine ali zgodovinske osnove:** dejanskega učinka pomoči UI
  ni mogoče ločiti od druge sočasne spremembe.
- **Obravnavanje navdušenega rezultata samoporočane ankete kot zadostnega dokaza
  za obsežno naložbeno odločitev:** tvega natanko vrzel, ki jo je zvezna agencija
  v zgornjem primeru odkrila šele po gradnji strožje primerjave.

## Model zrelosti

- **Raven 1, Začetek:** Vrednost razvoja ob pomoči UI se presoja, če sploh, le s
  samoporočanimi vtisi in statistiko rabe ponudnika.
- **Raven 2, Razvoj:** Nekaj podatkov o cycle time ali kakovosti obstaja, a brez
  prave primerjalne skupine ali zgodovinske osnove in brez razčlenitve po
  nalogah.
- **Raven 3, Standardizacija:** Prava primerjalna zasnova (nadzorna skupina ali
  zgodovinska osnova) s parnim merjenjem cycle time in kakovosti se uporablja
  dosledno, razčlenjena po vrstah nalog.
- **Raven 4, Upravljanje:** Spremlja se celoten obračun cycle time, vključno s
  časom pregleda in popravkov; samoporočane trditve se sistematično potrjujejo z
  objektivnimi podatki.
- **Raven 5, Orkestracija:** Organizacija ima zrelo, na dokazih utemeljeno
  razumevanje, kje pomoč UI res pomaga, kar informira ciljno uvajanje, naložbe v
  usposabljanje in odločitve o naročilih z dokazljivim, obranljivim ROI.

## Ideje za razpravo

1. Katero pravo primerjavo, če sploh katero, imamo za trenutno sprejetje orodij UI?
2. Smo cycle time in kakovost merili skupaj ali le trditev o hitrosti?
3. Katero samoporočano trditev o pomoči UI bi morali potrditi z objektivnimi podatki?
4. Katera konkretna kategorija nalog kaže najmočnejši dokaz prave vrednosti pomoči UI pri nas?
5. Bi lahko naložbo v orodja UI trenutno z dokazi branili pred skeptičnim finančnim deležnikom?

## Ključne ugotovitve

- Razvoj ob pomoči UI merite po **izidih**, ne po obsegu izložka ali statistiki
  rabe ponudnika.
- Uporabite **pravo primerjalno skupino ali zgodovinsko osnovo**, ne le posnetka
  prej in potem, ranljivega za moteče dejavnike.
- **Cycle time in kakovost merite skupaj**, vključno s celotnim cevovodom, časom
  pregleda in popravkov, ne le hitrosti ustvarjanja.
- **Samoporočane prihranke časa obravnavajte kot hipotezo**, ne sklep, in jih
  potrdite z objektivnimi podatki.
- **Razčlenite po vrsti naloge**; enotna mešana številka skriva, kje se vrednost
  res zgošča in kje ne.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (disciplina merjenja izidov, ki jo ta tema uporablja
  pri vrednotenju orodij UI).
- Raziskave GitHuba o programiranju v paru z UI in produktivnosti razvijalcev
  (obsežne empirične raziskave o izidih razvoja ob pomoči UI).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021) (večrazsežna disciplina merjenja, ki jo ta
  tema uporablja za novo kategorijo orodij).
- *How to Measure Anything*, by Douglas W. Hubbard (gradnja obranljivih
  primerjav in količinsko vrednotenje ob pravi negotovosti).
