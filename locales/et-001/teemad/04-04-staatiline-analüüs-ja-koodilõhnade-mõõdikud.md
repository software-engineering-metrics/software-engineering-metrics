# 4.4 Staatiline analüüs ja koodilõhnade mõõdikud

## Ülevaade ja motivatsioon

**[Staatilise analüüsi](https://en.wikipedia.org/wiki/Static_program_analysis)** tööriistad skannivad lähtekoodi seda käivitamata, märkides mustreid, mis teadaolevalt korreleeruvad defektide, turvanõrkuste või hooldatavuse probleemidega: kättesaamatu kood, sulgemata ressursid, kahtlased tüübiteisendused, dubleeritud loogika ja laiem **koodilõhnade** kategooria, struktuurimustrid, mis pole tingimata vead, kuid kipuvad tegema koodi raskemini mõistetavaks, testitavaks või ohutult muudetavaks. Staatiline analüüs on automatiseeritud pidev kiht selle osa teiste teemade sihipärasemate mõõdikute all, jooksutades igal commit'il ja tuues probleemid pinnale hetkel, mil need sisse tuuakse, selle asemel et oodata perioodilist auditit.

Selle teema keskne mure on lõhe selle vahel, mida staatilise analüüsi tööriistad teatavad ja mis tegelikult loeb. Tööriist võib märkida suurel koodibaasil tuhandeid leide ja leidude arv üksi on halb mõõdik, sest see segab triviaalsed stiilieelistused tõelise tõsise riskiga ja seda saab vähendada nii summutamise kui ka päris parandustega. Staatilise analüüsi väärtus ei tule toorest leidude arvust, vaid sellest, kui hästi organisatsioon tõsidust sorteerib, ennetab tagasiminekut ja peab vastu kiusatusele käsitleda tööriista otsustust inimülevaatuse asendusena, mitte täiendusena.

Suurte meeskondade jaoks on staatiline analüüs ainus praktiline viis jõustada koodikvaliteedi ja turbehügieeni baastaset koodibaasis, mis on suurem, kui ükski meeskond suudab täielikult käsitsi üle vaadata. Turvalise kodeerimise praktikate vastavusnõuetega sageli silmitsi seisvad ettevõtted ja valitsusorganisatsioonid sõltuvad staatilisest analüüsist kui dokumenteeritud auditeeritavast tõendist, et kontrolli baastaset rakendati järjepidevalt, mitte ainult siis, kui inimülevaataja juhtumisi probleemi märkas.

## Põhiprintsiibid

- **Toores leidude arv on üksi halb mõõdik.** See segab triviaalsed ja tõsised probleemid ning seda saab mängida summutamisega, mitte päris parandustega.
- **Tõsiduse sorteerimine on olulisem kui maht.** Väike arv kriitilisi leide väärib rohkem tähelepanu kui suur arv triviaalseid.
- **Staatiline analüüs täiendab inimülevaatust; ei asenda seda.** Tööriistad tabavad mustreid; need ei mõista kavatsust ega ärikonteksti.
- **„Sisse toodud uute probleemide" trend on tegutsemiskõlblikum kui kogu mahajäämuse arv.** See ütleb, kas praegune praktika paraneb või halveneb.
- **Valepositiivsed murendavad usaldust tööriista vastu.** Juhtimata valepositiivsete määr paneb meeskonnad leide hulgi eirama, ka päris omi.

## Soovitused

### Jälgige tõsiduse järgi kaalutud leide, mitte toorest arvu

Seadistage staatilise analüüsi tööriist liigitama leide tõsiduse järgi (kriitiline, kõrge, keskmine, madal või samaväärne skaala) ja jälgige tõsidusega kaalutud trendi, mitte lamedat koguarvu. Koodibaas nulli kriitilise leiu ja viiesaja madala tõsidusega stiilisoovitusega on väga erinevas seisus kui viiekümne kriitilise leiu ja stiiliprobleemideta koodibaas, ja toores arv käsitleb neid ligikaudu võrdsetena, kui nad seda pole.

### Väravustage uute leidude järgi, mitte kogu ajaloolise mahajäämuse järgi

Enamik väljakujunenud koodibaase kannab praeguse praktika eelset pärandmahajäämust, mille korraga parandamine oleks üle jõu kallis. Selle asemel et blokeerida kogu töö, kuni kogu mahajäämus on kustutatud, väravustage CI selle järgi, kas konkreetne muudatus toob sisse uusi leide üle kokkulepitud tõsiduse läve, lastes mahajäämusel tavalise hoolduse kaudu järk-järgult kahaneda, samal ajal edasist kuhjumist ennetades. See eristus peegeldab teema 4.2 katvuse põranda soovitust: kaitske tagasimineku eest, selle asemel et nõuda ebarealistlikku korraga parandust.

### Juhtige aktiivselt valepositiivsete määra

Vaadake perioodiliselt üle valim leide, eriti suure mahuga kategooriast, ja kontrollige, kui paljud on tõelised valepositiivsed, juhtumid, kus tööriist märkis mustri, mis pole kontekstis tegelikult probleemne. Häälestage reeglite seadistust, et summutada just tõeliselt mürarohked väheväärtuslikud reeglikategooriad, selle asemel et lasta meeskondadel arendada harjumust tööriista väljundit hulgi eirata, sest liiga suur osa sellest on müra. Suur juhtimata valepositiivsete määr on kiireim viis staatilise analüüsi programmi usaldusväärsuse hävitamiseks.

### Kasutage staatilise analüüsi leide ülevaatuse ajendina, mitte automaatse kohtuotsusena

Ka õigustatud mitte valepositiivne leid ei nõua alati automaatset kohustuslikku parandust; mõned märgitud mustrid on vastuvõetavad konkreetses kontekstis, mida tööriist ei näe. Ehitage kerge protsess, kus inimene vaatab üle ja kas parandab leiu või loobub sellest selgelt ja nähtavalt dokumenteeritud põhjusega, selle asemel et kas pimesi jõustada iga leid kohustuslikuna või lubada vaikset dokumenteerimata summutamist, mis murendab aja jooksul tööriista väärtust.

### Ühendage staatiline analüüs selle osa teiste koodikvaliteedi mõõdikutega

Staatilise analüüsi leiud, keerukuse skoorid (teema 4.1) ja kuumade punktide andmed (teema 4.3) on teineteist täiendavad tõendid, mitte konkureerivad mõõdikud. Fail, milles on palju lahendamata staatilise analüüsi leide ja mis on ka muutlikkuse-keerukuse kuum punkt, on eriti tugev kandidaat prioriseeritud tähelepanuks, sest mitu sõltumatut signaali koonduvad samale järeldusele.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Toores leidude arv mõõdikuna | Lihtne teatada | Segab triviaalsed ja tõsised probleemid; kergesti summutamisega mängitav |
| Tõsiduse järgi kaalutud trend | Peegeldab tegelikku riski täpsemalt | Nõuab tõsiduse liigituse pidevat hooldamist |
| Väravustamine kogu ajaloolise mahajäämuse järgi | Maksimeerib lõpliku koodipuhtuse | Sageli ebapraktiline väljakujunenud koodibaasidele; võib peatada kogu töö |
| Väravustamine ainult uute leidude järgi | Praktiline, ennetab tagasiminekut, laseb mahajäämusel järk-järgult kahaneda | Pärandprobleemid püsivad kauem ilma teadliku parandusplaanita |

Keskne pinge on **põhjalikkus versus praktilisus**. Staatilise analüüsi poliitika, mis nõuab kogu ajaloolise mahajäämuse lahendamist enne igasuguse uue töö jätkamist, on põhjalik, kuid tegeliku ajalooga koodibaasi puhul tavaliselt ebapraktiline, ja selle surve all meeskonnad kipuvad leide hulgi summutama, selle asemel et neid tõeliselt parandada. Lahendage pinge, väravustades rangelt uute leidude järgi ja jooksutades eraldi, teadlikult tempoga parandustööd pärandmahajäämuse vastu, prioriseerituna selle teema ja teema 4.3 soovitatud tõsiduse ja ristkontrolli võtetega.

## Küsimused meeskonnaga arutamiseks

1. **Kas jälgime tõsiduse järgi kaalutud trendi või ainult toorest leidude koguarvu?** Tõmmake tegelik armatuurlaud ja kontrollige; toores arv on paljudes tööriistades vaikimisi levinud ja vajab sageli teadlikku seadistamist, et tõsidust korralikult pinnale tuua.

2. **Mis on meie praegune lahendamata leidude pärandmahajäämus ja kas meil on teadlik tempoga plaan selle vähendamiseks või see lihtsalt kuhjub lõputult?** Lahendamata vaikselt kasvav mahajäämus on levinud ja väärib ausat nimetamist, selle asemel et jätta uurimata.

3. **Mis on meie hinnanguline valepositiivsete määr suurima mahuga leiukategooriates ja kas oleme vastuseks reeglite seadistust häälestanud?** Kui te pole seda kunagi kontrollinud, võtke valim leide oma kõige mürarohkemast kategooriast ja hinnake ausalt, kui paljud on tõeliselt tegutsemiskõlblikud.

4. **Kas meie meeskonna insenerid usaldavad staatilise analüüsi leide või on nad õppinud neid kõrvale lülitama, sest liiga suur osa väljundist on müra?** See on otsene aus kõhutunde küsimus, mida tasub meeskonnalt küsida, sest eiratav tööriist ei anna mingit tegelikku väärtust hoolimata selle teoreetilisest võimekusest.

5. **Kuidas me praegu käsitleme õigustatud leidu, millest meeskonna arvates tuleks konkreetse konteksti tõttu loobuda?** Kontrollige, kas teie protsess teeb selle nähtavaks dokumenteeritud otsuseks või toimub see vaikse dokumenteerimata summutamise kaudu, mis murendab aja jooksul tööriista signaali.

6. **Kus koonduvad staatilise analüüsi leiud, keerukuse skoorid ja kuumade punktide andmed samas failis või moodulis?** Ristkontrollige need kolm signaali selgelt; mitme sõltumatu mõõdiku kooskõla on tugevam prioriseerimissignaal kui ükski üksik eraldi.

## Sektori vaade

**Idufirma.** Kerge tasuta staatilise analüüsi tööriist, mis on algusest peale CI-sse lõimitud, on odav kindlustus ja tabab tõelised probleemid varakult, enne kui pärandmahajäämusel on võimalus kuhjuda. Hoidke reeglikomplekt keskendununa tõeliselt suure väärtusega ja vähese müraga kategooriatele, selle asemel et lubada kohe iga saadaolev reegel.

**Väikeettevõte.** Enamik tänapäevaseid keeleökosüsteeme sisaldab võimekaid tasuta staatilise analüüsi tööriistu; nende lubamine CI-s mõistliku vaikereeglikomplektiga nõuab vähe investeeringut. Keskenduge uute leidude väravustamisele, selle asemel et üritada olemasolevat mahajäämust korraga lahendada.

**Suurettevõte.** Valepositiivsete määra ja tõsiduse sorteerimise teadlik juhtimine muutub selles mahus hädavajalikuks, sest halvasti häälestatud tööriist, mis tekitab kümnetes meeskondades liigset müra, jääb kogu organisatsioonis tähelepanuta. Investeerige eraldi omanikku staatilise analüüsi tööriistade seadistuse jaoks, käsitledes reeglite häälestamist pideva distsipliinina, mitte ühekordse seadistusülesandena.

**Valitsus.** Staatilise analüüsi leiud, eriti turbega seotud, on sageli otse asjakohased vastavus- ja auditinõuete jaoks. Hoidke dokumenteeritud auditeeritavat protsessi selle kohta, kuidas leide sorteeritakse, parandatakse või ametlikult salvestatud põhjendusega loobutakse, sest just seda dokumentatsiooni soovib välisaudiitor sageli näha.

## Näited

**Ettevõte.** Tarkvarafirma staatilise analüüsi armatuurlauale oli mitme aasta jooksul ilma tõsidusega kaalutud sorteerimiseta kogunenud üle neljakümne tuhande lahendamata leiu kogu koodibaasis, number, mis oli nii suur, et insenerid olid armatuurlaua vaatamise suuresti lõpetanud. Muudetud lähenemine liigitas leiud tõsiduse järgi, leidis, et tõeliselt kriitilisi oli vähem kui kakssada, ja väravustas CI spetsiaalselt uute kriitiliste ja kõrge tõsidusega leidude järgi, jättes madala tõsidusega mahajäämuse tavalise koodihoolduse kaudu järk-järgult kahanema. Kuue kuuga olid kriitilised leiud langenud ühekohaliseks arvuks ja mis veel olulisem, inseneride küsitlusandmed näitasid taastunud usaldust tööriista väljundi vastu, sest see tõi nüüd pinnale hallatava tõeliselt tegutsemiskõlbliku signaali, mitte üle jõu käiva eiratud mahajäämuse.

**Valitsus.** Kaitseameti tarkvara tarneahela turbepoliitika nõudis staatilise analüüsi skannimist nulli lahendamata leiuga enne mis tahes väljalaset, poliitika, mis oli praktikas viinud arendusmeeskonnad suurt hulka leide, sealhulgas mõningaid päris turbeprobleeme, summutama lihtsalt selleks, et toimimatu kõik-või-mitte-midagi värava all väljalaske tähtaegu täita. Muudetud poliitika nõudis, et ükski väljalase ei tooks sisse uusi kriitilisi ega kõrge tõsidusega leide, koos pärandmahajäämuse dokumenteeritud jälgitava parandusplaani ja ajakavaga, mida turbejuhtimise nõukogu kvartaalselt üle vaatas. See praktiline astmeline lähenemine taastas nii uue koodi tõelise turbekontrolli kui tegi kaheksateistkümne kuu jooksul pärandmahajäämuse vastu päris mõõdetavat edu, erinevalt toimimatust eelmisest poliitikast, mis oli peamiselt tootnud summutamist, mitte tegelikke parandusi.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Hästi juhitud staatilise analüüsi tasuvus on päris defektide ja turvanõrkuste tabamine enne tootmisse jõudmist, palju odavamalt, kui oleks nõudnud samaväärne inimülevaatuse vaev sama katvuse jaoks. Ülaltoodud kaitseameti näide näitab vales teostuse hinda: toimimatu kõik-või-mitte-midagi poliitika oli tegelikult vähendanud tõelist turbekontrolli, vedades summutamist, mis oli vastupidine selle kavatsusele.

Omamise kogukulu sisaldab tööriista ennast, mis on levinud keeleökosüsteemides sageli tasuta või odav, ning pidevat tõsiduse sorteerimise, valepositiivsete juhtimise ja pärandmahajäämuse parandusplaneerimise distsipliini. Just see pidev distsipliin, rohkem kui tööriist ise, määrab, kas staatilise analüüsi programm annab tõelist usaldatud väärtust või laguneb eiratud müraks.

## Antimustrid ja lõksud

- **Toore leidude arvu käsitlemine mõõdikuna:** segab triviaalsed ja tõsised probleemid ning on kergesti summutamisega mängitav.
- **Kogu ajaloolise mahajäämuse lahendamise nõudmine enne uue töö jätkamist:** tavaliselt ebapraktiline ja veab summutamist, mitte päris parandusi.
- **Valepositiivsete määra eiramine:** juhtimata müratase paneb meeskonnad tööriista väljundit täielikult kõrvale lülitama, ka päris leide.
- **Õigustatud leidude vaikne dokumenteerimata summutamine:** murendab tööriista signaali ja ei jäta vastavuse jaoks auditijälge.
- **Staatilise analüüsi leiu käsitlemine automaatse kohtuotsusena ilma inimülevaatuseta:** jätab märkamata konteksti, mida tööriist ei näe.
- **Leidude mitte kunagi ristkontrollimine keerukuse ja kuumade punktide andmetega:** jätab märkamata tugevama prioriseerimissignaali, mida koonduvad tõendid annavad.

## Küpsusmudel

- **Tase 1, algatamine:** Staatilist analüüsi ei käivitata või leiud kuhjuvad juhtimata ilma tõsiduse sorteerimise ja trendi jälgimiseta.
- **Tase 2, arendamine:** CI-s jookseb mõni staatiline analüüs, kuid tõsiduse sorteerimine on ebajärjekindel ja valepositiivsete määr juhtimata.
- **Tase 3, standardimine:** Leiud on tõsiduse järgi kaalutud ja CI väravustab uute kriitiliste ja kõrge tõsidusega leidude järgi kogu organisatsioonis.
- **Tase 4, haldamine:** Valepositiivsete määra häälestatakse aktiivselt, pärandmahajäämusel on dokumenteeritud tempoga parandusplaan ja loobumised on nähtavad ja dokumenteeritud.
- **Tase 5, orkestreerimine:** Staatilise analüüsi leide, keerukuse andmeid ja kuumade punktide andmeid ristkontrollitakse rutiinselt investeeringute prioriseerimiseks ning organisatsioon suudab näidata konkreetseid programmile jälitatavaid mõõdetavaid defektide või turbe paranemisi.

## Arutelu ideed

1. Mis on meie praegune tõsiduse järgi kaalutud trend ja kas see paraneb või halveneb?
2. Kui suur on meie pärandleidude mahajäämus ja kas meil on teadlik plaan selle vähendamiseks?
3. Mis on meie hinnanguline valepositiivsete määr meie kõige mürarohkemas leiukategoorias?
4. Kas meie meeskonna insenerid praegu usaldavad või eiravad staatilise analüüsi väljundit?
5. Kus koonduvad staatilise analüüsi leiud keerukuse või kuumade punktide andmetega meie koodibaasis?

## Peamised järeldused

- Jälgige **tõsiduse järgi kaalutud trendi**, mitte toorest leidude arvu, mis segab triviaalsed ja tõsised probleemid.
- Väravustage CI **sisse toodud uute leidude**, mitte kogu ajaloolise mahajäämuse järgi, et ennetada tagasiminekut, nõudmata ebapraktilist korraga parandust.
- Juhtige aktiivselt **valepositiivsete määra**; juhtimata müra hävitab usalduse tööriista vastu ja viib leidude hulgi eiramiseni.
- Käsitlege leide **inimülevaatuse ajendina** koos nähtavate dokumenteeritud loobumistega, mitte automaatse kohtuotsuse ega vaikse summutamisena.
- Ristkontrollige staatilist analüüsi **keerukuse ja kuumade punktide andmetega** (teemad 4.1, 4.3), et saada koonduv tugevam prioriseerimise tõend.

## Viited ja lisalugemine

- *Static Program Analysis*, Anders Møller ja Michael I. Schwartzbach (staatilise analüüsi võtete teoreetilised ja praktilised alused).
- OWASP-i juhised staatilise rakenduste turbetestimise (SAST) kohta, osa OWASP Foundationi laiematest turvalise tarkvaraarenduse praktikate ressurssidest.
- *Refactoring: Improving the Design of Existing Code*, Martin Fowler (koodilõhnade kataloog, millele paljud staatilise analüüsi tööriistad toetuvad).
- *Working Effectively with Legacy Code*, Michael Feathers (kvaliteediprobleemide pärandmahajäämuse haldamine väljakujunenud koodibaasis).
