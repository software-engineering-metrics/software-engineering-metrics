# 2.5 Voo tõhusus ja pooleli olev töö

## Ülevaade ja motivatsioon

**Voo tõhusus** on tööüksuse aktiivse aja suhe koguajasse: kui muudatus veedab kümme tundi aktiivselt kodeerimises, ülevaatuses ja testimises, kuid seisab kogu teekonnal järjekordades kokku üheksakümmend tundi jõude, on voo tõhusus 10%. Ausalt mõõdetuna jäävad enamik tarkvara tarnetorujuhtmeid kuhugi 10% ja 25% voo tõhususe vahele, mis üllatab inimesi, kes eeldavad, et pingutus domineerib. Enamiku tarnesüsteemide valitsev kulu pole see, kui kaua töö tegemine võtab, vaid kui kaua töö ootab alustamist.

**[Pooleli olev töö](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) on igal hetkel meeskonnas või süsteemis aktiivselt töös olevate üksuste arv, sama suurus, mida teema 2.4 nimetab „voo koormuseks". Selle teema taga olev vastuintuitiivne leid, mida toetavad aastakümnete operatsioonijuhtimise uuringud ja mis on tarkvara tarne jaoks vormistatud kanbani ja järjekorrateooria kaudu, on, et WIP piiramine kipub läbilaskevõimet *suurendama*, mitte vähendama, sest korraga vähem tööd tähendab vähem konteksti vahetamist, lühemaid järjekordi ja iga üksuse kiiremat valmimist, kuigi tundub, et korraga vähema tegemine peaks andma kokku vähem väljundit.

Suurte meeskondade jaoks raamib voo tõhususe mõistmine peaaegu iga tarneprobleemi ümber „inimesed peavad kiiremini töötama" asemel „töö peab vähem ootama". See ümberraamimine on oluline, sest esimene raamimine kutsub survestama üksikisikuid, just see lõks, mille eest teema 2.6 hoiatab, teine aga kutsub uurima järjekorrastruktuuri, ülevaatusvõimsust ja korraga alustatud töö hulka, kus tavaliselt elabki tõeline jätkusuutlik parandus. Paljude paralleelsete algatustega ühiseid meeskondi jagavad ettevõtted on eriti altid kõrgele WIP-ile ja madalale voo tõhususele, sest uue töö alustamine tundub alati edusammuna, isegi kui see vaikselt aeglustab kõike juba lennus olevat.

## Põhiprintsiibid

- **Enamikus tarnetorujuhtmetes domineerib ooteaeg, mitte aktiivne pingutus.** Alla 25% voo tõhusus on tüüpiline, mitte märk katkisest meeskonnast.
- **Pooleli oleva töö piiramine kipub läbilaskevõimet suurendama,** mitte vähendama, vähendades konteksti vahetamist ja lühendades järjekordi.
- **Uue töö alustamine tundub edusammuna; töö lõpetamine on see, mis tegelikult väärtust annab.** Need pole sama asi ja organisatsioonid ajavad neid korrapäraselt segi.
- **Kõrge WIP on sageli nähtamatu, kuni seda mõõdetakse.** Meeskond võib žongleerida palju rohkema paralleelse tööga, kui keegi üksikult aimab.
- **See on süsteemitaseme, mitte individuaalne mõõdik.** WIP-piiride rakendamine üksikisikute karistamiseks loeb kogu tehnika mõtte valesti.

## Soovitused

### Mõõtke voo tõhusust, enne kui eeldate, et pingutus on pudelikael

Arvutage aktiivse aja ja kogu kulunud aja suhe esindusliku valimi viimaste muudatuste kohta, kasutades teema 2.6 tsükliaja etappide andmeid. Enamik meeskondi, kes seda esimest korda mõõdab, on üllatunud, kui väike number on, ja see üllatus on ise väärtuslik: see suunab tähelepanu „tööta kõvemini" asemel „vähenda järjekordi", mis on peaaegu alati produktiivsem hoob.

