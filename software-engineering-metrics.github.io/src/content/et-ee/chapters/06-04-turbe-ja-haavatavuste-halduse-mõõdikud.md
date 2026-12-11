# 6.4 Turbe- ja haavatavuste halduse mõõdikud

## Ülevaade ja motivatsioon

See teema lõpetab 6. osa, laiendades sama töökindluse distsipliini, mille see osa on ehitanud (eesmärkide seadmine, kaitsemõõdikutega sidumine, aus intsidentidest teatamine), erinevale, kuid tihedalt seotud riskile: mitte kas süsteem läheb iseenesest rikki, vaid kas keegi paneb selle teadlikult rikki minema või kasutab seda ära. **Haavatavuste halduse** mõõdikud mõõdavad, kui hästi organisatsioon leiab ja parandab turbenõrkused enne nende ärakasutamist: kui palju haavatavusi on, kui tõsised need on ja, mis kriitiline, kui kiiresti need pärast avastamist parandatakse, sest teadaolev, kuid paikamata haavatavus on püsiv mõõdetav risk, mida organisatsioon on otsustanud kanda, kas teadlikult või hooletusest.

Selle teema keskne mure on otseselt paralleelne teema 4.4 käsitlusega staatilise analüüsi leidude kohta: toores haavatavuste arv on halb mõõdik, segades triviaalsed ja kriitilised probleemid, ning see on avatud täpselt samadele mängimise riskidele (definitsiooni kitsendamine, summutamine ja läve mängimine), mida teema 1.2 üldiselt kirjeldab. Konkreetne lisandus, mida turbemõõdikud nõuavad, on parandamise aeg jälgituna tõsiduse järgi, sest kuudeks paikamata jäänud kriitiline haavatavus esindab põhimõtteliselt teistsugust riski kui sama haavatavus, mis tabatakse ja parandatakse ööpäeva jooksul, teave, mida lihtne loendus üksi edasi anda ei saa.

Suurte meeskondade jaoks on turbemõõdikutel tagajärjed, mis ulatuvad vahetust tehnilisest riskist kaugemale: ettevõtted seisavad silmitsi lepingulise ja mainelise kokkupuutega lekke korral ning valitsusorganisatsioonid riikliku julgeoleku, õiguslike ja avaliku usalduse tagajärgedega, mis muudavad turbemõõdikud tõelise avaliku huvi, mitte pelgalt sisemise inseneeria küsimuseks. See teema käsitleb haavatavuste haldust sama range ja sama kaitsemõõdikuga sidumise distsipliiniga, mida raamat rakendab läbivalt, sest turbemõõdikud on avatud igale raamatu kirjeldatud mängimise riskile vastavalt suuremate panustega, kui see mängimine õnnestub.

## Põhiprintsiibid

- **Parandamise aeg tõsiduse järgi loeb rohkem kui toores haavatavuste arv.** Kuudeks paikamata kriitiline probleem on põhimõtteliselt teistsugune risk kui sama probleem, mis kiiresti tabatakse ja parandatakse.
- **Turbemõõdikud on avatud samadele mängimise riskidele nagu staatilise analüüsi leiud** (teema 4.4), kõrgemate panustega, kui mängimine õnnestub.
- **Tõsiduse liigitamine vajab võimaluse korral väliseid standardseid kriteeriume,** mitte puhtalt sisemist otsustust, mis võib triivida leebuse poole.
- **Kiiresti avalikustatud ja parandatud haavatavus on terve protsessi märk, mitte varjatav läbikukkumine.** Avalikustamise karistamine heidutab teatamist, millest kogu süsteem sõltub.
- **Turbevõlg on tehnilise võla kategooria** (teema 4.5) ja peaks võistlema prioriseeritud parandusvõimsuse pärast samal selgel kvantifitseeritud alusel.

## Soovitused

### Jälgige põhimõõdikuna parandamise aega tõsiduse järgi

