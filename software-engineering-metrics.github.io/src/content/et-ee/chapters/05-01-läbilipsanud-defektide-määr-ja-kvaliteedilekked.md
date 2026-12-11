# 5.1 Läbilipsanud defektide määr ja kvaliteedilekked

## Ülevaade ja motivatsioon

**Läbilipsanud defektide määr** mõõdab defekte, mis jõuavad tootmisse ja mõjutavad päris kasutajaid, eristatuna varem testimise, koodiülevaatuse või staatilise analüüsiga tabatud defektidest, mida kõike käsitleb selle raamatu 4. osa. Eristus on väga oluline: koodiülevaatuses tabatud defekti parandamine võtab minuteid ja ükski kasutaja ei näe seda; sama defekt võib tootmisse lipsates maksta tunde intsidendile reageerimist, päris kahju klientidele ja mõõdetava mõlgi usalduses. See mõõdik on tegelikus mõttes kogu 4. osas käsitletu lõplik tulemustabel, sest tõusev läbilipsanud defektide määr hoolimata tugevatest sisemistest kvaliteedimõõdikutest (keerukus, katvus, staatiline analüüs) tähendab tavaliselt, et need sisemised signaalid ei taba tegelikult päris kasutajatele olulisi rikkeviise.

See teema käsitleb läbilipsanud defekte nende hinda vääriva tõsidusega, pannes samas vastu kiusatusele käsitleda toorest arvu lihtsa tulemustabelina. Mitte kõik defektid pole võrdsed: trükiviga harva vaadatavas abitekstis ja andmeid rikkuv viga finantstehingute süsteemis on mõlemad tehniliselt läbilipsanud defektid ja nende ühtviisi käsitlemine annab mõõdiku, mis on kas tegutsemiseks liiga mürarikas või, mis veel hullem, eksitab aktiivselt selles, kus tegelik risk elab. Selle teema põhisoovitus, tõsiduse järgi kaalutud jälgimine koos hoolika tähelepanuga defektide liigitamisele, on suunatud otse sellele probleemile.

Suurte meeskondade jaoks on läbilipsanud defektide määr üks selgemaid sildu selle raamatu sisemiste inseneerimõõdikute ja 5. osa tervikuna käsitletava kliendile suunatud maailma vahel. Ettevõtted kasutavad seda 4. osa testimis- ja ülevaatuspraktikatesse investeerimise põhjendamiseks; valitsusorganisatsioonid, kus läbilipsanud defekt võib tähendada valet hüvitise arvutust või ebaõnnestunud avaliku teenuse suhtlust, käsitlevad seda avaliku usalduse ja õigusliku kokkupuute otsese mõõduna, mitte pelgalt sisemise inseneeria statistikana.

## Põhiprintsiibid

- **Läbilipsanud defektide määr on sisemise kvaliteedipraktika lõplik tulemustabel.** Tõusev määr hoolimata tugevatest 4. osa mõõdikutest tähendab, et need mõõdikud ei taba olulist.
- **Tõsidus on olulisem kui toores arv.** Kaaluge defekte tegeliku kliendi- või ärimõju järgi, mitte käsitledes iga leket ühtviisi.
- **Liigitamise järjepidevus on hädavajalik.** Kaks meeskonda, kes liigitavad tõsidust erinevalt, toodavad numbreid, mida ei saa õiglaselt võrrelda.
- **See mõõdik on avatud definitsiooni mängimisele,** täpselt nagu muudatuste ebaõnnestumise määr (teema 2.10): „defekti" mõiste kitsendamine meelitab numbrit, vähendamata kliendile tekitatud tegelikku kahju.
- **Algpõhjuse liigitamine muudab loenduse diagnostiliseks vahendiks.** Teadmine, *miks* defektid läbi lipsavad, on tegutsemiskõlblikum kui ainult teadmine, kui palju neid lipsas.

## Soovitused

### Kaaluge läbilipsanud defekte tõsiduse järgi järjepideva dokumenteeritud skaala abil

