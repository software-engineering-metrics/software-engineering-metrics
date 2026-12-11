# 3.4 Tegevusmõõdikud ja nende piirid

## Ülevaade ja motivatsioon

**Tegevus**, SPACE-i A (teema 3.1), loendab süsteemitelemeetriast jälgitava insenertöö mahtu: commit'id, avatud pull requestid, muudetud koodiread, jäetud koodiülevaatuse kommentaarid. Seda SPACE mõõdet on lihtsaim mõõta, sest iga neist sündmustest logitakse juba automaatselt tööriistades, mida inseneriameeskonnad iga päev kasutavad, ja just see mõõtmise lihtsus teeb sellest mõõtme, mida on kõige ohtlikum ülekaaluda. Tegevus on tõeline õigustatud signaal, kui seda hoolikalt kasutada. Eraldi tootlikkuse asendajana kasutatuna on see kogu [tarkvaratehnika](https://en.wikipedia.org/wiki/Software_engineering) mõõtmise ajaloo enim mängitud ja eksitavaim mõõdikuperekond.

Põhiprobleem on, et tegevus mõõdab liikumist, mitte väärtust. Commit'ide arv ei erista commit'i, mis lahendas raske probleemi elegantselt, commit'ist, mis jagas ühe tähendusrikka muudatuse viieks, et tootlikum näida (teema 1.2 asendamise mängimine otse sellele mõõdikuperekonnale rakendatuna). Muudetud koodiread premeerivad sõnarohkust palju väärtuslikuma oskuse ees kustutada tarbetut koodi. Insener, kes veedab terve päeva sügavas katkestamata mõtlemises, enne kui kirjutab kümme elegantset hästi testitud rida, näib nende mõõdikute järgi vähem „aktiivne" kui see, kes paneb iga kahekümne minuti järel pinnapealseid üle vaatamata muudatusi, kuigi esimene toodab väga sageli palju rohkem tegelikku väärtust.

Suurte meeskondade jaoks on kiusatus kasutada tegevusmõõdikuid individuaalseks hindamiseks pidev ja hästi dokumenteeritud, sest tegevust on lihtne konkreetsele inimesele omistada ja automaatselt arvutada, erinevalt teiste SPACE mõõtmete raskematest ja ausamatest signaalidest. See teema on olemas spetsiaalselt selle kiusatuse nimetamiseks ning meeskondadele keele ja tõendite andmiseks, millega sellele vastu panna, sest kui organisatsioon hakkab insenere individuaalselt commit'ide arvu või koodiridade järgi järjestama, on kahju koostööle, koodi kvaliteedile ja moraalile hästi dokumenteeritud ja raskesti tagasipööratav.

## Põhiprintsiibid

- **Tegevus mõõdab liikumist, mitte väärtust.** See on õigustatud kontekstisignaal, mitte kunagi eraldi tootlikkuse asendaja.
- **See on tarkvaratehnika mõõtmise ajaloo enim väärkasutatud mõõdikuperekond.** Käsitlege seda ajalugu hoiatuse, mitte kokkusattumusena.
- **Individuaalne tegevuse järjestamine on peaaegu alati kahjulik.** See kahjustab koostööd, premeerib nähtavat näilikku tööd ja kutsub mängimist peaaegu kohe.
- **Tegevusandmed on kõige kasulikumad koondatult, teiste mõõtmete kontekstina,** mitte iseseisva signaalina ühegi inimese või meeskonna kohta.
- **Sügav väärtuslik töö näib tegevuse armatuurlaual sageli vaikne.** Mõõdikuperekond on struktuurselt kallutatud just sellise mõtlemise vastu, mis annab parimad inseneeria tulemused.

## Soovitused

### Ärge kunagi järjestage ega hinnake üksikisikuid toore tegevusarvu järgi

See on selle teema ainus raskeim ja olulisim reegel. Commit'ide arv, koodiread ja pull requestide arv ei tohi kunagi ilmuda individuaalses tulemuslikkuse hindamises, võrdlevas järjestuses ega üheski kontekstis, kus inseneri tasu, positsioon või maine sõltub numbrist. See järgneb otse teema 1.2 stiimulite kokkupuute põhimõttele: hetkel, mil tegevusest saab stiimuliga individuaalne mõõdik, järgneb mängimine peaaegu kohe ja sellest tulenev käitumine, commit'ide polsterdamine, muudatuste triviaalne tükeldamine, sügava silmapaistmatu töö vältimine, mis annab vähe nähtavaid sündmusi, kahjustab organisatsiooni aktiivselt.

