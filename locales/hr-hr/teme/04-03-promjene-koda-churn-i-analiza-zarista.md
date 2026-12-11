# 4.3 Promjene koda (churn) i analiza žarišta

## Pregled i motivacija

**Promjene koda** (code churn) mjere koliko se često datoteka ili modul mijenja kroz vrijeme: dodani, izmijenjeni i obrisani retci kroz uzastopne commitove. Samo po sebi, churn je prilično slab signal: neke se datoteke često mijenjaju jer su pod aktivnim, zdravim razvojem, a neke se rijetko mijenjaju jer su stabilne i ispravne, a ne zato što su zanemarene. Prava dijagnostička moć pristupa ove teme dolazi iz kombiniranja churna sa složenošću (tema 4.1): datoteka koja se i često mijenja i vrlo je složena, **žarište** (hotspot), nesrazmjerno je vjerojatno izvor grešaka i teret za brzinu tima, a empirijsko istraživanje to dosljedno potvrđuje kroz mnoge kodne baze i organizacije.

**Analiza žarišta** (hotspot analysis), popularizirana radom Adama Tornhilla na softverskoj analitici, posebno je vrijedna jer ne traži ručno istraživanje ni subjektivnu prosudbu da nađe svoje ciljeve. [Povijest kontrole verzija](https://en.wikipedia.org/wiki/Version_control) već sadrži sve potrebno za izračun i churna i, u kombinaciji s alatima za statičku analizu, složenosti, za svaku datoteku u kodnoj bazi automatski. To omogućuje timu ili organizaciji da identificira, sa stvarnim dokazima umjesto anegdote ili najglasnije pritužbe na retrospektivi, točno koji mali dio kodne baze zaslužuje pažnju refaktoriranja prvi.

Za velike timove analiza žarišta rješava stvaran problem raspodjele: kodna baza sa stotinama tisuća redaka ima daleko više koda nego što si ijedan tim može priuštiti sveobuhvatno refaktorirati, a intuicija o tome gdje žive najgori problemi često je pogrešna, iskrivljena time tko se najnovije žalio ili koju datoteku stariji inženjer slučajno ne voli. Poduzeća i vladine organizacije koje upravljaju velikim, dugovječnim kodnim bazama ovise o toj prioritizaciji vođenoj podacima da usmjere istinski oskudan proračun refaktoriranja prema kodu koji će proizvesti najveći povrat.

## Ključna načela

- **Churn sam je slab signal; churn u kombinaciji sa složenošću je jak.** Kombinacija, a ne bilo koja metrika sama, identificira istinsko žarište.
- **Analiza žarišta ne traži ručno istraživanje.** Povijest kontrole verzija već sadrži sve potrebno da se izračuna automatski.
- **Žarište je signal za prioritizaciju, a ne automatska presuda.** Ljudska prosudba i dalje je potrebna da se odluči kakvu radnju specifično žarište zahtijeva.
- **Česta promjena nije sama po sebi loša.** Neki churn odražava zdrav, aktivan razvoj, a ne problem kvalitete.
- **Ova analiza skalira upravo tamo gdje intuicija zakazuje**: u velikim kodnim bazama prevelikima da bi ih ijedan pojedinac pregledao i prioritizirao po osjećaju.

## Preporuke

### Izračunajte churn i složenost zajedno i rangirajte po njihovoj kombinaciji

Izvucite učestalost promjena po datoteci iz povijesti kontrole verzija kroz smisleni prozor, tipično šest mjeseci do godinu dana, i uparite je s mjerom složenosti (tema 4.1) za iste datoteke. Rangirajte datoteke po kombinaciji, obično umnošku churna i složenosti, a ne po bilo kojoj metrici samoj, jer istraživanje koje stoji iza toga dosljedno povezuje upravo tu kombinaciju s povišenim stopama grešaka i troškom održavanja.

### Istražite najviša žarišta ljudskom prosudbom prije djelovanja

Rangirani popis žarišta identificira kandidate za pažnju, a ne automatski popis radnji. Za svako od svojih najviših žarišta istražite ljudskim okom: je li to istinski loše dizajniran kod koji treba refaktorirati ili je to datoteka koja legitimno treba čestu promjenu jer stoji u središtu aktivne, razvijajuće poslovne logike, u kojem slučaju prioritet mogu biti bolji testovi ili jasnija dokumentacija, a ne strukturni prepis. To zrcali razliku bitne naspram slučajne složenosti iz teme 4.1, primijenjenu ovdje na kombinirani signal churna i složenosti.

### Unakrsno provjerite žarišta prema podacima o incidentima i greškama

Gdje je dostupno, provjerite koreliraju li vaša identificirana žarišta sa stvarnim produkcijskim incidentima (tema 6.2) ili podacima o bijegu grešaka (tema 5.1). Snažna korelacija potvrđuje analizu žarišta kao istinski prediktivnu za vašu specifičnu kodnu bazu i jača poslovni argument za djelovanje; slaba ili odsutna korelacija sugerira ili problem kvalitete podataka ili da churn i složenost, u vašem konkretnom kontekstu, nisu prava kombinacija signala za prioritizaciju.

### Pratite trend žarišta kroz uzastopne analize, a ne samo jednu snimku

Povremeno ponovno pokrenite analizu žarišta, tromjesečno je uobičajeno, i pratite poboljšavaju li se, pogoršavaju ili rješavaju prethodno identificirana žarišta i pojavljuju li se nova. Žarište koje opstaje kroz više ciklusa analize unatoč opetovanom označavanju ukazuje ili da trud otklanjanja zapravo nije primijenjen ili da prethodni pokušaj otklanjanja nije riješio stvaran temeljni problem.

### Koristite podatke o žarištima da informirate, a ne zamijenite, razgovore o prioritizaciji na razini tima

Predstavite analizu žarišta kao dokaz u raspravi o prioritizaciji, a ne kao automatski mandat koji nadjačava vlastitu kontekstualnu prosudbu tima o tome što je trenutno najvažnije. Tim može imati dobre, legitimne razloge da privremeno snizi prioritet poznatog žarišta, planirani prepis koji je pred vratima čini inkrementalno refaktoriranje izgubljenim trudom, na primjer, a analiza treba informirati taj razgovor, a ne zamijeniti ga.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Prioritizacija temeljena na intuiciji | Brza, bez alata, koristi kontekstualno znanje tima | Iskrivljena svježinom, osobnom sklonošću i time tko se najglasnije žali |
| Samo churn | Jednostavno za izračunati | Slab signal sam po sebi; česta promjena nije sama po sebi loša |
| Churn u kombinaciji sa složenošću (analiza žarišta) | Snažna, utemeljena na dokazima, automatska iz postojećih podataka | Traži kombiniranje dvaju izvora podataka i tumačenje rezultata prosudbom |
| Analiza žarišta unakrsno provjerena s podacima o incidentima | Validirana, najjači dokaz za prioritizaciju | Traži pouzdanu povezanost incidenta i koda, koju nema svaka organizacija |

Središnja napetost je **dokaz naspram konteksta**. Analiza žarišta pruža objektivan, skalabilan dokaz koji prioritizacija temeljena na intuiciji ne može dosegnuti na veličini velike, nepoznate ili dugovječne kodne baze, ali joj nedostaje kontekstualna prosudba koju tim ima o tome zašto je dano žarište važno, ili nije, upravo sada. Riješite napetost tretiranjem analize žarišta kao dokazne osnove za razgovor o prioritizaciji, u kombinaciji s, a nikad umjesto, vlastite kontekstualne prosudbe tima o vremenu i kompromisima.

## Pitanja za raspravu s timom

1. **Koja su naših pet najviših žarišta, rangiranih po kombinaciji churna i složenosti, i bi li to rangiranje odgovaralo intuiciji našeg tima o tome gdje žive naši najgori problemi?** Pokrenite analizu i usporedite rezultat s onim što bi vaš tim pogodio prije nego što je vidio podatke; odstupanja su često najvrjedniji nalaz.

2. **Koreliraju li naša identificirana žarišta sa stvarnim produkcijskim incidentima ili podacima o bijegu grešaka?** Ako imate podatke da to provjerite, učinite to izravno; ako nemate, taj je jaz sam po sebi vrijedan imenovanja kao nešto prema čemu treba graditi.

3. **Je li za naše trenutno najviše žarište temeljni problem bitna složenost koja legitimno traži čestu promjenu ili slučajna složenost koju bi refaktoriranje istinski moglo popraviti?** Prođite datoteku zajedno i izričito donesite tu prosudbu umjesto pretpostavke bilo kojeg odgovora.

4. **Je li se prethodno identificirano žarište zadržalo kroz više ciklusa analize unatoč označavanju?** Ako jest, iskreno istražite zašto: otklanjanje nikad nije zapravo pokušano ili prethodni pokušaj nije riješio stvaran temeljni uzrok.

5. **Prioritiziramo li trenutno rad na refaktoriranju na temelju dokaza ili na temelju onoga tko se najnovije ili najglasnije žalio?** Budite iskreni o stvarnom trenutnom procesu prioritizacije vašeg tima i kako se uspoređuje s onim što bi sugerirala analiza žarišta temeljena na dokazima.

6. **Što bi nas koštalo, u stopi grešaka ili usporavanju isporuke, ostaviti naše trenutno najviše žarište nerješavanim još godinu dana?** Ovo pitanje forsira konkretnu procjenu troška koja može usidriti odluku o prioritizaciji umjesto ostavljanja žarišta kao apstraktne, lako deprioritizirane brige.

## Pogled po sektorima

**Startup.** Formalna analiza žarišta obično je nepotrebna s malom, mladom kodnom bazom koju cijeli tim još kolektivno drži u glavi. Tehnika postaje vrijedna specifično nakon što kodna baza naraste preko veličine u kojoj ijedan pojedinac može pouzdano identificirati najgora područja samo iz pamćenja, često negdje u prvoj ili drugoj godini održanog rasta.

**Malo poduzeće.** Besplatni ili jeftini alati mogu izvući podatke o churnu izravno iz vaše postojeće povijesti kontrole verzija uz minimalno postavljanje; kombinirajte ih s kakvim god podacima o složenosti vaš postojeći linter ili alat za statičku analizu već izvještava, umjesto ulaganja u posvećen komercijalni softver za analizu žarišta na ovoj razini.

**Veliko poduzeće.** Analiza žarišta je mjesto gdje prioritizacija utemeljena na dokazima zarađuje najviši povrat, jer intuicija istinski zakazuje na razini kodne baze koja obuhvaća stotine usluga i tisuće datoteka. Uložite u redovito pokretanje ove analize kroz cijelu kodnu bazu i unakrsnu provjeru prema podacima o incidentima da izgradite validiran, obranjiv argument za ulaganje u refaktoriranje.

**Vlada.** Dugovječni sustavi, ponekad stari desetljećima, prirodno su prikladni za analizu žarišta, jer nakupljena povijest kontrole verzija pruža bogat, dugoročan signal o tome koji su dijelovi sustava kroz vrijeme istinski dokazano problematični. Taj pristup utemeljen na dokazima ujedno je uvjerljiv, konkretan alat za opravdanje ulaganja u modernizaciju dionicima kojima treba više od neformalnog mišljenja inženjera da odobre financiranje.

## Primjeri

**Veliko poduzeće.** Platforma za obradu odšteta jedne osiguravajuće tvrtke, koja obuhvaća preko dva milijuna redaka koda kroz desetke usluga, nakupila je godine neformalnih pritužbi da je "modul za validaciju odšteta" problematičan, ali nikakva formalna prioritizacija nikad nije uslijedila iz tih pritužbi. Analiza žarišta koja je kombinirala šest mjeseci podataka o churnu s ocjenama složenosti identificirala je potpuno drugu datoteku, zajednički alat za pretvorbu valuta zakopan duboko u rijetko raspravljanoj ovisnosti, kao stvarno najviše žarište, onu koja se nikad nije pojavila ni u jednoj pritužbi na retrospektivi. Unakrsna provjera prema podacima o incidentima potvrdila je da je taj alat bio uključen u nesrazmjeran udio grešaka financijskih izračuna tijekom prethodne godine, a ciljano refaktoriranje tog specifičnog alata, umjesto modula koji su svi neformalno okrivljavali, proizvelo je mjerljivo smanjenje povezanih incidenata unutar sljedećeg kvartala.

**Vlada.** Desetljećima star sustav izdavanja dozvola jedne državne agencije za motorna vozila prošao je analizu žarišta kao dio poslovnog argumenta za modernizaciju. Analiza je identificirala malu skupinu datoteka, koja čini manje od 3% ukupne kodne baze, odgovornu za nesrazmjeran udio i churna i složenosti, a unakrsna provjera prema evidenciji incidenata agencije pokazala je da ista skupina čini gotovo 40% svih prijavljenih grešaka sustava tijekom prethodne tri godine. Taj konkretan nalaz utemeljen na dokazima, daleko uvjerljiviji od općenite tvrdnje da je "sustav star i treba ga modernizirati", postao je središnji dio uspješnog zahtjeva za proračun za ciljan, inkrementalan napor modernizacije usmjeren specifično na tu skupinu umjesto daleko skuplje potpune zamjene sustava.

## Poslovni argument: motivi, ROI i TCO

Povrat analize žarišta je ciljano ulaganje utemeljeno na dokazima: oba gornja primjera pokazuju slučaj u kojem je formalna analiza preusmjerila pažnju refaktoriranja s mjesta na koje ju je neformalna pritužba usmjerila na mjesto gdje je podaci pokazuju da problem zaista živi, proizvodeći mjerljivo bolji povrat nego što bi neciljano ulaganje ili ulaganje vođeno intuicijom.

Ukupni trošak vlasništva je nizak, jer podaci o churnu dolaze izravno iz postojeće povijesti kontrole verzija, a podaci o složenosti obično su već dostupni iz alata za statičku analizu (tema 4.4); glavno ulaganje je povremeni trud analize i vrijeme ljudske prosudbe za tumačenje rezultata i odlučivanje kakvu radnju svako identificirano žarište zahtijeva.

## Anti-obrasci i zamke

- **Korištenje samog churna bez složenosti:** slab signal sam po sebi koji može označiti zdrav, aktivno razvijan kod kao lažno pozitivan.
- **Tretiranje rangiranja žarišta kao automatskog popisa radnji bez ljudske prosudbe:** propušta razliku bitno-naspram-slučajno koja određuje pravi odgovor.
- **Prioritiziranje refaktoriranja prema najglasnijoj pritužbi umjesto dokazima:** često preusmjerava trud od mjesta gdje podaci pokazuju da problem zaista živi.
- **Nikad unakrsna provjera žarišta prema podacima o incidentima ili greškama:** propušta korak validacije koji jača argument za djelovanje na temelju analize.
- **Jednokratno pokretanje analize i nikad ponavljanje:** propušta pokazuje li trud otklanjanja zaista rezultate kroz vrijeme.
- **Ignoriranje trajno označenog žarišta bez istraživanja zašto otklanjanje nije uspjelo:** troši dijagnostičku vrijednost ponovljene analize.

## Model zrelosti

- **Razina 1, Pokretanje:** Prioriteti refaktoriranja određuju se intuicijom ili brojem pritužbi, bez podataka o churnu ili složenosti koji informiraju odluku.
- **Razina 2, Razvoj:** Neki timovi neformalno provjeravaju podatke o churnu ili složenosti, ali nema dosljedne analize žarišta na razini organizacije.
- **Razina 3, Standardizacija:** Analiza žarišta koja kombinira churn i složenost pokreće se redovito i dosljedno informira prioritizaciju refaktoriranja u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Žarišta se unakrsno provjeravaju prema podacima o incidentima i greškama radi validacije analize, a trend kroz uzastopne cikluse aktivno se prati.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifična, mjerljiva poboljšanja stope grešaka ili isporuke iz ulaganja u refaktoriranje informiranog žarištima, a analiza je rutinski, pouzdan ulaz u odluke o inženjerskom ulaganju.

## Ideje za raspravu

1. Kako bi izgledao naš popis najviših žarišta da danas pokrenemo ovu analizu?
2. Bi li se taj popis slagao s, ili proturječio, trenutnom neformalnom osjećaju našeg tima o našim najgorim problematičnim područjima?
3. Imamo li podatke da unakrsno provjerimo žarišta prema stvarnim incidentima?
4. Je li poznato problematično područje opstalo unatoč prethodnim pokušajima popravka i zašto?
5. Što bi nas koštalo ostaviti naše trenutno najviše žarište nerješavanim još godinu dana?

## Ključni zaključci

- **Churn u kombinaciji sa složenošću** identificira istinska žarišta daleko pouzdanije od bilo koje metrike same.
- Analiza žarišta ne traži **ručno istraživanje**; može se automatski izračunati iz postojećih podataka kontrole verzija i statičke analize.
- Rangiranje žarišta tretirajte kao **dokaz za prioritizaciju**, a ne automatsku presudu; ljudska prosudba i dalje je potrebna.
- **Unakrsno provjerite žarišta prema podacima o incidentima i greškama** da validirate analizu i ojačate argument za djelovanje.
- Pratite žarišta **kroz uzastopne cikluse analize** da potvrdite da otklanjanje zaista radi, a ne samo jednom kao snimku.

## Reference i dodatna literatura

- *Your Code as a Crime Scene*, autor Adam Tornhill (temeljni tekst o analizi žarišta koja kombinira churn i složenost iz podataka kontrole verzija).
- *Software Design X-Rays*, autor Adam Tornhill (dodatne tehnike bihevioralne analize koda iz povijesti kontrole verzija).
- Nagappan, Nachiappan, i Thomas Ball, "Use of Relative Code Churn Measures to Predict System Defect Density," *ICSE* (2005): empirijsko istraživanje o odnosu churna i gustoće grešaka.
- *Refactoring: Improving the Design of Existing Code*, autor Martin Fowler (tehnike rješavanja slučajne složenosti nakon što je identificirana).
