# 3.1 SPACE raamistik

## Ülevaade ja motivatsioon

[SPACE raamistik](https://queue.acm.org/detail.cfm?id=3454124), mille avaldasid 2021. aastal teadlased Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck ja Jenna Butler, ehitati vastama konkreetsele probleemile: ühe numbriga [arendaja tootlikkuse](https://en.wikipedia.org/wiki/Productivity) mõõdikuid, koodiridu, commit'ide arvu, story pointe, mängitakse triviaalselt ja need eksitavad korrapäraselt. SPACE soovitab mõõta selle asemel viit mõõdet: **rahulolu ja heaolu**, **tulemuslikkus**, **tegevus**, **suhtlus ja koostöö** ning **tõhusus ja voog**. Ükski täht pole mõeldud üksi seisma; raamistiku tegelik panus on distsipliin hoida kõiki viit korraga silme ees, et meeskond ei saaks ühel teljel tootlik näida, kahjustades vaikselt teist.

See on oluline, sest arendaja tootlikkus pole üks asi. Meeskond võib olla väga aktiivne (palju commit'e, palju pull requeste), kuid töötada halvasti (töö ei liiguta olulisi tulemusi). Meeskond võib lühiajaliselt hästi toimida, samal ajal kui rahulolu kokku variseb, mis on juhtindikaator kaadrivoolavusele ja kvaliteedi kokkuvarisemisele, mis avaldub kuid hiljem. SPACE taipamine, mis toetub otse selle raamatu teemadele 1.2 ja 1.3, on, et ükskõik millist neist mõõtmetest, kui seda eraldi sihina taga ajada, mängitakse teiste arvelt, ning raamistik on olemas just selle kompromissi nähtavaks tegemiseks enne, kui see teeb tegelikku kahju.

Suurte meeskondade jaoks annab SPACE juhtkonnale ühise sõnavara vestluseks, mis muidu vaikimisi koondub selle mõõtme juurde, mida on lihtsaim mõõta, peaaegu alati tegevuse juurde. Paljude meeskondade tootlikkust võrdlevad ettevõtted vajavad raamistikku, mis peab vastu tõmbele commit'e loendada; konkurentsivõimelisel tööturul värbamis- ja hoidmissurve all valitsusorganisatsioonid vajavad rahulolu ja heaolu andmeid sama tõsiselt kui tarneandmeid, sest kogenud inseneri kaotamine läbipõlemise tõttu maksab palju rohkem, kui ükski sprindi väljund kunagi säästis.

## Põhiprintsiibid

- **Ükski SPACE mõõde pole eraldivõetuna usaldusväärne.** Raamistiku väärtus tuleb just mitme koos mõõtmisest.
- **Vähemalt üks mõõdik vähemalt kolmest mõõtmest, segades subjektiivseid ja objektiivseid allikaid, on tasakaalustatud pildi miinimum.** Ühest mõõtmest või ühest andmetüübist võetud mõõdikukomplekt ei kasuta tegelikult SPACE-i.
- **Tegevus on mõõde, mis on eraldi asendajana kõige altim väärkasutusele.** Seda on lihtsaim mõõta ja see esindab iseenesest tegelikku väärtust kõige vähem.
- **Meeskonna ja individuaaltaseme mõõtmine vajavad erinevat käsitlust.** SPACE kavandati peamiselt meeskonna ja süsteemitaseme taipamiseks, mitte individuaalseteks tulemuskaartideks.
- **Viis mõõdet mõjutavad üksteist.** Muudatus, mis parandab üht, võib halvendada teist, ja raamistik on olemas selle kompromissi tabamiseks.

## Soovitused

### Ehitage mõõdikukomplekt vähemalt kolmest mõõtmest, enne kui seda usaldate

Ärge võtke SPACE-i kasutusele, valides ühe lemmikmõõtme, tavaliselt tegevuse või tulemuslikkuse, ja kuulutades asja tehtuks. Valige teadlikult vähemalt üks mõõdik vähemalt kolmest viiest mõõtmest, segades objektiivset instrumenteerimist (teema 1.5) subjektiivsete küsitlusandmetega (teema 3.7), enne kui esitate mis tahes järelduse meeskonna tootlikkuse kohta. See minimaalne koosseis ongi see, mis hoiab SPACE-i kokku varisemast tagasi ühe asendaja probleemiks, mille lahendamiseks see kavandati.

### Käsitlege tegevusmõõdikuid kontekstina, mitte kunagi pealkirjana

Commit'ide arv, koodiread ja pull requestide arv on õigustatud SPACE tegevusmõõtme andmed, kuid need ei tohiks kunagi olla peamine ega ainus mõõdik meeskonna tootlikkuse kohta. Kasutage tegevusandmeid teiste mõõtmete konteksti andmiseks, näiteks märgates, et tegevuse langus langes kokku rahulolu tõusuga, sest meeskonnal oli lõpuks ruumi tehnilist võlga vähendada, mitte iseseisva kohtuotsusena. Teema 3.4 käsitleb selle mõõtme konkreetseid riske põhjalikult.

### Rakendage SPACE-i meeskonna ja süsteemi tasandil, mitte individuaaltasandil

SPACE algne uurimus ja hilisem valdkondlik omaksvõtt käsitlevad raamistikku mõlemad läätsena meeskonna ja organisatsiooni tootlikkuse mõistmiseks, mitte individuaalse tulemuslikkuse tulemuskaardina. SPACE mõõtmete, eriti tegevuse mõõtme, rakendamine üksikisikute järjestamiseks taasloob täpselt selle mängimisriski, mille eest teema 1.2 hoiatab, ja rakendab valesti raamistikku, mida selleks kasutuseks pole kunagi valideeritud.

### Jälgige kompromisse mõõtmete vahel, mitte ainult liikumist ühe sees

Raamistiku tõeline diagnostiline jõud tuleb sellest, et jälgida, kuidas mõõtmed üksteise suhtes liiguvad. Tõusev tulemuslikkuse mõõdik koos langeva rahuloluga on kohe uurimist väärt hoiatusmärk, mis võib viidata jätkusuutmatule tempole. Tõusev tegevusmõõdik koos paigal püsiva või langeva tulemuslikkusega viitab näilikule tööle, mitte tõelisele edasiminekule. Vaadake kõiki viit mõõdet fikseeritud rütmis koos üle spetsiaalselt nende mõõtmeüleste mustrite tabamiseks, mitte ainult iga numbri eraldi kontrollimiseks.

### Segage rütme mõõtmete vahel sobivalt

Mõned SPACE mõõtmed muutuvad aeglaselt ja neid on kõige parem mõõta perioodiliselt (rahulolu, tavaliselt kvartaalsed küsitlustsüklid); teised muutuvad kiiresti ja saavad kasu sagedasemast automaatsest jälgimisest (tegevus, tõhusus ja voog, mõlemad suuresti olemasolevatest süsteemidest instrumenteeritavad). Sobitage mõõtmise rütm iga mõõtme loomuliku muutumiskiirusega, selle asemel et suruda iga mõõdik samasse aruandlusgraafikusse.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ühemõõtmeline mõõdikukomplekt (tavaliselt tegevus) | Lihtne, odav, tuttav | Kergesti mängitav, jätab jätkusuutmatute praktikate inimhinna märkamata |
| Täielik viiemõõtmeline SPACE omaksvõtt | Tasakaalustatud, peab vastu ühe telje mängimisele, tabab kompromisse | Nõuab rohkem instrumenteerimise ja küsitluste investeeringut |
| Meeskonnataseme SPACE rakendamine | Vastab raamistiku valideeritud kasutusele, kaitseb üksikisikuid väärrakendamise eest | Ei vasta individuaaltaseme küsimustele, mida juhtkond vahel soovib |
| Individuaaltaseme SPACE rakendamine | Tundub mõnele juhile otsemalt tegutsemiskõlblik | Rakendab raamistikku valesti; tugev mängimis- ja moraalirisk |

Keskne pinge on **mõõtmise täielikkus versus kulu ja keerukus**. Täielik tasakaalustatud SPACE teostus nõuab rohkem instrumenteerimist, rohkem küsitluse kujundamise vaeva ja rohkem distsipliini kõigi viie mõõtme koos ülevaatamiseks kui lihtne tegevuse armatuurlaud. Lahendage pinge, alustades tõeliselt minimaalsest, kuid tasakaalustatud komplektist, vähemalt üks mõõdik vähemalt kolmest mõõtmest, selle asemel et jätta raamistiku distsipliin täiesti vahele või üritada juba esimesel päeval üle jõu käivat täielikult instrumenteeritud versiooni kõigist viiest mõõtmest.

## Küsimused meeskonnaga arutamiseks

1. **Kas meie praegune tootlikkuse mõõdikukomplekt ammutab vähemalt kolmest SPACE mõõtmest või domineerivad selles ainuüksi tegevusandmed?** Auditeerige oma armatuurlauda selgelt viie mõõtme vastu; enamik organisatsioone on ausalt hinnates palju tegevuskesksemad, kui nad aru saavad.

2. **Kas oleme kunagi näinud, et üks SPACE mõõde paraneb, samal ajal kui teine vaikselt halveneb, ja kas märkasime seda tol ajal?** Just selle mõõtmeülese kompromissi tabamiseks on raamistik kavandatud. Vaadake viimase aasta perioodi, kus tarne mõõdikud paranesid, ja küsige, mida näitasid samal ajal rahulolu või heaolu andmed.

3. **Kas SPACE andmeid kasutatakse kunagi, kasvõi mitteametlikult, üksikisikute, mitte meeskondade hindamiseks või võrdlemiseks?** See rakendab raamistikku valesti ja kutsub mängimist. Olge ausad selles, kuidas neid mõõdikuid praktikas tegelikult arutatakse, mitte ainult selles, kuidas poliitika ütleb neid kasutada.

4. **Kuidas me märkaksime, kui meeskond parandaks tulemuslikkuse mõõdikuid jätkusuutmatu tempo hinnaga?** Ilma tulemuslikkuse andmetega koos vaadatavate rahulolu ja heaolu andmeteta jääb selline kompromiss nähtamatuks, kuni see kuid hiljem avaldub kaadrivoolavuse või kvaliteedi kokkuvarisemisena.

5. **Mis on meie mõõtmise rütm iga viie mõõtme jaoks ja kas see sobib sellega, kui kiiresti iga mõõde tegelikult muutub?** Kvartaalne rahulolu küsitlus koos reaalajas tegevusandmetega on mõistlik rütmide ebasobivus; sama rütm, mis on mõtlemata kõigile viiele rakendatud, pole.

6. **Kui uus inseneerimisjuht liituks homme ja vaataks ainult meie armatuurlauda, kas ta saaks tasakaalustatud pildi meeskonna tootlikkusest või kallutatud?** See on praktiline test, kas teie mõõdikukomplekt on tegelikult saavutanud SPACE tasakaalu või viipab see ainult raamistikule, jäädes praktikas tegevuskeskseks.

## Sektori vaade

**Idufirma.** Täielik viiemõõtmeline teostus on tavaliselt liialdus käputäiele inseneridele, kes räägivad iga päev ja tunnevad rahulolu ja koostöö tervist otse. Üks harjumus, mida tasub varakult omaks võtta, on vastu panna tõmbele ainult tegevusmõõdikute poole, kui meeskond hakkab kasvama üle selle suuruse, kus mitteametlik teadlikkus katab kõik.

**Väikeettevõte.** Ilma eraldi inimanalüütika funktsioonita hoidke asi lihtsana: paaritage olemasolevad tarneandmed (teema 2.10) lühikese mitteametliku regulaarse rahulolu küsimisega, kasvõi lihtsa ühe küsimusega pulsiküsitlusega. See minimaalne paaritus püüab raamistiku põhidistsipliini juba palju paremini kui ainult tegevusele keskenduv armatuurlaud.

**Suurettevõte.** Siin teenib täielik raamistik oma keerukuse. Ühtlustage tasakaalustatud SPACE mõõdikukomplekt meeskondade vahel, et juhtkond saaks tootlikkust õiglaselt võrrelda, mitte vaikimisi selle meeskonna kasuks, kelle commit'ide graafik on muljetavaldavaim, ning investeerige teema 3.7 käsitletavasse küsitlustaristusse, et rahulolu ja koostöö andmed oleksid sama usaldusväärsed kui objektiivne instrumenteerimine.

**Valitsus.** Värbamis- ja hoidmissurve, eriti kus avaliku sektori tasu ei suuda alati võistelda erasektori pakkumistega, teeb rahulolu ja heaolu andmetest tõeliselt strateegilise mure, mitte pehme lisa. Käsitlege SPACE-i tööjõu planeerimisel ja eelarve põhjendamisel sama tõsiselt kui tarne mõõdikuid, sest kogenud inseneri kaotamise hinda läbipõlemise tõttu mõõdetakse kuudes organisatsiooni teadmistes, mida asendaja ei suuda kohe anda.

## Näited

**Ettevõte.** Tarkvarafirma inseneeriajuhtkond oli aastaid jälginud commit'ide arvu ja lõpetatud story pointe peamise tootlikkuse signaalina. Pärast täielikuma SPACE mõõdikukomplekti kasutuselevõttu, sealhulgas kvartaalset rahulolu küsitlust ja koostöövõrgustiku analüüsi (teema 3.5), avastas juhtkond, et suurimate tegevusnumbritega meeskonnal olid ka madalaimad rahulolu skoorid ja suurim vabatahtliku lahkumise määr järgmise aasta jooksul. Tegevusnumbrid üksi olid olnud aktiivselt eksitavad; täielikum pilt viis selle meeskonna paralleelse töökoormuse teadliku vähendamiseni (teema 2.5 WIP-põhimõte inimtasandil rakendatuna) ning mõõdetava taastumiseni nii rahulolus kui lõpuks ka jätkusuutlikus tulemuslikkuses.

**Valitsus.** Riiklik digiteenuste amet, mis võistles inseneeriatalendi pärast erasektori palkadega, millega sammu pidada ei suutnud, võttis kasutusele tasakaalustatud SPACE mõõdikukomplekti spetsiaalselt, et põhjendada mitterahalisi hoidmisinvesteeringuid: paremad tööriistad, kaitstud keskendumisaeg ja väiksem protsessihõõrdumine. Rahulolu küsitluse andmed koos tõhususe ja voo mõõdikutega (teema 3.6) näitasid, et lahkumisintervjuude andmetes oli lahkumiskavatsuse tugevaim ennustaja katkestuste sagedus, mitte tasu. Ameti hilisem investeering kaitstud keskendumisaja poliitikasse, mida põhjendati otse nende SPACE andmetega, korreleerus mõõdetava hoidmise paranemisega järgmise kaheksateistkümne kuu jooksul.

## Ärianalüüs: motivatsioonid, ROI ja TCO

SPACE täieliku omaksvõtu tasuvus on välditud kaadrivoolavus ja välditud läbipõlemisest tulenev kvaliteedi kokkuvarisemine, mis mõlemad on palju kallimad kui raamistiku instrumenteerimise kulu. Ainult tegevusele keskenduv mõõdikukomplekt võib aasta või kaks näida suurepärane kuni hetkeni, mil inimhind korraga järele jõuab, mil kaotatud asjatundlikkuse asendamise ja meeskonna tervise taastamise kulu kahvatab iga tootlikkuse kasu, mida kitsas mõõdikukomplekt kunagi näis näitavat.

Omamise kogukulu sisaldab küsitlustaristut (teema 3.7) ja distsipliini vaadata kõiki viit mõõdet koos, selle asemel et vaikimisi valida lihtsaim. See kulu on tõeliselt väärt maksmist: ülaltoodud ettevõtte näide näitab tegelikku avastatavat mustrit, suur tegevus varjamas suurt lahkumisriski, mida kitsam mõõdikukomplekt poleks kunagi pinnale toonud, kuni kahju oli juba tehtud.

## Antimustrid ja lõksud

- **SPACE omaksvõtt ainult nime poolest, jäädes praktikas tegevuskeskseks:** kõige levinum ebaõnnestumise viis, mis nurjab raamistiku kogu eesmärgi.
- **SPACE mõõtmete rakendamine individuaalsetele tulemuskaartidele:** rakendab valesti raamistikku, mis on valideeritud meeskonna ja süsteemitaseme taipamiseks.
- **Mõõtmete eraldi ülevaatamine mõõtmeüleste kompromisside jälgimise asemel:** jätab märkamata mustri, mille tabamiseks SPACE on spetsiaalselt kavandatud.
- **Iga mõõtme surumine samasse mõõtmise rütmi:** raiskab vaeva aeglaselt muutuvatele mõõtmetele ja alamõõdab kiiresti muutuvaid.
- **Ühe rahulolu küsitluse skoori pidamine piisavaks ilma objektiivsete andmeteta:** kaotab raamistiku nõutud tasakaalu subjektiivsete ja objektiivsete allikate vahel.
- **Ühe mõõtme halveneva trendi eiramine, sest teine näib hea:** just see ebaõnnestumine, mille ennetamiseks raamistiku mõõtmeülene distsipliin on olemas.

## Küpsusmudel

- **Tase 1, algatamine:** Tootlikkust mõõdetakse ainult tegevusmõõdikutega, rahulolu, koostöö ega tõhususe andmeid ei koguta.
- **Tase 2, arendamine:** Mõnda lisamõõdet mõõdetakse mitteametlikult, kuid järjepidevat mõõtmeülest ülevaatust ega minimaalse koosseisu standardit pole.
- **Tase 3, standardimine:** Vähemalt kolmest SPACE mõõtmest ammutav tasakaalustatud mõõdikukomplekt rakendatakse järjepidevalt meeskonnatasandil kogu organisatsioonis.
- **Tase 4, haldamine:** Kõiki viit mõõdet vaadatakse regulaarses rütmis koos üle, mõõtmeüleseid kompromisse uuritakse aktiivselt ja raamistik informeerib tegelikke personali- ja protsessiotsuseid.
- **Tase 5, orkestreerimine:** SPACE andmed kujundavad otse tööjõu planeerimist ja hoidmisinvesteeringuid ning organisatsioon suudab näidata konkreetseid mõõtmeülestest mustritest informeeritud sekkumisi, mis parandasid mõõdetavalt nii tarnet kui arendajate heaolu koos.

## Arutelu ideed

1. Milline SPACE mõõde on meie praeguses mõõdikukomplektis kõige alamõõdetum?
2. Kas oleme kunagi näinud, et meeskonna tegevus kasvab, samal ajal kui rahulolu vaikselt langeb?
3. Kuidas me tabaksime meeskonna, mis vahetab täna pikaajalist jätkusuutlikkust lühiajalise väljundi vastu?
4. Kas mõnda SPACE-ga piirnevat andmestikku kasutatakse praegu üksikisikute, mitte meeskondade hindamiseks?
5. Milline näeks meie jaoks konkreetselt välja tõeliselt tasakaalustatud tootlikkuse armatuurlaud?

## Peamised järeldused

- SPACE hõlmab viit mõõdet, **rahulolu ja heaolu, tulemuslikkus, tegevus, suhtlus ja koostöö ning tõhusus ja voog**, ja ükski üksi pole usaldusväärne.
- Ehitage mõõdikukomplekt **vähemalt kolmest mõõtmest**, segades objektiivseid ja subjektiivseid andmeallikaid.
- Käsitlege **tegevusmõõdikuid kontekstina**, mitte kunagi tootlikkuse peamise signaalina (teema 3.4).
- Rakendage SPACE-i **meeskonna ja süsteemi tasandil**, mitte individuaalse tulemuskaardina.
- Vaadake mõõtmeid koos üle, jälgides **mõõtmeüleseid kompromisse**, mitte ainult liikumist ühe sees.

## Viited ja lisalugemine

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck ja Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021): algne SPACE raamistiku artikkel.
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (DORA mõõdikutega ühine uurimisalus).
- *Peopleware: Productive Projects and Teams*, Tom DeMarco ja Timothy Lister (klassikaline põhjendus, miks käsitleda arendaja tootlikkust inimliku, mitte puhtmehaanilise küsimusena).
- *Drive: The Surprising Truth About What Motivates Us*, Daniel H. Pink (motivatsiooniuurimus, mis on asjakohane rahulolu ja heaolu mõõtmisel).
