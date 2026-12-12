# 7.1 Generatyvaus dirbtinio intelekto paradigmos poslinkis

## Apžvalga ir motyvacija

Didžiąją programinės įrangos inžinerijos istorijos dalį kodo rašymas buvo pakankamai lėtas ir reikalaujantis pastangų, kad neapdorota išvesties apimtis, parašytos eilutės, įkėlimai, pristatytos funkcijos, bent laisvai koreliavo su tikromis pastangomis ir, netobulai, su tikra verte. Ta koreliacija niekada nebuvo tobula, 3.4 tema paskyrė visą temą tam, kodėl aktyvumo metrikos klaidina net ir prieš dirbtinio intelekto pasaulyje, bet ji buvo pakankamai stipri, kad daug organizacijų sukūrė metrikų programas, remdamosi numanoma prielaida, kad daugiau sukurto kodo paprastai reiškia daugiau nuveikto darbo. [Generatyvaus dirbtinio intelekto](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) kodavimo asistentai tą prielaidą sulaužė lemiamai: įrankis dabar gali per sekundes sukurti didelį, patikimai atrodantį kodo kiekį, už trupinį ankstesnės kainos, ir tas kiekis vienas pats beveik nieko nepasako apie tai, ar gautas kodas veikia, ar jį galima prižiūrėti, ar jis tarnauja kokiam nors tikram tikslui.

Pagrindinis šios temos teiginys yra tas, kad tai paradigmos poslinkis, o ne laipsniškas įrankių pokytis. Paradigmos poslinkis keičia tai, ką jūsų esami prietaisai iš tikrųjų matuoja, o ne tik kokias reikšmes jie praneša. Greitamatis vis dar matuoja greitį, pakeitus automobilio variklį; kelios šios knygos metrikos šio perėjimo taip švariai nepergyvena. Diegimų dažnis (2.10 tema) gali išaugti, nes dirbtinis intelektas pagreitino tikrai vertingą darbą, arba nes dirbtinis intelektas padarė trivialiai lengva generuoti daug mažų, mažos vertės pakeitimų; vien skaičius nebegali atskirti šių dviejų, kaip daugiausia, su tinkama atsarga, galėdavo anksčiau. Ta pati logika dar didesne jėga taikoma neapdorotiems įkėlimų skaičiams, kodo eilutėms ir sujungimo užklausų apimčiai, kuriuos visus 3.4 tema jau perspėjo kaip individualias metrikas, dabar sustiprintus į riziką, svarbią ir komandos, ir organizacijos lygiu.

Didelėms komandoms šis poslinkis atėjo greičiau, nei daugumos organizacijų matavimo praktika galėjo prie jo prisitaikyti, ir spraga tarp diegimo greičio ir matavimo prisitaikymo yra ta vieta, kur gyvena tikroji šios dalies rizika. Įmonių organizacijos, toliau pranešančios iki dirbtinio intelekto eros aktyvumo metrikas be koregavimo, rizikuoja švęsti metriką, kuri tyliai nustojo koreliuoti su verte; valdžios organizacijoms, vertinančioms investicijas į dirbtinio intelekto įrankius, reikia blaiviai suprasti, kurios metrikos tebėra patikimos ir kurios nebe, prieš įsipareigojant pirkimo ar politikos sprendimams, pagrįstiems pasenusiomis matavimo prielaidomis.

## Pagrindiniai principai

- **Tai paradigmos poslinkis tame, ką metrikos matuoja, o ne laipsniškas pokytis.** Kai kurios esamos metrikos tyliai nustojo reikšti tai, ką reiškė anksčiau.
- **Išvesties apimtis niekada nebuvo patikimas vertės pakaitalas, o dabar ji tapo aktyviai nepatikima.** 3.4 temos įspėjimas visada buvo teisingas; šis poslinkis daro jo ignoravimą gerokai brangesnį.
- **Spraga tarp dirbtinio intelekto diegimo greičio ir matavimo prisitaikymo greičio yra tikroji rizika.** Organizacijos diegia įrankius greičiau, nei persvarsto savo metrikas.
- **Ne kiekviena šios knygos metrika paveikta vienodai.** Rezultatų metrikos (5 dalis) yra gerokai atsparesnės šiam poslinkiui nei aktyvumo ir neapdorotos išvesties metrikos.
- **Šis poslinkis yra visos pramonės ir tebesitęsia, o ne vienkartinis koregavimas.** Tikėkitės tolesnių pokyčių, kai įrankiai ir jų diegimo modeliai toliau vystosi.

