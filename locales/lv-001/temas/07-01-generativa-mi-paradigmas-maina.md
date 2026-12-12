# 7.1 Ģeneratīvā MI paradigmas maiņa

## Pārskats un motivācija

Lielāko daļu programmatūras inženierijas vēstures koda rakstīšana bija pietiekami lēna un piepūli prasoša, lai neapstrādāts izvades apjoms, uzrakstītās rindas, veiktie iesūtījumi, piegādātās funkcijas, korelētu vismaz brīvi ar reālu piepūli un, nepilnīgi, ar reālu vērtību. Šī korelācija nekad nebija perfekta, tēma 3.4 veltīja visu tēmu tam, kāpēc aktivitātes metrikas maldina pat pirms-MI pasaulē, bet tā bija pietiekami spēcīga, lai daudzas organizācijas būvētu metriku programmas uz netiešā pieņēmuma, ka vairāk uzrakstīta koda vispār nozīmē vairāk padarīta darba. [Ģeneratīvā MI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) kodēšanas asistenti ir izšķirīgi sagrāvuši šo pieņēmumu: rīks tagad var radīt lielu, ticami izskatīgu koda apjomu sekunžu laikā, par daļu no iepriekšējām izmaksām, un šis apjoms pats par sevi gandrīz neko nestāsta par to, vai iegūtais kods darbojas, ir uzturams vai kalpo kādam reālam mērķim.

Šīs tēmas galvenais apgalvojums ir tāds, ka tā ir paradigmas maiņa, nevis pakāpeniska rīku izmaiņa. Paradigmas maiņa maina to, ko jūsu esošie instrumenti faktiski mēra, ne tikai to, kādas vērtības tie ziņo. Spidometrs joprojām mēra ātrumu pēc automašīnas dzinēja nomaiņas; vairākas šīs grāmatas metrikas šo pāreju nepārdzīvo tik tīri. Izvietošanas biežums (tēma 2.10) var pieaugt, jo MI paātrināja patiesi vērtīgu darbu, vai tāpēc, ka MI padarīja triviāli vieglu radīt daudzas mazas, zemas vērtības izmaiņas; skaitlis vien vairs nevar atšķirt abus tādā veidā, kādā tas lielākoties varēja, ar atbilstošu piesardzību, agrāk. Tā pati loģika attiecas ar vēl lielāku spēku uz neapstrādātiem iesūtījumu skaitļiem, koda rindām un izmaiņu pieprasījumu apjomu, par kuriem visiem tēma 3.4 jau brīdināja kā par individuālām metrikām, tagad pastiprināti par risku, kas attiecas arī uz komandas un organizācijas līmeni.

Lielām komandām šī nobīde ienāca ātrāk, nekā lielākās daļas organizāciju mērīšanas prakse spēja tai pielāgoties, un plaisa starp pieņemšanas ātrumu un mērīšanas pielāgošanos ir tā vieta, kur dzīvo šīs daļas reālais risks. Uzņēmumu organizācijas, kas turpina ziņot pirms-MI laikmeta aktivitātes metrikas bez korekcijas, riskē svinēt metriku, kas kluši pārstājusi korelēt ar vērtību; valsts organizācijām, kas vērtē MI rīku ieguldījumu, vajag skaidru izpratni par to, kuras metrikas joprojām ir uzticamas un kuras vairs nav, pirms apņemties iepirkumu vai politikas lēmumiem, kas balstīti uz novecojušiem mērīšanas pieņēmumiem.

## Galvenie principi

- **Tā ir paradigmas maiņa tajā, ko metrikas mēra, nevis pakāpeniska izmaiņa.** Dažas esošās metrikas kluši ir pārstājušas nozīmēt to, ko tās agrāk nozīmēja.
- **Izvades apjoms nekad nebija uzticams vērtības aizstājējs, un tagad tas ir kļuvis aktīvi neuzticams.** Tēmas 3.4 brīdinājums vienmēr bija pareizs; šī nobīde padara tā ignorēšanu daudz dārgāku.
- **Plaisa starp MI pieņemšanas ātrumu un mērīšanas pielāgošanās ātrumu ir patiesais risks.** Organizācijas pieņem rīkus ātrāk, nekā pārskata savas metrikas.
- **Ne katra šīs grāmatas metrika tiek ietekmēta vienādi.** Rezultātu metrikas (5. daļa) ir daudz izturīgākas pret šo nobīdi nekā aktivitātes un neapstrādātās izvades metrikas.
- **Šī nobīde ir nozares mēroga un notiekoša, nevis vienreizēja korekcija.** Gaidiet turpmākas izmaiņas, rīkiem un to pieņemšanas modeļiem turpinot attīstīties.

