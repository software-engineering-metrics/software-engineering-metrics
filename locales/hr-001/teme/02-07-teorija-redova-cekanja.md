# 2.7 Teorija redova čekanja

## Pregled i motivacija

**[Teorija redova čekanja](https://en.wikipedia.org/wiki/Queueing_theory)** je matematičko proučavanje redova čekanja. Zvuči kao čudan izbor za knjigu o metrikama softverskog inženjerstva dok ne primijetite koliko je cjevovod isporuke zapravo red: pull request koji čeka recenzenta, commit koji čeka CI runner, tiket koji čeka da ga netko preuzme, poruka korisničke podrške koja čeka odgovor. Tema 2.4 već je uvela opterećenje toka i vrijeme toka i pokazala da preopterećenje toka vrijednosti naglo usporava isporuku, a teme 2.5 i 2.6 pokazale su da je većina vremena isporuke vrijeme čekanja, a ne vrijeme rada. Teorija redova čekanja je temeljna matematika koja objašnjava zašto je sve to istina, a ne samo uočeni obrazac.

Najkorisniji rezultat je **[Littleov zakon](https://en.wikipedia.org/wiki/Little%27s_law)**, teorem koji je 1961. dokazao istraživač operacija John Little: prosječan broj stavki u stabilnom sustavu jednak je prosječnoj stopi kojom stavke stižu, pomnoženoj prosječnim vremenom koje svaka stavka provede u sustavu. Tema 2.4 već je koristila ovaj rezultat pod vlastitim nazivima Flow Frameworka, opterećenje toka jednako je stopi dolaska puta vrijeme toka. U širem rječniku ove knjige čita se i kao posao u tijeku (tema 2.5) jednak je stopi dolaska novog posla pomnoženoj cycle timeom (tema 2.6). To nije pravilo palca niti korelacija uočena u nekim studijama. To je dokaz koji vrijedi za svaki stabilni red, bez obzira na to što red obrađuje ili kako odlučuje na čemu će dalje raditi.

Za velik tim ta je općenitost poanta. Littleov zakon daje vam provjeru ispravnosti koja radi identično bilo da je red kanban ploča, posrednik poruka ili zajednički CI cjevovod. Ako vaš izmjereni posao u tijeku, stopa dolaska i cycle time ne zadovoljavaju otprilike jednadžbu, jedan od vaša tri broja je pogrešan, obično zbog nedosljedne definicije što se računa kao "u tijeku" ili "stiglo". Poduzeća i vladine organizacije vode desetke takvih redova odjednom, zajedničke skupove pregleda koda, zajednička testna okruženja, zajedničke odbore za odobrenje, a Littleov zakon je najjeftiniji dostupan alat za hvatanje loše definicije metrike prije nego pokrene lošu odluku o osoblju ili procesu.

## Ključna načela

- **Littleov zakon je dokaz, a ne heuristika.** Posao u tijeku jednak je stopi dolaska puta cycle time, za svaki stabilni red, i brza je provjera jesu li vaše metrike isporuke interno dosljedne.
- **Iskorištenost ne raste linearno s vremenom čekanja.** Kako se zajednički resurs približava punoj iskorištenosti, kašnjenje u redu raste naglo, a ne postupno. Resurs koji radi na 95% zauzetosti često čeka mnogo puta dulje od onog na 80%, a ne samo "malo gore".
- **Prosjek reda skriva njegov najgori slučaj.** Izvještavanje samo srednjeg vremena čekanja skriva dugi, bolni rep blizu kapaciteta, upravo ono na što tema 1.6 upozorava kad je riječ o korištenju percentila umjesto prosjeka.
- **Način definiranja reda može se igrati jednako lako kao i svaka druga metrika.** Hoće li se nešto računati kao "stiglo", "u tijeku" ili "posluženo" je izbor i može se podesiti da laska nadzornoj ploči bez promjene onoga što se zapravo događa s poslom.
- **Cjevovod je obično red redova.** Cjevovod isporuke povezuje nekoliko faza u lanac, a najsporija faza određuje tempo cijelog lanca bez obzira koliko su brze ostale.

## Preporuke

### Koristite Littleov zakon za provjeru vlastitih brojeva prije povjerenja

Uzmite izmjereni prosječan posao u tijeku svog tima, njegovu prosječnu stopu dolaska novih stavki tjedno i njegov prosječan cycle time i provjerite je li posao u tijeku otprilike jednak stopi dolaska pomnoženoj cycle timeom. Kad nije, nemojte pretpostaviti da je teorija pogrešna. Potražite stvarni uzrok: granicu faze računatu nedosljedno, posao koji stoji "blokiran" ali se i dalje računa kao u tijeku ili stopu dolaska mjerenu preko drugog prozora od cycle timea. Ta jedna provjera hvata više loše instrumentacije nego što većina timova nađe na bilo koji drugi način.

### Izravno pratite iskorištenost za svaki zajednički resurs ograničenog kapaciteta

Prepoznajte resurse koje vaš cjevovod isporuke dijeli kroz mnoge timove, skup za pregled koda, CI klaster, staging okruženje, i izmjerite koliko je svaki zauzet kao udio dostupnog kapaciteta prije nego planirate da ga pokrećete blizu granice. Zajednička skupina recenzenata koja radi blizu punog kapaciteta proizvodi vremena čekanja u redu pregleda koja rastu daleko brže od skromnog povećanja potražnje koje ih je uzrokovalo, upravo dinamika iza savjeta teme 2.9 da se vrijeme do prvog pregleda prati kao vodeći pokazatelj.

### Odvojite stopu dolaska, stopu uspjeha, stopu neuspjeha i stopu preskakanja

Oduprite se sažimanju svega što napušta red u jedan broj "propusnosti" ili "stope usluge". Pratite četiri stvari odvojeno: koliko brzo posao stiže, koliko se njega uspješno dovrši, koliko ne uspije i treba ponovni rad i koliko je napušteno ili tiho odbačeno prije nego ga je itko dovršio. Cjevovod koji izgleda brz jer je njegova stopa preskakanja tiho porasla zapravo ne isporučuje više, a samo odvojeno praćenje ove četiri stope pokazat će vam to.

### Modelirajte višefazne cjevovode kao red redova

Tretirajte cjevovod isporuke, ili bilo koji višefazni proces, životni ciklus incidenta, cjevovod zapošljavanja, kao lanac redova umjesto jedne nediferencirane gomile "vremena". Ukupnu stopu dolaska određuje prva faza, ukupnu stopu dovršavanja zadnja faza, a ukupni brojevi pogrešaka i preskakanja cjevovoda zbroj su vlastitih brojeva svake faze. Ovo uokvirenje odmah vam govori u koju fazu vrijedi uložiti: onu s najgorom kombinacijom visoke iskorištenosti i visoke stope neuspjeha ili preskakanja, a ne onu koju je slučajno najlakše instrumentirati.

### Postavite osoblje i ograničenja WIP-a imajući na umu iskorištenost, a ne samo propusnost

Kad odlučujete koliko recenzenata ili CI runnera tim treba, nemojte dimenzionirati kapacitet da točno odgovara prosječnoj stopi dolaska. Red koji u prosjeku radi na 100% iskorištenosti ima praktički beskonačno vrijeme čekanja, jer su stvarni dolasci neujednačeni, a ne savršeno glatki. Namjerno planirajte rezervu i "naši recenzenti su gotovo uvijek zauzeti" tretirajte kao upozorenje o vremenima čekanja koja dolaze, a ne kao dokaz učinkovitog raspolaganja resursima.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Bez formalnog modela redova, osoblje po osjećaju | Brzo započeti; bez novog rječnika za tim | Dosljedno podcjenjuje kako vrijeme čekanja eksplodira blizu punog kapaciteta |
| Littleov zakon kao provjera ispravnosti postojećih metrika | Jeftino, ne traži nove alate, brzo hvata loše definicije | Samo provjerava dosljednost, sam po sebi ne dijagnosticira uzrok |
| Potpuna simulacija redova (distribucije dolazaka, više poslužitelja) | Najtočnije predviđanje ponašanja vremena čekanja pod opterećenjem | Traži stvarnu statističku vještinu i održavanje koje većina timova neće održati |
| Praćenje iskorištenosti na zajedničkim resursima bez dubljeg modeliranja | Jednostavno, djelotvorno, hvata najveći pojedinačni uzrok vremena čekanja koje izmiče kontroli | Ne govori ništa o tome zašto je iskorištenost visoka ili što učiniti s temeljnim uzrokom |

Središnja napetost je **strogost naspram usvajanja**. Potpuna simulacija redova daje najtočniji odgovor, ali gotovo nijedan inženjerski tim neće je izgraditi i održavati, a model kojem nitko ne vjeruje niti ga ažurira gori je od nikakvog modela. Littleov zakon i osnovno praćenje iskorištenosti odriču se nešto preciznosti ali ne traže specijaliziranu statističku vještinu i izravno se uklapaju u metrike koje tim već prikuplja za teme 2.4 do 2.6. Zadano koristite te jeftine, usvojive provjere, a punu simulaciju rezervirajte za rijedak slučaj gdje je jedan zajednički resurs, velika CI flota, specijalizirani skup za pregled, dovoljno skup da opravda ulaganje.

## Pitanja za raspravu s timom

1. **Zadovoljavaju li naš izmjereni posao u tijeku, stopa dolaska i cycle time zaista Littleov zakon, a ako ne, zašto?** Ovo je najbrža dostupna dijagnostika za lošu definiciju metrike. Prođite stvarne brojeve zajedno, i ako jednadžba otprilike ne vrijedi, pratite neslaganje do specifične definicijske nedosljednosti umjesto odbacivanja provjere.

2. **Koji zajednički resursi u našem cjevovodu isporuke rade blizu pune iskorištenosti i znamo li zaista njihov broj iskorištenosti?** Većina timova može imenovati resurs koji "uvijek djeluje zauzeto" ali nikad nije izravno izmjerila njegovu iskorištenost. Prepoznajte dva ili tri najograničenija zajednička resursa i nabavite stvaran broj za svaki.

3. **Miješamo li uspjeh, neuspjeh i preskakanje u jedan broj propusnosti i što bismo vidjeli kad bismo ih razdvojili?** Jedno brojanje "dovršenih stavki" može rasti čak i dok kvaliteta pada ili se posao tiho napušta. Preračunajte propusnost nedavnog razdoblja kao tri odvojena broja i raspravite što podjela otkriva što je miješani broj skrivao.

4. **Gdje je u našem cjevovodu pravo usko grlo, najsporija faza koja određuje tempo svemu nizvodno od nje?** Timovi često ulažu u ubrzavanje faze koju je najlakše poboljšati umjesto one koja zaista ograničava ukupnu propusnost. Prepoznajte fazu s najgorom kombinacijom visoke iskorištenosti i visoke stope neuspjeha ili preskakanja.

5. **Kad bismo dodali kapacitet našem najograničenijem zajedničkom resursu, bi li se vrijeme čekanja zaista poboljšalo ili bi se potražnja jednostavno proširila da ga popuni?** Ovo pitanje razdvaja istinski nedostatak kapaciteta od problema potražnje, a odgovor mijenja je li pravi popravak više ljudi, ograničenje WIP-a ili promjena načina na koji se posao prioritizira prije ulaska u red.

6. **Jesmo li ikad redefinirali što se računa kao "u tijeku" ili "stiglo" na način koji je nadzornu ploču učinio boljom bez promjene onoga što se zapravo dogodilo s poslom?** Vrijedi pitati iskreno i specifično, sa stvarnim primjerima iz zadnje godine, umjesto tretiranja kao hipotetske brige.

## Pogled po sektorima

**Startup.** S šačicom inženjera većina redova je dovoljno kratka da je formalna analiza redova pretjerana. Korisna navika je manja: primijetite kad je jedna osoba, često najstariji inženjer, postala de facto zajednički resurs na kojeg sve ostalo čeka i tretirajte to kao problem iskorištenosti vrijedan imenovanja čak i bez ikakvog formalnog modela iza toga.

**Malo poduzeće.** Tim malog poduzeća rijetko treba išta sofisticiranije od praćenja iskorištenosti na svoja jedan ili dva istinski zajednička resursa, često jedan recenzent ili jedan cjevovod postavljanja, i promatranja točke gdje "obično dostupan" tiho postaje "obično usko grlo". Proračunska tablica je dovoljna; posvećeni alati nisu potrebni na ovoj razini.

**Veliko poduzeće.** Zajednički resursi brzo se množe na razini poduzeća: središnji platformski tim, zajednički sigurnosni odbor za pregled, zajednička CI flota koja služi desetke produktnih timova. To su upravo resursi gdje praćenje iskorištenosti zarađuje svoje mjesto, jer jedan preopterećen zajednički resurs može tiho pogoršati vrijeme isporuke za svaki tim koji o njemu ovisi, a metrike nijednog pojedinog tima neće otkriti uzrok koji živi izvan njihova vlastitog cjevovoda.

**Vlada.** Programi isporuke više agencija i više dobavljača često usmjeravaju rad kroz zajedničke odbore za odobrenje, zajedničke procese sigurnosne akreditacije i zajednička testna okruženja koja nijedan tim ne kontrolira niti može sam promijeniti veličinu. Analiza redova tih zajedničkih vrata, stopa dolaska, kapacitet, iskorištenost, često je najjasniji dostupan dokaz za poslovni slučaj dodavanja kapaciteta ili promjene načina grupiranja posla prije nego stigne do vrata.

## Primjeri

**Veliko poduzeće.** Interni platformski tim jednog pružatelja oblačne infrastrukture primijetio je da je lead time promjena (tema 2.10) puzao prema gore kroz svaki produktni tim koji je ovisio o njegovoj zajedničkoj CI floti, iako nijedan pojedini tim nije promijenio način rada. Analiza iskorištenosti pokazala je da flota radi iznad 90% zauzetosti tijekom osnovnih sati, daleko iznad točke gdje teorija redova predviđa da vrijeme čekanja raste naglo, a ne postupno. Platformski tim dodao je CI kapacitet i uveo politiku pravednog dijeljenja raspoređivanja da nijedan pojedini tim ne može monopolizirati red. Medijan vremena čekanja CI-a pao je za više od pola unutar mjesec dana, dokaz da je usko grlo cijelo vrijeme bio zajednički, nevidljivi red.

**Vlada.** Tim digitalne usluge nacionalne agencije za dozvole dvije je godine pratio obradu prijava kao jedan broj propusnosti "zatvorenih slučajeva tjedno", a broj je izgledao stabilno. Pomnija analiza, razdvajanjem tog broja na odobrene, odbijene i od podnositelja napuštene nakon dugih kašnjenja slučajeve, otkrila je da se stopa napuštanja gotovo utrostručila u istom razdoblju dok su odobrenja ostala ravna. Littleov zakon, primijenjen na red službenika za slučajeve, pokazao je da je posao u tijeku narastao daleko iznad onoga što je navedeno prosječno vrijeme obrade impliciralo, što znači da su se slučajevi tiho gomilali u statusu koji se nije računao kao "čekanje". Agencija je restrukturirala svoje definicije praćenja slučajeva da iskreno broje svaki otvoreni slučaj i dodala kapacitet službenika dimenzioniran da drži iskorištenost ispod 85%, sada praćeno kao stalni operativni cilj uz broj propusnosti.

## Poslovni argument: motivi, ROI i TCO

Povrat primjene osnovne analize redova je da pretvara "cjevovod djeluje spor" u specifičnu, obranjivu odluku, dodajte rezervu ovom zajedničkom resursu, razdvojite ovu miješanu metriku na njezine prave komponente, umjesto nejasnog poticaja da se "radi brže" koji promašuje stvarni uzrok. Gornji primjer oblačne infrastrukture, prepolovljeno vrijeme čekanja iz popravka kapaciteta i raspoređivanja umjesto bilo kakve promjene ponašanja pojedinih timova, obrazac je koji ova analiza pouzdano proizvodi: popravak je gotovo uvijek jeftiniji od traženja od svakog nizvodnog tima da se brže kreće oko uskog grla koje ne vidi.

Ukupni trošak usvajanja je istinski nizak. Littleov zakon i praćenje iskorištenosti ne traže nove alate osim onoga što vam teme 2.4 do 2.6 već traže da prikupljate: stopu dolaska, posao u tijeku i cycle time. Ulaganje je uglavnom analitička disciplina, međusobna provjera brojeva i povremeni pregled iskorištenosti zajedničkih resursa prije nego postanu sljedeća neobjašnjena regresija lead timea organizacije.

## Anti-obrasci i zamke

- **Dimenzioniranje kapaciteta zajedničkog resursa da točno odgovara prosječnoj stopi dolaska:** jamči visoku iskorištenost i vremena čekanja koja izmiču kontroli kad god je potražnja makar nakratko neujednačena.
- **Izvještavanje samo srednjeg vremena čekanja, nikad percentila:** skriva dugi rep koji je najvažniji ljudima koji čekaju u njemu.
- **Miješanje uspjeha, neuspjeha i preskakanja u jedan broj propusnosti:** vektor igranja u središtu ove teme. Tim pod pritiskom može učiniti propusnost zdravom izgledajućom puštajući da stopa preskakanja tiho raste, napušteni tiketi, tiho odbačeni zahtjevi, posao koji se nikad ne broji kao neuspjeh. Zaštitna ograda je pratiti stopu dolaska, uspjeha, neuspjeha i preskakanja kao četiri odvojena, vidljiva broja, ista disciplina koju tema 1.2 traži za svaku metriku u ovoj knjizi, da rastuća stopa preskakanja ne može sakriti iza ravnog grafikona propusnosti.
- **Tretiranje "naši ljudi su uvijek zauzeti" kao kompliment:** to je simptom visoke iskorištenosti, vodećeg uzroka dugih, nepredvidivih vremena čekanja.
- **Redefiniranje "u tijeku" da se tiho smanji posao u tijeku:** premješta posao u nebrojano stanje, "blokirano", "na čekanju", bez promjene koliko dugo traje dovršiti i razbija provjeru Littleova zakona koja bi ga inače uhvatila.
- **Pretpostavka da model redova ne treba održavanje nakon izgradnje:** obrasci dolazaka i kapacitet stalno se mijenjaju, a zastarjeli model proizvodi samouvjereno pogrešna predviđanja.

## Model zrelosti

- **Razina 1, Pokretanje:** Nijedan red se izričito ne mjeri; vrijeme čekanja raspravlja se anegdotalno kao "stvari djeluju sporo".
- **Razina 2, Razvoj:** Stopa dolaska, posao u tijeku i cycle time prate se za barem jedan cjevovod, ali se nikad ne provjeravaju prema Littleovu zakonu ni prema iskorištenosti zajedničkih resursa.
- **Razina 3, Standardizacija:** Littleov zakon je rutinska provjera dosljednosti kroz cjevovode isporuke, a iskorištenost se izričito prati za najznačajnije zajedničke resurse.
- **Razina 4, Upravljanje:** Stopa uspjeha, neuspjeha i preskakanja prate se odvojeno za svaki značajan red, a odluke o kapacitetu koriste ciljeve iskorištenosti, a ne samo prosječnu potražnju.
- **Razina 5, Orkestracija:** Organizacija modelira svoje glavne cjevovode kao redove redova, sustavno prepoznaje prava usko grla i može pokazati specifične promjene kapaciteta ili procesa napravljene zbog analize redova, s mjerljivim poboljšanjem vremena čekanja.

## Ideje za raspravu

1. Odaberite jedan od naših cjevovoda isporuke i provjerite zadovoljavaju li njegovi brojevi danas Littleov zakon.
2. Imenujte jedini zajednički resurs u našoj organizaciji za koji bi se većina složila da je "uvijek zauzet" i nađite njegov stvarni broj iskorištenosti.
3. Kako bi izgledao naš grafikon propusnosti kad bismo ga za zadnji kvartal razdvojili na stope uspjeha, neuspjeha i preskakanja?
4. Kad bismo morali dodati kapacitet točno jednom zajedničkom resursu ove godine, kojem i koji bi dokaz to opravdao?

## Ključni zaključci

- **Littleov zakon**, posao u tijeku jednak je stopi dolaska puta cycle time, je dokaz, a ne heuristika, i najjeftinija je dostupna provjera jesu li vaše metrike isporuke interno dosljedne.
- **Vrijeme čekanja raste naglo, a ne postupno, kako se iskorištenost približava punom kapacitetu.** "Uvijek zauzeti" tretirajte kao upozorenje, a ne kompliment.
- Pratite **stopu dolaska, stopu uspjeha, stopu neuspjeha i stopu preskakanja** odvojeno; miješanje u jedan broj propusnosti središnji je vektor igranja ove teme.
- Modelirajte višefazni cjevovod kao **red redova** i ulažite u fazu s najgorom kombinacijom visoke iskorištenosti i visoke stope neuspjeha ili preskakanja, a ne u onu koju je najlakše poboljšati.
- Preferirajte jeftine, usvojive provjere, **Littleov zakon i praćenje iskorištenosti**, umjesto potpune simulacije redova koju malo timova održava.

## Reference i dodatna literatura

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
