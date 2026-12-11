# 3.5 Suhtluse ja koostöö mõõdikud

## Ülevaade ja motivatsioon

**Suhtlus ja koostöö**, SPACE-i C (teema 3.1), mõõdab, kuidas info tegelikult inimeste ja meeskondade vahel liigub: kui leitav on dokumentatsioon, kui ühtlaselt teadmised meeskonnas levivad, kui hästi koordineeritakse meeskondadevahelisi sõltuvusi ja kuidas uued liikmed ühise arusaama voogu sisse elavad. See mõõde on viiest sageli kõige vähem instrumenteeritud just sellepärast, et seda on raskem jälgida kui tarneandmeid ja see on vähem isiklik kui rahulolu andmed, ning see lünk on viga, sest siinsed häired on sageli juurpõhjus probleemidele, mis avalduvad valesti omistatuna igas teises mõõtmes.

Kasvav muudatuste ebaõnnestumise määr (teema 2.10), mis näib testimisprobleemina, on vahel tegelikult suhtlusprobleem: meeskond, mis ei teadnud sõltuvuse muudatusest, kuni see tootmises katki läks. Langev rahulolu trend (teema 3.2), mis näib töökoormuse probleemina, on vahel tegelikult isoleerituse probleem: insener, kes on vaikselt otsuste tegemise vestlustest välja jäetud. Selle teema keskne argument on, et suhtlus ja koostöö väärivad otsest mõõtmist just sellepärast, et nende tõrked maskeeruvad teisteks probleemideks, ja vale juurpõhjust taga ajav meeskond raiskab päris vaeva vale asja parandamisele.

Suurte meeskondade jaoks muutub seda mõõdet struktuurselt raskem hoida just siis, kui see muutub olulisemaks. Viieliikmelise meeskonna koordineerimine toimub igapäevase lähedusega ja vajab peaaegu mingit teadlikku mõõtmist; viiesaja inimese organisatsioon, mis on jaotunud ajavöönditesse ja äriüksustesse, sõltub dokumentatsioonist, leitavusest ja meeskondadevahelistest koordineerimismehhanismidest, mida tuleb teadlikult kujundada ja aktiivselt jälgida, sest väikeses mahus toiminud mitteametlikud kanalid lihtsalt ei ulatu nii kaugele.

## Põhiprintsiibid

- **Suhtlushäired maskeeruvad sageli teisteks probleemideks.** Kvaliteedi või rahulolu probleemil võib olla koostöö juurpõhjus.
- **Seda mõõdet on kõige raskem automaatselt instrumenteerida** ja kiusatus on see täiesti vahele jätta; pange sellele kiusatusele teadlikult vastu.
- **Teadmiste koondumine on mõõdetav risk, mitte lihtsalt ebamäärane mure.** Jälgige, kui kitsalt kriitilisi teadmisi hoitakse.
- **Meeskondadevaheline sõltuvuste hõõrdumine on asjaosalistele meeskondadele sageli nähtamatu,** kuni keegi seda otse mõõdab.
- **Sisseelamise kiirus on otsene mõõdetav asendaja sellele, kui hästi ühine arusaam organisatsioonis tegelikult voolab.**

## Soovitused

### Mõõtke teadmiste koondumist otse