## Ieteikumi

### Skaidri auditējiet savu esošo metriku kopu MI laikmeta derīgumam

Izejiet cauri savam pašreizējam informācijas panelim un katrai metrikai uzdodiet tieši: vai komanda, kas intensīvi izmanto MI palīdzību, bet rada ne vairāk reālas vērtības kā iepriekš, uzrādītu uzlabotu rādījumu šai metrikai. Aktivitātes skaitļi, iesūtījumu biežums un neapstrādātais izvietošanas biežums (bez savienotas stabilitātes aizsargbarjeras, tēma 2.10) ir visvairāk pakļauti. Rezultātu metrikas no 5. daļas, izlaisto defektu līmenis, funkciju pieņemšana, biznesa rezultāti, ir salīdzinoši izturīgas, jo tās mēra faktisko rezultātu, nevis aktivitātes apjomu, kas to radīja.

### Pārskatiet izvietošanas biežumu un izpildes laiku konkrēti, ar pastiprinātu aizsargbarjeru uzmanību

Tēma 2.10 jau brīdināja par aizvietošanas manipulāciju, jēgpilna darba sadalīšanu triviālās izvietošanās, lai uzpūstu skaitu. Ģeneratīvais MI padara šo konkrēto manipulācijas modeli dramatiski lētāku un vieglāk radāmu, pat netīšām, jo MI atbalstītas triviālas izmaiņas tagad ir gandrīz bezmaksas ģenerēt. Pastipriniet savu izmaiņu kļūmju īpatsvara aizsargbarjeru (tēma 2.10) konkrēti proporcionāli tam, cik intensīvi komanda ir pieņēmusi ar MI atbalstītu izstrādi, un vērojiet izvietošanas izmēra tendences vēl rūpīgāk nekā iepriekš.

### Uztveriet koda pārskatīšanas kapacitāti kā jaunu, kritisku vājo posmu

Ja MI palīdzība dramatiski palielina pārskatīšanai iesniegtā koda apjomu, pārskatīšanas posms (tēma 2.9), kas jau tā bieži ir lielākais gaidīšanas laika devējs piegādes cauruļvadā, kļūst par vēl asāku ierobežojumu. Pārskatītājs, kam lūdz novērtēt daudz lielāku MI ģenerēta koda apjomu tādā pašā tempā kā iepriekš, neizbēgami vai nu palēninās cauruļvadu, vai samazinās pārskatīšanas dziļumu, tieši tāds zīmoga uzspiešanas risks, par ko tēma 2.9 jau brīdināja, tagad zem ievērojami lielāka spiediena. Vērojiet pārskatīšanas dziļuma un kvalitātes aizsargbarjeras ar pastiprinātu uzmanību, MI ģenerētā koda apjomam augot.

### Nepieņemiet, ka MI ģenerētam kodam ir tāds pats defektu profils kā cilvēka rakstītam

Agrīni pierādījumi un praktiķu pieredze liecina, ka MI ģenerētam kodam var būt atšķirīgs defektu profils nekā cilvēka rakstītam: ticami izskatīga, bet smalki nepareiza loģika, pārliecinoši ģenerēta, bet nepareiza robežgadījumu apstrāde vai kods, kas iztur virspusēju pārskatīšanu, jo izskatās idiomātisks un saprātīgs, bet patiesībā nav izspriests ar patiesu sistēmas konkrētā konteksta izpratni. Uztveriet to kā hipotēzi, ko vērts aktīvi pārbaudīt pret savu izlaisto defektu datiem (tēma 5.1), marķējot defektus pēc tā, vai izcelsmes kods bija būtiski MI ģenerēts, nevis pieņemot, ka vēsturiskās defektu līmeņa attiecības, ap kurām jūsu organizācija ir veidojusi savas kvalitātes prakses, joprojām ir spēkā nemainītas.