## Rekomendacijos

### Aiškiai audituokite savo esamą metrikų rinkinį dėl tinkamumo dirbtinio intelekto erai

Peržiūrėkite savo dabartinį skydelį ir kiekvienai metrikai tiesiogiai paklauskite: ar komanda, intensyviai naudojanti dirbtinio intelekto pagalbą, bet nesukurianti daugiau tikros vertės nei anksčiau, parodytų pagerėjusį šios metrikos rodmenį. Aktyvumo skaičiai, įkėlimų dažnis ir neapdorotas diegimų dažnis (be suporuotos stabilumo apsauginės tvoros, 2.10 tema) yra labiausiai pažeidžiami. Rezultatų metrikos iš 5 dalies, ištrūkusių defektų dažnis, funkcijų priėmimas, verslo rezultatai, yra palyginti atsparios, nes jos matuoja faktinį rezultatą, o ne jį sukūrusio aktyvumo apimtį.

### Iš naujo ištirkite diegimų dažnį ir pristatymo laiką specialiai, su padidintu apsauginių tvorų dėmesiu

2.10 tema jau perspėjo apie pakeitimo manipuliavimą, prasmingo darbo skaidymą į trivialius diegimus skaičiui išpūsti. Generatyvus dirbtinis intelektas daro šį konkretų manipuliavimo modelį dramatiškai pigesnį ir lengvesnį sukurti, net netyčia, nes dirbtinio intelekto padedami trivialūs pakeitimai dabar beveik nemokami generuoti. Sugriežtinkite savo pakeitimų nesėkmių dažnio apsauginę tvorą (2.10 tema) konkrečiai proporcingai tam, kiek intensyviai komanda priėmė dirbtinio intelekto padedamą kūrimą, ir stebėkite diegimų dydžio tendencijas dar atidžiau nei anksčiau.

### Traktuokite kodo peržiūros pajėgumą kaip naują, kritinę kliūtį

Jei dirbtinio intelekto pagalba dramatiškai padidina peržiūrai siūlomo kodo apimtį, peržiūros etapas (2.9 tema), jau dažnai didžiausias laukimo laiko prisidėjėjas pristatymo grandinėje, tampa dar aštresniu apribojimu. Peržiūrėtojas, kurio prašoma įvertinti daug didesnę dirbtinio intelekto sugeneruoto kodo apimtį tokiu pat tempu kaip anksčiau, neišvengiamai arba sulėtins grandinę, arba sumažins peržiūros gylį, tą pačią „antspaudo“ riziką, nuo kurios 2.9 tema jau įspėjo, dabar esant gerokai didesniam spaudimui. Stebėkite peržiūros gylio ir kokybės apsaugines tvoras su padidintu dėmesiu, augant dirbtinio intelekto sugeneruoto kodo apimčiai.

### Nemanykite, kad dirbtinio intelekto sugeneruotas kodas turi tokį patį defektų profilį kaip žmogaus rašytas

Ankstyvi įrodymai ir praktikų patirtis rodo, kad dirbtinio intelekto sugeneruotas kodas gali turėti kitokį defektų profilį nei žmogaus rašytas: patikimai atrodanti, bet subtiliai klaidinga logika, užtikrintai sugeneruotas, bet neteisingas kraštinių atvejų tvarkymas ar kodas, kuris praeina paviršutinišką peržiūrą, nes atrodo idiomatiškas ir pagrįstas, bet nebuvo iš tikrųjų apmąstytas su tikru sistemos konkretaus konteksto supratimu. Traktuokite tai kaip hipotezę, verta aktyviai tikrinti pagal savo pačios ištrūkusių defektų duomenis (5.1 tema), žymėdami defektus pagal tai, ar kilmės kodas buvo iš esmės dirbtinio intelekto sugeneruotas, o ne darydami prielaidą, kad istoriniai defektų dažnio ryšiai, aplink kuriuos jūsų organizacija sukūrė savo kokybės praktikas, vis dar galioja nepakitę.

