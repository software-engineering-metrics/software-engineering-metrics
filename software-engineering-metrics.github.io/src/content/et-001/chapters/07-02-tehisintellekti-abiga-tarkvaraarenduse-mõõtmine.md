# 7.2 Tehisintellekti abiga tarkvaraarenduse mõõtmine

## Ülevaade ja motivatsioon

Teema 7.1 selgitas, miks mitu olemasolevat mõõdikut ei mõõda tehisintellekti abiga arenduse tingimustes enam usaldusväärselt seda, mida varem. See teema räägib sellest, mida mõõta asemele: kuidas teada tõeliste tõenditega, mitte mulje ega tarnija turunduse põhjal, kas tehisintellekti koodiabi tegelikult aitab teie organisatsiooni ja kui palju. See on tõeliselt oluline küsimus päris eelarvetagajärgedega: tehisintellekti tööriistade litsentsid on tegelik jooksev kulu, teema 5.4 ühikuökonoomika distsipliin kehtib otse ja organisatsioon, mis ei suuda sellele tõenditega vastata, kas maksab liiga palju tööriista eest, mis ei aita, või investeerib liiga vähe sellesse, mis tõeliselt aitab.

Selle teema lähenemine toetub otse teema 1.3 põhimõttele tulemused väljundi ees, nüüd rakendatuna spetsiaalselt tehisintellekti tööriistade hindamisele. Naiivne ja kõige levinum lähenemine mõõdab tehisintellekti abiga arendust väljundi mahu järgi, genereeritud koodiread, vastu võetud soovitused, arendajate enda teatatud ülesande kohta säästetud aeg, täpselt need mõõdikud, mille eest teema 7.1 hoiatas kui selle nihke suhtes kõige avatumatest. Selle teema soovitatud rangem lähenemine mõõdab tulemusi: kas tehisintellekti abi tõeliselt vähendas tsükliaega kvaliteeti halvendamata, kas see vähendas tõeliselt väheväärtuslikule korduvale tööle kulunud aega, vabastades võimsust väärtuslikumaks tööks, ja kas see mõjutas mõõdetavalt 5. osa äri- ja tootetulemusi.

Suurte meeskondade jaoks määrab selle mõõtmise õigsus, kas tehisintellekti tööriistainvesteeringu otsused tehakse tõendite või tarnija väidete ja organisatsiooni inertsi põhjal. Suuremahulisi tehisintellekti tööriistalepinguid läbirääkivad ettevõtted vajavad väärtuse tõelisi tõendeid kulu põhjendamiseks ja konkureerivate tööriistade õiglaseks võrdlemiseks; valitsusorganisatsioonid, mille tehnoloogiakulutused on sageli erilise kontrolli all, vajavad ranget kaitstavat hindamismetoodikat enne avaliku raha pühendamist tehisintellekti tööriistade mastaapsele kasutuselevõtule.

## Põhiprintsiibid

