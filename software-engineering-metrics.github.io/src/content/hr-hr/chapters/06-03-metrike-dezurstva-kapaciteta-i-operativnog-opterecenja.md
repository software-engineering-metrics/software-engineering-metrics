# 6.3 Metrike dežurstva, kapaciteta i operativnog opterećenja

## Pregled i motivacija

Pouzdanost koju je uvela tema 6.1 i odgovor na incidente koji je mjerila tema 6.2 oboje ovise o ljudskom sustavu koji ova tema mjeri izravno: rotaciji dežurstva, inženjerima koji nose pager i odgovaraju kad se nešto pokvari, te kapacitetu infrastrukture koji određuje koliko opterećenja sustav može apsorbirati prije nego se uopće počne kvariti. Organizacija može imati izvrsne SLO-ove, dobro oblikovane proračune pogrešaka i istinski kulturu incidenata bez okrivljavanja, a ipak izgarati svoje inženjere na dežurstvu neodrživim opterećenjem koje na kraju pogoršava upravo pouzdanost koju su te druge prakse izgrađene zaštititi.

Ova tema tretira operativno opterećenje kao obitelj metrika sama za sebe, izravno povezanu s mjerenjem dobrobiti i [izgaranja](https://en.wikipedia.org/wiki/Occupational_burnout) iz teme 3.2, ali specifičnu za osobit, akutan stres nošenja pagera: prekinut san, psihološki trošak dežurstva čak i kad se ništa ne dogodi i kumulativna cijena čestog, loše raspoređenog opterećenja incidentima. Organizacija koja marljivo mjeri pouzdanost svojih sustava a nikad ne mjeri održivost ljudi koji te sustave drže pouzdanima mjeri samo pola slike, a nemjerena polovica obično na kraju izađe na vidjelo kao odlazak osoblja, pogoršana kvaliteta odgovora na incidente od iscrpljenih odgovornih ili oboje.

Za velike timove metrike dežurstva i kapaciteta otkrivaju probleme raspodjele opterećenja koji preslikavaju zabrinutosti o koncentraciji znanja iz teme 3.5: mali broj inženjera apsorbira nesrazmjeran udio stranica, često upravo najiskusniji ljudi jer mogu najbrže riješiti incidente, što stvara istodobno rizik izgaranja i rizik faktora autobusa. Poduzeća i vladine organizacije koje vode usluge kritične 24 sata dnevno ovise o metrikama ove teme da održivo popune rotacije dežurstva umjesto da pravi trošak otkriju tek kroz odlazak osoblja.

## Ključna načela

- **Opterećenje dežurstvom je mjerljiv, upravljiv resurs**, a ne neizbježan, neograničen teret koji inženjeri jednostavno moraju apsorbirati.
- **Učestalost stranica i raspodjela stranica obje su važne.** Prosjek na razini tima može skrivati ozbiljnu koncentraciju na malom broju pojedinaca.
- **Prekid tijekom dežurstva nosi trošak čak i kad se nikakav incident zapravo ne dogodi**, psihološku težinu dostupnosti i odgovornosti.
- **Planiranje kapaciteta i opterećenje dežurstvom su povezani.** Nedovoljno opskrbljena infrastruktura generira više stranica, izravno povećavajući teret dežurstva.
- **Održiv sustav dežurstva štiti samu pouzdanost**, jer iscrpljeni odgovorni donose sporije, sklonije pogreškama odluke tijekom incidenata.

## Preporuke

### Pratite učestalost i raspodjelu stranica, a ne samo prosjek na razini tima

Mjerite koliko stranica prima svaki pojedini inženjer na dežurstvu, a ne samo prosjek na razini tima koji može skrivati ozbiljnu koncentraciju. Slično brigama o faktoru autobusa iz teme 3.5 i opterećenju recenzenata iz teme 2.9, opterećenje dežurstvom često se koncentrira na mali broj iskusnih ljudi koji mogu najbrže riješiti incidente, upravo obrazac koji stvara i rizik izgaranja i opasnu jedinstvenu točku otkaza. Namjerno prebalansirajte rotacije kad se ta koncentracija pojavi.

### Mjerite psihološki trošak dežurstva, a ne samo vrijeme aktivnog incidenta

Dežurstvo nosi stvaran trošak čak i tijekom smjene s nula stvarnih stranica: smanjena kvaliteta sna zbog iščekivanja mogućeg prekida, ograničene osobne aktivnosti i niskointenzivan stres trajne odgovornosti. Gdje je izvedivo, uhvatite to kroz podatke ankete (tema 3.7) specifično o iskustvu dežurstva, odvojeno od općeg zadovoljstva, jer tim može prijaviti razumno opće zadovoljstvo dok dežurstvo posebno tiho nagriza dobrobit.

### Postavite izričita ograničenja održive učestalosti dežurstva

Utvrdite najveću razumnu učestalost dežurstva za pojedinca, obično ne više od jednog tjedna u četiri ili pet, i pratite stvarnu učestalost rotacije prema tom ograničenju. Rotacija koja tehnički ima dovoljno ljudi na popisu ali se efektivno oslanja na dvoje ili troje njih zbog jazova u vještinama ili ograničenja dostupnosti zapravo ne ispunjava ograničenje, bez obzira na to što nominalni raspored pokazuje.

### Povežite planiranje kapaciteta izravno s opterećenjem dežurstvom

Nedovoljno opskrbljena infrastruktura, nedovoljna rezerva za skokove prometa, neadekvatna konfiguracija automatskog skaliranja, po definiciji generira više stranica, izravno povećavajući teret dežurstva. Pratite iskorištenost kapaciteta infrastrukture i korelirajte je s učestalošću stranica: usluga koja redovito radi blizu svog stropa kapaciteta i generira nesrazmjeran udio stranica je izravan, kvantificiran argument za ulaganje u kapacitet, a ne samo nejasna operativna pritužba.

### Koristite metrike dežurstva za informiranje odluka o popunjavanju i zapošljavanju, a ne za vrednovanje pojedinaca

Agregirajte podatke o opterećenju dežurstvom na razini tima da iznesete argument za dodatni broj zaposlenika, bolje alate za smanjenje lažno pozitivnih stranica ili arhitekturno ulaganje za smanjenje stvarne učestalosti incidenata. Slijedeći dosljedne smjernice ove knjige za svaku metriku koja izravno dodiruje pojedince (tema 1.2, tema 3.4), nikad ne koristite metrike odgovora pojedinca na stranice za vrednovanje učinka određenog inženjera; cilj je održivo popunjavanje i oblikovanje sustava, a ne bilježenje rezultata pojedinaca.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez formalnog praćenja opterećenja dežurstvom | Bez režijskih troškova | Rizik izgaranja i koncentracije faktora autobusa ostaju nevidljivi dok se ne pokažu kao odlazak osoblja |
| Samo prosječna učestalost stranica tima | Jednostavno za izračun | Skriva ozbiljnu koncentraciju na pojedince |
| Praćenje raspodjele stranica na razini pojedinca | Izravno otkriva koncentraciju i rizik izgaranja | Traži pažnju da se koristi samo agregirano, nikad za vrednovanje pojedinaca |
| Ulaganje u kapacitet za smanjenje volumena stranica na izvoru | Rješava korijenski uzrok, održivo smanjuje teret | Traži početno ulaganje u infrastrukturu |

Središnja napetost je **prihvaćanje naspram ulaganja**. Lako je visok volumen stranica tretirati kao jednostavno neizbježan trošak vođenja pouzdane usluge i tražiti od inženjera na dežurstvu da ga apsorbiraju, ali to prihvaćanje na kraju košta organizaciju kroz odlazak osoblja i pogoršanu kvalitetu odgovora na incidente od iscrpljenih odgovornih. Riješite napetost tretiranjem povišenog opterećenja dežurstvom kao signala koji traži istinsko ulaganje, poboljšanja kapaciteta, bolje upozoravanje za smanjenje lažno pozitivnih, prošireno popunjavanje rotacije, umjesto neizbježnog tereta koji se jednostavno trpi unedogled.

## Pitanja za raspravu s timom

1. **Kakva je naša stvarna raspodjela stranica među pojedincima u rotaciji, a ne samo prosjek tima?** Izvucite stvarne podatke na razini pojedinca; razumno izgledajući prosjek tima može skrivati jednu ili dvije osobe koje apsorbiraju dramatično nesrazmjeran udio.

2. **Jesmo li ikad mjerili psihološki trošak dežurstva odvojeno od općeg zadovoljstva?** Ako nismo, raspravite bi li posvećeno, kratko pitanje ankete specifično o iskustvu dežurstva otkrilo nešto što vaša opća anketa zadovoljstva (tema 3.2) trenutno propušta.

3. **Odražava li naš nominalni raspored rotacije dežurstva stvarnost ili se efektivno oslanja samo na dvoje ili troje ljudi zbog jazova u vještinama ili dostupnosti?** Budite iskreni; raspored koji navodi osam imena ali efektivno ovisi o dvoje ne ispunjava nikakvo razumno ograničenje održivosti.

4. **Koja naša usluga generira nesrazmjeran udio stranica u odnosu na svoju rezervu kapaciteta i bi li dodatno ulaganje u infrastrukturu izravno smanjilo to opterećenje?** Izričito unakrsno provjerite učestalost stranica prema podacima o iskorištenosti kapaciteta da izgradite taj argument stvarnim dokazima.

5. **Jesu li se podaci o opterećenju dežurstvom ikad koristili, čak i neformalno, za vrednovanje učinka pojedinca umjesto za informiranje odluka o popunjavanju i arhitekturi?** To riskira istu zamku vrednovanja pojedinaca na koju tema 3.4 upozorava za podatke o aktivnosti, ovdje primijenjenu na operativno opterećenje.

6. **Koliko bi nas koštalo izgubiti našeg najviše paginiranog inženjera na dežurstvu zbog izgaranja ili odlaska i kako se to uspoređuje s troškom prebalansiranja rotacije ili ulaganja u popravke korijenskog uzroka sada?** Ta konkretna usporedba često čini jači argument za proaktivno ulaganje od apstraktnog apela na održivost.

## Pogled po sektorima

**Startup.** Dežurstvo je često neformalno i koncentrirano na osnivače ili mali rani inženjerski tim iz nužde. Rizik je normalizacija neodrživog tempa rano, prije nego se ikad razmotrilo namjerno oblikovanje rotacije, što postaje mnogo teže poništiti kad postane zadano očekivanje za nove zaposlenike koji kasnije dolaze.

**Malo poduzeće.** Jednostavan, izričit raspored rotacije s jasnim ograničenjem održivosti (na primjer ne više od jednog tjedna u četiri) je ostvariv i bez posvećenih alata za dežurstvo. Glavna disciplina je jednostavno učiniti rotaciju i njezinu pravednost vidljivom i izričitom umjesto ostavljanja kao neformalnog, neizrečenog dogovora.

**Veliko poduzeće.** Koncentracija raspodjele stranica i povezani rizici izgaranja i faktora autobusa ovdje se loše skaliraju, jer više usluga i više složenosti općenito znači više mogućih stranica, a koncentracija stručnosti pojačava problem. Uložite u praćenje opterećenja na razini pojedinca (korišteno samo agregirano za odluke o popunjavanju), ulaganje u kapacitet za smanjenje volumena stranica na izvoru i namjerno prebalansiranje rotacija.

**Vlada.** Kritična javna infrastruktura često traži pokrivenost dežurstvom 24 sata dnevno uz stvarne posljedice ako se odgovor odgodi, što podiže i važnost održivog popunjavanja i teškoću njegova postizanja pod tipičnim ograničenjima broja zaposlenika javnog sektora. Koristite podatke o opterećenju dežurstvom izričito i izravno da opravdate zahtjeve za popunjavanje, uokvirujući održiv kapacitet dežurstva kao izravan, kvantificiran zahtjev pouzdanosti, a ne diskrecijsku sklonost popunjavanju.

## Primjeri

**Veliko poduzeće.** Tvrtka za infrastrukturu u oblaku otkrila je, nakon što je prvi put izvukla podatke o stranicama na razini pojedinca, da su dva viša inženjera u rotaciji dežurstva od petnaest osoba osobno obradila preko 60% svih stranica u prethodnoj godini, i zato što su najbrži u rješavanju složenih incidenata i zato što su drugi članovi rotacije neformalno naučili prepuštati njima umjesto da sami pokušaju riješiti. Oba inženjera prijavila su znatne simptome izgaranja u anketi o dobrobiti tvrtke (tema 3.2) a da vodstvo prethodno nije povezalo taj signal ankete sa specifičnim, kvantificiranim podacima o koncentraciji dežurstva. Namjeran napor prebalansiranja, uključujući ciljanu obuku za izgradnju samopouzdanja u rješavanju kroz širu rotaciju i formalno ograničenje koliko uzastopnih stranica se pojedincu može dodijeliti, smanjio je udio dvaju inženjera na ispod 25% unutar šest mjeseci, uz odgovarajuće poboljšanje njihove prijavljene dobrobiti.

**Vlada.** Tim inženjera na dežurstvu regionalne vodoopskrbne komunalne tvrtke radio je s nominalnom rotacijom od četiri osobe za nadzor kritične infrastrukture, ali podaci o iskorištenosti kapaciteta otkrili su da jedna specifična stara crpna stanica, koja dosljedno radi blizu svog operativnog stropa, generira gotovo polovicu svih stranica kroz cijelu rotaciju. Nadogradnja kapaciteta te jedne crpne stanice, financirana izravno koristeći korelaciju učestalosti stranica naspram kapaciteta kao konkretan potporni dokaz u zahtjevu za proračun, smanjila je ukupni volumen stranica u cijeloj organizaciji za otprilike 40% unutar sljedeće godine, pokazujući da je teret dežurstva bio u znatnoj mjeri prikriven problem kapaciteta, a ne isključivo problem popunjavanja ili procesa.

## Poslovni argument: motivi, ROI i TCO

Povrat namjernog upravljanja opterećenjem dežurstva i kapaciteta je izbjegnut odlazak osoblja i izbjegnuto pogoršanje pouzdanosti od iscrpljenih odgovornih koji donose sporije, sklonije pogreškama odluke. Primjer infrastrukture u oblaku gore izravno pokazuje složeni rizik: neupravljana koncentracija stvorila je istodobnu izloženost izgaranju i faktoru autobusa koju je jednostavan napor prebalansiranja informiran podacima riješio uz skroman trošak u usporedbi s rizikom gubitka bilo kojeg višeg inženjera zbog odlaska.

Ukupni trošak vlasništva uključuje instrumentaciju za praćenje raspodjele stranica na razini pojedinca (korištenu pažljivo, samo agregirano) i, gdje je indicirano, istinsko ulaganje u kapacitet za smanjenje volumena stranica na izvoru. Primjer vodoopskrbne tvrtke pokazuje da se to ulaganje može izravno i mjerljivo isplatiti, jer je jedan, dobro ciljan popravak kapaciteta znatno smanjio operativni teret u cijeloj organizaciji.

## Anti-obrasci i zamke

- **Praćenje samo prosječnog broja stranica na razini tima:** skriva ozbiljnu koncentraciju na pojedince koja pokreće i izgaranje i rizik faktora autobusa.
- **Tretiranje nominalnog rasporeda rotacije kao odraza stvarnosti:** raspored koji efektivno ovisi o dvoje ili troje ljudi nije održiv bez obzira na to koliko je imena navedeno.
- **Korištenje podataka o odgovoru pojedinca na stranice za vrednovanje učinka:** ponavlja zamku vrednovanja pojedinaca na koju ova knjiga upozorava u cijelosti, ovdje primijenjenu na operativno opterećenje.
- **Prihvaćanje visokog volumena stranica kao neizbježnog troška pouzdanosti umjesto istraživanja kapaciteta kao korijenskog uzroka:** propušta često dostupan, izravan popravak.
- **Nikad povezivanje podataka o opterećenju dežurstvom s podacima ankete o dobrobiti:** propušta priliku da se prepozna i djeluje na složeni rizik izgaranja prije nego se pokaže kao odlazak osoblja.
- **Ignoriranje psihološkog troška dežurstva s nula stvarnih stranica:** podbrojava pravi teret rotacije.

## Model zrelosti

- **Razina 1, Pokretanje:** Opterećenje dežurstvom uopće se ne prati ili se prati samo kao prosjek na razini tima koji skriva koncentraciju na pojedince.
- **Razina 2, Razvoj:** Neki podaci o stranicama na razini pojedinca postoje, ali nisu povezani s podacima ankete o dobrobiti ni odlukama o ulaganju u kapacitet.
- **Razina 3, Standardizacija:** Raspodjela stranica na razini pojedinca i korelacija s iskorištenošću kapaciteta prate se dosljedno, uz izričita ograničenja održivosti učestalosti rotacije.
- **Razina 4, Upravljanje:** Podaci o opterećenju dežurstvom aktivno se koriste za pokretanje ulaganja u kapacitet i prebalansiranje rotacije, izričito povezani sa signalima ankete o dobrobiti.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifična, mjerljiva poboljšanja i operativnog opterećenja i dobrobiti iz ciljanog ulaganja u kapacitet i redizajna rotacije, a održivo popunjavanje dežurstva je rutinski, dobro opravdan ulaz u planiranje broja zaposlenika i infrastrukture.

## Ideje za raspravu

1. Kako trenutno izgleda naša stvarna raspodjela stranica na razini pojedinca?
2. Odražava li naš nominalni raspored rotacije tko zapravo rješava većinu incidenata?
3. Koje bi pojedinačno ulaganje u kapacitet najviše smanjilo naš trenutni volumen stranica?
4. Jesmo li ikad povezali podatke o opterećenju dežurstvom sa signalima ankete o dobrobiti?
5. Koliko bi nas koštalo izgubiti našeg najviše paginiranog inženjera zbog izgaranja?

## Ključni zaključci

- Opterećenje dežurstvom je **mjerljiv, upravljiv resurs**; pratite raspodjelu na razini pojedinca, a ne samo prosjek tima koji može skrivati ozbiljnu koncentraciju.
- Dežurstvo nosi **psihološki trošak čak i s nula stvarnih stranica**; mjerite to odvojeno od općeg zadovoljstva.
- **Planiranje kapaciteta i opterećenje dežurstvom su izravno povezani**; nedovoljno opskrbljena infrastruktura generira više stranica i veći teret.
- Koristite podatke o dežurstvu za **odluke o popunjavanju i kapacitetu**, nikad za vrednovanje učinka pojedinca.
- Održiv sustav dežurstva **štiti samu pouzdanost**, jer iscrpljeni odgovorni donose sporije, sklonije pogreškama odluke.

## Reference i dodatna literatura

- *Site Reliability Engineering: How Google Runs Production Systems*, urednici Betsy Beyer, Chris Jones, Jennifer Petoff i Niall Richard Murphy (praksa dežurstva i održivo operativno opterećenje).
- *The Site Reliability Workbook*, urednici Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara i Stephen Thorne (praktične smjernice za oblikovanje rotacije dežurstva).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, autori Christina Maslach i Michael P. Leiter (organizacijski uzroci i intervencije za izgaranje, primjenjivi na stres dežurstva).
- *Seeking SRE: Conversations About Running Production Systems at Scale*, urednik David N. Blank-Edelman (praktičarske perspektive na održivu operativnu praksu).
