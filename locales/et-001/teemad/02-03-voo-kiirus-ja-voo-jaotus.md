# 2.3 Voo kiirus ja voo jaotus

## Ülevaade ja motivatsioon

**Voo kiirus** on antud perioodil lõpetatud voo elementide (teema 2.2) arv, Flow Framework'i [läbilaskevõime](https://en.wikipedia.org/wiki/Throughput) mõõt. **Voo jaotus** on iga voo elemendi tüübi, funktsioonide, defektide, riski ja võla, osakaal samal perioodil lõpetatud elementide seas. Need kaks mõõdikut on kavandatud koos loetama: ainuüksi kiirus vastab küsimusele „kui palju me tarnisime" ja ainuüksi jaotus küsimusele „millist laadi töö see oli", kuid kumbki küsimus ei tähenda teiseta palju. Meeskond võib tõsta kiirust, samal ajal kui jaotus nihkub vaikselt funktsioonidest defektide ümbertegemise poole, mis näeb kiiruse diagrammil välja kiirendusena ja on tegelikult langeva kvaliteedi sümptom.

See paarilisus on sama distsipliin, mida teema 1.2 nõuab iga selle raamatu mõõdikuperekonnalt: ärge kunagi esitage kiirusnumbrit ilma kaitsemõõdikuta, mis näitab, mida see kiirus maksis. Voo kiirus on selle osa otseseim läbilaskevõime mõõdiku üldistus, vaimult lähemal juurutussagedusele (teema 2.10) kui ühelegi muule numbrile selles raamatus, kuid elemenditüübist teadlik viisil, mida juurutussagedus kunagi polnud. Juurutussagedus ütleb, kui sageli kood tootmisse jõuab; voo kiirus koos jaotusega ütleb, kui sageli väärtus tootmisse jõuab ja millist laadi väärtus see on.

Paljusid paralleelseid väärtusvooge juhtivate suurte meeskondade jaoks paljastab see paarilisus mustri, mille üksik läbilaskevõime number täielikult peidab: väärtusvoo, mille kiirus näib terve, samal ajal kui jaotus on vaikselt nihkunud peaaegu puhta funktsioonitöö poole, näljutades vaikselt võla ja riski võimsust, mis teema 2.2 hoiatuse järgi vajab teadlikku kaitset. Tootesarjade läbilaskevõimet võrdlevad ettevõtted ja järelevalveorganitele tarneväljundist aru andvad valitsusasutused vajavad mõlemad seda paarilisust, et mitte pidada toorest väljundit tõeliseks jätkusuutlikuks edasiminekuks.

## Põhiprintsiibid

- **Kiirus ilma jaotuseta peidab, mida tegelikult tarniti.** Kasvav elementide arv ei ütle midagi selle kohta, kas see arv on terve, mängitud või vaikselt kallutatud lihtsaima saadaoleva töö poole.
- **Jaotus ilma kiiruseta peidab mastaabi.** Tervelt näiv protsendijaotus tähendab vähe, kui te ei tea, kui palju kogu tööd see esindab.
- **Neid kaht mõõdikut tuleb alati koos esitada.** See on teema 1.2 kaitsemõõdiku paaritamise põhimõtte otsene rakendus vooandmetele.
- **Kiirus on avatud samale asendamise mängimisele nagu iga elementide loendamise mõõdik.** Raske töö jagamine paljudeks väikesteks lihtsateks elementideks paisutab arvu, andmata proportsionaalselt rohkem väärtust.
- **Terve jaotus sõltub kontekstist, mitte pole fikseeritud siht.** Teema 2.2 käsitleb seda põhjalikult; kiirust ja jaotust tuleks alati tõlgendada konteksti vihjatud sihi vastu.

## Soovitused

### Esitage voo kiirust trendijoonena, mitte üksiku perioodi numbrina

Ühe perioodi elementide arv on mürarikas ja kergesti valesti loetav. Joonistage voo kiirus mitme järjestikuse perioodi üle ja vaadake trendi, mitte üht andmepunkti, sama distsipliin, mida teema 1.6 soovitab iga loomuliku varieeruvusega aegrea mõõdiku puhul.

### Ärge esitage voo kiirust kunagi ilma selle kõrvale jaotuseta

Käsitlege seda iga armatuurlaua või aruande range reeglina, mitte toreda lisana. Üksi näidatud kiiruse diagramm kutsub just selle teema alguses kirjeldatud vääriti lugemist: kasvav läbilaskevõime, mis on tegelikult kasvav ümbertegemise või lihtsa funktsioonitöö osakaal, mis tõrjub välja võla ja riski võimsuse. Pange mõlemad samale vaatele, alati.

