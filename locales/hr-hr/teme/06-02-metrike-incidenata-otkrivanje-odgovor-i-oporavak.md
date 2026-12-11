# 6.2 Metrike incidenata: otkrivanje, odgovor i oporavak

## Pregled i motivacija

Ova tema mjeri što se događa kad se proračun pogrešaka iz teme 6.1 potroši kroz stvarni neuspjeh: **incident**, neplaniran događaj koji pogoršava ili prekida uslugu. Četiri metrike čine standardni rječnik za mjerenje koliko dobro organizacija postupa u tome: **prosječno vrijeme do otkrivanja (MTTD)**, koliko prođe prije nego organizacija primijeti da nešto nije u redu; **prosječno vrijeme do potvrde (MTTA)**, koliko prođe prije nego netko preuzme odgovornost za odgovor; **prosječno vrijeme do rješavanja** ili **oporavka (MTTR)**, koliko prođe dok se usluga ne vrati, isti koncept koji je tema 2.10 pokrila specifično za neuspjehe uzrokovane postavljanjem, sada poopćen na bilo koji incident bez obzira na uzrok; i **učestalost incidenata**, jednostavno koliko se često incidenti uopće događaju.

Središnja briga ove teme, koja odjekuje tretiranje stope neuspjeha promjena u temi 2.10, je da su ti brojevi pouzdani samo koliko i organizacijska kultura oko iskrenog prijavljivanja i klasificiranja incidenata. Tim koji se boji krivnje za incident ima svaki poticaj da podprijavljuje, odgađa potvrdu da izbjegne "mjerenje vremena" ili klasificira ozbiljan događaj kao manji da zaštiti vlastite metrike. Praksa **[postmortema bez okrivljavanja](https://en.wikipedia.org/wiki/Just_culture)**, pokrenuta u organizacijama poput Etsyja i formalizirana u Googleovoj SRE literaturi, postoji upravo da ukloni taj poticaj, a ova je tema tretira kao preduvjet pouzdanih podataka o incidentima, a ne kao neobveznu kulturnu ljubaznost nadodanu na metrike.

Za velike timove metrike incidenata otkrivaju djeluje li sposobnost otkrivanja i odgovora organizacije, među ostalim ulaganjima alati za povrat promjena iz teme 2.10, zaista u stvarnim, raznolikim uvjetima, a ne samo u specifičnom scenariju neuspjeha uzrokovanog postavljanjem koji je ta tema pokrila. Poduzeća i vladine organizacije koje upravljaju kritičnom infrastrukturom ovise o tim metrikama i interno, da pokreću istinsko operativno poboljšanje, i izvana, da pokažu kupcima, regulatorima ili javnosti da se incidentima postupa kompetentno i da se kroz vrijeme poboljšavaju.

## Ključna načela

- **Kultura bez okrivljavanja je preduvjet pouzdanih podataka o incidentima**, a ne neobvezan dodatak; strah od krivnje kvari prijavljivanje, brzinu potvrde i klasifikaciju ozbiljnosti jednako.
- **Otkrivanje, potvrda i rješavanje su različite faze s različitim popravcima.** Sporo ukupno vrijeme oporavka može skrivati vrlo različite temeljne probleme ovisno o tome koja je faza zaista spora.
- **Učestalost incidenata i MTTR su uparen signal**, slično DORA-inoj stopi neuspjeha promjena i vremenu oporavka (tema 2.10): nijedan sam ne pokazuje cijelu priču.
- **Klasifikacija ozbiljnosti traži istu strogost kao klasifikacija pobjeglih grešaka** (tema 5.1): dosljedni, dokumentirani kriteriji, a ne ad hoc prosudba.
- **Vrijednost postmortema je u sustavnom učenju, a ne u proizvodnji broja.** Metrika je nusprodukt dobre prakse, a ne njezin cilj.

## Preporuke

### Razložite vrijeme odgovora na incident na njegove različite faze

Mjerite i izvještavajte vrijeme otkrivanja (od stvarnog početka neuspjeha do trenutka kad netko primijeti), vrijeme potvrde (od obavijesti do trenutka kad netko preuzme odgovornost) i vrijeme rješavanja (od preuzimanja odgovornosti do istinskog oporavka) odvojeno, umjesto samo jednog, miješanog zbroja. Svaka faza upućuje na drugačiji popravak: sporo otkrivanje upućuje na jaz u nadzoru i upozorenjima, spora potvrda na problem procesa dežurstva ili eskalacije, a sporo rješavanje na jaz u alatima, priručnicima ili dijagnostičkim sposobnostima (tema 2.10 pokriva to specifično za neuspjehe uzrokovane postavljanjem).

### Izgradite i zaštitite istinski proces postmortema bez okrivljavanja

**Postmortem bez okrivljavanja** istražuje što se dogodilo i zašto je sustav to dopustio, izričito izbjegavajući pripisivanje krivnje pojedincu za pogrešku koju je svaka razumna osoba u istim okolnostima, s istim informacijama, mogla uvjerljivo napraviti. Aktivno štitite tu disciplinu: vodstvo koje modelira nekažnjavajuće odgovore na incidente, izričita pisana politika i navika pitanja "što u našem sustavu je to dopustilo" umjesto "tko je to napravio" su sve nužna, trajna ulaganja, a ne jednokratna izjava o politici.

### Klasificirajte ozbiljnost dosljednim, dokumentiranim, revidiranim kriterijima

Primijenite istu disciplinu koju tema 5.1 preporučuje za pobjegle greške na klasifikaciju ozbiljnosti incidenata: fiksna, dokumentirana ljestvica temeljena na stvarnom utjecaju na kupce ili poslovanje, dosljedno primijenjena kroz timove, povremeno revidirana zbog odstupanja. Nedosljedna klasifikacija, neki timovi velikodušni, neki strogi, čini incidentne podatke na razini organizacije nepouzdanima za usporedbu jednako kao što bi to činili nedosljedno klasificirani podaci o greškama.

### Pratite učestalost incidenata i MTTR zajedno, nikad izolirano

Poboljšani MTTR uz rastuću učestalost incidenata može upućivati na tim koji postaje bolji u gašenju požara dok se pouzdanost temeljnog sustava zapravo pogoršava; padajuća učestalost incidenata uz pogoršani MTTR može upućivati na rjeđe ali ozbiljnije, teže dijagnosticirane neuspjehe koji zamjenjuju česte manje. Pregledavajte oboje zajedno, točno preslikavajući disciplinu uparivanja brzine i stabilnosti iz DORA metrika 2. dijela, da dobijete iskrenu kombiniranu sliku.

### Izdvojite i pratite sustavne stavke akcije iz postmortema, a ne samo metrike

Prava vrijednost procesa postmortema su specifične, sustavne stavke akcije koje proizvodi: dodano nedostajuće upozorenje, poboljšan priručnik, uklonjena jedinstvena točka otkaza. Pratite te stavke akcije do dovršetka s istom disciplinom kao zaostatak tehničkog duga iz teme 4.5, jer postmortem koji proizvodi uvid ali ne i provedbu troši organizacijsko učenje koje proces treba uhvatiti.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Miješana, jedinstvena metrika vremena odgovora na incident | Jednostavna za izvještavanje | Skriva koja specifična faza, otkrivanje, potvrda, rješavanje, je stvarni problem |
| Metrike incidenata razložene po fazama | Dijagnostičke, upućuju izravno na pravi popravak | Traži pažljiviju instrumentaciju svakog prijelaza faze |
| Pregled incidenata usmjeren na krivnju | Djeluje odgovorno, zadovoljava želju za dodjelom odgovornosti | Kvari iskrenost budućeg prijavljivanja i rijetko popravlja stvarni sustavni uzrok |
| Praksa postmortema bez okrivljavanja | Proizvodi iskrene podatke i istinske sustavne popravke | Traži trajno kulturno ulaganje i disciplinu vodstva za održavanje |

Središnja napetost je **privlačnost individualne odgovornosti naspram praktične potrebe za iskrenim prijavljivanjem**. Okrivljavanje pojedinca nakon incidenta može djelovati zadovoljavajuće i može izgledati kao odlučno vodstvo, ali pouzdano kvari podatke svakog budućeg incidenta, jer ljudi podprijavljuju, odgađaju potvrdu ili krivo klasificiraju ozbiljnost čim se boje osobnih posljedica. Riješite napetost u korist prakse bez okrivljavanja namjerno i dosljedno, shvaćajući da istinska odgovornost dolazi od popravljanja sustava koji je dopustio neuspjeh, a ne od kažnjavanja pojedinca koji se slučajno našao prisutan kad se dogodio.

## Pitanja za raspravu s timom

1. **Razlažemo li vrijeme odgovora na incident na faze otkrivanja, potvrde i rješavanja ili pratimo samo jedan miješani broj?** Ako postoji samo miješani broj, odaberite nedavni značajan incident i pokušajte retroaktivno rekonstruirati raščlambu po fazama da vidite što bi otkrila.

2. **Bi li naš tim istinski vjerovao da je naš proces postmortema bez okrivljavanja ili strah od posljedica još oblikuje kako se incidenti prijavljuju i raspravljaju?** Pitajte to izravno i iskreno; navedena politika bez okrivljavanja koja se zapravo ne živi ne proizvodi pouzdane podatke.

3. **Bi li dva različita tima klasificirala ozbiljnost istog incidenta jednako?** Odaberite stvaran, dvosmislen prošli incident i neka predstavnici različitih timova neovisno klasificiraju, zatim usporedite rezultate.

4. **Pregledavamo li učestalost incidenata i MTTR zajedno ili jedan dobiva više pozornosti od drugog?** Provjerite svoju stvarnu praksu izvještavanja i pregleda za to uparivanje, preslikavajući istu disciplinu koju tema 2.10 preporučuje za DORA metrike stabilnosti.

5. **Koliki je postotak stavki akcije iz naših postmortema u zadnjih šest mjeseci zaista dovršen?** Ako to trenutno ne pratite, taj je jaz vrijedno imenovati; proces postmortema s niskom stopom dovršetka stavki akcije proizvodi uvid bez provedbe.

6. **Je li strah od krivnje ikad uzrokovao da netko odgodi prijavu ili potvrdu incidenta?** To je neugodno ali važno pitanje; iskren odgovor "da, i evo što se dogodilo" daleko je vrjedniji za zdravlje vašeg procesa incidenata od refleksnog "ne".

## Pogled po sektorima

**Startup.** Odgovor na incidente je često neformalan iz nužde s malim timom, a formalno razlaganje po fazama može isprva biti nepotrebno. Navika vrijedna ranog usvajanja su norme rasprave bez okrivljavanja od prvog incidenta, jer su kulturne navike postavljene rano daleko lakše održati nego naknadno ugraditi kad se obrazac sklon okrivljavanju već učvrstio.

**Malo poduzeće.** Jednostavan, zajednički zapisnik incidenata, čak i neformalan, s osnovnom klasifikacijom ozbiljnosti i kratkom retrospektivom bez okrivljavanja za sve značajno, hvata većinu vrijednosti ove teme bez potrebe za sofisticiranim alatima ili posvećenom platformom za upravljanje incidentima.

**Veliko poduzeće.** Dosljedna klasifikacija ozbiljnosti i istinska, održana kultura bez okrivljavanja obje su teže za održati na velikoj razini, a obje su ključne za pouzdane, usporedive podatke o incidentima kroz desetke timova. Uložite u dokumentirane kriterije klasifikacije, povremenu reviziju i aktivno modeliranje odgovora bez okrivljavanja od strane vodstva, jer pomak kulture prema okrivljavanju obično postupno uđe bez namjernog, trajnog protutlaka.

**Vlada.** Incidenti koji utječu na javne usluge ili kritičnu infrastrukturu često su pod vanjskim nadzorom, medijskom pozornošću ili formalnom istragom, što stvara snažan pritisak prema traženju krivca koji može izravno potkopati internu praksu bez okrivljavanja ako se aktivno ne upravlja. Održavajte jasnu internu disciplinu bez okrivljavanja za istinsko sustavno učenje, odvojenu od bilo kojeg vanjskog procesa odgovornosti koji može uslijediti nakon ozbiljnog incidenta, i jasno priopćite tu razliku osoblju.

## Primjeri

**Veliko poduzeće.** Inženjerska kultura jedne tvrtke za plaćanja godinama je neformalno tretirala incidente kao nešto s čim treba izbjegavati brzo se identificirati da se ne izgleda odgovorno, što je dovelo do dosljedno loših vremena otkrivanja i potvrde koja je vodstvo isprva pripisivalo neadekvatnim alatima za nadzor. Kulturni pomak prema istinskim postmortemima bez okrivljavanja, uključujući vodstvo koje javno i specifično hvali brzu, iskrenu potvrdu incidenta, a ne samo brzo rješavanje, proizveo je mjerljivo poboljšanje i vremena otkrivanja i vremena potvrde unutar dva kvartala, otkrivajući da je izvorno usko grlo bilo kulturno, strah od krivnje, a ne tehničko, neadekvatni alati, kako se isprva pretpostavljalo.

**Vlada.** Operativni centar jedne agencije za javni prijevoz povijesno je klasificirao gotovo svaki poremećaj usluge kao "manji" u svom internom zapisniku incidenata, obrazac koji je novi direktor sigurnosti smatrao sumnjivim s obzirom na stalne, neformalne pritužbe terenskog osoblja o ozbiljnim ponavljajućim problemima. Istraga je otkrila da je klasifikacija "manji" izbjegavala opterećujući formalni proces prijavljivanja potreban za više razine ozbiljnosti, stvarajući nenamjeran poticaj za podklasifikaciju. Agencija je pojednostavila svoje formalne zahtjeve prijavljivanja za sve razine ozbiljnosti i izričito zaštitila osoblje od krivnje za iskreno prijavljivanje ozbiljnosti, a kasniji podaci o incidentima pokazali su točniju, i znatno višu, stopu istinski značajnih poremećaja, napokon dajući vodstvu iskrenu sliku prema kojoj može prioritizirati ulaganje u infrastrukturu.

## Poslovni argument: motivi, ROI i TCO

Povrat istinski bezkrivnih, dobro klasificiranih, po fazama razloženih metrika incidenata su iskreni podaci koji zaista pokreću sustavno poboljšanje, umjesto utješne ali lažne slike proizvedene podprijavljivanjem ili krivom klasifikacijom potaknutom strahom. Primjer tvrtke za plaćanja gore to konkretno pokazuje: kulturni popravak, a ne ulaganje u alate, riješio je ono što je vodstvo pogrešno dijagnosticiralo kao tehnički problem otkrivanja.

Ukupni trošak vlasništva je uglavnom kulturno ulaganje i ulaganje u proces: trajna predanost vodstva praksi bez okrivljavanja, dokumentirani i revidirani kriteriji klasifikacije ozbiljnosti i disciplina praćenja stavki akcije postmortema do dovršetka. To ulaganje košta manje od alternative, programa metrika incidenata koji proizvodi pouzdano pogrešne podatke jer je strah pokvario svaki ulaz u njega.

## Anti-obrasci i zamke

- **Pregled incidenata usmjeren na krivnju:** kvari iskrenost prijavljivanja, brzinu potvrde i klasifikaciju ozbiljnosti za svaki budući incident.
- **Praćenje samo miješanog broja vremena odgovora:** skriva koja specifična faza, otkrivanje, potvrda, rješavanje, je zapravo problem.
- **Nedosljedna klasifikacija ozbiljnosti kroz timove:** čini incidentne podatke na razini organizacije nepouzdanima za usporedbu.
- **Pregledavanje učestalosti incidenata i MTTR-a izolirano:** propušta kombiniranu, iskrenu sliku koju pruža uparen signal.
- **Proces postmortema koji proizvodi uvid ali ne i dovršene stavke akcije:** troši organizacijsko učenje koje proces treba uhvatiti.
- **Navedena politika bez okrivljavanja koju vodstvo zapravo ne živi:** proizvodi isto kvarenje podataka potaknuto strahom kao otvoreno okrivljujuća kultura.

## Model zrelosti

- **Razina 1, Pokretanje:** Odgovor na incidente je neformalan, prijavljivanje nedosljedno, a kultura sklona okrivljavanju aktivno obeshrabruje iskreno prijavljivanje.
- **Razina 2, Razvoj:** Neko praćenje incidenata postoji, ali je klasifikacija ozbiljnosti nedosljedna a praksa bez okrivljavanja navedena ali se dosljedno ne živi.
- **Razina 3, Standardizacija:** Metrike incidenata razložene po fazama s dosljednom, dokumentiranom klasifikacijom ozbiljnosti prate se u cijeloj organizaciji, uz istinsku praksu postmortema bez okrivljavanja.
- **Razina 4, Upravljanje:** Učestalost incidenata i MTTR pregledavaju se zajedno, stavke akcije postmortema prate se do dovršetka, a klasifikacija se povremeno revidira radi dosljednosti.
- **Razina 5, Orkestracija:** Organizacija ima dokazanu, održanu evidenciju prakse bez okrivljavanja koja proizvodi iskrene podatke i istinske sustavne popravke, a metrike incidenata izravno i pouzdano informiraju odluke o ulaganju u pouzdanost.

## Ideje za raspravu

1. Bi li naš proces postmortema preživio iskren test je li istinski bez okrivljavanja?
2. Kakva je raščlamba po fazama, otkrivanje, potvrda, rješavanje, našeg najsporijeg nedavnog incidenta?
3. Bi li dva tima klasificirala ozbiljnost našeg zadnjeg značajnog incidenta jednako?
4. Koliki je postotak naših nedavnih stavki akcije iz postmortema zaista dovršen?
5. Je li strah od krivnje ikad oblikovao kako se incident prijavio ili raspravljao u našem timu?

## Ključni zaključci

- **Kultura postmortema bez okrivljavanja je preduvjet** pouzdanih podataka o incidentima; strah od krivnje kvari prijavljivanje, brzinu potvrde i klasifikaciju jednako.
- Razložite vrijeme odgovora na faze **otkrivanja, potvrde i rješavanja**, a svaka upućuje na drugačiji popravak.
- Klasificirajte ozbiljnost **dosljednim, dokumentiranim, revidiranim kriterijima**, preslikavajući disciplinu pobjeglih grešaka iz teme 5.1.
- Pregledavajte **učestalost incidenata i MTTR zajedno**, nikad izolirano, ista disciplina uparivanja kao DORA-ine metrike stabilnosti.
- Pratite **stavke akcije postmortema do dovršetka**; metrika je nusprodukt dobre prakse, a ne njezin cilj.

## Reference i dodatna literatura

- *Site Reliability Engineering: How Google Runs Production Systems*, urednici Betsy Beyer, Chris Jones, Jennifer Petoff i Niall Richard Murphy (praksa postmortema bez okrivljavanja i metrike incidenata).
- *The Site Reliability Workbook*, urednici Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara i Stephen Thorne (praktične smjernice za odgovor na incidente i postmortem).
- *The Field Guide to Understanding Human Error*, autor Sidney Dekker (temeljni argument za sustavnu istragu neuspjeha bez okrivljavanja).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog (2012): rana, utjecajna artikulacija prakse bez okrivljavanja u softverskim operacijama.
