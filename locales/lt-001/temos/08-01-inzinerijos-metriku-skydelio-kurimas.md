# 8.1 Inžinerijos metrikų skydelio kūrimas

## Apžvalga ir motyvacija

Kiekviena šioje knygoje aprėpta metrika galiausiai turi gyventi kažkur, kur tikri žmonės iš tikrųjų žiūri, o prastai suprojektuotas [skydelis](https://en.wikipedia.org/wiki/Dashboard_(business)) gali sugriauti kruopštų kiekvienos ankstesnės temos darbą: sąžiningos, gerai valdomos, apsauginėmis tvoromis suporuotos metrikos, pateiktos nesąžiningai, netvarkingai ar ne tai auditorijai, sukuria būtent tą painiavą ir nepasitikėjimą, kurių ši knyga siekė išvengti. Ši tema yra apie konkretų skydelių kūrimo amatą: pasirinkti, ką rodyti kam, sąžiningai tai vizualizuoti ir struktūrizuoti visą artefaktą taip, kad jis iš tikrųjų būtų naudojamas sprendimams priimti, o ne ignoruojamas ar, dar blogiau, neteisingai suprantamas.

Pagrindinė disciplina, kurią rekomenduoja ši tema, yra auditorijai specifinis dizainas. Skydelis, sukurtas atskiros inžinerijos komandos kasdieniam susirinkimui, reikalauja kitokių metrikų, kitokio detalumo ir kitokio vizualinio tankio nei sukurtas ketvirtinei vadovų peržiūrai, o vienas, visiems tinkantis skydelis, bandantis aptarnauti abi auditorijas, dažniausiai neaptarnauja nė vienos gerai. Ši tema traktuoja skydelių kūrimą kaip tikrą dizaino discipliną, o ne tik ataskaitų teikimo papildinį, visur remdamasi 1.6 temos statistinio sąžiningumo principais: kiekvienas vizualizacijos pasirinkimas arba padeda, arba trukdo skaitytojo gebėjimui padaryti teisingą išvadą iš duomenų.

Didelėms komandoms skydelių dizainas yra ta vieta, kur daugelis šios knygos atskirų metrikų lygio apsauginių tvorų arba išgyvena praktikoje, arba pasimeta. Įmonių organizacijoms, valdančioms dešimtis komandų skydelių, reikia nuoseklumo be griežtumo, bendrų standartų, kurie vis tiek leidžia patenkinti kiekvienos auditorijos specifinius poreikius; valdžios organizacijoms, kurių skydeliai gali sulaukti visuomenės dėmesio ar tarnauti kaip priežiūros ataskaitų pagrindas, reikia, kad šios temos rekomenduojami sąžiningos vizualizacijos standartai būtų taikomi ypatingu griežtumu, nes išorinio peržiūrėtojo atrastas klaidinantis grafikas daro žalą patikimumui gerokai už konkrečios susijusios metrikos ribų.

## Pagrindiniai principai

- **Kurkite konkrečiai auditorijai ir sprendimui, o ne visapusiškam aprėpimui.** Skydelis, bandantis aptarnauti visus, dažniausiai neaptarnauja nieko gerai.
- **Kiekvienas vizualizacijos pasirinkimas arba padeda, arba aktyviai klaidina.** Griežtai taikykite 1.6 temos statistinį sąžiningumą: tikra tendencija, sąžiningos ašys, matomas netikrumas.
- **Mažiau, gerai parinktų metrikų nugali visapusį aprėpimą.** Šios knygos pagrindinis principas nuo 1.1 temos taikomas tiesiogiai skydelių dizainui.
- **Skydeliui reikia savininko ir peržiūros ritmo**, kaip ir bet kuriai kitai valdomai metrikai (1.4 tema), kitaip jis nyksta į neprižiūrimą, nepatikimą artefaktą.
- **Apsauginių tvorų poros priklauso tame pačiame vaizde.** Niekada neatskirkite skatinamos metrikos nuo jos apsauginės tvoros į skirtingus skydelius ar skirtingas dalis.

## Rekomendacijos

### Kurkite skirtingus skydelius skirtingoms auditorijoms ir sprendimams

Kurkite atskirus, konkrečiam tikslui skirtus vaizdus, o ne vieną skydelį, aptarnaujantį kiekvieną auditoriją: komandos lygio operacinį skydelį (kasdienis ar savaitinis ritmas, detalios pristatymo ir kokybės metrikos paties komandos naudojimui), vadovų skydelį (mėnesinis ar ketvirtinis ritmas, rezultatų svertas pagal 7.4 temą, mažiau metrikų, daugiau konteksto) ir, kur svarbu, išorinį skydelį (klientams, priežiūros institucijoms ar visuomenei, kruopščiai valdomą pagal 1.4 temos pasekmėmis skaliuojamą griežtumą). Kiekvienas aptarnauja skirtingą sprendimą ir turėtų būti sukurtas būtent tam sprendimui, o ne kaip vieno pagrindinio skydelio filtruotas vaizdas.

### Taikykite sąžiningos vizualizacijos standartus nuosekliai

Laikykitės 1.6 temos statistinio sąžiningumo principų kaip griežtų dizaino reikalavimų, o ne neprivalomo šlifavimo: pradėkite reikšmių ašis nuo nulio, nebent dokumentuota, matoma išimtis, rodykite tendenciją laike, o ne vieną momentinį vaizdą, naudokite medianas ir procentilius, o ne vidurkius, kai duomenys asimetriški, ir anotuokite kontekstą (diegimus, incidentus, organizacinius pokyčius), kad skaitytojas galėtų atskirti tikrą poslinkį nuo triukšmo. Venkite konkrečių grafikų manipuliacijų, kurias tiesiogiai įvardijo 1.6 tema: dvigubų ašių, implikuojančių klaidingą koreliaciją, specialiai parinktų datų intervalų ir 3D efektų, iškreipiančių proporcijas.

### Niekada neatskirkite metrikos nuo jos suporuotos apsauginės tvoros skirtinguose vaizduose

Laikydamiesi 1.2 temos apsauginių tvorų poravimo principo kaip griežtos skydelio dizaino taisyklės: diegimų dažnis ir pakeitimų nesėkmių dažnis (2.10 tema) priklauso tame pačiame vaizde, visada matomi kartu, niekada nesuskaidyti tarp „greičio“ skydelio ir atskiro „kokybės“ skydelio, kuriuos skirtingos auditorijos gali žiūrėti izoliuotai. Tai nėra smulkus išdėstymo pageidavimas; metrikos atskyrimas nuo jos apsauginės tvoros skirtinguose skydeliuose atkuria būtent tą paskatų ekspozicijos riziką, nuo kurios įspėja 1.2 tema, net jei abu skaičiai techniškai sekami kažkur.

### Priskirkite kiekvienam skydeliui vardinį savininką ir peržiūros ritmą

Taikykite 1.4 temos valdymo discipliną tiesiogiai pačiam skydelio artefaktui, o ne tik atskiroms jo rodomoms metrikoms: paskirkite savininką, atsakingą už skydelio tolesnį tikslumą ir tinkamumą, ir nustatykite peržiūros ritmą, kuriuo metrikos pridedamos, atsisakoma ar persvarstomos. Skydelis be savininko nyksta tiksliai taip, kaip neturinti savininko metrika (1.4 tema), kaupdamas pasenusias plyteles, kurių niekas neturi įgaliojimų ar atsakomybės apkarpyti.

### Įtraukite aiškų, matomą pareiškimą, kam skydelis nėra skirtas

Laikydamiesi 1.1 temos diagnostinio ir vertinamojo skirtumo, nurodykite tiesiogiai ir matomai bet kuriame skydelyje, kurio metrikos galėtų būti neteisingai panaudotos individualiam vertinimui, tiksliai, kam skydelis nėra skirtas: „šios metrikos aprašo komandos ir sistemos sveikatą; jos nenaudojamos individualiuose veiklos vertinimuose“. Šis aiškus pareiškimas, taikomas ypač bet kuriam skydeliui, turinčiam aktyvumo duomenų (3.4 tema) ar budėjimo apkrovos duomenų (6.3 tema), yra mažas dizaino pasirinkimas su neproporcingai dideliu poveikiu užkertant kelią būtent tam vertinamajam nuslinkimui, nuo kurio ši knyga įspėja visur.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Vienas, visapusiškas skydelis visoms auditorijoms | Paprasta sukurti ir prižiūrėti vieną artefaktą | Neaptarnauja nė vienos konkrečios auditorijos gerai; slegia vienus, nepakankamas kitiems |
| Auditorijai specifiniai skydeliai | Kiekvienas gerai aptarnauja savo faktinį sprendimą | Daugiau artefaktų kurti, prižiūrėti ir išlaikyti nuoseklius |
| Visapusis metrikų aprėpimas kiekviename vaizde | Niekas nepraleidžiama | Skydelių nuovargis; paslepia metrikas, kurios iš tikrųjų svarbios tos auditorijos sprendimui |
| Minimali, sprendimų vedama metrikų atranka kiekvienam skydeliui | Sutelkta, veiksminga, lengviau pasitikima | Reikalauja sąmoningos atrankos disciplinos ir rizikuoja ką nors svarbaus praleisti |

Pagrindinė įtampa yra **visapusiškumas prieš susitelkimą**, 1.1 temos pagrindinė įtampa, pritaikyta konkrečiai skydelių dizainui. Visapusis skydelis jaučiasi saugesnis, nieko nepraleista, bet jis dažniausiai aptarnauja savo faktinę auditoriją prasčiau nei sutelktas, sukurtas būtent aplink sprendimus, kuriuos ta auditorija turi priimti. Išspręskite įtampą kurdami kelis, konkrečiam tikslui skirtus skydelius, o ne vieną visapusį, priimdami kuklias papildomas kelių sutelktų artefaktų priežiūros išlaidas mainais į tai, kad kiekvienas iš tikrųjų būtų naudingas savo numatytai auditorijai.

## Klausimai aptarti su komanda

1. **Ar mūsų dabartinis skydelis bando aptarnauti kelias auditorijas vienu metu ir jei taip, ką jis iš tikrųjų gerai aptarnauja?** Peržiūrėkite savo esamą skydelį ir nustatykite jo faktinę pagrindinę auditoriją, palyginti su numatyta; neatitikimas čia dažnas ir verta jį įvardyti tiesiogiai.

2. **Ar kuris nors mūsų skydelis atskiria skatinamą metriką nuo jos suporuotos apsauginės tvoros į skirtingus vaizdus?** Audituokite savo dabartinius skydelius konkrečiai dėl šio modelio, kaip pradžią patikrindami kiekvieną 2 dalies DORA metriką ir jų poras.

3. **Ar mūsų skydelio vizualizacijos išlaikytų 1.6 temos sąžiningos vizualizacijos standartus: ašys nuo nulio, tendencija, o ne momentinis vaizdas, medianos, o ne vidurkiai asimetriškiems duomenims?** Peržiūrėkite savo faktinius dabartinius grafikus pagal šį kontrolinį sąrašą tiesiogiai.

4. **Ar kiekvienas mūsų prižiūrimas skydelis turi vardinį savininką ir peržiūros ritmą, ar kai kurie tiesiog egzistuoja be nieko, atsakingo už jų tikslumo ir tinkamumo išlaikymą?** Jei kuriam nors skydeliui trūksta vardinio savininko, tą spragą verta uždaryti nedelsiant, nes neturintis savininko skydelis nyksta tiksliai taip, kaip neturinti savininko metrika.

5. **Ar kuris nors skydelis, kurio metrikos galėtų būti neteisingai panaudotos individualiam vertinimui, aiškiai nurodo, kam jis nėra skirtas?** Patikrinkite bet kurį skydelį su aktyvumo ar budėjimo apkrovos duomenimis konkrečiai dėl šio aiškaus pareiškimo.

6. **Jei šiandien perprojektuotume savo skydelius nuo nulio, auditorija po auditorijos, pradėdami nuo sprendimo, kurį kiekviena auditorija turi priimti, kiek skirtingai atrodytų rezultatas nuo to, kas dabar egzistuoja?** Šis minties eksperimentas dažnai atskleidžia, kiek skydelio struktūros susikaupė iš inercijos, o ne sąmoningo dizaino.

## Sektorių perspektyva

**Startuolis.** Vienas, paprastas skydelis tokiu mastu paprastai tinkamas, nes visa komanda ir vadovybė dažnai yra ta pati maža žmonių grupė, priimanti daugiausia tuos pačius sprendimus. Sutelkite dėmesį į sąžiningos vizualizacijos standartus ir aiškų „ne vertinimui“ pareiškimą net mažu mastu, nes šiuos įpročius daug lengviau įsitvirtinti anksti nei pritaikyti vėliau.

**Maža įmonė.** Dauguma paruoštų įrankių teikia pagrįstus numatytuosius skydelius; pagrindinė disciplina yra sumažinti juos iki kelių metrikų, kurios iš tikrųjų informuoja tikrą jūsų konkretaus verslo sprendimą, o ne rodyti kiekvieną metriką, kurią įrankis atsitiktinai apskaičiuoja pagal numatytuosius nustatymus.

**Didelė įmonė.** Nuoseklumas be griežtumo yra pagrindinis iššūkis čia: dešimčių komandų skydeliams reikia pakankamai bendro standarto (sąžiningos vizualizacijos taisyklių, apsauginių tvorų poravimo, savininko disciplinos), kad būtų patikimi ir palyginami, kartu leidžiant kiekvienos komandos specifiniams operaciniams poreikiams formuoti savo vaizdą. Investuokite į bendrą skydelių dizaino standartą, įgyvendinamą per valdymą (1.4 tema), o ne griežtą, visiems tinkantį šabloną ar visiškai nestruktūrizuotus, nenuoseklius vietinius skydelius.

**Valdžios sektorius.** Skydeliams, susiduriantiems su išoriniu ar priežiūros patikrinimu, reikia ypatingo griežtumo sąžiningoje vizualizacijoje ir aiškioje valdymo dokumentacijoje, nes išorinio peržiūrėtojo atrastas klaidinantis grafikas daro žalą institucijos patikimumui gerokai už konkrečios susijusios metrikos ribų. Taikykite aukščiausią šios temos rekomendacijų standartą bet kuriam išoriniam skydeliui konkrečiai.

## Pavyzdžiai

**Didelė įmonė.** Logistikos technologijų bendrovė metų metus išlaikė vieną „inžinerijos sveikatos“ skydelį, kurį žiūrėjo ir atskiros inžinerijos komandos, ir vadovų komanda, su daugiau nei keturiasdešimčia plytelių, apimančių viską nuo individualių įkėlimų skaičių iki ketvirtinių verslo rezultatų. Nė viena auditorija nerado jo tikrai naudingu: inžinieriai ignoravo verslo rezultatų plyteles kaip nesusijusias su kasdieniu darbu, o vadovai buvo priblokšti detalių pristatymo metrikų be konteksto interpretacijai. Padalijus jį į sutelktą, šešių plytelių komandos operacinį skydelį ir atskirą, aštuonių plytelių vadovų skydelį, abu laikantis šios temos apsauginių tvorų poravimo ir sąžiningos vizualizacijos standartų, įsitraukimas išmatuojamai išaugo ir, svarbiausia, vadovai pirmą kartą pranešė galintys paaiškinti, ką skaičiai reiškia, kai jų pačių vadovybė jų klausia.

**Valdžios sektorius.** Valstijos vyriausybės viešąjį skaitmeninių paslaugų skydelį viešai sukritikavo už grafiką, rodantį „vidutinį“ apdorojimo laiką su sutrumpinta y ašimi, vizualiai išpūtusia kuklų pagerėjimą, 1.6 temos sąžiningos vizualizacijos standartų pažeidimą, kurį pastebėjo ir apie kurį pranešė išorinis technologijų žurnalistas. Agentūros perprojektuotas skydelis, sukurtas aiškiai pagal šios temos standartus, ašys nuo nulio, mediana, o ne vidurkis dešiniosios asimetrijos apdorojimo laiko duomenims, ir aiškiai anotuotas kontekstas bet kuriam reikšmingam pokyčiui, buvo konkrečiai pagirtas tolesniame straipsnyje kaip skaidraus viešojo sektoriaus duomenų pateikimo modelis, tiesiogiai atkūręs patikimumą, kurį ankstesnis klaidinantis grafikas buvo pakenkęs.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąmoningai, auditorijai specifiškai, sąžiningai suprojektuotus skydelius yra tikras naudojimas ir tikras pasitikėjimas: aukščiau pateiktas logistikos bendrovės pavyzdys rodo tiesioginę prastai suprojektuoto vieno skydelio kainą, mažą abiejų numatytų auditorijų įsitraukimą, ir tiesioginę perprojektavimo naudą, išmatuojamai didesnį įsitraukimą, kai tik kiekviena auditorija gavo vaizdą, iš tikrųjų sukurtą jos pačios sprendimams.

Bendra nuosavybės kaina yra kelių, konkrečiam tikslui skirtų skydelių, o ne vieno visapusio artefakto, kūrimo ir priežiūros pastangos, plius nuolatinė valdymo disciplina (vardinė nuosavybė, peržiūros ritmas), kurią rekomenduoja ši tema. Ta kaina kukli, palyginti su rizika, kad skydelis liks nenaudojamas ar, dar blogiau, aktyviai klaidins savo auditoriją ir pakenks patikimumui, kaip konkrečiai rodo aukščiau pateiktas valdžios sektoriaus pavyzdys.

## Antišablonai ir spąstai

- **Vienas skydelis, bandantis aptarnauti kiekvieną auditoriją:** dažniausiai neaptarnauja nieko gerai.
- **Skatinamos metrikos atskyrimas nuo jos apsauginės tvoros skirtinguose vaizduose:** atkuria paskatų ekspozicijos riziką, nuo kurios įspėja 1.2 tema.
- **Nesąžiningi vizualizacijos pasirinkimai:** sutrumpintos ašys, specialiai parinkti datų intervalai ir dvigubos ašys visi klaidina skaitytojus, kartais su tikromis reputacinėmis pasekmėmis.
- **Jokio vardinio savininko ar peržiūros ritmo pačiam skydeliui:** artefaktas nyksta tiksliai taip, kaip neturinti savininko metrika.
- **Jokio aiškaus pareiškimo, kam skydelis nėra skirtas:** kviečia vertinamąjį nuslinkimą, nuo kurio ši knyga įspėja visur.
- **Visapusis plytelių aprėpimas vietoj sutelktos, sprendimų vedamos atrankos:** sukuria skydelių nuovargį ir paslepia tai, kas iš tikrųjų svarbu.

## Brandos modelis

- **1 lygis, Pradinis:** Vienas, neatrinktas skydelis, jei toks apskritai yra, prastai aptarnauja visas auditorijas, be sąžiningos vizualizacijos standarto ar apsauginių tvorų poravimo.
- **2 lygis, Plėtojimas:** Egzistuoja kai kurie auditorijai specifiniai vaizdai, bet vizualizacijos standartai nenuoseklūs, o nuosavybė neaiški.
- **3 lygis, Standartizavimas:** Auditorijai specifiniai skydeliai su nuosekliais, sąžiningais vizualizacijos standartais ir apsauginių tvorų poravimu įdiegti visoje organizacijoje, kiekvienas su vardiniu savininku.
- **4 lygis, Valdymas:** Skydeliai peržiūrimi reguliariu ritmu, kur svarbu su aiškiais „ne vertinimui“ pareiškimais, o pasenusios plytelės aktyviai apkarpomos.
- **5 lygis, Orkestravimas:** Organizacijos skydelių dizaino praktika yra pasitikimas, gerai valdomas gebėjimas, o organizacija gali nurodyti konkrečius atvejus, kai sąžiningi, gerai suprojektuoti skydeliai atkūrė ar sukūrė suinteresuotųjų asmenų pasitikėjimą.

## Idėjos diskusijai

1. Kas yra mūsų dabartinio skydelio faktinė pagrindinė auditorija, palyginti su numatyta?
2. Ar kuris nors mūsų skydelis atskiria metriką nuo jos apsauginės tvoros?
3. Ar mūsų dabartiniai grafikai išlaikytų sąžiningos vizualizacijos auditą?
4. Ar kiekvienas mūsų prižiūrimas skydelis turi aiškiai paskirtą, atskaitingą savininką?
5. Kaip atrodytų nuo nulio, pirmiausia auditorijai skirtas, mūsų skydelių perprojektavimas?

## Pagrindinės išvados

- Kurkite **auditorijai specifinius skydelius** konkretiems sprendimams, o ne vieną visapusį artefaktą, bandantį aptarnauti visus.
- Taikykite **sąžiningos vizualizacijos standartus** (1.6 tema) kaip griežtus reikalavimus: ašys nuo nulio, tendencija, o ne momentinis vaizdas, medianos, o ne vidurkiai asimetriškiems duomenims.
- **Niekada neatskirkite skatinamos metrikos nuo jos apsauginės tvoros** skirtinguose vaizduose; laikykite apsauginių tvorų poras tame pačiame skydelyje.
- Priskirkite **vardinį savininką ir peržiūros ritmą** kiekvienam skydeliui, tiksliai kaip 1.4 tema reikalauja bet kuriai valdomai metrikai.
- Nurodykite aiškiai, **kam skydelis nėra skirtas**, ypač kur aktyvumo ar operacinės apkrovos duomenys galėtų būti neteisingai panaudoti individualiam vertinimui.

## Šaltiniai ir papildoma literatūra

- *The Visual Display of Quantitative Information*, autorius Edward R. Tufte (pagrindinis tekstas apie sąžiningą, aukšto vientisumo duomenų vizualizaciją).
- *Storytelling with Data*, autorė Cole Nussbaumer Knaflic (praktinis skydelių ir grafikų dizainas verslo auditorijoms).
- *Information Dashboard Design*, autorius Stephen Few (konkrečiai skydeliams skirti dizaino principai veiksmingam, sąžiningam bendravimui).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (metrikų poravimo disciplina, kurią ši tema taiko tiesiogiai skydelio išdėstymui).
