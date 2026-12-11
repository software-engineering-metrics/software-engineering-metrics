# 2.8 Lean metrike toka vrijednosti

## Pregled i motivacija

Svaka metrika koju je ovaj dio dosad pokrio, vrijeme toka, opterećenje toka, cycle time, iskorištenost, potječe iz mnogo starijeg alata: pet temeljnih mjerenja klasičnog **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)** mapiranja toka vrijednosti, razvijenih u Toyoti i poopćenih kroz proizvodnju, operacije i isporuku usluga mnogo prije nego što ih je softver preuzeo. **Lead time (LT)** je ukupno satno vrijeme od trenutka kad se rad zatraži do trenutka kad je isporučen. **Vrijeme obrade (PT)** je stvarno praktično vrijeme utrošeno na rad na jednoj jedinici. **Cycle time (CT)** je prosječno vrijeme potrebno za dovršetak jednog čvora ili faze unutar toka. **Postotak potpuno i točno (%C/A)** je postotak jedinica koje tim nizvodno može obraditi bez potrebe za ponovnim radom. **Takt time** je maksimalno prihvatljivo vrijeme za dovršetak jedinice da se uredno uskladi s potražnjom kupaca.

Ova tema postoji jer softversko inženjerstvo nije izmislilo te ideje, posudilo ih je, a posuđivanje je ponekad ponovno koristilo iste riječi za malo različite stvari. Vlastiti cycle time ove knjige (tema 2.6) mjeri specifično inženjerske faze promjene, kodiranje, pregled, test, postavljanje, dok je klasični CT u Leanu općenitiji "prosječno vrijeme po čvoru" primijenjen na svaki proces. Vrijeme toka (tema 2.4) je naziv ove knjige za ono što Lean zove lead time. Poznavanje preslikavanja važno je jer će čitatelj iz Lean Six Sigma pozadine, uobičajene u proizvodnji, logistici, zdravstvu i državnim operacijama, koristiti upravo te termine s njihovim izvornim značenjima, a softverski tim koji ne govori isti jezik gubi lak, dokazima potkrijepljen most prema kolegama izvan inženjerstva.

Za velike timove %C/A je najmanje korištena metrika ove teme. Hvata nešto što metrike toka u temama 2.3 i 2.4 ne hvataju: koliko onoga što faza proizvede sljedeća faza zapravo može koristiti bez vraćanja. Zbrojen kroz višefazni tok vrijednosti, koncept koji proizvodnja zove **kumulativni prinos propusnosti** (rolled throughput yield), %C/A otkriva kako se ponovni rad nevidljivo ukrštava kroz predaje, obrazac kojem su poduzeća s dugim, višetimskim cjevovodima i vladini programi s više vrata odobrenja posebno skloni a rijetko ga izravno mjere.

## Ključna načela

- **Ovih pet metrika prethodi softveru i generalizira se izvan njega.** To je zajednički rječnik koji dionik obučen u Lean Six Sigma, čest u velikim poduzećima i državnim operacijama, već tečno govori.
- **Sudar terminologije je stvaran i vrijedan izričitog imenovanja.** Cycle time ove knjige (tema 2.6) i klasični CT u Leanu srodni su ali ne identični; dokumentirajte preslikavanje da međufunkcionalni razgovori ne govore tiho mimo jedni drugih.
- **%C/A mora se zbrojiti kroz svaku fazu, a ne mjeriti jednom na kraju.** Ponovni rad uveden rano u toku a uhvaćen kasno nevidljiv je metrici mjerenoj samo pri konačnoj isporuci.
- **Takt time preoblikuje planiranje kapaciteta oko potražnje, a ne truda.** Pitanje se pomiče s "koliko brzo možemo ići" na "koliko brzo trebamo ići", što se izravno veže na iskorištenost (tema 2.7) i opterećenje toka (tema 2.4).
- **Ovo su dijagnostičke metrike, a ne isprazne metrike.** Svaka postoji da odgovori na specifično operativno pitanje, a ne da proizvede impresivan broj za nadzornu ploču.

## Preporuke

