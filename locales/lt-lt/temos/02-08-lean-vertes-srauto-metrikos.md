# 2.8 Lean vertės srauto metrikos

## Apžvalga ir motyvacija

Kiekviena iki šiol šioje dalyje aptarta metrika, srauto laikas, srauto apkrova, ciklo laikas, panaudojimas, kyla iš daug senesnio įrankių rinkinio: penkių pagrindinių klasikinio **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)** vertės srauto žemėlapio sudarymo matavimų, sukurtų Toyota ir apibendrintų gamyboje, operacijose bei paslaugų teikime gerokai prieš tai, kai programinė įranga juos priėmė. **Pristatymo laikas (angl. lead time, LT)** yra visas laikrodžio laikas nuo darbo užklausos iki jo pristatymo. **Proceso laikas (angl. process time, PT)** yra faktinis tiesioginio darbo laikas, praleistas su vienu vienetu. **Ciklo laikas (angl. cycle time, CT)** yra vidutinis laikas, reikalingas užbaigti vieną srauto mazgą ar fazę. **Procentas išsamus ir tikslus (angl. percent complete and accurate, %C/A)** yra vienetų procentas, kurį žemiau esanti komanda gali apdoroti nereikalaudama pakartotinio darbo. **Taktinis laikas (angl. takt time)** yra didžiausias priimtinas vieneto užbaigimo laikas, kad švariai atitiktų kliento paklausą.

Ši tema egzistuoja, nes programinės įrangos inžinerija šių idėjų neišrado, ji jas pasiskolino, ir skolinimasis kartais pakartotinai naudojo tuos pačius žodžius šiek tiek kitokiems dalykams. Šios knygos pačios ciklo laikas (2.6 tema) matuoja konkrečiai pakeitimo inžinerinius etapus, kodavimą, peržiūrą, testavimą, diegimą, o Lean klasikinis CT yra bendresnis „vidutinis laikas vienam mazgui“, taikomas bet kuriam procesui. Srauto laikas (2.4 tema) yra šios knygos pavadinimas tam, ką Lean vadina pristatymo laiku. Žinoti atvaizdavimą svarbu, nes skaitytojas iš Lean Six Sigma aplinkos, įprastos gamyboje, logistikoje, sveikatos priežiūroje ir valdžios operacijose, naudos šiuos tikslius terminus su jų pirminėmis reikšmėmis, o programinės įrangos komanda, nekalbanti ta pačia kalba, atsisako lengvo, įrodymais pagrįsto tilto į kolegas už inžinerijos ribų.

Didelėms komandoms %C/A yra mažiausiai išnaudojama šios temos metrika. Ji fiksuoja tai, ko 2.3 ir 2.4 temų srauto metrikos nefiksuoja: kiek to, ką etapas pagamina, kitas etapas iš tikrųjų gali panaudoti nesugrąžindamas atgal. Sukaupta per daugiaetapį vertės srautą, sąvoka, kurią gamyba vadina **sukauptu pralaidumo išeiga** (angl. rolled throughput yield), %C/A atskleidžia, kaip pakartotinis darbas nematomai kaupiasi per perdavimus, modelis, kuriam ypač linkusios įmonių organizacijos su ilgais, daugiakomandžiais konvejeriais ir valdžios programos su keliais patvirtinimo vartais ir kurį retai matuoja tiesiogiai.

## Pagrindiniai principai

