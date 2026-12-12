# 7.2 Dirbtinio intelekto padedamo programinės įrangos kūrimo matavimas

## Apžvalga ir motyvacija

7.1 tema nustatė, kodėl kelios esamos metrikos nebepatikimai matuoja tai, ką matuodavo dirbtinio intelekto padedamame kūrime. Ši tema yra apie tai, ką matuoti vietoj to: kaip žinoti, su tikrais įrodymais, o ne įspūdžiu ar tiekėjo rinkodara, ar dirbtinio intelekto kodavimo pagalba iš tikrųjų padeda jūsų organizacijai ir kiek. Tai tikrai svarbus klausimas su realiomis biudžeto pasekmėmis, dirbtinio intelekto įrankių licencijos yra reali, nuolatinė kaina, 5.4 temos vieneto ekonomikos disciplina taikoma tiesiogiai, o organizacija, negalinti atsakyti į jį su įrodymais, arba permoka už įrankį, kuris nepadeda, arba nepakankamai investuoja į tokį, kuris tikrai padeda.

Šios temos požiūris tiesiogiai remiasi 1.3 temos principu „rezultatai svarbiau už išvadą“, dabar pritaikytu būtent dirbtinio intelekto įrankių vertinimui. Naivus, dažniausias požiūris matuoja dirbtinio intelekto padedamą kūrimą pagal išvesties apimtį, sugeneruotų kodo eilučių skaičių, priimtus pasiūlymus, kūrėjų pačių pranešamą sutaupytą laiką vienai užduočiai, būtent metrikas, kurias 7.1 tema perspėjo kaip labiausiai pažeidžiamas šio poslinkio. Griežtesnis požiūris, kurį rekomenduoja ši tema, matuoja rezultatus: ar dirbtinio intelekto pagalba tikrai sumažino ciklo laiką nepablogindama kokybės, ar sumažino laiką, praleidžiamą tikrai mažos vertės, pasikartojančiam darbui, atlaisvindama pajėgumą didesnės vertės darbui, ir ar ji išmatuojamai paveikė verslo ir produkto rezultatus iš 5 dalies.

Didelėms komandoms šio matavimo teisingas atlikimas lemia, ar dirbtinio intelekto įrankių investicijų sprendimai priimami pagal įrodymus, ar pagal tiekėjų teiginius ir organizacinį pagreitį. Įmonių organizacijoms, deryboms dėl didelio masto dirbtinio intelekto įrankių sutarčių, reikia tikrų vertės įrodymų išlaidoms pateisinti ir konkuruojantiems įrankiams sąžiningai palyginti; valdžios organizacijoms, dažnai esančioms ypatingo dėmesio objektu dėl technologijų išlaidų, reikia griežtos, ginamos vertinimo metodikos prieš skiriant viešąsias lėšas dirbtinio intelekto įrankių diegimui dideliu mastu.

## Pagrindiniai principai

