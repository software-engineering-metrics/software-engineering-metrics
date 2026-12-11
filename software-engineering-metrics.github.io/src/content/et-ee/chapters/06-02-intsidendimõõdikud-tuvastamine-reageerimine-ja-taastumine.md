# 6.2 Intsidendimõõdikud: tuvastamine, reageerimine ja taastumine

## Ülevaade ja motivatsioon

See teema mõõdab, mis juhtub, kui teema 6.1 veaeelarvet kulutatakse tegeliku rikke kaudu: **intsident**, planeerimata sündmus, mis halvendab või katkestab teenust. Neli mõõdikut moodustavad standardse sõnavara selle mõõtmiseks, kui hästi organisatsioon sellega toime tuleb: **keskmine tuvastamise aeg (MTTD)**, kui kaua kulub, enne kui organisatsioon märkab, et midagi on valesti; **keskmine kinnitamise aeg (MTTA)**, kui kaua kulub, enne kui keegi võtab reageerimise omaks; **keskmine lahendamise** või **taastamise aeg (MTTR)**, kui kaua kulub teenuse taastamiseni, sama mõiste, mida teema 2.10 käsitles spetsiaalselt juurutuse põhjustatud rikete puhul, nüüd üldistatuna igale intsidendile põhjusest olenemata; ja **intsidentide sagedus**, lihtsalt kui sageli intsidente üldse juhtub.

Selle teema keskne mure, mis kajastab teema 2.10 käsitlust muudatuste ebaõnnestumise määra kohta, on see, et need numbrid on ainult nii usaldusväärsed, kui on organisatsiooni kultuur intsidentide ausa teatamise ja liigitamise ümber. Meeskonnal, kes kardab intsidendi eest süüdistamist, on igasugune stiimul alateavitada, viivitada kinnitamisega, et vältida „kella käimist", või liigitada tõsine sündmus väikeseks, et kaitsta oma mõõdikuid. **[Süüdistamisvaba](https://en.wikipedia.org/wiki/Just_culture) järelanalüüsi** praktika, mille teerajajad olid organisatsioonid nagu Etsy ja mis vormistati Google'i SRE kirjanduses, on olemas just selle stiimuli kõrvaldamiseks ning see teema käsitleb seda usaldusväärsete intsidendiandmete eeltingimusena, mitte mõõdikute peale lisatud valikulise kultuurilise meeldivusena.

Suurte meeskondade jaoks paljastavad intsidendimõõdikud, kas organisatsiooni tuvastamise ja reageerimise võimekus, muude investeeringute hulgas teema 2.10 tagasipööramise tööriistad, tegelikult töötab päris ja mitmekesistes tingimustes, mitte ainult konkreetses juurutuse põhjustatud rikke stsenaariumis, mida see teema käsitles. Kriitilist taristut käitavad ettevõtted ja valitsusorganisatsioonid sõltuvad neist mõõdikutest nii sisemiselt, et vedada tõelist tegevuse paranemist, kui väliselt, et näidata klientidele, regulaatoritele või avalikkusele, et intsidente käsitletakse pädevalt ja aja jooksul paremini.

## Põhiprintsiibid

- **Süüdistamisvaba kultuur on usaldusväärsete intsidendiandmete eeltingimus,** mitte valikuline lisa; süüdistamise hirm rikub ühtviisi teatamise, kinnitamise kiiruse ja tõsiduse liigitamise.
- **Tuvastamine, kinnitamine ja lahendamine on eraldi faasid eraldi parandustega.** Aeglane üldine taastumisaeg võib varjata väga erinevaid aluseks olevaid probleeme sõltuvalt sellest, milline faas on tegelikult aeglane.
- **Intsidentide sagedus ja MTTR on seotud signaalide paar,** sarnaselt DORA muudatuste ebaõnnestumise määra ja taasteajaga (teema 2.10): kumbki üksi ei räägi kogu lugu.
- **Tõsiduse liigitamine vajab sama rangust nagu läbilipsanud defektide liigitamine** (teema 5.1): järjepidevaid dokumenteeritud kriteeriume, mitte juhuslikku otsustust.
- **Järelanalüüsi väärtus on süsteemses õppimises, mitte numbri tootmises.** Mõõdik on hea praktika kõrvalsaadus, mitte selle eesmärk.

## Soovitused

