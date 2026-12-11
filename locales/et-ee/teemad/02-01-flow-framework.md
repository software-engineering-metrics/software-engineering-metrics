# 2.1 Flow Framework

## Ülevaade ja motivatsioon

**Flow Framework** on juhtimis- ja struktuurimudel, mille lõi Mik Kersten ja mis avaldati tema 2018. aasta raamatus *Project to Product*. See on olemas, et vastata küsimusele, millele puhtad torujuhtme mõõdikud vastata ei saa: mitte ainult kui kiiresti ja kui ohutult liigub kood commitist tootmisse, vaid millist väärtust torujuhtme kaudu üldse liigub ja kas see segu peegeldab ettevõtte tegelikku strateegiat. Raamistik käsitleb tarkvara tarnet **[väärtusvoona](https://en.wikipedia.org/wiki/Value_stream)**, otsast lõpuni tegevuste jadana, mis muudab idee kliendi saadavaks väärtuseks, laenates otse timmitud tootmise väärtusvoo kaardistamise traditsioonist.

See raamat kasutab Flow Framework'i 2. osa korraldava struktuurina. Teema 2.2 tutvustab selle nelja voo elementi, teemad 2.3 ja 2.4 viit voomõõdikut, teema 2.8 jälgib need mõõdikud tagasi nende päritoluni klassikalises Lean väärtusvoo kaardistamises ning teema 2.10 käsitleb DORA mõõdikuid kitsama, torujuhtmele keskendunud viiteraamistikuna, millega see osa enam ei alusta. See on teadlik valik, mitte DORA uurimistöö kõrvale heitmine. DORA mõõdab süsteemi läbilaskevõimet ja stabiilsust tõelise statistilise rangusega, kuid vaikib küsimusest, millest ärijuht tegelikult kõige rohkem hoolib: kõigest, mida insenerorganisatsioon sel kvartalil tarnis, kui palju oli uut kliendiväärtust ja kui palju neelas vaikselt defektide parandamine, riskide haldamine või võla tasumine. Flow Framework on olemas just selle segu nähtavaks tegemiseks.

Suurte meeskondade jaoks pole see eristus akadeemiline. Kümneid väärtusvooge juhtival platvormiorganisatsioonil võivad olla suurepärased DORA numbrid, kiired, sagedased ja stabiilsed juurutused, samal ajal kui tema tegelik tooteväljund on vaikselt nihkunud peaaegu puhta hooldustöö poole, muster, mida ainult torujuhtme mehaanikat mõõtev armatuurlaud ei näe. Ettevõtted ja valitsusasutused, kes peavad põhjendama inseneriinvesteeringut ärimõistetes, mitte torujuhtme mõistetes mõtlevatele osapooltele, vajavad sõnavara, mis seob tarnetegevuse strateegilise kavatsusega. Seda see raamistik pakubki.

## Põhiprintsiibid

- **Mõõtmise ühik on väärtusvoog, mitte meeskond ega torujuhe.** See ulatub kliendi või äri vajadusest tarnitud tulemuseni, ületades kõik meeskonnapiirid, mida töö tegelikult ületab.
- **Voo elemendid teevad nähtavaks „mis", mitte ainult „kui kiiresti".** Teema 2.2 neli kategooriat, funktsioonid, defektid, riskid ja võlg, muudavad vaikimisi prioriseerimisotsuse selgeks ja mõõdetavaks.
- **Võimsuse jaotamine voo elementide vahel on nullsummaline.** Ühele tüübile kulutatud suurem võimsus on teistele vähem saadaval; raamistik teeb selle kompromissi nähtavaks, mitte ei jäta seda vaikimisi.
- **Viis voomõõdikut vastavad ärilistele küsimustele, mitte ainult inseneriküsimustele.** Need on kavandatud mitte-tehnilisele osapoolele esitamiseks, mitte inseneride meeskonda hoidmiseks.
- **Väärtusvoo juhtimine peaks olema pidev, mitte ühekordne kaardistamisharjutus.** Staatilised väärtusvoo kaardid aeguvad; raamistik on ehitatud instrumenteerimiseks meeskondade juba kasutatavate tööriistade kaudu.

## Soovitused

### Kaardistage oma väärtusvoog enne millegi instrumenteerimist

Enne ühegi voomõõdiku kasutuselevõttu käige läbi tegelik tee, mille tööüksus läbib ärivajaduse tuvastamisest kuni kliendi väärtuse saamiseni, nimetades iga etapi ja iga üleandmise meeskondade vahel. See on klassikaline timmitud tootmisest üle võetud [väärtusvoo kaardistamise](https://en.wikipedia.org/wiki/Value_stream_mapping) harjutus ning selle vahelejätmine on kõige levinum põhjus, miks Flow Framework'i kasutuselevõtt annab numbreid, mida keegi ei usalda: läbi uurimata, mitteametlikult mõistetud protsessi vastu arvutatud mõõdikud ühtivad harva sellega, mis tegelikult toimub.

### Ühendage voomõõdikud tööriistadega, mida meeskonnad juba kasutavad

Flow Framework on ehitatud pidevaks automaatseks väärtusvoo juhtimiseks, mitte perioodiliseks käsitsi kaardistamiseks. Lõimige voo elementide jälgimine otse tööriistadesse, mille kaudu töö juba voolab, Jira, Azure DevOps, GitHub, selle asemel et ehitada paralleelne jälgimissüsteem, mida meeskonnad peavad käsitsi uuendama. Voo elemendi olek peaks uuenema ise, kui aluseks olev pilet või pull request liigub, sama instrumenteerimine enesearuandluse asemel, mida teema 1.5 soovitab iga selle raamatu mõõdiku puhul.

### Esitage voo jaotus otse ärilistele osapooltele, mitte ainult insenerijuhtkonnale

Suurim kasutamata võimalus selle raamistikuga on käsitleda seda inseneride sisetööriistana. Voo jaotus, funktsioonidele versus defektidele, riskile ja võlale mineva töö osakaal (teema 2.3), on kavandatud just vestluseks toote- ja ärijuhtkonnaga, sest see teeb vaikimisi prioriseerimisotsuse, kui palju võimsust läheb uuele väärtusele ja kui palju tulede põlemas hoidmisele, selgeks ja läbiräägitavaks, mitte eeldatuks.

### Käsitlege nelja voo elementi päris liigitusena, mitte formaalsusena

Nõudke, et iga tööüksus liigitataks vastuvõtul täpselt ühte neljast voo elemendi tüübist, mitte tagantjärele. Hiljem või lõdvalt, „see on põhimõtteliselt funktsioon", rakendatud liigitus murendab kogu liigituse väärtuse, sest kogu mõte on aus ja järjepidev kirje sellest, kuhu võimsus tegelikult läks.

### Vaadake väärtusvoo kaart üle, kui organisatsioon muutub, mitte kindla graafiku järgi

Väärtusvoo kaart aegub hetkel, kui meeskonna piirid, tööriistad või toode ise muutuvad oluliselt, mitte mingi meelevaldse aastarütmi järgi. Käsitlege ümberkorraldust, suurt tööriistamigratsiooni või olulist tootemuutust käivitajana väärtusvoog uuesti läbi käia, sest aegunud kaardi vastu arvutatud voomõõdik mõõdab vaikselt vale asja.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ainult torujuhtme mõõdikud (DORA, teema 2.10) | Lihtsad, hästi valideeritud, olemasolevatest CI/CD andmetest odav instrumenteerida | Vaikivad sellest, millist väärtust tarnitakse |
| Flow Framework'i täielik kasutuselevõtt | Seob tarne äristrateegiaga; teeb väärtuse segu nähtavaks ja läbiräägitavaks | Nõuab ausat väärtusvoo kaarti ja järjepidevat voo elementide liigitamise distsipliini |
| Staatiline ühekordne väärtusvoo kaardistamine | Odav, töötoana kiire läbi viia | Aegub kiiresti; annab hetkvõtte, mitte elava mõõdiku |
| Pidev tööriistadesse lõimitud väärtusvoo juhtimine | Elavad alati ajakohased andmed; skaleerub paljude väärtusvoogude peale | Nõuab ette tõelist tööriistade lõimimise tööd |

Keskne pinge on **ärile loetavus versus instrumenteerimise pingutus**. Torujuhtme mõõdikud on odavad, sest torujuhe toodab andmed juba; väärtusvoo mõõdikud nõuavad ausat kaarti kogu protsessist ja distsiplineeritud vastuvõtuaegset liigitamisharjumust, mida torujuhtme mõõdikud kunagi ei nõudnud. Lahendage pinge, alustades ühest väärtusvoost, mitte kogu organisatsioonist korraga, kaardistades selle korralikult ja alles siis lõimides voo elementide jälgimise olemasolevatesse tööriistadesse, selle asemel et korraga suure pauguga kõigis meeskondades juurutada.

## Küsimused meeskonnaga arutamiseks

1. **Kas suudaksime praegu joonistada meie olulisima toote täpse väärtusvoo kaardi või arvaksime mitut üleandmist?** Enamik organisatsioone pole seda teed kunagi otsast lõpuni läbi käinud. Proovige harjutust ausalt ja märkige iga koht, kus rühm pole nõus selles, mis tegelikult juhtub, sest see lahkarvamus on ise diagnostiline.

2. **Kui liigitaksime kõik, mida meie meeskond eelmises kvartalis tarnis, funktsioonideks, defektideks, riskiks ja võlaks, kas tulemus üllataks meie tootejuhtkonda?** Enamik meeskondi pole seda jaotust kunagi selgelt teinud ja vastus paljastab sageli hoolduskoormuse või võlaprobleemi, mis oli lihtsas „tarnitud story pointide" loenduses varem nähtamatu.

3. **Kas meil on päris tööriistadesse lõimitud viis voo elementide jälgimiseks või nõuaks see kedagi töid käsitsi liigitama ja ümber liigitama?** Käsitsisüsteem laguneb päris töökoormuse all kiiresti; tööriistadesse lõimitu mitte. Hinnake ausalt, kumba olete tegelikult valmis püsivalt hoidma.

4. **Millal meie väärtusvoo kaart viimati muutus ja kas oleme mõõdikud selle järgi uuendanud?** Ümberkorraldused ja tööriistamigratsioonid muudavad väärtusvoo kaardi vaikselt kehtetuks ja vähesed organisatsioonid mäletavad seda siis uuesti vaadata.

5. **Kas meie voomõõdikuid esitatakse kunagi otse ärilistele või tooteosapooltele või jäävad need inseneride sekka?** Raamistiku suurim eelis ainult torujuhtme mõõdikute ees on just see vestlus ja selle vahelejätmine loovutab suurema osa raamistiku väärtusest.

6. **Mida võtaks see, et keegi mängiks meie voo elementide liigitust, tegemata paberil midagi ebaausat?** Käige läbi, kuidas tarnesurve all olev meeskond võiks vaikselt nimetada võla- või riskitöö funktsioonideks, et produktiivsem paista, ja arutage, kas te seda praegu märkaksite.

## Sektori vaade

**Idufirma.** Täielik väärtusvoo kaart on tavaliselt liiast viieliikmelisele meeskonnale, kus kõik teavad kogu protsessi juba peast. Kasulik harjumus selles mahus on lihtsalt nimetada planeerimisvestlustel valjult nelja voo elemendi tüüpi, et võla- ja riskitöö ei kaoks vaikselt silmist, kui funktsiooni tähtaeg läheneb.

**Väikeettevõte.** Võtke voo elementide liigitamine kasutusele selles kerges jälgimistööriistas, mida juba kasutate, sildistatud veeruna või kohandatud väljana, mitte eraldi väärtusvoo juhtimise tootes. Järjepideva liigitamise distsipliin on palju olulisem kui taustal oleva tööriista keerukus.

**Suurettevõte.** Siin teenib raamistik oma leiba, sest kümneid väärtusvooge paljudes tootesarjades juhtival suurorganisatsioonil pole muud usaldusväärset viisi näha ühes kohas, kuidas insenervõimsus tegelikult funktsioonide, defektide, riski ja võla vahel jaotub. Investeerige tööriistade lõimimisse; käsitsialternatiiv ei ela üle päris mahuga kokkupuudet.

**Valitsus.** Voo jaotus annab avaliku sektori insenerorganisatsioonile kaitstava, ärile loetava vastuse küsimusele „miks ei tule rohkem uut funktsionaalsust", kui aus vastus on kasvav osa võimsusest, mis läheb turvaparandustele või pärandvõlale. Selle kompromissi nähtavaks ja selgeks tegemine, mitte surve vaikne endasse neelamine, on sageli kõige kasulikum, mida see raamistik valitsuse tehnoloogiajuhile pakub.

## Näited

**Ettevõte.** Suure kindlustusandja kahjukäsitluse platvormiorganisatsioon uskus sprindi kiiruse aruannete põhjal, et tarnib peamiselt uusi funktsioone. Esimene väärtusvoo kaardistamise ja voo elementide liigitamise harjutus näitas, et võla- ja riskitöö, suur osa sellest kümne aasta vanuse tuumsüsteemi dokumenteerimata tehniline võlg, neelas tegelikult ligi poole kogu insenervõimsusest, fakt, mida ükski varasem aruandlus polnud välja toonud, sest see töö oli alati volditud üldiste „inseneriülesannete" sisse. Selle jaotuse esitamine juhtkonna komiteele kindlustas platvormi ajaloos esimest korda eraldi võla vähendamise eelarve, selle asemel et võlatöö jätkaks vaikset võistlemist iga funktsioonitellimusega.

**Valitsus.** Riikliku maksuameti digiteenuste divisjon kasutas väärtusvoo kaardistamist, et diagnoosida, miks üks lipulaevana kodanikele suunatud funktsioon oli püsivast sprintide lõpetamisest hoolimata olnud „pooleli" üle aasta. Kaart näitas, et väärtusvoog hõlmas tegelikult viit eraldi meeskonda kolme üleandmisega, mida organisatsiooni skeem ei kajastanud, ja voo elementide liigitamine näitas, et funktsiooni tegelik inseneriaeg oli väike osa kogu voo ajast, ülejäänu neelasid meeskondadevahelised üleandmisviivitused, mida ühegi meeskonna enda mõõdikud ei näinud. Divisjon korraldas selle konkreetse tootesarja ümber väärtusvoo, mitte organisatsiooni skeemi järgi ja kärpis voo aega kahe kvartali jooksul oluliselt.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Flow Framework'i kasutuselevõtu tasuvus on kaitstav, ärile loetav vastus küsimusele, millele torujuhtme mõõdikud vastata ei saa: kas insenervõimsus on jaotatud nii, nagu juhtkond arvab. Ülaltoodud kindlustuse näide, mis tõi pinnale ligi pool võimsusest varem nähtamatule võlatööle, on levinud muster, kui organisatsioon oma tööd tegelikult ausalt liigitab, ja see nähtavus avab korrapäraselt investeeringu, mida ähmane „vajame rohkem aega tehnilisele võlale" taotlus kunagi ei avaks.

Omamise kogukulu koondub kahte kohta: algne väärtusvoo kaardistamise harjutus, mis nõuab ausaks tegemiseks päris vahendamisaega, ja tööriistade lõimimine, mida on vaja voo elementide andmete ajakohasena hoidmiseks ilma käsitsi hoolduseta. Mõlemad kulud on korra hästi tehes ühekordsed või väikese hooldusega, mis teeb raamistiku püsimise tunduvalt odavamaks kui kasutuselevõtu.

## Antimustrid ja lõksud

- **Väärtusvoo kaardistamise käsitlemine ühekordse töötoana, mida kunagi ei vaadata uuesti:** kaart aegub organisatsiooni muutumise hetkel ja aegunud kaardi vastu arvutatud mõõdik mõõdab vale asja.
- **Paralleelse käsitsi hooldatava voo elementide jälgimissüsteemi ehitamine:** laguneb päris töökoormuse all kiiresti; lõimige pigem olemasolevatesse tööriistadesse.
- **Voo elementide liigitamine tagantjärele, mitte vastuvõtul:** selle teema südames olev mängimisvektor. Tarnesurve all saab meeskond vaikselt võla- või riskitöö tagantjärele funktsioonideks ümber nimetada, et paista voo jaotuse diagrammi vaatavatele osapooltele produktiivsem, ilma et keegi teeks kunagi selgelt nähtavat otsust seda teha. Kaitsemeede on nõuda liigitamist vastuvõtul, enne tulemuse teadasaamist, ja auditeerida perioodiliselt valim liigitatud elemente selle vastu, mida aluseks olev muudatus tegelikult tegi, sama auditidistsipliin, mida teema 1.2 nõuab iga selle raamatu mõõdiku puhul.
- **Voomõõdikute hoidmine ainult inseneride sees:** loovutab raamistiku peamise eelise, ühise sõnavara äriliste osapooltega.
- **Organisatsiooni skeemi, mitte tegeliku väärtusvoo kaardistamine:** peidab meeskondadevahelised üleandmised, mis on sageli suurim viivituse allikas.
- **Raamistiku kasutuselevõtt kogu organisatsioonis enne ühel väärtusvool valideerimist:** riskib suure investeeringuga mõõdikutesse, mida keegi ei usalda, sest aluseks oleva kaardi täpsust pole kunagi kinnitatud.

## Küpsusmudel

- **Tase 1, algatamine:** Väärtusvoo kaarti pole; tööd jälgitakse üldiste piletitena ilma voo elementide liigituseta.
- **Tase 2, arendamine:** Üks väärtusvoog on kaardistatud ja voo elemente liigitatakse mitteametlikult, kuid jälgimine on käsitsi ja ebajärjekindel.
- **Tase 3, standardimine:** Voo elementide liigitamine on lõimitud olemasolevatesse tööriistadesse ja seda rakendatakse suurtes väärtusvoogudes järjepidevalt vastuvõtul.
- **Tase 4, haldamine:** Voo jaotust vaadatakse korrapäraselt üle äriliste osapooltega ja väärtusvoo kaarte hoitakse organisatsiooni muutumisel aktiivselt ajakohasena.
- **Tase 5, orkestreerimine:** Organisatsioon jaotab inseneriinvesteeringu teadlikult väärtusvoogude vahel vooandmete abil ja suudab näidata konkreetseid strateegilisi otsuseid, võla vähendamise eelarve, meeskonna ümberkorraldus, mis tehti, sest raamistik tegi varem nähtamatu kompromissi nähtavaks.

## Arutelu ideed

1. Kas suudaksime täna joonistada lipulaevatoote täpse väärtusvoo kaardi ilma arvamata?
2. Kui suur osa eelmise kvartali võimsusest läks ausa voo elementide liigitamise järgi võlale ja riskile, võrreldes funktsioonidega?
3. Kas meie voomõõdikud jõuavad praegu äriliste osapoolteni või jäävad inseneride sisse?
4. Mis on suurim meeskondadevaheline üleandmine meie väärtusvoos, mida organisatsiooni skeem ei kajasta?

## Peamised järeldused

- **Flow Framework**, Mik Kersteni raamatust *Project to Product*, mõõdab, millist väärtust tarnetorujuhtme kaudu liigub, mitte ainult kui kiiresti torujuhe töötab.
- Raamistiku mõõtmise ühik on **väärtusvoog**, mitte meeskond ega torujuhe, ning selle aus kaardistamine tuleb enne millegi instrumenteerimist.
- **Voo elementide liigitamine vastuvõtul, mitte tagantjärele,** on kaitse selle teema keskse mängimisvektori vastu: võla- või riskitöö vaikne ümbernimetamine funktsioonideks, et produktiivsem paista.
- **Ühendage voomõõdikud olemasolevate tööriistadega**, Jira, Azure DevOps, GitHub, mitte paralleelse käsitsisüsteemiga, mis ei ela päris töökoormust üle.
- Esitage vooandmed **otse ärilistele osapooltele**; see vestlus, mitte sisemine insenerarmatuurlaud, on raamistiku peamine eelis ainult torujuhtme mõõdikute ees.

## Viited ja lisalugemine

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike ja John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr ja George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois ja John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
