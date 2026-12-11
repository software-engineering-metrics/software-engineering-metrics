# Što su metrike softverskog inženjerstva?

[Metrike softverskog inženjerstva](https://en.wikipedia.org/wiki/Software_metric) su kvantitativne mjere koje se koriste za procjenu, praćenje i poboljšanje kvalitete, učinkovitosti i utjecaja procesa, proizvoda i timova razvoja softvera. Kad se dobro rade, djeluju kao sustavni dijagnostički alati: otkrivaju operativna uska grla, opravdavaju otklanjanje tehničkog duga i usklađuju inženjersku aktivnost s konkretnim poslovnim ishodima. Kad se rade loše, iskrivljuju ponašanje, štete povjerenju i nagrađuju upravo pogrešne stvari.

Ova knjiga postoji jer većina timova poseže za metrikama prije nego što je odlučila *za što* je metrika. Nadzorna ploča se puni svime što je lako brojati, vodstvo počinje pitati "je li ovaj broj gore ili dolje" i unutar kvartala tim optimizira broj umjesto ishoda koji je trebao predstavljati. Taj neuspjeh ima ime, [Goodhartov zakon](https://en.wikipedia.org/wiki/Goodhart%27s_law): kad mjera postane cilj, prestaje biti dobra mjera. Svaka tema u ovoj knjizi napisana je s tim zakonom iza leđa.

## Dva temeljna okvira

Industrija se uglavnom okupila oko dva istraživački potkrijepljena okvira za mjerenje isporuke i zdravlja tima.

**[DORA metrike](https://dora.dev/guides/dora-metrics/)** (iz programa DevOps Research and Assessment) mjere propusnost i stabilnost sustava: učestalost postavljanja, lead time za promjene, stopu neuspjeha promjena i vrijeme oporavka od neuspjelog postavljanja. 2. dio ove knjige pokriva sve četiri u posvećenoj referentnoj temi, uz Flow Framework koji koristi za organizaciju metrika isporuke i toka općenito, jer DORA dobro mjeri mehaniku cjevovoda ali ne govori ništa o tome kakva vrijednost kroz cjevovod teče.

**[Okvir SPACE](https://queue.acm.org/detail.cfm?id=3454124)**, koji su stvorili istraživači iz Microsofta, GitHuba i Sveučilišta u Victoriji, uravnotežuje sirovu propusnost iskustvom programera kroz pet dimenzija: zadovoljstvo i dobrobit, učinak, aktivnost, komunikacija i suradnja te učinkovitost i tok. 3. dio pokriva ga u dubinu.

Uz ta dva okvira timovi prate lokalizirane metrike grupirane po domeni: metrike koda i kvalitete (4. dio), metrike proizvoda i poslovanja (5. dio) te metrike pouzdanosti, operacija i sigurnosti (6. dio). 7. dio bavi se pomakom koji je već u tijeku: alati generativne umjetne inteligencije učinili su sirovi izlaz koda gotovo besplatnim, što znači da nekoliko metrika na koje se industrija oslanjala desetljeće više ne znači ono što je nekad značilo.

## Za koga je ovo

Primarna publika su ljudi koji biraju što tim mjeri i zašto: inženjerski voditelji, staff i principal inženjeri, timovi platforme i DevOpsa te voditelji programa i proizvoda koji prvi put grade nadzornu ploču ili tablicu rezultata, ili popravljaju onu koja je počela iskrivljavati ponašanje. Sekundarna publika je svaki inženjer koji želi razumjeti zašto njegova organizacija prati to što prati i kako uzvratiti kad se metrika zloupotrebljava.

## Kako je čitati

Počnite ovdje, zatim pročitajte [uvod](introduction.md) o tome kako je knjiga organizirana ili skočite ravno na [sadržaj](table-of-contents.md). Svaka tema stoji sama za sebe: najprije navodi svoja načela, daje konkretne preporuke, imenuje kako se metrika koju pokriva igra i završava modelom zrelosti, pitanjima za raspravu i referencama. Ne morate čitati knjigu od korica do korica da biste je koristili.
