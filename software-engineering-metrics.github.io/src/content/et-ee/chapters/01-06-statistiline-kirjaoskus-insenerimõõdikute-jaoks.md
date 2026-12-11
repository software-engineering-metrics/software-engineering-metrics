# 1.6 Statistiline kirjaoskus insenerimõõdikute jaoks

## Ülevaade ja motivatsioon

Mõõdikuprogrammi hästi juhtimiseks pole vaja statistikakraadi, kuid tuleb vältida väikest hulka konkreetseid, levinud vigu, mis muudavad muidu hästi juhitud ja instrumenteeritud mõõdikud lausa eksitavaks. Meeskond võib teha kõik õigesti, nimetada selge otsuse, vältida Goodharti seadust, kaaluda tulemuste poole, juhtida omandust, instrumenteerida usaldusväärselt, ja ikkagi vale järelduse teha, sest luges keskmist seal, kus vaja oli protsentiili, pidas müra trendiks või langes põhjuseks riietatud kokkusattumuse õnge. See teema on minimaalne statistiline otsustusvõime, mida raamat eeldab iga hilisema teema lugejalt juba olevat.

Põhiprobleem on, et insenerimõõdikud on formaalse statistika mõõdupuu järgi tavaliselt mürarikkad, kallutatud ja väikese valimiga. Ühe meeskonna nädalane juurutuste arv ei ole sile kellukakõver; see on käputäis andmepunkte aeg-ajalt suurte erinditega (suur väljalase, intsidendist ajendatud tagasipööramiste laine). Suurtele korrektsetele andmestikele ehitatud naiivsed intuitsioonid annavad sellist tüüpi andmetele rakendatuna korrapäraselt enesekindlaid ja valesid järeldusi. Õppida märkama, millal number on usaldamiseks liiga mürarikas, millal keskmine valetab ja millal kaks koos liikuvat asja ei ütle midagi põhjuslikkuse kohta, pole valikuline rangus, vaid see, mis eristab mõõdikuprogrammi, mis õpetab organisatsioonile midagi tõest, sellisest, mis õpetab midagi usutavalt kõlavat ja valet.

Ettevõtte ja valitsuse mahus statistilised vead kuhjuvad, sest juhtkonna poolt kord omaks võetud eksitavat järeldust asutakse paljudes meeskondades ellu viima, enne kui keegi mõtleb alusanalüüsi uuesti uurida. Statistiliselt naiivne võrdlus kahe divisjoni vahel või suure reorganisatsiooni eel ja järel võib aastateks kujundada ressursiotsuseid mitte millegi muu kui müra või segava teguri põhjal, mida keegi ei kontrollinud. See teema on selle rikke ebatõenäolisemaks tegemiseks.

## Põhiprintsiibid

