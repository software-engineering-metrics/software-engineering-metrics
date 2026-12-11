# 7.1 Generatiivse tehisintellekti paradigmanihe

## Ülevaade ja motivatsioon

Suurema osa tarkvaratehnika ajaloost oli koodi kirjutamine nii aeglane ja vaevanõudev, et toores väljundi maht, kirjutatud read, tehtud commit'id, tarnitud funktsioonid, korreleerus vähemalt lõdvalt tegeliku vaeva ja ebatäiuslikult tegeliku väärtusega. See korrelatsioon polnud kunagi täiuslik, teema 3.4 pühendas terve teema sellele, miks tegevusmõõdikud eksitavad ka tehisintellekti-eelses maailmas, kuid see oli piisavalt tugev, et paljud organisatsioonid ehitasid mõõdikuprogrammid vaikimisi eeldusele, et rohkem toodetud koodi tähendab üldiselt rohkem tehtud tööd. [Generatiivse tehisintellekti](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) koodiabilised on selle eelduse otsustavalt murdnud: tööriist suudab nüüd toota sekunditega suure usutava välimusega koodimahu varasema hinna murdosaga ja see maht ei ütle üksi peaaegu midagi selle kohta, kas tekkinud kood töötab, on hooldatav või teenib mingit tegelikku eesmärki.

Selle teema põhiväide on, et see on paradigmanihe, mitte järkjärguline tööriistamuudatus. Paradigmanihe muudab seda, mida teie olemasolevad mõõteriistad tegelikult mõõdavad, mitte ainult seda, milliseid väärtusi need näitavad. Spidomeeter mõõdab pärast auto mootori vahetust ikka kiirust; mitu selle raamatu mõõdikut ei ela seda üleminekut nii puhtalt üle. Juurutussagedus (teema 2.10) võib tõusta sellepärast, et tehisintellekt kiirendas tõeliselt väärtuslikku tööd, või sellepärast, et tehisintellekt muutis paljude väikeste väheväärtuslike muudatuste genereerimise triviaalselt lihtsaks; arv üksi ei suuda neid enam eristada, nagu see enamasti kohase ettevaatusega varem suutis. Sama loogika kehtib veelgi jõulisemalt toorete commit'ide arvude, koodiridade ja pull requesti mahu kohta, mille kõigi eest teema 3.4 juba individuaalsete mõõdikutena hoiatas, nüüd võimendatuna riskiks, mis on asjakohane ka meeskonna ja organisatsiooni tasandil.

Suurte meeskondade jaoks saabus see nihe kiiremini, kui enamiku organisatsioonide mõõtmispraktika suutis kohaneda, ja just kasutuselevõtu kiiruse ja mõõtmise kohanemise lõhes elab selle osa tegelik risk. Ettevõtted, mis jätkavad tehisintellekti-eelse ajastu tegevusmõõdikute teatamist kohanduseta, riskivad tähistada mõõdikut, mis on vaikselt lakanud väärtusega korreleerumast; tehisintellekti tööriistainvesteeringut hindavad valitsusorganisatsioonid vajavad kainet arusaama sellest, millised mõõdikud jäävad usaldusväärseks ja millised enam mitte, enne kui nad pühenduvad aegunud mõõtmiseeldustele rajatud hanke- või poliitikaotsustele.

## Põhiprintsiibid

- **See on paradigmanihe selles, mida mõõdikud mõõdavad, mitte järkjärguline muutus.** Mõned olemasolevad mõõdikud on vaikselt lakanud tähendamast seda, mida nad varem tähendasid.
- **Väljundi maht polnud kunagi usaldusväärne väärtuse asendaja ja on nüüd muutunud aktiivselt ebausaldusväärseks.** Teema 3.4 hoiatus oli alati õige; see nihe muudab selle eiramise palju kulukamaks.
- **Tegelik risk on lõhe tehisintellekti kasutuselevõtu kiiruse ja mõõtmise kohanemise kiiruse vahel.** Organisatsioonid võtavad tööriistad kasutusele kiiremini, kui oma mõõdikuid üle vaatavad.
- **Mitte iga selle raamatu mõõdik pole ühtviisi mõjutatud.** Tulemusmõõdikud (5. osa) on selle nihke suhtes palju vastupidavamad kui tegevuse ja toore väljundi mõõdikud.
- **See nihe on kogu tööstust hõlmav ja jätkuv, mitte ühekordne kohandus.** Oodake jätkuvat muutust, kui tööriistad ja nende kasutuselevõtu mustrid edasi arenevad.

