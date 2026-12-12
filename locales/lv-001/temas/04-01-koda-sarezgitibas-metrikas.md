# 4.1 Koda sarežģītības metrikas

## Pārskats un motivācija

**[Ciklomātiskā sarežģītība](https://en.wikipedia.org/wiki/Cyclomatic_complexity)** (cyclomatic complexity), ko 1976. gadā ieviesa Thomas J. McCabe, skaita neatkarīgo ceļu skaitu cauri koda fragmenta vadības plūsmai: katrs `if`, cikls un zars palielina skaitu. Tā joprojām ir visplašāk izmantotā koda sarežģītības metrika gandrīz piecdesmit gadus vēlāk, līdzās radiniekiem, piemēram, kognitīvajai sarežģītībai (kas smagāk vērtē ligzdotu un grūti izsekojamu vadības plūsmu nekā McCabe sākotnējais lineārais skaits) un ligzdošanas dziļumam. Šīm metrikām ir kopīga patiesa, apstiprināta atziņa: kodu ar vairāk neatkarīgiem ceļiem cauri ir grūtāk pilnībā pārbaudīt, grūtāk apsvērt un, gadu desmitiem ilgos empīriskos pētījumos, izmērāmi biežāk satur defektus.

Šī tēma izturas pret šo atziņu ar reālu cieņu, vienlaikus tikpat nopietni uztverot tās robežas. Sarežģītības metrikas mēra vienu konkrētu koda īpašību, un koda bāze var būt vienkārša pēc katras sarežģītības metrikas, vienlaikus būdama slikti projektēta, slikti nosaukta vai konceptuāli nesakarīga tādos veidos, ko neviens zaru skaitīšanas algoritms nevar atklāt. Un otrādi, dažas neapvelkami sarežģītas problēmas patiesi prasa sarežģītu kodu, lai tās pareizi atrisinātu, un komanda, kas tiek spiesta samazināt sarežģītības rādītāju, var radīt kodu, kas iegūst labu rezultātu, patiesībā esot grūtāk saprotams, izkliedējot būtisko sarežģītību pa vairāk failiem un netiešuma slāņiem, nevis samazinot to.

Lielām komandām sarežģītības metrikas atpelna savu vietu kā šķirošanas rīks: veids, kā atrast starp tūkstošiem failu mazo apakškopu, kas visticamāk atmaksās tuvāku skatienu, nevis kā patstāvīgs spriedums par koda kvalitāti. Uzņēmumu un valsts organizācijas, kas uztur koda bāzes, kuras ir pārāk lielas, lai kāds indivīds tās būtu izlasījis pilnībā, ir atkarīgas no šīs šķirošanas funkcijas, lai virzītu deficītu refaktorēšanas un pārskatīšanas piepūli tur, kur tā dos vislielāko labumu.

## Galvenie principi

- **Sarežģītības metrikas prognozē testēšanas un defektu grūtības; tās tieši nemēra kvalitāti.** Uztveriet tās kā vienu ievadi, nevis spriedumu.
- **Sarežģītības rādītājs ir pakļauts manipulācijai ar aptumšošanu, ne tikai ar patiesu vienkāršošanu.** Sarežģītības sadalīšana pa vairāk failiem var pazemināt rādītāju, patiesi nepadarot kodu vieglāk saprotamu.
- **Daļa sarežģītības ir būtiska, nevis nejauša.** Patiesi grūtai problēmai var būt vajadzīgs patiesi sarežģīts kods; mērķis ir samazināt nejaušo sarežģītību, nevis likvidēt visu sarežģītību bez izšķirības.
- **Izmantojiet sarežģītības metrikas šķirošanai, nevis kā individuālu vai komandas rezultātu karti.** Tās norāda, kur skatīties, nevis uz ko vainot.
- **Tendence un izņēmumi ir svarīgāki par jebkuru absolūtu slieksni.** Pieaugoša tendence vai ekstrēms izņēmums ir rīcībspējīgāks nekā viens komandas mēroga vidējais.

## Ieteikumi

### Izmantojiet sarežģītības metrikas, lai šķirotu pārskatīšanas un refaktorēšanas piepūli

Palaidiet sarežģītības analīzi pa visu koda bāzi un izmantojiet rezultātus, lai prioritizētu, kur tuvāka cilvēka pārskatīšana vai refaktorēšanas ieguldījums atmaksātos visvairāk: funkcijas vai faili, kas iegūst rādītāju krietni virs koda bāzes pašas tipiskā diapazona, ir augstākās vērtības vietas, kur skatīties vispirms. Šis šķirošanas lietojums, atrast, kur skatīties, ir sarežģītības metriku aizstāvamākais un vērtīgākais pielietojums, daudz vairāk nekā to izmantošana kā absolūti izturēts/neizturēts vārti.

### Nosakiet sliekšņus attiecībā pret savu koda bāzi, nevis universālu skaitli

Absolūtie sarežģītības sliekšņi, kas nekritiski aizgūti no nozares konvencijas (desmit sarežģītības rādītājs ir bieži citēts praktisks noteikums), var būt vai nu pārāk iecietīgi, vai pārāk stingri atkarībā no jūsu jomas: parsētājam vai noteikumu dzinējam var būt likumīgi augstāka bāzes sarežģītība nekā tipiskam CRUD pakalpojumam. Kalibrējiet savus sliekšņus pret savas koda bāzes faktisko sadalījumu un uztveriet sliekšņa pārkāpumu kā uzaicinājumu skatīties tuvāk, nevis automātisku būvēšanas kļūmi, ja vien jūsu komanda nav apzināti izvēlējusies šo stingrāko politiku, pilnībā apzinoties tās kompromisus.

### Vērojiet manipulāciju ar sadalīšanu bez patiesas vienkāršošanas

Visbiežākais veids, kā sarežģītības rādītāji tiek manipulēti, ir tēmas 1.2 aizvietošanas modelis, piemērots šai konkrētajai metrikai: vienas patiesi sarežģītas funkcijas sadalīšana vairākās mazākās funkcijās, kas atsevišķi iegūst labu rādītāju, kamēr kopējā sistēma paliek tikpat grūti saprotama vai dažkārt kļūst grūtāka, jo loģika tagad ir izkaisīta pa vairāk failiem ar vairāk netiešuma starp tiem. Savienojiet sarežģītības metrikas ar kvalitatīvu pārskatu par to, vai sadalīšana patiesi noskaidroja kodu vai tikai pārvietoja sarežģītību uz vietu, ko metrika vairs nevarēja redzēt.

### Atšķiriet būtisko sarežģītību no nejaušās sarežģītības, pirms reaģējat

Pirms uztverat augstu sarežģītības rādītāju kā problēmu, kas jālabo, jautājiet, vai pamatā esošā problēma patiesi prasa tik daudz neatkarīgu ceļu, nodokļu koda aprēķina loģikai likumīgi ir daudz zaru, piemēram, vai sarežģītība nāk no novēršamiem cēloņiem: dziļi ligzdotiem nosacījumiem, ko varētu saplacināt, dublētas loģikas, ko varētu konsolidēt, vai neskaidrām atbildības robežām, ko varētu pārzīmēt. Tikai otrā kategorija ir patiesa kvalitātes problēma, ko šai metrikai jāvirza jūs labot.

### Izsekojiet tendenci un izņēmumus, ne tikai momentuzņēmuma vidējo

Koda bāzes mēroga vidējā sarežģītības rādītāja neliela kustība reti ir rīcībspējīga pati par sevi; konkrēta faila sarežģītība, kas strauji pieaug pa vairākām izmaiņām, vai neliels skaits ekstrēmu izņēmumu citādi labi uzvedīgā koda bāzē ir daudz noderīgāki signāli. Izsekojiet gan tendenci laika gaitā, gan izņēmumu asti un izmantojiet tos, lai ierosinātu konkrētu, mērķtiecīgu izmeklēšanu, nevis plašu, nefokusētu sarežģītības samazināšanas iniciatīvu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Absolūts universāls slieksnis | Vienkāršs, konsekvents, viegli automatizēt | Ignorē likumīgas jomas atšķirības; var tikt manipulēts ar sadalīšanu |
| Koda bāzei relatīvs slieksnis | Labāk kalibrēts faktiskajam kontekstam | Prasa vairāk iestatīšanas un periodisku pārkalibrēšanu |
| Sarežģītība kā automatizēti būvēšanas vārti | Nodrošina konsekvenci bez cilvēka pārskatīšanas pieskaitāmajām izmaksām | Var bloķēt likumīgi sarežģītu, bet labi projektētu kodu vai atalgot aptumšotu sadalīšanu |
| Sarežģītība kā šķirošanas signāls cilvēka pārskatīšanai | Pieķer patiesas kvalitātes problēmas, ko sadalīšana vien palaistu garām | Prasa vairāk cilvēka pārskatīšanas laika nekā pilnībā automatizēti vārti |

Galvenā spriedze ir **automatizācija pret spriedumu**. Pilnībā automatizēti sarežģītības vārti ir lēti ieviešami un konsekventi, bet tie var gan bloķēt likumīgi sarežģītu, labi projektētu kodu, gan atalgot virspusēju sadalīšanu, kas manipulē rādītāju, patiesi neko nevienkāršojot. Atrisiniet spriedzi, izmantojot automatizētu sarežģītības analīzi, lai atklātu kandidātus pārskatīšanai, un rezervējot faktisko spriedumu, vai šī sarežģītība ir būtiska vai nejauša, vai šis refaktors patiesi noskaidroja vai tikai pārvietoja sarežģītību, cilvēka pārskatītājam, nevis cietiem automatizētiem vārtiem vien.

## Jautājumi apspriešanai ar komandu

1. **Vai mūsu sarežģītības sliekšņi ir kalibrēti pret mūsu pašu koda bāzes faktisko sadalījumu vai nekritiski aizgūti no vispārīgas nozares konvencijas?** Izvelciet savas koda bāzes reālo sarežģītības sadalījumu un pārbaudiet, vai jūsu pašreizējie sliekšņi ir jēgpilni pret to, nevis pieņemiet, ka bieži citēts skaitlis attiecas universāli uz jūsu jomu.

2. **Vai esam kādreiz redzējuši funkciju sadalītu vairākās mazākās, rezultātā iegūtajam kodam patiesi nekļūstot vieglāk saprotamam?** Tā ir skaidrākā šīs tēmas brīdinātās sadalīšanas manipulācijas modeļa pazīme. Paskatieties uz nesenu refaktoru, ko galvenokārt motivēja sarežģītības rādītājs, un godīgi novērtējiet, vai tas uzlaboja patiesu saprotamību.

3. **Kur mūsu koda bāzē sarežģītība ir būtiska problēmai un kur tā ir nejauša un labojama?** Izejiet cauri savām augstākās sarežģītības izņēmumiem un sakārtojiet tos šajās divās kategorijās skaidri, jo tikai otrā kategorija pārstāv patiesu, rīcībspējīgu kvalitātes problēmu.

4. **Vai mēs izmantojam sarežģītības metrikas, lai šķirotu pārskatīšanas piepūli vai kā cietus automatizētus vārtus bez cilvēka sprieduma?** Apspriediet, vai jūsu pašreizējā ieviešanas pieeja atstāj vietu būtiskās pret nejaušās atšķirībai, ko šī tēma iesaka, vai tā uztver katru pārkāpumu identiski neatkarīgi no konteksta.

5. **Vai sarežģītības rādītājs kādreiz ir izmantots, pat neformāli, lai vērtētu atsevišķa inženiera darba kvalitāti?** Tas riskē ar to pašu individuālās vērtēšanas lamatu, pret ko tēma 3.4 brīdina attiecībā uz aktivitātes metrikām, piemērotu šeit koda metrikām, un tas aicina to pašu manipulācijas atbildi.

6. **Kā izskatās mūsu sarežģītības tendence pēdējā gada laikā mūsu kritiskākajiem, visbiežāk mainītajiem failiem?** Apvienojiet to ar izmaiņu apjoma un karstpunktu analīzi no tēmas 4.3, jo fails, kas ir gan ļoti sarežģīts, gan bieži mainīts, ir pelnījis uzmanību krietni pirms tāda, kas ir sarežģīts, bet reti aiztikts.

## Nozaru skatījums

**Jaunuzņēmums.** Sarežģītības metrikas šajā mērogā parasti ir mazāk steidzamas; koda bāzes izmērs ir pietiekami mazs, lai neformāla pazīšana bieži aizstātu formālu mērīšanu. Ieradums, ko vērts agri pieņemt, ir vienkārši reizēm palaist sarežģītības skenēšanu, lai pieķertu konkrētu failu, kas kluši kļūst nepārvaldāms, pirms komanda ir izaugusi pārāk liela, lai to pamanītu neformāli.

**Mazs uzņēmums.** Lielākā daļa moderno statiskās analīzes rīku ziņo sarežģītības metrikas kā daļu no plašākas, bezmaksas vai lētas lintēšanas iestatīšanas; izmantojiet izvadi kā periodisku šķirošanas signālu, nevis ieguldiet speciālos rīkos. Vispirms koncentrējiet uzmanību uz savi visbiežāk modificētajiem failiem.

**Liels uzņēmums.** Sarežģītības metrikas mērogā ir vērtīgākās, apvienotas ar izmaiņu apjoma datiem (tēma 4.3), lai prioritizētu refaktorēšanas ieguldījumu pa koda bāzi, kas ir pārāk liela, lai kāds indivīds to apsekotu manuāli. Kalibrējiet sliekšņus pa pakalpojumu vai jomu, nevis piemērojiet vienu organizācijas mēroga skaitli, jo likumīgā sarežģītība ievērojami atšķiras pa dažādiem sistēmu veidiem.

**Valsts sektors.** Ilgdzīvojošas valsts sistēmas bieži uzkrāj sarežģītību pakāpeniski gadu vai gadu desmitu laikā no pakāpeniskām prasību izmaiņām, un sarežģītības audits var būt pārliecinošs, konkrēts rīks modernizācijas vai refaktorēšanas ieguldījuma pamatošanai ieinteresētajām pusēm, kas citādi varētu uzskatīt sistēmu par vienkārši „strādājošu“ un tāpēc nevērtu ieguldījumu.

## Piemēri

**Uzņēmums.** Maksājumu apstrādes uzņēmums pirmo reizi veica koda bāzes mēroga sarežģītības auditu un atrada vienu darījumu validācijas funkciju ar ciklomātiskās sarežģītības rādītāju vairāk nekā desmit reizes virs koda bāzes mediānas. Izmeklēšana atklāja, ka sarežģītība bija gandrīz pilnībā nejauša: gadiem pakāpeniski pievienota speciālgadījumu apstrāde konkrētiem maksājumu sniedzējiem bija uzkrājusies dziļi ligzdotos nosacījumos, ko varēja pārstrukturēt tīrākā stratēģijas modelī, atdalot sniedzējam specifisko loģiku. Refaktors, kas tika prioritizēts tieši tāpēc, ka sarežģītības audits to identificēja kā vienīgo augstākās vērtības mērķi koda bāzē, samazināja funkcijas sarežģītības rādītāju par vairāk nekā 80% un, vēl svarīgāk, izmērāmi samazināja defektu līmeni tajā konkrētajā koda ceļā nākamo divu ceturkšņu laikā.

**Valsts sektors.** Nodokļu iestādes gadu desmitiem vecais pabalstu aprēķina dzinējs ieguva ārkārtīgi augstus rādītājus sarežģītības metrikās gandrīz katrā funkcijā, ierosinot sākotnēju pieņēmumu, ka visai sistēmai vajag pārrakstīšanu no nulles. Tuvāks, funkcija pa funkcijai pārskats, kas atšķīra būtisko no nejaušās sarežģītības, atklāja, ka lielākā daļa sarežģītības patiesi atspoguļoja pamatā esošos juridiskos noteikumus, kuriem patiesi bija tik daudz likumīgu zaru un speciālgadījumu, ko noteica likums, kamēr mazāka apakškopa nāca no novēršamas dublēšanas starp līdzīgiem aprēķina ceļiem. Komanda mērķēja uz refaktorēšanu tikai nejaušās sarežģītības apakškopu, izvairoties no dārgas, riskantas pilnas pārrakstīšanas, vienlaikus tomēr jēgpilni uzlabojot sistēmas patiesi problemātiskākās jomas.

## Biznesa pamatojums: motivācija, ROI un TCO

Sarežģītības metriku labas izmantošanas atdeve ir mērķtiecīgs, augstas vērtības refaktorēšanas ieguldījums: maksājumu uzņēmuma piemērs iepriekš parāda vienu, labi mērķētu labojumu, kas identificēts caur sarežģītības analīzi, kas izmērāmi samazināja defektus tieši augstākā riska koda ceļā, par daļu no izmaksām, ko būtu prasījusi plaša, nemērķēta refaktorēšanas iniciatīva.

Kopējās īpašumtiesību izmaksas ir zemas: lielākā daļa moderno izstrādes rīku ķēžu aprēķina sarežģītības metrikas automātiski kā daļu no statiskās analīzes (tēma 4.4), un patiesais ieguldījums ir cilvēka sprieduma laiks, lai pareizi interpretētu rezultātus, atšķirot būtisko no nejaušās sarežģītības un pieķerot sadalīšanas manipulāciju, nevis jebkādas nozīmīgas jaunas rīku izmaksas.

## Antimodeļi un lamatas

- **Sarežģītības rādītāja uztveršana kā tiešs kvalitātes spriedums:** tas mēra vienu konkrētu īpašību, nevis kopējo koda kvalitāti.
- **Funkcijas sadalīšana, lai manipulētu rādītāju bez patiesas vienkāršošanas:** sadalīšanas manipulācijas modelis, ko šī tēma nosauc konkrēti.
- **Universāla sliekšņa piemērošana bez kalibrēšanas pret savu koda bāzi:** rada vai nu pārāk iecietīgu, vai pārāk stingru ieviešanu atkarībā no jomas.
- **Sarežģītības metriku izmantošana, lai individuāli vērtētu inženierus:** aicina manipulāciju un nepareizi piemēro metriku, kas paredzēta šķirošanai, nevis spriedumam.
- **Visas sarežģītības uztveršana kā vienlīdz labojamas:** būtiskā sarežģītība no patiesi grūtas problēmas nav defekts, kas jālikvidē.
- **Tendences un izņēmumu ignorēšana par labu plakanam, koda bāzes mēroga vidējam:** palaiž garām rīcībspējīgāko signālu, ko šī metriku saime sniedz.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Sarežģītība netiek mērīta vai tiek mērīta ar nepārbaudītu, vispārīgu universālu slieksni, kas piemērots nekritiski.
- **2. līmenis, Attīstība:** Sarežģītības metrikas tiek vāktas, bet reti uz tām rīkojas, un nav atšķirības starp būtisko un nejaušo sarežģītību.
- **3. līmenis, Standartizācija:** Sliekšņi ir kalibrēti pret koda bāzes pašas sadalījumu, un sarežģītības metrikas konsekventi virza pārskatīšanas un refaktorēšanas šķirošanu visā organizācijā.
- **4. līmenis, Pārvaldība:** Sarežģītības tendence un izņēmumi tiek aktīvi uzraudzīti un apvienoti ar izmaiņu apjoma datiem (tēma 4.3), lai prioritizētu refaktorēšanas ieguldījumu; sadalīšanas manipulācija tiek aktīvi vērota.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem, izmērāmiem defektu līmeņa uzlabojumiem, kas tieši izsekojami līdz ar sarežģītību informētam refaktorēšanas ieguldījumam, un sarežģītības dati ir ikdienas, uzticama ievade inženierijas ieguldījumu lēmumiem.

## Idejas diskusijai

1. Kura ir mūsu vienīgā sarežģītākā funkcija vai fails un vai tās sarežģītība ir būtiska vai nejauša?
2. Vai esam kādreiz manipulējuši sarežģītības rādītāju ar sadalīšanu bez reālas vienkāršošanas?
3. Vai mūsu sliekšņi ir kalibrēti pret mūsu pašu koda bāzi vai nekritiski aizgūti?
4. Kur augsta sarežģītība pašlaik pārklājas ar augstu izmaiņu apjomu mūsu koda bāzē?
5. Vai sarežģītības dati ir kādreiz informējuši refaktorēšanas ieguldījuma lēmumu vai tie stāv neizmantoti?

## Galvenie secinājumi

- Sarežģītības metrikas, piemēram, **ciklomātiskā sarežģītība**, prognozē testēšanas un defektu grūtības; tās tieši nemēra kopējo koda kvalitāti.
- Atšķiriet **būtisko sarežģītību** (no patiesi grūtas problēmas) no **nejaušās sarežģītības** (novēršama ar labāku dizainu), pirms reaģējat uz augstu rādītāju.
- Vērojiet **sadalīšanas manipulāciju**: koda sadalīšanu, lai pazeminātu rādītāju, patiesi neko nevienkāršojot.
- Izmantojiet sarežģītības metrikas **šķirošanai**, virzot cilvēka pārskatīšanas un refaktorēšanas piepūli, nevis kā individuālu rezultātu karti vai stingrus automatizētus vārtus.
- Kalibrējiet sliekšņus pret **savas koda bāzes sadalījumu** un izsekojiet **tendenci un izņēmumus**, ne tikai plakanu vidējo.

## Avoti un papildu literatūra

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): sākotnējais ciklomātiskās sarežģītības raksts.
- *Code Complete*, Steve McConnell (praktiski norādījumi par sarežģītības pārvaldību programmatūras būvniecībā).
- *Working Effectively with Legacy Code*, Michael Feathers (paņēmieni sarežģītības drošai samazināšanai esošā, grūti maināmā kodā).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): kognitīvās sarežģītības metrika un tās atšķirība no ciklomātiskās sarežģītības.