### Kasutage tegevusandmeid koondatult, kontekstina, mitte kohtuotsusena

Tegevusandmed muutuvad tõeliselt kasulikuks, kui need koondatakse meeskonnatasandil ja loetakse teiste SPACE mõõtmete kõrval: meeskonnataseme commit'i tegevuse järsk langus, mis langeb kokku rahulolu tõusuga, võib viidata, et meeskonnal oli lõpuks hingamisruumi sügavalt mõelda ja tehnilist võlga vähendada, mis on positiivne, mitte negatiivne muster. Eraldi loetuna näib sama langus murettekitav. Teiste mõõtmete kontekst teeb tegevusandmed tõlgendatavaks, mitte eksitavaks.

### Eelistage toore mahu asemel kvaliteediga piirnevaid tegevussignaale

Kus tegevusandmed on üldse kasulikud, eelistage toore arvu asemel kvaliteedi järgi kohandatud signaale: pull requesti suurus ülevaatuse sügavuse suhtes (teema 2.9) või uue koodi ja eemaldatud koodi suhe, mis võib paljastada, kas meeskond kuhjab keerukust või lihtsustab aktiivselt. Need kohandatud signaalid on endiselt tegevusmõõtme andmed, kuid peavad vastu kõige jämedamale mängimisele, mida toored arvud kutsuvad.

### Jälgige tegevusandmetes konkreetselt asendamise mängimise mustrit

Kõige tavalisem viis, kuidas tegevusmõõdikuid mängitakse, on täpselt teema 1.2 asendamise muster: tõeliselt tähendusrikka töö jagamine paljudeks väikesteks triviaalseteks sündmusteks arvu paisutamiseks. Kui commit'ide või pull requestide sagedus tõuseb, samal ajal kui muudatuste aluseks olev keerukus või suurus langeb järsult, uurige enne tegeliku tootlikkuse paranemise tunnustamist, kasutades sama diagnostilist distsipliini, mida teema 2.10 soovitab juurutussageduse jaoks.

### Nimetage tegevusteater selgelt ja heidutage seda

**Tegevusteater** on töö, mida tehakse teadlikult või mitte peamiselt sellepärast, et see on nähtav ja loendatav, mitte sellepärast, et see oleks väärtuslik: sagedased väikesed commit'id, silmatorkav hilisõhtune tegevus või nähtav sagimine ühistes kanalites. Selle mustri meeskonnale selge nimetamine ja läbipaistvus selles, et juhtkond ei kasuta toorest tegevust panuse hindamiseks, eemaldab suure osa stiimulist, et see üldse tekiks.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Individuaalne tegevuse järjestamine | Lihtne, kerge arvutada, tundub otse tegutsemiskõlblik | Mängitakse peaaegu kohe; kahjustab koostööd ja moraali; mõõdab vale asja |
| Tegevuse mõõtmise puudumine | Väldib väärkasutuse riski täielikult | Kaotab tõeliselt kasuliku kontekstisignaali meeskonnataseme mustrite märkamiseks |
| Meeskonnataseme koondtegevus, loetuna kontekstis | Annab kasuliku konteksti ilma individuaalse riskita | Nõuab distsipliini tõlgendada teiste mõõtmete kõrval, mitte eraldi |
| Kvaliteedi järgi kohandatud tegevussignaalid | Peab vastu kõige jämedamale toorarvu mängimisele | Arvutada ja seletada keerulisem kui lihtne loendus |

Keskne pinge on **kasulikkus versus väärkasutuse risk**. Hoolikalt koondatult ja kontekstis loetud tegevusandmed on tõeliselt kasulikud mustrite märkamiseks, nagu jätkusuutmatu tempo või meeskond, mis leiab vaikselt ruumi tehnilise võlaga tegelemiseks. Samad andmed individuaalse tulemuskaardina on peaaegu ühtviisi kahjulikud. Lahendage pinge, mitte vältides tegevusandmeid täielikult, vaid ehitades range organisatsioonilise reegli individuaalse kasutuse vastu, samal ajal lubades ja isegi julgustades läbimõeldud kontekstiga meeskonnataseme kasutust.

