# 1.0 Uvod u 1. dio: Temelji mjerenja

Prije nego što ova knjiga imenuje ijednu metriku, mora odgovoriti na teže pitanje: čemu mjerenje služi? Svaki tim koji je ikad izradio nadzornu ploču vidio je i da neki broj raste dok se ono što je trebao predstavljati pogoršava. To nije greška alata. To je predvidljiv rezultat preskakanja temelja koje ovaj dio obrađuje: zašto uopće mjerite, što se događa s metrikom kad ljudi znaju da je netko promatra, kako težiti ishodima umjesto aktivnosti, tko je vlasnik broja i njegove definicije, odakle podaci zapravo dolaze i kako pročitati bučan signal a da se ne zavarate.

Za velike timove ti temelji prestaju biti neobavezni. Jedan tim može proći s ad hoc brojem koji menadžer jednom tjedno baci pogled. Organizacija sa stotinama inženjera, desecima nadzornih ploča i vodstvom koje izvještava prema gore ne može. Na toj razini metrika bez vlasnika ili loše definirana ne zavarava samo jedan tim, nego sve nizvodno koji vjeruju broju ne provjeravajući kako je izgrađen, a skupo ju je poništiti kad se ponašanje već prilagodilo igranju s njom.

Poduzeća i vlada to najviše osjećaju, jer njihove metrike često imaju posljedice izvan tima koji ih proizvodi: proračunske odluke, javna izvješća o učinku, revizijske nalaze i ugovore s dobavljačima. Metrika koja izgleda kao interna inženjerska pogodnost može tiho postati kritičan, neupitan ulaz u odluke ljudi koji nikad ne vide cjevovod koji ju je generirao. Pravilni temelji čine tu težinu podnošljivom.

## Teme u ovom dijelu

- **1.1 Zašto mjeriti softversko inženjerstvo:** Argument za mjerenje uopće, što bi trebalo postići i razlika između mjerenja radi učenja i mjerenja radi prosuđivanja.
- **1.2 Goodhartov zakon i psihologija metrika:** Jedina ideja koja upravlja svakom drugom temom u ovoj knjizi: mjera koja postane cilj prestaje biti dobra mjera, te psihološki mehanizmi zbog kojih je igranje gotovo neizbježno kad ljudi znaju da ih se promatra.
- **1.3 Ishodi ispred izlaza: odabir što mjeriti:** Kako nagnuti skup metrika prema ishodima, a ne aktivnostima, koristeći klasičnu razliku ulaz/izlaz/ishod i obrazac sjevernjače.
- **1.4 Upravljanje metrikama i vlasništvo:** Tko odlučuje što se mjeri, tko posjeduje definiciju i kako povelja o metrikama sprječava da rastuća nadzorna ploča postane neodgovorno raslinje.
- **1.5 Izvori podataka i instrumentacija:** Odakle inženjerske metrike zapravo dolaze, instrumentacija naspram samoprijave i problemi kvalitete podataka koji tiho poništavaju nadzornu ploču prije nego itko primijeti.
- **1.6 Statistička pismenost za inženjerske metrike:** Minimalna statistička prosudba koja je timu potrebna da iskreno pročita metriku: percentili naspram prosjeka, veličina uzorka, regresija prema sredini i zbunjujuće varijable.

## Kako su ove teme povezane

Ovih šest tema gradi se strogim redom. Tema 1.1 pita zašto uopće mjeriti, što je važno jer će tim koji nije odgovorio na to skupljati brojeve na koje nitko ne djeluje. Tema 1.2 je okretište oko kojeg se vrti ostatak knjige: kad prihvatite da svaka mjera može postati cilj i biti igrana, preporuke svih kasnijih tema proizlaze iz projektiranja protiv tog rizika. Tema 1.3 pretvara taj oprez u pozitivno pravilo: težite ishodima, jer ih je najteže jeftino igrati. Tema 1.4 čini upravljanje konkretnim, tema 1.5 čini podatke konkretnima, a tema 1.6 daje vam statističku prosudbu da vas ne zavara šum čak i kad su upravljanje i instrumentacija zdravi.

Sve nizvodno ovisi o ovom dijelu. Metrike toka iz 2. dijela i DORA metrike, te okvir SPACE u 3. dijelu, zapravo su razrađeni primjeri načela težnje ishodima i uparivanja zaštitnih ograda iz tema 1.2 i 1.3. Smjernice za dizajn nadzorne ploče u temi 8.1 pretpostavljaju model upravljanja iz teme 1.4. A model zrelosti koji zatvara svaku temu u ovoj knjizi, ispod svojih pet razina, model je zrelosti za upravo disciplinu koju uvodi ovaj dio: mjeriti kao da mislite ozbiljno i provjeravati vlastiti rad.
