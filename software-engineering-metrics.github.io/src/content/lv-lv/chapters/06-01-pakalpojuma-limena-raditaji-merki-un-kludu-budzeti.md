# 6.1 Pakalpojuma līmeņa rādītāji, mērķi un kļūdu budžeti

## Pārskats un motivācija

**[Vietņu uzticamības inženierija](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, disciplīna, ko aizsāka Google un dokumentēja grāmatā *Site Reliability Engineering*, devusi vārdnīcu, uz ko šī tēma balstās tieši: **pakalpojuma līmeņa rādītājs (SLI)** ir tieši izmērīts pakalpojuma veselības signāls, pieprasījuma latentums, kļūdu līmenis, pieejamība. **Pakalpojuma līmeņa mērķis (SLO)** ir šī rādītāja mērķa diapazons, piemēram, 99,9% pieprasījumu izdodas 200 milisekunžu laikā. Un **kļūdu budžets** ir pieļautais iztrūkums, 0,1% pieprasījumu, kuriem ļauts neizdoties, uztverts nevis kā defekts, kas jāizskauž, bet kā tērējams resurss, ko var apzināti izmantot, lai uzņemtos risku: piegādātu riskantu izmaiņu, veiktu eksperimentu vai vienkārši pieņemtu, ka perfekta uzticamība nav ne sasniedzama, ne, pēc zināma punkta, vērta savu cenu.

Šī pēdējā ideja, kļūdu budžets kā tērējams resurss, nevis skaitlis, ko minimizēt līdz nullei, ir vienīgais svarīgākais jēdziens šajā tēmā un, iespējams, visā šajā daļā. Tā atrisina spriedzi, kas nomoka daudzas organizācijas: inženierija vēlas piegādāt funkcijas un uzņemties saprātīgus riskus; operācijas vēlas maksimālu stabilitāti. Bez kopīga, kvantificēta kļūdu budžeta tas kļūst par bezgalīgām, politiski uzlādētām sarunām. Ar to tas kļūst par vienkāršu, objektīvu noteikumu: tērējiet brīvi, kamēr budžets paliek, palēniniet un prioritizējiet stabilitātes darbu automātiski, kad tas ir izsmelts. Tas pārvērš filozofisku nesaskaņu aritmētiskā.

Lielām komandām SLO un kļūdu budžeti ir tas, kas padara uzticamību izmērāmu un sarunājamu, nevis nesasniedzamu, neizteiktu absolūtu, ko katra komanda kluši nespēj sasniegt, jūtoties neskaidri vainīga. Uzņēmumu organizācijas izmanto SLO, lai noteiktu skaidras, līgumiskas gaidas starp komandām un ar klientiem; valsts organizācijas, kas darbina kritisko publisko infrastruktūru, izmanto tos, lai noteiktu aizstāvamus, publiski pamatojamus uzticamības mērķus, nevis neiespējamu pilnības standartu, ko neviena reāla sistēma nevar uzturēt.

## Galvenie principi

- **100% uzticamība ir nepareizs mērķis gandrīz jebkurai sistēmai.** Tā parasti ir nesasniedzama, un tās dzīšanās pāri zināmam punktam aktīvi maina ātrumu pret neko, kas nozīmīgs lietotājam.
- **SLO vajadzētu atspoguļot to, ko lietotāji patiesi pamana un par ko rūpējas**, nevis patvaļīgu apaļu skaitli, kas izvēlēts, jo skan nomierinoši.
- **Kļūdu budžets pārvērš uzticamību par tērējamu resursu**, dodot gan inženierijai, gan operācijām kopīgu, objektīvu noteikumu, kad piegādāt ātri un kad palēnināties.
- **SLI jāmēra no lietotāja faktiskās pieredzes**, kur vien iespējams, ne tikai no iekšējās sistēmas pašziņotās veselības.
- **Kļūdu budžeta izsīkšana izraisa iepriekš noteiktu, saskaņotu reakciju**, nevis ad hoc strīdu katru reizi, kad tas notiek.

## Ieteikumi

### Izvēlieties SLI, kas atspoguļo patiesu lietotāja pieredzi

Atlasiet rādītājus, kas mērīti pēc iespējas tuvāk faktiskajai lietotāja pieredzei: pieprasījumu sekmības līmenis un latentums, mērīts pie malas vai slodzes balansētāja, nevis tikai iekšējās pakalpojuma veselības pārbaudes, kas var ziņot „vesels“, kamēr lietotāji piedzīvo reālas problēmas. SLI, kas mēra kaut ko, ko lietotājs nekad faktiski nepamana, iekšējā sastāvdaļa ir tehniski darbībā, kamēr kopējais pieprasījums joprojām neizdodas, mēra nepareizo lietu, lai cik viegli to varētu instrumentēt.

### Nosakiet SLO mērķi, balstoties uz to, kas lietotājiem faktiski vajadzīgs, nevis patvaļīgu apaļu skaitli

Pretojieties refleksam noteikt mērķi, piemēram, „99,99% darbspēja“, vienkārši tāpēc, ka tas skan iespaidīgi stingri. Tā vietā izpētiet, kādu uzticamības līmeni lietotāji patiesi pamana un par ko rūpējas, balstoties uz vēsturiskajiem incidentu datiem, lietotāju pētījumiem un pierādītajām izmaksām katra papildu uzticamības soļa sasniegšanai, jo pāreja no 99,9% uz 99,99% bieži maksā daudz vairāk inženierijas piepūles nekā pāreja no 99% uz 99,9%, par sarūkošu un galu galā niecīgu lietotājam uztveramu ieguvumu.

### Uztveriet kļūdu budžetu kā tērējamu resursu ar iepriekš noteiktu reakciju uz izsīkšanu

Aprēķiniet kļūdu budžetu tieši no SLO (99,9% pieejamības mērķis 30 dienās pieļauj aptuveni 43 minūtes atļautās dīkstāves) un izsekojiet tēriņus pret to nepārtraukti. Vienojieties, iepriekš un pirms jebkura konkrēta incidenta, kas notiek, kad budžets ir izsmelts: izplatīta, efektīva politika ir tāda, ka funkciju darbs tiek apturēts un komandas prioritāte automātiski nobīdās uz uzticamības darbu, līdz budžets atgūstas. Šis iepriekš noteiktais noteikums novērš vajadzību atkārtoti apstrīdēt kompromisu zem spiediena katra atsevišķa incidenta laikā.

### Izmantojiet kļūdu budžetu apzinātiem, informētiem riska lēmumiem

Vesels, netērēts kļūdu budžets nav kaut kas, ko uzkrāt; tā ir atļauja uzņemties saprātīgus riskus, piegādāt izmaiņu ar paaugstinātu, bet pieņemamu risku, veikt haosa inženierijas eksperimentu (māsas grāmatas `software-engineering-guide` haosa inženierijas tēma to aptver tieši) vai pieņemt riskantāku arhitektūras izmaiņu, jo budžets eksistē tieši tāpēc, lai to tērētu apzināti, nevis saglabātu neskartu. Kļūdu budžets, kas nekad netiek iztērēts, liecina vai nu par pārāk konservatīvu komandu, vai SLO, kas noteikts pārāk brīvi attiecībā pret faktiski sasniegto uzticamību, abi ir vērts izmeklēt.

### Periodiski pārskatiet un pārstrādājiet SLO, balstoties uz pierādījumiem, nevis inerci

Pirms gadiem noteikts SLO var vairs neatspoguļot pašreizējās lietotāju gaidas, sistēmas arhitektūru vai biznesa prioritātes. Pārskatiet SLO regulārā ritmā, pārbaudot vēsturiski sasniegto uzticamību, lietotāju atsauksmes un to, vai mērķis joprojām pārstāv jēgpilnu kompromisa punktu, nevis vai nu viegli sasniedzamu mērķi, ko varētu pastiprināt, lai ļautu lielāku ātrumu citur, vai nereālu, ko komanda faktiski ir atmetusi centienus sasniegt.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav formāla SLO (netieši „pēc iespējas uzticams“) | Nav pieskaitāmo izmaksu iestatīšanai | Bezgalīgas, nepamatotas sarunas starp ātrumu un stabilitāti; nav kopīga noteikuma |
| Centienu pilns, ļoti augsts SLO (99,99%+) | Signalizē nopietnību par uzticamību | Bieži nevajadzīgas izmaksas; sarūkoša atdeve pāri tam, ko lietotāji faktiski pamana |
| Uz pierādījumiem balstīts, uz lietotāja pieredzi pamatots SLO | Atspoguļo patiesu vērtību; aizstāvams un sasniedzams | Prasa reālus datus un analīzi, lai noteiktu pareizi |
| Kļūdu budžets ar iepriekš noteiktu reakciju uz izsīkšanu | Novērš ad hoc sarunas; objektīva, ātra lēmumu pieņemšana | Prasa organizatorisku atbalstu un disciplīnu, lai faktiski ievērotu iepriekš noteikto noteikumu |

Galvenā spriedze ir **centieni pret sasniedzamību**. Augsts, centienu pilns SLO šķiet kā nopietnības signāls par kvalitāti, bet uzticamības dzīšanās pāri tam, ko lietotāji faktiski pamana, maina reālu ātrumu pret patiesu ieguvumu, un nereāls mērķis, ko komanda nekad faktiski nesasniedz, māca visiem pārstāt uztvert SLO nopietni vispār. Atrisiniet spriedzi, pamatojot SLO faktiskos pierādījumos, ko lietotāji pamana, ko sistēma vēsturiski ir sasniegusi, ko maksā katrs papildu solis, nevis centienos vai vēlmē izskatīties stingram rezultātu kartē.

## Jautājumi apspriešanai ar komandu

1. **Vai mūsu pašreizējais SLO ir pamatots pierādījumos par to, ko lietotāji faktiski pamana, vai tas tika noteikts ar centieniem, jo augsts skaitlis šķita atbilstoši nopietns?** Izsekojiet pašreizējā mērķa izcelsmi, ja varat, un godīgi novērtējiet, vai tas atspoguļo reālu lietotāju pētījumu vai tikai inženierijas intuīciju.

2. **Vai mums ir iepriekš noteikta, saskaņota reakcija uz kļūdu budžeta izsīkšanu vai kompromiss tiek atkārtoti apstrīdēts katru reizi, kad tas notiek?** Ja godīga atbilde ir pēdējais, šo plaisu ir vērts aizvērt, pirms nākamais incidents piespiež strīdu zem spiediena.

3. **Vai mūsu kļūdu budžets kādreiz tiek faktiski tērēts apzināti, aprēķinātam riskam vai eksperimentam, vai tas tiek patērēts tikai nejauši caur incidentiem?** Budžets, kas nekad netiek apzināti iztērēts, varētu norādīt uz pārāk piesardzīgu komandu, kas palaiž garām likumīgas iespējas, kam budžets eksistē.

4. **Vai mūsu SLI tiek mērīti no patiesas lietotāja pieredzes vai no iekšējās sistēmas veselības, kas var neatspoguļot to, ko lietotāji faktiski sastop?** Pārbaudiet savu pašreizējo instrumentēšanu pret šo konkrēto atšķirību; tā ir izplatīta plaisa pat citādi nobriedušās uzticamības programmās.

5. **Kad mēs pēdējo reizi pārskatījām savu SLO pret pašreizējiem pierādījumiem un vai kaut kas ir mainījies, lietotāju gaidas, sistēmas arhitektūra, biznesa prioritātes, kas attaisnotu tā pārstrādāšanu?** Ja nevarat atcerēties nesenu pārskatīšanu, šī trūkšana pati par sevi ir vērta apspriešanas.

6. **Cik mums maksātu, inženierijas piepūlē, pacelt mūsu pašreizējo SLO par vienu papildu „deviņnieku“ uzticamībā un vai šīs izmaksas attaisnotu jebkāds patiess lietotāja ieguvums?** Šis konkrētais izmaksu un ieguvumu ietvarojums palīdz pamatot centienu pret sasniedzamības spriedzi reālos skaitļos, nevis abstraktā vēlmē.

## Nozaru skatījums

**Jaunuzņēmums.** Formāli SLO bieži ir nevajadzīgi ļoti agri, kad komanda var reaģēt uz uzticamības problēmām tieši un neformāli. Pieņemiet vismaz aptuvenu, neformālu SLO, tiklīdz jums ir reāli maksājoši klienti, kas ir atkarīgi no darbspējas, jo skaidra mērķa disciplīna, pat brīvi izsekota, palīdz prioritizēt uzticamības darbu pret funkciju spiedienu agrāk, nekā vairums jauno uzņēmumu iedomājas.

**Mazs uzņēmums.** Lielākā daļa moderno mitināšanas un novērojamības platformu ziņo pamata darbspējas un latentuma datus ar minimālu iestatīšanu; izmantojiet to, lai noteiktu vienkāršu, sasniedzamu SLO, nevis centienu pilnu, ko jūs reāli nevarat izsekot vai uz ko rīkoties ar ierobežotu operacionālo kapacitāti.

**Liels uzņēmums.** SLO šajā mērogā bieži ir pamatā līgumiskiem pakalpojuma līmeņa līgumiem ar reālām finansiālām sekām, kas padara uz pierādījumiem balstītu mērķu noteikšanu un disciplinētu kļūdu budžeta pārvaldību īpaši svarīgu. Ieguldiet patiesos uz lietotāja pieredzi pamatotos SLI, nevis ērtās iekšējās veselības pārbaudēs, un formāli noteiciet iepriekš noteikto izsīkšanas reakcijas politiku, ar vadības atbalstu, pirms tā ir vajadzīga zem spiediena.

**Valsts sektors.** Valsts sektora uzticamības mērķiem kritiskai infrastruktūrai dažkārt ir juridisks vai regulatīvs svars, un nereāls, nesasniegts mērķis, kas atklāts audita vai publiska incidenta laikā, ievērojami kaitē institucionālajai ticamībai. Nosakiet mērķus, balstoties uz patiesām, dokumentētām lietotāju un misijas vajadzībām, un esiet publiski caurspīdīgi par apzināto kompromisu, ko kļūdu budžets pārstāv, nevis netieši norādot uz nesasniedzamu pilnības standartu.

## Piemēri

**Uzņēmums.** Mākoņa glabātuves uzņēmums gadiem bija mērķējis uz „maksimālu darbspēju“ bez formāla SLO, kas noveda pie hroniskas, neatrisinātas spriedzes starp produkta komandu (kas vēlējās ātri piegādāt funkcijas) un infrastruktūras komandu (kas vēlējās maksimālu piesardzību), no jauna apstrīdētas katrā izlaiduma plānošanas sanāksmē. Formāla 99,95% pieejamības SLO pieņemšana ar skaidru kļūdu budžetu un iepriekš noteiktu politiku, funkciju darbs tiek apturēts automātiski, kad budžets ir izsmelts, pilnībā atrisināja atkārtoto sarunu: abas komandas redzēja to pašu skaitli un varēja vienoties par to pašu noteikumu, un uzņēmums ziņoja par izmērāmu piegādāto funkciju pieaugumu veselīga budžeta periodos kopā ar izmērāmu, apzinātu palēnināšanos divos periodos nākamā gada laikā, kad budžets patiesi tika izsmelts, tieši kā politika paredzēja.

**Valsts sektors.** Valsts laika dienesta publiskā brīdinājumu sistēma gadiem bija darbojusies zem neformālas gaidas „vienmēr pieejama“, bez dokumentēta mērķa un ar ievērojamu, neatrisinātu operacionālo stresu dežūru komandai, kas mēģināja izpildīt neizteiktu, faktiski neiespējamu standartu. Jaunpieņemts formāls SLO, 99,9% pieejamība ar skaidri paziņotu publisku kļūdu budžeta skaidrojumu, deva operāciju komandai skaidru, aizstāvamu atļauju plānot plānotos uzturēšanas logus budžeta robežās, ko iepriekšējā neizteiktā „vienmēr pieejama“ gaida bija padarījusi politiski grūti izdarīt pat tad, kad tas bija patiesi nepieciešams ilgtermiņa sistēmas veselībai. Publiska komunikācija, kas tieši izskaidro kļūdu budžeta jēdzienu, nevis to slēpj, tika uzņemta labvēlīgi kā godīgas, nobriedušas operacionālās prakses pazīme, nevis apņemšanās pret pakalpojuma kvalitāti vājināšana.

## Biznesa pamatojums: motivācija, ROI un TCO

SLO un kļūdu budžetu formālas pieņemšanas atdeve ir citādi bezgalīgu, politiski dārgu sarunu starp ātrumu un stabilitāti atrisināšana ar vienu, kopīgu, objektīvu noteikumu. Mākoņa glabātuves piemērs iepriekš to parāda konkrēti: gadiem ilga atkārtota, neatrisināta spriedze starp divām komandām tika atrisināta ar vienu formālu mērķi un iepriekš noteiktu politiku, atbrīvojot ievērojamu organizatorisko enerģiju, kas iepriekš gāja tā paša kompromisa atkārtotai apstrīdēšanai.

Kopējās īpašumtiesību izmaksas ietver analīzes piepūli, lai pareizi noteiktu uz pierādījumiem balstītu mērķi, un disciplīnu ievērot iepriekš noteikto izsīkšanas reakciju pat zem spiediena tik un tā piegādāt īpaši vēlamu funkciju. Šīs disciplīnas izmaksas ir reālas, bet tās ir daudz zemākas nekā pastāvīgās izmaksas par neatrisinātu, hronisku sarunu, kas patērē organizatorisko enerģiju katrā plānošanas ciklā bezgalīgi.

## Antimodeļi un lamatas

- **Centienu pilna SLO noteikšana bez pierādījumiem aiz tā:** rada nereālu mērķi, ko komanda pārstāj uztvert nopietni, vai nevajadzīgi dārgu, kas dzenas pēc ieguvuma, ko lietotāji nepamana.
- **Nav iepriekš noteiktas reakcijas uz kļūdu budžeta izsīkšanu:** piespiež to pašu grūto kompromisa strīdu zem spiediena katru reizi, kad tas notiek.
- **SLI mērīšana no iekšējās sistēmas veselības, nevis patiesas lietotāja pieredzes:** var ziņot „vesels“, kamēr lietotāji piedzīvo reālas problēmas.
- **Veselīga kļūdu budžeta nekad apzināta netērēšana:** var norādīt uz pārmērīgu piesardzību un palaistu garām likumīgu iespēju.
- **Mērķa noteikšana vienreiz un nekad tā nepārskatīšana:** SLO var kļūt novecojis, lietotāju gaidām, arhitektūrai un prioritātēm mainoties.
- **Kļūdu budžeta politikas uztvere kā neobligātas zem spiediena:** iepriekš noteikts noteikums, ko atceļ vienmēr, kad tas ir neērti, nesniedz reālu lēmumu pieņemšanas vērtību.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Uzticamības mērķi ir netieši vai centienu pilni, bez definēta formāla SLO, SLI vai kļūdu budžeta.
- **2. līmenis, Attīstība:** Dažiem pakalpojumiem ir neformāls SLO, bet SLI var neatspoguļot patiesu lietotāja pieredzi un nav iepriekš noteiktas izsīkšanas politikas.
- **3. līmenis, Standartizācija:** Uz pierādījumiem balstīti SLO ar patiesiem lietotāja pieredzes SLI un iepriekš noteiktu kļūdu budžeta izsīkšanas politiku ir konsekventi izveidoti visos kritiskajos pakalpojumos.
- **4. līmenis, Pārvaldība:** Kļūdu budžeti tiek aktīvi un apzināti tērēti aprēķinātai riska uzņemšanai, un SLO tiek pārskatīti un pārstrādāti regulārā, uz pierādījumiem balstītā ritmā.
- **5. līmenis, Orķestrēšana:** SLO un kļūdu budžeti ir integrēti visā organizācijā kā kopīgs, objektīvs mehānisms ātruma un stabilitātes līdzsvarošanai, un organizācija var norādīt uz konkrētiem lēmumiem, ko ietvars ļāva pieņemt, kurus nepamatota sarunāšana nebūtu atrisinājusi tikpat efektīvi.

## Idejas diskusijai

1. Vai mūsu pašreizējais SLO ir pamatots pierādījumos vai centienos?
2. Vai mums ir iepriekš noteikta reakcija uz kļūdu budžeta izsīkšanu, ko mēs faktiski ievērotu zem spiediena?
3. Kad mēs pēdējo reizi apzināti iztērējām veselīgu kļūdu budžetu aprēķinātam riskam?
4. Vai mūsu SLI mēra patiesu lietotāja pieredzi vai ērtas iekšējās veselības pārbaudes?
5. Cik mums maksātu pacelt savu SLO par vienu papildu „deviņnieku“ un vai šīs izmaksas būtu attaisnotas?

## Galvenie secinājumi

- **Pakalpojuma līmeņa rādītājs (SLI)** mēra patiesu lietotāja pieredzi; **pakalpojuma līmeņa mērķis (SLO)** ir tā uz pierādījumiem balstītais mērķis; **kļūdu budžets** ir apzināti tērējams pieļautais iztrūkums.
- **100% uzticamība parasti ir nepareizs mērķis**; pamatojiet savu SLO tajā, ko lietotāji patiesi pamana un ko patiesi maksā katrs papildu solis.
- Uztveriet kļūdu budžetu kā **tērējamu resursu ar iepriekš noteiktu izsīkšanas reakciju**, novēršot vajadzību atkārtoti apstrīdēt ātruma pret stabilitātes kompromisu zem spiediena katru reizi.
- Mēriet SLI no **patiesas lietotāja pieredzes**, ne tikai no ērtām iekšējām veselības pārbaudēm.
- **Periodiski pārskatiet un pārstrādājiet SLO**, balstoties uz pierādījumiem, jo novecojis mērķis zaudē savu noderīgumu, sistēmai un tās lietotājiem mainoties.

## Avoti un papildu literatūra

- *Site Reliability Engineering: How Google Runs Production Systems*, Betsy Beyer, Chris Jones, Jennifer Petoff un Niall Richard Murphy (red.) (pamattekts, kas definē SLI, SLO un kļūdu budžetus).
- *The Site Reliability Workbook*, Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara un Stephen Thorne (red.) (praktiski norādījumi SLO un kļūdu budžetu ieviešanai).
- *Implementing Service Level Objectives*, Alex Hidalgo (visaptveroša, uz praktiķiem vērsta rokasgrāmata SLO izstrādei un operacionalizēšanai).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (saistība starp uzticamības praksi un piegādes sniegumu).
