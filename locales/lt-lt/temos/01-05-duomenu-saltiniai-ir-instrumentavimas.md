# 1.5 Duomenų šaltiniai ir instrumentavimas

## Apžvalga ir motyvacija

Metrika patikima tik tiek, kiek patikimi jos pagrindu esantys duomenys, o dauguma metrikų programų išleidžia daug daugiau pastangų projektuodamos skydelius nei tikrindamos juos maitinantį konvejerį. Tai atvirkščiai. Gražiai suprojektuota diagrama, pastatyta ant nenuoseklaus, savo pačių pranešto ar tyliai sugedusio instrumentavimo, yra blogesnė nei jokia diagrama, nes atrodo autoritetinga būdama klaidinga. Ši tema skirta neišsiskiriančiam pagrindui, kurį prielaidoje turi visa likusi knyga: iš kur iš tikrųjų atsiranda inžinerijos duomenys, kada automatiniu instrumentavimu pasitikėti labiau nei savianalize ir duomenų kokybės nesėkmės, kurios tyliai paverčia metriką negaliojančia, kol niekas nepastebi.

Programinės įrangos inžinerijos duomenys ateina iš saujelės šaltinių tipų, kurių kiekvienas turi skirtingas patikimumo savybes. Versijų kontrolė ir [CI/CD](https://en.wikipedia.org/wiki/CI/CD) konvejeriai generuoja objektyvius, laiko žymomis pažymėtus, sunkiai suklastojamus įrašus apie tai, kas iš tikrųjų įvyko. Problemų sekimo ir projektų valdymo įrankiai generuoja įrašus, kurie priklauso nuo to, ar žmonės teisingai ir laiku atnaujina būseną, o tai jie dažnai daro nenuosekliai. Apklausos generuoja savo pačių praneštus duomenis, neįkainojamus dalykams, kurių joks sistema negali stebėti, pavyzdžiui, pasitenkinimui, bet pavaldžius prisiminimo šališkumui ir socialinio pageidaujamumo poveikiui. Stebimumo platformos generuoja sistemos lygio telemetriją, kuri yra objektyvi, bet apima tik tai, kas buvo instrumentuota. Žinojimas, į kurią kategoriją patenka tam tikros metrikos duomenys, pasako, kiek ja pasitikėti ir kokių nesėkmių formų saugotis.

Įmonių ir valdžios mastu duomenų kokybės problemos kaupiasi, nes atstumas tarp duomenų kilmės ir galutinio panaudojimo skydelyje auga per kelias sistemas, integracijas ir transformacijas. Laukas, reiškiantis vieną dalyką šaltinio sistemoje, gali reikšti kažką subtiliai kitokio, kol pasiekia ataskaitų sluoksnį, ir niekas toliau nepastebi, nes skaičius vis dar atrodo tikėtinas. Teisingas instrumentavimas yra mažiau įdomus nei teisingos sistemos, bet tai pagrindas, ant kurio stovi visa likusi šios knygos dalis.

## Pagrindiniai principai

- **Rinkitės instrumentavimą, o ne savianalizę, kur tik sistema gali tiesiogiai stebėti įvykį.** Diegimo laiko žyma iš konvejerio yra patikimesnė nei komandos pačios pranešamas diegimų skaičius.
- **Naudokite savianalizę tik tam, ko negalima stebėti tiesiogiai.** Pasitenkinimas, jaučiama trintis ir gerovė neturi įrašų sistemos pakaitalo; klauskite tiesiogiai ir gerai suprojektuokite apklausą (3.7 tema). Rezervuokite savianalizę būtent šiai kategorijai.
- **Kiekvienos metrikos duomenys turi šaltinio sistemą, rinkimo metodą ir žinomą nesėkmės formą.** Dokumentuokite visus tris, o ne tik apibrėžtį.
- **Duomenų kokybė silpsta tyliai.** Konvejeris, prieš metus veikęs teisingai, šiandien gali būti tyliai sugedęs, o skydelis ir toliau skųsdamasis pateiks klaidingą skaičių.
- **Instrumentuokite tiesos taške, o ne žemiau vertimo.** Kiekviena atkarpa tarp įvykio ir skydelio yra galimybė reikšmei nukrypti.

## Rekomendacijos

### Prieš pasitikėdami, susiekite kiekvieną metriką su tikra šaltinio sistema

Kiekvienai skydelio metrikai įvardykite konkrečią sistemą, generuojančią pagrindinį įvykį: CI/CD konvejerį diegimo įvykiams, versijų kontrolės serverį įsipareigojimų ir sujungimų įvykiams, incidentų sekimo sistemą gedimų įrašams, apklausų platformą savo pačių praneštam pasitenkinimui. Jei negalite įvardyti tikslios sistemos, iš tikrųjų nežinote, iš kur skaičius ateina, ir negalite įvertinti jo patikimumo. Šis susiejimas yra 1.4 temos valdymo chartijos būtina sąlyga, o ne atskiras pratimas.

### Instrumentuokite įvykį, o ne ataskaitą

Patikimiausi duomenys fiksuoja įvykį automatiškai tą akimirką, kai jis įvyksta: konvejeris užregistruoja diegimą jam pasibaigus, versijų kontrolės sistema užregistruoja sujungimą jam nusileidus. Duomenys, priklausantys nuo to, ar žmogus prisimins vėliau atnaujinti būsenos lauką, pažymėti bilietą „atlikta“, rankiniu būdu įrašyti diegimą skaičiuoklėje, praranda tikslumą, kuo toliau jie nuo tikrojo įvykio ir kuo labiau užimtas atsakingas asmuo. Kur tik egzistuoja automatinis įvykis, rinkitės jį, o ne žmogaus pranešamą to paties fakto tarpininką.

### Apklausas rezervuokite tam, ką gali pasakyti tik žmogus

Kai kurių dalykų iš tikrųjų negalima stebėti iš sistemos telemetrijos: ar inžinierius jaučia, kad jo darbas prasmingas, ar procesas atrodo varginantis, ar perdegimo rizika auga. Tam reikia klausti tiesiogiai, o gerai suprojektuota apklausa (3.7 tema aprėpia mechaniką) yra tinkama priemonė. Klaida yra naudoti savianalizę dalykams, kuriuos sistema galėtų stebėti tiesiogiai, prašant inžinierių įvertinti savo diegimų dažnį, o ne paimti jį iš konvejerio, o tai įneša nereikalingą triukšmą ir šališkumą į duomenis, kurie galėjo būti objektyvūs.

### Įtraukite duomenų kokybės patikras į patį konvejerį

Traktuokite metrikų konvejerius su tokiu pat griežtumu kaip gamybos kodą: pridėkite automatines patikras, kurios pažymi, kai šaltinis nustoja siųsti duomenis, kai lauko pasiskirstymas netikėtai pasislenka arba kai skaičius netikėtai nukrenta iki nulio. Skydelis, tyliai atvaizduojantis pasenusius ar sugadintus duomenis tarsi jie būtų dabartiniai, yra blogesnis nei skydelis, matomai rodantis „duomenys nepasiekiami“, nes pirmasis nematomai žlugdo pasitikėjimą, o antrasis bent jau sako tiesą apie savo apribojimus.

### Dokumentuokite rinkimo metodą šalia apibrėžties

Metrikos apibrėžtis („pristatymo laikas pakeitimams“) nėra išsami be jos rinkimo metodo (matuojama nuo pirmo įsipareigojimo laiko žymos versijų kontrolėje iki gamybos diegimo laiko žymos konvejeryje, neįskaitant skubių taisymų šakų). Dvi komandos su ta pačia apibrėžtimi, bet skirtingais rinkimo metodais vis tiek pateiks nepalyginamus skaičius. Užrašykite abu 1.4 temos metrikų chartijoje ir traktuokite bet kurio pakeitimą kaip pakeitimą, reikalaujantį tos pačios dokumentuotos peržiūros.

## Kompromisai: privalumai ir trūkumai

| Šaltinio tipas | Privalumai | Trūkumai |
| --- | --- | --- |
| Automatinis konvejerio instrumentavimas (CI/CD, versijų kontrolė) | Objektyvus, su laiko žymomis, sunkiai suklastojamas, maža nuolatinė pastanga | Reikalauja išankstinių inžinerinių investicijų kurti ir prižiūrėti |
| Problemų sekimo ir projektų valdymo duomenys | Plačiai prieinami, komandoms pažįstami | Priklauso nuo žmonių kruopštumo; dažnai nenuoseklūs tarp komandų |
| Apklausos ir savianalizė | Vienintelis šaltinis subjektyviai patirčiai (pasitenkinimui, gerovei) | Prisiminimo šališkumas, socialinio pageidaujamumo šališkumas, atsakymų nuovargis |
| Stebimumo ir telemetrijos platformos | Turtingas, realaus laiko, sistemos lygio signalas | Apima tik tai, kas aiškiai instrumentuota; gali būti brangu dideliu mastu |

Pagrindinė įtampa yra **objektyvumas prieš aprėptį**. Automatinis instrumentavimas yra patikimiausias šaltinis, bet visai negali stebėti subjektyvios patirties, o apklausos gali pasiekti būtent tai, ko automatizavimas negali, bet turi realią šališkumo riziką. Išspręskite įtampą naudodami automatinį instrumentavimą visur, kur įvykį galima stebėti tiesiogiai, ir rezervuodami savianalizę specialiai ir tik tam, kam iš tikrųjų reikia paklausti žmogaus, niekada ne kaip tingų pakaitalą duomenims, kuriuos galėjo pateikti sistema.

## Klausimai aptarti su komanda

1. **Ar dėl penkių svarbiausių mūsų metrikų galime įvardyti tikslią šaltinio sistemą ir rinkimo metodą kiekvienai, ar manome apibrėžtį nežinodami, iš kur iš tikrųjų atsiranda duomenys?** Tai stebėtinai dažna spraga: metrika perimama iš sistemos ar pardavėjo numatytojo skydelio, ir niekas dabartinėje komandoje iš tikrųjų nežino, kuri sistema generuoja pagrindinius duomenis ar kaip. Atsekite kiekvieną iki jos kilmės kaip grupės pratimą.

2. **Kurios mūsų metrikos remiasi savianalize dalykui, kurį sistema galėtų stebėti tiesiogiai, ir ko reikėtų, kad pakeistume tą savianalizę tikru instrumentavimu?** Savo pačių praneštas diegimų skaičius, praneštos dirbtos valandos ir savo pačių įvertintas ciklo laikas yra dažni pavyzdžiai, kaip naudojamas netinkamas duomenų šaltinis dalykui, kurį automatizavimas galėtų užfiksuoti patikimiau. Nustatykite juos ir pirmiausia pakeiskite didžiausių statymų.

3. **Kaip sužinotume, jei vienas mūsų duomenų konvejerių tyliai sugestų?** Dauguma organizacijų sugedusį metrikų konvejerį aptinka tik tada, kai kas nors pastebi, kad skaičius atrodo neįtikėtinas, o tai gali užtrukti mėnesius. Aptarkite, ar kuris nors jūsų konvejerių šiandien turi automatines būklės patikras, o jei ne, kuriems jų labiausiai reikia pirmiausia.

4. **Kur vertimas tarp sistemų pakeitė metrikos reikšmę niekam to sąmoningai nenusprendus?** Laukas, reiškiantis vieną dalyką šaltinio sistemoje, gali reikšti kažką subtiliai kitokio po integracijos ar migracijos, o gautas skaičius gali atrodyti tikėtinas būdamas klaidingas. Perženkite svarbiausios jūsų metrikos visą duomenų kelią ir ieškokite vertimo taškų.

5. **Ar dokumentuojame rinkimo metodus, o ne tik apibrėžtis, savo metrikų chartijoje?** Dvi komandos gali turėti tą patį metrikos pavadinimą ir apibrėžtį, o skaičiuoti ją iš skirtingų rinkimo metodų, gaudamos skaičius, kurie iš tikrųjų nėra palyginami. Audituokite savo chartijų pavyzdį būtent dėl šios spragos.

6. **Kaip atskiriame tikrą tendenciją nuo duomenų kokybės artefakto, kai skaičius netikėtai pasislenka?** Staigus metrikos pokytis dažnai yra pirmas požymis arba tikro pokyčio, arba sugedusio konvejerio, ir juos atskirti reikia pakankamai gerai žinoti duomenų šaltinį, kad būtų galima greitai tirti. Aptarkite savo komandos faktinį procesą paskutiniam nepaaiškintam metrikos pokyčiui, su kuriuo susidūrėte.

## Sektorių perspektyva

**Startuolis.** Su maža sistema dauguma jūsų metrikų gali ateiti tiesiai iš jūsų CI/CD teikėjo, versijų kontrolės serverio ir lengvo apklausų įrankio, nekuriant pasirinktinių konvejerių. Rizika yra praleisti net pagrindines būklės patikras, nes komanda juda greitai; penkių minučių automatinė patikra, kad duomenų šaltinis vis dar siunčia įvykius, yra pigus draudimas nuo tylaus skrydžio aklai.

**Maža įmonė.** Remkitės esamų įrankių įtaisyta ataskaitomis, o ne kurkite pasirinktinius duomenų konvejerius, kurių neturite pajėgumų prižiūrėti. Aiškiai pasakykite, kurie skaičiai ateina iš automatinių sistemų, o kurie yra įverčiai, kuriuos kas nors įveda į skaičiuoklę, nes jie turi labai skirtingą patikimumą, net jei patenka į tą patį puslapį.

**Didelė įmonė.** Duomenų kokybės problemos kaupiasi per integracijas, migracijas ir verslo vienetų ribas. Investuokite į centralizuotus, gerai stebimus duomenų konvejerius savo svarbiausioms metrikoms, kurkite automatines duomenų kokybės patikras kaip standartinę praktiką ir audituokite rinkimo metodus, o ne tik apibrėžtis, kai lyginate metrikas tarp verslo vienetų.

**Valdžios sektorius.** Duomenų kilmė gali turėti teisinį ir audito svorį: paskelbtam veiklos rodikliui gali tekti išlaikyti išorinį ne tik jo vertės, bet ir visos jo rinkimo grandinės auditą. Dokumentuokite duomenų kilmę aiškiai, saugokite istorinius rinkimo metodų įrašus net pasikeitus metodikai ir būkite pasirengę parodyti, kaip tiksliai skaičius buvo sukurtas, o ne tik ką jis rodo šiuo metu.

## Pavyzdžiai

**Didelė įmonė.** Finansinių paslaugų bendrovės inžinerijos vadovybė dvejus metus sekė „pristatymo laiką pakeitimams“, kol atrado, kad prieš aštuoniolika mėnesių duomenų konvejerio migracija tyliai pakeitė laiko žymos šaltinį iš pirmo įsipareigojimo į užklausos sukūrimą, sutrumpindama matomą pristatymo laiką vidutiniškai kelioms valandoms visose komandose, kai niekas nepastebėjo ir nepatvirtino pakeitimo. Sprendimas įdiegė duomenų kokybės patikrą, lyginančią kiekvienos metrikos pasiskirstymą savaitė po savaitės ir pažymint statistiškai neįprastus pokyčius žmogaus peržiūrai, per ateinančius metus pagavusią dar dvi tylias konvejerio problemas.

**Valdžios sektorius.** Transporto agentūros viešo paslaugų patikimumo skydelio duomenys rėmėsi automatinės jutiklių telemetrijos ir rankiniu būdu regioninių biurų įvestų incidentų ataskaitų mišiniu. Auditas nustatė, kad regionai su mažesniais darbuotojų pajėgumais sistemingai nepakankamai pranešdavo apie smulkius incidentus, ne dėl nesąžiningumo, o tiesiog todėl, kad rankinis įvedimas konkuravo dėl laiko su skubesniu darbu, o tai reiškė, kad paskelbtas patikimumo rodiklis buvo geresnis nei tikrovė būtent tuose regionuose, kurie mažiausiai gali sau leisti nepastebėtą nepakankamai finansuojamą priežiūrą. Agentūros sprendimas pakeitė rankinį incidentų įvedimą automatiniu jutiklių sukeliamu žurnalavimu, kur tik įmanoma, ir pridėjo dokumentuotą rankinio pranešimo aprėpties įvertį šalia paskelbto rodiklio.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už patikimą instrumentavimą yra pasitikėjimas: vadovybė, pasitikinti savo duomenimis, gali pagal juos veikti ryžtingai, o komanda, kurią nudegino tyliai sugedęs konvejeris, pradeda abejoti kiekvienu skaičiumi, o tai lėtina kiekvieną nuo metrikų priklausantį sprendimą. Tas pasitikėjimo praradimas yra brangus ir sunkiai taisomas, dažnai atstatomas daug ilgiau, nei būtų kainavusi pirminė instrumentavimo investicija.

Gero instrumentavimo bendra nuosavybės kaina apima išankstinį inžinerinį darbą kuriant patikimus konvejerius ir nuolatines duomenų kokybės stebėsenos išlaidas, kurioms abiem lengva investuoti per mažai, nes nė viena nesukuria savo matomos skydelio plytelės. Tas nepakankamas investavimas yra klaidinga ekonomija: kaina atrasti tyliai sugedusį konvejerį po mėnesių sprendimų, priimtų remiantis blogais duomenimis, yra daug didesnė nei kaina sukurti būklės patikras, kurios būtų jį pagavusios pirmą dieną.

## Antišablonai ir spąstai

- **Pasitikėjimas skaičiumi nežinant jo šaltinio sistemos:** metrika, perimta iš sistemos ar pardavėjo numatytojo, kai niekas neatseka, iš kur iš tikrųjų atsiranda duomenys.
- **Savianalizė to, ką sistema galėtų stebėti tiesiogiai:** įneša nereikalingą triukšmą ir šališkumą į duomenis, kurie galėjo būti objektyvūs.
- **Jokių automatinių duomenų kokybės patikrų metrikų konvejeryje:** tyliai sugedęs konvejeris gali mėnesius neaptiktas pateikti klaidingus skaičius.
- **Dokumentuoti tik apibrėžtį, o ne rinkimo metodą:** dvi komandos su tuo pačiu metrikos pavadinimu vis tiek gali skaičiuoti nepalyginamus skaičius.
- **Skydelis, rodantis „0“ ar pasenusius duomenis tarsi dabartinius, be jokios šaltinio gedimo indikacijos:** blogiau nei matomas pranešimas „duomenys nepasiekiami“.
- **Nepakankamai aprūpinti regionai ar komandos sistemingai nepakankamai praneša dėl rankinio įvedimo naštos:** duomenų kokybės spraga, koreliuojanti su būtent tomis sritimis, kurioms reikia daugiausia dėmesio.

## Brandos modelis

- **1 lygis, Pradinis:** Niekas negali patikimai atsekti metrikos iki jos šaltinio sistemos; konvejeriai neturi būklės patikrų, o gedimai lieka nepastebėti.
- **2 lygis, Plėtojimas:** Kai kurios metrikos turi dokumentuotus šaltinius, bet rinkimo metodai nenuoseklūs, o duomenų kokybės patikros geriausiu atveju atsitiktinės.
- **3 lygis, Standartizavimas:** Kiekviena valdoma metrika dokumentuoja savo šaltinio sistemą ir rinkimo metodą; automatiniai konvejeriai pirmenybė teikiama savianalizei, kur tik įvykį galima stebėti tiesiogiai.
- **4 lygis, Valdymas:** Automatinės duomenų kokybės patikros stebi kiekvieną svarbų konvejerį, pažymi anomalijas peržiūrai, o duomenų kilmė dokumentuota ir audituojama.
- **5 lygis, Orkestravimas:** Organizacija traktuoja duomenų kokybę kaip pirmos klasės inžinerijos discipliną su savo stebėsena ir reagavimu į incidentus ir gali pareikalavus parodyti visą bet kurios paskelbtos metrikos kilmę.

## Idėjos diskusijai

1. Ar galėtume atsekti savo tris svarbiausias metrikas iki jų tikslios šaltinio sistemos dabar, gyvai, šiame susitikime?
2. Kurios mūsų dabartinės metrikos remiasi savianalize dalykui, kurį sistema galėtų išmatuoti tiesiogiai?
3. Ar kuris nors mūsų metrikų konvejerių šiandien turi automatines būklės patikras?
4. Kada paskutinį kartą atradome tyliai sugedusį duomenų konvejerį ir kiek laiko jis buvo klaidingas?
5. Kur rankinis duomenų įvedimas sukuria spragą tarp pranešamos ir tikrosios tikrovės?

## Pagrindinės išvados

- Rinkitės **automatinį instrumentavimą**, o ne savianalizę, kur tik sistema gali tiesiogiai stebėti įvykį; savianalizę rezervuokite tikrai subjektyviai patirčiai.
- Kiekvienai metrikai reikia dokumentuotos **šaltinio sistemos ir rinkimo metodo**, o ne tik apibrėžties.
- Duomenų kokybė **silpsta tyliai**; kurkite automatines patikras į patį konvejerį, o ne atraskite gedimą atsitiktinai.
- Instrumentuokite **įvykyje**, o ne žemiau vertimo, kad sumažintumėte nukrypimą tarp to, kas įvyko, ir to, ką rodo skydelis.
- Tyliai sugedusio konvejerio kaina, mėnesiai sprendimų, priimtų remiantis blogais duomenimis, gerokai viršija būklės patikrų, kurios būtų jį pagavusios, kainą.

## Šaltiniai ir papildoma literatūra

- *Observability Engineering*, autoriai Charity Majors, Liz Fong-Jones ir George Miranda (instrumentavimo ir telemetrijos projektavimo principai).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (instrumentavimo požiūris, esantis DORA metrikų pagrindu).
- *Data Quality: The Accuracy Dimension*, autorius Jack E. Olson (duomenų kokybės sąvokos, taikomos metrikų konvejeriams).
- *How to Measure Anything*, autorius Douglas W. Hubbard (matavimo metodai dydžiams, kuriuos atrodo sunku stebėti tiesiogiai).
