# 5.1 Stopa pobjeglih grešaka i bijegi kvalitete

## Pregled i motivacija

**Stopa pobjeglih grešaka** (escaped defect rate) mjeri greške koje dosegnu produkciju i utječu na stvarne korisnike, za razliku od grešaka uhvaćenih ranije kroz testiranje, pregled koda ili statičku analizu, sve pokrivene u 4. dijelu ove knjige. Ta je razlika iznimno važna: greška uhvaćena u pregledu koda košta minute za popravak i nijedan je korisnik nikad ne vidi; ista greška, ako pobjegne u produkciju, može koštati sate odgovora na incident, stvarnu štetu kupcima i mjerljivu rupu u povjerenju. Ta je metrika, u stvarnom smislu, konačna ocjena svega što pokriva 4. dio, jer rastuća stopa pobjeglih grešaka unatoč snažnim unutarnjim metrikama kvalitete (složenost, pokrivenost, statička analiza) obično znači da ti unutarnji signali zapravo ne hvataju načine otkaza koji su važni stvarnim korisnicima.

Ova tema tretira pobjegle greške ozbiljnošću koju njihov trošak zaslužuje, dok se opire iskušenju da se sirovi broj tretira kao jednostavna semaforska ploča. Nisu sve greške jednake: tipfeler u rijetko gledanom tekstu pomoći i greška oštećenja podataka u sustavu financijskih transakcija obje su, tehnički, pobjegle greške, a njihovo identično tretiranje proizvodi metriku koja je ili previše bučna za djelovanje ili, još gore, aktivno zavaravajuća o tome gdje rizik zaista živi. Središnja preporuka ove teme, praćenje ponderirano ozbiljnošću uz pažljivu pozornost na način klasificiranja grešaka, usmjerena je izravno na taj problem.

Za velike timove stopa pobjeglih grešaka jedan je od najjasnijih mostova između unutarnjih inženjerskih metrika ove knjige i svijeta okrenutog kupcima kojim se bavi 5. dio u cjelini. Poduzeća je koriste da opravdaju ulaganje u prakse testiranja i pregleda iz 4. dijela; vladine organizacije, gdje pobjegla greška može značiti netočan izračun naknade ili neuspjelu interakciju javne usluge, tretiraju je kao izravnu mjeru javnog povjerenja i pravne izloženosti, a ne samo unutarnju inženjersku statistiku.

## Ključna načela

- **Stopa pobjeglih grešaka je konačna ocjena unutarnje prakse kvalitete.** Rastuća stopa unatoč snažnim metrikama 4. dijela znači da te metrike ne hvataju ono što je važno.
- **Ozbiljnost je važnija od sirovog broja.** Ponderirajte greške stvarnim utjecajem na kupca ili poslovanje, a ne identičnim tretiranjem svakog bijega.
- **Dosljednost klasifikacije je bitna.** Dva tima koja različito klasificiraju ozbiljnost proizvode brojeve koji se ne mogu pošteno usporediti.
- **Ova metrika je izložena igranju definicijom**, baš kao stopa neuspjeha promjena (tema 2.10): sužavanje onoga što se računa kao "greška" laska broju bez smanjenja stvarne štete kupcima.
- **Kategorizacija korijenskog uzroka pretvara broj u dijagnostički alat.** Znati *zašto* greške bježe djelotvornije je od znanja samo koliko ih je.

## Preporuke

### Ponderirajte pobjegle greške ozbiljnošću, koristeći dosljednu, dokumentiranu ljestvicu

Klasificirajte svaku pobjeglu grešku fiksnom ljestvicom ozbiljnosti (obično kritično, veće, manje ili numerirani ekvivalent) na temelju stvarnog utjecaja na kupca ili poslovanje: gubitak ili oštećenje podataka, sigurnosna izloženost i potpuna nedostupnost značajke stoje na vrhu; kozmetički problem bez funkcionalnog utjecaja stoji na dnu. Pratite trend ponderiran ozbiljnošću, a ne samo sirovi broj, da porast manjih problema vizualno ne zasjeni manji ali daleko posljedičniji porast kritičnih.

### Standardizirajte kriterije klasifikacije kroz timove

Timovi prepušteni neovisnoj klasifikaciji ozbiljnosti odlutat će prema različitim standardima, neki konzervativnim, neki blagim, čineći usporedbu među timovima besmislenom i, još gore, stvarajući poticaj da se velikodušno klasificira prema dolje da bi brojevi vlastitog tima izgledali bolje (varijanta igranja definicijom iz teme 1.2). Objavite jasne kriterije klasifikacije temeljene na primjerima i povremeno revidirajte uzorak klasifikacija kroz timove da provjerite dosljednost.

### Pratite [korijenski uzrok](https://en.wikipedia.org/wiki/Root_cause_analysis), a ne samo broj i ozbiljnost

