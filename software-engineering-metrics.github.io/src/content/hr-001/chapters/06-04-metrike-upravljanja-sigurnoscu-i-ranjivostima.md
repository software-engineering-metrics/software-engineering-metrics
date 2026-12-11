# 6.4 Metrike upravljanja sigurnošću i ranjivostima

## Pregled i motivacija

Ova tema zaključuje 6. dio proširenjem iste discipline pouzdanosti koju je ovaj dio izgradio, postavljanja ciljeva, uparivanja zaštitnih ograda, iskrenog prijavljivanja incidenata, na različit ali blisko povezan rizik: ne kvari li se sustav sam od sebe, nego kvari li ga ili iskorištava netko namjerno. Metrike **upravljanja ranjivostima** mjere koliko dobro organizacija pronalazi i popravlja sigurnosne slabosti prije nego se iskoriste: koliko ranjivosti postoji, koliko su ozbiljne i, presudno, koliko brzo se otklone nakon otkrivanja, jer je poznata a neispravljena ranjivost trajan, kvantificiran rizik koji je organizacija odlučila nositi, bilo namjerno ili iz nemara.

Središnja briga ove teme izravno je paralelna tretiranju nalaza statičke analize u temi 4.4: sirovi broj ranjivosti je loša metrika, miješa trivijalne i kritične probleme i izložena je upravo istim rizicima igranja, sužavanju definicije, potiskivanju i igranju pragova, koje tema 1.2 opisuje općenito. Specifičan dodatak koji sigurnosne metrike traže je vrijeme do otklanjanja praćeno prema ozbiljnosti, jer kritična ranjivost koja mjesecima stoji neispravljena predstavlja temeljno drugačiji rizik od iste ranjivosti uhvaćene i popravljene unutar jednog dana, informaciju koju sam broj ne može prenijeti.

Za velike timove sigurnosne metrike nose posljedice izvan neposrednog tehničkog rizika: poduzeća se suočavaju s ugovornom i reputacijskom izloženošću zbog proboja, a vladine organizacije s posljedicama za nacionalnu sigurnost, pravnim posljedicama i posljedicama za javno povjerenje koje sigurnosne metrike čine pitanjem istinskog javnog interesa, a ne samo internom inženjerskom brigom. Ova tema tretira upravljanje ranjivostima s istom strogošću i istom disciplinom uparivanja zaštitnih ograda koju ova knjiga primjenjuje u cijelosti, jer su sigurnosne metrike izložene svakom riziku igranja koji ova knjiga opisuje, s odgovarajuće višim ulozima kad igranje uspije.

## Ključna načela

- **Vrijeme do otklanjanja po ozbiljnosti važnije je od sirovog broja ranjivosti.** Kritičan problem neispravljen mjesecima temeljno je drugačiji rizik od istog problema uhvaćenog i brzo popravljenog.
- **Sigurnosne metrike izložene su istim rizicima igranja kao nalazi statičke analize** (tema 4.4), s višim ulozima kad igranje uspije.
- **Klasifikacija ozbiljnosti traži vanjske, standardizirane kriterije** gdje god je moguće, a ne čisto internu prosudbu koja može skliznuti prema blagosti.
- **Ranjivost otkrivena i brzo popravljena znak je zdravog procesa, a ne neuspjeh koji treba skrivati.** Kažnjavanje otkrivanja obeshrabruje prijavljivanje o kojem cijeli ovaj sustav ovisi.
- **Sigurnosni dug je kategorija tehničkog duga** (tema 4.5) i treba se natjecati za prioritizirani kapacitet otklanjanja na istoj izričitoj, kvantificiranoj osnovi.

## Preporuke

### Pratite vrijeme do otklanjanja po ozbiljnosti kao primarnu metriku

