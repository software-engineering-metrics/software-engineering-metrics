# 4.3 Kodo kaita ir karštųjų taškų analizė

## Apžvalga ir motyvacija

**Kodo kaita** (angl. code churn) matuoja, kaip dažnai failas ar modulis keičiasi laikui bėgant, pridėtas, pakeistas ir ištrintas eilutes per iš eilės einančius įsipareigojimus. Pati savaime kaita yra gana silpnas signalas: kai kurie failai keičiasi dažnai, nes yra aktyviai, sveikai vystomi, o kai kurie keičiasi retai, nes yra stabilūs ir teisingi, o ne todėl, kad apleisti. Tikroji šios temos požiūrio diagnostinė galia kyla iš kaitos derinimo su sudėtingumu (4.1 tema): failas, kuris yra ir dažnai keičiamas, ir labai sudėtingas, **karštasis taškas** (angl. hotspot), neproporcingai tikėtinai yra defektų šaltinis ir pristatymo greičio našta, ir empiriniai tyrimai tai nuosekliai patvirtina daugelyje kodo bazių ir organizacijų.

**Karštųjų taškų analizė**, išpopuliarinta Adam Tornhill darbų apie programinės įrangos analitiką, ypač vertinga, nes jos tikslams rasti nereikia rankinės apklausos ar subjektyvaus sprendimo. [Versijų kontrolės](https://en.wikipedia.org/wiki/Version_control) istorija jau turi viską, ko reikia kaitai apskaičiuoti ir, kartu su statinės analizės įrankiais, sudėtingumui apskaičiuoti kiekvienam kodo bazės failui automatiškai. Tai leidžia komandai ar organizacijai nustatyti, su tikrais įrodymais, o ne anekdotais ar garsiausiu skundu retrospektyvoje, būtent kuri maža kodo bazės dalis nusipelno refaktorinimo dėmesio pirmiausia.

Didelėms komandoms karštųjų taškų analizė išsprendžia tikrą paskirstymo problemą: kodo bazė su šimtais tūkstančių eilučių turi daug daugiau kodo, nei bet kuri komanda gali sau leisti išsamiai refaktorinti, o intuicija apie tai, kur gyvena blogiausios problemos, dažnai klaidinga, iškreipta to, kas skundėsi neseniai, ar failo, kurio vyresnysis inžinierius atsitiktinai nemėgsta. Įmonių ir valdžios organizacijos, valdančios dideles, ilgaamžes kodo bazes, priklauso nuo šio duomenimis pagrįsto prioritetizavimo nukreipiant tikrai ribotą refaktorinimo biudžetą į kodą, kuris duos didžiausią grąžą.

## Pagrindiniai principai

- **Vien kaita yra silpnas signalas; kaita kartu su sudėtingumu yra stiprus.** Derinys, o ne bet kuri metrika atskirai, nustato tikrą karštąjį tašką.
- **Karštųjų taškų analizei nereikia rankinės apklausos.** Versijų kontrolės istorija jau turi viską, ko reikia jai apskaičiuoti automatiškai.
- **Karštasis taškas yra prioritetizavimo signalas, o ne automatinis verdiktas.** Vis tiek reikia žmogaus sprendimo, kokio veiksmo konkretus karštasis taškas reikalauja.
- **Dažni pakeitimai nėra savaime blogi.** Dalis kaitos atspindi sveiką, aktyvų vystymą, o ne kokybės problemą.
- **Ši analizė skalėjasi būtent ten, kur intuicija nepavyksta**: didelėse kodo bazėse, per didelėse, kad kuris nors asmuo galėtų jas apžvelgti ir prioritetizuoti vien pagal pojūtį.

## Rekomendacijos

### Apskaičiuokite kaitą ir sudėtingumą kartu ir reitinguokite pagal jų derinį

Ištraukite pakeitimų dažnį vienam failui iš versijų kontrolės istorijos per reikšmingą langą, paprastai nuo šešių mėnesių iki metų, ir suporuokite jį su sudėtingumo matu (4.1 tema) tiems patiems failams. Reitinguokite failus pagal derinį, dažniausiai kaitos ir sudėtingumo sandaugą, o ne pagal bet kurią metriką atskirai, nes šį derinį pagrindiniai tyrimai nuosekliai sieja su padidėjusiu defektų dažniu ir priežiūros kaina.

### Ištirkite didžiausius karštuosius taškus žmogaus sprendimu prieš veikdami

Reitinguotas karštųjų taškų sąrašas nustato kandidatus dėmesiui, o ne automatinį veiksmų sąrašą. Kiekvieną iš savo didžiausių karštųjų taškų ištirkite žmogaus akimi: ar tai tikrai prastai suprojektuotas kodas, kurį reikia refaktorinti, ar failas, kuriam teisėtai reikia dažnų pakeitimų, nes jis yra aktyvios, besivystančios verslo logikos centre, tuo atveju prioritetas galėtų būti geresni testai ar aiškesnė dokumentacija, o ne struktūrinis perrašymas. Tai atkartoja 4.1 temos skirtumą tarp esminio ir atsitiktinio sudėtingumo, čia pritaikytą kombinuotam kaitos ir sudėtingumo signalui.

### Palyginkite karštuosius taškus su incidentų ir defektų duomenimis

Kur prieinama, patikrinkite, ar jūsų nustatyti karštieji taškai koreliuoja su faktiniais gamybos incidentais (6.2 tema) ar defektų pabėgimo duomenimis (5.1 tema). Stipri koreliacija patvirtina karštųjų taškų analizę kaip tikrai prognostinę jūsų konkrečiai kodo bazei ir sustiprina verslo atvejį veikti pagal ją; silpna ar nesamoji koreliacija rodo arba duomenų kokybės problemą, arba kad kaita ir sudėtingumas jūsų konkrečiame kontekste nėra tinkamas signalų derinys prioritetizuoti pagal.

### Sekite karštųjų taškų tendenciją per iš eilės einančias analizes, o ne tik vieną momentinę nuotrauką

Periodiškai iš naujo paleiskite karštųjų taškų analizę, kas ketvirtį yra įprasta, ir sekite, ar anksčiau nustatyti karštieji taškai gerėja, blogėja ar išsprendžiami ir ar atsiranda nauji. Karštasis taškas, išliekantis per kelis analizės ciklus nepaisant pakartotinio pažymėjimo, rodo arba kad taisymo pastangos iš tikrųjų nebuvo pritaikytos, arba kad ankstesnis taisymo bandymas neišsprendė tikrosios pagrindinės problemos.

### Naudokite karštųjų taškų duomenis komandos lygio prioritetizavimo pokalbiams informuoti, o ne pakeisti

Pateikite karštųjų taškų analizę kaip įrodymą prioritetizavimo diskusijoje, o ne kaip automatinį įsakymą, nustelbiantį paties komandos kontekstinį sprendimą apie tai, kas svarbiausia dabar. Komanda gali turėti gerų, teisėtų priežasčių laikinai deprioritetizuoti žinomą karštąjį tašką, pavyzdžiui, artėjantis planuojamas perrašymas daro laipsnišką refaktorinimą švaistomomis pastangomis, o analizė turėtų informuoti tą pokalbį, o ne jį pakeisti.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Intuicija pagrįstas prioritetizavimas | Greitas, nereikia įrankių, pasinaudoja komandos kontekstinėmis žiniomis | Iškreiptas pagal naujumą, asmenines nuostatas ir tai, kas skundžiasi garsiausiai |
| Vien kaita | Paprasta apskaičiuoti | Silpnas signalas pats savaime; dažni pakeitimai nėra savaime blogi |
| Kaita kartu su sudėtingumu (karštųjų taškų analizė) | Stiprus, įrodymais pagrįstas, automatinis iš esamų duomenų | Reikia derinti du duomenų šaltinius ir interpretuoti rezultatus sprendimu |
| Karštųjų taškų analizė, palyginta su incidentų duomenimis | Patvirtinta, stipriausi prioritetizavimo įrodymai | Reikia patikimo incidentų ir kodo susiejimo, kurio ne kiekviena organizacija turi |

Pagrindinė įtampa yra **įrodymai prieš kontekstą**. Karštųjų taškų analizė suteikia objektyvių, skalėjamų įrodymų, kurių intuicija pagrįstas prioritetizavimas negali prilygti didelės, nepažįstamos ar ilgaamžės kodo bazės dydžiu, bet jai trūksta kontekstinio sprendimo, kurį komanda turi apie tai, kodėl konkretus karštasis taškas svarbus ar nesvarbus dabar. Išspręskite įtampą traktuodami karštųjų taškų analizę kaip prioritetizavimo pokalbio įrodymų bazę, derinamą su komandos pačios kontekstiniu sprendimu apie laiką ir kompromisus, niekada jo nepakeičiant.

## Klausimai aptarti su komanda

1. **Kokie yra mūsų penki didžiausi karštieji taškai, reitinguoti pagal kaitą ir sudėtingumą kartu, ir ar tas reitingas atitiktų mūsų komandos intuiciją apie tai, kur gyvena mūsų blogiausios problemos?** Paleiskite analizę ir palyginkite rezultatą su tuo, ką jūsų komanda būtų atspėjusi prieš matydama duomenis; neatitikimai dažnai yra vertingiausia išvada.

2. **Ar mūsų nustatyti karštieji taškai koreliuoja su faktiniais gamybos incidentais ar defektų pabėgimo duomenimis?** Jei turite duomenų tai patikrinti, padarykite tai tiesiogiai; jei neturite, ta spraga pati savaime verta įvardijimo kaip kažkas, link ko reikia dirbti.

3. **Mūsų didžiausiam karštajam taškui dabar, ar pagrindinė problema yra esminis sudėtingumas, teisėtai reikalaujantis dažnų pakeitimų, ar atsitiktinis sudėtingumas, kurį refaktorinimas galėtų tikrai ištaisyti?** Peržiūrėkite failą kartu ir padarykite šį sprendimą aiškiai, o ne darykite prielaidą apie bet kurį atsakymą.

4. **Ar anksčiau nustatytas karštasis taškas išliko per kelis analizės ciklus nepaisant pažymėjimo?** Jei taip, sąžiningai ištirkite kodėl: taisymas niekada iš tikrųjų nebuvo bandytas ar ankstesnis bandymas neišsprendė tikrosios pagrindinės priežasties.

5. **Ar šiuo metu prioritetizuojame refaktorinimo darbą pagal įrodymus, ar pagal tai, kas skundėsi neseniai ar garsiausiai?** Būkite sąžiningi dėl savo komandos faktinio dabartinio prioritetizavimo proceso ir kaip jis lyginasi su tuo, ką pasiūlytų įrodymais pagrįsta karštųjų taškų analizė.

6. **Kiek mums kainuotų, defektų dažniu ar pristatymo sulėtėjimu, palikti savo dabartinį didžiausią karštąjį tašką neišspręstą dar metus?** Šis klausimas verčia pateikti konkretų kainos įvertį, galintį inkaruoti prioritetizavimo sprendimą, užuot palikęs karštąjį tašką kaip abstraktų, lengvai deprioritetizuojamą rūpestį.

## Sektorių perspektyva

**Startuolis.** Formali karštųjų taškų analizė paprastai nereikalinga su maža, jauna kodo baze, kurią visa komanda vis dar kolektyviai laiko savo galvose. Technika tampa vertinga būtent kai kodo bazė išauga už dydžio, kuriame joks asmuo negali patikimai nustatyti blogiausių sričių vien iš atminties, dažnai kažkur pirmaisiais ar antraisiais nuolatinio augimo metais.

**Maža įmonė.** Nemokami ar pigūs įrankiai gali ištraukti kaitos duomenis tiesiogiai iš jūsų esamos versijų kontrolės istorijos su minimaliu nustatymu; derinkite juos su bet kokiais sudėtingumo duomenimis, kuriuos jūsų esamas lint ar statinės analizės įrankis jau praneša, užuot investavę į specialią komercinę karštųjų taškų analizės programinę įrangą tokiu mastu.

**Didelė įmonė.** Karštųjų taškų analizė yra ten, kur įrodymais pagrįstas prioritetizavimas duoda didžiausią grąžą, nes intuicija tikrai nepavyksta kodo bazės, apimančios šimtus paslaugų ir tūkstančius failų, mastu. Investuokite į šios analizės reguliarų vykdymą visoje kodo bazėje ir palyginimą su incidentų duomenimis, kad sukurtumėte patvirtintą, ginamą refaktorinimo investicijos atvejį.

**Valdžios sektorius.** Ilgaamžės sistemos, kartais dešimtmečių senumo, natūraliai tinka karštųjų taškų analizei, nes sukaupta versijų kontrolės istorija teikia turtingą, ilgalaikį signalą apie tai, kurios sistemos dalys laikui bėgant tikrai pasirodė problemiškos. Šis įrodymais pagrįstas požiūris taip pat yra įtikinamas, konkretus įrankis modernizavimo investicijai pagrįsti suinteresuotiesiems asmenims, kuriems reikia daugiau nei inžinieriaus neformalios nuomonės finansavimui patvirtinti.

## Pavyzdžiai

**Didelė įmonė.** Draudimo bendrovės žalų apdorojimo platforma, apimanti daugiau nei du milijonus kodo eilučių per dešimtis paslaugų, buvo sukaupusi metų metus neformalių skundų apie „žalų patikros modulį“ kaip problemišką, bet joks formalus prioritetizavimas niekada neišplaukė iš tų skundų. Karštųjų taškų analizė, derinanti šešių mėnesių kaitos duomenis su sudėtingumo balais, nustatė visiškai kitą failą, bendrą valiutų konvertavimo įrankį, paslėptą giliai retai aptariamoje priklausomybėje, kaip faktinį didžiausią karštąjį tašką, kuris niekada nebuvo pasirodęs jokiame retrospektyvos skunde. Palyginimas su incidentų duomenimis patvirtino, kad šis įrankis buvo susijęs su neproporcinga finansinių skaičiavimų defektų dalimi per ankstesnius metus, o tikslinis to konkretaus įrankio refaktorinimas, o ne modulio, kurį visi neformaliai kaltino, išmatuojamai sumažino susijusius incidentus per kitą ketvirtį.

**Valdžios sektorius.** Valstijos transporto priemonių agentūros dešimtmečius senai licencijavimo sistemai atlikta karštųjų taškų analizė kaip modernizavimo verslo atvejo dalis. Analizė nustatė nedidelį failų klasterį, sudarantį mažiau nei 3 % visos kodo bazės, atsakingą už neproporcingą kaitos ir sudėtingumo dalį, o palyginimas su agentūros incidentų žurnalu parodė, kad tas pats klasteris sudarė beveik 40 % visų pranešamų sistemos defektų per ankstesnius trejus metus. Ši konkreti, įrodymais pagrįsta išvada, daug įtikinamesnė nei bendras teiginys, kad „sistema sena ir reikia modernizuoti“, tapo sėkmingo biudžeto prašymo tiksliniam, laipsniškam modernizavimui, sutelktam būtent į tą klasterį, o ne daug brangesniam pilnam sistemos pakeitimui, pagrindu.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už karštųjų taškų analizę yra tikslinė, įrodymais pagrįsta investicija: abu aukščiau pateikti pavyzdžiai rodo atvejį, kai formali analizė nukreipė refaktorinimo dėmesį toliau nuo to, kur jį buvo sutelkę neformalūs skundai, link to, kur duomenys faktiškai parodė gyvenant problemą, duodama išmatuojamai geresnę grąžą nei netikslinė ar intuicija vedama investicija.

Bendra nuosavybės kaina maža, nes kaitos duomenys ateina tiesiai iš esamos versijų kontrolės istorijos, o sudėtingumo duomenys paprastai jau prieinami iš statinės analizės įrankių (4.4 tema); pagrindinė investicija yra periodinės analizės pastangos ir žmogaus sprendimo laikas rezultatams interpretuoti ir nuspręsti, kokio veiksmo kiekvienas nustatytas karštasis taškas reikalauja.

## Antišablonai ir spąstai

- **Vien kaitos naudojimas be sudėtingumo:** silpnas signalas pats savaime, galintis pažymėti sveiką, aktyviai vystomą kodą kaip klaidingą teigiamą rezultatą.
- **Karštųjų taškų reitingo traktavimas kaip automatinio veiksmų sąrašo be žmogaus sprendimo:** praleidžia esminio ir atsitiktinio skirtumą, lemiantį tinkamą atsaką.
- **Refaktorinimo prioritetizavimas pagal garsiausią skundą, o ne įrodymus:** dažnai nukreipia pastangas toliau nuo to, kur duomenys faktiškai rodo gyvenant problemą.
- **Niekada nepalyginant karštųjų taškų su incidentų ar defektų duomenimis:** praleidžia patvirtinimo žingsnį, sustiprinantį atvejį veikti pagal analizę.
- **Analizės paleidimas vieną kartą ir niekada nepakartojimas:** praleidžia, ar taisymo pastangos laikui bėgant iš tikrųjų veikia.
- **Nuolat pažymimo karštojo taško ignoravimas netiriant, kodėl taisymas neprigijo:** švaisto pakartotinės analizės diagnostinę vertę.

## Brandos modelis

- **1 lygis, Pradinis:** Refaktorinimo prioritetai nustatomi pagal intuiciją ar skundų kiekį, be kaitos ar sudėtingumo duomenų, informuojančių sprendimą.
- **2 lygis, Plėtojimas:** Kai kurios komandos neformaliai tikrina kaitos ar sudėtingumo duomenis, bet nėra nuoseklios, visos organizacijos karštųjų taškų analizės praktikos.
- **3 lygis, Standartizavimas:** Karštųjų taškų analizė, derinanti kaitą ir sudėtingumą, vykdoma reguliariai ir nuosekliai informuoja refaktorinimo prioritetizavimą visoje organizacijoje.
- **4 lygis, Valdymas:** Karštieji taškai palyginami su incidentų ir defektų duomenimis analizei patvirtinti, o tendencija per iš eilės einančius ciklus aktyviai sekama.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius, išmatuojamus defektų dažnio ar pristatymo pagerėjimus iš karštaisiais taškais informuotos refaktorinimo investicijos, o analizė yra įprasta, patikima inžinerijos investicijų sprendimų įvestis.

## Idėjos diskusijai

1. Kaip atrodytų mūsų didžiausių karštųjų taškų sąrašas, jei paleistume šią analizę šiandien?
2. Ar tas sąrašas atitiktų, ar prieštarautų dabartiniam neformaliam mūsų komandos pojūčiui apie blogiausias problemų sritis?
3. Ar turime duomenų palyginti karštuosius taškus su faktiniais incidentais?
4. Ar žinoma problemų sritis išliko nepaisant ankstesnių bandymų ją ištaisyti ir kodėl?
5. Kiek mums kainuotų palikti dabartinį didžiausią karštąjį tašką neišspręstą dar metus?

## Pagrindinės išvados

- **Kaita kartu su sudėtingumu** nustato tikrus karštuosius taškus daug patikimiau nei bet kuri metrika atskirai.
- Karštųjų taškų analizei **nereikia rankinės apklausos**; ją galima apskaičiuoti automatiškai iš esamų versijų kontrolės ir statinės analizės duomenų.
- Traktuokite karštųjų taškų reitingą kaip **įrodymą prioritetizavimui**, o ne automatinį verdiktą; vis tiek reikia žmogaus sprendimo.
- **Palyginkite karštuosius taškus su incidentų ir defektų duomenimis**, kad patvirtintumėte analizę ir sustiprintumėte atvejį veikti pagal ją.
- Sekite karštuosius taškus **per iš eilės einančius analizės ciklus**, kad patvirtintumėte, jog taisymas iš tikrųjų veikia, o ne tik vieną kartą kaip momentinę nuotrauką.

## Šaltiniai ir papildoma literatūra

- *Your Code as a Crime Scene*, autorius Adam Tornhill (pagrindinis tekstas apie karštųjų taškų analizę, derinančią kaitą ir sudėtingumą iš versijų kontrolės duomenų).
- *Software Design X-Rays*, autorius Adam Tornhill (tolesni elgsenos kodo analizės metodai naudojant versijų kontrolės istoriją).
- Nagappan, Nachiappan, and Thomas Ball, „Use of Relative Code Churn Measures to Predict System Defect Density“, *ICSE* (2005): empirinis tyrimas apie ryšį tarp kaitos ir defektų tankio.
- *Refactoring: Improving the Design of Existing Code*, autorius Martin Fowler (metodai atsitiktiniam sudėtingumui spręsti, kai jis nustatytas).