## Soovitused

### Auditeerige oma olemasolev mõõdikukomplekt selgelt tehisintellekti ajastu kehtivuse suhtes

Käige oma praegune armatuurlaud läbi ja küsige iga mõõdiku kohta otse: kas meeskond, kes kasutab tehisintellekti abi intensiivselt, kuid ei tooda rohkem tegelikku väärtust kui varem, näitaks selle mõõdiku paranenud näitu? Tegevuse loendused, commit'ide sagedus ja toores juurutussagedus (ilma seotud stabiilsuse kaitsemõõdikuta, teema 2.10) on kõige avatumad. 5. osa tulemusmõõdikud, läbilipsanud defektide määr, funktsiooni omaksvõtt, äritulemused, on suhteliselt vastupidavad, sest mõõdavad tegelikku tulemust, mitte selle tootnud tegevuse mahtu.

### Vaadake juurutussagedus ja täitmisaeg eraldi üle kõrgendatud kaitsemõõdikute tähelepanuga

Teema 2.10 hoiatas juba asendusmängimise eest, tähendusrikka töö jagamise eest triviaalseteks juurutusteks, et arvu paisutada. Generatiivne tehisintellekt muudab selle konkreetse mängimismustri tootmise dramaatiliselt odavamaks ja lihtsamaks, isegi tahtmatult, sest tehisintellekti abiga triviaalsed muudatused on nüüd peaaegu tasuta genereeritavad. Pingutage oma muudatuste ebaõnnestumise määra kaitsemõõdikut (teema 2.10) just proportsioonis sellega, kui intensiivselt meeskond on tehisintellekti abiga arenduse omaks võtnud, ja jälgige juurutuse suuruse trende veelgi tähelepanelikumalt kui varem.

### Käsitlege koodiülevaatuse võimsust uue kriitilise kitsaskohana

Kui tehisintellekti abi suurendab ülevaatuseks pakutava koodi mahtu dramaatiliselt, muutub ülevaatuse etapp (teema 2.9), mis on tarne torujuhtmes sageli juba suurim ooteaja põhjustaja, veelgi teravamaks piiranguks. Ülevaataja, kellel palutakse hinnata palju suuremat tehisintellekti genereeritud koodi mahtu varasema tempoga, kas paratamatult aeglustab torujuhet või vähendab ülevaatuse sügavust, täpselt see templipanemise risk, mille eest teema 2.9 juba hoiatas, nüüd oluliselt suurema surve all. Jälgige ülevaatuse sügavuse ja kvaliteedi kaitsemõõdikuid kõrgendatud tähelepanuga, kui tehisintellekti genereeritud koodi maht tõuseb.

### Ärge eeldage, et tehisintellekti genereeritud koodil on sama defektiprofiil nagu inimese kirjutatud koodil

Varajane tõendusmaterjal ja praktikute kogemus viitavad, et tehisintellekti genereeritud koodil võib olla inimese kirjutatud koodist erinev defektiprofiil: usutava välimusega, kuid peenelt vale loogika, enesekindlalt genereeritud, kuid ebakorrektne piirjuhtumite käsitlus või kood, mis läbib pealiskaudse ülevaatuse, sest näib idiomaatiline ja mõistlik, kuid mida tegelikult süsteemi konkreetse konteksti tõelise mõistmisega läbi ei mõeldud. Käsitlege seda hüpoteesina, mida tasub aktiivselt testida oma läbilipsanud defektide andmete (teema 5.1) vastu, märgistades defekte selle järgi, kas lähtekood oli oluliselt tehisintellekti genereeritud, selle asemel et eeldada, et ajaloolised defektimäära seosed, mille ümber teie organisatsioon on oma kvaliteedipraktikad ehitanud, kehtivad endiselt muutumatult.

