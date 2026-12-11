# 4.6 Dokumentatsiooni ja teadmiste mõõdikud

## Ülevaade ja motivatsioon

See teema lõpetab 4. osa, mõõtes, kas koodibaasi ohutuks hooldamiseks vajalikud teadmised on tegelikult dokumenteeritud ja leitavad, mitte ainult, kas dokumentatsioon on kusagil tehniliselt olemas. Teema 3.5 käsitles suhtlust ja koostööd arendajakogemuse murena; see teema käsitleb sama aluseks olevat küsimust, teadmiste kättesaadavust, koodi poolelt: kas uuel inseneril või olemasoleval, kes töötab võõra koodiga, on ohutu muudatuse tegemiseks vajalik olemas või elavad need teadmised ainult kahaneva hulga kauaaegsete inimeste peades?

Mõõtmise väljakutse on siin tõeliselt raske, raskem kui enamikul selle raamatu teistel mõõdikutel, sest dokumentatsiooni kvaliteet ja kasulikkus on olemuslikult subjektiivsemad kui katvuse protsent või keerukuse skoor. Selle teema lähenemine on mõõta kasulikkuse, mitte olemasolu asendajaid: kui sageli dokumentatsiooni tegelikult kasutatakse, kui sageli küsitakse korduvalt sama küsimust hoolimata dokumenteeritud vastusest ja kui kaua võtab süsteemiga võõra inimese tootlikuks saamine. Ükski neist asendajatest pole üksi täiuslik, kuid koos annavad need palju ausama pildi kui vikilehtede või README-failide arvu loendamine koodibaasis.

Suurte meeskondade jaoks kuhjuvad selle teema mured organisatsiooni töösuhete pikkuse ja voolavusega viisil, mida on lihtne alahinnata, kuni kriis sunnib küsimuse tõstatama: aastaid samade kahe inseneri hooldatud süsteem võib toimida täiesti hästi peaaegu ilma kirjaliku dokumentatsioonita kuni hetkeni, mil mõlemad insenerid lahkuvad sama aasta jooksul, mil organisatsioon avastab, et teadmisi polnud kunagi kusagile püsivasse paika kirja pandud. Süsteemide tüüpiliselt pikema eluea ja idufirmast vähem kindla personali järjepidevusega ettevõtted ja valitsusorganisatsioonid kannavad seda riski teravamalt kui enamik.

## Põhiprintsiibid

- **Dokumentatsiooni olemasolu pole sama mis dokumentatsiooni kasulikkus.** Mõõtke, kas see tegelikult aitab, mitte ainult, kas see on olemas.
- **Korduvad küsimused hoolimata dokumenteeritud vastustest paljastavad leitavuse, mitte dokumenteerimisvaeva probleemi.** Rohkem sisu pole alati lahendus.
- **Sisseelamise aeg tootliku panuseni on tugev praktiline asendaja** teadmiste üldisele tervisele, seostudes otse teema 3.5 koostöö mõõdikutega.
- **Ainult inimeste peades elavad teadmised on kestvuse risk,** mitte stabiilne jätkusuutlik seisund, kui hästi see praegu ka toimiks.
- **Dokumentatsioon laguneb.** Aasta tagasi täpne leht võib nüüd aktiivselt eksitada ja aegumist ennast tuleb jälgida.

## Soovitused

### Jälgige dokumentatsiooni kasutust ja aegumist, mitte ainult olemasolu

Kus teie dokumentatsiooniplatvorm seda toetab, jälgige, kui sageli lehti tegelikult vaadatakse, ja eraldi, kui kaua on möödas lehe viimasest uuendamisest võrreldes sellega, kui sageli selle kirjeldatud aluseks olev süsteem on muutunud (siin on teema 4.3 muutlikkuse andmetega ristkontroll otse kasulik). Lehte, mis kirjeldab süsteemi, mis on lehe viimasest muutmisest oluliselt muutunud, tuleks pidada tugevaks kandidaadiks aktiivselt eksitava, mitte lihtsalt kasutu sisu kohta, ja see aegumise signaal väärib vähemalt sama palju tähelepanu kui selle jälgimine, kas dokumentatsioon üldse olemas on.

