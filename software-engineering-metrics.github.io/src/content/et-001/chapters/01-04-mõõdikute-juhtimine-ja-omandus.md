# 1.4 Mõõdikute juhtimine ja omandus

## Ülevaade ja motivatsioon

Omanikuta mõõdik on ootel püsivaidlus. Kaks meeskonda arvutavad „aktiivseid kasutajaid" erinevalt ja kulutavad koosoleku arvude lepitamisele, selle asemel et trendi juhtida; hooldamata armatuurlaua plaat vananeb kuude kaupa vaikselt, enne kui keegi märkab; ühe meeskonna diagnoosimiseks ehitatud mõõdiku võtab teine meeskond kasutusele eesmärgil, mida algne määratlus pole kunagi toetama mõeldud. Ükski neist pole statistilises mõttes mõõtmisprobleem. See on juhtimisprobleem, ja seda saab lahendada sama distsipliiniga, mida organisatsioonid juba koodile rakendavad: selge omandus, dokumenteeritud [tõeallikas](https://en.wikipedia.org/wiki/Single_source_of_truth) ja ülevaatusprotsess.

Juhtimine pole bürokraatia iseenda pärast. See paneb mõõdikuprogrammi organisatsiooni mahuga kokkupuute üle elama. Üks meeskond saab hoida mõõdikute määratlusi kellegi peas ja parandada nihet igapäevase vestlusega. Kümnete meeskondadega organisatsioon, kus igaüks toodab ja tarbib mõõdikuid, ei saa. Juhtimiseta nihkuvad määratlused vaikselt, mõõdikud paljunevad ilma et keegi neid kärbiks, ja selleks ajaks, kui juhtkond märkab, et kaks aruannet ei ühti, on lepitamise hind juba mitu korda makstud raisatud koosolekute ja murenenud usaldusena.

Ettevõtetes ja valitsusasutustes on juhtimisel lisakaal, sest mõõdikud toidavad üha enam tegelike tagajärgedega otsuseid, eelarve jaotamist, avalikku tulemusaruandlust, hankelepinguid, mis kestavad kauem kui ükski algse armatuurlaua ehitaja. Mõõdikute harta, mis elab üle töötajate vahetumise ja mida iga uus meeskonnaliige saab lugeda ja mõista, on see, mis hoiab organisatsiooni numbrid viie aasta pärast samatähenduslikena kui täna.

## Põhiprintsiibid

- **Igal mõõdikul on täpselt üks omanik.** Jagatud omandus on omanduse puudumine; kui kõik omavad määratlust, ei hoolda seda keegi.
- **Mõõdikul on üks tõeallikas.** Kaks süsteemi, mis arvutavad sama mõõdikut erinevalt, on pinnale ootav juhtimisviga.
- **Juhtimine pannakse kirja, mitte ei jäeta suuliseks teadmiseks.** Ainult kellegi mälus elav mõõdikute harta ei ela üle tema lahkumist.
- **Pensionile saatmine on sama oluline kui kasutuselevõtt.** Terve mõõdikuprogramm kärbib sama teadlikult, kui kasvab.
- **Juhtimine skaleerub tagajärgedega, mitte mõõdikute arvuga.** Avalikku aruannet toitev mõõdik vajab rangemat juhtimist kui see, mida üks meeskond kasutab oma sprindi silumiseks.

## Soovitused

### Kirjutage mõõdikute harta iga meeskonnapiiri ületava mõõdikute komplekti jaoks

**Mõõdikute harta** on lühike elav dokument, mis sätestab mõõdikute komplekti eesmärgi, selgesõnalised mitte-eesmärgid (teema 1.1 diagnostilise ja hindava eristus kuulub siia), iga mõõdiku omaniku ja tõeallika ning ülevaatuse rütmi. Hoidke see ühel lehel. Selle raamatu kaasasoleva repositooriumi fail [mõõdikute-harta-näide.md](../examples/metrics-charter-example.md) näitab kuju. Nii lühikest hartat loetakse; poliitikadokumendiks laiali valguvat hartat mitte.