Liigitage iga läbilipsanud defekt fikseeritud tõsiduse skaalal (tavaliselt kriitiline, oluline, väike või nummerdatud samaväärne) tegeliku kliendi- või ärimõju alusel: andmete kadu või rikkumine, turbe kokkupuude ja funktsiooni täielik kättesaamatus on ülal; funktsionaalse mõjuta kosmeetiline probleem on all. Jälgige tõsidusega kaalutud trendi, mitte ainult toorest arvu, et väikeste probleemide hüpe ei varjutaks visuaalselt väiksemat, kuid palju tagajärjekamat kriitiliste kasvu.

### Ühtlustage liigituskriteeriumid meeskondade vahel

Erinevad meeskonnad, kellele jäetakse tõsiduse liigitamine iseseisvalt, triivivad erinevate standardite poole, ühed konservatiivsed, teised leebed, mis muudab meeskondadevahelise võrdluse mõttetuks ja, mis veel hullem, loob stiimuli liigitada heldelt allapoole, et meeskonna enda numbrid paremad paistaksid (teema 1.2 definitsiooni mängimise variant). Avaldage selged näidetel põhinevad liigituskriteeriumid ja auditeerige perioodiliselt meeskondadevahelist valimit liigitustest, et kontrollida järjepidevust.

### Jälgige [algpõhjust](https://en.wikipedia.org/wiki/Root_cause_analysis), mitte ainult arvu ja tõsidust

Iga läbilipsanud defekti kohta kirjutage üles, miks see läbi lipsas: testimise lünk, nõuetes märkamata jäänud piirjuhtum, erinevus staging- ja tootmiskeskkonna vahel, probleemi märkamata jätnud ülevaatus. Koondage neid algpõhjuse andmeid aja jooksul süsteemsete mustrite leidmiseks: kui teie lekete seas domineerib konkreetne kategooria (näiteks keskkonnaerinevustest tulenevad defektid), osutab see otse konkreetsele parandatavale protsessilüngale, mitte ebamäärasele üldisele üleskutsele „testida rohkem".

### Siduge läbilipsanud defektid tagasi nende lähtekohaks olevate sisemiste kvaliteedisignaalidega

Võimaluse korral jälitage läbilipsanud defekt tagasi koodialale, kust see pärit oli, ja kontrollige, kas see ala näitas 4. osa mõõdikutes hoiatusmärke: kas see oli keerukuse kuum punkt (teemad 4.1, 4.3), oli sellel madal mutantide tapmise määr (teema 4.2), märkis staatiline analüüs midagi lähedal (teema 4.4)? See side kinnitab, kas teie sisemised kvaliteedimõõdikud ennustavad tegelikult päris kliendile suunatud defekte või mõõdavad midagi, mis teie konkreetses kontekstis ei korreleeru sellega, mida kliendid tegelikult kogevad.

### Kaitske end selle eest, et defektide liigitamine muutuks süüdistamise harjutuseks

Raamige defektide algpõhjuse analüüs selgelt süsteemi küsimusena, teema 1.1 diagnostilise raamistuse järgi, mitte üksikisiku süüdistamise harjutusena. Meeskonnal, kes kardab läbilipsanud defekti eest süüdistamist, on tugev stiimul alateavitada, liigitada allapoole või tõrjuda põhjalikku algpõhjuse analüüsi, mis kõik rikuvad just neid andmeid, millest see teema sõltub. Süüdistamisvaba järelanalüüsi praktika, mida põhjalikumalt käsitleb teema 6.2, kehtib siin otse.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Toores läbilipsanud defektide arv | Lihtne teatada | Käsitleb trükiviga ja andmeid rikkuvat viga ühtviisi; mürarikas ja eksitav |
| Tõsidusega kaalutud jälgimine | Peegeldab tegelikku kliendimõju täpsemalt | Nõuab järjepidevat distsiplineeritud liigitamist |
| Meeskondade sõltumatud liigitusstandardid | Paindlik, väike koordineerimise üldkulu | Toodab meeskondade vahel võrreldamatuid numbreid; soodustab leebet triivi |
| Ühtlustatud auditeeritud liigitamine | Õiglane, võrreldav, mängimisele vastupidav | Nõuab pidevat juhtimist ja perioodilise auditeerimise vaeva |

