# 2.5 Plūsmas efektivitāte un nepabeigtais darbs

## Pārskats un motivācija

**Plūsmas efektivitāte** ir aktīvā laika attiecība pret kopējo laiku darba gabalam: ja izmaiņa desmit stundas tiek aktīvi kodēta, pārskatīta un testēta, bet kopumā visa tās ceļojuma laikā deviņdesmit stundas stāv dīkstāvē rindās, plūsmas efektivitāte ir 10%. Lielākā daļa programmatūras piegādes cauruļvadu, godīgi izmērīti, nonāk kaut kur starp 10% un 25% plūsmas efektivitātes, kas pārsteidz cilvēkus, kuri gaida, ka dominēs pūles. Dominējošās izmaksas lielākajā daļā piegādes sistēmu nav tas, cik ilgi darbs prasa, ko darīt, bet cik ilgi darbs gaida, lai tiktu sākts.

**[Nepabeigtais darbs](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) ir to vienību skaits, kas jebkurā brīdī tiek aktīvi apstrādātas visā komandā vai sistēmā, tas pats lielums, ko tēma 2.4 sauc par „plūsmas slodzi“. Pretintuitīvais atklājums aiz šīs tēmas, ko atbalsta gadu desmitiem ilgi operāciju pārvaldības pētījumi un kas formalizēts programmatūras piegādei, izmantojot kanban un rindu teoriju, ir tas, ka WIP ierobežošana mēdz *palielināt* caurlaidību, nevis samazināt, jo mazāk darba izpildē vienlaikus nozīmē mazāk konteksta pārslēgšanas, īsākas rindas un ātrāku pabeigšanu uz vienību, kaut arī šķiet, ka mazāka darba vienlaicīga veikšana tomēr radītu mazāk izvades kopumā.

Lielām komandām plūsmas efektivitātes izpratne pārformulē gandrīz katru piegādes problēmu no „cilvēkiem jāstrādā ātrāk“ uz „darbam jāgaida mazāk“. Šī pārformulēšana ir svarīga, jo pirmā formulējuma ievadīšana rada spiedienu uz indivīdiem, tieši to lamatu, par ko tēma 2.6 brīdina, savukārt otrā aicina izmeklēt rindu struktūru, pārskatīšanas kapacitāti un to, cik daudz darba tiek sākts vienlaikus, kur parasti dzīvo reālais, ilgtspējīgais uzlabojums. Uzņēmumu organizācijas, kas žonglē ar daudzām vienlaicīgām iniciatīvām pa kopīgām komandām, ir īpaši pakļautas augstam WIP un zemai plūsmas efektivitātei, jo jauna darba sākšana vienmēr šķiet progress pat tad, kad tā kluši palēnina visu, kas jau ir izpildē.

## Galvenie principi

- **Gaidīšanas laiks, nevis aktīvās pūles, dominē lielākajā daļā piegādes cauruļvadu.** Plūsmas efektivitāte zem 25% ir tipiska, nevis salauztas komandas pazīme.
- **Nepabeigtā darba ierobežošana mēdz palielināt caurlaidību**, nevis samazināt to, samazinot konteksta pārslēgšanu un saīsinot rindas.
- **Jauna darba sākšana šķiet progress; darba pabeigšana ir tas, kas patiesībā piegādā vērtību.** Tie nav viens un tas pats, un organizācijas regulāri tos sajauc.
- **Augsts WIP bieži ir neredzams, līdz tiek izmērīts.** Komanda var žonglēt ar daudz vairāk vienlaicīga darba, nekā kāds atsevišķi apzinās.
- **Šī ir sistēmas līmeņa, nevis individuāla metrika.** WIP ierobežojumu piemērošana, lai sodītu indivīdus, nepareizi saprot visu tehnikas jēgu.

## Ieteikumi

### Izmēriet plūsmas efektivitāti, pirms pieņemat, ka pūles ir vājais posms

Aprēķiniet aktīvā laika attiecību pret kopējo pagājušo laiku reprezentatīvam nesenu izmaiņu paraugam, izmantojot cikla laika posmu datus no tēmas 2.6. Lielākā daļa komandu, kas to mēra pirmo reizi, ir pārsteigtas, cik zems ir skaitlis, un šis pārsteigums pats par sevi ir vērtīgs: tas novirza uzmanību no „strādāt grūtāk“ uz „samazināt rindošanos“, kas gandrīz vienmēr ir produktīvāka svira.