### Skaidri atjauniniet savu metriku hartu un pārvaldības procesu šai nobīdei

Sekojot tēmas 1.4 pārvaldības disciplīnai, neļaujiet šai nobīdei notikt ar jūsu metriku programmu pasīvi. Skaidri pārskatiet savu metriku hartu, nosaucot, kurām metrikām vajag jaunas aizsargbarjeras, kuras jāizņem no lietošanas un kuras paliek uzticamas, kā apzinātu pārvaldības lēmumu, nevis nepārbaudītu novirzi. Dokumentējiet pamatojumu, jo tā ir tieši tāda definīciju un konteksta nobīde, par ko tēma 1.4 brīdina, ka tā citādi var notikt klusi un tikt atklāta tikai daudz vēlāk.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Turpināt ziņot pirms-MI metrikas nemainītas | Nav traucējumu, pazīstama ziņošana | Riskē svinēt metrikas, kas kluši pārstājušas korelēt ar vērtību |
| Pilns metriku kopas audits un apzināta pārskatīšana | Atjauno uzticamu mērīšanu | Prasa reālu analītisku piepūli un organizatorisku pārmaiņu pārvaldību |
| Pilnībā atteikties no aktivitātes un izvades metrikām | Novērš visvairāk pakļauto risku tieši | Zaudē daļu likumīgi noderīga konteksta signāla (tēmas 3.4 atruna) |
| Pastiprināt aizsargbarjeras bez pilna audita | Ātrāk ieviest | Var palaist garām metrikas, kuru ekspozīcija ir mazāk acīmredzama nekā skaidrākajos gadījumos |

Galvenā spriedze ir **mērīšanas nepārtrauktība pret mērīšanas derīgumu**. Organizācijas saprotami dod priekšroku turpināt ziņot pazīstamas metrikas pazīstamos veidos, jo metriku programmas maiņai ir reālas organizatoriskas izmaksas un traucējumi. Bet turpināt ziņot metriku, kas kluši pārstājusi mērīt to, ko tā agrāk mērīja, ir sliktāk nekā traucējumi, tā ir aktīva maldināšana. Atrisiniet spriedzi, uztverot to kā tieši tādu apzinātu, dokumentētu pārvaldības izmaiņu, ko tēma 1.4 apraksta, traucējošu īstermiņā, bet nepieciešamu, lai organizācijas metrikas paliktu godīgas.

## Jautājumi apspriešanai ar komandu

1. **Katrai metrikai mūsu informācijas panelī, vai komanda, kas intensīvi izmanto MI palīdzību, bet rada ne vairāk reālas vērtības, uzrādītu uzlabotu rādījumu?** Izejiet cauri savām metrikām skaidri ar šo pārbaudi; tās, kas to neiztur, ir jūsu augstākās prioritātes kandidāti pārskatītām aizsargbarjerām vai izņemšanai no lietošanas.

2. **Vai mūsu izvietošanas biežums vai iesūtījumu apjoms ir pieaudzis kopš MI kodēšanas palīdzības pieņemšanas un vai esam pārbaudījuši, vai izmaiņu kļūmju īpatsvars vai defektu līmenis mainījās atbilstoši?** Izvelciet faktiskos savienotos datus, nevis pieņemiet vai nu pozitīvu, vai negatīvu iznākumu.

3. **Vai mūsu koda pārskatīšanas kapacitāte iet kopsolī ar jebkādu MI atbalstīta koda apjoma pieaugumu vai pārskatīšanas dziļums kluši erodējas zem palielināta spiediena?** Pārbaudiet pārskatīšanas posma metrikas (tēma 2.9) konkrēti attiecībā uz zīmoga uzspiešanas riska pastiprināšanās pazīmēm.

