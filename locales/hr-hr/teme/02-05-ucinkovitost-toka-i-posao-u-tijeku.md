# 2.5 Učinkovitost toka i posao u tijeku

## Pregled i motivacija

**Učinkovitost toka** (flow efficiency) je omjer aktivnog vremena i ukupnog vremena za komad posla: ako promjena deset sati aktivno biva kodirana, pregledana i testirana, ali ukupno devedeset sati stoji neaktivna u redovima tijekom cijelog svog putovanja, učinkovitost toka je 10%. Većina cjevovoda softverske isporuke, iskreno izmjerena, spušta se negdje između 10% i 25% učinkovitosti toka, što iznenađuje ljude koji očekuju da će dominirati trud. Dominantan trošak u većini sustava isporuke nije koliko dugo posao traje obaviti, nego koliko dugo posao čeka da bude započet.

**[Posao u tijeku](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) je broj stavki na kojima se u svakom trenutku aktivno radi, kroz tim ili sustav, ista veličina koju tema 2.4 zove "opterećenje toka". Neintuitivan nalaz iza ove teme, potkrijepljen desetljećima istraživanja u upravljanju operacijama i formaliziran za softversku isporuku kroz kanban i teoriju redova čekanja, jest da ograničavanje WIP-a obično *povećava* propusnost, a ne smanjuje je, jer manje posla u letu odjednom znači manje promjene konteksta, kraće redove i brže dovršavanje po stavci, iako se čini da bi istodobno raditi manje trebalo proizvesti manje ukupnog izlaza.

Za velike timove razumijevanje učinkovitosti toka preoblikuje gotovo svaki problem isporuke iz "ljudi trebaju raditi brže" u "posao treba manje čekati". Taj je pomak važan jer prvo uokvirenje poziva na pritisak na pojedince, upravo zamku na koju upozorava tema 2.6, dok drugo poziva na istraživanje strukture redova, kapaciteta pregleda i koliko se posla započinje istodobno, što je mjesto gdje obično živi stvarno, održivo poboljšanje. Poduzeća koja žongliraju mnogim istodobnim inicijativama kroz zajedničke timove posebno su sklona visokom WIP-u i niskoj učinkovitosti toka, jer započinjanje novog posla uvijek djeluje kao napredak čak i kad tiho usporava sve što je već u letu.

## Ključna načela

- **Vrijeme čekanja, a ne aktivni trud, dominira većinom cjevovoda isporuke.** Učinkovitost toka ispod 25% je tipična, a ne znak pokvarenog tima.
- **Ograničavanje posla u tijeku obično povećava propusnost**, a ne smanjuje je, smanjujući promjenu konteksta i skraćujući redove.
- **Započinjanje novog posla djeluje kao napredak; dovršavanje posla je ono što zaista isporučuje vrijednost.** To nije isto, a organizacije ih rutinski brkaju.
- **Visok WIP često je nevidljiv dok se ne izmjeri.** Tim može žonglirati daleko više istodobnog posla nego što bilo tko pojedinačno shvaća.
- **Ovo je metrika na razini sustava, a ne pojedinca.** Primjena ograničenja WIP-a za kažnjavanje pojedinaca pogrešno čita cijelu poantu tehnike.

## Preporuke

### Izmjerite učinkovitost toka prije pretpostavke da je trud usko grlo

Izračunajte omjer aktivnog vremena i ukupnog proteklog vremena za reprezentativni uzorak nedavnih promjena, koristeći podatke o fazama cycle timea iz teme 2.6. Većina timova koji ovo mjere prvi put iznenađena je koliko je broj nizak, i to je iznenađenje samo po sebi vrijedno: preusmjerava pažnju s "radite jače" na "smanjite čekanje u redovima", što je gotovo uvijek produktivnija poluga.

### Postavite izričito ograničenje posla u tijeku i vidljivo ga provodite

Ograničite broj stavki koje tim ili pojedinac može imati aktivno u tijeku odjednom, vidljivo na zajedničkoj ploči (fizička ili digitalna kanban ploča klasična je implementacija). Kad se dosegne ograničenje, sljedeća radnja tima je pomoći dovršiti nešto što je već u letu, a ne započeti nešto novo. Ta pojedinačna praksa, posuđena iz lean proizvodnje i formalizirana u kanbanu, jedno je od najdosljednije učinkovitih poboljšanja toka dostupnih softverskom timu, a gotovo ništa ne košta za implementaciju.

### Tretirajte ograničenje WIP-a kao ograničenje sustava, a ne pojedinačnu kvotu

