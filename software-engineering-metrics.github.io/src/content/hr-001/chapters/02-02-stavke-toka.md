# 2.2 Stavke toka: značajke, greške, rizici i dug

## Pregled i motivacija

**Stavka toka** je jedinica rada Flow Frameworka, i svaka stavka toka pripada točno jednoj od četiri vrste: **značajke**, nova poslovna vrijednost ili sposobnost isporučena kupcu; **greške**, popravci kvalitete za bugove koje pronađu korisnici ili testiranje; **rizici**, rad na sigurnosti, usklađenosti, privatnosti i upravljanju koji štiti poslovanje; i **dug**, [tehnički dug](https://en.wikipedia.org/wiki/Technical_debt), arhitekturna poboljšanja i infrastrukturni rad koji omogućuje buduću brzinu. Tema 2.1 uvela je okvir kojem ove četiri kategorije pripadaju; ova tema ulazi duboko u samu taksonomiju, jer kategorije donose vrijednost samo ako tim svoj rad u njih klasificira iskreno i dosljedno.

Definirajuće svojstvo stavki toka je da je raspodjela među četiri vrste **igra s nultom sumom**: fiksna količina inženjerskog kapaciteta postoji u svakom razdoblju, a svaki sat potrošen na značajku sat je koji nije potrošen na dug, rizik ili greške. To nije nova činjenica o softverskoj isporuci, svaki inženjerski vođa već zna da je kapacitet konačan, ali većina organizacija nema dosljedan, iskren način da vidi stvarnu podjelu. Brzina sprinta broji story pointe bez obzira na vrstu; ispražnjen backlog izgleda identično bilo da je rad iza njega bio novi tok naplate ili tri mjeseca neprivlačne sigurnosne sanacije. Stavke toka postoje upravo da tu nevidljivu podjelu učine vidljivom.

Za velike timove ta vidljivost mijenja prirodu razgovora o resursima. Umjesto da inženjerski vođa iznosi nekvantificirani argument da "trebamo više vremena za tehnički dug", klasifikacija stavki toka proizvodi stvaran broj, dug je potrošio 30% prošlokvartalnog kapaciteta, o kojem se može raspravljati, koji se može braniti i namjerno prilagođavati s poslovnim dionicima. Poduzeća koja vode mnogo istodobnih linija proizvoda i vladine agencije koje balansiraju novu funkcionalnost okrenutu građanima i rizik naslijeđenih sustava ovise o ovakvom obranjivom, kvantificiranom kompromisu daleko više nego o privatnom, neformalnom osjećaju da "previše vremena trošimo na održavanje".

## Ključna načela

- **Svaka stavka toka pripada točno jednoj vrsti.** Forsiranje jedne klasifikacije, umjesto dopuštanja miješane ili dvosmislene, ono je što taksonomiju čini upotrebljivom za agregatno izvještavanje.
- **Raspodjela je s nultom sumom, a ne aditivna.** Više kapaciteta za značajke nužno je manje kapaciteta za greške, rizik i dug u istom razdoblju.
- **Ne postoji univerzalno zdrava raspodjela.** Mlad proizvod u fazi rasta opravdano treba nagnuti prema značajkama; zreo sustav sa stvarnim tehničkim rizikom opravdano treba nagnuti prema radu na dugu i riziku.
- **Rad na dugu i riziku kronično se podcjenjuje bez ove discipline.** Obično se događa tiho, upijen u generičke "inženjerske zadatke", dok ga klasifikacija stavki toka ne izvuče na vidjelo.
- **Kvaliteta klasifikacije određuje cjelokupnu vrijednost taksonomije.** Taksonomija primijenjena nedosljedno ili igrana naknadno proizvodi brojeve koji aktivno zavaravaju umjesto da informiraju.

## Preporuke

### Klasificirajte svaku stavku pri unosu, koristeći pisanu definiciju za svaku vrstu

Dogovorite sažetu, pisanu definiciju onoga što se u vašem konkretnom kontekstu računa kao značajka, greška, rizik i dug i zahtijevajte da se svaki novi komad posla klasificira prema toj definiciji u trenutku kad uđe u tok vrijednosti, a ne nakon što je dovršen. Unaprijed dogovorena definicija opire se iskušenju retroaktivne klasifikacije na temelju toga kako se komad posla na kraju pokazao, što je upravo rizik igranja koji ova tema izravno imenuje dolje.

### Izvještavajte raspodjelu toka kao trend, a ne jedan snimak

Raspodjela jednog razdoblja govori vam manje od trenda kroz nekoliko razdoblja. Postojan pomak prema jednoj vrsti stavke, značajke rastu dok dug tiho opada kvartal za kvartalom, mnogo je jači signal od broja bilo kojeg pojedinog razdoblja, i obično je obrazac vrijedan isticanja dionicima prije nego postane kriza, a ne nakon.

### Postavite namjernu ciljnu raspodjelu s poslovnim dionicima, a ne samo inženjerstvom

Odlučite zajedno s vodstvom proizvoda i poslovanja kako izgleda zdrava raspodjela za trenutnu fazu vašeg specifičnog toka vrijednosti i povremeno preispitajte taj cilj umjesto da ga pustite da zanosi po zadanom. Mlad proizvod u fazi rasta i zreo sustav u fazi stabilnosti opravdano imaju različite zdrave ciljeve, a sam cilj treba biti dogovorena poslovna odluka, a ne nešto što inženjerstvo tiho odlučuje samo.

### Unakrsno provjerite klasifikaciju stavki toka prema neovisnim dokazima

Povremeno usporedite raspodjelu toka s metrikama koje ne ovise o samoklasifikaciji: stopa pobjeglih grešaka (tema 5.1), mjerenje tehničkog duga (tema 4.5) i metrike upravljanja ranjivostima (tema 6.4). Ako greške ili ranjivosti rastu dok udjeli stavki toka "greške" i "rizik" ostaju ravni ili se smanjuju, to neslaganje je najjasniji dostupan signal da je klasifikacija odlutala od stvarnosti.

### Pazite posebno na obrazac tvornice značajki

Kad raspodjela toka pokazuje da značajke dosljedno upijaju gotovo sav kapacitet, kvartal za kvartalom, a rad na dugu i riziku nikad ne prelazi simboličan udio, taj obrazac (ponekad zvan "tvornica značajki") obično znači da su dug i rizik izgladnjeni od kapaciteta, a ne da sustavu istinski ne treba održavanje. Taj je obrazac kratkoročno ugodan a kasnije skup, pojavljuje se naposljetku kao kriza kvalitete ili sigurnosti koja stiže bez upozorenja na grafikonu raspodjele toka, jer se temeljno nakupljanje nikad nije vidjelo.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez formalne klasifikacije (generički backlog) | Bez procesne režije | Rad na dugu, riziku i greškama ostaje nevidljiv; teško braniti odluke o resursima |
| Klasifikacija stavki toka u četiri vrste | Čini raspodjelu kapaciteta vidljivom i predmetom pregovora s dionicima | Traži disciplinu pri unosu i pisanu, dogovorenu definiciju po vrsti |
| Finija klasifikacija (mnogo podvrsta) | Više dijagnostičkih detalja | Više truda klasifikacije; više brojeva za objasniti dionicima |
| Retroaktivna klasifikacija | Lakša za primjenu, bez početne promjene procesa | Vrlo izložena igranju; klasifikacija odlazi prema onome što izgleda najbolje |

Središnja napetost je **disciplina klasifikacije naspram procesne režije**. Taksonomija s četiri vrste namjerno je gruba, dovoljno gruba da klasifikacija stavke traje sekunde, a ne raspravu, ali ta grubost vrijedi samo ako se disciplina klasifikacije pri unosu, prema pisanoj definiciji, istinski održava. Riješite napetost držeći taksonomiju točno ovako jednostavnom, četiri vrste, ne više, i ulažući svaku dodatnu strogost u korak revizije (unakrsna provjera prema neovisnim dokazima), a ne u razrađeniju shemu klasifikacije koja erodira pod stvarnim opterećenjem.

## Pitanja za raspravu s timom

1. **Kad bismo klasificirali sve što je naš tim isporučio prošli kvartal, kako bi izgledala stvarna podjela na značajke, greške, rizik i dug i bi li to iznenadilo naše dionike?** Većina timova nikad nije iskreno provela ovu vježbu. Pokušajte sa stvarnim podacima prije nego pretpostavite da već znate odgovor.

2. **Imamo li pisanu, dogovorenu definiciju što se računa kao značajka naspram duga naspram rizika u našem konkretnom kontekstu ili klasifikacija ovisi o tome tko slučajno označava tiket?** Neformalna, nedosljedna definicija proizvodi brojeve koji izgledaju precizno ali zapravo nisu usporedivi iz razdoblja u razdoblje.

3. **Je li naša raspodjela toka ikad stalno odlazila prema jednoj vrsti stavke a da to nitko nije namjerno odlučio?** Spor pomak lako je propustiti razdoblje po razdoblje, ali očit je kad se nacrta kao trend. Izvucite podatke nekoliko razdoblja, ako ih imate, i iskreno potražite taj obrazac.

4. **Kako bi izgledala zdrava raspodjela toka za trenutnu fazu našeg proizvoda i jesmo li se doista dogovorili o tom cilju s poslovnim dionicima?** Većina organizacija nikad nije izričito postavila taj cilj, što znači da nema zajedničke osnove za uočavanje kad stvarna raspodjela odluta od njega.

5. **Odgovara li naša raspodjela toka neovisnim dokazima, poput stope pobjeglih grešaka ili broja otvorenih ranjivosti, ili postoji neslaganje vrijedno istraživanja?** Neslaganje ovdje najjasniji je dostupan znak da je klasifikacija odlutala od onoga što rad zapravo jest.

6. **Bi li netko u našem timu mogao tiho preimenovati stavku duga ili rizika u značajku pod pritiskom isporuke i bismo li to trenutno primijetili?** Ovo je središnji rizik igranja ove teme izrečen izravno. Raspravite bi li vaš trenutni proces to doista uhvatio, a ne samo bi li netko to namjerno učinio.

## Pogled po sektorima

**Startup.** Formalna klasifikacija često djeluje kao režija kad cijeli tim već zna na čemu svatko radi. Korisni minimum na ovoj razini je jednostavno imenovanje četiriju kategorija naglas tijekom planiranja, da se rad na dugu i riziku tiho ne smanjuje prioritet svaki put kad rok za značajku stvori pritisak, obrazac koji se loše ukrštava kad baza koda i tim narastu.

**Malo poduzeće.** Jedno prilagođeno polje ili oznaka u vašem postojećem alatu za praćenje dovoljna je za hvatanje vrste stavke toka bez ikakvog ulaganja u posvećene alate. Disciplina dosljedne klasifikacije pri unosu važnija je od sofisticiranosti alata.

**Veliko poduzeće.** Klasifikacija stavki toka je mjesto gdje ovaj okvir zarađuje svoju vrijednost na velikom mjerilu, jer velika organizacija koja vodi mnogo istodobnih tokova vrijednosti nema drugog pouzdanog, agregatnog načina da vidi kako je kapacitet zaista podijeljen na značajke, greške, rizik i dug. Uložite u klasifikaciju integriranu s alatima i povremene unakrsne provjere prema neovisnim dokazima; ručna, ad hoc klasifikacija ne preživljava stvarno organizacijsko mjerilo.

**Vlada.** Raspodjela toka daje javnosektorskom tehnološkom vođi obranjiv, kvantificiran odgovor kad ga pitaju zašto se ne isporučuje više novih značajki okrenutih građanima, kad je iskren odgovor da teret rizika i duga naslijeđenog sustava troši istinski, opravdan udio kapaciteta. Činjenje tog kompromisa izričitim i dogovorenim, umjesto tihog upijanja, obično gradi više povjerenja kod nadzornih tijela nego nekvantificirani poziv na "tehničku nužnost".

## Primjeri

**Veliko poduzeće.** Tim e-commerce platforme velike maloprodajne tvrtke vjerovao je, na temelju brzine sprinta, da isporučuje stalan izlaz značajki. Prva iskrena vježba klasifikacije stavki toka pokazala je da "značajke" zapravo čine samo 40% dovršenog rada, a dug, velikim dijelom vezan uz ostarjeli sustav naplate, troši gotovo trećinu kapaciteta a da nikad nije bio imenovan kao takav ni u jednom ranijem izvješću. Predstavljanje te podjele vodstvu proizvoda, uz rastuću stopu pobjeglih grešaka koja je potvrdila teret duga, osiguralo je namjenski proračun za modernizaciju koji je tim bezuspješno tražio dvije godine koristeći samo kvalitativne argumente.

**Vlada.** Tim digitalnog licenciranja državne agencije za motorna vozila prvi je put klasificirao svoj backlog nakon što je javni prekid privukao pažnju na stabilnost temeljnog sustava. Vježba je otkrila da je "rizik" rad, prvenstveno sigurnosno krpanje koje je više puta bilo smanjivano u prioritetu u korist vidljivih značajki okrenutih građanima, pao ispod 5% kapaciteta tijekom prethodne godine, obrazac koji nikad nije bio vidljiv u standardnom izvještavanju tima. Vodstvo agencije iskoristilo je nalaz da naloži minimalnu raspodjelu za rad na riziku ubuduće, potkrijepljenu podacima o raspodjeli toka, a ne samo općom izjavom o politici.

## Poslovni argument: motivi, ROI i TCO

Povrat klasifikacije stavki toka je obranjiva, kvantificirana osnova za odluke o resursima koje su prije bile kvalitativno raspravljane i često gubljene od rada koji je bio najvidljiviji dionicima. Gornji maloprodajni primjer, osiguravanje proračuna za modernizaciju stvarnim podacima o kapacitetu umjesto općim pozivom, obrazac je koji ova disciplina pouzdano proizvodi: određeni broj daleko je teže odbaciti od općeg dojma da "trebamo više vremena za održavanje".

Ukupni trošak vlasništva je nizak nakon što su taksonomija i njezine definicije dogovorene: klasifikacija dodaje sekunde unosu, a ne značajan procesni teret, a integracija alata potrebna za praćenje obično je jedno prilagođeno polje ili oznaka. Stvaran, tekući trošak je disciplina održavanja iskrene klasifikacije pod pritiskom isporuke, zbog čega je periodična unakrsna provjera prema neovisnim dokazima jednako važna kao početno usvajanje.

## Anti-obrasci i zamke

- **Klasifikacija rada retroaktivno, nakon što je ishod poznat:** vektor igranja u središtu ove teme. Pod pritiskom isporuke tim može tiho naknadno označiti rad na dugu ili riziku kao značajku, ili dvosmislenu stavku zaokružiti prema vrsti koja bolje izgleda na grafikonu raspodjele, a da nijedna pojedinačna odluka sama po sebi ne izgleda nepošteno. Zaštitna ograda je klasifikacija pri unosu prema pisanoj definiciji, u kombinaciji s periodičnim revizijama koje uspoređuju raspodjelu toka s neovisnim dokazima poput stope pobjeglih grešaka (tema 5.1) i metrika ranjivosti (tema 6.4), ista disciplina revizije prema neovisnim dokazima koju tema 1.2 traži za svaku metriku u ovoj knjizi.
- **Puštanje da značajke dosljedno upijaju gotovo sav kapacitet (obrazac tvornice značajki):** tiho izgladnjuje rad na dugu i riziku dok se ne pojavi kao kriza.
- **Tretiranje raspodjele jednog razdoblja kao cijele slike:** propušta spor, kumulativan pomak koji pogled na trend jasno otkriva.
- **Postavljanje ciljne raspodjele bez poslovnih dionika:** gubi glavnu vrijednost okvira, zajedničko, dogovoreno razumijevanje kompromisa.
- **Korištenje nedosljedne ili nedokumentirane definicije po vrsti:** proizvodi brojeve koji izgledaju precizno ali zapravo nisu usporedivi kroz vrijeme.
- **Pretjerano inženjerstvo taksonomije s mnogo podvrsta:** dodaje režiju klasifikacije koja nagriza disciplinu bez proporcionalnog uvida.

## Model zrelosti

- **Razina 1, Pokretanje:** Rad se prati generički, bez klasifikacije stavki toka; rad na dugu i riziku nevidljiv je u izvještavanju.
- **Razina 2, Razvoj:** Neki timovi neformalno klasificiraju stavke toka, ali su definicije nedosljedne, a klasifikacija se često događa retroaktivno.
- **Razina 3, Standardizacija:** Svi timovi klasificiraju pri unosu prema zajedničkoj, pisanoj definiciji, a raspodjela toka prati se kao trend.
- **Razina 4, Upravljanje:** Raspodjela toka povremeno se unakrsno provjerava prema neovisnim dokazima, a ciljne raspodjele postavljaju se namjerno s poslovnim dionicima.
- **Razina 5, Orkestracija:** Podaci o stavkama toka izravno informiraju odluke o resursima i ulaganjima u cijeloj organizaciji, a vodstvo može pokazati specifične odluke donesene jer je klasifikacija učinila prije nevidljiv kompromis izričitim.

## Ideje za raspravu

1. Što bi iskrena podjela stavki toka prošlog kvartala pokazala i bi li to ikoga iznenadilo?
2. Imamo li pisanu definiciju za svaku od četiri vrste stavki toka ili klasifikacija ovisi o tome tko označava rad?
3. Je li naša raspodjela toka ikad otišla prema jednoj vrsti stavke bez namjerne odluke iza toga?
4. S kojim neovisnim dokazima bismo danas mogli unakrsno provjeriti svoju raspodjelu toka?

## Ključni zaključci

- **Stavka toka** pripada točno jednoj od četiri vrste, značajke, greške, rizici ili dug, a raspodjela kapaciteta među njima je **igra s nultom sumom**.
- **Ne postoji univerzalno zdrava raspodjela**; ispravna mješavina ovisi o fazi proizvoda i treba biti namjeran, dogovoren cilj s poslovnim dionicima.
- Središnji vektor igranja ove teme je **retroaktivna klasifikacija**, tiho preimenovanje rada na dugu ili riziku u značajku naknadno; zaštitna ograda je klasifikacija pri unosu plus periodične revizije prema neovisnim dokazima.
- Pazite posebno na **obrazac tvornice značajki**, značajke koje dosljedno upijaju gotovo sav kapacitet, što izgladnjuje rad na dugu i riziku dok se ne pojavi kao kriza.
- Raspodjela toka najvrjednija je kao **trend**, a najveća korist dolazi od izravnog dijeljenja s poslovnim dionicima.

## Reference i dodatna literatura

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