### Mapirajte svoj tok vrijednosti sa svih pet Lean metrika prije usvajanja softverski specifičnog okvira

Izračunajte lead time, vrijeme obrade, cycle time, %C/A i takt time za reprezentativan uzorak posla koji se kreće vašim tokom vrijednosti prije nego slojem dodate vlastite metrike Flow Frameworka (teme 2.3 i 2.4). To vam daje osnovicu koju svaki dionik pismen u Lean Six Sigma može odmah razumjeti i često izvlači istu dominaciju vremena čekanja koju opisuje tema 2.5, izraženu rječnikom koji prethodi i nadživljava svaki pojedini softverski okvir.

### Zbrojite postotak potpuno i točno multiplikativno kroz svaku fazu

Izmjerite %C/A na svakoj fazi pojedinačno, zatim pomnožite postotke na razini faza zajedno da dobijete kumulativni prinos propusnosti toka vrijednosti. Tri faze od kojih svaka pojedinačno radi na 90% potpuno i točno ukrštaju se u otprilike 73% ukupno, broj koji ne izgleda nimalo kao izvješće ijedne pojedine faze i obično je iskreniji. Taj jedan izračun najbrži je način da se otkrije koliko ponovnog rada višefazni cjevovod istinski upija.

### Postavite takt time izričito iz stvarnih podataka o potražnji kupaca, a ne iz kapaciteta

Izračunajte takt time kao raspoloživo radno vrijeme podijeljeno potražnjom kupaca u tom razdoblju, namjerno neovisno o tome koliko brzo vaš tim danas slučajno može raditi. Usporedite izmjereno vrijeme obrade i cycle time s ovim brojem: vrijeme obrade udobno ispod takt timea ukazuje na zdravu rezervu, dok cycle time koji premašuje takt time je konkretan, kvantificiran dokaz nedostatka kapaciteta, a ne samo osjećaj da se kasni.

### Dokumentirajte preslikavanje između Lean pojmova i vlastitog rječnika ove knjige

Gdje vaša organizacija već vodi Lean Six Sigma program izvan softvera, ili gdje inženjerstvo izvještava vodstvu tečnom u tom rječniku, izričito zapišite preslikavanje u svojoj povelji o metrikama (tema 1.4): vrijeme toka ove knjige je Leanov lead time, cycle time ove knjige (tema 2.6) je specifična primjena općenitijeg Leanova CT-a, a aktivno vrijeme ove knjige (tema 2.5) je Leanovo vrijeme obrade. Taj jedan dokument sprječava ponavljajuću, nisko vrijednu raspravu o tome čiji su brojevi "pravi".

### Koristite %C/A kao zaštitnu ogradu uz brzinu toka, a ne kao njezinu zamjenu

Uparite kumulativni prinos propusnosti s brzinom toka (tema 2.3) na isti način na koji ova knjiga uparuje svaku metriku brzine sa zaštitnom ogradom stabilnosti. Rastući broj stavki uz padajući kumulativni %C/A znači da tok vrijednosti isporučuje sve više jedinica kojima kasnije sve više treba ponovni rad, upravo vrsta obrasca brzine-bez-kvalitete protiv koje tema 1.2 upozorava svaku obitelj metrika da se čuva.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Samo klasične Lean metrike (LT, PT, CT, %C/A, takt time) | Univerzalan rječnik; radi kroz softverske i nesoftverske timove jednako | Nije specifičan za softver; traži prijevod za inženjerski specifične faze |
| Samo metrike Flow Frameworka (teme 2.3, 2.4) | Namjenski izgrađene za softverske tokove vrijednosti i vidljivost vrste stavke | Nepoznate dionicima obučenima u Lean Six Sigma izvan inženjerstva |
| Oboje, s dokumentiranim izričitim preslikavanjem | Govori oba rječnika; najjači međufunkcionalni most | Traži početnu disciplinu zapisivanja preslikavanja i održavanja ažurnim |
| %C/A mjeren samo pri konačnoj isporuci | Jednostavno, jedan broj | Skriva ponovni rad uveden i uhvaćen ranije u toku |

