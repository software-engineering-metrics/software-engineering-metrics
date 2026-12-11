# 7.2 Mjerenje razvoja softvera uz pomoć umjetne inteligencije

## Pregled i motivacija

Tema 7.1 uspostavila je zašto nekoliko postojećih metrika više ne mjeri pouzdano ono što je nekad mjerilo pod razvojem uz pomoć umjetne inteligencije. Ova tema govori o tome što umjesto toga mjeriti: kako znati, stvarnim dokazima umjesto dojma ili marketinga dobavljača, pomaže li asistencija umjetne inteligencije pri kodiranju vašoj organizaciji zaista i za koliko. To je istinski važno pitanje sa stvarnim proračunskim posljedicama, licence za alate umjetne inteligencije predstavljaju stvaran, trajan trošak, disciplina jedinične ekonomije iz teme 5.4 primjenjuje se izravno, a organizacija koja ne može odgovoriti na njega dokazima ili preplaćuje alat koji ne pomaže ili premalo ulaže u onaj koji istinski pomaže.

Pristup ove teme izravno se oslanja na načelo ishodi-ispred-izlaza iz teme 1.3, sada primijenjeno specifično na procjenu alata umjetne inteligencije. Naivan, najčešći pristup mjeri razvoj uz pomoć umjetne inteligencije volumenom izlaza, generirane linije koda, prihvaćeni prijedlozi, ušteđeno vrijeme po zadatku kako ga sami prijavljuju programeri, upravo metrikama za koje je tema 7.1 upozorila da su najizloženije ovom pomaku. Strožiji pristup koji ova tema preporučuje mjeri ishode: je li asistencija umjetne inteligencije istinski smanjila cycle time bez pogoršanja kvalitete, je li smanjila vrijeme utrošeno na istinski nisko vrijedan, repetitivan rad, oslobađajući kapacitet za vrjedniji rad, i je li mjerljivo utjecala na poslovne i proizvodne ishode iz 5. dijela.

Za velike timove ispravno mjerenje određuje donose li se odluke o ulaganju u alate umjetne inteligencije na temelju dokaza ili tvrdnji dobavljača i organizacijskog zamaha. Poduzeća koja pregovaraju o velikim ugovorima za alate umjetne inteligencije trebaju istinske dokaze vrijednosti da opravdaju izdatak i pošteno usporede konkurentske alate; vladine organizacije, često pod posebnim nadzorom zbog tehnološke potrošnje, trebaju strogu, obranjivu metodologiju procjene prije preuzimanja obveze javnih sredstava za usvajanje alata umjetne inteligencije u velikom opsegu.

## Ključna načela

