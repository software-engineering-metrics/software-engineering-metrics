# 2.7 Eilių teorija

## Apžvalga ir motyvacija

**[Eilių teorija](https://en.wikipedia.org/wiki/Queueing_theory)** yra matematinis laukimo eilių tyrimas. Tai atrodo keistai tinkanti knygai apie programinės įrangos inžinerijos metrikas, kol nepastebite, kiek pristatymo konvejerio iš tikrųjų yra eilė: užklausa, laukianti peržiūrėtojo, įsipareigojimas, laukiantis CI vykdytojo, bilietas, laukiantis, kol bus paimtas, klientų palaikymo žinutė, laukianti atsakymo. 2.4 tema jau pristatė srauto apkrovą ir srauto laiką ir parodė, kad vertės srauto perkrovimas smarkiai sulėtina pristatymą, o 2.5 ir 2.6 temos parodė, kad didžioji pristatymo laiko dalis yra laukimo laikas, o ne darbo laikas. Eilių teorija yra pagrindinė matematika, paaiškinanti, kodėl visa tai teisinga, o ne tik stebimas modelis.

Naudingiausias vienas rezultatas yra **[Little dėsnis](https://en.wikipedia.org/wiki/Little%27s_law)**, teorema, kurią 1961 m. įrodė operacijų tyrėjas John Little: vidutinis elementų skaičius stabilioje sistemoje lygus vidutiniam elementų atvykimo dažniui, padaugintam iš vidutinio laiko, kurį kiekvienas elementas praleidžia sistemoje. 2.4 tema jau naudojo šį rezultatą pagal paties Srauto sistemos pavadinimus, srauto apkrova lygi atvykimo dažniui, padaugintam iš srauto laiko. Platesniame šios knygos žodyne jis taip pat skaitomas kaip nebaigtas darbas (2.5 tema) lygus naujo darbo atvykimo dažniui, padaugintam iš ciklo laiko (2.6 tema). Tai ne nykščio taisyklė ar koreliacija, pastebėta kai kuriuose tyrimuose. Tai įrodymas, galiojantis bet kuriai stabiliai eilei, nepriklausomai nuo to, ką eilė apdoroja ar kaip ji nusprendžia, ką dirbti toliau.

Didelei komandai tas bendrumas yra esmė. Little dėsnis suteikia sveiko proto patikrą, veikiančią vienodai, ar eilė yra kanban lenta, pranešimų tarpininkas ar bendras CI konvejeris. Jei jūsų išmatuotas nebaigtas darbas, atvykimo dažnis ir ciklo laikas maždaug netenkina lygties, vienas iš trijų jūsų skaičių klaidingas, paprastai dėl nenuoseklios to, kas skaičiuojama kaip „vykdoma“ ar „atvykę“, apibrėžties. Įmonių ir valdžios organizacijos vienu metu vykdo dešimtis tokių eilių, bendrus kodo peržiūros telkinius, bendras testavimo aplinkas, bendras patvirtinimo tarybas, ir Little dėsnis yra pigiausias turimas įrankis blogai metrikos apibrėžčiai pagauti, prieš jai paskatinant blogą darbuotojų ar proceso sprendimą.

## Pagrindiniai principai

- **Little dėsnis yra įrodymas, o ne euristika.** Nebaigtas darbas lygus atvykimo dažniui, padaugintam iš ciklo laiko, bet kuriai stabiliai eilei, ir tai yra greita patikra, ar jūsų pristatymo metrikos yra vidujai nuoseklios.
- **Panaudojimas netiesiškai susijęs su laukimo laiku.** Bendram ištekliui artėjant prie pilno panaudojimo, eilės vėlavimas auga staigiai, o ne palaipsniui. Išteklius, veikiantis 95 % užimtas, dažnai laukia daug kartų ilgiau nei veikiantis 80 %, o ne tik „šiek tiek blogiau“.
- **Eilės vidurkis paslepia blogiausią atvejį.** Vien vidutinio laukimo laiko pateikimas slepia ilgą, skausmingą uodegą prie talpos ribos, būtent tai, nuo ko 1.6 tema įspėja, kai kalba apie procentilius vietoj vidurkių.
- **Eilės apibrėžtį galima apeiti taip pat lengvai kaip bet kurią kitą metriką.** Tai, ar kas nors skaičiuojama kaip „atvykę“, „vykdoma“ ar „aptarnauta“, yra pasirinkimas, ir jį galima pakoreguoti pagražinti skydelį nepakeitus to, kas iš tikrųjų nutinka darbui.
- **Konvejeris paprastai yra eilių eilė.** Pristatymo konvejeris sujungia kelis etapus į grandinę, o lėčiausias etapas nustato tempą visai grandinei, nepaisant to, kaip greitai veikia kiti.

## Rekomendacijos

### Naudokite Little dėsnį savo pačių skaičiams patikrinti, prieš jais pasitikėdami

Paimkite savo komandos išmatuotą vidutinį nebaigtą darbą, vidutinį naujų elementų atvykimo dažnį per savaitę ir vidutinį ciklo laiką ir patikrinkite, ar nebaigtas darbas maždaug lygus atvykimo dažniui, padaugintam iš ciklo laiko. Kai to nėra, nedarykite prielaidos, kad teorija klaidinga. Ieškokite tikrosios priežasties: nenuosekliai skaičiuojama etapo riba, darbas, stovintis „užblokuotas“, bet vis tiek skaičiuojamas kaip vykdomas, arba atvykimo dažnis, išmatuotas kitu langu nei ciklo laikas. Ši viena patikra pagauna daugiau blogo instrumentavimo nei dauguma komandų randa kitaip.

### Sekite panaudojimą tiesiogiai kiekvienam bendram, talpos apribotam ištekliui

Nustatykite išteklius, kuriuos jūsų pristatymo konvejeris dalija per daugelį komandų, kodo peržiūros telkinį, CI klasterį, tarpinę aplinką, ir išmatuokite, kaip užimtas kiekvienas veikia kaip jo turimos talpos dalis, prieš planuodami jį vykdyti prie ribos. Bendra peržiūrėtojų grupė, veikianti beveik visa talpa, sukuria peržiūros eilės laukimo laikus, kurie auga gerokai greičiau nei kukli paklausos padidėjimas, juos sukėlęs, būtent dinamika, esanti 2.9 temos patarimo stebėti laiką iki pirmosios peržiūros kaip pirmaujantį rodiklį pagrinde.

### Atskirkite atvykimo dažnį, sėkmės dažnį, nesėkmių dažnį ir praleidimo dažnį

Atsispirkite pagundai sulieti viską, kas palieka eilę, į vieną „pralaidumo“ ar „aptarnavimo dažnio“ skaičių. Sekite keturis dalykus atskirai: kaip greitai atvyksta darbas, kiek jo baigiasi sėkmingai, kiek nepavyksta ir reikalauja pakartotinio darbo ir kiek apleidžiama ar tyliai atmetama, kol niekas nebaigia. Konvejeris, atrodantis greitas, nes jo praleidimo dažnis tyliai pakilo, iš tikrųjų nepristato daugiau, ir tik šių keturių dažnių sekimas atskirai tai parodys.

### Modeliuokite daugiaetapius konvejerius kaip eilių eilę

Traktuokite pristatymo konvejerį ar bet kurį daugiaetapį procesą, incidentų gyvavimo ciklą, įdarbinimo konvejerį, kaip eilių grandinę, o ne vieną nediferencijuotą „laiko“ gabalą. Bendrą atvykimo dažnį nustato pirmasis etapas, bendrą užbaigimo dažnį paskutinis etapas, o konvejerio bendri klaidų ir praleidimų skaičiai yra kiekvieno etapo savųjų suma. Šis formavimas iškart pasako, kuriam etapui verta investuoti: tam, kuris turi blogiausią didelio panaudojimo ir didelio nesėkmių ar praleidimų dažnio derinį, o ne tam, kurį atsitiktinai lengviausia instrumentuoti.

### Nustatykite darbuotojų ir WIP ribas atsižvelgdami į panaudojimą, o ne tik pralaidumą

Kai sprendžiate, kiek peržiūrėtojų ar CI vykdytojų reikia komandai, nenustatykite talpos, kad tiksliai atitiktų vidutinį atvykimo dažnį. Eilė, vidutiniškai veikianti 100 % panaudojimu, praktiškai turi begalinį laukimo laiką, nes tikri atvykimai yra netolygūs, o ne tobulai sklandūs. Sąmoningai planuokite atsargą ir traktuokite „mūsų peržiūrėtojai beveik visada užimti“ kaip įspėjimą apie būsimus laukimo laikus, o ne kaip efektyvaus išteklių naudojimo įrodymą.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio formalaus eilių modelio, darbuotojų skaičius pagal nuojautą | Greita pradėti; jokio naujo žodyno komandai | Nuosekliai nuvertina, kaip laukimo laikas sprogsta prie pilnos talpos |
| Little dėsnis kaip esamų metrikų sveiko proto patikra | Pigu, nereikia naujų įrankių, greitai pagauna blogas apibrėžtis | Tik tikrina nuoseklumą, pati savaime nediagnozuoja priežasties |
| Pilna eilių simuliacija (atvykimo skirstiniai, keli serveriai) | Tiksliausia laukimo laiko elgesio prognozė esant apkrovai | Reikalauja realių statistinių įgūdžių ir priežiūros, kurios dauguma komandų neišlaikys |
| Panaudojimo sekimas bendriems ištekliams be gilesnio modeliavimo | Paprasta, veiksminga, pagauna vieną didžiausią nekontroliuojamų laukimo laikų priežastį | Nieko nesako, kodėl panaudojimas didelis ar ką daryti dėl pagrindinės priežasties |

Pagrindinė įtampa yra **griežtumas prieš priėmimą**. Pilna eilių simuliacija duoda tiksliausią atsakymą, bet beveik jokia inžinerijos komanda jos nesukurs ir neprižiūrės, o modelis, kuriuo niekas nepasitiki ar neatnaujina, yra blogesnis nei jokio modelio. Little dėsnis ir pagrindinis panaudojimo sekimas paaukoja šiek tiek tikslumo, bet nereikalauja specializuotų statistinių įgūdžių ir tiesiogiai tinka metrikoms, kurias komanda jau renka 2.4–2.6 temoms. Rinkitės tas pigias, priimamas patikras pagal numatytąją tvarką ir rezervuokite pilną simuliaciją retam atvejui, kai vienas bendras išteklius, didelis CI parkas, specializuotas peržiūros telkinys, yra pakankamai brangus investicijai pagrįsti.

## Klausimai aptarti su komanda

1. **Ar mūsų išmatuotas nebaigtas darbas, atvykimo dažnis ir ciklo laikas iš tikrųjų tenkina Little dėsnį, o jei ne, kodėl ne?** Tai greičiausia turima blogos metrikos apibrėžties diagnostika. Perženkite faktinius skaičius kartu, ir jei lygtis maždaug negalioja, atsekite neatitikimą iki konkrečios apibrėžties nenuoseklumo, o ne atmeskite patikrą.

2. **Kurie bendri ištekliai mūsų pristatymo konvejeryje veikia arti pilno panaudojimo ir ar mes tikrai žinome jų panaudojimo skaičių?** Dauguma komandų gali įvardyti išteklių, kuris „visada atrodo užimtas“, bet niekada neišmatavo jo panaudojimo tiesiogiai. Nustatykite du ar tris labiausiai apribotus bendrus išteklius ir gaukite tikrą skaičių kiekvienam.

3. **Ar sulieju sėkmę, nesėkmę ir praleidimą į vieną pralaidumo skaičių ir ką pamatytume, jei juos išskaidytume?** Vienas „užbaigtų elementų“ skaičius gali augti net kai kokybė krenta ar darbas tyliai apleidžiamas. Iš naujo apskaičiuokite neseno laikotarpio pralaidumą kaip tris atskirus skaičius ir aptarkite, ką skaidymas atskleidžia, ko sulietas skaičius slėpė.

4. **Kur mūsų konvejeryje yra tikroji kliūtis, lėčiausias etapas, nustatantis tempą viskam žemiau?** Komandos dažnai investuoja į etapo, kurį lengviausia pagerinti, greitinimą, o ne to, kuris iš tikrųjų riboja bendrą pralaidumą. Nustatykite etapą su blogiausiu didelio panaudojimo ir didelio nesėkmių ar praleidimų dažnio deriniu.

5. **Jei pridėtume talpos mūsų labiausiai apribotam bendram ištekliui, ar laukimo laikas iš tikrųjų pagerėtų, ar paklausa tiesiog išsiplėstų ją užpildyti?** Šis klausimas atskiria tikrą talpos trūkumą nuo paklausos problemos, o atsakymas keičia, ar tinkamas sprendimas yra daugiau darbuotojų, WIP riba ar pakeitimas, kaip darbui teikiama pirmenybė prieš patenkant į eilę.

6. **Ar kada nors perapibrėžėme, kas laikoma „vykdoma“ ar „atvykusia“, taip, kad skydelis atrodytų geriau nepakeitus to, kas iš tikrųjų nutiko darbui?** Verta paklausti sąžiningai ir konkrečiai, su tikrais pavyzdžiais iš pastarųjų metų, o ne traktuoti kaip hipotetinį rūpestį.

## Sektorių perspektyva

**Startuolis.** Su saujele inžinierių dauguma eilių pakankamai trumpos, kad formali eilių analizė būtų perteklinė. Naudingas įprotis mažesnis: pastebėkite, kai vienas žmogus, dažnai vyriausias inžinierius, tapo de facto bendru ištekliumi, kurio visi kiti laukia, ir traktuokite tai kaip panaudojimo problemą, vertą įvardijimo net be jokio formalaus modelio.

**Maža įmonė.** Mažos įmonės komandai retai reikia ko nors sudėtingesnio nei panaudojimo sekimas jos vienam ar dviem tikrai bendriems ištekliams, dažnai vienam peržiūrėtojui ar vienam diegimo konvejeriui, ir stebėjimas taško, kuriame „paprastai prieinamas“ tyliai tampa „paprastai kliūtimi“. Pakanka skaičiuoklės; specializuotų įrankių tokiu mastu nereikia.

**Didelė įmonė.** Bendri ištekliai greitai dauginasi įmonės mastu: centrinė platformos komanda, bendra saugumo peržiūros taryba, bendras CI parkas, aptarnaujantis dešimtis produktų komandų. Tai būtent tie ištekliai, kur panaudojimo sekimas užsidirba savo duoną, nes vienas perkrautas bendras išteklius gali tyliai pabloginti pristatymo laiką kiekvienai nuo jo priklausančiai komandai, o nė vienos atskiros komandos savo metrikos neatskleis priežasties, gyvenančios už jų pačių konvejerio ribų.

**Valdžios sektorius.** Daugiaagentūros ir daugiatiekėjų pristatymo programos dažnai nukreipia darbą per bendras patvirtinimo tarybas, bendrus saugumo akreditavimo procesus ir bendras testavimo aplinkas, kurių nė viena komanda nekontroliuoja ar negali pati pakeisti dydžio. Šių bendrų vartų eilių analizė, atvykimo dažnis, talpa, panaudojimas, dažnai yra aiškiausias turimas įrodymas verslo atvejui pridėti talpos arba pakeisti, kaip darbas grupuojamas prieš pasiekiant vartus.

## Pavyzdžiai

**Didelė įmonė.** Debesų infrastruktūros teikėjo vidinė platformos komanda pastebėjo, kad pakeitimų pristatymo laikas (2.10 tema) pradėjo ilgėti kiekvienoje nuo jos bendro CI parko priklausomoje produktų komandoje, nors nė viena atskira komanda nebuvo pakeitusi savo darbo. Panaudojimo analizė nustatė, kad parkas pagrindinėmis valandomis veikė daugiau nei 90 % užimtas, gerokai už taško, kuriame eilių teorija prognozuoja, kad laukimo laikas auga staigiai, o ne palaipsniui. Platformos komanda pridėjo CI talpos ir įvedė sąžiningo pasidalijimo planavimo politiką, kad nė vienos komandos veiklos šuoliai negalėtų monopolizuoti eilės. Medianinis CI laukimo laikas per mėnesį nukrito daugiau nei perpus, įrodymas, kad kliūtis visą laiką buvo bendra, nematoma eilė.

**Valdžios sektorius.** Nacionalinės leidimų agentūros skaitmeninių paslaugų komanda dvejus metus sekė paraiškų apdorojimą kaip vieną „per savaitę uždarytų bylų“ pralaidumo skaičių, ir skaičius atrodė stabilus. Atidesnė analizė, išskaidžiusi tą skaičių į patvirtintas, atmestas ir pareiškėjų po ilgų vėlavimų apleistas bylas, nustatė, kad apleidimo dažnis per tą patį laikotarpį beveik patrigubėjo, kai patvirtinimai išliko nepakitę. Little dėsnis, pritaikytas bylų nagrinėtojų eilei, parodė, kad nebaigtas darbas išaugo gerokai už tai, ką implikavo komandos nurodytas vidutinis apdorojimo laikas, o tai reiškė, kad bylos tyliai kaupėsi statuse, neskaičiuojamame kaip „laukiantis“. Agentūra pertvarkė savo bylų sekimo apibrėžtis, kad sąžiningai skaičiuotų kiekvieną atvirą bylą, ir pridėjo bylų nagrinėtojų talpos, parinktos laikyti panaudojimą žemiau 85 %, kuri dabar sekama kaip nuolatinis operacinis tikslas šalia pralaidumo skaičiaus.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už pagrindinės eilių analizės taikymą yra ta, kad ji paverčia „konvejeris atrodo lėtas“ konkrečiu, ginamu sprendimu, pridėti atsargos šiam bendram ištekliui, išskaidyti šią sulietą metriką į jos tikras dalis, o ne neaiškiu raginimu „dirbti greičiau“, kuris praleidžia tikrąją priežastį. Aukščiau pateiktas debesų infrastruktūros pavyzdys, perpus sumažintas laukimo laikas dėl talpos ir planavimo sprendimo, o ne individualių komandų elgesio pakeitimo, yra modelis, kurį ši analizė patikimai sukuria: sprendimas beveik visada pigesnis nei prašymas kiekvienai žemiau esančiai komandai judėti greičiau aplink kliūtį, kurios ji nemato.

Priėmimo bendra kaina iš tikrųjų maža. Little dėsniui ir panaudojimo sekimui nereikia jokių naujų įrankių, be tų, kuriuos 2.4–2.6 temos jau prašo rinkti: atvykimo dažnio, nebaigto darbo ir ciklo laiko. Investicija daugiausia analitinė disciplina, skaičių tikrinimas vienas su kitu ir periodiška panaudojimo bendruose ištekliuose peržiūra, kol jie netapo kita organizacijos nepaaiškinta pristatymo laiko regresija.

## Antišablonai ir spąstai

- **Bendro ištekliaus talpos nustatymas tiksliai pagal jo vidutinį atvykimo dažnį:** garantuoja didelį panaudojimą ir nekontroliuojamus laukimo laikus, kai tik paklausa net trumpam netolygi.
- **Tik vidutinio laukimo laiko, niekada procentilio, pateikimas:** paslepia ilgą uodegą, svarbiausią joje laukiantiems žmonėms.
- **Sėkmės, nesėkmės ir praleidimo sulydymas į vieną pralaidumo skaičių:** manipuliavimo vektorius, esantis šios temos širdyje. Komanda, spaudžiama, gali padaryti pralaidumą atrodantį sveiku tyliai leisdama praleidimo dažniui kilti, apleisti bilietai, tyliai atmestos užklausos, darbas, kuris niekada neskaičiuojamas kaip nesėkmė. Apsauginė tvora yra sekti atvykimo, sėkmės, nesėkmės ir praleidimo dažnį kaip keturis atskirus, matomus skaičius, ta pati disciplina, kurios 1.2 tema prašo kiekvienai šios knygos metrikai, kad kylantis praleidimo dažnis negalėtų pasislėpti už plokščios pralaidumo diagramos.
- **„Mūsų žmonės visada užimti“ traktavimas kaip komplimento:** tai didelio panaudojimo simptomas, pagrindinė ilgų, nenuspėjamų laukimo laikų priežastis.
- **„Vykdomo“ perapibrėžimas tyliai sumažinti nebaigtą darbą:** perkelia darbą į neskaičiuojamą būseną, „užblokuota“, „sulaikyta“, nepakeitus, kiek laiko užtrunka užbaigti, ir sugriauna Little dėsnio patikrą, kuri kitaip būtų tai pagavusi.
- **Prielaida, kad eilių modeliui nereikia priežiūros, kai jis sukurtas:** atvykimo modeliai ir talpa nuolat keičiasi, o pasenęs modelis sukuria užtikrintai klaidingas prognozes.

## Brandos modelis

- **1 lygis, Pradinis:** Jokia eilė nematuojama aiškiai; laukimo laikas aptariamas anekdotiškai kaip „atrodo lėta“.
- **2 lygis, Plėtojimas:** Atvykimo dažnis, nebaigtas darbas ir ciklo laikas sekami bent vienam konvejeriui, bet niekada netikrinami pagal Little dėsnį ar panaudojimą bendruose ištekliuose.
- **3 lygis, Standartizavimas:** Little dėsnis yra įprasta nuoseklumo patikra per pristatymo konvejerius, o panaudojimas sekamas aiškiai svarbiausiems bendriems ištekliams.
- **4 lygis, Valdymas:** Sėkmės, nesėkmės ir praleidimo dažnis sekami atskirai kiekvienai reikšmingai eilei, o talpos sprendimuose naudojami panaudojimo tikslai, ne tik vidutinė paklausa.
- **5 lygis, Orkestravimas:** Organizacija modeliuoja savo pagrindinius konvejerius kaip eilių eilę, sistemingai nustato tikras kliūtis ir gali nurodyti konkrečius talpos ar proceso pakeitimus, atliktus dėl eilių analizės, su išmatuotu laukimo laiko pagerėjimu.

## Idėjos diskusijai

1. Pasirinkite vieną iš mūsų pristatymo konvejerių ir patikrinkite, ar jo skaičiai šiandien tenkina Little dėsnį.
2. Įvardykite vieną bendrą išteklių mūsų organizacijoje, kurį dauguma sutiktų esant „visada užimtą“, ir suraskite jo faktinį panaudojimo skaičių.
3. Kaip atrodytų mūsų pralaidumo diagrama, jei išskaidytume ją į praėjusio ketvirčio sėkmės, nesėkmės ir praleidimo dažnius?
4. Jei šiais metais turėtume pridėti talpos tiksliai vienam bendram ištekliui, kuriam ir kokie įrodymai tai pagrįstų?

## Pagrindinės išvados

- **Little dėsnis**, nebaigtas darbas lygus atvykimo dažniui, padaugintam iš ciklo laiko, yra įrodymas, o ne euristika, ir tai pigiausia turima patikra, ar jūsų pristatymo metrikos vidujai nuoseklios.
- **Laukimo laikas auga staigiai, o ne palaipsniui, panaudojimui artėjant prie pilnos talpos.** Traktuokite „visada užimti“ kaip įspėjamąjį ženklą, o ne komplimentą.
- Sekite **atvykimo dažnį, sėkmės dažnį, nesėkmių dažnį ir praleidimo dažnį** atskirai; jų sulydymas į vieną pralaidumo skaičių yra šios temos pagrindinis manipuliavimo vektorius.
- Modeliuokite daugiaetapį konvejerį kaip **eilių eilę** ir investuokite į etapą su blogiausiu didelio panaudojimo ir didelio nesėkmių ar praleidimų dažnio deriniu, o ne į etapą, kurį lengviausia pagerinti.
- Rinkitės pigias, priimamas patikras, **Little dėsnį ir panaudojimo sekimą**, o ne pilną eilių simuliaciją, kurią nedaug komandų išlaikys.

## Šaltiniai ir papildoma literatūra

- Little, John D. C. „A Proof for the Queuing Formula: L = λW.“ *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
