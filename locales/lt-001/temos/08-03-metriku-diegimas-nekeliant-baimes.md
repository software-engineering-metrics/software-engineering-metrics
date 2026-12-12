# 8.3 Metrikų diegimas nekeliant baimės

## Apžvalga ir motyvacija

Ši tema yra, tikra prasme, praktinė viso to, ką ši knyga tvirtino nuo 1.2 temos, kai ji pristatė Goodharto dėsnį, kulminacija: metrikų programa, įdiegta blogai, taip, kad kelia baimę, o ne pasitikėjimą, garantuoja būtent tą manipuliavimo elgesį, nuo kurio įspėjo kiekviena vėlesnė tema, nepaisant to, kaip kruopščiai buvo suprojektuota kiekviena atskira metrika. Organizacija gali teisingai sutvarkyti kiekvieną techninę detalę, sąžiningą vizualizaciją, apsauginių tvorų poravimą, kruopštų valdymą, ir vis tiek sukurti iškraipytą, nepatikimą metrikų programą, jei pats diegimas moko inžinierius, kad šie skaičiai egzistuoja juos teisti, o ne jiems padėti.

Mechanizmas čia paprastas ir gerai dokumentuotas organizacinio elgesio tyrimuose, kuriais ši knyga rėmėsi visur: žmonės, bijantys, kad metrika bus panaudota prieš juos, griaudami [psichologinį saugumą](https://en.wikipedia.org/wiki/Psychological_safety), reaguoja tiksliai taip, kaip numato 1.2 tema, jie optimizuoja skaičių, o ne pagrindinę tikrovę, nes paskata apsisaugoti yra tiesioginė ir asmeninė, o žala organizaciniam mokymuisi išsklaidyta ir atidėta. Tai nėra individualaus charakterio nesėkmė; tai racionalus atsakas į tikrą grėsmę, ir vienintelis ilgalaikis taisymas yra grėsmės pašalinimas, o ne prašymas žmonėms elgtis sąžiningiau nepaisant jos.

Didelėms komandoms šios temos rekomendacijos svarbiausios pradinio diegimo momentu, kai pasitikėjimas dar nenustatytas nė viena kryptimi, o ankstyvi įspūdžiai formuoja ilgalaikius lūkesčius. Įmonių organizacijos, įvedančios naują, visos organizacijos metrikų programą, rizikuoja, kad vienas netinkamai tvarkomas ankstyvas incidentas, vienos komandos metrikos panaudotos baudžiamai, užnuodys pasitikėjimą per visą diegimą; valdžios organizacijos, dažnai įvedančios metrikų programas esamų profesinių sąjungų apsaugų, valstybės tarnybos kultūros ar istorinio nepasitikėjimo matavimo iniciatyvomis kontekste, turi taikyti šios temos rekomendacijas su ypatingu atidumu ir kantrybe.

## Pagrindiniai principai

- **Baimė iškraipo duomenis greičiau ir kruopščiau nei bet kuris techninis metrikos dizaino trūkumas.** Tobulai suprojektuota metrika, įdiegta blogai, vis tiek bus manipuliuojama.
- **Pasitikėjimas kuriamas parodytu, nuosekliu nebaudžiančiu naudojimu, o ne vien politikos pareiškimu.** Veiksmai per kelis ciklus kuria pasitikėjimą; vien žodžiai ne.
- **Ankstyvi diegimo incidentai nustato ilgalaikius lūkesčius.** Pirmieji keli kartai, kai metrika paliečia ką nors pasekmingo, lemia, kaip visa programa bus suvokiama ateityje.
- **Skaidrumas dėl tikslo ir proceso sumažina baimę labiau nei vien raminimas.** Žmonės pasitiki tuo, ką mato ir supranta, o ne tik tuo, ką jiems sako.
- **Tai nuolatinė organizacinė disciplina, o ne vienkartinis diegimo paskelbimas.** Baimė gali grįžti palaipsniui net po tikrai patikimos pradžios.

## Rekomendacijos

### Komunikuokite tikslą ir aiškius ne tikslus prieš diegimą, o ne po to, kai kyla rūpesčių

Laikydamiesi 1.4 temos metrikų chartijos disciplinos, perteikite naujos metrikų programos tikslą ir, kritiškai, jos aiškius ne tikslus (niekada nenaudojama individualiam veiklos vertinimui be atskiros, aiškiai atskleistos politikos, pagal 1.1 temą) prieš paleidimą, o ne reaktyviai po to, kai inžinieriai jau pradėjo nerimauti. Iniciatyvus, išankstinis skaidrumas dėl to, kam metrika nėra skirta, užkerta kelią nerimastingoms spekuliacijoms, kurios kitaip užpildo tuštumą ir formuoja ankstyvus, sunkiai atkuriamus įspūdžius.

### Įtraukite matuojamus žmones į dizaino procesą

Inžinieriai, padedantys kurti metrikas, kurios aprašys jų pačių darbą, daug rečiau bijo ar pyksta dėl tų metrikų nei tie, kuriems sistema primesta be indėlio. Tiesiogiai įtraukite komandų atstovus į sprendimą, kurias metrikas sekti, kaip jos vizualizuojamos ir kokios apsauginės tvoros taikomos, laikydamiesi nuoseklaus šios knygos akcento komandos lygio nuosavybei (1.4 tema), o ne grynai iš viršaus nuleistos nuostatos.

### Pradėkite nuo vien diagnostinio naudojimo ir įrodykite tai per kelis ciklus, prieš net svarstant bet kokį vertinamąjį naudojimą

Tiesiogiai laikydamiesi 1.1 temos diagnostinio ir vertinamojo skirtumo: pradėkite naują metrikų programą vien diagnostiniu režimu, naudojamu tik sistemoms suprasti ir gerinti, be jokio ryšio su individualiu ar komandos vertinimu, ir išlaikykite tą discipliną matomai per kelis ataskaitų ciklus, prieš net prasidedant pokalbiui apie platesnį naudojimą. Taip sukurtas pasitikėjimas, per parodytą susilaikymą laikui bėgant, yra gerokai patvaresnis nei pasitikėjimas, deklaruojamas vien politikos dokumentu.

### Reaguokite į pirmąjį netinkamai tvarkytą incidentą nedelsiant ir matomai

Jei metrika panaudojama baudžiamai, net kartą, net neformaliai, spręskite tai nedelsiant, matomai ir tiesiogiai, o ne leiskite tam tyliai praeiti. Organizacijos atsakas į jos pirmąjį netinkamo tvarkymo incidentą yra neproporcingai svarbus formuojant visos komandos ar organizacijos pasitikėjimą visa programa ateityje; greitas, skaidrus pataisymas signalizuoja tikrą įsipareigojimą deklaruotam nebaudžiančiam tikslui, o tyla ar tyli, neišspręsta išimtis patvirtina būtent tą baimę, kuri pirmiausia varo manipuliavimo elgesį.

### Padarykite manipuliavimo riziką pačią bendru, skaidriu pokalbiu, o ne paslėptu vadovų rūpesčiu

Užuot traktavę manipuliavimo riziką kaip kažką, dėl ko vadovybė nerimauja privačiai, atvirai pasidalykite 1.2 temos apsauginių tvorų poravimo logika su matuojamomis komandomis: paaiškinkite tiesiogiai, kodėl egzistuoja konkreti apsauginė tvora, kokį manipuliavimo modelį ji sukurta pagauti, ir pakvieskite komandos pačios nuomonę, ar apsauginė tvora gerai suprojektuota. Šis skaidrumas, įrėminantis visą komandą kaip partnerius, užkertančius kelią manipuliavimui, o ne objektus, kuriuos stebima dėl jo, kuria iš esmės kitokį santykį su metrikų programa nei sistema, kuri tyliai policijuoja manipuliavimą iš viršaus niekada neaptardama rizikos atvirai.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Iš viršaus nuleista nuostata su minimaliu komandų įsitraukimu | Greita diegti, nuoseklus dizainas | Didelė baimės varomo manipuliavimo ir mažo pasitikėjimo rizika nuo pat pradžių |
| Komandų įtraukiamas, kartu kuriamas diegimas | Kuria tikrą pasitikėjimą ir pritarimą, mažesnė manipuliavimo rizika | Lėčiau diegiamas, reikalauja daugiau koordinavimo pastangų |
| Vertinamasis naudojimas iš pirmos dienos | Jaučiasi efektyvu, greitai susieja metrikas su pasekmėmis | Sukelia didžiausią baimę ir manipuliavimo riziką, kol dar nenustatytas joks pasitikėjimas |
| Pratęstas vien diagnostinis įrodymo laikotarpis prieš bet kokį vertinamąjį naudojimą | Kuria patvarų, įrodymais pagrįstą pasitikėjimą | Lėčiau realizuojamas bet koks vertinamasis panaudojimas, kurio vadovybė galiausiai gali norėti |

Pagrindinė įtampa yra **diegimo greitis prieš pasitikėjimo kūrimą**. Greitas, iš viršaus nuleistas diegimas paleidžia metrikų programą greitai, bet su tikra rizika sukelti būtent tą baimę ir manipuliavimą, nuo kurių ši knyga įspėjo nuo pat savo pirmosios temos; lėtesnis, komandų įtraukiamas, pirmiausia diagnostinis diegimas užtrunka ilgiau, bet kuria patvarų pasitikėjimą, dėl kurio gautus duomenis iš viso verta rinkti. Išspręskite įtampą tvirtai pasitikėjimo kūrimo naudai, nes metrikų programa, kuri paleidžiama greitai, bet duoda iškraipytus, nepatikimus duomenis, tikra prasme nepasiekė nieko, už ką ši knyga pasisakė, kad ir kaip greitai buvo įdiegta.

## Klausimai aptarti su komanda

1. **Ar mūsų dabartinės metrikų programos tikslas ir aiškūs ne tikslai buvo perteikti prieš diegimą, ar inžinieriai pirmiausia sužinojo apie ją ir tik vėliau išgirdo raminimą, kaip ji bus naudojama?** Jei raminimas atėjo reaktyviai, o ne iniciatyviai, pati ta seka galėjo jau neigiamai suformuoti ankstyvą pasitikėjimą, verta tai įvardyti sąžiningai.

2. **Ar matuojami žmonės buvo įtraukti į metrikų, aprašančių jų pačių darbą, kūrimą, ar sistema buvo primesta be indėlio?** Įvertinkite savo faktinį diegimo procesą pagal šį konkretų testą, nes įsitraukimas svarbus nepriklausomai nuo to, kaip gerai galiausiai pavyko metrikos dizainas.

3. **Ar mūsų metrikų programa išlaikė tikrai vien diagnostinį naudojimą per kelis ataskaitų ciklus, ar vertinamasis naudojimas įsiskverbė anksčiau, nei rekomenduotų pasitikėjimą kuriantis diegimas?** Sąžiningai atsekite faktinę istoriją; nuslinkimas čia dažnai vyksta palaipsniui ir neformaliai, o ne per vieną aiškų politikos pakeitimą.

4. **Ar metrika kada nors buvo panaudota baudžiamai, net kartą, net neformaliai, ir kaip organizacija reagavo?** Jei taip nutiko, sąžiningai įvertinkite, ar atsakas buvo greitas ir matomas, ar tylus ir neišspręstas, nes tas atsakas formavo pasitikėjimą visa programa gerokai labiau nei pats pradinis incidentas.

5. **Ar matuojamos komandos supranta, kodėl egzistuoja kiekviena apsauginė tvora, ar manipuliavimo prevencijos logika lieka privačiu vadovų rūpesčiu, apie kurį jiems niekada nepasakoma tiesiogiai?** Aptarkite, ar jūsų organizacijos apsauginių tvorų pagrindimas (1.2 tema) iš tikrųjų buvo pasidalytas skaidriai, ar liko neišsakytu, užkulisiniu dizaino svarstymu.

6. **Jei šiandien pradėtume savo metrikų diegimą iš naujo, pilnai taikydami šios temos rekomendacijas, kiek skirtingai atrodytų procesas nuo to, kas iš tikrųjų įvyko?** Šis retrospektyvus minties eksperimentas dažnai atskleidžia konkrečias, įvardijamas vietas, kur pasitikėjimo kūrimas buvo sutrumpintas esant laiko spaudimui, verta iš to mokytis net jei pradinio diegimo atšaukti neįmanoma.

## Sektorių perspektyva

**Startuolis.** Pasitikėjimą tokiu mastu dažnai lengviau sukurti, nes tiesioginis kasdienis pokalbis natūraliai suteikia skaidrumą, kurį rekomenduoja ši tema. Rizika yra praleisti sąmoningą tikslo ir ne tikslų komunikavimą vien todėl, kad jis atrodo nereikalingas mažoje, glaudžioje komandoje, prielaida, kuri gali tyliai subyrėti komandai augant ir naujiems darbuotojams prisijungiant be to paties bendro konteksto.

**Maža įmonė.** Paprastas, tiesioginis pokalbis apie tai, kodėl įvedama nauja metrika ir kam ji bus ar nebus naudojama, vykęs prieš diegimą, o ne po to, kai iškyla rūpesčiai, užfiksuoja didžiąją šios temos vertės dalį be formalaus proceso tokiu mastu.

**Didelė įmonė.** Didelės organizacijos mastas ir beasmeniškumas daro šios temos rekomendacijų vykdymą ir sunkesnį gerai atlikti, ir kritiškesnį atlikti teisingai, nes vienas netinkamai tvarkytas incidentas gali užnuodyti pasitikėjimą dešimtyse komandų, kurios apie jį išgirsta iš antrų rankų, o ne patiria tiesiogiai. Investuokite sąmoningai į pratęstą, pirmiausia diagnostinį įrodymo laikotarpį, kurį rekomenduoja ši tema, ir nustatykite aiškų, greitą, matomą atsako protokolą bet kokiam metrikų panaudojimo incidentui prieš jam įvykstant.

**Valdžios sektorius.** Viešojo sektoriaus organizacijos dažnai įveda metrikų programas esamų profesinių sąjungų apsaugų, nusistovėjusios valstybės tarnybos kultūros ir, kai kuriais atvejais, istorinio nepasitikėjimo matavimo iniciatyvomis, susijusiomis su ankstesniais veiklos valdymo ginčais, kontekste. Taikykite šios temos rekomendacijas su ypatingu kantrumu ir formalumu, galbūt tiesiogiai įtraukdami profesinių sąjungų ar darbuotojų atstovų indėlį į dizaino procesą, ir tikėkitės, kad pasitikėjimo kūrimo laikotarpis bus tikrai ilgesnis nei tipiniame privačiojo sektoriaus kontekste.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovės pradinį išsamaus inžinerijos metrikų skydelio diegimą, visiškai suprojektuotą centrinės platformos komandos be komandų lygio indėlio, sutiko plati, tyli rezistencija: inžinieriai visoje organizacijoje per kelias savaites pradėjo neformaliai manipuliuoti savo pačių pranešamais skaičiais, tiksliai taip, kaip 1.2 tema numato nepasitikimai, iš viršaus nuleistai metrikų sistemai. Pakartotinis paleidimas po šešių mėnesių, šį kartą tiesiogiai įtraukiant komandų atstovus į metrikų atranką ir apsauginių tvorų dizainą ir aiškiai įsipareigojant bei tada tikrai išlaikant šešių mėnesių vien diagnostinį laikotarpį prieš bet kokį pokalbį apie platesnį naudojimą, davė išmatuojamai patikimesnius duomenis per metus: vidinis auditas, lyginantis pačių pranešamus ir grandinėje instrumentuotus diegimų skaičius, parodė, kad skirtumas tarp jų reikšmingai sumažėjo, palyginti su pradinio diegimo ankstyvaisiais mėnesiais.

**Valdžios sektorius.** Valstijos vyriausybės agentūros pirmasis bandymas įvesti inžinerijos metrikas buvo visiškai atsisakytas dvejais metais anksčiau po vieno incidento, kai vadovas neformaliai paminėjo individualaus asmens aktyvumo duomenis veiklos pokalbyje, izoliuotas, bet neišspręstas incidentas, kuris užnuodijo pasitikėjimą visa iniciatyva visoje agentūroje daugeliui metų, o darbuotojai vis dar su matomu skepticizmu minėjo „metrikų reikalą“ ilgai po to, kai pradinė programa buvo tyliai padėta į lentyną. Nauja, sąmoningai pakartotinai paleista programa aiškiai ir viešai sprendė šią istoriją tiesiogiai, pripažindama praeities netinkamą tvarkymą, įsipareigodama konkrečiai, paskelbtai nebaudžiančio naudojimo politikai su vardiniu atskaitingu vadovybės globėju ir nustatydama greitą, skaidrų atsako protokolą bet kokiam būsimam netinkamo naudojimo rūpesčiui. Šis aiškus praeities nesėkmės pripažinimas, užuot tiesiog paleidus iš naujo tarsi istorijos nebūtų, buvo konkrečiai darbuotojų atstovų įvertintas kaip priežastis, kodėl antrasis bandymas pelnė tikrą pasitikėjimą, ten, kur pirmasis nepelnė.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už pasitikėjimą kuriantį, baimės vengiantį diegimą yra, tiesiog, patikimi duomenys, be kurių kiekvienas kitas šios knygos kruopštaus metrikų dizaino darbas neduoda nieko tikros vertės. Aukščiau pateiktas įmonės pavyzdys tai rodo konkrečiai ir išmatuojamai: pakartotinai paleistos programos duomenys buvo įrodomai tikslesni nei pradinio, baimės varomo diegimo duomenys buvo, tiesioginė, kiekybiškai įvertinama grąža už papildomą pasitikėjimo kūrimo investiciją.

Bendra nuosavybės kaina pirmiausia yra laikas ir organizacinė kantrybė: pratęstas pirmiausia diagnostinis įrodymo laikotarpis, komandų įsitraukimo pastangos dizaine ir nuolatinė disciplina reaguoti greitai ir matomai į bet kokį netinkamo naudojimo incidentą. Ta kaina yra reikšminga, bet tai būtina, neišvengiama kaina už patikimus duomenis, nuo kurių priklauso kiekviena kita šios knygos tema; greitas diegimas, praleidžiantis šią investiciją, duoda metrikų programą, kuri atrodo išbaigta, bet tyliai bevertė, iškreipta būtent tuo manipuliavimu, nuo kurio ši knyga įspėjo nuo pat savo pirmosios esminės temos.

## Antišablonai ir spąstai

- **Iš viršaus nuleistas diegimas be komandų įsitraukimo į metrikų dizainą:** sukelia baimę ir manipuliavimą nuo pat pradžių, nepaisant to, kaip gerai suprojektuotos pačios metrikos.
- **Reaktyvus, o ne iniciatyvus tikslo ir ne tikslų komunikavimas:** leidžia nerimastingoms spekuliacijoms užpildyti tuštumą ir formuoti ankstyvus, sunkiai atkuriamus įspūdžius.
- **Skubėjimas į vertinamąjį naudojimą, kol nepraėjo tikras vien diagnostinis pasitikėjimo laikotarpis:** vienintelis dažniausias būdas, kuriuo nauja metrikų programa nedelsiant sukelia manipuliavimo elgesį.
- **Tylus, neišspręstas atsakas į metrikų netinkamo naudojimo incidentą:** patvirtina būtent tą baimę, kuri varo manipuliavimą, ir daro ilgalaikę žalą pasitikėjimui visa programa.
- **Apsauginių tvorų ir manipuliavimo prevencijos logikos laikymas privačiu vadovų rūpesčiu:** praleidžia pasitikėjimo kūrimo progą per skaidrų, bendrą pagrindimą su matuojamomis komandomis.
- **Anksčiau netinkamai tvarkytos metrikų programos pakartotinis paleidimas tiesiogiai nepripažįstant praeities nesėkmės:** pakartoja pradinę nepakankamo skaidrumo klaidą, šį kartą sustiprintą neišspręsta istorija.

## Brandos modelis

- **1 lygis, Pradinis:** Metrikos diegiamos iš viršaus be komandų įsitraukimo, o tikslas ir ne tikslai perteikiami reaktyviai, jei išvis.
- **2 lygis, Plėtojimas:** Vyksta tam tikra komunikacija ir komandų įsitraukimas, bet nėra nuolatinio vien diagnostinio įrodymo laikotarpio ir aiškaus netinkamo naudojimo atsako protokolo.
- **3 lygis, Standartizavimas:** Naujos metrikų programos nuosekliai diegiamos su iniciatyvia komunikacija, komandų įsitraukimu į dizainą ir įsipareigotu vien diagnostiniu įrodymo laikotarpiu visoje organizacijoje.
- **4 lygis, Valdymas:** Egzistuoja greitas, skaidrus, išbandytas netinkamo naudojimo atsako protokolas, kuris buvo pritaikytas, o apsauginių tvorų pagrindimas atvirai dalijamasi su matuojamomis komandomis kaip standartine praktika.
- **5 lygis, Orkestravimas:** Organizacija turi įrodytą, ilgalaikę patikimų, mažai manipuliuojamų metrikų duomenų patirtį, tiesiogiai priskirtiną discipliną pasitikėjimą kuriančiai diegimo praktikai, ir ši patirtis aktyviai saugoma ir stiprinama su kiekviena nauja įvesta metrika.

## Idėjos diskusijai

1. Ar mūsų dabartinės metrikų programos tikslas buvo perteiktas prieš ar po to, kai kilo rūpesčių?
2. Ar matuojami žmonės buvo tikrai įtraukti į mūsų metrikų kūrimą, ar sistema buvo primesta?
3. Ar mūsų organizacija kada nors netinkamai panaudojo metriką baudžiamai ir kaip reagavome?
4. Ar matuojamos komandos supranta, kodėl egzistuoja mūsų apsauginės tvoros, ar tas pagrindimas laikomas privačiu?
5. Jei šiandien iš naujo paleistume savo metrikų programą su visišku dėmesiu šiai temai, ką darytume kitaip?

## Pagrindinės išvados

- **Baimė iškraipo duomenis greičiau ir kruopščiau nei bet kuris techninis trūkumas** metrikos dizaine; tobulai suprojektuota metrika, įdiegta blogai, vis tiek bus manipuliuojama.
- **Tiesiogiai įtraukite matuojamas komandas į metrikų dizainą** ir iniciatyviai perteikite tikslą bei aiškius ne tikslus prieš diegimą.
- **Pradėkite vien diagnostiškai ir įrodykite tai per kelis ciklus**, prieš net svarstant bet kokį vertinamąjį naudojimą.
- **Reaguokite į pirmąjį netinkamai tvarkytą incidentą nedelsiant ir matomai**; tyla patvirtina būtent tą baimę, kuri varo manipuliavimo elgesį.
- **Skaidriai dalykitės apsauginių tvorų ir manipuliavimo prevencijos pagrindimu** su matuojamomis komandomis, kurdami partnerystę, o ne policijavimo santykį.

## Šaltiniai ir papildoma literatūra

- *Drive: The Surprising Truth About What Motivates Us*, autorius Daniel H. Pink (vidinė ir išorinė motyvacija, tiesiogiai svarbi tam, kodėl baimė iškraipo metrikų varomą elgesį).
- *The Tyranny of Metrics*, autorius Jerry Z. Muller (organizacinės ir kultūrinės prastai įgyvendintų metrikų programų kainos).
- *Site Reliability Engineering: How Google Runs Production Systems*, redaktoriai Betsy Beyer, Chris Jones, Jennifer Petoff ir Niall Richard Murphy (nekaltinančios kultūros principai, kuriuos ši tema išplečia nuo incidentų reagavimo iki metrikų programos diegimo apskritai).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (organizacinės kultūros tyrimai, kuriais remiasi patikima, aukštos veiklos inžinerijos metrikų praktika).
