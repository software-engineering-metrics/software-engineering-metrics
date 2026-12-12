# 3.7 Kūrėjų patirties apklausos ir DevEx metrikos

## Apžvalga ir motyvacija

Ši tema užbaigia 3 dalį praktine mechanika, darančia kiekvienos ankstesnės temos savęs pranešamus duomenis patikimus: kaip suprojektuoti kūrėjų patirties (angl. developer experience, DevEx) apklausą, duodančią tikrą signalą, o ne populiarumo konkursą, ir kaip derinti apklausų duomenis su objektyviu instrumentavimu į metrikų rinkinį, pagal kurį organizacija iš tikrųjų gali veikti. Kiekviena šios dalies tema remiasi tam tikra savęs pranešimo forma, tiesiogiausiai pasitenkinimas ir gerovė (3.2 tema), bet ir veiklos rezultatai, komunikacija bei srautas gauna naudos iš gerai suprojektuotos apklausos, o blogai suprojektuota apklausa pakerta visų jų vertę vienu metu.

**Kūrėjų patirtis (DevEx)** yra platesnis, naujesnis įrėminimas, atsiradęs aplink tą pačią pagrindinę idėją, kurią formalizavo SPACE: faktinė, kasdienė inžinierių darbo atlikimo patirtis, trintis, įrankiai, pažintinė apkrova, grįžtamojo ryšio kilpos, pati yra išmatuojamas, gerinamas dalykas, o ne tik minkštas kultūrinis rūpestis. DevEx tyrimai, ypač sistema, kurią pasiūlė Abi Noda, Margaret-Anne Storey, Nicole Forsgren ir Michaela Greiler, organizuoja šią patirtį aplink tris dimensijas: grįžtamojo ryšio kilpas, pažintinę apkrovą ir srauto būseną, kurios glaudžiai atitinka ir pratęsia SPACE dimensijas, kurias ši dalis jau aprėpė išsamiai.

Didelėms komandoms skirtumas tarp apklausos, duodančios patikimą signalą, ir tos, kuri duoda triukšmą ar, dar blogiau, aktyviai klaidinančius duomenis, visiškai slypi dizaino detalėse, kurias aprėpia ši tema: klausimų formuluotėje, atsakymų skalės pasirinkime, imtyje ir dažnume bei tame, kaip rezultatai perduodami atgal respondentams. Įmonių ir valdžios organizacijos, vykdančios šias apklausas dideliu mastu, tūkstančiams inžinierių, negali sau leisti suklysti, nes tokio masto ydingas instrumentas duoda užtikrintai klaidingas išvadas, formuojančias tikrus išteklių skyrimo sprendimus.

## Pagrindiniai principai

- **Apklausos dizaino kokybė lemia duomenų patikimumą daug labiau nei apklausos ilgis ar rafinuotumas.** Trumpa, gerai suprojektuota apklausa kiekvieną kartą nugali ilgą, blogai suprojektuotą.
- **Atsakymų dažnis pats savaime yra signalas**, o ne tik duomenų rinkimo metrika; mažėjantis dažnis dažnai rodo nykstantį pasitikėjimą procesu.
- **Derinkite apklausų duomenis su objektyviu instrumentavimu**, kur įmanoma, laikydamiesi 1.5 temos instrumentavimo principo; naudokite apklausų duomenis būtent tam, ko objektyvūs duomenys užfiksuoti negali.
- **Uždarykite ratą su respondentais.** Apklausa, kuri niekada matomai nesukelia jokio pokyčio, išmoko žmones nustoti jos rimtai vertinti.
- **DevEx ir SPACE yra papildomi to paties pagrindinio rūpesčio įrėminimai**, o ne konkuruojančios sistemos, tarp kurių reikia rinktis.

## Rekomendacijos

### Projektuokite klausimus aiškiai ir venkite vedančios ar dvigubos formuluotės

