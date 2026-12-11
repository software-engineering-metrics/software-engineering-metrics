# 1.5 Andmeallikad ja instrumenteerimine

## Ülevaade ja motivatsioon

Mõõdik on ainult nii usaldusväärne kui selle all olevad andmed, ja enamik mõõdikuprogramme kulutab armatuurlaudade kujundamisele palju rohkem pingutust kui neid toitva torujuhtme kontrollimisele. See on tagurpidi. Kaunilt kujundatud diagramm, mis on ehitatud ebajärjekindlale, enesearuandlusele toetuvale või vaikselt katki olevale instrumenteerimisele, on halvem kui puuduv diagramm, sest näib vale olles autoriteetne. See teema räägib ilutust alusest, mida ülejäänud raamat eeldab: kust insenerandmed tegelikult tulevad, millal usaldada automaatset instrumenteerimist enesearuandluse asemel ja millised andmekvaliteedi vead muudavad mõõdiku vaikselt kehtetuks, enne kui keegi märkab.

Tarkvaratehnika andmed pärinevad käputäiest allikatüüpidest, igaühel oma usaldusväärsuse omadused. Versioonihaldus ja [CI/CD](https://en.wikipedia.org/wiki/CI/CD) torujuhtmed toodavad objektiivseid, ajatempliga ja raskesti võltsitavaid kirjeid sellest, mis tegelikult juhtus. Piletisüsteemid ja projektihaldustööriistad toodavad kirjeid, mis sõltuvad sellest, et inimesed uuendaksid olekut õigesti ja õigeaegselt, mida nad teevad sageli ebajärjekindlalt. Küsitlused toodavad enesearuandlusandmeid, mis on hindamatud asjade puhul, mida ükski süsteem ei näe, näiteks rahulolu, kuid mida mõjutavad mälunihe ja sotsiaalne soovitavus. Jälgitavusplatvormid toodavad süsteemitaseme telemeetriat, mis on objektiivne, kuid katab ainult instrumenteeritut. Teadmine, millisesse kategooriasse mõõdiku andmed kuuluvad, ütleb, kui palju seda usaldada ja milliseid rikkerežiime jälgida.

Ettevõtte ja valitsuse mahus andmekvaliteedi probleemid kuhjuvad, sest vahemaa andmete päritolu ja nende lõpliku kasutuse vahel armatuurlaual kasvab läbi mitme süsteemi, integratsiooni ja teisenduse. Väli, mis tähendab allikasüsteemis üht, võib aruandluskihti jõudes tähendada pisut muud, ja keegi allavoolu ei märka, sest number näib endiselt usutav. Instrumenteerimise õigesti tegemine on vähem põnev kui raamistike õigesti tegemine, kuid see on alus, millel seisab kõik muu selles raamatus.

## Põhiprintsiibid

- **Eelistage instrumenteerimist enesearuandlusele seal, kus süsteem näeb sündmust otse.** Torujuhtme juurutuse ajatempel on usaldusväärsem kui meeskonna enda teatatud juurutuste arv.
- **Kasutage enesearuandlust ainult selle jaoks, mida otse näha ei saa.** Rahulolul, tajutud hõõrdumisel ja heaolul pole süsteemipõhist asendust; küsige otse ja kujundage küsitlus hästi (teema 3.7). Reserveerige enesearuandlus just sellele kategooriale.
- **Igal mõõdiku andmel on allikasüsteem, kogumismeetod ja teadaolev rikkerežiim.** Dokumenteerige kõik kolm, mitte ainult määratlus.
- **Andmekvaliteet laguneb vaikselt.** Torujuhe, mis töötas aasta tagasi õigesti, võib täna vaikselt katki olla, ja armatuurlaud kuvab valet numbrit kaebamata.
- **Instrumenteerige tõe allikas, mitte tõlke järel.** Iga hüpe sündmuse ja armatuurlaua vahel on võimalus tähendusel nihkuda.

## Soovitused

### Kaardistage iga mõõdik enne usaldamist selle tegeliku allikasüsteemiga

Nimetage iga armatuurlaua mõõdiku kohta konkreetne süsteem, mis toodab alussündmuse: CI/CD torujuhe juurutussündmustele, versioonihalduse server commitide ja liitmiste sündmustele, intsidentide jälgija katkestuste kirjetele, küsitlusplatvorm enda teatatud rahulolule. Kui te ei oska täpset süsteemi nimetada, ei tea te tegelikult, kust number tuleb, ega saa selle usaldusväärsust hinnata. See kaardistamine on teema 1.4 juhtimisharta eeltingimus, mitte eraldi harjutus.

### Instrumenteerige sündmuse, mitte aruande juures

Usaldusväärseimad andmed püüavad sündmuse automaatselt selle toimumise hetkel: torujuhe salvestab juurutuse selle lõpetamise hetkel, versioonihaldus liitmise selle maandumise hetkel. Andmed, mis sõltuvad sellest, et inimene mäletaks hiljem olekuvälja uuendada, märkides pileti „valmis" või logides juurutuse käsitsi tabelisse, kaotavad täpsust seda enam, mida kaugemal on need tegelikust sündmusest ja mida hõivatum vastutaja on. Seal, kus automaatne sündmus on olemas, eelistage seda inimese teatatud asendusele sama fakti kohta.

### Reserveerige küsitlused selle jaoks, mida saab öelda ainult inimene

Mõnda asja ei saa süsteemitelemeetriast tõesti näha: kas insener tunneb, et tema töö on tähendusrikas, kas protsess tundub frustreeriv, kas läbipõlemisrisk kasvab. Need nõuavad otse küsimist ja hästi kavandatud küsitlus (teema 3.7 käsitleb mehaanikat) on õige tööriist. Viga on kasutada enesearuandlust asjade jaoks, mida süsteem saaks otse näha, näiteks paluda inseneridel hinnata oma juurutussagedust, selle asemel et see torujuhtmest võtta, mis toob objektiivsetesse andmetesse tarbetut müra ja nihet.

### Ehitage andmekvaliteedi kontrollid torujuhtmesse endasse

Käsitlege mõõdikutorujuhtmeid sama rangusega kui tootmiskoodi: lisage automaatsed kontrollid, mis märgistavad, kui allikas lõpetab andmete saatmise, kui välja jaotus ootamatult nihkub või kui loendus kukub ootamatult nulli. Armatuurlaud, mis kuvab vananenud või katkiseid andmeid vaikselt nagu need oleksid ajakohased, on halvem kui armatuurlaud, mis näitab nähtavalt „andmed pole saadaval", sest esimene murendab usaldust nähtamatult, teine aga ütleb vähemalt tõtt oma piirangute kohta.

### Dokumenteerige kogumismeetod määratluse kõrval

Mõõdiku määratlus („muudatuste täitmisaeg") pole ilma kogumismeetodita täielik (mõõdetud versioonihalduses esimese commiti ajatemplist torujuhtme tootmisjuurutuse ajatemplini, jättes välja hotfix-harud). Kaks meeskonda sama määratlusega, kuid erinevate kogumismeetoditega toodavad ikkagi võrreldamatuid numbreid. Kirjutage mõlemad teema 1.4 mõõdikute hartasse ja käsitlege kummagi muutmist muudatusena, mis nõuab sama dokumenteeritud ülevaatust.

## Kompromissid: poolt ja vastu

| Allika tüüp | Poolt | Vastu |
| --- | --- | --- |
| Automaatne torujuhtme instrumenteerimine (CI/CD, versioonihaldus) | Objektiivne, ajatempliga, raske võltsida, väike jooksev pingutus | Ehitamiseks ja hooldamiseks vaja inseneritöö eelinvesteeringut |
| Piletisüsteemi ja projektihalduse andmed | Laialdaselt saadaval, meeskondadele tuttavad | Sõltuvad inimeste hoolikusest; sageli meeskondade vahel ebajärjekindlad |
| Küsitlused ja enesearuandlus | Ainus allikas subjektiivsele kogemusele (rahulolu, heaolu) | Mälunihe, sotsiaalse soovitavuse nihe, vastamisväsimus |
| Jälgitavus- ja telemeetriaplatvormid | Rikas, reaalajas, süsteemitaseme signaal | Katab ainult selgelt instrumenteeritu; mahus võib olla kallis |

Keskne pinge on **objektiivsus versus katvus**. Automaatne instrumenteerimine on usaldusväärseim allikas, kuid ei näe üldse subjektiivset kogemust, küsitlused aga jõuavad just selleni, mida automatiseerimine ei saa, kuid kannavad tegelikku nihkeriski. Lahendage pinge, kasutades automaatset instrumenteerimist kõikjal, kus sündmust saab otse näha, ja reserveerides enesearuandluse konkreetselt ja ainult selleks, mis tõesti nõuab inimeselt küsimist, mitte kunagi laisa asendusena andmetele, mida süsteem oleks võinud anda.

## Küsimused meeskonnaga arutamiseks

1. **Kas oskame nimetada viie olulisima mõõdiku täpse allikasüsteemi ja kogumismeetodi või eeldame määratlust, teadmata, kust andmed tegelikult tulevad?** See on üllatavalt levinud lünk: mõõdik võetakse kasutusele raamistikust või tarnija vaikearmatuurlaualt ja praeguses meeskonnas ei tea keegi, milline süsteem alusandmeid toodab või kuidas. Jälgige igaüks rühmaharjutusena päritoluni.

2. **Millised meie mõõdikud toetuvad enesearuandlusele millegi puhul, mida süsteem näeks otse, ja mida võtaks selle asendamine päris instrumenteerimisega?** Enda teatatud juurutuste arv, enda teatatud töötunnid ja enda hinnatud tsükliaeg on kõik levinud näited vale andmeallika kasutamisest millegi jaoks, mida automatiseerimine püüaks usaldusväärsemalt. Tuvastage need ja asendage esmalt suurima panusega.

3. **Kuidas me teaksime, kui üks meie andmetorujuhtmetest oleks vaikselt katki läinud?** Enamik organisatsioone avastab katkise mõõdikutorujuhtme alles siis, kui keegi märkab ebausutavat numbrit, mis võib võtta kuid. Arutage, kas mõnel teie torujuhtmel on täna automaatsed tervisekontrollid, ja kui ei, millistel neid kõige enne vaja on.

4. **Kus on süsteemidevaheline tõlge muutnud mõõdiku tähendust, ilma et keegi seda teadlikult oleks otsustanud?** Väli, mis tähendab allikasüsteemis üht, võib pärast integratsiooni või migratsiooni tähendada pisut muud, ja tekkiv number võib näida usutav, olles vale. Käige läbi oma kõige tagajärjekama mõõdiku täielik andmetee ja otsige tõlkepunkte.

5. **Kas dokumenteerime mõõdikute hartas kogumismeetodeid, mitte ainult määratlusi?** Kaks meeskonda võivad jagada mõõdiku nime ja määratlust, arvutades seda erinevatest kogumismeetoditest, andes võrreldamatuid numbreid. Auditeerige valim oma hartadest just selle lünga suhtes.

6. **Kuidas eristame päris trendi andmekvaliteedi artefaktist, kui number ootamatult liigub?** Mõõdiku järsk nihe on sageli esimene märk kas tegelikust muutusest või katkisest torujuhtmest, ja nende eristamiseks peab andmeallikat piisavalt hästi tundma, et kiiresti uurida. Arutage meeskonna tegelikku protsessi viimase seletamatu mõõdikunihke puhul.

## Sektori vaade

**Idufirma.** Väikese tehnoloogiapinuga saab enamik mõõdikuid tulla otse CI/CD pakkujalt, versioonihalduse serverist ja kergest küsitlustööriistast, ilma kohandatud torujuhtmeid ehitamata. Risk on jätta vahele isegi põhilised tervisekontrollid, sest meeskond liigub kiiresti; viieminutiline automaatkontroll, et andmeallikas saadab endiselt sündmusi, on odav kindlustus pimesi lendamise vastu.

**Väikeettevõte.** Toetuge olemasolevate tööriistade sisseehitatud aruandlusele, selle asemel et ehitada kohandatud andmetorujuhtmeid, mida teil pole suutlikkust hooldada. Olge selged, millised numbrid tulevad automaatsüsteemidest ja millised on hinnangud, mille keegi tabelisse trükib, sest neil on väga erinev usaldusväärsus, isegi kui need lõpuks samale lehele satuvad.

**Suurettevõte.** Andmekvaliteedi probleemid kuhjuvad integratsioonide, migratsioonide ja äriüksuste piiride üleselt. Investeerige kõige tagajärjekamate mõõdikute jaoks tsentraliseeritud, hästi jälgitud andmetorujuhtmetesse, ehitage automaatsed andmekvaliteedi kontrollid tavapraktikaks ja auditeerige mitte ainult määratlusi, vaid ka kogumismeetodeid, kui võrdlete mõõdikuid äriüksuste vahel.

**Valitsus.** Andmete päritolul võib olla õiguslik ja auditikaal: avaldatud tulemusnäitaja võib pidada üle elama mitte ainult väärtuse, vaid kogu kogumisahela välise auditi. Dokumenteerige andmete sugupuu selgelt, säilitage ajaloolised kogumismeetodi kirjed ka pärast metoodika muutumist ja olge valmis näitama täpselt, kuidas number tekkis, mitte ainult mida see praegu näitab.

## Näited

**Ettevõte.** Finantsteenuste ettevõtte insenerijuhtkond oli jälginud „muudatuste täitmisaega" kaks aastat, enne kui avastas, et kaheksateist kuud varem toimunud andmetorujuhtme migratsioon oli vaikselt vahetanud ajatempli allika esimeselt commitilt pull requesti loomisele, lühendades näiliselt täitmisaega keskmiselt mitme tunni võrra kõigis meeskondades, ilma et keegi oleks muutust märganud või heaks kiitnud. Parandus kehtestas andmekvaliteedi kontrolli, mis võrdles iga mõõdiku jaotust nädalast nädalasse ja märgistas statistiliselt ebatavalised nihked inimesele ülevaatamiseks, püüdes järgmise aasta jooksul veel kaks vaikset torujuhtme probleemi.

**Valitsus.** Transpordiameti avalik teenuse töökindluse armatuurlaud toetus automaatse anduritelemeetria ja piirkondlike büroode käsitsi sisestatud intsidendiaruannete segule. Audit leidis, et väiksema personalivõimekusega piirkonnad teatasid süstemaatiliselt väikestest intsidentidest vähem, mitte ebaaususe tõttu, vaid lihtsalt sellepärast, et käsitsi sisestus võistles ajas pakilisema tööga, mistõttu avaldatud töökindluse näitaja oli parem kui tegelikkus just nendes piirkondades, kus alarahastatud hooldus ei tohtinud märkamata jääda. Ameti parandus asendas käsitsi intsidentide sisestuse võimaluse korral anduritega käivitatud automaatlogimisega ja lisas avaldatud näitaja kõrvale dokumenteeritud hinnangu käsitsi aruandluse katvuse kohta.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Kindla instrumenteerimise tasuvus on enesekindlus: andmeid usaldav juhtkond saab nende põhjal otsustavalt tegutseda, aga vaikselt katki läinud torujuhtmega kõrvetada saanud meeskond hakkab kahtlema igas numbris, mis aeglustab iga mõõdikutest sõltuvat otsust. See usalduse kaotus on kallis ja raske parandada ning selle taastamine võtab sageli palju kauem, kui oleks maksnud algne instrumenteerimisinvesteering.

Hea instrumenteerimise omamise kogukulu hõlmab usaldusväärsete torujuhtmete ehitamise eelnevat inseneritööd ja andmekvaliteedi jälgimise jooksvat kulu, millesse mõlemasse on lihtne alainvesteerida, sest kumbki ei anna oma nähtavat armatuurlaua plaati. See alainvesteerimine on näiline kokkuhoid: kuude jooksul halbade andmete põhjal otsuste tegemise järel katkise torujuhtme avastamise hind on palju suurem kui tervisekontrollide ehitamine, mis oleksid selle esimesel päeval püüdnud.

## Antimustrid ja lõksud

- **Numbri usaldamine allikasüsteemi teadmata:** raamistikust või tarnija vaikest võetud mõõdik, mille puhul keegi ei jälgi, kust andmed tegelikult tulevad.
- **Selle enda teatamine, mida süsteem näeks otse:** toob objektiivsetesse andmetesse tarbetut müra ja nihet.
- **Automaatsete andmekvaliteedi kontrollide puudumine mõõdikutorujuhtmel:** vaikselt katki torujuhe võib kuude kaupa märkamatult valesid numbreid näidata.
- **Ainult määratluse, mitte kogumismeetodi dokumenteerimine:** sama mõõdikunimega meeskonnad võivad ikkagi arvutada võrreldamatuid numbreid.
- **Armatuurlaud, mis kuvab „0" või vananenud andmeid ajakohasena, ilma allika rikke märkuseta:** halvem kui nähtav „andmed pole saadaval" teade.
- **Alarahastatud piirkonnad või meeskonnad, mis käsitsi sisestuse koormuse tõttu süstemaatiliselt alateatavad:** andmekvaliteedi lünk, mis korreleerub just kõige rohkem tähelepanu vajavate valdkondadega.

## Küpsusmudel

- **Tase 1, algatamine:** Keegi ei suuda mõõdikut usaldusväärselt allikasüsteemini jälgida; torujuhtmetel pole tervisekontrolle ja rikked jäävad märkamata.
- **Tase 2, arendamine:** Mõnel mõõdikul on dokumenteeritud allikad, kuid kogumismeetodid on ebajärjekindlad ja andmekvaliteedi kontrollid parimal juhul juhuslikud.
- **Tase 3, standardimine:** Iga juhitav mõõdik dokumenteerib allikasüsteemi ja kogumismeetodi; automaatseid torujuhtmeid eelistatakse enesearuandlusele kõikjal, kus sündmust saab otse näha.
- **Tase 4, haldamine:** Automaatsed andmekvaliteedi kontrollid jälgivad iga tagajärjekat torujuhet, märgistavad anomaaliad ülevaatamiseks ning andmete sugupuu on dokumenteeritud ja auditeeritav.
- **Tase 5, orkestreerimine:** Organisatsioon käsitleb andmekvaliteeti esmaklassilise inseneridistsipliinina oma seire ja intsidendireageerimisega ning suudab nõudmisel näidata iga avaldatud mõõdiku täielikku päritolu.

## Arutelu ideed

1. Kas suudame kolme tähtsaima mõõdiku täpse allikasüsteemini jälgida kohe, selles koosolekul?
2. Millised meie praegused mõõdikud toetuvad enesearuandlusele millegi puhul, mida süsteem saaks otse mõõta?
3. Kas mõnel meie mõõdikutorujuhtmel on täna automaatsed tervisekontrollid?
4. Millal avastasime viimati vaikselt katkise andmetorujuhtme ja kui kaua see oli vale olnud?
5. Kus tekitab käsitsi andmesisestus lünga teatatud ja tegeliku reaalsuse vahel?

## Peamised järeldused

- Eelistage **automaatset instrumenteerimist** enesearuandlusele seal, kus süsteem näeb sündmust otse; reserveerige enesearuandlus tõeliselt subjektiivsele kogemusele.
- Iga mõõdik vajab dokumenteeritud **allikasüsteemi ja kogumismeetodit**, mitte ainult määratlust.
- Andmekvaliteet **laguneb vaikselt**; ehitage automaatsed kontrollid torujuhtmesse, selle asemel et katkemist juhuslikult avastada.
- Instrumenteerige **sündmuse juures**, mitte tõlke järel, et vähendada nihet toimunu ja armatuurlaual näidatu vahel.
- Vaikselt katkise torujuhtme hind, kuude kaupa halbade andmete põhjal tehtud otsused, ületab kaugelt tervisekontrollide hinna, mis oleksid selle püüdnud.

## Viited ja lisalugemine

- *Observability Engineering*, Charity Majors, Liz Fong-Jones ja George Miranda (instrumenteerimise ja telemeetria kavandamise põhimõtted).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (DORA mõõdikute taga olev instrumenteerimise lähenemine).
- *Data Quality: The Accuracy Dimension*, Jack E. Olson (mõõdikutorujuhtmetele rakendatavad andmekvaliteedi mõisted).
- *How to Measure Anything*, Douglas W. Hubbard (mõõtmismeetodid suuruste jaoks, mida näib raske otse näha).
