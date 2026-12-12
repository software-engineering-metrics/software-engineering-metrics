# 5.2 Funkciju pieņemšanas un lietošanas metrikas

## Pārskats un motivācija

**Funkciju pieņemšana** (feature adoption) mēra, vai cilvēki, kuriem funkcija tika izveidota, to patiesi izmanto, kādā ātrumā un vai šī lietošana saglabājas laika gaitā. Tā ir, ļoti tiešā nozīmē, realitātes pārbaude visam, ko mēra šīs grāmatas 2. līdz 4. daļa: organizācija var izvietot bieži, uzturēt izcilu izstrādātāju pieredzi un piegādāt nevainojami testētu kodu un joprojām būvēt lietas, ko neviens nevēlas. Pieņemšanas dati ir vieta, kur inženierijas organizācija uzzina, vai tās izvade savienojās ar jebkādu reālu rezultātu vispār, kas ir tieši tēmas 1.3 ievadi-izvade-rezultāts atšķirība, piemērota konkrētākajam gadījumam šajā grāmatā: konkrētai, piegādātai funkcijai.

Šīs tēmas galvenā problēma ir tā, ka pieņemšanas datus, vairāk nekā gandrīz jebkuru citu šīs grāmatas metriku saimi, ir viegli izmērīt tādā veidā, kas glaimo, nevis informē. Funkcija var uzrādīt iespaidīgu sākotnējo pieņemšanu tikai no ziņkārības vai piespiedu ekspozīcijas (modāls logs, kas parādās neatkarīgi no tā, vai lietotājs to vēlas), kamēr patiesa, ilgstoša vērtības piegāde, mērot pēc tā, vai cilvēki turpina to izmantot, kad novitāte pazūd, stāsta pilnīgi citu stāstu. Patiesas pieņemšanas atšķiršana no pagaidu uzliesmojuma ir šīs tēmas galvenais tehniskais izaicinājums, un tā kļūdīšanās regulāri noved organizācijas pie funkciju svinēšanas, kas kluši neizdodas, un tādu pamešanas, kas tikai sāka atrast savu auditoriju.

Lielām komandām funkciju pieņemšanas dati ir tas, kas padara ceļveža prioritizēšanu uz pierādījumiem balstītu, nevis atkarīgu no tā, kurš visuzticamāk aizstāv savas komandas darbu. Uzņēmumu organizācijām, kas pārvalda lielus produktu portfeļus, vajag pieņemšanas datus, lai identificētu, kuri ieguldījumi attaisno savas izmaksas; valsts organizācijām, kas būvē pilsoņiem paredzētus digitālos pakalpojumus, tie vajadzīgi, lai parādītu, ka publiskais ieguldījums radīja pakalpojumus, ko cilvēki patiesi izmanto, ne tikai pakalpojumus, kas tehniski pastāv.

## Galvenie principi

- **Sākotnējā pieņemšana un ilgstošā pieņemšana ir atšķirīgi signāli.** Uzliesmojums no ziņkārības vai piespiedu ekspozīcijas nav tas pats, kas patiesa, ilgstoša vērtības piegāde.
- **Pieņemšanu vajadzētu mērīt attiecībā pret auditoriju, kurai tā tika izveidota**, nevis bez izšķirības pret visu jūsu lietotāju bāzi.
- **Funkcija ar zemu pieņemšanu automātiski nav neveiksme.** Tā var būt slikti atrodama, slikti mērķēta vai vienkārši jauna; izmeklējiet, pirms secināt.
- **Lietošanas saglabāšana ir svarīgāka par vienu pieņemšanas momentuzņēmumu.** Izsekojiet, vai cilvēki, kas izmēģināja funkciju, turpina atgriezties pie tās.
- **Pieņemšanas dati ir pakļauti manipulācijai caur piespiedu ekspozīciju vai tumšajiem modeļiem.** Skaitlis, ko uzpūsta, padarot funkciju grūti izvairāmu, nav patiess signāls.

## Ieteikumi

### Atšķiriet sākotnējo izmēģinājumu no ilgstošas saglabāšanas

Izsekojiet divus atsevišķus skaitļus: mērķauditorijas procentu, kas izmēģina funkciju vismaz vienu reizi (sākotnējā pieņemšana), un procentu, kas joprojām to izmanto pēc jēgpilna perioda, piemēram, četrām vai astoņām nedēļām (saglabātā pieņemšana). Funkcija ar augstu sākotnējo izmēģinājumu un zemu saglabāšanu liecina, ka atrodamība darbojās, bet pati funkcija nepiegādāja pietiekami daudz vērtības, lai cilvēki atgrieztos, ļoti atšķirīga diagnoze un ļoti atšķirīgs labojums nekā zems sākotnējais izmēģinājums ar augstu saglabāšanu, kas liecina par patiesi vērtīgu funkciju, par kuru nepietiekami daudz cilvēku zina.

