# 5.2 Usvajanje značajki i metrike korištenja

## Pregled i motivacija

**Usvajanje značajki** (feature adoption) mjeri koriste li ljudi za koje je značajka izgrađena zaista tu značajku, kojom stopom i traje li to korištenje kroz vrijeme. To je, vrlo izravno, provjera stvarnosti svega što mjere 2. do 4. dio ove knjige: organizacija može često postavljati, održavati izvrsno iskustvo programera i isporučivati besprijekorno testiran kod, a ipak graditi stvari koje nitko ne želi. Podaci o usvajanju su mjesto gdje inženjerska organizacija doznaje je li se njezin izlaz uopće povezao s ikakvim stvarnim ishodom, što je upravo razlika ulaz-izlaz-ishod koju je uvela tema 1.3, primijenjena na najkonkretniji slučaj u ovoj knjizi: specifičnu, isporučenu značajku.

Središnja briga ove teme je da je podatke o usvajanju, više nego gotovo bilo koju drugu obitelj metrika u ovoj knjizi, lako mjeriti na način koji laska umjesto da informira. Značajka može pokazati impresivno početno usvajanje isključivo iz znatiželje ili prisilne izloženosti (modalni prozor koji se pojavi želi li ga korisnik ili ne), dok istinska, održana isporuka vrijednosti, mjerena time nastavljaju li ljudi koristiti značajku kad novost izblijedi, priča potpuno drugačiju priču. Razlikovanje istinskog usvajanja od privremenog skoka je temeljni tehnički izazov ove teme, a njegovo pogrešno rješavanje rutinski vodi organizacije da slave značajke koje tiho propadaju i napuštaju one koje su tek počinjale pronalaziti svoju publiku.

Za velike timove podaci o usvajanju značajki su ono što prioritizaciju plana razvoja čini utemeljenom na dokazima, a ne vođenom time tko najuvjerljivije zagovara rad vlastitog tima. Poduzeća koja upravljaju velikim portfeljima proizvoda trebaju podatke o usvajanju da identificiraju koja ulaganja zarađuju svoje mjesto; vladine organizacije koje grade digitalne usluge za građane trebaju ih da pokažu da je javno ulaganje proizvelo usluge koje ljudi zaista koriste, a ne samo usluge koje tehnički postoje.

## Ključna načela

- **Početno i održano usvajanje su različiti signali.** Skok iz znatiželje ili prisilne izloženosti nije isto što i istinska, trajna isporuka vrijednosti.
- **Usvajanje treba mjeriti prema publici za koju je izgrađeno**, a ne prema cijeloj bazi korisnika bez razlike.
- **Značajka s niskim usvajanjem nije automatski neuspjeh.** Može biti loše otkrivena, loše ciljana ili jednostavno nova; istražite prije zaključivanja.
- **Zadržavanje korištenja važnije je od jedne snimke usvajanja.** Pratite vraćaju li se ljudi koji su isprobali značajku njoj.
- **Podaci o usvajanju izloženi su igranju kroz prisilnu izloženost ili tamne obrasce (dark patterns).** Broj napuhan time što se značajka teško izbjegava nije istinski signal.

## Preporuke

### Razlikujte početno isprobavanje od održanog zadržavanja

Pratite dva odvojena broja: postotak ciljane publike koji značajku barem jednom isproba (početno usvajanje) i postotak koji je još uvijek koristi nakon smislenog razdoblja, poput četiri ili osam tjedana (zadržano usvajanje). Značajka s visokim početnim isprobavanjem i niskim zadržavanjem sugerira da je pronalazljivost radila ali sama značajka nije isporučila dovoljno vrijednosti da ljudi nastave dolaziti, vrlo različita dijagnoza i vrlo različit popravak od niskog početnog isprobavanja uz visoko zadržavanje, što sugerira istinski vrijednu značajku za koju ne zna dovoljno ljudi.

### Precizno definirajte ciljanu publiku prije mjerenja usvajanja

Usvajanje mjereno prema cijeloj bazi korisnika može zavarati ako je značajka ikad bila namijenjena samo specifičnom segmentu: značajka za administratore poduzeća mjerena prema uglavnom pojedinačnoj bazi korisnika uvijek će izgledati kao da ima užasno usvajanje, bez obzira na to koliko dobro zaista služi ljudima za koje je izgrađena. Izričito definirajte namijenjenu publiku prije lansiranja i mjerite usvajanje prema tom specifičnom nazivniku, a ne ukupnom broju korisnika.

### Istražite nisko usvajanje prije zaključka da je značajka propala

