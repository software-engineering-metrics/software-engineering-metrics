# 2.4 Plūsmas laiks un plūsmas slodze

## Pārskats un motivācija

**Plūsmas laiks** ir kopējais pagājušais laiks no brīža, kad plūsmas elements (tēma 2.2) ieiet vērtības plūsmā, līdz tā piegādei, mērot atsaucību visā ceļā no biznesa vajadzības identificēšanas līdz brīdim, kad klients saņem vērtību. **Plūsmas slodze** ir kopējais plūsmas elementu skaits, kas jebkurā brīdī ir aktīvi vai gaida vērtības plūsmā, Flow Framework nosaukums tam, ko tēma 2.5 sauc par nepabeigto darbu. Kopā tās ir divas Flow Framework metrikas, kas visvairāk tieši savienojas ar rindu matemātiku, jo plūsmas slodze ne tikai korelē ar plūsmas laiku, tā to matemātiski nosaka.

Šī saistība ir **[Litla likums](https://en.wikipedia.org/wiki/Little%27s_law)**, rindu teorijas pierādījums (tēma 2.7 to aptver pilnībā), kas nosaka, ka vidējais elementu skaits stabilā sistēmā ir vienāds ar vidējo ienākšanas ātrumu, kas reizināts ar vidējo laiku, ko katrs elements pavada sistēmā. Piemērojot šeit: plūsmas slodze ir vienāda ar ienākšanas ātrumu, kas reizināts ar plūsmas laiku. Šis ir vienīgais noderīgākais fakts šajā tēmā, jo tas pārvērš argumentu, kas agrāk bija kvalitatīvs, „mēs esam pārāk pārslogoti, lietas aizņem pārāk ilgi“, par pierādāmu, kvantitatīvu, ko biznesa vadītājs nevar viegli noraidīt: ja plūsmas slodze turpina pieaugt, kamēr ienākšanas ātrums paliek nemainīgs, plūsmas laiks matemātiski garantēti pieaugs arī, ne tikai varbūtēji.

Lielām komandām tas bieži ir vienīgais pārliecinošākais skaitlis visā sistēmā. Biznesa vadītājs, kas pretojas domai pateikt nē jaunam darbam, jo katrs pieprasījums individuāli šķiet pamatots, bieži pieņems, ka vērtības plūsmas pārslogošana pierādāmi palēnina katru tajā jau esošo elementu, tiklīdz plūsmas slodze tiek sekota un saistība ar plūsmas laiku parādīta tieši, nevis apspriesta abstrakti. Uzņēmumu organizācijas, kas žonglē ar daudzām vienlaicīgām stratēģiskām iniciatīvām, un valsts programmas, kas vada desmitiem paralēlu darba plūsmu, abas ir atkarīgas no šī pierādījuma, ne tikai no intuīcijas aiz tā, lai pamatotu atteikšanos sākt vairāk darba vienlaikus.

## Galvenie principi

- **Plūsmas slodze matemātiski nosaka plūsmas laiku, izmantojot Litla likumu.** Tā nav korelācija; tas ir pierādījums, kas ir spēkā jebkurai stabilai vērtības plūsmai.
- **Plūsmas laiks aptver visu vērtības plūsmu, ne tikai inženieriju.** Tas sākas, kad tiek identificēta biznesa vajadzība, nevis kad inženierija uzņemas darbu, ko tēmas 2.6 cikla laiks pēc tam sadala tālāk.
- **Pieaugoša plūsmas slodze ir agrākā brīdinājuma zīme par pieaugošu plūsmas laiku.** Tā kā saistība ir pierādāma, plūsmas slodzi var vērot kā vadošo rādītāju, nevis atklāt tikai pēc tam, kad plūsmas laiks jau pasliktinājies.
- **Vērtības plūsmas ieejas punktam jābūt fiksētam un dokumentētam.** Kur sākas plūsmas laika pulkstenis, ir definīcijas izvēle, kas pakļauta tam pašam manipulācijas riskam kā jebkura cita metrikas robeža šajā grāmatā.
- **Biznesa vadītājs var rīkoties tieši uz plūsmas slodzi.** Atšķirībā no plūsmas laika, kas ir kavējošs mērījums, plūsmas slodze ir svira: atteikšanās sākt jaunu darbu ir darbība, kas pieejama šodien.

## Ieteikumi

### Fiksējiet un dokumentējiet vērtības plūsmas ieejas punktu, pirms mērāt plūsmas laiku

Izlemiet skaidri, vai plūsmas laiks sākas, kad biznesa vajadzība tiek pirmo reizi identificēta, kad tā tiek formāli apstiprināta vai kad inženierija sāk darbu, un dokumentējiet šo izvēli tā, kā tēma 1.4 iesaka jebkurai metriku hartai. Šis vienīgais lēmums nosaka, vai plūsmas laiks mēra patiesu atsaucību no gala līdz galam vai tikai šaurāku tās daļu, ko inženierija kontrolē, un definīcijas maiņa vēlāk bez atklāšanas ir šīs tēmas galvenais manipulācijas risks.

### Izsekojiet plūsmas slodzi nepārtraukti, nevis periodiski

Tā kā plūsmas slodze ir vadošais rādītājs, saskaņā ar Litla likumu, vēl gaidāmajam plūsmas laikam, izsekojiet to kā dzīvu, nepārtraukti atjauninātu skaitli, nevis periodisku momentuzņēmumu. Plūsmas slodze, kas jau nedēļām augusi, līdz kāds to pārbauda, jau tikpat ilgi ir kluši pagarinājusi plūsmas laiku, neredzami, pirms metrika to panāca.

### Izmantojiet Litla likumu skaidri, argumentējot par WIP ierobežojumu vai kapacitātes palielināšanu

Argumentējot par mazāk vienlaicīga darba sākšanu vai kapacitātes pievienošanu, uzrādiet faktisko vienādojumu, ne tikai ieteikumu: plūsmas slodze ir vienāda ar ienākšanas ātrumu reiz plūsmas laiks, tāpēc, ja ienākšanas ātrums ir aptuveni fiksēts, plūsmas slodzes samazināšana matemātiski garantēti samazina plūsmas laiku. Tas ir ievērojami spēcīgāks arguments skeptiskam ieinteresētajam nekā nekvantificēts apgalvojums „mēs esam pārāk aizņemti“, jo tas ir pierādāms, nevis apgalvots.

### Nodaliet plūsmas laiku no plūsmas slodzes pamatā esošajiem cēloņiem, pirms ierosināt risinājumu

Kad plūsmas slodze ir augsta, izmeklējiet, kurš plūsmas elementa veids (tēma 2.2) to patiesībā virza: pārāk daudz vienlaikus sāktu funkciju, neapstrādātu defektu uzkrājums vai riska darbs, kas iestrēdzis, gaidot kopīgu apstiprinājumu. Katrs cēlonis nozīmē citu risinājumu, un „plūsmas slodze ir augsta“ uztveršana kā vienas, nediferencētas problēmas mēdz radīt vispārīgu, neefektīvu atbildi.

### Pārbaudiet plūsmas laiku pret cikla laiku, lai izolētu, kur kavējums faktiski notiek

Tā kā plūsmas laiks aptver visu vērtības plūsmu un cikla laiks (tēma 2.6) aptver tikai tās inženierijas daļu, salīdziniet abus tieši. Liela plaisa starp plūsmas laiku un cikla laiku nozīmē, ka lielākā daļa kavējuma notiek, pirms inženierija vispār redz darbu, apstiprināšanas rindās, prioritizācijas atliktajos darbos vai nodošanās starp komandām, kas norāda uz ļoti atšķirīgu risinājumu nekā plaisa, kas koncentrēta pašā inženierijā.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Plūsmas laika mērīšana tikai no inženierijas uzņemšanas | Vienkārši, atbilst esošajai cikla laika instrumentēšanai | Palaiž garām kavējumu pirms inženierijas, nenovērtē patieso atsaucību |
| Plūsmas laika mērīšana no patiesas biznesa vajadzības identificēšanas | Fiksē patiesu atsaucību no gala līdz galam | Prasa instrumentēt posmus ārpus inženierijas tiešās kontroles |
| Periodiski plūsmas slodzes momentuzņēmumi | Lēti aprēķināt reizēm | Palaiž garām vadošā rādītāja vērtību; pieaugoša slodze paliek nepamanīta pārāk ilgi |
| Nepārtraukta plūsmas slodzes izsekošana | Dzīvs, rīcībspējīgs vadošais rādītājs | Prasa pastāvīgu rīku integrāciju, ne tikai neregulāru ziņojumu |

Galvenā spriedze ir **tvēruma pret instrumentēšanas sasniedzamību**. Plūsmas laika mērīšana tikai no inženierijas uzņemšanas ir daudz vieglāk instrumentējama, jo tā atkārtoti izmanto cikla laika datus, ko tēma 2.6 jau vāc, bet tā kluši nenovērtē patieso atsaucību, ignorējot visu, kas notiek, pirms inženierija redz darbu. Atrisiniet spriedzi, sākot ar šaurāku, uz inženieriju vērstu mērījumu, ja tas ir viss, ko varat šodien instrumentēt, bet uztveriet plūsmas laika sākuma punkta pagarināšanu augšup, biznesa vajadzības identificēšanā un prioritizācijā, kā tuvākā laika prioritāti, nevis pastāvīgu ierobežojumu.

## Jautājumi apspriešanai ar komandu

1. **Kur mūsu plūsmas laika pulkstenis šodien faktiski sākas un vai visi organizācijā piekrīt, ka tas ir pareizais sākuma punkts?** Neatbilstība starp to, kur ieinteresētās puses pieņem, ka pulkstenis sākas, un kur tas faktiski sākas, ir biežs, kluss neuzticības avots metrikai. Apstipriniet, ka dokumentētā definīcija atbilst kopīgajai izpratnei.

2. **Vai esam kādreiz pārbaudījuši, vai mūsu izmērītā plūsmas slodze, ienākšanas ātrums un plūsmas laiks patiesībā apmierina Litla likumu?** Ja tie aptuveni nesaskan, viens no trim skaitļiem tiek mērīts nekonsekventi. Izejiet cauri faktiskajiem skaitļiem kopā, nevis pieņemiet, ka pārbaude izturētu.

3. **Vai plūsmas slodze tiek izsekota nepārtraukti, vai stabils kāpums paliktu nepamanīts nedēļām, pirms kāds to pārbaudītu?** Vadošais rādītājs aizsargā tikai tad, ja kāds to patiesībā vēro gandrīz reāllaikā, ne tikai pārskata ceturkšņa ziņojumā.

4. **Kad plūsmas slodze pieaug, vai varam pateikt, kurš plūsmas elementa veids to patiesībā virza, vai tā tiek lasīta kā viens nediferencēts skaitlis?** Vispārīga „mēs esam pārslogoti“ diagnoze rada vispārīgu, bieži neefektīvu atbildi. Pārbaudiet, vai jūsu pašreizējā instrumentēšana var patiešām attiecināt pieaugošo slodzi uz konkrētu cēloni.

5. **Cik liela ir plaisa starp mūsu plūsmas laiku un mūsu cikla laiku un vai šī plaisa liecina, ka lielākā daļa kavējuma notiek pirms vai pēc tam, kad inženierija redz darbu?** Šis salīdzinājums bieži atklāj, ka lielākā uzlabojuma iespēja atrodas pilnībā ārpus inženierijas pašas kontroles.

6. **Vai kāds kādreiz ir kluši sašaurinājis mūsu plūsmas laika sākuma punktu, lai skaitlis izskatītos labāk, bez šīs izmaiņas dokumentēšanas vai atklāšanas?** Tas ir šīs tēmas galvenais manipulācijas risks, teikts tieši. Jautājiet godīgi, vai jūsu definīcija jebkad ir šādi novirzījusies.

## Nozaru skatījums

**Jaunuzņēmums.** Plūsmas slodze parasti ir zema, vienkārši tāpēc, ka nepietiek cilvēku, lai vienlaikus sāktu daudz darba, bet tā pati matemātiskā saistība joprojām ir spēkā, tiklīdz dibinātājs vai vadošais inženieris kļūst par personīgu vājo posmu daudzām vienlaicīgām iniciatīvām. Izsekojiet plūsmas slodzi neformāli pat bez speciāliem rīkiem, jo Litla likums ir spēkā neatkarīgi no mēroga.

**Mazs uzņēmums.** Vienkāršs, kopīgs visa pašlaik aktīvā saraksts parasti pietiek, lai aprēķinātu plūsmas slodzi bez speciālas vērtības plūsmas pārvaldības programmatūras. Noderīgais ieradums ir pārbaudīt to pietiekami regulāri, lai pieaugošs skaitlis tiktu pieķerts agri, nevis atklāts tikai tad, kad plūsmas laiks jau redzami pasliktinājies.

**Liels uzņēmums.** Šeit Litla likums atpelna savu vietu kā arguments, ne tikai metrika: liela organizācija, kas žonglē ar desmitiem vienlaicīgu stratēģisku iniciatīvu, var izmantot pierādāmo saistību starp plūsmas slodzi un plūsmas laiku, lai izveidotu uz pierādījumiem balstītu argumentu par darba secību, ko tīri kvalitatīvs „mēs esam pārāk aizņemti“ arguments reti panāk pret apņēmīgu ieinteresēto pušu spiedienu.

**Valsts sektors.** Daudzgadu programmas regulāri uzkrāj lielu, netiešu plūsmas slodzi daudzās darba plūsmās, katra individuāli pamatota, bez organizācijas mēroga redzamības uz kopējo. Litla likuma uzrādīšana tieši, parādot, ka programmas pašas plūsmas laika pieaugums matemātiski izskaidrojams ar tās pašas pieaugošo plūsmas slodzi, bieži ir skaidrākais un pārliecinošākais pieejamais pierādījums darba plūsmu secināšanai, nevis visu to palaišanai paralēli bezgalīgi.

## Piemēri

**Uzņēmums.** Mediju tehnoloģiju uzņēmuma platformas organizācija vadīja divdesmit divas vienlaicīgas stratēģiskas iniciatīvas ar kapacitāti, kas reāla aptuveni divpadsmit, neatbilstība, ko neviens nebija kvantificējis, līdz jauns inženierijas viceprezidents pieprasīja plūsmas slodzi tieši. Mediānās iniciatīvas plūsmas laiks bija pieaudzis par 40% iepriekšējā gada laikā, tendence, ko vadība bija attiecinājusi uz „darba kļūšanu grūtāku“. Litla likuma uzrādīšana līdzās faktiskajiem plūsmas slodzes un ienākšanas ātruma skaitļiem parādīja, ka pieaugums bija pilnībā izskaidrojams ar pieaugošu plūsmas slodzi vien, bez pamatā esošā darba grūtības izmaiņām, kas būtu vajadzīgas tā izskaidrošanai. Organizācija sakārtoja iniciatīvas secībā līdz ilgtspējīgai plūsmas slodzei, un mediānais plūsmas laiks nokritās gandrīz par trešdaļu divos ceturkšņos.

**Valsts sektors.** Federālās dotāciju pārvaldības aģentūras modernizācijas programma bija uzkrājusi plūsmas slodzi desmitos paralēlu darba plūsmu bez neviena izsekota kopējā skaitļa, katram darba plūsmas sponsoram uzskatot, ka viņa paša iniciatīva izolēti ir atbilstoši resursēta. Programmas biroja analīze, izmantojot Litla likumu, parādīja, ka programmas kopējo plūsmas laiku, laiku no darba plūsmas apstiprināšanas līdz tās piegādei, varēja paredzēt gandrīz precīzi tikai no tās kopējās plūsmas slodzes, atklājums, kas pārliecināja sponsorus, kuri vairāk nekā gadu bija pretojušies deprioritizācijas argumentiem. Programma pieņēma skaidru plūsmas slodzes griestu, un jaunas darba plūsmas tagad ieiet rindā, nevis sākas uzreiz neatkarīgi no pašreizējās slodzes.

## Biznesa pamatojums: motivācija, ROI un TCO

Plūsmas slodzes un plūsmas laika kopīgas izsekošanas atdeve ir pierādāms, ne tikai pārliecinošs, arguments par darba secību, nevis visa vadīšanu paralēli. Mediju tehnoloģiju piemērs iepriekš, izskaidrojot visu plūsmas laika regresiju tikai ar plūsmas slodzi, ir modelis, ko šī kombinācija uzticami rada: konkrēts, kvantitatīvs arguments izdodas tur, kur kvalitatīvs aicinājums uz „pārāk aizņemtību“ iepriekš neizdevās pret reālu organizācijas spiedienu sākt vairāk darba.

Kopējās īpašumtiesību izmaksas ir zemas attiecībā pret tās pārliecināšanas spēku: plūsmas slodzei vajadzīgs tikai dzīvs aktīvo un gaidošo elementu skaits, un plūsmas laikam vajadzīga vērtības plūsmas ieejas punkta instrumentēšana, darbs, kas atmaksājas pirmajā reizē, kad tas neļauj organizācijai apņemties vairāk vienlaicīgu iniciatīvu, nekā tās faktiskā kapacitāte var atbalstīt.

## Antimodeļi un lamatas

- **Plūsmas laika sākuma punkta kluša sašaurināšana, lai glaimotu skaitlim:** manipulācijas vektors šīs tēmas sirdī. Pulksteņa sākuma pārvietošana no patiesas biznesa vajadzības identificēšanas uz vēlāku punktu, inženierijas uzņemšanu, formālu apstiprinājumu, saīsina plūsmas laiku, nemainot patieso atsaucību nemaz, un var notikt pietiekami pakāpeniski, lai neviena atsevišķa izmaiņa neizskatītos pēc apzinātas manipulācijas. Aizsargbarjera ir ieejas punkta skaidra dokumentēšana metriku hartā (tēma 1.4) un periodiska auditēšana pret dokumentēto definīciju, tā pati disciplīna, ko šī grāmata prasa katrai metrikas robežai.
- **Plūsmas slodzes mērīšana tikai periodiski:** zaudē tās vērtību kā vadošajam rādītājam, jo stabils kāpums var palikt nepamanīts nedēļām.
- **Plūsmas slodzes uztveršana kā viena nediferencēta skaitļa:** palaiž garām, kurš plūsmas elementa veids patiesībā virza pārslodzi, radot vispārīgu, nevis mērķtiecīgu atbildi.
- **Plaisas starp plūsmas laiku un cikla laiku ignorēšana:** palaiž garām, vai kavējums koncentrējas pirms vai pēc inženierijas, kas nozīmē ļoti atšķirīgus risinājumus.
- **Argumentēšana par samazinātu vienlaicīgu darbu bez Litla likuma skaidras uzrādīšanas:** kvalitatīvu aicinājumu ieinteresētajam ir daudz vieglāk noraidīt nekā kvantitatīvu, pierādāmu saistību.
- **Pieņēmums, ka Litla likums attiecas tikai lielā mērogā:** tas ir spēkā jebkurai stabilai sistēmai neatkarīgi no izmēra, ieskaitot vienu pārslogotu indivīdu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Ne plūsmas laiks, ne plūsmas slodze netiek izsekoti; kavējums tiek apspriests anekdotiski bez atbalstošiem datiem.
- **2. līmenis, Attīstība:** Plūsmas laiks tiek izsekots tikai no inženierijas uzņemšanas, un plūsmas slodze tiek pārbaudīta periodiski, nevis nepārtraukti.
- **3. līmenis, Standartizācija:** Plūsmas laiks tiek mērīts no dokumentēta, organizācijas mēroga vērtības plūsmas ieejas punkta, un plūsmas slodze tiek izsekota nepārtraukti kā vadošais rādītājs.
- **4. līmenis, Pārvaldība:** Litla likums tiek skaidri izmantots, lai pamatotu kapacitātes un secības lēmumus, un pieaugoša plūsmas slodze tiek attiecināta uz konkrētu plūsmas elementa veidu, pirms tiek ierosināts risinājums.
- **5. līmenis, Orķestrēšana:** Organizācija nosaka skaidrus plūsmas slodzes griestus pa savām vērtības plūsmām un var norādīt uz konkrētiem secības lēmumiem, ko atbalsta Litla likums, kas izmērāmi uzlaboja plūsmas laiku.

## Idejas diskusijai

1. Kur mūsu plūsmas laika pulkstenis faktiski sākas un vai šī definīcija ir kādreiz novirzījusies bez dokumentācijas?
2. Vai mūsu izmērītā plūsmas slodze, ienākšanas ātrums un plūsmas laiks aptuveni apmierina Litla likumu?
3. Vai plūsmas slodze tiek izsekota pietiekami nepārtraukti, lai stabils kāpums tiktu pieķerts dienu, nevis mēnešu laikā?
4. Kāda ir plaisa starp mūsu plūsmas laiku un mūsu cikla laiku un ko šī plaisa mums stāsta par to, kur kavējums faktiski notiek?

## Galvenie secinājumi

- **Plūsmas slodze matemātiski nosaka plūsmas laiku**, izmantojot Litla likumu: plūsmas slodze ir vienāda ar ienākšanas ātrumu reiz plūsmas laiks jebkurai stabilai vērtības plūsmai.
- **Plūsmas laiks aptver visu vērtības plūsmu**, no biznesa vajadzības identificēšanas līdz piegādei, plašāk nekā cikla laika tikai inženierijas tvērums (tēma 2.6).
- Tēmas galvenais manipulācijas vektors ir **plūsmas laika sākuma punkta kluša sašaurināšana**; aizsargbarjera ir dokumentēta, auditēta ieejas punkta definīcija.
- **Izsekojiet plūsmas slodzi nepārtraukti**, nevis periodiski, lai tā darbotos kā patiess vadošais rādītājs, nevis kavējoša atklāsme.
- Izmantojiet Litla likumu **skaidri**, ne tikai kā intuīciju, argumentējot par WIP ierobežojumu, kapacitātes palielināšanu vai vienlaicīga darba secināšanu.

## Avoti un papildu literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
