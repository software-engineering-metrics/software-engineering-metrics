# 8.2 Pejzaž alata: izgraditi ili kupiti

## Pregled i motivacija

Svaka organizacija koja provodi smjernice ove knjige na kraju se suočava s praktičnom infrastrukturnom odlukom: izgraditi alate za metrike interno, kupiti komercijalnu platformu za inženjersku analitiku ili, najčešće u praksi, neku kombinaciju oba. Ova tema tretira tu odluku s istom strogošću koju tema 5.5 primjenjuje na svako drugo inženjersko ulaganje: iskrena analiza troškova i koristi specifična za opseg vaše organizacije, postojeće izvore podataka i specifične metrike iz ove knjige koje zaista namjeravate pratiti, a ne zadan odgovor koji vrijedi jednako bez obzira na kontekst.

Tržište komercijalnih alata za inženjersku analitiku znatno je sazrelo, a mnoge platforme sada nude solidnu, uglavnom automatiziranu instrumentaciju za DORA metrike (2. dio), podatke o pull requestovima i pregledima (tema 2.9) i, sve više, infrastrukturu anketa o iskustvu programera (tema 3.7). Ta zrelost pomaknula je račun mnogih organizacija prema kupnji barem temeljnog sloja, ali nije uklonila istinske prednosti opcije izgradnje za specifične, prilagođene potrebe, posebno oko telemetrije ishoda za koju tema 7.4 tvrdi da je sada nužno središte programa metrika, što je često najmanje standardizirana, najviše organizacijski specifična kategorija mjerenja koju ova knjiga pokriva.

Za velike timove ova odluka ima stvarne, trajne posljedice za proračun i inženjerski kapacitet. Poduzeća često trebaju integrirati alate za metrike kroz istinski heterogen pejzaž naslijeđenih i modernih sustava, što znatno oblikuje račun izgraditi-ili-kupiti; vladine organizacije često se suočavaju s nabavnim ograničenjima i zahtjevima suvereniteta podataka ili sigurnosti koji materijalno utječu na to koje su komercijalne opcije uopće izvedive, ponekad naginjući odluku prema izgradnji ili prema specifičnim, provjerenim dobavljačima bez obzira na to što bi sama čista analiza troškova i koristi sugerirala.

## Ključna načela

- **Ovo je rijetko odluka sve-ili-ništa.** Većina zrelih programa metrika kombinira kupljene alate za dobro standardizirane metrike s izgrađenim alatima za organizacijski specifičnu telemetriju ishoda.
- **Kupujte za dobro standardizirane, široko potrebne metrike; gradite za istinski organizacijski specifične.** DORA metrike i analitika pull requestova su teritorij robe široke potrošnje; vaša specifična korelacija poslovnih ishoda (tema 5.3) obično nije.
- **Vlasništvo i prenosivost podataka važni su jednako kao usporedba značajki.** Alat koji zaključava vaše podatke o metrikama trajan je rizik, a ne samo neugodnost.
- **Trošak integracije često se podcjenjuje** u analizi izgraditi-ili-kupiti, za obje opcije.
- **Ograničenja nabave, sigurnosti i suvereniteta podataka mogu nadjačati čisti račun troškova i koristi**, posebno za vladine organizacije.

## Preporuke

### Kupujte za sloj robe široke potrošnje: DORA, pregled i infrastruktura anketa

Za obitelji metrika sa zrelim, široko dostupnim komercijalnim alatima, instrumentaciju DORA metrika (2. dio), analitiku pull requestova i pregleda koda (tema 2.9) i platforme za ankete o iskustvu programera (tema 3.7), kupnja je obično bolji ekonomski izbor za većinu organizacija ispod određenog opsega, jer izgradnja ekvivalentne infrastrukture udvostručuje inženjerski trud u koji su mnogi dobavljači već snažno uložili, uz ograničenu istinsku diferencijaciju dostupnu izgradnjom vlastite verzije.

