# 1.2 Goodharto dėsnis ir metrikų psichologija

## Apžvalga ir motyvacija

[Goodharto dėsnis](https://en.wikipedia.org/wiki/Goodhart%27s_law), pavadintas ekonomisto Charleso Goodharto vardu, paprastai formuluojamas taip: kai matas tampa tikslu, jis nustoja būti geru matu. Pirminis Goodharto 1975 m. pastebėjimas buvo apie pinigų politiką, tačiau antropologės Marilyn Strathern vėlesnė formuluotė yra ta versija, kurios iš tikrųjų reikia programinės įrangos komandoms, ir būtent šiuo sakiniu grindžiama visa ši knyga. Kiekviena vėlesnių temų metrika, diegimų dažnis, testų aprėptis, pasitenkinimo balai, turi šią riziką, o kiekviena šios knygos rekomendacija yra tam tikra forma strategija jai valdyti.

Mechanizmas nėra paslaptingas. Žmonės reaguoja į paskatas, o metrika, susieta su atlygiu, vertinimu ar reputacija, yra paskata, nesvarbu, ar kas nors to norėjo. Kai komanda sužino, kad „diegimų dažnis“ stebimas, pigiausias būdas pajudinti skaičių ne visada yra numatytasis: vieną prasmingą pakeitimą suskaidyti į penkis smulkius diegimus, ir skaičius auga, nors realiai nieko nepagerėjo. Tai ne istorija apie blogus veikėjus. Paprasti, gerų norų inžinieriai tiksliai taip ir reaguoja į prastai suprojektuotas paskatas, nes elgesį spaudžiant formuoja paskata, o ne už jos slypintis ketinimas.

Didelėms organizacijoms statymai didesni, nes atstumas tarp metrikos projektuotojo ir žmogaus, kurio elgesį ji formuoja, auga kartu su mastu. Komandos vadovas, sukuriantis metriką savo aštuonių žmonių komandai, gali tiesiogiai stebėti manipuliavimą ir greitai pasitaisyti. Metrika, įdiegta šešių šimtų žmonių padalinyje arba paskelbta valdžios veiklos ataskaitoje, kurią skaito įstatymų leidėjai, keliauja per žmonių sluoksnius, kurie niekada nebuvo sutikę jos autoriaus ir turi visas priežastis laikyti metrikos raidę tikslu. Iškraipymas kaupiasi su atstumu, todėl būtent ši tema, o ne vėlesnė, yra knygos svorio centras.

## Pagrindiniai principai

- **Darykite prielaidą, kad kiekviena paskatinta metrika bus apeinama.** Projektuokite prieš tai nuo pirmosios versijos, o ne po to, kai iškraipymas aptiktas.
- **Manipuliavimas yra racionalus, o ne piktavalis.** Žmonės protingai reaguoja į jūsų sukurtą paskatą; kaltinimas dėl to nieko nepataiso.
- **Atstumas nuo metrikos savininko didina iškraipymo riziką.** Kuo toliau skaičius nukeliauja nuo žmogaus, suprantančio jo ketinimą, tuo labiau jis tampa taisyklės raide, o ne dvasia.
- **Santykiai ir intervalai geriau atsispiria manipuliavimui nei neapdoroti skaičiai.** Neapdorotas skaičius apdovanoja apimtį; gerai parinktas santykis apdovanoja tikrąjį elgesį, kurio norite.
- **Apsauginė tvora paskatintai metrikai nėra pasirenkama.** Kiekvienai metrikai, prie kurios pririšate atlygį, reikia suporuotos priešingos metrikos, kuri neturi blogėti.

## Rekomendacijos

### Klasifikuokite kiekvieną metriką pagal paskatų poveikį

Prieš skelbdami metriką bet kur matomai, paklauskite tiesiogiai: ar kieno nors atlygis, vertinimas, reputacija ar biudžetas priklauso nuo to, kad šis skaičius judėtų tam tikra kryptimi? Jei taip, tai paskatinta metrika, ir jai reikia apsauginės tvoros (žemiau), kol ji nepaleidžiama. Jei ne, tai diagnostinė metrika (1.1 tema) ir jos manipuliavimo rizika mažesnė, nors niekada ne nulinė, nes žmonės vis tiek gali formuoti skaičių, pagal kurį tikisi būti vertinami vėliau, net jei šiandien nėra formalios paskatos.

### Rinkitės santykius, rodiklius ir kohortas, o ne neapdorotus skaičius

Neapdorotas skaičius, pavyzdžiui, „uždaryti bilietai“, apeinamas darant daugiau kažko mažos vertės. Santykis, pavyzdžiui, „procentas bilietų, išspręstų per pirmą kontaktą“, apdovanoja pagrindinį elgesį, o ne apimtį. **Kohorta**, grupė, apibrėžta bendru pradžios tašku, pavyzdžiui, visi tam tikros savaitės diegimai, neleidžia blogai naujausiai tendencijai pasislėpti glaudžiai ilgalaikėje agregacijoje. Kai tik renkatės tarp skaičiaus ir rodiklio, fiksuojančio tą patį pagrindinį elgesį, rinkitės rodiklį.

### Kiekvieną paskatintą metriką suporuokite su apsauginė tvora

**Apsauginės tvoros metrika** (angl. guardrail metric) yra suporuota priešinga metrika, kuri neturi blogėti, kol pagrindinė metrika gerėja. Diegimų dažnis poruojamas su pakeitimų nesėkmių dažniu; pristatymo laikas su pabėgusių defektų dažniu; palaikymo komandos aptarnavimo laikas su klientų pasitenkinimu. Apsauginė tvora yra tai, kas padaro pigų manipuliavimą matomai brangiu: komanda, gerinanti paskatintą skaičių blogindama apsauginę tvorą, pagaunama dėl poravimo, o ne dėl sėkmės. Suprojektuokite apsauginę tvorą kartu su pagrindine metrika, niekada ne kaip paskutinę mintį, kai manipuliavimas jau aptiktas.

### Stebėkite keturis klasikinius manipuliavimo modelius

Goodharto dėsnio iškraipymai paprastai pasiskirsto į nedidelį skaičių atpažįstamų formų. **Slenksčio manipuliavimas** optimizuoja iki pat tikslo ir sustoja (95 % testų aprėpties tikslas sukuria smulkius testus, kad pasiektų būtent 95 %, o ne tikrą aprėptį). **Apibrėžties manipuliavimas** keičia tai, kas skaičiuojama, o ne tai, kas vyksta (iš naujo apibrėžiant „išspręsta“ taip, kad būtų pašalinti sunkūs atvejai). **Laiko manipuliavimas** perstumia, kada darbas užfiksuojamas, o ne kada jis įvyko (diegimų sugrupavimas prieš pat užsidarant ataskaitiniam langui). **Pakeitimo manipuliavimas** pateikia metrikos raidę, apleidžiant jos ketinimą (vieno realaus pakeitimo skaidymas į daugybę smulkių, siekiant išpūsti diegimų dažnį). Aiškus šių modelių įvardijimas komandai gerokai palengvina jų pastebėjimą savo skaičiuose.

### Kur galite, atskirkite matavimą nuo atlygio

Stipriausia apsauginė tvora yra struktūrinė: atsieti metriką nuo individualaus atlygio. Metrika, naudojama vien sistemai suprasti, kai jokio žmogaus atlyginimas, įvertinimas ar padėtis nepriklauso nuo jos krypties, patiria daug silpnesnį manipuliavimo spaudimą nei susieta su vertinimu. Todėl 1.1 temos diagnostinio ir vertinamojo skirtumas praktikoje toks svarbus: palaikyti metriką diagnostine dažnai pigiau ir veiksmingiau nei bet koks apsauginių tvorų inžinerijos kiekis, pritaikytas po fakto.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Neapdoroti skaičiai | Paprasta apskaičiuoti ir paaiškinti | Labai lengva apeiti didinant apimtį |
| Santykiai ir rodikliai | Apdovanoja tinkamą elgesį, atsparūs apimties manipuliavimui | Gali paslėpti mažėjančio vardiklio problemą |
| Apsauginės tvoros poravimas | Padaro pigų manipuliavimą matomai brangiu | Padvigubina metrikų, kurias reikia apibrėžti, valdyti ir prižiūrėti |
| Tik diagnostinė (be individualaus atlygio) | Mažiausias manipuliavimo spaudimas iš visų variantų | Silpnesnė tiesioginė motyvacinė svirtis vadovybei |
| Stipriai paskatintos metrikos | Stipri, greita elgesio reakcija | Didelė iškraipymo rizika, dažnai per vieną ataskaitinį ciklą |

Pagrindinė įtampa yra **motyvacinė galia prieš iškraipymo riziką**. Metrikos, kurios elgesį keičia greičiausiai, tiesiogiai susiejant skaičių su atlygiu, yra būtent tos, kurios labiausiai pažeidžiamos Goodharto dėsnio. Išspręskite tai rezervuodami stiprias paskatas rezultatų metrikoms, kurias iš tiesų sunku pigiai apeiti, ir poruodami viską, ką skatinate, su apsauginė tvora, suprojektuota tuo pačiu metu, o ne prisukta po pirmojo iškraipymo.

## Klausimai aptarti su komanda

1. **Kiekvienai metrikai, nuo kurios kieno nors atlygis priklauso, koks pigiausias būdas ją apeiti ir ar šiandien pastebėtume tą manipuliavimą?** Atsisėskite ir sąmoningai suprojektuokite išnaudojimą kiekvienam paskatintam jūsų skydelio skaičiui: kaip racionali, gerų norų komanda galėtų tai padaryti gražiai neatlikdama pagrindinio darbo? Jei negalite įvardyti būdo, kaip pagautumėte tą manipuliavimą, dar nesate pasiruošę skatinti metrikos. Šis pratimas nemalonus, ir tas nemalonumas yra esmė.

2. **Kurios mūsų dabartinės metrikos jau nuslydo į vieną iš keturių manipuliavimo modelių, slenksčio, apibrėžties, laiko ar pakeitimo, niekam to neįvardijus?** Iškraipymas retai skelbiasi pats; jis pasirodo kaip skaičius, atrodantis puikiai, kol pagrindiniai skundai, incidentai ar klientų atsiliepimai pasakoja kitą istoriją. Peržiūrėkite savo skydelį pagal kiekvieną modelį pavadinimu ir sąžiningai pasakykite apie atitikmenis.

3. **Ar kiekviena mūsų skydelio paskatinta metrika turi suporuotą apsauginę tvorą ir ar ji buvo suprojektuota tuo pačiu metu kaip metrika?** Apsauginė tvora, pridėta tik aptikus manipuliavimą, yra taisymas, o ne projektavimo sprendimas, ir ji paprastai atsiranda per vėlai, kad išvengtų pirmojo žalos pasitikėjimui. Audituokite savo paskatintas metrikas būtent dėl šio poravimo.

4. **Kiek ši metrika nukeliauja nuo žmogaus, suprantančio jos ketinimą, iki žmogaus, kurio elgesį ji formuoja?** Metrika, sukurta platformos komandos ir naudojama trimis vadovavimo sluoksniais toliau, arba paskelbta viešoje ataskaitoje, kurią skaito žmonės, niekada nematę instrumentavimo, daug labiau pažeidžiama raidės, o ne dvasios manipuliavimo nei ta, kurią komanda suprojektavo sau. Nubraižykite tą atstumą savo svarbiausioms metrikoms.

5. **Ar kada nors pašalinome paskatą iš metrikos, aptikę, kad ji apeinama, ir kiek mums kainavo pasitikėjimo tai ištaisyti?** Organizacijos dažnai atranda Goodharto dėsnį sunkiuoju būdu, po ketvirčio ar metų iškraipyto elgesio, ir taisymas kainuoja daugiau nei būtų kainavusi prevencija. Atneškite realų incidentą, jei turite, ir aiškiai išgaukite pamoką, o ne tyliai judėkite toliau.

6. **Kur manėme, kad manipuliavimas yra asmeninio sąžiningumo problema, o ne racionali reakcija į prastai suprojektuotą paskatą?** Individų kaltinimas už nuspėjamą reakciją į jūsų sukurtą paskatą retai ką nors ištaiso ir dažnai dar labiau žaloja pasitikėjimą. Pergalvokite kiekvieną prisimenamą manipuliavimo atvejį kaip metrikos projektavimo problemą, o ne žmogaus charakterio problemą, ir paklauskite, koks pertvarkymas būtų to išvengęs.

## Sektorių perspektyva

**Startuolis.** Su maža komanda greičiausia apsauginė tvora yra tiesioginis pokalbis: visi mato skaičių ir iškart klausia „palauk, kodėl jis šoktelėjo“. Tikroji rizika yra tai, kad steigėjas pririša metriką prie finansavimo pasakojimo (augimas bet kokia kaina) be suporuotos apsauginės tvoros, nes išoriniai investuotojai taiko būtent tokį tolimą, didelių statymų spaudimą, kuris daro manipuliavimą patrauklų.

**Maža įmonė.** Paruošti įrankiai dažnai pateikia numatytuosius skydelius, sukurtus aplink skaičius (uždaryti bilietai, aptarnauti skambučiai), nes skaičius lengva apskaičiuoti. Aktyviai paverskite juos rodikliais, kur tik įrankis leidžia, ir atsispirkite pagundai susieti bet kurį vieną skaičių su premija ar vertinimu, pirma neįvardijus jo apsauginės tvoros.

**Didelė įmonė.** Atstumas yra dominuojanti rizika: platformos komandos vidinei diagnozei sukurta metrika paimama trimis valdymo sluoksniais vėliau ir paverčiama KPI, kurio nepažintų niekas iš jį sukūrusiųjų. Valdykite tai aiškiai (1.4 tema): reikalaukite dokumentuotos apsauginės tvoros, kol bet kuri metrika patvirtinama naudoti veiklos vertinime ar vadovų rezultatų kortelėje.

**Valdžios sektorius.** Paskelbti veiklos rodikliai patiria stipriausią manipuliavimo spaudimą iš visų šioje knygoje aptariamų kategorijų, nes praleistas tikslas gali turėti biudžetinių ar politinių pasekmių. Audituokite pačią apibrėžtį nustatytu periodiškumu, o ne tik skaičių, nes klasikinis viešojo sektoriaus manipuliavimo modelis yra tyliai perapibrėžti, kas skaičiuojama (laukiančiųjų sąrašas „išspręstas“ perklasifikuojant, kas laukia), o ne gerinti pagrindinę paslaugą.

## Pavyzdžiai

**Didelė įmonė.** Mažmeninės prekybos technologijų bendrovė nustatė 99 % automatizuotų testų aprėpties tikslą visoms paslaugoms, susietą su komandos kokybės balu, naudojamu ketvirčio peržiūrose. Per du ketvirčius aprėptis pasiekė 99 %, o incidentų dažnis išaugo. Auditas nustatė, kad komandos rašo smulkius testus, tvirtinančius, kad funkcija grįžo nepadariusi išimties, vien dėl aprėpties įrankio, o tikras kraštutinių atvejų testavimas nepagerėjo visai. Sprendimas pakeitė neapdorotą aprėpties tikslą suporuota metrika: aprėptis kartu su mutacijų testavimo balu (4.2 tema), kuris matuoja, ar testai iš tikrųjų pagauna įterptus gedimus, o tai daug sunkiau pigiai apeiti.

**Valdžios sektorius.** Valstijos nedarbo draudimo agentūra buvo vertinama pagal medianinį dienų skaičių iki pirmojo mokėjimo, skelbiamą jos įstatymų leidėjui. Spaudžiama pasiekti tikslą, vienas regioninis biuras pradėjo tyliai perklasifikuoti sunkiau apdorojamas paraiškas kaip „neišsamias“ ir pašalinti jas iš vardiklio, dėl ko paskelbta mediana atrodė puikiai, nors kai kurie pareiškėjai laukė gerokai ilgiau, nei rodė ataskaita. Nepriklausomas pačios apibrėžties, o ne tik skaičiaus, auditas atskleidė šią praktiką. Agentūros sprendimas įšaldė apibrėžtį, viešai paskelbė pašalinimo kriterijus ir pridėjo apsauginės tvoros metriką, sekančią pačią neišsamių paraiškų dalį, kad perklasifikavimo šuolis dabar būtų matomas, o ne paslėptas.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už rimtą Goodharto dėsnio traktavimą yra išvengtas pakartotinis darbas. Organizacija, projektuojanti apsaugines tvoras iš anksto, sugaišta kuklų papildomų pastangų kiekį apibrėždama antrą metriką šalia pirmosios. Organizacija, praleidžianti šį žingsnį, dažnai praleidžia visą ketvirtį ar ilgiau klaidingai nukreiptų pastangų, kol iškraipymas išplaukia, o po to ateina daug sunkesnė kaina: atsukti manipuliuotą elgesį ir atkurti pasitikėjimą skaičiumi. Aukščiau pateiktas mažmeninės prekybos pavyzdys yra tipiškas: pigu išvengti, brangu taisyti.

Apsauginės tvoros bendra nuosavybės kaina nėra nulinė: tai antra metrika, kurią reikia apibrėžti, instrumentuoti ir peržiūrėti. Tačiau ta kaina maža ir fiksuota, palyginti su neribota paskatos kaina, kuri mėnesiais tyliai apdovanoja netinkamą elgesį, kol kas nors pastebi. Kiekviena po šios einanti tema įskaičiuoja tą kompromisą, todėl apsauginių tvorų poravimas pasirodo kaip rekomendacija visoje likusioje knygos dalyje, o ne tik čia.

## Antišablonai ir spąstai

- **Paskatintos metrikos skelbimas be apsauginės tvoros:** vienintelė dažniausia iškraipyto skydelio pagrindinė priežastis šioje knygoje.
- **Manipuliavimo traktavimas kaip asmeninio trūkumo:** kaltina individus už racionalią reakciją į prastai suprojektuotą paskatą ir nieko nepataiso.
- **Auditas skaičiaus, bet niekada apibrėžties:** klasikinė viešojo sektoriaus nesėkmės forma, kai metrika atrodo gerai, nes tyliai pasikeitė, kas skaičiuojama.
- **Prielaida, kad diagnostinė metrika išliks saugi tapusi vertinamąja:** poveikis pasikeičia tą akimirką, kai prisitvirtina atlygis, net jei daugiau nieko apie metriką nepasikeitė.
- **Apsauginės tvoros projektavimas tik po pirmojo manipuliavimo incidento:** taisymas, atkeliaujantis, kai žala pasitikėjimui jau padaryta.
- **Atstumo ignoravimas:** prielaida, kad metrika bus skaitoma taip, kaip numatė jos projektuotojas, kai ji nukeliauja kelis vadovavimo sluoksnius ar viešą ataskaitą toliau nuo jo.

## Brandos modelis

- **1 lygis, Pradinis:** Metrikos skatinamos atsitiktinai, nesvarstant manipuliavimo rizikos, o iškraipymas aptinkamas tik tada, kai kokybė ar pasitikėjimas akivaizdžiai kenčia.
- **2 lygis, Plėtojimas:** Kai kurios komandos atpažįsta manipuliavimą po fakto ir koreguoja neformaliai, tačiau nėra nuoseklios praktikos iš anksto projektuoti apsaugines tvoras.
- **3 lygis, Standartizavimas:** Kiekviena paskatinta metrika visoje organizacijoje prieš patvirtinimą reikalauja dokumentuotos apsauginės tvoros, o keturi manipuliavimo modeliai įvardijami ir mokomi.
- **4 lygis, Valdymas:** Manipuliavimo rizika aktyviai stebima: apibrėžtys periodiškai audituojamos, apsauginių tvorų poros peržiūrimos, ar jos vis dar pagauna iškraipymą, o manipuliavimo incidentai sekami kaip atskira metrika.
- **5 lygis, Orkestravimas:** Organizacija traktuoja Goodharto dėsnį kaip nuolatinį projektavimo apribojimą, automatiškai peržiūrimą, kai tik siūloma nauja metrika, ir gali parodyti konkrečius pertvarkymus, kurie užkirto kelią iškraipymui prieš jam įvykstant, o ne tik po to.

## Idėjos diskusijai

1. Kokia yra svarbiausia metrika mūsų organizacijoje, šiandien neturinti apsauginės tvoros?
2. Ar kada nors matėme skaičių gerėjant, kai pagrindinė tikrovė blogėjo?
3. Kas pastebėtų, jei vienos mūsų viešų metrikų apibrėžtis tyliai pasikeistų?
4. Kuris iš keturių manipuliavimo modelių (slenksčio, apibrėžties, laiko, pakeitimo) labiausiai būdingas mūsų organizacijai?
5. Kiek mums, pasitikėjimo požiūriu, kainuotų sužinoti, kad didelė metrika metus buvo apeinama?

## Pagrindinės išvados

- **Goodharto dėsnis:** matas, tapęs tikslu, nustoja būti geru matu, ir tai valdo kiekvieną šios knygos metriką.
- Manipuliavimas yra **racionali reakcija į paskatą**, o ne charakterio trūkumas; taisykite paskatos dizainą, o ne žmones.
- Rinkitės **santykius, rodiklius ir kohortas**, o ne neapdorotus skaičius, kur tik jie fiksuoja tą patį elgesį.
- Kiekvienai paskatintai metrikai reikia **apsauginės tvoros**, suprojektuotos tuo pačiu metu, o ne pridėtos aptikus iškraipymą.
- Stebėkite keturis manipuliavimo modelius pavadinimu: **slenksčio, apibrėžties, laiko ir pakeitimo manipuliavimas**.
- **Atstumas** tarp metrikos projektuotojo ir žmogaus, kurio elgesį ji formuoja, didina iškraipymo riziką; kur galite, laikykite tą atstumą trumpą.

## Šaltiniai ir papildoma literatūra

- Goodhart, C. A. E., „Problems of Monetary Management: The UK Experience“ (1975): Goodharto dėsnio šaltinis.
- Strathern, Marilyn, „'Improving Ratings': Audit in the British University System“ (1997): plačiai cituojama formuluotė „kai matas tampa tikslu, jis nustoja būti geru matu“.
- *Seeing Like a State*, autorius James C. Scott (kaip įskaitomos metrikos iškraipo sistemas, kurias matuoja, tautų mastu).
- *The Tyranny of Metrics*, autorius Jerry Z. Muller (knygos ilgio analizė apie metrikų fiksaciją ir jos kainą daugelyje profesijų).
- *Lean Analytics*, autoriai Alistair Croll ir Benjamin Yoskovitz (tuščiagarbės ir veiksmingos metrikos bei apsauginių tvorų dizainas startuolio kontekste).
- JAV Vyriausybės atskaitomybės tarnybos (GAO) gairės dėl veiklos matavimo ir GPRA modernizavimo akto: viešojo sektoriaus veiklos ataskaitos ir manipuliavimo rizika.
