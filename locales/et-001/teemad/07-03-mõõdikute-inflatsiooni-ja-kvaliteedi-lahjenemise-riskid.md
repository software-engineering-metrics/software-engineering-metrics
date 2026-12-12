# 7.3 Mõõdikute inflatsiooni ja kvaliteedi lahjenemise riskid

## Ülevaade ja motivatsioon

See teema nimetab otse ja konkreetselt kaks rikkeviisi, mille eest teema 7.1 hoiatas, et kogu selle raamatu raamistik peab nende vastu kaitsma, kui tehisintellekti abiga arendusest saab tavapraktika: **mõõdikute inflatsioon**, numbrid, mis tõusevad ilma vastava tegeliku väärtuseta, ja **kvaliteedi lahjenemine**, koodikvaliteedi järkjärguline õõnenemine, mis ületab tööstuse praeguse võime seda olemasolevate ülevaatus- ja testimispraktikate kaudu tuvastada. Need pole uued riskikategooriad, mida see raamat poleks juba nimetanud: mõõdikute inflatsioon on teema 1.2 Goodharti seadus ja teema 1.2 asendusmängimine mastaabis ning kvaliteedi lahjenemine on teema 4.2 katvuse ja tõhususe lõhe ja teema 5.1 läbilipsanud defektide mure, mõlemad süvenenud. Uus on kiirus ja ulatus, millega generatiivne tehisintellekt suudab toota mõlemad rikkeviisid korraga, kiiremini, kui enamiku organisatsioonide olemasolevad kaitsemõõdikud olid kavandatud tabama.

Konkreetne mehhanism, millega see teema tegeleb, on peen: tehisintellekti genereeritud kood näib väga sageli õige. See järgib tuttavaid idioome, kasutab usutavaid muutujanimesid ja läbib pealiskaudse lugemise palju usaldusväärsemalt kui tõeliselt hooletu inimese kirjutatud kood tavaliselt, just sellepärast, et seda treeniti tohutul õigena näiva koodi korpusel. See muudab tehisintellekti genereeritud defektid inimülevaatajale raskemini tabatavaks sellise mustrituvastusliku „kas see näeb õige välja" ülevaatuse abil, mis püüab paljud inimese sisse toodud vead, sest tehisintellekti genereeritud versioon on statistilises mõttes optimeeritud just näima õige, olenemata sellest, kas ta tegelikult on.

Suurte meeskondade jaoks kuhjuvad selle teema riskid mastaabiga viisil, mis peaks eriti ettevõtteid ja valitsusorganisatsioone muretsema panema: mõõdikute inflatsioon kümnetes meeskondades korraga võib toota organisatsiooniülese vale signaali paranenud tootlikkusest, mille lahtiharutamine võtab märkimisväärselt aega ja analüüsi, täpselt nagu näitas teema 7.1 finantstehnoloogia näide. Tuvastamisvõimet ületav kvaliteedi lahjenemine on veelgi tõsisem reguleeritud, ohutuskriitilistes või avaliku usalduse kontekstides, kus tootmisse jõudnud avastamata defekti hinnal on tagajärgi, mis ulatuvad vahetust inseneeria murest palju kaugemale.

## Põhiprintsiibid

- **Mõõdikute inflatsioon ja kvaliteedi lahjenemine on selle raamatu juba nimetatud riskide süvenenud versioonid,** mitte täiesti uued kategooriad; olemasolevad kaitsemõõdikud kehtivad endiselt, kuid peavad rohkem pingutama.
- **Tehisintellekti genereeritud koodi „näib õige" omadus muudab selle inimese mustrituvastusliku ülevaatuse jaoks spetsiifiliselt raskemaks peente defektide tabamisel.** See on tavalisest inimveast erinev risk.
- **Selle nihke kiirus võib ületada organisatsiooni võime oma kaitsemõõdikuid kohandada,** tekitades tõelise ajaliselt piiratud kokkupuuteakna.
- **Olemasolevad kvaliteedimõõdikud (4. osa) jäävad väärtuslikuks, kuid võivad vajada ümberkalibreerimist,** mitte asendamist, selle uue riskiprofiili valguses.
- **Tuvastamisvõimekus ise vajab teadlikku investeeringut,** sest selle raamatu käsitletud ülevaatus- ja testimispraktikad kavandati enne, kui see konkreetne risk sellises mastaabis eksisteeris.