### Seadke selge pooleli oleva töö piir ja jõustage see nähtavalt

Piirake, mitu üksust võib meeskonnal või üksikisikul korraga aktiivselt töös olla, nähtavana ühisel tahvlil (klassikaline teostus on füüsiline või digitaalne kanbani tahvel). Kui piir on täis, on meeskonna järgmine tegevus aidata midagi juba lennus olevat lõpetada, mitte alustada midagi uut. See üksainus timmitud tootmisest laenatud ja kanbanis vormistatud praktika on üks järjepidevamalt tõhusaid vooparandusi, mis tarkvarameeskonnal on, ja selle juurutamine ei maksa peaaegu midagi.

### Käsitlege WIP-piiri süsteemi piiranguna, mitte individuaalse kvoodina

WIP-piir juhib seda, kui palju tööd on *süsteemil* (meeskonnal, ühisel ülevaatusjärjekorral, ühisel keskkonnal) korraga lennus, mitte seda, kui paljusid asju võib ühel inimesel puudutada. Piiri rakendamine individuaalse tulemuskvoodina, „sul võib olla ainult kaks avatud piletit", rakendab tehnikat valesti ja riskib just sellise individuaaltaseme mängimisega, mille eest see raamat kogu aeg hoiatab. Piir on olemas, et kaitsta voogu läbi kogu süsteemi, ja selle jõustamine peaks olema meeskonna norm, mitte isiklik lagi.

### Uurige, miks töö seisab, mitte ainult kui kaua

Kui voo tõhususe analüüs paljastab pikad ooteajad, küsige konkreetselt, miks: kas töö ootab, sest ülevaataja pole saadaval, sest ühine testkeskkond on broneeritud, sest sõltuvus teisest meeskonnast pole veel maandunud. Igaühel neist on erinev lahendus. Üldine „vähendage ooteaega" korraldus ilma selle konkreetse uurimiseta kipub andma üldisi, ebatõhusaid vastuseid.

### Jälgige, kas WIP hiilib pärast esialgset paranemist tagasi

Meeskonnad, kes on edukalt WIP-piiri kasutusele võtnud, näevad sageli selle aja jooksul murenemas, kui surve uusi algatusi alustada naaseb, „ainult seekord, peame ka selle pakilise asja alustama". Käsitlege iga WIP-piiri erandit teadliku nähtava otsusena koos põhjendusega, mitte vaikse rutiinse ülekirjutamisena, et piiri distsipliin ei laguneks vaikselt tagasi algseisu.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| WIP-piiri puudumine | Tundub paindlik; uue töö alustamisel puudub hõõrdumine | Konteksti vahetamine ja järjekorrad aeglustavad vaikselt kõike |
| Meeskonnataseme WIP-piir | Parandab läbilaskevõimet ja voo tõhusust mõõdetavalt | Jõustamine nõuab distsipliini, eriti tähtajasurve all |
| Individuaaltaseme WIP-kvoot | Lihtne sõnastada | Rakendab tehnikat valesti; riskib individuaalse mängimisega |
| Range paindumatu WIP-piir | Maksimaalne voo tõhususe kasu | Võib tõeliselt pakilistes erandolukordades tunduda jäik |

Keskne pinge on **paindlikkus versus voog**. Uue töö alustamine iga kord, kui see tundub pakiline, näib reageeriv, kuid voo tõhususe ja WIP-uuringud näitavad järjepidevalt, et see paindlikkus tuleb millegi kiire lõpetamise arvelt, sest rohkem paralleelset tööd tähendab pikemaid järjekordi ja rohkem konteksti vahetamist kõige juba lennus oleva jaoks. Lahendage pinge, võttes vaikimisi kasutusele meeskonnataseme WIP-piiri koos teadliku, nähtava ja haruldase erandiprotsessiga tõeliste hädaolukordade jaoks, mitte jäiga eranditeta reegli ega piiramatu vabaks laskmisega.

