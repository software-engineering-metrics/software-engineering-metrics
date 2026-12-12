# 1.4 Metriku pārvaldība un īpašumtiesības

## Pārskats un motivācija

Metrika bez īpašnieka ir pastāvīgs strīds, kas gaida, lai notiktu. Divas komandas atšķirīgi aprēķina „aktīvos lietotājus“ un pavada sanāksmi, saskaņojot skaitļus, nevis pārvaldot tendenci; informācijas paneļa elements, ko neviens neuztur, kluši novecojas mēnešiem, pirms kāds to pamana; metrika, kas sākotnēji izveidota vienas komandas diagnostikai, tiek pieņemta citā komandā mērķim, ko tās sākotnējā definīcija nekad nebija paredzēta atbalstīt. Nekas no tā nav mērīšanas problēma statistiskā nozīmē. Tā ir pārvaldības problēma, un to var atrisināt ar to pašu disciplīnu, ko organizācijas jau piemēro kodam: skaidras īpašumtiesības, dokumentēts [patiesības avots](https://en.wikipedia.org/wiki/Single_source_of_truth) un pārskatīšanas process.

Pārvaldība nav birokrātija pati sevis dēļ. Tā ir tas, kas ļauj metriku programmai izdzīvot saskarsmē ar organizācijas mērogu. Viena komanda var turēt savas metriku definīcijas kāda galvā un labot novirzi ikdienas sarunās. Organizācija ar desmitiem komandu, katra ražo un patērē metrikas, to nevar. Bez pārvaldības definīcijas kluši novirzās, metrikas vairojas, kamēr neviens tās neatlasa, un līdz brīdim, kad vadība pamana, ka divi ziņojumi nesakrīt, to saskaņošanas izmaksas jau daudzkārt samaksātas izšķērdētās sanāksmēs un erodētā uzticībā.

Uzņēmumu un valsts organizācijām pārvaldībai ir papildu svars, jo metrikas arvien biežāk ietekmē lēmumus ar reālām sekām, budžeta sadali, publisko darbības pārskatu, piegādātāju līgumus, kas pārdzīvo jebkuru vienu cilvēku, kurš izveidoja sākotnējo informācijas paneli. Metriku harta, kas pārdzīvo personāla mainību, ko jebkurš jauns komandas loceklis var izlasīt un saprast, ir tas, kas uztur organizācijas skaitļus nozīmējam to pašu pēc pieciem gadiem, ko tie nozīmē šodien.

## Galvenie principi

- **Katrai metrikai ir tieši viens īpašnieks.** Kopīgas īpašumtiesības ir nekādas īpašumtiesības; kad definīcija pieder visiem, neviens to neuztur.
- **Metrikai ir viens patiesības avots.** Divas sistēmas, kas aprēķina to pašu metriku atšķirīgi, ir pārvaldības kļūme, kas gaida iznākšanu.
- **Pārvaldība ir pierakstīta, nevis klusas zināšanas.** Metriku harta, kas dzīvo tikai kāda atmiņā, nepārdzīvo viņa aiziešanu.
- **Atcelšana ir tikpat svarīga kā ieviešana.** Vesela metriku programma atlasa tikpat apzināti, cik aug.
- **Pārvaldība mērogojas ar sekām, nevis ar metriku skaitu.** Metrikai, kas baro publisku ziņojumu, vajadzīga smagāka pārvaldība nekā tai, ko viena komanda izmanto sava sprinta atkļūdošanai.

## Ieteikumi

### Uzrakstiet metriku hartu katrai metriku kopai, kas šķērso komandas robežu

**Metriku harta** ir īss, dzīvs dokuments, kas norāda metriku kopas mērķi, tās skaidros ne-mērķus (šeit pieder tēmas 1.1 atšķirība starp diagnostisko un vērtējošo), katras metrikas īpašnieku un patiesības avotu un pārskatīšanas grafiku. Turiet to vienas lapas apjomā. Fails [metriku-hartas-piemers.md](../examples/metrics-charter-example.md) šīs grāmatas papildu krātuvē parāda formu. Tik īsu hartu izlasa; hartu, kas izplešas līdz politikas dokumentam, neizlasa.

### Piešķiriet katrai metrikai vārdā nosauktu īpašnieku, nevis komandu

„Platformas komanda pieder šī metrika“ izkliedē atbildību, līdz neviens to patiesībā neuztur. Nosauciet personu vai konkrētu, atbildīgu lomu. Šis īpašnieks ir atbildīgs par to, lai metrikas definīcija paliktu precīza, tās instrumentēšana paliktu veselīga un lai atbildētu uz jautājumu „kāpēc šis skaitlis izskatās nepareizs“, kad tas neizbēgami parādās. Īpašumtiesībām var un vajag rotēt, mainoties cilvēku lomām, taču hartā vienmēr jābūt nosauktam pašreizējam īpašniekam, nekad nepalaižot lauku tukšu.

### Izveidojiet vienu patiesības avotu katrai metrikai un aizliedziet paralēlu aprēķināšanu

Kad divas sistēmas atšķirīgi aprēķina to pašu nominālo metriku, piemēram, vienas komandas „aktīvie lietotāji“ skaita pieteikšanās, bet citas skaita API izsaukumus, radusies nesaskaņa maksā daudz vairāk saskaņošanas sanāksmēs, nekā būtu maksājis vienoties par vienu patiesības avotu jau iepriekš. Nosauciet autoritatīvo sistēmu katrai metrikai hartā un uztveriet jebkuru citu tās pašas metrikas aprēķinu vai nu kā kļūdu, ko labot, vai kā citādi nosauktu metriku, ko pārdēvēt.

### Iebūvējiet atcelšanas pārskatu pārvaldības ritmā

Metriku programma, kas tikai pievieno metrikas, uzkrāj informācijas paneļa haosu, uz ko neviens nevar rīkoties (tēma 1.1). Katrā pārvaldības pārskatā līdzās jaunu metriku piedāvāšanai jautājiet, kuras esošās pēdējos divos ciklos nav informējušas nevienu lēmumu un ir kandidātes atcelšanai. Atcelšana nav neveiksme; tā ir tā pati disciplīna, ko vesela koda bāze piemēro mirušam kodam.

### Mērogojiet pārvaldības stingrību pēc sekām, nevis pēc apjoma

Ne katrai metrikai nepieciešams viens un tas pats process. Metrikai, ko viena komanda izdomā sava sprinta atkļūdošanai, vajag gandrīz nekādas pārvaldības, izņemot to, ka komanda zina, ko tā nozīmē. Metrikai, kas baro vadības rezultātu karti, publisku darbības pārskatu vai kāda atalgojumu, vajadzīga dokumentēta definīcija, nosaukts īpašnieks, audita pēdas un apstiprinājums pirms nonākšanas darbībā. Saskaņojiet sava procesa svaru ar sekām, ja metrika ir nepareiza, nevis ar to, cik daudz metriku pastāv.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav formālas pārvaldības | Ātri, zems slogs mazām komandām | Definīcijas novirzās; īpašumtiesības izkliedējas; informācijas paneļi nekontrolēti vairojas |
| Viegla harta katrai metriku kopai | Lēti, lasāmi, mērogojas ar organizāciju | Prasa disciplīnu, lai uzturētu aktuālu; termiņu spiedienā var tikt izlaista |
| Smaga centrāla metriku pārvaldības padome | Spēcīga konsekvence, spēcīgas audita pēdas | Lēna jaunu metriku apstiprināšana; var kļūt par vājo posmu, ko komandas apiet |
| Pārvaldība, kas mērogota pēc sekām | Saskaņo piepūli ar faktisko risku | Prasa spriedumu, lai pareizi klasificētu sekas; var manipulēt, par zemu novērtējot likmes |

Galvenā spriedze ir **konsekvence pret ātrumu**. Smaga centrāla pārvaldība rada uzticamas, konsekventas metrikas, bet palēnina komandu tieši tad, kad tā vēlas ātri instrumentēt kaut ko, lai atbildētu uz steidzamu jautājumu. Atrisiniet spriedzi, mērogojot pārvaldības svaru pēc sekām: ļaujiet komandām brīvi instrumentēt savam diagnostiskajam lietojumam un pieprasiet pilnu hartu, īpašumtiesību un apstiprinājuma disciplīnu tikai tad, kad metrika šķērso komandas robežu vai baro vērtējošu vai publisku lietojumu.

## Jautājumi apspriešanai ar komandu

1. **Vai katrai metrikai, kas šķērso komandas robežu, ir nosaukts īpašnieks un vai šis īpašnieks atpazītu sevi kā atbildīgo, ja šodien jautātu?** „Platformas komanda to pārvalda“ nav atbilde; konkrēta persona vai loma ir. Auditējiet savas starpkomandu metrikas un pārbaudiet, vai nosauktais īpašnieks, ja tāds vispār ir, patiesībā zina, ka viņam ir šī atbildība.

2. **Kur mēs pašlaik aprēķinām to pašu nominālo metriku divos dažādos veidos un cik laika esam pavadījuši, saskaņojot nesaskaņu?** Tā ir viena no dārgākajām un biežākajām pārvaldības kļūmēm lielās organizācijās, un to pilnībā var novērst ar dokumentētu vienu patiesības avotu. Atnesiet reālu piemēru, ja tāds ir, un izsekojiet tā cenu.

3. **Kad mēs pēdējo reizi atcēlām metriku un kas izraisīja šo lēmumu?** Organizācija, kas var aprakstīt tikai to, kā tā pievieno metrikas, nekad kā tās noņem, uzkrāj informācijas paneļa parādu. Ja nevarat atcerēties atcelšanu, šī neesamība pati ir atbilde uz šo jautājumu.

4. **Vai mūsu pārvaldības process ir proporcionāls sekām, vai katra metrika iet cauri tāda paša svara pārskatam neatkarīgi no likmēm?** Pārmērīgi smaga pārvaldība zemu likmju komandas metrikai palēnina darbu bez drošības ieguvuma; pārmērīgi viegla pārvaldība metrikai, kas baro publisku ziņojumu vai atalgojuma lēmumu, ir reāls risks. Attēlojiet savas pašreizējās metrikas pēc sekām un godīgi salīdziniet procesa svaru ar to.

5. **Kas notiek ar metrikas īpašumtiesībām, kad cilvēks, kas to izveidoja, maina lomu vai aiziet?** Metriku harta, kas pastāv tikai viena cilvēka galvā, pazūd kopā ar viņu. Pārbaudiet to, izvēloties metriku un jautājot, vai jauns darbinieks tikai no rakstiskas dokumentācijas varētu saprast tās definīciju, patiesības avotu un mērķi.

6. **Kā mēs zinātu, ja metrikas definīcija būtu kluši mainījusies?** Izmaiņas tajā, kā skaitlis tiek aprēķināts, bez nosaukuma maiņas vai piezīmes tā vēsturē, ir gandrīz neredzamas, līdz kāds salīdzina vecus un jaunus datus un atrod pārtraukumu, ko nevar izskaidrot. Apspriediet, vai jūsu metrikām šodien ir kāda izmaiņu žurnāla forma.

## Nozaru skatījums

**Jaunuzņēmums.** Formāla pārvaldība parasti ir pārmērīga piecu cilvēku komandai, kur visi jau zina, ko katrs skaitlis nozīmē. Viena disciplīna, ko tomēr vērts pieņemt agri, ir nosaukt vienu īpašnieku katrai metrikai rakstiski, jo tā maksā gandrīz neko un novērš apjukumu, kad pirmie darbinieki pievienojas un sāk jautāt, ko skaitlis nozīmē.

**Mazs uzņēmums.** Pārvaldība šeit galvenokārt nozīmē izvēlēties un pieturēties pie viena rīka kā patiesības avota katrai metrikai, nevis ļaut izklājlapām un platformas iebūvētajam informācijas panelim kluši novirzīties. Uzrakstiet hartu kā vienu kopīgu dokumentu, pat neformālu, lai jauns darbinieks varētu uzzināt, ko skaitlis nozīmē, nejautājot visapkārt.

**Liels uzņēmums.** Šeit pārvaldība atpelna savu vietu. Standartizējiet definīcijas visās uzņēmumvienībās, pieprasiet hartu visam, kas baro vadības rezultātu karti, un iebūvējiet atcelšanas pārskatu atkārtotā pārvaldības ritmā, jo informācijas paneļa izplūšana šādā mērogā ātri kļūst dārga, gan uzturēšanas izmaksās, gan uzticamības zaudējumā, kad divas nodaļas ziņo pretrunīgus skaitļus par to pašu.

**Valsts sektors.** Pārvaldībai šeit bieži ir juridiska vai audita dimensija: publicētiem darbības rādītājiem var būt jāatbilst likumā noteiktām ziņošanas prasībām, un definīcijas maiņa var radīt reālas politiskas sekas. Dokumentējiet metodoloģiju publiski, iesaldējiet definīcijas pa ziņošanas periodiem, ja vien izmaiņu pašu nepamato publiski, un uztveriet neatkarīgu metrikas definīcijas, ne tikai tās pašreizējās vērtības, auditu kā pastāvīgu pārvaldības praksi.

## Piemēri

**Uzņēmums.** Starptautisks programmatūras uzņēmums pēc iegādes integrācijas laikā atklāja, ka tā divas lielākās uzņēmumvienības definē „izvietošanas biežumu“ atšķirīgi: viena skaitīja katru nosūtījumu uz starpposma vidi, otra skaitīja tikai produkcijas laidienus. Vadība vairāk nekā gadu bija salīdzinājusi abu vienību piegādes sniegumu ar skaitļiem, kas patiesībā nebija salīdzināmi. Risinājums bija uzņēmuma mēroga metriku pārvaldības padome, kas publicēja vienu metriku definīciju glosāriju (atspoguļots šīs grāmatas tēmā 9.2), pieprasīja katrai komandai apliecināt atbilstību un vienā ceturksnī atcēla neskaidrās lokālās definīcijas.

**Valsts sektors.** Valsts statistikas birojs, kas atbildīgs par digitālo pakalpojumu darbības informācijas paneļa publicēšanu, atklāja, ka izmaiņas tajā, kā tika aprēķināts „atrisināts SLA ietvaros“, ko kluši veikusi inženieru komanda, labojot to, ko viņi uzskatīja par kļūdu, bija nobīdījušas galveno atbilstības rādītāju par vairākiem procentpunktiem bez jebkādas publiskas izmaiņu dokumentācijas. Birojs izveidoja formālu izmaiņu kontroles procesu jebkurai metrikas definīcijai, kas baro publisku ziņojumu: ierosinātām izmaiņām nepieciešams dokumentēts pamatojums, publicēts salīdzinājums pirms un pēc līdzās izmaiņai un nosauktas atbildīgās amatpersonas apstiprinājums, aizverot plaisu, kas bija ļāvusi agrākajām izmaiņām paiet nepamanītām.

## Biznesa pamatojums: motivācija, ROI un TCO

Pārvaldības atdeve ir novērstas saskaņošanas izmaksas. Katra stunda, kas pavadīta sanāksmē, kur divas komandas strīdas, kuras skaitlis ir pareizs, ir stunda, ko disciplinēta pārvaldība, viens patiesības avots, nosaukts īpašnieks, būtu pilnībā novērsusi. Uzņēmuma mērogā šīs izmaksas saasinās pa desmitiem komandu un var patērēt patiesi būtisku daļu no vadības uzmanības problēmai, ko vienas lapas harta katrai metriku kopai būtu novērsusi.

Vieglas pārvaldības prakses, hartas, nosaukta īpašnieka, periodiska pārskata, kopējās īpašumtiesību izmaksas ir pieticīgas un galvenokārt iepriekšējas. Alternatīva, atklāt gadu pēc lielas iniciatīvas, ka skaitļi, kuriem vadība uzticējās, nekad patiesībā nebija salīdzināmi, maksā dramatiski vairāk, gan izšķērdētā analīzē, gan uzticamības kaitējumā, labojot publisko vai iekšējo ierakstu pēc fakta.

## Antimodeļi un lamatas

- **Komandas īpašumtiesības nevis personas īpašumtiesības:** izkliedē atbildību, līdz neviens patiesībā neuztur definīciju.
- **Tās pašas nominālās metrikas paralēla aprēķināšana:** garantē galīgu nesaskaņu un dārgu saskaņošanu.
- **Harta, kas pastāv tikai kāda galvā:** pazūd brīdī, kad šis cilvēks maina lomu.
- **Metriku programma, kas tikai pievieno, nekad neatceļ:** rada informācijas paneļa izplūšanu, uz ko neviens nevar rīkoties.
- **Vienāds pārvaldības svars neatkarīgi no sekām:** palēnina zemu likmju darbu, nepietiekami aizsargājot augstu likmju publiskas vai ar atalgojumu saistītas metrikas.
- **Klusas definīciju izmaiņas:** metrikas nozīme mainās bez izmaiņu žurnāla, un vēsturiski salīdzinājumi kluši kļūst nederīgi.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Metrikām nav formālu īpašnieku; definīcijas dzīvo individuālā atmiņā un kluši novirzās pa komandām.
- **2. līmenis, Attīstība:** Dažas komandas raksta neformālu dokumentāciju savām metrikām, bet nav kopīga hartas formāta vai starpkomandu konsekvences.
- **3. līmenis, Standartizācija:** Katrai metrikai, kas šķērso komandas robežu, ir dokumentēta harta, nosaukts īpašnieks un viens saskaņots patiesības avots, ko īsteno visā organizācijā.
- **4. līmenis, Pārvaldība:** Atkārtots pārvaldības ritms pārskata metrikas, vai tās joprojām ir aktuālas, atceļ tās, kas vairs neatpelna savu vietu, un seko definīciju izmaiņām ar redzamu vēsturi.
- **5. līmenis, Orķestrēšana:** Pārvaldība ir proporcionāla sekām, kur iespējams automatizēta (metriku katalogs, kas atzīmē nedokumentētas vai bezīpašnieka metrikas), un organizācija pēc pieprasījuma var parādīt jebkura publicēta skaitļa pilnu izcelsmi.

## Idejas diskusijai

1. Vai jauns darbinieks tikai no dokumentācijas varētu uzzināt, ko mūsu trīs svarīgākās metrikas patiesībā nozīmē?
2. Kuras no mūsu metrikām divas dažādas sistēmas pašlaik aprēķina atšķirīgi?
3. Kad mēs pēdējo reizi atcēlām metriku un kā mēs izlēmām to darīt?
4. Vai mūsu pārvaldības process ir smagāks tur, kur sekas ir lielākās, vai tas ir vienāds?
5. Kam pieder mūsu organizācijas nozīmīgākā publiski redzamā metrika, vārdā?

## Galvenie secinājumi

- Katrai metrikai vajadzīgs **viens nosaukts īpašnieks**, nevis komanda, un **viens patiesības avots**, nevis paralēla aprēķināšana.
- Uzrakstiet īsu, dzīvu **metriku hartu** jebkurai metriku kopai, kas šķērso komandas robežu, norādot mērķi, ne-mērķus, īpašumtiesības un pārskatīšanas ritmu.
- **Atcelšana** ir tikpat svarīga pārvaldības disciplīna kā ieviešana; atlasiet apzināti.
- Mērogojiet pārvaldības stingrību pēc **sekām**, nevis pēc metriku skaita: smagāks process publiskām, vērtējošām vai ar atalgojumu saistītām metrikām.
- Metrikas definīcija var kluši novirzīties; sekojiet izmaiņām ar redzamu vēsturi, lai uzticība skaitlim pārdzīvotu personāla mainību.

## Avoti un papildu literatūra

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data Governance Program*, John Ladley (pārvaldības struktūras, kas piemērojamas metriku programmām).
- *Measuring and Managing Performance in Organizations*, Robert D. Austin (organizācijas disfunkcija ap metriku īpašumtiesībām un lietošanu).
- *Key Performance Indicators*, David Parmenter (metriku īpašumtiesības, definīciju disciplīna un pārskatīšanas ritms).
- ASV Valdības atbildības birojs (GAO), norādījumi par darbības mērīšanu un GPRA modernizācijas likums: valsts sektora metriku pārvaldība un izmaiņu kontrole.
