# 2.3 Brzina toka i raspodjela toka

## Pregled i motivacija

**Brzina toka** (flow velocity) je broj stavki toka (tema 2.2) dovršenih u određenom razdoblju, mjera [propusnosti](https://en.wikipedia.org/wiki/Throughput) Flow Frameworka. **Raspodjela toka** (flow distribution) je udio svake vrste stavke toka, značajki, grešaka, rizika i duga, među stavkama dovršenim u istom razdoblju. Te su dvije metrike dizajnirane da se čitaju zajedno: sama brzina odgovara na "koliko smo isporučili", a sama raspodjela na "kakav je to rad bio", ali nijedno pitanje ne znači mnogo bez drugog. Tim može povećati svoju brzinu dok se njegova raspodjela tiho pomiče od značajki prema ponovnom radu na greškama, što na grafikonu brzine izgleda kao ubrzanje a zapravo je simptom opadanja kvalitete.

Ovo uparivanje je ista disciplina koju tema 1.2 traži od svake obitelji metrika u ovoj knjizi: nikad ne izvještavajte broj brzine bez zaštitne ograde koja pokazuje što je ta brzina koštala. Brzina toka najizravnija je generalizacija metrike propusnosti u ovom dijelu, po duhu bliža učestalosti postavljanja (tema 2.10) nego bilo kojem drugom pojedinačnom broju u ovoj knjizi, ali svjesna vrste stavke na način na koji učestalost postavljanja nikad nije bila. Učestalost postavljanja govori vam koliko često kod stiže u produkciju; brzina toka, uparena s raspodjelom, govori koliko često vrijednost stiže u produkciju i kakva je to vrijednost.

Za velike timove koji vode mnogo istodobnih tokova vrijednosti ovo uparivanje otkriva obrazac koji jedan broj propusnosti potpuno skriva: tok vrijednosti čija brzina izgleda zdravo dok se njegova raspodjela tiho pomaknula prema gotovo čistom radu na značajkama, tiho izgladnjujući kapacitet za dug i rizik za koji je tema 2.2 upozorila da treba namjernu zaštitu. Poduzeća koja uspoređuju propusnost kroz linije proizvoda i vladine agencije koje izvještavaju o isporučenom učinku nadzornim tijelima trebaju ovo uparivanje da ne zamijene sirovi izlaz za istinski, održiv napredak.

## Ključna načela

- **Brzina bez raspodjele skriva što je zapravo isporučeno.** Rastući broj stavki ne govori ništa o tome je li taj broj zdrav, igran ili tiho nagnut prema najlakšem dostupnom radu.
- **Raspodjela bez brzine skriva mjerilo.** Zdravo izgledajuća postotna podjela malo znači ako ne znate i koliko ukupnog rada predstavlja.
- **Dvije se metrike moraju izvještavati zajedno, uvijek.** Ovo je izravna primjena načela uparivanja zaštitnom ogradom iz teme 1.2 na podatke o toku posebno.
- **Brzina je izložena istom igranju zamjenom kao i svaka metrika brojanja stavki.** Dijeljenje teškog rada na mnogo malih, lakih stavki napuhava broj bez proporcionalno više isporučene vrijednosti.
- **Zdrava raspodjela ovisi o kontekstu, a ne fiksni cilj.** Tema 2.2 to pokriva u dubini; brzinu i raspodjelu uvijek treba tumačiti u odnosu na cilj koji kontekst implicira.

## Preporuke

### Izvještavajte brzinu toka kao liniju trenda, nikad kao broj jednog razdoblja

Broj stavki jednog razdoblja je bučan i lako ga je pogrešno pročitati. Nacrtajte brzinu toka kroz nekoliko uzastopnih razdoblja i gledajte trend, a ne jednu podatkovnu točku, ista disciplina koju tema 1.6 preporučuje za svaku vremensku seriju sklonu prirodnoj varijaciji.

### Nikad ne predstavljajte brzinu toka bez raspodjele uz nju

Tretirajte ovo kao tvrdo pravilo za svaku nadzornu ploču ili izvješće, a ne kao lijepo imati. Grafikon brzine prikazan sam poziva upravo na krivo čitanje kojim ova tema počinje: rastuća propusnost koja je zapravo rastući udio ponovnog rada ili lakog rada na značajkama koji istiskuje kapacitet za dug i rizik. Stavite oboje na isti prikaz, uvijek.

### Ponderirajte brzinu veličinom ili složenošću kad se veličine stavki jako razlikuju

Sirovo brojanje stavki tretira jednorednu promjenu konfiguracije i višetjednu arhitekturnu migraciju kao ekvivalentne, što poziva na isto igranje zamjenom koje je ova knjiga već imenovala za učestalost postavljanja (tema 2.10): dijeljenje teškog rada na mnogo malih stavki napuhava broj bez proporcionalno više isporučenog. Gdje se veličine stavki jako razlikuju, ponderirajte brzinu grubom procjenom veličine ili složenosti, ili pratite prosječnu veličinu stavke uz sirovo brojanje, tako da je prosječna veličina koja se smanjuje uz rastući broj vidljiva umjesto skrivena.

### Pratite pomak raspodjele toka, a ne samo njezin trenutni snimak

Najkorisniji signal u raspodjeli toka rijetko su točni postoci ovog razdoblja; to je smjer promjene kroz nekoliko razdoblja. Postojan pomak, značajke rastu dok dug i rizik tiho opadaju, vrijedi istaknuti dionicima mnogo prije nego postane vrsta problema kvalitete ili sigurnosti za koju tema 2.2 upozorava da se nakuplja nevidljivo pod obrascem tvornice značajki.

### Uspoređujte brzinu toka kroz tokove vrijednosti samo s istinskom pažnjom

Dva toka vrijednosti s različitom granularnošću stavki, različitom veličinom tima ili različitim fazama proizvoda nisu izravno usporediva samo po sirovoj brzini, isti problem pravednosti koji tema 2.10 imenuje za učestalost postavljanja kroz timove. Koristite brzinu najprije za vlastiti trend toka vrijednosti, a usporedbu kroz tokove vrijednosti pokušajte tek nakon potvrde istinski usporedivih definicija stavki i granularnosti.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Samo brzina brojanja sirovih stavki | Jednostavno izračunati i objasniti | Izloženo igranju zamjenom; skriva kakva je vrijednost isporučena |
| Brzina uparena s raspodjelom | Pokazuje i mjerilo i mješavinu vrijednosti zajedno | Traži disciplinirano klasificiranje stavki toka (tema 2.2) da bude smisleno |
| Brzina ponderirana veličinom | Opire se igranju zamjenom dijeljenjem stavki | Traži dosljednu, dogovorenu metodu procjene veličine kroz tim |
| Usporedba brzine kroz tokove vrijednosti | Korisno za odluke o ulaganju na razini portfelja | Lako nepravedno bez potvrde istinski usporedivih definicija stavki |

Središnja napetost je **jednostavnost naspram otpornosti na igranje**. Sirovo brojanje stavki najlakši je broj za izračun i objašnjenje, ali ga je i najlakše napuhati dijeljenjem teškog rada na mnogo malih komada. Riješite napetost držeći primarnu metriku jednostavnom, sirova brzina uparena s raspodjelom, a ponderiranje veličinom rezervirajte za tokove vrijednosti gdje je poznato da se veličine stavki dovoljno razlikuju da je jednostavno brojanje postalo aktivno varljivo.

## Pitanja za raspravu s timom

1. **Kad izvještavamo brzinu toka, prikazuje li se uvijek raspodjela toka uz nju ili brzina ponekad stoji sama?** Broj brzine bez raspodjele nepotpuna je slika prema središnjem načelu ove teme. Provjerite svoje stvarne nadzorne ploče i izvješća zbog tog jaza.

2. **Je li se naša prosječna veličina stavke promijenila uz rastuću brzinu i bismo li znali da jest?** Prosječna veličina koja se smanjuje uz rastući broj specifičan je potpis igranja zamjenom primijenjenog na stavke toka. Izvucite stvarne podatke umjesto pretpostavke da obrazac izostaje.

3. **Jesmo li ikad usporedili svoju brzinu s brzinom drugog tima bez potvrde da se naše definicije stavki i granularnost zaista podudaraju?** Nepravedna usporedba ovdje može pritisnuti tim da igra vlastite brojeve samo da izgleda usporedivo, odjekujući isti rizik koji ova knjiga već imenuje za učestalost postavljanja.

4. **Je li naša raspodjela toka zadnjih nekoliko razdoblja odlazila u jednom smjeru i je li netko to namjerno odlučio?** Spor pomak lako je propustiti razdoblje po razdoblje. Nacrtajte nekoliko razdoblja zajedno i iskreno potražite trend prije nego pretpostavite da je trenutna podjela stabilna.

5. **Kad bi netko htio napuhati našu brzinu toka bez obavljanja više stvarnog posla, koji je najlakši način i bi li naše trenutno izvještavanje to uhvatilo?** Prođite specifičnu mehaniku dijeljenja teških stavki u lake i raspravite bi li vaša nadzorna ploča zaista otkrila taj obrazac.

6. **Stižu li naši brojevi brzine i raspodjele ikad zajedno do poslovnih dionika ili prema gore putuje samo naslov brzine?** Načelo uparivanja štiti od krivog čitanja samo ako obje polovice vide ljudi koji donose odluke iz podataka.

## Pogled po sektorima

**Startup.** Brzinu toka obično je lako neformalno pratiti na ovoj razini, jer cijeli tim već ima grubi osjećaj propusnosti. Korisna disciplina je uparivanje s raspodjelom čak i neformalno, da osnivač ne zamijeni rastući broj zatvorenih tiketa za pravi napredak značajki kad brojem zapravo dominira rano popravljanje grešaka.

**Malo poduzeće.** Pratite brzinu i raspodjelu zajedno iz bilo kojeg laganog alata koji već koristite za klasifikaciju stavki toka (tema 2.2); na ovoj razini ne treba posvećena analitička platforma. Navika da ih se uvijek gleda jedno uz drugo važnija je od sofisticiranosti alata.

**Veliko poduzeće.** Usporedba brzine kroz tokove vrijednosti primamljiva je na ovoj razini za postavljanje prioriteta na razini portfelja, i tu je također rizik pravednosti najveći, jer različite linije proizvoda opravdano imaju vrlo različitu granularnost stavki. Uložite u potvrdu usporedivih definicija prije nego koristite usporedbe brzine za opravdanje odluka o ulaganju među timovima.

**Vlada.** Brzina toka uparena s raspodjelom daje javnosektorskom tehnološkom vođi mnogo jaču bazu dokaza za izvještavanje o isporučenom učinku nadzornim tijelima nego sama sirova propusnost, jer može pokazati ne samo koliko je isporučeno, nego i da mješavina odražava namjernu, obranjivu raspodjelu kroz novu funkcionalnost, otklanjanje grešaka i upravljanje rizikom.

## Primjeri

**Veliko poduzeće.** Platformski tim jednog softverskog dobavljača izvještavao je o stalno rastućoj brzini toka tri uzastopna kvartala, trendu koji je vodstvo slavilo kao ubrzavanje isporuke. Pomnije gledanje raspodjele toka, zatraženo tek nakon eskalacije kupca zbog ponavljajućih grešaka, otkrilo je da je udio "značajki" u toj rastućoj brzini zapravo pao sa 70% na 45% u istom razdoblju, a stavke popravaka grešaka punile su prazninu. Tim je isporučivao više stavki, ali sve manji udio njih bio je nova vrijednost; ostalo je bio ponovni rad koji je sam grafikon brzine potpuno zaklonio.

**Vlada.** Tim podatkovne platforme nacionalne agencije za statistiku pratio je brzinu toka kao primarnu metriku isporuke za godišnje izvješće svom nadzornom odboru. Kad je član odbora pitao koji proporcija te brzine predstavlja novu sposobnost okrenutu javnosti, tim je otkrio da nikad nije razložio broj po vrsti stavke toka i nije mogao odgovoriti izravno. Agencija je potom usvojila uparene izvještaje brzine i raspodjele, koji su otkrili da su rad na riziku i usklađenosti, potaknut novom uredbom o zaštiti podataka, opravdano potrošili rastući udio kapaciteta, obranjivu raspodjelu koju je odbor spremno prihvatio nakon što je izričito prikazana umjesto da ostane implicitna u neobjašnjenom padu brzine.

## Poslovni argument: motivi, ROI i TCO

Povrat uparivanja brzine s raspodjelom je iskreniji, obranjiviji prikaz isporučenog učinka nego što ijedan broj sam daje. Gornji primjer softverskog dobavljača, otkrivanje da rastuća brzina zapravo odražava padajući izlaz značajki, upravo je vrsta krivog čitanja koju ovo uparivanje sprječava, a rano hvatanje tog obrasca daleko je jeftinije nego otkrivanje tek nakon što problem kvalitete okrenut kupcima prisili pitanje.

Ukupni trošak vlasništva je minimalan nakon što je klasifikacija stavki toka (tema 2.2) već uspostavljena: raspodjela je jednostavna agregacija već klasificiranih stavki, a disciplina prikazivanja obje metrike zajedno je konvencija izvještavanja, a ne tehničko ulaganje. Većina troška preporuka ove teme već je plaćena kad je organizacija usvojila iskrenu klasifikaciju stavki toka.

## Anti-obrasci i zamke

- **Izvještavanje brzine toka bez raspodjele:** vektor igranja u središtu ove teme. Tim pod pritiskom isporuke može povećati broj stavki preferirajući male, lake radove na značajkama i izbjegavajući teže stavke duga, rizika ili grešaka, ili dijeljenjem velikih stavki na mnogo malih, a grafikon brzine prikazan sam čitat će se kao ubrzanje, a ne stvarni pomak u onome što se isporučuje. Zaštitna ograda je ista disciplina uparivanja koju tema 1.2 traži kroz cijelu ovu knjigu: nikad ne prikazujte brzinu bez raspodjele i povremeno provjeravajte prosječnu veličinu stavke uz broj da uhvatite dijeljenje posebno.
- **Usporedba brzine kroz tokove vrijednosti s različitom granularnošću stavki:** proizvodi nepravednu, varljivu usporedbu.
- **Tretiranje raspodjele jednog razdoblja kao stabilne:** propušta spor, značajan pomak koji otkriva samo pogled na trend.
- **Puštanje da samo naslov brzine dopre do poslovnih dionika:** gubi svu zaštitnu vrijednost načela uparivanja.
- **Ignoriranje prosječne veličine stavke dok se slavi rastuća brzina:** propušta specifičan potpis igranja zamjenom.
- **Postavljanje cilja brzine bez ikakvog osvrta na raspodjelu:** poziva na upravo ono igranje na koje ova tema izričito upozorava.

## Model zrelosti

- **Razina 1, Pokretanje:** Brzina toka, ako se prati, izvještava se sama bez podataka o raspodjeli, a nitko nije provjerio igranje zamjenom.
- **Razina 2, Razvoj:** Neki timovi prate raspodjelu, ali nije dosljedno uparena s brzinom u izvještavanju niti pregledavana kao trend.
- **Razina 3, Standardizacija:** Brzina i raspodjela uvijek se izvještavaju zajedno, gledaju kao trendovi, uz praćenje prosječne veličine stavke da se uhvati igranje zamjenom.
- **Razina 4, Upravljanje:** Pomak raspodjele istražuje se proaktivno prije nego postane problem kvalitete ili sigurnosti, a usporedbe brzine kroz tokove vrijednosti rade se tek nakon potvrde istinski usporedivih definicija stavki.
- **Razina 5, Orkestracija:** Brzina i raspodjela izravno informiraju odluke o ulaganju na razini portfelja, a organizacija može pokazati specifične slučajeve u kojima je pomak raspodjele uhvaćen i ispravljen prije nego je izazvao vidljiv neuspjeh.

## Ideje za raspravu

1. Uključuje li naše izvještavanje o brzini toka uvijek raspodjelu ili smo ikad pokazali jedno bez drugog?
2. Je li se naša prosječna veličina stavke toka nedavno pomaknula uz promjenu brzine?
3. Bismo li znali da je naša raspodjela toka zadnjih nekoliko kvartala stalno odlazila u jednom smjeru?
4. Što bi trebalo da netko napuhne našu brzinu bez isporuke više stvarne vrijednosti i bismo li to primijetili?

## Ključni zaključci

- **Brzina toka** mjeri propusnost; **raspodjela toka** mjeri kakav rad ta propusnost predstavlja. Izvještavajte ih zajedno, uvijek.
- Ovo uparivanje izravna je primjena **načela zaštitne ograde** iz teme 1.2: nikad ne pokazujte broj brzine bez konteksta što je koštala.
- Središnji vektor igranja ove teme je **izvještavanje samo brzine**, što može sakriti pomak prema lakom radu na značajkama ili dijeljenju stavki koje napuhava broj bez proporcionalne vrijednosti.
- **Pomak raspodjele** najvidljiviji je kao trend kroz nekoliko razdoblja, a ne u snimku bilo kojeg pojedinog razdoblja.
- **Usporedbe brzine kroz tokove vrijednosti** trebaju istinski usporedive definicije stavki da budu pravedne; bez toga više zavaravaju nego informiraju.

## Reference i dodatna literatura

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
