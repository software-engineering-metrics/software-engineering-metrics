# 5.2 Funkcijų priėmimo ir naudojimo metrikos

## Apžvalga ir motyvacija

**Funkcijų priėmimas** (angl. feature adoption) matuoja, ar žmonės, kuriems funkcija buvo sukurta, iš tikrųjų ją naudoja, kokiu dažniu ir ar tas naudojimas išlieka laikui bėgant. Tai, labai tiesiogine prasme, tikrovės patikra visam, ką matuoja šios knygos 2–4 dalys: organizacija gali diegti dažnai, išlaikyti puikią kūrėjų patirtį ir pristatyti nepriekaištingai ištestuotą kodą ir vis tiek kurti dalykus, kurių niekas nenori. Priėmimo duomenys yra ta vieta, kur inžinerijos organizacija sužino, ar jos išvestis susijo su kokiu nors tikru rezultatu apskritai, o tai būtent tas įvesties, išvesties ir rezultato skirtumas, kurį pristatė 1.3 tema, pritaikytas konkrečiausiam šios knygos atvejui: konkrečiai, pristatytai funkcijai.

Pagrindinis šios temos rūpestis yra tas, kad priėmimo duomenis, labiau nei beveik bet kurią kitą šios knygos metrikų šeimą, lengva išmatuoti taip, kad tai pataikautų, o ne informuotų. Funkcija gali rodyti įspūdingą pradinį priėmimą vien dėl smalsumo ar priverstinio pateikimo (modalinis langas, kuris pasirodo, ar vartotojas nori, ar ne), o tikras, nuolatinis vertės pristatymas, matuojamas tuo, ar žmonės toliau ją naudoja, kai naujumas išblėsta, pasakoja visiškai kitokią istoriją. Tikro priėmimo atskyrimas nuo laikino šuolio yra pagrindinis šios temos techninis iššūkis, o klaida čia įprastai veda organizacijas švęsti funkcijas, kurios tyliai žlunga, ir atsisakyti tų, kurios tik pradėjo rasti savo auditoriją.

Didelėms komandoms funkcijų priėmimo duomenys yra tai, kas daro veiksmų plano prioritetizavimą įrodymais pagrįstą, o ne varomą to, kas įtikinamiausiai gina savo komandos darbą. Įmonių organizacijoms, valdančioms didelius produktų portfelius, reikia priėmimo duomenų nustatyti, kurios investicijos užsidirba savo vietą; valdžios organizacijoms, kuriančioms piliečiams skirtas skaitmenines paslaugas, jų reikia parodyti, kad viešoji investicija sukūrė paslaugas, kuriomis žmonės iš tikrųjų naudojasi, o ne tik paslaugas, kurios techniškai egzistuoja.

## Pagrindiniai principai

- **Pradinis ir tvarus priėmimas yra skirtingi signalai.** Šuolis dėl smalsumo ar priverstinio pateikimo nėra tikra, ilgalaikė vertė.
- **Priėmimas turėtų būti matuojamas pagal auditoriją, kuriai jis sukurtas**, o ne pagal visą savo vartotojų bazę be skirtumo.
- **Funkcija su mažu priėmimu nėra automatiškai nesėkmė.** Ji gali būti prastai atrandama, prastai nukreipta ar tiesiog nauja; ištirkite prieš darydami išvadą.
- **Naudojimo išlaikymas svarbesnis už vieną priėmimo momentinę nuotrauką.** Sekite, ar žmonės, išbandę funkciją, toliau prie jos grįžta.
- **Priėmimo duomenys pažeidžiami manipuliavimo per priverstinį pateikimą ar tamsiuosius modelius.** Skaičius, išpūstas padarius funkciją sunkiai išvengiamą, nėra tikras signalas.

## Rekomendacijos

### Atskirkite pradinį išbandymą nuo tvaraus išlaikymo

Sekite du atskirus skaičius: tikslinės auditorijos procentą, kuris išbando funkciją bent kartą (pradinis priėmimas), ir procentą, kuris vis dar ją naudoja po reikšmingo laikotarpio, pavyzdžiui, keturių ar aštuonių savaičių (išlaikytas priėmimas). Funkcija su dideliu pradiniu išbandymu ir mažu išlaikymu rodo, kad atrandamumas suveikė, bet pati funkcija nedavė pakankamai vertės, kad žmonės grįžtų, labai skirtinga diagnozė ir labai skirtingas taisymas nei mažo pradinio išbandymo su dideliu išlaikymu, kuris rodo tikrai vertingą funkciją, apie kurią žino per mažai žmonių.

