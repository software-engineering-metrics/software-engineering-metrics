# 6.3 Dežūru, kapacitātes un operacionālās slodzes metrikas

## Pārskats un motivācija

Uzticamība, ko ieviesa tēma 6.1, un incidentu reaģēšana, ko mērīja tēma 6.2, abas ir atkarīgas no cilvēku sistēmas, ko šī tēma mēra tieši: dežūru rotācijas, inženieriem, kas nēsā peidžeri un reaģē, kad kaut kas sabojājas, un infrastruktūras kapacitātes, kas nosaka, cik lielu slodzi sistēma var uzņemt, pirms tā sāk lūzt. Organizācijai var būt izcili SLO, labi izstrādāti kļūdu budžeti un patiesi nevainojoša incidentu kultūra un tomēr var izdedzināt savus dežūru inženierus ar neilgtspējīgu slodzi, kas galu galā pasliktina tieši to uzticamību, ko šīs citas prakses bija veidotas aizsargāt.

Šī tēma uztver operacionālo slodzi kā metriku saimi pati par sevi, tieši savienotu ar tēmas 3.2 labsajūtas un [izdegšanas](https://en.wikipedia.org/wiki/Occupational_burnout) mērīšanu, bet specifisku peidžera nēsāšanas konkrētajam, akūtajam stresam: pārtraukts miegs, psiholoģiskās izmaksas par dežūru pat tad, kad nekas nenotiek, un biežas, slikti sadalītas incidentu slodzes kumulatīvais slogs. Organizācija, kas mēra savu sistēmu uzticamību rūpīgi, nekad nemērot to cilvēku ilgtspēju, kas šīs sistēmas notur uzticamas, mēra tikai pusi no ainas, un nemērītā puse mēdz galu galā parādīties kā aiziešana, pasliktināta incidentu reaģēšanas kvalitāte no nogurušiem reaģētājiem vai abi.

Lielām komandām dežūru un kapacitātes metrikas atklāj slodzes līdzsvarošanas problēmas, kas atspoguļo tēmas 3.5 zināšanu koncentrācijas bažas: neliels inženieru skaits, kas uzņem nesamērīgu peidžeru daļu, bieži visgudrākie cilvēki tieši tāpēc, ka viņi var atrisināt incidentus visātrāk, kas rada gan izdegšanas risku, gan autobusa faktora risku vienlaikus. Uzņēmumu un valsts organizācijas, kas darbina nepārtrauktus kritiskos pakalpojumus, ir atkarīgas no šīs tēmas metrikām, lai ilgtspējīgi nokomplektētu dežūru rotācijas, nevis atklātu patiesās izmaksas tikai caur aiziešanu.

## Galvenie principi

- **Dežūru slodze ir izmērāms, pārvaldāms resurss**, nevis neizbēgama, neierobežota nasta, ko inženieriem vienkārši jāuzņemas.
- **Peidžeru biežums un peidžeru sadalījums ir abi svarīgi.** Komandas mēroga vidējais var slēpt smagu koncentrāciju uz nelielu skaitu indivīdu.
- **Pārtraukums dežūras laikā nes izmaksas pat tad, kad faktisks incidents nenotiek**, psiholoģiskais svars, ka esi sasniedzams un atbildīgs.
- **Kapacitātes plānošana un dežūru slodze ir savienotas.** Nepietiekami nodrošināta infrastruktūra rada vairāk peidžeru, tieši palielinot dežūru nastu.
- **Ilgtspējīga dežūru sistēma aizsargā pašu uzticamību**, jo noguruši reaģētāji incidentu laikā pieņem lēnākus, kļūdaināk lēmumus.

## Ieteikumi

### Izsekojiet peidžeru biežumu un sadalījumu, ne tikai komandas līmeņa vidējo

Mēriet, cik peidžeru saņem katrs atsevišķs dežūru inženieris, ne tikai komandas mēroga vidējo, kas var slēpt smagu koncentrāciju. Līdzīgi tēmas 3.5 autobusa faktoram un tēmas 2.9 pārskatītāju slodzes bažām, dežūru slodze bieži koncentrējas uz nelielu skaitu pieredzējušu cilvēku, kas var atrisināt incidentus visātrāk, tieši tāds modelis, kas rada gan izdegšanas risku, gan bīstamu vienas kļūmes punktu. Līdzsvarojiet rotācijas apzināti, kad šī koncentrācija parādās.

### Mēriet dežūras psiholoģiskās izmaksas, ne tikai aktīvo incidentu laiku

Dežūra nes reālas izmaksas pat maiņā ar nulle faktisko peidžeru: samazināta miega kvalitāte, gaidot iespējamu pārtraukumu, ierobežotas personīgās aktivitātes un pastāvīgas atbildības zemas pakāpes stress. Kur iespējams, fiksējiet to ar aptaujas datiem (tēma 3.7) konkrēti par dežūru pieredzi, atsevišķi no vispārējās apmierinātības, jo komanda var ziņot par saprātīgu vispārējo apmierinātību, kamēr dežūras konkrēti kluši graus labsajūtu.

### Nosakiet skaidrus ierobežojumus ilgtspējīgai dežūru frekvencei

Izveidojiet maksimālo saprātīgo biežumu, cik bieži jebkuram indivīdam vajadzētu būt dežūrā, parasti ne vairāk kā viena nedēļa no četrām vai piecām, un izsekojiet faktisko rotācijas biežumu pret šo ierobežojumu. Rotācija, kurā tehniski ir uzskaitīts pietiekami daudz cilvēku, bet faktiski paļaujas uz diviem vai trim no tiem prasmju plaisu vai pieejamības ierobežojumu dēļ, faktiski neievēro ierobežojumu, neatkarīgi no tā, ko rāda nominālais grafiks.

### Savienojiet kapacitātes plānošanu tieši ar dežūru slodzi

Nepietiekami nodrošināta infrastruktūra, nepietiekama rezerve satiksmes uzliesmojumiem, neatbilstoša automātiskās mērogošanas konfigurācija, pēc definīcijas rada vairāk peidžeru, tieši palielinot dežūru nastu. Izsekojiet infrastruktūras kapacitātes izmantojumu un korelējiet to ar peidžeru biežumu: pakalpojums, kas regulāri darbojas tuvu savai kapacitātes griestiem un rada nesamērīgu peidžeru daļu, ir tiešs, kvantificējams arguments kapacitātes ieguldījumam, nevis tikai neskaidra operacionāla sūdzība.

### Izmantojiet dežūru metrikas, lai informētu par komplektēšanas un pieņemšanas darbā lēmumiem, nevis individuālu novērtēšanu

Apkopojiet dežūru slodzes datus komandas līmenī, lai pamatotu papildu štata vienības, labākus rīkus viltus pozitīvu peidžeru samazināšanai vai arhitektūras ieguldījumu patieso incidentu biežuma samazināšanai. Sekojot šīs grāmatas konsekventajam norādījumam jebkurai metrikai, kas tieši skar indivīdus (tēma 1.2, tēma 3.4), nekad neizmantojiet individuālās peidžeru reaģēšanas metrikas, lai novērtētu konkrēta inženiera sniegumu; mērķis ir ilgtspējīga komplektēšana un sistēmas dizains, nevis individuāla rezultātu skaitīšana.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav formālas dežūru slodzes izsekošanas | Nav pieskaitāmo izmaksu | Izdegšanas risks un autobusa faktora koncentrācija paliek neredzami, līdz parādās kā aiziešana |
| Tikai komandas vidējais peidžeru biežums | Vienkārši aprēķināt | Slēpj smagu individuālo koncentrāciju |
| Individuāla līmeņa peidžeru sadalījuma izsekošana | Tieši atklāj koncentrāciju un izdegšanas risku | Prasa rūpību izmantot tikai apkopojumā, nekad individuālai novērtēšanai |
| Kapacitātes ieguldījums peidžeru apjoma samazināšanai pie avota | Risina pirmcēloni, ilgtspējīgi samazina nastu | Prasa sākotnējo infrastruktūras ieguldījumu |

Galvenā spriedze ir **samierināšanās pret ieguldījumu**. Ir viegli uztvert augstu peidžeru apjomu kā vienkārši neizbēgamas izmaksas par uzticama pakalpojuma darbināšanu un lūgt dežūru inženierus to uzņemties, bet šī samierināšanās galu galā maksā organizācijai ar aiziešanu un pasliktinātu incidentu reaģēšanas kvalitāti no nogurušiem reaģētājiem. Atrisiniet spriedzi, uztverot paaugstinātu dežūru slodzi kā signālu, kas prasa patiesu ieguldījumu, kapacitātes uzlabojumus, labāku brīdināšanu viltus pozitīvu samazināšanai, paplašinātu rotācijas komplektēšanu, nevis kā neizbēgamu nastu, ko vienkārši paciest bezgalīgi.

## Jautājumi apspriešanai ar komandu

1. **Kāds ir mūsu faktiskais peidžeru sadalījums pa indivīdiem rotācijā, ne tikai komandas vidējais?** Izvelciet reālos, individuālā līmeņa datus; saprātīgi izskatīgs komandas vidējais var slēpt vienu vai divus cilvēkus, kas uzņem dramatiski nesamērīgu daļu.

2. **Vai mēs kādreiz esam mērījuši dežūras psiholoģiskās izmaksas atsevišķi no vispārējās apmierinātības?** Ja nē, apspriediet, vai veltīts, īss aptaujas jautājums konkrēti par dežūru pieredzi atklātu kaut ko, ko jūsu vispārējā apmierinātības aptauja (tēma 3.2) pašlaik palaiž garām.

3. **Vai mūsu nominālais dežūru rotācijas grafiks atspoguļo realitāti vai tas faktiski paļaujas tikai uz diviem vai trim cilvēkiem prasmju plaisu vai pieejamības dēļ?** Esiet godīgi par to; grafiks, kas uzskaita astoņus vārdus, bet faktiski ir atkarīgs no diviem, neatbilst nekādam saprātīgam ilgtspējas ierobežojumam.

4. **Kurš no mūsu pakalpojumiem rada nesamērīgu peidžeru daļu attiecībā pret savu kapacitātes rezervi un vai papildu infrastruktūras ieguldījums tieši samazinātu šo slodzi?** Skaidri salīdziniet peidžeru biežumu ar kapacitātes izmantojuma datiem, lai izveidotu šo pamatojumu ar reāliem pierādījumiem.

5. **Vai dežūru slodzes dati ir kādreiz izmantoti, pat neformāli, lai novērtētu indivīda sniegumu, nevis informētu komplektēšanas un arhitektūras lēmumus?** Tas riskē ar to pašu individuālās novērtēšanas lamatu, pret ko tēma 3.4 brīdina attiecībā uz aktivitātes datiem, šeit piemērotu operacionālai slodzei.

6. **Cik mums maksātu zaudēt savu visvairāk peidžerēto dežūru inženieri izdegšanai vai aiziešanai un kā tas salīdzinās ar izmaksām par rotācijas līdzsvarošanu vai ieguldīšanu pirmcēloņa labojumos tagad?** Šis konkrētais salīdzinājums bieži veido stiprāku pamatojumu proaktīvam ieguldījumam nekā abstrakts aicinājums uz ilgtspēju vien.

## Nozaru skatījums

**Jaunuzņēmums.** Dežūras bieži ir neformālas un koncentrētas uz dibinātājiem vai nelielu agrīnu inženierijas komandu nepieciešamības dēļ. Risks ir neilgtspējīga tempa normalizēšana agri, pirms apzināta rotācijas dizaina jebkad ir apsvērta, ko ir daudz grūtāk atcelt, kad tas kļuvis par noklusējuma gaidu jauniem darbiniekiem, kas pievienojas vēlāk.

**Mazs uzņēmums.** Vienkāršs, skaidrs rotācijas grafiks ar skaidru ilgtspējas ierobežojumu (piemēram, ne vairāk kā viena nedēļa no četrām) ir sasniedzams pat bez speciāliem dežūru rīkiem. Galvenā disciplīna ir vienkārši padarīt rotāciju un tās taisnīgumu redzamu un skaidru, nevis atstāt to kā neformālu, neizteiktu vienošanos.

**Liels uzņēmums.** Peidžeru sadalījuma koncentrācija un ar to saistītie izdegšanas un autobusa faktora riski šeit mērogojas slikti, jo vairāk pakalpojumu un lielāka sarežģītība parasti nozīmē vairāk potenciālo peidžeru un kompetences koncentrācija saasina problēmu. Ieguldiet individuāla līmeņa slodzes izsekošanā (izmantojot tikai apkopojumā komplektēšanas lēmumiem), kapacitātes ieguldījumā peidžeru apjoma samazināšanai pie avota un apzinātā rotācijas atkārtotā līdzsvarošanā.

**Valsts sektors.** Kritiskā publiskā infrastruktūra bieži prasa nepārtrauktu dežūru segumu ar patiesām sekām, ja reakcija tiek aizkavēta, kas paaugstina gan ilgtspējīgas komplektēšanas svarīgumu, gan tās sasniegšanas grūtības zem tipiskiem valsts sektora štata ierobežojumiem. Izmantojiet dežūru slodzes datus skaidri un tieši, lai pamatotu komplektēšanas pieprasījumus, ietverot ilgtspējīgu dežūru kapacitāti kā tiešu, kvantificējamu uzticamības prasību, nevis izvēles komplektēšanas vēlmi.

## Piemēri

**Uzņēmums.** Mākoņa infrastruktūras uzņēmums atklāja, beidzot pirmo reizi izvelkot individuāla līmeņa peidžeru datus, ka divi vecākie inženieri no piecpadsmit cilvēku dežūru rotācijas personīgi bija apstrādājuši vairāk nekā 60% no visiem peidžeriem iepriekšējā gadā, gan tāpēc, ka viņi bija ātrākie sarežģītu incidentu atrisināšanā, gan tāpēc, ka citi rotācijas dalībnieki bija iemācījušies neformāli atlikt uz viņiem, nevis mēģināt atrisināt paši. Abi inženieri ziņoja par nozīmīgiem izdegšanas simptomiem uzņēmuma labsajūtas aptaujā (tēma 3.2), vadībai iepriekš nesavienojot šo aptaujas signālu ar konkrētajiem, kvantificējamajiem dežūru koncentrācijas datiem. Apzināta līdzsvarošanas piepūle, ieskaitot mērķtiecīgu apmācību, lai veidotu atrisināšanas pārliecību visā plašākajā rotācijā, un formāls ierobežojums tam, cik secīgus peidžerus jebkuram indivīdam varēja piešķirt, samazināja abu inženieru daļu līdz zem 25% sešos mēnešos, ar atbilstošu viņu ziņotās labsajūtas uzlabojumu.

**Valsts sektors.** Reģionālās ūdens komunālā uzņēmuma dežūru inženierijas komanda bija darbojusies ar nominālu četru cilvēku rotāciju kritiskās infrastruktūras uzraudzībai, bet kapacitātes izmantojuma dati atklāja, ka viena konkrēta novecojusi sūkņu stacija, kas konsekventi darbojās tuvu savai darbības griestiem, radīja gandrīz pusi no visiem peidžeriem visā rotācijā. Kapacitātes modernizācija šai vienai sūkņu stacijai, finansēta, tieši izmantojot peidžeru biežuma pret kapacitāti korelāciju kā konkrētus atbalsta pierādījumus budžeta pieprasījumā, samazināja kopējo organizācijas mēroga peidžeru apjomu par aptuveni 40% nākamā gada laikā, parādot, ka dežūru nasta lielā mērā bija pārģērbta kapacitātes problēma, nevis tikai komplektēšanas vai procesa problēma.

## Biznesa pamatojums: motivācija, ROI un TCO

Dežūru un kapacitātes slodzes apzinātas pārvaldības atdeve ir izvairīta aiziešana un izvairīta uzticamības pasliktināšanās no nogurušiem reaģētājiem, kas pieņem lēnākus, kļūdaināk lēmumus. Mākoņa infrastruktūras piemērs iepriekš parāda saasinošo risku tieši: nepārvaldīta koncentrācija radīja vienlaicīgu izdegšanas un autobusa faktora ekspozīciju, ko vienkārša, uz datiem balstīta līdzsvarošanas piepūle atrisināja par pieticīgām izmaksām, salīdzinot ar risku zaudēt jebkuru vecāko inženieri aiziešanas dēļ.

Kopējās īpašumtiesību izmaksas ietver instrumentēšanu individuāla līmeņa peidžeru sadalījuma izsekošanai (izmantota uzmanīgi, tikai apkopojumā) un, kur norādīts, patiesu kapacitātes ieguldījumu peidžeru apjoma samazināšanai pie avota. Ūdens komunālā uzņēmuma piemērs parāda, ka šis ieguldījums var atmaksāties tieši un izmērāmi, jo viens, labi mērķēts kapacitātes labojums ievērojami samazināja organizācijas mēroga operacionālo nastu.

## Antimodeļi un lamatas

- **Tikai komandas līmeņa vidējā peidžeru skaita izsekošana:** slēpj smagu individuālo koncentrāciju, kas virza gan izdegšanas, gan autobusa faktora risku.
- **Nominālā rotācijas grafika uztvere kā realitātes atspoguļojuma:** grafiks, kas faktiski ir atkarīgs no diviem vai trim cilvēkiem, nav ilgtspējīgs neatkarīgi no tā, cik daudz vārdu ir uzskaitīti.
- **Individuālo peidžeru reaģēšanas datu izmantošana snieguma novērtēšanai:** atkārto individuālās novērtēšanas lamatas, pret kurām šī grāmata brīdina visā tekstā, šeit piemērotas operacionālai slodzei.
- **Augsta peidžeru apjoma pieņemšana kā neizbēgamas uzticamības izmaksas, nevis kapacitātes izmeklēšana kā pirmcēlonis:** palaiž garām bieži pieejamu, tiešu labojumu.
- **Dežūru slodzes datu nekad nesavienošana ar labsajūtas aptaujas datiem:** palaiž garām iespēju identificēt un rīkoties pret saasinošu izdegšanas risku, pirms tas parādās kā aiziešana.
- **Dežūras psiholoģisko izmaksu ignorēšana ar nulle faktisko peidžeru:** nenovērtē rotācijas patieso nastu.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Dežūru slodze netiek izsekota vispār vai tiek izsekota tikai kā komandas mēroga vidējais, kas slēpj individuālo koncentrāciju.
- **2. līmenis, Attīstība:** Pastāv daži individuāla līmeņa peidžeru dati, bet tie nav savienoti ar labsajūtas aptaujas datiem vai kapacitātes ieguldījumu lēmumiem.
- **3. līmenis, Standartizācija:** Individuāla līmeņa peidžeru sadalījums un kapacitātes izmantojuma korelācija tiek izsekoti konsekventi, ar skaidriem ilgtspējas ierobežojumiem rotācijas biežumam.
- **4. līmenis, Pārvaldība:** Dežūru slodzes dati tiek aktīvi izmantoti, lai virzītu kapacitātes ieguldījumu un rotācijas atkārtotu līdzsvarošanu, skaidri savienoti ar labsajūtas aptaujas signāliem.
- **5. līmenis, Orķestrēšana:** Organizācija var norādīt uz konkrētiem, izmērāmiem uzlabojumiem gan operacionālajā slodzē, gan labsajūtā no mērķtiecīga kapacitātes ieguldījuma un rotācijas pārveidošanas, un ilgtspējīga dežūru komplektēšana ir ikdienas, labi pamatota ievade štata un infrastruktūras plānošanā.

## Idejas diskusijai

1. Kā tieši tagad izskatās mūsu faktiskais, individuāla līmeņa peidžeru sadalījums?
2. Vai mūsu nominālais rotācijas grafiks atspoguļo to, kas faktiski atrisina lielāko daļu incidentu?
3. Kurš vienīgais kapacitātes ieguldījums visvairāk samazinātu mūsu pašreizējo peidžeru apjomu?
4. Vai esam kādreiz savienojuši dežūru slodzes datus ar labsajūtas aptaujas signāliem?
5. Cik mums maksātu zaudēt mūsu visvairāk peidžerēto inženieri izdegšanas dēļ?

## Galvenie secinājumi

- Dežūru slodze ir **izmērāms, pārvaldāms resurss**; izsekojiet individuāla līmeņa sadalījumu, ne tikai komandas mēroga vidējo, kas var slēpt smagu koncentrāciju.
- Dežūra nes **psiholoģiskas izmaksas pat ar nulle faktisko peidžeru**; mēriet to atsevišķi no vispārējās apmierinātības.
- **Kapacitātes plānošana un dežūru slodze ir tieši savienotas**; nepietiekami nodrošināta infrastruktūra rada vairāk peidžeru un lielāku nastu.
- Izmantojiet dežūru datus **komplektēšanas un kapacitātes lēmumiem**, nekad individuālai snieguma novērtēšanai.
- Ilgtspējīga dežūru sistēma **aizsargā pašu uzticamību**, jo noguruši reaģētāji pieņem lēnākus, kļūdaināk lēmumus.

## Avoti un papildu literatūra

- *Site Reliability Engineering: How Google Runs Production Systems*, Betsy Beyer, Chris Jones, Jennifer Petoff un Niall Richard Murphy (red.) (dežūru prakse un ilgtspējīga operacionālā slodze).
- *The Site Reliability Workbook*, Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara un Stephen Thorne (red.) (praktiski norādījumi dežūru rotācijas dizainam).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, Christina Maslach un Michael P. Leiter (izdegšanas organizatoriskie cēloņi un iejaukšanās, piemērojama dežūru stresam).
- *Seeking SRE: Conversations About Running Production Systems at Scale*, David N. Blank-Edelman (red.) (praktiķu skatījumi uz ilgtspējīgu operāciju praksi).
