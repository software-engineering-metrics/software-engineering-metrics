# 2.8 Lean vērtības plūsmas metrikas

## Pārskats un motivācija

Katra metrika, ko šī daļa līdz šim aptvērusi, plūsmas laiks, plūsmas slodze, cikla laiks, izmantojums, ir cēlusies no daudz vecāka rīku komplekta: pieciem pamata mērījumiem klasiskajā **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)** vērtības plūsmas kartēšanā, kas izstrādāta Toyota un vispārināta ražošanā, operācijās un pakalpojumu sniegšanā ilgi pirms programmatūra tos pārņēma. **Izpildes laiks (LT)** ir kopējais pulksteņa laiks no darba pieprasīšanas līdz tā piegādei. **Procesa laiks (PT)** ir faktiskais praktiskais laiks, kas pavadīts, strādājot pie vienas vienības. **Cikla laiks (CT)** ir vidējais laiks, kas nepieciešams, lai pabeigtu vienu plūsmas mezglu vai fāzi. **Pilnīgs un precīzs procents (%C/A)** ir to vienību procents, ko lejup pa straumi esoša komanda var apstrādāt bez pārstrādes nepieciešamības. **Takta laiks** ir maksimālais pieņemamais laiks vienības pabeigšanai, lai tīri atbilstu klientu pieprasījumam.

Šī tēma pastāv, jo programmatūras inženierija šīs idejas neizgudroja, tā tās aizņēmās, un aizņemšanās dažkārt atkārtoti izmantoja tos pašus vārdus nedaudz atšķirīgām lietām. Šīs grāmatas pašas cikla laiks (tēma 2.6) mēra izmaiņas inženierijas posmus konkrēti, kodēšanu, pārskatīšanu, testēšanu, izvietošanu, kamēr Lean klasiskais CT ir vispārīgāks „vidējais laiks uz mezglu“, ko piemēro jebkuram procesam. Plūsmas laiks (tēma 2.4) ir šīs grāmatas nosaukums tam, ko Lean sauc par izpildes laiku. Atbilstības zināšana ir svarīga, jo lasītājs ar Lean Six Sigma pieredzi, kas izplatīta ražošanā, loģistikā, veselības aprūpē un valsts operācijās, izmantos tieši šos terminus to sākotnējās nozīmēs, un programmatūras komanda, kas nerunā tajā pašā valodā, zaudē vieglu, uz pierādījumiem balstītu tiltu pie kolēģiem ārpus inženierijas.

Lielām komandām %C/A ir šīs tēmas vismazāk izmantotā metrika. Tā fiksē kaut ko, ko plūsmas metrikas tēmās 2.3 un 2.4 nedara: cik daudz no tā, ko posms ražo, nākamais posms faktiski var izmantot, neatsūtot atpakaļ. Apkopojot pa daudzposmu vērtības plūsmu, jēdzienu, ko ražošana sauc par **apkopoto caurlaides ražu**, %C/A atklāj, kā pārstrāde neredzami saasinās pāri nodošanām, modelis, kuram īpaši pakļautas uzņēmumu organizācijas ar gariem, daudzkomandu cauruļvadiem un valsts programmas ar vairākiem apstiprināšanas vārtiem un kuru reti mēra tieši.

## Galvenie principi