Rašykite apklausos klausimus, klausiančius tiksliai apie vieną dalyką, paprasta kalba, neįterpdami prielaidos į patį klausimą. „Kiek esate patenkinti mūsų įrankiais ir dokumentacija?“ yra dvigubas klausimas, kuris sulieja du potencialiai labai skirtingus atsakymus į vieną painų atsakymą. Padalykite jį į du atskirus klausimus. Venkite vedančios formuluotės, pavyzdžiui, „kiek mūsų neseniai investicija į įrankius pagerino jūsų patirtį?“, kuri numano, kad pagerėjimas įvyko, užuot neutraliai klausus, ar jis įvyko.

### Naudokite nuoseklias atsakymų skales ir išbandykite naujus klausimus prieš plačią diegimą

Standartizuokite nuoseklią atsakymų skalę (penkių ar septynių balų [Likerto](https://en.wikipedia.org/wiki/Likert_scale) skalė yra įprasta ir gerai ištirta) visame savo apklausos instrumente, kad atsakymai būtų palyginami tarp klausimų ir laikui bėgant. Išbandykite bet kurį naują klausimą su maža grupe prieš diegiant jį visoje organizacijoje, kad pagautumėte dviprasmišką formuluotę ar netikėtą interpretaciją, kol ji nesugadino viso duomenų rinkinio.

### Traktuokite atsakymų dažnį kaip diagnostinį signalą pats savaime

Sekite apklausos atsakymų dažnį per iš eilės einančius ciklus ir traktuokite mažėjantį dažnį kaip įspėjamąjį ženklą, vertą tiesioginio tyrimo, panašiai kaip pasitikėjimo signalas, aptartas 3.2 temoje. Krintantis atsakymų dažnis dažnai rodo apklausų nuovargį, nykstantį pasitikėjimą, kad rezultatai veda į veiksmus, ar augančias abejones, kad anonimiškumas nėra tikrai apsaugotas, kurių kiekvienas nusipelno tiesioginio tyrimo, o ne atmetimo kaip paprasto duomenų rinkimo nepatogumo.

### Derinkite apklausų duomenis su objektyviu DevEx instrumentavimu

Suporuokite subjektyvius apklausos atsakymus su objektyviais signalais, kur jie egzistuoja: kūrimo (build) laiku, testų rinkinio vykdymo laiku, vietinės kūrimo aplinkos nustatymo laiku ir srauto laiko bei pertraukimų duomenimis iš 3.6 temos. Apklausos atsakymas „mūsų kūrimas per lėtas“ tampa daug veiksmingesnis suporuotas su faktine išmatuota kūrimo laiko tendencija, o derinys pagauna atvejus, kai suvokimas ir objektyvi tikrovė išsiskiria bet kuria kryptimi, kas pats savaime verta tyrimo.

### Uždarykite ratą: skelbkite rezultatus ir matomus tolesnius veiksmus

Po kiekvieno apklausos ciklo paskelbkite sąžiningą rezultatų santrauką, įskaitant rezultatus, kuriuos vadovybė mieliau nepabrėžtų, ir viešai įsipareigokite bent vienam konkrečiam veiksmui, atliktam kaip atsakas. Apklausa, kuri nesukelia matomų tolesnių veiksmų, išmoko respondentus, kad jų sąžiningas indėlis nesvarbus, o tai blogina ir atsakymų dažnį, ir atsakymų sąžiningumą kiekviename vėlesniame cikle. Ši rato uždarymo disciplina dažnai yra didžiausias vienas veiksnys, lemiantis, ar DevEx apklausų programa lieka naudinga daugelį metų, ar lėtai virsta formaliu varnelių dėjimo pratimu.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Ilga, išsami apklausa | Turtingi, detalūs duomenys per daug temų | Mažesnis atsakymų dažnis, didesnis nuovargis, daugiau vietos blogai suprojektuotiems klausimams |
| Trumpa, sutelkta apklausa | Didesnis atsakymų dažnis, lengviau gerai suprojektuoti | Mažesnė aprėptis; gali praleisti atsirandančią problemą už pasirinkto fokuso |
| Vien apklausų duomenys | Tiesiogiai fiksuoja subjektyvią patirtį | Pažeidžiami šališkumo ir negali būti patikrinti pagal objektyvią tikrovę |
| Apklausa kartu su objektyviu instrumentavimu | Pagauna suvokimo ir tikrovės išsiskyrimą, veiksmingesnė | Reikalauja daugiau duomenų integravimo pastangų |

Pagrindinė įtampa yra **aprėptis prieš atsakymų kokybę**. Ilgesnė, išsamesnė apklausa aprėpia daugiau, bet blogina atsakymų dažnį ir didina riziką, kad blogai suprojektuoti klausimai praslys; trumpa, sutelkta apklausa gauna geresnės kokybės atsakymus, bet rizikuoja praleisti ką nors svarbaus už savo apimties. Išspręskite įtampą išlaikydami pagrindinę, pasikartojančią apklausą trumpą ir gerai išbandytą, o retkarčiais vykdydami aiškiai pažymėtas giluminio nagrinėjimo apklausas konkrečioms temoms, kurioms reikia detalesnio tyrinėjimo, užuot bandę aprėpti viską kiekviename cikle.

## Klausimai aptarti su komanda

1. **Ar kada nors išbandėme naują apklausos klausimą su maža grupe prieš diegdami jį plačiai, ar nauji klausimai keliauja tiesiai į pilną apklausą?** Bandomojo žingsnio praleidimas yra dažnas būdas, kuriuo dviprasmiški ar dvigubi klausimai sugadina visą duomenų rinkinį, kol niekas nepastebi, kad formuluotė buvo neaiški.

2. **Ką atsakymų dažnis darė per pastaruosius kelis apklausų ciklus ir ar ištyrėme kritimą, jei jis įvyko?** Traktuokite šią tendenciją kaip tikrą signalą, vertą aptarimo, o ne tik duomenų rinkimo nepatogumą, kurį pažymima tarp kitko.

3. **Ar derinome apklausų duomenis su kokiu nors objektyviu instrumentavimu, ar subjektyvus suvokimas mūsų ataskaitose stovi visiškai vienas?** Nustatykite bent vieną vietą, kur apklausos klausimo suporavimas su objektyviais duomenimis, kūrimo laiku, diegimų dažniu, galėtų padaryti rezultatą veiksmingesnį.

4. **Kokį konkretų veiksmą atlikome kaip tiesioginį, matomą paskutinio apklausos ciklo rezultatą ir ar pranešėme apie tą veiksmą respondentams?** Jei sąžiningas atsakymas yra „nieko matomo“, ta spraga tikriausiai jau žlugdo pasitikėjimą instrumentu, nesvarbu, ar tai jau pasirodė atsakymų dažnyje.

5. **Ar kuris nors iš mūsų dabartinių apklausos klausimų yra vedantis ar dvigubas ir ar pastebėtume, jei būtų?** Peržiūrėkite savo faktinius dabartinius klausimus pagal šį konkretų testą kaip grupės pratimą.

6. **Kaip mūsų DevEx ar SPACE apklausų duomenys palyginami su objektyviais signalais, kai abu atrodo nesutaria, ir ką tas nesutapimas mums sako?** Atvejis, kai suvokimas ir objektyvūs duomenys išsiskiria, dažnai diagnostiškai vertingesnis nei atvejis, kai jie sutampa, nes pati spraga yra informatyvi.

## Sektorių perspektyva

**Startuolis.** Paprasta, labai trumpa pulso apklausa, kartais vos vienas ar du klausimai, vykdoma neformaliai ir dažnai, paprastai pakanka tokiu mastu, o formalus instrumento dizaino griežtumas svarbus mažiau, kai steigėjas vis dar gali reguliariai tiesiogiai pasikalbėti su beveik visais.

**Maža įmonė.** Nemokamas ar pigus apklausų įrankis su trumpu, pritaikytu klausimų rinkiniu, vykdomas kas ketvirtį, užfiksuoja didžiąją dalį vertės čia be specialios apklausų dizaino patirties. Teikite pirmenybę rato uždarymo disciplinai, o ne rafinuotumui; net maža komanda gauna naudos matomai veikdama pagal tai, ką atskleidžia trumpa apklausa.

**Didelė įmonė.** Apklausos dizaino kokybė didžiuliu mastu svarbi, nes ydingas klausimas ar sulaužyta anonimiškumo garantija sugadina duomenis tūkstančiuose respondentų vienu metu, o gautos užtikrintai klaidingos išvados gali nukreipti reikšmingus išteklių skyrimo sprendimus. Investuokite į tikrą apklausų dizaino patirtį arba bendradarbiaukite su nusistovėjusia DevEx matavimo platforma, užuot kūrę ad hoc instrumentą viduje.

**Valdžios sektorius.** Atsakymų dažnis ir pasitikėjimas ypač trapūs organizacijose, kur darbuotojai gali jau būti atsargūs dėl to, kaip duomenys naudojami viduje. Investuokite per daug į skaidrias anonimiškumo garantijas ir matomus tolesnius veiksmus būtent tam, kad sukurtumėte pasitikėjimą, kuris daro įmanomą sąžiningą atsakymų dažnį aplinkoje, kur skepticizmas dėl duomenų naudojimo gali būti didesnis nei tipinėje privačiojo sektoriaus aplinkoje.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovės pradinė DevEx apklausa apėmė klausimą, prašantį inžinierių įvertinti „pasitenkinimą įrankiais ir procesu“, dvigubą klausimą, sulydžiusį du labai skirtingus rūpesčius. Kai bendras balas grįžo viduriniškas, vadovybė negalėjo pasakyti, ar problema buvo įrankiai, procesas ar abu, o pradinės taisymo pastangos dvejus ketvirčius taikėsi į netinkamą sritį. Klausimo padalijimas vėlesnėje peržiūroje atskleidė, kad įrankių balas iš tikrųjų stiprus, o proceso balas prastas, nukreipdamas investicijas link sudėtingo išleidimo patvirtinimo proceso supaprastinimo, kuris davė išmatuojamą pasitenkinimo pagerėjimą per vieną ketvirtį, skirtingai nei ankstesnės pastangos, orientuotos į įrankius, kurios parodė mažai poveikio.

**Valdžios sektorius.** Nacionalinės skaitmeninės agentūros pirmoji DevEx apklausa turėjo atsakymų dažnį žemiau 30 %, o vidinė peržiūra nustatė, kad darbuotojai plačiai tikėjo, ir, kaip pasirodė, teisingai, kad atskiri vadovai gali matyti, kas atsakė, o kas ne, nors suvestiniai rezultatai turėjo būti anoniminiai. Agentūra perėjo prie tikrai nepriklausomos, trečiosios šalies apklausų platformos su patikrintu anonimiškumu, aiškiai ir pakartotinai pranešė apie pokytį ir paskelbė aiškią ankstesnio ciklo rezultatų santrauką kartu su trimis konkrečiais veiksmais, atliktais kaip atsakas. Atsakymų dažnis pakilo iki daugiau nei 70 % per du ciklus, o agentūros vadovybė būtent tikro anonimiškumo ir matomų tolesnių veiksmų derinį nurodė kaip priežastį, kodėl pasitikėjimas instrumentu atsigavo.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už gerai suprojektuotą DevEx apklausų programą yra patikimi, veiksmingi duomenys apie dimensiją, kūrėjų patirtį, kuri kitaip lieka nematoma, kol pasirodo kaip kaita ar pristatymo sulėtėjimas. Aukščiau pateiktas programinės įrangos bendrovės pavyzdys rodo klaidingo dizaino kainą: du ketvirčiai klaidingai nukreiptų taisymo pastangų, nes vienas blogai suformuluotas klausimas sulydė du skirtingus rūpesčius.

Bendra nuosavybės kaina apima apklausų įrankius, šios temos rekomenduojamą dizaino ir bandymo discipliną ir nuolatinį įsipareigojimą uždaryti ratą matomais tolesniais veiksmais kiekvieną ciklą. Tas įsipareigojimas, labiau nei bet kokia įrankių kaina, lemia, ar apklausų programa išlieka naudinga metų metus, ar virsta varnelių dėjimo pratimu, kuris laikui bėgant duoda vis mažiau patikimų duomenų.

## Antišablonai ir spąstai

- **Dvigubi ar vedantys klausimai:** sulydo skirtingus rūpesčius ar iškreipia atsakymus ir dažnai lieka neaptikti be bandymo.
- **Bandomojo žingsnio praleidimas naujiems klausimams:** leidžia dviprasmiškai formuluotei sugadinti viso masto duomenų rinkinį.
- **Mažėjančio atsakymų dažnio ignoravimas:** praleidžia svarbų pasitikėjimo signalą pats savaime.
- **Niekada neuždarant rato matomais tolesniais veiksmais:** išmoko respondentus, kad sąžiningas indėlis nesvarbus, blogindamas būsimų duomenų kokybę.
- **Apklausų duomenų traktavimas kaip pakankamų vienų, be objektyvaus patvirtinimo:** praleidžia atvejus, kai suvokimas ir tikrovė išsiskiria bet kuria kryptimi.
- **Silpnos ar nepatikrinamos anonimiškumo garantijos:** greičiausias būdas sugriauti ir atsakymų dažnį, ir atsakymų sąžiningumą.

## Brandos modelis

- **1 lygis, Pradinis:** Apklausos klausimai ad hoc ir neišbandyti, atsakymų dažnis nesekamas kaip signalas, o rezultatai retai veda į matomus veiksmus.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikra apklausų dizaino disciplina, bet bandymas nenuoseklus, o ratas nepatikimai uždaromas su respondentais.
- **3 lygis, Standartizavimas:** Klausimai išbandomi prieš diegiant, atsakymų dažnis sekamas ir tiriamas, kai krenta, o rezultatai nuosekliai skelbiami bent su vienu konkrečiu tolesniu veiksmu.
- **4 lygis, Valdymas:** Apklausų duomenys sistemingai derinami su objektyviu instrumentavimu, o jų išsiskyrimas aktyviai tiriamas kaip diagnostinis signalas.
- **5 lygis, Orkestravimas:** Organizacija turi brandžią, pasitikimą, kelerių metų apklausų programą su nuosekliai dideliais atsakymų dažniais, įrodomais matomais veiksmais iš kiekvieno ciklo ir pasiekimais gaudant ir taisant blogai suprojektuotus klausimus, kol jie nesugadino duomenų.

## Idėjos diskusijai

1. Ar koks nors dabartinis mūsų instrumento apklausos klausimas kada nors supainiojo ar suklaidino respondentą?
2. Koks buvo paskutinis konkretus veiksmas, kurį atlikome kaip tiesioginį apklausų duomenų rezultatą?
3. Kaip žinotume, kad mūsų anonimiškumo garantija buvo sulaužyta, net netyčia?
4. Kur mūsų apklausų duomenys sutampa ar nesutampa su objektyviu instrumentavimu ir ką tai mums sako?
5. Ko reikėtų, kad padvigubintume dabartinį atsakymų dažnį?

## Pagrindinės išvados

- Apklausos **dizaino kokybė**, aiškūs, vienos sąvokos, nešališki klausimai, svarbesnė už ilgį ar rafinuotumą.
- **Atsakymų dažnis yra signalas pats savaime**; tirkite kritimą, o ne traktuokite jį kaip paprastą nepatogumą.
- **Derinkite apklausų duomenis su objektyviu instrumentavimu**, kad pagautumėte suvokimo ir tikrovės išsiskyrimą.
- **Uždarykite ratą**: skelbkite rezultatus ir matomus tolesnius veiksmus kiekvieną ciklą, kitaip pasitikėjimas instrumentu nyks.
- **DevEx ir SPACE yra papildomi**, o ne konkuruojantys to paties pagrindinio rūpesčio dėl kūrėjų patirties įrėminimai.

## Šaltiniai ir papildoma literatūra

- Noda, Abi, Margaret-Anne Storey, Nicole Forsgren, and Michaela Greiler, „DevEx: What Actually Drives Productivity“, *ACM Queue* (2023): DevEx sistema, apimanti grįžtamojo ryšio kilpas, pažintinę apkrovą ir srauto būseną.
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, „The SPACE of Developer Productivity“, *ACM Queue* (2021).
- *Ask Your Developer: How to Harness the Power of Software Developers and Win in the 21st Century*, autorius Jeff Lawson (organizacinė investicija į kūrėjų patirtį).
- *Designing and Conducting Survey Research: A Comprehensive Guide*, autoriai Louis M. Rea ir Richard A. Parker (bendroji apklausų dizaino metodika, taikoma DevEx instrumentams).
