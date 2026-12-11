# 4.5 Tehnilise võla mõõtmine

## Ülevaade ja motivatsioon

**[Tehniline võlg](https://en.wikipedia.org/wiki/Technical_debt)**, Ward Cunninghami loodud metafoor, kirjeldab varasemate otseteede kogunenud hinda, mugavaid otsuseid, mis tõid midagi varem tarnesse, kuid jätsid koodibaasi hiljem raskemini muudetavaks, samamoodi nagu finantsvõlg laseb teil praegu kulutada hilisema intressi hinnaga. Iga koodibaas kannab teatud tehnilist võlga ja see pole automaatselt läbikukkumine; metafoori tegelik väärtus on, et see raamib võla hallatava kompromissina, mitte häbistava saladuse ega vältimatu püsiva koormana. See teema räägib selle kompromissi nähtavaks ja hallatavaks muutmisest mõõtmise kaudu, selle asemel et jätta see ebamääraseks igavesti tahaplaanile lükatud mureks, mida iga insener tajub, kuid millele keegi ei saa tõendiga tegutseda.

Sellele eelnevad teemad, keerukus (4.1), katvus (4.2), muutlikkus ja kuumad punktid (4.3) ning staatiline analüüs (4.4), toovad igaüks pinnale tehnilise võla ühe tahu. Selle teema ülesanne on süntees: muuta need eraldi signaalid, pluss kirjed, mis ei ilmu kunagi üheski automaatses skannis (dokumenteerimata arhitektuuriline otsetee, teadlikult edasi lükatud migratsioon), üheks prioriseeritud nähtavaks mahajäämuseks, mis võistleb investeeringu pärast funktsioonitööga õiglaselt, selle asemel et vaikimisi kaotada see võistlus lihtsalt sellepärast, et sellel pole külge mõõdikut ega planeerimiskoosolekutel eestkõnelejat.

Suurte meeskondade jaoks kuhjub juhtimata tehniline võlg viisil, mis on tõeliselt ohtlik ja kergesti alahinnatav: iga uus otsetee teeb järgmise muudatuse veidi raskemaks, mis tekitab surve rohkemateks otseteedeks, mis kuhjub edasi. Aastaid süsteeme hooldavad ettevõtted ja valitsusorganisatsioonid on sellele kuhjumisefektile eriti avatud ning selle teema keskne soovitus, nähtav kvantifitseeritud prioriseeritud võlamahajäämus, on mehhanism, mis laseb organisatsioonil kompromissi tegelikult teadlikult juhtida, selle asemel et triivida kriisi.

## Põhiprintsiibid

- **Tehniline võlg on teadlik metafoor hallatava kompromissi kohta, mitte häbistav saladus.** Osa võlast, mis on teadlikult võetud, on mõistlik äriotsus.
- **Mõõtmata võlg kaotab vaikimisi prioriseerimise võistluse funktsioonitööle,** mitte sellepärast, et see loeks vähem, vaid sellepärast, et sellel pole nähtavat eestkõnelejat.
- **Kvantifitseerige võlg terminites, mida otsustajad saavad kaaluda: parandamise kulu versus kandmise kulu.** Ebamäärane väide „kood on segane" võistleb harva hästi konkreetse funktsioonitaotlusega.
- **Võlg kuhjub.** Iga uus otsetee teeb tulevased muudatused veidi raskemaks ja see mõju kiireneb, kui seda juhtimata jätta.
- **Mitte kogu võlga ei tohiks tasuda.** Osa on väärt lõputult kandmist, kui selle parandamise kulu ületab sellega elamise kulu.

## Soovitused

### Ehitage nähtav ühtne tehnilise võla mahajäämus

Koondage selle osa varasemate teemade signaalid, keerukuse kõrvalekalded, madala mutantide tapmise määraga alad, kuumad punktid, lahendamata staatilise analüüsi leiud, koos võlakirjetega, mida suudab tuvastada ainult inimene (arhitektuuriline otsetee, edasi lükatud sõltuvuse uuendus, dokumenteerimata ümbersõit), üheks nähtavaks mahajäämuseks, mida jälgitakse sama range ja nähtava distsipliiniga nagu teie funktsioonide mahajäämust. Võlg, mis elab ainult üksikute inseneride mälus või laialipillatud koodikommentaarides, prioriseerimise seisukohalt sisuliselt ei eksisteeri.

### Kvantifitseerige iga võlakirje hind ja kandmise hind

Hinnake iga kirje kohta kaks numbrit: parandamise hind (insenerivaeva aeg, parandamise enda risk) ja parandamata kandmise hind (kui palju aeglasemaks muutub seotud töö, kui palju lisa defektiriski see kannab, kui palju see muud tööd blokeerib). See raamistus, mis on otse laenatud finantsvõla metafoori enda loogikast, annab otsustajatele päris aluse võrrelda funktsioonitöö hinna ja eeldatava väärtusega, mitte abstraktse kvantifitseerimata kaebusega.

### Prioriseerige mõju, mitte vanuse ega valjeima eestkõneleja järgi

Järjestage võlakirjed kandmise hinna ja selle järgi, kui sageli mõjutatud koodi puudutatakse (teema 4.3 muutlikkuse andmed on siin otse kasulikud): harva muudetavas koodibaasi nurgas asuv kirje, olgu see kui ebameeldiv, loeb palju vähem kui see, mis asub otse teie aktiivseima arenduse teel. Pange vastu kiusatusele prioriseerida selle järgi, milline kirje on kõige kauem mahajäämuses olnud või milline insener seda kõige püsivamalt kaitseb, kummalgi pole usaldusväärset korrelatsiooni tegeliku ärimõjuga.

### Eraldage võla parandamisele pühendatud kaitstud võimsus

Võlamahajäämus, mis peab igas planeerimistsüklis kirje kaupa võistlema iga saabuva funktsioonitaotlusega, kipub järjepidevalt kaotama, sest funktsioonitööl on tavaliselt selgem ja vahetum äriline eestkõneleja. Eraldage kaitstud osa insenervõimsusest, levinud muster on kuskil 10% ja 20% vahel, spetsiaalselt võla parandamiseks, otsustatuna ette, mitte iga sprint uuesti läbiräägituna, et võla tasumine toimuks tavapäraselt, mitte ainult kriisi järelmõjuna.

### Aktsepteerige osa võlast püsivana ja öelge seda selgelt

Mitte iga kirje ei kuulu aktiivsesse parandusplaani. Kus parandamise hind tõesti ületab kirje lõputu kandmise hinna, eriti stabiilses, harva puudutatavas, varsti käibelt kõrvaldatavas süsteemis oleva koodi puhul, dokumenteerige see otsus selgelt ja viige kirje teadlikult tahaplaanile seatud kategooriasse, selle asemel et lasta sellel lõputult aktiivses mahajäämuses istuda, kus selle jätkuv kohalolu vihjab vaikselt tööle, mida kunagi tegelikult ei tehta.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ametliku võla jälgimise puudumine | Üldkulu puudub | Võlg kaotab vaikimisi prioriseerimise võistluse; kuhjub nähtamatult |
| Mitteametlik juhuslik võlateadlikkus | Madal üldkulu, mõningane nähtavus | Ebajärjekindel; toetub individuaalsele mälule ja eestkõnelemisele |
| Ametlik kvantifitseeritud võlamahajäämus | Võistleb investeeringu pärast õiglaselt; võimaldab teadlikke kompromisse | Nõuab pidevat hooldust ja kvantifitseerimise distsipliini |
| Kaitstud pühendatud parandusvõimsus | Tagab, et tasumine toimub järjepidevalt, mitte ainult reageerivalt | Vähendab lühiajaliselt funktsioonitööks saadaolevat võimsust |

Keskne pinge on **vahetu tarnesurve versus pikaajaline hooldatavus**. Funktsioonitööl on peaaegu alati selgem ja vahetum äriline eestkõneleja kui võla parandamisel, mis tekitab struktuurse surve, et võlg kaotaks iga üksiku prioriseerimisotsuse ka siis, kui selle kumulatiivne hind on suur. Lahendage pinge, eemaldades võla parandamise täielikult kirjehaaval võistlusest kaitstud ette eraldatud võimsuse kaudu, et kompromiss otsustataks teadlikult ja ette, mitte vaieldaks üle ja tavaliselt kaotataks igas planeerimistsüklis.

## Küsimused meeskonnaga arutamiseks

1. **Kas meil on ühtne nähtav tehnilise võla mahajäämus või elab võlateadlikkus peamiselt üksikute inseneride peades?** Kui aus vastus on viimane, on see suurim lünk, mille see teema soovitab kõigepealt sulgeda.

2. **Kas suudame oma tipus oleva võlakirje puhul sõnastada selle parandamise ja kandmise hinna piisavalt konkreetselt, et seda funktsioonitaotlusega õiglaselt võrrelda?** Kui mitte, harjutage seda kvantifitseerimist koos rühmaharjutusena päris praeguse kirje põhjal.

3. **Kui suur osa meie insenervõimsusest läheb tegelikult võla parandamisele ja kas see osakaal otsustati teadlikult või on see lihtsalt see, mis juhtub üle jääma pärast funktsioonitöö jaotamist?** Vaadake tegelikke hiljutisi sprinte ja arvutage päris number, selle asemel et toetuda muljele.

4. **Kas meie võlamahajäämus on prioriseeritud tõelise ärimõju või selle järgi, milline kirje on kõige püsivamalt tõstatatud või kõige kauem seal istunud?** Ristkontrollige praegust prioriseerimist muutlikkuse andmetega (teema 4.3) ja vaadake, kas need ühtivad.

5. **Milliseid võlakirjeid peaksime selgelt püsivana aktsepteerima, selle asemel et lasta neil lõputult aktiivses mahajäämuses istuda?** Tehke kindlaks vähemalt üks päris kirje, mille parandamise hind tõesti ületab kandmise hinna, ja arutage selle viimist selgelt tahaplaanile seatud staatusesse.

6. **Kuidas on meie võlamahajäämus viimase aasta jooksul muutunud, kasvanud, kahanenud või püsinud, ja kas see trend vastab meie intuitsioonile?** Jälgige seda aja jooksul, selle asemel et vaadata alati ainult ühte hetkvõtet; trend on sageli informatiivsem kui absoluutne suurus ühelgi antud hetkel.

## Sektori vaade

**Idufirma.** Teadlik informeeritud võlg on selles etapis sageli mõistlik strateegia: kiire tarnimine hüpoteesi valideerimiseks koos selge plaaniga konkreetsed otseteed hiljem uuesti üle vaadata, kui toode end tõestab, on õigustatud kompromiss, mitte läbikukkumine. Risk on kaotada ülevaade sellest, millised otseteed olid teadlikud ja tagasipööratavad ning millised on koodibaasi kasvades vaikselt muutunud püsivateks läbimõtlemata kohustusteks.

**Väikeettevõte.** Lihtsast ühisest, kasvõi mitteametlikust nimekirjast, mis nimetab teie teadaolevad otseteed ja nende ligikaudse parandamise hinna, piisab selles mahus tavaliselt. Peamine omaks võtmist väärt distsipliin on selle nimekirja perioodiline ülevaatamine, selle asemel et lasta sel vaikselt kuhjuda ja tuttavuse tõttu nähtamatuks muutuda.

**Suurettevõte.** Kaitstud ette eraldatud parandusvõimsus loeb siin kõige rohkem, sest võla ja funktsioonitöö individuaalne prioriseerimisvõistlus soosib usaldusväärselt funktsioone korraga kümnetes meeskondades ilma struktuurse vastukaaluta. Ühtlustage võla kvantifitseerimise praktika kogu organisatsioonis, et võlakirjeid saaks portfellitaseme investeerimisotsusteks meeskondade vahel õiglaselt võrrelda.

**Valitsus.** Pikaealised süsteemid koguvad võlga aastate või aastakümnete jooksul lisanduvate eraldi mõistlike nõuete muudatustega, sageli ilma mingi ametliku võla jälgimiseta, kuni kriis sunnib küsimuse tõstatama. Kvantifitseeritud nähtav võlamahajäämus on tõeliselt veenev vahend moderniseerimise eelarve põhjendamiseks järelevalveorganitele, sest muudab ebamäärase väite „süsteem on vana" konkreetseks hinnatud investeerimispõhjenduseks.

## Näited

**Ettevõte.** Telekommunikatsioonifirma arveldusplatvormile oli kogunenud üle kümne aasta mitteametlikult tunnistatud, kuid mitte kunagi ametlikult jälgitud tehnilist võlga, kusjuures insenerid viitasid retrospektiividel korrapäraselt „arveldusmootor on segadus" ilma ühegi järeltegevuseta. Uus insenerijuht nõudis igalt meeskonnalt kvantifitseeritud võlamahajäämuse koostamist, hinnates iga kirje parandamise ja kandmise hinda, ning eraldas edaspidi fikseeritud 15% insenervõimsusest võla parandamisele. Aasta jooksul lahendati viis suurima kandmise hinnaga kirjet, mis moodustasid arvuliselt väikese osa kogu mahajäämusest, ja arveldusega seotud juurutuste muudatuste ebaõnnestumise määr (teema 2.10) paranes mõõdetavalt, näidates, et kõigepealt suurima kandmise hinnaga kirjete sihtimisel on ebaproportsionaalne mõju võrreldes mahajäämuse läbimisega meelevaldses järjekorras.

**Valitsus.** Riikliku statistikaameti põhiline andmetöötlussüsteem, mis ehitati algselt üle kahekümne aasta varem, polnud kunagi saanud ametlikku võlahinnangut hoolimata töötajate seas laialt levinud mitteametlikust tunnistamisest, et olulised osad olid habrad ja halvasti mõistetud. Struktureeritud võlahinnang, mis ühendas staatilise analüüsi leiud, kuumade punktide andmed ja intervjuud väheste allesjäänud inseneridega, kes mõistsid vanimaid komponente, andis kvantifitseeritud prioriseeritud mahajäämuse, mis toetas otse mitmeaastast moderniseerimise eelarvetaotlust. Kriitiliselt määratles hinnang selgelt ka mitu stabiilset harva puudutatavat pärandkomponenti, mille muutmata jätmine oli mõistlik, vältides tarbetult laia ja kallist kogu süsteemi ümberkirjutamist, eelistades suunatud investeeringut konkreetsetesse aladesse, mis andmete järgi kandsid suurimat jooksvat kulu.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Tehnilise võla teadliku juhtimise tasuvus on välditud kuhjuv kulu: iga lahendamata otsetee teeb tulevased muudatused veidi raskemaks ja see mõju kiireneb sekkumiseta, andes lõpuks koodibaasi, mis on nii habras, et ka lihtsad muudatused muutuvad aeglaseks ja riskantseks. Ülaltoodud telekommunikatsiooni näide näitab tasuvust konkreetselt: väikese arvu suurima kandmise hinnaga kirjete sihtimine andis mõõdetava tarne ja kvaliteedi paranemise, mis oli ebaproportsionaalne nende kirjete tagasihoidliku osaga kogu mahajäämuses.

Omamise kogukulu on parandusele eraldatud kaitstud võimsus, tavaliselt 10% kuni 20% inseneride ajast, mis on tõeline nähtav kulu, mis lühiajaliselt võistleb funktsioonide kiirusega. See kulu on seda väärt, sest alternatiiv, juhtimata kuhjuv võlg, maksab lõpuks palju rohkem aeglustunud tarne ja kõrgemate defektide määradena kogu koodibaasis, mitte ainult konkreetsetes lahendamata kirjetes.

## Antimustrid ja lõksud

- **Nähtava jälgitava võlamahajäämuse puudumine:** võlg kaotab vaikimisi prioriseerimise võistluse ja kuhjub nähtamatult.
- **Ebamäärased kvantifitseerimata võlaväited:** võistlevad planeerimisel harva hästi konkreetsete kvantifitseeritud funktsioonitaotlustega.
- **Võla prioriseerimine vanuse või eestkõnelemise mahu, mitte mõju järgi:** suunab piiratud parandusvõimsuse valesti.
- **Paranduseks kaitstud võimsuse puudumine:** võla tasumine toimub ainult reageerivalt pärast kriisi, mitte rutiinse teadliku praktikana.
- **Kogu võla pidamine ühtviisi parandamist väärivaks:** raiskab vaeva väikese mõjuga kirjetele, samal ajal kui suure kandmise hinnaga kirjed jäävad lahendamata.
- **Võla laskmine aktiivses mahajäämuses lõputult istuda, otsustamata kunagi, et see on püsiv:** vihjab tulevasele tööle, mida kunagi tegelikult ei tehta, ja ummistab tõelist prioriseerimist.

## Küpsusmudel

- **Tase 1, algatamine:** Tehnilist võlga arutatakse mitteametlikult ilma jälgitava mahajäämuse ja kvantifitseerimiseta; see kaotab järjepidevalt funktsioonitööle.
- **Tase 2, arendamine:** Mõned meeskonnad jälgivad võlga mitteametlikult, kuid järjepidevat kvantifitseerimist, meeskondadeülest nähtavust ega kaitstud parandusvõimsust pole.
- **Tase 3, standardimine:** Kogu organisatsioonis on olemas nähtav kvantifitseeritud võlamahajäämus järjepidevalt eraldatud kaitstud parandusvõimsusega.
- **Tase 4, haldamine:** Võlakirjeid prioriseeritakse mõõdetud mõju järgi (kandmise hind koos muutlikkusega) ja püsivalt aktsepteeritud võlg on selgelt dokumenteeritud, mitte jäetud ebaselgeks.
- **Tase 5, orkestreerimine:** Organisatsioon suudab näidata konkreetseid sihitud võla parandamisele jälitatavaid mõõdetavaid tarne või kvaliteedi paranemisi ning võlahaldus on funktsioonitöö kõrval rutiinne usaldatud sisend inseneeria investeerimisotsustes.

## Arutelu ideed

1. Mis on meie praegune suurima kandmise hinnaga võlakirje ja kas suudaksime seda kvantifitseerida?
2. Kui suur osa meie võimsusest läheb täna tegelikult võla parandamisele?
3. Millise võlakirje peaksime selgelt püsivana aktsepteerima, selle asemel et jätta see mitmeti mõistetavalt mahajäämusse?
4. Kas meie võlamahajäämus on viimase aasta jooksul kasvanud, kahanenud või püsinud?
5. Mida paljastaks kvantifitseeritud võlahinnang, mida meie praegune mitteametlik teadlikkus märkamata jätab?

## Peamised järeldused

- Tehniline võlg on **hallatav kompromiss, mitte häbistav saladus**; kvantifitseerige see, selle asemel et jätta see ebamääraseks igavesti tahaplaanile lükatud mureks.
- Kvantifitseerige iga kirje **parandamise hind versus kandmise hind**, et see võistleks funktsioonitööga õiglaselt.
- **Prioriseerige mõju järgi** (kandmise hind koos muutlikkusega), mitte vanuse ega eestkõnelemise mahu järgi.
- Eraldage **kaitstud pühendatud parandusvõimsus**, otsustatuna ette, sest muidu kaotab võlg usaldusväärselt kirjehaaval võistluse funktsioonitööle.
- **Aktsepteerige osa võlast selgelt püsivana**, kui parandamise hind ületab kandmise hinna, selle asemel et jätta see mitmeti mõistetavalt aktiivsesse mahajäämusse.

## Viited ja lisalugemine

- Cunningham, Ward, "The WyCash Portfolio Management System" (OOPSLA kogemusaruanne, 1992): tehnilise võla metafoori lähtekoht.
- *Managing Technical Debt: Reducing Friction in Software Development*, Philippe Kruchten, Robert Nord ja Ipek Ozkaya (tehnilise võla mõõtmise ja juhtimise põhjalik käsitlus).
- *Refactoring: Improving the Design of Existing Code*, Martin Fowler (parandusvõtted, millele võlamahajäämus lõpuks toetub).
- *Your Code as a Crime Scene*, Adam Tornhill (kuumade punktide analüüs võla prioriseerimise sisendina, teema 4.3).
