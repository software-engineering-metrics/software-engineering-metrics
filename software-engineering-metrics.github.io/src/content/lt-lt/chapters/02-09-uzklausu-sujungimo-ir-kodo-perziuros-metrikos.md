# 2.9 Užklausų sujungimo ir kodo peržiūros metrikos

## Apžvalga ir motyvacija

[Kodo peržiūra](https://en.wikipedia.org/wiki/Code_review) paprastai yra didžiausias vienas laukimo laiko prisidėjimas 2.6 temos ciklo laiko skaidyme, ir tai taip pat etapas, kurį komanda tiesiogiausiai gali pati pagerinti, skirtingai nuo bendros platformos kliūties ar išorinės priklausomybės. Ši tema aprėpia konkrečias metrikas, gyvenančias peržiūros etape: laiką iki pirmosios peržiūros, užklausos (angl. pull request) dydį, peržiūros iteracijų skaičių ir peržiūrėtojų apkrovos pasiskirstymą, ir kaip jas naudoti peržiūros greičiui gerinti, nepaaukojant tikrosios kokybės naudos, kurią peržiūra turi teikti.

Rizika, į kurią ši tema labiausiai atkreipia dėmesį, yra ta, kurios ši knyga dar neaprėpė tiesiogiai: peržiūros greičio optimizavimas gali tyliai pakenkti peržiūros kokybei, jei vykdomas neatsargiai. Komanda, perpus sutrumpinusi laiką iki pirmosios peržiūros tvirtindama viską gumine antspaudu, pagerino metriką sunaikindama tikrąją praktikos vertę. Kiekviena šios temos rekomendacija parašyta turint omenyje tą kompromisą, nes užklausų metrikos yra tarp lengviausiai apeinamų šioje knygoje taip, kad atrodytų gerai skydelyje, tuo pat metu išmatuojamai blogindamos pagrindinę kodo bazę.

Didelėms komandoms peržiūros metrikos atskleidžia apkrovos balansavimo problemas, kurios kitaip nematomos: nedidelis vyresniųjų inžinierių skaičius sugeria neproporcingą peržiūros apkrovos dalį, konkreti komanda ar kodo bazės sritis, kur peržiūros nuosekliai stringa, arba per didelių užklausų modelis, dėl kurio kruopšti peržiūra praktiškai neįmanoma, nepaisant peržiūrėtojo uolumo. Šie modeliai didelėje komandoje kaupiasi daug labiau nei mažoje, kur visi mato disbalansą tiesiogiai ir jiems nereikia metrikos jam išryškinti.

## Pagrindiniai principai

- **Laikas iki pirmosios peržiūros paprastai yra didžiausia svirtis, o ne pati peržiūros kruopštumas.** Dauguma vėlavimo kyla iš užklausos, laukiančios, kol į ją bus pažvelgta, o ne iš to, kad peržiūros pokalbis užtrunka ilgai, kai jis prasideda.
- **Mažesnės užklausos peržiūrimos greičiau ir kruopščiau, o ne tik greičiau.** Dydis yra svertas ir greičiui, ir kokybei vienu metu.
- **Peržiūros greitis ir peržiūros kokybė nėra automatiškai įtampoje, bet jas galima neatsargiai iškeisti.** Saugokitės to iškeitimo aiškiai.
- **Peržiūrėtojų apkrovos disbalansas yra dažnas ir paprastai nematomas be metrikos.** Nedidelis žmonių skaičius dažnai sugeria neproporcingą dalį.
- **Šios metrikos pavaldžios gumos antspaudo manipuliavimo rizikai.** Greitas patvirtinimas be tikro patikrinimo sugriauna visą peržiūros paskirtį.

## Rekomendacijos

### Sekite laiką iki pirmosios peržiūros kaip pagrindinę greičio metriką

Išmatuokite intervalą nuo užklausos atidarymo iki peržiūrėtojo pirmosios esminės pastabos ar patvirtinimo, instrumentuotą automatiškai iš jūsų versijų kontrolės platformos. Tai paprastai yra dominuojantis laukimo laiko prisidėjimas peržiūros etape (2.5 tema, 2.6 tema), ir jo gerinimas, aiškesnėmis peržiūros priskyrimo normomis, pranešimų praktikomis ar specialiais peržiūros laiko blokais, paprastai sukuria didžiausią vieną ciklo laiko pagerėjimą, prieinamą komandai.

### Sekite užklausos dydį ir aktyviai skatinkite mažesnius pakeitimus

Išmatuokite pakeistas eilutes ar paliestus failus vienai užklausai ir traktuokite nuolat didelį medianinį dydį kaip signalą, vertą tiesiogiai spręsti. Mažesnės užklausos peržiūrimos greičiau, peržiūrimos kruopščiau (peržiūrėtojas iš tikrųjų gali laikyti visą pakeitimą galvoje) ir lengviau atšaukiamos, jei kas nors nutinka ne taip, tiesiogiai grįžtant prie partijos dydžio principo, esančio diegimų dažnio pagrinde 2.10 temoje. Skatinkite skaidyti didelius pakeitimus į seką mažesnių, nepriklausomai peržiūrimų užklausų, kur tik darbas leidžia.

### Aiškiai stebėkite peržiūrėtojų apkrovos pasiskirstymą

Sekite kiekvieno žmogaus atliktų peržiūrų skaičių slenkančiame lange ir stebėkite būtent nedidelį žmonių skaičių, sugeriantį neproporcingą dalį. Šis modelis yra dažnas, dažnai tenka vyriausiems ar labiausiai pasitikimiems inžinieriams ir sukuria ir kliūtį (jų prieinamumas riboja visos komandos peržiūros pralaidumą), ir perdegimo riziką (3.2 tema aprėpia gerovės metrikas išsamiau). Sukurkite peržiūros atsakomybės rotaciją sąmoningai, o ne leiskite jai koncentruotis pagal numatytąją tvarką aplink tą, kas greičiausiai atsako.

### Saugokitės gumos antspaudo manipuliavimo rizikos aiškiai

Suporuokite laiką iki pirmosios peržiūros su kokybės signalu: defektų ar incidentų, atsekamų iki pakeitimų, patvirtintų be jokių peržiūros komentarų, dažniu arba po sujungimo reikalingų taisymų neseniai peržiūrėtam kodui dažniu. Komanda, pagerinusi peržiūros greitį tvirtindama be tikro patikrinimo, turėtų matyti, kad ši apsauginė tvora blogėja, o tai yra būtent 1.2 temos poravimo principas, pritaikytas šiai konkrečiai metrikų šeimai. Niekada nesivaikykite peržiūros greičio, neturėdami šios priešingos metrikos akyse.

### Naudokite peržiūros iteracijų skaičių trinčiai pastebėti, o ne asmenims vertinti

Peržiūros raundų, per kuriuos užklausa praeina prieš sujungimą, skaičius gali signalizuoti tikrą trintį, neaiškius reikalavimus, nesutarimą dėl požiūrio, nenuoseklius stiliaus lūkesčius, verta tirti proceso lygiu. Venkite naudoti šį skaičių tiesiogiai individualiems autoriams ar peržiūrėtojams vertinti; didelis iteracijų skaičius dažniau yra sistemos ar komunikacijos, o ne asmeninis signalas, ir traktuoti jį kaip individualią rezultatų kortelę rizikuoja būtent tuo vertinamuoju nuokrypiu, nuo kurio įspėja 1.1 tema.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Optimizavimas tik laikui iki pirmosios peržiūros | Greitas, aiškus signalas, lengva instrumentuoti | Gali skatinti paviršutinišką, gumos antspaudo peržiūrą, jei neapsaugota |
| Optimizavimas tik užklausos dydžio mažinimui | Gerina ir greitį, ir kruopštumą vienu metu | Ne visas darbas švariai skyla į mažus žingsnius |
| Vienodas peržiūros apkrovos rotavimas | Mažina kliūtį ir perdegimo riziką | Gali sulėtinti specializuoto, sunkiai peržiūrimo kodo, kuriam reikia konkrečios patirties, peržiūrą |
| Peržiūros koncentravimas tarp vyresniųjų inžinierių | Gili srities patirtis taikoma nuosekliai | Laikui bėgant sukuria kliūtį ir perdegimo riziką |

Pagrindinė įtampa yra **greitis prieš patikrinimo gylį**. Kiekviena šios temos technika peržiūrai pagreitinti, greitesnis pirmasis atsakas, mažesnės užklausos, labiau paskirstyta peržiūrėtojų apkrova, turi tam tikrą riziką iškeisti tikrą patikrinimą, jei vykdoma be kokybės apsauginės tvoros, kurią rekomenduoja ši tema. Išspręskite įtampą poruodami kiekvieną greičio metriką su kokybės signalu, sekamu tuo pačiu laikotarpiu, kad komanda galėtų atskirti tikrą proceso pagerinimą nuo tyliai nykstančio peržiūros standarto.

## Klausimai aptarti su komanda

1. **Koks yra mūsų faktinis laikas iki pirmosios peržiūros ir kiek mūsų bendro ciklo laiko sunaudoja peržiūros etapas?** Paimkite tikrą skaičių, o ne remkitės įspūdžiu; peržiūros laukimo laikas dažnai didesnis, nei komandos mano, būtent todėl, kad lengva nuvertinti laiką, praleistą laukiant, o ne aktyviai dirbant.

2. **Koks yra mūsų medianinis užklausos dydis ir kiek mūsų peržiūros vėlavimo sumažėtų, jei tas dydis sumažėtų?** Didelės užklausos ir lėčiau peržiūrimos, ir labiau tikėtina, kad gaus paviršutinišką peržiūrą, tiesiog todėl, kad peržiūrėtojas negali laikyti visko galvoje vienu metu. Pažvelkite į savo faktinį dydžio pasiskirstymą, o ne tik medianą.

3. **Ar peržiūros apkrova sutelkta tarp nedidelio žmonių skaičiaus ir kas nutiktų mūsų peržiūros pralaidumui, jei vienas iš jų dviem savaitėms būtų nepasiekiamas?** Šis klausimas išryškina ir kliūties riziką, ir perdegimo riziką tuo pačiu metu. Paimkite faktinius peržiūrėtojų apkrovos duomenis, o ne remkitės įspūdžiu.

4. **Ar kada nors pagerinome peržiūros greičio metriką taip, kad, pamąsčius, sumažėjo faktinis patikrinimas?** Būkite sąžiningi; tai būtent gumos antspaudo rizika, kurią įvardija ši tema, ir į ją lengva nuslysti be jokio sąmoningo sprendimo.

5. **Ką dažniausiai signalizuoja didelis peržiūros iteracijų skaičius mūsų komandoje: tikrą nesutarimą, neaiškius reikalavimus ar nenuoseklius stiliaus lūkesčius?** Pažvelkite į užklausų su neįprastai dideliu iteracijų skaičiumi pavyzdį ir diagnozuokite faktinį modelį, o ne darykite prielaidą, kad tai prastai atspindi autorių ar peržiūrėtoją.

6. **Ar turime kokybės apsauginę tvorą, suporuotą su mūsų peržiūros greičio metrikomis, ar sekame greitį atskirai?** Jei sąžiningas atsakymas yra tas, kad tokios apsauginės tvoros nėra, tai spraga, kurią verta užpildyti, prieš stumiant peržiūros greitį toliau, pagal 1.2 temos poravimo principą.

## Sektorių perspektyva

**Startuolis.** Peržiūra dažnai greita pagal numatytuosius nustatymus su maža komanda, kartais beveik per greita, vieno tvirtintojo peržiūra su minimaliu patikrinimu, nes visi pasitiki visais. Rizika, kurią reikia stebėti komandai augant, yra peržiūros kokybė, nesiskalaujanti kartu su komandos dydžiu, nes neformalus pasitikėjimas, kuris veikė penkiems inžinieriams, automatiškai neveikia penkiasdešimčiai.

**Maža įmonė.** Dauguma versijų kontrolės platformų iš karto praneša sujungimo laiko ir peržiūrų skaičiaus statistiką; naudokite jas, o ne kurkite pasirinktinį instrumentavimą. Pagrindinė verta priimti disciplina yra tiesiog pastebėti, ar peržiūros apkrova tyliai sutelkta ant vieno ar dviejų žmonių komandai augant.

**Didelė įmonė.** Peržiūrėtojų apkrovos disbalansas ir specializuotų žinių kliūtys čia ypač dažni, kur gili srities patirtis kritinėje sistemoje gali sutelkti peržiūros atsakomybę nedidelėje grupėje nepriklausomai nuo komandos dydžio. Investuokite į sąmoningą žinių dalijimąsi ir peržiūros rotaciją patirčiai paskleisti, sumažindami ir kliūtį, ir autobuso faktoriaus riziką, kad ta patirtis gyvena per mažai žmonių.

**Valdžios sektorius.** Peržiūros procesai čia dažnai turi atitikties svorį šalia kokybės tikslų, o tai gali padaryti užklausas didesnes ir peržiūras lėtesnes pagal dizainą. Kur tikri atitikties reikalavimai reikalauja kruopščios peržiūros, sutelkite pagerinimo pastangas į laukimo laiko mažinimą (greitesnis peržiūros priskyrimas, aiškesnė atranka), o ne į pačios peržiūros gylio kompromisą, ir dokumentuokite kompromisą aiškiai, jei patikrinimas turi likti sunkus dėl reguliavimo priežasčių.

## Pavyzdžiai

**Didelė įmonė.** Kibernetinio saugumo bendrovės inžinerijos organizacija nustatė, kad saujelė pagrindinių inžinierių atlieka daugiau nei 40 % visų kodo peržiūrų dviejų šimtų žmonių organizacijoje, disbalansas, kurio niekas nebuvo išmatavęs tiesiogiai, kol nebuvo paimti peržiūrėtojų apkrovos duomenys. Ši koncentracija buvo ir kliūtis, nes tų inžinierių prieinamumas ribojo peržiūros pralaidumą visai organizacijai, ir perdegimo rizika, atskirai pažymėta įsitraukimo apklausoje (3.2 tema). Organizacija įvedė struktūruotą peržiūros rotacijos programą kartu su tiksliniais žinių dalijimosi užsiėmimais, ir per du ketvirčius peržiūros apkrova pasiskirstė per daug platesnę grupę, o laikas iki pirmosios peržiūros pagerėjo kaip tiesioginis sumažėjusios kliūties šalutinis poveikis.

**Valdžios sektorius.** Mokesčių institucijos inžinerijos komanda, spaudžiama pagerinti pristatymo greitį, nustatė tikslą perpus sumažinti laiką iki pirmosios peržiūros. Per vieną ketvirtį tikslas buvo pasiektas, bet vėlesnis kokybės auditas nustatė staigų po sujungimo defektų taisymo užklausų padidėjimą, susitelkusį pakeitimuose, patvirtintuose vienu, trumpu komentaru. Komandos sprendimas suporavo greičio tikslą su aiškia kokybės apsaugine tvora, po sujungimo reikalingų taisymų dažniu per dvi savaites po peržiūros, ir iš naujo apmokė komandą, ko iš tikrųjų reikalauja esminė peržiūra, atkurdama tikrą patikrinimą ir išsaugodama didžiąją dalį greičio pagerėjimo, atėjusio iš geresnio peržiūros priskyrimo ir mažesnių užklausų dydžių.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už gerai valdomas peržiūros metrikas yra greitesnis pristatymas nepaaukojant kokybės, o tai reta kombinacija: dauguma pristatymo pagerinimų kažkur iškeičia greitį į riziką, bet peržiūros etapo pagerinimai, mažesnės užklausos, geresnis apkrovos pasiskirstymas, greitesnis pirmasis atsakas, tikrai pagerina abu vienu metu, kai vykdomi su kokybės apsaugine tvora, kurią rekomenduoja ši tema. Aukščiau pateiktas kibernetinio saugumo pavyzdys yra tipiškas: kliūties taisymas pagerino greitį, o pagrindinė peržiūros kokybė, jei kas, pagerėjo, kai patirtis plačiau pasklido.

Bendra nuosavybės kaina maža: dauguma šių metrikų ateina tiesiai iš esamų versijų kontrolės platformos duomenų su minimaliu papildomu instrumentavimu, o proceso pakeitimai, į kuriuos jos nurodo, peržiūros rotacija, mažesnių užklausų skatinimas, daugiausia kainuoja discipliną, o ne įrankių investicijas.

## Antišablonai ir spąstai

- **Laiko iki pirmosios peržiūros optimizavimas be suporuotos kokybės apsauginės tvoros:** kviečia gumos antspaudo patvirtinimą, kuris sugriauna peržiūros paskirtį.
- **Peržiūrėtojų apkrovos koncentracijos ignoravimas:** sukuria ir kliūtį, ir perdegimo riziką, kuri lieka nematoma, kol neišmatuota.
- **Peržiūros iteracijų skaičiaus traktavimas kaip individualios rezultatų kortelės:** dažniau sistemos ar komunikacijos, o ne asmeninis signalas.
- **Nuolat didelių užklausų priėmimas kaip neišvengiamų:** dauguma didelių pakeitimų gali būti suskaidyti toliau, nei komandos iš pradžių mano.
- **Vienodo peržiūros gylio taikymas nepaisant pakeitimo rizikos:** švaisto patikrinimą mažos rizikos pakeitimams, galimai nepakankamai tikrindamas didelės rizikos.
- **Peržiūros greičio matavimas niekada netikrinant, ar kartu nesumažėjo tikras patikrinimas:** vienas dažniausių būdų, kuriais ši metrikų šeima netyčia apeinama.

## Brandos modelis

- **1 lygis, Pradinis:** Peržiūros metrikos nesekamos; peržiūros apkrovos pasiskirstymas ir užklausos dydis nematomi.
- **2 lygis, Plėtojimas:** Kai kurie peržiūros greičio duomenys egzistuoja iš platformos numatytųjų nustatymų, bet nėra kokybės apsauginės tvoros ir aktyvaus peržiūrėtojų apkrovos valdymo.
- **3 lygis, Standartizavimas:** Laikas iki pirmosios peržiūros, užklausos dydis ir peržiūrėtojų apkrova sekami nuosekliai, su aiškia kokybės apsaugine tvora, suporuota su greičio pagerinimais.
- **4 lygis, Valdymas:** Peržiūrėtojų apkrova aktyviai perbalansuojama per rotaciją ir žinių dalijimąsi; iteracijų skaičiaus modeliai tiriami proceso, o ne individo lygiu.
- **5 lygis, Orkestravimas:** Peržiūros etapo metrikos tiesiogiai informuoja proceso investicijas, o organizacija gali parodyti vienalaikį ir peržiūros greičio, ir su peržiūra susijusių kokybės rezultatų pagerėjimą per ilgą laiką.

## Idėjos diskusijai

1. Koks yra mūsų dabartinis medianinis laikas iki pirmosios peržiūros ir kur tas laikas iš tikrųjų eina?
2. Ar mūsų peržiūros apkrova sutelkta ant nedidelio žmonių skaičiaus ir kokia rizika, jei vienas nepasiekiamas?
3. Ar kada nors pagerinome peržiūros greitį tikro patikrinimo sąskaita, net netyčia?
4. Koks yra mūsų medianinis užklausos dydis ir kiek mažesni galėtų realistiškai būti dauguma pakeitimų?
5. Ar traktuojame didelį peržiūros iteracijų skaičių kaip sistemos signalą ar individualų sprendimą?

## Pagrindinės išvados

- **Laikas iki pirmosios peržiūros** paprastai yra didžiausia viena svirtis peržiūros etape, daugiau nei pačio peržiūros pokalbio trukmė.
- **Mažesnės užklausos** gerina ir peržiūros greitį, ir peržiūros kruopštumą vienu metu.
- **Peržiūrėtojų apkrovos disbalansas** yra dažnas ir paprastai nematomas be tiesioginio matavimo; jis sukuria ir kliūtį, ir perdegimo riziką.
- Suporuokite kiekvieną peržiūros greičio metriką su aiškia **kokybės apsaugine tvora**, kad pagautumėte gumos antspaudo manipuliavimo riziką, kuriai ši metrikų šeima ypač linkusi.
- Naudokite **peržiūros iteracijų skaičių** sistemos lygio trinčiai diagnozuoti, o ne individualiems autoriams ar peržiūrėtojams vertinti.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (kodo peržiūros praktikos ir jų ryšys su pristatymo veikla).
- *Modern Code Review* tyrimai, autoriai Alberto Bacchelli ir Christian Bird (empirinis kodo peržiūros praktikų tyrimas dideliu mastu).
- *Peer Reviews in Software: A Practical Guide*, autorius Karl E. Wiegers (peržiūros proceso dizainas ir jo kompromisai).
- *The Principles of Product Development Flow*, autorius Donald G. Reinertsen (partijos dydžio samprotavimai, pritaikyti užklausų dydžiui).