- **Mjerite asistenciju umjetne inteligencije prema ishodu, a ne prema volumenu izlaza ili statistikama korištenja koje prijavljuje dobavljač.** Disciplina teme 1.3 ovdje vrijedi punom snagom.
- **Koristite istinsku [usporednu skupinu](https://en.wikipedia.org/wiki/Treatment_and_control_groups) gdje god je izvedivo**, a ne samo usporedbu prije-i-poslije koju može zbuniti rastuća osnovna razina u cijeloj industriji.
- **Samoprijavljene uštede vremena su slab signal same po sebi.** Uparite ih s objektivnim podacima o cycle timeu i kvaliteti.
- **Mjerite puni trošak, uključujući vrijeme pregleda i ispravljanja**, a ne samo brzinu generiranja.
- **Različiti zadaci i različiti inženjeri mogu vidjeti vrlo različitu vrijednost asistencije umjetne inteligencije.** Izbjegavajte jedan, miješan broj za cijelu organizaciju koji skriva tu varijaciju.

## Preporuke

### Izgradite istinsku usporedbu, a ne samo snimku prije-i-poslije

Gdje je izvedivo, usporedite ishode između skupine koja koristi asistenciju umjetne inteligencije i usporedive skupine koja je ne koristi, kroz isto razdoblje, umjesto samo usporedbe vlastitih brojeva organizacije prije-i-poslije, koji ne mogu razlikovati učinak asistencije umjetne inteligencije od bilo koje druge istodobne promjene (upozorenje teme 1.6 o zbunjujućim varijablama primjenjuje se izravno). Gdje je prava usporedna skupina nepraktična, barem usporedite s dužom povijesnom osnovnom razinom (kontrolni grafikon, prema temi 1.6), a ne s jednom snimkom prije-i-poslije ranjivom na regresiju prema sredini ili nepovezane istodobne promjene.

### Mjerite cycle time i kvalitetu zajedno, nikad samu tvrdnju o brzini asistencije umjetne inteligencije

Izravno primijenite disciplinu tema 2.6 i 2.10: pratite kreće li se rad uz pomoć umjetne inteligencije brže kroz faze cycle timea i istodobno kreće li se stopa neuspjeha promjena ili stopa pobjeglih grešaka (tema 5.1) za taj rad u pogrešnom smjeru. Istinski dobitak produktivnosti pokazuje brži cycle time uz stabilnu ili poboljšanu kvalitetu; lažan dobitak pokazuje brži cycle time uz pogoršanu kvalitetu, upravo kompromis protiv kojeg je tema 7.1 upozorila, ovdje otkriven istom disciplinom uparenih metrika koju ova knjiga primjenjuje u cijelosti.

### Uključite vrijeme pregleda i ispravljanja u puni obračun troška

Kod generiran umjetnom inteligencijom koji se brže proizvodi ali sporije pregledava, ili koji traži više ispravljanja i prepravljanja nakon početnog generiranja, može pokazati nikakvo neto poboljšanje cycle timea kad se izmjeri cijeli cjevovod, čak i ako se početni korak generiranja koda pojedinom inženjeru činio dramatično bržim. Mjerite cijeli lanac cycle timea (tema 2.6), a ne samo fazu kodiranja, da to iskreno uhvatite umjesto pripisivanja zasluge asistenciji umjetne inteligencije na temelju osjećaja brzine koji je istinit ali nepotpun.

### Tretirajte samoprijavljene uštede vremena kao početnu hipotezu, a ne zaključak

Programerova samoprijava "ovo mi je uštedjelo sat" korisna je kao početni signal i kao kvalitativni kontekst (kombinirani kvantitativno-kvalitativni pristup teme 5.3 primjenjuje se i ovdje), ali podliježe istim pristranostima prisjećanja i poželjnosti na koje tema 1.5 upozorava za sve samoprijavljene podatke i ne govori ništa o kasnijem trošku pregleda ili ispravljanja. Koristite samoprijavu za generiranje hipoteza o tome gdje asistencija umjetne inteligencije najviše pomaže, zatim te hipoteze potvrdite prema objektivnim podacima o cycle timeu i kvaliteti prije donošenja čvrstog zaključka.

### Segmentirajte mjerenje po vrsti zadatka i izbjegavajte jedan miješan broj

Asistencija umjetne inteligencije pri kodiranju vjerojatno pruža vrlo različitu vrijednost za standardne, dobro shvaćene zadatke od istinski novog, složenog rješavanja problema. Mjerite i izvještavajte po kategoriji zadatka umjesto jednog, miješanog prosjeka za cijelu organizaciju, koji može skriti činjenicu da asistencija pruža snažnu vrijednost u jednoj kategoriji dok pruža malu ili čak negativnu vrijednost u drugoj, informaciju koju bi miješan broj potpuno zamračio.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Samo samoprijavljene uštede vremena | Brzo, lako za prikupljanje | Slab signal; podložan pristranosti; ignorira kasniji trošak pregleda |
| Samo usporedba prije-i-poslije | Jednostavno za postavljanje | Zbunjeno svakom drugom istodobnom promjenom ili trendom u cijeloj industriji |
| Istinska usporedna skupina | Najjači, najobranjiviji dokazi | Teže za organizirati; možda neizvedivo za uvođenje punog usvajanja |
| Mjerenje ishoda segmentirano po zadatku | Otkriva gdje se vrijednost istinski koncentrira | Traži detaljnije praćenje i trud kategorizacije |

Središnja napetost je **strogost mjerenja naspram praktične izvedivosti**. Istinska, kontrolirana usporedna skupina je najjači dokaz ali je često nepraktična kad se alat uvede u cijeloj organizaciji bez zadržane kontrolne skupine; samoprijavljeni dojmovi su brzi i laki ali slabi sami po sebi. Riješite napetost korištenjem najjačeg dizajna usporedbe koji vaše stvarno uvođenje dopušta, istinska kontrolna skupina tijekom ranog pilot razdoblja ako je moguće, kontrolni grafikon povijesne osnovne razine ako nije, i tretiranjem samoprijave kao alata za generiranje hipoteza, a ne zadnje riječi, bez obzira koji dizajn usporedbe na kraju koristite.

## Pitanja za raspravu s timom

1. **Jesmo li imali, ili još možemo konstruirati, istinsku usporednu skupinu za procjenu usvajanja naših alata umjetne inteligencije ili se oslanjamo isključivo na usporedbu prije-i-poslije?** Ako prava usporedna skupina nikad nije uspostavljena, raspravite bi li kontrolni grafikon povijesne osnovne razine još uvijek mogao pružiti razumno strogu alternativu.

2. **Jesmo li mjerili cycle time i kvalitetu zajedno za rad uz pomoć umjetne inteligencije ili imamo samo tvrdnju o brzini bez odgovarajuće provjere kvalitete?** Izvucite kakve god podatke postoje i provjerite to specifično uparivanje; ako ne postoji, taj je jaz pojedinačni popravak najvišeg prioriteta ove teme.

3. **Uključuje li naše mjerenje cycle timea za rad uz pomoć umjetne inteligencije vrijeme pregleda i ispravljanja ili samo početni korak generiranja?** Tvrdnja o brzini temeljena samo na vremenu generiranja, ignorirajući kasniji trošak pregleda, riskira zamku nepotpunog obračuna na koju ova tema izravno upozorava.

4. **Koje smo samoprijavljene tvrdnje o uštedi vremena prikupili i jesmo li ikoju potvrdili prema objektivnim podacima?** Odaberite specifičnu, često ponavljanu tvrdnju i provjerite podupiru li je objektivni podaci zaista.

5. **Miješa li naše trenutno mjerenje sve vrste zadataka u jedan broj ili znamo koje specifične kategorije rada vide najjaču vrijednost asistencije umjetne inteligencije?** Ako je miješano, raspravite što bi raščlamba segmentirana po zadatku mogla otkriti što trenutni broj skriva.

6. **Kad bismo danas morali braniti svoje ulaganje u alate umjetne inteligencije skeptičnom financijskom dioniku, koristeći dokaze umjesto dojma, što bismo mu zapravo mogli pokazati?** Taj konkretan test otkriva jaz između onoga u što vaša organizacija trenutno vjeruje o vrijednosti asistencije umjetne inteligencije i onoga što može zaista pokazati dokazima.

## Pogled po sektorima

**Startup.** Formalna studija usporedne skupine obično je nepraktična u malom opsegu, ali čak i jednostavan, iskren pogled prije-i-poslije na cycle time i stopu grešaka, umjesto čistog oslanjanja na to koliko se rad brže osjeća, daje značajno pouzdaniji signal od samog dojma.

**Malo poduzeće.** Usmjerite trud mjerenja najprije na svoju najvrjedniju, najrepetitivniju kategoriju zadataka, gdje je vrijednost asistencije umjetne inteligencije najvjerojatnije jasna i mjerljiva, umjesto pokušaja sveobuhvatne procjene kroz svaku vrstu rada koju vaš mali tim radi.

**Veliko poduzeće.** Istinska, kontrolirana usporedba tijekom ranog pilot razdoblja, prije punog uvođenja u cijeloj organizaciji, ovdje je često ostvariva i vrijedi namjernog napora organiziranja, jer proizvodi daleko obranjivije dokaze za odluku o ulaganju u alate velikog opsega koja obično slijedi uspješan pilot.

**Vlada.** Odluke o javnoj tehnološkoj potrošnji, uključujući nabavu alata umjetne inteligencije, često su pod posebnim nadzorom i mogu tražiti formalno opravdanje troškova i koristi (tema 5.5). Ugradite disciplinu mjerenja koju ova tema preporučuje u svako pilot razdoblje od početka, jer stroga, dokumentirana metodologija procjene znatno jača konačni argument za financiranje ili nabavu.

## Primjeri

**Veliko poduzeće.** Softverska tvrtka uvela je asistenta za kodiranje s umjetnom inteligencijom u polovicu svojih inženjerskih timova kao namjeran pilot, držeći drugu polovicu kao usporednu skupinu jedan kvartal prije punog uvođenja. Pilot skupina pokazala je istinsko, statistički značajno poboljšanje cycle timea za dobro definirane zadatke bogate standardnim kodom, ali nikakvo mjerljivo poboljšanje, i blago povišen broj iteracija pregleda (tema 2.9), za složen, nov arhitekturni rad. Taj nalaz segmentiran po zadatku, vidljiv samo zahvaljujući istinskom dizajnu usporedbe i raščlambi po kategoriji zadatka, doveo je tvrtku da poruke uvođenja asistencije umjetne inteligencije i obuku specifično usmjeri na kategorije zadataka gdje je dokazano pomagala, umjesto predstavljanja kao jednolikog poticaja produktivnosti kroz sav rad.

**Vlada.** Savezna agencija koja je pilotirala asistenciju umjetne inteligencije pri kodiranju za podskup timova svog programa modernizacije isprva se oslanjala na ankete samoprijavljenih ušteda vremena, koje su pokazale entuzijastične, jednolično pozitivne odgovore. Naknadna objektivna analiza, uspoređujući cycle time i stopu pobjeglih grešaka između pilot timova i usporedive skupine izvan pilota koja radi na sličnim komponentama sustava, pokazala je da je objektivno poboljšanje cycle timea stvarno ali znatno manje nego što su sugerirale samoprijavljene procjene, i identificirala skroman ali stvaran porast vremena pregleda koji je poništavao dio dobitka brzine generiranja, nalaz koji su samoprijavljeni podaci potpuno propustili. Ta točnija slika utemeljena na dokazima izravno je informirala skromniji i obranjiviji poslovni argument za nastavak i proširenje nabave alata.

## Poslovni argument: motivi, ROI i TCO

Povrat strogog mjerenja razvoja uz pomoć umjetne inteligencije su pouzdane odluke o ulaganju utemeljene na dokazima: organizacija koja točno zna gdje asistencija umjetne inteligencije istinski pomaže može ulagati u njezino proširenje tamo i izbjeći preplaćivanje licenci u kategorijama zadataka gdje pruža malu vrijednost, upravo uvid segmentacije po zadatku koji pokazuje gornji primjer softverske tvrtke. To se izravno povezuje s jediničnom ekonomijom iz teme 5.4 i ROI disciplinom iz teme 5.5, jer trošak alata umjetne inteligencije, često licenciran po sjedalu, traži isti strogi tretman troškova i koristi koji ova knjiga primjenjuje na svako drugo veliko inženjersko ulaganje.

Ukupni trošak vlasništva je analitički trud izgradnje istinskih usporedbi, mjerenja punog cycle timea uključujući pregled i ispravljanje i segmentacije po vrsti zadatka, što je više posla od prihvaćanja statistika korištenja koje prijavljuje dobavljač ili samoprijavljenih dojmova po nominalnoj vrijednosti. Taj je trud izravno opravdan opsegom troška licenci alata umjetne inteligencije kroz veliku organizaciju i rizikom slabo potkrijepljene, skupe obveze u cijeloj organizaciji utemeljene na dojmu umjesto podacima.

## Anti-obrasci i zamke

- **Mjerenje asistencije umjetne inteligencije samo volumenom izlaza ili statistikama korištenja dobavljača:** izravno ponavlja središnje upozorenje teme 7.1.
- **Potpuno oslanjanje na samoprijavljene uštede vremena:** slab signal ranjiv na pristranost i slijep na kasniji trošak pregleda i ispravljanja.
- **Mjerenje samo koraka brzine generiranja, ignoriranje punog cycle timea:** proizvodi nepotpun, potencijalno zavaravajući obračun stvarnog učinka na produktivnost.
- **Izvještavanje jednog, miješanog broja za cijelu organizaciju:** skriva stvarnu varijaciju vrijednosti kroz različite kategorije zadataka.
- **Bez usporedne skupine ili povijesne osnovne razine:** ne može razlikovati stvarni učinak asistencije umjetne inteligencije od bilo koje druge istodobne promjene.
- **Tretiranje entuzijastičnog samoprijavljenog rezultata ankete kao dovoljnog dokaza za odluku o ulaganju velikog opsega:** riskira upravo jaz koji je gornji primjer savezne agencije otkrio tek nakon izgradnje strože usporedbe.

## Model zrelosti

- **Razina 1, Pokretanje:** Vrijednost razvoja uz pomoć umjetne inteligencije procjenjuje se, ako uopće, samo kroz samoprijavljeni dojam i statistike korištenja dobavljača.
- **Razina 2, Razvoj:** Neki podaci o cycle timeu ili kvaliteti postoje, ali nema istinske usporedne skupine ili povijesne osnovne razine ni analize segmentirane po zadatku.
- **Razina 3, Standardizacija:** Istinski dizajn usporedbe (kontrolna skupina ili povijesna osnovna razina) s uparenim mjerenjem cycle timea i kvalitete primjenjuje se dosljedno, segmentirano po vrsti zadatka.
- **Razina 4, Upravljanje:** Prati se puni obračun cycle timea, uključujući vrijeme pregleda i ispravljanja; samoprijavljene tvrdnje sustavno se potvrđuju prema objektivnim podacima.
- **Razina 5, Orkestracija:** Organizacija ima zrelo razumijevanje utemeljeno na dokazima točno gdje asistencija umjetne inteligencije istinski pomaže, informirajući ciljano uvođenje, ulaganje u obuku i odluke o nabavi dokazanim, obranjivim ROI-jem.

## Ideje za raspravu

1. Kakvu istinsku usporedbu, ako ikakvu, imamo za naše trenutno usvajanje alata umjetne inteligencije?
2. Jesmo li mjerili cycle time i kvalitetu zajedno ili samo tvrdnju o brzini?
3. Koju samoprijavljenu tvrdnju o asistenciji umjetne inteligencije trebamo potvrditi prema objektivnim podacima?
4. Koja specifična kategorija zadataka za nas pokazuje najjače dokaze istinske vrijednosti asistencije umjetne inteligencije?
5. Bismo li trenutno mogli obraniti svoje ulaganje u alate umjetne inteligencije skeptičnom financijskom dioniku dokazima?

## Ključni zaključci

- Mjerite razvoj uz pomoć umjetne inteligencije prema **ishodu**, a ne volumenu izlaza ili statistikama korištenja koje prijavljuje dobavljač.
- Koristite **istinsku usporednu skupinu ili povijesnu osnovnu razinu**, a ne samo snimku prije-i-poslije ranjivu na zbunjujuće čimbenike.
- Mjerite **cycle time i kvalitetu zajedno**, uključujući cijeli cjevovod, vrijeme pregleda i ispravljanja, a ne samo brzinu generiranja.
- Tretirajte **samoprijavljene uštede vremena kao hipotezu**, a ne zaključak, i potvrdite je prema objektivnim podacima.
- **Segmentirajte po vrsti zadatka**; jedan miješan broj skriva gdje se vrijednost istinski koncentrira a gdje ne.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (disciplina mjerenja ishoda koju ova tema primjenjuje na procjenu alata umjetne inteligencije).
- Istraživanje GitHuba o programiranju u paru s umjetnom inteligencijom i produktivnosti programera (empirijsko istraživanje industrijskog opsega o ishodima razvoja uz pomoć umjetne inteligencije).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck i Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021) (višedimenzionalna disciplina mjerenja koju ova tema primjenjuje na specifičnu novu kategoriju alata).
- *How to Measure Anything*, autor Douglas W. Hubbard (konstruiranje obranjivih usporedbi i kvantificiranje vrijednosti pod istinskom nesigurnošću).
