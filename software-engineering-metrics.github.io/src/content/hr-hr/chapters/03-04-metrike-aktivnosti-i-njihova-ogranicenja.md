# 3.4 Metrike aktivnosti i njihova ograničenja

## Pregled i motivacija

**Aktivnost** (activity), slovo A u SPACE-u (tema 3.1), broji volumen inženjerskog rada vidljiv iz sistemske telemetrije: commitove, otvorene pull requestove, promijenjene retke koda, ostavljene komentare pregleda koda. To je dimenzija SPACE-a koju je najlakše izmjeriti, jer se svaki od tih događaja već automatski bilježi u alatima koje inženjerski timovi koriste svaki dan, a upravo ta lakoća mjerenja čini ovu dimenziju najopasnijom za pretjerano vrednovanje. Aktivnost je stvaran, legitiman signal kad se koristi pažljivo. Korištena kao samostalna zamjena za produktivnost, ona je najčešće igrana, najzavaravajuća obitelj metrika u cijeloj povijesti mjerenja [softverskog inženjerstva](https://en.wikipedia.org/wiki/Software_engineering).

Temeljni problem je što aktivnost mjeri kretanje, a ne vrijednost. Broj commitova ne razlikuje commit koji je elegantno riješio težak problem od commita koji je jednu smislenu promjenu razbio na pet da bi izgledao produktivnije (igranje supstitucijom iz teme 1.2, primijenjeno izravno na ovu obitelj metrika). Promijenjeni retci koda nagrađuju razvučenost nad daleko vrjednijom vještinom brisanja nepotrebnog koda. Inženjer koji provede cijeli dan u dubokoj, neprekinutoj misli prije pisanja deset elegantnih, dobro testiranih redaka izgleda manje "aktivno" po ovim metrikama od onoga koji svakih dvadeset minuta commitira plitke, nepregledane promjene, iako prvi vrlo često proizvodi daleko više stvarne vrijednosti.

Za velike timove iskušenje korištenja metrika aktivnosti za ocjenjivanje pojedinaca je stalno i dobro dokumentirano, jer se aktivnost lako pripisuje određenoj osobi i lako se automatski računa, za razliku od težih, iskrenijih signala u ostalim dimenzijama SPACE-a. Ova tema postoji specifično da imenuje to iskušenje i timovima da jezik i dokaze da mu se odupru, jer kad organizacija počne pojedinačno rangirati inženjere po broju commitova ili retcima koda, šteta za suradnju, kvalitetu koda i moral dobro je dokumentirana i teško reverzibilna.

## Ključna načela

- **Aktivnost mjeri kretanje, a ne vrijednost.** To je legitiman kontekstualni signal, nikad samostalna zamjena za produktivnost.
- **Ovo je pojedinačno najviše povijesno zloupotrebljavana obitelj metrika u mjerenju softverskog inženjerstva.** Tretirajte tu povijest kao upozorenje, a ne slučajnost.
- **Rangiranje pojedinaca po aktivnosti gotovo je uvijek štetno.** Šteti suradnji, nagrađuje vidljivu zauzetost bez smisla i poziva na igranje gotovo odmah.
- **Podaci o aktivnosti najkorisniji su u agregatu, kao kontekst drugim dimenzijama,** a ne kao neovisan signal o bilo kojoj osobi ili timu.
- **Dubok, vrijedan rad često izgleda tiho na nadzornoj ploči aktivnosti.** Obitelj metrika strukturno je pristrana protiv upravo one vrste razmišljanja koja proizvodi najbolje inženjerske ishode.

## Preporuke

### Nikad ne rangirajte ni ocjenjujte pojedince po sirovim brojevima aktivnosti

To je pojedinačno najteže, najvažnije pravilo u ovoj temi. Broj commitova, retci koda i broj pull requestova nikad ne bi smjeli pojaviti u pojedinačnoj ocjeni učinka, usporednom rangiranju ili bilo kojem kontekstu u kojem naknada, status ili ugled inženjera ovise o broju. To izravno slijedi iz načela izloženosti poticajima iz teme 1.2: čim aktivnost postane poticana pojedinačna metrika, igranje slijedi gotovo odmah, a rezultirajuće ponašanje, punjenje commitova, trivijalno dijeljenje promjena, izbjegavanje dubokog, neslavnog rada koji proizvodi malo vidljivih događaja, aktivno šteti organizaciji.

### Koristite podatke o aktivnosti u agregatu, kao kontekst, a ne kao presudu

Podaci o aktivnosti postaju istinski korisni kad se agregiraju na razini tima i čitaju uz ostale dimenzije SPACE-a: oštar pad aktivnosti commitova na razini tima koji koincidira s porastom zadovoljstva može ukazivati da je tim konačno imao prostora duboko razmišljati i otplatiti tehnički dug, pozitivan, a ne negativan obrazac. Čitan izolirano, isti pad izgleda alarmantno. Kontekst iz ostalih dimenzija je ono što podatke o aktivnosti čini tumačivima umjesto zavaravajućima.

### Preferirajte signale aktivnosti bliske kvaliteti nad sirovim volumenom

Gdje su podaci o aktivnosti uopće korisni, preferirajte signale prilagođene kvaliteti nad sirovim brojevima: veličinu pull requesta u odnosu na dubinu pregleda (tema 2.9) ili omjer novog koda i uklonjenog koda, što može otkriti nakuplja li tim složenost ili je aktivno pojednostavljuje. Ti prilagođeni signali i dalje su podaci dimenzije aktivnosti ali se odupiru najgrubljem igranju koje sirovi brojevi pozivaju.

### Posebno pazite na obrazac igranja supstitucijom u podacima o aktivnosti

Najčešći način na koji se metrike aktivnosti igraju upravo je obrazac supstitucije iz teme 1.2: dijeljenje istinski smislenog posla na mnogo malih, trivijalnih događaja da se napuše broj. Ako učestalost commitova ili pull requestova raste dok složenost ili veličina promjena naglo pada, istražite prije pripisivanja stvarnog poboljšanja produktivnosti, koristeći istu dijagnostičku disciplinu koju tema 2.10 preporučuje za učestalost postavljanja.

### Izričito imenujte i obeshrabrujte kazalište aktivnosti

**Kazalište aktivnosti** (activity theater) je rad izveden, svjesno ili ne, prvenstveno jer je vidljiv i brojiv, a ne jer je vrijedan: česti mali commitovi, upadljiva aktivnost kasno u noć ili vidljiva zauzetost u zajedničkim kanalima. Izričito imenovanje tog obrasca timu i transparentnost da vodstvo ne koristi sirovu aktivnost za procjenu doprinosa uklanja velik dio poticaja da se on uopće pojavi.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Rangiranje pojedinaca po aktivnosti | Jednostavno, lako izračunati, izgleda izravno djelotvorno | Igra se gotovo odmah; šteti suradnji i moralu; mjeri pogrešnu stvar |
| Nikakvo mjerenje aktivnosti | Potpuno izbjegava rizik zlouporabe | Gubi istinski koristan kontekstualni signal za uočavanje obrazaca na razini tima |
| Agregirana aktivnost na razini tima, čitana u kontekstu | Pruža koristan kontekst bez rizika za pojedince | Traži disciplinu tumačenja uz ostale dimenzije umjesto izolirano |
| Signali aktivnosti prilagođeni kvaliteti | Odupiru se najgrubljem igranju sirovih brojeva | Složenije za izračunati i objasniti od jednostavnog broja |

Središnja napetost je **korisnost naspram rizika zlouporabe**. Podaci o aktivnosti, pažljivo čitani u agregatu i kontekstu, istinski su korisni za uočavanje obrazaca poput neodrživog tempa ili tima koji tiho nalazi prostor za rješavanje tehničkog duga. Isti podaci, korišteni kao pojedinačna kartica, gotovo su jednoliko štetni. Riješite napetost ne potpunim izbjegavanjem podataka o aktivnosti nego izgradnjom čvrstog organizacijskog pravila protiv pojedinačne uporabe, uz dopuštanje i čak poticanje promišljene, kontekstualizirane uporabe na razini tima.

## Pitanja za raspravu s timom

1. **Je li itko u našoj organizaciji ikad ocjenjivan, formalno ili neformalno, sirovim brojem aktivnosti poput commitova ili redaka koda?** Pitajte izravno i budite spremni na neugodan ali nužan odgovor; ta se zlouporaba često događa tiho, kroz usputnu primjedbu menadžera, a da nikad ne postane službena politika.

2. **Kako bi kazalište aktivnosti izgledalo specifično u našem timu i jesmo li vidjeli znakove toga?** Imenovanje specifičnog, uvjerljivog oblika koji bi ovaj obrazac mogao poprimiti u vašem timu znatno olakšava njegovo prepoznavanje ako počne.

3. **Kad se podaci o aktivnosti na razini našeg tima pomaknu, tumačimo li ih uz ostale dimenzije SPACE-a ili izolirano?** Pad aktivnosti čitan izolirano izgleda zabrinjavajuće; isti pad čitan uz poboljšanje zadovoljstva ili učinka može izgledati kao istinski pozitivan obrazac. Provjerite svoju stvarnu praksu pregleda prema toj razlici.

4. **Jesmo li ikad vidjeli porast učestalosti commitova ili pull requestova uz smanjenje prosječne veličine promjene, što sugerira trivijalno dijeljenje, a ne istinski dobitak produktivnosti?** Izvucite stvarne podatke i provjerite za taj specifičan obrazac igranja supstitucijom.

5. **Kako trenutno govorimo o tome "tko najviše doprinosi" u našem timu i oslanja li se taj razgovor implicitno na podatke o aktivnosti čak i bez formalne metrike?** Neformalna, nemjerena pristranost prema vidljivoj zauzetosti može oblikovati percepciju i nagradu čak i bez izričite politike temeljene na aktivnosti; iskreno to izvucite na vidjelo.

6. **Kako izgleda istinski vrijedan ali tih rad, duboko razmišljanje, pažljiv dizajn, mentoriranje, u našem timu i kako osiguravamo da se prizna unatoč tome što generira malo vidljivih podataka o aktivnosti?** Ovo pitanje je pozitivna dopuna prethodnima: imenovanje onoga što dobar, tih rad izgleda pomaže ga zaštititi od previđanja u korist glasnijeg, lakše brojivog posla.

## Pogled po sektorima

**Startup.** S malim, usko surađujućim timom podaci o aktivnosti obično su vidljivi bez potrebe za ikakvom nadzornom pločom, a rizik rangiranja pojedinaca protiv kojeg ova tema upozorava manje je vjerojatan jednostavno jer svi već znaju na čemu svi ostali rade. Rizik je umjesto toga osnivač koji nesvjesno favorizira vidljivo "zauzeto" ponašanje pri donošenju ranih odluka o zapošljavanju ili vlasničkom udjelu.

**Malo poduzeće.** Podatke o aktivnosti iz svojih postojećih alata u redu je pogledati za opći osjećaj propusnosti tima, ali oduprite se njihovu korištenju za izravnu usporedbu pojedinih suradnika; stvarna vrijednost malog tima često je koncentrirana u nekoliko ljudi koji rade tih, visokoučinkovit rad koji bi pogled po broju commitova sustavno podcijenio.

**Veliko poduzeće.** Ovdje je iskušenje rangiranja pojedinaca najjače i najštetnije, jer su podaci o aktivnosti najlakši signal za izvlačenje za proces ocjenjivanja učinka koji obuhvaća tisuće inženjera, a pritisak da se nađe *neki* kvantificirajući ulaz je stvaran. Izgradite izričitu, priopćenu, provođenu politiku protiv pojedinačnog rangiranja po aktivnosti i povremeno revidirajte prakse ocjenjivanja učinka da potvrdite da se politika zaista slijedi u praksi, a ne samo navodi.

**Vlada.** Metrike aktivnosti mogu biti primamljive za navođenje u javnom izvješću kao dokaz produktivnosti ("deset tisuća commitova ove godine"), ali takav je naslov gotovo besmislen i može pozvati upravo pogrešnu provjeru čim stručan recenzent istakne da sirova aktivnost ne govori ništa o ishodima. Umjesto toga izvještavajte o podacima o ishodu i učinku (tema 3.3) i izbjegavajte brojeve aktivnosti u svakoj vanjskoj komunikaciji.

## Primjeri

**Veliko poduzeće.** Vodstvo inženjerstva jedne softverske tvrtke bez formalne politike počelo je neformalno upućivati na podatke o učestalosti commitova pojedinaca u raspravama o promaknuću. Interni pregled, potaknut nepovezanim projektom analize fluktuacije, otkrio je da inženjeri koji rade na najsloženijim, najvrjednijim sustavima tvrtke, koji traže duga razdoblja pažljivog dizajna prije pisanja ikakvog koda, imaju sustavno niže brojeve commitova od inženjera na jednostavnijim, inkrementalnije razvijanim sustavima, i zbog toga su bili suptilno oštećeni u razgovorima o promaknuću. Vodstvo je izdalo izričitu, priopćenu politiku koja zabranjuje upućivanje na brojeve aktivnosti u raspravama o učinku i promaknuću i premjestilo dokaze za promaknuće prema višesignalnom pristupu učinku iz teme 3.3.

**Vlada.** Agencija za digitalne usluge, pod pritiskom da pokaže produktivnost zakonodavnom nadzornom odboru, isprva je predložila izvještavanje o ukupnim commitovima i retcima napisanog koda kroz svoj inženjerski program kao dokaz isporučene vrijednosti. Interni tehnički savjetnik usprotivio se, ispravno napominjući da to uokvirenje poziva upravo pogrešnu provjeru, jer bi tehnički pismen član odbora lako mogao istaknuti da sirov volumen koda ne govori ništa o tome je li kod radio ili bio važan. Revidirano izvješće agencije umjesto toga koristilo je metrike ishoda (tema 5.3): smanjenje pogrešaka koje prijavljuju građani i povećanje uspješno dovršene samoposluge, koje su se mnogo bolje održale pod ispitivanjem odbora nego što bi brojevi aktivnosti.

## Poslovni argument: motivi, ROI i TCO

Povrat ispravnog korištenja metrika aktivnosti, kontekstualno umjesto kao pojedinačne kartice, je izbjegnuta šteta: organizacije koje pojedinačno rangiraju inženjere po aktivnosti pouzdano vide ponašanje igranja, smanjenu suradnju (inženjeri štite vlastiti vidljiv izlaz umjesto pomaganja kolegi) i sustavnu pristranost protiv dubokog, visokoučinkovitog rada koji često proizvodi najviše vrijednosti dok generira najmanje vidljive aktivnosti. Preokretanje te štete, nakon što se učvrsti u kulturi ocjenjivanja učinka, istinski je teško i sporo.

Ukupni trošak izbjegavanja ove zamke je uglavnom organizacijska disciplina: izričita politika, dosljedno provođena, protiv rangiranja pojedinaca po aktivnosti i predanost ulaganju u teže, iskrenije mjerenje učinka opisano u temi 3.3. Ta disciplina košta manje od pogrešno usmjerenih odluka o promaknuću, narušene suradnje i ponašanja igranja koje metrike aktivnosti pojedinaca pouzdano proizvode kroz vrijeme.

## Anti-obrasci i zamke

- **Rangiranje pojedinaca po broju commitova ili retcima koda:** pojedinačno najštetnija, povijesno najčešća zlouporaba u cijeloj ovoj knjizi.
- **Kazalište aktivnosti:** rad izveden prvenstveno radi vidljivosti, a ne vrijednosti, potpuno predvidljiv odgovor na evaluaciju temeljenu na aktivnosti.
- **Tumačenje pada aktivnosti na razini tima izolirano, bez provjere ostalih dimenzija SPACE-a:** može zamijeniti istinski pozitivan obrazac za zabrinjavajući.
- **Navođenje sirovih brojeva aktivnosti u vanjskoj komunikaciji ili komunikaciji prema vodstvu:** poziva upravo pogrešnu provjeru i malo govori o stvarnoj vrijednosti.
- **Sustavno podcjenjivanje dubokog, pažljivog rada koji generira malo vidljivih događaja:** strukturna pristranost ugrađena u cijelu ovu obitelj metrika.
- **Neformalna pristranost prema aktivnosti bez politike koja se prikrada u razgovore o promaknuću ili ocjenjivanju:** štetna čak i bez službene metrike iza nje.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike aktivnosti koriste se, formalno ili neformalno, za ocjenjivanje ili rangiranje pojedinaca, bez svijesti o riziku.
- **Razina 2, Razvoj:** Postoji neka svijest o riziku, ali nijedna izričita politika ne sprječava da podaci o aktivnosti neformalno utječu na ocjenjivanja ili rasprave o promaknuću.
- **Razina 3, Standardizacija:** Izričita, priopćena politika cijele organizacije zabranjuje rangiranje pojedinaca po aktivnosti, a podaci o aktivnosti koriste se samo u agregiranom kontekstu na razini tima.
- **Razina 4, Upravljanje:** Prakse ocjenjivanja učinka i promaknuća povremeno se revidiraju da potvrde da se politika slijedi u praksi, a signali aktivnosti prilagođeni kvaliteti zamjenjuju sirove brojeve gdje se podaci o aktivnosti uopće koriste.
- **Razina 5, Orkestracija:** Organizacija je dokazivo pomaknula kulturu evaluacije od metrika aktivnosti prema višesignalnom pristupu učinku iz teme 3.3, uz vidljivo poboljšanje suradnje i smanjeno ponašanje igranja kao dokaz da je pomak uspio.

## Ideje za raspravu

1. Je li se itko od nas ikad osjećao ocijenjenim, čak i neformalno, prema tome koliko je njegova aktivnost izgledala "zauzeto"?
2. Kako bi kazalište aktivnosti izgledalo specifično u našem timu?
3. Imamo li izričitu, pisanu politiku protiv rangiranja pojedinaca po aktivnosti i slijedi li se zaista?
4. Koji tihi, visokovrijedni rad u našem timu trenutno generira najmanje vidljivih podataka o aktivnosti?
5. Kako bismo preoblikovali dokaze za ocjenjivanje učinka da potpuno uklonimo brojeve aktivnosti?

## Ključni zaključci

- Aktivnost mjeri **kretanje, a ne vrijednost**; to je pojedinačno najviše povijesno zloupotrebljavana obitelj metrika u softverskom inženjerstvu.
- **Nikad ne rangirajte ni ne ocjenjujte pojedince** po sirovim brojevima aktivnosti; to je najteže i najvažnije pravilo u ovoj temi.
- Koristite podatke o aktivnosti **u agregatu, kao kontekst** ostalim dimenzijama SPACE-a, nikad kao samostalnu presudu.
- Pazite na **kazalište aktivnosti** i **obrazac igranja supstitucijom** (tema 1.2) specifično unutar ove obitelji metrika.
- Dubok, visokovrijedan rad često generira **najmanje vidljivih podataka o aktivnosti**; zaštitite ga od sustavnog podcjenjivanja.

## Reference i dodatna literatura

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck i Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, autori Tom DeMarco i Timothy Lister (argument protiv mjerenja inženjera vidljivom zauzetošću).
- *Deep Work: Rules for Focused Success in a Distracted World*, autor Cal Newport (vrijednost tihog, neprekinutog rada koji metrike aktivnosti sustavno podbrajaju).
- *The Tyranny of Metrics*, autor Jerry Z. Muller (fiksacija na metrike i njezini troškovi, izravno primjenjivo na evaluaciju temeljenu na aktivnosti).