### Precīzi definējiet mērķauditoriju, pirms mērāt pieņemšanu

Pieņemšana, kas mērīta pret visu jūsu lietotāju bāzi, var maldināt, ja funkcija vienmēr bija paredzēta tikai konkrētam segmentam: funkcija uzņēmuma administratoriem, mērīta pret pārsvarā individuālu lietotāju bāzi, vienmēr izskatīsies, ka tai ir briesmīga pieņemšana, neatkarīgi no tā, cik labi tā faktiski apkalpo cilvēkus, kuriem tā tika izveidota. Definējiet paredzēto auditoriju skaidri pirms laišanas klajā un mēriet pieņemšanu pret šo konkrēto saucēju, nevis jūsu kopējo lietotāju skaitu.

### Izmeklējiet zemu pieņemšanu, pirms secināt, ka funkcija neizdevās

Zemam pieņemšanas skaitlim ir vairāki iespējami cēloņi, kas prasa ļoti atšķirīgas atbildes: funkcija patiesi nav vērtīga, funkcija ir vērtīga, bet slikti atrodama (lietotāji nezina, ka tā eksistē), funkcija ir vērtīga, bet slikti izskaidrota (lietotāji to redz, bet nesaprot tās mērķi), vai mērīšanas logs vienkārši ir pārāk īss lēnāk pieņemamai funkcijai, lai tā būtu atradusi savu auditoriju. Izmeklējiet, kurš no tiem attiecas, pirms izlemjat ieguldīt tālāk, pārprojektēt vai atzīt par novecojušu.

### Vērojiet pieņemšanu, ko uzpūtusi piespiedu ekspozīcija vai [tumšie modeļi](https://en.wikipedia.org/wiki/Dark_pattern)

Pieņemšanas skaitlis, ko virza tas, ka funkciju ir grūti izvairīties, uzmācīga ievadīšanas plūsma, modāls logs, ko lietotājam jānoraida, noklusējums, ko ir grūti mainīt, nemēra patiesu vērtības piegādi, un tā svinēšana, it kā tā būtu, atkārto tēmas 1.2 aizvietošanas manipulācijas modeli produkta formā. Savienojiet neapstrādātus pieņemšanas skaitļus ar apmierinātības vai Net Promoter tipa signālu konkrētai funkcijai, kur iespējams, lai piespiedu ekspozīcija, kas netiek pārvērsta patiesā apmierinātībā, tiktu pieķerta, nevis svinēta.

### Savienojiet pieņemšanas tendences ar konkrētiem produkta un inženierijas lēmumiem

Kad pieņemšana negaidīti pieaug vai krīt, izsekojiet izmaiņu atpakaļ līdz konkrētam lēmumam, lietotāja saskarnes izmaiņai, noklusējuma iestatījumu izmaiņai, mārketinga kampaņai, veiktspējas uzlabojumam vai regresijai, nevis uztveriet kustību kā neizskaidrotu noslēpumu. Tas savieno pieņemšanas datus ar rīcībspējīgu produkta un inženierijas mācīšanos, noslēdzot cilpu starp konkrētu izmaiņu un tās izmērīto ietekmi uz reālu lietošanu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Mērīšana pret kopējo lietotāju bāzi | Vienkāršs, viens saucējs | Maldinoši funkcijām, kas paredzētas konkrētam segmentam |
| Mērīšana pret definētu mērķauditoriju | Taisnīgs, precīzs paredzētā sasniedzamības atspoguļojums | Prasa apzinātu auditorijas definēšanu pirms laišanas klajā |
| Tikai sākotnējais izmēģinājums | Ātrs signāls, pieejams drīz pēc laišanas klajā | Palaiž garām, vai funkcija piegādā ilgstošu vērtību |
| Sākotnējais izmēģinājums plus saglabāšana | Atšķir ziņkārību no patiesas vērtības | Prasa gaidīt ilgāk (nedēļas), pirms parādās pilna aina |

