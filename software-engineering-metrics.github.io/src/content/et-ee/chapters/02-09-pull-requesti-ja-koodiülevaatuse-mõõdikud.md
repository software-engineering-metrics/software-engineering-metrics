# 2.9 Pull requesti ja koodiülevaatuse mõõdikud

## Ülevaade ja motivatsioon

[Koodiülevaatus](https://en.wikipedia.org/wiki/Code_review) on tavaliselt suurim üksik ooteaja panustaja teema 2.6 tsükliaja lahutuses ning ka etapp, mille parandamine on kõige otsemalt meeskonna enda kontrolli all, erinevalt ühisest platvormi pudelikaelast või välisest sõltuvusest. See teema käsitleb ülevaatusetapis elavaid konkreetseid mõõdikuid: aeg esimese ülevaatuseni, pull requesti suurus, ülevaatusringide arv ja ülevaatajate koormuse jaotus, ning kuidas neid kasutada ülevaatuse kiiruse parandamiseks, ohverdamata tegelikku kvaliteedikasu, mida ülevaatus peaks andma.

Risk, mille suhtes see teema on kõige valvsam, on selline, mida see raamat pole veel otse käsitlenud: ülevaatuse kiiruse optimeerimine võib hooletult tehtuna vaikselt murendada ülevaatuse kvaliteeti. Meeskond, mis poolitab aja esimese ülevaatuseni, kiites kõik templit lüües heaks, on parandanud mõõdikut, hävitades samas praktika tegeliku väärtuse. Iga selle teema soovitus on kirjutatud seda kompromissi silmas pidades, sest pull requesti mõõdikud on selles raamatus lihtsaimate hulgas mängida viisil, mis näeb armatuurlaual hea välja, tehes aluseks oleva koodibaasi mõõdetavalt halvemaks.

Suurte meeskondade jaoks paljastavad ülevaatuse mõõdikud koormuse tasakaalustamise probleemid, mis muidu on nähtamatud: väike arv vanemaid insenere, kes neelavad ebaproportsionaalse osa ülevaatuskoormusest, konkreetne meeskond või koodibaasi ala, kus ülevaatused järjepidevalt takerduvad, või liiga suurte pull requestide muster, mis teeb põhjaliku ülevaatuse praktiliselt võimatuks hoolimata ülevaataja hoolsusest. Need mustrid kuhjuvad mastaabis palju rohkem kui väikeses meeskonnas, kus igaüks näeb ebatasakaalu otse, ilma et seda pinnale tooks mõõdik.

## Põhiprintsiibid

- **Aeg esimese ülevaatuseni on tavaliselt suurim hoob, mitte ülevaatuse põhjalikkus ise.** Suurem osa viivitusest tuleb sellest, et pull request ootab vaatamist, mitte sellest, et ülevaatusvestlus kestab pärast alustamist kaua.
- **Väiksemad pull requestid vaadatakse üle kiiremini ja põhjalikumalt, mitte lihtsalt kiiremini.** Suurus on hoovapunkt korraga nii kiirusele kui kvaliteedile.
- **Ülevaatuse kiirus ja kvaliteet pole automaatselt vastuolus, kuid neid saab hooletult vahetada.** Kaitske selle vahetuse eest selgelt.
- **Ülevaatajate koormuse ebatasakaal on levinud ja ilma mõõdikuta tavaliselt nähtamatu.** Väike arv inimesi neelab sageli ebaproportsionaalse osa.
- **Need mõõdikud on avatud templilöömise mängimisriskile.** Kiire heakskiit ilma päris kontrollita nurjab ülevaatuse kogu eesmärgi.

## Soovitused

### Jälgige aega esimese ülevaatuseni peamise kiiruse mõõdikuna

Mõõtke vahemik pull requesti avamisest kuni ülevaataja esimese sisulise kommentaari või heakskiiduni, instrumenteerituna automaatselt oma versioonihaldusplatvormilt. See on tavaliselt valitsev ooteaja panustaja ülevaatusetapis (teema 2.5, teema 2.6) ja selle parandamine selgemate ülevaatuse määramise normide, teavitustavade või pühendatud ülevaatusaja plokkidega annab tavaliselt suurima üksiku parandusvõimaluse meeskonna kogu tsükliajale.

### Jälgige pull requesti suurust ja julgustage aktiivselt väiksemaid muudatusi

Mõõtke muudetud ridade või puudutatud failide arvu pull requesti kohta ja käsitlege püsivalt suurt mediaansuurust otse tegelemist väärt signaalina. Väiksemaid pull requeste vaadatakse üle kiiremini ja põhjalikumalt (ülevaataja suudab tegelikult hoida kogu muudatust peas) ning neid on lihtsam tagasi võtta, kui midagi läheb valesti, mis seostub otse teema 2.10 juurutussageduse taga oleva partii suuruse põhimõttega. Julgustage suurte muudatuste jagamist väiksemate, eraldi ülevaadatavate pull requestide jadaks kõikjal, kus töö seda lubab.

### Jälgige ülevaatajate koormuse jaotust selgelt

Jälgige iga inimese lõpetatud ülevaatuste arvu veerevas ajaaknas ja jälgige konkreetselt, kas väike arv inimesi neelab ebaproportsionaalse osa. See muster on levinud, langeb sageli kõige vanematele või usaldatumatele inseneridele ning tekitab nii pudelikaela (nende saadavus piirab kogu meeskonna ülevaatuse läbilaskevõimet) kui ka läbipõlemise riski (teema 3.2 käsitleb heaolu mõõdikuid põhjalikumalt). Roteerige ülevaatusvastutust teadlikult, selle asemel et lasta sel vaikimisi koonduda selle ümber, kes vastab kõige kiiremini.

### Kaitske selgelt templilöömise mängimisriski eest

Paaritage aeg esimese ülevaatuseni kvaliteedisignaaliga: selliste defektide või intsidentide määr, mis jälitatakse muudatusteni, mis kiideti heaks nulli ülevaatuskommentaariga, või hiljuti ülevaadatud koodi liitmisjärgsete paranduste määr. Meeskond, mis parandab ülevaatuse kiirust, kiites heaks ilma päris kontrollita, peaks nägema selle kaitsemõõdiku halvenemist, mis ongi teema 1.2 paaritamise põhimõtte rakendus sellele konkreetsele mõõdikuperekonnale. Ärge ajage ülevaatuse kiirust taga ilma selle vastumõõdikut silmas pidamata.

### Kasutage ülevaatusringide arvu hõõrdumise märkamiseks, mitte üksikisikute hindamiseks

Ülevaatusringide arv, mida pull request enne liitmist läbib, võib viidata tõelisele hõõrdumisele, ebaselged nõuded, erimeelsus lähenemise üle, ebajärjekindlad stiiliootused, mida tasub uurida protsessi tasandil. Vältige selle numbri kasutamist üksikute autorite või ülevaatajate otseseks hindamiseks; suur ringide arv on sagedamini süsteemi või suhtluse signaal kui isiklik, ja selle käsitlemine individuaalse tulemuskaardina riskib just selle hindava nihkega, mille eest teema 1.1 hoiatab.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Puhas optimeerimine aja järgi esimese ülevaatuseni | Kiire selge signaal, lihtne instrumenteerida | Võib kaitseta jäädes soodustada pealiskaudset templit löövat ülevaatust |
| Puhas optimeerimine pull requesti suuruse vähendamiseks | Parandab korraga nii kiirust kui põhjalikkust | Kogu töö ei jagune puhtalt väikesteks juurdekasvudeks |
| Ülevaatuskoormuse ühtlane roteerimine | Vähendab pudelikaela ja läbipõlemise riski | Võib aeglustada erilist asjatundlikkust nõudva spetsialiseeritud raskesti ülevaadatava koodi ülevaatust |
| Ülevaatuse koondamine vanemate inseneride juurde | Sügav valdkonnateadmine järjepidevalt rakendatud | Tekitab aja jooksul pudelikaela ja läbipõlemise riski |

Keskne pinge on **kiirus versus kontrolli sügavus**. Iga selle teema võte ülevaatuse kiirendamiseks, kiirem esimene vastus, väiksemad pull requestid, hajutatum ülevaatajate koormus, kannab teatud riski vahetada päris kontroll ära, kui seda tehakse ilma selle teema soovitatud kvaliteedi kaitsemõõdikuta. Lahendage pinge, paaritades iga kiirusemõõdiku kvaliteedisignaaliga, mida jälgitakse samal perioodil, et meeskond saaks eristada tõelist protsessi paranemist vaikselt murenevast ülevaatusstandardist.

## Küsimused meeskonnaga arutamiseks

1. **Mis on meie tegelik aeg esimese ülevaatuseni ja kui suure osa kogu tsükliajast ülevaatusetapp neelab?** Tõmmake päris number, selle asemel et toetuda muljele; ülevaatuse ooteaeg on sageli suurem, kui meeskonnad eeldavad, just sellepärast, et ootamise, mitte aktiivse töötamise aega on lihtne alahinnata.

2. **Mis on meie mediaanne pull requesti suurus ja kui palju ülevaatuse viivitusest kahaneks, kui see suurus väheneks?** Suuri pull requeste on nii aeglasem üle vaadata kui ka tõenäolisemalt saavad need pealiskaudse ülevaatuse lihtsalt sellepärast, et ülevaataja ei suuda kogu asja korraga peas hoida. Vaadake tegelikku suuruste jaotust, mitte ainult mediaani.

3. **Kas ülevaatuskoormus on koondunud väikese arvu inimeste kätte ja mis juhtuks meie ülevaatuse läbilaskevõimega, kui üks neist oleks kaks nädalat eemal?** See küsimus toob korraga pinnale nii pudelikaela kui läbipõlemise riski. Tõmmake tegelikud ülevaatajate koormuse andmed, selle asemel et toetuda muljele.

4. **Kas oleme kunagi parandanud ülevaatuse kiiruse mõõdikut viisil, mis järele mõeldes vähendas tegelikku kontrolli?** Olge siin ausad; see on täpselt see templilöömise risk, mida see teema nimetab, ja sellesse on lihtne libiseda ilma teadliku otsuseta.

5. **Mida näitab meie meeskonnas tavaliselt suur ülevaatusringide arv: tõelist erimeelsust, ebaselgeid nõudeid või ebajärjekindlaid stiiliootusi?** Vaadake valimit ebatavaliselt suure ringide arvuga pull requeste ja diagnoosige tegelik muster, selle asemel et eeldada, et see peegeldab halvasti autorit või ülevaatajat.

6. **Kas meil on ülevaatuse kiiruse mõõdikutega paaritatud kvaliteedi kaitsemõõdik või jälgime kiirust eraldi?** Kui aus vastus on, et sellist kaitsemõõdikut pole, on see lünk, mille tasub teema 1.2 paaritamise põhimõtte järgi sulgeda, enne kui ülevaatuse kiirust edasi suruda.

## Sektori vaade

**Idufirma.** Väikeses meeskonnas on ülevaatus sageli vaikimisi kiire, vahel peaaegu liiga kiire, ühe heakskiitjaga ülevaatus minimaalse kontrolliga, sest kõik usaldavad kõiki. Meeskonna kasvades tuleb jälgida, et ülevaatuse kvaliteet ei skaleeruks mittekaasaskäivalt, sest viie inseneri puhul toiminud mitteametlik usaldus ei toimi automaatselt viiekümne puhul.

**Väikeettevõte.** Enamik versioonihaldusplatvorme annab valmiskujul liitmisaja ja ülevaatuste arvu statistika; kasutage neid, selle asemel et ehitada kohandatud instrumenteerimist. Peamine omaks võtmist väärt distsipliin on lihtsalt märgata, kas ülevaatuskoormus on meeskonna kasvades vaikselt koondunud ühele või kahele inimesele.

**Suurettevõte.** Ülevaatajate koormuse ebatasakaal ja spetsialiseeritud teadmiste pudelikaelad on siin eriti levinud, sest sügav valdkonnateadmine kriitilises süsteemis võib koondada ülevaatusvastutuse väikesele rühmale hoolimata meeskonna suurusest. Investeerige teadlikku teadmiste jagamisse ja ülevaatuste rotatsiooni, et asjatundlikkust levitada, vähendades nii pudelikaela kui ka riski, et teadmised elavad liiga väheses inimeses.

**Valitsus.** Ülevaatusprotsessid kannavad siin sageli kvaliteedieesmärkide kõrval vastavuskoormat, mis võib pull requeste teadlikult suuremaks ja ülevaatusi aeglasemaks teha. Kus tõelised vastavusnõuded eeldavad põhjalikku ülevaatust, suunake parandusjõupingutus ooteaja vähendamisele (kiirem ülevaataja määramine, selgem sorteerimine), mitte ülevaatuse tegeliku sügavuse ohverdamisele, ja dokumenteerige kompromiss selgelt, kui kontroll peab regulatiivsetel põhjustel jääma raskeks.

## Näited

**Ettevõte.** Küberturbefirma inseneriorganisatsioon leidis, et käputäis peainsenere lõpetas üle 40% kõigist koodiülevaatustest kahesaja inimese organisatsioonis, ebatasakaal, mida keegi polnud otse mõõtnud, kuni ülevaatajate koormuse andmed tõmmati. See koondumine oli nii pudelikael, sest nende inseneride saadavus piiras kogu organisatsiooni ülevaatuse läbilaskevõimet, kui ka läbipõlemise risk, mille märkis eraldi kaasatuse küsitlus (teema 3.2). Organisatsioon võttis kasutusele struktureeritud ülevaatuste rotatsiooni programmi koos sihitud teadmiste jagamise sessioonidega ning kahe kvartaliga oli ülevaatuskoormus levinud palju laiemale rühmale, kusjuures aeg esimese ülevaatuseni paranes väiksema pudelikaela otsese kõrvalmõjuna.

**Valitsus.** Maksuameti inseneriameeskond, mis oli surve all tarnekiirust parandada, seadis sihi poolitada aeg esimese ülevaatuseni. Ühe kvartali jooksul siht saavutati, kuid järgnenud kvaliteediaudit leidis liitmisjärgsete defektiparanduse pull requestide järsu kasvu, mis oli koondunud muudatustesse, mis olid heaks kiidetud ühe lühikese kommentaariga. Meeskonna lahendus paaritas kiirusesihi selge kvaliteedi kaitsemõõdikuga, liitmisjärgsete paranduste määraga kahe nädala jooksul pärast ülevaatust, ja koolitas meeskonda uuesti selles, mida sisuline ülevaatus tegelikult nõuab, taastades päris kontrolli ja säilitades suurema osa kiiruse paranemisest, mis tulenes paremast ülevaatajate määramisest ja väiksematest pull requestidest.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Hästi juhitud ülevaatuse mõõdikute tasuvus on kiirem tarne ilma kvaliteeti ohverdamata, mis on haruldane kombinatsioon: enamik tarne parandusi vahetab kiirust kusagil riski vastu, kuid ülevaatusetapi parandused, väiksemad pull requestid, parem koormuse jaotus, kiirem esimene vastus, parandavad tõeliselt mõlemat korraga, kui neid tehakse koos selle teema soovitatud kvaliteedi kaitsemõõdikuga. Ülaltoodud küberturbe näide on tüüpiline: pudelikaela parandamine parandas kiirust, samal ajal kui aluseks olev ülevaatuse kvaliteet kui midagi hoopis paranes, sest teadmised levisid laiemalt.

Omamise kogukulu on väike: suurem osa neist mõõdikutest tuleb otse olemasolevatest versioonihaldusplatvormi andmetest minimaalse lisainstrumenteerimisega ning protsessimuudatused, millele need viitavad, ülevaatuste rotatsioon, väiksemate pull requestide julgustamine, maksavad peamiselt distsipliini, mitte tööriistade investeeringut.

## Antimustrid ja lõksud

- **Aja esimese ülevaatuseni optimeerimine ilma paaritatud kvaliteedi kaitsemõõdikuta:** kutsub templit löövat heakskiitmist, mis nurjab ülevaatuse eesmärgi.
- **Ülevaatajate koormuse koondumise eiramine:** tekitab nii pudelikaela kui läbipõlemise riski, mis jääb nähtamatuks, kuni seda mõõdetakse.
- **Ülevaatusringide arvu käsitlemine individuaalse tulemuskaardina:** see on sagedamini süsteemi või suhtluse signaal kui isiklik.
- **Püsivalt suurte pull requestide aktsepteerimine vältimatuna:** enamikku suuri muudatusi saab jagada rohkem, kui meeskonnad esialgu eeldavad.
- **Ühtlase ülevaatuse sügavuse rakendamine muudatuse riskist hoolimata:** raiskab kontrolli madala riskiga muudatustele ja jätab võimalikult kõrge riskiga muudatused alakontrollituks.
- **Ülevaatuse kiiruse mõõtmine, kontrollimata kunagi, kas päris kontroll selle kõrval langes:** kõige levinum viis, kuidas see mõõdikuperekond kogemata mängitud saab.

## Küpsusmudel

- **Tase 1, algatamine:** Ülevaatuse mõõdikuid ei jälgita; ülevaatuskoormuse jaotus ja pull requesti suurus on nähtamatud.
- **Tase 2, arendamine:** Platvormi vaikeväärtustest on veidi ülevaatuse kiiruse andmeid, kuid kvaliteedi kaitsemõõdikut ega aktiivset ülevaatajate koormuse juhtimist pole.
- **Tase 3, standardimine:** Aega esimese ülevaatuseni, pull requesti suurust ja ülevaatajate koormust jälgitakse järjepidevalt, kiiruse parandustega on paaritatud selge kvaliteedi kaitsemõõdik.
- **Tase 4, haldamine:** Ülevaatajate koormust tasakaalustatakse aktiivselt rotatsiooni ja teadmiste jagamisega; ringide arvu mustreid uuritakse protsessi, mitte üksikisiku tasandil.
- **Tase 5, orkestreerimine:** Ülevaatusetapi mõõdikud informeerivad otse protsessiinvesteeringuid ja organisatsioon suudab pikema perioodi jooksul näidata nii ülevaatuse kiiruse kui ka ülevaatusega seotud kvaliteeditulemuste üheaegset paranemist.

## Arutelu ideed

1. Mis on meie praegune mediaanaeg esimese ülevaatuseni ja kuhu see aeg tegelikult läheb?
2. Kas meie ülevaatuskoormus on koondunud väikese arvu inimeste kätte ja mis on risk, kui üks neist pole saadaval?
3. Kas oleme kunagi parandanud ülevaatuse kiirust päris kontrolli arvelt, kasvõi kogemata?
4. Mis on meie mediaanne pull requesti suurus ja kui palju väiksemad võiksid enamik muudatusi realistlikult olla?
5. Kas käsitleme suurt ülevaatusringide arvu süsteemi signaalina või üksikisiku hinnanguna?

## Peamised järeldused

- **Aeg esimese ülevaatuseni** on tavaliselt suurim üksik hoob ülevaatusetapis, suurem kui ülevaatusvestluse pikkus ise.
- **Väiksemad pull requestid** parandavad korraga nii ülevaatuse kiirust kui põhjalikkust.
- **Ülevaatajate koormuse ebatasakaal** on levinud ja ilma otsese mõõtmiseta tavaliselt nähtamatu; see tekitab nii pudelikaela kui läbipõlemise riski.
- Paaritage iga ülevaatuse kiiruse mõõdik selge **kvaliteedi kaitsemõõdikuga**, et püüda templilöömise mängimisriski, millele see mõõdikuperekond on eriti altis.
- Kasutage **ülevaatusringide arvu** süsteemitaseme hõõrdumise diagnoosimiseks, mitte üksikute autorite või ülevaatajate hindamiseks.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (koodiülevaatuse praktikad ja nende seos tarnetulemuslikkusega).
- *Modern Code Review* uurimus, Alberto Bacchelli ja Christian Bird (empiiriline uurimus koodiülevaatuse praktikatest mastaabis).
- *Peer Reviews in Software: A Practical Guide*, Karl E. Wiegers (ülevaatusprotsessi kujundus ja selle kompromissid).
- *The Principles of Product Development Flow*, Donald G. Reinertsen (partii suuruse arutlus pull requesti suuruse puhul).
