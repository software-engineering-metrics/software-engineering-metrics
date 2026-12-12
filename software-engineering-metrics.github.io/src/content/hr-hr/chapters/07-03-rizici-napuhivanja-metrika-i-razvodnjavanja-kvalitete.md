# 7.3 Rizici napuhivanja metrika i razvodnjavanja kvalitete

## Pregled i motivacija

Ova tema izravno i specifično imenuje dva načina otkaza za koje je tema 7.1 upozorila da se cijeli okvir ove knjige mora od njih braniti kako razvoj uz pomoć umjetne inteligencije postaje standardna praksa: **napuhivanje metrika**, brojevi koji rastu bez odgovarajuće stvarne vrijednosti, i **razvodnjavanje kvalitete**, postupno nagrizanje kvalitete koda koje nadmašuje trenutnu sposobnost industrije da ga otkrije kroz postojeće prakse pregleda i testiranja. To nisu nove kategorije rizika koje ova knjiga već nije imenovala, napuhivanje metrika je Goodhartov zakon iz teme 1.2 i igranje supstitucijom iz teme 1.2 primijenjeni u velikom opsegu, a razvodnjavanje kvalitete je jaz učinkovitosti pokrivenosti iz teme 4.2 i briga o pobjeglim greškama iz teme 5.1, oboje pojačano. Novo je brzina i opseg kojim generativna umjetna inteligencija može proizvesti oba načina otkaza istodobno, brže nego što su zaštitne ograde većine organizacija bile osmišljene da ih uhvate.

Specifičan mehanizam kojim se ova tema bavi je suptilan: kod generiran umjetnom inteligencijom vrlo često izgleda ispravno. Slijedi poznate idiome, koristi uvjerljiva imena varijabli i prolazi površno čitanje daleko pouzdanije od istinski nemarnog koda koji su napisali ljudi, upravo jer je treniran na golemom korpusu koda koji je izgledao ispravno. To otežava ljudskom recenzentu hvatanje grešaka u kodu generiranom umjetnom inteligencijom kroz vrstu pregleda prepoznavanja obrazaca, izgleda li ovo ispravno, koja hvata mnoge greške koje su uveli ljudi, jer je verzija generirana umjetnom inteligencijom, u statističkom smislu, specifično optimizirana da izgleda ispravno bez obzira jest li zaista.

Za velike timove rizici ove teme pojačavaju se s opsegom na način koji bi trebao zabrinuti poduzeća i vladine organizacije posebno: napuhivanje metrika kroz desetke timova istodobno može proizvesti lažan signal poboljšane produktivnosti u cijeloj organizaciji koji traži znatno vrijeme i analizu da se poništi, točno kako je pokazao primjer financijske tehnologije iz teme 7.1. Razvodnjavanje kvalitete koje nadmašuje sposobnost otkrivanja još je ozbiljnije u reguliranim, sigurnosno kritičnim ili kontekstima javnog povjerenja, gdje trošak neotkrivene greške koja dosegne produkciju nosi posljedice daleko izvan neposredne inženjerske brige.

## Ključna načela

- **Napuhivanje metrika i razvodnjavanje kvalitete su pojačane verzije rizika koje je ova knjiga već imenovala**, a ne posve nove kategorije; postojeće zaštitne ograde i dalje vrijede, ali moraju raditi jače.
- **Kvaliteta "izgleda ispravno" koda generiranog umjetnom inteligencijom specifično otežava ljudskom pregledu prepoznavanjem obrazaca hvatanje suptilnih grešaka.** To je različit rizik od običnih ljudskih pogrešaka.
- **Brzina ovog pomaka može nadmašiti sposobnost organizacije da prilagodi svoje zaštitne ograde**, stvarajući istinski, vremenski ograničen prozor izloženosti.
- **Postojeće metrike kvalitete (4. dio) ostaju vrijedne ali će možda trebati rekalibraciju**, a ne zamjenu, u svjetlu ovog novog profila rizika.
- **Sama sposobnost otkrivanja traži namjerno ulaganje**, jer su prakse pregleda i testiranja koje ova knjiga pokriva osmišljene prije nego je ovaj specifičan rizik postojao u ovom opsegu.

## Preporuke

### Rekalibrirajte pragove stope neuspjeha promjena i pobjeglih grešaka za rad s mnogo umjetne inteligencije