- **Šīs piecas metrikas ir senākas par programmatūru un vispārinās ārpus tās.** Tā ir kopīgā vārdnīca, ko Lean Six Sigma apmācīta ieinteresētā puse, izplatīta lielos uzņēmumos un valsts operācijās, jau runā brīvi.
- **Terminoloģijas sadursme ir reāla un to vērts nosaukt skaidri.** Šīs grāmatas cikla laiks (tēma 2.6) un Lean klasiskais CT ir saistīti, bet ne identiski; dokumentējiet atbilstību, lai starpfunkciju sarunas kluši nerunātu viena garām otrai.
- **%C/A jāapkopo pa katru posmu, nevis jāmēra vienreiz beigās.** Pārstrāde, kas ieviesta agri plūsmā un pieķerta vēlu, ir neredzama metrikai, kas mērīta tikai galīgajā piegādē.
- **Takta laiks pārformulē kapacitātes plānošanu ap pieprasījumu, nevis pūlēm.** Jautājums pārvietojas no „cik ātri mēs varam iet“ uz „cik ātri mums jāiet“, kas tieši savienojas ar izmantojumu (tēma 2.7) un plūsmas slodzi (tēma 2.4).
- **Šīs ir diagnostikas metrikas, nevis iedomības metrikas.** Katra eksistē, lai atbildētu uz konkrētu operacionālu jautājumu, nevis lai radītu iespaidīgu skaitli informācijas panelim.

## Ieteikumi

### Kartējiet savu vērtības plūsmu ar visām piecām Lean metrikām, pirms pieņemat programmatūrai specifisku ietvaru

Aprēķiniet izpildes laiku, procesa laiku, cikla laiku, %C/A un takta laiku reprezentatīvam darba paraugam, kas virzās cauri jūsu vērtības plūsmai, pirms uzliekat virsū Flow Framework pašu metrikas (tēmas 2.3 un 2.4). Tas dod jums bāzes līniju, ko jebkura Lean Six Sigma pratēja ieinteresētā puse var uzreiz saprast, un tas bieži atklāj to pašu gaidīšanas laika dominanci, ko apraksta tēma 2.5, izteiktu vārdnīcā, kas ir senāka un pārdzīvos jebkuru konkrētu programmatūras ietvaru.

### Apkopojiet pilnīgu un precīzu procentu reizinot pa katru posmu

Izmēriet %C/A katram posmam atsevišķi, tad sareiziniet posmu līmeņa procentus kopā, lai iegūtu vērtības plūsmas apkopoto caurlaides ražu. Trīs posmi, katrs atsevišķi darbojoties ar 90% pilnīgu un precīzu, saasinās līdz aptuveni 73% kopā, skaitlis, kas neizskatās nekā līdzīgs nevienam atsevišķa posma pašam ziņojumam un parasti ir godīgākais. Šis vienīgais aprēķins ir ātrākais veids, kā atklāt, cik daudz pārstrādes daudzposmu cauruļvads patiesībā uzsūc.

### Nosakiet takta laiku skaidri no reāliem klientu pieprasījuma datiem, nevis no kapacitātes

Aprēķiniet takta laiku kā pieejamo darba laiku, dalītu ar klientu pieprasījumu šajā periodā, apzināti neatkarīgi no tā, cik ātri jūsu komanda šodien nejauši spēj strādāt. Salīdziniet savu izmērīto procesa laiku un cikla laiku ar šo skaitli: procesa laiks ērti zem takta laika norāda uz veselīgu rezervi, kamēr cikla laiks, kas pārsniedz takta laiku, ir konkrēts, kvantificēts pierādījums kapacitātes iztrūkumam, nevis tikai sajūta, ka lietas ir atpalikušas.

### Dokumentējiet atbilstību starp Lean terminiem un šīs grāmatas pašas vārdnīcu

Kur jūsu organizācija jau vada Lean Six Sigma programmu ārpus programmatūras vai kur inženierija atskaitās vadībai, kas brīvi pārvalda šo vārdnīcu, uzrakstiet atbilstību skaidri savā metriku hartā (tēma 1.4): šīs grāmatas plūsmas laiks ir Lean izpildes laiks, šīs grāmatas cikla laiks (tēma 2.6) ir Lean vispārīgākā CT konkrēts pielietojums, un šīs grāmatas aktīvais laiks (tēma 2.5) ir Lean procesa laiks. Šis vienīgais dokuments novērš atkārtotu, mazvērtīgu strīdu par to, kuru skaitļi ir „reāli“.

### Izmantojiet %C/A kā aizsargbarjeru līdzās plūsmas ātrumam, nevis tā vietā

