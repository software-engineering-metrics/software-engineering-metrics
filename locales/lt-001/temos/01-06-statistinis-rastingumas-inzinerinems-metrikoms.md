# 1.6 Statistinis raštingumas inžinerinėms metrikoms

## Apžvalga ir motyvacija

Jums nereikia statistikos laipsnio, kad gerai vykdytumėte metrikų programą, bet reikia išvengti nedidelio skaičiaus konkrečių, dažnų klaidų, dėl kurių kitaip gerai valdomos, gerai instrumentuotos metrikos tampa aktyviai klaidinančios. Komanda gali viską daryti teisingai: įvardyti aiškų sprendimą, išvengti Goodharto dėsnio, svertis link rezultatų, valdyti atsakomybę, patikimai instrumentuoti, ir vis tiek padaryti klaidingą išvadą, nes perskaitė vidurkį ten, kur reikėjo procentilio, supainiojo triukšmą su tendencija arba pasidavė sutapimui, apsimetusiam priežastimi. Ši tema yra minimalus statistinis sprendimo gebėjimas, kurį ši knyga laiko jau turimu kiekvienos vėlesnės temos skaitytojo.

Pagrindinė problema ta, kad inžinerinės metrikos paprastai yra triukšmingos, asimetriškos ir mažų imčių pagal formalios statistikos standartus. Vienos komandos savaitinis diegimų skaičius nėra sklandi varpo kreivė; tai saujelė duomenų taškų su retkarčiais didelėmis išskirtimis (didelis išleidimas, incidentų paskatintas atšaukimų serija). Naivių intuicijų, sukurtų dideliems, gerai besielgiantiems duomenų rinkiniams, taikymas tokiems duomenims reguliariai sukuria užtikrintas, klaidingas išvadas. Išmokti pastebėti, kada skaičius per triukšmingas, kad juo pasitikėtum, kada vidurkis tau meluoja ir kada du kartu judantys dalykai nieko nesako apie priežastingumą, nėra pasirenkamas griežtumas; tai skiria metrikų programą, kuri moko organizaciją ko nors tikro, nuo tos, kuri moko ko nors tikėtinai skambančio ir klaidingo.

Įmonių ir valdžios mastu statistinės klaidos kaupiasi, nes klaidinanti išvada, kartą priimta vadovybės, veikiama per daugelį komandų, kol kas nors pagalvoja iš naujo išnagrinėti pagrindinę analizę. Statistiškai naivus dviejų padalinių palyginimas arba palyginimas prieš ir po didelės reorganizacijos gali formuoti išteklių sprendimus metams remdamasis niekuo kitu, tik triukšmu ar painiojančiu kintamuoju, kurio niekas nekontroliavo. Ši tema egzistuoja, kad ta nesėkmė būtų mažiau tikėtina.

## Pagrindiniai principai