### Lahutage intsidendile reageerimise aeg selle eraldi faasideks

Mõõtke ja teatage tuvastamise aeg (rikke tegelikust algusest selleni, et keegi märkab), kinnitamise aeg (teavitusest selleni, et keegi võtab omaks) ja lahendamise aeg (omaks võtmisest tõelise taastumiseni) eraldi, mitte ainult ühe segatud kogusummana. Iga faas osutab erinevale parandusele: aeglane tuvastamine osutab seire ja häirete lüngale, aeglane kinnitamine osutab valveprotsessi või eskaleerimise probleemile ja aeglane lahendamine osutab tööriistade, tegevusjuhendi või diagnostikavõimekuse lüngale (teema 2.10 käsitleb seda spetsiaalselt juurutuse põhjustatud rikete puhul).

### Ehitage ja kaitske tõeliselt süüdistamisvaba järelanalüüsi protsessi

**Süüdistamisvaba järelanalüüs** uurib, mis juhtus ja miks süsteem lasi sellel juhtuda, vältides selgelt süü omistamist üksikisikule vea eest, mille iga mõistlik inimene samades oludes ja sama teabega oleks usutavalt võinud teha. Kaitske seda distsipliini aktiivselt: juhtkonna eeskuju mittekaristavate reageeringute näol intsidentidele, selge kirjalik poliitika ja harjumus küsida „mis meie süsteemis lasi sellel juhtuda", mitte „kes seda tegi", on kõik vajalikud pidevad investeeringud, mitte ühekordne poliitika avaldus.

### Liigitage tõsidus järjepidevate dokumenteeritud auditeeritud kriteeriumide järgi

Rakendage intsidendi tõsiduse liigitamisele sama distsipliini, mida teema 5.1 soovitab läbilipsanud defektide puhul: fikseeritud dokumenteeritud skaala tegeliku kliendi- või ärimõju alusel, mida rakendatakse järjepidevalt meeskondade vahel ja auditeeritakse perioodiliselt triivi suhtes. Ebajärjekindel liigitamine, ühed meeskonnad heldelt, teised rangelt, muudab organisatsiooniülesed intsidendiandmed võrdluseks sama ebausaldusväärseks nagu ebajärjekindlalt liigitatud defektiandmed.

### Jälgige intsidentide sagedust ja MTTR-i koos, mitte kunagi eraldi

Paranev MTTR koos tõusva intsidentide sagedusega võib viidata meeskonnale, kes saab tulekahjude kustutamises paremaks, samal ajal kui aluseks olev süsteemi töökindlus tegelikult halveneb; langev intsidentide sagedus koos halveneva MTTR-iga võib viidata sellele, et sagedasi väikesi asendavad harvemad, kuid tõsisemad ja raskemini diagnoositavad rikked. Vaadake mõlemad koos üle, peegeldades täpselt 2. osa DORA mõõdikute kiiruse ja stabiilsuse paarimise distsipliini, et saada aus kombineeritud pilt.

### Eraldage ja jälgige järelanalüüsidest süsteemseid tegevuspunkte, mitte ainult mõõdikuid

Järelanalüüsi protsessi tegelik väärtus on selle toodetud konkreetsed süsteemsed tegevuspunktid: puuduva häire lisamine, tegevusjuhendi täiustamine, üksiku rikkepunkti kõrvaldamine. Jälgige neid tegevuspunkte lõpuleviimiseni sama distsipliiniga nagu teema 4.5 tehnilise võla mahajäämust, sest järelanalüüs, mis toob teadmist, kuid millele ei järgne midagi, raiskab organisatsiooniõppe, mille püüdmiseks protsess on mõeldud.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Segatud ühtne intsidendile reageerimise aja mõõdik | Lihtne teatada | Varjab, milline konkreetne faas (tuvastamine, kinnitamine, lahendamine) on tegelik probleem |
| Faasideks lahutatud intsidendimõõdikud | Diagnostiline, osutab otse õigele parandusele | Nõuab iga faasiülemineku hoolikamat instrumenteerimist |
| Süüdistamisele suunatud intsidendiülevaatus | Tundub vastutustundlik, rahuldab soovi määrata vastutus | Rikub tulevase teatamise aususe ja parandab harva tegelikku süsteemset põhjust |
| Süüdistamisvaba järelanalüüsi praktika | Toodab ausaid andmeid ja tõelisi süsteemseid parandusi | Nõuab püsivat kultuurilist investeeringut ja juhtkonna distsipliini hooldamiseks |

