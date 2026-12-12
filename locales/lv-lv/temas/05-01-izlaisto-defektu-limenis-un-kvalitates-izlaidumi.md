# 5.1 Izlaisto defektu līmenis un kvalitātes izlaidumi

## Pārskats un motivācija

**Izlaisto defektu līmenis** (escaped defect rate) mēra defektus, kas sasniedz produkciju un ietekmē reālus lietotājus, atšķirībā no defektiem, kas pieķerti agrāk ar testēšanu, koda pārskatīšanu vai statisko analīzi, kas visi aptverti šīs grāmatas 4. daļā. Šī atšķirība ir ārkārtīgi svarīga: defekts, kas pieķerts koda pārskatīšanā, maksā minūtes, lai to labotu, un neviens lietotājs to nekad neredz; tas pats defekts, ja tas izlaižas uz produkciju, var maksāt stundas incidenta reaģēšanas, reālu klientu kaitējumu un izmērāmu uzticības iespiedumu. Šī metrika ir, reālā nozīmē, galīgā rezultātu karte visam, ko aptver 4. daļa, jo pieaugošs izlaisto defektu līmenis, neraugoties uz spēcīgām iekšējām kvalitātes metrikām (sarežģītība, pārklājums, statiskā analīze), parasti nozīmē, ka šie iekšējie signāli patiesībā nepieķer kļūmju režīmus, kas ir svarīgi reāliem lietotājiem.

Šī tēma izturas pret izlaistajiem defektiem ar nopietnību, ko pelna to izmaksas, vienlaikus pretojoties kārdinājumam uztvert neapstrādāto skaitu kā vienkāršu rezultātu tabulu. Ne visi defekti ir vienādi: drukas kļūda reti skatītā palīdzības tekstā un datu bojāšanas kļūda finanšu darījumu sistēmā ir abi, tehniski, izlaisti defekti, un to uztveršana identiski rada metriku, kas ir vai nu pārāk trokšņaina, lai uz to rīkotos, vai, vēl ļaunāk, aktīvi maldinoša par to, kur dzīvo reālais risks. Šīs tēmas galvenais ieteikums, smagumā svērta izsekošana ar rūpīgu uzmanību tam, kā defekti tiek klasificēti, ir vērsts tieši uz šo problēmu.

Lielām komandām izlaisto defektu līmenis ir viens no skaidrākajiem tiltiem starp šīs grāmatas iekšējām inženierijas metrikām un klientiem vērsto pasauli, ar ko nodarbojas 5. daļa kopumā. Uzņēmumu organizācijas to izmanto, lai pamatotu ieguldījumu testēšanas un pārskatīšanas praksēs no 4. daļas; valsts organizācijas, kur izlaists defekts var nozīmēt nepareizu pabalsta aprēķinu vai neizdevušos publiska pakalpojuma mijiedarbību, uztver to kā tiešu sabiedrības uzticības un juridiskās ekspozīcijas mēru, nevis tikai iekšēju inženierijas statistiku.

## Galvenie principi

- **Izlaisto defektu līmenis ir galīgā rezultātu karte iekšējai kvalitātes praksei.** Pieaugošs līmenis, neraugoties uz spēcīgām 4. daļas metrikām, nozīmē, ka šīs metrikas nepieķer to, kas ir svarīgs.
- **Smagums ir svarīgāks par neapstrādātu skaitu.** Svēriet defektus pēc faktiskās klientu vai biznesa ietekmes, nevis uztverot katru izlaidumu identiski.
- **Klasifikācijas konsekvence ir būtiska.** Divas komandas, kas klasificē smagumu atšķirīgi, rada skaitļus, ko nevar taisnīgi salīdzināt.
- **Šī metrika ir pakļauta definīcijas manipulācijai**, tieši kā izmaiņu kļūmju īpatsvars (tēma 2.10): tā sašaurināšana, kas skaitās „defekts“, glaimo skaitlim, nesamazinot reālu klientu kaitējumu.
- **Pirmcēloņa kategorizācija pārvērš skaitu diagnostikas rīkā.** Zināt, *kāpēc* defekti izlaižas, ir rīcībspējīgāk nekā zināt tikai to, cik daudz izlaidās.

## Ieteikumi

### Svēriet izlaistos defektus pēc smaguma, izmantojot konsekventu, dokumentētu skalu

