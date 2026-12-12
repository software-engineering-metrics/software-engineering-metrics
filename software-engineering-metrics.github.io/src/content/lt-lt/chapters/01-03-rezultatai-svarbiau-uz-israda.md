# 1.3 Rezultatai svarbiau už išvestį: ką rinktis matuoti

## Apžvalga ir motyvacija

Kiekviena inžinerinė metrika patenka į vieną iš trijų kategorijų, ir jų painiojimas yra antra dažniausia šios knygos nesėkmių forma, po visiško [Goodharto dėsnio](https://en.wikipedia.org/wiki/Goodhart%27s_law) ignoravimo. **Įvesties metrika** matuoja sunaudotas pastangas: inžinierių valandas, išleistus dolerius, įsipareigotus istorijos taškus. **Išvesties metrika** matuoja, ką sistema pagamino: pristatytas funkcijas, sujungtus užklausų (angl. pull request) pakeitimus, uždarytus bilietus. **Rezultato metrika** matuoja pokytį, kuris iš tikrųjų svarbus: išlaikytas pajamas, išvengtus incidentų, vartotojui sutaupytą laiką. Komandos linksta prie įvesties ir išvesties, nes jas lengva skaičiuoti ir jos visiškai komandos kontroliuojamos. Vertė beveik visada glūdi rezultatuose, kurie atsiranda lėčiau, matuojami triukšmingiau ir sunkiau priskiriami kurios nors vienos komandos darbui.

Ši tema skirta sąmoningai atsispirti tam traukos jėgai. Skydelis, sudarytas vien iš įvesties ir išvesties, gali atrodyti įspūdingai užimtas, nesukurdamas jokios realios vertės: komanda gali pristatyti dešimtis funkcijų, kurių niekas nenaudoja, uždaryti šimtus bilietų, kurie vėl atsidaro po savaitės, arba atitikti visus istorijos taškų įvertinimus, kai tikrieji produkto rezultatai, išlaikymas, pasitenkinimas, pajamos, lieka nepakitę ar mažėja. Nė viena iš tų veiklų nepasirodo kaip problema vien išvesties skydelyje, nes tokie skydeliai nesukurti jos matyti.

Įmonių ir valdžios mastu šis skirtumas lemia, ar vadovybė gali atskirti produktyvią komandą nuo tiesiog aktyvios. Padalinys gali metų metais skelbti puikius išvesties skaičius, pristatytas funkcijas, uždarytus sprintus, kai tuo tarpu rezultatas, kuriuo iš tikrųjų rūpinasi finansuotojas ar įstatymų leidėjas, išlaikytos pajamos, sutrumpėjusios piliečių laukimo trukmės, tyliai nyksta po paviršiumi. „Pristatėme planą“ nėra tas pats teiginys kaip „planas pagerino reikalus“, ir tik rezultatais svertas metrikų rinkinys gali juos atskirti.

## Pagrindiniai principai

- **Įvestys ir išvestys yra tarpininkai; rezultatai yra pats dalykas.** Sverkite savo metrikų rinkinį link rezultatų, kur tik galite jų pasiekti.
- **Matavimo lengvumas nėra priežastis kažką matuoti.** Lengviausia suskaičiuoti paprastai yra įvestys ir išvestys, ne todėl, kad jos svarbiausios, o todėl, kad mechaniškai paprasta jas užfiksuoti.
- **Priskyrimas darosi sunkesnis judant link rezultatų.** Priimkite tą kompromisą sąmoningai, o ne trauktis prie išvesčių, nes rezultatus sunkiau priskirti.
- **Komanda gali kontroliuoti savo įvestis ir išvestis, bet tik veikti rezultatus.** Atitinkamai projektuokite atskaitomybę: laikykite komandas atsakingas už tai, ką jos iš tikrųjų gali kontroliuoti, o rezultatus sekite kaip bendrus, tarpkomandinius signalus.
- **Vienas šiaurės žvaigždės rezultatas su nedidele varomųjų jėgų aibe nugali išvesties plytelių sieną.** Aprėptis turi kilti iš struktūros, o ne iš grynos skydelio apimties.

## Rekomendacijos

### Klasifikuokite kiekvieną metriką, prieš ją priimdami

Kiekvienai kandidatei metrikai paklauskite, į kurią iš trijų kategorijų ji patenka. „Sujungtų užklausų per savaitę“ yra išvestis. „Procentas sujungtų užklausų, kurios per savaitę sukėlė gamybos incidentą“ yra arčiau rezultato, nes matuoja pasekmę, o ne apimtį. Šis klasifikavimas užtrunka trisdešimt sekundžių ir turėtų būti privalomas prieš pridedant metriką į bet kurį komandos ar organizacijos skydelį, nes tai greičiausias būdas pastebėti skydelį, tyliai pildomą lengvai skaičiuojamomis išvestimis ir tikintį, kad matuoja vertę.

### Sukurkite metrikų medį po vienu rezultatu

Nesekite plokščio sąrašo. Išdėstykite metrikas kaip **metrikų medį** (kartais vadinamą KPI medžiu): aukščiausio lygio rezultato metrika, išskaidyta į varomąsias jėgas, kurios priežastingai ar matematiškai ją maitina, iki operacinių išvesties ir įvesties matų, kuriuos individualios komandos iš tikrųjų valdo. Kai aukščiausias rezultatas pasikeičia, medis pasako, kurią žemesnio lygio varomąją jėgą tirti, paversdamas „skaičius sumažėjo“ į „būtent šis konvejerio žingsnis yra priežastis“. Įvardykite vieną **šiaurės žvaigždės metriką** viršuje, kur jūsų sritis tai palaiko: matą, geriausiai fiksuojantį pateiktą vertę, diegimų dažnį kartu su pakeitimų nesėkmių dažniu platformos komandai arba savaitinį pagrindinės funkcijos aktyvų naudojimą produkto komandai.

### Sverkite rezultatus peržiūrose, o ne tik skydelyje

Metrikų medis yra tiek geras, kiek jis naudojamas praktikoje. Sprintų peržiūrose, ketvirtinėse verslo peržiūrose ir vadovybės atnaujinimuose pradėkite nuo rezultato lygio skaičiaus ir naudokite žemiau esančias išvesties bei įvesties metrikas tik judėjimui paaiškinti, o ne jam pakeisti. Komanda, pranešanti „šį sprintą uždarėme 40 bilietų“ be jokio rezultato konteksto, nieko nepasakė apie tai, ar darbas buvo svarbus; komanda, pranešanti „pabėgę defektai sumažėjo 30 %, o štai testavimo investicija, kuri tai lėmė“, pasakė ką nors tikro.

### Susitaikykite su lėtesniu grįžtamuoju ryšiu rezultatų metrikoms ir suporuokite jas su greitesniais pirmaujančiais rodikliais

Rezultatų metrikos dažnai yra vėluojančios: jos patvirtina rezultatą praėjus pakankamai laiko, kad būtume tikri. Tas vėlavimas yra tikra kaina, nes atideda mokymąsi. Suporuokite kiekvieną rezultato metriką bent su vienu pirmaujančiu rodikliu, metrika, kuri juda anksčiau ir prognozuoja rezultatą, kad komanda galėtų vairuoti, kol lėtas, autoritetingas skaičius pagaliau pasirodo. Diegimų dažnis yra pirmaujantis rodiklis pristatymo rezultatams; didėjanti pabėgusių defektų tendencija yra pirmaujantis rodiklis artėjančiam patikimumo rezultatui. Naudokite pirmaujančius rodiklius veikti anksti, o vėluojančias rezultatų metrikas patvirtinti, kad buvote teisūs.

## Kompromisai: privalumai ir trūkumai

| Kategorija | Privalumai | Trūkumai |
| --- | --- | --- |
| Įvesties metrikos | Visiškai komandos kontroliuojamos, lengva skaičiuoti | Silpniausias ryšys su tikra verte; lengva apeiti didinant apimtį |
| Išvesties metrikos | Lengva skaičiuoti, aiški atsakomybė, greitas grįžtamasis ryšys | Apdovanoja veiklą, o ne poveikį; gali augti, kai vertė krinta |
| Rezultatų metrikos | Tiesiogiai atspindi tai, kas svarbu; sunku pigiai apeiti | Lėtos, triukšmingos ir sunkiai priskiriamos vienai komandai |
| Metrikų medžio struktūra | Sieja kasdienį darbą su strategine verte; padeda diagnozei | Reikalauja realaus analitinio darbo teisingai sukurti ir prižiūrėti |

Pagrindinė įtampa yra **kontroliuojamumas prieš vertę**. Įvestys ir išvestys yra visiškai komandos kontroliuojamos, todėl jos vilioja laikyti komandas už jas atsakingas; rezultatai neša vertę, bet tik iš dalies priklauso nuo bet kurios vienos komandos įtakos, nes gera funkcija vis tiek gali nepasisekti dėl priežasčių, visiškai už inžinerijos ribų. Išspręskite tai laikydami komandas atsakingas už įvestis ir išvestis, kurias jos visiškai kontroliuoja, o rezultatus sekdami kaip bendrus signalus, kuriems visa organizacija vadovauja kartu, sujungtus per aiškų metrikų medį, o ne paliktus kaip nepaaiškintą spragą tarp „atlikome darbą“ ir „ar tai padėjo“.

## Klausimai aptarti su komanda

1. **Ar kiekviena mūsų dabartinio skydelio metrika yra įvestis, išvestis ar rezultatas, ir ar balansas tarp trijų pasakoja sąžiningą istoriją?** Daugelis skydelių, sąžiningai audituojami, pasirodo esą beveik vien įvestys ir išvestys, nes tai įrankiai praneša pagal numatytuosius nustatymus. Suklasifikuokite kiekvieną plytelę ir suskaičiuokite pasidalijimą; skydelis be jokių rezultatų plytelių matuoja veiklą ir pateikia ją kaip rezultatyvumą.

2. **Kokia yra mūsų vienintelė šiaurės žvaigždės rezultato metrika ir ar galime ją nutiesti per metrikų medį iki kažko, ką iš tikrųjų valdo kiekviena komanda?** Be šios jungiamosios struktūros judantis aukščiausio lygio skaičius nepaaiškina, kur žiūrėti, o komandos nemato, kaip jų kasdienės išvesties metrikos susijusios su bet kuo, kas svarbu. Atneškite dabartinę aukščiausio lygio metriką, jei turite, ir pabandykite sukurti medį gyvai.

3. **Kur laikome komandą atsakingą už rezultatą, kurį ji gali tik veikti, o ne kontroliuoti?** Tai dažnas nusivylimo ir tylaus manipuliavimo šaltinis, nes komanda, baudžiama už rezultatą, kurį formuoja nuo jos nepriklausantys veiksniai, turi visas paskatas saugoti save, o ne gerinti tikrąją sistemą. Nustatykite šiuos neatitikimus ir arba koreguokite atskaitomybę, arba pridėkite trūkstamas svirtis.

4. **Koks pirmaujantis rodiklis mums yra kiekvienai iš mūsų vėluojančių rezultatų metrikų ir kiek iš anksto jis jas prognozuoja?** Grynai vėluojantis metrikų rinkinys reiškia, kad sužinote suklydę tik tada, kai jau per vėlu pigiai keisti kursą. Atneškite savo rezultatų metrikas ir patikrinkite, ar kiekvienai egzistuoja tikras pirmaujantis rodiklis, ar tarp ataskaitinių laikotarpių skrendate aklai.

5. **Kiek to, ką švenčiame peržiūrose ir retrospektyvose, yra išvestis („pristatėme X“), o kiek rezultatas („X pakeitė Y į gerąją pusę“)?** Kalba, kuria komandos švenčia darbą, formuoja tai, ką jos optimizuoja laikui bėgant, dažnai labiau nei skydelis. Vieno sprinto metu paklausykite savo peržiūrų susitikimų ir sąžiningai suskaičiuokite pasidalijimą.

6. **Jei mūsų pagrindinės išvesties metrikos per naktį padvigubėtų, ar mūsų rezultatų metrikos neišvengiamai pagerėtų, ar galėtų pablogėti?** Šis minties eksperimentas atskleidžia išvesties metrikas, kurios atsiribojo nuo savo tarnaujamų rezultatų ar net aktyviai joms priešinasi, pavyzdžiui, funkcijų apimtis, kuri didina priežiūros naštą greičiau nei didina pasirinkimą.

## Sektorių perspektyva

**Startuolis.** Pasirinkite vieną rezultatą, paprastai tarpininką, ar klientai tebegauna vertę, pavyzdžiui, savaitinį išlaikymą ar aktyvavimą, ir traktuokite jį kaip savo šiaurės žvaigždę nuo pirmos dienos. Atsispirkite trauka į tuščiagarbes išvesties metrikas, pavyzdžiui, kaupiamąjį funkcijų skaičių, kurias vilioja pranešti investuotojams, bet kurios nepasako, ar produktas iš tikrųjų kam nors veikia.

**Maža įmonė.** Jūsų esami įrankiai, pardavimo vietos, palaikymo tarnyba, analitika, paprastai jau praneša rezultatui artimą skaičių, pakartotinių pirkimų dažnį, bilietų pakartotinio atidarymo dažnį. Naudokite juos, o ne kurkite pasirinktinį rezultatų instrumentavimą, kurio neturite pajėgumų prižiūrėti, ir atsispirkite pagundai grįžti prie neapdorotų veiklos skaičių vien todėl, kad tai numatytasis vaizdas.

**Didelė įmonė.** Dominuojanti nesėkmės forma yra komandų portfelis, kuriame kiekviena optimizuoja vietines išvesties metrikas, nesidedančias į jokį darnų organizacijos rezultatą. Sukurkite metrikų medį sąmoningai, standartizuokite rezultatų apibrėžtis visuose verslo vienetuose ir reikalaukite, kad kiekviena didelė iniciatyva prieš finansavimą nurodytų savo rezultato hipotezę, o ne tik išvesties planą.

**Valdžios sektorius.** Priežiūros institucijos ir visuomenė vis geriau skiria „įvykdė darbų užduotį“ nuo „pagerino rezultatą“, ir vien išvesties ataskaita kviečia būtent tokią kontrolę. Apibrėžkite sėkmę kaip piliečiui matomą rezultatą (laukimo trukmė, klaidų dažnis, pasitenkinimas), kur tik teisiškai ir praktiškai įmanoma, ir būkite aiškūs, kai prieinama tik išvesties metrika, ir kodėl.

## Pavyzdžiai

**Didelė įmonė.** Logistikos bendrovės inžinerijos padalinys dvejus metus pranešė apie nuosekliai augantį „per ketvirtį pristatytų funkcijų“ skaičių, kai tuo tarpu pagrindinis bendrovės klientų pasitenkinimo balas tyliai nusistovėjo. Naujas inžinerijos viceprezidentas sukūrė metrikų medį, įsišaknijusį pristatymo laiku dažnyje, tikrajame verslo rezultate, išskaidytą per mazgo prastovos laiką ir paskutinės mylios sėkmę iki komandų lygio inžinerinių išvesčių. Per vieną ataskaitinį ciklą paaiškėjo, kad kelios didelės išvesties komandos pristato funkcijas srityse, neturinčiose išmatuojamo poveikio šiaurės žvaigždės metrikai, ir investicijos persikėlė link varomųjų jėgų, kurios, kaip parodė medis, iš tikrųjų svarbios.

**Valdžios sektorius.** Nacionalinės sveikatos tarnybos skaitmeninė komanda daugiametei pacientų įrašų modernizavimo programai pranešdavo „pagal darbų užduotį pristatytus modulius“. Priežiūros komitetas uždavė kitokį klausimą: ar gydytojai praleidžia mažiau laiko administraciniam duomenų įvedimui. Komanda atgaline data pridėjo rezultato metriką, medianines administracinio laiko minutes vienam paciento vizitui, ir nustatė, kad ankstyvieji moduliai iš tikrųjų padidino šį laiką dėl darbo eigos trinties, nors buvo pasiekti visi pristatymo etapai. Vėlesni moduliai buvo perprojektuoti tiesiogiai pagal rezultato metriką, o programos viešas atsiskaitymas persikėlė nuo pristatymo kontrolinio sąrašo prie rezultatų palyginimo prieš ir po.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už rezultatų svėrimą yra išvengtos atliekos: organizacija, galinti beveik realiu laiku matyti, kad išvesties srautas nejudina jokio rezultato, gali nukreipti tą investiciją iš naujo, kol nesuvartotas visas biudžeto ciklas sunkiuoju būdu tai išsiaiškinant. Dominuojanti paslėpta kaina didelėse inžinerijos organizacijose yra ne nepakankamas investavimas, o gerai atliktas darbas, kuris niekada neturėjo būti finansuojamas, nes buvo atsietas nuo bet kokio tikro rezultato, o vien išvesties skydelis to atsiejimo negali matyti visai.

Rezultatų matavimo bendra nuosavybės kaina yra didesnė nei išvesties matavimo, nes rezultatus iš tikrųjų sunkiau apibrėžti, priskirti ir instrumentuoti, o realaus metrikų medžio kūrimas reikalauja sąmoningų analitinių pastangų, o ne priimti tai, ką įrankis eksportuoja pagal numatytuosius nustatymus. Verta sumokėti tą kainą bet kuriai ne visai mažai iniciatyvai, nes alternatyva, po fakto atrasti, kad metai užtikrintai pranešamos išvesties nesukūrė jokios tikros vertės, kainuoja gerokai daugiau nei išankstinė analizė.

## Antišablonai ir spąstai

- **Skydelis, kuris yra vien išvesties plytelės:** matuoja veiklą ir pateikia ją kaip rezultatyvumą.
- **Komandos visiško laikymo atsakinga už rezultatą, kurio ji nekontroliuoja:** skatina nusivylimą ir kviečia manipuliuoti, kad apsisaugotų nuo nesąžiningos kaltės.
- **Jokio pirmaujančio rodiklio vėluojančiam rezultatui:** komanda sužino suklydusi tik tada, kai pataisyti jau per brangu.
- **Išvesties kalbos šventimas peržiūrose, tvirtinant vertinančius rezultatus:** deklaruojamas prioritetas ir realiai patiriama paskata išsiskiria, ir realiai patiriama paskata laimi.
- **Plokščias metrikų sąrašas be medžio struktūros:** judantis aukščiausio lygio skaičius nepaaiškina, kur žiūrėti.
- **Rezultatų matavimo traktavimas kaip per sunkaus bandyti:** organizaciją visam laikui grąžina prie lengvai skaičiuojamų įvesčių ir išvesčių.

## Brandos modelis

- **1 lygis, Pradinis:** Metrikos beveik vien įvestys ir išvestys; niekas negali įvardyti organizacijos rezultatų metrikų ar nubrėžti linijos iki jų.
- **2 lygis, Plėtojimas:** Kai kurios komandos neformaliai nustatė rezultatų metrikas, tačiau nėra bendro metrikų medžio ir nuoseklių pirmaujančių rodiklių.
- **3 lygis, Standartizavimas:** Dokumentuotas metrikų medis sujungia bendrą šiaurės žvaigždės rezultatą su komandų valdomomis išvestimis, nuosekliai taikomas visoje organizacijoje.
- **4 lygis, Valdymas:** Pirmaujantys ir vėluojantys rodikliai sekami ir peržiūrimi kartu; komandos laikomos atsakingomis tik už tai, ką kontroliuoja, o rezultatų matavimas aktyviai finansuojamas.
- **5 lygis, Orkestravimas:** Rezultatų matavimas tiesiogiai integruotas į finansavimo ir prioritetų sprendimus; organizacija reguliariai nukreipia investicijas nuo didelės išvesties, mažo rezultato darbo, kol nepraėjo visas biudžeto ciklas.

## Idėjos diskusijai

1. Įvardykite vienintelę svarbiausią mūsų organizacijos rezultatų metriką. Ar visi gali dėl jos sutarti?
2. Kokia yra didžiausia mūsų dabartinė investicija į išvestį, kurios dar negalime susieti su jokiu rezultatu?
3. Kur mūsų atskaitomybės struktūra baudžia komandą už rezultatą, kurio ji negali kontroliuoti?
4. Kaip atrodytų mūsų skydelis, jei ištrintume kiekvieną gryną išvesties plytelę?
5. Kiek laiko mums šiuo metu užtrunka sužinoti, ar pristatyta funkcija iš tikrųjų padėjo?

## Pagrindinės išvados

- Klasifikuokite kiekvieną metriką kaip **įvestį, išvestį ar rezultatą** ir sąmoningai sverkite savo rinkinį link rezultatų.
- Sukurkite **metrikų medį** po viena **šiaurės žvaigždės metrika**, kad judantis aukščiausio lygio skaičius nurodytų priežastį.
- Laikykite komandas atsakingas už tai, ką jos **kontroliuoja** (įvestis, išvestis); rezultatus sekite kaip bendrus signalus, kuriuos visa organizacija veikia kartu.
- Suporuokite kiekvieną vėluojančią **rezultato metriką** su greitesniu **pirmaujančiu rodikliu**, kad galėtumėte vairuoti, kol lėtas skaičius nepatvirtina, kad klydote.
- Vien išvesties skydelis matuoja veiklą ir vadina tai rezultatyvumu; traktuokite tai kaip įspėjamąjį ženklą, o ne paguodą.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (rezultatais grįstas pristatymo matavimas).
- *Lean Analytics*, autoriai Alistair Croll ir Benjamin Yoskovitz (One Metric That Matters ir įvesties, išvesties bei rezultato skirtumas startuolio kontekste).
- *Measure What Matters*, autorius John Doerr (į rezultatus orientuotas tikslų nustatymas ir OKR sistemos akcentas rezultatams, o ne veiklai).
- *The Lean Startup*, autorius Eric Ries (veiksmingos prieš tuščiagarbes metrikas ir rezultatų patvirtinimas).
- *Key Performance Indicators*, autorius David Parmenter (KPI ar metrikų medžio struktūros kūrimas po šiaurės žvaigždės matu).