Galvenā spriedze ir **ātrums pret godīgumu**. Sākotnējā izmēģinājuma dati ir pieejami gandrīz uzreiz pēc laišanas klajā un apmierina organizācijas spiedienu ziņot par agrīniem rezultātiem, bet tie viens pats nevar atšķirt ziņkāri vai piespiedu ekspozīciju no patiesas, ilgstošas vērtības. Atrisiniet spriedzi, ziņojot sākotnējā izmēģinājuma datus agri un skaidri apzīmētus kā provizoriskus, vienlaikus publiski apņemoties veikt turpmāku saglabāšanas nolasījumu fiksētā, iepriekš noteiktā intervālā, lai agrīns entuziasms nenostiprinātos nepārbaudītā veiksmes stāstā, pirms patiesajam signālam bijis laiks parādīties.

## Jautājumi apspriešanai ar komandu

1. **Mūsu pēdējai piegādātajai funkcijai, vai mēs zinām sākotnējo izmēģinājumu un saglabāto lietošanu atsevišķi vai tikai vienu kombinētu skaitli?** Ja pastāv tikai kombinēts skaitlis, šī plaisa slēpj tieši to ziņkāres pret vērtības atšķirību, ko šī tēma uzskata par centrālu.

2. **Vai mūsu mērķauditorija šai funkcijai tika definēta skaidri pirms laišanas klajā un vai mēs mērām pieņemšanu pret šo konkrēto grupu?** Pārbaudiet, vai jūsu pašreizējais pieņemšanas saucējs atbilst tam, kam funkcija patiesi tika izveidota, vai tas ir atšķaidīts, mērot pret neatbilstošu plašāku populāciju.

3. **Funkcijai ar zemu pieņemšanu, vai esam izmeklējuši, kurš no vairākiem iespējamiem cēloņiem, zema vērtība, slikta atrodamība, slikts skaidrojums, nepietiekams laiks, patiesi attiecas?** Izejiet cauri šim konkrētajam diagnostikas sarakstam reālai, pašreizējai zemas pieņemšanas funkcijai, nevis pēc noklusējuma secinot „tai nav vērtības“.

4. **Vai kāda daļa no mūsu ziņotā pieņemšanas skaitļa ir uzpūsta ar piespiedu ekspozīciju, uzmācīgu noklusējumu vai noraidīšanu prasošu modālu logu, nevis patiesu, brīvprātīgu lietošanu?** Esiet godīgi šeit; tas ir izplatīts un viegli iekrītams modelis, īpaši zem spiediena parādīt agrīnus pozitīvus rezultātus.

5. **Kad funkcijas pieņemšana nozīmīgi mainījās, vai mēs varējām izsekot šo kustību līdz konkrētai izmaiņai, ko veicām?** Ja atbilde parasti ir „mēs neesam pārliecināti“, šī plaisa ierobežo, cik daudz jūsu organizācija patiesi var mācīties no saviem pieņemšanas datiem laika gaitā.

6. **Vai mēs savienojam pieņemšanas skaitļus ar jebkādu apmierinātības signālu tai pašai funkcijai vai izsekojam tikai neapstrādātu lietošanu?** Augsts pieņemšanas skaitlis, kas savienots ar zemu apmierinātību, ir brīdinājuma zīme, ko neapstrādāta lietošana vien pilnībā palaistu garām.

## Nozaru skatījums

**Jaunuzņēmums.** Funkciju pieņemšana bieži ir vienīgais svarīgākais signāls, kas jaunam uzņēmumam ir, cieši saistīts ar pašu produkta un tirgus atbilstību. Izsekojiet saglabāšanu konkrēti, ne tikai sākotnējo izmēģinājumu, no paša pirmās funkcijas laišanas klajā, jo patiesas vērtības atšķiršana no agrīnas ziņkāres ir kritiska, kad uzņēmuma izdzīvošana var būt atkarīga no šīs diagnozes pareizas noteikšanas.

**Mazs uzņēmums.** Lielākā daļa analītikas platformu ziņo pamata lietošanas datus ar minimālu iestatīšanu; galvenā disciplīna ir skaidri definēt savu mērķauditoriju pirms mērīšanas, nevis ziņot par pieņemšanu pret visu savu klientu bāzi neatkarīgi no tā, kam konkrēta funkcija patiesi tika izveidota.

**Liels uzņēmums.** Pieņemšanas dati šajā mērogā ir būtiski taisnīgai, uz pierādījumiem balstītai ceļveža prioritizēšanai pa lielu produktu portfeli, un sākotnējā izmēģinājuma atšķiršanas no ilgstošas saglabāšanas disciplīna šeit ir vēl svarīgāka, jo pietiekami liela lietotāju bāze var radīt iespaidīgi izskatīgu sākotnējo uzliesmojumu gandrīz jebkurai laišanai klajā neatkarīgi no reālās vērtības.

