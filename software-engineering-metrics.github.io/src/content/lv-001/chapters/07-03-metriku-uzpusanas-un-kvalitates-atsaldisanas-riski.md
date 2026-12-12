# 7.3 Metriku uzpūšanās un kvalitātes atšķaidīšanas riski

## Pārskats un motivācija

Šī tēma nosauc tieši un konkrēti divus kļūmju režīmus, pret kuriem tēma 7.1 brīdināja, ka visam šīs grāmatas ietvaram jāsargājas, ar MI atbalstītai izstrādei kļūstot par standarta praksi: **metriku uzpūšanās** (metric inflation), skaitļi, kas aug bez atbilstošas reālas vērtības, un **kvalitātes atšķaidīšana** (quality dilution), pakāpeniska koda kvalitātes erozija, kas apsteidz nozares pašreizējo spēju to atklāt ar esošajām pārskatīšanas un testēšanas praksēm. Tās nav jaunas riska kategorijas, ko šī grāmata jau nebūtu nosaukusi: metriku uzpūšanās ir tēmas 1.2 Goodharta likums un tēmas 1.2 aizvietošanas manipulācija, piemērota mērogā, un kvalitātes atšķaidīšana ir tēmas 4.2 pārklājuma un efektivitātes plaisa un tēmas 5.1 izlaisto defektu bažas, abas pastiprinātas. Jaunums ir ātrums un mērogs, kādā ģeneratīvais MI var radīt abus kļūmju režīmus vienlaikus, ātrāk, nekā lielākā daļa organizāciju esošo aizsargbarjeru bija paredzētas pieķert.

Konkrētais mehānisms, ar ko šī tēma nodarbojas, ir smalks: MI ģenerēts kods ļoti bieži izskatās pareizs. Tas seko pazīstamām idiomām, izmanto ticamus mainīgo nosaukumus un iztur virspusēju lasīšanu daudz uzticamāk nekā patiesi neuzmanīgs cilvēka rakstīts kods parasti, tieši tāpēc, ka tas tika apmācīts uz plaša koda korpusa, kas izskatījās pareizs. Tas padara MI ģenerētus defektus grūtāk pieķeramus cilvēka pārskatītājam ar to modeļu saskaņošanas, „vai tas izskatās pareizi“ pārskatīšanu, kas pieķer daudzas cilvēka ieviestas kļūdas, jo MI ģenerētā versija ir konkrēti optimizēta, statistiskā nozīmē, lai izskatītos pareiza neatkarīgi no tā, vai tā faktiski ir.

Lielām komandām šīs tēmas riski saasinās ar mērogu tādā veidā, kam vajadzētu satraukt tieši uzņēmumu un valsts organizācijas: metriku uzpūšanās vienlaikus pa desmitiem komandu var radīt organizācijas mēroga nepatiesu uzlabotas produktivitātes signālu, ko atcelt prasa ievērojamu laiku un analīzi, tieši kā parādīja tēmas 7.1 finanšu tehnoloģiju piemērs. Kvalitātes atšķaidīšana, kas apsteidz atklāšanas spēju, ir vēl nopietnāka regulētos, drošībai kritiskos vai sabiedrības uzticības kontekstos, kur neatklāta defekta nonākšanas produkcijā izmaksas nes sekas, kas ir tālu ārpus tiešajām inženierijas bažām.

## Galvenie principi

- **Metriku uzpūšanās un kvalitātes atšķaidīšana ir pastiprinātas versijas riskiem, ko šī grāmata jau nosauca**, nevis pilnīgi jaunas kategorijas; esošās aizsargbarjeras joprojām attiecas, bet tām jāstrādā smagāk.
- **MI ģenerēta koda „izskatās pareizi“ īpašība padara to īpaši grūtāk cilvēka modeļu saskaņošanas pārskatīšanai pieķert smalkus defektus.** Tas ir atšķirīgs risks no parastas cilvēka kļūdas.
- **Šīs nobīdes ātrums var apsteigt organizācijas spēju pielāgot savas aizsargbarjeras**, radot patiesu, laika ierobežotu ekspozīcijas logu.
- **Esošās kvalitātes metrikas (4. daļa) joprojām ir vērtīgas, bet var būt vajadzīga rekalibrēšana**, nevis aizstāšana, šī jaunā riska profila gaismā.
- **Pati atklāšanas spēja prasa apzinātu ieguldījumu**, jo pārskatīšanas un testēšanas prakses, ko šī grāmata aptver, tika izstrādātas pirms šī konkrētā riska pastāvēšanas šādā mērogā.