Jälgige, kui paljud inimesed suudavad pädevalt üle vaadata, muuta või käitada iga kriitilist süsteemikomponenti: komponent, millel on ainult üks kvalifitseeritud inimene, on **[bussitegur](https://en.wikipedia.org/wiki/Bus_factor)** üks, tõsine ja sageli nähtamatu risk (sõsarraamatu `software-engineering-guide` teema pikaealiste süsteemide hooldamisest käsitleb seda põhjalikumalt). Versioonihalduse blame-andmed koos valvekordade andmetega võivad selle koondumise automaatselt pinnale tuua: otsige komponente, kus üksik autor või üksik valveline vastutab tähendusrikka perioodi jooksul ebaproportsionaalse osa muudatuste või intsidentidele reageerimise eest.

### Mõõtke meeskondadevaheliste sõltuvuste hõõrdumist otsese signaaliga

Jälgige, kui kaua võtab meeskondadevahelise taotluse, vajaliku API muudatuse, ühise teegi uuenduse, kooskõlastatud väljalaske, esitamisest lahendamiseni, vaimult sarnaselt teema 2.6 tsükliaja lahutusele, kuid rakendatuna konkreetselt meeskondadevahelisele, mitte meeskonnasisesele koordineerimisele. Meeskonnal, mis ootab järjepidevalt nädalaid sõltuvust, mille omanik on teine meeskond, on koostööprobleem, mis ei ilmu puhtalt kummagi meeskonna enda sisemistes tarne mõõdikutes.

### Kasutage signaalina dokumentatsiooni leitavust, mitte ainult selle olemasolu

Vikis täis aegunud või leidmatuid lehti pole hea suhtluse tõend lihtsalt sellepärast, et sisu kusagil tehniliselt olemas on. Võimaluse korral jälgige, kui sageli dokumentatsiooni tegelikult kasutatakse, kui sageli uus meeskonnaliige teatab, et ei leidnud vajaminevat vastust, või kui sageli küsitakse vestluskanalis korduvalt sama küsimust, sest vastus, kuigi dokumenteeritud, polnud leitav. See seob dokumentatsiooni kvaliteedi (teema 4.6) otse selle mõõtme koostöömuredega.

### Jälgige sisseelamise aega tootliku panuseni otsese asendajana

Aeg uue meeskonnaliikme liitumisest tema esimese tähendusrikka iseseisva panuseni on tugev praktiline asendaja sellele, kui hästi ühine arusaam organisatsioonis tegelikult voolab: meeskond, kus teadmised elavad ainult inimeste peades, elab sisse aeglaselt ja ettearvamatult; tõeliselt hea dokumentatsiooni, selge omanduse ja kättesaadava juhendamisega meeskond elab sisse kiiremini ja järjepidevamalt. Jälgige seda mõõdikut selgelt ja käsitlege pikka või väga muutlikku sisseelamisaega koostöösignaalina, mitte ainult personaliküsimusena.

### Kaardistage perioodiliselt tegelikke suhtlusvõrgustikke, mitte ainult struktuuriskeeme

Organisatsiooni struktuuriskeem kirjeldab, kes kellele peaks aru andma; harva kirjeldab see, kes kellega tegelikult räägib, et tööd tehtud saada. Perioodiline kerge suhtlusmustrite analüüs, koodiülevaatuse võrgustikud (kes vaatab kelle tööd üle) või koosolekutel osalemise kattuvus, võib paljastada tegeliku koostööstruktuuri, mis erineb oluliselt ametlikust struktuurist, tuues sageli pinnale mitteametliku pudelikaela (üks inimene, kelle kaudu kõik suunavad) või isoleeritud tasku (alammeeskond, mis on laiemast infovoost kõrvale kaldunud), mis muidu jääks nähtamatuks.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Otsese koostöö mõõtmise puudumine | Väike üldkulu | Juurpõhjused omistatakse valesti teistele mõõtmetele; riskid jäävad nähtamatuks |
| Teadmiste koondumise jälgimine | Toob otse pinnale tõelise tõsise riski (bussitegur) | Nõuab andmete ühendamist mitmest süsteemist (versioonihaldus, valve) |
| Meeskondadevaheliste sõltuvuste hõõrdumise jälgimine | Paljastab koordineerimisprobleemid, mis on kummagi meeskonna sees nähtamatud | Vajab teadlikku instrumenteerimist; pole olemasolevatest tööriistadest automaatne |
| Suhtlusvõrgustiku kaardistamine | Paljastab struktuuriskeemi taga oleva tegeliku mitteametliku struktuuri | Võib tunduda pealetükkivana, kui seda ei käsitleta sama hoolikalt kui rahulolu andmeid |

Keskne pinge on **instrumenteerimise raskus versus diagnostiline väärtus**. Seda mõõdet on tõeliselt raskem automaatselt mõõta kui tarne- või tegevusandmeid ja just see raskus on põhjus, miks paljud organisatsioonid selle vahele jätavad, kuigi selle tõrked on sageli teistele mõõtmetele omistatud probleemide peidetud juurpõhjus. Lahendage pinge, alustades suurima väärtusega ja kõige paremini käsitletavatest signaalidest, teadmiste koondumisest ja meeskondadevaheliste sõltuvuste hõõrdumisest, mida mõlemat saab suuresti tuletada olemasolevatest versioonihalduse ja ülesannete jälgimise andmetest, enne kui üritada ambitsioonikamat suhtlusvõrgustiku analüüsi.

## Küsimused meeskonnaga arutamiseks

1. **Kas teame iga kriitilise süsteemikomponendi bussitegurit või saame selle teada alles karmil viisil, kui ainus seda mõistev inimene pole saadaval?** Tõmmake oma kõige kriitilisemate süsteemide versioonihalduse ja valve andmed ja kontrollige ausalt, kui koondunud teadmised tegelikult on.

2. **Kui kaua võtab tüüpiline meeskondadevaheline sõltuvustaotlus lahendamiseni ja kas kumbki asjaosaline meeskond oleks märganud seda hõõrdumist ilma teadlikult mõõtmata?** Valige hiljutine meeskondadevaheline sõltuvus ja jälitage selle tegelik ajajoon; vastus on sageli pikem ja asjaosalistele vähem nähtav, kui kumbki meeskond eeldas.

3. **Kui meil oli hiljuti kvaliteedi või rahulolu probleem, kas suhtlus- või koostööhäire võis olla osa tegelikust juurpõhjusest?** Vaadake tagasi hiljutisele intsidendile või rahulolu langusele ja küsige konkreetselt seda küsimust, selle asemel et leppida esimese, ilmsema seletusega.

4. **Kui kaua võtab uuel meeskonnaliikmel esimese tähendusrikka iseseisva panuseni jõudmine ja kui palju see aeg inimeselt inimesele erineb?** Pikk või väga muutlik sisseelamisaeg on otsene mõõdetav sümptom sellest, kui hästi ühine arusaam teie meeskonnas tegelikult voolab.

5. **Kas meie mitteametlik suhtlusvõrgustik vastab ametlikule struktuuriskeemile või on tekkinud peidetud pudelikael või isoleeritud tasku, mida keegi pole nimetanud?** Kui te pole kunagi seda otse vaadanud, väärib see puudumine iseenesest arutelu.

6. **Kas meie dokumentatsioon on tegelikult leitav või lihtsalt olemas kusagil, kust seda on raske leida?** Küsige hiljutiselt uuelt meeskonnaliikmelt või proovige teadlikult vastata päris küsimusele ainult dokumenteeritud ressurssidega ja vaadake, kuidas kogemus tegelikult läheb.

## Sektori vaade

**Idufirma.** Väikeses meeskonnas toimub suhtlus loomulikult läheduse ja igapäevase vestluse kaudu ning ametlik mõõtmine on tavaliselt ebavajalik. Jälgida tuleb riski, et bussitegur koondub ohtlikult, kui meeskond kasvab üle suuruse, kus mitteametlik osmoos jõuab veel kõigini, sageli umbes kaheksa kuni kaksteist inimest.

**Väikeettevõte.** Lihtne perioodiline aus vestlus, „kes on ainus, kes seda süsteemi mõistab", toob sageli pinnale kõige kriitilisemad teadmiste koondumise riskid ilma ametlikku instrumenteerimist vajamata. Seadke esikohale kahe või kolme kõige hapra ja koondunuma teadmisvaldkonna dokumenteerimine.

**Suurettevõte.** Nii meeskondadevaheliste sõltuvuste hõõrdumine kui teadmiste koondumine skaleeruvad siin halvasti, sest rohkem meeskondi tähendab rohkem koordineerimispinda ja rohkem kriitilisi süsteeme, mis võivad jääda kahaneva hulga kogenud asjatundjate omandusse. Investeerige selles teemas soovitatud instrumenteerimisse teadlikult, sest mitteametlik teadlikkus ei suuda selles mahus organisatsiooni tõesti katta.

**Valitsus.** Avalikus sektoris levinud pikaealised süsteemid ja pikad töösuhted võivad tekitada näilise stabiilsuse taha peituva tõsise bussiteguri riski, sest kümme aastat omanikku vahetamata süsteem võib sõltuda täielikult ühest või kahest pensionile lähenevast inimesest. Käsitlege teadmiste koondumise mõõtmist tegevuse järjepidevuse küsimusena, mitte lihtsalt inseneeria meeldivusena.

## Näited

**Ettevõte.** Logistikafirma platvormimeeskond avastas alles pärast kriitilist intsidenti võtmeinseneri puhkuse ajal, et keskne marsruutimisalgoritm oli sisuliselt bussiteguriga üks: versioonihalduse ajalugu näitas, et üks inimene oli kirjutanud üle 90% komponendi hiljutistest muudatustest, ja valvekordade andmed näitasid, et sama inimene oli isiklikult lahendanud kõik seotud intsidendid eelneva kahe aasta jooksul. Meeskond algatas teadliku teadmiste levitamise programmi, paarisseansid ja seotud intsidentide omanduse rotatsiooni, ning kaheksa kuud hiljem näitas järelanalüüs, et bussitegur oli tõusnud neljale ja algne insener oli vabanenud uue suurema mõjuga töö jaoks, selle asemel et jääda püsivaks üksikuks rikkepunktiks.

**Valitsus.** Osariigi toetuste ameti inseneriameeskond mõõtis meeskondadevaheliste sõltuvuste hõõrdumist esimest korda pärast korduvaid mitteametlikult märgatud viivitusi ühises sobivuse kontrollimise teenuses. Andmed näitasid, et ühise teenuse meeskonna sõltuvusmuudatuse mediaanne ooteaeg oli üksteist päeva, palju pikem, kui kumbki meeskond mitteametlikult küsides oli eeldanud, ja juurpõhjuseks osutus ebaselge dokumenteerimata taotlusprotsess, mitte võimsuse puudus. Selge lihtsa taotlusprotsessi avaldamine ja ühise teenuse reageerimisaja sihtmärgi kinnitamine viis mediaanse ooteaja ühe kvartaliga alla kahe päeva, ilma lisatööjõuta.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Suhtluse ja koostöö otsese mõõtmise tasuvus on juurpõhjuste tabamine, mida teised mõõtmed valesti omistavad: kvaliteediprobleem, mis näib testimise lüngana, kuid on tegelikult suhtlushäire, raiskab vaeva, kui meeskond püüab seda parandada rohkemate testide lisamisega, mitte aluseks oleva koordineerimistõrke parandamisega. Ülaltoodud bussiteguri näide näitab selle tasuvuse teravaimat versiooni: organisatsioon, mis avastab ja parandab ennetavalt tõsise teadmiste koondumise riski, väldib katastroofilist kulu selle avastamisest tegeliku kriisi ajal, kui ainus kriitilist süsteemi mõistnud inimene pole tõesti saadaval.

Omamise kogukulu on enamasti instrumenteerimise vaev, versioonihalduse, valve ja ülesannete jälgimise andmete ühendamine viisil, mis pole valmiskujul automaatne, pluss perioodiline distsipliin vaadata teadmiste koondumist ja sõltuvuste hõõrdumist selgelt üle. See kulu on tõelise bussiteguri kriisi või kroonilise lahendamata meeskondadevahelise koordineerimistõrke hinnaga võrreldes tagasihoidlik.

## Antimustrid ja lõksud

- **Selle mõõtme vahelejätmine, sest seda on raske automaatselt instrumenteerida:** jätab juurpõhjused valesti teistele, kergemini mõõdetavatele mõõtmetele omistatuks.
- **Struktuuriskeemi käsitlemine tegelike suhtlusmustrite täpse pildina:** sageli vale ja just lünk on koht, kus elavad peidetud pudelikaelad.
- **Bussiteguri eiramine, kuni kriis sunnib selle avastama:** selle teema hoiatatud kõige kahjulikum ebaõnnestumise viis.
- **Eeldus, et dokumentatsiooni olemasolu võrdub selle kasulikkusega:** aegunud või leidmatu sisu annab vähe tegelikku suhtlusväärtust.
- **Meeskondadevahelise hõõrdumise mõõtmine, kuid leitud selge parandatava juurpõhjuse järgi mittetegutsemine:** raiskab diagnostilist investeeringut.
- **Aeglase muutliku sisseelamise käsitlemine puhtalt personaliküsimusena, mitte inseneeria koostöösignaalina:** jätab märkamata tõeliselt kasuliku mõõdetava asendaja.

## Küpsusmudel

- **Tase 1, algatamine:** Suhtlust ja koostööd ei mõõdeta üldse; bussitegur ja meeskondadevaheline hõõrdumine avastatakse ainult kriisi kaudu.
- **Tase 2, arendamine:** Teadmiste koondumisest on mõningane mitteametlik teadlikkus, kuid järjepidevat mõõtmist ega ennetavat uurimist pole.
- **Tase 3, standardimine:** Bussitegurit ja meeskondadevaheliste sõltuvuste hõõrdumist mõõdetakse kriitiliste süsteemide ja ühisteenuste kohta järjepidevalt kogu organisatsioonis.
- **Tase 4, haldamine:** Suhtlusvõrgustiku kaardistamine paljastab perioodiliselt peidetud pudelikaelu ja isoleeritud taskuid ning sisseelamisaega jälgitakse ühise arusaama tervise otsese asendajana.
- **Tase 5, orkestreerimine:** Organisatsioon vähendab teadmiste koondumise riski ja meeskondadevahelist hõõrdumist ennetavalt, enne kui need põhjustavad intsidente, ning suudab näidata konkreetseid sekkumisi, teadlik teadmiste levitamine, selgemad sõltuvusprotsessid, mis parandasid seda mõõdet mõõdetavalt.

## Arutelu ideed

1. Mis on ausalt meie kõige kriitilisema süsteemi bussitegur?
2. Milline meeskondadevaheline sõltuvus on viimases kvartalis põhjustanud kõige rohkem hõõrdumist ja kas me mõõtsime seda?
3. Kas uus meeskonnaliige leiaks meie dokumentatsiooni või avastaks lihtsalt, et see on tehniliselt kusagil olemas?
4. Kas meie mitteametlik suhtlusvõrgustik vastab struktuuriskeemile?
5. Millisel kvaliteedi või rahulolu probleemil võib tegelikult olla koostöö juurpõhjus, mida me pole uurinud?

## Peamised järeldused

- Suhtluse ja koostöö tõrked **maskeeruvad sageli teisteks probleemideks**; vale mõõtmega seotud juurpõhjus raiskab vaeva.
- Jälgige **teadmiste koondumist (bussitegurit)** otse versioonihalduse ja valve andmete abil, selle asemel et oodata, kuni kriis selle paljastab.
- Mõõtke **meeskondadevaheliste sõltuvuste hõõrdumist** selgelt; see on asjaosalistele meeskondadele tavaliselt nähtamatu, kuni seda mõõdetakse.
- Kasutage **sisseelamise aega tootliku panuseni** otsese praktilise asendajana sellele, kui hästi ühine arusaam voolab.
- Kaardistage perioodiliselt **tegelikke suhtlusvõrgustikke**, sest need erinevad sageli oluliselt ametlikust struktuuriskeemist.

## Viited ja lisalugemine

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck ja Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Team Topologies*, Matthew Skelton ja Manuel Pais (meeskondade suhtlusviisid ja meeskondadevaheliste sõltuvuste kujundus).
- *Peopleware: Productive Projects and Teams*, Tom DeMarco ja Timothy Lister (mitteametlikud suhtlusstruktuurid ja nende mõju tootlikkusele).
- Conway, Melvin E., "How Do Committees Invent?" (1968): Conway seaduse lähtekoht suhtlusstruktuuri ja süsteemistruktuuri vahelisest seosest.
