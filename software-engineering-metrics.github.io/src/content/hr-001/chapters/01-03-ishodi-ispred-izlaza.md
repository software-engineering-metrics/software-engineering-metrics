# 1.3 Ishodi ispred izlaza: odabir što mjeriti

## Pregled i motivacija

Svaka inženjerska metrika spada u jednu od tri kategorije, a njihovo miješanje drugi je najčešći način neuspjeha u ovoj knjizi, nakon potpunog ignoriranja [Goodhartova zakona](https://en.wikipedia.org/wiki/Goodhart%27s_law). **Ulazna metrika** mjeri uloženi trud: inženjerske sate, utrošene dolare, preuzete story pointe. **Izlazna metrika** mjeri što je sustav proizveo: isporučene značajke, spojene pull requestove, zatvorene tikete. **Metrika ishoda** mjeri promjenu koja je zaista bila važna: zadržani prihod, izbjegnute incidente, uštedjeno vrijeme korisnika. Timovi gravitiraju prema ulazima i izlazima jer ih je lako brojati i potpuno su u kontroli tima. Vrijednost gotovo uvijek živi u ishodima, koji se sporije pojavljuju, teže mjere i teže pripisuju radu bilo kojeg pojedinog tima.

Ova tema govori o namjernom opiranju toj gravitaciji. Nadzorna ploča izgrađena isključivo od ulaza i izlaza može izgledati impresivno zaposleno a ne proizvoditi nikakvu stvarnu vrijednost: tim može isporučiti desetke značajki koje nitko ne koristi, zatvoriti stotine tiketa koji se tjedan dana kasnije ponovno otvore ili pogoditi svaku procjenu story pointa dok stvarni ishodi proizvoda, zadržavanje, zadovoljstvo, prihod, ostaju ravni ili padaju. Ništa od te zaposlenosti ne pojavljuje se kao problem na nadzornoj ploči samo s izlazima, jer nadzorne ploče samo s izlazima nisu građene da to vide.

Na razini poduzeća i vlade ova razlika određuje može li vodstvo razlikovati tim koji je produktivan od tima koji je samo aktivan. Divizija može godinama objavljivati izvrsne izlazne brojeve, isporučene značajke, zatvorene sprintove, dok se ishod koji financijera ili zakonodavno tijelo zaista zanima, zadržani prihod, skraćena čekanja građana, tiho erodira ispod. "Isporučili smo plan" nije ista tvrdnja kao "plan je stvari učinio boljima", i samo skup metrika s težištem na ishodima može razlikovati ta dva.

## Ključna načela

- **Ulazi i izlazi su zamjene; ishodi su sama stvar.** Nagnite skup metrika prema ishodima gdje god ih možete doseći.
- **Lakoća mjerenja nije razlog za mjerenje nečega.** Najlakše za brojati obično su ulazi i izlazi, ne zato što su najvažniji, nego zato što ih je mehanički jednostavno zabilježiti.
- **Pripisivanje postaje teže kako se krećete prema ishodima.** Prihvatite taj kompromis namjerno umjesto povlačenja na izlaze jer je ishode teže pripisati.
- **Tim može kontrolirati svoje ulaze i izlaze, ali ishode samo utjecati.** Prema tome dizajnirajte odgovornost: držite timove odgovornima za ono što stvarno mogu kontrolirati, a ishode pratite kao zajedničke, međutimske signale.
- **Jedan ishod sjevernjača s malim skupom pokretača pobjeđuje zid pločica izlaza.** Pokrivenost treba proizlaziti iz strukture, a ne iz puke količine nadzorne ploče.

## Preporuke

### Klasificirajte svaku metriku prije nego je usvojite

Za svaku kandidatsku metriku pitajte u koju od tri kategorije spada. "Spojeni pull requestovi tjedno" je izlaz. "Postotak spojenih pull requestova koji su unutar tjedna uzrokovali produkcijski incident" bliži je ishodu jer mjeri posljedicu, a ne volumen. Ta klasifikacija traje trideset sekundi i treba biti obvezna prije dodavanja metrike na bilo koju nadzornu ploču tima ili organizacije, jer je to najbrži način da se uhvati nadzorna ploča koja se tiho puni lako prebrojivim izlazima dok vjeruje da mjeri vrijednost.

### Izgradite stablo metrika ispod jednog ishoda

Ne pratite ravnu listu. Rasporedite metrike kao **stablo metrika** (ponekad zvano KPI stablo): vršna metrika ishoda razbijena na pokretače koji je uzročno ili matematički hrane, sve do operativnih izlaznih i ulaznih mjera koje pojedini timovi zaista posjeduju. Kad se vršni ishod pomakne, stablo vam kaže koji niži pokretač istražiti, pretvarajući "broj je pao" u "ovaj specifični korak u cjevovodu je uzrok". Imenujte jednu **metriku sjevernjaču** na vrhu gdje god vaša domena podržava jednu: mjeru koja najbolje hvata isporučenu vrijednost, učestalost postavljanja uparenu sa stopom neuspjeha promjena za platformski tim ili tjedno aktivno korištenje ključne značajke za produktni tim.

### Dajte težinu ishodima u pregledu, ne samo na nadzornoj ploči

Stablo metrika dobro je onoliko koliko se dobro koristi u praksi. U pregledima sprinta, tromjesečnim poslovnim pregledima i ažuriranjima vodstva počnite brojem na razini ishoda i koristite izlazne i ulazne metrike ispod njega samo da objasnite pomak, a ne da ga zamijene. Tim koji izvještava "zatvorili smo 40 tiketa ovaj sprint" bez ikakvog konteksta ishoda nije vam rekao ništa o tome je li rad bio važan; tim koji izvještava "pobjegle greške pale su 30% i evo ulaganja u testiranje koje je to pokrenulo" rekao vam je nešto stvarno.

### Prihvatite sporiju povratnu informaciju za metrike ishoda i uparite ih s bržim vodećim pokazateljima

Metrike ishoda često kasne: potvrđuju rezultat nakon što je prošlo dovoljno vremena da budemo sigurni. Taj je zaostatak stvaran trošak jer odgađa učenje. Uparite svaku metriku ishoda s najmanje jednim vodećim pokazateljem, metrikom koja se pomiče ranije i predviđa ishod, da tim može upravljati prije nego sporiji, mjerodavni broj napokon stigne. Učestalost postavljanja vodeći je pokazatelj za ishode isporuke; rastući trend bijega grešaka vodeći je pokazatelj nadolazećeg ishoda pouzdanosti. Koristite vodeće pokazatelje za rano djelovanje, a metrike ishoda koje kasne za potvrdu da ste bili u pravu.

## Kompromisi: prednosti i nedostaci

| Kategorija | Prednosti | Nedostaci |
| --- | --- | --- |
| Ulazne metrike | Potpuno pod kontrolom tima, lako se broje | Najslabija veza sa stvarnom vrijednošću; lako ih je igrati volumenom |
| Izlazne metrike | Lako se broje, jasno vlasništvo, brza povratna informacija | Nagrađuju aktivnost umjesto utjecaja; mogu rasti dok vrijednost pada |
| Metrike ishoda | Izravno odražavaju što je važno; teško ih je jeftino igrati | Spore, bučne i teške za pripisivanje jednom timu |
| Struktura stabla metrika | Povezuje svakodnevni rad sa stratešku vrijednošću; pomaže dijagnozi | Zahtijeva stvarni analitički rad za ispravnu izgradnju i održavanje |

Središnja napetost je **kontrolabilnost naspram vrijednosti**. Ulazi i izlazi potpuno su pod kontrolom tima, što ih čini primamljivima za držanje timova odgovornima; ishodi nose vrijednost, ali su samo djelomično pod utjecajem bilo kojeg pojedinog tima, jer dobra značajka i dalje može propasti iz razloga potpuno izvan inženjerstva. Riješite to držeći timove odgovornima za ulaze i izlaze koje potpuno kontroliraju, dok ishode pratite kao zajedničke signale koje cijela organizacija zajedno posjeduje, povezane kroz izričito stablo metrika, umjesto da ostanu neobjašnjiv jaz između "odradili smo posao" i "je li pomoglo".

## Pitanja za raspravu s timom

1. **Je li svaka metrika na našoj trenutnoj nadzornoj ploči ulaz, izlaz ili ishod, i govori li ravnoteža među tri iskrenu priču?** Većina nadzornih ploča, iskreno revidirana, pokaže se gotovo isključivo ulazima i izlazima jer je to ono što alati prijavljuju po zadanom. Klasificirajte svaku pločicu i prebrojite podjelu; nadzorna ploča bez ijedne pločice ishoda mjeri aktivnost i predstavlja je kao učinak.

2. **Koja je naša jedna metrika ishoda sjevernjača i možemo li je kroz stablo metrika pratiti do nečega što svaki tim zaista posjeduje?** Bez te povezujuće strukture, pomaknut vršni broj ne daje trag gdje tražiti, a timovi ne vide kako se njihove svakodnevne izlazne metrike povezuju s bilo čim važnim. Donesite svoju trenutnu vršnu metriku, ako je imate, i pokušajte uživo izgraditi stablo.

3. **Gdje držimo tim odgovornim za ishod na koji može samo utjecati, a ne kontrolirati ga?** Ovo je čest izvor frustracije i tihog igranja, jer tim kažnjen za ishod oblikovan čimbenicima izvan njegove kontrole ima svaki poticaj da zaštiti sebe umjesto poboljšavanja stvarnog sustava. Prepoznajte ta neslaganja i ili prilagodite odgovornost ili dodajte nedostajuće poluge.

4. **Koji vodeći pokazatelj imamo za svaku od naših metrika ishoda koje kasne i koliko unaprijed ga predviđa?** Čisto zaostajući skup metrika znači da otkrivate da ste pogriješili tek kad je prekasno da jeftino promijenite kurs. Donesite svoje metrike ishoda i provjerite postoji li pravi vodeći pokazatelj za svaku, ili letite naslijepo između izvještajnih razdoblja.

5. **Koliko je onoga što slavimo na pregledima i retrospektivama izlaz ("isporučili smo X") naspram ishoda ("X je promijenio Y nabolje")?** Jezik kojim timovi slave rad s vremenom oblikuje za što optimiziraju, često više od nadzorne ploče. Poslušajte vlastite sastanke pregleda tijekom jednog sprinta i iskreno prebrojite podjelu.

6. **Kad bi se naše glavne izlazne metrike preko noći udvostručile, bi li se naše metrike ishoda nužno poboljšale ili bi mogle postati gore?** Ovaj misaoni pokus razotkriva izlazne metrike koje su se odvojile od ishoda kojima su trebale služiti, ili im se čak aktivno suprotstavljaju, poput volumena značajki koji povećava teret održavanja brže nego što povećava usvajanje.

## Pogled po sektorima

**Startup.** Odaberite jedan ishod, tipično zamjenu za to dobivaju li kupci i dalje vrijednost, poput tjednog zadržavanja ili aktivacije, i tretirajte ga kao sjevernjaču od prvog dana. Oduprite se privlačnosti ispraznih izlaznih metrika poput kumulativnog broja značajki, koje je primamljivo prijaviti ulagačima ali ne govore ništa o tome radi li proizvod nekome.

**Malo poduzeće.** Vaši postojeći alati, blagajna, služba podrške, analitika, obično već prijavljuju broj blizak ishodu, stopu ponovne kupnje, stopu ponovnog otvaranja tiketa. Koristite njih umjesto izgradnje prilagođene instrumentacije ishoda koju nemate kapaciteta održavati, i oduprite se iskušenju vraćanja na sirova brojanja aktivnosti samo zato što su zadani prikaz.

**Veliko poduzeće.** Dominantan način neuspjeha je portfelj timova od kojih svaki optimizira lokalne izlazne metrike koje se ne zbrajaju u nikakav koherentan organizacijski ishod. Namjerno izgradite stablo metrika, standardizirajte definicije ishoda kroz poslovne jedinice i zahtijevajte da svaka velika inicijativa navede hipotezu o ishodu prije financiranja, a ne samo plan izlaza.

**Vlada.** Nadzorna tijela i javnost sve su pismeniji u razlici između "isporučili opseg posla" i "poboljšali ishod", a izvješće samo s izlazima poziva upravo na takvu provjeru. Definirajte uspjeh kao ishod okrenut građanima (vrijeme čekanja, stopa pogrešaka, zadovoljstvo) gdje god je zakonski i praktično moguće, i budite izričiti kad je dostupna samo izlazna metrika i zašto.

## Primjeri

**Veliko poduzeće.** Inženjerska divizija logističke tvrtke dvije je godine izvještavala o stalno rastućem broju "isporučenih značajki po kvartalu" dok je ključna ocjena zadovoljstva kupaca tiho stagnirala. Novi potpredsjednik inženjerstva izgradio je stablo metrika s korijenom u stopi dostave na vrijeme, stvarnom poslovnom ishodu, razbijenu kroz vrijeme zadržavanja u čvorištu i uspjeh posljednje milje do izlaza na razini inženjerskih timova. Unutar jednog izvještajnog ciklusa postalo je jasno da nekoliko timova s visokim izlazom isporučuje značajke u područjima bez mjerljivog učinka na metriku sjevernjaču, i ulaganje se preusmjerilo na pokretače za koje je stablo pokazalo da zaista važe.

**Vlada.** Digitalni tim nacionalne zdravstvene službe izvještavao je o "isporučenim modulima prema opisu posla" za višegodišnji program modernizacije evidencije pacijenata. Nadzorni odbor postavio je drugačije pitanje: troše li kliničari manje vremena na administrativni unos podataka. Tim je naknadno dodao metriku ishoda, medijan minuta administrativnog vremena po susretu s pacijentom, i otkrio da su rani moduli zapravo povećali to vrijeme zbog trenja u tijeku rada, unatoč pogađanju svake isporučne prekretnice. Kasniji moduli redizajnirani su izravno oko metrike ishoda, a javno izvještavanje programa preselilo se s popisa isporuka na usporedbu ishoda prije i poslije.

## Poslovni argument: motivi, ROI i TCO

Povrat težine na ishodima je izbjegnuti otpad: organizacija koja može vidjeti, gotovo u stvarnom vremenu, da tok izlaza ne pomiče nijedan ishod može preusmjeriti to ulaganje prije nego se potroši cijeli proračunski ciklus otkrivajući to na teži način. Dominantan skriveni trošak u velikim inženjerskim organizacijama nije nedovoljno ulaganje, nego dobro izvršen rad koji nikad nije trebao biti financiran jer je bio odvojen od ikakvog stvarnog ishoda, a nadzorna ploča samo s izlazima uopće ne može vidjeti to odvajanje.

Ukupni trošak vlasništva mjerenja ishoda viši je od mjerenja izlaza, jer je ishode doista teže definirati, pripisati i instrumentirati, a izgradnja pravog stabla metrika traži namjeran analitički trud umjesto prihvaćanja onoga što alat izvozi po zadanom. Taj je trošak vrijedno platiti za svaku inicijativu iznad skromne veličine, jer alternativa, otkriti naknadno da godina pouzdano prijavljenog izlaza nije proizvela stvarnu vrijednost, košta daleko više od prethodne analize.

## Anti-obrasci i zamke

- **Nadzorna ploča koja je u cijelosti pločice izlaza:** mjeri aktivnost i predstavlja je kao učinak.
- **Držanje tima potpuno odgovornim za ishod koji ne može kontrolirati:** rađa frustraciju i poziva na igranje radi zaštite od nepravedne krivnje.
- **Nema vodećeg pokazatelja za ishod koji kasni:** tim saznaje da je pogriješio tek kad je preskupo popraviti.
- **Slavljenje jezika izlaza na pregledima uz tvrdnju da se cijene ishodi:** deklarirani prioritet i proživljeni poticaj se razilaze, a proživljeni poticaj pobjeđuje.
- **Ravna lista metrika bez strukture stabla:** pomaknut vršni broj ne daje trag gdje tražiti.
- **Tretiranje mjerenja ishoda kao pretežkog za pokušaj:** trajno vraća organizaciju na lako prebrojive ulaze i izlaze.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike su gotovo isključivo ulazi i izlazi; nitko ne može imenovati metrike ishoda organizacije niti ucrtati liniju do njih.
- **Razina 2, Razvoj:** Neki timovi neformalno su identificirali metrike ishoda, ali nema zajedničkog stabla metrika i dosljednih vodećih pokazatelja.
- **Razina 3, Standardizacija:** Dokumentirano stablo metrika povezuje zajednički ishod sjevernjaču s izlazima u vlasništvu timova, dosljedno primijenjeno kroz organizaciju.
- **Razina 4, Upravljanje:** Vodeći i zaostajući pokazatelji prate se i pregledavaju zajedno; timovi su odgovorni samo za ono što kontroliraju, a mjerenje ishoda aktivno je resursima podržano.
- **Razina 5, Orkestracija:** Mjerenje ishoda izravno je integrirano u odluke o financiranju i prioritetima; organizacija rutinski preusmjerava ulaganje od rada s visokim izlazom a niskim ishodom prije nego protekne cijeli proračunski ciklus.

## Ideje za raspravu

1. Imenujte najvažniju metriku ishoda naše organizacije. Može li se svi složiti oko nje?
2. Koje je naše najveće trenutno ulaganje u izlaz koje još ne možemo pratiti do ikakvog ishoda?
3. Gdje naša struktura odgovornosti kažnjava tim za ishod koji ne može kontrolirati?
4. Kako bi izgledala naša nadzorna ploča kad bismo izbrisali svaku čistu izlaznu pločicu?
5. Koliko nam trenutno treba da saznamo je li isporučena značajka zaista pomogla?

## Ključni zaključci

- Klasificirajte svaku metriku kao **ulaz, izlaz ili ishod** i namjerno nagnite skup prema ishodima.
- Izgradite **stablo metrika** ispod jedne **metrike sjevernjače** da pomaknut vršni broj upućuje na uzrok.
- Držite timove odgovornima za ono što **kontroliraju** (ulazi, izlazi); ishode pratite kao zajedničke signale na koje cijela organizacija zajedno utječe.
- Uparite svaku **metriku ishoda** koja kasni s bržim **vodećim pokazateljem** da možete upravljati prije nego spori broj potvrdi da ste pogriješili.
- Nadzorna ploča samo s izlazima mjeri aktivnost i naziva je učinkom; tretirajte to kao znak upozorenja, a ne utjehu.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (mjerenje isporuke temeljeno na ishodima).
- *Lean Analytics*, autori Alistair Croll i Benjamin Yoskovitz (One Metric That Matters i razlika ulaz/izlaz/ishod u kontekstu startupa).
- *Measure What Matters*, autor John Doerr (postavljanje ciljeva usmjereno na ishode i naglasak okvira OKR na rezultate umjesto aktivnosti).
- *The Lean Startup*, autor Eric Ries (djelotvorne naspram ispraznih metrika i validacija ishoda).
- *Key Performance Indicators*, autor David Parmenter (izgradnja KPI ili stabla metrika ispod mjere sjevernjače).
