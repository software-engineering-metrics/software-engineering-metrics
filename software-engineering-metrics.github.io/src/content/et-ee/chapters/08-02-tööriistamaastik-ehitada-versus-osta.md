# 8.2 Tööriistamaastik: ehitada versus osta

## Ülevaade ja motivatsioon

Iga selle raamatu juhiseid rakendav organisatsioon seisab lõpuks silmitsi praktilise taristuotsusega: ehitada mõõdikutööriistad ise, osta kaubanduslik inseneeria analüütika platvorm või, mis praktikas on kõige levinum, mingi mõlema kombinatsioon. See teema käsitleb seda otsust sama rangusega, mida teema 5.5 rakendab igale muule inseneeriainvesteeringule: aus, teie organisatsiooni mahule, olemasolevatele andmeallikatele ja selle raamatu konkreetsetele mõõdikutele, mida te tegelikult jälgida kavatsete, spetsiifiline tasuvusanalüüs, mitte vaikevastus, mis kehtib ühtemoodi sõltumata kontekstist.

Kaubanduslik inseneeria analüütika tööriistade turg on märkimisväärselt küpsenud ja paljud platvormid pakuvad nüüd kindlat suuresti automatiseeritud instrumenteerimist DORA mõõdikutele (2. osa), pull requestide ja ülevaatuse andmetele (teema 2.9) ning üha enam arendajakogemuse küsitluste taristut (teema 3.7). See küpsus on nihutanud paljude organisatsioonide arvutust vähemalt aluskihi ostmise poole, kuid pole kõrvaldanud ehitamise valiku tõelisi eeliseid konkreetsete kohandatud vajaduste puhul, eriti tulemustelemeetria ümber, mille teema 7.4 väidab olevat nüüd mõõdikuprogrammi vajalik keskpunkt ja mis on sageli selle raamatu kõige vähem standardne ja organisatsioonispetsiifilisem mõõtmise kategooria.

Suurte meeskondade jaoks on sellel otsusel tegelikud jätkuvad eelarve- ja insenervõimsuse tagajärjed. Ettevõtted peavad sageli integreerima mõõdikutööriistad tõeliselt heterogeense pärand- ja tänapäevaste süsteemide maastiku üle, mis kujundab ehitamise ja ostmise arvutust oluliselt; valitsusorganisatsioonid seisavad sageli silmitsi hankepiirangute ning andmesuveräänsuse või turbenõuetega, mis mõjutavad oluliselt, millised kaubanduslikud valikud on üldse elujõulised, kallutades otsust mõnikord ehitamise või konkreetsete kontrollitud tarnijate poole sõltumata sellest, mida ütleks puhas tasuvusanalüüs üksi.

## Põhiprintsiibid

- **See on harva kõik-või-mitte-midagi otsus.** Enamik küpseid mõõdikuprogramme ühendab hästi standardsete mõõdikute jaoks ostetud tööriistad organisatsioonispetsiifilise tulemustelemeetria jaoks ehitatud tööriistadega.
- **Ostke hästi standardsete laialt vajatavate mõõdikute jaoks; ehitage tõeliselt organisatsioonispetsiifiliste jaoks.** DORA mõõdikud ja pull requestide analüütika on tavakaup; teie konkreetne äritulemuste korrelatsioon (teema 5.3) tavaliselt mitte.
- **Andmete omand ja teisaldatavus loevad sama palju kui funktsioonide võrdlus.** Tööriist, mis lukustab teie mõõdikuandmed, on kestev risk, mitte lihtsalt ebamugavus.
- **Integratsioonikulu alahinnatakse ehitamise ja ostmise analüüsis sageli** mõlema valiku puhul.
- **Hanke-, turbe- ja andmesuveräänsuse piirangud võivad üles kaaluda puhta tasuvusarvutuse,** eriti valitsusorganisatsioonide puhul.

## Soovitused

### Ostke tavakauba kiht: DORA, ülevaatuse ja küsitluste taristu

Küpsete laialt saadavate kaubanduslike tööriistadega mõõdikuperekondade puhul (DORA mõõdikute instrumenteerimine 2. osast, pull requestide ja koodiülevaatuse analüütika teemast 2.9 ning arendajakogemuse küsitlusplatvormid teemast 3.7) on ostmine enamikule teatud mahust väiksematele organisatsioonidele tavaliselt parem majanduslik valik, sest samaväärse taristu ehitamine dubleerib inseneerivaeva, millesse paljud tarnijad on juba tugevalt investeerinud, piiratud tõelise eristumisvõimalusega, mida oma versiooni ehitamine pakuks.