- **Šie penki matai atsirado prieš programinę įrangą ir apibendrinami už jos ribų.** Tai bendras žodynas, kurį Lean Six Sigma išmokę suinteresuotieji asmenys, įprasti didelėse įmonėse ir valdžios operacijose, jau laisvai kalba.
- **Terminų susidūrimas yra realus ir vertas aiškaus įvardijimo.** Šios knygos ciklo laikas (2.6 tema) ir Lean klasikinis CT yra susiję, bet ne identiški; dokumentuokite atvaizdavimą, kad tarpfunkciniai pokalbiai tyliai nekalbėtų pro šalį.
- **%C/A turi būti sukauptas per kiekvieną etapą, o ne matuojamas vieną kartą pabaigoje.** Pakartotinis darbas, įvestas anksti sraute ir pagautas vėlai, yra nematomas metrikai, matuojamai tik galutiniame pristatyme.
- **Taktinis laikas pergalvoja pajėgumų planavimą aplink paklausą, o ne pastangas.** Klausimas pasikeičia iš „kaip greitai galime eiti“ į „kaip greitai turime eiti“, kas tiesiogiai jungiasi su panaudojimu (2.7 tema) ir srauto apkrova (2.4 tema).
- **Tai diagnostinės, o ne tuščiagarbės metrikos.** Kiekviena egzistuoja atsakyti į konkretų operacinį klausimą, o ne sukurti įspūdingą skaičių skydeliui.

## Rekomendacijos

### Sudarykite savo vertės srauto žemėlapį su visomis penkiomis Lean metrikomis, prieš priimdami programinei įrangai specifinę sistemą

Apskaičiuokite pristatymo laiką, proceso laiką, ciklo laiką, %C/A ir taktinį laiką reprezentatyviam jūsų vertės srautu judančio darbo pavyzdžiui, prieš užkeldami Srauto sistemos pačios metrikas (2.3 ir 2.4 temos). Tai suteikia bazinę liniją, kurią bet kuris Lean Six Sigma raštingas suinteresuotasis asmuo gali iškart suprasti, ir dažnai išryškina tą patį laukimo laiko dominavimą, kurį aprašo 2.5 tema, išreikštą žodynu, kuris yra senesnis už bet kokią konkrečią programinės įrangos sistemą ir ją pergyvens.

### Sukaupkite procentą išsamus ir tikslus daugybos būdu per kiekvieną etapą

Išmatuokite %C/A kiekviename etape atskirai, tada sudauginkite etapų lygio procentus tarpusavyje, kad gautumėte vertės srauto sukauptą pralaidumo išeigą. Trys etapai, kiekvienas atskirai veikiantis 90 % išsamus ir tikslus, sukaupia maždaug 73 % bendrai, skaičių, kuris neatrodo kaip nė vieno etapo pačios ataskaita ir paprastai yra sąžiningesnis. Šis vienas skaičiavimas yra greičiausias būdas atskleisti, kiek pakartotinio darbo daugiaetapis konvejeris iš tikrųjų sugeria.

### Nustatykite taktinį laiką aiškiai iš tikrų kliento paklausos duomenų, o ne iš pajėgumų

Apskaičiuokite taktinį laiką kaip turimą darbo laiką, padalytą iš kliento paklausos per tą laikotarpį, sąmoningai nepriklausomai nuo to, kaip greitai jūsų komanda šiandien gali dirbti. Palyginkite savo išmatuotą proceso laiką ir ciklo laiką su šiuo skaičiumi: proceso laikas patogiai žemiau taktinio laiko rodo sveiką laisvumą, o ciklo laikas, viršijantis taktinį laiką, yra konkretus, kiekybinis pajėgumų trūkumo įrodymas, o ne tik jausmas, kad viskas atsilieka.

### Dokumentuokite atvaizdavimą tarp Lean terminų ir šios knygos pačios žodyno

Kur jūsų organizacija jau vykdo Lean Six Sigma programą už programinės įrangos ribų arba kur inžinerija atsiskaito vadovybei, laisvai kalbančiai tuo žodynu, aiškiai užrašykite atvaizdavimą savo metrikų chartijoje (1.4 tema): šios knygos srauto laikas yra Lean pristatymo laikas, šios knygos ciklo laikas (2.6 tema) yra konkretus Lean bendresnio CT pritaikymas, o šios knygos aktyvus laikas (2.5 tema) yra Lean proceso laikas. Šis vienas dokumentas apsaugo nuo pasikartojančio, mažos vertės ginčo dėl to, kieno skaičiai „tikri“.

