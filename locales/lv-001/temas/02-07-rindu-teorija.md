# 2.7 Rindu teorija

## Pārskats un motivācija

**[Rindu teorija](https://en.wikipedia.org/wiki/Queueing_theory)** ir gaidīšanas rindu matemātiskā izpēte. Tā šķiet dīvaini piemērota grāmatai par programmatūras inženierijas metrikām, līdz pamanāt, cik liela daļa piegādes cauruļvada patiesībā ir rinda: izmaiņu pieprasījums, kas gaida pārskatītāju, apņemšanās, kas gaida CI izpildītāju, biļete, kas gaida paņemšanu, klientu atbalsta ziņa, kas gaida atbildi. Tēma 2.4 jau ieviesa plūsmas slodzi un plūsmas laiku un parādīja, ka vērtības plūsmas pārslogošana liek piegādei strauji palēnināties, un tēmas 2.5 un 2.6 parādīja, ka lielākā daļa piegādes laika ir gaidīšanas laiks, nevis darba laiks. Rindu teorija ir pamatā esošā matemātika, kas izskaidro, kāpēc tas viss ir patiesība, ne tikai novērots modelis.

Vienīgais noderīgākais rezultāts ir **[Litla likums](https://en.wikipedia.org/wiki/Little%27s_law)**, teorēma, ko 1961. gadā pierādīja operāciju pētnieks Džons Litls (John Little): vidējais elementu skaits stabilā sistēmā ir vienāds ar vidējo ātrumu, ar kādu elementi ierodas, reizinātu ar vidējo laiku, ko katrs elements pavada sistēmā. Tēma 2.4 jau izmantoja šo rezultātu zem Flow Framework pašu nosaukumiem, plūsmas slodze ir vienāda ar ienākšanas ātrumu reiz plūsmas laiks. Šīs grāmatas plašākajā vārdnīcā tas lasās arī kā nepabeigtais darbs (tēma 2.5) ir vienāds ar jauna darba ienākšanas ātrumu reiz cikla laiks (tēma 2.6). Tā nav praktiska atziņa vai korelācija, kas novērota dažos pētījumos. Tas ir pierādījums, kas ir spēkā jebkurai stabilai rindai neatkarīgi no tā, ko rinda apstrādā vai kā tā nolemj, ko darīt tālāk.

Lielai komandai šī vispārīgums ir būtība. Litla likums dod jums veselā saprāta pārbaudi, kas darbojas identiski, vai rinda ir kanban tāfele, ziņojumu starpnieks vai kopīgs CI cauruļvads. Ja jūsu izmērītais nepabeigtais darbs, ienākšanas ātrums un cikla laiks aptuveni neapmierina vienādojumu, viens no jūsu trim skaitļiem ir nepareizs, parasti nekonsekventas definīcijas dēļ, kas skaitās „procesā“ vai „ienāca“. Uzņēmumu un valsts organizācijas vienlaikus vada desmitiem šādu rindu, kopīgi koda pārskatīšanas kopumi, kopīgas testa vides, kopīgas apstiprināšanas padomes, un Litla likums ir lētākais pieejamais rīks, lai pieķertu sliktu metrikas definīciju, pirms tā virza sliktu personāla vai procesa lēmumu.

## Galvenie principi

- **Litla likums ir pierādījums, nevis heiristika.** Nepabeigtais darbs ir vienāds ar ienākšanas ātrumu reiz cikla laiks jebkurai stabilai rindai, un tā ir ātra pārbaude, vai jūsu piegādes metrikas ir iekšēji konsekventas.
- **Izmantojums nemainās lineāri ar gaidīšanas laiku.** Kad kopīgs resurss tuvojas pilnam izmantojumam, rindošanās kavējums aug strauji, nevis pakāpeniski. Resurss, kas ir 95% aizņemts, bieži gaida daudzkārt ilgāk nekā tāds, kas ir 80% aizņemts, ne tikai „mazliet sliktāk“.
- **Rindas vidējais slēpj tās sliktāko gadījumu.** Ziņojot tikai vidējo gaidīšanas laiku, slēpjas garā, sāpīgā aste tuvu kapacitātei, tieši tas, pret ko tēma 1.6 brīdina, kad runa ir par procentiļu izmantošanu vidējo vietā.
- **Rindas definēšanu var manipulēt tikpat viegli kā jebkuru citu metriku.** Tas, vai kaut kas skaitās „ienācis“, „procesā“ vai „apkalpots“, ir izvēle, un to var pielāgot, lai glaimotu informācijas panelim, nemainot to, kas faktiski notiek ar darbu.
- **Cauruļvads parasti ir rindu rinda.** Piegādes cauruļvads sasaista vairākus posmus kopā, un lēnākais posms nosaka tempu visai ķēdei neatkarīgi no tā, cik ātri darbojas pārējie.

## Ieteikumi

### Izmantojiet Litla likumu, lai pārbaudītu savus skaitļus, pirms tiem uzticaties

Ņemiet savas komandas izmērīto vidējo nepabeigto darbu, tās vidējo jaunu vienību ienākšanas ātrumu nedēļā un tās vidējo cikla laiku un pārbaudiet, vai nepabeigtais darbs aptuveni ir vienāds ar ienākšanas ātrumu, reizinātu ar cikla laiku. Kad tas tā nav, nepieņemiet, ka teorija ir nepareiza. Meklējiet faktisko cēloni: nekonsekventi skaitītu posma robežu, darbu, kas stāv „bloķēts“, bet joprojām tiek skaitīts kā procesā, vai ienākšanas ātrumu, kas mērīts citā logā nekā cikla laiks. Šī vienīgā pārbaude pieķer vairāk sliktas instrumentēšanas, nekā lielākā daļa komandu atrod jebkurā citā veidā.

### Izsekojiet izmantojumu tieši katram kopīgam, kapacitātes ierobežotam resursam

Identificējiet resursus, ko jūsu piegādes cauruļvads dala starp daudzām komandām, koda pārskatīšanas kopu, CI klasteri, starpposma vidi, un izmēriet, cik aizņemts katrs darbojas kā proporcija no tā pieejamās kapacitātes, pirms plānojat to darbināt tuvu tā robežai. Kopīga pārskatītāju grupa, kas darbojas tuvu pilnai kapacitātei, rada pārskatīšanas rindas gaidīšanas laikus, kas aug daudz ātrāk nekā pieticīgais pieprasījuma pieaugums, kas to izraisīja, tieši tā dinamika stāv aiz tēmas 2.9 ieteikuma vērot laiku līdz pirmajai pārskatīšanai kā vadošo rādītāju.

### Nodaliet ienākšanas ātrumu, veiksmes ātrumu, neveiksmes ātrumu un izlaišanas ātrumu

Pretojieties kārdinājumam sabrukt visu, kas atstāj rindu, vienā „caurlaidības“ vai „apkalpošanas ātruma“ skaitlī. Izsekojiet četras lietas atsevišķi: cik ātri darbs ierodas, cik daudz no tā tiek pabeigts veiksmīgi, cik daudz neizdodas un prasa pārstrādi un cik daudz tiek pamests vai kluši izmests, pirms kāds to pabeidz. Cauruļvads, kas izskatās ātrs, jo tā izlaišanas ātrums kluši pieaudzis, patiesībā nepiegādā vairāk, un tikai šo četru ātrumu atsevišķa izsekošana jums to parādīs.

### Modelējiet daudzposmu cauruļvadus kā rindu rindu

Uztveriet piegādes cauruļvadu vai jebkuru daudzposmu procesu, incidenta dzīves ciklu, pieņemšanas darbā cauruļvadu, kā rindu ķēdi, nevis kā vienu nediferencētu „laika“ plankumu. Kopējo ienākšanas ātrumu nosaka pirmais posms, kopējo pabeigšanas ātrumu pēdējais posms, un cauruļvada kopējie kļūdu un izlaišanas skaitļi ir katra posma paša summa. Šī ietvarošana jums uzreiz pasaka, kurā posmā ir vērts ieguldīt: tajā ar sliktāko augsta izmantojuma un augsta neveiksmes vai izlaišanas ātruma kombināciju, nevis tajā, ko nejauši vieglāk instrumentēt.

### Nosakiet personāla un WIP ierobežojumus, ņemot vērā izmantojumu, ne tikai caurlaidību

Kad izlemjat, cik pārskatītāju vai CI izpildītāju komandai vajag, nenosakiet kapacitāti, lai tā precīzi atbilstu vidējam ienākšanas ātrumam. Rinda, kas vidēji darbojas ar 100% izmantojumu, praksē faktiski ir ar bezgalīgu gaidīšanas laiku, jo reālie ienākumi ir nevienmērīgi, ne perfekti gludi. Apzināti plānojiet rezervi un uztveriet „mūsu pārskatītāji ir gandrīz vienmēr aizņemti“ kā brīdinājuma zīmi par gaidāmajiem gaidīšanas laikiem, nevis kā pierādījumu efektīvai resursu izmantošanai.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav formāla rindu modeļa, personāla noteikšana pēc sajūtas | Ātri sākt; nav jaunas vārdnīcas komandai | Konsekventi nenovērtē, cik gaidīšanas laiks eksplodē tuvu pilnai kapacitātei |
| Litla likums kā veselā saprāta pārbaude esošajām metrikām | Lēti, neprasa jaunus rīkus, ātri pieķer sliktas definīcijas | Pārbauda tikai konsekvenci, pats par sevi nediagnosticē cēloni |
| Pilna rindu simulācija (ienākšanas sadalījumi, vairāki serveri) | Precīzākā gaidīšanas laika uzvedības prognoze zem slodzes | Prasa reālu statistisko prasmi un uzturēšanu, ko lielākā daļa komandu neuzturēs |
| Izmantojuma izsekošana kopīgiem resursiem bez dziļākas modelēšanas | Vienkārša, rīcībspējīga, pieķer vienīgo lielāko skrejošu gaidīšanas laiku cēloni | Nesaka neko par to, kāpēc izmantojums ir augsts vai ko darīt ar pamatcēloni |

Galvenā spriedze ir **stingrība pret pieņemšanu**. Pilna rindu simulācija dod precīzāko atbildi, bet gandrīz neviena inženierijas komanda to neizveidos un neuzturēs, un modelis, kam neviens neuzticas vai neatjaunina, ir sliktāks nekā nekāds modelis. Litla likums un pamata izmantojuma izsekošana upurē daļu no precizitātes, bet neprasa specializētu statistisko prasmi un iekļaujas tieši metrikās, ko komanda jau vāc tēmām 2.4 līdz 2.6. Pēc noklusējuma izmantojiet šīs lētās, pieņemamās pārbaudes un rezervējiet pilnu simulāciju retajam gadījumam, kad viens kopīgs resurss, liela CI flote, specializēta pārskatīšanas kopa, ir pietiekami dārgs, lai attaisnotu ieguldījumu.

## Jautājumi apspriešanai ar komandu

1. **Vai mūsu izmērītais nepabeigtais darbs, ienākšanas ātrums un cikla laiks patiešām apmierina Litla likumu un, ja nē, kāpēc ne?** Tā ir ātrākā pieejamā diagnostika sliktai metrikas definīcijai. Izejiet cauri faktiskajiem skaitļiem kopā, un, ja vienādojums aptuveni nav spēkā, izsekojiet neatbilstību līdz konkrētai definīcijas nekonsekvencei, nevis noraidiet pārbaudi.

2. **Kuri kopīgie resursi mūsu piegādes cauruļvadā darbojas tuvu pilnam izmantojumam un vai mēs patiesībā zinām to izmantojuma skaitli?** Lielākā daļa komandu var nosaukt resursu, kas „vienmēr šķiet aizņemts“, bet nekad nav izmērījušas tā izmantojumu tieši. Identificējiet divus vai trīs visvairāk ierobežotos kopīgos resursus un iegūstiet reālu skaitli katram.

3. **Vai mēs sajaucam veiksmi, neveiksmi un izlaišanu vienā caurlaidības skaitlī un ko mēs redzētu, ja tos sadalītu?** Viens „pabeigto vienību“ skaits var pieaugt pat tad, kad kvalitāte krīt vai darbs tiek kluši pamests. Pārrēķiniet nesena perioda caurlaidību kā trīs atsevišķus skaitļus un apspriediet, ko sadalījums atklāj, ko sajauktais skaitlis slēpa.

4. **Kur mūsu cauruļvadā ir patiesais vājais posms, lēnākais posms, kas nosaka tempu visam pēc tā?** Komandas bieži iegulda posma paātrināšanā, kuru vieglāk uzlabot, nevis tajā, kas faktiski ierobežo kopējo caurlaidību. Identificējiet posmu ar sliktāko augsta izmantojuma un augsta neveiksmes vai izlaišanas ātruma kombināciju.

5. **Ja mēs pievienotu kapacitāti savam visvairāk ierobežotajam kopīgajam resursam, vai gaidīšanas laiks patiešām uzlabotos vai pieprasījums vienkārši izplestos, lai to aizpildītu?** Šis jautājums atšķir patiesu kapacitātes iztrūkumu no pieprasījuma problēmas, un atbilde maina, vai pareizais risinājums ir vairāk personāla, WIP ierobežojums vai izmaiņas tajā, kā darbs tiek prioritizēts pirms ieiešanas rindā.

6. **Vai esam kādreiz pārdefinējuši, kas skaitās „procesā“ vai „ienācis“, tādā veidā, kas lika informācijas panelim izskatīties labāk, nemainot to, kas faktiski notika ar darbu?** Ir vērts to jautāt godīgi un konkrēti, ar reāliem piemēriem no pēdējā gada, nevis uztvert to kā hipotētisku bažu.

## Nozaru skatījums

**Jaunuzņēmums.** Ar saujiņu inženieru lielākā daļa rindu ir pietiekami īsas, lai formāla rindu analīze būtu pārmērīga. Noderīgais ieradums ir mazāks: pamanīt, kad viens cilvēks, bieži vecākais inženieris, ir kļuvis par de facto kopīgu resursu, uz ko viss pārējais gaida, un uztvert to kā izmantojuma problēmu, ko vērts nosaukt pat bez jebkāda formāla modeļa aiz tā.

**Mazs uzņēmums.** Mazas uzņēmuma komandai reti vajag kaut ko sarežģītāku par izmantojuma izsekošanu tās vienam vai diviem patiesi kopīgiem resursiem, bieži vienam pārskatītājam vai vienam izvietošanas cauruļvadam, un vērošanu, lai redzētu punktu, kur „parasti pieejams“ kluši kļūst par „parasti vājo posmu“. Pietiek ar izklājlapu; šajā mērogā speciāli rīki nav nepieciešami.

**Liels uzņēmums.** Kopīgie resursi uzņēmuma mērogā ātri vairojas: centrāla platformas komanda, kopīga drošības pārskatīšanas padome, kopīga CI flote, kas apkalpo desmitiem produktu komandu. Tie ir tieši tie resursi, kur izmantojuma izsekošana atpelna savu vietu, jo viens pārslogots kopīgs resurss var kluši pasliktināt piegādes laiku katrai komandai, kas no tā ir atkarīga, un neviena atsevišķas komandas pašas metrikas neatklās cēloni, kas dzīvo ārpus tās pašas cauruļvada.

**Valsts sektors.** Daudzaģentūru un daudzpiegādātāju piegādes programmas bieži virza darbu caur kopīgām apstiprināšanas padomēm, kopīgiem drošības akreditācijas procesiem un kopīgām testa vidēm, ko neviena atsevišķa komanda nekontrolē vai nevar pati pielāgot. Šo kopīgo vārtu rindu analīze, ienākšanas ātrums, kapacitāte, izmantojums, bieži ir skaidrākais pieejamais pierādījums biznesa gadījumam pievienot kapacitāti vai mainīt to, kā darbs tiek grupēts, pirms tas sasniedz vārtus.

## Piemēri

**Uzņēmums.** Mākoņinfrastruktūras nodrošinātāja iekšējā platformas komanda pamanīja, ka izmaiņu izpildes laiks (tēma 2.10) bija lēnām pieaudzis katrā produktu komandā, kas bija atkarīga no tās kopīgās CI flotes, kaut arī neviena atsevišķa komanda nebija mainījusi savu darba veidu. Izmantojuma analīze atklāja, ka flote darbojas virs 90% aizņemtības pamatdarba laikā, krietni pāri punktam, kur rindu teorija prognozē, ka gaidīšanas laiks aug strauji, nevis pakāpeniski. Platformas komanda pievienoja CI kapacitāti un ieviesa taisnīgas daļas plānošanas politiku, lai neviena atsevišķas komandas aktivitātes uzliesmojums nevarētu monopolizēt rindu. Mediānais CI gaidīšanas laiks nokritās vairāk nekā uz pusi mēneša laikā, pierādījums, ka vājais posms visu laiku bija bijis kopīga, neredzama rinda.

**Valsts sektors.** Valsts atļauju aģentūras digitālā pakalpojuma komanda divus gadus izsekoja pieteikumu apstrādi kā vienu „slēgto lietu nedēļā“ caurlaidības skaitli, un skaitlis izskatījās stabils. Tuvāka analīze, sadalot šo skaitli apstiprinātajās, noraidītajās un pieteikuma iesniedzēju pēc ilgas kavēšanās pamestajās lietās, atklāja, ka pamešanas līmenis bija gandrīz trīskāršojies tajā pašā periodā, kamēr apstiprinājumi palika nemainīgi. Litla likums, piemērots lietu apstrādātāju rindai, parādīja, ka nepabeigtais darbs bija izaudzis daudz pāri tam, ko norādīja komandas deklarētais vidējais apstrādes laiks, kas nozīmēja, ka lietas kluši krājās statusā, kas netika skaitīts kā „gaida“. Aģentūra pārstrukturēja savas lietu izsekošanas definīcijas, lai godīgi skaitītu katru atvērto lietu, un pievienoja lietu apstrādātāju kapacitāti, kas aprēķināta, lai izmantojumu noturētu zem 85%, ko tagad izseko kā pastāvīgu darbības mērķi līdzās caurlaidības skaitlim.

## Biznesa pamatojums: motivācija, ROI un TCO

Pamata rindu analīzes piemērošanas atdeve ir tā, ka tā pārvērš „cauruļvads šķiet lēns“ par konkrētu, aizstāvamu lēmumu, pievienot rezervi šim kopīgajam resursam, sadalīt šo sajaukto metriku tās reālajās sastāvdaļās, nevis neskaidru aicinājumu „strādāt ātrāk“, kas palaiž garām faktisko cēloni. Mākoņinfrastruktūras piemērs iepriekš, uz pusi samazināts gaidīšanas laiks no kapacitātes un plānošanas labojuma, nevis jebkādas atsevišķu komandu uzvedības izmaiņas, ir modelis, ko šī analīze uzticami rada: labojums gandrīz vienmēr ir lētāks nekā lūgt katru lejup pa straumi esošo komandu kustēties ātrāk ap vājo posmu, ko tā nevar redzēt.

Pieņemšanas kopējās izmaksas ir patiesi zemas. Litla likumam un izmantojuma izsekošanai nav vajadzīgi jauni rīki papildus tam, ko tēmas 2.4 līdz 2.6 jau lūdz jums vākt: ienākšanas ātrums, nepabeigtais darbs un cikla laiks. Ieguldījums galvenokārt ir analītiskā disciplīna, skaitļu pārbaude vienam pret otru un periodiska izmantojuma pārskatīšana kopīgiem resursiem, pirms tie kļūst par organizācijas nākamo neizskaidroto izpildes laika regresiju.

## Antimodeļi un lamatas

- **Kopīga resursa kapacitātes noteikšana, lai tā precīzi atbilstu tā vidējam ienākšanas ātrumam:** garantē augstu izmantojumu un skrejošus gaidīšanas laikus, kad vien pieprasījums ir kaut īslaicīgi nevienmērīgs.
- **Ziņošana tikai par vidējo gaidīšanas laiku, nekad par procentili:** slēpj garo asti, kas visvairāk svarīga tiem, kas gaida tajā.
- **Veiksmes, neveiksmes un izlaišanas sajaukšana vienā caurlaidības skaitlī:** manipulācijas vektors šīs tēmas sirdī. Komanda zem spiediena var padarīt caurlaidību veselīgu izskatīgu, kluši ļaujot izlaišanas ātrumam celties, pamestām biļetēm, kluši izmestiem pieprasījumiem, darbam, kas nekad netiek skaitīts kā neveiksme. Aizsargbarjera ir izsekot ienākšanas, veiksmes, neveiksmes un izlaišanas ātrumu kā četrus atsevišķus, redzamus skaitļus, tā pati disciplīna, ko tēma 1.2 prasa katrai šīs grāmatas metrikai, lai pieaugošs izlaišanas ātrums nevarētu paslēpties aiz plakanas caurlaidības diagrammas.
- **„Mūsu cilvēki vienmēr ir aizņemti“ uztveršana kā kompliments:** tas ir augsta izmantojuma simptoms, galvenais ilgu, neprognozējamu gaidīšanas laiku cēlonis.
- **„Procesā“ pārdefinēšana, lai kluši sarautu nepabeigto darbu:** pārvieto darbu neskaitītā stāvoklī, „bloķēts“, „apturēts“, nemainot, cik ilgi prasa to pabeigt, un lauž Litla likuma pārbaudi, kas citādi to būtu pieķērusi.
- **Pieņēmums, ka rindu modelim pēc izveides nav vajadzīga uzturēšana:** ienākšanas modeļi un kapacitāte mainās nepārtraukti, un novecojis modelis rada pārliecinoši nepareizas prognozes.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Neviena rinda netiek mērīta skaidri; gaidīšanas laiks tiek apspriests anekdotiski kā „lietas šķiet lēnas“.
- **2. līmenis, Attīstība:** Ienākšanas ātrums, nepabeigtais darbs un cikla laiks tiek izsekoti vismaz vienam cauruļvadam, bet nekad netiek pārbaudīti pret Litla likumu vai pret izmantojumu kopīgiem resursiem.
- **3. līmenis, Standartizācija:** Litla likums ir ikdienas konsekvences pārbaude pa piegādes cauruļvadiem, un izmantojums tiek skaidri izsekots nozīmīgākajiem kopīgajiem resursiem.
- **4. līmenis, Pārvaldība:** Veiksmes, neveiksmes un izlaišanas ātrums tiek izsekoti atsevišķi katrai nozīmīgai rindai, un kapacitātes lēmumos izmanto izmantojuma mērķus, ne tikai vidējo pieprasījumu.
- **5. līmenis, Orķestrēšana:** Organizācija modelē savus galvenos cauruļvadus kā rindu rindas, sistemātiski identificē patiesos vājos posmus un var norādīt uz konkrētām kapacitātes vai procesa izmaiņām, kas veiktas rindu analīzes dēļ, ar izmērītu gaidīšanas laika uzlabojumu kā pierādījumu.

## Idejas diskusijai

1. Izvēlieties vienu no mūsu piegādes cauruļvadiem un pārbaudiet, vai tā skaitļi šodien apmierina Litla likumu.
2. Nosauciet vienīgo kopīgo resursu mūsu organizācijā, par ko vairums piekristu, ka tas ir „vienmēr aizņemts“, un atrodiet tā faktisko izmantojuma skaitli.
3. Kā izskatītos mūsu caurlaidības diagramma, ja mēs to sadalītu veiksmes, neveiksmes un izlaišanas ātrumos pēdējam ceturksnim?
4. Ja mums šogad būtu jāpievieno kapacitāte tieši vienam kopīgam resursam, kuram un kādi pierādījumi to attaisnotu?

## Galvenie secinājumi

- **Litla likums**, nepabeigtais darbs ir vienāds ar ienākšanas ātrumu reiz cikla laiks, ir pierādījums, nevis heiristika, un tā ir lētākā pieejamā pārbaude, vai jūsu piegādes metrikas ir iekšēji konsekventas.
- **Gaidīšanas laiks aug strauji, nevis pakāpeniski, kad izmantojums tuvojas pilnai kapacitātei.** Uztveriet „vienmēr aizņemts“ kā brīdinājuma zīmi, nevis kompliments.
- Izsekojiet **ienākšanas ātrumu, veiksmes ātrumu, neveiksmes ātrumu un izlaišanas ātrumu** atsevišķi; to sajaukšana vienā caurlaidības skaitlī ir šīs tēmas galvenais manipulācijas vektors.
- Modelējiet daudzposmu cauruļvadu kā **rindu rindu** un ieguldiet posmā ar sliktāko augsta izmantojuma un augsta neveiksmes vai izlaišanas ātruma kombināciju, nevis posmā, ko vieglāk uzlabot.
- Dodiet priekšroku lētām, pieņemamām pārbaudēm, **Litla likumam un izmantojuma izsekošanai**, pār pilnu rindu simulāciju, ko dažas komandas uzturēs.

## Avoti un papildu literatūra

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