### Nosakiet skaidru nepabeigtā darba ierobežojumu un īstenojiet to redzami

Ierobežojiet to vienību skaitu, kuras komanda vai indivīds var vienlaikus aktīvi apstrādāt, redzami kopīgā tāfelē (fiziska vai digitāla kanban tāfele ir klasiskā īstenošana). Kad ierobežojums ir sasniegts, komandas nākamā darbība ir palīdzēt pabeigt kaut ko, kas jau ir izpildē, nevis sākt kaut ko jaunu. Šī vienīgā prakse, aizgūta no Lean ražošanas un formalizēta kanban, ir viens no konsekventi efektīvākajiem plūsmas uzlabojumiem, kas pieejami programmatūras komandai, un tas maksā gandrīz neko, lai ieviestu.

### Uztveriet WIP ierobežojumu kā sistēmas ierobežojumu, nevis individuālu kvotu

WIP ierobežojums regulē, cik daudz darba *sistēmai* (komandai, kopīgai pārskatīšanas rindai, kopīgai videi) ir izpildē vienlaikus, nevis cik daudz kāds vienas personas drīkst aiztikt. Ierobežojuma piemērošana kā individuālas veiktspējas kvotas, „jums drīkst būt atvērtas tikai divas biļetes“, nepareizi piemēro tehniku un riskē ar tieši tāda veida individuāla līmeņa manipulāciju, par ko šī grāmata brīdina visā tekstā. Ierobežojums pastāv, lai aizsargātu plūsmu caur visu sistēmu, un tā īstenošanai jābūt komandas normai, nevis personīgiem griestiem.

### Izmeklējiet, kāpēc darbs stāv dīkstāvē, ne tikai cik ilgi

Kad plūsmas efektivitātes analīze atklāj ilgus gaidīšanas laikus, jautājiet konkrēti, kāpēc: vai darbs gaida, jo pārskatītājs nav pieejams, jo kopīga testa vide ir rezervēta, jo atkarība no citas komandas vēl nav pienākusi. Katram no tiem ir atšķirīgs risinājums. Vispārīga direktīva „samazināt gaidīšanas laiku“ bez šīs konkrētās izmeklēšanas mēdz radīt vispārīgas, neefektīvas atbildes.

### Vērojiet, vai WIP neatgriežas pēc sākotnējā uzlabojuma

Komandas, kas veiksmīgi pieņem WIP ierobežojumu, bieži redz, ka tas laika gaitā erodē, kad atgriežas spiediens sākt jaunas iniciatīvas, „tikai šoreiz mums ir jāsāk arī šī steidzamā lieta“. Uztveriet katru WIP ierobežojuma izņēmumu kā apzinātu, redzamu lēmumu ar norādītu iemeslu, nevis kluso, ikdienišķu apiešanu, lai ierobežojuma disciplīna kluši neatgrieztos pie sākotnējā stāvokļa.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Nav WIP ierobežojuma | Šķiet elastīgi; nav berzes, sākot jaunu darbu | Konteksta pārslēgšana un rindošanās kluši palēnina visu |
| Komandas līmeņa WIP ierobežojums | Izmērāmi uzlabo caurlaidību un plūsmas efektivitāti | Prasa disciplīnu īstenošanā, īpaši termiņu spiedienā |
| Individuāla līmeņa WIP kvota | Vienkārši formulēt | Nepareizi piemēro tehniku; riskē ar individuālu manipulāciju |
| Stingrs, nelokāms WIP ierobežojums | Maksimāls plūsmas efektivitātes ieguvums | Var šķist stingri patiesi steidzamās, izņēmuma situācijās |

Galvenā spriedze ir **elastība pret plūsmu**. Jauna darba sākšana, kad vien tas šķiet steidzami, šķiet atsaucīga, bet plūsmas efektivitātes un WIP pētījumi konsekventi parāda, ka šī elastība nāk uz jebkā ātras pabeigšanas rēķina, jo vairāk vienlaicīga darba nozīmē garākas rindas un vairāk konteksta pārslēgšanas visam, kas jau ir izpildē. Atrisiniet spriedzi, pieņemot komandas līmeņa WIP ierobežojumu kā noklusējumu ar apzinātu, redzamu un retu izņēmuma procesu patiesām ārkārtas situācijām, nevis stingru, bezizņēmumu noteikumu vai neierobežotu, elastīgu visiem pieejamu brīvu pieeju.