- **Mõõtke tehisintellekti abi tulemuse järgi, mitte väljundi mahu ega tarnija teatatud kasutusstatistika järgi.** Teema 1.3 distsipliin kehtib siin täie jõuga.
- **Kasutage võimaluse korral tõelist [võrdlusrühma](https://en.wikipedia.org/wiki/Treatment_and_control_groups),** mitte ainult enne-pärast võrdlust, mida tööstuse tõusev baasjoon võib segada.
- **Enda teatatud ajasääst on üksi nõrk signaal.** Siduge see objektiivsete tsükliaja ja kvaliteedi andmetega.
- **Mõõtke kogu kulu, sealhulgas ülevaatuse ja parandamise aega,** mitte ainult genereerimise kiirust.
- **Erinevad ülesanded ja erinevad insenerid võivad kogeda väga erinevat tehisintellekti abi väärtust.** Vältige ühte segatud organisatsiooniülest numbrit, mis varjab seda erinevust.

## Soovitused

### Ehitage tõeline võrdlus, mitte ainult enne-pärast hetkvõte

Võimaluse korral võrrelge tulemusi tehisintellekti abi kasutava rühma ja seda mittekasutava võrreldava rühma vahel samal perioodil, selle asemel et võrrelda ainult oma organisatsiooni enne-pärast numbreid, mis ei suuda eristada tehisintellekti abi mõju ühestki muust samaaegsest muutusest (teema 1.6 segava muutuja ettevaatus kehtib otse). Kus tõeline võrdlusrühm on ebapraktiline, võrrelge vähemalt pikema ajaloolise baasjoonega (kontrolldiagramm teema 1.6 järgi), mitte ühe enne-pärast hetkvõttega, mis on haavatav keskmisele taandumise või seostamata samaaegsete muutuste suhtes.

### Mõõtke tsükliaega ja kvaliteeti koos, mitte kunagi ainult tehisintellekti abi kiiruse väidet

Rakendage teemade 2.6 ja 2.10 distsipliini otse: jälgige, kas tehisintellekti abiga töö liigub tsükliaja etappides kiiremini, ja samal ajal, kas selle töö muudatuste ebaõnnestumise määr või läbilipsanud defektide määr (teema 5.1) liigub vales suunas. Tõeline tootlikkuse kasv näitab kiiremat tsükliaega stabiilse või paraneva kvaliteediga; vale kasv näitab kiiremat tsükliaega halveneva kvaliteediga, täpselt see kaubandus, mille eest teema 7.1 hoiatas, avastatud siin sama seotud mõõdikute distsipliini kaudu, mida raamat läbivalt rakendab.

### Kaasake ülevaatuse ja parandamise aeg kogu kuluarvestusse

Tehisintellekti genereeritud kood, mida on kiirem toota, kuid aeglasem üle vaadata, või mis nõuab pärast esialgset genereerimist rohkem parandamist ja ümbertöötamist, ei pruugi kogu torujuhet mõõtes näidata mingit netotsükliaja paranemist, isegi kui esialgne koodi genereerimise samm tundus üksikinsenerile dramaatiliselt kiirem. Mõõtke kogu tsükliaja ahelat (teema 2.6), mitte ainult kodeerimise etappi, et seda ausalt tabada, selle asemel et tunnustada tehisintellekti abi tajutud, kuid mittetäieliku kiiruse tunde põhjal.

### Käsitlege enda teatatud ajasäästu lähtehüpoteesina, mitte järeldusena

Arendaja enda teade „see säästis mulle tunni" on kasulik esialgse signaalina ja kvalitatiivse kontekstina (teema 5.3 kombineeritud kvantitatiivne ja kvalitatiivne lähenemine kehtib siin samuti), kuid see on allutatud samadele meenutamise ja soovitavuse kalduvustele, mille eest teema 1.5 hoiatab igasuguste enda teatatud andmete puhul, ega ütle midagi allavoolu ülevaatuse ega parandamise kulu kohta. Kasutage enda teatamist hüpoteeside loomiseks selle kohta, kus tehisintellekti abi aitab kõige rohkem, seejärel kinnitage need hüpoteesid objektiivsete tsükliaja ja kvaliteedi andmete vastu, enne kui teete kindla järelduse.

### Segmenteerige mõõtmine ülesande tüübi järgi ja vältige ühte segatud numbrit

Tehisintellekti koodiabi annab tõenäoliselt väga erinevat väärtust rutiinsete hästi mõistetud ülesannete ja tõeliselt uudse keeruka probleemilahenduse puhul. Mõõtke ja teatage ülesandekategooriate kaupa, mitte ühe segatud organisatsiooniülese keskmisena, mis võib varjata, et abi annab ühes kategoorias tugevat väärtust, teises aga vähe või isegi negatiivset, teavet, mille segatud arv täielikult hägustaks.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ainult enda teatatud ajasääst | Kiire, lihtne koguda | Nõrk signaal; allub kallutusele; eirab allavoolu ülevaatuse kulu |
| Ainult enne-pärast võrdlus | Lihtne seadistada | Segatud iga muu samaaegse muutuse või tööstusülese trendiga |
| Tõeline võrdlusrühm | Tugevaim, kõige kaitstavam tõend | Raskem korraldada; täieliku kasutuselevõtu puhul ei pruugi olla võimalik |
| Ülesannete järgi segmenteeritud tulemuste mõõtmine | Paljastab, kuhu väärtus tegelikult koondub | Nõuab detailsemat jälgimist ja liigitamise vaeva |

Keskne pinge on **mõõtmise rangus versus praktiline teostatavus**. Tõeline kontrollitud võrdlusrühm on tugevaim tõend, kuid on sageli ebapraktiline, kui tööriist on juba kogu organisatsioonis kasutusele võetud ilma kõrvale jäetud kontrollrühmata; enda teatatud muljed on kiired ja lihtsad, kuid üksi nõrgad. Lahendage pinge, kasutades tugevaimat võrdluskujundust, mida teie tegelik kasutuselevõtt võimaldab, võimaluse korral tõelist kontrollrühma varase piloodi faasis, muidu ajaloolise baasjoone kontrolldiagrammi, ning käsitledes enda teatamist hüpoteeside genereerimise tööriistana, mitte viimase sõnana, olenemata sellest, millise võrdluskujunduse lõpuks kasutate.

## Küsimused meeskonnaga arutamiseks

1. **Kas meil oli tehisintellekti tööriistade kasutuselevõtu hindamiseks tõeline võrdlusrühm või saaksime selle veel luua või toetume täielikult enne-pärast võrdlusele?** Kui tõelist võrdlusrühma ei loodud kunagi, arutage, kas ajaloolise baasjoone kontrolldiagramm võiks siiski anda mõistlikult range alternatiivi.

2. **Kas oleme tehisintellekti abiga töö puhul mõõtnud tsükliaega ja kvaliteeti koos või on meil ainult kiiruse väide ilma vastava kvaliteedikontrollita?** Tõmmake olemasolevad andmed ja kontrollige just seda paarimist; kui seda pole, on see lünk selle teema kõrgeima prioriteediga parandus.

3. **Kas meie tsükliaja mõõtmine tehisintellekti abiga töö puhul sisaldab ülevaatuse ja parandamise aega või ainult esialgset genereerimise sammu?** Ainult genereerimisajale rajatud kiiruse väide, mis eirab allavoolu ülevaatuse kulu, riskib selle mittetäieliku arvestuse lõksuga, mille eest see teema otse hoiatab.

4. **Milliseid enda teatatud ajasäästu väiteid oleme kogunud ja kas oleme mõnda neist objektiivsete andmete vastu kinnitanud?** Valige konkreetne sageli korratav väide ja kontrollige, kas objektiivsed andmed seda tegelikult toetavad.

5. **Kas meie praegune mõõtmine segab kõik ülesandetüübid üheks numbriks või teame, millised konkreetsed töökategooriad näevad tugevaimat tehisintellekti abi väärtust?** Kui segab, arutage, mida võiks paljastada ülesannete järgi segmenteeritud jaotus, mida praegune number varjab.

6. **Kui peaksime täna kahtlevale finantsosapoolele kaitsma oma tehisintellekti tööriistainvesteeringut tõenditega, mitte muljega, mida me tegelikult näidata suudaksime?** See konkreetne test toob pinnale lõhe selle vahel, mida teie organisatsioon praegu usub tehisintellekti abi väärtuse kohta ja mida ta tegelikult tõenditega näidata suudab.

## Sektori vaade

**Idufirma.** Ametlik võrdlusrühma uuring on väikeses mahus tavaliselt ebapraktiline, kuid isegi lihtne aus enne-pärast pilk tsükliajale ja defektimäärale, selle asemel et toetuda puhtalt sellele, kui palju kiiremana töö tundub, annab tähendusrikkalt usaldusväärsema signaali kui mulje üksi.

**Väikeettevõte.** Keskendage mõõtmisvaev kõigepealt oma kõige väärtuslikumale ja korduvamale ülesandekategooriale, kus tehisintellekti abi väärtus on kõige tõenäolisemalt selge ja mõõdetav, selle asemel et üritada põhjalikku hindamist igat liiki töö kohta, mida teie väike meeskond teeb.

**Suurettevõte.** Tõeline kontrollitud võrdlus varases piloodi faasis enne täielikku organisatsiooniülest kasutuselevõttu on siin sageli saavutatav ja väärib teadlikku korraldamise vaeva, sest annab palju kaitstavamad tõendid suuremahulise tööriistainvesteeringu otsuseks, mis tavaliselt järgneb edukale piloodile.

**Valitsus.** Avaliku tehnoloogia kulutamise otsused, sealhulgas tehisintellekti tööriistade hange, seisavad sageli silmitsi erilise kontrolliga ja võivad nõuda ametlikku tasuvuse põhjendust (teema 5.5). Ehitage selle teema soovitatud mõõtmisdistsipliin algusest peale igasse piloodi faasi, sest range dokumenteeritud hindamismetoodika tugevdab lõpliku rahastus- või hankejuhtumi märkimisväärselt.

## Näited

**Ettevõte.** Tarkvarafirma võttis tehisintellekti koodiabilise teadliku piloodina kasutusele pooltes inseneriameeskondades, hoides teist poolt ühe kvartali jooksul enne täielikku kasutuselevõttu võrdlusrühmana. Piloodirühm näitas tõelist statistiliselt tähendusrikast tsükliaja paranemist hästi määratletud rutiinseid osi sisaldavate ülesannete puhul, kuid ei näidanud mõõdetavat paranemist ja näitas veidi kõrgendatud ülevaatuse iteratsioonide arvu (teema 2.9) keeruka uudse arhitektuuritöö puhul. See ülesannete järgi segmenteeritud leid, mis oli nähtav ainult tõelise võrdluskujunduse ja ülesandekategooriate jaotuse tõttu, viis ettevõtte suunama tehisintellekti abi kasutuselevõtu sõnumi ja koolituse spetsiaalselt nendele ülesandekategooriatele, kus see näidatavalt aitas, selle asemel et esitada seda ühtlase tootlikkuse tõusuna kogu töös.

**Valitsus.** Föderaalamet, mis piloteeris tehisintellekti koodiabi osale oma moderniseerimisprogrammi meeskondadele, toetus algul enda teatatud ajasäästu küsitlustele, mis näitasid entusiastlikke ühtlaselt positiivseid vastuseid. Järgnenud objektiivne analüüs, mis võrdles tsükliaega ja läbilipsanud defektide määra piloodimeeskondade ja sarnaste süsteemikomponentidega töötava võrreldava mittepiloodi kohordi vahel, leidis, et objektiivne tsükliaja paranemine oli päris, kuid märgatavalt väiksem, kui enda teatatud hinnangud viitasid, ja tuvastas tagasihoidliku, kuid päris ülevaatuse aja kasvu, mis oli osa genereerimiskiiruse kasust nullinud, leid, mille enda teatatud andmed üksi olid täielikult märkamata jätnud. See täpsem tõenditel põhinev pilt informeeris otse tagasihoidlikumat ja kaitstavamat ärijuhtumit tööriista jätkuva laiendatud hanke kohta.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Tehisintellekti abiga arenduse range mõõtmise tasuvus on kindlad tõenditel põhinevad investeerimisotsused: organisatsioon, mis teab täpselt, kus tehisintellekti abi tõeliselt aitab, saab investeerida selle laiendamisse seal ja vältida liigset litsentsitasu ülesandekategooriates, kus see annab vähe väärtust, täpselt see ülesannete segmenteerimise teadmine, mida näitab ülaltoodud tarkvarafirma näide. See seostub otse teema 5.4 ühikuökonoomikaga ja teema 5.5 ROI distsipliiniga, sest tehisintellekti tööriistade kulu, sageli kohapõhiselt litsentsitud, vajab sama ranget tasuvuskäsitlust, mida raamat rakendab igale muule suurele inseneeriainvesteeringule.

Omamise kogukulu on analüütiline vaev tõeliste võrdluste ehitamiseks, kogu tsükliaja (sealhulgas ülevaatuse ja parandamise) mõõtmiseks ning ülesande tüübi järgi segmenteerimiseks, mis on rohkem tööd kui tarnija teatatud kasutusstatistika või enda teatatud muljete nimiväärtusel vastuvõtmine. See vaev on otse õigustatud tehisintellekti tööriistade litsentsikulu ulatusega suures organisatsioonis ja riskiga võtta muljele, mitte andmetele rajatud halvasti tõendatud kallis organisatsiooniülene kohustus.

## Antimustrid ja lõksud

- **Tehisintellekti abi mõõtmine ainult väljundi mahu või tarnija kasutusstatistika järgi:** kordab otse teema 7.1 keskset hoiatust.
- **Täielikult enda teatatud ajasäästule toetumine:** nõrk kallutusele haavatav signaal, mis on pime allavoolu ülevaatuse ja parandamise kulu suhtes.
- **Ainult genereerimiskiiruse sammu mõõtmine, eirates kogu tsükliaega:** annab tegeliku tootlikkuse mõju mittetäieliku, potentsiaalselt eksitava arvestuse.
- **Ühe segatud organisatsiooniülese numbri teatamine:** varjab väärtuse tegelikku erinevust ülesandekategooriate vahel.
- **Võrdlusrühma või ajaloolise baasjoone puudumine:** ei suuda eristada tehisintellekti abi tegelikku mõju ühestki muust samaaegsest muutusest.
- **Entusiastliku enda teatatud küsitlustulemuse pidamine suuremahulise investeerimisotsuse jaoks piisavaks tõendiks:** riskib täpselt selle lõhega, mille ülaltoodud föderaalameti näide avastas alles pärast rangema võrdluse ehitamist.

## Küpsusmudel

- **Tase 1, algatamine:** Tehisintellekti abiga arenduse väärtust hinnatakse, kui üldse, ainult enda teatatud mulje ja tarnija kasutusstatistika kaudu.
- **Tase 2, arendamine:** Mingid tsükliaja või kvaliteedi andmed on olemas, kuid tõelist võrdlusrühma ega ajaloolist baasjoont pole ja ülesannete järgi segmenteeritud analüüsi ei tehta.
- **Tase 3, standardimine:** Tõelist võrdluskujundust (kontrollrühm või ajalooline baasjoon) koos tsükliaja ja kvaliteedi seotud mõõtmisega rakendatakse järjepidevalt ülesande tüübi järgi segmenteeritult.
- **Tase 4, haldamine:** Kogu tsükliaja arvestust, sealhulgas ülevaatuse ja parandamise aega, jälgitakse; enda teatatud väiteid kinnitatakse süstemaatiliselt objektiivsete andmete vastu.
- **Tase 5, orkestreerimine:** Organisatsioonil on küps tõenditel põhinev arusaam sellest, kus tehisintellekti abi tõeliselt aitab, mis informeerib suunatud kasutuselevõttu, koolitusinvesteeringut ja hankeotsuseid näidatud kaitstava ROI-ga.

## Arutelu ideed

1. Milline tõeline võrdlus, kui üldse, on meil praeguse tehisintellekti tööriistade kasutuselevõtu kohta?
2. Kas oleme mõõtnud tsükliaega ja kvaliteeti koos või ainult kiiruse väidet?
3. Millist enda teatatud tehisintellekti abi väidet peaksime objektiivsete andmete vastu kinnitama?
4. Milline konkreetne ülesandekategooria näitab meie jaoks tugevaimat tõendit tehisintellekti abi tõelise väärtuse kohta?
5. Kas suudaksime praegu kahtlevale finantsosapoolele oma tehisintellekti tööriistainvesteeringut tõenditega kaitsta?

## Peamised järeldused

- Mõõtke tehisintellekti abiga arendust **tulemuse**, mitte väljundi mahu ega tarnija teatatud kasutusstatistika järgi.
- Kasutage **tõelist võrdlusrühma või ajaloolist baasjoont**, mitte ainult segavatele teguritele haavatavat enne-pärast hetkvõtet.
- Mõõtke **tsükliaega ja kvaliteeti koos**, sealhulgas kogu torujuhet, ülevaatuse ja parandamise aega, mitte ainult genereerimise kiirust.
- Käsitlege **enda teatatud ajasäästu hüpoteesina**, mitte järeldusena, ja kinnitage see objektiivsete andmete vastu.
- **Segmenteerige ülesande tüübi järgi**; üks segatud arv varjab, kuhu väärtus tegelikult koondub ja kuhu mitte.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (tulemuste mõõtmise distsipliin, mida see teema rakendab tehisintellekti tööriistade hindamisele).
- GitHubi uurimistöö tehisintellekti paarisprogrammeerimise ja arendaja tootlikkuse kohta (tööstusmahuline empiiriline uurimistöö tehisintellekti abiga arenduse tulemuste kohta).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck ja Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021) (mitmemõõtmeline mõõtmisdistsipliin, mida see teema rakendab konkreetsele uuele tööriistakategooriale).
- *How to Measure Anything*, Douglas W. Hubbard (kaitstavate võrdluste ehitamine ja väärtuse kvantifitseerimine tõelise määramatuse tingimustes).
