# 3.5 Komunikacijos ir bendradarbiavimo metrikos

## Apžvalga ir motyvacija

**Komunikacija ir bendradarbiavimas** (angl. Communication and collaboration), SPACE raidė C (3.1 tema), matuoja, kaip informacija iš tikrųjų teka tarp žmonių ir komandų: kaip lengvai randama dokumentacija, kaip tolygiai žinios pasiskirsto komandoje, kaip gerai koordinuojamos tarpkomandinės priklausomybės ir kaip nauji komandos nariai įsilieja į bendro supratimo srautą. Ši dimensija dažnai yra mažiausiai instrumentuota iš penkių, būtent todėl, kad ją sunkiau stebėti nei pristatymo duomenis ir ji mažiau asmeniška nei pasitenkinimo duomenys, ir ta spraga yra klaida, nes čia įvykę gedimai dažnai yra problemų, kurios, klaidingai priskirtos, pasirodo kiekvienoje kitoje dimensijoje, šaknis.

Augantis pakeitimų nesėkmių dažnis (2.10 tema), atrodantis kaip testavimo problema, kartais iš tikrųjų yra komunikacijos problema: komanda, nežinojusi apie priklausomybės pakeitimą, kol jis nesugedo gamyboje. Mažėjanti pasitenkinimo tendencija (3.2 tema), atrodanti kaip darbo krūvio problema, kartais iš tikrųjų yra izoliacijos problema: inžinierius, tyliai pašalintas iš pokalbių, kuriuose priimami sprendimai. Pagrindinis šios temos argumentas yra tas, kad komunikacija ir bendradarbiavimas nusipelno tiesioginio matavimo būtent todėl, kad jų gedimai maskuojasi kaip kitos problemos, o komanda, vejanti neteisingą pagrindinę priežastį, švaisto realias pastangas taisydama netinkamą dalyką.

Didelėms komandoms ši dimensija struktūriškai tampa sunkiau išlaikoma būtent tada, kai tampa svarbesnė. Penkių žmonių komandos koordinavimas vyksta per kasdienį artumą ir beveik nereikalauja sąmoningo matavimo; penkių šimtų žmonių organizacija, išsibarsčiusi per laiko juostas ir verslo vienetus, priklauso nuo dokumentacijos, randamumo ir tarpkomandinių koordinavimo mechanizmų, kuriuos reikia sąmoningai suprojektuoti ir aktyviai stebėti, nes neformalūs kanalai, veikę mažu mastu, tiesiog nepasiekia taip toli.

## Pagrindiniai principai

- **Komunikacijos gedimai dažnai maskuojasi kaip kitos problemos.** Kokybės ar pasitenkinimo problema gali turėti bendradarbiavimo šaknį.
- **Ši dimensija yra sunkiausiai automatiškai instrumentuojama**, ir pagunda ją visiškai praleisti; sąmoningai atsispirkite tai pagundai.
- **Žinių koncentracija yra išmatuojama rizika, o ne tik neaiškus rūpestis.** Sekite, kaip siaurai laikomos kritinės žinios.
- **Tarpkomandinių priklausomybių trintis dažnai nematoma jose dalyvaujančioms komandoms,** kol kas nors jos neišmatuoja tiesiogiai.
- **Įvedimo į darbą greitis yra tiesioginis, išmatuojamas tarpininkas, kaip gerai bendras supratimas iš tikrųjų teka** organizacijoje.

## Rekomendacijos

### Matuokite žinių koncentraciją tiesiogiai

