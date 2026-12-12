# 8.4 Inžinerijos metrikų programų brandos modelis

## Apžvalga ir motyvacija

Kiekviena 1–7 dalių tema baigiasi savo paties penkių lygių [brandos modeliu](https://en.wikipedia.org/wiki/Capability_Maturity_Model), pritaikytu tos temos konkrečiai metrikų šeimai. Ši tema daro kai ką kitą: ji žengia žingsnį atgal ir klausia, kaip atrodo brandumas visai metrikų *programai*, organizaciniam gebėjimui, kuris kuria, valdo ir veikia pagal visas tas atskiras metrikas kartu. Organizacija gali būti 4 lygyje pagal atskirų DORA metrikų brandą ir vis tiek būti 1 lygyje pagal bendrą programos brandą, jei, pavyzdžiui, ji turi puikų instrumentavimą, bet neturi valdymo (1.4 tema), arba puikias atskiras metrikas, bet baimės varomą diegimą (8.3 tema), kuris iškraipė pagrindinius duomenis nepaisant to, kaip gerai buvo suprojektuota kiekviena metrika.

Šios temos modelis sukurtas aplink penkias dimensijas, kertančias kiekvieną atskirą šios knygos aprėptą metrikų šeimą: valdymas ir nuosavybė (1.4 tema), instrumentavimo kokybė (1.5 tema), rezultatų ir išvesties pusiausvyra (1.3 tema, 7.4 tema), kultūrinis pasitikėjimas (8.3 tema) ir nuolatinis tobulinimas (atsisakymo ir peržiūros disciplina, kurią 1.1 tema nustatė pačioje šios knygos pradžioje). Organizacijos bendra programos branda realistiškai yra minimumas, o ne vidurkis, per šias penkias dimensijas, nes rimta silpnybė bet kurioje, ypač kultūriniame pasitikėjime, gali pakirsti visų kitų stiprybės vertę, tiksliai kaip tiesiogiai tvirtino 8.3 tema.

Didelėms komandoms šis sujungtas modelis suteikia vadovybei vieną, sąžiningą organizacinio savęs vertinimo instrumentą, atskirą nuo ir papildantį temos po temos brandos patikras, kurias ši knyga teikia visur. Įmonių organizacijoms, lyginančioms metrikų brandą tarp verslo vienetų, ir valdžios organizacijoms, teikiančioms ataskaitas apie programos brandą priežiūros institucijoms, abiem naudinga ši viena, skersinė vertinimo priemonė, o ne tai, kad reikėtų pačioms sintetinti keturiasdešimt septynis atskirus temų lygio brandos rodmenis į darnų bendrą vaizdą.

## Pagrindiniai principai

- **Programos branda yra minimumas per jos dimensijas, o ne vidurkis.** Rimta silpnybė kultūriniame pasitikėjime pakerta stiprybę visur kitur.
- **Penkios skersinės dimensijos yra valdymas, instrumentavimas, rezultatų pusiausvyra, kultūrinis pasitikėjimas ir nuolatinis tobulinimas.** Kiekviena dimensija sujungia gijas iš daugelio atskirų temų.
- **Šis modelis papildo, o ne pakeičia atskirus temų lygio brandos modelius.** Naudokite abu kartu išsamiam vaizdui.
- **Savęs vertinimas turėtų būti sąžiningas ir konkretus, o ne siekiamybinis.** Vertinkite, kur iš tikrųjų esate, naudodami konkrečius įrodymus, o ne kur ketinate būti.
- **Judėjimas tarp lygių reikalauja sąmoningos investicijos**, o ne vien laiko bėgimo; branda nekaupiasi automatiškai.

## Rekomendacijos

### Įvertinkite kiekvieną iš penkių dimensijų nepriklausomai, naudodami konkrečius įrodymus

Valdymui patikrinkite, ar kiekviena pasekminga metrika turi vardinį savininką ir dokumentuotą chartiją (1.4 tema). Instrumentavimui patikrinkite, ar metrikos ateina iš automatizuotų šaltinių, o ne iš savęs pranešimo, kur tik įmanoma (1.5 tema). Rezultatų pusiausvyrai apskaičiuokite faktinį rezultatais ir išvestimi svertų metrikų santykį savo pagrindiniuose skydeliuose (7.4 tema). Kultūriniam pasitikėjimui sąžiningai įvertinkite, ar jūsų diegimo istorija kada nors apėmė netinkamai tvarkytą, baudžiamąjį metrikos naudojimą ir kaip tai buvo sprendžiama (8.3 tema). Nuolatiniam tobulinimui patikrinkite, ar jūsų organizacija turi dokumentuotą metrikų, kurios nebeužsitarnavo savo vietos, atsisakymo istoriją (1.1 tema). Įvertinkite kiekvieną dimensiją nepriklausomai prieš jas sujungiant.

### Imkite minimumą per dimensijas kaip savo sąžiningą bendrą įvertį

Atsispirkite pagundai suvidurkinti savo penkis dimensijų įverčius į vieną, glostantį sudėtinį. Programa su puikiu instrumentavimu (4 lygis), bet silpnu kultūriniu pasitikėjimu (1 lygis) nėra, jokia prasminga prasme, 2 ar 3 lygio programa; silpna dimensija aktyviai pakerta stipriųjų vertę, nes nepatikimų duomenų, iškraipytų baimės varomo manipuliavimo, neišgelbsti tai, kad jie surinkti puikiu instrumentavimu. Pranešinėkite minimumą sąžiningai, nors jis duoda mažiau glostantį bendrą vaizdą nei vidurkis.

### Naudokite šį modelį kartu su temų lygio modeliais, o ne vietoj jų

Šis sujungtas modelis atsako „kokia brandi mūsų bendra programa“; atskiri temų lygio modeliai 2–8 dalyse atsako „kokia brandi mūsų praktika šiai konkrečiai metrikai“. Naudokite abu kartu: sujungtą modelį nustatyti, kuriai skersinei dimensijai labiausiai reikia investicijos, o temų lygio modelius nustatyti, kurioms konkrečioms metrikų šeimoms labiausiai reikia dėmesio toje dimensijoje.

### Peržiūrėkite vertinimą nustatytu ritmu, o ne tik kai paskatina krizė

Laikydamiesi šios knygos nuoseklios valdymo disciplinos (1.4 tema), iš naujo įvertinkite programos brandą reguliariu ritmu, dažnai kasmet, o ne tik po krizės (atrasto manipuliavimo incidento, patikimumui kenkiančios viešos ataskaitos), privertusios kelti klausimą. Programa, kuri nagrinėja savo brandą tik reaktyviai, praleidžia progą pagauti ir spręsti silpstančią dimensiją prieš jai sukuriant tikrą, brangų incidentą.

### Traktuokite žemą įvertį sąžiningai kaip investicijos pradžios tašką, o ne nepatenkinamą pažymį

Laikydamiesi diagnostinio, o ne vertinamojo įrėminimo, kurį 1.1 tema nustatė visai šiai knygai, naudokite žemą brandos įvertį, bet kurioje dimensijoje, kaip pradžios tašką sąmoningam investicijų planui (8.5 temos įdiegimo kelio žemėlapis yra tiesioginis kitas žingsnis), o ne kaip nuosprendį, dėl kurio jaustis blogai. Dauguma organizacijų, sąžiningai įvertintos, rastų tikrų silpnybių kažkur šiame modelyje; produktyvus atsakas yra tikslinė investicija, o ne gynybiškumas dėl įverčio.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Penkių dimensijų įverčių vidurkinimas | Duoda vieną, paprastą, glostantį skaičių | Slepia kritinę silpnybę vienoje dimensijoje, pakertančią kitas |
| Minimumo ėmimas per dimensijas | Sąžiningas, veiksmingas, teisingai nustato tikrąjį apribojimą | Gali atrodyti slegiantis, jei viena dimensija reikšmingai atsilieka nuo kitų |
| Naudoti tik temų lygio modelius | Detalus, metrikai specifinis nurodymas | Praleidžia skersinį bendros programos sveikatos vaizdą |
| Naudoti tik šį sujungtą modelį | Paprastas, aukšto lygio | Praleidžia konkrečią, veiksmingą detalę, kurią teikia temų lygio modeliai |

Pagrindinė įtampa yra **paprastumas prieš sąžiningumą**, atkartojanti 5.5 temos atsargumą dėl klaidingai tikslaus vieno skaičiaus. Suvidurkintą įvertį paprasčiau ir patogiau pranešti, bet jis aktyviai slepia tikrąjį jūsų programos bendro patikimumo ir vertės apribojimą. Išspręskite įtampą sąžiningumo naudai: pranešinėkite minimumą ir naudokite ir šį sujungtą modelį, ir atskirus temų lygio modelius kartu pilnam, tiksliam ir veiksmingam vaizdui.

## Klausimai aptarti su komanda

1. **Įvertinus sąžiningai ir nepriklausomai, kokį lygį iš tikrųjų gauna kiekviena iš mūsų penkių dimensijų, valdymas, instrumentavimas, rezultatų pusiausvyra, kultūrinis pasitikėjimas ir nuolatinis tobulinimas?** Aiškiai peržiūrėkite kiekvieną dimensiją, naudodami konkrečius įrodymus, o ne įspūdį, prieš jas sujungdami į bendrą vertinimą.

2. **Kuri yra mūsų silpniausia dimensija ir ar tai atitinka mūsų intuiciją apie bendrą programos sveikatą, ar atskleidžia kažką, ko anksčiau tiesiogiai neįvardijome?** Pavyzdžiui, žemas įvertis konkrečiai kultūriniame pasitikėjime galėtų pakirsti pasitikėjimą duomenimis, kurie kitaip atrodo techniškai puikūs.

3. **Ar suvidurkinome savo stiprybes ir silpnybes į glostantį bendrą vaizdą, užuot sąžiningai pranešę savo silpniausią dimensiją kaip tikrąjį apribojimą?** Būkite sąžiningi dėl to, kaip jūsų organizacija anksčiau kalbėjo apie savo pačios metrikų brandą.

4. **Kada paskutinį kartą formaliai iš naujo įvertinome savo bendrą programos brandą ir ar tai paskatino krizė, ar sąmoningas, reguliarus ritmas?** Jei tik krizės paskatintas, aptarkite, kaip ateityje atrodytų reguliarus vertinimo ritmas.

5. **Kaip konkrečiai atrodytų tikslinė investicija į mūsų silpniausią dimensiją kitam ketvirčiui?** Pereikite tiesiogiai nuo vertinimo prie veiksmo, susiedami šios temos diagnostiką su 8.5 temos įdiegimo kelio žemėlapiu.

6. **Kaip mūsų savęs vertinimas lygintųsi su sąžininga išorine peržiūra iš ne mūsų organizacijos asmens?** Šis klausimas tikrina, ar jūsų vidinis vertinimas pats gali būti veikiamas to paties optimistinio šališkumo, nuo kurio ši knyga įspėjo visur, verta periodiškai tikrinti su tikra išorine perspektyva.

## Sektorių perspektyva

**Startuolis.** Formalus penkių dimensijų vertinimas greičiausiai nereikalingas labai mažu mastu, kur neformalus suvokimas paprastai apima didžiąją dalį to, ką šis modelis atskleistų. Įprotis, kurį verta anksti priimti, yra tiesiog būti sąžiningiems būtent dėl kultūrinio pasitikėjimo, nes jaunos bendrovės ankstyva metrikų kultūra sukuria pamatą, kurį daug sunkiau pakeisti, kai organizacija reikšmingai išauga.

**Maža įmonė.** Paprastas, sąžiningas, neformalus peržiūrėjimas per penkias dimensijas kartą per metus, net be formalaus vertinimo, užfiksuoja didžiąją šios temos vertės dalį be struktūrizuoto vertinimo proceso tokiu mastu.

**Didelė įmonė.** Šis sujungtas modelis ypač vertingas sąžiningai lyginant metrikų brandą tarp daugelio verslo vienetų, nes temų palyginimas po temos per dešimtis komandų būtų nepatogus. Naudokite jį organizacijos mastu investicijoms nukreipti į tą dimensiją, kuri rodo plačiausiai paplitusią silpnybę per vienetus.

**Valdžios sektorius.** Dokumentuotas, sąžiningas brandos savęs vertinimas, naudojant šį sujungtą modelį, yra tikrai naudingas artefaktas programos griežtumui priežiūros institucijai parodyti, jei vertinimas atliekamas sąžiningai, o ne siekiamybiškai. Apsvarstykite periodinę pačio savęs vertinimo išorinę peržiūrą, ypač kultūrinio pasitikėjimo dimensijai, kurią sunkiausia tiksliai įvertinti vien iš vidinės perspektyvos.

## Pavyzdžiai

**Didelė įmonė.** Logistikos technologijų bendrovės pradinis savęs vertinimas jos instrumentavimo dimensiją įvertino 4 lygiu (automatizuotas, išsamus duomenų šaltinių gavimas iš grandinių ir sistemų), bet jos kultūrinio pasitikėjimo dimensiją 1 lygiu, po dvejus metus senesnio neišspręsto metrikų netinkamo naudojimo incidento, kuris niekada nebuvo tiesiogiai pripažintas ar ištaisytas (tiesiogiai atkartojantis 8.3 temos valdžios pavyzdį). Vadovybės pradinis instinktas buvo suvidurkinti tai į pagarbų 2 ar 3 lygio bendrą vaizdą; sąžiningesnis šios temos minimumu pagrįsto vertinimo taikymas teisingai nustatė kultūrinį pasitikėjimą kaip tikrąjį visos programos vertės apribojimą, nes net puikus instrumentavimas gamino duomenis, kuriais inžinieriai, žinodami apie praeities incidentą, vis dar visiškai nepasitikėjo ar sąžiningai į juos nepranešė. Tikslinė investicija konkrečiai į kultūrinio pasitikėjimo atkūrimą, tiesiogiai laikantis 8.3 temos nurodymų, buvo teikiama pirmenybė prieš tolesnę instrumentavimo investiciją tiesiogiai dėl šio sąžiningo, minimumu pagrįsto vertinimo.

**Valdžios sektorius.** Nacionalinė statistikos agentūra, atlikdama savo pirmąjį formalų brandos savęs vertinimą naudodama šį sujungtą modelį kaip platesnės technologijų valdymo peržiūros dalį, nustatė, kad jos valdymo dimensija įvertinta gerai (aiški nuosavybė, dokumentuotos chartijos), bet jos rezultatų pusiausvyros dimensija įvertinta prastai, didžioji dauguma sekamų metrikų buvo išvesties ir aktyvumo pagrindu, nepaisant to, kad 7 dalies argumentas už rezultatų svėrimą buvo gerai intelektualiai suprantamas agentūros techninėje vadovybėje. Šis sąžiningas, konkretus radinys, o ne neaiškus bendras jausmas, kad „turėtume daugiau matuoti rezultatus“, suteikė agentūros vėlesniam investicijų planui (8.5 tema) konkretų, įrodymais pagrįstą pradžios tašką, o tolesnėse ataskaitose agentūros priežiūros tarybai šis brandos vertinimas buvo konkrečiai nurodytas kaip peradresuotos metrikų investicijų strategijos pagrindas.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąžiningą, minimumu pagrįstą brandos savęs vertinimą yra tikrojo metrikų programos vertės apribojimo teisingas nustatymas, užuot toliau investavus į jau stiprią dimensiją, kol silpna toliau pakerta visos programos patikimumą, tiksliai tą modelį, kurį iliustruoja abu aukščiau pateikti pavyzdžiai. Šis nukreipimo poveikis yra pagrindinė modelio vertė: jis nukreipia ribotas tobulinimo investicijas ten, kur jos tikrai pajudins bendrą programos brandą, o ne ten, kur investuoti atsitiktinai lengviausia ar pažįstamiausia.

Bendra nuosavybės kaina yra pačios vertinimo pastangos, kuklios ir periodinės, sverta prieš riziką toliau investuoti į jau stiprią dimensiją, kol neišspręsta silpna, ypač kultūrinis pasitikėjimas, toliau tyliai iškraipo visko kito, ką programa sukūrė, vertę.

## Antišablonai ir spąstai

- **Dimensijų įverčių vidurkinimas į glostantį sudėtinį:** slepia tikrąjį programos bendros vertės apribojimą.
- **Vertinimas vien siekiamybiškai, remiantis deklaruota politika, o ne faktine praktika:** duoda netikslų, pernelyg optimistinį vaizdą.
- **Šio sujungto modelio naudojimas kaip temų lygio modelių pakaitalo, o ne papildinio:** praranda konkrečią, veiksmingą detalę, kurią teikia tie atskiri modeliai.
- **Peržiūra tik po to, kai krizė verčia kelti klausimą:** praleidžia progą iniciatyviai pagauti ir spręsti silpstančią dimensiją.
- **Žemo įverčio traktavimas kaip nepatenkinamo pažymio, o ne investicijos pradžios taško:** kviečia gynybiškumą, o ne produktyvų, diagnostinį atsaką, kurį ši knyga rekomenduoja visur.
- **Niekada nesiekiant sąžiningos išorinės perspektyvos savęs vertinimui:** rizikuoja, kad tas pats optimistinis šališkumas, nuo kurio ši knyga įspėja visur, paveiks patį vertinimą.

## Brandos modelis

- **1 lygis, Pradinis:** Formalaus skersinio vertinimo nėra; atskiros metrikų šeimos gali būti vertinamos nepriklausomai, bet bendra programos sveikata netiriama.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras neformalus bendros programos stiprybių ir silpnybių suvokimas, bet struktūrizuotas, penkių dimensijų vertinimas neatliktas.
- **3 lygis, Standartizavimas:** Struktūrizuotas, sąžiningas, minimumu pagrįstas penkių dimensijų vertinimas atliekamas, naudojant konkrečius įrodymus, visoje organizacijoje.
- **4 lygis, Valdymas:** Vertinimas kartojamas reguliariu ritmu, o jo išvados tiesiogiai ir nuosekliai informuoja tikslinės investicijos prioritetus.
- **5 lygis, Orkestravimas:** Organizacija turi įrodytą, ilgalaikę sąžiningo savęs vertinimo praktiką, įskaitant periodinę išorinę peržiūrą, ir gali nurodyti konkrečius investicijų sprendimus, kuriuos tiesiogiai paskatino vertinimo išvados.

## Idėjos diskusijai

1. Koks yra mūsų sąžiningas, įrodymais pagrįstas įvertis kiekvienoje iš penkių dimensijų šiuo metu?
2. Kuri dimensija yra mūsų tikrasis apribojimas ir ar tai atitinka mūsų intuiciją?
3. Ar kada nors suvidurkinome savo įverčius į glostantį vaizdą, glostesnį, nei rodytų minimumas?
4. Kada paskutinį kartą formaliai iš naujo vertinome ir ar tai buvo iniciatyvu, ar krizės paskatinta?
5. Ką tikriausiai atskleistų sąžininga išorinė mūsų savęs vertinimo peržiūra?

## Pagrindinės išvados

- Programos branda apima penkias skersines dimensijas: **valdymą, instrumentavimą, rezultatų pusiausvyrą, kultūrinį pasitikėjimą ir nuolatinį tobulinimą**.
- Bendra branda yra **minimumas per dimensijas, o ne vidurkis**; silpnybė kultūriniame pasitikėjime pakerta stiprybę visur kitur.
- Naudokite šį sujungtą modelį **kartu su, o ne vietoj** atskirų temų lygio brandos modelių per visą šią knygą.
- **Vertinkite iš naujo reguliariu ritmu**, o ne laukite, kol krizė privers kelti klausimą.
- Traktuokite žemą įvertį kaip **sąžiningą investicijos pradžios tašką**, o ne nepatenkinamą pažymį, laikydamiesi šios knygos diagnostinio įrėminimo visur.

## Šaltiniai ir papildoma literatūra

- *Capability Maturity Model Integration (CMMI)*, Software Engineering Institute (bendra brandos modelio metodika, iš kurios šios temos požiūris semiasi struktūrinės įkvėpimo).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (tyrimų pagrindas atskiriems temų lygio brandos modeliams, kuriuos sujungia šis sujungtas modelis).
- *Measuring and Managing Performance in Organizations*, autorius Robert D. Austin (organizacinis metrikų programos sveikatos ir disfunkcijos vertinimas).
- *The Fifth Discipline: The Art and Practice of the Learning Organization*, autorius Peter M. Senge (sisteminio lygio organizacinis savęs vertinimas ir nuolatinis tobulinimas).
