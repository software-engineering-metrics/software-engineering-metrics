# 3.7 Ankete o iskustvu programera i DevEx metrike

## Pregled i motivacija

Ova tema zatvara 3. dio praktičnom mehanikom koja podatke samoprijave svake prethodne teme čini pouzdanima: kako dizajnirati anketu o iskustvu programera (DevEx) koja proizvodi istinski signal umjesto natjecanja u popularnosti i kako kombinirati podatke ankete s objektivnom instrumentacijom u skup metrika na koji organizacija zaista može djelovati. Svaka tema u ovom dijelu oslanja se na neki oblik samoprijave, zadovoljstvo i dobrobit (tema 3.2) najizravnije, ali učinak, komunikacija i tok također imaju koristi od dobro dizajnirane ankete, a loše dizajnirana anketa potkopava vrijednost svih njih odjednom.

**Iskustvo programera** (developer experience, DevEx) je šire, novije uokvirenje koje se pojavilo oko iste temeljne ideje koju je SPACE formalizirao: stvarno, svakodnevno iskustvo inženjera u obavljanju posla, trenje, alati, kognitivno opterećenje, povratne petlje, samo je po sebi mjerljiva, poboljšiva stvar, a ne samo meka kulturna briga. Istraživanje DevEx-a, ponajprije okvir koji su predložili Abi Noda, Margaret-Anne Storey, Nicole Forsgren i Michaela Greiler, organizira to iskustvo oko tri dimenzije: povratne petlje, kognitivno opterećenje i stanje toka, koje se blisko preslikavaju na dimenzije SPACE-a koje je ovaj dio već dubinski pokrio i proširuju ih.

Za velike timove razlika između ankete koja proizvodi pouzdan signal i one koja proizvodi šum ili, još gore, aktivno zavaravajuće podatke leži u potpunosti u detaljima dizajna koje ova tema pokriva: formulaciji pitanja, izboru skale odgovora, uzorkovanju i ritmu te načinu na koji se rezultati priopćavaju ispitanicima. Poduzeća i vladine organizacije koje provode ove ankete u velikom mjerilu, kroz tisuće inženjera, ne mogu si priuštiti pogrešku, jer manjkav instrument u tom mjerilu proizvodi samouvjereno pogrešne zaključke koji oblikuju stvarne odluke o resursima.

## Ključna načela

- **Kvaliteta dizajna ankete određuje pouzdanost podataka daleko više od duljine ili sofisticiranosti ankete.** Kratka, dobro dizajnirana anketa svaki put pobjeđuje dugu, loše dizajniranu.
- **Stopa odgovora je sama po sebi signal**, a ne samo metrika prikupljanja podataka; opadajuća stopa često ukazuje na erodirajuće povjerenje u proces.
- **Kombinirajte podatke ankete s objektivnom instrumentacijom** gdje god je moguće, slijedeći načelo instrumentacije iz teme 1.5; podatke ankete koristite specifično za ono što objektivni podaci ne mogu uhvatiti.
- **Zatvorite petlju s ispitanicima.** Anketa koja nikad vidljivo ne vodi ni do kakve promjene uči ljude da je prestanu shvaćati ozbiljno.
- **DevEx i SPACE su komplementarna uokvirenja iste temeljne brige**, a ne konkurentni okviri između kojih treba birati.

## Preporuke

### Dizajnirajte pitanja za jasnoću i izbjegavajte sugestivne ili dvostruke formulacije

Pišite pitanja ankete koja pitaju točno o jednoj stvari, jednostavnim jezikom, bez ugrađivanja pretpostavke u samo pitanje. "Koliko ste zadovoljni našim alatima i dokumentacijom?" je dvostruko pitanje koje spaja dva potencijalno vrlo različita odgovora u jedan zbunjujući. Podijelite ga na dva zasebna pitanja. Izbjegavajte sugestivne formulacije poput "koliko je naše nedavno ulaganje u alate poboljšalo vaše iskustvo?" koje pretpostavlja da se poboljšanje dogodilo umjesto da neutralno pita je li.

### Koristite dosljedne skale odgovora i pilotirajte nova pitanja prije široke primjene

