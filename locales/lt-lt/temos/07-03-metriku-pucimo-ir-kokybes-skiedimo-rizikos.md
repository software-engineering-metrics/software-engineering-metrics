# 7.3 Metrikų pūtimo ir kokybės skiedimo rizikos

## Apžvalga ir motyvacija

Ši tema tiesiogiai ir konkrečiai įvardija du gedimo režimus, nuo kurių 7.1 tema perspėjo, kad visa šios knygos sistema turi apsisaugoti, dirbtinio intelekto padedamam kūrimui tampant standartine praktika: **metrikų pūtimą** (angl. metric inflation), skaičiams augant be atitinkamos tikros vertės, ir **kokybės skiedimą** (angl. quality dilution), laipsnišką kodo kokybės eroziją, aplenkiančią pramonės dabartinį gebėjimą ją aptikti per esamas peržiūros ir testavimo praktikas. Tai nėra naujos rizikos kategorijos, kurių ši knyga dar nebūtų įvardijusi, metrikų pūtimas yra 1.2 temos Goodharto dėsnis ir 1.2 temos pakeitimo manipuliavimas, pritaikyti dideliu mastu, o kokybės skiedimas yra 4.2 temos padengimo ir veiksmingumo spraga ir 5.1 temos ištrūkusių defektų rūpestis, abu sustiprinti. Naujas yra greitis ir mastas, kuriuo generatyvus dirbtinis intelektas gali sukurti abu gedimo režimus vienu metu, greičiau, nei buvo suprojektuotos pagauti daugumos organizacijų esamos apsauginės tvoros.

Konkretus mechanizmas, kuriuo rūpinasi ši tema, yra subtilus: dirbtinio intelekto sugeneruotas kodas labai dažnai atrodo teisingas. Jis seka pažįstamas idiomas, naudoja patikimus kintamųjų pavadinimus ir praeina paviršutinišką skaitymą gerokai patikimiau nei tikrai neatsargus žmogaus rašytas kodas paprastai praeina, būtent todėl, kad buvo išmokytas iš didžiulio kodo korpuso, kuris atrodė teisingas. Dėl to dirbtinio intelekto sugeneruotus defektus žmogui peržiūrėtojui sunkiau pagauti per tokią šablonų atpažinimo, „ar tai atrodo teisingai“ peržiūrą, kuri pagauna daugelį žmogaus įneštų klaidų, nes dirbtinio intelekto sugeneruota versija yra konkrečiai optimizuota, statistine prasme, atrodyti teisinga, nesvarbu, ar ji iš tikrųjų tokia.

Didelėms komandoms šios temos rizikos didėja su mastu taip, kad turėtų ypač rūpėti įmonių ir valdžios organizacijoms: metrikų pūtimas dešimtyse komandų vienu metu gali sukurti visos organizacijos klaidingą pagerėjusio produktyvumo signalą, kurį atkloti reikia daug laiko ir analizės, tiksliai kaip parodė 7.1 temos finansinių technologijų pavyzdys. Kokybės skiedimas, aplenkiantis aptikimo pajėgumą, yra dar rimtesnis reguliuojamuose, saugumui kritiniuose ar visuomenės pasitikėjimo kontekstuose, kur neaptikto defekto pasiekimo produkcijos kaina turi pasekmių, gerokai peržengiančių tiesioginį inžinerijos rūpestį.

## Pagrindiniai principai

- **Metrikų pūtimas ir kokybės skiedimas yra sustiprintos rizikų, kurias ši knyga jau įvardijo, versijos**, o ne visiškai naujos kategorijos; esamos apsauginės tvoros vis dar taikomos, bet turi dirbti sunkiau.
- **Dirbtinio intelekto sugeneruoto kodo savybė „atrodo teisingai“ daro jį konkrečiai sunkesnį subtiliems defektams pagauti žmogaus šablonų atpažinimo peržiūroje.** Tai skirtinga rizika nuo įprastos žmogaus klaidos.
- **Šio poslinkio greitis gali aplenkti organizacijos gebėjimą pritaikyti savo apsaugines tvoras**, sukurdamas tikrą, laiko atžvilgiu ribotą ekspozicijos langą.
- **Esamos kokybės metrikos (4 dalis) lieka vertingos, bet gali reikėti jas perkalibruoti**, o ne pakeisti, atsižvelgiant į šį naują rizikos profilį.
- **Pats aptikimo pajėgumas reikalauja sąmoningos investicijos**, nes šioje knygoje aprėptos peržiūros ir testavimo praktikos buvo suprojektuotos prieš atsirandant šiai konkrečiai rizikai tokiu mastu.

