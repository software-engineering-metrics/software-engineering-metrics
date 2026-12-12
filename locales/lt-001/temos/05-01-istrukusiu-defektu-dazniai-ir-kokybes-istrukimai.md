# 5.1 Ištrūkusių defektų dažnis ir kokybės ištrūkimai

## Apžvalga ir motyvacija

**Ištrūkusių defektų dažnis** (angl. escaped defect rate) matuoja defektus, pasiekiančius gamybą ir veikiančius tikrus vartotojus, skirtingai nuo defektų, pagautų anksčiau per testavimą, kodo peržiūrą ar statinę analizę, visa tai aprėpta šios knygos 4 dalyje. Skirtumas labai svarbus: defektas, pagautas kodo peržiūroje, kainuoja minutes ištaisyti ir joks vartotojas jo niekada nemato; tas pats defektas, jei ištrūksta į gamybą, gali kainuoti valandas incidentų reagavimo, tikrą klientų žalą ir išmatuojamą pasitikėjimo smūgį. Ši metrika iš tikrųjų yra galutinė rezultatų kortelė viskam, ką aprėpia 4 dalis, nes augantis ištrūkusių defektų dažnis, nepaisant stiprių vidinių kokybės metrikų (sudėtingumo, padengimo, statinės analizės), paprastai reiškia, kad tie vidiniai signalai iš tikrųjų nepagauna gedimų režimų, svarbių tikriems vartotojams.

Ši tema traktuoja ištrūkusius defektus su rimtumu, kurio nusipelno jų kaina, nepasiduodama pagundai traktuoti neapdoroto skaičiaus kaip paprastos rezultatų lentelės. Ne visi defektai vienodi: rašybos klaida retai peržiūrimame pagalbos tekste ir duomenų pažeidimo klaida finansinių operacijų sistemoje abu techniškai yra ištrūkę defektai, o traktuoti juos tapačiai duoda metriką, kuri arba per daug triukšminga, kad pagal ją būtų galima veikti, arba, dar blogiau, aktyviai klaidina apie tai, kur gyvena tikroji rizika. Šios temos pagrindinė rekomendacija, sunkumu pasvertas sekimas su atidžiu dėmesiu tam, kaip defektai klasifikuojami, nukreipta tiesiai į tą problemą.

Didelėms komandoms ištrūkusių defektų dažnis yra vienas aiškiausių tiltų tarp šios knygos vidinių inžinerijos metrikų ir klientui nukreipto pasaulio, kuriuo rūpinasi visa 5 dalis. Įmonių organizacijos naudoja jį pagrįsti investicijoms į testavimo ir peržiūros praktikas iš 4 dalies; valdžios organizacijos, kur ištrūkęs defektas gali reikšti neteisingą išmokų skaičiavimą ar nepavykusią viešosios paslaugos sąveiką, traktuoja jį kaip tiesioginį visuomenės pasitikėjimo ir teisinės ekspozicijos matą, o ne tik vidinę inžinerijos statistiką.

## Pagrindiniai principai

- **Ištrūkusių defektų dažnis yra galutinė vidinės kokybės praktikos rezultatų kortelė.** Augantis dažnis, nepaisant stiprių 4 dalies metrikų, reiškia, kad tos metrikos nepagauna to, kas svarbu.
- **Sunkumas svarbesnis už neapdorotą skaičių.** Svertykite defektus pagal faktinį poveikį klientui ar verslui, o ne traktuokite kiekvieną ištrūkimą vienodai.
- **Klasifikavimo nuoseklumas būtinas.** Dvi komandos, klasifikuojančios sunkumą skirtingai, duoda skaičius, kurių negalima sąžiningai palyginti.
- **Ši metrika pažeidžiama apibrėžties manipuliavimo**, kaip ir pakeitimų nesėkmių dažnis (2.10 tema): susiaurinimas to, kas skaičiuojama „defektu“, pagražina skaičių nesumažinant tikros klientų žalos.
- **Pagrindinių priežasčių kategorizavimas paverčia skaičių diagnostiniu įrankiu.** Žinoti, *kodėl* defektai ištrūksta, yra veiksmingiau nei žinoti tik, kiek jų ištrūko.

## Rekomendacijos

### Svertykite ištrūkusius defektus pagal sunkumą, naudodami nuoseklią, dokumentuotą skalę

