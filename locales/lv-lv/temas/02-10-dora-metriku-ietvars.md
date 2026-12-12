# 2.10 DORA metriku ietvars

## Pārskats un motivācija

**[DORA metrikas](https://dora.dev/guides/dora-metrics/)** nāk no programmas [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment, vairāku gadu pētniecības pasākuma, vēlāk publicēta kā Nicole Forsgren, Jez Humble un Gene Kim grāmata *Accelerate*, kas aptaujāja desmitiem tūkstošu inženierijas profesionāļu, lai atrastu, kuras piegādes prakses korelē ar organizācijas sniegumu. Rezultāts bija četras metrikas, savienotas pa pāriem: izvietošanas biežums un izmaiņu izpildes laiks mēra ātrumu; izmaiņu kļūmju īpatsvars un neveiksmīgas izvietošanas atjaunošanas laiks, bieži saīsināts kā vidējais atjaunošanas laiks (MTTR), mēra stabilitāti. Pētījuma atklājums, kas padarīja ietvaru nozīmīgu, bija tas, ka elites izpildītāji bija ātri un stabili vienlaikus, apgāžot pieņēmumu, ka ātrums un drošība ir savstarpēji apmaināmi, un šis atklājums joprojām ir skaidrākais darbā pieejamais piemērs šīs grāmatas tēmas 1.2 aizsargbarjeru savienošanas principam: stimulēta ātruma metrika, savienota ar stabilitātes aizsargbarjeru, ir tas, ko labākās organizācijas patiešām dara.

Šī grāmata DORA aptver šajā daļā pēdējo, apzināti, nevis kā daļas organizējošo ietvaru. Šī novietošana nav pētījuma noraidījums, kas joprojām ir patiesi stingrs un izmantošanas vērts. Tā atspoguļo konkrētu, reālu ierobežojumu: DORA mēra, cik ātri un cik droši cauruļvads kustas, bet klusē par to, kas pa cauruļvadu kustas. Komanda var uzrādīt izcilus DORA skaitļus, kamēr tās faktiskā izvade ir kluši novirzījusies uz defektu pārstrādi vai ir atstājusi tehnisko parādu un drošības darbu bez kapacitātes, modelis, ko tēmu 2.1 līdz 2.4 Flow Framework ir veidots, lai konkrēti atklātu un ko DORA nevar redzēt. Izmantojiet DORA tā, kā šī tēma to piedāvā: labi apstiprināts, šaurāks atsauces mērījums cauruļvada mehānikai, nevis visa piegādes veselības aina.

Lielām komandām DORA atlikusī, patiesā vērtība ir salīdzināmība. Metrika, kas konsekventi aprēķināta no cauruļvada un incidentu datiem, ļauj organizācijai salīdzināt piegādes spēju daudzās komandās, kas strādā dažādās jomās, bez ābolu pret apelsīniem problēmas, kas pārņem lielāko daļu starpkomandu salīdzinājumu. Uzņēmumu organizācijas joprojām to izmanto, lai prioritizētu platformas ieguldījumus; valsts organizācijas joprojām to izmanto, lai ar pierādījumiem parādītu, ka modernizācijas programma izmērāmi uzlaboja piegādes mehāniku. Uztveriet to kā DORA pareizo, ierobežoto uzdevumu un izmantojiet Flow Framework tēmas agrāk šajā daļā plašākam jautājumam par to, vai vispār tiek piegādātas pareizās lietas.

## Galvenie principi

- **DORA mēra cauruļvadu, nevis vērtību, kas pa to plūst.** Tēma 2.1 nosauc šo plaisu tieši; izmantojiet plūsmas sadalījumu (tēma 2.3), lai redzētu to, ko DORA nevar.
- **Ātrums un stabilitāte tiek mērīti kopā, nekad atsevišķi.** DORA informēts informācijas panelis bez abām pusēm patiesībā neizmanto ietvaru.
- **Definīcijas konsekvence ir svarīgāka par neapstrādāto skaitli.** Komanda, kas pāriet no „vidējas“ uz „augstu“ veiktspēju konsekventi definētā metrikā, ir reāls signāls; salīdzināt divas atšķirīgi aprēķinātas komandas nav.
- **DORA mēra sistēmu, nevis indivīdus.** Šo metriku piemērošana atsevišķiem inženieriem lauž ietvara statistisko pamatu un aicina tieši to manipulāciju, pret ko brīdina tēma 1.2.
- **Visas četras metrikas ir aizstājēji, nevis mērķi.** Tās korelē ar organizācijas sniegumu; dzīšanās pēc paša skaitļa, atrauti no patiesa piegādes uzlabojuma, sakauj ietvara mērķi.

## Ieteikumi

### Instrumentējiet izvietošanas biežumu no cauruļvada, skaitot tikai produkcijas laidienus

**Izvietošanas biežums** mēra, cik bieži komanda veiksmīgi izlaiž produkcijā. Skaitiet tikai veiksmīgas produkcijas izvietošanas, instrumentētas automātiski no CI/CD cauruļvada datiem, nekad pašziņotas. Vērojiet konkrēti aizvietošanas manipulāciju, vienas jēgpilnas izmaiņas sadalīšanu vairākās triviālās izvietošanās tikai, lai uzpūstu skaitu, izsekojot izvietošanas izmēru līdzās biežumam: samazinošs vidējais izmērs līdzās pieaugošam skaitam ir skaidrākā pazīme, ka tas notiek.

### Instrumentējiet izmaiņu izpildes laiku no pirmās apņemšanās līdz produkcijai

**Izmaiņu izpildes laiks** mēra laiku no koda izmaiņas pirmās apņemšanās līdz tās veiksmīgai izvietošanai produkcijā. Ziņojiet gan mediānu, gan augstu procentili, ne tikai vidējo, sekojot tēmas 1.6 norādījumiem par šķībiem laika datiem, un vērojiet definīcijas novirzi jebkurā galapunktā, kas glaimo skaitlim bez jebkāda patiesa uzlabojuma.

### Definējiet izmaiņu kļūmju īpatsvaru rakstiski, pirms salīdzināt pa komandām

**Izmaiņu kļūmju īpatsvars** mēra izvietošanu procentu, kas izraisa kļūmi, kurai nepieciešams novēršanas darbs, atgriešanu, ātro labojumu vai incidentu. Tā ir grūtākā no četrām, ko definēt konsekventi, jo „kļūme“ nav pašsaprotami objektīva. Vienojieties par rakstisku definīciju, pirms salīdzināt komandas; bez tās šķietami taisnīgs salīdzinājums var nopietni maldināt. Vērojiet aizdomīgi ātru uzlabojumu bez pamatā esošas procesa izmaiņas, skaidrāko pazīmi par definīcijas manipulāciju, nevis patiesu progresu.

### Mēriet atjaunošanas laiku no atklāšanas, nevis no izvietošanas notikuma

**Neveiksmīgas izvietošanas atjaunošanas laiks** mēra, cik ilgi aizņem pakalpojuma atjaunošana, kad izvietošana izraisa kļūmi. Sāciet pulksteni atklāšanas brīdī, nevis pašā izvietošanas notikumā, lai skaitlis atspoguļotu patiesu atjaunošanas kavējumu, nevis uzraudzības plaisu. Ieguldiet konkrēti automātiskā atgriešanas spējā, visbiežākajā svirā šīs metrikas patiesai uzlabošanai, nevis incidenta pāragrai atzīšanai par atrisinātu.

### Izmantojiet plūsmas metrikas, nevis DORA, lai diagnosticētu, kāpēc skaitlis pakustējās

Kad DORA metrika mainās, četri skaitļi vien reti izskaidro, kāpēc. Izmantojiet cikla laika sadalīšanu (tēma 2.6), plūsmas slodzi (tēma 2.4) un plūsmas sadalījumu (tēma 2.3) kā diagnostikas slāni zem DORA kopsavilkuma skaitļiem un nekad neizmantojiet DORA metriku individuālā snieguma pārskatā, visnodarīgākajā ļaunprātīgajā izmantojumā, kuram šis ietvars ir pakļauts.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Pilns DORA ietvars, visas četras metrikas savienotas | Ar pētījumiem apstiprināts, pretojas manipulācijai caur savienošanu, nodrošina taisnīgu starpkomandu salīdzinājumu | Klusē par to, kāda veida vērtība tiek piegādāta; tam līdzās vajag Flow Framework šai ainai |
| DORA kā šīs daļas vienīgais organizējošais metriku komplekts | Vienkārši, pazīstami lielākajai daļai inženierijas vadītāju | Pilnībā palaiž garām vērtības maisījuma jautājumu, šīs grāmatas iemesls to šeit deprioritizēt |
| DORA plus Flow Framework kopā | Redzama gan cauruļvada mehānika, gan vērtības maisījums | Prasa uzturēt divas metriku vārdnīcas vienas vietā |
| DORA piemērota individuālā līmenī | Dažiem vadītājiem šķiet tieši rīcībspējīga | Lauž ietvara statistisko derīgumu; spēcīga Goodharta likuma ietekme |

Galvenā spriedze ir **mehāniskā stingrība pret biznesa saprotamību**. DORA četras metrikas ir precīzi definētas un ar pētījumiem apstiprinātas, kas padara tās lieliskas cauruļvada snieguma salīdzināšanai pa komandām, bet šī pati precizitāte ir šauri ierobežota ar pašu cauruļvadu un neko nesaka par to, vai pa to plūst pareizais darbs. Atrisiniet spriedzi, paturot DORA kā atsauces slāni cauruļvada veselībai, tēmas 2.10 pareizā vieta šīs grāmatas struktūrā, vienlaikus izmantojot Flow Framework tēmas agrāk šajā daļā biznesa pusei vērstajam vērtības maisījuma jautājumam, nevis mēģinot likt DORA atbildēt uz jautājumu, kuram tā nekad nebija paredzēta.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs instrumentējam visas četras DORA metrikas no cauruļvada vai dažas no tām ir pašziņoti aprēķini?** Ietvars, kas veidots uz objektīva, ar pētījumiem apstiprināta mērījuma, zaudē lielu daļu savas vērtības brīdī, kad skaitlis kļūst par labāko minējumu. Auditējiet katras metrikas faktisko datu avotu (tēma 1.5).

2. **Vai visām komandām, ko salīdzinām, izmantojot DORA metrikas, ir vienādas izvietošanas, izmaiņu un kļūmes definīcijas?** Salīdzinājums starp komandām, kas izmanto dažādas definīcijas, patiesībā nav salīdzinājums un var radīt netaisnīgus spriedumus par relatīvo sniegumu.

3. **Vai kāds mūsu organizācijā ir izmantojis DORA metriku individuālā snieguma pārskatā, formāli vai neformāli?** Tas ir vienīgais nodarīgākais ietvara ļaunprātīgs izmantojums un bieži notiek kluši. Pajautājiet tieši un esiet gatavi neērtai, bet nepieciešamai atbildei.

4. **Vai mūsu DORA skaitļi varētu būt izcili, kamēr mūsu plūsmas sadalījums (tēma 2.3) ir kluši novirzījies uz pārstrādi vai prom no funkcijām?** Tā ir tieši tā plaisa, ko DORA vien nevar redzēt. Izvelciet abus skaitļu kopumus kopā un pārbaudiet, vai tie stāsta konsekventu stāstu.

5. **Kad viena no mūsu DORA metrikām pakustas, vai mums ir plūsmas metriku diagnostika, lai izskaidrotu, kāpēc?** DORA skaitlis vien pasaka, ka kaut kas mainījies, nevis ko. Pārbaudiet, vai jūsu komandas var atbildēt „kāpēc izpildes laiks šomēnes pieauga“ ar datiem, vai tikai ar minējumiem.

6. **Kā mainītos mūsu četri DORA skaitļi, ja mēs apzināti mēģinātu manipulēt katru no tiem, un vai mēs to pamanītu?** Izejiet cauri izvietošanas biežumam, izpildes laikam, izmaiņu kļūmju īpatsvaram un atjaunošanas laikam pa vienam, tēmas 1.2 pamatdisciplīnas praktisks pielietojums šim konkrētajam ietvaram.

## Nozaru skatījums

**Jaunuzņēmums.** DORA ātruma metrikas parasti nāk dabiski mazai komandai, kas jau izvieto bieži; grūtākā disciplīna ir izmaiņu kļūmju īpatsvara un atjaunošanas laika instrumentēšana godīgi, nevis stabilitātes pieņemšana, jo nekas vēl nav nopietni salūzis. DORA savienošana pat ar neformālu plūsmas elementu sadalījumu (tēma 2.2) agri novērš viltus piegādes veselības izjūtas veidošanu ap vienu cauruļvada ātrumu.

**Mazs uzņēmums.** Lielākā daļa modernu CI/CD un versiju kontroles platformu eksportē izvietošanas biežuma un izpildes laika datus ar minimālu iestatīšanu; izvietošanu sasaistīšana ar incidentiem izmaiņu kļūmju īpatsvaram parasti prasa vairāk manuāla darba. Sāciet ar divām ātruma metrikām un pievienojiet stabilitātes izsekošanu, tiklīdz pastāv neformāls incidentu žurnāls, pret ko saistīt.

**Liels uzņēmums.** DORA lielākā atlikusī vērtība šajā mērogā ir taisnīgs, konsekvents starpkomandu salīdzinājums platformas ieguldījumu lēmumiem. Standartizējiet definīcijas visā organizācijā (tēma 1.4), automatizējiet instrumentēšanu centrāli un savienojiet katru DORA ziņojumu ar plūsmas sadalījuma skatu, lai vadība redz gan cauruļvada ātrumu, gan vērtības maisījumu kopā, nevis vienu bez otra.

**Valsts sektors.** DORA metrikas joprojām dod modernizācijas programmai aizstāvamu, ar pētījumiem pamatotu veidu, kā uzraudzības struktūrām parādīt piegādes mehānikas uzlabojumu. Ziņojiet visas četras metrikas kopā, nekad neizvēloties glaimojošo pusi, un savienojiet tās ar plūsmas sadalījumu, lai ziņojums atbild arī uz grūtāko, svarīgāko jautājumu par to, ko ātrākais cauruļvads patiesībā piegādā.

## Piemēri

**Uzņēmums.** Liela telekomunikāciju uzņēmuma platformas modernizācijas programma konsekventi instrumentēja visas četras DORA metrikas četrdesmit produktu komandās un parādīja patiesu pārvietošanos no zema snieguma joslām uz augsta snieguma joslām astoņpadsmit mēnešu laikā, izvietošanas biežums aptuveni desmitkāršojies, izpildes laiks no nedēļām uz dienām, izmaiņu kļūmju īpatsvars nemainīgs. Valdes loceklis, pārskatot prezentāciju, uzdeva jautājumu, uz ko DORA skaitļi vien nevarēja atbildēt: cik liela daļa no šīs ātrākās piegādes bija jauna klientu vērtība pret pārstrādi. Inženierijas organizācijai nebija atbildes, līdz tā nākamajā ceturksnī pieņēma plūsmas elementu klasifikāciju, kas parādīja, ka funkciju darbs patiesībā bija samazinājies kā kopējās izvades daļa, pat kad DORA ātruma skaitļi uzlabojās, atklājums, kas pārveidoja programmas nākamā gada prioritātes.

**Valsts sektors.** Štata valdības IT modernizācijas birojs pieņēma DORA metrikas kā līguma nosacījumu, lai salīdzinātu vairāku konkurējošu piegādātāju komandu piegādes spēju, efektīvs ietvara salīdzināmības pielietojums. Viena piegādātāja augstais izvietošanas biežums, kad līdzās tam tika prasīts izmaiņu kļūmju īpatsvars, izrādījās korelējam ar kļūmju īpatsvaru gandrīz trīs reizes augstāku nekā tā līdziniekiem, informācija, kas tieši informēja biroja lēmumu par līguma atjaunošanu. Birojs vēlāk pievienoja plūsmas sadalījuma prasību tiem pašiem līgumiem pēc tam, kad atklāja, ka piegādātājs ar labākajiem DORA skaitļiem bija arī tas, kas tērēja mazāko kapacitātes daļu drošības novēršanas darbam, ko līgums konkrēti prasīja.

## Biznesa pamatojums: motivācija, ROI un TCO

DORA labas pieņemšanas atdeve tās pareizajā tvērumā ir aizstāvama, uz pierādījumiem balstīta atbilde uz „vai mūsu piegādes cauruļvads kļūst ātrāks un drošāks“, kas joprojām ir viens no vieglāk atrisināmiem inženierijas jautājumiem, uz ko atbildēt ar pārliecību. Šī atbilde attaisno platformas un rīku ieguldījumus ar reāliem skaitļiem un ļauj vadībai salīdzināt konkurējošus ieguldījumus uz taisnīga, konsekventa pamata, tieši tā, kā tā vienmēr ir darījusi.

Kopējās īpašumtiesību izmaksas ir integrācijas darbs, kas saista izvietošanas notikumus ar incidentu ierakstiem izmaiņu kļūmju īpatsvaram un atjaunošanas laikam, nenozīmīgs pa lielu, neviendabīgu rīku ainavu. Papildu izmaksas par DORA savienošanu ar Flow Framework tēmām agrāk šajā daļā ir salīdzinoši nelielas, jo plūsmas elementu klasifikācija ir ziņošanas konvencija, kas uzlikta uz esošā darba, nevis paralēla mērīšanas sistēma, un atdeve, tieši to vērtības maisījuma aklo zonu pieķeršana, ko ilustrē iepriekš minētais telekomunikāciju piemērs, ir pilnībā šī pieticīgā papildu ieguldījuma vērta.

## Antimodeļi un lamatas

- **DORA uztveršana kā visa piegādes veselības aina:** manipulācijas vektors, ko šīs tēmas novietojums ir paredzēts novērst. Organizācija var uzrādīt patiesi izcilus DORA skaitļus, ātras, biežas, stabilas izvietošanas, kamēr tās faktiski piegādātā vērtība ir kluši novirzījusies uz pārstrādi vai prom no funkcijām, un DORA četras metrikas vien nekad neatklās šo nobīdi, jo tās nekad nav izveidotas, lai to mērītu. Aizsargbarjera ir katra DORA ziņojuma savienošana ar plūsmas sadalījumu (tēma 2.3), lai ātrs, stabils cauruļvads, kas piegādā nepareizo darba maisījumu, ir redzams, nevis sajaukts ar patiesu piegādes veselību.
- **Ziņošana tikai par DORA ātruma pusi:** sakauj ietvara galveno atklājumu, ka ātrums un stabilitāte kustas kopā augstas veiktspējas izpildītājiem.
- **DORA metriku izmantošana individuālos snieguma pārskatos:** lauž ietvara statistisko derīgumu un aicina spēcīgu manipulāciju.
- **Komandu salīdzināšana ar nekonsekventām definīcijām:** rada salīdzinājumus, kas izskatās taisnīgi, bet nav.
- **Pašziņoti DORA skaitļi cauruļvadā instrumentētu vietā:** ievieš tieši to novirzi, ko ietvars bija paredzēts novērst.
- **DORA uztveršana kā diagnostiskas, nevis kopsavilkuma:** atstāj komandu nespējīgu izskaidrot, kāpēc skaitlis pakustējās, bez plūsmas metriku slāņa zem tā.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** DORA metrikas, ja tiek izsekotas vispār, ir pašziņotas, nekonsekventi definētas un nekad nav savienotas ar plūsmas datiem.
- **2. līmenis, Attīstība:** Dažas komandas instrumentē DORA no cauruļvada, bet definīcijas atšķiras un nav plūsmas sadalījuma pretstata, pret ko pārbaudīt.
- **3. līmenis, Standartizācija:** Visas četras DORA metrikas tiek instrumentētas konsekventi no cauruļvada un incidentu datiem, ar kopīgām definīcijām, un tiek ikdienā rādītas līdzās plūsmas sadalījumam.
- **4. līmenis, Pārvaldība:** DORA un plūsmas metrikas tiek pārskatītas kopā kā standarta pāris katrā organizācijas līmenī, un DORA nekad netiek izmantota individuālai vērtēšanai.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem gadījumiem, kur plūsmas sadalījums pieķēra vērtības maisījuma problēmu, ko izcili DORA skaitļi vien bija slēpuši, un apzināti izmanto abus ietvarus atšķirīgiem jautājumiem, uz kuriem katrs atbild.

## Idejas diskusijai

1. Kur mūsu četras DORA metrikas šobrīd godīgi mūs novieto snieguma līmeņu spektrā?
2. Vai mūsu DORA skaitļi varētu izskatīties izcili, kamēr mūsu plūsmas sadalījums ir kluši novirzījies? Vai esam to kādreiz pārbaudījuši?
3. Vai kāds ir kādreiz izmantojis DORA skaitli, lai vērtētu indivīdu, pat neformāli?
4. Ja konkurents publicētu savus DORA skaitļus, vai mūsējie salīdzinātos labvēlīgi un vai šis salīdzinājums patiesībā mums pateiktu, kurš piegādā vairāk reālas vērtības?

## Galvenie secinājumi

- DORA četras metrikas, **izvietošanas biežums, izpildes laiks, izmaiņu kļūmju īpatsvars un atjaunošanas laiks**, pēc dizaina savieno ātrumu ar stabilitāti un joprojām ir patiesi ar pētījumiem apstiprinātas.
- Šī grāmata novieto DORA **šīs daļas beigās**, jo tā mēra cauruļvadu, nevis vērtību, kas pa to plūst; savienojiet to ar plūsmas sadalījumu (tēma 2.3) pilnākai ainai.
- Tēmas galvenais manipulācijas vektors ir **izcilu DORA skaitļu sajaukšana ar pilnīgu piegādes veselību**; aizsargbarjera ir vienmēr ziņot DORA līdzās plūsmas sadalījumam.
- **Nekad neizmantojiet DORA metrikas individuālos snieguma pārskatos**; ietvara derīgums ir atkarīgs no sistēmas līmeņa, nevis individuāla līmeņa mērīšanas.
- Izmantojiet **plūsmas metrikas kā diagnostikas slāni** zem DORA kopsavilkuma skaitļiem, kad kāds no tiem pakustas.

## Avoti un papildu literatūra

- Forsgren, Nicole, Jez Humble un Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programma. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr un George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois un John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
