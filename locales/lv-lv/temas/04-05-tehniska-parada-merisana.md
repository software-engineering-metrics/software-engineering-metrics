# 4.5 Tehniskā parāda mērīšana

## Pārskats un motivācija

**[Tehniskais parāds](https://en.wikipedia.org/wiki/Technical_debt)** (technical debt), metafora, ko izveidoja Ward Cunningham, apraksta pagātnes īsceļu uzkrātās izmaksas: ērtus lēmumus, kas ļāva kaut ko piegādāt agrāk, bet vēlāk atstāja koda bāzi grūtāk maināmu, tāpat kā finanšu parāds ļauj tērēt tagad uz procentu cenas vēlāk. Katrai koda bāzei ir zināms tehniskais parāds, un tas automātiski nav kļūme; metaforas patiesā vērtība ir tā, ka tā ietver parādu kā pārvaldāmu kompromisu, nevis kā kaunpilnu noslēpumu vai neizbēgamu, pastāvīgu nastu. Šī tēma ir par šī kompromisa padarīšanu redzamu un pārvaldāmu ar mērīšanu, nevis atstāšanu kā neskaidru, pastāvīgi deprioritizētu satraukumu, ko katrs inženieris izjūt, bet neviens nevar rīkoties ar pierādījumiem.

Tēmas pirms šīs, sarežģītība (4.1), pārklājums (4.2), izmaiņu apjoms un karstpunkti (4.3) un statiskā analīze (4.4), katra atklāj vienu tehniskā parāda šķautni. Šīs tēmas uzdevums ir sintēze: pārvērst šos atsevišķos signālus, plus punktus, kas nekad neparādās nevienā automatizētā skenēšanā (nedokumentēts arhitektūras īsceļš, apzināti atlikta migrācija), vienā, prioritizētā, redzamā uzkrājumā, kas godīgi konkurē par ieguldījumu pret funkciju darbu, nevis zaudē šo konkurenci pēc noklusējuma tikai tāpēc, ka tam nav pievienotas metrikas un nav aizstāvja plānošanas sapulcēs.

Lielām komandām nepārvaldīts tehniskais parāds saasinās tā, kas ir patiesi bīstami un viegli nenovērtējami: katrs jauns īsceļš padara nākamo izmaiņu nedaudz grūtāku, kas rada spiedienu uz vairāk īsceļiem, kas saasina tālāk. Uzņēmumu un valsts organizācijas, kas uztur sistēmas daudzus gadus, ir īpaši pakļautas šai saasināšanās ietekmei, un šīs tēmas galvenais ieteikums, redzams, kvantificēts, prioritizēts parāda uzkrājums, ir mehānisms, kas ļauj organizācijai patiesi pārvaldīt kompromisu apzināti, nevis slīdēt krīzē.

## Galvenie principi

- **Tehniskais parāds ir apzināta metafora pārvaldāmam kompromisam, nevis kaunpilns noslēpums.** Daļa parāda, ko uzņemas apzināti, ir saprātīgs biznesa lēmums.
- **Nemērīts parāds pēc noklusējuma zaudē prioritizācijas konkurenci pret funkciju darbu**, nevis tāpēc, ka tas ir mazāk svarīgs, bet tāpēc, ka tam nav redzama aizstāvja.
- **Kvantificējiet parādu terminos, ko lēmumu pieņēmēji var svērt: labošanas izmaksas pret nēsāšanas izmaksām.** Neskaidrs apgalvojums „kods ir juceklis“ reti labi konkurē pret konkrētu funkcijas pieprasījumu.
- **Parāds saasinās.** Katrs jauns īsceļš padara turpmākās izmaiņas nedaudz grūtākas, un šī ietekme paātrinās, ja netiek pārvaldīta.
- **Ne viss parāds būtu jāatmaksā.** Daļu ir vērts nēsāt bezgalīgi, ja tā labošanas izmaksas pārsniedz izmaksas dzīvot ar to.

## Ieteikumi

### Izveidojiet redzamu, vienu tehniskā parāda uzkrājumu

Konsolidējiet signālus no šīs daļas agrākajām tēmām, sarežģītības izņēmumus, zema mutantu nogalināšanas līmeņa zonas, karstpunktus, neatrisinātus statiskās analīzes atradumus, līdzās parāda punktiem, ko var identificēt tikai cilvēks (arhitektūras īsceļš, atlikta atkarības atjaunināšana, nedokumentēts apiešanas risinājums), vienā redzamā uzkrājumā, ko izseko ar tādu pašu stingrību un redzamību kā jūsu funkciju uzkrājumu. Parāds, kas dzīvo tikai atsevišķu inženieru atmiņā vai izkaisītos koda komentāros, prioritizācijas vajadzībām faktiski nepastāv.

### Kvantificējiet katra parāda punkta izmaksas un tā nēsāšanas izmaksas

Katram punktam aplēsiet divus skaitļus: izmaksas to labot (inženierijas laiks, paša labojuma risks) un izmaksas to nēsāt nelabotu (cik daudz lēnāk iet saistītais darbs, cik daudz papildu defektu riska tas nes, cik daudz tas bloķē citu darbu). Šī ietvarošana, aizgūta tieši no finanšu parāda metaforas pašas loģikas, dod lēmumu pieņēmējiem reālu pamatu salīdzināšanai ar funkciju darba izmaksām un paredzamo vērtību, nevis abstraktu, nekvantificētu sūdzību.

### Prioritizējiet pēc ietekmes, nevis vecuma vai skaļākā aizstāvja

Klasificējiet parāda punktus pēc to nēsāšanas izmaksu un skartā koda aiztikšanas biežuma kombinācijas (tēmas 4.3 izmaiņu apjoma dati šeit ir tieši noderīgi): punkts reti modificētā koda bāzes stūrī, lai cik nepatīkams, ir daudz mazāk svarīgs nekā tāds, kas atrodas tieši jūsu aktīvākās izstrādes ceļā. Pretojieties prioritizēšanai pēc tā, kurš punkts uzkrājumā ir bijis visilgāk vai kuru inženieris aizstāv visneatlaidīgāk, no kuriem neviens uzticami nekorelē ar faktisko biznesa ietekmi.

### Piešķiriet speciālu, aizsargātu kapacitāti parāda novēršanai

Parāda uzkrājums, kam katrā plānošanas ciklā ir jākonkurē punkts pa punktam pret katru ienākošo funkciju pieprasījumu, mēdz konsekventi zaudēt, jo funkciju darbam parasti ir skaidrāks, tūlītējāks biznesa aizstāvis. Piešķiriet aizsargātu inženierijas kapacitātes procentu, izplatīts modelis ir kaut kur starp 10% un 20%, konkrēti parāda novēršanai, izlemtu iepriekš, nevis katru sprintu atkārtoti sarunātu, lai parāda atmaksa notiktu kā ikdienas lieta, nevis tikai krīzes sekās.

### Pieņemiet daļu parāda kā pastāvīgu un sakiet to skaidri

Ne katrs punkts pieder aktīvam novēršanas plānam. Kur labošanas izmaksas patiesi pārsniedz punkta nēsāšanas izmaksas bezgalīgi, īpaši kodam stabilā, reti aiztiktā, drīz izņemamā sistēmā, dokumentējiet šo lēmumu skaidri un pārvietojiet punktu uz apzināti deprioritizētu kategoriju, nevis ļaujiet tam bezgalīgi stāvēt aktīvā uzkrājumā, kur tā pastāvīgā klātbūtne kluši norāda uz darbu, kas nekad patiesībā nenotiks.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav formālas parāda izsekošanas | Nav pieskaitāmo izmaksu | Parāds pēc noklusējuma zaudē prioritizācijas konkurenci; saasinās neredzami |
| Neformāla, ad hoc parāda apzināšanās | Zemas pieskaitāmās izmaksas, zināma redzamība | Nekonsekventa; balstās uz individuālu atmiņu un aizstāvību |
| Formāls, kvantificēts parāda uzkrājums | Godīgi konkurē par ieguldījumu; ļauj informētus kompromisus | Prasa pastāvīgu uzturēšanu un kvantificēšanas disciplīnu |
| Aizsargāta, speciāla novēršanas kapacitāte | Nodrošina, ka atmaksa notiek konsekventi, ne tikai reaktīvi | Īstermiņā samazina kapacitāti, kas pieejama funkciju darbam |

Galvenā spriedze ir **tūlītējs piegādes spiediens pret ilgtermiņa uzturamību**. Funkciju darbam gandrīz vienmēr ir skaidrāks, tūlītējāks biznesa aizstāvis nekā parāda novēršanai, kas rada strukturālu spiedienu parādam zaudēt katru atsevišķu prioritizācijas lēmumu, pat ja tā kumulatīvās izmaksas ir augstas. Atrisiniet spriedzi, pilnībā izņemot parāda novēršanu no punkta pa punktam konkurences ar aizsargātu, iepriekš piešķirtu kapacitāti, lai kompromiss tiktu izlemts apzināti un iepriekš, nevis atkārtoti apstrīdēts, un parasti zaudēts, katrā atsevišķā plānošanas ciklā.

## Jautājumi apspriešanai ar komandu

1. **Vai mums ir viens, redzams tehniskā parāda uzkrājums vai parāda apzināšanās lielākoties dzīvo atsevišķu inženieru galvās?** Ja godīga atbilde ir pēdējais, tā ir vienīgā lielākā plaisa, ko šī tēma iesaka aizvērt vispirms.

2. **Mūsu augstākajam parāda punktam, vai mēs varētu norādīt tā labošanas izmaksas un nēsāšanas izmaksas pietiekami konkrēti, lai taisnīgi salīdzinātu ar funkcijas pieprasījumu?** Ja nē, praktizējiet šo kvantificēšanu kopā kā grupas vingrinājumu, izmantojot reālu, pašreizēju punktu.

3. **Kāds mūsu inženierijas kapacitātes procents faktiski iet parāda novēršanai un vai šis procents tika izlemts apzināti vai tas vienkārši ir tas, kas paliek pēc funkciju darba piešķiršanas?** Paskatieties uz saviem faktiskajiem nesenajiem sprintiem un aprēķiniet reālo skaitli, nevis paļaujieties uz iespaidu.

4. **Vai mūsu parāda uzkrājums tiek prioritizēts pēc patiesas biznesa ietekmes vai pēc tā, kurš punkts ir ticis aktualizēts visneatlaidīgāk vai ir stāvējis visilgāk?** Salīdziniet savu pašreizējo prioritizēšanu ar izmaiņu apjoma datiem (tēma 4.3) un paskatieties, vai abi sakrīt.

5. **Kuri parāda punkti mums būtu skaidri jāpieņem kā pastāvīgi, nevis jāļauj bezgalīgi stāvēt aktīvā uzkrājumā?** Identificējiet vismaz vienu reālu punktu, kur labošanas izmaksas patiesi pārsniedz nēsāšanas izmaksas, un apspriediet tā pārvietošanu uz skaidri deprioritizētu statusu.

6. **Kā mūsu parāda uzkrājums ir mainījies pēdējā gada laikā, audzis, sarucis vai palicis nemainīgs, un vai šī tendence atbilst mūsu intuīcijai?** Izsekojiet to laika gaitā, nevis skatieties tikai uz vienu momentuzņēmumu; tendence bieži ir informatīvāka nekā absolūtais izmērs jebkurā doto brīdi.

## Nozaru skatījums

**Jaunuzņēmums.** Apzināts, informēts parāds šajā posmā bieži ir saprātīga stratēģija: ātri piegādāt, lai apstiprinātu hipotēzi, ar skaidru plānu pārskatīt konkrētus īsceļus, ja produkts attaisnojas, ir likumīgs darījums, nevis kļūme. Risks ir pazaudēt izsekošanu, kuri īsceļi bija apzināti un atceļami pret tiem, kas ir kluši kļuvuši par pastāvīgām, nepārbaudītām saistībām, koda bāzei augot.

**Mazs uzņēmums.** Vienkāršs, koplietots saraksts, pat neformāls, kas nosauc jūsu zināmos īsceļus un to aptuvenās labošanas izmaksas, šajā mērogā parasti ir pietiekams. Galvenā disciplīna, ko vērts pieņemt, ir periodiski pārskatīt šo sarakstu, nevis ļaut tam kluši uzkrāties un kļūt neredzamam, kļūstot pazīstamam.

**Liels uzņēmums.** Aizsargāta, iepriekš piešķirta novēršanas kapacitāte šeit ir vissvarīgākā, jo atsevišķā prioritizācijas konkurence starp parādu un funkciju darbu uzticami dod priekšroku funkcijām pa desmitiem komandu vienlaikus bez strukturāla pretsvara. Standartizējiet parāda kvantificēšanas praksi visā organizācijā, lai parāda punktus varētu taisnīgi salīdzināt starp komandām portfeļa līmeņa ieguldījumu lēmumiem.

**Valsts sektors.** Ilgdzīvojošas sistēmas uzkrāj parādu gadu vai gadu desmitu laikā no pakāpeniskām, atsevišķi saprātīgām prasību izmaiņām, bieži bez jebkādas formālas parāda izsekošanas, līdz krīze piespiež jautājumu. Kvantificēts, redzams parāda uzkrājums ir patiesi pārliecinošs rīks modernizācijas budžeta pamatošanai uzraudzības struktūrām, jo tas pārvērš neskaidru apgalvojumu „sistēma ir veca“ konkrētā, izmaksātā ieguldījuma pamatojumā.

## Piemēri

**Uzņēmums.** Telekomunikāciju uzņēmuma norēķinu platforma bija uzkrājusi vairāk nekā desmit gadus neformāli atzīta, bet nekad formāli neizsekota tehniskā parāda, ar inženieriem ikdienā retrospektīvās atsaucoties uz „norēķinu dzinēju kā jucekli“ bez nekādas turpmākās rīcības. Jauns inženierijas direktors pieprasīja katrai komandai izveidot kvantificētu parāda uzkrājumu, aplēšot labošanas un nēsāšanas izmaksas katram punktam, un turpmāk piešķīra fiksētus 15% inženierijas kapacitātes parāda novēršanai. Gada laikā pieci augstāko nēsāšanas izmaksu punkti, kas pārstāvēja nelielu daļu no kopējā uzkrājuma pēc skaita, bija atrisināti, un izmaiņu kļūmju īpatsvars (tēma 2.10) ar norēķiniem saistītām izvietošanām izmērāmi uzlabojās, parādot nesamērīgo ietekmi, vispirms mērķējot uz augstāko nēsāšanas izmaksu punktiem, nevis strādājot cauri uzkrājumam patvaļīgā secībā.

**Valsts sektors.** Valsts statistikas aģentūras galvenā datu apstrādes sistēma, sākotnēji izveidota vairāk nekā divdesmit gadus agrāk, nekad nebija piedzīvojusi formālu parāda novērtējumu, neraugoties uz plašu neformālu darbinieku atzīšanu, ka ievērojamas daļas bija trauslas un slikti saprastas. Strukturēts parāda novērtējums, apvienojot statiskās analīzes atradumus, karstpunktu datus un intervijas ar dažiem atlikušajiem inženieriem, kas saprata vecākos komponentus, radīja kvantificētu, prioritizētu uzkrājumu, kas tieši atbalstīja daudzgadu modernizācijas budžeta pieprasījumu. Svarīgi, novērtējums arī skaidri identificēja vairākus stabilus, reti aiztiktus mantotos komponentus kā saprātīgus atstāšanai nemainītus, izvairoties no nevajadzīgi plašas un dārgas pilnas sistēmas pārrakstīšanas par labu mērķtiecīgam ieguldījumam konkrētajās jomās, ko dati parādīja kā nesošas augstākās pastāvīgās izmaksas.

## Biznesa pamatojums: motivācija, ROI un TCO

Tehniskā parāda apzinātas pārvaldības atdeve ir izvairīts saasinošs izmaksu pieaugums: katrs neatrisināts īsceļš padara turpmākās izmaiņas nedaudz grūtākas, un šī ietekme paātrinās bez iejaukšanās, galu galā radot koda bāzi, kas ir tik trausla, ka pat vienkāršas izmaiņas kļūst lēnas un riskantas. Telekomunikāciju piemērs iepriekš parāda atdevi konkrēti: neliela skaita augstāko nēsāšanas izmaksu punktu mērķēšana radīja izmērāmu piegādes un kvalitātes uzlabojumu, nesamērīgu pret pieticīgo kopējā uzkrājuma daļu, ko šie punkti pārstāvēja.

Kopējās īpašumtiesību izmaksas ir aizsargātā kapacitāte, kas piešķirta novēršanai, parasti 10% līdz 20% inženierijas laika, kas ir reālas, redzamas izmaksas, kas īstermiņā konkurē ar funkciju ātrumu. Šīs izmaksas ir vērts maksāt, jo alternatīva, nepārvaldīts, saasinošs parāds, galu galā maksā daudz vairāk palēninātā piegādē un paaugstinātos defektu līmeņos visā koda bāzē, ne tikai konkrētajos neatrisinātajos punktos.

## Antimodeļi un lamatas

- **Nav redzama, izsekota parāda uzkrājuma:** parāds pēc noklusējuma zaudē prioritizācijas konkurenci un saasinās neredzami.
- **Neskaidri, nekvantificēti parāda apgalvojumi:** reti labi konkurē pret konkrētiem, kvantificētiem funkciju pieprasījumiem plānošanā.
- **Parāda prioritizēšana pēc vecuma vai aizstāvības apjoma, nevis ietekmes:** novirza ierobežoto novēršanas kapacitāti.
- **Nav aizsargātas kapacitātes novēršanai:** parāda atmaksa notiek tikai reaktīvi, pēc krīzes, nevis kā ikdienas, apzināta prakse.
- **Viss parāds tiek uztverts kā vienlīdz vērts labošanas:** izšķērdē piepūli zemas ietekmes punktiem, kamēr augstu nēsāšanas izmaksu punkti paliek neatrisināti.
- **Parāda atstāšana bezgalīgi aktīvā uzkrājumā, nekad neizlemjot, ka tas ir pastāvīgs:** norāda uz turpmāku darbu, kas nekad patiesībā nenotiks, un piesārņo patieso prioritizāciju.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Tehniskais parāds tiek apspriests neformāli, bez izsekota uzkrājuma un kvantificēšanas; tas konsekventi zaudē funkciju darbam.
- **2. līmenis, Attīstība:** Dažas komandas izseko parādu neformāli, bet nav konsekventas kvantificēšanas, starpkomandu redzamības vai aizsargātas novēršanas kapacitātes.
- **3. līmenis, Standartizācija:** Redzams, kvantificēts parāda uzkrājums pastāv visā organizācijā, ar aizsargātu novēršanas kapacitāti, kas piešķirta konsekventi.
- **4. līmenis, Pārvaldība:** Parāda punkti tiek prioritizēti pēc izmērītas ietekmes (nēsāšanas izmaksas kopā ar izmaiņu apjomu), un pastāvīgi pieņemtais parāds tiek skaidri dokumentēts, nevis atstāts neskaidrs.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem, izmērāmiem piegādes vai kvalitātes uzlabojumiem, kas izsekojami mērķtiecīgai parāda novēršanai, un parāda pārvaldība ir ikdienas, uzticama ievade inženierijas ieguldījumu lēmumiem līdzās funkciju darbam.

## Idejas diskusijai

1. Kurš ir mūsu vienīgais augstākais nēsāšanas izmaksu parāda punkts tieši tagad un vai mēs varētu to kvantificēt?
2. Kāds mūsu kapacitātes procents šodien faktiski iet parāda novēršanai?
3. Kuru parāda punktu mums būtu skaidri jāpieņem kā pastāvīgu, nevis jāatstāj neskaidri uzkrājumā?
4. Vai mūsu parāda uzkrājums pēdējā gada laikā ir audzis, sarucis vai palicis nemainīgs?
5. Ko kvantificēts parāda novērtējums atklātu, ko mūsu pašreizējā neformālā apzināšanās palaiž garām?

## Galvenie secinājumi

- Tehniskais parāds ir **pārvaldāms kompromiss, nevis kaunpilns noslēpums**; kvantificējiet to, nevis atstājiet kā neskaidru, pastāvīgi deprioritizētu satraukumu.
- **Kvantificējiet labošanas izmaksas pret nēsāšanas izmaksām** katram punktam, lai tas taisnīgi konkurētu pret funkciju darbu.
- **Prioritizējiet pēc ietekmes** (nēsāšanas izmaksas kopā ar izmaiņu apjomu), nevis pēc vecuma vai aizstāvības apjoma.
- Piešķiriet **aizsargātu, speciālu novēršanas kapacitāti**, izlemtu iepriekš, jo parāds citādi uzticami zaudē punkta pa punktam konkurenci pret funkciju darbu.
- **Skaidri pieņemiet daļu parāda kā pastāvīgu**, kur labošanas izmaksas pārsniedz nēsāšanas izmaksas, nevis atstājiet to neskaidri aktīvā uzkrājumā.

## Avoti un papildu literatūra

- Cunningham, Ward, "The WyCash Portfolio Management System" (OOPSLA pieredzes ziņojums, 1992): tehniskā parāda metaforas izcelsme.
- *Managing Technical Debt: Reducing Friction in Software Development*, Philippe Kruchten, Robert Nord un Ipek Ozkaya (visaptveroša tehniskā parāda mērīšanas un pārvaldības apskate).
- *Refactoring: Improving the Design of Existing Code*, Martin Fowler (novēršanas paņēmieni, uz ko parāda uzkrājums galu galā balstās).
- *Your Code as a Crime Scene*, Adam Tornhill (karstpunktu analīze kā ievade parāda prioritizēšanai, tēma 4.3).
