# 2.8 Lean väärtusvoo mõõdikud

## Ülevaade ja motivatsioon

Iga mõõdik, mida see osa on seni käsitlenud, voo aeg, voo koormus, tsükliaeg, kasutusmäär, põlvneb palju vanemast tööriistakomplektist: klassikalise **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)** väärtusvoo kaardistamise viiest põhimõõtmisest, mis töötati välja Toyotas ja üldistati tootmises, operatsioonides ja teenuste osutamises ammu enne, kui tarkvara need omaks võttis. **Täitmisaeg (LT)** on kogu kellaaeg töö tellimisest tarnimiseni. **Protsessiaeg (PT)** on üksiku üksusega tegelemise tegelik käed-küljes aeg. **Tsükliaeg (CT)** on keskmine aeg, mis kulub voo ühe sõlme või faasi lõpetamiseks. **Täielikkuse ja täpsuse protsent (%C/A)** on üksuste osakaal, mida allavoolu meeskond saab töödelda ilma ümbertegemiseta. **Takti aeg** on maksimaalne vastuvõetav aeg üksuse lõpetamiseks, et see sobituks täpselt kliendi nõudlusega.

See teema on olemas, sest tarkvaratehnika ei leiutanud neid ideid, vaid laenas need, ja laenamine kasutas vahel samu sõnu veidi erinevate asjade kohta. Selle raamatu enda tsükliaeg (teema 2.6) mõõdab konkreetselt muudatuse insenerietappe, kodeerimine, ülevaatus, testimine, juurutus, samas kui Lean'i klassikaline CT on üldisem „keskmine aeg sõlme kohta", mida rakendatakse mis tahes protsessile. Voo aeg (teema 2.4) on selle raamatu nimetus sellele, mida Lean nimetab täitmisajaks. Vastavuse tundmine on oluline, sest Lean Six Sigma taustaga lugeja, mis on levinud tootmises, logistikas, tervishoius ja valitsustöös, kasutab täpselt neid termineid nende algses tähenduses ning tarkvarameeskond, mis ei räägi sama keelt, loovutab lihtsa tõendipõhise silla kolleegide juurde väljaspool insenerijaotist.

Suurte meeskondade jaoks on %C/A selle teema enim alakasutatud mõõdik. See püüab midagi, mida teemade 2.3 ja 2.4 voomõõdikud ei püüa: kui suur osa etapi toodangust on järgmisele etapile tegelikult kasutatav ilma tagasisaatmiseta. Mitmeetapilise väärtusvoo kohta kokku rullituna, tootmises nimetatakse seda **kumulatiivseks läbivaks saagiseks** (rolled throughput yield), näitab %C/A, kuidas ümbertegemine kuhjub nähtamatult üle üleandmiste, muster, millele pikkade mitme meeskonna torujuhtmetega ettevõtted ja mitme heakskiiduväravaga valitsusprogrammid on eriti altid ja mida nad harva otse mõõdavad.

## Põhiprintsiibid

- **Need viis mõõdikut on tarkvarast vanemad ja üldistuvad sellest kaugemale.** Need on ühine sõnavara, mida Lean Six Sigma koolitusega osapool, kes on levinud suurettevõtetes ja valitsustöös, juba vabalt räägib.
- **Terminite kokkupõrge on tõeline ja väärib selget nimetamist.** Selle raamatu tsükliaeg (teema 2.6) ja Lean'i klassikaline CT on seotud, kuid mitte identsed; dokumenteerige vastavus, et funktsioonideülesed vestlused ei räägiks vaikselt teineteisest mööda.
- **%C/A tuleb rullida kokku iga etapi üle, mitte mõõta üks kord lõpus.** Voo alguses sisse toodud ja hiljem tabatud ümbertegemine on nähtamatu mõõdikule, mida mõõdetakse ainult lõpptarnel.
- **Takti aeg raamib võimsuse planeerimise ümber nõudluse, mitte pingutuse põhjal.** Küsimus nihkub „kui kiiresti saame minna" asemel „kui kiiresti peame minema", mis seostub otse kasutusmäära (teema 2.7) ja voo koormusega (teema 2.4).
- **Need on diagnostilised, mitte edevusmõõdikud.** Igaüks on olemas, et vastata konkreetsele operatiivsele küsimusele, mitte et anda armatuurlauale muljetavaldav number.

## Soovitused

### Kaardistage oma väärtusvoog kõigi viie Lean mõõdikuga, enne kui võtate kasutusele tarkvaraspetsiifilise raamistiku

