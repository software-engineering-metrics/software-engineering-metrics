# 1.0 1. daļas ievads: mērīšanas pamati

Pirms šī grāmata nosauc kaut vienu metriku, tai jāatbild uz grūtāku jautājumu: kam mērīšana *kalpo*? Katra komanda, kas jebkad ir izveidojusi informācijas paneli, galu galā ir arī vērojusi, kā skaitlis uzlabojas, kamēr tas, ko tam vajadzēja atspoguļot, kļūst sliktāks. Tā nav rīku kļūme. Tas ir paredzams rezultāts, ja tiek izlaisti pamati, ko aptver šī daļa: kāpēc vispār mērīt, kas notiek ar metriku, kad cilvēki uzzina, ka tai seko, kā svērt rezultātus pār aktivitāti, kam pieder skaitlis un tā definīcija, no kurienes dati patiesībā nāk un kā nolasīt trokšņainu signālu, sevi neapmānot.

Lielām komandām šie pamati kļūst obligāti. Viena komanda var iztikt ar ad hoc skaitli, uz kuru vadītājs reizi nedēļā pametīs skatienu. Organizācija ar simtiem inženieru, desmitiem informācijas paneļu un vadības komandu, kas ziņo augstāk, to nevar. Šādā mērogā metrika bez īpašnieka vai ar sliktu definīciju maldina ne tikai vienu komandu, bet visus tālāk pa straumi, kas skaitlim uzticas, nepārbaudot, kā tas radīts, un to ir dārgi atšķetināt, kad uzvedība jau pielāgojusies tā izmantošanai.

Uzņēmumu un valsts organizācijas to izjūt visasāk, jo to metrikām bieži ir sekas ārpus komandas, kas tās ražo: budžeta lēmumi, publiskie darbības pārskati, audita atzinumi un piegādātāju līgumi. Metrika, kas izskatās pēc iekšēja inženierijas ērtuma, var klusi kļūt par kritisku, nekvestionētu ieguldījumu lēmumos, ko pieņem cilvēki, kuri nekad neredz cauruļvadu, kas to radījis. Pareizi pamati padara šo svaru paceļamu.

## Šīs daļas tēmas

- **1.1 Kāpēc mērīt programmatūras inženieriju:** Arguments par mērīšanu kā tādu, kam tai jākalpo un atšķirība starp mērīšanu, lai mācītos, un mērīšanu, lai tiesātu.
- **1.2 Goodharta likums un metriku psiholoģija:** Vienīgā ideja, kas pārvalda katru citu šīs grāmatas tēmu: mērs, kas kļūst par mērķi, vairs nav labs mērs, un psiholoģiskie mehānismi, kas padara manipulēšanu gandrīz neizbēgamu, tiklīdz cilvēki zina, ka tiek vēroti.
- **1.3 Rezultāti pār izvadi: ko izvēlēties mērīt:** Kā sasvērt metriku kopu uz rezultātu, nevis aktivitātes pusi, izmantojot klasisko ievades/izvades/rezultāta atšķirību un ziemeļzvaigznes modeli.
- **1.4 Metriku pārvaldība un īpašumtiesības:** Kas lemj, ko mērīt, kam pieder definīcija un kā metriku harta neļauj augošam informācijas panelim pārvērsties neatskaitāmā haosā.
- **1.5 Datu avoti un instrumentēšana:** No kurienes inženierijas metrikas patiesībā nāk, instrumentēšana pret pašziņošanu un datu kvalitātes problēmas, kas klusi padara informācijas paneli nederīgu, pirms kāds to pamana.
- **1.6 Statistiskā pratība inženierijas metrikām:** Minimālais statistiskais spriedums, kas komandai vajadzīgs, lai godīgi lasītu metriku: procentiles pret vidējiem, izlases lielums, regresija uz vidējo un traucējošie mainīgie.

## Kā šīs tēmas savstarpēji saistītas

Šīs sešas tēmas veidojas stingrā secībā. Tēma 1.1 jautā, kāpēc vispār mērīt, un tas ir svarīgi, jo komanda, kas uz to nav atbildējusi, vāks skaitļus, uz kuriem neviens nerīkojas. Tēma 1.2 ir pagrieziena punkts, uz kura balstās pārējā grāmata: kad pieņemat, ka jebkuru mēru var pārvērst par mērķi un manipulēt, katras vēlākās tēmas ieteikumi izriet no projektēšanas pret šo risku. Tēma 1.3 pārvērš šo piesardzību pozitīvā noteikumā: svēriet uz rezultātu, jo tā ir kategorija, ar kuru vissmagāk lēti manipulēt. Tēma 1.4 padara pārvaldību konkrētu, tēma 1.5 padara datus konkrētus, un tēma 1.6 dod statistisko spriedumu, lai neļautos trokšņa maldināšanai pat tad, kad pārvaldība un instrumentēšana ir kārtībā.

Viss tālākais ir atkarīgs no šīs daļas. 2. daļas plūsmas metrikas un DORA metrikas, kā arī SPACE sistēma 3. daļā faktiski ir izstrādāti piemēri rezultātu svēršanas un aizsargbarjeru savienošanas principiem, kas izklāstīti tēmās 1.2 un 1.3. Informācijas paneļa projektēšanas norādījumi tēmā 8.1 pieņem pārvaldības modeli no tēmas 1.4. Un brieduma modelis, kas noslēdz katru šīs grāmatas tēmu, zem saviem pieciem līmeņiem ir tieši šajā daļā ieviestās disciplīnas brieduma modelis: mērīt, kā domā nopietni, un pārbaudīt pašam savu darbu.
