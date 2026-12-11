# 4.1 Koodi keerukuse mõõdikud

## Ülevaade ja motivatsioon

**[Tsüklomaatiline keerukus](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**, mille Thomas J. McCabe võttis kasutusele 1976. aastal, loendab sõltumatute teede arvu koodilõigu juhtimisvoos: iga `if`, tsükkel ja haru lisab loendusele. See on peaaegu viiskümmend aastat hiljem endiselt enim kasutatav koodi keerukuse mõõdik, koos selliste sugulastega nagu kognitiivne keerukus (mis kaalub pesastatud ja raskesti jälgitavat juhtimisvoogu tugevamalt kui McCabe'i algne lineaarne loendus) ja pesastuse sügavus. Neil mõõdikutel on ühine tõeline valideeritud taipamine: rohkemate sõltumatute teedega koodi on raskem täielikult testida, raskem mõista ja aastakümnete empiirilise uurimuse järgi mõõdetavalt tõenäolisemalt defektidega.

See teema käsitleb seda taipamist tõelise austusega, käsitledes selle piire sama tõsiselt. Keerukuse mõõdikud mõõdavad koodi üht konkreetset omadust ja koodibaas võib olla iga keerukuse mõõdiku järgi lihtne, olles samas halvasti kujundatud, halvasti nimetatud või kontseptuaalselt ebajärjekindel viisil, mida ükski harude loendamise algoritm tuvastada ei saa. Vastupidi, mõned taandamatult keerukad probleemid vajavad õigeks lahendamiseks tõesti keerukat koodi ning keerukuse skoori vähendamiseks survestatud meeskond võib toota koodi, mis saab hea tulemuse, olles samas tegelikult raskemini mõistetav, hajutades olemusliku keerukuse rohkematesse failidesse ja kaudsuse kihtidesse, selle asemel et seda vähendada.

Suurte meeskondade jaoks teenivad keerukuse mõõdikud oma leiba sorteerimisvahendina: viisina leida tuhandete failide seast väike alamhulk, mis kõige tõenäolisemalt tasub lähema vaatluse, mitte iseseisva kohtuotsusena koodi kvaliteedi kohta. Ettevõtted ja valitsusorganisatsioonid, mis hooldavad koodibaase, mis on liiga suured, et ükski inimene oleks neid täielikult lugenud, sõltuvad sellest sorteerimisfunktsioonist, et suunata nappi refaktoreerimise ja ülevaatuse vaeva sinna, kus see teeb kõige rohkem head.

## Põhiprintsiibid

- **Keerukuse mõõdikud ennustavad testimise ja defektide raskust; need ei mõõda kvaliteeti otse.** Käsitlege neid ühe sisendina, mitte kohtuotsusena.
- **Keerukuse skoor on avatud mängimisele hägustamise, mitte ainult tõelise lihtsustamise kaudu.** Keerukuse jagamine rohkematesse failidesse võib skoori langetada, tegemata koodi tegelikult lihtsamini mõistetavaks.
- **Osa keerukusest on olemuslik, mitte juhuslik.** Tõeliselt raske probleem võib nõuda tõeliselt keerukat koodi; eesmärk on vähendada juhuslikku keerukust, mitte kõrvaldada kogu keerukus valimatult.
- **Kasutage keerukuse mõõdikuid sorteerimiseks, mitte individuaalse või meeskonna tulemuskaardina.** Need osutavad, kuhu vaadata, mitte keda süüdistada.
- **Trend ja kõrvalekalded on olulisemad kui ükski absoluutne lävi.** Kasvav trend või äärmuslik kõrvalekalle on tegutsemiskõlblikum kui üksik meeskonnaülene keskmine.

## Soovitused

### Kasutage keerukuse mõõdikuid ülevaatuse ja refaktoreerimise vaeva sorteerimiseks

Käivitage keerukuse analüüs koodibaasi ulatuses ja kasutage tulemusi, et prioriseerida, kus lähem inimülevaatus või refaktoreerimise investeering tasub kõige rohkem ära: funktsioonid või failid, mis saavad skoori tunduvalt üle koodibaasi enda tüüpilise vahemiku, on suurima väärtusega kohad, mida esimesena vaadata. See sorteerimiskasutus, kuhu vaadata, leidmine, on keerukuse mõõdikute kõige kaitstavam ja väärtuslikum rakendus, palju rohkem kui nende kasutamine absoluutse läbi- või mitteläbi-väravana.

### Seadke läved oma koodibaasi, mitte universaalse numbri suhtes

Valdkonna tavast kriitikata laenatud absoluutsed keerukuse läved (keerukuse skoor kümme on sageli viidatud rusikareegel) võivad olla sõltuvalt teie valdkonnast kas liiga leebed või liiga karmid: parseril või reeglimootoril võib olla õigustatult kõrgem baaskeerukus kui tüüpilisel CRUD-teenusel. Kalibreerige oma läved oma koodibaasi tegeliku jaotuse vastu ja käsitlege läve ületamist ajendina lähemalt vaadata, mitte automaatse ehituse ebaõnnestumisena, välja arvatud juhul, kui teie meeskond on teadlikult valinud selle karmima poliitika, teades täielikult selle kompromisse.

### Jälgige mängimist lahutamise kaudu ilma tõelise lihtsustamiseta

Kõige tavalisem viis keerukuse skoore mängida on teema 1.2 asendamise muster rakendatuna sellele konkreetsele mõõdikule: ühe tõeliselt keeruka funktsiooni jagamine mitmeks väiksemaks funktsiooniks, mis eraldi saavad hea skoori, samal ajal kui kogu süsteem jääb sama raskesti mõistetavaks või muutub vahel raskemaks, sest loogika on nüüd hajutatud rohkematesse failidesse, mille vahel on rohkem kaudsust. Paaritage keerukuse mõõdikud kvalitatiivse ülevaatusega, kas lahutamine tõesti selgitas koodi või lihtsalt viis keerukuse kuhugi, kus mõõdik seda enam ei näe.

### Eristage enne reageerimist olemuslik keerukus juhuslikust

Enne kui käsitlete kõrget keerukuse skoori parandamist vajava probleemina, küsige, kas aluseks olev probleem nõuab tõesti nii palju sõltumatuid teid, näiteks maksuseadustiku arvutusloogikal on õigustatult palju harusid, või tuleneb keerukus välditavatest põhjustest: sügavalt pesastatud tingimused, mida saaks lamendada, dubleeritud loogika, mida saaks koondada, või ebaselged vastutuspiirid, mida saaks ümber tõmmata. Ainult teine kategooria on tõeline kvaliteediprobleem, mille parandamisele see mõõdik teid peaks suunama.

### Jälgige trendi ja kõrvalekaldeid, mitte ainult hetkelist keskmist

Koodibaasiülese keskmise keerukuse skoori veidine liikumine on harva iseenesest tegutsemiskõlblik; konkreetse faili keerukuse järsk kasv mitme muudatuse jooksul või väike arv äärmuslikke kõrvalekaldeid muidu hästi käituvas koodibaasis on palju kasulikumad signaalid. Jälgige nii trendi aja jooksul kui kõrvalekallete saba ja kasutage neid konkreetse suunatud uurimise käivitamiseks, mitte laia fookuseta keerukuse vähendamise algatuse jaoks.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Absoluutne universaalne lävi | Lihtne, järjepidev, kerge automatiseerida | Eirab õigustatud valdkonnaerinevusi; lahutamisega mängitav |
| Koodibaasi suhtes kalibreeritud lävi | Paremini tegeliku konteksti järgi kalibreeritud | Nõuab rohkem seadistamist ja perioodilist ümberkalibreerimist |
| Keerukus automaatse ehitusväravana | Jõustab järjepidevuse ilma inimülevaatuse üldkuluta | Võib blokeerida õigustatult keeruka, kuid hästi kujundatud koodi või premeerida hägustatud lahutamist |
| Keerukus inimülevaatuse sorteerimissignaalina | Tabab tõelised kvaliteediprobleemid, mida lahutamine üksi märkamata jätaks | Nõuab rohkem inimülevaatuse aega kui täielikult automatiseeritud värav |

Keskne pinge on **automatiseerimine versus otsustus**. Täielikult automatiseeritud keerukuse väravat on odav jõustada ja see on järjepidev, kuid see võib nii blokeerida õigustatult keerukat hästi kujundatud koodi kui premeerida pinnapealset lahutamist, mis mängib skoori, lihtsustamata tegelikult midagi. Lahendage pinge, kasutades automaatset keerukuse analüüsi ülevaatuse kandidaatide pinnale toomiseks ja reserveerides tegeliku otsustuse, kas see keerukus on olemuslik või juhuslik, kas see refaktoreerimine selgitas tõesti või lihtsalt viis keerukuse mujale, inimülevaatajale, mitte ainult rangele automaatväravale.

## Küsimused meeskonnaga arutamiseks

1. **Kas meie keerukuse läved on kalibreeritud meie enda koodibaasi tegeliku jaotuse järgi või laenatud kriitikata üldisest valdkonnatavast?** Tõmmake oma koodibaasi tegelik keerukuse jaotus ja kontrollige, kas praegused läved sobivad selle vastu, selle asemel et eeldada, et sageli viidatud number kehtib teie valdkonnale universaalselt.

2. **Kas oleme kunagi näinud funktsiooni, mis jagati mitmeks väiksemaks, ilma et tulemuseks olnud koodi oleks tegelikult lihtsamini mõistetav?** See on selgeim märk lahutamise mängimise mustrist, mille eest see teema hoiatab. Vaadake hiljutist refaktoreerimist, mida ajendas peamiselt keerukuse skoor, ja hinnake ausalt, kas see parandas tõelist mõistetavust.

3. **Kus on meie koodibaasis keerukus probleemile olemuslik ning kus juhuslik ja parandatav?** Käige läbi oma suurima keerukusega kõrvalekalded ja sorteerige need selgelt nendesse kahte kategooriasse, sest ainult teine kujutab tõelist tegutsemiskõlblikku kvaliteediprobleemi.

4. **Kas kasutame keerukuse mõõdikuid ülevaatuse vaeva sorteerimiseks või range automaatväravana ilma inimotsustuseta?** Arutage, kas praegune jõustamine jätab ruumi selle teema soovitatud eristusele olemusliku ja juhusliku vahel või käsitleb iga ületamist kontekstist hoolimata ühtemoodi.

5. **Kas keerukuse skoori on kunagi kasutatud, kasvõi mitteametlikult, üksiku inseneri töö kvaliteedi hindamiseks?** See riskib sama individuaalse hindamise lõksuga, mille eest teema 3.4 hoiatab tegevusmõõdikute puhul, rakendatuna siin koodi mõõdikutele, ja kutsub sama mängimisvastust.

6. **Milline näeb välja meie keerukuse trend viimase aasta jooksul meie kõige kriitilisemates ja sagedamini muudetavates failides?** Ühendage see teema 4.3 muutlikkuse ja kuumade punktide analüüsiga, sest fail, mis on nii väga keerukas kui sageli muudetav, väärib tähelepanu ammu enne faili, mis on keerukas, kuid harva puudutatud.

## Sektori vaade

**Idufirma.** Keerukuse mõõdikud on selles mahus tavaliselt vähem pakilised; koodibaas on piisavalt väike, et mitteametlik tuttavus asendab sageli ametliku mõõtmise. Varakult omaks võtmist väärt harjumus on lihtsalt aeg-ajalt keerukuse skannimine, et tabada konkreetne fail, mis muutub vaikselt hallatamatuks, enne kui meeskond kasvab liiga suureks, et seda mitteametlikult märgata.

**Väikeettevõte.** Enamik tänapäevaseid staatilise analüüsi tööriistu teatab keerukuse mõõdikuid osana laiemast tasuta või odavast lintimise seadistusest; kasutage väljundit perioodilise sorteerimissignaalina, selle asemel et investeerida eraldi tööriistadesse. Suunake tähelepanu kõigepealt oma kõige sagedamini muudetavatele failidele.

**Suurettevõte.** Keerukuse mõõdikud on mastaabis kõige väärtuslikumad koos muutlikkuse andmetega (teema 4.3), et prioriseerida refaktoreerimise investeeringut koodibaasis, mida ükski inimene ei suuda käsitsi üle vaadata. Kalibreerige läved teenuse või valdkonna kaupa, selle asemel et rakendada üht organisatsiooniülest numbrit, sest õigustatud keerukus erineb eri liiki süsteemides oluliselt.

**Valitsus.** Pikaealised valitsussüsteemid koguvad sageli keerukust järk-järgult aastate või aastakümnete lisanduvate nõuete muudatustega ning keerukuse audit võib olla veenev konkreetne vahend moderniseerimise või refaktoreerimise investeeringu põhjendamiseks osapooltele, kes võivad muidu näha süsteemi lihtsalt „töötavana" ja seega investeeringut mitteväärivana.

## Näited

**Ettevõte.** Maksete töötlemise ettevõte tegi esimest korda kogu koodibaasi keerukuse auditi ja leidis ühe tehingu valideerimise funktsiooni tsüklomaatilise keerukuse skooriga, mis oli üle kümne korra suurem koodibaasi mediaanist. Uurimine leidis, et keerukus oli peaaegu täielikult juhuslik: aastate jooksul järk-järgult lisatud erijuhtude käsitlus konkreetsete makseteenuse pakkujate jaoks oli kuhjunud sügavalt pesastatud tingimusteks, mida sai ümber struktureerida puhtamaks strateegiamustriks, mis eraldab pakkujaspetsiifilise loogika. Refaktoreerimine, mis sai prioriteedi otse seetõttu, et keerukuse audit tuvastas selle koodibaasi kõige väärtuslikuma sihtmärgina, vähendas funktsiooni keerukuse skoori üle 80% ja mis veel olulisem, vähendas järgmise kahe kvartali jooksul mõõdetavalt defektide määra just selles kooditees.

**Valitsus.** Maksuameti aastakümneid vana toetuste arvutamise mootor sai peaaegu igas funktsioonis väga kõrge keerukuse skoori, mis tekitas esialgse eelduse, et kogu süsteem vajab nullist ümberkirjutamist. Lähem funktsioonikaupa ülevaatus, mis eristas olemuslikku ja juhuslikku keerukust, leidis, et suurem osa keerukusest peegeldas tõesti aluseks olevaid õigusreegleid, millel oli tõesti nii palju seadusega nõutud õigustatud harusid ja erijuhte, samas kui väiksem alamhulk tulenes sarnaste arvutusteede välditavast dubleerimisest. Meeskond sihtis refaktoreerimiseks ainult juhusliku keerukuse alamhulga, vältides kallist riskantset täielikku ümberkirjutust ja parandades samas tähendusrikkalt süsteemi kõige tõeliselt probleemsemaid alasid.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Keerukuse mõõdikute hea kasutamise tasuvus on suunatud suure väärtusega refaktoreerimise investeering: ülaltoodud makseettevõtte näide näitab ühte hästi suunatud parandust, mis tuvastati keerukuse analüüsi kaudu ja vähendas mõõdetavalt defekte just kõrgeima riskiga kooditees, murdosa kulust, mida lai sihitu refaktoreerimisalgatus oleks nõudnud.

Omamise kogukulu on väike: enamik tänapäevaseid arendustööriistaahelaid arvutab keerukuse mõõdikud staatilise analüüsi (teema 4.4) osana automaatselt ning tegelik investeering on inimotsustuse aeg tulemuste õigeks tõlgendamiseks, olemusliku ja juhusliku keerukuse eristamiseks ja lahutamise mängimise tabamiseks, mitte märkimisväärne uus tööriistade kulu.

## Antimustrid ja lõksud

- **Keerukuse skoori käsitlemine otsese kvaliteediotsusena:** see mõõdab üht konkreetset omadust, mitte koodi üldist kvaliteeti.
- **Funktsiooni jagamine skoori mängimiseks ilma tõelise lihtsustamiseta:** selle teema konkreetselt nimetatud lahutamise mängimise muster.
- **Universaalse läve rakendamine oma koodibaasi järgi kalibreerimata:** annab valdkonnast olenevalt kas liiga leebe või liiga karmi jõustamise.
- **Keerukuse mõõdikute kasutamine inseneride individuaalseks hindamiseks:** kutsub mängimist ja rakendab valesti mõõdikut, mis on mõeldud sorteerimiseks, mitte otsustamiseks.
- **Kogu keerukuse pidamine ühtviisi parandatavaks:** tõeliselt raskest probleemist tulenev olemuslik keerukus pole kõrvaldamist vajav defekt.
- **Trendi ja kõrvalekallete eiramine lameda koodibaasiülese keskmise kasuks:** jätab märkamata selle mõõdikuperekonna kõige tegutsemiskõlblikuma signaali.

## Küpsusmudel

- **Tase 1, algatamine:** Keerukust ei mõõdeta või mõõdetakse läbimõtlemata üldise universaalse lävega, mida rakendatakse kriitikata.
- **Tase 2, arendamine:** Keerukuse mõõdikuid kogutakse, kuid nende järgi tegutsetakse harva ning olemusliku ja juhusliku keerukuse vahet ei tehta.
- **Tase 3, standardimine:** Läved on kalibreeritud koodibaasi enda jaotuse järgi ning keerukuse mõõdikud juhivad järjepidevalt kogu organisatsioonis ülevaatuse ja refaktoreerimise sorteerimist.
- **Tase 4, haldamine:** Keerukuse trendi ja kõrvalekaldeid jälgitakse aktiivselt ja ühendatakse muutlikkuse andmetega (teema 4.3), et prioriseerida refaktoreerimise investeeringut; lahutamise mängimist jälgitakse aktiivselt.
- **Tase 5, orkestreerimine:** Organisatsioon suudab näidata konkreetseid mõõdetavaid defektide määra paranemisi, mis on otse jälitatavad keerukusest informeeritud refaktoreerimise investeeringuni, ja keerukuse andmed on rutiinne usaldatud sisend inseneeria investeerimisotsustes.

## Arutelu ideed

1. Mis on meie kõige keerukam funktsioon või fail ja kas selle keerukus on olemuslik või juhuslik?
2. Kas oleme kunagi mänginud keerukuse skoori lahutamisega ilma tõelise lihtsustamiseta?
3. Kas meie läved on kalibreeritud meie koodibaasi järgi või kriitikata laenatud?
4. Kus kattub meie koodibaasis praegu suur keerukus suure muutlikkusega?
5. Kas keerukuse andmed on kunagi informeerinud refaktoreerimise investeerimisotsust või seisavad need kasutamata?

## Peamised järeldused

- Keerukuse mõõdikud, nagu **tsüklomaatiline keerukus**, ennustavad testimise ja defektide raskust; need ei mõõda koodi üldist kvaliteeti otse.
- Eristage enne kõrgele skoorile reageerimist **olemuslik keerukus** (tõeliselt raskest probleemist) **juhuslikust keerukusest** (parema kujundusega välditav).
- Jälgige **lahutamise mängimist**: koodi jagamine skoori langetamiseks, lihtsustamata tegelikult midagi.
- Kasutage keerukuse mõõdikuid **sorteerimiseks**, suunates inimülevaatuse ja refaktoreerimise vaeva, mitte individuaalse tulemuskaardina ega jäiga automaatväravana.
- Kalibreerige läved **oma koodibaasi jaotuse järgi** ja jälgige **trendi ja kõrvalekaldeid**, mitte ainult lamedat keskmist.

## Viited ja lisalugemine

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): algne tsüklomaatilise keerukuse artikkel.
- *Code Complete*, Steve McConnell (praktilised juhised keerukuse haldamiseks tarkvara ehitamisel).
- *Working Effectively with Legacy Code*, Michael Feathers (võtted keerukuse ohutuks vähendamiseks olemasolevas raskesti muudetavas koodis).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): kognitiivse keerukuse mõõdik ja selle erinevus tsüklomaatilisest keerukusest.
