# 6.4 Saugumo ir pažeidžiamumų valdymo metrikos

## Apžvalga ir motyvacija

Ši tema užbaigia 6 dalį išplėsdama tą pačią patikimumo discipliną, kurią ši dalis sukūrė, tikslų nustatymą, apsauginių tvorų porų kūrimą, sąžiningą incidentų pranešimą, į skirtingą, bet glaudžiai susijusią riziką: ne ar sistema sugenda pati, o ar kas nors priverčia ją sugesti arba tyčia ją išnaudoja. **Pažeidžiamumų valdymo** metrikos matuoja, kaip gerai organizacija randa ir taiso saugumo silpnybes, kol jos neišnaudotos: kiek pažeidžiamumų egzistuoja, kokie jie sunkūs ir, kritiškai, kaip greitai jie pašalinami, kai tik atrandami, nes žinomas, bet nepataisytas pažeidžiamumas yra nuolatinė, kiekybiškai įvertinama rizika, kurią organizacija pasirinko nešti, sąmoningai ar dėl nepriežiūros.

Pagrindinis šios temos rūpestis tiesiogiai atitinka 4.4 temos statinės analizės radinių traktavimą: neapdorotas pažeidžiamumų skaičius yra prasta metrika, sumaišanti smulkias ir kritines problemas, ir jis pažeidžiamas tų pačių manipuliavimo rizikų, apibrėžimo siaurinimo, slopinimo ir slenksčių manipuliavimo, kurias 1.2 tema aprašo bendrai. Konkretus priedas, kurio reikalauja saugumo metrikos, yra išsprendimo laikas, sekamas pagal sunkumą, nes kritinis pažeidžiamumas, nepataisytas mėnesius, yra iš esmės kitokia rizika nei tas pats pažeidžiamumas, pagautas ir ištaisytas per dieną, informacija, kurios vien paprastas skaičius negali perteikti.

Didelėms komandoms saugumo metrikos turi pasekmių, peržengiančių tiesioginę techninę riziką: įmonių organizacijos susiduria su sutartine ir reputacine ekspozicija dėl pažeidimo, o valdžios organizacijos susiduria su nacionalinio saugumo, teisinėmis ir visuomenės pasitikėjimo pasekmėmis, kurios daro saugumo metrikas tikru visuomenės interesu, o ne vien vidiniu inžinerijos rūpesčiu. Ši tema traktuoja pažeidžiamumų valdymą tokiu pat griežtumu ir ta pačia apsauginių tvorų porų disciplina, kurią ši knyga taiko visur, nes saugumo metrikos pažeidžiamos kiekvienos šioje knygoje aprašytos manipuliavimo rizikos, su atitinkamai didesne statymų verte, kai tas manipuliavimas pavyksta.

## Pagrindiniai principai

- **Išsprendimo laikas pagal sunkumą svarbesnis už neapdorotą pažeidžiamumų skaičių.** Kritinė problema, nepataisyta mėnesius, yra iš esmės kitokia rizika nei ta pati problema, greitai pagauta ir ištaisyta.
- **Saugumo metrikos pažeidžiamos tų pačių manipuliavimo rizikų kaip statinės analizės radiniai** (4.4 tema), su didesne statymų verte, kai manipuliavimas pavyksta.
- **Sunkumo klasifikavimui reikia išorinių, standartizuotų kriterijų**, kur tik įmanoma, o ne vien vidinio sprendimo, kuris gali nuslinkti link švelnumo.
- **Greitai atskleistas ir ištaisytas pažeidžiamumas yra sveiko proceso ženklas, o ne gedimas, kurį reikia slėpti.** Atskleidimo baudimas atgraso nuo pranešimo, nuo kurio priklauso visa ši sistema.
- **Saugumo skola yra techninės skolos kategorija** (4.5 tema) ir turėtų konkuruoti dėl prioritetinio taisymo pajėgumo tuo pačiu aiškiu, kiekybiškai įvertintu pagrindu.

## Rekomendacijos

### Sekite išsprendimo laiką pagal sunkumą kaip pagrindinę metriką