- **Matuokite dirbtinio intelekto pagalbą pagal rezultatą, o ne išvesties apimtį ar tiekėjo pranešamą naudojimo statistiką.** 1.3 temos disciplina čia taikoma visa jėga.
- **Kur įmanoma, naudokite tikrą [palyginimo grupę](https://en.wikipedia.org/wiki/Treatment_and_control_groups)**, o ne tik palyginimą „prieš ir po“, kurį gali painioti kylantis visos pramonės bazinis lygis.
- **Pačių pranešamas sutaupytas laikas vienas yra silpnas signalas.** Suporuokite jį su objektyviais ciklo laiko ir kokybės duomenimis.
- **Matuokite visą kainą, įskaitant peržiūros ir taisymo laiką**, o ne tik generavimo greitį.
- **Skirtingos užduotys ir skirtingi inžinieriai gali matyti labai skirtingą dirbtinio intelekto pagalbos vertę.** Venkite vieno, sumaišyto visos organizacijos skaičiaus, slepiančio šį skirtumą.

## Rekomendacijos

### Sukurkite tikrą palyginimą, o ne tik momentinį „prieš ir po“ vaizdą

Kur įmanoma, palyginkite rezultatus tarp grupės, naudojančios dirbtinio intelekto pagalbą, ir palyginamos grupės, jos nenaudojančios, per tą patį laikotarpį, o ne tik lyginkite savo organizacijos „prieš ir po“ skaičius, kurie negali atskirti dirbtinio intelekto pagalbos poveikio nuo bet kokio kito vienu metu vykstančio pokyčio (1.6 temos painiavos kintamojo atsargumas taikomas tiesiogiai). Kur tikra palyginimo grupė nepraktiška, bent palyginkite su ilgesniu istoriniu baziniu lygiu (kontrolės diagrama, pagal 1.6 temą), o ne vienu „prieš ir po“ momentiniu vaizdu, pažeidžiamu regresijos į vidurkį ar nesusijusių vienu metu vykstančių pokyčių.

### Matuokite ciklo laiką ir kokybę kartu, niekada ne vien dirbtinio intelekto greičio teiginį

Taikykite 2.6 ir 2.10 temų discipliną tiesiogiai: sekite, ar dirbtinio intelekto padedamas darbas greičiau juda per ciklo laiko etapus, ir kartu, ar to darbo pakeitimų nesėkmių dažnis ar ištrūkusių defektų dažnis (5.1 tema) juda bloga kryptimi. Tikras produktyvumo laimėjimas rodo greitesnį ciklo laiką su stabilia ar pagerėjusia kokybe; klaidingas laimėjimas rodo greitesnį ciklo laiką su blogėjančia kokybe, būtent mainus, nuo kurių 7.1 tema perspėjo, čia atrastus per tą pačią suporuotų metrikų discipliną, kurią ši knyga taiko visur.

### Įtraukite peržiūros ir taisymo laiką į pilną kainos apskaitą

Dirbtinio intelekto sugeneruotas kodas, kurį greičiau sukurti, bet lėčiau peržiūrėti, ar kuriam reikia daugiau taisymo ir pakartotinio darbo po pradinio generavimo, gali nerodyti grynojo ciklo laiko pagerėjimo, kai išmatuojama visa grandinė, net jei pradinis kodo generavimo žingsnis atrodė dramatiškai greitesnis atskiram inžinieriui. Matuokite visą ciklo laiko grandinę (2.6 tema), o ne tik kodavimo etapą, kad užfiksuotumėte tai sąžiningai, o ne priskirtumėte dirbtinio intelekto pagalbai nuopelnus pagal jaučiamą, bet nepilną greičio jausmą.

### Traktuokite pačių pranešamą sutaupytą laiką kaip pradinę hipotezę, o ne išvadą

Kūrėjo savo pranešimas „tai sutaupė man valandą“ naudingas kaip pradinis signalas ir kokybinis kontekstas (5.3 temos kombinuotas kiekybinis ir kokybinis požiūris čia taip pat taikomas), bet jam taikomi tie patys prisiminimo ir pageidaujamumo šališkumai, nuo kurių 1.5 tema įspėja bet kuriems savo pranešamiems duomenims, ir jis nieko nesako apie tolesnę peržiūros ar taisymo kainą. Naudokite savo pranešimą hipotezėms generuoti, kur dirbtinio intelekto pagalba labiausiai padeda, tada patvirtinkite tas hipotezes objektyviais ciklo laiko ir kokybės duomenimis prieš darydami tvirtą išvadą.

### Segmentuokite matavimą pagal užduoties tipą ir venkite vieno sumaišyto skaičiaus

Dirbtinio intelekto kodavimo pagalba tikriausiai teikia labai skirtingą vertę šabloniniam, gerai suprantamam darbui nei tikrai naujoms, sudėtingoms problemų sprendimo užduotims. Matuokite ir pranešinėkite pagal užduočių kategoriją, o ne vieną, sumaišytą visos organizacijos vidurkį, kuris gali slėpti faktą, kad pagalba teikia stiprią vertę vienoje kategorijoje, o kitoje teikia mažai ar net neigiamą vertę, informaciją, kurią sumaišytas skaičius visiškai užtemdytų.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Tik pačių pranešamas sutaupytas laikas | Greita, lengva surinkti | Silpnas signalas; pažeidžiamas šališkumo; ignoruoja tolesnę peržiūros kainą |
| Tik palyginimas „prieš ir po“ | Paprasta nustatyti | Painiojamas bet kokio kito vienu metu vykstančio pokyčio ar visos pramonės tendencijos |
| Tikra palyginimo grupė | Stipriausi, labiausiai ginami įrodymai | Sunkiau organizuoti; gali būti neįmanoma viso diegimo išleidimui |
| Pagal užduotis segmentuotas rezultatų matavimas | Atskleidžia, kur vertė tikrai koncentruojasi | Reikalauja detalesnio sekimo ir kategorizavimo pastangų |

Pagrindinė įtampa yra **matavimo griežtumas prieš praktinį įmanomumą**. Tikra, kontroliuojama palyginimo grupė yra stipriausias įrodymas, bet dažnai nepraktiška, kai įrankis jau išleistas visoje organizacijoje be sulaikytos kontrolinės grupės; pačių pranešami įspūdžiai greiti ir lengvi, bet patys silpni. Išspręskite įtampą naudodami stipriausią palyginimo dizainą, kurį leidžia jūsų faktinis išleidimas, tikrą kontrolinę grupę ankstyvoje bandomojoje fazėje, jei įmanoma, istorinio bazinio lygio kontrolės diagramą, jei ne, ir traktuodami pačių pranešimą kaip hipotezių generavimo įrankį, o ne galutinį žodį, nepaisant to, kokį palyginimo dizainą galiausiai naudosite.

## Klausimai aptarti su komanda

1. **Ar turėjome, ar vis dar galėtume sukonstruoti tikrą palyginimo grupę savo dirbtinio intelekto įrankių priėmimui vertinti, ar remiamės vien palyginimu „prieš ir po“?** Jei tikra palyginimo grupė niekada nebuvo sukurta, aptarkite, ar istorinio bazinio lygio kontrolės diagrama vis dar galėtų suteikti pagrįstai griežtą alternatyvą.

2. **Ar išmatavome ciklo laiką ir kokybę kartu dirbtinio intelekto padedamam darbui, ar turime tik greičio teiginį be atitinkamos kokybės patikros?** Ištraukite bet kokius egzistuojančius duomenis ir patikrinkite šią konkrečią porą; jei jos nėra, ta spraga yra šios temos aukščiausio prioriteto taisymas.

3. **Ar mūsų ciklo laiko matavimas dirbtinio intelekto padedamam darbui apima peržiūros ir taisymo laiką, ar tik pradinį generavimo žingsnį?** Greičio teiginys, pagrįstas vien generavimo laiku, ignoruojant tolesnę peržiūros kainą, rizikuoja nepilnos apskaitos spąstais, nuo kurių ši tema perspėja tiesiogiai.

4. **Kokius pačių pranešamus sutaupyto laiko teiginius surinkome ir ar patvirtinome kurį nors iš jų objektyviais duomenimis?** Pasirinkite konkretų, dažnai kartojamą teiginį ir patikrinkite, ar objektyvūs duomenys iš tikrųjų jį palaiko.

5. **Ar mūsų dabartinis matavimas sumaišo visus užduočių tipus į vieną skaičių, ar žinome, kurios konkrečios darbo kategorijos mato stipriausią dirbtinio intelekto pagalbos vertę?** Jei sumaišyta, aptarkite, ką pagal užduotis segmentuotas skirstymas galėtų atskleisti, ko dabartinis skaičius neparodo.

6. **Jei šiandien turėtume apginti savo dirbtinio intelekto įrankių investiciją skeptiškam finansiniam suinteresuotajam asmeniui, naudodami įrodymus, o ne įspūdį, ką iš tikrųjų galėtume jam parodyti?** Šis konkretus testas atskleidžia spragą tarp to, ką jūsų organizacija šiuo metu tiki apie dirbtinio intelekto pagalbos vertę, ir to, ką ji iš tikrųjų gali įrodyti įrodymais.

## Sektorių perspektyva

**Startuolis.** Formalus palyginimo grupės tyrimas paprastai nepraktiškas mažu mastu, bet net paprastas, sąžiningas žvilgsnis į ciklo laiką ir defektų dažnį, o ne pasikliovimas vien tuo, kiek greičiau darbas atrodo, suteikia prasmingai patikimesnį signalą nei vien įspūdis.

**Maža įmonė.** Sutelkite matavimo pastangas pirmiausia į savo didžiausios vertės, labiausiai pasikartojančią užduočių kategoriją, kur dirbtinio intelekto pagalbos vertė greičiausiai bus aiški ir išmatuojama, o ne bandykite išsamų vertinimą visų rūšių darbui, kurį atlieka jūsų maža komanda.

**Didelė įmonė.** Tikra, kontroliuojama palyginimo grupė ankstyvoje bandomojoje fazėje, prieš pilną visos organizacijos išleidimą, čia dažnai pasiekiama ir verta sąmoningų pastangų ją organizuoti, nes ji sukuria gerokai ginamesnius įrodymus didelio masto įrankių investicijos sprendimui, kuris paprastai seka sėkmingą bandomąjį projektą.

**Valdžios sektorius.** Viešųjų technologijų išlaidų sprendimai, įskaitant dirbtinio intelekto įrankių pirkimą, dažnai sulaukia ypatingo dėmesio ir gali reikalauti formalaus sąnaudų ir naudos pagrindimo (5.5 tema). Įtraukite šios temos rekomenduojamą matavimo discipliną į bet kurią bandomąją fazę nuo pat pradžių, nes griežta, dokumentuota vertinimo metodika gerokai sustiprina galutinį finansavimo ar pirkimo atvejį.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovė išleido dirbtinio intelekto kodavimo asistentą pusei savo inžinerijos komandų kaip sąmoningą bandomąjį projektą, o kitą pusę paliko kaip palyginimo grupę vieną ketvirtį prieš pilną išleidimą. Bandomoji grupė parodė tikrą, statistiškai prasmingą ciklo laiko pagerėjimą gerai apibrėžtoms, šablonams imlioms užduotims, bet neparodė jokio išmatuojamo pagerėjimo, ir šiek tiek padidėjusį peržiūros iteracijų skaičių (2.9 tema), sudėtingam, naujam architektūros darbui. Šis pagal užduotis segmentuotas radinys, matomas tik dėl tikro palyginimo dizaino ir užduočių kategorijų skirstymo, paskatino bendrovę dirbtinio intelekto pagalbos išleidimo pranešimus ir mokymus nukreipti būtent į užduočių kategorijas, kur ji įrodomai padėjo, o ne pateikti ją kaip vienodą produktyvumo postūmį visam darbui.

**Valdžios sektorius.** Federalinė agentūra, bandomuoju būdu išbandžiusi dirbtinio intelekto kodavimo pagalbą dalyje savo modernizavimo programos komandų, iš pradžių rėmėsi pačių pranešamų sutaupyto laiko apklausomis, kurios parodė entuziastingus, vienodai teigiamus atsakymus. Tolesnė objektyvi analizė, lyginanti ciklo laiką ir ištrūkusių defektų dažnį tarp bandomųjų komandų ir palyginamos nebandomosios kohortos, dirbančios su panašiais sistemos komponentais, nustatė, kad objektyvus ciklo laiko pagerėjimas buvo tikras, bet pastebimai mažesnis, nei rodė pačių pranešami įverčiai, ir nustatė kuklų, bet realų peržiūros laiko padidėjimą, kuris kompensavo dalį generavimo greičio laimėjimo, radinį, kurį vien pačių pranešimo duomenys visiškai praleido. Šis tikslesnis, įrodymais pagrįstas vaizdas tiesiogiai informavo kuklesnį ir ginamesnį verslo atvejį įrankio tęstiniam, išplėstam pirkimui.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už griežtą dirbtinio intelekto padedamo kūrimo matavimą yra užtikrinti, įrodymais pagrįsti investicijų sprendimai: organizacija, tiksliai žinanti, kur dirbtinio intelekto pagalba tikrai padeda, gali investuoti į jos plėtimą ten ir išvengti permokėjimo už licencijas užduočių kategorijose, kur ji teikia mažai vertės, būtent užduočių segmentavimo įžvalga, kurią demonstruoja aukščiau pateiktas programinės įrangos bendrovės pavyzdys. Tai tiesiogiai jungiasi su 5.4 temos vieneto ekonomika ir 5.5 temos ROI disciplina, nes dirbtinio intelekto įrankių kaina, dažnai licencijuojama už vietą, reikalauja to paties griežto sąnaudų ir naudos traktavimo, kurį ši knyga taiko bet kuriai kitai didelei inžinerijos investicijai.

Bendra nuosavybės kaina yra analitinės pastangos sukurti tikrus palyginimus, išmatuoti visą ciklo laiką įskaitant peržiūrą ir taisymą ir segmentuoti pagal užduoties tipą, o tai daugiau darbo nei tiekėjo pranešamos naudojimo statistikos ar pačių pranešamų įspūdžių priėmimas už gryną pinigą. Tos pastangos tiesiogiai pateisinamos dirbtinio intelekto įrankių licencijų kainos mastu didelėje organizacijoje ir rizika brangiai, visos organizacijos apimančiai pareigai, pagrįstai įspūdžiu, o ne duomenimis.

## Antišablonai ir spąstai

- **Dirbtinio intelekto pagalbos matavimas vien pagal išvesties apimtį ar tiekėjo naudojimo statistiką:** tiesiogiai kartoja 7.1 temos pagrindinį įspėjimą.
- **Pasikliovimas vien pačių pranešamu sutaupytu laiku:** silpnas signalas, pažeidžiamas šališkumo ir aklas tolesnei peržiūros ir taisymo kainai.
- **Tik generavimo greičio žingsnio matavimas, ignoruojant visą ciklo laiką:** duoda nepilną, potencialiai klaidinančią faktinio produktyvumo poveikio apskaitą.
- **Vieno, sumaišyto visos organizacijos skaičiaus pranešimas:** slepia tikrą vertės skirtumą tarp skirtingų užduočių kategorijų.
- **Jokios palyginimo grupės ar istorinio bazinio lygio:** negali atskirti dirbtinio intelekto pagalbos faktinio poveikio nuo bet kokio kito vienu metu vykstančio pokyčio.
- **Entuziastingo pačių pranešamos apklausos rezultato traktavimas kaip pakankamo įrodymo dideliam investicijos sprendimui:** rizikuoja ta pačia spraga, kurią aukščiau pateiktas federalinės agentūros pavyzdys atrado tik sukūrus griežtesnį palyginimą.

## Brandos modelis

- **1 lygis, Pradinis:** Dirbtinio intelekto padedamo kūrimo vertė vertinama, jei išvis, vien per pačių pranešamą įspūdį ir tiekėjo naudojimo statistiką.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikri ciklo laiko ar kokybės duomenys, bet nėra tikros palyginimo grupės ar istorinio bazinio lygio ir pagal užduotis segmentuotos analizės.
- **3 lygis, Standartizavimas:** Tikras palyginimo dizainas (kontrolinė grupė ar istorinis bazinis lygis) su suporuotu ciklo laiko ir kokybės matavimu taikomas nuosekliai, segmentuotas pagal užduoties tipą.
- **4 lygis, Valdymas:** Pilna ciklo laiko apskaita, įskaitant peržiūros ir taisymo laiką, sekama; pačių pranešami teiginiai sistemingai patvirtinami objektyviais duomenimis.
- **5 lygis, Orkestravimas:** Organizacija turi brandų, įrodymais pagrįstą supratimą, kur tiksliai dirbtinio intelekto pagalba tikrai padeda, informuojantį tikslinį išleidimą, mokymų investicijas ir pirkimo sprendimus su įrodyta, ginama ROI.

## Idėjos diskusijai

1. Kokį tikrą palyginimą, jei išvis, turime savo dabartiniam dirbtinio intelekto įrankių priėmimui?
2. Ar išmatavome ciklo laiką ir kokybę kartu, ar tik greičio teiginį?
3. Kurį pačių pranešamą dirbtinio intelekto pagalbos teiginį turėtume patvirtinti objektyviais duomenimis?
4. Kuri konkreti užduočių kategorija mums rodo stipriausius tikros dirbtinio intelekto pagalbos vertės įrodymus?
5. Ar dabar galėtume apginti savo dirbtinio intelekto įrankių investiciją skeptiškam finansiniam suinteresuotajam asmeniui su įrodymais?

## Pagrindinės išvados

- Matuokite dirbtinio intelekto padedamą kūrimą pagal **rezultatą**, o ne išvesties apimtį ar tiekėjo pranešamą naudojimo statistiką.
- Naudokite **tikrą palyginimo grupę ar istorinį bazinį lygį**, o ne tik momentinį „prieš ir po“ vaizdą, pažeidžiamą painiavos veiksnių.
- Matuokite **ciklo laiką ir kokybę kartu**, įskaitant visą grandinę, peržiūros ir taisymo laiką, o ne tik generavimo greitį.
- Traktuokite **pačių pranešamą sutaupytą laiką kaip hipotezę**, o ne išvadą, ir patvirtinkite ją objektyviais duomenimis.
- **Segmentuokite pagal užduoties tipą**; vienas sumaišytas skaičius slepia, kur vertė tikrai koncentruojasi ir kur ne.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (rezultatų matavimo disciplina, kurią ši tema taiko dirbtinio intelekto įrankių vertinimui).
- GitHub tyrimai apie dirbtinio intelekto porinį programavimą ir kūrėjų produktyvumą (pramonės mastu atlikti empiriniai tyrimai apie dirbtinio intelekto padedamo kūrimo rezultatus).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck ir Jenna Butler, „The SPACE of Developer Productivity“, *ACM Queue* (2021) (daugiamatė matavimo disciplina, kurią ši tema taiko konkrečiai naujai įrankių kategorijai).
- *How to Measure Anything*, autorius Douglas W. Hubbard (ginamų palyginimų konstravimas ir vertės kiekybinis įvertinimas esant tikram netikrumui).