Za svaku pobjeglu grešku zabilježite zašto je pobjegla: jaz u testiranju, propušten rubni slučaj u zahtjevima, razlika okruženja između stagea i produkcije, pregled koji je propustio problem. Agregirajte te podatke o korijenskom uzroku kroz vrijeme da nađete sustavne obrasce; ako određena kategorija (recimo greške razlike okruženja) dominira vašim bijezima, to upućuje izravno na specifičan, popravljiv jaz u procesu, a ne nejasan opći poziv da se "testira više".

### Povežite pobjegle greške s njihovim izvornim unutarnjim signalima kvalitete

Gdje je moguće, pratite pobjeglu grešku do područja koda iz kojeg je došla i provjerite je li to područje pokazivalo znakove upozorenja u metrikama 4. dijela: je li bilo žarište složenosti (tema 4.1, tema 4.3), je li imalo nisku stopu ubijanja mutanata (tema 4.2), je li statička analiza označila nešto u blizini (tema 4.4). Ta veza je ono što potvrđuje jesu li vaše unutarnje metrike kvalitete zaista prediktivne za stvarne greške okrenute kupcima ili mjere nešto što, u vašem specifičnom kontekstu, ne korelira s onim što kupci zaista doživljavaju.

### Čuvajte se da klasifikacija grešaka postane vježba okrivljavanja

Uokvirite analizu korijenskog uzroka grešaka izričito kao pitanje sustava, prema dijagnostičkom okviru teme 1.1, a ne vježbu okrivljavanja pojedinaca. Tim koji se boji krivnje za pobjeglu grešku ima snažan poticaj da podprijavljuje, klasificira prema dolje ili se opire temeljitoj analizi korijenskog uzroka, a sve to kvari upravo podatke o kojima ova tema ovisi. Praksa postmortema bez okrivljavanja, pokrivena dublje u temi 6.2, izravno se ovdje primjenjuje.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Sirovi broj pobjeglih grešaka | Jednostavno za izvještavanje | Tretira tipfeler i grešku oštećenja podataka identično; bučno i zavaravajuće |
| Praćenje ponderirano ozbiljnošću | Točnije odražava stvaran utjecaj na kupca | Traži dosljednu, disciplinsku klasifikaciju |
| Standardi klasifikacije neovisni o timu | Fleksibilno, nisko opterećenje koordinacije | Proizvodi neusporedive brojeve među timovima; poziva blagi zanos |
| Standardizirana, revidirana klasifikacija | Pošteno, usporedivo, odupire se igranju | Traži stalno upravljanje i trud povremene revizije |

Središnja napetost je **lokalna fleksibilnost naspram usporedivosti među timovima**. Prepuštanje svakom timu da klasificira ozbiljnost grešaka kako god odgovara njegovu kontekstu jednostavnije je za provedbu ali proizvodi brojeve koji se ne mogu pošteno usporediti ni agregirati na razini organizacije i stvara tihi poticaj timu da velikodušno klasificira da zaštiti vlastite metrike. Riješite napetost ulaganjem u standardizirane, dokumentirane kriterije klasifikacije i povremene revizije među timovima, tretirajući to kao rad upravljanja (tema 1.4) vrijedan ulaganja s obzirom na to koliko se ta metrika izravno povezuje sa stvarnim utjecajem na kupce.

## Pitanja za raspravu s timom

1. **Pratimo li pobjegle greške po ozbiljnosti ili sirovi broj tretira manji kozmetički problem jednako kao kritičan problem s podacima?** Izvucite svoju stvarnu nadzornu ploču i provjerite; ako ponderiranje ozbiljnošću već nije na mjestu, to je pojedinačno najvrjednija promjena koju ova tema preporučuje.

2. **Bi li dva različita tima klasificirala ozbiljnost iste greške jednako ili je klasifikacija odlutala u različitim smjerovima kroz organizaciju?** Odaberite stvarnu, dvosmislenu prošlu grešku i neka predstavnici dvaju različitih timova neovisno klasificiraju; iskreno usporedite rezultate.

3. **Koji je naš najčešći korijenski uzrok pobjeglih grešaka i rješava li ga naš trenutni proces zaista ili samo stalno odgovaramo na pojedinačne incidente kako se događaju?** Agregirajte svoje podatke o korijenskom uzroku kroz zadnjih nekoliko mjeseci i potražite dominantan obrazac.

4. **Jesu li se naše pobjegle greške pratile do područja koja su naše unutarnje metrike kvalitete (složenost, pokrivenost, statička analiza) već označile kao rizična?** Ta veza potvrđuje jesu li vaše metrike 4. dijela zaista prediktivne u vašem specifičnom kontekstu ili promašuju načine otkaza koji zaista važe.

