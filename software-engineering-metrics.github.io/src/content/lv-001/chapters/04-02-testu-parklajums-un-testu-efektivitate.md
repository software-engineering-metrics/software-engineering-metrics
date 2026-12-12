# 4.2 Testu pārklājums un testu efektivitāte

## Pārskats un motivācija

**[Testu pārklājums](https://en.wikipedia.org/wiki/Code_coverage)** (test coverage) mēra koda procentu, ko izpilda testu komplekts: rindu pārklājums, zaru pārklājums vai stingrākais ceļu pārklājums. Tā ir viena no visplašāk izsekotajām metrikām visā šajā grāmatā, lēta aprēķināt, viegli vizualizēt kā vienu procentu un tāpēc viena no visbiežāk manipulētajām, tieši tā, kā tēma 1.2 prognozē jebkurai metrikai, kas kļūst par mērķi. Testu komplekts var sasniegt augstu pārklājumu, verificējot gandrīz neko jēgpilnu, jo pārklājums mēra, vai kods tika izpildīts testa laikā, nevis vai tests patiesi pārbaudīja, ka kods uzvedās pareizi.

Šī plaisa starp pārklājumu un patiesu testu efektivitāti nav neliela zemsvītras piezīme; tā ir šīs tēmas centrālā problēma. Tests, kas izsauc funkciju un neapgalvo neko par tās rezultātu, palielina pārklājumu identiski testam, kas rūpīgi verificē funkcijas uzvedību pa robežgadījumiem. Labojums, ko šī tēma iesaka, **mutāciju testēšana** (mutation testing), apzināti ievieš mazas, mākslīgas kļūdas kodā un pārbauda, vai testu komplekts tās patiesi pieķer, ir tiešā atbilde uz šo plaisu, un šī tēma uztver to kā pārklājuma nepieciešamo papildinājumu, nevis izvēles piedevu.

Lielām komandām pārklājuma mērķi bieži tiek pieņemti organizācijas mērogā kā kvalitātes vārti, tieši tāda veida stimulēta, augstas redzamības metrika, par kuru tēma 1.2 brīdina, ka tā ir visvairāk pakļauta manipulācijai. Uzņēmumu un valsts organizācijas, kas nosaka vispārēju pārklājuma procenta prasību bez savienotas efektivitātes pārbaudes, faktiski stimulē tieši to sliekšņa manipulācijas modeli, ko šī grāmata apraksta: triviāli testi, kas rakstīti tikai, lai sasniegtu skaitli, bez atbilstoša faktiskās defektu novēršanas uzlabojuma.

## Galvenie principi

- **Pārklājums mēra izpildi, nevis verifikāciju.** Rinda, ko izpilda tests, neko nesaka par to, vai tests pārbaudīja kaut ko jēgpilnu par to.
- **Pārklājuma mērķis bez efektivitātes pārbaudes ir mācību grāmatas Goodharta likuma situācija** (tēma 1.2): skaitlis uzlabojas, kamēr patiesā kvalitāte ne.
- **Mutāciju testēšana ir pārklājuma nepieciešamais papildinājums**, nevis aizstājējs; izmantojiet abus kopā.
- **Pārklājums ir noderīgāks kā grīda nekā kā mērķis, ko maksimizēt.** Zems skaitlis atklāj patiesi netestētu kodu; dzīšanās pēc 100% bieži rada samazinošu vai negatīvu atdevi.
- **Kritiskā ceļa pārklājums ir svarīgāks par vienmērīgu, vispārēju pārklājumu.** Ne viss kods nes vienādu risku, ja tas neizdodas.

## Ieteikumi

### Izmantojiet pārklājumu, lai atrastu netestētu kodu, nevis kā mērķi maksimizēšanai

Uztveriet pārklājuma pārskatu galvenokārt kā karti tam, kam vispār nav testa, kas ir patiesi noderīga informācija, nevis kā rādītāju, ko spiest uz 100%. Kods ar nulles pārklājumu ir reāla plaisa, ko vērts aizvērt; pārklājuma palielināšanas no 85% uz 95% robežvērtība parasti ir daudz zemāka un bieži nav vērta pūļu, ko tā prasa, īpaši, ja šīs pūles rada zemas vērtības testus tikai, lai sasniegtu augstāko skaitli.

### Savienojiet katru pārklājuma mērķi ar mutāciju testēšanu

**Mutāciju testēšanas** rīki automātiski ievieš mazas kļūdas jūsu kodā, apgriežot salīdzināšanas operatoru, mainot robežnosacījumu, un tad palaiž jūsu testu komplektu pret katru mutēto versiju. Testu komplekts, kas „nogalina“ (neiztur pret) lielāko daļu mutantu, patiesi verificē uzvedību; testu komplekts ar augstu rindu pārklājumu, bet zemu mutantu nogalināšanas līmeni izpilda kodu, jēgpilni to nepārbaudot. Šī savienošana ir vienīgā efektīvākā aizsargbarjera pret pārklājuma mērķa manipulāciju, un šī grāmata to iesaka kā standarta praksi, nevis uzlabotu vai izvēles paņēmienu.

### Vispirms prioritizējiet pārklājumu un mutāciju testēšanu kritiskajos ceļos

Ne viss kods nes vienādu risku. Maksājumu apstrādes ceļš, autentifikācijas pārbaude vai datu migrācijas skripts ir pelnījis daudz stingrāku testēšanu nekā reti izmantots administratīvs pārskats. Nevis dzenoties pēc vienmērīga pārklājuma visā koda bāzē, identificējiet savus augstākā riska, augstāko seku koda ceļus un vispirms koncentrējiet gan pārklājuma, gan mutāciju testēšanas piepūli tur, pieņemot zemāku pārklājumu patiesi zema riska kodam kā apzinātu, informētu kompromisu, nevis aizmirstību.

### Vērojiet konkrētus pārklājuma manipulācijas modeļus

Visbiežākie veidi, kā pārklājums tiek manipulēts, kad tas kļūst par mērķi, ietver: testus, kas izsauc funkciju, bet neapgalvo neko jēgpilnu par rezultātu (tēmas 1.2 sliekšņa manipulācija, piemērota šai metrikai), neizturošu testu atspējošanu vai dzēšanu, nevis pamatā esošās problēmas labošanu, un grūti testējama koda pilnīgu izslēgšanu no pārklājuma aprēķina, nevis risināšanu, kāpēc to ir grūti testēt. Periodiski auditējiet testu paraugu tieši, lasot to faktiskos apgalvojumus, nevis uzticoties tikai pārklājuma procentam.

### Nosakiet pārklājuma grīdu, nevis griestus savā CI cauruļvadā

Konfigurējiet savu būvēšanas cauruļvadu, lai tas neizdotos, ja pārklājums nokrītas zem saskaņotas grīdas jaunam kodam, novēršot regresiju, nevis prasot katrai izmaiņai celt kopējo skaitli augstāk. Šī atšķirība ir svarīga: grīda aizsargā pret atkāpšanos, neradot to pašu nerimstošo augšupvērsto spiedienu, kas rada zemas vērtības testus, kas rakstīti tikai, lai pabīdītu skaitli tālāk uz augšu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Tikai pārklājuma procents | Lēts, vienkāršs, plaši atbalstīts rīkos | Viegli manipulējams; mēra izpildi, nevis verifikāciju |
| Pārklājums plus mutāciju testēšana | Verificē, ka testi patiesi pārbauda uzvedību, pretojas manipulācijai | Skaitļošanas ziņā dārgāks; prasa rīku ieguldījumu |
| Vienmērīgs pārklājuma mērķis pa koda bāzi | Vienkārši formulēt un ieviest | Izšķērdē piepūli zema riska kodam; nepietiekami iegulda attiecībā pret risku citur |
| Uz risku balstīts, kritiskais ceļš vispirms pārklājums | Koncentrē piepūli tur, kur tā ir vissvarīgākā | Prasa spriedumu, lai pareizi identificētu patiesi kritiskos ceļus |

Galvenā spriedze ir **vienkāršība pret godīgumu**. Viens pārklājuma procents ir viegli ziņojams un viegli nosakāms kā mērķis, bet tieši šī vienkāršība padara to tik viegli manipulējamu, tiklīdz tas kļūst par stimulētu skaitli. Atrisiniet spriedzi, pieņemot mutāciju testēšanas un uz risku balstītas prioritizēšanas pievienoto sarežģītību kā godīga signāla cenu un skaidri paziņojot savai komandai, kāpēc zemāks kopējais pārklājuma skaitlis, pareizi koncentrēts kritiskajos ceļos un atbalstīts ar spēcīgu mutantu nogalināšanas līmeni, ir vērtīgāks par augstāku, vienmērīgāk sadalītu, bet mazāk efektīvi verificētu.

## Jautājumi apspriešanai ar komandu

1. **Kāds ir mūsu mutantu nogalināšanas līmenis uz mūsu augstākā riska koda ceļiem un kā tas salīdzinās ar mūsu pārklājuma procentu tam pašam kodam?** Liela plaisa starp augstu pārklājuma skaitli un zemu mutantu nogalināšanas līmeni ir skaidrākā iespējamā pazīme, ka pārklājums vien nepasaka to, ko jūs domājat, ka tas pasaka.

2. **Vai esam kādreiz uzrakstījuši testu galvenokārt, lai palielinātu pārklājuma skaitli, maz domājot par to, kam tam jāverificē?** Esiet godīgi šeit; tas notiek biežāk, nekā komandas vēlas atzīt, īpaši termiņu spiedienā, kad pārklājuma vārti bloķē sapludināšanu.

3. **Vai mūsu pārklājuma piepūle ir koncentrēta uz mūsu augstākā riska koda ceļiem vai vienmērīgi izkliedēta neatkarīgi no sekām, ja šis kods neizdodas?** Kartējiet savu pašreizējo pārklājuma sadalījumu pret godīgu savas koda bāzes riska novērtējumu un meklējiet neatbilstību.

4. **Vai esam kādreiz atspējojuši vai izdzēsuši neizturošu testu, nevis labojuši pamatā esošo problēmu, ko tas atklāja?** Tā ir viena no kaitīgākajām pārklājuma manipulācijas formām, jo tā aktīvi noņem reālu aizsardzību, kamēr ziņotais pārklājuma skaitlis var tikko pakustēties.

5. **Vai mūsu CI cauruļvads ievieš pārklājuma grīdu jaunam kodam vai tas spiež uz arvien augstākiem griestiem neatkarīgi no samazinošas atdeves?** Apspriediet, vai jūsu pašreizējais vārtu dizains rada pareizo stimulu, aizsargājot pret regresiju, vai nepareizo, nerimstošu augšupvērstu spiedienu, kas atalgo zemas vērtības testu pildīšanu.

6. **Kāds kods mūsu koda bāzē ir izslēgts no pārklājuma aprēķina un vai šī izslēgšana ir pamatota vai tā slēpj reālu testēšanas plaisu?** Pārskatiet savu faktisko izslēgumu konfigurāciju; ir izplatīti, ka šis saraksts kluši aug laika gaitā, neviens neatkārtoti nepārbaudot, vai katrs izslēgums joprojām ir pamatots.

## Nozaru skatījums

**Jaunuzņēmums.** Formāli pārklājuma mērķi bieži ir nevajadzīgi šajā agrīnajā posmā; koncentrējiet testu rakstīšanas piepūli tieši uz saviem riskantākajiem, biznesam kritiskākajiem koda ceļiem (parasti maksājumu vai pamata darbplūsmas loģiku), nevis dzenieties pēc vispārēja procenta pa koda bāzi, kas joprojām strauji mainās un tik un tā var tikt būtiski pārrakstīta drīz.

**Mazs uzņēmums.** Lielākā daļa CI platformu ziņo pārklājumu automātiski ar minimālām iestatīšanas izmaksām; izmantojiet to galvenokārt, lai pamanītu pilnīgi netestētu kritisku kodu, nevis dzenoties pēc konkrēta mērķa procenta, un apsveriet mutāciju testēšanu tikai tad, kad jums ir inženierijas kapacitāte rīkoties pēc tā, ko tā atklāj.

**Liels uzņēmums.** Vispārēji, organizācijas mēroga pārklājuma mērķi ir izplatīta un nozīmīga kļūda šajā mērogā, jo tie stimulē tieši to manipulāciju, ko šī tēma apraksta, pa desmitiem komandu vienlaikus. Nosakiet uz risku balstītas pārklājuma gaidas, kas atšķiras pēc pakalpojuma kritiskuma, un ieguldiet mutāciju testēšanas infrastruktūrā konkrēti jūsu augstākā riska sistēmām.

**Valsts sektors.** Pārklājuma prasības dažkārt parādās iepirkuma vai atbilstības dokumentācijā kā neslīpēts, viegli norādāms kvalitātes nodrošināšanas aizstājējs. Kur iespējams, savienojiet jebkuru līgumiski prasīto pārklājuma procentu ar mutāciju testēšanas vai uz defektiem balstītu efektivitātes prasību, lai līgumiskais stimuls netīši neatalgotu tieši to zemas vērtības testu pildīšanu, pret ko šī tēma brīdina.

## Piemēri

**Uzņēmums.** E-komercijas platformas vadība bija noteikusi uzņēmuma mēroga 95% pārklājuma prasību visam jaunajam kodam, ieviestu kā cietus CI vārtus. Audits divus gadus vēlāk, ko izraisīja produkcijas defektu vilnis it kā labi testētā kodā, atklāja mutantu nogalināšanas līmeni zem 40% lielā koda bāzes daļā: komandas bija rakstījušas testus, kas izpildīja koda ceļus, jēgpilni neapgalvojot par to uzvedību, tikai, lai apmierinātu vārtus termiņu spiedienā. Uzņēmums aizstāja vispārējo pārklājuma prasību ar uz risku balstītu politiku: stingrs pārklājums plus obligāta mutāciju testēšana virs 80% nogalināšanas līmeņa sliekšņa maksājumu un autentifikācijas kodam un daudz vieglāka pārklājuma grīda zema riska iekšējiem rīkiem, kas gan samazināja izšķērdēto testēšanas piepūli, gan izmērāmi uzlaboja defektu līmeni patiesi kritiskajos ceļos.

**Valsts sektors.** Sabiedrības veselības aģentūras pabalstu tiesību sistēmai līgumiski bija prasīts uzturēt 90% testu pārklājumu saskaņā ar tās izstrādes piegādātāja līgumu. Pēcincidenta pārskats pēc nozīmīga tiesību aprēķina defekta, kas tika piegādāts, kaut arī pārklājuma prasība bija izpildīta, atklāja, ka konkrētā atbildīgā funkcija bija sasniegusi savu pārklājumu pilnībā ar testiem, kas izsauca funkciju ar derīgām ievadēm, bet nekad netestēja robežnosacījumus vai nederīgas ievades, tieši tur, kur defekts notika. Aģentūras pārskatītais piegādātāja līgums tagad prasa dokumentētu mutāciju testēšanas rādītāju līdzās pārklājumam jebkuram tiesību aprēķina kodam, aizverot konkrēto plaisu, kas bija ļāvusi atbilstošai, bet neefektīvai testēšanai apmierināt līgumu.

## Biznesa pamatojums: motivācija, ROI un TCO

Pārklājuma savienošanas ar mutāciju testēšanu atdeve ir plaisas starp šķietamo un faktisko testu kvalitāti pieķeršana, pirms tā maksā produkcijas defektu. E-komercijas piemērs iepriekš skaidri parāda modeli: vien pārklājuma prasība bija radījusi viltus drošības sajūtu, ko defektu vilnis galu galā atklāja par daudz lielākām izmaksām nekā mutāciju testēšanas ieguldījums, kas būtu pieķēris plaisu agrāk.

Kopējās īpašumtiesību izmaksas ietver mutāciju testēšanas skaitļošanas izmaksas, ko ir dārgāk palaist nekā vienkāršu pārklājuma instrumentēšanu un kas tāpēc parasti tiek rezervēta kritiskā ceļa kodam, nevis visai koda bāzei, plus inženierijas laiku, lai interpretētu rezultātus un rīkotos pēc tiem. Šīs izmaksas ir pamatotas konkrēti augstākā riska kodam, kur nepamanītas testu efektivitātes plaisas izmaksas ir vislielākās.

## Antimodeļi un lamatas

- **Pārklājuma procenta uztveršana kā tiešs kvalitātes spriedums:** tas mēra izpildi, nevis verifikāciju.
- **Testu rakstīšana galvenokārt, lai apmierinātu pārklājuma vārtus:** rada tieši to zemas vērtības, sliekšņa manipulācijas modeli, pret ko brīdina tēma 1.2.
- **Neizturošu testu atspējošana vai dzēšana, nevis pamatā esošās problēmas labošana:** noņem reālu aizsardzību, tikko ietekmējot ziņoto skaitli.
- **Vienmērīga pārklājuma mērķa piemērošana neatkarīgi no koda riska:** izšķērdē piepūli zema riska kodam un nepietiekami iegulda patiesi kritiskajos ceļos.
- **Izslēgumu saraksta kluša audzēšana laika gaitā:** slēpj reālas testēšanas plaisas aiz tehniski precīza, bet maldinoša pārklājuma skaitļa.
- **Dzīšanās pēc pārklājuma griestiem, nevis pārklājuma grīdas:** rada nerimstošu augšupvērstu spiedienu, kas atalgo testu pildīšanu pār patiesu verifikāciju.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Pārklājums netiek mērīts vai tiek mērīts nekonsekventi bez grīdas, mērķa vai efektivitātes pārbaudes.
- **2. līmenis, Attīstība:** Pastāv un tiek izsekots pārklājuma mērķis, bet nekāda mutāciju testēšana vai uz risku balstīta prioritizēšana neinformē, kā tiek sadalīta piepūle.
- **3. līmenis, Standartizācija:** Pārklājuma grīdas tiek konsekventi ieviestas CI, ar uz risku balstītu prioritizēšanu, kas virza, kur koncentrējas pārklājuma piepūle.
- **4. līmenis, Pārvaldība:** Mutāciju testēšana darbojas uz kritiskā ceļa koda, ar izsekotu nogalināšanas līmeņa slieksni, kas jāizpilda līdzās pārklājumam, un izslēgumu saraksti tiek periodiski auditēti.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem defektu samazinājumiem, kas izsekojami mutāciju testēšanas informētai prioritizēšanai, un pārklājuma un efektivitātes dati kopā tieši informē testēšanas ieguldījumu lēmumus.

## Idejas diskusijai

1. Kāds ir mūsu mutantu nogalināšanas līmenis uz mūsu vienīgā kritiskākā koda ceļa un vai mēs to vispār zinām?
2. Vai esam kādreiz uzrakstījuši zemas vērtības testu tikai, lai apmierinātu pārklājuma vārtus?
3. Vai mūsu pašreizējā pārklājuma piepūle ir koncentrēta tur, kur risks ir augstākais, vai izkliedēta vienmērīgi?
4. Kāds kods pašlaik ir izslēgts no pārklājuma aprēķina un vai šī izslēgšana joprojām ir pamatota?
5. Vai mutāciju testēšanas ieguldījums mūsu augstākā riska sistēmai būtu savu skaitļošanas izmaksu vērts?

## Galvenie secinājumi

- Testu pārklājums mēra **izpildi, nevis verifikāciju**; pārklāta rinda neko nesaka par to, vai tā tika jēgpilni pārbaudīta.
- Savienojiet pārklājumu ar **mutāciju testēšanu**, lai verificētu, ka testi patiesi pieķer reālas kļūdas, ne tikai to, ka tie izpilda kodu.
- Koncentrējiet testēšanas piepūli uz **kritiskiem, augsta riska ceļiem**, nevis dzenieties pēc vienmērīga pārklājuma pa visu koda bāzi.
- Izmantojiet pārklājumu kā **grīdu, kas aizsargā pret regresiju**, nevis kā griestus, ko nerimstoši maksimizēt.
- Vērojiet konkrētus pārklājuma manipulācijas modeļus: **zemas vērtības testus, atspējotus neizturošus testus un kluši augošus izslēgumu sarakstus**.

## Avoti un papildu literatūra

- *Working Effectively with Legacy Code*, Michael Feathers (testu pārklājuma stratēģija esošām, grūti testējamām koda bāzēm).
- Jia, Yue, un Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): visaptverošs mutāciju testēšanas paņēmienu un to efektivitātes apskats.
- *xUnit Test Patterns*, Gerard Meszaros (testu dizaina modeļi, kas attiecas uz patiesi efektīvu, ne tikai pārklājumu apmierinošu testu rakstīšanu).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (saistība starp testēšanas praksēm un piegādes sniegumu).
