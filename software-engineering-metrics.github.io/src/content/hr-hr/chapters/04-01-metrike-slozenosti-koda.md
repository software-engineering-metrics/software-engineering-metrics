# 4.1 Metrike složenosti koda

## Pregled i motivacija

**[Ciklomatska složenost](https://en.wikipedia.org/wiki/Cyclomatic_complexity)** (cyclomatic complexity), koju je 1976. uveo Thomas J. McCabe, broji neovisne putove kroz tok upravljanja komada koda: svaki `if`, petlja i grana povećavaju broj. Ostaje najšire korištena metrika složenosti koda gotovo pedeset godina kasnije, uz srodnike poput kognitivne složenosti (koja teže vrednuje ugniježđen i teško slijediv tok upravljanja od McCabeova izvornog linearnog broja) i dubine ugniježđivanja. Te metrike dijele stvaran, validiran uvid: kod s više neovisnih putova kroz njega teže je u potpunosti testirati, teže je zaključivati o njemu i, u desetljećima empirijskog istraživanja, mjerljivo je vjerojatnije da sadrži greške.

Ova tema taj uvid tretira s pravim poštovanjem, a jednako ozbiljno tretira i njegova ograničenja. Metrike složenosti mjere jedno specifično svojstvo koda, a kodna baza može biti jednostavna po svakoj metrici složenosti a ipak loše dizajnirana, loše imenovana ili konceptualno nekoherentna na načine koje nijedan algoritam brojanja grana ne može otkriti. Obratno, neki nesvodivo složeni problemi istinski traže složen kod da se ispravno riješe, a tim pod pritiskom da minimizira ocjenu složenosti može proizvesti kod koji dobro bodovan a zapravo je teži za razumjeti, raspršujući bitnu složenost preko više datoteka i slojeva posrednosti umjesto da je smanji.

Za velike timove metrike složenosti zarađuju svoje mjesto kao alat za trijažu: način da se među tisućama datoteka nađe mali podskup koji će najvjerojatnije nagraditi pomniji pogled, a ne samostalna presuda o kvaliteti koda. Poduzeća i vladine organizacije koje održavaju kodne baze prevelike da bi ih ijedan pojedinac pročitao u cijelosti ovise o toj funkciji trijaže da usmjere oskudan trud refaktoriranja i pregleda tamo gdje će najviše koristiti.

## Ključna načela

- **Metrike složenosti predviđaju težinu testiranja i grešaka; ne mjere kvalitetu izravno.** Tretirajte ih kao jedan ulaz, a ne presudu.
- **Ocjena složenosti izložena je igranju kroz zamagljivanje, a ne samo istinskom pojednostavljenju.** Raspršivanje složenosti kroz više datoteka može sniziti ocjenu a da kod zapravo ne postane lakši za razumjeti.
- **Neka složenost je bitna, a ne slučajna.** Istinski težak problem može tražiti istinski složen kod; cilj je minimizirati slučajnu složenost, a ne bez razlike eliminirati svu složenost.
- **Koristite metrike složenosti za trijažu, a ne kao pojedinačnu ili timsku karticu učinka.** Pokazuju gdje gledati, a ne koga kriviti.
- **Trend i odstupanja važniji su od bilo kojeg apsolutnog praga.** Rastući trend ili ekstremno odstupanje djelotvorniji su od jednog prosjeka cijelog tima.

## Preporuke

### Koristite metrike složenosti za trijažu napora pregleda i refaktoriranja

Pokrenite analizu složenosti kroz kodnu bazu i koristite rezultate da prioritizirate gdje bi pomniji ljudski pregled ili ulaganje u refaktoriranje najviše donijelo: funkcije ili datoteke koje bodovaju daleko iznad tipičnog raspona vlastite kodne baze najvrjednija su mjesta za prvi pogled. Ta uporaba za trijažu, pronalaženje gdje gledati, najobranjivija je i najvrjednija primjena metrika složenosti, daleko više od njihova korištenja kao apsolutnih vrata prolaza/pada.

### Postavite pragove relativno prema vlastitoj kodnoj bazi, a ne univerzalnom broju

Apsolutni pragovi složenosti preuzeti nekritički iz industrijske konvencije (ocjena složenosti deset često je citirano pravilo palca) mogu biti ili preblagi ili prestrogi ovisno o vašoj domeni: parser ili mehanizam pravila mogu imati legitimno višu osnovnu složenost od tipične CRUD usluge. Kalibrirajte vlastite pragove prema stvarnoj raspodjeli vaše kodne baze i probijanje praga tretirajte kao poticaj da pogledate pomnije, a ne automatski neuspjeh izgradnje, osim ako je vaš tim namjerno odabrao tu strožu politiku uz punu svijest o njezinim kompromisima.

### Pazite na igranje dekompozicijom bez istinskog pojednostavljenja

Najčešći način na koji se ocjene složenosti igraju je obrazac supstitucije iz teme 1.2 primijenjen na ovu specifičnu metriku: dijeljenje jedne istinski složene funkcije na nekoliko manjih koje pojedinačno dobro bodovaju, dok cijeli sustav ostaje jednako težak za razumjeti, ili ponekad postaje teži, jer je logika sada raspršena kroz više datoteka s više posrednosti među njima. Uparite metrike složenosti s kvalitativnim pregledom je li dekompozicija istinski razjasnila kod ili je samo premjestila složenost na mjesto gdje je metrika više ne može vidjeti.

### Razlikujte bitnu od slučajne složenosti prije reagiranja

Prije tretiranja visoke ocjene složenosti kao problema za popraviti, pitajte zahtijeva li temeljni problem istinski toliko neovisnih putova, logika izračuna poreza legitimno ima mnogo grana, na primjer, ili složenost dolazi iz izbježivih uzroka: duboko ugniježđenih uvjeta koji bi se mogli izravnati, duplicirane logike koja bi se mogla konsolidirati ili nejasnih granica odgovornosti koje bi se mogle ponovno povući. Samo druga kategorija je stvaran problem kvalitete na koji bi vas ova metrika trebala potaknuti da popravite.

### Pratite trend i odstupanja, a ne samo prosjek snimke

Blago pomicanje prosječne ocjene složenosti cijele kodne baze rijetko je samo po sebi djelotvorno; oštar porast složenosti specifične datoteke kroz nekoliko promjena ili mali broj ekstremnih odstupanja u inače dobro ponašajućoj kodnoj bazi daleko su korisniji signali. Pratite i trend kroz vrijeme i rep odstupanja i koristite ih da pokrenete specifično, ciljano istraživanje umjesto široke, nefokusirane inicijative smanjenja složenosti.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Apsolutni univerzalni prag | Jednostavno, dosljedno, lako automatizirati | Ignorira legitimne razlike domena; može se igrati dekompozicijom |
| Prag relativan prema kodnoj bazi | Bolje kalibriran prema stvarnom kontekstu | Traži više postavljanja i povremenu rekalibraciju |
| Složenost kao automatizirana vrata izgradnje | Provodi dosljednost bez opterećenja ljudskog pregleda | Može blokirati legitimno složen ali dobro dizajniran kod ili nagraditi zamagljenu dekompoziciju |
| Složenost kao signal trijaže za ljudski pregled | Hvata istinske probleme kvalitete koje sama dekompozicija ne bi uhvatila | Traži više vremena ljudskog pregleda od potpuno automatiziranih vrata |

Središnja napetost je **automatizacija naspram prosudbe**. Potpuno automatizirana vrata složenosti jeftina su za provedbu i dosljedna, ali mogu i blokirati legitimno složen, dobro dizajniran kod i nagraditi površnu dekompoziciju koja igra ocjenu a ništa istinski ne pojednostavljuje. Riješite napetost korištenjem automatizirane analize složenosti da izvučete kandidate za pregled i rezerviranjem stvarne prosudbe, je li ta složenost bitna ili slučajna, je li ovo refaktoriranje istinski razjasnilo ili samo premjestilo složenost, za ljudskog recenzenta umjesto samih tvrdih automatiziranih vrata.

## Pitanja za raspravu s timom

1. **Jesu li naši pragovi složenosti kalibrirani prema stvarnoj raspodjeli naše kodne baze ili nekritički posuđeni iz generičke industrijske konvencije?** Izvucite stvarnu raspodjelu složenosti svoje kodne baze i provjerite imaju li vaši trenutni pragovi smisla prema njoj, umjesto pretpostavke da se često citiran broj univerzalno primjenjuje na vašu domenu.

2. **Jesmo li ikad vidjeli funkciju podijeljenu na nekoliko manjih a da rezultirajući kod zapravo nije postao lakši za razumjeti?** To je najjasniji znak obrasca igranja dekompozicijom na koji ova tema upozorava. Pogledajte nedavno refaktoriranje motivirano prvenstveno ocjenom složenosti i iskreno procijenite je li poboljšalo istinsku razumljivost.

3. **Gdje je u našoj kodnoj bazi složenost bitna za problem, a gdje je slučajna i popravljiva?** Prođite svoja odstupanja najviše složenosti i izričito ih razvrstajte u te dvije kategorije, jer samo druga kategorija predstavlja stvaran, djelotvoran problem kvalitete.

4. **Koristimo li metrike složenosti za trijažu napora pregleda ili kao tvrda automatizirana vrata bez ikakve ljudske prosudbe?** Raspravite ostavlja li vaš trenutni pristup provedbi prostor za razliku bitno-naspram-slučajno koju ova tema preporučuje ili tretira svako probijanje jednako bez obzira na kontekst.

5. **Je li se ocjena složenosti ikad koristila, čak i neformalno, za prosuđivanje kvalitete rada pojedinog inženjera?** To riskira istu zamku pojedinačne evaluacije protiv koje tema 3.4 upozorava za metrike aktivnosti, ovdje primijenjenu na metrike koda, i poziva isti odgovor igranja.

6. **Kako izgleda naš trend složenosti tijekom zadnje godine za naše najkritičnije, najčešće mijenjane datoteke?** Kombinirajte to s analizom promjena i žarišta iz teme 4.3, jer datoteka koja je i vrlo složena i često mijenjana zaslužuje pažnju mnogo prije one koja je složena ali se rijetko dira.

## Pogled po sektorima

**Startup.** Metrike složenosti obično su manje hitne na ovoj razini; veličina kodne baze dovoljno je mala da neformalna upoznatost često zamjenjuje formalno mjerenje. Navika vrijedna ranog usvajanja je jednostavno povremeno pokrenuti skeniranje složenosti da uhvatite specifičnu datoteku koja tiho postaje neupravljiva prije nego tim naraste preko veličine u kojoj se to neformalno primjećuje.

**Malo poduzeće.** Većina modernih alata za statičku analizu izvještava metrike složenosti kao dio šireg, besplatnog ili jeftinog postava lintanja; koristite izlaz kao periodični signal trijaže umjesto ulaganja u posvećene alate. Prvo usmjerite pažnju na svoje najčešće mijenjane datoteke.

**Veliko poduzeće.** Metrike složenosti u velikom mjerilu najvrjednije su kombinirane s podacima o promjenama (tema 4.3) da prioritiziraju ulaganje u refaktoriranje kroz kodnu bazu preveliku da bi je ijedan pojedinac ručno pregledao. Kalibrirajte pragove po usluzi ili domeni umjesto primjene jednog broja za cijelu organizaciju, jer legitimna složenost znatno varira kroz različite vrste sustava.

**Vlada.** Dugovječni vladini sustavi često nakupljaju složenost postupno kroz godine ili desetljeća inkrementalnih promjena zahtjeva, a revizija složenosti može biti uvjerljiv, konkretan alat za opravdanje modernizacije ili ulaganja u refaktoriranje dionicima koji bi inače sustav vidjeli jednostavno kao "radi" i stoga ne vrijedan ulaganja.

## Primjeri

**Veliko poduzeće.** Tvrtka za obradu plaćanja prvi je put pokrenula reviziju složenosti kroz cijelu kodnu bazu i našla jednu funkciju validacije transakcija s ocjenom ciklomatske složenosti više od deset puta većom od medijana kodne baze. Istraga je pokazala da je složenost gotovo u potpunosti slučajna: godine inkrementalno dodavanog rukovanja posebnim slučajevima za specifične pružatelje plaćanja nakupile su se u duboko ugniježđene uvjete koji bi se mogli restrukturirati u čišći obrazac strategije koji odvaja logiku specifičnu za pružatelja. Refaktoriranje, prioritizirano izravno jer je revizija složenosti identificirala kao pojedinačno najvrjedniji cilj u kodnoj bazi, smanjilo je ocjenu složenosti funkcije za više od 80% i, što je važnije, mjerljivo smanjilo stopu grešaka u tom specifičnom putu koda tijekom sljedeća dva kvartala.

**Vlada.** Desetljećima star mehanizam za izračun naknada jedne porezne uprave bodovao je izuzetno visoko na metrikama složenosti u gotovo svakoj funkciji, što je potaknulo početnu pretpostavku da cijeli sustav treba prepisati od nule. Pomniji pregled funkciju po funkciju, razlikujući bitnu od slučajne složenosti, otkrio je da većina složenosti istinski odražava temeljna pravna pravila, koja su zaista imala toliko legitimnih grana i posebnih slučajeva propisanih zakonom, dok je manji podskup dolazio iz izbježive duplikacije kroz slične putove izračuna. Tim je ciljao samo podskup slučajne složenosti za refaktoriranje, izbjegavajući skup, rizičan potpuni prepis uz istodobno značajno poboljšanje najproblematičnijih područja sustava.

## Poslovni argument: motivi, ROI i TCO

Povrat dobrog korištenja metrika složenosti je ciljano, visokovrijedno ulaganje u refaktoriranje: gornji primjer tvrtke za plaćanja pokazuje jedan, dobro ciljan popravak, identificiran kroz analizu složenosti, koji je mjerljivo smanjio greške upravo u putu koda najvišeg rizika, uz djelić troška koji bi zahtijevala široka, neciljana inicijativa refaktoriranja.

Ukupni trošak vlasništva je nizak: većina modernih razvojnih lanaca alata automatski računa metrike složenosti kao dio statičke analize (tema 4.4), a stvarno ulaganje je vrijeme ljudske prosudbe za ispravno tumačenje rezultata, razlikovanje bitne od slučajne složenosti i hvatanje igranja dekompozicijom, a ne bilo kakav značajan novi trošak alata.

## Anti-obrasci i zamke

- **Tretiranje ocjene složenosti kao izravne presude o kvaliteti:** mjeri jedno specifično svojstvo, a ne ukupnu kvalitetu koda.
- **Dijeljenje funkcije da se igra ocjena bez istinskog pojednostavljenja:** obrazac igranja dekompozicijom koji ova tema specifično imenuje.
- **Primjena univerzalnog praga bez kalibracije prema vlastitoj kodnoj bazi:** proizvodi ili preblagu ili prestrogu provedbu ovisno o domeni.
- **Korištenje metrika složenosti za pojedinačno ocjenjivanje inženjera:** poziva igranje i pogrešno primjenjuje metriku namijenjenu trijaži, a ne prosudbi.
- **Tretiranje sve složenosti kao jednako popravljive:** bitna složenost istinski teškog problema nije greška za eliminirati.
- **Ignoriranje trenda i odstupanja u korist ravnog prosjeka cijele kodne baze:** propušta najdjelotvorniji signal koji ova obitelj metrika pruža.

## Model zrelosti

- **Razina 1, Pokretanje:** Složenost se ne mjeri, ili se mjeri neispitanim, generičkim univerzalnim pragom primijenjenim nekritički.
- **Razina 2, Razvoj:** Metrike složenosti se prikupljaju ali se rijetko djeluje po njima, a ne pravi se razlika između bitne i slučajne složenosti.
- **Razina 3, Standardizacija:** Pragovi su kalibrirani prema raspodjeli vlastite kodne baze, a metrike složenosti dosljedno pokreću trijažu pregleda i refaktoriranja u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Trend i odstupanja složenosti aktivno se prate i kombiniraju s podacima o promjenama (tema 4.3) da prioritiziraju ulaganje u refaktoriranje; igranje dekompozicijom aktivno se nadzire.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifična, mjerljiva poboljšanja stope grešaka praćena izravno do ulaganja u refaktoriranje informiranog složenošću, a podaci o složenosti rutinski su, pouzdan ulaz u odluke o inženjerskom ulaganju.

## Ideje za raspravu

1. Koja je naša pojedinačno najsloženija funkcija ili datoteka i je li njezina složenost bitna ili slučajna?
2. Jesmo li ikad igrali ocjenu složenosti dekompozicijom bez stvarnog pojednostavljenja?
3. Jesu li naši pragovi kalibrirani prema vlastitoj kodnoj bazi ili nekritički posuđeni?
4. Gdje se u našoj kodnoj bazi trenutno preklapaju visoka složenost i visoke promjene?
5. Jesu li podaci o složenosti ikad informirali odluku o ulaganju u refaktoriranje ili stoje neiskorišteni?

## Ključni zaključci

- Metrike složenosti poput **ciklomatske složenosti** predviđaju težinu testiranja i grešaka; ne mjere ukupnu kvalitetu koda izravno.
- Razlikujte **bitnu složenost** (iz istinski teškog problema) od **slučajne složenosti** (izbježive boljim dizajnom) prije reagiranja na visoku ocjenu.
- Pazite na **igranje dekompozicijom**: dijeljenje koda da se snizi ocjena bez istinskog pojednostavljenja.
- Koristite metrike složenosti za **trijažu**, usmjeravanje ljudskog pregleda i truda refaktoriranja, a ne kao pojedinačnu karticu ili kruta automatizirana vrata.
- Kalibrirajte pragove prema **raspodjeli vlastite kodne baze** i pratite **trend i odstupanja**, a ne samo ravni prosjek.

## Reference i dodatna literatura

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): izvorni rad o ciklomatskoj složenosti.
- *Code Complete*, autor Steve McConnell (praktične smjernice o upravljanju složenošću u izradi softvera).
- *Working Effectively with Legacy Code*, autor Michael Feathers (tehnike sigurnog smanjenja složenosti u postojećem kodu koji se teško mijenja).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): metrika kognitivne složenosti i njezina razlika od ciklomatske složenosti.
