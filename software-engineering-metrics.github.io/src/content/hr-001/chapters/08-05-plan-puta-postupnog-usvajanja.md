# 8.5 Plan puta postupnog usvajanja

## Pregled i motivacija

Ova tema zaključuje 8. dio, i sadržajni dio ove knjige, pitanjem koje si vjerojatno postavlja svaki čitatelj koji je dogurao dovde: s obzirom na sve što ova knjiga pokriva, četrdeset sedam tema koje obuhvaćaju isporuku, iskustvo programera, kvalitetu koda, poslovne ishode, pouzdanost, sigurnost i pomak ere umjetne inteligencije, odakle organizacija zapravo počinje. Iskren odgovor koji ova tema daje je: ne svugdje odjednom. [Uvođenje velikim praskom](https://en.wikipedia.org/wiki/Big_bang_adoption) cijelog opsega ove knjige, pokušano odjednom, izravno krši središnje smjernice teme 8.3, jer je sveobuhvatan program metrika uveden preko noći upravo vrsta promjene koja izaziva strah i igranje umjesto povjerenja.

Ova tema umjesto toga pruža konkretan, fazan slijed, izgrađen na jednostavnom, dosljednom načelu koje se ponavlja kroz ovu knjigu: počnite s temeljima, dokažite vrijednost u uskom opsegu, zatim se namjerno proširite, nikad ne preskačući rad na upravljanju i kulturnom povjerenju iz teme 1.4 i teme 8.3 u korist skakanja ravno na sofisticirane, sveobuhvatne metrike. Taj slijed nije proizvoljan; slijedi strukturu ovisnosti koju uspostavljaju vlastiti dijelovi ove knjige, temelji 1. dijela doista moraju doći prvi, jer svaki kasniji dio pretpostavlja upravljanje, usmjerenost na ishode i statističku pismenost koje uspostavljaju teme 1.1 do 1.6.

Za velike timove fazan plan puta je ono što puni opseg ove knjige čini ostvarivim umjesto preopterećujućim. Poduzeća mogu koristiti slijed ove teme za planiranje istinski višekvartalnog ili višegodišnjeg uvođenja programa metrika s realističnim međukoracima; vladine organizacije, koje često trebaju opravdati ulaganje u metrike proračunskom ili nadzornom procesu postupno, a ne kao jedan veliki zahtjev, mogu koristiti faze ove teme kao prirodne kontrolne točke za pokazivanje vrijednosti i traženje nastavka ulaganja.

## Ključna načela

- **Najprije temelji, uvijek.** Upravljanje (tema 1.4), usmjerenost na ishode (tema 1.3) i izgradnja kulturnog povjerenja (tema 8.3) ne smiju se preskočiti u korist skakanja ravno na sofisticirane metrike.
- **Dokažite vrijednost u uskom opsegu prije proširenja.** Jedan tim ili jedna obitelj metrika, dobro učinjeni i pouzdani, jači su temelj od sveobuhvatnog uvođenja loše učinjenog.
- **Redoslijed prema ovisnosti, a ne prema uočenoj važnosti.** Neke obitelji metrika u ovoj knjizi ovise o temeljnom radu koji prvo uspostavljaju druge teme.
- **Svaka faza treba proizvesti pokazivi, izvjestivi rezultat** koji opravdava nastavak ulaganja u sljedeću fazu.
- **Ovo je plan puta za prilagodbu, a ne kruta, univerzalna uputa.** Specifično polazište i prioriteti vaše organizacije trebaju oblikovati stvarni tempo.

## Preporuke

### Faza 1: Temelji i upravljanje (1. dio)

Prije instrumentiranja ijedne obitelji metrika, uspostavite disciplinu upravljanja koju opisuje tema 1.4: predložak povelje o metrikama, jasnu politiku dijagnostičko-naspram-evaluativno (tema 1.1) i osnove statističke pismenosti iz teme 1.6 podijeljene kroz sve koji će tumačiti podatke. Ova faza još ne proizvodi nadzorne ploče; proizvodi organizacijske temelje o kojima ovisi svaka kasnija faza. Preskakanje ove faze radi bržeg napretka je najčešći pojedinačni način na koji se smjernice ove knjige potkopavaju u praksi, jer svaka kasnija metrika nasljeđuje kakvu god kvalitetu upravljanja, ili njezin nedostatak, ova faza uspostavi.

### Faza 2: Jedan pilot tim, DORA metrike, samo dijagnostički (2. dio)

Odaberite jedan tim, idealno voljan, angažiran, a ne nametnut, i instrumentirajte DORA metrike iz 2. dijela, koristeći automatiziranu instrumentaciju (tema 1.5) umjesto samoprijave, u čisto dijagnostičkom načinu izravno slijedeći smjernice izgradnje povjerenja iz teme 8.3. Vodite to barem jedan cijeli kvartal prije proširenja i koristite ga kao poligon za svoj predložak povelje upravljanja i pristup oblikovanju nadzorne ploče (tema 8.1) prije obvezivanja na bilo koje u većem opsegu.

### Faza 3: Proširite metrike isporuke na cijelu organizaciju, dodajte iskustvo programera (2., 3. dio)

Kad pilot pokaže istinsku vrijednost i, ključno, održano povjerenje (bez incidenata zloupotrebe ili jedan dobro vođen prema smjernicama teme 8.3), proširite DORA instrumentaciju na dodatne timove i uvedite prvu anketu o iskustvu programera (tema 3.7) u cijeloj organizaciji. Ova faza je mjesto gdje disciplina dijagnostičko-naspram-evaluativno prolazi prvi pravi test u velikom opsegu, a pažljivo njezino održavanje ovdje postavlja ton za sve što slijedi.

### Faza 4: Kvaliteta koda i metrike ishoda (4., 5. dio)

Uz uspostavljene i pouzdane temelje isporuke i iskustva programera, dodajte metrike kvalitete koda iz 4. dijela, prioritizirajući analizu žarišta (tema 4.3) i praćenje tehničkog duga (tema 4.5) kao polazišta najveće poluge, i počnite graditi infrastrukturu telemetrije ishoda za koju tema 7.4 tvrdi da bi na kraju trebala biti težište vašeg programa, počevši sa stopom pobjeglih grešaka (tema 5.1) i usvajanjem značajki (tema 5.2) kao najizvedivijim metrikama ishoda za prvo instrumentiranje.

### Faza 5: Pouzdanost, sigurnost i rekalibracija za doba umjetne inteligencije (6., 7. dio)

Uspostavite formalne SLO-ove i proračune pogrešaka (tema 6.1) za svoje najkritičnije usluge, izgradite praksu metrika incidenata bez okrivljavanja (tema 6.2) i provedite provjeru metrika za doba umjetne inteligencije koju preporučuje tema 7.1 ako je vaša organizacija usvojila, ili usvaja, alate za razvoj uz pomoć umjetne inteligencije. Ova faza često teče djelomično paralelno s Fazom 4, a ne strogo slijedno, jer rad na pouzdanosti i sigurnosti često ima vlastitu neovisnu hitnost.

### Trajno: objedinjena procjena zrelosti i kontinuirano ulaganje

Kad su osnovne faze uspostavljene, usvojite objedinjenu procjenu zrelosti iz teme 8.4 kao ponavljajuću, godišnju praksu, koristeći njezine nalaze za usmjeravanje trajnog ulaganja umjesto tretiranja plana puta kao završenog čim je svaka faza tehnički dotaknuta. Program metrika je trajna organizacijska sposobnost, a ne projekt s definiranim datumom završetka, a ova trajna faza izravno odražava tu stvarnost.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Uvođenje velikim praskom, sveobuhvatno | Brza, sveobuhvatna pokrivenost od početka | Visok rizik izazivanja straha i igranja (tema 8.3); nema dokazanog temelja upravljanja |
| Fazno uvođenje, najprije temelji | Gradi povjerenje i upravljanje prije proširenja opsega; svaka faza se dokazuje | Sporije do pune pokrivenosti; traži trajnu, višekvartalnu predanost |
| Fazno uvođenje, najprije metrike (preskakanje upravljanja) | Brži početni rezultati nadzorne ploče | Nasljeđuje slabo upravljanje u svaku kasniju fazu; viši dugoročni rizik |
| Ad hoc, oportunističko usvajanje bez plana puta | Fleksibilno, odgovara na neposredne potrebe | Proizvodi nedosljednu, teško upravljivu pokrivenost i ponavlja pogreške fazu po fazu |

Središnja napetost je **brzina do sveobuhvatne pokrivenosti naspram slijeda s temeljima na prvom mjestu**. Organizacije pod pritiskom da brzo pokažu rezultate u iskušenju su preskočiti rad upravljanja iz Faze 1 i skočiti izravno na instrumentiranje metrika, ali kumulativni argument ove knjige, od discipline upravljanja teme 1.4 do smjernica izgradnje povjerenja teme 8.3, je da preskakanje temelja proizvodi brži ali temeljno slabiji program. Riješite napetost predanošću faznom slijedu i korištenjem pokazivog rezultata svake faze (ključna preporuka teme 8.5) da opravdate nastavak ulaganja umjesto pokušaja pokazivanja sveobuhvatnih rezultata prije nego ih temelji mogu podržati.

## Pitanja za raspravu s timom

1. **Gdje naša organizacija zapravo stoji u ovom faznom slijedu upravo sada, iskreno procijenjeno?** Preslikajte svoje trenutno stanje na pet faza izravno; mnoge organizacije, iskreno procijenjene, otkriju da imaju instrumentirane metrike iz kasnije faze a da nisu istinski dovršile temeljne ranije.

2. **Jesmo li preskočili temelj upravljanja iz Faze 1 u korist izravnog prelaska na instrumentaciju i ako jesmo, što nas je to koštalo?** To se izravno povezuje s procjenom zrelosti teme 8.4; slab temelj upravljanja otkriven kasno skup je za naknadno popraviti.

3. **Kako bi izgledao istinski, voljan pilot tim za nas, ako ga još nismo vodili?** Identificirajte specifičan, stvaran kandidatski tim umjesto ostavljanja apstraktnim i raspravite što bi ga činilo dobrim kandidatom.

4. **Koji je pokazivi rezultat svaka faza koju smo dovršili zapravo proizvela i jesmo li ga iskoristili da opravdamo ulaganje u sljedeću fazu?** Ako ne možete ukazati na specifičan, priopćen rezultat dovršene faze, taj je jaz vrijedno imenovati.

5. **Teku li Faza 4 i Faza 5 u primjerenoj paraleli za nas ili se jedna zanemaruje u korist druge?** Raspravite treba li specifičan profil rizika vaše organizacije, više usmjeren na isporuku ili više na pouzdanost, oblikovati taj paralelni slijed drugačije od zadanog koji ova tema opisuje.

6. **Jesmo li uspostavili trajnu, ponavljajuću praksu procjene zrelosti iz teme 8.4 ili naš plan puta efektivno završava kad su početne faze tehnički dovršene?** Plan puta bez ove trajne faze riskira tretiranje programa metrika kao završenog projekta umjesto trajne sposobnosti kakva ova knjiga tvrdi da mora biti.

## Pogled po sektorima

**Startup.** Ovaj puni, višefazni plan puta vjerojatno se može znatno sažeti, jer mala organizacija može proći kroz temeljno upravljanje i pilot faze u tjednima umjesto kvartalima. Ne preskačite Fazu 1 potpuno ni u malom opsegu, jer su navike upravljanja uspostavljene rano daleko lakše održati nego naknadno ugraditi kako organizacija raste.

**Malo poduzeće.** Prilagodite tempo plana puta svojem stvarnom kapacitetu umjesto pokušaja svake faze u slijedu koji ova tema opisuje; malo poduzeće može razumno stati nakon Faze 2 ili 3, s metrikama isporuke i iskustva programera, i odgoditi sofisticiraniji rad na ishodima i pouzdanosti u 4. do 6. dijelu dok organizacija ne naraste dovoljno da ga istinski treba i podržava.

**Veliko poduzeće.** Planirajte ovaj plan puta izričito kao višekvartalni ili višegodišnji program s realističnim međukoracima i koristite pokazivi rezultat svake faze kao formalnu kontrolnu točku za osiguravanje nastavka pokroviteljstva izvršnog vodstva i proračuna, umjesto pokušaja opravdanja cijelog opsega unaprijed u jednom poslovnom argumentu.

**Vlada.** Koristite faze ove teme kao prirodne, postupne kontrolne točke za izvještavanje proračunskom ili nadzornom tijelu, tražeći nastavak ulaganja na svakoj granici faze na temelju pokazanog, dokumentiranog rezultata prethodne faze, umjesto jednog velikog zahtjeva unaprijed koji može naići na više skepticizma ili poteškoća u nabavi.

## Primjeri

**Veliko poduzeće.** Tvrtka za zdravstvenu tehnologiju izričito je usvojila ovaj plan puta kao strukturirajući okvir svog programa metrika, dovršivši temelj upravljanja Faze 1 tijekom šest tjedana, vodeći DORA pilot jednog tima jedan cijeli kvartal i tek tada se proširivši na punu pokrivenost metrikama isporuke u cijeloj organizaciji u Fazi 3, otprilike pet mjeseci nakon početka. Namjernim tempiranjem uvođenja na taj način tvrtka je izbjegla obrazac igranja potaknutog strahom koji tema 8.3 opisuje kao rizik bržih, manje disciplinskih uvođenja, a njezin pilot tim iz Faze 2 specifično je postao neformalni interni zagovornik proširenja programa, jer je iz prve ruke doživio da je predanost samo dijagnostici zaista bila poštovana kroz cijeli kvartal pilota.

**Vlada.** Agencija za državne tehnologije izričito je koristila faznu strukturu ove teme za redoslijed proračunskih zahtjeva svom nadzornom odboru, tražeći financiranje Faze 1 i Faze 2 kao početno, skromno pilot ulaganje, zatim se vraćajući odboru s dokumentiranim rezultatima Faze 2, poboljšanom učestalošću postavljanja i stabilnom stopom neuspjeha promjena za pilot tim, kao konkretnim dokazom koji podupire veći zahtjev za financiranje Faza 3 i 4 sljedećeg proračunskog ciklusa. Taj postupni pristup financiranju utemeljen na dokazima uspio je tamo gdje je raniji, sveobuhvatniji zahtjev unaprijed za cijeli opseg programa metrika agencije prethodno odbijen kao prevelik i nedovoljno opravdan pokazanim rezultatima.

## Poslovni argument: motivi, ROI i TCO

Povrat faznog plana puta s temeljima na prvom mjestu je program metrika koji zaista radi, pouzdan, dobro upravljan, istinski korišten za donošenje odluka, umjesto sveobuhvatno izgledajućeg ali strahom pokvarenog ili slabo upravljanog programa koji brže uvođenje riskira proizvesti. Gornji primjer zdravstvene tehnologije to izravno pokazuje: namjerno tempiranje proizvelo je istinsko povjerenje i internu podršku koje bi brže uvođenje vjerojatno potkopalo.

Ukupni trošak vlasništva je vrijeme: ovaj plan puta istinski traje dulje do punog opsega nego što bi uvođenje velikim praskom. Taj trošak vremena je izravna, nužna cijena temelja povjerenja i upravljanja za koje se ova cijela knjiga zalaže od svojih uvodnih tema, a gornji vladin primjer pokazuje istinsku, praktičnu sekundarnu korist: postupne faze utemeljene na dokazima često je lakše financirati i opravdati nego jedan veliki, nedokazani zahtjev unaprijed.

## Anti-obrasci i zamke

- **Uvođenje velikim praskom, sveobuhvatno, pokušano odjednom:** krši središnje smjernice teme 8.3 i riskira izazivanje straha i igranja od početka.
- **Preskakanje temelja upravljanja iz Faze 1 radi bržeg napretka:** nasljeđuje slabo upravljanje u svaku kasniju fazu, skupo za naknadno popraviti.
- **Odabir nevoljnog ili nametnutog pilot tima za Fazu 2:** potkopava svrhu izgradnje povjerenja kojoj istinski pilot treba služiti.
- **Neproizvodnja ili nepriopćavanje pokazivog rezultata svake faze:** gubi bazu dokaza potrebnu za opravdanje nastavka ulaganja u sljedeću fazu.
- **Tretiranje plana puta kao završenog čim je svaka faza tehnički dotaknuta:** propušta trajnu praksu procjene zrelosti koju tema 8.4 preporučuje kao trajnu, a ne jednokratnu disciplinu.
- **Kruto slijeđenje zadanog redoslijeda ove teme bez obzira na stvarni profil rizika vaše organizacije:** ovaj plan puta treba prilagoditi, a ne mehanički primijeniti bez prosudbe.

## Model zrelosti

- **Razina 1, Pokretanje:** Plan puta ne postoji; usvajanje metrika, gdje se uopće događa, je ad hoc i bez redoslijeda.
- **Razina 2, Razvoj:** Neke faze su pokušane, ali je temeljni rad na upravljanju preskočen ili nepotpun, a rezultati faza se ne dokumentiraju sustavno.
- **Razina 3, Standardizacija:** Fazni plan puta koji slijedi slijed s temeljima na prvom mjestu iz ove teme je dokumentiran i aktivno se slijedi, a svaka faza proizvodi pokazivi rezultat.
- **Razina 4, Upravljanje:** Rezultati faza sustavno se koriste za opravdanje nastavka ulaganja, a plan puta namjerno se prilagođava specifičnom profilu rizika i prioritetima organizacije.
- **Razina 5, Orkestracija:** Organizacija je dovršila cijeli plan puta i održava trajnu praksu procjene zrelosti iz teme 8.4 kao trajnu sposobnost, s dokazanom, višegodišnjom evidencijom fazno vođenog ulaganja u metrike koje gradi povjerenje.

## Ideje za raspravu

1. Gdje naša organizacija zapravo stoji u ovom faznom slijedu upravo sada?
2. Jesmo li preskočili ili skratili temeljnu fazu upravljanja i što nas je to koštalo?
3. Kako bi izgledao istinski, voljan pilot tim za naše sljedeće proširenje?
4. Koji pokazivi rezultat naše najnovije faze bi mogao opravdati naš sljedeći zahtjev za ulaganje?
5. Jesmo li uspostavili trajnu praksu procjene zrelosti ili naš plan puta efektivno završava?

## Ključni zaključci

- Usvajajte smjernice ove knjige **u fazama, najprije temelji**, nikad kao uvođenje velikim praskom koje riskira izazivanje straha i igranja.
- **Faza 1 (upravljanje) ne smije se preskočiti**; svaka kasnija faza nasljeđuje kakvu god kvalitetu upravljanja ova faza uspostavi.
- Koristite **istinski, voljan pilot tim** da dokažete vrijednost i izgradite povjerenje prije proširenja opsega na cijelu organizaciju.
- Svaka faza treba proizvesti **pokazivi, izvjestivi rezultat** koji opravdava nastavak ulaganja u sljedeću fazu.
- Tretirajte dovršetak plana puta kao početak **trajne, održane prakse** (ponavljajuća procjena zrelosti iz teme 8.4), a ne završenog projekta.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (baza dokaza za obitelji metrika koje ovaj plan puta slijedi).
- *Leading Change*, autor John P. Kotter (načela upravljanja organizacijskom promjenom primjenjiva na fazno uvođenje programa metrika).
- *The Lean Startup*, autor Eric Ries (ciklus izgradi-izmjeri-nauči na koji se oslanja pristup ove teme dokaži-vrijednost-pa-proširi).
- Smjernice američkog Ureda za državnu odgovornost (GAO) o mjerenju učinka i zakonu GPRA Modernization Act: praksa postupnog financiranja programa javnog sektora utemeljena na dokazima.
