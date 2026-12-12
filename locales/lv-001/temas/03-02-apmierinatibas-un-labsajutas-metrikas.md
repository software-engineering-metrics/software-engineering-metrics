# 3.2 Apmierinātības un labsajūtas metrikas

## Pārskats un motivācija

**Apmierinātība un labsajūta**, burts S SPACE ietvarā (tēma 3.1), ir dimensija, ko neviena sistēmas telemetrija nevar tieši novērot. Vai inženieris savu darbu uzskata par jēgpilnu, vai viņš jūtas atbalstīts no savas komandas, vai viņš virzās uz izdegšanu, nekas no tā neatstāj pēdas versiju kontroles žurnālā vai CI cauruļvadā. Tas ir jājautā. Šī tēma ir par labu jautāšanu: tāda mērījuma veidošanu, kas rada uzticamu signālu par patiesi subjektīvu, patiesi svarīgu stāvokli, nevis skaitli, kas izskatās precīzs, mērot gandrīz neko reālu.

Šī dimensija ir svarīga, jo tā ir vadošais rādītājs izmaksām, kas parādās citur, daudz vēlāk un daudz dārgāk. Krītoša apmierinātība prognozē aiztecināšanu agrāk nekā izejas intervija. Pieaugošs izdegšanas risks prognozē kvalitātes sabrukumu agrāk nekā defektu līmenis to parāda. Organizācija, kas vēro tikai piegādes un aktivitātes metrikas, uzzina par labsajūtas problēmu tikai tad, kad tā jau ir kļuvusi par aiziešanu, incidentu vai kluso, ilgstošo izvades kritumu, ko diagnosticēt prasa mēnešus. Apmierinātības un labsajūtas mērīšana tieši ir tas, kas organizācijai nopērk izpildes laiku, lai rīkotos, pirms tas notiek.

Lielām komandām šī dimensija ir arī vieta, kur diagnostikas un vērtējošā atšķirība no tēmas 1.1 ir vissmagāk svarīga. Apmierinātības dati, kas izmantoti, lai izprastu un uzlabotu komandas apstākļus, ir vērtīgi un zema riska. Tie paši dati, kas izmantoti, lai klasificētu komandas vai, vēl ļaunāk, indivīdus vienu pret otru, gandrīz uzreiz sabojā aptaujas instrumentu, jo cilvēki pārstāj atbildēt godīgi brīdī, kad viņi aizdomājas, ka atbilde tiks izmantota pret viņiem vai viņu komandu. Uzņēmumu un valsts organizācijas ar to formālajiem snieguma pārskatīšanas cikliem ir īpaši pakļautas šai novirzei un tām tā skaidri jāaizsargājas.

## Galvenie principi

- **Apmierinātību un labsajūtu nevar novērot no sistēmas telemetrijas.** Šī dimensija ir jājautā apzināti un labi.
- **Anonimitāte nav izvēles.** Jebkāda uztverta saikne starp godīgu atbildi un personīgām sekām iznīcina signālu.
- **Šī dimensija ir vadošais, nevis kavējošais rādītājs.** Tā prognozē aiztecināšanu un kvalitātes problēmas, pirms tās parādās citur.
- **Izdegšana ir konkrēts, atpazīstams modelis, ne tikai vispārīga neapmierinātība.** Mēriet to skaidri, nevis paļaujieties uz neskaidru apmierinātības rādītāju vien.
- **Tendence ir svarīgāka par jebkuru atsevišķu rādījumu.** Viens apmierinātības rādītājs ir momentuzņēmums; tendence pa secīgām aptaujām ir patiesais signāls.

## Ieteikumi

### Izmantojiet apstiprinātus aptauju instrumentus, nevis izgudrojiet savus