### Gradite za istinski organizacijski specifičnu telemetriju ishoda

Za metrike ishoda za koje tema 7.4 tvrdi da bi trebale biti težište vašeg programa metrika, korelaciju poslovnih ishoda (tema 5.3), usvajanje značajki vezano za vaš specifičan proizvod (tema 5.2), jediničnu ekonomiju vezanu za vašu specifičnu strukturu troškova (tema 5.4), komercijalni alati daleko su manje standardizirani i često ne mogu uhvatiti specifičnu poslovnu logiku i model podataka vaše organizacije bez opsežne, skupe prilagodbe koja može završiti skuplje od izgradnje ekvivalentne sposobnosti interno uz punu kontrolu nad rezultatom.

### Procijenite vlasništvo i prenosivost podataka prije obvezivanja dobavljaču

Prije potpisivanja komercijalnog ugovora potvrdite da možete izvesti svoje cjelovite povijesne podatke o metrikama u upotrebljivom, standardnom formatu i razumjeti što se događa s tim podacima i njihovom poviješću ako promijenite dobavljača ili prekinete uslugu. Odnos s dobavljačem iz kojeg je teško izaći zbog [zaključavanja](https://en.wikipedia.org/wiki/Vendor_lock-in) podataka trajan je organizacijski rizik, a ne samo neugodnost, i ta procjena zaslužuje istu ozbiljnost kao svaka druga značajna, višegodišnja infrastrukturna obveza.

### Realistično planirajte trošak integracije na obje strane odluke

Bilo da gradite ili kupujete, trošak integracije, povezivanje alata sa stvarnim sustavom kontrole verzija, CI/CD-om, praćenjem incidenata i poslovnim sustavima, često se podcjenjuje u početnom planiranju za oba puta. Izričito planirajte taj trud integracije kao zasebnu, značajnu stavku u svojoj analizi izgraditi-ili-kupiti, umjesto pretpostavke da će komercijalni alat raditi odmah uz minimalno postavljanje ili da je trošak integracije domaćeg rješenja mali dodatak njegovu trošku razvoja.

### Izričito i rano uračunajte ograničenja nabave, sigurnosti i suvereniteta

Za vladine i regulirane organizacije poduzeća, zahtjevi suvereniteta podataka, potrebe sigurnosne certifikacije i procesi nabave mogu materijalno suziti ili ukloniti određene komercijalne opcije bez obzira na njihovu kvalitetu značajki, ponekad naginjući odluku prema izgradnji ili prema manjem skupu specifično provjerenih dobavljača. Identificirajte ta ograničenja izričito i rano u procesu procjene, umjesto otkrivanja tek nakon što je znatan trud procjene već uložen u opciju koja se pokaže neizvedivom iz razloga nepovezanih s njezinom stvarnom sposobnošću.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Kupnja komercijalnih alata | Brzo postavljanje, zreo skup značajki, održava ga dobavljač | Manje prilagodljivo za organizacijski specifične metrike ishoda; potencijalno zaključavanje |
| Izgradnja internih alata | Potpuno prilagođeno, puno vlasništvo i kontrola nad podacima | Značajno, trajno inženjersko ulaganje; udvostručuje trud za metrike robe široke potrošnje |
| Hibrid: kupiti sloj robe široke potrošnje, izgraditi sloj ishoda | Balansira troškovnu učinkovitost s istinskom prilagodbom tamo gdje je najvažnija | Traži rad na integraciji da se kupljene i izgrađene komponente koherentno povežu |
| Kupiti sve, uključujući telemetriju ishoda, kroz opsežnu prilagodbu dobavljača | Jedan odnos s dobavljačem, potencijalno jednostavnija nabava | Može postati jednako skupo kao izgradnja, uz manju konačnu kontrolu nad rezultatom |

Središnja napetost je **potreba za prilagodbom naspram troška razvoja**. Metrike koje najviše koriste od prilagodbe, telemetrija ishoda vezana specifično za vaše poslovanje, ujedno su najskuplje za dobru izgradnju; metrike koje su najjeftinije za kupiti, DORA i analitika pregleda, ujedno su one gdje je istinska prilagodba najmanje važna. Riješite napetost izravnim usklađivanjem odluke s tim obrascem: kupujte gdje vam standardizacija dobro služi, gradite gdje vaš specifičan kontekst to istinski traži i realistično planirajte trošak integracije na obje strane te podjele.

## Pitanja za raspravu s timom

1. **Bismo li za svaku obitelj metrika koju ova knjiga pokriva istinski imali koristi od prilagodbe ili bi nam standardiziran komercijalni alat služio jednako dobro?** Prođite 2. do 6. dio izričito i razvrstajte svaku obitelj metrika u stupac kupnje ili izgradnje na temelju tog specifičnog testa.

2. **Jesmo li procijenili mogućnosti izvoza podataka i prenosivosti našeg trenutnog ili budućeg dobavljača ili pretpostavljamo da bismo lako mogli otići ako zatreba?** Provjerite to izravno umjesto pretpostavke; zaključavanje podataka često se otkrije tek kad organizacija zaista pokuša promijeniti dobavljača.

3. **Je li naša izvorna analiza izgraditi-ili-kupiti realistično uračunala trošak integracije ili se prvenstveno usmjerila na naknade za licence naspram sati razvoja?** Ponovno razmotrite nedavnu odluku o alatima i provjerite je li trošak integracije istinski procijenjen ili znatno podcijenjen.

4. **Suočavamo li se s ograničenjima nabave, sigurnosti ili suvereniteta podataka koja bi uklonila određene komercijalne opcije bez obzira na kvalitetu njihovih značajki?** Identificirajte ta ograničenja izričito prije, a ne nakon, ulaganja znatnog truda procjene u opcije koje se mogu pokazati neizvedivima.

5. **Je li naš trenutni pejzaž alata namjeran hibrid, usklađujući izgradnju i kupnju tamo gdje svako ima smisla, ili se nakupio kroz ad hoc, pojedinačno razumne odluke kroz vrijeme?** Budite iskreni o tome koji obrazac zaista opisuje vašu trenutnu situaciju.

6. **Koliko bi nas koštalo, u trudu i riziku, promijeniti dobavljača naših trenutnih alata za metrike danas ako bismo morali?** Ovo konkretno pitanje testira vašu stvarnu trenutnu izloženost riziku zaključavanja podataka, izvan onoga što uvjeti ugovora dobavljača nominalno obećavaju.

## Pogled po sektorima

**Startup.** Kupujte alate robe široke potrošnje po zadanom na ovoj razini; izgradnja prilagođene infrastrukture metrika rijetko je dobro korištenje oskudnog ranog inženjerskog kapaciteta kad postoje zrele, jeftine komercijalne opcije za DORA i metrike pregleda specifično. Rezervirajte svaki trud izgradnje za pojedinačnu metriku ishoda (tema 5.3) koja najizravnije odražava temeljnu vrijednost vašeg proizvoda.

**Malo poduzeće.** Većina komercijalnih opcija alata razumno se smanjuje na manji opseg i cjenovno je pristupačna manjim organizacijama; kupnja sloja robe široke potrošnje gotovo je uvijek pravi izbor, a izgradnja bilo čega prilagođenog rijetko je opravdana dok vaša organizacija znatno ne naraste i razvije istinski specifične potrebe.

**Veliko poduzeće.** Hibridni pristup koji ova tema preporučuje ovdje opravdava svoju složenost: kupite sloj robe široke potrošnje u velikom opsegu (često uz znatnu pregovaračku polugu za povoljne uvjete) i namjerno uložite u izgradnju organizacijski specifičnog sloja telemetrije ishoda, jer složenost vaše poslovne logike i modela podataka na ovoj razini obično premašuje ono što generički komercijalni alati mogu prihvatiti bez opsežne, skupe prilagodbe.

**Vlada.** Procesi nabave, zahtjevi sigurnosne certifikacije i ograničenja suvereniteta podataka često dominiraju ovom odlukom više nego što bi čista usporedba značajki ili troškova sugerirala. Rano uključite dionike nabave i sigurnosti u proces procjene i budite spremni da opcija izgradnje bude istinski privlačnija ovdje nego u usporedivom kontekstu privatnog sektora, specifično zbog tih ograničenja, a ne zato što je izgradnja inherentno bolja.

## Primjeri

**Veliko poduzeće.** Softverska tvrtka isprva je pokušala izgraditi potpuno prilagođenu platformu metrika koja pokriva svaku obitelj metrika od 2. do 6. dijela, višegodišnji napor koji je potrošio znatan inženjerski kapacitet a ipak je zaostajao za zrelim komercijalnim ponudama specifično za standardizirane DORA metrike i metrike pregleda. Revidirana strategija usvojila je komercijalnu platformu za te metrike robe široke potrošnje, oslobađajući interni tim platforme da se usmjeri isključivo na izgradnju telemetrije korelacije poslovnih ishoda i jedinične ekonomije (teme 5.3, 5.4) istinski specifične za poslovni model tvrtke, koju nijedan komercijalni alat ne bi mogao pružiti odmah. Taj hibridni pristup isporučio je potpuniji, istinski korisniji program metrika unutar jedne godine od onog što je strategija potpune izgradnje postigla nakon dvije.

**Vlada.** Početna procjena komercijalnih platformi za inženjersku analitiku jedne savezne agencije pokazala je da nijedan od dostupnih dobavljača ne može zadovoljiti zahtjeve agencije za suverenitetom podataka, koji su nalagali da svi inženjerski podaci o metrikama ostanu unutar specifičnih, certificiranih vladinih podatkovnih centara. Umjesto potpunog napuštanja opcije kupnje, agencija je identificirala manji podskup dobavljača koji nude vladino certificirane opcije suverenog oblaka, uz skroman dodatak cijeni u odnosu na standardnu komercijalnu cijenu, i uspješno uvela hibridni program: kupljene alate za sloj robe široke potrošnje unutar potrebne granice suvereniteta i izgrađene interne alate za specifične potrebe telemetrije ishoda za građane agencije, koje nijedan dostupan komercijalni dobavljač nije rješavao bez obzira na pitanja suvereniteta.

## Poslovni argument: motivi, ROI i TCO

Povrat namjerne, hibridne strategije izgraditi-ili-kupiti je izbjegavanje oba načina otkaza koja primjeri ove teme ilustriraju: uzaludno, višegodišnje inženjersko ulaganje u izgradnju sposobnosti robe široke potrošnje koja već postoji jeftino na tržištu i frustracija i konačan trošak prilagodbe prisiljavanja istinski organizacijski specifične potrebe u neprikladan komercijalni alat. Gornji primjer poduzeća to konkretno pokazuje: hibridni pristup isporučio je više istinske vrijednosti u jednoj godini nego strategija potpune izgradnje u dvije.

Ukupni trošak vlasništva za oba puta uključuje trošak integracije, često podcijenjen, a za kupljene alate specifično i trajni trošak rizika mogućeg zaključavanja dobavljača osim ako je prenosivost podataka unaprijed potvrđena i ugovorno zaštićena. Realistično planiranje oboje, umjesto usmjeravanja uskog samo na naknade za licence ili sate razvoja, proizvodi daleko točniju sliku ukupnog troška za obje opcije.

## Anti-obrasci i zamke

- **Izgradnja prilagođenih alata za dobro standardizirane metrike robe široke potrošnje:** udvostručuje inženjerski trud u koji su mnogi dobavljači već snažno uložili.
- **Kupnja komercijalnih alata za istinski organizacijski specifičnu telemetriju ishoda bez prethodne provjere uklapanja:** riskira skupu, neprikladnu prilagodbu ili nezadovoljenu potrebu.
- **Bez procjene izvoza podataka i prenosivosti prije obvezivanja dobavljaču:** riskira trajno, skupo zaključavanje otkriveno tek pri pokušaju odlaska.
- **Podcjenjivanje troška integracije na bilo kojoj strani odluke:** proizvodi netočnu usporedbu ukupnog troška i nerealne rokove.
- **Ignoriranje ograničenja nabave, sigurnosti ili suvereniteta do kasno u procesu procjene:** troši trud procjene na opcije koje se pokažu neizvedivima iz razloga nepovezanih sa sposobnošću.
- **Tretiranje ovoga kao jedinstvene odluke sve-ili-ništa:** propušta hibridni pristup koji najbolje odgovara stvarnim, mješovitim potrebama većine organizacija.

## Model zrelosti

- **Razina 1, Pokretanje:** Odluke o alatima donose se ad hoc, bez namjerne analize izgraditi-ili-kupiti ili razmatranja prenosivosti podataka.
- **Razina 2, Razvoj:** Neka analiza se provodi, ali se trošak integracije rutinski podcjenjuje a hibridni pristup se namjerno ne razmatra.
- **Razina 3, Standardizacija:** Namjerna, hibridna strategija izgraditi-ili-kupiti dosljedno usklađuje metrike robe široke potrošnje s kupljenim alatima a organizacijski specifičnu telemetriju ishoda s izgrađenim alatima.
- **Razina 4, Upravljanje:** Prenosivost podataka potvrđena je i ugovorno zaštićena za sve kupljene alate, a ograničenja nabave, sigurnosti i suvereniteta uračunata su izričito i rano.
- **Razina 5, Orkestracija:** Pejzaž alata organizacije odražava zrelu, namjernu hibridnu strategiju, redovito pregledavanu kako se komercijalne ponude i organizacijske potrebe razvijaju, uz dokazanu vrijednost i iz kupljenih i iz izgrađenih komponenti.

## Ideje za raspravu

1. Koje bi naše trenutne metrike najviše profitirale od prilagodbe koju trenutno ne dobivamo?
2. Jesmo li potvrdili da bismo mogli izvesti svoje cjelovite povijesne podatke o metrikama ako bismo morali promijeniti dobavljača?
3. Je li naša zadnja odluka o alatima realistično uračunala trošak integracije?
4. Koje ograničenje nabave, sigurnosti ili suvereniteta možda podcjenjujemo?
5. Kako bi izgledala namjerna hibridna strategija za naš specifičan skup metrika?

## Ključni zaključci

- Ovo je rijetko sve-ili-ništa; većina zrelih programa **kombinira kupljene alate za metrike robe široke potrošnje s izgrađenim alatima za organizacijski specifičnu telemetriju ishoda**.
- **Kupujte za standardizirane metrike** (DORA, analitika pregleda, infrastruktura anketa); **gradite za istinski organizacijski specifično** mjerenje ishoda.
- Procijenite **vlasništvo i prenosivost podataka** prije obvezivanja dobavljaču; zaključavanje je trajan rizik, a ne samo neugodnost.
- **Realistično planirajte trošak integracije** na obje strane odluke; često se podcjenjuje.
- **Ograničenja nabave, sigurnosti i suvereniteta** mogu nadjačati čisti račun troškova i koristi, posebno za vladine organizacije.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (obitelji metrika na koje se primjenjuje analiza izgraditi-ili-kupiti ove teme).
- *Cloud FinOps*, autori J.R. Storment i Mike Fuller (načela analize troškova primjenjiva na odluke o ulaganju u alate).
- Okvir FinOps Foundation, FinOps Framework, [finops.org](https://www.finops.org/) (praktične smjernice za procjenu i upravljanje troškovima alata u oblaku i SaaS-a).
- Dokumentacija američkog programa Federal Risk and Authorization Management Program (FedRAMP): mjerodavne smjernice o sigurnosnim zahtjevima i zahtjevima suvereniteta za vladine alate u oblaku.