Ograničenje WIP-a upravlja time koliko posla *sustav* (tim, zajednički red pregleda, zajedničko okruženje) ima u letu odjednom, a ne koliko ičega bilo koja osoba smije dotaknuti. Primjena ograničenja kao pojedinačne kvote učinka, "smijete imati samo dva otvorena tiketa", pogrešno primjenjuje tehniku i riskira upravo onu vrstu igranja na razini pojedinca na koju ova knjiga upozorava kroz cijelo vrijeme. Ograničenje postoji da zaštiti tok kroz cijeli sustav, a njegovo provođenje treba biti norma tima, a ne osobni strop.

### Istražite zašto posao stoji neaktivan, a ne samo koliko dugo

Kad analiza učinkovitosti toka otkrije dugo vrijeme čekanja, pitajte posebno zašto: čeka li posao jer recenzent nije dostupan, jer je zajedničko testno okruženje rezervirano, jer ovisnost o drugom timu još nije sletjela. Svaki od tih ima drugačiji popravak. Generička direktiva "smanjite vrijeme čekanja" bez ovog specifičnog istraživanja obično proizvodi generičke, neučinkovite odgovore.

### Pazite na vraćanje WIP-a nakon početnog poboljšanja

Timovi koji uspješno usvoje ograničenje WIP-a često vide da erodira kroz vrijeme kako se vraća pritisak za započinjanje novih inicijativa, "samo ovaj put, moramo započeti i ovu hitnu stvar". Tretirajte svaku iznimku od ograničenja WIP-a kao namjernu, vidljivu odluku s navedenim razlogom, a ne tihi, rutinski pregled, da disciplina ograničenja ne propadne natrag u prvobitno stanje.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez ograničenja WIP-a | Djeluje fleksibilno; bez trenja pri započinjanju novog posla | Promjena konteksta i redovi tiho usporavaju sve |
| Ograničenje WIP-a na razini tima | Mjerljivo poboljšava propusnost i učinkovitost toka | Traži disciplinu provođenja, osobito pod pritiskom roka |
| Pojedinačna kvota WIP-a | Jednostavna za iskazati | Pogrešno primjenjuje tehniku; riskira igranje pojedinaca |
| Strogo, nepopustljivo ograničenje WIP-a | Maksimalna korist za učinkovitost toka | Može djelovati kruto u istinski hitnim, iznimnim situacijama |

Središnja napetost je **fleksibilnost naspram toka**. Započinjanje novog posla kad god se čini hitnim djeluje odzivno, ali istraživanje učinkovitosti toka i WIP-a dosljedno pokazuje da ta fleksibilnost dolazi po cijenu brzog dovršavanja bilo čega, jer više istodobnog posla znači duže redove i više promjene konteksta za sve što je već u letu. Riješite napetost usvajanjem ograničenja WIP-a na razini tima kao zadanog, s namjernim, vidljivim i rijetkim postupkom iznimke za istinske hitne slučajeve, umjesto krutog pravila bez iznimaka ili neograničene, fleksibilne slobodne igre.

## Pitanja za raspravu s timom

1. **Kolika je naša stvarna učinkovitost toka, izmjerena iz stvarnih podataka o cycle timeu, i iznenađuje li nas taj broj?** Većina timova nikad nije izračunala ovo i pretpostavlja da je mnogo viša nego što se pokaže. Izvucite uzorak nedavnih promjena i iskreno izračunajte omjer prije raspravljanja o bilo čemu drugom u ovoj temi.

2. **Koliko posla u tijeku imamo upravo sada, kroz cijeli tim, i je li itko znao taj broj prije brojanja?** Visok WIP često je nevidljiv dok se izričito ne izmjeri, jer svaki pojedinac vidi samo svoj dio. Prebrojite sve što je trenutno u tijeku, uključujući posao koji danas nitko aktivno ne dira.

3. **Kad bismo usvojili ograničenje WIP-a, što bi se trebalo promijeniti u načinu na koji odgovaramo na novi hitan zahtjev?** Ovo pitanje otkriva stvarnu organizacijsku naviku, refleksno započinjanje novog posla, koju je ograničenje WIP-a dizajnirano prekinuti, i vrijedi ga raspraviti prije, a ne nakon pokušaja provođenja ograničenja.

4. **Kad posao stoji neaktivan u našem cjevovodu, koji je specifičan razlog i je li to svaki put isti razlog?** Generički osjećaj da "stvari čekaju okolo" manje je koristan od specifičnog, ponavljajućeg uzroka: nedostupan recenzent, rezervirano zajedničko okruženje, međutimska ovisnost. Imenujte stvarni obrazac iz stvarnih nedavnih primjera.

5. **Jesmo li ikad usvojili ograničenje WIP-a i potom gledali kako tiho erodira kroz iznimke?** Ovo je izuzetno često i vrijedi ga iskreno raspraviti: koji je pritisak uzrokovao prvu iznimku i jesu li iznimke postale nova norma bez da je itko to izričito odlučio.