5. **Djeluje li naš postupak klasifikacije grešaka sigurno ili se inženjeri boje krivnje pri prijavi ili klasifikaciji greške s kojom su povezani?** Kultura sklona okrivljavanju sustavno kvari te podatke kroz podprijavljivanje i blagu klasifikaciju; budite iskreni o svojoj trenutnoj kulturi ovdje.

6. **Je li se naša stopa pobjeglih grešaka ikad poboljšala sumnjivo brzo bez odgovarajuće promjene u praksi testiranja ili pregleda?** Kao i kod stope neuspjeha promjena (tema 2.10), to je najjasniji znak da su se pomaknuli kriteriji klasifikacije, a ne stvaran rizik.

## Pogled po sektorima

**Startup.** Formalna klasifikacija ozbiljnosti često je nepotrebna s malim volumenom grešaka i malim timom koji može izravno raspraviti svaku. Navika vrijedna ranog usvajanja je jednostavno dosljedno pratiti greške od početka, čak i neformalno, da povijesni podaci postoje kad tim naraste dovoljno da treba formalniju analizu.

**Malo poduzeće.** Jednostavna, zajednička ljestvica ozbiljnosti, čak i s tri razine (kritično, veće, manje), dosljedno primijenjena od onoga tko obrađuje podršku i trijažu grešaka, hvata većinu vrijednosti ove teme bez potrebe za sofisticiranim alatima ili posvećenom funkcijom kvalitete.

**Veliko poduzeće.** Dosljednost klasifikacije među timovima je ulaganje najveće poluge ovdje, jer nedosljedni standardi kroz desetke timova čine usporedbu kvalitete na razini organizacije besmislenom. Uložite u dokumentirane kriterije klasifikacije temeljene na primjerima i povremenu reviziju te sustavno povežite pobjegle greške s unutarnjim signalima kvalitete 4. dijela da potvrdite koji su od tih signala zaista prediktivni za vašu organizaciju.

**Vlada.** Pobjegla greška u sustavu okrenutom javnosti ili izračunu naknada nosi pravnu težinu i težinu javnog povjerenja iznad svog inženjerskog troška. Tretirajte klasifikaciju ozbiljnosti s posebnom strogošću za greške koje utječu na usluge okrenute građanima i budite spremni da odluke o klasifikaciji budu pod vanjskim nadzorom, što je snažan argument za dokumentirane, revidirane, dosljedne kriterije umjesto ad hoc prosudbi.

## Primjeri

**Veliko poduzeće.** Broj pobjeglih grešaka jedne tvrtke za pretplatnički softver rastao je dva kvartala, a početna zabrinutost usmjerila se na sirovi broj. Analiza ponderirana ozbiljnošću otkrila je da je porast gotovo u cijelosti u manjim, kozmetičkim problemima, što je koincidiralo s nedavnim redizajnom korisničkog sučelja, dok su kritične i veće greške zapravo blago pale u istom razdoblju. Analiza korijenskog uzroka skoka manjih problema upućivala je na jaz u vizualnom regresijskom testiranju specifično za nove komponente sučelja, ciljan, jeftin popravak koji bi bio potpuno propušten da je tim reagirao na sirovi, neponderirani broj kao na nediferenciranu krizu kvalitete.

**Vlada.** Sustav za izračun naknada jedne državne agencije za nezaposlene imao je pobjeglu grešku koja je nekoliko mjeseci prije otkrivanja netočno odbijala mali postotak inače ispunjavajućih zahtjeva. Istraga korijenskog uzroka pokazala je da je greška potekla iz područja koda koje je u unutarnjem pregledu kvalitete osamnaest mjeseci ranije već bilo označeno kao žarište složenosti (tema 4.1, tema 4.3), ali žarište nikad nije prioritizirano za otklanjanje jer se još nije dogodila nijedna greška koja bi rizik učinila konkretnim. Revidirani postupak agencije sada izričito više važe područja označena kao žarišta u prioritetu testiranja i pregleda upravo zbog te pokazane, potvrđene veze između unutarnjih signala složenosti i stvarnog rizika pobjeglih grešaka.

## Poslovni argument: motivi, ROI i TCO

Povrat strogog praćenja stope pobjeglih grešaka, s ponderiranjem ozbiljnosti i analizom korijenskog uzroka, je mogućnost usmjeravanja ulaganja u kvalitetu tamo gdje će zaista smanjiti štetu kupcima, umjesto reagiranja na nediferenciran broj koji bez razlike miješa trivijalne i ozbiljne probleme. Gornji primjer pretplatničkog softvera to jasno pokazuje: reakcija na sirovi broj pokrenula bi široku, nefokusiranu inicijativu kvalitete, dok je odgovor ponderiran ozbiljnošću i informiran korijenskim uzrokom identificirao specifičan, jeftin, ciljan popravak.

