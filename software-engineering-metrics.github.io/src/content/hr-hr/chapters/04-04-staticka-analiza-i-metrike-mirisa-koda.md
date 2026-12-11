# 4.4 Statička analiza i metrike mirisa koda

## Pregled i motivacija

Alati za **[statičku analizu](https://en.wikipedia.org/wiki/Static_program_analysis)** skeniraju izvorni kod bez njegova izvršavanja, označavajući obrasce za koje se zna da koreliraju s greškama, sigurnosnim ranjivostima ili problemima održivosti: nedostižan kod, neotvorene resurse, sumnjive pretvorbe tipova, duplicirana logika te širu kategoriju **mirisa koda** (code smells), strukturnih obrazaca koji nisu nužno greške ali obično kod čine težim za razumijevanje, testiranje ili sigurnu promjenu. Statička analiza je automatizirani, kontinuirani sloj ispod ciljanijih metrika u ostalim temama ovog dijela, koji se pokreće na svakom commitu i izvlači probleme u trenutku kad se uvedu, umjesto čekanja periodične revizije.

Središnja briga ove teme je jaz između onoga što alati statičke analize prijavljuju i onoga što zaista važi. Alat može označiti tisuće nalaza kroz veliku kodnu bazu, a sam broj nalaza je loša metrika, jer miješa trivijalne stilske sklonosti sa stvarnim, ozbiljnim rizikom i može se smanjiti potiskivanjem jednako lako kao stvarnim popravcima. Vrijednost statičke analize ne dolazi iz sirovog broja nalaza nego iz toga koliko dobro organizacija trijažira ozbiljnost, sprječava regresiju i odolijeva iskušenju da prosudbu alata tretira kao zamjenu za ljudski pregled umjesto njegove dopune.

Za velike timove statička analiza je jedini praktičan način provođenja osnovne razine kvalitete koda i sigurnosne higijene kroz kodnu bazu veću nego što je ijedan tim može ručno pregledati u cijelosti. Poduzeća i vladine organizacije, koje se često suočavaju sa zahtjevima usklađenosti oko sigurnih praksi kodiranja, ovise o statičkoj analizi kao dokumentiranom, revizibilnom dokazu da je osnovna razina nadzora dosljedno primijenjena, a ne samo kad je ljudski recenzent slučajno primijetio problem.

## Ključna načela

- **Sirovi broj nalaza je loša metrika sam po sebi.** Miješa trivijalne i ozbiljne probleme i može se igrati potiskivanjem umjesto stvarnim popravcima.
- **Trijaža ozbiljnosti važnija je od volumena.** Mali broj kritičnih nalaza zaslužuje više pažnje od velikog broja trivijalnih.
- **Statička analiza nadopunjuje ljudski pregled; ne zamjenjuje ga.** Alati hvataju obrasce; ne razumiju namjeru ni poslovni kontekst.
- **Trend "novo uvedenih problema" djelotvorniji je od ukupnog broja backloga.** Govori poboljšava li se ili nazaduje trenutna praksa.
- **Lažno pozitivni nalazi nagrizaju povjerenje u alat.** Neupravljana stopa lažnih pozitiva vodi timove da ignoriraju nalaze u cijelosti, uključujući prave.

## Preporuke

### Pratite nalaze ponderirane ozbiljnošću, a ne sirovi broj

Konfigurirajte svoje alate za statičku analizu da klasificiraju nalaze po ozbiljnosti (kritično, visoko, srednje, nisko ili ekvivalentna ljestvica) i pratite trend ponderiran ozbiljnošću umjesto ravnog ukupnog broja. Kodna baza s nula kritičnih nalaza i petsto stilskih prijedloga niske ozbiljnosti u vrlo je drugačijem stanju od one s pedeset kritičnih nalaza i bez stilskih problema, a sirovi broj ih tretira kao otprilike jednake kad nisu.

### Postavite vrata na novo uvedene nalaze, a ne na ukupni povijesni backlog

Većina uspostavljenih kodnih baza nosi naslijeđeni backlog nalaza koji prethodi trenutnoj praksi i bio bi nedopustivo skup za popraviti odjednom. Umjesto blokiranja svega rada dok se cijeli backlog ne počisti, postavite CI vrata na to uvodi li specifična promjena nove nalaze iznad dogovorenog praga ozbiljnosti, puštajući backlog da se postupno smanjuje kroz normalno održavanje dok se sprječava daljnje nakupljanje. Ta razlika zrcali preporuku donje granice pokrivenosti iz teme 4.2: štitite od regresije umjesto zahtijevanja nerealnog popravka odjednom.

### Aktivno upravljajte stopom lažnih pozitiva

Povremeno pregledajte uzorak nalaza, posebno svaku kategoriju s visokim volumenom, i provjerite koliko je istinskih lažnih pozitiva, slučajeva gdje je alat označio obrazac koji u kontekstu nije zapravo problematičan. Podesite konfiguraciju pravila da specifično potisnete istinski bučne, niskovrijedne kategorije pravila, umjesto puštanja timova da razviju naviku ignoriranja izlaza alata u cijelosti jer je previše njega šum. Visoka, neupravljana stopa lažnih pozitiva najbrži je pojedinačni način uništavanja vjerodostojnosti programa statičke analize.

### Koristite nalaze statičke analize kao poticaj za pregled, a ne automatsku presudu

Čak ni legitiman nalaz koji nije lažno pozitivan ne opravdava uvijek automatski, obvezan popravak; neki označeni obrasci prihvatljivi su zbog specifičnog konteksta koji alat ne može vidjeti. Izgradite lagan postupak da čovjek pregleda i ili popravi ili izričito, vidljivo odustane od nalaza uz dokumentiran razlog, umjesto da se slijepo provodi svaki nalaz kao obvezan ili dopušta tiho, nedokumentirano potiskivanje koje kroz vrijeme nagriza vrijednost alata.

### Kombinirajte statičku analizu s ostalim metrikama kvalitete koda u ovom dijelu

Nalazi statičke analize, ocjene složenosti (tema 4.1) i podaci o žarištima (tema 4.3) su komplementarni dokazi, a ne konkurentne metrike. Datoteka s visokom koncentracijom neriješenih nalaza statičke analize koja je ujedno žarište churna i složenosti posebno je jak kandidat za prioritiziranu pažnju, jer više neovisnih signala konvergira prema istom zaključku.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Sirovi broj nalaza kao metrika | Jednostavno za izvještavanje | Miješa trivijalne i ozbiljne probleme; lako se igra potiskivanjem |
| Trend ponderiran ozbiljnošću | Točnije odražava stvaran rizik | Traži stalno održavanje klasifikacije ozbiljnosti |
| Vrata na cijeli povijesni backlog | Maksimizira konačnu čistoću koda | Često nepraktično za uspostavljene kodne baze; može zaustaviti sav rad |
| Vrata samo na nove nalaze | Praktično, sprječava regresiju, pušta backlog da se postupno smanjuje | Naslijeđeni problemi opstaju dulje bez namjernog plana otklanjanja |

Središnja napetost je **temeljitost naspram praktičnosti**. Politika statičke analize koja traži da se cijeli povijesni backlog riješi prije nego bilo koji novi rad nastavi temeljita je ali obično nepraktična za svaku kodnu bazu sa stvarnom poviješću, a timovi pod tim pritiskom obično potiskuju nalaze u cijelosti umjesto da ih istinski poprave. Riješite napetost strogim postavljanjem vrata na nove nalaze uz pokretanje zasebnog, namjerno tempiranog napora otklanjanja prema naslijeđenom backlogu, prioritiziranog tehnikama ozbiljnosti i unakrsne provjere koje preporučuju ova tema i tema 4.3.

## Pitanja za raspravu s timom

1. **Pratimo li trend ponderiran ozbiljnošću ili samo sirovi ukupni broj nalaza?** Izvucite svoju stvarnu nadzornu ploču i provjerite; sirovi broj je zadan u mnogim alatima i često traži namjernu konfiguraciju da umjesto toga ispravno izvuče ozbiljnost.

2. **Koliki je naš trenutni naslijeđeni backlog neriješenih nalaza i imamo li namjeran, tempiran plan za njegovo smanjenje ili se samo beskonačno nakuplja?** Neriješen, tiho rastući backlog je čest i vrijedan iskrenog imenovanja umjesto ostavljanja neispitanim.

3. **Kolika je naša procijenjena stopa lažnih pozitiva za naše kategorije nalaza najvećeg volumena i jesmo li podesili konfiguraciju pravila kao odgovor?** Ako to nikad niste provjerili, uzmite uzorak nalaza iz svoje najbučnije kategorije i iskreno procijenite koliko je njih zaista djelotvorno.

4. **Vjeruju li inženjeri u našem timu nalazima statičke analize ili su naučili ignorirati ih jer je previše izlaza šum?** To je izravno, iskreno pitanje za provjeru osjećaja vrijedno postavljanja timu, jer alat koji se ignorira ne pruža stvarnu vrijednost bez obzira na teorijske mogućnosti.

5. **Kako trenutno postupamo s legitimnim nalazom za koji tim vjeruje da bi se trebalo odustati zbog specifičnog konteksta?** Provjerite čini li vaš postupak to vidljivom, dokumentiranom odlukom ili se događa kroz tiho, nedokumentirano potiskivanje koje kroz vrijeme nagriza signal alata.

6. **Gdje nalazi statičke analize, ocjene složenosti i podaci o žarištima konvergiraju na istoj datoteci ili modulu?** Izričito unakrsno provjerite ta tri signala; konvergencija kroz više neovisnih metrika jači je signal prioritizacije od bilo kojeg pojedinačnog.

## Pogled po sektorima

**Startup.** Lagan, besplatan alat za statičku analizu integriran u CI od početka jeftino je osiguranje i rano hvata istinske probleme, prije nego naslijeđeni backlog ima ikakvu priliku nakupiti se. Držite skup pravila usmjeren na istinski visokovrijedne kategorije s malo šuma, umjesto uključivanja svakog dostupnog pravila odmah.

**Malo poduzeće.** Većina modernih jezičnih ekosustava uključuje sposoban besplatan alat za statičku analizu; njegovo uključivanje u CI s razumnim zadanim skupom pravila traži malo ulaganja. Usmjerite se na postavljanje vrata na nove nalaze umjesto pokušaja rješavanja postojećeg backloga odjednom.

**Veliko poduzeće.** Namjerno upravljanje stopom lažnih pozitiva i trijažom ozbiljnosti postaje nužno na ovoj razini, jer će se slabo podešen alat koji generira prekomjeran šum kroz desetke timova ignorirati u cijeloj organizaciji. Uložite u posvećenog vlasnika konfiguracije samih alata statičke analize, tretirajući podešavanje pravila kao stalnu disciplinu, a ne jednokratni zadatak postavljanja.

**Vlada.** Nalazi statičke analize, posebno oni povezani sa sigurnošću, često su izravno relevantni za zahtjeve usklađenosti i revizije. Održavajte dokumentiran, revizibilan postupak kako se nalazi trijažiraju, popravljaju ili formalno odustaje od njih uz zabilježeno opravdanje, jer je upravo ta dokumentacija često ono što će vanjski revizor htjeti vidjeti.

## Primjeri

**Veliko poduzeće.** Nadzorna ploča statičke analize jedne softverske tvrtke nakupila je preko četrdeset tisuća neriješenih nalaza kroz kodnu bazu nakon nekoliko godina bez trijaže ponderirane ozbiljnošću, broj tako velik da su inženjeri uglavnom prestali uopće gledati nadzornu ploču. Revidiran pristup klasificirao je nalaze po ozbiljnosti, utvrdio da je manje od dvjesto istinski kritično i postavio CI vrata specifično na nove kritične i visoko ozbiljne nalaze dok je backlog niske ozbiljnosti prepustio postupnom smanjenju kroz normalno održavanje koda. Unutar šest mjeseci kritični nalazi pali su na jednoznamenkaste brojeve i, što je važnije, podaci ankete inženjera pokazali su obnovljeno povjerenje u izlaz alata sada kad je izvlačio upravljiv, istinski djelotvoran signal umjesto neodoljivog, ignoriranog backloga.

**Vlada.** Politika sigurnosti opskrbnog lanca softvera jedne obrambene agencije tražila je skeniranje statičkom analizom s nula neriješenih nalaza prije svakog izdanja, politika koja je u praksi vodila razvojne timove da potiskuju velik broj nalaza, uključujući neke istinske sigurnosne probleme, samo da zadovolje rokove izdanja pod neprovedivim vratima sve-ili-ništa. Revidirana politika tražila je nula novih kritičnih ili visoko ozbiljnih nalaza uvedenih bilo kojim izdanjem, uz dokumentiran, praćen plan otklanjanja i vremenski okvir za naslijeđeni backlog, koji tromjesečno pregledava odbor za sigurnosno upravljanje. Taj praktičan, fazni pristup i vratio je istinski sigurnosni nadzor novom kodu i ostvario stvaran, mjerljiv napredak prema naslijeđenom backlogu tijekom osamnaest mjeseci, za razliku od neprovedive prethodne politike koja je uglavnom proizvodila potiskivanje umjesto stvarnih popravaka.

## Poslovni argument: motivi, ROI i TCO

Povrat dobro upravljane statičke analize je hvatanje stvarnih grešaka i sigurnosnih ranjivosti prije nego stignu u produkciju, uz trošak daleko niži od ekvivalentnog truda ljudskog pregleda za isto pokrivanje. Gornji primjer obrambene agencije pokazuje cijenu pogreške: neprovediva politika sve-ili-ništa zapravo je smanjila istinski sigurnosni nadzor tjerajući potiskivanje, suprotno svojoj namjeri.

Ukupni trošak vlasništva uključuje same alate, često besplatne ili jeftine za uobičajene jezične ekosustave, i stalnu disciplinu trijaže ozbiljnosti, upravljanja lažnim pozitivima i planiranja otklanjanja naslijeđenog backloga. Ta stalna disciplina, više od samog alata, određuje pruža li program statičke analize istinsku, pouzdanu vrijednost ili se pogoršava u ignoriran šum.

## Anti-obrasci i zamke

- **Tretiranje sirovog broja nalaza kao metrike:** miješa trivijalne i ozbiljne probleme i lako se igra potiskivanjem.
- **Zahtijevanje da se cijeli povijesni backlog riješi prije nego bilo koji novi rad nastavi:** obično nepraktično i tjera potiskivanje umjesto stvarnih popravaka.
- **Ignoriranje stope lažnih pozitiva:** neupravljana razina šuma vodi timove da u cijelosti ignoriraju izlaz alata, uključujući prave nalaze.
- **Tiho, nedokumentirano potiskivanje legitimnih nalaza:** nagriza signal alata i ne ostavlja revizijski trag za potrebe usklađenosti.
- **Tretiranje nalaza statičke analize kao automatske presude bez ljudskog pregleda:** propušta kontekst koji alat ne može vidjeti.
- **Nikad unakrsna provjera nalaza sa složenošću i podacima o žarištima:** propušta jači signal prioritizacije koji pruža konvergentan dokaz.

## Model zrelosti

- **Razina 1, Pokretanje:** Statička analiza se ne pokreće, ili se nalazi nakupljaju neupravljano bez trijaže ozbiljnosti ili praćenja trenda.
- **Razina 2, Razvoj:** Neka statička analiza pokreće se u CI-ju, ali je trijaža ozbiljnosti nedosljedna a stopa lažnih pozitiva neupravljana.
- **Razina 3, Standardizacija:** Nalazi su ponderirani ozbiljnošću, a CI postavlja vrata na nove kritične i visoko ozbiljne nalaze, u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Stopa lažnih pozitiva aktivno se podešava, naslijeđeni backlog ima dokumentiran, tempiran plan otklanjanja, a odustajanja su vidljiva i dokumentirana.
- **Razina 5, Orkestracija:** Nalazi statičke analize, podaci o složenosti i podaci o žarištima rutinski se unakrsno provjeravaju radi prioritizacije ulaganja, a organizacija može pokazati specifična, mjerljiva poboljšanja grešaka ili sigurnosti praćena do programa.

## Ideje za raspravu

1. Koji je naš trenutni trend ponderiran ozbiljnošću i poboljšava li se ili pogoršava?
2. Koliko je velik naš naslijeđeni backlog nalaza i imamo li namjeran plan za njegovo smanjenje?
3. Kolika je naša procijenjena stopa lažnih pozitiva za našu najbučniju kategoriju nalaza?
4. Vjeruju li inženjeri u našem timu trenutno izlazu naše statičke analize ili ga ignoriraju?
5. Gdje se nalazi statičke analize podudaraju sa složenošću ili podacima o žarištima u našoj kodnoj bazi?

## Ključni zaključci

- Pratite **trend ponderiran ozbiljnošću**, a ne sirovi broj nalaza, koji miješa trivijalne i ozbiljne probleme.
- Postavite CI vrata na **novo uvedene nalaze**, a ne cijeli povijesni backlog, da spriječite regresiju bez zahtijevanja nepraktičnog popravka odjednom.
- Aktivno upravljajte **stopom lažnih pozitiva**; neupravljan šum uništava povjerenje u alat i vodi ignoriranju nalaza u cijelosti.
- Nalaze tretirajte kao **poticaj za ljudski pregled**, s vidljivim, dokumentiranim odustajanjima, a ne automatsku presudu ili tiho potiskivanje.
- Unakrsno provjerite statičku analizu s **podacima o složenosti i žarištima** (teme 4.1, 4.3) za konvergentan, jači dokaz prioritizacije.

## Reference i dodatna literatura

- *Static Program Analysis*, autori Anders Møller i Michael I. Schwartzbach (teorijske i praktične osnove tehnika statičke analize).
- Smjernice OWASP-a o statičkom testiranju sigurnosti aplikacija (SAST), dio šireg skupa resursa zaklade OWASP o praksama sigurnog razvoja softvera.
- *Refactoring: Improving the Design of Existing Code*, autor Martin Fowler (katalog mirisa koda na koji se oslanja velik dio alata statičke analize).
- *Working Effectively with Legacy Code*, autor Michael Feathers (upravljanje naslijeđenim backlogom problema kvalitete u uspostavljenoj kodnoj bazi).
