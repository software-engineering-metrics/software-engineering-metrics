# 4.3 Koda izmaiņu apjoms un karstpunktu analīze

## Pārskats un motivācija

**Koda izmaiņu apjoms** (code churn) mēra, cik bieži fails vai modulis mainās laika gaitā: pievienotās, mainītās un dzēstās rindas pa secīgām apņemšanām. Pats par sevi izmaiņu apjoms ir diezgan vājš signāls: daži faili mainās bieži, jo atrodas aktīvā, veselīgā izstrādē, un daži mainās reti, jo ir stabili un pareizi, nevis tāpēc, ka tie ir atstāti novārtā. Šīs tēmas pieejas patiesā diagnostikas jauda nāk no izmaiņu apjoma apvienošanas ar sarežģītību (tēma 4.1): fails, kas ir gan bieži mainīts, gan ļoti sarežģīts, **karstpunkts** (hotspot), nesamērīgi iespējams ir defektu avots un komandas ātruma bremze, un empīriskie pētījumi to konsekventi apstiprina daudzās koda bāzēs un organizācijās.

**Karstpunktu analīze**, ko popularizējis Adam Tornhill darbs par programmatūras analītiku, ir īpaši vērtīga, jo tai nav vajadzīga manuāla apsekošana vai subjektīvs spriedums, lai atrastu savus mērķus. [Versiju kontroles](https://en.wikipedia.org/wiki/Version_control) vēsture jau satur visu, kas vajadzīgs, lai aprēķinātu gan izmaiņu apjomu, gan, kopā ar statiskās analīzes rīkiem, sarežģītību katram failam koda bāzē automātiski. Tas ļauj komandai vai organizācijai identificēt ar reāliem pierādījumiem, nevis anekdoti vai skaļāko sūdzību retrospektīvā, tieši to nelielo koda bāzes daļu, kas ir pelnījusi refaktorēšanas uzmanību vispirms.

Lielām komandām karstpunktu analīze atrisina patiesu piešķiršanas problēmu: koda bāzē ar simtiem tūkstošu rindu ir daudz vairāk koda, nekā jebkura komanda var atļauties visaptveroši refaktorēt, un intuīcija par to, kur dzīvo sliktākās problēmas, bieži ir nepareiza, novirzīta no tā, kurš sūdzējās nesen vai kuru failu kāds vecākais inženieris nejauši nemīl. Uzņēmumu un valsts organizācijas, kas pārvalda lielas, ilgdzīvojošas koda bāzes, ir atkarīgas no šīs uz datiem balstītās prioritizēšanas, lai virzītu patiesi deficītu refaktorēšanas budžetu uz kodu, kas dos lielāko atdevi.

## Galvenie principi

- **Izmaiņu apjoms viens pats ir vājš signāls; izmaiņu apjoms kopā ar sarežģītību ir spēcīgs.** Kombinācija, nevis kāda metrika atsevišķi, identificē patiesu karstpunktu.
- **Karstpunktu analīzei nav vajadzīga manuāla apsekošana.** Versiju kontroles vēsture jau satur visu, kas vajadzīgs, lai to aprēķinātu automātiski.
- **Karstpunkts ir prioritizācijas signāls, nevis automātisks spriedums.** Joprojām vajag cilvēka spriedumu, lai izlemtu, kādu darbību konkrēts karstpunkts prasa.
- **Biežas izmaiņas pašas par sevi nav sliktas.** Daļa izmaiņu apjoma atspoguļo veselīgu, aktīvu izstrādi, nevis kvalitātes problēmu.
- **Šī analīze mērogojas tieši tur, kur intuīcija neizdodas**: lielās koda bāzēs, kas ir pārāk lielas, lai kāds indivīds tās apsekotu un prioritizētu tikai pēc sajūtas.

## Ieteikumi

### Aprēķiniet izmaiņu apjomu un sarežģītību kopā un klasificējiet pēc to kombinācijas

Izvelciet izmaiņu biežumu uz failu no versiju kontroles vēstures jēgpilnā logā, parasti seši mēneši līdz gads, un savienojiet to ar sarežģītības mēru (tēma 4.1) tiem pašiem failiem. Klasificējiet failus pēc kombinācijas, parasti izmaiņu apjoma un sarežģītības reizinājuma, nevis pēc kādas metrikas atsevišķi, jo šo kombināciju pamatā esošie pētījumi konsekventi saista ar paaugstinātu defektu līmeni un uzturēšanas izmaksām.

### Izmeklējiet augstākos karstpunktus ar cilvēka spriedumu, pirms rīkojaties

Klasificēts karstpunktu saraksts identificē kandidātus uzmanībai, nevis automātisku darbību sarakstu. Katram no jūsu augstākajiem karstpunktiem izmeklējiet ar cilvēka aci: vai tas ir patiesi slikti projektēts kods, kam vajag refaktorēšanu, vai fails, kam likumīgi vajag biežas izmaiņas, jo tas atrodas aktīvas, attīstošās biznesa loģikas centrā, kurā gadījumā prioritāte varētu būt labāki testi vai skaidrāka dokumentācija, nevis strukturāla pārrakstīšana. Tas atspoguļo tēmas 4.1 būtiskās pret nejaušās sarežģītības atšķirību, piemērotu šeit apvienotajam izmaiņu apjoma un sarežģītības signālam.

### Salīdziniet karstpunktus ar incidentu un defektu datiem

Kur pieejams, pārbaudiet, vai jūsu identificētie karstpunkti korelē ar faktiskiem produkcijas incidentiem (tēma 6.2) vai defektu izlaišanas datiem (tēma 5.1). Spēcīga korelācija apstiprina karstpunktu analīzi kā patiesi prognozējošu jūsu konkrētajai koda bāzei un stiprina biznesa pamatojumu rīcībai; vāja vai neesoša korelācija norāda vai nu uz datu kvalitātes problēmu, vai ka izmaiņu apjoms un sarežģītība jūsu konkrētajā kontekstā nav pareizā signālu kombinācija, pēc kuras prioritizēt.

### Izsekojiet karstpunktu tendenci pa secīgām analīzēm, ne tikai vienu momentuzņēmumu

Periodiski, ceturkšņa ritms ir izplatīts, atkārtoti palaidiet karstpunktu analīzi un izsekojiet, vai iepriekš identificētie karstpunkti uzlabojas, pasliktinās vai ir atrisināti un vai parādās jauni. Karstpunkts, kas saglabājas pa vairākiem analīzes cikliem, neraugoties uz atkārtotu atzīmēšanu, norāda vai nu uz to, ka novēršanas piepūle patiesībā nav pielietota, vai ka iepriekšējs novēršanas mēģinājums neatrisināja reālo pamatā esošo problēmu.

### Izmantojiet karstpunktu datus, lai informētu, nevis aizstātu komandas līmeņa prioritizācijas sarunas

Prezentējiet karstpunktu analīzi kā pierādījumu prioritizācijas diskusijā, nevis kā automātisku mandātu, kas pārspēj komandas pašas kontekstuālo spriedumu par to, kas ir vissvarīgākais tieši tagad. Komandai var būt labi, likumīgi iemesli īslaicīgi deprioritizēt zināmu karstpunktu, piemēram, gaidāma plānota pārrakstīšana padara pakāpenisku refaktorēšanu par izšķērdētu piepūli, un analīzei jāinformē šī saruna, nevis jāaizstāj tā.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Uz intuīciju balstīta prioritizēšana | Ātra, nav vajadzīgu rīku, izmanto komandas kontekstuālās zināšanas | Novirzīta no nesenības, personīgām vēlmēm un tā, kurš sūdzas skaļāk |
| Tikai izmaiņu apjoms | Vienkārši aprēķināt | Vājš signāls pats par sevi; biežas izmaiņas pašas par sevi nav sliktas |
| Izmaiņu apjoms kopā ar sarežģītību (karstpunktu analīze) | Spēcīga, uz pierādījumiem balstīta, automātiska no esošajiem datiem | Prasa apvienot divus datu avotus un interpretēt rezultātus ar spriedumu |
| Karstpunktu analīze, salīdzināta ar incidentu datiem | Apstiprināta, spēcīgākais pierādījums prioritizēšanai | Prasa uzticamu incidentu un koda saistību, kas nav katrai organizācijai |

Galvenā spriedze ir **pierādījumi pret kontekstu**. Karstpunktu analīze sniedz objektīvus, mērogojamus pierādījumus, ko uz intuīciju balstīta prioritizēšana nevar līdzināt lielas, nepazīstamas vai ilgdzīvojošas koda bāzes izmērā, bet tai trūkst kontekstuāla sprieduma, kas komandai ir par to, kāpēc konkrēts karstpunkts ir svarīgs vai nav svarīgs tieši tagad. Atrisiniet spriedzi, uztverot karstpunktu analīzi kā pierādījumu bāzi prioritizācijas sarunai, kas apvienota ar komandas pašas kontekstuālo spriedumu par laiku un kompromisiem, nekad to neaizstājot.

## Jautājumi apspriešanai ar komandu

1. **Kuri ir mūsu pieci augstākie karstpunkti, klasificēti pēc izmaiņu apjoma un sarežģītības kopā, un vai šī klasifikācija atbilstu mūsu komandas intuīcijai par to, kur dzīvo mūsu sliktākās problēmas?** Palaidiet analīzi un salīdziniet rezultātu ar to, ko jūsu komanda būtu minējusi pirms datu redzēšanas; neatbilstības bieži ir vērtīgākais atradums.

2. **Vai mūsu identificētie karstpunkti korelē ar faktiskiem produkcijas incidentiem vai defektu izlaišanas datiem?** Ja jums ir dati, lai to pārbaudītu, dariet to tieši; ja nav, šī plaisa pati par sevi ir vērts nosaukt kā kaut ko, uz ko virzīties.

3. **Mūsu pašreizējam augstākajam karstpunktam vai pamatā esošā problēma ir būtiska sarežģītība, kas likumīgi prasa biežas izmaiņas, vai nejauša sarežģītība, ko refaktors varētu patiesi labot?** Izejiet cauri failam kopā un pieņemiet šo spriedumu skaidri, nevis pieņemiet jebkuru atbildi.

4. **Vai iepriekš identificēts karstpunkts ir saglabājies pa vairākiem analīzes cikliem, neraugoties uz atzīmēšanu?** Ja tā, izmeklējiet godīgi, kāpēc: novēršana nekad netika patiesi mēģināta vai iepriekšējs mēģinājums neatrisināja reālo pamatcēloni.

5. **Vai mēs pašlaik prioritizējam refaktorēšanas darbu, balstoties uz pierādījumiem vai uz to, kurš sūdzējās nesen vai skaļāk?** Esiet godīgi par savu komandas faktisko pašreizējo prioritizēšanas procesu un to, kā tas salīdzinās ar to, ko ieteiktu uz pierādījumiem balstīta karstpunktu analīze.

6. **Cik mums maksātu defektu līmenī vai piegādes palēnināšanās, atstājot mūsu pašreizējo augstāko karstpunktu neatrisinātu vēl vienu gadu?** Šis jautājums piespiež konkrētu izmaksu aplēsi, kas var enkurot prioritizācijas lēmumu, nevis atstāt karstpunktu kā abstraktu, viegli deprioritizējamu satraukumu.

## Nozaru skatījums

**Jaunuzņēmums.** Formāla karstpunktu analīze parasti ir nevajadzīga ar nelielu, jaunu koda bāzi, ko visa komanda joprojām kolektīvi tur savās galvās. Paņēmiens kļūst vērtīgs konkrēti, kad koda bāze ir izaugusi pāri izmēram, kur jebkurš indivīds uzticami var identificēt sliktākās zonas tikai no atmiņas, bieži kaut kur pirmajā vai otrajā ilgstošas izaugsmes gadā.

**Mazs uzņēmums.** Bezmaksas vai lēti rīki var izvilkt izmaiņu apjoma datus tieši no jūsu esošās versiju kontroles vēstures ar minimālu iestatīšanu; apvienojiet to ar jebkādiem sarežģītības datiem, ko jūsu esošais linteris vai statiskās analīzes rīks jau ziņo, nevis ieguldiet speciālā komerciālā karstpunktu analīzes programmatūrā šajā mērogā.

**Liels uzņēmums.** Karstpunktu analīze ir tā vieta, kur uz pierādījumiem balstīta prioritizēšana nopelna visvairāk atdeves, jo intuīcija patiesi neizdodas koda bāzes mērogā, kas aptver simtiem pakalpojumu un tūkstošiem failu. Ieguldiet šīs analīzes regulārā veikšanā pa visu koda bāzi un salīdzināšanā ar incidentu datiem, lai izveidotu apstiprinātu, aizstāvamu pamatojumu refaktorēšanas ieguldījumam.

**Valsts sektors.** Ilgdzīvojošas sistēmas, dažkārt gadu desmitiem vecas, ir dabiski piemērotas karstpunktu analīzei, jo uzkrātā versiju kontroles vēsture sniedz bagātu, ilgtermiņa signālu par to, kuras sistēmas daļas laika gaitā ir patiesi izrādījušās problemātiskas. Šī uz pierādījumiem balstītā pieeja ir arī pārliecinošs, konkrēts rīks modernizācijas ieguldījuma pamatošanai ieinteresētajām pusēm, kurām vajag vairāk nekā inženiera neformālu viedokli, lai apstiprinātu finansējumu.

## Piemēri

**Uzņēmums.** Apdrošināšanas uzņēmuma prasību apstrādes platforma, kas aptver vairāk nekā divus miljonus koda rindu pa desmitiem pakalpojumu, bija uzkrājusi gadiem neformālu sūdzību par „prasību validācijas moduli“ kā problemātisku, bet nekāda formāla prioritizēšana nekad nebija sekojusi šīm sūdzībām. Karstpunktu analīze, apvienojot sešu mēnešu izmaiņu apjoma datus ar sarežģītības rādītājiem, identificēja pilnīgi citu failu, kopīgu valūtas konvertēšanas utilītu, ko dziļi apglabājusi reti apspriesta atkarība, kā faktisko augstāko karstpunktu, tādu, kas nekad nebija parādījies nevienā retrospektīvas sūdzībā. Salīdzinājums ar incidentu datiem apstiprināja, ka šī utilīta bija iesaistīta nesamērīgā finanšu aprēķinu defektu daļā iepriekšējā gadā, un mērķtiecīgs šīs konkrētās utilītas refaktors, nevis modulis, ko visi bija neformāli vainojuši, radīja izmērāmu saistīto incidentu samazinājumu nākamajā ceturksnī.

**Valsts sektors.** Štata transportlīdzekļu aģentūras gadu desmitiem vecā licencēšanas sistēma tika pakļauta karstpunktu analīzei kā daļa no modernizācijas biznesa pamatojuma. Analīze identificēja nelielu failu kopu, kas veidoja mazāk nekā 3% no kopējās koda bāzes, atbildīgu par nesamērīgu izmaiņu apjoma un sarežģītības daļu, un salīdzinājums ar aģentūras incidentu žurnālu parādīja, ka šī pati kopa veidoja gandrīz 40% no visiem ziņotajiem sistēmas defektiem iepriekšējos trīs gados. Šis konkrētais, uz pierādījumiem balstītais atradums, daudz pārliecinošāks nekā vispārīgs apgalvojums, ka „sistēma ir veca un tai vajag modernizāciju“, kļuva par veiksmīga budžeta pieprasījuma centrālo elementu mērķtiecīgai, pakāpeniskai modernizācijas piepūlei, kas koncentrējās tieši uz šo kopu, nevis daudz dārgāku pilnu sistēmas aizstāšanu.

## Biznesa pamatojums: motivācija, ROI un TCO

Karstpunktu analīzes atdeve ir mērķtiecīgs, uz pierādījumiem balstīts ieguldījums: abi piemēri iepriekš parāda gadījumu, kur formāla analīze novirzīja refaktorēšanas uzmanību prom no vietas, uz kuru neformāla sūdzība to bija fokusējusi, un uz vietu, kur dati faktiski parādīja, ka problēma dzīvo, radot izmērāmi labāku atdevi, nekā to būtu radījis nemērķēts vai uz intuīciju balstīts ieguldījums.

Kopējās īpašumtiesību izmaksas ir zemas, jo izmaiņu apjoma dati nāk tieši no esošās versiju kontroles vēstures un sarežģītības dati parasti jau ir pieejami no statiskās analīzes rīkiem (tēma 4.4); galvenais ieguldījums ir periodiskā analīzes piepūle un cilvēka sprieduma laiks, lai interpretētu rezultātus un izlemtu, kādu darbību katrs identificētais karstpunkts prasa.

## Antimodeļi un lamatas

- **Izmaiņu apjoma izmantošana bez sarežģītības:** vājš signāls pats par sevi, kas var atzīmēt veselīgu, aktīvi attīstītu kodu kā viltus pozitīvu.
- **Karstpunktu klasifikācijas uztveršana kā automātiska darbību saraksta bez cilvēka sprieduma:** palaiž garām būtiskās pret nejaušās atšķirību, kas nosaka pareizo atbildi.
- **Refaktorēšanas prioritizēšana pēc skaļākās sūdzības, nevis pierādījumiem:** bieži novirza piepūli prom no vietas, kur dati faktiski parāda, ka problēma dzīvo.
- **Karstpunktu nekad nesalīdzināšana ar incidentu vai defektu datiem:** palaiž garām apstiprināšanas soli, kas stiprina pamatojumu rīcībai pēc analīzes.
- **Analīzes veikšana vienreiz un nekad neatkārtošana:** palaiž garām, vai novēršanas piepūle laika gaitā patiesi darbojas.
- **Pastāvīgi atzīmēta karstpunkta ignorēšana, neizmeklējot, kāpēc novēršana nav nostiprinājusies:** izšķērdē atkārtotas analīzes diagnostikas vērtību.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Refaktorēšanas prioritātes tiek noteiktas pēc intuīcijas vai sūdzību apjoma, bez izmaiņu apjoma vai sarežģītības datiem, kas informē lēmumu.
- **2. līmenis, Attīstība:** Dažas komandas neformāli pārbauda izmaiņu apjoma vai sarežģītības datus, bet nav konsekventas, organizācijas mēroga karstpunktu analīzes prakses.
- **3. līmenis, Standartizācija:** Karstpunktu analīze, kas apvieno izmaiņu apjomu un sarežģītību, darbojas regulāri un konsekventi informē refaktorēšanas prioritizēšanu visā organizācijā.
- **4. līmenis, Pārvaldība:** Karstpunkti tiek salīdzināti ar incidentu un defektu datiem, lai apstiprinātu analīzi, un tendence pa secīgiem cikliem tiek aktīvi izsekota.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem, izmērāmiem defektu līmeņa vai piegādes uzlabojumiem no ar karstpunktiem informēta refaktorēšanas ieguldījuma, un analīze ir ikdienas, uzticama ievade inženierijas ieguldījumu lēmumiem.

## Idejas diskusijai

1. Kā izskatītos mūsu augstāko karstpunktu saraksts, ja mēs šodien palaistu šo analīzi?
2. Vai šis saraksts atbilstu vai būtu pretrunā mūsu komandas pašreizējai neformālajai izjūtai par mūsu sliktākajām problēmu zonām?
3. Vai mums ir dati, lai salīdzinātu karstpunktus ar faktiskiem incidentiem?
4. Vai zināma problēmu zona ir saglabājusies, neraugoties uz iepriekšējiem labošanas mēģinājumiem, un kāpēc?
5. Cik mums maksātu, atstājot mūsu pašreizējo augstāko karstpunktu neatrisinātu vēl vienu gadu?

## Galvenie secinājumi

- **Izmaiņu apjoms kopā ar sarežģītību** identificē patiesus karstpunktus daudz uzticamāk nekā jebkura metrika atsevišķi.
- Karstpunktu analīzei **nav vajadzīga manuāla apsekošana**; to var automātiski aprēķināt no esošajiem versiju kontroles un statiskās analīzes datiem.
- Uztveriet karstpunktu klasifikāciju kā **pierādījumu prioritizēšanai**, nevis automātisku spriedumu; joprojām vajag cilvēka spriedumu.
- **Salīdziniet karstpunktus ar incidentu un defektu datiem**, lai apstiprinātu analīzi un stiprinātu pamatojumu rīcībai pēc tās.
- Izsekojiet karstpunktus **pa secīgiem analīzes cikliem**, lai apstiprinātu, ka novēršana patiesi darbojas, ne tikai vienreiz kā momentuzņēmumu.

## Avoti un papildu literatūra

- *Your Code as a Crime Scene*, Adam Tornhill (pamatteksts par karstpunktu analīzi, kas apvieno izmaiņu apjomu un sarežģītību no versiju kontroles datiem).
- *Software Design X-Rays*, Adam Tornhill (turpmāki uzvedības koda analīzes paņēmieni, izmantojot versiju kontroles vēsturi).
- Nagappan, Nachiappan, un Thomas Ball, "Use of Relative Code Churn Measures to Predict System Defect Density," *ICSE* (2005): empīriski pētījumi par saistību starp izmaiņu apjomu un defektu blīvumu.
- *Refactoring: Improving the Design of Existing Code*, Martin Fowler (paņēmieni nejaušās sarežģītības risināšanai, kad tā identificēta).