### Uuendage oma mõõdikute harta ja juhtimisprotsess selle nihke jaoks selgelt

Järgides teema 1.4 juhtimisdistsipliini, ärge laske sellel nihkel teie mõõdikuprogrammiga passiivselt juhtuda. Vaadake oma mõõdikute harta selgelt üle, nimetades, millised mõõdikud vajavad uusi kaitsemõõdikuid, millised tuleb käibelt kõrvaldada ja millised jäävad usaldusväärseks, teadliku juhtimisotsusena, mitte uurimata triivina. Dokumenteerige põhjendus, sest just seda liiki definitsiooni- ja kontekstinihke eest hoiatab teema 1.4, et see võib muidu toimuda vaikselt ja avastatakse alles palju hiljem.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Tehisintellekti-eelsete mõõdikute teatamise jätkamine muutmata | Häireid pole, tuttav aruandlus | Riskib tähistada mõõdikuid, mis on vaikselt lakanud väärtusega korreleerumast |
| Täielik mõõdikukomplekti audit ja teadlik muutmine | Taastab usaldusväärse mõõtmise | Nõuab tõelist analüütilist vaeva ja organisatsiooni muudatusjuhtimist |
| Tegevuse ja väljundi mõõdikute täielik hülgamine | Kõrvaldab kõige avatuma riski otse | Kaotab mõne õigustatult kasuliku kontekstisignaali (teema 3.4 mööndus) |
| Kaitsemõõdikute pingutamine ilma täieliku auditita | Kiirem rakendada | Võib jätta märkamata mõõdikud, mille avatus on vähem ilmne kui selgeimad juhtumid |

Keskne pinge on **mõõtmise järjepidevus versus mõõtmise kehtivus**. Organisatsioonid eelistavad mõistetavalt jätkata tuttavate mõõdikute teatamist tuttavatel viisidel, sest mõõdikuprogrammi muutmisel on tõeline organisatsiooniline kulu ja häire. Kuid mõõdiku teatamise jätkamine, mis on vaikselt lakanud mõõtmast seda, mida varem mõõtis, on häirest hullem, see on aktiivne eksitamine. Lahendage pinge, käsitledes seda täpselt selle teadliku dokumenteeritud juhtimismuudatusena, mida kirjeldab teema 1.4, lühiajaliselt häiriv, kuid vajalik organisatsiooni mõõdikute ausana hoidmiseks.

## Küsimused meeskonnaga arutamiseks

1. **Kas iga meie armatuurlaua mõõdiku puhul näitaks tehisintellekti abi intensiivselt kasutav, kuid mitte rohkem tegelikku väärtust tootev meeskond paranenud näitu?** Käige oma mõõdikud selle testiga selgelt läbi; need, mis selle läbi kukuvad, on teie kõrgeima prioriteediga kandidaadid muudetud kaitsemõõdikutele või käibelt kõrvaldamisele.

2. **Kas meie juurutussagedus või commit'ide maht on tehisintellekti koodiabi kasutuselevõtust saadik tõusnud ja kas oleme kontrollinud, kas muudatuste ebaõnnestumise määr või defektimäär liikus vastavalt?** Tõmmake tegelikud paarisandmed, selle asemel et eeldada kas positiivset või negatiivset tulemust.

3. **Kas meie koodiülevaatuse võimsus püsib sammus tehisintellekti abiga koodi mahu mis tahes kasvuga või õõneneb ülevaatuse sügavus kasvanud surve all vaikselt?** Kontrollige ülevaatuse etapi mõõdikuid (teema 2.9) spetsiaalselt märkide suhtes, et templipanemise risk süveneb.

