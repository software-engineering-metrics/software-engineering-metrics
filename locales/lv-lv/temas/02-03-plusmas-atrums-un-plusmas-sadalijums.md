# 2.3 Plūsmas ātrums un plūsmas sadalījums

## Pārskats un motivācija

**Plūsmas ātrums** ir noteiktā periodā pabeigto plūsmas elementu (tēma 2.2) skaits, Flow Framework [caurlaidības](https://en.wikipedia.org/wiki/Throughput) mērs. **Plūsmas sadalījums** ir katra plūsmas elementa veida, funkcijas, defekti, risks un parāds, proporcija starp tajā pašā periodā pabeigtajiem elementiem. Abas metrikas ir paredzētas lasīšanai kopā: ātrums vien atbild uz „cik daudz mēs piegādājām“, un sadalījums vien atbild uz „kāda veida darbs tas bija“, bet neviens jautājums nenozīmē daudz bez otra. Komanda var palielināt savu ātrumu, kamēr tās sadalījums kluši novirzās no funkcijām uz defektu pārstrādi, kas ātruma diagrammā izskatās pēc paātrinājuma un patiesībā ir kvalitātes pasliktināšanās simptoms.

Šis pāris ir tā pati disciplīna, ko tēma 1.2 prasa katrai šīs grāmatas metriku saimei: nekad nezīņojiet ātruma skaitli bez aizsargbarjeras, kas parāda, ko šis ātrums maksāja. Plūsmas ātrums ir šīs daļas tiešākais caurlaidības metrikas vispārinājums, pēc gara tuvāks izvietošanas biežumam (tēma 2.10) nekā jebkuram citam atsevišķam skaitlim šajā grāmatā, bet elementu veidu apzinošs tādā veidā, kā izvietošanas biežums nekad nebija. Izvietošanas biežums pasaka, cik bieži kods sasniedz produkciju; plūsmas ātrums, savienots pārī ar sadalījumu, pasaka, cik bieži vērtība sasniedz produkciju un kāda veida vērtība tā ir.

Lielām komandām, kas vada daudzas vienlaicīgas vērtības plūsmas, šis pāris atklāj modeli, ko viens caurlaidības skaitlis pilnībā slēpj: vērtības plūsmu, kuras ātrums izskatās veselīgs, kamēr tās sadalījums kluši novirzījies uz gandrīz tīru funkciju darbu, kluši badinot parāda un riska kapacitāti, par ko tēma 2.2 brīdināja, ka tai nepieciešama apzināta aizsardzība. Uzņēmumu organizācijām, kas salīdzina caurlaidību starp produktu līnijām, un valsts aģentūrām, kas ziņo par piegādes izvadi uzraudzības iestādēm, vajadzīgs šis pāris, lai nesajauktu neapstrādātu izvadi ar patiesu, ilgtspējīgu progresu.

## Galvenie principi

- **Ātrums bez sadalījuma slēpj to, kas faktiski tika piegādāts.** Pieaugošs elementu skaits neko nesaka par to, vai šis skaits ir veselīgs, manipulēts vai kluši sasvērts uz vieglāko pieejamo darbu.
- **Sadalījums bez ātruma slēpj mērogu.** Veselīgi izskatošs procentuālais sadalījums maz nozīmē, ja jūs arī nezināt, cik daudz kopējā darba tas pārstāv.
- **Abas metrikas jāziņo kopā, vienmēr.** Tā ir tieša tēmas 1.2 aizsargbarjeru savienošanas principa piemērošana īpaši plūsmas datiem.
- **Ātrums ir pakļauts tai pašai aizvietošanas manipulācijai kā jebkura elementu skaita metrika.** Grūta darba sadalīšana daudzos mazos, viegli izpildāmos elementos uzpūš skaitu, nepiegādājot proporcionāli vairāk vērtības.
- **Veselīgs sadalījums ir atkarīgs no konteksta, nevis fiksēts mērķis.** Tēma 2.2 to aptver padziļināti; ātrums un sadalījums vienmēr jāinterpretē pret mērķi, ko nosaka konteksts.

## Ieteikumi

### Ziņojiet plūsmas ātrumu kā tendences līniju, nekad kā viena perioda skaitli

Viena perioda elementu skaits ir trokšņains un viegli nepareizi nolasāms. Attēlojiet plūsmas ātrumu pa vairākiem secīgiem periodiem un skatieties uz tendenci, nevis uz jebkuru vienu datu punktu, tā pati disciplīna, ko tēma 1.6 iesaka jebkurai laika rindas metrikai, kas pakļauta dabiskām svārstībām.

### Nekad neuzrādiet plūsmas ātrumu bez tā sadalījuma līdzās

Uztveriet to kā stingru noteikumu jebkuram informācijas panelim vai ziņojumam, nevis kā vēlamu papildinājumu. Ātruma diagramma, kas parādīta viena, aicina tieši uz to nepareizo nolasījumu, ar ko šī tēma sākas: pieaugoša caurlaidība, kas patiesībā ir pieaugoša pārstrādes vai viegla funkciju darba daļa, kas izspiež parāda un riska kapacitāti. Ievietojiet abus vienā skatā, vienmēr.

### Svariet ātrumu pēc izmēra vai sarežģītības, kad elementu izmēri ļoti atšķiras

Neapstrādāts elementu skaits uztver vienas rindas konfigurācijas izmaiņu un vairāku nedēļu arhitektūras migrāciju kā līdzvērtīgus, kas aicina uz to pašu aizvietošanas manipulāciju, ko šī grāmata jau nosaukusi izvietošanas biežumam (tēma 2.10): grūta darba sadalīšana daudzos mazos elementos uzpūš skaitu, nepiegādājot proporcionāli vairāk. Kur elementu izmēri ļoti atšķiras, svariet ātrumu pēc aptuvena izmēra vai sarežģītības novērtējuma vai sekojiet vidējam elementa izmēram līdzās neapstrādātajam skaitam, lai sarūkošs vidējais izmērs blakus augošam skaitam būtu redzams, nevis slēpts.

### Vērojiet plūsmas sadalījuma novirzi, ne tikai tā pašreizējo momentuzņēmumu

Noderīgākais signāls plūsmas sadalījumā reti ir šī perioda precīzie procenti; tas ir izmaiņu virziens pa vairākiem periodiem. Stabila novirze, funkcijas aug, kamēr parāds un risks kluši sarūk, ir vērts pacelt ar ieinteresētajām pusēm krietni pirms tā kļūst par to kvalitātes vai drošības problēmu, par ko tēma 2.2 brīdina, ka tā neredzami uzkrājas zem funkciju fabrikas modeļa.

### Salīdziniet plūsmas ātrumu starp vērtības plūsmām tikai ar patiesu rūpību

Divas vērtības plūsmas ar atšķirīgu elementu granularitāti, atšķirīgiem komandu izmēriem vai atšķirīgām produkta fāzēm nav tieši salīdzināmas pēc neapstrādāta ātruma vien, tā pati taisnīguma problēma, ko tēma 2.10 nosauc izvietošanas biežumam starp komandām. Izmantojiet ātrumu vispirms vērtības plūsmas pašas tendencei un mēģiniet starpplūsmu salīdzināšanu tikai pēc patiesi salīdzināmu elementu definīciju un granularitātes apstiprināšanas.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Tikai neapstrādāts elementu skaita ātrums | Vienkārši aprēķināt un izskaidrot | Pakļauts aizvietošanas manipulācijai; slēpj, kāda veida vērtība tika piegādāta |
| Ātrums, savienots pārī ar sadalījumu | Parāda gan mērogu, gan vērtības sastāvu kopā | Prasa disciplinētu plūsmas elementu klasifikāciju (tēma 2.2), lai būtu jēgpilns |
| Pēc izmēra svērts ātrums | Pretojas aizvietošanas manipulācijai no elementu izmēra sadalīšanas | Prasa konsekventu, saskaņotu izmēra noteikšanas metodi visā komandā |
| Starpplūsmu ātruma salīdzināšana | Noderīga portfeļa līmeņa ieguldījumu lēmumiem | Viegli netaisnīga, ja netiek apstiprinātas patiesi salīdzināmas elementu definīcijas |

Galvenā spriedze ir **vienkāršība pret pretestību manipulācijai**. Neapstrādāts elementu skaits ir vieglāk aprēķināms un izskaidrojams skaitlis, bet tas ir arī vieglāk uzpūšams, sadalot grūtu darbu daudzos mazos gabalos. Atrisiniet spriedzi, saglabājot primāro metriku vienkāršu, neapstrādātu ātrumu, savienotu pārī ar sadalījumu, un rezervējot izmēra svēršanu vērtības plūsmām, kur elementu izmēri ir zināmi kā pietiekami atšķirīgi, lai vienkāršais skaits būtu kļuvis aktīvi maldinošs.

## Jautājumi apspriešanai ar komandu

1. **Kad mēs ziņojam plūsmas ātrumu, vai plūsmas sadalījums vienmēr tiek parādīts līdzās, vai ātrums dažkārt stāv viens?** Ātruma skaitlis bez sadalījuma ir nepilnīga aina pēc šīs tēmas pašas galvenā principa. Pārbaudiet savus faktiskos informācijas paneļus un ziņojumus šai plaisai.

2. **Vai mūsu vidējais elementa izmērs ir mainījies līdzās pieaugošam ātrumam un vai mēs to zinātu?** Sarūkošs vidējais izmērs blakus augošam skaitam ir tieši plūsmas elementiem piemērotas aizvietošanas manipulācijas paraksts. Izvelciet faktiskos datus, nevis pieņemiet, ka modelis nav klāt.

3. **Vai esam kādreiz salīdzinājuši savu ātrumu ar citas komandas, neapstiprinot, ka mūsu elementu definīcijas un granularitāte patiesībā sakrīt?** Netaisnīgs salīdzinājums šeit var spiest komandu uz paša skaitļu manipulēšanu tikai, lai izskatītos salīdzināma, atkārtojot to pašu risku, ko šī grāmata jau nosaukusi izvietošanas biežumam.

4. **Vai mūsu plūsmas sadalījums pēdējos periodos ir novirzījies vienā virzienā un vai kāds to izlēma apzināti?** Lēnu novirzi ir viegli palaist garām periodu pa periodam. Attēlojiet vairākus periodus kopā un godīgi meklējiet tendenci, pirms pieņemat, ka pašreizējais sadalījums ir stabils.

5. **Ja kāds gribētu uzpūst mūsu plūsmas ātrumu, nedarot vairāk reāla darba, kāds ir vieglākais veids, kā viņš to varētu izdarīt, un vai mūsu pašreizējā ziņošana to pamanītu?** Izejiet cauri konkrētai grūtu elementu sadalīšanas vieglos mehānikai un apspriediet, vai jūsu informācijas panelis šo modeli patiešām atklātu.

6. **Vai mūsu ātruma un sadalījuma skaitļi jebkad sasniedz biznesa ieinteresētās puses kopā, vai augšup ceļo tikai ātruma virsraksts?** Savienošanas pārī princips aizsargā pret nepareizu nolasīšanu tikai tad, ja abas puses patiešām redz cilvēki, kas pieņem lēmumus no datiem.

## Nozaru skatījums

**Jaunuzņēmums.** Plūsmas ātrumu parasti ir viegli izsekot neformāli šajā mērogā, jo visa komanda jau intuitīvi izjūt caurlaidību. Noderīgā disciplīna ir savienot to pārī ar sadalījumu pat neformāli, lai dibinātājs nesajauktu augošu biļešu slēgšanas skaitu ar patiesu funkciju progresu, kad skaitā patiesībā dominē agrīnās stadijas kļūdu labošana.

**Mazs uzņēmums.** Izsekojiet ātrumu un sadalījumu kopā no jebkura vieglā rīka, ko jau lietojat plūsmas elementu klasifikācijai (tēma 2.2); šajā mērogā speciāla analītikas platforma nav vajadzīga. Ieradums vienmēr skatīt tos blakus ir svarīgāks par jebkādu rīku sarežģītību.

**Liels uzņēmums.** Starpplūsmu ātruma salīdzināšana šajā mērogā ir kārdinoša portfeļa līmeņa prioritizācijai, un tā ir arī vieta, kur taisnīguma risks ir vislielākais, jo dažādām produktu līnijām likumīgi ir ļoti atšķirīga elementu granularitāte. Ieguldiet salīdzināmu definīciju apstiprināšanā, pirms izmantojat ātruma salīdzinājumus, lai pamatotu ieguldījumu lēmumus starp komandām.

**Valsts sektors.** Plūsmas ātrums, savienots pārī ar sadalījumu, dod valsts sektora tehnoloģiju vadītājam daudz spēcīgāku pierādījumu bāzi piegādes izvades ziņošanai uzraudzības iestādēm nekā neapstrādāta caurlaidība vien, jo tas var parādīt ne tikai, cik daudz tika piegādāts, bet ka sastāvs atspoguļo apzinātu, aizstāvamu sadali starp jaunu funkcionalitāti, defektu novēršanu un riska pārvaldību.

## Piemēri

**Uzņēmums.** Programmatūras pārdevēja platformas komanda trīs secīgus ceturkšņus ziņoja par stabili augošu plūsmas ātrumu, tendenci, ko vadība svinēja kā paātrinātu piegādi. Tuvāks skatiens uz plūsmas sadalījumu, kas pieprasīts tikai pēc klienta eskalācijas par atkārtotām kļūdām, atklāja, ka „funkciju“ daļa šajā augošajā ātrumā faktiski bija kritusies no 70% uz 45% tajā pašā periodā, ar defektu labojumu elementiem aizpildot plaisu. Komanda bija piegādājusi vairāk elementu, bet sarūkoša to daļa bija jauna vērtība; pārējais bija pārstrāde, ko tikai ātruma diagramma bija pilnībā aizsegusi.

**Valsts sektors.** Valsts statistikas aģentūras datu platformas komanda izsekoja plūsmas ātrumu kā savu primāro piegādes metriku ikgadējam ziņojumam savai uzraudzības padomei. Kad padomes loceklis jautāja, kādu proporciju šajā ātrumā pārstāv jauna publiski redzama spēja, komanda atklāja, ka nekad nebija sadalījusi skaitli pēc plūsmas elementa veida un nevarēja atbildēt tieši. Aģentūra pēc tam pieņēma pāra ātruma un sadalījuma ziņošanu, kas atklāja, ka riska un atbilstības darbs, ko veicināja jauns datu aizsardzības noteikums, likumīgi bija patērējis pieaugošu kapacitātes daļu, aizstāvama sadale, ko padome pieņēma viegli, tiklīdz tā tika parādīta skaidri, nevis atstāta netieši neizskaidrotā ātruma kritumā.

## Biznesa pamatojums: motivācija, ROI un TCO

Ātruma savienošanas pārī ar sadalījumu atdeve ir godīgāks, aizstāvamāks piegādes izvades atspoguļojums nekā abi skaitļi atsevišķi. Programmatūras pārdevēja piemērs iepriekš, atklājot, ka augošs ātrums patiesībā atspoguļoja krītošu funkciju izvadi, ir tieši tāda veida nepareiza nolasījuma, ko šis pāris novērš, un šī modeļa agra pieķeršana ir daudz lētāka nekā tā atklāšana tikai pēc tam, kad klientiem redzama kvalitātes problēma piespiež jautājumu.

Kopējās īpašumtiesību izmaksas ir minimālas, tiklīdz plūsmas elementu klasifikācija (tēma 2.2) jau ir ieviesta: sadalījums ir vienkārša jau klasificētu elementu agregācija, un abu metriku kopā rādīšanas disciplīna ir ziņošanas konvencija, nevis tehnisks ieguldījums. Lielākā daļa šīs tēmas ieteikumu izmaksu jau tika samaksāta, kad organizācija pirmajā vietā pieņēma godīgu plūsmas elementu klasifikāciju.

## Antimodeļi un lamatas

- **Plūsmas ātruma ziņošana bez sadalījuma:** manipulācijas vektors šīs tēmas sirdī. Komanda zem piegādes spiediena var palielināt elementu skaitu, dodot priekšroku maziem, viegliem funkciju darbiem un izvairoties no grūtākiem parāda, riska vai defektu elementiem, vai sadalot lielus elementus daudzos mazos, un ātruma diagramma, kas parādīta viena, tiks nolasīta kā paātrinājums, nevis kā faktiskā nobīde tajā, kas tiek piegādāts. Aizsargbarjera ir tā pati savienošanas pārī disciplīna, ko tēma 1.2 prasa visā šajā grāmatā: nekad nerādiet ātrumu bez sadalījuma un periodiski pārbaudiet vidējo elementa izmēru līdzās skaitam, lai pieķertu sadalīšanu konkrēti.
- **Ātruma salīdzināšana starp vērtības plūsmām ar atšķirīgu elementu granularitāti:** rada netaisnīgu, maldinošu salīdzinājumu.
- **Viena perioda sadalījuma uztveršana kā stabila:** palaiž garām lēno, nozīmīgo novirzi, ko atklāj tikai tendences skats.
- **Atļaut tikai ātruma virsrakstam sasniegt biznesa ieinteresētās puses:** zaudē visu savienošanas pārī principa aizsargājošo vērtību.
- **Vidējā elementa izmēra ignorēšana, svinot augošu ātrumu:** palaiž garām aizvietošanas manipulācijas specifisko parakstu.
- **Ātruma mērķa noteikšana bez atsauces uz sadalījumu:** aicina tieši uz to manipulāciju, par kuru šī tēma brīdina ar nosaukumu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Plūsmas ātrums, ja tiek izsekots, tiek ziņots atsevišķi bez sadalījuma datiem, un neviens nav pārbaudījis aizvietošanas manipulāciju.
- **2. līmenis, Attīstība:** Dažas komandas izseko sadalījumu, bet tas nav konsekventi savienots pārī ar ātrumu ziņošanā vai pārskatīts kā tendence.
- **3. līmenis, Standartizācija:** Ātrums un sadalījums vienmēr tiek ziņoti kopā, skatīti kā tendences, ar vidējo elementa izmēru, ko uzrauga, lai pieķertu aizvietošanas manipulāciju.
- **4. līmenis, Pārvaldība:** Sadalījuma novirze tiek proaktīvi izmeklēta, pirms tā kļūst par kvalitātes vai drošības problēmu, un starpplūsmu ātruma salīdzinājumi tiek veikti tikai pēc patiesi salīdzināmu elementu definīciju apstiprināšanas.
- **5. līmenis, Orķestrēšana:** Ātrums un sadalījums tieši informē portfeļa līmeņa ieguldījumu lēmumus, un organizācija var norādīt uz konkrētiem gadījumiem, kad sadalījuma novirze tika pieķerta un koriģēta, pirms tā izraisīja redzamu kļūmi.

## Idejas diskusijai

1. Vai mūsu plūsmas ātruma ziņošana vienmēr ietver sadalījumu, vai esam kādreiz parādījuši vienu bez otra?
2. Vai mūsu vidējais plūsmas elementa izmērs nesen ir mainījies līdzās ātruma izmaiņām?
3. Vai mēs zinātu, ja mūsu plūsmas sadalījums pēdējos ceturkšņos stabili novirzītos?
4. Kas būtu vajadzīgs, lai kāds uzpūstu mūsu ātrumu, nepiegādājot vairāk reālas vērtības, un vai mēs to pamanītu?

## Galvenie secinājumi

- **Plūsmas ātrums** mēra caurlaidību; **plūsmas sadalījums** mēra, kāda veida darbu šī caurlaidība pārstāv. Ziņojiet tos kopā, vienmēr.
- Šis pāris ir tieša tēmas 1.2 **aizsargbarjeras principa** piemērošana: nekad nerādiet ātruma skaitli bez konteksta par to, ko tas maksāja.
- Tēmas galvenais manipulācijas vektors ir **ātruma ziņošana vienam**, kas var slēpt nobīdi uz vieglu funkciju darbu vai elementu sadalīšanu, kas uzpūš skaitu, nepiegādājot proporcionālu vērtību.
- **Sadalījuma novirze** ir visredzamākā kā tendence pa vairākiem periodiem, nevis kāda viena perioda momentuzņēmumā.
- **Starpplūsmu ātruma salīdzinājumiem** vajadzīgas patiesi salīdzināmas elementu definīcijas, lai tie būtu taisnīgi; bez tā tie maldina vairāk, nekā informē.

## Avoti un papildu literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
