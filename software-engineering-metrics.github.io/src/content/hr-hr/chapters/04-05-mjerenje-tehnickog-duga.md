# 4.5 Mjerenje tehničkog duga

## Pregled i motivacija

**[Tehnički dug](https://en.wikipedia.org/wiki/Technical_debt)**, metafora koju je skovao Ward Cunningham, opisuje nakupljeni trošak prošlih prečaca, brzopletih odluka koje su nešto isporučile prije ali ostavile kodnu bazu težom za kasniju promjenu, na isti način na koji financijski dug dopušta da potrošite sada po cijenu kamata kasnije. Svaka kodna baza nosi nešto tehničkog duga, i to nije automatski neuspjeh; prava vrijednost metafore je što dug uokviruje kao upravljiv kompromis, a ne kao sramotnu tajnu ili neizbježan, trajni teret. Ova tema govori o tome da se taj kompromis učini vidljivim i upravljivim kroz mjerenje, umjesto da ostane nejasna, trajno deprioritizirana briga koju svaki inženjer osjeća ali nitko ne može djelovati na temelju dokaza.

Teme koje prethode ovoj, složenost (4.1), pokrivenost (4.2), churn i žarišta (4.3) i statička analiza (4.4), svaka izvlači jednu facetu tehničkog duga. Zadatak ove teme je sinteza: pretvaranje tih odvojenih signala, plus stavki koje se nikad ne pojave ni u jednom automatiziranom skeniranju (nedokumentiran arhitektonski prečac, namjerno odgođena migracija), u jedan prioritiziran, vidljiv backlog koji se pošteno natječe za ulaganje protiv rada na značajkama, umjesto gubljenja tog natjecanja po zadanom samo zato što nema pridruženu metriku ni zagovornika na sastancima planiranja.

Za velike timove neupravljan tehnički dug ukrštava se na način koji je istinski opasan i lako ga je podcijeniti: svaki novi prečac čini sljedeću promjenu malo težom, što stvara pritisak za još prečaca, što se dalje ukrštava. Poduzeća i vladine organizacije koje održavaju sustave kroz mnogo godina posebno su izložene tom efektu ukrštanja, a središnja preporuka ove teme, vidljiv, kvantificiran, prioritiziran backlog duga, je mehanizam koji organizaciji omogućuje da kompromis zaista upravlja namjerno umjesto da klizi u krizu.

## Ključna načela

- **Tehnički dug je namjerna metafora za upravljiv kompromis, a ne sramotna tajna.** Neki dug, preuzet svjesno, razumna je poslovna odluka.
- **Neizmjeren dug po zadanom gubi natjecanje za prioritet protiv rada na značajkama,** ne zato što je manje važan, nego zato što nema vidljivog zagovornika.
- **Kvantificirajte dug u terminima koje donositelji odluka mogu vagati: trošak popravka naspram troška nošenja.** Nejasna tvrdnja "kod je neuredan" rijetko se dobro natječe protiv konkretnog zahtjeva za značajkom.
- **Dug se ukrštava.** Svaki novi prečac čini buduće promjene malo težima, a taj učinak ubrzava ako se ostavi neupravljan.
- **Ne treba sav dug otplatiti.** Neki vrijedi nositi neodređeno ako trošak popravka premašuje trošak življenja s njim.

## Preporuke

### Izgradite vidljiv, jedinstven backlog tehničkog duga

Konsolidirajte signale iz ranijih tema ovog dijela, odstupanja složenosti, područja niske stope ubijanja mutanata, žarišta, neriješene nalaze statičke analize, uz stavke duga koje može prepoznati samo čovjek (arhitektonski prečac, odgođeno ažuriranje ovisnosti, nedokumentirano zaobilazno rješenje), u jedan vidljiv backlog, praćen s istom strogošću i vidljivošću kao backlog značajki. Dug koji živi samo u sjećanju pojedinih inženjera ili u raspršenim komentarima u kodu efektivno ne postoji za potrebe prioritizacije.

### Kvantificirajte trošak svake stavke duga i trošak njezina nošenja

Za svaku stavku procijenite dvije brojke: trošak popravka (inženjersko vrijeme, rizik samog popravka) i trošak nošenja nepopravljene (koliko sporije ide povezan rad, koliko dodatnog rizika grešaka nosi, koliko blokira drugi rad). To uokvirenje, posuđeno izravno iz logike same metafore financijskog duga, daje donositeljima odluka stvarnu osnovu za usporedbu s troškom i očekivanom vrijednošću rada na značajkama, umjesto apstraktne, nekvantificirane pritužbe.

### Prioritizirajte prema utjecaju, a ne starosti ili najglasnijem zagovorniku

Rangirajte stavke duga prema kombinaciji troška nošenja i učestalosti kojom se pogođeni kod dira (podaci o churnu iz teme 4.3 ovdje su izravno korisni): stavka u rijetko mijenjanom kutku kodne baze, koliko god neugodna, važi daleko manje od one koja stoji izravno na putu vašeg najaktivnijeg razvoja. Oduprite se prioritiziranju prema tome koja je stavka najduže na backlogu ili koji je inženjer najupornije zagovara, a nijedno od toga pouzdano ne korelira sa stvarnim poslovnim utjecajem.

### Dodijelite posvećen, zaštićen kapacitet za otklanjanje duga

Backlog duga koji se mora natjecati stavku po stavku protiv svakog dolaznog zahtjeva za značajkom u svakom ciklusu planiranja obično dosljedno gubi, jer rad na značajkama obično ima jasnijeg, neposrednijeg poslovnog zagovornika. Dodijelite zaštićen postotak inženjerskog kapaciteta, uobičajen obrazac je negdje između 10% i 20%, specifično za otklanjanje duga, odlučen unaprijed umjesto pregovaran iznova svaki sprint, da otplata duga bude stvar redovnog posla, a ne samo posljedica krize.

### Prihvatite dio duga kao trajan i recite to izričito

Ne pripada svaka stavka na aktivan plan otklanjanja. Gdje trošak popravka istinski premašuje trošak neodređenog nošenja stavke, posebno za kod u stabilnom, rijetko dirnutom sustavu koji će uskoro biti ukinut, dokumentirajte tu odluku izričito i premjestite stavku u namjerno deprioritiziranu kategoriju umjesto puštanja da neodređeno stoji na aktivnom backlogu gdje njezina stalna prisutnost tiho implicira rad koji se zapravo nikad neće dogoditi.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez formalnog praćenja duga | Bez opterećenja | Dug po zadanom gubi natjecanje za prioritet; ukrštava se nevidljivo |
| Neformalna, ad hoc svijest o dugu | Nisko opterećenje, neka vidljivost | Nedosljedno; oslanja se na pojedinačno sjećanje i zagovaranje |
| Formalan, kvantificiran backlog duga | Pošteno se natječe za ulaganje; omogućuje informirane kompromise | Traži stalno održavanje i disciplinu kvantifikacije |
| Zaštićen, posvećen kapacitet za otklanjanje | Osigurava da se otplata događa dosljedno, a ne samo reaktivno | Kratkoročno smanjuje kapacitet dostupan za rad na značajkama |

Središnja napetost je **pritisak neposredne isporuke naspram dugoročne održivosti**. Rad na značajkama gotovo uvijek ima jasnijeg, neposrednijeg poslovnog zagovornika od otklanjanja duga, što stvara strukturni pritisak da dug izgubi svaku pojedinačnu odluku o prioritizaciji čak i kad je njegov kumulativni trošak visok. Riješite napetost potpunim uklanjanjem otklanjanja duga iz natjecanja stavku po stavku kroz zaštićen, unaprijed dodijeljen kapacitet, da se kompromis odluči namjerno i unaprijed umjesto da se iznova raspravlja, i obično gubi, u svakom pojedinom ciklusu planiranja.

## Pitanja za raspravu s timom

1. **Imamo li jedinstven, vidljiv backlog tehničkog duga ili svijest o dugu većinom živi u glavama pojedinih inženjera?** Ako je iskren odgovor ovo drugo, to je pojedinačno najveći jaz koji ova tema preporučuje zatvoriti prvi.

2. **Možemo li za našu najvišu stavku duga navesti trošak popravka i trošak nošenja u terminima dovoljno specifičnim da ih pošteno usporedimo sa zahtjevom za značajkom?** Ako ne, uvježbajte tu kvantifikaciju zajedno kao grupnu vježbu koristeći stvarnu, trenutnu stavku.

3. **Koliki postotak našeg inženjerskog kapaciteta zaista ide na otklanjanje duga i je li taj postotak odlučen namjerno ili je jednostavno ono što preživi nakon što se dodijeli rad na značajkama?** Pogledajte svoje stvarne nedavne sprintove i izračunajte stvaran broj umjesto oslanjanja na dojam.

4. **Je li naš backlog duga prioritiziran prema istinskom poslovnom utjecaju ili prema stavci koja je najuporanije isticana ili tamo stoji najduže?** Unakrsno provjerite svoju trenutnu prioritizaciju prema podacima o churnu (tema 4.3) i vidite poklapaju li se.

5. **Koje bismo stavke duga trebali izričito prihvatiti kao trajne, umjesto puštanja da neodređeno stoje na aktivnom backlogu?** Prepoznajte barem jednu stvarnu stavku gdje trošak popravka istinski premašuje trošak nošenja i raspravite njezino premještanje u izričito deprioritiziran status.

6. **Kako se naš backlog duga promijenio tijekom zadnje godine, raste, smanjuje se ili stoji ravno, i odgovara li taj trend našoj intuiciji?** Pratite to kroz vrijeme umjesto da ikad gledate samo jednu snimku; trend je često informativniji od apsolutne veličine u bilo kojem trenutku.

## Pogled po sektorima

**Startup.** Namjeran, informiran dug često je razumna strategija u ovoj fazi: brza isporuka radi validacije hipoteze, s jasnim planom ponovnog posjeta specifičnim prečacima ako se proizvod potvrdi, legitiman je kompromis, a ne neuspjeh. Rizik je gubljenje traga o tome koji su prečaci bili namjerni i reverzibilni, a koji su tiho postali trajne, neispitane obveze kako kodna baza raste.

**Malo poduzeće.** Jednostavan, zajednički popis, čak i neformalan, koji imenuje vaše poznate prečace i njihov grubi trošak popravka obično je dovoljan na ovoj razini. Glavna disciplina vrijedna usvajanja je povremeni povratak na taj popis umjesto puštanja da se tiho nakuplja i postane nevidljiv kroz poznatost.

**Veliko poduzeće.** Zaštićen, unaprijed dodijeljen kapacitet za otklanjanje ovdje je najvažniji, jer natjecanje pojedinačne prioritizacije između duga i rada na značajkama pouzdano favorizira značajke kroz desetke timova istodobno bez strukturnog protuutega. Standardizirajte praksu kvantifikacije duga u cijeloj organizaciji da se stavke duga mogu pošteno uspoređivati kroz timove za odluke o ulaganju na razini portfelja.

**Vlada.** Dugovječni sustavi nakupljaju dug kroz godine ili desetljeća inkrementalnih, pojedinačno razumnih promjena zahtjeva, često bez ikakvog formalnog praćenja duga sve dok kriza ne prisili pitanje. Kvantificiran, vidljiv backlog duga istinski je uvjerljiv alat za opravdanje proračuna za modernizaciju nadzornim tijelima, jer nejasnu tvrdnju "sustav je star" pretvara u specifičan, ocijenjen argument za ulaganje.

## Primjeri

**Veliko poduzeće.** Platforma za naplatu jedne telekomunikacijske tvrtke nakupila je više od desetljeća neformalno priznatog ali nikad formalno praćenog tehničkog duga, uz inženjere koji su rutinski na retrospektivama govorili da je "mehanizam naplate zbrka" bez ikakvog daljnjeg postupanja. Novi direktor inženjerstva zahtijevao je da svaki tim izgradi kvantificiran backlog duga, procjenjujući trošak popravka i trošak nošenja svake stavke, i odredio fiksnih 15% inženjerskog kapaciteta za otklanjanje duga ubuduće. Unutar godine dana pet stavki najvećeg troška nošenja, koje čine mali dio ukupnog backloga po broju, bilo je riješeno, a stopa neuspjeha promjena (tema 2.10) za postavljanja povezana s naplatom mjerljivo se poboljšala, pokazujući nesrazmjeran utjecaj ciljanja stavki najvećeg troška nošenja prvo umjesto prolaska kroz backlog proizvoljnim redoslijedom.

**Vlada.** Osnovni sustav za obradu podataka jedne nacionalne statističke agencije, izvorno izgrađen više od dvadeset godina ranije, nikad nije imao formalnu procjenu duga unatoč raširenom neformalnom priznanju među osobljem da su značajni dijelovi krhki i slabo shvaćeni. Strukturirana procjena duga, koja je kombinirala nalaze statičke analize, podatke o žarištima i razgovore s nekoliko preostalih inženjera koji su razumjeli najstarije komponente, proizvela je kvantificiran, prioritiziran backlog koji je izravno poduprio višegodišnji zahtjev za proračun modernizacije. Presudno, procjena je također izričito identificirala nekoliko stabilnih, rijetko dirnutih naslijeđenih komponenti kao razumnih za ostaviti nepromijenjenima, izbjegavajući nepotrebno širok i skup prepis cijelog sustava u korist ciljanog ulaganja u specifična područja za koja su podaci pokazali da nose najviši stalni trošak.

## Poslovni argument: motivi, ROI i TCO

Povrat namjernog upravljanja tehničkim dugom je izbjegnut trošak ukrštanja: svaki neriješen prečac čini buduće promjene malo težima, a taj učinak ubrzava bez intervencije, na kraju proizvodeći kodnu bazu toliko krhku da čak i jednostavne promjene postaju spore i rizične. Gornji primjer telekomunikacijske tvrtke pokazuje povrat konkretno: ciljanje malog broja stavki najvećeg troška nošenja proizvelo je mjerljivo poboljšanje isporuke i kvalitete, nesrazmjerno skromnom dijelu ukupnog backloga koji su te stavke predstavljale.

Ukupni trošak vlasništva je zaštićen kapacitet dodijeljen otklanjanju, tipično 10% do 20% inženjerskog vremena, što je stvaran, vidljiv trošak koji se kratkoročno natječe s brzinom značajki. Taj je trošak vrijedan plaćanja jer alternativa, neupravljan, ukrštajući dug, na kraju košta daleko više u usporenoj isporuci i povišenim stopama grešaka kroz cijelu kodnu bazu, a ne samo u specifičnim stavkama ostavljenima nerješavanima.

## Anti-obrasci i zamke

- **Bez vidljivog, praćenog backloga duga:** dug po zadanom gubi natjecanje za prioritet i ukrštava se nevidljivo.
- **Nejasne, nekvantificirane tvrdnje o dugu:** rijetko se dobro natječu protiv konkretnih, kvantificiranih zahtjeva za značajkama u planiranju.
- **Prioritiziranje duga prema starosti ili glasnoći zagovaranja umjesto utjecaja:** pogrešno usmjerava ograničen kapacitet otklanjanja.
- **Bez zaštićenog kapaciteta za otklanjanje:** otplata duga događa se samo reaktivno, nakon krize, a ne kao rutinska, namjerna praksa.
- **Tretiranje sveg duga kao jednako vrijednog popravka:** troši trud na stavke niskog utjecaja dok stavke visokog troška nošenja ostaju nerješavane.
- **Puštanje duga da neodređeno stoji na aktivnom backlogu bez ikad odlučivanja da je trajan:** implicira budući rad koji se zapravo nikad neće dogoditi i zagušuje istinsku prioritizaciju.

## Model zrelosti

- **Razina 1, Pokretanje:** Tehnički dug raspravlja se neformalno, bez praćenog backloga i bez kvantifikacije; dosljedno gubi od rada na značajkama.
- **Razina 2, Razvoj:** Neki timovi prate dug neformalno, ali nema dosljedne kvantifikacije, vidljivosti među timovima ni zaštićenog kapaciteta za otklanjanje.
- **Razina 3, Standardizacija:** Vidljiv, kvantificiran backlog duga postoji u cijeloj organizaciji, uz dosljedno dodijeljen zaštićen kapacitet za otklanjanje.
- **Razina 4, Upravljanje:** Stavke duga prioritiziraju se prema izmjerenom utjecaju (trošak nošenja u kombinaciji s churnom), a trajno prihvaćen dug izričito je dokumentiran umjesto ostavljen dvosmislenim.
- **Razina 5, Orkestracija:** Organizacija može pokazati specifična, mjerljiva poboljšanja isporuke ili kvalitete praćena do ciljanog otklanjanja duga, a upravljanje dugom je rutinski, pouzdan ulaz u odluke o inženjerskom ulaganju uz rad na značajkama.

## Ideje za raspravu

1. Koja je naša pojedinačna stavka duga najvećeg troška nošenja upravo sada i bismo li je mogli kvantificirati?
2. Koliki postotak našeg kapaciteta danas zaista ide na otklanjanje duga?
3. Koju bismo stavku duga trebali izričito prihvatiti kao trajnu umjesto ostavljanja dvosmislene na našem backlogu?
4. Je li naš backlog duga porastao, smanjio se ili ostao ravan tijekom zadnje godine?
5. Što bi kvantificirana procjena duga otkrila što naša trenutna neformalna svijest propušta?

## Ključni zaključci

- Tehnički dug je **upravljiv kompromis, a ne sramotna tajna**; kvantificirajte ga umjesto ostavljanja kao nejasne, trajno deprioritizirane brige.
- **Kvantificirajte trošak popravka naspram troška nošenja** za svaku stavku da se pošteno natječe protiv rada na značajkama.
- **Prioritizirajte prema utjecaju** (trošak nošenja u kombinaciji s churnom), a ne prema starosti ili glasnoći zagovaranja.
- Dodijelite **zaštićen, posvećen kapacitet za otklanjanje**, odlučen unaprijed, jer dug inače pouzdano gubi natjecanje stavku po stavku protiv rada na značajkama.
- **Izričito prihvatite dio duga kao trajan** gdje trošak popravka premašuje trošak nošenja, umjesto ostavljanja dvosmislenog na aktivnom backlogu.

## Reference i dodatna literatura

- Cunningham, Ward, "The WyCash Portfolio Management System" (izvješće o iskustvu s OOPSLA, 1992): podrijetlo metafore tehničkog duga.
- *Managing Technical Debt: Reducing Friction in Software Development*, autori Philippe Kruchten, Robert Nord i Ipek Ozkaya (sveobuhvatna obrada mjerenja i upravljanja tehničkim dugom).
- *Refactoring: Improving the Design of Existing Code*, autor Martin Fowler (tehnike otklanjanja na koje se backlog duga u konačnici oslanja).
- *Your Code as a Crime Scene*, autor Adam Tornhill (analiza žarišta kao ulaz u prioritizaciju duga, tema 4.3).
