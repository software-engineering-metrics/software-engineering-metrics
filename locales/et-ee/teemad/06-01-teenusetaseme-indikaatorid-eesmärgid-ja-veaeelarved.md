# 6.1 Teenusetaseme indikaatorid, eesmärgid ja veaeelarved

## Ülevaade ja motivatsioon

**[Saidi töökindluse inseneeria](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, Google'is alguse saanud ja raamatus *Site Reliability Engineering* dokumenteeritud distsipliin, andis sõnavara, millele see teema otse toetub: **teenusetaseme indikaator (SLI)** on teenuse tervise otse mõõdetud signaal, päringu latentsus, veamäär, käideldavus. **Teenusetaseme eesmärk (SLO)** on selle indikaatori sihtvahemik, näiteks 99,9% päringutest õnnestub 200 millisekundi jooksul. Ja **veaeelarve** on lubatud puudujääk, 0,1% päringutest, millel lubatakse ebaõnnestuda, käsitletuna mitte kõrvaldatava defektina, vaid kulutatava ressursina, mida saab teadlikult kasutada riski võtmiseks: riskantse muudatuse tarnimiseks, eksperimendi käitamiseks või lihtsalt aktsepteerimiseks, et täiuslik töökindlus pole saavutatav ega teatud punktist alates oma hinda väärt.

See viimane mõte, veaeelarve kui kulutatav ressurss, mitte nulli poole minimeeritav arv, on selle teema ja vaieldamatult kogu selle osa kõige olulisem mõiste. See lahendab pinge, mis vaevab paljusid organisatsioone: inseneeria tahab tarnida funktsioone ja võtta mõistlikke riske; käitamine tahab maksimaalset stabiilsust. Ilma jagatud kvantifitseeritud veaeelarveta saab sellest lõputu poliitiliselt laetud läbirääkimine. Sellega saab sellest lihtne objektiivne reegel: kuluta vabalt, kuni eelarve on alles, võta automaatselt tempo maha ja sea stabiilsustöö prioriteediks, kui see on ammendatud. See muudab filosoofilise erimeelsuse aritmeetiliseks.

Suurte meeskondade jaoks muudavad SLO-d ja veaeelarved töökindluse mõõdetavaks ja läbiräägitavaks, mitte saavutamatuks väljaütlemata absoluudiks, mida iga meeskond vaikselt ei suuda täita, tundes selle üle ähmast süütunnet. Ettevõtted kasutavad SLO-sid selgete lepinguliste ootuste seadmiseks meeskondade vahel ja klientidega; kriitilist avalikku taristut käitavad valitsusorganisatsioonid kasutavad neid, et seada kaitstavaid, avalikult põhjendatavaid töökindluse eesmärke, mitte võimatut täiuslikkuse standardit, mida ükski päris süsteem ei suuda hoida.

## Põhiprintsiibid

- **100% töökindlus on peaaegu iga süsteemi jaoks vale eesmärk.** Tavaliselt on see saavutamatu ja selle tagaajamine teatud punktist alates loovutab aktiivselt kiirust ilma mingi tähendusrikka kasuta kasutajale.
- **SLO peaks peegeldama seda, mida kasutajad tegelikult märkavad ja millest hoolivad,** mitte meelevaldset ümmargust arvu, mis on valitud, sest see kõlab rahustavalt.
- **Veaeelarve muudab töökindluse kulutatavaks ressursiks,** andes nii inseneeriale kui käitamisele jagatud objektiivse reegli selle kohta, millal tarnida kiiresti ja millal tempo maha võtta.
- **SLI-sid tuleb võimaluse korral mõõta kasutaja tegelikust kogemusest,** mitte ainult sisesüsteemi enda teatatud tervisest.
- **Veaeelarve ammendumine käivitab ette kindlaks määratud kokkulepitud reageerimise,** mitte juhusliku vaidluse iga kord, kui see juhtub.

## Soovitused

### Valige SLI-d, mis peegeldavad tõelist kasutajakogemust

Valige indikaatorid, mida mõõdetakse tegelikule kasutajakogemusele võimalikult lähedal: päringute edukuse määr ja latentsus mõõdetuna serval või koormusjaotajas, mitte ainult siseteenuste tervisekontrollid, mis võivad teatada „terve", samal ajal kui kasutajad kogevad päris probleeme. SLI, mis mõõdab midagi, mida kasutaja kunagi tegelikult ei märka (sisemine komponent on tehniliselt üleval, samal ajal kui kogupäring ikka ebaõnnestub), mõõdab vale asja, kui lihtne seda ka instrumenteerida poleks.

### Seadke SLO eesmärk selle põhjal, mida kasutajad tegelikult vajavad, mitte meelevaldse ümmarguse arvu põhjal

Pange vastu refleksile seada eesmärk nagu „99,99% tööaega" lihtsalt sellepärast, et see kõlab muljetavaldavalt rangelt. Uurige hoopis, millist töökindluse taset kasutajad tegelikult märkavad ja millest nad hoolivad, toetudes ajaloolistele intsidendiandmetele, kasutajauuringule ja näidatud kulule, mis kaasneb iga lisanduva töökindluse sammu saavutamisega, sest 99,9%-lt 99,99%-le liikumine maksab sageli palju rohkem inseneerivaeva kui 99%-lt 99,9%-le, väheneva ja lõpuks tühise kasutajale tajutava kasu eest.

### Käsitlege veaeelarvet kulutatava ressursina koos ette kindlaks määratud reageerimisega ammendumisele

Arvutage veaeelarve otse SLO-st (99,9% käideldavuse eesmärk 30 päeva jooksul lubab ligikaudu 43 minutit lubatud seisakut) ja jälgige selle kulutamist pidevalt. Leppige ette ja enne mõnda konkreetset intsidenti kokku, mis juhtub, kui eelarve on ammendatud: levinud tõhus poliitika on, et funktsioonitöö peatub ja meeskonna prioriteet nihkub automaatselt töökindluse tööle, kuni eelarve taastub. See ette määratud reegel kõrvaldab vajaduse kompromissi surve all iga üksiku intsidendi ajal uuesti läbi vaielda.

### Kasutage veaeelarvet teadlike informeeritud riskiotsuste tegemiseks

Terve kulutamata veaeelarve pole midagi koguda; see on luba võtta mõistlikke riske, tarnida kõrgendatud, kuid vastuvõetava riskiga muudatus, käitada kaoseinseneeria eksperimenti (õdeteose `software-engineering-guide` kaoseinseneeria teema käsitleb seda otse) või aktsepteerida riskantsem arhitektuurimuudatus, sest eelarve eksisteerib just teadlikuks kulutamiseks, mitte puutumatuks säilitamiseks. Veaeelarve, mida kunagi ei kulutata, viitab kas liiga ettevaatlikule meeskonnale või tegelikult saavutatud töökindlusega võrreldes liiga lõdvalt seatud SLO-le, mõlemad väärivad uurimist.

### Vaadake SLO-sid perioodiliselt üle ja muutke tõendite, mitte inertsi põhjal

Aastaid tagasi seatud SLO ei pruugi enam peegeldada praeguseid kasutajate ootusi, süsteemiarhitektuuri ega äriprioriteete. Vaadake SLO-sid korrapärases rütmis üle, kontrollides ajalooliselt saavutatud töökindlust, kasutajate tagasisidet ja seda, kas eesmärk on endiselt tähendusrikas kompromissipunkt, mitte kas kergesti täidetav eesmärk, mida saaks pingutada, et võimaldada mujal suuremat kiirust, või ebarealistlik, mille täitmisest meeskond on sisuliselt loobunud.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ametlikku SLO-d pole (vaikimisi „nii töökindel kui võimalik") | Seadistamise üldkulu puudub | Lõputu põhjendamata läbirääkimine kiiruse ja stabiilsuse vahel; jagatud reeglit pole |
| Püüdluslik väga kõrge SLO (99,99%+) | Näitab töökindluse tõsiselt võtmist | Sageli tarbetu kulu; kahanev tulu kaugemale sellest, mida kasutajad tegelikult märkavad |
| Tõenditel põhinev kasutajakogemusele toetuv SLO | Peegeldab tegelikku väärtust; kaitstav ja saavutatav | Nõuab õigeks seadmiseks päris andmeid ja analüüsi |
| Veaeelarve ette määratud ammendumise reageerimisega | Kõrvaldab juhusliku läbirääkimise; objektiivne kiire otsustamine | Nõuab organisatsiooni toetust ja distsipliini ette määratud reegli tegelikuks järgimiseks |

Keskne pinge on **püüdlus versus saavutatavus**. Kõrge püüdluslik SLO tundub näitavat kvaliteedi tõsiselt võtmist, kuid töökindluse tagaajamine kaugemale sellest, mida kasutajad tegelikult märkavad, loovutab päris kiirust ilma tõelise kasuta ja ebarealistlik eesmärk, mida meeskond kunagi tegelikult ei saavuta, õpetab kõiki lõpetama SLO tõsiselt võtmist. Lahendage pinge, rajades SLO tegelikele tõenditele (mida kasutajad märkavad, mida süsteem on ajalooliselt saavutanud, mida iga lisasamm maksab), mitte püüdlusele ega soovile paista tulemustabelil range.

## Küsimused meeskonnaga arutamiseks

1. **Kas meie praegune SLO põhineb tõenditel selle kohta, mida kasutajad tegelikult märkavad, või seati see püüdlusena, sest suur number tundus kohaselt tõsine?** Jälitage oma praeguse eesmärgi päritolu, kui suudate, ja hinnake ausalt, kas see peegeldab päris kasutajauuringut või ainult inseneeria intuitsiooni.

2. **Kas meil on veaeelarve ammendumisele ette määratud kokkulepitud reageerimine või vaieldakse kompromiss iga kord uuesti läbi?** Kui aus vastus on viimane, tasub see lünk sulgeda enne, kui järgmine intsident sunnib vaidluse surve all.

3. **Kas meie veaeelarvet kulutatakse kunagi teadlikult, arvestatud riskiga muudatusele või eksperimendile, või kulub see alati ainult juhuslikult intsidentide kaudu?** Kunagi teadlikult mittekulutatud eelarve võib viidata liiga ettevaatlikule meeskonnale, kes jätab kasutamata õigustatud võimalused, mida eelarve on mõeldud võimaldama.

4. **Kas meie SLI-sid mõõdetakse tõelisest kasutajakogemusest või sisesüsteemi tervisest, mis ei pruugi peegeldada, millega kasutajad tegelikult kokku puutuvad?** Kontrollige oma praegust instrumenteerimist selle konkreetse eristuse suhtes; see on levinud lünk ka muidu küpsetes töökindluse programmides.

5. **Millal me viimati oma SLO-d praeguste tõendite suhtes üle vaatasime ja kas midagi (kasutajate ootused, süsteemiarhitektuur, äriprioriteedid) on muutunud, mis õigustaks selle muutmist?** Kui te ei mäleta hiljutist ülevaatust, tasub seda puudumist ennast arutada.

6. **Mida maksaks meile inseneerivaevas oma praeguse SLO tõstmine ühe lisanduva töökindluse „üheksaga" ja kas seda kulu õigustaks mõni tõeline kasu kasutajale?** See konkreetne tasuvuse raamistus aitab maandada püüdluse ja saavutatavuse pinge päris numbritesse, mitte abstraktsesse eelistusse.

## Sektori vaade

**Idufirma.** Ametlikud SLO-d on väga alguses sageli ebavajalikud, kui meeskond saab töökindluse probleemidele reageerida otse ja mitteametlikult. Võtke omaks vähemalt ligikaudne mitteametlik SLO, kui teil on päris maksvad kliendid, kes sõltuvad tööajast, sest selge eesmärgi distsipliin, kasvõi lõdvalt jälgituna, aitab seada töökindluse töö prioriteediks funktsioonisurve vastu varem, kui enamik noori ettevõtteid oskab.

**Väikeettevõte.** Enamik tänapäevaseid majutus- ja jälgitavusplatvorme teatab põhilisi tööaja ja latentsuse andmeid minimaalse seadistusega; kasutage seda lihtsa saavutatava SLO seadmiseks, mitte püüdlusliku seadmiseks, mida te piiratud käitamisvõimekusega ei suuda realistlikult jälgida ega selle põhjal tegutseda.

**Suurettevõte.** Selles mahus on SLO-d sageli lepinguliste teenusetaseme lepingute aluseks tõeliste rahaliste tagajärgedega, mis teeb tõenditel põhineva eesmärgi seadmise ja distsiplineeritud veaeelarve halduse eriti oluliseks. Investeerige tõelisele kasutajakogemusele toetuvatesse SLI-desse, mitte mugavatesse sisemistesse tervisekontrollidesse, ning kehtestage ammendumise reageerimise poliitika ametlikult koos juhtkonna toetusega enne, kui seda surve all vaja läheb.

**Valitsus.** Avaliku sektori kriitilise taristu töökindluse eesmärkidel on mõnikord õiguslik või regulatiivne kaal ning auditi või avaliku intsidendi käigus avastatud ebarealistlik saavutamata eesmärk kahjustab institutsiooni usaldusväärsust märkimisväärselt. Seadke eesmärgid tõelise dokumenteeritud kasutaja- ja missioonivajaduse põhjal ning olge avalikult läbipaistvad teadliku kompromissi suhtes, mida veaeelarve esindab, selle asemel et vihjata saavutamatule täiuslikkuse standardile.

## Näited

**Ettevõte.** Pilvesalvestuse ettevõte oli aastaid sihtinud „maksimaalset tööaega" ilma ametliku SLO-ta, mis viis kroonilise lahendamata pingeni tootemeeskonna (kes tahtis funktsioone kiiresti tarnida) ja taristumeeskonna (kes tahtis maksimaalset ettevaatust) vahel, mida vaieldi igal väljalaske planeerimise koosolekul uuesti. Ametliku 99,95% käideldavuse SLO kehtestamine selge veaeelarve ja ette määratud poliitikaga (funktsioonitöö peatub automaatselt, kui eelarve on ammendatud) lahendas korduva läbirääkimise täielikult: mõlemad meeskonnad nägid sama numbrit ja nõustusid sama reegliga ning ettevõte teatas mõõdetavast tarnitud funktsioonide kasvust terve eelarvega perioodidel ja mõõdetavast teadlikust aeglustumisest kahel järgmise aasta perioodil, mil eelarve oli tõeliselt ammendatud, täpselt nagu poliitika ette nägi.

**Valitsus.** Riikliku ilmateenistuse avalik hoiatussüsteem oli aastaid toiminud mitteametliku ootusega „alati saadaval", ilma dokumenteeritud eesmärgita ja märkimisväärse lahendamata tegevuspingega valvemeeskonnal, kes püüdis täita väljaütlemata, sisuliselt võimatut standardit. Äsja kehtestatud ametlik SLO, 99,9% käideldavus koos selgelt edastatud avaliku veaeelarve selgitusega, andis käitamismeeskonnale selge kaitstava loa ajastada plaanilisi hooldusaknaid eelarve piires, mida varasem väljaütlemata „alati saadaval" ootus oli teinud poliitiliselt raskeks isegi siis, kui see oli süsteemi pikaajalise tervise jaoks tõeliselt vajalik. Veaeelarve mõiste otse selgitav, mitte varjav avalik teavitus võeti vastu soosivalt kui ausa küpse tegevuspraktika märk, mitte teenuse kvaliteedile pühendumise nõrgenemine.

## Ärianalüüs: motivatsioonid, ROI ja TCO

SLO-de ja veaeelarvete ametliku kasutuselevõtu tasuvus on muidu lõputu poliitiliselt kuluka kiiruse ja stabiilsuse läbirääkimise lahendamine ühe jagatud objektiivse reegliga. Ülaltoodud pilvesalvestuse näide näitab seda konkreetselt: aastaid korduvat lahendamata pinget kahe meeskonna vahel lahendas üks ametlik eesmärk ja ette määratud poliitika, vabastades olulise organisatsiooni energia, mis oli varem läinud sama kompromissi korduvale uuesti vaidlemisele.

Omamise kogukulu sisaldab analüüsivaeva tõenditel põhineva eesmärgi õigeks seadmisel ja distsipliini järgida ette määratud ammendumise reageerimist ka eriti soovitud funktsiooni tarnimise surve all. See distsipliinikulu on päris, kuid palju väiksem kui lahendamata kroonilise läbirääkimise jooksev kulu, mis neelab organisatsiooni energiat määramata igas planeerimistsüklis.

## Antimustrid ja lõksud

- **Püüdlusliku SLO seadmine ilma tõenditeta:** annab ebarealistliku eesmärgi, mida meeskond lõpetab tõsiselt võtmast, või tarbetult kalli eesmärgi, mis ajab taga kasu, mida kasutajad ei märka.
- **Veaeelarve ammendumisele ette määratud reageerimise puudumine:** sunnib sama raske kompromissivaidluse surve all iga kord, kui see juhtub.
- **SLI-de mõõtmine sisesüsteemi tervisest, mitte tõelisest kasutajakogemusest:** võib teatada „terve", samal ajal kui kasutajad kogevad päris probleeme.
- **Terve veaeelarve kunagi mitte teadlikult kulutamine:** võib viidata liigsele ettevaatusele ja kasutamata õigustatud võimalusele.
- **Eesmärgi ühekordne seadmine ja mitte kunagi üle vaatamine:** SLO võib aeguda, kui kasutajate ootused, arhitektuur ja prioriteedid muutuvad.
- **Veaeelarve poliitika käsitlemine surve all valikulisena:** ette määratud reegel, millest ebamugavuse korral alati üle sõidetakse, ei anna mingit tegelikku otsustusväärtust.

## Küpsusmudel

- **Tase 1, algatamine:** Töökindluse eesmärgid on vaikimisi või püüdluslikud, ametlikku SLO-d, SLI-d ega veaeelarvet pole määratletud.
- **Tase 2, arendamine:** Mõnel teenusel on mitteametlik SLO, kuid SLI-d ei pruugi peegeldada tõelist kasutajakogemust ja ette määratud ammendumise poliitikat pole.
- **Tase 3, standardimine:** Kriitilistes teenustes on järjepidevalt kehtestatud tõenditel põhinevad SLO-d tõelise kasutajakogemuse SLI-de ja ette määratud veaeelarve ammendumise poliitikaga.
- **Tase 4, haldamine:** Veaeelarveid kulutatakse aktiivselt ja teadlikult arvestatud riskide võtmiseks ning SLO-sid vaadatakse üle ja muudetakse korrapärases tõenditel põhinevas rütmis.
- **Tase 5, orkestreerimine:** SLO-d ja veaeelarved on kogu organisatsioonis lõimitud jagatud objektiivse mehhanismina kiiruse ja stabiilsuse tasakaalustamiseks ning organisatsioon suudab näidata konkreetseid raamistiku võimaldatud otsuseid, mida põhjendamata läbirääkimine poleks sama tõhusalt lahendanud.

## Arutelu ideed

1. Kas meie praegune SLO põhineb tõenditel või püüdlusel?
2. Kas meil on veaeelarve ammendumisele ette määratud reageerimine, mida surve all ka tegelikult järgiksime?
3. Millal me viimati terve veaeelarve teadlikult arvestatud riskile kulutasime?
4. Kas meie SLI-d mõõdavad tõelist kasutajakogemust või mugavaid sisemisi tervisekontrolle?
5. Mida maksaks meile SLO tõstmine ühe lisanduva „üheksaga" ja kas see kulu oleks õigustatud?

## Peamised järeldused

- **Teenusetaseme indikaator (SLI)** mõõdab tõelist kasutajakogemust; **teenusetaseme eesmärk (SLO)** on selle tõenditel põhinev sihtmärk; **veaeelarve** on teadlikult kulutatav lubatud puudujääk.
- **100% töökindlus on tavaliselt vale eesmärk**; rajage SLO sellele, mida kasutajad tegelikult märkavad ja mida iga lisasamm tõeliselt maksab.
- Käsitlege veaeelarvet **kulutatava ressursina koos ette määratud ammendumise reageerimisega**, mis kõrvaldab vajaduse kiiruse ja stabiilsuse küsimust iga kord surve all uuesti vaielda.
- Mõõtke SLI-sid **tõelisest kasutajakogemusest**, mitte ainult mugavatest sisemistest tervisekontrollidest.
- **Vaadake SLO-sid perioodiliselt üle ja muutke** tõendite põhjal, sest aegunud eesmärk kaotab süsteemi ja selle kasutajate muutudes kasulikkuse.

## Viited ja lisalugemine

- *Site Reliability Engineering: How Google Runs Production Systems*, toimetanud Betsy Beyer, Chris Jones, Jennifer Petoff ja Niall Richard Murphy (SLI-sid, SLO-sid ja veaeelarveid määratlev alustekst).
- *The Site Reliability Workbook*, toimetanud Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara ja Stephen Thorne (SLO-de ja veaeelarvete rakendamise praktilised juhised).
- *Implementing Service Level Objectives*, Alex Hidalgo (põhjalik praktikule suunatud juhend SLO-de kujundamiseks ja kasutuselevõtuks).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (töökindluse praktika ja tarnetulemuslikkuse seos).
