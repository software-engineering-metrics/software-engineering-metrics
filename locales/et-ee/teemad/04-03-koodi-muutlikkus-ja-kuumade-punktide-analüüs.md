# 4.3 Koodi muutlikkus ja kuumade punktide analüüs

## Ülevaade ja motivatsioon

**Koodi muutlikkus** (code churn) mõõdab, kui sageli fail või moodul aja jooksul muutub: järjestikuste commit'ide jooksul lisatud, muudetud ja kustutatud read. Üksi on muutlikkus üsna nõrk signaal: mõned failid muutuvad sageli, sest on aktiivses terves arenduses, ja mõned muutuvad harva, sest on stabiilsed ja õiged, mitte sellepärast, et neid on hooletusse jäetud. Selle teema lähenemise tõeline diagnostiline jõud tuleb muutlikkuse ühendamisest keerukusega (teema 4.1): fail, mida muudetakse nii sageli kui see on väga keerukas, **kuum punkt**, on ebaproportsionaalselt tõenäoline defektide allikas ja meeskonna kiiruse koormus, ning empiiriline uurimus kinnitab seda järjepidevalt paljudes koodibaasides ja organisatsioonides.

**Kuumade punktide analüüs**, mille tegi populaarseks Adam Tornhilli töö tarkvaraanalüütika alal, on eriti väärtuslik, sest sihtmärkide leidmiseks pole vaja käsitsi küsitlust ega subjektiivset otsustust. [Versioonihalduse](https://en.wikipedia.org/wiki/Version_control) ajalugu sisaldab juba kõike vajalikku, et arvutada nii muutlikkus kui koos staatilise analüüsi tööriistadega keerukus iga koodibaasi faili kohta automaatselt. See laseb meeskonnal või organisatsioonil tuvastada tegeliku tõendiga, mitte anekdoodi ega retrospektiivi valjeima kaebusega, täpselt selle väikese osa koodibaasist, mis väärib kõigepealt refaktoreerimise tähelepanu.

Suurte meeskondade jaoks lahendab kuumade punktide analüüs tõelise jaotamisprobleemi: sadade tuhandete ridadega koodibaasis on palju rohkem koodi, kui ükski meeskond suudab põhjalikult refaktoreerida, ja intuitsioon selle kohta, kus halvimad probleemid elavad, on sageli vale, kallutatud selle järgi, kes viimati kaebas või millist faili vanem insener juhtumisi ei salli. Suuri pikaealisi koodibaase haldavad ettevõtted ja valitsusorganisatsioonid sõltuvad sellest andmepõhisest prioriseerimisest, et suunata tõeliselt nappi refaktoreerimiseelarvet koodile, mis annab suurima tasuvuse.

## Põhiprintsiibid

- **Muutlikkus üksi on nõrk signaal; muutlikkus koos keerukusega on tugev.** Just kombinatsioon, mitte kumbki mõõdik üksi, tuvastab tõelise kuuma punkti.
- **Kuumade punktide analüüs ei vaja käsitsi küsitlust.** Versioonihalduse ajalugu sisaldab juba kõike selle automaatseks arvutamiseks.
- **Kuum punkt on prioriseerimise signaal, mitte automaatne kohtuotsus.** Inimotsustust on endiselt vaja, et otsustada, millist tegevust konkreetne kuum punkt väärib.
- **Sage muutmine pole iseenesest halb.** Osa muutlikkusest peegeldab tervet aktiivset arendust, mitte kvaliteediprobleemi.
- **See analüüs skaleerub just seal, kus intuitsioon ebaõnnestub:** suurtes koodibaasides, mis on liiga suured, et ükski inimene saaks neid tunde järgi üle vaadata ja prioriseerida.

## Soovitused

### Arvutage muutlikkus ja keerukus koos ning järjestage nende kombinatsiooni järgi

Võtke versioonihalduse ajaloost iga faili muutmise sagedus tähenduslikus ajaaknas, tavaliselt kuus kuud kuni aasta, ja paaritage see samade failide keerukuse mõõduga (teema 4.1). Järjestage failid kombinatsiooni, tavaliselt muutlikkuse ja keerukuse korrutise järgi, mitte kummagi mõõdiku järgi eraldi, sest just selle kombinatsiooni seostab aluseks olev uurimus järjepidevalt kõrgema defektide määra ja hoolduskuluga.

### Uurige tipus olevaid kuumi punkte inimotsustusega enne tegutsemist

Järjestatud kuumade punktide nimekiri tuvastab tähelepanu kandidaadid, mitte automaatse tegevusloendi. Uurige iga tipus olevat kuuma punkti inimsilmaga: kas see on tõesti halvasti kujundatud refaktoreerimist vajav kood või fail, mida tuleb õigustatult sageli muuta, sest see asub aktiivse areneva äriloogika keskel, millisel juhul võib prioriteet olla paremad testid või selgem dokumentatsioon, mitte struktuurne ümberkirjutus. See peegeldab teema 4.1 olemusliku ja juhusliku keerukuse eristust, rakendatuna siin ühendatud muutlikkuse ja keerukuse signaalile.

### Ristkontrollige kuumi punkte intsidentide ja defektide andmetega

Võimaluse korral kontrollige, kas tuvastatud kuumad punktid korreleeruvad tegelike tootmisintsidentide (teema 6.2) või läbilipsanud defektide andmetega (teema 5.1). Tugev korrelatsioon valideerib kuumade punktide analüüsi teie konkreetse koodibaasi jaoks tõeliselt ennustavana ja tugevdab selle järgi tegutsemise põhjendust; nõrk või puuduv korrelatsioon viitab kas andmekvaliteedi probleemile või sellele, et muutlikkus ja keerukus pole teie konkreetses kontekstis õige signaalide kombinatsioon prioriseerimiseks.

### Jälgige kuumade punktide trendi järjestikuste analüüside üle, mitte ainult ühte hetkvõtet

Käivitage kuumade punktide analüüs perioodiliselt uuesti, kvartaalne on levinud, ja jälgige, kas varem tuvastatud kuumad punktid paranevad, halvenevad või on lahendatud ning kas tekivad uued. Kuum punkt, mis püsib korduvale märkimisele vaatamata mitme analüüsitsükli jooksul, viitab kas sellele, et parandamise vaeva pole tegelikult rakendatud, või sellele, et varasem parandamiskatse ei tegelenud tegeliku aluseks oleva probleemiga.

### Kasutage kuumade punktide andmeid meeskonnataseme prioriseerimisvestluste informeerimiseks, mitte asendamiseks

Esitage kuumade punktide analüüs tõendina prioriseerimisarutelus, mitte automaatse käsuna, mis kirjutab üle meeskonna enda kontekstipõhise otsustuse selle kohta, mis praegu kõige olulisem on. Meeskonnal võib olla häid õigustatud põhjuseid teadaolevat kuuma punkti ajutiselt tahaplaanile lükata, näiteks muudab lähenev kavandatud ümberkirjutus järkjärgulise refaktoreerimise raisatud vaevaks, ning analüüs peaks seda vestlust informeerima, mitte asendama.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Intuitsioonil põhinev prioriseerimine | Kiire, tööriistu pole vaja, kasutab meeskonna kontekstiteadmisi | Kallutatud hiljutisuse, isikliku eelistuse ja kõige valjemalt kaebaja poolt |
| Ainult muutlikkus | Lihtne arvutada | Üksi nõrk signaal; sage muutmine pole iseenesest halb |
| Muutlikkus koos keerukusega (kuumade punktide analüüs) | Tugev, tõenditel põhinev, automaatne olemasolevatest andmetest | Nõuab kahe andmeallika ühendamist ja tulemuste otsustusega tõlgendamist |
| Intsidentide andmetega ristkontrollitud kuumade punktide analüüs | Valideeritud, tugevaim tõend prioriseerimiseks | Nõuab usaldusväärset intsidendi ja koodi seostamist, mida igal organisatsioonil pole |

Keskne pinge on **tõend versus kontekst**. Kuumade punktide analüüs annab objektiivse skaleeruva tõendi, mille suurust intuitsioonipõhine prioriseerimine suure, võõra või pikaealise koodibaasi puhul ei saavuta, kuid sellel puudub kontekstipõhine otsustus, mis meeskonnal on selle kohta, miks konkreetne kuum punkt praegu loeb või ei loe. Lahendage pinge, käsitledes kuumade punktide analüüsi prioriseerimisvestluse tõendusbaasina, mis on ühendatud meeskonna enda kontekstipõhise otsustusega ajastuse ja kompromisside kohta, mitte kunagi seda asendades.

## Küsimused meeskonnaga arutamiseks

1. **Millised on meie viis tipus olevat kuuma punkti muutlikkuse ja keerukuse ühendatud järjestuses ja kas see järjestus vastaks meeskonna intuitsioonile selle kohta, kus halvimad probleemid elavad?** Käivitage analüüs ja võrrelge tulemust sellega, mida meeskond oleks arvanud enne andmete nägemist; lahknevused on sageli kõige väärtuslikum leid.

2. **Kas meie tuvastatud kuumad punktid korreleeruvad tegelike tootmisintsidentide või läbilipsanud defektide andmetega?** Kui teil on andmed selle kontrollimiseks, tehke seda otse; kui pole, tasub see lünk ise nimetada asjana, mille poole liikuda.

3. **Kas meie praeguse tipus oleva kuuma punkti aluseks olev probleem on olemuslik keerukus, mis õigustatult nõuab sagedast muutmist, või juhuslik keerukus, mida refaktoreerimine võiks tõeliselt parandada?** Käige fail koos läbi ja tehke see otsustus selgelt, selle asemel et eeldada üht või teist vastust.

4. **Kas varem tuvastatud kuum punkt on püsinud mitme analüüsitsükli jooksul hoolimata märkimisest?** Kui jah, uurige ausalt, miks: parandamist pole tegelikult kunagi üritatud või varasem katse ei tegelenud tegeliku aluseks oleva põhjusega.

5. **Kas prioriseerime praegu refaktoreerimistööd tõendite põhjal või selle põhjal, kes viimati või kõige valjemalt kaebas?** Olge ausad meeskonna tegeliku praeguse prioriseerimisprotsessi kohta ja selle kohta, kuidas see võrreldub sellega, mida tõenditel põhinev kuumade punktide analüüs soovitaks.

6. **Mida maksaks meile, defektide määras või tarne aeglustumises, jätta meie praegune tipus olev kuum punkt veel aastaks lahendamata?** See küsimus sunnib konkreetset kuluhinnangut, mis võib prioriseerimisotsuse ankurdada, selle asemel et jätta kuum punkt abstraktseks kergesti tahaplaanile lükatavaks mureks.

## Sektori vaade

**Idufirma.** Ametlik kuumade punktide analüüs on väikese noore koodibaasi puhul, mida kogu meeskond endiselt kollektiivselt peas hoiab, tavaliselt ebavajalik. Võte muutub väärtuslikuks just siis, kui koodibaas on kasvanud üle suuruse, kus ükski inimene suudab halvimaid alasid usaldusväärselt ainult mälu järgi tuvastada, sageli kuskil püsiva kasvu esimese või teise aasta jooksul.

**Väikeettevõte.** Tasuta või odavad tööriistad saavad muutlikkuse andmed otse olemasolevast versioonihalduse ajaloost minimaalse seadistusega; ühendage need keerukuse andmetega, mida olemasolev linter või staatilise analüüsi tööriist juba teatab, selle asemel et investeerida selles mahus eraldi kommertsiaalsesse kuumade punktide analüüsi tarkvarasse.

**Suurettevõte.** Kuumade punktide analüüs on koht, kus tõenditel põhinev prioriseerimine tasub kõige rohkem ära, sest intuitsioon ebaõnnestub tõesti sadu teenuseid ja tuhandeid faile hõlmava koodibaasi mahus. Investeerige selle analüüsi regulaarsesse käivitamisse kogu koodibaasis ja intsidentide andmetega ristkontrollimisse, et ehitada valideeritud kaitstav põhjendus refaktoreerimise investeeringuks.

**Valitsus.** Pikaealised süsteemid, vahel aastakümneid vanad, sobivad kuumade punktide analüüsiks loomulikult, sest kogunenud versioonihalduse ajalugu annab rikka pikaajalise signaali selle kohta, millised süsteemiosad on aja jooksul tõeliselt tülikaks osutunud. See tõenditel põhinev lähenemine on ka veenev konkreetne vahend moderniseerimise investeeringu põhjendamiseks osapooltele, kes vajavad rahastuse heakskiitmiseks rohkem kui inseneri mitteametlikku arvamust.

## Näited

**Ettevõte.** Kindlustusfirma kahjukäsitluse platvorm, mis hõlmas üle kahe miljoni koodirea kümnetes teenustes, oli aastaid kogunud mitteametlikke kaebusi, et „kahjude valideerimise moodul" on tülikas, kuid nendest kaebustest polnud kunagi järgnenud ametlikku prioriseerimist. Kuumade punktide analüüs, mis ühendas kuus kuud muutlikkuse andmeid keerukuse skooridega, tuvastas täiesti teise faili, ühise valuutakonverteerimise abivahendi, mis oli maetud sügavale harva arutatavasse sõltuvusse, tegeliku tipus oleva kuuma punktina, mis polnud kunagi üheski retrospektiivi kaebuses üles kerkinud. Intsidentide andmetega ristkontroll kinnitas, et see abivahend oli seotud ebaproportsionaalse osaga eelmise aasta finantsarvutuste defektidest, ja selle konkreetse abivahendi, mitte mitteametlikult süüdistatud mooduli, suunatud refaktoreerimine andis järgmise kvartali jooksul mõõdetava seotud intsidentide vähenemise.

**Valitsus.** Osariigi mootorsõidukiameti aastakümneid vana loasüsteem läbis moderniseerimise ärianalüüsi osana kuumade punktide analüüsi. Analüüs tuvastas väikese failide klastri, alla 3% kogu koodibaasist, mis vastutas ebaproportsionaalse osa nii muutlikkuse kui keerukuse eest, ning ameti intsidentide logiga ristkontroll näitas, et sama klaster moodustas viimase kolme aasta jooksul ligi 40% kõigist teatatud süsteemidefektidest. See konkreetne tõenditel põhinev leid, palju veenvam kui üldine väide, et „süsteem on vana ja vajab moderniseerimist", sai eduka eelarvetaotluse keskmeks suunatud järkjärguliseks moderniseerimiseks, mis keskendus just sellele klastrile, mitte palju kallimale täielikule süsteemi väljavahetamisele.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Kuumade punktide analüüsi tasuvus on suunatud tõenditel põhinev investeering: mõlemad ülaltoodud näited näitavad juhtumit, kus ametlik analüüs suunas refaktoreerimise tähelepanu eemale sealt, kuhu mitteametlik kaebus oli selle koondanud, ja sinna, kus andmed tegelikult näitasid probleemi elavat, andes mõõdetavalt parema tasuvuse, kui sihitu või intuitsioonipõhine investeering oleks andnud.

Omamise kogukulu on väike, sest muutlikkuse andmed tulevad otse olemasolevast versioonihalduse ajaloost ja keerukuse andmed on tavaliselt juba saadaval staatilise analüüsi tööriistadest (teema 4.4); peamine investeering on perioodiline analüüsivaev ja inimotsustuse aeg tulemuste tõlgendamiseks ja otsustamiseks, millist tegevust iga tuvastatud kuum punkt väärib.

## Antimustrid ja lõksud

- **Ainult muutlikkuse kasutamine ilma keerukuseta:** üksi nõrk signaal, mis võib märkida tervet aktiivselt arendatavat koodi valepositiivsena.
- **Kuumade punktide järjestuse käsitlemine automaatse tegevusloendina ilma inimotsustuseta:** jätab märkamata olemusliku ja juhusliku eristuse, mis määrab õige vastuse.
- **Refaktoreerimise prioriseerimine valjeima kaebuse, mitte tõendite põhjal:** suunab vaeva sageli eemale sealt, kus andmed tegelikult näitavad probleemi elavat.
- **Kuumade punktide mitte kunagi ristkontrollimine intsidentide või defektide andmetega:** jätab vahele valideerimissammu, mis tugevdab analüüsi järgi tegutsemise põhjendust.
- **Analüüsi ühekordne käivitamine ilma kordamata:** jätab märkamata, kas parandamise vaev aja jooksul tegelikult toimib.
- **Püsivalt märgitud kuuma punkti eiramine uurimata, miks parandamine pole püsinud:** raiskab korduva analüüsi diagnostilise väärtuse.

## Küpsusmudel

- **Tase 1, algatamine:** Refaktoreerimise prioriteete seatakse intuitsiooni või kaebuste mahu järgi ilma muutlikkuse ega keerukuse andmeteta.
- **Tase 2, arendamine:** Mõned meeskonnad kontrollivad mitteametlikult muutlikkuse või keerukuse andmeid, kuid järjepidevat organisatsiooniülest kuumade punktide analüüsi praktikat pole.
- **Tase 3, standardimine:** Muutlikkust ja keerukust ühendav kuumade punktide analüüs jookseb regulaarselt ja informeerib järjepidevalt refaktoreerimise prioriseerimist kogu organisatsioonis.
- **Tase 4, haldamine:** Kuumi punkte ristkontrollitakse analüüsi valideerimiseks intsidentide ja defektide andmetega ning järjestikuste tsüklite trendi jälgitakse aktiivselt.
- **Tase 5, orkestreerimine:** Organisatsioon suudab näidata konkreetseid mõõdetavaid defektide määra või tarne paranemisi kuumadest punktidest informeeritud refaktoreerimisinvesteeringust ning analüüs on rutiinne usaldatud sisend inseneeria investeerimisotsustes.

## Arutelu ideed

1. Milline näeks meie tipus olevate kuumade punktide nimekiri välja, kui käivitaksime selle analüüsi täna?
2. Kas see nimekiri ühtiks meeskonna praeguse mitteametliku arusaamaga halvimatest probleemialadest või läheks sellega vastuollu?
3. Kas meil on andmed kuumade punktide ristkontrollimiseks tegelike intsidentidega?
4. Kas teadaolev probleemiala on püsinud varasematele parandamiskatsetele vaatamata ja miks?
5. Mida maksaks meile jätta meie praegune tipus olev kuum punkt veel aastaks lahendamata?

## Peamised järeldused

- **Muutlikkus koos keerukusega** tuvastab tõelisi kuumi punkte palju usaldusväärsemalt kui kumbki mõõdik üksi.
- Kuumade punktide analüüs **ei vaja käsitsi küsitlust**; see on olemasolevatest versioonihalduse ja staatilise analüüsi andmetest automaatselt arvutatav.
- Käsitlege kuumade punktide järjestust **prioriseerimise tõendina**, mitte automaatse kohtuotsusena; inimotsustust on endiselt vaja.
- **Ristkontrollige kuumi punkte intsidentide ja defektide andmetega**, et analüüsi valideerida ja selle järgi tegutsemise põhjendust tugevdada.
- Jälgige kuumi punkte **järjestikuste analüüsitsüklite üle**, et kinnitada, et parandamine tegelikult toimib, mitte ainult ühekordse hetkvõttena.

## Viited ja lisalugemine

- *Your Code as a Crime Scene*, Adam Tornhill (alusteos versioonihalduse andmetest muutlikkust ja keerukust ühendava kuumade punktide analüüsi kohta).
- *Software Design X-Rays*, Adam Tornhill (täiendavad võtted käitumuslikuks koodianalüüsiks versioonihalduse ajaloo abil).
- Nagappan, Nachiappan ja Thomas Ball, "Use of Relative Code Churn Measures to Predict System Defect Density," *ICSE* (2005): empiiriline uurimus muutlikkuse ja defektide tiheduse seosest.
- *Refactoring: Improving the Design of Existing Code*, Martin Fowler (võtted juhusliku keerukusega tegelemiseks, kui see on tuvastatud).
