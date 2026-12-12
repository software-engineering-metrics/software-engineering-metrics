# 1.5 Datu avoti un instrumentēšana

## Pārskats un motivācija

Metrika ir tikai tik uzticama, cik dati zem tās, un lielākā daļa metriku programmu iegulda daudz vairāk pūļu informācijas paneļu projektēšanā nekā to barojošā cauruļvada pārbaudē. Tas ir otrādi. Skaisti izstrādāta diagramma, kas balstīta uz nekonsekventu, pašziņotu vai kluši bojātu instrumentēšanu, ir sliktāka nekā nekāda diagramma, jo tā izskatās autoritatīva, būdama nepareiza. Šī tēma ir par neglamūrīgo pamatu, ko pārējā grāmata pieņem: no kurienes inženierijas dati patiesībā nāk, kad uzticēties automatizētai instrumentēšanai, nevis pašziņošanai, un datu kvalitātes kļūmēm, kas kluši padara metriku nederīgu, pirms kāds to pamana.

Programmatūras inženierijas dati nāk no nedaudziem avotu veidiem, katram ar atšķirīgām uzticamības īpašībām. Versiju kontrole un [CI/CD](https://en.wikipedia.org/wiki/CI/CD) cauruļvadi ģenerē objektīvus, ar laika zīmogu apzīmētus, grūti viltojamus ierakstus par to, kas patiesībā notika. Problēmu izsekotāji un projektu vadības rīki ģenerē ierakstus, kas ir atkarīgi no cilvēkiem, kuri pareizi un savlaicīgi atjaunina stāvokli, ko viņi bieži dara nekonsekventi. Aptaujas ģenerē pašziņotus datus, kas ir nenovērtējami lietām, ko neviena sistēma nevar novērot, piemēram, apmierinātībai, bet ir pakļauti atsaukšanas aizspriedumiem un sociālās vēlamības efektiem. Novērojamības platformas ģenerē sistēmas līmeņa telemetriju, kas ir objektīva, bet aptver tikai to, kas tika instrumentēts. Zināt, no kuras kategorijas nāk konkrētas metrikas dati, pasaka, cik daudz tiem uzticēties un uz kādiem kļūmju veidiem raudzīties.

Uzņēmumu un valsts mērogā datu kvalitātes problēmas saasinās, jo attālums starp datu izcelsmi un to galīgo lietojumu informācijas panelī aug cauri vairākām sistēmām, integrācijām un transformācijām. Lauks, kas avota sistēmā nozīmē vienu lietu, līdz ziņošanas slānim var nozīmēt kaut ko smalki citādu, un neviens lejup pa straumi to nepamana, jo skaitlis joprojām izskatās ticams. Pareiza instrumentēšana ir mazāk aizraujoša nekā pareizas sistēmas, bet tā ir pamats, uz kura balstās viss pārējais šajā grāmatā.

## Galvenie principi

- **Dodiet priekšroku instrumentēšanai pār pašziņošanu, kur vien sistēma var novērot notikumu tieši.** Izvietošanas laika zīmogs no cauruļvada ir uzticamāks nekā komandas pašziņots izvietošanu skaits.
- **Izmantojiet pašziņošanu tikai tam, ko nevar novērot tieši.** Apmierinātībai, uztvertajai berzei un labklājībai nav ierakstu sistēmas aizstājēja; jautājiet tieši un labi izstrādājiet aptauju (tēma 3.7). Rezervējiet pašziņošanu tieši šai kategorijai.
- **Katras metrikas datiem ir avota sistēma, vākšanas metode un zināms kļūmes veids.** Dokumentējiet visus trīs, ne tikai definīciju.
- **Datu kvalitāte kluši noārdās.** Cauruļvads, kas pirms gada darbojās pareizi, šodien var būt kluši bojāts, un informācijas panelis turpinās attēlot nepareizu skaitli bez sūdzībām.
- **Instrumentējiet patiesības punktā, nevis pēc tulkojuma.** Katrs lēciens starp notikumu un informācijas paneli ir iespēja nozīmei novirzīties.

## Ieteikumi

### Piesaistiet katru metriku tās faktiskajai avota sistēmai, pirms tai uzticaties

Katrai informācijas paneļa metrikai nosauciet konkrēto sistēmu, kas ģenerē pamatā esošo notikumu: CI/CD cauruļvads izvietošanas notikumiem, versiju kontroles resursdators apņemšanās un sapludināšanas notikumiem, incidentu izsekotājs pārtraukumu ierakstiem, aptauju platforma pašziņotai apmierinātībai. Ja nevarat nosaukt precīzo sistēmu, jūs patiesībā nezināt, no kurienes skaitlis nāk, un nevarat novērtēt tā uzticamību. Šī piesaiste ir priekšnoteikums pārvaldības hartai tēmā 1.4, nevis atsevišķs vingrinājums.

### Instrumentējiet notikumā, nevis ziņojumā

Visuzticamākie dati notikumu fiksē automātiski tā rašanās brīdī: cauruļvads reģistrē izvietošanu tai pašā mirklī, kad tā pabeidzas, versiju kontroles sistēma reģistrē sapludināšanu tai pašā mirklī, kad tā nosēžas. Dati, kas atkarīgi no tā, ka cilvēks atceras vēlāk atjaunināt statusa lauku, atzīmējot biļeti kā „izdarītu“, manuāli reģistrējot izvietošanu izklājlapā, zaudē precizitāti, jo tālāk tie atrodas no faktiskā notikuma un jo aizņemtāks kļūst atbildīgais cilvēks. Kur vien pastāv automatizēts notikums, dodiet tam priekšroku pār cilvēka ziņotu aizstājēju tam pašam faktam.

### Rezervējiet aptaujas tam, ko var pateikt tikai cilvēks

Dažas lietas patiesi nevar novērot no sistēmas telemetrijas: vai inženieris uzskata savu darbu par jēgpilnu, vai process šķiet nomākts, vai pieaug izdegšanas risks. Tām jāvaicā tieši, un labi izstrādāta aptauja (tēma 3.7 aptver mehāniku) ir pareizais rīks. Kļūda ir izmantot pašziņošanu lietām, ko sistēma varētu novērot tieši, lūdzot inženierus novērtēt pašiem savu izvietošanas biežumu, nevis ņemot to no cauruļvada, kas ievieš nevajadzīgu troksni un aizspriedumus datos, kas varēja būt objektīvi.

### Iebūvējiet datu kvalitātes pārbaudes pašā cauruļvadā

Uztveriet metriku cauruļvadus ar tādu pašu stingrību kā produkcijas kodu: pievienojiet automatizētas pārbaudes, kas atzīmē, kad avots pārstāj sūtīt datus, kad lauka sadalījums negaidīti mainās vai kad skaits negaidīti nokrītas līdz nullei. Informācijas panelis, kas kluši attēlo novecojušus vai bojātus datus tā, it kā tie būtu aktuāli, ir sliktāks nekā informācijas panelis, kas redzami rāda „dati nav pieejami“, jo pirmais neredzami erodē uzticību, kamēr otrais vismaz stāsta patiesību par savu ierobežojumu.

### Dokumentējiet vākšanas metodi līdzās definīcijai

Metrikas definīcija („izmaiņu izpildes laiks“) nav pilnīga bez tās vākšanas metodes (mērīts no pirmā apņemšanās laika zīmoga versiju kontrolē līdz izvietošanas laika zīmogam produkcijā cauruļvadā, izņemot ātro labojumu zarus). Divas komandas ar vienu un to pašu definīciju, bet atšķirīgām vākšanas metodēm joprojām radīs nesalīdzināmus skaitļus. Ierakstiet abus metriku hartā no tēmas 1.4 un uztveriet jebkura no tiem maiņu kā maiņu, kurai nepieciešams tāds pats dokumentēts pārskats.

## Kompromisi: priekšrocības un trūkumi

| Avota veids | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Automatizēta cauruļvadu instrumentēšana (CI/CD, versiju kontrole) | Objektīva, ar laika zīmogu, grūti viltojama, zems pastāvīgais darbs | Prasa iepriekšēju inženierijas ieguldījumu, lai izveidotu un uzturētu |
| Problēmu izsekotāja un projektu vadības dati | Plaši pieejami, komandām pazīstami | Atkarīgi no cilvēku rūpības; bieži nekonsekventi starp komandām |
| Aptaujas un pašziņošana | Vienīgais avots subjektīvai pieredzei (apmierinātība, labklājība) | Atsaukšanas aizspriedumi, sociālās vēlamības aizspriedumi, atbilžu nogurums |
| Novērojamības un telemetrijas platformas | Bagāts, reāllaika, sistēmas līmeņa signāls | Aptver tikai to, kas tika skaidri instrumentēts; mērogā var būt dārgs |

Galvenā spriedze ir **objektivitāte pret aptvērumu**. Automatizēta instrumentēšana ir visuzticamākais avots, bet nevar novērot subjektīvu pieredzi vispār, savukārt aptaujas var sasniegt tieši to, ko automatizācija nevar, bet nes reālu aizspriedumu risku. Atrisiniet spriedzi, izmantojot automatizētu instrumentēšanu, kur vien notikumu var novērot tieši, un rezervējot pašziņošanu īpaši un tikai tam, kam patiesi nepieciešams jautāt cilvēkam, nekad kā slinku aizstājēju datiem, ko sistēma varēja nodrošināt.

## Jautājumi apspriešanai ar komandu

1. **Vai mūsu piecām svarīgākajām metrikām varam nosaukt precīzu avota sistēmu un vākšanas metodi katrai, vai mēs pieņemam definīciju, nezinot, no kurienes dati patiesībā nāk?** Tā ir pārsteidzoši bieža plaisa: metrika tiek pieņemta no sistēmas vai pārdevēja noklusējuma informācijas paneļa, un neviens pašreizējā komandā patiesībā nezina, kura sistēma ģenerē pamatā esošos datus vai kā. Izsekojiet katru līdz tās izcelsmei kā grupas vingrinājumu.

2. **Kuras no mūsu metrikām paļaujas uz pašziņošanu lietai, ko sistēma varētu novērot tieši, un kas būtu vajadzīgs, lai aizstātu šo pašziņošanu ar reālu instrumentēšanu?** Pašziņoti izvietošanu skaiti, pašziņotas nostrādātās stundas un paša novērtēts cikla laiks ir bieži piemēri nepareiza datu avota izmantošanai lietai, ko automatizācija varētu fiksēt uzticamāk. Identificējiet tos un prioritizējiet augstāko likmju aizstāšanu.

3. **Kā mēs zinātu, ja kāds no mūsu datu cauruļvadiem kluši salūztu?** Lielākā daļa organizāciju atklāj bojātu metriku cauruļvadu tikai tad, kad kāds pamana, ka skaitlis izskatās neticams, un tas var aizņemt mēnešus. Apspriediet, vai kādam no jūsu cauruļvadiem šodien ir automatizētas veselības pārbaudes un, ja nē, kuriem tās visvairāk vajadzīgas vispirms.

4. **Kur tulkojums starp sistēmām ir mainījis metrikas nozīmi, neviens to apzināti nelemjot?** Lauks, kas avota sistēmā nozīmē vienu lietu, pēc integrācijas vai migrācijas var nozīmēt kaut ko smalki citādu, un iegūtais skaitlis var izskatīties ticams, būdams nepareizs. Izejiet cauri savas visnozīmīgākās metrikas pilnam datu ceļam un meklējiet tulkošanas punktus.

5. **Vai mūsu metriku hartā dokumentējam vākšanas metodes, ne tikai definīcijas?** Divas komandas var dalīties metrikas nosaukumā un definīcijā, aprēķinot to no atšķirīgām vākšanas metodēm, radot skaitļus, kas patiesībā nav salīdzināmi. Auditējiet hartu paraugu pret šo konkrēto plaisu.

6. **Kā mēs atšķiram patiesu tendenci no datu kvalitātes artefakta, kad skaitlis negaidīti kustas?** Pēkšņa metrikas nobīde bieži ir pirmā pazīme vai nu reālām izmaiņām, vai bojātam cauruļvadam, un to atšķiršanai jāzina datu avots pietiekami labi, lai ātri izmeklētu. Apspriediet savas komandas faktisko procesu pēdējai neizskaidrotai metrikas nobīdei, ar kuru saskārāties.

## Nozaru skatījums

**Jaunuzņēmums.** Ar nelielu steku lielāko daļu jūsu metriku var iegūt tieši no jūsu CI/CD nodrošinātāja, versiju kontroles resursdatora un viegla aptauju rīka, neveidojot pielāgotus cauruļvadus. Risks ir izlaist pat pamata veselības pārbaudes, jo komanda kustas ātri; piecu minūšu automatizēta pārbaude, ka datu avots joprojām sūta notikumus, ir lēta apdrošināšana pret kluso aklo lidojumu.

**Mazs uzņēmums.** Balstieties uz savu esošo rīku iebūvēto ziņošanu, nevis būvējiet pielāgotus datu cauruļvadus, ko jums nav spēju uzturēt. Esiet skaidri, kuri skaitļi nāk no automatizētām sistēmām un kuri ir novērtējumi, ko kāds ievada izklājlapā, jo abiem ir ļoti atšķirīga uzticamība, pat ja tie nonāk vienā lapā.

**Liels uzņēmums.** Datu kvalitātes problēmas saasinās pa integrācijām, migrācijām un uzņēmumvienību robežām. Ieguldiet centralizētos, labi uzraudzītos datu cauruļvados savām nozīmīgākajām metrikām, izveidojiet automatizētas datu kvalitātes pārbaudes kā standarta praksi un auditējiet vākšanas metodes, ne tikai definīcijas, ikreiz, kad salīdzināt metrikas starp uzņēmumvienībām.

**Valsts sektors.** Datu izcelsmei var būt juridisks un audita svars: publicētam darbības rādītājam var būt jāiztur ārējs audits ne tikai tā vērtībai, bet visai tā vākšanas ķēdei. Dokumentējiet datu izcelsmi skaidri, saglabājiet vēsturiskos vākšanas metožu ierakstus pat pēc metodoloģijas maiņas un esiet gatavi parādīt tieši, kā skaitlis tika radīts, ne tikai ko tas šobrīd rāda.

## Piemēri

**Uzņēmums.** Finanšu pakalpojumu uzņēmuma inženierijas vadība divus gadus bija sekojusi „izmaiņu izpildes laikam“, pirms atklāja, ka datu cauruļvada migrācija astoņpadsmit mēnešus iepriekš bija kluši pārslēgusi laika zīmoga avotu no pirmās apņemšanās uz izmaiņu pieprasījuma izveidi, saīsinot šķietamo izpildes laiku vidēji par vairākām stundām katrā komandā, neviens to nepamanot vai neapstiprinot. Labojums ieviesa datu kvalitātes pārbaudi, kas salīdzina katras metrikas sadalījumu nedēļu no nedēļas un atzīmē statistiski neparastas nobīdes cilvēka pārskatīšanai, pieķerot vēl divas klusas cauruļvada problēmas nākamā gada laikā.

**Valsts sektors.** Transporta aģentūras publiski redzamais pakalpojumu uzticamības informācijas panelis balstījās uz automatizētu sensoru telemetrijas un manuāli ievadītu incidentu ziņojumu no reģionālajiem birojiem sajaukumu. Audits atklāja, ka reģioni ar mazāku personāla kapacitāti sistemātiski nepietiekami ziņoja par nelieliem incidentiem, nevis negodīguma dēļ, bet vienkārši tāpēc, ka manuāla ievade sacentās par laiku ar steidzamāku darbu, kas nozīmēja, ka publicētais uzticamības rādītājs bija labāks par realitāti tieši tajos reģionos, kuri vismazāk varēja atļauties, lai nepietiekami finansēta apkope paliktu nepamanīta. Aģentūras labojums aizstāja manuālu incidentu ievadi ar automatizētu sensoru iedarbinātu reģistrēšanu, kur iespējams, un pievienoja dokumentētu manuālās ziņošanas aptvēruma novērtējumu līdzās publicētajam rādītājam.

## Biznesa pamatojums: motivācija, ROI un TCO

Stabilas instrumentēšanas atdeve ir pārliecība: vadības komanda, kas uzticas saviem datiem, var uz tiem rīkoties izlēmīgi, savukārt komanda, kuru ir apdedzis kluši bojāts cauruļvads, sāk apšaubīt katru skaitli, kas palēnina katru lēmumu, kas atkarīgs no metrikām. Šis pārliecības zaudējums ir dārgs un grūti labojams, bieži aizņemot daudz ilgāk, lai atjaunotu, nekā maksātu sākotnējais instrumentēšanas ieguldījums.

Labas instrumentēšanas kopējās īpašumtiesību izmaksas ietver iepriekšējo inženierijas darbu uzticamu cauruļvadu veidošanai un datu kvalitātes uzraudzības pastāvīgās izmaksas, abas ir viegli nepietiekami finansēt, jo neviena neveido savu redzamu informācijas paneļa elementu. Šis nepietiekamais ieguldījums ir viltus ekonomija: izmaksas par kluši bojāta cauruļvada atklāšanu pēc mēnešiem lēmumu, kas pieņemti uz slikta datu pamata, ir daudz augstākas nekā izmaksas par veselības pārbaužu izveidi, kas to būtu pieķērušas pirmajā dienā.

## Antimodeļi un lamatas

- **Uzticēšanās skaitlim, nezinot tā avota sistēmu:** metrika, pieņemta no sistēmas vai pārdevēja noklusējuma, kad neviens neizseko, no kurienes dati patiesībā nāk.
- **Pašziņošana tam, ko sistēma varēja novērot tieši:** ievieš nevajadzīgu troksni un aizspriedumus datos, kas varēja būt objektīvi.
- **Nav automatizētu datu kvalitātes pārbaužu metriku cauruļvadam:** kluši bojāts cauruļvads var attēlot nepareizus skaitļus mēnešiem nepamanīts.
- **Dokumentēt tikai definīciju, nevis vākšanas metodi:** divas komandas ar vienu un to pašu metrikas nosaukumu joprojām var aprēķināt nesalīdzināmus skaitļus.
- **Informācijas panelis, kas attēlo „0“ vai novecojušus datus kā aktuālus, bez norādes uz avota kļūmi:** sliktāk nekā redzams ziņojums „dati nav pieejami“.
- **Nepietiekami nodrošināti reģioni vai komandas sistemātiski nepietiekami ziņo manuālās ievades sloga dēļ:** datu kvalitātes plaisa, kas korelē tieši ar jomām, kurām vajag vislielāko uzmanību.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Neviens nevar uzticami izsekot metriku līdz tās avota sistēmai; cauruļvadiem nav veselības pārbaužu un kļūmes paliek nepamanītas.
- **2. līmenis, Attīstība:** Dažām metrikām ir dokumentēti avoti, bet vākšanas metodes ir nekonsekventas un datu kvalitātes pārbaudes ir labākajā gadījumā ad hoc.
- **3. līmenis, Standartizācija:** Katra pārvaldītā metrika dokumentē savu avota sistēmu un vākšanas metodi; automatizētiem cauruļvadiem dod priekšroku pār pašziņošanu, kur vien notikumu var novērot tieši.
- **4. līmenis, Pārvaldība:** Automatizētas datu kvalitātes pārbaudes uzrauga katru nozīmīgu cauruļvadu, atzīmē anomālijas pārskatīšanai, un datu izcelsme ir dokumentēta un auditējama.
- **5. līmenis, Orķestrēšana:** Organizācija uztver datu kvalitāti kā pirmās šķiras inženierijas disciplīnu ar savu uzraudzību un incidentu reaģēšanu un pēc pieprasījuma var parādīt pilnu izcelsmi jebkurai publicētai metrikai.

## Idejas diskusijai

1. Vai mēs varētu izsekot savas trīs svarīgākās metrikas līdz precīzam to avota sistēmai tūlīt, dzīvi, šajā sanāksmē?
2. Kuras no mūsu pašreizējām metrikām paļaujas uz pašziņošanu lietai, ko sistēma varētu izmērīt tieši?
3. Vai kādam no mūsu metriku cauruļvadiem šodien ir automatizētas veselības pārbaudes?
4. Kad mēs pēdējo reizi atklājām kluši bojātu datu cauruļvadu un cik ilgi tas bija nepareizs?
5. Kur manuāla datu ievade rada plaisu starp ziņoto un faktisko realitāti?

## Galvenie secinājumi

- Dodiet priekšroku **automatizētai instrumentēšanai** pār pašziņošanu, kur vien sistēma var novērot notikumu tieši; rezervējiet pašziņošanu patiesi subjektīvai pieredzei.
- Katrai metrikai vajadzīga dokumentēta **avota sistēma un vākšanas metode**, ne tikai definīcija.
- Datu kvalitāte **kluši noārdās**; iebūvējiet automatizētas pārbaudes pašā cauruļvadā, nevis atklājiet bojājumus nejauši.
- Instrumentējiet **notikumā**, nevis pēc tulkojuma, lai samazinātu novirzi starp notikušo un to, ko rāda informācijas panelis.
- Kluši bojāta cauruļvada cena, mēnešiem pieņemti lēmumi uz slikta datu pamata, ievērojami pārsniedz to veselības pārbaužu cenu, kas to būtu pieķērušas.

## Avoti un papildu literatūra

- *Observability Engineering*, Charity Majors, Liz Fong-Jones un George Miranda (instrumentēšanas un telemetrijas projektēšanas principi).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (instrumentēšanas pieeja aiz DORA metrikām).
- *Data Quality: The Accuracy Dimension*, Jack E. Olson (datu kvalitātes jēdzieni, kas piemērojami metriku cauruļvadiem).
- *How to Measure Anything*, Douglas W. Hubbard (mērīšanas metodes lielumiem, kurus šķiet grūti novērot tieši).