Za svaku otkrivenu ranjivost zabilježite njezinu ozbiljnost (koristeći standardiziranu ljestvicu poput [Common Vulnerability Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS, gdje je primjenjivo) i pratite vrijeme od otkrivanja do istinskog otklanjanja, a ne do zatvaranja tiketa ili do spajanja popravka koji još nije postavljen. Postavite izričite ciljeve vremena otklanjanja po ozbiljnosti, obično mjerene u danima za kritične probleme i tjednima za one niže ozbiljnosti, i pratite usklađenost s tim ciljevima kao primarnu metriku sigurnosnog zdravlja, umjesto sirovog, neponderiranog broja ranjivosti.

### Koristite standardiziranu ocjenu ozbiljnosti umjesto čisto interne prosudbe

Gdje je dostupan standardiziran vanjski sustav ocjenjivanja poput CVSS-a, koristite ga kao primarnu osnovu za klasifikaciju ozbiljnosti umjesto oslanjanja u cijelosti na internu, potencijalno nedosljednu prosudbu. To preslikava disciplinu klasifikacije pobjeglih grešaka iz teme 5.1 i disciplinu klasifikacije incidenata iz teme 6.2, ovdje primijenjenu specifično na sigurnost, i opire se istom riziku blagog odstupanja na koji te teme upozoravaju, jer je vanjski usidrenu ocjenu teže tiho redefinirati prema dolje od čisto interne.

### Izgradite istinski nekažnjavajuću kulturu otkrivanja ranjivosti i interne prijave

Izravno primijenite načelo postmortema bez okrivljavanja iz teme 6.2 na sigurnost: inženjera koji otkrije i prijavi ranjivost koju je sam uveo, ili istraživača koji odgovorno otkrije onu pronađenu izvana, treba tretirati kao nekoga tko pruža vrijednu uslugu, a ne kao nekoga tko priznaje neuspjeh. Kažnjavanje otkrivanja, interno ili od vanjskih istraživača, pouzdano obeshrabruje upravo prijavljivanje o kojem cijeli sustav upravljanja ranjivostima ovisi, tjerajući stvaran rizik u podzemlje umjesto u upravljan proces otklanjanja.

### Tretirajte sigurnosni dug kao kategoriju unutar svog zaostatka tehničkog duga

Uključite poznate ranjivosti s prihvaćenim rizikom, one namjerno još neotklonjene zbog konkurentskih prioriteta, u isti vidljivi, kvantificirani zaostatak tehničkog duga opisan u temi 4.5, s istim okvirom troška popravka naspram troška nošenja. To sprječava da sigurnosni rizik ili nestane u nevidljivi, nedokumentirani status "znamo za to" ili se nepošteno natječe protiv rada na značajkama bez izričitog, kvantificiranog argumenta za svoj prioritet.

### Kombinirajte metrike ranjivosti s kontekstom izloženosti i iskoristivosti

Nije svaka ranjivost s istom nominalnom ocjenom ozbiljnosti nositelj istog stvarnog rizika: kritična ranjivost u internom alatu bez vanjske mrežne izloženosti je drugačiji rizik od iste nominalne ozbiljnosti u usluzi okrenutoj internetu koja obrađuje podatke kupaca. Gdje je izvedivo, ponderirajte prioritizaciju stvarnom izloženošću i kontekstom iskoristivosti, a ne samo ocjenom ozbiljnosti, tako da se kapacitet otklanjanja najprije koncentrira na istinski najrizičnije stavke.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Sirovi broj ranjivosti | Jednostavno za izvještavanje | Miješa trivijalne i kritične probleme; lako se igra potiskivanjem |
| Praćenje ponderirano ozbiljnošću, vrijeme do otklanjanja | Odražava stvarnu izloženost riziku kroz vrijeme | Traži disciplinsku, dosljednu klasifikaciju i praćenje |
| Čisto interna prosudba ozbiljnosti | Fleksibilno, prilagođeno kontekstu | Sklono blagom odstupanju i nedosljednosti među timovima |
| Standardizirana vanjska ocjena (npr. CVSS) plus ponderiranje kontekstom | Dosljedno, vanjski usidreno, opire se igranju | Traži dodatnu analizu konteksta za istinski točnu prioritizaciju |

Središnja napetost je **dosljednost naspram konteksta**. Čisto standardiziran pristup ocjenjivanju dosljedan je i otporan na igranje, ali može propustiti istinski kontekst, izloženost i iskoristivost, koji određuje stvarni rizik; čisto kontekstualan, interno prosuđivan pristup hvata nijanse ali je sklon istom riziku blagog odstupanja na koji ova knjiga upozorava za svaku drugu metriku ovisnu o klasifikaciji. Riješite napetost sidrenjem na standardiziranom ocjenjivanju kao dosljednoj osnovi, zatim primjenom dokumentiranog, revizijom provjerljivog ponderiranja kontekstom povrh nje, umjesto bilo kojeg ekstrema samog.

## Pitanja za raspravu s timom

1. **Pratimo li vrijeme do otklanjanja po ozbiljnosti ili samo sirovi broj ranjivosti?** Izvucite svoju stvarnu trenutnu metriku i provjerite razlikuje li kritičan problem koji mjesecima stoji neispravljen od onog popravljenog unutar jednog dana, jer sirovi broj te vrlo različito rizične situacije tretira identično.

2. **Koristimo li standardiziran vanjski sustav ocjenjivanja ozbiljnosti ili se klasifikacija oslanja na čisto internu, potencijalno nedosljednu prosudbu?** Ako je čisto interna, raspravite što bi usvajanje standarda poput CVSS-a promijenilo u vašoj trenutnoj praksi klasifikacije.

3. **Bi li se inženjer koji je uveo, a zatim prijavio ranjivost osjećao sigurno to učiniti ili bi se bojao kazne?** To je izravna sigurnosno-specifična verzija pitanja o kulturi bez okrivljavanja iz teme 6.2, a iskren odgovor ovdje je iznimno važan za to mogu li se vaši podaci o ranjivostima uopće pouzdati.

4. **Imamo li vidljiv, kvantificiran zaostatak poznatih ranjivosti s prihvaćenim rizikom ili status "znamo za to" tiho postaje nevidljiv i nerješavan kroz vrijeme?** Provjerite prati li se vaš sigurnosni dug s istom strogošću kao opći zaostatak tehničkog duga (tema 4.5).

5. **Uzima li naša prioritizacija otklanjanja u obzir stvarnu izloženost i iskoristivost ili se oslanja isključivo na nominalnu ocjenu ozbiljnosti bez obzira na kontekst?** Odaberite stvaran primjer gdje su dvije ranjivosti sa sličnom nominalnom ozbiljnošću nosile vrlo različit stvarni rizik i raspravite bi li ih vaš trenutni proces ispravno prioritizirao.

6. **Je li se klasifikacija ozbiljnosti neke ranjivosti ikad kroz vrijeme spustila prema dolje bez jasnog opravdanja?** To preslikava obrazac igranja definicijom na koji upozoravaju i tema 1.2 i tema 6.2; provjerite uzorak svojih nedavnih klasifikacija za taj specifičan rizik.

## Pogled po sektorima

**Startup.** Formalni procesi upravljanja ranjivostima često su nepotrebni vrlo rano, ali usvajanje osnovnog automatskog skeniranja ovisnosti i jednostavne, iskrene norme interne prijave od početka malo košta i sprječava da se sigurnosni dug nevidljivo nakuplja prije nego tim ima kapacitet da ga sustavno rješava.

**Malo poduzeće.** Većina modernih razvojnih platformi uključuje besplatno ili jeftino automatsko skeniranje ovisnosti na ranjivosti; uključite to rano i pratite vrijeme do otklanjanja za sve označeno kao kritično, čak i bez posvećene sigurnosne funkcije ili sofisticiranih alata.

**Veliko poduzeće.** Dosljedna, standardizirana ocjena ozbiljnosti i istinski nekažnjavajuća kultura otkrivanja obje su ključne i obje teže za održati na velikoj razini, gdje su nedosljednost kroz desetke timova i kulturni pomak prema traženju krivca nakon ozbiljnog incidenta stalni rizici. Uložite u posvećenu funkciju sigurnosnog upravljanja da održava dosljednost klasifikacije i aktivno štiti kulturu otkrivanja.

**Vlada.** Sigurnosne metrike ovdje se često izravno sijeku s nacionalnom sigurnošću, regulatornom usklađenošću i javnim povjerenjem, a ozbiljna, loše vođena ranjivost može imati posljedice daleko izvan tipičnog proboja privatnog sektora. Održavajte strogu, vanjski usidrenu klasifikaciju ozbiljnosti, aktivno štitite internu i vanjsku kulturu otkrivanja i tretirajte sigurnosni dug s transparentnošću i strogošću prioritizacije koju ova tema preporučuje, jer je nedokumentirana, tiho prihvaćena kritična ranjivost u javnoj infrastrukturi istinski ozbiljan rizik podložan reviziji.

## Primjeri

**Veliko poduzeće.** Sigurnosni tim jedne softverske tvrtke godinama je vodstvu izvještavao samo sirovi broj ranjivosti, broj koji je stagnirao, dajući lažan osjećaj stabilnosti. Revidirana analiza ponderirana ozbiljnošću, vrijeme do otklanjanja, otkrila je da je, iako je ukupni broj bio stagnantan, kritičnim ranjivostima trebalo u prosjeku preko devedeset dana za otklanjanje, daleko iznad bilo kojeg razumnog cilja, jer su se neuspješno natjecale s radom na značajkama u svakom ciklusu planiranja bez posvećenog, zaštićenog kapaciteta. Uspostava čvrstog cilja od 7 dana za otklanjanje kritičnih ranjivosti, potkrijepljena zaštićenim kapacitetom za otklanjanje sigurnosnog duga koji preslikava model dodjele tehničkog duga iz teme 4.5, spustila je prosječno vrijeme otklanjanja kritičnih na ispod pet dana unutar dva kvartala.

**Vlada.** Nacionalna agencija za infrastrukturu otkrila je, nakon vanjske sigurnosne revizije, da su interni inženjeri neformalno izbjegavali prijavljivati ranjivosti koje su otkrili u vlastitom kodu, bojeći se da će to loše odraziti na njihove ocjene učinka, jasna paralela obrascu podprijavljivanja incidenata potaknutog okrivljavanjem iz teme 6.2. Agencija je uvela izričitu, javno priopćenu politiku koja štiti interne prijavitelje ranjivosti od bilo kakve posljedice za učinak, izravno modeliranu prema praksi odgovora na incidente bez okrivljavanja, a interne prijave ranjivosti znatno su porasle unutar sljedeće godine, rezultat koji je vodstvo agencije ispravno protumačilo kao dokaz poboljšanog otkrivanja i iskrenog prijavljivanja, a ne dokaz padajuće kvalitete koda, izbjegavajući prirodan ali pogrešan zaključak da rastući broj mora značiti da su stvari postale gore.

## Poslovni argument: motivi, ROI i TCO

Povrat strogog, dobro klasificiranog, iskreno prijavljenog upravljanja ranjivostima je izbjegnut trošak proboja, koji za ozbiljan sigurnosni incident često višestruko premašuje trošak proaktivnog otklanjanja, uz izbjegnutu regulatornu, ugovornu i reputacijsku štetu. Primjer softverske tvrtke gore pokazuje specifičan mehanizam: sigurnosni dug godinama je tiho gubio natjecanje za prioritizaciju protiv rada na značajkama, upravo obrazac na koji tema 4.5 upozorava za tehnički dug općenito, dok ga zaštićen kapacitet otklanjanja nije izravno popravio.

Ukupni trošak vlasništva uključuje alate za automatsko skeniranje, zaštićeni kapacitet otklanjanja koji ova tema preporučuje dodijeliti i trajno kulturno ulaganje u nekažnjavajuću praksu otkrivanja. Taj je trošak skroman u usporedbi s troškom ozbiljne, uspješno iskorištene ranjivosti koju bi proaktivno, dobro prioritizirano otklanjanje uhvatilo i popravilo mnogo prije nego što bi se mogla iskoristiti.

## Anti-obrasci i zamke

- **Praćenje samo sirovog broja ranjivosti:** miješa trivijalne i kritične probleme i daje lažan osjećaj stabilnosti ili krize bez obzira na stvarni rizik.
- **Čisto interna, nestandardizirana klasifikacija ozbiljnosti:** sklona blagom odstupanju i nedosljednosti među timovima.
- **Kažnjavanje otkrivanja ranjivosti, internog ili vanjskog:** tjera stvaran rizik u podzemlje umjesto u upravljan proces otklanjanja.
- **Sigurnosni dug bez vidljivog, kvantificiranog zaostatka:** po zadanom gubi natjecanje za prioritizaciju protiv rada na značajkama.
- **Prioritizacija samo nominalnom ocjenom ozbiljnosti, ignoriranje konteksta izloženosti i iskoristivosti:** pogrešno usmjerava ograničen kapacitet otklanjanja.
- **Tumačenje rastućeg broja prijava ranjivosti kao dokaza padajuće kvalitete bez provjere je li se poboljšalo samo prijavljivanje:** specifična instanca zamke zbunjujućih varijabli iz teme 1.6.

## Model zrelosti

- **Razina 1, Pokretanje:** Ranjivosti se prate, ako uopće, kao sirovi broj bez ponderiranja ozbiljnošću, bez praćenja vremena otklanjanja i uz kažnjavajuću kulturu otkrivanja.
- **Razina 2, Razvoj:** Neka klasifikacija ozbiljnosti postoji, ali su standardi nedosljedni a vrijeme otklanjanja se ne prati prema izričitim ciljevima.
- **Razina 3, Standardizacija:** Standardizirana, vanjski usidrena ocjena ozbiljnosti i izričiti ciljevi vremena otklanjanja po ozbiljnosti primjenjuju se dosljedno, uz istinski nekažnjavajuću kulturu otkrivanja.
- **Razina 4, Upravljanje:** Sigurnosni dug prati se u vidljivom, kvantificiranom zaostatku sa zaštićenim kapacitetom otklanjanja; prioritizacija uzima u obzir kontekst izloženosti i iskoristivosti, a ne samo ozbiljnost.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifična, mjerljiva smanjenja vremena otklanjanja kritičnih i može dokazati održanu, pouzdanu kulturu otkrivanja koja proizvodi iskrene, sveobuhvatne podatke o ranjivostima.

## Ideje za raspravu

1. Koliko je naše trenutno prosječno vrijeme do otklanjanja kritičnih ranjivosti i ispunjava li izričit cilj?
2. Bi li se inženjer koji je uveo ranjivost osjećao sigurno prijaviti je sam?
3. Imamo li vidljiv, kvantificiran zaostatak poznatog sigurnosnog duga s prihvaćenim rizikom?
4. Uzima li naša prioritizacija otklanjanja u obzir stvarnu izloženost ili samo nominalnu ozbiljnost?
5. Je li se klasifikacija ozbiljnosti ikad spustila prema dolje kroz vrijeme bez jasnog opravdanja?

## Ključni zaključci

- Pratite **vrijeme do otklanjanja po ozbiljnosti**, a ne sirovi broj ranjivosti, kao primarnu metriku sigurnosnog zdravlja.
- Koristite **standardiziranu vanjsku ocjenu ozbiljnosti** (poput CVSS-a) kao dosljednu osnovu, otpornu na rizik blagog odstupanja koji čista interna prosudba poziva.
- Izgradite istinski **nekažnjavajuću kulturu otkrivanja**; kažnjavanje prijavljivanja tjera stvaran rizik u podzemlje.
- Tretirajte **sigurnosni dug kao kategoriju tehničkog duga** (tema 4.5), koji se pošteno natječe za zaštićeni kapacitet otklanjanja.
- Ponderirajte prioritizaciju **stvarnom izloženošću i iskoristivošću**, a ne samo ocjenom ozbiljnosti.

## Reference i dodatna literatura

- Specifikacija Common Vulnerability Scoring System (CVSS) organizacije FIRST.org: standardizirani okvir ocjenjivanja ozbiljnosti na koji se poziva cijela ova tema.
- Resursi OWASP Foundation o upravljanju ranjivostima i praksi sigurnog životnog ciklusa razvoja softvera.
- *Site Reliability Engineering: How Google Runs Production Systems*, urednici Betsy Beyer, Chris Jones, Jennifer Petoff i Niall Richard Murphy (načela kulture bez okrivljavanja koja ova tema primjenjuje na otkrivanje sigurnosnih problema).
- NIST Special Publication 800-40, *Guide to Enterprise Patch Management Planning*: mjerodavne smjernice o praksi otklanjanja ranjivosti.