- **Mediana ar procentilis paprastai pasako daugiau nei vidurkis.** Inžinerijos duomenis įprastai iškreipia išskirtys, kurias vidurkiai sugeria, o procentiliai ne.
- **Maži imčių dydžiai sukuria triukšmingus skaičius.** Procentas, apskaičiuotas iš saujelės įvykių, svyruoja stipriai dėl priežasčių, neturinčių nieko bendra su tikru pokyčiu.
- **Regresija į vidurkį nuolat apgauna žmones.** Neįprastai geras ar blogas rodmuo paprastai pasiekiamas įprastesniu, su intervencija ar be jos.
- **Koreliacija nėra priežastingumas, o painiojantys kintamieji yra visur.** Dvi kartu judančios metrikos gali turėti paslėptą bendrą trečią priežastį, o ne viena varyti kitą.
- **[Kontrolinė diagrama](https://en.wikipedia.org/wiki/Control_chart) nugali vieną palyginimą prieš ir po.** Normalios variacijos ribų matymas leidžia atskirti tikrą pokytį nuo triukšmo.

## Rekomendacijos

### Asimetriniams duomenims pagal numatytąją rinkitės medianas ir procentilius

Inžinerijos laiko metrikos, pristatymo laikas, incidentų atkūrimo laikas, atsako vėlavimas, beveik visada yra dešinėn asimetriškos: dauguma reikšmių telkiasi žemai su ilga retkarčiais didelių išskirčių uodega. Vidurkis, patrauktas tos uodegos, gali nupiešti paveikslą, kurio nė vienas tipinis atvejis iš tikrųjų neatrodo. Pateikite **medianą** (vidurinę reikšmę, kai pusė stebėjimų yra aukščiau, o pusė žemiau) kartu su **90.** ar **95. procentiliu** (reikšme, žemiau kurios patenka 90 % ar 95 % stebėjimų), kurie kartu parodo ir tipinį atvejį, ir blogiausio atvejo uodegą, kurią komanda iš tikrųjų patiria. Seserinės knygos `software-engineering-guide` KPI tema ir kiekviena šios knygos 2 dalies pristatymo metrikos tema visur daro prielaidą dėl šio įpročio.

### Žinokite, kada imtis per maža, kad ja būtų galima pasitikėti

Pakeitimų nesėkmių dažnis, apskaičiuotas iš trijų diegimų lėtą savaitę, nėra prasmingas signalas; viena nesėkmė perkelia procentą nuo 0 % iki 33 % per naktį dėl priežasčių, kurios gali neturėti nieko bendra su pagrindine rizika. Prieš reaguodami į procentine išraiška pateiktą metriką, patikrinkite pagrindinį skaičių. Kaip praktinė nykščio taisyklė, laikykite rodiklį, apskaičiuotą iš mažiau nei maždaug dvidešimties ar trisdešimties pagrindinių įvykių, triukšmingu, reikalaujančiu ilgesnio stebėjimo lango prieš darant išvadą, ir pasakykite tai aiškiai skydelyje, o ne pateikite nepastovų mažos imties procentą su tokiu pat pasitikėjimu kaip stabilų didelės imties.

### Prieš pripažindami intervenciją, stebėkite regresiją į vidurkį

Jei blogiausią komandos incidentų savaitę seka vadovybės dėmesys ir vėlesnis pagerėjimas, vilioja pripažinti intervenciją. Dažnai dalis to pagerėjimo būtų įvykusi ir taip, nes neįprastai kraštutinį rodmenį paprastai seka tipiškesnis vien kaip statistinis artefaktas, reiškinys, vadinamas **regresija į vidurkį**. Saugokitės to lygindami su ilgesne istorine bazine linija, o ne su vienu kraštutiniu duomenų tašku, sukėlusiu dėmesį, ir tinkamai kukliai vertindami, kiek bet kurio stebimo pagerėjimo priskirti konkrečiam veiksmui.

### Ieškokite painiojančių kintamųjų, prieš tvirtindami, kad metrika sukėlė rezultatą

Kai dvi metrikos juda kartu, diegimų dažnis auga kartu su klientų pasitenkinimu, atsispirkite refleksui tvirtinti, kad viena sukėlė kitą, nepasvarstę **painiojančio kintamojo**: paslėpto trečio veiksnio, varančio abi. Naujos funkcijos paleidimas gali nepriklausomai padidinti ir diegimų dažnį (daugiau tolesnių taisymų), ir pasitenkinimą (pati funkcija), be jokio priežastinio ryšio tarp šių dviejų metrikų. Prieš pateikdami koreliaciją kaip priežastingumo įrodymą, aktyviai klauskite, kas dar pasikeitė tuo pačiu metu ir galėtų paaiškinti abu judėjimus.

### Naudokite kontrolinę diagramą, o ne vieną vaizdą prieš ir po

**Kontrolinė diagrama** braižo metriką laike su aiškiai parodytu normalios variacijos diapazonu, paprastai kaip juostos aplink centrinį vidurkį. Tai leidžia atskirti tikrą pokytį, duomenų tašką ar ilgalaikę seriją už normalaus diapazono ribų, nuo įprasto triukšmo, kurio vienas palyginimas prieš ir po atskirti negali. Prieš skelbdami „skaičius pagerėjo po pakeitimo“, nubraižykite pakankamai istorinių duomenų, kad pamatytumėte, kaip atrodo normali variacija, ir patikrinkite, ar po pakeitimo rodmuo iš tikrųjų patenka už jos ribų.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Vidurkiai | Paprasti, pažįstami, lengvi apskaičiuoti | Iškreipiami išskirčių asimetriniuose inžinerijos duomenyse |
| Medianos ir procentiliai | Atsparūs išskirtims, rodo tipinį atvejį ir uodegą kartu | Šiek tiek mažiau pažįstami netechninei auditorijai |
| Vienas palyginimas prieš ir po | Greitas, intuityvus, lengvas pristatyti | Pažeidžiamas regresijos į vidurkį ir triukšmo |
| Kontrolinės diagramos ir ilgesnės bazinės linijos | Patikimai atskiria tikrus pokyčius nuo triukšmo | Reikalauja daugiau istorinių duomenų ir daugiau paaiškinimo netechninei auditorijai |

Pagrindinė įtampa yra **paprastumas prieš griežtumą**. Vidurkius ir pavienius palyginimus prieš ir po lengviau apskaičiuoti ir paaiškinti, todėl jie ir dominuoja atsitiktinėse ataskaitose, bet tai taip pat dvi technikos, labiausiai tikėtinos pateikti užtikrintą, klaidingą išvadą apie triukšmingų, asimetrinių duomenų rūšį, kurią generuoja šios knygos metrikos. Išspręskite įtampą pagal numatytąją tvarką rinkdamiesi griežtesnes technikas, medianas, procentilius ir kontrolines diagramas, bet kuriam sprendimui su realia pasekme, o paprastesnes technikas rezervuodami mažų statymų, žvalgomiesiems žvilgsniams, kur klaidingas skaitymas kainuoja mažai.

## Klausimai aptarti su komanda

1. **Kurios mūsų skydelio plytelės pateikia vidurkį ten, kur mediana ar procentilis papasakotų teisingesnę istoriją?** Inžinerijos laiko metrikos beveik visada yra asimetriškos, ir vidurkis asimetriniuose duomenyse gali atrodyti gerai, kai tipinis atvejis arba blogiausio atvejo uodega pasakoja visai kitą istoriją. Audituokite savo laiko plyteles būtent dėl šio pakeitimo.

2. **Kokia maža yra imtis, esanti mūsų procentinių metrikų pagrinde, ir ar traukiame metriką iš dešimties įvykių su tokiu pat pasitikėjimu kaip iš tūkstančio?** Nepastovus mažos imties rodiklis, pateiktas be jo pagrindinio skaičiaus, kviečia per daug reaguoti į triukšmą. Patikrinkite savo pakeitimų nesėkmių dažnio ir panašias procentų plyteles dėl šios spragos.

3. **Ar kada nors pripažinome intervenciją už pagerėjimą, kurį būtų sukėlusi ir regresija į vidurkį?** Tai viena lengviausių statistinių klaidų padaryti ir viena sunkiausių pastebėti po fakto, nes intervencija ir pagerėjimas iš tikrųjų įvyko būtent ta tvarka. Pažvelkite atgal į neseniai girdėtą „mes tai ištaisėme“ istoriją ir sąžiningai paklauskite, ar bazinės linijos palyginimas buvo pakankamai ilgas, kad tai atmestų.

4. **Kur manėme, kad viena metrika sukėlė kitą, nepatikrinę painiojančio kintamojo?** Dviejų dalykų judėjimas kartu yra dažnas; vieno sukėlimas kito yra stipresnis teiginys, kuriam reikia daugiau įrodymų. Pasirinkite koreliaciją, kuria jūsų komanda šiuo metu tiki, ir pabandykite įvardyti tikėtiną painiavą, kuri ją paaiškintų be jokio priežastinio ryšio.

5. **Ar turime pakankamai istorinių duomenų žinoti, kaip atrodo normali svarbiausių metrikų variacija, ar lyginame pavienius taškus?** Be normalaus diapazono pojūčio bet koks vienas rodmuo atrodo nerimą keliantis ar raminantis priklausomai nuo nuotaikos, o ne įrodymų. Aptarkite, ar jūsų labiausiai stebima metrika kada nors buvo nubraižyta kaip kontrolinė diagrama, o ne vienas skaičius.

6. **Kaip šiuo metu perduodame netikrumą netechniniams suinteresuotiesiems asmenims ir ar mūsų skydelis implikuoja daugiau tikslumo nei duomenys iš tikrųjų palaiko?** Diagrama be normalios variacijos ar imties dydžio nuorodos gali priversti vadovybę per daug reaguoti į triukšmą arba, taip pat dažnai, atmesti tikrą signalą kaip triukšmą. Aptarkite, kaip jūsų ataskaitos galėtų tai perduoti sąžiningai netapdamos neįskaitomos.

## Sektorių perspektyva

**Startuolis.** Mažos komandos beveik visur generuoja mažas imtis, o tai reiškia, kad šios temos mažos imties atsargumas svarbus nuolat. Atsispirkite stiprių išvadų darymui iš vienos blogos ar vienos puikios savaitės; turint tik saujelę duomenų taškų, sąžiningas atsakymas į „ar tai tendencija“ dažnai yra „dar nežinome“.

**Maža įmonė.** Paruošti įrankių skydeliai dažnai pagal numatytuosius nustatymus rodo vidurkius ir vieno laikotarpio palyginimus, nes juos paprasčiausia apskaičiuoti ir parodyti. Kur įrankis leidžia, pereikite prie medianų laiko metrikoms ir būkite skeptiški bet kokiai antraštei „+40 % šį mėnesį“, apskaičiuotai iš mažo pagrindinio skaičiaus.

**Didelė įmonė.** Statistinės klaidos tokiu mastu įsiterpia į išteklių ir reorganizavimo sprendimus, veikiančius šimtus žmonių. Investuokite į analitikus ar integruotus duomenų specialistus, galinčius sukurti tinkamas kontrolines diagramas ir patikrinti painiavas, prieš pateikiant palyginimą tarp verslo vienetų ar prieš ir po didelio pakeitimo vadovybei kaip nusistovėjusį faktą.

**Valdžios sektorius.** Statistiškai naivus palyginimas, maitinantis viešą ataskaitą ar biudžeto pagrindimą, gali turėti neproporcingų realaus pasaulio pasekmių ir kviečia būtent tokią kontrolę, kuri viešai atskleidžia nerūpestingą analizę. Taikykite griežtesnes technikas, kontrolines diagramas, dokumentuotus imčių dydžius, painiavų patikras, kaip nuolatinę praktiką bet kam, kas skelbiama išoriškai, o ne tik kaip retkartinę geriausią pastangą.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovės vadovybė šventė 25 % pakeitimų nesėkmių dažnio pagerėjimą mėnesį po naujos kodo peržiūros politikos įdiegimo, tiesiogiai pripažindama politiką. Atidžiau pažvelgus paaiškėjo, kad „prieš“ mėnuo buvo neįprastai blogas dėl vienos komandos nepavykusios migracijos, o pagrindinė imtis abiem mėnesiais buvo mažiau nei trisdešimt diegimų visoje bendrovėje. Kontrolinė diagrama, naudojanti dvylikos mėnesių istoriją, parodė, kad naujas rodmuo buvo gerokai normalios variacijos ribose, o ne tikras laiptinis pokytis, ir politikos tikrasis poveikis, nors ir realus, buvo daug mažesnis nei rodė antraštės skaičius.

**Valdžios sektorius.** Viešojo transporto agentūra pranešė apie didelį metinį punktualumo pagerėjimą naujai suskaitmenintai tvarkaraščių sistemai, lygindama vieną „prieš“ ketvirtį su vienu „po“ ketvirčiu. Nepriklausoma peržiūra nustatė, kad „prieš“ ketvirtis sutapo su nesusijusiu statybų uždarymu, kuris sumažino punktualumą visame tinkle, o ilgesnė bazinė linija parodė, kad punktualumas jau atsigavo prieš paleidžiant naują sistemą. Agentūros pataisyta ataskaita naudojo pilną daugiametę kontrolinę diagramą ir priskyrė kuklesnį, bet labiau ginamą pagerėjimą būtent naujai sistemai.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už statistinį raštingumą yra išvengtas klaidingas nukreipimas: organizacija, teisingai priskirianti pagerėjimą arba teisingai atpažįstanti triukšmą kaip triukšmą, išleidžia savo kitą investiciją ten, kur ji iš tikrųjų padės, o ne vejasi fantominį efektą. Aukščiau pateiktas mažmeninės prekybos pavyzdys yra tipiškas: bendrovė, tikėjusi, kad vien jos peržiūros politika lėmė 25 % pagerėjimą, galėjo nepakankamai investuoti į kitus tikrus prisidedančius veiksnius arba pervertinti politikos vertę taip, kad suklaidintų būsimus sprendimus.

Statistinio griežtumo bendra kaina daugiausia yra įpročio pasikeitimas, o ne nauji įrankiai: rinktis medianą, o ne vidurkį, patikrinti imties dydį prieš reaguojant, nubraižyti ilgesnę bazinę liniją prieš skelbiant pergalę. Šiuos įpročius pigu priimti, ir jie užkerta kelią daug didesnei, sunkiau aptinkamai sprendimų, priimtų remiantis užtikrintomis, klaidingomis išvadomis, kainai.

## Antišablonai ir spąstai

- **Vidurkio pateikimas asimetriniams laiko duomenims:** paslepia tipinį atvejį ir uodegą už vieno klaidinančio skaičiaus.
- **Reagavimas į procentą be matomo imties dydžio:** triukšmą iš saujelės įvykių traktuoja tarsi stabilią, prasmingą tendenciją.
- **Intervencijos pripažinimas neatmetus regresijos į vidurkį:** dažna, lengvai padaroma, sunkiai pastebima klaida.
- **Priežastingumo teigimas iš koreliacijos nesvarstant painiavų:** pervertina tai, ką duomenys iš tikrųjų palaiko.
- **Vieno vaizdo prieš ir po palyginimas vietoje ilgesnės bazinės linijos braižymo:** negali atskirti tikro pokyčio nuo įprastos variacijos.
- **Daugiau tikslumo implikavimas, nei duomenys palaiko, vadovybei skirtose ataskaitose:** kviečia per daug reaguoti į triukšmą arba atmesti tikrą signalą.

## Brandos modelis

- **1 lygis, Pradinis:** Metrikos pateikiamos kaip neapdoroti vidurkiai ir pavieniai vaizdai prieš ir po, nekreipiant dėmesio į imties dydį, asimetriją ar bazinės linijos variaciją.
- **2 lygis, Plėtojimas:** Kai kurie analitikai neformaliai taiko medianas ar procentilius, bet nėra nuoseklios organizacinės praktikos, o painiavos retai tikrinamos.
- **3 lygis, Standartizavimas:** Medianos ir procentiliai yra numatytieji asimetrinėms laiko metrikoms; imčių dydžiai rodomi šalia procentinių metrikų visoje organizacijoje.
- **4 lygis, Valdymas:** Kontrolinės diagramos su istorinėmis bazinėmis linijomis yra standartinė praktika bet kuriam tikro pokyčio teiginiui; painiojantys kintamieji aktyviai svarstomi prieš darant priežastinius teiginius ataskaitose.
- **5 lygis, Orkestravimas:** Statistinis griežtumas įtaisytas į pačius įrankius, skydeliai pagal numatytuosius nustatymus atvaizduoja procentilius ir kontrolines juostas, o organizacija gali parodyti, kad konkretus ankstesnis sprendimas buvo pataisytas, nes statistiškai naivus skaitymas buvo pagautas, kol dar nepaveikė strategijos.

## Idėjos diskusijai

1. Kurios mūsų dabartinės skydelio antraštės atrodytų kitaip, jei pakeistume vidurkį mediana?
2. Ar kada nors pakeitėme sprendimą, nes procentas pasirodė esąs paremtas daug mažesne imtimi, nei manėme?
3. Kokią neseniai girdėtą „pagerinome šią metriką“ istoriją turėtume iš naujo išnagrinėti dėl regresijos į vidurkį?
4. Kur dvi mūsų metrikos gali būti koreliuotos per paslėptą trečią priežastį, o ne viena varo kitą?
5. Ar mūsų svarbiausios diagramos rodo normalią variacijos ribą, ar tik vieną tendencijos liniją?

## Pagrindinės išvados

- Asimetrinėms, laiko inžinerijos metrikoms rinkitės **medianas ir procentilius**, o ne vidurkius.
- Traktuokite **procentą iš mažos imties** kaip triukšmingą ir pasakykite tai aiškiai, o ne reaguokite į jį kaip į stabilią tendenciją.
- Stebėkite **regresiją į vidurkį**, prieš pripažindami intervenciją už pagerėjimą, kuris sekė neįprastai blogą rodmenį.
- **Koreliacija nėra priežastingumas**; aktyviai ieškokite painiojančių kintamųjų prieš darydami priežastinį teiginį.
- Naudokite **kontrolinę diagramą su tikra istorine bazine linija**, o ne vieną vaizdą prieš ir po, norėdami atskirti tikrą pokytį nuo įprasto triukšmo.

## Šaltiniai ir papildoma literatūra

- *The Signal and the Noise*, autorius Nate Silver (tikro signalo atskyrimas nuo triukšmo netobuluose duomenyse).
- *How to Measure Anything*, autorius Douglas W. Hubbard (statistinis samprotavimas organizaciniam matavimui).
- *Understanding Variation: The Key to Managing Chaos*, autorius Donald J. Wheeler (kontrolinės diagramos ir bendrųjų bei ypatingųjų priežasčių variacijos skirtumas).
- *Thinking, Fast and Slow*, autorius Daniel Kahneman (pažinimo šališkumai, įskaitant regresiją į vidurkį ir priežastinio pasakojimo iliuziją).
- *The Visual Display of Quantitative Information*, autorius Edward R. Tufte (sąžiningas, aukšto vientisumo kiekybinių duomenų pateikimas).
