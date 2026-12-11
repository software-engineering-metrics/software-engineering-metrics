# 7.1 Pomak paradigme generativne umjetne inteligencije

## Pregled i motivacija

Većinu povijesti softverskog inženjerstva pisanje koda bilo je dovoljno sporo i naporno da je sirovi volumen izlaza, napisane linije, napravljeni commiti, isporučene značajke, korelirao barem labavo sa stvarnim trudom i, nesavršeno, sa stvarnom vrijednošću. Ta korelacija nikad nije bila savršena, tema 3.4 posvetila je cijelu temu tome zašto metrike aktivnosti zavaravaju i u svijetu prije umjetne inteligencije, ali bila je dovoljno snažna da su mnoge organizacije izgradile programe metrika na implicitnoj pretpostavci da više proizvedenog koda općenito znači više obavljenog posla. Asistenti za kodiranje temeljeni na [generativnoj umjetnoj inteligenciji](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) odlučno su razbili tu pretpostavku: alat sada može proizvesti velik, uvjerljivo izgledajući volumen koda u nekoliko sekundi, uz djelić prijašnjeg troška, a taj volumen sam po sebi gotovo ništa ne govori o tome radi li dobiveni kod, može li se održavati ili služi li ikakvoj stvarnoj svrsi.

Središnja tvrdnja ove teme je da je ovo pomak paradigme, a ne postupna promjena alata. Pomak paradigme mijenja što vaši postojeći instrumenti zapravo mjere, a ne samo koje vrijednosti prijavljuju. Brzinomjer i dalje mjeri brzinu nakon što promijenite motor automobila; nekoliko metrika ove knjige ne preživljava taj prijelaz tako čisto. Učestalost postavljanja (tema 2.10) može porasti jer je umjetna inteligencija ubrzala istinski vrijedan rad ili jer je umjetna inteligencija učinila trivijalno lakim generiranje mnogo malih promjena niske vrijednosti; sam broj više ne može razlikovati to dvoje, na način na koji je uglavnom mogao, uz odgovarajući oprez, prije. Ista logika vrijedi s još većom snagom za sirove brojeve commitova, linije koda i volumen pull requestova, na sve što je tema 3.4 već upozorila kao na metrike pojedinaca, sada pojačane u rizik relevantan i na razini tima i organizacije.

Za velike timove ovaj je pomak stigao brže nego što se mjerna praksa većine organizacija mogla prilagoditi, a jaz između brzine usvajanja i prilagodbe mjerenja je mjesto gdje živi pravi rizik ovog dijela. Poduzeća koja nastave izvještavati metrike aktivnosti iz razdoblja prije umjetne inteligencije bez prilagodbe riskiraju slavljenje metrike koja je tiho prestala korelirati s vrijednošću; vladine organizacije koje procjenjuju ulaganje u alate umjetne inteligencije trebaju trezveno razumijevanje točno koje metrike ostaju pouzdane a koje više nisu, prije preuzimanja nabavnih ili političkih odluka izgrađenih na zastarjelim pretpostavkama mjerenja.

## Ključna načela

- **Ovo je pomak paradigme u onome što metrike mjere, a ne postupna promjena.** Neke postojeće metrike tiho su prestale značiti ono što su nekad značile.
- **Volumen izlaza nikad nije bio pouzdan zamjenski pokazatelj vrijednosti, a sada je aktivno nepouzdan.** Upozorenje teme 3.4 uvijek je bilo ispravno; ovaj pomak čini njegovo ignoriranje daleko skupljim.
- **Jaz između brzine usvajanja umjetne inteligencije i brzine prilagodbe mjerenja je pravi rizik.** Organizacije usvajaju alate brže nego što preispituju svoje metrike.
- **Nije svaka metrika u ovoj knjizi jednako pogođena.** Metrike ishoda (5. dio) daleko su otpornije na ovaj pomak od metrika aktivnosti i sirovog izlaza.
- **Ovaj pomak je industrijski i u tijeku, a ne jednokratno prilagođavanje.** Očekujte nastavak promjena kako se alati i obrasci njihova usvajanja nastavljaju razvijati.

## Preporuke

### Izričito provjerite svoj postojeći skup metrika na valjanost u doba umjetne inteligencije

