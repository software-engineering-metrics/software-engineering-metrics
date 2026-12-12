# 6.2 Incidentų metrikos: aptikimas, reagavimas ir atkūrimas

## Apžvalga ir motyvacija

Ši tema matuoja, kas vyksta, kai 6.1 temos klaidų biudžetas išleidžiamas per tikrą gedimą: **incidentą**, nenumatytą įvykį, kuris pablogina ar nutraukia paslaugą. Keturios metrikos sudaro standartinį žodyną, matuojantį, kaip gerai organizacija su tuo susidoroja: **vidutinis aptikimo laikas (MTTD)**, per kiek laiko organizacija pastebi, kad kažkas negerai; **vidutinis patvirtinimo laikas (MTTA)**, per kiek laiko kas nors prisiima atsakomybę reaguoti; **vidutinis išsprendimo** arba **atkūrimo laikas (MTTR)**, per kiek laiko paslauga atkuriama, ta pati sąvoka, kurią 2.10 tema aprėpė konkrečiai diegimų sukeltiems gedimams, dabar apibendrinta bet kuriam incidentui nepaisant priežasties; ir **incidentų dažnis**, tiesiog kaip dažnai incidentų apskritai pasitaiko.

Pagrindinis šios temos rūpestis, atkartojantis 2.10 temos pakeitimų nesėkmių dažnio traktavimą, yra tas, kad šie skaičiai patikimi tik tiek, kiek patikima organizacinė kultūra aplink incidentų sąžiningą pranešimą ir klasifikavimą. Komanda, bijanti kaltinimo už incidentą, turi visas paskatas nepranešti, vilkinti patvirtinimą, kad „neįsijungtų laikrodis“, ar klasifikuoti rimtą įvykį kaip nedidelį savo metrikoms apsaugoti. **[Nekaltinanti](https://en.wikipedia.org/wiki/Just_culture) pomirtinė analizė** (angl. blameless postmortem), pradėta taikyti tokiose organizacijose kaip Etsy ir įforminta Google SRE literatūroje, egzistuoja būtent tai paskatai pašalinti, ir ši tema traktuoja ją kaip patikimų incidentų duomenų būtiną sąlygą, o ne neprivalomą kultūrinį malonumą, uždėtą ant metrikų.

Didelėms komandoms incidentų metrikos atskleidžia, ar organizacijos aptikimo ir reagavimo pajėgumas, 2.10 temos atšaukimo įrankiai tarp kitų investicijų, iš tikrųjų veikia esant realioms, įvairioms sąlygoms, o ne tik konkrečiam diegimų sukeltų gedimų scenarijui, kurį ta tema aprėpė. Įmonių ir valdžios organizacijos, eksploatuojančios kritinę infrastruktūrą, priklauso nuo šių metrikų ir viduje, kad skatintų tikrą operacinį tobulėjimą, ir išorėje, kad parodytų klientams, reguliuotojams ar visuomenei, jog incidentai tvarkomi kompetentingai ir laikui bėgant gerėja.

## Pagrindiniai principai

- **Nekaltinanti kultūra yra patikimų incidentų duomenų būtina sąlyga**, o ne neprivalomas priedas; kaltinimo baimė iškreipia pranešimą, patvirtinimo greitį ir sunkumo klasifikavimą.
- **Aptikimas, patvirtinimas ir išsprendimas yra skirtingos fazės su skirtingais taisymais.** Lėtas bendras atkūrimo laikas gali slėpti labai skirtingas pagrindines problemas, priklausomai nuo to, kuri fazė iš tikrųjų lėta.
- **Incidentų dažnis ir MTTR yra suporuotas signalas**, panašiai kaip DORA pakeitimų nesėkmių dažnis ir atkūrimo laikas (2.10 tema): nė vienas atskirai nepasako visos istorijos.
- **Sunkumo klasifikavimui reikia tokio pat griežtumo kaip ištrūkusių defektų klasifikavimui** (5.1 tema): nuoseklūs, dokumentuoti kriterijai, o ne ad hoc sprendimas.
- **Pomirtinės analizės vertė yra sisteminiame mokymesi, o ne skaičiaus gamyboje.** Metrika yra geros praktikos šalutinis produktas, o ne jos tikslas.

## Rekomendacijos

### Išskaidykite incidento reagavimo laiką į skirtingas fazes

Matuokite ir pranešinėkite aptikimo laiką (nuo tikro gedimo pradžios iki momento, kai kas nors pastebi), patvirtinimo laiką (nuo pranešimo iki momento, kai kas nors prisiima atsakomybę) ir išsprendimo laiką (nuo atsakomybės iki tikro atkūrimo) atskirai, o ne tik vieną, sumaišytą bendrą sumą. Kiekviena fazė nurodo skirtingą taisymą: lėtas aptikimas rodo stebėsenos ir perspėjimų spragą, lėtas patvirtinimas rodo budėjimo proceso ar eskalavimo problemą, o lėtas išsprendimas rodo įrankių, vykdymo knygų (runbook) ar diagnostikos pajėgumo spragą (2.10 tema tai aprėpia konkrečiai diegimų sukeltiems gedimams).

### Sukurkite ir saugokite tikrai nekaltinantį pomirtinės analizės procesą

**Nekaltinanti pomirtinė analizė** tiria, kas įvyko ir kodėl sistema leido tam įvykti, aiškiai vengdama priskirti kaltę asmeniui už klaidą, kurią bet kuris pagrįstas žmogus tomis pačiomis aplinkybėmis, turėdamas tą pačią informaciją, galėjo padaryti. Saugokite šią discipliną aktyviai: vadovybė, rodanti nebaudžiantį atsaką į incidentus, aiški rašytinė politika ir įprotis klausti „kas mūsų sistemoje leido tam įvykti“, o ne „kas tai padarė“, yra būtinos, nuolatinės investicijos, o ne vienkartinis politikos pareiškimas.

### Klasifikuokite sunkumą pagal nuoseklius, dokumentuotus, audituojamus kriterijus

Taikykite tą pačią discipliną, kurią 5.1 tema rekomenduoja ištrūkusiems defektams, incidento sunkumo klasifikavimui: fiksuota, dokumentuota skalė, pagrįsta faktiniu poveikiu klientui ar verslui, taikoma nuosekliai visose komandose, periodiškai audituojama dėl nukrypimo. Nenuoseklus klasifikavimas, kai kurios komandos dosnios, kai kurios griežtos, daro visos organizacijos incidentų duomenis tokius pat nepatikimus palyginimui, kaip būtų nenuosekliai klasifikuoti defektų duomenys.

### Sekite incidentų dažnį ir MTTR kartu, niekada izoliuotai

Gerėjantis MTTR kartu su augančiu incidentų dažniu gali rodyti komandą, kuri geriau gesina gaisrus, kol pagrindinis sistemos patikimumas iš tikrųjų blogėja; krintantis incidentų dažnis kartu su blogėjančiu MTTR gali rodyti retesnius, bet sunkesnius, sunkiau diagnozuojamus gedimus, pakeičiančius dažnus smulkius. Peržiūrėkite abu kartu, tiksliai atkartodami greičio ir stabilumo porų discipliną iš 2 dalies DORA metrikų, kad gautumėte sąžiningą bendrą vaizdą.

### Išgaukite ir sekite sisteminius veiksmų punktus iš pomirtinių analizių, ne tik metrikas

Tikroji pomirtinės analizės proceso vertė yra konkretūs, sisteminiai veiksmų punktai, kuriuos jis sukuria: pridėtas trūkstamas perspėjimas, patobulinta vykdymo knyga, pašalintas vienas gedimo taškas. Sekite šiuos veiksmų punktus iki užbaigimo ta pačia disciplina kaip techninės skolos užsakų sąrašą iš 4.5 temos, nes pomirtinė analizė, kuri duoda įžvalgų, bet jokio tolesnio vykdymo, švaisto organizacinį mokymąsi, kurį procesas turėjo užfiksuoti.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Sumaišyta, viena incidento reagavimo laiko metrika | Paprasta pranešti | Slepia, kuri konkreti fazė, aptikimas, patvirtinimas, išsprendimas, iš tikrųjų yra problema |
| Fazėmis išskaidytos incidentų metrikos | Diagnostinės, nurodo tiesiai į tinkamą taisymą | Reikalauja kruopštesnio kiekvieno fazių perėjimo instrumentavimo |
| Kaltinimu pagrįsta incidento peržiūra | Jaučiasi atskaitinga, tenkina norą priskirti atsakomybę | Iškreipia būsimo pranešimo sąžiningumą ir retai ištaiso tikrąją sisteminę priežastį |
| Nekaltinanti pomirtinės analizės praktika | Duoda sąžiningus duomenis ir tikrus sisteminius taisymus | Reikalauja nuolatinių kultūrinių investicijų ir vadovybės disciplinos išlaikyti |

Pagrindinė įtampa yra **individualios atskaitomybės patrauklumas prieš praktinį sąžiningo pranešimo poreikį**. Individo kaltinimas po incidento gali jaustis patenkinantis ir atrodyti kaip ryžtinga vadovystė, bet jis patikimai iškreipia kiekvieno būsimo incidento duomenis, nes žmonės nepraneša, vilkina patvirtinimą ar neteisingai klasifikuoja sunkumą, kai bijo asmeninių pasekmių. Išspręskite įtampą sąmoningai ir nuosekliai nekaltinančios praktikos naudai, suprasdami, kad tikra atskaitomybė kyla iš sistemos, leidusios gedimui įvykti, taisymo, o ne iš asmens, kuris atsitiktinai buvo šalia, kai tai nutiko, baudimo.

## Klausimai aptarti su komanda

1. **Ar išskaidome incidento reagavimo laiką į aptikimo, patvirtinimo ir išsprendimo fazes, ar sekame tik vieną sumaišytą skaičių?** Jei egzistuoja tik sumaišytas skaičius, pasirinkite neseną reikšmingą incidentą ir pabandykite atkurti fazių skirstymą retrospektyviai, kad pamatytumėte, ką jis būtų atskleidęs.

2. **Ar mūsų komanda tikrai tikėtų, kad mūsų pomirtinės analizės procesas yra nekaltinantis, ar baimė dėl pasekmių vis dar formuoja, kaip incidentai pranešami ir aptariami?** Paklauskite to tiesiai ir sąžiningai; deklaruota nekaltinanti politika, kuria iš tikrųjų negyvenama, nedaro patikimų duomenų.

3. **Ar dvi skirtingos komandos to paties incidento sunkumą klasifikuotų vienodai?** Pasirinkite tikrą, dviprasmį praeities incidentą ir paprašykite skirtingų komandų atstovų jį klasifikuoti nepriklausomai, tada palyginkite rezultatus.

4. **Ar peržiūrime incidentų dažnį ir MTTR kartu, ar vienas sulaukia daugiau dėmesio nei kitas?** Patikrinkite savo faktinę ataskaitų ir peržiūrų praktiką dėl šios poros, atkartojant tą pačią discipliną, kurią 2.10 tema rekomenduoja DORA stabilumo metrikoms.

5. **Kokia dalis mūsų pomirtinių analizių veiksmų punktų per pastaruosius šešis mėnesius iš tikrųjų užbaigta?** Jei šiuo metu to nesekate, tą spragą verta įvardyti; pomirtinės analizės procesas su žemu veiksmų punktų užbaigimo rodikliu duoda įžvalgų be tolesnio vykdymo.

6. **Ar baimė būti apkaltintam kada nors privertė ką nors vilkinti incidento pranešimą ar patvirtinimą?** Tai nepatogus, bet svarbus klausimas; sąžiningas „taip, ir štai kas nutiko“ atsakymas yra daug vertingesnis jūsų incidentų proceso sveikatai nei refleksyvus „ne“.

## Sektorių perspektyva

**Startuolis.** Incidentų reagavimas dažnai neformalus iš būtinybės su maža komanda, ir formalus fazių skaidymas iš pradžių gali būti nereikalingas. Įprotis, kurį verta priimti anksti, yra nekaltinančios diskusijos normos nuo pat pirmojo incidento, nes anksti nustatyti kultūriniai įpročiai daug lengviau išlaikomi nei pritaikomi vėliau, kai kaltinimo linkęs modelis jau įsitvirtino.

**Maža įmonė.** Paprastas, bendras incidentų žurnalas, net neformalus, su pagrindiniu sunkumo klasifikavimu ir trumpa nekaltinančia retrospektyva viskam reikšmingam, užfiksuoja didžiąją šios temos vertės dalį be sudėtingų įrankių ar specialios incidentų valdymo platformos.

**Didelė įmonė.** Nuoseklus sunkumo klasifikavimas ir tikra, nuolatinė nekaltinanti kultūra abu sunkiau išlaikomi mastu, ir abu būtini patikimiems, palyginamiems incidentų duomenims per dešimtis komandų. Investuokite į dokumentuotus klasifikavimo kriterijus, periodinį auditą ir aktyvų vadovybės nekaltinančio atsako demonstravimą, nes kultūrinis nuslinkimas link kaltinimo linkęs įsiskverbti palaipsniui be sąmoningo, nuolatinio kontrspaudimo.

**Valdžios sektorius.** Incidentai, veikiantys viešąsias paslaugas ar kritinę infrastruktūrą, dažnai sulaukia išorinio patikrinimo, žiniasklaidos dėmesio ar formalaus tyrimo, o tai sukuria stiprų spaudimą ieškoti kaltų, galintį tiesiogiai pakenkti vidinei nekaltinančiai praktikai, jei aktyviai nevaldomas. Išlaikykite aiškią vidinę nekaltinančią discipliną tikram sisteminiam mokymuisi, atskirtą nuo bet kokio išorinio atskaitomybės proceso, kuris gali sekti po rimto incidento, ir aiškiai perteikite šį skirtumą darbuotojams.

## Pavyzdžiai

**Didelė įmonė.** Mokėjimų bendrovės inžinerijos kultūra metų metus neformaliai traktavo incidentus kaip kažką, ko patvirtinimo reikia vengti, kad neatrodytum atsakingas, o tai vedė prie nuolat prastų aptikimo ir patvirtinimo laikų, kuriuos vadovybė iš pradžių priskyrė nepakankamiems stebėsenos įrankiams. Kultūrinis poslinkis link tikrai nekaltinančių pomirtinių analizių, įskaitant vadovybę, viešai ir konkrečiai giriančią greitą, sąžiningą incidento patvirtinimą, o ne tik greitą išsprendimą, davė išmatuojamą ir aptikimo, ir patvirtinimo laiko pagerėjimą per du ketvirčius, atskleisdamas, kad pradinė kliūtis buvo kultūrinė, kaltinimo baimė, o ne techninė, nepakankami įrankiai, kaip iš pradžių manyta.

**Valdžios sektorius.** Viešojo transporto agentūros operacijų centras istoriškai klasifikavo beveik kiekvieną paslaugos sutrikimą kaip „nedidelį“ savo vidiniame incidentų žurnale, modelis, kurį naujas saugos direktorius rado įtartinu, atsižvelgiant į nuolatinius, neformalius lauko darbuotojų skundus dėl rimtų pasikartojančių problemų. Tyrimas atskleidė, kad „nedidelio“ klasifikavimas leido išvengti sudėtingo formalaus pranešimo proceso, reikalaujamo aukštesniems sunkumo lygiams, sukuriant nenumatytą paskatą klasifikuoti per žemai. Agentūra supaprastino formalius pranešimo reikalavimus visiems sunkumo lygiams ir aiškiai apsaugojo darbuotojus nuo kaltinimo už sąžiningą sunkumo pranešimą, o vėlesni incidentų duomenys parodė tikslesnį ir gerokai didesnį tikrai reikšmingų sutrikimų dažnį, pagaliau suteikdami vadovybei sąžiningą vaizdą infrastruktūros investicijoms prioritetizuoti.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už tikrai nekaltinančias, gerai klasifikuotas, fazėmis išskaidytas incidentų metrikas yra sąžiningi duomenys, kurie iš tikrųjų skatina sisteminį tobulėjimą, o ne guodžiantis, bet klaidingas vaizdas, sukurtas baime paremto nepranešimo ar neteisingo klasifikavimo. Aukščiau pateiktas mokėjimų bendrovės pavyzdys tai rodo konkrečiai: kultūrinis taisymas, o ne įrankių investicija, išsprendė tai, ką vadovybė buvo neteisingai diagnozavusi kaip techninę aptikimo problemą.

Bendra nuosavybės kaina daugiausia yra kultūrinė ir proceso investicija: nuolatinis vadovybės įsipareigojimas nekaltinančiai praktikai, dokumentuoti ir audituojami sunkumo klasifikavimo kriterijai ir disciplina sekti pomirtinės analizės veiksmų punktus iki užbaigimo. Ta investicija kainuoja mažiau nei alternatyva, incidentų metrikų programa, duodanti užtikrintai neteisingus duomenis, nes baimė iškraipė kiekvieną jos įvestį.

## Antišablonai ir spąstai

- **Kaltinimu pagrįsta incidento peržiūra:** iškreipia pranešimo sąžiningumą, patvirtinimo greitį ir sunkumo klasifikavimą kiekvienam būsimam incidentui.
- **Tik sumaišyto reagavimo laiko skaičiaus sekimas:** slepia, kuri konkreti fazė, aptikimas, patvirtinimas, išsprendimas, iš tikrųjų yra problema.
- **Nenuoseklus sunkumo klasifikavimas tarp komandų:** daro visos organizacijos incidentų duomenis nepatikimus palyginimui.
- **Incidentų dažnio ir MTTR peržiūra izoliuotai:** praleidžia bendrą, sąžiningą vaizdą, kurį teikia suporuotas signalas.
- **Pomirtinės analizės procesas, duodantis įžvalgų, bet jokių užbaigtų veiksmų punktų:** švaisto organizacinį mokymąsi, kurį procesas turėjo užfiksuoti.
- **Deklaruota nekaltinanti politika, kuria vadovybė iš tikrųjų negyvena:** duoda tokį pat baimės varomą duomenų iškraipymą kaip atvirai kaltinimu pagrįsta kultūra.

## Brandos modelis

- **1 lygis, Pradinis:** Incidentų reagavimas neformalus, pranešimas nenuoseklus, o kaltinimo linkusi kultūra aktyviai atgraso nuo sąžiningo pranešimo.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras incidentų sekimas, bet sunkumo klasifikavimas nenuoseklus, o nekaltinanti praktika deklaruojama, bet negyvenama nuosekliai.
- **3 lygis, Standartizavimas:** Fazėmis išskaidytos incidentų metrikos su nuosekliu, dokumentuotu sunkumo klasifikavimu sekamos visoje organizacijoje su tikrai nekaltinančia pomirtinės analizės praktika.
- **4 lygis, Valdymas:** Incidentų dažnis ir MTTR peržiūrimi kartu, pomirtinės analizės veiksmų punktai sekami iki užbaigimo, o klasifikavimas periodiškai audituojamas dėl nuoseklumo.
- **5 lygis, Orkestravimas:** Organizacija turi įrodytą, ilgalaikę patirtį, kai nekaltinanti praktika duoda sąžiningus duomenis ir tikrus sisteminius taisymus, o incidentų metrikos tiesiogiai ir patikimai informuoja patikimumo investicijų sprendimus.

## Idėjos diskusijai

1. Ar mūsų pomirtinės analizės procesas atlaikytų sąžiningą patikrą, ar jis tikrai nekaltinantis?
2. Koks yra mūsų lėčiausio neseno incidento fazių skirstymas, aptikimas, patvirtinimas, išsprendimas?
3. Ar dvi komandos mūsų paskutinio reikšmingo incidento sunkumą klasifikuotų vienodai?
4. Kokia dalis mūsų neseniai atliktų pomirtinių analizių veiksmų punktų iš tikrųjų užbaigta?
5. Ar baimė būti apkaltintam kada nors paveikė, kaip incidentas buvo pranešamas ar aptariamas mūsų komandoje?

## Pagrindinės išvados

- **Nekaltinanti pomirtinės analizės kultūra yra būtina sąlyga** patikimiems incidentų duomenims; kaltinimo baimė iškreipia pranešimą, patvirtinimo greitį ir klasifikavimą.
- Išskaidykite reagavimo laiką į **aptikimo, patvirtinimo ir išsprendimo** fazes, kurių kiekviena nurodo skirtingą taisymą.
- Klasifikuokite sunkumą pagal **nuoseklius, dokumentuotus, audituojamus kriterijus**, atkartojant 5.1 temos ištrūkusių defektų discipliną.
- Peržiūrėkite **incidentų dažnį ir MTTR kartu**, niekada izoliuotai, ta pati porų disciplina kaip DORA stabilumo metrikų.
- Sekite **pomirtinės analizės veiksmų punktus iki užbaigimo**; metrika yra geros praktikos šalutinis produktas, o ne jos tikslas.

## Šaltiniai ir papildoma literatūra

- *Site Reliability Engineering: How Google Runs Production Systems*, redaktoriai Betsy Beyer, Chris Jones, Jennifer Petoff ir Niall Richard Murphy (nekaltinanti pomirtinės analizės praktika ir incidentų metrikos).
- *The Site Reliability Workbook*, redaktoriai Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara ir Stephen Thorne (praktinės incidentų reagavimo ir pomirtinės analizės rekomendacijos).
- *The Field Guide to Understanding Human Error*, autorius Sidney Dekker (pagrindinis argumentas už sisteminį, nekaltinantį gedimų tyrimą).
- Allspaw, John, „Blameless PostMortems and a Just Culture“, Etsy Engineering Blog (2012): ankstyva, įtakinga nekaltinančios praktikos formuluotė programinės įrangos operacijose.
