# 4.6 Dokumentācijas un zināšanu metrikas

## Pārskats un motivācija

Šī tēma noslēdz 4. daļu, mērot, vai zināšanas, kas vajadzīgas, lai droši uzturētu koda bāzi, patiesi ir dokumentētas un atrodamas, ne tikai vai dokumentācija tehniski pastāv kaut kur. Tēma 3.5 aptvēra komunikāciju un sadarbību kā izstrādātāju pieredzes jautājumu; šī tēma aptver to pašu pamatā esošo jautājumu, zināšanu pieejamību, no koda puses: vai jaunam inženierim vai esošam, kas strādā pie nepazīstama koda, ir tas, kas viņam vajadzīgs, lai veiktu drošu izmaiņu, vai šīs zināšanas dzīvo tikai arvien mazāka skaita ilggadēju cilvēku galvās.

Mērīšanas izaicinājums šeit ir patiesi grūts, grūtāks nekā lielākā daļa citu šīs grāmatas metriku, jo dokumentācijas kvalitāte un lietderība ir pēc būtības subjektīvāka nekā pārklājuma procents vai sarežģītības rādītājs. Šīs tēmas pieeja ir mērīt lietderības aizstājējus, nevis esamību: cik bieži dokumentācija tiek faktiski atvērta, cik bieži tas pats jautājums tiek uzdots atkārtoti, neraugoties uz dokumentētu atbildi, un cik ilgi aizņem kādam, kas nepazīst sistēmu, kļūt produktīvam tajā. Neviens no šiem aizstājējiem nav perfekts viens pats, bet kopā tie dod daudz godīgāku ainu nekā wiki lapu vai README failu skaitīšana koda bāzē.

Lielām komandām šīs tēmas bažas saasinās ar organizācijas stāžu un apriti tādos veidos, ko ir viegli nenovērtēt, līdz krīze piespiež jautājumu: sistēma, ko gadiem uztur tie paši divi inženieri, var darboties pilnīgi labi ar gandrīz nekādu rakstisku dokumentāciju, tieši līdz brīdim, kad abi šie inženieri aiziet vienā gadā, kurā brīdī organizācija atklāj, ka zināšanas nekad nebija nekur noturīgi fiksētas. Uzņēmumu un valsts organizācijas, kurām parasti ir ilgāks sistēmu mūžs un mazāk droša darbinieku nepārtrauktība nekā jaunuzņēmumam, nes šo risku asāk nekā vairums.

## Galvenie principi

- **Dokumentācijas esamība nav tas pats, kas dokumentācijas lietderība.** Mēriet, vai tā patiesi palīdz, ne tikai vai tā ir klāt.
- **Atkārtoti jautājumi, neraugoties uz dokumentētām atbildēm, atklāj atrodamības problēmu, nevis dokumentēšanas piepūles problēmu.** Vairāk satura ne vienmēr ir labojums.
- **Ievadīšanas laiks līdz produktīvam ieguldījumam ir spēcīgs, praktisks aizstājējs** vispārējai zināšanu veselībai, tieši savienojoties ar tēmas 3.5 sadarbības metrikām.
- **Zināšanas, kas dzīvo tikai cilvēku galvās, ir noturības risks**, nevis stabils, ilgtspējīgs stāvoklis, lai cik labi tas pašlaik darbojas.
- **Dokumentācija sadalās.** Lapa, kas pirms gada bija precīza, tagad var būt aktīvi maldinoša, un pati novecošana ir jāizseko.

## Ieteikumi

### Izsekojiet dokumentācijas piekļuvi un novecošanu, ne tikai esamību

Kur jūsu dokumentācijas platforma to atbalsta, izsekojiet, cik bieži lapas tiek faktiski skatītas, un atsevišķi, cik ilgi pagājis kopš lapas pēdējās atjaunināšanas attiecībā pret to, cik bieži pamatā esošā sistēma, ko tā apraksta, ir mainījusies (izmaiņu apjoma datu salīdzināšana no tēmas 4.3 šeit ir tieši noderīga). Lapa, kas apraksta sistēmu, kas ir būtiski mainījusies kopš lapas pēdējās rediģēšanas, ir spēcīgs kandidāts būt aktīvi maldinošai, nevis tikai nepalīdzošai, un šis novecošanas signāls pelna vismaz tikpat daudz uzmanības kā tā izsekošana, vai dokumentācija vispār pastāv.