Ukupni trošak vlasništva uključuje disciplinu klasifikacije (dosljedni kriteriji, povremene revizije) i trud praćenja korijenskog uzroka, oboje primarno ulaganja u proces, a ne troškovi alata. To se ulaganje izravno isplati u trošku štete kupcima i odgovora na incidente koji se izbjegnu usmjeravanjem truda kvalitete prema stvarnim, potvrđenim izvorima rizika pobjeglih grešaka.

## Anti-obrasci i zamke

- **Tretiranje sirovog broja grešaka kao metrike:** miješa trivijalne i ozbiljne probleme i zamagljuje stvaran signal.
- **Nedosljedna klasifikacija ozbiljnosti među timovima:** čini usporedbu među timovima besmislenom i poziva blagi zanos klasifikacije.
- **Bez praćenja korijenskog uzroka:** pretvara broj u veličinu bez dijagnostičke vrijednosti, ostavljajući sustavne obrasce nevidljivima.
- **Kultura prijave sklona okrivljavanju:** kvari podatke podprijavljivanjem i blagom klasifikacijom, upravo rizik izloženosti poticajima protiv kojeg tema 1.2 upozorava.
- **Nikad povezivanje pobjeglih grešaka s unutarnjim signalima kvalitete:** propušta priliku da se potvrde, ili opovrgnu, prediktivne metrike 4. dijela prema stvarnim ishodima.
- **Sumnjivo brzo poboljšanje bez promjene procesa iza njega:** najjasniji znak da su se pomaknuli kriteriji klasifikacije, a ne stvaran rizik.

## Model zrelosti

- **Razina 1, Pokretanje:** Pobjegle greške prate se, ako uopće, kao sirovi broj bez ponderiranja ozbiljnosti ili analize korijenskog uzroka.
- **Razina 2, Razvoj:** Postoji neka klasifikacija ozbiljnosti, ali standardi variraju među timovima a praćenje korijenskog uzroka je nedosljedno.
- **Razina 3, Standardizacija:** Klasifikacija ozbiljnosti standardizirana je i dokumentirana u cijeloj organizaciji, uz dosljedno primijenjenu kategorizaciju korijenskog uzroka.
- **Razina 4, Upravljanje:** Pobjegle greške sustavno se prate do unutarnjih signala kvalitete radi potvrde njihove prediktivne vrijednosti, a klasifikacija se povremeno revidira radi dosljednosti.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifična, mjerljiva smanjenja stope pobjeglih grešaka praćena do ciljanog ulaganja u kvalitetu informiranog korijenskim uzrokom, potvrđena prema unutarnjim signalima kvalitete.

## Ideje za raspravu

1. Bi li našu najvišu pobjeglu grešku iz zadnjeg kvartala drugi tim klasificirao na isti način?
2. Koji je naš najčešći korijenski uzrok pobjeglih grešaka i rješavamo li ga zaista?
3. Je li se pobjegla greška ikad pratila do područja koje su naše unutarnje metrike već označile?
4. Osjeća li se naš tim sigurno prijavljujući i iskreno klasificirajući grešku koju je uzrokovao?
5. Što bi pogled na naš trenutni broj grešaka ponderiran ozbiljnošću otkrio što sirovi broj skriva?

## Ključni zaključci

- Stopa pobjeglih grešaka je **konačna ocjena** unutarnje prakse kvalitete; rastuća stopa unatoč snažnim metrikama 4. dijela znači da te metrike ne hvataju ono što je važno.
- **Ponderirajte ozbiljnošću**, koristeći dosljednu, dokumentiranu, revidiranu ljestvicu klasifikacije, nikad sam sirovi broj.
- Pratite **korijenski uzrok**, a ne samo broj i ozbiljnost, da metriku pretvorite u istinski dijagnostički alat.
- **Povežite pobjegle greške s unutarnjim signalima kvalitete** (složenost, pokrivenost, statička analiza) da potvrdite jesu li ti signali zaista prediktivni.
- Čuvajte se **kulture sklone okrivljavanju** koja kvari prijavljivanje i klasifikaciju kroz podprijavljivanje i blagi zanos.

## Reference i dodatna literatura

- *Site Reliability Engineering*, urednici Betsy Beyer, Chris Jones, Jennifer Petoff i Niall Richard Murphy (praksa postmortema bez okrivljavanja primjenjiva na analizu korijenskog uzroka grešaka).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (odnos praksi isporuke i ishoda kvalitete).
- *Code Complete*, autor Steve McConnell (prakse klasifikacije grešaka i analize korijenskog uzroka).
- *The Field Guide to Understanding Human Error*, autor Sidney Dekker (sustavno uokvirenje istrage neuspjeha bez okrivljavanja).