6. **Bi li ograničenje WIP-a u našem kontekstu trebalo primijeniti na razini pojedinca, tima ili zajedničkog resursa (poput reda pregleda ili testnog okruženja)?** Različita uska grla traže ograničenja na različitim razinama, a primjena ograničenja na pogrešnoj razini, pojedinačne kvote umjesto ograničenja zajedničkog reda, može pogrešno primijeniti cijelu tehniku.

## Pogled po sektorima

**Startup.** Uz malo ljudi, WIP je često prirodno nizak jednostavno jer nema dovoljno inženjera da istodobno započnu mnogo posla. Rizik je suprotan: osnivač ili vodeći inženjer osobno žonglira daleko više istodobnih inicijativa nego što shvaća, što vrijedi izmjeriti čak i bez formalnih kanban alata.

**Malo poduzeće.** Jednostavna vidljiva ploča, fizička ili osnovni digitalni alat, s izričitim ograničenjem stupca dovoljna je da se dobije većina koristi bez ulaganja u sofisticirane alate za metrike toka. Počnite s velikodušnim ograničenjem i postupno ga pooštravajte kako se tim navikava na disciplinu.

**Veliko poduzeće.** Visok WIP ovdje je posebno čest i posebno skup, jer mnoge istodobne strateške inicijative natječu se za isti zajednički inženjerski kapacitet, a započinjanje nove uvijek izgleda kao napredak onome tko ju je sponzorirao. Učinite WIP vidljivim na razini portfelja, a ne samo tima, da vodstvo može vidjeti cijenu započinjanja još jedne inicijative prije dovršavanja trenutnih.

**Vlada.** Višegodišnji programi često nakupljaju golem implicitni WIP kroz mnoge radne tokove, svaki pojedinačno opravdan, bez vidljivosti ukupnog iznosa na razini organizacije. Uvođenje vidljivosti WIP-a na razini portfelja, čak i neformalno, često je najuvjerljiviji pojedinačni argument za redoslijed posla umjesto paralelnog vođenja svega, jer se trošak učinkovitosti toka zbog visokog WIP-a vidljivo ukrštava nakon što se izmjeri.

## Primjeri

**Veliko poduzeće.** Platformski tim financijske tvrtke žonglirao je osamnaest istodobnih inicijativa s samo dvanaest inženjera, omjer WIP-a i kapaciteta koji nitko zapravo nije izračunao dok novi direktor inženjerstva nije zatražio izravno. Učinkovitost toka kroz rad tima mjerila je ispod 12%. Tim je usvojio izričito ograničenje WIP-a od jedne aktivne inicijative na dva inženjera, namjerno pauzirajući nekoliko inicijativa nižeg prioriteta umjesto nastavka tankog rasipanja kapaciteta. Propusnost, mjerena kao inicijative istinski dovršene po kvartalu, više nego se udvostručila unutar dva kvartala, iako je tim vidljivo "radio manje" u svakom trenutku.

**Vlada.** Program digitalne transformacije nacionalne agencije za infrastrukturu nakupio je više od četrdeset istodobnih radnih tokova kroz svoj portfelj, svaki sa svojim sponzorom i svojim opravdanjem, bez jedinstvenog pogleda na ukupan posao u tijeku. Pregled učinkovitosti toka na razini programa pokazao je da medijani radni tok provodi manje od 15% proteklog vremena u aktivnom razvoju, a ostatak čeka zajedničke resurse: mali središnji tim za pregled arhitekture, zajedničko testno okruženje i međuagencijsko odobrenje. Program je uveo izričita ograničenja WIP-a na razini portfelja, poredajući radne tokove umjesto vođenja svih četrdeset paralelno, a vlastito praćenje agencije pokazalo je mjerljivo brže dovršavanje za radne tokove koji su ostali aktivni, čak i dok je ukupan broj istodobno pokrenutih naglo pao.

## Poslovni argument: motivi, ROI i TCO

Povrat namjernog upravljanja učinkovitošću toka i WIP-om je neintuitivan ali dobro dokumentiran: propusnost obično raste, a ne pada, kad organizacija radi manje odjednom, jer manje promjene konteksta i kraći redovi znače da svaki pojedini komad posla brže završava. Gornji primjer financijske tvrtke, udvostručena propusnost od namjernog smanjenja istodobnog posla, čest je obrazac nakon što organizacije zaista izmjere i djeluju na učinkovitost toka umjesto pretpostavke da više paralelnog posla uvijek znači više napretka.