### Ehitage tõeliselt organisatsioonispetsiifilise tulemustelemeetria jaoks

Tulemusmõõdikute jaoks, mille teema 7.4 väidab peaksid olema teie mõõdikuprogrammi raskuskese (äritulemuste korrelatsioon teemast 5.3, teie konkreetse tootega seotud funktsiooni omaksvõtt teemast 5.2, teie konkreetse kulustruktuuriga seotud ühikuökonoomika teemast 5.4), on kaubanduslikud tööriistad palju vähem standardsed ega suuda sageli tabada teie organisatsiooni konkreetset äriloogikat ja andmemudelit ilma ulatusliku kalli kohandamiseta, mis võib lõpuks maksta rohkem kui samaväärse võimekuse ise ehitamine täieliku kontrolliga tulemuse üle.

### Hinnake andmete omandit ja teisaldatavust enne tarnijaga sidumist

Enne kaubandusliku lepingu allkirjastamist kinnitage, et saate eksportida kogu oma ajalooliste mõõdikute andmed kasutatavas standardses vormingus, ja mõistke, mis juhtub nende andmete ja nende ajalooga, kui vahetate tarnijat või lõpetate teenuse. Tarnijasuhe, millest on andmete [lukustumise](https://en.wikipedia.org/wiki/Vendor_lock-in) tõttu raske väljuda, on kestev organisatsiooni risk, mitte lihtsalt ebamugavus, ja see hindamine väärib sama tõsidust nagu iga muu oluline mitmeaastane taristukohustus.

### Eelarvestage integratsioonikulu realistlikult otsuse mõlemal poolel

Olenemata sellest, kas ehitate või ostate, alahinnatakse integratsioonikulu, tööriista ühendamist teie tegeliku versioonihalduse, CI/CD, intsidentide jälgimise ja ärisüsteemidega, kummagi tee esialgses planeerimises sageli. Eelarvestage see integratsioonivaev selgelt eraldi olulise reana oma ehitamise ja ostmise analüüsis, selle asemel et eeldada, et kaubanduslik tööriist töötab karbist välja minimaalse seadistusega või et kodukootud lahenduse integratsioonikulu on selle arenduskulule väike lisand.

### Arvestage hanke-, turbe- ja suveräänsuse piiranguid selgelt ja varakult

Valitsus- ja reguleeritud ettevõtteorganisatsioonide puhul võivad andmesuveräänsuse nõuded, turbesertifitseerimise vajadused ja hankeprotsessid oluliselt kitsendada või kõrvaldada teatud kaubanduslikke valikuid olenemata nende funktsioonide kvaliteedist, kallutades otsust mõnikord ehitamise või väiksema konkreetselt kontrollitud tarnijate hulga poole. Tehke need piirangud kindlaks selgelt ja hindamisprotsessi varases etapis, mitte ei avasta neid alles pärast seda, kui oluline hindamisvaev on juba läinud valikusse, mis osutub oma tegeliku võimekusega seostamata põhjustel mitte elujõuliseks.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Kaubanduslike tööriistade ostmine | Kiire kasutuselevõtt, küps funktsioonikomplekt, tarnija hooldatud | Vähem kohandatav organisatsioonispetsiifiliste tulemusmõõdikute jaoks; võimalik lukustumine |
| Sisemiste tööriistade ehitamine | Täielikult kohandatud, täielik andmete omand ja kontroll | Oluline jätkuv inseneeriainvesteering; dubleerib vaeva tavakauba mõõdikute puhul |
| Hübriid: ostke tavakauba kiht, ehitage tulemuste kiht | Tasakaalustab kulutõhususe tõelise kohandamisega seal, kus see enim loeb | Nõuab integratsioonitööd ostetud ja ehitatud komponentide sidusaks ühendamiseks |
| Kõige ostmine, sealhulgas tulemustelemeetria, ulatusliku tarnijakohandamise kaudu | Üks tarnijasuhe, võib-olla lihtsam hange | Võib muutuda sama kalliks kui ehitamine väiksema lõpliku kontrolliga tulemuse üle |

Keskne pinge on **kohandamisvajadus versus arenduskulu**. Mõõdikud, mis kohandamisest kõige rohkem kasu saavad (teie ettevõttega spetsiaalselt seotud tulemustelemeetria), on ka kõige kallimad hästi ehitada; mõõdikud, mis on kõige odavam osta (DORA ja ülevaatuse analüütika), on ka need, kus tõeline kohandamine loeb kõige vähem. Lahendage pinge, sobitades otsuse otse selle mustriga: ostke seal, kus standardimine teid hästi teenib, ehitage seal, kus teie konkreetne kontekst seda tõeliselt nõuab, ja eelarvestage integratsioonikulu realistlikult selle jaotuse mõlemal poolel.

## Küsimused meeskonnaga arutamiseks

1. **Kas saaksime iga selle raamatu käsitletud mõõdikuperekonna puhul kohandamisest tõeliselt kasu või teeniks standardne kaubanduslik tööriist meid sama hästi?** Käige 2. kuni 6. osa selgelt läbi ja sorteerige iga mõõdikuperekond selle konkreetse testi põhjal ostmise või ehitamise veergu.

2. **Kas oleme hinnanud oma praeguse või tulevase tarnija andmete ekspordi ja teisaldatavuse võimalusi või eeldame, et saaksime vajaduse korral lihtsalt lahkuda?** Kontrollige seda otse, selle asemel et eeldada; andmete lukustumine avastatakse sageli alles siis, kui organisatsioon tegelikult vahetada üritab.

3. **Kas meie algne ehitamise ja ostmise analüüs arvestas integratsioonikulu realistlikult või keskendus peamiselt litsentsitasudele versus arendustundidele?** Vaadake hiljutine tööriistaotsus uuesti üle ja kontrollige, kas integratsioonikulu hinnati tõeliselt või alahinnati oluliselt.

4. **Kas seisame silmitsi hanke-, turbe- või andmesuveräänsuse piirangutega, mis kõrvaldaksid teatud kaubanduslikud valikud olenemata nende funktsioonide kvaliteedist?** Tehke need piirangud selgelt kindlaks enne, mitte pärast olulise hindamisvaeva investeerimist valikutesse, mis võivad osutuda mitte elujõuliseks.

5. **Kas meie praegune tööriistamaastik on teadlik hübriid, mis sobitab ehitamise ja ostmise sinna, kus kumbki mõttekas on, või kogunes see juhuslikest eraldi mõistlikest otsustest aja jooksul?** Olge aus selle suhtes, milline muster teie praegust olukorda tegelikult kirjeldab.

6. **Mida maksaks meile vaevas ja riskis oma praeguse mõõdikutööriista tarnija vahetamine täna, kui vaja oleks?** See konkreetne küsimus testib teie tegelikku praegust kokkupuudet andmete lukustumise riskiga, kaugemale sellest, mida tarnija lepingutingimused nominaalselt lubavad.

## Sektori vaade

**Idufirma.** Ostke selles mahus tavakauba tööriistad vaikimisi; kohandatud mõõdikute taristu ehitamine on harva napi varase insenervõimsuse hea kasutus, kui DORA ja ülevaatuse mõõdikute jaoks on olemas küpsed odavad kaubanduslikud valikud. Reserveerige igasugune ehitamisvaev ühele tulemusmõõdikule (teema 5.3), mis peegeldab kõige otsemalt teie toote põhiväärtust.

**Väikeettevõte.** Enamik kaubanduslikke tööriistavalikuid skaleerub allapoole mõistlikult hästi ja on väiksematele organisatsioonidele taskukohase hinnaga; tavakauba kihi ostmine on peaaegu alati õige valik ja millegi kohandatu ehitamine on harva õigustatud, kuni teie organisatsioon on märkimisväärselt kasvanud ja tal on tekkinud tõeliselt erivajadused.

**Suurettevõte.** Selle teema soovitatud hübriidlähenemine teenib siin oma keerukuse ära: ostke tavakauba kiht mastaabis (sageli tähendusrikka läbirääkimisjõuga soodsate tingimuste jaoks) ja investeerige teadlikult organisatsioonispetsiifilise tulemustelemeetria kihi ehitamisse, sest teie äriloogika ja andmemudeli keerukus selles mahus ületab tavaliselt selle, mida üldine kaubanduslik tööriist suudab ilma ulatusliku kalli kohandamiseta mahutada.

**Valitsus.** Hankeprotsessid, turbesertifitseerimise nõuded ja andmesuveräänsuse piirangud domineerivad selle otsuse üle sageli rohkem, kui puhas funktsioonide või kulude võrdlus viitaks. Kaasake hanke- ja turbeosapooled hindamisprotsessi varakult ja olge valmis selleks, et ehitamise valik on siin tõeliselt atraktiivsem kui võrreldavas erasektori kontekstis, just nende piirangute, mitte sellepärast, et ehitamine oleks olemuslikult parem.

## Näited

**Ettevõte.** Tarkvarafirma üritas algul ehitada täielikult kohandatud mõõdikuplatvormi, mis kataks kõik mõõdikuperekonnad 2. kuni 6. osast, mitmeaastane jõupingutus, mis neelas olulise insenervõimsuse ja jäi standardsete DORA ja ülevaatuse mõõdikute puhul spetsiaalselt endiselt küpsetest kaubanduslikest pakkumistest maha. Muudetud strateegia võttis nende tavakauba mõõdikute jaoks kasutusele kaubandusliku platvormi, vabastades sisemise platvormimeeskonna keskenduma üksnes ettevõtte ärimudelile tõeliselt spetsiifilise äritulemuste korrelatsiooni ja ühikuökonoomika telemeetria (teemad 5.3, 5.4) ehitamisele, mida ükski kaubanduslik tööriist poleks karbist välja andnud. See hübriidlähenemine andis ühe aasta jooksul täielikuma ja tõelisemalt kasuliku mõõdikuprogrammi, kui kõike-ehitamise strateegia oli saavutanud kahe aastaga.

**Valitsus.** Föderaalameti kaubanduslike inseneeria analüütika platvormide esialgne hindamine leidis, et ükski saadaolev tarnija ei suutnud täita ameti andmesuveräänsuse nõudeid, mis nõudsid, et kõik inseneerimõõdikute andmed jääksid konkreetsetesse sertifitseeritud valitsuse andmekeskustesse. Ostmise valikut täielikult hülgamata tuvastas amet väiksema hulga tarnijaid, kes pakkusid valitsuse sertifitseeritud suveräänse pilve juurutusvalikuid tagasihoidliku hinnapreemiaga standardse kaubandusliku hinnaga võrreldes, ja juurutas edukalt hübriidprogrammi: ostetud tööriistad tavakauba mõõdikukihile nõutava suveräänsuse piires ja sisemiselt ehitatud tööriistad ameti konkreetsete kodanikutulemuse telemeetria vajaduste jaoks, millega ükski saadaolev kaubanduslik tarnija olenemata suveräänsuse kaalutlustest ei tegelenud.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Teadliku hübriidse ehitamise ja ostmise strateegia tasuvus on mõlema selle teema näidete illustreeritud rikkeviisi vältimine: tavakauba võimekuse ehitamisele kulutatud raisatud mitmeaastane inseneeriainvesteering, mis on turul juba odavalt olemas, ning tõeliselt organisatsioonispetsiifilise vajaduse sobimatusse kaubanduslikku tööriista surumise frustratsioon ja lõplik kohandamiskulu. Ülaltoodud ettevõtte näide näitab seda konkreetselt: hübriidlähenemine andis ühe aastaga rohkem tegelikku väärtust kui kõike-ehitamise strateegia kahega.

Kummagi tee omamise kogukulu sisaldab sageli alahinnatud integratsioonikulu ja ostetud tööriistade puhul spetsiaalselt võimaliku tarnija lukustumise jätkuvat riskikulu, kui andmete teisaldatavust pole ette lepinguliselt kinnitatud ega kaitstud. Mõlema realistlik eelarvestamine, selle asemel et keskenduda kitsalt ainult litsentsitasudele või arendustundidele, annab kummagi valiku jaoks palju täpsema kogukulu pildi.

## Antimustrid ja lõksud

- **Hästi standardsete tavakauba mõõdikute jaoks kohandatud tööriistade ehitamine:** dubleerib inseneerivaeva, millesse paljud tarnijad on juba tugevalt investeerinud.
- **Kaubanduslike tööriistade ostmine tõeliselt organisatsioonispetsiifilisele tulemustelemeetriale sobivust kontrollimata:** riskib kalli sobimatu kohandamise või rahuldamata vajadusega.
- **Andmete ekspordi ja teisaldatavuse hindamata jätmine enne tarnijaga sidumist:** riskib kestva kalli lukustumisega, mis avastatakse alles lahkuda üritades.
- **Integratsioonikulu alahindamine otsuse mõlemal poolel:** annab ebatäpse kogukulu võrdluse ja ebarealistlikud ajakavad.
- **Hanke-, turbe- või suveräänsuse piirangute eiramine hindamisprotsessi lõpuni:** raiskab hindamisvaeva valikutele, mis osutuvad võimekusega seostamata põhjustel mitte elujõuliseks.
- **Selle käsitlemine ühe kõik-või-mitte-midagi otsusena:** jätab kasutamata hübriidlähenemise, mis sobib kõige paremini enamiku organisatsioonide tegelike segavajadustega.

## Küpsusmudel

- **Tase 1, algatamine:** Tööriistaotsused tehakse juhuslikult ilma teadliku ehitamise ja ostmise analüüsita ega andmete teisaldatavuse kaalumiseta.
- **Tase 2, arendamine:** Mingi analüüs toimub, kuid integratsioonikulu alahinnatakse rutiinselt ja hübriidlähenemist teadlikult ei kaaluta.
- **Tase 3, standardimine:** Teadlik hübriidne ehitamise ja ostmise strateegia sobitab järjepidevalt tavakauba mõõdikud ostetud tööriistadega ja organisatsioonispetsiifilise tulemustelemeetria ehitatud tööriistadega.
- **Tase 4, haldamine:** Kõigi ostetud tööriistade andmete teisaldatavus on lepinguliselt kinnitatud ja kaitstud ning hanke-, turbe- ja suveräänsuse piiranguid arvestatakse selgelt ja varakult.
- **Tase 5, orkestreerimine:** Organisatsiooni tööriistamaastik peegeldab küpset teadlikku hübriidstrateegiat, mida vaadatakse korrapäraselt üle, kui kaubanduslikud pakkumised ja organisatsiooni vajadused arenevad, näidatud väärtusega nii ostetud kui ehitatud komponentidest.

## Arutelu ideed

1. Milline meie praegustest mõõdikutest saaks kõige rohkem kasu kohandamisest, mida me praegu ei saa?
2. Kas oleme kinnitanud, et suudaksime tarnija vahetamise vajaduse korral eksportida kogu oma ajalooliste mõõdikute andmed?
3. Kas meie viimane tööriistaotsus arvestas integratsioonikulu realistlikult?
4. Millist hanke-, turbe- või suveräänsuse piirangut me võib-olla alahindame?
5. Milline näeks meie konkreetse mõõdikukomplekti jaoks välja teadlik hübriidstrateegia?

## Peamised järeldused

- See on harva kõik-või-mitte-midagi; enamik küpseid programme **ühendab tavakauba mõõdikute ostetud tööriistad organisatsioonispetsiifilise tulemustelemeetria ehitatud tööriistadega**.
- **Ostke standardsete mõõdikute jaoks** (DORA, ülevaatuse analüütika, küsitluste taristu); **ehitage tõeliselt organisatsioonispetsiifilise** tulemuste mõõtmise jaoks.
- Hinnake enne tarnijaga sidumist **andmete omandit ja teisaldatavust**; lukustumine on kestev risk, mitte lihtsalt ebamugavus.
- **Eelarvestage integratsioonikulu realistlikult** otsuse mõlemal poolel; seda alahinnatakse sageli.
- **Hanke-, turbe- ja suveräänsuse piirangud** võivad üles kaaluda puhta tasuvusarvutuse, eriti valitsusorganisatsioonide puhul.

## Viited ja lisalugemine

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble ja Gene Kim (mõõdikuperekonnad, millele selle teema ehitamise ja ostmise analüüs rakendub).
- *Cloud FinOps*, J.R. Storment ja Mike Fuller (tööriistainvesteeringu otsustele kohaldatavad kuluanalüüsi põhimõtted).
- FinOps Foundationi FinOps Framework, [finops.org](https://www.finops.org/) (praktikute juhised pilve- ja SaaS-tööriistade kulude hindamiseks ja haldamiseks).
- Ameerika Ühendriikide föderaalse riski- ja autoriseerimise programmi (FedRAMP) dokumentatsioon: autoriteetsed juhised valitsuse pilvetööriistade turbe- ja suveräänsusnõuete kohta.