## Jautājumi apspriešanai ar komandu

1. **Kāda ir mūsu faktiskā plūsmas efektivitāte, izmērīta no reāliem cikla laika datiem, un vai šis skaitlis mūs pārsteidz?** Lielākā daļa komandu nekad to nav aprēķinājušas un pieņem, ka tā ir daudz augstāka, nekā izrādās. Izvelciet nesenu izmaiņu paraugu un aprēķiniet attiecību godīgi, pirms apspriežat jebko citu šajā tēmā.

2. **Cik daudz nepabeigtā darba mums patiesībā ir šobrīd visā komandā un vai kāds zināja šo skaitli, pirms saskaitīja?** Augsts WIP bieži ir neredzams, līdz tiek izmērīts skaidri, jo katrs indivīds redz tikai savu daļu. Saskaitiet visu, kas pašlaik ir izpildē, ieskaitot darbu, ko šodien neviens aktīvi neaiztiek.

3. **Ja mēs pieņemtu WIP ierobežojumu, kas būtu jāmaina tajā, kā mēs reaģējam uz jaunu steidzamu pieprasījumu?** Šis jautājums atklāj reālo organizācijas ieradumu, jauna darba sākšanu refleksīvi, ko WIP ierobežojums ir paredzēts pārtraukt, un to ir vērts apspriest pirms, nevis pēc ierobežojuma mēģinājuma īstenot.

4. **Kad darbs stāv dīkstāvē mūsu cauruļvadā, kāds ir konkrētais iemesls un vai tas ir viens un tas pats iemesls katru reizi?** Vispārīga sajūta, ka „lietas gaida“, ir mazāk noderīga nekā konkrēts, atkārtots cēlonis: nepieejams pārskatītājs, rezervēta kopīga vide, starpkomandu atkarība. Nosauciet faktisko modeli no reāliem nesenajiem piemēriem.

5. **Vai esam kādreiz pieņēmuši WIP ierobežojumu un pēc tam vērojuši, kā tas kluši erodē caur izņēmumiem?** Tas ir ļoti izplatīts un ir vērts to apspriest godīgi: kāds spiediens izraisīja pirmo izņēmumu un vai izņēmumi kļuva par jauno normu, neviens to skaidri nelemjot.

6. **Vai WIP ierobežojumam mūsu kontekstā būtu jābūt piemērotam individuālā, komandas vai kopīga resursa līmenī (piemēram, pārskatīšanas rinda vai testa vide)?** Dažādi vājie posmi prasa ierobežojumus dažādos līmeņos, un ierobežojuma piemērošana nepareizā līmenī, individuālas kvotas, nevis kopīgas rindas ierobežojums, var nepareizi piemērot visu tehniku.

## Nozaru skatījums

**Jaunuzņēmums.** Ar maz cilvēkiem WIP bieži ir dabiski zems, vienkārši tāpēc, ka nepietiek inženieru, lai vienlaikus sāktu daudz darba. Risks ir pretējs: dibinātājs vai vadošais inženieris personīgi žonglē ar daudz vairāk vienlaicīgu iniciatīvu, nekā viņš apzinās, ko ir vērts izmērīt pat bez formāliem kanban rīkiem.

**Mazs uzņēmums.** Vienkārša redzama tāfele, fiziska vai pamata digitāls rīks, ar skaidru kolonnas ierobežojumu pietiek, lai iegūtu lielāko daļu ieguvuma bez ieguldījumiem sarežģītos plūsmas metriku rīkos. Sāciet ar devīgu ierobežojumu un pakāpeniski pievelciet to, kad komanda ierod disciplīnu.

**Liels uzņēmums.** Augsts WIP šeit ir īpaši izplatīts un īpaši dārgs, jo daudzas vienlaicīgas stratēģiskas iniciatīvas sacenšas par to pašu kopīgo inženierijas kapacitāti, un jaunas sākšana vienmēr izskatās kā progress tam, kurš to sponsorēja. Padariet WIP redzamu portfeļa līmenī, ne tikai komandas līmenī, lai vadība varētu redzēt vēl vienas iniciatīvas sākšanas cenu, pirms pabeigtas pašreizējās.

