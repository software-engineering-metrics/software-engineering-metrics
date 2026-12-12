# 2.4 Srauto laikas ir srauto apkrova

## Apžvalga ir motyvacija

**Srauto laikas** (angl. flow time) yra visas praėjęs laikas nuo to, kai srauto elementas (2.2 tema) patenka į vertės srautą, iki jo pristatymo, matuojantis reaktyvumą per visą kelią nuo verslo poreikio nustatymo iki kliento vertės gavimo. **Srauto apkrova** (angl. flow load) yra bendras srauto elementų, šiuo metu aktyvių ar laukiančių vertės sraute bet kuriuo momentu, skaičius, Srauto sistemos pavadinimas tam, ką 2.5 tema vadina nebaigtu darbu. Kartu tai yra dvi Srauto sistemos metrikos, tiesiausiai susijusios su eilių matematika, nes srauto apkrova ne tik koreliuoja su srauto laiku, ji matematiškai jį nulemia.

Tas ryšys yra **[Little dėsnis](https://en.wikipedia.org/wiki/Little%27s_law)**, eilių teorijos įrodymas (2.7 tema aprėpia jį visiškai), teigiantis, kad vidutinis elementų skaičius stabilioje sistemoje lygus vidutiniam atvykimo dažniui, padaugintam iš vidutinio laiko, kurį kiekvienas elementas praleidžia sistemoje. Čia pritaikius: srauto apkrova lygi atvykimo dažniui, padaugintam iš srauto laiko. Tai yra naudingiausias vienas šios temos faktas, nes jis paverčia ginčą, kuris anksčiau buvo kokybinis, „esame per daug perkrauti, viskas užtrunka per ilgai“, įrodomu, kiekybiniu, kurio verslo vadovas negali lengvai atmesti: jei srauto apkrova toliau auga, o atvykimo dažnis lieka pastovus, srauto laikas matematiškai garantuotai taip pat augs, o ne tik tikėtinai.

Didelėms komandoms tai dažnai yra įtikinamiausias vienas skaičius visoje sistemoje. Verslo vadovas, priešinantis idėjai pasakyti ne naujam darbui, nes kiekviena užklausa atskirai atrodo pagrįsta, dažnai sutiks, kad vertės srauto perkrovimas įrodomai lėtina kiekvieną jame jau esantį elementą, kai srauto apkrova sekama ir ryšys su srauto laiku parodytas tiesiogiai, o ne ginčijamas abstrakčiai. Įmonių organizacijos, žongliruojančios daugybe lygiagrečių strateginių iniciatyvų, ir valdžios programos, vykdančios dešimtis lygiagrečių darbo srautų, abi priklauso nuo šio įrodymo, o ne tik nuo už jo esančios intuicijos, kad pagrįstų sakymą ne daugiau darbo pradėjimui vienu metu.

## Pagrindiniai principai

- **Srauto apkrova matematiškai lemia srauto laiką per Little dėsnį.** Tai ne koreliacija; tai įrodymas, galiojantis bet kuriam stabiliam vertės srautui.
- **Srauto laikas apima visą vertės srautą, o ne tik inžineriją.** Jis prasideda, kai nustatomas verslo poreikis, o ne kai inžinerija perima darbą, kurį 2.6 temos ciklo laikas toliau išskaido.
- **Augantis srauto apkrovimas yra ankstyviausias augančio srauto laiko įspėjamasis ženklas.** Kadangi ryšys įrodomas, srauto apkrovą galima stebėti kaip pirmaujantį rodiklį, o ne tik atrasti po to, kai srauto laikas jau pablogėjo.
- **Vertės srauto įėjimo taškas turi būti fiksuotas ir dokumentuotas.** Kur prasideda srauto laiko laikrodis, yra apibrėžties pasirinkimas, pavaldus tai pačiai manipuliavimo rizikai kaip bet kuri kita šios knygos metrikos riba.
- **Verslo vadovas gali veikti tiesiogiai pagal srauto apkrovą.** Skirtingai nuo srauto laiko, kuris yra vėluojantis matavimas, srauto apkrova yra svirtis: pasakyti ne naujo darbo pradėjimui yra veiksmas, prieinamas šiandien.

## Rekomendacijos

### Nustatykite ir dokumentuokite vertės srauto įėjimo tašką, prieš matuodami srauto laiką

Aiškiai nuspręskite, ar srauto laikas prasideda, kai pirmą kartą nustatomas verslo poreikis, kai jis formaliai patvirtinamas, ar kai inžinerija pradeda darbą, ir dokumentuokite tą pasirinkimą taip, kaip 1.4 tema rekomenduoja bet kuriai metrikų chartijai. Šis vienas sprendimas lemia, ar srauto laikas matuoja tikrą visapusišką reaktyvumą, ar tik siauresnę jo dalį, kurią kontroliuoja inžinerija, o apibrėžties keitimas vėliau neatskleidus yra šios temos pagrindinė manipuliavimo rizika.

### Sekite srauto apkrovą nuolat, o ne periodiškai

Kadangi srauto apkrova per Little dėsnį yra dar ateisiančio srauto laiko pirmaujantis rodiklis, sekite ją kaip gyvą, nuolat atnaujinamą skaičių, o ne periodinį vaizdą. Srauto apkrova, kuri jau kilo savaites, kai kas nors ją patikrina, jau tiek pat laiko tyliai ilgino srauto laiką, nematomai, kol metrika pasivijo.

### Aiškiai naudokite Little dėsnį, argumentuodami už WIP ribą ar pajėgumų padidinimą

Argumentuodami už mažiau lygiagretaus darbo pradėjimą ar pajėgumų pridėjimą, pateikite tikrąją lygtį, o ne tik rekomendaciją: srauto apkrova lygi atvykimo dažniui, padaugintam iš srauto laiko, todėl jei atvykimo dažnis maždaug fiksuotas, srauto apkrovos mažinimas matematiškai garantuotai sumažins srauto laiką. Tai gerokai stipresnis argumentas skeptiškam suinteresuotajam asmeniui nei nekiekybinis teiginys „esame per daug užsiėmę“, nes jis įrodomas, o ne teigiamas.

### Atskirkite srauto laiką nuo srauto apkrovos pagrindinių priežasčių, prieš siūlydami sprendimą

Kai srauto apkrova didelė, ištirkite, kuris srauto elemento tipas (2.2 tema) iš tikrųjų ją varo: per daug vienu metu pradėtų funkcijų, neišspręstų defektų užsakymų sąrašas ar rizikos darbas, įstrigęs laukiant bendro patvirtinimo. Kiekviena priežastis implikuoja skirtingą sprendimą, o „srauto apkrova didelė“ traktavimas kaip vienos, nediferencijuotos problemos paprastai sukuria bendrą, neveiksmingą atsaką.

### Palyginkite srauto laiką su ciklo laiku, kad nustatytumėte, kur iš tikrųjų vyksta vėlavimas

Kadangi srauto laikas apima visą vertės srautą, o ciklo laikas (2.6 tema) apima tik jo inžinerinę dalį, palyginkite juos tiesiogiai. Didelis tarpas tarp srauto laiko ir ciklo laiko reiškia, kad dauguma vėlavimo vyksta dar prieš inžinerijai pamatant darbą, patvirtinimo eilėse, prioritetų užsakymų sąrašuose ar komandų perdavimuose, o tai nurodo visai kitokį sprendimą nei tarpas, susitelkęs pačioje inžinerijoje.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Srauto laiko matavimas tik nuo inžinerijos perėmimo | Paprastas, atitinka esamą ciklo laiko instrumentavimą | Praleidžia vėlavimą prieš inžineriją, nuvertina tikrą reaktyvumą |
| Srauto laiko matavimas nuo tikro verslo poreikio nustatymo | Fiksuoja tikrą visapusišką reaktyvumą | Reikalauja instrumentuoti etapus už tiesioginės inžinerijos kontrolės |
| Periodiniai srauto apkrovos vaizdai | Pigu apskaičiuoti retkarčiais | Praleidžia pirmaujančio rodiklio vertę; augantis apkrovimas lieka nepastebėtas per ilgai |
| Nuolatinis srauto apkrovos sekimas | Gyvas, veiksmingas pirmaujantis rodiklis | Reikalauja nuolatinės įrankių integracijos, o ne tik retkartinės ataskaitos |

Pagrindinė įtampa yra **aprėptis prieš instrumentavimo pasiekiamumą**. Srauto laiko matavimas tik nuo inžinerijos perėmimo yra daug lengviau instrumentuojamas, nes pakartotinai naudoja ciklo laiko duomenis, kuriuos 2.6 tema jau renka, bet jis tyliai nuvertina tikrą reaktyvumą, ignoruodamas viską, kas vyksta prieš inžinerijai pamatant darbą. Išspręskite įtampą pradėdami nuo siauresnio, inžinerijos aprėpties matavimo, jei tai viskas, ką galite instrumentuoti šiandien, bet traktuokite srauto laiko pradžios taško išplėtimą aukštyn, į verslo poreikio nustatymą ir prioritetų nustatymą, kaip artimiausio laikotarpio prioritetą, o ne nuolatinį apribojimą.

## Klausimai aptarti su komanda

1. **Kur mūsų srauto laiko laikrodis iš tikrųjų prasideda šiandien ir ar visi organizacijoje sutinka, kad tai tinkamas pradžios taškas?** Neatitikimas tarp to, kur suinteresuotieji asmenys mano, kad laikrodis prasideda, ir kur jis iš tikrųjų prasideda, yra dažnas, tylus nepasitikėjimo metrika šaltinis. Patvirtinkite, kad dokumentuota apibrėžtis atitinka bendrą supratimą.

2. **Ar kada nors tikrinome, ar mūsų išmatuota srauto apkrova, atvykimo dažnis ir srauto laikas iš tikrųjų tenkina Little dėsnį?** Jei jie maždaug nesubalansuoti, vienas iš trijų skaičių matuojamas nenuosekliai. Perženkite faktinius skaičius kartu, o ne darykite prielaidą, kad patikra praeitų.

3. **Ar srauto apkrova sekama nuolat, ar pastovus kilimas liktų nepastebėtas savaites, kol kas nors patikrintų?** Pirmaujantis rodiklis apsaugo tik tada, jei kas nors iš tikrųjų jį stebi beveik realiu laiku, o ne tik peržiūri ketvirtinėje ataskaitoje.

4. **Kai srauto apkrova auga, ar galime pasakyti, kuris srauto elemento tipas ją iš tikrųjų varo, ar ji skaitoma kaip vienas nediferencijuotas skaičius?** Bendra diagnozė „esame perkrauti“ sukuria bendrą, dažnai neveiksmingą atsaką. Patikrinkite, ar jūsų dabartinis instrumentavimas gali iš tikrųjų priskirti augantį apkrovimą konkrečiai priežasčiai.

5. **Kokio dydžio yra tarpas tarp mūsų srauto laiko ir mūsų ciklo laiko ir ar tas tarpas rodo, kad dauguma vėlavimo vyksta prieš ar po to, kai inžinerija pamato darbą?** Šis palyginimas dažnai atskleidžia, kad didžiausia pagerinimo galimybė visiškai nepriklauso nuo pačios inžinerijos kontrolės.

6. **Ar kas nors kada nors tyliai susiaurino mūsų srauto laiko pradžios tašką, kad skaičius atrodytų geriau, nedokumentuodamas ar neatskleisdamas to pakeitimo?** Tai tiesiogiai pasakyta šios temos pagrindinė manipuliavimo rizika. Sąžiningai paklauskite, ar jūsų apibrėžtis kada nors taip nukrypo.

## Sektorių perspektyva

**Startuolis.** Srauto apkrova paprastai maža tiesiog todėl, kad nėra pakankamai žmonių pradėti daug darbo vienu metu, bet tas pats matematinis ryšys vis tiek galioja, kai tik steigėjas ar vyresnysis inžinierius tampa asmenine kliūtimi daugeliui lygiagrečių iniciatyvų. Sekite srauto apkrovą neformaliai net be specialių įrankių, nes Little dėsnis galioja nepriklausomai nuo masto.

**Maža įmonė.** Paprasto, bendro visko, kas šiuo metu aktyvu, sąrašo paprastai pakanka srauto apkrovai apskaičiuoti be specialios vertės srauto valdymo programinės įrangos. Naudingas įprotis yra tikrinti jį pakankamai reguliariai, kad augantis skaičius būtų pagautas anksti, o ne atrastas tik tada, kai srauto laikas jau matomai pablogėjo.

**Didelė įmonė.** Čia Little dėsnis užsidirba savo duoną kaip argumentas, o ne tik metrika: didelė organizacija, žongliruojanti dešimtimis lygiagrečių strateginių iniciatyvų, gali panaudoti įrodomą ryšį tarp srauto apkrovos ir srauto laiko, kad pateiktų įrodymais grįstą argumentą dėl darbo sekos, ko vien nekiekybinis „esame per daug užsiėmę“ argumentas retai pasiekia prieš ryžtingą suinteresuotųjų asmenų spaudimą.

**Valdžios sektorius.** Daugiametės programos reguliariai kaupia didelę, numanomą srauto apkrovą per daugelį darbo srautų, kiekvienas atskirai pagrįstas, be visos organizacijos matomumo bendram skaičiui. Little dėsnio pateikimas tiesiogiai, parodant, kad programos pačios srauto laiko augimas matematiškai paaiškinamas jos pačios augančia srauto apkrova, dažnai yra aiškiausias ir įtikinamiausias turimas įrodymas už darbo srautų sekvenavimą, o ne vykdymą visų lygiagrečiai neribotą laiką.

## Pavyzdžiai

**Didelė įmonė.** Žiniasklaidos technologijų bendrovės platformos organizacija vykdė dvidešimt dvi lygiagrečias strategines iniciatyvas su pajėgumais, realistiškais maždaug dvylikai, neatitikimas, kurio niekas nebuvo įvertinęs kiekybiškai, kol naujas inžinerijos viceprezidentas paprašė srauto apkrovos tiesiogiai. Medianinės iniciatyvos srauto laikas per ankstesnius metus išaugo 40 %, tendenciją vadovybė priskyrė „darbo sunkėjimui“. Little dėsnio pateikimas kartu su faktiniais srauto apkrovos ir atvykimo dažnio skaičiais parodė, kad augimą visiškai paaiškina vien augantis srauto apkrovimas, be jokio pagrindinio darbo sunkumo pasikeitimo, reikalingo jam paaiškinti. Organizacija sekvenavo iniciatyvas iki tvarios srauto apkrovos, o medianinis srauto laikas per du ketvirčius nukrito beveik trečdaliu.

**Valdžios sektorius.** Federalinės dotacijų valdymo agentūros modernizavimo programa buvo sukaupusi srauto apkrovą per dešimtis lygiagrečių darbo srautų be jokio vieno sekamo bendro skaičiaus, kiekvieno darbo srauto rėmėjas tikėjo, kad jo paties iniciatyva yra tinkamai aprūpinta atskirai. Programos biuro analizė, naudojanti Little dėsnį, parodė, kad programos suvestinis srauto laikas, laikas nuo darbo srauto patvirtinimo iki pristatymo, galėjo būti prognozuojamas beveik tiksliai vien iš jos suvestinės srauto apkrovos, išvada, kuri įtikino rėmėjus, daugiau nei metus priešinusius prioritetų mažinimo argumentams. Programa priėmė aiškią srauto apkrovos viršutinę ribą, ir nauji darbo srautai dabar patenka į eilę, o ne prasideda iškart nepaisant dabartinės apkrovos.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už srauto apkrovos ir srauto laiko sekimą kartu yra įrodomas, o ne tik įtikinamas argumentas už darbo sekvenavimą, o ne visko vykdymą lygiagrečiai. Aukščiau pateiktas žiniasklaidos technologijų pavyzdys, paaiškinantis visą srauto laiko regresiją vien srauto apkrova, yra modelis, kurį šis derinys patikimai sukuria: konkretus, kiekybinis argumentas pavyksta ten, kur kokybinis kreipimasis į „per didelį užimtumą“ anksčiau nepavyko prieš tikrą organizacinį spaudimą pradėti daugiau darbo.

Bendra nuosavybės kaina maža, palyginti su jos įtikinamąja galia: srauto apkrovai reikia tik gyvo aktyvių ir laukiančių elementų skaičiaus, o srauto laikui reikia instrumentuoti vertės srauto įėjimo tašką, darbo, kuris atsiperka pirmą kartą, kai neleidžia organizacijai įsipareigoti daugiau lygiagrečių iniciatyvų, nei jos faktiniai pajėgumai gali palaikyti.

## Antišablonai ir spąstai

- **Tylus srauto laiko pradžios taško susiaurinimas, kad skaičius atrodytų geriau:** manipuliavimo vektorius, esantis šios temos širdyje. Laikrodžio pradžios perkėlimas nuo tikro verslo poreikio nustatymo į vėlesnį tašką, inžinerijos perėmimą, formalų patvirtinimą, sumažina srauto laiką visiškai nepakeitus tikro reaktyvumo ir gali įvykti pakankamai pamažu, kad nė vienas pakeitimas neatrodytų kaip sąmoningas manipuliavimas. Apsauginė tvora yra dokumentuoti įėjimo tašką aiškiai metrikų chartijoje (1.4 tema) ir periodiškai audituoti jį pagal dokumentuotą apibrėžtį, ta pati disciplina, kurios ši knyga prašo kiekvienai metrikos ribai.
- **Srauto apkrovos matavimas tik periodiškai:** atsisako jos kaip pirmaujančio rodiklio vertės, nes pastovus kilimas gali likti nepastebėtas savaites.
- **Srauto apkrovos traktavimas kaip vieno nediferencijuoto skaičiaus:** praleidžia, kuris srauto elemento tipas iš tikrųjų varo perkrovą, sukurdamas bendrą, o ne tikslinį atsaką.
- **Tarpo tarp srauto laiko ir ciklo laiko ignoravimas:** praleidžia, ar vėlavimas susitelkęs prieš ar po inžinerijos, o tai implikuoja labai skirtingus sprendimus.
- **Argumentavimas už sumažintą lygiagretų darbą nepateikiant Little dėsnio aiškiai:** nekiekybinį kreipimąsi suinteresuotajam asmeniui daug lengviau atmesti nei kiekybinį, įrodomą ryšį.
- **Prielaida, kad Little dėsnis taikomas tik dideliu mastu:** jis galioja bet kuriai stabiliai sistemai nepriklausomai nuo dydžio, įskaitant vieną perkrautą asmenį.

## Brandos modelis

- **1 lygis, Pradinis:** Nei srauto laikas, nei srauto apkrova nesekami; vėlavimas aptariamas anekdotiškai be jokių patvirtinančių duomenų.
- **2 lygis, Plėtojimas:** Srauto laikas sekamas tik nuo inžinerijos perėmimo, o srauto apkrova tikrinama periodiškai, o ne nuolat.
- **3 lygis, Standartizavimas:** Srauto laikas matuojamas nuo dokumentuoto, visos organizacijos vertės srauto įėjimo taško, o srauto apkrova sekama nuolat kaip pirmaujantis rodiklis.
- **4 lygis, Valdymas:** Little dėsnis naudojamas aiškiai pajėgumų ir sekvenavimo sprendimams pagrįsti, o augantis srauto apkrovimas priskiriamas konkrečiam srauto elemento tipui, prieš siūlant sprendimą.
- **5 lygis, Orkestravimas:** Organizacija nustato aiškias srauto apkrovos viršutines ribas per savo vertės srautus ir gali nurodyti konkrečius sekvenavimo sprendimus, paremtus Little dėsniu, kurie išmatuojamai pagerino srauto laiką.

## Idėjos diskusijai

1. Kur mūsų srauto laiko laikrodis iš tikrųjų prasideda ir ar ta apibrėžtis kada nors nukrypo be dokumentacijos?
2. Ar mūsų išmatuota srauto apkrova, atvykimo dažnis ir srauto laikas maždaug tenkina Little dėsnį?
3. Ar srauto apkrova sekama pakankamai nuolat, kad pastovus kilimas būtų pagautas per dienas, o ne mėnesius?
4. Koks yra tarpas tarp mūsų srauto laiko ir ciklo laiko ir ką tas tarpas mums sako apie tai, kur iš tikrųjų vyksta vėlavimas?

## Pagrindinės išvados

- **Srauto apkrova matematiškai lemia srauto laiką** per Little dėsnį: srauto apkrova lygi atvykimo dažniui, padaugintam iš srauto laiko, bet kuriam stabiliam vertės srautui.
- **Srauto laikas apima visą vertės srautą**, nuo verslo poreikio nustatymo iki pristatymo, platesnis nei ciklo laiko vien inžinerijos aprėptis (2.6 tema).
- Pagrindinis šios temos manipuliavimo vektorius yra **tylus srauto laiko pradžios taško susiaurinimas**; apsauginė tvora yra dokumentuota, audituojama įėjimo taško apibrėžtis.
- **Sekite srauto apkrovą nuolat**, o ne periodiškai, kad ji veiktų kaip tikras pirmaujantis rodiklis, o ne vėluojantis atradimas.
- Naudokite Little dėsnį **aiškiai**, o ne tik kaip intuiciją, argumentuodami už WIP ribą, pajėgumų padidinimą ar lygiagretaus darbo sekvenavimą.

## Šaltiniai ir papildoma literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Little, John D. C. „A Proof for the Queuing Formula: L = λW.“ *Operations Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