### Vērojiet atkārtotus jautājumus kā atrodamības signālu

Ja tas pats jautājums tiek uzdots atkārtoti komandas tērzēšanas kanālā vai ievadīšanas laikā, neraugoties uz dokumentētu atbildi, kas tehniski pastāv kaut kur, šis modelis atklāj atrodamības problēmu, atbilde nav tur, kur cilvēki dabiski to meklē, nevis dokumentēšanas piepūles problēmu, ko labotu vairāk rakstīšanas. Izsekojiet atkārtotus jautājumus skaidri un izmantojiet tos, lai prioritizētu esošā satura pārkārtošanu vai labāku izcelšanu, nevis vairāk satura rakstīšanu.

### Mēriet ievadīšanas laiku līdz pirmajam jēgpilnajam, neatkarīgajam ieguldījumam

Šī metrika, kas ieviesta tēmā 3.5 kā sadarbības signāls, ir tikpat dokumentācijas un zināšanu veselības signāls no koda puses. Konsekventi īss, paredzams ievadīšanas laiks liecina par patiesi pieejamām, precīzām zināšanām; garš, ļoti mainīgs laiks, īpaši tāds, kas lielā mērā ir atkarīgs no tā, kurš konkrēts cilvēks nejauši ievada jaunu komandas locekli, liecina par zināšanām, kas dzīvo bīstami koncentrētas individuālā atmiņā, nevis noturīgā, rakstiskā formā.

### Skaidri identificējiet un prioritizējiet nedokumentētas kritisko zināšanu jomas