Iga avastatud haavatavuse kohta salvestage selle tõsidus (kasutades võimaluse korral standardset skaalat nagu [Common Vulnerability Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS) ja jälgige aega avastamisest tõelise parandamiseni, mitte pileti sulgemiseni ega paranduse mestimiseni, kuid veel juurutamata. Seadke tõsiduse järgi selged parandamise aja eesmärgid, mida tavaliselt mõõdetakse kriitiliste probleemide puhul päevades ja madalama tõsidusega probleemide puhul nädalates, ning jälgige nende eesmärkide täitmist peamise turbe tervise mõõdikuna toore kaalumata haavatavuste arvu asemel.

### Kasutage puhtalt sisemise otsustuse asemel standardset tõsiduse hindamist

Kus on saadaval standardne väline hindamissüsteem nagu CVSS, kasutage seda tõsiduse liigitamise peamise alusena, selle asemel et toetuda täielikult sisemisele, potentsiaalselt ebajärjekindlale otsustusele. See peegeldab teema 5.1 läbilipsanud defektide liigitamise ja teema 6.2 intsidentide liigitamise distsipliini, rakendatuna siin spetsiaalselt turbele, ja see peab vastu samale leebe triivi riskile, mille eest need teemad hoiatavad, sest väliselt ankurdatud skoori on raskem vaikselt allapoole ümber määratleda kui puhtalt sisemist.

### Ehitage tõeliselt mittekaristav haavatavuste avalikustamise ja sisemise teatamise kultuur

Rakendage teema 6.2 süüdistamisvaba järelanalüüsi põhimõtet otse turbele: inseneri, kes avastab ja teatab enda sisse toodud haavatavuse, või uurijat, kes avalikustab vastutustundlikult väliselt leitud haavatavuse, tuleks kohelda väärtusliku teenuse osutajana, mitte läbikukkumise ülestunnistajana. Avalikustamise karistamine, sisemiselt või väliste uurijate puhul, heidutab usaldusväärselt just seda teatamist, millest kogu haavatavuste halduse süsteem sõltub, ajades tegeliku riski põranda alla, mitte juhitud parandusprotsessi.

### Käsitlege turbevõlga kategooriana oma tehnilise võla mahajäämuses

Põimige teadaolevad aktsepteeritud riskiga haavatavused, mida konkureerivate prioriteetide tõttu teadlikult veel pole parandatud, samasse nähtavasse kvantifitseeritud tehnilise võla mahajäämusesse, mida kirjeldab teema 4.5, sama parandamise hinna versus kandmise hinna raamistusega. See hoiab ära selle, et turberisk kas kaoks nähtamatusse dokumenteerimata „me teame sellest" staatusesse või võistleks ebaõiglaselt funktsioonitööga ilma selge kvantifitseeritud põhjenduseta oma prioriteedi kohta.

### Ühendage haavatavuse mõõdikud kokkupuute ja ärakasutatavuse kontekstiga

Mitte iga sama nominaalse tõsiduse skooriga haavatavus ei kanna sama tegelikku riski: kriitiline haavatavus sisemises tööriistas ilma välise võrgukokkupuuteta on teistsugune risk kui sama nominaalne tõsidus internetile avatud teenuses, mis töötleb kliendiandmeid. Võimaluse korral kaaluge prioriseerimist tegeliku kokkupuute ja ärakasutatavuse konteksti, mitte ainult tõsiduse skoori järgi, et parandusvõimsus koonduks kõigepealt tõeliselt suurima riskiga kirjetele.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Toores haavatavuste arv | Lihtne teatada | Segab triviaalsed ja kriitilised probleemid; kergesti summutamisega mängitav |
| Tõsidusega kaalutud parandamise aja jälgimine | Peegeldab tegelikku riskiga kokkupuudet aja jooksul | Nõuab distsiplineeritud järjepidevat liigitamist ja jälgimist |
| Puhtalt sisemine tõsiduse otsustus | Paindlik, konteksti järgi kohandatud | Kaldub leebele triivile ja ebajärjekindlusele meeskondade vahel |
| Standardne väline hindamine (nt CVSS) pluss konteksti kaalumine | Järjepidev, väliselt ankurdatud, mängimisele vastupidav | Nõuab tõeliselt täpseks prioriseerimiseks täiendavat konteksti analüüsi |

Keskne pinge on **järjepidevus versus kontekst**. Puhtalt standardne hindamise lähenemine on järjepidev ja mängimisele vastupidav, kuid võib jätta märkamata tõelise konteksti, kokkupuute ja ärakasutatavuse, mis määrab tegeliku riski; puhtalt kontekstipõhine sisemiselt otsustatud lähenemine tabab nüansse, kuid kaldub samale leebe triivi riskile, mille eest raamat hoiatab iga muu liigitusest sõltuva mõõdiku puhul. Lahendage pinge, ankurdudes standardsele hindamisele kui järjepidevale baasile ja rakendades selle peale dokumenteeritud auditeeritavat konteksti kaalumist, mitte kumbagi äärmust üksi.

## Küsimused meeskonnaga arutamiseks

1. **Kas jälgime parandamise aega tõsiduse järgi või ainult toorest haavatavuste arvu?** Tõmmake oma tegelik praegune mõõdik ja kontrollige, kas see eristab kuudeks paikamata jäänud kriitilist probleemi ööpäeva jooksul parandatust, sest toores arv käsitleb neid väga erineva riskiga olukordi identselt.

2. **Kas kasutame standardset välist tõsiduse hindamissüsteemi või toetub liigitamine puhtalt sisemisele, potentsiaalselt ebajärjekindlale otsustusele?** Kui puhtalt sisemisele, arutage, mida standardi nagu CVSS kasutuselevõtt muudaks teie praeguses liigitamispraktikas.

3. **Kas insener, kes tõi sisse haavatavuse ja siis sellest teatas, tunneks end seda tehes turvaliselt või kardaks karistust?** See on teema 6.2 süüdistamisvaba kultuuri küsimuse otsene turbespetsiifiline versioon ja aus vastus siin loeb tohutult selle puhul, kas teie haavatavuse andmeid saab üldse usaldada.

4. **Kas meil on nähtav kvantifitseeritud teadaolevate aktsepteeritud riskiga haavatavuste mahajäämus või muutub „me teame sellest" staatus aja jooksul vaikselt nähtamatuks ja lahendamata jäävaks?** Kontrollige, kas teie turbevõlga jälgitakse sama rangusega nagu teie üldist tehnilise võla mahajäämust (teema 4.5).

5. **Kas meie parandamise prioriseerimine arvestab tegelikku kokkupuudet ja ärakasutatavust või toetub puhtalt nominaalsele tõsiduse skoorile olenemata kontekstist?** Valige päris näide, kus kaks sarnase nominaalse tõsidusega haavatavust kandsid väga erinevat tegelikku riski, ja arutage, kas teie praegune protsess oleks neid õigesti prioriseerinud.

6. **Kas mõne haavatavuse tõsiduse liigitus on kunagi aja jooksul allapoole triivinud ilma selge põhjenduseta?** See peegeldab definitsiooni mängimise mustrit, mille eest hoiatavad nii teema 1.2 kui teema 6.2; auditeerige valim oma hiljutistest liigitustest selle konkreetse riski suhtes.

## Sektori vaade

**Idufirma.** Ametlikud haavatavuste halduse protsessid on väga alguses sageli ebavajalikud, kuid põhilise automaatse sõltuvuste skannimise ja lihtsa ausa sisemise teatamise normi omaks võtmine algusest peale maksab vähe ja hoiab ära turbevõla nähtamatu kuhjumise enne, kui meeskonnal on võimekus sellega süstemaatiliselt tegeleda.

**Väikeettevõte.** Enamik tänapäevaseid arendusplatvorme sisaldab tasuta või odavat sõltuvuste automaatset haavatavuste skannimist; lubage see varakult ja jälgige parandamise aega kõige kriitilisena märgitu puhul, ka ilma eraldi turbefunktsiooni ega keerukate tööriistadeta.

**Suurettevõte.** Järjepidev standardne tõsiduse hindamine ja tõeliselt mittekaristav avalikustamise kultuur on mõlemad hädavajalikud ja mõlemad mastaabis raskemini hoitavad, sest ebajärjekindlus kümnetes meeskondades ja kultuuriline triiv süüdlase otsimise poole pärast tõsist intsidenti on pidevad riskid. Investeerige eraldi turbejuhtimise funktsiooni, et säilitada liigitamise järjepidevus ja aktiivselt kaitsta avalikustamise kultuuri.

**Valitsus.** Turbemõõdikud ristuvad siin sageli otse riikliku julgeoleku, regulatiivse vastavuse ja avaliku usaldusega ning tõsisel valesti käsitletud haavatavusel võivad olla tagajärjed, mis ulatuvad tüüpilisest erasektori lekkest palju kaugemale. Hoidke rangelt väliselt ankurdatud tõsiduse liigitamist, kaitske aktiivselt sisemise ja välise avalikustamise kultuuri ning käsitlege turbevõlga selle teema soovitatud läbipaistvuse ja prioriseerimise rangusega, sest avaliku taristu dokumenteerimata vaikselt aktsepteeritud kriitiline haavatavus on tõeliselt tõsine auditeeritav risk.

## Näited

**Ettevõte.** Tarkvarafirma turbemeeskond oli aastaid teatanud juhtkonnale ainult toorest haavatavuste arvu, numbrit, mis oli püsinud tasane, andes vale stabiilsustunde. Muudetud tõsidusega kaalutud parandamise aja analüüs paljastas, et kuigi koguarv oli tasane, kulus kriitiliste haavatavuste parandamiseks keskmiselt üle üheksakümne päeva, mis oli tublisti üle igasuguse mõistliku eesmärgi, sest need võistlesid igas planeerimistsüklis edutult funktsioonitööga ilma pühendatud kaitstud võimsuseta. Kriitiliste haavatavuste jaoks range 7-päevase parandamise eesmärgi kehtestamine, toetatuna kaitstud turbevõla parandusvõimsusega, mis peegeldas teema 4.5 tehnilise võla jaotamise mudelit, tõi keskmise kriitilise parandamise aja kahe kvartaliga alla viie päeva.

**Valitsus.** Riiklik taristuamet avastas välise turbeauditi järel, et sisemised insenerid olid mitteametlikult vältinud enda koodist leitud haavatavustest teatamist, kartes, et see peegeldub halvasti nende tulemuslikkuse hindamises, selge paralleel teema 6.2 süüdistamisest veetud intsidentide alateavitamise mustriga. Amet kehtestas selge avalikult edastatud poliitika, mis kaitses sisemisi haavatavustest teatajaid igasuguse tulemuslikkuse tagajärje eest, modelleerituna otse süüdistamisvaba intsidentidele reageerimise praktika järgi, ning sisemised haavatavuse teated kasvasid järgmise aasta jooksul oluliselt, tulemus, mida ameti juhtkond tõlgendas õigesti tõendina paranenud tuvastamisest ja ausast teatamisest, mitte halvenevast koodikvaliteedist, vältides loomulikku, kuid ekslikku järeldust, et tõusev number peab tähendama, et asjad on hullemaks läinud.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Range hästi liigitatud ausalt teatatud haavatavuste halduse tasuvus on välditud lekkekulu, mis tõsise turbeintsidendi puhul ületab sageli mitmekordselt ennetava parandamise kulu, koos välditud regulatiivse, lepingulise ja mainekahjuga. Ülaltoodud tarkvarafirma näide näitab konkreetset mehhanismi: turbevõlg oli aastaid vaikselt kaotanud prioriseerimise võistlust funktsioonitööle, täpselt muster, mille eest teema 4.5 hoiatab tehnilise võla puhul üldiselt, kuni kaitstud parandusvõimsus selle otse lahendas.

Omamise kogukulu sisaldab automaatseid skannimistööriistu, selle teema soovitatud kaitstud parandusvõimsust ja püsivat kultuurilist investeeringut mittekaristavasse avalikustamise praktikasse. See kulu on tagasihoidlik võrreldes tõsise edukalt ära kasutatud haavatavuse kuluga, mille ennetav hästi prioriseeritud parandamine oleks tabanud ja parandanud palju enne selle ärakasutamist.

## Antimustrid ja lõksud

- **Ainult toore haavatavuste arvu jälgimine:** segab triviaalsed ja kriitilised probleemid ning annab vale stabiilsuse või kriisi tunde olenemata tegelikust riskist.
- **Puhtalt sisemine standardimata tõsiduse liigitamine:** kaldub leebele triivile ja ebajärjekindlusele meeskondade vahel.
- **Haavatavuse avalikustamise karistamine, sisemise või välise:** ajab tegeliku riski põranda alla, mitte juhitud parandusprotsessi.
- **Turbevõlg ilma nähtava kvantifitseeritud mahajäämuseta:** kaotab vaikimisi prioriseerimise võistluse funktsioonitööle.
- **Prioriseerimine ainult nominaalse tõsiduse skoori järgi, eirates kokkupuute ja ärakasutatavuse konteksti:** suunab piiratud parandusvõimsuse valesti.
- **Tõusva haavatavuse teadete arvu tõlgendamine halveneva kvaliteedi tõendina, kontrollimata, kas teatamine ise paranes:** teema 1.6 segava muutuja lõksu konkreetne juhtum.

## Küpsusmudel

- **Tase 1, algatamine:** Haavatavusi jälgitakse, kui üldse, toore arvuna ilma tõsiduse kaalumise, parandamise aja jälgimise ja karistava avalikustamise kultuuriga.
- **Tase 2, arendamine:** Mingi tõsiduse liigitus on olemas, kuid standardid on ebajärjekindlad ja parandamise aega ei jälgita selgete eesmärkide suhtes.
- **Tase 3, standardimine:** Standardset väliselt ankurdatud tõsiduse hindamist ja selgeid parandamise aja eesmärke tõsiduse järgi rakendatakse järjepidevalt koos tõeliselt mittekaristava avalikustamise kultuuriga.
- **Tase 4, haldamine:** Turbevõlga jälgitakse nähtavas kvantifitseeritud mahajäämuses kaitstud parandusvõimsusega; prioriseerimine arvestab kokkupuute ja ärakasutatavuse konteksti, mitte ainult tõsidust.
- **Tase 5, orkestreerimine:** Organisatsioon suudab näidata kriitilise parandamise aja konkreetseid mõõdetavaid vähenemisi ja püsivat usaldatud avalikustamise kultuuri, mis toodab ausaid põhjalikke haavatavuse andmeid.

## Arutelu ideed

1. Mis on meie praegune keskmine kriitiliste haavatavuste parandamise aeg ja kas see vastab selgele eesmärgile?
2. Kas haavatavuse sisse toonud insener tunneks end turvaliselt sellest ise teatades?
3. Kas meil on nähtav kvantifitseeritud teadaoleva aktsepteeritud riskiga turbevõla mahajäämus?
4. Kas meie parandamise prioriseerimine arvestab tegelikku kokkupuudet või ainult nominaalset tõsidust?
5. Kas tõsiduse liigitus on kunagi aja jooksul allapoole triivinud ilma selge põhjenduseta?

## Peamised järeldused

- Jälgige peamise turbe tervise mõõdikuna **parandamise aega tõsiduse järgi**, mitte toorest haavatavuste arvu.
- Kasutage **standardset välist tõsiduse hindamist** (näiteks CVSS) järjepideva baasina, mis peab vastu puhtalt sisemise otsustuse soodustatavale leebele triivile.
- Ehitage tõeliselt **mittekaristav avalikustamise kultuur**; teatamise karistamine ajab tegeliku riski põranda alla.
- Käsitlege **turbevõlga tehnilise võla kategooriana** (teema 4.5), mis võistleb õiglaselt kaitstud parandusvõimsuse pärast.
- Kaaluge prioriseerimist **tegeliku kokkupuute ja ärakasutatavuse**, mitte ainult tõsiduse skoori järgi.

## Viited ja lisalugemine

- FIRST.org-i Common Vulnerability Scoring System (CVSS) spetsifikatsioon: selles teemas läbivalt viidatud standardne tõsiduse hindamise raamistik.
- OWASP Foundationi ressursid haavatavuste halduse ja turvalise tarkvaraarenduse elutsükli praktika kohta.
- *Site Reliability Engineering: How Google Runs Production Systems*, toimetanud Betsy Beyer, Chris Jones, Jennifer Petoff ja Niall Richard Murphy (süüdistamisvaba kultuuri põhimõtted, mida see teema rakendab turbe avalikustamisele).
- NIST-i eriväljaanne 800-40, *Guide to Enterprise Patch Management Planning*: autoriteetsed juhised haavatavuste parandamise praktika kohta.