## Rekomendacijos

### Perkalibruokite pakeitimų nesėkmių dažnio ir ištrūkusių defektų slenksčius dirbtinio intelekto gausiam darbui

Kur komanda ar kodo sritis intensyviai priėmė dirbtinio intelekto pagalbą, taikykite 2.10 ir 5.1 temų pagal sunkumą svertą sekimą su padidintu jautrumu, bent kol jūsų organizacija sukaups pakankamai įrodymų (7.2 tema) žinoti, ar istorinis ryšys tarp šių metrikų ir tikros rizikos vis dar galioja nepakitęs konkrečiai dirbtinio intelekto padedamam darbui. Traktuokite šią perkalibraciją kaip laikiną, įrodymus renkančią laikyseną, o ne nuolatinę, netirtą prielaidą bet kuria kryptimi.

### Investuokite konkrečiai į aptikimo pajėgumą, atsparų „atrodo teisingai“ problemai

Tradicinė kodo peržiūra, kuri stipriai remiasi peržiūrėtojo šablonų atpažinimu to, kas atrodo teisinga, yra konkrečiai susilpninta prieš patikimai atrodantį, bet subtiliai neteisingą dirbtinio intelekto sugeneruotą kodą. Atitinkamai daugiau investuokite į aptikimo metodus, kurie nesiremia vaizdiniu šablonų atpažinimu: [mutacinis testavimas](https://en.wikipedia.org/wiki/Mutation_testing) (4.2 tema), testuojantis faktinį elgesį, o ne išvaizdą, ir savybėmis ar invariantais pagrįstas testavimas, tikrinantis loginį teisingumą, o ne paviršutinišką patikimumą, abu tampa neproporcingai vertingesni būtent dėl šio poslinkio.

### Stebėkite metrikų pūtimą visoje pristatymo grandinėje, ne tik kodo generavimo taške

Metrikų pūtimas iš dirbtinio intelekto padedamo kūrimo neapsiriboja kodavimo etapu; jis gali plisti per visą ciklo laiko grandinę (2.6 tema): didesnė dirbtinio intelekto sugeneruotų sujungimo užklausų apimtis gali išpūsti sujungimo užklausų pralaidumo metrikas (2.9 tema), net kai naudingas signalas, kurį ta metrika iš pradžių buvo sukurta fiksuoti, tikras komandos pralaidumas, lieka plokščias ar net krinta, kai peržiūros našta ir taisymo kaina tinkamai įskaičiuojamos. Audituokite savo visą metrikų rinkinį dėl šio plitimo modelio, o ne tik aiškiausias, tiesiogines su dirbtiniu intelektu susijusias metrikas.

### Sukurkite aiškų, laiko atžvilgiu ribotą perkalibravimo planą, o ne nuolatinę įtarumo laikyseną

Padidintas dėmesys, kurį rekomenduoja ši tema, tinkamas aktyviu diegimo ir netikrumo laikotarpiu, bet jis neturėtų tapti nuolatiniu, netirtu mokesčiu dirbtinio intelekto padedamam darbui neribotą laiką. Kai jūsų organizacija sukaups tikrus įrodymus per 7.2 temos matavimo discipliną, peržiūrėkite slenksčius ir apsaugines tvoras pagal tai, ką tie įrodymai iš tikrųjų rodo, sugriežtindami toliau, kur rizika patvirtinta, atpalaiduodami, kur ne, o ne arba visiškai ignoruodami riziką, arba traktuodami kiekvieną dirbtinio intelekto padedamo kodo gabalą su nuolatiniu, nediferencijuotu įtarumu nepaisant kaupiamų įrodymų.

### Komunikuokite šią riziką skaidriai, o ne traktuokite ją kaip priežastį priešintis dirbtinio intelekto diegimui

Įrėminkite šios temos rekomendacijas kaip rizikos valdymą tikrai vertingam naujam gebėjimui, o ne kaip argumentą prieš dirbtinio intelekto padedamą kūrimą apskritai. Organizacija, kuri aiškiai komunikuoja šias konkrečias, įvardytas rizikas ir kuria proporcingas apsaugines tvoras nuo jų, tiksliai taip, kaip ši knyga rekomenduoja kiekvienai kitai metrikai ir technikai, kurią aprėpia, priima dirbtinio intelekto pagalbą saugiau ir tvariau nei ta, kuri arba ignoruoja riziką, arba traktuoja ją kaip priežastį visuotiniam pasipriešinimui tikrai naudingam įrankių rinkiniui.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokios perkalibracijos, dirbtinio intelekto padedamas darbas traktuojamas identiškai žmogaus rašytam kodui | Paprasta, jokių proceso pokyčių | Praleidžia konkretų, įrodymų siūlomą padidintą rizikos profilį |
| Visuotinis, nuolatinis padidintas visų dirbtinio intelekto padedamo kodo tikrinimas | Maksimaliai sumažina trumpalaikę riziką | Netvarus mokestis tikrai vertingam gebėjimui; ignoruoja kaupiamus įrodymus |
| Laiko atžvilgiu ribota, įrodymais pagrįsta perkalibracija | Subalansuoja rizikos valdymą su tvariu diegimu | Reikalauja nuolatinės matavimo disciplinos (7.2 tema), kad būtų žinoma, kada atpalaiduoti tikrinimą |
| Investicija į aptikimo metodus, atsparius „atrodo teisingai“ defektams | Tiesiogiai ir ilgalaikiai sprendžia konkrečią naują riziką | Reikalauja pradinės investicijos į mutacinio ir savybėmis pagrįsto testavimo infrastruktūrą |

Pagrindinė įtampa yra **atsargumas prieš diegimo greitį**. Perteklinis, nuolatinis atsargumas iššvaisto didelę dalį tikros dirbtinio intelekto padedamo kūrimo vertės; nepakankamas atsargumas rizikuoja metrikų pūtimu ir kokybės skiedimu, kuriuos įvardija ši tema, galimai dideliu mastu prieš aptikimą. Išspręskite įtampą laiko atžvilgiu ribotu, įrodymais pagrįstu požiūriu, kurį rekomenduoja ši tema: dabar padidintas tikrinimas, kalibruojamas žemyn ar aukštyn, kaupiantis tikriems įrodymams iš 7.2 temos matavimo disciplinos, o ne nuolatinė visuotinė politika ar netirta prielaida, kad niekas nepasikeitė.

## Klausimai aptarti su komanda

1. **Ar perkalibravome savo pakeitimų nesėkmių dažnio ar ištrūkusių defektų slenksčius dirbtinio intelekto gausiam darbui, ar taikome iki dirbtinio intelekto eros slenksčius nepakeistus?** Jei nepakeistus, aptarkite, ar tai atspindi sąmoningą, įrodymais pagrįstą sprendimą, ar tiesiog dėmesio klausimui nebuvimą.

2. **Ar turime aptikimo metodus, tokius kaip mutacinis testavimas, nesiremiančius peržiūrėtojo vaizdiniu šablonų atpažinimu, ar mūsų peržiūros procesas visiškai priklauso nuo žmogaus akių, vertinančių, ar kodas „atrodo teisingai“?** Tai konkretus pažeidžiamumas, kurį nustato ši tema; sąžiningai įvertinkite savo dabartinį aptikimo pajėgumą pagal jį.

3. **Ar metrikų pūtimas išplito už kodavimo etapo į mūsų sujungimo užklausų ar diegimų metrikas ir ar dabar pastebėtume, jei taip būtų?** Peržiūrėkite savo visą ciklo laiko grandinę ieškodami šio plitimo modelio, o ne tik aiškiausio kilmės taško.

4. **Ar mūsų dabartinis padidintas dirbtinio intelekto padedamo kodo tikrinimas, jei toks yra, pagrįstas sukauptais įrodymais, ar tai netirtas, neribotas numatytasis nustatymas, kuris niekada nebuvo persvarstytas?** Aptarkite, kokie įrodymai turėtų susikaupti, kad svarstytumėte dabartinių apsauginių tvorų atpalaidavimą ar tolesnį sugriežtinimą.

5. **Kaip komunikuojame šios temos rizikas viduje: kaip priežastį atsargumui ir proporcingoms apsauginėms tvoroms, ar kaip numanomą argumentą prieš dirbtinio intelekto diegimą apskritai?** Būkite sąžiningi dėl to, kaip šis pokalbis iš tikrųjų priimamas jūsų komandoje, nes žinutė, priimta kaip visuotinis pasipriešinimas, retai sukuria proporcingą, įrodymais pagrįstą atsaką, kurį rekomenduoja ši tema.

6. **Kaip atrodytų, jei mūsų organizacija atrastų, tik pasiekus didelį mastą, kad ir metrikų pūtimas, ir kokybės skiedimas vyko vienu metu ir neaptikti?** Šį konkretų, šiek tiek nepatogų scenarijų verta aiškiai įvardyti kaip konkretų gedimą, kurį šios temos apsauginės tvoros sukurtos užkirsti kelią.

## Sektorių perspektyva

**Startuolis.** Greitas diegimas su ribotu peržiūros pajėgumu daro šios temos rizikas ypač aštrias mažai komandai; „atrodo teisingai“ aptikimo problemą sunkiau pagauti su mažiau, mažiau specializuotų peržiūrėtojų. Investuokite anksti bent į lengvą mutacinį testavimą savo svarbiausiuose kodo keliuose, net jei išsamus padengimas dar neįmanomas.

**Maža įmonė.** Formalūs perkalibravimo procesai tokiu mastu greičiausiai nereikalingi, bet paprastas, aiškus suvokimas, kad dirbtinio intelekto sugeneruotas kodas nusipelno šiek tiek skeptiškesnio skaitymo nei įprasta, būtent todėl, kad linkęs atrodyti užtikrinčiau teisingas, nei gali būti, nieko nekainuoja ir tiesiogiai sprendžia pagrindinį šios temos rūpestį.

**Didelė įmonė.** Ir metrikų pūtimas, ir kokybės skiedimas čia reikšmingai didėja, nes klaidingas signalas ar neaptikta kokybės problema dešimtyse komandų vienu metu yra gerokai pasekmingesnė ir daug sunkiau atkloti nei ta pati problema vienoje komandoje. Investuokite sąmoningai į visos organizacijos aptikimo pajėgumo patobulinimus (mutacinio testavimo infrastruktūrą, savybėmis pagrįsto testavimo priėmimą) ir į šios temos rekomenduojamą laiko atžvilgiu ribotą perkalibravimo discipliną, sekamą centralizuotai.

**Valdžios sektorius.** Neaptikto kokybės skiedimo pasekmės ypač rimtos reguliuojamuose, saugumui kritiniuose ar visuomenės pasitikėjimo kontekstuose, įprastuose valdžios sistemose. Taikykite padidintą, įrodymais pagrįstą tikrinimą konkrečiai dirbtinio intelekto padedamiems pakeitimams didelių pasekmių kodo keliuose (6.4 temos ekspozicijos ir išnaudojamumo svertinimo logika čia taikoma panašiai) ir būkite pasirengę parodyti auditoriui ar priežiūros institucijai tiksliai, koks aptikimo pajėgumas egzistuoja nuo šios konkrečios rizikos.

## Pavyzdžiai

**Didelė įmonė.** Draudimo bendrovės žalų apdorojimo inžinerijos komanda plačiai priėmė dirbtinio intelekto kodavimo pagalbą ir po šešių mėnesių pastebėjo laipsnišką, bet išmatuojamą ištrūkusių defektų augimą konkrečiai sudėtingoje sąlyginėje logikoje, tokio tipo kode, kur subtiliai neteisingą kraštinių atvejų tvarkymą ir lengviausia dirbtinio intelekto įrankiams patikimai sugeneruoti, ir sunkiausia peržiūrėtojui pagauti vien apžiūra. Tyrimas patvirtino šios temos aprašytą „atrodo teisingai“ modelį: defektingas kodas nuosekliai naudojo idiomatiškus, pažįstamai atrodančius šablonus, kurie praėjo peržiūrą nesukeldami tokio tikrinimo, kokį būtų gavęs akivaizdžiai neįprastas ar nerangus žmogaus rašytas kodo gabalas. Komandos atsakas nukreipė mutacinį testavimą konkrečiai į sudėtingą sąlyginę logiką visoje bendrovėje, aptikimo metodą, atsparų paviršutinio patikimumo problemai, ir per du ketvirčius išmatavo reikšmingą šios konkrečios defektų kategorijos sumažėjimą.

**Valdžios sektorius.** Mokesčių administracija, bandomuoju būdu išbandžiusi dirbtinio intelekto padedamą kūrimą dalyje savo skaičiavimo variklio priežiūros darbo, nuo pat pradžių įdiegė šios temos rekomenduojamą laiko atžvilgiu ribotą perkalibravimo discipliną, nustatydama aiškų šešių mėnesių įrodymų rinkimo laikotarpį su padidintais peržiūros reikalavimais dirbtinio intelekto padedamiems skaičiavimo logikos pakeitimams konkrečiai. Surinkti įrodymai neparodė statistiškai prasmingo defektų dažnio skirtumo gerai apibrėžtiems, siauriems pakeitimams, bet patvirtino padidintą riziką platesniems, architektūriškai reikšmingesniems dirbtinio intelekto padedamiems pakeitimams. Gauta agentūros politika atpalaidavo padidintą tikrinimą siaurų pakeitimų kategorijai, išlaikydama ir net sustiprindama jį architektūriškai reikšmingiems pakeitimams, proporcingas, įrodymais pagrįstas rezultatas, kurio nebūtų davęs nei kraštutinumas „jokios perkalibracijos“, nei „visuotinis nuolatinis tikrinimas“.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąmoningą apsaugą nuo metrikų pūtimo ir kokybės skiedimo yra išvengimas būtent to scenarijaus, kurį rodo aukščiau pateiktas draudimo bendrovės pavyzdys: neaptikta, laipsniškai kaupiama kokybės problema, kuri kainuoja gerokai daugiau atrasti ir ištaisyti po fakto nei aptikimo investicija, mutacinio testavimo infrastruktūra, konkrečiai nukreipta į didžiausios rizikos kodą, būtų kainavusi iniciatyviai.

Bendra nuosavybės kaina apima šios temos rekomenduojamą aptikimo pajėgumo investiciją ir nuolatinę įrodymais pagrįstos perkalibracijos discipliną, o ne vieną iš kraštutinumų, nuolatinį įtarumą ar nuolatinį neatidumą. Ta kaina yra kukli ir laiko atžvilgiu ribota, palyginti su rizika, kad reikšminga, mastelio problema liks neaptikta būtent todėl, kad ji, pagal tai, kaip šie įrankiai generuoja kodą, buvo sukurta atrodyti teisinga peržiūros procesams, kuriuos organizacija jau turėjo.

## Antišablonai ir spąstai

- **Iki dirbtinio intelekto eros slenksčių ir aptikimo metodų taikymas nepakeistų:** praleidžia konkretų, įrodymų siūlomą padidintą rizikos profilį.
- **Visiškas pasikliovimas žmogaus šablonų atpažinimo peržiūra dirbtinio intelekto sugeneruotam kodui:** konkrečiai pažeidžiama „atrodo teisingai“ problemai, kurią nustato ši tema.
- **Metrikų pūtimo plitimo už kodo generavimo taško praleidimas:** klaidingas signalas gali neaptiktas plisti per visą pristatymo grandinę.
- **Nuolatinis, netirtas visuotinis tikrinimas be įrodymais pagrįstos perkalibracijos:** netvariai iššvaisto didelę dirbtinio intelekto padedamo kūrimo tikros vertės dalį.
- **Šios temos rizikų komunikavimas kaip visuotinio pasipriešinimo dirbtinio intelekto diegimui, o ne proporcingo rizikos valdymo:** pakerta ir saugumą, ir diegimą.
- **Jokios aptikimo pajėgumo investicijos, konkrečiai nukreiptos į šį naują rizikos profilį:** palieka organizaciją priklausomą nuo peržiūros metodų, kuriuos ši tema parodė esant konkrečiai nuo jos susilpnintus.

## Brandos modelis

- **1 lygis, Pradinis:** Jokio suvokimo apie metrikų pūtimo ar kokybės skiedimo riziką, būdingą dirbtinio intelekto padedamam kūrimui; esamos apsauginės tvoros ir aptikimo metodai taikomi nepakeisti.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras suvokimas, bet perkalibracija ad hoc, o aptikimo pajėgumo investicija, specifinė šiai rizikai, nepadaryta.
- **3 lygis, Standartizavimas:** Perkalibruoti slenksčiai ir aptikimo metodai, atsparūs „atrodo teisingai“ problemai (mutacinis ir savybėmis pagrįstas testavimas), taikomi nuosekliai dirbtinio intelekto padedamam darbui.
- **4 lygis, Valdymas:** Laiko atžvilgiu ribota, įrodymais pagrįsta perkalibravimo disciplina aktyviai koreguoja tikrinimą pagal sukauptus duomenis, o metrikų pūtimo plitimas aktyviai stebimas visoje grandinėje.
- **5 lygis, Orkestravimas:** Organizacija turi brandžią, proporcingą, nuolat besivystančią rizikos valdymo laikyseną dirbtinio intelekto padedamo kūrimo atžvilgiu, komunikuojamą skaidriai, kuri nei iššvaisto jo vertės per didelę atsargą, nei palieka organizaciją neaptikto kokybės skiedimo ekspozicijai.

## Idėjos diskusijai

1. Ar matėme kokių nors ankstyvų „atrodo teisingai“ defektų modelio įrodymų savo pačių dirbtinio intelekto padedamame kode?
2. Kuris aptikimo metodas tiesiausiai spręstų šios temos konkrečią riziką mums?
3. Ar metrikų pūtimas dėl dirbtinio intelekto pagalbos išplito į kurias nors mūsų tolesnes grandinės metrikas?
4. Ar mūsų dabartinis dirbtinio intelekto padedamo kodo tikrinimas yra įrodymais pagrįstas, ar netirtas numatytasis nustatymas?
5. Kaip šios temos rekomendacijos iš tikrųjų priimamos mūsų komandoje: kaip rizikos valdymas ar kaip pasipriešinimas dirbtinio intelekto diegimui?

## Pagrindinės išvados

- Metrikų pūtimas ir kokybės skiedimas yra **sustiprintos rizikų, kurias ši knyga jau įvardija, versijos**, reikalaujančios, kad esamos apsauginės tvoros dirbtų sunkiau, o ne visiškai naujų sistemų.
- Dirbtinio intelekto sugeneruoto kodo polinkis **„atrodyti teisingai“** konkrečiai susilpnina tradicinę, šablonų atpažinimu pagrįstą žmogaus kodo peržiūrą.
- Investuokite į **aptikimo metodus, atsparius paviršutiniam patikimumui**, ypač mutacinį ir savybėmis pagrįstą testavimą.
- Taikykite **laiko atžvilgiu ribotą, įrodymais pagrįstą perkalibravimo** laikyseną, o ne nuolatinį visuotinį įtarumą ar nuolatinį netirtą pasitikėjimą.
- **Komunikuokite šią riziką kaip proporcingą rizikos valdymą**, o ne kaip argumentą prieš dirbtinio intelekto diegimą, kad paremtumėte ir saugumą, ir tvarų naudojimą.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (suporuota greičio ir stabilumo disciplina, kurią ši tema taiko naujai rizikos kategorijai).
- Jia, Yue ir Mark Harman, „An Analysis and Survey of the Development of Mutation Testing“, *IEEE Transactions on Software Engineering* (2011): aptikimo metodas, kuris, kaip tvirtina ši tema, tampa neproporcingai vertingas.
- GitHub tyrimai apie dirbtinio intelekto porinį programavimą ir kūrėjų produktyvumą (pramonės duomenys apie dirbtinio intelekto padedamo kūrimo rezultatus ir riziką).
- *The Tyranny of Metrics*, autorius Jerry Z. Muller (metrikų fiksacija ir manipuliavimo rizika, tiesiogiai aktualūs šios temos įvardytam metrikų pūtimo rūpesčiui).
