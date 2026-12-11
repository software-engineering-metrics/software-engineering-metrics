# 2.10 DORA okvir metrika

## Pregled i motivacija

**[DORA metrike](https://dora.dev/guides/dora-metrics/)** dolaze iz programa [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment, višegodišnjeg istraživačkog napora, kasnije objavljenog kao knjiga *Accelerate* autora Nicole Forsgren, Jeza Humblea i Genea Kima, koji je anketirao desetke tisuća inženjerskih stručnjaka da otkrije koje prakse isporuke koreliraju s organizacijskim učinkom. Rezultat su četiri metrike, uparene dvije i dvije: učestalost postavljanja (deployment frequency) i lead time promjena mjere brzinu; stopa neuspjeha promjena i vrijeme oporavka od neuspjelog postavljanja, često skraćeno na prosječno vrijeme oporavka (MTTR), mjere stabilnost. Nalaz istraživanja koji je okvir učinio značajnim bio je da su vrhunski izvođači bili istodobno brzi i stabilni, što je oborilo pretpostavku da se brzina i sigurnost međusobno isključuju, a taj je nalaz i dalje najjasniji primjer u ovoj knjizi načela uparivanja zaštitnih ograda iz teme 1.2: poticana metrika brzine, uparena sa zaštitnom ogradom stabilnosti, upravo je ono što najbolje organizacije zaista rade.

Ova knjiga pokriva DORA zadnju u ovom dijelu, namjerno, a ne kao organizacijski okvir dijela. Taj smještaj nije odbacivanje istraživanja, koje ostaje istinski strogo i vrijedno korištenja. Odražava specifično, stvarno ograničenje: DORA mjeri koliko brzo i koliko sigurno se cjevovod kreće, ali šuti o tome što se kroz cjevovod kreće. Tim može objavljivati izvrsne DORA brojeve dok se njegov stvarni izlaz tiho pomaknuo prema ponovnom radu na greškama ili je tehničkom dugu i sigurnosnom radu uskratio kapacitet, obrazac koji je Flow Framework iz tema 2.1 do 2.4 izgrađen posebno da izvuče a DORA ga ne može vidjeti. Koristite DORA kako ova tema predstavlja: dobro validirana, uža referentna mjera mehanike cjevovoda, a ne cjelokupna slika zdravlja isporuke.

Za velike timove preostala, istinska vrijednost DORA-e je usporedivost. Metrika izračunata dosljedno iz podataka cjevovoda i incidenata omogućuje organizaciji usporedbu sposobnosti isporuke kroz mnoge timove koji rade u različitim domenama bez problema jabuka-naspram-krušaka koji muči većinu međutimskih usporedbi. Poduzeća je i dalje koriste za prioritizaciju ulaganja u platformu; vladine organizacije je i dalje koriste da dokazima pokažu da je program modernizacije mjerljivo poboljšao mehaniku isporuke. Tretirajte to kao pravi, ograničen posao DORA-e, a teme Flow Frameworka ranije u ovom dijelu koristite za šire pitanje isporučuju li se uopće prave stvari.

## Ključna načela

- **DORA mjeri cjevovod, a ne vrijednost koja kroz njega teče.** Tema 2.1 izravno imenuje taj jaz; koristite raspodjelu toka (tema 2.3) da vidite ono što DORA ne može.
- **Brzina i stabilnost mjere se zajedno, nikad odvojeno.** Nadzorna ploča informirana DORA-om bez obje polovice zapravo ne koristi okvir.
- **Dosljednost definicije važnija je od sirovog broja.** Tim koji prelazi iz "srednje" u "visoku" izvedbu na dosljedno definiranoj metrici stvaran je signal; usporedba dva tima izračunata različito nije.
- **DORA mjeri sustav, a ne pojedince.** Primjena ovih metrika na pojedine inženjere razbija statističku osnovu okvira i poziva upravo na igranje protiv kojeg upozorava tema 1.2.
- **Sve četiri metrike su zamjene, a ne ciljevi.** Koreliraju s organizacijskim učinkom; jurenje samog broja, odvojeno od istinskog poboljšanja isporuke, poništava svrhu okvira.

## Preporuke

### Instrumentirajte učestalost postavljanja iz cjevovoda, brojeći samo produkcijska izdanja

**Učestalost postavljanja** mjeri koliko često tim uspješno izdaje u produkciju. Brojite samo uspješna produkcijska postavljanja, instrumentirana automatski iz podataka CI/CD cjevovoda, nikad samoprijavljena. Posebno pazite na igranje supstitucijom, dijeljenje jedne smislene promjene na nekoliko trivijalnih postavljanja samo da se napuše broj, praćenjem veličine postavljanja uz učestalost: pad prosječne veličine uz rastući broj najjasniji je znak da se to događa.

### Instrumentirajte lead time promjena od prvog commita do produkcije

**Lead time promjena** mjeri vrijeme od prvog commita promjene koda do njezina uspješnog postavljanja u produkciju. Izvještavajte i medijan i visoki percentil, a ne samo prosjek, slijedeći smjernice teme 1.6 o iskošenim vremenskim podacima, i pazite na definicijski zanos na bilo kojem kraju, koji laska broju bez ikakvog istinskog poboljšanja.

### Definirajte stopu neuspjeha promjena pisanim putem prije usporedbe među timovima

**Stopa neuspjeha promjena** mjeri postotak postavljanja koja uzrokuju neuspjeh koji traži otklanjanje, povrat, hitni ispravak ili incident. To je najteža od četiri za dosljedno definiranje, jer "neuspjeh" nije samo po sebi objektivan. Dogovorite pisanu definiciju prije usporedbe timova; bez nje, naizgled poštena usporedba može ozbiljno zavarati. Pazite na sumnjivo brzo poboljšanje bez ikakve temeljne promjene procesa iza njega, najjasniji znak igranja definicije, a ne istinskog napretka.

### Mjerite vrijeme oporavka od otkrivanja, a ne od događaja postavljanja

**Vrijeme oporavka od neuspjelog postavljanja** mjeri koliko dugo traje vraćanje usluge nakon što postavljanje uzrokuje neuspjeh. Počnite sat pri otkrivanju, a ne pri samom događaju postavljanja, da broj odražava stvarno kašnjenje oporavka, a ne jaz u nadzoru. Uložite posebno u mogućnost automatskog povrata, najčešću pojedinačnu polugu za istinsko poboljšanje ove metrike, umjesto prerano proglašavanje incidenta riješenim.

### Koristite metrike toka, a ne DORA, za dijagnosticiranje zašto se broj pomaknuo

Kad se DORA metrika pomakne, sama četiri broja rijetko objašnjavaju zašto. Koristite razlaganje cycle timea (tema 2.6), opterećenje toka (tema 2.4) i raspodjelu toka (tema 2.3) kao dijagnostički sloj ispod sažetih brojeva DORA-e i nikad ne koristite DORA metriku u pojedinačnoj ocjeni učinka, najštetnijoj zlouporabi kojoj je ovaj okvir izložen.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Puni DORA okvir, sve četiri metrike uparene | Istraživanjem validiran, odupire se igranju kroz uparivanje, omogućuje poštenu usporedbu među timovima | Šuti o vrsti vrijednosti koja se isporučuje; traži Flow Framework uz sebe za tu sliku |
| DORA kao jedini organizacijski skup metrika ovog dijela | Jednostavno, poznato većini inženjerskih vođa | Potpuno propušta pitanje mješavine vrijednosti, razlog ove knjige za njezino smanjenje prioriteta ovdje |
| DORA plus Flow Framework zajedno | Vidljiva i mehanika cjevovoda i mješavina vrijednosti | Traži održavanje dva rječnika metrika umjesto jednog |
| DORA primijenjen na razini pojedinca | Neposredno djelotvorno izgleda nekim menadžerima | Razbija statističku valjanost okvira; snažna izloženost Goodhartovu zakonu |

Središnja napetost je **mehanička strogost naspram poslovne čitljivosti**. Četiri metrike DORA-e precizno su definirane i istraživanjem validirane, što ih čini izvrsnima za usporedbu učinka cjevovoda među timovima, ali ta ista preciznost usko je ograničena na sam cjevovod i ne govori ništa o tome teče li kroz njega pravi posao. Riješite napetost zadržavanjem DORA-e kao referentnog sloja za zdravlje cjevovoda, pravog mjesta teme 2.10 u strukturi ove knjige, uz korištenje tema Flow Frameworka ranije u ovom dijelu za poslovno okrenuto pitanje mješavine vrijednosti, umjesto pokušaja da DORA odgovara na pitanje za koje nikad nije dizajnirana.

## Pitanja za raspravu s timom

1. **Instrumentiramo li sve četiri DORA metrike iz cjevovoda ili su neke samoprijavljene procjene?** Okvir izgrađen na objektivnom, istraživanjem validiranom mjerenju gubi velik dio vrijednosti čim broj postane najbolje nagađanje. Revidirajte stvarni izvor podataka svake metrike (tema 1.5).

2. **Dijele li svi timovi koje uspoređujemo DORA metrikama iste definicije postavljanja, promjene i neuspjeha?** Usporedba među timovima koji koriste različite definicije nije zapravo usporedba i može proizvesti nepoštene prosudbe o relativnom učinku.

3. **Je li itko u našoj organizaciji koristio DORA metriku u pojedinačnoj ocjeni učinka, formalno ili neformalno?** To je najštetnija zlouporaba okvira i često se događa tiho. Pitajte izravno i budite spremni na neugodan ali nužan odgovor.

4. **Bi li naši DORA brojevi mogli biti izvrsni dok je naša raspodjela toka (tema 2.3) tiho odlutala prema ponovnom radu ili od značajki?** To je upravo jaz koji sama DORA ne može vidjeti. Povucite oba skupa brojeva zajedno i provjerite pričaju li dosljednu priču.

5. **Kad se jedna od naših DORA metrika pomakne, imamo li dijagnostiku metrika toka da objasnimo zašto?** DORA broj sam govori da se nešto promijenilo, ne što. Provjerite mogu li vaši timovi odgovoriti na "zašto je lead time porastao ovaj mjesec" podacima, a ne samo nagađanjem.

6. **Kako bi se naša četiri DORA broja promijenila kad bismo namjerno pokušali igrati svaki od njih i bismo li to primijetili?** Prođite učestalost postavljanja, lead time, stopu neuspjeha promjena i vrijeme oporavka jednu po jednu, praktična primjena temeljne discipline teme 1.2 na ovaj specifičan okvir.

## Pogled po sektorima

**Startup.** Metrike brzine DORA-e obično dolaze prirodno malom timu koji već često postavlja; teža disciplina je iskreno instrumentirati stopu neuspjeha promjena i vrijeme oporavka umjesto pretpostavke stabilnosti jer se ništa nije ozbiljno pokvarilo. Uparivanje DORA-e s makar neformalnom podjelom stavki toka (tema 2.2) rano izbjegava gradnju lažnog osjećaja zdravlja isporuke oko same brzine cjevovoda.

**Malo poduzeće.** Većina modernih CI/CD platformi i platformi kontrole verzija izvozi podatke o učestalosti postavljanja i lead timeu uz minimalno postavljanje; povezivanje postavljanja s incidentima za stopu neuspjeha promjena obično traži više ručnog truda. Počnite s dvije metrike brzine i dodajte praćenje stabilnosti čim postoji neformalni dnevnik incidenata s kojim se može povezati.

**Veliko poduzeće.** Najveća preostala vrijednost DORA-e na ovoj razini je poštena, dosljedna usporedba među timovima za odluke o ulaganju u platformu. Standardizirajte definicije u cijeloj organizaciji (tema 1.4), automatizirajte instrumentaciju centralno i uparite svako DORA izvješće s prikazom raspodjele toka da vodstvo vidi i brzinu cjevovoda i mješavinu vrijednosti zajedno, a ne jedno bez drugog.

**Vlada.** DORA metrike i dalje daju programu modernizacije obranjiv, istraživanjem potkrijepljen način da nadzornim tijelima pokaže poboljšanje mehanike isporuke. Izvještavajte sve četiri metrike zajedno, nikad ne birajući laskavu polovicu, i uparite ih s raspodjelom toka da izvješće odgovori i na teže, važnije pitanje što brži cjevovod zapravo isporučuje.

## Primjeri

**Veliko poduzeće.** Program modernizacije platforme jedne velike telekomunikacijske tvrtke instrumentirao je sve četiri DORA metrike dosljedno kroz četrdeset produktnih timova i pokazao istinski pomak iz pojasa slabih u pojas visokih izvođača tijekom osamnaest mjeseci: učestalost postavljanja porasla otprilike deseterostruko, lead time pao s tjedana na dane, stopa neuspjeha promjena ostala ravna. Član uprave, pregledavajući prezentaciju, postavio je pitanje na koje sami DORA brojevi nisu mogli odgovoriti: koliko te brže isporuke je bila nova vrijednost za kupce, a koliko ponovni rad. Inženjerska organizacija nije imala odgovor dok nije usvojila klasifikaciju stavki toka sljedeći kvartal, koja je pokazala da je rad na značajkama zapravo pao kao udio ukupnog izlaza čak i dok su se DORA brojevi brzine poboljšavali, nalaz koji je preoblikovao prioritete programa za sljedeću godinu.

**Vlada.** Ured za IT modernizaciju jedne državne vlade usvojio je DORA metrike kao ugovorni uvjet za usporedbu sposobnosti isporuke nekoliko konkurentskih timova dobavljača, učinkovita upotreba usporedivosti okvira. Visoka učestalost postavljanja jednog dobavljača otkrila se, kad je uz nju zatražena stopa neuspjeha promjena, kao korelirana sa stopom neuspjeha gotovo tri puta višom od konkurenata, informacija koja je izravno informirala odluku ureda o obnovi ugovora. Ured je kasnije dodao zahtjev za raspodjelu toka istim ugovorima nakon što je otkrio da je dobavljač s najboljim DORA brojevima ujedno bio onaj koji troši najmanji udio kapaciteta na sigurnosno otklanjanje koje je ugovor izričito zahtijevao.

## Poslovni argument: motivi, ROI i TCO

Povrat dobrog usvajanja DORA-e, unutar njezina pravog opsega, je obranjiv, dokazima potkrijepljen odgovor na "postaje li naš cjevovod isporuke brži i sigurniji", što ostaje jedno od rješivijih pitanja u inženjerstvu na koje se može odgovoriti s povjerenjem. Taj odgovor opravdava ulaganje u platformu i alate stvarnim brojevima i omogućuje vodstvu usporedbu konkurentskih ulaganja na poštenoj, dosljednoj osnovi, upravo kako je oduvijek.

Ukupni trošak vlasništva je integracijski rad povezivanja događaja postavljanja sa zapisima incidenata za stopu neuspjeha promjena i vrijeme oporavka, netrivijalan kroz veliko, heterogeno okruženje alata. Dodatni trošak uparivanja DORA-e s temama Flow Frameworka ranije u ovom dijelu razmjerno je malen, jer je klasifikacija stavki toka konvencija izvještavanja slojem preko postojećeg posla, a ne paralelni sustav mjerenja, a povrat, hvatanje upravo slijepe točke mješavine vrijednosti koju ilustrira gornji telekomunikacijski primjer, vrijedan je tog skromnog dodatnog ulaganja.

## Anti-obrasci i zamke

- **Tretiranje DORA-e kao cjelokupne slike zdravlja isporuke:** vektor igranja koji smještaj ove teme treba suzbiti. Organizacija može predstaviti istinski izvrsne DORA brojeve, brza, česta, stabilna postavljanja, dok se njezina stvarna isporučena vrijednost tiho pomaknula prema ponovnom radu ili od značajki, a četiri metrike DORA-e same nikad neće otkriti taj pomak jer nikad nisu dizajnirane da ga mjere. Zaštitna ograda je uparivanje svakog DORA izvješća s raspodjelom toka (tema 2.3), tako da je brz, stabilan cjevovod koji isporučuje pogrešnu mješavinu posla vidljiv umjesto zamijenjen za istinsko zdravlje isporuke.
- **Izvještavanje samo polovice DORA-e koja se tiče brzine:** poništava središnji nalaz okvira da se brzina i stabilnost kreću zajedno kod visokih izvođača.
- **Korištenje DORA metrika u pojedinačnim ocjenama učinka:** razbija statističku valjanost okvira i poziva snažno igranje.
- **Uspoređivanje timova s nedosljednim definicijama:** proizvodi usporedbe koje izgledaju poštene ali nisu.
- **Samoprijavljeni DORA brojevi umjesto instrumentiranih iz cjevovoda:** uvodi upravo pristranost koju je okvir dizajniran eliminirati.
- **Tretiranje DORA-e kao dijagnostike umjesto sažetka:** ostavlja tim nesposobnim objasniti zašto se broj pomaknuo bez sloja metrika toka ispod njega.

## Model zrelosti

- **Razina 1, Pokretanje:** DORA metrike, ako se uopće prate, samoprijavljene su, nedosljedno definirane i nikad uparene s podacima o toku.
- **Razina 2, Razvoj:** Neki timovi instrumentiraju DORA iz cjevovoda, ali definicije variraju i ne postoji protuteža raspodjele toka za provjeru.
- **Razina 3, Standardizacija:** Sve četiri DORA metrike dosljedno su instrumentirane iz podataka cjevovoda i incidenata, s zajedničkim definicijama, i rutinski se prikazuju uz raspodjelu toka.
- **Razina 4, Upravljanje:** DORA i metrike toka pregledavaju se zajedno kao standardni par na svakoj razini organizacije, a DORA se nikad ne koristi za pojedinačnu evaluaciju.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifične slučajeve gdje je raspodjela toka uhvatila problem mješavine vrijednosti koji su izvrsni DORA brojevi sami prikrivali i namjerno koristi oba okvira za različita pitanja na koja svaki odgovara.

## Ideje za raspravu

1. Gdje nas naše četiri DORA metrike trenutno smještaju na spektru razina učinka, iskreno?
2. Mogu li naši DORA brojevi izgledati izvrsno dok je naša raspodjela toka tiho odlutala? Jesmo li ikad provjerili?
3. Je li itko ikad koristio DORA broj za prosuđivanje pojedinca, čak i neformalno?
4. Da je konkurent objavio svoje DORA brojeve, bi li naši povoljno stajali u usporedbi i bi li nam ta usporedba zaista rekla tko isporučuje više stvarne vrijednosti?

## Ključni zaključci

- Četiri metrike DORA-e, **učestalost postavljanja, lead time, stopa neuspjeha promjena i vrijeme oporavka**, po dizajnu uparuju brzinu sa stabilnošću i ostaju istinski istraživanjem validirane.
- Ova knjiga smješta DORA **zadnju u ovom dijelu** jer mjeri cjevovod, a ne vrijednost koja kroz njega teče; uparite je s raspodjelom toka (tema 2.3) za potpuniju sliku.
- Središnji vektor igranja teme je **zamjena izvrsnih DORA brojeva za potpuno zdravlje isporuke**; zaštitna ograda je uvijek izvještavanje DORA-e uz raspodjelu toka.
- **Nikad ne koristite DORA metrike u pojedinačnim ocjenama učinka**; valjanost okvira ovisi o mjerenju na razini sustava, a ne pojedinca.
- Koristite **metrike toka kao dijagnostički sloj** ispod sažetih brojeva DORA-e kad se jedan od njih pomakne.

## Reference i dodatna literatura

- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