**Valsts sektors.** Daudzgadu programmas bieži uzkrāj milzīgu netiešu WIP daudzās darba plūsmās, katra individuāli pamatota, bez organizācijas mēroga redzamības uz kopējo. Portfeļa līmeņa WIP redzamības ieviešana, pat neformāli, bieži ir vienīgais pārliecinošākais arguments darba secināšanai, nevis visa palaišanai paralēli, jo augsta WIP plūsmas efektivitātes cena redzami saasinās, tiklīdz tiek izmērīta.

## Piemēri

**Uzņēmums.** Finanšu pakalpojumu uzņēmuma platformas komanda žonglēja ar astoņpadsmit vienlaicīgām iniciatīvām ar tikai divpadsmit inženieriem, WIP pret kapacitāti attiecība, ko neviens nebija patiešām aprēķinājis, līdz jauns inženierijas direktors to pieprasīja tieši. Plūsmas efektivitāte komandas darbā mērījās zem 12%. Komanda pieņēma skaidru WIP ierobežojumu vienu aktīvu iniciatīvu uz diviem inženieriem, apzināti apturot vairākas zemākas prioritātes iniciatīvas, nevis turpinot izklāt kapacitāti plānu. Caurlaidība, mērīta kā patiesi pabeigtās iniciatīvas ceturksnī, vairāk nekā divkāršojās divos ceturkšņos, kaut arī komanda jebkurā brīdī redzami „darīja mazāk“.

**Valsts sektors.** Valsts infrastruktūras aģentūras digitālās transformācijas programma bija uzkrājusi vairāk nekā četrdesmit vienlaicīgas darba plūsmas savā portfelī, katrai ar savu sponsoru un savu pamatojumu, bez viena kopskata uz kopējo nepabeigto darbu. Programmas līmeņa plūsmas efektivitātes pārskats atklāja, ka mediānā darba plūsma pavadīja mazāk nekā 15% sava pagājušā laika aktīvā izstrādē, pārējo gaidot uz kopīgiem resursiem: nelielu centrālo arhitektūras pārskatīšanas komandu, kopīgu testa vidi un starpaģentūru apstiprinājumu. Programma ieviesa skaidrus portfeļa līmeņa WIP ierobežojumus, secinot darba plūsmas, nevis visas četrdesmit vadot paralēli, un aģentūras pašas izsekošana parādīja izmērāmi ātrāku pabeigšanu darba plūsmām, kas palika aktīvas, pat kad kopējais vienlaikus darbojošos skaits strauji samazinājās.

## Biznesa pamatojums: motivācija, ROI un TCO

Plūsmas efektivitātes un WIP apzinātas pārvaldības atdeve ir pretintuitīva, bet labi dokumentēta: caurlaidība mēdz pieaugt, nevis kristies, kad organizācija dara mazāk vienlaikus, jo mazāk konteksta pārslēgšanas un īsākas rindas nozīmē, ka katrs atsevišķs darba gabals tiek pabeigts ātrāk. Finanšu pakalpojumu piemērs iepriekš, divkāršota caurlaidība no apzinātas vienlaicīga darba samazināšanas, ir biežs modelis, tiklīdz organizācijas patiešām mēra un rīkojas pēc plūsmas efektivitātes, nevis pieņem, ka vairāk paralēla darba vienmēr nozīmē vairāk progresa.

Šīs disciplīnas pieņemšanas kopējās izmaksas galvenokārt ir organizatoriskas, nevis tehniskas: redzama tāfele, saskaņots WIP ierobežojums un disciplīna pateikt nē jauna darba sākšanai, kad ierobežojums ir sasniegts. Šo disciplīnu ir grūtāk uzturēt nekā pieņemt, kāpēc iepriekš minētais ieteikums „vērojiet, vai WIP neatgriežas“ ir tikpat svarīgs kā pati sākotnējā pieņemšana.

## Antimodeļi un lamatas

