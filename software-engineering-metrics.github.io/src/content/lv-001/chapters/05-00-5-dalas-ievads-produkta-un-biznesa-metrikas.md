# 5.0 5. daļas ievads: produkta un biznesa metrikas

Šīs grāmatas pirmās četras daļas mēra inženierijas iekšējo pasauli: piegādi, izstrādātāju pieredzi un koda kvalitāti. Šī daļa iziet ārpus šīs robežas un uzdod jautājumu, kura kalpošanai galu galā eksistē katra inženierijas metrika, tieši vai vairākus soļus attālināti: vai šis darbs patiesi palīdzēja biznesam un cilvēkiem, kas izmanto to, ko tas būvē. Tēma 1.3 šīs grāmatas sākumā noteica rezultātus pār izvadi kā pārvaldošu principu; šī daļa ir vieta, kur šis princips sastopas ar savu asāko pārbaudi, jo produkta un biznesa rezultāti ir vistālāk no jebkura atsevišķa inženiera tiešās kontroles un visgrūtāk tīri attiecināmi atpakaļ uz inženierijas piepūli.

Šīs grūtības ir tieši tas iemesls, kāpēc šī daļa ir svarīga. Organizācija, kas nekad nesavieno savas piegādes un kvalitātes metrikas ar produkta un biznesa rezultātiem, riskē skaisti optimizēt nepareizo lietu: ātri piegādāt ar izcilu testu pārklājumu funkciju, ko neviens neizmanto, vai uzturēt nevainojamu koda kvalitāti sistēmā, kuras galvenā vērtības piedāvājuma nozīme klientiem kluši ir beigusies. Šīs daļas piecas tēmas, izlaistie defekti, funkciju pieņemšana, klientu un biznesa rezultāti, vienības ekonomika un ieguldījumu atdeve, dod inženierijas vadībai vārdnīcu šim savienojumam un dod biznesa vadībai veidu, kā novērtēt inženierijas ieguldījumus pēc nosacījumiem, kas viņiem patiesi ir svarīgi.

Lielām komandām šī daļa bieži ir vieta, kur visas metriku programmas ticamība tiek uzvarēta vai zaudēta ar vadības ieinteresētajām pusēm. Uzņēmuma vadība, kas apstiprina vairāku miljonu dolāru platformas ieguldījumus, un valsts uzraudzības struktūras, kas apstiprina valsts tehnoloģiju budžetus, abas vēlas atbildes, kas formulētas biznesa vai pilsoņu rezultātu izteiksmē, nevis izvietošanas biežuma vai testu pārklājuma izteiksmē, lai cik labi šīs iekšējās metrikas varētu būt pārvaldītas. Šī daļa ir vieta, kur pārējās grāmatas rūpīgās, ar aizsargbarjerām aizsargātās metrikas beidzot savienojas ar šo ārējo, uz rezultātiem vērsto sarunu.

## Šīs daļas tēmas

- **5.1 Izlaisto defektu līmenis un kvalitātes izlaidumi:** Kvalitātes metrika, kas visbiežāk tieši atspoguļo to, ko klienti faktiski piedzīvo, atšķirībā no 4. daļas iekšējām kvalitātes metrikām.
- **5.2 Funkciju pieņemšanas un lietošanas metrikas:** Vai tas, ko inženierija izveidoja, patiesi tiek izmantots, un konkrētie veidi, kā pieņemšanas dati tiek nepareizi interpretēti.
- **5.3 Klientu un biznesa rezultātu metrikas:** Inženierijas darba savienošana ar rezultātiem, kas biznesam vai valsts misijai patiesi ir svarīgi.
- **5.4 Inženierijas izmaksas un vienības ekonomika:** Inženierijas izmaksu izteikšana terminos, ko finanšu ieinteresētā puse var izmantot tieši.
- **5.5 Inženierijas iniciatīvu ieguldījumu atdeve:** Aizstāvama, godīga ROI pamatojuma izveide lielam inženierijas ieguldījumam un tikpat godīga rīcība, kad pamatojums neiztur.

## Kā šīs tēmas savstarpēji saistītas

Tēma 5.1 sākas vistuvāk mājām, kvalitāte, kā klienti to tieši piedzīvo, un ir dabisks tilts no 4. daļas iekšējām kvalitātes metrikām. Tēma 5.2 uzdod nākamo jautājumu, kad kvalitāte ir ņemta vērā: vai kāds patiesi izmanto to, kas tika izveidots. Tēma 5.3 paplašina objektīvu vēl tālāk uz klientu un biznesa rezultātu pilnu klāstu, kas organizācijai ir svarīgs, no kuriem lietošana ir tikai viens signāls starp vairākiem. Tēmas 5.4 un 5.5 pēc tam pārvērš visu daļu finansiālā: izsakot inženierijas izmaksas un atdevi terminos, kas tieši savienojas ar budžeta un ieguldījumu lēmumiem, noslēdzot cilpu, ko šī daļa atvēra, jautājot, vai inženierijas piepūle patiesi palīdzēja.

Šīs daļas tēmas īpaši smagi balstās uz tēmas 1.6 statistisko pratību, jo biznesa un produkta rezultāti bieži ir trokšņaini, sajaukti ar tirgus apstākļiem un lēni apstiprināmi, tieši tādos apstākļos, kur kļūdas, par kurām brīdina tēma 1.6, visticamāk radīs pārliecinošu, nepareizu secinājumu. Lasiet šo daļu līdzās 7. daļai, kur pāreja uz ģeneratīvo MI paaugstina likmes uz rezultātu mērīšanas pareizu veikšanu tieši tāpēc, ka izvades apjoms, kā šīs daļas tēmas apgalvo visā tekstā, nekad nebija pareizā lieta, ko optimizēt.