Arvutage täitmisaeg, protsessiaeg, tsükliaeg, %C/A ja takti aeg esindusliku valimi kohta tööst, mis liigub läbi teie väärtusvoo, enne kui laote peale Flow Framework'i enda mõõdikud (teemad 2.3 ja 2.4). See annab baastaseme, mida iga Lean Six Sigma kirjaoskusega osapool kohe mõistab, ning toob sageli pinnale sama ooteaja domineerimise, mida kirjeldab teema 2.5, väljendatuna sõnavaras, mis on vanem kui ükski konkreetne tarkvararaamistik ja elab selle üle.

### Rullige täielikkuse ja täpsuse protsent kokku multiplikatiivselt üle iga etapi

Mõõtke %C/A igas etapis eraldi ja korrutage seejärel etapitaseme protsendid kokku, et saada väärtusvoo kumulatiivne läbiv saagis. Kolm etappi, millest igaüks töötab eraldi 90% täielikkuse ja täpsusega, kuhjuvad kokku umbes 73%-ks, number, mis ei meenuta ühegi etapi enda aruannet ja on tavaliselt ausam. See üks arvutus on kiireim viis paljastada, kui palju ümbertegemist mitmeetapiline torujuhe tegelikult neelab.

### Seadke takti aeg selgelt päris klientide nõudluse andmetest, mitte võimsusest

Arvutage takti aeg kui saadaolev tööaeg jagatud kliendi nõudlusega selle perioodi jooksul, teadlikult sõltumatuna sellest, kui kiiresti teie meeskond juhtumisi täna töötada suudab. Võrrelge oma mõõdetud protsessiaega ja tsükliaega selle numbriga: protsessiaeg, mis jääb mugavalt alla takti aja, viitab tervele varule, samas kui tsükliaeg, mis ületab takti aega, on konkreetne kvantifitseeritud tõend võimsuse puudujäägi kohta, mitte lihtsalt tunne, et oleme maha jäänud.

### Dokumenteerige vastavus Lean'i terminite ja selle raamatu sõnavara vahel

Kus teie organisatsioon juba jooksutab väljaspool tarkvara Lean Six Sigma programmi või kus insenerijaotis annab aru selles sõnavaras vabalt kõnelevale juhtkonnale, kirjutage vastavus selgelt oma mõõdikute hartasse (teema 1.4): selle raamatu voo aeg on Lean'i täitmisaeg, selle raamatu tsükliaeg (teema 2.6) on Lean'i üldisema CT konkreetne rakendus ja selle raamatu aktiivne aeg (teema 2.5) on Lean'i protsessiaeg. See üksainus dokument ennetab korduvat vähese väärtusega vaidlust selle üle, kelle numbrid on „päris".

### Kasutage %C/A-d kaitsemõõdikuna voo kiiruse kõrval, mitte selle asemel

Paaritage kumulatiivne läbiv saagis voo kiirusega (teema 2.3) samamoodi, nagu see raamat paaritab iga kiirusemõõdiku stabiilsuse kaitsemõõdikuga. Kasvav elementide arv koos langeva kumulatiivse %C/A-ga tähendab, et väärtusvoog tarnib rohkem üksusi, mis vajavad üha enam hilisemat ümbertegemist, just selline kvaliteedita kiiruse muster, mille eest teema 1.2 hoiatab iga mõõdikuperekonda hoidma.

## Kompromissid: poolt ja vastu

| Lähenemine | Poolt | Vastu |
| --- | --- | --- |
| Ainult klassikalised Lean mõõdikud (LT, PT, CT, %C/A, takti aeg) | Universaalne sõnavara; töötab ühtviisi tarkvara- ja muude meeskondadega | Pole tarkvaraspetsiifiline; vajab inseneeriale omaste etappide jaoks tõlkimist |
| Ainult Flow Framework'i mõõdikud (teemad 2.3, 2.4) | Spetsiaalselt tarkvara väärtusvoogudele ja elemenditüüpide nähtavuseks | Lean Six Sigma koolitusega osapooltele väljaspool insenerijaotist võõras |
| Mõlemad koos dokumenteeritud selge vastavusega | Räägib mõlemat sõnavara; tugevaim funktsioonideülene sild | Nõuab eelnevat distsipliini vastavus kirja panna ja ajakohasena hoida |
| %C/A mõõdetud ainult lõpptarnel | Lihtne, üks number | Peidab voos varem sisse toodud ja tabatud ümbertegemise |