### Tiksliai apibrėžkite tikslinę auditoriją prieš matuodami priėmimą

Priėmimas, matuojamas pagal visą jūsų vartotojų bazę, gali klaidinti, jei funkcija kada nors buvo skirta tik konkrečiam segmentui: funkcija įmonių administratoriams, matuojama pagal daugiausia individualių vartotojų bazę, visada atrodys kaip turinti siaubingą priėmimą, nepaisant to, kaip gerai ji iš tikrųjų tarnauja žmonėms, kuriems sukurta. Aiškiai apibrėžkite numatomą auditoriją prieš paleidimą ir matuokite priėmimą pagal tą konkretų vardiklį, o ne pagal bendrą vartotojų skaičių.

### Ištirkite mažą priėmimą prieš darydami išvadą, kad funkcija žlugo

Mažas priėmimo skaičius turi kelias galimas priežastis, reikalaujančias labai skirtingų atsakų: funkcija tikrai nevertinga, funkcija vertinga, bet prastai atrandama (vartotojai nežino, kad ji egzistuoja), funkcija vertinga, bet prastai paaiškinta (vartotojai ją mato, bet nesupranta jos paskirties) arba matavimo langas tiesiog per trumpas, kad lėčiau priimama funkcija būtų radusi savo auditoriją. Ištirkite, kuri iš jų taikoma, prieš nusprendžiant investuoti toliau, perprojektuoti ar nutraukti.

### Stebėkite priėmimą, išpūstą priverstiniu pateikimu ar [tamsiaisiais modeliais](https://en.wikipedia.org/wiki/Dark_pattern)

Priėmimo skaičius, varomas funkcijos, kurios sunku išvengti, įkyraus įvedimo srauto, modalinio lango, kurį vartotojas turi atmesti, numatytosios reikšmės, kurią sunku pakeisti, nematuoja tikros vertės pristatymo, o jo šventimas, tarsi taip būtų, kartoja 1.2 temos pakeitimo manipuliavimo modelį produkto formoje. Suporuokite neapdorotus priėmimo skaičius su pasitenkinimo ar Net Promoter stiliaus signalu konkrečiai funkcijai, kur įmanoma, kad priverstinis pateikimas, kuris neperauga į tikrą pasitenkinimą, būtų pagautas, o ne švenčiamas.

### Susiekite priėmimo tendencijas su konkrečiais produkto ir inžinerijos sprendimais

Kai priėmimas netikėtai pakyla ar nukrenta, atsekite pokytį iki konkretaus sprendimo, vartotojo sąsajos pakeitimo, numatytųjų nustatymų pakeitimo, rinkodaros akcijos, našumo pagerėjimo ar regresijos, o ne traktuokite judėjimą kaip nepaaiškintą paslaptį. Tai susieja priėmimo duomenis su veiksmingu produkto ir inžinerijos mokymusi, uždarydama ratą tarp konkretaus pakeitimo ir jo išmatuoto poveikio tikram naudojimui.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Matavimas pagal visą vartotojų bazę | Paprastas, vienas vardiklis | Klaidinantis funkcijoms, skirtoms konkrečiam segmentui |
| Matavimas pagal apibrėžtą tikslinę auditoriją | Sąžiningas, tikslus numatomos aprėpties atspindys | Reikalauja sąmoningo auditorijos apibrėžimo prieš paleidimą |
| Tik pradinis išbandymas | Greitas signalas, prieinamas netrukus po paleidimo | Praleidžia, ar funkcija teikia ilgalaikę vertę |
| Pradinis išbandymas plius išlaikymas | Skiria smalsumą nuo tikros vertės | Reikalauja laukti ilgiau (savaites), kol atsiranda pilnas paveikslas |

