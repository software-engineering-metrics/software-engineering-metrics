# 2.7 Järjekorrateooria

## Ülevaade ja motivatsioon

**[Järjekorrateooria](https://en.wikipedia.org/wiki/Queueing_theory)** on ootejärjekordade matemaatiline uurimine. See kõlab tarkvaratehnika mõõdikute raamatus kummaliselt, kuni märkate, kui suur osa tarnetorujuhtmest on tegelikult järjekord: pull request ootab ülevaatajat, commit CI-jooksutajat, pilet kättevõtmist, kliendi tugisõnum vastust. Teema 2.4 tutvustas juba voo koormust ja voo aega ning näitas, et väärtusvoo ülekoormamine aeglustab tarnet järsult, ja teemad 2.5 ja 2.6 näitasid, et suurem osa tarneajast on ooteaeg, mitte tööaeg. Järjekorrateooria on aluseks olev matemaatika, mis selgitab, miks see kõik tõsi on, mitte ainult täheldatud muster.

Kõige kasulikum tulemus on **[Little'i seadus](https://en.wikipedia.org/wiki/Little%27s_law)**, teoreem, mille operatsiooniuurija John Little tõestas 1961. aastal: stabiilses süsteemis võrdub elementide keskmine arv keskmise saabumissagedusega korrutatuna iga elemendi süsteemis veedetud keskmise ajaga. Teema 2.4 kasutas seda tulemust juba Flow Framework'i enda nimetustega: voo koormus võrdub saabumissagedus korda voo aeg. Selle raamatu laiemas sõnavaras loetakse seda ka nii: pooleli olev töö (teema 2.5) võrdub uue töö saabumissagedus korrutatud tsükliajaga (teema 2.6). See pole rusikareegel ega mõnes uuringus täheldatud korrelatsioon. See on tõestus, mis kehtib iga stabiilse järjekorra kohta, hoolimata sellest, mida järjekord töötleb või kuidas otsustab, millega järgmisena tegeleda.

Suure meeskonna jaoks on see üldisus kogu mõte. Little'i seadus annab teile mõistlikkuse kontrolli, mis töötab ühtemoodi, olgu järjekord kanbani tahvel, sõnumivahendaja või ühine CI-torujuhe. Kui teie mõõdetud pooleli olev töö, saabumissagedus ja tsükliaeg ei rahulda võrrandit ligikaudu, on üks teie kolmest numbrist vale, tavaliselt sellepärast, et „töös" või „saabunud" määratlus on ebajärjekindel. Ettevõtted ja valitsusorganisatsioonid jooksutavad kümneid selliseid järjekordi korraga, ühised koodiülevaatuse kogumid, ühised testkeskkonnad, ühised heakskiidukogud, ja Little'i seadus on odavaim saadaolev vahend halva mõõdiku määratluse tabamiseks enne, kui see juhib halva personali- või protsessiotsuse.

## Põhiprintsiibid

- **Little'i seadus on tõestus, mitte heuristika.** Pooleli olev töö võrdub saabumissagedus korda tsükliaeg iga stabiilse järjekorra puhul ning see on kiire kontroll, kas teie tarnemõõdikud on sisemiselt kooskõlas.
- **Kasutusmäär ei kasva ooteajaga lineaarselt.** Kui ühine ressurss läheneb täielikule kasutusele, kasvab järjekorraviivitus järsult, mitte järk-järgult. 95% hõivatusega töötav ressurss ootab sageli mitu korda kauem kui 80% juures, mitte lihtsalt „veidi halvemini".
- **Järjekorra keskmine peidab selle halvima juhtumi.** Ainult keskmise ooteaja esitamine varjab pikka valusat saba võimsuse piiri lähedal, just see, mille eest teema 1.6 hoiatab, kui jutt on protsentiilide kasutamisest keskmiste asemel.
- **Järjekorra määratlust saab mängida sama lihtsalt kui iga teist mõõdikut.** Kas miski loetakse „saabunuks", „töös" või „teenindatuks", on valik ning seda saab häälestada armatuurlauda meelitama, muutmata tööga tegelikult toimuvat.
- **Torujuhe on tavaliselt järjekordade järjekord.** Tarnetorujuhe aheldab mitu etappi kokku ja aeglaseim etapp määrab kogu ahela tempo, hoolimata sellest, kui kiiresti teised jooksevad.

## Soovitused

### Kasutage Little'i seadust oma numbrite kontrollimiseks, enne kui neid usaldate

Võtke oma meeskonna mõõdetud keskmine pooleli olev töö, uute elementide keskmine nädalane saabumissagedus ja keskmine tsükliaeg ning kontrollige, kas pooleli olev töö võrdub ligikaudu saabumissagedus korda tsükliaeg. Kui ei, ärge eeldage, et teooria on vale. Otsige tegelikku põhjust: ebajärjekindlalt loetud etapipiir, töö, mis seisab „blokeeritud", kuid loetakse endiselt pooleli olevaks, või saabumissagedus, mis on mõõdetud teise ajaakna kohta kui tsükliaeg. See ainus kontroll püüab rohkem halba instrumenteerimist, kui enamik meeskondi muul viisil leiab.

### Jälgige iga ühise piiratud võimsusega ressursi kasutusmäära otse

Tehke kindlaks ressursid, mida teie tarnetorujuhe jagab paljude meeskondade vahel, koodiülevaatuse kogum, CI-klaster, eeltootmiskeskkond, ja mõõtke, kui hõivatud igaüks on osakaaluna saadaolevast võimsusest, enne kui plaanite seda piiri lähedal jooksutada. Täisvõimsuse lähedal töötav ühine ülevaatajate rühm annab ülevaatusjärjekorra ooteajad, mis kasvavad palju kiiremini kui neid põhjustanud nõudluse tagasihoidlik kasv, just see dünaamika, mis seisab teema 2.9 nõuande taga jälgida aega esimese ülevaatuseni juhtindikaatorina.

### Eraldage saabumissagedus, edukuse määr, ebaõnnestumise määr ja vahelejätmise määr

Ärge suruge kõike järjekorrast lahkuvat üheks „läbilaskevõime" või „teenindussageduse" numbriks. Jälgige nelja asja eraldi: kui kiiresti töö saabub, kui suur osa sellest edukalt lõpetatakse, kui palju ebaõnnestub ja vajab ümbertegemist ning kui palju hüljatakse või jäetakse vaikselt kõrvale, enne kui keegi selle lõpetab. Torujuhe, mis näeb kiire välja, sest selle vahelejätmise määr vaikselt tõusis, ei anna tegelikult rohkem ning ainult nende nelja määra eraldi jälgimine näitab seda.

### Modelleerige mitmeetapilisi torujuhtmeid järjekordade järjekorrana

Käsitlege tarnetorujuhet või mis tahes mitmeetapilist protsessi, intsidendi elutsükkel, värbamistorujuhe, järjekordade ahelana, mitte ühe eristamata „ajana". Kogu saabumissageduse määrab esimene etapp, kogu lõpetamise määra viimane etapp ning torujuhtme vigade ja vahelejätmiste koguarv on kõigi etappide enda summa. See raamistus ütleb kohe, millisesse etappi tasub investeerida: sellesse, kus kõrge kasutusmäära ja kõrge ebaõnnestumise või vahelejätmise määra kombinatsioon on halvim, mitte sellesse, mida on juhtumisi kõige lihtsam instrumenteerida.

### Seadke personal ja WIP-piirid kasutusmäära, mitte ainult läbilaskevõimet silmas pidades

Kui otsustate, kui palju ülevaatajaid või CI-jooksutajaid meeskond vajab, ärge dimensioneerige võimsust täpselt keskmise saabumissageduse järgi. Keskmiselt 100% kasutusmääraga töötaval järjekorral on praktikas sisuliselt lõpmatu ooteaeg, sest päris saabumised on ebaühtlased, mitte ideaalselt ühtlased. Plaanige teadlikult varu ja käsitlege „meie ülevaatajad on peaaegu alati hõivatud" hoiatusmärgina tulevaste ooteaegade kohta, mitte tõhusa ressursikasutuse tõendina.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ametliku järjekorramudeli puudumine, kõhutundel personalivalik | Kiire alustada; meeskonnale uut sõnavara pole | Alahindab järjepidevalt, kuidas ooteaeg täisvõimsuse lähedal plahvatab |
| Little'i seadus olemasolevate mõõdikute mõistlikkuse kontrollina | Odav, ei vaja uusi tööriistu, püüab halvad määratlused kiiresti | Kontrollib ainult kooskõla, ei diagnoosi iseenesest põhjust |
| Täielik järjekorra simulatsioon (saabumisjaotused, mitu teenindajat) | Täpseim ennustus ooteaja käitumisest koormuse all | Nõuab tõelist statistilist oskust ja hooldust, mida enamik meeskondi ei suuda hoida |
| Ühiste ressursside kasutusmäära jälgimine sügavama modelleerimiseta | Lihtne, tegutsemiskõlblik, püüab suurima üksikpõhjuse ootaegade käest ära jooksmiseks | Ei ütle, miks kasutus on kõrge või mida aluspõhjusega teha |

Keskne pinge on **rangus versus omaksvõtt**. Täielik järjekorra simulatsioon annab täpseima vastuse, kuid peaaegu ükski inseneeriameeskond ei ehita ega hoolda seda, ning mudel, mida keegi ei usalda ega uuenda, on halvem kui mudeli puudumine. Little'i seadus ja põhiline kasutusmäära jälgimine loovutavad veidi täpsust, kuid ei nõua erilist statistilist oskust ja sobivad otse mõõdikutesse, mida meeskond juba teemade 2.4 kuni 2.6 jaoks kogub. Valige vaikimisi need odavad omaksvõetavad kontrollid ja reserveerige täielik simulatsioon haruldasele juhtumile, kus üks ühine ressurss, suur CI-park või spetsialiseeritud ülevaatajate kogum, on investeeringu õigustamiseks piisavalt kallis.

## Küsimused meeskonnaga arutamiseks

1. **Kas meie mõõdetud pooleli olev töö, saabumissagedus ja tsükliaeg rahuldavad tegelikult Little'i seadust ja kui mitte, miks?** See on kiireim saadaolev diagnoos halvale mõõdiku määratlusele. Käige koos läbi tegelikud numbrid ja kui võrrand ligikaudu ei kehti, jälitage lahknevus konkreetse määratlusliku ebajärjekindluseni, selle asemel et kontroll kõrvale heita.

2. **Millised ühised ressursid meie tarnetorujuhtmes töötavad täieliku kasutuse lähedal ja kas me tegelikult teame nende kasutusmäära numbrit?** Enamik meeskondi oskab nimetada ressursi, mis „tundub alati hõivatud", kuid pole selle kasutusmäära kunagi otse mõõtnud. Tehke kindlaks kaks või kolm kõige piiratumat ühist ressurssi ja hankige igaühe kohta päris number.

3. **Kas me segame edu, ebaõnnestumise ja vahelejätmise üheks läbilaskevõime numbriks ja mida näeksime, kui need lahutaksime?** Ainus „lõpetatud elementide" arv võib tõusta isegi siis, kui kvaliteet langeb või töö vaikselt hüljatakse. Arvutage hiljutise perioodi läbilaskevõime ümber kolme eraldi numbrina ja arutage, mida jaotus paljastab, mida segatud number peitis.

4. **Kus on meie torujuhtmes tõeline pudelikael, aeglaseim etapp, mis määrab tempo kõigele sellest allavoolu?** Meeskonnad investeerivad sageli selle etapi kiirendamisse, mida on kõige lihtsam parandada, mitte selle, mis kogu läbilaskevõimet tegelikult piirab. Tehke kindlaks etapp, kus kõrge kasutuse ja kõrge ebaõnnestumise või vahelejätmise määra kombinatsioon on halvim.

5. **Kui lisaksime võimsust oma kõige piiratumale ühisele ressursile, kas ooteaeg tegelikult paraneks või paisuks nõudlus lihtsalt selle täitmiseks?** See küsimus eraldab tõelise võimsuse puudujäägi nõudluse probleemist ja vastus muudab, kas õige lahendus on rohkem inimesi, WIP-piir või muutus selles, kuidas tööd enne järjekorda sisenemist prioriseeritakse.

6. **Kas oleme kunagi määratlenud ümber, mis loetakse „töös" või „saabunud", viisil, mis tegi armatuurlaua paremaks, muutmata tööga tegelikult toimunut?** Seda tasub küsida ausalt ja konkreetselt eelmise aasta päris näidetega, selle asemel et käsitleda seda hüpoteetilise murena.

## Sektori vaade

**Idufirma.** Käputäie inseneridega on enamik järjekordi nii lühikesed, et ametlik järjekorraanalüüs on liialdus. Kasulik harjumus on väiksem: märgake, kui üks inimene, sageli kõige vanem insener, on muutunud de facto ühiseks ressursiks, mille taga kõik muu ootab, ja käsitlege seda nimetamist väärt kasutusmäära probleemina ka ilma ametliku mudelita.

**Väikeettevõte.** Väikeettevõtte meeskond vajab harva midagi keerukamat kui ühe või kahe tõeliselt ühise ressursi kasutusmäära jälgimine, sageli üksik ülevaataja või üksik juurutustorujuhe, ja selle punkti jälgimine, kus „tavaliselt saadaval" muutub vaikselt „tavaliselt pudelikaelaks". Piisab tabelarvutusest; eraldi tööriistu selles mahus pole vaja.

**Suurettevõte.** Ühised ressursid paljunevad suurettevõtte mahus kiiresti: keskne platvormimeeskond, ühine turbeülevaatuse kogu, ühine CI-park, mis teenindab kümneid tootemeeskondi. Just nende ressursside puhul teenib kasutusmäära jälgimine oma leiba, sest üks ülekoormatud ühine ressurss võib vaikselt halvendada kõigi sellest sõltuvate meeskondade tarneaega ning ühegi meeskonna enda mõõdikud ei paljasta põhjust, mis elab väljaspool nende endi torujuhet.

**Valitsus.** Mitme ameti ja mitme tarnija tarneprogrammid suunavad töö sageli läbi ühiste heakskiidukogude, ühiste turbeakrediteerimise protsesside ja ühiste testkeskkondade, mida ükski meeskond ei kontrolli ega saa üksi ümber suurendada. Nende ühiste väravate järjekorraanalüüs, saabumissagedus, võimsus, kasutusmäär, on sageli selgeim saadaolev tõend ärianalüüsiks, et lisada võimsust või muuta, kuidas tööd enne väravani jõudmist partiidesse jaotatakse.

## Näited

**Ettevõte.** Pilvetaristu pakkuja sisemine platvormimeeskond märkas, et muudatuste täitmisaeg (teema 2.10) oli hiilinud üles igas tootemeeskonnas, mis sõltus tema ühisest CI-pargist, kuigi ükski meeskond polnud oma tööviisi muutnud. Kasutusmäära analüüs leidis, et park jooksis põhitööajal üle 90% hõivatusega, tunduvalt üle punkti, kus järjekorrateooria ennustab, et ooteaeg kasvab järsult, mitte järk-järgult. Platvormimeeskond lisas CI-võimsust ja võttis kasutusele õiglase jaotuse planeerimispoliitika, et ühegi meeskonna aktiivsuspuhang ei saaks järjekorda monopoliseerida. Mediaan CI ooteaeg langes kuu ajaga üle poole, tõend, et pudelikael oli olnud kogu aeg ühine nähtamatu järjekord.

**Valitsus.** Riikliku loaandmise ameti digiteenuste meeskond jälgis taotluste menetlemist kaks aastat ühe „suletud juhtumeid nädalas" läbilaskevõime numbrina ja number näis stabiilne. Lähem analüüs, mis jagas selle numbri heaks kiidetud, tagasi lükatud ja taotlejate poolt pikkade viivituste järel hüljatud juhtumiteks, leidis, et hülgamise määr oli sama perioodi jooksul peaaegu kolmekordistunud, samal ajal kui heakskiitmised püsisid. Little'i seadus menetleja järjekorrale rakendatuna näitas, et pooleli olev töö oli kasvanud palju üle selle, mida meeskonna väidetav keskmine menetlusaeg eeldaks, mis tähendas, et juhtumid kuhjusid vaikselt olekus, mida ei loetud „ootavaks". Amet kujundas juhtumite jälgimise määratlused ümber, et iga avatud juhtum loetaks ausalt, ja lisas menetlejate võimsust, mis oli dimensioneeritud hoidma kasutusmäära alla 85%, mida nüüd jälgitakse püsiva operatiivse sihina läbilaskevõime numbri kõrval.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Põhilise järjekorraanalüüsi rakendamise tasuvus on see, et see muudab „torujuhe tundub aeglane" konkreetseks kaitstavaks otsuseks, lisada sellele ühisele ressursile varu, jagada see segatud mõõdik tegelikeks komponentideks, mitte ebamääraseks tõukeks „töötada kiiremini", mis jätab tegeliku põhjuse märkamata. Ülaltoodud pilvetaristu näide, ooteaja poolitamine võimsuse ja planeerimise lahendusega, mitte üksikute meeskondade käitumise muutmisega, on muster, mida see analüüs usaldusväärselt annab: lahendus on peaaegu alati odavam, kui paluda igal allavoolu meeskonnal liikuda kiiremini ümber pudelikaela, mida nad ei näe.

Omaksvõtu kogukulu on tõeliselt väike. Little'i seadus ja kasutusmäära jälgimine ei vaja uusi tööriistu peale selle, mida teemad 2.4 kuni 2.6 juba paluvad koguda: saabumissagedus, pooleli olev töö ja tsükliaeg. Investeering on peamiselt analüütiline distsipliin, numbrite omavaheline kontrollimine ja ühiste ressursside kasutusmäära perioodiline ülevaatus, enne kui neist saab organisatsiooni järgmine seletamatu täitmisaja halvenemine.

## Antimustrid ja lõksud

- **Ühise ressursi võimsuse dimensioneerimine täpselt keskmise saabumissageduse järgi:** tagab kõrge kasutusmäära ja käest ära jooksvad ooteajad, kui nõudlus on kasvõi korraks ebaühtlane.
- **Ainult keskmise ooteaja, mitte kunagi protsentiili esitamine:** peidab pika saba, mis on neile ootajatele kõige olulisem.
- **Edu, ebaõnnestumise ja vahelejätmise segamine üheks läbilaskevõime numbriks:** selle teema südames olev mängimisvektor. Surve all meeskond võib teha läbilaskevõime terve väljanägemisega, lastes vahelejätmise määral vaikselt tõusta: hüljatud piletid, vaikselt kõrvale jäetud taotlused, töö, mida ei loeta kunagi ebaõnnestumiseks. Kaitsemeede on jälgida saabumise, edu, ebaõnnestumise ja vahelejätmise määra nelja eraldi nähtava numbrina, sama distsipliin, mida teema 1.2 nõuab iga selle raamatu mõõdiku puhul, et kasvav vahelejätmise määr ei saaks peituda lameda läbilaskevõime diagrammi taha.
- **„Meie inimesed on alati hõivatud" käsitlemine komplimendina:** see on kõrge kasutusmäära sümptom, pikkade ettearvamatute ooteaegade peamine põhjus.
- **„Töös" ümbermääratlemine pooleli oleva töö vaikseks kahandamiseks:** viib töö loendamata olekusse, „blokeeritud", „ootel", muutmata, kui kaua selle lõpetamine võtab, ja lõhub Little'i seaduse kontrolli, mis oleks selle muidu püüdnud.
- **Eeldus, et järjekorramudel ei vaja pärast ehitamist hooldust:** saabumismustrid ja võimsus muutuvad pidevalt ning aegunud mudel annab enesekindlalt valesid ennustusi.

## Küpsusmudel

- **Tase 1, algatamine:** Ühtegi järjekorda ei mõõdeta selgelt; ooteaega arutatakse anekdootlikult kui „asjad tunduvad aeglased".
- **Tase 2, arendamine:** Vähemalt ühe torujuhtme saabumissagedust, pooleli olevat tööd ja tsükliaega jälgitakse, kuid neid ei kontrollita kunagi Little'i seaduse ega ühiste ressursside kasutusmäära vastu.
- **Tase 3, standardimine:** Little'i seadus on tarnetorujuhtmete rutiinne kooskõla kontroll ja olulisimate ühiste ressursside kasutusmäära jälgitakse selgelt.
- **Tase 4, haldamine:** Edu, ebaõnnestumise ja vahelejätmise määra jälgitakse iga olulise järjekorra kohta eraldi ning võimsusotsused kasutavad kasutusmäära sihte, mitte ainult keskmist nõudlust.
- **Tase 5, orkestreerimine:** Organisatsioon modelleerib oma peamisi torujuhtmeid järjekordade järjekordadena, tuvastab tõelised pudelikaelad süstemaatiliselt ja suudab näidata konkreetseid järjekorraanalüüsi tõttu tehtud võimsuse või protsessi muudatusi koos mõõdetud ooteaja paranemisega.

## Arutelu ideed

1. Valige üks meie tarnetorujuhtmetest ja kontrollige, kas selle numbrid rahuldavad täna Little'i seadust.
2. Nimetage üks ühine ressurss meie organisatsioonis, mille kohta enamik nõustuks, et see on „alati hõivatud", ja leidke selle tegelik kasutusmäär.
3. Kuidas näeks meie läbilaskevõime diagramm välja, kui jagaksime selle eelmise kvartali edu, ebaõnnestumise ja vahelejätmise määraks?
4. Kui peaksime tänavu lisama võimsust täpselt ühele ühisele ressursile, siis millisele ja milline tõend seda õigustaks?

## Peamised järeldused

- **Little'i seadus**, pooleli olev töö võrdub saabumissagedus korda tsükliaeg, on tõestus, mitte heuristika, ning odavaim saadaolev kontroll, kas teie tarnemõõdikud on sisemiselt kooskõlas.
- **Ooteaeg kasvab järsult, mitte järk-järgult, kui kasutusmäär läheneb täisvõimsusele.** Käsitlege „alati hõivatud" hoiatusmärgina, mitte komplimendina.
- Jälgige **saabumissagedust, edukuse määra, ebaõnnestumise määra ja vahelejätmise määra** eraldi; nende segamine üheks läbilaskevõime numbriks on selle teema keskne mängimisvektor.
- Modelleerige mitmeetapiline torujuhe **järjekordade järjekorrana** ja investeerige etappi, kus kõrge kasutuse ja kõrge ebaõnnestumise või vahelejätmise määra kombinatsioon on halvim, mitte etappi, mida on kõige lihtsam parandada.
- Eelistage odavaid omaksvõetavaid kontrolle, **Little'i seadust ja kasutusmäära jälgimist**, täielikule järjekorra simulatsioonile, mida vähesed meeskonnad suudavad hoida.

## Viited ja lisalugemine

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