### Määrake igale mõõdikule nimeline omanik, mitte meeskond

„Platvormimeeskond omab seda mõõdikut" hajutab vastutuse, kuni keegi seda tegelikult ei hoolda. Nimetage inimene või konkreetne vastutav roll. See omanik vastutab, et mõõdiku määratlus jääks täpseks, instrumenteerimine terveks, ja vastab küsimusele „miks see number valesti paistab", kui see paratamatult tekib. Omandus võib ja peabki rolle vahetades roteeruma, kuid harta peaks alati nimetama praeguse omaniku ja mitte kunagi jätma välja tühjaks.

### Kehtestage mõõdiku kohta üks tõeallikas ja keelake paralleelne arvutamine

Kui kaks süsteemi arvutavad sama nimega mõõdikut erinevalt, näiteks ühe meeskonna „aktiivsed kasutajad" loevad sisselogimisi ja teise omad API kutseid, maksab tekkiv lahkheli lepituskoosolekutel palju rohkem kui oleks maksnud ühe tõeallika kokkuleppimine ette. Nimetage hartas iga mõõdiku autoriteetne süsteem ja käsitlege sama mõõdiku mis tahes muud arvutust kas parandatava veana või teise nimega mõõdikuna, mis tuleb ümber nimetada.

### Ehitage pensionile saatmise ülevaatus juhtimisrütmi

Mõõdikuprogramm, mis ainult lisab, kogub armatuurlaua laialivalgumist, mille põhjal keegi ei saa tegutseda (teema 1.1). Küsige igal juhtimisülevaatusel uute mõõdikute ettepanemise kõrval, millised olemasolevad pole kahe viimase tsükli jooksul ühtki otsust informeerinud ja on pensionikandidaadid. Pensionile saatmine pole ebaõnnestumine; see on sama distsipliin, mida terve koodibaas rakendab surnud koodile.

### Skaleerige juhtimise rangus tagajärgede, mitte mahu järgi

Kõik mõõdikud ei vaja sama protsessi. Mõõdik, mille üks meeskond oma sprindi silumiseks leiutab, ei vaja peaaegu mingit juhtimist peale selle, et meeskond teab, mida see tähendab. Mõõdik, mis toidab juhtkonna tulemuskaarti, avalikku tulemusaruannet või üksikisiku tasu, vajab dokumenteeritud määratlust, nimelist omanikku, auditijälge ja kinnitust enne kasutuselevõttu. Sobitage protsessi kaal sellega, mis tagajärjed on mõõdiku vale olemisel, mitte sellega, kui palju mõõdikuid on.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Formaalne juhtimine puudub | Kiire, väikese meeskonna jaoks väike üldkulu | Määratlused nihkuvad; omandus hajub; armatuurlauad valguvad kontrollimatult laiali |
| Kerge harta iga mõõdikute komplekti kohta | Odav, loetav, skaleerub organisatsiooniga | Ajakohasena hoidmine nõuab distsipliini; tähtajasurve all võib vahele jääda |
| Raske keskne mõõdikute juhtimiskogu | Tugev järjepidevus, tugev auditijälg | Uute mõõdikute kinnitamine aeglane; võib saada pudelikaelaks, millest meeskonnad mööda lähevad |
| Tagajärgede järgi skaleeritud juhtimine | Sobitab pingutuse tegeliku riskiga | Nõuab otsustusvõimet tagajärgede õigeks liigitamiseks; võib mängida panuste alahindamisega |

Keskne pinge on **järjepidevus versus kiirus**. Raske keskne juhtimine annab usaldusväärsed ja järjepidevad mõõdikud, kuid aeglustab meeskonda just siis, kui see tahab midagi kiiresti instrumenteerida, et vastata pakilisele küsimusele. Lahendage pinge, skaleerides juhtimise kaalu tagajärgedega: lubage meeskondadel oma diagnostiliseks kasutuseks vabalt instrumenteerida ja nõudke täielikku harta, omanduse ja kinnituse distsipliini alles siis, kui mõõdik ületab meeskonnapiiri või toidab hindavat või avalikku kasutust.