Pagrindinė įtampa yra **greitis prieš sąžiningumą**. Pradinio išbandymo duomenys prieinami beveik iš karto po paleidimo ir patenkina organizacinį spaudimą pranešti ankstyvus rezultatus, bet jie negali patys atskirti smalsumo ar priverstinio pateikimo nuo tikros, ilgalaikės vertės. Išspręskite įtampą pranešdami pradinio išbandymo duomenis anksti ir aiškiai pažymėtus kaip preliminarius, kartu viešai įsipareigodami tolesniam išlaikymo nuskaitymui fiksuotu, iš anksto nustatytu intervalu, kad ankstyvas entuziazmas nesukietėtų į netirtą sėkmės istoriją, kol tikras signalas dar neturėjo laiko atsirasti.

## Klausimai aptarti su komanda

1. **Mūsų neseniai pristatytai funkcijai, ar žinome pradinį išbandymą ir išlaikytą naudojimą atskirai, ar tik vieną sujungtą skaičių?** Jei egzistuoja tik sujungtas skaičius, ta spraga slepia būtent smalsumo ir vertės skirtumą, kurį ši tema traktuoja kaip pagrindinį.

2. **Ar šios funkcijos tikslinė auditorija buvo aiškiai apibrėžta prieš paleidimą ir ar matuojame priėmimą pagal tą konkrečią grupę?** Patikrinkite, ar jūsų dabartinis priėmimo vardiklis atitinka tuos, kuriems funkcija iš tikrųjų buvo sukurta, ar jis praskiestas matuojant pagal nesusijusią platesnę populiaciją.

3. **Funkcijai su mažu priėmimu, ar ištyrėme, kuri iš kelių galimų priežasčių, maža vertė, prastas atrandamumas, prastas paaiškinimas, nepakankamas laikas, iš tikrųjų taikoma?** Peržiūrėkite šį konkretų diagnostinį sąrašą tikrai, dabartinei mažo priėmimo funkcijai, o ne pereikite prie numatytosios „ji turbūt nevertinga“.

4. **Ar kuri nors mūsų pranešto priėmimo skaičiaus dalis išpūsta priverstiniu pateikimu, įkyria numatytąja reikšme ar modaliniu langu, kurį reikia atmesti, o ne tikru, savanorišku naudojimu?** Būkite sąžiningi; tai įprastas ir lengvas modelis, į kurį nuslysti, ypač esant spaudimui parodyti ankstyvus teigiamus rezultatus.

5. **Kai funkcijos priėmimas reikšmingai pasikeitė, ar galėjome atsekti tą judėjimą iki konkretaus mūsų atlikto pakeitimo?** Jei atsakymas dažniausiai „nesame tikri“, ta spraga riboja, kiek jūsų organizacija iš tikrųjų gali išmokti iš savo pačios priėmimo duomenų laikui bėgant.

6. **Ar suporuojame priėmimo skaičius su kokiu nors pasitenkinimo signalu tai pačiai funkcijai, ar sekame tik neapdorotą naudojimą?** Aukštas priėmimo skaičius, suporuotas su žemu pasitenkinimu, yra įspėjamasis ženklas, kurį vien neapdorotas naudojimas visiškai praleistų.

## Sektorių perspektyva

**Startuolis.** Funkcijų priėmimas dažnai yra vienas svarbiausių signalų, kurį turi jauna bendrovė, glaudžiai susijęs su pačiu produkto ir rinkos atitikimu. Sekite būtent išlaikymą, o ne tik pradinį išbandymą, nuo pat pirmojo funkcijos paleidimo, nes tikros vertės atskyrimas nuo ankstyvo smalsumo yra kritinis, kai bendrovės išlikimas gali priklausyti nuo šios diagnozės teisingumo.

**Maža įmonė.** Dauguma analitikos platformų praneša pagrindinius naudojimo duomenis su minimaliu nustatymu; pagrindinė disciplina yra aiškiai apibrėžti savo tikslinę auditoriją prieš matuojant, o ne pranešti priėmimą pagal visą savo klientų bazę nepaisant to, kam konkreti funkcija iš tikrųjų buvo sukurta.

**Didelė įmonė.** Priėmimo duomenys tokiu mastu yra būtini sąžiningam, įrodymais pagrįstam veiksmų plano prioritetizavimui dideliame produktų portfelyje, o disciplina atskirti pradinį išbandymą nuo tvaraus išlaikymo čia svarbi dar labiau, nes pakankamai didelė vartotojų bazė gali sukurti įspūdingai atrodantį pradinį šuolį beveik bet kuriam paleidimui nepaisant tikros vertės.