Savienojiet apkopoto caurlaides ražu ar plūsmas ātrumu (tēma 2.3) tāpat, kā šī grāmata savieno katru ātruma metriku ar stabilitātes aizsargbarjeru. Pieaugošs vienību skaits ar krītošu apkopoto %C/A nozīmē, ka vērtības plūsma piegādā vairāk vienību, kurām vēlāk arvien vairāk vajag pārstrādi, tieši tāds ātruma bez kvalitātes modelis, pret ko tēma 1.2 brīdina katru metriku saimi sargāties.

## Kompromisi: priekšrocības un trūkumi

| Pieeja | Priekšrocības | Trūkumi |
| --- | --- | --- |
| Tikai klasiskās Lean metrikas (LT, PT, CT, %C/A, takta laiks) | Universāla vārdnīca; darbojas gan programmatūras, gan neprogrammatūras komandām | Nav programmatūrai specifiska; vajag tulkojumu inženierijai specifiskiem posmiem |
| Tikai Flow Framework metrikas (tēmas 2.3, 2.4) | Mērķtiecīgi veidotas programmatūras vērtības plūsmām un vienību veidu redzamībai | Nepazīstamas Lean Six Sigma apmācītām ieinteresētajām pusēm ārpus inženierijas |
| Abas, ar dokumentētu skaidru atbilstību | Runā abās vārdnīcās; spēcīgākais starpfunkciju tilts | Prasa iepriekšēju disciplīnu atbilstību uzrakstīt un uzturēt aktuālu |
| %C/A mērīts tikai galīgajā piegādē | Vienkārši, viens skaitlis | Slēpj pārstrādi, kas ieviesta un pieķerta agrāk plūsmā |

Galvenā spriedze ir **universalitāte pret specifiskumu**. Klasiskās Lean metrikas ir uzreiz saprotamas ikvienam ar ražošanas, operāciju vai Six Sigma pieredzi, bet tās nav veidotas ar programmatūras specifiskajiem posmiem prātā: koda pārskatīšanu, automatizēto testēšanu, izvietošanas apstiprināšanu. Atrisiniet spriedzi, izmantojot Lean metrikas kā kopīgo bāzes vārdnīcu starpfunkciju un vadības sarunām un Flow Framework pašu metrikas (tēmas 2.3 un 2.4) programmatūrai specifiskam diagnostikas darbam, ko inženierijas komandas veic ikdienā.

## Jautājumi apspriešanai ar komandu

1. **Vai mēs varētu šodien aprēķināt visas piecas klasiskās Lean metrikas savai vērtības plūsmai vai mums ir tikai dažas no tām?** Lielākajai daļai programmatūras komandu ir plūsmas laika un cikla laika ekvivalenti, bet nekad nav skaidri aprēķināts procesa laiks, %C/A vai takta laiks. Identificējiet, kuras no piecām patiesi trūkst, pirms pieņemat, ka plaisa ir maza.

2. **Vai esam kādreiz apkopojuši %C/A pa katru mūsu vērtības plūsmas posmu vai tikai mērījuši to galīgajā piegādē?** Viens plūsmas beigu mērījums slēpj tieši to saasinošo pārstrādi, ko šīs tēmas apkopotās caurlaides ražas aprēķins ir paredzēts atklāt. Mēģiniet apkopošanas aprēķinu ar reāliem datiem.

3. **Vai mēs zinām savu takta laiku, aprēķinātu no faktiskā klientu pieprasījuma, un kā mūsu izmērītais cikla laiks tam salīdzinās?** Lielākā daļa komandu nekad nav izdarījušas šo salīdzinājumu skaidru, kas nozīmē, ka kapacitātes sarunas paliek anekdotiskas, nevis kvantificētas.

4. **Ja Lean Six Sigma apmācīta ieinteresētā puse no ārpus inženierijas pajautātu par mūsu cikla laiku, vai mēs būtu pārliecināti, ka domājam to pašu, ko viņi?** Šīs grāmatas cikla laiks (tēma 2.6) un Lean klasiskais CT ir saistīti, bet ne identiski. Apspriediet, vai šī atšķirība jūsu organizācijā kādreiz ir radījusi reālu pārpratumu.

