# 8.3 Uvođenje metrika bez stvaranja straha

## Pregled i motivacija

Ova tema je, u stvarnom smislu, praktičan vrhunac svega što je ova knjiga tvrdila otkako je tema 1.2 uvela Goodhartov zakon: program metrika uveden loše, na način koji izaziva strah umjesto povjerenja, jamči upravo ono ponašanje igranja na koje je upozorila svaka sljedeća tema, bez obzira na to koliko je pažljivo oblikovana svaka pojedina metrika. Organizacija može dobro riješiti svaki tehnički detalj, iskrenu vizualizaciju, uparivanje zaštitnih ograda, pažljivo upravljanje, a ipak proizvesti pokvaren, nepouzdan program metrika ako samo uvođenje uči inženjere da ti brojevi postoje da bi ih procjenjivali, a ne da bi im pomogli.

Mehanizam je ovdje jednostavan i dobro dokumentiran kroz istraživanja organizacijskog ponašanja koja je ova knjiga citirala u cijelosti: ljudi koji se boje da će se metrika upotrijebiti protiv njih, potkopavajući [psihološku sigurnost](https://en.wikipedia.org/wiki/Psychological_safety), reagiraju točno kako tema 1.2 predviđa, optimiziraju broj, a ne stvarnost iza njega, jer je poticaj da se zaštite neposredan i osoban dok je šteta za organizacijsko učenje raspršena i odgođena. To nije neuspjeh individualnog karaktera; to je racionalan odgovor na stvarnu prijetnju, a jedini trajan popravak je uklanjanje prijetnje, a ne traženje od ljudi da se ponašaju iskrenije usprkos njoj.

Za velike timove smjernice ove teme najakutnije su važne u trenutku početnog uvođenja, kad povjerenje još nije uspostavljeno ni u jednom smjeru a prvi dojmovi postavljaju trajna očekivanja. Poduzeća koja uvode novi program metrika za cijelu organizaciju riskiraju da jedan loše vođen rani incident, metrike jednog tima korištene kažnjavajuće, otruje povjerenje kroz cijelo uvođenje; vladine organizacije, koje često uvode programe metrika u kontekstu postojećih sindikalnih zaštita, kulture državne službe ili povijesnog nepovjerenja prema inicijativama mjerenja, trebaju smjernice ove teme primijenjene s posebnom pažnjom i strpljenjem.

## Ključna načela

- **Strah kvari podatke brže i temeljitije od bilo kojeg tehničkog nedostatka u oblikovanju metrike.** Savršeno oblikovana metrika loše uvedena i dalje se igra.
- **Povjerenje se uspostavlja pokazanom, dosljednom nekažnjavajućom uporabom, a ne samom izjavom politike.** Djela kroz više ciklusa grade povjerenje; same riječi ne.
- **Rani incidenti uvođenja postavljaju trajna očekivanja.** Prvih nekoliko puta kad metrika dotakne nešto posljedično određuje kako će se cijeli program percipirati ubuduće.
- **Transparentnost o svrsi i postupku smanjuje strah više od samog umirivanja.** Ljudi vjeruju onome što mogu vidjeti i razumjeti, a ne samo onome što im se kaže.
- **Ovo je trajna organizacijska disciplina, a ne jednokratna objava uvođenja.** Strah se može postupno vratiti čak i nakon istinski pouzdanog početka.

## Preporuke

### Izričito priopćite svrhu i ne-ciljeve, prije uvođenja, a ne nakon što se pojave zabrinutosti

Slijedeći disciplinu povelje o metrikama iz teme 1.4, priopćite svrhu novog programa metrika i, ključno, njegove izričite ne-ciljeve (nikad se ne koristi za vrednovanje učinka pojedinaca bez zasebno, jasno otkrivene politike, prema temi 1.1) prije pokretanja, a ne reaktivno nakon što su se inženjeri već počeli brinuti. Proaktivna, unaprijed dana transparentnost o tome za što metrika nije namijenjena sprječava tjeskobno nagađanje koje inače ispunjava prazninu i oblikuje rane, teško poništive dojmove.

### Uključite ljude koji se mjere u proces oblikovanja

Inženjeri koji pomažu oblikovati metrike koje će opisivati njihov vlastiti rad daleko se manje boje ili zamjeraju tim metrikama od onih kojima je sustav nametnut bez ikakva doprinosa. Izravno uključite predstavnike timova u odabir koje će se metrike pratiti, kako će se vizualizirati i koje zaštitne ograde vrijede, slijedeći dosljedan naglasak ove knjige na vlasništvu na razini tima (tema 1.4), a ne čisto odozgo nametnut mandat.

### Počnite samo dijagnostičkom uporabom i dokažite je kroz više ciklusa prije nego se uopće razmotri evaluativna uporaba

Izravno slijedeći razliku dijagnostičko-naspram-evaluativno iz teme 1.1: počnite novi program metrika u čisto dijagnostičkom načinu, koristeći ga samo za razumijevanje i poboljšanje sustava, bez ikakve veze s vrednovanjem pojedinaca ili tima, i održavajte tu disciplinu vidljivo kroz nekoliko ciklusa izvještavanja prije nego se razgovor o široj uporabi uopće počne. Povjerenje izgrađeno na taj način, kroz pokazanu suzdržanost kroz vrijeme, daleko je trajnije od povjerenja proglašenog dokumentom politike.

### Odmah i vidljivo odgovorite na prvi loše vođen incident

Ako se metrika zloupotrijebi kažnjavajuće, čak i jednom, čak i neformalno, riješite to odmah, vidljivo i izravno, umjesto da to tiho prođe. Odgovor organizacije na njezin prvi incident lošeg postupanja nesrazmjerno je važan za oblikovanje povjerenja cijelog tima ili organizacije u cijeli program ubuduće; brz, transparentan ispravak signalizira istinsku predanost navedenoj nekažnjavajućoj svrsi, dok šutnja ili tiha, nerješavana iznimka potvrđuje upravo strah koji pokreće ponašanje igranja.

### Učinite rizik igranja zajedničkim, transparentnim razgovorom, a ne skrivenom brigom uprave

Umjesto tretiranja rizika igranja kao nečega oko čega vodstvo brine privatno, otvoreno podijelite logiku uparivanja zaštitnih ograda iz teme 1.2 s timovima koji se mjere: izravno objasnite zašto specifična zaštitna ograda postoji, koji obrazac igranja je osmišljena uhvatiti i pozovite doprinos samog tima o tome je li zaštitna ograda dobro oblikovana. Ta transparentnost, uokvirujući cijeli tim kao partnere u sprječavanju igranja, a ne subjekte koji se promatraju zbog njega, gradi temeljno drugačiji odnos s programom metrika od sustava koji tiho nadzire igranje odozgo a da o riziku nikad otvoreno ne razgovara.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Mandat odozgo uz minimalno uključivanje tima | Brzo uvođenje, dosljedno oblikovanje | Visok rizik igranja potaknutog strahom i nisko povjerenje od početka |
| Uvođenje uz uključenost tima i zajedničko oblikovanje | Gradi istinsko povjerenje i podršku, niži rizik igranja | Sporije uvođenje, traži više truda koordinacije |
| Trenutna evaluativna uporaba od prvog dana | Djeluje učinkovito, brzo povezuje metrike s posljedicama | Izaziva maksimalan strah i rizik igranja prije nego je ikakvo povjerenje uspostavljeno |
| Produženo razdoblje dokazivanja samo dijagnostičke uporabe prije ikakve evaluativne uporabe | Gradi trajno povjerenje utemeljeno na dokazima | Sporije ostvarivanje bilo kojeg evaluativnog slučaja uporabe koji vodstvo možda na kraju želi |

Središnja napetost je **brzina uvođenja naspram izgradnje povjerenja**. Brzo uvođenje odozgo pokreće program metrika brzo, ali uz stvaran rizik izazivanja upravo straha i igranja na koje ova knjiga upozorava od svoje uvodne teme; sporije uvođenje s uključenošću tima i dijagnostikom na prvom mjestu traje dulje, ali gradi trajno povjerenje koje dobivene podatke čini vrijednima prikupljanja uopće. Riješite napetost čvrsto u korist izgradnje povjerenja, jer program metrika koji se brzo pokrene ali proizvodi igrane, nepouzdane podatke je, u stvarnom smislu, postigao ništa za što se ova knjiga zalaže, koliko god brzo bio uveden.

## Pitanja za raspravu s timom

1. **Jesu li svrha i izričiti ne-ciljevi našeg trenutnog programa metrika priopćeni prije uvođenja ili su inženjeri najprije saznali za njega a tek kasnije čuli umirivanje o načinu njegove uporabe?** Ako je umirivanje došlo reaktivno umjesto proaktivno, taj je redoslijed sam možda već negativno oblikovao rano povjerenje, vrijedno iskreno imenovati.

2. **Jesu li ljudi koji se mjere bili uključeni u oblikovanje metrika koje opisuju njihov vlastiti rad ili je sustav nametnut bez doprinosa?** Procijenite svoj stvarni proces uvođenja prema tom specifičnom testu, jer uključenost je važna neovisno o tome koliko je dobro ispalo dobiveno oblikovanje metrike.

3. **Je li naš program metrika održao istinski samo dijagnostičku uporabu kroz više ciklusa izvještavanja ili se evaluativna uporaba uvukla ranije nego bi preporučilo uvođenje koje gradi povjerenje?** Iskreno pratite stvarnu povijest; odstupanje ovdje često se događa postupno i neformalno, a ne kroz jednu izričitu promjenu politike.

4. **Je li se metrika ikad zloupotrijebila kažnjavajuće, čak i jednom, čak i neformalno, i kako je organizacija odgovorila?** Ako se to dogodilo, iskreno procijenite je li odgovor bio brz i vidljiv ili tih i nerješavan, jer je taj odgovor oblikovao povjerenje u cijeli program daleko više od izvornog incidenta.

5. **Razumiju li timovi koji se mjere zašto svaka zaštitna ograda postoji ili logika sprječavanja igranja ostaje privatna briga uprave o kojoj im se nikad izravno ne govori?** Raspravite je li obrazloženje zaštitnih ograda vaše organizacije (tema 1.2) zaista transparentno podijeljeno ili je ostalo neizrečeno razmatranje dizajna iza kulisa.

6. **Kad bismo svoje uvođenje metrika počeli iznova danas, primjenjujući smjernice ove teme u cijelosti, koliko bi se proces razlikovao od onoga što se zapravo dogodilo?** Taj retrospektivni misaoni eksperiment često otkriva specifična, imenovana mjesta gdje je izgradnja povjerenja skraćena pod vremenskim pritiskom, vrijedna učenja čak i ako se izvorno uvođenje ne može poništiti.

## Pogled po sektorima

**Startup.** Povjerenje je na ovoj razini često lakše uspostaviti, jer izravan svakodnevni razgovor prirodno pruža transparentnost koju ova tema preporučuje. Rizik je preskakanje namjernog priopćavanja svrhe i ne-ciljeva jednostavno jer se čini nepotrebnim u malom, bliskom timu, pretpostavka koja se može tiho raspasti kako tim raste i novi zaposlenici dolaze bez istog zajedničkog konteksta.

**Malo poduzeće.** Jednostavan, izravan razgovor o tome zašto se nova metrika uvodi i za što će se a za što neće koristiti, održan prije uvođenja, a ne nakon što se zabrinutosti pojave, hvata većinu vrijednosti ove teme bez potrebe za formalnim procesom u ovom opsegu.

**Veliko poduzeće.** Opseg i bezličnost velike organizacije čine smjernice ove teme i težima za dobro izvršiti i kritičnijima da se ispravno provedu, jer jedan loše vođen incident može otrovati povjerenje kroz desetke timova koji za njega čuju iz druge ruke umjesto da ga izravno dožive. Namjerno uložite u produženo razdoblje dokazivanja s dijagnostikom na prvom mjestu koje ova tema preporučuje i uspostavite jasan, brz, vidljiv protokol odgovora za svaki incident zloupotrebe metrike prije nego se jedan dogodi.

**Vlada.** Organizacije javnog sektora često uvode programe metrika u kontekstu postojećih sindikalnih zaštita, ustaljene kulture državne službe i, u nekim slučajevima, povijesnog nepovjerenja prema inicijativama mjerenja vezanim uz prošle kontroverze upravljanja učinkom. Primijenite smjernice ove teme s posebnim strpljenjem i formalnošću, potencijalno uključujući doprinos sindikata ili predstavnika osoblja izravno u proces oblikovanja, i očekujte da će vremenski okvir izgradnje povjerenja biti istinski duži nego u tipičnom kontekstu privatnog sektora.

## Primjeri

**Veliko poduzeće.** Početno uvođenje sveobuhvatne inženjerske nadzorne ploče metrika jedne softverske tvrtke, u potpunosti oblikovane od središnjeg tima platforme bez doprinosa timova, naišlo je na široko, tiho protivljenje: inženjeri kroz organizaciju počeli su neformalno igrati vlastite prijavljene brojeve unutar tjedana, točno kako tema 1.2 predviđa za sustav metrika kojem se ne vjeruje, nametnut odozgo. Ponovno pokretanje šest mjeseci kasnije, ovaj put uz izravno uključivanje predstavnika timova u odabir metrika i oblikovanje zaštitnih ograda te izričitu obvezu, a zatim istinsko održavanje, šestomjesečnog razdoblja samo dijagnostike prije ikakvog razgovora o široj uporabi, proizvelo je mjerljivo pouzdanije podatke unutar godine: interna revizija koja je uspoređivala samoprijavljene i instrumentacijom cjevovoda izmjerene brojeve postavljanja pokazala je da se jaz između to dvoje znatno smanjio u usporedbi s ranim mjesecima izvornog uvođenja.

**Vlada.** Prvi pokušaj uvođenja inženjerskih metrika jedne državne agencije potpuno je napušten dvije godine ranije nakon jednog incidenta u kojem je menadžer neformalno spomenuo podatke o aktivnosti pojedinca u razgovoru o učinku, izoliran ali nerješavan incident koji je otrovao povjerenje u cijelu inicijativu u cijeloj agenciji godinama poslije, uz osoblje koje se još dugo nakon što je izvorni program tiho odložen na "stvar s metrikama" osvrtalo s vidljivim skepticizmom. Novi, namjerno ponovno pokrenut program izravno je i javno obradio tu povijest, priznajući prošlo loše postupanje, obvezujući se na specifičnu, objavljenu politiku nekažnjavajuće uporabe s imenovanim odgovornim izvršnim pokroviteljem i uspostavljajući brz, transparentan protokol odgovora za svaku buduću zabrinutost zbog zloupotrebe. To izričito priznanje prošlog neuspjeha, umjesto jednostavnog ponovnog pokretanja kao da povijest ne postoji, osoblje je posebno pripisalo kao razlog zašto je drugi pokušaj zaslužio istinsko povjerenje gdje prvi nije.

## Poslovni argument: motivi, ROI i TCO

Povrat uvođenja koje gradi povjerenje i izbjegava strah je, jednostavno, pouzdani podaci, bez kojih svaka druga tema pažljivog rada oblikovanja metrika ove knjige ne proizvodi ništa stvarne vrijednosti. Gornji primjer poduzeća to pokazuje konkretno i mjerljivo: podaci ponovno pokrenutog programa bili su dokazivo točniji od podataka izvornog uvođenja potaknutog strahom, izravan, kvantificiran povrat na dodatno ulaganje u izgradnju povjerenja.

Ukupni trošak vlasništva je prvenstveno vrijeme i organizacijsko strpljenje: produženo razdoblje dokazivanja s dijagnostikom na prvom mjestu, trud uključivanja tima u oblikovanje i trajna disciplina brzog i vidljivog odgovora na svaki incident zloupotrebe. Taj je trošak znatan ali je nužna, neizbježna cijena pouzdanih podataka o kojima ovisi svaka druga tema ove knjige; brzo uvođenje koje preskače to ulaganje proizvodi program metrika koji izgleda potpun ali je tiho bezvrijedan, pokvaren upravo igranjem na koje ova knjiga upozorava od svoje prve sadržajne teme.

## Anti-obrasci i zamke

- **Uvođenje odozgo bez uključenosti tima u oblikovanje metrika:** izaziva strah i igranje od početka, bez obzira na to koliko su dobro metrike same oblikovane.
- **Reaktivno umjesto proaktivnog priopćavanja svrhe i ne-ciljeva:** dopušta da tjeskobno nagađanje ispuni prazninu i oblikuje rane, teško poništive dojmove.
- **Žurba u evaluativnu uporabu prije nego je istekao istinski dijagnostički period povjerenja:** najčešći pojedinačni način na koji novi program metrika odmah izaziva ponašanje igranja.
- **Tih, nerješavan odgovor na incident zloupotrebe metrike:** potvrđuje upravo strah koji pokreće igranje i čini trajnu štetu povjerenju u cijeli program.
- **Držanje logike zaštitnih ograda i sprječavanja igranja privatnom brigom uprave:** propušta priliku izgradnje povjerenja transparentnim, zajedničkim obrazloženjem s timovima koji se mjere.
- **Ponovno pokretanje ranije loše vođenog programa metrika bez izravnog priznavanja prošlog neuspjeha:** ponavlja izvornu pogrešku nedovoljne transparentnosti, ovaj put pojačanu nerješavanom poviješću.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike se uvode odozgo bez uključenosti tima, a svrha i ne-ciljevi priopćavaju se reaktivno, ako uopće.
- **Razina 2, Razvoj:** Neka komunikacija i uključenost tima se događaju, ali nema trajnog dijagnostičkog razdoblja dokazivanja ni jasnog protokola odgovora na zloupotrebu.
- **Razina 3, Standardizacija:** Novi programi metrika dosljedno se uvode s proaktivnom komunikacijom, uključenošću tima u oblikovanje i predanim dijagnostičkim razdobljem dokazivanja u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Brz, transparentan, testiran protokol odgovora na zloupotrebu postoji i bio je primijenjen, a obrazloženje zaštitnih ograda otvoreno se dijeli s timovima koji se mjere kao standardna praksa.
- **Razina 5, Orkestracija:** Organizacija ima dokazanu, trajnu evidenciju pouzdanih podataka o metrikama s malo igranja, izravno pripisivu disciplinskoj praksi uvođenja koja gradi povjerenje, a ta se evidencija aktivno štiti i jača sa svakom novom uvedenom metrikom.

## Ideje za raspravu

1. Je li svrha našeg trenutnog programa metrika priopćena prije ili nakon što su se pojavile zabrinutosti?
2. Jesu li ljudi koji se mjere istinski bili uključeni u oblikovanje naših metrika ili je sustav nametnut?
3. Je li naša organizacija ikad kažnjavajuće loše postupila s metrikom i kako smo odgovorili?
4. Razumiju li timovi koji se mjere zašto naše zaštitne ograde postoje ili se to obrazloženje drži privatnim?
5. Kad bismo danas ponovno pokrenuli svoj program metrika uz punu pažnju na ovu temu, što bismo napravili drugačije?

## Ključni zaključci

- **Strah kvari podatke brže i temeljitije od bilo kojeg tehničkog nedostatka** u oblikovanju metrike; savršeno oblikovana metrika loše uvedena i dalje se igra.
- **Izravno uključite timove koji se mjere u oblikovanje metrika** i proaktivno priopćite svrhu i izričite ne-ciljeve, prije uvođenja.
- **Počnite samo dijagnostički i dokažite to kroz više ciklusa** prije nego se evaluativna uporaba uopće razmotri.
- **Odmah i vidljivo odgovorite na prvi loše vođen incident**; šutnja potvrđuje upravo strah koji pokreće ponašanje igranja.
- **Transparentno podijelite obrazloženje zaštitnih ograda i sprječavanja igranja** s timovima koji se mjere, gradeći partnerstvo umjesto odnosa nadziranja.

## Reference i dodatna literatura

- *Drive: The Surprising Truth About What Motivates Us*, autor Daniel H. Pink (intrinzična naspram ekstrinzične motivacije, izravno relevantno za to zašto strah kvari ponašanje vođeno metrikama).
- *The Tyranny of Metrics*, autor Jerry Z. Muller (organizacijski i kulturni troškovi loše provedenih programa metrika).
- *Site Reliability Engineering: How Google Runs Production Systems*, urednici Betsy Beyer, Chris Jones, Jennifer Petoff i Niall Richard Murphy (načela kulture bez okrivljavanja koja ova tema proširuje s odgovora na incidente na uvođenje programa metrika općenito).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (istraživanje organizacijske kulture u osnovi pouzdane, visokoučinkovite prakse inženjerskih metrika).