4. **Vai mēs marķējam defektus pēc tā, vai izcelsmes kods bija būtiski MI ģenerēts, un, ja jā, ko šie dati līdz šim rāda?** Ja jūs to pašlaik nemarķējat, apspriediet, kas būtu vajadzīgs, lai sāktu, jo šie dati ir tieši attiecināmi uz to, vai jūsu vēsturiskie kvalitātes pieņēmumi joprojām ir spēkā.

5. **Vai esam apzināti pārskatījuši savu metriku hartu (tēma 1.4) šīs nobīdes gaismā vai mūsu mērīšanas prakse ir vienkārši turpinājusies nemainīta?** Ja godīga atbilde ir pēdējais, tā ir tieši tā plaisa, ko šī tēma iesaka aizvērt vispirms.

6. **Kā izskatītos, ja mūsu organizācija tiktu pieķerta nesagatavota šai nobīdei, svinot metriku, kas jau bija pārstājusi nozīmēt to, ko mēs domājām?** Šis konkrētais, nedaudz neērtais domu eksperiments palīdz motivēt auditu, ko šī tēma iesaka, pirms, nevis pēc tam, kad šis scenārijs faktiski notiek.

## Nozaru skatījums

**Jaunuzņēmums.** Ātra MI rīku pieņemšana ir izplatīta un bieži patiesa konkurences priekšrocība, bet tas pats ātrums, kas padara pieņemšanu pievilcīgu, padara nepārbaudītu metriku novirzi ticamāku. Izveidojiet ieradumu pārbaudīt rezultātu metrikas (5. daļa) līdzās jebkuriem efektivitātes ieguvumiem, ko ziņojat no MI pieņemšanas, nevis ziņot tikai ātruma uzlabojumus.

**Mazs uzņēmums.** MI kodēšanas palīdzība var jēgpilni paplašināt nelielas komandas kapacitāti, bet pretojieties kārdinājumam ziņot neapstrādātus izvades pieaugumus kā viennozīmīgus panākumus, nepārbaudot kvalitātes aizsargbarjeras; nelielai komandai ir mazāk kapacitātes uzņemt nepamanītu kvalitātes problēmu nekā lielākai organizācijai ar vairāk dublēšanās.

**Liels uzņēmums.** Šī riska mērogs šeit ievērojami saasinās, jo MI pieņemšana vienlaikus pa desmitiem vai simtiem komandu var mainīt metriku derīgumu organizācijas mērogā, pirms kāda atsevišķa komanda lokāli pamana modeli. Veiciet metriku kopas auditu, ko šī tēma iesaka, organizācijas līmenī, ne tikai komandu pa komandai, un atjauniniet pārvaldību (tēma 1.4) centralizēti un skaidri.

**Valsts sektors.** Valsts sektora organizācijas bieži pieņem jaunas tehnoloģijas piesardzīgāk, bet metrikas un salīdzinošie rādītāji, ko izmanto valsts tehnoloģiju programmu novērtēšanai, bieži tiek ņemti no vai salīdzināti ar privātā sektora nozares datiem, kas paši nobīdās zem tāda paša spiediena. Skaidri izprotiet, kuri nozares salīdzinošie rādītāji, pret kuriem salīdzināties, ir ietekmēti no šīs nobīdes, pirms tos izmantot, lai noteiktu gaidas vai novērtētu sniegumu.

## Piemēri

**Uzņēmums.** Finanšu tehnoloģiju uzņēmuma inženierijas vadība pamanīja, ka izvietošanas biežums bija pieaudzis gandrīz par 40% divos ceturkšņos pēc plašas MI kodēšanas asistenta pieņemšanas, un sākotnēji ziņoja to kā vienkāršu produktivitātes uzvaru valdes prezentācijā. Rūpīgāka turpmākā analīze, ko izraisīja skeptiska valdes locekļa jautājums par to, vai kvalitāte ir pārbaudīta, atklāja, ka izmaiņu kļūmju īpatsvars bija pieaudzis gandrīz kopsolī ar izvietošanas biežumu, pilnībā kompensējot šķietamo ieguvumu, kad savienotā stabilitātes metrika tika faktiski izmeklēta. Uzņēmuma pārskatītā ziņošana tagad skaidri pasniedz izvietošanas biežumu un izmaiņu kļūmju īpatsvaru kopā, kad vien tiek izteikti MI atbalstītas produktivitātes apgalvojumi, izvairoties no agrākā, gandrīz publiskā, maldinošā apgalvojuma.