Sekite, kiek žmonių gali kompetentingai peržiūrėti, keisti ar eksploatuoti kiekvieną kritinį sistemos komponentą: komponentas su tik vienu kvalifikuotu žmogumi turi **[autobuso faktorių](https://en.wikipedia.org/wiki/Bus_factor)** (angl. bus factor) lygų vienam, sunkią ir dažnai nematomą riziką (giminiškos knygos `software-engineering-guide` tema apie ilgaamžių sistemų išlaikymą tai aprėpia išsamiau). Versijų kontrolės autorystės duomenys kartu su budėjimo rotacijos įrašais gali šią koncentraciją išryškinti automatiškai: ieškokite komponentų, kuriuose vienas autorius ar vienas budėjimo atsakovas per reikšmingą laikotarpį sudaro neproporcingą pakeitimų ar incidentų atsakymų dalį.

### Matuokite tarpkomandinių priklausomybių trintį tiesioginiu signalu

Sekite, kiek laiko užtrunka tarpkomandinė užklausa, reikalingas API pakeitimas, bendros bibliotekos atnaujinimas, koordinuotas išleidimas, nuo iškėlimo iki išsprendimo, dvasia panašiai į ciklo laiko skaidymą 2.6 temoje, bet taikoma konkrečiai tarpkomandiniam, o ne vidiniam komandos koordinavimui. Komanda, nuosekliai savaites laukianti priklausomybės, kurią valdo kita komanda, turi bendradarbiavimo problemą, kuri švariai nepasirodys nė vienos komandos vidinėse pristatymo metrikose.

### Naudokite dokumentacijos randamumą, o ne tik dokumentacijos egzistavimą, kaip signalą

Wiki, pilna pasenusių ar neaptinkamų puslapių, nėra gero bendravimo įrodymas vien dėl to, kad turinys techniškai kažkur egzistuoja. Kur įmanoma, sekite, kaip dažnai dokumentacija iš tikrųjų atidaroma, kaip dažnai naujas komandos narys praneša negalėjęs rasti reikalingo atsakymo ar kaip dažnai tas pats klausimas kartojamas pokalbių kanale, nes atsakymas, nors ir dokumentuotas, nebuvo randamas. Tai tiesiogiai jungia dokumentacijos kokybę (4.6 tema) su šios dimensijos bendradarbiavimo rūpesčiais.

### Sekite įvedimo į darbą laiką iki produktyvaus indėlio kaip tiesioginį tarpininką

Laikas nuo naujo komandos nario prisijungimo iki jo pirmo prasmingo, savarankiško indėlio yra stiprus, praktinis tarpininkas, kaip gerai bendras supratimas iš tikrųjų teka organizacijoje: komanda, kurioje žinios gyvena vien žmonių galvose, įveda lėtai ir nenuspėjamai; komanda su tikrai gera dokumentacija, aiškia atsakomybe ir prieinama mentoryste įveda greičiau ir nuosekliau. Sekite šią metriką aiškiai ir traktuokite ilgą ar labai kintantį įvedimo laiką kaip bendradarbiavimo signalą, o ne tik personalo skyriaus rūpestį.

### Periodiškai atvaizduokite faktinius komunikacijos tinklus, o ne tik organizacines schemas

Organizacinė schema aprašo, kas turėtų atsiskaityti kam; ji retai aprašo, kas iš tikrųjų kalbasi su kuo, kad darbas būtų atliktas. Periodinė, lengva komunikacijos modelių analizė, kodo peržiūros tinklai (kas peržiūri kieno darbą) ar susitikimų lankomumo persidengimas gali atskleisti tikrą bendradarbiavimo struktūrą, kuri gerokai skiriasi nuo formalios organizacinės schemos, dažnai išryškindama neformalią kliūtį (vieną žmogų, per kurį visi nukreipia) ar izoliuotą kišenę (pakomandę, nuklydusią iš platesnio informacijos srauto), kurie kitaip liktų nematomi.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio tiesioginio bendradarbiavimo matavimo | Maža sąnaudų | Pagrindinės priežastys klaidingai priskiriamos kitoms dimensijoms; rizikos lieka nematomos |
| Žinių koncentracijos sekimas | Tiesiogiai išryškina tikrą, sunkią riziką (autobuso faktorių) | Reikia derinti duomenis iš kelių sistemų (versijų kontrolės, budėjimo) |
| Tarpkomandinių priklausomybių trinties sekimas | Atskleidžia koordinavimo problemas, nematomas kiekvienoje komandoje | Reikia sąmoningo instrumentavimo; neautomatiška iš esamų įrankių |
| Komunikacijos tinklo atvaizdavimas | Atskleidžia tikrą, neformalią struktūrą už organizacinės schemos | Gali atrodyti invazyvus, jei nesielgiama su tokiu pat rūpestingumu kaip su pasitenkinimo duomenimis |

Pagrindinė įtampa yra **instrumentavimo sunkumas prieš diagnostinę vertę**. Šią dimensiją tikrai sunkiau matuoti automatiškai nei pristatymo ar aktyvumo duomenis, ir būtent dėl to daug organizacijų ją praleidžia, nors jos gedimai dažnai yra paslėpta kitoms dimensijoms priskiriamų problemų pagrindinė priežastis. Išspręskite įtampą pradėdami nuo vertingiausių, lengviausiai įgyvendinamų signalų, žinių koncentracijos ir tarpkomandinių priklausomybių trinties, kuriuos abu galima išvesti daugiausia iš esamų versijų kontrolės ir problemų sekimo duomenų, prieš bandydami ambicingesnę komunikacijos tinklo analizę.

## Klausimai aptarti su komanda

1. **Ar žinome savo autobuso faktorių kiekvienam kritiniam sistemos komponentui, ar tai sužinotume tik sunkiuoju būdu, kai vienas žmogus, suprantantis jį, būtų nepasiekiamas?** Paimkite versijų kontrolės ir budėjimo duomenis savo kritiškiausioms sistemoms ir sąžiningai patikrinkite, kiek koncentruotos žinios iš tikrųjų yra.

2. **Kiek laiko paprastai užtrunka išspręsti tarpkomandinės priklausomybės užklausą ir ar kuri nors iš dalyvaujančių komandų būtų pastebėjusi tą trintį be sąmoningo matavimo?** Pasirinkite neseną tarpkomandinę priklausomybę ir atsekite jos faktinį laiko grafiką; atsakymas dažnai ilgesnis ir mažiau matomas dalyviams, nei bet kuri komanda manė.

3. **Kai neseniai turėjome kokybės ar pasitenkinimo problemą, ar komunikacijos ar bendradarbiavimo gedimas galėjo būti tikrosios pagrindinės priežasties dalis?** Pažvelkite atgal į neseną incidentą ar pasitenkinimo kritimą ir užduokite šį klausimą konkrečiai, o ne priimkite pirmą, akivaizdesnį paaiškinimą.

4. **Kiek laiko užtrunka naujam komandos nariui atlikti pirmą prasmingą, savarankišką indėlį ir kiek tas laikas skiriasi tarp žmonių?** Ilgas ar labai kintantis įvedimo laikas yra tiesioginis, išmatuojamas simptomas, kaip gerai bendras supratimas iš tikrųjų teka jūsų komandoje.

5. **Ar mūsų neformalus komunikacijos tinklas atitinka mūsų formalią organizacinę schemą, ar išsivystė paslėpta kliūtis ar izoliuota kišenė, kurios niekas neįvardijo?** Jei niekada į tai nežiūrėjote tiesiogiai, tas nebuvimas pats savaime vertas aptarimo.

6. **Ar mūsų dokumentacija iš tikrųjų randama, ar ji tiesiog egzistuoja kažkur, kur sunku rasti?** Paklauskite neseno naujo komandos nario arba sąmoningai pabandykite atsakyti į tikrą klausimą naudodami tik savo dokumentuotus išteklius ir pažiūrėkite, kaip patirtis iš tikrųjų klostosi.

## Sektorių perspektyva

**Startuolis.** Komunikacija vyksta natūraliai per artumą ir kasdienius pokalbius mažoje komandoje, o formalus matavimas paprastai nereikalingas. Rizika, kurią reikia stebėti, yra autobuso faktorius, pavojingai besikoncentruojantis komandai augant už dydžio, kuriame neformali osmozė dar pasiekia visus, dažnai apie aštuonis ar dvylika žmonių.

**Maža įmonė.** Paprastas, periodinis, sąžiningas pokalbis „kas yra vienintelis žmogus, suprantantis šią sistemą“ dažnai išryškina kritiškiausias žinių koncentracijos rizikas be formalaus instrumentavimo. Pirmiausia teikite pirmenybę dviejų ar trijų trapiausių, labiausiai koncentruotų žinių sričių dokumentavimui.

**Didelė įmonė.** Tarpkomandinių priklausomybių trintis ir žinių koncentracija čia abi prastai skalėjasi, nes daugiau komandų reiškia daugiau koordinavimo paviršiaus ploto ir daugiau kritinių sistemų, kurios gali atsidurti mažėjančio ilgamečių ekspertų būrio nuosavybėje. Investuokite į šioje temoje rekomenduojamą instrumentavimą sąmoningai, nes neformalus suvokimas tikrai negali aprėpti tokio masto organizacijos.

**Valdžios sektorius.** Ilgaamžės sistemos ir ilgi darbuotojų stažai, įprasti viešojo sektoriaus organizacijose, gali sukurti sunkią autobuso faktoriaus riziką, besislepiančią už akivaizdaus stabilumo, nes sistema, per dešimtmetį nekeitusi rankų, gali visiškai priklausyti nuo vieno ar dviejų žmonių, artėjančių prie pensijos. Traktuokite žinių koncentracijos matavimą kaip operacijų tęstinumo rūpestį, o ne tik inžinerinį malonumą.

## Pavyzdžiai

**Didelė įmonė.** Logistikos bendrovės platformos komanda atrado, tik po kritinio incidento per pagrindinio inžinieriaus atostogas, kad pagrindinis maršrutų algoritmas turėjo faktinį autobuso faktorių, lygų vienam: versijų kontrolės istorija parodė, kad vienas žmogus sukūrė daugiau nei 90 % komponento naujausių pakeitimų, o budėjimo rotacijos įrašas parodė, kad tas pats žmogus asmeniškai išsprendė kiekvieną susijusį incidentą per ankstesnius dvejus metus. Komanda įgyvendino sąmoningą žinių sklaidos programą, poravimo sesijas ir susijusių incidentų atsakomybės rotavimą, o tolesnė analizė po aštuonių mėnesių parodė, kad autobuso faktorius pakilo iki keturių, o pradinis inžinierius buvo išlaisvintas imtis naujo, didesnio svertinio poveikio darbo, užuot likęs nuolatiniu vieno gedimo tašku.

**Valdžios sektorius.** Valstijos išmokų agentūros inžinerijos komanda pirmą kartą išmatavo tarpkomandinių priklausomybių trintį po pasikartojančių, neformaliai pastebėtų vėlavimų bendroje tinkamumo patikros paslaugoje. Duomenys parodė, kad medianinis priklausomybės pakeitimo laukimas iš bendros paslaugos komandos buvo vienuolika dienų, gerokai ilgiau, nei bet kuri komanda manė, kai buvo klausiama neformaliai, o pagrindinė priežastis pasirodė esanti neaiškus, nedokumentuotas užklausų procesas, o ne bet koks pajėgumų trūkumas. Aiškaus, paprasto užklausų proceso ir įsipareigoto atsakymo laiko tikslo bendrai paslaugai paskelbimas per vieną ketvirtį sumažino medianinį laukimą iki mažiau nei dviejų dienų be jokio papildomo personalo.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už tiesioginį komunikacijos ir bendradarbiavimo matavimą yra pagrindinių priežasčių, kurias kitos dimensijos klaidingai priskiria, pagavimas: kokybės problema, atrodanti kaip testavimo spraga, bet iš tikrųjų esanti komunikacijos gedimas, švaisto pastangas, kai komanda bando ją taisyti pridėdama daugiau testų, o ne taisydama pagrindinį koordinavimo gedimą. Aukščiau pateiktas autobuso faktoriaus pavyzdys rodo ryškiausią šios grąžos versiją: organizacija, kuri proaktyviai atranda ir ištaiso sunkią žinių koncentracijos riziką, išvengia katastrofiškų kaštų atrasti ją per tikrą krizę, kai vienas žmogus, suprantantis kritinę sistemą, tikrai nepasiekiamas.

Bendra nuosavybės kaina daugiausia yra instrumentavimo pastangos, derinant versijų kontrolės, budėjimo ir problemų sekimo duomenis būdais, kurie nėra automatiški iš dėžės, plius periodinė disciplina aiškiai peržiūrėti žinių koncentraciją ir priklausomybių trintį. Ta kaina kukli, palyginti su tikros autobuso faktoriaus krizės ar lėtinio, neišspręsto tarpkomandinio koordinavimo gedimo kaina.

## Antišablonai ir spąstai

- **Šios dimensijos praleidimas, nes ją sunku instrumentuoti automatiškai:** palieka pagrindines priežastis klaidingai priskirtas kitoms, lengviau matuojamoms dimensijoms.
- **Organizacinės schemos traktavimas kaip tikslaus tikrų komunikacijos modelių paveikslo:** dažnai klaidinga, o spraga yra būtent ten, kur gyvena paslėptos kliūtys.
- **Autobuso faktoriaus ignoravimas, kol krizė priverčia atrasti:** žalingiausias šios temos įspėjamas nesėkmės režimas.
- **Prielaida, kad dokumentacijos egzistavimas lygus dokumentacijos naudingumui:** pasenęs ar neaptinkamas turinys teikia mažai tikros komunikacijos vertės.
- **Tarpkomandinės trinties matavimas, bet neveikimas dėl aiškios, ištaisomos pagrindinės priežasties, kai ji rasta:** švaisto diagnostinę investiciją.
- **Lėto, kintančio įvedimo traktavimas vien kaip personalo skyriaus problemos, o ne inžinerinio bendradarbiavimo signalo:** praleidžia tikrai naudingą, išmatuojamą tarpininką.

## Brandos modelis

- **1 lygis, Pradinis:** Komunikacija ir bendradarbiavimas nematuojami visai; autobuso faktorius ir tarpkomandinė trintis atrandami tik per krizę.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras neformalus žinių koncentracijos suvokimas, bet nėra nuoseklaus matavimo ar proaktyvaus tyrimo.
- **3 lygis, Standartizavimas:** Autobuso faktorius ir tarpkomandinių priklausomybių trintis matuojami nuosekliai kritinėms sistemoms ir bendroms paslaugoms visoje organizacijoje.
- **4 lygis, Valdymas:** Komunikacijos tinklo atvaizdavimas periodiškai atskleidžia paslėptas kliūtis ir izoliuotas kišenes, o įvedimo laikas sekamas kaip tiesioginis bendro supratimo sveikatos tarpininkas.
- **5 lygis, Orkestravimas:** Organizacija proaktyviai mažina žinių koncentracijos riziką ir tarpkomandinę trintį, kol jos nesukėlė incidentų, ir gali nurodyti konkrečias intervencijas, sąmoningą žinių sklaidą, išaiškintus priklausomybių procesus, kurios išmatuojamai pagerino šią dimensiją.

## Idėjos diskusijai

1. Koks yra mūsų autobuso faktorius vienai kritiškiausiai sistemai, sąžiningai?
2. Kuri tarpkomandinė priklausomybė per pastarąjį ketvirtį sukėlė daugiausia trinties ir ar ją išmatavome?
3. Ar naujas komandos narys rastų mūsų dokumentaciją, ar tik rastų, kad ji techniškai kažkur egzistuoja?
4. Ar mūsų neformalus komunikacijos tinklas atitinka mūsų organizacinę schemą?
5. Kuri kokybės ar pasitenkinimo problema iš tikrųjų gali turėti bendradarbiavimo šaknį, kurios netyrėme?

## Pagrindinės išvados

- Komunikacijos ir bendradarbiavimo gedimai dažnai **maskuojasi kaip kitos problemos**; pagrindinė priežastis, klaidingai priskirta netinkamai dimensijai, švaisto pastangas.
- Sekite **žinių koncentraciją (autobuso faktorių)** tiesiogiai naudodami versijų kontrolės ir budėjimo duomenis, o ne laukdami, kol krizė ją atskleis.
- Matuokite **tarpkomandinių priklausomybių trintį** aiškiai; ji paprastai nematoma jose dalyvaujančioms komandoms, kol neišmatuota.
- Naudokite **įvedimo laiką iki produktyvaus indėlio** kaip tiesioginį, praktinį tarpininką, kaip gerai teka bendras supratimas.
- Periodiškai atvaizduokite **tikrus komunikacijos tinklus**, nes jie dažnai gerokai skiriasi nuo formalios organizacinės schemos.

## Šaltiniai ir papildoma literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, „The SPACE of Developer Productivity“, *ACM Queue* (2021).
- *Team Topologies*, autoriai Matthew Skelton ir Manuel Pais (komandų sąveikos režimai ir tarpkomandinių priklausomybių dizainas).
- *Peopleware: Productive Projects and Teams*, autoriai Tom DeMarco ir Timothy Lister (neformalios komunikacijos struktūros ir jų poveikis produktyvumui).
- Conway, Melvin E., „How Do Committees Invent?“ (1968): Conway dėsnio kilmė, apie ryšį tarp komunikacijos struktūros ir sistemos struktūros.