Keskne pinge on **universaalsus versus spetsiifilisus**. Klassikalised Lean mõõdikud on kohe loetavad igaühele tootmise, operatsioonide või Six Sigma kogemusega, kuid neid ei kavandatud tarkvara spetsiifilisi etappe, koodiülevaatus, automaattestimine, juurutuse heakskiit, silmas pidades. Lahendage pinge, kasutades Lean mõõdikuid funktsioonideülese ja juhtkonna vestluste ühise baassõnavarana ning Flow Framework'i enda mõõdikuid (teemad 2.3 ja 2.4) inseneriameeskondade igapäevaseks tarkvaraspetsiifiliseks diagnostiliseks tööks.

## Küsimused meeskonnaga arutamiseks

1. **Kas saaksime täna arvutada oma väärtusvoo kohta kõik viis klassikalist Lean mõõdikut või on meil neist ainult osa?** Enamikul tarkvarameeskondadel on voo aja ja tsükliaja vasted, kuid nad pole kunagi selgelt arvutanud protsessiaega, %C/A-d ega takti aega. Tehke kindlaks, millised viiest tegelikult puuduvad, enne kui eeldate, et lünk on väike.

2. **Kas oleme kunagi rullinud %C/A kokku üle oma väärtusvoo iga etapi või oleme seda mõõtnud ainult lõpptarnel?** Ainus voo lõpu mõõtmine peidab täpselt selle kuhjuva ümbertegemise, mille paljastamiseks selle teema kumulatiivse läbiva saagise arvutus on mõeldud. Proovige kokkurullimise arvutust päris andmetega.

3. **Kas teame oma takti aega, mis on arvutatud tegelikust klientide nõudlusest, ja kuidas meie mõõdetud tsükliaeg sellega võrreldub?** Enamik meeskondi pole seda võrdlust kunagi selgelt teinud, mis tähendab, et võimsuse vestlused jäävad anekdootlikuks, mitte kvantifitseerituks.

4. **Kui Lean Six Sigma koolitusega osapool väljaspool insenerijaotist küsiks meie tsükliaja kohta, kas oleksime kindlad, et mõtleme sama mida tema?** Selle raamatu tsükliaeg (teema 2.6) ja Lean'i klassikaline CT on seotud, kuid mitte identsed. Arutage, kas see eristus on teie organisatsioonis kunagi põhjustanud tõelist arusaamatust.

5. **Kas meie kumulatiivne läbiv saagis on kunagi olnud märkimisväärselt madalam kui ühegi üksiku etapi enda teatatud %C/A?** Kui te pole kokkurullimist kunagi arvutanud, arutage, mida ootaksite leidvat, ja kontrollige seda siis päris andmete vastu.

6. **Kas meie organisatsioonis juba jooksutatakse väljaspool tarkvara Lean'i või Six Sigma programmi, millega saaksime joonduda, selle asemel et hoida eraldi ühendamata sõnavara?** Paljudel ettevõtetel ja valitsusasutustel on see taristu juba olemas; kontrollige, kas insenerijaotis on kunagi sellega tegelikult ühendust võtnud.

## Sektori vaade

**Idufirma.** Täielik Lean väärtusvoo kaardistamine tasub selles mahus harva tseremooniat, kuid takti aega tasub mitteametlikult mõista: teadmine ligikaudu, kui kiiresti meeskond tegelikult peab liikuma, et sobituda päris klientide nõudlusega, mitte meelevaldse sisemise tempoga, ennetab nii võimsuse liiga varast üleehitamist kui ka alaehitamist, kui kasv saabub.

**Väikeettevõte.** %C/A on siin viiest mõõdikust kohe kõige kasulikum, sest vastab otse küsimusele „kui suur osa meie tarnitust tuleb uuesti teha", küsimus, mida omanikud ja väikesed meeskonnad tunnevad teravalt, kuigi sellele pole alati numbrit külge pandud. Jälgige seda mitteametlikult ühe või kahe kriitilise protsessi kohta, enne kui investeerite midagi keerukamasse.

**Suurettevõte.** Siin teenib klassikaline Lean sõnavara oma leiba, sest suurettevõtted jooksutavad väga sageli juba Lean Six Sigma programmi operatsioonides, tootmisega piirnevates üksustes või jagatud teenustes ja sama keelt rääkiv insenerijaotis saab kohe usaldusväärse silla nende funktsioonidega, selle asemel et põhjendada nullist eraldi ainult tarkvarale mõeldud mõõdikukomplekti.

