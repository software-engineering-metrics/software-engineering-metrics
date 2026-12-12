# 2.5 Srauto efektyvumas ir nebaigtas darbas

## Apžvalga ir motyvacija

**Srauto efektyvumas** (angl. flow efficiency) yra aktyvaus laiko ir viso laiko santykis darbo vienetui: jei pakeitimas dešimt valandų aktyviai koduojamas, peržiūrimas ir testuojamas, bet iš viso devyniasdešimt valandų bevykdo be darbo eilėse per visą savo kelionę, srauto efektyvumas yra 10 %. Dauguma programinės įrangos pristatymo konvejerių, išmatuotų sąžiningai, patenka kažkur tarp 10 % ir 25 % srauto efektyvumo, o tai stebina žmones, tikinčius, kad dominuos pastangos. Dominuojanti kaina daugumoje pristatymo sistemų yra ne tai, kiek ilgai darbas užtrunka atlikti, o tai, kiek ilgai darbas laukia, kol bus pradėtas.

**[Nebaigtas darbas](https://en.wikipedia.org/wiki/Work_in_process)** (angl. work in process, WIP) yra elementų, aktyviai dirbamų bet kuriuo vienu metu komandoje ar sistemoje, skaičius, tas pats dydis, kurį 2.4 tema vadina „srauto apkrova“. Priešinga intuicijai išvada, kuria grindžiama ši tema, paremta dešimtmečiais operacijų valdymo tyrimų ir suformalizuota programinės įrangos pristatymui per kanban ir eilių teoriją, yra ta, kad WIP ribojimas paprastai *padidina* pralaidumą, o ne jį sumažina, nes mažiau darbo vienu metu reiškia mažiau konteksto perjungimo, trumpesnes eiles ir greitesnį kiekvieno elemento užbaigimą, nors atrodo, kad mažiau darbo vienu metu turėtų sukurti mažiau bendros išvesties.

Didelėms komandoms srauto efektyvumo supratimas pergalvoja beveik kiekvieną pristatymo problemą iš „žmonėms reikia dirbti greičiau“ į „darbui reikia mažiau laukti“. Tas pergalvojimas svarbus, nes pirmoji formuluotė kviečia spausti individus, būtent tą spąstą, nuo kurio 2.6 tema įspėja, o antroji kviečia tirti eilių struktūrą, peržiūros pajėgumus ir tai, kiek darbo pradedama vienu metu, kur dažniausiai ir gyvena tikras, tvarus pagerinimas. Įmonių organizacijos, žongliruojančios daugeliu lygiagrečių iniciatyvų per bendras komandas, ypač linkusios į didelį WIP ir mažą srauto efektyvumą, nes naujo darbo pradėjimas visada atrodo kaip pažanga, net kai tyliai lėtina viską, kas jau vyksta.

## Pagrindiniai principai

- **Laukimo laikas, o ne aktyvios pastangos, dominuoja daugumoje pristatymo konvejerių.** Srauto efektyvumas žemiau 25 % yra tipiškas, o ne sugedusios komandos ženklas.
- **Nebaigto darbo ribojimas paprastai padidina pralaidumą,** o ne jį sumažina, sumažindamas konteksto perjungimą ir sutrumpindamas eiles.
- **Naujo darbo pradėjimas atrodo kaip pažanga; darbo baigimas yra tai, kas iš tikrųjų teikia vertę.** Tai nėra tas pats, ir organizacijos reguliariai juos painioja.
- **Didelis WIP dažnai nematomas, kol neišmatuotas.** Komanda gali žongliruoti gerokai daugiau lygiagretaus darbo, nei kuris nors individas supranta.
- **Tai yra sistemos lygio, o ne individuali metrika.** WIP ribų taikymas individams bausti klaidingai supranta visą technikos esmę.

## Rekomendacijos

### Išmatuokite srauto efektyvumą, prieš darydami prielaidą, kad pastangos yra kliūtis

Apskaičiuokite aktyvaus laiko ir viso praėjusio laiko santykį reprezentatyviam neseniai atliktų pakeitimų pavyzdžiui, naudodami 2.6 temos ciklo laiko etapų duomenis. Dauguma komandų, matuojančių tai pirmą kartą, nustemba, kokio žemo yra skaičius, ir tas nustebimas pats yra vertingas: jis nukreipia dėmesį nuo „dirbk sunkiau“ link „mažink eiles“, kas beveik visada yra produktyvesnė svirtis.

### Nustatykite aiškią nebaigto darbo ribą ir vykdykite ją matomai

Apribokite elementų, kuriuos komanda ar individas gali turėti aktyviai vykdomus vienu metu, skaičių, matomai bendroje lentoje (fizinė ar skaitmeninė kanban lenta yra klasikinis įgyvendinimas). Kai riba pasiekta, komandos kitas veiksmas yra padėti užbaigti tai, kas jau vykdoma, o ne pradėti kažką naujo. Ši viena praktika, pasiskolinta iš liesosios gamybos ir suformalizuota kanban, yra viena nuosekliausiai veiksmingų srauto pagerinimų, prieinamų programinės įrangos komandai, ir ji kainuoja beveik nieką įgyvendinti.

### Traktuokite WIP ribą kaip sistemos apribojimą, o ne individualią kvotą

WIP riba reguliuoja, kiek darbo *sistema* (komanda, bendra peržiūros eilė, bendra aplinka) turi vykdomo vienu metu, o ne kiek bet kuriam vienam asmeniui leidžiama liesti. Ribos taikymas kaip individualios veiklos kvotos, „galite turėti atvirus tik du bilietus“, klaidingai pritaiko techniką ir rizikuoja būtent tuo individualaus lygio manipuliavimu, nuo kurio ši knyga įspėja visur. Riba egzistuoja saugoti srautą per visą sistemą, o jos vykdymas turėtų būti komandos norma, o ne asmeninė riba.

### Tirkite, kodėl darbas stovi be veiksmo, o ne tik kiek ilgai

Kai srauto efektyvumo analizė atskleidžia ilgus laukimo laikus, klauskite konkrečiai kodėl: ar darbas laukia, nes peržiūrėtojas nepasiekiamas, nes bendra testavimo aplinka užsakyta, nes kitos komandos priklausomybė dar neatkeliavo. Kiekviena iš šių turi skirtingą sprendimą. Bendra direktyva „mažinti laukimo laiką“ be šio konkretaus tyrimo paprastai sukuria bendrus, neveiksmingus atsakymus.

### Stebėkite, ar WIP nepradeda augti iš naujo po pradinio pagerėjimo

Komandos, sėkmingai priėmusios WIP ribą, dažnai mato, kaip ji laikui bėgant nyksta, grįžtant spaudimui pradėti naujas iniciatyvas, „tik šį kartą, mums reikia pradėti ir šį skubų dalyką“. Traktuokite kiekvieną WIP ribos išimtį kaip sąmoningą, matomą sprendimą su nurodyta priežastimi, o ne tylų, rutininį perrašymą, kad ribos disciplina tyliai neatsitrauktų į savo pradinę būseną.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokios WIP ribos | Atrodo lankstu; jokios trinties pradedant naują darbą | Konteksto perjungimas ir eilės tyliai lėtina viską |
| Komandos lygio WIP riba | Išmatuojamai pagerina pralaidumą ir srauto efektyvumą | Reikalauja disciplinos vykdyti, ypač spaudžiant terminams |
| Individualaus lygio WIP kvota | Paprasta suformuluoti | Klaidingai pritaiko techniką; rizikuoja individualiu manipuliavimu |
| Griežta, nelanksti WIP riba | Maksimali srauto efektyvumo nauda | Gali jaustis standi tikrai skubiose, išskirtinėse situacijose |

Pagrindinė įtampa yra **lankstumas prieš srautą**. Naujo darbo pradėjimas, kai tik atrodo skubu, jaučiasi reaktyvus, bet srauto efektyvumo ir WIP tyrimai nuosekliai rodo, kad šis lankstumas kainuoja galimybę ką nors greitai užbaigti, nes daugiau lygiagretaus darbo reiškia ilgesnes eiles ir daugiau konteksto perjungimo viskam, kas jau vykdoma. Išspręskite įtampą priimdami komandos lygio WIP ribą kaip numatytąją, su sąmoningu, matomu ir retu išimčių procesu tikroms avarijoms, o ne nei griežtą, be išimčių taisyklę, nei neribotą, lankstų visiems prieinamą variantą.

## Klausimai aptarti su komanda

1. **Koks yra mūsų faktinis srauto efektyvumas, išmatuotas iš tikrų ciklo laiko duomenų, ir ar tas skaičius mus stebina?** Dauguma komandų niekada to nėra apskaičiavusios ir mano, kad jis daug didesnis, nei pasirodo. Paimkite neseniai atliktų pakeitimų pavyzdį ir sąžiningai apskaičiuokite santykį, prieš aptardami ką nors kita šioje temoje.

2. **Kiek nebaigto darbo mes iš tikrųjų turime dabar, per visą komandą, ir ar kas nors žinojo tą skaičių prieš suskaičiuojant?** Didelis WIP dažnai nematomas, kol neišmatuotas aiškiai, nes kiekvienas individas mato tik savo dalį. Suskaičiuokite viską, kas šiuo metu vykdoma, įskaitant darbą, kurio šiandien niekas aktyviai nelieka.

3. **Jei priimtume WIP ribą, ką reikėtų pakeisti, kaip reaguojame į naują skubią užklausą?** Šis klausimas išryškina tikrąjį organizacinį įprotį, refleksinį naujo darbo pradėjimą, kurį WIP riba skirta pertraukti, ir verta tai aptarti prieš, o ne po bandymo vykdyti ribą.

4. **Kai darbas stovi be veiksmo mūsų konvejeryje, kokia konkreti priežastis ir ar kiekvieną kartą ta pati?** Bendras pojūtis, kad „viskas laukia“, yra mažiau naudingas nei konkreti, pasikartojanti priežastis: nepasiekiamas peržiūrėtojas, užsakyta bendra aplinka, tarpkomandinė priklausomybė. Įvardykite faktinį modelį iš tikrų neseniai atvejų.

5. **Ar kada nors priėmėme WIP ribą ir tada stebėjome, kaip ji tyliai nyksta per išimtis?** Tai nepaprastai dažna ir verta sąžiningai aptarti: koks spaudimas sukėlė pirmąją išimtį ir ar išimtys tapo nauja norma, niekam sąmoningai to nenusprendus.

6. **Ar WIP riba mūsų kontekste turėtų būti taikoma individo, komandos ar bendro ištekliaus (pavyzdžiui, peržiūros eilės ar testavimo aplinkos) lygiu?** Skirtingos kliūtys reikalauja ribų skirtingais lygiais, o ribos taikymas netinkamu lygiu, individualios kvotos vietoj bendros eilės viršutinės ribos, gali klaidingai pritaikyti visą techniką.

## Sektorių perspektyva

**Startuolis.** Su nedaug žmonių WIP dažnai natūraliai mažas tiesiog todėl, kad nėra pakankamai inžinierių pradėti daug darbo vienu metu. Rizika yra priešinga: steigėjas ar vyresnysis inžinierius asmeniškai žongliruoja gerokai daugiau lygiagrečių iniciatyvų, nei supranta, o tai verta išmatuoti net be formalių kanban įrankių.

**Maža įmonė.** Paprastos matomos lentos, fizinės ar paprasto skaitmeninio įrankio, su aiškia stulpelio riba pakanka daugumai naudos gauti neinvestuojant į sudėtingus srauto metrikų įrankius. Pradėkite su dosnia riba ir palaipsniui ją griežtinkite, kai komanda priprato prie disciplinos.

**Didelė įmonė.** Didelis WIP čia ypač dažnas ir ypač brangus, nes daug lygiagrečių strateginių iniciatyvų konkuruoja dėl to paties bendro inžinerijos pajėgumo, o naujos pradėjimas visada atrodo kaip pažanga tam, kas jį rėmė. Padarykite WIP matomą portfelio, o ne tik komandos lygiu, kad vadovybė galėtų pamatyti dar vienos iniciatyvos pradėjimo kainą prieš užbaigiant dabartines.

**Valdžios sektorius.** Daugiametės programos dažnai sukaupia milžinišką numanomą WIP per daugelį darbo srautų, kiekvienas atskirai pagrįstas, be visos organizacijos matomumo bendram skaičiui. Portfelio lygio WIP matomumo įvedimas, net neformalus, dažnai yra vienas įtikinamiausių argumentų už darbo sekvenavimą, o ne visko vykdymą lygiagrečiai, nes didelio WIP srauto efektyvumo kaina matomai kaupiasi, kai jis išmatuotas.

## Pavyzdžiai

**Didelė įmonė.** Finansinių paslaugų bendrovės platformos komanda žongliravo aštuoniolika lygiagrečių iniciatyvų su tik dvylika inžinierių, WIP ir pajėgumų santykis, kurio niekas iš tikrųjų nebuvo apskaičiavęs, kol naujas inžinerijos direktorius nepaprašė jo tiesiogiai. Srauto efektyvumas per komandos darbą buvo išmatuotas žemiau 12 %. Komanda priėmė aiškią WIP ribą vienai aktyviai iniciatyvai dviem inžinieriams, sąmoningai sustabdydama kelias mažesnio prioriteto iniciatyvas, užuot toliau sklaidžiusi pajėgumus plonai. Pralaidumas, matuojamas kaip iš tikrųjų užbaigtos iniciatyvos per ketvirtį, per du ketvirčius daugiau nei padvigubėjo, nors komanda matomai „darė mažiau“ bet kuriuo momentu.

**Valdžios sektorius.** Nacionalinės infrastruktūros agentūros skaitmeninės transformacijos programa buvo sukaupusi daugiau nei keturiasdešimt lygiagrečių darbo srautų savo portfelyje, kiekvienas su savo rėmėju ir savo pagrindimu, be vieno bendro nebaigto darbo vaizdo. Programos lygio srauto efektyvumo peržiūra nustatė, kad medianinis darbo srautas praleido mažiau nei 15 % savo praėjusio laiko aktyviame vystyme, likusią laukdamas bendrų išteklių: mažos centrinės architektūros peržiūros komandos, bendros testavimo aplinkos ir tarpagentūrinio patvirtinimo. Programa įvedė aiškias portfelio lygio WIP ribas, sekvenuodama darbo srautus, o ne vykdydama visus keturiasdešimt lygiagrečiai, ir agentūros pačios sekimas parodė išmatuojamai greitesnį užbaigimą tiems darbo srautams, kurie liko aktyvūs, nors bendras vienu metu vykdomų skaičius smarkiai sumažėjo.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąmoningą srauto efektyvumo ir WIP valdymą yra priešinga intuicijai, bet gerai dokumentuota: pralaidumas paprastai auga, o ne krenta, kai organizacija daro mažiau vienu metu, nes mažiau konteksto perjungimo ir trumpesnės eilės reiškia, kad kiekvienas atskiras darbo vienetas užbaigiamas greičiau. Aukščiau pateiktas finansinių paslaugų pavyzdys, padvigubėjęs pralaidumas dėl sąmoningo lygiagretaus darbo mažinimo, yra dažnas modelis, kai organizacijos iš tikrųjų išmatuoja ir veikia pagal srauto efektyvumą, o ne daro prielaidą, kad daugiau lygiagretaus darbo visada reiškia daugiau pažangos.

Šios disciplinos priėmimo bendra kaina daugiausia organizacinė, o ne techninė: matoma lenta, sutarta WIP riba ir disciplina pasakyti ne naujo darbo pradėjimui, kai riba pasiekta. Tą discipliną sunkiau išlaikyti nei priimti, todėl aukščiau pateikta rekomendacija „stebėkite, ar WIP nepradeda augti iš naujo“ yra tiek pat svarbi, kiek ir pats pradinis priėmimas.

## Antišablonai ir spąstai

- **Prielaida, kad aktyvios pastangos dominuoja pristatymo laike, nematuojant srauto efektyvumo:** paprastai klaidinga ir nukreipia tobulinimo pastangas į netinkamą svirtį.
- **WIP ribos taikymas kaip individualios kvotos, o ne sistemos apribojimo:** klaidingai pritaiko techniką ir rizikuoja individualiu manipuliavimu.
- **Refleksinis naujo darbo pradėjimas, nes jis atrodo kaip pažanga:** pagrindinis įprotis, kurį srauto efektyvumas ir WIP ribos skirti pertraukti.
- **WIP ribos išimčių tapimas rutininėmis ir nematomomis:** tyliai atstato discipliną į pradinę būseną, niekam to sąmoningai nenusprendus.
- **WIP matavimas tik komandos lygiu, praleidžiant portfelio lygio perkrovą:** dažna didelėse organizacijose, vykdančiose daug lygiagrečių strateginių iniciatyvų.
- **Žemo srauto efektyvumo skaičiaus traktavimas kaip blogos komandos ženklo:** tai tipiška daugumai pristatymo konvejerių ir yra tyrimo pradžios taškas, o ne nuosprendis.

## Brandos modelis

- **1 lygis, Pradinis:** Nebaigtas darbas nesekamas; komandos pradeda naują darbą refleksiškai be jokio bendros lygiagrečios apkrovos matomumo.
- **2 lygis, Plėtojimas:** Kai kurios komandos naudoja neformalią lentą, bet WIP ribos nevykdomos nuosekliai, o srauto efektyvumas niekada neapskaičiuojamas.
- **3 lygis, Standartizavimas:** Komandos turi aiškias, matomas WIP ribas sistemos lygiu, o srauto efektyvumas matuojamas periodiškai iš tikrų ciklo laiko duomenų.
- **4 lygis, Valdymas:** WIP ribos išimtys sekamos kaip sąmoningi, matomi sprendimai; srauto efektyvumas stebimas dėl erozijos laikui bėgant ir tiriamas, kai nukrenta.
- **5 lygis, Orkestravimas:** WIP matomas ir valdomas portfelio, o ne tik komandos lygiu, o organizacija gali nurodyti konkrečius pralaidumo pagerinimus, atsiradusius dėl sąmoningo lygiagretaus darbo mažinimo.

## Idėjos diskusijai

1. Koks yra mūsų faktinis srauto efektyvumas, sąžiningai apskaičiuotas iš tikrų duomenų?
2. Kiek nebaigto darbo šiuo metu turime, kurio niekas nebuvo suskaičiavęs iki šios diskusijos?
3. Kam turėtume pasakyti ne, kad galėtume vykdyti tikrą WIP ribą?
4. Kokia yra viena dažniausia priežastis, kodėl darbas stovi be veiksmo mūsų konvejeryje?
5. Kur mūsų organizacijoje portfelio lygio WIP nematomas ir tikriausiai per didelis?

## Pagrindinės išvados

- **Srauto efektyvumas**, aktyvaus laiko ir viso laiko santykis, tikrų pristatymo konvejerių paprastai yra mažesnis nei 25 %; laukimo laikas, o ne pastangos, dominuoja.
- **Nebaigto darbo ribojimas paprastai padidina pralaidumą**, o ne jį sumažina, sumažindamas konteksto perjungimą ir sutrumpindamas eiles.
- Taikykite **WIP ribą kaip sistemos apribojimą**, niekada ne kaip individualią kvotą.
- Tirkite **konkrečią priežastį**, kodėl darbas stovi be veiksmo, o ne duokite bendrą direktyvą „mažinti laukimo laiką“.
- Stebėkite, kad WIP ribos **nenyktų per rutinines išimtis**; traktuokite kiekvieną išimtį kaip sąmoningą, matomą sprendimą.
- 2.4 tema vadina šį dydį **srauto apkrova**, o 2.7 tema formalizuoja ryšį kaip Little dėsnį: nebaigtas darbas lygus atvykimo dažniui, padaugintam iš ciklo laiko, bet kuriai stabiliai eilei.

## Šaltiniai ir papildoma literatūra

- *The Principles of Product Development Flow*, autorius Donald G. Reinertsen (eilių teorija, partijos dydis ir WIP ribos produkto vystyme).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, autorius David J. Anderson (pagrindinis tekstas apie WIP ribas ir srautą programinės įrangos komandoms).
- *Actionable Agile Metrics for Predictability*, autorius Daniel S. Vacanti (srauto efektyvumo matavimas ir srautu grįstas prognozavimas).
- *The Goal*, autorius Eliyahu M. Goldratt (apribojimų teorija ir priešinga intuicijai vietinio užimtumo bei sistemos pralaidumo sąsaja).
