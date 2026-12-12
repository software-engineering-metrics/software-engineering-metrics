# 6.3 Budėjimo, pajėgumų ir operacinės apkrovos metrikos

## Apžvalga ir motyvacija

Patikimumas, kurį pristatė 6.1 tema, ir incidentų reagavimas, kurį matavo 6.2 tema, abu priklauso nuo žmogiškosios sistemos, kurią tiesiogiai matuoja ši tema: budėjimo grafiko, inžinierių, nešiojančių iškvietimo įrenginį ir reaguojančių, kai kas nors sugenda, ir infrastruktūros pajėgumo, lemiančio, kiek apkrovos sistema gali sugerti, kol pradeda gesti. Organizacija gali turėti puikius SLO, gerai suprojektuotus klaidų biudžetus ir tikrai nekaltinančią incidentų kultūrą ir vis tiek išdeginti savo budinčius inžinierius per netvarią apkrovą, kuri galiausiai pablogina patį patikimumą, kurį tos kitos praktikos buvo sukurtos apsaugoti.

Ši tema traktuoja operacinę apkrovą kaip atskirą metrikų šeimą, tiesiogiai susijusią su 3.2 temos gerovės ir [perdegimo](https://en.wikipedia.org/wiki/Occupational_burnout) matavimu, bet specifinę ypatingam, aštriam iškvietimo įrenginio nešiojimo stresui: pertrauktam miegui, psichologinei kainai būti budinčiam net kai nieko nenutinka, ir kaupiamai dažnos, prastai paskirstytos incidentų apkrovos naštai. Organizacija, kuri kruopščiai matuoja savo sistemų patikimumą, niekada nematuodama žmonių, išlaikančių tas sistemas patikimas, tvarumo, matuoja tik pusę vaizdo, ir nematuojama pusė linkusi galiausiai iškilti kaip kadrų kaita, pablogėjusi incidentų reagavimo kokybė dėl išsekusių reaguotojų, arba abu.

Didelėms komandoms budėjimo ir pajėgumų metrikos atskleidžia apkrovos balansavimo problemas, atspindinčias 3.5 temos žinių koncentracijos rūpesčius: nedidelis inžinierių skaičius sugeria neproporcingą iškvietimų dalį, dažnai patyrusiausi žmonės būtent todėl, kad jie gali greičiausiai išspręsti incidentus, o tai vienu metu sukuria ir perdegimo, ir autobuso faktoriaus riziką. Įmonių ir valdžios organizacijos, eksploatuojančios visą parą veikiančias kritines paslaugas, priklauso nuo šios temos metrikų, kad komplektuotų budėjimo grafikus tvariai, o ne atrastų tikrąją kainą tik per kadrų kaitą.

## Pagrindiniai principai

- **Budėjimo apkrova yra išmatuojamas, valdomas išteklius**, o ne neišvengiama, neribota našta, kurią inžinieriai tiesiog turi sugerti.
- **Iškvietimų dažnis ir iškvietimų pasiskirstymas abu svarbūs.** Visos komandos vidurkis gali slėpti didelę koncentraciją ant nedidelio skaičiaus asmenų.
- **Pertraukimas budint turi kainą net kai joks incidentas iš tikrųjų nevyksta**, psichologinį svorį būti pasiekiamam ir atsakingam.
- **Pajėgumų planavimas ir budėjimo apkrova susiję.** Nepakankamai aprūpinta infrastruktūra generuoja daugiau iškvietimų, tiesiogiai didindama budėjimo naštą.
- **Tvari budėjimo sistema saugo patį patikimumą**, nes išsekę reaguotojai priima lėtesnius, klaidų labiau linkusius sprendimus per incidentus.

## Rekomendacijos

### Sekite iškvietimų dažnį ir pasiskirstymą, o ne tik komandos vidurkį

Matuokite, kiek iškvietimų gauna kiekvienas atskiras budintis inžinierius, o ne tik visos komandos vidurkį, kuris gali slėpti didelę koncentraciją. Panašiai kaip 3.5 temos autobuso faktoriaus ir 2.9 temos peržiūrėtojų apkrovos rūpesčiai, budėjimo apkrova dažnai koncentruojasi ant nedidelio skaičiaus patyrusių žmonių, kurie gali greičiausiai išspręsti incidentus, būtent tas modelis, kuris sukuria ir perdegimo riziką, ir pavojingą vieno gedimo tašką. Sąmoningai perbalansuokite grafikus, kai atsiranda ši koncentracija.

### Matuokite psichologinę budėjimo kainą, ne tik aktyvų incidentų laiką

Budėjimas turi realią kainą net pamainos su nuliu faktinių iškvietimų metu: sumažėjusią miego kokybę nuo laukimo galimo pertraukimo, suvaržytą asmeninę veiklą ir žemo lygio stresą dėl nuolatinės atsakomybės. Kur įmanoma, fiksuokite tai per apklausos duomenis (3.7 tema) konkrečiai apie budėjimo patirtį, atskirai nuo bendro pasitenkinimo, nes komanda gali pranešti pagrįstą bendrą pasitenkinimą, kol budėjimas konkrečiai tyliai ardo gerovę.

### Nustatykite aiškias tvaraus budėjimo dažnio ribas

Nustatykite didžiausią pagrįstą dažnį, kaip dažnai bet kuris asmuo turėtų budėti, paprastai ne daugiau kaip vieną savaitę iš keturių ar penkių, ir sekite faktinį grafiko dažnį pagal tą ribą. Grafikas, kuris techniškai turi pakankamai žmonių sąraše, bet faktiškai remiasi dviem ar trimis iš jų dėl įgūdžių spragų ar prieinamumo apribojimų, iš tikrųjų nesilaiko ribos, nesvarbu, ką rodo nominalus grafikas.

### Susiekite pajėgumų planavimą tiesiogiai su budėjimo apkrova

Nepakankamai aprūpinta infrastruktūra, nepakankamas rezervas srauto šuoliams, netinkama automatinio skalavimo konfigūracija, pagal apibrėžimą generuoja daugiau iškvietimų, tiesiogiai didindama budėjimo naštą. Sekite infrastruktūros pajėgumo panaudojimą ir koreliuokite jį su iškvietimų dažniu: paslauga, kuri reguliariai veikia arti savo pajėgumo lubų ir generuoja neproporcingą iškvietimų dalį, yra tiesioginis, kiekybiškai įvertinamas argumentas pajėgumų investicijai, o ne tik neaiškus operacinis skundas.

### Naudokite budėjimo metrikas personalo ir samdos sprendimams informuoti, o ne individualiam vertinimui

Agreguokite budėjimo apkrovos duomenis komandos lygiu, kad pagrįstumėte papildomų etatų atvejį, geresnius įrankius klaidingai teigiamų iškvietimų mažinimui ar architektūrinę investiciją, mažinančią tikrų incidentų dažnį. Laikydamiesi šios knygos nuoseklių nurodymų bet kuriai metrikai, tiesiogiai liečiančiai asmenis (1.2 tema, 3.4 tema), niekada nenaudokite individualių iškvietimų reagavimo metrikų vertinti konkretaus inžinieriaus veiklos rezultatų; tikslas yra tvarus personalo komplektavimas ir sistemos dizainas, o ne individualus taškų skaičiavimas.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio formalaus budėjimo apkrovos sekimo | Jokių pridėtinių pastangų | Perdegimo rizika ir autobuso faktoriaus koncentracija lieka nematomos, kol iškyla kaip kadrų kaita |
| Tik komandos vidutinis iškvietimų dažnis | Paprasta apskaičiuoti | Slepia didelę individualią koncentraciją |
| Individualaus lygio iškvietimų pasiskirstymo sekimas | Tiesiogiai atskleidžia koncentraciją ir perdegimo riziką | Reikia atidumo naudoti tik agreguotai, niekada individualiam vertinimui |
| Pajėgumų investicija iškvietimų apimčiai šaltinyje mažinti | Sprendžia pagrindinę priežastį, tvariai mažina naštą | Reikalauja pradinės infrastruktūros investicijos |

Pagrindinė įtampa yra **susitaikymas prieš investiciją**. Lengva traktuoti didelę iškvietimų apimtį kaip tiesiog neišvengiamą patikimos paslaugos eksploatavimo kainą ir prašyti budinčių inžinierių ją sugerti, bet tas susitaikymas galiausiai kainuoja organizacijai per kadrų kaitą ir pablogėjusią incidentų reagavimo kokybę dėl išsekusių reaguotojų. Išspręskite įtampą traktuodami padidėjusią budėjimo apkrovą kaip signalą, reikalaujantį tikros investicijos, pajėgumų pagerinimų, geresnio perspėjimo klaidingai teigiamiems sumažinti, išplėsto grafiko komplektavimo, o ne neišvengiamos naštos, kurią tiesiog reikia kęsti neribotą laiką.

## Klausimai aptarti su komanda

1. **Koks yra mūsų faktinis iškvietimų pasiskirstymas tarp grafike dalyvaujančių asmenų, ne tik komandos vidurkis?** Paimkite tikrus, individualaus lygio duomenis; pagrįstai atrodantis komandos vidurkis gali slėpti vieną ar du žmones, sugeriančius dramatiškai neproporcingą dalį.

2. **Ar kada nors matavome psichologinę budėjimo kainą atskirai nuo bendro pasitenkinimo?** Jei ne, aptarkite, ar speciali, trumpa apklausos klausimas konkrečiai apie budėjimo patirtį atskleistų kažką, ko jūsų bendra pasitenkinimo apklausa (3.2 tema) šiuo metu nepastebi.

3. **Ar mūsų nominalus budėjimo grafikas atspindi tikrovę, ar jis faktiškai remiasi tik dviem ar trimis žmonėmis dėl įgūdžių spragų ar prieinamumo?** Būkite sąžiningi dėl to; grafikas, išvardijantis aštuonis vardus, bet faktiškai priklausantis nuo dviejų, nesilaiko jokios pagrįstos tvarumo ribos.

4. **Kuri iš mūsų paslaugų generuoja neproporcingą iškvietimų dalį, palyginti su savo pajėgumo rezervu, ir ar papildoma infrastruktūros investicija tiesiogiai sumažintų tą apkrovą?** Aiškiai palyginkite iškvietimų dažnį su pajėgumo panaudojimo duomenimis, kad sukurtumėte šį atvejį su tikrais įrodymais.

5. **Ar budėjimo apkrovos duomenys kada nors buvo naudoti, net neformaliai, individualios veiklos vertinimui, o ne personalo ir architektūros sprendimams informuoti?** Tai rizikuoja ta pačia individualaus vertinimo spąstų rūšimi, nuo kurios 3.4 tema įspėja dėl aktyvumo duomenų, čia pritaikyta operacinei apkrovai.

6. **Kiek mums kainuotų prarasti savo dažniausiai iškviečiamą budintį inžinierių dėl perdegimo ar išėjimo ir kaip tai lyginasi su grafiko perbalansavimo ar pagrindinių priežasčių taisymų investavimo dabar kaina?** Šis konkretus palyginimas dažnai sukuria stipresnį atvejį iniciatyviai investicijai nei vien abstraktus kreipimasis į tvarumą.

## Sektorių perspektyva

**Startuolis.** Budėjimas dažnai neformalus ir iš būtinybės sukoncentruotas ant steigėjų ar mažos ankstyvos inžinerijos komandos. Rizika yra normalizuoti netvarų tempą anksti, kol sąmoningas grafiko dizainas dar niekada nebuvo svarstytas, o tai tampa daug sunkiau pakeisti, kai tai tampa numatytu lūkesčiu vėliau prisijungiantiems naujiems darbuotojams.

**Maža įmonė.** Paprastas, aiškus grafikas su aiškia tvarumo riba (pavyzdžiui, ne daugiau kaip viena savaitė iš keturių) pasiekiamas net be specialių budėjimo įrankių. Pagrindinė disciplina yra tiesiog padaryti grafiką ir jo teisingumą matomą ir aiškų, o ne palikti jį kaip neformalų, neišsakytą susitarimą.

**Didelė įmonė.** Iškvietimų pasiskirstymo koncentracija ir su ja susijusios perdegimo ir autobuso faktoriaus rizikos čia prastai skalėjasi, nes daugiau paslaugų ir daugiau sudėtingumo paprastai reiškia daugiau galimų iškvietimų, o kompetencijos koncentracija didina problemą. Investuokite į individualaus lygio apkrovos sekimą (naudojamą tik agreguotai personalo sprendimams), pajėgumų investicijas iškvietimų apimčiai šaltinyje mažinti ir sąmoningą grafikų perbalansavimą.

**Valdžios sektorius.** Kritinė viešoji infrastruktūra dažnai reikalauja visą parą veikiančio budėjimo su tikromis pasekmėmis, jei reagavimas vėluoja, o tai didina ir tvaraus komplektavimo svarbą, ir sunkumą jį pasiekti esant tipiniams viešojo sektoriaus etatų apribojimams. Naudokite budėjimo apkrovos duomenis aiškiai ir tiesiogiai pagrįsti personalo prašymus, įrėmindami tvarų budėjimo pajėgumą kaip tiesioginį, kiekybiškai įvertinamą patikimumo reikalavimą, o ne savanorišką personalo pageidavimą.

## Pavyzdžiai

**Didelė įmonė.** Debesų infrastruktūros bendrovė, pirmą kartą ištraukusi individualaus lygio iškvietimų duomenis, nustatė, kad du vyresnieji inžinieriai iš penkiolikos žmonių budėjimo grafiko asmeniškai apdorojo daugiau nei 60 % visų iškvietimų per ankstesnius metus, ir todėl, kad jie greičiausiai sprendė sudėtingus incidentus, ir todėl, kad kiti grafiko nariai buvo išmokę neformaliai jiems nusileisti, o ne patys bandyti spręsti. Abu inžinieriai pranešė apie reikšmingus perdegimo simptomus bendrovės gerovės apklausoje (3.2 tema), vadovybei anksčiau nesusiejus to apklausos signalo su konkrečiais, kiekybiškai įvertinamais budėjimo koncentracijos duomenimis. Sąmoningos perbalansavimo pastangos, įskaitant tikslinius mokymus pasitikėjimui sprendžiant kurti platesniame grafike ir formalią ribą, kiek iš eilės einančių iškvietimų vienam asmeniui galima priskirti, sumažino tų dviejų inžinierių dalį iki mažiau nei 25 % per šešis mėnesius, su atitinkamu jų pranešamos gerovės pagerėjimu.

**Valdžios sektorius.** Regioninės vandens įmonės budinti inžinerijos komanda veikė su nominaliu keturių asmenų grafiku kritinės infrastruktūros stebėsenai, bet pajėgumų panaudojimo duomenys atskleidė, kad viena konkreti senstanti siurblinė, nuolat veikianti arti savo operacinių lubų, generavo beveik pusę visų iškvietimų visame grafike. Pajėgumų atnaujinimas toje vienoje siurblinėje, finansuotas naudojant iškvietimų dažnio ir pajėgumo koreliaciją kaip konkretų paremiantį įrodymą biudžeto prašyme, sumažino bendrą visos organizacijos iškvietimų apimtį maždaug 40 % per kitus metus, parodydamas, kad budėjimo našta iš esmės buvo užmaskuota pajėgumų problema, o ne vien personalo ar proceso problema.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąmoningą budėjimo ir pajėgumų apkrovos valdymą yra išvengta kadrų kaita ir išvengtas patikimumo pablogėjimas dėl išsekusių reaguotojų, priimančių lėtesnius, klaidų labiau linkusius sprendimus. Aukščiau pateiktas debesų infrastruktūros pavyzdys tiesiogiai rodo kaupiamą riziką: nevaldoma koncentracija sukūrė vienalaikę perdegimo ir autobuso faktoriaus ekspoziciją, kurią paprastos, duomenimis pagrįstos perbalansavimo pastangos išsprendė už kuklią kainą, palyginti su rizika prarasti bet kurį vyresnįjį inžinierių dėl išėjimo.

Bendra nuosavybės kaina apima instrumentavimą individualaus lygio iškvietimų pasiskirstymui sekti (naudojamą atsargiai, tik agreguotai) ir, kur nurodyta, tikrą pajėgumų investiciją iškvietimų apimčiai šaltinyje mažinti. Vandens įmonės pavyzdys rodo, kad ši investicija gali tiesiogiai ir išmatuojamai atsipirkti, nes viena, gerai nukreipta pajėgumų korekcija reikšmingai sumažino visos organizacijos operacinę naštą.

## Antišablonai ir spąstai

- **Tik komandos lygio vidutinio iškvietimų skaičiaus sekimas:** slepia didelę individualią koncentraciją, varančią ir perdegimo, ir autobuso faktoriaus riziką.
- **Nominalaus budėjimo grafiko traktavimas kaip atspindinčio tikrovę:** grafikas, faktiškai priklausantis nuo dviejų ar trijų žmonių, netvarus nepaisant to, kiek vardų išvardyta.
- **Individualių iškvietimų reagavimo duomenų naudojimas veiklos vertinimui:** pakartoja individualaus vertinimo spąstus, nuo kurių ši knyga visur įspėja, čia pritaikytus operacinei apkrovai.
- **Didelės iškvietimų apimties priėmimas kaip neišvengiamos patikimumo kainos, o ne pajėgumų tyrimas kaip pagrindinės priežasties:** praleidžia dažnai prieinamą, tiesioginį taisymą.
- **Niekada nesiejant budėjimo apkrovos duomenų su gerovės apklausos duomenimis:** praleidžia progą nustatyti ir veikti pagal kaupiamą perdegimo riziką, kol ji dar nepasirodė kaip kadrų kaita.
- **Psichologinės budėjimo kainos ignoravimas su nuliu faktinių iškvietimų:** nuvertina tikrąją grafiko naštą.

## Brandos modelis

- **1 lygis, Pradinis:** Budėjimo apkrova visai nesekama arba sekama tik kaip visos komandos vidurkis, slepiantis individualią koncentraciją.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikri individualaus lygio iškvietimų duomenys, bet jie nesusieti su gerovės apklausos duomenimis ar pajėgumų investicijų sprendimais.
- **3 lygis, Standartizavimas:** Individualaus lygio iškvietimų pasiskirstymas ir pajėgumų panaudojimo koreliacija sekami nuosekliai, su aiškiomis tvarumo ribomis grafiko dažniui.
- **4 lygis, Valdymas:** Budėjimo apkrovos duomenys aktyviai naudojami pajėgumų investicijoms ir grafikų perbalansavimui skatinti, aiškiai susieti su gerovės apklausos signalais.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius, išmatuojamus operacinės apkrovos ir gerovės pagerėjimus iš tikslinių pajėgumų investicijų ir grafiko perprojektavimo, o tvarus budėjimo komplektavimas yra įprastas, gerai pagrįstas etatų ir infrastruktūros planavimo įvestis.

## Idėjos diskusijai

1. Kaip dabar atrodo mūsų faktinis, individualaus lygio iškvietimų pasiskirstymas?
2. Ar mūsų nominalus grafikas atspindi, kas iš tikrųjų išsprendžia daugumą incidentų?
3. Kuri viena pajėgumų investicija labiausiai sumažintų dabartinę mūsų iškvietimų apimtį?
4. Ar kada nors susiejome budėjimo apkrovos duomenis su gerovės apklausos signalais?
5. Kiek mums kainuotų prarasti dažniausiai iškviečiamą inžinierių dėl perdegimo?

## Pagrindinės išvados

- Budėjimo apkrova yra **išmatuojamas, valdomas išteklius**; sekite individualaus lygio pasiskirstymą, ne tik komandos vidurkį, kuris gali slėpti didelę koncentraciją.
- Budėjimas turi **psichologinę kainą net su nuliu faktinių iškvietimų**; matuokite tai atskirai nuo bendro pasitenkinimo.
- **Pajėgumų planavimas ir budėjimo apkrova tiesiogiai susiję**; nepakankamai aprūpinta infrastruktūra generuoja daugiau iškvietimų ir daugiau naštos.
- Naudokite budėjimo duomenis **personalo ir pajėgumų sprendimams**, niekada individualiam veiklos vertinimui.
- Tvari budėjimo sistema **saugo patį patikimumą**, nes išsekę reaguotojai priima lėtesnius, klaidų labiau linkusius sprendimus.

## Šaltiniai ir papildoma literatūra

- *Site Reliability Engineering: How Google Runs Production Systems*, redaktoriai Betsy Beyer, Chris Jones, Jennifer Petoff ir Niall Richard Murphy (budėjimo praktika ir tvari operacinė apkrova).
- *The Site Reliability Workbook*, redaktoriai Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara ir Stephen Thorne (praktinės budėjimo grafiko kūrimo rekomendacijos).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, autoriai Christina Maslach ir Michael P. Leiter (organizacinės perdegimo priežastys ir intervencijos, taikomos budėjimo stresui).
- *Seeking SRE: Conversations About Running Production Systems at Scale*, redaktorius David N. Blank-Edelman (praktikų perspektyvos apie tvarią operacijų praktiką).