Središnja napetost je **univerzalnost naspram specifičnosti**. Klasične Lean metrike odmah su čitljive svakome s iskustvom u proizvodnji, operacijama ili Six Sigma, ali nisu dizajnirane imajući na umu specifične faze softvera, pregled koda, automatizirano testiranje, odobrenje postavljanja. Riješite napetost korištenjem Lean metrika kao zajedničkog osnovnog rječnika za međufunkcionalne i izvršne razgovore, a vlastitih metrika Flow Frameworka (teme 2.3 i 2.4) za softverski specifičan dijagnostički rad koji inženjerski timovi rade iz dana u dan.

## Pitanja za raspravu s timom

1. **Možemo li danas izračunati svih pet klasičnih Lean metrika za naš tok vrijednosti ili imamo samo neke od njih?** Većina softverskih timova ima ekvivalente vremena toka i cycle timea ali nikad nije izričito izračunala vrijeme obrade, %C/A ili takt time. Prepoznajte koje od pet istinski nedostaju prije pretpostavke da je jaz malen.

2. **Jesmo li ikad zbrojili %C/A kroz svaku fazu našeg toka vrijednosti ili smo ga mjerili samo pri konačnoj isporuci?** Jedno mjerenje na kraju toka skriva upravo ukrštajući ponovni rad koji je izračun kumulativnog prinosa propusnosti ove teme dizajniran otkriti. Pokušajte izračun zbrajanja sa stvarnim podacima.

3. **Znamo li svoj takt time, izračunat iz stvarne potražnje kupaca, i kako se naš izmjereni cycle time uspoređuje s njim?** Većina timova nikad nije izričito napravila tu usporedbu, što znači da razgovori o kapacitetu ostaju anegdotalni umjesto kvantificirani.

4. **Kad bi nas dionik obučen u Lean Six Sigma izvan inženjerstva pitao o našem cycle timeu, bismo li bili sigurni da mislimo isto što i on?** Cycle time ove knjige (tema 2.6) i klasični CT u Leanu srodni su ali ne identični. Raspravite je li ta razlika ikad uzrokovala stvarno nesporazum u vašoj organizaciji.

5. **Je li naš kumulativni prinos propusnosti ikad bio značajno niži od prijavljenog %C/A bilo koje pojedine faze?** Ako nikad niste izračunali zbrajanje, raspravite što biste očekivali naći, a zatim provjerite sa stvarnim podacima.

6. **Vodi li naša organizacija već Lean ili Six Sigma program izvan softvera s kojim bismo se mogli uskladiti umjesto održavanja zasebnog, odvojenog rječnika?** Mnoga poduzeća i vladine agencije već imaju tu infrastrukturu; provjerite je li se inženjerstvo ikad zapravo povezalo s njom.

## Pogled po sektorima

**Startup.** Puno Lean mapiranje toka vrijednosti rijetko je vrijedno ceremonije na ovoj razini, ali takt time vrijedi razumjeti neformalno: znati otprilike koliko brzo tim istinski treba ići da uskladi stvarnu potražnju kupaca, umjesto proizvoljnog internog tempa, sprječava i prerano prekomjerno građenje kapaciteta i nedovoljno građenje kad stigne rast.

**Malo poduzeće.** %C/A je najneposrednije korisna od pet metrika ovdje, jer izravno odgovara na "koliko onoga što isporučujemo treba ponovno raditi", pitanje koje vlasnici i mali timovi akutno osjećaju a da nisu uvijek uz njega imali broj. Pratite ga neformalno za svoja jedan ili dva kritična procesa prije ulaganja u išta razrađenije.

**Veliko poduzeće.** Ovdje klasični Lean rječnik zarađuje svoje mjesto, jer velika poduzeća vrlo često već vode Lean Six Sigma program u operacijama, divizijama bliskim proizvodnji ili zajedničkim službama, a inženjerstvo koje govori isti jezik dobiva neposredan, vjerodostojan most prema tim funkcijama umjesto potrebe da od nule opravdava zaseban, samo softverski skup metrika.

