# 6.0 Sissejuhatus 6. osasse: töökindluse, käitamise ja turbemõõdikud

Teine osa käsitles, kuidas muudatus jõuab commit'ist tootmisse; see osa käsitleb seda, mis juhtub, kui see seal määramatult töötab tegelikes tingimustes, mida meeskond ei saa täielikult kontrollida. Töökindluse, käitamise ja turbemõõdikud on koht, kus tarkvaratehnika lubadused kohtuvad püsiva tegelikkusega: mitte „kas see juurutus õnnestus", vaid „kas see süsteem töötab edasi öö öö järel, koormuse all, rünnaku all ja valverotatsiooni pinge all, mis peab olema jätkusuutlik aastaid, mitte ainult järgmise intsidendi jaoks".

Selle osa neli teemat järgivad teadlikku kaart. Teenusetaseme indikaatorid ja eesmärgid (teema 6.1) loovad sõnavara ja eesmärkide seadmise distsipliini, millest sõltub kõik muu selles osas. Intsidendimõõdikud (teema 6.2) mõõdavad, mis juhtub, kui sellest eesmärgist mööda lastakse. Valve ja võimsuse mõõdikud (teema 6.3) mõõdavad eesmärgi täitmise hoidmise inimlikku ja taristukulu. Turbe ja haavatavuste mõõdikud (teema 6.4) laiendavad sama töökindluse distsipliini erinevale, kuid tihedalt seotud riskile: mitte „kas see läheb iseenesest rikki", vaid „kas keegi paneb selle meelega rikki minema". Kõik neli teemat jagavad raamatu keskset distsipliini: nimetage mõõdik, nimetage, kuidas seda mängitakse, ja siduge see kaitsemõõdikuga, mis selle mängimise tabab.

Suurte meeskondade jaoks on selle osa mõõdikud koht, kus inseneeria lubadused muutuvad lepingulisteks ja valitsuskontekstis mõnikord juriidilisteks. Ettevõtted kirjutavad teenusetaseme lepinguid teema 6.1 tutvustatud mõõdikute vastu koos tõeliste rahaliste karistustega nende täitmata jätmise eest; valitsusorganisatsioonid käitavad kriitilist avalikku taristut, kus töökindluse või turbe rikkel on tagajärjed, mis ulatuvad palju kaugemale ühe ettevõtte bilansist. See osa suhtub sellesse kaalu läbivalt tõsiselt.

## Selle osa teemad

- **6.1 Teenusetaseme indikaatorid, eesmärgid ja veaeelarved:** sõnavara ja eesmärkide seadmise distsipliin, mis on kogu saidi töökindluse inseneeria aluseks, ning kuidas veaeelarve muudab töökindluse kulutatavaks hallatavaks ressursiks, mitte saavutamatuks absoluudiks.
- **6.2 Intsidendimõõdikud: tuvastamine, reageerimine ja taastumine:** mõõtmine, kui kiiresti organisatsioon märkab rikket, reageerib sellele ja lahendab selle, ning süüdistamisvaba distsipliin, mis hoiab selle mõõtmise ausana.
- **6.3 Valve, võimsuse ja tegevuskoormuse mõõdikud:** töökindluse hoidmise inimlik ja taristukulu ning miks jätkusuutmatu valvekoormus ilmneb lõpuks töökindluse probleemina.
- **6.4 Turbe- ja haavatavuste halduse mõõdikud:** sama distsiplineeritud kaitsemõõdikuga seotud lähenemise laiendamine turberiskile, haavatavuse avastamisest parandamiseni.

## Kuidas need teemad omavahel seostuvad

Teema 6.1 paneb aluse, millele ehitab iga hilisem selle osa teema: ilma selge teenusetaseme eesmärgita pole küsimustel „kui hull see intsident oli" (teema 6.2) ega „kas meie valvekoormus on jätkusuutlik" (teema 6.3) ühist võrdluspunkti, mille suhtes mõõta. Teema 6.2 intsidendimõõdikud on tegelikus mõttes teema 6.1 tutvustatud veaeelarve kulutamise kirje; teema 6.3 mõõdab inimsüsteemi jätkusuutlikkust, mis vastutab selle kulutamise hoidmise eest eelarve piires; ja teema 6.4 rakendab sama eesmärgi ja eelarve mõtteviisi turbehoiakule, mis mõõtmata jäetuna kipub saama tähelepanu ainult reageerivalt pärast intsidenti, mitte ennetavalt.

See osa seostub otse tagasi 2. osaga: DORA muudatuste ebaõnnestumise määr ja ebaõnnestunud juurutuse taasteaeg (mõlemad käsitletud teemas 2.10) on vastavalt selle osa intsidendimõõdikute eelindikaator ja üks juhtum. Samuti seostub see edasi 8. osaga, kus armatuurlaua ja programmi küpsuse juhised toetuvad tugevalt selle osa veaeelarve mudelile kui läbitöötatud näitele abstraktse eesmärgi (töökindlus, turve) muutmisest konkreetseks jälgitavaks mitte absoluutseks eesmärgiks, mida meeskond saab tegelikult päevast päeva juhtida.
