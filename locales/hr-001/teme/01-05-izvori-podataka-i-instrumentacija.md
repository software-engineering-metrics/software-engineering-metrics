# 1.5 Izvori podataka i instrumentacija

## Pregled i motivacija

Metrika je pouzdana tek koliko i podaci ispod nje, a većina programa metrika troši daleko više truda na dizajn nadzornih ploča nego na provjeru cjevovoda koji ih hrani. To je naopako. Prekrasno dizajniran grafikon izgrađen na nedosljednoj, samoprijavljenoj ili tiho pokvarenoj instrumentaciji gori je od nikakvog grafikona, jer izgleda mjerodavno a pogrešan je. Ova tema govori o neprivlačnom temelju koji ostatak ove knjige pretpostavlja: odakle inženjerski podaci zapravo dolaze, kada vjerovati automatiziranoj instrumentaciji više nego samoprijavi i neuspjesima kvalitete podataka koji tiho poništavaju metriku prije nego itko primijeti.

Podaci softverskog inženjerstva dolaze iz šačice vrsta izvora, svaki s različitim karakteristikama pouzdanosti. Kontrola verzija i [CI/CD](https://en.wikipedia.org/wiki/CI/CD) cjevovodi generiraju objektivne, vremenski označene, teško lažirane zapise o tome što se zaista dogodilo. Sustavi za praćenje zadataka i alati za upravljanje projektima generiraju zapise koji ovise o ljudima koji ispravno i brzo ažuriraju stanje, što često čine nedosljedno. Ankete generiraju samoprijavljene podatke koji su neprocjenjivi za stvari koje nijedan sustav ne može promatrati, poput zadovoljstva, ali podložni su pristranosti pamćenja i učincima društvene poželjnosti. Platforme za opservabilnost generiraju telemetriju na razini sustava koja je objektivna ali pokriva samo ono što je instrumentirano. Znati iz koje kategorije dolaze podaci neke metrike govori vam koliko joj vjerovati i na koje načine neuspjeha paziti.

Na razini poduzeća i vlade problemi kvalitete podataka se ukrštavaju jer udaljenost između porijekla podataka i njihove konačne uporabe na nadzornoj ploči raste kroz više sustava, integracija i transformacija. Polje koje u izvornom sustavu znači jednu stvar može do trenutka kad stigne do sloja izvještavanja značiti nešto suptilno drugačije, a nitko nizvodno ne primijeti jer broj i dalje izgleda uvjerljivo. Ispravna instrumentacija manje je uzbudljiva od ispravnih okvira, ali je temelj na kojem stoji sve ostalo u ovoj knjizi.

## Ključna načela

- **Preferirajte instrumentaciju umjesto samoprijave gdje god sustav može izravno promatrati događaj.** Vremenska oznaka postavljanja iz cjevovoda pouzdanija je od samoprijavljenog broja postavljanja tima.
- **Koristite samoprijavu samo za ono što se ne može izravno promatrati.** Zadovoljstvo, uočeno trenje i dobrobit nemaju zamjenu u sustavu zapisa; pitajte izravno i dobro dizajnirajte anketu (tema 3.7). Rezervirajte samoprijavu posebno za tu kategoriju.
- **Podaci svake metrike imaju izvorni sustav, način prikupljanja i poznat način neuspjeha.** Dokumentirajte sva tri, ne samo definiciju.
- **Kvaliteta podataka tiho propada.** Cjevovod koji je prije godinu dana radio ispravno danas može biti tiho pokvaren, a nadzorna ploča će nastaviti prikazivati pogrešan broj bez prigovora.
- **Instrumentirajte na mjestu istine, a ne nizvodno od prijevoda.** Svaki skok između događaja i nadzorne ploče prilika je da značenje zanese.

## Preporuke

### Prije povjerenja, preslikajte svaku metriku na njezin stvarni izvorni sustav

Za svaku metriku na nadzornoj ploči imenujte specifični sustav koji generira temeljni događaj: CI/CD cjevovod za događaje postavljanja, domaćin kontrole verzija za događaje commita i spajanja, sustav za praćenje incidenata za zapise o prekidima, platformu za ankete za samoprijavljeno zadovoljstvo. Ako ne možete imenovati točan sustav, zapravo ne znate odakle broj dolazi i ne možete procijeniti njegovu pouzdanost. Ovo je preslikavanje preduvjet za povelju upravljanja iz teme 1.4, a ne zasebna vježba.

### Instrumentirajte na događaju, a ne na izvješću

Najpouzdaniji podaci hvataju događaj automatski u trenutku kad se dogodi: cjevovod bilježi postavljanje čim završi, sustav kontrole verzija bilježi spajanje čim sleti. Podaci koji ovise o tome da se čovjek sjeti naknadno ažurirati polje statusa, označiti tiket "gotov", ručno upisati postavljanje u proračunsku tablicu, gube točnost što su dalje od stvarnog događaja i što je odgovorna osoba zaposlenija. Gdje god postoji automatizirani događaj, preferirajte ga umjesto ljudski prijavljene zamjene za istu činjenicu.

### Rezervirajte ankete za ono što vam može reći samo osoba

Neke stvari doista se ne mogu promatrati iz sistemske telemetrije: osjeća li inženjer da je njegov rad smislen, djeluje li proces frustrirajuće, raste li rizik od izgaranja. To zahtijeva izravno pitanje, a dobro dizajnirana anketa (tema 3.7 obrađuje mehaniku) pravi je alat. Pogreška je korištenje samoprijave za stvari koje je sustav mogao izravno promatrati, tražiti od inženjera da procijene vlastitu učestalost postavljanja umjesto da je izvuku iz cjevovoda, što unosi nepotreban šum i pristranost u podatke koji su mogli biti objektivni.

### Ugradite provjere kvalitete podataka u sam cjevovod

Tretirajte cjevovode metrika s istom strogošću kao produkcijski kod: dodajte automatske provjere koje signaliziraju kad izvor prestane slati podatke, kad se distribucija polja neočekivano pomakne ili kad brojanje neočekivano padne na nulu. Nadzorna ploča koja tiho prikazuje zastarjele ili pokvarene podatke kao da su tekući gora je od one koja vidljivo prikazuje "podaci nedostupni", jer prva nevidljivo nagriza povjerenje dok druga barem govori istinu o vlastitim ograničenjima.

### Dokumentirajte način prikupljanja uz definiciju

Definicija metrike ("lead time promjena") nije potpuna bez načina prikupljanja (mjereno od vremenske oznake prvog commita u kontroli verzija do vremenske oznake produkcijskog postavljanja u cjevovodu, isključujući hotfix grane). Dva tima s istom definicijom ali različitim načinom prikupljanja i dalje će proizvoditi neusporedive brojeve. Zabilježite oboje u povelji o metrikama iz teme 1.4 i promjenu bilo kojeg tretirajte kao promjenu koja zahtijeva isti dokumentirani pregled.

## Kompromisi: prednosti i nedostaci

| Vrsta izvora | Prednosti | Nedostaci |
| --- | --- | --- |
| Automatska instrumentacija cjevovoda (CI/CD, kontrola verzija) | Objektivna, vremenski označena, teško lažirana, mali tekući trud | Traži početno inženjersko ulaganje za izgradnju i održavanje |
| Podaci sustava za praćenje zadataka i upravljanje projektima | Široko dostupni, poznati timovima | Ovise o ljudskoj marljivosti; često nedosljedni među timovima |
| Ankete i samoprijava | Jedini izvor za subjektivno iskustvo (zadovoljstvo, dobrobit) | Pristranost pamćenja, pristranost društvene poželjnosti, umor od odgovaranja |
| Platforme za opservabilnost i telemetriju | Bogat signal na razini sustava, u stvarnom vremenu | Pokriva samo ono što je izričito instrumentirano; može biti skupo na velikom mjerilu |

Središnja napetost je **objektivnost naspram pokrivenosti**. Automatska instrumentacija najpouzdaniji je izvor ali uopće ne može promatrati subjektivno iskustvo, dok ankete mogu doseći upravo ono što automatizacija ne može, ali nose stvaran rizik pristranosti. Riješite napetost korištenjem automatske instrumentacije gdje god se događaj može izravno promatrati, a samoprijavu rezervirajte posebno i isključivo za ono što doista traži pitanje osobi, nikad kao lijenu zamjenu za podatke koje je sustav mogao pružiti.

## Pitanja za raspravu s timom

1. **Možemo li za svojih pet najvažnijih metrika imenovati točan izvorni sustav i način prikupljanja ili pretpostavljamo definiciju ne znajući odakle podaci zapravo dolaze?** Ovo je iznenađujuće čest jaz: metrika se usvoji iz okvira ili zadane nadzorne ploče dobavljača i nitko u trenutnom timu zapravo ne zna koji sustav generira temeljne podatke ili kako. Pratite svaku do njezina podrijetla kao grupnu vježbu.

2. **Koje se naše metrike oslanjaju na samoprijavu za nešto što je sustav mogao izravno promatrati i što bi trebalo da tu samoprijavu zamijenimo pravom instrumentacijom?** Samoprijavljeni brojevi postavljanja, samoprijavljeni radni sati i samoprocijenjeni cycle time česti su primjeri korištenja pogrešnog izvora podataka za nešto što bi automatizacija mogla pouzdanije uhvatiti. Prepoznajte ih i dajte prednost zamjeni onih s najvećim ulozima.

3. **Kako bismo znali da se jedan od naših cjevovoda podataka tiho pokvario?** Većina organizacija otkrije pokvaren cjevovod metrika tek kad netko primijeti da broj izgleda nevjerojatno, što može trajati mjesecima. Raspravite imaju li ijedan vaši cjevovoda danas automatske provjere zdravlja, a ako ne, kojima su najpotrebnije prvima.

4. **Gdje je prijevod između sustava promijenio značenje metrike a da to nitko nije namjerno odlučio?** Polje koje u izvornom sustavu znači jednu stvar može nakon integracije ili migracije značiti nešto suptilno drugačije, a dobiveni broj može izgledati uvjerljivo a biti pogrešan. Prođite cijeli put podataka svoje najbitnije metrike i potražite točke prijevoda.

5. **Dokumentiramo li načine prikupljanja, a ne samo definicije, u našoj povelji o metrikama?** Dva tima mogu dijeliti ime i definiciju metrike dok je računaju iz različitih načina prikupljanja, proizvodeći brojeve koji zapravo nisu usporedivi. Revidirajte uzorak svojih povelja zbog upravo tog jaza.

6. **Kako razlikujemo pravi trend od artefakta kvalitete podataka kad se broj neočekivano pomakne?** Nagli pomak metrike često je prvi znak ili stvarne promjene ili pokvarenog cjevovoda, a razlikovanje ta dva traži poznavanje izvora podataka dovoljno dobro da se brzo istraži. Raspravite stvarni proces vašeg tima za zadnji neobjašnjivi pomak metrike na koji ste naišli.

## Pogled po sektorima

**Startup.** S malim stogom većina vaših metrika može doći izravno od vašeg CI/CD pružatelja, domaćina kontrole verzija i laganog alata za ankete, bez izgradnje prilagođenih cjevovoda. Rizik je preskakanje čak i osnovnih provjera zdravlja jer se tim brzo kreće; petominutna automatska provjera da izvor podataka još šalje događaje jeftino je osiguranje od tihog letenja naslijepo.

**Malo poduzeće.** Oslonite se na ugrađeno izvještavanje svojih postojećih alata umjesto izgradnje prilagođenih cjevovoda podataka koje nemate kapaciteta održavati. Budite izričiti koji brojevi dolaze iz automatiziranih sustava, a koji su procjene koje netko upisuje u proračunsku tablicu, jer to dvoje nosi vrlo različitu pouzdanost, čak i ako završe na istoj stranici.

**Veliko poduzeće.** Problemi kvalitete podataka ukrštavaju se kroz integracije, migracije i granice poslovnih jedinica. Uložite u centralizirane, dobro nadzirane cjevovode podataka za svoje najbitnije metrike, ugradite automatske provjere kvalitete podataka kao standardnu praksu i revidirajte načine prikupljanja, a ne samo definicije, kad god uspoređujete metrike kroz poslovne jedinice.

**Vlada.** Podrijetlo podataka može nositi pravnu i revizijsku težinu: objavljena brojka učinka možda mora preživjeti vanjsku reviziju ne samo svoje vrijednosti, nego cijelog lanca prikupljanja. Izričito dokumentirajte porijeklo podataka, čuvajte povijesne zapise o načinima prikupljanja čak i nakon promjene metodologije i budite spremni pokazati točno kako je broj proizveden, a ne samo što trenutno pokazuje.

## Primjeri

**Veliko poduzeće.** Vodstvo inženjerstva financijske tvrtke dvije je godine pratilo "lead time promjena" prije nego je otkrilo da je migracija cjevovoda podataka osamnaest mjeseci ranije tiho zamijenila izvor vremenske oznake s prvog commita na kreiranje pull requesta, skraćujući prividni lead time u prosjeku za nekoliko sati kroz svaki tim, a da to nitko nije primijetio ni odobrio. Popravak je uveo provjeru kvalitete podataka koja svaki tjedan uspoređuje distribuciju svake metrike i signalizira statistički neobične pomake na ljudski pregled, hvatajući još dva tiha problema cjevovoda u sljedećoj godini.

**Vlada.** Javna nadzorna ploča pouzdanosti usluga prometne agencije oslanjala se na mješavinu automatske senzorske telemetrije i ručno unesenih izvješća o incidentima iz regionalnih ureda. Revizija je otkrila da regije s manje osoblja sustavno podcjenjuju manje incidente, ne iz nepoštenja nego jednostavno jer se ručni unos natjecao za vrijeme s hitnijim poslom, što je značilo da je objavljena brojka pouzdanosti bila bolja od stvarnosti upravo u regijama koje su najmanje mogle priuštiti da nedovoljno financirano održavanje prođe neprimijećeno. Popravak agencije zamijenio je ručni unos incidenata automatskim bilježenjem pokrenutim senzorima gdje god je izvedivo i dodao dokumentiranu procjenu pokrivenosti ručnog izvještavanja uz objavljenu brojku.

## Poslovni argument: motivi, ROI i TCO

Povrat solidne instrumentacije je pouzdanost: vodstvo koje vjeruje svojim podacima može odlučno djelovati na njima, dok tim koji se opekao na tiho pokvarenom cjevovodu počinje preispitivati svaki broj, što usporava svaku odluku koja ovisi o metrikama. Taj je gubitak povjerenja skup i težak za popraviti, često traje daleko dulje za obnovu nego što bi koštalo izvorno ulaganje u instrumentaciju.

Ukupni trošak vlasništva dobre instrumentacije uključuje početni inženjerski rad na izgradnji pouzdanih cjevovoda i tekući trošak praćenja kvalitete podataka, a oba je lako podinvestirati jer nijedno ne proizvodi vidljivu pločicu nadzorne ploče. To je podinvestiranje lažna ušteda: cijena otkrivanja tiho pokvarenog cjevovoda nakon mjeseci odluka donesenih na lošim podacima daleko je viša od cijene izgradnje provjera zdravlja koje bi ga uhvatile prvog dana.

## Anti-obrasci i zamke

- **Povjerenje u broj bez poznavanja njegova izvornog sustava:** metrika usvojena iz okvira ili zadanih postavki dobavljača bez da itko prati odakle podaci zapravo dolaze.
- **Samoprijava onoga što je sustav mogao izravno promatrati:** unosi nepotreban šum i pristranost u podatke koji su mogli biti objektivni.
- **Bez automatskih provjera kvalitete podataka na cjevovodu metrika:** tiho pokvaren cjevovod može mjesecima neprimijećeno prikazivati pogrešne brojeve.
- **Dokumentiranje samo definicije, a ne načina prikupljanja:** dva tima s istim imenom metrike i dalje mogu računati neusporedive brojeve.
- **Nadzorna ploča koja prikazuje "0" ili zastarjele podatke kao tekuće, bez naznake kvara izvora:** gora od vidljive poruke "podaci nedostupni".
- **Slabo opremljene regije ili timovi sustavno podcjenjuju zbog tereta ručnog unosa:** jaz u kvaliteti podataka koji korelira upravo s područjima kojima treba najviše pažnje.

## Model zrelosti

- **Razina 1, Pokretanje:** Nitko ne može pouzdano pratiti metriku do njezina izvornog sustava; cjevovodi nemaju provjere zdravlja, a kvarovi prolaze neprimijećeno.
- **Razina 2, Razvoj:** Neke metrike imaju dokumentirane izvore, ali načini prikupljanja su nedosljedni, a provjere kvalitete podataka u najboljem slučaju ad hoc.
- **Razina 3, Standardizacija:** Svaka upravljana metrika dokumentira svoj izvorni sustav i način prikupljanja; automatizirani cjevovodi preferiraju se umjesto samoprijave gdje god se događaj može izravno promatrati.
- **Razina 4, Upravljanje:** Automatske provjere kvalitete podataka nadziru svaki bitan cjevovod, signaliziraju anomalije na pregled, a porijeklo podataka dokumentirano je i može se revidirati.
- **Razina 5, Orkestracija:** Organizacija tretira kvalitetu podataka kao prvorazrednu inženjersku disciplinu s vlastitim nadzorom i odgovorom na incidente i može na zahtjev pokazati puno porijeklo svake objavljene metrike.

## Ideje za raspravu

1. Možemo li odmah, uživo, na ovom sastanku pratiti naše tri najvažnije metrike do njihova točnog izvornog sustava?
2. Koje se naše trenutne metrike oslanjaju na samoprijavu za nešto što bi sustav mogao izravno izmjeriti?
3. Ima li ijedan naš cjevovod metrika danas automatske provjere zdravlja?
4. Kad smo zadnji put otkrili tiho pokvaren cjevovod podataka i koliko je dugo bio pogrešan?
5. Gdje ručni unos podataka stvara jaz između prijavljene i stvarne stvarnosti?

## Ključni zaključci

- Preferirajte **automatsku instrumentaciju** umjesto samoprijave gdje god sustav može izravno promatrati događaj; samoprijavu rezervirajte za istinski subjektivno iskustvo.
- Svaka metrika treba dokumentirani **izvorni sustav i način prikupljanja**, a ne samo definiciju.
- Kvaliteta podataka **tiho propada**; ugradite automatske provjere u sam cjevovod umjesto da kvar otkrijete slučajno.
- Instrumentirajte **na događaju**, a ne nizvodno od prijevoda, da smanjite zanošenje između onoga što se dogodilo i onoga što nadzorna ploča prikazuje.
- Cijena tiho pokvarenog cjevovoda, mjeseci odluka donesenih na lošim podacima, daleko premašuje cijenu provjera zdravlja koje bi ga uhvatile.

## Reference i dodatna literatura

- *Observability Engineering*, autori Charity Majors, Liz Fong-Jones i George Miranda (načela dizajna instrumentacije i telemetrije).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (pristup instrumentaciji iza DORA metrika).
- *Data Quality: The Accuracy Dimension*, autor Jack E. Olson (koncepti kvalitete podataka primjenjivi na cjevovode metrika).
- *How to Measure Anything*, autor Douglas W. Hubbard (metode mjerenja veličina koje se čine teškima za izravno promatranje).