**Vlada.** Vladine agencije, posebno one s korijenima u regulatornim, proizvodnji bliskim ili logističkim funkcijama, često imaju postojeće Lean ili mandate poboljšanja procesa. Uokvirenje toka vrijednosti digitalne usluge istim klasičnim terminima, lead time, vrijeme obrade, %C/A, takt time, koje već koristi ured agencije za poboljšanje procesa često je najbrži način da se osigura istinska institucionalna podrška za napor softverske modernizacije.

## Primjeri

**Veliko poduzeće.** Interna softverska divizija proizvodne tvrtke godinama se mučila da njezine inženjerske metrike ozbiljno shvati vodstvo operacija tečno u Lean Six Sigma s tvorničkog poda. Preoblikovanje cjevovoda isporuke divizije korištenjem istih pet klasičnih metrika, izračunavanje lead timea, vremena obrade, cycle timea, %C/A i takt timea za njezin softverski tok vrijednosti, odmah je prvi put učinilo brojeve divizije čitljivima vodstvu operacija. Izračun kumulativnog prinosa propusnosti kroz četiri faze cjevovoda otkrio je stvarni %C/A od 61%, daleko ispod broja koji je prijavila bilo koja pojedina faza, što je postalo osnova dokaza za inicijativu smanjenja ponovnog rada koju je vodstvo operacija financiralo unutar istog kvartala.

**Vlada.** Tim digitalnog izdavanja dozvola državnog odjela za promet, koji izvještava agenciji s dugogodišnjim uredom za Lean poboljšanje procesa, nikad nije uključio taj ured jer su njegove metrike koristile softverski specifičan jezik koji ured nije prepoznavao. Nakon prevođenja toka vrijednosti izdavanja dozvola u lead time, vrijeme obrade i %C/A, ured za poboljšanje procesa utvrdio je da stvarno ograničenje tima nije inženjerska brzina nego nizvodna faza pravnog pregleda koja radi daleko ispod vlastitog efektivnog takt timea u odnosu na potražnju za dozvolama, nalaz na koji je ured mogao odmah djelovati jer je bio uokviren poznatim terminima.

## Poslovni argument: motivi, ROI i TCO

Povrat usvajanja klasičnog Lean rječnika uz softverski specifične metrike ove knjige je vjerodostojan, neposredan most prema stručnosti i financiranju poboljšanja procesa koji često već postoje negdje drugdje u velikoj organizaciji. Gornji primjer proizvodne tvrtke, osiguravanje financiranja smanjenja ponovnog rada istog kvartala kad je preoblikovanje slučaj učinilo čitljivim, obrazac je koji pristup ove teme pouzdano proizvodi: uvid nije bio nov, ali rječnik koji ga je učinio djelotvornim pravoj publici jest.

Ukupni trošak vlasništva je nizak: ovih pet metrika ne traže novu instrumentaciju osim onoga što teme 2.4 do 2.6 već prikupljaju, plus klasifikaciju ponovnog rada %C/A koja je obično jednostavan dodatak postojećem praćenju grešaka i stavki toka (tema 2.2). Glavno ulaganje je prijevod, zapisivanje preslikavanja između pojmova ove knjige i klasičnih Leanovih, što se isplati prvi put kad spriječi međufunkcionalni nesporazum.

## Anti-obrasci i zamke

