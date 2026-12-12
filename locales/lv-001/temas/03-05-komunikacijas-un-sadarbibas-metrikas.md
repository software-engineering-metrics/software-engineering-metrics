# 3.5 Komunikācijas un sadarbības metrikas

## Pārskats un motivācija

**Komunikācija un sadarbība** (Communication and collaboration), burts C SPACE ietvarā (tēma 3.1), mēra, kā informācija patiesi plūst starp cilvēkiem un komandām: cik atrodama ir dokumentācija, cik vienmērīgi zināšanas izplatās pa komandu, cik labi tiek koordinētas starpkomandu atkarības un kā jauni komandas locekļi ievadās kopīgās izpratnes plūsmā. Šī dimensija bieži ir vismazāk instrumentētā no piecām, tieši tāpēc, ka to ir grūtāk novērot nekā piegādes datus un tā ir mazāk personiska nekā apmierinātības dati, un šī plaisa ir kļūda, jo pārrāvumi šeit bieži ir to problēmu pirmcēlonis, kas parādās, nepareizi attiecinātas, katrā citā dimensijā.

Pieaugošs izmaiņu kļūmju īpatsvars (tēma 2.10), kas izskatās pēc testēšanas problēmas, dažkārt patiesībā ir komunikācijas problēma: komanda, kas nezināja par atkarības izmaiņām, līdz tā salūza produkcijā. Krītoša apmierinātības tendence (tēma 3.2), kas izskatās pēc darba slodzes problēmas, dažkārt patiesībā ir izolācijas problēma: inženieris, kas ir kluši izslēgts no sarunām, kur tiek pieņemti lēmumi. Šīs tēmas galvenais arguments ir tāds, ka komunikācija un sadarbība ir pelnījušas tiešu mērīšanu tieši tāpēc, ka to kļūmes maskējas par citām problēmām, un komanda, kas dzenas pēc nepareiza pirmcēloņa, izšķērdē reālu piepūli, labojot nepareizo lietu.

Lielām komandām šī dimensija kļūst strukturāli grūtāk uzturama tieši tad, kad tā kļūst svarīgāka. Piecu cilvēku komandas koordinācija notiek caur ikdienas tuvumu un gandrīz nevajag apzinātu mērīšanu; piecsimt cilvēku organizācija, kas izkaisīta pa laika joslām un biznesa vienībām, ir atkarīga no dokumentācijas, atrodamības un starpkomandu koordinācijas mehānismiem, kas ir apzināti jāprojektē un aktīvi jāuzrauga, jo neformālie kanāli, kas darbojās mazā mērogā, vienkārši nesniedzas tik tālu.

## Galvenie principi

- **Komunikācijas pārrāvumi bieži maskējas par citām problēmām.** Kvalitātes vai apmierinātības problēmai var būt sadarbības pirmcēlonis.
- **Šo dimensiju visgrūtāk instrumentēt automātiski**, un kārdinājums ir to pilnībā izlaist; pretojieties šim kārdinājumam apzināti.
- **Zināšanu koncentrācija ir izmērāms risks, ne tikai neskaidras bažas.** Izsekojiet, cik šauri tiek turētas kritiskās zināšanas.
- **Starpkomandu atkarību berze bieži ir neredzama iesaistītajām komandām**, līdz kāds to izmēra tieši.
- **Ievadīšanas ātrums ir tiešs, izmērāms aizstājējs tam, cik labi kopīgā izpratne organizācijā patiesi plūst.**

## Ieteikumi

### Mēriet zināšanu koncentrāciju tieši