Keskne pinge on **kohalik paindlikkus versus meeskondadevaheline võrreldavus**. Lasta igal meeskonnal liigitada defekti tõsidust oma kontekstile sobival viisil on lihtsam rakendada, kuid toodab numbreid, mida ei saa organisatsiooni tasandil õiglaselt võrrelda ega koondada, ja loob vaikse stiimuli, et meeskond liigitaks heldelt oma mõõdikute kaitsmiseks. Lahendage pinge, investeerides ühtlustatud dokumenteeritud liigituskriteeriumidesse ja perioodilistesse meeskondadevahelistesse audititesse, käsitledes seda juhtimistööna (teema 1.4), mis on investeeringut väärt, arvestades, kui otse see mõõdik seostub tegeliku kliendimõjuga.

## Küsimused meeskonnaga arutamiseks

1. **Kas jälgime läbilipsanud defekte tõsiduse järgi või käsitleb toores arv väikest kosmeetilist probleemi samamoodi kui kriitilist andmeprobleemi?** Tõmmake tegelik armatuurlaud ja kontrollige; kui tõsiduse kaalumist pole veel kasutusel, on see selle teema soovitatud kõige väärtuslikum muudatus.

2. **Kas kaks erinevat meeskonda liigitaksid sama defekti tõsiduse samamoodi või on liigitamine organisatsioonis lahku triivinud?** Valige päris mitmetähenduslik varasem defekt ja laske kahe erineva meeskonna esindajatel seda iseseisvalt liigitada; võrrelge tulemusi ausalt.

3. **Mis on meie läbilipsanud defektide kõige levinum algpõhjus ja kas meie praegune protsess tegelikult tegeleb sellega või reageerime lihtsalt edasi üksikutele intsidentidele, kui need juhtuvad?** Koondage oma algpõhjuse andmed viimaste kuude kohta ja otsige domineerivat mustrit.

4. **Kas meie läbilipsanud defektid on jälitunud aladele, mida meie sisemised kvaliteedimõõdikud (keerukus, katvus, staatiline analüüs) olid juba riskantsena märkinud?** See side kinnitab, kas teie 4. osa mõõdikud on teie konkreetses kontekstis tõeliselt ennustusvõimelised või jätavad need märkamata tegelikult olulised rikkeviisid.

5. **Kas meie defektide liigitamise protsess tundub turvaline või kardavad insenerid süüdistamist, kui teatavad või liigitavad defekti, millega nad on seotud?** Süüdistamiseni kalduv kultuur rikub süstemaatiliselt neid andmeid alateavitamise ja leebe liigitamise kaudu; olge oma praeguse kultuuri suhtes siin aus.

6. **Kas meie läbilipsanud defektide määr on kunagi paranenud kahtlaselt kiiresti ilma vastava muutuseta testimis- või ülevaatuspraktikas?** Nagu muudatuste ebaõnnestumise määra (teema 2.10) puhul, on see selgeim märk, et liikusid liigituskriteeriumid, mitte tegelik risk.

## Sektori vaade

**Idufirma.** Ametlik tõsiduse liigitamine on väikese defektide mahu ja väikese meeskonnaga, kes saab igaüht otse arutada, sageli ebavajalik. Varakult omaks võtmist väärt harjumus on lihtsalt defekte järjepidevalt algusest peale jälgida, kasvõi mitteametlikult, et ajaloolised andmed oleksid olemas, kui meeskond kasvab piisavalt suureks, et vajada ametlikumat analüüsi.

**Väikeettevõte.** Lihtne ühine tõsiduse skaala, isegi kolmetasemeline (kriitiline, oluline, väike), mida rakendab järjepidevalt see, kes tegeleb tugi- ja vigade sorteerimisega, püüab suurema osa selle teema väärtusest, vajamata keerukaid tööriistu ega eraldi kvaliteedifunktsiooni.

**Suurettevõte.** Meeskondadevaheline liigituse järjepidevus on siin suurima mõjuga investeering, sest kümnete meeskondade ebaühtlased standardid muudavad organisatsiooniülese kvaliteedivõrdluse mõttetuks. Investeerige dokumenteeritud näidetel põhinevatesse liigituskriteeriumidesse ja perioodilisse auditeerimisse ning siduge läbilipsanud defektid süstemaatiliselt 4. osa sisemiste kvaliteedisignaalidega, et kontrollida, millised neist on teie organisatsiooni jaoks tegelikult ennustusvõimelised.