- **Pieņēmums, ka aktīvās pūles dominē piegādes laikā, nemērot plūsmas efektivitāti:** parasti nepareizi, un tas novirza uzlabojumu piepūli uz nepareizo sviru.
- **WIP ierobežojuma piemērošana kā individuālas kvotas, nevis sistēmas ierobežojuma:** nepareizi piemēro tehniku un riskē ar individuālu manipulāciju.
- **Jauna darba refleksīva sākšana, jo tas šķiet progress:** galvenais ieradums, ko plūsmas efektivitāte un WIP ierobežojumi ir paredzēti pārtraukt.
- **Ļaut WIP ierobežojuma izņēmumiem kļūt par ikdienišķiem un neredzamiem:** erodē disciplīnu atpakaļ uz sākotnējo stāvokli, neviens to apzināti nelemjot.
- **WIP mērīšana tikai komandas līmenī, palaižot garām portfeļa līmeņa pārslodzi:** izplatīts lielās organizācijās, kas vada daudzas vienlaicīgas stratēģiskas iniciatīvas.
- **Zema plūsmas efektivitātes skaitļa uztveršana kā sliktas komandas pazīmes:** tas ir tipisks lielākajai daļai piegādes cauruļvadu un ir izmeklēšanas sākumpunkts, nevis spriedums.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Nepabeigtais darbs netiek izsekots; komandas sāk jaunu darbu refleksīvi bez redzamības uz kopējo vienlaicīgo slodzi.
- **2. līmenis, Attīstība:** Dažas komandas izmanto neformālu tāfeli, bet WIP ierobežojumi netiek konsekventi īstenoti un plūsmas efektivitāte nekad netiek aprēķināta.
- **3. līmenis, Standartizācija:** Komandām ir skaidri, redzami WIP ierobežojumi sistēmas līmenī, un plūsmas efektivitāte tiek periodiski mērīta no reāliem cikla laika datiem.
- **4. līmenis, Pārvaldība:** WIP ierobežojuma izņēmumi tiek izsekoti kā apzināti, redzami lēmumi; plūsmas efektivitāte tiek uzraudzīta attiecībā uz eroziju laika gaitā un izmeklēta, kad tā krīt.
- **5. līmenis, Orķestrēšana:** WIP ir redzams un pārvaldīts portfeļa līmenī, ne tikai komandas līmenī, un organizācija var norādīt uz konkrētiem caurlaidības uzlabojumiem, kas izrietēja no apzinātas vienlaicīga darba samazināšanas.

## Idejas diskusijai

1. Kāda ir mūsu faktiskā plūsmas efektivitāte, aprēķināta godīgi no reāliem datiem?
2. Cik daudz nepabeigtā darba mums pašlaik ir, ko neviens nebija saskaitījis pirms šīs diskusijas?
3. Kam mums būtu jāsaka nē, lai īstenotu reālu WIP ierobežojumu?
4. Kāds ir vienīgais biežākais iemesls, kāpēc darbs stāv dīkstāvē mūsu cauruļvadā?
5. Kur mūsu organizācijā portfeļa līmeņa WIP ir neredzams un, iespējams, pārāk augsts?

## Galvenie secinājumi

- **Plūsmas efektivitāte**, aktīvā laika attiecība pret kopējo laiku, reālos piegādes cauruļvados parasti ir zem 25%; dominē gaidīšanas laiks, nevis pūles.
- **Nepabeigtā darba ierobežošana mēdz palielināt caurlaidību**, nevis samazināt, samazinot konteksta pārslēgšanu un saīsinot rindas.
- Piemērojiet **WIP ierobežojumu kā sistēmas ierobežojumu**, nekad kā individuālu kvotu.
- Izmeklējiet **konkrēto iemeslu**, kāpēc darbs stāv dīkstāvē, nevis izdodiet vispārīgu direktīvu „samazināt gaidīšanas laiku“.
- Vērojiet WIP ierobežojumus, kas **erodē ar ikdienišķiem izņēmumiem**; uztveriet katru izņēmumu kā apzinātu, redzamu lēmumu.
- Tēma 2.4 šo lielumu sauc par **plūsmas slodzi**, un tēma 2.7 formalizē saistību kā Litla likumu: nepabeigtais darbs ir vienāds ar ienākšanas ātrumu reiz cikla laiks jebkurai stabilai rindai.

## Avoti un papildu literatūra

- *The Principles of Product Development Flow*, Donald G. Reinertsen (rindu teorija, partijas lielums un WIP ierobežojumi produktu izstrādē).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, David J. Anderson (pamatteksts par WIP ierobežojumiem un plūsmu programmatūras komandām).
- *Actionable Agile Metrics for Predictability*, Daniel S. Vacanti (plūsmas efektivitātes mērīšana un uz plūsmu balstīta prognozēšana).
- *The Goal*, Eliyahu M. Goldratt (ierobežojumu teorija un pretintuitīvā saistība starp lokālu aizņemtību un sistēmas caurlaidību).
