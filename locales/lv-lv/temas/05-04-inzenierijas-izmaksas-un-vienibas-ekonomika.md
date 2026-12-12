# 5.4 Inženierijas izmaksas un vienības ekonomika

## Pārskats un motivācija

Šī tēma pārvērš 5. daļu skaidri finansiālā: kā izteikt inženierijas izmaksas terminos, ko finanšu ieinteresētā puse var izmantot tieši, un kā izveidot **vienības ekonomiku** (unit economics), izmaksas, izteiktas uz nozīmīgu izvades vai lietošanas vienību, nevis kā necaurspīdīgu, apkopotu departamenta budžeta pozīciju. Inženierijas izmaksas parasti ir lielākā kontrolējamā izdevumu pozīcija uz programmatūru balstītā organizācijā, un tomēr finanšu funkcija tās bieži saprot vismazāk, ziņotas kā viens liels skaitlis ar nelielu redzamību par to, kas to virza vai kā tas mērogojas ar izaugsmi. Šī tēma pastāv, lai aizvērtu šo plaisu, jo inženierijas vadītājs, kas nevar konkrētos finanšu terminos atbildēt uz „cik mums maksā šīs sistēmas darbināšana“ vai „kā mūsu izmaksas mērogojas, mums augot“, ir reālā neizdevīgā stāvoklī katrā budžeta sarunā.

Konkrētā disciplīna, ko šī tēma iesaka, vienības ekonomika, nozīmē izmaksu izteikšanu uz izvietošanu, uz apkalpoto klientu, uz apstrādāto darījumu vai citu vienību, kas patiesi ir svarīga biznesam, nevis tikai kā kopējās darbinieku izmaksas vai kopējie mākoņa izdevumi. Šī pārformulēšana tieši savienojas ar tēmas 1.3 rezultātu pār izvadi principu: krītošs kopējo izmaksu skaitlis automātiski nav labs, ja tas nāk no mazāka klientu skaita apkalpošanas, un pieaugošs kopējo izmaksu skaitlis automātiski nav slikts, ja tas nāk no proporcionāli daudz lielāka skaita apkalpošanas. Vienības ekonomika ir tas, kas padara izmaksu tendences interpretējamas, nevis tikai redzamas.

Lielām komandām šīs tēmas disciplīna ir tā, kas pārvērš inženierijas finanses no melnās kastes salasāmā, pārvaldāmā sistēmā. Uzņēmumu organizācijas izmanto vienības ekonomiku, lai taisnīgi salīdzinātu dažādu produktu, platformu vai komandu izmaksu efektivitāti; valsts organizācijas izmanto to pašu disciplīnu, lai parādītu fiskālo atbildību un izveidotu uz pierādījumiem balstītu pamatojumu infrastruktūras ieguldījumam, kas laika gaitā samazinās izmaksas uz apkalpoto pilsoni.

## Galvenie principi

- **Kopējās izmaksas vien nav interpretējamas bez saucēja.** Vienības ekonomika, izmaksas uz nozīmīgu vienību, pārvērš necaurspīdīgu skaitli rīcībspējīgā tendencē.
- **Izvēlieties vienību, kas atspoguļo patiesu biznesa vai misijas vērtību**, nevis patvaļīgu vai viegli manipulējamu saucēju.
- **Izmaksām ir vairākas sastāvdaļas: cilvēki, infrastruktūra un rīki.** Izsekojiet tās atsevišķi, jo katrai ir atšķirīgs izmaksu virzītājs un atšķirīga svira.
- **FinOps prakses ienes mākoņa izmaksās to pašu stingrību, ko šī grāmata ienes piegādes un kvalitātes metrikās.** Uztveriet izmaksas kā izmērāmas un pārvaldāmas, nevis kā neizbēgamu, necaurspīdīgu dotumu.
- **Krītošas kopējās izmaksas automātiski nav labas, un pieaugošas automātiski nav sliktas**, nepārbaudot, kas vienlaikus notika ar vienības mēru.

## Ieteikumi

### Izvēlieties vienību, kas atspoguļo reāli piegādāto vērtību, nevis patvaļīgu saucēju

Izvēlieties vienību savam vienības ekonomikas aprēķinam, kas patiesi seko biznesa vai misijas vērtībai: izmaksas uz apkalpoto klientu, izmaksas uz apstrādāto darījumu, izmaksas uz izvietošanu vai izmaksas uz apstrādāto pilsoņa mijiedarbību valsts sektora pakalpojumam. Izvairieties no saucēja, ko pārāk viegli uzpūst, lai glaimotu attiecībai, piemēram, iekšēja, lielā mērā patvaļīga skaita, kas neatbilst nekādai patiesai ārējai piegādātās vērtības vienībai.