4. **Kas me märgistame defekte selle järgi, kas lähtekood oli oluliselt tehisintellekti genereeritud, ja kui jah, mida need andmed seni näitavad?** Kui te seda praegu ei märgista, arutage, mida selle alustamine nõuaks, sest need andmed on otse asjakohased selle jaoks, kas teie ajaloolised kvaliteedieeldused kehtivad endiselt.

5. **Kas oleme selle nihke valguses oma mõõdikute harta (teema 1.4) teadlikult üle vaadanud või on meie mõõtmispraktika lihtsalt muutumatult jätkunud?** Kui aus vastus on viimane, on see lünk just see, mille see teema soovitab kõigepealt sulgeda.

6. **Milline näeks meie organisatsiooni jaoks välja see, kui see nihe meid ootamatult tabaks, tähistades mõõdikut, mis on juba lakanud tähendamast seda, mida arvasime?** See konkreetne kergelt ebamugav mõtteeksperiment aitab motiveerida selle teema soovitatud auditit enne, mitte pärast seda, kui stsenaarium tegelikult juhtub.

## Sektori vaade

**Idufirma.** Kiire tehisintellekti tööriistade kasutuselevõtt on levinud ja sageli tõeline konkurentsieelis, kuid sama kiirus, mis teeb kasutuselevõtu ahvatlevaks, teeb uurimata mõõdikutriivi tõenäolisemaks. Harjuge kontrollima tulemusmõõdikuid (5. osa) iga tehisintellekti kasutuselevõtust teatatava tõhususe kasvu kõrval, selle asemel et teatada ainult kiiruse paranemisi.

**Väikeettevõte.** Tehisintellekti koodiabi võib tähendusrikkalt laiendada väikese meeskonna võimekust, kuid pange vastu kiusatusele teatada toore väljundi kasvu ühemõttelise eduna kvaliteedi kaitsemõõdikuid kontrollimata; väikesel meeskonnal on vähem võimekust neelata avastamata kvaliteediprobleemi kui suuremal rohkema liiasusega organisatsioonil.

**Suurettevõte.** Selle riski ulatus kuhjub siin oluliselt, sest tehisintellekti kasutuselevõtt kümnetes või sadades meeskondades korraga võib nihutada mõõdikute kehtivust kogu organisatsioonis enne, kui ükski üksik meeskond mustrit kohapeal märkab. Tehke selle teema soovitatud mõõdikukomplekti audit organisatsiooni tasandil, mitte ainult meeskonniti, ja uuendage juhtimist (teema 1.4) keskselt ja selgelt.

**Valitsus.** Avaliku sektori organisatsioonid võtavad uue tehnoloogia sageli ettevaatlikumalt kasutusele, kuid valitsuse tehnoloogiaprogrammide hindamiseks kasutatavad mõõdikud ja võrdlusalused on sageli võetud erasektori tööstuse andmetest või nendega võrreldud, mis ise nihkuvad sama surve all. Mõistke enne ootuste seadmiseks või tulemuslikkuse hindamiseks kasutamist selgelt, millised tööstuse võrdlusalused, millega end võrdlete, on sellest nihkest mõjutatud.

## Näited

**Ettevõte.** Finantstehnoloogia ettevõtte inseneeriajuhtkond märkas, et juurutussagedus oli laiapõhjalise tehisintellekti koodiabiliste kasutuselevõtu järgnenud kahes kvartalis tõusnud peaaegu 40%, ja teatas sellest algul juhatusele lihtsa tootlikkuse võiduna. Hoolikam järelanalüüs, mille käivitas skeptilise juhatuse liikme küsimus selle kohta, kas kvaliteeti oli kontrollitud, leidis, et muudatuste ebaõnnestumise määr oli tõusnud peaaegu sammus juurutussagedusega, nullides näilise kasu täielikult, kui seotud stabiilsusmõõdikut tegelikult uuriti. Ettevõtte muudetud aruandlus esitab nüüd juurutussageduse ja muudatuste ebaõnnestumise määra alati koos, kui esitatakse tehisintellekti abiga tootlikkuse väiteid, vältides varasemat peaaegu avalikuks saanud eksitavat väidet.