Prođite svoju trenutnu nadzornu ploču i za svaku metriku izravno pitajte: bi li tim koji intenzivno koristi pomoć umjetne inteligencije ali ne proizvodi više stvarne vrijednosti nego prije pokazao poboljšano očitanje na ovoj metrici. Brojevi aktivnosti, učestalost commitova i sirova učestalost postavljanja (bez uparene zaštitne ograde stabilnosti, tema 2.10) su najizloženiji. Metrike ishoda iz 5. dijela, stopa pobjeglih grešaka, usvajanje značajki, poslovni ishodi, razmjerno su otporne, jer mjere stvarni rezultat, a ne volumen aktivnosti koji ga je proizveo.

### Posebno preispitajte učestalost postavljanja i lead time, uz pojačanu pozornost na zaštitne ograde

Tema 2.10 već je upozorila na igranje supstitucijom, dijeljenje smislenog rada u trivijalna postavljanja radi napuhivanja broja. Generativna umjetna inteligencija čini taj specifični obrazac igranja dramatično jeftinijim i lakšim za proizvodnju, čak i nenamjerno, jer su trivijalne promjene uz pomoć umjetne inteligencije sada gotovo besplatne za generiranje. Pooštrite zaštitnu ogradu stope neuspjeha promjena (tema 2.10) specifično razmjerno tome koliko je tim intenzivno usvojio razvoj uz pomoć umjetne inteligencije i pratite trendove veličine postavljanja još pomnije nego prije.

### Tretirajte kapacitet pregleda koda kao novo, kritično usko grlo

Ako pomoć umjetne inteligencije dramatično poveća volumen koda predloženog za pregled, faza pregleda (tema 2.9), već često najveći doprinositelj vremena čekanja u cjevovodu isporuke, postaje još oštrije ograničenje. Recenzent kojeg se traži da procijeni mnogo veći volumen koda generiranog umjetnom inteligencijom istim tempom kao prije neizbježno će ili usporiti cjevovod ili smanjiti dubinu pregleda, upravo rizik pečatiranja bez čitanja na koji je tema 2.9 već upozorila, sada pod znatno većim pritiskom. Pratite dubinu pregleda i zaštitne ograde kvalitete s pojačanom pozornošću kako raste volumen koda generiranog umjetnom inteligencijom.

### Ne pretpostavljajte da kod generiran umjetnom inteligencijom nosi isti profil grešaka kao kod koji su napisali ljudi

Rani dokazi i iskustvo praktičara sugeriraju da kod generiran umjetnom inteligencijom može imati drugačiji profil grešaka od koda koji su napisali ljudi: uvjerljivo izgledajuća ali suptilno pogrešna logika, pouzdano generirano ali netočno rukovanje rubnim slučajevima ili kod koji prolazi površan pregled jer izgleda idiomatski i razumno, ali nije zapravo promišljen s istinskim razumijevanjem specifičnog konteksta sustava. Tretirajte to kao hipotezu vrijednu aktivnog testiranja prema vlastitim podacima o pobjeglim greškama (tema 5.1), označavajući greške prema tome je li izvorni kod bio znatno generiran umjetnom inteligencijom, umjesto pretpostavke da povijesni odnosi stope grešaka oko kojih je vaša organizacija izgradila svoje prakse kvalitete i dalje vrijede nepromijenjeni.

### Izričito ažurirajte svoju povelju o metrikama i proces upravljanja za ovaj pomak

Slijedeći disciplinu upravljanja iz teme 1.4, ne dopustite da se ovaj pomak dogodi vašem programu metrika pasivno. Izričito ponovno razmotrite svoju povelju o metrikama, imenujući koje metrike trebaju nove zaštitne ograde, koje trebaju povlačenje, a koje ostaju pouzdane, kao namjernu odluku upravljanja, a ne neispitano klizanje. Dokumentirajte obrazloženje, jer je to upravo vrsta definicijskog i kontekstualnog pomaka za koju tema 1.4 upozorava da se inače može dogoditi tiho i biti otkrivena tek mnogo kasnije.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Nastavak izvještavanja metrika iz razdoblja prije umjetne inteligencije nepromijenjeno | Bez poremećaja, poznato izvještavanje | Riskira slavljenje metrika koje su tiho prestale korelirati s vrijednošću |
| Puna provjera skupa metrika i namjerna revizija | Vraća pouzdano mjerenje | Traži stvaran analitički trud i upravljanje organizacijskom promjenom |
| Potpuno napuštanje metrika aktivnosti i izlaza | Izravno uklanja najizloženiji rizik | Gubi dio legitimno korisnog kontekstualnog signala (ograda teme 3.4) |
| Pooštravanje zaštitnih ograda bez pune provjere | Brže za provedbu | Može propustiti metrike čija je izloženost manje očita od najjasnijih slučajeva |