5. **Vai mūsu apkopotā caurlaides raža kādreiz ir bijusi nozīmīgi zemāka nekā jebkura atsevišķa posma pašas ziņotais %C/A?** Ja jūs nekad neesat aprēķinājuši apkopojumu, apspriediet, ko jūs gaidītu atrast, un tad pārbaudiet to pret reāliem datiem.

6. **Vai mūsu organizācija jau vada Lean vai Six Sigma programmu ārpus programmatūras, ar ko mēs varētu saskaņoties, nevis uzturēt atsevišķu, atvienotu vārdnīcu?** Daudziem uzņēmumiem un valsts aģentūrām šī infrastruktūra jau ir; pārbaudiet, vai inženierija ir kādreiz patiesi savienojusies ar to.

## Nozaru skatījums

**Jaunuzņēmums.** Pilna Lean vērtības plūsmas kartēšana šajā mērogā reti ir ceremonijas vērta, bet takta laiku ir vērts saprast neformāli: zināt aptuveni, cik ātri komandai patiesi jākustas, lai atbilstu reālam klientu pieprasījumam, nevis patvaļīgam iekšējam tempam, novērš gan kapacitātes pārāk agrīnu pārbūvi, gan nepietiekamu pārbūvi, kad pienāk izaugsme.

**Mazs uzņēmums.** %C/A šeit ir tūlītēji noderīgākā no piecām metrikām, jo tā tieši atbild uz „cik daudz no tā, ko piegādājam, jāpārdara“, jautājumu, ko īpašnieki un mazas komandas jūt asi, ne vienmēr ar skaitli pie tā. Izsekojiet to neformāli savam vienam vai diviem kritiskajiem procesiem, pirms ieguldāt kaut kā sarežģītākā.

**Liels uzņēmums.** Šeit klasiskā Lean vārdnīca atpelna savu vietu, jo lieli uzņēmumi ļoti bieži jau vada Lean Six Sigma programmu operācijās, ražošanai pieskaramās nodaļās vai kopīgajos pakalpojumos, un inženierija, kas runā tajā pašā valodā, iegūst tūlītēju, ticamu tiltu uz šīm funkcijām, nevis jāpamato atsevišķs, tikai programmatūras metriku komplekts no nulles.

**Valsts sektors.** Valsts aģentūrām, īpaši tām ar saknēm regulēšanas, ražošanai pieskaramās vai loģistikas funkcijās, bieži ir esoši Lean vai procesu uzlabošanas mandāti. Digitālā pakalpojuma vērtības plūsmas ietvarošana tajos pašos klasiskajos terminos, izpildes laiks, procesa laiks, %C/A, takta laiks, ko aģentūras procesu uzlabošanas birojs jau lieto, bieži ir ātrākais veids, kā nodrošināt patiesu institucionālu atbalstu programmatūras modernizācijas pasākumam.

## Piemēri

**Uzņēmums.** Ražošanas uzņēmuma iekšējā programmatūras nodaļa gadiem bija cīnījusies, lai tās inženierijas metrikas tiktu uztvertas nopietni no operāciju vadības komandas, kas brīvi pārvalda Lean Six Sigma no rūpnīcas grīdas. Nodaļas piegādes cauruļvada pārformulēšana, izmantojot tās pašas piecas klasiskās metrikas, aprēķinot izpildes laiku, procesa laiku, cikla laiku, %C/A un takta laiku programmatūras vērtības plūsmai, uzreiz padarīja nodaļas skaitļus saprotamus operāciju vadībai pirmo reizi. Apkopotās caurlaides ražas aprēķins pa cauruļvada četriem posmiem atklāja faktisko %C/A 61%, krietni zem jebkura atsevišķa posma pašas ziņotā skaitļa, kas kļuva par pierādījumu bāzi pārstrādes samazināšanas iniciatīvai, ko operāciju vadība finansēja tajā pašā ceturksnī.