## Küsimused meeskonnaga arutamiseks

1. **Kas kedagi meie organisatsioonis on kunagi hinnatud, ametlikult või mitteametlikult, toore tegevusarvu, näiteks commit'ide või koodiridade põhjal?** Küsige seda otse ja olge valmis ebamugavaks, kuid vajalikuks vastuseks; see väärkasutus toimub sageli vaikselt juhi möödaminnes öeldud märkuse kaudu, ilma et sellest saaks kunagi ametlikku poliitikat.

2. **Milline näeks tegevusteater välja konkreetselt meie meeskonnas ja kas oleme sellest märke näinud?** Selle konkreetse usutava vormi nimetamine, mida see muster teie meeskonnas võtta võiks, teeb selle äratundmise palju lihtsamaks, kui see hakkab juhtuma.

3. **Kui meie meeskonnataseme tegevusandmed liiguvad, kas tõlgendame neid teiste SPACE mõõtmete kõrval või eraldi?** Eraldi loetud tegevuse langus näib murettekitav; sama langus rahulolu või tulemuslikkuse paranemise kõrval loetuna võib näida tõeliselt positiivse mustrina. Kontrollige oma tegelikku ülevaatuspraktikat selle eristuse vastu.

4. **Kas oleme kunagi näinud commit'ide või pull requestide sageduse tõusu, millega kaasnes kahanev keskmine muudatuse suurus, mis viitaks triviaalsele tükeldamisele, mitte tegelikule tootlikkuse kasvule?** Tõmmake päris andmed ja kontrollige selle konkreetse asendamise mängimise mustri suhtes.

5. **Kuidas me praegu meeskonnas räägime sellest, „kes panustab kõige rohkem", ja kas see vestlus toetub vaikimisi tegevusandmetele ka ilma ametliku mõõdikuta?** Mitteametlik mõõtmata kalduvus nähtava sagimise poole võib kujundada tajumist ja premeerimist ka ilma selge tegevuspõhise poliitikata; tooge see ausalt pinnale.

6. **Milline näeb meie meeskonnas välja tõeliselt väärtuslik, kuid vaikne töö, sügav mõtlemine, hoolikas kujundamine, juhendamine, ja kuidas tagame, et seda tunnustatakse hoolimata sellest, et see annab vähe nähtavaid tegevusandmeid?** See küsimus on eelmiste positiivne täiendus: hea vaikse töö nimetamine aitab seda kaitsta valjema ja loendatavama töö kasuks märkamata jäämise eest.

## Sektori vaade

**Idufirma.** Väikese tihedalt koostööd tegeva meeskonnaga on tegevusandmed tavaliselt nähtavad ilma armatuurlauata ja selle teema hoiatatud individuaalse järjestamise risk on väiksem lihtsalt sellepärast, et kõik juba teavad, millega igaüks töötab. Risk on pigem, et asutaja eelistab teadvustamata nähtavalt „hõivatud" käitumist varaste värbamis- või osalusotsuste tegemisel.

**Väikeettevõte.** Olemasolevate tööriistade tegevusandmeid võib heita pilgu peale, et saada üldine tunne meeskonna läbilaskevõimest, kuid pange vastu kiusatusele kasutada neid üksikute panustajate otseseks võrdlemiseks; väikese meeskonna tegelik väärtus koondub sageli mõnele inimesele, kes teevad vaikset suure mõjuga tööd, mida commit'ide arvu vaade süstemaatiliselt alahindaks.

**Suurettevõte.** Siin on individuaalse järjestamise kiusatus tugevaim ja kahjulikum, sest tegevusandmed on lihtsaim signaal, mida tuhandeid insenere hõlmava tulemuslikkuse hindamise protsessi jaoks tõmmata, ja surve leida *mingi* kvantifitseeritav sisend on tõeline. Ehitage selge teatatud jõustatud poliitika individuaalse tegevuse järjestamise vastu ja auditeerige perioodiliselt tulemuslikkuse hindamise praktikaid, et kinnitada, et poliitikat järgitakse ka praktikas, mitte ainult ei sõnastata.