Središnja napetost je **kontinuitet mjerenja naspram valjanosti mjerenja**. Organizacije razumljivo preferiraju nastaviti izvještavati poznate metrike na poznate načine, jer promjena programa metrika ima stvaran organizacijski trošak i poremećaj. Ali nastavak izvještavanja metrike koja je tiho prestala mjeriti ono što je nekad mjerila gori je od poremećaja, to je aktivno pogrešno usmjeravanje. Riješite napetost tretiranjem ovoga kao upravo one vrste namjerne, dokumentirane promjene upravljanja koju opisuje tema 1.4, poremećajne kratkoročno ali nužne da metrike organizacije ostanu iskrene.

## Pitanja za raspravu s timom

1. **Bi li za svaku metriku na našoj nadzornoj ploči tim koji intenzivno koristi pomoć umjetne inteligencije ali ne proizvodi više stvarne vrijednosti pokazao poboljšano očitanje?** Prođite svoje metrike izričito s ovim testom; one koje ga ne prođu su vaši kandidati najvišeg prioriteta za revidirane zaštitne ograde ili povlačenje.

2. **Je li naša učestalost postavljanja ili volumen commitova porastao otkako smo usvojili asistenciju umjetne inteligencije pri kodiranju i jesmo li provjerili jesu li se stopa neuspjeha promjena ili stopa grešaka odgovarajuće pomaknule?** Izvucite stvarne uparene podatke umjesto pretpostavke pozitivnog ili negativnog ishoda.

3. **Drži li naš kapacitet pregleda koda korak s ikakvim povećanjem volumena koda uz pomoć umjetne inteligencije ili se dubina pregleda tiho nagriza pod povećanim pritiskom?** Provjerite metrike faze pregleda (tema 2.9) specifično za znakove pojačavanja rizika pečatiranja bez čitanja.

4. **Označavamo li greške prema tome je li izvorni kod bio znatno generiran umjetnom inteligencijom i, ako da, što ti podaci do sada pokazuju?** Ako to trenutno ne označavate, raspravite što bi trebalo da počnete, jer su ti podaci izravno relevantni za to vrijede li vaše povijesne pretpostavke o kvaliteti i dalje.

5. **Jesmo li namjerno ponovno razmotrili svoju povelju o metrikama (tema 1.4) u svjetlu ovog pomaka ili se naša mjerna praksa jednostavno nastavila nepromijenjena?** Ako je iskren odgovor ovo drugo, taj je jaz upravo ono što ova tema preporučuje zatvoriti prvo.

6. **Kako bi izgledalo da našu organizaciju ovaj pomak uhvati nespremnu, slaveći metriku koja je već prestala značiti ono što smo mislili da znači?** Taj konkretan, pomalo neugodan misaoni eksperiment pomaže motivirati provjeru koju ova tema preporučuje prije, a ne nakon, nego se taj scenarij zaista dogodi.

## Pogled po sektorima

**Startup.** Brzo usvajanje alata umjetne inteligencije je često i istinska konkurentska prednost, ali ista brzina koja usvajanje čini privlačnim čini neispitano klizanje metrika vjerojatnijim. Izgradite naviku provjere metrika ishoda (5. dio) uz sve dobitke učinkovitosti koje izvještavate od usvajanja umjetne inteligencije, umjesto izvještavanja samih poboljšanja brzine.

**Malo poduzeće.** Asistencija umjetne inteligencije pri kodiranju može znatno proširiti kapacitet malog tima, ali oduprite se iskušenju izvještavanja sirovih povećanja izlaza kao nedvosmislenog uspjeha bez provjere zaštitnih ograda kvalitete; mali tim ima manje kapaciteta za apsorbiranje neotkrivenog problema kvalitete od veće organizacije s više redundancije.

**Veliko poduzeće.** Razmjer ovog rizika ovdje se znatno pojačava, jer usvajanje umjetne inteligencije kroz desetke ili stotine timova istodobno može pomaknuti valjanost metrika u cijeloj organizaciji prije nego bilo koji pojedinačni tim lokalno primijeti obrazac. Provedite provjeru skupa metrika koju ova tema preporučuje na razini organizacije, a ne samo tim po tim, i ažurirajte upravljanje (tema 1.4) središnje i izričito.

