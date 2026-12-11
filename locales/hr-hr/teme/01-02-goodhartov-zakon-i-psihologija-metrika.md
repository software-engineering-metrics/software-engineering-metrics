# 1.2 Goodhartov zakon i psihologija metrika

## Pregled i motivacija

[Goodhartov zakon](https://en.wikipedia.org/wiki/Goodhart%27s_law), nazvan po ekonomistu Charlesu Goodhartu, obično se iskazuje ovako: kad mjera postane cilj, prestaje biti dobra mjera. Goodhartovo izvorno opažanje iz 1975. odnosilo se na monetarnu politiku, ali kasnija preformulacija antropologinje Marilyn Strathern verzija je koja je softverskim timovima zaista potrebna i rečenica je na kojoj je izgrađena cijela ova knjiga. Svaka metrika u svakoj kasnijoj temi, učestalost postavljanja, pokrivenost testovima, ocjene zadovoljstva, nosi taj rizik, a svaka preporuka u ovoj knjizi u nekom je obliku strategija za upravljanje njime.

Mehanizam nije tajanstven. Ljudi reagiraju na poticaje, a metrika povezana s nagradom, ocjenom ili ugledom poticaj je bez obzira je li ga itko tako zamislio. Kad tim zna da se "učestalost postavljanja" prati, najjeftiniji način da se taj broj pomakne nije uvijek onaj zamišljeni: podijeliti jednu smislenu promjenu u pet trivijalnih postavljanja, i broj raste dok se ništa stvarno nije poboljšalo. Ovo nije priča o zlonamjernim akterima. Obični, dobronamjerni inženjeri reagiraju upravo tako na loše dizajnirane poticaje, jer poticaj, a ne namjera iza njega, oblikuje ponašanje pod pritiskom.

Za velike organizacije ulozi su viši jer udaljenost između dizajnera metrike i osobe čije ponašanje ona oblikuje raste s mjerilom. Voditelj tima koji izgradi metriku za vlastiti tim od osam ljudi može izravno pratiti igranje i brzo korigirati kurs. Metrika uvedena u diviziji od šesto ljudi, ili objavljena u državnom izvješću o učinku koje čita zakonodavno tijelo, putuje kroz slojeve ljudi koji nikad nisu upoznali njezina autora i imaju sve razloge doslovno slovo metrike smatrati ciljem. Izobličenje se s udaljenošću ukrštava, što je upravo razlog zašto ova tema, a ne neka kasnija, mjesto je na koje knjiga stavlja svoje težište.

## Ključna načela

- **Pretpostavite da će svaka potaknuta metrika biti igrana.** Projektirajte protiv toga od prve verzije, a ne nakon što se izobličenje otkrije.
- **Igranje je racionalno, ne zlonamjerno.** Ljudi razumno reagiraju na poticaj koji ste izgradili; okrivljavanje ih ništa ne popravlja.
- **Udaljenost od vlasnika metrike povećava rizik izobličenja.** Što dalje broj putuje od osobe koja razumije njegovu namjeru, to više postaje slovo pravila umjesto duha.
- **Omjeri i rasponi bolje se opiru igranju od sirovih brojanja.** Sirovo brojanje nagrađuje volumen; dobro odabran omjer nagrađuje stvarno željeno ponašanje.
- **Zaštitna ograda nije neobavezna na potaknutoj metrici.** Svaka metrika na koju vežete nagradu treba uparenu protumetriku koja se ne smije pogoršati.

## Preporuke

### Klasificirajte svaku metriku prema izloženosti poticaju

Prije objave metrike bilo gdje vidljivo, pitajte izravno: ovisi li ičija nagrada, ocjena, ugled ili proračun o tome da se ovaj broj kreće u određenom smjeru? Ako da, to je potaknuta metrika i treba zaštitnu ogradu (dolje) prije nego krene uživo. Ako ne, to je dijagnostička metrika (tema 1.1) i nosi manji rizik igranja, iako nikad nula, jer ljudi i dalje mogu oblikovati broj za koji samo očekuju da će im se kasnije suditi, čak i bez formalnog poticaja vezanog danas.

### Preferirajte omjere, stope i kohorte umjesto sirovih brojanja

Sirovo brojanje poput "zatvorenih tiketa" može se igrati radeći više nečeg niske vrijednosti. Omjer poput "postotak tiketa riješenih pri prvom kontaktu" umjesto volumena nagrađuje temeljno ponašanje. **Kohorta**, skupina definirana zajedničkom početnom točkom poput svih postavljanja u određenom tjednu, sprječava da se loš nedavni trend sakrije unutar laskavog dugoročnog agregata. Kad god birate između brojanja i stope koja hvata isto temeljno ponašanje, odaberite stopu.

### Uparite svaku potaknutu metriku sa zaštitnom ogradom

**Metrika zaštitne ograde** je uparena protumetrika koja se ne smije pogoršati dok se primarna metrika poboljšava. Učestalost postavljanja parira se sa stopom neuspjeha promjena; lead time s postotkom pobjeglih grešaka; vrijeme obrade tima za podršku sa zadovoljstvom korisnika. Zaštitna ograda čini jeftino igranje vidljivo skupim: tim koji poboljša potaknuti broj pogoršavanjem zaštitne ograde biva uhvaćen uparivanjem, a ne srećom. Dizajnirajte zaštitnu ogradu istodobno s primarnom metrikom, nikad kao naknadnu misao kad je igranje već otkriveno.

### Pazite na četiri klasična obrasca igranja

Izobličenje prema Goodhartovu zakonu obično pada u mali broj prepoznatljivih oblika. **Igranje praga** optimizira točno do cilja i staje (cilj od 95% pokrivenosti testovima proizvodi trivijalne testove da bi se dosegnulo točno 95%, a ne stvarnu pokrivenost). **Igranje definicije** mijenja što se računa, a ne što se događa (redefiniranje "riješeno" da isključi teške slučajeve). **Igranje vremena** pomiče kada se rad bilježi, a ne kada se dogodio (grupiranje postavljanja neposredno prije zatvaranja izvještajnog prozora). **Igranje zamjene** isporučuje slovo metrike napuštajući njezinu namjeru (dijeljenje jedne stvarne promjene u mnogo trivijalnih radi napuhavanja učestalosti postavljanja). Izričito imenovanje tih obrazaca timu čini ih mnogo lakšima za uočavanje kad se pojave u vašim brojevima.

### Odvojite mjerenje od nagrade gdje god možete

Najjača zaštitna ograda od svih je strukturna: odvojiti metriku od pojedinačne nagrade. Metrika korištena isključivo za razumijevanje sustava, bez ičije plaće, ocjene ili statusa vezanog uz njezin smjer, suočava se s daleko slabijim pritiskom igranja od one vezane uz evaluaciju. Zato je razlika dijagnostičko-naspram-evaluacijskog iz teme 1.1 u praksi toliko važna: održavanje metrike dijagnostičkom često je jeftinije i učinkovitije od bilo koje količine inženjerstva zaštitnih ograda primijenjene naknadno.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Sirova brojanja | Jednostavno izračunati i objasniti | Vrlo podložno igranju volumenom |
| Omjeri i stope | Nagrađuju pravo ponašanje, opiru se igranju volumenom | Mogu sakriti problem smanjivanja nazivnika |
| Uparivanje zaštitnom ogradom | Čini jeftino igranje vidljivo skupim | Udvostručuje metrike koje treba definirati, posjedovati i održavati |
| Samo dijagnostički (bez pojedinačne nagrade) | Najmanji pritisak igranja od svih opcija | Slabiji izravni motivacijski alat koji vodstvo može povući |
| Jako potaknute metrike | Snažan, brz odgovor ponašanja | Visok rizik izobličenja, često unutar jednog izvještajnog ciklusa |

Središnja napetost je **motivacijska moć naspram rizika izobličenja**. Metrike koje najbrže pomiču ponašanje, izravno vezivanje broja uz nagradu, upravo su one najizloženije Goodhartovu zakonu. Riješite napetost rezerviranjem jakih poticaja za metrike ishoda koje je doista teško jeftino igrati, i uparivanjem svega što potičete sa zaštitnom ogradom dizajniranom istodobno, a ne nadodanom nakon prvog izobličenja.

## Pitanja za raspravu s timom

1. **Za svaku metriku o kojoj ičija nagrada ovisi, koji je najjeftiniji način da se igra i bismo li to igranje danas uhvatili?** Sjednite i namjerno dizajnirajte eksploataciju za svaki potaknuti broj na nadzornoj ploči: kako bi racionalan, dobronamjeran tim ovo učinio lijepim bez obavljanja temeljnog posla? Ako ne možete imenovati način na koji biste uhvatili to igranje, još niste spremni poticati metriku. Ova je vježba neugodna i ta je nelagoda smisao.

2. **Koje su naše trenutne metrike već skliznule u jedan od četiri obrasca igranja, prag, definicija, vrijeme ili zamjena, a da to nitko nije prozvao?** Izobličenje se rijetko najavljuje; pojavljuje se kao broj koji izgleda sjajno dok temeljne pritužbe, incidenti ili povratne informacije korisnika govore drugu priču. Prođite nadzornu ploču kroz svaki obrazac po imenu i budite iskreni o podudaranjima.

3. **Ima li svaka potaknuta metrika na našoj nadzornoj ploči uparenu zaštitnu ogradu i je li ta zaštitna ograda dizajnirana istodobno s metrikom?** Zaštitna ograda dodana tek nakon otkrivanja igranja je popravak, a ne dizajnerski izbor, i obično stiže prekasno da spriječi prvi krug štete povjerenju. Revidirajte svoje potaknute metrike posebno zbog tog uparivanja.

4. **Koliko daleko ova metrika putuje od osobe koja razumije njezinu namjeru prije nego stigne do osobe čije ponašanje oblikuje?** Metrika koju je izgradio platformski tim, a troši se tri sloja upravljanja dalje, ili objavljena u javnom izvješću koje čitaju ljudi koji nikad nisu vidjeli instrumentaciju, daleko je izloženija igranju slova-ne-duha od one koju je tim dizajnirao za sebe. Ucrtajte tu udaljenost za svoje najbitnije metrike.

5. **Jesmo li ikad uklonili poticaj s metrike nakon što smo otkrili da se igra i što nas je koštalo povjerenja da to popravimo?** Organizacije često otkrivaju Goodhartov zakon na teži način, nakon kvartala ili godine izobličenog ponašanja, a popravak košta više od prevencije. Donesite stvarni incident, ako ga imate, i izričito izvucite pouku umjesto da tiho krenete dalje.

6. **Gdje smo pretpostavili da je igranje problem osobnog integriteta, a ne racionalan odgovor na loše dizajniran poticaj?** Okrivljavanje pojedinaca za predvidljivu reakciju na poticaj koji ste izgradili rijetko išta popravlja i često dodatno šteti povjerenju. Preoblikujte svaki incident igranja kojeg se možete sjetiti kao dizajnerski problem u metrici, a ne problem karaktera u osobi, i pitajte koji bi redizajn to spriječio.

## Pogled po sektorima

**Startup.** S malenim timom najbrža zaštitna ograda je izravan razgovor: svatko može vidjeti broj i odmah pitati "čekaj, zašto je to skočilo". Stvarni rizik je osnivač koji veže metriku uz narativ prikupljanja sredstava (rast po svaku cijenu) bez uparene zaštitne ograde, jer vanjski ulagači primjenjuju upravo onu vrstu daleke, visokorizične pritiske zbog koje je igranje privlačno.

**Malo poduzeće.** Gotovi alati često isporučuju zadane nadzorne ploče izgrađene oko brojanja (zatvoreni tiketi, obrađeni pozivi) jer se brojanja lako računaju. Aktivno ih pretvarajte u stope gdje god alat to dopušta i oduprite se vezanju bilo kojeg pojedinog broja uz bonus ili ocjenu bez prethodnog utvrđivanja njegove zaštitne ograde.

**Veliko poduzeće.** Udaljenost je dominantni rizik: metrika koju je platformski tim dizajnirao za internu dijagnozu pokupi se tri sloja upravljanja kasnije i pretvori u KPI koji nitko tko ga je izgradio ne bi prepoznao. Izričito to uredite (tema 1.4): zahtijevajte dokumentiranu zaštitnu ogradu prije nego se bilo koja metrika odobri za uporabu u ocjenjivanju učinka ili izvršnoj tablici rezultata.

**Vlada.** Objavljene mjere učinka suočavaju se s najjačim pritiskom igranja od svih kategorija u ovoj knjizi, jer promašeni cilj može nositi proračunske ili političke posljedice. Revidirajte samu definiciju u fiksnom ritmu, a ne samo broj, budući da je klasičan javnosektorski obrazac igranja tiho redefiniranje tko se računa (lista čekanja "riješena" reklasifikacijom tko čeka) umjesto poboljšanja temeljne usluge.

## Primjeri

**Veliko poduzeće.** Maloprodajna tehnološka tvrtka postavila je cilj od 99% automatizirane pokrivenosti testovima kroz sve usluge, vezan uz tromjesečnu ocjenu kvalitete na razini tima korištenu u tromjesečnim pregledima. Unutar dva kvartala pokrivenost je dosegla 99%, a stopa incidenata porasla. Revizija je pronašla timove koji pišu trivijalne testove, tvrdeći da funkcija vraća bez bacanja iznimke, isključivo da zadovolje alat za pokrivenost, dok se stvarno testiranje rubnih slučajeva uopće nije poboljšalo. Popravak je zamijenio sirovi cilj pokrivenosti uparenom metrikom: pokrivenost plus rezultat mutacijskog testiranja (tema 4.2) koji mjeri hvataju li testovi doista ubrizgane greške, što je mnogo teže jeftino igrati.

**Vlada.** Agencija države za osiguranje od nezaposlenosti mjerena je prema medijanu dana do prve isplate, objavljenom njezinu zakonodavnom tijelu. Pod pritiskom da pogodi cilj, jedan regionalni ured počeo je tiho reklasificirati teže obradive zahtjeve kao "nepotpune" i isključivati ih iz nazivnika, zbog čega je objavljeni medijan izgledao izvrsno dok su neki podnositelji čekali daleko dulje nego što je izvješće sugeriralo. Neovisna revizija same definicije, a ne samo broja, otkrila je praksu. Popravak agencije zamrznuo je definiciju, javno objavio kriterije isključivanja i dodao metriku zaštitne ograde koja prati samu stopu nepotpunih zahtjeva, tako da bi skok reklasifikacije sada bio vidljiv umjesto skriven.

## Poslovni argument: motivi, ROI i TCO

Povrat ozbiljnog shvaćanja Goodhartova zakona je izbjegnuti ponovni rad. Organizacija koja unaprijed dizajnira zaštitne ograde troši skroman dodatni trud definirajući drugu metriku uz prvu. Organizacija koja preskoči taj korak često potroši cijeli kvartal ili više pogrešno usmjerenog truda prije nego izobličenje izađe na vidjelo, nakon čega slijedi mnogo teži trošak poništavanja igranog ponašanja i ponovne izgradnje povjerenja u broj. Gornji maloprodajni primjer je tipičan: jeftino za spriječiti, skupo za popraviti.

Ukupni trošak vlasništva zaštitne ograde nije besplatan: to je druga metrika koju treba definirati, instrumentirati i pregledavati. No taj je trošak malen i fiksan u usporedbi s neograničenim troškom poticaja koji mjesecima tiho nagrađuje pogrešno ponašanje prije nego itko primijeti. Svaka tema nakon ove uračunava taj kompromis, zbog čega se uparivanje zaštitnom ogradom pojavljuje kao preporuka kroz ostatak ove knjige, a ne samo ovdje.

## Anti-obrasci i zamke

- **Objava potaknute metrike bez zaštitne ograde:** najčešći pojedinačni uzrok izobličene nadzorne ploče u ovoj knjizi.
- **Tretiranje igranja kao osobnog nedostatka:** okrivljuje pojedince za racionalan odgovor na loše dizajniran poticaj i ništa ne popravlja.
- **Revizija broja, ali nikad definicije:** klasičan javnosektorski način neuspjeha, kad metrika izgleda dobro jer se tiho promijenilo tko se računa.
- **Pretpostavka da će metrika koja je radila kao dijagnostička ostati sigurna kad postane evaluacijska:** izloženost se mijenja čim se nagrada veže, čak i ako se ništa drugo o metrici ne promijeni.
- **Dizajniranje zaštitne ograde tek nakon prvog incidenta igranja:** popravak koji stiže nakon što je šteta povjerenju već učinjena.
- **Ignoriranje udaljenosti:** pretpostavka da će se metrika čitati onako kako je dizajner namjeravao nakon što otputuje nekoliko slojeva upravljanja ili javnog izvješća od njega.

## Model zrelosti

- **Razina 1, Pokretanje:** Metrike se potiču ad hoc, bez razmatranja rizika igranja, a izobličenje se otkriva tek nakon što kvaliteta ili povjerenje vidljivo pate.
- **Razina 2, Razvoj:** Neki timovi prepoznaju igranje naknadno i neformalno se prilagođavaju, ali nema dosljedne prakse unaprijednog dizajniranja zaštitnih ograda.
- **Razina 3, Standardizacija:** Svaka potaknuta metrika u cijeloj organizaciji zahtijeva dokumentiranu zaštitnu ogradu prije odobrenja, a četiri obrasca igranja su imenovana i poučavana.
- **Razina 4, Upravljanje:** Rizik igranja aktivno se prati: definicije se povremeno revidiraju, parovi zaštitnih ograda pregledavaju hvataju li još izobličenje, a incidenti igranja prate se kao metrika sama po sebi.
- **Razina 5, Orkestracija:** Organizacija tretira Goodhartov zakon kao stalno dizajnersko ograničenje, automatski pregledavano kad god se predloži nova metrika, i može pokazati konkretne redizajne koji su spriječili izobličenje prije nego se dogodilo, a ne samo nakon.

## Ideje za raspravu

1. Koja je najbitnija metrika u našoj organizaciji koja danas nema zaštitnu ogradu?
2. Jesmo li ikad vidjeli broj koji se poboljšava dok se stvarnost pogoršava?
3. Tko bi primijetio da se definicija iza jedne od naših javnih metrika tiho promijenila?
4. Kojem od četiri obrasca igranja (prag, definicija, vrijeme, zamjena) je naša organizacija najsklonija?
5. Što bi nas koštalo, u povjerenju, otkriti da se glavna metrika igrala godinu dana?

## Ključni zaključci

- **Goodhartov zakon:** mjera koja postane cilj prestaje biti dobra mjera, i to vrijedi za svaku metriku u ovoj knjizi.
- Igranje je **racionalan odgovor na poticaj**, a ne mana karaktera; popravite dizajn poticaja, a ne ljude.
- Preferirajte **omjere, stope i kohorte** umjesto sirovih brojanja gdje god hvataju isto ponašanje.
- Svaka potaknuta metrika treba **zaštitnu ogradu**, dizajniranu istodobno, a ne dodanu nakon što se izobličenje otkrije.
- Pazite na četiri obrasca igranja po imenu: **igranje praga, definicije, vremena i zamjene**.
- **Udaljenost** između dizajnera metrike i osobe čije ponašanje oblikuje povećava rizik izobličenja; držite je kratkom gdje možete.

## Reference i dodatna literatura

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience" (1975): podrijetlo Goodhartova zakona.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University System" (1997): široko citirana preformulacija, "kad mjera postane cilj, prestaje biti dobra mjera."
- *Seeing Like a State*, autor James C. Scott (kako čitljive metrike izobličuju sustave koje mjere, na razini nacija).
- *The Tyranny of Metrics*, autor Jerry Z. Muller (cjelovita obrada fiksacije na metrike i njezinih troškova kroz mnoga zanimanja).
- *Lean Analytics*, autori Alistair Croll i Benjamin Yoskovitz (isprazne naspram djelotvornih metrika i dizajn zaštitnih ograda u kontekstu startupa).
- Smjernice američkog Government Accountability Office (GAO) o mjerenju učinka i GPRA Modernization Act: izvještavanje o učinku u javnom sektoru i rizik igranja.
