# 3.1 Okvir SPACE

## Pregled i motivacija

[Okvir SPACE](https://queue.acm.org/detail.cfm?id=3454124), objavljen 2021. od istraživača Nicole Forsgren, Margaret-Anne Storey, Chandre Maddile, Thomasa Zimmermanna, Briana Houcka i Jenne Butler, izgrađen je da odgovori na specifičan problem: metrike [produktivnosti programera](https://en.wikipedia.org/wiki/Productivity) u jednom broju, retci koda, broj commitova, story pointovi, trivijalno se igraju i rutinski zavaravaju. SPACE umjesto toga predlaže mjerenje kroz pet dimenzija: **zadovoljstvo i dobrobit** (Satisfaction and well-being), **učinak** (Performance), **aktivnost** (Activity), **komunikacija i suradnja** (Communication and collaboration) te **učinkovitost i tok** (Efficiency and flow). Nijedno slovo nije zamišljeno da stoji samo; stvaran doprinos okvira je disciplina držanja svih pet na vidiku zajedno, tako da tim ne može izgledati produktivno na jednoj osi dok tiho šteti drugoj.

To je važno jer produktivnost programera nije jedna stvar. Tim može biti vrlo aktivan (mnogo commitova, mnogo pull requestova) dok loše djeluje (posao ne pomiče ishode koji su važni). Tim može kratkoročno dobro djelovati dok zadovoljstvo propada, vodeći pokazatelj fluktuacije i sloma kvalitete koji se pokaže mjesecima kasnije. Uvid okvira SPACE, izravno nadovezan na teme 1.2 i 1.3 ove knjige, jest da će se svaka od ovih dimenzija, ganjana kao samostalni cilj, igrati nauštrb ostalih, a okvir postoji upravo da taj kompromis učini vidljivim prije nego napravi stvarnu štetu.

Za velike timove SPACE daje vodstvu zajednički rječnik za razgovor koji inače zadano skreće prema dimenziji koju je najlakše izmjeriti, gotovo uvijek aktivnosti. Poduzeća koja uspoređuju produktivnost kroz mnoge timove trebaju okvir koji se odupire privlačnosti brojanja commitova; vladine organizacije suočene s pritiskom zapošljavanja i zadržavanja na konkurentnom tržištu rada trebaju podatke o zadovoljstvu i dobrobiti jednako ozbiljno kao podatke o isporuci, jer gubitak iskusnog inženjera zbog izgaranja košta daleko više nego što je ikad ušteđeno izlazom bilo kojeg pojedinog sprinta.

## Ključna načela

- **Nijedna dimenzija SPACE-a nije pouzdana izolirano.** Vrijednost okvira dolazi upravo iz mjerenja nekoliko zajedno.
- **Barem jedna metrika iz barem tri dimenzije, miješajući subjektivne i objektivne izvore, minimum je za uravnoteženu sliku.** Skup metrika izvučen u cijelosti iz jedne dimenzije ili jedne vrste podataka zapravo ne koristi SPACE.
- **Aktivnost je dimenzija najsklonija zlouporabi kao samostalna zamjena.** Najlakše se mjeri a sama najmanje predstavlja stvarnu vrijednost.
- **Mjerenje na razini tima i na razini pojedinca traži različito postupanje.** SPACE je dizajniran primarno za uvid na razini tima i sustava, a ne za pojedinačne ocjene.
- **Pet dimenzija je u interakciji.** Promjena koja poboljšava jednu može pogoršati drugu, a okvir postoji da uhvati taj kompromis.

## Preporuke

### Izgradite skup metrika iz barem tri dimenzije prije nego mu povjerujete

Ne usvajajte SPACE biranjem jedne omiljene dimenzije, obično aktivnosti ili učinka, i proglašavanjem gotovim. Namjerno odaberite barem jednu metriku iz barem tri od pet dimenzija, miješajući objektivnu instrumentaciju (tema 1.5) sa subjektivnim podacima ankete (tema 3.7), prije iznošenja bilo kakvog zaključka o produktivnosti tima. Taj minimalni sastav sprječava da se SPACE sruši natrag u problem jedne zamjene koji je dizajniran riješiti.

### Tretirajte metrike aktivnosti kao kontekst, nikad kao naslov

Brojevi commitova, retci koda i brojevi pull requestova legitimni su podaci dimenzije aktivnosti SPACE-a, ali nikad ne bi smjeli biti primarna ili jedina metrika predstavljena o produktivnosti tima. Koristite podatke o aktivnosti da pružite kontekst ostalim dimenzijama, na primjer primjećujući da je pad aktivnosti koincidirao s porastom zadovoljstva jer je tim konačno imao prostora otplatiti tehnički dug, a ne kao neovisnu presudu. Tema 3.4 detaljno pokriva specifične rizike ove dimenzije.

### Primjenjujte SPACE na razini tima i sustava, a ne pojedinca

Izvorno istraživanje SPACE-a i njegovo kasnije usvajanje u industriji tretiraju okvir kao leću za razumijevanje produktivnosti tima i organizacije, a ne kao pojedinačnu karticu učinka. Primjena dimenzija SPACE-a za rangiranje pojedinaca, posebno dimenzije aktivnosti, ponovno stvara upravo rizik igranja protiv kojeg upozorava tema 1.2 i pogrešno primjenjuje okvir koji nikad nije validiran za tu uporabu.

### Pazite na kompromise među dimenzijama, a ne samo na kretanje unutar jedne

Prava dijagnostička moć okvira dolazi iz promatranja kako se dimenzije kreću jedna u odnosu na drugu. Rastuća metrika učinka uz padajuće zadovoljstvo upozorenje je vrijedno trenutnog istraživanja, potencijalno ukazujući na neodrživ tempo. Rastuća metrika aktivnosti uz ravan ili padajući učinak sugerira zauzetost bez smisla, a ne istinski napredak. Pregledajte svih pet dimenzija zajedno u fiksnom ritmu posebno da uhvatite te međudimenzijske obrasce, a ne samo da provjerite svaki broj izolirano.

### Miješajte ritmove odgovarajuće kroz dimenzije

Neke dimenzije SPACE-a mijenjaju se sporo i najbolje se mjere periodično (zadovoljstvo, tipično kroz tromjesečne cikluse anketa); druge se mijenjaju brzo i koriste od češćeg, automatiziranog praćenja (aktivnost, učinkovitost i tok, obje uglavnom instrumentabilne iz postojećih sustava). Uskladite ritam mjerenja s prirodnom brzinom promjene svake dimenzije umjesto forsiranja svake metrike na isti raspored izvještavanja.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Skup metrika jedne dimenzije (obično aktivnost) | Jednostavno, jeftino, poznato | Lako se igra, propušta ljudski trošak neodrživih praksi |
| Puno usvajanje SPACE-a s pet dimenzija | Uravnoteženo, odupire se igranju jedne osi, hvata kompromise | Traži više instrumentacije i ulaganja u ankete |
| Primjena SPACE-a na razini tima | Odgovara validiranoj uporabi okvira, štiti pojedince od zlouporabe | Ne može odgovoriti na pitanja na razini pojedinca koja vodstvo ponekad želi |
| Primjena SPACE-a na razini pojedinca | Izgleda izravnije djelotvorno nekim menadžerima | Pogrešno primjenjuje okvir; snažan rizik igranja i morala |

Središnja napetost je **potpunost mjerenja naspram troška i složenosti**. Puna, uravnotežena implementacija SPACE-a traži više instrumentacije, više truda u dizajnu anketa i više discipline za zajednički pregled svih pet dimenzija nego jednostavna nadzorna ploča aktivnosti. Riješite napetost započinjanjem istinski minimalnim ali uravnoteženim skupom, barem jednom metrikom iz barem tri dimenzije, umjesto potpunog preskakanja discipline okvira ili pokušaja neodoljive, potpuno instrumentirane verzije svih pet dimenzija prvog dana.

## Pitanja za raspravu s timom

1. **Crpi li naš trenutni skup metrika produktivnosti iz barem tri dimenzije SPACE-a ili njime dominiraju samo podaci o aktivnosti?** Izričito revidirajte svoju nadzornu ploču prema pet dimenzija; većina organizacija, iskreno procijenjena, daleko je više opterećena aktivnošću nego što shvaća.

2. **Jesmo li ikad vidjeli kako se jedna dimenzija SPACE-a poboljšava dok se druga tiho pogoršava i jesmo li to tada primijetili?** Upravo taj međudimenzijski kompromis okvir je dizajniran uhvatiti. Pogledajte unatrag zadnju godinu za razdoblje u kojem su se metrike isporuke poboljšale i pitajte što su podaci o zadovoljstvu ili dobrobiti pokazivali u istom prozoru.

3. **Koriste li se podaci SPACE-a ikad, čak i neformalno, za ocjenjivanje ili uspoređivanje pojedinaca umjesto timova?** To pogrešno primjenjuje okvir i poziva igranje. Budite iskreni o tome kako se te metrike zapravo raspravljaju u praksi, a ne samo kako politika kaže da se trebaju koristiti.

4. **Kako bismo primijetili da je tim poboljšao svoje metrike učinka po cijenu neodrživog tempa?** Bez podataka o zadovoljstvu i dobrobiti pregledavanih uz podatke o učinku, ovaj je kompromis nevidljiv dok se ne pojavi kao fluktuacija ili slom kvalitete mjesecima kasnije.

5. **Koji je naš ritam mjerenja za svaku od pet dimenzija i odgovara li tome koliko brzo se svaka dimenzija zaista mijenja?** Tromjesečna anketa zadovoljstva uparena s podacima o aktivnosti u stvarnom vremenu razuman je nesklad ritma; isti ritam primijenjen na svih pet bez razmišljanja nije.

6. **Kad bi novi inženjerski menadžer sutra došao i gledao samo našu nadzornu ploču, bi li dobio uravnoteženu sliku produktivnosti tima ili iskrivljenu?** To je praktičan test je li vaš skup metrika zaista postigao ravnotežu SPACE-a ili samo upućuje na okvir dok u praksi ostaje dominiran aktivnošću.

## Pogled po sektorima

**Startup.** Puna implementacija s pet dimenzija obično je pretjerana za šačicu inženjera koji razgovaraju svaki dan i mogu izravno osjetiti zdravlje zadovoljstva i suradnje. Jedna navika vrijedna ranog usvajanja je opiranje privlačnosti metrika samo za aktivnost kad tim počne rasti preko veličine gdje neformalna svijest pokriva sve.

**Malo poduzeće.** Bez posvećene funkcije analitike ljudi, držite jednostavno: uparite sve podatke o isporuci koje već imate (tema 2.10) s kratkom, neformalnom, redovitom provjerom zadovoljstva, čak i jednostavnom anketom pulsa s jednim pitanjem. To minimalno uparivanje već hvata središnju disciplinu okvira daleko bolje od nadzorne ploče samo za aktivnost.

**Veliko poduzeće.** Ovdje puni okvir zarađuje svoju složenost. Standardizirajte uravnoteženi skup metrika SPACE-a kroz timove da vodstvo može pošteno uspoređivati produktivnost umjesto da zadano preferira tim s najimpresivnijim grafikonom commitova, i uložite u infrastrukturu anketa koju pokriva tema 3.7 da podaci o zadovoljstvu i suradnji budu jednako pouzdani kao objektivna instrumentacija.

**Vlada.** Pritisak zapošljavanja i zadržavanja, posebno gdje plaće u javnom sektoru ne mogu uvijek konkurirati ponudama privatnog sektora, čini podatke o zadovoljstvu i dobrobiti istinski strateškom brigom, a ne mekim dodatkom. Tretirajte SPACE jednako ozbiljno kao metrike isporuke u planiranju radne snage i opravdanju proračuna, jer se trošak gubitka iskusnog inženjera zbog izgaranja mjeri mjesecima institucionalnog znanja koje zamjena ne može odmah pružiti.

## Primjeri

**Veliko poduzeće.** Vodstvo inženjerstva jedne softverske tvrtke godinama je pratilo broj commitova i dovršene story pointove kao primarni signal produktivnosti. Nakon usvajanja potpunijeg skupa metrika SPACE-a, uključujući tromjesečnu anketu zadovoljstva i analizu mreže suradnje (tema 3.5), vodstvo je otkrilo da tim s najvišim brojevima aktivnosti ima i najniže ocjene zadovoljstva i najvišu stopu dobrovoljne fluktuacije u sljedećoj godini. Sami brojevi aktivnosti bili su aktivno zavaravajući; potpunija slika dovela je do namjernog smanjenja istodobnog opterećenja tog tima (načelo WIP-a iz teme 2.5 primijenjeno na ljudskoj razini) i mjerljivog oporavka i zadovoljstva i, na kraju, održivog učinka.

**Vlada.** Nacionalna agencija za digitalne usluge, u natjecanju za inženjerske talente protiv plaća privatnog sektora koje nije mogla dosegnuti, usvojila je uravnoteženi skup metrika SPACE-a specifično da argumentira nenovčana ulaganja u zadržavanje: bolji alati, zaštićeno vrijeme fokusa i smanjeno trenje procesa. Podaci ankete zadovoljstva u kombinaciji s metrikama učinkovitosti i toka (tema 3.6) pokazali su da je učestalost prekida, a ne naknada, najjači prediktor namjere odlaska u podacima izlaznih razgovora. Naknadno ulaganje agencije u politiku zaštićenog vremena fokusa, opravdano izravno ovim podacima SPACE-a, korelirano je s mjerljivim poboljšanjem zadržavanja tijekom sljedećih osamnaest mjeseci.

## Poslovni argument: motivi, ROI i TCO

Povrat punog usvajanja SPACE-a je izbjegnuta fluktuacija i izbjegnut slom kvalitete uzrokovan izgaranjem, a oboje je daleko skuplje od troška instrumentacije okvira. Skup metrika samo za aktivnost može izgledati izvrsno godinu ili dvije sve dok ljudski trošak ne sustigne odjednom, kad trošak zamjene izgubljene stručnosti i obnove zdravlja tima nadmašuje svaki dobitak produktivnosti koji je uski skup metrika ikad naizgled pokazivao.

Ukupni trošak vlasništva uključuje infrastrukturu anketa (tema 3.7) i disciplinu zajedničkog pregleda svih pet dimenzija umjesto zadanog odabira najlakše. Taj trošak istinski vrijedi platiti: gornji primjer poduzeća pokazuje stvaran obrazac koji se može otkriti, visoka aktivnost koja maskira visok rizik fluktuacije, koji uži skup metrika nikad ne bi izvukao dok šteta već nije nastala.

## Anti-obrasci i zamke

- **Usvajanje SPACE-a samo po imenu dok u praksi ostaje dominiran aktivnošću:** najčešći način neuspjeha, a poništava svrhu okvira.
- **Primjena dimenzija SPACE-a na pojedinačne kartice učinka:** pogrešno primjenjuje okvir validiran za uvid na razini tima i sustava.
- **Pregledavanje dimenzija izolirano umjesto praćenja međudimenzijskih kompromisa:** propušta obrazac koji je SPACE specifično dizajniran uhvatiti.
- **Forsiranje svake dimenzije na isti ritam mjerenja:** troši trud na dimenzije koje se sporo mijenjaju a premalo mjeri one koje se brzo mijenjaju.
- **Tretiranje jedne ocjene ankete zadovoljstva kao dovoljne bez objektivnih podataka:** gubi ravnotežu subjektivnih i objektivnih izvora koju okvir traži.
- **Ignoriranje pogoršavajućeg trenda u jednoj dimenziji jer druga izgleda dobro:** upravo neuspjeh koji međudimenzijska disciplina okvira postoji spriječiti.

## Model zrelosti

- **Razina 1, Pokretanje:** Produktivnost se mjeri samo metrikama aktivnosti, bez prikupljenih podataka o zadovoljstvu, suradnji ili učinkovitosti.
- **Razina 2, Razvoj:** Neke dodatne dimenzije mjere se neformalno, ali nema dosljednog međudimenzijskog pregleda ni standarda minimalnog sastava.
- **Razina 3, Standardizacija:** Uravnoteženi skup metrika iz barem tri dimenzije SPACE-a primjenjuje se dosljedno na razini tima u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Svih pet dimenzija pregledava se zajedno u redovitom ritmu, međudimenzijski kompromisi aktivno se istražuju, a okvir informira stvarne odluke o osoblju i procesu.
- **Razina 5, Orkestracija:** Podaci SPACE-a izravno oblikuju planiranje radne snage i ulaganje u zadržavanje, a organizacija može pokazati specifične intervencije, informirane međudimenzijskim obrascima, koje su mjerljivo poboljšale i isporuku i dobrobit programera zajedno.

## Ideje za raspravu

1. Koja je dimenzija SPACE-a najslabije mjerena u našem trenutnom skupu metrika?
2. Jesmo li ikad vidjeli kako aktivnost tima raste dok zadovoljstvo tiho pada?
3. Kako bismo danas uhvatili tim koji mijenja dugoročnu održivost za kratkoročni izlaz?
4. Koriste li se podaci blizu SPACE-a trenutno za ocjenjivanje pojedinaca umjesto timova?
5. Kako bi konkretno izgledala istinski uravnotežena nadzorna ploča produktivnosti za nas?

## Ključni zaključci

- SPACE obuhvaća pet dimenzija, **zadovoljstvo i dobrobit, učinak, aktivnost, komunikaciju i suradnju te učinkovitost i tok**, a nijedna nije pouzdana sama.
- Izgradite skup metrika iz **barem tri dimenzije**, miješajući objektivne i subjektivne izvore podataka.
- Tretirajte **metrike aktivnosti kao kontekst**, nikad kao naslovni signal produktivnosti (tema 3.4).
- Primjenjujte SPACE na **razini tima i sustava**, a ne kao pojedinačnu karticu učinka.
- Pregledavajte dimenzije zajedno, pazeći na **međudimenzijske kompromise**, a ne samo na kretanje unutar bilo koje jedne.

## Reference i dodatna literatura

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck i Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021): izvorni rad o okviru SPACE.
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (istraživačka osnova zajednička s DORA metrikama).
- *Peopleware: Productive Projects and Teams*, autori Tom DeMarco i Timothy Lister (klasičan argument za tretiranje produktivnosti programera kao ljudskog, a ne isključivo mehaničkog pitanja).
- *Drive: The Surprising Truth About What Motivates Us*, autor Daniel H. Pink (istraživanje motivacije relevantno za mjerenje zadovoljstva i dobrobiti).
