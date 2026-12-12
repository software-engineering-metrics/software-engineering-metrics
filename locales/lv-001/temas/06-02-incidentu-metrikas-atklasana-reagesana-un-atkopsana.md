# 6.2 Incidentu metrikas: atklāšana, reaģēšana un atkopšana

## Pārskats un motivācija

Šī tēma mēra to, kas notiek, kad tēmas 6.1 kļūdu budžets tiek iztērēts caur faktisku kļūmi: **incidentu** (incident), neplānotu notikumu, kas pasliktina vai pārtrauc pakalpojumu. Četras metrikas veido standarta vārdnīcu tam, cik labi organizācija ar to tiek galā: **vidējais atklāšanas laiks (MTTD)**, cik ilgi, pirms organizācija pamana, ka kaut kas nav kārtībā; **vidējais apstiprināšanas laiks (MTTA)**, cik ilgi, pirms kāds uzņemas atbildību par reaģēšanu; **vidējais atrisināšanas** vai **atkopšanas laiks (MTTR)**, cik ilgi, līdz pakalpojums ir atjaunots, tas pats jēdziens, ko tēma 2.10 aptvēra konkrēti izvietošanas izraisītām kļūmēm, tagad vispārināts uz jebkuru incidentu neatkarīgi no cēloņa; un **incidentu biežums**, vienkārši cik bieži incidenti vispār notiek.

