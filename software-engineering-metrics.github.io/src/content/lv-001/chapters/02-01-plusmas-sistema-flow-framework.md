# 2.1 Flow Framework (plūsmas sistēma)

## Pārskats un motivācija

**Flow Framework** ir vadības un strukturāls modelis, ko izveidoja Miks Kersens (Mik Kersten) un publicēja savā 2018. gada grāmatā *Project to Product*. Tas pastāv, lai atbildētu uz jautājumu, uz ko tīras cauruļvada metrikas nevar atbildēt: ne tikai cik ātri un cik droši kods pārvietojas no apņemšanās līdz produkcijai, bet kāda veida vērtība vispār plūst caur cauruļvadu un vai šis sastāvs atspoguļo biznesa faktisko stratēģiju. Sistēma uztver programmatūras piegādi kā **[vērtības plūsmu](https://en.wikipedia.org/wiki/Value_stream)**, darbību secību no gala līdz galam, kas pārvērš ideju par vērtību, ko klients saņem, tieši aizgūstot no Lean ražošanas vērtības plūsmas kartēšanas tradīcijas.

Šī grāmata izmanto Flow Framework kā 2. daļas organizējošo struktūru. Tēma 2.2 ievieš tās četrus plūsmas elementus, tēmas 2.3 un 2.4 ievieš tās piecas plūsmas metrikas, tēma 2.8 izseko šīs metrikas līdz izcelsmei klasiskajā Lean vērtības plūsmas kartēšanā, un tēma 2.10 aptver DORA metrikas kā šaurāku, uz cauruļvadu vērstu atsauces sistēmu, ar ko šī daļa vairs nesāk. Tā ir apzināta izvēle, nevis DORA pētījumu noraidīšana. DORA mēra sistēmas caurlaidību un stabilitāti ar patiesu statistisko stingrību, bet klusē par jautājumu, kas biznesa vadītājam rūp visvairāk: no visa, ko inženierijas organizācija šoreiz piegādāja, cik daudz bija jauna klienta vērtība un cik kluši patērēja defektu labošana, riska pārvaldība vai parāda atmaksa. Flow Framework pastāv tieši, lai šo sastāvu padarītu redzamu.

Lielām komandām šī atšķirība nav akadēmiska. Platformas organizācija, kas vada desmitiem vērtības plūsmu, var uzrādīt izcilus DORA skaitļus, ātru, biežu, stabilu izvietošanu, kamēr tās faktiskā produkta izvade ir kluši novirzījusies gandrīz uz tīru uzturēšanas darbu, modelis, kas ir neredzams informācijas panelim, kas mēra tikai cauruļvada mehāniku. Uzņēmumu un valsts organizācijām, kurām jāpamato inženierijas ieguldījums ieinteresētajām pusēm, kas domā biznesa, nevis cauruļvada terminos, vajadzīga vārdnīca, kas savieno piegādes aktivitāti ar stratēģisko nolūku. To šī sistēma sniedz.

## Galvenie principi

- **Vērtības plūsma ir mērīšanas vienība, nevis komanda vai cauruļvads.** Tā aptver no klienta vai biznesa vajadzības līdz piegādātajam rezultātam, šķērsojot jebkuras komandu robežas, ko darbs patiesībā šķērso.
- **Plūsmas elementi padara „ko“ redzamu, ne tikai „cik ātri“.** Tēmas 2.2 četras kategorijas, funkcijas, defekti, riski un parāds, pārvērš netiešu prioritizācijas lēmumu par skaidru, izmērāmu.
- **Kapacitātes sadale starp plūsmas elementiem ir nulles summas.** Vairāk kapacitātes, kas iztērēta vienam elementa veidam, nozīmē mazāk kapacitātes pārējiem; sistēma šo kompromisu padara redzamu, nevis atstāj netiešu.
- **Piecas plūsmas metrikas atbild uz biznesa jautājumiem, ne tikai inženierijas.** Tās ir izstrādātas, lai tās uzrādītu netehniskam ieinteresētajam, nevis turētu inženierijas komandas iekšienē.
- **Vērtības plūsmas pārvaldībai jābūt nepārtrauktai, nevis vienreizējam kartēšanas vingrinājumam.** Statiskas vērtības plūsmas kartes noveco; sistēma ir veidota, lai to instrumentētu no rīkiem, ko komandas jau lieto.

## Ieteikumi

### Kartējiet savu vērtības plūsmu, pirms kaut ko instrumentējat

Pirms pieņemat jebkuru plūsmas metriku, izejiet faktisko ceļu, ko darba vienība veic no biznesa vajadzības identificēšanas līdz brīdim, kad klients saņem vērtību, nosaucot katru posmu un katru nodošanu starp komandām. Tas ir klasiskais [vērtības plūsmas kartēšanas](https://en.wikipedia.org/wiki/Value_stream_mapping) vingrinājums, pielāgots no Lean ražošanas, un tā izlaišana ir visbiežākais iemesls, kāpēc Flow Framework ieviešana rada skaitļus, kuriem neviens neuzticas: metrikas, kas aprēķinātas pret nepārbaudītu, neformāli saprastu procesu, reti atbilst tam, kas patiesībā notiek.

### Savienojiet plūsmas metrikas ar rīkiem, ko jūsu komandas jau lieto

Flow Framework ir veidota nepārtrauktai, automatizētai vērtības plūsmas pārvaldībai, nevis periodiskam manuālam kartēšanas vingrinājumam. Integrējiet plūsmas elementu izsekošanu tieši rīkos, caur kuriem darbs jau plūst, Jira, Azure DevOps, GitHub, nevis būvējiet paralēlu izsekošanas sistēmu, ko komandām jāatjaunina ar roku. Plūsmas elementa stāvoklim jāatjaunojas pašam, kad pārvietojas pamatā esošā biļete vai izmaiņu pieprasījums, tā pati instrumentēšana pār pašziņošanu disciplīna, ko tēma 1.5 iesaka katrai šīs grāmatas metrikai.

### Uzrādiet plūsmas sadalījumu tieši biznesa ieinteresētajām pusēm, ne tikai inženierijas vadībai

Lielākā palaistā iespēja ar šo sistēmu ir uztvert to kā iekšēju inženierijas rīku. Plūsmas sadalījums, darba proporcija, kas iet funkcijām pret defektiem, riskam un parādam (tēma 2.3), ir īpaši izstrādāts, lai būtu saruna ar produkta un biznesa vadību, jo tas padara netiešu prioritizācijas lēmumu, cik daudz kapacitātes iet jaunai vērtībai pret gaismas uzturēšanu, skaidru un apspriežamu, nevis pieņemtu.

### Uztveriet četrus plūsmas elementus kā īstu taksonomiju, nevis formalitāti

Pieprasiet, lai katra darba vienība tiktu klasificēta tieši vienā no četriem plūsmas elementu veidiem pieņemšanas brīdī, nevis atpakaļejoši. Klasifikācija, kas piemērota pēc fakta vai piemērota nevērīgi, jo „tā būtībā ir funkcija“, erodē visu taksonomijas vērtību, jo viss mērķis ir godīgs, konsekvents ieraksts par to, kurp kapacitāte patiesībā aizgāja.

### Pārskatiet savu vērtības plūsmas karti, kad organizācija mainās, nevis pēc fiksēta grafika

Vērtības plūsmas karte noveco brīdī, kad komandu robežas, rīki vai pats produkts nozīmīgi mainās, nevis pēc kāda patvaļīga ikgadēja ritma. Uztveriet reorganizāciju, lielu rīku migrāciju vai nozīmīgu produkta pagriezienu kā iemeslu vēlreiz izstaigāt vērtības plūsmu, jo plūsmas metrika, kas aprēķināta pret novecojušu karti, kluši mēra nepareizo.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Tikai cauruļvada metrikas (DORA, tēma 2.10) | Vienkāršas, labi apstiprinātas, lētas instrumentēt no esošajiem CI/CD datiem | Klusē par to, kāda veida vērtība tiek piegādāta |
| Pilna Flow Framework ieviešana | Savieno piegādi ar biznesa stratēģiju; padara vērtības sastāvu redzamu un apspriežamu | Prasa godīgu vērtības plūsmas karti un konsekventu plūsmas elementu klasifikācijas disciplīnu |
| Statiska, vienreizēja vērtības plūsmas kartēšana | Lēta, ātri veicama kā darbnīcas vingrinājums | Ātri noveco; rada momentuzņēmumu, nevis dzīvu metriku |
| Nepārtraukta, ar rīkiem integrēta vērtības plūsmas pārvaldība | Dzīvi, vienmēr aktuāli dati; mērogojas pa daudzām vērtības plūsmām | Prasa reālu rīku integrācijas darbu iepriekš |

Galvenā spriedze ir **biznesa salasāmība pret instrumentēšanas piepūli**. Cauruļvada metrikas ir lētas, jo cauruļvads jau ražo datus; vērtības plūsmas metrikām vajadzīga godīga visa procesa karte un disciplinēts, pieņemšanas laika klasifikācijas ieradums, ko cauruļvada metrikas nekad neprasīja. Atrisiniet spriedzi, sākot ar vienu vērtības plūsmu, nevis visu organizāciju vienlaikus, kartējot to pareizi un tikai tad integrējot plūsmas elementu izsekošanu esošajos rīkos, nevis mēģinot vienlaicīgu ieviešanu visās komandās.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs šobrīd varētu uzzīmēt precīzu vērtības plūsmas karti savam svarīgākajam produktam, vai arī minētu vairākas nodošanas?** Lielākā daļa organizāciju nekad nav patiesībā izgājušas šo ceļu no gala līdz galam. Mēģiniet vingrinājumu godīgi un atzīmējiet katru vietu, kur grupa nepiekrīt par to, kas patiesībā notiek, jo šī nesaskaņa pati ir diagnostiska.

2. **Ja mēs klasificētu visu, ko mūsu komanda piegādāja pagājušajā ceturksnī, funkcijās, defektos, riskā un parādā, vai rezultāts pārsteigtu mūsu produkta vadību?** Lielākā daļa komandu nekad nav šo sadalījumu izdarījušas skaidru, un atbilde bieži atklāj uzturēšanas slogu vai parāda problēmu, kas iepriekš bija neredzama vienkāršā „piegādāto stāsta punktu“ skaitā.

3. **Vai mums ir patiess, ar rīkiem integrēts veids, kā izsekot plūsmas elementus, vai tam kādam būtu jāklasificē un jāpārklasificē darbs ar roku?** Manuāla sistēma ātri noārdās zem reālas slodzes; ar rīkiem integrēta nenoārdās. Godīgi novērtējiet, kuru jūs patiesībā esat gatavi uzturēt.

4. **Kad mūsu vērtības plūsmas karte pēdējo reizi mainījās un vai esam atjauninājuši savas metrikas, lai to atspoguļotu?** Reorganizācijas un rīku migrācijas kluši padara vērtības plūsmas karti nederīgu, un nedaudzas organizācijas atceras to pārskatīt, kad tas notiek.

5. **Vai mūsu plūsmas metrikas jebkad tiek uzrādītas tieši biznesa vai produkta ieinteresētajām pusēm, vai tās paliek inženierijas iekšienē?** Sistēmas lielākā priekšrocība pār tikai cauruļvada metrikām ir tieši šī saruna, un tās izlaišana zaudē lielāko daļu sistēmas vērtības.

6. **Kas būtu vajadzīgs, lai kāds manipulētu ar mūsu plūsmas elementu klasifikāciju, nedarot neko negodīgu uz papīra?** Izejiet cauri tam, kā komanda zem piegādes spiediena varētu kluši pārdēvēt parāda vai riska darbu par funkcijām, lai izskatītos produktīvāka, un apspriediet, vai jūs to šobrīd pamanītu.

## Nozaru skatījums

**Jaunuzņēmums.** Pilna vērtības plūsmas karte parasti ir pārmērīga piecu cilvēku komandai, kur visi jau zina visu procesu no galvas. Noderīgais ieradums šajā mērogā ir vienkārši skaļi nosaukt četrus plūsmas elementu veidus plānošanas sarunās, lai parāda un riska darbs kluši nepazustu no redzes, tiklīdz tuvojas funkcijas termiņš.

**Mazs uzņēmums.** Pieņemiet plūsmas elementu klasifikāciju tajā vieglajā izsekošanas rīkā, ko jau lietojat, iezīmētā kolonnā vai pielāgotā laukā, nevis kādā specializētā vērtības plūsmas pārvaldības produktā. Konsekventas klasifikācijas disciplīna ir daudz svarīgāka par aiz tās esošo rīku sarežģītību.

**Liels uzņēmums.** Šeit sistēma atpelna savu vietu, jo liela organizācija, kas vada desmitiem vērtības plūsmu pa daudzām produktu līnijām, nav citu uzticamu veidu, kā vienuviet redzēt, kā inženierijas kapacitāte patiesībā tiek sadalīta starp funkcijām, defektiem, risku un parādu. Ieguldiet rīku integrācijā; manuālā alternatīva neizdzīvo saskarsmē ar reālu mērogu.

**Valsts sektors.** Plūsmas sadalījums dod valsts sektora inženierijas organizācijai aizstāvamu, biznesam salasāmu atbildi uz „kāpēc netiek piegādāts vairāk jaunas funkcionalitātes“, kad godīga atbilde ir pieaugoša kapacitātes daļa, kas iet drošības labošanai vai mantotajam parādam. Šī kompromisa padarīšana redzama un skaidra, nevis spiediena klusa absorbēšana, bieži ir vienīgā noderīgākā lieta, ko šī sistēma piedāvā valsts tehnoloģiju vadītājam.

## Piemēri

**Uzņēmums.** Liela apdrošināšanas pārvadātāja prasību platformas organizācija uzskatīja, ka tā galvenokārt piegādā jaunas funkcijas, balstoties uz sprinta ātruma pārskatiem. Pirmais vērtības plūsmas kartēšanas un plūsmas elementu klasifikācijas vingrinājums atklāja, ka parāda un riska darbs, liela daļa no tā nedokumentēts tehniskais parāds no desmit gadus vecas kodolsistēmas, patiesībā patērēja gandrīz pusi no kopējās inženierijas kapacitātes, fakts, ko neviens iepriekšējais ziņojums nebija atklājis, jo šis darbs vienmēr bija ieklāts vispārējos „inženierijas uzdevumos“. Šī sadalījuma uzrādīšana izpildkomitejai nodrošināja speciālu parāda samazināšanas budžetu pirmo reizi platformas vēsturē, nevis parāda darbam turpinot kluši konkurēt ar katru funkcijas pieprasījumu.

**Valsts sektors.** Valsts nodokļu iestādes digitālo pakalpojumu nodaļa izmantoja vērtības plūsmas kartēšanu, lai diagnosticētu, kāpēc flagmaņa iedzīvotājiem paredzēta funkcija bija „izstrādē“ vairāk nekā gadu, neraugoties uz stabilu sprintu pabeigšanu. Karte atklāja, ka vērtības plūsma patiesībā aptver piecas atsevišķas komandas ar trim nodošanām, ko organizācijas shēma neatspoguļoja, un plūsmas elementu klasifikācija parādīja, ka funkcijas faktiskais inženierijas laiks bija neliela daļa no tās kopējā plūsmas laika, pārējo patērēja nodošanas kavējumi starp komandām, ko neviena atsevišķa komandas pašas metrika nevarēja redzēt. Nodaļa pārstrukturējās ap vērtības plūsmu, nevis organizācijas shēmu šai konkrētajai produktu līnijai, būtiski samazinot plūsmas laiku divu ceturkšņu laikā.

## Biznesa pamatojums: motivācija, ROI un TCO

Flow Framework pieņemšanas atdeve ir aizstāvama, biznesam salasāma atbilde uz jautājumu, uz ko cauruļvada metrikas nevar atbildēt: vai inženierijas kapacitāte ir sadalīta tā, kā vadība tic. Apdrošināšanas piemērs iepriekš, atklājot gandrīz pusi kapacitātes, kas iet iepriekš neredzamam parāda darbam, ir biežs modelis, tiklīdz organizācija patiešām godīgi klasificē savu darbu, un šī redzamība regulāri atbrīvo ieguldījumu, ko neskaidrs „mums vajag vairāk laika tehniskajam parādam“ pieprasījums nekad nevarētu.

Kopējās īpašumtiesību izmaksas ir koncentrētas divās vietās: sākotnējais vērtības plūsmas kartēšanas vingrinājums, kas prasa reālu fasilitācijas laiku, lai to izdarītu godīgi, un rīku integrācija, kas vajadzīga, lai uzturētu plūsmas elementu datus aktuālus bez manuālas uzturēšanas. Abas izmaksas ir vienreizējas vai zemas uzturēšanas, kad izdarītas labi, kas padara sistēmu ievērojami lētāku uzturēt, nekā to pieņemt.

## Antimodeļi un lamatas

- **Vērtības plūsmas kartēšanas uztveršana kā vienreizējas darbnīcas, nekad nepārskatītas:** karte noveco brīdī, kad organizācija mainās, un metrika, kas aprēķināta pret novecojušu karti, mēra nepareizo.
- **Paralēlas, manuāli uzturētas plūsmas elementu izsekošanas sistēmas būvēšana:** ātri noārdās zem reālas slodzes; tā vietā integrējiet esošajos rīkos.
- **Plūsmas elementu klasificēšana atpakaļejoši, nevis pieņemšanas brīdī:** manipulācijas vektors šīs tēmas sirdī. Zem piegādes spiediena komanda var kluši pārdēvēt parāda vai riska darbu par funkcijām pēc fakta, lai izskatītos produktīvāka ieinteresētajām pusēm, kas redz tikai plūsmas sadalījuma diagrammu, bez tā, ka kāds jebkad pieņem skaidru, redzamu lēmumu to darīt. Aizsargbarjera ir pieprasīt klasifikāciju pieņemšanas brīdī, pirms rezultāts ir zināms, un periodiski auditēt klasificēto vienību paraugu pret to, ko pamatā esošā izmaiņa patiesībā darīja, tā pati audita disciplīna, ko tēma 1.2 prasa katrai šīs grāmatas metrikai.
- **Plūsmas metriku turēšana tikai inženierijas iekšienē:** zaudē sistēmas galveno priekšrocību, kopīgu vārdnīcu ar biznesa ieinteresētajām pusēm.
- **Organizācijas shēmas kartēšana tā vietā, lai kartētu faktisko vērtības plūsmu:** slēpj starpkomandu nodošanas, kas bieži ir lielākais kavējumu avots.
- **Sistēmas ieviešana visā organizācijā, pirms apstiprināta uz vienas vērtības plūsmas:** riskē ar lielu ieguldījumu metrikās, kurām neviens neuzticas, jo pamatā esošā karte nekad netika apstiprināta kā precīza.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Nepastāv vērtības plūsmas karte; darbs tiek izsekots kā vispārīgas biļetes bez plūsmas elementu klasifikācijas.
- **2. līmenis, Attīstība:** Viena vērtības plūsma ir nokartēta un plūsmas elementi tiek klasificēti neformāli, bet izsekošana ir manuāla un nekonsekventi piemērota.
- **3. līmenis, Standartizācija:** Plūsmas elementu klasifikācija ir integrēta esošajos rīkos un konsekventi piemērota pieņemšanas brīdī galvenajās vērtības plūsmās.
- **4. līmenis, Pārvaldība:** Plūsmas sadalījums tiek regulāri pārskatīts kopā ar biznesa ieinteresētajām pusēm, un vērtības plūsmas kartes tiek aktīvi uzturētas aktuālas, organizācijai mainoties.
- **5. līmenis, Orķestrēšana:** Organizācija apzināti sadala inženierijas ieguldījumus pa vērtības plūsmām, izmantojot plūsmas datus, un var norādīt uz konkrētiem stratēģiskiem lēmumiem, parāda samazināšanas budžetu, komandu pārstrukturēšanu, kas pieņemti, jo sistēma padarīja iepriekš neredzamu kompromisu redzamu.

## Idejas diskusijai

1. Vai mēs šodien varētu uzzīmēt precīzu vērtības plūsmas karti savam flagmaņa produktam, neminot?
2. Kādu procentu no pagājušā ceturkšņa kapacitātes godīga plūsmas elementu klasifikācija atklātu aizgājušu parādam un riskam pret funkcijām?
3. Vai mūsu plūsmas metrikas pašlaik sasniedz biznesa ieinteresētās puses, vai tās paliek inženierijas iekšienē?
4. Kura ir lielākā starpkomandu nodošana mūsu vērtības plūsmā, ko mūsu organizācijas shēma neatspoguļo?

## Galvenie secinājumi

- **Flow Framework**, no Mika Kersena grāmatas *Project to Product*, mēra, kāda veida vērtība pārvietojas caur piegādes cauruļvadu, ne tikai cik ātri darbojas pats cauruļvads.
- **Vērtības plūsma**, nevis komanda vai cauruļvads, ir sistēmas mērīšanas vienība, un tās godīga kartēšana nāk pirms kaut kā instrumentēšanas.
- **Plūsmas elementu klasifikācija pieņemšanas brīdī, nevis pēc fakta**, ir aizsargbarjera pret šīs tēmas galveno manipulācijas vektoru: kluso parāda vai riska darba pārdēvēšanu par funkcijām, lai izskatītos produktīvākam.
- **Savienojiet plūsmas metrikas ar esošajiem rīkiem**, Jira, Azure DevOps, GitHub, nevis paralēlu manuālu izsekošanas sistēmu, kas neizdzīvos reālu slodzi.
- Uzrādiet plūsmas datus **tieši biznesa ieinteresētajām pusēm**; šī saruna, nevis iekšējs inženierijas informācijas panelis, ir sistēmas galvenā priekšrocība pār tikai cauruļvada metrikām.

## Avoti un papildu literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
