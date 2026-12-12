# 4.1 Kodo sudėtingumo metrikos

## Apžvalga ir motyvacija

**[Ciklomatinis sudėtingumas](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**, 1976 m. pristatytas Thomas J. McCabe, skaičiuoja nepriklausomų kelių per kodo valdymo srautą skaičių: kiekvienas `if`, ciklas ir šaka prideda prie skaičiaus. Jis tebėra plačiausiai naudojama kodo sudėtingumo metrika beveik po penkiasdešimties metų, kartu su giminaičiais, tokiais kaip pažintinis sudėtingumas (kuris stipriau sveria įdėtą ir sunkiai sekamą valdymo srautą nei McCabe originalus tiesinis skaičius) ir įdėjimo gylis. Šios metrikos dalijasi tikra, patvirtinta įžvalga: kodą, turintį daugiau nepriklausomų kelių, sunkiau visiškai ištestuoti, sunkiau suprasti ir, remiantis dešimtmečių empiriniais tyrimais, išmatuojamai labiau tikėtina, kad jame bus defektų.

Ši tema traktuoja tą įžvalgą su tikra pagarba, o jos ribas traktuoja lygiai taip pat rimtai. Sudėtingumo metrikos matuoja vieną konkrečią kodo savybę, o kodo bazė gali būti paprasta pagal kiekvieną sudėtingumo metriką, vis tiek būdama prastai suprojektuota, blogai pavadinta ar koncepciškai nenuosekli būdais, kurių joks šakų skaičiavimo algoritmas negali aptikti. Ir atvirkščiai, kai kurioms neredukuojamai sudėtingoms problemoms tikrai reikia sudėtingo kodo joms teisingai išspręsti, o komanda, spaudžiama minimizuoti sudėtingumo balą, gali sukurti kodą, kuris gerai vertinamas, bet iš tikrųjų sunkiau suprantamas, išskleisdama esminį sudėtingumą per daugiau failų ir netiesioginio kreipimosi sluoksnių, o ne jį sumažindama.

Didelėms komandoms sudėtingumo metrikos užsitarnauja savo vietą kaip atrankos įrankis: būdas rasti tarp tūkstančių failų mažą poaibį, labiausiai tikėtinai atsiperkantį atidesniu žvilgsniu, o ne kaip atskiras verdiktas apie kodo kokybę. Įmonių ir valdžios organizacijos, prižiūrinčios kodo bazes, per dideles, kad kuris nors asmuo būtų jas perskaitęs visas, priklauso nuo šios atrankos funkcijos nukreipiant ribotas refaktorinimo ir peržiūros pastangas ten, kur jos duos daugiausia gero.

## Pagrindiniai principai

- **Sudėtingumo metrikos prognozuoja testavimo ir defektų sunkumą; jos tiesiogiai nematuoja kokybės.** Traktuokite jas kaip vieną įvestį, o ne verdiktą.
- **Sudėtingumo balas pažeidžiamas manipuliavimo per paslėpimą, o ne tik tikrą supaprastinimą.** Sudėtingumo išskaidymas per daugiau failų gali sumažinti balą iš tikrųjų nepadarant kodo lengviau suprantamo.
- **Dalis sudėtingumo yra esminė, o ne atsitiktinė.** Tikrai sunkiai problemai gali reikėti tikrai sudėtingo kodo; tikslas yra minimizuoti atsitiktinį sudėtingumą, o ne išskirtinai pašalinti visą sudėtingumą.
- **Naudokite sudėtingumo metrikas atrankai, o ne kaip individualią ar komandos rezultatų kortelę.** Jos nurodo, kur žiūrėti, o ne ką kaltinti.
- **Tendencija ir išimtys svarbesnės už bet kokį absoliutų slenkstį.** Augančią tendenciją ar kraštutinę išimtį lengviau veiksmingai spręsti nei vieną visos komandos vidurkį.

## Rekomendacijos

### Naudokite sudėtingumo metrikas peržiūros ir refaktorinimo pastangoms atrinkti

Paleiskite sudėtingumo analizę visoje kodo bazėje ir naudokite rezultatus prioritetizuoti, kur atidesnė žmogaus peržiūra ar refaktorinimo investicija atsipirks labiausiai: funkcijos ar failai, vertinami gerokai aukščiau paties kodo bazės tipinio diapazono, yra vertingiausios vietos žiūrėti pirmiausia. Šis atrankos naudojimas, radimas, kur žiūrėti, yra gynamiausias ir vertingiausias sudėtingumo metrikų taikymas, daug labiau nei jų naudojimas kaip absoliučių praėjo/nepraėjo vartų.

### Nustatykite slenksčius pagal savo kodo bazę, o ne universalų skaičių

Absoliutūs sudėtingumo slenksčiai, nekritiškai pasiskolinti iš pramonės konvencijos (dešimties sudėtingumo balas yra dažnai cituojama nykščio taisyklė), gali būti arba per švelnūs, arba per griežti, priklausomai nuo jūsų srities: analizatorius ar taisyklių variklis gali turėti teisėtai aukštesnį bazinį sudėtingumą nei tipinė CRUD paslauga. Sukalibruokite savo slenksčius pagal savo kodo bazės faktinį pasiskirstymą ir traktuokite slenksčio pažeidimą kaip paskatą pažiūrėti atidžiau, o ne kaip automatinį kūrimo nesėkmę, nebent jūsų komanda sąmoningai pasirinko tą griežtesnę politiką pilnai suvokdama jos kompromisus.

### Stebėkite manipuliavimą per skaidymą be tikro supaprastinimo

Dažniausias būdas, kuriuo sudėtingumo balai apeinami, yra 1.2 temos pakeitimo modelis, pritaikytas šiai konkrečiai metrikai: vienos tikrai sudėtingos funkcijos skaidymas į kelias mažesnes funkcijas, kurios atskirai vertinamos gerai, o visa sistema lieka tokia pat sunkiai suprantama, ar kartais tampa sunkiau, nes logika dabar išsklaidyta per daugiau failų su daugiau netiesioginio kreipimosi tarp jų. Suporuokite sudėtingumo metrikas su kokybine peržiūra, ar skaidymas tikrai išaiškino kodą, ar tik perkėlė sudėtingumą ten, kur metrika jo nebegalėjo matyti.

### Atskirkite esminį sudėtingumą nuo atsitiktinio prieš reaguodami

Prieš traktuodami aukštą sudėtingumo balą kaip problemą taisyti, paklauskite, ar pagrindinei problemai tikrai reikia tiek nepriklausomų kelių, mokesčių kodo skaičiavimo logika teisėtai turi daug šakų, pavyzdžiui, ar sudėtingumas kyla iš išvengiamų priežasčių: giliai įdėtų sąlygų, kurias būtų galima išlyginti, dubliuotos logikos, kurią būtų galima konsoliduoti, ar neaiškių atsakomybės ribų, kurias būtų galima perbraižyti. Tik antroji kategorija yra tikra kokybės problema, kuriai taisyti ši metrika turėtų jus paskatinti.

### Sekite tendenciją ir išimtis, o ne tik momentinį vidurkį

Visos kodo bazės vidutinio sudėtingumo balo šiek tiek pasikeitimas retai pats savaime veiksmingas; konkretaus failo sudėtingumo staigus augimas per kelis pakeitimus ar nedidelis kraštutinių išimčių skaičius kitaip gerai besielgiančioje kodo bazėje yra daug naudingesni signalai. Sekite ir tendenciją laikui bėgant, ir išimčių uodegą ir naudokite jas konkrečiam, tiksliniam tyrimui paskatinti, o ne plačiai, nesutelktai sudėtingumo mažinimo iniciatyvai.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Absoliutus universalus slenkstis | Paprastas, nuoseklus, lengvai automatizuojamas | Ignoruoja teisėtus srities skirtumus; gali būti apeinamas skaidymu |
| Kodo bazei santykinis slenkstis | Geriau sukalibruotas pagal faktinį kontekstą | Reikia daugiau nustatymo ir periodinio perkalibravimo |
| Sudėtingumas kaip automatiniai kūrimo vartai | Užtikrina nuoseklumą be žmogaus peržiūros pridėtinių sąnaudų | Gali blokuoti teisėtai sudėtingą, bet gerai suprojektuotą kodą arba apdovanoti paslėptą skaidymą |
| Sudėtingumas kaip atrankos signalas žmogaus peržiūrai | Pagauna tikras kokybės problemas, kurias vien skaidymas praleistų | Reikia daugiau žmogaus peržiūros laiko nei visiškai automatiniams vartams |

Pagrindinė įtampa yra **automatizavimas prieš sprendimą**. Visiškai automatiniai sudėtingumo vartai pigūs įgyvendinti ir nuoseklūs, bet jie gali ir blokuoti teisėtai sudėtingą, gerai suprojektuotą kodą, ir apdovanoti paviršutinišką skaidymą, apeinantį balą iš tikrųjų nieko nesupaprastinant. Išspręskite įtampą naudodami automatinę sudėtingumo analizę kandidatams peržiūrai išryškinti, o patį sprendimą, ar šis sudėtingumas esminis, ar atsitiktinis, ar šis refaktorinimas tikrai išaiškino, ar tik perkėlė sudėtingumą, rezervuodami žmogaus peržiūrėtojui, o ne vien kietiems automatiniams vartams.

## Klausimai aptarti su komanda

1. **Ar mūsų sudėtingumo slenksčiai sukalibruoti pagal mūsų pačių kodo bazės faktinį pasiskirstymą, ar nekritiškai pasiskolinti iš bendros pramonės konvencijos?** Paimkite savo kodo bazės tikrą sudėtingumo pasiskirstymą ir patikrinkite, ar jūsų dabartiniai slenksčiai turi prasmės pagal jį, o ne darykite prielaidą, kad dažnai cituojamas skaičius universaliai taikomas jūsų sričiai.

2. **Ar kada nors matėme funkciją, suskaidytą į kelias mažesnes, nepadarant gauto kodo iš tikrųjų lengviau suprantamo?** Tai aiškiausias šios temos įspėjamo skaidymo manipuliavimo modelio ženklas. Pažvelkite į neseną refaktorinimą, paskatintą pirmiausia sudėtingumo balo, ir sąžiningai įvertinkite, ar jis pagerino tikrą suprantamumą.

3. **Kur mūsų kodo bazėje sudėtingumas esminis problemai, o kur atsitiktinis ir ištaisomas?** Peržiūrėkite savo didžiausio sudėtingumo išimtis ir aiškiai suskirstykite jas į šias dvi kategorijas, nes tik antroji kategorija yra tikra, veiksminga kokybės problema.

4. **Ar naudojame sudėtingumo metrikas peržiūros pastangoms atrinkti, ar kaip kietus automatinius vartus be jokio žmogaus sprendimo?** Aptarkite, ar jūsų dabartinis vykdymo požiūris palieka vietos šios temos rekomenduojamam skirtumui tarp esminio ir atsitiktinio, ar traktuoja kiekvieną pažeidimą vienodai nepaisant konteksto.

5. **Ar sudėtingumo balas kada nors buvo naudojamas, net neformaliai, individualaus inžinieriaus darbo kokybei vertinti?** Tai rizikuoja tuo pačiu individualaus vertinimo spąstu, nuo kurio 3.4 tema įspėja dėl aktyvumo metrikų, čia pritaikytu kodo metrikoms, ir kviečia tą patį manipuliavimo atsaką.

6. **Kaip atrodo mūsų sudėtingumo tendencija per pastaruosius metus mūsų kritiškiausiems, dažniausiai keičiamiems failams?** Sujunkite tai su kaitos ir karštųjų taškų analize iš 4.3 temos, nes failas, kuris yra ir labai sudėtingas, ir dažnai keičiamas, nusipelno dėmesio gerokai anksčiau nei sudėtingas, bet retai liečiamas.

## Sektorių perspektyva

**Startuolis.** Sudėtingumo metrikos paprastai mažiau skubios tokiu mastu; kodo bazės dydis pakankamai mažas, kad neformalus susipažinimas dažnai pakeičia formalų matavimą. Įprotis, vertas ankstyvo priėmimo, yra tiesiog retkarčiais paleisti sudėtingumo skenavimą, kad pagautumėte konkretų failą, tyliai tampantį nevaldomu, kol komanda neišaugo per didelė, kad tai pastebėtų neformaliai.

**Maža įmonė.** Dauguma šiuolaikinių statinės analizės įrankių praneša sudėtingumo metrikas kaip platesnio, nemokamo ar pigaus lint nustatymo dalį; naudokite rezultatą kaip periodinį atrankos signalą, o ne investuokite į specialius įrankius. Pirmiausia sutelkite dėmesį į dažniausiai keičiamus failus.

**Didelė įmonė.** Sudėtingumo metrikos dideliu mastu vertingiausios derinamos su kaitos duomenimis (4.3 tema) prioritetizuojant refaktorinimo investicijas kodo bazėje, per didelėje, kad kuris nors asmuo galėtų ją apžvelgti rankiniu būdu. Kalibruokite slenksčius pagal paslaugą ar sritį, o ne taikykite vieną visos organizacijos skaičių, nes teisėtas sudėtingumas gerokai skiriasi tarp skirtingų sistemų rūšių.

**Valdžios sektorius.** Ilgaamžės valdžios sistemos dažnai kaupia sudėtingumą palaipsniui per metus ar dešimtmečius laipsniškų reikalavimų pakeitimų, o sudėtingumo auditas gali būti įtikinamas, konkretus įrankis modernizavimo ar refaktorinimo investicijai pagrįsti suinteresuotiesiems asmenims, kurie kitaip matytų sistemą tiesiog kaip „veikiančią“, todėl neverta investuoti.

## Pavyzdžiai

**Didelė įmonė.** Mokėjimų apdorojimo bendrovė pirmą kartą atliko visos kodo bazės sudėtingumo auditą ir rado vieną operacijų patikros funkciją su ciklomatinio sudėtingumo balu, daugiau nei dešimt kartų viršijančiu kodo bazės medianą. Tyrimas nustatė, kad sudėtingumas buvo beveik visiškai atsitiktinis: metų metus laipsniškai pridedamas specialių atvejų tvarkymas konkretiems mokėjimų teikėjams susikaupė į giliai įdėtas sąlygas, kurias buvo galima restruktūrizuoti į švaresnį strategijos šabloną, atskiriantį teikėjui specifinę logiką. Refaktorinimas, prioritetizuotas tiesiogiai todėl, kad sudėtingumo auditas jį nustatė kaip vienintelį vertingiausią tikslą kodo bazėje, sumažino funkcijos sudėtingumo balą daugiau nei 80 % ir, svarbiau, išmatuojamai sumažino defektų dažnį tame konkrečiame kodo kelyje per kitus du ketvirčius.

**Valdžios sektorius.** Mokesčių institucijos dešimtmečius senas išmokų skaičiavimo variklis gavo ypač aukštus sudėtingumo balus beveik kiekvienoje funkcijoje, paskatindamas pradinę prielaidą, kad visai sistemai reikia perrašymo nuo pagrindų. Atidesnė, funkcija po funkcijos peržiūra, skirianti esminį nuo atsitiktinio sudėtingumo, nustatė, kad didžioji dalis sudėtingumo tikrai atspindėjo pagrindines teisines taisykles, kurios iš tikrųjų turėjo tiek teisėtų šakų ir specialių atvejų, nustatytų įstatymu, o mažesnis poaibis kilo iš išvengiamo dubliavimosi tarp panašių skaičiavimo kelių. Komanda taikėsi tik į atsitiktinio sudėtingumo poaibį refaktorinimui, išvengdama brangaus, rizikingo pilno perrašymo, vis tiek reikšmingai pagerindama labiausiai problemiškas sistemos sritis.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už gerą sudėtingumo metrikų naudojimą yra tikslinė, didelės vertės refaktorinimo investicija: aukščiau pateiktas mokėjimų bendrovės pavyzdys rodo vieną, gerai nukreiptą pataisymą, nustatytą per sudėtingumo analizę, kuris išmatuojamai sumažino defektus būtent didžiausios rizikos kodo kelyje, už dalį kainos, kurios būtų reikėję platiems, netiksliniams refaktorinimo pasiūlymams.

Bendra nuosavybės kaina maža: dauguma šiuolaikinių kūrimo įrankių grandinių automatiškai apskaičiuoja sudėtingumo metrikas kaip statinės analizės dalį (4.4 tema), o tikroji investicija yra žmogaus sprendimo laikas rezultatams teisingai interpretuoti, skiriant esminį sudėtingumą nuo atsitiktinio ir pagaunant skaidymo manipuliavimą, o ne bet kokia reikšminga nauja įrankių kaina.

## Antišablonai ir spąstai

- **Sudėtingumo balo traktavimas kaip tiesioginio kokybės verdikto:** jis matuoja vieną konkrečią savybę, o ne bendrą kodo kokybę.
- **Funkcijos skaidymas balui apeiti be tikro supaprastinimo:** skaidymo manipuliavimo modelis, kurį ši tema įvardija konkrečiai.
- **Universalaus slenksčio taikymas nesukalibravus pagal savo kodo bazę:** sukuria arba per švelnų, arba per griežtą vykdymą, priklausomai nuo srities.
- **Sudėtingumo metrikų naudojimas individualiems inžinieriams vertinti:** kviečia manipuliavimą ir netinkamai taiko metriką, skirtą atrankai, o ne sprendimui.
- **Viso sudėtingumo traktavimas kaip vienodai taisomo:** esminis sudėtingumas iš tikrai sunkios problemos nėra defektas, kurį reikia pašalinti.
- **Tendencijos ir išimčių ignoravimas teikiant pirmenybę plokščiam, visos kodo bazės vidurkiui:** praleidžia veiksmingiausią signalą, kurį teikia ši metrikų šeima.

## Brandos modelis

- **1 lygis, Pradinis:** Sudėtingumas nematuojamas arba matuojamas netirtu, bendru universaliu slenksčiu, taikomu nekritiškai.
- **2 lygis, Plėtojimas:** Sudėtingumo metrikos renkamos, bet retai pagal jas veikiama, ir nėra skirtumo tarp esminio ir atsitiktinio sudėtingumo.
- **3 lygis, Standartizavimas:** Slenksčiai sukalibruoti pagal kodo bazės pačios pasiskirstymą, o sudėtingumo metrikos nuosekliai skatina peržiūros ir refaktorinimo atranką visoje organizacijoje.
- **4 lygis, Valdymas:** Sudėtingumo tendencija ir išimtys aktyviai stebimos ir derinamos su kaitos duomenimis (4.3 tema) prioritetizuojant refaktorinimo investicijas; skaidymo manipuliavimo aktyviai ieškoma.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius, išmatuojamus defektų dažnio pagerėjimus, atsektus tiesiogiai iki sudėtingumu pagrįstos refaktorinimo investicijos, o sudėtingumo duomenys yra įprasta, patikima inžinerijos investicijų sprendimų įvestis.

## Idėjos diskusijai

1. Kuri yra mūsų vienintelė sudėtingiausia funkcija ar failas ir ar jos sudėtingumas esminis, ar atsitiktinis?
2. Ar kada nors apėjome sudėtingumo balą skaidymu be tikro supaprastinimo?
3. Ar mūsų slenksčiai sukalibruoti pagal mūsų pačių kodo bazę, ar nekritiškai pasiskolinti?
4. Kur aukštas sudėtingumas dabar persidengia su didele kaita mūsų kodo bazėje?
5. Ar sudėtingumo duomenys kada nors informavo refaktorinimo investicijos sprendimą, ar jie guli nenaudojami?

## Pagrindinės išvados

- Sudėtingumo metrikos, tokios kaip **ciklomatinis sudėtingumas**, prognozuoja testavimo ir defektų sunkumą; jos tiesiogiai nematuoja bendros kodo kokybės.
- Prieš reaguodami į aukštą balą, atskirkite **esminį sudėtingumą** (iš tikrai sunkios problemos) nuo **atsitiktinio sudėtingumo** (išvengiamo geresniu dizainu).
- Stebėkite **skaidymo manipuliavimą**: kodo skaidymą balui sumažinti tikrai nieko nesupaprastinant.
- Naudokite sudėtingumo metrikas **atrankai**, nukreipiant žmogaus peržiūrą ir refaktorinimo pastangas, o ne kaip individualią rezultatų kortelę ar griežtus automatinius vartus.
- Kalibruokite slenksčius pagal **savo kodo bazės pasiskirstymą** ir sekite **tendenciją bei išimtis**, o ne tik plokščią vidurkį.

## Šaltiniai ir papildoma literatūra

- McCabe, Thomas J., „A Complexity Measure“, *IEEE Transactions on Software Engineering* (1976): originalus ciklomatinio sudėtingumo straipsnis.
- *Code Complete*, autorius Steve McConnell (praktinės rekomendacijos, kaip valdyti sudėtingumą kuriant programinę įrangą).
- *Working Effectively with Legacy Code*, autorius Michael Feathers (metodai saugiai mažinti sudėtingumą esamame, sunkiai keičiamame kode).
- Campbell, G. Ann, „Cognitive Complexity: A New Way of Measuring Understandability“ (SonarSource, 2018): pažintinio sudėtingumo metrika ir jos skirtumas nuo ciklomatinio sudėtingumo.
