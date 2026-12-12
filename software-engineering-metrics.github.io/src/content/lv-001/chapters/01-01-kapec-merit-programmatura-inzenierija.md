# 1.1 Kāpēc mērīt programmatūras inženieriju

## Pārskats un motivācija

Programmatūras inženierija pretojas mērīšanai tā, kā ražošana nepretojas. Rūpnīcas līnija ražo identiskas vienības, tāpēc to skaitīšana pasaka kaut ko reālu. Programmatūras darbs rada unikālus artefaktus nepārtraukti mainīgu prasību apstākļos, tāpēc naivs skaits, kas aptver apņemšanās (commit), rindiņas vai slēgtās biļetes, gandrīz neko nepasaka par piegādāto vērtību. Šī plaisa starp programmatūras darba mērīšanas grūtībām un ļoti reālo vajadzību zināt, vai tam iet labi, ir vieta, kur dzīvo visa šī grāmata. Šī tēma ir par šīs plaisas godīgu aizvēršanu: nevis izlikties, ka programmatūras darbu var skaitīt kā priekšmetus, bet precīzi izprast, ko mērīšana inženierijas organizācijai var un nevar dot.

Mērīšana pastāv, lai atbildētu uz jautājumiem, uz kuriem organizācija citādi nevar droši atbildēt: vai mūsu piegāde kļūst ātrāka vai lēnāka, vai kvalitāte uzlabojas vai pasliktinās, vai inženieri izdeg, vai šis ieguldījums atmaksājas. Bez metrikām uz šiem jautājumiem atbild tas, kurš telpā runā pārliecinošāk, parasti vecākais vai pārliecinošākais klātesošais, un šī atbilde bieži ir kļūdaina. [Programmatūras inženierijas](https://en.wikipedia.org/wiki/Software_engineering) komandas, kas izlaiž mērīšanu, neizvairās no spriedumiem par savu darbību. Tās šos spriedumus vienkārši pieņem, balstoties uz sajūtām, anekdotēm un nesenības aizspriedumiem, nevis pierādījumiem.

Lielām komandām tas pārstāj būt vēlams un kļūst strukturāls. Seši cilvēki var dalīties garīgā modelī par to, kā iet, ikdienas sarunās. Sešsimt cilvēku nodaļa, izkaisīta pa laika joslām un uzņēmumvienībām, to nevar. Šādā mērogā kopīgs, uzticams skaitļu kopums ir vienīgais praktiskais aizstājējs neformālajai izpratnei, ko maza komanda iegūst par velti. Uzņēmuma vadībai metrikas vajadzīgas, lai sadalītu ieguldījumus starp desmitiem komandu, kas sacenšas par to pašu budžetu. Valsts inženierijas organizācijām metrikas vajadzīgas, lai parādītu likumdevējiem un sabiedrībai, ka piešķirtie līdzekļi radīja reālas spējas, nevis tikai aktivitāti. Abos gadījumos „mēs strādājām smagi“ nav pierādījums; pierādījums ir aizstāvams skaitlis.

## Galvenie principi

- **Mēriet, lai mācītos, nevis lai tiesātu.** Inženierijas metrikas galvenais mērķis ir informēt lēmumu, nevis novērtēt cilvēku vai komandu.
- **Skaitlis bez piesaistīta lēmuma ir dekors.** Ja neviens metrikas rādījums nemainītu to, ko darāt tālāk, tai nav vietas informācijas panelī.
- **Mērīšana ir līdzeklis, nevis mērķis.** Mērķis ir labāka programmatūra, kas piegādāta uzticamāk, ilgtspējīgas komandas veidota. Metrikas pastāv tikai šī mērķa apkalpošanai.
- **Katrai metrikai ir cena.** Instrumentēšana, pārskatīšanas laiks un uzvedības izkropļojumu risks, kas aprakstīts tēmā 1.2, visi kaut ko maksā. Metrikai šī cena ir jāatpelna.
- **Klusēšana ir arī lēmums.** Izvēle kaut ko nemērīt ir izvēle ar sekām, nevis neitrāla noklusējuma vērtība.

## Ieteikumi

### Sāciet no lēmuma, nevis informācijas paneļa

Pirms kaut ko instrumentējat, nosauciet lēmumu, ko metrika informēs. „Mēs vēlamies zināt, vai mūsu jaunais izvietošanas cauruļvads samazināja incidentu skaitu“ ir lēmumam veidots jautājums; „sekosim visam, ko rīks var eksportēt“ nav. Darbs atpakaļgaitā no lēmuma uztur metriku kopu mazu un katru elementu aizstāvamu, kad kāds jautā, kāpēc tas pastāv. Ja nevarat nosaukt lēmumu, ko metrika informētu, vēl neveidojiet to. Tēma 1.3 padziļina rezultātu pār izvadi versiju šai disciplīnai.

### Nodaliet diagnostisko lietojumu no vērtējošā

Metrika, ko izmanto sistēmas problēmas diagnosticēšanai (kāpēc mūsu izpildes laiks lēnām pieaug), uzvedas pilnīgi citādi nekā tā pati metrika, ko izmanto cilvēka vai komandas vērtēšanai (kam ir sliktākais izpildes laiks). Pirmā aicina izmeklēt un uzlabot. Otrā aicina slēpt un manipulēt, jo tagad skaitlim ir piesaistītas reputācijas vai finansiālas sekas. Nolemiet skaidri, rakstiski, kādam nolūkam metrika kalpo, un nekad nepieļaujiet, ka diagnostiska metrika slīd uz vērtējošu lietojumu, apzināti nepārvērtējot risku. Šī atšķirība šajā grāmatā atkārtojas nepārtraukti un ir formalizēta metriku hartas ne-mērķu sadaļā, kas aprakstīta tēmā 1.4.

### Uztveriet mērīšanu kā hipotēzi, nevis faktu

Metrika ir aizstājējs tam, kas jums patiesībā rūp, nevis pats tas. Izvietošanas biežums ir aizstājējs piegādes spējai, nevis pati piegādes spēja. Uztveriet katru metriku kā hipotēzi, kas tiek nepārtraukti pārbaudīta: vai šis skaitlis joprojām seko tam, kas mums rūp, vai pasaule ir pavirzījusies un atstājusi aizstājēju aiz sevis? Pārskatiet šo jautājumu pēc noteikta grafika, nevis pieņemiet, ka pirms diviem gadiem labi izvēlēta metrika joprojām ir labi izvēlēta šodien, īpaši, kad mainās rīki, komandas struktūra vai (skat. 7. daļu) paša darba raksturs.

### Padariet mērījumu trūkumu redzamu

Lielās organizācijās visriskantākā plaisa nav slikta metrika, bet joma, ko neviens nemēra vispār, jo to ir grūti instrumentēt: izstrādātāju pieredze, starpkomandu atkarību berze, institucionālo zināšanu erozija. Nosauciet šīs plaisas skaidri savā metriku hartā, nevis ļaujiet tām pēc noklusējuma palikt neredzamām. Organizācija, kas zina, ko tā nemēra un kāpēc, atrodas ievērojami stiprākā pozīcijā nekā tā, kas klusi aizmirsusi, ka šīs jomas pastāv.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Intensīva instrumentēšana, daudz metriku | Plaša redzamība, mazāk aklo zonu | Informācijas paneļa nogurums, lielāka manipulācijas virsma, augstākas uzturēšanas izmaksas |
| Minimālas, lēmumu vadītas metrikas | Fokuss, zems slogs, katra metrika aizstāvama | Risks palaist garām jaunu problēmu ārpus izvēlētās kopas |
| Metrikas tikai diagnosticēšanai | Veicina godīgu ziņošanu un izmeklēšanu | Vadība tomēr var tās neformāli izmantot vērtēšanai |
| Metrikas, kas saistītas ar individuālo vērtēšanu | Šķiet atbildīgi, viegli izskaidrot vadītājiem | Spēcīgs manipulācijas stimuls; kaitē uzticībai; parasti mēra nepareizo |

Galvenā spriedze ir **aptvērums pret fokusu**, un to saasina **diagnostika pret spriedumu**. Pārāk maz metriku, un jūs attīstāt aklās zonas, kas parādās tikai kā krīze; pārāk daudz, un neviens nevar rīkoties ne pēc vienas, kamēr katra, kurai piešķirat vērtējošu svaru, aicina uz izkropļojumiem. Atrisiniet to, sākot minimāli un lēmumu vadīti, pievienojot metriku tikai tad, kad to prasa konkrēts, nosaukts lēmums, un skaidri aizstāvot tikai diagnostisko robežu tēmas 1.4 pārvaldības darbā, nevis ļaujot tai pēc noklusējuma erodēt.

## Jautājumi apspriešanai ar komandu

1. **Kādu lēmumu katrai mūsu pašreizējā informācijas paneļa metrikai izraisītu labs un slikts rādījums?** Ja abi rādījumi noved pie vienas un tās pašas darbības vai vispār nekādas darbības, metrika ir dekors. Izejiet cauri savam informācijas panelim elements pa elementam un piespiediet godīgu atbildi katram. Šis vingrinājums regulāri uz pusi samazina uzpūstu informācijas paneli vienā sēdē, jo lielākā daļa haosa uzkrājas no metrikām, ko neviens nekad nenoņem, nevis no metrikām, ko kāds apzināti pievienoja iemeslam, kas joprojām ir spēkā.

2. **Kuras no mūsu metrikām tiek izmantotas diagnostiski, un kuras ir kluši kļuvušas vērtējošas?** Metrika, kas izveidota, lai izprastu sistēmas ierobežojumu, var nonākt lietošanā komandu vai personu ranžēšanai, neviens to apzināti nelemjot, bieži vien ar garāmejošu piezīmi pārskatīšanas sanāksmē, kas kļūst par ieradumu. Kad šī novirze notiek, skaitlis pārstāj būt uzticams, jo cilvēkiem tagad ir iemesls likt tam izskatīties labi, nevis būt precīzam. Nosauciet katras metrikas paredzēto lietojumu rakstiski un pārbaudiet pašreizējo praksi pret to.

3. **Ko mēs nemērām, jo to ir grūti instrumentēt, un cik mums šī plaisa izmaksā?** Bīstamākās aklās zonas ir tās, kas nekad nenonāk informācijas panelī tieši tāpēc, ka pretojas vieglai mērīšanai: starpkomandu atkarību berze, institucionālo zināšanu erozija vai trauslu apvedceļu klusā uzkrāšanās. Atnesiet sarakstu ar lietām, par kurām visi privāti uztraucas, bet neviens nesekot, un esiet godīgi, kāpēc.

4. **Ja mēs rīt izdzēstu šo metriku, kurš to pamanītu un ko tas zaudētu?** Metrika, kuras neviens nepietrūktu, ir metrika, kas neinformē nevienu lēmumu. Šis jautājums atklāj iedomības elementus, kas izdzīvo tikai inerces dēļ. Lielai organizācijai ar desmitiem komandu informācijas paneļu šī atlases disciplīna ir tikpat svarīga kā jaunu metriku pievienošanas disciplīna.

5. **Cik katras mūsu informācijas paneļa metrikas izveide un uzturēšana patiesībā maksā, ieskaitot inženierijas laiku aiz instrumentēšanas?** Metrikas nav bezmaksas. Cauruļvadi, informācijas paneļi un laiks, kas pavadīts skaitļa apspriešanai, visi nes atkārtotas izmaksas, ko ir viegli novērtēt par zemu, jo tās ir izkliedētas daudzos mazos uzdevumos, nevis vienā redzamā rindā. Atnesiet savu faktisko instrumentēšanas un uzturēšanas piepūli un salīdziniet to ar lēmumu vērtību no 1. jautājuma.

6. **Kur mērīšana ir kļuvusi par sprieduma aizstājēju un kur spriedums ir kļuvis par mērīšanas aizstājēju?** Abi kļūmju veidi ir reāli. Komanda, kas izlemj visu pēc informācijas paneļa, zaudē kontekstuālo spriedumu, kas pamana to, ko skaitlis palaiž garām; komanda, kas ignorē pieejamos datus par labu skaļākajai balsij telpā, atkārto tieši to problēmu, ar kuru šī tēma sākas. Mērķis ir metrikas, kas informē spriedumu, nevis aizstāj to.

## Nozaru skatījums

**Jaunuzņēmums.** Ar dažiem inženieriem lielāko daļu no tā, pret ko šī tēma brīdina, novirzi uz vērtējošu lietojumu, aklās zonas, informācijas paneļa uzpūšanos, ir viegli izvairīties, vienkārši tāpēc, ka visi runā katru dienu. Risks ir pretējs: pilnībā izlaist mērīšanu, jo tā šķiet slodze, ko komanda nevar atļauties. Izvēlieties divus vai trīs lēmumiem veidotus jautājumus (vai mēs piegādājam pietiekami ātri, vai kvalitāte noturas) un instrumentējiet tikai tos.

**Mazs uzņēmums.** Bez īpašas platformas vai datu komandas balstieties uz to, ko jūsu esošie rīki jau ziņo, nevis būvējiet pielāgotu instrumentēšanu. Maksājumu apstrādātāja informācijas panelis, atbalsta rīka atbildes metrikas un jūsu CI nodrošinātāja būvējumu vēsture parasti aptver svarīgākos lēmumus. Pretojieties kārdinājumam pirkt specializētu inženierijas analītikas platformu, pirms esat pierādījuši, ka rīkosieties pēc tās teiktā.

**Liels uzņēmums.** Galvenais risks ir metrikas, kas kluši novirzās no diagnostiska uz vērtējošu lietojumu, kāpjot augšup pa vadības slāņiem, un informācijas paneļi, kas aug uzkrāšanās ceļā, jo neviens nav atbildīgs par to atlasi. Pārvaldība (tēma 1.4) šādā mērogā nav izvēles. Standartizējiet definīcijas visās uzņēmumvienībās un iebūvējiet regulāru atcelšanas pārskatu pašā metriku programmā.

**Valsts sektors.** Metrikām šeit bieži ir likumā noteikts vai budžeta svars, kas palielina gan to pareizas izveides vērtību, gan nepareizas izveides cenu. Skaitlim, par kuru ziņo likumdevējam vai uzraudzības iestādei, vajadzīga dokumentēta metodoloģija, stabila definīcija pa atskaites periodiem un godīgums par tā ierobežojumiem. Uztveriet „mēs šobrīd to nemērām“ kā atbildi, kas, iespējams, jāaizstāv, nevis privātu neveiksmi, ko slēpt.

## Piemēri

**Uzņēmums.** Globāla apdrošināšanas uzņēmuma inženierijas organizācija bija izaugusi līdz vairāk nekā sešdesmit scrum komandām, katrai ar savu neformālo informācijas paneli, neviens nebija salīdzināms ar citu. Vadība nevarēja atbildēt uz pamatjautājumu: kurš no mūsu desmit stratēģiskajiem platformas ieguldījumiem patiesībā nodrošina ātrāku programmatūru. Risinājums nebija vairāk metriku, bet mazāk, labāku: organizācija definēja kopīgu, lēmumu vadītu DORA metriku kodolu (tēma 2.10), kas visur tika aprēķināts identiski no tiem pašiem cauruļvada datiem, atcēla četrdesmit komandu specifiskus informācijas paneļus un divu ceturkšņu laikā beidzot varēja salīdzināt ieguldījumu jomas uz kopīgas bāzes.

**Valsts sektors.** Valsts nodokļu iestādes digitālā pakalpojuma komandai uzraudzības komiteja bija prasījusi pierādīt atdevi no daudzgadu modernizācijas programmas. Komandas esošās metrikas bija pilnībā iekšējas un uz aktivitāti balstītas: pabeigtie stāsta punkti, slēgtie sprinti. Nekas no tā neatbildēja uz komitejas faktisko jautājumu. Tā vietā komanda izveidoja nelielu rezultātu metriku kopu: mediānais laiks iedzīvotāja iesniegšanas problēmas atrisināšanai, digitālā kanāla pieņemšanas līmenis un izlaisto defektu biežums jaunajā sistēmā, un ziņoja par tām katru ceturksni ar dokumentētu metodoloģiju. Komitejas jautājumi mainījās no „pierādiet, ka strādājat“ uz „kā mēs to atkārtosim nākamajā aģentūrā“, un tas ir rezultāts, ko labi izvēlētai metriku kopai vajadzētu radīt.

## Biznesa pamatojums: motivācija, ROI un TCO

Apzinātas mērīšanas atdeve ir lēmumu kvalitāte. Organizācija, kas var teikt ar pierādījumiem: „mūsu izpildes laiks uzlabojās par 30% pēc platformas ieguldījuma“, var aizstāvēt šo ieguldījumu, atkārtot to, kas strādāja, un pārtraukt to, kas nestrādāja. Organizācija, kas paļaujas uz anekdotēm, neko no tā nevar darīt droši un beigās atkārtoti strīdas par tiem pašiem argumentiem katrā budžeta ciklā, jo neviens nevar norādīt uz skaitli, kam uzticas abas puses.

Mērīšanas cena nav informācijas panelis. Tā ir nepārtraukta disciplīna: instrumentēšana, definīciju uzturēšana un periodiska atlase, ko iesaka šī tēma. Šīs kopējās īpašumtiesību izmaksas (TCO) ir reālas, bet pieticīgas, salīdzinot ar alternatīvas cenu, proti, lielas organizācijas daudzmiljonu tehnoloģiju lēmumiem, kas pieņemti, balstoties uz to, kurš telpā argumentēja pārliecinošāk. Metriku programmas atdeve nav pašas metrikas; tā ir to dēļ labāk pieņemtie lēmumi.

## Antimodeļi un lamatas

- **Mērīt visu, ko rīks eksportē:** pārvērš informācijas paneli par troksni un aicina manipulēt milzīgā virsmā bez atbilstošas lēmumu vērtības.
- **Metrikas bez nosaukta lēmuma:** dekors, kas maksā uzturēšanas pūles un nevienam nesaka neko darbināmu.
- **Klusa novirze no diagnostiska uz vērtējošu lietojumu:** vienīgais ātrākais veids, kā iznīcināt uzticību skaitlim.
- **Uztvert metriku kā faktu, nevis hipotēzi:** aizstājējs, kas bija pareizs pirms diviem gadiem, šodien var būt nepareizs, un neviens to nepārbauda.
- **Sajaukt sliktā skaitļa neesamību ar laba klātbūtni:** metrika, uz kuru nekad neskatāties, nevar pateikt, ka kaut kas nav kārtībā.
- **Mērīšanas spēju veidot, pirms nolemts, par ko lemt:** instrumentēšana, kas meklē jautājumu, nelietderīgi tērē reālu inženierijas laiku.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Metrikas, ja tās vispār pastāv, ir ad hoc, personiskas tam, kurš tās izveidoja, un neviens nevar pateikt, kādu lēmumu kāda no tām informē.
- **2. līmenis, Attīstība:** Dažām komandām pastāv pamata metriku kopa, galvenokārt nokopēta no sistēmas vai rīka noklusējumiem, bez skaidras saiknes ar lēmumu.
- **3. līmenis, Standartizācija:** Katrai sekotajai metrikai ir dokumentēts mērķis un skaidra diagnostiskā pret vērtējošo klasifikācija, konsekventi piemērota visā organizācijā.
- **4. līmenis, Pārvaldība:** Metrikas tiek pārskatītas pēc noteikta grafika pret lēmumiem, ko tās informē; metrikas, kas pārstāj atpelnīt savu vietu, tiek atceltas, un visa kopa tiek mērīta gan pēc izmaksām, gan pēc vērtības.
- **5. līmenis, Orķestrēšana:** Mērīšana ir dzīva spēja: organizācija regulāri identificē savas aklās zonas, pārbauda, vai tās aizstājēji joprojām seko realitātei, un uztver pašu metriku programmu kā kaut ko uzlabojamu, nevis tikai uzturamu.

## Idejas diskusijai

1. Kuru metriku mūsu informācijas panelī mums būtu visgrūtāk attaisnot saglabāt, ja šodien kāds jautātu?
2. Kādu lēmumu mēs pēdējā ceturksnī esam pieņēmuši, izmantojot metriku, nevis viedokli?
3. Kur mūsu organizācijā diagnostiska metrika ir kluši kļuvusi vērtējoša?
4. Ko mēs baidāmies mērīt un kāpēc?
5. Ja mūsu metriku programma rīt pazustu, kuri lēmumi kļūtu sliktāki?

## Galvenie secinājumi

- Mērīšana pastāv, lai kalpotu **lēmumiem**, nevis pati sev; metrika bez piesaistīta lēmuma ir dekors.
- Turiet **diagnostisko** lietojumu atsevišķi no **vērtējošā**, rakstiski, un sekojiet klusai novirzei starp tiem.
- Uztveriet katru metriku kā **hipotēzi** par to, ko tā pārstāv, nevis kā noskaidrotu faktu, un pārskatiet šo hipotēzi pēc grafika.
- Klusēšana, izvēle kaut ko nemērīt, pati ir lēmums ar sekām; padariet aklās zonas redzamas, nevis ļaujiet tām pēc noklusējuma palikt neredzamām.
- Metriku programmas kopējās izmaksas ir reālas; skaidri salīdziniet tās ar lēmumu vērtību, ko sniedz katra metrika.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (uz rezultātiem balstītas inženierijas mērīšanas pētnieciskais pamats).
- *How to Measure Anything*, Douglas W. Hubbard (vispārīga sistēma lietu kvantificēšanai, kas šķiet nemērāmas).
- *Measuring and Managing Performance in Organizations*, Robert D. Austin (pamatanalīze par disfunkciju, ko mērīšana var ienest organizācijā).
- *Thinking, Fast and Slow*, Daniel Kahneman (kognitīvie aizspriedumi, kas padara nepalīdzētu spriedumu par neuzticamu mērīšanas aizstājēju).
- Google DevOps Research and Assessment (DORA) programma, [dora.dev](https://dora.dev/) (notiekošais State of DevOps pētījums, uz kuru šī grāmata balstās visā tekstā).