## Küsimused meeskonnaga arutamiseks

1. **Kas igal meeskonnapiiri ületaval mõõdikul on nimeline omanik ja kas ta tunneks end täna küsides vastutajana ära?** „Platvormimeeskond omab seda" pole vastus; konkreetne inimene või roll on. Auditeerige oma meeskondadevahelisi mõõdikuid ja kontrollige, kas nimeline omanik, kui teda üldse on, tegelikult teab, et tal see vastutus on.

2. **Kus arvutame praegu sama nimega mõõdikut kahel erineval viisil ja kui palju aega oleme lahkheli lepitamisele kulutanud?** See on suurorganisatsioonide üks kallimaid ja levinumaid juhtimisvigu ning dokumenteeritud ühe tõeallikaga täielikult ennetatav. Tooge päris näide, kui teil on, ja jälgige selle hinda.

3. **Millal saatsime viimati mõõdiku pensionile ja mis selle otsuse käivitas?** Organisatsioon, mis oskab kirjeldada ainult mõõdikute lisamist, mitte kunagi eemaldamist, kogub armatuurlauavõlga. Kui te ei mäleta ühtki pensionile saatmist, on see puudumine ise vastus.

4. **Kas meie juhtimisprotsess on proportsionaalne tagajärgedega või läbib iga mõõdik panustest hoolimata sama kaaluga ülevaatuse?** Liiga raske juhtimine väikese panusega meeskonnamõõdikul aeglustab tööd ohutuskasuta; liiga kerge juhtimine avalikku aruannet või tasuotsust toitval mõõdikul on päris risk. Kaardistage praegused mõõdikud tagajärgede järgi ja kontrollige protsessi kaalu ausalt.

5. **Mis juhtub mõõdiku omandusega, kui selle ehitanud inimene vahetab rolli või lahkub?** Ainult ühe inimese peas olev mõõdikute harta kaob koos temaga. Testige seda, valides mõõdiku ja küsides, kas uus töötaja suudaks ainult kirjalikust dokumentatsioonist mõista selle määratlust, tõeallikat ja eesmärki.

6. **Kuidas me teaksime, kui mõõdiku määratlus oleks vaikselt muutunud?** Muudatus numbri arvutamises ilma nime muutmise või ajaloomärkmeta on peaaegu nähtamatu, kuni keegi võrdleb vanu ja uusi andmeid ja leiab seletamatu katkestuse. Arutage, kas teie mõõdikutel on praegu mingit laadi muudatuslogi.

## Sektori vaade

**Idufirma.** Formaalne juhtimine on tavaliselt liiast viieliikmelisele meeskonnale, kus kõik juba teavad, mida iga number tähendab. Üks distsipliin, mida tasub siiski varakult kasutusele võtta, on iga mõõdiku ühe omaniku kirjalik nimetamine, sest see maksab peaaegu mitte midagi ja väldib segadust, kui esimesed uued töötajad liituvad ja hakkavad küsima, mida number tähendab.

**Väikeettevõte.** Juhtimine tähendab siin peamiselt ühe tööriista valimist ja selle juurde jäämist iga mõõdiku tõeallikana, selle asemel et lasta tabelarvutustel ja platvormi sisseehitatud armatuurlaual vaikselt lahkneda. Kirjutage harta ühe ühise dokumendina, kasvõi mitteametlikuna, et uus töötaja saaks teada, mida number tähendab, ringi küsimata.

**Suurettevõte.** Siin teenib juhtimine oma leiba. Standardige määratlused äriüksuste üleselt, nõudke hartat kõige jaoks, mis toidab juhtkonna tulemuskaarti, ja ehitage pensionile saatmise ülevaatus korduvasse juhtimisrütmi, sest sellises mahus muutub armatuurlaua laialivalgumine kiiresti kalliks nii hoolduskuludes kui usaldusväärsuse kaotuses, kui kaks divisjoni raporteerivad samast asjast vastuolulisi numbreid.

