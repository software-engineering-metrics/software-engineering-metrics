# 3.0 3. daļas ievads: izstrādātāju pieredze un SPACE ietvars

Grāmatas 2. daļa mērīja piegādi no ārpuses: cik ātri un cik droši kods virzās cauri cauruļvadam. Šī daļa mēra to cilvēku pieredzi, kas šo kodu ražo, un tā pastāv tāpēc, ka vien piegādes metriku komplekts var izskatīties izcils, kamēr aiz tā esošie cilvēki izdeg, slīkst pārtraukumos vai kluši atslēdzas. Organizācija, kas vēro tikai DORA metrikas, var tās uzlabot gadu vai divus, spiežot komandu stiprāk, līdz brīdim, kad aiztecināšana, kvalitātes sabrukums vai izdegšana izdzēš ieguvumu uzreiz. Šī daļa ir pretsvars.

Centrālais elements ir [SPACE ietvars](https://queue.acm.org/detail.cfm?id=3454124), ko izstrādājuši pētnieki no Microsoft, GitHub un Viktorijas universitātes (University of Victoria) konkrēti kā korektīvu nozares ieradumam mērīt izstrādātāju produktivitāti ar vienu, viegli manipulējamu aizstājēju, piemēram, koda rindu vai apņemšanos skaitu. SPACE aptver piecas dimensijas: apmierinātība un labsajūta, sniegums, aktivitāte, komunikācija un sadarbība, kā arī efektivitāte un plūsma. Ietvara galvenā disciplīna un iemesls, kāpēc šī daļa to uztver ar tādu pašu stingrību, ar kādu 2. daļa uztver savas plūsmas metrikas, ir tas, ka neviena atsevišķa dimensija pati par sevi nav uzticama; vērtība rodas tieši no visu piecu uzturēšanas redzeslokā kopā, lai komanda nevarētu izskatīties labi vienā asī, kluši sabojājot citu.

Lielām komandām izstrādātāju pieredzes metrikas atbild uz jautājumu, ko DORA nevar: vai šī piegādes veiktspēja ir ilgtspējīga un vai organizācija saglabā cilvēkus, kas to rada. Uzņēmumu organizācijas, kas ignorē šo daļu, mēdz atklāt izmaksas caur aiztecināšanas datiem un izejas intervijām, krietni pēc tam, kad kaitējums ir nodarīts; valsts organizācijām, kas bieži darbojas zem valsts sektora atalgojuma ierobežojumiem, kuri ierobežo to spēju konkurēt tikai ar kompensāciju, ir sevišķi spēcīgi iemesli uztvert izstrādātāju pieredzi kā pirmās šķiras, aktīvi pārvaldītu jautājumu, nevis kā pēcdomu.

## Šīs daļas tēmas

- **3.1 SPACE ietvars:** Piecas dimensijas kopā, kāpēc neviena atsevišķa nav uzticama viena pati un kā no tām izveidot patiesi līdzsvarotu metriku komplektu.
- **3.2 Apmierinātības un labsajūtas metrikas:** Piepildījuma, neapmierinātības un izdegšanas riska mērīšana, dimensija, ko neviena sistēmas telemetrija nevar tieši novērot.
- **3.3 Snieguma metrikas un rezultātu aizstājēji:** Dimensija, ko visvieglāk sajaukt ar aktivitāti, un kā tās vietā mērīt patiesu rezultātu ieguldījumu.
- **3.4 Aktivitātes metrikas un to robežas:** Apņemšanās skaits, koda rindas un kāpēc šī ir bīstamākā dimensija, kurai piešķirt pārāk lielu svaru.
- **3.5 Komunikācijas un sadarbības metrikas:** Kā informācija patiesi plūst starp cilvēkiem un komandām un kā izskatās veselīgs modelis.
- **3.6 Efektivitāte un plūsma: dziļais darbs un pārtraukumi:** Nepārtrauktā laika aizsardzība, ko prasa reāls inženierijas darbs, un to pārtraucošās berzes mērīšana.
- **3.7 Izstrādātāju pieredzes aptaujas un DevEx metrikas:** Kā veikt aptauju, kas rada uzticamu signālu, nevis popularitātes konkursu, un kā to apvienot ar objektīviem datiem.

## Kā šīs tēmas savstarpēji saistītas

Tēma 3.1 ievieš visas piecas SPACE dimensijas kopā, un tēmas 3.2 līdz 3.6 pēc tam uzņemas katru dimensiju pēc kārtas reālā dziļumā, tādā secībā, kādā SPACE pētnieki tās izklāsta. Tēma 3.7 noslēdz daļu ar aptauju veidošanas praktisko mehāniku, jo apmierinātība, sniegums un sadarbība visas daļēji balstās uz pašziņotiem datiem (tēmas 1.5 instrumentēšanas pret pašziņošanu atšķirība ir tieši attiecināma visā šajā daļā), un slikti izveidota aptauja grauj katru no iepriekšējām tēmām.

Šīs daļas galvenā disciplīna, līdzsvars pa dimensijām, nevis stiprums vienā, ir šīs grāmatas skaidrākais darba piemērs tēmas 1.3 rezultātu pār izvadi principam, piemērotam cilvēkiem, nevis piegādes cauruļvadam. Aktivitāte (tēma 3.4) ir SPACE dimensija, kas visvairāk atgādina tīru izvades metriku, un šī daļa to attiecīgi arī uztver: noderīga kā viena ievade no piecām, bīstama kā patstāvīgs signāls. Lasot līdzās 2. daļai, šī daļa pabeidz ainu, ko DORA vien nevar sniegt: ne tikai vai programmatūra tiek piegādāta ātri un droši, bet vai cilvēki, kas to piegādā, spēj uzturēt šo tempu.