- **Mediaan või protsentiil ütleb tavaliselt rohkem kui keskmine.** Insenerandmed on korrapäraselt kallutatud erinditest, mille keskmine neelab ja protsentiil mitte.
- **Väikesed valimid annavad mürarikkaid numbreid.** Käputäiest sündmustest arvutatud protsent kõigub metsikult põhjustel, millel pole tegelike muutustega midagi pistmist.
- **Regressioon keskmise poole petab inimesi pidevalt.** Ebatavaliselt hea või halb näit kipub järgnema tavalisemaks, sekkumisega või ilma.
- **Korrelatsioon pole põhjuslikkus ja segavaid muutujaid on kõikjal.** Kaks koos liikuvat mõõdikut võivad jagada peidetud kolmandat põhjust, mitte üks teist juhtida.
- **[Kontrollkaart](https://en.wikipedia.org/wiki/Control_chart) on parem kui üksik enne-ja-pärast võrdlus.** Alles tavalise varieeruvuse vahemiku nägemine laseb tegelikku nihet mürast eristada.

## Soovitused

### Kasutage kallutatud andmete puhul vaikimisi mediaane ja protsentiile

Insenerimõõtude ajapõhised näitajad, täitmisaeg, intsidendist taastumise aeg, vastuseviivitus, on peaaegu alati paremale kallutatud: enamik väärtusi koguneb madalale ja aeg-ajalt on suurte erindite pikk saba. Sellest sabast tõmmatud keskmine võib maalida pildi, millele ükski tüüpiline juhtum tegelikult ei sarnane. Esitage **mediaan** (keskmine väärtus, millest pooled vaatlused on kõrgemal ja pooled madalamal) koos **90.** või **95. protsentiiliga** (väärtus, millest allapoole jääb 90% või 95% vaatlustest), mis koos näitavad nii tüüpilist juhtumit kui meeskonna tegelikult kogetud halvima juhu saba. Sõsarraamatu `software-engineering-guide` KPI teema ja iga selle raamatu 2. osa tarne mõõdiku teema eeldavad seda harjumust läbivalt.

### Teadke, millal valim on usaldamiseks liiga väike

Aeglasel nädalal kolmest juurutusest arvutatud muudatuste ebaõnnestumise määr pole tähendusrikas signaal; üks rike nihutab protsendi üleöö 0%-lt 33%-le põhjustel, millel võib mitte olla pistmist aluseks oleva riskiga. Enne protsendipõhisele mõõdikule reageerimist kontrollige aluseks olevat arvu. Praktilise rusikareeglina käsitlege vähem kui ligikaudu kahekümnest kuni kolmekümnest alussündmusest arvutatud määra mürarikkana, mis vajab järelduseks pikemat vaatlusakent, ja öelge seda armatuurlaual selgelt, selle asemel et esitada muutlik väikese valimi protsent sama kindlusega kui stabiilne suure valimi oma.

### Jälgige regressiooni keskmise poole, enne kui sekkumist kiidate

Kui meeskonna halvimale intsidentide nädalale järgneb juhtkonna tähelepanu ja hilisem paranemine, on ahvatlev kiita sekkumist. Sageli oleks osa paranemisest toimunud niikuinii, sest ebatavaliselt äärmuslik näit kipub puhtalt statistilise artefaktina järgnema tüüpilisemale, nähtus, mida nimetatakse **regressiooniks keskmise poole**. Kaitske end selle vastu, võrreldes pikema ajaloolise baasiga, mitte tähelepanu käivitanud üksiku äärmusliku andmepunktiga, ja olles sobivalt tagasihoidlik selles, kui suur osa täheldatud paranemisest omistada konkreetsele teole.

### Otsige segavaid muutujaid, enne kui väidate, et mõõdik põhjustas tulemuse

Kui kaks mõõdikut liiguvad koos, näiteks juurutussagedus kasvab koos kliendirahuloluga, pange vastu refleksile väita, et üks põhjustas teise, enne kui kaalute **segavat muutujat**: mõlemat juhtivat peidetud kolmandat tegurit. Uue funktsiooni turuletoomine võib sõltumatult tõsta nii juurutussagedust (rohkem järelparandusi) kui rahulolu (funktsioon ise), ilma et kahe mõõdiku vahel oleks üldse põhjuslikku seost. Enne korrelatsiooni esitamist põhjuslikkuse tõendina küsige aktiivselt, mis veel samal ajal muutus ja võiks mõlemat liikumist seletada.

### Kasutage kontrollkaarti, mitte üksikut enne-ja-pärast pilti

**Kontrollkaart** joonistab mõõdiku aja jooksul koos selle tavalise varieeruvuse vahemikuga, tavaliselt vöönditena keskse keskmise ümber. See laseb eristada tõelist nihet, andmepunkti või püsivat jada väljaspool tavalist vahemikku, tavalisest mürast, mida üksik enne-ja-pärast võrdlus ei erista. Enne kui kuulutate „number paranes pärast muutust", joonistage piisavalt ajaloolisi andmeid, et näha tavalist varieeruvust, ja kontrollige, kas muudatusejärgne näit tõesti sellest väljapoole jääb.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Keskmised | Lihtsad, tuttavad, hõlpsasti arvutatavad | Kallutatud insenerandmetel erinditest moonutatud |
| Mediaanid ja protsentiilid | Erindikindlad, näitavad koos tüüpilist juhtu ja saba | Mitte-tehnilisele publikule pisut vähem tuttavad |
| Üksik enne-ja-pärast võrdlus | Kiire, intuitiivne, lihtne esitada | Haavatav regressioonile keskmise poole ja mürale |
| Kontrollkaardid ja pikemad baasid | Eristavad tegelikke nihkeid mürast usaldusväärselt | Nõuavad rohkem ajaloolisi andmeid ja mitte-tehnilisele publikule rohkem selgitust |

Keskne pinge on **lihtsus versus rangus**. Keskmisi ja üksikuid enne-ja-pärast võrdlusi on lihtsam arvutada ja selgitada, mis on täpselt põhjus, miks need juhuaruandluses valitsevad, kuid need on ka kaks tehnikat, mis kõige tõenäolisemalt annavad selle raamatu mõõdikute tekitatud mürarikaste kallutatud andmete puhul enesekindla ja vale järelduse. Lahendage pinge, kasutades vaikimisi rangemaid tehnikaid, mediaane, protsentiile ja kontrollkaarte, iga tegeliku tagajärjega otsuse puhul ning reserveerides lihtsamad tehnikad väikese panusega uurivateks pilguheitudeks, kus eksimine maksab vähe.

## Küsimused meeskonnaga arutamiseks

1. **Millised meie armatuurlaua plaadid näitavad keskmist seal, kus mediaan või protsentiil räägiks tõesema loo?** Ajapõhised insenerimõõdikud on peaaegu alati kallutatud ja keskmine kallutatud andmetel võib paista korras, samal ajal kui tüüpiline juht või halvima juhu saba räägib teist lugu. Auditeerige ajapõhiseid plaate just selle asenduse suhtes.

2. **Kui väike on meie protsendipõhiste mõõdikute aluseks olev valim ja kas käsitleme kümne sündmuse mõõdikut sama kindlusega kui tuhande oma?** Alusarvuta esitatud muutlik väikese valimi määr kutsub mürale üle reageerima. Kontrollige selle lünga suhtes muudatuste ebaõnnestumise määra ja sarnaseid protsendiplaate.

3. **Kas oleme kunagi kiitnud sekkumist paranemise eest, mille oleks niikuinii andnud regressioon keskmise poole?** See on üks lihtsamaid statistilisi vigu teha ja üks raskemaid tagantjärele märgata, sest sekkumine ja paranemine tõesti toimusid selles järjekorras. Vaadake hiljutist „me parandasime selle" lugu ja küsige ausalt, kas baasvõrdlus oli piisavalt pikk selle välistamiseks.

4. **Kus oleme eeldanud, et üks mõõdik põhjustas teise, kontrollimata segavat muutujat?** Kahe asja koos liikumine on tavaline; et üks põhjustab teist, on tugevam väide, mis vajab rohkem tõendeid. Valige korrelatsioon, millesse meeskond praegu usub, ja proovige nimetada usutavat segajat, mis seletaks selle ilma igasuguse põhjusliku seoseta.

5. **Kas meil on piisavalt ajaloolisi andmeid, et teada, milline näeb välja meie olulisimate mõõdikute tavaline varieeruvus, või võrdleme üksikuid punkte?** Ilma tavalise vahemiku tajuta paistab iga näit ärevana või rahustavana tuju, mitte tõendite järgi. Arutage, kas teie enim jälgitav mõõdik on kunagi kontrollkaardina, mitte üksiku numbrina joonistatud.

6. **Kuidas praegu edastame ebakindlust mitte-tehnilistele osapooltele ja kas meie armatuurlaud vihjab suuremale täpsusele, kui andmed toetavad?** Diagramm ilma tavalise varieeruvuse või valimi suuruse märketa võib panna juhtkonna mürale üle reageerima või sama sageli tegelikku signaali müraks pidama. Arutage, kuidas aruandlus saaks seda ausalt edastada, muutumata loetamatuks.

## Sektori vaade

**Idufirma.** Väikesed meeskonnad tekitavad peaaegu kõikjal väikesi valimeid, mistõttu selle teema väikese valimi ettevaatus kehtib pidevalt. Pange vastu tugevate järelduste tegemisele üheainsa halva või suurepärase nädala põhjal; käputäie andmepunktidega on aus vastus küsimusele „kas see on trend" sageli „me veel ei tea".

**Väikeettevõte.** Valmistööriistade sisseehitatud armatuurlauad kasutavad sageli vaikimisi keskmisi ja ühe perioodi võrdlusi, sest neid on lihtsaim arvutada ja kuvada. Kui tööriist lubab, minge ajapõhiste mõõdikute puhul üle mediaanidele ja suhtuge skeptiliselt igasse väikesest alusarvust arvutatud pealkirja „sel kuul 40% üles".

**Suurettevõte.** Statistilised vead küpsetatakse selles mahus sisse sadu inimesi mõjutavatesse ressursi- ja reorganiseerimisotsustesse. Investeerige analüütikutesse või sisse põimitud andmespetsialistidesse, kes oskavad ehitada korralikke kontrollkaarte ja kontrollida segajaid, enne kui äriüksuste või suure muudatuse eel ja järel võrdlus esitatakse juhtkonnale kindla faktina.

**Valitsus.** Avalikku aruannet või eelarvepõhjendust toitval statistiliselt naiivsel võrdlusel võivad olla ebaproportsionaalselt suured tegelikud tagajärjed ja see kutsub just sellise tähelepanu, mis paljastab lohaka analüüsi avalikult. Rakendage rangemaid tehnikaid, kontrollkaarte, dokumenteeritud valimi suurusi ja segajate kontrolle püsiva praktikana kõigele väljapoole avaldatavale, mitte ainult juhusliku parima pingutusena.

## Näited

**Ettevõte.** Tarkvarafirma juhtkond tähistas uue koodiülevaatuse korra juurutamisele järgnenud kuul 25% muudatuste ebaõnnestumise määra paranemist ja kiitis korda otse. Lähem vaatlus näitas, et „enne"-kuu oli olnud ebatavaliselt halb, mida põhjustas ühe meeskonna ebaõnnestunud migratsioon, ja mõlema kuu alusvalim jäi kogu ettevõttes alla kolmekümne juurutuse. Kaheteistkümne kuu ajalooga kontrollkaart näitas, et uus näit jäi hästi tavalise varieeruvuse piiresse, mitte tõeline astmeline muutus, ja korra tegelik mõju, kuigi päris, oli palju väiksem, kui pealkirjanumber viitas.

**Valitsus.** Ühistranspordiamet teatas äsja digiteeritud sõiduplaanisüsteemi täpsuse suurest aastasest paranemisest, võrreldes üht „enne"-kvartalit ühe „pärast"-kvartaliga. Sõltumatu ülevaatus leidis, et „enne"-kvartal oli langenud kokku asjasse mitte puutuva ehitussulguga, mis oli pärssinud kogu võrgu tulemuslikkust, ja pikem baas näitas, et täpsus oli enne uue süsteemi käivitamist juba taastumas. Ameti muudetud aruanne kasutas täielikku mitmeaastast kontrollkaarti ja omistas uuele süsteemile tagasihoidlikuma, kuid paremini kaitstava paranemise.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Statistilise kirjaoskuse tasuvus on välditud valesuund: organisatsioon, mis omistab paranemise õigesti või tunneb müra õigesti müraks, kulutab järgmise investeeringu sinna, kus see tegelikult aitab, mitte ei jahi fantoomefekti. Ülaltoodud näide on tüüpiline: ettevõte, mis uskus, et ainuüksi ülevaatuskord andis 25% paranemise, võib alainvesteerida teistesse tegelikesse panustajatesse või liialdada korra väärtusega viisil, mis eksitab tulevasi otsuseid.

Statistilise ranguse kogukulu on enamasti harjumuse muutus, mitte uued tööriistad: valida mediaan keskmise asemel, kontrollida valimi suurust enne reageerimist, joonistada pikem baas enne võidu kuulutamist. Nende harjumuste omaksvõtt maksab vähe ja hoiab ära enesekindlate, valede järelduste põhjal tehtud otsuste palju suurema ja raskemini märgatava kulu.

## Antimustrid ja lõksud

- **Keskmise esitamine kallutatud ajapõhiste andmete kohta:** peidab tüüpilise juhtumi ja saba ühe eksitava numbri taha.
- **Reageerimine protsendile ilma nähtava valimi suuruseta:** käsitleb käputäie sündmuste müra stabiilse tähendusrikka trendina.
- **Sekkumise kiitmine regressiooni keskmise poole välistamata:** levinud, lihtne teha, raske märgata.
- **Põhjuslikkuse väitmine korrelatsioonist segajaid kaalumata:** liialdab sellega, mida andmed tegelikult toetavad.
- **Üksiku enne-ja-pärast pildi võrdlemine pikema baasi joonistamise asemel:** ei suuda eristada tegelikku nihet tavalisest varieeruvusest.
- **Juhtkonnale suunatud aruandluses andmete toetatust suurema täpsuse vihjamine:** kutsub mürale üle reageerima või tegelikku signaali kõrvale heitma.

## Küpsusmudel

- **Tase 1, algatamine:** Mõõdikuid esitatakse toorete keskmiste ja üksikute enne-ja-pärast piltidena, pööramata tähelepanu valimi suurusele, kallutatusele ega baasi varieeruvusele.
- **Tase 2, arendamine:** Mõned analüütikud rakendavad mitteametlikult mediaane või protsentiile, kuid järjepidevat organisatsioonilist praktikat pole ja segajaid kontrollitakse harva.
- **Tase 3, standardimine:** Mediaanid ja protsentiilid on kallutatud ajapõhiste mõõdikute vaikevalik; valimi suurused näidatakse kogu organisatsioonis protsendipõhiste mõõdikute kõrval.
- **Tase 4, haldamine:** Ajalooliste baasidega kontrollkaardid on tavapraktika iga tõelise nihke väite puhul; segavaid muutujaid kaalutakse aktiivselt enne põhjuslike väidete esitamist.
- **Tase 5, orkestreerimine:** Statistiline rangus on tööriistadesse sisse ehitatud, armatuurlauad kuvavad vaikimisi protsentiile ja kontrollvööndeid ning organisatsioon suudab näidata, et mõni varasem otsus parandati, sest statistiliselt naiivne lugemine püüti enne strateegia kujundamist kinni.

## Arutelu ideed

1. Millised meie praegused armatuurlaua pealkirjad paistaksid teisiti, kui asendaksime keskmise mediaaniga?
2. Kas oleme kunagi otsust muutnud, sest protsent osutus põhinevat palju väiksemal valimil, kui eeldasime?
3. Millise hiljutise „me parandasime selle mõõdiku" loo peaksime regressiooni keskmise poole suhtes uuesti üle vaatama?
4. Kus võivad kaks meie mõõdikut korreleeruda peidetud kolmanda põhjuse kaudu, mitte nii, et üks juhib teist?
5. Kas meie olulisimad diagrammid näitavad tavalist varieeruvuse vahemikku või ainult üht trendijoont?

## Peamised järeldused

- Eelistage kallutatud ajapõhiste insenerimõõdikute puhul **mediaane ja protsentiile** keskmistele.
- Käsitlege **väikese valimi protsenti** mürarikkana ja öelge seda selgelt, selle asemel et reageerida sellele nagu stabiilsele trendile.
- Jälgige **regressiooni keskmise poole**, enne kui kiidate sekkumist paranemise eest, mis järgnes ebatavaliselt halvale näidule.
- **Korrelatsioon pole põhjuslikkus**; otsige aktiivselt segavaid muutujaid, enne kui väidate põhjuslikkust.
- Kasutage **päris ajaloolise baasiga kontrollkaarti**, mitte üksikut enne-ja-pärast pilti, et eristada tõelist nihet tavalisest mürast.

## Viited ja lisalugemine

- *The Signal and the Noise*, Nate Silver (tegeliku signaali eristamine mürast puudulikes andmetes).
- *How to Measure Anything*, Douglas W. Hubbard (statistiline arutlus organisatsioonilise mõõtmise jaoks).
- *Understanding Variation: The Key to Managing Chaos*, Donald J. Wheeler (kontrollkaardid ning tavapõhjusliku ja erilise põhjusega varieeruvuse eristus).
- *Thinking, Fast and Slow*, Daniel Kahneman (kognitiivsed nihked, sealhulgas regressioon keskmise poole ja põhjusliku narratiivi illusioon).
- *The Visual Display of Quantitative Information*, Edward R. Tufte (kvantitatiivsete andmete aus ja suure terviklikkusega esitamine).
