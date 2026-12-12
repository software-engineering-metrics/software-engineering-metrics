# 3.4 Aktyvumo metrikos ir jų ribos

## Apžvalga ir motyvacija

**Aktyvumas** (angl. Activity), SPACE raidė A (3.1 tema), skaičiuoja inžinerinio darbo kiekį, stebimą iš sistemos telemetrijos: įsipareigojimus, atidarytas užklausas, pakeistas kodo eilutes, palikus kodo peržiūros komentarus. Tai lengviausiai matuojama SPACE dimensija, nes kiekvienas iš šių įvykių jau automatiškai registruojamas įrankiuose, kuriuos inžinerijos komandos naudoja kasdien, ir būtent ta matavimo lengvybė daro šią dimensiją pavojingiausią, kuriai teikti per didelį svorį. Aktyvumas yra tikras, teisėtas signalas, naudojamas atsargiai. Naudojamas kaip atskiras produktyvumo tarpininkas, jis yra vienintelė labiausiai apeinama, labiausiai klaidinanti metrikų šeima visoje [programinės įrangos inžinerijos](https://en.wikipedia.org/wiki/Software_engineering) matavimo istorijoje.

Pagrindinė problema yra ta, kad aktyvumas matuoja judesį, o ne vertę. Įsipareigojimų skaičius neskiria įsipareigojimo, elegantiškai išsprendusio sunkią problemą, nuo įsipareigojimo, suskaidžiusio vieną prasmingą pakeitimą į penkis, kad atrodytų produktyviau (1.2 temos pakeitimo manipuliavimas, pritaikytas tiesiogiai šiai metrikų šeimai). Pakeistų kodo eilučių skaičius apdovanoja daugiažodiškumą, o ne daug vertingesnį įgūdį ištrinti nereikalingą kodą. Inžinierius, praleidžiantis visą dieną gilioje, nepertraukiamoje mintyje prieš parašydamas dešimt elegantiškų, gerai ištestuotų eilučių, pagal šias metrikas atrodo mažiau „aktyvus“ nei tas, kuris kas dvidešimt minučių įsipareigoja paviršutiniškus, neperžiūrėtus pakeitimus, nors pirmasis labai dažnai kuria daug daugiau tikros vertės.

Didelėms komandoms pagunda naudoti aktyvumo metrikas individualiam vertinimui yra nuolatinė ir gerai dokumentuota, nes aktyvumą lengva priskirti konkrečiam asmeniui ir lengva apskaičiuoti automatiškai, skirtingai nei sunkesnius, sąžiningesnius signalus kitose SPACE dimensijose. Ši tema egzistuoja būtent tam, kad įvardytų tą pagundą ir suteiktų komandoms kalbą bei įrodymus jai atsispirti, nes kai tik organizacija pradeda individualiai reitinguoti inžinierius pagal įsipareigojimų skaičių ar kodo eilutes, žala bendradarbiavimui, kodo kokybei ir moralei yra gerai dokumentuota ir sunkiai atšaukiama.

## Pagrindiniai principai

- **Aktyvumas matuoja judesį, o ne vertę.** Tai teisėtas kontekstinis signalas, niekada ne atskiras produktyvumo tarpininkas.
- **Tai vienintelė istoriškai labiausiai netinkamai naudota metrikų šeima programinės įrangos inžinerijos matavime.** Traktuokite tą istoriją kaip įspėjimą, o ne sutapimą.
- **Individualus aktyvumo reitingavimas beveik visada žalingas.** Jis kenkia bendradarbiavimui, apdovanoja matomą užimtumo imitaciją ir beveik iš karto kviečia manipuliavimą.
- **Aktyvumo duomenys naudingiausi suvestine, kaip kontekstas kitoms dimensijoms,** o ne kaip nepriklausomas signalas apie kurį nors vieną žmogų ar komandą.
- **Gilus, vertingas darbas dažnai atrodo tylus aktyvumo skydelyje.** Metrikų šeima struktūriškai šališka prieš būtent tokį mąstymą, kuris duoda geriausius inžinerinius rezultatus.

## Rekomendacijos

### Niekada nereitinguokite ir nevertinkite individų pagal neapdorotus aktyvumo skaičius

Tai vienintelė sunkiausia, svarbiausia šios temos taisyklė. Įsipareigojimų skaičius, kodo eilutės ir užklausų skaičius niekada neturėtų pasirodyti individualioje veiklos peržiūroje, lyginamajame reitinge ar bet kuriame kontekste, kur inžinieriaus atlygis, padėtis ar reputacija priklauso nuo skaičiaus. Tai tiesiogiai išplaukia iš 1.2 temos paskatų poveikio principo: akimirką, kai aktyvumas tampa paskatinta individualia metrika, beveik iš karto seka manipuliavimas, o gautas elgesys, įsipareigojimų pūtimas, pakeitimų smulkus skaidymas, vengimas gilaus, neapdainuoto darbo, duodančio mažai matomų įvykių, aktyviai kenkia organizacijai.

### Naudokite aktyvumo duomenis suvestine, kaip kontekstą, o ne kaip verdiktą

Aktyvumo duomenys tampa tikrai naudingi, kai agreguojami komandos lygiu ir skaitomi kartu su kitomis SPACE dimensijomis: staigus komandos lygio įsipareigojimų aktyvumo kritimas, sutampantis su pasitenkinimo kilimu, gali rodyti, kad komanda pagaliau turėjo atokvėpį giliai mąstyti ir sumokėti techninę skolą, teigiamas, o ne neigiamas modelis. Skaitomas izoliuotai, tas pats kritimas atrodo nerimą keliantis. Kontekstas iš kitų dimensijų yra tai, kas daro aktyvumo duomenis interpretuojamus, o ne klaidinančius.

### Teikite pirmenybę su kokybe susijusiems aktyvumo signalams, o ne neapdorotam kiekiui

Kur aktyvumo duomenys apskritai naudingi, teikite pirmenybę kokybei pakoreguotiems signalams, o ne neapdorotiems skaičiams: užklausos dydžiui, palyginti su peržiūros gyliu (2.9 tema), ar naujo kodo ir pašalinto kodo santykiui, kuris gali atskleisti, ar komanda kaupia sudėtingumą, ar aktyviai supaprastina. Šie pakoreguoti signalai vis dar yra aktyvumo dimensijos duomenys, bet atsispiria grubiausiam manipuliavimui, kurį kviečia neapdoroti skaičiai.

### Stebėkite būtent pakeitimo manipuliavimo modelį aktyvumo duomenyse

Dažniausias būdas, kuriuo aktyvumo metrikos apeinamos, yra būtent 1.2 temos pakeitimo modelis: tikrai prasmingo darbo skaidymas į daug smulkių, trivialių įvykių skaičiui išpūsti. Jei įsipareigojimų ar užklausų dažnis auga, o pakeitimų pagrindinis sudėtingumas ar dydis smarkiai krenta, ištirkite, prieš pripažindami tikrą produktyvumo pagerėjimą, naudodami tą pačią diagnostinę discipliną, kurią 2.10 tema rekomenduoja diegimų dažniui.

### Aiškiai įvardykite ir atgrasykite aktyvumo teatrą

**Aktyvumo teatras** yra darbas, atliekamas, sąmoningai ar ne, pirmiausia todėl, kad jis matomas ir suskaičiuojamas, o ne todėl, kad vertingas: dažni smulkūs įsipareigojimai, akivaizdus vėlyvų vakarų aktyvumas ar matomas užimtumas bendruose kanaluose. Aiškus šio modelio įvardijimas savo komandai ir skaidrumas, kad vadovybė neneša neapdoroto aktyvumo indėliui vertinti, pašalina didžiąją dalį paskatos jam atsirasti.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Individualus aktyvumo reitingavimas | Paprastas, lengvai apskaičiuojamas, atrodo tiesiogiai veiksmingas | Apeinamas beveik iš karto; kenkia bendradarbiavimui ir moralei; matuoja netinkamą dalyką |
| Jokio aktyvumo matavimo | Visiškai išvengia piktnaudžiavimo rizikos | Praranda tikrai naudingą kontekstinį signalą komandos lygio modeliams pastebėti |
| Komandos lygio suvestinis aktyvumas, skaitomas kontekste | Suteikia naudingą kontekstą be individualios rizikos | Reikia disciplinos interpretuoti kartu su kitomis dimensijomis, o ne izoliuotai |
| Kokybei pakoreguoti aktyvumo signalai | Atsispiria grubiausiam neapdorotų skaičių manipuliavimui | Sudėtingiau apskaičiuoti ir paaiškinti nei paprastą skaičių |

Pagrindinė įtampa yra **naudingumas prieš piktnaudžiavimo riziką**. Aktyvumo duomenys, atidžiai skaitomi suvestine ir kontekste, yra tikrai naudingi pastebint modelius, tokius kaip netvarus tempas ar komanda, tyliai randanti vietos techninei skolai spręsti. Tie patys duomenys, naudojami kaip individuali rezultatų kortelė, yra beveik vienodai žalingi. Išspręskite įtampą ne vengdami aktyvumo duomenų visiškai, bet sukurdami griežtą organizacinę taisyklę prieš individualų naudojimą, kartu leisdami ir net skatindami apgalvotą, kontekstualizuotą komandos lygio naudojimą.

## Klausimai aptarti su komanda

1. **Ar kas nors mūsų organizacijoje kada nors buvo vertinamas, formaliai ar neformaliai, naudojant neapdorotą aktyvumo skaičių, pvz., įsipareigojimus ar kodo eilutes?** Paklauskite tiesiogiai ir būkite pasirengę nemaloniam, bet būtinam atsakymui; šis piktnaudžiavimas dažnai vyksta tyliai, per atsitiktinę vadovo pastabą, niekada netapdamas oficialia politika.

2. **Kaip aktyvumo teatras atrodytų būtent mūsų komandoje ir ar matėme jo požymių?** Konkrečios, tikėtinos formos, kurią šis modelis galėtų įgyti jūsų pačių komandoje, įvardijimas daug palengvina jo atpažinimą, jei jis pradeda vykti.

3. **Kai mūsų komandos lygio aktyvumo duomenys pasikeičia, ar interpretuojame juos kartu su kitomis SPACE dimensijomis, ar izoliuotai?** Aktyvumo kritimas, skaitomas izoliuotai, atrodo nerimą keliantis; tas pats kritimas, skaitomas kartu su pasitenkinimo ar veiklos rezultatų pagerėjimu, gali atrodyti kaip tikrai teigiamas modelis. Patikrinkite savo faktinę peržiūros praktiką pagal šį skirtumą.

4. **Ar kada nors matėme, kaip augantį įsipareigojimų ar užklausų dažnį lydi mažėjantis vidutinis pakeitimo dydis, rodantis smulkų skaidymą, o ne tikrą produktyvumo prieaugį?** Paimkite tikrus duomenis ir patikrinkite šį konkretų pakeitimo manipuliavimo modelį.

5. **Kaip šiuo metu kalbame apie „kas prisideda daugiausiai“ mūsų komandoje ir ar tas pokalbis numanomai remiasi aktyvumo duomenimis net be formalios metrikos?** Neformalus, nematuotas šališkumas link matomo užimtumo gali formuoti suvokimą ir atlygį net be aiškios aktyvumu pagrįstos politikos; atskleiskite tai sąžiningai.

6. **Kaip atrodo tikrai vertingas, bet tylus darbas, gilus mąstymas, kruopštus dizainas, mentorystė, mūsų komandoje ir kaip užtikriname, kad jis būtų pripažintas, nors generuoja mažai matomų aktyvumo duomenų?** Šis klausimas yra teigiamas ankstesnių papildinys: įvardijus, kaip atrodo geras, tylus darbas, padeda apsaugoti jį nuo praleidimo garsesnio, labiau suskaičiuojamo darbo naudai.

## Sektorių perspektyva

**Startuolis.** Su maža, glaudžiai bendradarbiaujančia komanda aktyvumo duomenys paprastai matomi be jokio skydelio, o šios temos įspėjama individualaus reitingavimo rizika mažiau tikėtina tiesiog todėl, kad visi jau žino, ką veikia visi kiti. Rizika vietoj to yra steigėjas, nesąmoningai teikiantis pirmenybę matomai „užimtai“ elgsenai priimdamas ankstyvus įdarbinimo ar kapitalo sprendimus.

**Maža įmonė.** Aktyvumo duomenis iš esamų įrankių gerai peržvelgti bendram komandos pralaidumo pojūčiui, bet atsispirkite jų naudojimui tiesiogiai lyginti individualius prisidedančiuosius; mažos komandos tikroji vertė dažnai koncentruojasi keliuose žmonėse, atliekančiuose tylų, didelio svertinio poveikio darbą, kurį įsipareigojimų skaičiaus vaizdas sistemingai nuvertintų.

**Didelė įmonė.** Čia individualaus reitingavimo pagunda stipriausia ir žalingiausia, nes aktyvumo duomenys yra lengviausias signalas, kurį galima paimti veiklos peržiūros procesui, apimančiam tūkstančius inžinierių, o spaudimas rasti *kokį nors* kiekybinį įvestį yra realus. Sukurkite aiškią, pranešamą, vykdomą politiką prieš individualų aktyvumo reitingavimą ir periodiškai audituokite veiklos peržiūros praktikas patikrindami, ar politika iš tikrųjų laikomasi praktikoje, o ne tik deklaruojama.

**Valdžios sektorius.** Aktyvumo metrikas gali būti viliojanti cituoti viešoje ataskaitoje kaip produktyvumo įrodymą („dešimt tūkstančių įsipareigojimų šiais metais“), bet tokia antraštė yra beveik beprasmė ir gali pakviesti būtent netinkamą patikrinimą, kai tik išmanantis peržiūrėtojas nurodo, kad neapdorotas aktyvumas nieko nesako apie rezultatus. Vietoj to pranešite rezultatų ir veiklos rezultatų duomenis (3.3 tema) ir venkite aktyvumo skaičių bet kurioje išoriškai nukreiptoje komunikacijoje.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovės inžinerijos vadovybė be formalios politikos buvo pradėjusi neformaliai nurodyti individualių įsipareigojimų dažnio duomenis paaukštinimo diskusijose. Vidinė peržiūra, paskatinta nesusijusio kaitos analizės projekto, nustatė, kad inžinieriai, dirbantys prie sudėtingiausių, vertingiausių bendrovės sistemų, reikalaujančių ilgų kruopštaus dizaino darbo laikotarpių prieš parašant bet kokį kodą, sistemingai turėjo mažesnį įsipareigojimų skaičių nei inžinieriai, dirbantys prie paprastesnių, laipsniškiau kuriamų sistemų, ir dėl to buvo subtiliai nuskriausti paaukštinimo pokalbiuose. Vadovybė išleido aiškią, pranešamą politiką, draudžiančią nuorodas į aktyvumo skaičius veiklos ir paaukštinimo diskusijose, ir perkėlė paaukštinimo įrodymus į kelių signalų veiklos rezultatų požiūrį iš 3.3 temos.

**Valdžios sektorius.** Skaitmeninių paslaugų agentūra, spaudžiama parodyti produktyvumą įstatymų leidžiamosios valdžios priežiūros komitetui, iš pradžių pasiūlė pranešti bendrą įsipareigojimų ir parašytų kodo eilučių skaičių visoje inžinerijos programoje kaip pristatytos vertės įrodymą. Vidinis techninis patarėjas pasipriešino, teisingai pažymėdamas, kad toks įrėminimas kvietė būtent netinkamą patikrinimą, nes techniškai raštingas komiteto narys galėjo lengvai nurodyti, kad neapdorotas kodo kiekis nieko nesako apie tai, ar kodas veikė ar buvo svarbus. Agentūros peržiūrėta ataskaita vietoj to naudojo rezultatų metrikas (5.3 tema): piliečių pranešamų klaidų sumažėjimą ir sėkmingo savitarnos užbaigimo padidėjimą, kurios gerokai geriau atlaikė komiteto klausimus nei aktyvumo skaičiai būtų atlaikę.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už teisingą aktyvumo metrikų naudojimą, kontekstualų, o ne kaip individualias rezultatų korteles, yra išvengta žala: organizacijos, individualiai reitinguojančios inžinierius pagal aktyvumą, patikimai mato manipuliavimo elgseną, sumažėjusį bendradarbiavimą (inžinieriai saugo savo matomą išvestį, o ne padeda kolegai) ir sistemingą šališkumą prieš gilų, didelio svertinio poveikio darbą, kuris dažnai duoda didžiausią vertę, generuodamas mažiausiai matomo aktyvumo. Šios žalos atšaukimas, kai ji įsitvirtino veiklos peržiūros kultūroje, yra tikrai sunkus ir lėtas.

Bendra šio spąsto vengimo kaina daugiausia yra organizacinė disciplina: aiški, nuosekliai vykdoma politika prieš individualų aktyvumo reitingavimą ir įsipareigojimas investuoti į sunkesnį, sąžiningesnį veiklos rezultatų matavimą, aprašytą 3.3 temoje, vietoj to. Ta disciplina kainuoja mažiau nei klaidingi paaukštinimo sprendimai, pažeistas bendradarbiavimas ir manipuliavimo elgsena, kurią individualios aktyvumo metrikos laikui bėgant patikimai sukelia.

## Antišablonai ir spąstai

- **Individualus reitingavimas pagal įsipareigojimų skaičių ar kodo eilutes:** žalingiausias, istoriškai dažniausias piktnaudžiavimas visoje šioje knygoje.
- **Aktyvumo teatras:** darbas, atliekamas pirmiausia dėl matomumo, o ne vertės, visiškai nuspėjamas atsakas į aktyvumu pagrįstą vertinimą.
- **Komandos lygio aktyvumo kritimo interpretavimas izoliuotai, netikrinant kitų SPACE dimensijų:** gali supainioti tikrai teigiamą modelį su nerimą keliančiu.
- **Neapdorotų aktyvumo skaičių citavimas išorinėje ar vadovybei skirtoje komunikacijoje:** kviečia būtent netinkamą patikrinimą ir mažai sako apie faktinę vertę.
- **Sistemingas gilaus, kruopštaus darbo, generuojančio mažai matomų įvykių, nuvertinimas:** struktūrinis šališkumas, įmontuotas visoje šioje metrikų šeimoje.
- **Neformalus, nepolitikuotas aktyvumo šališkumas, įsiskverbiantis į paaukštinimo ar peržiūros pokalbius:** žalingas net be oficialios metrikos už jo.

## Brandos modelis

- **1 lygis, Pradinis:** Aktyvumo metrikos naudojamos, formaliai ar neformaliai, individams vertinti ar reitinguoti, nesuvokiant rizikos.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras rizikos suvokimas, bet jokia aiški politika netrukdo aktyvumo duomenims neformaliai veikti peržiūras ar paaukštinimo diskusijas.
- **3 lygis, Standartizavimas:** Aiški, pranešta visos organizacijos politika draudžia individualų aktyvumo reitingavimą, o aktyvumo duomenys naudojami tik suvestiniame, komandos lygio kontekste.
- **4 lygis, Valdymas:** Veiklos peržiūros ir paaukštinimo praktikos periodiškai audituojamos patikrinant, ar politikos laikomasi praktikoje, o kokybei pakoreguoti aktyvumo signalai pakeičia neapdorotus skaičius, kur aktyvumo duomenys apskritai naudojami.
- **5 lygis, Orkestravimas:** Organizacija įrodomai perkėlė vertinimo kultūrą nuo aktyvumo metrikų link 3.3 temos kelių signalų veiklos rezultatų požiūrio, su matomu bendradarbiavimo pagerėjimu ir sumažėjusia manipuliavimo elgsena kaip įrodymu, kad poslinkis suveikė.

## Idėjos diskusijai

1. Ar kas nors čia kada nors jautėsi vertinamas, net neformaliai, pagal tai, kiek „užimtas“ atrodė jo aktyvumas?
2. Kaip aktyvumo teatras atrodytų būtent mūsų komandoje?
3. Ar turime aiškią, užrašytą politiką prieš individualų aktyvumo reitingavimą ir ar jos iš tikrųjų laikomasi?
4. Koks tylus, didelės vertės darbas mūsų komandoje šiuo metu generuoja mažiausiai matomų aktyvumo duomenų?
5. Kaip perprojektuotume savo veiklos peržiūros įrodymus, kad visiškai pašalintume aktyvumo skaičius?

## Pagrindinės išvados

- Aktyvumas matuoja **judesį, o ne vertę**; tai vienintelė istoriškai labiausiai netinkamai naudota metrikų šeima programinės įrangos inžinerijoje.
- **Niekada nereitinguokite ir nevertinkite individų** pagal neapdorotus aktyvumo skaičius; tai sunkiausia ir svarbiausia šios temos taisyklė.
- Naudokite aktyvumo duomenis **suvestine, kaip kontekstą** kitoms SPACE dimensijoms, niekada kaip atskirą verdiktą.
- Stebėkite **aktyvumo teatrą** ir **pakeitimo manipuliavimo modelį** (1.2 tema) būtent šioje metrikų šeimoje.
- Gilus, didelės vertės darbas dažnai generuoja **mažiausiai matomų aktyvumo duomenų**; apsaugokite jį nuo sistemingo nuvertinimo.

## Šaltiniai ir papildoma literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, „The SPACE of Developer Productivity“, *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, autoriai Tom DeMarco ir Timothy Lister (argumentas prieš inžinierių matavimą pagal matomą užimtumą).
- *Deep Work: Rules for Focused Success in a Distracted World*, autorius Cal Newport (nepertraukiamo, tylaus darbo vertė, kurią aktyvumo metrikos sistemingai nepakankamai suskaičiuoja).
- *The Tyranny of Metrics*, autorius Jerry Z. Muller (metrikų fiksacija ir jos kaina, tiesiogiai taikoma aktyvumu pagrįstam vertinimui).