**Valsts sektors.** Pilsoņiem paredzēta digitālā pakalpojuma pieņemšana ir tiešs, konkrēts mērs tam, vai publiskais ieguldījums pārtapa reālā sabiedrības ieguvumā, un uzraudzības struktūrai tā bieži ir daudz pārliecinošāka metrika nekā piegādes vai aktivitātes skaits. Mēriet pieņemšanu pret populāciju, kuru pakalpojums tika izveidots apkalpot, un esiet godīgi par šķēršļiem (digitālā pratība, piekļuve, informētība), kas varētu izskaidrot zemu pieņemšanu papildus paša pakalpojuma dizainam.

## Piemēri

**Uzņēmums.** Projektu pārvaldības programmatūras uzņēmums laida klajā jaunu sadarbīgās rediģēšanas funkciju un svinēja iespaidīgu 60% sākotnējo izmēģinājuma līmeni pirmajās divās nedēļās. Turpmākais saglabāšanas nolasījums astoņās nedēļās parādīja, ka tikai 8% no šiem sākotnējiem izmēģinātājiem joprojām regulāri izmantoja funkciju, atklājot, ka augsto izmēģinājuma līmeni gandrīz pilnībā bija virzījis ievērojams, grūti noraidāms ievadīšanas ieteikums, nevis patiesa, ilgstoša interese. Kvalitatīvo atsauksmju izmeklēšana no agrīnajiem izmēģinātājiem, kas bija pārtraukuši lietot funkciju, atklāja konkrētu, labojamu lietojamības problēmu, neintuitīvu mijiedarbības modeli, ko mērķtiecīga pārprojektēšana risināja, un saglabātā lietošana gandrīz trīskāršojās pēc labojuma, kaut arī tā nekad nepietuvojās maldinoši augstajam sākotnējam izmēģinājuma skaitlim.

**Valsts sektors.** Valsts nodarbinātības dienests laida klajā jaunu tiešsaistes darba saskaņošanas rīku, sākotnēji ziņojot par pieņemšanu pret aģentūras visu reģistrēto lietotāju bāzi, kas radīja nomācoši zemu procentu, kas apdraudēja programmas turpmāko finansējumu. Pārskatīta analīze, mērot pieņemšanu konkrēti pret to reģistrēto lietotāju apakškopu, kas aktīvi meklēja darbu rīka mērķa nozarēs, faktisko paredzēto auditoriju, parādīja ievērojami augstāku un precīzāku pieņemšanas līmeni. Apvienojumā ar mērķtiecīgu informatīvo kampaņu konkrēti šai definētajai auditorijai un turpmāku saglabāšanas nolasījumu, kas parādīja spēcīgu ilgstošu lietošanu starp pieņēmējiem, programma nodrošināja turpmāku finansējumu, pamatojoties uz koriģēto, godīgi mērķēto metriku, nevis maldinoši atšķaidīto sākotnējo skaitli.

## Biznesa pamatojums: motivācija, ROI un TCO

Stingras funkciju pieņemšanas mērīšanas atdeve ir uz pierādījumiem balstīts ceļveža ieguldījums: organizācija, kas var atšķirt patiesu, saglabātu vērtību no ziņkāres vadīta sākotnējā izmēģinājuma, var droši ieguldīt tālāk funkcijās, kas patiesi darbojas, un novirzīt piepūli prom no tām, kas nedarbojas, nevis dzīties pēc maldinoša sākotnējā uzliesmojuma vai pāragri atteikties no patiesi vērtīgas, bet lēni atklājamas funkcijas.

Kopējās īpašumtiesību izmaksas ir galvenokārt analītikas instrumentēšana, parasti jau pieejama lielākajā daļā moderno produktu analītikas platformu, plus disciplīna skaidri definēt mērķauditorijas un apņemties veikt turpmākus saglabāšanas nolasījumus, nevis apstāties pie agrīna, nepilnīga signāla. Šī disciplīna maksā maz un novērš daudz dārgāko kļūdu, nepareizi nolasot vai nu nepatiesu veiksmi, vai nepatiesu neveiksmi.

## Antimodeļi un lamatas

