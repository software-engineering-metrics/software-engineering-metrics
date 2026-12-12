# 8.3 Metriku ieviešana, neradot bailes

## Pārskats un motivācija

Šī tēma ir, reālā nozīmē, praktiskais kulminācijas punkts visam, ko šī grāmata ir apgalvojusi, kopš tēma 1.2 ieviesa Goodharta likumu: metriku programma, kas ieviesta slikti, tādā veidā, kas izraisa bailes, nevis uzticību, garantē tieši to manipulācijas uzvedību, par ko ir brīdinājusi katra turpmākā tēma, neatkarīgi no tā, cik rūpīgi katra atsevišķa metrika tika izstrādāta. Organizācija var izdarīt pareizi katru tehnisko detaļu, godīgu vizualizāciju, aizsargbarjeru savienošanu, rūpīgu pārvaldību, un tomēr radīt sabojātu, neuzticamu metriku programmu, ja pati ieviešana māca inženieriem, ka šie skaitļi eksistē, lai viņus tiesātu, nevis lai viņiem palīdzētu.

Mehānisms šeit ir vienkāršs un labi dokumentēts visā organizāciju uzvedības pētniecībā, ko šī grāmata ir citējusi: cilvēki, kas baidās, ka metrika tiks izmantota pret viņiem, graujot [psiholoģisko drošību](https://en.wikipedia.org/wiki/Psychological_safety), reaģē tieši tā, kā tēma 1.2 paredz, viņi optimizē skaitli, nevis pamatā esošo realitāti, jo stimuls sevi aizsargāt ir tūlītējs un personisks, kamēr kaitējums organizatoriskajai mācīšanai ir izkliedēts un aizkavēts. Tā nav individuālā rakstura kļūme; tā ir racionāla atbilde uz patiesu draudu, un vienīgais ilgtspējīgais labojums ir draudu novēršana, nevis lūgums cilvēkiem uzvesties godīgāk par spīti tam.

Lielām komandām šīs tēmas norādījumi ir vissvarīgākie sākotnējās ieviešanas brīdī, kad uzticība vēl nav izveidota nevienā virzienā un pirmie iespaidi nosaka ilgstošas gaidas. Uzņēmumu organizācijas, kas ievieš jaunu, organizācijas mēroga metriku programmu, riskē, ka viens nepareizi apstrādāts agrīns incidents, vienas komandas metrikas izmantotas sodošā veidā, saindē uzticību visā ieviešanā; valsts organizācijām, kas bieži ievieš metriku programmas kontekstā ar esošām arodbiedrību aizsardzībām, valsts dienesta kultūru vai vēsturisku neuzticību mērīšanas iniciatīvām, šīs tēmas norādījumi jāpiemēro ar īpašu rūpību un pacietību.

## Galvenie principi

- **Bailes bojā datus ātrāk un pilnīgāk nekā jebkura tehniska kļūme metrikas dizainā.** Perfekti izstrādāta metrika, kas ieviesta slikti, tik un tā tiek manipulēta.
- **Uzticība tiek izveidota ar pierādītu, konsekventu nesodošu lietojumu, nevis tikai ar politikas paziņojumu.** Darbības vairāku ciklu laikā veido uzticību; vārdi vien nē.
- **Agrīni ieviešanas incidenti nosaka ilgstošas gaidas.** Pirmās reizes, kad metrika skar kaut ko nozīmīgu, nosaka, kā visa programma tiks uztverta turpmāk.
- **Caurspīdīgums par mērķi un procesu mazina bailes vairāk nekā nomierināšana vien.** Cilvēki uzticas tam, ko viņi var redzēt un saprast, ne tikai tam, ko viņiem stāsta.
- **Tā ir ilgstoša organizatoriska disciplīna, nevis vienreizējs ieviešanas paziņojums.** Bailes var iezagties atpakaļ pakāpeniski pat pēc patiesi uzticama sākuma.

## Ieteikumi

### Paziņojiet mērķi un skaidros ne-mērķus pirms ieviešanas, nevis pēc tam, kad rodas bažas

Sekojot tēmas 1.4 metriku hartas disciplīnai, paziņojiet jaunas metriku programmas mērķi un, kas ir kritiski, tās skaidros ne-mērķus (nekad neizmanto individuālai snieguma novērtēšanai bez atsevišķas, skaidri atklātas politikas, pēc tēmas 1.1) pirms uzsākšanas, nevis reaktīvi pēc tam, kad inženieri jau ir sākuši uztraukties. Proaktīvs, iepriekšējs caurspīdīgums par to, kam metrika nav paredzēta, novērš satrauktās spekulācijas, kas citādi piepilda vakuumu un veido agrīnus, grūti atceļamus iespaidus.

### Iesaistiet cilvēkus, kurus mēra, dizaina procesā

Inženieri, kas palīdz izstrādāt metrikas, kas aprakstīs viņu pašu darbu, daudz retāk baidās no šīm metrikām vai aizvainojas par tām nekā tie, kuriem sistēma tiek uzspiesta bez ieguldījuma. Iesaistiet komandu pārstāvjus tieši metriku, ko izsekot, to vizualizācijas un piemērojamo aizsargbarjeru izvēlē, sekojot šīs grāmatas konsekventajam uzsvaram uz komandas līmeņa īpašumtiesībām (tēma 1.4), nevis tīri no augšas uz leju mandātam.

### Sāciet tikai ar diagnostisku lietojumu un pierādiet to vairāku ciklu laikā, pirms pat tiek apsvērts vērtējošs lietojums

Tieši sekojot tēmas 1.1 diagnostikas pret vērtējošas atšķirībai: sāciet jaunu metriku programmu tīri diagnostiskā režīmā, izmantojot tikai sistēmu izpratnei un uzlabošanai, bez jebkāda savienojuma ar individuālu vai komandas novērtēšanu, un uzturiet šo disciplīnu redzami vairāku pārskatu ciklu laikā, pirms vispār sākas saruna par plašāku lietošanu. Uzticība, kas izveidota šādi, ar pierādītu atturību laika gaitā, ir daudz ilgtspējīgāka nekā uzticība, kas apgalvota ar politikas dokumentu vien.

### Reaģējiet uz pirmo nepareizi apstrādāto incidentu nekavējoties un redzami

Ja metrika tiek izmantota sodoši, pat vienreiz, pat neformāli, risiniet to nekavējoties, redzami un tieši, nevis ļaujiet tam paiet klusi. Organizācijas reakcija uz pirmo nepareizas apstrādes incidentu ir nesamērīgi svarīga visas komandas vai organizācijas uzticības veidošanā visai programmai turpmāk; ātra, caurspīdīga korekcija signalizē patiesu apņemšanos pret deklarēto nesodošo mērķi, kamēr klusums vai kluss, neatrisināts izņēmums apstiprina tieši to baiļu, kas pirmkārt virza manipulācijas uzvedību.

### Padariet manipulācijas risku par kopīgu, caurspīdīgu sarunu, nevis slēptu vadības bažu

Nevis uztverot manipulācijas risku kā kaut ko, par ko vadība uztraucas privāti, atklāti dalieties ar tēmas 1.2 aizsargbarjeru savienošanas loģiku ar komandām, kuras mēra: skaidrojiet tieši, kāpēc konkrēta aizsargbarjera eksistē, kādu manipulācijas modeli tā ir paredzēta pieķert, un aiciniet komandas pašas atsauksmes par to, vai aizsargbarjera ir labi izstrādāta. Šis caurspīdīgums, uztverot visu komandu kā partnerus manipulācijas novēršanā, nevis subjektus, kurus vēro attiecībā uz to, veido principiāli atšķirīgas attiecības ar metriku programmu nekā sistēma, kas kluši uzrauga manipulāciju no augšas, nekad neapspriežot risku atklāti.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Mandāts no augšas uz leju ar minimālu komandu iesaisti | Ātri ieviest, konsekvents dizains | Augsts bailēs balstītas manipulācijas un zemas uzticības risks no paša sākuma |
| Komandas iesaistīta, kopā izstrādāta ieviešana | Veido patiesu uzticību un atbalstu, zemāks manipulācijas risks | Lēnāk ieviest, prasa vairāk koordinācijas piepūles |
| Tūlītējs vērtējošs lietojums no pirmās dienas | Šķiet efektīvi, ātri savieno metrikas ar sekām | Izraisa maksimālas bailes un manipulācijas risku, pirms jebkāda uzticība ir izveidota |
| Pagarināts tikai diagnostiskā lietojuma pierādīšanas periods pirms jebkāda vērtējoša lietojuma | Veido ilgtspējīgu, uz pierādījumiem balstītu uzticību | Lēnāk realizēt jebkuru vērtējošu lietojumu, ko vadība galu galā varētu vēlēties |

Galvenā spriedze ir **ieviešanas ātrums pret uzticības veidošanu**. Ātra, no augšas uz leju ieviešana ātri palaiž metriku programmu, bet ar reālu risku izraisīt tieši tās bailes un manipulāciju, par ko šī grāmata ir brīdinājusi kopš savas sākuma tēmas; lēnāka, komandas iesaistīta, vispirms diagnostiska ieviešana aizņem ilgāk, bet veido ilgtspējīgo uzticību, kas padara iegūtos datus patiesi vērtus vākšanas. Atrisiniet spriedzi stingri par labu uzticības veidošanai, jo metriku programma, kas tiek palaista ātri, bet rada manipulētus, neuzticamus datus, reālā nozīmē nav sasniegusi neko, par ko šī grāmata ir iestājusies, lai cik ātri tā tika izvietota.

## Jautājumi apspriešanai ar komandu

1. **Vai mūsu pašreizējās metriku programmas mērķis un skaidri ne-mērķi tika paziņoti pirms ieviešanas vai inženieri vispirms uzzināja par to un tikai vēlāk dzirdēja nomierinājumu par to, kā tā tiks izmantota?** Ja nomierinājums nāca reaktīvi, nevis proaktīvi, pati šī secība, iespējams, jau ir negatīvi veidojusi agrīno uzticību, ko vērts godīgi nosaukt.

2. **Vai cilvēki, kurus mēra, tika iesaistīti viņu pašu darbu aprakstošo metriku izstrādē vai sistēma tika uzspiesta bez ieguldījuma?** Novērtējiet savu faktisko ieviešanas procesu pret šo konkrēto pārbaudi, jo iesaiste ir svarīga neatkarīgi no tā, cik labs iegūtais metriku dizains izrādījās.

3. **Vai mūsu metriku programma ir uzturējusi patiesi tikai diagnostisku lietojumu vairāku pārskatu ciklu laikā vai vērtējošs lietojums ir iezagies agrāk, nekā uzticību veidojoša ieviešana ieteiktu?** Izsekojiet faktisko vēsturi godīgi; novirze šeit bieži notiek pakāpeniski un neformāli, nevis ar vienu skaidru politikas izmaiņu.

4. **Vai metrika ir kādreiz tikusi izmantota sodoši, pat vienreiz, pat neformāli, un kā organizācija reaģēja?** Ja tas ir noticis, godīgi novērtējiet, vai reakcija bija ātra un redzama vai klusa un neatrisināta, jo šī reakcija veidoja uzticību visai programmai daudz vairāk nekā pats sākotnējais incidents.

5. **Vai komandas, kuras mēra, saprot, kāpēc katra aizsargbarjera eksistē, vai manipulācijas novēršanas loģika paliek privāta vadības bažu, par ko viņiem tieši nekad neizstāsta?** Apspriediet, vai jūsu organizācijas aizsargbarjeru pamatojums (tēma 1.2) ir faktiski kopīgots caurspīdīgi vai ir palicis neizteikts, aizkulišu dizaina apsvērums.

6. **Ja mēs sāktu savu metriku ieviešanu no jauna šodien, pilnībā piemērojot šīs tēmas norādījumus, cik atšķirīgs izskatītos process no tā, kas faktiski notika?** Šis retrospektīvais domu eksperiments bieži atklāj konkrētas, nosaucamas vietas, kur uzticības veidošana tika saīsināta zem laika spiediena, vērtas mācīšanās pat tad, ja sākotnējo ieviešanu nevar atcelt.

## Nozaru skatījums

**Jaunuzņēmums.** Uzticību bieži ir vieglāk izveidot šajā mērogā, jo tiešā ikdienas saruna dabiski nodrošina caurspīdīgumu, ko šī tēma iesaka. Risks ir izlaist apzināto mērķa un ne-mērķu paziņošanu vienkārši tāpēc, ka tā šķiet nevajadzīga nelielā, ciešā komandā, pieņēmums, kas var kluši sabrukt, komandai augot un jauniem darbiniekiem pievienojoties bez tāda paša koplietotā konteksta.

**Mazs uzņēmums.** Vienkārša, tieša saruna par to, kāpēc tiek ieviesta jauna metrika un kam tā tiks un netiks izmantota, notikusi pirms ieviešanas, nevis pēc tam, kad rodas bažas, aptver lielāko daļu šīs tēmas vērtības bez formāla procesa nepieciešamības šajā mērogā.

**Liels uzņēmums.** Lielas organizācijas mērogs un bezpersoniskums padara šīs tēmas norādījumus gan grūtāk izpildāmus labi, gan kritiskākus pareizi izdarīt, jo viens nepareizi apstrādāts incidents var saindēt uzticību pa desmitiem komandu, kas par to dzird no otrajām rokām, nevis piedzīvo tieši. Ieguldiet apzināti pagarinātajā, vispirms diagnostiskajā pierādīšanas periodā, ko šī tēma iesaka, un izveidojiet skaidru, ātru, redzamu atbildes protokolu jebkuram metrikas nepareizas lietošanas incidentam, pirms tāds notiek.

**Valsts sektors.** Valsts sektora organizācijas bieži ievieš metriku programmas kontekstā ar esošām arodbiedrību aizsardzībām, iedibinātu valsts dienesta kultūru un dažos gadījumos vēsturisku neuzticību mērīšanas iniciatīvām, kas saistītas ar pagātnes snieguma pārvaldības strīdiem. Piemērojiet šīs tēmas norādījumus ar īpašu pacietību un formalitāti, potenciāli iesaistot arodbiedrību vai darbinieku pārstāvju ieguldījumu dizaina procesā tieši, un gaidiet, ka uzticības veidošanas laika grafiks būs patiesi ilgāks nekā tipiskā privātā sektora kontekstā.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmuma sākotnējā visaptverošā inženierijas metriku informācijas paneļa ieviešana, ko pilnībā izstrādāja centrālā platformas komanda bez komandu līmeņa ieguldījuma, tika sagaidīta ar plašu, kluso pretestību: inženieri visā organizācijā sāka neformāli manipulēt ar saviem pašu ziņotajiem skaitļiem nedēļu laikā, tieši kā tēma 1.2 paredz neuzticamai, no augšas uz leju metriku sistēmai. Atkārtota palaišana sešus mēnešus vēlāk, šoreiz tieši iesaistot komandu pārstāvjus metriku atlasē un aizsargbarjeru dizainā un skaidri apņemoties un pēc tam patiesi uzturot sešu mēnešu tikai diagnostisku periodu pirms jebkādas sarunas par plašāku lietošanu, radīja izmērāmi uzticamākus datus gada laikā: iekšējs audits, salīdzinot paši ziņotos un cauruļvadā instrumentētos izvietošanas skaitus, atrada, ka plaisa starp tiem bija ievērojami samazinājusies salīdzinājumā ar sākotnējās ieviešanas agrīnajiem mēnešiem.

**Valsts sektors.** Štata valdības aģentūras pirmais mēģinājums ieviest inženierijas metrikas bija pilnībā pamests divus gadus agrāk pēc viena incidenta, kurā vadītājs bija neformāli atsaucies uz indivīda aktivitātes datiem snieguma sarunā, izolēts, bet neatrisināts incidents, kas bija saindējis uzticību visai iniciatīvai aģentūras mērogā gadiem vēlāk, ar darbiniekiem, kas joprojām atsaucās uz „to metriku lietu“ ar redzamu skepsi ilgi pēc tam, kad sākotnējā programma bija kluši atlikta. Jauna, apzināti atkārtoti palaista programma skaidri risināja šo vēsturi tieši un publiski, atzīstot pagātnes nepareizo apstrādi, apņemoties ievērot konkrētu, publicētu nesodošas lietošanas politiku ar nosauktu atbildīgu vadības atbalstītāju un izveidojot ātru, caurspīdīgu atbildes protokolu jebkurām turpmākām nepareizas lietošanas bažām. Šo skaidro pagātnes neveiksmes atzīšanu, nevis vienkāršu atkārtotu palaišanu, it kā vēstures nebūtu, darbinieku pārstāvji konkrēti atzina par iemeslu, kāpēc otrais mēģinājums nopelnīja patiesu uzticību, kur pirmais nebija.

## Biznesa pamatojums: motivācija, ROI un TCO

Uzticību veidojošas, baiļu novēršošas ieviešanas atdeve ir, vienkārši sakot, uzticami dati, bez kuriem katras citas šīs grāmatas tēmas rūpīgais metriku dizaina darbs nerada neko patiesas vērtības. Uzņēmuma piemērs iepriekš to parāda konkrēti un izmērāmi: atkārtoti palaistās programmas dati bija pierādāmi precīzāki nekā oriģinālās, bailēs virzītās ieviešanas dati bija bijuši, tieša, kvantificējama atdeve uz papildu uzticības veidošanas ieguldījumu.

Kopējās īpašumtiesību izmaksas galvenokārt ir laiks un organizatoriskā pacietība: pagarinātais vispirms diagnostiskais pierādīšanas periods, komandas iesaistes piepūle dizainā un ilgstošā disciplīna reaģēt ātri un redzami uz jebkuru nepareizas lietošanas incidentu. Šīs izmaksas ir nozīmīgas, bet tā ir nepieciešamā, neizbēgamā cena par uzticamajiem datiem, no kuriem ir atkarīga katra cita šīs grāmatas tēma; ātra ieviešana, kas izlaiž šo ieguldījumu, rada metriku programmu, kas izskatās pabeigta, bet ir kluši vērtības bez, sabojāta ar tieši to manipulāciju, par ko šī grāmata ir brīdinājusi jau no savas pašas pirmās būtiskās tēmas.

## Antimodeļi un lamatas

- **Ieviešana no augšas uz leju bez komandu iesaistes metriku dizainā:** izraisa bailes un manipulāciju no paša sākuma neatkarīgi no tā, cik labi paši metriku dizaini ir.
- **Reaktīva, nevis proaktīva mērķa un ne-mērķu paziņošana:** ļauj satrauktām spekulācijām piepildīt vakuumu un veidot agrīnus, grūti atceļamus iespaidus.
- **Steigšanās uz vērtējošu lietojumu, pirms ir pagājis patiess tikai diagnostiskais uzticības periods:** visbiežākais veids, kā jauna metriku programma nekavējoties izraisa manipulācijas uzvedību.
- **Kluss, neatrisināts atbildes veids uz metrikas nepareizas lietošanas incidentu:** apstiprina tieši to baiļu, kas virza manipulāciju, un nodara ilgstošu kaitējumu uzticībai visai programmai.
- **Aizsargbarjeru un manipulācijas novēršanas loģikas turēšana kā privātu vadības bažu:** palaiž garām uzticības veidošanas iespēju ar caurspīdīgu, koplietotu pamatojumu ar komandām, kuras mēra.
- **Iepriekš nepareizi apstrādātas metriku programmas atkārtota palaišana, tieši neatzīstot pagātnes neveiksmi:** atkārto sākotnējo nepietiekama caurspīdīguma kļūdu, šoreiz pastiprinātu ar neatrisinātu vēsturi.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Metrikas tiek ieviestas no augšas uz leju bez komandu iesaistes, un mērķis un ne-mērķi tiek paziņoti reaktīvi, ja vispār.
- **2. līmenis, Attīstība:** Notiek zināma komunikācija un komandu iesaiste, bet nav ilgstoša tikai diagnostiskā pierādīšanas perioda un nav skaidra nepareizas lietošanas atbildes protokola.
- **3. līmenis, Standartizācija:** Jaunas metriku programmas tiek konsekventi ieviestas ar proaktīvu komunikāciju, komandu iesaisti dizainā un apņēmīgu tikai diagnostisko pierādīšanas periodu visā organizācijā.
- **4. līmenis, Pārvaldība:** Ātrs, caurspīdīgs, pārbaudīts nepareizas lietošanas atbildes protokols pastāv un ir ticis izmantots, un aizsargbarjeru pamatojums tiek atklāti kopīgots ar mērītajām komandām kā standarta prakse.
- **5. līmenis, Orķestrēšana:** Organizācijai ir pierādīta, ilgstoša uzticamu, zemas manipulācijas metriku datu vēsture, tieši attiecināma uz disciplinētu, uzticību veidojošu ieviešanas praksi, un šī vēsture tiek aktīvi aizsargāta un stiprināta ar katru jaunu ieviesto metriku.

## Idejas diskusijai

1. Vai mūsu pašreizējās metriku programmas mērķis tika paziņots pirms vai pēc tam, kad radās bažas?
2. Vai cilvēki, kurus mēra, tika patiesi iesaistīti mūsu metriku izstrādē vai sistēma tika uzspiesta?
3. Vai mūsu organizācija kādreiz ir nepareizi apstrādājusi metriku sodoši un kā mēs reaģējām?
4. Vai mērītās komandas saprot, kāpēc mūsu aizsargbarjeras eksistē, vai šis pamatojums tiek turēts privāts?
5. Ja mēs šodien atkārtoti palaistu savu metriku programmu ar pilnu uzmanību šai tēmai, ko mēs darītu citādi?

## Galvenie secinājumi

- **Bailes bojā datus ātrāk un pilnīgāk nekā jebkura tehniska kļūme** metrikas dizainā; perfekti izstrādāta metrika, kas ieviesta slikti, tik un tā tiek manipulēta.
- **Iesaistiet mērītās komandas tieši metriku dizainā** un paziņojiet mērķi un skaidros ne-mērķus proaktīvi, pirms ieviešanas.
- **Sāciet tikai diagnostiski un pierādiet to vairāku ciklu laikā**, pirms pat tiek apsvērts vērtējošs lietojums.
- **Reaģējiet uz pirmo nepareizi apstrādāto incidentu nekavējoties un redzami**; klusums apstiprina tieši to baiļu, kas virza manipulācijas uzvedību.
- **Dalieties ar aizsargbarjeru un manipulācijas novēršanas pamatojumu caurspīdīgi** ar mērītajām komandām, veidojot partnerību, nevis uzraudzības attiecības.

## Avoti un papildu literatūra

- *Drive: The Surprising Truth About What Motivates Us*, Daniel H. Pink (iekšējā pret ārējo motivāciju, tieši attiecināma uz to, kāpēc bailes bojā ar metrikām virzītu uzvedību).
- *The Tyranny of Metrics*, Jerry Z. Muller (slikti ieviestu metriku programmu organizatoriskās un kultūras izmaksas).
- *Site Reliability Engineering: How Google Runs Production Systems*, Betsy Beyer, Chris Jones, Jennifer Petoff un Niall Richard Murphy (red.) (nevainojošās kultūras principi, ko šī tēma paplašina no incidentu reaģēšanas uz metriku programmas ieviešanu vispārīgi).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (organizatoriskās kultūras pētījumi, kas ir pamatā uzticamai, augsta snieguma inženierijas metriku praksei).
