# 3.7 Izstrādātāju pieredzes aptaujas un DevEx metrikas

## Pārskats un motivācija

Šī tēma noslēdz 3. daļu ar praktisko mehāniku, kas padara katras iepriekšējās tēmas pašziņotos datus uzticamus: kā izveidot izstrādātāju pieredzes (DevEx) aptauju, kas rada patiesu signālu, nevis popularitātes konkursu, un kā apvienot aptaujas datus ar objektīvu instrumentēšanu metriku komplektā, uz ko organizācija patiesi var rīkoties. Katra šīs daļas tēma balstās uz kādu pašziņošanas veidu, visvairāk tieši apmierinātība un labsajūta (tēma 3.2), bet arī sniegums, komunikācija un plūsma gūst labumu no labi izveidotas aptaujas, un slikti izveidota aptauja grauj visu to vērtību vienlaikus.

**Izstrādātāju pieredze (DevEx)** ir plašāks, nesenāks ietvarojums, kas radies ap to pašu pamatideju, ko formalizēja SPACE: inženieru faktiskā, ikdienas pieredze darba paveikšanā, berze, rīki, kognitīvā slodze, atgriezeniskās saites cilpas, pati ir izmērāma, uzlabojama lieta, nevis tikai mīksta kultūras problēma. DevEx pētījumi, īpaši ietvars, ko ierosināja Abi Noda, Margaret-Anne Storey, Nicole Forsgren un Michaela Greiler, organizē šo pieredzi ap trim dimensijām: atgriezeniskās saites cilpām, kognitīvo slodzi un plūsmas stāvokli, kas cieši atbilst un paplašina SPACE dimensijas, ko šī daļa jau ir aptvērusi dziļi.

Lielām komandām atšķirība starp aptauju, kas rada uzticamu signālu, un tādu, kas rada troksni vai, vēl ļaunāk, aktīvi maldinošus datus, ir pilnībā dizaina detaļās, ko šī tēma aptver: jautājumu formulējumā, atbilžu skalas izvēlē, izlasē un ritmā un tajā, kā rezultāti tiek paziņoti atpakaļ respondentiem. Uzņēmumu un valsts organizācijas, kas veic šīs aptaujas mērogā, pa tūkstošiem inženieru, nevar atļauties kļūdīties, jo kļūdains instruments šādā mērogā rada pārliecinoši nepareizus secinājumus, kas veido reālus resursu piešķiršanas lēmumus.

## Galvenie principi

- **Aptaujas dizaina kvalitāte nosaka datu uzticamību daudz vairāk nekā aptaujas garums vai sarežģītība.** Īsa, labi izveidota aptauja katru reizi pārspēj garu, slikti izveidotu.
- **Atbilžu īpatsvars pats ir signāls**, ne tikai datu vākšanas metrika; krītošs īpatsvars bieži norāda uz erodējošu uzticību procesam.
- **Apvienojiet aptaujas datus ar objektīvu instrumentēšanu**, kur vien iespējams, ievērojot tēmas 1.5 instrumentēšanas principu; izmantojiet aptaujas datus konkrēti tam, ko objektīvi dati nevar fiksēt.
- **Aizveriet cilpu ar respondentiem.** Aptauja, kas nekad redzami neizraisa nekādas izmaiņas, māca cilvēkiem pārstāt to uztvert nopietni.
- **DevEx un SPACE ir viena un tā paša pamatā esošā rūpes papildinoši ietvarojumi**, nevis konkurējoši ietvari, starp kuriem izvēlēties.

## Ieteikumi

### Veidojiet jautājumus skaidrībai un izvairieties no vadošas vai divkāršas formulēšanas

Rakstiet aptaujas jautājumus, kas jautā tieši par vienu lietu, vienkāršā valodā, neiegulstot pieņēmumu pašā jautājumā. „Cik apmierināts jūs esat ar mūsu rīkiem un dokumentāciju?“ ir divkāršs jautājums, kas sajauc divas potenciāli ļoti atšķirīgas atbildes vienā mulsinošā atbildē. Sadaliet to divos atsevišķos jautājumos. Izvairieties no vadošas formulēšanas, piemēram, „cik daudz mūsu nesenais ieguldījums rīkos ir uzlabojis jūsu pieredzi?“, kas pieņem, ka uzlabojums notika, nevis neitrāli jautā, vai tas notika.

