# 7.4 Tulemustelemeetria kui uus põhjatäht

## Ülevaade ja motivatsioon

See teema lõpetab 7. osa ja tegelikus mõttes lõpetab argumendi, mida kogu see raamat on ehitanud teemast 1.3 alates, ühe otsese väitega: kui generatiivne tehisintellekt muudab toore väljundi odavaks, lakkab **tulemuste [telemeetria](https://en.wikipedia.org/wiki/Telemetry)**, pidev instrumenteeritud tegelike tulemuste, mitte tegevuse ega väljundi mõõtmine, olemast üks hea praktika mitme seas ja muutub korraldavaks põhimõtteks, mille ümber mõõdikuprogramm tuleb ehitada. See pole siin esimest korda tutvustatud uus mõte. See on mõte, mida teema 1.3 tutvustas raamatu avaosas, nüüd esitatuna vajaliku, mitte lihtsalt eelistatava vastusena tehnoloogianihkele, mis on muutnud iga alternatiivi ohtlikumaks, kui see varem oli.

Loogika on otsene. Enne generatiivset tehisintellekti oli väljundi maht ebatäiuslik, kuid mitte väärtusetu vaeva ja lõdvalt väärtuse asendaja; meeskond, kes tarnis rohkem funktsioone, oli vähemalt teinud rohkem tööd, isegi kui see töö polnud alati õige. Generatiivne tehisintellekt katkestab ka selle lõdva seose: väljundi maht ei näita enam usaldusväärselt vaeva, sest tööriist suudab selle genereerida sekunditega, ja kindlasti ei näita see väärtust, sest teema 7.3 näitas, et paisutatud väljund võib eksisteerida koos halveneva kvaliteediga. Mõõdikud, mis selle nihke puutumatult üle elavad, on just need, mille poole ehitamist see raamat on avateemadest alates rõhutanud: läbilipsanud defektide määr (teema 5.1), funktsiooni omaksvõtt (teema 5.2), kliendi- ja äritulemused (teema 5.3), töökindlus (6. osa) ja arendajate heaolu (3. osa). Ükski neist ei sõltu sellest, kuidas aluseks olev kood toodeti; kõik mõõdavad seda, mis tegelikult tulemusena juhtus.

Suurte meeskondade jaoks on selle teema argumendil otsesed praktilised tagajärjed selle kohta, kuidas mõõdikuprogramm tuleks edaspidi ehitada ja ümber ehitada. Tehisintellekti kasutuselevõtu valguses inseneeria armatuurlaudu ümber kujundavad ettevõtted peaksid kaaluma investeeringut eriti selle teema kirjeldatud tulemustelemeetria taristu poole; valitsusorganisatsioonid, mis hindavad nii tehisintellekti tööriistu kui laiemaid tehnoloogiaprogramme, millesse need on põimitud, peaksid mõlemat mõõtma selle teema soovitatud sama tulemustelemeetria standardiga iga usaldusväärse tulevikukindla hindamise alusena.

## Põhiprintsiibid

- **Tulemustelemeetria muutub vajalikuks, mitte lihtsalt eelistatavaks, kui väljund on odav.** See on teema 1.3 alusprintsiip, nüüd kiireloomuline, mitte püüdluslik.
- **Mõõdikud, mis selle nihke üle elavad, on need, mille poole raamat on läbivalt ehitanud:** läbilipsanud defektid, omaksvõtt, äritulemused, töökindlus ja heaolu.
- **Peamiselt väljundimõõdikute ümber ehitatud mõõdikuprogramm on nüüd kohustus,** mitte lihtsalt suboptimaalne valik. Väljundimõõdikuid saab paisutada odavalt ja kiiresti mastaabis.
- **Tulemustelemeetria nõuab tõelist investeeringut:** instrumenteerimist, kannatlikkust aeglasema signaali suhtes ja organisatsiooni distsipliini seista vastu tõmbele kiiremate, odavamate, kuid nüüd ebausaldusväärsete väljundimõõdikute poole.
- **See põhimõte elab üle iga konkreetse tehisintellekti tööriista ja tarnija.** See on kestev vastus kestvale nihkele väljundi tähenduses, mitte ajutine kohandus mööduvale trendile.

## Soovitused

### Auditeerige oma mõõdikuinvesteeringu suhe: tulemustelemeetria versus väljundi jälgimine

Arvutage ligikaudu, milline osa teie praegusest mõõdikute taristust, instrumenteerimisvaevast, armatuurlaua pinnast ja ülevaatuskoosolekute ajast läheb tulemusmõõdikutele (5. osa, 6. osa, arendajate heaolu 3. osast) versus väljundi ja tegevuse mõõdikutele (juurutuste arv, commit'ide maht, pull requestide läbilaskevõime). Kui domineerib väljundi jälgimine, on see suhe ise selle teema argumendi järgi nüüd kohustus ja selle ümbertasakaalustamine on selle teema soovitatud suurima mõjuga muudatus.

### Investeerige tulemustelemeetria taristusse teadlikult kui esmaklassilisse inseneeriainvesteeringusse

Tulemuste mõõtmine, funktsiooni omaksvõtu jälgimine, äritulemuste korrelatsioon (teema 5.3), töökindluse instrumenteerimine (6. osa), nõuab tõelist jooksvat inseneeriainvesteeringut, mida paljud organisatsioonid on ajalooliselt alarahastanud võrreldes suhteliselt odavate ja lihtsate väljundimõõdikutega, mis domineerivad tänastes paljudes armatuurlaudades. Käsitlege seda taristuinvesteeringut sama tõsiselt, kui raamat käsitleb mis tahes muud olulist inseneeriavõimekust, mitte teisejärgulise murena tehisintellekti tööriistainvesteeringu enda järel.

### Aktsepteerige ja edastage, et tulemustelemeetria on aeglasem, ja ehitage selle suhtes kannatlikkus oma organisatsiooni ootustesse

Tulemusmõõdikud on peaaegu olemuslikult väljundimõõdikutest mahajäävamad ja mürarikkamad (teema 1.3 eel- ja järelindikaatorite eristus, teema 1.6 statistiline ettevaatus). Organisatsioon, mis on harjunud väljundinumbri tõusu jälgimise kiire rahuldava tagasisidega, peab ehitama tõelist kannatlikkust tulemustelemeetria aeglasema ausama signaali suhtes ja juhtkond peab seda kannatlikkust aktiivselt edastama ja eeskujuks olema, mitte refleksiivselt haarama kiirema, nüüd ebausaldusväärse alternatiivi järele surve all kiireid tulemusi näidata.

### Kasutage seda nihet võimalusena tõeliselt vananenud väljundimõõdikute kõrvaldamiseks, mitte ainult tulemusmõõdikute lisamiseks nende kõrvale

Järgides teema 1.1 distsipliini kõrvaldada mõõdikud, mis enam oma kohta ei teeni, kasutage seda hetke teadliku võimalusena eemaldada väljundi ja tegevuse mõõdikud, mille see nihe on spetsiaalselt väärtusetuks muutnud, selle asemel et lihtsalt lisada tulemusmõõdikuid muutumatu olemasoleva armatuurlaua peale. Armatuurlaud, mis hoiab iga vana väljundimõõdiku ja poldib külge uued tulemusmõõdikud, paisub paisunuks, mitte ei parane tõeliselt.

### Käsitlege tulemustelemeetria investeeringut kestvana, sõltumatuna ühestki konkreetsest tehisintellekti tööriistast ega tarnijasuhtest

Ehitage tulemustelemeetria taristu püsiva organisatsiooni võimekusena, mitte reaktsioonina sellele, millist tehisintellekti tööriista teie organisatsioon juhtub sel aastal kasutama. See põhimõte ja selle nõutav taristu elavad üle iga konkreetse tarnijasuhte või tööriistapõlvkonna ning selle ehitamine kestva võimekusena kaitseb teie mõõdikuprogrammi järgmise tehnoloogianihke vastu sama palju kui praeguse vastu.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Väljundimõõdikute domineerimisega armatuurlaud | Kiire odav tagasiside; tuttav enamikule organisatsioonidele | Nüüd aktiivselt ebausaldusväärne, arvestades generatiivse tehisintellekti mõju väljundi kulule |
| Tulemustelemeetria domineerimisega armatuurlaud | Selle nihke suhtes vastupidav; mõõdab tegelikult olulist | Aeglasem mürarikkam signaal; nõuab päris instrumenteerimisinvesteeringut |
| Tulemusmõõdikute lisamine muutmata väljundimõõdikute kõrvale | Järkjärguline, vähem häiriv | Toodab armatuurlaua paisumist, mitte tõelist paranemist |
| Täielik teadlik ümbertasakaalustamine tulemustelemeetria poole | Tegeleb nihkega otse ja täielikult | Nõuab suurimat organisatsiooni- ja investeeringumuudatust |

Keskne pinge on tegelikus mõttes sama, millega see raamat teemas 1.3 avas, nüüd teritatuna kõige kiireloomulisemaks vormiks: **kiire tuttav tagasiside versus aeglasem aus signaal**. Väljundimõõdikuid on alati olnud lihtsam ja kiirem toota; selle teema argument on, et generatiivne tehisintellekt on nihutanud selle kompromissi lihtsalt suboptimaalsest aktiivselt ohtlikuks. Lahendage pinge viisil, mida raamat on avateemast alates soovitanud: kaaluge otsustavalt tulemuste poole, aktsepteerige tõelise väärtuse mõõtmisega kaasnev aeglasem tagasiside ja käsitlege selle aeglasema tagasiside ebamugavust millegi tegeliku, mitte lihtsalt mugava mõõtmise ausa hinnana.

## Küsimused meeskonnaga arutamiseks

1. **Milline osa meie praegusest mõõdikute taristust ja armatuurlaua tähelepanust läheb tulemusmõõdikutele versus väljundi ja tegevuse mõõdikutele?** Arvutage see suhe ausalt; enamik organisatsioone leiab esmakordsel hindamisel, et see on väljundile kaldu rohkem, kui nad oleks arvanud.

2. **Millist konkreetset tulemustelemeetria taristuinvesteeringut oleme edasi lükanud kiirema odavama väljundi jälgimise kasuks?** Nimetage konkreetne näide (funktsiooni omaksvõtu instrumenteerimine, äritulemuste korrelatsiooni tööriistad) ja arutage, mida oleks vaja selle tegelikuks ehitamiseks.

3. **Kas meie organisatsioon on ehitanud tõelise kannatlikkuse tulemustelemeetria aeglasema tagasiside suhtes või tõmbab surve kiirete tulemuste järele meid ikka tagasi kiiremate, kuid nüüd ebausaldusväärsete väljundimõõdikute poole?** Olge aus selle mustri suhtes oma hiljutises aruandluses ja ülevaatuskoosolekutel.

4. **Milline meie praeguse armatuurlaua väljundi või tegevuse mõõdik on tõeline kandidaat kõrvaldamisele, kui selle teema argument kehtib nüüd spetsiaalselt selle kohta?** Tehke kindlaks vähemalt üks ja arutage, mis peaks selle asendama, selle asemel et jätta lihtsalt lünk.

5. **Kui meie tehisintellekti tööriistade tarnija või praegune tehisintellekti koodiabiliste põlvkond muutuks järgmisel aastal dramaatiliselt, kas meie mõõdikuprogramm peaks ikka vastu?** See testib, kas teie tulemustelemeetria investeering on tõeliselt kestev, ehitatud püsiva võimekusena, või lihtsalt reaktsioon teie praegusele tööriistade olukorrale.

6. **Milline näeks meie organisatsiooni jaoks välja selle teema argumendile täielik pühendumine, tasakaalustades oma mõõdikuinvesteeringu otsustavalt, mitte järk-järgult tulemuste poole?** Visandage see konkreetselt, selle asemel et jätta see abstraktseks; lõhe praeguse seisu ja selle nägemuse vahel on teie organisatsiooni tegelik tegevuskava selle nihkega tegelemiseks.

## Sektori vaade

**Idufirma.** Tulemustelemeetria ehitamine varakult, enne kui väljundimõõdikutel on olnud võimalus saada sügavalt juurdunud organisatsiooniharjumuseks, on tõeliselt lihtsam kui selle hilisem sisseviimine. Noorel ettevõttel, mis võtab tehisintellekti koodiabi omaks algusest peale, on tõeline võimalus ehitada oma mõõdikuprogramm tulemus ees, selle asemel et vajada olemasoleva väljundimõõdikutega domineeritud kultuuri lahtiharutamist.

**Väikeettevõte.** Keskendage tulemustelemeetria investeering ühele tulemusmõõdikule, mis peegeldab kõige otsemalt ellujäämist ja kasvu (teema 5.3), selle asemel et üritada põhjalikku instrumenteerimist igas selle raamatu käsitletud tulemuskategoorias. Tagasihoidlik keskendunud tulemustelemeetria investeering ületab põhjaliku väljundimõõdikute armatuurlaua, mille see teema on nüüd spetsiaalselt väärtusetuks muutnud.

**Suurettevõte.** Selle teema soovitatud ümbertasakaalustamine on selles mahus tõeline oluline organisatsiooniline muudatus, mis tõenäoliselt nõuab juhtkonna toetust ja mitmekvartalilist investeeringuplaani. Käsitlege seda sama tõsiselt kui mis tahes muud selle raamatu käsitletud suurt taristuinvesteeringut ja kasutage teemade 7.1 ja 7.3 konkreetseid näiteid, mõõdikute inflatsiooni ja kvaliteedi lahjenemist, mille ümbertasakaalustatud armatuurlaud oleks varem tabanud, investeeringu sisemise põhjenduse ehitamiseks.

**Valitsus.** Peamiselt tarne ja väljundimõõdikute (tarnitud funktsioonid, tähtajas) järgi hinnatud valitsuse tehnoloogiaprogrammid on üha enam haavatavad täpselt selle skepsise suhtes, mida kirjeldas teema 5.3, ja selle teema argument teravdab seda haavatavust veelgi, kui tehisintellekti tööriistade kasutuselevõtt levib laiemas tööstuses, kust valitsusametid värbavad ja millega neid võrreldakse. Ehitage tulemustelemeetria avaliku aruandluse ja eelarve põhjendamise peamiseks aluseks, positsioneerides oma organisatsiooni selle nihke ette, mitte taha.

## Näited

**Ettevõte.** Tarkvarafirma inseneeriajuhtkond, mida ajendas otse teema 7.1 finantstehnoloogia näites kirjeldatud mõõdikute inflatsiooni peaaegu-õnnetus, tegi oma mõõdikuinvesteeringu suhte täieliku auditi ja leidis, et peaaegu 70% selle armatuurlaua pinnast ja instrumenteerimisvaevast oli pühendatud väljundi ja tegevuse mõõdikutele, ainult tagasihoidliku ebajärjekindla investeeringuga tulemustelemeetriasse. Järgmise aasta jooksul tasakaalustas ettevõte selle suhte teadlikult ümber, kõrvaldades mitu väljundimõõdikut, mille teema 7.1 audit oli märkinud kõige avatumateks, ja investeerides vabanenud võimsuse funktsiooni omaksvõtu ja äritulemuste instrumenteerimisse (teemad 5.2, 5.3). Järgmise aasta juhatuse koosolekul esitatud uut armatuurlauda tunnustas sama varem skeptiline juhatuse liige selgelt kui oluliselt usaldusväärsemat alust inseneeriainvesteeringu hindamiseks kui selle asendatud väljundikeskne versioon.

**Valitsus.** Riiklik digiteenuste amet, mis ehitas uue inseneeria mõõdikute programmi nullist just sellepärast, et selle eelmine väljundimõõdikutega domineeritud armatuurlaud oli tekitanud püsiva seadusandliku skepsise, võttis selle teema põhimõtte selgelt omaks oma asutava kujundusotsusena: tulemustelemeetria, kodaniku ooteaeg, teenuse lõpuleviimise määr, läbilipsanud defektide määr, saab olema kogu avaliku aruandluse peamine alus, väljundi ja tarne mõõdikud jäävad alles ainult sisemiste diagnostiliste vahenditena, mitte kunagi väliselt esitatava peamise tõendina. See tulemus ees kujundus, mis ehitati teadlikult selle osa kirjeldatud generatiivse tehisintellekti nihke valguses, andis ameti aruandlusele järelevalvekomisjoni silmis kestvuse ja usaldusväärsuse, mida selle eelkäija, mis oli ehitatud varasema põlvkonna väljundimõõdikute eelduste ümber, polnud kunagi saavutanud.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Tulemustelemeetriale otsustava pühendumise tasuvus on mõõdikuprogramm, mis püsib usaldusväärne ja tõsiselt võetav läbi praeguse tehnoloogianihke ja kõige, mis tuleb pärast seda, mitte selline, mis vajab uut olulist ümbertegemist järgmisel korral, kui mingi tulevane tehnoloogiamuutus väljundi odavaks muudab. Ülaltoodud tarkvarafirma näide näitab seda konkreetselt: ümbertasakaalustatud armatuurlaud parandas otse usaldusväärsust, mille varasem väljundikeskne versioon oli seadnud tõsisesse ohtu.

Omamise kogukulu on selle teema soovitatud tulemustelemeetria taristuinvesteering, suure organisatsiooni jaoks tõeliselt oluline mitmekvartaliline töö, mida kaalutakse kestva pikaajalise riski vastu, et mõõdikuprogramm muutub järk-järgult vähem usaldusväärseks, kui väljund jätkuvalt odavneb. See pole kulu, mida see raamat palub teil kergekäeliselt vastu võtta; see on otsene vajalik tagajärg sellele, et võtta teema 1.3 asutavat argumenti nii tõsiselt, kui raamatu see viimane osa teilt palub.

## Antimustrid ja lõksud

- **Selle nihke käsitlemine ainult järkjärgulist kohandust nõudvana, mitte tõelise ümbertasakaalustamisena:** alahindab muutuse ulatust, mille generatiivne tehisintellekt on väljundimõõdikute tähendusse toonud.
- **Tulemusmõõdikute lisamine muutumatu endiselt domineeriva väljundimõõdikute komplekti kõrvale:** toodab armatuurlaua paisumist, mitte selle teema nõutavat tõelist ümbertasakaalustamist.
- **Tulemustelemeetria investeeringu ehitamine reaktsioonina konkreetsele praegusele tehisintellekti tööriistale, mitte kestva võimekusena:** jätab organisatsiooni järgmisele tehnoloogianihkele samal viisil avatuks.
- **Organisatsiooni kannatlikkuse mitte ehitamine tulemustelemeetria aeglasema tagasiside suhtes:** riskib surve all kiirete tulemuste järele naasta kiiremate, kuid nüüd ebausaldusväärsete väljundimõõdikute juurde.
- **Väljundimõõdikute kõrvaldamine ilma tõelise tulemustelemeetria asenduseta:** jätab tõelise paranemise asemel mõõtmislünga.
- **Selle nihke esitamine osapooltele lihtsalt reaktsioonina tehisintellekti tööriistadele, mitte raamatu alusprintsiibi täitumisena:** alahindab argumendi kestvust ja üldisust.

## Küpsusmudel

- **Tase 1, algatamine:** Armatuurlaud on endiselt väljundimõõdikutega domineeritud, teadliku reaktsioonita selle osa kirjeldatud nihkele.
- **Tase 2, arendamine:** Mõned tulemusmõõdikud on lisatud, kuid üldine investeeringu suhe on endiselt väljundikeskne ja ühtegi mõõdikut pole teadlikult kõrvaldatud.
- **Tase 3, standardimine:** On tehtud teadlik audit ja ümbertasakaalustamine tulemustelemeetria poole ning tõeliselt vananenud väljundimõõdikud on kogu organisatsioonis kõrvaldatud.
- **Tase 4, haldamine:** Tulemustelemeetria taristut käsitletakse esmaklassilise jätkuva inseneeriainvesteeringuna ning organisatsiooni kannatlikkust selle aeglasema tagasiside suhtes kasvatatakse ja kaitstakse aktiivselt.
- **Tase 5, orkestreerimine:** Organisatsiooni mõõdikuprogrammi juhib tulemustelemeetria kui kestev püsiv kujunduspõhimõte, mis on osutunud vastupidavaks läbi praeguse tehnoloogianihke ja on selgelt ehitatud jääma vastupidavaks kõige ees, mis tuleb järgmisena.

## Arutelu ideed

1. Mis on meie tegelik praegune tulemusmõõdikute ja väljundimõõdikute investeeringu suhe?
2. Millise ühe väljundimõõdiku peaksime sel kvartalil kõrvaldama ja milline tulemusmõõdik peaks selle asendama?
3. Kus on organisatsiooni kannatamatus meid hiljuti tagasi tõmmanud kiiremate, kuid vähem usaldusväärsete väljundimõõdikute poole?
4. Kas meie tulemustelemeetria investeering on kestev või seotud spetsiaalselt meie praeguse tehisintellekti tööriistade olukorraga?
5. Mida oleks vaja, et pühenduda täielikult selle teema argumendile, mitte kohaneda järk-järgult?

## Peamised järeldused

- Tulemustelemeetria muutub **vajalikuks, mitte lihtsalt eelistatavaks**, kui generatiivne tehisintellekt muudab väljundi odavaks; see on teema 1.3 alusprintsiip, nüüd kiireloomuline.
- Mõõdikud, mis **selle nihke üle elavad**, on need, mille poole raamat on läbivalt ehitanud: läbilipsanud defektid, omaksvõtt, äritulemused, töökindlus ja heaolu.
- **Auditeerige ja tasakaalustage oma mõõdikuinvesteeringu suhe** teadlikult, kõrvaldades tõeliselt vananenud väljundimõõdikud, mitte ainult lisades nende kõrvale tulemusmõõdikuid.
- Ehitage organisatsiooni **kannatlikkus tulemustelemeetria aeglasema tagasiside suhtes** ja pange vastu surve all tõmbele tagasi kiiremate, kuid nüüd ebausaldusväärsete väljundimõõdikute poole.
- Ehitage see investeering **kestva võimekusena**, sõltumatuna ühestki konkreetsest tehisintellekti tööriistast ega tarnijast, kaitstes oma mõõdikuprogrammi nii tulevaste kui praeguse tehnoloogianihke vastu.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (tulemuspõhine mõõtmise alus, millele kogu see raamat ja see 7. osa lõputeema toetuvad).
- *Lean Analytics*, Alistair Croll ja Benjamin Yoskovitz (tegutsemiskõlblike ja edevusmõõdikute eristus, mida selle teema argument laiendab tehisintellekti ajastule).
- *The Innovator's Dilemma*, Clayton M. Christensen (üldine muster, kus väljakujunenud mõõdikud ja praktikad muutuvad pöördelise tehnoloogianihke all kohustusteks).
- *Measure What Matters*, John Doerr (tulemustele suunatud eesmärkide seadmine mõõdikuprogrammi korraldava põhimõttena, mudel, mis selle teema järgi peaks nüüd olema vaikevalik, mitte erand).