Nizak broj usvajanja ima nekoliko mogućih uzroka koji traže vrlo različite odgovore: značajka istinski nije vrijedna, značajka je vrijedna ali slabo pronalazljiva (korisnici ne znaju da postoji), značajka je vrijedna ali slabo objašnjena (korisnici je vide ali ne razumiju njezinu svrhu) ili je prozor mjerenja jednostavno prekratak da bi sporije usvajana značajka već pronašla svoju publiku. Istražite koji od njih vrijedi prije odluke o daljnjem ulaganju, redizajnu ili ukidanju.

### Pazite na usvajanje napuhano prisilnom izloženošću ili [tamnim obrascima](https://en.wikipedia.org/wiki/Dark_pattern)

Broj usvajanja potaknut time što je značajku teško izbjeći, nametljiv tijek uključivanja, modalni prozor koji korisnik mora odbaciti, zadana postavka koju je teško promijeniti, ne mjeri istinsku isporuku vrijednosti, a slavljenje kao da jest ponavlja obrazac igranja supstitucijom iz teme 1.2 u obliku proizvoda. Uparite sirove brojeve usvajanja sa signalom zadovoljstva ili signalom u stilu Net Promoter za specifičnu značajku gdje je izvedivo, da se prisilna izloženost koja se ne pretvara u istinsko zadovoljstvo uhvati umjesto slavljenja.

### Povežite trendove usvajanja sa specifičnim proizvodnim i inženjerskim odlukama

Kad usvajanje neočekivano raste ili pada, pratite promjenu do specifične odluke, promjene sučelja, promjene zadanih postavki, marketinškog poticaja, poboljšanja ili pogoršanja performansi, umjesto tretiranja kretanja kao neobjašnjene misterije. To povezuje podatke o usvajanju s djelotvornim proizvodnim i inženjerskim učenjem, zatvarajući petlju između specifične promjene i njezina izmjerenog učinka na stvarno korištenje.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Mjerenje prema ukupnoj bazi korisnika | Jednostavno, jedan nazivnik | Zavaravajuće za značajke usmjerene na specifičan segment |
| Mjerenje prema definiranoj ciljanoj publici | Pošteno, točno odražava namijenjeni doseg | Traži namjernu definiciju publike prije lansiranja |
| Samo početno isprobavanje | Brz signal, dostupan brzo nakon lansiranja | Propušta isporučuje li značajka trajnu vrijednost |
| Početno isprobavanje plus zadržavanje | Razlikuje znatiželju od istinske vrijednosti | Traži dulje čekanje (tjedni) prije nego se pojavi puna slika |

Središnja napetost je **brzina naspram iskrenosti**. Podaci o početnom isprobavanju dostupni su gotovo odmah nakon lansiranja i zadovoljavaju organizacijski pritisak za izvještavanjem ranih rezultata, ali sami ne mogu razlikovati znatiželju ili prisilnu izloženost od istinske, trajne vrijednosti. Riješite napetost izvještavanjem početnih podataka o isprobavanju rano i jasno označenih kao preliminarne, uz javnu obvezu na naknadno očitanje zadržavanja u fiksnom, unaprijed određenom intervalu, da se rani entuzijazam ne okamni u neispitanu priču o uspjehu prije nego pravi signal stigne izaći.

## Pitanja za raspravu s timom

1. **Znamo li za našu najnovije isporučenu značajku početno isprobavanje i zadržano korištenje odvojeno ili samo jedan kombiniran broj?** Ako postoji samo kombiniran broj, taj jaz skriva upravo razliku znatiželja-naspram-vrijednosti koju ova tema tretira kao središnju.

2. **Je li naša ciljana publika za tu značajku izričito definirana prije lansiranja i mjerimo li usvajanje prema toj specifičnoj skupini?** Provjerite odgovara li vaš trenutni nazivnik usvajanja onima za koje je značajka zaista izgrađena ili je razrijeđen mjerenjem prema nebitnoj široj populaciji.

3. **Jesmo li za značajku s niskim usvajanjem istražili koji od nekoliko mogućih uzroka, niska vrijednost, slaba pronalazljivost, slabo objašnjenje, nedovoljno vremena, zaista vrijedi?** Prođite taj specifičan dijagnostički popis za stvarnu, trenutnu značajku s niskim usvajanjem umjesto zadanog "mora da nije vrijedna".

4. **Je li neki dio našeg prijavljenog broja usvajanja napuhan prisilnom izloženošću, nametljivom zadanom postavkom ili modalnim prozorom koji se mora odbaciti, umjesto istinskog, dobrovoljnog korištenja?** Budite iskreni; to je čest i lak obrazac u koji se upada, posebno pod pritiskom da se pokažu rani pozitivni rezultati.

