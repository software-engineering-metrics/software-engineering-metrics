# 4.2 Testų padengimas ir testų veiksmingumas

## Apžvalga ir motyvacija

**[Testų padengimas](https://en.wikipedia.org/wiki/Code_coverage)** (angl. test coverage) matuoja kodo, vykdomo testų rinkinio, procentą: eilučių padengimą, šakų padengimą ar griežtesnį kelių padengimą. Tai viena plačiausiai sekamų metrikų visoje šioje knygoje, pigiai apskaičiuojama, lengvai vizualizuojama kaip vienas procentas ir todėl viena dažniausiai apeinamų, būtent taip, kaip 1.2 tema prognozuoja bet kuriai metrikai, tampančiai tikslu. Testų rinkinys gali pasiekti aukštą padengimą beveik nieko prasmingo netikrindamas, nes padengimas matuoja, ar kodas buvo vykdomas testų paleidimo metu, o ne ar testas iš tikrųjų patikrino, kad kodas elgėsi teisingai.

Ši spraga tarp padengimo ir tikro testų veiksmingumo nėra smulki išnaša; tai pagrindinis šios temos rūpestis. Testas, kuris iškviečia funkciją ir nieko nepatikrina apie jos rezultatą, padidina padengimą tiksliai taip pat, kaip testas, kuris kruopščiai patikrina funkcijos elgseną per kraštutinius atvejus. Pataisymas, kurį rekomenduoja ši tema, **mutacinis testavimas**, sąmoningai įveda mažus dirbtinius gedimus į kodą ir tikrina, ar testų rinkinys juos iš tikrųjų pagauna, yra tiesioginis atsakas į šią spragą, ir ši tema traktuoja jį kaip būtiną padengimo papildinį, o ne pasirenkamą priedą.

Didelėms komandoms padengimo tikslai dažnai priimami visoje organizacijoje kaip kokybės vartai, būtent tokia paskatinta, labai matoma metrika, kuri, 1.2 temos įspėjimu, labiausiai pažeidžiama manipuliavimo. Įmonių ir valdžios organizacijos, nustatančios visuotinį padengimo procento reikalavimą be suporuoto veiksmingumo patikrinimo, iš esmės skatina būtent slenksčio manipuliavimo modelį, kurį aprašo ši knyga: trivialius testus, rašomus vien skaičiui pasiekti, be atitinkamo tikro defektų prevencijos pagerėjimo.

## Pagrindiniai principai

- **Padengimas matuoja vykdymą, o ne tikrinimą.** Eilutė, kurią vykdo testas, nieko nesako apie tai, ar testas patikrino ką nors prasmingo apie ją.
- **Padengimo tikslas be veiksmingumo patikrinimo yra vadovėlinis Goodharto dėsnio scenarijus** (1.2 tema): skaičius gerėja, o tikra kokybė ne.
- **Mutacinis testavimas yra būtinas padengimo papildinys**, o ne pakaitalas; naudokite abu kartu.
- **Padengimas naudingesnis kaip apatinė riba, o ne tikslas maksimizuoti.** Žemas skaičius atskleidžia tikrai netestuotą kodą; 100 % vijimasis dažnai duoda mažėjančią ar neigiamą grąžą.
- **Kritinių kelių padengimas svarbesnis už vienodą, visuotinį padengimą.** Ne visas kodas kelia vienodą riziką, jei sugenda.

## Rekomendacijos

### Naudokite padengimą netestuotam kodui rasti, o ne kaip tikslą maksimizuoti

Traktuokite padengimo ataskaitą pirmiausia kaip žemėlapį to, kas visai neturi testo, o tai tikrai naudinga informacija, o ne kaip balą, kurį reikia stumti link 100 %. Kodas su nuliniu padengimu yra tikra spraga, kurią verta užpildyti; ribinė vertė stumiant padengimą nuo 85 % iki 95 % paprastai daug mažesnė ir dažnai nevertinga pastangų, kurių tam reikia, ypač jei tos pastangos duoda mažos vertės testus vien aukštesniam skaičiui pasiekti.

### Suporuokite kiekvieną padengimo tikslą su mutaciniu testavimu

**Mutacinio testavimo** įrankiai automatiškai įveda mažus gedimus į jūsų kodą, apverčia palyginimo operatorių, pakeičia ribos sąlygą, ir tada paleidžia jūsų testų rinkinį prieš kiekvieną mutuotą versiją. Testų rinkinys, kuris „nužudo“ (nepraeina prieš) daugumą mutantų, tikrai tikrina elgseną; testų rinkinys su dideliu eilučių padengimu, bet žemu mutantų nužudymo dažniu, vykdo kodą be prasmingo tikrinimo. Ši pora yra vienintelė veiksmingiausia apsauginė tvora nuo padengimo tikslo manipuliavimo, ir ši knyga rekomenduoja ją kaip standartinę praktiką, o ne pažangią ar pasirenkamą techniką.

### Pirmiausia prioritetizuokite padengimą ir mutacinį testavimą kritiniuose keliuose

Ne visas kodas kelia vienodą riziką. Mokėjimų apdorojimo kelias, autentifikavimo patikra ar duomenų migracijos scenarijus nusipelno daug griežtesnio testavimo nei retai naudojama administracinė ataskaita. Užuot siekę vienodo padengimo visoje kodo bazėje, nustatykite savo didžiausios rizikos, didžiausių pasekmių kodo kelius ir sutelkite ten ir padengimo, ir mutacinio testavimo pastangas pirmiausia, priimdami mažesnį padengimą tikrai mažos rizikos kodui kaip sąmoningą, informuotą kompromisą, o ne apsirikimą.

### Stebėkite konkrečius padengimo manipuliavimo modelius

Dažniausi būdai, kuriais padengimas apeinamas, kai tampa tikslu, apima: testus, kurie iškviečia funkciją, bet nepatikrina nieko prasmingo apie rezultatą (1.2 temos slenksčio manipuliavimas, pritaikytas šiai metrikai), nepraeinančių testų išjungimą ar ištrynimą, užuot taisius pagrindinę problemą, ir sunkiai testuojamo kodo visiškai išskyrimą iš padengimo skaičiavimo, užuot sprendus, kodėl jį sunku testuoti. Periodiškai tiesiogiai audituokite testų pavyzdį, skaitydami jų faktinius tikrinimus, o ne pasitikėkite vien padengimo procentu.

### Nustatykite padengimo apatinę, o ne viršutinę ribą savo CI konvejeryje

Sukonfigūruokite savo kūrimo konvejerį taip, kad jis nepavyktų, jei padengimas nukristų žemiau sutartos apatinės ribos naujam kodui, užkertant kelią regresijai, o ne reikalaujant, kad kiekvienas pakeitimas stumtų bendrą skaičių aukštyn. Šis skirtumas svarbus: apatinė riba saugo nuo nuslydimo nesukurdama to paties nuolatinio spaudimo aukštyn, kuris duoda mažos vertės testus, rašomus vien skaičiui dar šiek tiek pakelti.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Vien padengimo procentas | Pigus, paprastas, plačiai palaikomas įrankių | Lengvai apeinamas; matuoja vykdymą, o ne tikrinimą |
| Padengimas plius mutacinis testavimas | Patikrina, ar testai tikrai tikrina elgseną, atsparus manipuliavimui | Skaičiavimo požiūriu brangesnis; reikalauja investicijų į įrankius |
| Vienodas padengimo tikslas visoje kodo bazėje | Paprasta nustatyti ir vykdyti | Švaisto pastangas mažos rizikos kodui; nepakankamai investuoja santykinai su rizika kitur |
| Rizika pagrįstas, kritinių kelių pirmiausia padengimas | Sutelkia pastangas ten, kur svarbiausia | Reikia sprendimo teisingai nustatyti tikrai kritinius kelius |

Pagrindinė įtampa yra **paprastumas prieš sąžiningumą**. Vieną padengimo procentą lengva pranešti ir lengva nustatyti kaip tikslą, bet būtent tas paprastumas daro jį taip lengvai apeinamą, kai tampa paskatintu skaičiumi. Išspręskite įtampą priimdami mutacinio testavimo ir rizika pagrįsto prioritetizavimo papildomą sudėtingumą kaip sąžiningo signalo kainą ir aiškiai pranešdami savo komandai, kodėl mažesnis bendras padengimo skaičius, teisingai sutelktas kritiniuose keliuose ir paremtas stipriu mutantų nužudymo dažniu, yra vertingesnis nei didesnis, vienodžiau paskirstytas, bet mažiau veiksmingai patikrintas.

## Klausimai aptarti su komanda

1. **Koks yra mūsų mutantų nužudymo dažnis didžiausios rizikos kodo keliuose ir kaip jis lyginasi su mūsų padengimo procentu tame pačiame kode?** Didelė spraga tarp aukšto padengimo skaičiaus ir žemo mutantų nužudymo dažnio yra aiškiausias įmanomas ženklas, kad vien padengimas nesako to, ką manote jį sakant.

2. **Ar kada nors parašėme testą pirmiausia padengimo skaičiui padidinti, mažai galvodami, ką jis turėtų tikrinti?** Būkite sąžiningi; tai nutinka dažniau, nei komandos mėgsta pripažinti, ypač esant terminų spaudimui, kai padengimo vartai blokuoja sujungimą.

3. **Ar mūsų padengimo pastangos sutelktos didžiausios rizikos kodo keliuose, ar paskirstytos vienodai nepaisant pasekmių, jei tas kodas sugestų?** Palyginkite savo dabartinį padengimo pasiskirstymą su sąžiningu savo kodo bazės rizikos vertinimu ir ieškokite neatitikimo.

4. **Ar kada nors išjungėme ar ištrynėme nepraeinantį testą, užuot ištaisę pagrindinę problemą, kurią jis atskleidė?** Tai viena žalingiausių padengimo manipuliavimo formų, nes ji aktyviai pašalina tikrą apsaugą, o pranešamas padengimo skaičius gali vos pasikeisti.

5. **Ar mūsų CI konvejeris vykdo padengimo apatinę ribą naujam kodui, ar stumia vis aukštesnę viršutinę ribą nepaisant mažėjančios grąžos?** Aptarkite, ar jūsų dabartinis vartų dizainas sukuria tinkamą paskatą, apsaugą nuo regresijos, ar netinkamą, nuolatinį spaudimą aukštyn, apdovanojantį mažos vertės testų pūtimą.

6. **Koks kodas mūsų kodo bazėje išskirtas iš padengimo skaičiavimo ir ar tas išskyrimas pagrįstas, ar jis slepia tikrą testavimo spragą?** Peržiūrėkite savo faktinę išskyrimų konfigūraciją; įprasta, kad šis sąrašas tyliai auga laikui bėgant, niekam neperžiūrint, ar kiekvienas išskyrimas vis dar pagrįstas.

## Sektorių perspektyva

**Startuolis.** Formalūs padengimo tikslai dažnai nereikalingi tokiame ankstyvame etape; sutelkite testų rašymo pastangas tiesiogiai į savo rizikingiausius, verslui kritiškiausius kodo kelius (paprastai mokėjimų ar pagrindinio darbo srauto logiką), o ne siekite visuotinio procento kodo bazėje, kuri vis dar sparčiai keičiasi ir kuri gali būti iš esmės perrašyta greitai bet kuriuo atveju.

**Maža įmonė.** Dauguma CI platformų praneša padengimą automatiškai su minimaliomis nustatymo sąnaudomis; naudokite jį pirmiausia visiškai netestuotam kritiniam kodui pastebėti, o ne vytis konkretaus tikslinio procento, ir svarstykite mutacinį testavimą tik kai turite inžinerinių pajėgumų veikti pagal tai, ką jis atskleidžia.

**Didelė įmonė.** Visuotiniai, visos organizacijos padengimo tikslai yra dažna ir reikšminga klaida tokiu mastu, nes jie skatina būtent šioje temoje aprašytą manipuliavimą dešimtyse komandų vienu metu. Nustatykite rizika pagrįstus padengimo lūkesčius, kurie skiriasi pagal paslaugos kritiškumą, ir investuokite į mutacinio testavimo infrastruktūrą būtent savo didžiausios rizikos sistemoms.

**Valdžios sektorius.** Padengimo reikalavimai kartais pasirodo viešųjų pirkimų ar atitikties dokumentacijoje kaip bukas, lengvai nurodomas kokybės užtikrinimo tarpininkas. Kur įmanoma, suporuokite bet kokį sutartinai reikalaujamą padengimo procentą su mutacinio testavimo ar defektais pagrįstu veiksmingumo reikalavimu, kad sutartinė paskata netyčia neapdovanotų būtent mažos vertės testų pūtimo, nuo kurio įspėja ši tema.

## Pavyzdžiai

**Didelė įmonė.** Elektroninės prekybos platformos vadovybė buvo nustačiusi visos bendrovės 95 % padengimo reikalavimą visam naujam kodui, vykdomą kaip griežti CI vartai. Auditas po dvejų metų, paskatintas gamybos defektų bangos tariamai gerai ištestuotame kode, nustatė mutantų nužudymo dažnį žemiau 40 % didelėje kodo bazės dalyje: komandos rašė testus, vykdančius kodo kelius be prasmingo jų elgsenos tikrinimo, vien tam, kad patenkintų vartus esant terminų spaudimui. Bendrovė pakeitė visuotinį padengimo reikalavimą pakopine, rizika pagrįsta politika: griežtas padengimas plius privalomas mutacinis testavimas virš 80 % nužudymo dažnio slenksčio mokėjimų ir autentifikavimo kodui ir daug lengvesnė padengimo apatinė riba mažos rizikos vidiniams įrankiams, o tai sumažino švaistomas testavimo pastangas ir išmatuojamai pagerino defektų dažnį tikrai kritiniuose keliuose.

**Valdžios sektorius.** Visuomenės sveikatos agentūros išmokų tinkamumo sistemai sutartyje su kūrimo tiekėju buvo reikalaujama išlaikyti 90 % testų padengimą. Po incidento peržiūra, po reikšmingo tinkamumo skaičiavimo defekto, kuris buvo išleistas, nors padengimo reikalavimas buvo įvykdytas, nustatė, kad už tai atsakinga funkcija savo padengimą pasiekė visiškai per testus, kurie iškvietė funkciją su galiojančiais įvesties duomenimis, bet niekada netestavo ribinių sąlygų ar negaliojančių įvesčių, būtent ten, kur įvyko defektas. Agentūros peržiūrėta tiekėjo sutartis dabar reikalauja dokumentuoto mutacinio testavimo balo kartu su padengimu bet kuriam tinkamumo skaičiavimo kodui, uždarydama konkrečią spragą, kuri leido atitinkančiam, bet neveiksmingam testavimui patenkinti sutartį.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už padengimo suporavimą su mutaciniu testavimu yra spragos tarp akivaizdžios ir faktinės testų kokybės pagavimas, kol ji dar nekainavo gamybos defekto. Aukščiau pateiktas elektroninės prekybos pavyzdys rodo modelį aiškiai: vien padengimo reikalavimas buvo sukūręs klaidingą saugumo jausmą, kurį defektų banga galiausiai atskleidė gerokai didesne kaina nei mutacinio testavimo investicija, kuri būtų anksčiau pagavusi spragą.

Bendra nuosavybės kaina apima mutacinio testavimo skaičiavimo kainą, kurią brangiau vykdyti nei paprastą padengimo instrumentavimą ir todėl paprastai rezervuojama kritinių kelių kodui, o ne visai kodo bazei, plius inžinerinį laiką rezultatams interpretuoti ir pagal juos veikti. Ta kaina pateisinama būtent didžiausios rizikos kodui, kur neaptiktos testų veiksmingumo spragos kaina didžiausia.

## Antišablonai ir spąstai

- **Padengimo procento traktavimas kaip tiesioginio kokybės verdikto:** jis matuoja vykdymą, o ne tikrinimą.
- **Testų rašymas pirmiausia padengimo vartams patenkinti:** sukuria būtent mažos vertės, slenksčio manipuliavimo modelį, nuo kurio įspėja 1.2 tema.
- **Nepraeinančių testų išjungimas ar ištrynimas užuot taisius pagrindinę problemą:** pašalina tikrą apsaugą vos paveikdamas pranešamą skaičių.
- **Vienodo padengimo tikslo taikymas nepaisant kodo rizikos:** švaisto pastangas mažos rizikos kodui ir nepakankamai investuoja į tikrai kritinius kelius.
- **Išskyrimų sąrašo tylus auginimas laikui bėgant:** slepia tikras testavimo spragas už techniškai tikslios, bet klaidinančios padengimo figūros.
- **Viršutinės, o ne apatinės padengimo ribos vijimasis:** sukuria nuolatinį spaudimą aukštyn, apdovanojantį testų pūtimą, o ne tikrą tikrinimą.

## Brandos modelis

- **1 lygis, Pradinis:** Padengimas nematuojamas arba matuojamas nenuosekliai, be apatinės ribos, tikslo ar veiksmingumo patikrinimo.
- **2 lygis, Plėtojimas:** Padengimo tikslas egzistuoja ir sekamas, bet joks mutacinis testavimas ar rizika pagrįstas prioritetizavimas neinformuoja, kaip skiriamos pastangos.
- **3 lygis, Standartizavimas:** Padengimo apatinės ribos nuosekliai vykdomos CI, o rizika pagrįstas prioritetizavimas nukreipia, kur sutelkiamos padengimo pastangos.
- **4 lygis, Valdymas:** Mutacinis testavimas vykdomas kritinių kelių kode, su sekamu nužudymo dažnio slenksčiu, kurį reikia pasiekti kartu su padengimu, o išskyrimų sąrašai periodiškai audituojami.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius defektų sumažėjimus, atsektus iki mutaciniu testavimu informuoto prioritetizavimo, o padengimo ir veiksmingumo duomenys kartu tiesiogiai informuoja testavimo investicijų sprendimus.

## Idėjos diskusijai

1. Koks yra mūsų mutantų nužudymo dažnis vienam kritiškiausiam kodo keliui ir ar apskritai jį žinome?
2. Ar kada nors parašėme mažos vertės testą vien padengimo vartams patenkinti?
3. Ar mūsų dabartinės padengimo pastangos sutelktos ten, kur rizika didžiausia, ar paskirstytos vienodai?
4. Koks kodas šiuo metu išskirtas iš padengimo skaičiavimo ir ar tas išskyrimas vis dar pagrįstas?
5. Ar mutacinio testavimo investicija mūsų didžiausios rizikos sistemoje būtų verta savo skaičiavimo kainos?

## Pagrindinės išvados

- Testų padengimas matuoja **vykdymą, o ne tikrinimą**; padengta eilutė nieko nesako apie tai, ar ji buvo prasmingai patikrinta.
- Suporuokite padengimą su **mutaciniu testavimu**, kad patikrintumėte, jog testai iš tikrųjų pagauna tikrus gedimus, o ne tik vykdo kodą.
- Sutelkite testavimo pastangas **kritiniuose, didelės rizikos keliuose**, užuot siekę vienodo padengimo visoje kodo bazėje.
- Naudokite padengimą kaip **apatinę ribą regresijai apsaugoti**, o ne viršutinę ribą, kurią reikia nuolat maksimizuoti.
- Stebėkite konkrečius padengimo manipuliavimo modelius: **mažos vertės testus, išjungtus nepraeinančius testus ir tyliai augančius išskyrimų sąrašus**.

## Šaltiniai ir papildoma literatūra

- *Working Effectively with Legacy Code*, autorius Michael Feathers (testų padengimo strategija esamoms, sunkiai testuojamoms kodo bazėms).
- Jia, Yue, and Mark Harman, „An Analysis and Survey of the Development of Mutation Testing“, *IEEE Transactions on Software Engineering* (2011): išsami mutacinio testavimo metodų ir jų veiksmingumo apžvalga.
- *xUnit Test Patterns*, autorius Gerard Meszaros (testų dizaino šablonai, svarbūs rašant tikrai veiksmingus, o ne vien padengimą tenkinančius testus).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (ryšys tarp testavimo praktikų ir pristatymo veiklos).