**Valitsus.** Tegevusmõõdikutele võib olla ahvatlev viidata avalikus aruandes tootlikkuse tõendina („kümme tuhat commit'i sel aastal"), kuid selline pealkiri on peaaegu tähenduseta ja võib kutsuda täpselt vale kontrolli, kui asjatundlik hindaja osutab, et toores tegevus ei ütle tulemustest midagi. Esitage selle asemel tulemuse ja tulemuslikkuse andmed (teema 3.3) ning vältige igasuguses välises suhtluses tegevuse loendusi.

## Näited

**Ettevõte.** Tarkvarafirma inseneeriajuhtkond oli ilma ametliku poliitikata hakanud mitteametlikult viitama individuaalsetele commit'ide sageduse andmetele edutamisaruteludes. Seostamata kaadrivoolavuse analüüsi projektist ajendatud sisemine ülevaatus leidis, et insenerid, kes töötasid ettevõtte keerukaimate, suurima väärtusega süsteemidega, mis nõudsid pikka hoolikat kujundustööd enne ühegi koodi kirjutamist, olid süstemaatiliselt madalama commit'ide arvuga kui lihtsamate järk-järgult arendatavate süsteemide insenerid ning jäid selle tõttu edutamisvestlustes peenelt ebasoodsamasse olukorda. Juhtkond kehtestas selge teatatud poliitika, mis keelas tegevusarvu viited tulemuslikkuse ja edutamise aruteludes, ning viis edutamise tõendid teema 3.3 mitmesignaalilise tulemuslikkuse lähenemise poole.

**Valitsus.** Digiteenuste amet, mis oli surve all näidata seadusandlikule järelevalvekomisjonile tootlikkust, pakkus algul välja esitada kogu inseneriaprogrammi commit'ide ja kirjutatud koodiridade koguarv tarnitud väärtuse tõendina. Sisemine tehniline nõustaja vaidles vastu, märkides õigesti, et selline raamistus kutsub täpselt vale kontrolli, sest tehniliselt kirjaoskaja komisjoni liige võiks kergesti osutada, et toores koodimaht ei ütle midagi selle kohta, kas kood töötas või luges. Ameti muudetud aruanne kasutas selle asemel tulemuse mõõdikuid (teema 5.3): kodanike teatatud vigade vähenemine ja edukate iseteenindusega lõpetamiste kasv, mis pidasid komisjoni küsimustele palju paremini vastu, kui tegevusnumbrid oleksid pidanud.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Tegevusmõõdikute õigesti kasutamise, kontekstina, mitte individuaalsete tulemuskaartidena, tasuvus on välditud kahju: organisatsioonid, mis järjestavad insenere individuaalselt tegevuse järgi, näevad usaldusväärselt mängimiskäitumist, vähenenud koostööd (insenerid kaitsevad oma nähtavat väljundit, selle asemel et kaaslast aidata) ja süstemaatilist kallutatust sügava suure mõjuga töö vastu, mis annab sageli kõige rohkem väärtust, tekitades samas kõige vähem nähtavat tegevust. Selle kahju tagasipööramine, kui see on tulemuslikkuse hindamise kultuuri juurdunud, on tõeliselt raske ja aeglane.

Selle lõksu vältimise kogukulu on enamasti organisatsiooniline distsipliin: selge järjepidevalt jõustatud poliitika individuaalse tegevuse järjestamise vastu ja pühendumus investeerida selle asemel teemas 3.3 kirjeldatud raskemasse ausamasse tulemuslikkuse mõõtmisse. See distsipliin maksab vähem kui valesti suunatud edutamisotsused, kahjustatud koostöö ja mängimiskäitumine, mida individuaalsed tegevusmõõdikud aja jooksul usaldusväärselt toodavad.

## Antimustrid ja lõksud

- **Individuaalne järjestamine commit'ide arvu või koodiridade järgi:** selle raamatu kõige kahjulikum ja ajalooliselt levinum väärkasutus.
- **Tegevusteater:** peamiselt nähtavuse, mitte väärtuse pärast tehtud töö, täiesti ettearvatav vastus tegevuspõhisele hindamisele.
- **Meeskonnataseme tegevuse languse tõlgendamine eraldi, kontrollimata teisi SPACE mõõtmeid:** võib pidada tõeliselt positiivset mustrit murettekitavaks.
- **Tooretele tegevusarvudele viitamine välises või juhtkonnale suunatud suhtluses:** kutsub täpselt vale kontrolli ja ütleb tegeliku väärtuse kohta vähe.
- **Vähe nähtavaid sündmusi andva sügava hoolika töö süstemaatiline alahindamine:** kogu sellesse mõõdikuperekonda sisse ehitatud struktuurne kallutatus.
- **Mitteametlik poliitikata tegevuse eelistus, mis hiilib edutamis- või hindamisvestlustesse:** kahjustav ka ilma ametliku mõõdikuta selle taga.

## Küpsusmudel

- **Tase 1, algatamine:** Tegevusmõõdikuid kasutatakse ametlikult või mitteametlikult üksikisikute hindamiseks või järjestamiseks ilma riski teadvustamata.
- **Tase 2, arendamine:** Riski mõningane teadvustamine on olemas, kuid selge poliitika ei takista tegevusandmetel mitteametlikult hindamisi ja edutamisarutelusid mõjutamast.
- **Tase 3, standardimine:** Selge teatatud organisatsiooniülene poliitika keelab individuaalse tegevuse järjestamise ning tegevusandmeid kasutatakse ainult koondatud meeskonnataseme kontekstis.
- **Tase 4, haldamine:** Tulemuslikkuse hindamise ja edutamise praktikaid auditeeritakse perioodiliselt, et kinnitada poliitika järgimist praktikas, ning kus tegevusandmeid üldse kasutatakse, asendavad kvaliteedi järgi kohandatud signaalid toored arvud.
- **Tase 5, orkestreerimine:** Organisatsioon on tõendatavalt nihutanud hindamiskultuuri tegevusmõõdikutelt teema 3.3 mitmesignaalilise tulemuslikkuse lähenemise poole, kusjuures nihke toimimise tõendiks on nähtavalt paranenud koostöö ja vähenenud mängimiskäitumine.

## Arutelu ideed

1. Kas keegi siin on kunagi tundnud end hinnatuna, kasvõi mitteametlikult, selle järgi, kui „hõivatud" tema tegevus näis?
2. Milline näeks tegevusteater välja konkreetselt meie meeskonnas?
3. Kas meil on individuaalse tegevuse järjestamise vastu selge kirjalik poliitika ja kas seda tegelikult järgitakse?
4. Milline vaikne suure väärtusega töö meie meeskonnas tekitab praegu kõige vähem nähtavaid tegevusandmeid?
5. Kuidas kujundaksime ümber oma tulemuslikkuse hindamise tõendid, et eemaldada tegevusarvud täielikult?

## Peamised järeldused

- Tegevus mõõdab **liikumist, mitte väärtust**; see on tarkvaratehnika ajaloo enim väärkasutatud mõõdikuperekond.
- **Ärge kunagi järjestage ega hinnake üksikisikuid** toore tegevusarvu järgi; see on selle teema raskeim ja olulisim reegel.
- Kasutage tegevusandmeid **koondatult, kontekstina** teiste SPACE mõõtmete jaoks, mitte kunagi iseseisva kohtuotsusena.
- Jälgige selle mõõdikuperekonna sees **tegevusteatrit** ja **asendamise mängimise mustrit** (teema 1.2).
- Sügav suure väärtusega töö annab sageli **kõige vähem nähtavaid tegevusandmeid**; kaitske seda süstemaatilise alahindamise eest.

## Viited ja lisalugemine

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck ja Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, Tom DeMarco ja Timothy Lister (põhjendus insenere nähtava sagimise järgi mõõtmise vastu).
- *Deep Work: Rules for Focused Success in a Distracted World*, Cal Newport (vaikse katkestamata töö väärtus, mida tegevusmõõdikud süstemaatiliselt alaloevad).
- *The Tyranny of Metrics*, Jerry Z. Muller (mõõdikute fikseerumine ja selle hind, otse rakendatav tegevuspõhisele hindamisele).
