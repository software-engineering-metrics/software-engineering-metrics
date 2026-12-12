# 6.0 6. daļas ievads: uzticamības, operāciju un drošības metrikas

Grāmatas 2. daļa aptvēra, kā izmaiņa nonāk no iesūtījuma produkcijā; šī daļa aptver to, kas notiek, kad tā tur darbojas, bezgalīgi, reālos apstākļos, ko komanda nevar pilnībā kontrolēt. Uzticamības, operāciju un drošības metrikas ir vieta, kur programmatūras inženierijas solījumi sastopas ar ilgstošo realitāti: nevis „vai šī izvietošana izdevās“, bet „vai šī sistēma turpina darboties, nakti pēc nakts, zem slodzes, zem uzbrukuma un zem dežūru rotācijas sprieguma, kurai jābūt ilgtspējīgai gadiem, ne tikai līdz nākamajam incidentam“.

Šīs daļas četras tēmas seko apzinātai loģikai. Pakalpojuma līmeņa rādītāji un mērķi (tēma 6.1) nosaka vārdnīcu un mērķu noteikšanas disciplīnu, no kuras ir atkarīgs viss pārējais šajā daļā. Incidentu metrikas (tēma 6.2) mēra, kas notiek, kad šis mērķis netiek sasniegts. Dežūru un kapacitātes metrikas (tēma 6.3) mēra cilvēku un infrastruktūras izmaksas, lai mērķi turētu sasniegtu. Drošības un ievainojamību metrikas (tēma 6.4) paplašina to pašu uzticamības disciplīnu uz atšķirīgu, bet cieši saistītu risku: nevis „vai tas izgāzīsies pats no sevis“, bet „vai kāds to apzināti izgāzīs“. Visas četras tēmas dala šīs grāmatas galveno disciplīnu: nosauc metriku, nosauc, kā tā tiek manipulēta, un savieno to ar aizsargbarjeru, kas pieķer šo manipulāciju.

Lielām komandām šīs daļas metrikas ir vieta, kur inženierijas solījumi kļūst līgumiski un, valsts kontekstos, dažkārt juridiski. Uzņēmumu organizācijas raksta pakalpojuma līmeņa līgumus pret metrikām, ko ievieš tēma 6.1, ar reāliem finansiāliem sodiem par to neizpildi; valsts organizācijas darbina kritisko publisko infrastruktūru, kur uzticamības vai drošības kļūme nes sekas, kas ir tālu ārpus viena uzņēmuma bilances. Šī daļa visā tekstā uztver šo svaru nopietni.

## Šīs daļas tēmas

- **6.1 Pakalpojuma līmeņa rādītāji, mērķi un kļūdu budžeti:** Vārdnīca un mērķu noteikšanas disciplīna, kas ir visas vietņu uzticamības inženierijas pamatā, un kā kļūdu budžets pārvērš uzticamību par tērējamu, pārvaldāmu resursu, nevis nesasniedzamu absolūtu.
- **6.2 Incidentu metrikas: atklāšana, reaģēšana un atkopšana:** Mērīšana, cik ātri organizācija pamana kļūmi, reaģē uz to un to atrisina, un nevainojošā disciplīna, kas šo mērīšanu notur godīgu.
- **6.3 Dežūru, kapacitātes un operacionālās slodzes metrikas:** Cilvēku un infrastruktūras izmaksas uzticamības uzturēšanai un kāpēc neilgtspējīga dežūru nasta galu galā parādās pati kā uzticamības problēma.
- **6.4 Drošības un ievainojamību pārvaldības metrikas:** Tās pašas disciplinētās, ar aizsargbarjerām savienotās pieejas paplašināšana uz drošības risku, no ievainojamību atklāšanas līdz novēršanai.

## Kā šīs tēmas savstarpēji saistītas

Tēma 6.1 nosaka pamatu, uz kura balstās katra vēlākā šīs daļas tēma: bez skaidra pakalpojuma līmeņa mērķa „cik slikts bija šis incidents“ (tēma 6.2) un „vai mūsu dežūru slodze ir ilgtspējīga“ (tēma 6.3) nav kopīga atskaites punkta, pret kuru mērīt. Tēmas 6.2 incidentu metrikas ir, reālā nozīmē, tēmas 6.1 ieviestā kļūdu budžeta tēriņu ieraksts; tēma 6.3 mēra tās cilvēku sistēmas ilgtspēju, kas atbild par šo tēriņu noturēšanu budžeta robežās; un tēma 6.4 piemēro to pašu mērķu un budžeta domāšanu drošības stāvoklim, kas, atstāts nemērīts, mēdz saņemt uzmanību tikai reaktīvi, pēc incidenta, nevis proaktīvi.

Šī daļa savienojas tieši atpakaļ ar 2. daļu: DORA izmaiņu kļūmju īpatsvars un neveiksmīgas izvietošanas atkopšanas laiks (abi aptverti tēmā 2.10) ir, attiecīgi, vadošais rādītājs un piemērs šīs daļas incidentu metrikām. Tā savienojas arī uz priekšu ar 8. daļu, kur informācijas paneļa un programmas brieduma vadlīnijas lielā mērā balstās uz šīs daļas kļūdu budžeta modeli kā darbības piemēru abstraktā mērķa (uzticamība, drošība) pārvēršanai konkrētā, izsekojamā, neabsolūtā mērķī, ko komanda patiesi var pārvaldīt ikdienā.