**Valitsus.** Osariigivalitsuse IT-osakond, mis piloteeris tehisintellekti koodiabi osa inseneriameeskondade jaoks, leidis, et toores koodiväljund inseneri kohta oli oluliselt kasvanud, number, millele viidati algul sisemises pilootülevaatuses soosivalt. Põhjalikum analüüs, mille käivitas selle raamatu juhiste lisamine osakonna hindamisraamistikku, uuris spetsiaalselt läbilipsanud defektide määra tehisintellekti abiga versus ilma abita töö puhul ja leidis tehisintellekti abiga kohordis mõõdukalt kõrgendatud defektimäära, mis koondus ebatavaliste kodanikuolude piirjuhtumite käsitlusele, millega tehisintellekti tööriistad polnud treeningu ajal kokku puutunud. See leid ei peatanud pilooti, kuid viis konkreetse suunatud ülevaatuse ranguse suurendamiseni tehisintellekti abiga muudatustes, mis puudutavad abikõlblikkuse piirjuhtumite loogikat, tegeledes tegeliku riskiga, mida toore väljundi mõõdik üksi poleks kunagi paljastanud.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Selle auditi ennetava läbiviimise tasuvus on avaliku või juhatuse tasandi piinlikkuse vältimine mõõdiku teatamisel, mis kontrolli all osutub mitte midagi tegelikku mõõtnuks, täpselt stsenaarium, mille ülaltoodud finantstehnoloogia näide peaaegu tekitas. Organisatsioon, mis ennetab seda nihet, säilitab oma osapoolte silmis usaldusväärsuse; see, mis jääb vahele õõnsa mõõdiku teatamisega, maksab tõelist ja suuresti välditavat mainehinda.

Omamise kogukulu on analüütiline vaev olemasoleva mõõdikukomplekti auditeerimiseks, kaitsemõõdikute pingutamiseks ja juhtimisdokumentatsiooni uuendamiseks, ühekordne mõõdukas investeering võrreldes jätkuva riskiga teatada mõõdikuid, mis on vaikselt lakanud mõõtmast seda, mida väidavad mõõtvat. See kulu kordub ka madalamal tasemel, sest nihe on jätkuv, mitte ühekordne sündmus, ning perioodiline kordusaudit tööriistade ja kasutuselevõtu mustrite arenedes on mõistlik püsiv lisandus mõõdikute juhtimise rütmile.

## Antimustrid ja lõksud

- **Tehisintellekti-eelse ajastu tegevusmõõdikute teatamise jätkamine muutmata ja kriitikata:** riskib tähistada mõõdikut, mis on vaikselt lakanud tegeliku väärtusega korreleerumast.
- **Juurutussageduse või väljundi mahu kasvu teatamine ilma seotud stabiilsuse kaitsemõõdikuta:** kordab teema 2.10 hoiatust tehisintellekti abiga arenduses oluliselt kõrgemate panustega.
- **Eeldamine, et tehisintellekti genereeritud koodil on sama defektiprofiil nagu inimese kirjutatud koodil, kontrollimata:** testimata eeldus, mis võib olla aktiivselt vale.
- **Ülevaatuse sügavuse vaikne õõnenemine tehisintellekti genereeritud koodi kasvanud mahu all:** teema 2.9 templipanemise risk, süvenenud.
- **Selle nihke käsitlemine ühekordse kohandusena, mitte jätkuva murena:** tööriistad ja nende kasutuselevõtu mustrid arenevad edasi ja mõõtmispraktika peab sammu pidama.
- **Võrdlemine tööstuse võrdlusalustega, mõistmata, kas need on ise sama surve all nihkunud:** riskib vale suhtelise tulemuslikkuse tundega.

## Küpsusmudel