5. **Kad se usvajanje značajke značajno pomaknulo, jesmo li to kretanje mogli pratiti do specifične promjene koju smo napravili?** Ako je odgovor obično "nismo sigurni", taj jaz ograničava koliko vaša organizacija zaista može naučiti iz vlastitih podataka o usvajanju kroz vrijeme.

6. **Uparujemo li brojeve usvajanja s ikakvim signalom zadovoljstva za istu značajku ili pratimo samo sirovo korištenje?** Visok broj usvajanja uparen s niskim zadovoljstvom je znak upozorenja koji bi sirovo korištenje samo potpuno propustilo.

## Pogled po sektorima

**Startup.** Usvajanje značajki često je pojedinačno najvažniji signal koji mlada tvrtka ima, usko vezan uz samo uklapanje proizvoda i tržišta. Specifično pratite zadržavanje, a ne samo početno isprobavanje, od prvog lansiranja značajke, jer je razlikovanje istinske vrijednosti od ranog znatiželjnog zanimanja ključno kad opstanak tvrtke može ovisiti o ispravnoj dijagnozi.

**Malo poduzeće.** Većina platformi za analitiku izvještava osnovne podatke o korištenju uz minimalno postavljanje; glavna disciplina je jasno definirati svoju ciljanu publiku prije mjerenja, umjesto izvještavanja usvajanja prema cijeloj bazi kupaca bez obzira za koga je specifična značajka zapravo izgrađena.

**Veliko poduzeće.** Podaci o usvajanju na ovoj su razini ključni za pošteno prioritiziranje plana razvoja utemeljeno na dokazima kroz veliki portfelj proizvoda, a disciplina razlikovanja početnog isprobavanja od održanog zadržavanja ovdje je još važnija, jer dovoljno velika baza korisnika može proizvesti impresivno izgledajući početni skok za gotovo svako lansiranje bez obzira na stvarnu vrijednost.

**Vlada.** Usvajanje digitalne usluge za građane je izravna, konkretna mjera je li se javno ulaganje pretvorilo u stvarnu javnu korist i često je daleko uvjerljivija metrika nadzornom tijelu od broja isporuka ili aktivnosti. Mjerite usvajanje prema populaciji kojoj je usluga zaista namijenjena i budite iskreni o preprekama (digitalna pismenost, pristup, svijest) koje bi mogle objasniti nisko usvajanje izvan dizajna same usluge.

## Primjeri

**Veliko poduzeće.** Tvrtka za softver za upravljanje projektima lansirala je novu značajku zajedničkog uređivanja i proslavila impresivnih 60% početnog isprobavanja u prva dva tjedna. Naknadno očitanje zadržavanja nakon osam tjedana pokazalo je da samo 8% tih početnih isprobavatelja još redovito koristi značajku, otkrivajući da je visoka stopa isprobavanja bila gotovo u cijelosti potaknuta istaknutom, teško odbacivom oznakom za uključivanje, a ne istinskim, održanim interesom. Istraga kvalitativnih povratnih informacija ranih isprobavatelja koji su prestali koristiti značajku otkrila je specifičan, popravljiv problem upotrebljivosti, neintuitivan obrazac interakcije, koji je ciljani redizajn riješio, a zadržano korištenje gotovo se utrostručilo nakon popravka, iako se nikad nije približilo zavaravajuće visokom broju početnog isprobavanja.

**Vlada.** Nacionalna služba za zapošljavanje lansirala je novi alat za online povezivanje s poslovima, isprva izvještavajući usvajanje prema cijeloj registriranoj bazi korisnika agencije, što je proizvelo obeshrabrujuće nizak postotak koji je ugrozio daljnje financiranje programa. Revidirana analiza, mjereći usvajanje specifično prema podskupu registriranih korisnika koji aktivno traže posao u ciljanim industrijama alata, stvarnoj namijenjenoj publici, pokazala je znatno višu i točniju stopu usvajanja. U kombinaciji s ciljanom kampanjom informiranja specifično te definirane publike i naknadnim očitanjem zadržavanja koje je pokazalo snažno održano korištenje među onima koji su usvojili alat, program je osigurao daljnje financiranje na temelju ispravljene, iskreno ciljane metrike umjesto zavaravajuće razrijeđene izvorne brojke.

## Poslovni argument: motivi, ROI i TCO

Povrat strogog mjerenja usvajanja značajki je ulaganje u plan razvoja utemeljeno na dokazima: organizacija koja može razlikovati istinsku, zadržanu vrijednost od početnog isprobavanja potaknutog znatiželjom može pouzdano dalje ulagati u značajke koje zaista rade i preusmjeriti trud od onih koje ne rade, umjesto jurenja zavaravajućeg početnog skoka ili preranog napuštanja istinski vrijedne ali sporo otkrivane značajke.