### Nodaliet cilvēku, infrastruktūras un rīku izmaksas

Inženierijas izmaksām ir vismaz trīs atšķirīgas sastāvdaļas ar dažādiem virzītājiem un dažādām sviras: cilvēku izmaksas (algas, pabalsti, īstermiņā lielā mērā fiksēti), infrastruktūras izmaksas (mākoņa izdevumi, lielā mērā mainīgi ar lietošanu un tieši optimizējami ar inženierijas praksi) un rīku un licenču izmaksas (bieži fiksētas uz vietu vai uz lietošanas līmeni). Izsekojiet tās atsevišķi, nevis kā vienu sajauktu kopsummu, jo pieaugošām kopējām izmaksām, ko virza infrastruktūras mērogošanās kopā ar patiesu izaugsmi, vajag ļoti atšķirīgu atbildi nekā tam pašam kopējam pieaugumam, ko virza nepārvaldīta rīku izplatīšanās.

### Piemērojiet FinOps disciplīnu konkrēti mākoņa infrastruktūras izmaksām

**[FinOps](https://en.wikipedia.org/wiki/FinOps)** ir disciplīna, kas ienes finansiālo atbildību mainīgajos mākoņa izdevumos ar starpfunkcionālu sadarbību starp inženierijas, finanšu un biznesa komandām. Piemērojiet tās galvenās prakses tieši: marķējiet mākoņa resursus pēc komandas un pakalpojuma izmaksu attiecināšanai, regulāri pārskatiet izdevumus pret budžetu un uztveriet infrastruktūras izmaksu efektivitāti (izmaksas uz faktiskās lietošanas vienību) kā inženierijas metriku, ko vērts apzināti optimizēt, nevis kā neizbēgamu, fiksētu pieskaitāmo izmaksu, ko vienkārši pieņemt.

### Izsekojiet vienības izmaksu tendenci laika gaitā un izmeklējiet kustību skaidri

Viens vienības izmaksu momentuzņēmums ir mazāk noderīgs nekā tā tendence: vai izmaksas uz apkalpoto klientu krīt, platformai nobriestot un mērogojoties (patiesu efektivitātes ieguvumu pazīme), vai aug (uzkrājošās neefektivitātes pazīme, tehniskais parāds, kas virza augstākas uzturēšanas izmaksas, vai apkalpoto klientu sastāva nobīde uz resursietilpīgākiem segmentiem). Izmeklējiet nozīmīgas vienības izmaksu tendences izmaiņu skaidri, nevis ziņojiet skaitli bez izskaidrojuma.

### Savienojiet izmaksu datus ar tehniskā parāda un kvalitātes metrikām citur šajā grāmatā

Pieaugošas infrastruktūras vai uzturēšanas izmaksas uz vienību dažkārt ir tieša, izmērāma uzkrātā tehniskā parāda (tēma 4.5) vai sarežģītības karstpunktu izplatīšanās (tēma 4.1, tēma 4.3) sekas: neefektīvi koda ceļi, liekā infrastruktūra un slikti optimizēti vaicājumi visi galu galā parādās kā paaugstinātas vienības izmaksas. Izmantojiet pieaugošas vienības izmaksas kā vienu ievadi, līdzās izmaiņu apjoma un sarežģītības signāliem no 4. daļas, savā parāda prioritizēšanas diskusijā, jo parāda punkts ar pierādītu, izmērāmu izmaksu ietekmi veido stiprāku pamatojumu novēršanas ieguldījumam nekā nekvantificēta kvalitātes sūdzība vien.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Ziņošana tikai par kopējām izmaksām | Vienkārša, atbilst tam, kā budžeti parasti tiek sadalīti | Nav interpretējama bez saucēja; slēpj efektivitātes tendences |
| Vienības ekonomika ar labi izvēlētu saucēju | Interpretējama, rīcībspējīga, salīdzināma laikā un starp komandām | Prasa rūpību patiesi nozīmīgas, grūti manipulējamas vienības izvēlē |
| Sajauktā izmaksu ziņošana (cilvēki, infrastruktūra, rīki kopā) | Vienkāršs viens skaitlis | Aizsedz, kurš konkrētais izmaksu virzītājs faktiski mainās un kāpēc |
| Nodalītas izmaksu sastāvdaļas | Atklāj pareizo sviru konkrētai izmaksu tendencei | Prasa detalizētāku izmaksu attiecināšanu un izsekošanas infrastruktūru |

Galvenā spriedze ir **vienkāršība pret rīcībspēju**. Viens kopējo izmaksu skaitlis ir viegli ziņojams un atbilst tam, kā daudzas organizācijas jau sadala budžetu, bet tas aizsedz gan to, kas virza izmaksu izmaiņas, gan to, vai šīs izmaiņas atspoguļo patiesu efektivitāti vai patiesu izaugsmi. Atrisiniet spriedzi, ieguldot nedaudz sarežģītākajā vienības ekonomikā un pēc sastāvdaļām nodalītajā ziņošanā, ko šī tēma iesaka, jo iegūtā rīcībspēja, precīzi zināt, kuru sviru vilkt, kad izmaksas kustas, ir vērta mērenā papildu izsekošanas piepūle jebkurai organizācijai, kas ir lielāka par mazāko mērogu.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs izsekojam inženierijas izmaksas uz nozīmīgu vienību (klients, darījums, izvietošana) vai tikai kā necaurspīdīgu kopsummu?** Ja pastāv tikai kopsumma, identificējiet, kura vienība padarītu jūsu izmaksu tendenci patiesi interpretējamu, un apspriediet, kas būtu vajadzīgs, lai sāktu to izsekot.

2. **Vai mēs varam nodalīt savas pašreizējās izmaksas cilvēku, infrastruktūras un rīku sastāvdaļās un vai zinām, kura virza jebkādas nesenas izmaiņas?** Izvelciet savu faktisko izmaksu sadalījumu, ja tāds pastāv, un pārbaudiet, vai tas ir pietiekami detalizēts, lai atbildētu uz šo jautājumu ar pārliecību.

3. **Vai esam piemērojuši FinOps marķēšanas un attiecināšanas praksi savām mākoņa infrastruktūras izmaksām vai tā ir viena, neattiecināta pozīcija?** Ja izdevumus nevar attiecināt uz konkrētām komandām vai pakalpojumiem, apspriediet, kā izskatītos pirmais solis uz patiesu attiecināšanu.

4. **Vai mūsu vienības izmaksu tendence nesen ir nozīmīgi kustējusies jebkurā virzienā un vai mēs zinām, kāpēc?** Izmeklējiet reālu, nesenu kustību, ja tāda pastāv, un paskatieties, vai varat to izskaidrot ar pārliecību vai tā paliek noslēpums.

5. **Vai mūsu pašreizējā infrastruktūras izmaksu tendence korelē ar kādu no mūsu tehniskā parāda vai sarežģītības karstpunktu signāliem no 4. daļas?** Skaidri salīdziniet šos datu avotus un paskatieties, vai parādās savienojums, kas varētu stiprināt parāda novēršanas biznesa pamatojumu.

6. **Ja finanšu ieinteresētā puse rīt pajautātu „cik mums maksā apkalpot vienu klientu vairāk“, vai mēs varētu atbildēt ar pārliecību?** Šis konkrētais, praktiskais jautājums pārbauda, vai jūsu vienības ekonomika patiesi ir izveidota un gatava vai tikai teorētiska vēlme.

## Nozaru skatījums

**Jaunuzņēmums.** Vienības ekonomika agrīni ir ārkārtīgi svarīga, jo gan investoriem, gan dibinātājiem jāzina, vai katra papildu klienta apkalpošanas izmaksas virzās uz ilgtspējību vai uz biznesa modeli, kas nevar mērogoties. Izsekojiet to jau ļoti agri, pat ar aptuveniem aprēķiniem, nevis gaidot, kamēr uzņēmums ir pietiekami liels, lai attaisnotu formālus FinOps rīkus.

**Mazs uzņēmums.** Mākoņa pakalpojumu sniedzēja norēķinu informācijas paneļi parasti nodrošina pietiekamu pamata izmaksu redzamību bez speciāliem FinOps rīkiem; galvenā disciplīna ir izvēlēties saprātīgu vienību (izmaksas uz klientu vai izmaksas uz darījumu) un periodiski pārbaudīt tendenci, nevis skatīties tikai uz kopējo rēķinu atsevišķi.

**Liels uzņēmums.** FinOps prakse un nodalīta izmaksu sastāvdaļu izsekošana ir būtiska šajā mērogā, kur mākoņa izdevumi var pārstāvēt ļoti lielu, bieži nepietiekami pārbaudītu budžeta pozīciju, kas izkaisīta pa daudzām komandām. Ieguldiet pareizā izmaksu attiecināšanas marķēšanā un speciālā izmaksu pārskatīšanas ritmā un izmantojiet vienības ekonomiku, lai taisnīgi salīdzinātu izmaksu efektivitāti starp dažādām produktu līnijām vai platformām.

**Valsts sektors.** Fiskālā atbildība un pierādāma izmaksu efektivitāte ir tieši attiecināma uz budžeta pamatošanu un sabiedrisko atskaitīšanos. Vienības ekonomika, izteikta kā izmaksas uz apkalpoto pilsoni vai izmaksas uz apstrādāto darījumu, budžeta komitejām bieži ir daudz pārliecinošāka un interpretējamāka metrika nekā neapstrādāts kopējo izdevumu skaitlis, un tā tieši atbalsta biznesa pamatojumu infrastruktūras ieguldījumam, kas laika gaitā samazina izmaksas uz vienību.

## Piemēri

**Uzņēmums.** Pakalpojumprogrammatūras uzņēmuma finanšu komanda bija satraukta par augošiem kopējiem mākoņa infrastruktūras izdevumiem vairākus secīgus ceturkšņus, sākotnēji pieņemot neefektivitāti vai izšķērdību. Vienības ekonomikas analīze, izmaksas uz aktīvo klientu, parādīja, ka vienības izmaksas faktiski bija stabili krītošas, kaut arī kopējie izdevumi auga, jo klientu skaits auga ātrāk nekā infrastruktūras izmaksas, patiess efektivitātes uzlabojums, ko aizsedza skatīšanās tikai uz kopējiem izdevumiem. Šī pārformulēšana novirzīja finanšu sarunu no „kāpēc inženierija tērē vairāk“ uz „kā mēs uzturam šo efektīvo mērogošanos“, būtiski produktīvāku diskusiju, kas izvairījās no nevajadzīga un potenciāli kaitīga izmaksu samazināšanas pavēles, kas būtu mērķējusi uz patiesi veselīgiem, ar izaugsmi saistītiem izdevumiem.

**Valsts sektors.** Štata valdības digitālo pakalpojumu aģentūrai lūdza pamatot turpmāku mākoņa infrastruktūras ieguldījumu budžeta komitejai, kas salīdzināja izmaksas ar mantoto lokālo sistēmu, ko tā aizstāja. Vienības ekonomikas analīze, izmaksas uz apstrādāto pilsoņa darījumu, parādīja, ka jaunās mākoņa sistēmas vienības izmaksas bija ievērojami zemākas nekā mantotajai sistēmai, neraugoties uz augstākiem nominālajiem kopējiem izdevumiem, jo jaunā sistēma apstrādāja daudz lielāku darījumu apjomu ar tādu pašu vai zemāku kopējo infrastruktūras budžetu. Šis vienības izmaksu salīdzinājums, nevis grūtāk interpretējams kopējo izdevumu salīdzinājums, kļuva par galveno pierādījumu veiksmīgam pamatojumam turpmākam un paplašinātam mākoņa ieguldījumam.

## Biznesa pamatojums: motivācija, ROI un TCO

Stingras vienības ekonomikas atdeve ir aizstāvama, interpretējama atbilde uz jautājumu, ko galu galā uzdod katra finanšu ieinteresētā puse: vai šie izdevumi ir efektīvi un vai tie mērogojas ilgtspējīgi. Uzņēmuma piemērs iepriekš parāda risku, to nepareizi izdarot: skats tikai uz kopējiem izdevumiem gandrīz izraisīja nevajadzīgu un kontrproduktīvu izmaksu samazināšanas pavēli pret izdevumiem, kas pēc vienības bāzes kļuva efektīvāki, nevis mazāk efektīvi.

Kopējās īpašumtiesību izmaksas ietver izmaksu attiecināšanas rīkus (FinOps marķēšanas prakses) un analītisko disciplīnu, lai nodalītu izmaksu sastāvdaļas un izsekotu vienības tendences laika gaitā. Šis ieguldījums ir pieticīgs, salīdzinot ar risku pieņemt nozīmīgu budžeta lēmumu, samazināt izdevumus, kas patiesībā bija efektīvi, vai nepieķert izdevumus, kas patiesi kļuva neefektīvi, balstoties tikai uz nepietiekami informētu kopējo izmaksu skatu.

## Antimodeļi un lamatas

- **Kopējo izmaksu ziņošana bez saucēja:** nav interpretējama un slēpj, vai izmaksas mērogojas efektīvi vai neefektīvi.
- **Viegli manipulējamas vai patvaļīgas vienības izvēle izmaksu aprēķinam:** rada attiecību, kas glaimo, nevis informē.
- **Cilvēku, infrastruktūras un rīku izmaksu sajaukšana vienā skaitlī:** aizsedz, kurš konkrētais virzītājs faktiski mainās un kura svira to risina.
- **Nav mākoņa izmaksu attiecināšanas (FinOps marķēšanas):** atstāj infrastruktūras izdevumus faktiski nepārvaldītus un neatbildīgus komandas vai pakalpojuma līmenī.
- **Reaģēšana uz kopējo izmaksu izmaiņu, nepārbaudot vienības tendenci:** var izraisīt nevajadzīgu izmaksu samazināšanas pavēli pret patiesi efektīviem, ar izaugsmi saistītiem izdevumiem.
- **Izmaksu tendenču nekad nesavienošana ar tehniskā parāda vai sarežģītības datiem:** palaiž garām kvantificētu, stiprinātu pamatojumu parāda novēršanas ieguldījumam.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Inženierijas izmaksas tiek ziņotas tikai kā necaurspīdīga kopsumma, bez vienības ekonomikas vai sastāvdaļu nodalīšanas.
- **2. līmenis, Attīstība:** Pastāv zināms izmaksu sadalījums, bet vienības ekonomika ir nekonsekventa un mākoņa izmaksu attiecināšana lielā mērā nav.
- **3. līmenis, Standartizācija:** Vienības ekonomika ar labi izvēlētu saucēju tiek izsekota konsekventi, ar izmaksām nodalītām cilvēku, infrastruktūras un rīku sastāvdaļās visā organizācijā.
- **4. līmenis, Pārvaldība:** FinOps attiecināšanas un pārskatīšanas prakses ir izveidotas, un vienības izmaksu tendences tiek aktīvi izmeklētas un savienotas ar tehniskā parāda un kvalitātes signāliem.
- **5. līmenis, Orķestrēšana:** Organizācija var droši atbildēt uz detalizētiem vienības izmaksu jautājumiem no finanšu ieinteresētajām pusēm, un izmaksu dati tieši informē gan inženierijas ieguldījumu lēmumus, gan budžeta pamatošanu augstākajā līmenī.

## Idejas diskusijai

1. Kura vienība padarītu mūsu izmaksu tendenci patiesi interpretējamu un vai mēs to izsekojam?
2. Vai mēs varētu nodalīt nesenu izmaksu izmaiņu tās cilvēku, infrastruktūras un rīku sastāvdaļās?
3. Vai kāda daļa no mūsu infrastruktūras izdevumiem pašlaik nav attiecināta uz konkrētu komandu vai pakalpojumu?
4. Vai mūsu vienības izmaksu tendence nesen ir kustējusies un vai mēs zinām, kāpēc?
5. Kur pieaugošas vienības izmaksas varētu būt neatrisināta tehniskā parāda simptoms?

## Galvenie secinājumi

- **Vienības ekonomika**, izmaksas uz nozīmīgu vērtības vienību, pārvērš necaurspīdīgu kopējo izmaksu skaitli interpretējamā, rīcībspējīgā tendencē.
- Izvēlieties vienību, kas atspoguļo **patiesu biznesa vai misijas vērtību**, un izvairieties no viegli manipulējama vai patvaļīga saucēja.
- Nodaliet izmaksas **cilvēku, infrastruktūras un rīku** sastāvdaļās, jo katrai ir atšķirīgs virzītājs un atšķirīga svira.
- Piemērojiet **FinOps disciplīnu** konkrēti mākoņa infrastruktūras izmaksām, ieskaitot attiecināšanas marķēšanu un regulāru pārskatīšanu.
- Krītošas kopējās izmaksas **automātiski nav labas**, un pieaugošas **automātiski nav sliktas**, nepārbaudot vienības tendenci līdzās.

## Avoti un papildu literatūra

- *Cloud FinOps*, J.R. Storment un Mike Fuller (pamattekts par FinOps praksēm mākoņa izmaksu pārvaldībai).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (saistība starp piegādes efektivitāti un izmaksām).
- *Site Reliability Engineering*, Betsy Beyer, Chris Jones, Jennifer Petoff un Niall Richard Murphy (red.) (izmaksas kā skaidrs uzticamības inženierijas kompromiss).
- FinOps Foundation FinOps ietvars, [finops.org](https://www.finops.org/) (praktiķu norādījumi un brieduma modelis mākoņa finanšu pārvaldībai).
