# 2.6 Cycle time i njegove komponente

## Pregled i motivacija

**Cycle time** je unutarnje razlaganje vremena toka promjene (tema 2.4) na njegove sastavne inženjerske faze: vrijeme kodiranja, vrijeme pregleda, vrijeme testiranja i vrijeme postavljanja, ponekad dodatno podijeljeno na vrijeme preuzimanja (koliko promjena čeka prije nego itko počne raditi na njoj) i aktivno vrijeme (koliko traje kad netko počne). Dok vam vrijeme toka daje jedan broj o tome koliko promjena traje od početka do kraja kroz cijeli tok vrijednosti, [cycle time](https://en.wikipedia.org/wiki/Cycle_time) govori vam gdje to vrijeme zapravo odlazi kad stigne do inženjerstva, što je dijagnostički sloj za koji je tema 2.4 obećala da leži ispod njezina sažetog broja.

Ta je razlika važna jer "lead time je predug" sam po sebi nije djelotvoran. Tim čiji lead time dominira vrijeme kodiranja treba drugačiju intervenciju od tima čiji lead time dominira trodnevni red pregleda, što opet treba drugačiju intervenciju od tima koji većinu vremena gubi na nestabilnom, sporom skupu testova. Bez razlaganja cycle timea timovi obično pogađaju usko grlo, a pogodak je dovoljno često pogrešan da popravljanje pogrešne faze troši stvaran trud dok stvarno ograničenje ostaje netaknuto.

Za velike timove razlaganje cycle timea je ono što pretvara organizacijsku regresiju lead timea iz misterija u specifičan, rješiv problem. Kad desetci timova dijele zajedničku infrastrukturu, zajedničko usko grlo pregleda ili zajednički spor CI cjevovod može povlačiti lead time svakog tima jednako, a samo međutimska usporedba cycle timea otkriva taj zajednički korijenski uzrok, umjesto da svaki tim neovisno pogađa vlastito lokalno objašnjenje.

## Ključna načela

- **Cycle time objašnjava lead time; ne zamjenjuje ga.** Izvještavajte oboje zajedno, s cycle timeom kao dijagnostikom i lead timeom kao sažetkom.
- **Vrijeme čekanja obično dominira aktivnim vremenom.** Većina kašnjenja u softverskoj isporuci dolazi od posla koji neaktivan stoji u redu, a ne od aktivnog truda (tema 2.5 to izravno pokriva kroz učinkovitost toka).
- **Razložite po fazama prije predlaganja popravka.** Popravak usmjeren na pogrešnu fazu troši trud i može demoralizirati tim kojem je rečeno da "radi brže" kad je pravo usko grlo bilo drugdje.
- **Zajedničko usko grlo kroz mnoge timove prilika je za platformsko ulaganje**, a ne samo niz pojedinačnih problema timova.
- **Podaci o cycle timeu izloženi su istim rizicima igranja kao vrijeme toka** (tema 2.4): pazite na granice faza koje se tiho pomiču da laskaju broju.

## Preporuke

### Izričito instrumentirajte svaku granicu faze

Razbijte put promjene na imenovane faze s jasnim, instrumentabilnim granicama: kodiranje (prvi commit do otvaranja pull requesta), preuzimanje (otvoreni pull request do prvog pregleda), pregled (prvi pregled do odobrenja) i postavljanje (odobrenje do produkcije). Bilježite vremenske oznake za svaki prijelaz automatski iz događaja kontrole verzija i CI/CD-a, a ne iz samoprijavljenog praćenja faza, primjenjujući isto načelo instrumentacije-umjesto-samoprijave iz teme 1.5.

### Odvojite vrijeme čekanja od aktivnog vremena unutar svake faze

Unutar pregleda, na primjer, razlikujte vrijeme koje pull request neaktivan stoji čekajući da recenzent počne (vrijeme čekanja) od vremena koje aktivni razgovor o pregledu traje kad počne (aktivno vrijeme). Ta razlika obično otkriva da dominantan trošak je red čekanja, a ne trud, što upućuje na vrlo različit popravak (više kapaciteta recenzenata, bolje obavijesti, manji pull requestovi za pregled) od popravka usmjerenog na ubrzavanje samih razgovora o pregledu.

### Potražite zajedničko usko grlo prije dijagnosticiranja tim po tim

Kad više timova pokazuje istu fazu kao dominantno kašnjenje, spor zajednički CI cjevovod, preopterećen zajednički skup recenzenata, rijetki zajednički vlak izdanja, taj zajednički uzrok je prilika za ulaganje na razini platforme, a ne niz nepovezanih lokalnih problema. Agregirajte podatke o cycle timeu kroz timove posebno da potražite taj obrazac prije pretpostavke da je usko grlo svakog tima jedinstveno za taj tim.

### Koristite cycle time za postavljanje realnih ciljeva poboljšanja specifičnih za fazu

Umjesto jednog cilja "smanjite lead time za 20%", koji timu ne daje smjernice gdje se fokusirati, koristite razlaganje cycle timea za postavljanje cilja specifičnog za fazu: "smanjite medijan vremena čekanja pregleda s dva dana na četiri sata". Specifičan cilj usmjeren na fazu i lakši je timu za djelovanje i lakši za provjeru da je zaista postignut stvarnom promjenom procesa, a ne nepovezanim pomakom drugdje.

### Pazite na igranje granica faza

Kao što se početna i završna točka vremena toka mogu pomaknuti (tema 2.4), pojedinačne granice faza cycle timea mogu se pomaknuti na načine koji laskaju broju određene faze bez stvarnog poboljšanja, na primjer, označavanje pregleda "započetim" u trenutku kad se recenzent dodijeli, a ne kad zapravo počne čitati promjenu. Povremeno revidirajte instrumentaciju granica faza prema njezinoj dokumentiranoj definiciji.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Cycle time krupne granularnosti (dvije ili tri faze) | Jednostavno instrumentirati i objasniti | Možda ne točkuje stvarno usko grlo dovoljno precizno za djelovanje |
| Cycle time fine granularnosti (mnogo faza, podjela čekanje/aktivno) | Precizna dijagnoza, djelotvorni ciljevi specifični za fazu | Više truda instrumentacije; više brojeva za održavanje i objašnjavanje |
| Pregled cycle timea tim po tim | Prilagođen stvarnom tijeku rada svakog tima | Može propustiti zajedničko, međutimsko usko grlo skriveno iza sličnih lokalnih brojeva |
| Agregirani pregled cycle timea kroz timove | Otkriva zajednička usko grla na razini platforme | Traži standardizirane definicije faza kroz timove da bude smisleno |

Središnja napetost je **dijagnostička preciznost naspram troška instrumentacije**. Praćenje cycle timea finije granularnosti daje djelotvorniju dijagnozu ali košta više za izgradnju i održavanje i dodaje više brojeva koje tim mora razumjeti i kojima vjerovati. Riješite napetost započinjući grubo (kodiranje, pregled, postavljanje) i dodajući finije podjele, čekanje naspram aktivnog vremena unutar specifične faze, tek nakon što je ta faza potvrđena kao pravo, ponavljajuće usko grlo vrijedno dodatnog ulaganja u instrumentaciju.

## Pitanja za raspravu s timom

1. **Kad bi se lead time danas pogoršao, bismo li mogli unutar sat vremena reći koja je specifična faza odgovorna, koristeći podatke umjesto nagađanja?** Ovo je temeljni test služi li vaša instrumentacija cycle timea zaista svojoj dijagnostičkoj svrsi. Ako je iskren odgovor ne, taj jaz vrijedi zatvoriti prije sljedeće regresije.

2. **Unutar naše dominantne faze uskog grla, koliko kašnjenja je vrijeme čekanja naspram aktivnog vremena?** Većina timova pretpostavlja da je aktivni trud ograničenje prije provjere, kad je red čekanja obično veći trošak. Izvucite stvarnu podjelu za svoju najsporiju fazu i provjerite drži li pretpostavka.

3. **Dijeli li više timova istu dominantnu fazu uskog grla, što sugerira popravak na razini platforme umjesto na razini tima?** Agregirajte podatke o cycle timeu kroz timove i izričito potražite taj obrazac prije pretpostavke da je sporost svakog tima lokalno uzrokovana.

4. **Jesmo li postavili ciljeve poboljšanja specifične za fazu ili samo jedan ukupni cilj lead timea bez smjernica gdje se fokusirati?** Nejasan cilj ostavlja tim da pogađa gdje uložiti trud; cilj specifičan za fazu ne. Provjerite svoje trenutne ciljeve prema toj razlici.

5. **Je li se ijedna granica faze cycle timea u našoj instrumentaciji s vremenom odmaknula od svoje dokumentirane definicije?** Granice faza izložene su istom definicijskom zanosu kao i samo vrijeme toka (tema 2.4). Revidirajte uzorak nedavnih događaja prijelaza faza prema pisanoj definiciji.

6. **Kako se kultura teška na pregledima naspram kulture teške na povjerenju različito pokazuje u našim podacima o cycle timeu?** Tim s vrlo temeljitim, višekružnim pregledom pokazat će dulje vrijeme faze pregleda od tima koji vjeruje spajanju s jednim odobrenjem; raspravite odražava li vaša trenutna ravnoteža namjeran izbor ili neispitanu zadanu postavku.

## Pogled po sektorima

**Startup.** Cycle timeom obično dominira vrijeme kodiranja, a ne faze pregleda ili postavljanja, jednostavno jer je proces minimalan. Kako tim raste preko šačice inženjera, počnite posebno pratiti vrijeme čekanja pregleda, jer je to obično prva faza koja se usporava kad rad više ljudi mora proći kroz manje dostupnih recenzenata.

**Malo poduzeće.** Osnovna analitika platforme kontrole verzija obično izlaže dovoljno vremenskih podataka na razini faza (vrijeme do prvog pregleda, vrijeme do spajanja) bez prilagođene instrumentacije. Fokusirajte se prvo na fazu pregleda, jer je najčešće rano usko grlo i najlakše za popraviti malom promjenom procesa poput rotacije recenzenata.

**Veliko poduzeće.** Zajednička usko grla kroz desetke timova česta su i vrijedna za pronalaženje: jedan preopterećen zajednički CI red ili obvezni središnji korak pregleda može tiho opterećivati lead time na razini cijele organizacije. Uložite posebno u međutimsku agregaciju cycle timea da izvučete ta zajednička ograničenja umjesto da prepustite svakom timu da dijagnosticira neovisno.

**Vlada.** Podaci o cycle timeu snažan su, konkretan alat za opravdanje modernizacije procesa skeptičnim dionicima, jer je "vrijeme čekanja pregleda prosječno četiri dana zbog jedne uloge odobravanja koja je usko grlo" mnogo uvjerljiviji, specifičan argument za ulaganje od apstraktne tvrdnje "naš je proces spor".

## Primjeri

**Veliko poduzeće.** Vodstvo inženjerstva jedne tvrtke za oblačnu infrastrukturu primijetilo je da lead time puzi prema gore kroz gotovo svaki tim istodobno. Međutimska agregacija cycle timea otkrila je da je vrijeme čekanja pregleda, a ne aktivno vrijeme pregleda, dominantan i zajednički uzrok: mali, centralizirani sigurnosni tim za pregled postao je usko grlo jer je broj timova koji traže njihovo odobrenje rastao brže od samog tima. Proširenje i obuka šireg skupa sigurnosno certificiranih recenzenata, umjesto traženja da pojedini timovi nekako brže kodiraju ili testiraju, riješilo je zajedničko usko grlo i vratilo lead time dolje kroz cijelu organizaciju unutar jednog kvartala.

**Vlada.** Tim digitalnih usluga državne vlade bio je pod pritiskom da smanji lead time i isprva je odgovorio tražeći od inženjera da rade brže, prirodan ali u konačnici beskorisan instinkt. Razlaganje cycle timea pokazalo je da se aktivno vrijeme kodiranja jedva promijenilo godinu na godinu; gotovo sva regresija dolazila je od rastućeg reda u obveznoj fazi pregleda arhitekture uvedenoj osamnaest mjeseci ranije kao mjera usklađenosti. Tim je redizajnirao taj pregled u lakši, rizikom razvrstani proces za promjene niskog rizika, znatno smanjujući vrijeme čekanja pregleda uz očuvanje pune strogosti pregleda za istinski visokorizične promjene.

## Poslovni argument: motivi, ROI i TCO

Povrat razlaganja cycle timea je ciljano, učinkovito ulaganje: organizacija koja točno zna koja je faza usko grlo može popraviti tu specifičnu fazu umjesto tanko raspoređivanja truda kroz cijeli proces u nadi da će nešto pomoći. Gornji primjer sigurnosnog pregleda je tipičan: precizno ciljan popravak, proširenje jednog specifičnog resursa koji je usko grlo, riješio je problem na razini cijele organizacije daleko jeftinije nego što bi široka, nefokusirana inicijativa "ubrzajte isporuku".

Ukupni trošak vlasništva je trud instrumentacije za pouzdano bilježenje vremenskih oznaka na razini faza i stalna disciplina povremene revizije granica faza zbog zanosa. Taj je trošak vrijedan jer alternativa, pogađanje uskih grla i popravljanje pogrešne faze, troši daleko više inženjerskog truda kroz vrijeme nego što sama instrumentacija košta.

## Anti-obrasci i zamke

- **Reagiranje na regresiju lead timea bez dijagnoze cycle timea:** često vodi popravljanju pogrešne faze.
- **Pretpostavka da aktivni trud, a ne vrijeme čekanja, dominira trošak:** obično pogrešno; redovi dominiraju u većini stvarnih cjevovoda isporuke (tema 2.5).
- **Propuštanje zajedničkog, međutimskog uskog grla pregledavanjem cycle timea samo tim po tim:** ostavlja nepronađen popravak platforme velikog učinka.
- **Postavljanje nejasnog ukupnog cilja lead timea bez smjernica specifičnih za fazu:** ostavlja timove da pogađaju gdje usmjeriti trud.
- **Definicijski zanos granice faze:** laska broju određene faze bez stvarnog poboljšanja.
- **Instrumentiranje svake moguće fine faze prije potvrde da je ijedna stvarno usko grlo:** troši trud instrumentacije na detalj koji još ne informira odluku.

## Model zrelosti

- **Razina 1, Pokretanje:** Cycle time se uopće ne razlaže; timovi pogađaju uska grla kad se lead time pogorša.
- **Razina 2, Razvoj:** Neki timovi neformalno prate vrijeme faza krupne granularnosti, ali nema dosljedne instrumentacije ni međutimske usporedbe.
- **Razina 3, Standardizacija:** Granice faza dosljedno su instrumentirane u cijeloj organizaciji, uz odvojeno vrijeme čekanja od aktivnog vremena u dominantnim fazama uskih grla.
- **Razina 4, Upravljanje:** Međutimska agregacija cycle timea aktivno izvlači zajednička usko grla; ciljevi poboljšanja specifični za fazu zamjenjuju nejasne ukupne ciljeve lead timea.
- **Razina 5, Orkestracija:** Podaci o cycle timeu izravno pokreću prioritizaciju ulaganja u platformu, a organizacija može pokazati specifične, ciljane popravke, prošireni skup recenzenata, brži zajednički cjevovod, koji su mjerljivo poboljšali lead time kroz mnoge timove istodobno.

## Ideje za raspravu

1. Koja je naša trenutna dominantna faza uskog grla i koliko smo sigurni u taj odgovor?
2. Koliko vremena te faze uskog grla je vrijeme čekanja naspram aktivnog vremena?
3. Dijele li neki naši timovi isto usko grlo, što sugerira popravak na razini platforme?
4. Kad smo zadnji put postavili cilj poboljšanja isporuke specifičan za fazu, a ne ukupan?
5. Je li se ikad definicija granice faze u našim alatima promijenila bez dokumentacije?

## Ključni zaključci

- Cycle time **razlaže vrijeme toka** na inženjerske faze, kodiranje, pregled, testiranje, postavljanje, i dijagnostički je sloj ispod tog sažetog broja.
- Odvojite **vrijeme čekanja od aktivnog vremena** unutar svake faze; redovi obično dominiraju aktivnim trudom (tema 2.5).
- Potražite **zajednička usko grla kroz timove** prije pretpostavke da je usporavanje specifično za tim; zajednički uzrok je često prilika za ulaganje u platformu.
- Postavite **ciljeve poboljšanja specifične za fazu**, a ne nejasne ukupne ciljeve, da timovi točno znaju gdje se fokusirati.
- Granice faza izložene su istom riziku **definicijskog zanosa** kao i samo vrijeme toka; povremeno ih revidirajte.
- Tema 2.7 daje temeljnu matematiku, Littleov zakon, zašto se posao u tijeku i cycle time kreću zajedno.

## Reference i dodatna literatura

- *The Principles of Product Development Flow*, autor Donald G. Reinertsen (teorija redova čekanja i zaključivanje o veličini serije koji stoje iza analize cycle timea).
- *Actionable Agile Metrics for Predictability*, autor Daniel S. Vacanti (cycle time i mjerenje temeljeno na toku za softversku isporuku).
- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (lead time i njegov odnos prema učinku isporuke).
- *The Goal*, autor Eliyahu M. Goldratt (teorija ograničenja i načelo pronalaženja i popravljanja stvarnog uskog grla umjesto optimiziranja posvuda).