## Küsimused meeskonnaga arutamiseks

1. **Milline on meie tegelik voo tõhusus päris tsükliaja andmete põhjal ja kas see number üllatab meid?** Enamik meeskondi pole seda kunagi arvutanud ja eeldab, et see on palju suurem, kui selgub. Võtke valim viimastest muudatustest ja arvutage suhe ausalt, enne kui midagi muud selles teemas arutate.

2. **Kui palju pooleli olevat tööd on meil praegu kogu meeskonnas ja kas keegi teadis seda numbrit enne loendamist?** Kõrge WIP on sageli nähtamatu, kuni seda selgelt mõõdetakse, sest igaüks näeb ainult oma lõiku. Loendage kõik praegu töös olev, sealhulgas töö, mida täna keegi aktiivselt ei puuduta.

3. **Kui võtaksime kasutusele WIP-piiri, mis peaks muutuma selles, kuidas reageerime uuele pakilisele taotlusele?** See küsimus toob pinnale tegeliku organisatsioonilise harjumuse, uue töö refleksiivse alustamise, mida WIP-piir on mõeldud katkestama, ja seda tasub arutada enne, mitte pärast piiri jõustamist.

4. **Kui töö seisab meie torujuhtmes jõude, mis on konkreetne põhjus ja kas see on iga kord sama?** Üldine tunne, et „asjad ootavad ringi", on vähem kasulik kui konkreetne korduv põhjus: ülevaataja pole saadaval, ühine keskkond on broneeritud, meeskondadevaheline sõltuvus. Nimetage tegelik muster päris hiljutiste näidete põhjal.

5. **Kas oleme kunagi võtnud kasutusele WIP-piiri ja vaadanud seda erandite kaudu vaikselt murenemas?** See on äärmiselt levinud ja väärt ausat arutelu: milline surve põhjustas esimese erandi ja kas erandid said uueks normaalsuseks, ilma et keegi oleks seda selgelt otsustanud.

6. **Kas meie kontekstis peaks WIP-piiri rakendama individuaalsel, meeskonna või ühisressursi tasandil (näiteks ülevaatusjärjekord või testkeskkond)?** Eri pudelikaelad nõuavad piire eri tasanditel ja vale tasandi piir, individuaalsed kvoodid ühisjärjekorra lae asemel, võib kogu tehnika valesti rakendada.

## Sektori vaade

**Idufirma.** Väheste inimestega on WIP sageli loomulikult madal lihtsalt sellepärast, et pole piisavalt insenere, kes alustaksid korraga palju tööd. Risk on vastupidine: asutaja või juhtiv insener, kes isiklikult žongleerib palju rohkema paralleelse algatusega, kui ta aru saab, mida tasub mõõta ka ilma formaalsete kanbani tööriistadeta.

**Väikeettevõte.** Lihtsast nähtavast tahvlist, füüsilisest või põhilisest digitööriistast, koos selge veerupiiriga piisab enamiku kasu saamiseks ilma keerukatesse voomõõdikute tööriistadesse investeerimata. Alustage heldest piirist ja pingutage seda järk-järgult, kui meeskond distsipliiniga mugavaks saab.

**Suurettevõte.** Kõrge WIP on siin eriti levinud ja eriti kallis, sest paljud paralleelsed strateegilised algatused võistlevad sama ühise insenervõimsuse pärast ja uue alustamine näeb selle sponsorile alati edusammuna. Tehke WIP nähtavaks portfelli tasandil, mitte ainult meeskonna tasandil, et juhtkond näeks veel ühe algatuse alustamise hinda enne praeguste lõpetamist.

