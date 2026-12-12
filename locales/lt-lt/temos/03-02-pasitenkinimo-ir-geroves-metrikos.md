# 3.2 Pasitenkinimo ir gerovės metrikos

## Apžvalga ir motyvacija

**Pasitenkinimas ir gerovė**, SPACE raidė S (3.1 tema), yra dimensija, kurios jokia sistemos telemetrija tiesiogiai nemato. Ar inžinierius mano savo darbą prasmingą, ar jaučiasi komandos palaikomas, ar eina link perdegimo, nė vienas iš šių dalykų nepalieka pėdsako versijų kontrolės žurnale ar CI konvejeryje. To reikia paklausti. Ši tema yra apie tai, kaip paklausti gerai: kaip suprojektuoti matavimą, duodantį patikimą signalą apie tikrai subjektyvią, tikrai svarbią būseną, o ne skaičių, kuris atrodo tikslus, nors matuoja beveik nieko realaus.

Ši dimensija svarbi, nes ji yra pirmaujantis rodiklis kaštų, kurie pasirodo kitur, daug vėliau ir daug brangiau. Mažėjantis pasitenkinimas prognozuoja kaitą anksčiau nei išėjimo pokalbis. Didėjanti perdegimo rizika prognozuoja kokybės žlugimą anksčiau nei defektų dažnis jį parodo. Organizacija, stebinti tik pristatymo ir aktyvumo metrikas, sužino apie gerovės problemą tik tada, kai ji jau tapo išėjimu, incidentu ar tyliu, ilgalaikiu išvesties kritimu, kurį diagnozuoti užtrunka mėnesius. Tiesioginis pasitenkinimo ir gerovės matavimas yra tai, kas organizacijai suteikia pirmenybės laiką veikti, kol to neįvyko.

Didelėms komandoms ši dimensija taip pat yra ta vieta, kur 1.1 temos skirtumas tarp diagnostinio ir vertinamojo naudojimo svarbiausias. Pasitenkinimo duomenys, naudojami komandos sąlygoms suprasti ir gerinti, yra vertingi ir mažos rizikos. Tie patys duomenys, naudojami komandoms ar, dar blogiau, individams tarpusavyje reitinguoti, beveik iš karto sugadina apklausos instrumentą, nes žmonės nustoja atsakinėti sąžiningai, vos įtarę, kad atsakymas bus panaudotas prieš juos ar jų komandą. Įmonių ir valdžios organizacijos su savo formaliais veiklos peržiūros ciklais ypač linkusios į šį nuokrypį ir turi nuo jo aiškiai saugotis.

## Pagrindiniai principai

- **Pasitenkinimo ir gerovės negalima stebėti iš sistemos telemetrijos.** Šios dimensijos reikia klausti, sąmoningai ir gerai.
- **Anonimiškumas nėra pasirenkamas.** Bet koks suvokiamas ryšys tarp sąžiningo atsakymo ir asmeninių pasekmių sunaikina signalą.
- **Ši dimensija yra pirmaujantis, o ne vėluojantis rodiklis.** Ji prognozuoja kaitą ir kokybės problemas anksčiau, nei jos pasirodo kitur.
- **Perdegimas yra konkretus, atpažįstamas modelis, o ne tik bendras nelaimingumas.** Matuokite jį aiškiai, o ne remkitės vien neaiškiu pasitenkinimo balu.
- **Tendencija svarbesnė už bet kurį vieną rodmenį.** Vienas pasitenkinimo balas yra momentinė nuotrauka; tendencija per iš eilės einančias apklausas yra tikrasis signalas.

## Rekomendacijos

### Naudokite patvirtintus apklausų instrumentus, o ne išradinėkite savo

