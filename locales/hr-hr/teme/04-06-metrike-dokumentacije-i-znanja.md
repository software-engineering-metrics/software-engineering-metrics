# 4.6 Metrike dokumentacije i znanja

## Pregled i motivacija

Ova tema zatvara 4. dio mjerenjem je li znanje potrebno za sigurno održavanje kodne baze zaista dokumentirano i pronalazljivo, a ne samo postoji li dokumentacija tehnički negdje. Tema 3.5 pokrila je komunikaciju i suradnju kao brigu iskustva programera; ova tema pokriva isti temeljni problem, dostupnost znanja, sa strane koda: ima li novi inženjer, ili postojeći koji radi na nepoznatom kodu, ono što mu treba da napravi sigurnu promjenu ili to znanje živi samo u glavama sve manjeg broja dugogodišnjih ljudi.

Izazov mjerenja ovdje je istinski težak, teži od većine drugih metrika u ovoj knjizi, jer su kvaliteta i korisnost dokumentacije inherentno subjektivniji od postotka pokrivenosti ili ocjene složenosti. Pristup ove teme je mjerenje zamjena za korisnost umjesto postojanja: koliko se često dokumentaciji zaista pristupa, koliko se često isto pitanje postavlja iznova unatoč postojanju dokumentiranog odgovora i koliko dugo je nekome tko ne poznaje sustav potrebno da postane produktivan u njemu. Nijedna od tih zamjena sama nije savršena, ali zajedno daju daleko iskreniju sliku od brojanja koliko wiki stranica ili README datoteka kodna baza sadrži.

Za velike timove brige ove teme ukrštaju se s organizacijskim stažem i fluktuacijom na načine koje je lako podcijeniti dok ih kriza ne prisili: sustav koji godinama održavaju ista dva inženjera može savršeno dobro funkcionirati s gotovo nikakvom pisanom dokumentacijom, sve dok oba ta inženjera ne odu unutar iste godine, kad organizacija otkrije da znanje nikad nije zapravo zabilježeno nigdje trajno. Poduzeća i vladine organizacije, s tipično duljim životnim vijekom sustava i manje sigurnim kontinuitetom osoblja od startupa, nose taj rizik akutnije od većine.

## Ključna načela

- **Postojanje dokumentacije nije isto što i korisnost dokumentacije.** Mjerite pomaže li zaista, a ne samo je li prisutna.
- **Ponavljana pitanja unatoč dokumentiranim odgovorima otkrivaju problem pronalazljivosti, a ne problem truda dokumentiranja.** Više sadržaja nije uvijek popravak.
- **Vrijeme uključivanja do produktivnog doprinosa je snažna, praktična zamjena** za ukupno zdravlje znanja, izravno povezana s metrikama suradnje iz teme 3.5.
- **Znanje koje živi samo u glavama ljudi je rizik trajnosti,** a ne stabilno, održivo stanje, koliko god trenutno dobro funkcioniralo.
- **Dokumentacija propada.** Stranica koja je prije godinu dana bila točna sada može biti aktivno zavaravajuća, a zastarjelost sama treba pratiti.

## Preporuke

### Pratite pristup dokumentaciji i zastarjelost, a ne samo postojanje

Gdje to vaša platforma za dokumentaciju podržava, pratite koliko se često stranice zaista pregledavaju i zasebno koliko je vremena prošlo od zadnjeg ažuriranja stranice u odnosu na to koliko se često temeljni sustav koji opisuje mijenjao (unakrsna provjera podataka o churnu iz teme 4.3 ovdje je izravno korisna). Stranica koja opisuje sustav koji se znatno promijenio otkad je stranica zadnji put uređena snažan je kandidat da bude aktivno zavaravajuća, a ne samo nekorisna, i taj signal zastarjelosti zaslužuje barem jednaku pažnju kao praćenje postoji li dokumentacija uopće.

### Pazite na ponavljana pitanja kao signal pronalazljivosti

Ako se isto pitanje iznova postavlja u timskom kanalu za razgovor ili tijekom uključivanja, unatoč tehnički postojećem dokumentiranom odgovoru negdje, taj obrazac otkriva problem pronalazljivosti, odgovor nije tamo gdje ga ljudi prirodno traže, a ne problem truda dokumentiranja koji bi više pisanja riješilo. Izričito pratite ponavljana pitanja i koristite ih da prioritizirate reorganizaciju ili bolje izlaganje postojećeg sadržaja umjesto pisanja novog.

### Mjerite vrijeme uključivanja do prvog smislenog, neovisnog doprinosa

