# 1.3 Tulemused väljundi ees: mida mõõta

## Ülevaade ja motivatsioon

Iga insenerimõõdik kuulub ühte kolmest kategooriast ja nende segiajamine on selle raamatu sageduselt teine rikkerežiim [Goodharti seaduse](https://en.wikipedia.org/wiki/Goodhart%27s_law) täieliku eiramise järel. **Sisendmõõdik** mõõdab kulutatud pingutust: inseneritunnid, kasutusele võetud raha, lubatud story pointid. **Väljundmõõdik** mõõdab, mida süsteem tootis: tarnitud funktsioonid, liidetud pull requestid, suletud piletid. **Tulemusmõõdik** mõõdab muutust, mis tegelikult luges: säilitatud käive, välditud intsidendid, kasutajale säästetud aeg. Meeskonnad kalduvad sisendite ja väljundite poole, sest neid on lihtne loendada ja need on täielikult meeskonna kontrolli all. Väärtus elab peaaegu alati tulemustes, mis ilmuvad aeglasemalt, on mõõtmisel mürarikkamad ja mida on raskem omistada ühegi meeskonna tööle.

See teema räägib sellele tõmbele teadlikust vastupanust. Ainult sisenditest ja väljunditest ehitatud armatuurlaud võib näida muljetavaldavalt hõivatud, tootmata üldse tegelikku väärtust: meeskond võib tarnida kümneid funktsioone, mida keegi ei kasuta, sulgeda sadu pileteid, mis nädal hiljem uuesti avanevad, või tabada iga story pointi hinnangu, samal ajal kui toote tegelikud tulemused, kliendihoid, rahulolu, käive, püsivad paigal või langevad. Ükski sellest hõivatusest ei paista väljundipõhisel armatuurlaual probleemina, sest väljundipõhised armatuurlauad pole ehitatud seda nägema.

Ettevõtte ja valitsuse mahus määrab see eristus, kas juhtkond suudab vahet teha produktiivsel ja lihtsalt aktiivsel meeskonnal. Divisjon võib aastaid näidata suurepäraseid väljundnumbreid, tarnitud funktsioonid, suletud sprindid, samal ajal kui tulemus, millest rahastaja või seadusandja tegelikult hoolib, säilitatud käive, kodanike lühemad ooteajad, murenevad vaikselt all. „Me tarnisime tegevuskava" ei ole sama väide kui „tegevuskava tegi asjad paremaks", ja ainult tulemustele kaalutud mõõdikute komplekt suudab neid eristada.

## Põhiprintsiibid

- **Sisendid ja väljundid on asendused; tulemused on asi ise.** Kaaluge oma mõõdikute komplekt tulemuste poole seal, kus nendeni ulatute.
- **Mõõtmise lihtsus ei ole põhjus midagi mõõta.** Kõige lihtsamini loendatavad asjad on tavaliselt sisendid ja väljundid, mitte sellepärast, et need oleksid kõige olulisemad, vaid sest neid on mehaaniliselt lihtne püüda.
- **Omistamine muutub tulemuste poole liikudes raskemaks.** Aktsepteerige see kompromiss teadlikult, selle asemel et taanduda väljunditesse, sest tulemusi on raskem omistada.
- **Meeskond saab kontrollida oma sisendeid ja väljundeid, kuid tulemusi ainult mõjutada.** Kujundage vastutus vastavalt: pange meeskonnad vastutama selle eest, mida nad tegelikult kontrollivad, ja jälgige tulemusi ühiste, meeskondadeüleste signaalidena.
- **Üks põhjatäht-tulemus väikese vedurite komplektiga on parem kui sein väljundplaate.** Katvus peaks tulema struktuurist, mitte pelgast armatuurlaua mahust.

## Soovitused

### Liigitage iga mõõdik enne kasutuselevõttu

Küsige iga kandidaatmõõdiku puhul, millisesse kolmest kategooriast see kuulub. „Nädalas liidetud pull requestid" on väljund. „Nende liidetud pull requestide osakaal, mis põhjustasid nädala jooksul tootmisintsidendi" on lähemal tulemusele, sest mõõdab mahu asemel tagajärge. See liigitus võtab kolmkümmend sekundit ja peaks olema kohustuslik enne, kui mõõdik lisatakse meeskonna või organisatsiooni armatuurlauale, sest see on kiireim viis tabada armatuurlauda, mis täitub vaikselt lihtsalt loendatavate väljunditega, arvates, et mõõdab väärtust.

### Ehitage mõõdikupuu ühe tulemuse alla

Ärge jälgige lamedat nimekirja. Paigutage mõõdikud **mõõdikupuuks** (mõnikord nimetatakse KPI-puuks): tipus tulemusmõõdik, mis jaguneb seda põhjuslikult või matemaatiliselt toitvateks veduriteks, kuni operatiivsete väljund- ja sisendmõõtudeni, mida üksikud meeskonnad tegelikult omavad. Kui tipptulemus liigub, ütleb puu, millist madalama taseme vedurit uurida, muutes „number on all" kujule „see konkreetne torujuhtme samm on põhjus". Nimetage tipus üks **põhjatäht-mõõdik** seal, kus teie valdkond seda võimaldab: mõõt, mis püüab kõige paremini tarnitud väärtust, platvormimeeskonna jaoks juurutussagedus koos muudatuste ebaõnnestumise määraga või tootemeeskonna jaoks põhifunktsiooni nädalane aktiivne kasutus.

### Kaaluge tulemusi ülevaatustel, mitte ainult armatuurlaual

Mõõdikupuu on ainult nii hea, kui seda tegelikult kasutatakse. Sprindi ülevaatustel, kvartaliäri ülevaatustel ja juhtkonna uuendustes alustage tulemustaseme numbrist ja kasutage selle all olevaid väljund- ja sisendmõõdikuid ainult liikumise selgitamiseks, mitte selle asendamiseks. Meeskond, kes teatab „selles sprindis sulgesime 40 piletit" ilma tulemuskontekstita, ei ole teile öelnud midagi selle kohta, kas töö luges; meeskond, kes teatab „läbilipsanud defektid vähenesid 30% ja siin on selle taga olnud testimisinvesteering", on öelnud midagi tõelist.

### Aktsepteerige tulemusmõõdikute aeglasemat tagasisidet ja paaritage need kiiremate juhtindikaatoritega

Tulemusmõõdikud on sageli hilinevad: need kinnitavad tulemuse, kui on möödunud piisavalt aega kindel olla. See hilinemine on tegelik kulu, sest lükkab õppimist edasi. Paaritage iga tulemusmõõdik vähemalt ühe juhtindikaatoriga, mõõdikuga, mis liigub varem ja ennustab tulemust, et meeskond saaks tüürida enne, kui aeglane ja autoriteetne number lõpuks saabub. Juurutussagedus on tarnetulemuste juhtindikaator; tõusev defektide läbilipsamise trend on tulevase töökindlustulemuse juhtindikaator. Kasutage juhtindikaatoreid varajaseks tegutsemiseks ja hilinevaid tulemusmõõdikuid kinnitamaks, et teil oli õigus.

## Kompromissid: poolt ja vastu

| Kategooria | Poolt | Vastu |
| --- | --- | --- |
| Sisendmõõdikud | Täielikult meeskonna kontrollis, lihtne loendada | Nõrgim seos tegeliku väärtusega; mahu abil lihtne mängida |
| Väljundmõõdikud | Lihtne loendada, selge omandus, kiire tagasiside | Premeerib tegevust mõju ees; võib tõusta, samal ajal kui väärtus langeb |
| Tulemusmõõdikud | Kajastavad otse olulist; raske odavalt mängida | Aeglased, mürarikkad ja raske omistada üksikule meeskonnale |
| Mõõdikupuu struktuur | Seob igapäevatöö strateegilise väärtusega; aitab diagnoosida | Nõuab tõelist analüütilist tööd õigeks ehitamiseks ja hoidmiseks |

Keskne pinge on **kontrollitavus versus väärtus**. Sisendid ja väljundid on täielikult meeskonna kontrollis, mis teeb nendega meeskondade vastutuselevõtu ahvatlevaks; tulemused kannavad väärtust, kuid on iga üksiku meeskonna mõju all vaid osaliselt, sest ka hea funktsioon võib ebaõnnestuda täiesti inseneriväliste põhjuste tõttu. Lahendage see, pannes meeskonnad vastutama täielikult kontrollitavate sisendite ja väljundite eest ning jälgides tulemusi ühiste signaalidena, mida omab koos kogu organisatsioon, ühendatuna selge mõõdikupuu kaudu, mitte jättes „me tegime töö" ja „kas see aitas" vahele selgitamata lünka.

## Küsimused meeskonnaga arutamiseks

1. **Kas iga meie praeguse armatuurlaua mõõdik on sisend, väljund või tulemus ja kas nende kolme tasakaal räägib ausa loo?** Enamik ausalt auditeeritud armatuurlaudu osutub peaaegu täielikult sisenditeks ja väljunditeks, sest need on tööriistade vaikearuanne. Liigitage iga plaat ja loendage jaotus; armatuurlaud ilma ühegi tulemusplaadita mõõdab tegevust ja esitleb seda tulemuslikkusena.

2. **Mis on meie üks põhjatäht-tulemusmõõdik ja kas saame selle mõõdikupuu kaudu jälgida millegi juurde, mida iga meeskond tegelikult omab?** Selle ühendava struktuurita ei anna liikuv tippnumber mingit vihjet, kust otsida, ja meeskonnad ei näe, kuidas nende igapäevased väljundmõõdikud millegi olulisega seostuvad. Tooge oma praegune tippmõõdik, kui teil on, ja proovige puud kohapeal ehitada.

3. **Kus paneme meeskonna vastutama tulemuse eest, mida ta saab ainult mõjutada, mitte kontrollida?** See on tavaline pahameele ja vaikse mängimise allikas, sest meeskonnal, keda karistatakse tema kontrolli välistest teguritest kujundatud tulemuse eest, on kõik ajendid end kaitsta, mitte parandada tegelikku süsteemi. Tuvastage need vastuolud ja kas kohandage vastutust või lisage puuduvad hoovad.

4. **Milline juhtindikaator on meil igaühele hilinevatest tulemusmõõdikutest ja kui kaugele ette see neid ennustab?** Puhtalt hilinev mõõdikute komplekt tähendab, et saate vea teada alles siis, kui kurssi on odavalt muuta juba hilja. Tooge tulemusmõõdikud ja kontrollige, kas igaühele on olemas tõeline juhtindikaator või lendate aruandeperioodide vahel pimesi.

5. **Kui palju sellest, mida ülevaatustel ja retrospektiivides tähistame, on väljund („tarnisime X") võrreldes tulemusega („X muutis Y paremaks")?** Keel, millega meeskonnad tööd tähistavad, kujundab aja jooksul seda, mille poole nad optimeerivad, sageli rohkem kui armatuurlaud. Kuulake ühe sprindi jooksul oma ülevaatuskoosolekuid ja loendage jaotus ausalt.

6. **Kui meie ülemised väljundmõõdikud üleöö kahekordistuksid, kas tulemusmõõdikud paraneksid tingimata või võiksid halveneda?** See mõtteeksperiment paljastab väljundmõõdikud, mis on tulemustest, mida nad pidid teenima, lahti haakunud või isegi nende vastu pöördunud, näiteks funktsioonide maht, mis kasvatab hoolduskoormust kiiremini kui kasutuselevõttu.

## Sektori vaade

**Idufirma.** Valige üks tulemus, tavaliselt asendus sellele, kas kliendid saavad endiselt väärtust, näiteks nädalane kliendihoid või aktiveerimine, ja käsitlege seda esimesest päevast põhjatähena. Pange vastu tõmbele väljundi edevusmõõdikute poole, näiteks kumulatiivne funktsioonide arv, mida on investoritele ahvatlev esitada, kuid mis ei ütle midagi selle kohta, kas toode kellegi jaoks tegelikult toimib.

**Väikeettevõte.** Teie olemasolevad tööriistad, kassasüsteem, tugikeskus, analüütika, annavad tavaliselt juba tulemuslähedase numbri, kordusostu määra, piletite uuesti avamise määra. Kasutage neid, selle asemel et ehitada kohandatud tulemuste instrumenteerimist, mida teil pole suutlikkust hooldada, ja pange vastu kiusatusele langeda tagasi toorestele tegevusloendustele lihtsalt sellepärast, et need on vaikevaade.

**Suurettevõte.** Valitsev rikkerežiim on meeskondade portfell, millest igaüks optimeerib kohalikke väljundmõõdikuid, mis ei liitu ühekski sidusaks organisatsiooniliseks tulemuseks. Ehitage mõõdikupuu teadlikult, standardige tulemusmääratlused äriüksuste üleselt ja nõudke, et iga suur algatus sõnastaks oma tulemushüpoteesi enne rahastamist, mitte ainult väljundiplaani.

**Valitsus.** Järelevalveorganid ja avalikkus tunnevad üha paremini vahet „tööde kirjeldus on täidetud" ja „tulemus paranes" vahel, ning ainult väljunditele toetuv aruanne kutsub just sellise tähelepanu. Määratlege edu kodanikule suunatud tulemusena (ooteaeg, veamäär, rahulolu) seal, kus see on õiguslikult ja praktiliselt võimalik, ja olge selge, kui saadaval on ainult väljundmõõdik ja miks.

## Näited

**Ettevõte.** Logistikafirma insenerdivisjon teatas kaks aastat järjest kasvavat „kvartalis tarnitud funktsioonide" arvu, samal ajal kui ettevõtte põhiline kliendirahulolu hinne vaikselt lamenes. Uus insenerijuht ehitas mõõdikupuu, mille juur oli õigeaegse kohaletoimetamise määr, tegelik ärituemus, mis jagunes jaotuskeskuses viibimise aja ja viimase miili õnnestumise kaudu meeskonnataseme inseneriväljunditeni. Ühe aruandetsükli jooksul sai selgeks, et mitu suure väljundiga meeskonda tarnisid funktsioone valdkondades, millel ei olnud põhjatäht-mõõdikule mõõdetavat mõju, ja investeering nihkus vedurite poole, mida puu näitas tegelikult olulised olevat.

**Valitsus.** Riikliku tervishoiuteenistuse digimeeskond oli mitmeaastase patsiendiandmete moderniseerimise programmi kohta teatanud „tööde kirjelduse järgi tarnitud moodulid". Järelevalvekomisjon küsis teise küsimuse: kas arstid kulutasid vähem aega administratiivsele andmesisestusele. Meeskond lisas tagantjärele tulemusmõõdiku, administratiivse aja mediaanminutid patsiendikohtumise kohta, ja leidis, et varased moodulid olid tegelikult seda aega töövoo hõõrdumise tõttu pikendanud, kuigi iga tarneverstapost oli täidetud. Hilisemad moodulid kujundati ümber otse tulemusmõõdiku järgi ning programmi avalik aruandlus nihkus tarnekontrollnimekirjalt enne-ja-pärast tulemusvõrdlusele.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Tulemustele kaalumise tasuvus on välditud raiskamine: organisatsioon, mis näeb peaaegu reaalajas, et väljundivoog ei liiguta ühtki tulemust, saab investeeringu ümber suunata enne, kui terve eelarvetsükkel on kulunud selle valusal moel teadasaamiseks. Suurte insenerorganisatsioonide valitsev varjatud kulu ei ole alarahastamine, vaid hästi tehtud töö, mida poleks kunagi tohtinud rahastada, sest see ei olnud seotud ühegi tegeliku tulemusega, ja ainult väljunditega armatuurlaud ei suuda seda lahtiühendatust üldse näha.

Tulemuste mõõtmise omamise kogukulu on suurem kui väljundite mõõtmisel, sest tulemusi on tõesti raskem määratleda, omistada ja instrumenteerida, ning päris mõõdikupuu ehitamine nõuab teadlikku analüütilist pingutust, mitte tööriista vaikeekspordi vastuvõtmist. See kulu tasub end ära igal vähemalt tagasihoidliku suurusega algatusel, sest alternatiiv, tagantjärele avastamine, et aasta enesekindlalt raporteeritud väljundit ei andnud tegelikku väärtust, maksab palju rohkem kui eelanalüüs.

## Antimustrid ja lõksud

- **Ainult väljundplaatidest koosnev armatuurlaud:** mõõdab tegevust ja esitleb seda tulemuslikkusena.
- **Meeskonna täielik vastutuselevõtt tulemuse eest, mida ta ei kontrolli:** sünnitab pahameelt ja kutsub mängima, et kaitsta end ebaõiglase süüdistuse eest.
- **Hilineva tulemuse jaoks juhtindikaatori puudumine:** meeskond saab oma vea teada alles siis, kui parandamine on liiga kallis.
- **Ülevaatustel väljundikeele tähistamine, väites väärtustada tulemusi:** väljakuulutatud prioriteet ja elatud ajend lahknevad ning elatud ajend võidab.
- **Lame mõõdikute nimekiri ilma puustruktuurita:** liikuv tippnumber ei anna vihjet, kust otsida.
- **Tulemuste mõõtmise pidamine liiga raskeks proovida:** viib organisatsiooni jäädavalt tagasi lihtsalt loendatavate sisendite ja väljundite juurde.

## Küpsusmudel

- **Tase 1, algatamine:** Mõõdikud on peaaegu täielikult sisendid ja väljundid; keegi ei oska nimetada organisatsiooni tulemusmõõdikuid ega tõmmata nendeni joont.
- **Tase 2, arendamine:** Mõned meeskonnad on mitteametlikult tulemusmõõdikud tuvastanud, kuid ühist mõõdikupuud ega järjepidevaid juhtindikaatoreid pole.
- **Tase 3, standardimine:** Dokumenteeritud mõõdikupuu ühendab ühise põhjatäht-tulemuse meeskondade omatud väljunditeni ja seda rakendatakse organisatsioonis järjepidevalt.
- **Tase 4, haldamine:** Nii juht- kui hilinevaid indikaatoreid jälgitakse ja vaadatakse koos üle; meeskonnad vastutavad ainult selle eest, mida kontrollivad, ja tulemuste mõõtmist rahastatakse aktiivselt.
- **Tase 5, orkestreerimine:** Tulemuste mõõtmine on otse lõimitud rahastamis- ja prioriseerimisotsustesse; organisatsioon suunab investeeringu suure väljundi ja väikese tulemusega töölt eemale enne täieliku eelarvetsükli möödumist.

## Arutelu ideed

1. Nimetage meie organisatsiooni üks olulisim tulemusmõõdik. Kas kõik on sellega nõus?
2. Mis on meie suurim praegune investeering väljundisse, mida me ei suuda veel ühegi tulemuseni jälgida?
3. Kus karistab meie vastutusstruktuur meeskonda tulemuse eest, mida ta ei saa kontrollida?
4. Kuidas näeks meie armatuurlaud välja, kui kustutaksime kõik puhtalt väljundiplaadid?
5. Kui kaua võtab praegu teadasaamine, kas tarnitud funktsioon tegelikult aitas?

## Peamised järeldused

- Liigitage iga mõõdik **sisendiks, väljundiks või tulemuseks** ja kaaluge komplekt teadlikult tulemuste poole.
- Ehitage **mõõdikupuu** ühe **põhjatäht-mõõdiku** alla, et liikuv tippnumber viitaks põhjusele.
- Pange meeskonnad vastutama selle eest, mida nad **kontrollivad** (sisendid, väljundid); jälgige tulemusi ühiste signaalidena, mida kogu organisatsioon koos mõjutab.
- Paaritage iga hilinev **tulemusmõõdik** kiirema **juhtindikaatoriga**, et saaksite tüürida enne, kui aeglane number kinnitab, et te eksisite.
- Ainult väljunditel põhinev armatuurlaud mõõdab tegevust ja nimetab seda tulemuslikkuseks; käsitlege seda hoiatusmärgina, mitte lohutusena.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (tulemuspõhine tarne mõõtmine).
- *Lean Analytics*, Alistair Croll ja Benjamin Yoskovitz (Üks Mõõdik, Mis Loeb, ning sisendi, väljundi ja tulemuse eristus idufirma kontekstis).
- *Measure What Matters*, John Doerr (tulemustele suunatud eesmärkide seadmine ja OKR-raamistiku rõhk tulemustele tegevuse ees).
- *The Lean Startup*, Eric Ries (tegutsemiskõlblikud versus edevusmõõdikud ja tulemuste valideerimine).
- *Key Performance Indicators*, David Parmenter (KPI- ehk mõõdikupuu struktuuri ehitamine põhjatähemõõdu alla).
