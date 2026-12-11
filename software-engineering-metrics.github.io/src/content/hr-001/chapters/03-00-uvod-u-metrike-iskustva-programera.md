# 3.0 Uvod u 3. dio: Iskustvo programera i okvir SPACE

Drugi dio mjerio je isporuku izvana: koliko brzo i koliko sigurno kod prolazi kroz cjevovod. Ovaj dio mjeri iskustvo ljudi koji taj kod proizvode, a postoji jer skup metrika isporuke sam može izgledati izvrsno dok se ljudi iza njega izgaraju, tonu u prekide ili tiho gube angažman. Organizacija koja prati samo DORA metrike može ih poboljšavati godinu ili dvije pritiskajući tim jače, sve dok fluktuacija, slom kvalitete ili izgaranje odjednom ne izbrišu dobitak. Ovaj dio je protuteža.

Središnji dio je [okvir SPACE](https://queue.acm.org/detail.cfm?id=3454124), koji su razvili istraživači iz Microsofta, GitHuba i Sveučilišta u Victoriji upravo kao korektiv navici industrije da produktivnost programera mjeri jednom, lako igranom zamjenom poput broja redaka koda ili broja commitova. SPACE obuhvaća pet dimenzija: zadovoljstvo i dobrobit, učinak, aktivnost, komunikaciju i suradnju te učinkovitost i tok. Središnja disciplina okvira, i razlog zašto ovaj dio s njim postupa jednako strogo kao 2. dio sa svojim metrikama toka, jest da nijedna dimenzija sama po sebi nije pouzdana; vrijednost dolazi upravo iz držanja svih pet na vidiku zajedno, tako da tim ne može izgledati dobro na jednoj osi tiho štetući drugoj.

Za velike timove metrike iskustva programera odgovaraju na pitanje na koje DORA ne može: je li ta isporuka održiva i zadržava li organizacija ljude koji je proizvode. Poduzeća koja ignoriraju ovaj dio obično trošak otkriju kroz podatke o fluktuaciji i izlazne razgovore, tek nakon što je šteta nastala; vladine organizacije, koje često rade pod ograničenjima plaća u javnom sektoru koja im otežavaju natjecanje samo naknadom, imaju posebno jake razloge tretirati iskustvo programera kao prvorazrednu, aktivno upravljanu brigu, a ne kao naknadnu misao.

## Teme u ovom dijelu

- **3.1 Okvir SPACE:** Pet dimenzija zajedno, zašto nijedna sama nije pouzdana i kako iz njih izgraditi istinski uravnotežen skup metrika.
- **3.2 Metrike zadovoljstva i dobrobiti:** Mjerenje ispunjenja, frustracije i rizika izgaranja, dimenzije koju nijedna sistemska telemetrija ne može izravno promatrati.
- **3.3 Metrike učinka i zamjene za ishod:** Dimenzija koja se najlakše brka s aktivnošću i kako umjesto toga mjeriti stvaran doprinos ishodu.
- **3.4 Metrike aktivnosti i njihova ograničenja:** Broj commitova, retci koda i zašto je ovo najopasnija dimenzija za pretjerano vrednovanje.
- **3.5 Metrike komunikacije i suradnje:** Kako informacije zaista teku među ljudima i timovima i kako izgleda zdrav obrazac.
- **3.6 Učinkovitost i tok: dubinski rad i prekidi:** Zaštita neprekinutog vremena koje stvaran inženjerski rad traži i mjerenje trenja koje ga nagriza.
- **3.7 Ankete o iskustvu programera i DevEx metrike:** Kako provesti anketu koja proizvodi pouzdan signal umjesto natjecanja u popularnosti i kako je kombinirati s objektivnim podacima.

## Kako su ove teme povezane

Tema 3.1 uvodi svih pet dimenzija SPACE zajedno, a teme 3.2 do 3.6 zatim obrađuju svaku dimenziju redom u stvarnoj dubini, redoslijedom kojim ih predstavljaju istraživači SPACE-a. Tema 3.7 zatvara dio praktičnom mehanikom dizajna ankete, jer se zadovoljstvo, učinak i suradnja djelomično oslanjaju na samoprijavljene podatke (razlika instrumentacije i samoprijave iz teme 1.5 izravno je relevantna kroz cijeli dio), a loše dizajnirana anketa potkopava svaku od prethodnih tema.

Središnja disciplina ovog dijela, ravnoteža među dimenzijama umjesto snage u jednoj, najjasniji je radni primjer ove knjige načela ishodi-ispred-izlaza iz teme 1.3 primijenjenog na ljude, a ne na cjevovod isporuke. Aktivnost (tema 3.4) je dimenzija SPACE-a najsličnija čistoj metrici izlaza i ovaj dio s njom tako i postupa: korisna kao jedan ulaz među pet, opasna kao samostalni signal. Čitan uz 2. dio, ovaj dio dovršava sliku koju sama DORA ne može pružiti: ne samo isporučuje li se softver brzo i sigurno, nego mogu li ljudi koji ga isporučuju održati taj tempo.