Klasificējiet katru izlaisto defektu, izmantojot fiksētu smaguma skalu (parasti kritisks, nozīmīgs, neliels vai numurēts ekvivalents), pamatojoties uz faktisko klientu vai biznesa ietekmi: datu zudums vai bojāšana, drošības ekspozīcija un pilnīga funkcijas nepieejamība atrodas augšgalā; kosmētiska problēma bez funkcionālas ietekmes atrodas apakšā. Izsekojiet smagumā svērtu tendenci, ne tikai neapstrādātu skaitu, lai nelielu problēmu pieaugums vizuāli neapslāpētu mazāku, bet daudz nozīmīgāku kritisko pieaugumu.

### Standartizējiet klasifikācijas kritērijus pa komandām

Dažādas komandas, kam ļauts klasificēt smagumu neatkarīgi, novirzīsies uz dažādiem standartiem, dažas konservatīvas, dažas iecietīgas, padarot starpkomandu salīdzinājumu bezjēdzīgu un, vēl ļaunāk, radot stimulu klasificēt dāsni uz leju, lai komandas pašas skaitļi izskatītos labāk (tēmas 1.2 definīcijas manipulācijas variants). Publicējiet skaidrus, uz piemēriem balstītus klasifikācijas kritērijus un periodiski auditējiet klasifikāciju paraugu pa komandām, lai pārbaudītu konsekvenci.

### Izsekojiet [pirmcēloni](https://en.wikipedia.org/wiki/Root_cause_analysis), ne tikai skaitu un smagumu

Katram izlaistajam defektam ierakstiet, kāpēc tas izlaidās: testēšanas plaisa, nepamanīts robežgadījums prasībās, vides atšķirība starp starpposma un produkcijas vidi, pārskatīšana, kas palaida garām problēmu. Apkopojiet šos pirmcēloņa datus laika gaitā, lai atrastu sistēmiskus modeļus; ja konkrēta kategorija (piemēram, vides atšķirību defekti) dominē jūsu izlaidumos, tas norāda tieši uz konkrētu, labojamu procesa plaisu, nevis neskaidru vispārīgu aicinājumu „testēt vairāk“.

### Savienojiet izlaistos defektus ar to izcelsmes iekšējiem kvalitātes signāliem

Kur iespējams, izsekojiet izlaisto defektu atpakaļ uz koda zonu, no kuras tas nāca, un pārbaudiet, vai šī zona uzrādīja brīdinājuma pazīmes 4. daļas metrikās: vai tas bija sarežģītības karstpunkts (tēma 4.1, tēma 4.3), vai tam bija zems mutantu nogalināšanas līmenis (tēma 4.2), vai statiskā analīze kaut ko atzīmēja tuvumā (tēma 4.4). Šis savienojums ir tas, kas apstiprina, vai jūsu iekšējās kvalitātes metrikas patiesi ir paredzošas attiecībā uz reāliem klientiem redzamiem defektiem vai tās mēra kaut ko, kas jūsu konkrētajā kontekstā nekorelē ar to, ko klienti faktiski piedzīvo.

### Sargājieties, lai defektu klasifikācija nekļūtu par vainošanas vingrinājumu

Ietveriet defektu pirmcēloņa analīzi skaidri kā sistēmu jautājumu, pēc tēmas 1.1 diagnostikas ietvarojuma, nevis individuālas vainošanas vingrinājumu. Komandai, kas baidās no vainas par izlaistu defektu, ir spēcīgs stimuls nepietiekami ziņot, klasificēt uz leju vai pretoties rūpīgai pirmcēloņa analīzei, kas visi bojā tieši tos datus, no kuriem šī tēma ir atkarīga. Nevainojošā pēcanalīzes prakse, kas dziļāk aptverta tēmā 6.2, šeit attiecas tieši.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Neapstrādāts izlaisto defektu skaits | Vienkārši ziņot | Uztver drukas kļūdu un datu bojāšanas kļūdu identiski; trokšņains un maldinošs |
| Smagumā svērta izsekošana | Precīzāk atspoguļo faktisko klientu ietekmi | Prasa konsekventu, disciplinētu klasifikāciju |
| No komandām neatkarīgi klasifikācijas standarti | Elastīgi, zemas koordinācijas pieskaitāmās izmaksas | Rada nesalīdzināmus skaitļus pa komandām; aicina iecietīgu novirzi |
| Standartizēta, auditēta klasifikācija | Taisnīga, salīdzināma, pretojas manipulācijai | Prasa pastāvīgu pārvaldību un periodisku auditēšanas piepūli |