Klasifikuokite kiekvieną ištrūkusį defektą naudodami fiksuotą sunkumo skalę (dažniausiai kritinis, didelis, mažas ar sunumeruotas atitikmuo) pagal faktinį poveikį klientui ar verslui: duomenų praradimas ar pažeidimas, saugumo ekspozicija ir visiškas funkcijos nepasiekiamumas yra viršuje; kosmetinė problema be funkcinio poveikio yra apačioje. Sekite sunkumu pasvertą tendenciją, o ne tik neapdorotą skaičių, kad mažų problemų šuolis vizualiai nenustelbtų mažesnio, bet daug reikšmingesnio kritinių problemų padidėjimo.

### Standartizuokite klasifikavimo kriterijus tarp komandų

Skirtingos komandos, palikus joms klasifikuoti sunkumą nepriklausomai, nuslys link skirtingų standartų, kai kurios konservatyvių, kai kurios švelnių, todėl tarpkomandinis palyginimas taps beprasmis ir, dar blogiau, atsiras paskata klasifikuoti dosniai žemyn, kad komandos pačios skaičiai atrodytų geriau (1.2 temos apibrėžties manipuliavimo variantas). Paskelbkite aiškius, pavyzdžiais pagrįstus klasifikavimo kriterijus ir periodiškai audituokite klasifikacijų pavyzdį tarp komandų nuoseklumui patikrinti.

### Sekite [pagrindinę priežastį](https://en.wikipedia.org/wiki/Root_cause_analysis), o ne tik skaičių ir sunkumą

Kiekvienam ištrūkusiam defektui užrašykite, kodėl jis ištrūko: testavimo spraga, praleistas kraštutinis atvejis reikalavimuose, aplinkos skirtumas tarp tarpinės ir gamybos aplinkos, peržiūra, praleidusi problemą. Kaupkite šiuos pagrindinių priežasčių duomenis laikui bėgant sistemingiems modeliams rasti; jei konkreti kategorija (tarkime, aplinkos skirtumo defektai) dominuoja jūsų ištrūkimuose, tai rodo tiesiai į konkrečią, ištaisomą proceso spragą, o ne neaiškų bendrą raginimą „daugiau testuoti“.

### Susiekite ištrūkusius defektus su jų atsiradimo vidiniais kokybės signalais

Kur įmanoma, atsekite ištrūkusį defektą iki kodo srities, iš kurios jis atėjo, ir patikrinkite, ar ta sritis rodė įspėjamuosius ženklus 4 dalies metrikose: ar tai buvo sudėtingumo karštasis taškas (4.1 tema, 4.3 tema), ar turėjo žemą mutantų nužudymo dažnį (4.2 tema), ar statinė analizė ką nors pažymėjo netoliese (4.4 tema). Šis ryšys yra tai, kas patvirtina, ar jūsų vidinės kokybės metrikos iš tikrųjų prognozuoja tikrus klientui matomus defektus, ar jos matuoja tai, kas, jūsų konkrečiame kontekste, nekoreliuoja su tuo, ką klientai iš tikrųjų patiria.

### Saugokitės, kad defektų klasifikavimas netaptų kaltinimo pratimu

Aiškiai įrėminkite defektų pagrindinių priežasčių analizę kaip sistemų klausimą, pagal 1.1 temos diagnostinį įrėminimą, o ne individualaus kaltinimo pratimą. Komanda, bijanti kaltės už ištrūkusį defektą, turi stiprią paskatą nepranešti, klasifikuoti žemyn ar priešintis kruopščiai pagrindinių priežasčių analizei, o visa tai sugadina būtent tuos duomenis, nuo kurių ši tema priklauso. Be kaltinimo pomirtinės analizės praktika, aprėpta išsamiau 6.2 temoje, čia taikoma tiesiogiai.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Neapdorotas ištrūkusių defektų skaičius | Paprasta pranešti | Traktuoja rašybos klaidą ir duomenų pažeidimo klaidą tapačiai; triukšmingas ir klaidinantis |
| Sunkumu pasvertas sekimas | Tiksliau atspindi faktinį poveikį klientui | Reikalauja nuoseklaus, discipliną reikalaujančio klasifikavimo |
| Nuo komandos nepriklausomi klasifikavimo standartai | Lankstūs, mažos koordinavimo pridėtinės sąnaudos | Duoda neprilyginamus skaičius tarp komandų; kviečia švelnų nuokrypį |
| Standartizuotas, audituojamas klasifikavimas | Sąžiningas, palyginamas, atsparus manipuliavimui | Reikalauja nuolatinio valdymo ir periodinių audito pastangų |