### Aiškiai atnaujinkite savo metrikų chartiją ir valdymo procesą šiam poslinkiui

Laikydamiesi 1.4 temos valdymo disciplinos, neleiskite šiam poslinkiui nutikti jūsų metrikų programai pasyviai. Aiškiai persvarstykite savo metrikų chartiją, įvardydami, kurioms metrikoms reikia naujų apsauginių tvorų, kurias reikia nutraukti ir kurios lieka patikimos, kaip sąmoningą valdymo sprendimą, o ne netirtą nuslinkimą. Dokumentuokite pagrindimą, nes tai būtent tokio tipo apibrėžimo ir konteksto poslinkis, apie kurį 1.4 tema įspėja, kad kitaip jis gali įvykti tyliai ir būti atrastas tik daug vėliau.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Toliau pranešti iki dirbtinio intelekto metrikas nepakeistas | Jokio sutrikdymo, pažįstamos ataskaitos | Rizikuoja švęsti metrikas, kurios tyliai nustojo koreliuoti su verte |
| Pilnas metrikų rinkinio auditas ir sąmoninga peržiūra | Atkuria patikimą matavimą | Reikalauja tikrų analitinių pastangų ir organizacinių pokyčių valdymo |
| Visiškai atsisakyti aktyvumo ir išvesties metrikų | Tiesiogiai pašalina labiausiai pažeidžiamą riziką | Praranda tam tikrą teisėtai naudingą kontekstinį signalą (3.4 temos išlyga) |
| Sugriežtinti apsaugines tvoras be pilno audito | Greičiau įgyvendinti | Gali praleisti metrikas, kurių ekspozicija mažiau akivaizdi nei aiškiausių atvejų |

Pagrindinė įtampa yra **matavimo tęstinumas prieš matavimo pagrįstumą**. Organizacijos suprantamai nori toliau pranešti pažįstamas metrikas pažįstamais būdais, nes metrikų programos keitimas turi realią organizacinę kainą ir sutrikdymą. Bet toliau pranešti metriką, kuri tyliai nustojo matuoti tai, ką matuodavo, yra blogiau nei sutrikdymas, tai aktyvus klaidinimas. Išspręskite įtampą traktuodami tai kaip būtent tokį sąmoningą, dokumentuotą valdymo pokytį, kurį aprašo 1.4 tema, trumpuoju laikotarpiu sutrikdantį, bet būtiną organizacijos metrikoms išlaikyti sąžiningoms.

## Klausimai aptarti su komanda

1. **Kiekvienai mūsų skydelio metrikai, ar komanda, intensyviai naudojanti dirbtinio intelekto pagalbą, bet nesukurianti daugiau tikros vertės, parodytų pagerėjusį rodmenį?** Peržiūrėkite savo metrikas aiškiai su šiuo testu; tos, kurios jo neišlaiko, yra jūsų aukščiausio prioriteto kandidatės peržiūrėtoms apsauginėms tvoroms ar nutraukimui.

2. **Ar mūsų diegimų dažnis ar įkėlimų apimtis išaugo nuo dirbtinio intelekto kodavimo pagalbos priėmimo ir ar patikrinome, ar pakeitimų nesėkmių dažnis ar defektų dažnis pasikeitė atitinkamai?** Ištraukite faktinius suporuotus duomenis, o ne darykite prielaidą apie teigiamą ar neigiamą rezultatą.

3. **Ar mūsų kodo peržiūros pajėgumas neatsilieka nuo bet kokio dirbtinio intelekto padedamo kodo apimties padidėjimo, ar peržiūros gylis tyliai nyksta didėjant spaudimui?** Patikrinkite peržiūros etapo metrikas (2.9 tema) konkrečiai dėl „antspaudo“ rizikos stiprėjimo požymių.