Galvenā spriedze ir **lokāla elastība pret starpkomandu salīdzināmību**. Ļaut katrai komandai klasificēt defektu smagumu jebkurā tai atbilstošā veidā ir vienkāršāk ieviest, bet rada skaitļus, ko nevar taisnīgi salīdzināt vai apkopot organizācijas līmenī, un rada klusu stimulu komandai klasificēt dāsni, lai aizsargātu savas metrikas. Atrisiniet spriedzi, ieguldot standartizētos, dokumentētos klasifikācijas kritērijos un periodiskos starpkomandu auditos, uztverot to kā pārvaldības darbu (tēma 1.4), ko ir vērts ieguldīt, ņemot vērā, cik tieši šī metrika savienojas ar reālo klientu ietekmi.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs izsekojam izlaistos defektus pēc smaguma vai neapstrādāts skaits uztver nelielu kosmētisku problēmu tāpat kā kritisku datu problēmu?** Izvelciet savu faktisko informācijas paneli un pārbaudiet; ja smaguma svēršana vēl nav ieviesta, tā ir vienīgā augstākās vērtības izmaiņa, ko šī tēma iesaka.

2. **Vai divas dažādas komandas klasificētu viena un tā paša defekta smagumu vienādi vai klasifikācija ir izkliedējusies pa organizāciju?** Izvēlieties reālu, neskaidru pagātnes defektu un lūdziet pārstāvjiem no divām dažādām komandām to klasificēt neatkarīgi; salīdziniet rezultātus godīgi.

3. **Kāds ir mūsu visbiežākais izlaisto defektu pirmcēlonis un vai mūsu pašreizējais process to patiesi risina vai mēs vienkārši turpinām reaģēt uz atsevišķiem incidentiem, kad tie notiek?** Apkopojiet savus pirmcēloņa datus pa pēdējiem vairākiem mēnešiem un meklējiet dominējošo modeli.

4. **Vai mūsu izlaistie defekti ir izsekojami līdz zonām, ko mūsu iekšējās kvalitātes metrikas (sarežģītība, pārklājums, statiskā analīze) jau bija atzīmējušas kā riskantas?** Šis savienojums apstiprina, vai jūsu 4. daļas metrikas ir patiesi paredzošas jūsu konkrētajā kontekstā vai tās palaiž garām kļūmju režīmus, kas patiesi ir svarīgi.

5. **Vai mūsu defektu klasifikācijas process šķiet drošs vai inženieri baidās no vainas, ziņojot vai klasificējot defektu, ar ko viņi ir saistīti?** Vainošanai pakļauta kultūra sistemātiski bojā šos datus ar nepietiekamu ziņošanu un iecietīgu klasifikāciju; esiet godīgi par savu pašreizējo kultūru šeit.

6. **Vai mūsu izlaisto defektu līmenis ir kādreiz uzlabojies aizdomīgi ātri bez atbilstošas izmaiņas testēšanas vai pārskatīšanas praksē?** Tāpat kā ar izmaiņu kļūmju īpatsvaru (tēma 2.10), tā ir skaidrākā pazīme, ka mainījās klasifikācijas kritēriji, nevis reālais risks.

## Nozaru skatījums

**Jaunuzņēmums.** Formāla smaguma klasifikācija bieži ir nevajadzīga ar nelielu defektu apjomu un nelielu komandu, kas var apspriest katru tieši. Ieradums, ko vērts agri pieņemt, ir vienkārši izsekot defektus konsekventi jau no sākuma, pat neformāli, lai vēsturiskie dati pastāvētu, kad komanda izaugs pietiekami liela, lai vajadzētu formālāku analīzi.

**Mazs uzņēmums.** Vienkārša, koplietota smaguma skala, pat trīs līmeņi (kritisks, nozīmīgs, neliels), ko konsekventi piemēro tas, kurš apstrādā atbalstu un kļūdu šķirošanu, aptver lielāko daļu šīs tēmas vērtības bez sarežģītu rīku vai speciālas kvalitātes funkcijas nepieciešamības.

**Liels uzņēmums.** Starpkomandu klasifikācijas konsekvence ir augstākās sviras ieguldījums šeit, jo nekonsekventi standarti pa desmitiem komandu padara organizācijas mēroga kvalitātes salīdzinājumu bezjēdzīgu. Ieguldiet dokumentētos, uz piemēriem balstītos klasifikācijas kritērijos un periodiskā auditēšanā un sistemātiski savienojiet izlaistos defektus ar 4. daļas iekšējiem kvalitātes signāliem, lai apstiprinātu, kuri no šiem signāliem patiesi ir paredzoši jūsu organizācijai.