**Valitsus.** Mitmeaastased programmid koguvad sageli paljudes töövoogudes tohutut vaikimisi WIP-i, igaüks eraldi õigustatud, ilma organisatsiooniülese nähtavuseta kogusummale. Portfellitaseme WIP-nähtavuse sisseviimine, kasvõi mitteametlikult, on sageli veenvaim argument töö järjestamiseks, selle asemel et kõike paralleelselt jooksutada, sest kõrge WIP voo tõhususe hind kuhjub mõõtmisel nähtavalt.

## Näited

**Ettevõte.** Finantsteenuste ettevõtte platvormimeeskond žongleeris kaheteistkümne inseneriga kaheksateistkümne paralleelse algatusega, WIP-i ja võimsuse suhtega, mida keegi polnud arvutanud, kuni uus insenerijuht küsis seda otse. Voo tõhusus meeskonna töös mõõdeti alla 12%. Meeskond võttis kasutusele selge WIP-piiri, üks aktiivne algatus kahe inseneri kohta, pannes teadlikult mitu madalama prioriteediga algatust pausile, selle asemel et võimsust edasi õhukeselt laiali ajada. Läbilaskevõime, mõõdetuna tõeliselt lõpetatud algatustena kvartalis, enam kui kahekordistus kahe kvartaliga, kuigi meeskond tegi igal hetkel nähtavalt „vähem".

**Valitsus.** Riikliku taristuameti digiümberkujunduse programm oli kogunud portfellis üle neljakümne paralleelse töövoo, igaühel oma sponsor ja oma põhjendus, ilma ühtse vaateta kogu pooleli olevale tööle. Programmitaseme voo tõhususe ülevaatus leidis, et mediaantöövoog veetis alla 15% kulunud ajast aktiivses arenduses, ülejäänu ühiste ressursside ootel: väike keskne arhitektuuriülevaatuse meeskond, ühine testkeskkond ja ametitevaheline kinnitus. Programm võttis kasutusele selged portfellitaseme WIP-piirid, järjestades töövood, selle asemel et kõiki nelikümmend paralleelselt jooksutada, ja ameti enda jälgimine näitas aktiivseks jäänud töövoogude mõõdetavalt kiiremat valmimist, kuigi korraga jooksvate koguarv langes järsult.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Voo tõhususe ja WIP teadliku juhtimise tasuvus on vastuintuitiivne, kuid hästi dokumenteeritud: läbilaskevõime kipub tõusma, mitte langema, kui organisatsioon teeb korraga vähem, sest vähem konteksti vahetamist ja lühemad järjekorrad tähendavad, et iga tööüksus valmib kiiremini. Ülaltoodud finantsteenuste näide, läbilaskevõime kahekordistumine paralleelse töö teadlikust vähendamisest, on levinud muster, kui organisatsioonid voo tõhusust tegelikult mõõdavad ja selle järgi tegutsevad, mitte ei eelda, et rohkem paralleelset tööd tähendab alati rohkem edasiminekut.

Selle distsipliini omaksvõtu kogukulu on enamasti organisatsiooniline, mitte tehniline: nähtav tahvel, kokkulepitud WIP-piir ja distsipliin öelda uue töö alustamisele „ei", kui piir on täis. Seda distsipliini on raskem hoida kui omaks võtta, mistõttu ülaltoodud soovitus „jälgige, kas WIP hiilib tagasi" on sama oluline kui algne kasutuselevõtt.

## Antimustrid ja lõksud

- **Eeldus, et aktiivne pingutus domineerib tarneajas voo tõhusust mõõtmata:** tavaliselt vale ja suunab parandusjõupingutuse vale hoova poole.
- **WIP-piiri rakendamine individuaalse kvoodina, mitte süsteemi piiranguna:** rakendab tehnikat valesti ja riskib individuaalse mängimisega.
- **Uue töö refleksiivne alustamine, sest see tundub edusammuna:** põhiharjumus, mida voo tõhusus ja WIP-piirid on mõeldud katkestama.
- **WIP-piiri erandite laskmine rutiinseks ja nähtamatuks muutuda:** murendab distsipliini algseisu, ilma et keegi oleks seda meelega otsustanud.
- **WIP-i mõõtmine ainult meeskonna tasandil, portfellitaseme ülekoormust märkamata:** levinud suurorganisatsioonides, mis juhivad paljusid paralleelseid strateegilisi algatusi.
- **Madala voo tõhususe numbri käsitlemine halva meeskonna märgina:** see on enamiku tarnetorujuhtmete puhul tüüpiline ja on uurimise alguspunkt, mitte kohtuotsus.