### Naudokite %C/A kaip apsauginę tvorą šalia srauto greičio, o ne jo pakaitalą

Suporuokite sukauptą pralaidumo išeigą su srauto greičiu (2.3 tema) taip pat, kaip ši knyga poruoja kiekvieną greičio metriką su stabilumo apsaugine tvora. Augantis elementų skaičius su krentančiu sukauptu %C/A reiškia, kad vertės srautas pristato daugiau vienetų, kuriems vėliau vis labiau reikia pakartotinio darbo, būtent greičio be kokybės modelis, nuo kurio 1.2 tema įspėja saugotis kiekvieną metrikų šeimą.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Tik klasikinės Lean metrikos (LT, PT, CT, %C/A, taktinis laikas) | Universalus žodynas; veikia ir programinės įrangos, ir ne programinės įrangos komandoms | Nėra specifinės programinei įrangai; reikia vertimo inžinerijai specifiniams etapams |
| Tik Srauto sistemos metrikos (2.3, 2.4 temos) | Specialiai sukurtos programinės įrangos vertės srautams ir elementų tipų matomumui | Nepažįstamos Lean Six Sigma išmokytiems suinteresuotiesiems asmenims už inžinerijos ribų |
| Abi, su aiškiai dokumentuotu atvaizdavimu | Kalba abiem žodynais; stipriausias tarpfunkcinis tiltas | Reikalauja išankstinės disciplinos užrašyti atvaizdavimą ir išlaikyti jį aktualų |
| %C/A matuojamas tik galutiniame pristatyme | Paprasta, vienas skaičius | Paslepia pakartotinį darbą, įvestą ir pagautą anksčiau sraute |

Pagrindinė įtampa yra **universalumas prieš specifiškumą**. Klasikinės Lean metrikos akimirksniu įskaitomos bet kam, turinčiam gamybos, operacijų ar Six Sigma patirties, bet jos nebuvo sukurtos turint omenyje konkrečius programinės įrangos etapus, kodo peržiūrą, automatinį testavimą, diegimo patvirtinimą. Išspręskite įtampą naudodami Lean metrikas kaip bendrą bazinį žodyną tarpfunkciniams ir vykdomiesiems pokalbiams, o Srauto sistemos pačios metrikas (2.3 ir 2.4 temos) programinei įrangai specifiniam diagnostiniam darbui, kurį inžinerijos komandos atlieka kasdien.

## Klausimai aptarti su komanda

1. **Ar šiandien galėtume apskaičiuoti visas penkias klasikines Lean metrikas savo vertės sraute, ar turime tik kai kurias?** Dauguma programinės įrangos komandų turi srauto laiko ir ciklo laiko atitikmenis, bet niekada aiškiai neapskaičiavo proceso laiko, %C/A ar taktinio laiko. Nustatykite, kurių iš penkių iš tikrųjų trūksta, prieš darydami prielaidą, kad spraga maža.

2. **Ar kada nors sukaupėme %C/A per kiekvieną savo vertės srauto etapą, ar matavome tik galutiniame pristatyme?** Vienas pabaigos matavimas slepia būtent tą kaupiamąjį pakartotinį darbą, kurį šios temos sukauptos pralaidumo išeigos skaičiavimas sukurtas atskleisti. Pabandykite sukaupimo skaičiavimą su tikrais duomenimis.

3. **Ar žinome savo taktinį laiką, apskaičiuotą pagal faktinę kliento paklausą, ir kaip mūsų išmatuotas ciklo laikas su juo lyginasi?** Dauguma komandų niekada nepadarė šio palyginimo aiškaus, o tai reiškia, kad pajėgumų pokalbiai lieka anekdotiški, o ne kiekybiniai.