### Kaaluge kiirust suuruse või keerukuse järgi, kui elementide suurused erinevad palju

Toores elementide loendus käsitleb üherealist seadistusmuudatust ja mitmenädalast arhitektuurimigratsiooni võrdsetena, mis kutsub sama asendamise mängimist, mida see raamat on juba juurutussageduse puhul nimetanud (teema 2.10): raske töö jagamine paljudeks väikesteks elementideks paisutab arvu, andmata proportsionaalselt rohkem. Kus elementide suurused erinevad palju, kaaluge kiirust jämeda suuruse- või keerukushinnangu järgi või jälgige toore arvu kõrval keskmist elemendi suurust, et kahanev keskmine suurus kasvava arvu kõrval oleks nähtav, mitte peidetud.

### Jälgige voo jaotuses nihet, mitte ainult praegust hetkvõtet

Voo jaotuse kõige kasulikum signaal on harva selle perioodi täpsed protsendid; see on muutuse suund mitme perioodi üle. Püsiv nihe, funktsioonid tõusevad, samal ajal kui võlg ja risk vaikselt kahanevad, on väärt osapooltega arutamist ammu enne, kui sellest saab selline kvaliteedi- või turvaprobleem, mille kohta teema 2.2 hoiatab, et see kuhjub funktsioonitehase mustri all nähtamatult.

### Võrrelge voo kiirust väärtusvoogude vahel ainult tõelise ettevaatusega

Kahe erineva elementide granulaarsuse, meeskonna suuruse või tootefaasiga väärtusvoo toorkiirused pole otse võrreldavad, sama õiglusprobleem, mida teema 2.10 nimetab meeskondadevahelise juurutussageduse kohta. Kasutage kiirust esmalt väärtusvoo enda trendiks ja proovige väärtusvoogude vahelist võrdlust alles pärast kinnitamist, et elementide määratlused ja granulaarsus on tõeliselt võrreldavad.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ainult toores elementide loendamise kiirus | Lihtne arvutada ja selgitada | Avatud asendamise mängimisele; peidab, millist väärtust tarniti |
| Kiirus koos jaotusega | Näitab nii mastaapi kui väärtuse segu koos | Tähenduseks vaja distsiplineeritud voo elementide liigitamist (teema 2.2) |
| Suurusega kaalutud kiirus | Peab vastu elementide suuruse jagamise asendamise mängimisele | Nõuab meeskonnas järjepidevat kokkulepitud suurusemeetodit |
| Väärtusvoogude vaheline kiiruse võrdlus | Kasulik portfellitaseme investeerimisotsusteks | Kergesti ebaõiglane, kui pole kinnitatud tõeliselt võrreldavad määratlused |

Keskne pinge on **lihtsus versus mängimiskindlus**. Toorest elementide arvu on lihtsaim arvutada ja selgitada, kuid seda on ka lihtsaim paisutada, jagades rasket tööd paljudeks väikesteks tükkideks. Lahendage pinge, hoides põhimõõdiku lihtsana, toores kiirus koos jaotusega, ja reserveerides suurusega kaalumise väärtusvoogudele, kus elementide suurused teadaolevalt erinevad nii palju, et lihtne loendus on muutunud aktiivselt eksitavaks.

## Küsimused meeskonnaga arutamiseks

1. **Kui esitame voo kiirust, kas voo jaotus näidatakse alati selle kõrval või seisab kiirus vahel üksi?** Kiirusnumber ilma jaotuseta on selle teema enda keskse põhimõtte järgi puudulik pilt. Kontrollige selle lünga suhtes tegelikke armatuurlaudu ja aruandeid.

2. **Kas meie keskmine elemendi suurus on kasvava kiiruse kõrval muutunud ja kas me teaksime, kui oleks?** Kahanev keskmine suurus kasvava arvu kõrval on voo elementidele rakendatud asendamise mängimise spetsiifiline tunnus. Tõmmake tegelikud andmed, selle asemel et eeldada, et mustrit pole.

3. **Kas oleme kunagi võrrelnud oma kiirust teise meeskonna omaga, kinnitamata, et elementide määratlused ja granulaarsus tegelikult ühtivad?** Ebaõiglane võrdlus võib siin survestada meeskonda oma numbreid mängima, lihtsalt et võrreldav paista, korrates sama riski, mida see raamat juba juurutussageduse puhul nimetab.

4. **Kas meie voo jaotus on viimastel perioodidel ühes suunas nihkunud ja kas keegi otsustas selle teadlikult?** Aeglast nihet on perioodi kaupa lihtne märkamata jätta. Joonistage mitu perioodi koos ja otsige ausalt trendi, enne kui eeldate, et praegune jaotus on stabiilne.