Ukupni trošak vlasništva je uglavnom instrumentacija analitike, obično već dostupna u većini modernih platformi za analitiku proizvoda, plus disciplina izričitog definiranja ciljnih publika i obveze na naknadna očitanja zadržavanja umjesto zaustavljanja na ranom, nepotpunom signalu. Ta disciplina malo košta i sprječava daleko skuplju pogrešku krivog čitanja bilo lažnog uspjeha ili lažnog neuspjeha.

## Anti-obrasci i zamke

- **Izvještavanje samo početnog isprobavanja, nikad zadržavanja:** ne može razlikovati znatiželju ili prisilnu izloženost od istinske, trajne vrijednosti.
- **Mjerenje usvajanja prema pogrešnom nazivniku:** razrjeđuje ili napuhuje signal za značajke usmjerene na specifičan segment publike.
- **Zaključak da je značajka propala bez istraživanja specifičnog uzroka** niskog usvajanja: riskira napuštanje istinski vrijedne ali loše otkrivene ili loše tempirane značajke.
- **Slavljenje usvajanja napuhanog prisilnom izloženošću ili tamnim obrascima:** instanca igranja supstitucijom iz teme 1.2 na strani proizvoda.
- **Nikad praćenje kretanja usvajanja do specifičnih odluka:** ograničava organizacijsko učenje iz vlastitih podataka organizacije.
- **Praćenje korištenja bez ikakvog uparenog signala zadovoljstva:** propušta slučaj gdje visoko korištenje koegzistira s niskom istinskom vrijednošću ili zadovoljstvom.

## Model zrelosti

- **Razina 1, Pokretanje:** Usvajanje se ne mjeri, ili se izvještava samo jedan, rani, nezadržani broj isprobavanja.
- **Razina 2, Razvoj:** Neko praćenje usvajanja postoji, ali ciljne publike nisu precizno definirane a zadržavanje se mjeri nedosljedno.
- **Razina 3, Standardizacija:** Početno isprobavanje i zadržano usvajanje dosljedno se prate prema precizno definiranoj ciljanoj publici za svaku veću značajku.
- **Razina 4, Upravljanje:** Značajke s niskim usvajanjem sustavno se istražuju za specifičan korijenski uzrok prije odluke o redizajnu ili ukidanju; usvajanje je upareno s podacima o zadovoljstvu.
- **Razina 5, Orkestracija:** Podaci o usvajanju izravno i rutinski informiraju prioritizaciju plana razvoja i odluke o ulaganju, a organizacija može s pouzdanjem pratiti specifična kretanja usvajanja do specifičnih proizvodnih i inženjerskih odluka.

## Ideje za raspravu

1. Koja je nedavna značajka kod koje su početno isprobavanje i zadržano usvajanje pričali vrlo različite priče?
2. Je li ciljana publika naše zadnje značajke precizno definirana prije lansiranja ili tek poslije?
3. Koja značajka s niskim usvajanjem zaslužuje iskrenu istragu korijenskog uzroka prije nego odlučimo o njezinoj sudbini?
4. Je li neki dio našeg trenutnog izvještavanja o usvajanju napuhan prisilnom izloženošću?
5. Što bi uparivanje podataka o usvajanju s podacima o zadovoljstvu otkrilo o našoj najkorištenijoj značajki?

## Ključni zaključci

- Razlikujte **početno isprobavanje od održanog zadržavanja**; skok iz znatiželje ili prisilne izloženosti nije istinska, trajna vrijednost.
- Mjerite usvajanje prema **precizno definiranoj ciljanoj publici**, a ne nebitnoj široj bazi korisnika.
- **Istražite specifičan uzrok** niskog usvajanja prije zaključka da je značajka propala; nekoliko vrlo različitih uzroka traži vrlo različite odgovore.
- Pazite na usvajanje **napuhano prisilnom izloženošću ili tamnim obrascima** i uparite usvajanje sa **signalom zadovoljstva** da to uhvatite.
- **Pratite kretanje usvajanja do specifičnih odluka** da podatke pretvorite u istinsko organizacijsko učenje.

## Reference i dodatna literatura

- *Lean Analytics*, autori Alistair Croll i Benjamin Yoskovitz (djelotvorne naspram isprazne metrike primijenjene na podatke o korištenju proizvoda).
- *Continuous Discovery Habits*, autorica Teresa Torres (povezivanje proizvodnih odluka s dokazima o ishodima za kupce, uključujući podatke o usvajanju).
- *Hooked: How to Build Habit-Forming Products*, autor Nir Eyal (zadržavanje i stvaranje navika te etička granica između istinske vrijednosti i tamnih obrazaca).
- *Measure What Matters*, autor John Doerr (postavljanje ciljeva usmjerenih na ishode primjenjivo na postavljanje ciljeva usvajanja).
