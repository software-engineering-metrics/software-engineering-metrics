# 7.2 MI atbalstītas programmatūras izstrādes mērīšana

## Pārskats un motivācija

Tēma 7.1 noteica, kāpēc vairākas esošās metrikas vairs neuzticami nemēra to, ko tās agrāk mērīja, ar MI atbalstītā izstrādē. Šī tēma ir par to, ko mērīt tā vietā: kā zināt, ar reāliem pierādījumiem, nevis iespaidu vai pārdevēja mārketingu, vai MI kodēšanas palīdzība patiesi palīdz jūsu organizācijai un par cik. Tas ir patiesi svarīgs jautājums ar reālām budžeta sekām, MI rīku licences ir reālas, pastāvīgas izmaksas, tēmas 5.4 vienības ekonomikas disciplīna attiecas tieši, un organizācija, kas nevar uz to atbildēt ar pierādījumiem, vai nu pārmaksā par rīku, kas nepalīdz, vai nepietiekami iegulda tādā, kas patiesi palīdz.

Šīs tēmas pieeja tieši balstās uz tēmas 1.3 rezultātu pār izvadi principu, tagad piemērotu konkrēti MI rīku novērtēšanai. Naivā, visbiežākā pieeja mēra ar MI atbalstītu izstrādi pēc izvades apjoma, ģenerētajām koda rindām, pieņemtajiem ieteikumiem, uz uzdevumu ietaupītajam laikam, ko paši izstrādātāji ziņojuši, tieši tās metrikas, par kurām tēma 7.1 brīdināja, ka tās ir visvairāk pakļautas šai nobīdei. Stingrākā pieeja, ko šī tēma iesaka, mēra rezultātus: vai MI palīdzība patiesi samazināja cikla laiku, nepasliktinot kvalitāti, vai tā samazināja laiku, kas pavadīts patiesi zemas vērtības, atkārtotam darbam, atbrīvojot kapacitāti augstākas vērtības darbam, un vai tā izmērāmi ietekmēja biznesa un produkta rezultātus no 5. daļas.

Lielām komandām šīs mērīšanas pareiza veikšana nosaka, vai MI rīku ieguldījumu lēmumi tiek pieņemti, balstoties uz pierādījumiem vai uz pārdevēja apgalvojumiem un organizācijas inerci. Uzņēmumu organizācijām, kas sarunā par liela mēroga MI rīku līgumiem, vajag patiesus vērtības pierādījumus, lai attaisnotu izdevumus un taisnīgi salīdzinātu konkurējošus rīkus; valsts organizācijām, kas bieži ir zem īpašas pārbaudes par tehnoloģiju izdevumiem, vajag stingru, aizstāvamu novērtēšanas metodoloģiju, pirms apņemties publiskos līdzekļus MI rīku pieņemšanai mērogā.

## Galvenie principi