5. **Kui keegi tahaks paisutada meie voo kiirust rohkema päris töö tegemata, mis oleks lihtsaim viis seda teha ja kas meie praegune aruandlus püüaks selle?** Käige läbi raskete elementide lihtsateks jagamise konkreetne mehaanika ja arutage, kas teie armatuurlaud tegelikult selle mustri paljastaks.

6. **Kas meie kiiruse ja jaotuse numbrid jõuavad kunagi äriliste osapoolteni koos või liigub ülespoole ainult kiiruse pealkiri?** Paaritamise põhimõte kaitseb vääriti lugemise eest ainult siis, kui andmete põhjal otsustavad inimesed näevad tegelikult mõlemat poolt.

## Sektori vaade

**Idufirma.** Voo kiirust on selles mahus tavaliselt lihtne mitteametlikult jälgida, sest kogu meeskonnal on läbilaskevõimest juba jäme tunne. Kasulik distsipliin on paaritada see jaotusega, kasvõi mitteametlikult, et asutaja ei peaks kasvavat piletite sulgemise arvu tõeliseks funktsioonide edasiminekuks, kui arv koosneb tegelikult varajase etapi vigade parandamisest.

**Väikeettevõte.** Jälgige kiirust ja jaotust koos selles kerges tööriistas, mida juba kasutate voo elementide liigitamiseks (teema 2.2); eraldi analüütikaplatvormi selles mahus pole vaja. Mõlema alati kõrvuti vaatamise harjumus on olulisem kui tööriistade keerukus.

**Suurettevõte.** Väärtusvoogude vaheline kiiruse võrdlus on selles mahus portfellitaseme prioriseerimiseks ahvatlev ja just seal on õiglusrisk suurim, sest eri tootesarjadel on õigustatult väga erinev elementide granulaarsus. Investeerige võrreldavate määratluste kinnitamisse, enne kui kasutate kiiruse võrdlusi meeskondadevaheliste investeerimisotsuste põhjendamiseks.

**Valitsus.** Voo kiirus koos jaotusega annab avaliku sektori tehnoloogiajuhile järelevalveorganitele tarneväljundist aruandmiseks palju tugevama tõendusbaasi kui ainult toores läbilaskevõime, sest see näitab mitte ainult, kui palju tarniti, vaid et segu peegeldab teadlikku kaitstavat jaotust uue funktsionaalsuse, defektide parandamise ja riskijuhtimise vahel.

## Näited

**Ettevõte.** Tarkvaratarnija platvormimeeskond teatas kolm järjestikust kvartalit pidevalt kasvavat voo kiirust, trendi, mida juhtkond tähistas tarne kiirenemisena. Voo jaotuse lähem vaatlus, mida küsiti alles pärast kliendi eskalatsiooni korduvate vigade üle, näitas, et „funktsioonide" osakaal selles kasvavas kiiruses oli tegelikult sama perioodi jooksul langenud 70%-lt 45%-le, kusjuures lünga täitsid defektiparanduse elemendid. Meeskond oli tarninud rohkem elemente, kuid kahanev osa neist oli uus väärtus; ülejäänu oli ümbertegemine, mille kiiruse diagramm üksi oli täielikult varjanud.

**Valitsus.** Riikliku statistikaameti andmeplatvormi meeskond jälgis voo kiirust peamise tarne mõõdikuna iga-aastases aruandes järelevalvenõukogule. Kui nõukogu liige küsis, kui suur osa sellest kiirusest oli uus avalikkusele suunatud võimekus, avastas meeskond, et polnud numbrit kunagi voo elemendi tüübi järgi jaotanud ega osanud otse vastata. Amet võttis seejärel kasutusele paarilise kiiruse ja jaotuse aruandluse, mis näitas, et uuest andmekaitsemäärusest tingitud riski- ja vastavustöö oli õigustatult neelanud kasvavat osa võimsusest, kaitstav jaotus, mille nõukogu kohe aktsepteeris, kui see oli selgelt näidatud, mitte jäetud seletamatusse kiiruse langusesse peidetuks.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Kiiruse jaotusega paaritamise tasuvus on tarneväljundi ausam ja kaitstavam ülevaade, kui kumbki number eraldi annab. Ülaltoodud tarkvaratarnija näide, avastus, et kasvav kiirus peegeldas tegelikult langevat funktsioonide väljundit, on just selline vääriti lugemine, mida see paarilisus ennetab, ning mustri varane püüdmine on palju odavam kui selle avastamine alles siis, kui kliendile suunatud kvaliteediprobleem küsimuse tõstatab.