## Ieteikumi

### Rekalibrējiet izmaiņu kļūmju īpatsvara un izlaisto defektu sliekšņus ar MI bagātam darbam

Kur komanda vai koda zona ir intensīvi pieņēmusi MI palīdzību, piemērojiet tēmas 2.10 un tēmas 5.1 smagumā svērto izsekošanu ar paaugstinātu jutīgumu, vismaz kamēr jūsu organizācija nav uzkrājusi pietiekami pierādījumu (tēma 7.2), lai zinātu, vai vēsturiskā saistība starp šīm metrikām un patieso risku joprojām ir spēkā nemainīta konkrēti ar MI atbalstītam darbam. Uztveriet šo rekalibrēšanu kā pagaidu, pierādījumu vākšanas pozīciju, nevis pastāvīgu, nepārbaudītu pieņēmumu jebkurā virzienā.

### Ieguldiet konkrēti atklāšanas spējā, kas pretojas „izskatās pareizi“ problēmai

Tradicionālā koda pārskatīšana, kas lielā mērā paļaujas uz pārskatītāja modeļu atpazīšanu tam, kas izskatās pareizi, ir konkrēti novājināta pret ticami izskatīgu, bet smalki nepareizu MI ģenerētu kodu. Atbilstoši vairāk ieguldiet atklāšanas metodēs, kas nepaļaujas uz vizuālu modeļu saskaņošanu: [mutāciju testēšana](https://en.wikipedia.org/wiki/Mutation_testing) (tēma 4.2), kas testē faktisko uzvedību, nevis izskatu, un uz īpašībām vai invariantiem balstīta testēšana, kas pārbauda loģisko pareizību, nevis virsmas ticamību, abas kļūst nesamērīgi vērtīgākas tieši šīs nobīdes dēļ.

### Vērojiet metriku uzpūšanos visā piegādes cauruļvadā, ne tikai pie koda ģenerēšanas

Metriku uzpūšanās no ar MI atbalstītas izstrādes neaprobežojas ar kodēšanas posmu; tā var izplatīties pa visu cikla laika ķēdi (tēma 2.6): lielāks MI ģenerētu izmaiņu pieprasījumu apjoms var uzpūst izmaiņu pieprasījumu caurlaidības metrikas (tēma 2.9) pat tad, kad noderīgais signāls, ko šī metrika sākotnēji bija paredzēta fiksēt, patiesa komandas caurlaidība, paliek plakans vai pat samazinās, kad pārskatīšanas nasta un labošanas izmaksas tiek pareizi ņemtas vērā. Auditējiet savu pilno metriku kopu šim izplatīšanās modelim, ne tikai acīmredzamākajām, tiešajām ar MI saistītajām metrikām.

### Izveidojiet skaidru, laika ierobežotu rekalibrēšanas plānu, nevis pastāvīgu aizdomu pozīciju

Pastiprināta pārbaude, ko šī tēma iesaka, ir piemērota aktīvā pieņemšanas un nenoteiktības periodā, bet tai nevajadzētu kļūt par pastāvīgu, nepārbaudītu nodokli ar MI atbalstītam darbam bezgalīgi. Organizācijai uzkrājot reālus pierādījumus ar tēmas 7.2 mērīšanas disciplīnu, pārskatiet sliekšņus un aizsargbarjeras, balstoties uz to, ko pierādījumi faktiski rāda, pastiprinot tālāk, kur risks tiek apstiprināts, atslābinot, kur nē, nevis vai nu pilnībā ignorējot risku, vai uztverot katru ar MI atbalstīta koda gabalu ar pastāvīgām, nediferencētām aizdomām neatkarīgi no uzkrājošiem pierādījumiem.

### Paziņojiet šo risku caurspīdīgi, nevis uztveriet to kā iemeslu pretoties MI pieņemšanai

Veidojiet šīs tēmas norādījumus kā riska pārvaldību patiesi vērtīgai jaunai spējai, nevis kā argumentu pret ar MI atbalstītu izstrādi kopumā. Organizācija, kas skaidri paziņo šos konkrētos, nosauktos riskus un veido samērīgas aizsargbarjeras pret tiem, tieši kā šī grāmata iesaka katrai citai metrikai un paņēmienam, ko tā aptver, pieņem MI palīdzību drošāk un ilgtspējīgāk nekā tāda, kas vai nu ignorē risku, vai uztver to kā iemeslu vispārējai pretestībai patiesi noderīgai rīku kopai.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav rekalibrēšanas, uztvert ar MI atbalstītu darbu identiski cilvēka rakstītam kodam | Vienkārši, nav procesa izmaiņu | Palaiž garām konkrētu, ar pierādījumiem norādītu paaugstinātu riska profilu |
| Vispārēja, pastāvīga pastiprināta visa ar MI atbalstītā koda pārbaude | Maksimāli samazina īstermiņa risku | Neilgtspējīgs nodoklis patiesi vērtīgai spējai; ignorē uzkrājošos pierādījumus |
| Laika ierobežota, uz pierādījumiem balstīta rekalibrēšana | Līdzsvaro riska pārvaldību ar ilgtspējīgu pieņemšanu | Prasa pastāvīgu mērīšanas disciplīnu (tēma 7.2), lai zinātu, kad atslābināt pārbaudi |
| Ieguldījums atklāšanas metodēs, kas pretojas „izskatās pareizi“ defektiem | Risina konkrēto jauno risku tieši un ilgtspējīgi | Prasa sākotnēju ieguldījumu mutāciju un uz īpašībām balstītas testēšanas infrastruktūrā |

Galvenā spriedze ir **piesardzība pret pieņemšanas ātrumu**. Pārmērīga, pastāvīga piesardzība izšķērdē lielu daļu ar MI atbalstītas izstrādes patiesās vērtības; nepietiekama piesardzība riskē ar metriku uzpūšanos un kvalitātes atšķaidīšanu, ko šī tēma nosauc, potenciāli ievērojamā mērogā pirms atklāšanas. Atrisiniet spriedzi ar laika ierobežoto, uz pierādījumiem balstīto pieeju, ko šī tēma iesaka: pastiprināta pārbaude tagad, kalibrēta uz leju vai uz augšu, uzkrājoties reāliem pierādījumiem no tēmas 7.2 mērīšanas disciplīnas, nevis vai nu pastāvīga vispārēja politika, vai nepārbaudīts pieņēmums, ka nekas nav mainījies.

## Jautājumi apspriešanai ar komandu

1. **Vai esam rekalibrējuši savus izmaiņu kļūmju īpatsvara vai izlaisto defektu sliekšņus MI bagātam darbam vai mēs piemērojam pirms-MI laikmeta sliekšņus nemainītus?** Ja nemainītus, apspriediet, vai tas atspoguļo apzinātu, uz pierādījumiem balstītu lēmumu vai vienkārši uzmanības trūkumu šim jautājumam.

2. **Vai mums ir atklāšanas metodes, piemēram, mutāciju testēšana, kas nepaļaujas uz pārskatītāja vizuālu modeļu saskaņošanu, vai mūsu pārskatīšanas process ir pilnībā atkarīgs no cilvēka acīm, kas vērtē, vai kods „izskatās pareizi“?** Šī ir konkrētā ievainojamība, ko šī tēma identificē; godīgi novērtējiet savu pašreizējo atklāšanas spēju pret to.

3. **Vai metriku uzpūšanās ir izplatījusies ārpus kodēšanas posma mūsu izmaiņu pieprasījumu vai izvietošanas metrikās un vai mēs pašlaik to pamanītu, ja tā būtu?** Izejiet cauri savai pilnajai cikla laika ķēdei, meklējot šo izplatīšanās modeli, ne tikai acīmredzamāko izcelsmes punktu.

4. **Vai mūsu pašreizējā pastiprinātā ar MI atbalstīta koda pārbaude, ja tāda ir, balstās uz uzkrātiem pierādījumiem vai tā ir nepārbaudīts, bezgalīgs noklusējums, kas nekad nav pārskatīts?** Apspriediet, kādiem pierādījumiem būtu jāuzkrājas, pirms jūs apsvērtu pašreizējo aizsargbarjeru atslābināšanu vai tālāku pastiprināšanu.

5. **Kā mēs paziņojam šīs tēmas riskus iekšēji: kā iemeslu piesardzībai un samērīgām aizsargbarjerām vai kā netiešu argumentu pret MI pieņemšanu vispār?** Esiet godīgi par to, kā šī saruna faktiski nonāk jūsu komandā, jo ziņojums, kas uztverts kā vispārēja pretestība, reti rada samērīgo, uz pierādījumiem balstīto atbildi, ko šī tēma iesaka.

6. **Kā izskatītos, ja mūsu organizācija atklātu, tikai pēc ievērojama mēroga, ka gan metriku uzpūšanās, gan kvalitātes atšķaidīšana ir notikusi vienlaikus un neatklāta?** Šo konkrēto, nedaudz neērto scenāriju ir vērts nosaukt skaidri kā konkrēto kļūmi, ko šīs tēmas aizsargbarjeras ir veidotas novērst.

## Nozaru skatījums

**Jaunuzņēmums.** Ātra pieņemšana ar ierobežotu pārskatīšanas kapacitāti padara šīs tēmas riskus īpaši asus nelielai komandai; „izskatās pareizi“ atklāšanas problēmu ir grūtāk pieķert ar mazāk, mazāk specializētiem pārskatītājiem. Ieguldiet agri vismaz vieglā mutāciju testēšanā uz savākritiskākajiem koda ceļiem, pat ja visaptverošs pārklājums vēl nav iespējams.

**Mazs uzņēmums.** Formāli rekalibrēšanas procesi šajā mērogā, visticamāk, ir nevajadzīgi, bet vienkārša, skaidra apzināšanās, ka MI ģenerēts kods pelna nedaudz skeptiskāku lasījumu nekā parasti, konkrēti tāpēc, ka tas mēdz izskatīties pārliecinošāk pareizs, nekā tas faktiski var būt, maksā neko un risina šīs tēmas galveno problēmu tieši.

**Liels uzņēmums.** Metriku uzpūšanās un kvalitātes atšķaidīšana abas ievērojami saasinās mērogā, jo nepatiess signāls vai neatklāta kvalitātes problēma vienlaikus pa desmitiem komandu ir daudz nozīmīgāka un daudz grūtāk atceļama nekā tā pati problēma vienā komandā. Ieguldiet apzināti organizācijas mēroga atklāšanas spējas uzlabojumos (mutāciju testēšanas infrastruktūra, uz īpašībām balstītas testēšanas pieņemšana) un laika ierobežotajā rekalibrēšanas disciplīnā, ko šī tēma iesaka, izsekotā centralizēti.

**Valsts sektors.** Neatklātas kvalitātes atšķaidīšanas sekas ir īpaši nopietnas regulētos, drošībai kritiskos vai sabiedrības uzticības kontekstos, kas ir bieži valsts sistēmās. Piemērojiet pastiprinātu, uz pierādījumiem balstītu pārbaudi konkrēti ar MI atbalstītām izmaiņām augstu seku koda ceļos (tēmas 6.4 ekspozīcijas un izmantojamības svēršanas loģika šeit attiecas līdzīgi) un esiet gatavi parādīt revidentam vai uzraudzības struktūrai tieši to, kāda atklāšanas spēja pastāv pret šo konkrēto risku.

## Piemēri

**Uzņēmums.** Apdrošināšanas uzņēmuma atlīdzību apstrādes inženierijas komanda plaši pieņēma MI kodēšanas palīdzību un sešus mēnešus vēlāk pamanīja pakāpenisku, bet izmērāmu izlaisto defektu pieaugumu konkrēti sarežģītā nosacījumu loģikā, tāda veida kodā, kur smalki nepareiza robežgadījumu apstrāde ir gan visvieglāk ticami ģenerējama MI rīkiem, gan visgrūtāk pieķerama pārskatītājam tikai ar pārbaudi. Izmeklēšana apstiprināja „izskatās pareizi“ modeli, ko šī tēma apraksta: defektīvais kods konsekventi bija izmantojis idiomātiskus, pazīstami izskatīgus modeļus, kas izgāja pārskatīšanu, neizraisot tādu pārbaudi, kādu acīmredzami neparasts vai neveikls cilvēka rakstīta koda gabals varētu būt saņēmis. Komandas atbilde mērķēja mutāciju testēšanu konkrēti uz sarežģītu nosacījumu loģiku visā uzņēmumā, atklāšanas metodi, kas pretojas virsmas ticamības problēmai, un izmērīja ievērojamu šīs konkrētās defektu kategorijas samazinājumu divos ceturkšņos.

**Valsts sektors.** Nodokļu iestāde, kas izmēģināja ar MI atbalstītu izstrādi daļai savu aprēķinu dzinēja uzturēšanas darba, no paša sākuma iebūvēja laika ierobežoto rekalibrēšanas disciplīnu, ko šī tēma iesaka, nosakot skaidru sešu mēnešu pierādījumu vākšanas periodu ar pastiprinātām pārskatīšanas prasībām ar MI atbalstītām izmaiņām konkrēti aprēķinu loģikai. Savāktie pierādījumi neuzrādīja statistiski nozīmīgu atšķirību defektu līmenī labi norobežotām, šaurām izmaiņām, bet apstiprināja paaugstinātu risku plašākām, arhitektūriski nozīmīgākām ar MI atbalstītām izmaiņām. Aģentūras iegūtā politika atslābināja pastiprināto pārbaudi šauro izmaiņu kategorijai, vienlaikus uzturot un pat pastiprinot to arhitektūriski nozīmīgām izmaiņām, samērīgs, uz pierādījumiem balstīts iznākums, ko nedz „nav rekalibrēšanas“, nedz „vispārēja pastāvīga pārbaude“ galējības nebūtu radījušas.

## Biznesa pamatojums: motivācija, ROI un TCO

Apzinātas sargāšanās pret metriku uzpūšanos un kvalitātes atšķaidīšanu atdeve ir tieši tā scenārija izvairīšanās, ko parāda apdrošināšanas uzņēmuma piemērs iepriekš: neatklāta, pakāpeniski saasinoša kvalitātes problēma, kuras atklāšana un novēršana pēc fakta maksā daudz vairāk nekā atklāšanas ieguldījums, mutāciju testēšanas infrastruktūra, kas konkrēti mērķēta uz augstākā riska kodu, būtu maksājusi proaktīvi.

Kopējās īpašumtiesību izmaksas ietver atklāšanas spējas ieguldījumu, ko šī tēma iesaka, un pastāvīgo uz pierādījumiem balstītas rekalibrēšanas disciplīnu, nevis vienu no galējībām, pastāvīgas aizdomas vai pastāvīgu neuzmanību. Šīs izmaksas ir pieticīgas un laika ierobežotas attiecībā pret risku, ka ievērojama, mērogota kvalitātes problēma paliek neatklāta tieši tāpēc, ka tā, pēc tā, kā šie rīki ģenerē kodu, bija radīta tā, lai izskatītos pareiza pārskatīšanas procesiem, kas organizācijai jau bija ieviesti.

## Antimodeļi un lamatas

- **Pirms-MI laikmeta sliekšņu un atklāšanas metožu piemērošana nemainītām:** palaiž garām konkrētu, ar pierādījumiem norādītu paaugstinātu riska profilu.
- **Pilnīga paļaušanās uz cilvēka modeļu saskaņošanas pārskatīšanu MI ģenerētam kodam:** konkrēti ievainojama pret „izskatās pareizi“ problēmu, ko šī tēma identificē.
- **Metriku uzpūšanās izplatīšanās ārpus koda ģenerēšanas punkta palaišana garām:** nepatiess signāls var izplatīties pa visu piegādes cauruļvadu neatklāts.
- **Pastāvīga, nepārbaudīta vispārēja pārbaude bez uz pierādījumiem balstītas rekalibrēšanas:** neilgtspējīgi izšķērdē lielu daļu ar MI atbalstītas izstrādes patiesās vērtības.
- **Šīs tēmas risku paziņošana kā vispārēja pretestība MI pieņemšanai, nevis samērīga riska pārvaldība:** grauj gan drošību, gan pieņemšanu.
- **Nav atklāšanas spējas ieguldījuma, kas konkrēti mērķēts uz šo jauno riska profilu:** atstāj organizāciju atkarīgu no pārskatīšanas metodēm, kuras šī tēma ir parādījusi kā konkrēti novājinātas pret to.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Nav apzināšanās par metriku uzpūšanās vai kvalitātes atšķaidīšanas risku, kas specifisks ar MI atbalstītai izstrādei; esošās aizsargbarjeras un atklāšanas metodes tiek piemērotas nemainītas.
- **2. līmenis, Attīstība:** Pastāv zināma apzināšanās, bet rekalibrēšana ir ad hoc un ieguldījums atklāšanas spējā, kas specifisks šim riskam, nav veikts.
- **3. līmenis, Standartizācija:** Rekalibrēti sliekšņi un atklāšanas metodes, kas pretojas „izskatās pareizi“ problēmai (mutāciju un uz īpašībām balstīta testēšana), tiek konsekventi piemērotas ar MI atbalstītam darbam.
- **4. līmenis, Pārvaldība:** Laika ierobežota, uz pierādījumiem balstīta rekalibrēšanas disciplīna aktīvi pielāgo pārbaudi, balstoties uz uzkrātiem datiem, un metriku uzpūšanās izplatīšanās tiek aktīvi uzraudzīta visā cauruļvadā.
- **5. līmenis, Orķestrēšana:** Organizācijai ir nobriedusi, samērīga, nepārtraukti attīstoša riska pārvaldības pozīcija pret ar MI atbalstītu izstrādi, paziņota caurspīdīgi, kas neizšķērdē tās vērtību ar pārmērīgu piesardzību, nedz pakļauj organizāciju neatklātai kvalitātes atšķaidīšanai.

## Idejas diskusijai

1. Vai esam redzējuši kādus agrīnus „izskatās pareizi“ defektu modeļa pierādījumus savā ar MI atbalstītajā kodā?
2. Kura atklāšanas metode visvairāk tieši risinātu šīs tēmas konkrēto risku mums?
3. Vai metriku uzpūšanās no MI palīdzības ir izplatījusies kādā no mūsu turpmākajām cauruļvada metrikām?
4. Vai mūsu pašreizējā ar MI atbalstīta koda pārbaude ir uz pierādījumiem balstīta vai nepārbaudīts noklusējums?
5. Kā šīs tēmas norādījumi faktiski tiek uzņemti mūsu komandā: kā riska pārvaldība vai kā pretestība MI pieņemšanai?

## Galvenie secinājumi

- Metriku uzpūšanās un kvalitātes atšķaidīšana ir **pastiprinātas versijas riskiem, ko šī grāmata jau nosauc**, kas prasa esošajām aizsargbarjerām strādāt smagāk, nevis pilnīgi jaunus ietvarus.
- MI ģenerēta koda tendence **„izskatīties pareizi“** konkrēti vājina tradicionālo, modeļu saskaņošanas cilvēka koda pārskatīšanu.
- Ieguldiet **atklāšanas metodēs, kas pretojas virsmas ticamībai**, īpaši mutāciju un uz īpašībām balstītā testēšanā.
- Piemērojiet **laika ierobežotu, uz pierādījumiem balstītu rekalibrēšanas** pozīciju, nevis pastāvīgas vispārējas aizdomas vai pastāvīgu nepārbaudītu uzticību.
- **Paziņojiet šo risku kā samērīgu riska pārvaldību**, nevis kā argumentu pret MI pieņemšanu, lai atbalstītu gan drošību, gan ilgtspējīgu lietošanu.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (savienotā ātruma un stabilitātes disciplīna, ko šī tēma piemēro jaunai riska kategorijai).
- Jia, Yue un Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): atklāšanas metode, kas šīs tēmas arguments saka kļūst nesamērīgi vērtīgāka.
- GitHub pētījumi par MI pāru programmēšanu un izstrādātāju produktivitāti (nozares dati par ar MI atbalstītas izstrādes rezultātiem un risku).
- *The Tyranny of Metrics*, Jerry Z. Muller (metriku fiksācija un manipulācijas risks, tieši attiecināms uz metriku uzpūšanās bažām, ko šī tēma nosauc).
