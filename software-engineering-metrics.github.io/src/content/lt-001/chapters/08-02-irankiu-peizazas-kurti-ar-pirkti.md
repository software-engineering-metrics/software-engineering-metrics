# 8.2 Įrankių peizažas: kurti ar pirkti

## Apžvalga ir motyvacija

Kiekviena šios knygos rekomendacijas įgyvendinanti organizacija galiausiai susiduria su praktiniu infrastruktūros sprendimu: kurti metrikų įrankius viduje, pirkti komercinę inžinerijos analitikos platformą ar, dažniausiai praktikoje, kažkokį abiejų derinį. Ši tema traktuoja tą sprendimą tokiu pat griežtumu, kokį 5.5 tema taiko bet kuriai kitai inžinerijos investicijai: sąžininga sąnaudų ir naudos analizė, specifinė jūsų organizacijos mastui, esamiems duomenų šaltiniams ir konkrečioms šios knygos metrikoms, kurias iš tikrųjų ketinate sekti, o ne numatytas atsakymas, vienodai taikomas nepaisant konteksto.

Komercinių inžinerijos analitikos įrankių rinka reikšmingai subrendo, ir daug platformų dabar siūlo solidų, daugiausia automatizuotą DORA metrikų (2 dalis), sujungimo užklausų ir peržiūros duomenų (2.9 tema) ir, vis dažniau, kūrėjų patirties apklausų infrastruktūros (3.7 tema) instrumentavimą. Šis brandumas daugeliui organizacijų pakeitė skaičiavimą link bent pagrindinio sluoksnio pirkimo, bet jis nepašalino kūrimo varianto tikrų pranašumų konkretiems, pritaikytiems poreikiams, ypač aplink rezultatų telemetriją, kuri, kaip tvirtina 7.4 tema, dabar yra būtinas metrikų programos centras, ir kuri dažnai yra mažiausiai standartizuota, labiausiai organizacijai specifinė šioje knygoje aprėpta matavimo kategorija.

Didelėms komandoms šis sprendimas turi realias, nuolatines biudžeto ir inžinerinio pajėgumo pasekmes. Įmonių organizacijoms dažnai reikia integruoti metrikų įrankius per tikrai heterogenišką paveldėtų ir modernių sistemų peizažą, o tai reikšmingai formuoja kūrimo ar pirkimo skaičiavimą; valdžios organizacijos dažnai susiduria su pirkimo apribojimais ir duomenų suvereniteto ar saugumo reikalavimais, kurie esmingai veikia, kurie komerciniai variantai apskritai įmanomi, kartais palenkdami sprendimą link kūrimo ar link konkrečių, patikrintų tiekėjų nepaisant to, ką siūlytų vien grynoji sąnaudų ir naudos analizė.

## Pagrindiniai principai

- **Tai retai sprendimas „viskas arba nieko“.** Daugelis brandžių metrikų programų derina pirktus įrankius gerai standartizuotoms metrikoms su sukurtais įrankiais organizacijai specifinei rezultatų telemetrijai.
- **Pirkite gerai standartizuotoms, plačiai reikalingoms metrikoms; kurkite tikrai organizacijai specifinėms.** DORA metrikos ir sujungimo užklausų analitika yra masinės prekės teritorija; jūsų konkreti verslo rezultatų koreliacija (5.3 tema) paprastai ne.
- **Duomenų nuosavybė ir perkeliamumas svarbūs tiek pat, kiek funkcijų palyginimas.** Įrankis, užrakinantis jūsų metrikų duomenis, yra ilgalaikė rizika, o ne tik nepatogumas.
- **Integravimo kaina dažnai nuvertinama** kurti ar pirkti analizėje, abiem variantams.
- **Pirkimo, saugumo ir duomenų suvereniteto apribojimai gali nustelbti grynąjį sąnaudų ir naudos skaičiavimą**, ypač valdžios organizacijoms.

## Rekomendacijos

### Pirkite masinės prekės sluoksniui: DORA, peržiūros ir apklausų infrastruktūrai

Metrikų šeimoms su brandžiais, plačiai prieinamais komerciniais įrankiais, DORA metrikų instrumentavimui (2 dalis), sujungimo užklausų ir kodo peržiūros analitikai (2.9 tema) ir kūrėjų patirties apklausų platformoms (3.7 tema), pirkimas paprastai yra geresnis ekonominis pasirinkimas daugeliui organizacijų žemiau tam tikro masto, nes lygiavertės infrastruktūros kūrimas dubliuoja inžinerines pastangas, į kurias daug tiekėjų jau intensyviai investavo, su ribotu tikru diferencijavimu, prieinamu kuriant savo versiją.