Ukupni trošak usvajanja ove discipline uglavnom je organizacijski, a ne tehnički: vidljiva ploča, dogovoreno ograničenje WIP-a i disciplina da se kaže ne započinjanju novog posla kad se dosegne ograničenje. Tu je disciplinu teže održavati nego usvojiti, zbog čega je gornja preporuka "pazite na vraćanje WIP-a" jednako važna kao i samo početno usvajanje.

## Anti-obrasci i zamke

- **Pretpostavka da aktivni trud dominira vremenom isporuke bez mjerenja učinkovitosti toka:** obično pogrešno, a preusmjerava trud poboljšanja na pogrešnu polugu.
- **Primjena ograničenja WIP-a kao pojedinačne kvote umjesto ograničenja sustava:** pogrešno primjenjuje tehniku i riskira igranje pojedinaca.
- **Refleksno započinjanje novog posla jer djeluje kao napredak:** temeljna navika koju učinkovitost toka i ograničenja WIP-a trebaju prekinuti.
- **Puštanje da iznimke od ograničenja WIP-a postanu rutinske i nevidljive:** erodira disciplinu natrag u prvobitno stanje bez da je itko to namjerno odlučio.
- **Mjerenje WIP-a samo na razini tima, propuštajući preopterećenje na razini portfelja:** često u velikim organizacijama koje vode mnoge istodobne strateške inicijative.
- **Tretiranje niskog broja učinkovitosti toka kao znaka lošeg tima:** tipičan je za većinu cjevovoda isporuke i polazna je točka za istraživanje, a ne presuda.

## Model zrelosti

- **Razina 1, Pokretanje:** Posao u tijeku se ne prati; timovi refleksno započinju novi posao bez vidljivosti ukupnog istodobnog opterećenja.
- **Razina 2, Razvoj:** Neki timovi koriste neformalnu ploču, ali ograničenja WIP-a ne provode se dosljedno, a učinkovitost toka nikad se ne računa.
- **Razina 3, Standardizacija:** Timovi imaju izričita, vidljiva ograničenja WIP-a na razini sustava, a učinkovitost toka mjeri se periodično iz stvarnih podataka o cycle timeu.
- **Razina 4, Upravljanje:** Iznimke od ograničenja WIP-a prate se kao namjerne, vidljive odluke; učinkovitost toka prati se zbog erozije kroz vrijeme i istražuje kad padne.
- **Razina 5, Orkestracija:** WIP je vidljiv i upravljan na razini portfelja, a ne samo tima, a organizacija može pokazati specifična poboljšanja propusnosti koja su proizašla iz namjernog smanjenja istodobnog posla.

## Ideje za raspravu

1. Kolika je naša stvarna učinkovitost toka, iskreno izračunata iz stvarnih podataka?
2. Koliko posla u tijeku trenutno imamo što nitko nije prebrojao prije ove rasprave?
3. Čemu bismo trebali reći ne da provedemo pravo ograničenje WIP-a?
4. Koji je najčešći pojedinačni razlog zašto posao stoji neaktivan u našem cjevovodu?
5. Gdje je u našoj organizaciji WIP na razini portfelja nevidljiv i vjerojatno previsok?

## Ključni zaključci

- **Učinkovitost toka**, omjer aktivnog vremena i ukupnog vremena, tipično je ispod 25% u stvarnim cjevovodima isporuke; dominira vrijeme čekanja, a ne trud.
- **Ograničavanje posla u tijeku obično povećava propusnost**, a ne smanjuje je, smanjujući promjenu konteksta i skraćujući redove.
- Primijenite **ograničenje WIP-a kao ograničenje sustava**, nikad kao pojedinačnu kvotu.
- Istražite **specifičan razlog** zašto posao stoji neaktivan umjesto izdavanja generičke direktive "smanjite vrijeme čekanja".
- Pazite da ograničenja WIP-a **ne erodiraju kroz rutinske iznimke**; tretirajte svaku iznimku kao namjernu, vidljivu odluku.
- Tema 2.4 ovu veličinu naziva **opterećenje toka**, a tema 2.7 formalizira odnos kao Littleov zakon: posao u tijeku jednak je stopi dolaska puta cycle time, za svaki stabilni red.

## Reference i dodatna literatura

- *The Principles of Product Development Flow*, autor Donald G. Reinertsen (teorija redova čekanja, veličina serije i ograničenja WIP-a u razvoju proizvoda).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, autor David J. Anderson (temeljni tekst o ograničenjima WIP-a i toku za softverske timove).
- *Actionable Agile Metrics for Predictability*, autor Daniel S. Vacanti (mjerenje učinkovitosti toka i prognoziranje temeljeno na toku).
- *The Goal*, autor Eliyahu M. Goldratt (teorija ograničenja i neintuitivan odnos između lokalne zauzetosti i propusnosti sustava).
