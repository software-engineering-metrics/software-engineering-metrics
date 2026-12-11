# 2.9 Metrike pull requesta i pregleda koda

## Pregled i motivacija

[Pregled koda](https://en.wikipedia.org/wiki/Code_review) obično je pojedinačno najveći doprinositelj vremena čekanja unutar razlaganja cycle timea iz teme 2.6, a ujedno je i faza koju tim najizravnije može sam poboljšati, za razliku od zajedničkog platformskog uskog grla ili vanjske ovisnosti. Ova tema pokriva specifične metrike koje žive unutar faze pregleda: vrijeme do prvog pregleda, veličinu pull requesta, broj iteracija pregleda i raspodjelu opterećenja recenzenata, te kako ih koristiti za poboljšanje brzine pregleda bez žrtvovanja stvarne koristi kvalitete koju pregled treba pružiti.

Rizik na koji je ova tema najpažljivija je onaj koji ova knjiga još nije izravno pokrila: optimiziranje brzine pregleda može tiho nagristi kvalitetu pregleda ako se provodi nepažljivo. Tim koji prepolovi vrijeme do prvog pregleda odobravanjem svega bez pogleda poboljšao je metriku dok je uništio stvarnu vrijednost prakse. Svaka preporuka u ovoj temi napisana je imajući taj kompromis na umu, jer su metrike pull requesta među najlakšima u ovoj knjizi za igranje na način koji izgleda dobro na nadzornoj ploči dok kodnu bazu mjerljivo pogoršava.

Za velike timove metrike pregleda otkrivaju probleme raspodjele opterećenja koji su inače nevidljivi: mali broj starijih inženjera apsorbira nesrazmjeran udio opterećenja pregleda, specifičan tim ili područje kodne baze u kojem pregledi dosljedno zastaju ili obrazac prevelikih pull requestova zbog kojih je temeljit pregled praktički nemoguć bez obzira na marljivost recenzenta. Ti se obrasci ukrštaju na velikom mjerilu daleko više nego u malom timu, gdje svi mogu izravno vidjeti neravnotežu bez potrebe da je metrika izvuče.

## Ključna načela

- **Vrijeme do prvog pregleda obično je najveća poluga, a ne sama temeljitost pregleda.** Većina kašnjenja dolazi od pull requesta koji čeka da ga netko pogleda, a ne od razgovora o pregledu koji dugo traje kad počne.
- **Manji pull requestovi pregledavaju se brže i temeljitije, a ne samo brže.** Veličina je točka poluge i za brzinu i za kvalitetu istodobno.
- **Brzina i kvaliteta pregleda nisu automatski u napetosti, ali se mogu nepažljivo zamijeniti jedna za drugu.** Izričito se zaštitite od te zamjene.
- **Neravnoteža opterećenja recenzenata je česta i obično nevidljiva bez metrike.** Mali broj ljudi često apsorbira nesrazmjeran udio.
- **Ove metrike izložene su riziku igranja pečatiranjem.** Brzo odobrenje bez stvarnog nadzora poništava cijelu svrhu pregleda.

## Preporuke

### Pratite vrijeme do prvog pregleda kao primarnu metriku brzine

Izmjerite interval od otvaranja pull requesta do prvog sadržajnog komentara ili odobrenja recenzenta, automatski instrumentiran iz vaše platforme za kontrolu verzija. To je obično dominantan doprinositelj vremena čekanja unutar faze pregleda (tema 2.5, tema 2.6), a njegovo poboljšanje, jasnijim normama dodjele pregleda, praksama obavještavanja ili posvećenim blokovima vremena za pregled, obično proizvodi najveće pojedinačno poboljšanje ukupnog cycle timea dostupno timu.

### Pratite veličinu pull requesta i aktivno poticite manje promjene

Mjerite promijenjene retke ili dotaknute datoteke po pull requestu i trajno veliku medijansku veličinu tretirajte kao signal vrijedan izravnog rješavanja. Manji pull requestovi pregledavaju se brže, temeljitije (recenzent zaista može držati cijelu promjenu u glavi) i lakše ih je poništiti ako nešto pođe po zlu, što se izravno vraća na načelo veličine serije iza učestalosti postavljanja u temi 2.10. Poticite dijeljenje velikih promjena u niz manjih, neovisno pregledivih pull requestova kad god rad to dopušta.

### Izričito nadzirite raspodjelu opterećenja recenzenata

Pratite broj dovršenih pregleda po osobi kroz klizni prozor i posebno pazite na mali broj ljudi koji apsorbira nesrazmjeran udio. Taj je obrazac čest, često pada na najstarije ili najpouzdanije inženjere i stvara i usko grlo (njihova dostupnost ograničava propusnost pregleda cijelog tima) i rizik izgaranja (tema 3.2 pokriva metrike dobrobiti dublje). Rotirajte odgovornost za pregled namjerno umjesto da se po zadanom koncentrira oko onoga tko najbrže odgovara.

### Izričito se zaštitite od rizika igranja pečatiranjem

Uparite vrijeme do prvog pregleda s signalom kvalitete: stopom grešaka ili incidenata koji se mogu pratiti do promjena odobrenih bez ijednog komentara pregleda, ili stopom ispravaka nakon spajanja potrebnih za nedavno pregledani kod. Tim koji poboljša brzinu pregleda odobravanjem bez stvarnog nadzora trebao bi vidjeti kako se ova zaštitna ograda pogoršava, što je upravo načelo uparivanja iz teme 1.2 primijenjeno na ovu specifičnu obitelj metrika. Nikad ne jurite brzinu pregleda bez ove protumetrike na vidiku.

### Koristite broj iteracija pregleda za uočavanje trenja, a ne za prosuđivanje pojedinaca

Broj krugova pregleda kroz koje pull request prođe prije spajanja može signalizirati stvarno trenje, nejasne zahtjeve, neslaganje oko pristupa, nedosljedna očekivanja stila, vrijedno istraživanja na razini procesa. Izbjegavajte korištenje tog broja za izravno prosuđivanje pojedinih autora ili recenzenata; visok broj iteracija češće je signal sustava ili komunikacije nego osobni, a tretiranje kao pojedinačne ocjene riskira upravo evaluacijski zanos protiv kojeg upozorava tema 1.1.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Optimiziranje isključivo za vrijeme do prvog pregleda | Brz, jasan signal, lako instrumentirati | Može poticati površan pregled pečatiranjem ako nije zaštićen |
| Optimiziranje isključivo za smanjenje veličine pull requesta | Istodobno poboljšava brzinu i temeljitost | Ne dijeli se sav rad čisto na male priraste |
| Ravnomjerna rotacija opterećenja pregleda | Smanjuje usko grlo i rizik izgaranja | Može usporiti pregled specijaliziranog koda koji je težak za pregled i traži specifičnu stručnost |
| Koncentriranje pregleda među starijim inženjerima | Duboka stručnost u domeni primijenjena dosljedno | Stvara usko grlo i rizik izgaranja kroz vrijeme |

Središnja napetost je **brzina naspram dubine nadzora**. Svaka tehnika u ovoj temi za ubrzavanje pregleda, brži prvi odgovor, manji pull requestovi, raspodijeljenije opterećenje recenzenata, nosi neki rizik zamjene stvarnog nadzora ako se provodi bez zaštitne ograde kvalitete koju ova tema preporučuje. Riješite napetost uparivanjem svake metrike brzine sa signalom kvalitete, praćenim kroz isto razdoblje, da tim može razlikovati istinsko poboljšanje procesa od tiho nagrizajućeg standarda pregleda.

## Pitanja za raspravu s timom

1. **Koje je naše stvarno vrijeme do prvog pregleda i koliko našeg ukupnog cycle timea troši faza pregleda?** Izvucite stvaran broj umjesto oslanjanja na dojam; vrijeme čekanja pregleda često je veće nego što timovi pretpostavljaju, upravo jer je lako podcijeniti vrijeme provedeno u čekanju umjesto aktivnog rada.

2. **Kolika je naša medijanska veličina pull requesta i koliko bi se naše kašnjenje pregleda smanjilo kad bi ta veličina pala?** Veliki pull requestovi sporiji su za pregled i vjerojatnije dobivaju površan pregled jednostavno jer recenzent ne može držati cijelu stvar u glavi odjednom. Pogledajte svoju stvarnu raspodjelu veličina, a ne samo medijan.

3. **Je li opterećenje pregleda koncentrirano među malim brojem ljudi i što bi se dogodilo s našom propusnošću pregleda kad bi jedan od njih bio nedostupan dva tjedna?** Ovo pitanje otkriva i rizik uskog grla i rizik izgaranja istodobno. Izvucite stvarne podatke o opterećenju recenzenata umjesto oslanjanja na dojam.

4. **Jesmo li ikad poboljšali metriku brzine pregleda na način koji je, retrospektivno, smanjio stvaran nadzor?** Budite iskreni; to je upravo rizik pečatiranja koji ova tema imenuje i lako je kliznuti u njega bez ikakve namjerne odluke.

5. **Što visok broj iteracija pregleda obično signalizira u našem timu: stvarno neslaganje, nejasne zahtjeve ili nedosljedna očekivanja stila?** Pogledajte uzorak pull requestova s neobično visokim brojem iteracija i dijagnosticirajte stvarni obrazac, umjesto pretpostavke da loše govori o autoru ili recenzentu.

6. **Imamo li zaštitnu ogradu kvalitete uparenu s našim metrikama brzine pregleda ili pratimo brzinu izolirano?** Ako je iskren odgovor da takva ograda ne postoji, taj jaz vrijedi zatvoriti prije daljnjeg guranja brzine pregleda, prema načelu uparivanja iz teme 1.2.

## Pogled po sektorima

**Startup.** Pregled je s malim timom često brz po zadanom, ponekad gotovo prebrz, pregled jednog odobravatelja s minimalnim nadzorom jer svi vjeruju svima. Rizik na koji treba paziti kako tim raste je da kvaliteta pregleda ne raste uz veličinu tima, jer neformalno povjerenje koje je radilo za pet inženjera ne radi automatski za pedeset.

**Malo poduzeće.** Većina platformi za kontrolu verzija izvješćuje statistike vremena do spajanja i broja pregleda odmah po instalaciji; koristite njih umjesto izgradnje prilagođene instrumentacije. Glavna disciplina vrijedna usvajanja je jednostavno primijetiti je li se opterećenje pregleda tiho koncentriralo na jednu ili dvije osobe kako je tim rastao.

**Veliko poduzeće.** Neravnoteža opterećenja recenzenata i uska grla specijaliziranog znanja ovdje su posebno česta, gdje duboka stručnost u domeni kritičnog sustava može koncentrirati odgovornost za pregled na malu skupinu bez obzira na veličinu tima. Uložite u namjerno dijeljenje znanja i rotaciju pregleda da raširite stručnost, smanjujući i usko grlo i rizik faktora autobusa (bus factor) da stručnost živi u premalo ljudi.

**Vlada.** Procesi pregleda ovdje često nose težinu usklađenosti uz ciljeve kvalitete, što može po dizajnu činiti pull requestove većima a preglede sporijima. Gdje stvarni zahtjevi usklađenosti traže temeljit pregled, usmjerite trud poboljšanja na smanjenje vremena čekanja (brža dodjela pregleda, jasnije trijažiranje) umjesto kompromitiranja stvarne dubine pregleda, i izričito dokumentirajte kompromis ako nadzor mora ostati težak iz regulatornih razloga.

## Primjeri

**Veliko poduzeće.** Inženjerska organizacija jedne tvrtke za kibernetičku sigurnost otkrila je da šačica glavnih inženjera dovršava više od 40% svih pregleda koda kroz organizaciju od dvjesto ljudi, neravnotežu koju nitko nije izravno izmjerio dok se nisu izvukli podaci o opterećenju recenzenata. Ta je koncentracija bila i usko grlo, jer je dostupnost tih inženjera ograničavala propusnost pregleda cijele organizacije, i rizik izgaranja zasebno označen anketom o angažmanu (tema 3.2). Organizacija je uvela strukturirani program rotacije pregleda uz ciljane sesije dijeljenja znanja, a unutar dva kvartala opterećenje pregleda raširilo se na mnogo širu skupinu, uz vrijeme do prvog pregleda koje se poboljšalo kao izravna nuspojava smanjenog uskog grla.

**Vlada.** Inženjerski tim porezne uprave, pod pritiskom da poboljša brzinu isporuke, postavio je cilj prepolovljenja vremena do prvog pregleda. Unutar jednog kvartala cilj je postignut, ali naknadna revizija kvalitete pronašla je oštar porast pull requestova za ispravak grešaka nakon spajanja, koncentriranih u promjenama odobrenima jednim, kratkim komentarom. Popravak tima uparivao je cilj brzine s izričitom zaštitnom ogradom kvalitete, stopom ispravaka nakon spajanja potrebnih unutar dva tjedna od pregleda, i ponovno je obučio tim što sadržajan pregled zapravo traži, vraćajući stvarni nadzor uz zadržavanje većine poboljšanja brzine koje je došlo iz bolje dodjele pregleda i manjih veličina pull requestova.

## Poslovni argument: motivi, ROI i TCO

Povrat dobro upravljanih metrika pregleda je brža isporuka bez žrtvovanja kvalitete, što je rijetka kombinacija: većina poboljšanja isporuke negdje mijenja brzinu za rizik, ali poboljšanja u fazi pregleda, manji pull requestovi, bolja raspodjela opterećenja, brži prvi odgovor, istinski poboljšavaju oboje istodobno kad se provode sa zaštitnom ogradom kvalitete koju ova tema preporučuje. Gornji primjer tvrtke za kibernetičku sigurnost je tipičan: popravljanje uskog grla poboljšalo je brzinu dok je temeljna kvaliteta pregleda, ako išta, porasla kako se stručnost šire raširila.

Ukupni trošak vlasništva je nizak: većina ovih metrika dolazi izravno iz postojećih podataka platforme za kontrolu verzija uz minimalnu dodatnu instrumentaciju, a procesne promjene prema kojima upućuju, rotacija pregleda, poticanje manjih pull requestova, koštaju uglavnom disciplinu, a ne ulaganje u alate.

## Anti-obrasci i zamke

- **Optimiziranje vremena do prvog pregleda bez uparene zaštitne ograde kvalitete:** poziva na odobravanje pečatiranjem koje poništava svrhu pregleda.
- **Ignoriranje koncentracije opterećenja recenzenata:** stvara i usko grlo i rizik izgaranja koji ostaju nevidljivi dok se ne izmjere.
- **Tretiranje broja iteracija pregleda kao pojedinačne ocjene:** češće je signal sustava ili komunikacije nego osobni.
- **Prihvaćanje trajno velikih pull requestova kao neizbježnih:** većina velikih promjena može se podijeliti dalje nego što timovi isprva pretpostavljaju.
- **Primjena jedinstvene dubine pregleda bez obzira na rizik promjene:** troši nadzor na promjene niskog rizika dok potencijalno nedovoljno nadzire promjene visokog rizika.
- **Mjerenje brzine pregleda bez ikad provjere je li stvarni nadzor opao uz nju:** najčešći način na koji se ova obitelj metrika nenamjerno igra.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike pregleda se ne prate; raspodjela opterećenja pregleda i veličina pull requesta nevidljivi su.
- **Razina 2, Razvoj:** Neki podaci o brzini pregleda postoje iz zadanih postavki platforme, ali nema zaštitne ograde kvalitete ni aktivnog upravljanja opterećenjem recenzenata.
- **Razina 3, Standardizacija:** Vrijeme do prvog pregleda, veličina pull requesta i opterećenje recenzenata prate se dosljedno, uz izričitu zaštitnu ogradu kvalitete uparenu s poboljšanjima brzine.
- **Razina 4, Upravljanje:** Opterećenje recenzenata aktivno se ponovno uravnotežuje rotacijom i dijeljenjem znanja; obrasci broja iteracija istražuju se na razini procesa, a ne pojedinca.
- **Razina 5, Orkestracija:** Metrike faze pregleda izravno informiraju ulaganje u proces, a organizacija može pokazati istodobno poboljšanje i brzine pregleda i ishoda kvalitete povezanih s pregledom kroz dulje razdoblje.

## Ideje za raspravu

1. Koje je naše trenutno medijansko vrijeme do prvog pregleda i kamo to vrijeme zapravo odlazi?
2. Je li naše opterećenje pregleda koncentrirano na mali broj ljudi i koji je rizik ako je jedan nedostupan?
3. Jesmo li ikad poboljšali brzinu pregleda na račun stvarnog nadzora, čak i nenamjerno?
4. Kolika je naša medijanska veličina pull requesta i koliko manje bi većina promjena realno mogla biti?
5. Tretiramo li visok broj iteracija pregleda kao signal sustava ili prosudbu o pojedincu?

## Ključni zaključci

- **Vrijeme do prvog pregleda** obično je najveća pojedinačna poluga unutar faze pregleda, više od same duljine razgovora o pregledu.
- **Manji pull requestovi** istodobno poboljšavaju i brzinu i temeljitost pregleda.
- **Neravnoteža opterećenja recenzenata** je česta i obično nevidljiva bez izravnog mjerenja; stvara i usko grlo i rizik izgaranja.
- Uparite svaku metriku brzine pregleda s izričitom **zaštitnom ogradom kvalitete** da uhvatite rizik igranja pečatiranjem kojem je ova obitelj metrika posebno sklona.
- Koristite **broj iteracija pregleda** za dijagnosticiranje trenja na razini sustava, a ne za prosuđivanje pojedinih autora ili recenzenata.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (prakse pregleda koda i njihov odnos prema učinku isporuke).
- Istraživanje *Modern Code Review*, autori Alberto Bacchelli i Christian Bird (empirijska studija praksi pregleda koda na velikom mjerilu).
- *Peer Reviews in Software: A Practical Guide*, autor Karl E. Wiegers (dizajn procesa pregleda i njegovi kompromisi).
- *The Principles of Product Development Flow*, autor Donald G. Reinertsen (zaključivanje o veličini serije primijenjeno na određivanje veličine pull requesta).