4. **Ar žymime defektus pagal tai, ar kilmės kodas buvo iš esmės dirbtinio intelekto sugeneruotas, ir jei taip, ką tie duomenys iki šiol rodo?** Jei šiuo metu to nežymite, aptarkite, ko reikėtų pradėti, nes šie duomenys tiesiogiai svarbūs tam, ar jūsų istorinės kokybės prielaidos vis dar galioja.

5. **Ar sąmoningai persvarstėme savo metrikų chartiją (1.4 tema) atsižvelgdami į šį poslinkį, ar mūsų matavimo praktika tiesiog tęsėsi nepakitusi?** Jei sąžiningas atsakymas yra pastarasis, ta spraga yra būtent tai, ką ši tema rekomenduoja uždaryti pirmiausia.

6. **Kaip atrodytų, jei mūsų organizacija būtų užklupta netikėtai dėl šio poslinkio, švęsdama metriką, kuri jau buvo nustojusi reikšti tai, ką manėme?** Šis konkretus, šiek tiek nepatogus minties eksperimentas padeda motyvuoti auditą, kurį ši tema rekomenduoja prieš, o ne po, to scenarijaus iš tikrųjų atsitikimo.

## Sektorių perspektyva

**Startuolis.** Greitas dirbtinio intelekto įrankių priėmimas yra dažnas ir dažnai tikras konkurencinis pranašumas, bet tas pats greitis, kuris daro priėmimą patrauklų, daro netirtą metrikų nuslinkimą labiau tikėtiną. Susikurkite įprotį tikrinti rezultatų metrikas (5 dalis) kartu su bet kokiais efektyvumo laimėjimais, kuriuos pranešate iš dirbtinio intelekto priėmimo, o ne pranešti vien greičio pagerėjimus.

**Maža įmonė.** Dirbtinio intelekto kodavimo pagalba gali prasmingai išplėsti mažos komandos pajėgumą, bet atsispirkite pagundai pranešti neapdorotą išvesties padidėjimą kaip nedviprasmišką sėkmę netikrinant kokybės apsauginių tvorų; maža komanda turi mažiau pajėgumo sugerti neaptiktą kokybės problemą nei didesnė organizacija su daugiau pertekliaus.

**Didelė įmonė.** Šios rizikos mastas čia reikšmingai didėja, nes dirbtinio intelekto priėmimas dešimtyse ar šimtuose komandų vienu metu gali pakeisti metrikų pagrįstumą visoje organizacijoje, kol nė viena atskira komanda nepastebi modelio lokaliai. Atlikite metrikų rinkinio auditą, kurį rekomenduoja ši tema, organizacijos lygiu, o ne tik komanda po komandos, ir atnaujinkite valdymą (1.4 tema) centralizuotai ir aiškiai.

**Valdžios sektorius.** Viešojo sektoriaus organizacijos dažnai priima naujas technologijas atsargiau, bet metrikos ir lyginamieji standartai, naudojami vertinti valdžios technologijų programas, dažnai imami iš privačiojo sektoriaus pramonės duomenų arba su jais lyginami, kurie patys keičiasi dėl to paties spaudimo. Aiškiai supraskite, kurie pramonės lyginamieji standartai, su kuriais lyginatės, buvo paveikti šio poslinkio, prieš juos naudojant lūkesčiams nustatyti ar veiklai vertinti.

## Pavyzdžiai

**Didelė įmonė.** Finansinių technologijų bendrovės inžinerijos vadovybė pastebėjo, kad diegimų dažnis išaugo beveik 40 % per du ketvirčius po plataus dirbtinio intelekto kodavimo asistentų priėmimo, ir iš pradžių pranešė apie tai valdybos pristatyme kaip apie tiesioginį produktyvumo laimėjimą. Atidesnė tolesnė analizė, paskatinta skeptiško valdybos nario klausimo, ar kokybė buvo patikrinta, nustatė, kad pakeitimų nesėkmių dažnis išaugo beveik tiek pat, kiek diegimų dažnis, visiškai panaikindamas akivaizdų laimėjimą, kai suporuota stabilumo metrika buvo iš tikrųjų ištirta. Bendrovės peržiūrėtos ataskaitos dabar pateikia diegimų dažnį ir pakeitimų nesėkmių dažnį kartu aiškiai, kai tik pateikiami dirbtinio intelekto padedamo produktyvumo teiginiai, išvengiant ankstesnio, vos nepaviešinto, klaidinančio teiginio.