**Valitsus.** Läbilipsanud defekt avalikkusele suunatud või hüvitisi arvutavas süsteemis kannab õiguslikku ja avaliku usalduse kaalu lisaks inseneeria kulule. Käsitlege kodanikele suunatud teenuseid mõjutavate defektide tõsiduse liigitamist erilise rangusega ja olge valmis selleks, et liigitamise otsused seisavad silmitsi välise kontrolliga, mis on tugev argument dokumenteeritud auditeeritud järjepidevate kriteeriumide poolt juhuslike otsustuste asemel.

## Näited

**Ettevõte.** Tellimuspõhise tarkvarafirma läbilipsanud defektide arv oli kaks kvartalit tõusnud ja esialgne mure keskendus toorele arvule. Tõsidusega kaalutud analüüs paljastas, et tõus oli peaaegu täielikult väikestes kosmeetilistes probleemides, mis langes kokku hiljutise kasutajaliidese ümberkujundamisega, samas kui kriitilised ja olulised defektid olid samal perioodil tegelikult veidi vähenenud. Väikeste probleemide hüppe algpõhjuse analüüs osutas lüngale uute kasutajaliidese komponentide visuaalses regressioonitestimises, suunatud odavale parandusele, mis oleks täielikult märkamata jäänud, kui meeskond oleks reageerinud toorele kaalumata arvule kui eristamata kvaliteedikriisile.

**Valitsus.** Osariigi töötuskindlustuse ameti hüvitiste arvutamise süsteemis oli läbilipsanud defekt, mis lükkas mitme kuu jooksul enne avastamist ekslikult tagasi väikese protsendi muidu õigustatud taotlustest. Algpõhjuse uurimine leidis, et defekt oli pärit koodialast, mis oli kaheksateist kuud varem sisemises kvaliteediülevaatuses märgitud keerukuse kuumaks punktiks (teemad 4.1, 4.3), kuid mida polnud kunagi parandamiseks prioriseeritud, sest ükski defekt polnud veel riski konkreetseks teinud. Ameti muudetud protsess kaalub nüüd selle näidatud ja kinnitatud seose tõttu sisemiste keerukussignaalide ja tegeliku läbilipsanud defektide riski vahel kuumaks punktiks märgitud alasid testimise ja ülevaatuse prioriteedis selgelt kõrgemaks.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Läbilipsanud defektide määra range jälgimise tasuvus koos tõsiduse kaalumise ja algpõhjuse analüüsiga on võime suunata kvaliteediinvesteering sinna, kus see tegelikult vähendab kliendile suunatud kahju, selle asemel et reageerida eristamata arvule, mis segab triviaalsed ja tõsised probleemid valimatult. Ülaltoodud tellimustarkvara näide näitab seda selgelt: toorele arvule reageerimine oleks käivitanud laia fookuseta kvaliteedialgatuse, samas kui tõsidusega kaalutud ja algpõhjusest teadlik vastus tuvastas konkreetse odava suunatud paranduse.

Omamise kogukulu sisaldab liigitamise distsipliini (järjepidevad kriteeriumid, perioodilised auditid) ja algpõhjuse jälgimise vaeva, mis mõlemad on peamiselt protsessiinvesteeringud, mitte tööriistakulud. See investeering tasub end ära otse välditud kliendikahju ja intsidentidele reageerimise kulus, suunates kvaliteedivaeva läbilipsanud defektide riski tegelikele kinnitatud allikatele.

## Antimustrid ja lõksud

