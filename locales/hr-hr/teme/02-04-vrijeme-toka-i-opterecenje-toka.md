# 2.4 Vrijeme toka i opterećenje toka

## Pregled i motivacija

**Vrijeme toka** (flow time) je ukupno proteklo vrijeme od trenutka kad stavka toka (tema 2.2) uđe u tok vrijednosti do trenutka kad je isporučena, mjereći odzivnost kroz cijeli put od utvrđene poslovne potrebe do kupca koji prima vrijednost. **Opterećenje toka** (flow load) je ukupan broj stavki toka koje su u svakom trenutku aktivne ili čekaju u toku vrijednosti, naziv Flow Frameworka za ono što tema 2.5 zove posao u tijeku. Zajedno su to dvije metrike Flow Frameworka koje se najizravnije vežu na matematiku redova čekanja, jer opterećenje toka ne korelira samo s vremenom toka, nego ga matematički određuje.

Taj je odnos **[Littleov zakon](https://en.wikipedia.org/wiki/Little%27s_law)**, dokaz iz teorije redova čekanja (tema 2.7 ga pokriva u cijelosti) koji kaže da je prosječan broj stavki u stabilnom sustavu jednak prosječnoj stopi dolaska pomnoženoj prosječnim vremenom koje svaka stavka provede u sustavu. Primijenjeno ovdje: opterećenje toka jednako je stopi dolaska pomnoženoj s vremenom toka. Ovo je najkorisnija pojedinačna činjenica u ovoj temi, jer pretvara argument koji je nekad bio kvalitativan, "preopterećeni smo, stvari traju predugo", u dokazivi, kvantitativni koji poslovni vođa ne može lako odbaciti: ako opterećenje toka raste dok stopa dolaska ostaje ravna, vrijeme toka zajamčeno će također rasti, a ne samo vjerojatno.

Za velike timove ovo je često najuvjerljiviji pojedinačni broj u cijelom okviru. Poslovni vođa koji se opire ideji da kaže ne novom poslu, jer se svaki zahtjev pojedinačno čini opravdanim, često će prihvatiti da preopterećenje toka vrijednosti dokazivo usporava svaku stavku koja je već u njemu, nakon što se opterećenje toka prati i odnos prema vremenu toka pokaže izravno, a ne raspravlja apstraktno. Poduzeća koja žongliraju mnogim istodobnim strateškim inicijativama i vladini programi koji vode desetke paralelnih radnih tokova ovise o ovom dokazu, a ne samo o intuiciji iza njega, da opravdaju odbijanje započinjanja više posla odjednom.

## Ključna načela

- **Opterećenje toka matematički određuje vrijeme toka, putem Littleova zakona.** To nije korelacija; to je dokaz koji vrijedi za svaki stabilni tok vrijednosti.
- **Vrijeme toka obuhvaća cijeli tok vrijednosti, a ne samo inženjerstvo.** Počinje kad se utvrdi poslovna potreba, a ne kad inženjerstvo preuzme posao, što cycle time iz teme 2.6 zatim dalje razlaže.
- **Rastuće opterećenje toka najranije je upozorenje na rastuće vrijeme toka.** Budući da je odnos dokaziv, opterećenje toka može se pratiti kao vodeći pokazatelj, a ne otkriti tek nakon što se vrijeme toka već pogoršalo.
- **Ulazna točka toka vrijednosti mora biti fiksirana i dokumentirana.** Gdje sat vremena toka počinje definicijski je izbor izložen istom riziku igranja kao i svaka druga granica metrike u ovoj knjizi.
- **Poslovni vođa može djelovati izravno na opterećenje toka.** Za razliku od vremena toka, koje je zaostajuće mjerenje, opterećenje toka je poluga: reći ne započinjanju novog posla radnja je dostupna danas.

## Preporuke

### Fiksirajte i dokumentirajte ulaznu točku toka vrijednosti prije mjerenja vremena toka

Izričito odlučite počinje li vrijeme toka kad se poslovna potreba prvi put utvrdi, kad se formalno odobri ili kad inženjerstvo započne rad, i dokumentirajte taj izbor na isti način koji tema 1.4 preporučuje za svaku povelju o metrikama. Ova jedna odluka određuje mjeri li vrijeme toka istinsku odzivnost od početka do kraja ili samo uži dio koji inženjerstvo kontrolira, a naknadna promjena definicije bez objave središnji je rizik igranja ove teme.

### Pratite opterećenje toka kontinuirano, a ne periodično

Budući da je opterećenje toka, putem Littleova zakona, vodeći pokazatelj vremena toka koje tek dolazi, pratite ga kao živ, kontinuirano ažuriran broj, a ne periodični snimak. Opterećenje toka koje već tjednima raste do trenutka kad ga netko provjeri već je jednako tako dugo tiho produljivalo vrijeme toka, nevidljivo, prije nego je metrika sustigla.

### Koristite Littleov zakon izričito kad zagovarate ograničenje WIP-a ili povećanje kapaciteta

Kad iznosite argument za započinjanje manje istodobnog posla ili dodavanje kapaciteta, predstavite stvarnu jednadžbu, a ne samo preporuku: opterećenje toka jednako je stopi dolaska puta vrijeme toka, pa ako je stopa dolaska približno fiksna, smanjenje opterećenja toka zajamčeno smanjuje vrijeme toka. To je znatno jači argument skeptičnom dioniku nego nekvantificirana tvrdnja da smo "preopterećeni", jer je dokaziv, a ne tvrđen.

### Odvojite vrijeme toka od temeljnih uzroka opterećenja toka prije predlaganja popravka

Kad je opterećenje toka visoko, istražite koja vrsta stavke toka (tema 2.2) ga zapravo pokreće: previše istodobno započetih značajki, backlog neriješenih grešaka ili rad na riziku zapeo čekajući zajedničko odobrenje. Svaki uzrok implicira drugačiji popravak, a tretiranje "opterećenje toka je visoko" kao jednog, nediferenciranog problema obično proizvodi generički, neučinkovit odgovor.

### Unakrsno provjerite vrijeme toka prema cycle timeu da izolirate gdje se kašnjenje zaista događa

Budući da vrijeme toka obuhvaća cijeli tok vrijednosti, a cycle time (tema 2.6) pokriva samo njegov inženjerski dio, usporedite ih izravno. Veliki jaz između vremena toka i cycle timea znači da se većina kašnjenja događa prije nego inženjerstvo uopće vidi posao, u redovima odobrenja, backlogovima prioritizacije ili predajama među timovima, što upućuje na vrlo različit popravak od jaza koncentriranog unutar samog inženjerstva.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Mjerenje vremena toka samo od preuzimanja u inženjerstvu | Jednostavno, odgovara postojećoj instrumentaciji cycle timea | Propušta kašnjenje prije inženjerstva, podcjenjuje pravu odzivnost |
| Mjerenje vremena toka od istinskog utvrđivanja poslovne potrebe | Hvata pravu odzivnost od početka do kraja | Traži instrumentiranje faza izvan izravne kontrole inženjerstva |
| Periodični snimci opterećenja toka | Jeftino povremeno izračunati | Propušta vrijednost vodećeg pokazatelja; rastuće opterećenje ostaje neprimijećeno predugo |
| Kontinuirano praćenje opterećenja toka | Živ, djelotvoran vodeći pokazatelj | Traži stalnu integraciju alata, a ne samo povremeno izvješće |

Središnja napetost je **opseg naspram dosega instrumentacije**. Mjerenje vremena toka samo od preuzimanja u inženjerstvu daleko je lakše instrumentirati, jer ponovno koristi podatke o cycle timeu koje tema 2.6 već prikuplja, ali tiho podcjenjuje pravu odzivnost ignorirajući sve što se događa prije nego inženjerstvo vidi posao. Riješite napetost započinjanjem s užim, inženjerski ograničenim mjerenjem ako je to sve što danas možete instrumentirati, ali proširenje početne točke vremena toka uzvodno, u utvrđivanje poslovne potrebe i prioritizaciju, tretirajte kao bliski prioritet, a ne trajno ograničenje.

## Pitanja za raspravu s timom

1. **Gdje naš sat vremena toka zapravo danas počinje i slažu li se svi u organizaciji da je to prava početna točka?** Neslaganje između mjesta gdje dionici pretpostavljaju da sat počinje i mjesta gdje zaista počinje čest je, tihi izvor nepovjerenja u metriku. Potvrdite da dokumentirana definicija odgovara zajedničkom razumijevanju.

2. **Jesmo li ikad provjerili zadovoljavaju li naše izmjereno opterećenje toka, stopa dolaska i vrijeme toka zapravo Littleov zakon?** Ako se otprilike ne uravnotežuju, jedan od tri broja mjeri se nedosljedno. Prođite stvarne brojeve zajedno umjesto pretpostavke da bi provjera prošla.

3. **Pratimo li opterećenje toka kontinuirano ili bi postojan porast prošao neprimijećeno tjednima prije nego ga netko provjeri?** Vodeći pokazatelj štiti vas samo ako ga netko zaista gleda gotovo u stvarnom vremenu, a ne samo pregledava u tromjesečnom izvješću.

4. **Kad opterećenje toka raste, možemo li reći koja ga vrsta stavke toka zapravo pokreće ili se čita kao jedan nediferenciran broj?** Generička dijagnoza "preopterećeni smo" proizvodi generički, često neučinkovit odgovor. Provjerite može li vaša trenutna instrumentacija zaista pripisati rastuće opterećenje specifičnom uzroku.

5. **Koliko je velik jaz između našeg vremena toka i našeg cycle timea i sugerira li taj jaz da se većina kašnjenja događa prije ili nakon što inženjerstvo vidi posao?** Ova usporedba često otkriva da najveća prilika za poboljšanje leži potpuno izvan kontrole samog inženjerstva.

6. **Je li itko ikad tiho suzio našu početnu točku vremena toka da broj izgleda bolje, a da ta promjena nije dokumentirana ni objavljena?** Ovo je središnji rizik igranja ove teme izrečen izravno. Iskreno pitajte je li vaša definicija ikad tako odlutala.

## Pogled po sektorima

**Startup.** Opterećenje toka obično je nisko jednostavno jer nema dovoljno ljudi da istodobno započnu mnogo posla, ali isti matematički odnos i dalje vrijedi čim osnivač ili vodeći inženjer postane osobno usko grlo za mnoge istodobne inicijative. Pratite opterećenje toka neformalno čak i bez posvećenih alata, jer Littleov zakon vrijedi bez obzira na mjerilo.

**Malo poduzeće.** Jednostavan, zajednički popis svega što je trenutno aktivno obično je dovoljan za izračun opterećenja toka bez posvećenog softvera za upravljanje tokom vrijednosti. Korisna navika je provjeravati ga dovoljno redovito da se rastući broj uhvati rano, a ne otkrije tek kad se vrijeme toka već vidljivo pogoršalo.

**Veliko poduzeće.** Ovdje Littleov zakon zarađuje svoje mjesto kao argument, a ne samo metrika: velika organizacija koja žonglira desetcima istodobnih strateških inicijativa može koristiti dokazivi odnos između opterećenja toka i vremena toka da napravi argument utemeljen na dokazima za redoslijed posla, što čisto kvalitativan argument "previše smo zauzeti" rijetko postiže protiv odlučnog pritiska dionika.

**Vlada.** Višegodišnji programi rutinski nakupljaju veliko, implicitno opterećenje toka kroz mnoge radne tokove, svaki pojedinačno opravdan, bez vidljivosti ukupnog iznosa na razini organizacije. Izravno predstavljanje Littleova zakona, pokazujući da je rast vremena toka samog programa matematički objašnjen vlastitim rastućim opterećenjem toka, često je najjasniji i najuvjerljiviji dostupan dokaz za redoslijed radnih tokova umjesto njihova neograničenog paralelnog vođenja.

## Primjeri

**Veliko poduzeće.** Platformska organizacija jedne medijske tehnološke tvrtke vodila je dvadeset i dvije istodobne strateške inicijative s kapacitetom realnim za otprilike dvanaest, neusklađenost koju nitko nije kvantificirao dok novi potpredsjednik inženjerstva nije zatražio opterećenje toka izravno. Vrijeme toka za medijanu inicijativu poraslo je za 40% tijekom prethodne godine, trend koji je vodstvo pripisivalo "poslu koji postaje teži". Predstavljanje Littleova zakona uz stvarne brojeve opterećenja toka i stope dolaska pokazalo je da je rast potpuno objašnjen samim rastućim opterećenjem toka, bez potrebe za promjenom težine temeljnog posla da ga objasni. Organizacija je poredala inicijative na održivo opterećenje toka, a medijano vrijeme toka palo je za gotovo trećinu unutar dva kvartala.

**Vlada.** Program modernizacije savezne agencije za upravljanje bespovratnim sredstvima nakupio je opterećenje toka kroz desetke paralelnih radnih tokova bez ijednog praćenog ukupnog iznosa, a svaki sponzor radnog toka vjerovao je da je vlastita inicijativa u izolaciji primjereno opremljena. Analiza ureda programa koristeći Littleov zakon pokazala je da se ukupno vrijeme toka programa, vrijeme od odobrenja radnog toka do njegove isporuke, može predvidjeti gotovo točno samo iz njegova ukupnog opterećenja toka, nalaz koji je uvjerio sponzore koji su se godinu dana opirali argumentima o smanjenju prioriteta. Program je usvojio izričito gornje ograničenje opterećenja toka, a novi radni tokovi sada ulaze u red umjesto da odmah započinju bez obzira na trenutno opterećenje.

## Poslovni argument: motivi, ROI i TCO

Povrat zajedničkog praćenja opterećenja toka i vremena toka je dokaziv, a ne samo uvjerljiv argument za redoslijed posla umjesto istodobnog vođenja svega. Gornji primjer medijske tehnološke tvrtke, objašnjavanje cijele regresije vremena toka samo opterećenjem toka, obrazac je koji ova kombinacija pouzdano proizvodi: specifičan, kvantitativan argument uspijeva gdje kvalitativni poziv na "prezauzetost" prije nije uspio protiv stvarnog organizacijskog pritiska za započinjanje više posla.

Ukupni trošak vlasništva nizak je u odnosu na uvjerljivu moć: opterećenje toka traži samo živo brojanje aktivnih i stavki na čekanju, a vrijeme toka traži instrumentiranje ulazne točke toka vrijednosti, rad koji se isplati prvi put kad spriječi organizaciju da se obveže na više istodobnih inicijativa nego što njezin stvarni kapacitet može podržati.

## Anti-obrasci i zamke

- **Tiho sužavanje početne točke vremena toka da broj izgleda bolje:** vektor igranja u središtu ove teme. Pomicanje početka sata s istinskog utvrđivanja poslovne potrebe na kasniju točku, preuzimanje u inženjerstvu, formalno odobrenje, smanjuje vrijeme toka bez ikakve promjene prave odzivnosti i može se događati dovoljno postupno da nijedna pojedina promjena ne izgleda kao namjerna manipulacija. Zaštitna ograda je izričito dokumentiranje ulazne točke u povelji o metrikama (tema 1.4) i povremena revizija prema dokumentiranoj definiciji, ista disciplina koju ova knjiga traži za svaku granicu metrike.
- **Mjerenje opterećenja toka samo periodično:** gubi vrijednost kao vodeći pokazatelj, jer postojan porast može tjednima proći neprimijećeno.
- **Tretiranje opterećenja toka kao jednog nediferenciranog broja:** propušta koja vrsta stavke toka zapravo pokreće preopterećenje, proizvodeći generički umjesto ciljanog odgovora.
- **Ignoriranje jaza između vremena toka i cycle timea:** propušta je li kašnjenje koncentrirano prije ili nakon inženjerstva, što implicira vrlo različite popravke.
- **Zagovaranje smanjenog istodobnog posla bez izričitog predstavljanja Littleova zakona:** kvalitativni poziv daleko je lakše dioniku odbaciti nego kvantitativni, dokazivi odnos.
- **Pretpostavka da se Littleov zakon primjenjuje samo na velikom mjerilu:** vrijedi za svaki stabilni sustav bez obzira na veličinu, uključujući jednu preopterećenu osobu.

## Model zrelosti

- **Razina 1, Pokretanje:** Ni vrijeme toka ni opterećenje toka se ne prate; kašnjenje se raspravlja anegdotalno bez podupirućih podataka.
- **Razina 2, Razvoj:** Vrijeme toka prati se samo od preuzimanja u inženjerstvu, a opterećenje toka provjerava se periodično, a ne kontinuirano.
- **Razina 3, Standardizacija:** Vrijeme toka mjeri se od dokumentirane ulazne točke toka vrijednosti za cijelu organizaciju, a opterećenje toka prati se kontinuirano kao vodeći pokazatelj.
- **Razina 4, Upravljanje:** Littleov zakon koristi se izričito za opravdanje odluka o kapacitetu i redoslijedu, a rastuće opterećenje toka pripisuje se specifičnoj vrsti stavke toka prije predlaganja popravka.
- **Razina 5, Orkestracija:** Organizacija postavlja izričita gornja ograničenja opterećenja toka kroz svoje tokove vrijednosti i može pokazati specifične odluke o redoslijedu, potkrijepljene Littleovim zakonom, koje su mjerljivo poboljšale vrijeme toka.

## Ideje za raspravu

1. Gdje naš sat vremena toka zapravo počinje i je li ta definicija ikad odlutala bez dokumentacije?
2. Zadovoljavaju li naše izmjereno opterećenje toka, stopa dolaska i vrijeme toka otprilike Littleov zakon?
3. Prati li se opterećenje toka dovoljno kontinuirano da bi se postojan porast uhvatio za dane, a ne mjesece?
4. Koji je jaz između našeg vremena toka i cycle timea i što nam taj jaz govori o tome gdje se kašnjenje zaista događa?

## Ključni zaključci

- **Opterećenje toka matematički određuje vrijeme toka**, putem Littleova zakona: opterećenje toka jednako je stopi dolaska puta vrijeme toka, za svaki stabilni tok vrijednosti.
- **Vrijeme toka obuhvaća cijeli tok vrijednosti**, od utvrđivanja poslovne potrebe do isporuke, šire od samo inženjerskog opsega cycle timea (tema 2.6).
- Središnji vektor igranja ove teme je **tiho sužavanje početne točke vremena toka**; zaštitna ograda je dokumentirana, revidirana definicija ulazne točke.
- **Pratite opterećenje toka kontinuirano**, a ne periodično, da funkcionira kao pravi vodeći pokazatelj, a ne zaostajuće otkriće.
- Koristite Littleov zakon **izričito**, a ne samo kao intuiciju, kad zagovarate ograničenje WIP-a, povećanje kapaciteta ili redoslijed istodobnog posla.

## Reference i dodatna literatura

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