Pagrindinė įtampa yra **vietinis lankstumas prieš tarpkomandinį palyginamumą**. Leisti kiekvienai komandai klasifikuoti defektų sunkumą taip, kaip tinka jos pačios kontekstui, paprasčiau įgyvendinti, bet tai duoda skaičius, kurių negalima sąžiningai palyginti ar apjungti organizaciniu lygiu, ir sukuria tylią paskatą komandai klasifikuoti dosniai savo metrikoms apsaugoti. Išspręskite įtampą investuodami į standartizuotus, dokumentuotus klasifikavimo kriterijus ir periodinius tarpkomandinius auditus, traktuodami tai kaip valdymo darbą (1.4 tema), vertą investicijos, atsižvelgiant į tai, kaip tiesiogiai ši metrika susijusi su tikru poveikiu klientams.

## Klausimai aptarti su komanda

1. **Ar sekame ištrūkusius defektus pagal sunkumą, ar neapdorotas skaičius traktuoja mažą kosmetinę problemą taip pat kaip kritinę duomenų problemą?** Paimkite savo faktinį skydelį ir patikrinkite; jei sunkumo svertinimo dar nėra, tai vienintelis vertingiausias pakeitimas, kurį rekomenduoja ši tema.

2. **Ar dvi skirtingos komandos klasifikuotų to paties defekto sunkumą vienodai, ar klasifikavimas organizacijoje išsiskyrė?** Pasirinkite tikrą, dviprasmį praeities defektą ir paprašykite dviejų skirtingų komandų atstovų jį klasifikuoti nepriklausomai; palyginkite rezultatus sąžiningai.

3. **Kokia yra mūsų dažniausia ištrūkusių defektų pagrindinė priežastis ir ar mūsų dabartinis procesas iš tikrųjų ją sprendžia, ar tiesiog toliau reaguojame į atskirus incidentus, kai jie įvyksta?** Sukaupkite savo pagrindinių priežasčių duomenis per pastaruosius kelis mėnesius ir ieškokite vyraujančio modelio.

4. **Ar mūsų ištrūkę defektai atsekami iki sričių, kurias mūsų vidinės kokybės metrikos (sudėtingumas, padengimas, statinė analizė) jau pažymėjo kaip rizikingas?** Šis ryšys patvirtina, ar jūsų 4 dalies metrikos yra tikrai prognostinės jūsų konkrečiame kontekste, ar praleidžia gedimų režimus, kurie iš tikrųjų svarbūs.

5. **Ar mūsų defektų klasifikavimo procesas jaučiasi saugus, ar inžinieriai bijo kaltės, pranešdami ar klasifikuodami defektą, su kuriuo yra susiję?** Kaltinimui linkusi kultūra sistemingai gadina šiuos duomenis per nepranešimą ir švelnų klasifikavimą; būkite sąžiningi dėl savo dabartinės kultūros čia.

6. **Ar mūsų ištrūkusių defektų dažnis kada nors pagerėjo įtartinai greitai be atitinkamo testavimo ar peržiūros praktikos pokyčio?** Kaip ir su pakeitimų nesėkmių dažniu (2.10 tema), tai aiškiausias ženklas, kad pasikeitė klasifikavimo kriterijai, o ne tikra rizika.

## Sektorių perspektyva

**Startuolis.** Formalus sunkumo klasifikavimas dažnai nereikalingas su nedideliu defektų kiekiu ir maža komanda, galinčia aptarti kiekvieną tiesiogiai. Įprotis, vertas ankstyvo priėmimo, yra tiesiog sekti defektus nuosekliai nuo pat pradžių, net neformaliai, kad istoriniai duomenys egzistuotų, kai komanda išauga pakankamai, kad reikėtų formalesnės analizės.

**Maža įmonė.** Paprasta, bendra sunkumo skalė, net trijų lygių (kritinis, didelis, mažas), nuosekliai taikoma to, kas tvarko palaikymą ir klaidų atranką, užfiksuoja didžiąją dalį šios temos vertės be sudėtingų įrankių ar specialios kokybės funkcijos.