**Valdžios sektorius.** Valstijos vyriausybės IT departamentas, bandomuoju būdu išbandęs dirbtinio intelekto kodavimo pagalbą dalyje savo inžinerijos komandų, nustatė, kad neapdorota kodo išvestis vienam inžinieriui reikšmingai išaugo, skaičius, iš pradžių palankiai minėtas vidinėje bandomojo projekto peržiūroje. Atidesnė analizė, paskatinta šios knygos rekomendacijų įtraukimo į departamento vertinimo sistemą, ištyrė ištrūkusių defektų dažnį dirbtinio intelekto padedamam ir nepadedamam darbui konkrečiai ir rado kuklų padidėjusį defektų dažnį dirbtinio intelekto padedamoje kohortoje, sutelktą kraštinių atvejų tvarkyme neįprastoms piliečių aplinkybėms, su kuriomis dirbtinio intelekto įrankis nebuvo susidūręs mokymo metu. Šis radinys nesustabdė bandomojo projekto, bet paskatino konkretų, tikslinį peržiūros griežtumo padidinimą dirbtinio intelekto padedamiems pakeitimams, liečiantiems tinkamumo kraštinių atvejų logiką, sprendžiant faktinę riziką, kurios vien neapdorota išvesties metrika niekada nebūtų atskleidusi.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už šio audito atlikimą iniciatyviai yra išvengimas viešo ar valdybos lygio gėdos dėl metrikos pranešimo, kuri, patikrinus, pasirodo nematavusi nieko tikro, būtent scenarijaus, kurį aukščiau pateiktas finansinių technologijų pavyzdys vos nesukūrė. Organizacija, aplenkianti šį poslinkį, išlaiko patikimumą savo suinteresuotųjų asmenų akyse; ta, kuri pagaunama pranešant tuščią metriką, moka tikrą, daugiausia išvengiamą reputacinę kainą.

Bendra nuosavybės kaina yra analitinės pastangos audituoti esamą metrikų rinkinį, sugriežtinti apsaugines tvoras ir atnaujinti valdymo dokumentaciją, vienkartinė, vidutinė investicija, palyginti su nuolatine rizika toliau pranešti metrikas, kurios tyliai nustojo matuoti tai, ką teigia matuojančios. Ši kaina taip pat kartojasi mažesniu mastu, nes šis poslinkis tebesitęsia, o ne yra vienkartinis įvykis, ir periodinis pakartotinis auditas, kai įrankiai ir diegimo modeliai toliau vystosi, yra pagrįstas, nuolatinis metrikų valdymo ritmo papildymas.

## Antišablonai ir spąstai

- **Iki dirbtinio intelekto eros aktyvumo metrikų pranešimas nepakeistas ir nekritiškai:** rizikuoja švęsti metriką, kuri tyliai nustojo koreliuoti su tikra verte.
- **Diegimų dažnio ar išvesties apimties padidėjimų pranešimas be suporuotos stabilumo apsauginės tvoros:** kartoja 2.10 temos įspėjimą su gerokai didesne statymų verte dirbtinio intelekto padedamame kūrime.
- **Prielaida, kad dirbtinio intelekto sugeneruotas kodas turi tokį patį defektų profilį kaip žmogaus rašytas, netikrinant:** netirta prielaida, kuri gali būti aktyviai neteisinga.
- **Peržiūros gylio tylus nykimas didėjant dirbtinio intelekto sugeneruoto kodo apimčiai:** 2.9 temos „antspaudo“ rizika, sustiprinta.
- **Šio poslinkio traktavimas kaip vienkartinio koregavimo, o ne nuolatinio rūpesčio:** įrankiai ir jų diegimo modeliai toliau vystosi, o matavimo praktika turi neatsilikti.
- **Lyginimasis su pramonės lyginamaisiais standartais nesuprantant, ar patys tie standartai pasikeitė dėl to paties spaudimo:** rizikuoja klaidingu santykinės veiklos jausmu.

