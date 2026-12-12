# 2.2 Plūsmas elementi: funkcijas, defekti, riski un parāds

## Pārskats un motivācija

**Plūsmas elements** ir Flow Framework darba vienība, un katrs plūsmas elements pieder tieši vienam no četriem veidiem: **funkcijas**, jauna biznesa vērtība vai spēja, kas piegādāta klientam; **defekti**, kvalitātes labojumi kļūdām, ko atradušī lietotāji vai testēšana; **riski**, drošības, atbilstības, privātuma un pārvaldības darbs, kas aizsargā biznesu; un **parāds**, [tehniskais parāds](https://en.wikipedia.org/wiki/Technical_debt), arhitektūras uzlabojumi un infrastruktūras darbs, kas nodrošina turpmāku ātrumu. Tēma 2.1 ieviesa sistēmu, kurai šīs četras kategorijas pieder; šī tēma iedziļinās pašā taksonomijā, jo kategorijas sniedz vērtību tikai tad, ja komanda klasificē savu darbu tajās godīgi un konsekventi.

Plūsmas elementu noteicošā īpašība ir tā, ka sadale starp četriem veidiem ir **nulles summas spēle**: jebkurā periodā pastāv fiksēts inženierijas kapacitātes apjoms, un katra stunda, kas pavadīta funkcijai, ir stunda, kas nav pavadīta parādam, riskam vai defektu darbam. Tas nav jauns fakts par programmatūras piegādi, katrs inženierijas vadītājs jau zina, ka kapacitāte ir ierobežota, bet lielākajai daļai organizāciju nav konsekventa, godīga veida, kā redzēt faktisko sadalījumu. Sprinta ātrums skaita stāsta punktus neatkarīgi no veida; izdegušais atliktais darbs izskatās identisks, vai aiz tā bija jauna norēķinu plūsma vai trīs mēneši neglamūras drošības labošanas. Plūsmas elementi pastāv tieši, lai padarītu šo neredzamo sadalījumu redzamu.

Lielām komandām šī redzamība maina resursu sarunas dabu. Tā vietā, lai inženierijas vadītājs izvirzītu nekvantificētu argumentu, ka „mums vajag vairāk laika tehniskajam parādam“, plūsmas elementu klasifikācija rada faktisku skaitli, parāds patērēja 30% no pagājušā ceturkšņa kapacitātes, ko var apspriest, aizstāvēt un apzināti pielāgot kopā ar biznesa ieinteresētajām pusēm. Uzņēmumu organizācijas, kas vada daudzas vienlaicīgas produktu līnijas, un valsts aģentūras, kas līdzsvaro jaunu iedzīvotājiem paredzētu funkcionalitāti pret mantotās sistēmas risku, abas ir atkarīgas no šāda veida aizstāvama, kvantificēta kompromisa daudz vairāk nekā no privātas, neformālas sajūtas, ka „mēs tērējam pārāk daudz laika uzturēšanai“.

## Galvenie principi

- **Katrs plūsmas elements pieder tieši vienam veidam.** Vienas klasifikācijas uzspiešana, nevis jaukta vai neskaidra pieļaušana, padara taksonomiju lietojamu apkopotai ziņošanai.
- **Sadale ir nulles summas, nevis saskaitāma.** Vairāk kapacitātes funkcijām obligāti ir mazāk kapacitātes defektiem, riskam un parādam tajā pašā periodā.
- **Nav universāli veselīga sadalījuma.** Jauns produkts izaugsmes fāzē likumīgi drīkst sasvērties uz funkcijām; nobriedusi sistēma ar reālu tehnisko risku likumīgi drīkst sasvērties uz parāda un riska darbu.
- **Parāda un riska darbs bez šīs disciplīnas ir hroniski nepietiekami ziņots.** Tas mēdz notikt klusi, absorbēts vispārīgos „inženierijas uzdevumos“, līdz plūsmas elementu klasifikācija to izved atklātībā.
- **Klasifikācijas kvalitāte nosaka visu taksonomijas vērtību.** Taksonomija, kas piemērota nekonsekventi vai kurai manipulēts pēc fakta, rada skaitļus, kas aktīvi maldina, nevis informē.

## Ieteikumi

### Klasificējiet katru vienību pieņemšanas brīdī, izmantojot rakstisku definīciju katram veidam

Vienojieties par kodolīgu, rakstisku definīciju tam, kas jūsu konkrētajā kontekstā skaitās funkcija, defekts, risks un parāds, un pieprasiet, lai katrs jauns darba gabals tiktu klasificēts pret šo definīciju brīdī, kad tas ienāk vērtības plūsmā, nevis pēc tā pabeigšanas. Iepriekš saskaņota definīcija pretojas kārdinājumam klasificēt atpakaļejoši, balstoties uz to, kā darba gabals izrādījās izskatāmies, un tas ir tieši manipulācijas risks, ko šī tēma nosauc tieši zemāk.

### Ziņojiet plūsmas sadalījumu kā tendenci, nevis vienu momentuzņēmumu

Viena perioda sadalījums pasaka mazāk nekā tendence pa vairākiem periodiem. Stabila novirze uz vienu elementa veidu, funkcijas aug, kamēr parāds kluši sarūk ceturksni pēc ceturkšņa, ir daudz spēcīgāks signāls nekā jebkura viena perioda skaitlis, un tas parasti ir modelis, ko vērts pacelt ar ieinteresētajām pusēm, pirms tas kļūst par krīzi, nevis pēc tam.

### Nosakiet apzinātu mērķa sadalījumu kopā ar biznesa ieinteresētajām pusēm, ne tikai inženieriju

Izlemiet kopā ar produkta un biznesa vadību, kā izskatās veselīgs sadalījums jūsu konkrētās vērtības plūsmas pašreizējai fāzei, un periodiski pārskatiet šo mērķi, nevis ļaujiet tam novirzīties pēc noklusējuma. Jauns, izaugsmes fāzes produkts un nobriedusi, stabilitātes fāzes sistēma likumīgi ir ar atšķirīgiem veselīgiem mērķiem, un pašam mērķim jābūt apspriestam biznesa lēmumam, nevis kaut kam, ko inženierija kluši izlemj viena pati.

### Pārbaudiet plūsmas elementu klasifikāciju pret neatkarīgiem pierādījumiem

Periodiski salīdziniet savu plūsmas sadalījumu ar metrikām, kas nav atkarīgas no pašklasifikācijas: izlaisto defektu līmeni (tēma 5.1), tehniskā parāda mērījumu (tēma 4.5) un ievainojamību pārvaldības metrikām (tēma 6.4). Ja defekti vai ievainojamības pieaug, kamēr „defektu“ un „riska“ plūsmas elementu daļas paliek nemainīgas vai sarūk, šī neatbilstība ir skaidrākais pieejamais signāls, ka klasifikācija ir novirzījusies no realitātes.

### Īpaši vērojiet funkciju fabrikas modeli

Kad plūsmas sadalījums rāda, ka funkcijas konsekventi absorbē gandrīz visu kapacitāti, ceturksni pēc ceturkšņa, un parāda un riska darbs nekad nepaceļas virs simboliskas daļas, šis modelis (dažkārt saukts par „funkciju fabriku“) parasti nozīmē, ka parāds un risks tiek badināti no kapacitātes, nevis ka sistēmai patiesi nav vajadzīga uzturēšana. Šis modelis ir ērts īstermiņā un dārgs vēlāk, galu galā parādoties kā kvalitātes vai drošības krīze, kas ierodas bez brīdinājuma plūsmas sadalījuma diagrammā, jo pamatā esošā uzkrāšanās nekad nebija redzama.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav formālas klasifikācijas (vispārīgs atliktais darbs) | Nav procesa sloga | Parāda, riska un defektu darbs paliek neredzams; grūti aizstāvēt resursu lēmumus |
| Četru veidu plūsmas elementu klasifikācija | Padara kapacitātes sadali redzamu un apspriežamu ar ieinteresētajām pusēm | Prasa pieņemšanas laika disciplīnu un rakstisku, saskaņotu definīciju katram veidam |
| Smalkāka klasifikācija (daudz apakšveidu) | Vairāk diagnostisko detaļu | Vairāk klasifikācijas piepūles; vairāk skaitļu, ko izskaidrot ieinteresētajām pusēm |
| Atpakaļejoša klasifikācija | Vieglāk piemērot, nav iepriekšējas procesa maiņas | Ļoti pakļauta manipulācijai; klasifikācija novirzās uz to, kas izskatās vislabāk |

Galvenā spriedze ir **klasifikācijas disciplīna pret procesa slogu**. Četru veidu taksonomija ir apzināti rupja, pietiekami rupja, lai vienības klasificēšana aizņemtu sekundes, nevis debates, bet šī rupjība turas tikai tad, ja klasificēšanas pieņemšanas brīdī, pret rakstisku definīciju, disciplīna tiek patiesi uzturēta. Atrisiniet spriedzi, saglabājot taksonomiju tieši tik vienkāršu, četri veidi, ne vairāk, un ieguldot jebkuru papildu stingrību audita solī (pārbaude pret neatkarīgiem pierādījumiem), nevis sarežģītākā klasifikācijas shēmā, kas noārdās zem reālas slodzes.

## Jautājumi apspriešanai ar komandu

1. **Ja mēs klasificētu visu, ko mūsu komanda piegādāja pagājušajā ceturksnī, kāds būtu faktiskais sadalījums starp funkcijām, defektiem, risku un parādu un vai tas pārsteigtu mūsu ieinteresētās puses?** Lielākā daļa komandu nekad nav godīgi veikušas šo vingrinājumu. Mēģiniet to ar reāliem datiem, pirms pieņemat, ka jau zināt atbildi.

2. **Vai mums ir rakstiska, saskaņota definīcija tam, kas mūsu konkrētajā kontekstā skaitās funkcija pret parādu pret risku, vai klasifikācija ir atkarīga no tā, kurš nejauši marķē biļeti?** Neformāla, nekonsekventa definīcija rada skaitļus, kas izskatās precīzi, bet patiesībā nav salīdzināmi periodu pa periodam.

3. **Vai mūsu plūsmas sadalījums jebkad ir stabili novirzījies uz vienu elementa veidu, neviens to apzināti nelemjot?** Lēnu novirzi ir viegli palaist garām periodu pa periodam, bet tā ir acīmredzama, tiklīdz attēlota kā tendence. Izvelciet vairākus datu periodus, ja tie jums ir, un godīgi meklējiet šo modeli.

4. **Kā izskatītos veselīgs plūsmas sadalījums mūsu produkta pašreizējai fāzei un vai mēs patiesībā esam par šo mērķi vienojušies ar biznesa ieinteresētajām pusēm?** Lielākā daļa organizāciju nekad nav padarījušas šo mērķi skaidru, kas nozīmē, ka nav kopīga pamata, lai pamanītu, kad faktiskais sadalījums no tā novirzās.

5. **Vai mūsu plūsmas sadalījums atbilst neatkarīgiem pierādījumiem, piemēram, izlaisto defektu līmenim vai atklāto ievainojamību skaitam, vai ir neatbilstība, kuru vērts izmeklēt?** Neatbilstība šeit ir skaidrākā pieejamā zīme, ka klasifikācija ir novirzījusies no tā, kas darbs patiesībā ir.

6. **Vai kāds mūsu komandā varētu kluši pārmarķēt parāda vai riska vienību kā funkciju zem piegādes spiediena un vai mēs šobrīd pamanītu, ja viņš to izdarītu?** Tas ir šīs tēmas galvenais manipulācijas risks, teikts tieši. Apspriediet, vai jūsu pašreizējais process to patiešām pieķertu, ne tikai vai kāds to apzināti darītu.

## Nozaru skatījums

**Jaunuzņēmums.** Formāla klasifikācija bieži šķiet slogs, kad visa komanda jau zina, pie kā katrs strādā. Noderīgais minimums šajā mērogā ir vienkārši nosaukt četras kategorijas skaļi plānošanas laikā, lai parāda un riska darbs netiktu kluši deprioritizēts katru reizi, kad funkcijas termiņš rada spiedienu, modelis, kas slikti saasinās, tiklīdz aug gan koda bāze, gan komanda.

**Mazs uzņēmums.** Viena pielāgota lauka vai etiķetes jūsu esošajā izsekošanas rīkā pietiek, lai fiksētu plūsmas elementa veidu bez jebkāda speciāla rīku ieguldījuma. Konsekventas klasificēšanas pieņemšanas brīdī disciplīna ir daudz svarīgāka par jebkādu rīku sarežģītību.

**Liels uzņēmums.** Plūsmas elementu klasifikācija ir vieta, kur šī sistēma mērogā atpelna savu vērtību, jo liela organizācija, kas vada daudzas vienlaicīgas vērtības plūsmas, nav citu uzticamu, apkopotu veidu, kā redzēt, kā kapacitāte patiesībā tiek sadalīta starp funkcijām, defektiem, risku un parādu. Ieguldiet ar rīkiem integrētā klasifikācijā un periodiskās pārbaudēs pret neatkarīgiem pierādījumiem; manuāla, ad hoc klasifikācija neizdzīvo reālu organizācijas mērogu.

**Valsts sektors.** Plūsmas sadalījums dod valsts sektora tehnoloģiju vadītājam aizstāvamu, kvantificētu atbildi, kad jautā, kāpēc netiek piegādātas vairāk jaunu iedzīvotājiem paredzētu funkciju, kad godīga atbilde ir tā, ka mantotās sistēmas riska un parāda slogs patērē patiesu, attaisnojamu kapacitātes daļu. Šī kompromisa padarīšana skaidru un apspriestu, nevis kluši absorbētu, mēdz veidot vairāk uzticības ar uzraudzības iestādēm nekā nekvantificēts aicinājums uz „tehnisko nepieciešamību“.

## Piemēri

**Uzņēmums.** Liela mazumtirdzniecības uzņēmuma e-komercijas platformas komanda, balstoties uz sprinta ātrumu, uzskatīja, ka tā piegādā stabilu funkciju izvadi. Pirmais godīgais plūsmas elementu klasifikācijas vingrinājums atklāja, ka „funkcijas“ patiesībā veidoja tikai 40% no pabeigtā darba, bet parāds, liela daļa no tā saistīta ar novecojušu norēķinu sistēmu, patērēja gandrīz trešdaļu kapacitātes, nekad nebūdams nosaukts kā tāds nevienā iepriekšējā ziņojumā. Šī sadalījuma uzrādīšana produkta vadībai, līdzās pieaugošam izlaisto defektu līmenim, kas apstiprināja parāda slogu, nodrošināja speciālu modernizācijas budžetu, ko komanda bija neveiksmīgi lūgusi divus gadus, izmantojot tikai kvalitatīvus argumentus.

**Valsts sektors.** Valsts transportlīdzekļu aģentūras digitālās licencēšanas komanda pirmo reizi klasificēja savu atlikto darbu pēc tam, kad publisks pārtraukums pievērsa uzmanību pamatā esošās sistēmas stabilitātei. Vingrinājums atklāja, ka „riska“ darbs, galvenokārt drošības ielāpi, kas bija atkārtoti deprioritizēti par labu redzamām iedzīvotājiem paredzētām funkcijām, bija sarucis zem 5% kapacitātes iepriekšējā gada laikā, modelis, kas nekad nebija bijis redzams komandas standarta ziņošanā. Aģentūras vadība izmantoja atklājumu, lai noteiktu minimālu riska darba sadali nākotnē, atbalstītu ar plūsmas sadalījuma datiem, nevis tikai ar vispārēju politikas paziņojumu.

## Biznesa pamatojums: motivācija, ROI un TCO

Plūsmas elementu klasifikācijas atdeve ir aizstāvams, kvantificēts pamats resursu lēmumiem, kas iepriekš tika apspriesti kvalitatīvi un bieži zaudēja jebkuram darbam, kas ieinteresētajām pusēm bija redzamākais. Mazumtirdzniecības piemērs iepriekš, nodrošinot modernizācijas budžetu ar faktiskiem kapacitātes datiem, nevis vispārēju aicinājumu, ir modelis, ko šī disciplīna uzticami rada: konkrētu skaitli ir daudz grūtāk noraidīt nekā vispārēju iespaidu, ka „mums vajag vairāk laika uzturēšanai“.

Kopējās īpašumtiesību izmaksas ir zemas, tiklīdz taksonomija un tās definīcijas ir saskaņotas: klasifikācija pievieno sekundes pieņemšanai, nevis būtisku procesa slogu, un rīku integrācija, kas vajadzīga tās izsekošanai, parasti ir viens pielāgots lauks vai etiķete. Reālās, pastāvīgās izmaksas ir godīgas klasifikācijas uzturēšanas disciplīna zem piegādes spiediena, kāpēc periodiska pārbaude pret neatkarīgiem pierādījumiem ir tikpat svarīga kā sākotnējā pieņemšana.

## Antimodeļi un lamatas

- **Darba klasificēšana atpakaļejoši, pēc rezultāta zināšanas:** manipulācijas vektors šīs tēmas sirdī. Zem piegādes spiediena komanda var kluši atzīmēt parāda vai riska darbu kā funkciju pēc fakta vai noapaļot neskaidru vienību uz to veidu, kas izskatās labāk sadalījuma diagrammā, bez tā, ka kāds atsevišķs lēmums pats par sevi izskatītos negodīgs. Aizsargbarjera ir klasifikācija pieņemšanas brīdī pret rakstisku definīciju, apvienota ar periodiskiem auditiem, salīdzinot plūsmas sadalījumu ar neatkarīgiem pierādījumiem, piemēram, izlaisto defektu līmeni (tēma 5.1) un ievainojamību metrikām (tēma 6.4), tā pati audits pret neatkarīgiem pierādījumiem disciplīna, ko tēma 1.2 prasa katrai šīs grāmatas metrikai.
- **Funkciju konsekventa gandrīz visas kapacitātes absorbēšana (funkciju fabrikas modelis):** kluši badina parāda un riska darbu, līdz tas parādās kā krīze.
- **Viena perioda sadalījuma uztveršana kā visa aina:** palaiž garām lēno, kumulatīvo novirzi, ko tendences skats skaidri atklāj.
- **Mērķa sadalījuma noteikšana bez biznesa ieinteresētajām pusēm:** zaudē sistēmas galveno vērtību, kopīgu, apspriestu izpratni par kompromisu.
- **Nekonsekventas vai nedokumentētas definīcijas katram veidam izmantošana:** rada skaitļus, kas izskatās precīzi, bet patiesībā nav salīdzināmi laika gaitā.
- **Taksonomijas pārlieku sarežģīšana ar daudziem apakšveidiem:** pievieno klasifikācijas slogu, kas erodē disciplīnu, nepievienojot proporcionālu ieskatu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Darbs tiek izsekots vispārīgi, bez plūsmas elementu klasifikācijas; parāda un riska darbs ir neredzams ziņošanā.
- **2. līmenis, Attīstība:** Dažas komandas klasificē plūsmas elementus neformāli, bet definīcijas ir nekonsekventas un klasifikācija bieži notiek atpakaļejoši.
- **3. līmenis, Standartizācija:** Visas komandas klasificē pieņemšanas brīdī pret kopīgu, rakstisku definīciju, un plūsmas sadalījums tiek sekots kā tendence.
- **4. līmenis, Pārvaldība:** Plūsmas sadalījums tiek periodiski pārbaudīts pret neatkarīgiem pierādījumiem, un mērķa sadalījumi tiek noteikti apzināti kopā ar biznesa ieinteresētajām pusēm.
- **5. līmenis, Orķestrēšana:** Plūsmas elementu dati tieši informē resursu un ieguldījumu lēmumus visā organizācijā, un vadība var norādīt uz konkrētiem lēmumiem, kas pieņemti, jo klasifikācija padarīja iepriekš neredzamu kompromisu skaidru.

## Idejas diskusijai

1. Ko parādītu godīgs pagājušā ceturkšņa darba plūsmas elementu sadalījums un vai tas kādu pārsteigtu?
2. Vai mums ir rakstiska definīcija katram no četriem plūsmas elementu veidiem, vai klasifikācija ir atkarīga no tā, kurš marķē darbu?
3. Vai mūsu plūsmas sadalījums jebkad ir novirzījies uz vienu elementa veidu bez apzināta lēmuma aiz tā?
4. Pret kādiem neatkarīgiem pierādījumiem mēs šodien varētu pārbaudīt savu plūsmas sadalījumu?

## Galvenie secinājumi

- **Plūsmas elements** pieder tieši vienam no četriem veidiem, funkcijas, defekti, riski vai parāds, un kapacitātes sadale starp tiem ir **nulles summas**.
- **Nav universāli veselīga sadalījuma**; pareizais sastāvs ir atkarīgs no produkta fāzes, un tam jābūt apzinātam, apspriestam mērķim ar biznesa ieinteresētajām pusēm.
- Tēmas galvenais manipulācijas vektors ir **atpakaļejoša klasifikācija**, kluša parāda vai riska darba pārmarķēšana par funkciju pēc fakta; aizsargbarjera ir pieņemšanas brīža klasifikācija plus periodiski auditi pret neatkarīgiem pierādījumiem.
- Īpaši vērojiet **funkciju fabrikas modeli**, funkcijas konsekventi absorbē gandrīz visu kapacitāti, kas badina parāda un riska darbu, līdz tas parādās kā krīze.
- Plūsmas sadalījums ir vērtīgākais kā **tendence**, un tā lielākā atdeve nāk no dalīšanās ar to tieši ar biznesa ieinteresētajām pusēm.

## Avoti un papildu literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