**Vlada.** Organizacije javnog sektora često usvajaju novu tehnologiju opreznije, ali metrike i mjerila koja se koriste za procjenu vladinih tehnoloških programa često su preuzeti iz ili uspoređivani s industrijskim podacima privatnog sektora koji se i sami pomiču pod istim pritiskom. Izričito razumite koja su industrijska mjerila s kojima se uspoređujete pogođena ovim pomakom prije nego ih upotrijebite za postavljanje očekivanja ili procjenu učinka.

## Primjeri

**Veliko poduzeće.** Vodstvo inženjerstva jedne financijsko-tehnološke tvrtke primijetilo je da je učestalost postavljanja porasla gotovo 40% u dva kvartala nakon širokog usvajanja asistenta za kodiranje s umjetnom inteligencijom i isprva to izvijestilo kao jednostavnu pobjedu produktivnosti u prezentaciji upravi. Pažljivija naknadna analiza, potaknuta pitanjem skeptičnog člana uprave je li kvaliteta provjerena, pokazala je da je stopa neuspjeha promjena rasla gotovo u koraku s učestalošću postavljanja, potpuno poništavajući prividni dobitak kad je uparena metrika stabilnosti zaista ispitana. Revidirano izvještavanje tvrtke sada izričito predstavlja učestalost postavljanja i stopu neuspjeha promjena zajedno kad god se iznose tvrdnje o produktivnosti uz pomoć umjetne inteligencije, izbjegavajući raniju, zamalo javnu, zavaravajuću tvrdnju.

**Vlada.** IT odjel jedne državne vlade, pilotirajući asistenciju umjetne inteligencije pri kodiranju za podskup svojih inženjerskih timova, otkrio je da je sirovi izlaz koda po inženjeru znatno porastao, brojka koja je isprva povoljno citirana u internom pregledu pilota. Pomnija analiza, potaknuta uključivanjem smjernica ove knjige u okvir procjene odjela, ispitala je stopu pobjeglih grešaka za rad uz pomoć umjetne inteligencije naspram rada bez nje specifično i pronašla umjereno povišenu stopu grešaka u kohorti uz pomoć umjetne inteligencije, koncentriranu u rukovanju rubnim slučajevima za neobične okolnosti građana kojima alat umjetne inteligencije nije bio izložen tijekom treniranja. Taj nalaz nije zaustavio pilot, ali je doveo do specifičnog, ciljanog povećanja strogosti pregleda za promjene uz pomoć umjetne inteligencije koje diraju logiku rubnih slučajeva prava, rješavajući stvaran rizik koji sama metrika sirovog izlaza nikad ne bi otkrila.

## Poslovni argument: motivi, ROI i TCO

Povrat proaktivnog provođenja ove provjere je izbjegavanje javne sramote ili sramote pred upravom zbog izvještavanja metrike koja se pod provjerom pokaže kao da nije mjerila ništa stvarno, upravo scenarij koji je gornji primjer financijske tehnologije zamalo proizveo. Organizacija koja preduhitri ovaj pomak održava vjerodostojnost kod svojih dionika; ona koja bude uhvaćena kako izvještava praznu metriku plaća stvaran, i uvelike izbježiv, reputacijski trošak.

Ukupni trošak vlasništva je analitički trud provjere postojećeg skupa metrika, pooštravanja zaštitnih ograda i ažuriranja dokumentacije upravljanja, jednokratno, umjereno ulaganje u odnosu na trajni rizik nastavka izvještavanja metrika koje su tiho prestale mjeriti ono što tvrde da mjere. Taj je trošak i ponavljajući na nižoj razini, jer je ovaj pomak u tijeku, a ne jednokratan događaj, a povremena ponovna provjera kako se alati i obrasci usvajanja nastavljaju razvijati je razuman, trajan dodatak ritmu upravljanja metrikama.

## Anti-obrasci i zamke