**Valdžios sektorius.** Piliečiams skirtos skaitmeninės paslaugos priėmimas yra tiesioginis, konkretus matas, ar viešoji investicija virto tikra visuomenės nauda, ir tai dažnai gerokai įtikinamesnė metrika priežiūros institucijai nei pristatymo ar aktyvumo skaičius. Matuokite priėmimą pagal populiaciją, kuriai paslauga iš tikrųjų buvo sukurta tarnauti, ir būkite sąžiningi dėl kliūčių (skaitmeninio raštingumo, prieigos, sąmoningumo), kurios gali paaiškinti mažą priėmimą už pačios paslaugos dizaino ribų.

## Pavyzdžiai

**Didelė įmonė.** Projektų valdymo programinės įrangos bendrovė paleido naują bendradarbiavimo redagavimo funkciją ir šventė įspūdingą 60 % pradinį išbandymo dažnį per pirmąsias dvi savaites. Tolesnis išlaikymo nuskaitymas po aštuonių savaičių parodė, kad tik 8 % tų pradinių išbandytojų vis dar reguliariai naudoja funkciją, atskleisdamas, kad aukštas išbandymo dažnis buvo beveik visiškai varomas ryškaus, sunkiai atmetamo įvedimo patarimo, o ne tikro, ilgalaikio susidomėjimo. Kokybinio grįžtamojo ryšio iš ankstyvų išbandytojų, nustojusių naudoti funkciją, tyrimas atskleidė konkrečią, ištaisomą naudojamumo problemą, neintuityvų sąveikos modelį, kurį tikslinis perprojektavimas išsprendė, o išlaikytas naudojimas po pataisymo beveik patrigubėjo, nors niekada nepriartėjo prie klaidinančiai didelio pradinio išbandymo skaičiaus.

**Valdžios sektorius.** Nacionalinė užimtumo tarnyba paleido naują internetinį darbo atitikimo įrankį, iš pradžių pranešdama priėmimą pagal visą agentūros registruotų vartotojų bazę, o tai davė nuliūdinančiai mažą procentą, grasinusį programos tolesniam finansavimui. Peržiūrėta analizė, matuojanti priėmimą būtent pagal registruotų vartotojų poaibį, aktyviai ieškantį darbo įrankio tikslinėse pramonės šakose, faktinę numatomą auditoriją, parodė gerokai didesnį ir tikslesnį priėmimo dažnį. Kartu su tiksline ryšių akcija būtent tai apibrėžtai auditorijai ir vėlesniu išlaikymo nuskaitymu, rodančiu stiprų tvarų naudojimą tarp priėmusiųjų, programa užsitikrino tolesnį finansavimą remdamasi pataisyta, sąžiningai nukreipta metrika, o ne klaidinančiai praskiestu pradiniu skaičiumi.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už griežtą funkcijų priėmimo matavimą yra įrodymais pagrįsta veiksmų plano investicija: organizacija, galinti atskirti tikrą, išlaikytą vertę nuo smalsumo varomo pradinio išbandymo, gali užtikrintai investuoti toliau į funkcijas, kurios tikrai veikia, ir nukreipti pastangas nuo tų, kurios neveikia, užuot vijusi klaidinantį pradinį šuolį ar anksčiau laiko atsisakiusi tikrai vertingos, bet lėtai atrandamos funkcijos.

Bendra nuosavybės kaina daugiausia yra analitikos instrumentavimas, paprastai jau prieinamas daugumoje šiuolaikinių produkto analitikos platformų, plius disciplina aiškiai apibrėžti tikslines auditorijas ir įsipareigoti tolesniems išlaikymo nuskaitymams, o ne sustoti ties ankstyvu, nepilnu signalu. Ta disciplina kainuoja mažai ir apsaugo nuo daug brangesnės klaidos neteisingai perskaityti arba klaidingą sėkmę, arba klaidingą nesėkmę.

## Antišablonai ir spąstai