Šīs tēmas galvenā problēma, atbalsojot tēmas 2.10 attieksmi pret izmaiņu kļūmju īpatsvaru, ir tā, ka šie skaitļi ir tik uzticami, cik uzticama ir organizatoriskā kultūra ap incidentu godīgu ziņošanu un klasificēšanu. Komandai, kas baidās no vainas par incidentu, ir katrs stimuls nepietiekami ziņot, aizkavēt apstiprināšanu, lai izvairītos no „pulksteņa“, vai klasificēt nopietnu notikumu kā nelielu, lai aizsargātu savas metrikas. **[Nevainojošā](https://en.wikipedia.org/wiki/Just_culture) pēcanalīzes** prakse, ko aizsāka tādas organizācijas kā Etsy un formalizēja Google SRE literatūra, eksistē tieši, lai novērstu šo stimulu, un šī tēma uztver to kā priekšnoteikumu uzticamiem incidentu datiem, nevis kā neobligātu kultūras sīkumu, kas uzslāņots virs metrikām.

Lielām komandām incidentu metrikas atklāj, vai organizācijas atklāšanas un reaģēšanas spēja, tēmas 2.10 atcelšanas rīki starp citiem ieguldījumiem, patiesi darbojas reālos, daudzveidīgos apstākļos, ne tikai konkrētajā izvietošanas izraisītās kļūmes scenārijā, ko šī tēma aptvēra. Uzņēmumu un valsts organizācijas, kas darbina kritisko infrastruktūru, ir atkarīgas no šīm metrikām gan iekšēji, lai virzītu patiesus operacionālos uzlabojumus, gan ārēji, lai parādītu klientiem, regulatoriem vai sabiedrībai, ka incidenti tiek risināti kompetenti un laika gaitā uzlabojas.

## Galvenie principi

- **Nevainojoša kultūra ir priekšnoteikums uzticamiem incidentu datiem**, nevis neobligāts papildinājums; vainas bailes bojā ziņošanu, apstiprināšanas ātrumu un smaguma klasifikāciju vienādi.
- **Atklāšana, apstiprināšana un atrisināšana ir atšķirīgas fāzes ar atšķirīgiem labojumiem.** Lēns kopējais atkopšanas laiks var slēpt ļoti atšķirīgas pamatā esošas problēmas atkarībā no tā, kura fāze faktiski ir lēna.
- **Incidentu biežums un MTTR ir savienots signāls**, līdzīgi DORA izmaiņu kļūmju īpatsvaram un atkopšanas laikam (tēma 2.10): neviens atsevišķi nestāsta pilnu stāstu.
- **Smaguma klasifikācijai vajag tādu pašu stingrību kā izlaisto defektu klasifikācijai** (tēma 5.1): konsekventi, dokumentēti kritēriji, nevis ad hoc spriedums.
- **Pēcanalīzes vērtība ir sistēmiskā mācīšanās, nevis skaitļa radīšana.** Metrika ir labas prakses blakusprodukts, nevis tās mērķis.

## Ieteikumi

### Sadaliet incidentu reaģēšanas laiku tā atšķirīgajās fāzēs

Mēriet un ziņojiet atklāšanas laiku (no kļūmes faktiskās sākuma līdz brīdim, kad kāds pamana), apstiprināšanas laiku (no paziņojuma līdz brīdim, kad kāds uzņemas atbildību) un atrisināšanas laiku (no atbildības uzņemšanās līdz patiesai atkopšanai) atsevišķi, nevis tikai vienu, sajauktu kopsummu. Katra fāze norāda uz atšķirīgu labojumu: lēna atklāšana norāda uz uzraudzības un brīdināšanas plaisu, lēna apstiprināšana norāda uz dežūru procesa vai eskalācijas problēmu, un lēna atrisināšana norāda uz rīku, darbības grāmatu vai diagnostikas spējas plaisu (tēma 2.10 to aptver konkrēti izvietošanas izraisītām kļūmēm).

### Izveidojiet un aizsargājiet patiesi nevainojošu pēcanalīzes procesu

**Nevainojoša pēcanalīze** izmeklē, kas notika un kāpēc sistēma ļāva tam notikt, skaidri izvairoties no vainas piedēvēšanas indivīdam par kļūdu, ko jebkurš saprātīgs cilvēks tajos pašos apstākļos, ar to pašu informāciju, ticami varēja izdarīt. Aizsargājiet šo disciplīnu aktīvi: vadība, kas modelē nesodošas reakcijas uz incidentiem, skaidra rakstiska politika un ieradums jautāt „kas mūsu sistēmā ļāva tam notikt“, nevis „kas to izdarīja“ ir visi nepieciešami, pastāvīgi ieguldījumi, nevis vienreizējs politikas paziņojums.

### Klasificējiet smagumu ar konsekventiem, dokumentētiem, auditētiem kritērijiem

Piemērojiet to pašu disciplīnu, ko tēma 5.1 iesaka izlaistajiem defektiem, incidentu smaguma klasifikācijai: fiksēta, dokumentēta skala, pamatota uz faktisko klientu vai biznesa ietekmi, piemērota konsekventi pa komandām, periodiski auditēta novirzei. Nekonsekventa klasifikācija, dažas komandas dāsnas, dažas stingras, padara organizācijas mēroga incidentu datus tikpat neuzticamus salīdzināšanai, kā būtu nekonsekventi klasificēti defektu dati.

### Izsekojiet incidentu biežumu un MTTR kopā, nekad atsevišķi

Uzlabojošs MTTR līdzās pieaugošam incidentu biežumam var norādīt uz komandu, kas kļūst labāka ugunsgrēku dzēšanā, kamēr pamatā esošā sistēmas uzticamība faktiski pasliktinās; krītošs incidentu biežums līdzās pasliktinošam MTTR var norādīt uz retākām, bet smagākām, grūtāk diagnosticējamām kļūmēm, kas aizstāj biežas nelielas. Pārskatiet abus kopā, tieši atspoguļojot ātruma un stabilitātes savienošanas disciplīnu no 2. daļas DORA metrikām, lai iegūtu godīgu kombinēto ainu.

### Izgūstiet un izsekojiet sistēmiskus rīcības punktus no pēcanalīzēm, ne tikai metrikas

Pēcanalīzes procesa patiesā vērtība ir konkrētie, sistēmiskie rīcības punkti, ko tas rada: pievienots trūkstošs brīdinājums, uzlabota darbības grāmata, novērsts vienas kļūmes punkts. Izsekojiet šos rīcības punktus līdz pabeigšanai ar tādu pašu disciplīnu kā tehniskā parāda uzkrājumu no tēmas 4.5, jo pēcanalīze, kas rada ieskatu, bet nav turpmākas rīcības, izšķērdē organizatorisko mācīšanos, ko process ir paredzēts fiksēt.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Sajaukta, viena incidentu reaģēšanas laika metrika | Vienkārši ziņot | Slēpj, kura konkrētā fāze, atklāšana, apstiprināšana, atrisināšana, ir faktiskā problēma |
| Pēc fāzēm sadalītas incidentu metrikas | Diagnostiskas, norāda tieši uz pareizo labojumu | Prasa rūpīgāku katras fāzes pārejas instrumentēšanu |
| Uz vainošanu vērsta incidentu pārskatīšana | Šķiet atbildīga, apmierina vēlmi piešķirt atbildību | Bojā turpmāko ziņošanas godīgumu un reti novērš faktisko sistēmisko cēloni |
| Nevainojoša pēcanalīzes prakse | Rada godīgus datus un patiesus sistēmiskus labojumus | Prasa ilgstošu kultūras ieguldījumu un vadības disciplīnu uzturēšanai |

Galvenā spriedze ir **individuālās atbildības pievilcība pret praktisko vajadzību pēc godīgas ziņošanas**. Indivīda vainošana pēc incidenta var šķist apmierinoša un var izskatīties pēc izlēmīgas vadības, bet tā uzticami bojā katra turpmākā incidenta datus, jo cilvēki nepietiekami ziņo, aizkavē apstiprināšanu vai nepareizi klasificē smagumu, kad baidās no personiskām sekām. Atrisiniet spriedzi par labu nevainojošai praksei apzināti un konsekventi, saprotot, ka patiesa atbildība nāk no tās sistēmas labošanas, kas ļāva kļūmei notikt, nevis no tā indivīda sodīšanas, kurš nejauši bija klāt, kad tā notika.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs sadalām incidentu reaģēšanas laiku atklāšanas, apstiprināšanas un atrisināšanas fāzēs vai izsekojam tikai vienu sajauktu skaitli?** Ja pastāv tikai sajaukts skaitlis, izvēlieties nesenu nozīmīgu incidentu un mēģiniet retroaktīvi rekonstruēt fāžu sadalījumu, lai redzētu, ko tas būtu atklājis.

2. **Vai mūsu komanda patiesi ticētu, ka mūsu pēcanalīzes process ir nevainojošs, vai bailes no sekām joprojām veido to, kā incidenti tiek ziņoti un apspriesti?** Jautājiet to tieši un godīgi; norādīta nevainojoša politika, kas faktiski netiek dzīvota, nerada uzticamus datus.

3. **Vai divas dažādas komandas klasificētu viena un tā paša incidenta smagumu vienādi?** Izvēlieties reālu, neskaidru pagātnes incidentu un lūdziet pārstāvjiem no dažādām komandām to klasificēt neatkarīgi, pēc tam salīdziniet rezultātus.

4. **Vai mēs pārskatām incidentu biežumu un MTTR kopā vai vienam tiek pievērsta lielāka uzmanība nekā otram?** Pārbaudiet savu faktisko ziņošanas praksi un pārskatus šim savienojumam, atspoguļojot to pašu disciplīnu, ko tēma 2.10 iesaka DORA stabilitātes metrikām.

5. **Kāds procents no mūsu pēcanalīzes rīcības punktiem pēdējo sešu mēnešu laikā ir faktiski pabeigts?** Ja jūs to pašlaik neizsekojat, šo plaisu ir vērts nosaukt; pēcanalīzes process ar zemu rīcības punktu pabeigšanas līmeni rada ieskatu bez turpmākās rīcības.

6. **Vai bailes no vainas ir kādreiz izraisījušas kāda aizkavēšanos ziņot par incidentu vai to apstiprināt?** Tas ir neērts, bet svarīgs jautājums; godīga atbilde „jā, un lūk, kas notika“ ir daudz vērtīgāka jūsu incidentu procesa veselībai nekā refleksīvs „nē“.

## Nozaru skatījums

**Jaunuzņēmums.** Incidentu reaģēšana bieži ir neformāla nepieciešamības dēļ ar nelielu komandu, un formāla fāžu sadalīšana sākumā var būt nevajadzīga. Ieradums, ko vērts pieņemt agri, ir nevainojošas diskusijas normas jau no pašā pirmā incidenta, jo agri izveidotus kultūras ieradumus ir daudz vieglāk uzturēt nekā pēc tam pārveidot, kad vainošanas modelis jau ir iesakņojies.

**Mazs uzņēmums.** Vienkāršs, koplietots incidentu žurnāls, pat neformāls, ar pamata smaguma klasifikāciju un īsu nevainojošu retrospektīvu jebkam nozīmīgam, aptver lielāko daļu šīs tēmas vērtības bez sarežģītu rīku vai speciālas incidentu pārvaldības platformas nepieciešamības.

**Liels uzņēmums.** Konsekventu smaguma klasifikāciju un patiesu, ilgstošu nevainojošu kultūru ir grūtāk uzturēt mērogā, un abas ir būtiskas uzticamiem, salīdzināmiem incidentu datiem pa desmitiem komandu. Ieguldiet dokumentētos klasifikācijas kritērijos, periodiskā auditēšanā un aktīvā vadības nevainojošas reakcijas modelēšanā, jo kultūras novirze uz vainošanu mēdz iezagties pakāpeniski bez apzinātas, pastāvīgas pretspiediena.

**Valsts sektors.** Incidenti, kas ietekmē publiskos pakalpojumus vai kritisko infrastruktūru, bieži saskaras ar ārēju pārbaudi, mediju uzmanību vai formālu izmeklēšanu, kas rada spēcīgu spiedienu uz vainīgā meklēšanu, kas var tieši graut iekšējo nevainojošo praksi, ja to aktīvi nepārvalda. Uzturiet skaidru iekšējo nevainojošo disciplīnu patiesai sistēmiskai mācīšanās, atsevišķi no jebkura ārēja atbildības procesa, kas var sekot nopietnam incidentam, un paziņojiet šo atšķirību darbiniekiem skaidri.

## Piemēri

**Uzņēmums.** Maksājumu uzņēmuma inženierijas kultūra gadiem bija neformāli uztvērusi incidentus kā kaut ko, ko minimizēt, ātri apstiprinot, lai neizskatītos atbildīga, kas noveda pie konsekventi sliktiem atklāšanas un apstiprināšanas laikiem, ko vadība sākotnēji attiecināja uz nepietiekamiem uzraudzības rīkiem. Kultūras pārmaiņa uz patiesi nevainojošām pēcanalīzēm, ieskaitot vadību, kas publiski un konkrēti slavēja ātru, godīgu incidentu apstiprināšanu, nevis tikai ātru atrisināšanu, radīja izmērāmu uzlabojumu gan atklāšanas, gan apstiprināšanas laikā divos ceturkšņos, atklājot, ka sākotnējais vājais posms bija kultūras, vainas bailes, nevis tehnisks, nepietiekami rīki, kā sākotnēji pieņemts.

**Valsts sektors.** Sabiedriskā transporta aģentūras operāciju centrs vēsturiski bija klasificējis gandrīz katru pakalpojuma traucējumu kā „nelielu“ savā iekšējā incidentu žurnālā, modeli, ko jauns drošības direktors uzskatīja par aizdomīgu, ņemot vērā pastāvīgās, neformālās lauka darbinieku sūdzības par nopietnām atkārtotām problēmām. Izmeklēšana atklāja, ka „nelielā“ klasifikācija ļāva izvairīties no apgrūtinoša formāla ziņošanas procesa, kas bija nepieciešams augstākiem smaguma līmeņiem, radot neparedzētu stimulu klasificēt par zemu. Aģentūra vienkāršoja savas formālās ziņošanas prasības visiem smaguma līmeņiem un skaidri aizsargāja darbiniekus no vainas par godīgu smaguma ziņošanu, un turpmākie incidentu dati parādīja precīzāku un ievērojami augstāku patiesi nozīmīgu traucējumu līmeni, beidzot dodot vadībai godīgu ainu, pret ko prioritizēt infrastruktūras ieguldījumus.

## Biznesa pamatojums: motivācija, ROI un TCO

Patiesi nevainojošu, labi klasificētu, pēc fāzēm sadalītu incidentu metriku atdeve ir godīgi dati, kas faktiski virza sistēmisku uzlabošanu, nevis mierinoša, bet nepatiesa aina, ko rada ar bailēm virzīta nepietiekama ziņošana vai nepareiza klasifikācija. Maksājumu uzņēmuma piemērs iepriekš to parāda konkrēti: kultūras labojums, nevis rīku ieguldījums, atrisināja to, ko vadība bija nepareizi diagnosticējusi kā tehnisku atklāšanas problēmu.

Kopējās īpašumtiesību izmaksas galvenokārt ir kultūras un procesa ieguldījums: ilgstoša vadības apņemšanās nevainojošai praksei, dokumentēti un auditēti smaguma klasifikācijas kritēriji un disciplīna izsekot pēcanalīzes rīcības punktus līdz pabeigšanai. Šis ieguldījums maksā mazāk nekā alternatīva, incidentu metriku programma, kas rada pārliecinoši nepareizus datus, jo bailes ir sabojājušas katru tās ievadi.

## Antimodeļi un lamatas

- **Uz vainošanu vērsta incidentu pārskatīšana:** bojā ziņošanas godīgumu, apstiprināšanas ātrumu un smaguma klasifikāciju katram turpmākajam incidentam.
- **Tikai sajaukta reaģēšanas laika skaitļa izsekošana:** slēpj, kura konkrētā fāze, atklāšana, apstiprināšana, atrisināšana, patiesi ir problēma.
- **Nekonsekventa smaguma klasifikācija pa komandām:** padara organizācijas mēroga incidentu datus neuzticamus salīdzināšanai.
- **Incidentu biežuma un MTTR pārskatīšana atsevišķi:** palaiž garām kombinēto, godīgo ainu, ko sniedz savienotais signāls.
- **Pēcanalīzes process, kas rada ieskatu, bet nav pabeigtu rīcības punktu:** izšķērdē organizatorisko mācīšanos, ko process ir paredzēts fiksēt.
- **Norādīta nevainojoša politika, ko vadība faktiski nedzīvo:** rada tādu pašu ar bailēm virzītu datu bojāšanu kā atklāti uz vainošanu vērsta kultūra.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Incidentu reaģēšana ir neformāla, ziņošana ir nekonsekventa un uz vainošanu vērsta kultūra aktīvi atrunā no godīgas ziņošanas.
- **2. līmenis, Attīstība:** Pastāv zināma incidentu izsekošana, bet smaguma klasifikācija ir nekonsekventa un nevainojošā prakse ir norādīta, bet netiek konsekventi dzīvota.
- **3. līmenis, Standartizācija:** Pēc fāzēm sadalītas incidentu metrikas ar konsekventu, dokumentētu smaguma klasifikāciju tiek izsekotas visā organizācijā, ar patiesi nevainojošu pēcanalīzes praksi.
- **4. līmenis, Pārvaldība:** Incidentu biežums un MTTR tiek pārskatīti kopā, pēcanalīzes rīcības punkti tiek izsekoti līdz pabeigšanai un klasifikācija tiek periodiski auditēta konsekvencei.
- **5. līmenis, Orķestrēšana:** Organizācijai ir pierādīta, ilgstoša nevainojošas prakses vēsture, kas rada godīgus datus un patiesus sistēmiskus labojumus, un incidentu metrikas tieši un uzticami informē uzticamības ieguldījumu lēmumus.

## Idejas diskusijai

1. Vai mūsu pēcanalīzes process izturētu godīgu pārbaudi, vai tas patiesi ir nevainojošs?
2. Kāds ir mūsu lēnākā nesenā incidenta fāžu sadalījums, atklāšana, apstiprināšana, atrisināšana?
3. Vai divas komandas klasificētu mūsu pēdējā nozīmīgā incidenta smagumu vienādi?
4. Kāds procents no mūsu nesenajiem pēcanalīzes rīcības punktiem ir faktiski pabeigts?
5. Vai bailes no vainas ir kādreiz veidojušas to, kā incidents tika ziņots vai apspriests mūsu komandā?

## Galvenie secinājumi

- **Nevainojoša pēcanalīzes kultūra ir priekšnoteikums** uzticamiem incidentu datiem; vainas bailes bojā ziņošanu, apstiprināšanas ātrumu un klasifikāciju vienādi.
- Sadaliet reaģēšanas laiku **atklāšanas, apstiprināšanas un atrisināšanas** fāzēs, katra norāda uz atšķirīgu labojumu.
- Klasificējiet smagumu ar **konsekventiem, dokumentētiem, auditētiem kritērijiem**, atspoguļojot tēmas 5.1 izlaisto defektu disciplīnu.
- Pārskatiet **incidentu biežumu un MTTR kopā**, nekad atsevišķi, tā pati savienošanas disciplīna kā DORA stabilitātes metrikām.
- Izsekojiet **pēcanalīzes rīcības punktus līdz pabeigšanai**; metrika ir labas prakses blakusprodukts, nevis tās mērķis.

## Avoti un papildu literatūra

- *Site Reliability Engineering: How Google Runs Production Systems*, Betsy Beyer, Chris Jones, Jennifer Petoff un Niall Richard Murphy (red.) (nevainojošā pēcanalīzes prakse un incidentu metrikas).
- *The Site Reliability Workbook*, Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara un Stephen Thorne (red.) (praktiski incidentu reaģēšanas un pēcanalīzes norādījumi).
- *The Field Guide to Understanding Human Error*, Sidney Dekker (pamatarguments par sistēmisku, nevainojošu kļūmju izmeklēšanu).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog (2012): agrīna, ietekmīga nevainojošās prakses formulējums programmatūras operācijās.
