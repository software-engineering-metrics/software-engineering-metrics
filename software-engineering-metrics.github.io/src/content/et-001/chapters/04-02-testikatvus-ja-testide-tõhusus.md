# 4.2 Testikatvus ja testide tõhusus

## Ülevaade ja motivatsioon

**[Testikatvus](https://en.wikipedia.org/wiki/Code_coverage)** mõõdab testikomplekti käivitatud koodi protsenti: ridade katvus, harude katvus või rangem teede katvus. See on selle raamatu enim jälgitavaid mõõdikuid, odav arvutada, lihtne visualiseerida ühe protsendina ja seetõttu ka kõige sagedamini mängitavaid, täpselt nii, nagu teema 1.2 ennustab iga sihiks muutuva mõõdiku kohta. Testikomplekt võib saavutada suure katvuse, kontrollides peaaegu mitte midagi tähenduslikku, sest katvus mõõdab, kas kood testi käigus käivitati, mitte seda, kas test tegelikult kontrollis, et kood käitus õigesti.

See lõhe katvuse ja tõelise testide tõhususe vahel pole väike joonealune märkus; see on selle teema keskne mure. Test, mis kutsub funktsiooni ega väida selle tulemuse kohta midagi, tõstab katvust täpselt samamoodi nagu test, mis kontrollib põhjalikult funktsiooni käitumist äärejuhtude üle. Lahendus, mida see teema soovitab, **mutatsioonitestimine**, mis toob teadlikult koodi sisse väikesi kunstlikke vigu ja kontrollib, kas testikomplekt need tegelikult tabab, on otsene vastus sellele lüngale ning see teema käsitleb seda katvuse vajaliku täiendusena, mitte valikulise lisana.

Suurte meeskondade jaoks võetakse katvuse sihid sageli kogu organisatsioonis kvaliteediväravana, just selline stiimuliga nähtav mõõdik, mille kohta teema 1.2 hoiatab, et see on mängimisele kõige altim. Ettevõtted ja valitsusorganisatsioonid, mis kehtestavad üldise katvusprotsendi nõude ilma paaritatud tõhususe kontrollita, stimuleerivad sisuliselt just seda läve mängimise mustrit, mida see raamat kirjeldab: triviaalsed testid, mis kirjutatakse ainult numbri saavutamiseks, ilma vastava defektide ennetamise paranemiseta.

## Põhiprintsiibid

- **Katvus mõõdab käivitamist, mitte kontrollimist.** See, et test jooksutab rida, ei ütle midagi selle kohta, kas test kontrollis selle juures midagi tähenduslikku.
- **Katvuse siht ilma tõhususe kontrollita on õpikulik Goodharti seaduse olukord** (teema 1.2): number paraneb, samal ajal kui tegelik kvaliteet mitte.
- **Mutatsioonitestimine on katvuse vajalik täiendus,** mitte asendus; kasutage mõlemat koos.
- **Katvus on kasulikum põrandana kui maksimeeritava sihina.** Madal number paljastab tõeliselt testimata koodi; 100% tagaajamine annab sageli kahanevat või negatiivset tasuvust.
- **Kriitiliste teede katvus on olulisem kui ühtlane üldine katvus.** Mitte kogu kood ei kanna rikke korral võrdset riski.

## Soovitused

### Kasutage katvust testimata koodi leidmiseks, mitte maksimeeritava sihina

Käsitlege katvusaruannet peamiselt kaardina sellest, millel pole üldse testi, mis on tõeliselt kasulik teave, mitte 100% poole lükatava skoorina. Nulli katvusega kood on tõeline sulgemist väärt lünk; katvuse tõstmise piirväärtus 85%-lt 95%-le on tavaliselt palju väiksem ja sageli mitte vaeva väärt, eriti kui see vaev toodab ainult kõrgema numbri saavutamiseks väheväärtuslikke teste.

### Paaritage iga katvuse siht mutatsioonitestimisega

**Mutatsioonitestimise** tööriistad toovad automaatselt teie koodi väikesi vigu, pööravad võrdlusoperaatorit, muudavad piirtingimust, ja käivitavad seejärel testikomplekti iga muteeritud versiooni vastu. Testikomplekt, mis „tapab" (ebaõnnestub vastu) enamiku mutantidest, kontrollib tõeliselt käitumist; suure ridade katvuse, kuid väikese mutantide tapmise määraga testikomplekt käivitab koodi ilma seda tähenduslikult kontrollimata. See paaritus on ainus tõhusaim kaitsemeede katvuse sihi mängimise vastu ja see raamat soovitab seda standardpraktikana, mitte edasijõudnute või valikulise võttena.

### Seadke katvus ja mutatsioonitestimine esikohale kõigepealt kriitilistel teedel

Mitte kogu kood ei kanna võrdset riski. Maksete töötlemise tee, autentimiskontroll või andmemigratsiooni skript väärib palju rangemat testimist kui harva kasutatav halduse aruanne. Selle asemel et taotleda ühtlast katvust kogu koodibaasis, tehke kindlaks suurima riski ja suurima tagajärjega kooditeed ning koondage nii katvuse kui mutatsioonitestimise vaev kõigepealt sinna, aktsepteerides tõeliselt madala riskiga koodi madalamat katvust teadliku läbimõeldud kompromissina, mitte tähelepanematusena.

### Jälgige konkreetseid katvuse mängimise mustreid

Kõige tavalisemad viisid, kuidas katvust mängitakse, kui sellest saab siht, on: testid, mis kutsuvad funktsiooni, kuid ei väida selle tulemuse kohta midagi tähenduslikku (teema 1.2 läve mängimine rakendatuna sellele mõõdikule), ebaõnnestuvate testide keelamine või kustutamine aluseks oleva probleemi parandamise asemel ning raskesti testitava koodi täielik välistamine katvuse arvutusest, selle asemel et tegeleda, miks seda on raske testida. Auditeerige perioodiliselt otse testide valimit, lugedes nende tegelikke väiteid, selle asemel et usaldada ainult katvusprotsenti.

### Seadke oma CI-torujuhtmesse katvuse põrand, mitte katvuse lagi

Seadistage ehitustorujuhe ebaõnnestuma, kui uue koodi katvus langeb alla kokkulepitud põranda, vältides tagasiminekut, selle asemel et nõuda igalt muudatuselt üldnumbri kõrgemale tõstmist. See eristus on oluline: põrand kaitseb tagasilibisemise eest, tekitamata sama halastamatut ülespoole suunatud survet, mis toodab väheväärtuslikke teste, mis kirjutatakse ainult numbri tühiseks nihutamiseks.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ainult katvusprotsent | Odav, lihtne, laialt tööriistades toetatud | Kergesti mängitav; mõõdab käivitamist, mitte kontrollimist |
| Katvus koos mutatsioonitestimisega | Kontrollib, et testid tegelikult kontrollivad käitumist, peab mängimisele vastu | Arvutuslikult kallim; nõuab tööriistainvesteeringut |
| Ühtlane katvuse siht kogu koodibaasis | Lihtne sõnastada ja jõustada | Raiskab vaeva madala riskiga koodile; alainvesteerib mujal riski suhtes |
| Riskipõhine, kriitilised teed ees katvus | Koondab vaeva sinna, kus see loeb enim | Nõuab otsustust tõeliselt kriitiliste teede õigeks tuvastamiseks |

Keskne pinge on **lihtsus versus ausus**. Ühte katvusprotsenti on lihtne teatada ja lihtne sihiks seada, kuid just see lihtsus teeb selle nii kergesti mängitavaks, kui sellest saab stiimuliga number. Lahendage pinge, aktsepteerides mutatsioonitestimise ja riskipõhise prioriseerimise lisakeerukust ausa signaali hinnana ning teatades meeskonnale selgelt, miks madalam üldine katvusnumber, mis on õigesti koondatud kriitilistele teedele ja mida toetab tugev mutantide tapmise määr, on väärtuslikum kui kõrgem, ühtlasemalt jaotatud, kuid vähem tõhusalt kontrollitud.

## Küsimused meeskonnaga arutamiseks

1. **Mis on meie mutantide tapmise määr suurima riskiga kooditeedel ja kuidas see võrreldub sama koodi katvusprotsendiga?** Suur lõhe kõrge katvusnumbri ja väikese mutantide tapmise määra vahel on selgeim võimalik märk, et katvus üksi ei ütle teile seda, mida arvate.

2. **Kas oleme kunagi kirjutanud testi peamiselt katvusnumbri tõstmiseks, mõtlemata palju sellele, mida see peaks kontrollima?** Olge siin ausad; see juhtub sagedamini, kui meeskonnad tunnistada tahavad, eriti tähtajasurve all, kui katvusvärav blokeerib liitmist.

3. **Kas meie katvuse vaev on koondunud suurima riskiga kooditeedele või hajutatud ühtlaselt hoolimata tagajärjest, kui see kood ebaõnnestub?** Kaardistage praegune katvuse jaotus koodibaasi ausa riskihinnangu vastu ja otsige ebakõla.

4. **Kas oleme kunagi keelanud või kustutanud ebaõnnestuva testi, selle asemel et parandada selle paljastatud aluseks olevat probleemi?** See on üks kõige kahjulikumaid katvuse mängimise vorme, sest eemaldab aktiivselt tõelise kaitse, samal ajal kui teatatud katvusnumber võib vaevu liikuda.

5. **Kas meie CI-torujuhe jõustab uue koodi katvuse põranda või surub üha kõrgema lae poole hoolimata kahanevast tasuvusest?** Arutage, kas praegune värava kujundus loob õige stiimuli, kaitstes tagasimineku eest, või vale, halastamatu ülespoole surve, mis premeerib väheväärtuslikku testide polsterdamist.

6. **Milline kood meie koodibaasis on katvuse arvutusest välistatud ja kas see välistamine on põhjendatud või peidab see tõelist testimise lünka?** Vaadake üle oma tegelik välistamisseadistus; on tavaline, et see nimekiri kasvab aja jooksul vaikselt, ilma et keegi vaataks uuesti, kas iga välistamine on endiselt põhjendatud.

## Sektori vaade

**Idufirma.** Ametlikud katvuse sihid on nii vara sageli ebavajalikud; suunake testide kirjutamise vaev otse oma riskantseimatele, ärikriitilisimatele kooditeedele (tavaliselt makse või põhitöövoo loogika), selle asemel et taotleda üldist protsenti koodibaasis, mis muutub endiselt kiiresti ja võidakse nagunii peagi oluliselt ümber kirjutada.

**Väikeettevõte.** Enamik CI-platvorme teatab katvust automaatselt minimaalse seadistuskuluga; kasutage seda peamiselt täiesti testimata kriitilise koodi märkamiseks, mitte konkreetse sihtprotsendi tagaajamiseks, ja kaaluge mutatsioonitestimist alles siis, kui teil on inseneeria võimsust selle paljastatu järgi tegutseda.

**Suurettevõte.** Üldised organisatsiooniülesed katvuse sihid on selles mahus levinud ja tagajärjekas viga, sest need stimuleerivad korraga kümnetes meeskondades just selle teema kirjeldatud mängimist. Kehtestage riskipõhised katvusootused, mis erinevad teenuse kriitilisuse järgi, ja investeerige mutatsioonitestimise taristusse spetsiaalselt oma suurima riskiga süsteemide jaoks.

**Valitsus.** Katvusnõuded ilmuvad vahel hanke- või vastavusdokumentides nürilt lihtsalt määratletava kvaliteedi tagamise asendajana. Võimaluse korral paaritage iga lepinguliselt nõutud katvusprotsent mutatsioonitestimise või defektipõhise tõhususe nõudega, et lepinguline stiimul ei premeeriks tahtmatult just seda väheväärtuslikku testide polsterdamist, mille eest see teema hoiatab.

## Näited

**Ettevõte.** E-kaubanduse platvormi juhtkond oli kehtestanud kogu ettevõtte uuele koodile 95% katvusnõude, mida jõustati range CI-väravana. Kaks aastat hiljem tehtud audit, mida ajendas defektide laine väidetavalt hästi testitud koodis, leidis suures osas koodibaasist mutantide tapmise määra alla 40%: meeskonnad olid kirjutanud teste, mis käivitasid kooditeid ilma nende käitumist tähenduslikult väitmata, ainult selleks, et tähtajasurve all väravat rahuldada. Ettevõte asendas üldise katvusnõude riskiastmelise poliitikaga: range katvus koos kohustusliku mutatsioonitestimisega üle 80% tapmise määra läve makse- ja autentimiskoodile ning palju leebem katvuse põrand madala riskiga sisetööriistadele, mis nii vähendas raisatud testimisvaeva kui parandas mõõdetavalt defektide määra tõeliselt kriitilistes teedes.

**Valitsus.** Rahvatervise ameti toetuste sobivuse süsteemi arendustarnija lepingu järgi oli lepinguliselt nõutud hoida 90% testikatvust. Intsidendijärgne ülevaatus, mis järgnes olulisele sobivuse arvutuse defektile, mis oli tarnitud hoolimata katvusnõude täitmisest, leidis, et vastutav konkreetne funktsioon oli saavutanud katvuse täielikult testidega, mis kutsusid funktsiooni kehtivate sisenditega, kuid ei testinud kunagi piirtingimusi ega kehtetuid sisendeid, just seal, kus defekt tekkis. Ameti muudetud tarnijaleping nõuab nüüd iga sobivuse arvutamise koodi puhul katvuse kõrval dokumenteeritud mutatsioonitestimise skoori, sulgedes konkreetse lünga, mis oli lubanud nõuetele vastaval, kuid ebatõhusal testimisel lepingut rahuldada.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Katvuse mutatsioonitestimisega paaritamise tasuvus on näiva ja tegeliku testikvaliteedi vahelise lünga tabamine enne, kui see maksab tootmisdefekti. Ülaltoodud e-kaubanduse näide näitab mustrit selgelt: ainuüksi katvusnõue oli tekitanud vale turvatunde, mille defektide laine paljastas lõpuks palju suurema kuluga kui mutatsioonitestimise investeering, mis oleks lünga varem tabanud.

Omamise kogukulu sisaldab mutatsioonitestimise arvutuskulu, mida on kallim käitada kui lihtsat katvuse instrumenteerimist ja mis on seetõttu tavaliselt reserveeritud kriitiliste teede koodile, mitte kogu koodibaasile, pluss inseneride aega tulemuste tõlgendamiseks ja nende järgi tegutsemiseks. See kulu on põhjendatud just suurima riskiga koodi puhul, kus testide tõhususe tabamata lünga hind on suurim.

## Antimustrid ja lõksud

- **Katvusprotsendi käsitlemine otsese kvaliteediotsusena:** see mõõdab käivitamist, mitte kontrollimist.
- **Testide kirjutamine peamiselt katvusvärava rahuldamiseks:** toodab täpselt väheväärtusliku läve mängimise mustri, mille eest teema 1.2 hoiatab.
- **Ebaõnnestuvate testide keelamine või kustutamine aluseks oleva probleemi parandamise asemel:** eemaldab tõelise kaitse, mõjutades vaevu teatatud numbrit.
- **Ühtlase katvuse sihi rakendamine koodi riskist hoolimata:** raiskab vaeva madala riskiga koodile ja alainvesteerib tõeliselt kriitilistesse teedesse.
- **Välistamisnimekirja vaikne kasvatamine aja jooksul:** peidab tõelisi testimise lünki tehniliselt täpse, kuid eksitava katvusnumbri taha.
- **Katvuse lae, mitte põranda taotlemine:** loob halastamatu ülespoole surve, mis premeerib testide polsterdamist tõelise kontrollimise asemel.

## Küpsusmudel

- **Tase 1, algatamine:** Katvust ei mõõdeta või mõõdetakse ebajärjekindlalt ilma põranda, sihi või tõhususe kontrollita.
- **Tase 2, arendamine:** Katvuse siht on olemas ja seda jälgitakse, kuid mutatsioonitestimine ega riskipõhine prioriseerimine ei informeeri vaeva jaotamist.
- **Tase 3, standardimine:** Katvuse põrandaid jõustatakse CI-s järjepidevalt, kusjuures riskipõhine prioriseerimine suunab, kuhu katvuse vaev koondub.
- **Tase 4, haldamine:** Mutatsioonitestimine jookseb kriitiliste teede koodil jälgitava tapmise määra lävega, mis tuleb täita katvuse kõrval, ja välistamisnimekirju auditeeritakse perioodiliselt.
- **Tase 5, orkestreerimine:** Organisatsioon suudab näidata konkreetseid mutatsioonitestimisest informeeritud prioriseerimisele jälitatavaid defektide vähenemisi ning katvuse ja tõhususe andmed koos informeerivad otse testimise investeerimisotsuseid.

## Arutelu ideed

1. Mis on meie mutantide tapmise määr meie ainsal kõige kriitilisemal kooditeel ja kas me seda üldse teame?
2. Kas oleme kunagi kirjutanud väheväärtusliku testi ainult katvusvärava rahuldamiseks?
3. Kas meie praegune katvuse vaev on koondunud sinna, kus risk on suurim, või hajutatud ühtlaselt?
4. Milline kood on praegu katvuse arvutusest välistatud ja kas see välistamine on endiselt põhjendatud?
5. Kas mutatsioonitestimise investeering meie suurima riskiga süsteemis oleks oma arvutuskulu väärt?

## Peamised järeldused

- Testikatvus mõõdab **käivitamist, mitte kontrollimist**; kaetud rida ei ütle midagi selle kohta, kas seda tähenduslikult kontrolliti.
- Paaritage katvus **mutatsioonitestimisega**, et kontrollida, kas testid tegelikult tabavad päris vigu, mitte ainult ei jooksuta koodi.
- Koondage testimise vaev **kriitilistele suure riskiga teedele**, selle asemel et taotleda ühtlast katvust kogu koodibaasis.
- Kasutage katvust **põrandana tagasimineku eest kaitsmiseks**, mitte halastamatult maksimeeritava laena.
- Jälgige konkreetseid katvuse mängimise mustreid: **väheväärtuslikud testid, keelatud ebaõnnestuvad testid ja vaikselt kasvavad välistamisnimekirjad**.

## Viited ja lisalugemine

- *Working Effectively with Legacy Code*, Michael Feathers (testikatvuse strateegia olemasolevatele raskesti testitavatele koodibaasidele).
- Jia, Yue ja Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): põhjalik ülevaade mutatsioonitestimise võtetest ja nende tõhususest.
- *xUnit Test Patterns*, Gerard Meszaros (tõeliselt tõhusate, mitte lihtsalt katvust rahuldavate testide kirjutamise testikujunduse mustrid).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (testimispraktikate ja tarnetulemuslikkuse seos).