4. **Jei Lean Six Sigma išmokytas suinteresuotasis asmuo iš už inžinerijos ribų paklaustų apie mūsų ciklo laiką, ar būtume tikri, kad turime omenyje tą patį, ką jis?** Šios knygos ciklo laikas (2.6 tema) ir Lean klasikinis CT yra susiję, bet ne identiški. Aptarkite, ar šis skirtumas kada nors sukėlė tikrą nesusipratimą jūsų organizacijoje.

5. **Ar mūsų sukaupta pralaidumo išeiga kada nors buvo reikšmingai mažesnė nei bet kurio vieno etapo pačios praneštas %C/A?** Jei niekada neapskaičiavote sukaupimo, aptarkite, ką tikėtumėtės rasti, ir tada patikrinkite pagal tikrus duomenis.

6. **Ar mūsų organizacija jau vykdo Lean ar Six Sigma programą už programinės įrangos ribų, su kuria galėtume suderinti, užuot palaikę atskirą, atsietą žodyną?** Daugelis įmonių ir valdžios agentūrų jau turi šią infrastruktūrą; patikrinkite, ar inžinerija kada nors iš tikrųjų prie jos prisijungė.

## Sektorių perspektyva

**Startuolis.** Pilnas Lean vertės srauto žemėlapis retai vertas ceremonijos tokiu mastu, bet taktinį laiką verta suprasti neformaliai: žinoti maždaug, kaip greitai komanda iš tikrųjų turi judėti, kad atitiktų tikrą kliento paklausą, o ne savavališką vidinį tempą, apsaugo nuo pajėgumų pernelyg ankstyvo pastatymo ir pernelyg vėlyvo pastatymo, kai ateina augimas.

**Maža įmonė.** %C/A yra tiesiogiai naudingiausia iš penkių čia esančių metrikų, nes ji tiesiogiai atsako „kiek to, ką pristatome, reikia perdaryti“, klausimas, kurį savininkai ir mažos komandos jaučia aštriai, ne visada turėdami skaičių. Sekite ją neformaliai savo vienam ar dviem kritiniams procesams, prieš investuodami į ką nors sudėtingesnio.

**Didelė įmonė.** Čia klasikinis Lean žodynas užsidirba savo duoną, nes didelės įmonės labai dažnai jau vykdo Lean Six Sigma programą operacijose, su gamyba susijusiuose padaliniuose ar bendrose paslaugose, o inžinerija, kalbanti ta pačia kalba, įgyja tiesioginį, patikimą tiltą į tas funkcijas, užuot turėjusi pagrįsti atskirą, tik programinei įrangai skirtą metrikų rinkinį nuo nulio.

**Valdžios sektorius.** Valdžios agentūros, ypač tos, kurios šaknimis siejasi su reguliavimo, gamybai artimomis ar logistikos funkcijomis, dažnai turi esamus Lean ar procesų tobulinimo įgaliojimus. Skaitmeninės paslaugos vertės srauto pateikimas tais pačiais klasikiniais terminais, pristatymo laikas, proceso laikas, %C/A, taktinis laikas, kuriuos jau naudoja agentūros procesų tobulinimo biuras, dažnai yra greičiausias būdas užsitikrinti tikrą institucinę paramą programinės įrangos modernizavimo pastangoms.

## Pavyzdžiai

**Didelė įmonė.** Gamybos bendrovės vidinis programinės įrangos padalinys metų metais stengėsi, kad jo inžinerijos metrikas rimtai vertintų operacijų vadovybė, kuri iš gamyklos aikštelės laisvai kalbėjo Lean Six Sigma. Padalinio pristatymo konvejerio pergalvojimas naudojant tas pačias penkias klasikines metrikas, apskaičiuojant pristatymo laiką, proceso laiką, ciklo laiką, %C/A ir taktinį laiką savo programinės įrangos vertės sraute, pirmą kartą iškart padarė padalinio skaičius įskaitomus operacijų vadovybei. Sukaupto pralaidumo išeigos skaičiavimas per keturis konvejerio etapus atskleidė faktinį 61 % %C/A, gerokai žemiau bet kurio atskiro etapo pačio praneštą skaičių, kuris tapo įrodymų baze pakartotinio darbo mažinimo iniciatyvai, kurią operacijų vadovybė finansavo tą patį ketvirtį.

