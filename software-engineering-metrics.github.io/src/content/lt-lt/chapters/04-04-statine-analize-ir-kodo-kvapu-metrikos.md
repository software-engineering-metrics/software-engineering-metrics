# 4.4 Statinė analizė ir kodo kvapų metrikos

## Apžvalga ir motyvacija

**[Statinės analizės](https://en.wikipedia.org/wiki/Static_program_analysis)** įrankiai skenuoja šaltinio kodą jo nevykdydami, pažymėdami modelius, kurie, kaip žinoma, koreliuoja su defektais, saugumo pažeidžiamumais ar prižiūrimumo problemomis: nepasiekiamą kodą, neuždarytus išteklius, įtartinus tipų konvertavimus, dubliuotą logiką ir platesnę **kodo kvapų** (angl. code smells) kategoriją, struktūrinius modelius, kurie nebūtinai yra klaidos, bet linkę apsunkinti kodo supratimą, testavimą ar saugų keitimą. Statinė analizė yra automatizuotas, nuolatinis sluoksnis po tikslinesnėmis šios dalies kitų temų metrikomis, veikiantis su kiekvienu įsipareigojimu ir išryškinantis problemas jų atsiradimo akimirką, o ne laukiantis periodinio audito.

Pagrindinis šios temos rūpestis yra spraga tarp to, ką praneša statinės analizės įrankiai, ir to, kas iš tikrųjų svarbu. Įrankis gali pažymėti tūkstančius radinių dideliame kodo bazės plote, o vien radinių skaičius yra prasta metrika, nes ji sulieja trivialias stiliaus nuostatas su tikra, sunkia rizika ir gali būti nuleista slopinimu taip pat lengvai kaip tikrais taisymais. Statinės analizės vertė kyla ne iš neapdoroto radinių skaičiaus, o iš to, kaip gerai organizacija atrenka pagal sunkumą, užkerta kelią regresijai ir atsispiria pagundai traktuoti įrankio sprendimą kaip žmogaus peržiūros pakaitalą, o ne papildinį.

Didelėms komandoms statinė analizė yra vienintelis praktiškas būdas užtikrinti bazinį kodo kokybės ir saugumo higienos lygį kodo bazėje, didesnėje, nei bet kuri komanda gali peržiūrėti rankiniu būdu visa apimtimi. Įmonių ir valdžios organizacijos, dažnai susiduriančios su atitikties reikalavimais dėl saugaus kodavimo praktikų, priklauso nuo statinės analizės kaip dokumentuoto, audituojamo įrodymo, kad bazinis patikrinimo lygis buvo taikomas nuosekliai, o ne tik tada, kai žmogus peržiūrėtojas atsitiktinai pastebėjo problemą.

## Pagrindiniai principai

- **Neapdorotas radinių skaičius pats savaime yra prasta metrika.** Jis sulieja trivialias ir sunkias problemas ir gali būti apeinamas slopinimu, o ne tikrais taisymais.
- **Sunkumo atranka svarbesnė už kiekį.** Nedidelis skaičius kritinių radinių nusipelno daugiau dėmesio nei didelis skaičius trivialių.
- **Statinė analizė papildo žmogaus peržiūrą; ji jos nepakeičia.** Įrankiai pagauna modelius; jie nesupranta ketinimo ar verslo konteksto.
- **„Naujų įvestų problemų“ tendencija veiksmingesnė už bendrą užsakymų sąrašo skaičių.** Ji parodo, ar dabartinė praktika gerėja, ar regresuoja.
- **Klaidingi teigiami rezultatai griauna pasitikėjimą įrankiu.** Nevaldomas klaidingų teigiamų rezultatų dažnis veda komandas ignoruoti radinius iš esmės, įskaitant tikrus.

## Rekomendacijos

### Sekite sunkumu pasvertus radinius, o ne neapdorotą skaičių

Sukonfigūruokite savo statinės analizės įrankius klasifikuoti radinius pagal sunkumą (kritinis, aukštas, vidutinis, žemas ar lygiavertė skalė) ir sekite sunkumu pasvertą tendenciją, o ne plokščią bendrą skaičių. Kodo bazė su nuliu kritinių radinių ir penkiais šimtais žemo sunkumo stiliaus pasiūlymų yra labai kitokios būklės nei viena su penkiasdešimt kritinių radinių ir visai be stiliaus problemų, o neapdorotas skaičius traktuoja juos kaip maždaug lygiaverčius, nors jie tokie nėra.

### Vartuokite pagal naujus įvestus radinius, o ne pagal visą istorinį užsakymų sąrašą

Dauguma nusistovėjusių kodo bazių neša paveldėtą radinių užsakymų sąrašą, kuris prieš datuoja dabartinę praktiką ir būtų per brangu ištaisyti visą iš karto. Užuot blokavę visą darbą, kol visas užsakymų sąrašas nebus išvalytas, vartuokite CI pagal tai, ar konkretus pakeitimas įveda naujų radinių virš sutarto sunkumo slenksčio, leisdami užsakymų sąrašui palaipsniui trumpėti per įprastą priežiūrą, kartu užkertant kelią tolesniam kaupimuisi. Šis skirtumas atspindi 4.2 temos padengimo apatinės ribos rekomendaciją: saugokitės nuo regresijos, o ne reikalaukite nerealaus, viskas iš karto taisymo.

### Aktyviai valdykite klaidingų teigiamų rezultatų dažnį

Periodiškai peržiūrėkite radinių pavyzdį, ypač bet kurią didelio kiekio kategoriją, ir patikrinkite, kiek yra tikrų klaidingų teigiamų rezultatų, atvejų, kai įrankis pažymėjo modelį, kuris iš tikrųjų nėra problemiškas kontekste. Suderinkite taisyklių konfigūraciją, kad slopintumėte būtent tikrai triukšmingas, mažos vertės taisyklių kategorijas, užuot leidę komandoms susiformuoti įprotį ignoruoti įrankio išvestį iš esmės, nes per daug jos yra triukšmas. Aukštas, nevaldomas klaidingų teigiamų rezultatų dažnis yra greičiausias būdas sunaikinti statinės analizės programos patikimumą.

### Naudokite statinės analizės radinius kaip paskatą peržiūrai, o ne automatinį verdiktą

Net teisėtas, ne klaidingai teigiamas radinys ne visada reikalauja automatinio, privalomo taisymo; kai kurie pažymėti modeliai priimtini dėl konkretaus konteksto, kurio įrankis nemato. Sukurkite lengvą procesą, kad žmogus peržiūrėtų ir arba ištaisytų, arba aiškiai, matomai atsisakytų radinio dokumentuota priežastimi, o ne aklai vykdytų kiekvieną radinį kaip privalomą ar leistų tylų, nedokumentuotą slopinimą, kuris laikui bėgant griauna įrankio vertę.

### Derinkite statinę analizę su kitomis šios dalies kodo kokybės metrikomis

Statinės analizės radiniai, sudėtingumo balai (4.1 tema) ir karštųjų taškų duomenys (4.3 tema) yra papildomi įrodymai, o ne konkuruojančios metrikos. Failas su dideliu neišspręstų statinės analizės radinių koncentracija, kuris taip pat yra kaitos ir sudėtingumo karštasis taškas, yra ypač stiprus kandidatas prioritetiniam dėmesiui, nes keli nepriklausomi signalai konverguoja į tą pačią išvadą.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Neapdorotas radinių skaičius kaip metrika | Paprasta pranešti | Sulieja trivialias ir sunkias problemas; lengvai apeinamas slopinimu |
| Sunkumu pasverta tendencija | Tiksliau atspindi faktinę riziką | Reikia nuolatinės sunkumo klasifikavimo priežiūros |
| Vartai pagal visą istorinį užsakymų sąrašą | Maksimizuoja galutinį kodo švarumą | Dažnai nepraktiška nusistovėjusioms kodo bazėms; gali sustabdyti visą darbą |
| Vartai tik pagal naujus radinius | Praktiška, užkerta kelią regresijai, leidžia užsakymų sąrašui palaipsniui trumpėti | Paveldėtos problemos išlieka ilgiau be sąmoningo taisymo plano |

Pagrindinė įtampa yra **išsamumas prieš praktiškumą**. Statinės analizės politika, reikalaujanti išspręsti visą istorinį užsakymų sąrašą prieš tęsiant bet kokį naują darbą, yra išsami, bet paprastai nepraktiška bet kuriai kodo bazei su tikra istorija, o komandos, veikiamos to spaudimo, linkusios slopinti radinius iš esmės, o ne tikrai juos taisyti. Išspręskite įtampą vartuodami griežtai pagal naujus radinius, kartu vykdydami atskirą, sąmoningai tempą nustatytą taisymo pastangą prieš paveldėtą užsakymų sąrašą, prioritetizuotą naudojant sunkumo ir palyginimo metodus, kuriuos rekomenduoja ši tema ir 4.3 tema.

## Klausimai aptarti su komanda

1. **Ar sekame sunkumu pasvertą tendenciją, ar tik neapdorotą bendrą radinių skaičių?** Paimkite savo faktinį skydelį ir patikrinkite; neapdorotas skaičius yra įprastas pagal numatytuosius nustatymus daugelyje įrankių ir dažnai reikalauja sąmoningos konfigūracijos, kad vietoj to tinkamai išryškintų sunkumą.

2. **Koks yra mūsų dabartinis paveldėtas neišspręstų radinių užsakymų sąrašas ir ar turime sąmoningą, tempą nustatantį planą jam mažinti, ar jis tiesiog kaupiasi be galo?** Neišspręstas, tyliai augantis užsakymų sąrašas yra įprastas ir vertas sąžiningo įvardijimo, o ne palikimo netirto.

3. **Koks yra mūsų numatomas klaidingų teigiamų rezultatų dažnis didžiausio kiekio radinių kategorijoms ir ar suderinome taisyklių konfigūraciją atsakydami?** Jei niekada to netikrinote, paimkite radinių partiją iš savo triukšmingiausios kategorijos ir sąžiningai įvertinkite, kiek jų tikrai veiksmingi.

4. **Ar mūsų komandos inžinieriai pasitiki statinės analizės radiniais, ar išmoko juos ignoruoti, nes per daug išvesties yra triukšmas?** Tai tiesioginis, sąžiningas nuojautos klausimas, vertas uždavimo komandai, nes įrankis, kuris ignoruojamas, neteikia tikros vertės nepaisant teorinių galimybių.

5. **Kaip šiuo metu tvarkome teisėtą radinį, kurį komanda mano turint būti atsisakytas dėl konkretaus konteksto?** Patikrinkite, ar jūsų procesas daro tai matomu, dokumentuotu sprendimu, ar tai vyksta per tylų, nedokumentuotą slopinimą, kuris laikui bėgant griauna įrankio signalą.

6. **Kur statinės analizės radiniai, sudėtingumo balai ir karštųjų taškų duomenys konverguoja į tą patį failą ar modulį?** Aiškiai palyginkite šiuos tris signalus; konvergencija per kelias nepriklausomas metrikas yra stipresnis prioritetizavimo signalas nei bet kuris vienas atskirai.

## Sektorių perspektyva

**Startuolis.** Lengvas, nemokamas statinės analizės įrankis, integruotas į CI nuo pat pradžių, yra pigus draudimas ir pagauna tikras problemas anksti, kol paveldėtas užsakymų sąrašas dar neturi jokios galimybės susikaupti. Išlaikykite taisyklių rinkinį sutelktą į tikrai didelės vertės, mažo triukšmo kategorijas, užuot iš karto įjungę kiekvieną prieinamą taisyklę.

**Maža įmonė.** Dauguma šiuolaikinių kalbų ekosistemų apima pajėgius nemokamus statinės analizės įrankius; jų įjungimas CI su protingu numatytuoju taisyklių rinkiniu reikalauja nedaug investicijų. Sutelkite dėmesį į naujų radinių vartavimą, o ne bandykite išspręsti bet kokį jau esamą užsakymų sąrašą iš karto.

**Didelė įmonė.** Klaidingų teigiamų rezultatų dažnio ir sunkumo atrankos sąmoningas valdymas tampa būtinas tokiu mastu, nes prastai suderintas įrankis, generuojantis per daug triukšmo dešimtyse komandų, bus ignoruojamas visoje organizacijoje. Investuokite į specialų pačios statinės analizės įrankių konfigūracijos savininką, traktuodami taisyklių derinimą kaip nuolatinę discipliną, o ne vienkartinę nustatymo užduotį.

**Valdžios sektorius.** Statinės analizės radiniai, ypač susiję su saugumu, dažnai tiesiogiai svarbūs atitikties ir audito reikalavimams. Išlaikykite dokumentuotą, audituojamą procesą, kaip radiniai atrenkami, taisomi ar formaliai atsisakomi su užfiksuotu pagrindimu, nes pati ši dokumentacija dažnai yra tai, ką išorinis auditorius norės pamatyti.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovės statinės analizės skydelis buvo sukaupęs daugiau nei keturiasdešimt tūkstančių neišspręstų radinių visoje kodo bazėje po kelerių metų be sunkumu pasvertos atrankos, skaičius toks didelis, kad inžinieriai buvo daugiausia nustoję žiūrėti į skydelį visai. Peržiūrėtas požiūris klasifikavo radinius pagal sunkumą, nustatė, kad mažiau nei du šimtai buvo tikrai kritiniai, ir vartavo CI būtent pagal naujus kritinius ir aukšto sunkumo radinius, leisdamas žemo sunkumo užsakymų sąrašui palaipsniui trumpėti per įprastą kodo priežiūrą. Per šešis mėnesius kritiniai radiniai nukrito iki vienženklių skaičių, o, svarbiau, inžinierių apklausos duomenys parodė atnaujintą pasitikėjimą įrankio išvestimi, dabar išryškinančia valdomą, tikrai veiksmingą signalą, o ne slegiantį, ignoruojamą užsakymų sąrašą.

**Valdžios sektorius.** Gynybos agentūros programinės įrangos tiekimo grandinės saugumo politika reikalavo statinės analizės skenavimo be neišspręstų radinių prieš bet kokį išleidimą, politika, kuri praktikoje vedė kūrimo komandas slopinti didelį radinių skaičių, įskaitant kai kurias tikras saugumo problemas, tiesiog norint įvykdyti išleidimo terminus esant neįgyvendinamiems viskas arba nieko vartams. Peržiūrėta politika reikalavo nulio naujų kritinių ar aukšto sunkumo radinių, įvestų bet kuriame išleidime, kartu su dokumentuotu, sekamu taisymo planu ir tvarkaraščiu paveldėtam užsakymų sąrašui, peržiūrimu kas ketvirtį saugumo valdymo tarybos. Šis praktiškas, etapais vykdomas požiūris ir grąžino tikrą saugumo patikrinimą naujam kodui, ir padarė tikrą, išmatuojamą pažangą prieš paveldėtą užsakymų sąrašą per aštuoniolika mėnesių, skirtingai nei neįgyvendinama ankstesnė politika, kuri daugiausia sukėlė slopinimą, o ne tikrus taisymus.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už gerai valdomą statinę analizę yra tikrų defektų ir saugumo pažeidžiamumų pagavimas prieš jiems pasiekiant gamybą, už kainą, gerokai mažesnę nei lygiavertės žmogaus peržiūros pastangos tai pačiai aprėpčiai. Aukščiau pateiktas gynybos agentūros pavyzdys rodo klaidingo darymo kainą: neįgyvendinama, viskas arba nieko politika iš tikrųjų sumažino tikrą saugumo patikrinimą skatindama slopinimą, priešingai nei jos ketinimas.

Bendra nuosavybės kaina apima patį įrankį, dažnai nemokamą ar pigų įprastoms kalbų ekosistemoms, ir nuolatinę sunkumo atrankos, klaidingų teigiamų rezultatų valdymo ir paveldėto užsakymų sąrašo taisymo planavimo discipliną. Ta nuolatinė disciplina, labiau nei pats įrankis, lemia, ar statinės analizės programa teikia tikrą, patikimą vertę, ar virsta ignoruojamu triukšmu.

## Antišablonai ir spąstai

- **Neapdoroto radinių skaičiaus traktavimas kaip metrikos:** sulieja trivialias ir sunkias problemas ir lengvai apeinamas slopinimu.
- **Reikalavimas išspręsti visą istorinį užsakymų sąrašą prieš tęsiant bet kokį naują darbą:** paprastai nepraktiška ir skatina slopinimą, o ne tikrus taisymus.
- **Klaidingų teigiamų rezultatų dažnio ignoravimas:** nevaldomas triukšmo lygis veda komandas visiškai ignoruoti įrankio išvestį, įskaitant tikrus radinius.
- **Tylus, nedokumentuotas teisėtų radinių slopinimas:** griauna įrankio signalą ir nepalieka audito pėdsako atitikties tikslams.
- **Statinės analizės radinio traktavimas kaip automatinio verdikto be žmogaus peržiūros:** praleidžia kontekstą, kurio įrankis nemato.
- **Niekada nepalyginant radinių su sudėtingumo ir karštųjų taškų duomenimis:** praleidžia stipresnį prioritetizavimo signalą, kurį teikia konverguojantys įrodymai.

## Brandos modelis

- **1 lygis, Pradinis:** Statinė analizė nevykdoma arba radiniai kaupiasi nevaldomi be sunkumo atrankos ar tendencijos sekimo.
- **2 lygis, Plėtojimas:** Kai kuri statinė analizė vykdoma CI, bet sunkumo atranka nenuosekli, o klaidingų teigiamų rezultatų dažnis nevaldomas.
- **3 lygis, Standartizavimas:** Radiniai sverti pagal sunkumą, o CI vartuoja pagal naujus kritinius ir aukšto sunkumo radinius visoje organizacijoje.
- **4 lygis, Valdymas:** Klaidingų teigiamų rezultatų dažnis aktyviai derinamas, paveldėtas užsakymų sąrašas turi dokumentuotą, tempą nustatantį taisymo planą, o atsisakymai matomi ir dokumentuoti.
- **5 lygis, Orkestravimas:** Statinės analizės radiniai, sudėtingumo duomenys ir karštųjų taškų duomenys įprastai palyginami investicijoms prioritetizuoti, o organizacija gali nurodyti konkrečius, išmatuojamus defektų ar saugumo pagerėjimus, atsektus iki programos.

## Idėjos diskusijai

1. Kokia yra mūsų dabartinė sunkumu pasverta tendencija ir ar ji gerėja, ar blogėja?
2. Kokio dydžio yra mūsų paveldėtas radinių užsakymų sąrašas ir ar turime sąmoningą planą jam mažinti?
3. Koks yra mūsų numatomas klaidingų teigiamų rezultatų dažnis triukšmingiausiai radinių kategorijai?
4. Ar mūsų komandos inžinieriai šiuo metu pasitiki mūsų statinės analizės išvestimi, ar ją ignoruoja?
5. Kur statinės analizės radiniai konverguoja su sudėtingumo ar karštųjų taškų duomenimis mūsų kodo bazėje?

## Pagrindinės išvados

- Sekite **sunkumu pasvertą tendenciją**, o ne neapdorotą radinių skaičių, kuris sulieja trivialias ir sunkias problemas.
- Vartuokite CI pagal **naujus įvestus radinius**, o ne visą istorinį užsakymų sąrašą, kad užkirstumėte kelią regresijai nereikalaudami nepraktiško, viskas iš karto taisymo.
- Aktyviai valdykite **klaidingų teigiamų rezultatų dažnį**; nevaldomas triukšmas griauna pasitikėjimą įrankiu ir veda prie radinių ignoravimo iš esmės.
- Traktuokite radinius kaip **paskatą žmogaus peržiūrai**, su matomais, dokumentuotais atsisakymais, o ne automatinį verdiktą ar tylų slopinimą.
- Palyginkite statinę analizę su **sudėtingumo ir karštųjų taškų duomenimis** (4.1, 4.3 temos), kad gautumėte konverguojančius, stipresnius prioritetizavimo įrodymus.

## Šaltiniai ir papildoma literatūra

- *Static Program Analysis*, autoriai Anders Møller ir Michael I. Schwartzbach (statinės analizės metodų teoriniai ir praktiniai pagrindai).
- OWASP rekomendacijos dėl statinio programų saugumo testavimo (SAST), platesnių OWASP Foundation išteklių apie saugios programinės įrangos kūrimo praktikas dalis.
- *Refactoring: Improving the Design of Existing Code*, autorius Martin Fowler (kodo kvapų katalogas, kuriuo remiasi didelė dalis statinės analizės įrankių).
- *Working Effectively with Legacy Code*, autorius Michael Feathers (kokybės problemų paveldėto užsakymų sąrašo valdymas nusistovėjusioje kodo bazėje).
