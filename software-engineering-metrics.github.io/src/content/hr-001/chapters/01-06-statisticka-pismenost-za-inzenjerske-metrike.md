# 1.6 Statistička pismenost za inženjerske metrike

## Pregled i motivacija

Ne treba vam diploma iz statistike da biste dobro vodili program metrika, ali morate izbjeći malen broj specifičnih, čestih pogrešaka zbog kojih inače dobro upravljane, dobro instrumentirane metrike postaju aktivno varljive. Tim može sve učiniti kako treba, imenovati jasnu odluku, izbjeći Goodhartov zakon, nagnuti se prema ishodima, urediti vlasništvo, pouzdano instrumentirati, a ipak izvući pogrešan zaključak jer je pročitao prosjek tamo gdje mu je trebao percentil, šum zamijenio za trend ili nasjeo na slučajnost prerušenu u uzrok. Ova tema je minimalna statistička prosudba za koju ova knjiga pretpostavlja da je čitatelj svake kasnije teme već ima.

Temeljni problem je što su inženjerske metrike obično bučne, iskrivljene i malih uzoraka po standardima formalne statistike. Tjedni broj postavljanja jednog tima nije glatka zvonasta krivulja; to je šačica podatkovnih točaka s povremenim velikim odstupanjima (veliko izdanje, niz povrata izazvanih incidentom). Primjena naivnih intuicija građenih za velike, uredne skupove podataka na ovu vrstu podataka redovito proizvodi samouvjerene, pogrešne zaključke. Naučiti uočiti kad je broj prebučan za povjerenje, kad vam prosjek laže i kad dvije stvari koje se kreću zajedno ne govore ništa o uzročnosti nije neobavezna strogost; to je ono što razdvaja program metrika koji organizaciju uči nečemu istinitom od onog koji je uči nečemu uvjerljivo zvučećem a lažnom.

Na razini poduzeća i vlade statističke pogreške se ukrštavaju jer se varljiv zaključak, jednom prihvaćen od vodstva, primjenjuje kroz mnoge timove prije nego itko pomisli ponovno ispitati temeljnu analizu. Statistički naivna usporedba dviju divizija, ili prije i poslije velike reorganizacije, može oblikovati odluke o resursima godinama na temelju ničega više od šuma ili zbunjujućeg čimbenika koji nitko nije kontrolirao. Ova tema postoji da taj neuspjeh učini manje vjerojatnim.

## Ključna načela