Salīdziniet savus zināšanu koncentrācijas datus (tēmas 3.5 [autobusa faktora](https://en.wikipedia.org/wiki/Bus_factor) analīze) ar dokumentācijas pārklājumu: sistēma ar autobusa faktoru viens un bez jēgpilnas dokumentācijas ir smags, saasinošs risks, kas pelna prioritāru uzmanību pār labi dokumentētu sistēmu ar to pašu zemo autobusa faktoru, jo dokumentācija vismaz sniedz daļēju mazināšanu, kamēr tiek apmācīts speciāls pēctecis.

### Uztveriet dokumentācijas parādu kā kategoriju savā tehniskā parāda uzkrājumā

Nevis izsekojot dokumentācijas plaisas atsevišķi un neformāli, iekļaujiet nozīmīgas dokumentācijas plaisas tajā pašā redzamajā, kvantificētajā uzkrājumā, kas aprakstīts tēmā 4.5, īpaši kritiskām sistēmām ar zemu autobusa faktoru, lai dokumentācijas darbs godīgi konkurētu par prioritizētu kapacitāti, nevis tiktu pastāvīgi atlikts kā zemāka statusa uzdevums salīdzinājumā ar uz kodu vērstu parāda novēršanu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav dokumentācijas mērīšanas | Zemas pieskaitāmās izmaksas | Zināšanu risks paliek neredzams, līdz krīze piespiež atklājumu |
| Dokumentācijas esamības skaitīšana (lapu skaits, README klātbūtne) | Vienkārši, viegli ziņot | Neko nesaka par lietderību, precizitāti vai atrodamību |
| Piekļuves un novecošanas izsekošana | Atklāj faktisko lietderību un sabrukumu | Prasa dokumentācijas platformas analītiku un pastāvīgu pārskatīšanas disciplīnu |
| Ievadīšanas laiks kā aizstājējs | Praktisks, konkrēts, tieši saistīts ar reālu biznesa ietekmi | Netiešs; ievadīšanas ātrumu ietekmē arī citi faktori, ne tikai dokumentācija |

Galvenā spriedze ir **mērāmība pret jēgu**. Dokumentācijas esamību ir triviāli viegli saskaitīt, un tā neko noderīgu nepasaka; patiesa lietderība, vai kāds patiesi var atrast un paļauties uz dokumentētām zināšanām, kad tās vajag, ir tas, kas patiesi ir svarīgs, bet to ir grūtāk izmērīt tieši. Atrisiniet spriedzi, izmantojot šīs tēmas ieteiktos aizstājējus, piekļuves modeļus, novecošanu attiecībā pret izmaiņu apjomu, atkārtotus jautājumus un ievadīšanas laiku, kopā, pieņemot, ka neviens atsevišķi nav perfekts, bet to saplūšana ir daudz jēgpilnāka nekā esamības skaits vien.

## Jautājumi apspriešanai ar komandu

1. **Mūsu kritiskākajai, viszemākā autobusa faktora sistēmai, vai jēgpilna, precīza dokumentācija patiesi pastāv vai aizejošs eksperts paņemtu līdzi lielāko daļu patieso zināšanu?** Šī ir asākā, konkrētākā šīs tēmas galvenās problēmas versija; atbildiet uz to godīgi vispirms par savu vienu riskantāko sistēmu.

2. **Kāds jautājums tiek uzdots atkārtoti mūsu komandas tērzēšanā, neraugoties uz dokumentētu atbildi, kas pastāv kaut kur?** Ja varat nosaukt vienu uzreiz, tā ir atrodamības problēma, ko vērts labot tieši, visticamāk pārkārtojot vai labāk izceļot esošo saturu, nevis rakstot vairāk.

3. **Cik ilgi mūsu pēdējam jaunajam komandas loceklim aizņēma pirmo jēgpilno, neatkarīgo ieguldījumu un kā tas salīdzinājās ar komandas locekli pirms viņa?** Liela, neizskaidrota starpība starp indivīdiem bieži norāda uz zināšanām, kas lielā mērā ir atkarīgas no tā, kurš nejauši kādu ievada, nevis uz noturīgu, pieejamu dokumentāciju.

4. **Kad mēs pēdējo reizi pārbaudījām, vai dokumentācijas fragments joprojām ir precīzs attiecībā pret to, cik daudz pamatā esošā sistēma ir mainījusies kopš tā uzrakstīšanas?** Ja godīga atbilde ir „mēs to sistemātiski nepārbaudām“, šis novecošanas risks, visticamāk, ir lielāks, nekā kāds pašlaik pieņem.

5. **Vai mūsu tehniskā parāda uzkrājums (tēma 4.5) ietver dokumentācijas plaisas vai dokumentācijas darbs tiek pastāvīgi atlikts kā zemāka statusa uzdevums salīdzinājumā ar koda labojumiem?** Pārbaudiet savu faktisko uzkrājumu un paskatieties, vai dokumentācijas parāds ir redzams un konkurē par prioritizētu kapacitāti vai ir faktiski neredzams.

6. **Cik mums maksātu, ja viens vai divi cilvēki, kas saprot mūsu kritiskāko, vismazāk dokumentēto sistēmu, aizietu vienā gadā?** Šis konkrētais, neērtais jautājums ir vērts atbildēt godīgi, nevis uztvert risku kā abstraktu vai maz ticamu.

## Nozaru skatījums

**Jaunuzņēmums.** Formālas dokumentācijas metrikas parasti ir nevajadzīgas ar nelielu komandu, kur zināšanas izplatās caur pastāvīgu, tiešu sarunu. Risks, ko vērot, ir tā pati autobusa faktora koncentrācija, par ko brīdina tēma 3.5, tagad konkrēti piemērota dokumentācijai: komandai augot pāri izmēram, kur ikviens runā katru dienu, nedokumentētas zināšanas, kas neformāli darbojās labi, kļūst par reālu saistību.

**Mazs uzņēmums.** Vispirms prioritizējiet savas vienas kritiskākās, vismazāk dublētās sistēmas dokumentēšanu, pat neformāli, nevis mēģiniet visu aptvert ar visaptverošu dokumentāciju. Īss, precīzs dokuments, kas aptver jūsu riskantāko vienīgo kļūmes punktu, sniedz vairāk reālas vērtības nekā plašs, bet sekls pārklājums visur.

**Liels uzņēmums.** Dokumentācijas novecošana un atrodamība abas šeit mērogojas slikti, jo liela organizācija uzkrāj dokumentāciju pa daudzām komandām un platformām ātrāk, nekā kāds var to uzturēt aktuālu vai konsekventi organizētu. Ieguldiet dokumentācijas platformas analītikā, lai izsekotu piekļuvi un novecošanu mērogā, un uztveriet dokumentācijas parādu kā pirmās šķiras kategoriju savā organizācijas mēroga parāda uzkrājumā.

**Valsts sektors.** Ilgs darbinieku stāžs, kas ir izplatīts valsts sektora organizācijās, var maskēt smagu nedokumentētu zināšanu risku aiz šķietamas stabilitātes, jo sistēma, ko piecpadsmit gadus uztur viena un tā pati persona, var darboties pilnīgi labi tieši līdz brīdim, kad šī persona dodas pensijā. Uztveriet dokumentācijas veselību skaidri kā darbības nepārtrauktības jautājumu, tieši savienotu ar darbaspēka un pēctecības plānošanu, nevis tikai inženierijas smalkumu.

## Piemēri

**Uzņēmums.** Finanšu pakalpojumu uzņēmums atklāja, nesaistītas reorganizācijas laikā, ka tā galvenajam riska aprēķina dzinējam nebija nekādas jēgpilnas dokumentācijas papildus dažiem novecojušiem koda komentāriem, un abi inženieri, kas to saprata vislabāk, tika vienlaikus pārcelti uz jaunu iniciatīvu. Ārkārtas dokumentēšanas piepūle, veikta zem ievērojama laika spiediena, izguva un ierakstīja kritiskās zināšanas, pirms pārcelšana stājās spēkā, bet process prasīja vairākas nedēļas veltīta vecākā inženiera laika, ko varēja izplatīt pakāpeniskāk un lētāk, ja dokumentācijas veselība būtu izsekota un prioritizēta proaktīvi, nevis atklāta kā ārkārtas situācija.

**Valsts sektors.** Štata valdības gadu desmitiem vecā lietu pārvaldības sistēma bija uzkrājusi ievērojamu dokumentāciju gadu gaitā, bet atrodamības audits atklāja, ka jauni komandas locekļi konsekventi nevarēja atrast attiecīgo esošo dokumentāciju un atkārtoti uzdeva vienus un tos pašus nedaudzos jautājumus komandas kanālos, jautājumus, uz kuriem patiesībā jau bija atbildēts kaut kur aģentūras plašajā, slikti organizētajā dokumentācijas platformā. Nevis rakstot vairāk satura, aģentūra ieguldīja savas esošās dokumentācijas meklēšanas un navigācijas struktūras pārkārtošanā un uzlabošanā, un turpmākā aptauja parādīja izmērāmu atkārtotu jautājumu samazinājumu un jūtami ātrāku ziņoto ievadīšanas pieredzi jaunajiem darbiniekiem, nepievienojot nevienu jaunu satura lapu.

## Biznesa pamatojums: motivācija, ROI un TCO

Dokumentācijas veselības apzinātas mērīšanas un pārvaldības atdeve ir izvairītas krīzes izmaksas: finanšu pakalpojumu piemērs iepriekš parāda atšķirību starp proaktīvu, pakāpenisku zināšanu fiksēšanu un dārgu, saspiestu ārkārtas piepūli, ko piespiež neplānota personāla kustība. Nedokumentētas kritiskās zināšanas ir pastāvīga saistība, kas neko redzami nemaksā līdz brīdim, kad tā kļūst ļoti dārga uzreiz.

Kopējās īpašumtiesību izmaksas galvenokārt ir šīs tēmas ieteikto aizstājēju izsekošanas disciplīna, piekļuves modeļi, novecošana, atkārtoti jautājumi, ievadīšanas laiks, un gatavība iekļaut dokumentācijas plaisas prioritizētā uzkrājumā, nevis uztvert tās kā pastāvīgi zemāka statusa nekā uz kodu vērstu darbu. Šī disciplīna maksā daudz mazāk nekā krīzes režīma zināšanu izguve, ko finanšu pakalpojumu piemērs parāda kā alternatīvu.

## Antimodeļi un lamatas

- **Dokumentācijas esamības, nevis lietderības skaitīšana:** neko nesaka par to, vai zināšanas patiesi ir pieejamas, kad tās vajag.
- **Vairāk satura rakstīšana, atbildot uz atkārtotiem jautājumiem, vispirms nepārbaudot atrodamību:** bieži risina pilnīgi nepareizo problēmu.
- **Nekad nepārbaudot dokumentācijas novecošanu attiecībā pret to, cik daudz sistēma ir mainījusies:** riskē ar aktīvi maldinošu, novecojušu saturu.
- **Dokumentācijas parāda uztveršana kā pastāvīgi zemāka statusa nekā koda parāds:** atstāj to hroniski deprioritizētu un neredzamu uzkrājumā.
- **Šķietamas stabilitātes, sistēmas, kas nav mainījusies gadiem, sajaukšana ar zemu risku:** var maskēt smagu, nedokumentētu autobusa faktora problēmu aiz sistēmas, kurai vienkārši vēl nav vajadzējis tās vienīgo ekspertu.
- **Kritisku nedokumentētu zināšanu atklāšana tikai ārkārtas personāla pārejas laikā:** dārgais, novēršamais kļūmes režīms, ko šī tēma ir veidota novērst.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Dokumentācijas veselība netiek mērīta; zināšanu koncentrācija un novecošanas risks tiek atklāti tikai caur krīzi.
- **2. līmenis, Attīstība:** Pastāv zināma dokumentācija, bet nav sistemātiskas piekļuves, novecošanas vai atrodamības izsekošanas.
- **3. līmenis, Standartizācija:** Piekļuve un novecošana tiek izsekota kritiskām sistēmām, un ievadīšanas laiks tiek mērīts kā zināšanu veselības aizstājējs visā organizācijā.
- **4. līmenis, Pārvaldība:** Dokumentācijas plaisas ir iekļautas prioritizētajā tehniskā parāda uzkrājumā, salīdzinātas ar autobusa faktora risku, lai identificētu smagākos kombinētos riskus.
- **5. līmenis, Orķestrēšana:** Organizācija proaktīvi identificē un risina nedokumentēta kritisko zināšanu risku, pirms personāla pāreja piespiež jautājumu, un var norādīt uz konkrētiem, izmērāmiem ievadīšanas vai incidentu reaģēšanas uzlabojumiem, kas izsekojami dokumentācijas ieguldījumam.

## Idejas diskusijai

1. Kāda ir mūsu vienīgā smagākā zema autobusa faktora un sliktas dokumentācijas kombinācija tieši tagad?
2. Kāds jautājums tiek uzdots atkārtoti, neraugoties uz dokumentētu atbildi?
3. Kā mēs zinātu, vai kāds kritiskās dokumentācijas fragments ir kļuvis novecojis un maldinošs?
4. Vai mūsu tehniskā parāda uzkrājums ietver dokumentācijas plaisas vai tās ir neredzamas?
5. Cik mums maksātu, ja mūsu vismazāk dokumentētās sistēmas vienīgais eksperts šogad aizietu?

## Galvenie secinājumi

- Mēriet **lietderību, nevis esamību**: vai dokumentācija patiesi palīdz, izmantojot aizstājējus, piemēram, piekļuves modeļus, novecošanu un atkārtotus jautājumus.
- **Atkārtoti jautājumi, neraugoties uz dokumentētām atbildēm**, atklāj atrodamības problēmu, ne obligāti satura piepūles problēmu.
- **Ievadīšanas laiks līdz produktīvam ieguldījumam** ir spēcīgs, praktisks aizstājējs vispārējai zināšanu veselībai.
- **Nedokumentētas kritiskās zināšanas ir saasinošs risks**, īpaši kombinācijā ar zemu autobusa faktoru (tēma 3.5); tas neko redzami nemaksā, līdz maksā ļoti daudz uzreiz.
- Iekļaujiet **dokumentācijas plaisas savā tehniskā parāda uzkrājumā** (tēma 4.5), lai tās godīgi konkurētu par prioritizētu kapacitāti.

## Avoti un papildu literatūra

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, Jared Bhatti, Zachariah Goldberg, Ted Kubaska un Sarah Moir (praktiskas dokumentācijas prakses inženierijas komandām).
- *A Philosophy of Software Design*, John Ousterhout (saistība starp dokumentāciju, sarežģītību un uzturamību).
- *Team Topologies*, Matthew Skelton un Manuel Pais (organizatoriskā dizaina sekas koncentrētām pret izplatītām zināšanām).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (dokumentācija kā viena no spējām, kas korelē ar piegādes sniegumu).