**Didelė įmonė.** Tarpkomandinis klasifikavimo nuoseklumas čia yra didžiausio svertinio poveikio investicija, nes nenuoseklūs standartai dešimtyse komandų daro visos organizacijos kokybės palyginimą beprasmį. Investuokite į dokumentuotus, pavyzdžiais pagrįstus klasifikavimo kriterijus ir periodinį auditą ir sistemingai susiekite ištrūkusius defektus su 4 dalies vidiniais kokybės signalais, kad patvirtintumėte, kurie iš tų signalų iš tikrųjų prognostiniai jūsų organizacijai.

**Valdžios sektorius.** Ištrūkęs defektas viešoje ar išmokų skaičiavimo sistemoje turi teisinį ir visuomenės pasitikėjimo svorį, viršijantį jo inžinerinę kainą. Traktuokite sunkumo klasifikavimą su ypatingu griežtumu defektams, veikiantiems piliečiams skirtas paslaugas, ir būkite pasirengę, kad klasifikavimo sprendimai susidurs su išoriniu patikrinimu, o tai yra stiprus argumentas už dokumentuotus, audituotus, nuoseklius kriterijus, o ne ad hoc sprendimus.

## Pavyzdžiai

**Didelė įmonė.** Prenumeratos programinės įrangos bendrovės ištrūkusių defektų skaičius augo du ketvirčius, ir pradinis rūpestis sutelktas į neapdorotą skaičių. Sunkumu pasverta analizė atskleidė, kad padidėjimas beveik visiškai susideda iš mažų, kosmetinių problemų, sutampančių su neseniu vartotojo sąsajos perprojektavimu, o kritiniai ir dideli defektai per tą patį laikotarpį iš tikrųjų šiek tiek sumažėjo. Mažų problemų šuolio pagrindinių priežasčių analizė nurodė vizualinės regresijos testavimo spragą būtent naujiems sąsajos komponentams, tikslinį, pigų pataisymą, kuris būtų visiškai praleistas, jei komanda būtų reagavusi į neapdorotą, nesvertą skaičių kaip į nediferencijuotą kokybės krizę.

**Valdžios sektorius.** Valstijos nedarbo agentūros išmokų skaičiavimo sistema turėjo ištrūkusį defektą, kuris kelis mėnesius neteisingai atmesdavo nedidelį procentą kitaip tinkamų prašymų, kol buvo aptiktas. Pagrindinių priežasčių tyrimas nustatė, kad defektas kilo iš kodo srities, anksčiau pažymėtos kaip sudėtingumo karštasis taškas (4.1 tema, 4.3 tema) vidinėje kokybės peržiūroje prieš aštuoniolika mėnesių, bet karštasis taškas niekada nebuvo prioritetizuotas taisymui, nes dar nebuvo įvykęs joks defektas, kuris būtų padaręs riziką konkrečią. Agentūros peržiūrėtas procesas dabar aiškiai suteikia didesnį svorį karštaisiais taškais pažymėtoms sritims testavimo ir peržiūros prioritete būtent dėl šio įrodyto, patvirtinto ryšio tarp vidinių sudėtingumo signalų ir tikros ištrūkusių defektų rizikos.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už griežtą ištrūkusių defektų dažnio sekimą, su sunkumo svertinimu ir pagrindinių priežasčių analize, yra gebėjimas nukreipti kokybės investicijas ten, kur jos iš tikrųjų sumažins klientui matomą žalą, o ne reaguoti į nediferencijuotą skaičių, kuris be skirtumo maišo trivialias ir sunkias problemas. Aukščiau pateiktas prenumeratos programinės įrangos pavyzdys tai rodo aiškiai: reakcija į neapdorotą skaičių būtų paskatinusi platų, nesutelktą kokybės iniciatyvą, o sunkumu pasvertas, pagrindinėmis priežastimis informuotas atsakas nustatė konkretų, pigų, tikslinį pataisymą.

Bendra nuosavybės kaina apima klasifikavimo discipliną (nuoseklius kriterijus, periodinius auditus) ir pagrindinių priežasčių sekimo pastangas, abi daugiausia proceso investicijos, o ne įrankių kaina. Ta investicija tiesiogiai atsiperka išvengta klientų žalos ir incidentų reagavimo kaina, nukreipiant kokybės pastangas į faktinius, patvirtintus ištrūkusių defektų rizikos šaltinius.

## Antišablonai ir spąstai