**Valsts sektors.** Izlaists defekts publiski pieejamā vai pabalstu aprēķina sistēmā nes juridisku un sabiedrības uzticības svaru papildus tā inženierijas izmaksām. Uztveriet smaguma klasifikāciju ar īpašu stingrību defektiem, kas ietekmē pilsoņiem vērstus pakalpojumus, un esiet gatavi, ka klasifikācijas lēmumi saskarsies ar ārēju pārbaudi, kas ir spēcīgs arguments par labu dokumentētiem, auditētiem, konsekventiem kritērijiem, nevis ad hoc sprieduma lēmumiem.

## Piemēri

**Uzņēmums.** Abonēšanas programmatūras uzņēmuma izlaisto defektu skaits bija pieaudzis divus ceturkšņus, un sākotnējās bažas koncentrējās uz neapstrādāto skaitli. Smagumā svērta analīze atklāja, ka pieaugums bija gandrīz pilnībā nelielās, kosmētiskās problēmās, sakrītot ar nesenu lietotāja saskarnes pārveidi, kamēr kritiskie un nozīmīgie defekti faktiski bija nedaudz samazinājušies tajā pašā periodā. Nelielo problēmu pieauguma pirmcēloņa analīze norādīja uz plaisu vizuālās regresijas testēšanā konkrēti jaunajām saskarnes sastāvdaļām, mērķtiecīgs, lēts labojums, kas būtu pilnībā palaists garām, ja komanda būtu reaģējusi uz neapstrādāto, nesvērto skaitu kā nediferencētu kvalitātes krīzi.

**Valsts sektors.** Štata bezdarbnieku pabalstu aģentūras pabalstu aprēķina sistēmai bija izlaists defekts, kas vairākus mēnešus pirms atklāšanas nepareizi noraidīja nelielu procentu citādi tiesīgu pieprasījumu. Pirmcēloņa izmeklēšana atklāja, ka defekts bija radies koda zonā, kas iepriekš bija atzīmēta kā sarežģītības karstpunkts (tēma 4.1, tēma 4.3) iekšējā kvalitātes pārskatā astoņpadsmit mēnešus agrāk, bet karstpunkts nekad nebija prioritizēts novēršanai, jo vēl nebija noticis nekāds defekts, lai padarītu risku konkrētu. Aģentūras pārskatītais process tagad skaidri svērs ar karstpunktiem atzīmētās zonas augstāk testēšanas un pārskatīšanas prioritātē konkrēti šīs pierādītās, apstiprinātās saistības dēļ starp iekšējiem sarežģītības signāliem un reālu izlaisto defektu risku.

## Biznesa pamatojums: motivācija, ROI un TCO

Izlaisto defektu līmeņa rūpīgas izsekošanas, ar smaguma svēršanu un pirmcēloņa analīzi, atdeve ir spēja virzīt kvalitātes ieguldījumu tur, kur tas patiesi samazinās klientiem redzamu kaitējumu, nevis reaģēt uz nediferencētu skaitu, kas bez izšķirības sajauc triviālas un smagas problēmas. Abonēšanas programmatūras piemērs iepriekš to parāda skaidri: reakcija uz neapstrādāto skaitu būtu izraisījusi plašu, nefokusētu kvalitātes iniciatīvu, kamēr smagumā svērtā, ar pirmcēloni informētā atbilde identificēja konkrētu, lētu, mērķtiecīgu labojumu.

Kopējās īpašumtiesību izmaksas ietver klasifikācijas disciplīnu (konsekventi kritēriji, periodiski auditi) un pirmcēloņa izsekošanas piepūli, abi galvenokārt ir procesa ieguldījumi, nevis rīku izmaksas. Šis ieguldījums atmaksājas tieši klientu kaitējuma un incidentu reaģēšanas izmaksās, kas izvairītas, virzot kvalitātes piepūli uz faktiskajiem, apstiprinātajiem izlaisto defektu riska avotiem.

## Antimodeļi un lamatas