- **Pranešimas tik apie pradinį išbandymą, niekada apie išlaikymą:** negali atskirti smalsumo ar priverstinio pateikimo nuo tikros, ilgalaikės vertės.
- **Priėmimo matavimas pagal netinkamą vardiklį:** praskiedžia ar išpučia signalą funkcijoms, skirtoms konkrečiam auditorijos segmentui.
- **Išvada, kad funkcija žlugo, netiriant konkrečios mažo priėmimo priežasties:** rizikuoja atsisakyti tikrai vertingos, bet prastai atrandamos ar blogai laiku pateiktos funkcijos.
- **Priėmimo, išpūsto priverstiniu pateikimu ar tamsiaisiais modeliais, šventimas:** produkto pusės 1.2 temos pakeitimo manipuliavimo atvejis.
- **Niekada neatsekant priėmimo judėjimo iki konkrečių sprendimų:** riboja organizacijos mokymąsi iš savo pačios duomenų.
- **Naudojimo sekimas be jokio suporuoto pasitenkinimo signalo:** praleidžia atvejį, kai didelis naudojimas sugyvena su maža tikra verte ar pasitenkinimu.

## Brandos modelis

- **1 lygis, Pradinis:** Priėmimas nematuojamas arba pranešamas tik vienas, ankstyvas, neišlaikytas išbandymo skaičius.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras priėmimo sekimas, bet tikslinės auditorijos neapibrėžtos tiksliai, o išlaikymas matuojamas nenuosekliai.
- **3 lygis, Standartizavimas:** Pradinis išbandymas ir išlaikytas priėmimas abu sekami nuosekliai pagal tiksliai apibrėžtą tikslinę auditoriją kiekvienai didelei funkcijai.
- **4 lygis, Valdymas:** Mažo priėmimo funkcijos sistemingai tiriamos dėl konkrečios pagrindinės priežasties prieš sprendimą perprojektuoti ar nutraukti; priėmimas suporuojamas su pasitenkinimo duomenimis.
- **5 lygis, Orkestravimas:** Priėmimo duomenys tiesiogiai ir įprastai informuoja veiksmų plano prioritetizavimo ir investicijų sprendimus, o organizacija gali užtikrintai atsekti konkrečius priėmimo judėjimus iki konkrečių produkto ir inžinerijos sprendimų.

## Idėjos diskusijai

1. Kuri neseniai pristatyta funkcija turėjo pradinį išbandymą ir išlaikytą priėmimą, pasakojančius labai skirtingas istorijas?
2. Ar mūsų paskutinės funkcijos tikslinė auditorija buvo apibrėžta tiksliai prieš paleidimą, ar tik po jo?
3. Kuri mažo priėmimo funkcija nusipelno sąžiningo pagrindinės priežasties tyrimo, prieš nusprendžiant jos likimą?
4. Ar kuri nors mūsų dabartinio priėmimo ataskaitų dalis išpūsta priverstiniu pateikimu?
5. Ką priėmimo duomenų suporavimas su pasitenkinimo duomenimis atskleistų apie mūsų dažniausiai naudojamą funkciją?

## Pagrindinės išvados

- Atskirkite **pradinį išbandymą nuo tvaraus išlaikymo**; šuolis dėl smalsumo ar priverstinio pateikimo nėra tikra, ilgalaikė vertė.
- Matuokite priėmimą pagal **tiksliai apibrėžtą tikslinę auditoriją**, o ne nesusijusią platesnę vartotojų bazę.
- **Ištirkite konkrečią** mažo priėmimo priežastį prieš darydami išvadą, kad funkcija žlugo; kelios labai skirtingos priežastys reikalauja labai skirtingų atsakų.
- Stebėkite priėmimą, **išpūstą priverstiniu pateikimu ar tamsiaisiais modeliais**, ir suporuokite priėmimą su **pasitenkinimo signalu**, kad tai pagautumėte.
- **Atsekite priėmimo judėjimą iki konkrečių sprendimų**, kad paverstumėte duomenis tikru organizaciniu mokymusi.

## Šaltiniai ir papildoma literatūra

- *Lean Analytics*, autoriai Alistair Croll ir Benjamin Yoskovitz (veiksmingos ir tuščiagarbės metrikos, taikomos produkto naudojimo duomenims).
- *Continuous Discovery Habits*, autorė Teresa Torres (produkto sprendimų susiejimas su klientų rezultatų įrodymais, įskaitant priėmimo duomenis).
- *Hooked: How to Build Habit-Forming Products*, autorius Nir Eyal (išlaikymas ir įpročių formavimas bei etinė riba tarp tikros vertės ir tamsiųjų modelių).
- *Measure What Matters*, autorius John Doerr (į rezultatus orientuotas tikslų nustatymas, taikomas priėmimo tikslams).
