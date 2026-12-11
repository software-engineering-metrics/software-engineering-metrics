# 1.1 Miks mõõta tarkvaratehnikat

## Ülevaade ja motivatsioon

Tarkvaratehnika allub mõõtmisele teisiti kui tootmine. Tehaseliin toodab ühesuguseid ühikuid, seega nende loendamine ütleb midagi tõelist. Tarkvaratöö annab ainulaadseid tulemeid pidevalt muutuvate nõuete juures, mistõttu naiivne loendus, commitid, read, suletud piletid, ei ütle tarnitud väärtuse kohta peaaegu midagi. Just see lõhe tarkvaratöö mõõtmise raskuse ja väga tegeliku vajaduse vahel teada, kas asjad lähevad hästi, on koht, kus kogu see raamat elab. See teema räägib selle lõhe ausast sulgemisest: mitte teeseldes, et tarkvaratöö on sama loendatav kui detailid, vaid olles täpne selles, mida mõõtmine insenerorganisatsiooni heaks teha suudab ja mida mitte.

Mõõtmine on olemas selleks, et vastata küsimustele, millele organisatsioon muidu kindlalt vastata ei saa: kas meie tarne kiireneb või aeglustub, kas kvaliteet paraneb või halveneb, kas insenerid põlevad läbi, kas see investeering tasub end ära. Mõõdikuteta vastab neile küsimustele see, kes ruumis kõige enesekindlamalt räägib, tavaliselt kõige kõrgema ametikohaga või veenvam inimene, ja see vastus on sageli vale. [Tarkvaratehnika](https://en.wikipedia.org/wiki/Software_engineering) meeskonnad, kes mõõtmise vahele jätavad, ei väldi oma tulemuslikkuse kohta otsuste tegemist. Nad teevad need otsused lihtsalt tunde, anekdootide ja värskusnihke, mitte tõendite põhjal.

Suurte meeskondade jaoks lakkab see olemast tore lisa ja muutub struktuurseks. Kuueliikmeline meeskond saab igapäevases vestluses jagada ühist arusaama sellest, kuidas läheb. Kuuesaja inimesega osakond, mis on laiali ajavööndite ja äriüksuste vahel, ei saa. Sellises mahus on ühine usaldatud arvude komplekt ainus praktiline asendus mitteametlikule teadlikkusele, mille väike meeskond saab tasuta. Ettevõtte juhtkond vajab mõõdikuid, et jaotada investeeringuid kümnete sama eelarve pärast võistlevate meeskondade vahel. Valitsuse insenerorganisatsioonid vajavad mõõdikuid, et näidata seadusandjatele ja avalikkusele, et eraldatud raha andis tegeliku võimekuse, mitte ainult tegevust. Mõlemas keskkonnas ei ole „nägime palju vaeva" tõend; kaitstav number on.

## Põhiprintsiibid

- **Mõõtke, et õppida, mitte et hinnata.** Insenerimõõdiku peamine eesmärk on otsust informeerida, mitte inimesele või meeskonnale hinnet panna.
- **Number, millega pole seotud otsust, on kaunistus.** Kui mõõdiku ükski näit ei muudaks seda, mida te järgmisena teete, ei kuulu see armatuurlauale.
- **Mõõtmine on vahend, mitte eesmärk.** Eesmärk on parem tarkvara, mille jätkusuutlik meeskond tarnib usaldusväärsemalt. Mõõdikud on olemas ainult selle eesmärgi teenimiseks.
- **Igal mõõdikul on hind.** Instrumenteerimine, ülevaatamise aeg ja teemas 1.2 käsitletud käitumise moonutamise risk maksavad kõik midagi. Mõõdik peab selle hinna tagasi teenima.
- **Vaikimine on samuti otsus.** Midagi mitte mõõta on tagajärgedega valik, mitte neutraalne vaikeväärtus.

## Soovitused

### Alustage otsusest, mitte armatuurlauast

Enne millegi instrumenteerimist nimetage otsus, mida mõõdik informeerib. „Tahame teada, kas meie uus juurutustorujuhe vähendas intsidentide sagedust" on otsuse kujuga küsimus; „jälgime kõike, mida tööriist eksportida suudab" ei ole. Otsusest tagurpidi liikumine hoiab mõõdikute komplekti väikese ja iga plaadi kaitstavana, kui keegi küsib, miks see olemas on. Kui te ei suuda nimetada otsust, mida mõõdik informeeriks, ärge seda veel ehitage. Teema 1.3 süveneb selle distsipliini tulemused-väljundi-ees versiooni.

### Eraldage diagnostiline kasutus hindavast kasutusest

Süsteemiprobleemi diagnoosimiseks kasutatav mõõdik (miks meie täitmisaeg hiilib üles) käitub hoopis teisiti kui sama mõõdik inimese või meeskonna hindamisel (kelle täitmisaeg on halvim). Esimene kutsub uurima ja parandama. Teine kutsub varjama ja mängima, sest nüüd on numbril mainet või raha puudutav tagajärg. Otsustage selgelt ja kirjalikult, kumba kasutust mõõdik teenib, ning ärge laske diagnostilisel mõõdikul kunagi libiseda hindavasse kasutusse, ilma et riski teadlikult uuesti kaalutaks. See eristus kordub läbi kogu raamatu ja on vormistatud teemas 1.4 kirjeldatud mõõdikute harta mitte-eesmärkide jaotises.

### Käsitlege mõõtmist hüpoteesina, mitte faktina

Mõõdik on asendus millelegi, millest te tegelikult hoolite, mitte asi ise. Juurutussagedus on tarnevõime asendus, mitte tarnevõime ise. Käsitlege iga mõõdikut pidevas proovis oleva hüpoteesina: kas see number jälgib endiselt asja, millest me hoolime, või on maailm edasi liikunud ja asenduse maha jätnud? Küsige seda kindla rütmiga, selle asemel et eeldada, et kaks aastat tagasi hästi valitud mõõdik on endiselt hästi valitud, eriti kui tööriistad, meeskonna struktuur või (vt 7. osa) töö olemus ise muutuvad.

### Tehke mõõtmise puudumine nähtavaks

Suurtes organisatsioonides pole riskantseim lünk halb mõõdik, vaid valdkond, mida keegi üldse ei mõõda, sest seda on raske instrumenteerida: arendaja kogemus, meeskondadevaheliste sõltuvuste hõõrdumine, institutsionaalse teadmise murenemine. Nimetage need lüngad oma mõõdikute hartas selgelt, selle asemel et lasta neil vaikimisi nähtamatuks jääda. Organisatsioon, mis teab, mida ta ei mõõda ja miks, on palju tugevamas seisus kui see, mis on vaikselt unustanud, et need valdkonnad olemas on.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Tugev instrumenteerimine, palju mõõdikuid | Lai nähtavus, vähem pimealasid | Armatuurlaua väsimus, suurem mängimispind, suuremad hoolduskulud |
| Minimaalsed, otsusepõhised mõõdikud | Fookus, väike üldkulu, iga mõõdik kaitstav | Risk märkamata jätta valitud komplekti väline tekkiv probleem |
| Mõõdikud ainult diagnoosimiseks | Soodustab ausat aruandlust ja uurimist | Juhtkond võib neid ikkagi mitteametlikult hindavalt kasutada |
| Üksikisiku hindamisega seotud mõõdikud | Tundub vastutav, juhtidele lihtne selgitada | Tugev mängimise ajend; kahjustab usaldust; mõõdab tavaliselt valet asja |

Keskne pinge on **katvus versus fookus** ning seda teravdab **diagnoos versus hinnang**. Liiga vähe mõõdikuid ja tekivad pimealad, mis tulevad ilmsiks alles kriisina; liiga palju ja keegi ei saa ühegi põhjal tegutseda, samal ajal kui iga hindava kaalu saanud mõõdik kutsub moonutama. Lahendage see, alustades minimaalselt ja otsusepõhiselt, lisades mõõdiku alles siis, kui konkreetne nimetatud otsus seda vajab, ning kaitstes teema 1.4 juhtimistöös selgelt ainult-diagnostilise kasutuse piiri, selle asemel et lasta sel vaikimisi mureneda.

## Küsimused meeskonnaga arutamiseks

1. **Millise otsuse käivitaks meie praeguse armatuurlaua iga mõõdiku hea näit ja millise halb näit?** Kui mõlemad näidud viivad sama tegevuseni või üldse mitte millegini, on mõõdik kaunistus. Käige armatuurlaud plaat plaadilt läbi ja sundige igaühe kohta ausat vastust. See harjutus poolitab paisunud armatuurlaua tavaliselt ühe istumisega, sest suurem osa laialivalgumisest koguneb mõõdikutest, mida keegi kunagi ei eemalda, mitte mõõdikutest, mis keegi lisas teadlikult siiani kehtival põhjusel.

2. **Milliseid meie mõõdikuid kasutatakse diagnostiliselt ja millised on vaikselt muutunud hindavaks?** Süsteemi piirangu mõistmiseks ehitatud mõõdik võib libiseda meeskondade või üksikisikute järjestamiseks, ilma et keegi oleks seda teadlikult otsustanud, sageli läbivaatuskoosolekul möödaminnes öeldud märkusest, millest saab harjumus. Kui see nihe on juhtunud, lakkab number olemast usaldusväärne, sest inimestel on nüüd põhjus see hea välja näha lasta, mitte täpne. Nimetage iga mõõdiku kavandatud kasutus kirjalikult ja kontrollige tegelikku praktikat selle vastu.

3. **Mida me ei mõõda, sest seda on raske instrumenteerida, ja mida see lünk meile maksab?** Ohtlikumad pimealad on need, mis armatuurlauale ei jõua just seetõttu, et vastu panevad lihtsale mõõtmisele: meeskondadevaheliste sõltuvuste hõõrdumine, institutsionaalse teadmise murenemine või haprate ajutiste lahenduste vaikne kuhjumine. Tooge nimekiri asjadest, mille pärast kõik eraviisiliselt muretsevad, kuid keegi ei jälgi, ja olge põhjuste osas ausad.

4. **Kui me selle mõõdiku homme kustutaksime, kes seda märkaks ja mida ta kaotaks?** Mõõdik, millest keegi ei tunneks puudust, ei informeeri ühtki otsust. See küsimus toob esile edevusplaadid, mis püsivad ainult inertsist. Suure organisatsiooni jaoks, kus on kümneid meeskonnaarmatuurlaudu, on selline kärpimisdistsipliin sama oluline kui uute mõõdikute lisamise distsipliin.

5. **Kui palju maksab iga meie armatuurlaua mõõdiku tootmine ja hooldamine tegelikult, sealhulgas instrumenteerimise inseneriaeg?** Mõõdikud ei ole tasuta. Torujuhtmed, armatuurlauad ja numbri arutamiseks kuluv ülevaatamisaeg kannavad kõik korduvat kulu, mida on lihtne alahinnata, sest see jaguneb paljude väikeste ülesannete vahel, mitte ühele nähtavale reale. Tooge oma tegelik instrumenteerimise ja hoolduse töömaht ning kaaluge seda küsimuse 1 otsustusväärtuse vastu.

6. **Kus on mõõtmisest saanud otsustusvõime asendus ja kus otsustusvõimest mõõtmise asendus?** Mõlemad rikkerežiimid on päris. Meeskond, kes annab iga otsuse armatuurlauale, kaotab kontekstitundliku otsustusvõime, mis püüab kinni selle, mida number ei näe; meeskond, kes ignoreerib olemasolevaid andmeid ruumi valjema hääle kasuks, kordab just seda probleemi, millega see teema algab. Eesmärk on mõõdikud, mis informeerivad otsustusvõimet, mitte ei asenda seda.

## Sektori vaade

**Idufirma.** Käputäie inseneridega on enamikku sellest, mille eest see teema hoiatab, nihet hindavasse kasutusse, pimealasid, armatuurlaua paisumist, lihtne vältida lihtsalt sellepärast, et kõik räägivad iga päev. Risk on vastupidine: mõõtmise täielik vahelejätmine, sest see tundub üldkuluna, mida meeskond ei saa endale lubada. Valige kaks või kolm otsuse kujuga küsimust (kas me tarnime piisavalt kiiresti, kas kvaliteet püsib) ja instrumenteerige ainult need.

**Väikeettevõte.** Ilma eraldi platvormi- või andmemeeskonnata toetuge sellele, mida olemasolevad tööriistad juba annavad, selle asemel et ehitada kohandatud instrumenteerimist. Maksevahendaja armatuurlaud, tugitööriista vastamismõõdikud ja teie CI pakkuja ehituste ajalugu katavad tavaliselt kõige olulisemad otsused. Pange vastu kiusatusele osta eraldi insenerianalüütika platvorm, enne kui olete tõestanud, et tegutsete selle ütlemise järgi.

**Suurettevõte.** Peamine risk on mõõdikud, mis juhtimiskihtides ülespoole liikudes nihkuvad vaikselt diagnostiliselt hindavale kasutusele, ja armatuurlauad, mis paisuvad kuhjumise teel, sest kärpimine pole kellegi töö. Juhtimine (teema 1.4) ei ole sellises mahus valikuline. Standardige määratlused äriüksuste üleselt ja ehitage mõõdikuprogrammi endasse korrapärane pensionile saatmise ülevaatus.

**Valitsus.** Mõõdikutel on siin sageli seadusest tulenev või eelarveline kaal, mis tõstab nii nende õigesti tegemise väärtust kui valesti tegemise hinda. Seadusandjale või järelevalveorganile esitatav number vajab dokumenteeritud metoodikat, aruandeperioodide üleselt stabiilset määratlust ja ausust oma piirangute suhtes. Käsitlege „me ei mõõda seda praegu" kui vastust, mida võib olla vaja kaitsta, mitte kui eraviisilist puudust, mida varjata.

## Näited

**Ettevõte.** Ülemaailmse kindlustusfirma insenerorganisatsioon oli kasvanud üle kuuekümne scrum-meeskonnani, igaühel oma mitteametlik armatuurlaud, ühtki teisega võrreldamatu. Juhtkond ei suutnud vastata põhiküsimusele: milline meie kümnest strateegilisest platvormiinvesteeringust tegelikult tarnib tarkvara kiiremini. Lahendus ei olnud rohkem mõõdikuid, vaid vähem ja paremaid: organisatsioon määratles ühise otsusepõhise DORA mõõdikute tuuma (teema 2.10), mida arvutati igal pool ühtemoodi samadest torujuhtme andmetest, saatis nelikümmend meeskonnapõhist armatuurlauda pensionile ja suutis kahe kvartali jooksul lõpuks võrrelda investeerimisvaldkondi ühisel alusel.

**Valitsus.** Riikliku maksuameti digiteenuste meeskonnalt palus järelevalvekomisjon näidata mitmeaastase moderniseerimisprogrammi tasuvust. Meeskonna olemasolevad mõõdikud olid täielikult sisemised ja tegevuspõhised: lõpetatud story pointid, suletud sprindid. Ükski ei vastanud komisjoni tegelikule küsimusele. Meeskond ehitas selle asemel väikese komplekti tulemusmõõdikuid, kodaniku deklareerimisprobleemi lahendamise mediaanaeg, digikanali kasutuselevõtu määr ja uue süsteemi läbilipsanud defektide määr, ning esitas neid kord kvartalis dokumenteeritud metoodikaga. Komisjoni küsimused nihkusid „tõestage, et te töötate" asemel küsimusele „kuidas seda järgmises ametis korrata", mis ongi tulemus, mida hästi valitud mõõdikute komplekt peaks andma.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Teadliku mõõtmise tasuvus on otsuste kvaliteet. Organisatsioon, mis suudab tõenditega öelda „meie täitmisaeg paranes pärast platvormiinvesteeringut 30%", saab seda investeeringut kaitsta, korrata toiminut ja lõpetada mittetoiminu. Anekdootidele toetuv organisatsioon ei saa ühtki neist kindlalt teha ja vaidleb samu argumente iga eelarvetsükliga uuesti, sest keegi ei saa näidata numbrit, mida mõlemad pooled usaldavad.

Mõõtmise hind ei ole armatuurlaud. See on pidev distsipliin: instrumenteerimine, määratluste hooldus ja selle teema soovitatud perioodiline kärpimine. See omamise kogukulu on päris, kuid tagasihoidlik võrreldes alternatiivi hinnaga, milleks on suur organisatsioon, mis teeb mitme miljoni dollarilisi tehnoloogiaotsuseid selle põhjal, kes ruumis kõige veenvamalt vaidles. Mõõdikuprogrammi tasuvus ei ole mõõdikud ise; need on tänu neile paremini tehtud otsused.

## Antimustrid ja lõksud

- **Kõige tööriista eksporditava mõõtmine:** muudab armatuurlaua müraks ja kutsub tohutul pinnal mängima ilma vastava otsustusväärtuseta.
- **Mõõdikud ilma nimetatud otsuseta:** kaunistus, mis nõuab hooldustööd ega ütle kellelegi midagi tegutsemiskõlblikku.
- **Vaikne nihe diagnostiliselt hindavale kasutusele:** kiireim viis hävitada usaldus numbri vastu.
- **Mõõdiku käsitlemine faktina, mitte hüpoteesina:** kaks aastat tagasi õige asendus võib täna olla vale, ja keegi ei kontrolli.
- **Halva numbri puudumise segiajamine hea numbri olemasoluga:** mõõdik, mida te kunagi ei vaata, ei saa öelda, et midagi on valesti.
- **Mõõtmisvõime ehitamine enne, kui otsustatud, mida otsustada:** küsimust otsiv instrumenteerimine raiskab päris inseneriaega.

## Küpsusmudel

- **Tase 1, algatamine:** Mõõdikud, kui neid üldse on, on juhuslikud, igaühe isiklikud, ja keegi ei oska öelda, millist otsust ükski neist informeerib.
- **Tase 2, arendamine:** Mõnel meeskonnal on põhiline mõõdikute komplekt, enamasti kopeeritud raamistikust või tööriista vaikeväärtustest, ilma selge seoseta otsusega.
- **Tase 3, standardimine:** Igal jälgitaval mõõdikul on dokumenteeritud eesmärk ja selge diagnostilise ja hindava liigitus, mida rakendatakse organisatsioonis järjepidevalt.
- **Tase 4, haldamine:** Mõõdikuid vaadatakse kindla rütmiga üle nende informeeritavate otsuste vastu; oma kohta mitte enam teenivad mõõdikud saadetakse pensionile ning kogu komplekti mõõdetakse nii väärtuse kui kulu järgi.
- **Tase 5, orkestreerimine:** Mõõtmine on elav võimekus: organisatsioon tuvastab korrapäraselt oma pimealad, kontrollib, kas asendused jälgivad endiselt tegelikkust, ja käsitleb mõõdikuprogrammi ennast parandatavana, mitte ainult hooldatavana.

## Arutelu ideed

1. Millise meie armatuurlaua mõõdiku alleshoidmist oleks meil täna kõige raskem põhjendada?
2. Millise otsuse oleme viimases kvartalis teinud mõõdiku, mitte arvamuse põhjal?
3. Kus meie organisatsioonis on diagnostiline mõõdik vaikselt muutunud hindavaks?
4. Mida me kardame mõõta ja miks?
5. Kui meie mõõdikuprogramm homme kaoks, millised otsused läheksid halvemaks?

## Peamised järeldused

- Mõõtmine on olemas **otsuste** teenimiseks, mitte iseenda pärast; mõõdik, millel pole seotud otsust, on kaunistus.
- Hoidke **diagnostiline** kasutus **hindavast** kasutusest eraldi, kirjalikult, ja jälgige vaikset nihet nende vahel.
- Käsitlege iga mõõdikut **hüpoteesina** selle kohta, mida ta kujutab, mitte kindla faktina, ja vaadake see hüpotees rütmiliselt üle.
- Vaikimine, otsus midagi mitte mõõta, on ise tagajärgedega otsus; tehke pimealad nähtavaks, selle asemel et lasta neil vaikimisi nähtamatuks jääda.
- Mõõdikuprogrammi kogukulu on päris; kaaluge seda selgelt iga mõõdiku antava otsustusväärtuse vastu.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (tulemuspõhise insenerimõõtmise uurimuslik alus).
- *How to Measure Anything*, Douglas W. Hubbard (üldraamistik mõõtmatuna näivate asjade kvantifitseerimiseks).
- *Measuring and Managing Performance in Organizations*, Robert D. Austin (alusanalüüs düsfunktsioonist, mida mõõtmine võib organisatsiooni tuua).
- *Thinking, Fast and Slow*, Daniel Kahneman (kognitiivsed nihked, mis teevad abistamata otsustusvõimest mõõtmise ebausaldusväärse asenduse).
- Google'i DevOps Research and Assessment (DORA) programm, [dora.dev](https://dora.dev/) (käimasolev State of DevOps uuring, millele see raamat läbivalt toetub).
