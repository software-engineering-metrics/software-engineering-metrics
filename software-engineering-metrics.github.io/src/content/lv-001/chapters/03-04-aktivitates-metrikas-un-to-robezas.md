# 3.4 Aktivitātes metrikas un to robežas

## Pārskats un motivācija

**Aktivitāte** (Activity), burts A SPACE ietvarā (tēma 3.1), skaita inženierijas darba apjomu, kas novērojams no sistēmas telemetrijas: apņemšanās, atvērtos izmaiņu pieprasījumus, mainītās koda rindas, atstātos koda pārskatīšanas komentārus. Tā ir vieglāk izmērāmā SPACE dimensija, jo katrs no šiem notikumiem jau tiek automātiski reģistrēts rīkos, ko inženierijas komandas izmanto katru dienu, un tieši šī mērīšanas viegluma dēļ šī dimensija ir bīstamākā, kurai piešķirt pārāk lielu svaru. Aktivitāte ir reāls, likumīgs signāls, ja to izmanto uzmanīgi. Izmantota kā patstāvīgs produktivitātes aizstājējs, tā ir visvairāk manipulētā, visvairāk maldinošā metriku saime visā [programmatūras inženierijas](https://en.wikipedia.org/wiki/Software_engineering) mērīšanas vēsturē.

Pamatproblēma ir tā, ka aktivitāte mēra kustību, nevis vērtību. Apņemšanās skaits neatšķir apņemšanos, kas elegantā veidā atrisināja grūtu problēmu, no apņemšanās, kas sadalīja vienu jēgpilnu izmaiņu piecās, lai izskatītos produktīvāk (tēmas 1.2 aizvietošanas manipulācija, piemērota tieši šai metriku saimei). Mainītās koda rindas atalgo vārdbagātību pār daudz vērtīgāku prasmi dzēst nevajadzīgu kodu. Inženieris, kas pavada veselu dienu dziļā, nepārtrauktā domāšanā, pirms uzraksta desmit elegantas, labi pārbaudītas rindas, šīs metrikas izskatās mazāk „aktīvs“ nekā tāds, kas apņemas seklas, nepārskatītas izmaiņas ik pa divdesmit minūtēm, kaut arī pirmais ļoti bieži rada daudz vairāk reālas vērtības.

Lielām komandām kārdinājums izmantot aktivitātes metrikas individuālai vērtēšanai ir pastāvīgs un labi dokumentēts, jo aktivitāti ir viegli attiecināt uz konkrētu personu un viegli aprēķināt automātiski, atšķirībā no grūtākiem, godīgākiem signāliem citās SPACE dimensijās. Šī tēma pastāv konkrēti, lai nosauktu šo kārdinājumu un dotu komandām valodu un pierādījumus tam pretoties, jo tiklīdz organizācija sāk individuāli klasificēt inženierus pēc apņemšanās skaita vai koda rindām, kaitējums sadarbībai, koda kvalitātei un morālei ir labi dokumentēts un grūti atceļams.

## Galvenie principi

- **Aktivitāte mēra kustību, nevis vērtību.** Tā ir likumīgs konteksta signāls, nekad patstāvīgs produktivitātes aizstājējs.
- **Šī ir vēsturiski visvairāk ļaunprātīgi izmantotā metriku saime programmatūras inženierijas mērīšanā.** Uztveriet šo vēsturi kā brīdinājumu, nevis sakritību.
- **Individuāla aktivitātes klasificēšana ir gandrīz vienmēr kaitīga.** Tā bojā sadarbību, atalgo redzamu aizņemtības darbu un gandrīz uzreiz aicina manipulāciju.
- **Aktivitātes dati ir visnoderīgākie apkopojumā, kā konteksts citām dimensijām**, nevis kā neatkarīgs signāls par jebkuru atsevišķu personu vai komandu.
- **Dziļš, vērtīgs darbs bieži izskatās kluss aktivitātes informācijas panelī.** Metriku saime ir strukturāli novirzīta pret tieši to domāšanas veidu, kas rada labākos inženierijas rezultātus.

## Ieteikumi

### Nekad neklasificējiet un nevērtējiet indivīdus pēc neapstrādātiem aktivitātes skaitiem

Tas ir grūtākais, svarīgākais noteikums šajā tēmā. Apņemšanās skaitam, koda rindām un izmaiņu pieprasījumu skaitam nekad nevajadzētu parādīties individuālā snieguma pārskatā, salīdzinošā klasifikācijā vai jebkurā kontekstā, kur inženiera kompensācija, stāvoklis vai reputācija ir atkarīga no skaitļa. Tas tieši izriet no tēmas 1.2 stimulu pakļaušanas principa: brīdī, kad aktivitāte kļūst par stimulētu individuālu metriku, manipulācija seko gandrīz uzreiz, un rezultātā iegūtā uzvedība, apņemšanos uzpūšana, izmaiņu triviāla sadalīšana, izvairīšanās no dziļa, neglaimojoša darba, kas rada maz redzamu notikumu, aktīvi kaitē organizācijai.

### Izmantojiet aktivitātes datus apkopojumā, kā kontekstu, nevis kā spriedumu

Aktivitātes dati kļūst patiesi noderīgi, kad tie tiek apkopoti komandas līmenī un lasīti līdzās citām SPACE dimensijām: straujš komandas līmeņa apņemšanās aktivitātes kritums, kas sakrīt ar apmierinātības pieaugumu, var norādīt, ka komandai beidzot bija vieta dziļi pārdomāt un atmaksāt tehnisko parādu, pozitīvs, nevis negatīvs modelis. Lasīts izolēti, tas pats kritums izskatās satraucošs. Konteksts no citām dimensijām ir tas, kas padara aktivitātes datus interpretējamus, nevis maldinošus.

### Dodiet priekšroku ar kvalitāti saistītiem aktivitātes signāliem pār neapstrādātu apjomu

Kur aktivitātes dati vispār ir noderīgi, dodiet priekšroku signāliem, kas koriģēti pēc kvalitātes, pār neapstrādātiem skaitiem: izmaiņu pieprasījuma izmērs attiecībā pret pārskatīšanas dziļumu (tēma 2.9) vai jaunā koda attiecība pret noņemto kodu, kas var atklāt, vai komanda uzkrāj sarežģītību vai aktīvi vienkāršo. Šie koriģētie signāli joprojām ir aktivitātes dimensijas dati, bet pretojas rupjākajai manipulācijai, ko aicina neapstrādāti skaiti.

### Vērojiet konkrēti aizvietošanas manipulācijas modeli aktivitātes datos

Visbiežākais veids, kā aktivitātes metrikas tiek manipulētas, ir tieši tēmas 1.2 aizvietošanas modelis: patiesi jēgpilna darba sadalīšana daudzos mazos, triviālos notikumos, lai uzpūstu skaitu. Ja apņemšanās vai izmaiņu pieprasījumu biežums pieaug, kamēr izmaiņu pamatā esošā sarežģītība vai izmērs strauji krītas, izmeklējiet, pirms atzīstat reālu produktivitātes uzlabojumu, izmantojot to pašu diagnostikas disciplīnu, ko tēma 2.10 iesaka izvietošanas biežumam.

### Skaidri nosauciet un attieciet aktivitātes teātri

**Aktivitātes teātris** ir darbs, kas veikts, apzināti vai nē, galvenokārt tāpēc, ka tas ir redzams un saskaitāms, nevis tāpēc, ka tas ir vērtīgs: biežas mazas apņemšanās, redzama vēla vakara aktivitāte vai redzama aizņemtība kopīgajos kanālos. Šī modeļa skaidra nosaukšana jūsu komandai un pārredzamība, ka vadība neizmanto neapstrādātu aktivitāti, lai vērtētu ieguldījumu, novērš lielu daļu stimula, lai tas vispār notiktu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Individuāla aktivitātes klasifikācija | Vienkārša, viegli aprēķināma, šķiet tieši rīcībspējīga | Manipulēta gandrīz uzreiz; bojā sadarbību un morāli; mēra nepareizo lietu |
| Aktivitātes mērīšanas pilnīga trūkums | Pilnībā izvairās no ļaunprātīgas izmantošanas riska | Zaudē patiesi noderīgu konteksta signālu komandas līmeņa modeļu pamanīšanai |
| Komandas līmeņa apkopota aktivitāte, lasīta kontekstā | Dod noderīgu kontekstu bez individuāla riska | Prasa disciplīnu interpretēt līdzās citām dimensijām, nevis izolēti |
| Kvalitātes koriģēti aktivitātes signāli | Pretojas rupjākajai neapstrādāto skaitu manipulācijai | Sarežģītāk aprēķināt un izskaidrot nekā vienkāršu skaitu |

Galvenā spriedze ir **lietderība pret ļaunprātīgas izmantošanas risku**. Aktivitātes dati, kas uzmanīgi lasīti apkopojumā un kontekstā, ir patiesi noderīgi, lai pamanītu modeļus, piemēram, neilgtspējīgu tempu vai komandu, kas kluši atrod vietu tehniskā parāda risināšanai. Tie paši dati, kas izmantoti kā individuāla rezultātu karte, ir gandrīz vienmērīgi kaitīgi. Atrisiniet spriedzi, nevis pilnībā izvairoties no aktivitātes datiem, bet veidojot stingru organizatorisku noteikumu pret individuālu izmantošanu, vienlaikus pieļaujot un pat mudinot pārdomātu, kontekstualizētu komandas līmeņa izmantošanu.

## Jautājumi apspriešanai ar komandu

1. **Vai kāds mūsu organizācijā ir kādreiz ticis vērtēts, formāli vai neformāli, izmantojot neapstrādātu aktivitātes skaitli, piemēram, apņemšanās vai koda rindas?** Pajautājiet to tieši un esiet gatavi neērtai, bet nepieciešamai atbildei; šī ļaunprātīgā izmantošana bieži notiek kluši, ar vadītāja garāmejot teiktu piezīmi, nekad nekļūstot par oficiālu politiku.

2. **Kā aktivitātes teātris izskatītos tieši mūsu komandā un vai esam redzējuši tā pazīmes?** Šī modeļa konkrētās, ticamās formas nosaukšana jūsu pašu komandā padara daudz vieglāk to atpazīt, ja tas sāk notikt.

3. **Kad mūsu komandas līmeņa aktivitātes dati pakustas, vai mēs tos interpretējam līdzās citām SPACE dimensijām vai izolēti?** Aktivitātes kritums, lasīts izolēti, izskatās satraucošs; tas pats kritums, lasīts līdzās apmierinātības vai snieguma uzlabojumam, var izskatīties kā patiesi pozitīvs modelis. Pārbaudiet savu faktisko pārskatīšanas praksi pret šo atšķirību.

4. **Vai esam kādreiz redzējuši apņemšanās vai izmaiņu pieprasījumu biežuma pieaugumu, ko pavada sarukošs vidējais izmaiņu izmērs, kas liecina par triviālu sadalīšanu, nevis patiesu produktivitātes ieguvumu?** Izvelciet reālus datus un pārbaudiet šo konkrēto aizvietošanas manipulācijas modeli.

5. **Kā mēs pašlaik runājam par to, „kurš dod vislielāko ieguldījumu“ mūsu komandā un vai šī saruna netieši balstās uz aktivitātes datiem pat bez formālas metrikas?** Neformāla, nemērīta novirze uz redzamu aizņemtību var veidot uztveri un atalgojumu pat bez skaidras uz aktivitāti balstītas politikas; izceliet to godīgi.

6. **Kā izskatās patiesi vērtīgs, bet kluss darbs, dziļa domāšana, rūpīgs dizains, mentorēšana, mūsu komandā un kā mēs nodrošinām, ka tas tiek atzīts, kaut arī rada maz redzamu aktivitātes datu?** Šis jautājums ir pozitīvais papildinājums iepriekšējiem: kluso, labo darbu nosaukšana palīdz pasargāt to no pārredzēšanas par labu skaļākam, saskaitāmākam darbam.

## Nozaru skatījums

**Jaunuzņēmums.** Ar nelielu, cieši sadarbojošos komandu aktivitātes dati parasti ir redzami tieši bez informācijas paneļa nepieciešamības, un individuālās klasifikācijas risks, pret ko šī tēma brīdina, ir mazāk ticams vienkārši tāpēc, ka ikviens jau zina, pie kā strādā visi pārējie. Risks tā vietā ir dibinātājs, kas neapzināti dod priekšroku redzami „aizņemtai“ uzvedībai, pieņemot agrīnus pieņemšanas darbā vai kapitāla lēmumus.

**Mazs uzņēmums.** Aktivitātes datus no jūsu esošajiem rīkiem ir pieņemami apskatīt vispārīgai komandas caurlaidības izjūtai, bet pretojieties to izmantošanai, lai tieši salīdzinātu atsevišķus dalībniekus; mazas komandas reālā vērtība bieži koncentrējas dažos cilvēkos, kas veic klusu, augstas sviras darbu, ko apņemšanās skaita skats sistemātiski nenovērtētu.

**Liels uzņēmums.** Šeit individuālās klasifikācijas kārdinājums ir spēcīgākais un visnodarīgākais, jo aktivitātes dati ir vieglākais signāls, ko izvilkt snieguma pārskatīšanas procesam, kas aptver tūkstošiem inženieru, un spiediens atrast *kādu* kvantificējamu ievadi ir reāls. Izveidojiet skaidru, paziņotu, ieviestu politiku pret individuālu aktivitātes klasifikāciju un periodiski auditējiet snieguma pārskatīšanas praksi, lai apstiprinātu, ka politika patiesi tiek ievērota praksē, ne tikai deklarēta.

**Valsts sektors.** Aktivitātes metrikas var būt kārdinošas, lai tās citētu publiskā ziņojumā kā produktivitātes pierādījumu („desmit tūkstoši apņemšanos šogad“), bet šāda veida virsraksts ir gandrīz bezjēdzīgs un var aicināt tieši nepareizu pārbaudi, tiklīdz zinošs pārskatītājs norāda, ka neapstrādāta aktivitāte neko nesaka par rezultātiem. Tā vietā ziņojiet rezultātu un snieguma datus (tēma 3.3) un izvairieties no aktivitātes skaitiem jebkurā ārēji vērstā saziņā.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmuma inženierijas vadība bez formālas politikas bija sākusi neformāli atsaukties uz individuālu apņemšanās biežuma datiem paaugstināšanas sarunās. Iekšējais pārskats, ko izraisīja nesaistīts aiztecināšanas analīzes projekts, atklāja, ka inženieriem, kas strādāja pie uzņēmuma sarežģītākajām, visvērtīgākajām sistēmām, prasot ilgus rūpīga dizaina darba periodus pirms jebkāda koda uzrakstīšanas, bija sistemātiski zemāks apņemšanās skaits nekā inženieriem uz vienkāršākām, pakāpeniskāk attīstītām sistēmām, un rezultātā viņi tika smalki nelabvēlīgi vērtēti paaugstināšanas sarunās. Vadība izdeva skaidru, paziņotu politiku, aizliedzot atsauces uz aktivitātes skaitiem snieguma un paaugstināšanas diskusijās, un novirzīja paaugstināšanas pierādījumus uz daudzsignālu snieguma pieeju no tēmas 3.3.

**Valsts sektors.** Digitālo pakalpojumu aģentūra, atrodoties spiedienā parādīt produktivitāti likumdošanas uzraudzības komitejai, sākotnēji ierosināja ziņot par kopējām apņemšanās un uzrakstītajām koda rindām visā tās inženierijas programmā kā pierādījumu piegādātajai vērtībai. Iekšējais tehniskais padomnieks iebilda, pareizi norādot, ka šāds ietvarojums aicināja tieši nepareizu pārbaudi, jo tehniski lasītprasmīgs komitejas loceklis varēja viegli norādīt, ka neapstrādāts koda apjoms neko nesaka par to, vai kods darbojās vai bija svarīgs. Aģentūras pārskatītais ziņojums tā vietā izmantoja rezultātu metrikas (tēma 5.3): pilsoņu ziņoto kļūdu samazinājumu un veiksmīgas pašapkalpošanās pabeigšanas pieaugumu, kas komitejas jautājumu laikā noturējās daudz labāk, nekā to būtu darījuši aktivitātes skaitļi.

## Biznesa pamatojums: motivācija, ROI un TCO

Aktivitātes metriku pareizas izmantošanas atdeve, izmantojot tās kontekstuāli, nevis kā individuālas rezultātu kartes, ir izvairīts kaitējums: organizācijas, kas individuāli klasificē inženierus pēc aktivitātes, uzticami redz manipulācijas uzvedību, samazinātu sadarbību (inženieri sargā savu redzamo izvadi, nevis palīdz komandas biedram) un sistemātisku novirzi pret dziļu, augstas sviras darbu, kas bieži rada vislielāko vērtību, vienlaikus radot vismazāk redzamas aktivitātes. Šī kaitējuma atcelšana, kad tas ir iesakņojies snieguma pārskatīšanas kultūrā, ir patiesi grūta un lēna.

Šīs lamatu novēršanas kopējās izmaksas galvenokārt ir organizatoriska disciplīna: skaidra politika, konsekventi ieviesta, pret individuālu aktivitātes klasifikāciju un apņemšanās ieguldīt grūtākā, godīgākā snieguma mērīšanā, kas aprakstīta tēmā 3.3, tās vietā. Šī disciplīna maksā mazāk nekā nepareizi virzītie paaugstināšanas lēmumi, bojātā sadarbība un manipulācijas uzvedība, ko individuālās aktivitātes metrikas uzticami rada laika gaitā.

## Antimodeļi un lamatas

- **Individuāla klasifikācija pēc apņemšanās skaita vai koda rindām:** visnodarīgākā, vēsturiski visbiežākā ļaunprātīga izmantošana visā šajā grāmatā.
- **Aktivitātes teātris:** darbs, kas veikts galvenokārt redzamības, nevis vērtības dēļ, pilnīgi paredzama atbilde uz uz aktivitāti balstītu vērtēšanu.
- **Komandas līmeņa aktivitātes krituma interpretēšana izolēti, nepārbaudot citas SPACE dimensijas:** var sajaukt patiesi pozitīvu modeli ar satraucošu.
- **Neapstrādātu aktivitātes skaitu citēšana ārējā vai vadībai vērstā saziņā:** aicina tieši nepareizu pārbaudi un maz pasaka par faktisko vērtību.
- **Dziļa, rūpīga darba, kas rada maz redzamu notikumu, sistemātiska nenovērtēšana:** strukturāla novirze, kas ietverta visā šajā metriku saimē.
- **Neformāla, bezpolitikas aktivitātes novirze, kas ielīst paaugstināšanas vai pārskatīšanas sarunās:** kaitīga pat bez oficiālas metrikas aiz tās.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Aktivitātes metrikas tiek izmantotas, formāli vai neformāli, lai vērtētu vai klasificētu indivīdus, bez izpratnes par risku.
- **2. līmenis, Attīstība:** Pastāv zināma izpratne par risku, bet nav skaidras politikas, kas neļautu aktivitātes datiem neformāli ietekmēt pārskatus vai paaugstināšanas diskusijas.
- **3. līmenis, Standartizācija:** Skaidra, paziņota organizācijas mēroga politika aizliedz individuālu aktivitātes klasifikāciju, un aktivitātes dati tiek izmantoti tikai apkopotā, komandas līmeņa kontekstā.
- **4. līmenis, Pārvaldība:** Snieguma pārskatīšanas un paaugstināšanas prakse tiek periodiski auditēta, lai apstiprinātu, ka politika tiek ievērota praksē, un kvalitātes koriģēti aktivitātes signāli aizstāj neapstrādātus skaitus, kur aktivitātes dati vispār tiek izmantoti.
- **5. līmenis, Orķestrēšana:** Organizācija ir uzskatāmi novirzījusi vērtēšanas kultūru prom no aktivitātes metrikām uz tēmas 3.3 daudzsignālu snieguma pieeju, ar redzamu sadarbības uzlabojumu un samazinātu manipulācijas uzvedību kā pierādījumu, ka maiņa darbojās.

## Idejas diskusijai

1. Vai kāds šeit kādreiz ir jutis, ka tiek vērtēts, pat neformāli, pēc tā, cik „aizņemta“ izskatījās viņa aktivitāte?
2. Kā aktivitātes teātris izskatītos tieši mūsu komandā?
3. Vai mums ir skaidra, rakstiska politika pret individuālu aktivitātes klasifikāciju un vai tā tiek patiesi ievērota?
4. Kāds kluss, augstas vērtības darbs mūsu komandā pašlaik rada vismazāk redzamu aktivitātes datu?
5. Kā mēs pārprojektētu savus snieguma pārskatīšanas pierādījumus, lai pilnībā noņemtu aktivitātes skaitus?

## Galvenie secinājumi

- Aktivitāte mēra **kustību, nevis vērtību**; tā ir vēsturiski visvairāk ļaunprātīgi izmantotā metriku saime programmatūras inženierijā.
- **Nekad neklasificējiet un nevērtējiet indivīdus** pēc neapstrādātiem aktivitātes skaitiem; tas ir grūtākais un svarīgākais noteikums šajā tēmā.
- Izmantojiet aktivitātes datus **apkopojumā, kā kontekstu** citām SPACE dimensijām, nekad kā patstāvīgu spriedumu.
- Vērojiet **aktivitātes teātri** un **aizvietošanas manipulācijas modeli** (tēma 1.2) konkrēti šajā metriku saimē.
- Dziļš, augstas vērtības darbs bieži rada **vismazāk redzamu aktivitātes datu**; pasargājiet to no sistemātiskas nenovērtēšanas.

## Avoti un papildu literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck un Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, Tom DeMarco un Timothy Lister (arguments pret inženieru mērīšanu pēc redzamas aizņemtības).
- *Deep Work: Rules for Focused Success in a Distracted World*, Cal Newport (kluso, nepārtraukto darba vērtība, ko aktivitātes metrikas sistemātiski nenovērtē).
- *The Tyranny of Metrics*, Jerry Z. Muller (metriku fiksācija un tās izmaksas, tieši piemērojamas uz aktivitāti balstītai vērtēšanai).
