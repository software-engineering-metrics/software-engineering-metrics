# 1.6 Statistiskā pratība inženierijas metrikām

## Pārskats un motivācija

Lai labi vadītu metriku programmu, jums nav vajadzīgs statistikas grāds, bet jums ir jāizvairās no nedaudzām konkrētām, bieži sastopamām kļūdām, kas citādi labi pārvaldītas, labi instrumentētas metrikas padara aktīvi maldinošas. Komanda var darīt visu pareizi, nosaukt skaidru lēmumu, izvairīties no Goodharta likuma, sasvērt uz rezultātiem, pārvaldīt īpašumtiesības, uzticami instrumentēt, un tomēr izdarīt nepareizu secinājumu, jo nolasīja vidējo tur, kur vajadzēja procentili, noturēja troksni par tendenci vai nokļuva uz sakritības, kas pārģērbta par cēloni. Šī tēma ir minimālais statistiskais spriedums, ko šī grāmata pieņem, ka katras vēlākās tēmas lasītājam jau ir.

Galvenā problēma ir tā, ka inženierijas metrikas parasti ir trokšņainas, šķības un mazas izlases formālās statistikas standartiem. Vienas komandas nedēļas izvietošanu skaits nav gluda zvanveida līkne; tas ir saujiņa datu punktu ar retiem lieliem izlecējiem (liels laidiens, incidentu vadīta atritināšanas sērija). Naivu intuīciju, kas veidotas lieliem, labi uzvedīgiem datu kopumiem, piemērošana šāda veida datiem regulāri rada pārliecinošus, nepareizus secinājumus. Mācīšanās pamanīt, kad skaitlis ir pārāk trokšņains, lai tam uzticētos, kad vidējais jums melo un kad divas lietas, kas kustas kopā, neko nesaka par cēloņsakarību, nav izvēles stingrība; tā ir tas, kas atšķir metriku programmu, kas māca organizācijai kaut ko patiesu, no tās, kas māca kaut ko ticami skanošu un nepatiesu.

Uzņēmumu un valsts mērogā statistiskās kļūdas saasinās, jo maldinošs secinājums, tiklīdz vadība to pieņem, tiek īstenots daudzās komandās, pirms kāds iedomājas pārskatīt pamatā esošo analīzi. Statistiski naīvs salīdzinājums starp divām nodaļām vai starp laiku pirms un pēc lielas reorganizācijas var gadiem veidot resursu lēmumus, balstoties uz neko vairāk kā troksni vai traucējošu faktoru, ko neviens nekontrolēja. Šī tēma pastāv, lai šo kļūmi padarītu mazāk ticamu.

## Galvenie principi

