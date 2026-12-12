# Ievads

Šī grāmata ir darba rokasgrāmata par to, kā labi mērīt [programmatūras inženieriju](https://en.wikipedia.org/wiki/Software_engineering) komandām no piecu cilvēku jaunuzņēmuma līdz vairāku tūkstošu inženieru uzņēmumam vai valsts aģentūrai, kas ziņo pret likumā noteiktu snieguma ietvaru. Tā pastāv tāpēc, ka lielākā daļa metriku padomu ir vai nu ietvara kopsavilkums bez darbības detaļām, vai rīku pārdevēja funkciju saraksts. Šī grāmata cenšas nebūt ne viens, ne otrs: tai ir viedoklis par to, ko mērīt, tā ir skaidra par to, kā katra metrika tiek manipulēta, un praktiska par to, kā vadīt metriku programmu, kam komanda uzticas, nevis no kuras baidās.

## Kam tā paredzēta

Primārā auditorija ir cilvēki, kas izvēlas, ko organizācija mēra: inženierijas vadītāji, vecākie un galvenie inženieri, platformas un DevOps komandas, kā arī programmu un produktu vadītāji. Sekundārā auditorija ir jebkurš inženieris, kas vēlas saprast loģiku aiz informācijas paneļa, kuru viņam lūdz “pakustināt”, un kā apstrīdēt metriku, kas ir pārstājusi kalpot savam mērķim. Jums nav jāizlasa tā no vāka līdz vākam. Katra tēma stāv pati par sevi, vispirms izklāsta savus principus un beidzas ar praktiskiem secinājumiem, brieduma modeli un avotiem.

## Kā grāmata ir organizēta

Grāmata ir sadalīta **daļās** (veseli skaitļi) un **tēmās** (decimāldaļas). Tēma **N.0** ievada katru daļu un izskaidro, kā tās tēmas ir savstarpēji saistītas; tēmas **N.1, N.2, …** aplūko tēmas dziļumā.

- **1. daļa, Mērīšanas pamati:** kāpēc vispār mērīt, Goodharta likums un manipulācijas psiholoģija, rezultātu izvēle pār izvadi, pārvaldība un īpašumtiesības, datu avoti un statistiskā pratība, kas vajadzīga katrai metriku programmai.
- **2. daļa, Plūsmas metrikas:** plūsmas sistēma Flow Framework, tās plūsmas elementi un piecas plūsmas metrikas, cikla laiks, rindu teorija, klasiskās Lean vērtības plūsmas metrikas, izmaiņu pieprasījumu un koda pārskatīšanas metrikas un DORA ietvars kā atsauces tēma.
- **3. daļa, Izstrādātāju pieredze un SPACE ietvars:** SPACE ietvars un tā piecas dimensijas, un kā vadīt izstrādātāju pieredzes aptauju, lai tā nekļūtu par popularitātes konkursu.
- **4. daļa, Koda un kvalitātes metrikas:** sarežģītība, testu pārklājums un efektivitāte, izmaiņu apjoms un karstpunkti, statiskā analīze, tehniskais parāds un dokumentācija.
- **5. daļa, Produkta un biznesa metrikas:** izlaistie defekti, funkciju pieņemšana, klientu un biznesa rezultāti, vienības ekonomika un ieguldījumu atdeve.
- **6. daļa, Uzticamības, operāciju un drošības metrikas:** SLI, SLO un kļūdu budžeti, incidentu metrikas, dežūras un kapacitāte, kā arī drošības un ievainojamību metrikas.
- **7. daļa, Metrikas MI laikmetā:** ģeneratīvā MI paradigmas maiņa, kā mērīt ar MI atbalstītu izstrādi, metriku uzpūšanās risks un kāpēc rezultātu telemetrija kļūst par ziemeļzvaigzni, kad izvade kļūst lēta.
- **8. daļa, Metriku programmas veidošana:** informācijas paneļa dizains, būvēt pret pirkt, metriku ieviešana, neradot bailes, brieduma modelis un pakāpeniska ieviešanas ceļa karte.
- **9. daļa, Pielikumi:** glosārijs, metriku definīciju un formulu atsauce, kontrolsaraksti, veidnes, brieduma pašnovērtējums, avoti un rādītājs.

## Vadošie principi

Grāmatas mugurkaulu veido astoņi principi:

1. **Mērs, kas kļūst par mērķi, pārstāj būt labs mērs.** Veidojiet pret Goodharta likumu no paša sākuma, nevis pēc tam, kad parādās kropļojums.
2. **Rezultāti pār izvadi pār aktivitāti.** Sasveriet katru metriku kopu uz to, kas mainījās klientam vai biznesam, nevis uz to, ko komanda saražoja vai cik aizņemta tā bija.
3. **Katrai stimulētai metrikai vajag aizsargbarjeru.** Savienojiet ātrumu ar kvalitāti, caurlaidību ar stabilitāti un nekad nedzenieties pēc viena skaitļa izolēti.
4. **Mēriet sistēmas, nevis cilvēkus.** Metrika, kas individualizē vainu, grauj uzticību un aicina uz manipulāciju; metrika, kas atklāj sistēmas ierobežojumu, aicina uz uzlabošanu.
5. **Dodiet priekšroku instrumentēšanai pār paša ziņojumu, kur to var iegūt, un paša ziņojumam, kur nevar.** Izvietošanu skaiti nāk no cauruļvada; apmierinātība nāk no jautāšanas.
6. **Metrikai jānopelna sava vieta, citādi tā tiek atcelta.** Katra flīze informācijas panelī maksā uzmanību. Atzariet apzināti.
7. **Definīcijas ir svarīgākas par informācijas paneļiem.** Divas komandas, kas “izpildes laiku” aprēķina atšķirīgi, vairāk laika pavadīs strīdoties par skaitli, nekā rīkojoties uz tā pamata.
8. **Ģeneratīvais MI ir iemesls pārskatīt, ne tikai pārbāzēt.** Kad izvade kļūst lēta, uz izvades apjomu balstītām metrikām vajag jaunas aizsargbarjeras, ne tikai jaunus mērķus.

## Caurviju tēmas

[Goodharta likums](https://en.wikipedia.org/wiki/Goodhart%27s_law) ir tēma, kas caurvij katru šīs grāmatas daļu, ne tikai tēmu 1.2. Katra metriku saimes tēma norāda, kā tās aptvertā metrika tiek manipulēta un kāda aizsargbarjera to pieķer. Valsts un uzņēmumu ziņošanas pienākumi, kur metrika var nest likumisku vai līgumisku svaru, tiek uztverti kā dizaina ievaddati visā tekstā, nevis pēcdomas, kas aprobežotas ar vienu tēmu.

## Kā to izmantot

Ieviesiet pakāpeniski; neuzspiediet informācijas paneli komandai, kurai tāda nekad nav bijis, lielā sprādziena veidā. Sāciet tur, kur sāpes ir lielākās, izmantojiet katras tēmas brieduma modeli, lai godīgi noteiktu savu vietu, un ļaujiet ieviešanas ceļa kartei (tēma 8.5) sakārtot darbu secībā. Mērķis nav diagrammu siena. Tā ir organizācija, kas var ar pierādījumiem pateikt, vai tas, ko tā dara, darbojas, un kas pietiekami uzticas saviem skaitļiem, lai uz tiem balstītos.
