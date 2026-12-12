# 7.4 Rezultātu telemetrija kā jaunā ziemeļzvaigzne

## Pārskats un motivācija

Šī tēma noslēdz 7. daļu un, reālā nozīmē, noslēdz argumentu, ko šī grāmata ir veidojusi kopš tēmas 1.3, ar vienu, tiešu apgalvojumu: ģeneratīvajam MI padarot neapstrādātu izvadi lētu, **rezultātu [telemetrija](https://en.wikipedia.org/wiki/Telemetry)**, nepārtraukta, instrumentēta reālu rezultātu, nevis aktivitātes vai izvades mērīšana, pārstāj būt viena laba prakse starp vairākām un kļūst par organizējošo principu, ap kuru jābūvē metriku programma. Šī nav jauna ideja, kas šeit ieviesta pirmoreiz. Tā ir ideja, ko tēma 1.3 ieviesa šīs grāmatas sākuma daļā, tagad pasniegta kā nepieciešama, nevis tikai vēlama atbilde uz tehnoloģijas nobīdi, kas ir padarījusi katru alternatīvu bīstamāku, nekā tā bija.

Loģika ir tieša. Pirms ģeneratīvā MI izvades apjoms bija nepilnīgs, bet ne bezvērtīgs piepūles un, brīvi, vērtības aizstājējs; komanda, kas piegādāja vairāk funkciju, bija vismaz paveikusi vairāk darba, pat ja šis darbs ne vienmēr bija pareizais darbs. Ģeneratīvais MI pārtrauc pat šo brīvo savienojumu: izvades apjoms vairs uzticami nenorāda uz piepūli, jo rīks to var ģenerēt sekundēs, un tas noteikti nenorāda uz vērtību, jo tēma 7.3 parādīja, ka uzpūsta izvade var līdzāspastāvēt ar pasliktinošos kvalitāti. Metrikas, kas šo nobīdi pārdzīvo neskartas, ir tieši tās, uz ko šī grāmata ir uzsvērusi būvēt no savām sākuma tēmām: izlaisto defektu līmenis (tēma 5.1), funkciju pieņemšana (tēma 5.2), klientu un biznesa rezultāti (tēma 5.3), uzticamība (6. daļa) un izstrādātāju labsajūta (3. daļa). Neviena no tām nav atkarīga no tā, kā pamatā esošais kods tika radīts; tās visas mēra to, kas faktiski notika kā rezultāts.

Lielām komandām šīs tēmas arguments ir tiešas, praktiskas sekas tam, kā metriku programma būtu jābūvē un jāpārbūvē turpmāk. Uzņēmumu organizācijām, kas pārveido savus inženierijas informācijas paneļus MI pieņemšanas gaismā, būtu jāsver ieguldījums konkrēti uz rezultātu telemetrijas infrastruktūru, ko šī tēma apraksta; valsts organizācijām, kas novērtē gan MI rīkus, gan plašākas tehnoloģiju programmas, kurās tie ir iestrādāti, būtu jāpakļauj abi tam pašam rezultātu telemetrijas standartam, ko šī tēma iesaka kā bāzes līniju jebkuram ticamam, nākotnei drošam novērtējumam.

## Galvenie principi

- **Rezultātu telemetrija kļūst par nepieciešamu, nevis tikai vēlamu, kad izvade ir lēta.** Tas ir tēmas 1.3 dibinātājprincips, tagad steidzams, nevis centienu pilns.
- **Metrikas, kas šo nobīdi pārdzīvo, ir tās, uz ko šī grāmata ir būvējusi visā tekstā**: izlaistie defekti, pieņemšana, biznesa rezultāti, uzticamība un labsajūta.
- **Metriku programma, kas galvenokārt būvēta ap izvades metrikām, tagad ir saistība, ne tikai suboptimāla izvēle.** Izvades metrikas var uzpūst lēti un ātri mērogā.
- **Rezultātu telemetrija prasa reālu ieguldījumu**, instrumentēšanu, pacietību lēnākam signālam un organizatorisku disciplīnu, lai pretotos pievilkšanās spēkam uz ātrākām, lētākām, bet tagad neuzticamām izvades metrikām.
- **Šis princips pārdzīvo jebkuru konkrētu MI rīku vai pārdevēju.** Tā ir ilgtspējīga atbilde uz ilgtspējīgu nobīdi tajā, ko izvade nozīmē, nevis pagaidu korekcija pārejošai tendencei.

## Ieteikumi

### Auditējiet savu metriku ieguldījuma attiecību: rezultātu telemetrija pret izvades izsekošanu

Aptuveni aprēķiniet, kāda daļa no jūsu pašreizējās metriku infrastruktūras, instrumentēšanas piepūles, informācijas paneļa vietas, pārskatīšanas sanāksmju laika iet uz rezultātu metrikām (5. daļa, 6. daļa, izstrādātāju labsajūta no 3. daļas) pret izvades un aktivitātes metrikām (izvietošanas skaits, iesūtījumu apjoms, izmaiņu pieprasījumu caurlaidība). Ja izvades izsekošana dominē, pati šī attiecība tagad ir saistība, ņemot vērā šīs tēmas argumentu, un tās līdzsvarošana ir vienīgā augstākās sviras izmaiņa, ko šī tēma iesaka.

### Ieguldiet rezultātu telemetrijas infrastruktūrā apzināti, kā pirmās šķiras inženierijas ieguldījumā

Rezultātu mērīšana, funkciju pieņemšanas izsekošana, biznesa rezultātu korelācija (tēma 5.3), uzticamības instrumentēšana (6. daļa), prasa reālu, pastāvīgu inženierijas ieguldījumu, kuram daudzas organizācijas vēsturiski ir piešķīrušas pārāk maz resursu attiecībā pret salīdzinoši lētajām un vieglajām izvades metrikām, kas šodien dominē daudzos informācijas panelos. Uztveriet šo infrastruktūras ieguldījumu ar tādu pašu nopietnību, ko šī grāmata piemēro jebkurai citai nozīmīgai inženierijas spējai, nevis kā sekundāru bažu aiz pašas MI rīku investīcijas.

### Pieņemiet un paziņojiet, ka rezultātu telemetrija ir lēnāka, un iebūvējiet pacietību tam savas organizācijas gaidās

Rezultātu metrikas ir, gandrīz pēc savas dabas, kavējošākas un trokšņainākas nekā izvades metrikas (tēmas 1.3 vadošā pret kavējošā atšķirība, tēmas 1.6 statistiskā piesardzība). Organizācijai, kas pieradusi pie ātrās, apmierinošās atgriezeniskās saites, vērojot izvades skaitli augam, jāveido patiesa pacietība lēnākam, godīgākam signālam, ko rezultātu telemetrija sniedz, un vadībai aktīvi jāpaziņo un jāmodelē šī pacietība, nevis refleksīvi jāsniedzas pēc ātrākās, tagad neuzticamās alternatīvas zem spiediena parādīt ātrus rezultātus.

### Izmantojiet šo nobīdi kā iespēju atcelt patiesi novecojušas izvades metrikas, ne tikai pievienot rezultātu metrikas līdzās

Sekojot tēmas 1.1 disciplīnai atcelt metrikas, kas vairs neattaisno savu vietu, izmantojiet šo brīdi kā apzinātu iespēju izņemt izvades un aktivitātes metrikas, ko šī nobīde ir konkrēti devalvējusi, nevis vienkārši pievienot rezultātu metrikas virs nemainīta esošā informācijas paneļa. Informācijas panelis, kas saglabā katru veco izvades metriku, vienlaikus pieskrūvējot jaunas rezultātu metrikas, uzpūšas, nevis patiesi uzlabojas.

### Uztveriet rezultātu telemetrijas ieguldījumu kā ilgtspējīgu, neatkarīgu no jebkura konkrēta MI rīka vai pārdevēja attiecībām

Veidojiet rezultātu telemetrijas infrastruktūru kā pastāvīgu organizatorisku spēju, nevis kā reakciju, kas specifiska jebkuram MI rīkam, ko jūsu organizācija šogad nejauši izmanto. Šis princips un infrastruktūra, ko tas prasa, pārdzīvos jebkuru konkrētu pārdevēja attiecību vai rīku paaudzi, un tās veidošana kā ilgtspējīgas spējas aizsargā jūsu metriku programmu pret nākamo tehnoloģijas nobīdi tikpat, cik pret pašreizējo.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Uz izvades metrikām balstīts informācijas panelis | Ātra, lēta atgriezeniskā saite; pazīstams lielākajai daļai organizāciju | Tagad aktīvi neuzticams, ņemot vērā ģeneratīvā MI ietekmi uz izvades izmaksām |
| Uz rezultātu telemetriju balstīts informācijas panelis | Izturīgs pret šo nobīdi; mēra to, kas patiesi ir svarīgs | Lēnāks, trokšņaināks signāls; prasa reālu instrumentēšanas ieguldījumu |
| Rezultātu metriku pievienošana līdzās nemainītām izvades metrikām | Pakāpeniski, mazāk traucējoši | Rada informācijas paneļa uzpūšanos, nevis patiesu uzlabojumu |
| Pilna, apzināta līdzsvarošana uz rezultātu telemetriju | Risina nobīdi tieši un pilnībā | Prasa visnozīmīgāko organizatorisko un ieguldījumu izmaiņu |

Galvenā spriedze ir, reālā nozīmē, tā pati, ar ko šī grāmata sākās tēmā 1.3, tagad asināta līdz tās steidzamākajai formai: **ātra, pazīstama atgriezeniskā saite pret lēnāku, godīgu signālu**. Izvades metrikas vienmēr ir bijušas vieglāk un ātrāk radāmas; šīs tēmas arguments ir tāds, ka ģeneratīvais MI ir pārvietojis šo kompromisu no vienkārši suboptimāla uz aktīvi bīstamu. Atrisiniet spriedzi tā, kā šī grāmata ir ieteikusi kopš savas sākuma tēmas: svērt izšķirīgi uz rezultātiem, pieņemt lēnāko atgriezenisko saiti, kas nāk ar patiesas vērtības mērīšanu, un uztvert šīs lēnākās atgriezeniskās saites diskomfortu kā godīgās izmaksas par kaut kā reāla, nevis tikai ērta mērīšanu.

## Jautājumi apspriešanai ar komandu

1. **Kāda daļa no mūsu pašreizējās metriku infrastruktūras un informācijas paneļa uzmanības iet uz rezultātu metrikām pret izvades un aktivitātes metrikām?** Aprēķiniet šo attiecību godīgi; lielākā daļa organizāciju, novērtētas pirmo reizi, atrod to vairāk uz izvadi vērstu, nekā tās būtu minējušas.

2. **Kuru konkrēto rezultātu telemetrijas infrastruktūras ieguldījumu esam atlikuši par labu ātrākai, lētākai izvades izsekošanai?** Nosauciet konkrētu piemēru, funkciju pieņemšanas instrumentēšanu, biznesa rezultātu korelācijas rīkus, un apspriediet, kas būtu vajadzīgs, lai to faktiski izveidotu.

3. **Vai mūsu organizācija ir izveidojusi patiesu pacietību rezultātu telemetrijas lēnākai atgriezeniskajai saitei vai spiediens uz ātriem rezultātiem turpina vilkt mūs atpakaļ uz ātrākām, bet tagad neuzticamām izvades metrikām?** Esiet godīgi par šo modeli savā nesenajā ziņošanā un pārskatīšanas sanāksmēs.

4. **Kura izvades vai aktivitātes metrika mūsu pašreizējā informācijas panelī ir patiess kandidāts izņemšanai, tagad, kad šīs tēmas arguments uz to attiecas konkrēti?** Identificējiet vismaz vienu un apspriediet, kas būtu jāliek tās vietā, nevis vienkārši jāatstāj plaisa.

5. **Ja mūsu MI rīku pārdevējs vai pašreizējā MI kodēšanas asistentu paaudze nākamgad dramatiski mainītos, vai mūsu metriku programma joprojām izturētu?** Tas pārbauda, vai jūsu rezultātu telemetrijas ieguldījums ir patiesi ilgtspējīgs, veidots kā pastāvīga spēja, vai tikai reakcija, kas specifiska jūsu pašreizējai rīku situācijai.

6. **Kā izskatītos, ja mūsu organizācija pilnībā apņemtos šīs tēmas argumentam, izšķirīgi pārorientējot savu metriku ieguldījumu uz rezultātiem, nevis pakāpeniski?** Uzskicējiet to konkrēti, nevis atstājiet abstraktu; plaisa starp pašreizējo stāvokli un šo redzējumu ir jūsu organizācijas faktiskā ceļa karte atbildei uz šo nobīdi.

## Nozaru skatījums

**Jaunuzņēmums.** Rezultātu telemetrijas veidošana agri, pirms izvades metrikām bijusi iespēja kļūt par dziļi iesakņotu organizatorisku ieradumu, patiesi ir vieglāka nekā tās pārveidošana vēlāk. Jauns uzņēmums, kas pieņem MI kodēšanas palīdzību no paša sākuma, ir reāla iespēja veidot savu metriku programmu ar rezultātiem pirmajā vietā, nevis jāatceļ esoša uz izvades metrikām dominēta kultūra.

**Mazs uzņēmums.** Koncentrējiet rezultātu telemetrijas ieguldījumu uz vienu rezultātu metriku, kas visvairāk tieši atspoguļo izdzīvošanu un izaugsmi (tēma 5.3), nevis mēģinot visaptverošu instrumentēšanu pār katru rezultātu kategoriju, ko šī grāmata aptver. Pieticīgs, fokusēts rezultātu telemetrijas ieguldījums pārspēj visaptverošu izvades metriku informācijas paneli, ko šīs tēmas arguments tagad ir konkrēti devalvējis.

**Liels uzņēmums.** Līdzsvarošana, ko šī tēma iesaka, ir patiesas, nozīmīgas organizatoriskas pārmaiņas šajā mērogā, visticamāk, prasot vadības atbalstu un daudzceturkšņu ieguldījumu plānu. Uztveriet to ar tādu pašu nopietnību kā jebkuru citu lielu infrastruktūras ieguldījumu, ko šī grāmata aptver, un izmantojiet konkrētos piemērus no tēmas 7.1 un tēmas 7.3, metriku uzpūšanos un kvalitātes atšķaidīšanu, ko pārlīdzsvarots informācijas panelis būtu pieķēris agrāk, lai veidotu iekšējo pamatojumu ieguldījumam.

**Valsts sektors.** Valsts tehnoloģiju programmas, kas novērtētas galvenokārt pēc piegādes un izvades metrikām (piegādātās funkcijas, grafikā), ir arvien ievainojamākas pret tieši to skepsi, ko aprakstīja tēma 5.3, un šīs tēmas arguments vēl vairāk asina šo ievainojamību, MI rīku pieņemšanai izplatoties plašākā nozarē, no kuras valsts aģentūras pieņem darbā un ar kuru tās tiek salīdzinātas. Veidojiet rezultātu telemetriju kā primāro pamatu publiskai ziņošanai un budžeta pamatošanai, novietojot savu organizāciju priekšā, nevis aiz šīs nobīdes.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmuma inženierijas vadība, tieši izraisīta no metriku uzpūšanās gandrīz-incidenta, kas aprakstīts tēmas 7.1 finanšu tehnoloģiju piemērā, veica pilnu savas metriku ieguldījuma attiecības auditu un atrada, ka gandrīz 70% no tās informācijas paneļa vietas un instrumentēšanas piepūles bija veltīti izvades un aktivitātes metrikām, ar tikai pieticīgu, nekonsekventu ieguldījumu rezultātu telemetrijā. Nākamā gada laikā uzņēmums apzināti pārlīdzsvaroja šo attiecību, atceļot vairākas izvades metrikas, ko tēmas 7.1 audits bija atzīmējis kā visvairāk pakļautas, un ieguldot atbrīvoto kapacitāti funkciju pieņemšanas un biznesa rezultātu instrumentēšanā (tēmas 5.2, 5.3). Iegūtais informācijas panelis, prezentēts nākamā gada valdes sanāksmē, tika skaidri atzīts tā paša iepriekš skeptiskā valdes locekļa kā nozīmīgi uzticamāks pamats inženierijas ieguldījuma novērtēšanai nekā uz izvadi vērstā versija, ko tas aizstāja.

**Valsts sektors.** Nacionālā digitālo pakalpojumu aģentūra, veidojot jaunu inženierijas metriku programmu no nulles konkrēti tāpēc, ka tās iepriekšējais, uz izvades metrikām dominētais informācijas panelis bija izraisījis ilgstošu likumdošanas skepsi, pieņēma šīs tēmas principu skaidri kā savu dibinātāja dizaina lēmumu: rezultātu telemetrija, pilsoņa gaidīšanas laiks, pakalpojuma pabeigšanas līmenis, izlaisto defektu līmenis, būtu primārais pamats visai publiskajai ziņošanai, ar izvades un piegādes metrikām saglabātām tikai kā iekšējiem diagnostikas rīkiem, nekad kā virsraksta pierādījumiem, kas tiek uzrādīti ārēji. Šis rezultātiem pirmajā vietā dizains, apzināti veidots šīs daļas aprakstītās ģeneratīvā MI nobīdes gaismā, deva aģentūras ziņošanai ilgtspējību un ticamību pie savas uzraudzības komitejas, ko tās priekšteces programma, veidota ap agrākas paaudzes izvades metriku pieņēmumiem, nekad nebija sasniegusi.

## Biznesa pamatojums: motivācija, ROI un TCO

Izšķirīgas apņemšanās rezultātu telemetrijai atdeve ir metriku programma, kas paliek uzticama un ticama cauri pašreizējai tehnoloģijas nobīdei un visam, kas nāk pēc tās, nevis tāda, kas prasa vēl vienu nozīmīgu pārveidi nākamajā reizē, kad izvade kļūst lēta caur kādu nākotnes tehnoloģijas izmaiņu. Programmatūras uzņēmuma piemērs iepriekš to parāda konkrēti: pārlīdzsvarotais informācijas panelis tieši atjaunoja ticamību, ko agrākā, uz izvadi vērstā versija bija pakļāvusi patiesam riskam.

Kopējās īpašumtiesību izmaksas ir rezultātu telemetrijas infrastruktūras ieguldījums, ko šī tēma iesaka, patiesi nozīmīgs, daudzceturkšņu darbs lielai organizācijai, salīdzinājumā ar ilgtspējīgu, ilgtermiņa risku, ka metriku programma kļūst arvien mazāk uzticama, izvadei turpinot kļūt lētākai. Šīs nav izmaksas, ko šī grāmata lūdz jūs pieņemt vieglprātīgi; tā ir tiešā, nepieciešamā sekas tam, ka tēmas 1.3 dibinātāja arguments tiek uztverts tik nopietni, kā šī grāmatas pēdējā daļa jūs lūdz to darīt.

## Antimodeļi un lamatas

- **Šīs nobīdes uztvere kā prasošas tikai pakāpenisku korekciju, nevis patiesu līdzsvarošanu:** nenovērtē izmaiņu mērogu, ko ģeneratīvais MI ir ieviesis tajā, ko izvades metrikas nozīmē.
- **Rezultātu metriku pievienošana līdzās nemainītam, joprojām dominējošam izvades metriku kopumam:** rada informācijas paneļa uzpūšanos, nevis patieso līdzsvarošanu, par ko šī tēma iestājas.
- **Rezultātu telemetrijas ieguldījuma veidošana kā reakcija uz konkrētu pašreizējo MI rīku, nevis kā ilgtspējīga spēja:** atstāj organizāciju pakļautu nākamajai tehnoloģijas nobīdei tādā pašā veidā.
- **Neizdošanās veidot organizatorisku pacietību rezultātu telemetrijas lēnākai atgriezeniskajai saitei:** riskē ar atgriešanos pie ātrākām, bet tagad neuzticamām izvades metrikām zem spiediena pēc ātriem rezultātiem.
- **Izvades metriku atcelšana bez patiesa rezultātu telemetrijas aizstājēja:** atstāj mērīšanas plaisu, nevis patiesu uzlabojumu.
- **Šīs nobīdes pasniegšana ieinteresētajām pusēm tikai kā atbildes uz MI rīkiem, nevis kā šīs grāmatas dibinātāja principa piepildījuma:** nenovērtē argumenta ilgtspējību un vispārīgumu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Informācijas panelis paliek izvades metrikās dominēts, bez apzinātas atbildes uz šīs daļas aprakstīto nobīdi.
- **2. līmenis, Attīstība:** Ir pievienotas dažas rezultātu metrikas, bet kopējā ieguldījuma attiecība paliek izvadei smaga un neviena metrika nav apzināti atcelta.
- **3. līmenis, Standartizācija:** Apzināts audits un līdzsvarošana uz rezultātu telemetriju ir veikta, ar patiesi novecojušām izvades metrikām atceltām, visā organizācijā.
- **4. līmenis, Pārvaldība:** Rezultātu telemetrijas infrastruktūra tiek uztverta kā pirmās šķiras, pastāvīgs inženierijas ieguldījums, un organizatoriskā pacietība tās lēnākajai atgriezeniskajai saitei tiek aktīvi kopta un aizsargāta.
- **5. līmenis, Orķestrēšana:** Organizācijas metriku programma ir rezultātu telemetrijas vadīta kā ilgtspējīgs, pastāvīgs dizaina princips, pierādīti izturīga cauri pašreizējai tehnoloģijas nobīdei un skaidri veidota, lai paliktu izturīga cauri visam, kas nāk nākamais.

## Idejas diskusijai

1. Kāda ir mūsu faktiskā pašreizējā rezultātu metriku pret izvades metriku ieguldījuma attiecība?
2. Kura vienīgā izvades metrika mums būtu jāatceļ šajā ceturksnī un kura rezultātu metrika to aizstātu?
3. Kur organizatoriskā nepacietība nesen ir vilkusi mūs atpakaļ uz ātrākām, bet mazāk uzticamām izvades metrikām?
4. Vai mūsu rezultātu telemetrijas ieguldījums ir ilgtspējīgs vai piesaistīts konkrēti mūsu pašreizējai MI rīku situācijai?
5. Kas būtu vajadzīgs, lai pilnībā apņemtos šīs tēmas argumentam, nevis pielāgotos pakāpeniski?

## Galvenie secinājumi

- Rezultātu telemetrija kļūst **nepieciešama, nevis tikai vēlama**, kad ģeneratīvais MI padara izvadi lētu; tas ir tēmas 1.3 dibinātājprincips, tagad steidzams.
- Metrikas, kas **šo nobīdi pārdzīvo**, ir tās, uz ko šī grāmata būvē visā tekstā: izlaistie defekti, pieņemšana, biznesa rezultāti, uzticamība un labsajūta.
- **Auditējiet un līdzsvarojiet savu metriku ieguldījuma attiecību** apzināti, atceļot patiesi novecojušas izvades metrikas, nevis tikai pievienojot rezultātu metrikas līdzās.
- Veidojiet organizatorisku **pacietību rezultātu telemetrijas lēnākajai atgriezeniskajai saitei** un pretojieties pievilkšanai atpakaļ uz ātrākām, bet tagad neuzticamām izvades metrikām zem spiediena.
- Veidojiet šo ieguldījumu kā **ilgtspējīgu spēju**, neatkarīgu no jebkura konkrēta MI rīka vai pārdevēja, aizsargājot savu metriku programmu pret nākotnes tehnoloģijas nobīdēm tikpat, cik pret pašreizējo.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (uz rezultātiem balstītās mērīšanas pamats, uz ko balstās visa šī grāmata un šī 7. daļas noslēdzošā tēma).
- *Lean Analytics*, Alistair Croll un Benjamin Yoskovitz (rīcībspējīgas pret iedomības metrikām atšķirība, ko šīs tēmas arguments paplašina uz MI laikmetu).
- *The Innovator's Dilemma*, Clayton M. Christensen (vispārīgais modelis, kā iedibinātas metrikas un prakses kļūst par saistību zem graujošas tehnoloģijas nobīdes).
- *Measure What Matters*, John Doerr (uz rezultātiem orientēta mērķu noteikšana kā metriku programmas organizējošais princips, modelis, ko šīs tēmas arguments saka tagad būtu jābūt noklusējumam, nevis izņēmumam).