## Soovitused

### Kalibreerige muudatuste ebaõnnestumise määra ja läbilipsanud defektide läved tehisintellekti rohke töö jaoks ümber

Kus meeskond või koodiala on tehisintellekti abi intensiivselt omaks võtnud, rakendage teema 2.10 ja teema 5.1 tõsidusega kaalutud jälgimist kõrgendatud tundlikkusega, vähemalt seni, kuni teie organisatsioon on kogunud piisavalt tõendeid (teema 7.2), et teada, kas ajalooline seos nende mõõdikute ja tegeliku riski vahel kehtib spetsiaalselt tehisintellekti abiga töö puhul endiselt muutumatult. Käsitlege seda ümberkalibreerimist ajutise tõendeid koguva hoiakuna, mitte püsiva uurimata eeldusena kummaski suunas.

### Investeerige spetsiaalselt tuvastamisvõimekusse, mis peab „näib õige" probleemile vastu

Traditsiooniline koodiülevaatus, mis toetub tugevalt ülevaataja mustrituvastusele selles, mis näib õige, on usutava välimusega, kuid peenelt ebakorrektse tehisintellekti genereeritud koodi vastu spetsiifiliselt nõrgenenud. Investeerige vastavalt rohkem tuvastamismeetoditesse, mis ei toetu visuaalsele mustrituvastusele: [mutatsioonitestimine](https://en.wikipedia.org/wiki/Mutation_testing) (teema 4.2), mis testib tegelikku käitumist, mitte välimust, ning omadus- või invariandipõhine testimine, mis kontrollib loogilist korrektsust, mitte pealiskaudset usutavust, muutuvad mõlemad just selle nihke tõttu ebaproportsionaalselt väärtuslikumaks.

### Jälgige mõõdikute inflatsiooni kogu tarne torujuhtmes, mitte ainult koodi genereerimise kohas

Tehisintellekti abiga arendusest tulenev mõõdikute inflatsioon ei piirdu kodeerimise etapiga; see võib levida kogu tsükliaja ahelas (teema 2.6): suurem tehisintellekti genereeritud pull requestide maht võib paisutada pull requestide läbilaskevõime mõõdikuid (teema 2.9), samal ajal kui kasulik signaal, mida mõõdik algselt pidi tabama (tõeline meeskonna läbilaskevõime), püsib tasane või isegi langeb, kui ülevaatuskoormus ja parandamise kulu on korralikult arvesse võetud. Auditeerige kogu oma mõõdikukomplekti selle levimismustri suhtes, mitte ainult kõige ilmsemaid otseseid tehisintellektiga seotud mõõdikuid.

### Ehitage selge ajaliselt piiratud ümberkalibreerimise plaan, mitte püsiv kahtlustav hoiak

Selle teema soovitatud kõrgendatud kontroll on kohane aktiivse kasutuselevõtu ja ebakindluse perioodil, kuid sellest ei tohiks saada püsiv uurimata maks tehisintellekti abiga tööle lõputult. Kui teie organisatsioon kogub teema 7.2 mõõtmisdistsipliini kaudu tõelisi tõendeid, muutke läved ja kaitsemõõdikud selle põhjal, mida tõendid tegelikult näitavad, pingutades veelgi seal, kus risk kinnitub, lõdvendades seal, kus ei kinnitu, selle asemel et riski kas täielikult eirata või käsitleda iga tehisintellekti abiga koodi püsiva eristamata kahtlusega olenemata kogunevatest tõenditest.

### Edastage see risk läbipaistvalt, mitte põhjendusena tehisintellekti kasutuselevõtule vastu seista

Raamige selle teema juhised tõeliselt väärtusliku uue võimekuse riskijuhtimisena, mitte argumendina tehisintellekti abiga arenduse vastu üldiselt. Organisatsioon, mis edastab need konkreetsed nimetatud riskid selgelt ja ehitab nende vastu proportsionaalsed kaitsemõõdikud, täpselt nagu see raamat soovitab iga muu käsitletud mõõdiku ja võtte puhul, võtab tehisintellekti abi kasutusele ohutumalt ja jätkusuutlikumalt kui see, mis kas eirab riski või käsitleb seda põhjusena seista pimesi vastu tõeliselt kasulikule tööriistakomplektile.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ümberkalibreerimiseta, tehisintellekti abiga töö käsitlemine inimese kirjutatud koodiga identselt | Lihtne, protsessimuutust pole | Jätab märkamata konkreetse tõendite viidatud kõrgendatud riskiprofiili |
| Kogu tehisintellekti abiga koodi pimesi püsiv kõrgendatud kontroll | Maksimeerib lühiajalist riski vähendamist | Jätkusuutmatu maks tõeliselt väärtuslikule võimekusele; eirab kogunevaid tõendeid |
| Ajaliselt piiratud tõenditel põhinev ümberkalibreerimine | Tasakaalustab riskijuhtimise jätkusuutliku kasutuselevõtuga | Nõuab pidevat mõõtmisdistsipliini (teema 7.2), et teada, millal kontrolli lõdvendada |
| Investeering „näib õige" defektidele vastupidavatesse tuvastamismeetoditesse | Tegeleb konkreetse uue riskiga otse ja kestvalt | Nõuab ettemakstud investeeringut mutatsiooni- ja omaduspõhise testimise taristusse |

Keskne pinge on **ettevaatus versus kasutuselevõtu kiirus**. Liigne püsiv ettevaatus raiskab suure osa tehisintellekti abiga arenduse tegelikust väärtusest; ebapiisav ettevaatus riskib selle teema nimetatud mõõdikute inflatsiooni ja kvaliteedi lahjenemisega, potentsiaalselt märkimisväärses mastaabis enne tuvastamist. Lahendage pinge selle teema soovitatud ajaliselt piiratud tõenditel põhineva lähenemisega: kõrgendatud kontroll praegu, kalibreerituna alla- või ülespoole, kui teema 7.2 mõõtmisdistsipliinist koguneb päris tõendeid, mitte püsiva pimesi poliitika ega uurimata eeldusega, et midagi pole muutunud.

## Küsimused meeskonnaga arutamiseks

1. **Kas oleme oma muudatuste ebaõnnestumise määra või läbilipsanud defektide lävesid tehisintellekti rohke töö jaoks ümber kalibreerinud või rakendame muutmata tehisintellekti-eelse ajastu lävesid?** Kui muutmata, arutage, kas see peegeldab teadlikku tõenditel põhinevat otsust või lihtsalt tähelepanu puudumist küsimusele.

2. **Kas meil on tuvastamismeetodeid, nagu mutatsioonitestimine, mis ei toetu ülevaataja visuaalsele mustrituvastusele, või sõltub meie ülevaatusprotsess täielikult inimsilmadest, mis hindavad, kas kood „näeb õige välja"?** See on konkreetne haavatavus, mille see teema tuvastab; hinnake ausalt oma praegust tuvastamisvõimekust selle suhtes.

3. **Kas mõõdikute inflatsioon on levinud kodeerimise etapist kaugemale meie pull requesti või juurutuse mõõdikutesse ja kas me praegu märkaksime, kui see oleks?** Käige läbi oma kogu tsükliaja ahel, otsides seda levimismustrit, mitte ainult kõige ilmsemat lähtepunkti.

4. **Kas meie praegune kõrgendatud tehisintellekti abiga koodi kontroll, kui üldse, põhineb kogunenud tõenditel või on see uurimata määramata vaikeväärtus, mida pole kunagi uuesti kaalutud?** Arutage, millised tõendid peaksid kogunema, enne kui kaaluksite praeguste kaitsemõõdikute lõdvendamist või edasist pingutamist.

5. **Kuidas me selle teema riske sisemiselt edastame: ettevaatuse ja proportsionaalsete kaitsemõõdikute põhjusena või kaudse argumendina tehisintellekti kasutuselevõtu vastu üldiselt?** Olge aus selle suhtes, kuidas see vestlus teie meeskonnas tegelikult maandub, sest pimesi vastuseisuna tajutud sõnum annab harva selle teema soovitatud proportsionaalse tõenditel põhineva vastuse.

6. **Milline näeks meie organisatsiooni jaoks välja alles märkimisväärses mastaabis avastamine, et nii mõõdikute inflatsioon kui kvaliteedi lahjenemine olid toimunud korraga ja avastamata?** Seda konkreetset, mõnevõrra ebamugavat stsenaariumi tasub nimetada selgelt kui konkreetset ebaõnnestumist, mille ennetamiseks selle teema kaitsemõõdikud on ehitatud.

## Sektori vaade

**Idufirma.** Kiire kasutuselevõtt piiratud ülevaatuse võimekusega teeb selle teema riskid väikese meeskonna jaoks eriti teravaks; „näib õige" tuvastamisprobleemi on raskem tabada vähemate ja vähem spetsialiseerunud ülevaatajatega. Investeerige varakult vähemalt kergesse mutatsioonitestimisse oma kõige kriitilisematel kooditeedel, isegi kui põhjalik katvus pole veel saavutatav.

**Väikeettevõte.** Ametlikud ümberkalibreerimise protsessid on selles mahus tõenäoliselt ebavajalikud, kuid lihtne selge teadlikkus sellest, et tehisintellekti genereeritud kood väärib tavapärasest veidi skeptilisemat lugemist, just sellepärast, et see kipub näima enesekindlamalt õige, kui see tegelikult olla võib, ei maksa midagi ja tegeleb otse selle teema põhimurega.

**Suurettevõte.** Mõõdikute inflatsioon ja kvaliteedi lahjenemine kuhjuvad mõlemad mastaabis märkimisväärselt, sest vale signaal või avastamata kvaliteediprobleem kümnetes meeskondades korraga on palju tagajärjekam ja palju raskemini lahtiharutatav kui sama probleem ühes meeskonnas. Investeerige teadlikult organisatsiooniülestesse tuvastamisvõimekuse uuendustesse (mutatsioonitestimise taristu, omaduspõhise testimise kasutuselevõtt) ja selle teema soovitatud ajaliselt piiratud ümberkalibreerimise distsipliini, jälgituna keskselt.

**Valitsus.** Avastamata kvaliteedi lahjenemise tagajärjed on eriti tõsised valitsussüsteemides levinud reguleeritud, ohutuskriitilistes või avaliku usalduse kontekstides. Rakendage kõrgendatud tõenditel põhinevat kontrolli spetsiaalselt tehisintellekti abiga muudatustele suure tagajärjega kooditeedel (teema 6.4 kokkupuute ja ärakasutatavuse kaalumise loogika kehtib siin sarnaselt) ning olge valmis näitama audiitorile või järelevalveorganile, milline tuvastamisvõimekus selle konkreetse riski vastu täpselt olemas on.

## Näited

**Ettevõte.** Kindlustusfirma kahjukäsitluse inseneriameeskond võttis laialt omaks tehisintellekti koodiabi ja kuus kuud hiljem märkas läbilipsanud defektide järkjärgulist, kuid mõõdetavat kasvu spetsiaalselt keerukas tingimusloogikas, seda liiki koodis, kus peenelt vale piirjuhtumite käsitlus on tehisintellekti tööriistadele kõige lihtsam usutavalt genereerida ja ülevaatajale üksi vaatlusega kõige raskem tabada. Uurimine kinnitas selle teema kirjeldatud „näib õige" mustrit: vigane kood oli järjepidevalt kasutanud idiomaatilisi tuttava välimusega mustreid, mis läbisid ülevaatuse, käivitamata sellist kontrolli, mille ilmselgelt ebatavaline või kohmakas inimese kirjutatud koodijupp oleks võinud saada. Meeskonna vastus suunas mutatsioonitestimise spetsiaalselt keerukale tingimusloogikale kogu ettevõttes, pealiskaudse usutavuse probleemile vastupidava tuvastamismeetodina, ja mõõtis selle konkreetse defektikategooria olulist vähenemist kahe kvartali jooksul.

**Valitsus.** Maksuamet, mis piloteeris tehisintellekti abiga arendust osa arvutusmootori hooldustöö jaoks, ehitas algusest peale sisse selle teema soovitatud ajaliselt piiratud ümberkalibreerimise distsipliini, seades selge kuuekuulise tõendite kogumise perioodi kõrgendatud ülevaatusnõuetega spetsiaalselt arvutusloogika tehisintellekti abiga muudatuste jaoks. Kogutud tõendid ei näidanud hästi piiritletud kitsaste muudatuste puhul statistiliselt tähendusrikast erinevust defektimääras, kuid kinnitasid kõrgendatud riski laiemate arhitektuuriliselt olulisemate tehisintellekti abiga muudatuste puhul. Ameti sellest tulenev poliitika lõdvendas kõrgendatud kontrolli kitsaste muudatuste kategoorias, säilitades ja isegi tugevdades seda arhitektuuriliselt oluliste muudatuste puhul, proportsionaalne tõenditel põhinev tulemus, mida poleks andnud ei „ümberkalibreerimata" ega „pimesi püsiva kontrolli" äärmus.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Mõõdikute inflatsiooni ja kvaliteedi lahjenemise teadliku vältimise tasuvus on just selle stsenaariumi vältimine, mida näitab ülaltoodud kindlustusfirma näide: avastamata järk-järgult kuhjuv kvaliteediprobleem, mille avastamine ja parandamine tagantjärele maksab palju rohkem, kui oleks ennetavalt maksnud tuvastamisinvesteering, spetsiaalselt suurima riskiga koodile suunatud mutatsioonitestimise taristu.

Omamise kogukulu sisaldab selle teema soovitatud tuvastamisvõimekuse investeeringut ja tõenditel põhineva ümberkalibreerimise pidevat distsipliini kummagi äärmuse, püsiva kahtlustamise või püsiva tähelepanematuse asemel. See kulu on tagasihoidlik ja ajaliselt piiratud võrreldes riskiga, et märkimisväärne mastaabis kvaliteediprobleem jääb avastamata just sellepärast, et see oli konstrueeritud, nende tööriistade koodi genereerimise olemuse tõttu, näima õige juba olemasolevatele organisatsiooni ülevaatusprotsessidele.

## Antimustrid ja lõksud

- **Tehisintellekti-eelse ajastu lävede ja tuvastamismeetodite rakendamine muutmata:** jätab märkamata konkreetse tõendite viidatud kõrgendatud riskiprofiili.
- **Täielik toetumine inimese mustrituvastuslikule ülevaatusele tehisintellekti genereeritud koodi puhul:** spetsiifiliselt haavatav „näib õige" probleemile, mille see teema tuvastab.
- **Mõõdikute inflatsiooni levimise märkamata jätmine koodi genereerimise kohast kaugemale:** vale signaal võib avastamata levida kogu tarne torujuhtmes.
- **Püsiv uurimata pimesi kontroll ilma tõenditel põhineva ümberkalibreerimiseta:** raiskab jätkusuutmatult suure osa tehisintellekti abiga arenduse tegelikust väärtusest.
- **Selle teema riskide edastamine pimesi vastuseisuna tehisintellekti kasutuselevõtule, mitte proportsionaalse riskijuhtimisena:** õõnestab nii ohutust kui kasutuselevõttu.
- **Selle uue riskiprofiili vastu spetsiaalselt suunatud tuvastamisvõimekuse investeeringu puudumine:** jätab organisatsiooni sõltuma ülevaatusmeetoditest, mis on selle teema järgi selle vastu spetsiifiliselt nõrgenenud.

## Küpsusmudel

- **Tase 1, algatamine:** Tehisintellekti abiga arendusele omast mõõdikute inflatsiooni ega kvaliteedi lahjenemise riski ei teadvustata; olemasolevaid kaitsemõõdikuid ja tuvastamismeetodeid rakendatakse muutmata.
- **Tase 2, arendamine:** Mingi teadlikkus on olemas, kuid ümberkalibreerimine on juhuslik ja selle riskiga seotud tuvastamisvõimekuse investeeringut pole tehtud.
- **Tase 3, standardimine:** Tehisintellekti abiga tööle rakendatakse järjepidevalt ümberkalibreeritud lävesid ja „näib õige" probleemile vastupidavaid tuvastamismeetodeid (mutatsiooni- ja omaduspõhine testimine).
- **Tase 4, haldamine:** Ajaliselt piiratud tõenditel põhinev ümberkalibreerimise distsipliin kohandab aktiivselt kontrolli kogunenud andmete põhjal ja mõõdikute inflatsiooni levimist jälgitakse aktiivselt kogu torujuhtmes.
- **Tase 5, orkestreerimine:** Organisatsioonil on tehisintellekti abiga arenduse suhtes küps proportsionaalne pidevalt arenev riskijuhtimise hoiak, mida edastatakse läbipaistvalt ja mis ei raiska väärtust liigse ettevaatusega ega jäta organisatsiooni avastamata kvaliteedi lahjenemise ette.

## Arutelu ideed

1. Kas oleme näinud oma tehisintellekti abiga koodis mingeid varajasi tõendeid „näib õige" defektimustrist?
2. Milline tuvastamismeetod tegeleks meie puhul kõige otsemalt selle teema konkreetse riskiga?
3. Kas tehisintellekti abist tulenev mõõdikute inflatsioon on levinud mõnda meie allavoolu torujuhtme mõõdikusse?
4. Kas meie praegune tehisintellekti abiga koodi kontroll põhineb tõenditel või on see uurimata vaikeväärtus?
5. Kuidas võtab meie meeskond selle teema juhiseid tegelikult vastu: riskijuhtimisena või vastuseisuna tehisintellekti kasutuselevõtule?

## Peamised järeldused

- Mõõdikute inflatsioon ja kvaliteedi lahjenemine on **raamatus juba nimetatud riskide süvenenud versioonid**, mis nõuavad olemasolevatelt kaitsemõõdikutelt suuremat pingutust, mitte täiesti uusi raamistikke.
- Tehisintellekti genereeritud koodi kalduvus **„näida õige"** nõrgendab spetsiifiliselt traditsioonilist mustrituvastuslikku inimese koodiülevaatust.
- Investeerige **pealiskaudsele usutavusele vastupidavatesse tuvastamismeetoditesse**, eriti mutatsiooni- ja omaduspõhisesse testimisse.
- Rakendage **ajaliselt piiratud tõenditel põhinevat ümberkalibreerimise** hoiakut, mitte püsivat pimesi kahtlust ega püsivat uurimata usaldust.
- **Edastage see risk proportsionaalse riskijuhtimisena**, mitte argumendina tehisintellekti kasutuselevõtu vastu, et toetada nii ohutust kui jätkusuutlikku kasutust.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (kiiruse ja stabiilsuse paarimise distsipliin, mida see teema rakendab uuele riskikategooriale).
- Jia, Yue ja Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): tuvastamismeetod, mille see teema väidab muutuvat ebaproportsionaalselt väärtuslikuks.
- GitHubi uurimistöö tehisintellekti paarisprogrammeerimise ja arendaja tootlikkuse kohta (tööstuse andmed tehisintellekti abiga arenduse tulemuste ja riskide kohta).
- *The Tyranny of Metrics*, Jerry Z. Muller (mõõdikufiksatsioon ja mängimise risk, otse asjakohane selle teema nimetatud mõõdikute inflatsiooni mure jaoks).
