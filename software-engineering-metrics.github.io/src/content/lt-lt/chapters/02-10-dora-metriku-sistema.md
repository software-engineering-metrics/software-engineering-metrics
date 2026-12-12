# 2.10 DORA metrikų sistema

## Apžvalga ir motyvacija

**[DORA metrikos](https://dora.dev/guides/dora-metrics/)** kyla iš [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment programos, kelerių metų tyrimo, vėliau paskelbto knygoje *Accelerate*, autorių Nicole Forsgren, Jez Humble ir Gene Kim, apklaususio dešimtis tūkstančių inžinerijos specialistų, siekiant rasti, kurios pristatymo praktikos koreliuoja su organizacijos veikla. Rezultatas buvo keturios metrikos, suporuotos po dvi: diegimų dažnis ir pakeitimų pristatymo laikas matuoja greitį; pakeitimų nesėkmių dažnis ir nepavykusio diegimo atkūrimo laikas, dažnai sutrumpinamas į vidutinį atkūrimo laiką (MTTR), matuoja stabilumą. Tyrimo išvada, padariusi sistemą reikšmingą, buvo ta, kad elitiniai atlikėjai buvo greiti ir stabilūs vienu metu, paneigdami prielaidą, kad greitis ir saugumas keičiami vienas į kitą, ir ta išvada tebėra aiškiausias šios knygos praktinis 1.2 temos apsauginių tvorų poravimo principo pavyzdys: paskatinta greičio metrika, suporuota su stabilumo apsaugine tvora, yra tai, ką geriausiai veikiančios organizacijos iš tikrųjų daro.

Ši knyga aprėpia DORA paskutinę šioje dalyje, sąmoningai, o ne kaip dalies organizuojančią sistemą. Toks išdėstymas nėra tyrimo, kuris tebėra tikrai griežtas ir vertas naudoti, atmetimas. Jis atspindi konkretų, realų apribojimą: DORA matuoja, kaip greitai ir saugiai juda konvejeris, bet nieko nesako apie tai, kas juo juda. Komanda gali skelbti puikius DORA skaičius, kai jos faktinė išvestis tyliai nuslinko link defektų pakartotinio darbo arba badavo techninės skolos ir saugumo darbo pajėgumus, modelis, kurį 2.1–2.4 temų Srauto sistema sukurta konkrečiai išryškinti, o DORA negali matyti. Naudokite DORA taip, kaip ši tema ją pateikia: kaip gerai patvirtintą, siauresnį pamatinį konvejerio mechanikos matą, o ne visą pristatymo sveikatos paveikslą.

Didelėms komandoms DORA likusi, tikra vertė yra palyginamumas. Metrika, nuosekliai apskaičiuota iš konvejerio ir incidentų duomenų, leidžia organizacijai palyginti pristatymo gebėjimus tarp daugelio komandų, dirbančių skirtingose srityse, be obuolių ir apelsinų problemos, kuri kamuoja daugumą tarpkomandinių palyginimų. Įmonių organizacijos vis dar naudoja ją platformos investicijoms prioritetizuoti; valdžios organizacijos vis dar naudoja ją įrodymais pademonstruoti, kad modernizavimo programa išmatuojamai pagerino pristatymo mechaniką. Traktuokite tai kaip tinkamą, ribotą DORA darbą, o ankstesnių šios dalies temų Srauto sistemą naudokite platesniam klausimui, ar apskritai pristatoma tai, kas turi būti pristatoma.

## Pagrindiniai principai

- **DORA matuoja konvejerį, o ne vertę, tekančią juo.** 2.1 tema įvardija šią spragą tiesiogiai; naudokite srauto pasiskirstymą (2.3 tema) pamatyti tai, ko DORA negali.
- **Greitis ir stabilumas matuojami kartu, niekada atskirai.** DORA informuotas skydelis be abiejų pusių iš tikrųjų nenaudoja sistemos.
- **Apibrėžties nuoseklumas svarbesnis už neapdorotą skaičių.** Komanda, judanti iš „vidutinio“ į „aukštą“ veiklos lygį nuosekliai apibrėžtoje metrikoje, yra tikras signalas; dviejų komandų, apskaičiuotų skirtingai, palyginimas nėra.
- **DORA matuoja sistemą, o ne individus.** Šių metrikų taikymas individualiems inžinieriams sugriauna sistemos statistinį pagrindą ir kviečia būtent tą manipuliavimą, nuo kurio įspėja 1.2 tema.
- **Visos keturios metrikos yra tarpininkai, o ne tikslai.** Jos koreliuoja su organizacijos veikla; paties skaičiaus vaikymasis, atsietas nuo tikro pristatymo pagerinimo, sugriauna sistemos paskirtį.

## Rekomendacijos

### Instrumentuokite diegimų dažnį iš konvejerio, skaičiuodami tik gamybos išleidimus

**Diegimų dažnis** matuoja, kaip dažnai komanda sėkmingai išleidžia į gamybą. Skaičiuokite tik sėkmingus gamybos diegimus, instrumentuotus automatiškai iš CI/CD konvejerio duomenų, niekada ne savo pačių pranešamus. Stebėkite būtent pakeitimo manipuliavimą, vieno prasmingo pakeitimo skaidymą į kelis smulkius diegimus vien skaičiui išpūsti, sekdami diegimo dydį šalia dažnio: mažėjantis vidutinis dydis šalia augančio skaičiaus yra aiškiausias ženklas, kad tai vyksta.

### Instrumentuokite pakeitimų pristatymo laiką nuo pirmojo įsipareigojimo iki gamybos

**Pakeitimų pristatymo laikas** matuoja laiką nuo kodo pakeitimo pirmojo įsipareigojimo iki jo sėkmingo diegimo gamyboje. Pateikite ir medianą, ir aukštą procentilį, o ne tik vidurkį, laikydamiesi 1.6 temos nurodymų dėl asimetrinių laiko duomenų, ir stebėkite apibrėžties nuokrypį bet kuriame gale, kuris pagražina skaičių be jokio tikro pagerėjimo.

### Apibrėžkite pakeitimų nesėkmių dažnį raštu, prieš lygindami komandas

**Pakeitimų nesėkmių dažnis** matuoja diegimų, sukeliančių nesėkmę, reikalaujančią taisymo, atšaukimo, skubaus pataisymo ar incidento, procentą. Tai sunkiausia iš keturių apibrėžti nuosekliai, nes „nesėkmė“ nėra savaime objektyvi. Sutarkite dėl užrašytos apibrėžties prieš lygindami komandas; be jos akivaizdžiai sąžiningas palyginimas gali smarkiai klaidinti. Stebėkite įtartinai greitą pagerėjimą be pagrindinio proceso pokyčio už jo, aiškiausią apibrėžties manipuliavimo, o ne tikros pažangos ženklą.

### Matuokite atkūrimo laiką nuo aptikimo, o ne nuo diegimo įvykio

**Nepavykusio diegimo atkūrimo laikas** matuoja, kiek laiko užtrunka atkurti paslaugą, kai diegimas sukelia nesėkmę. Pradėkite laikrodį nuo aptikimo, o ne nuo paties diegimo įvykio, kad skaičius atspindėtų tikrą atkūrimo vėlavimą, o ne stebėjimo spragą. Investuokite būtent į automatizuotą atšaukimo galimybę, vieną dažniausią svertą šiai metrikai pagerinti tikrai, o ne per anksti paskelbiant incidentą išspręstu.

### Naudokite srauto metrikas, o ne DORA, diagnozuoti, kodėl skaičius pasikeitė

Kai DORA metrika pasislenka, vien keturi skaičiai retai paaiškina kodėl. Naudokite ciklo laiko skaidymą (2.6 tema), srauto apkrovą (2.4 tema) ir srauto pasiskirstymą (2.3 tema) kaip diagnostinį sluoksnį po DORA suvestiniais skaičiais ir niekada nenaudokite DORA metrikos individualioje veiklos peržiūroje, vienintelis žalingiausias šios sistemos piktnaudžiavimas.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Pilna DORA sistema, visos keturios metrikos suporuotos | Tyrimais patvirtinta, atspari manipuliavimui per poravimą, leidžia sąžiningą tarpkomandinį palyginimą | Nieko nesako apie tai, kokia vertė pristatoma; tam paveikslui reikia Srauto sistemos šalia |
| DORA kaip vienintelis šios dalies organizuojantis metrikų rinkinys | Paprasta, pažįstama daugumai inžinerijos vadovų | Visiškai praleidžia vertės mišinio klausimą, šios knygos priežastis, kodėl ji čia deprioritetizuota |
| DORA plius Srauto sistema kartu | Matoma ir konvejerio mechanika, ir vertės mišinys | Reikalauja prižiūrėti du metrikų žodynus vietoj vieno |
| DORA, taikoma individualiu lygiu | Kai kuriems vadovams atrodo tiesiogiai veiksminga | Sugriauna sistemos statistinį pagrįstumą; stipri Goodharto dėsnio rizika |

Pagrindinė įtampa yra **mechaninis griežtumas prieš verslo įskaitomumą**. DORA keturios metrikos tiksliai apibrėžtos ir tyrimais patvirtintos, todėl jos puikiai tinka konvejerio veiklai tarp komandų lyginti, bet tas pats tikslumas siaurai apribotas paties konvejerio ir nieko nesako, ar juo teka tinkamas darbas. Išspręskite įtampą išlaikydami DORA kaip konvejerio sveikatos pamatinį sluoksnį, 2.10 temos tinkamą vietą šios knygos struktūroje, o ankstesnių šios dalies temų Srauto sistemą naudodami verslui nukreiptam vertės mišinio klausimui, o ne bandydami priversti DORA atsakyti į klausimą, kuriam ji niekada nebuvo skirta.

## Klausimai aptarti su komanda

1. **Ar instrumentuojame visas keturias DORA metrikas iš konvejerio, ar kai kurios iš jų yra savo pačių pranešti įverčiai?** Sistema, pastatyta ant objektyvaus, tyrimais patvirtinto matavimo, praranda didžiąją dalį savo vertės tą akimirką, kai skaičius tampa geriausiu spėjimu. Audituokite kiekvienos metrikos faktinį duomenų šaltinį (1.5 tema).

2. **Ar visos komandos, kurias lyginame naudodami DORA metrikas, dalijasi tomis pačiomis diegimo, pakeitimo ir nesėkmės apibrėžtimis?** Palyginimas tarp komandų su skirtingomis apibrėžtimis iš tikrųjų nėra palyginimas ir gali sukelti nesąžiningus sprendimus apie santykinę veiklą.

3. **Ar kas nors mūsų organizacijoje naudojo DORA metriką individualioje veiklos peržiūroje, formaliai ar neformaliai?** Tai vienintelis žalingiausias sistemos piktnaudžiavimas ir dažnai vyksta tyliai. Paklauskite tiesiogiai ir būkite pasirengę nemaloniam, bet būtinam atsakymui.

4. **Ar mūsų DORA skaičiai galėtų būti puikūs, kai mūsų srauto pasiskirstymas (2.3 tema) tyliai nuslinko link pakartotinio darbo ar toliau nuo funkcijų?** Tai būtent spraga, kurios vien DORA negali matyti. Paimkite abu skaičių rinkinius kartu ir patikrinkite, ar jie pasakoja nuoseklią istoriją.

5. **Kai viena iš mūsų DORA metrikų pasislenka, ar turime srauto metrikų diagnostiką paaiškinti kodėl?** Vien DORA skaičius pasako, kad kažkas pasikeitė, o ne kas. Patikrinkite, ar jūsų komandos gali atsakyti „kodėl šį mėnesį pailgėjo pristatymo laikas“ duomenimis, ar tik spėlionėmis.

6. **Kaip pasikeistų mūsų keturi DORA skaičiai, jei sąmoningai bandytume apeiti kiekvieną, ir ar pastebėtume?** Pereikite diegimų dažnį, pristatymo laiką, pakeitimų nesėkmių dažnį ir atkūrimo laiką po vieną, praktinis 1.2 temos pagrindinės disciplinos taikymas šiai konkrečiai sistemai.

## Sektorių perspektyva

**Startuolis.** DORA greičio metrikos paprastai ateina natūraliai mažai komandai, jau dažnai diegiančiai; sunkesnė disciplina yra instrumentuoti pakeitimų nesėkmių dažnį ir atkūrimo laiką sąžiningai, o ne daryti prielaidą dėl stabilumo, nes niekas dar nesugedo blogai. DORA suporavimas net su neformaliu srauto elementų padalijimu (2.2 tema) anksti apsaugo nuo klaidingo pristatymo sveikatos pojūčio kūrimo aplink vien konvejerio greitį.

**Maža įmonė.** Dauguma šiuolaikinių CI/CD ir versijų kontrolės platformų eksportuoja diegimų dažnio ir pristatymo laiko duomenis su minimaliu nustatymu; diegimų susiejimas su incidentais pakeitimų nesėkmių dažniui paprastai reikalauja daugiau rankinių pastangų. Pradėkite nuo dviejų greičio metrikų ir pridėkite stabilumo sekimą, kai tik egzistuoja neformalus incidentų žurnalas, su kuriuo galima susieti.

**Didelė įmonė.** DORA didžiausia likusi vertė tokiu mastu yra sąžiningas, nuoseklus tarpkomandinis palyginimas platformos investicijų sprendimams. Standartizuokite apibrėžtis visoje organizacijoje (1.4 tema), automatizuokite instrumentavimą centralizuotai ir suporuokite kiekvieną DORA ataskaitą su srauto pasiskirstymo vaizdu, kad vadovybė matytų ir konvejerio greitį, ir vertės mišinį kartu, o ne vieną be kito.

**Valdžios sektorius.** DORA metrikos vis dar suteikia modernizavimo programai ginamą, tyrimais pagrįstą būdą parodyti pristatymo mechanikos pagerėjimą priežiūros institucijoms. Praneškite visas keturias metrikas kartu, niekada neišrinkdami pataikaujančios pusės, ir suporuokite jas su srauto pasiskirstymu, kad ataskaita taip pat atsakytų į sunkesnį, svarbesnį klausimą, ką greitesnis konvejeris iš tikrųjų pristato.

## Pavyzdžiai

**Didelė įmonė.** Didelės telekomunikacijų bendrovės platformos modernizavimo programa nuosekliai instrumentavo visas keturias DORA metrikas keturiasdešimtyje produktų komandų ir parodė tikrą judėjimą iš žemo veiklos lygio į aukšto veiklos lygio juostas per aštuoniolika mėnesių, diegimų dažnis išaugo maždaug dešimt kartų, pristatymo laikas sumažėjo nuo savaičių iki dienų, pakeitimų nesėkmių dažnis išliko plokščias. Valdybos narys, peržiūrėdamas pristatymą, uždavė klausimą, į kurį vien DORA skaičiai negalėjo atsakyti: kiek to greitesnio pristatymo buvo nauja kliento vertė, palyginti su pakartotiniu darbu. Inžinerijos organizacija neturėjo atsakymo, kol kitą ketvirtį nepriėmė srauto elementų klasifikavimo, kuris parodė, kad funkcijų darbas iš tikrųjų sumažėjo kaip bendros išvesties dalis, nors DORA greičio skaičiai gerėjo, išvada, kuri pakeitė programos kitų metų prioritetus.

**Valdžios sektorius.** Valstijos vyriausybės IT modernizavimo biuras priėmė DORA metrikas kaip sutarties sąlygą kelių konkuruojančių tiekėjų komandų pristatymo gebėjimams palyginti, veiksmingas sistemos palyginamumo panaudojimas. Vieno tiekėjo aukštas diegimų dažnis, kai kartu buvo pareikalauta pakeitimų nesėkmių dažnio, pasirodė koreliuojantis su beveik tris kartus didesniu nesėkmių dažniu nei jo kolegų, informacija, kuri tiesiogiai informavo biuro sutarties atnaujinimo sprendimą. Biuras vėliau pridėjo srauto pasiskirstymo reikalavimą prie tų pačių sutarčių, kai atrado, kad tiekėjas su geriausiais DORA skaičiais taip pat buvo tas, kuris skyrė mažiausią pajėgumų dalį saugumo taisymo darbui, kurio sutartis konkrečiai reikalavo.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už gerą DORA priėmimą jos tinkamose ribose yra ginamas, įrodymais pagrįstas atsakymas į klausimą „ar mūsų pristatymo konvejeris tampa greitesnis ir saugesnis“, kuris tebėra vienas patikimiausiai atsakomų inžinerijos klausimų. Tas atsakymas pagrindžia platformos ir įrankių investicijas realiais skaičiais ir leidžia vadovybei palyginti konkuruojančias investicijas sąžiningai, nuosekliai, tiksliai taip, kaip visada.

Bendra nuosavybės kaina yra integravimo darbas, susiejantis diegimo įvykius su incidentų įrašais pakeitimų nesėkmių dažniui ir atkūrimo laikui, nebanalus didelėje, heterogeniškoje įrankių aplinkoje. Papildoma DORA suporavimo su ankstesnių šios dalies temų Srauto sistema kaina yra palyginti maža, nes srauto elementų klasifikavimas yra ataskaitų teikimo konvencija, uždėta ant esamo darbo, o ne lygiagreti matavimo sistema, o grąža, pagavimas būtent vertės mišinio aklosios zonos, kurią iliustruoja aukščiau pateiktas telekomunikacijų pavyzdys, verta tos kukliai papildomos investicijos.

## Antišablonai ir spąstai

- **DORA traktavimas kaip viso pristatymo sveikatos paveikslo:** manipuliavimo vektorius, kuriam atremti sukurtas šios temos išdėstymas. Organizacija gali pateikti tikrai puikius DORA skaičius, greitus, dažnus, stabilius diegimus, kai jos faktiškai pristatoma vertė tyliai pasislinko link pakartotinio darbo ar toliau nuo funkcijų, ir vien DORA keturios metrikos to poslinkio niekada neatskleis, nes jos niekada nebuvo sukurtos jam matuoti. Apsauginė tvora yra suporuoti kiekvieną DORA ataskaitą su srauto pasiskirstymu (2.3 tema), kad greitas, stabilus konvejeris, pristatantis netinkamą darbo mišinį, būtų matomas, o ne supainiotas su tikra pristatymo sveikata.
- **Tik greičio pusės DORA pranešimas:** sugriauna sistemos pagrindinę išvadą, kad greitis ir stabilumas juda kartu aukštos veiklos komandose.
- **DORA metrikų naudojimas individualiose veiklos peržiūrose:** sugriauna sistemos statistinį pagrįstumą ir kviečia stiprų manipuliavimą.
- **Komandų su nenuoseklių apibrėžčių palyginimas:** sukuria palyginimus, kurie atrodo sąžiningi, bet nėra.
- **Savo pačių praneštų DORA skaičių, o ne konvejeryje instrumentuotų:** įneša būtent tą šališkumą, kurį sistema sukurta pašalinti.
- **DORA traktavimas kaip diagnostinės, o ne suvestinės:** palieka komandą nepajėgią paaiškinti, kodėl skaičius pasikeitė, be srauto metrikų sluoksnio po juo.

## Brandos modelis

- **1 lygis, Pradinis:** DORA metrikos, jei apskritai sekamos, yra savo pačių pranešamos, nenuosekliai apibrėžtos ir niekada nesuporuotos su srauto duomenimis.
- **2 lygis, Plėtojimas:** Kai kurios komandos instrumentuoja DORA iš konvejerio, bet apibrėžtys skiriasi ir nėra srauto pasiskirstymo atitikmens patikrinti.
- **3 lygis, Standartizavimas:** Visos keturios DORA metrikos instrumentuojamos nuosekliai iš konvejerio ir incidentų duomenų, su bendromis apibrėžtimis, ir reguliariai rodomos šalia srauto pasiskirstymo.
- **4 lygis, Valdymas:** DORA ir srauto metrikos peržiūrimos kartu kaip standartinė pora kiekviename organizacijos lygyje, o DORA niekada nenaudojama individualiam vertinimui.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius atvejus, kai srauto pasiskirstymas pagavo vertės mišinio problemą, kurią puikūs DORA skaičiai vieni paslėpė, ir sąmoningai naudoja abi sistemas skirtingiems klausimams, į kuriuos kiekviena atsako.

## Idėjos diskusijai

1. Kur mūsų keturios DORA metrikos šiuo metu mus iš tikrųjų pastato veiklos lygių spektre?
2. Ar mūsų DORA skaičiai galėtų atrodyti puikiai, kai mūsų srauto pasiskirstymas tyliai nuslinko? Ar kada nors tikrinome?
3. Ar kas nors kada nors panaudojo DORA skaičių individui vertinti, net neformaliai?
4. Jei konkurentas paskelbtų savo DORA skaičius, ar mūsų palankiai palyginamų ir ar tas palyginimas iš tikrųjų pasakytų, kas pristato daugiau tikros vertės?

## Pagrindinės išvados

- DORA keturios metrikos, **diegimų dažnis, pristatymo laikas, pakeitimų nesėkmių dažnis ir atkūrimo laikas**, pagal dizainą poruoja greitį su stabilumu ir tebėra tikrai tyrimais patvirtintos.
- Ši knyga deda DORA **paskutinę šioje dalyje**, nes ji matuoja konvejerį, o ne vertę, tekančią juo; suporuokite ją su srauto pasiskirstymu (2.3 tema) pilnesniam paveikslui.
- Pagrindinis šios temos manipuliavimo vektorius yra **puikių DORA skaičių supainiojimas su pilna pristatymo sveikata**; apsauginė tvora yra visada pranešti DORA šalia srauto pasiskirstymo.
- **Niekada nenaudokite DORA metrikų individualiose veiklos peržiūrose**; sistemos pagrįstumas priklauso nuo sistemos, o ne individualaus matavimo.
- Naudokite **srauto metrikas kaip diagnostinį sluoksnį** po DORA suvestiniais skaičiais, kai viena iš jų pasislenka.

## Šaltiniai ir papildoma literatūra

- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