**Valsts sektors.** Štata valdības IT departaments, kas izmēģināja MI kodēšanas palīdzību daļai savu inženierijas komandu, atklāja, ka neapstrādātā koda izvade uz inženieri bija ievērojami pieaugusi, skaitlis, ko sākotnēji labvēlīgi citēja iekšējā izmēģinājuma pārskatā. Tuvāka analīze, ko izraisīja šīs grāmatas norādījumu iekļaušana departamenta novērtēšanas ietvarā, izmeklēja izlaisto defektu līmeni MI atbalstītam pret ne-MI atbalstītu darbu konkrēti un atrada mēreni paaugstinātu defektu līmeni MI atbalstītajā kohortā, koncentrētu robežgadījumu apstrādē neparastiem pilsoņu apstākļiem, ar kuriem MI rīks apmācības laikā nebija saskāries. Šis atradums neapturēja izmēģinājumu, bet noveda pie konkrēta, mērķtiecīga pārskatīšanas stingrības pieauguma MI atbalstītām izmaiņām, kas skar tiesīguma robežgadījumu loģiku, risinot faktisko risku, ko neapstrādātā izvades metrika vien nekad nebūtu atklājusi.

## Biznesa pamatojums: motivācija, ROI un TCO

Šī audita proaktīvas veikšanas atdeve ir publiska vai valdes līmeņa neērtības izvairīšanās no metrikas ziņošanas, kas zem pārbaudes izrādās neko reālu nemērījusi, tieši tāds scenārijs, ko finanšu tehnoloģiju piemērs iepriekš gandrīz radīja. Organizācija, kas apsteidz šo nobīdi, saglabā ticamību pie savām ieinteresētajām pusēm; tā, kas tiek pieķerta, ziņojot tukšu metriku, maksā reālas un lielā mērā novēršamas reputācijas izmaksas.

Kopējās īpašumtiesību izmaksas ir analītiskā piepūle, lai auditētu esošo metriku kopu, pastiprinātu aizsargbarjeras un atjauninātu pārvaldības dokumentāciju, vienreizējs, mērens ieguldījums attiecībā pret pastāvīgo risku turpināt ziņot metrikas, kas kluši pārstājušas mērīt to, ko tās apgalvo mērām. Šīs izmaksas ir arī atkārtotas zemākā līmenī, jo šī nobīde ir notiekoša, nevis vienreizējs notikums, un periodisks atkārtots audits, rīkiem un pieņemšanas modeļiem turpinot attīstīties, ir saprātīgs, pastāvīgs papildinājums metriku pārvaldības ritmam.

## Antimodeļi un lamatas

