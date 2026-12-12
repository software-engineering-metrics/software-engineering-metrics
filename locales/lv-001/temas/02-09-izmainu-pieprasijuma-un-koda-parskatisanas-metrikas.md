# 2.9 Izmaiņu pieprasījuma un koda pārskatīšanas metrikas

## Pārskats un motivācija

[Koda pārskatīšana](https://en.wikipedia.org/wiki/Code_review) parasti ir lielākais gaidīšanas laika devējs cikla laika sadalījumā no tēmas 2.6, un tas ir arī posms, ko komanda visvairāk tieši pati var uzlabot, atšķirībā no kopīga platformas vājā posma vai ārējas atkarības. Šī tēma aptver konkrētās metrikas, kas dzīvo pārskatīšanas posma iekšienē: laiku līdz pirmajai pārskatīšanai, izmaiņu pieprasījuma izmēru, pārskatīšanas iterāciju skaitu un pārskatītāju slodzes sadalījumu, un kā tās izmantot, lai uzlabotu pārskatīšanas ātrumu, neupurējot faktisko kvalitātes ieguvumu, ko pārskatīšanai ir paredzēts dot.

Risks, pret ko šī tēma ir visjūtīgākā, ir tāds, ko šī grāmata vēl nav aptvērusi tieši: pārskatīšanas ātruma optimizēšana var kluši izjaukt pārskatīšanas kvalitāti, ja tiek īstenota nevērīgi. Komanda, kas uz pusi samazina laiku līdz pirmajai pārskatīšanai, apstiprinot visu ar gumijas zīmogu, ir uzlabojusi metriku, iznīcinot prakses faktisko vērtību. Katrs ieteikums šajā tēmā ir uzrakstīts, paturot prātā šo kompromisu, jo izmaiņu pieprasījumu metrikas ir vienas no vieglāk manipulējamām šajā grāmatā tādā veidā, kas izskatās labi informācijas panelī, kamēr koda bāze izmērāmi kļūst sliktāka.

Lielām komandām pārskatīšanas metrikas atklāj slodzes līdzsvarošanas problēmas, kas citādi ir neredzamas: neliels skaits vecāko inženieru uzņemas nesamērīgu pārskatīšanas slodzes daļu, konkrēta komanda vai koda bāzes zona, kur pārskatīšanas konsekventi iestrēgst, vai pārmērīgi lielu izmaiņu pieprasījumu modelis, kas padara rūpīgu pārskatīšanu praktiski neiespējamu neatkarīgi no pārskatītāja rūpības. Šie modeļi saasinās mērogā daudz vairāk nekā mazā komandā, kur ikviens var tieši redzēt nelīdzsvarotību, nevajadzot metriku, lai to atklātu.

## Galvenie principi

- **Laiks līdz pirmajai pārskatīšanai parasti ir lielākā svira, nevis pati pārskatīšanas rūpība.** Lielākā daļa kavējuma nāk no izmaiņu pieprasījuma, kas gaida, kad uz to paskatīsies, nevis no tā, ka pārskatīšanas saruna prasa ilgu laiku, kad tā sākas.
- **Mazāki izmaiņu pieprasījumi tiek pārskatīti ātrāk un rūpīgāk, ne tikai ātrāk.** Izmērs ir sviras punkts gan ātrumam, gan kvalitātei vienlaikus.
- **Pārskatīšanas ātrums un kvalitāte automātiski nav pretrunā, bet tās var nevērīgi apmainīt.** Skaidri sargājieties no šīs apmaiņas.
- **Pārskatītāju slodzes nelīdzsvarotība ir izplatīta un bez metrikas parasti neredzama.** Neliels skaits cilvēku bieži uzņemas nesamērīgu daļu.
- **Šīs metrikas ir pakļautas gumijas zīmoga manipulācijas riskam.** Ātrs apstiprinājums bez reālas pārbaudes sakauj visu pārskatīšanas mērķi.

## Ieteikumi

### Izsekojiet laiku līdz pirmajai pārskatīšanai kā primāro ātruma metriku

Mēriet intervālu no izmaiņu pieprasījuma atvēršanas līdz pārskatītāja pirmajam būtiskajam komentāram vai apstiprinājumam, instrumentētu automātiski no jūsu versiju kontroles platformas. Tas parasti ir dominējošais gaidīšanas laika devējs pārskatīšanas posmā (tēma 2.5, tēma 2.6), un tā uzlabošana, izmantojot skaidrākas pārskatīšanas piešķiršanas normas, paziņojumu praksi vai speciālus pārskatīšanas laika blokus, parasti rada lielāko vienīgo uzlabojumu kopējam cikla laikam, kas komandai pieejams.

### Izsekojiet izmaiņu pieprasījuma izmēru un aktīvi mudiniet uz mazākām izmaiņām

Mēriet mainīto rindu vai skarto failu skaitu uz izmaiņu pieprasījumu un uztveriet pastāvīgi lielu mediānas izmēru kā signālu, ko vērts risināt tieši. Mazāki izmaiņu pieprasījumi tiek pārskatīti ātrāk, pārskatīti rūpīgāk (pārskatītājs patiesi var noturēt visu izmaiņu savā galvā) un ir vieglāk atgriežami, ja kaut kas noiet greizi, tieši savienojoties ar partijas lieluma principu aiz izvietošanas biežuma tēmā 2.10. Mudiniet sadalīt lielas izmaiņas secībā no mazākiem, neatkarīgi pārskatāmiem izmaiņu pieprasījumiem, kur vien darbs to atļauj.

### Skaidri uzraugiet pārskatītāju slodzes sadalījumu

Izsekojiet katra cilvēka paveikto pārskatīšanu skaitu kustīgā logā un vērojiet konkrēti, vai neliels skaits cilvēku neuzņemas nesamērīgu daļu. Šis modelis ir izplatīts, bieži krīt uz vecākajiem vai visvairāk uzticamajiem inženieriem un rada gan vājo posmu (viņu pieejamība ierobežo visas komandas pārskatīšanas caurlaidību), gan izdegšanas risku (tēma 3.2 aptver labsajūtas metrikas dziļāk). Rotējiet pārskatīšanas atbildību apzināti, nevis ļaujiet tai pēc noklusējuma koncentrēties ap to, kurš atbild ātrāk.

### Skaidri sargājieties no gumijas zīmoga manipulācijas riska

Savienojiet laiku līdz pirmajai pārskatīšanai ar kvalitātes signālu: defektu vai incidentu īpatsvaru, kas izsekojami līdz izmaiņām, kuras apstiprinātas ar nulle pārskatīšanas komentāriem, vai pēc sapludināšanas nepieciešamo labojumu īpatsvaru nesen pārskatītam kodam. Komandai, kas uzlabo pārskatīšanas ātrumu, apstiprinot bez reālas pārbaudes, šai aizsargbarjerai vajadzētu pasliktināties, kas ir tieši tas pāru veidošanas princips no tēmas 1.2, piemērots šai konkrētajai metriku saimei. Nekad dzenieties pēc pārskatīšanas ātruma bez šīs pretmetrikas redzeslokā.

### Izmantojiet pārskatīšanas iterāciju skaitu, lai pamanītu berzi, nevis lai vērtētu indivīdus

Pārskatīšanas kārtu skaits, ko izmaiņu pieprasījums iziet pirms sapludināšanas, var signalizēt par patiesu berzi, neskaidrām prasībām, nesaskaņām par pieeju, nekonsekventām stila gaidām, ko vērts izmeklēt procesa līmenī. Izvairieties izmantot šo skaitli, lai tieši vērtētu atsevišķus autorus vai pārskatītājus; augsts iterāciju skaits biežāk ir sistēmas vai komunikācijas signāls nekā personisks, un tā uztveršana kā individuālu rezultātu kartes riskē ar tieši tādu vērtēšanas novirzi, par ko brīdina tēma 1.1.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Optimizēšana tikai pēc laika līdz pirmajai pārskatīšanai | Ātrs, skaidrs signāls, viegli instrumentēt | Var veicināt virspusēju, gumijas zīmoga pārskatīšanu, ja nav aizsargāts |
| Optimizēšana tikai pēc izmaiņu pieprasījuma izmēra samazināšanas | Uzlabo gan ātrumu, gan rūpību vienlaikus | Ne viss darbs tīri sadalās mazos pieaugumos |
| Pārskatīšanas slodzes vienmērīga rotēšana | Samazina vājā posma un izdegšanas risku | Var palēnināt specializēta, grūti pārskatāma koda pārskatīšanu, kam vajag konkrētu pieredzi |
| Pārskatīšanas koncentrēšana vecāko inženieru vidū | Dziļa jomas pieredze, piemērota konsekventi | Rada vājo posmu un izdegšanas risku laika gaitā |

Galvenā spriedze ir **ātrums pret pārbaudes dziļumu**. Katra šīs tēmas tehnika pārskatīšanas paātrināšanai, ātrāka pirmā atbilde, mazāki izmaiņu pieprasījumi, vienmērīgāk sadalīta pārskatītāju slodze, nes zināmu risku apmainīt reālu pārbaudi, ja tiek īstenota bez kvalitātes aizsargbarjeras, ko šī tēma iesaka. Atrisiniet spriedzi, savienojot katru ātruma metriku ar kvalitātes signālu, izsekotu tajā pašā periodā, lai komanda varētu atšķirt patiesu procesa uzlabojumu no kluši erodējoša pārskatīšanas standarta.

## Jautājumi apspriešanai ar komandu

1. **Kāds ir mūsu faktiskais laiks līdz pirmajai pārskatīšanai un cik daudz no mūsu kopējā cikla laika patērē pārskatīšanas posms?** Izvelciet reālo skaitli, nevis paļaujieties uz iespaidu; pārskatīšanas gaidīšanas laiks bieži ir lielāks, nekā komandas pieņem, tieši tāpēc, ka ir viegli nenovērtēt gaidīšanā pavadīto laiku, nevis aktīvu darbu.

2. **Kāds ir mūsu mediānais izmaiņu pieprasījuma izmērs un cik daudz no mūsu pārskatīšanas kavējuma samazinātos, ja šis izmērs nokristos?** Lielie izmaiņu pieprasījumi gan tiek pārskatīti lēnāk, gan biežāk saņem virspusēju pārskatīšanu vienkārši tāpēc, ka pārskatītājs nevar noturēt visu savā galvā vienlaikus. Skatieties uz savu faktisko izmēru sadalījumu, ne tikai mediānu.

3. **Vai pārskatīšanas slodze ir koncentrēta nelielam skaitam cilvēku un kas notiktu ar mūsu pārskatīšanas caurlaidību, ja kāds no viņiem būtu nepieejams divas nedēļas?** Šis jautājums vienlaikus atklāj gan vājā posma risku, gan izdegšanas risku. Izvelciet faktiskos pārskatītāju slodzes datus, nevis paļaujieties uz iespaidu.

4. **Vai esam kādreiz uzlabojuši pārskatīšanas ātruma metriku tādā veidā, kas, pārdomājot, samazināja faktisko pārbaudi?** Esiet godīgi; tas ir tieši šīs tēmas nosauktais gumijas zīmoga risks, un tajā ir viegli ieslīdēt bez jebkāda apzināta lēmuma.

5. **Ko augsts pārskatīšanas iterāciju skaits parasti signalizē mūsu komandā: patiesas nesaskaņas, neskaidras prasības vai nekonsekventas stila gaidas?** Apskatiet izmaiņu pieprasījumu paraugu ar neparasti augstu iterāciju skaitu un diagnosticējiet faktisko modeli, nevis pieņemiet, ka tas slikti atspoguļo autoru vai pārskatītāju.

6. **Vai mums ir kvalitātes aizsargbarjera, kas savienota ar mūsu pārskatīšanas ātruma metrikām, vai mēs izsekojam ātrumu izolēti?** Ja godīga atbilde ir tāda, ka šādas aizsargbarjeras nav, šo plaisu ir vērts aizvērt, pirms pārskatīšanas ātrums tiek virzīts tālāk, saskaņā ar tēmas 1.2 pāru veidošanas principu.

## Nozaru skatījums

**Jaunuzņēmums.** Pārskatīšana ar nelielu komandu bieži ir ātra pēc noklusējuma, dažkārt gandrīz pārāk ātra, viena apstiprinātāja pārskatīšana ar minimālu pārbaudi, jo ikviens uzticas ikvienam. Risks, ko vērot, komandai augot, ir pārskatīšanas kvalitāte, kas neaug līdzi komandas izmēram, jo neformāla uzticēšanās, kas darbojās pieciem inženieriem, automātiski nedarbojas piecdesmit.

**Mazs uzņēmums.** Lielākā daļa versiju kontroles platformu ziņo laika līdz sapludināšanai un pārskatīšanas skaita statistiku tūlīt pēc uzstādīšanas; izmantojiet tās, nevis būvējiet pielāgotu instrumentēšanu. Galvenā disciplīna, ko vērts pieņemt, ir vienkārši pamanīt, vai pārskatīšanas slodze nav kluši koncentrējusies uz vienu vai diviem cilvēkiem, komandai augot.

**Liels uzņēmums.** Pārskatītāju slodzes nelīdzsvarotība un specializētu zināšanu vājie posmi šeit ir īpaši izplatīti, kur dziļa jomas pieredze kritiskā sistēmā var koncentrēt pārskatīšanas atbildību nelielā grupā neatkarīgi no komandas izmēra. Ieguldiet apzinātā zināšanu apmaiņā un pārskatīšanas rotācijā, lai izplatītu pieredzi, samazinot gan vājo posmu, gan autobusa faktora risku, ka šī pieredze dzīvo pārāk maz cilvēkos.

**Valsts sektors.** Pārskatīšanas procesiem šeit bieži ir atbilstības svars līdzās kvalitātes mērķiem, kas var padarīt izmaiņu pieprasījumus lielākus un pārskatīšanu lēnāku pēc dizaina. Kur patiesas atbilstības prasības pieprasa rūpīgu pārskatīšanu, koncentrējiet uzlabojumu piepūli uz gaidīšanas laika samazināšanu (ātrāka pārskatīšanas piešķiršana, skaidrāka šķirošana), nevis pārskatīšanas faktiskā dziļuma kompromisu, un dokumentējiet kompromisu skaidri, ja pārbaudei jāpaliek smagai regulatīvu iemeslu dēļ.

## Piemēri

**Uzņēmums.** Kiberdrošības uzņēmuma inženierijas organizācija atklāja, ka saujiņa galveno inženieru veica vairāk nekā 40% no visām koda pārskatīšanām divsimt cilvēku organizācijā, nelīdzsvarotība, ko neviens nebija tieši izmērījis, līdz tika izvilkti pārskatītāju slodzes dati. Šī koncentrācija bija gan vājais posms, jo šo inženieru pieejamība ierobežoja pārskatīšanas caurlaidību visai organizācijai, gan izdegšanas risks, ko atsevišķi atzīmēja iesaistes aptauja (tēma 3.2). Organizācija ieviesa strukturētu pārskatīšanas rotācijas programmu, savienotu ar mērķtiecīgām zināšanu apmaiņas sesijām, un divu ceturkšņu laikā pārskatīšanas slodze bija izplatījusies pa daudz plašāku grupu, ar laiku līdz pirmajai pārskatīšanai uzlabojoties kā tiešu blakusefektu samazinātajam vājajam posmam.

**Valsts sektors.** Nodokļu iestādes inženierijas komanda, atrodoties spiedienā uzlabot piegādes ātrumu, noteica mērķi uz pusi samazināt laiku līdz pirmajai pārskatīšanai. Viena ceturkšņa laikā mērķis tika sasniegts, bet nākamais kvalitātes audits atklāja strauju pēc sapludināšanas defektu labošanas izmaiņu pieprasījumu pieaugumu, koncentrētu izmaiņās, kas bija apstiprinātas ar vienu, īsu komentāru. Komandas risinājums savienoja ātruma mērķi ar skaidru kvalitātes aizsargbarjeru, pēc sapludināšanas nepieciešamo labojumu īpatsvaru divu nedēļu laikā pēc pārskatīšanas, un pārmācīja komandu par to, ko būtiska pārskatīšana patiesībā prasa, atjaunojot patiesu pārbaudi, vienlaikus saglabājot lielāko daļu ātruma uzlabojuma, kas nāca no labākas pārskatīšanas piešķiršanas un mazākiem izmaiņu pieprasījumu izmēriem.

## Biznesa pamatojums: motivācija, ROI un TCO

Labi pārvaldītu pārskatīšanas metriku atdeve ir ātrāka piegāde, neupurējot kvalitāti, kas ir reta kombinācija: lielākā daļa piegādes uzlabojumu kaut kur apmaina ātrumu pret risku, bet pārskatīšanas posma uzlabojumi, mazāki izmaiņu pieprasījumi, labāks slodzes sadalījums, ātrāka pirmā atbilde, patiesi uzlabo abus vienlaikus, kad tie tiek īstenoti ar kvalitātes aizsargbarjeru, ko šī tēma iesaka. Kiberdrošības piemērs iepriekš ir tipisks: vājā posma labošana uzlaboja ātrumu, kamēr pamatā esošā pārskatīšanas kvalitāte, ja kas, uzlabojās, pieredzei izplatoties plašāk.

Kopējās īpašumtiesību izmaksas ir zemas: lielākā daļa šo metriku nāk tieši no esošajiem versiju kontroles platformas datiem ar minimālu papildu instrumentēšanu, un procesa izmaiņas, uz ko tās norāda, pārskatīšanas rotācija, mudināšana uz mazākiem izmaiņu pieprasījumiem, maksā galvenokārt disciplīnu, nevis rīku ieguldījumu.

## Antimodeļi un lamatas

- **Laika līdz pirmajai pārskatīšanai optimizēšana bez savienotas kvalitātes aizsargbarjeras:** aicina gumijas zīmoga apstiprinājumu, kas sakauj pārskatīšanas mērķi.
- **Pārskatītāju slodzes koncentrācijas ignorēšana:** rada gan vājo posmu, gan izdegšanas risku, kas paliek neredzams, līdz tiek izmērīts.
- **Pārskatīšanas iterāciju skaita uztveršana kā individuālas rezultātu kartes:** biežāk sistēmas vai komunikācijas signāls nekā personisks.
- **Pastāvīgi lielu izmaiņu pieprasījumu pieņemšana kā neizbēgamu:** lielāko daļu lielo izmaiņu var sadalīt tālāk, nekā komandas sākotnēji pieņem.
- **Vienotas pārskatīšanas dziļuma piemērošana neatkarīgi no izmaiņu riska:** izšķērdē pārbaudi zema riska izmaiņām, vienlaikus potenciāli nepietiekami pārbaudot augsta riska izmaiņas.
- **Pārskatīšanas ātruma mērīšana, nekad nepārbaudot, vai reālā pārbaude līdzās nav samazinājusies:** visbiežākais veids, kā šī metriku saime tiek netīši manipulēta.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Pārskatīšanas metrikas netiek izsekotas; pārskatīšanas slodzes sadalījums un izmaiņu pieprasījuma izmērs ir neredzami.
- **2. līmenis, Attīstība:** Daži pārskatīšanas ātruma dati pastāv no platformas noklusējumiem, bet nav kvalitātes aizsargbarjeras un nav aktīvas pārskatītāju slodzes pārvaldības.
- **3. līmenis, Standartizācija:** Laiks līdz pirmajai pārskatīšanai, izmaiņu pieprasījuma izmērs un pārskatītāju slodze tiek izsekoti konsekventi, ar skaidru kvalitātes aizsargbarjeru, kas savienota ar ātruma uzlabojumiem.
- **4. līmenis, Pārvaldība:** Pārskatītāju slodze tiek aktīvi pārlīdzsvarota ar rotāciju un zināšanu apmaiņu; iterāciju skaita modeļi tiek izmeklēti procesa līmenī, nevis individuālā līmenī.
- **5. līmenis, Orķestrēšana:** Pārskatīšanas posma metrikas tieši informē procesa ieguldījumus, un organizācija var parādīt vienlaicīgu uzlabojumu gan pārskatīšanas ātrumā, gan ar pārskatīšanu saistītajos kvalitātes rezultātos ilgstošā periodā.

## Idejas diskusijai

1. Kāds ir mūsu pašreizējais mediānais laiks līdz pirmajai pārskatīšanai un kurp šis laiks patiesībā iet?
2. Vai mūsu pārskatīšanas slodze ir koncentrēta nelielam skaitam cilvēku un kāds ir risks, ja viens ir nepieejams?
3. Vai esam kādreiz uzlabojuši pārskatīšanas ātrumu uz reālas pārbaudes rēķina, pat netīši?
4. Kāds ir mūsu mediānais izmaiņu pieprasījuma izmērs un cik daudz mazākas lielāko daļu izmaiņu reāli varētu būt?
5. Vai mēs uztveram augstu pārskatīšanas iterāciju skaitu kā sistēmas signālu vai individuālu spriedumu?

## Galvenie secinājumi

- **Laiks līdz pirmajai pārskatīšanai** parasti ir lielākā vienīgā svira pārskatīšanas posmā, vairāk nekā pašas pārskatīšanas sarunas garums.
- **Mazāki izmaiņu pieprasījumi** uzlabo gan pārskatīšanas ātrumu, gan pārskatīšanas rūpību vienlaikus.
- **Pārskatītāju slodzes nelīdzsvarotība** ir izplatīta un bez tiešas mērīšanas parasti neredzama; tā rada gan vājo posmu, gan izdegšanas risku.
- Savienojiet katru pārskatīšanas ātruma metriku ar skaidru **kvalitātes aizsargbarjeru**, lai pieķertu gumijas zīmoga manipulācijas risku, kuram šī metriku saime ir īpaši pakļauta.
- Izmantojiet **pārskatīšanas iterāciju skaitu**, lai diagnosticētu sistēmas līmeņa berzi, nevis lai vērtētu atsevišķus autorus vai pārskatītājus.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (koda pārskatīšanas prakses un to saistība ar piegādes sniegumu).
- *Modern Code Review* pētījumi, Alberto Bacchelli un Christian Bird (empīrisks koda pārskatīšanas prakšu pētījums mērogā).
- *Peer Reviews in Software: A Practical Guide*, Karl E. Wiegers (pārskatīšanas procesa dizains un tā kompromisi).
- *The Principles of Product Development Flow*, Donald G. Reinertsen (partijas lieluma argumentācija, piemērota izmaiņu pieprasījumu izmēra noteikšanai).