### Izmantojiet konsekventas atbilžu skalas un izmēģiniet jaunus jautājumus pirms plašas ieviešanas

Standartizējiet uz konsekventu atbilžu skalu (piecu vai septiņu punktu [Likerta skala](https://en.wikipedia.org/wiki/Likert_scale) ir izplatīta un labi izpētīta) visā jūsu aptaujas instrumentā, lai atbildes būtu salīdzināmas pa jautājumiem un laikā. Izmēģiniet jebkuru jaunu jautājumu ar nelielu grupu, pirms izlaižat to visā organizācijā, lai pieķertu neskaidru formulējumu vai negaidītu interpretāciju, pirms tā sabojā pilnu datu kopu.

### Uztveriet atbilžu īpatsvaru kā diagnostikas signālu pats par sevi

Izsekojiet aptaujas atbilžu īpatsvaru pa secīgiem cikliem un uztveriet krītošu īpatsvaru kā brīdinājuma zīmi, ko vērts izmeklēt tieši, līdzīgi kā uzticības signāls, kas apspriests tēmā 3.2. Krītošs atbilžu īpatsvars bieži norāda uz aptauju nogurumu, erodējošu uzticību, ka rezultāti noved pie rīcības, vai pieaugošām aizdomām, ka anonimitāte nav patiesi aizsargāta, un jebkurš no tiem pelna tiešu izmeklēšanu, nevis noraidīšanu kā vienkāršu datu vākšanas neērtību.

### Apvienojiet aptaujas datus ar objektīvu DevEx instrumentēšanu

Savienojiet subjektīvas aptaujas atbildes ar objektīviem signāliem, kur tie pastāv: būvēšanas laiku, testu komplekta izpildes laiku, lokālās izstrādes vides iestatīšanas laiku un plūsmas laika un pārtraukumu datiem no tēmas 3.6. Aptaujas atbilde, kas saka „mūsu būvēšana ir pārāk lēna“, kļūst daudz rīcībspējīgāka, savienota ar faktisko izmērīto būvēšanas laika tendenci, un kombinācija pieķer gadījumus, kur uztvere un objektīvā realitāte atšķiras jebkurā virzienā, ko vērts izmeklēt pats par sevi.

### Aizveriet cilpu: publicējiet rezultātus un redzamu turpmāko rīcību

Pēc katra aptaujas cikla publicējiet godīgu rezultātu kopsavilkumu, ieskaitot rezultātus, ko vadība varētu dot priekšroku neizcelt, un publiski apņemieties veikt vismaz vienu konkrētu darbību kā atbildi. Aptauja, kas neizraisa redzamu turpmāko rīcību, māca respondentiem, ka viņu godīgā ievade nav svarīga, kas pasliktina gan atbilžu īpatsvaru, gan atbilžu godīgumu katrā nākamajā ciklā. Šī cilpas aizvēršanas disciplīna bieži ir vienīgais lielākais noteicošais faktors tam, vai DevEx aptauju programma paliek noderīga vairākus gadus vai lēnām pārvēršas par atķeksēšanas vingrinājumu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Gara, visaptveroša aptauja | Bagāti, detalizēti dati pa daudzām tēmām | Zemāks atbilžu īpatsvars, lielāks nogurums, vairāk vietas slikti izveidotiem jautājumiem |
| Īsa, fokusēta aptauja | Augstāks atbilžu īpatsvars, vieglāk labi izveidot | Mazāks pārklājums; var palaist garām jaunu problēmu ārpus izvēlētā fokusa |
| Tikai aptaujas dati | Tieši fiksē subjektīvo pieredzi | Neaizsargāti pret novirzi un nevar pārbaudīt pret objektīvo realitāti |
| Aptauja, kas apvienota ar objektīvu instrumentēšanu | Pieķer atšķirību starp uztveri un realitāti, rīcībspējīgāka | Prasa vairāk datu integrācijas piepūles |

Galvenā spriedze ir **pārklājums pret atbilžu kvalitāti**. Garāka, visaptverošāka aptauja aptver vairāk, bet pasliktina atbilžu īpatsvaru un palielina risku, ka slikti izveidoti jautājumi tiek cauri; īsa, fokusēta aptauja iegūst labākas kvalitātes atbildes, bet riskē palaist garām kaut ko svarīgu ārpus tās tvēruma. Atrisiniet spriedzi, saglabājot galveno, atkārtoto aptauju īsu un labi izmēģinātu un izmantojot reizēm skaidri apzīmētas dziļās izpētes aptaujas konkrētām tēmām, kam vajag detalizētāku izpēti, nevis mēģinot aptvert visu katrā ciklā.

## Jautājumi apspriešanai ar komandu

1. **Vai esam kādreiz izmēģinājuši jaunu aptaujas jautājumu ar nelielu grupu, pirms izlaižam to plaši, vai jauni jautājumi iet tieši pilnā aptaujā?** Izmēģinājuma soļa izlaišana ir izplatīts veids, kā neskaidri vai divkārši jautājumi sabojā pilnu datu kopu, pirms kāds pamana, ka formulējums bija neskaidrs.

2. **Ko mūsu atbilžu īpatsvars ir darījis pēdējos vairākos aptaujas ciklos un vai esam izmeklējuši kritumu, ja tāds bija?** Uztveriet šo tendenci kā patiesu signālu, ko vērts apspriest, nevis datu vākšanas neērtību, ko garāmejot atzīmēt.

3. **Vai mēs apvienojam aptaujas datus ar kādu objektīvu instrumentēšanu vai subjektīvā uztvere mūsu ziņojumos stāv pilnībā viena pati?** Identificējiet vismaz vienu vietu, kur aptaujas jautājuma savienošana ar objektīviem datiem, būvēšanas laiku, izvietošanas biežumu, varētu padarīt rezultātu rīcībspējīgāku.

4. **Kādu konkrētu darbību esam veikuši kā tiešu, redzamu rezultātu mūsu pēdējam aptaujas ciklam un vai mēs paziņojām šo darbību atpakaļ respondentiem?** Ja godīga atbilde ir „nekas redzams“, šī plaisa, iespējams, jau erodē uzticību instrumentam, neatkarīgi no tā, vai tā jau ir parādījusies atbilžu īpatsvarā.

5. **Vai kādi no mūsu pašreizējiem aptaujas jautājumiem ir vadoši vai divkārši un vai mēs to pamanītu?** Pārskatiet savus faktiskos pašreizējos jautājumus pret šo konkrēto testu kā grupas vingrinājumu.

6. **Kā mūsu DevEx vai SPACE aptaujas dati salīdzinās ar objektīviem signāliem, kad abi šķiet nesaskanam, un ko šī nesaskaņa mums stāsta?** Gadījums, kur uztvere un objektīvie dati atšķiras, bieži ir diagnostiski vērtīgāks nekā gadījums, kur tie sakrīt, jo pati plaisa ir informatīva.

## Nozaru skatījums

**Jaunuzņēmums.** Vienkārša, ļoti īsa pulsa aptauja, dažkārt tikai viens vai divi jautājumi, veikta neformāli un bieži, šajā mērogā parasti ir pietiekama, un formāla instrumenta dizaina stingrība ir mazāk svarīga, kad dibinātājs joprojām var regulāri tieši sarunāties ar gandrīz visiem.

**Mazs uzņēmums.** Bezmaksas vai lēts aptauju rīks ar īsu, pielāgotu jautājumu kopumu, veikts ik ceturksni, aptver lielāko daļu vērtības šeit bez speciālas aptauju dizaina pieredzes nepieciešamības. Prioritizējiet cilpas aizvēršanas disciplīnu pār sarežģītību; pat maza komanda gūst labumu no redzamas rīcības uz to, ko īsa aptauja atklāj.

**Liels uzņēmums.** Aptaujas dizaina kvalitāte šajā mērogā ir ārkārtīgi svarīga, jo kļūdains jautājums vai pārkāpta anonimitātes garantija sabojā datus pa tūkstošiem respondentu vienlaikus, un rezultātā iegūtie pārliecinoši nepareizie secinājumi var novirzīt nozīmīgus resursu piešķiršanas lēmumus. Ieguldiet reālā aptauju dizaina pieredzē vai sadarbojieties ar izveidotu DevEx mērīšanas platformu, nevis būvējiet ad hoc instrumentu iekšēji.

**Valsts sektors.** Atbilžu īpatsvars un uzticība ir īpaši trausli organizācijās, kur darbinieki jau var būt piesardzīgi attiecībā uz to, kā dati tiek izmantoti iekšēji. Pārmērīgi ieguldiet pārredzamās anonimitātes garantijās un redzamā turpmākajā rīcībā konkrēti, lai veidotu uzticību, kas padara godīgu atbilžu īpatsvaru sasniedzamu kontekstā, kur skepse par datu izmantošanu jau var būt augstāka nekā tipiskā privātā sektora vidē.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmuma sākotnējā DevEx aptauja ietvēra jautājumu, kas lūdza inženierus novērtēt „apmierinātību ar rīkiem un procesu“, divkāršu jautājumu, kas sajauca divas ļoti atšķirīgas bažas. Kad apvienotais rezultāts atgriezās viduvējs, vadība nevarēja pateikt, vai problēma bija rīkos, procesā vai abos, un sākotnējie novēršanas pasākumi divus ceturkšņus bija vērsti uz nepareizo jomu. Jautājuma sadalīšana nākamajā pārskatā atklāja, ka rīku rādītājs patiesībā bija spēcīgs un procesa rādītājs bija slikts, novirzot ieguldījumu uz apgrūtinoša laidiena apstiprināšanas procesa vienkāršošanu, kas radīja izmērāmu apmierinātības uzlabojumu vienā ceturksnī, atšķirībā no agrākās uz rīkiem vērstās piepūles, kas bija parādījusi maz ietekmes.

**Valsts sektors.** Valsts digitālās aģentūras pirmajai DevEx aptaujai bija atbilžu īpatsvars zem 30%, un iekšējais pārskats atklāja, ka darbinieki plaši uzskatīja, pareizi, kā izrādījās, ka atsevišķi vadītāji varēja redzēt, kas bija un kas nebija atbildējis, kaut arī apkopotajiem rezultātiem bija jābūt anonīmiem. Aģentūra pārgāja uz patiesi neatkarīgu, trešās puses aptauju platformu ar pārbaudītu anonimitāti, skaidri un atkārtoti paziņoja par izmaiņām un publicēja skaidru iepriekšējā cikla rezultātu kopsavilkumu kopā ar trim konkrētām darbībām, kas veiktas kā atbilde. Atbilžu īpatsvars pieauga virs 70% divu ciklu laikā, un aģentūras vadība konkrēti atzina patiesās anonimitātes un redzamās turpmākās rīcības kombināciju kā iemeslu, kāpēc uzticība instrumentam atguvās.

## Biznesa pamatojums: motivācija, ROI un TCO

Labi izveidotas DevEx aptauju programmas atdeve ir uzticami, rīcībspējīgi dati par dimensiju, izstrādātāju pieredzi, kas citādi paliek neredzama, līdz tā parādās kā aiztecināšana vai piegādes palēnināšanās. Programmatūras uzņēmuma piemērs iepriekš parāda dizaina kļūdīšanās izmaksas: divi ceturkšņi nepareizi virzītas novēršanas piepūles tāpēc, ka viens slikti formulēts jautājums sajauca divas atšķirīgas bažas.

Kopējās īpašumtiesību izmaksas ietver aptauju rīkus, dizaina un izmēģināšanas disciplīnu, ko šī tēma iesaka, un pastāvīgo apņemšanos aizvērt cilpu ar redzamu turpmāko rīcību katrā ciklā. Šī apņemšanās, vairāk nekā jebkuras rīku izmaksas, nosaka, vai aptauju programma paliek noderīga gadiem vai pārvēršas par atķeksēšanas vingrinājumu, kas laika gaitā rada arvien mazāk uzticamus datus.

## Antimodeļi un lamatas

- **Divkārši vai vadoši jautājumi:** sajauc atšķirīgas bažas vai novirza atbildes, un bieži paliek nepamanīti bez izmēģināšanas.
- **Izmēģinājuma soļa izlaišana jauniem jautājumiem:** ļauj neskaidram formulējumam sabojāt pilna mēroga datu kopu.
- **Krītoša atbilžu īpatsvara ignorēšana:** palaiž garām svarīgu uzticības signālu pats par sevi.
- **Nekad neaizverot cilpu ar redzamu turpmāko rīcību:** māca respondentiem, ka godīgā ievade nav svarīga, pasliktinot nākotnes datu kvalitāti.
- **Aptaujas datu uztveršana kā pietiekamu pašiem par sevi, bez objektīva apstiprinājuma:** palaiž garām gadījumus, kur uztvere un realitāte atšķiras jebkurā virzienā.
- **Vājas vai nepārbaudāmas anonimitātes garantijas:** vienīgais ātrākais veids, kā sabrukt gan atbilžu īpatsvaram, gan atbilžu godīgumam.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Aptaujas jautājumi ir ad hoc un neizmēģināti, atbilžu īpatsvars netiek izsekots kā signāls, un rezultāti reti noved pie redzamas rīcības.
- **2. līmenis, Attīstība:** Pastāv zināma aptauju dizaina disciplīna, bet izmēģināšana ir nekonsekventa un cilpa netiek uzticami aizvērta ar respondentiem.
- **3. līmenis, Standartizācija:** Jautājumi tiek izmēģināti pirms ieviešanas, atbilžu īpatsvars tiek izsekots un izmeklēts, kad tas krītas, un rezultāti tiek konsekventi publicēti ar vismaz vienu konkrētu turpmāko darbību.
- **4. līmenis, Pārvaldība:** Aptaujas dati tiek sistemātiski apvienoti ar objektīvu instrumentēšanu, un atšķirība starp abiem tiek aktīvi izmeklēta kā diagnostikas signāls.
- **5. līmenis, Orķestrēšana:** Organizācijai ir nobriedusi, uzticama, daudzgadu aptauju programma ar konsekventi augstu atbilžu īpatsvaru, pierādāmu redzamu rīcību no katra cikla un pieredzi slikti izveidotu jautājumu pieķeršanā un labošanā, pirms tie sabojā datus.

## Idejas diskusijai

1. Vai kāds pašreizējais aptaujas jautājums mūsu instrumentā kādreiz ir mulsinājis vai maldinājis respondentu?
2. Kāda bija pēdējā konkrētā darbība, ko veicām kā tiešu aptaujas datu rezultātu?
3. Kā mēs zinātu, vai mūsu anonimitātes garantija ir pārkāpta, pat nejauši?
4. Kur mūsu aptaujas dati sakrīt vai nesakrīt ar objektīvu instrumentēšanu un ko tas mums stāsta?
5. Ko vajadzētu, lai divkāršotu mūsu pašreizējo atbilžu īpatsvaru?

## Galvenie secinājumi

- Aptaujas **dizaina kvalitāte**, skaidri, vienas koncepcijas, nenovirzīti jautājumi, ir svarīgāka par garumu vai sarežģītību.
- **Atbilžu īpatsvars ir signāls pats par sevi**; izmeklējiet kritumu, nevis uztveriet to kā vienkāršu neērtību.
- **Apvienojiet aptaujas datus ar objektīvu instrumentēšanu**, lai pieķertu atšķirību starp uztveri un realitāti.
- **Aizveriet cilpu**: publicējiet rezultātus un redzamu turpmāko rīcību katru ciklu, citādi uzticība instrumentam erodēs.
- **DevEx un SPACE ir papildinoši**, nevis konkurējoši, viena un tā paša pamatā esošā rūpes par izstrādātāju pieredzi ietvarojumi.

## Avoti un papildu literatūra

- Noda, Abi, Margaret-Anne Storey, Nicole Forsgren un Michaela Greiler, "DevEx: What Actually Drives Productivity," *ACM Queue* (2023): DevEx ietvars ar atgriezeniskās saites cilpām, kognitīvo slodzi un plūsmas stāvokli.
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck un Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Ask Your Developer: How to Harness the Power of Software Developers and Win in the 21st Century*, Jeff Lawson (organizatoriskais ieguldījums izstrādātāju pieredzē).
- *Designing and Conducting Survey Research: A Comprehensive Guide*, Louis M. Rea un Richard A. Parker (vispārīga aptauju dizaina metodoloģija, piemērojama DevEx instrumentiem).