**Valitsus.** Valitsusasutustel, eriti regulatiivsete, tootmisega piirnevate või logistikafunktsioonide juurtega, on sageli juba olemas Lean'i või protsessiparenduse mandaadid. Digiteenuse väärtusvoo raamistamine samade klassikaliste terminitega, täitmisaeg, protsessiaeg, %C/A, takti aeg, mida ameti protsessiparenduse büroo juba kasutab, on sageli kiireim viis tarkvara moderniseerimisele tõelise institutsionaalse toe saamiseks.

## Näited

**Ettevõte.** Tootmisettevõtte sisene tarkvaraüksus oli aastaid näinud vaeva, et saada oma inseneerimõõdikuid tõsiselt võetud operatsioonijuhtkonnalt, kes valdas tehasepõrandalt Lean Six Sigmat. Üksuse tarnetorujuhtme ümberraamimine samade viie klassikalise mõõdikuga, täitmisaja, protsessiaja, tsükliaja, %C/A ja takti aja arvutamine tarkvara väärtusvoo kohta, tegi üksuse numbrid esimest korda kohe operatsioonijuhtkonnale loetavaks. Kumulatiivse läbiva saagise arvutus torujuhtme nelja etapi üle paljastas tegeliku %C/A 61%, tunduvalt alla ühegi etapi enda teatatud numbri, mis sai tõendusbaasiks ümbertegemise vähendamise algatusele, mida operatsioonijuhtkond rahastas sama kvartali jooksul.

**Valitsus.** Osariigi transpordiameti digiteerimisloa meeskond, mis andis aru pikaajalise Lean'i protsessiparenduse bürooga asutusele, polnud kunagi seda bürood kaasanud, sest tema enda mõõdikud kasutasid tarkvaraspetsiifilist keelt, mida büroo ära ei tundnud. Pärast loamenetluse väärtusvoo tõlkimist täitmisajaks, protsessiajaks ja %C/A-ks tuvastas protsessiparenduse büroo, et meeskonna tegelik piirang polnud inseneride kiirus, vaid allavoolu juriidilise ülevaatuse etapp, mis jooksis loanõudlusega võrreldes tunduvalt alla oma tegeliku takti aja, leid, millele büroo oli kohe valmis tegutsema, sest see oli raamitud tuttavates terminites.

## Ärianalüüs: motivatsioonid, ROI ja TCO

Klassikalise Lean sõnavara omaksvõtu tasuvus selle raamatu tarkvaraspetsiifiliste mõõdikute kõrval on usaldusväärne kohene sild protsessiparenduse oskusteabe ja rahastuseni, mis suurorganisatsioonis sageli juba mujal olemas on. Ülaltoodud tootmisettevõtte näide, ümbertegemise vähendamise rahastuse kindlustamine samas kvartalis, kui ümberraamimine tegi põhjenduse loetavaks, on muster, mida selle teema lähenemine usaldusväärselt annab: taipamine polnud uus, kuid sõnavara, mis tegi selle õigele publikule tegutsemiskõlblikuks, oli.

Omamise kogukulu on väike: need viis mõõdikut ei vaja uut instrumenteerimist peale selle, mida teemad 2.4 kuni 2.6 juba koguvad, pluss %C/A ümbertegemise liigitust, mis on tavaliselt lihtne täiendus olemasolevale defektide ja voo elementide jälgimisele (teema 2.2). Põhiinvesteering on tõlge, selle raamatu terminite ja Lean'i klassikaliste vastavuse kirjapanek, mis tasub end ära juba esimesel korral, kui see ennetab funktsioonideülest arusaamatust.

## Antimustrid ja lõksud