**Valitsus.** Juhtimisel on siin sageli õiguslik või auditimõõde: avaldatud tulemusnäitajad võivad pidada rahuldama seadusest tulenevaid aruandlusnõudeid ja määratluse muutusel võivad olla tõelised poliitilised tagajärjed. Dokumenteerige metoodika avalikult, külmutage määratlused aruandeperioodide üleselt, kui muudatus ise pole avalikult põhjendatud, ja käsitlege mõõdiku määratluse, mitte ainult praeguse väärtuse, sõltumatut auditit püsiva juhtimispraktikana.

## Näited

**Ettevõte.** Rahvusvaheline tarkvarafirma avastas ülevõtmisjärgse integratsiooni käigus, et selle kaks suurimat äriüksust määratlesid „juurutussageduse" erinevalt: üks loendas iga tõuget testkeskkonda, teine ainult tootmisse väljalaskeid. Juhtkond oli võrrelnud kahe üksuse tarnetulemusi üle aasta numbrite abil, mis polnud tegelikult võrreldavad. Lahendus oli ettevõtteülene mõõdikute juhtimiskogu, mis avaldas ühe mõõdikumääratluste sõnastiku (peegeldatud selle raamatu teemas 9.2), nõudis igalt meeskonnalt vastavuse kinnitamist ja saatis ühe kvartaliga pensionile mitmeti mõistetavad kohalikud määratlused.

**Valitsus.** Riiklik statistikaamet, mis vastutas digiteenuste tulemusarmatuurlaua avaldamise eest, leidis, et muudatus selles, kuidas arvutati „lahendatud SLA piires", mille inseneride meeskond tegi vaikselt, parandades nende meelest viga, oli nihutanud peamist vastavusnäitajat mitme protsendipunkti võrra ilma muudatuse avaliku dokumenteerimiseta. Amet kehtestas avalikku aruannet toitva iga mõõdikumääratluse jaoks ametliku muudatuskontrolli: kavandatud muudatused nõuavad dokumenteeritud põhjendust, muudatuse kõrval avaldatud enne-ja-pärast võrdlust ja nimelise vastutava ametniku kinnitust, sulgedes lünga, mis lasi varasemal muudatusel märkamatult läbi minna.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Juhtimise tasuvus on välditud lepituskulu. Iga tund koosolekul, kus kaks meeskonda vaidlevad, kelle number on õige, on tund, mida distsiplineeritud juhtimine, üks tõeallikas ja nimeline omanik, oleks täielikult ära hoidnud. Ettevõtte mahus kuhjub see kulu kümnete meeskondade üleselt ja võib tarbida tõeliselt märkimisväärse osa juhtkonna tähelepanust probleemile, mida üheleheküljeline harta mõõdikute komplekti kohta oleks vältinud.

Kerge juhtimispraktika, harta, nimeline omanik ja perioodiline ülevaatus, omamise kogukulu on tagasihoidlik ja enamasti eelkulu. Alternatiiv, aasta pärast suure algatuse alustamist avastamine, et juhtkonna usaldatud numbrid polnud kunagi tegelikult võrreldavad, maksab dramaatiliselt rohkem nii raisatud analüüsina kui usaldusväärsuse kahjuna, kui avalikku või sisemist ajalugu tagantjärele parandatakse.

## Antimustrid ja lõksud