Keskne pinge on **individuaalse vastutuse veetlus versus praktiline vajadus ausa teatamise järele**. Üksikisiku süüdistamine pärast intsidenti võib tunduda rahuldav ja näida otsustava juhtimisena, kuid see rikub usaldusväärselt iga tulevase intsidendi andmed, sest inimesed alateavitavad, viivitavad kinnitamisega või liigitavad tõsiduse valesti, kui kardavad isiklikku tagajärge. Lahendage pinge teadlikult ja järjepidevalt süüdistamisvaba praktika kasuks, mõistes, et tõeline vastutus tuleneb rikke võimaldanud süsteemi parandamisest, mitte sellest, kes juhtus rikke ajal kohal olema, karistamisest.

## Küsimused meeskonnaga arutamiseks

1. **Kas lahutame intsidendile reageerimise aja tuvastamise, kinnitamise ja lahendamise faasideks või jälgime ainult ühte segatud numbrit?** Kui olemas on ainult segatud number, valige hiljutine oluline intsident ja proovige faasijaotus tagantjärele rekonstrueerida, et näha, mida see oleks paljastanud.

2. **Kas meie meeskond usuks tõeliselt, et meie järelanalüüsi protsess on süüdistamisvaba, või kujundab tagajärje hirm ikka seda, kuidas intsidentidest teatatakse ja neid arutatakse?** Küsige seda otse ja ausalt; väljakuulutatud süüdistamisvaba poliitika, mille järgi tegelikult ei elata, ei anna usaldusväärseid andmeid.

3. **Kas kaks erinevat meeskonda liigitaksid sama intsidendi tõsiduse samamoodi?** Valige päris mitmetähenduslik varasem intsident, laske eri meeskondade esindajatel seda iseseisvalt liigitada ja võrrelge tulemusi.

4. **Kas vaatame intsidentide sagedust ja MTTR-i koos üle või saab üks neist teisest rohkem tähelepanu?** Kontrollige oma tegelikku aruandluspraktikat ja ülevaatusi selle paarimise suhtes, mis peegeldab sama distsipliini, mida teema 2.10 soovitab DORA stabiilsusmõõdikute puhul.

5. **Mitu protsenti meie viimase kuue kuu järelanalüüside tegevuspunktidest on tegelikult lõpule viidud?** Kui te seda praegu ei jälgi, tasub see lünk nimetada; järelanalüüsi protsess, mille tegevuspunktide lõpuleviimise määr on madal, toob teadmist ilma järeltegevuseta.

6. **Kas süüdistamise hirm on kunagi pannud kedagi intsidendi teatamise või kinnitamisega viivitama?** See on ebamugav, kuid oluline küsimus; aus vastus „jah, ja siin on, mis juhtus" on teie intsidendiprotsessi tervise jaoks palju väärtuslikum kui refleksiivne „ei".

## Sektori vaade

**Idufirma.** Intsidendile reageerimine on väikese meeskonnaga sageli paratamatult mitteametlik ja ametlik faasideks lahutamine võib alguses ebavajalik olla. Varakult omaks võtmist väärt harjumus on süüdistamisvabad arutelunormid kõige esimesest intsidendist alates, sest varakult seatud kultuuriharjumusi on palju lihtsam hoida kui tagantjärele sisse viia, kui süüdistamise muster on juba juurdunud.

**Väikeettevõte.** Lihtne ühine intsidendilogi, kasvõi mitteametlik, põhilise tõsiduse liigituse ja lühikese süüdistamisvaba retrospektiiviga iga olulise juhtumi kohta, püüab suurema osa selle teema väärtusest, vajamata keerukaid tööriistu ega eraldi intsidendihalduse platvormi.

**Suurettevõte.** Järjepidev tõsiduse liigitamine ja tõeline püsiv süüdistamisvaba kultuur on mõlemad mastaabis raskemini hoitavad ning mõlemad on usaldusväärsete võrreldavate intsidendiandmete jaoks kümnetes meeskondades hädavajalikud. Investeerige dokumenteeritud liigituskriteeriumidesse, perioodilisse auditeerimisse ja juhtkonna aktiivsesse süüdistamisvaba reageerimise eeskujusse, sest kultuuriline triiv süüdistamise poole hiilib ilma teadliku pideva vastusurveta järk-järgult sisse.