- **Mjerenje %C/A samo pri konačnoj isporuci:** vektor igranja u središtu ove teme. Tim može prijaviti visok %C/A konačne faze dok ranije faze tiho proizvode ponovni rad koji se popravi prije nego ga itko izmjeri, čineći cijeli tok vrijednosti zdravijim nego što jest. Zaštitna ograda je zbrajanje %C/A multiplikativno kroz svaku fazu, izračun kumulativnog prinosa propusnosti, i povremena revizija definicije "potpuno i točno" svake faze da se ne može tiho suziti kroz vrijeme.
- **Pretpostavka da cycle time ove knjige i klasični CT u Leanu znače potpuno isto:** proizvodi stvarnu međufunkcionalnu zbrku kad se dva rječnika susretnu bez dokumentiranog preslikavanja.
- **Postavljanje takt timea iz trenutnog kapaciteta umjesto stvarne potražnje kupaca:** poništava svrhu metrike, a to je otkriti jaz između potražnje i kapaciteta, a ne potvrditi koji god tempo već postoji.
- **Tretiranje klasičnih Lean metrika kao zastarjelih nakon usvajanja softverski specifičnog okvira:** odbacuje vjerodostojan, dokazima potkrijepljen most prema stručnosti poboljšanja procesa koja već može postojati u organizaciji.
- **Ignoriranje postojećeg Lean Six Sigma programa drugdje u organizaciji:** gubi financiranje, stručnost i institucionalni kredibilitet koje bi preoblikovanje metrika isporuke u zajednički jezik moglo otključati.
- **Izvještavanje %C/A bez uparivanja s brzinom toka:** dopušta da rastući broj propusnosti sakrije padajuću stopu ponovnog rada, isti jaz zaštitne ograde protiv kojeg ova knjiga upozorava kroz cijelo vrijeme.

## Model zrelosti

- **Razina 1, Pokretanje:** Nijedna od pet klasičnih Lean metrika ne računa se; isporuka se raspravlja bez osvrta na lead time, vrijeme obrade ili %C/A.
- **Razina 2, Razvoj:** Lead time i cycle time prate se neformalno, ali vrijeme obrade, %C/A i takt time se ne računaju, a ne postoji preslikavanje na rječnik ove knjige.
- **Razina 3, Standardizacija:** Svih pet klasičnih metrika računa se dosljedno, a preslikavanje na rječnik toka i cycle timea ove knjige dokumentirano je u zajedničkoj povelji o metrikama.
- **Razina 4, Upravljanje:** Kumulativni prinos propusnosti računa se kroz svaku fazu toka vrijednosti, a takt time uspoređuje se s izmjerenim cycle timeom da izričito kvantificira jazove u kapacitetu.
- **Razina 5, Orkestracija:** Organizacija je povezala svoje metrike softverske isporuke s postojećim Lean ili Six Sigma programom drugdje u poslovanju i može pokazati specifične odluke o ulaganju ili procesu donesene jer je zajednički rječnik učinio uvid djelotvornim netehničkoj publici.

## Ideje za raspravu

1. Možemo li danas izračunati lead time, vrijeme obrade, cycle time, %C/A i takt time za naš tok vrijednosti?
2. Koliki bi bio naš kumulativni prinos propusnosti kad bismo pomnožili %C/A svake faze?
3. Vodi li naša organizacija već Lean ili Six Sigma program s kojim nikad nismo povezali inženjerske metrike?
4. Kako se naš izmjereni cycle time uspoređuje s našim takt timeom, izračunatim iz stvarne potražnje kupaca?

## Ključni zaključci

- Pet klasičnih Lean metrika, **lead time, vrijeme obrade, cycle time, postotak potpuno i točno i takt time**, prethodi softveru i ostaje zajednički rječnik dionika obučenih u Lean Six Sigma.
- **Vrijeme toka i cycle time ove knjige preslikavaju se na, ali nisu identični**, Leanovom lead timeu i klasičnom CT-u; izričito dokumentirajte preslikavanje da izbjegnete međufunkcionalnu zbrku.
- Središnji vektor igranja ove teme je **mjerenje %C/A samo pri konačnoj isporuci**; zaštitna ograda je zbrajanje multiplikativno kroz svaku fazu kao kumulativni prinos propusnosti.
- **Takt time preoblikuje kapacitet oko stvarne potražnje kupaca**, a ne postojećeg tempa, i izravno se uparuje s iskorištenošću (tema 2.7) i opterećenjem toka (tema 2.4).
- Preoblikovanje softverske isporuke u klasične Lean pojmove često je najbrži način povezivanja s **postojećom stručnošću i financiranjem poboljšanja procesa** već prisutnim u velikoj organizaciji.

## Reference i dodatna literatura

- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., and Daniel T. Jones. *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, and Daniel Roos. *The Machine That Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill, 2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988.
