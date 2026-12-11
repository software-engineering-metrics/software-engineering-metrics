# 2.4 Voo aeg ja voo koormus

## Ülevaade ja motivatsioon

**Voo aeg** on kogu aeg alates sellest, kui voo element (teema 2.2) siseneb väärtusvoogu, kuni selle tarnimiseni, mõõtes reageerimisvõimet kogu tee ulatuses ärivajaduse tuvastamisest kuni kliendi väärtuse saamiseni. **Voo koormus** on igal hetkel väärtusvoos aktiivsete või ootavate voo elementide koguarv, Flow Framework'i nimetus sellele, mida teema 2.5 nimetab pooleli olevaks tööks. Need on kaks Flow Framework'i mõõdikut, mis seostuvad kõige otsemalt järjekorrateooria matemaatikaga, sest voo koormus ei ole lihtsalt korrelatsioonis voo ajaga, vaid määrab selle matemaatiliselt.

See seos on **[Little'i seadus](https://en.wikipedia.org/wiki/Little%27s_law)**, järjekorrateooriast pärit tõestus (teema 2.7 käsitleb seda täielikult), mis ütleb, et stabiilses süsteemis võrdub elementide keskmine arv keskmise saabumissagedusega korrutatuna iga elemendi süsteemis veedetud keskmise ajaga. Siin rakendatuna: voo koormus võrdub saabumissagedus korda voo aeg. See on selle teema kasulikem fakt, sest muudab varem kvalitatiivse argumendi, „oleme ülekoormatud, asjad võtavad liiga kaua", tõestatavaks kvantitatiivseks, mida ärijuht ei saa lihtsalt kõrvale lükata: kui voo koormus tõuseb, samal ajal kui saabumissagedus püsib, tõuseb voo aeg matemaatiliselt garanteeritult, mitte lihtsalt tõenäoliselt.

Suurte meeskondade jaoks on see sageli kogu raamistiku veenvaim number. Uuele tööle „ei" ütlemisele vastu punniv ärijuht, kuna iga taotlus tundub eraldi õigustatud, nõustub sageli, et väärtusvoo ülekoormamine tõestatavalt aeglustab iga selles juba olevat elementi, kui voo koormust jälgitakse ja seost voo ajaga näidatakse otse, mitte ei väideta abstraktselt. Paljude paralleelsete strateegiliste algatustega žongleerivad ettevõtted ja kümneid paralleelseid töövooge juhtivad valitsusprogrammid sõltuvad just sellest tõestusest, mitte ainult selle taga olevast intuitsioonist, et põhjendada rohkema töö korraga alustamisele „ei" ütlemist.

## Põhiprintsiibid

- **Voo koormus määrab matemaatiliselt voo aja Little'i seaduse kaudu.** See pole korrelatsioon; see on tõestus, mis kehtib iga stabiilse väärtusvoo kohta.
- **Voo aeg hõlmab kogu väärtusvoo, mitte ainult insenerijaotist.** See algab, kui ärivajadus tuvastatakse, mitte kui insenerid töö kätte võtavad, mida teema 2.6 tsükliaeg seejärel edasi lahutab.
- **Kasvav voo koormus on kasvava voo aja varaseim hoiatusmärk.** Kuna seos on tõestatav, saab voo koormust jälgida juhtindikaatorina, mitte avastada alles siis, kui voo aeg on juba halvenenud.
- **Väärtusvoo sisenemispunkt peab olema fikseeritud ja dokumenteeritud.** Koht, kus voo aja kell käima läheb, on määratluslik valik, mis on avatud samale mängimisriskile nagu iga muu mõõdiku piir selles raamatus.
- **Ärijuht saab voo koormusele otse tegutseda.** Erinevalt voo ajast, mis on hilinev mõõtmine, on voo koormus hoob: uuele tööle „ei" ütlemine on täna kättesaadav tegevus.

## Soovitused

### Fikseerige ja dokumenteerige väärtusvoo sisenemispunkt enne voo aja mõõtmist

Otsustage selgelt, kas voo aeg algab ärivajaduse esimesest tuvastamisest, ametlikust heakskiidust või inseneride töö alustamisest, ja dokumenteerige see valik samamoodi, nagu teema 1.4 soovitab iga mõõdikute harta jaoks. See üks otsus määrab, kas voo aeg mõõdab tõelist otsast lõpuni reageerimisvõimet või ainult inseneride kontrollitavat kitsamat lõiku, ning määratluse hilisem avalikustamata muutmine on selle teema keskne mängimisrisk.

### Jälgige voo koormust pidevalt, mitte perioodiliselt

Kuna voo koormus on Little'i seaduse kaudu veel tuleva voo aja juhtindikaator, jälgige seda elava, pidevalt uuendatava numbrina, mitte perioodilise hetkvõttena. Kui voo koormus on kontrollimise ajaks juba nädalaid tõusnud, on see juba sama kaua voo aega vaikselt nähtamatult pikendanud, enne kui mõõdik järele jõudis.

### Kasutage WIP-piiri või võimsuse lisamise põhjendamisel selgelt Little'i seadust

Kui põhjendate, miks alustada vähem paralleelset tööd või lisada võimsust, esitage tegelik võrrand, mitte ainult soovitus: voo koormus võrdub saabumissagedus korda voo aeg, nii et kui saabumissagedus on umbes fikseeritud, vähendab voo koormuse vähendamine voo aega matemaatiliselt garanteeritult. See on kahtlevale osapoolele oluliselt tugevam argument kui kvantifitseerimata väide „oleme liiga hõivatud", sest see on tõestatav, mitte väidetud.

### Eraldage voo aeg voo koormuse aluspõhjustest, enne kui pakute lahendust

Kui voo koormus on kõrge, uurige, milline voo elemendi tüüp (teema 2.2) seda tegelikult veab: korraga alustatud liiga palju paralleelseid funktsioone, lahendamata defektide mahajäämus või ühise heakskiidu ootel kinni olev riskitöö. Iga põhjus eeldab erinevat lahendust ning „voo koormus on kõrge" käsitlemine ühe eristamata probleemina kipub andma üldise, ebatõhusa vastuse.

### Võrrelge voo aega tsükliajaga, et eraldada, kus viivitus tegelikult toimub

Kuna voo aeg hõlmab kogu väärtusvoo ja tsükliaeg (teema 2.6) ainult selle insenerijaotise, võrrelge neid kaht otse. Suur lõhe voo aja ja tsükliaja vahel tähendab, et suurem osa viivitusest toimub enne, kui insenerid tööd üldse näevad, heakskiidujärjekordades, prioriseerimise mahajäämustes või meeskondade üleandmistes, mis viitab hoopis teistsugusele lahendusele kui insenerijaotise sisse koondunud lõhe.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Voo aja mõõtmine ainult inseneride vastuvõtust | Lihtne, ühtib olemasoleva tsükliaja instrumenteerimisega | Jätab inseneride-eelse viivituse märkamata, alahindab tegelikku reageerimisvõimet |
| Voo aja mõõtmine tõelisest ärivajaduse tuvastamisest | Püüab tõelise otsast lõpuni reageerimisvõime | Nõuab inseneride otsesest kontrollist väljaspool olevate etappide instrumenteerimist |
| Perioodilised voo koormuse hetkvõtted | Odav aeg-ajalt arvutada | Jätab juhtindikaatori väärtuse märkamata; kasvav koormus jääb liiga kauaks märkamata |
| Pidev voo koormuse jälgimine | Elav tegutsemiskõlblik juhtindikaator | Nõuab pidevat tööriistade lõimimist, mitte ainult juhuslikku aruannet |

Keskne pinge on **ulatus versus instrumenteerimise haare**. Voo aja mõõtmine ainult inseneride vastuvõtust on palju lihtsam instrumenteerida, sest kasutab teema 2.6 juba kogutavaid tsükliaja andmeid, kuid alahindab vaikselt tegelikku reageerimisvõimet, eirates kõike, mis juhtub enne, kui insenerid tööd näevad. Lahendage pinge, alustades kitsamast inseneride ulatusega mõõtmisest, kui täna saate ainult seda instrumenteerida, kuid käsitlege voo aja alguspunkti viimist ülesvoolu, ärivajaduse tuvastamisse ja prioriseerimisse, lähiaja prioriteedina, mitte püsiva piiranguna.

## Küsimused meeskonnaga arutamiseks

1. **Kus meie voo aja kell täna tegelikult käima läheb ja kas kõik organisatsioonis nõustuvad, et see on õige alguspunkt?** Lahknevus selles, kus osapooled arvavad kella algavat, ja kus see tegelikult algab, on tavaline vaikne usaldamatuse allikas mõõdiku vastu. Kinnitage, et dokumenteeritud määratlus ühtib ühise arusaamaga.

2. **Kas oleme kunagi kontrollinud, kas meie mõõdetud voo koormus, saabumissagedus ja voo aeg rahuldavad tegelikult Little'i seadust?** Kui need umbes tasakaalus pole, mõõdetakse üht kolmest numbrist ebajärjekindlalt. Käige koos läbi tegelikud numbrid, selle asemel et eeldada, et kontroll läheks läbi.

3. **Kas voo koormust jälgitakse pidevalt või jääks püsiv tõus nädalaid märkamatuks, enne kui keegi kontrollib?** Juhtindikaator kaitseb teid ainult siis, kui keegi jälgib seda tegelikult peaaegu reaalajas, mitte ei vaata seda lihtsalt kvartaliaruandes.

4. **Kui voo koormus tõuseb, kas oskame öelda, milline voo elemendi tüüp seda tegelikult veab, või loetakse seda ühe eristamata numbrina?** Üldine „oleme ülekoormatud" diagnoos annab üldise ja sageli ebatõhusa vastuse. Kontrollige, kas praegune instrumenteerimine suudab tõesti omistada kasvava koormuse konkreetsele põhjusele.

5. **Kui suur on lõhe meie voo aja ja tsükliaja vahel ja kas see viitab, et suurem osa viivitusest toimub enne või pärast seda, kui insenerid tööd näevad?** See võrdlus näitab sageli, et suurim parandusvõimalus asub täielikult väljaspool inseneride enda kontrolli.

6. **Kas keegi on kunagi vaikselt kitsendanud meie voo aja alguspunkti, et number parem paistaks, ilma et muudatust oleks dokumenteeritud või avalikustatud?** See on teema keskne mängimisrisk otse sõnastatuna. Küsige ausalt, kas teie määratlus on kunagi nii nihkunud.

## Sektori vaade

**Idufirma.** Voo koormus on tavaliselt madal lihtsalt sellepärast, et pole piisavalt inimesi, kes korraga palju tööd alustaksid, kuid sama matemaatiline seos kehtib hetkel, kui asutajast või juhtivast insenerist saab paljude paralleelsete algatuste isiklik pudelikael. Jälgige voo koormust mitteametlikult ka ilma eraldi tööriistata, sest Little'i seadus kehtib mastaabist hoolimata.

**Väikeettevõte.** Lihtsast ühisest nimekirjast kõigest praegu aktiivsest piisab tavaliselt voo koormuse arvutamiseks ilma eraldi väärtusvoo juhtimise tarkvarata. Kasulik harjumus on kontrollida seda piisavalt sageli, et kasvav number tabataks varakult, mitte avastada alles siis, kui voo aeg on juba nähtavalt halvenenud.

**Suurettevõte.** Siin teenib Little'i seadus oma leiba argumendina, mitte ainult mõõdikuna: kümnete paralleelsete strateegiliste algatustega žongleeriv suurorganisatsioon saab kasutada voo koormuse ja voo aja tõestatavat seost, et esitada tõenditel põhinev põhjendus töö järjestamiseks, mida puhtalt kvalitatiivne „oleme liiga hõivatud" argument harva saavutab sihikindla osapoole surve vastu.

**Valitsus.** Mitmeaastased programmid koguvad rutiinselt paljudes töövoogudes suurt vaikimisi voo koormust, igaüks eraldi õigustatud, ilma organisatsiooniülese nähtavuseta kogusummale. Little'i seaduse esitamine otse, näidates, et programmi enda voo aja kasv on matemaatiliselt seletatud tema enda kasvava voo koormusega, on sageli selgeim ja veenvaim tõend töövoogude järjestamiseks, selle asemel et neid kõiki lõputult paralleelselt jooksutada.

## Näited

**Ettevõte.** Meediatehnoloogia ettevõtte platvormiorganisatsioon jooksutas kahtekümmend kaht paralleelset strateegilist algatust võimsusega, mis oli realistlik umbes kaheteistkümnele, ebakõla, mida keegi polnud kvantifitseerinud, kuni uus insenerijuht küsis otse voo koormust. Mediaanalgatuse voo aeg oli eelmise aastaga kasvanud 40%, trend, mille juhtkond oli pannud „töö muutumise raskemaks" arvele. Little'i seaduse esitamine koos tegeliku voo koormuse ja saabumissageduse numbritega näitas, et kasv oli täielikult seletatud ainuüksi kasvava voo koormusega, ilma et selle seletamiseks oleks vaja olnud töö raskuse muutust. Organisatsioon järjestas algatused jätkusuutliku voo koormuseni ja mediaan voo aeg langes kahe kvartaliga ligi kolmandiku võrra.

**Valitsus.** Föderaalse toetuste haldamise ameti moderniseerimisprogramm oli kogunud voo koormust kümnetes paralleelsetes töövoogudes ilma ühegi jälgitava kogusummata, kusjuures iga töövoo sponsor uskus, et tema algatus on eraldivõetuna piisavalt ressurssidega varustatud. Programmibüroo analüüs Little'i seaduse abil näitas, et programmi koondvoo aega, aega töövoo heakskiitmisest selle tarnimiseni, sai peaaegu täpselt ennustada ainuüksi koondvoo koormusest, leid, mis veenis sponsoreid, kes olid üle aasta prioriteetide alandamise argumentidele vastu seisnud. Programm võttis kasutusele selge voo koormuse lae ja uued töövood sisenevad nüüd järjekorda, selle asemel et alata kohe praegusest koormusest hoolimata.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Voo koormuse ja voo aja koos jälgimise tasuvus on tõestatav, mitte lihtsalt veenev põhjendus töö järjestamiseks, selle asemel et kõike paralleelselt jooksutada. Ülaltoodud meediatehnoloogia näide, kogu voo aja halvenemise seletamine ainuüksi voo koormusega, on muster, mida see kombinatsioon usaldusväärselt annab: konkreetne kvantitatiivne argument õnnestub seal, kus kvalitatiivne üleskutse „liiga hõivatud" varem tegeliku organisatsioonilise surve vastu rohkem tööd alustada ebaõnnestus.

Omamise kogukulu on veenmisjõuga võrreldes väike: voo koormus vajab ainult elavat aktiivsete ja ootavate elementide loendust ning voo aeg väärtusvoo sisenemispunkti instrumenteerimist, töö, mis tasub end ära juba esimesel korral, kui see ennetab organisatsiooni kohustumist suurema hulga paralleelsete algatustega, kui tegelik võimsus toetab.

## Antimustrid ja lõksud

- **Voo aja alguspunkti vaikne kitsendamine numbri meelitamiseks:** selle teema südames olev mängimisvektor. Kella alguse nihutamine tõeliselt ärivajaduse tuvastamiselt hilisemale punktile, inseneride vastuvõtule, ametlikule heakskiidule, kahandab voo aega ilma tegelikku reageerimisvõimet üldse muutmata ning võib toimuda piisavalt järk-järgult, et ükski üksik muudatus ei näe tahtliku manipuleerimisena. Kaitsemeede on sisenemispunkti selge dokumenteerimine mõõdikute hartas (teema 1.4) ja selle perioodiline auditeerimine dokumenteeritud määratluse vastu, sama distsipliin, mida see raamat nõuab iga mõõdiku piiri puhul.
- **Voo koormuse mõõtmine ainult perioodiliselt:** loovutab selle väärtuse juhtindikaatorina, sest püsiv tõus võib nädalaid märkamatuks jääda.
- **Voo koormuse käsitlemine ühe eristamata numbrina:** jätab märkamata, milline voo elemendi tüüp ülekoormust tegelikult veab, andes sihitu, mitte suunatud vastuse.
- **Voo aja ja tsükliaja vahelise lõhe eiramine:** jätab märkamata, kas viivitus on koondunud inseneride ette või taha, mis tähendavad väga erinevaid lahendusi.
- **Vähema paralleelse töö põhjendamine ilma Little'i seadust selgelt esitamata:** kvalitatiivset üleskutset on osapoolel palju lihtsam kõrvale lükata kui kvantitatiivset tõestatavat seost.
- **Eeldus, et Little'i seadus kehtib ainult suures mahus:** see kehtib iga stabiilse süsteemi kohta suurusest hoolimata, sealhulgas üksiku ülekoormatud inimese kohta.

## Küpsusmudel

- **Tase 1, algatamine:** Voo aega ega voo koormust ei jälgita; viivitust arutatakse anekdootlikult ilma toetavate andmeteta.
- **Tase 2, arendamine:** Voo aega jälgitakse ainult inseneride vastuvõtust ja voo koormust kontrollitakse perioodiliselt, mitte pidevalt.
- **Tase 3, standardimine:** Voo aega mõõdetakse dokumenteeritud organisatsiooniülesest väärtusvoo sisenemispunktist ja voo koormust jälgitakse pidevalt juhtindikaatorina.
- **Tase 4, haldamine:** Little'i seadust kasutatakse selgelt võimsuse ja järjestamise otsuste põhjendamiseks ning kasvav voo koormus omistatakse enne lahenduse pakkumist konkreetsele voo elemendi tüübile.
- **Tase 5, orkestreerimine:** Organisatsioon seab väärtusvoogudele selged voo koormuse laed ja suudab näidata konkreetseid Little'i seadusega toetatud järjestamisotsuseid, mis parandasid voo aega mõõdetavalt.

## Arutelu ideed

1. Kus meie voo aja kell tegelikult käima läheb ja kas see määratlus on kunagi dokumenteerimata nihkunud?
2. Kas meie mõõdetud voo koormus, saabumissagedus ja voo aeg rahuldavad umbes Little'i seadust?
3. Kas voo koormust jälgitakse piisavalt pidevalt, et püsiv tõus tabataks päevade, mitte kuude jooksul?
4. Mis on lõhe meie voo aja ja tsükliaja vahel ja mida see ütleb selle kohta, kus viivitus tegelikult toimub?

## Peamised järeldused

- **Voo koormus määrab matemaatiliselt voo aja** Little'i seaduse kaudu: iga stabiilse väärtusvoo puhul võrdub voo koormus saabumissagedus korda voo aeg.
- **Voo aeg hõlmab kogu väärtusvoo**, ärivajaduse tuvastamisest tarneni, laiemalt kui tsükliaja ainult inseneridele piirduv ulatus (teema 2.6).
- Teema keskne mängimisvektor on **voo aja alguspunkti vaikne kitsendamine**; kaitsemeede on dokumenteeritud auditeeritud sisenemispunkti määratlus.
- **Jälgige voo koormust pidevalt**, mitte perioodiliselt, et see toimiks päris juhtindikaatorina, mitte hilinenud avastusena.
- Kasutage Little'i seadust **selgelt**, mitte ainult intuitsioonina, kui põhjendate WIP-piiri, võimsuse suurendamist või paralleelse töö järjestamist.

## Viited ja lisalugemine

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
