# 8.2 Rīku ainava: būvēt pret pirkt

## Pārskats un motivācija

Katra organizācija, kas ievieš šīs grāmatas norādījumus, galu galā saskaras ar praktisku infrastruktūras lēmumu: veidot metriku rīkus iekšēji, pirkt komerciālu inženierijas analītikas platformu vai, visbiežāk praksē, kādu abu kombināciju. Šī tēma uztver šo lēmumu ar tādu pašu stingrību, ko tēma 5.5 piemēro jebkuram citam inženierijas ieguldījumam: godīga izmaksu un ieguvumu analīze, kas specifiska jūsu organizācijas mērogam, esošajiem datu avotiem un konkrētajām metrikām no šīs grāmatas, ko jūs faktiski plānojat izsekot, nevis noklusējuma atbilde, kas attiecas vienādi neatkarīgi no konteksta.

Komerciālo inženierijas analītikas rīku tirgus ir ievērojami nobriedis, un daudzas platformas tagad piedāvā stabilu, lielā mērā automatizētu instrumentēšanu DORA metrikām (2. daļa), izmaiņu pieprasījumu un pārskatīšanas datiem (tēma 2.9) un arvien biežāk izstrādātāju pieredzes aptauju infrastruktūrai (tēma 3.7). Šī brieduma pakāpe ir nobīdījusi aprēķinu daudzām organizācijām uz vismaz pamatslāņa pirkšanu, bet tā nav likvidējusi būvēšanas iespējas patiesās priekšrocības konkrētām, pielāgotām vajadzībām, īpaši attiecībā uz rezultātu telemetriju, par ko tēma 7.4 apgalvo, ka tā tagad ir metriku programmas nepieciešamais centrs, kas bieži ir vismazāk standartizētā, visvairāk organizācijai specifiskā mērījumu kategorija, ko šī grāmata aptver.

Lielām komandām šim lēmumam ir reālas, pastāvīgas budžeta un inženierijas kapacitātes sekas. Uzņēmumu organizācijām bieži jāintegrē metriku rīki pa patiesi neviendabīgu mantoto un moderno sistēmu ainavu, kas ievērojami veido būvēt pret pirkt aprēķinu; valsts organizācijas bieži saskaras ar iepirkuma ierobežojumiem un datu suverenitātes vai drošības prasībām, kas būtiski ietekmē, kuras komerciālās iespējas vispār ir dzīvotspējīgas, dažkārt noliecot lēmumu uz būvēšanu vai uz konkrētiem, pārbaudītiem pārdevējiem neatkarīgi no tā, ko tīra izmaksu un ieguvumu analīze vien ieteiktu.

## Galvenie principi

- **Tas reti ir lēmums „viss vai nekas“.** Lielākā daļa nobriedušu metriku programmu apvieno pirktus rīkus labi standartizētām metrikām ar būvētiem rīkiem organizācijai specifiskai rezultātu telemetrijai.
- **Pērciet labi standartizētām, plaši vajadzīgām metrikām; būvējiet patiesi organizācijai specifiskām.** DORA metrikas un izmaiņu pieprasījumu analītika ir preču teritorija; jūsu specifiskā biznesa rezultātu korelācija (tēma 5.3) parasti nav.
- **Datu īpašumtiesības un pārnesamība ir tikpat svarīgas kā funkciju salīdzināšana.** Rīks, kas slēdz jūsu metriku datus, ir ilgtspējīgs risks, ne tikai neērtība.
- **Integrācijas izmaksas bieži tiek nepietiekami novērtētas** būvēt pret pirkt analīzē abām iespējām.
- **Iepirkuma, drošības un datu suverenitātes ierobežojumi var atcelt tīru izmaksu un ieguvumu aprēķinu**, īpaši valsts organizācijām.

## Ieteikumi

### Pērciet preču slāni: DORA, pārskatīšanas un aptauju infrastruktūru

Metriku saimēm ar nobriedušiem, plaši pieejamiem komerciāliem rīkiem, DORA metriku instrumentēšanai (2. daļa), izmaiņu pieprasījumu un koda pārskatīšanas analītikai (tēma 2.9) un izstrādātāju pieredzes aptauju platformām (tēma 3.7), pirkšana parasti ir labāka ekonomiskā izvēle lielākajai daļai organizāciju zem noteikta mēroga, jo līdzvērtīgas infrastruktūras būvēšana dublē inženierijas piepūli, ko daudzi pārdevēji jau ir smagi ieguldījuši, ar ierobežotu patiesu diferenciāciju, kas pieejama no jūsu pašu versijas būvēšanas.