Ta metrika, uvedena u temi 3.5 kao signal suradnje, jednako je signal zdravlja dokumentacije i znanja sa strane koda. Dosljedno kratko, predvidivo vrijeme uključivanja sugerira istinski dostupno, točno znanje; dugo, vrlo promjenjivo vrijeme, posebno ono koje jako ovisi o tome koja osoba slučajno uključuje novog člana tima, sugerira znanje koje živi opasno koncentrirano u individualnom sjećanju umjesto u trajnom, pisanom obliku.

### Izričito identificirajte i prioritizirajte nedokumentirana područja kritičnog znanja

Unakrsno provjerite podatke o koncentraciji znanja (analiza [faktora autobusa](https://en.wikipedia.org/wiki/Bus_factor) iz teme 3.5) s pokrivenošću dokumentacijom: sustav s faktorom autobusa jedan i bez smislene dokumentacije ozbiljan je, ukrštajući rizik koji zaslužuje prioritetnu pažnju nad dobro dokumentiranim sustavom s istim niskim faktorom autobusa, jer dokumentacija barem pruža djelomično ublažavanje dok se obučava posvećen nasljednik.

### Tretirajte dug dokumentacije kao kategoriju unutar svog backloga tehničkog duga

Umjesto praćenja jazova dokumentacije zasebno i neformalno, uklopite značajne jazove dokumentacije u isti vidljiv, kvantificiran backlog opisan u temi 4.5, posebno za kritične sustave s niskim faktorom autobusa, da se rad na dokumentaciji pošteno natječe za prioritiziran kapacitet umjesto da se trajno odgađa kao zadatak nižeg statusa u usporedbi s otklanjanjem duga usmjerenim na kod.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez mjerenja dokumentacije | Nisko opterećenje | Rizik znanja ostaje nevidljiv dok ga kriza ne prisili na otkriće |
| Brojanje postojanja dokumentacije (broj stranica, prisutnost README-a) | Jednostavno, lako izvještavati | Ne govori ništa o korisnosti, točnosti ni pronalazljivosti |
| Praćenje pristupa i zastarjelosti | Otkriva stvarnu korisnost i propadanje | Traži analitiku platforme dokumentacije i disciplinu stalnog pregleda |
| Vrijeme uključivanja kao zamjena | Praktično, konkretno, izravno povezano sa stvarnim poslovnim utjecajem | Neizravno; i drugi čimbenici osim dokumentacije utječu na brzinu uključivanja |

Središnja napetost je **mjerljivost naspram značenja**. Postojanje dokumentacije trivijalno je lako izbrojati i govori gotovo ništa korisno; istinska korisnost, može li netko zaista pronaći i osloniti se na dokumentirano znanje kad mu treba, je ono što je zapravo važno ali ga je teže izravno izmjeriti. Riješite napetost korištenjem zamjena koje ova tema preporučuje, obrazaca pristupa, zastarjelosti u odnosu na churn, ponavljanih pitanja i vremena uključivanja, u kombinaciji, prihvaćajući da nijedna sama nije savršena ali da je njihova konvergencija daleko značajnija od samog broja postojanja.

## Pitanja za raspravu s timom

1. **Postoji li za naš najkritičniji sustav s najnižim faktorom autobusa smislena, točna dokumentacija ili bi stručnjak koji odlazi sa sobom odnio većinu stvarnog znanja?** To je najoštrija, najkonkretnija verzija središnje brige ove teme; prvo iskreno odgovorite za svoj pojedinačno najrizičniji sustav.

2. **Koje se pitanje ponavljano postavlja u našem timskom kanalu za razgovor unatoč tome što dokumentiran odgovor postoji negdje?** Ako možete odmah imenovati jedno, to je problem pronalazljivosti vrijedan izravnog popravka, vjerojatno reorganizacijom ili boljim izlaganjem postojećeg sadržaja umjesto pisanjem novog.

3. **Koliko je dugo našem najnovijem novom članu tima trebalo da napravi prvi smisleni, neovisni doprinos i kako se to usporedilo s članom prije njega?** Velika, neobjašnjena varijanca među pojedincima često upućuje na znanje koje jako ovisi o tome tko slučajno nekoga uključuje, umjesto trajne, dostupne dokumentacije.

4. **Kad smo zadnji put provjerili je li dio dokumentacije još točan, u odnosu na to koliko se temeljni sustav promijenio otkad je napisana?** Ako je iskren odgovor "to ne provjeravamo sustavno", taj je rizik zastarjelosti vjerojatno veći nego što itko trenutno pretpostavlja.

5. **Uključuje li naš backlog tehničkog duga (tema 4.5) jazove dokumentacije ili se rad na dokumentaciji trajno odgađa kao zadatak nižeg statusa u usporedbi s popravcima koda?** Provjerite svoj stvarni backlog i vidite je li dug dokumentacije vidljiv i natječe li se za prioritiziran kapacitet ili je efektivno nevidljiv.

6. **Što bi nas koštalo da jedna ili dvije osobe koje razumiju naš najkritičniji, najmanje dokumentiran sustav odu unutar iste godine?** Na to konkretno, neugodno pitanje vrijedi iskreno odgovoriti umjesto tretiranja rizika kao apstraktnog ili malo vjerojatnog.

## Pogled po sektorima

**Startup.** Formalne metrike dokumentacije obično su nepotrebne s malim timom gdje se znanje širi kroz stalan, izravan razgovor. Rizik na koji treba paziti je ista koncentracija faktora autobusa na koju tema 3.5 upozorava, sada specifično primijenjena na dokumentaciju: kako tim raste preko veličine u kojoj svi razgovaraju svaki dan, nedokumentirano znanje koje je neformalno dobro radilo postaje stvarna obveza.

**Malo poduzeće.** Prvo prioritizirajte dokumentiranje svog pojedinačno najkritičnijeg, najmanje redundantnog sustava, čak i neformalno, umjesto pokušaja sveobuhvatne dokumentacije svega. Kratak, točan dokument koji pokriva vašu najrizičniju pojedinačnu točku otkaza donosi više stvarne vrijednosti od široke ali plitke pokrivenosti posvuda.

**Veliko poduzeće.** Zastarjelost i pronalazljivost dokumentacije ovdje se obje loše skaliraju, jer velika organizacija nakuplja dokumentaciju kroz mnoge timove i platforme brže nego itko može održavati njezinu ažurnost ili dosljednu organizaciju. Uložite u analitiku platforme dokumentacije da pratite pristup i zastarjelost u velikom mjerilu i dug dokumentacije tretirajte kao prvorazrednu kategoriju u svom backlogu duga na razini organizacije.

**Vlada.** Dug radni staž uobičajen u organizacijama javnog sektora može maskirati ozbiljan rizik nedokumentiranog znanja iza prividne stabilnosti, jer sustav koji petnaest godina održava ista osoba može savršeno dobro funkcionirati sve dok ta osoba ne ode u mirovinu. Zdravlje dokumentacije tretirajte izričito kao brigu o kontinuitetu poslovanja, izravno povezanu s planiranjem radne snage i nasljeđivanja, a ne samo kao inženjersku ljubaznost.

## Primjeri

**Veliko poduzeće.** Financijska tvrtka otkrila je, tijekom nepovezane reorganizacije, da njezin osnovni mehanizam za izračun rizika nema smislene dokumentacije osim nekoliko zastarjelih komentara u kodu, a dva inženjera koji su ga najbolje razumjeli bila su istodobno preraspoređena na novu inicijativu. Hitan napor dokumentiranja, proveden pod značajnim vremenskim pritiskom, izvukao je i zabilježio kritično znanje prije nego je preraspodjela stupila na snagu, ali je proces trajao nekoliko tjedana posvećenog vremena starijih inženjera koje se moglo rasporediti postupnije i jeftinije da se zdravlje dokumentacije pratilo i prioritiziralo proaktivno, umjesto otkriveno kao hitan slučaj.

**Vlada.** Desetljećima star sustav upravljanja slučajevima jedne državne vlade nakupio je znatnu dokumentaciju tijekom godina, ali revizija pronalazljivosti utvrdila je da novi članovi tima dosljedno ne mogu naći relevantnu postojeću dokumentaciju i opetovano postavljaju ista nekolicina pitanja u timskim kanalima, pitanja na koja je, zapravo, već bilo odgovoreno negdje u raširenoj, loše organiziranoj platformi dokumentacije agencije. Umjesto pisanja više sadržaja, agencija je uložila u reorganizaciju i poboljšanje strukture pretraživanja i navigacije svoje postojeće dokumentacije, a naknadna anketa pokazala je mjerljivo smanjenje ponavljanih pitanja i znatno brže prijavljeno iskustvo uključivanja za novo osoblje, bez dodavanja ijedne nove stranice sadržaja.

## Poslovni argument: motivi, ROI i TCO

Povrat namjernog mjerenja i upravljanja zdravljem dokumentacije je izbjegnut trošak krize: gornji primjer financijske tvrtke pokazuje razliku između proaktivnog, postupnog bilježenja znanja i skupog, sažetog hitnog napora prisiljenog neplaniranim kretanjem osoblja. Nedokumentirano kritično znanje je stalna obveza koja ne košta ništa vidljivo do trenutka kad odjednom postane vrlo skupa.

Ukupni trošak vlasništva je uglavnom disciplina praćenja zamjena koje ova tema preporučuje, obrazaca pristupa, zastarjelosti, ponavljanih pitanja, vremena uključivanja, i spremnost da se jazovi dokumentacije uklope u prioritiziran backlog umjesto tretiranja kao trajno nižeg statusa od rada usmjerenog na kod. Ta disciplina košta daleko manje od izvlačenja znanja u kriznom načinu rada koje primjer financijske tvrtke pokazuje kao alternativu.

## Anti-obrasci i zamke

- **Brojanje postojanja dokumentacije umjesto korisnosti:** ne govori gotovo ništa o tome je li znanje zaista dostupno kad je potrebno.
- **Pisanje više sadržaja kao odgovor na ponavljana pitanja, bez prethodne provjere pronalazljivosti:** često rješava potpuno pogrešan problem.
- **Nikad provjera zastarjelosti dokumentacije u odnosu na to koliko se sustav promijenio:** riskira aktivno zavaravajući, zastarjeli sadržaj.
- **Tretiranje duga dokumentacije kao trajno nižeg statusa od duga koda:** ostavlja ga kronično deprioritiziranim i nevidljivim na backlogu.
- **Zamjena prividne stabilnosti, sustava koji se godinama nije mijenjao, za nizak rizik:** može maskirati ozbiljan, nedokumentiran problem faktora autobusa iza sustava kojem jednostavno još nije trebao njegov jedini stručnjak.
- **Otkrivanje kritičnog nedokumentiranog znanja tek tijekom hitne tranzicije osoblja:** skup, izbježiv način neuspjeha koji je ova tema izgrađena spriječiti.

## Model zrelosti

- **Razina 1, Pokretanje:** Zdravlje dokumentacije se ne mjeri; koncentracija znanja i rizik zastarjelosti otkrivaju se samo kroz krizu.
- **Razina 2, Razvoj:** Neka dokumentacija postoji, ali nema sustavnog praćenja pristupa, zastarjelosti ni pronalazljivosti.
- **Razina 3, Standardizacija:** Pristup i zastarjelost prate se za kritične sustave, a vrijeme uključivanja mjeri se kao zamjena za zdravlje znanja u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Jazovi dokumentacije uklopljeni su u prioritiziran backlog tehničkog duga, unakrsno provjereni s rizikom faktora autobusa da se prepoznaju najozbiljniji kombinirani rizici.
- **Razina 5, Orkestracija:** Organizacija proaktivno prepoznaje i rješava rizik nedokumentiranog kritičnog znanja prije nego tranzicija osoblja prisili pitanje i može pokazati specifična, mjerljiva poboljšanja uključivanja ili odgovora na incidente praćena do ulaganja u dokumentaciju.

## Ideje za raspravu

1. Koja je naša najozbiljnija kombinacija niskog faktora autobusa i loše dokumentacije upravo sada?
2. Koje se pitanje ponavlja unatoč postojećem dokumentiranom odgovoru?
3. Kako bismo znali da je dio kritične dokumentacije postao zastario i zavaravajući?
4. Uključuje li naš backlog tehničkog duga jazove dokumentacije ili su nevidljivi?
5. Što bi nas koštalo da jedini stručnjak našeg najslabije dokumentiranog sustava ode ove godine?

## Ključni zaključci

- Mjerite **korisnost, a ne postojanje**: pomaže li dokumentacija zaista, koristeći zamjene poput obrazaca pristupa, zastarjelosti i ponavljanih pitanja.
- **Ponavljana pitanja unatoč dokumentiranim odgovorima** otkrivaju problem pronalazljivosti, a ne nužno problem truda oko sadržaja.
- **Vrijeme uključivanja do produktivnog doprinosa** snažna je, praktična zamjena za ukupno zdravlje znanja.
- **Nedokumentirano kritično znanje je ukrštajući rizik**, posebno u kombinaciji s niskim faktorom autobusa (tema 3.5); ne košta ništa vidljivo dok odjednom ne košta mnogo.
- Uklopite **jazove dokumentacije u svoj backlog tehničkog duga** (tema 4.5) da se pošteno natječu za prioritiziran kapacitet.

## Reference i dodatna literatura

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, autori Jared Bhatti, Zachariah Goldberg, Ted Kubaska i Sarah Moir (praktične prakse dokumentiranja za inženjerske timove).
- *A Philosophy of Software Design*, autor John Ousterhout (odnos dokumentacije, složenosti i održivosti).
- *Team Topologies*, autori Matthew Skelton i Manuel Pais (organizacijske implikacije dizajna koncentriranog naspram raspodijeljenog znanja).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (dokumentacija kao jedna od sposobnosti koreliranih s učinkom isporuke).
