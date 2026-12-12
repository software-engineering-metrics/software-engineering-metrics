# 2.6 Ciklo laikas ir jo komponentai

## Apžvalga ir motyvacija

**Ciklo laikas** (angl. cycle time) yra pakeitimo srauto laiko (2.4 tema) vidinis skaidymas į jo sudedamuosius inžinerinius etapus: kodavimo laiką, peržiūros laiką, testavimo laiką ir diegimo laiką, kartais toliau skaidomą į perėmimo laiką (kiek ilgai pakeitimas laukia, kol kas nors pradeda juo dirbti) ir aktyvų laiką (kiek ilgai užtrunka, kai kas nors jau pradeda). Kur srauto laikas duoda vieną skaičių, kiek laiko pakeitimas užtrunka nuo pradžios iki galo per visą vertės srautą, [ciklo laikas](https://en.wikipedia.org/wiki/Cycle_time) pasako, kur tas laikas iš tikrųjų nueina, kai pasiekia inžineriją, tai diagnostinis sluoksnis, kurį 2.4 tema žadėjo esant po savo suvestiniu skaičiumi.

Šis skirtumas svarbus, nes „pristatymo laikas per ilgas“ pats savaime nėra veiksmingas. Komandai, kurios pristatymo laikui dominuoja kodavimo laikas, reikia kitokios intervencijos nei komandai, kurios pristatymo laikui dominuoja trijų dienų peržiūros eilė, kuriai savo ruožtu reikia kitokios intervencijos nei komandai, praradusiai didžiąją dalį laiko dėl nepatikimo, lėto testų rinkinio. Be ciklo laiko skaidymo komandos linkusios spėlioti kliūtį, ir spėjimas pakankamai dažnai klaidingas, kad netinkamo etapo taisymas švaisto realias pastangas, o tikrasis apribojimas lieka neliestas.

Didelėms komandoms ciklo laiko skaidymas yra tai, kas paverčia visos organizacijos pristatymo laiko regresiją iš paslapties konkrečia, sprendžiama problema. Kai dešimtys komandų dalijasi bendra infrastruktūra, bendra peržiūros kliūtis ar bendras lėtas CI konvejeris gali vienodai tempti žemyn kiekvienos komandos pristatymo laiką, ir tik tarpkomandinis ciklo laiko palyginimas atskleidžia tą bendrą pagrindinę priežastį, o ne kiekviena komanda nepriklausomai spėlioja savo vietinį paaiškinimą.

## Pagrindiniai principai

- **Ciklo laikas paaiškina pristatymo laiką; jis jo nepakeičia.** Praneškite abu kartu, ciklo laiką kaip diagnostiką, o pristatymo laiką kaip suvestinę.
- **Laukimo laikas paprastai dominuoja aktyvų laiką.** Dauguma vėlavimo programinės įrangos pristatyme kyla iš eilėje stovinčio be veiksmo darbo, o ne iš aktyvių pastangų (2.5 tema aprėpia tai tiesiogiai per srauto efektyvumą).
- **Skaidykite pagal etapą, prieš siūlydami sprendimą.** Sprendimas, nukreiptas į netinkamą etapą, švaisto pastangas ir gali demoralizuoti komandą, prašomą „dirbti greičiau“, kai tikroji kliūtis buvo kitur.
- **Bendra kliūtis per daugelį komandų yra platformos investicijos galimybė,** o ne tik individualių komandų problemų serija.
- **Ciklo laiko duomenys pavaldūs toms pačioms manipuliavimo rizikoms kaip srauto laikas** (2.4 tema): stebėkite etapų ribas, kurios tyliai pasislenka, kad pagražintų skaičių.

## Rekomendacijos

### Instrumentuokite kiekvieną etapo ribą aiškiai

Suskaidykite pakeitimo kelionę į įvardytus etapus su aiškiomis, instrumentuojamomis ribomis: kodavimas (pirmasis įsipareigojimas iki atidarytos užklausos), perėmimas (atidaryta užklausa iki pirmosios peržiūros), peržiūra (pirmoji peržiūra iki patvirtinimo) ir diegimas (patvirtinimas iki gamybos). Fiksuokite laiko žymas kiekvienam perėjimui automatiškai iš versijų kontrolės ir CI/CD įvykių, o ne iš savo pačių praneštų etapų sekimo, taikydami tą patį instrumentavimo, o ne savianalizės principą iš 1.5 temos.

### Atskirkite laukimo laiką nuo aktyvaus laiko kiekviename etape

Pavyzdžiui, peržiūros metu atskirkite laiką, kurį užklausa stovi neliesta laukdama, kol peržiūrėtojas pradės (laukimo laikas), nuo laiko, kurį aktyvus peržiūros pokalbis užtrunka, kai jis prasideda (aktyvus laikas). Šis skirtumas paprastai atskleidžia, kad dominuojanti kaina yra eilė, o ne pastangos, o tai nurodo visai kitokį sprendimą (daugiau peržiūrėtojų pajėgumų, geresnis pranešimas, mažesnės peržiūrimos užklausos) nei sprendimas, nukreiptas pagreitinti pačius peržiūros pokalbius.

### Ieškokite bendros kliūties, prieš diagnozuodami komanda po komandos

Kai kelios komandos rodo tą patį etapą kaip dominuojantį vėlavimą, lėtą bendrą CI konvejerį, perkrautą bendrą peržiūros telkinį, retą bendrą išleidimo traukinį, ta bendra priežastis yra platformos lygio investicijos galimybė, o ne nesusijusių vietinių problemų serija. Agreguokite ciklo laiko duomenis per komandas būtent šiam modeliui rasti, prieš darydami prielaidą, kad kiekvienos komandos kliūtis yra unikali tai komandai.

### Naudokite ciklo laiką nustatyti realistiškus, etapui specifinius tobulinimo tikslus

Vietoj vieno tikslo „sumažinti pristatymo laiką 20 %“, kuris nesuteikia komandai jokių nuorodų, kur susitelkti, naudokite ciklo laiko skaidymą nustatyti etapui specifinį tikslą: „sumažinti medianinį peržiūros laukimo laiką nuo dviejų dienų iki keturių valandų“. Konkretų, etapui nukreiptą tikslą komandai lengviau vykdyti ir lengviau patikrinti, kad jis pasiektas tikru proceso pokyčiu, o ne nesusijusiu pasikeitimu kitur.

### Stebėkite etapo ribų manipuliavimą

Kaip ir srauto laiko pradžios bei pabaigos taškai gali nukrypti (2.4 tema), atskiros ciklo laiko etapų ribos gali pasislinkti taip, kad pagražintų konkretaus etapo skaičių be jokio tikro pagerėjimo, pavyzdžiui, žymint peržiūrą „pradėta“ tą akimirką, kai peržiūrėtojas priskiriamas, o ne kai jis iš tikrųjų pradeda skaityti pakeitimą. Periodiškai audituokite etapų ribų instrumentavimą pagal jo dokumentuotą apibrėžtį.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Stambaus detalumo ciklo laikas (du ar trys etapai) | Paprasta instrumentuoti ir paaiškinti | Gali nepakankamai tiksliai nustatyti tikrąją kliūtį, kad būtų galima veikti |
| Smulkaus detalumo ciklo laikas (daug etapų, laukimo ir aktyvaus skirstymas) | Tiksli diagnozė, veiksmingi etapui specifiniai tikslai | Daugiau instrumentavimo pastangų; daugiau skaičių prižiūrėti ir paaiškinti |
| Komanda po komandos ciklo laiko peržiūra | Pritaikyta kiekvienos komandos faktinei darbo eigai | Gali praleisti bendrą, tarpkomandinę kliūtį, besislepiančią už panašių vietinių skaičių |
| Tarpkomandinė suvestinė ciklo laiko peržiūra | Atskleidžia bendras platformos lygio kliūtis | Reikalauja standartizuotų etapų apibrėžčių visose komandose, kad būtų prasminga |

Pagrindinė įtampa yra **diagnostinis tikslumas prieš instrumentavimo kainą**. Smulkesnis ciklo laiko sekimas duoda veiksmingesnę diagnozę, bet kainuoja daugiau sukurti ir prižiūrėti ir prideda daugiau skaičių, kuriuos komanda turi suprasti ir kuriais pasitikėti. Išspręskite įtampą pradėdami nuo stambaus (kodavimas, peržiūra, diegimas) ir pridėdami smulkesnius skirstymus, laukimas prieš aktyvus laikas konkrečiame etape, tik kai tas etapas patvirtinamas kaip tikra, pasikartojanti kliūtis, vertas papildomos instrumentavimo investicijos.

## Klausimai aptarti su komanda

1. **Jei pristatymo laikas šiandien regresuotų, ar galėtume per valandą pasakyti, kuris konkretus etapas buvo atsakingas, naudodami duomenis, o ne spėjimus?** Tai pagrindinis testas, ar jūsų ciklo laiko instrumentavimas tikrai tarnauja savo diagnostiniam tikslui. Jei sąžiningas atsakymas yra ne, verta užpildyti tą spragą prieš kitą regresiją.

2. **Kiek dominuojančios kliūties etapo vėlavimo yra laukimo laikas, o kiek aktyvus laikas?** Dauguma komandų daro prielaidą, kad aktyvios pastangos yra apribojimas, prieš tai patikrindamos, nors eilė paprastai yra didesnė kaina. Paimkite faktinį savo lėčiausio etapo padalijimą ir pažiūrėkite, ar prielaida galioja.

3. **Ar kelios komandos dalijasi tuo pačiu dominuojančios kliūties etapu, o tai rodo platformos, o ne komandos lygio sprendimą?** Agreguokite savo ciklo laiko duomenis per komandas ir aiškiai ieškokite šio modelio, prieš darydami prielaidą, kad kiekvienos komandos lėtumas kyla vietoje.

4. **Ar nustatėme etapui specifinius tobulinimo tikslus, ar tik vieną bendrą pristatymo laiko tikslą be nuorodų, kur susitelkti?** Neaiškus tikslas palieka komandą spėlioti, kur investuoti pastangas; etapui specifinis to nedaro. Patikrinkite dabartinius savo tikslus pagal šį skirtumą.

5. **Ar kuri nors ciklo laiko etapo riba mūsų instrumentavime laikui bėgant nukrypo nuo savo dokumentuotos apibrėžties?** Etapų ribos pavaldžios tam pačiam apibrėžties nuokrypiui kaip pats srauto laikas (2.4 tema). Audituokite neseniai atliktų etapų perėjimo įvykių pavyzdį pagal užrašytą apibrėžtį.

6. **Kaip peržiūrų kupina kultūra, palyginti su pasitikėjimu grįsta kultūra, skirtingai atsispindi mūsų ciklo laiko duomenyse?** Komanda su labai kruopščia, daugiaraunde peržiūra rodys ilgesnį peržiūros etapo laiką nei komanda, pasitikinti vieno patvirtinimo sujungimais; aptarkite, ar jūsų dabartinė pusiausvyra atspindi sąmoningą pasirinkimą, ar netyrinėtą numatytąjį variantą.

## Sektorių perspektyva

**Startuolis.** Ciklo laikui paprastai dominuoja kodavimo laikas, o ne peržiūros ar diegimo etapai, tiesiog todėl, kad procesas minimalus. Komandai augant už saujelės inžinierių ribų, pradėkite stebėti būtent peržiūros laukimo laiką, nes tai paprastai pirmasis etapas, kuris sulėtėja, kai daugiau žmonių darbą reikia praleisti per mažiau turimų peržiūrėtojų.

**Maža įmonė.** Pagrindinė versijų kontrolės platformos analitika paprastai atskleidžia pakankamai etapų lygio laiko (laikas iki pirmosios peržiūros, laikas iki sujungimo) be pasirinktinio instrumentavimo. Pirmiausia susitelkite į peržiūros etapą, nes tai dažniausia ankstyva kliūtis ir lengviausia ištaisoma nedideliu proceso pakeitimu, pavyzdžiui, peržiūrėtojų rotacija.

**Didelė įmonė.** Bendros kliūtys per dešimtis komandų yra dažnos ir didelės svertinės galios jas rasti: viena perkrauta bendra CI eilė ar privalomas centrinis peržiūros žingsnis gali tyliai apmokestinti pristatymo laiką visoje organizacijoje. Investuokite būtent į tarpkomandinį ciklo laiko agregavimą šioms bendroms kliūtims išryškinti, o ne palikite kiekvieną komandą diagnozuoti nepriklausomai.

**Valdžios sektorius.** Ciklo laiko duomenys yra stiprus, konkretus įrankis procesų modernizavimui pagrįsti skeptiškiems suinteresuotiesiems asmenims, nes „peržiūros laukimo laikas vidutiniškai yra keturios dienos dėl vieno užsikimšusio patvirtinimo vaidmens“ yra daug įtikinamesnis, konkretesnis investicijų pagrindimas nei abstraktus teiginys „mūsų procesas lėtas“.

## Pavyzdžiai

**Didelė įmonė.** Debesų infrastruktūros bendrovės inžinerijos vadovybė pastebėjo, kad pristatymo laikas ilgėja beveik visose komandose vienu metu. Tarpkomandinis ciklo laiko agregavimas atskleidė, kad peržiūros laukimo laikas, o ne aktyvus peržiūros laikas, buvo dominuojanti ir bendra priežastis: maža, centralizuota saugumo peržiūros komanda tapo kliūtimi, nes komandų, reikalaujančių jų patvirtinimo, skaičius augo greičiau nei pati komanda. Platesnio saugumo sertifikuotų peržiūrėtojų telkinio išplėtimas ir mokymas, o ne individualių komandų prašymas kažkaip greičiau koduoti ar testuoti, išsprendė bendrą kliūtį ir per vieną ketvirtį sugrąžino pristatymo laiką žemyn visoje organizacijoje.

**Valdžios sektorius.** Valstijos vyriausybės skaitmeninių paslaugų komanda buvo spaudžiama sumažinti pristatymo laiką ir iš pradžių atsakė prašydama inžinierių dirbti greičiau, natūralus, bet galiausiai nenaudingas instinktas. Ciklo laiko skaidymas parodė, kad aktyvus kodavimo laikas metai iš metų vos pasikeitė; beveik visa regresija kilo iš augančios eilės privalomame architektūros peržiūros etape, įvestame prieš aštuoniolika mėnesių kaip atitikties priemonė. Komanda perprojektavo tą peržiūrą į lengvesnį, rizikos lygiais pagrįstą procesą mažos rizikos pakeitimams, gerokai sumažindama peržiūros laukimo laiką ir išsaugodama pilną peržiūros griežtumą tikrai didelės rizikos pakeitimams.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už ciklo laiko skaidymą yra tikslinė, veiksminga investicija: organizacija, tiksliai žinanti, kuris etapas yra kliūtis, gali taisyti tą konkretų etapą, o ne skleisti pastangas plonai per visą procesą tikintis, kad kas nors padės. Aukščiau pateiktas saugumo peržiūros pavyzdys yra tipiškas: tiksliai nukreiptas sprendimas, vieno konkrečiai užsikimšusio ištekliaus išplėtimas, išsprendė visos organizacijos problemą daug pigiau nei būtų išsprendusi plati, nefokusuota iniciatyva „pagreitinkite pristatymą“.

Bendra nuosavybės kaina yra instrumentavimo pastangos patikimai fiksuoti etapų lygio laiko žymas ir nuolatinė disciplina periodiškai audituoti etapų ribas dėl nuokrypio. Ta kaina verta, nes alternatyva, kliūčių spėliojimas ir netinkamo etapo taisymas, laikui bėgant švaisto daug daugiau inžinerinių pastangų nei kainuoja pats instrumentavimas.

## Antišablonai ir spąstai

- **Reagavimas į pristatymo laiko regresiją be ciklo laiko diagnozės:** dažnai veda prie netinkamo etapo taisymo.
- **Prielaida, kad aktyvios pastangos, o ne laukimo laikas, yra dominuojanti kaina:** paprastai klaidinga; eilė dominuoja daugumoje tikrų pristatymo konvejerių (2.5 tema).
- **Bendros, tarpkomandinės kliūties praleidimas peržiūrint ciklo laiką tik komanda po komandos:** palieka neatrastą didelės svertinės galios platformos sprendimą.
- **Neaiškaus bendro pristatymo laiko tikslo nustatymas be etapui specifinių nuorodų:** palieka komandas spėlioti, kur susitelkti pastangas.
- **Etapų ribų apibrėžties nuokrypis:** pagražina konkretaus etapo skaičių be tikro pagerėjimo.
- **Visų galimų smulkių etapų instrumentavimas, nepatvirtinus, kad bent vienas iš jų yra tikra kliūtis:** švaisto instrumentavimo pastangas detalėms, kurios dar neinformuoja jokio sprendimo.

## Brandos modelis

- **1 lygis, Pradinis:** Ciklo laikas visai neskaidomas; komandos spėlioja kliūtis, kai pristatymo laikas regresuoja.
- **2 lygis, Plėtojimas:** Kai kurios komandos seka stambaus detalumo etapų laiką neformaliai, bet nėra nuoseklaus instrumentavimo ar tarpkomandinio palyginimo.
- **3 lygis, Standartizavimas:** Etapų ribos nuosekliai instrumentuojamos visoje organizacijoje, su laukimo laiku, atskirtu nuo aktyvaus laiko dominuojančių kliūčių etapuose.
- **4 lygis, Valdymas:** Tarpkomandinis ciklo laiko agregavimas aktyviai išryškina bendras kliūtis; etapui specifiniai tobulinimo tikslai pakeičia neaiškius bendrus pristatymo laiko tikslus.
- **5 lygis, Orkestravimas:** Ciklo laiko duomenys tiesiogiai lemia platformos investicijų prioritetus, o organizacija gali nurodyti konkrečius, tikslinius sprendimus, išplėstą peržiūros telkinį, greitesnį bendrą konvejerį, kurie išmatuojamai pagerino pristatymo laiką daugelyje komandų vienu metu.

## Idėjos diskusijai

1. Kuris yra mūsų dabartinis dominuojantis kliūties etapas ir kiek esame tikri dėl to atsakymo?
2. Kiek to kliūties etapo laiko yra laukimo laikas, palyginti su aktyviu laiku?
3. Ar kuri nors iš mūsų komandų dalijasi ta pačia kliūtimi, o tai rodo platformos lygio sprendimą?
4. Kada paskutinį kartą nustatėme etapui specifinį, o ne bendrą pristatymo tobulinimo tikslą?
5. Ar etapo ribos apibrėžtis mūsų įrankiuose kada nors pasikeitė be dokumentacijos?

## Pagrindinės išvados

- Ciklo laikas **skaido srauto laiką** į inžinerijos etapus, kodavimą, peržiūrą, testavimą, diegimą, ir yra diagnostinis sluoksnis po tuo suvestiniu skaičiumi.
- Atskirkite **laukimo laiką nuo aktyvaus laiko** kiekviename etape; eilė paprastai dominuoja aktyvias pastangas (2.5 tema).
- Ieškokite **bendrų kliūčių per komandas**, prieš darydami prielaidą, kad sulėtėjimas būdingas komandai; bendra priežastis dažnai yra platformos investicijos galimybė.
- Nustatykite **etapui specifinius tobulinimo tikslus**, o ne neaiškius bendrus tikslus, kad komandos tiksliai žinotų, kur susitelkti.
- Etapų ribos pavaldžios tai pačiai **apibrėžties nuokrypio** rizikai kaip pats srauto laikas; audituokite jas periodiškai.
- 2.7 tema pateikia pagrindinę matematiką, Little dėsnį, kodėl nebaigtas darbas ir ciklo laikas juda kartu.

## Šaltiniai ir papildoma literatūra

- *The Principles of Product Development Flow*, autorius Donald G. Reinertsen (eilių teorija ir partijų dydžio samprotavimai, esantys ciklo laiko analizės pagrindu).
- *Actionable Agile Metrics for Predictability*, autorius Daniel S. Vacanti (ciklo laiko ir srautu grįstas matavimas programinės įrangos pristatymui).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (pristatymo laikas ir jo ryšys su pristatymo veikla).
- *The Goal*, autorius Eliyahu M. Goldratt (apribojimų teorija ir principas rasti ir taisyti tikrąją kliūtį, o ne optimizuoti visur).
