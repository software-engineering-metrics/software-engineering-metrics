# 7.4 Telemetrija ishoda kao nova sjeverna zvijezda

## Pregled i motivacija

Ova tema zaključuje 7. dio i, u stvarnom smislu, zaključuje argument koji ova cijela knjiga gradi od teme 1.3, jednom, izravnom tvrdnjom: kako generativna umjetna inteligencija čini sirovi izlaz jeftinim, **[telemetrija](https://en.wikipedia.org/wiki/Telemetry) ishoda**, kontinuirano, instrumentirano mjerenje stvarnih ishoda umjesto aktivnosti ili izlaza, prestaje biti jedna dobra praksa među nekoliko i postaje organizacijsko načelo oko kojeg se program metrika mora graditi. To nije nova ideja uvedena ovdje prvi put. To je ideja koju je tema 1.3 uvela u uvodnom dijelu ove knjige, sada predstavljena kao nužan, a ne samo poželjan, odgovor na pomak tehnologije koji je svaku alternativu učinio opasnijom nego što je bila.

Logika je izravna. Prije generativne umjetne inteligencije volumen izlaza bio je nesavršen ali ne bezvrijedan zamjenski pokazatelj truda i, labavo, vrijednosti; tim koji je isporučio više značajki učinio je, barem, više posla, čak i ako to nije uvijek bio pravi posao. Generativna umjetna inteligencija prekida čak i tu labavu vezu: volumen izlaza više pouzdano ne ukazuje na trud, jer ga alat može generirati u sekundama, i svakako ne ukazuje na vrijednost, jer je tema 7.3 pokazala da napuhan izlaz može koegzistirati s pogoršanom kvalitetom. Metrike koje ovaj pomak prežive netaknute su upravo one prema kojima je ova knjiga naglašavala izgradnju od svojih uvodnih tema: stopa pobjeglih grešaka (tema 5.1), usvajanje značajki (tema 5.2), ishodi za kupce i poslovanje (tema 5.3), pouzdanost (6. dio) i dobrobit programera (3. dio). Nijedna od njih ne ovisi o tome kako je temeljni kod proizveden; sve mjere što se stvarno dogodilo kao rezultat.

Za velike timove argument ove teme ima izravne, praktične posljedice za to kako program metrika treba graditi i ponovno graditi ubuduće. Poduzeća koja redizajniraju svoje inženjerske nadzorne ploče u svjetlu usvajanja umjetne inteligencije trebala bi usmjeriti ulaganje specifično prema infrastrukturi telemetrije ishoda koju ova tema opisuje; vladine organizacije, procjenjujući i alate umjetne inteligencije i šire tehnološke programe u koje su ugrađeni, trebale bi oboje držati istom standardu telemetrije ishoda koji ova tema preporučuje kao osnovu za svaku vjerodostojnu, otpornu na budućnost procjenu.

## Ključna načela

- **Telemetrija ishoda postaje nužna, a ne samo poželjna, kad je izlaz jeftin.** To je temeljno načelo teme 1.3, sada hitno umjesto težnjom.
- **Metrike koje prežive ovaj pomak su one prema kojima je ova knjiga gradila u cijelosti**: pobjegle greške, usvajanje, poslovni ishodi, pouzdanost i dobrobit.
- **Program metrika izgrađen prvenstveno oko metrika izlaza sada je obveza, a ne samo suboptimalan izbor.** Metrike izlaza mogu se jeftino i brzo napuhati u velikom opsegu.
- **Telemetrija ishoda traži stvarno ulaganje**, instrumentaciju, strpljenje za sporiji signal i organizacijsku disciplinu da se odupre privlačnosti bržih, jeftinijih ali sada nepouzdanih metrika izlaza.
- **Ovo načelo nadživi svaki specifičan alat umjetne inteligencije ili dobavljača.** To je trajan odgovor na trajan pomak u tome što izlaz znači, a ne privremeno prilagođavanje prolaznom trendu.

## Preporuke

### Provjerite omjer ulaganja u metrike: telemetrija ishoda naspram praćenja izlaza

Okvirno izračunajte koliki udio vaše trenutne infrastrukture metrika, truda instrumentacije, prostora na nadzornoj ploči i vremena sastanaka pregleda odlazi na metrike ishoda (5. dio, 6. dio, dobrobit programera iz 3. dijela) naspram metrika izlaza i aktivnosti (broj postavljanja, volumen commitova, protok pull requestova). Ako praćenje izlaza dominira, taj je omjer sam sada obveza s obzirom na argument ove teme, a njegovo prebalansiranje je pojedinačna promjena s najvećom polugom koju ova tema preporučuje.

### Uložite u infrastrukturu telemetrije ishoda namjerno, kao prvorazredno inženjersko ulaganje

Mjerenje ishoda, praćenje usvajanja značajki, korelacija poslovnih ishoda (tema 5.3), instrumentacija pouzdanosti (6. dio), traži stvarno, trajno inženjersko ulaganje koje mnoge organizacije povijesno nedovoljno financiraju u odnosu na razmjerno jeftine i lake metrike izlaza koje danas dominiraju mnogim nadzornim pločama. Tretirajte to ulaganje u infrastrukturu s istom ozbiljnošću koju ova knjiga primjenjuje na svaku drugu značajnu inženjersku sposobnost, a ne kao sekundarnu brigu iza samog ulaganja u alate umjetne inteligencije.

### Prihvatite i priopćite da je telemetrija ishoda sporija i ugradite strpljenje za to u očekivanja svoje organizacije

Metrike ishoda su, gotovo po svojoj prirodi, zaostajuće i bučnije od metrika izlaza (razlika vodeće-naspram-zaostajuće iz teme 1.3, statistički oprez iz teme 1.6). Organizacija naviknuta na brzu, zadovoljavajuću povratnu informaciju gledanja kako broj izlaza raste treba izgraditi istinsko strpljenje za sporiji, iskreniji signal koji telemetrija ishoda pruža, a vodstvo treba aktivno priopćavati i modelirati to strpljenje umjesto refleksnog posezanja za bržom, sada nepouzdanom alternativom pod pritiskom da se pokažu brzi rezultati.

### Iskoristite ovaj pomak kao priliku za povlačenje istinski zastarjelih metrika izlaza, a ne samo za dodavanje metrika ishoda uz njih

Slijedeći disciplinu teme 1.1 povlačenja metrika koje više ne opravdavaju svoje mjesto, iskoristite ovaj trenutak kao namjernu priliku za uklanjanje metrika izlaza i aktivnosti koje je ovaj pomak specifično obezvrijedio, umjesto jednostavnog dodavanja metrika ishoda povrh nepromijenjene postojeće nadzorne ploče. Nadzorna ploča koja zadržava svaku staru metriku izlaza dok nadograđuje nove metrike ishoda postaje napuhana, a ne istinski poboljšana.

### Tretirajte ulaganje u telemetriju ishoda kao trajno, neovisno o bilo kojem specifičnom alatu umjetne inteligencije ili odnosu s dobavljačem

Izgradite infrastrukturu telemetrije ishoda kao trajnu organizacijsku sposobnost, a ne kao reakciju specifičnu za koji god alat umjetne inteligencije vaša organizacija slučajno koristi ove godine. Ovo načelo, i infrastruktura koju traži, nadživjet će svaki specifičan odnos s dobavljačem ili generaciju alata, a njezina izgradnja kao trajne sposobnosti štiti vaš program metrika od sljedećeg tehnološkog pomaka jednako kao i od trenutnog.

## Kompromisi: prednosti i nedostaci

| Pristup | Prednosti | Nedostaci |
| --- | --- | --- |
| Nadzorna ploča dominirana metrikama izlaza | Brza, jeftina povratna informacija; poznata većini organizacija | Sada aktivno nepouzdana s obzirom na učinak generativne umjetne inteligencije na trošak izlaza |
| Nadzorna ploča dominirana telemetrijom ishoda | Otporna na ovaj pomak; mjeri ono što je zaista važno | Sporiji, bučniji signal; traži stvarno ulaganje u instrumentaciju |
| Dodavanje metrika ishoda uz nepromijenjene metrike izlaza | Postupno, manje poremećajno | Proizvodi napuhanost nadzorne ploče umjesto istinskog poboljšanja |
| Puno, namjerno prebalansiranje prema telemetriji ishoda | Rješava pomak izravno i potpuno | Traži najznačajniju organizacijsku promjenu i promjenu ulaganja |

Središnja napetost je, u stvarnom smislu, ista s kojom je ova knjiga započela u temi 1.3, sada naoštrena do svog najhitnijeg oblika: **brza, poznata povratna informacija naspram sporijeg, iskrenog signala**. Metrike izlaza uvijek su bile lakše i brže za proizvesti; argument ove teme je da je generativna umjetna inteligencija taj kompromis pomaknula od samo suboptimalnog do aktivno opasnog. Riješite napetost na način na koji ova knjiga preporučuje od svoje uvodne teme: odlučno težite prema ishodima, prihvatite sporiju povratnu informaciju koja dolazi s mjerenjem istinske vrijednosti i tretirajte nelagodu te sporije povratne informacije kao iskren trošak mjerenja nečeg stvarnog umjesto nečeg samo zgodnog.

## Pitanja za raspravu s timom

1. **Koji udio naše trenutne infrastrukture metrika i pozornosti nadzorne ploče odlazi na metrike ishoda naspram metrika izlaza i aktivnosti?** Iskreno izračunajte taj omjer; većina organizacija, procijenjena prvi put, nađe ga više težim na izlaz nego što bi pogodila.

2. **Koje smo specifično ulaganje u infrastrukturu telemetrije ishoda odgađali u korist bržeg, jeftinijeg praćenja izlaza?** Imenujte konkretan primjer, instrumentaciju usvajanja značajki, alate korelacije poslovnih ishoda, i raspravite što bi trebalo da ga se zaista izgradi.

3. **Je li naša organizacija izgradila istinsko strpljenje za sporiju povratnu informaciju telemetrije ishoda ili nas pritisak za brze rezultate stalno vuče natrag prema bržim ali sada nepouzdanim metrikama izlaza?** Budite iskreni o tom obrascu u vlastitim nedavnim izvještajima i sastancima pregleda.

4. **Koja metrika izlaza ili aktivnosti na našoj trenutnoj nadzornoj ploči je istinski kandidat za povlačenje, sada kad se argument ove teme specifično odnosi na nju?** Identificirajte barem jednu i raspravite što bi je trebalo zamijeniti umjesto jednostavnog ostavljanja praznine.

5. **Kad bi se naš dobavljač alata umjetne inteligencije ili trenutna generacija asistenata za kodiranje s umjetnom inteligencijom dramatično promijenila sljedeće godine, bi li naš program metrika i dalje izdržao?** Ovo testira je li vaše ulaganje u telemetriju ishoda istinski trajno, izgrađeno kao trajna sposobnost, ili samo reakcija specifična za vašu trenutnu situaciju s alatima.

6. **Kako bi izgledalo da se naša organizacija u cijelosti posveti argumentu ove teme, prebalansirajući ulaganje u metrike odlučno prema ishodima umjesto postupno?** Skicirajte to konkretno umjesto ostavljanja apstraktnim; jaz između trenutnog stanja i te vizije je stvarni plan puta vaše organizacije za odgovor na ovaj pomak.

## Pogled po sektorima

**Startup.** Izgradnja telemetrije ishoda rano, prije nego metrike izlaza imaju priliku postati duboko ukorijenjena organizacijska navika, istinski je lakša od naknadnog ugrađivanja. Mlada tvrtka koja usvaja asistenciju umjetne inteligencije pri kodiranju od početka ima stvarnu priliku izgraditi svoj program metrika najprije prema ishodima, umjesto da mora poništavati postojeću kulturu dominiranu metrikama izlaza.

**Malo poduzeće.** Usmjerite ulaganje u telemetriju ishoda na pojedinačnu metriku ishoda koja najizravnije odražava opstanak i rast (tema 5.3), umjesto pokušaja sveobuhvatne instrumentacije kroz svaku kategoriju ishoda koju ova knjiga pokriva. Skromno, usmjereno ulaganje u telemetriju ishoda nadmašuje sveobuhvatnu nadzornu ploču metrika izlaza koju je argument ove teme sada specifično obezvrijedio.

**Veliko poduzeće.** Prebalansiranje koje ova tema preporučuje je istinska, značajna organizacijska promjena na ovoj razini, koja vjerojatno traži pokroviteljstvo izvršnog vodstva i višekvartalni plan ulaganja. Tretirajte je s istom ozbiljnošću kao svako drugo veliko ulaganje u infrastrukturu koje ova knjiga pokriva i koristite specifične, konkretne primjere iz tema 7.1 i 7.3, napuhivanje metrika i razvodnjavanje kvalitete koje bi prebalansirana nadzorna ploča ranije uhvatila, da izgradite interni argument za ulaganje.

**Vlada.** Vladini tehnološki programi procjenjivani prvenstveno prema metrikama isporuke i izlaza (isporučene značajke, na vrijeme) sve su ranjiviji upravo na skepticizam koji je opisala tema 5.3, a argument ove teme dodatno oštri tu ranjivost kako se usvajanje alata umjetne inteligencije širi kroz širu industriju iz koje vladine agencije zapošljavaju i s kojom se uspoređuju. Izgradite telemetriju ishoda kao primarnu osnovu za javno izvještavanje i opravdanje proračuna, pozicionirajući svoju organizaciju ispred, a ne iza, ovog pomaka.

## Primjeri

**Veliko poduzeće.** Vodstvo inženjerstva jedne softverske tvrtke, izravno potaknuto bliskim promašajem napuhivanja metrika opisanim u primjeru financijske tehnologije teme 7.1, provelo je punu provjeru svog omjera ulaganja u metrike i utvrdilo da je gotovo 70% prostora na nadzornoj ploči i truda instrumentacije posvećeno metrikama izlaza i aktivnosti, uz samo skromno, nedosljedno ulaganje u telemetriju ishoda. Tijekom sljedeće godine tvrtka je namjerno prebalansirala taj omjer, povukavši nekoliko metrika izlaza koje je provjera iz teme 7.1 označila kao najizloženije i uloživši oslobođeni kapacitet u instrumentaciju usvajanja značajki i poslovnih ishoda (teme 5.2, 5.3). Rezultirajuća nadzorna ploča, predstavljena na sastanku uprave sljedeće godine, izričito je pripisana od istog ranije skeptičnog člana uprave kao znatno pouzdanija osnova za procjenu inženjerskog ulaganja od verzije s mnogo izlaza koju je zamijenila.

**Vlada.** Nacionalna agencija za digitalne usluge, gradeći novi program inženjerskih metrika iz početka specifično jer je njezina prethodna nadzorna ploča dominirana metrikama izlaza izazvala trajan zakonodavni skepticizam, usvojila je načelo ove teme izričito kao svoju temeljnu odluku o dizajnu: telemetrija ishoda, vrijeme čekanja građana, stopa dovršetka usluge, stopa pobjeglih grešaka, bila bi primarna osnova za sva javna izvješća, uz metrike izlaza i isporuke zadržane samo kao interni dijagnostički alati, nikad kao naslovni dokaz predstavljen izvana. Taj dizajn najprije prema ishodima, izgrađen namjerno u svjetlu pomaka generativne umjetne inteligencije koji ovaj dio opisuje, dao je izvještavanju agencije trajnost i vjerodostojnost kod njezina nadzornog odbora kakvu njezin prethodni program, izgrađen oko pretpostavki metrika izlaza ranije generacije, nikad nije postigao.

## Poslovni argument: motivi, ROI i TCO

Povrat odlučne posvećenosti telemetriji ishoda je program metrika koji ostaje pouzdan i vjerodostojan kroz trenutni tehnološki pomak i što god dođe poslije njega, umjesto onog koji traži još jedan značajan remont sljedeći put kad izlaz postane jeftin kroz neku buduću tehnološku promjenu. Gornji primjer softverske tvrtke to konkretno pokazuje: prebalansirana nadzorna ploča izravno je popravila vjerodostojnost koju je raniji verzija s mnogo izlaza dovela u istinski rizik.

Ukupni trošak vlasništva je ulaganje u infrastrukturu telemetrije ishoda koje ova tema preporučuje, istinski značajan, višekvartalni rad za veliku organizaciju, odvagnut prema trajnom, dugoročnom riziku programa metrika koji postaje sve manje pouzdan kako izlaz nastavlja postajati jeftiniji. To nije trošak koji vas ova knjiga traži da prihvatite olako; to je izravna, nužna posljedica ozbiljnog shvaćanja temeljnog argumenta teme 1.3 koliko ozbiljno vas ovaj završni dio knjige traži da ga shvatite.

## Anti-obrasci i zamke

- **Tretiranje ovog pomaka kao da traži samo postupno prilagođavanje umjesto istinskog prebalansiranja:** podcjenjuje opseg promjene koju je generativna umjetna inteligencija unijela u to što metrike izlaza znače.
- **Dodavanje metrika ishoda uz nepromijenjen, još dominantan skup metrika izlaza:** proizvodi napuhanost nadzorne ploče umjesto istinskog prebalansiranja za koje se ova tema zalaže.
- **Gradnja ulaganja u telemetriju ishoda kao reakcije na specifičan trenutni alat umjetne inteligencije umjesto kao trajne sposobnosti:** ostavlja organizaciju izloženu sljedećem tehnološkom pomaku na isti način.
- **Neizgradnja organizacijskog strpljenja za sporiju povratnu informaciju telemetrije ishoda:** riskira povratak na brže, ali sada nepouzdane, metrike izlaza pod pritiskom za brze rezultate.
- **Povlačenje metrika izlaza bez istinske zamjene telemetrijom ishoda:** ostavlja jaz u mjerenju umjesto istinskog poboljšanja.
- **Predstavljanje ovog pomaka dionicima kao samo odgovora na alate umjetne inteligencije umjesto kao ispunjenja temeljnog načela ove knjige:** podcjenjuje trajnost i općenitost argumenta.

## Model zrelosti

- **Razina 1, Pokretanje:** Nadzorna ploča ostaje dominirana metrikama izlaza, bez namjernog odgovora na pomak koji ovaj dio opisuje.
- **Razina 2, Razvoj:** Neke metrike ishoda su dodane, ali ukupni omjer ulaganja ostaje težak na izlaz a nijedna metrika nije namjerno povučena.
- **Razina 3, Standardizacija:** Provedena je namjerna provjera i prebalansiranje prema telemetriji ishoda, uz povlačenje istinski zastarjelih metrika izlaza, u cijeloj organizaciji.
- **Razina 4, Upravljanje:** Infrastruktura telemetrije ishoda tretira se kao prvorazredno, trajno inženjersko ulaganje, a organizacijsko strpljenje za njezinu sporiju povratnu informaciju aktivno se njeguje i štiti.
- **Razina 5, Orkestracija:** Program metrika organizacije vodi telemetrija ishoda kao trajno, stalno načelo dizajna, dokazano otporno kroz trenutni tehnološki pomak i izričito izgrađeno da ostane otporno kroz što god dođe sljedeće.

## Ideje za raspravu

1. Koliki je naš stvarni trenutni omjer ulaganja u metrike ishoda naspram metrika izlaza?
2. Koju bismo pojedinačnu metriku izlaza trebali povući ovaj kvartal i koja bi je metrika ishoda trebala zamijeniti?
3. Gdje nas je organizacijsko nestrpljenje nedavno povuklo natrag prema bržim ali manje pouzdanim metrikama izlaza?
4. Je li naše ulaganje u telemetriju ishoda trajno ili vezano specifično za našu trenutnu situaciju s alatima umjetne inteligencije?
5. Što bi trebalo da se u cijelosti posvetimo argumentu ove teme umjesto postupnog prilagođavanja?

## Ključni zaključci

- Telemetrija ishoda postaje **nužna, a ne samo poželjna**, kad generativna umjetna inteligencija čini izlaz jeftinim; to je temeljno načelo teme 1.3, sada hitno.
- Metrike koje **prežive ovaj pomak** su one prema kojima ova knjiga gradi u cijelosti: pobjegle greške, usvajanje, poslovni ishodi, pouzdanost i dobrobit.
- **Provjerite i prebalansirajte svoj omjer ulaganja u metrike** namjerno, povlačeći istinski zastarjele metrike izlaza umjesto samo dodavanja metrika ishoda uz njih.
- Izgradite organizacijsko **strpljenje za sporiju povratnu informaciju telemetrije ishoda** i oduprite se povlačenju natrag prema bržim ali sada nepouzdanim metrikama izlaza pod pritiskom.
- Izgradite to ulaganje kao **trajnu sposobnost**, neovisnu o bilo kojem specifičnom alatu umjetne inteligencije ili dobavljaču, štiteći svoj program metrika od budućih tehnoloških pomaka jednako kao i od trenutnog.

## Reference i dodatna literatura

- *Accelerate: The Science of Lean Software and DevOps*, autori Nicole Forsgren, Jez Humble i Gene Kim (temelj mjerenja utemeljenog na ishodima na kojem gradi cijela ova knjiga i ova zaključna tema 7. dijela).
- *Lean Analytics*, autori Alistair Croll i Benjamin Yoskovitz (razlika djelotvorna-naspram-isprazne metrike koju argument ove teme proširuje na doba umjetne inteligencije).
- *The Innovator's Dilemma*, autor Clayton M. Christensen (opći obrazac da ustaljene metrike i prakse postaju obveza pod disruptivnim tehnološkim pomakom).
- *Measure What Matters*, autor John Doerr (postavljanje ciljeva usmjerenih na ishode kao organizacijsko načelo programa metrika, model za koji ova tema tvrdi da bi sada trebao biti zadan, a ne iznimka).