**Valsts sektors.** Štata transporta departamenta digitālo atļauju komanda, kas atskaitās aģentūrai ar ilgstošu Lean procesu uzlabošanas biroju, nekad nebija iesaistījusi šo biroju, jo tās pašas metrikas izmantoja programmatūrai specifisku valodu, ko birojs neatpazina. Pēc atļauju vērtības plūsmas pārtulkošanas izpildes laikā, procesa laikā un %C/A procesu uzlabošanas birojs identificēja, ka komandas reālais ierobežojums nebija inženierijas ātrums, bet lejup pa straumi esošs juridiskās pārskatīšanas posms, kas darbojās krietni zem sava efektīvā takta laika attiecībā pret atļauju pieprasījumu, atklājums, uz ko birojs bija sagatavots rīkoties nekavējoties, jo tas bija ietverts pazīstamos terminos.

## Biznesa pamatojums: motivācija, ROI un TCO

Klasiskās Lean vārdnīcas pieņemšanas atdeve līdzās šīs grāmatas programmatūrai specifiskajām metrikām ir ticams, tūlītējs tilts uz procesu uzlabošanas pieredzi un finansējumu, kas bieži jau pastāv citur lielā organizācijā. Ražošanas uzņēmuma piemērs iepriekš, nodrošinot pārstrādes samazināšanas finansējumu tajā pašā ceturksnī, kad pārformulēšana padarīja pamatojumu saprotamu, ir modelis, ko šīs tēmas pieeja uzticami rada: atziņa nebija jauna, bet vārdnīca, kas to padarīja rīcībspējīgu pareizajai auditorijai, bija.

Kopējās īpašumtiesību izmaksas ir zemas: šīm piecām metrikām nav vajadzīga jauna instrumentēšana papildus tam, ko tēmas 2.4 līdz 2.6 jau vāc, plus %C/A pārstrādes klasifikācija, kas parasti ir vienkāršs papildinājums esošajai defektu un plūsmas elementu izsekošanai (tēma 2.2). Galvenais ieguldījums ir tulkošana, atbilstības starp šīs grāmatas terminiem un Lean klasiskajiem uzrakstīšana, kas atmaksājas pirmajā reizē, kad tā novērš starpfunkciju pārpratumu.

## Antimodeļi un lamatas

- **%C/A mērīšana tikai galīgajā piegādē:** manipulācijas vektors šīs tēmas sirdī. Komanda var ziņot par augstu galīgā posma %C/A, kamēr agrākie posmi kluši rada pārstrādi, kas tiek labota, pirms kāds to izmēra, liekot visai vērtības plūsmai izskatīties veselīgākai, nekā tā ir. Aizsargbarjera ir %C/A apkopošana reizinot pa katru posmu, apkopotās caurlaides ražas aprēķins, un katra posma „pilnīgs un precīzs“ definīcijas periodiska auditēšana, lai tā nevarētu kluši sašaurināties laika gaitā.
- **Pieņēmums, ka šīs grāmatas cikla laiks un Lean klasiskais CT nozīmē tieši to pašu:** rada reālu starpfunkciju neskaidrību, kad abas vārdnīcas sastopas bez dokumentētas atbilstības.
- **Takta laika noteikšana no pašreizējās kapacitātes, nevis reāla klientu pieprasījuma:** sakauj metrikas mērķi, kas ir atklāt plaisu starp pieprasījumu un kapacitāti, nevis apstiprināt jebkuru jau esošo tempu.
- **Klasisko Lean metriku uzskatīšana par novecojušām, tiklīdz pieņemts programmatūrai specifisks ietvars:** atmet ticamu, uz pierādījumiem balstītu tiltu uz procesu uzlabošanas pieredzi, kas jau var pastāvēt organizācijā.
- **Esošas Lean Six Sigma programmas ignorēšana citur organizācijā:** zaudē finansējumu, pieredzi un institucionālo ticamību, ko piegādes metriku pārformulēšana kopīgā valodā varētu atslēgt.
- **%C/A ziņošana bez savienošanas ar plūsmas ātrumu:** ļauj pieaugošam caurlaides skaitlim paslēpt pieaugošu pārstrādes rādītāju, tā pati aizsargbarjeru plaisa, pret ko šī grāmata brīdina visā tekstā.

