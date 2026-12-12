# 8.1 Inženierijas metriku informācijas paneļa dizains

## Pārskats un motivācija

Katrai metrikai, ko šī grāmata ir aptvērusi, galu galā jādzīvo kaut kur, kur reāli cilvēki faktiski skatās, un slikti izstrādāts [informācijas panelis](https://en.wikipedia.org/wiki/Dashboard_(business)) var atcelt rūpīgo darbu katrā iepriekšējā tēmā: godīgas, labi pārvaldītas, ar aizsargbarjerām savienotas metrikas, kas pasniegtas negodīgi, pārblīvēti vai nepareizai auditorijai, rada tieši to apjukumu un neuzticību, ko šī grāmata ir strādājusi novērst. Šī tēma ir par informācijas paneļa dizaina konkrēto amatu: izvēli, ko rādīt kam, vizualizēšanu godīgi un visa artefakta strukturēšanu tā, lai tas faktiski tiktu izmantots lēmumu pieņemšanai, nevis ignorēts vai, vēl ļaunāk, nepareizi nolasīts.

Galvenā disciplīna, ko šī tēma iesaka, ir uz auditoriju orientēts dizains. Informācijas panelim, kas veidots atsevišķas inženierijas komandas ikdienas sapulcei, vajag citas metrikas, citu detalizācijas pakāpi un citu vizuālo blīvumu nekā tādam, kas veidots ceturkšņa vadības pārskatam, un viens, visiem derošs informācijas panelis, kas mēģina apkalpot abas auditorijas, parasti neapkalpo labi nevienu. Šī tēma uztver informācijas paneļa dizainu kā patiesu dizaina disciplīnu, nevis tikai ziņošanas pēcdomu, visā tekstā balstoties uz tēmas 1.6 statistiskā godīguma principiem: katra vizualizācijas izvēle vai nu palīdz, vai kavē lasītāja spēju izdarīt pareizo secinājumu no datiem.

Lielām komandām informācijas paneļa dizains ir vieta, kur šīs grāmatas daudzās individuālās metriku līmeņa aizsargbarjeras vai nu izdzīvo praksē, vai tiek pazaudētas. Uzņēmumu organizācijām, kas darbina desmitiem komandu informācijas paneļu, vajag konsekvenci bez stingrības, koplietotus standartus, kas tomēr ļauj apmierināt katras auditorijas specifiskās vajadzības; valsts organizācijām, kuru informācijas paneļi var saskarties ar publisku pārbaudi vai kalpot par pamatu uzraudzības ziņošanai, šīs tēmas ieteiktie godīgas vizualizācijas standarti jāpiemēro ar īpašu stingrību, jo ārēja pārskatītāja atklāts maldinošs grafiks kaitē ticamībai tālu pāri konkrētajai iesaistītajai metrikai.

## Galvenie principi

- **Veidojiet konkrētai auditorijai un lēmumam, nevis visaptverošam segumam.** Informācijas panelis, kas mēģina apkalpot visus, parasti neapkalpo labi nevienu.
- **Katra vizualizācijas izvēle vai nu palīdz, vai aktīvi maldina.** Piemērojiet tēmas 1.6 statistisko godīgumu stingri: reāla tendence, godīgas asis, redzama nenoteiktība.
- **Mazāk, labi izvēlētu metriku pārspēj visaptverošu segumu.** Šīs grāmatas vadošais princips, kopš tēmas 1.1, attiecas tieši uz informācijas paneļa dizainu.
- **Informācijas panelim vajag īpašnieku un pārskatīšanas ritmu**, tieši kā jebkurai citai pārvaldītai metrikai (tēma 1.4), citādi tas sabrūk par neuzturētu, neuzticamu artefaktu.
- **Aizsargbarjeru pāri pieder vienā skatā.** Nekad neatdaliet stimulētu metriku no tās aizsargbarjeras uz dažādiem informācijas paneļiem vai dažādām sadaļām.

## Ieteikumi

### Izstrādājiet atšķirīgus informācijas paneļus atšķirīgām auditorijām un lēmumiem

Veidojiet atsevišķus, mērķspecifiskus skatus, nevis vienu informācijas paneli, kas apkalpo katru auditoriju: komandas līmeņa operacionālo informācijas paneli (ikdienas vai iknedēļas ritms, detalizētas piegādes un kvalitātes metrikas komandas pašas lietošanai), vadības informācijas paneli (ikmēneša vai ceturkšņa ritms, rezultātiem svērts pēc tēmas 7.4, mazāk metriku, vairāk konteksta) un, kur piemērojams, ārēji vērstu informācijas paneli (klientiem, uzraudzības struktūrām vai sabiedrībai, rūpīgi pārvaldītu pēc tēmas 1.4 seku mērogotās stingrības). Katrs apkalpo atšķirīgu lēmumu un ir jāveido konkrēti šim lēmumam, nevis kā filtrēts skats uz vienu galveno informācijas paneli.

### Piemērojiet godīgas vizualizācijas standartus konsekventi

Sekojiet tēmas 1.6 statistiskā godīguma principiem kā stingrām dizaina prasībām, nevis neobligātam spodrinājumam: sāciet vērtību asis no nulles, ja vien nav dokumentēts, redzams izņēmums, rādiet tendenci laika gaitā, nevis vienu momentuzņēmumu, izmantojiet mediānas un procentiles, nevis vidējos, šķībiem datiem, un anotējiet kontekstu (izvietošanas, incidenti, organizatoriskas izmaiņas), lai lasītājs varētu atšķirt patiesu nobīdi no trokšņa. Izvairieties no konkrētajām grafiku manipulācijām, ko tēma 1.6 nosauca tieši: dubultās ass, kas norāda uz viltus korelāciju, atlasīti datumu diapazoni un 3-D efekti, kas kropļo proporcijas.

### Nekad neatdaliet metriku no tās savienotās aizsargbarjeras uz dažādiem skatiem

Sekojot tēmas 1.2 aizsargbarjeru savienošanas principam kā stingram informācijas paneļa dizaina noteikumam: izvietošanas biežums un izmaiņu kļūmju īpatsvars (tēma 2.10) pieder vienā skatā, vienmēr redzami kopā, nekad nesadalīti pa „ātruma“ informācijas paneli un atsevišķu „kvalitātes“ informācijas paneli, ko dažādas auditorijas varētu skatīt atsevišķi. Tā nav neliela izkārtojuma preference; metrikas atdalīšana no tās aizsargbarjeras uz dažādiem informācijas paneļiem atjauno tieši to stimulu pakļaušanas risku, pret ko tēma 1.2 brīdina, pat ja abi skaitļi tehniski tiek izsekoti kaut kur.

### Piešķiriet katram informācijas panelim nosauktu īpašnieku un pārskatīšanas ritmu

Piemērojiet tēmas 1.4 pārvaldības disciplīnu tieši pašam informācijas paneļa artefaktam, ne tikai atsevišķām metrikām, ko tas rāda: nosauciet īpašnieku, kas atbild par informācijas paneļa turpmāko precizitāti un atbilstību, un nosakiet pārskatīšanas ritmu, kurā metrikas tiek pievienotas, atceltas vai pārskatītas. Informācijas panelis bez īpašnieka sabrūk tieši tā, kā sabrūk metrika bez īpašnieka (tēma 1.4), uzkrājot novecojušas flīzes, ko neviens nav pilnvarots vai atbildīgs apgriezt.

### Iebūvējiet skaidru, redzamu paziņojumu par to, kam informācijas panelis nav paredzēts

Sekojot tēmas 1.1 diagnostikas pret vērtējošas atšķirībai, norādiet tieši un redzami uz jebkura informācijas paneļa, kura metrikas varētu ticami tikt nepareizi izmantotas individuālai novērtēšanai, tieši to, kam informācijas panelis nav paredzēts: „šīs metrikas apraksta komandas un sistēmas veselību; tās netiek izmantotas individuālajos snieguma pārskatos“. Šis skaidrais paziņojums, piemērots īpaši jebkuram informācijas panelim, kas satur aktivitātes datus (tēma 3.4) vai dežūru slodzes datus (tēma 6.3), ir neliela dizaina izvēle ar nesamērīgi lielu ietekmi uz tieši tā vērtējošā novirzes novēršanu, pret ko šī grāmata brīdina visā tekstā.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Viens, visaptverošs informācijas panelis visām auditorijām | Vienkārši izveidot un uzturēt vienu artefaktu | Neapkalpo nevienu konkrētu auditoriju labi; satriecošs dažiem, nepietiekams citiem |
| Uz auditoriju orientēti informācijas paneļi | Katrs apkalpo savu faktisko lēmumu labi | Vairāk artefaktu, ko izveidot, uzturēt un turēt konsekventus |
| Visaptverošs metriku segums katrā skatā | Nekas netiek palaists garām | Informācijas paneļa nogurums; aprok metrikas, kas patiesi ir svarīgas šīs auditorijas lēmumam |
| Minimāla, lēmumu virzīta metriku atlase katram informācijas panelim | Fokusēts, rīcībspējīgs, vieglāk uzticēties | Prasa apzinātu kuratorisku disciplīnu un riskē izlaist kaut ko būtisku |

Galvenā spriedze ir **visaptverība pret fokusu**, tēmas 1.1 pamatspriedze, piemērota konkrēti informācijas paneļa dizainam. Visaptverošs informācijas panelis šķiet drošāks, nekas netiek izlaists, bet tas parasti apkalpo savu faktisko auditoriju sliktāk nekā fokusēts, kas veidots konkrēti ap lēmumiem, kas šai auditorijai jāpieņem. Atrisiniet spriedzi, veidojot vairākus, mērķspecifiskus informācijas paneļus, nevis vienu visaptverošu, pieņemot pieticīgās papildu uzturēšanas izmaksas par vairākiem fokusētiem artefaktiem apmaiņā pret to, ka katrs ir patiesi noderīgs savai paredzētajai auditorijai.

## Jautājumi apspriešanai ar komandu

1. **Vai mūsu pašreizējais informācijas panelis mēģina apkalpot vairākas auditorijas vienlaikus un, ja jā, ko tas faktiski apkalpo labi?** Izejiet cauri esošajam informācijas panelim un identificējiet tā faktisko primāro auditoriju pret paredzēto auditoriju; neatbilstība šeit ir izplatīta un vērta nosaukšanas tieši.

2. **Vai kāds no mūsu informācijas paneļiem atdala stimulētu metriku no tās savienotās aizsargbarjeras uz dažādiem skatiem?** Auditējiet savus pašreizējos informācijas paneļus konkrēti šim modelim, kā sākumpunktu pārbaudot katru no 2. daļas DORA metrikām un to savienojumiem.

3. **Vai mūsu informācijas paneļa vizualizācijas izietu tēmas 1.6 godīgas vizualizācijas standartus: ass no nulles, tendence pār momentuzņēmumu, mediānas pār vidējiem šķībiem datiem?** Pārskatiet savus faktiskos pašreizējos grafikus tieši pret šo kontrolsarakstu.

4. **Vai katram informācijas panelim, ko mēs uzturam, ir nosaukts īpašnieks un pārskatīšanas ritms vai daži vienkārši pastāv bez kāda atbildīga par to precizitātes un atbilstības uzturēšanu?** Ja kādam informācijas panelim trūkst nosaukta īpašnieka, šo plaisu ir vērts aizvērt nekavējoties, jo informācijas panelis bez īpašnieka sabrūk tieši tā, kā metrika bez īpašnieka.

5. **Vai kāds informācijas panelis, kura metrikas varētu ticami tikt nepareizi izmantotas individuālai novērtēšanai, norāda skaidri, kam tas nav paredzēts?** Pārbaudiet jebkuru informācijas paneli, kas satur aktivitātes vai dežūru slodzes datus, konkrēti šim skaidrajam paziņojumam.

6. **Ja mēs pārveidotu savus informācijas paneļus no nulles šodien, auditoriju pa auditorijai, sākot no lēmuma, ko katrai auditorijai jāpieņem, cik atšķirīgs izskatītos rezultāts no tā, kas pašlaik pastāv?** Šis domu eksperiments bieži atklāj, cik daudz informācijas paneļa struktūras ir uzkrājies ar inerci, nevis apzinātu dizainu.

## Nozaru skatījums

**Jaunuzņēmums.** Viens, vienkāršs informācijas panelis šajā mērogā parasti ir piemērots, jo visa komanda un vadība bieži ir viena un tā pati neliela cilvēku grupa, kas pieņem lielā mērā tos pašus lēmumus. Koncentrējieties uz godīgas vizualizācijas standartiem un skaidro ne-individuālās-novērtēšanas paziņojumu pat nelielā mērogā, jo šos ieradumus ir daudz vieglāk izveidot agri nekā pārveidot vēlāk.

**Mazs uzņēmums.** Lielākā daļa gatavo rīku nodrošina saprātīgus noklusējuma informācijas paneļus; galvenā disciplīna ir apgriezt tos uz dažām metrikām, kas faktiski informē reālu lēmumu jūsu konkrētajam uzņēmumam, nevis rādīt katru metriku, ko rīks pēc noklusējuma aprēķina.

**Liels uzņēmums.** Konsekvence bez stingrības ir galvenais izaicinājums šeit: desmitiem komandu informācijas paneļu vajag pietiekami daudz koplietota standarta (godīgas vizualizācijas noteikumi, aizsargbarjeru savienošana, īpašnieka disciplīna), lai tie būtu uzticami un salīdzināmi, vienlaikus ļaujot katras komandas konkrētajām operacionālajām vajadzībām veidot savu skatu. Ieguldiet koplietotā informācijas paneļa dizaina standartā, ko īsteno ar pārvaldību (tēma 1.4), nevis stingrā, visiem derošā veidnē vai pilnībā nestrukturētos, nekonsekventos vietējos informācijas paneļos.

**Valsts sektors.** Informācijas paneļiem, kas saskaras ar ārēju vai uzraudzības pārbaudi, vajag īpašu stingrību godīgā vizualizācijā un skaidru pārvaldības dokumentāciju, jo ārēja pārskatītāja atklāts maldinošs grafiks kaitē institucionālajai ticamībai tālu pāri konkrētajai iesaistītajai metrikai. Piemērojiet augstāko šīs tēmas ieteikumu standartu jebkuram ārēji vērstam informācijas panelim konkrēti.

## Piemēri

**Uzņēmums.** Loģistikas tehnoloģiju uzņēmums gadiem bija uzturējis vienu „inženierijas veselības“ informācijas paneli, ko skatījās gan atsevišķas inženierijas komandas, gan vadības komanda, ar vairāk nekā četrdesmit flīzēm, kas aptvēra visu no individuāliem iesūtījumu skaitiem līdz ceturkšņa biznesa rezultātiem. Neviena auditorija to neatrada patiesi noderīgu: inženieri ignorēja biznesa rezultātu flīzes kā neatbilstošas savam ikdienas darbam, un vadītājus satrieca detalizētas piegādes metrikas bez interpretācijas konteksta. Sadalīšana fokusētā, sešu flīžu komandas operacionālajā informācijas panelī un atsevišķā, astoņu flīžu vadības informācijas panelī, abi seko šīs tēmas aizsargbarjeru savienošanai un godīgas vizualizācijas standartiem, radīja izmērāmi augstāku iesaisti un, kas ir kritiski, vadītāji ziņoja, ka pirmo reizi spēj izskaidrot, ko skaitļi nozīmē, kad to jautā viņu pašu vadība.

**Valsts sektors.** Štata valdības publiskā digitālo pakalpojumu informācijas paneļa dēļ bija saņemta publiska kritika par grafiku, kas rādīja „vidējo“ apstrādes laiku ar saīsinātu y asi, kas vizuāli pārspīlēja pieticīgu uzlabojumu, tēmas 1.6 godīgas vizualizācijas standartu pārkāpums, ko bija pamanījis un par ko bija ziņojis ārējs tehnoloģiju žurnālists. Aģentūras pārveidotais informācijas panelis, veidots konkrēti pret šīs tēmas standartiem, ass no nulles, mediāna, nevis vidējais labi šķībiem apstrādes laika datiem, un skaidri anotēts konteksts jebkurai nozīmīgai izmaiņai, tika konkrēti slavēts turpmākā rakstā kā caurspīdīgas valsts sektora datu pasniegšanas paraugs, tieši atjaunojot ticamību, ko agrākais, maldinošais grafiks bija sabojājis.

## Biznesa pamatojums: motivācija, ROI un TCO

Apzinātu, uz auditoriju orientētu, godīgi izstrādātu informācijas paneļu atdeve ir patiesa lietošana un patiesa uzticība: loģistikas uzņēmuma piemērs iepriekš parāda tiešās izmaksas par slikti izstrādātu vienu informācijas paneli, zemu iesaisti no abām paredzētajām auditorijām, un tiešo ieguvumu no pārveides, izmērāmi augstāku iesaisti, kad katra auditorija saņēma skatu, kas patiesi veidots tās pašas lēmumiem.

Kopējās īpašumtiesību izmaksas ir dizaina un uzturēšanas piepūle vairākiem, mērķspecifiskiem informācijas paneļiem, nevis vienam visaptverošam artefaktam, plus pastāvīgā pārvaldības disciplīna (nosaukts īpašnieks, pārskatīšanas ritms), ko šī tēma iesaka. Šīs izmaksas ir pieticīgas salīdzinājumā ar risku, ka informācijas panelis paliek neizmantots vai, vēl ļaunāk, aktīvi maldina savu auditoriju un kaitē ticamībai, kā valsts sektora piemērs iepriekš parāda konkrēti.

## Antimodeļi un lamatas

- **Viens informācijas panelis, kas mēģina apkalpot katru auditoriju:** parasti neapkalpo labi nevienu.
- **Stimulētas metrikas atdalīšana no tās aizsargbarjeras uz dažādiem skatiem:** atjauno stimulu pakļaušanas risku, pret ko tēma 1.2 brīdina.
- **Negodīgas vizualizācijas izvēles:** saīsinātas ass, atlasīti datumu diapazoni un dubultās ass visas maldina lasītājus, dažkārt ar reālām reputācijas sekām.
- **Nav nosaukta īpašnieka vai pārskatīšanas ritma pašam informācijas panelim:** artefakts sabrūk tieši tā, kā metrika bez īpašnieka.
- **Nav skaidra paziņojuma par to, kam informācijas panelis nav paredzēts:** aicina vērtējošo novirzi, pret ko šī grāmata brīdina visā tekstā.
- **Visaptverošs flīžu segums pār fokusētu, lēmumu virzītu kurēšanu:** rada informācijas paneļa nogurumu un aprok to, kas patiesi ir svarīgs.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Viens, nekurēts informācijas panelis, ja vispār, apkalpo visas auditorijas slikti, bez godīgas vizualizācijas standarta vai aizsargbarjeru savienošanas.
- **2. līmenis, Attīstība:** Pastāv daži uz auditoriju orientēti skati, bet vizualizācijas standarti ir nekonsekventi un īpašnieks ir neskaidrs.
- **3. līmenis, Standartizācija:** Uz auditoriju orientēti informācijas paneļi ar konsekventiem, godīgiem vizualizācijas standartiem un aizsargbarjeru savienošanu ir izveidoti visā organizācijā, katram ar nosauktu īpašnieku.
- **4. līmenis, Pārvaldība:** Informācijas paneļi tiek pārskatīti regulārā ritmā, ar skaidriem ne-individuālās-novērtēšanas paziņojumiem, kur attiecināms, un novecojušas flīzes tiek aktīvi apgrieztas.
- **5. līmenis, Orķestrēšana:** Organizācijas informācijas paneļu dizaina prakse ir uzticama, labi pārvaldīta spēja, un organizācija var norādīt uz konkrētiem gadījumiem, kur godīgi, labi izstrādāti informācijas paneļi atjaunoja vai veidoja ieinteresēto pušu uzticību.

## Idejas diskusijai

1. Kura ir mūsu pašreizējā informācijas paneļa faktiskā primārā auditorija pret paredzēto auditoriju?
2. Vai kāds no mūsu informācijas paneļiem atdala metriku no tās aizsargbarjeras?
3. Vai mūsu pašreizējie grafiki izietu godīgas vizualizācijas auditu?
4. Vai katram informācijas panelim, ko uzturam, ir skaidri nosaukts, atbildīgs īpašnieks?
5. Kā izskatītos mūsu informācijas paneļu pārveide no nulles, auditoriju pirmajā vietā?

## Galvenie secinājumi

- Veidojiet **uz auditoriju orientētus informācijas paneļus** konkrētiem lēmumiem, nevis vienu visaptverošu artefaktu, kas mēģina apkalpot visus.
- Piemērojiet **godīgas vizualizācijas standartus** (tēma 1.6) kā stingras prasības: ass no nulles, tendence pār momentuzņēmumu, mediānas pār vidējiem šķībiem datiem.
- **Nekad neatdaliet stimulētu metriku no tās aizsargbarjeras** uz dažādiem skatiem; turiet aizsargbarjeru pārus vienā informācijas panelī.
- Piešķiriet katram informācijas panelim **nosauktu īpašnieku un pārskatīšanas ritmu**, tieši kā tēma 1.4 prasa jebkurai pārvaldītai metrikai.
- Norādiet skaidri, **kam informācijas panelis nav paredzēts**, īpaši kur aktivitātes vai operacionālās slodzes dati varētu tikt nepareizi izmantoti individuālai novērtēšanai.

## Avoti un papildu literatūra

- *The Visual Display of Quantitative Information*, Edward R. Tufte (pamattekts par godīgu, augstas integritātes datu vizualizāciju).
- *Storytelling with Data*, Cole Nussbaumer Knaflic (praktisks informācijas paneļu un grafiku dizains biznesa auditorijām).
- *Information Dashboard Design*, Stephen Few (uz informācijas paneļiem specifiski dizaina principi efektīvai, godīgai komunikācijai).
- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (metriku savienošanas disciplīna, ko šī tēma piemēro tieši informācijas paneļa izkārtojumam).