### Būvējiet patiesi organizācijai specifisku rezultātu telemetriju

Rezultātu metrikām, ko tēma 7.4 apgalvo, ka tām vajadzētu būt jūsu metriku programmas smaguma centram, biznesa rezultātu korelācijai (tēma 5.3), funkciju pieņemšanai, kas piesaistīta jūsu konkrētajam produktam (tēma 5.2), vienības ekonomikai, kas piesaistīta jūsu konkrētajai izmaksu struktūrai (tēma 5.4), komerciālie rīki ir daudz mazāk standartizēti un bieži nevar uztvert jūsu organizācijas konkrēto biznesa loģiku un datu modeli bez plašas, dārgas pielāgošanas, kas var galu galā maksāt vairāk nekā līdzvērtīgas spējas būvēšana iekšēji ar pilnu kontroli pār rezultātu.

### Novērtējiet datu īpašumtiesības un pārnesamību, pirms apņemties pārdevējam

Pirms komerciāla līguma parakstīšanas apstipriniet, ka varat eksportēt savus pilnos vēsturiskos metriku datus lietojamā, standarta formātā, un saprotiet, kas notiek ar šiem datiem un to vēsturi, ja jūs mainīsiet pārdevēju vai pārtrauksiet pakalpojumu. Pārdevēja attiecības, no kurām kļūst grūti izkļūt datu [piesaistes](https://en.wikipedia.org/wiki/Vendor_lock-in) dēļ, ir ilgtspējīgs organizatorisks risks, ne tikai neērtība, un šis novērtējums pelna tādu pašu nopietnību kā jebkura cita nozīmīga, daudzgadu infrastruktūras apņemšanās.

### Budžetējiet integrācijas izmaksas reālistiski abās lēmuma pusēs

Vai būvējot, vai pērkot, integrācijas izmaksas, rīka savienošana ar jūsu faktisko versiju kontroli, CI/CD, incidentu izsekošanu un biznesa sistēmām, bieži tiek nepietiekami novērtētas sākotnējā plānošanā abiem ceļiem. Budžetējiet šo integrācijas piepūli skaidri kā atsevišķu, nozīmīgu pozīciju savā būvēt pret pirkt analīzē, nevis pieņemot, ka komerciāls rīks darbosies uzreiz ar minimālu iestatīšanu vai ka pašbūvēta risinājuma integrācijas izmaksas ir nenozīmīgs papildinājums tā izstrādes izmaksām.

### Skaidri un agri ņemiet vērā iepirkuma, drošības un suverenitātes ierobežojumus

Valsts un regulētām uzņēmumu organizācijām datu suverenitātes prasības, drošības sertifikācijas vajadzības un iepirkuma procesi var būtiski sašaurināt vai likvidēt noteiktas komerciālās iespējas neatkarīgi no to funkciju kvalitātes, dažkārt noliecot lēmumu uz būvēšanu vai uz mazāku konkrēti pārbaudītu pārdevēju kopu. Identificējiet šos ierobežojumus skaidri un agri novērtēšanas procesā, nevis atklājot tos tikai pēc tam, kad ievērojama novērtēšanas piepūle jau ir iegājusi iespējā, kas izrādās nedzīvotspējīga iemeslu dēļ, kas nav saistīti ar tās faktisko spēju.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Pirkt komerciālus rīkus | Ātri ieviest, nobriedusi funkciju kopa, pārdevēja uzturēti | Mazāk pielāgojami organizācijai specifiskām rezultātu metrikām; iespējama piesaiste |
| Būvēt iekšējos rīkus | Pilnībā pielāgoti, pilnas datu īpašumtiesības un kontrole | Nozīmīgs, pastāvīgs inženierijas ieguldījums; dublē piepūli preču metrikām |
| Hibrīds: pirkt preču slāni, būvēt rezultātu slāni | Līdzsvaro izmaksu efektivitāti ar patiesu pielāgošanu tur, kur tā ir vissvarīgākā | Prasa integrācijas darbu, lai savienotu pirktās un būvētās sastāvdaļas saskaņoti |
| Pirkt visu, ieskaitot rezultātu telemetriju, ar plašu pārdevēja pielāgošanu | Viena pārdevēja attiecība, potenciāli vienkāršāks iepirkums | Var kļūt tikpat dārgi kā būvēšana, ar mazāku galīgo kontroli pār rezultātu |

Galvenā spriedze ir **pielāgošanas vajadzība pret izstrādes izmaksām**. Metrikas, kas visvairāk gūst labumu no pielāgošanas, rezultātu telemetrija, kas piesaistīta konkrēti jūsu biznesam, ir arī dārgākās, ko labi izveidot; metrikas, kuras ir lētākās pirkt, DORA un pārskatīšanas analītika, ir arī tās, kur patiesa pielāgošana ir vismazāk svarīga. Atrisiniet spriedzi, saskaņojot lēmumu ar šo modeli tieši: pērciet, kur standartizācija jums kalpo labi, būvējiet, kur jūsu konkrētais konteksts to patiesi prasa, un budžetējiet integrācijas izmaksas reālistiski abās šīs sadalījuma pusēs.

## Jautājumi apspriešanai ar komandu

1. **Katrai metriku saimei, ko šī grāmata aptver, vai mēs patiesi gūtu labumu no pielāgošanas vai standartizēts komerciāls rīks mums kalpotu tikpat labi?** Izejiet skaidri cauri 2. līdz 6. daļai un sašķirojiet katru metriku saimi pirkt vai būvēt kolonnā, balstoties uz šo konkrēto pārbaudi.

2. **Vai esam novērtējuši mūsu pašreizējā vai potenciālā pārdevēja datu eksporta un pārnesamības iespējas vai pieņemam, ka varētu viegli aiziet, ja vajadzētu?** Pārbaudiet to tieši, nevis pieņemiet; datu piesaiste bieži tiek atklāta tikai tad, kad organizācija faktiski mēģina pāriet.

3. **Vai mūsu sākotnējā būvēt pret pirkt analīze reālistiski ņēma vērā integrācijas izmaksas vai tā galvenokārt koncentrējās uz licencēšanas maksām pret izstrādes stundām?** Atgriezieties pie nesena rīku lēmuma un pārbaudiet, vai integrācijas izmaksas tika patiesi aplēstas vai ievērojami nepietiekami novērtētas.

4. **Vai mēs saskaramies ar iepirkuma, drošības vai datu suverenitātes ierobežojumiem, kas likvidētu noteiktas komerciālās iespējas neatkarīgi no to funkciju kvalitātes?** Identificējiet šos ierobežojumus skaidri pirms, nevis pēc, ievērojamas novērtēšanas piepūles ieguldīšanas iespējās, kas varētu izrādīties nedzīvotspējīgas.

5. **Vai mūsu pašreizējā rīku ainava ir apzināts hibrīds, saskaņojot būvēt un pirkt ar vietu, kur katrs ir lietderīgs, vai tā uzkrājās ar ad hoc, individuāli saprātīgiem lēmumiem laika gaitā?** Esiet godīgi par to, kurš modelis faktiski apraksta jūsu pašreizējo situāciju.

6. **Cik mums maksātu, piepūlē un riskā, šodien nomainīt savu pašreizējo metriku rīku pārdevēju, ja vajadzētu?** Šis konkrētais jautājums pārbauda jūsu faktisko pašreizējo ekspozīciju datu piesaistes riskam, ārpus tā, ko pārdevēja līguma noteikumi nominālī sola.

## Nozaru skatījums

**Jaunuzņēmums.** Pērciet preču rīkus pēc noklusējuma šajā mērogā; pielāgotas metriku infrastruktūras būvēšana reti ir laba retās agrīnās inženierijas kapacitātes izmantošana, kad pastāv nobriedušas, lētas komerciālas iespējas konkrēti DORA un pārskatīšanas metrikām. Rezervējiet jebkuru būvēšanas piepūli vienai rezultātu metrikai (tēma 5.3), kas visvairāk tieši atspoguļo jūsu produkta galveno vērtību.

**Mazs uzņēmums.** Lielākā daļa komerciālo rīku iespēju mērogojas uz leju saprātīgi labi un ir cenu ziņā pieejamas mazākām organizācijām; preču slāņa pirkšana gandrīz vienmēr ir pareizā izvēle, un jebkā pielāgota būvēšana reti ir attaisnota, kamēr jūsu organizācija nav ievērojami augusi un izveidojusi patiesi specifiskas vajadzības.

**Liels uzņēmums.** Hibrīda pieeja, ko šī tēma iesaka, šeit attaisno savu sarežģītību: pērciet preču slāni mērogā (bieži ar nozīmīgu sarunu sviru labvēlīgiem noteikumiem) un ieguldiet apzināti organizācijai specifiskā rezultātu telemetrijas slāņa būvēšanā, jo jūsu biznesa loģikas un datu modeļa sarežģītība šajā mērogā parasti pārsniedz to, ko vispārīgi komerciāli rīki var uzņemt bez plašas, dārgas pielāgošanas.

**Valsts sektors.** Iepirkuma procesi, drošības sertifikācijas prasības un datu suverenitātes ierobežojumi bieži dominē šajā lēmumā vairāk, nekā tīrs funkciju vai izmaksu salīdzinājums ieteiktu. Iesaistiet iepirkuma un drošības ieinteresētās puses agri novērtēšanas procesā un esiet gatavi, ka būvēšanas iespēja šeit patiesi ir pievilcīgāka nekā salīdzināmā privātā sektora kontekstā, konkrēti šo ierobežojumu dēļ, nevis tāpēc, ka būvēšana pati par sevi ir labāka.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmums sākotnēji mēģināja izveidot pilnībā pielāgotu metriku platformu, kas aptver katru metriku saimi no 2. līdz 6. daļai, daudzgadu piepūle, kas patērēja ievērojamu inženierijas kapacitāti un joprojām atpalika no nobriedušiem komerciāliem piedāvājumiem konkrēti standartizētajām DORA un pārskatīšanas metrikām. Pārskatīta stratēģija pieņēma komerciālu platformu šīm preču metrikām, atbrīvojot iekšējo platformas komandu, lai tā koncentrētos tikai uz biznesa rezultātu korelācijas un vienības ekonomikas telemetrijas (tēmas 5.3, 5.4) būvēšanu, kas patiesi bija specifiska uzņēmuma biznesa modelim, ko neviens komerciāls rīks nebūtu varējis nodrošināt uzreiz. Šī hibrīda pieeja piegādāja pilnīgāku, patiesi noderīgāku metriku programmu viena gada laikā nekā viss-būvēt stratēģija bija sasniegusi pēc diviem.

**Valsts sektors.** Federālās aģentūras sākotnējā komerciālo inženierijas analītikas platformu novērtēšana atrada, ka neviens no pieejamajiem pārdevējiem nevarēja izpildīt aģentūras datu suverenitātes prasības, kas noteica, ka visiem inženierijas metriku datiem jāpaliek konkrētos, sertificētos valsts datu centros. Nevis pilnībā atsakoties no pirkšanas iespējas, aģentūra identificēja mazāku pārdevēju apakškopu, kas piedāvā valsts sertificētas, suverēna mākoņa izvietošanas iespējas, ar pieticīgu cenu uzcenojumu pār standarta komerciālajām cenām, un sekmīgi izvietoja hibrīda programmu: pirktus rīkus preču metriku slānim nepieciešamajās suverenitātes robežās un būvētus iekšējos rīkus aģentūras konkrētajām pilsoņu rezultātu telemetrijas vajadzībām, ko neviens pieejamais komerciālais pārdevējs neaptvēra neatkarīgi no suverenitātes apsvērumiem.

## Biznesa pamatojums: motivācija, ROI un TCO

Apzinātas, hibrīda būvēt pret pirkt stratēģijas atdeve ir izvairīšanās no abiem kļūmju režīmiem, ko šīs tēmas piemēri ilustrē: izšķērdētais, daudzgadu inženierijas ieguldījums spējas būvēšanā, kas tirgū jau eksistē lēti, un neapmierinātība un galu galā pielāgošanas izmaksas, piespiežot patiesi organizācijai specifisku vajadzību neatbilstošā komerciālā rīkā. Uzņēmuma piemērs iepriekš to parāda konkrēti: hibrīda pieeja piegādāja vairāk patiesas vērtības vienā gadā nekā viss-būvēt stratēģija divos.

Kopējās īpašumtiesību izmaksas abiem ceļiem ietver integrācijas izmaksas, bieži nepietiekami novērtētas, un, konkrēti pirktiem rīkiem, potenciālās pārdevēja piesaistes pastāvīgās riska izmaksas, ja vien datu pārnesamība nav apstiprināta un līgumiski aizsargāta jau iepriekš. Budžetējot abus no tiem reālistiski, nevis koncentrējoties šauri tikai uz licencēšanas maksām vai izstrādes stundām, rodas daudz precīzāka kopējo izmaksu aina jebkurai no iespējām.

## Antimodeļi un lamatas

- **Pielāgotu rīku būvēšana labi standartizētām, preču metrikām:** dublē inženierijas piepūli, ko daudzi pārdevēji jau ir smagi ieguldījuši.
- **Komerciālu rīku pirkšana patiesi organizācijai specifiskai rezultātu telemetrijai, vispirms nepārbaudot atbilstību:** riskē ar dārgu, neatbilstošu pielāgošanu vai neapmierinātu vajadzību.
- **Nav datu eksporta un pārnesamības novērtēšanas pirms apņemšanās pārdevējam:** riskē ar ilgtspējīgu, dārgu piesaisti, kas atklāta tikai, mēģinot aiziet.
- **Integrācijas izmaksu nepietiekama novērtēšana jebkurā lēmuma pusē:** rada neprecīzu kopējo izmaksu salīdzinājumu un nereālus laika grafikus.
- **Iepirkuma, drošības vai suverenitātes ierobežojumu ignorēšana līdz novērtēšanas procesa beigām:** izšķērdē novērtēšanas piepūli iespējām, kas izrādās nedzīvotspējīgas ar spējām nesaistītu iemeslu dēļ.
- **Šī lēmuma uztvere kā viena, viss-vai-nekas lēmuma:** palaiž garām hibrīda pieeju, kas vislabāk atbilst lielākās daļas organizāciju faktiskajām, jauktajām vajadzībām.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Rīku lēmumi tiek pieņemti ad hoc, bez apzinātas būvēt pret pirkt analīzes vai datu pārnesamības apsvēruma.
- **2. līmenis, Attīstība:** Notiek zināma analīze, bet integrācijas izmaksas tiek regulāri nepietiekami novērtētas un hibrīda pieeja netiek apzināti apsvērta.
- **3. līmenis, Standartizācija:** Apzināta, hibrīda būvēt pret pirkt stratēģija konsekventi saskaņo preču metrikas ar pirktiem rīkiem un organizācijai specifisku rezultātu telemetriju ar būvētiem rīkiem.
- **4. līmenis, Pārvaldība:** Datu pārnesamība ir apstiprināta un līgumiski aizsargāta visiem pirktajiem rīkiem, un iepirkuma, drošības un suverenitātes ierobežojumi tiek ņemti vērā skaidri un agri.
- **5. līmenis, Orķestrēšana:** Organizācijas rīku ainava atspoguļo nobriedušu, apzinātu hibrīda stratēģiju, regulāri pārskatītu, komerciālajiem piedāvājumiem un organizācijas vajadzībām attīstoties, ar pierādītu vērtību gan no pirktajām, gan no būvētajām sastāvdaļām.

## Idejas diskusijai

1. Kuras no mūsu pašreizējām metrikām visvairāk gūtu labumu no pielāgošanas, ko mēs pašlaik nesaņemam?
2. Vai esam apstiprinājuši, ka varētu eksportēt savus pilnos vēsturiskos metriku datus, ja vajadzētu mainīt pārdevēju?
3. Vai mūsu pēdējais rīku lēmums reālistiski ņēma vērā integrācijas izmaksas?
4. Kādu iepirkuma, drošības vai suverenitātes ierobežojumu mēs varētu nepietiekami novērtēt?
5. Kā izskatītos apzināta hibrīda stratēģija mūsu konkrētajai metriku kopai?

## Galvenie secinājumi

- Tas reti ir viss-vai-nekas; lielākā daļa nobriedušu programmu **apvieno pirktus rīkus preču metrikām ar būvētiem rīkiem organizācijai specifiskai rezultātu telemetrijai**.
- **Pērciet standartizētām metrikām** (DORA, pārskatīšanas analītika, aptauju infrastruktūra); **būvējiet patiesi organizācijai specifiskai** rezultātu mērīšanai.
- Novērtējiet **datu īpašumtiesības un pārnesamību**, pirms apņemties pārdevējam; piesaiste ir ilgtspējīgs risks, ne tikai neērtība.
- **Budžetējiet integrācijas izmaksas reālistiski** abās lēmuma pusēs; tās bieži tiek nepietiekami novērtētas.
- **Iepirkuma, drošības un suverenitātes ierobežojumi** var atcelt tīru izmaksu un ieguvumu aprēķinu, īpaši valsts organizācijām.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (metriku saimes, uz kurām šīs tēmas būvēt pret pirkt analīze tiek piemērota).
- *Cloud FinOps*, J.R. Storment un Mike Fuller (izmaksu analīzes principi, piemērojami rīku ieguldījumu lēmumiem).
- FinOps Foundation FinOps ietvars, [finops.org](https://www.finops.org/) (praktiķu norādījumi par mākoņa un SaaS rīku izmaksu novērtēšanu un pārvaldību).
- ASV Federālā riska un autorizācijas pārvaldības programmas (FedRAMP) dokumentācija: autoritatīvi norādījumi par valsts mākoņa rīku drošības un suverenitātes prasībām.
