# 3.3 Snieguma metrikas un rezultātu aizstājēji

## Pārskats un motivācija

**Sniegums** (Performance), burts P SPACE ietvarā (tēma 3.1), ir dimensija, ko visbiežāk sajauc ar aktivitāti, un tieši šīs sajaukšanas novēršanai šī tēma pastāv. Sniegums jautā, vai inženiera vai komandas darbs patiesi radīja labu [rezultātu](https://en.wikipedia.org/wiki/Outcome_(probability)): funkciju, kas tika piegādāta un darbojās, sistēmu, kas palika uzticama, izmaiņu, kas pavirzīja biznesa vai lietotāju metriku pareizajā virzienā. Aktivitāte (tēma 3.4) jautā tikai, cik daudz kustības notika. Komanda var būt ļoti aktīva un ar zemu sniegumu, nepārtraukti piegādājot nelielas izmaiņas, kas nekad nepavirza rezultātu, un pretējais ir tikpat iespējams: komanda, kas piegādā reti, bet kuras izmaiņas uzticami nolaižas tieši pareizi.

Šīs dimensijas grūtība ir tā, ka rezultātu bieži nevar attiecināt uz vienu cilvēku vai pat vienu komandu; programmatūras rezultāti rodas no sadarbības, no lēmumiem, kas pieņemti mēnešus agrāk cilvēku, kuri kopš tā laika pārgājuši uz citiem projektiem, no tirgus apstākļiem, ko neviens inženieris nekontrolē. SPACE pētnieki bija skaidri šajā jautājumā: sniegums jāmēra sistēmas vai komandas līmenī, izmantojot vairākus saplūstošus signālus, nevis jāsamazina līdz vienam skaitlim un noteikti nav jāattiecina uz atsevišķu inženieri izolēti. Šī tēma nopietni uztver šos norādījumus un uzskata individuālās snieguma attiecināšanas par lamatām, no kurām aktīvi jāizvairās, nevis par saīsni, ko ņemt, kad tas ir ērti.

Lielām komandām pareiza snieguma mērīšana ir tas, kas atšķir metriku programmu, kas patiesi uzlabo rezultātus, no tādas, kas tikai atalgo redzamu aizņemtību. Uzņēmumu organizācijām, kas salīdzina sniegumu daudzās komandās, vajag signālus, kas pretojas manipulācijai caur neapstrādātu izvades apjomu; valsts organizācijām, kas pamato tehnoloģiju ieguldījumus uzraudzības struktūrām, jāparāda, ka inženierijas piepūle radīja reālus rezultātus, ne tikai piegādātus artefaktus, kas ir tieši tēmas 1.3 rezultātu pār izvadi princips, piemērots šai konkrētajai dimensijai.

## Galvenie principi

- **Sniegums mēra, vai darbs radīja labu rezultātu, nevis cik daudz darba notika.** Tā ir galvenā atšķirība no aktivitātes dimensijas.
- **Izmantojiet vairākus saplūstošus signālus, nekad vienu snieguma skaitli.** Neviens atsevišķs aizstājējs nav pietiekami uzticams, lai stāvētu viens.
- **Mēriet komandas vai sistēmas līmenī.** Individuāla rezultāta attiecināšana parasti ir neuzticama un aicina tieši to manipulāciju, pret ko šī grāmata brīdina visā tekstā.
- **Kvalitāte ir snieguma daļa, nevis atsevišķs jautājums.** Darbs, kas tiek piegādāts, bet sabojā kaut ko citu, patiesībā nesniedza labu sniegumu.
- **Snieguma signāls bez pievienota lēmuma ir dekorācija**, tieši pēc tēmas 1.1 vispārīgā principa, piemērota šai dimensijai.

## Ieteikumi

### Apvienojiet vairākus saplūstošus signālus, nevis vienu snieguma vērtējumu

Smeļiet snieguma pierādījumus no vairākiem avotiem: izmaiņu kļūmju īpatsvars (tēma 2.10) un defektu izlaišanas īpatsvars (tēma 5.1) kvalitātei, izvietošanas rezultāti, kas saistīti ar faktisko funkciju pieņemšanu (tēma 5.2), lai uzzinātu, vai darbs bija svarīgs, un kvalitatīvs līdzstrādnieku vai vadītāju novērtējums par komandas ieguldījumu stratēģiskajos mērķos kontekstam, ko tīra metrika nevar fiksēt. Neviens no šiem nav uzticams viens pats; kopā, kad tie saplūst uz to pašu secinājumu, tie ir daudz uzticamāki nekā jebkurš atsevišķs skaitlis varētu būt.

### Mēriet komandas līmenī, pretojieties individuālai attiecināšanai

Programmatūras rezultāti reti ir viena cilvēka darba produkts; tie rodas no dizaina lēmumiem, pārskatīšanas atsauksmēm, iepriekšējā darba, ko veikuši cilvēki, kas kopš tā laika, iespējams, atstājuši komandu, un sadarbības pāri robežām. Rezultāta attiecināšana uz vienu inženieri parasti ir viltus precizitāte, kas ignorē šo realitāti un rada spēcīgu stimulu indivīdiem sargāt atzinību, nevis brīvi sadarboties, tieši tāda stimulu kropļojuma veids, pret ko brīdina tēma 1.2.

### Iekļaujiet kvalitāti snieguma definīcijā tieši

Funkcija, kas tiek piegādāta laikā, bet izraisa produkcijas incidentu vilni, nesniedza labu sniegumu, kaut arī naivs tikai izvades skatījums to saskaitītu kā piegādātu. Iebūvējiet izmaiņu kļūmju īpatsvaru, defektu izlaišanas īpatsvaru un pēc laidiena incidentu datus tieši tajā, kā jūs vērtējat sniegumu, nevis uztveriet kvalitāti kā atsevišķu, atvienotu jautājumu, kas mērīts tikai šīs grāmatas 4. un 6. daļā.

### Izmantojiet snieguma datus, lai informētu ieguldījumu un procesa lēmumus, nevis individuālos reitingus

Produktīvs snieguma datu lietojums ir izlemt, kur ieguldīt tālāk (komanda, kas konsekventi piegādā stiprus rezultātus, ir pelnījusi vairāk resursu un autonomijas) un kur izmeklēt (komanda, kuras darbs konsekventi neizdodas, ir pelnījusi palīdzību, nevis vainu, pēc tēmas 1.1 diagnostikas ietvarojuma). Indivīdu vai komandu konkurējoša klasificēšana vienu pret otru pēc snieguma datiem aicina tieši to manipulāciju un morāles bojājumu, pret ko šī grāmata brīdina, un reti rada labākus rezultātus nekā diagnostikas lietojums.

### Esiet godīgi par attiecināšanas robežām, īpaši platformas un iespēju komandām

Komandām, kas būvē kopīgu infrastruktūru, iekšējos rīkus vai platformas iespējas (grāmatas māsas grāmatas `software-engineering-guide` platformas inženierijas tēma to aptver tieši), bieži vien to ieguldījums rezultātos ir vairākus soļus attālināts no jebkuras atsevišķas klientiem vērstas metrikas. Mēriet šo komandu sniegumu caur to ietekmi uz komandām, kuras tās iespējo, to platformas pieņemšanu, berzes samazinājumu, ko ziņo izmantotājas komandas, nevis uzspiežot nepiemērotu tiešo rezultātu metriku darbam, kas pēc būtības ir netiešs.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Viens snieguma vērtējums uz komandu | Vienkārši prezentēt un salīdzināt | Viltus precizitāte; slēpj, kurš pamatā esošais signāls faktiski virzīja vērtējumu |
| Vairāki saplūstoši signāli | Uzticamāk, pretojas vienas metrikas manipulācijai | Grūtāk apkopot vienā skaitlī; interpretēšanai vajag vairāk konteksta |
| Komandas līmeņa snieguma mērīšana | Atbilst tam, kā programmatūras rezultāti faktiski rodas | Nevar tieši atbildēt uz jautājumiem par individuālu ieguldījumu |
| Individuāla līmeņa snieguma attiecināšana | Šķiet tieši rīcībspējīgāka pārskatiem | Parasti viltus precizitāte; spēcīgs manipulācijas un atzinības sargāšanas risks |

Galvenā spriedze ir **precizitāte pret godīgumu**. Viens snieguma skaitlis uz komandu vai, vēl ļaunāk, uz indivīdu ir viegli salīdzināms un klasificējams, bet šī precizitāte parasti ir nepatiesa, slēpjot reālu nenoteiktību par attiecināšanu un kvalitāti aiz tīra izskata skaitļa. Atrisiniet spriedzi, pieņemot mazāk sakārtotu, daudzsignālu ainu kā godīgo, un pretojoties vadības vai snieguma pārskatīšanas procesu spiedienam sabrukt to atpakaļ vienā, nepatiesi precīzā vērtējumā.

## Jautājumi apspriešanai ar komandu

1. **Vai mūsu pašreizējā snieguma mērīšana apvieno vairākus saplūstošus signālus vai paļaujas uz vienu skaitli, kas šķiet precīzāks, nekā tas patiesībā ir?** Auditējiet visu, ko pašlaik saucat par „snieguma metriku“, un pārbaudiet, cik daudz neatkarīgu, saplūstošu signālu patiesībā tajā ieplūst.

2. **Vai esam kādreiz attiecinājuši komandas vai indivīda sniegumu, neņemot vērā rezultāta faktiskās rašanās sadarbības, starpkomandu raksturu?** Izvēlieties nesenu veiksmes stāstu un izsekojiet, cik daudz no tā bija atkarīgs no cilvēkiem, lēmumiem vai iepriekšēja darba ārpus atzītās komandas vai indivīda.

3. **Vai mūsu snieguma mērīšana ietver kvalitāti vai tikai piegādes ātrumu un izvades apjomu?** Piegādāta funkcija, kas vēlāk izraisīja ievērojamus produkcijas incidentus, nedrīkstētu iegūt augstu snieguma vērtējumu; pārbaudiet, vai jūsu pašreizējā mērīšana patiesi pieķertu šo gadījumu.

4. **Kā mēs mērām platformas vai iespēju komandu sniegumu, kuru ieguldījums rezultātos ir netiešs?** Ja godīga atbilde ir „mēs to nedarām labi“, šo plaisu ir vērts nosaukt un risināt tieši, nevis atstāt šīs komandas faktiski nemērītas vai netaisnīgi mērītas pret klientiem vērstām rezultātu metrikām, kas neatbilst to darbam.

5. **Vai snieguma dati kādreiz ir izmantoti, lai konkurējoši klasificētu indivīdus vienu pret otru, formāli vai neformāli?** Šī novirze, līdzīga apmierinātības datu riskam tēmā 3.2, bojā gan datu godīgumu, gan komandas gatavību sadarboties atklāti.

6. **Kad mūsu saplūstošie signāli nesaskan, piemēram, augsts piegādes ātrums, bet pieaugošs defektu līmenis, ko mēs secinām un vai mūsu process labi apstrādā šo nesaskaņu?** Signālu nesaskaņa pati par sevi ir vērtīga informācija; apspriediet, vai jūsu komanda to pašlaik uztver kā troksni, ko ignorēt, vai kā patiesu atradumu, ko vērts izmeklēt.

## Nozaru skatījums

**Jaunuzņēmums.** Sniegums parasti ir redzams tieši: vai funkcija darbojās, vai klienti to pieņēma, vai metrika pakustējās. Formāla daudzsignālu mērīšana šajā mērogā bieži ir nevajadzīga; risks tā vietā ir panākumu vai neveiksmes pārāk ātra attiecināšana uz vienu personu ātri kustīgā, ļoti sadarbīgā mazā komandā, kur atzinība un vaina reti pieder tikai vienam indivīdam.

**Mazs uzņēmums.** Apvienojiet jebkurus piegādes un kvalitātes datus, kas jums jau ir (tēma 2.10, tēma 5.1), ar tiešu, godīgu sarunu par to, vai nesenais darbs patiesi palīdzēja uzņēmumam, nevis būvējiet formālu daudzsignālu instrumentēšanu, ko jums trūkst kapacitātes uzturēt.

**Liels uzņēmums.** Šeit komandas līmeņa, daudzsignālu mērīšanas disciplīna atpelna savu ieguldījumu, jo spiediens samazināt sniegumu līdz vienam salīdzināmam skaitlim desmitiem komandu ir vislielākais tieši šeit, un viltus precizitātes kaitējums saasinās pa visu organizācijas resursu piešķiršanas lēmumiem. Pretojieties šim spiedienam skaidri un izveidojiet daudzsignālu pamatojumu, kāpēc tas ir svarīgi.

**Valsts sektors.** Parādīt, ka inženierijas ieguldījums radīja reālus rezultātus, ne tikai piegādātus artefaktus, bieži ir centrālais jautājums, ko uzdod uzraudzības struktūra. Daudzsignālu snieguma mērīšana, skaidri saistīta ar rezultātu metrikām (tēma 5.3), nevis tikai piegādes aizstājējiem, dod daudz spēcīgāku, aizstāvamāku atbildi nekā aktivitātes vai piegādes skaits vien.

## Piemēri

**Uzņēmums.** Mazumtirdzniecības tehnoloģiju uzņēmuma vadība neformāli bija klasificējusi inženierijas komandas pēc sprintā pabeigtajiem stāsta punktiem, uztverot to kā snieguma aizstājēju. Pēc daudzsignālu pieejas pieņemšanas, apvienojot piegādes datus, izmaiņu kļūmju īpatsvaru un pēc laidiena funkciju pieņemšanu, vadība atklāja, ka komandai ar augstāko stāsta punktu pabeigšanas līmeni bija zemākais funkciju pieņemšanas līmenis uzņēmumā: tās piegādāja ātri, bet būvēja lietas, ko klienti neizmantoja. Šīs komandas ceļveža prioritāšu pārdale, balstoties uz pilnāku snieguma ainu, nevis maldinošu viena skaitļa reitingu, vienā ceturksnī novirzīja ievērojamu inženierijas kapacitāti uz augstākas ietekmes darbu.

**Valsts sektors.** Valsts nodokļu aģentūras inženierijas programmai vajadzēja parādīt uzraudzības komitejai, ka liels sistēmu ieguldījums bija uzlabojis sniegumu, ne tikai piegādājis līgumisko tvērumu. Nevis ziņojot tikai par stāsta punktu vai atskaites punktu pabeigšanu, programma prezentēja saplūstošu signālu kopumu: samazinātu apstrādes kļūdu līmeni, samazinātu mediāno apstrādes laiku un palielinātu veiksmīgas pašapkalpošanās pabeigšanas līmeni, visu saistītu ar konkrētajām piegādātajām sistēmas sastāvdaļām. Daudzsignālu, ar rezultātiem saistītā prezentācija apmierināja komitejas pārbaudi tā, kā vienkāršs ziņojums „piegādāts pēc grafika“ no iepriekšējas programmas iepriekšējā gadā nebija spējis.

## Biznesa pamatojums: motivācija, ROI un TCO

Snieguma mērīšanas, izmantojot saplūstošus, ar rezultātiem saistītus signālus, nevis viltus precizitātes vienu skaitli, atdeve ir labāki resursu piešķiršanas lēmumi: organizācija, kas var redzēt, kuru komandu darbs patiesi virza rezultātus, var ieguldīt tālāk tur, kur tas ir svarīgi, un izmeklēt tur, kur nav, nevis atalgot jebkuru komandu, kas nejauši izskatās aizņemtākā. Mazumtirdzniecības piemērs iepriekš ir tipisks: maldinošs viena skaitļa reitings bija novirzījis ieguldījumu uzmanību prom no vietas, kur tā faktiski būtu palīdzējusi.

Kopējās īpašumtiesību izmaksas ir augstākas nekā viena metrikas pieejai, jo tā prasa apvienot datus no vairākiem avotiem (piegāde, kvalitāte, rezultāts) un pretoties organizācijas spiedienam sabrukt ainu atpakaļ vienā salīdzināmā skaitlī. Šīs izmaksas ir vērts maksāt, jo alternatīva, nepatiesi precīzs viens vērtējums, aktīvi maldina resursu piešķiršanas lēmumus, ko snieguma datiem ir paredzēts informēt.

## Antimodeļi un lamatas

- **Aktivitātes sajaukšana ar sniegumu:** visbiežākā kļūda, ko šī dimensija ir konkrēti paredzēta novērst.
- **Individuāla snieguma attiecināšana sadarbības, starpkomandu rezultātiem:** parasti viltus precizitāte, kas attur no sadarbības.
- **Kvalitātes izslēgšana no snieguma definīcijas:** atalgo darbu, kas tiek piegādāts, bet sabojā kaut ko citu.
- **Tiešās rezultātu metrikas uzspiešana platformas vai iespēju komandām:** mēra nepareizo lietu darbam, kas pēc būtības ir netiešs.
- **Vairāku saplūstošu signālu sabrukšana atpakaļ vienā nepatiesi precīzā skaitlī organizācijas spiediena ietekmē:** zaudē godīgumu, ko daudzsignālu pieeja bija veidota nodrošināt.
- **Snieguma datu izmantošana indivīdu konkurējošai klasificēšanai:** bojā gan datu godīgumu, gan komandas sadarbību.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Sniegums tiek sajaukts ar aktivitāti vai izvades apjomu, mērīts ar vienu, nepārbaudītu skaitli.
- **2. līmenis, Attīstība:** Daži kvalitātes signāli tiek ņemti vērā līdzās izvadei, bet nav konsekventas daudzsignālu pieejas un individuāla attiecināšana joprojām notiek neformāli.
- **3. līmenis, Standartizācija:** Sniegums tiek mērīts komandas līmenī, izmantojot vairākus saplūstošus signālus, ieskaitot kvalitāti, konsekventi visā organizācijā.
- **4. līmenis, Pārvaldība:** Nesaskaņa starp saplūstošiem signāliem tiek aktīvi izmeklēta; platformas un iespēju komandām ir atbilstoši netiešas snieguma mēraunas, kas piemērotas to faktiskajam darbam.
- **5. līmenis, Orķestrēšana:** Snieguma dati tieši informē resursu piešķiršanas un ieguldījumu lēmumus, un organizācija var norādīt uz konkrētiem pārdales lēmumiem, ko daudzsignālu skats iespējoja un viena skaitļa skats būtu palaidis garām.

## Idejas diskusijai

1. Kuru vienu skaitli mēs pašlaik izmantojam kā snieguma aizstājēju un kuru vajadzētu atcelt par labu saplūstošam kopumam?
2. Vai esam kādreiz atzinuši rezultātu nepareizai komandai vai personai, jo attiecināšana bija neskaidra?
3. Kā mēs pašlaik mērām platformas vai iespēju komandas sniegumu?
4. Kā izskatītos, ja mūsu saplūstošie signāli nākamajā ceturksnī nesaskanētu viens ar otru?
5. Kur stāsta punktu vai piegādes skaita reitings ir novirzījis mūsu ieguldījumu uzmanību?

## Galvenie secinājumi

- Sniegums mēra, vai darbs radīja **labu rezultātu**, nevis cik daudz kustības notika; nesajauciet to ar aktivitāti (tēma 3.4).
- Izmantojiet **vairākus saplūstošus signālus**, nekad vienu snieguma skaitli, un esiet aizdomīgi pret viltus precizitāti.
- Mēriet **komandas vai sistēmas līmenī**; individuāla rezultāta attiecināšana parasti ir neuzticama un bojā sadarbību.
- **Kvalitāte ir snieguma daļa**, nevis atsevišķs, atvienots jautājums.
- Dodiet platformas un iespēju komandām **atbilstoši netiešas** snieguma mēraunas, nevis uzspiediet nepiemērotu tiešo rezultātu metriku to darbam.

## Avoti un papildu literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck un Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (uz rezultātiem balstīta snieguma mērīšana).
- *Team Topologies*, Matthew Skelton un Manuel Pais (platformas un iespēju komandu struktūras un to ieguldījuma mērīšana).
- *Measuring and Managing Performance in Organizations*, Robert D. Austin (viltus precizitātes snieguma metriku riski).