### Kurkite tikrai organizacijai specifinei rezultatų telemetrijai

Rezultatų metrikoms, kurias 7.4 tema tvirtina turėtų būti jūsų metrikų programos svorio centras, verslo rezultatų koreliacijai (5.3 tema), funkcijų priėmimui, susietam su jūsų konkrečiu produktu (5.2 tema), vieneto ekonomikai, susietai su jūsų konkrečia kainų struktūra (5.4 tema), komerciniai įrankiai yra gerokai mažiau standartizuoti ir dažnai negali užfiksuoti jūsų organizacijos konkrečios verslo logikos ir duomenų modelio be plačios, brangios pritaikymo, kuris gali galiausiai kainuoti daugiau nei lygiavertės galimybės kūrimas viduje su visiška rezultato kontrole.

### Įvertinkite duomenų nuosavybę ir perkeliamumą prieš įsipareigodami tiekėjui

Prieš pasirašydami komercinę sutartį, patvirtinkite, kad galite eksportuoti visus savo istorinius metrikų duomenis naudojamu, standartiniu formatu, ir supraskite, kas nutinka tiems duomenims ir jų istorijai, jei keičiate tiekėją ar nutraukiate paslaugą. Tiekėjo santykiai, kuriuos sunku nutraukti dėl duomenų [užrakinimo](https://en.wikipedia.org/wiki/Vendor_lock-in), yra ilgalaikė organizacinė rizika, o ne tik nepatogumas, ir šis vertinimas nusipelno tokio pat rimtumo kaip bet kuris kitas reikšmingas, kelerių metų infrastruktūros įsipareigojimas.

### Realistiškai planuokite integravimo kainą abiejose sprendimo pusėse

Nesvarbu, ar kuriate, ar perkate, integravimo kaina, įrankio sujungimas su jūsų faktine versijų kontrole, CI/CD, incidentų sekimu ir verslo sistemomis, dažnai nuvertinama pradiniame planavime abiem keliais. Aiškiai numatykite šias integravimo pastangas kaip atskirą, reikšmingą eilutę savo kurti ar pirkti analizėje, o ne darykite prielaidą, kad komercinis įrankis veiks iš karto su minimaliu nustatymu, ar kad namuose sukurto sprendimo integravimo kaina yra nedidelis priedas prie jo kūrimo kainos.

### Aiškiai ir anksti atsižvelkite į pirkimo, saugumo ir suvereniteto apribojimus

Valdžios ir reguliuojamoms įmonių organizacijoms duomenų suvereniteto reikalavimai, saugumo sertifikavimo poreikiai ir pirkimo procesai gali esmingai susiaurinti ar pašalinti tam tikrus komercinius variantus nepaisant jų funkcijų kokybės, kartais palenkdami sprendimą link kūrimo ar link mažesnio konkrečiai patikrintų tiekėjų rinkinio. Nustatykite šiuos apribojimus aiškiai ir anksti vertinimo procese, o ne atraskite juos tik po to, kai daug vertinimo pastangų jau buvo įdėta į variantą, kuris pasirodo neįmanomas priežastimis, nesusijusiomis su jo faktiniu gebėjimu.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Pirkti komercinius įrankius | Greita diegti, brandus funkcijų rinkinys, tiekėjo prižiūrimas | Mažiau pritaikomas organizacijai specifinėms rezultatų metrikoms; galimas užrakinimas |
| Kurti vidinius įrankius | Visiškai pritaikyta, visiška duomenų nuosavybė ir kontrolė | Reikšminga, nuolatinė inžinerijos investicija; dubliuoja pastangas masinės prekės metrikoms |
| Hibridas: pirkti masinės prekės sluoksnį, kurti rezultatų sluoksnį | Subalansuoja kainos efektyvumą su tikru pritaikymu ten, kur tai svarbiausia | Reikalauja integravimo darbo, kad pirkti ir sukurti komponentai susijungtų darniai |
| Pirkti viską, įskaitant rezultatų telemetriją, per plačią tiekėjo pritaikymą | Vienas tiekėjo santykis, potencialiai paprastesnis pirkimas | Gali tapti tokia pat brangi kaip kūrimas, su mažesne galutine rezultato kontrole |

Pagrindinė įtampa yra **pritaikymo poreikis prieš kūrimo kainą**. Metrikos, kurioms labiausiai naudingas pritaikymas, rezultatų telemetrija, susieta konkrečiai su jūsų verslu, taip pat yra brangiausios gerai sukurti; metrikos, kurias pigiausia nupirkti, DORA ir peržiūros analitika, taip pat yra tos, kur tikras pritaikymas svarbiausias mažiausiai. Išspręskite įtampą suderindami sprendimą su šiuo modeliu tiesiogiai: pirkite ten, kur standartizacija jums tarnauja gerai, kurkite ten, kur jūsų konkretus kontekstas to tikrai reikalauja, ir realistiškai planuokite integravimo kainą abiejose to padalijimo pusėse.

## Klausimai aptarti su komanda

1. **Kiekvienai šioje knygoje aprėptai metrikų šeimai, ar mums tikrai būtų naudingas pritaikymas, ar standartizuotas komercinis įrankis mums tarnautų lygiai taip pat gerai?** Aiškiai peržiūrėkite 2–6 dalis ir surūšiuokite kiekvieną metrikų šeimą į pirkti ar kurti stulpelį pagal šį konkretų testą.

2. **Ar įvertinome savo dabartinio ar būsimo tiekėjo duomenų eksporto ir perkeliamumo galimybes, ar darome prielaidą, kad galėtume lengvai išeiti, jei reikėtų?** Patikrinkite tai tiesiogiai, o ne darykite prielaidą; duomenų užrakinimas dažnai atrandamas tik kai organizacija iš tikrųjų bando pereiti.

3. **Ar mūsų pradinė kurti ar pirkti analizė realistiškai įskaičiavo integravimo kainą, ar ji daugiausia sutelkė dėmesį į licencijų mokesčius prieš kūrimo valandas?** Grįžkite prie neseno įrankių sprendimo ir patikrinkite, ar integravimo kaina buvo tikrai įvertinta, ar reikšmingai nuvertinta.

4. **Ar susiduriame su pirkimo, saugumo ar duomenų suvereniteto apribojimais, kurie pašalintų tam tikrus komercinius variantus nepaisant jų funkcijų kokybės?** Nustatykite šiuos apribojimus aiškiai prieš, o ne po to, kai investuojate daug vertinimo pastangų į variantus, kurie gali pasirodyti neįmanomi.

5. **Ar mūsų dabartinis įrankių peizažas yra sąmoningas hibridas, suderinantis kūrimą ir pirkimą ten, kur kiekvienas turi prasmę, ar jis susikaupė per ad hoc, atskirai pagrįstus sprendimus laikui bėgant?** Būkite sąžiningi dėl to, kuris modelis iš tikrųjų apibūdina jūsų dabartinę padėtį.

6. **Kiek mums kainuotų, pastangomis ir rizika, šiandien pakeisti savo dabartinį metrikų įrankių tiekėją, jei reikėtų?** Šis konkretus klausimas patikrina jūsų faktinę dabartinę ekspoziciją duomenų užrakinimo rizikai, už to, ką nominaliai žada tiekėjo sutarties sąlygos.

## Sektorių perspektyva

**Startuolis.** Pagal numatytuosius nustatymus pirkite masinės prekės įrankius tokiu mastu; pritaikytos metrikų infrastruktūros kūrimas retai gerai panaudoja retą ankstyvą inžinerijos pajėgumą, kai egzistuoja brandūs, nebrangūs komerciniai variantai konkrečiai DORA ir peržiūros metrikoms. Rezervuokite bet kokias kūrimo pastangas vienai rezultatų metrikai (5.3 tema), kuri tiesiausiai atspindi jūsų produkto pagrindinę vertę.

**Maža įmonė.** Dauguma komercinių įrankių variantų pagrįstai gerai mažėja ir yra prieinamai įkainoti mažesnėms organizacijoms; masinės prekės sluoksnio pirkimas beveik visada yra teisingas pasirinkimas, o bet ko pritaikyto kūrimas retai pateisinamas, kol jūsų organizacija reikšmingai neišauga ir nesusiformuoja tikrai specifinių poreikių.

**Didelė įmonė.** Hibridinis požiūris, kurį rekomenduoja ši tema, čia užsitarnauja savo sudėtingumą: pirkite masinės prekės sluoksnį dideliu mastu (dažnai su reikšminga derybine galia palankioms sąlygoms), ir sąmoningai investuokite į organizacijai specifinio rezultatų telemetrijos sluoksnio kūrimą, nes jūsų verslo logikos ir duomenų modelio sudėtingumas tokiu mastu paprastai viršija tai, ką bendri komerciniai įrankiai gali priimti be plačios, brangios pritaikymo.

**Valdžios sektorius.** Pirkimo procesai, saugumo sertifikavimo reikalavimai ir duomenų suvereniteto apribojimai dažnai dominuoja šiame sprendime labiau, nei siūlytų grynas funkcijų ar kainos palyginimas. Įtraukite pirkimo ir saugumo suinteresuotuosius asmenis anksti vertinimo procese ir būkite pasirengę, kad kūrimo variantas čia bus tikrai patrauklesnis nei palyginamame privačiojo sektoriaus kontekste, būtent dėl šių apribojimų, o ne todėl, kad kūrimas iš prigimties geresnis.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovė iš pradžių bandė sukurti visiškai pritaikytą metrikų platformą, aprėpiančią kiekvieną metrikų šeimą nuo 2 iki 6 dalies, kelerių metų pastangas, sunaudojusias reikšmingą inžinerinį pajėgumą ir vis tiek atsilikusias nuo brandžių komercinių pasiūlymų konkrečiai standartizuotoms DORA ir peržiūros metrikoms. Peržiūrėta strategija priėmė komercinę platformą šioms masinės prekės metrikoms, atlaisvindama vidinę platformos komandą susitelkti vien į verslo rezultatų koreliacijos ir vieneto ekonomikos telemetrijos (5.3, 5.4 temos) kūrimą, tikrai specifinę bendrovės verslo modeliui, kurios joks komercinis įrankis nebūtų galėjęs pateikti iš karto. Šis hibridinis požiūris per vienerius metus pateikė pilnesnę, tikrai naudingesnę metrikų programą nei viską kuriantis požiūris pasiekė po dvejų.

**Valdžios sektorius.** Federalinės agentūros pradinis komercinių inžinerijos analitikos platformų vertinimas nustatė, kad nė vienas iš prieinamų tiekėjų negalėjo patenkinti agentūros duomenų suvereniteto reikalavimų, kurie įpareigojo, kad visi inžinerijos metrikų duomenys liktų konkrečiuose, sertifikuotuose valdžios duomenų centruose. Užuot visiškai atsisakiusi pirkimo varianto, agentūra nustatė mažesnį tiekėjų poaibį, siūlantį valdžios sertifikuotas, suverenaus debesies diegimo galimybes, už kuklią priemoką virš standartinės komercinės kainos, ir sėkmingai įdiegė hibridinę programą: pirkti įrankiai masinės prekės metrikų sluoksniui reikalaujamose suvereniteto ribose ir sukurti vidiniai įrankiai agentūros specifiniams piliečių rezultatų telemetrijos poreikiams, kurių nė vienas prieinamas komercinis tiekėjas nesprendė nepaisant suvereniteto aspektų.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąmoningą, hibridinę kurti ar pirkti strategiją yra išvengimas abiejų gedimo režimų, kuriuos iliustruoja šios temos pavyzdžiai: iššvaistytos, kelerių metų inžinerinės investicijos kuriant masinės prekės gebėjimą, kuris jau pigiai egzistuoja rinkoje, ir nusivylimo bei galiausiai pritaikymo kainos, verčiant tikrai organizacijai specifinį poreikį į netinkamą komercinį įrankį. Aukščiau pateiktas įmonės pavyzdys tai rodo konkrečiai: hibridinis požiūris pateikė daugiau tikros vertės per vienerius metus nei viską kuriantis požiūris per dvejus.

Bendra nuosavybės kaina bet kuriam keliui apima integravimo kainą, dažnai nuvertintą, ir, konkrečiai pirktiems įrankiams, nuolatinę galimo tiekėjo užrakinimo rizikos kainą, nebent duomenų perkeliamumas patvirtintas ir sutartimi apsaugotas iš anksto. Realistiškas abiejų planavimas, užuot sutelkus dėmesį vien į licencijų mokesčius ar kūrimo valandas, duoda gerokai tikslesnį bendros kainos vaizdą bet kuriam variantui.

## Antišablonai ir spąstai

- **Pritaikytų įrankių kūrimas gerai standartizuotoms, masinės prekės metrikoms:** dubliuoja inžinerines pastangas, į kurias daug tiekėjų jau intensyviai investavo.
- **Komercinių įrankių pirkimas tikrai organizacijai specifinei rezultatų telemetrijai be pirminės tinkamumo patikros:** rizikuoja brangiu, netinkamu pritaikymu ar nepatenkintu poreikiu.
- **Jokio duomenų eksporto ir perkeliamumo vertinimo prieš įsipareigojant tiekėjui:** rizikuoja ilgalaikiu, brangiu užrakinimu, atrandamu tik bandant išeiti.
- **Integravimo kainos nuvertinimas bet kurioje sprendimo pusėje:** duoda netikslų bendros kainos palyginimą ir nerealius terminus.
- **Pirkimo, saugumo ar suvereniteto apribojimų ignoravimas iki vėlyvo vertinimo proceso etapo:** švaisto vertinimo pastangas variantams, kurie pasirodo neįmanomi dėl priežasčių, nesusijusių su gebėjimu.
- **Šio sprendimo traktavimas kaip vieno, „viskas arba nieko“ sprendimo:** praleidžia hibridinį požiūrį, geriausiai atitinkantį daugumos organizacijų faktinius, mišrius poreikius.

## Brandos modelis

- **1 lygis, Pradinis:** Įrankių sprendimai priimami ad hoc, be sąmoningos kurti ar pirkti analizės ar duomenų perkeliamumo svarstymo.
- **2 lygis, Plėtojimas:** Vyksta tam tikra analizė, bet integravimo kaina rutiniškai nuvertinama, o hibridinis požiūris nesvarstomas sąmoningai.
- **3 lygis, Standartizavimas:** Sąmoninga, hibridinė kurti ar pirkti strategija nuosekliai suderina masinės prekės metrikas su pirktais įrankiais, o organizacijai specifinę rezultatų telemetriją su sukurtais įrankiais.
- **4 lygis, Valdymas:** Duomenų perkeliamumas patvirtintas ir apsaugotas sutartimi visiems pirktiems įrankiams, o pirkimo, saugumo ir suvereniteto apribojimai įskaičiuojami aiškiai ir anksti.
- **5 lygis, Orkestravimas:** Organizacijos įrankių peizažas atspindi brandžią, sąmoningą hibridinę strategiją, reguliariai peržiūrimą kintant komerciniams pasiūlymams ir organizaciniams poreikiams, su įrodyta verte iš pirktų ir sukurtų komponentų.

## Idėjos diskusijai

1. Kurioms mūsų dabartinėms metrikoms labiausiai naudingas pritaikymas, kurio šiuo metu negauname?
2. Ar patvirtinome, kad galėtume eksportuoti visus savo istorinius metrikų duomenis, jei reikėtų pakeisti tiekėją?
3. Ar mūsų paskutinis įrankių sprendimas realistiškai įskaičiavo integravimo kainą?
4. Kokį pirkimo, saugumo ar suvereniteto apribojimą galime nuvertinti?
5. Kaip atrodytų sąmoninga hibridinė strategija mūsų konkrečiam metrikų rinkiniui?

## Pagrindinės išvados

- Tai retai „viskas arba nieko“; daugelis brandžių programų **derina pirktus įrankius masinės prekės metrikoms su sukurtais įrankiais organizacijai specifinei rezultatų telemetrijai**.
- **Pirkite standartizuotoms metrikoms** (DORA, peržiūros analitika, apklausų infrastruktūra); **kurkite tikrai organizacijai specifiniam** rezultatų matavimui.
- Įvertinkite **duomenų nuosavybę ir perkeliamumą** prieš įsipareigodami tiekėjui; užrakinimas yra ilgalaikė rizika, o ne tik nepatogumas.
- **Realistiškai planuokite integravimo kainą** abiejose sprendimo pusėse; ji dažnai nuvertinama.
- **Pirkimo, saugumo ir suvereniteto apribojimai** gali nustelbti grynąjį sąnaudų ir naudos skaičiavimą, ypač valdžios organizacijoms.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (metrikų šeimos, kurioms taikoma šios temos kurti ar pirkti analizė).
- *Cloud FinOps*, autoriai J.R. Storment ir Mike Fuller (kainos analizės principai, taikomi įrankių investicijų sprendimams).
- FinOps Foundation FinOps sistema, [finops.org](https://www.finops.org/) (praktikų rekomendacijos, kaip vertinti ir valdyti debesų ir SaaS įrankių kainas).
- JAV federalinės rizikos ir autorizacijos valdymo programos (FedRAMP) dokumentacija: autoritetingos rekomendacijos dėl valdžios debesų įrankių saugumo ir suvereniteto reikalavimų.