## Brandos modelis

- **1 lygis, Pradinis:** Iki dirbtinio intelekto eros metrikos pranešamos nepakeistos, be suvokimo, kad dirbtinio intelekto priėmimas galėjo paveikti jų pagrįstumą.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras poslinkio suvokimas, bet jokio sistemingo esamo metrikų rinkinio audito neatlikta.
- **3 lygis, Standartizavimas:** Pilnas metrikų rinkinio auditas atliktas, apsauginės tvoros sugriežtintos, o metrikos dokumentuotos kaip paveiktos ar atsparios, visoje organizacijoje.
- **4 lygis, Valdymas:** Defektai ir kokybės rezultatai aktyviai žymimi ir sekami pagal dirbtinio intelekto pagalbos lygį, kad būtų patikrinta, o ne manoma, jog organizacijos istoriniai kokybės ryšiai vis dar galioja.
- **5 lygis, Orkestravimas:** Organizacija turi brandžią, nuolatinę praktiką iš naujo tirti savo metrikas, kai dirbtinio intelekto įrankiai ir diegimo modeliai toliau vystosi, ir gali nurodyti konkrečius valdymo sprendimus, priimtus iniciatyviai reaguojant į šį poslinkį, o ne reaktyviai po to, kai iškilo problema.

## Idėjos diskusijai

1. Kurios mūsų dabartinės metrikos labiausiai pataikautų komandai, intensyviai naudojančiai dirbtinio intelekto pagalbą, bet nesukuriančiai daugiau tikros vertės?
2. Ar mūsų diegimų dažnis išaugo nuo dirbtinio intelekto priėmimo ir ar kartu pasikeitė pakeitimų nesėkmių dažnis?
3. Ar žymime kokybės rezultatus pagal dirbtinio intelekto pagalbos lygį ir ką tie duomenys parodytų?
4. Ar mūsų peržiūros pajėgumas neatsilieka nuo bet kokio dirbtinio intelekto sugeneruoto kodo apimties padidėjimo?
5. Su kokiu pramonės lyginamuoju standartu šiuo metu lyginamės ir ar jis pats pasikeitė dėl šio spaudimo?

## Pagrindinės išvados

- Generatyvus dirbtinis intelektas yra **paradigmos poslinkis tame, ką matuoja kelios esamos metrikos**, o ne laipsniškas įrankių pokytis; kai kurios metrikos tyliai nustojo reikšti tai, ką reiškė anksčiau.
- **Aktyvumo ir neapdorotos išvesties metrikos yra labiausiai pažeidžiamos**; rezultatų metrikos (5 dalis) yra palyginti atsparios.
- **Sugriežtinkite apsaugines tvoras, ypač pakeitimų nesėkmių dažnį**, proporcingai dirbtinio intelekto padedamo kūrimo priėmimui.
- **Tikrinkite, o ne manykite, ar dirbtinio intelekto sugeneruotas kodas turi kitokį defektų profilį** nei žmogaus rašytas, naudodami pažymėtus ištrūkusių defektų duomenis.
- Traktuokite tai kaip **nuolatinį, o ne vienkartinį valdymo rūpestį** (1.4 tema), nes įrankiai ir jų diegimo modeliai toliau vystosi.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (rezultatais pagrįsto matavimo pagrindas, kuris, kaip tvirtina ši tema, tampa vis svarbesnis, o ne mažiau svarbus esant šiam poslinkiui).
- GitHub tyrimai apie dirbtinio intelekto porinį programavimą ir kūrėjų produktyvumą (pramonės tyrimai apie dirbtinio intelekto padedamo kūrimo išmatuojamą poveikį).
- Google Cloud DevOps Research and Assessment programa, [dora.dev](https://dora.dev/) (tebesitęsiantys State of DevOps tyrimai, pastaraisiais metais apimantys dirbtinio intelekto priėmimo radinius).
- *The Tyranny of Metrics*, autorius Jerry Z. Muller (bendras skepticizmo apimtimi pagrįstų metrikų atžvilgiu pagrindimas, tiesiogiai aktualus, kai išvesties apimtis tampa pigi).
