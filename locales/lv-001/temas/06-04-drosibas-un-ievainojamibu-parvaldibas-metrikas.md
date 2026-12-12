# 6.4 Drošības un ievainojamību pārvaldības metrikas

## Pārskats un motivācija

Šī tēma noslēdz 6. daļu, paplašinot to pašu uzticamības disciplīnu, ko šī daļa ir veidojusi, mērķu noteikšanu, aizsargbarjeru savienošanu, godīgu incidentu ziņošanu, uz atšķirīgu, bet cieši saistītu risku: nevis vai sistēma izgāžas pati, bet vai kāds to apzināti izgāž vai izmanto. **Ievainojamību pārvaldības** (vulnerability management) metrikas mēra, cik labi organizācija atrod un labo drošības vājības, pirms tās tiek izmantotas: cik daudz ievainojamību pastāv, cik smagas tās ir un, kas ir kritiski, cik ātri tās tiek novērstas pēc atklāšanas, jo zināma, bet nelabota ievainojamība ir pastāvīgs, kvantificējams risks, ko organizācija ir izvēlējusies nest, vai nu apzināti, vai nolaidības dēļ.

Šīs tēmas galvenā problēma tieši atbilst tēmas 4.4 attieksmei pret statiskās analīzes atradumiem: neapstrādāts ievainojamību skaits ir slikta metrika, kas sajauc triviālas un kritiskas problēmas, un tā ir pakļauta tieši tiem pašiem manipulācijas riskiem, definīcijas sašaurināšanai, apspiešanai un sliekšņa manipulācijai, ko tēma 1.2 apraksta vispārīgi. Konkrētais papildinājums, ko drošības metrikām vajag, ir novēršanas laiks, izsekots pret smagumu, jo kritiska ievainojamība, kas mēnešiem stāv nelabota, pārstāv būtiski atšķirīgu risku nekā tā pati ievainojamība, kas pieķerta un salabota dienas laikā, informāciju, ko vienkāršs skaits vien nevar nodot.

Lielām komandām drošības metrikām ir sekas ārpus tiešā tehniskā riska: uzņēmumu organizācijas saskaras ar līgumisku un reputācijas ekspozīciju no pārkāpuma, un valsts organizācijas saskaras ar nacionālās drošības, juridiskām un sabiedrības uzticības sekām, kas padara drošības metrikas par patiesu sabiedrības interešu jautājumu, ne tikai iekšēju inženierijas problēmu. Šī tēma uztver ievainojamību pārvaldību ar tādu pašu stingrību un tādu pašu aizsargbarjeru savienošanas disciplīnu, ko šī grāmata piemēro visā tekstā, jo drošības metrikas ir pakļautas katram manipulācijas riskam, ko šī grāmata apraksta, ar atbilstoši augstākām likmēm, kad šī manipulācija izdodas.

## Galvenie principi

- **Novēršanas laiks pēc smaguma ir svarīgāks par neapstrādātu ievainojamību skaitu.** Kritiska problēma, kas mēnešiem stāv nelabota, ir būtiski atšķirīgs risks nekā tā pati problēma, kas ātri pieķerta un salabota.
- **Drošības metrikas ir pakļautas tiem pašiem manipulācijas riskiem kā statiskās analīzes atradumi** (tēma 4.4), ar augstākām likmēm, kad manipulācija izdodas.
- **Smaguma klasifikācijai vajag ārējus, standartizētus kritērijus**, kur vien iespējams, nevis tikai iekšēju spriedumu, kas var novirzīties uz iecietību.
- **Ievainojamība, kas atklāta un ātri salabota, ir veselīga procesa pazīme, nevis neveiksme, ko slēpt.** Atklāšanas sodīšana atrunā no ziņošanas, no kuras šī visa sistēma ir atkarīga.
- **Drošības parāds ir tehniskā parāda kategorija** (tēma 4.5), un tam vajadzētu konkurēt par prioritizētu novēršanas kapacitāti uz tāda paša skaidra, kvantificēta pamata.

## Ieteikumi

### Izsekojiet novēršanas laiku pēc smaguma kā primāro metriku