Standardizirajte dosljednu skalu odgovora (petostupanjska ili sedmostupanjska [Likertova](https://en.wikipedia.org/wiki/Likert_scale) skala je uobičajena i dobro proučena) kroz svoj instrument ankete, da su odgovori usporedivi kroz pitanja i kroz vrijeme. Pilotirajte svako novo pitanje s malom skupinom prije uvođenja u cijeloj organizaciji, da uhvatite dvosmislenu formulaciju ili neočekivano tumačenje prije nego pokvari cijeli skup podataka.

### Tretirajte stopu odgovora kao dijagnostički signal samu po sebi

Pratite stopu odgovora kroz uzastopne cikluse i opadajuću stopu tretirajte kao znak upozorenja vrijedan izravnog istraživanja, slično signalu povjerenja o kojem se raspravlja u temi 3.2. Padajuća stopa odgovora često ukazuje na umor od anketa, erodirajuće povjerenje da rezultati vode do djelovanja ili rastuću sumnju da anonimnost nije istinski zaštićena, a svako od toga zaslužuje izravno istraživanje umjesto odbacivanja kao puka neugodnost prikupljanja podataka.

### Kombinirajte podatke ankete s objektivnom DevEx instrumentacijom

Uparite subjektivne odgovore ankete s objektivnim signalima gdje postoje: vrijeme izgradnje (build), vrijeme izvođenja skupa testova, vrijeme postavljanja lokalnog razvojnog okruženja te podaci o vremenu toka i prekidima iz teme 3.6. Odgovor ankete "naša je izgradnja prespora" postaje daleko djelotvorniji uparen sa stvarnim izmjerenim trendom vremena izgradnje, a kombinacija hvata slučajeve gdje se percepcija i objektivna stvarnost razilaze u bilo kojem smjeru, vrijedne samostalnog istraživanja.

### Zatvorite petlju: objavite rezultate i vidljivo naknadno djelovanje

Nakon svakog ciklusa ankete objavite iskren sažetak rezultata, uključujući rezultate koje bi vodstvo radije ne isticalo, i javno se obvežite na barem jednu konkretnu radnju poduzetu kao odgovor. Anketa koja ne proizvodi vidljivo naknadno djelovanje uči ispitanike da njihov iskren doprinos nije važan, što pogoršava i stopu odgovora i iskrenost odgovora u svakom sljedećem ciklusu. Ta disciplina zatvaranja petlje često je pojedinačno najveća odrednica ostaje li program DevEx anketa koristan kroz više godina ili polako propada u vježbu odmarkiravanja.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Duga, sveobuhvatna anketa | Bogati, detaljni podaci kroz mnoge teme | Niža stopa odgovora, veći umor, više prostora za loše dizajnirana pitanja |
| Kratka, fokusirana anketa | Viša stopa odgovora, lakše dobro dizajnirati | Manje pokrivenosti; može propustiti nastajući problem izvan odabranog fokusa |
| Samo podaci ankete | Izravno hvata subjektivno iskustvo | Ranjivo na pristranost i ne može se provjeriti prema objektivnoj stvarnosti |
| Anketa kombinirana s objektivnom instrumentacijom | Hvata razilaženje percepcije i stvarnosti, djelotvornije | Traži više truda integracije podataka |

Središnja napetost je **pokrivenost naspram kvalitete odgovora**. Dulja, sveobuhvatnija anketa pokriva više terena ali pogoršava stopu odgovora i povećava rizik da se provuku loše dizajnirana pitanja; kratka, fokusirana anketa dobiva odgovore bolje kvalitete ali riskira propuštanje nečeg važnog izvan svog opsega. Riješite napetost držanjem osnovne, ponavljajuće ankete kratkom i dobro pilotiranom, uz povremene, jasno označene dubinske ankete za specifične teme koje trebaju detaljnije istraživanje, umjesto pokušaja pokrivanja svega u svakom ciklusu.

## Pitanja za raspravu s timom

1. **Jesmo li ikad pilotirali novo pitanje ankete s malom skupinom prije široke primjene ili nova pitanja idu ravno u punu anketu?** Preskakanje koraka pilota čest je način na koji dvosmislena ili dvostruka pitanja pokvare cijeli skup podataka prije nego itko primijeti da je formulacija bila nejasna.

2. **Što je naša stopa odgovora radila tijekom zadnjih nekoliko ciklusa ankete i jesmo li istražili pad ako se dogodio?** Tretirajte taj trend kao stvaran signal vrijedan rasprave, a ne samo neugodnost prikupljanja podataka koju treba usput zabilježiti.

3. **Kombiniramo li podatke ankete s ikakvom objektivnom instrumentacijom ili subjektivna percepcija stoji potpuno sama u našem izvještavanju?** Prepoznajte barem jedno mjesto gdje bi uparivanje pitanja ankete s objektivnim podacima, vrijeme izgradnje, učestalost postavljanja, moglo rezultat učiniti djelotvornijim.

4. **Koju smo konkretnu radnju poduzeli kao izravan, vidljiv rezultat zadnjeg ciklusa ankete i jesmo li je priopćili ispitanicima?** Ako je iskren odgovor "ništa vidljivo", taj jaz vjerojatno već nagriza povjerenje u instrument, bez obzira je li se već pokazao u stopi odgovora.

5. **Jesu li neka od naših trenutnih pitanja ankete sugestivna ili dvostruka i bismo li primijetili da jesu?** Pregledajte svoja stvarna trenutna pitanja prema tom specifičnom testu kao grupnu vježbu.

6. **Kako se podaci naše DevEx ili SPACE ankete uspoređuju s objektivnim signalima kad se čini da se ne slažu i što nam to neslaganje govori?** Slučaj gdje se percepcija i objektivni podaci razilaze često je dijagnostički vrjedniji od slučaja gdje se slažu, jer je sam jaz informativan.

## Pogled po sektorima

**Startup.** Jednostavna, vrlo kratka anketa pulsa, ponekad samo jedno ili dva pitanja, provedena neformalno i često, obično je dovoljna na ovoj razini, a strogost formalnog dizajna instrumenta manje je važna kad osnivač još može izravno razgovarati s gotovo svima redovito.

**Malo poduzeće.** Besplatan ili jeftin alat za ankete s kratkim, prilagođenim skupom pitanja, proveden tromjesečno, hvata većinu vrijednosti ovdje bez potrebe za posvećenom stručnošću u dizajnu anketa. Prioritizirajte disciplinu zatvaranja petlje nad sofisticiranošću; čak i mali tim ima koristi od vidljivog djelovanja na ono što kratka anketa otkrije.

**Veliko poduzeće.** Kvaliteta dizajna ankete ovdje je iznimno važna u velikom mjerilu, jer manjkavo pitanje ili narušeno jamstvo anonimnosti kvari podatke kroz tisuće ispitanika odjednom, a rezultirajući samouvjereno pogrešni zaključci mogu pogrešno usmjeriti značajne odluke o resursima. Uložite u stvarnu stručnost za dizajn anketa ili se udružite s uspostavljenom platformom za mjerenje DevEx-a umjesto internog građenja ad hoc instrumenta.

**Vlada.** Stopa odgovora i povjerenje posebno su krhki u organizacijama gdje osoblje već može biti oprezno prema tome kako se podaci koriste interno. Prekomjerno uložite u transparentna jamstva anonimnosti i vidljivo naknadno djelovanje upravo da izgradite povjerenje koje čini iskrenu stopu odgovora ostvarivom u kontekstu gdje skepticizam prema uporabi podataka može već biti viši nego u tipičnom okruženju privatnog sektora.

## Primjeri

**Veliko poduzeće.** Prva DevEx anketa jedne softverske tvrtke sadržavala je pitanje koje je tražilo od inženjera da ocijene "zadovoljstvo alatima i procesom", dvostruko pitanje koje je spojilo dvije vrlo različite brige. Kad je kombinirana ocjena stigla osrednja, vodstvo nije moglo reći je li problem u alatima, procesu ili oboje, a početni napori otklanjanja ciljali su pogrešno područje dva kvartala. Razdvajanje pitanja u naknadnoj reviziji otkrilo je da je ocjena alata zapravo snažna a ocjena procesa slaba, preusmjeravajući ulaganje prema pojednostavljenju glomaznog procesa odobrenja izdanja, što je proizvelo mjerljivo poboljšanje zadovoljstva unutar jednog kvartala, za razliku od ranijeg napora usmjerenog na alate koji je pokazao malo učinka.

**Vlada.** Prva DevEx anketa jedne nacionalne digitalne agencije imala je stopu odgovora ispod 30%, a interni pregled je otkrio da osoblje široko vjeruje, kako se ispostavilo ispravno, da pojedini menadžeri mogu vidjeti tko je a tko nije odgovorio, iako su agregirani rezultati trebali biti anonimni. Agencija je prešla na istinski neovisnu platformu za ankete treće strane s provjerenom anonimnošću, izričito i opetovano priopćila promjenu i objavila jasan sažetak rezultata prethodnog ciklusa zajedno s tri konkretne radnje poduzete kao odgovor. Stopa odgovora porasla je na preko 70% unutar dva ciklusa, a vodstvo agencije je specifično pripisalo kombinaciji istinske anonimnosti i vidljivog naknadnog djelovanja zaslugu za oporavak povjerenja u instrument.

## Poslovni argument: motivi, ROI i TCO

Povrat dobro dizajniranog programa DevEx anketa su pouzdani, djelotvorni podaci o dimenziji, iskustvu programera, koja inače ostaje nevidljiva dok se ne pojavi kao fluktuacija ili usporavanje isporuke. Gornji primjer softverske tvrtke pokazuje trošak pogrešnog dizajna: dva kvartala pogrešno usmjerenog truda otklanjanja jer je jedno loše formulirano pitanje spojilo dvije različite brige.

Ukupni trošak vlasništva uključuje alate za ankete, disciplinu dizajna i pilotiranja koju ova tema preporučuje i stalnu predanost zatvaranju petlje vidljivim naknadnim djelovanjem svaki ciklus. Ta predanost, više od bilo kojeg troška alata, određuje ostaje li program ankete koristan godinama ili propada u vježbu odmarkiravanja koja kroz vrijeme proizvodi sve manje pouzdane podatke.

## Anti-obrasci i zamke

- **Dvostruka ili sugestivna pitanja:** spajaju različite brige ili pristrano usmjeravaju odgovore, a često prolaze neotkriveno bez pilotiranja.
- **Preskakanje koraka pilota za nova pitanja:** dopušta dvosmislenoj formulaciji da pokvari skup podataka punog opsega.
- **Ignoriranje opadajuće stope odgovora:** propušta važan signal povjerenja sam po sebi.
- **Nikad zatvaranje petlje vidljivim naknadnim djelovanjem:** uči ispitanike da iskren doprinos nije važan, pogoršavajući buduću kvalitetu podataka.
- **Tretiranje podataka ankete kao dovoljnih samih po sebi, bez objektivne potvrde:** propušta slučajeve gdje se percepcija i stvarnost razilaze u bilo kojem smjeru.
- **Slaba ili neprovjerljiva jamstva anonimnosti:** pojedinačno najbrži način za slom i stope odgovora i iskrenosti odgovora.

## Model zrelosti

- **Razina 1, Pokretanje:** Pitanja ankete su ad hoc i nepilotirana, stopa odgovora ne prati se kao signal, a rezultati rijetko vode do vidljivog djelovanja.
- **Razina 2, Razvoj:** Postoji neka disciplina dizajna ankete, ali je pilotiranje nedosljedno a petlja se ne zatvara pouzdano s ispitanicima.
- **Razina 3, Standardizacija:** Pitanja se pilotiraju prije uvođenja, stopa odgovora se prati i istražuje kad padne, a rezultati se dosljedno objavljuju uz barem jednu konkretnu naknadnu radnju.
- **Razina 4, Upravljanje:** Podaci ankete sustavno se kombiniraju s objektivnom instrumentacijom, a razilaženje među njima aktivno se istražuje kao dijagnostički signal.
- **Razina 5, Orkestracija:** Organizacija ima zreo, pouzdan, višegodišnji program anketa s dosljedno visokim stopama odgovora, dokazivo vidljivim djelovanjem iz svakog ciklusa i evidencijom hvatanja i ispravljanja loše dizajniranih pitanja prije nego pokvare podatke.

## Ideje za raspravu

1. Je li ijedno trenutno pitanje u našem instrumentu ikad zbunilo ili zavelo ispitanika?
2. Koja je bila zadnja konkretna radnja koju smo poduzeli kao izravan rezultat podataka ankete?
3. Kako bismo znali da je naše jamstvo anonimnosti narušeno, čak i slučajno?
4. Gdje se podaci naše ankete slažu ili ne slažu s objektivnom instrumentacijom i što nam to govori?
5. Što bi bilo potrebno da udvostručimo našu trenutnu stopu odgovora?

## Ključni zaključci

- **Kvaliteta dizajna** ankete, jasna pitanja jednog pojma bez pristranosti, važnija je od duljine ili sofisticiranosti.
- **Stopa odgovora je signal sama po sebi**; istražite pad umjesto tretiranja kao puke neugodnosti.
- **Kombinirajte podatke ankete s objektivnom instrumentacijom** da uhvatite razilaženje percepcije i stvarnosti.
- **Zatvorite petlju**: objavite rezultate i vidljivo naknadno djelovanje svaki ciklus, ili će povjerenje u instrument erodirati.
- **DevEx i SPACE su komplementarna**, a ne konkurentna, uokvirenja iste temeljne brige za iskustvo programera.

## Reference i dodatna literatura

- Noda, Abi, Margaret-Anne Storey, Nicole Forsgren i Michaela Greiler, "DevEx: What Actually Drives Productivity," *ACM Queue* (2023): okvir DevEx s povratnim petljama, kognitivnim opterećenjem i stanjem toka.
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck i Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Ask Your Developer: How to Harness the Power of Software Developers and Win in the 21st Century*, autor Jeff Lawson (organizacijsko ulaganje u iskustvo programera).
- *Designing and Conducting Survey Research: A Comprehensive Guide*, autori Louis M. Rea i Richard A. Parker (opća metodologija dizajna anketa primjenjiva na DevEx instrumente).