**Valitsus.** Avalikke teenuseid või kriitilist taristut mõjutavad intsidendid seisavad sageli silmitsi välise kontrolli, meedia tähelepanu või ametliku uurimisega, mis tekitab tugeva surve süüdlast otsida, mis võib otse õõnestada sisemist süüdistamisvaba praktikat, kui seda aktiivselt ei juhita. Hoidke tõeliseks süsteemseks õppimiseks selget sisemist süüdistamisvaba distsipliini, eraldi igasugusest välisest vastutusprotsessist, mis võib tõsisele intsidendile järgneda, ja edastage see eristus töötajatele selgelt.

## Näited

**Ettevõte.** Maksete ettevõtte inseneerikultuur oli aastaid mitteametlikult käsitlenud intsidente millegina, mille kiiret tunnistamist tuleks minimeerida, et mitte vastutavana näida, mis viis järjepidevalt halbade tuvastamise ja kinnitamise aegadeni, mida juhtkond omistas algul ebapiisavatele seiretööriistadele. Kultuuriline nihe tõeliselt süüdistamisvabade järelanalüüside poole, sealhulgas juhtkonna avalik ja konkreetne kiitus kiirele ausale intsidendi tunnistamisele, mitte ainult kiirele lahendamisele, andis kahe kvartali jooksul mõõdetava paranemise nii tuvastamise kui kinnitamise ajas, paljastades, et algne kitsaskoht oli olnud kultuuriline (süüdistamise hirm), mitte tehniline (ebapiisavad tööriistad), nagu algul eeldati.

**Valitsus.** Ühistranspordiameti juhtimiskeskus oli ajalooliselt liigitanud peaaegu iga teenusehäire oma sisemises intsidendilogis „väikeseks", mustri, mida uus ohutusdirektor pidas kahtlaseks, arvestades välitöötajate püsivaid mitteametlikke kaebusi tõsiste korduvate probleemide üle. Uurimine paljastas, et „väikese" liigitus vältis koormavat ametlikku aruandlusprotsessi, mida nõuti kõrgema tõsiduse puhul, tekitades tahtmatu stiimuli alla liigitada. Amet lihtsustas oma ametlikke aruandlusnõudeid kõigi tõsiduste jaoks ja kaitses töötajaid selgelt süüdistamise eest ausa tõsiduse teatamise puhul ning järgnenud intsidendiandmed näitasid tõeliselt oluliste häirete täpsemat ja oluliselt suuremat määra, andes juhtkonnale viimaks ausa pildi, mille järgi taristuinvesteeringut prioriseerida.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Tõeliselt süüdistamisvabade, hästi liigitatud, faasideks lahutatud intsidendimõõdikute tasuvus on ausad andmed, mis tegelikult veavad süsteemset parandamist, mitte hirmust veetud alateavitamise või vale liigitamise toodetud lohutav, kuid vale pilt. Ülaltoodud maksete ettevõtte näide näitab seda konkreetselt: kultuuriline parandus, mitte tööriistainvesteering, lahendas selle, mille juhtkond oli ekslikult diagnoosinud tehnilise tuvastamise probleemina.

Omamise kogukulu on enamasti kultuuri- ja protsessiinvesteering: juhtkonna püsiv pühendumine süüdistamisvabale praktikale, dokumenteeritud ja auditeeritud tõsiduse liigituskriteeriumid ja distsipliin jälgida järelanalüüsi tegevuspunkte lõpuleviimiseni. See investeering maksab vähem kui alternatiiv, intsidendimõõdikute programm, mis toodab enesekindlalt valesid andmeid, sest hirm on rikkunud iga sinna mineva sisendi.

## Antimustrid ja lõksud

