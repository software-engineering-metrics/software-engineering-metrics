# 4.0 4. daļas ievads: koda un kvalitātes metrikas

Grāmatas otrā un trešā daļa mērīja, kā darbs virzās un kā klājas cilvēkiem, kas to ražo. Šī daļa pievēršas pašam artefaktam: kodam un tam, ko metrika var un nevar pateikt par tā kvalitāti. Koda kvalitātes metrikām ir visgarākā vēsture no visām šīs grāmatas metriku saimēm, ciklomātiskā sarežģītība datējama ar 1976. gadu, un tām ir atbilstoši garākā ļaunprātīgas izmantošanas vēsture. Šī daļa uztver šo vēsturi nopietni: katra tēma nosauc patiesi noderīgu signālu līdzās konkrētam, labi dokumentētam veidam, kā šis signāls tiek manipulēts, tiklīdz tas kļūst par mērķi.

Šīs sešas tēmas vieno tas, ka neviena atsevišķa koda metrika pati par sevi neiegūst kvalitāti un vairākas no populārākajām aktīvi maldina, ja tās tiek īstenotas izolēti. Augsts testu pārklājuma procents var pastāvēt līdzās testiem, kas neverificē neko jēgpilnu. Zems sarežģītības rādītājs var pastāvēt līdzās kodam, kas ir tehniski vienkāršs, bet konceptuāli nesakarīgs. Katra šīs daļas tēma savieno savu galveno metriku ar papildinošu pārbaudi, kas pieķer tās konkrēto aklo zonu: sarežģītību ar uzturamības kontekstu, pārklājumu ar mutāciju testēšanu, izmaiņu apjomu ar karstpunktu analīzi, statisko analīzi ar cilvēka spriedumu un tehnisko parādu ar prioritizētu novēršanu, nevis nepārtraukti augošu, nemīlētu uzkrājumu.

Lielām komandām koda un kvalitātes metrikas ir tas, kas padara iespējamu koda bāzes pārvaldību, kas ir pārāk liela, lai kāds viens cilvēks to noturētu savā galvā. Piecu cilvēku komanda var paļauties uz kopīgām klusām zināšanām par to, kuras sistēmas daļas ir trauslas; piecsimt inženieru organizācija, kas aptver desmitiem pakalpojumu, vajag instrumentētus signālus, lai sistemātiski atrastu šo trauslumu. Uzņēmumu un valsts organizācijas, kas bieži nes koda bāzes, kuras mēra gadu desmitos, nevis gados, ir atkarīgas no šīs daļas metrikām, lai prioritizētu, kur ierobežots uzturēšanas ieguldījums dos vislielāko labumu.

## Šīs daļas tēmas

- **4.1 Koda sarežģītības metrikas:** Ciklomātiskā sarežģītība un tās radinieki, ko tās patiesībā prognozē un to labi dokumentētais manipulācijas risks.
- **4.2 Testu pārklājums un testu efektivitāte:** Kāpēc pārklājuma procents vien pasaka mazāk, nekā šķiet, un kā mutāciju testēšana aizver plaisu.
- **4.3 Koda izmaiņu apjoms un karstpunktu analīze:** To konkrētās, mazās koda bāzes daļas atrašana, kas ir atbildīga par nesamērīgu defektu un uzturēšanas izmaksu daļu.
- **4.4 Statiskā analīze un koda smaku metrikas:** Automatizēti koda kvalitātes signāli, to patiesā vērtība un to robežas pret cilvēka spriedumu.
- **4.5 Tehniskā parāda mērīšana:** Neredzama, neformāli apspriesta saistība pārvēršana redzamā, prioritizētā, pārvaldāmā portfelī.
- **4.6 Dokumentācijas un zināšanu metrikas:** Mērīšana, vai dokumentācija patiesi palīdz, ne tikai vai tā pastāv.

## Kā šīs tēmas savstarpēji saistītas

Šīs sešas tēmas veidojas no mazākās koda vienības uz āru. Tēma 4.1 sākas atsevišķas funkcijas vai metodes līmenī; tēma 4.2 jautā, vai testi patiesi verificē šīs vienības uzvedību; tēma 4.3 palielina mērogu, lai atrastu, kuri faili un moduļi visā koda bāzē ir pelnījuši uzmanību vispirms; tēma 4.4 pievieno automatizēto rīku slāni, kas nepārtraukti skenē visu to; tēma 4.5 pārvērš uzkrātos atradumus no visām četrām pārvaldītā, prioritizētā uzkrājumā, nevis izkliedētās, neatrisinātās bažās; un tēma 4.6 noslēdz daļu, mērot, vai zināšanas, kas vajadzīgas, lai to visu droši uzturētu, patiesi ir dokumentētas un atrodamas.

Šī daļa tieši savienojas atpakaļ ar 2. daļas stabilitātes metrikām: izmaiņu kļūmju īpatsvars (tēma 2.10) lielā mērā ir kvalitātes, ko šī daļa mēra augšpus, lejupvērsta sekas. Tā savienojas arī uz priekšu ar 5. daļas produktu metrikām, jo izlaistie defekti (tēma 5.1) bieži ir izsekojami tieši līdz sarežģītības karstpunktiem un pārklājuma plaisām, ko šī daļa ir veidota, lai atklātu, pirms tie vispār sasniedz produkciju.