**Valdžios sektorius.** Valstijos transporto departamento skaitmeninio leidimų išdavimo komanda, atsiskaitanti agentūrai su ilgamete Lean procesų tobulinimo tarnyba, niekada nesikreipė į tą tarnybą, nes jos pačios metrikos naudojo programinei įrangai specifinę kalbą, kurios tarnyba neatpažino. Išvertus leidimų vertės srautą į pristatymo laiką, proceso laiką ir %C/A, procesų tobulinimo tarnyba nustatė, kad tikrasis komandos apribojimas buvo ne inžinerijos greitis, o žemiau esantis teisinės peržiūros etapas, veikiantis gerokai žemiau savo pačios efektyvaus taktinio laiko, palyginti su leidimų paklausa, išvada, kuria tarnyba buvo pasirengusi veikti iškart, nes ji buvo pateikta pažįstamais terminais.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už klasikinio Lean žodyno priėmimą šalia šios knygos programinei įrangai specifinių metrikų yra patikimas, tiesioginis tiltas į procesų tobulinimo patirtį ir finansavimą, kuris dažnai jau egzistuoja kitur didelėje organizacijoje. Aukščiau pateiktas gamybos bendrovės pavyzdys, užtikrinęs pakartotinio darbo mažinimo finansavimą tą patį ketvirtį, kai pergalvojimas padarė atvejį įskaitomą, yra modelis, kurį šios temos požiūris patikimai sukuria: įžvalga nebuvo nauja, bet žodynas, padaręs ją veiksmingą tinkamai auditorijai, buvo.

Bendra nuosavybės kaina maža: šiems penkiems matams nereikia jokio naujo instrumentavimo, be to, ką 2.4–2.6 temos jau renka, plius %C/A pakartotinio darbo klasifikavimo, kuris paprastai yra paprastas esamo defektų ir srauto elementų sekimo papildymas (2.2 tema). Pagrindinė investicija yra vertimas, užrašant atvaizdavimą tarp šios knygos terminų ir Lean klasikinių, kuris atsiperka pirmą kartą, kai užkerta kelią tarpfunkciniam nesusipratimui.

## Antišablonai ir spąstai

- **%C/A matavimas tik galutiniame pristatyme:** manipuliavimo vektorius, esantis šios temos širdyje. Komanda gali pranešti aukštą galutinio etapo %C/A, kai ankstesni etapai tyliai gamina pakartotinį darbą, kuris ištaisomas, kol niekas nematuoja, todėl visas vertės srautas atrodo sveikesnis, nei yra. Apsauginė tvora yra sukaupti %C/A daugybos būdu per kiekvieną etapą, sukauptos pralaidumo išeigos skaičiavimas, ir periodiškai audituoti kiekvieno etapo „išsamus ir tikslus“ apibrėžtį, kad ji tyliai nesusiaurėtų laikui bėgant.
- **Prielaida, kad šios knygos ciklo laikas ir Lean klasikinis CT reiškia tą patį:** sukuria tikrą tarpfunkcinę painiavą, kai du žodynai susitinka be dokumentuoto atvaizdavimo.
- **Taktinio laiko nustatymas iš dabartinių pajėgumų, o ne iš tikros kliento paklausos:** sugriauna metrikos paskirtį, kuri yra atskleisti spragą tarp paklausos ir pajėgumų, o ne patvirtinti bet kokį jau esantį tempą.
- **Klasikinių Lean metrikų traktavimas kaip pasenusių, kai priimta programinei įrangai specifinė sistema:** atmeta patikimą, įrodymais pagrįstą tiltą į procesų tobulinimo patirtį, kuri jau gali egzistuoti organizacijoje.
- **Esamos Lean Six Sigma programos kitur organizacijoje ignoravimas:** atsisako finansavimo, patirties ir institucinio patikimumo, kurį galėtų atrakinti pristatymo metrikų pergalvojimas bendra kalba.
- **%C/A pateikimas nesuporuojant jo su srauto greičiu:** leidžia augančiam pralaidumo skaičiui paslėpti krentantį pakartotinio darbo dažnį, ta pati apsauginės tvoros spraga, nuo kurios ši knyga įspėja visur.