Labsajūtai un izdegšanai ir izveidoti, apstiprināti mērīšanas instrumenti, īpaši [Maslach izdegšanas aptauja](https://en.wikipedia.org/wiki/Maslach_Burnout_Inventory) (Maslach Burnout Inventory), kas mēra izdegšanu trīs atzītās dimensijās: emocionālā izsīkuma, depersonalizācijas vai ciniskuma un samazinātas personīgo sasniegumu izjūtas. Aizguvums no izveidota, apstiprināta instrumenta, pat īsas pielāgotas versijas, rada uzticamākus datus nekā ad hoc jautājumu kopums, kas izgudrots iekšēji, jo apstiprināti instrumenti jau ir pārbaudīti, vai tie patiešām mēra to, ko apgalvo.

### Garantējiet patiesu anonimitāti un esiet pārredzami par to, kā to izdarījāt

Norādiet skaidri un domājiet to nopietni, ka atsevišķas atbildes nevar izsekot līdz personai, īpaši mazās komandās, kur atbilžu modeļus citādi varētu secināt. Izmantojiet trešās puses aptauju rīku, ko pati organizācija nevar deanonimizēt, publicējiet apkopotus rezultātus tikai virs minimālā grupas izmēra (parasti pieci vai vairāk respondenti), lai novērstu secināšanu mazās komandās, un paziņojiet šo politiku skaidri, pirms kādam lūdzat piedalīties. Viens incidents, kurā anonimitāte tiek pārkāpta, pat nejauši, iznīcina uzticību katrai nākotnes aptaujai.

### Izsekojiet tendenci laika gaitā, nevis vienu rādījumu izolēti

Vienam apmierinātības rādītājam pašam par sevi ir ierobežota diagnostikas vērtība; krītoša tendence trīs secīgos aptauju ciklos ir daudz spēcīgāks un rīcībspējīgāks signāls. Veiciet aptauju konsekventā, mērenā ritmā, ceturkšņa ritms ir izplatīts, un vienmēr prezentējiet rezultātus līdzās vēsturiskajai tendences līnijai, nevis kā izolētu skaitli, lai gan lasītāji, gan respondenti varētu kalibrēties pret patiesām izmaiņām, nevis vienreizēju troksni.

### Atšķiriet vispārīgu apmierinātību no konkrēta izdegšanas riska

Vispārīgs apmierinātības jautājums („cik apmierināts jūs esat ar savu darbu?“) un uz izdegšanu vērsts jautājums („vai jūs jūtaties emocionāli izsmelts no sava darba?“) mēra saistītas, bet atšķirīgas lietas, un komanda var saņemt saprātīgu vērtējumu uz pirmo, vienlaikus uzrādot reālas brīdinājuma pazīmes uz otro. Iekļaujiet abus savā aptaujas dizainā un uztveriet uz izdegšanu vērstu brīdinājuma pazīmi kā prasošu ātrāku, tiešāku turpmāko rīcību nekā vispārīgu apmierinātības kritumu.

### Savienojiet aptaujas datus ar objektīviem apstiprinošiem signāliem, piesardzīgi

Kur iespējams, apstipriniet apmierinātības tendences ar objektīviem signāliem, kas ticami attiecas uz labsajūtu: brīvprātīgās aiztecināšanas līmeni, ilgstošiem darba modeļiem ārpus darba laika vai pieaugošu neizmantotā atvaļinājuma laika īpatsvaru. Izmantojiet tos kā apstiprinājumu, nekad kā aizstājēju tiešai jautāšanai, un uzmanieties, lai šis apstiprinājums nekļūtu par novērošanas mehānismu, kas pats bojā uzticību un, ironiski, apmierinātību.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Ad hoc iekšējie aptaujas jautājumi | Ātri izveidot, pielāgoti kontekstam | Neapstiprināti; neskaidrs, vai tie patiešām mēra to, ko apgalvo |
| Apstiprināts instruments (piem., Maslach izdegšanas aptauja, pielāgota) | Pārbaudīts, salīdzināms, uzticamāks signāls | Prasa vairāk iestatīšanas un var būt jāpielāgo inženierijas kontekstam |
| Biežas īsas pulsa aptaujas | Zems respondentu nogurums, gandrīz reāllaika signāls | Mazāks dziļums uz aptauju; trokšņa risks, ja pārāk interpretē |
| Retas, dziļas aptaujas | Bagāts, detalizēts signāls | Lēnāk pieķer ātri attīstošu problēmu, piemēram, akūtu izdegšanu |

Galvenā spriedze ir **dziļums pret biežumu**. Dziļa, apstiprināta aptauja, kas veikta ik ceturksni, dod uzticamu, detalizētu ainu, bet var palaist garām ātri attīstošu problēmu starp cikliem; biežas īsas pulsa aptaujas pieķer problēmas ātrāk, bet riskē ar seklākiem, trokšņaināka datiem un respondentu nogurumu, ja tiek pārmērīgi izmantotas. Atrisiniet spriedzi, veicot dziļāku, apstiprinātu aptauju ceturkšņa ritmā kā primāro instrumentu, papildinātu ar ļoti īsu, neobligātu pulsa pārbaudi (viens vai divi jautājumi) biežāk agrīnam brīdinājumam, nelūdzot katru reizi tādu pašu iesaistes dziļumu.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs izmantojam apstiprinātu aptaujas instrumentu vai jautājumus, ko izgudrojām paši bez pierādījumiem, ka tie patiešām mēra apmierinātību vai izdegšanu?** Ja jūsu pašreizējā aptauja tika veidota ad hoc, apsveriet, vai pielāgošana no izveidota instrumenta, piemēram, Maslach izdegšanas aptaujas, radītu uzticamākus datus.

2. **Vai mēs varam godīgi garantēt anonimitāti, ieskaitot mazās komandās, kur atbilžu modeļus citādi varētu secināt?** Izejiet cauri savam faktiskajam aptauju rīkam un apkopošanas praksei un pārbaudiet, vai apņēmīgs vadītājs praksē varētu secināt indivīda atbildes, pat ja politika saka, ka viņam nevajadzētu to spēt.

3. **Vai esam kādreiz redzējuši apmierinātības datus iezīmējam aiztecināšanas pieaugumu vai kvalitātes problēmu, kas vēlāk parādījās citās metrikās?** Paskatieties atpakaļ uz savu aptauju vēsturi pret savu aiztecināšanas un incidentu datiem un redziet, vai vadošā rādītāja modelis ir redzams retrospektīvi. Ja jūs nekad neesat pārbaudījuši, tas pats par sevi ir vērts apspriest.

4. **Vai mēs savā aptaujā atšķiram vispārīgu apmierinātību no konkrēta izdegšanas riska vai paļaujamies uz vienu sajauktu jautājumu?** Komanda var izskatīties kārtībā pēc vispārīgas apmierinātības, kamēr zem tās ir reālas izdegšanas brīdinājuma pazīmes; pārbaudiet, vai jūsu pašreizējais instruments patiešām varētu pieķert šo atšķirību.

5. **Vai apmierinātības dati kādreiz ir izmantoti, pat neformāli, lai salīdzinātu vai klasificētu komandas vienu pret otru?** Šī novirze uz vērtējošu izmantošanu gandrīz uzreiz sabojā aptaujas instrumentu, jo respondenti maina savas atbildes, tiklīdz aizdomājas par konkurences sekām.

6. **Kāds ir mūsu faktiskais atbildes īpatsvars un ko mums teiktu pats krītošs atbildes īpatsvars?** Krītošs atbilžu īpatsvars pa secīgām aptaujām pats par sevi ir signāls, bieži par erodējošu uzticību procesam vai aptauju nogurumu, un ir izmeklēšanas vērts pats par sevi, nevis noraidāms kā datu vākšanas traucēklis.

## Nozaru skatījums

**Jaunuzņēmums.** Ar saujiņu cilvēku formālas anonīmas aptaujas var šķist nevajadzīgas, un tieša saruna bieži atklāj apmierinātības problēmas ātrāk nekā ceturkšņa instruments. Risks ir dibinātājs, kas sajauc sūdzību neesamību ar problēmas neesamību; ieviesiet pat vieglu, anonīmu pārbaudi, tiklīdz komanda aug pāri izmēram, kur ikviens runā katru dienu.

**Mazs uzņēmums.** Vienkāršs, bezmaksas vai lēts anonīms aptauju rīks, ko veic ik ceturksni ar īsu, pielāgotu apstiprinātu jautājumu kopumu, ir sasniedzams bez speciālas cilvēku analītikas funkcijas. Pretojieties kārdinājumam izlaist anonimitātes garantijas tāpēc, ka komanda šķiet cieši saliedēta; tieši šī tuvība padara godīgu negatīvu atsauksmi grūtāk dodamu tieši.

**Liels uzņēmums.** Aptauju infrastruktūrai šajā mērogā vajag reālus ieguldījumus: pienācīgu trešās puses rīku, minimālā grupas izmēra apkopošanas politiku un skaidru, konsekventi paziņotu politiku par nevērtējošu izmantošanu. Atdeve ir proporcionāli lielāka, jo izdegšanas tendences pieķeršana lielas darbinieku skaita organizācijā, pirms tā virza aiztecināšanu, aizsargā daudz lielāku iestādes zināšanu apjomu.

**Valsts sektors.** Saglabāšanas spiediens no valsts sektora atalgojuma ierobežojumiem padara šo dimensiju stratēģiski svarīgu, nevis neobligātu. Labsajūtas dati var tieši pamatot budžeta pieprasījumus nemonetāriem saglabāšanas ieguldījumiem (rīki, aizsargāts laiks, darba slodzes pārvaldība), ko vien kompensācijas ierobežojumi nevar risināt, ja vien pati datu vākšana ir pietiekami uzticama, lai to citētu ar pārliecību.

## Piemēri

**Uzņēmums.** Mākoņinfrastruktūras uzņēmuma platformas komanda vairāk nekā gadu guva labus rezultātus vispārīgajā apmierinātībā, kamēr uz izdegšanu vērsts jautājums, pielāgots no Maslach izdegšanas aptaujas emocionālā izsīkuma apakšskalas, parādīja stabilu kritumu četros secīgos ceturkšņos. Vadība, sākotnēji tiecoties noraidīt bažas, jo vispārīgās apmierinātības skaitlis izskatījās kārtībā, izmeklēja tālāk pēc otrā secīgā krituma ceturkšņa un atklāja, ka komanda gandrīz gadu bija uzņēmusies neilgtspējīgu dežūru slodzi (tēma 6.3) pēc darbinieku skaita iesaldēšanas. Atbilstoša dežūru personāla atjaunošana mainīja izdegšanas tendenci divu ceturkšņu laikā, krietni pirms tā bija pārvērtusies par aiztecināšanas pieaugumu, ko uzņēmuma dati parādīja kā tipisku šī modeļa tālāko sekas.

**Valsts sektors.** Štata valdības IT aģentūra, saskaroties ar hronisku grūtību konkurēt algās ar privātā sektora darba devējiem, izmantoja labsajūtas aptaujas datus konkrēti, lai izveidotu budžeta pamatojumu aizsargāta fokusa laika politikai, nevis algu pieaugumam, ko tā nevarēja nodrošināt. Aptauja parādīja pārtraukumu biežumu un sapulču slodzi, nevis kompensāciju, kā spēcīgākos nodoma aiziet prognozētājus starp respondentiem, kas norādīja, ka aktīvi meklē darbu. Rezultātā iegūtā politika, bloķējot divus nepārtrauktus pēcpusdienas blokus nedēļā fokusētam inženierijas darbam, korelēja ar izmērāmu uzlabojumu gan apmierinātības rādītājos, gan brīvprātīgajā saglabāšanā nākamā gada laikā, par daļu no izmaksām, ko būtu prasījis konkurētspējīgs algu pieaugums.

## Biznesa pamatojums: motivācija, ROI un TCO

Apmierinātības un labsajūtas tiešas mērīšanas atdeve ir agrīns brīdinājums: organizācija, kas pieķer izdegšanas tendenci veselu gadu, pirms tā pārvēršas par aiztecināšanu, var iejaukties par daļu no aizstājēja pieņemšanas darbā un ievadīšanas izmaksām, kas parasti prasa mēnešus, lai sasniegtu pilnu produktivitāti pat pēc pieņemšanas darbā. Pieredzējuša inženiera brīvprātīga aiziešana organizācijai maksā daudz vairāk nekā aptauju infrastruktūra, kas varēja sniegt brīdinājumu.

Kopējās īpašumtiesību izmaksas ietver aptauju rīkus, disciplīnu garantēt un uzturēt patiesu anonimitāti un organizatorisko apņemšanos rīkoties pēc tā, ko dati parāda, nevis vākt tos un ignorēt neērtus rezultātus. Šīs pēdējās izmaksas, gatavība rīkoties, bieži ir patiesais vājais posms, nevis pats mērījums; aptauja, kas atklāj problēmu, ko neviens nerisina, bojā uzticību instrumentam tikpat droši kā pārkāpta anonimitātes garantija.

## Antimodeļi un lamatas

- **Ad hoc, neapstiprināti aptaujas jautājumi:** rada datus ar neskaidru ticamību.
- **Vāja vai pārkāpta anonimitātes garantija:** iznīcina godīgu atbildi un uzticību instrumentam, bieži pastāvīgi.
- **Reaģēšana uz vienu rādījumu, nevis tendences izsekošana:** pārreaģē uz troksni vai palaiž garām patiesu lēnu kritumu.
- **Vispārīgas apmierinātības sajaukšana ar uz izdegšanu vērstiem jautājumiem:** var maskēt reālu brīdinājuma zīmi vidējā, kas izskatās kārtībā.
- **Apmierinātības datu izmantošana komandu klasificēšanai vai salīdzināšanai:** vērtējošā novirze, kas sabojā godīgas atbildes.
- **Datu vākšana, nekad nerīkojoties pēc neērta rezultāta:** bojā uzticību aptaujai tikpat pamatīgi kā pārkāpta anonimitātes apsolījums.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Apmierinātība un labsajūta netiek mērīta vispār vai tikai ar neformālu, nestrukturētu sarunu.
- **2. līmenis, Attīstība:** Pastāv ad hoc aptauja, bet tai trūkst apstiprināšanas, konsekventa ritma vai spēcīgas anonimitātes garantijas.
- **3. līmenis, Standartizācija:** Apstiprināts vai pielāgots aptaujas instruments tiek veikts konsekventā ritmā ar spēcīgu, paziņotu anonimitātes garantiju visā organizācijā.
- **4. līmenis, Pārvaldība:** Tendences tiek aktīvi izsekotas pa secīgiem cikliem, uz izdegšanu vērsti signāli tiek atšķirti no vispārīgas apmierinātības, un organizācijai ir dokumentēts process rīcībai uz brīdinājuma pazīmēm.
- **5. līmenis, Orķestrēšana:** Labsajūtas dati tieši informē darbaspēka plānošanu un saglabāšanas ieguldījumus, piesardzīgi apstiprināti ar objektīviem signāliem, un organizācija var norādīt uz konkrētām intervencēm, kas mainīja izmērītu kritumu, pirms tas kļuva par aiztecināšanu vai kvalitātes problēmu.

## Idejas diskusijai

1. Vai mūsu pašreizējais aptaujas instruments izturētu pārbaudi kā patiesi anonīms?
2. Vai apmierinātības vai izdegšanas tendence ir kādreiz prognozējusi problēmu, kas vēlāk parādījās citur?
3. Kāds ir mūsu process rīcībai uz aptaujas rezultātu, ko mēs nevēlamies dzirdēt?
4. Vai mēs pašlaik savā mērīšanā atšķiram izdegšanas risku no vispārīgas apmierinātības?
5. Kādu nemonetāru ieguldījumu mūsu labsajūtas dati vislabāk attaisnotu tieši tagad?

## Galvenie secinājumi

- Apmierinātība un labsajūta ir jājautā **tieši**; neviena sistēmas telemetrija nevar novērot šo dimensiju.
- Izmantojiet **apstiprinātu instrumentu**, kur iespējams, un garantējiet patiesu, labi paziņotu **anonimitāti**.
- Šī dimensija ir **vadošais rādītājs** aiztecināšanai un kvalitātes problēmām, kas citādi parādītos daudz vēlāk un dārgāk.
- Atšķiriet **vispārīgu apmierinātību no konkrēta izdegšanas riska** un izsekojiet **tendenci laika gaitā**, nevis vienu rādījumu.
- Nekad neizmantojiet šos datus, lai **klasificētu vai salīdzinātu komandas**; šī novirze gandrīz uzreiz sabojā godīgas atbildes.

## Avoti un papildu literatūra

- Maslach, Christina, un Susan E. Jackson, *Maslach Burnout Inventory* (apstiprināts, plaši izmantots instruments izdegšanas mērīšanai trīs dimensijās).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck un Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Drive: The Surprising Truth About What Motivates Us*, Daniel H. Pink (motivācijas un apmierinātības pētījumi, kas attiecas uz aptauju dizainu).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, Christina Maslach un Michael P. Leiter (organizatoriski izdegšanas cēloņi un intervences).
