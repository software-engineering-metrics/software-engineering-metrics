# 4.4 Statiskā analīze un koda smaku metrikas

## Pārskats un motivācija

**[Statiskās analīzes](https://en.wikipedia.org/wiki/Static_program_analysis)** rīki skenē pirmkodu, to neizpildot, atzīmējot modeļus, par kuriem zināms, ka tie korelē ar defektiem, drošības ievainojamībām vai uzturamības problēmām: nesasniedzamu kodu, nenoslēgtus resursus, aizdomīgas tipu pārveidošanas, dublētu loģiku un plašāko **koda smaku** (code smells) kategoriju, strukturālus modeļus, kas ne vienmēr ir kļūdas, bet mēdz padarīt kodu grūtāk saprotamu, testējamu vai droši maināmu. Statiskā analīze ir automatizētais, nepārtrauktais slānis zem mērķtiecīgākajām metrikām citās šīs daļas tēmās, kas darbojas katrā apņemšanā un atklāj problēmas to ieviešanas brīdī, nevis gaida periodisku auditu.

Šīs tēmas galvenā problēma ir plaisa starp to, ko statiskās analīzes rīki ziņo, un to, kas patiesi ir svarīgs. Rīks var atzīmēt tūkstošiem atradumu lielā koda bāzē, un atradumu skaits vien ir slikta metrika, jo tā sajauc triviālas stila preferences ar patiesu, smagu risku, un to var samazināt ar apspiešanu tikpat viegli kā ar reāliem labojumiem. Statiskās analīzes vērtība nenāk no neapstrādātā atradumu skaita, bet no tā, cik labi organizācija šķiro smagumu, novērš regresiju un pretojas kārdinājumam uztvert rīka spriedumu kā cilvēka pārskatīšanas aizstājēju, nevis papildinājumu.

Lielām komandām statiskā analīze ir vienīgais praktiskais veids, kā ieviest koda kvalitātes un drošības higiēnas bāzes līmeni pa koda bāzi, kas ir lielāka, nekā jebkura komanda var manuāli pārskatīt pilnībā. Uzņēmumu un valsts organizācijas, kas bieži saskaras ar atbilstības prasībām par drošu kodēšanas praksi, ir atkarīgas no statiskās analīzes kā dokumentēta, auditējama pierādījuma, ka bāzes pārbaudes līmenis tika piemērots konsekventi, ne tikai tad, kad cilvēka pārskatītājs nejauši pamanīja problēmu.

## Galvenie principi

- **Neapstrādātais atradumu skaits ir slikta metrika pats par sevi.** Tas sajauc triviālas un smagas problēmas, un to var manipulēt ar apspiešanu, nevis patiesiem labojumiem.
- **Smaguma šķirošana ir svarīgāka par apjomu.** Neliels skaits kritisku atradumu ir pelnījis vairāk uzmanības nekā liels skaits triviālu.
- **Statiskā analīze papildina cilvēka pārskatīšanu; tā to neaizstāj.** Rīki pieķer modeļus; tie nesaprot nodomu vai biznesa kontekstu.
- **„Jaunu ieviesto problēmu“ tendence ir rīcībspējīgāka par kopējo uzkrājuma skaitu.** Tā pasaka, vai pašreizējā prakse uzlabojas vai pasliktinās.
- **Viltus pozitīvi erodē uzticību rīkam.** Nepārvaldīts viltus pozitīvu līmenis noved pie tā, ka komandas ignorē atradumus pilnībā, ieskaitot reālos.

## Ieteikumi

### Izsekojiet smagumā svērtus atradumus, nevis neapstrādātu skaitu

Konfigurējiet savus statiskās analīzes rīkus, lai tie klasificētu atradumus pēc smaguma (kritisks, augsts, vidējs, zems vai līdzvērtīga skala), un izsekojiet smagumā svērtu tendenci, nevis plakanu kopējo skaitu. Koda bāze ar nulle kritisku atradumu un pieciem simtiem zemas smaguma stila ieteikumu ir ļoti atšķirīgā stāvoklī nekā tāda ar piecdesmit kritiskiem atradumiem un nekādām stila problēmām vispār, un neapstrādāts skaits uzskata tās par aptuveni līdzvērtīgām, kad tās nav.

### Vārtojiet pēc jaunu ieviesto atradumu, nevis kopējā vēsturiskā uzkrājuma

Lielākā daļa izveidoto koda bāzu nes mantoto atradumu uzkrājumu, kas pastāvēja pirms pašreizējās prakses un kuru visu labot vienā reizē būtu pārmērīgi dārgi. Nevis bloķējot visu darbu, līdz viss uzkrājums ir iztīrīts, vārtojiet CI pēc tā, vai konkrēta izmaiņa ievieš jaunus atradumus virs saskaņota smaguma sliekšņa, ļaujot uzkrājumam pakāpeniski sarukt ar parasto uzturēšanu, vienlaikus novēršot turpmāku uzkrāšanos. Šī atšķirība atspoguļo tēmas 4.2 pārklājuma grīdas ieteikumu: aizsargājiet pret regresiju, nevis pieprasiet nereālu, visu uzreiz labojumu.

### Aktīvi pārvaldiet viltus pozitīvu līmeni

Periodiski pārskatiet atradumu paraugu, īpaši jebkuru kategoriju ar lielu apjomu, un pārbaudiet, cik daudz ir patiesi viltus pozitīvi, gadījumi, kad rīks atzīmēja modeli, kas kontekstā patiesībā nav problemātisks. Pielāgojiet noteikumu konfigurāciju, lai apspiestu konkrēti patiesi trokšņainas, zemas vērtības noteikumu kategorijas, nevis ļaujiet komandām izveidot ieradumu ignorēt rīka izvadi pilnībā, jo pārāk daudz no tās ir troksnis. Augsts, nepārvaldīts viltus pozitīvu līmenis ir vienīgais ātrākais veids, kā iznīcināt statiskās analīzes programmas ticamību.

### Izmantojiet statiskās analīzes atradumus kā aicinājumu pārskatīšanai, nevis automātisku spriedumu

Pat likumīgs, ne-viltus pozitīvs atradums ne vienmēr prasa automātisku, obligātu labojumu; daži atzīmētie modeļi ir pieņemami, ņemot vērā konkrētu kontekstu, ko rīks nevar redzēt. Izveidojiet vieglu procesu, lai cilvēks pārskatītu un vai nu labotu, vai skaidri, redzami atteiktos no atradumu ar dokumentētu iemeslu, nevis akli ieviestu katru atradumu kā obligātu vai ļautu klusu, nedokumentētu apspiešanu, kas laika gaitā erodē rīka vērtību.

### Apvienojiet statiskās analīzes atradumus ar citām šīs daļas koda kvalitātes metrikām

Statiskās analīzes atradumi, sarežģītības rādītāji (tēma 4.1) un karstpunktu dati (tēma 4.3) ir papildinoši pierādījumi, nevis konkurējošas metrikas. Fails ar augstu neatrisinātu statiskās analīzes atradumu koncentrāciju, kas ir arī izmaiņu apjoma un sarežģītības karstpunkts, ir īpaši spēcīgs kandidāts prioritizētai uzmanībai, jo vairāki neatkarīgi signāli saplūst uz to pašu secinājumu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Neapstrādāts atradumu skaits kā metrika | Vienkārši ziņot | Sajauc triviālas un smagas problēmas; viegli manipulējams ar apspiešanu |
| Smagumā svērta tendence | Precīzāk atspoguļo faktisko risku | Prasa pastāvīgu smaguma klasifikācijas uzturēšanu |
| Vārtošana pēc visa vēsturiskā uzkrājuma | Maksimizē galīgo koda tīrību | Bieži nepraktiska izveidotām koda bāzēm; var apturēt visu darbu |
| Vārtošana tikai pēc jauniem atradumiem | Praktiska, novērš regresiju, ļauj uzkrājumam pakāpeniski sarukt | Mantotās problēmas saglabājas ilgāk bez apzināta novēršanas plāna |

Galvenā spriedze ir **pamatīgums pret praktiskumu**. Statiskās analīzes politika, kas pieprasa, lai viss vēsturiskais uzkrājums tiktu atrisināts, pirms jebkāds jauns darbs turpinās, ir pamatīga, bet parasti nepraktiska jebkurai koda bāzei ar reālu vēsturi, un komandas zem šī spiediena mēdz apspiest atradumus pilnībā, nevis patiesi tos labot. Atrisiniet spriedzi, stingri vārtojot tikai pēc jauniem atradumiem, vienlaikus veicot atsevišķu, apzināti pakāpenisku novēršanas piepūli pret mantoto uzkrājumu, prioritizētu, izmantojot smaguma un salīdzināšanas paņēmienus, ko šī tēma un tēma 4.3 iesaka.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs izsekojam smagumā svērtu tendenci vai tikai neapstrādātu kopējo atradumu skaitu?** Izvelciet savu faktisko informācijas paneli un pārbaudiet; neapstrādāts skaits ir izplatīts pēc noklusējuma daudzos rīkos un bieži prasa apzinātu konfigurāciju, lai tā vietā pareizi parādītu smagumu.

2. **Kāds ir mūsu pašreizējais neatrisināto atradumu mantotais uzkrājums un vai mums ir apzināts, pakāpenisks plāns tā samazināšanai vai tas vienkārši uzkrājas bezgalīgi?** Neatrisināts, kluši augošs uzkrājums ir izplatīts un to ir vērts nosaukt godīgi, nevis atstāt nepārbaudītu.

3. **Kāds ir mūsu aplēstais viltus pozitīvu līmenis mūsu lielākā apjoma atradumu kategorijām un vai esam pielāgojuši noteikumu konfigurāciju atbildē?** Ja jūs nekad to neesat pārbaudījuši, paņemiet atradumu partiju no savas trokšņainākās kategorijas un godīgi novērtējiet, cik daudz ir patiesi rīcībspējīgi.

4. **Vai inženieri mūsu komandā uzticas statiskās analīzes atradumiem vai ir iemācījušies tos ignorēt, jo pārāk daudz izvades ir troksnis?** Tas ir tiešs, godīgs intuīcijas pārbaudes jautājums, ko vērts uzdot komandai, jo rīks, kas tiek ignorēts, nesniedz reālu vērtību neatkarīgi no tā teorētiskajām spējām.

5. **Kā mēs pašlaik apstrādājam likumīgu atradumu, ko komanda uzskata, ka vajadzētu atteikt, ņemot vērā konkrētu kontekstu?** Pārbaudiet, vai jūsu process padara to par redzamu, dokumentētu lēmumu vai tas notiek ar klusu, nedokumentētu apspiešanu, kas laika gaitā erodē rīka signālu.

6. **Kur statiskās analīzes atradumi, sarežģītības rādītāji un karstpunktu dati saplūst uz tā paša faila vai moduļa?** Salīdziniet šos trīs signālus skaidri; saplūšana pa vairākām neatkarīgām metrikām ir spēcīgāks prioritizācijas signāls nekā jebkurš atsevišķs.

## Nozaru skatījums

**Jaunuzņēmums.** Viegls, bezmaksas statiskās analīzes rīks, kas integrēts CI no paša sākuma, ir lēta apdrošināšana un agri pieķer patiesas problēmas, pirms mantotajam uzkrājumam ir jebkāda iespēja uzkrāties. Turiet noteikumu kopu fokusētu uz patiesi augstas vērtības, zema trokšņa kategorijām, nevis nekavējoties iespējojiet katru pieejamo noteikumu.

**Mazs uzņēmums.** Lielākā daļa moderno valodu ekosistēmu iekļauj spējīgus bezmaksas statiskās analīzes rīkus; to iespējošana CI ar saprātīgu noklusējuma noteikumu kopu prasa nelielu ieguldījumu. Koncentrējieties uz jaunu atradumu vārtošanu, nevis mēģiniet atrisināt jebkuru jau esošu uzkrājumu vienā reizē.

**Liels uzņēmums.** Viltus pozitīvu līmeņa un smaguma šķirošanas apzināta pārvaldība šajā mērogā kļūst būtiska, jo slikti pielāgots rīks, kas ģenerē pārmērīgu troksni pa desmitiem komandu, tiks ignorēts organizācijas mērogā. Ieguldiet speciālā īpašniekā pašai statiskās analīzes rīku konfigurācijai, uztverot noteikumu pielāgošanu kā pastāvīgu disciplīnu, nevis vienreizēju iestatīšanas uzdevumu.

**Valsts sektors.** Statiskās analīzes atradumi, īpaši drošības atradumi, bieži ir tieši būtiski atbilstības un audita prasībām. Uzturiet dokumentētu, auditējamu procesu tam, kā atradumi tiek šķiroti, labti vai formāli atteikti ar ierakstītu pamatojumu, jo šī dokumentācija pati bieži ir tas, ko ārējais auditors vēlēsies redzēt.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmuma statiskās analīzes informācijas panelī pēc vairākiem gadiem bez smagumā svērtas šķirošanas bija uzkrājušies vairāk nekā četrdesmit tūkstoši neatrisinātu atradumu pa koda bāzi, skaitlis tik liels, ka inženieri bija lielā mērā pārstājuši skatīties informācijas panelī vispār. Pārskatīta pieeja klasificēja atradumus pēc smaguma, atrada, ka mazāk nekā divi simti bija patiesi kritiski, un vārtoja CI konkrēti pēc jauniem kritiskiem un augsta smaguma atradumiem, ļaujot zema smaguma uzkrājumam pakāpeniski sarukt ar parasto koda uzturēšanu. Sešu mēnešu laikā kritiskie atradumi bija nokrituši līdz viencipara skaitļiem un, vēl svarīgāk, inženieru aptaujas dati parādīja atjaunotu uzticību rīka izvadei, tagad, kad tā parādīja pārvaldāmu, patiesi rīcībspējīgu signālu, nevis milzīgu, ignorētu uzkrājumu.

**Valsts sektors.** Aizsardzības aģentūras programmatūras piegādes ķēdes drošības politika prasīja statiskās analīzes skenēšanu ar nulle neatrisinātiem atradumiem pirms jebkura laidiena, politika, kas praksē bija noveduši izstrādes komandas pie liela skaita atradumu apspiešanas, ieskaitot dažas patiesas drošības problēmas, vienkārši lai izpildītu laidiena termiņus zem nestrādājošiem visu vai neko vārtiem. Pārskatīta politika prasīja nulle jaunu kritisku vai augsta smaguma atradumu, ko ieviesis jebkurš konkrēts laidiens, apvienojumā ar dokumentētu, izsekotu novēršanas plānu un grafiku mantotajam uzkrājumam, ko ceturkšņa kārtībā pārskatīja drošības pārvaldības padome. Šī praktiskā, pakāpeniskā pieeja gan atjaunoja patiesu drošības pārbaudi jaunajam kodam, gan panāca reālu, izmērāmu progresu pret mantoto uzkrājumu astoņpadsmit mēnešu laikā, atšķirībā no nestrādājošās iepriekšējās politikas, kas galvenokārt bija radījusi apspiešanu, nevis patiesus labojumus.

## Biznesa pamatojums: motivācija, ROI un TCO

Labi pārvaldītas statiskās analīzes atdeve ir reālu defektu un drošības ievainojamību pieķeršana, pirms tie sasniedz produkciju, par izmaksām, kas ir daudz zemākas nekā ekvivalenta cilvēka pārskatīšanas piepūle prasītu tam pašam pārklājumam. Aizsardzības aģentūras piemērs iepriekš parāda šīs kļūdīšanās izmaksas: nestrādājoša, visu vai neko politika patiesībā bija samazinājusi patiesu drošības pārbaudi, virzot apspiešanu, pretēji tās nodomam.

Kopējās īpašumtiesību izmaksas ietver pašu rīku, bieži bezmaksas vai lētu bieži lietotām valodu ekosistēmām, un pastāvīgo smaguma šķirošanas, viltus pozitīvu pārvaldības un mantotā uzkrājuma novēršanas plānošanas disciplīnu. Šī pastāvīgā disciplīna, vairāk nekā pats rīks, nosaka, vai statiskās analīzes programma sniedz patiesu, uzticamu vērtību vai pārvēršas par ignorētu troksni.

## Antimodeļi un lamatas

- **Neapstrādāta atradumu skaita uztveršana kā metrikas:** sajauc triviālas un smagas problēmas un ir viegli manipulējams ar apspiešanu.
- **Visa vēsturiskā uzkrājuma atrisināšanas pieprasīšana, pirms jebkāds jauns darbs turpinās:** parasti nepraktiska un virza apspiešanu, nevis patiesus labojumus.
- **Viltus pozitīvu līmeņa ignorēšana:** nepārvaldīts trokšņa līmenis noved pie tā, ka komandas pilnībā ignorē rīka izvadi, ieskaitot reālus atradumus.
- **Likumīgu atradumu klusa, nedokumentēta apspiešana:** erodē rīka signālu un atstāj nekādu audita pēdu atbilstības mērķiem.
- **Statiskās analīzes atradumu uztveršana kā automātiska sprieduma bez cilvēka pārskatīšanas:** palaiž garām kontekstu, ko rīks nevar redzēt.
- **Atradumu nekad nesalīdzināšana ar sarežģītības un karstpunktu datiem:** palaiž garām spēcīgāko prioritizācijas signālu, ko sniedz saplūstoši pierādījumi.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Statiskā analīze netiek palaista vai atradumi uzkrājas nepārvaldīti bez smaguma šķirošanas vai tendences izsekošanas.
- **2. līmenis, Attīstība:** Daļa statiskās analīzes darbojas CI, bet smaguma šķirošana ir nekonsekventa un viltus pozitīvu līmenis nav pārvaldīts.
- **3. līmenis, Standartizācija:** Atradumi ir svērti pēc smaguma un CI vārto pēc jauniem kritiskiem un augsta smaguma atradumiem visā organizācijā.
- **4. līmenis, Pārvaldība:** Viltus pozitīvu līmenis tiek aktīvi pielāgots, mantotajam uzkrājumam ir dokumentēts, pakāpenisks novēršanas plāns un atteikumi ir redzami un dokumentēti.
- **5. līmenis, Orķestrēšana:** Statiskās analīzes atradumi, sarežģītības dati un karstpunktu dati tiek ikdienā salīdzināti, lai prioritizētu ieguldījumus, un organizācija var norādīt uz konkrētiem, izmērāmiem defektu vai drošības uzlabojumiem, kas izsekojami programmai.

## Idejas diskusijai

1. Kāda ir mūsu pašreizējā smagumā svērtā tendence un vai tā uzlabojas vai pasliktinās?
2. Cik liels ir mūsu mantoto atradumu uzkrājums un vai mums ir apzināts plāns tā samazināšanai?
3. Kāds ir mūsu aplēstais viltus pozitīvu līmenis mūsu trokšņainākajai atradumu kategorijai?
4. Vai inženieri mūsu komandā pašlaik uzticas vai ignorē mūsu statiskās analīzes izvadi?
5. Kur statiskās analīzes atradumi saplūst ar sarežģītības vai karstpunktu datiem mūsu koda bāzē?

## Galvenie secinājumi

- Izsekojiet **smagumā svērtu tendenci**, nevis neapstrādātu atradumu skaitu, kas sajauc triviālas un smagas problēmas.
- Vārtojiet CI pēc **jaunu ieviesto atradumu**, nevis visa vēsturiskā uzkrājuma, lai novērstu regresiju, nepieprasot nepraktisku visu uzreiz labojumu.
- Aktīvi pārvaldiet **viltus pozitīvu līmeni**; nepārvaldīts troksnis iznīcina uzticību rīkam un noved pie atradumu ignorēšanas pilnībā.
- Uztveriet atradumus kā **aicinājumu cilvēka pārskatīšanai**, ar redzamiem, dokumentētiem atteikumiem, nevis automātisku spriedumu vai kluso apspiešanu.
- Salīdziniet statisko analīzi ar **sarežģītības un karstpunktu datiem** (tēmas 4.1, 4.3), lai iegūtu saplūstošus, spēcīgākus prioritizācijas pierādījumus.

## Avoti un papildu literatūra

- *Static Program Analysis*, Anders Møller un Michael I. Schwartzbach (statiskās analīzes paņēmienu teorētiskie un praktiskie pamati).
- OWASP norādījumi par statisko lietojumprogrammu drošības testēšanu (SAST), daļa no plašākiem OWASP Foundation resursiem par drošas programmatūras izstrādes praksēm.
- *Refactoring: Improving the Design of Existing Code*, Martin Fowler (koda smaku katalogs, uz ko balstās liela daļa statiskās analīzes rīku).
- *Working Effectively with Legacy Code*, Michael Feathers (kvalitātes problēmu mantotā uzkrājuma pārvaldība izveidotā koda bāzē).
