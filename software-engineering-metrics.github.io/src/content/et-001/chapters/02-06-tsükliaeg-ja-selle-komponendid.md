# 2.6 Tsükliaeg ja selle komponendid

## Ülevaade ja motivatsioon

**Tsükliaeg** on muudatuse voo aja (teema 2.4) sisemine jaotus selle moodustavateks insenerietappideks: kodeerimisaeg, ülevaatusaeg, testimisaeg ja juurutamisaeg, vahel veel jagatuna vastuvõtuajaks (kui kaua muudatus ootab, enne kui keegi sellega tööd alustab) ja aktiivseks ajaks (kui kaua see võtab, kui keegi alustab). Kui voo aeg annab teile ühe numbri selle kohta, kui kaua muudatus otsast lõpuni läbi kogu väärtusvoo võtab, siis [tsükliaeg](https://en.wikipedia.org/wiki/Cycle_time) ütleb, kuhu see aeg tegelikult läheb, kui see insenerijaotisse jõuab, mis ongi see diagnostiline kiht, mille kohta teema 2.4 lubas, et see asub tema enda koondnumbri all.

See eristus on oluline, sest „täitmisaeg on liiga pikk" pole iseenesest tegutsemiskõlblik. Meeskond, mille täitmisajas domineerib kodeerimisaeg, vajab teistsugust sekkumist kui meeskond, mille täitmisajas domineerib kolmepäevane ülevaatusjärjekord, ning see omakorda erineb sekkumisest, mida vajab meeskond, mis kaotab suurema osa ajast ebastabiilsele aeglasele testikomplektile. Ilma tsükliaja lahutamiseta kipuvad meeskonnad pudelikaela ära arvama ja arvamus on piisavalt sageli vale, et vale etapi parandamine raiskab päris vaeva, samal ajal kui tegelik piirang jääb puutumata.

Suurte meeskondade jaoks muudab tsükliaja lahutamine organisatsiooniülese täitmisaja halvenemise mõistatusest konkreetseks lahendatavaks probleemiks. Kui kümned meeskonnad jagavad ühist taristut, võib ühine ülevaatuse pudelikael või ühine aeglane CI-torujuhe tõmmata kõigi meeskondade täitmisaega ühtemoodi alla ning ainult meeskondadevaheline tsükliaja võrdlus paljastab selle ühise juurpõhjuse, selle asemel et iga meeskond arvaks eraldi oma kohalikku seletust.

## Põhiprintsiibid

- **Tsükliaeg seletab täitmisaega; ta ei asenda seda.** Esitage mõlemat koos, tsükliaega diagnostikana ja täitmisaega kokkuvõttena.
- **Ooteaeg domineerib tavaliselt aktiivse aja üle.** Suurem osa tarkvara tarne viivitusest tuleb järjekorras jõude seisvast tööst, mitte aktiivsest pingutusest (teema 2.5 käsitleb seda otse voo tõhususe kaudu).
- **Lahutage etappide kaupa, enne kui pakute lahendust.** Vale etapile suunatud lahendus raiskab vaeva ja võib demoraliseerida meeskonda, kellel palutakse „kiiremini töötada", kui tegelik pudelikael oli mujal.
- **Paljude meeskondade ühine pudelikael on platvormiinvesteeringu võimalus,** mitte lihtsalt rida eraldi meeskondade probleeme.
- **Tsükliaja andmed on avatud samadele mängimisriskidele nagu voo aeg** (teema 2.4): jälgige etappide piire, mis vaikselt nihkuvad numbrit meelitama.

## Soovitused

### Instrumenteerige iga etapipiir selgelt

Jaotage muudatuse teekond nimetatud etappideks selgete instrumenteeritavate piiridega: kodeerimine (esimene commit kuni pull requesti avamiseni), vastuvõtt (pull requesti avamine kuni esimese ülevaatuseni), ülevaatus (esimene ülevaatus kuni heakskiiduni) ja juurutus (heakskiit kuni tootmiseni). Püüdke iga ülemineku ajatemplid automaatselt versioonihalduse ja CI/CD sündmustest, mitte enda teatatud etapijälgimisest, rakendades sama „instrumenteerimine enne enesehinnangut" põhimõtet teemast 1.5.

### Eraldage igas etapis ooteaeg aktiivsest ajast

Näiteks ülevaatuses eristage aeg, mil pull request seisab puutumata ülevaatajat oodates (ooteaeg), ajast, mille aktiivne ülevaatusvestlus võtab, kui see algab (aktiivne aeg). See eristus näitab tavaliselt, et valitsev kulu on järjekorras ootamine, mitte pingutus, mis viitab hoopis teistsugusele lahendusele (rohkem ülevaatusvõimsust, paremad teavitused, väiksemad ülevaadatavad pull requestid) kui lahendus, mille eesmärk on teha ülevaatusvestlused ise kiiremaks.

### Otsige ühist pudelikaela, enne kui diagnoosite meeskondade kaupa

Kui mitmel meeskonnal on valitsev viivitus samas etapis, aeglane ühine CI-torujuhe, ülekoormatud ühine ülevaatajate kogum, harv ühine väljalaskerong, siis on see ühine põhjus platvormitaseme investeerimisvõimalus, mitte rida seostamata kohalikke probleeme. Koondage tsükliaja andmed meeskondade üle just selle mustri otsimiseks, enne kui eeldate, et iga meeskonna pudelikael on ainult sellele meeskonnale omane.

### Kasutage tsükliaega realistlike etapispetsiifiliste parendussihtide seadmiseks

Ühe „vähendage täitmisaega 20%" sihi asemel, mis ei anna meeskonnale juhist, kuhu keskenduda, kasutage tsükliaja lahutust etapispetsiifilise sihi seadmiseks: „vähendage ülevaatuse mediaan-ooteaeg kahelt päevalt neljale tunnile". Konkreetsele etapile suunatud eesmärki on meeskonnal lihtsam täita ja lihtsam kontrollida, et see saavutati tegeliku protsessimuudatusega, mitte mujal toimunud seostamata nihkega.

### Jälgige etapipiiride mängimist

Nii nagu voo aja algus- ja lõpp-punktid võivad nihkuda (teema 2.4), võivad üksikud tsükliaja etapipiirid nihkuda viisil, mis meelitab konkreetse etapi numbrit ilma päris paranemiseta, näiteks märkides ülevaatuse „alanuks" hetkel, mil ülevaataja määratakse, mitte siis, kui ta tegelikult muudatust lugema hakkab. Auditeerige perioodiliselt etapipiiride instrumenteerimist selle dokumenteeritud määratluse vastu.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Jämedakoeline tsükliaeg (kaks või kolm etappi) | Lihtne instrumenteerida ja selgitada | Ei pruugi pudelikaela tegutsemiseks piisavalt täpselt kindlaks teha |
| Peenekoeline tsükliaeg (palju etappe, ooteaja ja aktiivse aja jaotus) | Täpne diagnoos, tegutsemiskõlblikud etapispetsiifilised sihid | Rohkem instrumenteerimisvaeva; rohkem numbreid hoida ja selgitada |
| Tsükliaja ülevaatus meeskondade kaupa | Kohandatud iga meeskonna tegeliku töövooga | Võib jätta märkamata ühise meeskondadevahelise pudelikaela, mis peidab end sarnaste kohalike numbrite taga |
| Meeskondadeülene koondatud tsükliaja ülevaatus | Paljastab ühised platvormitaseme pudelikaelad | Tähenduseks vaja meeskondades ühtlustatud etappide määratlusi |

Keskne pinge on **diagnostiline täpsus versus instrumenteerimise kulu**. Peenekoelisem tsükliaja jälgimine annab tegutsemiskõlblikuma diagnoosi, kuid maksab ehitamisel ja hooldamisel rohkem ning lisab numbreid, mida meeskond peab mõistma ja usaldama. Lahendage pinge, alustades jämedalt (kodeerimine, ülevaatus, juurutus) ja lisades peenemaid jaotusi, ooteaeg versus aktiivne aeg konkreetses etapis, alles siis, kui see etapp on kinnitatud tõelise korduva pudelikaelana, mis on lisainstrumenteerimist väärt.

## Küsimused meeskonnaga arutamiseks

1. **Kui täitmisaeg täna halveneks, kas oskaksime tunni jooksul öelda, milline konkreetne etapp selle eest vastutab, andmete, mitte arvamuse põhjal?** See on põhitest, kas teie tsükliaja instrumenteerimine täidab tegelikult oma diagnostilist eesmärki. Kui aus vastus on „ei", tasub see lünk sulgeda enne järgmist halvenemist.

2. **Kui suur osa meie valitseva pudelikaela etapi viivitusest on ooteaeg ja kui suur aktiivne aeg?** Enamik meeskondi eeldab enne kontrollimist, et piiranguks on aktiivne pingutus, kuigi tavaliselt on järjekord suurem kulu. Tõmmake oma aeglaseima etapi tegelik jaotus ja vaadake, kas eeldus peab paika.

3. **Kas mitmel meeskonnal on sama valitsev pudelikaela etapp, mis viitaks pigem platvormi- kui meeskonnataseme lahendusele?** Koondage oma tsükliaja andmed meeskondade üle ja otsige selgelt seda mustrit, enne kui eeldate, et iga meeskonna aeglusel on kohalik põhjus.

4. **Kas oleme seadnud etapispetsiifilised parendussihid või ainult ühe üldise täitmisaja sihi ilma juhiseta, kuhu keskenduda?** Ebamäärane siht jätab meeskonna arvama, kuhu vaeva panna; etapispetsiifiline mitte. Kontrollige praegusi eesmärke selle eristuse vastu.

5. **Kas mõni tsükliaja etapipiir meie instrumenteerimises on aja jooksul oma dokumenteeritud määratlusest kõrvale nihkunud?** Etapipiirid on avatud samale määratluslikule nihkele nagu voo aeg ise (teema 2.4). Auditeerige valim hiljutisi etapiülemineku sündmusi kirjaliku määratluse vastu.

6. **Kuidas avaldub ülevaatuskeskne kultuur võrreldes usalduskeskse kultuuriga meie tsükliaja andmetes teisiti?** Väga põhjaliku mitmeringilise ülevaatusega meeskonnal on pikem ülevaatusetapi aeg kui meeskonnal, mis usaldab ühe heakskiiduga liitmisi; arutage, kas praegune tasakaal peegeldab teadlikku valikut või läbimõtlemata vaikimisi seisu.

## Sektori vaade

**Idufirma.** Tsükliajas domineerib tavaliselt kodeerimisaeg, mitte ülevaatuse või juurutuse etapid, lihtsalt sellepärast, et protsessi on minimaalselt. Kui meeskond kasvab üle käputäie inseneride, hakake jälgima just ülevaatuse ooteaega, sest see on tavaliselt esimene etapp, mis aeglustub, kui rohkemate inimeste töö peab läbima vähemaid saadaolevaid ülevaatajaid.

**Väikeettevõte.** Versioonihaldusplatvormi põhianalüütika annab tavaliselt piisavalt etapitaseme ajastust (aeg esimese ülevaatuseni, aeg liitmiseni) ilma kohandatud instrumenteerimiseta. Keskenduge kõigepealt ülevaatusetapile, sest see on kõige levinum varajane pudelikael ja seda on kõige lihtsam parandada väikese protsessimuudatusega, nagu ülevaatajate rotatsioon.

**Suurettevõte.** Kümnete meeskondade ühised pudelikaelad on levinud ja nende leidmine on suure hoovaga: ainus ülekoormatud ühine CI-järjekord või kohustuslik keskne ülevaatusetapp võib vaikselt maksustada kogu organisatsiooni täitmisaega. Investeerige just meeskondadevahelisse tsükliaja koondamisse, et need ühised piirangud pinnale tuua, selle asemel et jätta iga meeskond eraldi diagnoosima.

**Valitsus.** Tsükliaja andmed on tugev konkreetne vahend protsessi moderniseerimise põhjendamiseks kahtlevatele osapooltele, sest „ülevaatuse ooteaeg on keskmiselt neli päeva, sest üks heakskiitja roll on pudelikael" on palju veenvam konkreetne investeerimisargument kui abstraktne väide „meie protsess on aeglane".

## Näited

**Ettevõte.** Pilvetaristu ettevõtte inseneriajuhtkond märkas, et täitmisaeg hiilis üles peaaegu igas meeskonnas korraga. Meeskondadevaheline tsükliaja koondamine näitas, et valitsev ja ühine põhjus oli ülevaatuse ooteaeg, mitte aktiivne ülevaatusaeg: väike tsentraliseeritud turbeülevaatuse meeskond oli muutunud pudelikaelaks, kui nende kinnitust vajavate meeskondade arv kasvas kiiremini kui meeskond ise. Laiema turbesertifikaadiga ülevaatajate kogumi laiendamine ja koolitamine, selle asemel et paluda üksikutel meeskondadel kuidagi kiiremini kodeerida või testida, lahendas ühise pudelikaela ja tõi täitmisaja kogu organisatsioonis ühe kvartali jooksul tagasi alla.

**Valitsus.** Osariigivalitsuse digiteenuste meeskond oli surve all täitmisaega vähendada ja reageeris esialgu, paludes inseneridel kiiremini töötada, mis on loomulik, kuid lõpuks kasutu instinkt. Tsükliaja lahutus näitas, et aktiivne kodeerimisaeg polnud aastaga peaaegu muutunud; peaaegu kogu halvenemine tuli kasvavast järjekorrast kohustuslikus arhitektuuriülevaatuse etapis, mis oli kaheksateist kuud varem vastavusmeetmena sisse viidud. Meeskond kujundas selle ülevaatuse madala riskiga muudatuste jaoks ümber kergemaks riskiastmeliseks protsessiks, vähendades oluliselt ülevaatuse ooteaega ja säilitades täieliku ülevaatuse ranguse tõeliselt kõrge riskiga muudatustele.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Tsükliaja lahutamise tasuvus on suunatud tõhus investeering: organisatsioon, mis teab täpselt, milline etapp on pudelikael, saab parandada just selle etapi, selle asemel et hajutada vaev õhukeselt üle kogu protsessi lootuses, et midagi aitab. Ülaltoodud turbeülevaatuse näide on tüüpiline: täpselt suunatud lahendus, ühe konkreetse pudelikaelaks muutunud ressursi laiendamine, lahendas organisatsiooniülese probleemi palju odavamalt, kui lai ja fookuseta „kiirendame tarnet" algatus oleks suutnud.

Omamise kogukulu on instrumenteerimise vaev etapitaseme ajatemplite usaldusväärseks püüdmiseks ja jooksev distsipliin etapipiiride perioodiliseks auditeerimiseks nihke suhtes. See kulu on seda väärt, sest alternatiiv, pudelikaelte äraarvamine ja vale etapi parandamine, raiskab aja jooksul palju rohkem insenerivaeva, kui instrumenteerimine ise maksab.

## Antimustrid ja lõksud

- **Täitmisaja halvenemisele reageerimine ilma tsükliaja diagnoosita:** viib sageli vale etapi parandamiseni.
- **Eeldus, et valitsev kulu on aktiivne pingutus, mitte ooteaeg:** tavaliselt vale; enamikus päris tarnetorujuhtmetes domineerib järjekord (teema 2.5).
- **Ühise meeskondadevahelise pudelikaela märkamata jätmine, kui tsükliaega vaadatakse ainult meeskondade kaupa:** jätab suure hoovaga platvormilahenduse avastamata.
- **Ebamäärase üldise täitmisaja sihi seadmine ilma etapispetsiifilise juhiseta:** jätab meeskonnad arvama, kuhu vaeva suunata.
- **Etapipiiri määratluslik nihe:** meelitab konkreetse etapi numbrit ilma päris paranemiseta.
- **Iga võimaliku peene etapi instrumenteerimine enne, kui ükski on kinnitatud tõelise pudelikaelana:** raiskab instrumenteerimisvaeva detailile, mis veel otsust ei toeta.

## Küpsusmudel

- **Tase 1, algatamine:** Tsükliaega ei lahutata üldse; meeskonnad arvavad pudelikaela ära, kui täitmisaeg halveneb.
- **Tase 2, arendamine:** Mõned meeskonnad jälgivad jämedat etapiajastust mitteametlikult, kuid järjepidevat instrumenteerimist ega meeskondadevahelist võrdlust pole.
- **Tase 3, standardimine:** Etapipiirid on organisatsiooniüleselt järjepidevalt instrumenteeritud, valitsevates pudelikaela etappides on ooteaeg aktiivsest ajast eraldatud.
- **Tase 4, haldamine:** Meeskondadevaheline tsükliaja koondamine toob aktiivselt esile ühised pudelikaelad; etapispetsiifilised parendussihid asendavad ebamäärased üldised täitmisaja eesmärgid.
- **Tase 5, orkestreerimine:** Tsükliaja andmed juhivad otse platvormiinvesteeringute prioriseerimist ja organisatsioon suudab näidata konkreetseid suunatud lahendusi, laiendatud ülevaatajate kogum, kiirem ühine torujuhe, mis parandasid korraga mõõdetavalt paljude meeskondade täitmisaega.

## Arutelu ideed

1. Mis on meie praegune valitsev pudelikaela etapp ja kui kindlad me selles vastuses oleme?
2. Kui suur osa selle etapi ajast on ooteaeg ja kui suur aktiivne aeg?
3. Kas mõnel meie meeskonnal on sama pudelikael, mis viitaks platvormitaseme lahendusele?
4. Millal me viimati seadsime etapispetsiifilise, mitte üldise tarne parendussihi?
5. Kas mõne etapipiiri määratlus meie tööriistades on kunagi dokumenteerimata muutunud?

## Peamised järeldused

- Tsükliaeg **lahutab voo aja** insenerietappideks, kodeerimine, ülevaatus, testimine, juurutus, ja on selle koondnumbri all olev diagnostiline kiht.
- Eraldage igas etapis **ooteaeg aktiivsest ajast**; järjekord domineerib tavaliselt aktiivse pingutuse üle (teema 2.5).
- Otsige **meeskondadevahelisi ühiseid pudelikaelu**, enne kui eeldate, et aeglustumine on meeskonnaspetsiifiline; ühine põhjus on sageli platvormiinvesteeringu võimalus.
- Seadke **etapispetsiifilised parendussihid**, mitte ebamäärased üldised eesmärgid, et meeskonnad teaksid täpselt, kuhu keskenduda.
- Etapipiirid on avatud samale **määratlusliku nihke** riskile nagu voo aeg ise; auditeerige neid perioodiliselt.
- Teema 2.7 annab aluseks oleva matemaatika, Little'i seaduse, miks pooleli olev töö ja tsükliaeg liiguvad koos.

## Viited ja lisalugemine

- *The Principles of Product Development Flow*, Donald G. Reinertsen (tsükliaja analüüsi aluseks olev järjekorrateooria ja partii suuruse arutlus).
- *Actionable Agile Metrics for Predictability*, Daniel S. Vacanti (tsükliaja ja voopõhine mõõtmine tarkvara tarneks).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (täitmisaeg ja selle seos tarnetulemuslikkusega).
- *The Goal*, Eliyahu M. Goldratt (piirangute teooria ning põhimõte leida ja parandada tegelik pudelikael, selle asemel et kõike optimeerida).