- **Tase 1, algatamine:** Tehisintellekti-eelse ajastu mõõdikuid teatatakse muutmata, teadlikkuseta sellest, et tehisintellekti kasutuselevõtt võis nende kehtivust mõjutada.
- **Tase 2, arendamine:** Nihkest ollakse mingil määral teadlik, kuid olemasoleva mõõdikukomplekti süstemaatilist auditit pole tehtud.
- **Tase 3, standardimine:** Täielik mõõdikukomplekti audit on tehtud, kaitsemõõdikud pingutatud ja mõõdikud kogu organisatsioonis dokumenteeritud mõjutatute või vastupidavatena.
- **Tase 4, haldamine:** Defekte ja kvaliteeditulemusi märgistatakse ja jälgitakse aktiivselt tehisintellekti abi taseme järgi, et testida, mitte eeldada, et organisatsiooni ajaloolised kvaliteediseosed kehtivad endiselt.
- **Tase 5, orkestreerimine:** Organisatsioonil on küps jätkuv praktika oma mõõdikute uuesti ülevaatamiseks tehisintellekti tööriistade ja kasutuselevõtu mustrite arenedes ning ta suudab näidata konkreetseid juhtimisotsuseid, mis tehti selle nihke suhtes ennetavalt, mitte pärast probleemi ilmnemist reageerivalt.

## Arutelu ideed

1. Milline meie praegustest mõõdikutest meelitaks kõige rohkem meeskonda, kes kasutab tehisintellekti abi intensiivselt, kuid ei tooda rohkem tegelikku väärtust?
2. Kas meie juurutussagedus on tehisintellekti kasutuselevõtust saadik tõusnud ja kas muudatuste ebaõnnestumise määr on sellega koos liikunud?
3. Kas me märgistame kvaliteeditulemusi tehisintellekti abi taseme järgi ja mida need andmed näitaksid?
4. Kas meie ülevaatuse võimsus püsib sammus tehisintellekti genereeritud koodi mahu mis tahes kasvuga?
5. Millise tööstuse võrdlusalusega me end praegu võrdleme ja kas see on ise selle surve all nihkunud?

## Peamised järeldused

- Generatiivne tehisintellekt on **paradigmanihe selles, mida mitu olemasolevat mõõdikut mõõdavad**, mitte järkjärguline tööriistamuudatus; mõned mõõdikud on vaikselt lakanud tähendamast seda, mida nad varem tähendasid.
- **Tegevuse ja toore väljundi mõõdikud on kõige avatumad**; tulemusmõõdikud (5. osa) on suhteliselt vastupidavad.
- **Pingutage kaitsemõõdikuid, eriti muudatuste ebaõnnestumise määra**, proportsioonis tehisintellekti abiga arenduse kasutuselevõtuga.
- **Testige, ärge eeldage**, kas tehisintellekti genereeritud koodil on inimese kirjutatud koodist erinev defektiprofiil, kasutades märgistatud läbilipsanud defektide andmeid.
- Käsitlege seda **jätkuva, mitte ühekordse juhtimismurena** (teema 1.4), sest tööriistad ja nende kasutuselevõtu mustrid arenevad edasi.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (tulemuspõhine mõõtmise alus, mille see teema väidab selle nihke all muutuvat veelgi olulisemaks, mitte vähem).
- GitHubi uurimistöö tehisintellekti paarisprogrammeerimise ja arendaja tootlikkuse kohta (tööstuse uurimistöö tehisintellekti abiga arenduse mõõdetavate mõjude kohta).
- Google Cloudi DevOps Research and Assessment programm, [dora.dev](https://dora.dev/) (jätkuv State of DevOps uurimus, mis on viimastel aastatel hõlmanud tehisintellekti kasutuselevõtu leide).
- *The Tyranny of Metrics*, Jerry Z. Muller (üldine põhjendus mahupõhiste mõõdikute suhtes skepsiseks, mis on väljundi mahu odavnedes otse asjakohane).