### Jälgige korduvaid küsimusi leitavuse signaalina

Kui sama küsimust küsitakse korduvalt meeskonna vestluskanalis või sisseelamise ajal, hoolimata sellest, et dokumenteeritud vastus on kusagil tehniliselt olemas, paljastab see muster leitavuse probleemi (vastus pole seal, kust inimesed seda loomulikult otsivad), mitte dokumenteerimisvaeva probleemi, mida rohkem kirjutamist parandaks. Jälgige korduvaid küsimusi selgelt ja kasutage neid, et prioriseerida olemasoleva sisu ümberkorraldamist või paremat esiletoomist rohkema kirjutamise ees.

### Mõõtke sisseelamise aega esimese tähendusrikka iseseisva panuseni

See mõõdik, mida teema 3.5 tutvustas koostöösignaalina, on koodi poolelt sama hästi dokumentatsiooni ja teadmiste tervise signaal. Järjepidevalt lühike ettearvatav sisseelamise aeg viitab tõeliselt kättesaadavatele täpsetele teadmistele; pikk väga muutlik aeg, eriti selline, mis sõltub tugevalt sellest, milline konkreetne inimene juhtub uut meeskonnaliiget sisse töötama, viitab ohtlikult üksikute mällu koondunud teadmistele, mitte püsival kirjalikul kujul olemasolevatele.

### Tehke dokumenteerimata kriitiliste teadmiste alad selgelt kindlaks ja seadke need prioriteediks