Gdje je tim ili područje koda intenzivno usvojilo asistenciju umjetne inteligencije, primijenite praćenje ponderirano ozbiljnošću iz tema 2.10 i 5.1 s pojačanom osjetljivošću, barem dok vaša organizacija ne izgradi dovoljno dokaza (tema 7.2) da zna vrijedi li povijesni odnos između tih metrika i stvarnog rizika nepromijenjen za rad uz pomoć umjetne inteligencije specifično. Tretirajte tu rekalibraciju kao privremeno držanje za prikupljanje dokaza, a ne trajnu, neispitanu pretpostavku u bilo kojem smjeru.

### Uložite specifično u sposobnost otkrivanja koja se opire problemu "izgleda ispravno"

Tradicionalni pregled koda, koji se jako oslanja na prepoznavanje obrasca recenzenta za ono što izgleda ispravno, specifično je oslabljen protiv uvjerljivo izgledajućeg ali suptilno netočnog koda generiranog umjetnom inteligencijom. Uložite razmjerno više u metode otkrivanja koje se ne oslanjaju na vizualno prepoznavanje obrazaca: [mutacijsko testiranje](https://en.wikipedia.org/wiki/Mutation_testing) (tema 4.2), koje testira stvarno ponašanje, a ne izgled, i testiranje temeljeno na svojstvima ili invarijantama, koje provjerava logičku ispravnost, a ne površnu uvjerljivost, oboje postaju nesrazmjerno vrjednije upravo zbog ovog pomaka.

### Pazite na napuhivanje metrika kroz cijeli cjevovod isporuke, a ne samo u točki generiranja koda

Napuhivanje metrika iz razvoja uz pomoć umjetne inteligencije nije ograničeno na fazu kodiranja; može se proširiti kroz cijeli lanac cycle timea (tema 2.6): veći volumen pull requestova generiranih umjetnom inteligencijom može napuhati metrike protoka pull requestova (tema 2.9) čak i dok koristan signal koji je ta metrika izvorno trebala uhvatiti, istinski protok tima, ostaje ravan ili čak pada kad se teret pregleda i trošak ispravljanja ispravno uračunaju. Provjerite cijeli svoj skup metrika za taj obrazac širenja, a ne samo najočitije, izravno metrike uz umjetnu inteligenciju.

### Izgradite izričit, vremenski ograničen plan rekalibracije umjesto trajnog držanja sumnjičavosti

Pojačan nadzor koji ova tema preporučuje primjeren je tijekom aktivnog razdoblja usvajanja i nesigurnosti, ali ne bi smio postati trajan, neispitan namet na rad uz pomoć umjetne inteligencije unedogled. Kako vaša organizacija gradi stvarne dokaze kroz disciplinu mjerenja iz teme 7.2, revidirajte pragove i zaštitne ograde na temelju onoga što dokazi zaista pokazuju, dodatno pooštravajući gdje je rizik potvrđen, opuštajući gdje nije, umjesto ili potpunog ignoriranja rizika ili tretiranja svakog dijela koda uz pomoć umjetne inteligencije trajnom, nediferenciranom sumnjom bez obzira na nakupljajuće dokaze.

### Priopćite taj rizik transparentno umjesto da ga tretirate kao razlog za otpor usvajanju umjetne inteligencije

Uokvirite smjernice ove teme kao upravljanje rizikom za istinski vrijednu novu sposobnost, a ne kao argument protiv razvoja uz pomoć umjetne inteligencije općenito. Organizacija koja jasno priopćava ove specifične, imenovane rizike i gradi razmjerne zaštitne ograde protiv njih, točno kako ova knjiga preporučuje za svaku drugu metriku i tehniku koju pokriva, usvaja asistenciju umjetne inteligencije sigurnije i održivije od one koja ili ignorira rizik ili ga tretira kao razlog za opći otpor istinski korisnom skupu alata.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez rekalibracije, tretiranje rada uz pomoć umjetne inteligencije identično kodu koji su napisali ljudi | Jednostavno, bez promjene procesa | Propušta specifičan, dokazima sugeriran povišen profil rizika |
| Opći, trajan pojačan nadzor svog koda uz pomoć umjetne inteligencije | Maksimizira kratkoročno smanjenje rizika | Neodrživ namet na istinski vrijednu sposobnost; ignorira nakupljajuće dokaze |
| Vremenski ograničena rekalibracija vođena dokazima | Balansira upravljanje rizikom s održivim usvajanjem | Traži trajnu disciplinu mjerenja (tema 7.2) da se zna kad opustiti nadzor |
| Ulaganje u metode otkrivanja otporne na greške "izgleda ispravno" | Izravno i trajno rješava specifičan novi rizik | Traži početno ulaganje u infrastrukturu mutacijskog testiranja i testiranja temeljenog na svojstvima |

Središnja napetost je **opreznost naspram brzine usvajanja**. Pretjerana, trajna opreznost troši velik dio istinske vrijednosti razvoja uz pomoć umjetne inteligencije; nedovoljna opreznost riskira napuhivanje metrika i razvodnjavanje kvalitete koje ova tema imenuje, potencijalno u znatnom opsegu prije otkrivanja. Riješite napetost vremenski ograničenim pristupom vođenim dokazima koji ova tema preporučuje: pojačan nadzor sada, kalibriran prema dolje ili gore kako se nakupljaju stvarni dokazi iz discipline mjerenja teme 7.2, umjesto ili trajne opće politike ili neispitane pretpostavke da se ništa nije promijenilo.

## Pitanja za raspravu s timom

1. **Jesmo li rekalibrirali pragove stope neuspjeha promjena ili pobjeglih grešaka za rad s mnogo umjetne inteligencije ili primjenjujemo pragove iz razdoblja prije umjetne inteligencije nepromijenjeno?** Ako su nepromijenjeni, raspravite odražava li to namjernu odluku utemeljenu na dokazima ili jednostavno odsutnost pažnje prema pitanju.

2. **Imamo li metode otkrivanja, poput mutacijskog testiranja, koje se ne oslanjaju na vizualno prepoznavanje obrazaca recenzenta ili je naš proces pregleda potpuno ovisan o ljudskim očima koje procjenjuju "izgleda li kod ispravno"?** To je specifična ranjivost koju ova tema identificira; iskreno procijenite svoju trenutnu sposobnost otkrivanja prema njoj.

3. **Je li se napuhivanje metrika proširilo izvan faze kodiranja u naše metrike pull requestova ili postavljanja i bismo li to trenutno primijetili?** Prođite svoj cijeli lanac cycle timea tražeći taj obrazac širenja, a ne samo najočitiju točku podrijetla.

4. **Temelji li se naš trenutni pojačan nadzor koda uz pomoć umjetne inteligencije, ako ga ima, na nakupljenim dokazima ili je neispitana, neograničena zadana postavka koja se nikad nije preispitala?** Raspravite koji bi se dokazi morali nakupiti prije nego biste razmotrili opuštanje ili dodatno pooštravanje trenutnih zaštitnih ograda.

5. **Kako priopćavamo rizike ove teme interno: kao razlog za opreznost i razmjerne zaštitne ograde ili kao implicitan argument protiv usvajanja umjetne inteligencije općenito?** Budite iskreni o tome kako taj razgovor zaista stiže do vašeg tima, jer poruka primljena kao opći otpor rijetko proizvodi razmjeran odgovor utemeljen na dokazima koji ova tema preporučuje.

6. **Kako bi izgledalo da naša organizacija otkrije, tek nakon znatnog opsega, da su se i napuhivanje metrika i razvodnjavanje kvalitete događali istodobno i neotkriveno?** Taj konkretan, pomalo neugodan scenarij vrijedno je izričito imenovati kao specifičan neuspjeh koji su zaštitne ograde ove teme izgrađene spriječiti.

## Pogled po sektorima

**Startup.** Brzo usvajanje uz ograničen kapacitet pregleda čini rizike ove teme posebno akutnima za mali tim; problem otkrivanja "izgleda ispravno" teže je uhvatiti s manje, manje specijaliziranih recenzenata. Uložite rano barem u lagano mutacijsko testiranje na svojim najkritičnijim putovima koda, čak i ako sveobuhvatna pokrivenost još nije izvediva.

**Malo poduzeće.** Formalni procesi rekalibracije vjerojatno su nepotrebni na ovoj razini, ali jednostavna, izričita svijest da kod generiran umjetnom inteligencijom zaslužuje nešto skeptičnije čitanje nego inače, specifično jer teži izgledati pouzdanije ispravno nego što možda jest, ne košta ništa i izravno rješava središnju brigu ove teme.

**Veliko poduzeće.** I napuhivanje metrika i razvodnjavanje kvalitete znatno se pojačavaju s opsegom, jer je lažan signal ili neotkriven problem kvalitete kroz desetke timova istodobno daleko posljedičniji i teži za poništiti od istog problema u jednom timu. Uložite namjerno u nadogradnju sposobnosti otkrivanja u cijeloj organizaciji (infrastruktura mutacijskog testiranja, usvajanje testiranja temeljenog na svojstvima) i u vremenski ograničenu disciplinu rekalibracije koju ova tema preporučuje, praćenu središnje.

**Vlada.** Posljedice neotkrivenog razvodnjavanja kvalitete posebno su ozbiljne u reguliranim, sigurnosno kritičnim ili kontekstima javnog povjerenja uobičajenim u vladinim sustavima. Primijenite pojačan nadzor vođen dokazima specifično na promjene uz pomoć umjetne inteligencije u putovima koda visokih posljedica (logika ponderiranja izloženosti i iskoristivosti iz teme 6.4 primjenjuje se slično ovdje) i budite spremni pokazati revizoru ili nadzornom tijelu točno kakva sposobnost otkrivanja protiv ovog specifičnog rizika postoji.

## Primjeri

**Veliko poduzeće.** Inženjerski tim za obradu odšteta jednog osiguravatelja široko je usvojio asistenciju umjetne inteligencije pri kodiranju i šest mjeseci kasnije primijetio postupan ali mjerljiv porast pobjeglih grešaka specifično u složenoj uvjetnoj logici, vrsti koda gdje je suptilno pogrešno rukovanje rubnim slučajevima i najlakše alatima umjetne inteligencije generirati uvjerljivo i najteže recenzentu uhvatiti samim pregledom. Istraga je potvrdila obrazac "izgleda ispravno" koji ova tema opisuje: neispravan kod dosljedno je koristio idiomatske, poznato izgledajuće obrasce koji su prošli pregled bez poticanja one vrste pomnog ispitivanja koju bi dobio očito neobičan ili nespretan dio koda koji su napisali ljudi. Odgovor tima usmjerio je mutacijsko testiranje specifično na složenu uvjetnu logiku u cijeloj tvrtki, metodu otkrivanja otpornu na problem površne uvjerljivosti, i izmjerio znatno smanjenje te specifične kategorije grešaka unutar dva kvartala.

**Vlada.** Porezna uprava koja je pilotirala razvoj uz pomoć umjetne inteligencije za podskup svog održavanja mehanizma za izračun ugradila je od početka disciplinu vremenski ograničene rekalibracije koju ova tema preporučuje, postavljajući izričito šestomjesečno razdoblje prikupljanja dokaza s pojačanim zahtjevima pregleda za promjene uz pomoć umjetne inteligencije specifično u logici izračuna. Prikupljeni dokazi nisu pokazali statistički značajnu razliku u stopi grešaka za dobro opsegom ograničene, uske promjene, ali su potvrdili povišen rizik za šire, arhitekturno značajnije promjene uz pomoć umjetne inteligencije. Rezultirajuća politika agencije opustila je pojačan nadzor za kategoriju uskih promjena dok ga je zadržala i čak pojačala za arhitekturno značajne promjene, razmjeran ishod utemeljen na dokazima koji ne bi proizveo nijedan ekstrem, ni "bez rekalibracije" ni "opći trajni nadzor".

## Poslovni argument: motivi, ROI i TCO

Povrat namjernog čuvanja od napuhivanja metrika i razvodnjavanja kvalitete je izbjegavanje upravo scenarija koji pokazuje gornji primjer osiguravatelja: neotkriven, postupno složen problem kvalitete koji košta daleko više za otkriti i otkloniti naknadno nego što bi proaktivno koštalo ulaganje u otkrivanje, infrastruktura mutacijskog testiranja specifično ciljana na kod najvišeg rizika.

Ukupni trošak vlasništva uključuje ulaganje u sposobnost otkrivanja koje ova tema preporučuje i trajnu disciplinu rekalibracije utemeljene na dokazima umjesto bilo kojeg ekstrema, trajne sumnjičavosti ili trajne nepažnje. Taj je trošak skroman i vremenski ograničen u usporedbi s rizikom da značajan, povećan problem kvalitete ostane neotkriven upravo zato što je, prirodom načina na koji ti alati generiraju kod, bio osmišljen da izgleda ispravno procesima pregleda koje je organizacija već imala.

## Anti-obrasci i zamke

- **Primjena pragova i metoda otkrivanja iz razdoblja prije umjetne inteligencije nepromijenjeno:** propušta specifičan, dokazima sugeriran povišen profil rizika.
- **Potpuno oslanjanje na pregled ljudskim prepoznavanjem obrazaca za kod generiran umjetnom inteligencijom:** specifično ranjivo na problem "izgleda ispravno" koji ova tema identificira.
- **Propuštanje širenja napuhivanja metrika izvan točke generiranja koda:** lažan signal može se neotkriven proširiti kroz cijeli cjevovod isporuke.
- **Trajan, neispitan opći nadzor bez rekalibracije utemeljene na dokazima:** neodrživo troši velik dio istinske vrijednosti razvoja uz pomoć umjetne inteligencije.
- **Priopćavanje rizika ove teme kao općeg otpora usvajanju umjetne inteligencije umjesto razmjernog upravljanja rizikom:** potkopava i sigurnost i usvajanje.
- **Bez ulaganja u sposobnost otkrivanja specifično ciljanog na ovaj novi profil rizika:** ostavlja organizaciju ovisnom o metodama pregleda za koje je ova tema pokazala da su specifično oslabljene protiv njega.

## Model zrelosti

- **Razina 1, Pokretanje:** Nema svijesti o riziku napuhivanja metrika ili razvodnjavanja kvalitete specifičnom za razvoj uz pomoć umjetne inteligencije; postojeće zaštitne ograde i metode otkrivanja primjenjuju se nepromijenjeno.
- **Razina 2, Razvoj:** Postoji neka svijest, ali je rekalibracija ad hoc a ulaganje u sposobnost otkrivanja specifično za ovaj rizik nije napravljeno.
- **Razina 3, Standardizacija:** Rekalibrirani pragovi i metode otkrivanja otporne na problem "izgleda ispravno" (mutacijsko testiranje i testiranje temeljeno na svojstvima) dosljedno se primjenjuju na rad uz pomoć umjetne inteligencije.
- **Razina 4, Upravljanje:** Vremenski ograničena disciplina rekalibracije vođena dokazima aktivno prilagođava nadzor na temelju nakupljenih podataka, a širenje napuhivanja metrika aktivno se prati kroz cijeli cjevovod.
- **Razina 5, Orkestracija:** Organizacija ima zreo, razmjeran, kontinuirano razvijan stav upravljanja rizikom prema razvoju uz pomoć umjetne inteligencije, priopćen transparentno, koji niti troši njegovu vrijednost pretjeranom opreznošću niti izlaže organizaciju neotkrivenom razvodnjavanju kvalitete.

## Ideje za raspravu

1. Jesmo li vidjeli ikakve rane dokaze obrasca grešaka "izgleda ispravno" u vlastitom kodu uz pomoć umjetne inteligencije?
2. Koja bi metoda otkrivanja najizravnije riješila specifičan rizik ove teme za nas?
3. Je li se napuhivanje metrika iz asistencije umjetne inteligencije proširilo u neku od naših metrika nizvodnog cjevovoda?
4. Je li naš trenutni nadzor koda uz pomoć umjetne inteligencije utemeljen na dokazima ili neispitana zadana postavka?
5. Kako naš tim zaista prima smjernice ove teme: kao upravljanje rizikom ili kao otpor usvajanju umjetne inteligencije?

## Ključni zaključci

- Napuhivanje metrika i razvodnjavanje kvalitete su **pojačane verzije rizika koje ova knjiga već imenuje**, koje traže da postojeće zaštitne ograde rade jače, a ne potpuno nove okvire.
- Sklonost koda generiranog umjetnom inteligencijom da **"izgleda ispravno"** specifično slabi tradicionalni pregled koda ljudskim prepoznavanjem obrazaca.
- Uložite u **metode otkrivanja otporne na površnu uvjerljivost**, posebno mutacijsko testiranje i testiranje temeljeno na svojstvima.
- Primijenite **vremenski ograničeno držanje rekalibracije vođeno dokazima**, a ne trajnu opću sumnjičavost ni trajno neispitano povjerenje.
- **Priopćite taj rizik kao razmjerno upravljanje rizikom**, a ne kao argument protiv usvajanja umjetne inteligencije, da podržite i sigurnost i održivu uporabu.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (disciplina uparene brzine i stabilnosti koju ova tema primjenjuje na novu kategoriju rizika).
- Jia, Yue i Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): metoda otkrivanja za koju ova tema tvrdi da postaje nesrazmjerno vrijedna.
- Istraživanje GitHuba o programiranju u paru s umjetnom inteligencijom i produktivnosti programera (industrijski podaci o ishodima i riziku razvoja uz pomoć umjetne inteligencije).
- *The Tyranny of Metrics*, autor Jerry Z. Muller (fiksacija na metrike i rizik igranja, izravno relevantno za brigu o napuhivanju metrika koju ova tema imenuje).