- **Toore defektiarvu käsitlemine mõõdikuna:** segab triviaalsed ja tõsised probleemid ja varjab päris signaali.
- **Ebajärjekindel tõsiduse liigitamine meeskondade vahel:** muudab meeskondadevahelise võrdluse mõttetuks ja soodustab leebet liigituse triivi.
- **Algpõhjuse jälgimise puudumine:** muudab loenduse diagnostilise väärtuseta numbriks, jättes süsteemsed mustrid nähtamatuks.
- **Süüdistamiseni kalduv teavitamiskultuur:** rikub andmeid alateavitamise ja leebe liigitamise kaudu, täpselt see stiimuliga kokkupuute risk, mille eest hoiatab teema 1.2.
- **Läbilipsanud defektide mitte kunagi sidumine sisemiste kvaliteedisignaalidega:** jätab kasutamata võimaluse kinnitada või ümber lükata 4. osa ennustavad mõõdikud tegelike tulemuste vastu.
- **Kahtlaselt kiire paranemine ilma protsessimuutuseta selle taga:** selgeim märk, et nihkusid liigituskriteeriumid, mitte tegelik risk.

## Küpsusmudel

- **Tase 1, algatamine:** Läbilipsanud defekte jälgitakse, kui üldse, toore arvuna ilma tõsiduse kaalumise ja algpõhjuse analüüsita.
- **Tase 2, arendamine:** Mingi tõsiduse liigitus on olemas, kuid standardid erinevad meeskonniti ja algpõhjuse jälgimine on ebajärjekindel.
- **Tase 3, standardimine:** Tõsiduse liigitamine on kogu organisatsioonis ühtlustatud ja dokumenteeritud, algpõhjuse liigitamist rakendatakse järjepidevalt.
- **Tase 4, haldamine:** Läbilipsanud defekte jälitatakse süstemaatiliselt tagasi sisemistele kvaliteedisignaalidele, et kinnitada nende ennustusväärtust, ja liigitamist auditeeritakse perioodiliselt järjepidevuse osas.
- **Tase 5, orkestreerimine:** Organisatsioon suudab näidata läbilipsanud defektide määra konkreetseid mõõdetavaid vähenemisi, mis on jälitatavad suunatud algpõhjusest teadlikule kvaliteediinvesteeringule ja kinnitatud sisemiste kvaliteedisignaalide vastu.

## Arutelu ideed

1. Kas meie eelmise kvartali suurima läbilipsanud defekti oleks teine meeskond samamoodi liigitanud?
2. Mis on meie läbilipsanud defektide kõige levinum algpõhjus ja kas me tegelikult tegeleme sellega?
3. Kas läbilipsanud defekt on kunagi jälitunud alale, mida meie sisemised mõõdikud olid juba märkinud?
4. Kas meie meeskond tunneb end turvaliselt, teatades ja ausalt liigitades enda põhjustatud defekti?
5. Mida paljastaks tõsidusega kaalutud vaade meie praegusele defektiarvule, mida toores arv varjab?

## Peamised järeldused

- Läbilipsanud defektide määr on sisemise kvaliteedipraktika **lõplik tulemustabel**; tõusev määr hoolimata tugevatest 4. osa mõõdikutest tähendab, et need mõõdikud ei taba olulist.
- **Kaaluge tõsiduse järgi** järjepideva dokumenteeritud auditeeritud liigitusskaala abil, mitte kunagi ainult toore arvuga.
- Jälgige **algpõhjust**, mitte ainult arvu ja tõsidust, et muuta mõõdik tõeliseks diagnostiliseks vahendiks.
- **Siduge läbilipsanud defektid tagasi sisemiste kvaliteedisignaalidega** (keerukus, katvus, staatiline analüüs), et kinnitada, kas need signaalid tegelikult ennustavad.
- Kaitske end **süüdistamiseni kalduva kultuuri** eest, mis rikub teavitamist ja liigitamist alateavitamise ja leebe triivi kaudu.

## Viited ja lisalugemine

- *Site Reliability Engineering*, toimetanud Betsy Beyer, Chris Jones, Jennifer Petoff ja Niall Richard Murphy (defektide algpõhjuse analüüsile kohaldatav süüdistamisvaba järelanalüüsi praktika).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (tarnepraktikate ja kvaliteeditulemuste seos).
- *Code Complete*, Steve McConnell (defektide liigitamise ja algpõhjuse analüüsi praktikad).
- *The Field Guide to Understanding Human Error*, Sidney Dekker (rikkeuurimise süsteemne süüdistamisvaba raamistus).