## Brandos modelis

- **1 lygis, Pradinis:** Nė viena iš penkių klasikinių Lean metrikų neapskaičiuojama; pristatymas aptariamas be nuorodos į pristatymo laiką, proceso laiką ar %C/A.
- **2 lygis, Plėtojimas:** Pristatymo laikas ir ciklo laikas sekami neformaliai, bet proceso laikas, %C/A ir taktinis laikas neapskaičiuojami, o atvaizdavimo į šios knygos pačios žodyną nėra.
- **3 lygis, Standartizavimas:** Visos penkios klasikinės metrikos apskaičiuojamos nuosekliai, o atvaizdavimas į šios knygos srauto ir ciklo laiko žodyną dokumentuotas bendroje metrikų chartijoje.
- **4 lygis, Valdymas:** Sukaupta pralaidumo išeiga apskaičiuojama per kiekvieną vertės srauto etapą, o taktinis laikas lyginamas su išmatuotu ciklo laiku, siekiant aiškiai kiekybiškai įvertinti pajėgumų spragas.
- **5 lygis, Orkestravimas:** Organizacija sujungė savo programinės įrangos pristatymo metrikas su esama Lean ar Six Sigma programa kitur versle ir gali nurodyti konkrečius investicijų ar proceso sprendimus, priimtus todėl, kad bendras žodynas padarė įžvalgą veiksmingą ne inžinerijos auditorijai.

## Idėjos diskusijai

1. Ar šiandien galėtume apskaičiuoti pristatymo laiką, proceso laiką, ciklo laiką, %C/A ir taktinį laiką savo vertės sraute?
2. Kokia būtų mūsų sukaupta pralaidumo išeiga, jei sudauginume kiekvieno etapo %C/A?
3. Ar mūsų organizacija jau vykdo Lean ar Six Sigma programą, su kuria niekada nesujungėme inžinerijos metrikų?
4. Kaip mūsų išmatuotas ciklo laikas lyginasi su mūsų taktiniu laiku, apskaičiuotu iš tikros kliento paklausos?

## Pagrindinės išvados

- Penkios klasikinės Lean metrikos, **pristatymo laikas, proceso laikas, ciklo laikas, procentas išsamus ir tikslus bei taktinis laikas**, atsirado prieš programinę įrangą ir tebėra bendras Lean Six Sigma išmokytų suinteresuotųjų asmenų žodynas.
- Šios knygos pačios **srauto laikas ir ciklo laikas atitinka, bet nėra identiški** Lean pristatymo laikui ir klasikiniam CT; dokumentuokite atvaizdavimą aiškiai, kad išvengtumėte tarpfunkcinės painiavos.
- Pagrindinis šios temos manipuliavimo vektorius yra **%C/A matavimas tik galutiniame pristatyme**; apsauginė tvora yra sukaupti jį daugybos būdu per kiekvieną etapą kaip sukauptą pralaidumo išeigą.
- **Taktinis laikas pergalvoja pajėgumus aplink tikrą kliento paklausą**, o ne esamą tempą, ir tiesiogiai poruojasi su panaudojimu (2.7 tema) bei srauto apkrova (2.4 tema).
- Programinės įrangos pristatymo pergalvojimas klasikiniais Lean terminais dažnai yra greičiausias būdas prisijungti prie **esamos procesų tobulinimo patirties ir finansavimo**, jau esančio didelėje organizacijoje.

## Šaltiniai ir papildoma literatūra

- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., and Daniel T. Jones. *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, and Daniel Roos. *The Machine That Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill, 2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988.