## Küpsusmudel

- **Tase 1, algatamine:** Pooleli olevat tööd ei jälgita; meeskonnad alustavad uut tööd refleksiivselt ilma paralleelse kogukoormuse nähtavuseta.
- **Tase 2, arendamine:** Mõned meeskonnad kasutavad mitteametlikku tahvlit, kuid WIP-piire ei jõustata järjepidevalt ja voo tõhusust ei arvutata kunagi.
- **Tase 3, standardimine:** Meeskondadel on selged nähtavad süsteemitaseme WIP-piirid ja voo tõhusust mõõdetakse perioodiliselt päris tsükliaja andmetest.
- **Tase 4, haldamine:** WIP-piiri erandeid jälgitakse teadlike nähtavate otsustena; voo tõhusust jälgitakse aja jooksul murenemise suhtes ja uuritakse languse korral.
- **Tase 5, orkestreerimine:** WIP on nähtav ja hallatud portfelli tasandil, mitte ainult meeskonna tasandil, ning organisatsioon suudab näidata konkreetseid läbilaskevõime parandusi, mis tulenesid paralleelse töö teadlikust vähendamisest.

## Arutelu ideed

1. Milline on meie tegelik voo tõhusus, ausalt päris andmetest arvutatuna?
2. Kui palju pooleli olevat tööd on meil praegu, mida keegi polnud enne seda arutelu loendanud?
3. Millele peaksime ütlema „ei", et jõustada päris WIP-piir?
4. Mis on kõige tavalisem põhjus, miks töö meie torujuhtmes seisab?
5. Kus meie organisatsioonis on portfellitaseme WIP nähtamatu ja tõenäoliselt liiga kõrge?

## Peamised järeldused

- **Voo tõhusus**, aktiivse aja suhe koguajasse, on päris tarnetorujuhtmetes tavaliselt alla 25%; domineerib ooteaeg, mitte pingutus.
- **Pooleli oleva töö piiramine kipub läbilaskevõimet suurendama**, mitte vähendama, vähendades konteksti vahetamist ja lühendades järjekordi.
- Rakendage **WIP-piiri süsteemi piiranguna**, mitte kunagi individuaalse kvoodina.
- Uurige **konkreetset põhjust**, miks töö seisab, selle asemel et anda üldine „vähendage ooteaega" korraldus.
- Jälgige, kas WIP-piirid **murenevad rutiinsete erandite kaudu**; käsitlege iga erandit teadliku nähtava otsusena.
- Teema 2.4 nimetab seda suurust **voo koormuseks** ja teema 2.7 vormistab seose Little'i seadusena: pooleli olev töö võrdub iga stabiilse järjekorra puhul saabumissagedus korda tsükliaeg.

## Viited ja lisalugemine

- *The Principles of Product Development Flow*, Donald G. Reinertsen (järjekorrateooria, partii suurus ja WIP-piirid tootearenduses).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, David J. Anderson (WIP-piiride ja voo alusteos tarkvarameeskondadele).
- *Actionable Agile Metrics for Predictability*, Daniel S. Vacanti (voo tõhususe mõõtmine ja voopõhine prognoosimine).
- *The Goal*, Eliyahu M. Goldratt (piirangute teooria ning vastuintuitiivne seos kohaliku hõivatuse ja süsteemi läbilaskevõime vahel).