- **Mediāna vai procentile parasti pasaka vairāk nekā vidējais.** Inženierijas dati regulāri ir šķībi ar izlecējiem, ko vidējie absorbē, bet procentiles ne.
- **Mazas izlases rada trokšņainus skaitļus.** Procents, aprēķināts no saujiņas notikumu, svārstās mežonīgi iemeslu dēļ, kam nav nekāda sakara ar reālām izmaiņām.
- **Regresija uz vidējo nepārtraukti maldina cilvēkus.** Neparasti labam vai sliktam rādījumam mēdz sekot normālāks, ar iejaukšanos vai bez tās.
- **Korelācija nav cēloņsakarība, un traucējošie mainīgie ir visur.** Divas metrikas, kas kustas kopā, var dalīties slēptā trešā cēlonī, nevis viena vadīt otru.
- **[Kontroles diagramma](https://en.wikipedia.org/wiki/Control_chart) pārspēj vienu salīdzinājumu pirms un pēc.** Normālā svārstību diapazona redzēšana ļauj atšķirt reālu nobīdi no trokšņa.

## Ieteikumi

### Pēc noklusējuma izmantojiet mediānas un procentiles šķībiem datiem

Inženierijas laika metrikas, izpildes laiks, incidenta atkopšanās laiks, atbildes latentums, gandrīz vienmēr ir šķības pa labi: lielākā daļa vērtību grupējas zemu ar garu retu lielu izlecēju asti. Vidējais, ko velk šī aste, var uzzīmēt ainu, kādai neviens tipisks gadījums neatbilst. Ziņojiet **mediānu** (vidējo vērtību, kur puse novērojumu ir virs un puse zem) līdzās **90.** vai **95. procentilei** (vērtībai, zem kuras krīt 90% vai 95% novērojumu), kas kopā parāda gan tipisko gadījumu, gan sliktākā gadījuma asti, ko komanda patiesībā piedzīvo. Šo ieradumu pieņem māsas grāmatas `software-engineering-guide` KPI tēma un katra piegādes metriku tēma šīs grāmatas 2. daļā.

### Zināt, kad izlase ir pārāk maza, lai tai uzticētos

Izmaiņu kļūmju līmenis, aprēķināts no trim izvietošanām lēnā nedēļā, nav jēgpilns signāls; viena kļūme pa nakti pārbīda procentu no 0% uz 33% iemeslu dēļ, kam var nebūt nekā kopīga ar pamatā esošo risku. Pirms reaģējat uz uz procentiem balstītu metriku, pārbaudiet pamatā esošo skaitu. Kā praktisku nodošanas likumu uzskatiet likmi, kas aprēķināta no mazāk nekā aptuveni divdesmit līdz trīsdesmit pamatā esošiem notikumiem, par trokšņainu, kam pirms secinājuma izdarīšanas vajadzīgs ilgāks novērošanas logs, un sakiet to skaidri informācijas panelī, nevis uzrādiet svārstīgu mazas izlases procentu ar tādu pašu pārliecību kā stabilu lielas izlases procentu.

### Vērojiet regresiju uz vidējo, pirms piešķirat nopelnu iejaukšanai

Ja komandas sliktākajai incidentu nedēļai seko vadības uzmanība un sekojošs uzlabojums, ir kārdinoši piešķirt nopelnu iejaukšanai. Bieži daļa no šī uzlabojuma būtu notikusi tik un tā, jo neparasti ekstrēmam rādījumam mēdz sekot tipiskāks tikai kā statistisks artefakts, parādība, ko sauc par **regresiju uz vidējo**. Sargieties no tā, salīdzinot ar ilgāku vēsturisku bāzlīniju, nevis ar vienu ekstrēmu datu punktu, kas izraisīja uzmanību, un esot atbilstoši pieticīgiem par to, cik daudz jebkura novērotā uzlabojuma attiecināt uz konkrētu darbību.

### Meklējiet traucējošos mainīgos, pirms apgalvojat, ka metrika izraisīja rezultātu

Kad divas metrikas kustas kopā, izvietošanas biežums aug līdzās klientu apmierinātībai, pretojieties refleksam apgalvot, ka viena izraisīja otru, pirms apsverat **traucējošu mainīgo**: slēptu trešo faktoru, kas virza abus. Jaunas funkcijas laidiens var neatkarīgi palielināt gan izvietošanas biežumu (vairāk turpmāku labojumu), gan apmierinātību (pati funkcija), bez nekādas cēloņsakarības starp abām metrikām. Pirms uzrādāt korelāciju kā cēloņsakarības pierādījumu, aktīvi jautājiet, kas vēl mainījās tajā pašā laikā, kas varētu izskaidrot abas kustības.

### Izmantojiet kontroles diagrammu, nevis vienu momentuzņēmumu pirms un pēc

**Kontroles diagramma** attēlo metriku laikā ar skaidri parādītu tās normālo svārstību diapazonu, parasti kā joslas ap centrālo vidējo. Tas ļauj atšķirt patiesu nobīdi, datu punktu vai ilgstošu sēriju ārpus normālā diapazona, no parasta trokšņa, ko viens salīdzinājums pirms un pēc nevar atšķirt. Pirms paziņojat „skaitlis uzlabojās pēc izmaiņas“, attēlojiet pietiekami daudz vēsturisko datu, lai redzētu, kā izskatās normālas svārstības, un pārbaudiet, vai rādījums pēc izmaiņas patiešām ir ārpus tām.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Vidējie | Vienkārši, pazīstami, viegli aprēķināt | Izkropļoti ar izlecējiem uz šķībiem inženierijas datiem |
| Mediānas un procentiles | Izturīgas pret izlecējiem, parāda tipisko gadījumu un asti kopā | Mazliet mazāk pazīstamas netehniskai auditorijai |
| Viens salīdzinājums pirms un pēc | Ātrs, intuitīvs, viegli uzrādīt | Pakļauts regresijai uz vidējo un troksnim |
| Kontroles diagrammas un ilgākas bāzlīnijas | Uzticami atšķir reālas nobīdes no trokšņa | Prasa vairāk vēsturisko datu un vairāk skaidrojuma netehniskai auditorijai |

Galvenā spriedze ir **vienkāršība pret stingrību**. Vidējos un atsevišķus salīdzinājumus pirms un pēc ir vieglāk aprēķināt un izskaidrot, kas tieši ir iemesls, kāpēc tie dominē ikdienas ziņošanā, bet tās ir arī divas metodes, kas visticamāk radīs pārliecinošu, nepareizu secinājumu uz tāda veida trokšņainiem, šķībiem datiem, ko ģenerē šīs grāmatas metrikas. Atrisiniet spriedzi, pēc noklusējuma izmantojot stingrākās metodes, mediānas, procentiles un kontroles diagrammas, jebkuram lēmumam ar reālām sekām, un rezervējot vienkāršākās metodes zemu likmju, izpētes skatieniem, kur kļūdains nolasījums maksā maz.

## Jautājumi apspriešanai ar komandu

1. **Kuri no mūsu informācijas paneļa elementiem ziņo vidējo tur, kur mediāna vai procentile pateiktu patiesāku stāstu?** Laika metrikas inženierijā ir gandrīz vienmēr šķības, un vidējais uz šķībiem datiem var izskatīties labi, kamēr tipiskais gadījums vai sliktākā gadījuma aste stāsta pilnīgi citu stāstu. Auditējiet savus laika elementus tieši šim aizstāšanas veidam.

2. **Cik maza ir pamatā esošā izlase aiz mūsu uz procentiem balstītajām metrikām un vai mēs uztveram metriku no desmit notikumiem ar tādu pašu pārliecību kā no tūkstoš?** Svārstīga mazas izlases likme, kas uzrādīta bez pamatā esošā skaita, aicina pārlieku reaģēt uz troksni. Pārbaudiet savu izmaiņu kļūmju līmeņa un līdzīgus procentu elementus šai plaisai.

3. **Vai esam kādreiz piešķīruši nopelnu iejaukšanai par uzlabojumu, ko regresija uz vidējo būtu radījusi tik un tā?** Tā ir viena no vieglākajām statistiskajām kļūdām un viena no grūtāk pamanāmajām pēc fakta, jo iejaukšanās un uzlabojums patiešām notika šādā secībā. Atskatieties uz nesenu „mēs to salabojām“ stāstu un godīgi jautājiet, vai bāzlīnijas salīdzinājums bija pietiekami ilgs, lai to izslēgtu.

4. **Kur esam pieņēmuši, ka viena metrika izraisīja otru, nepārbaudot traucējošo mainīgo?** Divas lietas, kas kustas kopā, ir bieži; viena izraisa otru ir spēcīgāks apgalvojums, kam vajag vairāk pierādījumu. Izvēlieties korelāciju, kam jūsu komanda šobrīd tic, un mēģiniet nosaukt ticamu traucējošo faktoru, kas to izskaidrotu bez jebkādas cēloņsakarības.

5. **Vai mums ir pietiekami vēsturisko datu, lai zinātu, kā izskatās normālas svārstības mūsu svarīgākajām metrikām, vai mēs salīdzinām atsevišķus punktus?** Bez normālā diapazona izjūtas jebkurš atsevišķs rādījums izskatās satraucošs vai nomierinošs atkarībā no noskaņojuma, nevis pierādījumiem. Apspriediet, vai jūsu visvairāk vērotā metrika ir kādreiz attēlota kā kontroles diagramma, nevis atsevišķs skaitlis.

6. **Kā mēs pašlaik komunicējam nenoteiktību netehniskām ieinteresētajām pusēm un vai mūsu informācijas panelis norāda uz lielāku precizitāti, nekā dati patiesībā atbalsta?** Diagramma bez norādes uz normālām svārstībām vai izlases lielumu var likt vadības komandai pārlieku reaģēt uz troksni vai tikpat bieži noraidīt reālu signālu kā troksni. Apspriediet, kā jūsu ziņošana varētu to komunicēt godīgi, nekļūstot nelasāma.

## Nozaru skatījums

**Jaunuzņēmums.** Mazas komandas gandrīz visur ģenerē mazas izlases, kas nozīmē, ka šīs tēmas mazas izlases piesardzība ir svarīga nepārtraukti. Pretojieties spēcīgu secinājumu izdarīšanai no vienas sliktas nedēļas vai vienas lieliskas; ar tikai saujiņu datu punktu godīgā atbilde uz „vai tā ir tendence“ bieži ir „mēs vēl nezinām“.

**Mazs uzņēmums.** Gatavo rīku iebūvētie informācijas paneļi bieži pēc noklusējuma izmanto vidējos un viena perioda salīdzinājumus, jo tos ir vienkāršāk aprēķināt un attēlot. Kur rīks to atļauj, pārslēdzieties uz mediānām laika metrikām un esiet skeptiski pret jebkuru virsrakstu „pieaudzis par 40% šomēnes“, kas aprēķināts no nelielā pamatā esošā skaita.

**Liels uzņēmums.** Statistiskās kļūdas šādā mērogā tiek ievītas resursu un reorganizācijas lēmumos, kas ietekmē simtiem cilvēku. Ieguldiet analītiķos vai iegultos datu praktiķos, kas var veidot pareizas kontroles diagrammas un pārbaudīt traucējošos faktorus, pirms salīdzinājums starp uzņēmumvienībām vai pirms un pēc lielām izmaiņām tiek uzrādīts vadībai kā noskaidrots fakts.

**Valsts sektors.** Statistiski naīvs salīdzinājums, kas baro publisku ziņojumu vai budžeta pamatojumu, var radīt nesamērīgi lielas reālas sekas un aicina tieši tādu pārbaudi, kas publiski atklāj nolaidīgu analīzi. Piemērojiet stingrākās metodes, kontroles diagrammas, dokumentētus izlases lielumus, traucējošo faktoru pārbaudes, kā pastāvīgu praksi visam, kas tiek publicēts ārēji, ne tikai kā neregulāru labāko piepūli.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmuma vadības komanda svinēja 25% uzlabojumu izmaiņu kļūmju līmenī mēnesi pēc jaunas koda pārskatīšanas politikas ieviešanas, tieši piešķirot nopelnu politikai. Tuvāks skatiens atklāja, ka „pirms“ mēnesis bija bijis neparasti slikts, ko izraisīja vienas komandas neizdevusies migrācija, un pamatā esošais izlases lielums abos mēnešos bija mazāk nekā trīsdesmit izvietošanas visā uzņēmumā. Kontroles diagramma, izmantojot divpadsmit mēnešu vēsturi, parādīja, ka jaunais rādījums bija labi normālu svārstību robežās, nevis patiess soļa pārmaiņa, un politikas faktiskā ietekme, kaut arī reāla, bija daudz mazāka, nekā liecināja virsraksta skaitlis.

**Valsts sektors.** Valsts sabiedriskā transporta aģentūra ziņoja par lielu uzlabojumu laika precizitātē gadu no gada jaunai digitalizētai grafiku sistēmai, salīdzinot vienu „pirms“ ceturksni ar vienu „pēc“ ceturksni. Neatkarīgs pārskats atklāja, ka „pirms“ ceturksnis sakrita ar nesaistītu būvdarbu slēgšanu, kas bija pazeminājusi sniegumu visā tīklā, un ilgāka bāzlīnija parādīja, ka laika precizitāte jau bija atgūstoties pirms jaunās sistēmas palaišanas. Aģentūras pārskatītais ziņojums izmantoja pilnu daudzgadu kontroles diagrammu un jaunajai sistēmai konkrēti attiecināja pieticīgāku, bet aizstāvamāku uzlabojumu.

## Biznesa pamatojums: motivācija, ROI un TCO

Statistiskās pratības atdeve ir novērsta maldināšana: organizācija, kas pareizi attiecina uzlabojumu vai pareizi atpazīst troksni kā troksni, savu nākamo ieguldījumu iegulda tur, kur tas patiešām palīdzēs, nevis dzenoties pēc fantoma efekta. Mazumtirdzniecības piemērs iepriekš ir tipisks: uzņēmums, kas uzskatīja, ka tā pārskatīšanas politika vien radīja 25% uzlabojumu, varētu nepietiekami ieguldīt citos reālos veicinātājos vai pārvērtēt politikas vērtību tādā veidā, kas maldina turpmākos lēmumus.

Statistiskās stingrības kopējās izmaksas galvenokārt ir ieraduma maiņa, nevis jauni rīki: izvēlēties mediānu nevis vidējo, pārbaudīt izlases lielumu pirms reaģēt, attēlot ilgāku bāzlīniju pirms uzvaras paziņošanas. Šie ieradumi maksā maz, lai tos pieņemtu, un novērš daudz lielākās, grūtāk pamanāmās izmaksas lēmumiem, kas pieņemti uz pārliecinošiem, nepareiziem secinājumiem.

## Antimodeļi un lamatas

- **Vidējā ziņošana uz šķiebtiem laika datiem:** slēpj tipisko gadījumu un asti aiz viena maldinoša skaitļa.
- **Reaģēšana uz procentu bez redzama izlases lieluma:** uztver troksni no saujiņas notikumu kā stabilu, nozīmīgu tendenci.
- **Nopelna piešķiršana iejaukšanai, neizslēdzot regresiju uz vidējo:** bieža, viegli izdarāma, grūti pamanāma kļūda.
- **Cēloņsakarības apgalvošana no korelācijas, neapsverot traucējošos faktorus:** pārspīlē to, ko dati patiesībā atbalsta.
- **Viena momentuzņēmuma pirms un pēc salīdzināšana, nevis ilgākas bāzlīnijas attēlošana:** nevar atšķirt reālu nobīdi no parastām svārstībām.
- **Norādīt uz lielāku precizitāti, nekā dati atbalsta, vadībai paredzētajā ziņošanā:** aicina pārlieku reaģēt uz troksni vai noraidīt reālu signālu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Metrikas tiek ziņotas kā neapstrādāti vidējie un atsevišķi momentuzņēmumi pirms un pēc, neievērojot izlases lielumu, šķībumu vai bāzlīnijas svārstības.
- **2. līmenis, Attīstība:** Daži analītiķi neformāli izmanto mediānas vai procentiles, bet nav konsekventas organizācijas prakses un traucējošie faktori reti tiek pārbaudīti.
- **3. līmenis, Standartizācija:** Mediānas un procentiles ir noklusējums šķībām laika metrikām; izlases lielumi tiek rādīti līdzās uz procentiem balstītām metrikām visā organizācijā.
- **4. līmenis, Pārvaldība:** Kontroles diagrammas ar vēsturiskām bāzlīnijām ir standarta prakse jebkuram patiesas nobīdes apgalvojumam; traucējošie mainīgie tiek aktīvi apsvērti, pirms ziņošanā izdara cēloņsakarības apgalvojumus.
- **5. līmenis, Orķestrēšana:** Statistiskā stingrība ir iebūvēta pašos rīkos, informācijas paneļi pēc noklusējuma attēlo procentiles un kontroles joslas, un organizācija var parādīt, ka konkrēts agrāks lēmums tika koriģēts, jo statistiski naīvs nolasījums tika pieķerts, pirms tas veidoja stratēģiju.

## Idejas diskusijai

1. Kuri no mūsu pašreizējiem informācijas paneļa virsrakstiem izskatītos citādi, ja aizstātu vidējo ar mediānu?
2. Vai esam kādreiz mainījuši lēmumu, jo procents izrādījās balstīts uz daudz mazāku izlasi, nekā pieņēmām?
3. Kurš nesens „mēs uzlabojām šo metriku“ stāsts mums būtu jāpārskata attiecībā uz regresiju uz vidējo?
4. Kur divas no mūsu metrikām varētu būt korelētas caur slēptu trešo cēloni, nevis viena vadot otru?
5. Vai mūsu svarīgākās diagrammas rāda normālo svārstību diapazonu vai tikai vienu tendences līniju?

## Galvenie secinājumi

- Dodiet priekšroku **mediānām un procentilēm** pār vidējiem šķībām, laika inženierijas metrikām.
- Uztveriet **procentu no mazas izlases** kā trokšņainu un sakiet to skaidri, nevis reaģējiet uz to kā uz stabilu tendenci.
- Vērojiet **regresiju uz vidējo**, pirms piešķirat nopelnu iejaukšanai par uzlabojumu, kas sekoja neparasti sliktam rādījumam.
- **Korelācija nav cēloņsakarība**; aktīvi meklējiet traucējošos mainīgos, pirms izdarāt cēloņsakarības apgalvojumu.
- Izmantojiet **kontroles diagrammu ar reālu vēsturisko bāzlīniju**, nevis atsevišķu momentuzņēmumu pirms un pēc, lai atšķirtu patiesu nobīdi no parasta trokšņa.

## Avoti un papildu literatūra

- *The Signal and the Noise*, Nate Silver (reāla signāla atšķiršana no trokšņa nepilnīgos datos).
- *How to Measure Anything*, Douglas W. Hubbard (statistiskā argumentācija organizācijas mērīšanai).
- *Understanding Variation: The Key to Managing Chaos*, Donald J. Wheeler (kontroles diagrammas un atšķirība starp kopējā cēloņa un īpašā cēloņa svārstībām).
- *Thinking, Fast and Slow*, Daniel Kahneman (kognitīvie aizspriedumi, ieskaitot regresiju uz vidējo un cēloņsakarības stāsta ilūziju).
- *The Visual Display of Quantitative Information*, Edward R. Tufte (godīga, augstas integritātes kvantitatīvo datu pasniegšana).
