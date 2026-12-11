# 1.1 Zašto mjeriti softversko inženjerstvo

## Pregled i motivacija

Softversko inženjerstvo opire se mjerenju na način na koji se proizvodnja ne opire. Tvornička linija proizvodi identične jedinice, pa njihovo brojanje govori nešto stvarno. Softverski rad proizvodi jedinstvene artefakte uz stalno promjenjive zahtjeve, pa naivno brojanje commitova, linija koda ili zatvorenih tiketa gotovo ništa ne govori o isporučenoj vrijednosti. Taj jaz između težine mjerenja softverskog rada i stvarne potrebe da se zna ide li dobro upravo je mjesto na kojem živi cijela ova knjiga. Ova tema govori o poštenom zatvaranju tog jaza: ne pretvaranjem da je softverski rad prebrojiv kao proizvodi, nego preciznošću o tome što mjerenje može i ne može učiniti za inženjersku organizaciju.

Mjerenje postoji da odgovori na pitanja na koja organizacija inače ne može odgovoriti s pouzdanošću: postaje li naša isporuka brža ili sporija, poboljšava li se kvaliteta ili se pogoršava, izgaraju li inženjeri, isplati li se ova investicija. Bez metrika na ta pitanja odgovara onaj tko u prostoriji govori najsigurnije, obično najstarija ili najuvjerljivija osoba, a taj je odgovor često pogrešan. Timovi za [softversko inženjerstvo](https://en.wikipedia.org/wiki/Software_engineering) koji preskaču mjerenje ne izbjegavaju prosuđivanje vlastitog učinka. Samo ga donose na temelju dojmova, anegdota i pristranosti nedavnosti umjesto dokaza.

Za velike timove to prestaje biti lijepo imati i postaje strukturno. Tim od šest ljudi može dijeliti mentalni model o tome kako stvari idu kroz svakodnevni razgovor. Odjel od šesto ljudi, raspoređen kroz vremenske zone i poslovne jedinice, ne može. Na toj razini zajednički, pouzdan skup brojeva jedini je praktičan nadomjestak za neformalnu svjesnost koju mali tim dobiva besplatno. Vodstvo poduzeća treba metrike za raspodjelu ulaganja među desecima timova koji se natječu za isti proračun. Državne inženjerske organizacije trebaju metrike da pokažu zakonodavcima i javnosti da su dodijeljena sredstva proizvela stvarnu sposobnost, a ne samo aktivnost. U oba okruženja "naporno smo radili" nije dokaz; obranjiv broj jest.

## Ključna načela

- **Mjerite da biste učili, ne da biste prosuđivali.** Primarna svrha inženjerske metrike je informirati odluku, a ne ocijeniti osobu ili tim.
- **Broj bez povezane odluke je ukras.** Ako nikakvo očitanje metrike ne bi promijenilo što ćete dalje učiniti, ne pripada na nadzornu ploču.
- **Mjerenje je sredstvo, ne cilj.** Cilj je bolji softver, pouzdanije isporučen, od strane održivog tima. Metrike postoje samo da služe tom cilju.
- **Svaka metrika ima cijenu.** Instrumentacija, vrijeme pregleda i rizik izobličenja ponašanja opisan u temi 1.2 sve nešto koštaju. Metrika mora tu cijenu opravdati.
- **Šutnja je također odluka.** Odluka da se nešto ne mjeri izbor je s posljedicama, a ne neutralna zadana vrijednost.

## Preporuke

### Krenite od odluke, a ne od nadzorne ploče

Prije instrumentiranja bilo čega imenujte odluku koju će metrika informirati. "Želimo znati je li naš novi cjevovod za isporuku smanjio stopu incidenata" pitanje je oblikovano oko odluke; "pratimo sve što alat može izvesti" nije. Rad unatrag od odluke održava skup metrika malim i svaku pločicu obranjivom kad netko pita zašto postoji. Ako ne možete imenovati odluku koju bi metrika informirala, još je nemojte graditi. Tema 1.3 ide dublje u verziju ove discipline "ishodi ispred izlaza".

### Odvojite dijagnostičku od evaluacijske uporabe

Metrika koja se koristi za dijagnosticiranje problema sustava (zašto nam lead time puzi prema gore) ponaša se potpuno drukčije od iste metrike korištene za ocjenjivanje osobe ili tima (čiji je lead time najgori). Prva poziva na istraživanje i poboljšanje. Druga poziva na prikrivanje i igranje, jer broj sada ima ugled ili novac vezan uz sebe. Izričito, pisano odlučite za koju je uporabu metrika te nikad ne dopustite da dijagnostička metrika sklizne u evaluacijsku uporabu bez namjernog preispitivanja rizika. Ta se razlika neprestano ponavlja u ovoj knjizi i formalizirana je u odjeljku o neciljevima povelje o metrikama opisane u temi 1.4.

### Tretirajte mjerenje kao hipotezu, a ne činjenicu

Metrika je zamjena za nešto do čega vam je doista stalo, a ne sama stvar. Učestalost postavljanja je zamjena za sposobnost isporuke, a ne sama sposobnost isporuke. Tretirajte svaku metriku kao hipotezu pod stalnim testom: prati li ovaj broj još uvijek ono do čega nam je stalo, ili se svijet pomaknuo i ostavio zamjenu iza sebe? Vraćajte se tom pitanju u fiksnom ritmu umjesto da pretpostavljate da je metrika koja je prije dvije godine bila dobro odabrana i danas dobro odabrana, osobito kad se mijenjaju alati, struktura tima ili (vidi 7. dio) sama priroda posla.

### Učinite odsutnost mjerenja vidljivom

U velikim organizacijama najrizičniji jaz nije loša metrika, nego područje koje nitko uopće ne mjeri jer ga je teško instrumentirati: iskustvo programera, trenje ovisnosti među timovima, erozija institucijskog znanja. Izričito imenujte te jazove u svojoj povelji o metrikama umjesto da ih ostavite nevidljivima po zadanom. Organizacija koja zna što ne mjeri i zašto u mnogo je jačem položaju od one koja je tiho zaboravila da ta područja postoje.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Opsežna instrumentacija, mnogo metrika | Široka vidljivost, manje slijepih točaka | Umor od nadzorne ploče, veća površina za igranje, veći trošak održavanja |
| Minimalne metrike vođene odlukama | Fokus, mala režija, svaka metrika obranjiva | Rizik propuštanja nastajućeg problema izvan odabranog skupa |
| Metrike samo za dijagnozu | Potiče iskreno izvještavanje i istraživanje | Vodstvo ih i dalje može neformalno koristiti evaluacijski |
| Metrike vezane uz ocjenjivanje pojedinaca | Djeluje odgovorno, lako objasniti rukovoditeljima | Snažan poticaj na igranje; šteti povjerenju; obično mjeri pogrešnu stvar |

Središnja napetost je **pokrivenost naspram fokusa**, a oštrija je zbog **dijagnoze naspram prosuđivanja**. Premalo metrika i razvijate slijepe točke koje se pojave tek kao kriza; previše i nitko ne može djelovati ni na jednu, dok svaka kojoj pridate evaluacijsku težinu poziva na izobličenje. Riješite to započinjući minimalno i vođeno odlukama, dodajući metriku tek kad je treba određena, imenovana odluka, i izričitom obranom granice samo-za-dijagnozu u upravljačkom radu teme 1.4 umjesto da ju prepustite eroziji po zadanom.

## Pitanja za raspravu s timom

1. **Koju bi odluku pokrenulo dobro, a koju loše očitanje za svaku metriku na našoj trenutnoj nadzornoj ploči?** Ako oba očitanja vode istoj radnji ili nikakvoj radnji, metrika je ukras. Prođite nadzornu ploču pločicu po pločicu i iznudite iskren odgovor za svaku. Ta vježba rutinski prepolovi napuhanu nadzornu ploču u jednom sjedenju, jer se većina nakupina skuplja od metrika koje nitko nikad ne ukloni, a ne od metrika koje je netko namjerno dodao iz razloga koji i dalje vrijedi.

2. **Koje se naše metrike koriste dijagnostički, a koje su tiho postale evaluacijske?** Metrika izgrađena da razumije ograničenje sustava može skliznuti u rangiranje timova ili pojedinaca a da nitko to nije namjerno odlučio, često kroz usputnu primjedbu na sastanku pregleda koja postane navika. Kad do toga dođe, broj prestaje biti pouzdan jer ljudi sada imaju razlog da ga učine lijepim, a ne točnim. Pisano imenujte namjeravanu uporabu svake metrike i provjerite trenutnu praksu u odnosu na nju.

3. **Što ne mjerimo jer je teško instrumentirati i što nas taj jaz košta?** Najopasnije slijepe točke su one koje nikad ne dospiju na nadzornu ploču upravo zato što se opiru lakom mjerenju: trenje ovisnosti među timovima, erozija institucijskog znanja ili tiho nakupljanje krhkih zaobilaznih rješenja. Donesite popis stvari zbog kojih svi privatno brinu, a koje nitko ne prati, i budite iskreni zašto.

4. **Kad bismo sutra izbrisali ovu metriku, tko bi primijetio i što bi izgubio?** Metrika koju nitko ne bi propustio metrika je koja ne informira nijednu odluku. Ovo pitanje otkriva isprazne pločice koje preživljavaju isključivo inercijom. Za veliku organizaciju s desecima nadzornih ploča timova ta disciplina čišćenja važna je koliko i disciplina dodavanja novih metrika.

5. **Koliko svaka metrika na našoj nadzornoj ploči zapravo košta proizvesti i održavati, uključujući inženjersko vrijeme iza instrumentacije?** Metrike nisu besplatne. Cjevovodi, nadzorne ploče i vrijeme pregleda utrošeno na raspravu o broju nose ponavljajući trošak koji je lako podcijeniti jer je raspoređen na mnogo malih zadataka umjesto na jednu vidljivu stavku. Donesite stvarni trud instrumentacije i održavanja i odvagnite ga prema vrijednosti odluke iz pitanja 1.

6. **Gdje je mjerenje postalo zamjena za prosuđivanje, a gdje je prosuđivanje postalo zamjena za mjerenje?** Oba su načina neuspjeha stvarna. Tim koji svaku odluku prepusti nadzornoj ploči gubi kontekstualnu prosudbu koja hvata što broj propušta; tim koji ignorira dostupne podatke u korist najglasnijeg glasa u prostoriji ponavlja upravo problem kojim ova tema počinje. Cilj su metrike koje informiraju prosudbu, a ne metrike koje je zamjenjuju.

## Pogled po sektorima

**Startup.** S šačicom inženjera većinu onoga na što ova tema upozorava, klizanje prema evaluacijskoj uporabi, slijepe točke, napuhavanje nadzorne ploče, lako je izbjeći jednostavno jer svi razgovaraju svaki dan. Rizik je suprotan: potpuno preskakanje mjerenja jer djeluje kao režija koju tim ne može priuštiti. Odaberite dva ili tri pitanja oblikovana oko odluke (isporučujemo li dovoljno brzo, drži li se kvaliteta) i instrumentirajte samo ta.

**Malo poduzeće.** Bez posvećenog tima za platformu ili podatke oslonite se na ono što vaši postojeći alati već izvještavaju umjesto gradnje prilagođene instrumentacije. Nadzorna ploča procesora plaćanja, metrike odgovora alata za podršku i povijest buildova vašeg CI pružatelja obično pokrivaju odluke koje su najvažnije. Oduprite se iskušenju da kupite posvećenu platformu inženjerske analitike prije nego dokažete da ćete djelovati na ono što vam kaže.

**Veliko poduzeće.** Temeljni rizik su metrike koje tiho klize od dijagnostičke prema evaluacijskoj uporabi dok se slijevaju kroz razine upravljanja, te nadzorne ploče koje rastu nakupljanjem jer nitko nije vlasnik posla njihova čišćenja. Upravljanje (tema 1.4) na ovoj razini nije neobavezno. Standardizirajte definicije kroz poslovne jedinice i ugradite redoviti pregled povlačenja u sam program metrika.

**Vlada.** Metrike ovdje često nose zakonsku ili proračunsku težinu, što povećava i vrijednost njihova ispravnog određivanja i cijenu pogreške. Broj prijavljen zakonodavnom tijelu ili nadzornom tijelu treba dokumentiranu metodologiju, stabilnu definiciju kroz izvještajna razdoblja i iskrenost o svojim ograničenjima. Tretirajte "trenutačno to ne mjerimo" kao odgovor koji ćete možda morati braniti, a ne privatni neuspjeh koji treba sakriti.

## Primjeri

**Veliko poduzeće.** Inženjerska organizacija globalnog osiguravatelja narasla je na više od šezdeset scrum timova, svaki s vlastitom neformalnom nadzornom pločom, nijedna usporediva s drugom. Vodstvo nije moglo odgovoriti na osnovno pitanje: koje od naših deset strateških platformskih ulaganja zaista isporučuje brži softver. Rješenje nije bilo više metrika, nego manje, bolje: organizacija je definirala zajedničku, odlukama vođenu jezgru DORA metrika (tema 2.10) izračunatu identično posvuda iz istih podataka cjevovoda, povukla četrdeset nadzornih ploča specifičnih za timove i napokon u dva kvartala mogla usporediti područja ulaganja na zajedničkoj osnovi.

**Vlada.** Tim digitalne usluge nacionalne porezne uprave dobio je od nadzornog odbora zahtjev da pokaže povrat višegodišnjeg programa modernizacije. Postojeće metrike tima bile su isključivo interne i temeljene na aktivnosti: dovršene story point-ove, zatvorene sprintove. Ništa od toga nije odgovaralo na stvarno pitanje odbora. Tim je umjesto toga izgradio mali skup metrika ishoda, medijan vremena rješavanja građaninova problema s prijavom, stopu usvajanja digitalnog kanala i stopu pobjeglih grešaka u novom sustavu, te ih tromjesečno izvještavao s dokumentiranom metodologijom. Pitanja odbora pomaknula su se s "dokažite da radite" na "kako ovo da ponovimo u sljedećoj agenciji", što je ishod koji dobro odabran skup metrika treba proizvesti.

## Poslovni argument: motivi, ROI i TCO

Povrat namjernog mjerenja je kvaliteta odluka. Organizacija koja može reći, s dokazima, "naš se lead time poboljšao za 30% nakon ulaganja u platformu" može obraniti to ulaganje, ponoviti što je uspjelo i zaustaviti što nije. Organizacija koja se oslanja na anegdote ne može ništa od toga s pouzdanošću i završava ponovnim vođenjem istih rasprava svaki proračunski ciklus jer nitko ne može pokazati broj kojem vjeruju obje strane.

Trošak mjerenja nije nadzorna ploča. To je stalna disciplina: instrumentacija, održavanje definicija i povremeno čišćenje koje ova tema preporučuje. Ukupni trošak vlasništva stvaran je, ali skroman u usporedbi s cijenom alternative, a to je velika organizacija koja donosi tehnološke odluke vrijedne više milijuna na temelju toga tko je u prostoriji argumentirao najuvjerljivije. Povrat programa metrika nisu same metrike; to su odluke koje su zahvaljujući njima bolje.

## Anti-obrasci i zamke

- **Mjerenje svega što alat izvozi:** pretvara nadzornu ploču u šum i poziva na igranje preko goleme površine bez odgovarajuće vrijednosti za odluke.
- **Metrike bez imenovane odluke:** ukras koji košta trud održavanja i nikome ne govori ništa djelotvorno.
- **Tiho klizanje od dijagnostičke prema evaluacijskoj uporabi:** najbrži način da se uništi povjerenje u broj.
- **Tretiranje metrike kao činjenice umjesto hipoteze:** zamjena koja je prije dvije godine bila ispravna danas može biti pogrešna, a nitko ne provjerava.
- **Brkanje izostanka lošeg broja s prisutnošću dobrog:** metrika koju nikad ne gledate ne može vam reći da nešto nije u redu.
- **Izgradnja sposobnosti mjerenja prije odluke o tome što odlučivati:** instrumentacija u potrazi za pitanjem troši stvarno inženjersko vrijeme.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike, ako uopće postoje, su ad hoc, osobne onome tko ih je izgradio, i nitko ne može reći koju odluku ijedna informira.
- **Razina 2, Razvoj:** Osnovni skup metrika postoji za neke timove, uglavnom preuzet iz okvira ili zadanih postavki alata, bez jasne veze s odlukom.
- **Razina 3, Standardizacija:** Svaka praćena metrika ima dokumentiranu svrhu i izričitu klasifikaciju dijagnostičko-naspram-evaluacijskog, dosljedno primijenjenu kroz organizaciju.
- **Razina 4, Upravljanje:** Metrike se pregledavaju u fiksnom ritmu u odnosu na odluke koje informiraju; metrike koje prestanu zaslužiti svoje mjesto povlače se, a cijeli skup mjeri se po trošku jednako kao po vrijednosti.
- **Razina 5, Orkestracija:** Mjerenje je živa sposobnost: organizacija rutinski prepoznaje vlastite slijepe točke, testira prate li njezine zamjene još stvarnost i program metrika tretira kao nešto što treba poboljšavati, a ne samo održavati.

## Ideje za raspravu

1. Koju bismo metriku na našoj nadzornoj ploči najteže opravdali zadržati da nas danas pitaju?
2. Koju smo odluku u zadnjem kvartalu donijeli koristeći metriku, a ne mišljenje?
3. Gdje je u našoj organizaciji dijagnostička metrika tiho postala evaluacijska?
4. Što se bojimo mjeriti i zašto?
5. Kad bi naš program metrika sutra nestao, koje bi odluke postale lošije?

## Ključni zaključci

- Mjerenje postoji da služi **odlukama**, a ne da postoji samo sebi; metrika bez povezane odluke je ukras.
- Držite **dijagnostičku** uporabu odvojenom od **evaluacijske** uporabe, pisano, i pazite na tiho klizanje između njih.
- Tretirajte svaku metriku kao **hipotezu** o tome što predstavlja, a ne kao riješenu činjenicu, i vraćajte se toj hipotezi u ritmu.
- Šutnja, odluka da se nešto ne mjeri, i sama je odluka s posljedicama; učinite slijepe točke vidljivima umjesto da ostanu nevidljive po zadanom.
- Ukupni trošak programa metrika je stvaran; izričito ga odvagnite prema vrijednosti odluke koju pruža svaka metrika.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (istraživačka osnova mjerenja inženjerstva temeljenog na ishodima).
- *How to Measure Anything*, autor Douglas W. Hubbard (opći okvir za kvantificiranje stvari koje djeluju nemjerljivo).
- *Measuring and Managing Performance in Organizations*, autor Robert D. Austin (temeljna analiza disfunkcije koju mjerenje može unijeti u organizaciju).
- *Thinking, Fast and Slow*, autor Daniel Kahneman (kognitivne pristranosti zbog kojih je neovisno prosuđivanje nepouzdana zamjena za mjerenje).
- Googleov program DevOps Research and Assessment (DORA), [dora.dev](https://dora.dev/) (tekuće istraživanje State of DevOps na koje se ova knjiga oslanja u cijelosti).