Kiekvienam atrastam pažeidžiamumui užfiksuokite jo sunkumą (naudodami standartizuotą skalę, tokią kaip [Common Vulnerability Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS, kur taikoma) ir sekite laiką nuo atradimo iki tikro ištaisymo, ne iki užsakymo uždarymo ar taisymo sujungimo, bet dar neįdiegto. Nustatykite aiškius išsprendimo laiko tikslus pagal sunkumą, paprastai matuojamus dienomis kritinėms problemoms ir savaitėmis mažesnio sunkumo problemoms, ir sekite atitiktį tiems tikslams kaip pagrindinę saugumo sveikatos metriką, o ne neapdorotą, nesvertą pažeidžiamumų skaičių.

### Naudokite standartizuotą sunkumo vertinimą, o ne vien vidinį sprendimą

Kur prieinama standartizuota išorinė vertinimo sistema, tokia kaip CVSS, naudokite ją kaip pagrindinį sunkumo klasifikavimo pagrindą, užuot rėmęsi visiškai vidiniu, potencialiai nenuosekliu sprendimu. Tai atkartoja 5.1 temos ištrūkusių defektų klasifikavimo discipliną ir 6.2 temos incidentų klasifikavimo discipliną, čia pritaikytą konkrečiai saugumui, ir atsispiria tai pačiai nuslinkimo link švelnumo rizikai, nuo kurios tos temos įspėja, nes išoriškai pritvirtintą įvertį sunkiau tyliai perapibrėžti žemyn nei vien vidinį.

### Sukurkite tikrai nebaudžiančią pažeidžiamumų atskleidimo ir vidinio pranešimo kultūrą

Taikykite 6.2 temos nekaltinančios pomirtinės analizės principą tiesiogiai saugumui: inžinierius, kuris atranda ir praneša pažeidžiamumą, kurį pats įnešė, ar tyrėjas, atsakingai atskleidžiantis išoriškai rastą, turėtų būti traktuojamas kaip teikiantis vertingą paslaugą, o ne kaip prisipažįstantis nesėkmę. Atskleidimo baudimas, vidinis ar iš išorinių tyrėjų, patikimai atgraso nuo būtent to pranešimo, nuo kurio priklauso visa pažeidžiamumų valdymo sistema, varydamas tikrą riziką po žeme, o ne į valdomą taisymo procesą.

### Traktuokite saugumo skolą kaip kategoriją savo techninės skolos užsakų sąraše

Įtraukite žinomus, priimtos rizikos pažeidžiamumus, sąmoningai dar nepašalintus dėl konkuruojančių prioritetų, į tą patį matomą, kiekybiškai įvertintą techninės skolos užsakų sąrašą, aprašytą 4.5 temoje, su ta pačia taisymo kainos prieš laikymo kainos įrėminimu. Tai neleidžia saugumo rizikai arba pradingti nematomoje, nedokumentuotoje „mes apie tai žinome“ būsenoje, arba nesąžiningai konkuruoti su funkcijų darbu be aiškaus, kiekybiškai įvertinto jos prioriteto atvejo.

### Derinkite pažeidžiamumų metrikas su ekspozicijos ir išnaudojamumo kontekstu

Ne kiekvienas pažeidžiamumas su tuo pačiu nominaliu sunkumo įverčiu turi tą pačią faktinę riziką: kritinis pažeidžiamumas vidiniame įrankyje be išorinio tinklo ekspozicijos yra kitokia rizika nei tas pats nominalus sunkumas prie interneto prijungtoje paslaugoje, tvarkančioje klientų duomenis. Kur įmanoma, svertinkite prioritetizavimą pagal faktinę ekspoziciją ir išnaudojamumo kontekstą, o ne vien sunkumo įvertį, kad taisymo pajėgumas koncentruotųsi pirmiausia į tikrai didžiausios rizikos elementus.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Neapdorotas pažeidžiamumų skaičius | Paprasta pranešti | Sumaišo smulkias ir kritines problemas; lengvai manipuliuojamas per slopinimą |
| Pagal sunkumą svertas, išsprendimo laiko sekimas | Atspindi faktinę rizikos ekspoziciją laikui bėgant | Reikalauja disciplinuoto, nuoseklaus klasifikavimo ir sekimo |
| Vien vidinis sunkumo sprendimas | Lankstus, pritaikytas kontekstui | Linkęs į nuslinkimą link švelnumo ir nenuoseklumą tarp komandų |
| Standartizuotas išorinis vertinimas (pvz., CVSS) plius konteksto svertinimas | Nuoseklus, išoriškai pritvirtintas, atsparus manipuliavimui | Reikalauja papildomos konteksto analizės tikrai tiksliam prioritetizavimui |

Pagrindinė įtampa yra **nuoseklumas prieš kontekstą**. Visiškai standartizuotas vertinimo požiūris yra nuoseklus ir atsparus manipuliavimui, bet gali praleisti tikrą kontekstą, ekspoziciją ir išnaudojamumą, kuris lemia faktinę riziką; visiškai kontekstinis, vidinio sprendimo požiūris užfiksuoja niuansus, bet linkęs į tą pačią nuslinkimo link švelnumo riziką, nuo kurios ši knyga įspėja kiekvienai kitai nuo klasifikavimo priklausomai metrikai. Išspręskite įtampą atsiremdami į standartizuotą vertinimą kaip nuoseklų pagrindą, tada taikydami dokumentuotą, audituojamą konteksto svertinimą ant viršaus, o ne vieną kraštutinumą atskirai.

## Klausimai aptarti su komanda

1. **Ar sekame išsprendimo laiką pagal sunkumą, ar tik neapdorotą pažeidžiamumų skaičių?** Paimkite savo faktinę dabartinę metriką ir patikrinkite, ar ji atskiria kritinę problemą, nepataisytą mėnesius, nuo ištaisytos per dieną, nes neapdorotas skaičius šias labai skirtingai rizikingas situacijas traktuoja identiškai.

2. **Ar naudojame standartizuotą išorinę sunkumo vertinimo sistemą, ar klasifikavimas remiasi vien vidiniu, potencialiai nenuosekliu sprendimu?** Jei vien vidiniu, aptarkite, ką pakeistų tokio standarto kaip CVSS priėmimas jūsų dabartinėje klasifikavimo praktikoje.

3. **Ar inžinierius, kuris įnešė ir tada pranešė pažeidžiamumą, jaustųsi saugus tai darydamas, ar bijotų bausmės?** Tai tiesioginė saugumui skirta 6.2 temos nekaltinančios kultūros klausimo versija, ir sąžiningas atsakymas čia nepaprastai svarbus tam, ar jūsų pažeidžiamumų duomenimis apskritai galima pasitikėti.

4. **Ar turime matomą, kiekybiškai įvertintą žinomų, priimtos rizikos pažeidžiamumų užsakų sąrašą, ar „mes apie tai žinome“ būsena tyliai tampa nematoma ir nesprendžiama laikui bėgant?** Patikrinkite, ar jūsų saugumo skola sekama tokiu pat griežtumu kaip bendras techninės skolos užsakų sąrašas (4.5 tema).

5. **Ar mūsų taisymo prioritetizavimas atsižvelgia į faktinę ekspoziciją ir išnaudojamumą, ar remiasi vien nominaliu sunkumo įverčiu nepaisant konteksto?** Pasirinkite tikrą pavyzdį, kur du pažeidžiamumai su panašiu nominaliu sunkumu turėjo labai skirtingą faktinę riziką, ir aptarkite, ar jūsų dabartinis procesas būtų juos teisingai prioritetizavęs.

6. **Ar pažeidžiamumo sunkumo klasifikacija kada nors laikui bėgant nuslinko žemyn be aiškaus pagrindimo?** Tai atkartoja apibrėžimo manipuliavimo modelį, nuo kurio įspėja ir 1.2 tema, ir 6.2 tema; audituokite savo neseniai atliktų klasifikacijų imtį dėl šios konkrečios rizikos.

## Sektorių perspektyva

**Startuolis.** Formalūs pažeidžiamumų valdymo procesai dažnai nereikalingi labai anksti, bet pagrindinio automatizuoto priklausomybių skenavimo ir paprastos, sąžiningos vidinio pranešimo normos priėmimas nuo pat pradžių kainuoja mažai ir neleidžia saugumo skolai kauptis nematomai, kol komanda dar neturi pajėgumo spręsti jos sistemingai.

**Maža įmonė.** Dauguma šiuolaikinių kūrimo platformų apima nemokamą ar pigų automatizuotą priklausomybių pažeidžiamumų skenavimą; įjunkite tai anksti ir sekite išsprendimo laiką viskam, kas pažymėta kaip kritiška, net be specialios saugumo funkcijos ar sudėtingų įrankių.

**Didelė įmonė.** Nuoseklus, standartizuotas sunkumo vertinimas ir tikrai nebaudžianti atskleidimo kultūra abu būtini ir abu sunkiau išlaikomi mastu, kur nenuoseklumas tarp dešimčių komandų ir kultūrinis nuslinkimas link kaltų ieškojimo po rimto incidento yra nuolatinės rizikos. Investuokite į specialią saugumo valdymo funkciją klasifikavimo nuoseklumui palaikyti ir atskleidimo kultūrai aktyviai saugoti.

**Valdžios sektorius.** Saugumo metrikos čia dažnai tiesiogiai susikerta su nacionaliniu saugumu, reguliaciniu atitikimu ir visuomenės pasitikėjimu, o rimtas, netinkamai tvarkomas pažeidžiamumas gali turėti pasekmių, gerokai peržengiančių tipinį privačiojo sektoriaus pažeidimą. Išlaikykite griežtą, išoriškai pritvirtintą sunkumo klasifikavimą, aktyviai saugokite vidinę ir išorinę atskleidimo kultūrą ir traktuokite saugumo skolą su skaidrumu ir prioritetizavimo griežtumu, kurį rekomenduoja ši tema, nes nedokumentuotas, tyliai priimtas kritinis pažeidžiamumas viešojoje infrastruktūroje yra tikrai rimta, audituojama rizika.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovės saugumo komanda metų metus vadovybei pranešdavo tik neapdorotą pažeidžiamumų skaičių, skaičių, kuris buvo plokščias, sukurdamas klaidingą stabilumo jausmą. Peržiūrėta pagal sunkumą sverta išsprendimo laiko analizė atskleidė, kad nors bendras skaičius buvo plokščias, kritiniams pažeidžiamumams pašalinti vidutiniškai prireikdavo daugiau nei devyniasdešimties dienų, gerokai už bet kokio pagrįsto tikslo ribų, nes jie nesėkmingai konkuravo su funkcijų darbu kiekviename planavimo cikle be specialaus, apsaugoto pajėgumo. Nustačius griežtą 7 dienų išsprendimo tikslą kritiniams pažeidžiamumams, paremtą apsaugotu saugumo skolos taisymo pajėgumu, atkartojančiu 4.5 temos techninės skolos paskirstymo modelį, vidutinis kritinių pažeidžiamumų išsprendimo laikas nukrito žemiau penkių dienų per du ketvirčius.

**Valdžios sektorius.** Nacionalinė infrastruktūros agentūra, po išorinio saugumo audito, atrado, kad vidiniai inžinieriai neformaliai vengdavo pranešti apie pažeidžiamumus, kuriuos atrasdavo savo pačių kode, bijodami, kad tai blogai atsispindės jų veiklos vertinimuose, aiški paralelė su 6.2 temos kaltinimo varomo incidentų nepranešimo modeliu. Agentūra įvedė aiškią, viešai paskelbtą politiką, saugančią vidinius pažeidžiamumų pranešėjus nuo bet kokių veiklos pasekmių, modeliuotą tiesiogiai pagal nekaltinančią incidentų reagavimo praktiką, ir vidiniai pažeidžiamumų pranešimai reikšmingai išaugo per kitus metus, rezultatas, kurį agentūros vadovybė teisingai interpretavo kaip patobulėjusio aptikimo ir sąžiningo pranešimo įrodymą, o ne mažėjančios kodo kokybės įrodymą, išvengdama natūralios, bet klaidingos išvados, kad augantis skaičius turi reikšti, jog reikalai pablogėjo.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už griežtą, gerai klasifikuotą, sąžiningai pranešamą pažeidžiamumų valdymą yra išvengta pažeidimo kaina, kuri rimtam saugumo incidentui dažnai daug kartų viršija iniciatyvaus taisymo kainą, kartu su išvengta reguliacine, sutartine ir reputacine žala. Aukščiau pateiktas programinės įrangos bendrovės pavyzdys rodo konkretų mechanizmą: saugumo skola metų metus tyliai pralaimėjo prioritetizavimo konkurenciją funkcijų darbui, tiksliai tas modelis, nuo kurio 4.5 tema įspėja dėl techninės skolos apskritai, kol apsaugotas taisymo pajėgumas tai tiesiogiai ištaisė.

Bendra nuosavybės kaina apima automatizuoto skenavimo įrankius, apsaugotą taisymo pajėgumą, kurį ši tema rekomenduoja skirti, ir nuolatines kultūrines investicijas į nebaudžiančią atskleidimo praktiką. Ta kaina kukli, palyginti su rimto, sėkmingai išnaudoto pažeidžiamumo kaina, kurį iniciatyvus, gerai prioritetizuotas taisymas būtų pagavęs ir ištaisęs gerokai prieš tai, kai jis galėjo būti išnaudotas.

## Antišablonai ir spąstai

- **Tik neapdoroto pažeidžiamumų skaičiaus sekimas:** sumaišo smulkias ir kritines problemas ir duoda klaidingą stabilumo ar krizės jausmą nepaisant faktinės rizikos.
- **Vien vidinis, nestandartizuotas sunkumo klasifikavimas:** linkęs į nuslinkimą link švelnumo ir nenuoseklumą tarp komandų.
- **Pažeidžiamumų atskleidimo baudimas, vidinis ar išorinis:** varo tikrą riziką po žeme, o ne į valdomą taisymo procesą.
- **Saugumo skola be matomo, kiekybiškai įvertinto užsakų sąrašo:** pagal numatytuosius nustatymus pralaimi prioritetizavimo konkurenciją funkcijų darbui.
- **Prioritetizavimas vien pagal nominalų sunkumo įvertį, ignoruojant ekspozicijos ir išnaudojamumo kontekstą:** nukreipia ribotą taisymo pajėgumą ne ten, kur reikia.
- **Augančio pažeidžiamumų pranešimų skaičiaus interpretavimas kaip mažėjančios kokybės įrodymo netikrinant, ar pats pranešimas pagerėjo:** konkretus 1.6 temos painiavos kintamojo spąstų atvejis.

## Brandos modelis

- **1 lygis, Pradinis:** Pažeidžiamumai sekami, jei išvis, kaip neapdorotas skaičius be sunkumo svertinimo, be išsprendimo laiko sekimo ir su baudžiančia atskleidimo kultūra.
- **2 lygis, Plėtojimas:** Egzistuoja tam tikras sunkumo klasifikavimas, bet standartai nenuoseklūs, o išsprendimo laikas nesekamas pagal aiškius tikslus.
- **3 lygis, Standartizavimas:** Standartizuotas, išoriškai pritvirtintas sunkumo vertinimas ir aiškūs išsprendimo laiko tikslai pagal sunkumą taikomi nuosekliai, su tikrai nebaudžiančia atskleidimo kultūra.
- **4 lygis, Valdymas:** Saugumo skola sekama matomame, kiekybiškai įvertintame užsakų sąraše su apsaugotu taisymo pajėgumu; prioritetizavimas atsižvelgia į ekspozicijos ir išnaudojamumo kontekstą, ne vien sunkumą.
- **5 lygis, Orkestravimas:** Organizacija gali nurodyti konkrečius, išmatuojamus kritinio išsprendimo laiko sumažėjimus ir gali parodyti ilgalaikę, pasitikimą atskleidimo kultūrą, duodančią sąžiningus, išsamius pažeidžiamumų duomenis.

## Idėjos diskusijai

1. Koks yra mūsų dabartinis vidutinis kritinių pažeidžiamumų išsprendimo laikas ir ar jis atitinka aiškų tikslą?
2. Ar inžinierius, įnešęs pažeidžiamumą, jaustųsi saugus pats apie jį pranešdamas?
3. Ar turime matomą, kiekybiškai įvertintą žinomos, priimtos rizikos saugumo skolos užsakų sąrašą?
4. Ar mūsų taisymo prioritetizavimas atsižvelgia į faktinę ekspoziciją, ar tik į nominalų sunkumą?
5. Ar sunkumo klasifikacija kada nors nuslinko žemyn laikui bėgant be aiškaus pagrindimo?

## Pagrindinės išvados

- Sekite **išsprendimo laiką pagal sunkumą**, o ne neapdorotą pažeidžiamumų skaičių, kaip pagrindinę saugumo sveikatos metriką.
- Naudokite **standartizuotą išorinį sunkumo vertinimą** (pvz., CVSS) kaip nuoseklų pagrindą, atsparų nuslinkimo link švelnumo rizikai, kurią kviečia vien vidinis sprendimas.
- Sukurkite tikrai **nebaudžiančią atskleidimo kultūrą**; pranešimo baudimas varo tikrą riziką po žeme.
- Traktuokite **saugumo skolą kaip techninės skolos kategoriją** (4.5 tema), sąžiningai konkuruojančią dėl apsaugoto taisymo pajėgumo.
- Svertinkite prioritetizavimą pagal **faktinę ekspoziciją ir išnaudojamumą**, ne vien sunkumo įvertį.

## Šaltiniai ir papildoma literatūra

- FIRST.org Common Vulnerability Scoring System (CVSS) specifikacija: standartizuota sunkumo vertinimo sistema, minima visoje šioje temoje.
- OWASP Foundation ištekliai apie pažeidžiamumų valdymą ir saugios programinės įrangos kūrimo gyvavimo ciklo praktiką.
- *Site Reliability Engineering: How Google Runs Production Systems*, redaktoriai Betsy Beyer, Chris Jones, Jennifer Petoff ir Niall Richard Murphy (nekaltinančios kultūros principai, kuriuos ši tema taiko saugumo atskleidimui).
- NIST Special Publication 800-40, *Guide to Enterprise Patch Management Planning*: autoritetingos rekomendacijos dėl pažeidžiamumų šalinimo praktikos.