- **Pirms-MI laikmeta aktivitātes metriku turpināta ziņošana nemainītā veidā un nekritiski:** riskē svinēt metriku, kas kluši pārstājusi korelēt ar reālu vērtību.
- **Izvietošanas biežuma vai izvades apjoma pieaugumu ziņošana bez savienotās stabilitātes aizsargbarjeras:** atkārto tēmas 2.10 brīdinājumu ar ievērojami augstākām likmēm ar MI atbalstītā izstrādē.
- **Pieņemšana, ka MI ģenerētam kodam ir tāds pats defektu profils kā cilvēka rakstītam, to nepārbaudot:** nepārbaudīts pieņēmums, kas var būt aktīvi nepareizs.
- **Pārskatīšanas dziļuma kluša erodēšana zem palielināta MI ģenerētā koda apjoma:** tēmas 2.9 zīmoga uzspiešanas risks, pastiprināts.
- **Šīs nobīdes uztvere kā vienreizējas korekcijas, nevis notiekošas bažas:** rīki un to pieņemšanas modeļi turpina attīstīties, un mērīšanas praksei jāiet kopsolī.
- **Salīdzināšana ar nozares salīdzinošajiem rādītājiem, nesaprotot, vai paši šie rādītāji ir nobīdījušies zem tāda paša spiediena:** riskē ar viltus relatīvā snieguma sajūtu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Pirms-MI metrikas tiek ziņotas nemainītas, bez apzināšanās, ka MI pieņemšana varētu būt ietekmējusi to derīgumu.
- **2. līmenis, Attīstība:** Pastāv zināma nobīdes apzināšanās, bet nav veikts sistemātisks esošās metriku kopas audits.
- **3. līmenis, Standartizācija:** Pilns metriku kopas audits ir veikts, ar pastiprinātām aizsargbarjerām un metrikām, dokumentētām kā ietekmētas vai izturīgas, visā organizācijā.
- **4. līmenis, Pārvaldība:** Defekti un kvalitātes rezultāti tiek aktīvi marķēti un izsekoti pēc MI palīdzības līmeņa, lai pārbaudītu, nevis pieņemtu, ka organizācijas vēsturiskās kvalitātes attiecības joprojām ir spēkā.
- **5. līmenis, Orķestrēšana:** Organizācijai ir nobriedusi, notiekoša prakse pārskatīt savas metrikas, MI rīkiem un pieņemšanas modeļiem turpinot attīstīties, un tā var norādīt uz konkrētiem pārvaldības lēmumiem, kas pieņemti proaktīvi, reaģējot uz šo nobīdi, nevis reaktīvi pēc problēmas parādīšanās.

## Idejas diskusijai

1. Kuras no mūsu pašreizējām metrikām visvairāk glaimotu komandai, kas intensīvi izmanto MI palīdzību, bet rada ne vairāk reālas vērtības?
2. Vai mūsu izvietošanas biežums ir pieaudzis kopš MI pieņemšanas un vai izmaiņu kļūmju īpatsvars ir kustējies līdzi?
3. Vai mēs marķējam kvalitātes rezultātus pēc MI palīdzības līmeņa un ko šie dati parādītu?
4. Vai mūsu pārskatīšanas kapacitāte iet kopsolī ar jebkādu MI ģenerētā koda apjoma pieaugumu?
5. Pret kuru nozares salīdzinošo rādītāju mēs pašlaik salīdzinām sevi un vai tas pats ir nobīdījies zem šī spiediena?

## Galvenie secinājumi

- Ģeneratīvais MI ir **paradigmas maiņa tajā, ko vairākas esošās metrikas mēra**, nevis pakāpeniska rīku izmaiņa; dažas metrikas kluši ir pārstājušas nozīmēt to, ko tās agrāk nozīmēja.
- **Aktivitātes un neapstrādātās izvades metrikas ir visvairāk pakļautas**; rezultātu metrikas (5. daļa) ir salīdzinoši izturīgas.
- **Pastipriniet aizsargbarjeras, īpaši izmaiņu kļūmju īpatsvaru**, proporcionāli ar MI atbalstītas izstrādes pieņemšanai.
- **Pārbaudiet, nevis pieņemiet, vai MI ģenerētam kodam ir atšķirīgs defektu profils** nekā cilvēka rakstītam, izmantojot marķētus izlaisto defektu datus.
- Uztveriet to kā **notiekošas, nevis vienreizējas pārvaldības bažas** (tēma 1.4), jo rīki un to pieņemšanas modeļi turpina attīstīties.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (uz rezultātiem balstītās mērīšanas pamats, kas šīs tēmas arguments saka kļūst svarīgāks, nevis mazāk svarīgs zem šīs nobīdes).
- GitHub pētījumi par MI pāru programmēšanu un izstrādātāju produktivitāti (nozares pētījumi par ar MI atbalstītas izstrādes izmērāmo ietekmi).
- Google Cloud DevOps Research and Assessment programma, [dora.dev](https://dora.dev/) (notiekošie DevOps stāvokļa pētījumi, kas pēdējos gados iekļauj MI pieņemšanas atradumus).
- *The Tyranny of Metrics*, Jerry Z. Muller (vispārīgs arguments par skepsi pret uz apjomu balstītām metrikām, tieši attiecināms, izvades apjomam kļūstot lētam).