- **Medijan ili percentil obično vam govori više od prosjeka.** Inženjerski podaci rutinski su iskrivljeni odstupanjima koja prosjeci upijaju a percentili ne.
- **Mali uzorci proizvode bučne brojeve.** Postotak izračunat iz šačice događaja divlje se njiše iz razloga koji nemaju veze sa stvarnom promjenom.
- **Regresija prema sredini stalno vara ljude.** Neobično dobro ili loše očitanje obično slijedi uobičajenije, s intervencijom ili bez nje.
- **Korelacija nije uzročnost, a zbunjujuće varijable su posvuda.** Dvije metrike koje se kreću zajedno mogu dijeliti skriveni treći uzrok umjesto da jedna pokreće drugu.
- **[Kontrolni grafikon](https://en.wikipedia.org/wiki/Control_chart) pobjeđuje jednu usporedbu prije i poslije.** Vidjeti normalni raspon varijacije ono je što vam omogućuje razlikovati pravi pomak od šuma.

## Preporuke

### Prema zadanim postavkama koristite medijane i percentile za iskrivljene podatke

Vremenske inženjerske metrike, lead time, vrijeme oporavka od incidenta, latencija odgovora, gotovo su uvijek desno iskrivljene: većina vrijednosti skuplja se nisko, s dugim repom povremenih velikih odstupanja. Prosjek povučen tim repom može naslikati sliku koju nijedan tipičan slučaj zapravo ne sliči. Izvještavajte **medijan** (srednju vrijednost, gdje je pola opažanja iznad a pola ispod) uz **90.** ili **95. percentil** (vrijednost ispod koje pada 90% ili 95% opažanja), koji zajedno pokazuju i tipičan slučaj i najgori rep koji tim zaista doživljava. Tema KPI-ja u srodnoj knjizi `software-engineering-guide` i svaka tema metrika isporuke u 2. dijelu ove knjige pretpostavljaju ovu naviku u cijelosti.

### Znajte kad je uzorak premalen za povjerenje

Stopa neuspjeha promjena izračunata iz tri postavljanja u sporom tjednu nije smislen signal; jedan neuspjeh pomiče postotak s 0% na 33% preko noći iz razloga koji možda nemaju veze s temeljnim rizikom. Prije reagiranja na metriku temeljenu na postotku provjerite temeljno brojanje. Kao praktično pravilo, stopu izračunatu iz manje od otprilike dvadeset do trideset temeljnih događaja tretirajte kao bučnu i zahtijevajte dulji prozor promatranja prije donošenja zaključka, i recite to izričito na nadzornoj ploči umjesto predstavljanja nestabilnog postotka malog uzorka s jednakim samopouzdanjem kao stabilnog velikog uzorka.

### Pazite na regresiju prema sredini prije nego intervenciji pripišete zasluge

Ako najgorem tjednu tima ikad po incidentima slijedi pozornost vodstva i naknadno poboljšanje, primamljivo je zasluge pripisati intervenciji. Često bi se dio tog poboljšanja dogodio svejedno, jer neobično ekstremno očitanje obično slijedi tipičnije čisto kao statistički artefakt, pojava zvana **regresija prema sredini**. Zaštitite se uspoređivanjem s dužom povijesnom osnovicom umjesto s jednom ekstremnom podatkovnom točkom koja je pokrenula pažnju, i primjerenom skromnošću oko toga koliko opaženog poboljšanja pripisati određenoj radnji.

### Potražite zbunjujuće varijable prije tvrdnje da je metrika uzrokovala ishod

Kad se dvije metrike kreću zajedno, učestalost postavljanja raste uz zadovoljstvo kupaca, oduprite se refleksu da tvrdite kako je jedna uzrokovala drugu prije razmatranja **zbunjujuće varijable**: skrivenog trećeg čimbenika koji pokreće obje. Lansiranje nove značajke može neovisno povećati i učestalost postavljanja (više naknadnih popravaka) i zadovoljstvo (sama značajka), bez ikakve uzročne veze između dviju metrika. Prije predstavljanja korelacije kao dokaza uzročnosti, aktivno pitajte što se još promijenilo u isto vrijeme što bi moglo objasniti oba kretanja.

### Koristite kontrolni grafikon, a ne jednu usporedbu prije i poslije

**Kontrolni grafikon** crta metriku kroz vrijeme s izričito prikazanim normalnim rasponom varijacije, tipično kao pojasevi oko središnjeg prosjeka. To vam omogućuje razlikovati pravi pomak, točku podataka ili trajan niz izvan normalnog raspona, od običnog šuma koji jedna usporedba prije i poslije ne može razlikovati. Prije proglašavanja "broj se poboljšao nakon promjene", nacrtajte dovoljno povijesnih podataka da vidite kako izgleda normalna varijacija i provjerite pada li očitanje nakon promjene doista izvan nje.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Prosjeci | Jednostavni, poznati, laki za izračun | Izobličeni odstupanjima na iskrivljenim inženjerskim podacima |
| Medijani i percentili | Otporni na odstupanja, pokazuju tipičan slučaj i rep zajedno | Nešto manje poznati netehničkoj publici |
| Jedna usporedba prije i poslije | Brza, intuitivna, laka za prezentirati | Ranjiva na regresiju prema sredini i na šum |
| Kontrolni grafikoni i dulje osnovice | Pouzdano razlikuje prave pomake od šuma | Traži više povijesnih podataka i više objašnjavanja netehničkoj publici |

Središnja napetost je **jednostavnost naspram strogosti**. Prosjeci i jedna usporedba prije i poslije lakše se računaju i objašnjavaju, što je upravo razlog zašto dominiraju neformalnim izvještavanjem, ali to su i dvije tehnike koje će najvjerojatnije proizvesti samouvjeren, pogrešan zaključak na vrsti bučnih, iskrivljenih podataka koje generiraju metrike ove knjige. Riješite napetost korištenjem strožih tehnika, medijana, percentila i kontrolnih grafikona, za svaku odluku sa stvarnim posljedicama, a jednostavnije tehnike rezervirajte za niskorizične, istraživačke poglede gdje pogrešno čitanje malo košta.

## Pitanja za raspravu s timom

1. **Koje pločice naše nadzorne ploče izvještavaju prosjek tamo gdje bi medijan ili percentil rekao istinitiju priču?** Vremenske inženjerske metrike gotovo su uvijek iskrivljene, a prosjek na iskrivljenim podacima može izgledati dobro dok tipičan slučaj ili najgori rep govore sasvim drugu priču. Revidirajte svoje vremenske pločice posebno zbog te zamjene.

2. **Koliko je malen temeljni uzorak iza naših metrika temeljenih na postotku i tretiramo li metriku iz deset događaja s jednakim samopouzdanjem kao onu iz tisuću?** Nestabilna stopa malog uzorka predstavljena bez temeljnog broja poziva na pretjeranu reakciju na šum. Provjerite svoje pločice stope neuspjeha promjena i slične postotne pločice zbog tog jaza.

3. **Jesmo li ikad intervenciji pripisali poboljšanje koje bi regresija prema sredini svejedno proizvela?** Ovo je jedna od najlakših statističkih pogrešaka za napraviti i najtežih za uočiti naknadno, jer su se intervencija i poboljšanje doista dogodili tim redom. Pogledajte unatrag nedavnu priču "popravili smo to" i iskreno pitajte je li usporedba s osnovicom bila dovoljno duga da to isključi.

4. **Gdje smo pretpostavili da je jedna metrika uzrokovala drugu bez provjere zbunjujuće varijable?** Dvije stvari koje se kreću zajedno su uobičajene; da jedna uzrokuje drugu jača je tvrdnja koja traži više dokaza. Odaberite korelaciju u koju vaš tim trenutno vjeruje i pokušajte imenovati vjerojatnu zbunjujuću varijablu koja bi je objasnila bez ikakve uzročne veze.

5. **Imamo li dovoljno povijesnih podataka da znamo kako izgleda normalna varijacija za naše najvažnije metrike ili uspoređujemo pojedinačne točke?** Bez osjećaja za normalni raspon svako pojedinačno očitanje izgleda alarmantno ili umirujuće ovisno o raspoloženju, a ne o dokazima. Raspravite je li vaša najpraćenija metrika ikad nacrtana kao kontrolni grafikon umjesto kao jedan broj.

6. **Kako trenutno komuniciramo nesigurnost netehničkim dionicima i implicira li naša nadzorna ploča više preciznosti nego što podaci zapravo podržavaju?** Grafikon bez naznake normalne varijacije ili veličine uzorka može navesti vodstvo da pretjerano reagira na šum ili, jednako često, odbaci pravi signal kao šum. Raspravite kako bi vaše izvještavanje moglo iskreno komunicirati to bez da postane nečitljivo.

## Pogled po sektorima

**Startup.** Mali timovi gotovo svugdje generiraju male uzorke, što znači da je upozorenje o malom uzorku u ovoj temi stalno važno. Oduprite se izvlačenju jakih zaključaka iz jednog lošeg tjedna ili jednog sjajnog; s tek šačicom podatkovnih točaka iskren odgovor na "je li ovo trend" često je "još ne znamo".

**Malo poduzeće.** Ugrađene nadzorne ploče gotovih alata često su zadano prosjeci i usporedbe jednog razdoblja jer se te najjednostavnije računaju i prikazuju. Gdje alat to dopušta, prebacite se na medijane za vremenske metrike i budite skeptični prema svakom naslovu "porast od 40% ovaj mjesec" izračunatom iz malog temeljnog broja.

**Veliko poduzeće.** Statističke pogreške na ovoj razini ugrađuju se u odluke o resursima i reorganizaciji koje pogađaju stotine ljudi. Uložite u analitičare ili ugrađene praktičare podataka koji mogu izgraditi prave kontrolne grafikone i provjeriti zbunjujuće varijable prije nego se usporedba među poslovnim jedinicama ili prije-i-poslije velike promjene predstavi vodstvu kao riješena činjenica.

**Vlada.** Statistički naivna usporedba koja hrani javno izvješće ili opravdanje proračuna može imati nerazmjerne stvarne posljedice i poziva upravo na onu vrstu provjere koja javno razotkriva traljavu analizu. Primijenite strože tehnike, kontrolne grafikone, dokumentirane veličine uzorka, provjere zbunjujućih varijabli, kao stalnu praksu za sve što se objavljuje izvana, a ne samo kao povremeni najbolji pokušaj.

## Primjeri

**Veliko poduzeće.** Vodstvo jedne softverske tvrtke slavilo je 25% poboljšanja stope neuspjeha promjena mjesec nakon uvođenja nove politike pregleda koda, pripisujući zasluge izravno politici. Pomnije gledanje pokazalo je da je mjesec "prije" bio neobično loš, uzrokovan migracijom jednog tima koja je pošla po zlu, a temeljni uzorak u oba mjeseca bio je ispod trideset postavljanja na razini tvrtke. Kontrolni grafikon s dvanaest mjeseci povijesti pokazao je da je novo očitanje bilo dobro unutar normalne varijacije, a ne pravi skok, i stvarni učinak politike, iako stvaran, bio je daleko manji nego što je naslovni broj sugerirao.

**Vlada.** Javna prijevozna agencija izvijestila je o velikom poboljšanju točnosti na godišnjoj razini za novo digitalizirani sustav rasporeda, uspoređujući jedan kvartal "prije" s jednim kvartalom "poslije". Neovisna revizija otkrila je da je kvartal "prije" koincidirao s nepovezanim građevinskim zatvaranjem koje je smanjilo učinak cijele mreže, a dulja osnovica pokazala je da se točnost već oporavljala prije lansiranja novog sustava. Revidirano izvješće agencije koristilo je puni višegodišnji kontrolni grafikon i pripisalo skromnije, ali obranjivije poboljšanje novom sustavu posebno.

## Poslovni argument: motivi, ROI i TCO

Povrat statističke pismenosti je izbjegnuto pogrešno usmjeravanje: organizacija koja ispravno pripisuje poboljšanje, ili ispravno prepoznaje šum kao šum, troši svoje sljedeće ulaganje tamo gdje će zaista pomoći umjesto da juri fantomski učinak. Gornji primjer iz poduzeća je tipičan: tvrtka koja je vjerovala da je samo njezina politika pregleda pokrenula 25% poboljšanja mogla bi podinvestirati u druge stvarne doprinositelje ili precijeniti vrijednost politike na način koji zavarava buduće odluke.

Ukupni trošak statističke strogosti uglavnom je promjena navike, a ne novi alati: odabir medijana umjesto prosjeka, provjera veličine uzorka prije reagiranja, crtanje dulje osnovice prije proglašavanja pobjede. Te navike malo koštaju za usvajanje i sprječavaju mnogo veći, teže uočljiv trošak odluka donesenih na samouvjerenim, pogrešnim zaključcima.

## Anti-obrasci i zamke

- **Izvještavanje prosjeka na iskrivljenim vremenskim podacima:** skriva tipičan slučaj i rep iza jednog varljivog broja.
- **Reagiranje na postotak bez vidljive veličine uzorka:** tretira šum iz šačice događaja kao stabilan, smislen trend.
- **Pripisivanje zasluga intervenciji bez isključivanja regresije prema sredini:** česta, laka za napraviti, teško uočljiva pogreška.
- **Tvrdnja uzročnosti iz korelacije bez razmatranja zbunjujućih varijabli:** precjenjuje što podaci zapravo podržavaju.
- **Usporedba jednog snimka prije i poslije umjesto crtanja dulje osnovice:** ne može razlikovati pravi pomak od obične varijacije.
- **Implicirati više preciznosti nego što podaci podržavaju u izvještavanju za vodstvo:** poziva na pretjeranu reakciju na šum ili odbacivanje pravog signala.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike se izvještavaju kao sirovi prosjeci i pojedinačni snimci prije i poslije bez pažnje na veličinu uzorka, iskrivljenost ili osnovnu varijaciju.
- **Razina 2, Razvoj:** Neki analitičari neformalno primjenjuju medijane ili percentile, ali nema dosljedne organizacijske prakse, a zbunjujuće varijable rijetko se provjeravaju.
- **Razina 3, Standardizacija:** Medijani i percentili su zadani za iskrivljene vremenske metrike; veličine uzoraka prikazuju se uz metrike temeljene na postotku u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Kontrolni grafikoni s povijesnim osnovicama standardna su praksa za svaku tvrdnju o pravom pomaku; zbunjujuće varijable aktivno se razmatraju prije uzročnih tvrdnji u izvještavanju.
- **Razina 5, Orkestracija:** Statistička strogost ugrađena je u sam alat, nadzorne ploče zadano prikazuju percentile i kontrolne pojaseve, a organizacija može pokazati da je određena prošla odluka ispravljena jer je statistički naivno čitanje uhvaćeno prije nego je oblikovalo strategiju.

## Ideje za raspravu

1. Koji bi naslovi na našoj nadzornoj ploči izgledali drukčije kad bismo prosjek zamijenili medijanom?
2. Jesmo li ikad promijenili odluku jer se pokazalo da je postotak temeljen na mnogo manjem uzorku nego što smo pretpostavljali?
3. Koju nedavnu priču "poboljšali smo ovu metriku" trebamo ponovno ispitati zbog regresije prema sredini?
4. Gdje bi dvije naše metrike mogle biti korelirane kroz skriveni treći uzrok, a ne tako da jedna pokreće drugu?
5. Pokazuju li naši najvažniji grafikoni normalni raspon varijacije ili samo jednu liniju trenda?

## Ključni zaključci

- Preferirajte **medijane i percentile** umjesto prosjeka za iskrivljene, vremenske inženjerske metrike.
- **Postotak iz malog uzorka** tretirajte kao bučan i recite to izričito umjesto da na njega reagirate kao na stabilan trend.
- Pazite na **regresiju prema sredini** prije pripisivanja zasluga intervenciji za poboljšanje koje je slijedilo neobično loše očitanje.
- **Korelacija nije uzročnost**; aktivno tražite zbunjujuće varijable prije uzročne tvrdnje.
- Koristite **kontrolni grafikon sa stvarnom povijesnom osnovicom**, a ne jedan snimak prije i poslije, da razlikujete pravi pomak od običnog šuma.

## Reference i dodatna literatura

- *The Signal and the Noise*, autor Nate Silver (razlikovanje pravog signala od šuma u nesavršenim podacima).
- *How to Measure Anything*, autor Douglas W. Hubbard (statističko zaključivanje za organizacijsko mjerenje).
- *Understanding Variation: The Key to Managing Chaos*, autor Donald J. Wheeler (kontrolni grafikoni i razlika između varijacije običnog i posebnog uzroka).
- *Thinking, Fast and Slow*, autor Daniel Kahneman (kognitivne pristranosti uključujući regresiju prema sredini i iluziju uzročne naracije).
- *The Visual Display of Quantitative Information*, autor Edward R. Tufte (iskreno, visokointegritetno predstavljanje kvantitativnih podataka).
