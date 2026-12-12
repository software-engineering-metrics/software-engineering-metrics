# 1.3 Rezultāti pār izvadi: ko izvēlēties mērīt

## Pārskats un motivācija

Katra inženierijas metrika iekrīt vienā no trim kategorijām, un to sajaukšana ir otrs biežākais kļūmes veids šajā grāmatā, pēc pilnīgas [Goodharta likuma](https://en.wikipedia.org/wiki/Goodhart%27s_law) ignorēšanas. **Ievades metrika** mēra iztērētās pūles: inženieru stundas, ieguldītie dolāri, apņemtie stāsta punkti. **Izvades metrika** mēra to, ko sistēma saražoja: piegādātās funkcijas, sapludinātie izmaiņu pieprasījumi (pull request), slēgtās biļetes. **Rezultāta metrika** mēra izmaiņu, kas patiešām bija svarīga: noturētie ieņēmumi, novērstie incidenti, lietotājam ietaupītais laiks. Komandas tiecas uz ievadēm un izvadēm, jo tās ir viegli saskaitīt un pilnībā komandas kontrolē. Vērtība gandrīz vienmēr mīt rezultātos, kas parādās lēnāk, ir trokšņaināk mērāmi un grūtāk attiecināmi uz kādas vienas komandas darbu.

Šī tēma ir par apzinātu pretošanos šim pievilkšanas spēkam. Informācijas panelis, kas veidots tikai no ievadēm un izvadēm, var izskatīties iespaidīgi aizņemts, neradot nekādu reālu vērtību: komanda var piegādāt desmitiem funkciju, ko neviens neizmanto, slēgt simtiem biļešu, kas pēc nedēļas atkal atveras, vai trāpīt katrā stāsta punktu novērtējumā, kamēr produkta faktiskie rezultāti, noturēšana, apmierinātība, ieņēmumi, paliek nemainīgi vai krītas. Nekas no šīs aizņemtības neparādās kā problēma tikai uz izvadi balstītā informācijas panelī, jo šādi paneļi nav veidoti to redzēt.

Uzņēmumu un valsts mērogā šī atšķirība nosaka, vai vadība var atšķirt produktīvu komandu no komandas, kas ir tikai aktīva. Nodaļa var gadiem publicēt izcilus izvades skaitļus, piegādātas funkcijas, slēgtus sprintus, kamēr rezultāts, ko finansētājs vai likumdevējs patiesībā vērtē, saglabātie ieņēmumi, samazināti iedzīvotāju gaidīšanas laiki, kluši erodē zem virsmas. „Mēs piegādājām ceļvedi“ nav tas pats apgalvojums, kas „ceļvedis padarīja lietas labākas“, un tikai uz rezultātiem sasvērta metriku kopa var tos atšķirt.

## Galvenie principi

- **Ievades un izvades ir aizstājēji; rezultāti ir pati lieta.** Sasveriet savu metriku kopu uz rezultātiem, kur vien varat tiem piekļūt.
- **Mērīšanas vieglums nav iemesls kaut ko mērīt.** Visvieglāk saskaitāmās lietas parasti ir ievades un izvades, ne tāpēc, ka tās ir svarīgākās, bet tāpēc, ka tās ir mehāniski vienkārši fiksējamas.
- **Attiecināšana kļūst grūtāka, virzoties uz rezultātiem.** Pieņemiet šo kompromisu apzināti, nevis atkāpieties pie izvadēm, jo rezultātus ir grūtāk attiecināt.
- **Komanda var kontrolēt savas ievades un izvades, bet rezultātus tikai ietekmēt.** Projektējiet atbildību atbilstoši: turiet komandas atbildīgas par to, ko tās patiesībā var kontrolēt, un sekojiet rezultātiem kā kopīgiem, starpkomandu signāliem.
- **Viens ziemeļzvaigznes rezultāts ar nelielu dzinēju kopu pārspēj izvades elementu sienu.** Aptvērumam jānāk no struktūras, nevis no informācijas paneļa apjoma.

## Ieteikumi

### Klasificējiet katru metriku, pirms to pieņemat

Katrai kandidātmetrikai jautājiet, kurā no trim kategorijām tā iekrīt. „Sapludinātie izmaiņu pieprasījumi nedēļā“ ir izvade. „Sapludināto izmaiņu pieprasījumu procents, kas nedēļas laikā izraisīja produkcijas incidentu“ ir tuvāk rezultātam, jo mēra sekas, nevis apjomu. Šī klasifikācija aizņem trīsdesmit sekundes, un tai jābūt obligātai, pirms metrika tiek pievienota jebkuram komandas vai organizācijas informācijas panelim, jo tas ir ātrākais veids, kā pieķert informācijas paneli, kas kluši pildās ar viegli saskaitāmām izvadēm, uzskatot, ka mēra vērtību.

### Veidojiet metriku koku zem viena rezultāta

Neseko plakanam sarakstam. Sakārtojiet metrikas kā **metriku koku** (dažkārt saukts par KPI koku): augšējā rezultāta metrika, sadalīta dzinējos, kas to cēloniski vai matemātiski baro, līdz operatīvajām izvades un ievades mērām, kuras atsevišķas komandas patiesībā pārvalda. Kad augšējais rezultāts kustas, koks pasaka, kuru zemāka līmeņa dzinēju izmeklēt, pārvēršot „skaitlis ir zemāks“ par „šis konkrētais cauruļvada solis ir cēlonis“. Nosauciet vienu **ziemeļzvaigznes metriku** augšā, kur vien jūsu joma to atbalsta: mēru, kas vislabāk fiksē piegādāto vērtību, izvietošanas biežumu pārī ar izmaiņu kļūmju līmeni platformas komandai vai nedēļas aktīvu pamatfunkcijas lietojumu produkta komandai.

### Svariet rezultātus pārskatos, ne tikai informācijas panelī

Metriku koks ir tikpat labs, cik labi to izmanto praksē. Sprintu pārskatos, ceturkšņa biznesa pārskatos un vadības atjauninājumos sāciet ar rezultāta līmeņa skaitli un izmantojiet zem tā esošās izvades un ievades metrikas tikai, lai izskaidrotu kustību, nevis lai to aizstātu. Komanda, kas ziņo „šajā sprintā mēs aizvērām 40 biļetes“ bez jebkāda rezultāta konteksta, nav pastāstījusi neko par to, vai darbs bija svarīgs; komanda, kas ziņo „izlaistie defekti samazinājās par 30% un šeit ir testēšanas ieguldījums, kas to veicināja“, ir pastāstījusi kaut ko reālu.

### Pieņemiet lēnāku atgriezenisko saiti rezultātu metrikām un savienojiet tās pārī ar ātrākiem vadošajiem rādītājiem

Rezultātu metrikas bieži ir kavējošas: tās apstiprina rezultātu pēc tam, kad pagājis pietiekami daudz laika, lai būtu pārliecība. Šī kavēšanās ir patiesas izmaksas, jo tā aizkavē mācīšanos. Savienojiet katru rezultātu metriku pārī ar vismaz vienu vadošo rādītāju, metriku, kas kustas agrāk un paredz rezultātu, lai komanda varētu stūrēt, pirms lēnais, autoritatīvais skaitlis beidzot ierodas. Izvietošanas biežums ir vadošais rādītājs piegādes rezultātiem; pieaugoša defektu izkļūšanas tendence ir vadošais rādītājs gaidāmajam uzticamības rezultātam. Izmantojiet vadošos rādītājus, lai rīkotos agri, un kavējošās rezultātu metrikas, lai apstiprinātu, ka bijāt pareizi.

## Kompromisi: priekšrocības un trūkumi

| Kategorija | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Ievades metrikas | Pilnībā komandas kontrolē, viegli saskaitīt | Vājākā saikne ar faktisko vērtību; viegli manipulēt ar apjomu |
| Izvades metrikas | Viegli saskaitīt, skaidra īpašumtiesība, ātra atgriezeniskā saite | Apbalvo aktivitāti pār ietekmi; var augt, kamēr vērtība krīt |
| Rezultātu metrikas | Tieši atspoguļo to, kas ir svarīgi; grūti lēti manipulēt | Lēnas, trokšņainas un grūti attiecināmas uz vienu komandu |
| Metriku koka struktūra | Saista ikdienas darbu ar stratēģisko vērtību; palīdz diagnostikā | Prasa reālu analītisku darbu, lai pareizi izveidotu un uzturētu |

Galvenā spriedze ir **kontrolējamība pret vērtību**. Ievades un izvades ir pilnībā komandas kontrolē, kas padara tās vilinošas, lai tām turētu komandas atbildīgas; rezultāti nes vērtību, bet tikai daļēji ir jebkuras vienas komandas ietekmē, jo laba funkcija joprojām var neizdoties iemeslu dēļ, kas pilnīgi neietilpst inženierijā. Atrisiniet to, turot komandas atbildīgas par ievadēm un izvadēm, ko tās pilnībā kontrolē, vienlaikus sekojot rezultātiem kā kopīgiem signāliem, kas pieder visai organizācijai kopā, savienotiem ar skaidru metriku koku, nevis atstātiem kā neizskaidrota plaisa starp „mēs paveicām darbu“ un „vai tas palīdzēja“.

## Jautājumi apspriešanai ar komandu

1. **Vai katra mūsu pašreizējā informācijas paneļa metrika ir ievade, izvade vai rezultāts, un vai līdzsvars starp šīm trim stāsta godīgu stāstu?** Lielākā daļa informācijas paneļu, godīgi auditēti, izrādās gandrīz pilnībā ievades un izvades, jo tās ir tas, ko rīki pēc noklusējuma ziņo. Klasificējiet katru elementu un saskaitiet sadalījumu; informācijas panelis bez neviena rezultātu elementa mēra aktivitāti un uzrāda to kā sniegumu.

2. **Kāda ir mūsu vienīgā ziemeļzvaigznes rezultātu metrika un vai varam to izsekot lejup pa metriku koku līdz kaut kam, kas katrai komandai patiesībā pieder?** Bez šīs savienojošās struktūras kustīgs augšējā līmeņa skaitlis nedod nekādu mājienu, kur skatīties, un komandas nevar redzēt, kā to ikdienas izvades metrikas savienojas ar kaut ko svarīgu. Atnesiet savu pašreizējo augšējā līmeņa metriku, ja tāda ir, un mēģiniet izveidot koku uz vietas.

3. **Kur mēs turam komandu atbildīgu par rezultātu, ko tā var tikai ietekmēt, nevis kontrolēt?** Tas ir biežs vilšanās un kluso manipulāciju avots, jo komandai, kas sodīta par rezultātu, ko veido faktori ārpus tās kontroles, ir visi stimuli sargāt sevi, nevis uzlabot reālo sistēmu. Identificējiet šīs neatbilstības un vai nu pielāgojiet atbildību, vai pievienojiet trūkstošos sviras.

4. **Kāds vadošais rādītājs mums ir katrai mūsu kavējošajai rezultātu metrikai un cik tālu uz priekšu tas tās paredz?** Tīri kavējoša metriku kopa nozīmē, ka jūs uzzināt, ka kļūdījāties, tikai kad ir par vēlu mainīt kursu lēti. Atnesiet savas rezultātu metrikas un pārbaudiet, vai katrai pastāv patiess vadošais rādītājs, vai arī jūs lidojat akli starp ziņošanas periodiem.

5. **Cik no tā, ko mēs svinam pārskatos un retrospektīvās, ir izvade („mēs piegādājām X“) pret rezultātu („X mainīja Y uz labo pusi“)?** Valoda, ko komandas izmanto, lai svinētu darbu, laika gaitā veido to, ko tās optimizē, bieži vairāk nekā informācijas panelis. Noklausieties savas pārskatu sanāksmes vienu sprintu un godīgi saskaitiet sadalījumu.

6. **Ja mūsu galvenās izvades metrikas pa nakti dubultotos, vai mūsu rezultātu metrikas obligāti uzlabotos, vai tās varētu pasliktināties?** Šis domu eksperiments atklāj izvades metrikas, kas kļuvušas atdalītas no, vai pat aktīvi pretējas rezultātiem, kam tām bija jākalpo, piemēram, funkciju apjoms, kas palielina uzturēšanas slogu ātrāk, nekā palielina pieņemšanu.

## Nozaru skatījums

**Jaunuzņēmums.** Izvēlieties vienu rezultātu, parasti aizstājēju tam, vai klienti turpina gūt vērtību, piemēram, nedēļas noturēšanu vai aktivizāciju, un uztveriet to kā savu ziemeļzvaigzni no pirmās dienas. Pretojieties pievilkšanai uz izvades iedomības metrikām, piemēram, kumulatīvo funkciju skaitu, ko ir vilinoši ziņot investoriem, bet kas neko nepasaka par to, vai produkts patiesībā kādam strādā.

**Mazs uzņēmums.** Jūsu esošie rīki, tirdzniecības vieta, atbalsta galds, analītika, parasti jau ziņo ar rezultātu saistītu skaitli, atkārtotu pirkumu līmeni, biļešu atkārtotas atvēršanas līmeni. Izmantojiet tos, nevis būvējiet pielāgotu rezultātu instrumentēšanu, ko jums nav spēju uzturēt, un pretojieties kārdinājumam atgriezties pie neapstrādātiem aktivitāšu skaitļiem tikai tāpēc, ka tie ir noklusējuma skats.

**Liels uzņēmums.** Dominējošais kļūmes veids ir komandu portfelis, kas katra optimizē lokālas izvades metrikas, kuras nesummējas nevienā saskaņotā organizācijas rezultātā. Būvējiet metriku koku apzināti, standartizējiet rezultātu definīcijas visās uzņēmumvienībās un pieprasiet, lai katra lielākā iniciatīva pirms finansēšanas norāda savu rezultāta hipotēzi, ne tikai izvades plānu.

**Valsts sektors.** Uzraudzības iestādes un sabiedrība arvien labāk atšķir „piegādāja darba uzdevumu“ no „uzlaboja rezultātu“, un tikai uz izvadi balstīts ziņojums uzaicina tieši šādu pārbaudi. Definējiet panākumus kā iedzīvotājiem redzamu rezultātu (gaidīšanas laiks, kļūdu līmenis, apmierinātība), kur vien juridiski un praktiski iespējams, un esiet skaidri, kad pieejama tikai izvades metrika un kāpēc.

## Piemēri

**Uzņēmums.** Loģistikas uzņēmuma inženierijas nodaļa divus gadus ziņoja par konsekventi augošu „piegādāto funkciju skaitu ceturksnī“, kamēr uzņēmuma galvenais klientu apmierinātības rādītājs kluši izlīdzinājās. Jauns inženierijas viceprezidents izveidoja metriku koku ar sakni piegādes laikā, faktiskajā biznesa rezultātā, sadalītu caur mezgla dīkstāvi un pēdējās jūdzes panākumiem līdz komandu līmeņa inženierijas izvadēm. Vienā ziņošanas ciklā kļuva skaidrs, ka vairākas augstas izvades komandas piegādā funkcijas jomās bez izmērāmas ietekmes uz ziemeļzvaigznes metriku, un ieguldījumi tika novirzīti uz dzinējiem, kurus koks parādīja kā patiesi svarīgus.

**Valsts sektors.** Valsts veselības dienesta digitālā komanda bija ziņojusi par „moduļiem, piegādātiem pret darba uzdevumu“ daudzgadu pacientu ierakstu modernizācijas programmai. Uzraudzības komiteja uzdeva citu jautājumu: vai ārsti pavadīja mazāk laika administratīvai datu ievadei. Komanda atpakaļejoši pievienoja rezultātu metriku, mediānās administratīvā laika minūtes uz pacienta vizīti, un atklāja, ka agrīnie moduļi faktiski šo laiku bija palielinājuši darbplūsmas berzes dēļ, neraugoties uz katra piegādes atskaites punkta sasniegšanu. Vēlākie moduļi tika pārprojektēti tieši ap rezultātu metriku, un programmas publiskā ziņošana pārgāja no piegādes kontrolsaraksta uz rezultātu salīdzinājumu pirms un pēc.

## Biznesa pamatojums: motivācija, ROI un TCO

Rezultātu svēršanas atdeve ir novērsti zaudējumi: organizācija, kas gandrīz reāllaikā var redzēt, ka izvades straume nekustina nevienu rezultātu, var novirzīt šo ieguldījumu, pirms vesels budžeta cikls ir iztērēts, to uzzinot grūtajā veidā. Dominējošās slēptās izmaksas lielās inženierijas organizācijās nav nepietiekams ieguldījums, bet labi izpildīts darbs, kas nekad nebūtu bijis jāfinansē, jo tas bija atdalīts no jebkura reāla rezultāta, un tikai uz izvadi balstīts informācijas panelis šo atdalījumu nevar redzēt vispār.

Rezultātu mērīšanas kopējās īpašumtiesību izmaksas ir augstākas nekā izvades mērīšanai, jo rezultātus patiesi grūtāk definēt, attiecināt un instrumentēt, un reāla metriku koka izveide prasa apzinātu analītisku piepūli, nevis pieņemt to, ko rīks eksportē pēc noklusējuma. Šīs izmaksas ir vērts maksāt jebkurai iniciatīvai virs pieticīga apjoma, jo alternatīva, pēc fakta atklāt, ka gads pārliecinoši ziņotas izvades neradīja reālu vērtību, maksā daudz vairāk nekā iepriekšēja analīze.

## Antimodeļi un lamatas

- **Informācijas panelis, kas ir tikai izvades elementi:** mēra aktivitāti un uzrāda to kā sniegumu.
- **Komandas pilnīga turēšana atbildīgu par rezultātu, ko tā nevar kontrolēt:** rada vilšanos un aicina uz manipulāciju, lai pasargātos no netaisnīgas vainošanas.
- **Nav vadošā rādītāja kavējošam rezultātam:** komanda uzzina, ka kļūdījās, tikai pēc tam, kad to labot ir par dārgu.
- **Izvades valodas svinēšana pārskatos, vienlaikus apgalvojot, ka tiek vērtēti rezultāti:** deklarētā prioritāte un dzīvotais stimuls atšķiras, un dzīvotais stimuls uzvar.
- **Plakans metriku saraksts bez koka struktūras:** kustīgs augšējā līmeņa skaitlis nedod nekādu mājienu, kur skatīties.
- **Rezultātu mērīšanas uztveršana kā pārāk grūtas, lai mēģinātu:** pastāvīgi atgriež organizāciju pie viegli saskaitāmām ievadēm un izvadēm.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Metrikas ir gandrīz pilnībā ievades un izvades; neviens nevar nosaukt organizācijas rezultātu metrikas vai izsekot līniju līdz tām.
- **2. līmenis, Attīstība:** Dažas komandas ir neformāli identificējušas rezultātu metrikas, bet nav kopīga metriku koka un konsekventu vadošo rādītāju.
- **3. līmenis, Standartizācija:** Dokumentēts metriku koks savieno kopīgu ziemeļzvaigznes rezultātu ar komandu pārvaldītām izvadēm, konsekventi piemērots visā organizācijā.
- **4. līmenis, Pārvaldība:** Gan vadošie, gan kavējošie rādītāji tiek sekoti un pārskatīti kopā; komandas tiek turētas atbildīgas tikai par to, ko tās kontrolē, un rezultātu mērīšana tiek aktīvi resursēta.
- **5. līmenis, Orķestrēšana:** Rezultātu mērīšana ir tieši integrēta finansēšanas un prioritāšu lēmumos; organizācija regulāri novirza ieguldījumus prom no augstas izvades, zema rezultāta darba, pirms pagājis vesels budžeta cikls.

## Idejas diskusijai

1. Nosauciet mūsu organizācijas vissvarīgāko rezultātu metriku. Vai visi var par to vienoties?
2. Kurš ir mūsu lielākais pašreizējais ieguldījums izvadē, ko vēl nevaram izsekot līdz nevienam rezultātam?
3. Kur mūsu atbildības struktūra soda komandu par rezultātu, ko tā nevar kontrolēt?
4. Kā izskatītos mūsu informācijas panelis, ja izdzēstu katru tīro izvades elementu?
5. Cik ilgi mums pašlaik aizņem uzzināt, vai piegādāta funkcija patiešām palīdzēja?

## Galvenie secinājumi

- Klasificējiet katru metriku kā **ievadi, izvadi vai rezultātu** un apzināti sasveriet savu kopu uz rezultātiem.
- Veidojiet **metriku koku** zem vienas **ziemeļzvaigznes metrikas**, lai kustīgs augšējā līmeņa skaitlis norādītu uz cēloni.
- Turiet komandas atbildīgas par to, ko tās **kontrolē** (ievades, izvades); sekojiet rezultātiem kā kopīgiem signāliem, ko visa organizācija ietekmē kopā.
- Savienojiet katru kavējošo **rezultātu metriku** pārī ar ātrāku **vadošo rādītāju**, lai varētu stūrēt, pirms lēnais skaitlis apstiprina, ka kļūdījāties.
- Tikai uz izvadi balstīts informācijas panelis mēra aktivitāti un sauc to par sniegumu; uztveriet to kā brīdinājuma zīmi, nevis mierinājumu.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (uz rezultātiem balstīta piegādes mērīšana).
- *Lean Analytics*, Alistair Croll un Benjamin Yoskovitz (One Metric That Matters un ievades/izvades/rezultāta atšķirība jaunuzņēmuma kontekstā).
- *Measure What Matters*, John Doerr (uz rezultātiem orientēta mērķu izvirzīšana un OKR sistēmas uzsvars uz rezultātiem pār aktivitāti).
- *The Lean Startup*, Eric Ries (darbināmas pret iedomības metrikām un rezultātu validācija).
- *Key Performance Indicators*, David Parmenter (KPI vai metriku koka struktūras veidošana zem ziemeļzvaigznes mēra).