- **Meeskonna omandus nimelise inimese omanduse asemel:** hajutab vastutuse, kuni keegi määratlust tegelikult ei hoolda.
- **Sama nimelise mõõdiku paralleelne arvutamine:** tagab lõpuks lahkheli ja kalli lepitamise.
- **Harta, mis on olemas ainult kellegi peas:** kaob hetkel, mil see inimene rolli vahetab.
- **Mõõdikuprogramm, mis ainult lisab, mitte kunagi ei saada pensionile:** tekitab armatuurlaua laialivalgumise, mille põhjal keegi ei saa tegutseda.
- **Ühtne juhtimiskaal tagajärgedest hoolimata:** aeglustab väikese panusega tööd, kaitstes samal ajal liiga vähe suure panusega avalikke või tasuga seotud mõõdikuid.
- **Vaiksed määratluse muudatused:** mõõdiku tähendus nihkub muudatuslogita ja ajaloolised võrdlused muutuvad vaikselt kehtetuks.

## Küpsusmudel

- **Tase 1, algatamine:** Mõõdikutel pole ametlikke omanikke; määratlused elavad üksikute mälus ja nihkuvad meeskondade vahel vaikselt.
- **Tase 2, arendamine:** Mõned meeskonnad kirjutavad oma mõõdikute jaoks mitteametliku dokumentatsiooni, kuid ühist harta vormi ega meeskondadeülest järjepidevust pole.
- **Tase 3, standardimine:** Igal meeskonnapiiri ületaval mõõdikul on dokumenteeritud harta, nimeline omanik ja üks kokkulepitud tõeallikas, mida jõustatakse organisatsioonis ühtselt.
- **Tase 4, haldamine:** Korduv juhtimisrütm vaatab mõõdikute jätkuvat asjakohasust üle, saadab pensionile need, mis enam oma kohta ei teeni, ja jälgib määratluste muudatusi nähtava ajalooga.
- **Tase 5, orkestreerimine:** Juhtimine on proportsionaalne tagajärgedega, võimaluse korral automatiseeritud (mõõdikukataloog, mis märgistab dokumenteerimata või omanikuta mõõdikud), ja organisatsioon suudab nõudmisel näidata iga avaldatud numbri täielikku päritolu.

## Arutelu ideed

1. Kas uus töötaja saaks ainult dokumentatsioonist teada, mida meie kolm olulisimat mõõdikut tegelikult tähendavad?
2. Milliseid meie mõõdikuid arvutavad praegu kaks eri süsteemi erinevalt?
3. Millal saatsime viimati mõõdiku pensionile ja kuidas otsuseni jõudsime?
4. Kas meie juhtimisprotsess on raskem seal, kus tagajärg on suurim, või on see ühtne?
5. Kes omab nimeliselt meie organisatsiooni kõige tagajärjekamat avalikku mõõdikut?

## Peamised järeldused

- Iga mõõdik vajab **ühte nimelist omanikku**, mitte meeskonda, ja **ühte tõeallikat**, mitte paralleelset arvutamist.
- Kirjutage iga meeskonnapiiri ületava mõõdikute komplekti jaoks lühike elav **mõõdikute harta**, mis sätestab eesmärgi, mitte-eesmärgid, omanduse ja ülevaatuse rütmi.
- **Pensionile saatmine** on sama oluline juhtimisdistsipliin kui kasutuselevõtt; kärpige teadlikult.
- Skaleerige juhtimise rangus **tagajärgede**, mitte mõõdikute arvu järgi: raskem protsess avalikele, hindavatele või tasuga seotud mõõdikutele.
- Mõõdiku määratlus võib vaikselt nihkuda; jälgige muudatusi nähtava ajalooga, et usaldus numbri vastu elaks üle töötajate vahetumise.

## Viited ja lisalugemine

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data Governance Program*, John Ladley (mõõdikuprogrammidele rakendatavad juhtimisstruktuurid).
- *Measuring and Managing Performance in Organizations*, Robert D. Austin (organisatsiooniline düsfunktsioon mõõdikute omanduse ja kasutuse ümber).
- *Key Performance Indicators*, David Parmenter (mõõdikute omandus, määratlusdistsipliin ja ülevaatuse rütm).
- U.S. Government Accountability Office (GAO) juhised tulemuslikkuse mõõtmiseks ja GPRA Modernization Act: avaliku sektori mõõdikute juhtimine ja muudatuskontroll.
