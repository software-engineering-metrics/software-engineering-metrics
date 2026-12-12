# 2.2 Srauto elementai: funkcijos, defektai, rizikos ir skola

## Apžvalga ir motyvacija

**Srauto elementas** (angl. flow item) yra Srauto sistemos darbo vienetas, ir kiekvienas srauto elementas priklauso lygiai vienam iš keturių tipų: **funkcijos**, nauja verslo vertė ar galimybė, pristatoma klientui; **defektai**, kokybės pataisymai klaidoms, rastoms vartotojų ar testavimo metu; **rizikos**, saugumo, atitikties, privatumo ir valdymo darbas, saugantis verslą; ir **skola**, [techninė skola](https://en.wikipedia.org/wiki/Technical_debt), architektūros patobulinimai ir infrastruktūros darbas, įgalinantis būsimą greitį. 2.1 tema pristatė sistemą, kuriai priklauso šios keturios kategorijos; ši tema gilinasi į pačią taksonomiją, nes kategorijos teikia vertę tik tada, jei komanda klasifikuoja savo darbą į jas sąžiningai ir nuosekliai.

Apibrėžiama srauto elementų savybė yra ta, kad paskirstymas tarp keturių tipų yra **nulinės sumos žaidimas**: bet kuriuo laikotarpiu egzistuoja fiksuotas inžinerijos pajėgumų kiekis, ir kiekviena valanda, praleista funkcijai, yra valanda, nepraleista skolai, rizikai ar defektų darbui. Tai nėra naujas faktas apie programinės įrangos pristatymą, kiekvienas inžinerijos vadovas jau žino, kad pajėgumai ribojami, bet dauguma organizacijų neturi nuoseklaus, sąžiningo būdo matyti tikrąjį padalijimą. Sprinto greitis skaičiuoja istorijos taškus nepriklausomai nuo tipo; sudegintas užsakymų sąrašas atrodo tapatus, ar už jo buvo naujas atsiskaitymo srautas, ar trys mėnesiai nešlovingo saugumo taisymo. Srauto elementai egzistuoja būtent tam, kad tą nematomą padalijimą padarytų matomą.

Didelėms komandoms šis matomumas keičia išteklių pokalbio pobūdį. Užuot inžinerijos vadovui pateikus nekiekybinį argumentą „mums reikia daugiau laiko techninei skolai“, srauto elementų klasifikavimas sukuria tikrą skaičių, skola sunaudojo 30 % praėjusio ketvirčio pajėgumų, apie kurį galima diskutuoti, kurį galima ginti ir sąmoningai koreguoti kartu su verslo suinteresuotaisiais asmenimis. Įmonių organizacijos, valdančios daug lygiagrečių produktų linijų, ir valdžios agentūros, derinančios naują piliečiams skirtą funkcionalumą su senos sistemos rizika, abi priklauso nuo tokio ginamo, kiekybinio kompromiso daug labiau nei nuo privataus, neformalaus jausmo, kad „praleidžiame per daug laiko priežiūrai“.

## Pagrindiniai principai

- **Kiekvienas srauto elementas priklauso lygiai vienam tipui.** Vienos klasifikacijos privertimas, o ne mišrios ar dviprasmiškos leidimas, daro taksonomiją tinkamą suvestinėms ataskaitoms.
- **Paskirstymas yra nulinės sumos, o ne sudėtinis.** Daugiau pajėgumų funkcijoms neišvengiamai reiškia mažiau pajėgumų defektams, rizikai ir skolai tuo pačiu laikotarpiu.
- **Visuotinai sveiko pasiskirstymo nėra.** Jaunas produktas augimo fazėje teisėtai turėtų krypti link funkcijų; brandi sistema, nešanti realią techninę riziką, teisėtai turėtų krypti link skolos ir rizikos darbo.
- **Be šios disciplinos skolos ir rizikos darbas lėtinai nepakankamai pranešamas.** Jis linkęs vykti tyliai, sugertas į bendras „inžinerijos užduotis“, kol srauto elementų klasifikavimas privers jį išeiti į atvirą.
- **Klasifikavimo kokybė lemia visą taksonomijos vertę.** Taksonomija, taikoma nenuosekliai ar apeinama po fakto, sukuria skaičius, kurie aktyviai klaidina, o ne informuoja.

## Rekomendacijos

### Klasifikuokite kiekvieną elementą priėmimo metu, naudodami užrašytą kiekvieno tipo apibrėžtį

Sutarkite dėl glaustos, užrašytos apibrėžties, kas jūsų konkrečiame kontekste laikoma funkcija, defektu, rizika ir skola, ir reikalaukite, kad kiekvienas naujas darbo vienetas būtų klasifikuojamas pagal tą apibrėžtį tą akimirką, kai patenka į vertės srautą, o ne jį užbaigus. Iš anksto sutarta apibrėžtis atsispiria pagundai klasifikuoti atgaline data, remiantis tuo, kaip darbas pasirodė, o tai yra būtent manipuliavimo rizika, kurią ši tema įvardija tiesiogiai žemiau.

### Pateikite srauto pasiskirstymą kaip tendenciją, o ne vieną vaizdą

Vieno laikotarpio pasiskirstymas pasako mažiau nei tendencija per keletą laikotarpių. Pastovus nuokrypis link vieno elemento tipo, funkcijos kyla, o skola ketvirtis po ketvirčio tyliai traukiasi, yra daug stipresnis signalas nei bet kurio vieno laikotarpio skaičius, ir tai paprastai yra modelis, kurį verta iškelti suinteresuotiesiems asmenims prieš tai, kai jis tampa krize, o ne po to.

### Nustatykite sąmoningą tikslinį pasiskirstymą kartu su verslo suinteresuotaisiais asmenimis, o ne tik su inžinerija

Kartu su produkto ir verslo vadovybe nuspręskite, kaip atrodo sveikas pasiskirstymas jūsų konkretaus vertės srauto dabartinei fazei, ir periodiškai peržiūrėkite tą tikslą, o ne leiskite jam pagal numatytąją tvarką nukrypti. Jaunas, augimo fazės produktas ir brandi, stabilumo fazės sistema teisėtai turi skirtingus sveikus tikslus, o pats tikslas turėtų būti deramas verslo sprendimas, o ne kažkas, ką inžinerija tyliai nusprendžia viena.

### Palyginkite srauto elementų klasifikavimą su nepriklausomais įrodymais

Periodiškai palyginkite savo srauto pasiskirstymą su metrikomis, kurios nepriklauso nuo savęs klasifikavimo: pabėgusių defektų dažniu (5.1 tema), techninės skolos matavimu (4.5 tema) ir pažeidžiamumų valdymo metrikomis (6.4 tema). Jei defektai ar pažeidžiamumai auga, o „defektų“ ir „rizikos“ srauto elementų dalys lieka nepakitusios ar traukiasi, tas neatitikimas yra aiškiausias turimas signalas, kad klasifikavimas nuklydo nuo tikrovės.

### Stebėkite būtent funkcijų gamyklos modelį

Kai srauto pasiskirstymas rodo, kad funkcijos nuosekliai sugeria beveik visus pajėgumus, ketvirtis po ketvirčio, o skolos ir rizikos darbas niekada nepakyla aukščiau simbolinės dalies, tas modelis (kartais vadinamas „funkcijų gamykla“) paprastai reiškia, kad skola ir rizika badaujama pajėgumų, o ne kad sistemai tikrai nereikia priežiūros. Šis modelis yra patogus trumpuoju laikotarpiu ir brangus vėliau, galiausiai pasirodantis kaip kokybės ar saugumo krizė, atvykstanti be jokio įspėjimo srauto pasiskirstymo diagramoje, nes pagrindinis kaupimasis niekada nebuvo matomas.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio formalaus klasifikavimo (bendras užsakymų sąrašas) | Jokios proceso pridėtinės naštos | Skolos, rizikos ir defektų darbas lieka nematomas; sunku ginti išteklių sprendimus |
| Keturių tipų srauto elementų klasifikavimas | Daro pajėgumų paskirstymą matomą ir deryboms atvirą su suinteresuotaisiais asmenimis | Reikalauja priėmimo metu drausmės ir užrašytos, sutartos apibrėžties kiekvienam tipui |
| Smulkesnis klasifikavimas (daug potipių) | Daugiau diagnostinių detalių | Daugiau klasifikavimo pastangų; daugiau skaičių paaiškinti suinteresuotiesiems asmenims |
| Klasifikavimas atgaline data | Lengviau pritaikyti, jokio išankstinio proceso pakeitimo | Labai pažeidžiamas manipuliavimo; klasifikavimas nukrypsta link to, kas atrodo geriausiai |

Pagrindinė įtampa yra **klasifikavimo disciplina prieš proceso pridėtinę naštą**. Keturių tipų taksonomija sąmoningai gryna, pakankamai gryna, kad elemento klasifikavimas užtruktų sekundes, o ne diskusiją, bet tas grubumas išlieka tik tada, jei klasifikavimo priėmimo metu pagal užrašytą apibrėžtį disciplina yra tikrai palaikoma. Išspręskite įtampą išlaikydami taksonomiją būtent tokią paprastą, keturi tipai, ne daugiau, ir investuodami bet kokį papildomą griežtumą į audito žingsnį (palyginimą su nepriklausomais įrodymais), o ne į sudėtingesnę klasifikavimo schemą, kuri nyksta esant realiai darbo apkrovai.

## Klausimai aptarti su komanda

1. **Jei suklasifikuotume viską, ką mūsų komanda pristatė praėjusį ketvirtį, kaip atrodytų tikrasis padalijimas tarp funkcijų, defektų, rizikos ir skolos ir ar tai nustebintų mūsų suinteresuotuosius asmenis?** Dauguma komandų niekada nėra sąžiningai atlikusios šio pratimo. Pabandykite su tikrais duomenimis, prieš darydami prielaidą, kad jau žinote atsakymą.

2. **Ar turime užrašytą, sutartą apibrėžtį, kas mūsų konkrečiame kontekste yra funkcija, skola ir rizika, ar klasifikavimas priklauso nuo to, kas atsitiktinai žymi bilietą?** Neformali, nenuosekli apibrėžtis sukuria skaičius, kurie atrodo tikslūs, bet iš tikrųjų nėra palyginami laikotarpis po laikotarpio.

3. **Ar mūsų srauto pasiskirstymas kada nors nuolat krypo link vieno elemento tipo niekam to sąmoningai nenusprendus?** Lėtą nuokrypį lengva praleisti laikotarpis po laikotarpio, bet jis akivaizdus, kai nubraižytas kaip tendencija. Paimkite kelių laikotarpių duomenis, jei turite, ir sąžiningai ieškokite šio modelio.

4. **Kaip atrodytų sveikas srauto pasiskirstymas mūsų produkto dabartinei fazei ir ar iš tikrųjų sutarėme dėl to tikslo su verslo suinteresuotaisiais asmenimis?** Dauguma organizacijų niekada nėra padariusios šio tikslo aiškaus, o tai reiškia, kad nėra bendro pagrindo pastebėti, kada faktinis pasiskirstymas nuo jo nukrypsta.

5. **Ar mūsų srauto pasiskirstymas atitinka nepriklausomus įrodymus, tokius kaip pabėgusių defektų dažnis ar atvirų pažeidžiamumų skaičius, ar yra neatitikimas, vertas ištyrimo?** Neatitikimas čia yra aiškiausias turimas ženklas, kad klasifikavimas nuklydo nuo to, kas darbas iš tikrųjų yra.

6. **Ar kas nors mūsų komandoje galėtų tyliai pervadinti skolos ar rizikos elementą funkcija, spaudžiant pristatymui, ir ar šiuo metu pastebėtume, jei taip padarytų?** Tai tiesiogiai pasakyta šios temos pagrindinė manipuliavimo rizika. Aptarkite, ar jūsų dabartinis procesas tai tikrai pagautų, o ne tik ar kas nors tai padarytų sąmoningai.

## Sektorių perspektyva

**Startuolis.** Formalus klasifikavimas dažnai atrodo kaip pridėtinė našta, kai visa komanda jau žino, ką kas veikia. Naudingas minimumas tokiu mastu yra tiesiog garsiai įvardyti keturias kategorijas planavimo metu, kad skolos ir rizikos darbas nebūtų tyliai nuvertinamas kiekvieną kartą, kai funkcijos terminas sukuria spaudimą, modelis, kuris blogai kaupiasi, kai auga ir kodo bazė, ir komanda.

**Maža įmonė.** Vieno pasirinktinio lauko ar žymos jūsų esamame sekimo įrankyje pakanka srauto elemento tipui užfiksuoti be jokių specialių įrankių investicijų. Nuoseklaus klasifikavimo priėmimo metu disciplina yra daug svarbesnė nei bet koks įrankių sudėtingumas.

**Didelė įmonė.** Srauto elementų klasifikavimas yra ten, kur ši sistema užsidirba savo vertę dideliu mastu, nes didelė organizacija, valdanti daug lygiagrečių vertės srautų, neturi kito patikimo, suvestinio būdo matyti, kaip pajėgumai iš tikrųjų paskirstyti tarp funkcijų, defektų, rizikos ir skolos. Investuokite į įrankiais integruotą klasifikavimą ir periodinius palyginimus su nepriklausomais įrodymais; rankinis, atsitiktinis klasifikavimas neišgyvena realaus organizacinio masto.

**Valdžios sektorius.** Srauto pasiskirstymas suteikia viešojo sektoriaus technologijų vadovui ginamą, kiekybinį atsakymą, kai klausiama, kodėl nepristatoma daugiau naujų piliečiams skirtų funkcijų, kai sąžiningas atsakymas yra tas, kad senos sistemos rizikos ir skolos našta sunaudoja tikrą, pagrįstą pajėgumų dalį. Šio kompromiso padarymas aiškiu ir derybų objektu, o ne tyliai sugertu, paprastai sukuria daugiau pasitikėjimo su priežiūros institucijomis nei nekiekybinis kreipimasis į „techninę būtinybę“.

## Pavyzdžiai

**Didelė įmonė.** Didelės mažmeninės prekybos bendrovės el. prekybos platformos komanda manė, remdamasi sprinto greičiu, kad pristato pastovią funkcijų išvestį. Pirmasis sąžiningas srauto elementų klasifikavimo pratimas nustatė, kad „funkcijos“ iš tikrųjų sudarė tik 40 % užbaigto darbo, o skola, didžioji jos dalis susijusi su senstančia atsiskaitymo sistema, sunaudojo beveik trečdalį pajėgumų, niekada neįvardyta kaip tokia jokioje ankstesnėje ataskaitoje. Šio padalijimo pateikimas produkto vadovybei, kartu su augančiu pabėgusių defektų dažniu, patvirtinusiu skolos naštą, užtikrino specialų modernizavimo biudžetą, kurio komanda nesėkmingai prašė dvejus metus naudodama tik kokybinius argumentus.

**Valdžios sektorius.** Valstijos transporto priemonių agentūros skaitmeninio licencijavimo komanda pirmą kartą suklasifikavo savo užsakymų sąrašą po to, kai viešas gedimas atkreipė dėmesį į pagrindinės sistemos stabilumą. Pratimas atskleidė, kad „rizikos“ darbas, pirmiausia saugumo taisymas, kuris buvo pakartotinai nuvertinamas dėl matomų piliečiams skirtų funkcijų, per praėjusius metus sumažėjo iki mažiau nei 5 % pajėgumų, modelis, kuris niekada nebuvo matomas standartinėse komandos ataskaitose. Agentūros vadovybė panaudojo išvadą privalomam minimaliam rizikos darbo paskirstymui ateityje nustatyti, paremtam srauto pasiskirstymo duomenimis, o ne vien bendru politikos pareiškimu.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už srauto elementų klasifikavimą yra ginamas, kiekybinis pagrindas išteklių sprendimams, kurie anksčiau buvo ginčijami kokybiškai ir dažnai pralaimėdavo tam darbui, kuris suinteresuotiesiems asmenims buvo labiausiai matomas. Aukščiau pateiktas mažmeninės prekybos pavyzdys, užtikrinantis modernizavimo biudžetą su faktiniais pajėgumų duomenimis, o ne bendru prašymu, yra modelis, kurį ši disciplina patikimai sukuria: konkretų skaičių daug sunkiau atmesti nei bendrą įspūdį, kad „mums reikia daugiau laiko priežiūrai“.

Bendra nuosavybės kaina yra maža, kai taksonomija ir jos apibrėžtys sutartos: klasifikavimas prideda sekundes priėmimui, o ne reikšmingą proceso naštą, o įrankių integravimas, reikalingas jam sekti, paprastai yra vienas pasirinktinis laukas ar žyma. Tikroji, nuolatinė kaina yra disciplina išlaikyti sąžiningą klasifikavimą spaudžiant pristatymui, todėl periodinis palyginimas su nepriklausomais įrodymais yra tiek pat svarbus, kiek ir pradinis priėmimas.

## Antišablonai ir spąstai

- **Darbo klasifikavimas atgaline data, kai rezultatas jau žinomas:** manipuliavimo vektorius, esantis šios temos širdyje. Spaudžiama pristatymo, komanda gali tyliai pažymėti skolos ar rizikos darbą kaip funkciją po fakto arba apvalinti dviprasmį elementą link to tipo, kuris geriau atrodo pasiskirstymo diagramoje, be to, kad kuris nors vienas sprendimas pats savaime atrodytų nesąžiningas. Apsauginė tvora yra klasifikavimas priėmimo metu pagal užrašytą apibrėžtį, kartu su periodiniais auditais, lyginančiais srauto pasiskirstymą su nepriklausomais įrodymais, tokiais kaip pabėgusių defektų dažnis (5.1 tema) ir pažeidžiamumų metrikos (6.4 tema), ta pati audito prieš nepriklausomus įrodymus disciplina, kurios 1.2 tema prašo su kiekviena šios knygos metrika.
- **Leisti funkcijoms nuosekliai sugerti beveik visus pajėgumus (funkcijų gamyklos modelis):** tyliai badauja skolos ir rizikos darbą, kol jis pasirodo kaip krizė.
- **Vieno laikotarpio pasiskirstymo traktavimas kaip viso paveikslo:** praleidžia lėtą, kaupiamąjį nuokrypį, kurį aiškiai atskleidžia tendencijos vaizdas.
- **Tikslinio pasiskirstymo nustatymas be verslo suinteresuotųjų asmenų:** atsisako pagrindinės sistemos vertės, bendro, išderėto kompromiso supratimo.
- **Nenuoseklios ar nedokumentuotos apibrėžties naudojimas kiekvienam tipui:** sukuria skaičius, kurie atrodo tikslūs, bet iš tikrųjų nėra palyginami laikui bėgant.
- **Pernelyg sudėtinga taksonomija su daugybe potipių:** prideda klasifikavimo pridėtinę naštą, kuri žlugdo discipliną, nepridedant proporcingo supratimo.

## Brandos modelis

- **1 lygis, Pradinis:** Darbas sekamas bendrai, be srauto elementų klasifikavimo; skolos ir rizikos darbas ataskaitose nematomas.
- **2 lygis, Plėtojimas:** Kai kurios komandos klasifikuoja srauto elementus neformaliai, bet apibrėžtys nenuoseklios, o klasifikavimas dažnai vyksta atgaline data.
- **3 lygis, Standartizavimas:** Visos komandos klasifikuoja priėmimo metu pagal bendrą, užrašytą apibrėžtį, o srauto pasiskirstymas sekamas kaip tendencija.
- **4 lygis, Valdymas:** Srauto pasiskirstymas periodiškai lyginamas su nepriklausomais įrodymais, o tikslinis pasiskirstymas nustatomas sąmoningai su verslo suinteresuotaisiais asmenimis.
- **5 lygis, Orkestravimas:** Srauto elementų duomenys tiesiogiai informuoja išteklių ir investicijų sprendimus visoje organizacijoje, o vadovybė gali nurodyti konkrečius sprendimus, priimtus todėl, kad klasifikavimas padarė anksčiau nematomą kompromisą aiškų.

## Idėjos diskusijai

1. Ką parodytų sąžiningas praėjusio ketvirčio darbo srauto elementų padalijimas ir ar tai ką nors nustebintų?
2. Ar turime užrašytą kiekvieno iš keturių srauto elementų tipų apibrėžtį, ar klasifikavimas priklauso nuo to, kas žymi darbą?
3. Ar mūsų srauto pasiskirstymas kada nors nukrypo link vieno elemento tipo be sąmoningo sprendimo už jo?
4. Su kokiais nepriklausomais įrodymais šiandien galėtume palyginti savo srauto pasiskirstymą?

## Pagrindinės išvados

- **Srauto elementas** priklauso lygiai vienam iš keturių tipų, funkcijos, defektai, rizikos ar skola, o pajėgumų paskirstymas tarp jų yra **nulinės sumos**.
- **Visuotinai sveiko pasiskirstymo nėra**; tinkamas mišinys priklauso nuo produkto fazės ir turėtų būti sąmoningas, išderėtas tikslas su verslo suinteresuotaisiais asmenimis.
- Pagrindinis šios temos manipuliavimo vektorius yra **klasifikavimas atgaline data**, tyliai pervadinant skolos ar rizikos darbą funkcija po fakto; apsauginė tvora yra klasifikavimas priėmimo metu plius periodiniai auditai pagal nepriklausomus įrodymus.
- Stebėkite būtent **funkcijų gamyklos modelį**, funkcijas, nuosekliai sugeriančias beveik visus pajėgumus, kuris badauja skolos ir rizikos darbą, kol jis pasirodo kaip krizė.
- Srauto pasiskirstymas yra vertingiausias kaip **tendencija**, o didžiausia jo nauda ateina pasidalijus juo tiesiogiai su verslo suinteresuotaisiais asmenimis.

## Šaltiniai ir papildoma literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
