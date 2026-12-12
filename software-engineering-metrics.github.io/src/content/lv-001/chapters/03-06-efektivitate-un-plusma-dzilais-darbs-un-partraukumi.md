# 3.6 Efektivitāte un plūsma: dziļais darbs un pārtraukumi

## Pārskats un motivācija

**Efektivitāte un plūsma** (Efficiency and flow), pēdējā SPACE dimensija (tēma 3.1), mēra berzes neesamību un spēju uzturēt nepārtrauktu, fokusētu darbu. Šī dimensija atrodas uz robežas starp 2. daļas piegādes plūsmas metrikām (tēmas 2.5 plūsmas efektivitāte mēra, kā darbs virzās cauri komandas sistēmai) un kaut ko personiskāku: individuālo kognitīvo pieredzi dziļā, fokusētā inženierijas darbā un to, cik bieži šī pieredze tiek sadrumstalota pārtraukumu dēļ. Programmatūras inženierija vairāk nekā lielākā daļa zināšanu darba ir atkarīga no liela konteksta apjoma noturēšanas darba atmiņā vienlaikus, kas padara to neparasti neaizsargātu pret pārtraukumu izmaksām.

Pētījumi par šīm izmaksām ir konsekventi un skarbi: pārfokusēšanās pēc pārtraukuma dziļam, sarežģītam darbam neaizņem sekundes, tā ierasti aizņem daudzas minūtes, dažkārt tuvu pusstundai, lai pilnībā atjaunotu [darba atmiņu](https://en.wikipedia.org/wiki/Working_memory), ko inženieris turēja pirms pārtraukuma. Inženieris, kura diena ir sadrumstalota piecpadsmit minūšu blokos ar sapulcēm, paziņojumiem un konteksta pārslēgšanām, var parādīt daudz aktivitātes (tēma 3.4), vienlaikus paveicot daudz mazāk patiesi grūta darba nekā tas pats inženieris ar divām aizsargātām, nepārtrauktām stundām. Šī dimensija pastāv konkrēti, lai padarītu šīs neredzamās izmaksas redzamas.

Lielām komandām pārtraukumu izmaksas saasinās strukturāli: vairāk sapulču, vairāk starpkomandu koordinācijas pieskaitāmo izmaksu, vairāk Slack kanālu un paziņojumu, vairāk procesa kontrolpunktu, kas katrs atsevišķi šķiet saprātīgs, bet kopā diennakti nopietni sadrumstalo. Uzņēmumu un valsts organizācijas ar to smagāko pārvaldību un koordinācijas vajadzībām ir īpaši pakļautas šai sadrumstalotībai, un šī dimensija dod vadībai konkrētu veidu, kā to izmērīt un aizsargāties pret to, nevis uztvert „fokusa laiku“ kā neskaidru kultūras tieksmi, ko neviens patiesībā neaizsargā.

## Galvenie principi

- **Konteksta pārslēgšanai ir reālas, izmērāmas izmaksas, ne tikai sajūta.** Pārfokusēšanās pēc pārtraukuma ierasti aizņem daudzas minūtes, nevis sekundes.
- **Sapulču slodze un pārtraukumu biežums ir izmērāmi, ne tikai anekdotiski.** Kalendāra un rīku dati var atklāt abus tieši.
- **Aizsargāts, nepārtraukts laiks ir deficīts resurss, kas apzināti jāaizstāv**, nevis tāds, kas pēc noklusējuma saglabājas, organizācijai augot.
- **Šī dimensija bieži izskaidro plaisu starp aktivitāti un sniegumu** (tēmas 3.3 un 3.4): augsta aktivitāte ar zemu sniegumu dažkārt izsekojama līdz sadrumstalotām, ar pārtraukumiem pilnām dienām.
- **Individuālas atšķirības fokusa vajadzībās ir reālas**, un šai dimensijai jāinformē komandas normas, nevis jāuzspiež stingrs, identisks grafiks visiem.

## Ieteikumi

### Mēriet sapulču slodzi un sadrumstalotību tieši no kalendāra datiem

Aprēķiniet nepārtrauktu divu stundu vai garāku bloku skaitu un ilgumu, kas pieejami inženiera tipiskajā nedēļā, izmantojot kalendāra datus. Šis vienīgais skaitlis, dažkārt saukts par **fokusa laiku** vai **darbarīka laiku** (maker time), ir tiešs, instrumentējams šīs dimensijas aizstājējs, un ir izplatīti atklāt, ka nomināli pilna laika inženierim tipiskā nedēļā, ņemot vērā sapulces, ir gandrīz nekādu šādu bloku, atklājums, kas parasti pārsteidz vadību vairāk nekā pašus inženierus.

### Izsekojiet pārtraukumu biežumu no rīku datiem, kur pieejams

Paziņojumu apjomu, ienākošo ziņu biežumu darba laikā un konteksta pārslēgšanu starp uzdevumiem ātrumu var visu tuvināt no esošajiem sadarbības rīkiem. Izmantojiet šos datus apkopojumā, komandas līmenī, ievērojot to pašu principu kā aktivitātes datiem (tēma 3.4): nekad kā individuālu novērošanas mehānismu, vienmēr kā komandas līmeņa signālu par to, vai organizācijas koordinācijas pieskaitāmās izmaksas ir pieaugušas pāri tam, kas aizsargā patiesu fokusu.

### Aizsargājiet skaidrus fokusa laika blokus kā komandas vai organizācijas normu

Efektīvākā intervence, uz ko šī dimensija norāda, ir vienkārša un lēta: noteikt konkrētus, aizsargātus laika blokus, parasti rītu vai pēcpusdienu noteiktās dienās, kuru laikā sapulces pēc noklusējuma netiek plānotas. Tas prasa organizatorisku atbalstu ārpus vienas komandas kontroles, jo sapulces bieži tiek plānotas pāri komandu robežām, bet, kur to īsteno konsekventi, tā ir viena no augstākās atdeves, zemāko izmaksu intervencēm visā šajā grāmatā.

### Korelējiet plūsmas datus ar aktivitātes un snieguma plaisu

Kad komanda uzrāda augstu aktivitāti (tēma 3.4), bet plakanu vai krītošu sniegumu (tēma 3.3), pārbaudiet plūsmas un pārtraukumu datus, pirms pieņemat, ka plaisa atspoguļo indivīda vai komandas spēju problēmu. Smagi sadrumstalots grafiks var radīt tieši šo modeli: daudz redzamas kustības, maz patiesi grūta darba pabeigts, jo grūts darbs konkrēti prasa ilgstošu fokusu, ko sadrumstalotība iznīcina.

### Respektējiet individuālās atšķirības, nevis uzspiediet vienu stingru grafiku

Ne katram inženierim vajag vai viņš vislabāk strādā ar identiskiem fokusa laika modeļiem; daži patiesi vislabāk domā īsākos uzliesmojumos, citiem vajag garus, nepārtrauktus posmus. Izmantojiet šīs dimensijas datus, lai informētu komandas līmeņa normas un noklusējumus, aizsargātus blokus, kas ir atteikšanās, nevis obligāti, nevis vienu ieviestu grafiku, kas pieņem vienādas vajadzības visiem.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav fokusa laika aizsardzības | Maksimāla plānošanas elastība sapulcēm | Sadrumstalotas dienas samazina kapacitāti patiesi grūtam darbam |
| Komandas līmeņa aizsargāti fokusa bloki | Zemas izmaksas, augsta atdeve, tieši aizstāv dziļo darbu | Prasa koordinācijas atbalstu ārpus vienas komandas |
| Organizācijas mēroga bezsapulču periodi | Spēcīgākā aizsardzība, grūtāk erodējama | Prasa plašu organizatorisku apņemšanos un var šķist stingri lomām, kam vajag vairāk koordinācijas |
| Individuāla izvēles fokusa plānošana | Respektē individuālās darba stila atšķirības | Vājāka noklusējuma aizsardzība; viegli erodējama zem plānošanas spiediena |

Galvenā spriedze ir **koordinācijas vajadzība pret fokusa aizsardzību**. Lielām organizācijām patiesi vajag sapulces un starpkomandu koordināciju, lai funkcionētu, un šī vajadzība tieši velk pret nepārtraukto laiku, ko prasa dziļš inženierijas darbs. Atrisiniet spriedzi, nevis likvidējot koordināciju, bet padarot fokusa laiku par skaidru, aizsargātu noklusējumu, nevis jebkuru laiku, kas paliek pēc tam, kad katrs sapulces pieprasījums ir apmierināts, uztverot fokusa aizsardzību kā resursu, kas jāaizstāv apzināti, nevis atlikumu.

## Jautājumi apspriešanai ar komandu

1. **Cik nepārtrauktu divu stundu bloku patiesībā ir tipiskam inženierim mūsu komandā nedēļā, mērot no reāliem kalendāra datiem?** Lielākā daļa komandu nekad to nav pārbaudījušas tieši, un atbilde, kad tā izmērīta, parasti ir zemāka, nekā kāds būtu minējis tikai no iespaida.

2. **Vai esam kādreiz redzējuši plaisu starp aktivitāti un sniegumu, ko plūsmas dati varētu izskaidrot?** Paskatieties uz periodu, kad komanda šķita aizņemta, bet nepietiekami piegādāja patiesi grūtu darbu, un pārbaudiet, vai sapulču slodze vai sadrumstalotība varētu izskaidrot plaisu.

3. **Ko vajadzētu, lai izveidotu aizsargātu, bezsapulču fokusa bloku mūsu komandai un kas tam šodien stāv ceļā?** Nosauciet konkrēto šķērsli, starpkomandu plānošanas ieradumus, vadības gaidas par pastāvīgu pieejamību, un apspriediet, vai tas patiesībā ir tik fiksēts, kā šķiet.

4. **Vai mēs respektējam individuālas atšķirības fokusa vajadzībās vai mūsu pašreizējais grafiks pieņem, ka visi strādā vienādi?** Pajautājiet komandas locekļiem tieši, kā viņi faktiski vēlas strukturēt fokusētu darbu, nevis pieņemiet vienam izmēram der visiem modeli.

5. **Kā mūsu sapulču slodze ir mainījusies pēdējā gada laikā un vai kāds pamanīja tendenci pirms šīs diskusijas?** Sadrumstalotība bieži ielīst pakāpeniski, pa vienai saprātīgi šķietamai atkārtotai sapulcei, un reti ir viena apzināta lēmuma rezultāts.

6. **Ja mēs organizācijas mērogā aizsargātu divas pilnas pēcpusdienas nedēļā dziļajam darbam, kam mums būtu jāsaka nē un vai tas būtu tā vērts?** Šis konkrētais kompromisa jautājums izved koordinācijas pret fokusa spriedzi atklātībā, nevis atstāj to kā abstraktu tieksmi.

## Nozaru skatījums

**Jaunuzņēmums.** Sapulču slodze parasti ir dabiski zema ar nelielu komandu, un risks tā vietā ir konteksta pārslēgšana, ko virza daudzu lomu vienlaicīga pildīšana, nevis konkrēti plānotas sapulces. Aizsargājiet fokusa laiku apzināti pat mazā mērogā, jo ieradumu ir vieglāk izveidot agri nekā vēlāk pielāgot.

**Mazs uzņēmums.** Vienkārša, neformāla norma, piemēram, nekādu iekšējo sapulču pirms pusdienlaika, var aptvert lielāko daļu šīs dimensijas ieguvuma bez kalendāra analītikas rīku nepieciešamības. Disciplīna šajā mērogā ir svarīgāka par mērījumu.

**Liels uzņēmums.** Sapulču slodze un starpkomandu koordinācijas pieskaitāmās izmaksas šeit mērogojas slikti, un sadrumstalotība bieži ielīst caur daudzām atsevišķi saprātīgām atkārtotām sapulcēm, ko neviens nav apskatījis apkopojumā. Mēriet fokusa laika pieejamību tieši, izmantojot kalendāra datus pa visu organizāciju, un uztveriet aizsargātus fokusa blokus kā organizācijas mēroga politiku, nevis komandu pa komandām izvēli, ko pārspēj starpkomandu plānošanas ieradumi.

**Valsts sektors.** Smagas pārvaldības un koordinācijas prasības, kas ir izplatītas valsts sektora organizācijās, padara šo dimensiju īpaši svarīgu aizsargāt apzināti, jo dabiskais vilciens uz vairāk procesa un vairāk pārskatīšanas sapulču ir spēcīgs. Ietveriet fokusa laika aizsardzību skaidri kā produktivitātes ieguldījumu, pamatojot ieinteresētajām pusēm, kas var uztvert sapulču samazināšanu kā uzraudzības samazināšanu, nevis patiesas inženierijas kapacitātes aizsardzību.

## Piemēri

**Uzņēmums.** Finanšu tehnoloģiju uzņēmuma inženierijas vadība pamanīja noturīgu plaisu starp apņemšanās aktivitāti un komandas spēju piegādāt patiesi sarežģītas funkcijas laikā. Kalendāra analīze atklāja, ka mediānajam inženierim nedēļā bija pieejamas mazāk nekā trīs stundas nepārtrauktu divu stundu bloku, sadrumstalotas pa atkārtotu statusa sapulču grafiku, no kurām daudzas bija pievienotas pakāpeniski divu gadu laikā bez neviena atsevišķa lēmuma pievienot tik daudz kopējās sapulču slodzes. Uzņēmums ieviesa divas obligātas, organizācijas mēroga bezsapulču pēcpusdienas nedēļā, un turpmākā aptauja un piegādes metriku pārskats sešus mēnešus vēlāk parādīja gan uzlabotus apmierinātības rādītājus, gan izmērāmu cikla laika (tēma 2.6) samazinājumu tieši sarežģītām, daudzdienu funkcijām.

**Valsts sektors.** Federālās aģentūras inženierijas komanda, strādājot zem smagām pārvaldības prasībām, atklāja, ka inženieri pavadīja gandrīz 40% sava darba laika statusa un atbilstības pārskatīšanas sapulcēs, balstoties uz kalendāra auditu, kas veikts pēc tam, kad vairāki inženieri izteica bažas izejas intervijās. Nevis likvidējot pārvaldības prasības, kas kalpoja patiesiem uzraudzības mērķiem, komanda konsolidēja liekās statusa sapulces vienā iknedēļas pārskatā un pārvietoja ikdienas atbilstības pārbaudes uz asinhronu dokumentācijas pārskatīšanu tiešu sapulču vietā, samazinot sapulču slodzi gandrīz uz pusi, vienlaikus saglabājot pamatā esošo uzraudzības funkciju, un turpmākie aptaujas dati parādīja nozīmīgu uzlabojumu ziņotajā fokusa laikā.

## Biznesa pamatojums: motivācija, ROI un TCO

Fokusa laika aizsardzības atdeve ir nesamērīga ar tās izmaksām: finanšu tehnoloģiju piemērs iepriekš parāda izmērāmu piegādes uzlabojumu no izmaiņas, kas maksāja neko papildus plānošanas disciplīnai, divas bezsapulču pēcpusdienas nedēļā. Tā kā dziļais, sarežģītais darbs ir atkarīgs konkrēti no ilgstošas, nepārtrauktas uzmanības, pat pieticīgs patiesa fokusa laika pieejamības pieaugums var radīt nesamērīgi lielu uzlabojumu organizācijas kapacitātē tās grūtākajam, augstākās vērtības darbam.

Kopējās īpašumtiesību izmaksas gandrīz pilnībā ir organizatoriska disciplīna, nevis rīku ieguldījums: kalendāra dati parasti jau ir pieejami, un pati intervence, konkrētu bloku aizsargāšana, maksā neko to īstenošanai papildus gatavībai atteikties plānot sapulces to laikā. Galvenās pastāvīgās izmaksas ir aizsargātā laika aizstāvēšana pret pakāpenisku eroziju, kad neizbēgami rodas jaunas koordinācijas vajadzības.

## Antimodeļi un lamatas

- **Sadrumstalotu dienu uztveršana kā neizbēgamas mēroga izmaksas:** tā saasinās pakāpeniski un reti ir viena apzināta lēmuma rezultāts, kas atvieglo atstāt to neatrisinātu.
- **Augstas aktivitātes sajaukšana ar augstu sniegumu, nepārbaudot plūsmas datus:** sadrumstalots grafiks var radīt tieši šo maldinošo modeli.
- **Viena, stingra fokusa laika grafika uzspiešana visiem:** ignorē patiesās individuālās atšķirības tajā, kā cilvēki vislabāk strādā.
- **Pārtraukumu vai paziņojumu datu izmantošana kā individuāla novērošana:** atkārto tieši to ļaunprātīgas izmantošanas risku, pret ko tēma 3.4 brīdina attiecībā uz aktivitātes datiem.
- **Aizsargātā fokusa laika pakāpeniska erozija caur izņēmumiem:** tas pats erozijas risks, pret ko tēma 2.5 brīdina attiecībā uz WIP ierobežojumiem, piemērots fokusa laika aizsardzībai.
- **Pārvaldības vai koordinācijas prasību pievienošana, nekad nemērot to kumulatīvās sapulču slodzes izmaksas:** sadrumstalotība ielīst pa vienam saprātīgi šķietamam papildinājumam.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Fokusa laiks un pārtraukumu izmaksas netiek mērītas vai aizsargātas; sapulču slodze aug, un neviens neizseko tās kumulatīvo ietekmi.
- **2. līmenis, Attīstība:** Pastāv zināma neformāla izpratne par sadrumstalotību, bet kalendāra dati netiek analizēti un aizsargāts laiks netiek formāli noteikts.
- **3. līmenis, Standartizācija:** Fokusa laika pieejamība tiek mērīta no kalendāra datiem, un aizsargāti, bezsapulču bloki ir noteikti kā komandas vai organizācijas norma.
- **4. līmenis, Pārvaldība:** Plūsmas dati tiek aktīvi korelēti ar aktivitātes un snieguma plaisām, lai diagnosticētu sadrumstalotības izraisītu nepietiekamu sniegumu, un aizsargātais laiks tiek uzraudzīts attiecībā uz eroziju.
- **5. līmenis, Orķestrēšana:** Organizācija uztver fokusa laika aizsardzību kā pirmās šķiras produktivitātes ieguldījumu, var norādīt uz konkrētiem piegādes un apmierinātības uzlabojumiem, kas izsekojami līdz tam, un aizstāv to proaktīvi pret pakāpenisko, pieaugošo spiedienu, kas citādi to erodētu.

## Idejas diskusijai

1. Cik patiesi nepārtrauktu stundu katram no mums bija pagājušajā nedēļā?
2. Vai mūsu sapulču slodze ir augusi pakāpeniski, neviens to apzināti nelemjot?
3. Kur nesena aktivitātes un snieguma plaisa patiesībā varētu būt plūsmas problēma?
4. Kuru vienu atkārtotu sapulci mēs pārtrauktu vispirms, ja mums lūgtu samazināt sadrumstalotību?
5. Cik mums patiesībā maksātu divu aizsargātu, bezsapulču pēcpusdienu nedēļā izveide?

## Galvenie secinājumi

- Efektivitāte un plūsma mēra **berzes neesamību** un spēju uzturēt **nepārtrauktu, fokusētu darbu**, no kā programmatūras inženierija ir neparasti ļoti atkarīga.
- **Konteksta pārslēgšanai ir reālas, izmērāmas izmaksas**, bieži daudzas minūtes, lai pārfokusētos, nevis sekundes.
- Mēriet **fokusa laika pieejamību tieši no kalendāra datiem**; rezultāts parasti pārsteidz vadību.
- Šī dimensija bieži **izskaidro plaisu starp aktivitāti un sniegumu**, ko citādi nepareizi diagnosticētu.
- **Aizsargāti fokusa laika bloki** ir zemu izmaksu, augstas atdeves intervence, bet tie prasa apzinātu aizstāvību pret pakāpenisku eroziju.

## Avoti un papildu literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck un Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Deep Work: Rules for Focused Success in a Distracted World*, Cal Newport (konteksta pārslēgšanas izmaksas un aizsargāta fokusa laika vērtība).
- *Peopleware: Productive Projects and Teams*, Tom DeMarco un Timothy Lister (pārtraukumu izmaksas un vides dizains, kas aizsargā fokusu).
- Mark, Gloria, Daniela Gudith un Ulrich Klocke, "The Cost of Interrupted Work: More Speed and Stress" (2008): empīriski pētījumi par atkopšanās laiku pēc pārtraukumiem.
