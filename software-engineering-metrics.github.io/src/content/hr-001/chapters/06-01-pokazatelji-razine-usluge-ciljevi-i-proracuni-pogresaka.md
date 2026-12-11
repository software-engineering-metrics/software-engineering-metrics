# 6.1 Pokazatelji razine usluge, ciljevi i proračuni pogrešaka

## Pregled i motivacija

**[Inženjerstvo pouzdanosti stranica](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, disciplina koju je pokrenuo Google i dokumentirana u knjizi *Site Reliability Engineering*, doprinijela je rječnik na kojem ova tema izravno gradi: **pokazatelj razine usluge (SLI)** je izravno izmjeren signal zdravlja usluge, latencija zahtjeva, stopa pogrešaka, dostupnost. **Cilj razine usluge (SLO)** je ciljani raspon za taj pokazatelj, na primjer 99,9% zahtjeva uspije unutar 200 milisekundi. A **proračun pogrešaka** (error budget) je dopušteni manjak, 0,1% zahtjeva kojima je dopušteno propasti, tretiran ne kao nedostatak koji treba ukloniti nego kao potrošiv resurs koji se može namjerno iskoristiti za preuzimanje rizika: isporuku rizične promjene, pokretanje eksperimenta ili jednostavno prihvaćanje da savršena pouzdanost nije ni dostižna ni, nakon određene točke, vrijedna svog troška.

Ova posljednja ideja, proračun pogrešaka kao potrošiv resurs, a ne broj koji treba minimizirati prema nuli, najvažniji je pojedinačni koncept ove teme i vjerojatno cijelog ovog dijela. Ona rješava napetost koja muči mnoge organizacije: inženjerstvo želi isporučivati značajke i preuzimati razumne rizike; operacije žele maksimalnu stabilnost. Bez zajedničkog, kvantificiranog proračuna pogrešaka to postaje beskrajno, politički nabijeno pregovaranje. S njim postaje jednostavno, objektivno pravilo: trošite slobodno dok proračun ostaje, usporite i automatski prioritizirajte rad na stabilnosti kad se iscrpi. To filozofsku nesuglasicu pretvara u aritmetičku.

Za velike timove SLO-ovi i proračuni pogrešaka su ono što pouzdanost čini mjerljivom i o čemu se može pregovarati, umjesto nedostižnog, neizrečenog apsoluta koji svaki tim tiho ne ispunjava osjećajući se nejasno krivim. Poduzeća koriste SLO-ove da postave jasna, ugovorna očekivanja među timovima i s kupcima; vladine organizacije koje upravljaju kritičnom javnom infrastrukturom koriste ih da postave obranjive, javno opravdive ciljeve pouzdanosti umjesto nemogućeg standarda savršenstva koji nijedan stvarni sustav ne može održati.

## Ključna načela

- **100% pouzdanost je pogrešan cilj za gotovo svaki sustav.** Obično je nedostižna, a njezino slijeđenje nakon određene točke aktivno mijenja brzinu za nikakvu značajnu korist korisnicima.
- **SLO treba odražavati ono što korisnici zaista primjećuju i do čega im je stalo**, a ne proizvoljan okrugli broj odabran jer zvuči umirujuće.
- **Proračun pogrešaka pretvara pouzdanost u potrošiv resurs**, dajući i inženjerstvu i operacijama zajedničko, objektivno pravilo kad isporučivati brzo a kad usporiti.
- **SLI-ove treba mjeriti iz stvarnog iskustva korisnika** gdje god je moguće, a ne samo iz zdravlja unutarnjeg sustava koje on sam prijavljuje.
- **Iscrpljivanje proračuna pogrešaka pokreće unaprijed određen, dogovoren odgovor**, a ne ad hoc raspravu svaki put kad se dogodi.

## Preporuke

### Odaberite SLI-ove koji odražavaju istinsko iskustvo korisnika

Odaberite pokazatelje mjerene što bliže stvarnom iskustvu korisnika: stopu uspjeha zahtjeva i latenciju mjerene na rubu ili balanseru opterećenja, a ne samo unutarnje provjere zdravlja usluge koje mogu prijaviti "zdravo" dok korisnici doživljavaju stvarne probleme. SLI koji mjeri nešto što korisnik nikad zapravo ne primijeti, unutarnja komponenta koja je tehnički dostupna dok cjelokupni zahtjev ipak propada, mjeri pogrešnu stvar koliko god je lako instrumentirati.

### Postavite SLO cilj prema onome što korisnici zaista trebaju, a ne proizvoljnom okruglom broju

Oduprite se refleksu postavljanja cilja poput "99,99% dostupnosti" jednostavno jer zvuči impresivno strogo. Umjesto toga istražite koju razinu pouzdanosti korisnici istinski primjećuju i do koje im je stalo, informirani povijesnim podacima o incidentima, istraživanjem korisnika i pokazanim troškom postizanja svakog dodatnog prirasta pouzdanosti, jer prelazak s 99,9% na 99,99% često košta daleko više inženjerskog truda nego prelazak s 99% na 99,9%, za opadajuću i na kraju zanemarivu korist koju korisnik primjećuje.

### Tretirajte proračun pogrešaka kao potrošiv resurs s unaprijed određenim odgovorom na iscrpljenje

Izračunajte proračun pogrešaka izravno iz SLO-a (cilj dostupnosti od 99,9% kroz 30 dana dopušta otprilike 43 minute dopuštenog zastoja) i kontinuirano pratite potrošnju prema njemu. Dogovorite unaprijed, prije ikakvog specifičnog incidenta, što se događa kad se proračun iscrpi: uobičajena, djelotvorna politika je da rad na značajkama staje a prioritet tima automatski prelazi na rad na pouzdanosti dok se proračun ne oporavi. To unaprijed određeno pravilo uklanja potrebu da se kompromis ponovno raspravlja pod pritiskom tijekom svakog pojedinog incidenta.

### Koristite proračun pogrešaka za namjerne, informirane odluke o riziku

Zdrav, nepotrošen proračun pogrešaka nije nešto što treba gomilati; to je dopuštenje za razumne rizike, isporuku promjene s povišenim ali prihvatljivim rizikom, pokretanje eksperimenta kaosnog inženjerstva (tema o kaosnom inženjerstvu u srodnoj knjizi `software-engineering-guide` pokriva to izravno) ili prihvaćanje rizičnije promjene arhitekture, jer proračun postoji upravo da bi se namjerno trošio, a ne čuvao netaknut. Proračun pogrešaka koji se nikad ne potroši upućuje ili na pretjerano oprezan tim ili na SLO postavljen preblago u odnosu na stvarno postignutu pouzdanost, oboje vrijedno istraživanja.

### Povremeno pregledavajte i revidirajte SLO-ove, na temelju dokaza, a ne inercije

SLO postavljen prije nekoliko godina možda više ne odražava trenutna očekivanja korisnika, arhitekturu sustava ili poslovne prioritete. Pregledavajte SLO-ove redovitim ritmom, provjeravajući povijesno postignutu pouzdanost, povratne informacije korisnika i predstavlja li cilj još uvijek smislenu točku kompromisa, a ne ili lako ispunjen cilj koji bi se mogao pooštriti da omogući veću brzinu drugdje, ili nerealan koji je tim zapravo prestao pokušavati ispuniti.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez formalnog SLO-a (implicitno "što pouzdanije") | Bez režijskih troškova postavljanja | Beskrajno, neutemeljeno pregovaranje između brzine i stabilnosti; nema zajedničkog pravila |
| Težnjom vođen, vrlo visok SLO (99,99%+) | Signalizira ozbiljnost oko pouzdanosti | Često nepotreban trošak; opadajući povrat nakon onoga što korisnici zaista primjećuju |
| SLO utemeljen na dokazima i iskustvu korisnika | Odražava istinsku vrijednost; obranjiv i dostižan | Traži stvarne podatke i analizu za ispravno postavljanje |
| Proračun pogrešaka s unaprijed određenim odgovorom na iscrpljenje | Uklanja ad hoc pregovaranje; objektivno, brzo donošenje odluka | Traži organizacijsku podršku i disciplinu da se unaprijed određeno pravilo zaista poštuje |

Središnja napetost je **težnja naspram dostižnosti**. Visok, težnjom vođen SLO djeluje kao da signalizira ozbiljnost oko kvalitete, ali slijeđenje pouzdanosti nakon onoga što korisnici zaista primjećuju mijenja stvarnu brzinu za nikakvu istinsku korist, a nerealan cilj koji tim nikad ne ispuni uči sve da SLO uopće prestanu shvaćati ozbiljno. Riješite napetost utemeljenjem SLO-a u stvarnim dokazima, što korisnici primjećuju, što je sustav povijesno postigao, koliko košta svaki dodatni prirast, umjesto u težnji ili želji da se izgleda strogo na tablici rezultata.

## Pitanja za raspravu s timom

1. **Je li naš trenutni SLO utemeljen na dokazima o tome što korisnici zaista primjećuju ili je postavljen težnjom jer se visok broj činio primjereno ozbiljnim?** Pratite podrijetlo svog trenutnog cilja, ako možete, i iskreno procijenite odražava li stvarno istraživanje korisnika ili samo inženjersku intuiciju.

2. **Imamo li unaprijed određen, dogovoren odgovor na iscrpljenje proračuna pogrešaka ili se kompromis ponovno raspravlja svaki put kad se dogodi?** Ako je iskren odgovor ovo drugo, taj je jaz vrijedno zatvoriti prije nego sljedeći incident prisili raspravu pod pritiskom.

3. **Troši li se naš proračun pogrešaka ikad namjerno, na promjenu s proračunatim rizikom ili eksperiment, ili se samo ikad troši slučajno kroz incidente?** Proračun koji se nikad namjerno ne troši može upućivati na pretjerano opreznog tima koji propušta legitimne prilike koje proračun postoji da omogući.

4. **Mjere li se naši SLI-ovi iz istinskog iskustva korisnika ili iz zdravlja unutarnjeg sustava koje možda ne odražava ono što korisnici zaista susreću?** Provjerite svoju trenutnu instrumentaciju prema toj specifičnoj razlici; to je čest jaz čak i u inače zrelim programima pouzdanosti.

5. **Kada smo zadnji put pregledali svoj SLO prema trenutnim dokazima i je li se išta promijenilo, očekivanja korisnika, arhitektura sustava, poslovni prioriteti, što bi opravdalo reviziju?** Ako se ne možete sjetiti nedavnog pregleda, ta je odsutnost sama vrijedna rasprave.

6. **Koliko bi nas koštalo, u inženjerskom trudu, podići naš trenutni SLO za jednu dodatnu "devetku" pouzdanosti i bi li taj trošak bio opravdan ikakvom istinskom koristi korisnicima?** Taj konkretan okvir troška i koristi pomaže utemeljiti napetost težnja-naspram-dostižnosti u stvarnim brojevima umjesto apstraktne sklonosti.

## Pogled po sektorima

**Startup.** Formalni SLO-ovi često su nepotrebni vrlo rano, kad tim može odgovoriti na probleme pouzdanosti izravno i neformalno. Usvojite barem grub, neformalan SLO čim imate stvarne kupce koji plaćaju i ovise o dostupnosti, jer disciplina izričitog cilja, čak i slabo praćenog, pomaže prioritizirati rad na pouzdanosti naspram pritiska značajki ranije nego većina mladih tvrtki pomisli.

**Malo poduzeće.** Većina modernih platformi za hosting i opservabilnost izvještava osnovne podatke o dostupnosti i latenciji uz minimalno postavljanje; koristite to da postavite jednostavan, dostižan SLO umjesto težnjom vođenog koji ne možete realno pratiti ni djelovati prema njemu s ograničenim operativnim kapacitetom.

**Veliko poduzeće.** SLO-ovi na ovoj razini često podupiru ugovorne sporazume o razini usluge sa stvarnim financijskim posljedicama, što postavljanje ciljeva utemeljeno na dokazima i discipliniranog upravljanja proračunom pogrešaka čini posebno važnim. Uložite u istinske SLI-ove utemeljene na iskustvu korisnika umjesto zgodnih unutarnjih provjera zdravlja i formalno uspostavite unaprijed određenu politiku odgovora na iscrpljenje, uz podršku izvršnog vodstva, prije nego zatreba pod pritiskom.

**Vlada.** Ciljevi pouzdanosti javnog sektora za kritičnu infrastrukturu ponekad nose pravnu ili regulatornu težinu, a nerealan, neispunjen cilj otkriven tijekom revizije ili javnog incidenta znatno šteti institucionalnoj vjerodostojnosti. Postavite ciljeve na temelju istinske, dokumentirane potrebe korisnika i misije i budite javno transparentni o namjernom kompromisu koji proračun pogrešaka predstavlja, umjesto implicirati nedostižan standard savršenstva.

## Primjeri

**Veliko poduzeće.** Tvrtka za pohranu u oblaku godinama je ciljala "maksimalnu dostupnost" bez formalnog SLO-a, što je dovelo do kronične, neriješene napetosti između timova proizvoda (koji su htjeli brzo isporučivati značajke) i infrastrukture (koji su htjeli maksimalan oprez), iznova raspravljane na svakom sastanku planiranja izdanja. Usvajanje formalnog SLO-a dostupnosti od 99,95% s izričitim proračunom pogrešaka i unaprijed određenom politikom, rad na značajkama automatski staje kad se proračun iscrpi, potpuno je riješilo ponavljajuće pregovaranje: oba tima mogla su vidjeti isti broj i složiti se oko istog pravila, a tvrtka je izvijestila o mjerljivom povećanju isporučenih značajki tijekom razdoblja zdravog proračuna uz mjerljivo, namjerno usporavanje tijekom dva razdoblja u sljedećoj godini kad je proračun istinski bio iscrpljen, točno kako je politika namjeravala.

**Vlada.** Javni sustav upozorenja nacionalne meteorološke službe godinama je radio pod neformalnim očekivanjem "uvijek dostupno", bez dokumentiranog cilja i uz znatan, neriješen operativni stres na timu za dežurstvo koji je pokušavao ispuniti neizrečen, efektivno nemoguć standard. Novousvojeni formalni SLO, dostupnost 99,9% uz jasno priopćeno javno objašnjenje proračuna pogrešaka, dao je operativnom timu izričito, obranjivo dopuštenje da zakaže planirane prozore održavanja unutar proračuna, nešto što je prijašnje neizrečeno očekivanje "uvijek dostupno" činilo politički teškim čak i kad je bilo istinski nužno za dugoročno zdravlje sustava. Javna komunikacija koja izravno objašnjava koncept proračuna pogrešaka, umjesto da ga skriva, povoljno je primljena kao znak iskrene, zrele operativne prakse, a ne slabljenja predanosti kvaliteti usluge.

## Poslovni argument: motivi, ROI i TCO

Povrat formalnog usvajanja SLO-ova i proračuna pogrešaka je rješavanje inače beskrajnog, politički skupog pregovaranja između brzine i stabilnosti jednim, zajedničkim, objektivnim pravilom. Gornji primjer pohrane u oblaku to konkretno pokazuje: godine ponavljajuće, neriješene napetosti između dva tima riješene su jednim formalnim ciljem i unaprijed određenom politikom, oslobađajući znatnu organizacijsku energiju koja je prije išla na ponovno raspravljanje istog kompromisa.

Ukupni trošak vlasništva uključuje analitički trud da se cilj utemeljen na dokazima ispravno postavi i disciplinu da se unaprijed određen odgovor na iscrpljenje poštuje čak i pod pritiskom da se ipak isporuči osobito željena značajka. Trošak te discipline je stvaran, ali je daleko niži od trajnog troška neriješenog, kroničnog pregovaranja koje troši organizacijsku energiju u svakom ciklusu planiranja unedogled.

## Anti-obrasci i zamke

- **Postavljanje težnjom vođenog SLO-a bez dokaza iza njega:** proizvodi nerealan cilj koji tim prestaje shvaćati ozbiljno ili nepotrebno skup koji juri korist koju korisnici ne primjećuju.
- **Bez unaprijed određenog odgovora na iscrpljenje proračuna pogrešaka:** prisiljava istu tešku raspravu o kompromisu pod pritiskom svaki put kad se dogodi.
- **Mjerenje SLI-ova iz zdravlja unutarnjeg sustava umjesto istinskog iskustva korisnika:** može prijaviti "zdravo" dok korisnici doživljavaju stvarne probleme.
- **Nikad namjerno trošenje zdravog proračuna pogrešaka:** može upućivati na pretjeran oprez i propuštenu legitimnu priliku.
- **Postavljanje cilja jednom i nikad ponovno razmatranje:** SLO može zastarjeti kako se mijenjaju očekivanja korisnika, arhitektura i prioriteti.
- **Tretiranje politike proračuna pogrešaka kao neobveznog pod pritiskom:** unaprijed određeno pravilo koje se nadjača kad god je nezgodno ne pruža stvarnu vrijednost pri donošenju odluka.

## Model zrelosti

- **Razina 1, Pokretanje:** Ciljevi pouzdanosti su implicitni ili težnjom vođeni, bez definiranog formalnog SLO-a, SLI-a ili proračuna pogrešaka.
- **Razina 2, Razvoj:** Neke usluge imaju neformalan SLO, ali SLI-ovi možda ne odražavaju istinsko iskustvo korisnika a nema unaprijed određene politike iscrpljenja.
- **Razina 3, Standardizacija:** SLO-ovi utemeljeni na dokazima s istinskim SLI-ovima iskustva korisnika i unaprijed određenom politikom iscrpljenja proračuna pogrešaka dosljedno su uspostavljeni kroz kritične usluge.
- **Razina 4, Upravljanje:** Proračuni pogrešaka aktivno se i namjerno troše na preuzimanje proračunatog rizika, a SLO-ovi se pregledavaju i revidiraju redovitim ritmom utemeljenim na dokazima.
- **Razina 5, Orkestracija:** SLO-ovi i proračuni pogrešaka integrirani su u cijeloj organizaciji kao zajednički, objektivni mehanizam za ravnotežu brzine i stabilnosti, a organizacija može pokazati specifične odluke koje je okvir omogućio a koje neutemeljeno pregovaranje ne bi riješilo jednako djelotvorno.

## Ideje za raspravu

1. Je li naš trenutni SLO utemeljen na dokazima ili na težnji?
2. Imamo li unaprijed određen odgovor na iscrpljenje proračuna pogrešaka koji bismo zaista poštivali pod pritiskom?
3. Kada smo zadnji put namjerno potrošili zdrav proračun pogrešaka na proračunat rizik?
4. Mjere li naši SLI-ovi istinsko iskustvo korisnika ili zgodne unutarnje provjere zdravlja?
5. Koliko bi nas koštalo podići SLO za jednu dodatnu "devetku" i bi li taj trošak bio opravdan?

## Ključni zaključci

- **Pokazatelj razine usluge (SLI)** mjeri istinsko iskustvo korisnika; **cilj razine usluge (SLO)** je njegov cilj utemeljen na dokazima; **proračun pogrešaka** je namjerno potrošiv dopušteni manjak.
- **100% pouzdanost je obično pogrešan cilj**; utemeljite svoj SLO u onome što korisnici zaista primjećuju i što svaki dodatni prirast istinski košta.
- Tretirajte proračun pogrešaka kao **potrošiv resurs s unaprijed određenim odgovorom na iscrpljenje**, uklanjajući potrebu da se brzina-naspram-stabilnosti ponovno raspravlja pod pritiskom svaki put.
- Mjerite SLI-ove iz **istinskog iskustva korisnika**, a ne samo zgodnih unutarnjih provjera zdravlja.
- **Povremeno pregledavajte i revidirajte SLO-ove**, na temelju dokaza, jer zastarjeli cilj gubi korisnost kako se sustav i njegovi korisnici mijenjaju.

## Reference i dodatna literatura

- *Site Reliability Engineering: How Google Runs Production Systems*, urednici Betsy Beyer, Chris Jones, Jennifer Petoff i Niall Richard Murphy (temeljni tekst koji definira SLI-ove, SLO-ove i proračune pogrešaka).
- *The Site Reliability Workbook*, urednici Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara i Stephen Thorne (praktične smjernice o provedbi SLO-ova i proračuna pogrešaka).
- *Implementing Service Level Objectives*, autor Alex Hidalgo (sveobuhvatan, praktičarski usmjeren vodič za oblikovanje i operacionalizaciju SLO-ova).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (odnos prakse pouzdanosti i učinka isporuke).