- **Mēriet MI palīdzību pēc rezultāta, nevis izvades apjoma vai pārdevēja ziņotas lietošanas statistikas.** Tēmas 1.3 disciplīna šeit attiecas ar pilnu spēku.
- **Izmantojiet patiesu [salīdzināšanas grupu](https://en.wikipedia.org/wiki/Treatment_and_control_groups), kur vien iespējams**, ne tikai pirms un pēc salīdzinājumu, ko varētu sajaukt augoša nozares mēroga bāzes līnija.
- **Paši ziņoti laika ietaupījumi ir vājš signāls atsevišķi.** Savienojiet tos ar objektīviem cikla laika un kvalitātes datiem.
- **Mēriet pilnās izmaksas, ieskaitot pārskatīšanas un labošanas laiku**, ne tikai ģenerēšanas ātrumu.
- **Dažādiem uzdevumiem un dažādiem inženieriem var būt ļoti atšķirīga MI palīdzības vērtība.** Izvairieties no viena, sajaukta organizācijas mēroga skaitļa, kas slēpj šo variāciju.

## Ieteikumi

### Izveidojiet patiesu salīdzinājumu, ne tikai pirms un pēc momentuzņēmumu

Kur iespējams, salīdziniet rezultātus starp grupu, kas izmanto MI palīdzību, un salīdzināmu grupu, kas to neizmanto, tajā pašā periodā, nevis tikai salīdzinot savas organizācijas skaitļus pirms un pēc, kas nevar atšķirt MI palīdzības ietekmi no jebkuras citas vienlaicīgas izmaiņas (tēmas 1.6 sajaucošā mainīgā piesardzība attiecas tieši). Kur patiesa salīdzināšanas grupa nav praktiska, vismaz salīdziniet ar garāku vēsturisko bāzes līniju (kontroles diagramma, pēc tēmas 1.6), nevis vienu pirms un pēc momentuzņēmumu, kas ir ievainojams pret regresiju uz vidējo vai nesaistītām vienlaicīgām izmaiņām.

### Mēriet cikla laiku un kvalitāti kopā, nekad tikai MI palīdzības ātruma apgalvojumu

Piemērojiet tēmas 2.6 un tēmas 2.10 disciplīnu tieši: izsekojiet, vai ar MI atbalstīts darbs pārvietojas ātrāk caur cikla laika posmiem, un vienlaikus vai izmaiņu kļūmju īpatsvars vai izlaisto defektu līmenis (tēma 5.1) šim darbam kustas nepareizā virzienā. Patiess produktivitātes ieguvums uzrāda ātrāku cikla laiku ar stabilu vai uzlabotu kvalitāti; nepatiess ieguvums uzrāda ātrāku cikla laiku ar pasliktinošu kvalitāti, tieši tāds kompromiss, pret ko tēma 7.1 brīdināja, atklāts šeit ar to pašu savienoto metriku disciplīnu, ko šī grāmata piemēro visā tekstā.

### Iekļaujiet pārskatīšanas un labošanas laiku pilnajā izmaksu uzskaitē

MI ģenerēts kods, ko ir ātrāk radīt, bet lēnāk pārskatīt vai kam vajag vairāk labošanas un pārstrādes pēc sākotnējās ģenerēšanas, var uzrādīt nulles tīro cikla laika uzlabojumu, kad tiek mērīts pilns cauruļvads, pat ja sākotnējais koda ģenerēšanas solis individuālajam inženierim šķita dramatiski ātrāks. Mēriet pilnu cikla laika ķēdi (tēma 2.6), ne tikai kodēšanas posmu, lai to uztvertu godīgi, nevis ieskaitītu MI palīdzībai, balstoties uz sajustu, bet nepilnīgu ātruma sajūtu.

### Uztveriet paši ziņotus laika ietaupījumus kā sākuma hipotēzi, nevis secinājumu

Izstrādātāja pašziņojums „tas man ietaupīja stundu“ ir noderīgs kā sākotnējs signāls un kā kvalitatīvs konteksts (tēmas 5.3 kombinētā kvantitatīvi-kvalitatīvā pieeja attiecas arī šeit), bet tas ir pakļauts tiem pašiem atcerēšanās un vēlamības aizspriedumiem, par kuriem tēma 1.5 brīdina attiecībā uz jebkuriem paša ziņotiem datiem, un tas neko nesaka par turpmākajām pārskatīšanas vai labošanas izmaksām. Izmantojiet pašziņojumu, lai ģenerētu hipotēzes par to, kur MI palīdzība palīdz visvairāk, pēc tam apstipriniet šīs hipotēzes pret objektīviem cikla laika un kvalitātes datiem, pirms izdarīt stingru secinājumu.

### Segmentējiet mērīšanu pēc uzdevuma veida un izvairieties no viena sajaukta skaitļa

MI kodēšanas palīdzība, visticamāk, sniedz ļoti atšķirīgu vērtību standarta, labi saprotamiem uzdevumiem nekā patiesi jaunai, sarežģītai problēmu risināšanai. Mēriet un ziņojiet pa uzdevumu kategorijām, nevis vienu, sajauktu organizācijas mēroga vidējo, kas var slēpt faktu, ka palīdzība sniedz spēcīgu vērtību vienā kategorijā, kamēr sniedz nelielu vai pat negatīvu vērtību citā, informāciju, ko sajaukts skaitlis pilnībā aizsegtu.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Tikai paši ziņoti laika ietaupījumi | Ātri, viegli vākt | Vājš signāls; pakļauts aizspriedumiem; ignorē turpmākās pārskatīšanas izmaksas |
| Tikai salīdzinājums pirms un pēc | Vienkārši iestatīt | Sajaukts ar jebkuru citu vienlaicīgu izmaiņu vai nozares mēroga tendenci |
| Patiesa salīdzināšanas grupa | Spēcīgākie, aizstāvamākie pierādījumi | Grūtāk noorganizēt; var nebūt iespējams pilnas pieņemšanas ieviešanai |
| Pēc uzdevumu veida segmentēta rezultātu mērīšana | Atklāj, kur vērtība patiesi koncentrējas | Prasa detalizētāku izsekošanas un kategorizēšanas piepūli |

Galvenā spriedze ir **mērīšanas stingrība pret praktisko iespējamību**. Patiesa, kontrolēta salīdzināšanas grupa ir spēcīgākie pierādījumi, bet bieži ir nepraktiska, kad rīks ir ieviests visā organizācijā bez atturētas kontroles grupas; paši ziņoti iespaidi ir ātri un viegli, bet vāji atsevišķi. Atrisiniet spriedzi, izmantojot spēcīgāko salīdzināšanas dizainu, ko jūsu faktiskā ieviešana atļauj, patiesa kontroles grupa agrīnas izmēģinājuma fāzes laikā, ja iespējams, vēsturiskās bāzes līnijas kontroles diagramma, ja nē, un uztverot pašziņojumu kā hipotēžu ģenerēšanas rīku, nevis galīgo vārdu, neatkarīgi no tā, kuru salīdzināšanas dizainu galu galā izmantojat.

## Jautājumi apspriešanai ar komandu

1. **Vai mums bija vai vai mēs vēl varētu izveidot patiesu salīdzināšanas grupu mūsu MI rīku pieņemšanas novērtēšanai vai mēs paļaujamies pilnībā uz salīdzinājumu pirms un pēc?** Ja patiesa salīdzināšanas grupa nekad netika izveidota, apspriediet, vai vēsturiskās bāzes līnijas kontroles diagramma joprojām varētu sniegt saprātīgi stingru alternatīvu.

2. **Vai esam izmērījuši cikla laiku un kvalitāti kopā ar MI atbalstītam darbam vai mums ir tikai ātruma apgalvojums bez atbilstošas kvalitātes pārbaudes?** Izvelciet jebkādus pieejamos datus un pārbaudiet šo konkrēto savienojumu; ja tā nav, šī plaisa ir šīs tēmas vienīgais augstākās prioritātes labojums.

3. **Vai mūsu cikla laika mērīšana ar MI atbalstītam darbam ietver pārskatīšanas un labošanas laiku vai tikai sākotnējo ģenerēšanas soli?** Ātruma apgalvojums, kas balstīts tikai uz ģenerēšanas laiku, ignorējot turpmākās pārskatīšanas izmaksas, riskē ar nepilnīgas uzskaites lamatām, pret kurām šī tēma brīdina tieši.

4. **Kādus paši ziņotus laika ietaupījumu apgalvojumus esam savākuši un vai esam apstiprinājuši kādu no tiem pret objektīviem datiem?** Izvēlieties konkrētu, bieži atkārtotu apgalvojumu un pārbaudiet, vai objektīvie dati to faktiski atbalsta.

5. **Vai mūsu pašreizējā mērīšana sajauc visus uzdevumu veidus vienā skaitlī vai mēs zinām, kurām konkrētām darba kategorijām ir visspēcīgākā MI palīdzības vērtība?** Ja sajaukts, apspriediet, ko pēc uzdevumiem segmentēts sadalījums varētu atklāt, ko pašreizējais skaitlis slēpj.

6. **Ja mums šodien būtu jāaizstāv savs MI rīku ieguldījums skeptiskai finanšu ieinteresētajai pusei, izmantojot pierādījumus, nevis iespaidu, ko mēs faktiski spētu viņiem parādīt?** Šis konkrētais tests atklāj plaisu starp to, ko jūsu organizācija pašlaik tic par MI palīdzības vērtību, un to, ko tā faktiski var parādīt ar pierādījumiem.

## Nozaru skatījums

**Jaunuzņēmums.** Formāls salīdzināšanas grupas pētījums nelielā mērogā parasti ir nepraktisks, bet pat vienkāršs, godīgs skatiens uz cikla laiku un defektu līmeni, nevis paļaušanās tikai uz to, cik ātrāks darbs šķiet, dod nozīmīgi uzticamāku signālu nekā iespaids vien.

**Mazs uzņēmums.** Vispirms koncentrējiet mērīšanas piepūli uz savu augstākās vērtības, visatkārtotāko uzdevumu kategoriju, kur MI palīdzības vērtība visticamāk ir skaidra un izmērāma, nevis mēģinot visaptverošu novērtēšanu pār katru darba veidu, ko jūsu mazā komanda veic.

**Liels uzņēmums.** Patiesa, kontrolēta salīdzināšana agrīnas izmēģinājuma fāzes laikā, pirms pilnas organizācijas mēroga ieviešanas, šeit bieži ir sasniedzama un ir vērta apzinātās piepūles, lai to noorganizētu, jo tā rada daudz aizstāvamākus pierādījumus liela mēroga rīku ieguldījuma lēmumam, kas parasti seko sekmīgam izmēģinājumam.

**Valsts sektors.** Valsts tehnoloģiju izdevumu lēmumi, ieskaitot MI rīku iepirkumu, bieži saskaras ar īpašu pārbaudi un var prasīt formālu izmaksu un ieguvumu pamatojumu (tēma 5.5). Iebūvējiet šīs tēmas ieteikto mērīšanas disciplīnu jebkurā izmēģinājuma fāzē no paša sākuma, jo stingra, dokumentēta novērtēšanas metodoloģija ievērojami stiprina galīgo finansējuma vai iepirkuma pamatojumu.

## Piemēri

**Uzņēmums.** Programmatūras uzņēmums ieviesa MI kodēšanas asistentu pusei savu inženierijas komandu kā apzinātu izmēģinājumu, noturot otru pusi kā salīdzināšanas grupu vienu ceturksni pirms pilnas ieviešanas. Izmēģinājuma grupa uzrādīja patiesu, statistiski nozīmīgu cikla laika uzlabojumu labi definētiem, standarta kodu bagātiem uzdevumiem, bet neuzrādīja izmērāmu uzlabojumu un nedaudz paaugstinātu pārskatīšanas iterāciju skaitu (tēma 2.9) sarežģītam, jaunam arhitektūras darbam. Šis pēc uzdevumiem segmentētais atradums, kas bija redzams tikai patiesā salīdzināšanas dizaina un uzdevumu kategoriju sadalījuma dēļ, noveda uzņēmumu pie MI palīdzības ieviešanas ziņojumu un apmācības mērķēšanas konkrēti uz tām uzdevumu kategorijām, kur tā pierādāmi palīdzēja, nevis pasniegšanas to kā vienotu produktivitātes pieaugumu visam darbam.

**Valsts sektors.** Federāla aģentūra, kas izmēģināja MI kodēšanas palīdzību daļai savu modernizācijas programmas komandu, sākotnēji paļāvās uz paši ziņotām laika ietaupījumu aptaujām, kas uzrādīja entuziasma pilnas, vienmērīgi pozitīvas atbildes. Turpmākā objektīvā analīze, salīdzinot cikla laiku un izlaisto defektu līmeni starp izmēģinājuma komandām un salīdzināmu ne-izmēģinājuma kohortu, kas strādāja pie līdzīgām sistēmas sastāvdaļām, atrada, ka objektīvais cikla laika uzlabojums bija reāls, bet ievērojami mazāks nekā paši ziņotās aplēses liecināja, un identificēja pieticīgu, bet reālu pārskatīšanas laika pieaugumu, kas bija kompensējis daļu no ģenerēšanas ātruma ieguvuma, atradumu, ko paši ziņotie dati vien bija pilnībā palaiduši garām. Šī precīzākā, uz pierādījumiem balstītā aina tieši informēja pieticīgāku un aizstāvamāku biznesa pamatojumu rīka turpmākai, paplašinātai iepirkšanai.

## Biznesa pamatojums: motivācija, ROI un TCO

MI atbalstītas izstrādes stingras mērīšanas atdeve ir pārliecināti, uz pierādījumiem balstīti ieguldījumu lēmumi: organizācija, kas precīzi zina, kur MI palīdzība patiesi palīdz, var ieguldīt tās paplašināšanā tur un izvairīties no pārmaksāšanas par licencēm uzdevumu kategorijās, kur tā sniedz nelielu vērtību, tieši uzdevumu segmentēšanas ieskats, ko programmatūras uzņēmuma piemērs iepriekš demonstrē. Tas tieši savienojas ar tēmas 5.4 vienības ekonomiku un tēmas 5.5 ROI disciplīnu, jo MI rīku izmaksas, kas bieži tiek licencētas uz vietu, vajag to pašu stingro izmaksu un ieguvumu apstrādi, ko šī grāmata piemēro jebkuram citam lielam inženierijas ieguldījumam.

Kopējās īpašumtiesību izmaksas ir analītiskā piepūle, lai izveidotu patiesus salīdzinājumus, izmērītu pilnu cikla laiku, ieskaitot pārskatīšanu un labošanu, un segmentētu pēc uzdevuma veida, kas ir vairāk darba nekā pieņemt pārdevēja ziņoto lietošanas statistiku vai paši ziņotus iespaidus pēc to vērtības. Šo piepūli tieši attaisno MI rīku licencēšanas izmaksu mērogs lielā organizācijā un risks uz iespaidu, nevis datiem balstītai slikti pierādītai, dārgai, organizācijas mēroga apņemšanās.

## Antimodeļi un lamatas

- **MI palīdzības mērīšana tikai pēc izvades apjoma vai pārdevēja lietošanas statistikas:** tieši atkārto tēmas 7.1 galveno brīdinājumu.
- **Pilnīga paļaušanās uz paši ziņotiem laika ietaupījumiem:** vājš signāls, pakļauts aizspriedumiem un akls pret turpmākajām pārskatīšanas un labošanas izmaksām.
- **Tikai ģenerēšanas ātruma soļa mērīšana, ignorējot pilnu cikla laiku:** rada nepilnīgu, potenciāli maldinošu faktiskās produktivitātes ietekmes uzskaiti.
- **Viena, sajaukta organizācijas mēroga skaitļa ziņošana:** slēpj reālu vērtības variāciju pa dažādām uzdevumu kategorijām.
- **Nav salīdzināšanas grupas vai vēsturiskas bāzes līnijas:** nevar atšķirt MI palīdzības faktisko ietekmi no jebkuras citas vienlaicīgas izmaiņas.
- **Entuziasma pilna paši ziņota aptaujas rezultāta uztvere kā pietiekamu pierādījumu liela mēroga ieguldījuma lēmumam:** riskē ar tieši to plaisu, ko federālās aģentūras piemērs iepriekš atklāja tikai pēc stingrāka salīdzinājuma izveides.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** MI atbalstītas izstrādes vērtība tiek novērtēta, ja vispār, tikai caur paši ziņotu iespaidu un pārdevēja lietošanas statistiku.
- **2. līmenis, Attīstība:** Pastāv daži cikla laika vai kvalitātes dati, bet nav patiesas salīdzināšanas grupas vai vēsturiskas bāzes līnijas un nav pēc uzdevumiem segmentētas analīzes.
- **3. līmenis, Standartizācija:** Patiess salīdzināšanas dizains (kontroles grupa vai vēsturiskā bāzes līnija) ar savienotu cikla laika un kvalitātes mērīšanu tiek piemērots konsekventi, segmentēts pēc uzdevuma veida.
- **4. līmenis, Pārvaldība:** Pilna cikla laika uzskaite, ieskaitot pārskatīšanas un labošanas laiku, tiek izsekota; paši ziņoti apgalvojumi tiek sistemātiski apstiprināti pret objektīviem datiem.
- **5. līmenis, Orķestrēšana:** Organizācijai ir nobriedusi, uz pierādījumiem balstīta izpratne par to, tieši kur MI palīdzība patiesi palīdz, kas informē mērķtiecīgu ieviešanu, apmācības ieguldījumu un iepirkuma lēmumus ar pierādītu, aizstāvamu ROI.

## Idejas diskusijai

1. Kāds patiess salīdzinājums, ja vispār, mums ir mūsu pašreizējai MI rīku pieņemšanai?
2. Vai esam izmērījuši cikla laiku un kvalitāti kopā vai tikai ātruma apgalvojumu?
3. Kuru paši ziņoto MI palīdzības apgalvojumu mums vajadzētu apstiprināt pret objektīviem datiem?
4. Kura konkrētā uzdevumu kategorija mums uzrāda spēcīgākos patiesas MI palīdzības vērtības pierādījumus?
5. Vai mēs šobrīd varētu aizstāvēt savu MI rīku ieguldījumu skeptiskai finanšu ieinteresētajai pusei ar pierādījumiem?

## Galvenie secinājumi

- Mēriet ar MI atbalstītu izstrādi pēc **rezultāta**, nevis izvades apjoma vai pārdevēja ziņotas lietošanas statistikas.
- Izmantojiet **patiesu salīdzināšanas grupu vai vēsturisku bāzes līniju**, nevis tikai pirms un pēc momentuzņēmumu, kas ir ievainojams pret sajaucošiem faktoriem.
- Mēriet **cikla laiku un kvalitāti kopā**, ieskaitot pilnu cauruļvadu, pārskatīšanas un labošanas laiku, ne tikai ģenerēšanas ātrumu.
- Uztveriet **paši ziņotus laika ietaupījumus kā hipotēzi**, nevis secinājumu, un apstipriniet to pret objektīviem datiem.
- **Segmentējiet pēc uzdevuma veida**; viens sajaukts skaitlis slēpj, kur vērtība patiesi koncentrējas un kur ne.

## Avoti un papildu literatūra

- *Accelerate: The Science of Lean Software and DevOps*, Nicole Forsgren, Jez Humble un Gene Kim (rezultātu mērīšanas disciplīna, ko šī tēma piemēro MI rīku novērtēšanai).
- GitHub pētījumi par MI pāru programmēšanu un izstrādātāju produktivitāti (nozares mēroga empīriski pētījumi par ar MI atbalstītas izstrādes rezultātiem).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck un Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021) (daudzdimensionālā mērīšanas disciplīna, ko šī tēma piemēro konkrētai jaunai rīku kategorijai).
- *How to Measure Anything*, Douglas W. Hubbard (aizstāvamu salīdzinājumu veidošana un vērtības kvantificēšana patiesas nenoteiktības apstākļos).