Katrai atklātajai ievainojamībai ierakstiet tās smagumu (izmantojot standartizētu skalu, piemēram, [Common Vulnerability Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS, kur piemērojams) un izsekojiet laiku no atklāšanas līdz patiesai novēršanai, nevis līdz brīdim, kad pieteikums ir aizvērts vai labojums ir sapludināts, bet vēl nav izvietots. Nosakiet skaidrus novēršanas laika mērķus pēc smaguma, parasti mērītus dienās kritiskām problēmām un nedēļās zemāka smaguma problēmām, un izsekojiet atbilstību šiem mērķiem kā primāro drošības veselības metriku, nevis neapstrādātu, nesvērtu ievainojamību skaitu.

### Izmantojiet standartizētu smaguma novērtēšanu, nevis tikai iekšēju spriedumu

Kur ir pieejama standartizēta ārēja novērtēšanas sistēma, piemēram, CVSS, izmantojiet to kā primāro pamatu smaguma klasifikācijai, nevis paļaujoties pilnībā uz iekšēju, potenciāli nekonsekventu spriedumu. Tas atspoguļo tēmas 5.1 izlaisto defektu klasifikācijas disciplīnu un tēmas 6.2 incidentu klasifikācijas disciplīnu, šeit piemērotu konkrēti drošībai, un tas pretojas tam pašam iecietīgās novirzes riskam, pret ko šīs tēmas brīdina, jo ar ārēju atskaites punktu piesaistītu vērtējumu ir grūtāk kluši pārdefinēt uz leju nekā tīri iekšēju.

### Izveidojiet patiesi nesodošu ievainojamību atklāšanas un iekšējās ziņošanas kultūru

Piemērojiet tēmas 6.2 nevainojošās pēcanalīzes principu tieši drošībai: inženieris, kas atklāj un ziņo par ievainojamību, ko viņš ieviesa, vai pētnieks, kas atbildīgi atklāj tādu, kas atrasta ārēji, būtu jāuztver kā sniedzot vērtīgu pakalpojumu, nevis atzīstot neveiksmi. Atklāšanas sodīšana, iekšēji vai no ārējiem pētniekiem, uzticami atrunā tieši no tās ziņošanas, no kuras ir atkarīga visa ievainojamību pārvaldības sistēma, dzenot reālu risku pazemē, nevis pārvaldītā novēršanas procesā.

### Uztveriet drošības parādu kā kategoriju savā tehniskā parāda uzkrājumā

Iekļaujiet zināmās, pieņemta riska ievainojamības, tās, kas apzināti vēl nav novērstas konkurējošu prioritāšu dēļ, tajā pašā redzamajā, kvantificētajā tehniskā parāda uzkrājumā, kas aprakstīts tēmā 4.5, ar to pašu labošanas izmaksu pret nēsāšanas izmaksu ietvarojumu. Tas novērš, ka drošības risks vai nu pazūd neredzamā, nedokumentētā statusā „mēs par to zinām“, vai nepelnīti konkurē pret funkciju darbu bez skaidra, kvantificēta pamatojuma savai prioritātei.

### Apvienojiet ievainojamību metrikas ar ekspozīcijas un izmantojamības kontekstu

Ne katra ievainojamība ar to pašu nominālo smaguma vērtējumu nes to pašu faktisko risku: kritiska ievainojamība iekšējā rīkā bez ārējas tīkla ekspozīcijas ir atšķirīgs risks nekā tas pats nominālais smagums internetam pieejamā pakalpojumā, kas apstrādā klientu datus. Kur iespējams, svēriet prioritizēšanu pēc faktiskās ekspozīcijas un izmantojamības konteksta, ne tikai smaguma vērtējuma, lai novēršanas kapacitāte koncentrētos uz patiesi augstākā riska punktiem vispirms.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Neapstrādāts ievainojamību skaits | Vienkārši ziņot | Sajauc triviālas un kritiskas problēmas; viegli manipulēt ar apspiešanu |
| Smagumā svērta, novēršanas laika izsekošana | Atspoguļo faktisko riska ekspozīciju laika gaitā | Prasa disciplinētu, konsekventu klasifikāciju un izsekošanu |
| Tikai iekšējs smaguma spriedums | Elastīgs, pielāgots kontekstam | Pakļauts iecietīgai novirzei un nekonsekvencei pa komandām |
| Standartizēta ārēja novērtēšana (piem., CVSS) plus konteksta svēršana | Konsekventa, ar ārēju atskaites punktu, pretojas manipulācijai | Prasa papildu konteksta analīzi patiesi precīzai prioritizēšanai |

Galvenā spriedze ir **konsekvence pret kontekstu**. Tīri standartizēta novērtēšanas pieeja ir konsekventa un izturīga pret manipulāciju, bet var palaist garām patieso kontekstu, ekspozīciju un izmantojamību, kas nosaka faktisko risku; tīri kontekstuāla, iekšēji spriesta pieeja uztver niansi, bet ir pakļauta tam pašam iecietīgās novirzes riskam, pret ko šī grāmata brīdina katrai citai uz klasifikāciju balstītai metrikai. Atrisiniet spriedzi, noenkurojot standartizētu novērtēšanu kā konsekventu bāzes līniju, pēc tam piemērojot dokumentētu, auditējamu konteksta svēršanu virs tās, nevis vienu no galējībām atsevišķi.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs izsekojam novēršanas laiku pēc smaguma vai tikai neapstrādātu ievainojamību skaitu?** Izvelciet savu faktisko pašreizējo metriku un pārbaudiet, vai tā atšķir kritisku problēmu, kas mēnešiem stāv nelabota, no tādas, kas salabota dienas laikā, jo neapstrādāts skaits uztver šīs ļoti atšķirīgi riskantās situācijas identiski.

2. **Vai mēs izmantojam standartizētu ārēju smaguma novērtēšanas sistēmu vai klasifikācija balstās uz tīri iekšēju, potenciāli nekonsekventu spriedumu?** Ja tīri iekšēju, apspriediet, ko standarta, piemēram, CVSS, pieņemšana mainītu jūsu pašreizējā klasifikācijas praksē.

3. **Vai inženieris, kas ieviesa un pēc tam ziņoja par ievainojamību, justos droši to darot vai baidītos no soda?** Šī ir tiešā drošībai specifiskā tēmas 6.2 nevainojošas kultūras jautājuma versija, un godīga atbilde šeit ir ārkārtīgi svarīga tam, vai jūsu ievainojamību datiem vispār var uzticēties.

4. **Vai mums ir redzams, kvantificēts zināmo, pieņemta riska ievainojamību uzkrājums vai statuss „mēs par to zinām“ kluši kļūst neredzams un neatrisināts laika gaitā?** Pārbaudiet, vai jūsu drošības parāds tiek izsekots ar tādu pašu stingrību kā jūsu vispārējais tehniskā parāda uzkrājums (tēma 4.5).

5. **Vai mūsu novēršanas prioritizēšana ņem vērā faktisko ekspozīciju un izmantojamību vai tā balstās tikai uz nominālu smaguma vērtējumu neatkarīgi no konteksta?** Izvēlieties reālu piemēru, kur divas ievainojamības ar līdzīgu nominālo smagumu nesa ļoti atšķirīgu faktisko risku, un apspriediet, vai jūsu pašreizējais process tās būtu prioritizējis pareizi.

6. **Vai ievainojamības smaguma klasifikācija ir kādreiz laika gaitā novirzījusies uz leju bez skaidra pamatojuma?** Tas atspoguļo definīcijas manipulācijas modeli, pret ko brīdina gan tēma 1.2, gan tēma 6.2; auditējiet savu nesenās klasifikācijas paraugu šim konkrētajam riskam.

## Nozaru skatījums

**Jaunuzņēmums.** Formāli ievainojamību pārvaldības procesi bieži ir nevajadzīgi ļoti agri, bet pamata automatizētas atkarību skenēšanas un vienkāršas, godīgas iekšējās ziņošanas normas pieņemšana jau no sākuma maksā maz un novērš drošības parāda uzkrāšanos neredzami, pirms komandai ir kapacitāte to risināt sistemātiski.

**Mazs uzņēmums.** Lielākā daļa moderno izstrādes platformu ietver bezmaksas vai lētu automatizētu ievainojamību skenēšanu atkarībām; iespējojiet to agri un izsekojiet novēršanas laiku visam, kas atzīmēts kā kritisks, pat bez speciālas drošības funkcijas vai sarežģītiem rīkiem.

**Liels uzņēmums.** Konsekventa, standartizēta smaguma novērtēšana un patiesi nesodoša atklāšanas kultūra ir abas būtiskas un abas grūtāk uzturamas mērogā, kur nekonsekvence pa desmitiem komandu un kultūras novirze uz vainīgā meklēšanu pēc nopietna incidenta ir pastāvīgi riski. Ieguldiet speciālā drošības pārvaldības funkcijā, lai uzturētu klasifikācijas konsekvenci un aktīvi aizsargātu atklāšanas kultūru.

**Valsts sektors.** Drošības metrikas šeit bieži krustojas tieši ar nacionālo drošību, regulatīvo atbilstību un sabiedrības uzticību, un nopietna, nepareizi apstrādāta ievainojamība var radīt sekas, kas ir tālu ārpus tipiska privātā sektora pārkāpuma. Uzturiet stingru, ar ārēju atskaites punktu piesaistītu smaguma klasifikāciju, aktīvi aizsargājiet iekšējo un ārējo atklāšanas kultūru un uztveriet drošības parādu ar caurspīdīgumu un prioritizēšanas stingrību, ko šī tēma iesaka, jo nedokumentēta, kluši pieņemta kritiska ievainojamība publiskajā infrastruktūrā ir patiesi nopietns, auditējams risks.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmuma drošības komanda gadiem bija ziņojusi vadībai tikai neapstrādātu ievainojamību skaitu, skaitli, kas bija tendencē uz plakanu, dodot viltus stabilitātes sajūtu. Pārskatīta smagumā svērta novēršanas laika analīze atklāja, ka, lai gan kopējais skaits bija plakans, kritiskām ievainojamībām vidēji vajadzēja vairāk nekā deviņdesmit dienas, lai tās novērstu, tālu pāri jebkuram saprātīgam mērķim, jo tās katrā plānošanas ciklā neveiksmīgi konkurēja pret funkciju darbu bez speciālas, aizsargātas kapacitātes. Cieta 7 dienu novēršanas mērķa noteikšana kritiskām ievainojamībām, atbalstīta ar aizsargātu drošības parāda novēršanas kapacitāti, atspoguļojot tēmas 4.5 tehniskā parāda piešķiršanas modeli, samazināja vidējo kritisko novēršanas laiku līdz zem piecām dienām divos ceturkšņos.

**Valsts sektors.** Nacionālā infrastruktūras aģentūra atklāja pēc ārēja drošības audita, ka iekšējie inženieri bija neformāli izvairījušies ziņot par ievainojamībām, ko atklāja savā kodā, baidoties, ka tas slikti atspoguļosies viņu snieguma pārskatos, skaidra paralēle tēmas 6.2 ar vainošanu virzītās incidentu nepietiekamas ziņošanas modelim. Aģentūra ieviesa skaidru, publiski paziņotu politiku, kas aizsargā iekšējos ievainojamību ziņotājus no jebkādām snieguma sekām, tieši pēc nevainojošās incidentu reaģēšanas prakses parauga, un iekšējie ievainojamību ziņojumi ievērojami pieauga nākamā gada laikā, rezultāts, ko aģentūras vadība pareizi interpretēja kā pierādījumu uzlabotai atklāšanai un godīgai ziņošanai, nevis pierādījumu krītošai koda kvalitātei, izvairoties no dabiskā, bet kļūdainā secinājuma, ka pieaugošam skaitlim jānozīmē, ka lietas ir kļuvušas sliktākas.

## Biznesa pamatojums: motivācija, ROI un TCO

Stingras, labi klasificētas, godīgi ziņotas ievainojamību pārvaldības atdeve ir izvairītas pārkāpuma izmaksas, kas nopietnam drošības incidentam bieži daudzkārt pārsniedz proaktīvas novēršanas izmaksas, līdzās izvairītam regulatīvam, līgumiskam un reputācijas kaitējumam. Programmatūras uzņēmuma piemērs iepriekš parāda konkrēto mehānismu: drošības parāds gadiem kluši bija zaudējis prioritizācijas konkurenci pret funkciju darbu, tieši tāds modelis, par ko tēma 4.5 brīdina attiecībā uz tehnisko parādu kopumā, līdz aizsargāta novēršanas kapacitāte to labojusi tieši.

Kopējās īpašumtiesību izmaksas ietver automatizētus skenēšanas rīkus, aizsargāto novēršanas kapacitāti, ko šī tēma iesaka piešķirt, un ilgstošu kultūras ieguldījumu nesodošā atklāšanas praksē. Šīs izmaksas ir pieticīgas, salīdzinot ar izmaksām par nopietnu, sekmīgi izmantotu ievainojamību, ko proaktīva, labi prioritizēta novēršana būtu pieķērusi un salabojusi krietni pirms tās varēja tikt izmantota.

## Antimodeļi un lamatas

- **Tikai neapstrādāta ievainojamību skaita izsekošana:** sajauc triviālas un kritiskas problēmas un dod viltus stabilitātes vai krīzes sajūtu neatkarīgi no faktiskā riska.
- **Tīri iekšēja, nestandartizēta smaguma klasifikācija:** pakļauta iecietīgai novirzei un nekonsekvencei pa komandām.
- **Ievainojamību atklāšanas sodīšana, iekšēja vai ārēja:** dzen reālu risku pazemē, nevis pārvaldītā novēršanas procesā.
- **Drošības parāds bez redzama, kvantificēta uzkrājuma:** pēc noklusējuma zaudē prioritizācijas konkurenci pret funkciju darbu.
- **Prioritizēšana tikai pēc nominālā smaguma vērtējuma, ignorējot ekspozīcijas un izmantojamības kontekstu:** novirza ierobežoto novēršanas kapacitāti.
- **Pieaugoša ievainojamību ziņojumu skaita interpretēšana kā pierādījuma krītošai kvalitātei, nepārbaudot, vai uzlabojās pati ziņošana:** konkrēts tēmas 1.6 sajaucošā mainīgā lamatu piemērs.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Ievainojamības tiek izsekotas, ja vispār, kā neapstrādāts skaits bez smaguma svēršanas, bez novēršanas laika izsekošanas un ar sodošu atklāšanas kultūru.
- **2. līmenis, Attīstība:** Pastāv zināma smaguma klasifikācija, bet standarti ir nekonsekventi un novēršanas laiks netiek izsekots pret skaidriem mērķiem.
- **3. līmenis, Standartizācija:** Standartizēta, ar ārēju atskaites punktu piesaistīta smaguma novērtēšana un skaidri novēršanas laika mērķi pēc smaguma tiek piemēroti konsekventi, ar patiesi nesodošu atklāšanas kultūru.
- **4. līmenis, Pārvaldība:** Drošības parāds tiek izsekots redzamā, kvantificētā uzkrājumā ar aizsargātu novēršanas kapacitāti; prioritizēšana ņem vērā ekspozīcijas un izmantojamības kontekstu, ne tikai smagumu.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem, izmērāmiem kritiskā novēršanas laika samazinājumiem un var parādīt ilgstošu, uzticamu atklāšanas kultūru, kas rada godīgus, visaptverošus ievainojamību datus.

## Idejas diskusijai

1. Kāds ir mūsu pašreizējais vidējais novēršanas laiks kritiskām ievainojamībām un vai tas atbilst skaidram mērķim?
2. Vai inženieris, kas ieviesa ievainojamību, justos droši pats par to ziņot?
3. Vai mums ir redzams, kvantificēts zināmā, pieņemta riska drošības parāda uzkrājums?
4. Vai mūsu novēršanas prioritizēšana ņem vērā faktisko ekspozīciju vai tikai nominālo smagumu?
5. Vai smaguma klasifikācija ir kādreiz laika gaitā novirzījusies uz leju bez skaidra pamatojuma?

## Galvenie secinājumi

- Izsekojiet **novēršanas laiku pēc smaguma**, nevis neapstrādātu ievainojamību skaitu, kā primāro drošības veselības metriku.
- Izmantojiet **standartizētu ārēju smaguma novērtēšanu** (piemēram, CVSS) kā konsekventu bāzes līniju, izturīgu pret iecietīgās novirzes risku, ko aicina tīri iekšējs spriedums.
- Izveidojiet patiesi **nesodošu atklāšanas kultūru**; ziņošanas sodīšana dzen reālu risku pazemē.
- Uztveriet **drošības parādu kā tehniskā parāda kategoriju** (tēma 4.5), kas godīgi konkurē par aizsargātu novēršanas kapacitāti.
- Svēriet prioritizēšanu pēc **faktiskās ekspozīcijas un izmantojamības**, ne tikai smaguma vērtējuma.

## Avoti un papildu literatūra

- FIRST.org Common Vulnerability Scoring System (CVSS) specifikācija: standartizētais smaguma novērtēšanas ietvars, uz ko atsaucas visā šajā tēmā.
- OWASP Foundation resursi par ievainojamību pārvaldību un drošas programmatūras dzīves cikla praksi.
- *Site Reliability Engineering: How Google Runs Production Systems*, Betsy Beyer, Chris Jones, Jennifer Petoff un Niall Richard Murphy (red.) (nevainojošās kultūras principi, ko šī tēma piemēro drošības atklāšanai).
- NIST īpašā publikācija 800-40, *Guide to Enterprise Patch Management Planning*: autoritatīvi norādījumi par ievainojamību novēršanas praksi.