- **%C/A mõõtmine ainult lõpptarnel:** selle teema südames olev mängimisvektor. Meeskond võib teatada kõrget lõppetapi %C/A-d, samal ajal kui varasemad etapid toodavad vaikselt ümbertegemist, mis parandatakse enne, kui keegi seda mõõdab, tehes kogu väärtusvoo tervema välimusega, kui see on. Kaitsemeede on rullida %C/A multiplikatiivselt kokku üle iga etapi, kumulatiivse läbiva saagise arvutus, ja auditeerida perioodiliselt iga etapi „täieliku ja täpse" määratlust, et see ei saaks aja jooksul vaikselt kitseneda.
- **Eeldus, et selle raamatu tsükliaeg ja Lean'i klassikaline CT tähendavad täpselt sama:** tekitab tõelist funktsioonideülest segadust, kui kaks sõnavara kohtuvad ilma dokumenteeritud vastavuseta.
- **Takti aja seadmine praegusest võimsusest, mitte päris klientide nõudlusest:** nurjab mõõdiku eesmärgi, mis on paljastada lõhe nõudluse ja võimsuse vahel, mitte kinnitada juba olemasolevat tempot.
- **Klassikaliste Lean mõõdikute käsitlemine iganenuna pärast tarkvaraspetsiifilise raamistiku omaksvõttu:** viskab ära usaldusväärse tõendipõhise silla protsessiparenduse oskusteabe juurde, mis võib organisatsioonis juba olemas olla.
- **Mujal organisatsioonis olemasoleva Lean Six Sigma programmi eiramine:** loovutab rahastuse, oskusteabe ja institutsionaalse usaldusväärsuse, mille tarnemõõdikute ümberraamimine ühises keeles võiks avada.
- **%C/A esitamine ilma seda voo kiirusega paaritamata:** laseb kasvaval läbilaskevõime numbril varjata langevat ümbertegemise määra, sama kaitsemõõdiku lünk, mille eest see raamat kogu aeg hoiatab.

## Küpsusmudel

- **Tase 1, algatamine:** Ühtegi viiest klassikalisest Lean mõõdikust ei arvutata; tarnet arutatakse viiteta täitmisajale, protsessiajale või %C/A-le.
- **Tase 2, arendamine:** Täitmisaega ja tsükliaega jälgitakse mitteametlikult, kuid protsessiaega, %C/A-d ega takti aega ei arvutata ning vastavust selle raamatu sõnavaraga pole.
- **Tase 3, standardimine:** Kõiki viit klassikalist mõõdikut arvutatakse järjepidevalt ning vastavus selle raamatu voo ja tsükliaja sõnavaraga on dokumenteeritud ühises mõõdikute hartas.
- **Tase 4, haldamine:** Kumulatiivne läbiv saagis arvutatakse väärtusvoo iga etapi üle ning takti aega võrreldakse mõõdetud tsükliajaga, et võimsuse lünki selgelt kvantifitseerida.
- **Tase 5, orkestreerimine:** Organisatsioon on ühendanud tarkvara tarne mõõdikud mujal äris olemasoleva Lean'i või Six Sigma programmiga ja suudab näidata konkreetseid investeeringu- või protsessiotsuseid, mis tehti, sest ühine sõnavara muutis taipamise mitte-inseneride publikule tegutsemiskõlblikuks.

## Arutelu ideed

1. Kas saaksime täna arvutada oma väärtusvoo täitmisaja, protsessiaja, tsükliaja, %C/A ja takti aja?
2. Mis oleks meie kumulatiivne läbiv saagis, kui korrutaksime iga etapi %C/A kokku?
3. Kas meie organisatsioon jooksutab juba Lean'i või Six Sigma programmi, millega me pole inseneerimõõdikuid kunagi ühendanud?
4. Kuidas meie mõõdetud tsükliaeg võrreldub päris klientide nõudlusest arvutatud takti ajaga?

## Peamised järeldused

- Viis klassikalist Lean mõõdikut, **täitmisaeg, protsessiaeg, tsükliaeg, täielikkuse ja täpsuse protsent ning takti aeg**, on tarkvarast vanemad ja jäävad Lean Six Sigma koolitusega osapoolte ühiseks sõnavaraks.
- Selle raamatu enda **voo aeg ja tsükliaeg vastavad Lean'i täitmisajale ja klassikalisele CT-le, kuid pole nendega identsed**; dokumenteerige vastavus selgelt, et vältida funktsioonideülest segadust.
- Teema keskne mängimisvektor on **%C/A mõõtmine ainult lõpptarnel**; kaitsemeede on rullida see multiplikatiivselt kokku üle iga etapi kumulatiivseks läbivaks saagiseks.
- **Takti aeg raamib võimsuse ümber päris klientide nõudluse**, mitte olemasoleva tempo põhjal, ja paaritub otse kasutusmäära (teema 2.7) ja voo koormusega (teema 2.4).
- Tarkvara tarne ümberraamimine klassikaliste Lean terminitega on sageli kiireim viis ühenduda suurorganisatsioonis juba olemasoleva **protsessiparenduse oskusteabe ja rahastusega**.

## Viited ja lisalugemine

- Rother, Mike ja John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P. ja Daniel T. Jones. *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones ja Daniel Roos. *The Machine That Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill, 2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988.
