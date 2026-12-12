# 3.6 Efektyvumas ir srautas: gilus darbas ir pertraukimai

## Apžvalga ir motyvacija

**Efektyvumas ir srautas** (angl. Efficiency and flow), paskutinė SPACE dimensija (3.1 tema), matuoja trinties nebuvimą ir gebėjimą išlaikyti nepertraukiamą, susitelkusį darbą. Ši dimensija yra ties riba tarp 2 dalies pristatymo srauto metrikų (2.5 temos srauto efektyvumas matuoja, kaip darbas juda per komandos sistemą) ir kažko asmeniškesnio: individualios pažintinės giluminio, susitelkusio inžinerinio darbo patirties ir to, kaip dažnai ta patirtis suskaidoma pertraukimų. Programinės įrangos inžinerija, labiau nei dauguma žinių darbo, priklauso nuo didelio konteksto kiekio laikymo darbinėje atmintyje vienu metu, todėl ji neįprastai pažeidžiama pertraukimo kainos.

Tyrimai apie šią kainą yra nuoseklūs ir blaivinantys: persitelkimas po pertraukimo giliam, sudėtingam darbui trunka ne sekundes, jis įprastai užtrunka daug minučių, kartais beveik pusvalandį, kol visiškai atstatoma [darbinė atmintis](https://en.wikipedia.org/wiki/Working_memory), kurią inžinierius laikė prieš pertraukimą. Inžinierius, kurio diena suskaidyta į penkiolikos minučių blokus susitikimų, pranešimų ir konteksto perjungimų, gali rodyti daug aktyvumo (3.4 tema), atlikdamas gerokai mažiau tikrai sunkaus darbo nei tas pats inžinierius turėdamas dvi apsaugotas, nepertraukiamas valandas. Ši dimensija egzistuoja būtent tam, kad padarytų tą nematomą kainą matomą.

Didelėms komandoms pertraukimų kaina struktūriškai kaupiasi: daugiau susitikimų, daugiau tarpkomandinio koordinavimo pridėtinių sąnaudų, daugiau Slack kanalų ir pranešimų, daugiau proceso patikros taškų, kurie visi atskirai atrodo pagrįsti, bet kartu stipriai suskaido dieną. Įmonių ir valdžios organizacijos su savo sunkesnio valdymo ir koordinavimo poreikiais ypač linkusios į šį skaidymąsi, o ši dimensija suteikia vadovybei konkretų būdą jį išmatuoti ir nuo jo apsiginti, o ne traktuoti „susitelkimo laiką“ kaip neaiškų kultūrinį siekį, kurio niekas iš tikrųjų neapsaugo.

## Pagrindiniai principai

- **Konteksto perjungimas turi tikrą, išmatuojamą kainą, o ne tik juntamą.** Persitelkimas po pertraukimo įprastai užtrunka daug minučių, o ne sekundes.
- **Susitikimų apkrova ir pertraukimų dažnis yra išmatuojami, o ne tik anekdotiški.** Kalendoriaus ir įrankių duomenys gali išryškinti abu tiesiogiai.
- **Apsaugotas, nepertraukiamas laikas yra retas išteklius, kurį reikia sąmoningai ginti,** o ne toks, kuris išlieka pagal numatytuosius nustatymus organizacijai augant.
- **Ši dimensija dažnai paaiškina spragą tarp aktyvumo ir veiklos rezultatų** (3.3 ir 3.4 temos): didelis aktyvumas su mažais veiklos rezultatais kartais atsekamas iki suskaidytų, pertraukimų pilnų dienų.
- **Individualūs susitelkimo poreikių skirtumai yra tikri,** o ši dimensija turėtų informuoti komandos normas, o ne primesti griežtą, vienodą tvarkaraštį visiems.

## Rekomendacijos

### Matuokite susitikimų apkrovą ir skaidymą tiesiogiai iš kalendoriaus duomenų

Apskaičiuokite dviejų valandų ar ilgesnių nepertraukiamų blokų, prieinamų tipinės savaitės inžinieriui, skaičių ir trukmę, naudodami kalendoriaus duomenis. Šis vienas skaičius, kartais vadinamas **susitelkimo laiku** (angl. focus time) ar **kūrėjo laiku** (angl. maker time), yra tiesioginis, instrumentuojamas šios dimensijos tarpininkas, ir įprasta rasti, kad nominaliai visu etatu dirbantis inžinierius tipinę savaitę turi beveik jokių tokių blokų, kai susitikimai įskaičiuoti, išvada, kuri dažniausiai labiau nustebina vadovybę nei pačius inžinierius.

### Sekite pertraukimų dažnį iš įrankių duomenų, kur įmanoma

Pranešimų kiekį, gaunamų žinučių dažnį darbo valandomis ir konteksto perjungimų tarp užduočių dažnį galima apytiksliai nustatyti iš esamų bendradarbiavimo įrankių. Naudokite šiuos duomenis suvestine, komandos lygiu, laikydamiesi to paties principo kaip aktyvumo duomenims (3.4 tema): niekada kaip individualaus stebėjimo mechanizmo, visada kaip komandos lygio signalo, ar organizacijos koordinavimo pridėtinės sąnaudos išaugo už ribos, saugančios tikrą susitelkimą.

### Apsaugokite aiškius susitelkimo laiko blokus kaip komandos ar organizacijos normą

Veiksmingiausia intervencija, į kurią nurodo ši dimensija, yra paprasta ir pigi: paskirkite konkrečius, apsaugotus laiko blokus, dažniausiai rytą ar popietę konkrečiomis dienomis, per kuriuos susitikimai pagal numatytuosius nustatymus neplanuojami. Tam reikia organizacinio pritarimo už vienos komandos kontrolės ribų, nes susitikimai dažnai planuojami per komandų ribas, bet kur įgyvendinama nuosekliai, tai viena didžiausios grąžos, mažiausios kainos intervencijų visoje šioje knygoje.

### Susiekite srauto duomenis su aktyvumo ir veiklos rezultatų spraga

Kai komanda rodo didelį aktyvumą (3.4 tema), bet plokščius ar krentančius veiklos rezultatus (3.3 tema), patikrinkite srauto ir pertraukimų duomenis, prieš darydami prielaidą, kad spraga atspindi individualaus ar komandos gebėjimų problemą. Stipriai suskaidytas tvarkaraštis gali sukelti būtent tokį modelį: daug matomo judesio, mažai tikrai sunkaus atlikto darbo, nes sunkiam darbui būtent reikia nuolatinio susitelkimo, kurį skaidymas sunaikina.

### Gerbkite individualius skirtumus, o ne primeskite vieną griežtą tvarkaraštį

Ne kiekvienam inžinieriui reikia tapačių susitelkimo laiko modelių ar jis geriausiai su jais dirba; kai kurie tikrai geriausiai mąsto trumpesniais pliūpsniais, kiti reikalauja ilgų, nepertraukiamų tarpų. Naudokite šios dimensijos duomenis komandos lygio normoms ir numatytiesiems nustatymams informuoti, apsaugotiems blokams, iš kurių galima pasitraukti, o ne privalomiems, o ne vienam vykdomam tvarkaraščiui, kuris daro prielaidą apie vienodus visų poreikius.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokios susitelkimo laiko apsaugos | Maksimalus planavimo lankstumas susitikimams | Suskaidytos dienos mažina pajėgumus tikrai sunkiam darbui |
| Komandos lygio apsaugoti susitelkimo blokai | Maža kaina, didelė grąža, tiesiogiai gina gilų darbą | Reikia koordinavimo pritarimo už vienos komandos ribų |
| Visos organizacijos laikotarpiai be susitikimų | Stipriausia apsauga, sunkiausia suardyti | Reikia plataus organizacinio įsipareigojimo ir gali atrodyti griežta vaidmenims, kuriems reikia daugiau koordinavimo |
| Individualus savanoriškas susitelkimo planavimas | Gerbia individualius darbo stiliaus skirtumus | Silpnesnė numatytoji apsauga; lengva suardyti dėl planavimo spaudimo |

Pagrindinė įtampa yra **koordinavimo poreikis prieš susitelkimo apsaugą**. Didelės organizacijos tikrai reikalauja susitikimų ir tarpkomandinio koordinavimo, kad veiktų, ir tas poreikis tiesiogiai traukia prieš nepertraukiamą laiką, kurio reikia giliam inžineriniam darbui. Išspręskite įtampą ne pašalindami koordinavimo, bet padarydami susitelkimo laiką aiškia, apsaugota numatytąja reikšme, o ne tuo, kas atsitiktinai lieka, kai patenkinama kiekviena susitikimo užklausa, traktuodami susitelkimo apsaugą kaip išteklių, kurį reikia sąmoningai ginti, o ne kaip likutį.

## Klausimai aptarti su komanda

1. **Kiek nepertraukiamų dviejų valandų blokų tipinis mūsų komandos inžinierius iš tikrųjų turi per savaitę, išmatuota iš tikrų kalendoriaus duomenų?** Dauguma komandų niekada to netikrino tiesiogiai, o atsakymas, kai išmatuojamas, paprastai mažesnis, nei kas nors būtų atspėjęs vien iš įspūdžio.

2. **Ar kada nors matėme spragą tarp aktyvumo ir veiklos rezultatų, kurią galėtų paaiškinti srauto duomenys?** Pažvelkite į laikotarpį, kai komanda atrodė užimta, bet nepateikė tikrai sunkaus darbo, ir patikrinkite, ar susitikimų apkrova ar skaidymas galėtų paaiškinti spragą.

3. **Ko reikėtų, kad nustatytume apsaugotą, nuo susitikimų laisvą susitelkimo bloką savo komandai ir kas šiandien stoja skersai kelio?** Įvardykite konkrečią kliūtį, tarpkomandinius planavimo įpročius, vadovybės lūkestį dėl nuolatinio prieinamumo, ir aptarkite, ar ji iš tikrųjų tokia fiksuota, kaip atrodo.

4. **Ar gerbiame individualius susitelkimo poreikių skirtumus, ar mūsų dabartinis tvarkaraštis daro prielaidą, kad visi dirba vienodai?** Paklauskite komandos narių tiesiogiai, kaip jie iš tikrųjų mieliau struktūruoja susitelkusį darbą, o ne darykite prielaidą apie vieną visiems tinkantį modelį.

5. **Kaip pasikeitė mūsų susitikimų apkrova per pastaruosius metus ir ar kas nors pastebėjo tendenciją prieš šį aptarimą?** Skaidymasis dažnai įsivyrauja palaipsniui, po vieną pagrįstai atrodantį pasikartojantį susitikimą, ir retai yra vieno sąmoningo sprendimo rezultatas.

6. **Jei apsaugotume dvi pilnas popietes per savaitę giliam darbui visoje organizacijoje, kam turėtume pasakyti ne ir ar tai būtų to verta?** Šis konkretus kompromiso klausimas išstumia koordinavimo ir susitelkimo įtampą į atvirą erdvę, užuot palikęs ją kaip abstraktų siekį.

## Sektorių perspektyva

**Startuolis.** Susitikimų apkrova paprastai natūraliai maža su maža komanda, o rizika vietoj to yra konteksto perjungimas, kurį sukelia daugelio skrybėlių dėvėjimas vienu metu, o ne konkrečiai suplanuoti susitikimai. Saugokite susitelkimo laiką sąmoningai net mažu mastu, nes įprotį lengviau nustatyti anksti nei vėliau pritaikyti.

**Maža įmonė.** Paprasta, neformali norma, pavyzdžiui, jokių vidinių susitikimų iki vidurdienio, gali pasiekti didžiąją dalį šios dimensijos naudos be kalendoriaus analitikos įrankių. Šiuo mastu disciplina svarbesnė už matavimą.

**Didelė įmonė.** Susitikimų apkrova ir tarpkomandinio koordinavimo pridėtinės sąnaudos čia prastai skalėjasi, o skaidymasis dažnai įsiskverbia per daugybę atskirai pagrįstų pasikartojančių susitikimų, į kuriuos niekas nežiūrėjo suvestine. Matuokite susitelkimo laiko prieinamumą tiesiogiai naudodami kalendoriaus duomenis visoje organizacijoje ir traktuokite apsaugotus susitelkimo blokus kaip visos organizacijos politiką, o ne komanda po komandos pasirinkimą, kurį nustelbia tarpkomandiniai planavimo įpročiai.

**Valdžios sektorius.** Sunkūs valdymo ir koordinavimo reikalavimai, įprasti viešojo sektoriaus organizacijose, daro šią dimensiją ypač svarbią apsaugoti sąmoningai, nes natūrali trauka link daugiau proceso ir daugiau peržiūros susitikimų yra stipri. Aiškiai pateikite susitelkimo laiko apsaugą kaip produktyvumo investiciją, kai pagrindžiate atvejį suinteresuotiesiems asmenims, kurie gali matyti susitikimų mažinimą kaip priežiūros mažinimą, o ne tikro inžinerinio pajėgumo apsaugą.

## Pavyzdžiai

**Didelė įmonė.** Finansinių technologijų bendrovės inžinerijos vadovybė pastebėjo nuolatinę spragą tarp įsipareigojimų aktyvumo ir komandos gebėjimo pristatyti tikrai sudėtingas funkcijas pagal grafiką. Kalendoriaus analizė nustatė, kad medianinis inžinierius turėjo mažiau nei tris valandas nepertraukiamų dviejų valandų blokų per savaitę, suskaidytų per pasikartojančių būsenos susitikimų tvarkaraštį, kurių daugelis buvo pridėti laipsniškai per dvejus metus be vieno sprendimo pridėti tokią bendrą susitikimų apkrovą. Bendrovė įvedė dvi privalomas, visos organizacijos popietes be susitikimų per savaitę, o tolesnė apklausa ir pristatymo metrikų peržiūra po šešių mėnesių parodė ir pagerėjusius pasitenkinimo balus, ir išmatuojamą ciklo laiko (2.6 tema) sumažėjimą būtent sudėtingoms, kelių dienų funkcijoms.

**Valdžios sektorius.** Federalinės agentūros inžinerijos komanda, veikianti pagal sunkius valdymo reikalavimus, nustatė, kad inžinieriai praleidžia beveik 40 % savo darbo valandų būsenos ir atitikties peržiūros susitikimuose, remiantis kalendoriaus auditu, atliktu po to, kai keli inžinieriai išreiškė rūpestį išėjimo pokalbiuose. Užuot pašalinusi valdymo reikalavimus, kurie tarnavo tikriems priežiūros tikslams, komanda sujungė perteklinius būsenos susitikimus į vieną savaitinę peržiūrą ir perkėlė įprastas atitikties patikras į asinchroninę dokumentų peržiūrą vietoj gyvų susitikimų, sumažindama susitikimų apkrovą beveik perpus išsaugodama pagrindinę priežiūros funkciją, o vėlesni apklausos duomenys parodė reikšmingą pranešamo susitelkimo laiko pagerėjimą.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už susitelkimo laiko apsaugą yra neproporcinga jos kainai: aukščiau pateiktas finansinių technologijų pavyzdys rodo išmatuojamą pristatymo pagerėjimą dėl pakeitimo, kuris kainavo tik planavimo discipliną, dvi popietės be susitikimų per savaitę. Kadangi gilus, sudėtingas darbas priklauso būtent nuo nuolatinio, nepertraukiamo dėmesio, net kuklus tikro susitelkimo laiko prieinamumo padidėjimas gali duoti neproporcingą organizacijos pajėgumo sunkiausiam, didžiausios vertės darbui pagerėjimą.

Bendra nuosavybės kaina yra beveik visiškai organizacinė disciplina, o ne įrankių investicijos: kalendoriaus duomenys paprastai jau prieinami, o pati intervencija, konkrečių blokų apsauga, nieko nekainuoja įgyvendinti, be noro pasakyti ne planuojant susitikimus jų metu. Pagrindinė nuolatinė kaina yra apsaugoto laiko gynimas nuo laipsniško erozijos, kai neišvengiamai atsiranda nauji koordinavimo poreikiai.

## Antišablonai ir spąstai

- **Suskaidytų dienų traktavimas kaip neišvengiamos masto kainos:** jos kaupiasi laipsniškai ir retai yra vieno sąmoningo sprendimo rezultatas, todėl lengva palikti jas nesprendžiamas.
- **Didelio aktyvumo painiojimas su dideliais veiklos rezultatais netikrinant srauto duomenų:** suskaidytas tvarkaraštis gali sukelti būtent šį klaidinantį modelį.
- **Vieno, griežto susitelkimo laiko tvarkaraščio primetimas visiems:** ignoruoja tikrus individualius skirtumus, kaip žmonės geriausiai dirba.
- **Pertraukimų ar pranešimų duomenų naudojimas kaip individualaus stebėjimo:** kartoja būtent tą piktnaudžiavimo riziką, nuo kurios 3.4 tema įspėja dėl aktyvumo duomenų.
- **Apsaugoto susitelkimo laiko laipsniškas erozavimas per išimtis:** ta pati erozijos rizika, nuo kurios 2.5 tema įspėja dėl WIP ribų, pritaikyta susitelkimo laiko apsaugai.
- **Valdymo ar koordinavimo reikalavimų pridėjimas niekada nematuojant jų kaupiamosios susitikimų apkrovos kainos:** skaidymasis įsiskverbia po vieną pagrįstai atrodantį papildymą.

## Brandos modelis

- **1 lygis, Pradinis:** Susitelkimo laikas ir pertraukimų kaina nematuojami ir neapsaugomi; susitikimų apkrova auga niekam nesekant jos kaupiamojo poveikio.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras neformalus skaidymosi suvokimas, bet kalendoriaus duomenys neanalizuojami ir formaliai nenustatytas apsaugotas laikas.
- **3 lygis, Standartizavimas:** Susitelkimo laiko prieinamumas matuojamas iš kalendoriaus duomenų, o apsaugoti, nuo susitikimų laisvi blokai nustatyti kaip komandos ar organizacijos norma.
- **4 lygis, Valdymas:** Srauto duomenys aktyviai koreliuojami su aktyvumo ir veiklos rezultatų spragomis skaidymosi sukeltam nepakankamam veikimui diagnozuoti, o apsaugotas laikas stebimas dėl erozijos.
- **5 lygis, Orkestravimas:** Organizacija traktuoja susitelkimo laiko apsaugą kaip pirmaeilę produktyvumo investiciją, gali nurodyti konkrečius pristatymo ir pasitenkinimo pagerėjimus, atsektus iki jos, ir proaktyviai gina ją nuo laipsniško, didėjančio spaudimo, kuris kitaip ją erozuotų.

## Idėjos diskusijai

1. Kiek tikrai nepertraukiamų valandų kiekvienas iš mūsų turėjo praėjusią savaitę?
2. Ar mūsų susitikimų apkrova augo laipsniškai, niekam to sąmoningai nesprendžiant?
3. Kur neseniai pasirodžiusi aktyvumo ir veiklos rezultatų spraga iš tikrųjų gali būti srauto problema?
4. Kurį vieną pasikartojantį susitikimą pirmą nutrauktume, jei būtume paprašyti sumažinti skaidymąsi?
5. Kiek mums iš tikrųjų kainuotų nustatyti dvi apsaugotas, nuo susitikimų laisvas popietes per savaitę?

## Pagrindinės išvados

- Efektyvumas ir srautas matuoja **trinties nebuvimą** ir gebėjimą išlaikyti **nepertraukiamą, susitelkusį darbą**, nuo kurio programinės įrangos inžinerija priklauso neįprastai stipriai.
- **Konteksto perjungimas turi tikrą, išmatuojamą kainą**, dažnai daug minučių persitelkimui, o ne sekundes.
- Matuokite **susitelkimo laiko prieinamumą tiesiogiai iš kalendoriaus duomenų**; rezultatas paprastai nustebina vadovybę.
- Ši dimensija dažnai **paaiškina spragą tarp aktyvumo ir veiklos rezultatų**, kuri kitaip būtų klaidingai diagnozuota.
- **Apsaugoti susitelkimo laiko blokai** yra pigi, didelės grąžos intervencija, bet jiems reikia sąmoningos gynybos nuo laipsniško erozijos.

## Šaltiniai ir papildoma literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, „The SPACE of Developer Productivity“, *ACM Queue* (2021).
- *Deep Work: Rules for Focused Success in a Distracted World*, autorius Cal Newport (konteksto perjungimo kaina ir apsaugoto susitelkimo laiko vertė).
- *Peopleware: Productive Projects and Teams*, autoriai Tom DeMarco ir Timothy Lister (pertraukimų kaina ir aplinkų, saugančių susitelkimą, dizainas).
- Mark, Gloria, Daniela Gudith, and Ulrich Klocke, „The Cost of Interrupted Work: More Speed and Stress“ (2008): empirinis tyrimas apie atsigavimo po pertraukimo laiką.