Izsekojiet, cik cilvēku var kompetenti pārskatīt, mainīt vai ekspluatēt katru kritisko sistēmas komponentu: komponents ar tikai vienu kvalificētu personu ir **[autobusa faktors](https://en.wikipedia.org/wiki/Bus_factor)** (bus factor) viens, smags un bieži neredzams risks (grāmatas māsas grāmatas `software-engineering-guide` tēma par ilgdzīvojošu sistēmu uzturēšanu to aptver dziļāk). Versiju kontroles autorības dati, apvienoti ar dežūru rotācijas ierakstiem, var automātiski atklāt šo koncentrāciju: meklējiet komponentus, kur viens autors vai viens dežūrējošais reaģētājs veido nesamērīgu daļu no izmaiņām vai incidentu reakcijām nozīmīgā periodā.

### Mēriet starpkomandu atkarību berzi ar tiešu signālu

Izsekojiet, cik ilgi starpkomandu pieprasījums, nepieciešama API izmaiņa, kopīgas bibliotēkas atjauninājums, koordinēts laidiens, aizņem no pacelšanas līdz atrisināšanai, pēc būtības līdzīgi cikla laika sadalīšanai tēmā 2.6, bet piemērots konkrēti starpkomandu, nevis iekškomandu koordinācijai. Komanda, kas konsekventi gaida nedēļām uz atkarību, kas pieder citai komandai, ir sadarbības problēma, kas tīri neparādīsies nevienas komandas pašas iekšējās piegādes metrikās.

### Izmantojiet dokumentācijas atrodamību, ne tikai dokumentācijas esamību, kā signālu

Wiki, pilna ar novecojušām vai neatrodamām lapām, nav labas komunikācijas pierādījums tikai tāpēc, ka saturs tehniski pastāv kaut kur. Kur iespējams, izsekojiet, cik bieži dokumentācija tiek faktiski atvērta, cik bieži jauns komandas loceklis ziņo, ka nevarēja atrast nepieciešamo atbildi, vai cik bieži viens un tas pats jautājums tiek atkārtoti uzdots tērzēšanas kanālā, jo atbilde, kaut arī dokumentēta, nebija atrodama. Tas tieši savieno dokumentācijas kvalitāti (tēma 4.6) ar šīs dimensijas sadarbības bažām.

### Izsekojiet ievadīšanas laiku līdz produktīvam ieguldījumam kā tiešu aizstājēju

Laiks no jauna komandas locekļa pievienošanās līdz viņa pirmajam jēgpilnam, neatkarīgam ieguldījumam ir spēcīgs, praktisks aizstājējs tam, cik labi kopīgā izpratne organizācijā patiesi plūst: komanda, kur zināšanas dzīvo pilnībā cilvēku galvās, ievadās lēni un neparedzami; komanda ar patiesi labu dokumentāciju, skaidru īpašumtiesību piederību un pieejamu mentorēšanu ievadās ātrāk un konsekventāk. Izsekojiet šo metriku skaidri un uztveriet garu vai ļoti mainīgu ievadīšanas laiku kā sadarbības signālu, ne tikai cilvēkresursu jautājumu.

### Periodiski kartējiet faktiskos komunikācijas tīklus, ne tikai organizācijas shēmas

Organizācijas shēma apraksta, kas ir paredzēts, ka atskaitās kam; tā reti apraksta, kas patiesībā runā ar ko, lai paveiktu darbu. Periodiska, viegla komunikācijas modeļu analīze, koda pārskatīšanas tīkli (kas pārskata kura darbu) vai sapulču apmeklējuma pārklājums, var atklāt reālu sadarbības struktūru, kas ievērojami atšķiras no formālās organizācijas shēmas, bieži atklājot neformālu vājo posmu (viens cilvēks, caur kuru visi maršrutē) vai izolētu kabatu (apakškomanda, kas ir izslīdējusi no plašākas informācijas plūsmas), kas citādi paliktu neredzams.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav tiešas sadarbības mērīšanas | Zemas pieskaitāmās izmaksas | Pirmcēloņi tiek nepareizi attiecināti uz citām dimensijām; riski paliek neredzami |
| Zināšanu koncentrācijas izsekošana | Tieši atklāj reālu, smagu risku (autobusa faktors) | Prasa apvienot datus no vairākām sistēmām (versiju kontrole, dežūras) |
| Starpkomandu atkarību berzes izsekošana | Atklāj koordinācijas problēmas, kas neredzamas nevienā komandā | Vajag apzinātu instrumentēšanu; nav automātiski no esošajiem rīkiem |
| Komunikācijas tīklu kartēšana | Atklāj reālo, neformālo struktūru aiz organizācijas shēmas | Var šķist uzmācīga, ja netiek apstrādāta ar tādu pašu rūpību kā apmierinātības dati |

Galvenā spriedze ir **instrumentēšanas grūtības pret diagnostikas vērtību**. Šo dimensiju ir patiesi grūtāk mērīt automātiski nekā piegādes vai aktivitātes datus, un tieši šīs grūtības ir iemesls, kāpēc daudzas organizācijas to izlaiž, kaut arī tās kļūmes bieži ir slēptais pirmcēlonis problēmām, kas attiecinātas uz citām dimensijām. Atrisiniet spriedzi, sākot ar augstākās vērtības, vieglāk risināmajiem signāliem, zināšanu koncentrāciju un starpkomandu atkarību berzi, abus var atvasināt lielā mērā no esošajiem versiju kontroles un problēmu izsekošanas datiem, pirms mēģināt ambiciozāku komunikācijas tīklu analīzi.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs zinām savu autobusa faktoru katram kritiskajam sistēmas komponentam vai uzzinātu tikai ar sāpīgu pieredzi, kad vienīgais cilvēks, kas to saprot, nav pieejams?** Izvelciet versiju kontroles un dežūru datus par savām kritiskākajām sistēmām un godīgi pārbaudiet, cik koncentrētas zināšanas faktiski ir.

2. **Cik ilgi parasti aizņem starpkomandu atkarības pieprasījuma atrisināšana un vai kāda iesaistītā komanda būtu pamanījusi šo berzi bez apzinātas mērīšanas?** Izvēlieties nesenu starpkomandu atkarību un izsekojiet tās faktisko laika grafiku; atbilde bieži ir ilgāka un mazāk redzama iesaistītajiem, nekā abas komandas pieņēma.

3. **Kad mums nesen bija kvalitātes vai apmierinātības problēma, vai komunikācijas vai sadarbības pārrāvums varēja būt daļa no patiesā pirmcēloņa?** Paskatieties atpakaļ uz nesenu incidentu vai apmierinātības kritumu un uzdodiet šo jautājumu konkrēti, nevis pieņemiet pirmo, acīmredzamāko skaidrojumu.

4. **Cik ilgi jaunam komandas loceklim aizņem pirmo jēgpilno, neatkarīgo ieguldījumu un cik šis laiks atšķiras starp cilvēkiem?** Ilgs vai ļoti mainīgs ievadīšanas laiks ir tiešs, izmērāms simptoms tam, cik labi kopīgā izpratne jūsu komandā patiesi plūst.

5. **Vai mūsu neformālais komunikācijas tīkls atbilst mūsu formālajai organizācijas shēmai vai ir attīstījies slēpts vājais posms vai izolēta kabata, ko neviens nav nosaucis?** Ja jūs nekad neesat to apskatījuši tieši, šī trūkums pats par sevi ir vērts apspriest.

6. **Vai mūsu dokumentācija patiešām ir atrodama vai tā tikai pastāv kaut kur, kur to grūti atrast?** Pajautājiet nesen pievienojušamies komandas loceklim vai apzināti mēģiniet atbildēt uz reālu jautājumu, izmantojot tikai savus dokumentētos resursus, un paskatieties, kā pieredze patiesi noritēja.

## Nozaru skatījums

**Jaunuzņēmums.** Komunikācija notiek dabiski caur tuvumu un ikdienas sarunu mazā komandā, un formāla mērīšana parasti ir nevajadzīga. Risks, ko vērot, ir autobusa faktors, kas bīstami koncentrējas, komandai augot pāri izmēram, kur neformālā osmoze vēl sasniedz ikvienu, bieži ap astoņiem līdz divpadsmit cilvēkiem.

**Mazs uzņēmums.** Vienkārša, periodiska, godīga saruna, „kurš ir vienīgais cilvēks, kas saprot šo sistēmu“, bieži atklāj kritiskākos zināšanu koncentrācijas riskus bez formālas instrumentēšanas nepieciešamības. Vispirms prioritizējiet divu vai trīs trauslāko, visvairāk koncentrēto zināšanu jomu dokumentēšanu.

**Liels uzņēmums.** Starpkomandu atkarību berze un zināšanu koncentrācija abas šeit mērogojas slikti, jo vairāk komandu nozīmē vairāk koordinācijas virsmas laukuma un vairāk kritisku sistēmu, kas var nonākt saraujošas ilggadēju ekspertu kopas īpašumā. Ieguldiet apzināti instrumentēšanā, ko šī tēma iesaka, jo neformāla apziņa patiesi nevar aptvert organizāciju šajā mērogā.

**Valsts sektors.** Ilgdzīvojošas sistēmas un ilgi darbinieku darba stāži, kas ir izplatīti valsts sektora organizācijās, var radīt smagu autobusa faktora risku, kas slēpjas aiz šķietamas stabilitātes, jo sistēma, kas nav mainījusi rokas desmit gadus, var būt pilnībā atkarīga no viena vai diviem cilvēkiem, kas tuvojas pensijai. Uztveriet zināšanu koncentrācijas mērīšanu kā darbības nepārtrauktības jautājumu, ne tikai inženierijas smalkumu.

## Piemēri

**Uzņēmums.** Loģistikas uzņēmuma platformas komanda atklāja, tikai pēc kritiska incidenta galvenā inženiera atvaļinājuma laikā, ka galvenajam maršrutēšanas algoritmam bija efektīvs autobusa faktors viens: versiju kontroles vēsture parādīja, ka viena persona bija uzrakstījusi vairāk nekā 90% no komponenta nesenajām izmaiņām, un dežūru rotācijas ieraksts parādīja, ka tā pati persona bija personīgi atrisinājusi katru saistīto incidentu iepriekšējos divos gados. Komanda ieviesa apzinātu zināšanu izplatīšanas programmu, pāru sesijas un saistīto incidentu īpašumtiesību rotāciju, un turpmākā analīze astoņus mēnešus vēlāk parādīja, ka autobusa faktors bija pieaudzis līdz četriem, ar sākotnējo inženieri atbrīvotu jaunam, augstākas sviras darbam, nevis paliekošu pastāvīgu vienīgo kļūmes punktu.

**Valsts sektors.** Štata pabalstu aģentūras inženierijas komanda pirmo reizi izmērīja starpkomandu atkarību berzi pēc atkārtotiem, neformāli pamanītiem kavējumiem kopīgajā tiesību pārbaudes pakalpojumā. Dati parādīja, ka mediānais gaidīšanas laiks uz atkarības izmaiņu no kopīgā pakalpojuma komandas bija vienpadsmit dienas, daudz ilgāk, nekā abas komandas bija pieņēmušas, kad neformāli jautātas, un pirmcēlonis izrādījās neskaidrs, nedokumentēts pieprasījumu process, nevis jebkāds kapacitātes trūkums. Skaidra, vienkārša pieprasījumu procesa un apņēmības ņemta atbildes laika mērķa publicēšana kopīgajam pakalpojumam novirzīja mediāno gaidīšanu zem divām dienām vienā ceturksnī, bez papildu personāla nepieciešamības.

## Biznesa pamatojums: motivācija, ROI un TCO

Komunikācijas un sadarbības tiešas mērīšanas atdeve ir pirmcēloņu pieķeršana, ko citas dimensijas nepareizi attiecina: kvalitātes problēma, kas izskatās pēc testēšanas plaisas, bet patiesībā ir komunikācijas pārrāvums, izšķērdē piepūli, kad komanda mēģina to labot, pievienojot vairāk testu, nevis labojot pamatā esošo koordinācijas kļūmi. Autobusa faktora piemērs iepriekš parāda šīs atdeves visspilgtāko versiju: organizācija, kas atklāj un proaktīvi novērš smagu zināšanu koncentrācijas risku, izvairās no katastrofālajām atklāšanas izmaksām faktiskas krīzes laikā, kad vienīgais cilvēks, kas saprata kritisku sistēmu, patiesi nav pieejams.

Kopējās īpašumtiesību izmaksas galvenokārt ir instrumentēšanas piepūle, apvienojot versiju kontroles, dežūru un problēmu izsekošanas datus veidos, kas nav automātiski no kastes, plus periodiska disciplīna skaidri pārskatīt zināšanu koncentrāciju un atkarību berzi. Šīs izmaksas ir pieticīgas salīdzinājumā ar patiesas autobusa faktora krīzes vai hroniskas, neatrisinātas starpkomandu koordinācijas kļūmes izmaksām.

## Antimodeļi un lamatas

- **Šīs dimensijas izlaišana, jo to ir grūti instrumentēt automātiski:** atstāj pirmcēloņus nepareizi attiecinātus uz citām, vieglāk izmērāmām dimensijām.
- **Organizācijas shēmas uztveršana kā precīzas ainas par reāliem komunikācijas modeļiem:** bieži nepareizi, un plaisa ir tieši tur, kur dzīvo slēptie vājie posmi.
- **Autobusa faktora ignorēšana, līdz krīze piespiež atklājumu:** vienīgais nodarīgākais kļūmes režīms, pret ko šī tēma brīdina.
- **Pieņēmums, ka dokumentācijas esamība ir vienāda ar dokumentācijas lietderību:** novecojis vai neatrodams saturs sniedz maz reālas komunikācijas vērtības.
- **Starpkomandu berzes mērīšana, bet nerīkošanās pēc skaidra, labojama pirmcēloņa atrašanas:** izšķērdē diagnostikas ieguldījumu.
- **Lēnas, mainīgas ievadīšanas uztveršana tikai kā cilvēkresursu jautājuma, nevis inženierijas sadarbības signāla:** palaiž garām patiesi noderīgu, izmērāmu aizstājēju.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Komunikācija un sadarbība netiek mērīta vispār; autobusa faktors un starpkomandu berze tiek atklāti tikai caur krīzi.
- **2. līmenis, Attīstība:** Pastāv zināma neformāla izpratne par zināšanu koncentrāciju, bet nav konsekventas mērīšanas vai proaktīvas izmeklēšanas.
- **3. līmenis, Standartizācija:** Autobusa faktors un starpkomandu atkarību berze tiek mērīti konsekventi kritiskām sistēmām un kopīgiem pakalpojumiem visā organizācijā.
- **4. līmenis, Pārvaldība:** Komunikācijas tīklu kartēšana periodiski atklāj slēptus vājos posmus un izolētas kabatas, un ievadīšanas laiks tiek izsekots kā tiešs aizstājējs kopīgās izpratnes veselībai.
- **5. līmenis, Orķestrēšana:** Organizācija proaktīvi samazina zināšanu koncentrācijas risku un starpkomandu berzi, pirms tie izraisa incidentus, un var norādīt uz konkrētām intervencēm, apzinātu zināšanu izplatīšanu, noskaidrotiem atkarību procesiem, kas izmērāmi uzlaboja šo dimensiju.

## Idejas diskusijai

1. Kāds ir mūsu autobusa faktors mūsu vienai kritiskākajai sistēmai, godīgi?
2. Kura starpkomandu atkarība pēdējā ceturksnī radīja visvairāk berzes un vai mēs to izmērījām?
3. Vai jauns komandas loceklis atrastu mūsu dokumentāciju vai tikai atklātu, ka tā tehniski pastāv kaut kur?
4. Vai mūsu neformālais komunikācijas tīkls atbilst mūsu organizācijas shēmai?
5. Kurai kvalitātes vai apmierinātības problēmai varētu būt sadarbības pirmcēlonis, ko mēs neesam izmeklējuši?

## Galvenie secinājumi

- Komunikācijas un sadarbības kļūmes bieži **maskējas par citām problēmām**; pirmcēlonis, kas nepareizi attiecināts uz nepareizu dimensiju, izšķērdē piepūli.
- Izsekojiet **zināšanu koncentrāciju (autobusa faktoru)** tieši, izmantojot versiju kontroles un dežūru datus, nevis gaidot, kad krīze to atklās.
- Mēriet **starpkomandu atkarību berzi** skaidri; tā parasti ir neredzama iesaistītajām komandām, līdz tiek izmērīta.
- Izmantojiet **ievadīšanas laiku līdz produktīvam ieguldījumam** kā tiešu, praktisku aizstājēju tam, cik labi kopīgā izpratne plūst.
- Periodiski kartējiet **reālos komunikācijas tīklus**, jo tie bieži ievērojami atšķiras no formālās organizācijas shēmas.

## Avoti un papildu literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck un Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Team Topologies*, Matthew Skelton un Manuel Pais (komandu mijiedarbības režīmi un starpkomandu atkarību dizains).
- *Peopleware: Productive Projects and Teams*, Tom DeMarco un Timothy Lister (neformālās komunikācijas struktūras un to ietekme uz produktivitāti).
- Conway, Melvin E., "How Do Committees Invent?" (1968): Konveja likuma izcelsme, par saistību starp komunikācijas struktūru un sistēmas struktūru.