- **Süüdistamisele suunatud intsidendiülevaatus:** rikub teatamise aususe, kinnitamise kiiruse ja tõsiduse liigitamise iga tulevase intsidendi puhul.
- **Ainult segatud reageerimisaja numbri jälgimine:** varjab, milline konkreetne faas (tuvastamine, kinnitamine, lahendamine) on tegelikult probleem.
- **Ebajärjekindel tõsiduse liigitamine meeskondade vahel:** muudab organisatsiooniülesed intsidendiandmed võrdluseks ebausaldusväärseks.
- **Intsidentide sageduse ja MTTR-i eraldi ülevaatamine:** jätab märkamata kombineeritud ausa pildi, mida seotud signaal annab.
- **Järelanalüüsi protsess, mis toob teadmist, kuid mitte lõpule viidud tegevuspunkte:** raiskab organisatsiooniõppe, mille püüdmiseks protsess on mõeldud.
- **Väljakuulutatud süüdistamisvaba poliitika, mille järgi juhtkond tegelikult ei ela:** toodab sama hirmust veetud andmete rikkumise nagu avalikult süüdistamisele suunatud kultuur.

## Küpsusmudel

- **Tase 1, algatamine:** Intsidendile reageerimine on mitteametlik, teatamine ebajärjekindel ja süüdistamisele kalduv kultuur heidutab aktiivselt ausat teatamist.
- **Tase 2, arendamine:** Mingi intsidentide jälgimine on olemas, kuid tõsiduse liigitamine on ebajärjekindel ja süüdistamisvaba praktika on välja kuulutatud, kuid mitte järjepidevalt ellu viidud.
- **Tase 3, standardimine:** Faasideks lahutatud intsidendimõõdikuid järjepideva dokumenteeritud tõsiduse liigitusega jälgitakse kogu organisatsioonis koos tõeliselt süüdistamisvaba järelanalüüsi praktikaga.
- **Tase 4, haldamine:** Intsidentide sagedust ja MTTR-i vaadatakse üle koos, järelanalüüsi tegevuspunkte jälgitakse lõpuleviimiseni ja liigitamist auditeeritakse perioodiliselt järjepidevuse osas.
- **Tase 5, orkestreerimine:** Organisatsioonil on näidatud püsiv ajalugu süüdistamisvabast praktikast, mis toodab ausaid andmeid ja tõelisi süsteemseid parandusi, ning intsidendimõõdikud informeerivad otse ja usaldusväärselt töökindluse investeerimisotsuseid.

## Arutelu ideed

1. Kas meie järelanalüüsi protsess peaks vastu ausale testile, kas see on tõeliselt süüdistamisvaba?
2. Milline on meie hiljutise aeglaseima intsidendi faasijaotus (tuvastamine, kinnitamine, lahendamine)?
3. Kas kaks meeskonda liigitaksid meie viimase olulise intsidendi tõsiduse samamoodi?
4. Mitu protsenti meie hiljutistest järelanalüüsi tegevuspunktidest on tegelikult lõpule viidud?
5. Kas süüdistamise hirm on kunagi kujundanud, kuidas meie meeskonnas intsidendist teatati või seda arutati?

## Peamised järeldused

- **Süüdistamisvaba järelanalüüsi kultuur on usaldusväärsete intsidendiandmete eeltingimus**; süüdistamise hirm rikub ühtviisi teatamise, kinnitamise kiiruse ja liigitamise.
- Lahutage reageerimisaeg **tuvastamise, kinnitamise ja lahendamise** faasideks, millest igaüks osutab erinevale parandusele.
- Liigitage tõsidus **järjepidevate dokumenteeritud auditeeritud kriteeriumide** järgi, peegeldades teema 5.1 läbilipsanud defektide distsipliini.
- Vaadake **intsidentide sagedust ja MTTR-i koos**, mitte kunagi eraldi, sama paarimise distsipliin nagu DORA stabiilsusmõõdikutes.
- Jälgige **järelanalüüsi tegevuspunkte lõpuleviimiseni**; mõõdik on hea praktika kõrvalsaadus, mitte selle eesmärk.

## Viited ja lisalugemine

- *Site Reliability Engineering: How Google Runs Production Systems*, toimetanud Betsy Beyer, Chris Jones, Jennifer Petoff ja Niall Richard Murphy (süüdistamisvaba järelanalüüsi praktika ja intsidendimõõdikud).
- *The Site Reliability Workbook*, toimetanud Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara ja Stephen Thorne (intsidendile reageerimise ja järelanalüüsi praktilised juhised).
- *The Field Guide to Understanding Human Error*, Sidney Dekker (süsteemse süüdistamisvaba rikkeuurimise alusjuhtum).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog (2012): varane mõjukas süüdistamisvaba praktika sõnastus tarkvara käitamises.