- **Ziņošana tikai par sākotnējo izmēģinājumu, nekad par saglabāšanu:** nevar atšķirt ziņkāri vai piespiedu ekspozīciju no patiesas, ilgstošas vērtības.
- **Pieņemšanas mērīšana pret nepareizu saucēju:** atšķaida vai uzpūš signālu funkcijām, kas paredzētas konkrētam auditorijas segmentam.
- **Secināšana, ka funkcija neizdevās, neizmeklējot zemas pieņemšanas konkrēto cēloni:** riskē pamest patiesi vērtīgu, bet slikti atrodamu vai slikti laikā noteiktu funkciju.
- **Pieņemšanas svinēšana, ko uzpūtusi piespiedu ekspozīcija vai tumšie modeļi:** produkta puses piemērs tēmas 1.2 aizvietošanas manipulācijai.
- **Pieņemšanas kustības nekad neizsekošana līdz konkrētiem lēmumiem:** ierobežo organizācijas mācīšanos no savas organizācijas datiem.
- **Lietošanas izsekošana bez jebkāda savienota apmierinātības signāla:** palaiž garām gadījumu, kur augsta lietošana pastāv līdzās zemai patiesai vērtībai vai apmierinātībai.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Pieņemšana netiek mērīta vai tiek ziņots tikai par vienu, agrīnu, nesaglabātu izmēģinājuma skaitli.
- **2. līmenis, Attīstība:** Pastāv zināma pieņemšanas izsekošana, bet mērķauditorijas nav definētas precīzi un saglabāšana tiek mērīta nekonsekventi.
- **3. līmenis, Standartizācija:** Gan sākotnējais izmēģinājums, gan saglabātā pieņemšana tiek izsekoti konsekventi pret precīzi definētu mērķauditoriju katrai lielākajai funkcijai.
- **4. līmenis, Pārvaldība:** Zemas pieņemšanas funkcijas tiek sistemātiski izmeklētas konkrētam pirmcēlonim pirms lēmuma pārprojektēt vai atzīt par novecojušām; pieņemšana tiek savienota ar apmierinātības datiem.
- **5. līmenis, Orķestrēšana:** Pieņemšanas dati tieši un regulāri informē ceļveža prioritizēšanu un ieguldījumu lēmumus, un organizācija var ar pārliecību izsekot konkrētas pieņemšanas kustības līdz konkrētiem produkta un inženierijas lēmumiem.

## Idejas diskusijai

1. Kura ir nesena funkcija, kur mūsu sākotnējais izmēģinājums un saglabātā pieņemšana stāstīja ļoti atšķirīgus stāstus?
2. Vai mūsu pēdējās funkcijas mērķauditorija tika definēta precīzi pirms laišanas klajā vai tikai pēc tam?
3. Kurai zemas pieņemšanas funkcijai ir vajadzīga godīga pirmcēloņa izmeklēšana, pirms mēs izlemjam tās likteni?
4. Vai kāda daļa no mūsu pašreizējās pieņemšanas ziņošanas ir uzpūsta ar piespiedu ekspozīciju?
5. Ko pieņemšanas datu savienošana ar apmierinātības datiem atklātu par mūsu visvairāk izmantoto funkciju?

## Galvenie secinājumi

- Atšķiriet **sākotnējo izmēģinājumu no ilgstošas saglabāšanas**; uzliesmojums no ziņkāres vai piespiedu ekspozīcijas nav patiesa, ilgstoša vērtība.
- Mēriet pieņemšanu pret **precīzi definētu mērķauditoriju**, nevis neatbilstošu plašāku lietotāju bāzi.
- **Izmeklējiet konkrēto zemas pieņemšanas cēloni**, pirms secināt, ka funkcija neizdevās; vairāki ļoti atšķirīgi cēloņi prasa ļoti atšķirīgas atbildes.
- Vērojiet pieņemšanu, ko **uzpūtusi piespiedu ekspozīcija vai tumšie modeļi**, un savienojiet pieņemšanu ar **apmierinātības signālu**, lai to pieķertu.
- **Izsekojiet pieņemšanas kustību līdz konkrētiem lēmumiem**, lai pārvērstu datus patiesā organizācijas mācīšanās.

## Avoti un papildu literatūra

- *Lean Analytics*, Alistair Croll un Benjamin Yoskovitz (rīcībspējīgas pret iedomības metrikām, piemērotas produkta lietošanas datiem).
- *Continuous Discovery Habits*, Teresa Torres (produkta lēmumu savienošana ar klientu rezultātu pierādījumiem, ieskaitot pieņemšanas datus).
- *Hooked: How to Build Habit-Forming Products*, Nir Eyal (saglabāšana un ieradumu veidošana un ētiskā robeža starp patiesu vērtību un tumšajiem modeļiem).
- *Measure What Matters*, John Doerr (uz rezultātiem orientēta mērķu noteikšana, piemērojama pieņemšanas mērķu noteikšanai).