- **Nastavak izvještavanja metrika aktivnosti iz razdoblja prije umjetne inteligencije nepromijenjeno i nekritički:** riskira slavljenje metrike koja je tiho prestala korelirati sa stvarnom vrijednošću.
- **Izvještavanje povećanja učestalosti postavljanja ili volumena izlaza bez uparene zaštitne ograde stabilnosti:** ponavlja upozorenje teme 2.10 sa znatno višim ulozima pod razvojem uz pomoć umjetne inteligencije.
- **Pretpostavljanje da kod generiran umjetnom inteligencijom nosi isti profil grešaka kao kod koji su napisali ljudi bez provjere:** neprovjerena pretpostavka koja može biti aktivno pogrešna.
- **Tiho nagrizanje dubine pregleda pod povećanim volumenom koda generiranog umjetnom inteligencijom:** rizik pečatiranja bez čitanja iz teme 2.9, pojačan.
- **Tretiranje ovog pomaka kao jednokratnog prilagođavanja umjesto trajne brige:** alati i obrasci njihova usvajanja nastavljaju se razvijati, a mjerna praksa mora održavati korak.
- **Uspoređivanje s industrijskim mjerilima bez razumijevanja jesu li se i sama mjerila pomaknula pod istim pritiskom:** riskira lažan osjećaj relativnog učinka.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike iz razdoblja prije umjetne inteligencije izvještavaju se nepromijenjeno, bez svijesti da je usvajanje umjetne inteligencije moglo utjecati na njihovu valjanost.
- **Razina 2, Razvoj:** Postoji neka svijest o pomaku, ali nije provedena sustavna provjera postojećeg skupa metrika.
- **Razina 3, Standardizacija:** Provedena je puna provjera skupa metrika, uz pooštrene zaštitne ograde i metrike dokumentirane kao pogođene ili otporne, u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Greške i ishodi kvalitete aktivno se označavaju i prate prema razini asistencije umjetne inteligencije da se testira, a ne pretpostavlja, vrijede li povijesni odnosi kvalitete organizacije i dalje.
- **Razina 5, Orkestracija:** Organizacija ima zrelu, trajnu praksu ponovnog preispitivanja svojih metrika kako se alati umjetne inteligencije i obrasci usvajanja nastavljaju razvijati i može pokazati specifične odluke upravljanja donesene proaktivno kao odgovor na ovaj pomak, a ne reaktivno nakon što se problem pojavio.

## Ideje za raspravu

1. Koje bi naše trenutne metrike najviše laskale timu koji intenzivno koristi pomoć umjetne inteligencije ali ne proizvodi više stvarne vrijednosti?
2. Je li naša učestalost postavljanja porasla otkako smo usvojili umjetnu inteligenciju i je li se stopa neuspjeha promjena pomaknula s njom?
3. Označavamo li ishode kvalitete prema razini asistencije umjetne inteligencije i što bi ti podaci pokazali?
4. Drži li naš kapacitet pregleda korak s ikakvim povećanjem volumena koda generiranog umjetnom inteligencijom?
5. S kojim se industrijskim mjerilom trenutno uspoređujemo i je li se i ono pomaknulo pod ovim pritiskom?

## Ključni zaključci

- Generativna umjetna inteligencija je **pomak paradigme u onome što nekoliko postojećih metrika mjeri**, a ne postupna promjena alata; neke metrike tiho su prestale značiti ono što su nekad značile.
- **Metrike aktivnosti i sirovog izlaza su najizloženije**; metrike ishoda (5. dio) razmjerno su otporne.
- **Pooštrite zaštitne ograde, posebno stopu neuspjeha promjena**, razmjerno usvajanju razvoja uz pomoć umjetne inteligencije.
- **Testirajte, ne pretpostavljajte, nosi li kod generiran umjetnom inteligencijom drugačiji profil grešaka** od koda koji su napisali ljudi, koristeći označene podatke o pobjeglim greškama.
- Tretirajte ovo kao **trajnu, a ne jednokratnu brigu upravljanja** (tema 1.4), jer se alati i obrasci njihova usvajanja nastavljaju razvijati.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (temelj mjerenja utemeljenog na ishodima za koji ova tema tvrdi da postaje važniji, a ne manje važan, pod ovim pomakom).
- Istraživanje GitHuba o programiranju u paru s umjetnom inteligencijom i produktivnosti programera (industrijsko istraživanje mjerljivih učinaka razvoja uz pomoć umjetne inteligencije).
- Program Google Cloud DevOps Research and Assessment, [dora.dev](https://dora.dev/) (trajno istraživanje State of DevOps koje posljednjih godina uključuje nalaze o usvajanju umjetne inteligencije).
- *The Tyranny of Metrics*, autor Jerry Z. Muller (opći argument za skepticizam prema metrikama temeljenim na volumenu, izravno relevantan kako izlaz postaje jeftin).
