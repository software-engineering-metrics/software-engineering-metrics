# 2.6 Cikla laiks un tā sastāvdaļas

## Pārskats un motivācija

**Cikla laiks** ir izmaiņas plūsmas laika (tēma 2.4) iekšēja sadalīšana tās veidojošajos inženierijas posmos: kodēšanas laikā, pārskatīšanas laikā, testēšanas laikā un izvietošanas laikā, dažkārt vēl sadalīts uzņemšanas laikā (cik ilgi izmaiņa gaida, pirms kāds sāk ar to strādāt) un aktīvajā laikā (cik ilgi tas prasa, kad kāds sāk). Kur plūsmas laiks dod vienu skaitli par to, cik ilgi izmaiņa ilgst no gala līdz galam cauri visai vērtības plūsmai, [cikla laiks](https://en.wikipedia.org/wiki/Cycle_time) pasaka, kurp šis laiks patiesībā iet, kad tas sasniedz inženieriju, kas ir diagnostikas slānis, par ko tēma 2.4 solīja, ka tas atrodas zem tās pašas kopsavilkuma skaitļa.

Šī atšķirība ir svarīga, jo „izpildes laiks ir pārāk garš“ pats par sevi nav rīcībspējīgs. Komandai, kuras izpildes laiku dominē kodēšanas laiks, nepieciešama cita iejaukšanās nekā komandai, kuras izpildes laiku dominē trīs dienu pārskatīšanas rinda, kam atkal vajadzīga cita iejaukšanās nekā komandai, kas lielāko daļu laika zaudē uz nestabilu, lēnu testu komplektu. Bez cikla laika sadalīšanas komandas mēdz minēt vājo posmu, un minējums ir nepareizs pietiekami bieži, lai nepareiza posma labošana izšķērdētu reālu piepūli, kamēr faktiskais ierobežojums paliek neskarts.

Lielām komandām cikla laika sadalīšana ir tas, kas pārvērš organizācijas mēroga izpildes laika regresiju no noslēpuma par konkrētu, risināmu problēmu. Kad desmitiem komandu dala kopīgu infrastruktūru, kopīgs pārskatīšanas vājais posms vai kopīgs lēns CI cauruļvads var identiski vilkt uz leju katras komandas izpildes laiku, un tikai starpkomandu cikla laika salīdzinājums atklāj šo kopīgo pirmcēloni, nevis katra komanda neatkarīgi minētu savu lokālo skaidrojumu.

## Galvenie principi

- **Cikla laiks izskaidro izpildes laiku; tas to neaizstāj.** Ziņojiet abus kopā, ar cikla laiku kā diagnostiku un izpildes laiku kā kopsavilkumu.
- **Gaidīšanas laiks parasti dominē pār aktīvo laiku.** Lielākā daļa kavējuma programmatūras piegādē nāk no darba, kas stāv dīkstāvē rindā, nevis no aktīvām pūlēm (tēma 2.5 to aptver tieši caur plūsmas efektivitāti).
- **Sadaliet pa posmiem, pirms ierosināt risinājumu.** Risinājums, kas vērsts uz nepareizo posmu, izšķērdē piepūli un var demoralizēt komandu, kurai lūgts „strādāt ātrāk“, kad reālais vājais posms bija citur.
- **Kopīgs vājais posms daudzās komandās ir platformas ieguldījuma iespēja**, nevis tikai atsevišķu komandu problēmu virkne.
- **Cikla laika dati ir pakļauti tiem pašiem manipulācijas riskiem kā plūsmas laiks** (tēma 2.4): vērojiet posmu robežas, kas kluši pārvietojas, lai glaimotu skaitlim.

## Ieteikumi

### Instrumentējiet katru posma robežu skaidri

Sadaliet izmaiņas ceļu nosauktos posmos ar skaidrām, instrumentējamām robežām: kodēšana (pirmā apņemšanās līdz izmaiņu pieprasījuma atvēršanai), uzņemšana (izmaiņu pieprasījuma atvēršana līdz pirmajai pārskatīšanai), pārskatīšana (pirmā pārskatīšana līdz apstiprinājumam) un izvietošana (apstiprinājums līdz produkcijai). Fiksējiet laika zīmogus katrai pārejai automātiski no versiju kontroles un CI/CD notikumiem, nevis no pašziņotas posmu izsekošanas, piemērojot to pašu instrumentēšanas pār pašziņošanu principu no tēmas 1.5.

### Nodaliet gaidīšanas laiku no aktīvā laika katrā posmā

Piemēram, pārskatīšanas ietvaros nodaliet laiku, ko izmaiņu pieprasījums stāv neaiztikts, gaidot, kad pārskatītājs sāks (gaidīšanas laiks), no laika, ko aktīva pārskatīšanas saruna prasa, kad tā sākas (aktīvais laiks). Šī atšķirība parasti atklāj, ka dominējošās izmaksas ir rindošanās, nevis pūles, kas norāda uz ļoti atšķirīgu risinājumu (vairāk pārskatītāju kapacitātes, labāki paziņojumi, mazāki izmaiņu pieprasījumi pārskatīšanai) nekā risinājums, kas vērsts uz pašu pārskatīšanas sarunu paātrināšanu.

### Meklējiet kopīgu vājo posmu, pirms diagnosticējat komandu pa komandai

Kad vairākas komandas parāda to pašu posmu kā savu dominējošo kavējumu, lēnu kopīgu CI cauruļvadu, pārslogotu kopīgu pārskatītāju kopu, retu kopīgu laidienu vilcienu, šis kopīgais cēlonis ir platformas līmeņa ieguldījuma iespēja, nevis nesaistītu lokālu problēmu virkne. Apkopojiet cikla laika datus pa komandām tieši, lai meklētu šo modeli, pirms pieņemat, ka katras komandas vājais posms ir unikāls šai komandai.

### Izmantojiet cikla laiku, lai noteiktu reālistiskus, posmam specifiskus uzlabojumu mērķus

Nevis viens „samazināt izpildes laiku par 20%“ mērķis, kas komandai nedod norādījumu, kur fokusēties, izmantojiet cikla laika sadalīšanu, lai noteiktu posmam specifisku mērķi: „samazināt mediāno pārskatīšanas gaidīšanas laiku no divām dienām līdz četrām stundām“. Konkrētu, uz posmu vērstu mērķi komandai ir gan vieglāk īstenot, gan vieglāk pārbaudīt, ka tas patiesi sasniegts ar reālu procesa izmaiņu, nevis nesaistītu nobīdi citur.

### Vērojiet posmu robežu manipulāciju

Tāpat kā plūsmas laika sākuma un beigu punkti var novirzīties (tēma 2.4), atsevišķas cikla laika posmu robežas var pārvietoties tā, lai glaimotu konkrēta posma skaitlim bez jebkāda reāla uzlabojuma, piemēram, atzīmējot pārskatīšanu kā „sāktu“ brīdī, kad pārskatītājs tiek piešķirts, nevis kad viņš patiesībā sāk lasīt izmaiņu. Periodiski auditējiet posmu robežu instrumentēšanu pret tās dokumentēto definīciju.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Rupja cikla laika sadale (divi vai trīs posmi) | Vienkārši instrumentēt un izskaidrot | Var nepietiekami precīzi norādīt faktisko vājo posmu, lai uz to rīkotos |
| Smalka cikla laika sadale (daudz posmu, gaidīšanas pret aktīvo sadalījums) | Precīza diagnostika, rīcībspējīgi posmam specifiski mērķi | Vairāk instrumentēšanas piepūles; vairāk skaitļu, ko uzturēt un izskaidrot |
| Komandu pa komandām cikla laika pārskats | Pielāgots katras komandas faktiskajai darbplūsmai | Var palaist garām kopīgu, starpkomandu vājo posmu, kas slēpjas aiz līdzīgiem lokāliem skaitļiem |
| Starpkomandu apkopots cikla laika pārskats | Atklāj kopīgus platformas līmeņa vājos posmus | Prasa standartizētas posmu definīcijas komandās, lai būtu jēgpilns |

Galvenā spriedze ir **diagnostikas precizitāte pret instrumentēšanas izmaksām**. Smalkāka cikla laika izsekošana dod rīcībspējīgāku diagnozi, bet maksā vairāk, lai izveidotu un uzturētu, un pievieno vairāk skaitļu, ko komandai jāsaprot un jāuzticas. Atrisiniet spriedzi, sākot rupji (kodēšana, pārskatīšana, izvietošana) un pievienojot smalkākus sadalījumus, gaidīšanas pret aktīvo laiku konkrētā posmā, tikai tad, kad šis posms ir apstiprināts kā patiess, atkārtots vājais posms, kas ir pūļu vērts papildu instrumentēšanas ieguldījumam.

## Jautājumi apspriešanai ar komandu

1. **Ja izpildes laiks šodien pasliktinātos, vai mēs varētu stundas laikā pateikt, kurš konkrētais posms bija atbildīgs, izmantojot datus, nevis minējumus?** Tas ir galvenais tests, vai jūsu cikla laika instrumentēšana patiesi kalpo savam diagnostikas nolūkam. Ja godīga atbilde ir nē, šo plaisu ir vērts aizvērt pirms nākamās regresijas.

2. **Mūsu dominējošajā vājā posmā cik daudz kavējuma ir gaidīšanas laiks pret aktīvo laiku?** Lielākā daļa komandu pieņem, ka aktīvās pūles ir ierobežojums, pirms to pārbauda, kad rindošanās parasti ir lielākās izmaksas. Izvelciet faktisko sadalījumu savam lēnākajam posmam un paskatieties, vai pieņēmums sakrīt.

3. **Vai vairākas komandas dala to pašu dominējošo vājā posma posmu, norādot uz platformas līmeņa, nevis komandas līmeņa risinājumu?** Apkopojiet savus cikla laika datus pa komandām un meklējiet šo modeli skaidri, pirms pieņemat, ka katras komandas lēnums ir lokāli izraisīts.

4. **Vai esam noteikuši posmam specifiskus uzlabojumu mērķus, vai tikai vienu kopējo izpildes laika mērķi bez norādījuma, kur fokusēties?** Neskaidrs mērķis atstāj komandu minot, kur ieguldīt piepūli; posmam specifisks mērķis to nedara. Pārbaudiet savus pašreizējos mērķus pret šo atšķirību.

5. **Vai kāda cikla laika posma robeža mūsu instrumentēšanā ir laika gaitā novirzījusies no savas dokumentētās definīcijas?** Posmu robežas ir pakļautas tai pašai definīcijas novirzei kā pats plūsmas laiks (tēma 2.4). Auditējiet nesenu posmu pāreju notikumu paraugu pret rakstisko definīciju.

6. **Kā uz pārskatīšanu orientēta kultūra pret uz uzticību orientētu kultūru atšķirīgi parādās mūsu cikla laika datos?** Komanda ar ļoti rūpīgu, daudzkārtēju pārskatīšanu parādīs garāku pārskatīšanas posma laiku nekā komanda, kas uzticas vienreizējam apstiprinājuma sapludinājumam; apspriediet, vai jūsu pašreizējais līdzsvars atspoguļo apzinātu izvēli vai nepārbaudītu noklusējumu.

## Nozaru skatījums

**Jaunuzņēmums.** Cikla laiku parasti dominē kodēšanas laiks, nevis pārskatīšanas vai izvietošanas posmi, vienkārši tāpēc, ka process ir minimāls. Kad komanda aug pāri saujiņai inženieru, sāciet vērot pārskatīšanas gaidīšanas laiku konkrēti, jo tas parasti ir pirmais posms, kas palēninās, kad vairāk cilvēku darbam jāiet cauri mazāk pieejamiem pārskatītājiem.

**Mazs uzņēmums.** Pamata versiju kontroles platformas analītika parasti atklāj pietiekami posmu līmeņa laikus (laiks līdz pirmajai pārskatīšanai, laiks līdz sapludināšanai) bez pielāgotas instrumentēšanas. Vispirms koncentrējieties uz pārskatīšanas posmu, jo tas ir visbiežākais agrīnais vājais posms un vieglāk labojams ar nelielu procesa izmaiņu, piemēram, pārskatītāju rotāciju.

**Liels uzņēmums.** Kopīgi vājie posmi desmitiem komandu ir izplatīti un augstas ietekmes, tos atrast: viena pārslogota kopīga CI rinda vai obligāts centrāls pārskatīšanas solis var kluši aplikt ar nodokli izpildes laiku visā organizācijā. Ieguldiet īpaši starpkomandu cikla laika apkopošanā, lai atklātu šos kopīgos ierobežojumus, nevis atstātu katru komandu diagnosticēt neatkarīgi.

**Valsts sektors.** Cikla laika dati ir spēcīgs, konkrēts rīks procesa modernizācijas pamatošanai skeptiskām ieinteresētajām pusēm, jo „pārskatīšanas gaidīšanas laiks vidēji ir četras dienas viena vājā posma apstiprināšanas lomas dēļ“ ir daudz pārliecinošāks, konkrētāks gadījums ieguldījumam nekā abstrakts apgalvojums „mūsu process ir lēns“.

## Piemēri

**Uzņēmums.** Mākoņinfrastruktūras uzņēmuma inženierijas vadība pamanīja, ka izpildes laiks lēnām pieaug gandrīz katrā komandā vienlaikus. Starpkomandu cikla laika apkopošana atklāja, ka pārskatīšanas gaidīšanas laiks, nevis aktīvais pārskatīšanas laiks, bija dominējošais un kopīgais cēlonis: neliela, centralizēta drošības pārskatīšanas komanda bija kļuvusi par vājo posmu, kad to apstiprinājumu prasošo komandu skaits auga ātrāk par pašu komandu. Plašāka drošības sertificētu pārskatītāju kopas paplašināšana un apmācība, nevis atsevišķu komandu lūgšana kaut kā kodēt vai testēt ātrāk, atrisināja kopīgo vājo posmu un viena ceturkšņa laikā atgrieza izpildes laiku uz leju visās komandās.

**Valsts sektors.** Kādas štata valdības digitālo pakalpojumu komanda atradās spiedienā samazināt izpildes laiku un sākotnēji atbildēja, lūdzot inženierus strādāt ātrāk, dabisks, bet galu galā nenoderīgs instinkts. Cikla laika sadalīšana parādīja, ka aktīvais kodēšanas laiks gadu no gada bija mainījies tikai nedaudz; gandrīz visa regresija nāca no augošas rindas obligātā arhitektūras pārskatīšanas posmā, kas bija ieviests astoņpadsmit mēnešus iepriekš kā atbilstības pasākums. Komanda pārprojektēja šo pārskatīšanu uz vieglāku, uz risku balstītu procesu zema riska izmaiņām, būtiski samazinot pārskatīšanas gaidīšanas laiku, vienlaikus saglabājot pilnu pārskatīšanas stingrību patiesi augsta riska izmaiņām.

## Biznesa pamatojums: motivācija, ROI un TCO

Cikla laika sadalīšanas atdeve ir mērķtiecīgs, efektīvs ieguldījums: organizācija, kas precīzi zina, kurš posms ir vājais posms, var labot šo konkrēto posmu, nevis izklāt piepūli plānu pa visu procesu cerībā, ka kaut kas palīdzēs. Drošības pārskatīšanas piemērs iepriekš ir tipisks: precīzi mērķēts risinājums, viena konkrēta vājā posma resursa paplašināšana, atrisināja organizācijas mēroga problēmu daudz lētāk, nekā to būtu izdarījusi plaša, nefokusēta iniciatīva „paātrināt piegādi“.

Kopējās īpašumtiesību izmaksas ir instrumentēšanas piepūle, lai uzticami fiksētu posmu līmeņa laika zīmogus, un pastāvīgā disciplīna periodiski auditēt posmu robežas attiecībā uz novirzi. Šīs izmaksas ir vērtas, jo alternatīva, vājo posmu minēšana un nepareiza posma labošana, laika gaitā izšķērdē daudz vairāk inženierijas piepūles nekā pati instrumentēšana maksā.

## Antimodeļi un lamatas

- **Reaģēšana uz izpildes laika regresiju bez cikla laika diagnostikas:** bieži noved pie nepareiza posma labošanas.
- **Pieņēmums, ka aktīvās pūles, nevis gaidīšanas laiks, ir dominējošās izmaksas:** parasti nepareizi; rindošanās dominē lielākajā daļā reālu piegādes cauruļvadu (tēma 2.5).
- **Kopīga, starpkomandu vājā posma palaišana garām, pārskatot cikla laiku tikai komandu pa komandām:** atstāj augstas ietekmes platformas risinājumu neatklātu.
- **Neskaidra kopēja izpildes laika mērķa noteikšana bez posmam specifiskiem norādījumiem:** atstāj komandas minot, kur fokusēt piepūli.
- **Posmu robežu definīcijas novirze:** glaimo konkrēta posma skaitlim bez reāla uzlabojuma.
- **Katra iespējamā smalkā posma instrumentēšana, pirms apstiprināts, ka kāds no tiem ir patiess vājais posms:** izšķērdē instrumentēšanas piepūli detaļām, kas vēl neinformē lēmumu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Cikla laiks netiek sadalīts vispār; komandas min vājos posmus, kad izpildes laiks pasliktinās.
- **2. līmenis, Attīstība:** Dažas komandas neformāli izseko rupju posmu laiku, bet nav konsekventas instrumentēšanas vai starpkomandu salīdzinājuma.
- **3. līmenis, Standartizācija:** Posmu robežas tiek konsekventi instrumentētas visā organizācijā, ar gaidīšanas laiku, kas atdalīts no aktīvā laika dominējošajos vājo posmu posmos.
- **4. līmenis, Pārvaldība:** Starpkomandu cikla laika apkopošana aktīvi atklāj kopīgus vājos posmus; posmam specifiski uzlabojumu mērķi aizstāj neskaidrus kopējos izpildes laika mērķus.
- **5. līmenis, Orķestrēšana:** Cikla laika dati tieši virza platformas ieguldījumu prioritizāciju, un organizācija var norādīt uz konkrētiem, mērķtiecīgiem risinājumiem, paplašinātu pārskatīšanas kopu, ātrāku kopīgo cauruļvadu, kas izmērāmi uzlaboja izpildes laiku daudzās komandās vienlaikus.

## Idejas diskusijai

1. Kurš ir mūsu pašreizējais dominējošais vājais posms un cik pārliecināti mēs esam par šo atbildi?
2. Cik daudz šī vājā posma laika ir gaidīšanas laiks pret aktīvo laiku?
3. Vai kādas no mūsu komandām dala to pašu vājo posmu, kas norāda uz platformas līmeņa risinājumu?
4. Kad mēs pēdējo reizi noteicām posmam specifisku, nevis kopēju piegādes uzlabojuma mērķi?
5. Vai posma robežas definīcija mūsu rīkos kādreiz ir mainījusies bez dokumentācijas?

## Galvenie secinājumi

- Cikla laiks **sadala plūsmas laiku** inženierijas posmos, kodēšana, pārskatīšana, testēšana, izvietošana, un ir diagnostikas slānis zem šī kopsavilkuma skaitļa.
- Nodaliet **gaidīšanas laiku no aktīvā laika** katrā posmā; rindošanās parasti dominē pār aktīvajām pūlēm (tēma 2.5).
- Meklējiet **kopīgus vājos posmus pa komandām**, pirms pieņemat, ka palēnināšanās ir komandai specifiska; kopīgs cēlonis bieži ir platformas ieguldījuma iespēja.
- Nosakiet **posmam specifiskus uzlabojumu mērķus**, nevis neskaidrus kopējos mērķus, lai komandas precīzi zinātu, kur fokusēties.
- Posmu robežas ir pakļautas tam pašam **definīcijas novirzes** riskam kā pats plūsmas laiks; auditējiet tās periodiski.
- Tēma 2.7 dod pamatā esošo matemātiku, Litla likumu, kāpēc nepabeigtais darbs un cikla laiks kustas kopā.

## Avoti un papildu literatūra

- *The Principles of Product Development Flow*, Donald G. Reinertsen (rindu teorija un partijas lieluma argumentācija, kas ir cikla laika analīzes pamatā).
- *Actionable Agile Metrics for Predictability*, Daniel S. Vacanti (cikla laika un uz plūsmu balstīta mērīšana programmatūras piegādei).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (izpildes laiks un tā saistība ar piegādes sniegumu).
- *The Goal*, Eliyahu M. Goldratt (ierobežojumu teorija un princips atrast un labot faktisko vājo posmu, nevis optimizēt visur).