Ristkontrollige oma teadmiste koondumise andmed (teema 3.5 [bussiteguri](https://en.wikipedia.org/wiki/Bus_factor) analüüs) dokumentatsiooni katvusega: bussiteguriga üks süsteem ilma tähendusrikka dokumentatsioonita on tõsine kuhjuv risk, mis väärib prioriteetset tähelepanu sama madala bussiteguriga hästi dokumenteeritud süsteemi ees, sest dokumentatsioon annab vähemalt osalise leevenduse, kuni pühendatud järglane välja õpetatakse.

### Käsitlege dokumentatsioonivõlga kategooriana oma tehnilise võla mahajäämuses

Selle asemel et jälgida dokumentatsiooni lünki eraldi mitteametlikult, põimige olulised dokumentatsiooni lüngad samasse nähtavasse kvantifitseeritud mahajäämusesse, mida kirjeldab teema 4.5, eriti kriitiliste väikese bussiteguriga süsteemide puhul, et dokumenteerimistöö võistleks prioriseeritud võimsuse pärast õiglaselt, selle asemel et seda alatasa edasi lükata madalama staatusega ülesandena võrreldes koodile suunatud võla parandamisega.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Dokumentatsiooni mõõtmise puudumine | Väike üldkulu | Teadmiste risk jääb nähtamatuks, kuni kriis sunnib avastama |
| Dokumentatsiooni olemasolu loendamine (lehtede arv, README olemasolu) | Lihtne, kerge teatada | Ei ütle midagi kasulikkuse, täpsuse ega leitavuse kohta |
| Kasutuse ja aegumise jälgimine | Paljastab tegeliku kasulikkuse ja lagunemise | Nõuab dokumentatsiooniplatvormi analüütikat ja pidevat ülevaatuse distsipliini |
| Sisseelamise aeg asendajana | Praktiline, konkreetne, seostub otse tegeliku ärimõjuga | Kaudne; sisseelamise kiirust mõjutavad ka muud tegurid peale dokumentatsiooni |

Keskne pinge on **mõõdetavus versus tähendus**. Dokumentatsiooni olemasolu on triviaalselt lihtne loendada ja ütleb peaaegu mitte midagi kasulikku; tõeline kasulikkus, kas keegi suudab tegelikult vajaduse korral leida dokumenteeritud teadmised ja neile toetuda, on see, mis tegelikult loeb, kuid seda on raskem otse mõõta. Lahendage pinge, kasutades selle teema soovitatud asendajaid, kasutusmustreid, aegumist muutlikkuse suhtes, korduvaid küsimusi ja sisseelamise aega koos, aktsepteerides, et ükski pole täiuslik, kuid nende kooskõla on palju tähendusrikkam kui olemasolu loendus üksi.

## Küsimused meeskonnaga arutamiseks

1. **Kas meie kõige kriitilisema, väikseima bussiteguriga süsteemi kohta on tegelikult olemas tähendusrikas täpne dokumentatsioon või viiks lahkuv asjatundja suurema osa tegelikest teadmistest endaga kaasa?** See on selle teema keskse mure teravaim ja konkreetseim versioon; vastake sellele ausalt kõigepealt oma ainsa riskantseima süsteemi kohta.

2. **Millist küsimust küsitakse meie meeskonna vestluses korduvalt, hoolimata sellest, et dokumenteeritud vastus on kusagil olemas?** Kui suudate kohe ühe nimetada, on see leitavuse probleem, mida tasub otse parandada, tõenäoliselt olemasoleva sisu ümberkorraldamise või parema esiletoomisega, mitte rohkema kirjutamisega.

3. **Kui kaua võttis meie kõige värskemal uuel meeskonnaliikmel esimese tähendusrikka iseseisva panuseni jõudmine ja kuidas see võrreldus talle eelnenud meeskonnaliikmega?** Suur seletamatu varieeruvus inimeste vahel viitab sageli teadmistele, mis sõltuvad tugevalt sellest, kes juhtub kedagi sisse töötama, mitte püsivale kättesaadavale dokumentatsioonile.

4. **Millal me viimati kontrollisime, kas mõni dokumentatsioonitükk on endiselt täpne võrreldes sellega, kui palju aluseks olev süsteem on kirjutamisest saadik muutunud?** Kui aus vastus on „me ei kontrolli seda süstemaatiliselt", on aegumise risk tõenäoliselt suurem, kui keegi praegu eeldab.

5. **Kas meie tehnilise võla mahajäämus (teema 4.5) sisaldab dokumentatsiooni lünki või lükatakse dokumenteerimistööd alatasa edasi madalama staatusega ülesandena võrreldes koodiparandustega?** Kontrollige tegelikku mahajäämust ja vaadake, kas dokumentatsioonivõlg on nähtav ja võistleb prioriseeritud võimsuse pärast või on sisuliselt nähtamatu.

6. **Mida maksaks meile, kui üks või kaks inimest, kes mõistavad meie kõige kriitilisemat ja halvimini dokumenteeritud süsteemi, lahkuksid sama aasta jooksul?** Sellele konkreetsele ebamugavale küsimusele tasub vastata ausalt, selle asemel et käsitleda riski abstraktse või ebatõenäolisena.

## Sektori vaade

**Idufirma.** Ametlikud dokumentatsiooni mõõdikud on väikese meeskonnaga, kus teadmised levivad pideva otsese vestluse kaudu, tavaliselt ebavajalikud. Jälgida tuleb sama bussiteguri koondumist, mille eest hoiatab teema 3.5, nüüd rakendatuna konkreetselt dokumentatsioonile: kui meeskond kasvab üle suuruse, kus kõik räägivad iga päev, muutub mitteametlikult hästi toiminud dokumenteerimata teadmine tõeliseks kohustuseks.

**Väikeettevõte.** Seadke prioriteediks kõigepealt oma ainsa kõige kriitilisema, kõige vähem varundatud süsteemi dokumenteerimine, kasvõi mitteametlikult, selle asemel et üritada põhjalikku dokumentatsiooni kõige kohta. Lühike täpne dokument, mis katab teie riskantseima üksiku rikkepunkti, annab rohkem tegelikku väärtust kui lai, kuid pinnapealne katvus kõikjal.

**Suurettevõte.** Dokumentatsiooni aegumine ja leitavus skaleeruvad siin mõlemad halvasti, sest suurorganisatsioon kogub dokumentatsiooni paljudes meeskondades ja platvormidel kiiremini, kui keegi suudab seda ajakohasena või järjepidevalt korraldatuna hoida. Investeerige dokumentatsiooniplatvormi analüütikasse, et jälgida kasutust ja aegumist mastaabis, ja käsitlege dokumentatsioonivõlga oma organisatsiooniüleses võlamahajäämuses esmaklassilise kategooriana.

**Valitsus.** Avalikus sektoris levinud pikad töösuhted võivad peita tõsise dokumenteerimata teadmiste riski näilise stabiilsuse taha, sest viisteist aastat sama inimese hooldatud süsteem võib toimida täiesti hästi kuni hetkeni, mil see inimene pensionile läheb. Käsitlege dokumentatsiooni tervist selgelt tegevuse järjepidevuse küsimusena, mis on otse seotud tööjõu ja järelkasvu planeerimisega, mitte pelgalt inseneeria meeldivusena.

## Näited

**Ettevõte.** Finantsteenuste ettevõte avastas seostamata ümberkorralduse käigus, et tema põhilisel riskiarvutusmootoril polnud peale mõne aegunud koodikommentaari tähendusrikast dokumentatsiooni ning kaks seda kõige paremini mõistnud inseneri määrati korraga uuele algatusele ümber. Olulise ajasurve all tehtud erakorraline dokumenteerimistöö tõmbas välja ja salvestas kriitilised teadmised enne ümbermääramise jõustumist, kuid protsess võttis mitu nädalat pühendatud vaneminseneri aega, mida oleks saanud hajutada järkjärgulisemalt ja odavamalt, kui dokumentatsiooni tervist oleks jälgitud ja ennetavalt prioriseeritud, mitte avastatud hädaolukorrana.

**Valitsus.** Osariigivalitsuse aastakümneid vanale juhtumihaldussüsteemile oli aastate jooksul kogunenud märkimisväärne dokumentatsioon, kuid leitavuse audit leidis, et uued meeskonnaliikmed ei leidnud järjepidevalt asjakohast olemasolevat dokumentatsiooni ja küsisid meeskonnakanalites korduvalt samu käputäit küsimusi, küsimusi, millele tegelikult oli juba kusagil ameti laialivalguvas halvasti korraldatud dokumentatsiooniplatvormis vastatud. Selle asemel et sisu juurde kirjutada, investeeris amet olemasoleva dokumentatsiooni ümberkorraldamisse ning otsingu- ja navigatsioonistruktuuri parandamisse ja järelküsitlus näitas mõõdetavat korduvate küsimuste vähenemist ja uute töötajate teatatud tähendusrikkalt kiiremat sisseelamiskogemust, lisamata ainsatki uut sisulehte.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Dokumentatsiooni tervise teadliku mõõtmise ja juhtimise tasuvus on välditud kriisi kulu: ülaltoodud finantsteenuste näide näitab erinevust ennetava järkjärgulise teadmiste püüdmise ja plaanimata personaliliikumise sunnitud kalli kokkusurutud hädaolukorra jõupingutuse vahel. Dokumenteerimata kriitilised teadmised on püsiv kohustus, mis ei maksa midagi nähtavalt kuni hetkeni, mil see maksab korraga väga palju.

Omamise kogukulu on enamasti selle teema soovitatud asendajate, kasutusmustrite, aegumise, korduvate küsimuste, sisseelamise aja, jälgimise distsipliin ja valmisolek põimida dokumentatsiooni lüngad prioriseeritud mahajäämusesse, selle asemel et käsitleda neid alatasa madalama staatusega kui koodile suunatud töö. See distsipliin maksab palju vähem kui finantsteenuste näite näidatud alternatiivne kriisirežiimis teadmiste väljatõmbamine.

## Antimustrid ja lõksud

- **Dokumentatsiooni olemasolu, mitte kasulikkuse loendamine:** ei ütle peaaegu midagi selle kohta, kas teadmised on vajaduse korral tegelikult kättesaadavad.
- **Korduvatele küsimustele rohkema sisu kirjutamisega vastamine leitavust kontrollimata:** tegeleb sageli täiesti vale probleemiga.
- **Dokumentatsiooni aegumise mitte kunagi kontrollimine võrreldes süsteemi muutumisega:** riskib aktiivselt eksitava aegunud sisuga.
- **Dokumentatsioonivõla käsitlemine alati madalama staatusega kui koodivõlg:** jätab selle krooniliselt tahaplaanile ja mahajäämuses nähtamatuks.
- **Näilise stabiilsuse (aastaid muutumatu süsteem) pidamine madalaks riskiks:** võib peita tõsist dokumenteerimata bussiteguri probleemi süsteemi taha, mis pole lihtsalt veel oma ainsat asjatundjat vajanud.
- **Kriitiliste dokumenteerimata teadmiste avastamine alles erakorralise personaliülemineku ajal:** kallis välditav ebaõnnestumise viis, mille ennetamiseks see teema on ehitatud.

## Küpsusmudel

- **Tase 1, algatamine:** Dokumentatsiooni tervist ei mõõdeta; teadmiste koondumise ja aegumise risk avastatakse ainult kriisi kaudu.
- **Tase 2, arendamine:** Mingi dokumentatsioon on olemas, kuid kasutuse, aegumise ega leitavuse süstemaatilist jälgimist pole.
- **Tase 3, standardimine:** Kriitiliste süsteemide kasutust ja aegumist jälgitakse ning sisseelamise aega mõõdetakse teadmiste tervise asendajana kogu organisatsioonis.
- **Tase 4, haldamine:** Dokumentatsiooni lüngad on põimitud prioriseeritud tehnilise võla mahajäämusesse, ristkontrollituna bussiteguri riskiga, et tuvastada tõsiseimad kombineeritud riskid.
- **Tase 5, orkestreerimine:** Organisatsioon tuvastab ja lahendab ennetavalt dokumenteerimata kriitiliste teadmiste riski enne, kui personaliüleminek küsimuse tõstatab, ning suudab näidata konkreetseid dokumentatsiooniinvesteeringule jälitatavaid mõõdetavaid sisseelamise või intsidentidele reageerimise paranemisi.

## Arutelu ideed

1. Mis on praegu meie tõsiseim väikese bussiteguri ja halva dokumentatsiooni kombinatsioon?
2. Millist küsimust küsitakse korduvalt hoolimata dokumenteeritud vastusest?
3. Kuidas me teaksime, kui kriitiline dokumentatsioonitükk oleks aegunud ja eksitav?
4. Kas meie tehnilise võla mahajäämus sisaldab dokumentatsiooni lünki või on need nähtamatud?
5. Mida maksaks meile, kui meie kõige halvemini dokumenteeritud süsteemi ainus asjatundja lahkuks sel aastal?

## Peamised järeldused

- Mõõtke **kasulikkust, mitte olemasolu**: kas dokumentatsioon tegelikult aitab, kasutades asendajaid nagu kasutusmustrid, aegumine ja korduvad küsimused.
- **Korduvad küsimused hoolimata dokumenteeritud vastustest** paljastavad leitavuse, mitte tingimata sisuvaeva probleemi.
- **Sisseelamise aeg tootliku panuseni** on tugev praktiline asendaja teadmiste üldisele tervisele.
- **Dokumenteerimata kriitilised teadmised on kuhjuv risk**, eriti koos väikese bussiteguriga (teema 3.5); see ei maksa nähtavalt midagi, kuni maksab korraga väga palju.
- Põimige **dokumentatsiooni lüngad oma tehnilise võla mahajäämusesse** (teema 4.5), et need võistleksid prioriseeritud võimsuse pärast õiglaselt.

## Viited ja lisalugemine

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, Jared Bhatti, Zachariah Goldberg, Ted Kubaska ja Sarah Moir (praktilised dokumenteerimispraktikad inseneriameeskondadele).
- *A Philosophy of Software Design*, John Ousterhout (dokumentatsiooni, keerukuse ja hooldatavuse seos).
- *Team Topologies*, Matthew Skelton ja Manuel Pais (koondunud ja hajutatud teadmiste mõju organisatsiooni kujundusele).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (dokumentatsioon ühe tarnetulemuslikkusega korreleeruva võimekusena).
