# 4.2 Pokrivenost testovima i učinkovitost testova

## Pregled i motivacija

**[Pokrivenost testovima](https://en.wikipedia.org/wiki/Code_coverage)** (test coverage) mjeri postotak koda izvršenog skupom testova: pokrivenost redaka, pokrivenost grana ili strože pokrivenost putova. To je jedna od najšire praćenih metrika u cijeloj ovoj knjizi, jeftina za izračun, lako vizualizirana kao jedan postotak i, posljedično, jedna od najčešće igranih, upravo na način koji tema 1.2 predviđa za svaku metriku koja postane cilj. Skup testova može postići visoku pokrivenost dok ne provjerava gotovo ništa smisleno, jer pokrivenost mjeri je li se kod izvršio tijekom pokretanja testova, a ne je li test zaista provjerio da se kod ponašao ispravno.

Taj jaz između pokrivenosti i istinske učinkovitosti testova nije sitna fusnota; to je središnja briga ove teme. Test koji poziva funkciju i ne tvrdi ništa o njezinu rezultatu povećava pokrivenost identično kao test koji temeljito provjerava ponašanje funkcije kroz rubne slučajeve. Popravak koji ova tema preporučuje, **mutacijsko testiranje** (mutation testing), koje namjerno uvodi male, umjetne greške u kod i provjerava hvata li ih skup testova zaista, izravan je odgovor na taj jaz, a ova tema ga tretira kao nužnu dopunu pokrivenosti, a ne neobavezan dodatak.

Za velike timove ciljevi pokrivenosti često se usvajaju u cijeloj organizaciji kao vrata kvalitete, upravo vrsta poticane, visokovidljive metrike za koju tema 1.2 upozorava da je najizloženija igranju. Poduzeća i vladine organizacije koje postavljaju opći zahtjev postotka pokrivenosti bez uparene provjere učinkovitosti u stvari potiču upravo obrazac igranja pragova koji ova knjiga opisuje: trivijalne testove pisane isključivo da se dosegne broj, bez odgovarajućeg poboljšanja stvarnog sprječavanja grešaka.

## Ključna načela

- **Pokrivenost mjeri izvršavanje, a ne provjeru.** Redak koji test pokrene ne govori ništa o tome je li test provjerio nešto smisleno o njemu.
- **Cilj pokrivenosti bez provjere učinkovitosti je udžbenički postav Goodhartova zakona** (tema 1.2): broj se poboljšava dok istinska kvaliteta ne.
- **Mutacijsko testiranje je nužna dopuna pokrivenosti**, a ne zamjena; koristite oboje zajedno.
- **Pokrivenost je korisnija kao donja granica nego kao cilj za maksimiziranje.** Nizak broj otkriva istinski netestiran kod; jurenje 100% često proizvodi opadajući ili negativan povrat.
- **Pokrivenost kritičnih putova važnija je od ujednačene, opće pokrivenosti.** Nema sav kod jednak rizik ako zakaže.

## Preporuke

### Koristite pokrivenost da pronađete netestiran kod, a ne kao cilj za maksimiziranje

Izvješće o pokrivenosti tretirajte prvenstveno kao kartu onoga što nema nikakav test, što je istinski korisna informacija, umjesto kao ocjenu koju treba gurati prema 100%. Kod s nultom pokrivenošću stvaran je jaz vrijedan zatvaranja; granična vrijednost guranja pokrivenosti s 85% na 95% obično je daleko niža i često nije vrijedna truda, posebno ako taj trud proizvodi testove male vrijednosti samo da se dosegne viši broj.

### Uparite svaki cilj pokrivenosti s mutacijskim testiranjem

Alati za **mutacijsko testiranje** automatski uvode male greške u vaš kod, okretanje operatora usporedbe, promjenu granice, a zatim pokreću vaš skup testova protiv svake mutirane verzije. Skup testova koji "ubija" (pada na) većinu mutanata istinski provjerava ponašanje; skup testova s visokom pokrivenošću redaka ali niskom stopom ubijanja mutanata izvršava kod bez smislene provjere. To uparivanje je najučinkovitija pojedinačna zaštitna ograda protiv igranja ciljeva pokrivenosti, a ova ga knjiga preporučuje kao standardnu praksu, a ne naprednu ili neobaveznu tehniku.

### Prvo prioritizirajte pokrivenost i mutacijsko testiranje na kritičnim putovima

Nema sav kod jednak rizik. Put obrade plaćanja, provjera autentifikacije ili skripta za migraciju podataka zaslužuje daleko strože testiranje od rijetko korištenog administrativnog izvješća. Umjesto jurenja ujednačene pokrivenosti kroz cijelu kodnu bazu, identificirajte svoje putove koda najvećeg rizika i najveće posljedice i na njih prvo koncentrirajte trud i pokrivenosti i mutacijskog testiranja, prihvaćajući nižu pokrivenost na istinski niskorizičnom kodu kao namjeran, informiran kompromis, a ne previd.

### Pazite na specifične obrasce igranja pokrivenosti

Najčešći načini na koje se pokrivenost igra, kad postane cilj, uključuju: testove koji pozivaju funkciju ali ne tvrde ništa smisleno o rezultatu (igranje pragova iz teme 1.2 primijenjeno na ovu metriku), onemogućavanje ili brisanje testova koji padaju umjesto popravljanja temeljnog problema i potpuno isključivanje koda koji je teško testirati iz izračuna pokrivenosti umjesto rješavanja zašto ga je teško testirati. Povremeno izravno revidirajte uzorak testova, čitajući njihove stvarne tvrdnje (assertions), umjesto oslanjanja samo na postotak pokrivenosti.

### Postavite donju granicu pokrivenosti, a ne gornju, u svom CI cjevovodu

Konfigurirajte svoj cjevovod izgradnje da padne ako pokrivenost za novi kod padne ispod dogovorene donje granice, sprječavajući regresiju, umjesto zahtijevanja da svaka promjena gura ukupni broj više. Ta razlika je važna: donja granica štiti od nazadovanja bez stvaranja jednakog neumoljivog pritiska prema gore koji proizvodi testove male vrijednosti pisane isključivo da broj još malo podignu.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Samo postotak pokrivenosti | Jeftino, jednostavno, široko podržano alatima | Lako se igra; mjeri izvršavanje, a ne provjeru |
| Pokrivenost plus mutacijsko testiranje | Provjerava da testovi zaista provjeravaju ponašanje, odupire se igranju | Računalno skuplje; traži ulaganje u alate |
| Ujednačen cilj pokrivenosti kroz kodnu bazu | Jednostavno za iskazati i provoditi | Troši trud na niskorizičan kod; premalo ulaže razmjerno riziku drugdje |
| Pokrivenost temeljena na riziku, kritični putovi prvi | Koncentrira trud gdje je najvažniji | Traži prosudbu za ispravno prepoznavanje istinski kritičnih putova |

Središnja napetost je **jednostavnost naspram iskrenosti**. Jedan postotak pokrivenosti lako je izvijestiti i lako postaviti kao cilj, ali ta jednostavnost je upravo ono što ga čini tako lako igranim kad postane poticani broj. Riješite napetost prihvaćanjem dodatne složenosti mutacijskog testiranja i prioritizacije temeljene na riziku kao cijene iskrenog signala i izričitim priopćavanjem timu zašto je niži ukupni broj pokrivenosti, ispravno koncentriran na kritične putove i potkrijepljen snažnom stopom ubijanja mutanata, vrjedniji od višeg, ravnomjernije raspoređenog ali manje učinkovito provjerenog.

## Pitanja za raspravu s timom

1. **Kolika je naša stopa ubijanja mutanata na našim putovima koda najvećeg rizika i kako se uspoređuje s našim postotkom pokrivenosti na istom kodu?** Veliki jaz između visokog broja pokrivenosti i niske stope ubijanja mutanata najjasniji je mogući znak da vam sama pokrivenost ne govori ono što mislite da govori.

2. **Jesmo li ikad napisali test prvenstveno da povećamo broj pokrivenosti, s malo stvarnog razmišljanja o tome što treba provjeravati?** Budite iskreni; to se događa češće nego što timovi vole priznati, posebno pod pritiskom roka kad vrata pokrivenosti blokiraju spajanje.

3. **Je li naš trud pokrivenosti koncentriran na naše putove koda najvećeg rizika ili raspoređen ujednačeno bez obzira na posljedicu ako taj kod zakaže?** Mapirajte svoju trenutnu raspodjelu pokrivenosti prema iskrenoj procjeni rizika svoje kodne baze i potražite neslaganje.

4. **Jesmo li ikad onemogućili ili izbrisali test koji pada umjesto popravka temeljnog problema koji je otkrio?** To je jedan od najštetnijih oblika igranja pokrivenosti, jer aktivno uklanja stvarnu zaštitu dok se prijavljeni broj pokrivenosti jedva može pomaknuti.

5. **Provodi li naš CI cjevovod donju granicu pokrivenosti za novi kod ili gura prema sve višoj gornjoj granici bez obzira na opadajući povrat?** Raspravite stvara li dizajn vaših vrata pravi poticaj, zaštitu od regresije, ili pogrešan, neumoljiv pritisak prema gore koji nagrađuje punjenje testovima male vrijednosti.

6. **Koji je kod u našoj kodnoj bazi isključen iz izračuna pokrivenosti i je li to isključivanje opravdano ili skriva stvaran jaz u testiranju?** Pregledajte svoju stvarnu konfiguraciju isključenja; uobičajeno je da ovaj popis tiho raste kroz vrijeme bez da itko ponovno provjerava je li svako isključenje još opravdano.

## Pogled po sektorima

**Startup.** Formalni ciljevi pokrivenosti često su nepotrebni ovako rano; usmjerite trud pisanja testova izravno na svoje najrizičnije, poslovno najkritičnije putove koda (obično logika plaćanja ili osnovnog tijeka rada) umjesto jurenja općeg postotka kroz kodnu bazu koja se još brzo mijenja i koja bi uskoro mogla biti znatno prepisana.

**Malo poduzeće.** Većina CI platformi automatski izvještava pokrivenost uz minimalan trošak postavljanja; koristite je prvenstveno da uočite potpuno netestiran kritičan kod umjesto jurenja specifičnog ciljnog postotka, a mutacijsko testiranje razmotrite tek kad imate inženjerski kapacitet da djelujete po onome što otkrije.

**Veliko poduzeće.** Opći ciljevi pokrivenosti u cijeloj organizaciji česta su i posljedična pogreška na ovoj razini, jer potiču upravo igranje koje ova tema opisuje kroz desetke timova istodobno. Uspostavite očekivanja pokrivenosti temeljena na riziku koja variraju prema kritičnosti usluge i uložite u infrastrukturu mutacijskog testiranja posebno za svoje sustave najvećeg rizika.

**Vlada.** Zahtjevi pokrivenosti ponekad se pojavljuju u dokumentaciji nabave ili usklađenosti kao gruba, lako određena zamjena za osiguranje kvalitete. Gdje je moguće, uparite svaki ugovorno traženi postotak pokrivenosti sa zahtjevom učinkovitosti temeljenim na mutacijskom testiranju ili greškama, da ugovorni poticaj ne nagradi nehotice upravo punjenje testovima male vrijednosti protiv kojeg ova tema upozorava.

## Primjeri

**Veliko poduzeće.** Vodstvo jedne e-trgovinske platforme postavilo je zahtjev pokrivenosti od 95% za sav novi kod na razini cijele tvrtke, provođen kao tvrda CI vrata. Revizija dvije godine kasnije, potaknuta valom produkcijskih grešaka u navodno dobro testiranom kodu, pronašla je stopu ubijanja mutanata ispod 40% kroz velik dio kodne baze: timovi su pisali testove koji su izvršavali putove koda bez smislenog tvrđenja o njihovu ponašanju, isključivo da zadovolje vrata pod pritiskom roka. Tvrtka je zamijenila opći zahtjev pokrivenosti politikom po razinama rizika: stroga pokrivenost plus obvezno mutacijsko testiranje iznad praga stope ubijanja od 80% za kod plaćanja i autentifikacije i mnogo lakša donja granica pokrivenosti za niskorizične interne alate, što je i smanjilo utrošeni trud testiranja i mjerljivo poboljšalo stope grešaka u istinski kritičnim putovima.

**Vlada.** Sustav za utvrđivanje prava na naknade jedne agencije za javno zdravstvo ugovorno je morao održavati 90% pokrivenosti testovima prema ugovoru s razvojnim dobavljačem. Pregled nakon incidenta, nakon značajne greške u izračunu prava koja je isporučena unatoč ispunjenom zahtjevu pokrivenosti, pokazao je da je specifična funkcija odgovorna postigla pokrivenost u potpunosti testovima koji su pozivali funkciju s valjanim ulazima ali nikad nisu testirali rubne uvjete ni nevaljane ulaze, upravo gdje se greška dogodila. Revidirani ugovor agencije s dobavljačem sada traži dokumentiranu ocjenu mutacijskog testiranja uz pokrivenost za svaki kod izračuna prava, zatvarajući specifičan jaz koji je dopustio da usklađeno ali neučinkovito testiranje zadovolji ugovor.

## Poslovni argument: motivi, ROI i TCO

Povrat uparivanja pokrivenosti s mutacijskim testiranjem je hvatanje jaza između prividne i stvarne kvalitete testova prije nego košta produkcijsku grešku. Gornji primjer e-trgovine jasno pokazuje obrazac: sam zahtjev pokrivenosti proizveo je lažan osjećaj sigurnosti koji je val grešaka na kraju razotkrio uz daleko veći trošak od ulaganja u mutacijsko testiranje koje bi jaz uhvatilo ranije.

Ukupni trošak vlasništva uključuje računalni trošak mutacijskog testiranja, koje je skuplje za pokretanje od jednostavne instrumentacije pokrivenosti i stoga se obično rezervira za kod kritičnih putova, a ne cijelu kodnu bazu, plus inženjersko vrijeme za tumačenje i djelovanje po rezultatima. Taj je trošak opravdan specifično za kod najvećeg rizika, gdje je trošak neotkrivenog jaza u učinkovitosti testova najviši.

## Anti-obrasci i zamke

- **Tretiranje postotka pokrivenosti kao izravne presude o kvaliteti:** mjeri izvršavanje, a ne provjeru.
- **Pisanje testova prvenstveno da se zadovolje vrata pokrivenosti:** proizvodi upravo obrazac igranja pragova male vrijednosti protiv kojeg tema 1.2 upozorava.
- **Onemogućavanje ili brisanje testova koji padaju umjesto popravljanja temeljnog problema:** uklanja stvarnu zaštitu dok jedva utječe na prijavljeni broj.
- **Primjena ujednačenog cilja pokrivenosti bez obzira na rizik koda:** troši trud na niskorizičan kod i premalo ulaže u istinski kritične putove.
- **Tiho rastući popis isključenja kroz vrijeme:** skriva stvarne jazove testiranja iza tehnički točne ali zavaravajuće brojke pokrivenosti.
- **Jurenje gornje granice pokrivenosti umjesto donje:** stvara neumoljiv pritisak prema gore koji nagrađuje punjenje testova umjesto istinske provjere.

## Model zrelosti

- **Razina 1, Pokretanje:** Pokrivenost se ne mjeri ili se mjeri nedosljedno bez donje granice, cilja ili provjere učinkovitosti.
- **Razina 2, Razvoj:** Cilj pokrivenosti postoji i prati se, ali nikakvo mutacijsko testiranje ni prioritizacija temeljena na riziku ne informira kako se raspodjeljuje trud.
- **Razina 3, Standardizacija:** Donje granice pokrivenosti dosljedno se provode u CI-ju, uz prioritizaciju temeljenu na riziku koja usmjerava gdje se koncentrira trud pokrivenosti.
- **Razina 4, Upravljanje:** Mutacijsko testiranje pokreće se na kodu kritičnih putova, uz praćeni prag stope ubijanja koji se mora ispuniti uz pokrivenost, a popisi isključenja povremeno se revidiraju.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifična smanjenja grešaka praćena do prioritizacije informirane mutacijskim testiranjem, a podaci o pokrivenosti i učinkovitosti zajedno izravno informiraju odluke o ulaganju u testiranje.

## Ideje za raspravu

1. Kolika je naša stopa ubijanja mutanata na našem pojedinačno najkritičnijem putu koda i znamo li je uopće?
2. Jesmo li ikad napisali test male vrijednosti isključivo da zadovoljimo vrata pokrivenosti?
3. Je li naš trenutni trud pokrivenosti koncentriran gdje je rizik najviši ili ravnomjerno raspoređen?
4. Koji je kod trenutno isključen iz izračuna pokrivenosti i je li to isključivanje još opravdano?
5. Bi li se ulaganje u mutacijsko testiranje našeg sustava najvećeg rizika isplatilo svog računalnog troška?

## Ključni zaključci

- Pokrivenost testovima mjeri **izvršavanje, a ne provjeru**; pokriven redak ne govori ništa o tome je li smisleno provjeren.
- Uparite pokrivenost s **mutacijskim testiranjem** da potvrdite da testovi zaista hvataju stvarne greške, a ne samo da pokreću kod.
- Koncentrirajte trud testiranja na **kritične, visokorizične putove** umjesto jurenja ujednačene pokrivenosti kroz cijelu kodnu bazu.
- Koristite pokrivenost kao **donju granicu za zaštitu od regresije**, a ne gornju granicu za neumoljivo maksimiziranje.
- Pazite na specifične obrasce igranja pokrivenosti: **testove male vrijednosti, onemogućene testove koji padaju i tiho rastuće popise isključenja**.

## Reference i dodatna literatura

- *Working Effectively with Legacy Code*, autor Michael Feathers (strategija pokrivenosti testovima za postojeće kodne baze koje je teško testirati).
- Jia, Yue, i Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): sveobuhvatan pregled tehnika mutacijskog testiranja i njihove učinkovitosti.
- *xUnit Test Patterns*, autor Gerard Meszaros (obrasci dizajna testova relevantni za pisanje istinski učinkovitih, a ne samo pokrivenost zadovoljavajućih testova).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (odnos praksi testiranja i učinka isporuke).