Omamise kogukulu on minimaalne, kui voo elementide liigitamine (teema 2.2) on juba paigas: jaotus on juba liigitatud elementide lihtne koond ja mõlema mõõdiku koos näitamise distsipliin on aruandluskokkulepe, mitte tehniline investeering. Suurem osa selle teema soovituste kulust maksti juba siis, kui organisatsioon võttis esimest korda kasutusele ausa voo elementide liigitamise.

## Antimustrid ja lõksud

- **Voo kiiruse esitamine ilma jaotuseta:** selle teema südames olev mängimisvektor. Tarnesurve all meeskond võib tõsta elementide arvu, eelistades väikest lihtsat funktsioonitööd ja vältides raskemaid võla-, riski- või defektielemente, või jagades suuri elemente paljudeks väikesteks, ning üksi näidatud kiiruse diagramm loetakse kiirendusena, mitte tarnitava tegeliku nihkena. Kaitsemeede on sama paaritamise distsipliin, mida teema 1.2 nõuab kogu raamatus: ärge näidake kunagi kiirust ilma jaotuseta ja kontrollige perioodiliselt arvu kõrval keskmist elemendi suurust, et püüda just jagamist.
- **Kiiruse võrdlemine erineva elementide granulaarsusega väärtusvoogude vahel:** annab ebaõiglase eksitava võrdluse.
- **Ühe perioodi jaotuse pidamine stabiilseks:** jätab märkamata aeglase tähendusrikka nihke, mida ainult trendivaade näitab.
- **Ainult kiiruse pealkirja jõudmine äriliste osapoolteni:** loovutab paaritamise põhimõtte kogu kaitsva väärtuse.
- **Keskmise elemendi suuruse eiramine kasvavat kiirust tähistades:** jätab märkamata asendamise mängimise spetsiifilise tunnuse.
- **Kiiruse sihi seadmine ilma viiteta jaotusele:** kutsub täpselt seda mängimist, mille eest see teema nimeliselt hoiatab.

## Küpsusmudel

- **Tase 1, algatamine:** Voo kiirust, kui seda jälgitakse, esitatakse üksi ilma jaotuse andmeteta ja keegi pole asendamise mängimist kontrollinud.
- **Tase 2, arendamine:** Mõned meeskonnad jälgivad jaotust, kuid seda ei paaritata aruandluses järjepidevalt kiirusega ega vaadata trendina üle.
- **Tase 3, standardimine:** Kiirust ja jaotust esitatakse alati koos, vaadatuna trendidena, keskmist elemendi suurust jälgitakse asendamise mängimise püüdmiseks.
- **Tase 4, haldamine:** Jaotuse nihet uuritakse ennetavalt, enne kui sellest saab kvaliteedi- või turvaprobleem, ning väärtusvoogude vahelisi kiiruse võrdlusi tehakse alles pärast tõeliselt võrreldavate määratluste kinnitamist.
- **Tase 5, orkestreerimine:** Kiirus ja jaotus informeerivad otse portfellitaseme investeerimisotsuseid ja organisatsioon suudab näidata konkreetseid juhtumeid, kus jaotuse nihe tabati ja parandati enne nähtava rikke tekkimist.

## Arutelu ideed

1. Kas meie voo kiiruse aruandlus sisaldab alati jaotust või oleme kunagi näidanud üht ilma teiseta?
2. Kas meie keskmine voo elemendi suurus on hiljuti koos kiiruse muutusega nihkunud?
3. Kas me teaksime, kui meie voo jaotus oleks viimaste kvartalite jooksul püsivalt nihkunud?
4. Mida võtaks see, et keegi paisutaks meie kiirust rohkema päris väärtuse tarnimata, ja kas me märkaksime?

## Peamised järeldused

- **Voo kiirus** mõõdab läbilaskevõimet; **voo jaotus** mõõdab, millist laadi tööd see läbilaskevõime esindab. Esitage need alati koos.
- See paarilisus on teema 1.2 **kaitsemõõdiku põhimõtte** otsene rakendus: ärge näidake kunagi kiirusnumbrit ilma konteksti sellest, mida see maksis.
- Teema keskne mängimisvektor on **ainuüksi kiiruse esitamine**, mis võib peita nihet lihtsa funktsioonitöö poole või elementide jagamist, mis paisutab arvu, andmata proportsionaalset väärtust.
- **Jaotuse nihe** on kõige nähtavam trendina mitme perioodi üle, mitte ühegi perioodi hetkvõttes.
- **Väärtusvoogude vahelised kiiruse võrdlused** vajavad õigluseks tõeliselt võrreldavaid elementide määratlusi; ilma nendeta eksitavad need rohkem kui informeerivad.

## Viited ja lisalugemine

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble ja Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