- **Neapdoroto defektų skaičiaus traktavimas kaip metrikos:** sulieja trivialias ir sunkias problemas ir užgožia tikrą signalą.
- **Nenuoseklus sunkumo klasifikavimas tarp komandų:** daro tarpkomandinį palyginimą beprasmį ir kviečia švelnų klasifikavimo nuokrypį.
- **Jokio pagrindinių priežasčių sekimo:** paverčia skaičių skaičiumi be diagnostinės vertės, palikdamas sisteminius modelius nematomus.
- **Kaltinimui linkusi pranešimo kultūra:** gadina duomenis per nepranešimą ir švelnų klasifikavimą, būtent paskatų poveikio rizika, nuo kurios įspėja 1.2 tema.
- **Niekada nesiejant ištrūkusių defektų su vidiniais kokybės signalais:** praleidžia galimybę patvirtinti ar paneigti 4 dalies prognostines metrikas pagal tikrus rezultatus.
- **Įtartinai greitas pagerėjimas be proceso pokyčio už jo:** aiškiausias ženklas, kad pasislinko klasifikavimo kriterijai, o ne tikra rizika.

## Brandos modelis

- **1 lygis, Pradinis:** Ištrūkę defektai sekami, jei apskritai, kaip neapdorotas skaičius be sunkumo svertinimo ar pagrindinių priežasčių analizės.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras sunkumo klasifikavimas, bet standartai skiriasi tarp komandų, o pagrindinių priežasčių sekimas nenuoseklus.
- **3 lygis, Standartizavimas:** Sunkumo klasifikavimas standartizuotas ir dokumentuotas visoje organizacijoje, o pagrindinių priežasčių kategorizavimas taikomas nuosekliai.
- **4 lygis, Valdymas:** Ištrūkę defektai sistemingai atsekami iki vidinių kokybės signalų jų prognostinei vertei patvirtinti, o klasifikavimas periodiškai audituojamas nuoseklumui.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius, išmatuojamus ištrūkusių defektų dažnio sumažėjimus, atsektus iki tikslinės, pagrindinėmis priežastimis informuotos kokybės investicijos, patvirtintos vidiniais kokybės signalais.

## Idėjos diskusijai

1. Ar mūsų didžiausias praėjusio ketvirčio ištrūkęs defektas būtų buvęs klasifikuotas taip pat kitos komandos?
2. Kokia yra mūsų dažniausia ištrūkusių defektų pagrindinė priežastis ir ar iš tikrųjų ją sprendžiame?
3. Ar ištrūkęs defektas kada nors atsekamas iki srities, kurią mūsų vidinės metrikos jau buvo pažymėjusios?
4. Ar mūsų komanda jaučiasi saugiai pranešdama ir sąžiningai klasifikuodama defektą, kurį pati sukėlė?
5. Ką sunkumu pasvertas mūsų dabartinio defektų skaičiaus vaizdas atskleistų, ko neapdorotas skaičius nerodo?

## Pagrindinės išvados

- Ištrūkusių defektų dažnis yra **galutinė rezultatų kortelė** vidinės kokybės praktikai; augantis dažnis, nepaisant stiprių 4 dalies metrikų, reiškia, kad tos metrikos nepagauna to, kas svarbu.
- **Svertykite pagal sunkumą**, naudodami nuoseklią, dokumentuotą, audituotą klasifikavimo skalę, niekada vien neapdorotą skaičių.
- Sekite **pagrindinę priežastį**, o ne tik skaičių ir sunkumą, kad paverstumėte metriką tikru diagnostiniu įrankiu.
- **Susiekite ištrūkusius defektus su vidiniais kokybės signalais** (sudėtingumu, padengimu, statine analize), kad patvirtintumėte, ar tie signalai iš tikrųjų prognostiniai.
- Saugokitės **kaltinimui linkusios kultūros**, kuri gadina pranešimą ir klasifikavimą per nepranešimą ir švelnų nuokrypį.

## Šaltiniai ir papildoma literatūra

- *Site Reliability Engineering*, redaktoriai Betsy Beyer, Chris Jones, Jennifer Petoff ir Niall Richard Murphy (be kaltinimo pomirtinės analizės praktika, taikoma defektų pagrindinių priežasčių analizei).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (ryšys tarp pristatymo praktikų ir kokybės rezultatų).
- *Code Complete*, autorius Steve McConnell (defektų klasifikavimo ir pagrindinių priežasčių analizės praktikos).
- *The Field Guide to Understanding Human Error*, autorius Sidney Dekker (sisteminis, be kaltinimo gedimų tyrimo įrėminimas).