## Brieduma modelis

- **1. līmenis, Sākotnējais:** Neviena no piecām klasiskajām Lean metrikām netiek aprēķināta; piegāde tiek apspriesta bez atsauces uz izpildes laiku, procesa laiku vai %C/A.
- **2. līmenis, Attīstība:** Izpildes laiks un cikla laiks tiek izsekoti neformāli, bet procesa laiks, %C/A un takta laiks netiek aprēķināti, un nav atbilstības ar šīs grāmatas pašas vārdnīcu.
- **3. līmenis, Standartizācija:** Visas piecas klasiskās metrikas tiek aprēķinātas konsekventi, un atbilstība šīs grāmatas plūsmas un cikla laika vārdnīcai ir dokumentēta kopīgā metriku hartā.
- **4. līmenis, Pārvaldība:** Apkopotā caurlaides raža tiek aprēķināta pa katru vērtības plūsmas posmu, un takta laiks tiek salīdzināts ar izmērīto cikla laiku, lai skaidri kvantificētu kapacitātes plaisas.
- **5. līmenis, Orķestrēšana:** Organizācija ir savienojusi savas programmatūras piegādes metrikas ar esošu Lean vai Six Sigma programmu citur uzņēmumā un var norādīt uz konkrētiem ieguldījuma vai procesa lēmumiem, kas pieņemti, jo kopīgā vārdnīca padarīja atziņu rīcībspējīgu auditorijai ārpus inženierijas.

## Idejas diskusijai

1. Vai mēs šodien varētu aprēķināt izpildes laiku, procesa laiku, cikla laiku, %C/A un takta laiku savai vērtības plūsmai?
2. Kāda būtu mūsu apkopotā caurlaides raža, ja sareizinātu katra posma %C/A kopā?
3. Vai mūsu organizācija jau vada Lean vai Six Sigma programmu, ar ko mēs nekad neesam savienojuši inženierijas metrikas?
4. Kā mūsu izmērītais cikla laiks salīdzinās ar mūsu takta laiku, aprēķinātu no reāla klientu pieprasījuma?

## Galvenie secinājumi

- Piecas klasiskās Lean metrikas, **izpildes laiks, procesa laiks, cikla laiks, pilnīgs un precīzs procents un takta laiks**, ir senākas par programmatūru un joprojām ir Lean Six Sigma apmācītu ieinteresēto pušu kopīgā vārdnīca.
- Šīs grāmatas pašas **plūsmas laiks un cikla laiks atbilst, bet nav identiski** Lean izpildes laikam un klasiskajam CT; dokumentējiet atbilstību skaidri, lai izvairītos no starpfunkciju neskaidrības.
- Tēmas galvenais manipulācijas vektors ir **%C/A mērīšana tikai galīgajā piegādē**; aizsargbarjera ir tās apkopošana reizinot pa katru posmu kā apkopoto caurlaides ražu.
- **Takta laiks pārformulē kapacitāti ap reālu klientu pieprasījumu**, nevis esošo tempu, un tieši savienojas ar izmantojumu (tēma 2.7) un plūsmas slodzi (tēma 2.4).
- Programmatūras piegādes pārformulēšana klasiskos Lean terminos bieži ir ātrākais veids, kā savienoties ar **esošo procesu uzlabošanas pieredzi un finansējumu**, kas jau ir lielā organizācijā.

## Avoti un papildu literatūra

- Rother, Mike, un John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., un Daniel T. Jones. *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones un Daniel Roos. *The Machine That Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill, 2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988.