- **Neapstrādāta defektu skaita uztveršana kā metrikas:** sajauc triviālas un smagas problēmas un aizsedz reālo signālu.
- **Nekonsekventa smaguma klasifikācija pa komandām:** padara starpkomandu salīdzinājumu bezjēdzīgu un aicina iecietīgu klasifikācijas novirzi.
- **Nav pirmcēloņa izsekošanas:** pārvērš skaitu par skaitli bez diagnostikas vērtības, atstājot sistēmiskus modeļus neredzamus.
- **Vainošanai pakļauta ziņošanas kultūra:** bojā datus ar nepietiekamu ziņošanu un iecietīgu klasifikāciju, tieši tāds stimulu pakļaušanas risks, pret ko brīdina tēma 1.2.
- **Izlaisto defektu nekad nesavienošana ar iekšējiem kvalitātes signāliem:** palaiž garām iespēju apstiprināt vai atspēkot 4. daļas paredzošās metrikas pret reāliem rezultātiem.
- **Aizdomīgi ātrs uzlabojums bez procesa izmaiņas aiz tā:** skaidrākā pazīme, ka mainījās klasifikācijas kritēriji, nevis reālais risks.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Izlaistie defekti tiek izsekoti, ja vispār, kā neapstrādāts skaits bez smaguma svēršanas vai pirmcēloņa analīzes.
- **2. līmenis, Attīstība:** Pastāv zināma smaguma klasifikācija, bet standarti atšķiras pa komandām un pirmcēloņa izsekošana ir nekonsekventa.
- **3. līmenis, Standartizācija:** Smaguma klasifikācija ir standartizēta un dokumentēta visā organizācijā, ar konsekventi piemērotu pirmcēloņa kategorizāciju.
- **4. līmenis, Pārvaldība:** Izlaistie defekti tiek sistemātiski izsekoti līdz iekšējiem kvalitātes signāliem, lai apstiprinātu to paredzošo vērtību, un klasifikācija tiek periodiski auditēta konsekvencei.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem, izmērāmiem izlaisto defektu līmeņa samazinājumiem, kas izsekojami mērķtiecīgam, ar pirmcēloni informētam kvalitātes ieguldījumam, apstiprinātam pret iekšējiem kvalitātes signāliem.

## Idejas diskusijai

1. Vai mūsu augstākais izlaistais defekts no pagājušā ceturkšņa būtu klasificēts tāpat citā komandā?
2. Kāds ir mūsu visbiežākais izlaisto defektu pirmcēlonis un vai mēs to patiesi risinām?
3. Vai izlaists defekts ir kādreiz izsekots līdz zonai, ko mūsu iekšējās metrikas jau bija atzīmējušas?
4. Vai mūsu komanda jūtas droši, ziņojot un godīgi klasificējot defektu, ko tā izraisīja?
5. Ko smagumā svērts skats uz mūsu pašreizējo defektu skaitu atklātu, ko neapstrādāts skaits slēpj?

## Galvenie secinājumi

- Izlaisto defektu līmenis ir iekšējās kvalitātes prakses **galīgā rezultātu karte**; pieaugošs līmenis, neraugoties uz spēcīgām 4. daļas metrikām, nozīmē, ka šīs metrikas nepieķer to, kas ir svarīgs.
- **Svēriet pēc smaguma**, izmantojot konsekventu, dokumentētu, auditētu klasifikācijas skalu, nekad tikai neapstrādātu skaitu.
- Izsekojiet **pirmcēloni**, ne tikai skaitu un smagumu, lai pārvērstu metriku par patiesu diagnostikas rīku.
- **Savienojiet izlaistos defektus ar iekšējiem kvalitātes signāliem** (sarežģītība, pārklājums, statiskā analīze), lai apstiprinātu, vai šie signāli patiesi ir paredzoši.
- Sargājieties no **vainošanai pakļautas kultūras**, kas bojā ziņošanu un klasifikāciju ar nepietiekamu ziņošanu un iecietīgu novirzi.

## Avoti un papildu literatūra

- *Site Reliability Engineering*, Betsy Beyer, Chris Jones, Jennifer Petoff un Niall Richard Murphy (red.) (nevainojošā pēcanalīzes prakse, piemērojama defektu pirmcēloņa analīzei).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (saistība starp piegādes praksēm un kvalitātes rezultātiem).
- *Code Complete*, Steve McConnell (defektu klasifikācijas un pirmcēloņa analīzes prakses).
- *The Field Guide to Understanding Human Error*, Sidney Dekker (sistēmiskais, nevainojošais kļūmju izmeklēšanas ietvarojums).