Gerovė ir perdegimas turi nusistovėjusius, patvirtintus matavimo instrumentus, visų pirma [Maslach perdegimo inventorių](https://en.wikipedia.org/wiki/Maslach_Burnout_Inventory), kuris matuoja perdegimą per tris pripažintas dimensijas: emocinį išsekimą, depersonalizaciją ar ciniškumą ir sumažėjusį asmeninių pasiekimų pojūtį. Skolinimasis iš nusistovėjusio, patvirtinto instrumento, net trumpos pritaikytos versijos, duoda patikimesnius duomenis nei ad hoc klausimų rinkinys, sugalvotas viduje, nes patvirtinti instrumentai jau patikrinti, ar jie iš tikrųjų matuoja tai, ką teigia.

### Užtikrinkite tikrą anonimiškumą ir būkite skaidrūs, kaip jį užtikrinote

Aiškiai pasakykite, ir tai turėkite omenyje, kad individualių atsakymų negalima atsekti iki asmens, ypač mažose komandose, kur atsakymų modeliai kitaip galėtų būti išvedami. Naudokite trečiosios šalies apklausų įrankį, kurio pati organizacija negali deanonimizuoti, skelbkite tik suvestinius rezultatus virš minimalaus grupės dydžio (paprastai penki ar daugiau respondentų), kad būtų išvengta išvedimo mažose komandose, ir aiškiai pranešite šią politiką, prieš prašydami ką nors dalyvauti. Vienas atvejis, kai anonimiškumas sulaužomas, net netyčia, sunaikina pasitikėjimą kiekviena būsima apklausa.

### Sekite tendenciją laikui bėgant, o ne vieną rodmenį izoliuotai

Vienas pasitenkinimo balas pats savaime turi ribotą diagnostinę vertę; mažėjanti tendencija per tris iš eilės einančius apklausų ciklus yra daug stipresnis ir veiksmingesnis signalas. Vykdykite apklausą nuosekliu, vidutiniu dažnumu, ketvirtinis yra įprastas, ir visada pateikite rezultatus kartu su istorine tendencijos linija, o ne kaip atskirą skaičių, kad ir skaitytojai, ir respondentai galėtų kalibruotis pagal tikrą pokytį, o ne vienkartinį triukšmą.

### Atskirkite bendrą pasitenkinimą nuo konkrečios perdegimo rizikos

Bendras pasitenkinimo klausimas („kiek jūs patenkinti savo darbu?“) ir perdegimui skirtas klausimas („ar jaučiatės emociškai išsekę nuo savo darbo?“) matuoja susijusius, bet skirtingus dalykus, o komanda gali sulaukti pagrįsto balo pirmuoju, rodydama tikrus įspėjamuosius ženklus antruoju. Įtraukite abu į savo apklausos dizainą ir traktuokite perdegimo įspėjamąjį ženklą kaip reikalaujantį greitesnio, tiesioginio tolesnio atsako nei bendras pasitenkinimo kritimas.

### Suporuokite apklausų duomenis su objektyviais patvirtinančiais signalais, atsargiai

Kur įmanoma, patvirtinkite pasitenkinimo tendencijas objektyviais signalais, tikėtinai susijusiais su gerove: savanoriškos kaitos dažniu, ilgalaikiais darbo po darbo valandų modeliais ar augančiu nepanaudotų atostogų dažniu. Naudokite juos kaip patvirtinimą, niekada kaip tiesioginio klausimo pakaitalą, ir saugokitės, kad šis patvirtinimas netaptų stebėjimo mechanizmu, kuris pats žaloja pasitikėjimą ir, ironiška, pasitenkinimą.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Ad hoc vidiniai apklausos klausimai | Greita sukurti, pritaikyta kontekstui | Nepatvirtinta; neaišku, ar iš tikrųjų matuoja tai, ką teigia |
| Patvirtintas instrumentas (pvz., Maslach perdegimo inventorius, pritaikytas) | Patikrintas, palyginamas, patikimesnis signalas | Reikalauja daugiau paruošimo ir gali reikėti pritaikyti inžinerijos kontekstui |
| Dažnos trumpos pulso apklausos | Mažas respondentų nuovargis, beveik realaus laiko signalas | Mažiau gylio vienoje apklausoje; triukšmo rizika, jei per daug interpretuojama |
| Retos, gilios apklausos | Turtingas, detalus signalas | Lėčiau pagauna greitai besivystančią problemą, tokią kaip ūmus perdegimas |

Pagrindinė įtampa yra **gylis prieš dažnumą**. Gili, patvirtinta apklausa, vykdoma kas ketvirtį, duoda patikimą, išsamų paveikslą, bet gali praleisti greitai besivystančią problemą tarp ciklų; dažnos trumpos pulso apklausos greičiau pagauna problemas, bet rizikuoja paviršutiniškesniais, triukšmingesniais duomenimis ir respondentų nuovargiu, jei piktnaudžiaujama. Išspręskite įtampą vykdydami gilesnę, patvirtintą apklausą ketvirtiniu dažnumu kaip pagrindinį instrumentą, papildytą labai trumpu, neprivalomu pulso patikrinimu (vienu ar dviem klausimais) dažniau ankstyvam perspėjimui, kiekvieną kartą neprašant to paties įsitraukimo gylio.

## Klausimai aptarti su komanda

1. **Ar naudojame patvirtintą apklausos instrumentą, ar klausimus, kuriuos patys sugalvojome, be įrodymų, kad jie iš tikrųjų matuoja pasitenkinimą ar perdegimą?** Jei jūsų dabartinė apklausa sukurta ad hoc, apsvarstykite, ar pritaikymas iš nusistovėjusio instrumento, tokio kaip Maslach perdegimo inventorius, duotų patikimesnius duomenis.

2. **Ar galime sąžiningai garantuoti anonimiškumą, įskaitant mažose komandose, kur atsakymų modeliai kitaip galėtų būti išvedami?** Peržiūrėkite savo faktinius apklausų įrankius ir agregavimo praktiką ir patikrinkite, ar ryžtingas vadovas praktikoje galėtų išvesti individo atsakymus, net jei politika sako, kad neturėtų.

3. **Ar kada nors matėme, kaip pasitenkinimo duomenys numatė kaitos šuolį ar kokybės problemą, kuri vėliau pasirodė kitose metrikose?** Pažvelkite į savo apklausų istoriją palyginę su kaitos ir incidentų duomenimis ir pažiūrėkite, ar retrospektyviai matomas pirmaujančio rodiklio modelis. Jei niekada netikrinote, tai pats savaime vertas aptarimo.

4. **Ar savo apklausoje atskiriame bendrą pasitenkinimą nuo konkrečios perdegimo rizikos, ar remiamės vienu sulietu klausimu?** Komanda gali atrodyti gerai pagal bendrą pasitenkinimą, o po paviršiumi rodyti tikrus perdegimo įspėjamuosius ženklus; patikrinkite, ar jūsų dabartinis instrumentas iš tikrųjų galėtų pagauti tą skirtumą.

5. **Ar pasitenkinimo duomenys kada nors buvo naudojami, net neformaliai, komandoms tarpusavyje lyginti ar reitinguoti?** Šis nuokrypis link vertinamojo naudojimo beveik iš karto sugadina apklausos instrumentą, nes respondentai keičia atsakymus, vos įtarę konkurencines pasekmes.

6. **Koks yra mūsų faktinis atsakymų dažnis ir ką mums sakytų pats mažėjantis atsakymų dažnis?** Krintantis atsakymų dažnis per iš eilės einančias apklausas yra pats savaime signalas, dažnai apie nykstantį pasitikėjimą procesu ar apklausų nuovargį, ir nusipelno atskiro tyrimo, o ne atmetimo kaip duomenų rinkimo nepatogumo.

## Sektorių perspektyva

**Startuolis.** Su saujele žmonių formalios anonimiškos apklausos gali atrodyti nereikalingos, o tiesioginis pokalbis dažnai išryškina pasitenkinimo problemas greičiau nei ketvirtinis instrumentas. Rizika yra steigėjas, supainiojantis skundų nebuvimą su problemos nebuvimu; įveskite net lengvą, anoniminį patikrinimą, kai komanda išauga už dydžio, kuriame visi kalba kasdien.

**Maža įmonė.** Paprastas, nemokamas ar pigus anoniminės apklausos įrankis, vykdomas kas ketvirtį su trumpu, pritaikytu patvirtintų klausimų rinkiniu, yra pasiekiamas be specialios žmonių analitikos funkcijos. Atsispirkite pagundai praleisti anonimiškumo garantijas, nes komanda atrodo glaudi; ta glaudumas yra būtent tai, kas apsunkina sąžiningo neigiamo grįžtamojo ryšio teikimą tiesiogiai.

**Didelė įmonė.** Apklausų infrastruktūrai tokiu mastu reikia tikros investicijos: tinkamo trečiosios šalies įrankio, minimalaus grupės dydžio agregavimo politikos ir aiškios, nuosekliai pranešamos nevertinamojo naudojimo politikos. Atsipirkimas taip pat proporcingai didesnis, nes perdegimo tendencijos pagavimas daug darbuotojų turinčioje organizacijoje prieš jai sukeliant kaitą saugo daug didesnį institucinių žinių kiekį.

**Valdžios sektorius.** Išlaikymo spaudimas dėl viešojo sektoriaus atlyginimų apribojimų daro šią dimensiją strategiškai svarbią, o ne pasirenkamą. Gerovės duomenys gali tiesiogiai pagrįsti biudžeto prašymus nepiniginėms išlaikymo investicijoms (įrankiams, apsaugotam laikui, darbo krūvio valdymui), kurių vien atlyginimų apribojimai negali išspręsti, jei pats duomenų rinkimas yra pakankamai patikimas, kad juo būtų galima remtis su pasitikėjimu.

## Pavyzdžiai

**Didelė įmonė.** Debesų infrastruktūros bendrovės platformos komanda daugiau nei metus gerai vertino bendrą pasitenkinimą, o perdegimui skirtas klausimas, pritaikytas iš Maslach perdegimo inventoriaus emocinio išsekimo poskalės, rodė pastovų kritimą per keturis iš eilės einančius ketvirčius. Vadovybė, iš pradžių linkusi atmesti susirūpinimą, nes bendras pasitenkinimo skaičius atrodė gerai, ištyrė toliau po antro iš eilės ketvirčio kritimo ir nustatė, kad komanda beveik metus sugerdavo netvarią budėjimo apkrovą (6.3 tema) po darbuotojų skaičiaus įšaldymo. Tinkamo budėjimo personalo atkūrimas pakeitė perdegimo tendenciją per du ketvirčius, gerokai prieš jai virstant kaitos šuoliu, kurį bendrovės duomenys rodė esant tipine šio modelio tolesne pasekme.

**Valdžios sektorius.** Valstijos vyriausybės IT agentūra, susidurianti su lėtiniu sunkumu konkuruoti atlyginimais su privačiojo sektoriaus darbdaviais, panaudojo gerovės apklausų duomenis būtent biudžeto atvejui sukurti apsaugoto susitelkimo laiko politikai, o ne atlyginimų padidinimui, kurio negalėjo užsitikrinti. Apklausa parodė, kad pertraukimų dažnis ir susitikimų apkrova, o ne atlygis, buvo stipriausi ketinimo išeiti prognozuotojai tarp respondentų, nurodžiusių aktyviai ieškantys darbo. Gauta politika, blokuojanti du nepertraukiamus popietės blokus per savaitę susitelkusiam inžineriniam darbui, koreliavo su išmatuojamu ir pasitenkinimo balų, ir savanoriško išlaikymo pagerėjimu kitais metais, už dalį kainos, kurios būtų reikėję konkurencingam atlyginimų padidinimui.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už tiesioginį pasitenkinimo ir gerovės matavimą yra ankstyvas įspėjimas: organizacija, pagaunanti perdegimo tendenciją visus metus prieš jai virstant kaita, gali įsikišti už dalį pakaitalo įdarbinimo ir įvedimo kainos, kuri paprastai užtrunka mėnesius, kol pasiekia pilną produktyvumą net ir pasamdžius. Patyrusio inžinieriaus savanoriška kaita organizacijai kainuoja gerokai daugiau nei apklausų infrastruktūra, kuri galėjo pateikti įspėjimą.

Bendra nuosavybės kaina apima apklausų įrankius, discipliną garantuoti ir išlaikyti tikrą anonimiškumą ir organizacinį įsipareigojimą veikti pagal tai, ką duomenys rodo, o ne rinkti juos ir ignoruoti nepatogius rezultatus. Ta paskutinė kaina, noras veikti, dažnai yra tikrasis butelio kaklelis, o ne pats matavimas; apklausa, atskleidžianti problemą, kurios niekas nesprendžia, žlugdo pasitikėjimą instrumentu taip pat tikrai, kaip sulaužyta anonimiškumo garantija.

## Antišablonai ir spąstai

- **Ad hoc, nepatvirtinti apklausos klausimai:** duoda neaiškaus patikimumo duomenis.
- **Silpnos ar sulaužytos anonimiškumo garantijos:** sunaikina sąžiningus atsakymus ir pasitikėjimą instrumentu, dažnai visam laikui.
- **Reagavimas į vieną rodmenį vietoj tendencijos sekimo:** pernelyg reaguoja į triukšmą arba praleidžia tikrą lėtą kritimą.
- **Bendro pasitenkinimo maišymas su perdegimui skirtais klausimais:** gali paslėpti tikrą įspėjamąjį ženklą vidurkyje, kuris atrodo gerai.
- **Pasitenkinimo duomenų naudojimas komandoms reitinguoti ar lyginti:** vertinamasis nuokrypis, gadinantis sąžiningus atsakymus.
- **Duomenų rinkimas, bet niekada nesiimant veiksmų dėl nepatogaus rezultato:** žlugdo pasitikėjimą apklausa taip pat kruopščiai kaip sulaužytas anonimiškumo pažadas.

## Brandos modelis

- **1 lygis, Pradinis:** Pasitenkinimas ir gerovė nematuojami visai arba tik per neformalų, nestruktūruotą pokalbį.
- **2 lygis, Plėtojimas:** Egzistuoja ad hoc apklausa, bet jai trūksta patvirtinimo, nuoseklaus dažnumo ar stiprios anonimiškumo garantijos.
- **3 lygis, Standartizavimas:** Patvirtintas ar pritaikytas apklausos instrumentas vykdomas nuosekliu dažnumu su stipria, pranešta anonimiškumo garantija visoje organizacijoje.
- **4 lygis, Valdymas:** Tendencijos aktyviai sekamos per iš eilės einančius ciklus, perdegimui skirti signalai atskiriami nuo bendro pasitenkinimo, o organizacija turi dokumentuotą procesą veikti pagal įspėjamuosius ženklus.
- **5 lygis, Orkestravimas:** Gerovės duomenys tiesiogiai informuoja darbo jėgos planavimą ir išlaikymo investicijas, atsargiai patvirtinti objektyviais signalais, o organizacija gali nurodyti konkrečias intervencijas, pakeitusias išmatuotą kritimą, kol jis netapo kaita ar kokybės problema.

## Idėjos diskusijai

1. Ar mūsų dabartinis apklausos instrumentas atlaikytų patikrinimą kaip tikrai anoniminis?
2. Ar pasitenkinimo ar perdegimo tendencija kada nors prognozavo problemą, kuri vėliau pasirodė kitur?
3. Koks yra mūsų procesas veikti pagal apklausos rezultatą, kurio nenorime girdėti?
4. Ar šiuo metu savo matavime atskiriame perdegimo riziką nuo bendro pasitenkinimo?
5. Kokią nepinigine investiciją mūsų gerovės duomenys dabar geriausiai pagrįstų?

## Pagrindinės išvados

- Pasitenkinimo ir gerovės reikia **klausti tiesiogiai**; jokia sistemos telemetrija šios dimensijos nemato.
- Naudokite **patvirtintą instrumentą**, kur įmanoma, ir garantuokite tikrą, gerai pranešamą **anonimiškumą**.
- Ši dimensija yra **pirmaujantis rodiklis** kaitai ir kokybės problemoms, kurios kitaip pasirodytų daug vėliau ir brangiau.
- Atskirkite **bendrą pasitenkinimą nuo konkrečios perdegimo rizikos** ir sekite **tendenciją laikui bėgant**, o ne vieną rodmenį.
- Niekada nenaudokite šių duomenų **komandoms reitinguoti ar lyginti**; tas nuokrypis beveik iš karto sugadina sąžiningus atsakymus.

## Šaltiniai ir papildoma literatūra

- Maslach, Christina, and Susan E. Jackson, *Maslach Burnout Inventory* (patvirtintas, plačiai naudojamas instrumentas perdegimui matuoti per tris dimensijas).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, „The SPACE of Developer Productivity“, *ACM Queue* (2021).
- *Drive: The Surprising Truth About What Motivates Us*, autorius Daniel H. Pink (motyvacijos ir pasitenkinimo tyrimai, svarbūs apklausų dizainui).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, autoriai Christina Maslach ir Michael P. Leiter (organizacinės perdegimo priežastys ir intervencijos).
