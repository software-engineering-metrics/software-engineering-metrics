# 3.0 Įvadas į 3 dalį: Kūrėjų patirtis ir SPACE sistema

2 dalis matavo pristatymą iš išorės: kaip greitai ir kaip saugiai kodas juda konvejeriu. Ši dalis matuoja patirtį žmonių, kurie tą kodą kuria, ir ji egzistuoja todėl, kad vien pristatymo metrikų rinkinys gali atrodyti puikiai, kai už jo stovintys žmonės perdega, skęsta pertraukimuose ar tyliai praranda motyvaciją. Organizacija, stebinti tik DORA metrikas, gali jas gerinti metus ar dvejus spausdama komandą stipriau, kol kaitos, kokybės žlugimas ar perdegimas vienu metu ištrina visą laimėjimą. Ši dalis yra atsvara.

Pagrindinis akcentas yra [SPACE sistema](https://queue.acm.org/detail.cfm?id=3454124), sukurta Microsoft, GitHub ir Viktorijos universiteto tyrėjų būtent kaip pataisa pramonės įpročiui matuoti kūrėjų produktyvumą per vieną, lengvai apeinamą tarpininką, tokį kaip kodo eilutės ar įsipareigojimų skaičius. SPACE aprėpia penkias dimensijas: pasitenkinimą ir gerovę, veiklos rezultatus, aktyvumą, komunikaciją ir bendradarbiavimą, efektyvumą ir srautą. Pagrindinė sistemos disciplina, ir priežastis, kodėl ši dalis ją traktuoja tokiu pat griežtumu, kokį 2 dalis taiko savo srauto metrikoms, yra ta, kad nė viena atskira dimensija pati savaime nėra patikima; vertė kyla būtent iš visų penkių laikymo akyse kartu, kad komanda negalėtų atrodyti gerai vienoje ašyje tyliai kenkdama kitai.

Didelėms komandoms kūrėjų patirties metrikos atsako į klausimą, kurio DORA negali: ar šis pristatymo našumas tvarus ir ar organizacija išlaiko jį kuriančius žmones. Įmonių organizacijos, ignoruojančios šią dalį, paprastai kainą atranda iš kaitos duomenų ir išėjimo pokalbių, gerokai po to, kai žala jau padaryta; valdžios organizacijos, dažnai veikiančios viešojo sektoriaus atlyginimų apribojimų sąlygomis, ribojančiomis galimybę konkuruoti vien atlygiu, turi ypač rimtų priežasčių traktuoti kūrėjų patirtį kaip pirmaeilį, aktyviai valdomą rūpestį, o ne papildomą dalyką.

## Šios dalies temos

- **3.1 SPACE sistema:** Visos penkios dimensijos kartu, kodėl nė viena atskira nėra patikima, ir kaip iš jų sukurti tikrai subalansuotą metrikų rinkinį.
- **3.2 Pasitenkinimo ir gerovės metrikos:** Pasitenkinimo, nusivylimo ir perdegimo rizikos matavimas, dimensija, kurios jokia sistemos telemetrija tiesiogiai negali stebėti.
- **3.3 Veiklos rezultatų metrikos ir rezultatų tarpininkai:** Dimensija, kurią lengviausia supainioti su aktyvumu, ir kaip vietoj to matuoti tikrą indėlį į rezultatus.
- **3.4 Aktyvumo metrikos ir jų ribos:** Įsipareigojimų skaičius, kodo eilutės ir kodėl tai pavojingiausia dimensija, kuriai teikti per didelį svorį.
- **3.5 Komunikacijos ir bendradarbiavimo metrikos:** Kaip informacija iš tikrųjų teka tarp žmonių ir komandų ir kaip atrodo sveikas modelis.
- **3.6 Efektyvumas ir srautas: gilus darbas ir pertraukimai:** Neperkertamo laiko, kurio reikia tikram inžineriniam darbui, apsauga ir jį ardančios trinties matavimas.
- **3.7 Kūrėjų patirties apklausos ir DevEx metrikos:** Kaip atlikti apklausą, duodančią patikimą signalą, o ne populiarumo konkursą, ir kaip ją derinti su objektyviais duomenimis.

## Kaip šios temos susijusios

3.1 tema pristato visas penkias SPACE dimensijas kartu, o 3.2–3.6 temos tada paeiliui nagrinėja kiekvieną dimensiją tikru gyliu, ta tvarka, kuria juos pateikia SPACE tyrėjai. 3.7 tema užbaigia dalį praktine apklausų dizaino mechanika, nes pasitenkinimas, veiklos rezultatai ir bendradarbiavimas iš dalies remiasi savo pačių pateiktais duomenimis (1.5 temos skirtumas tarp instrumentavimo ir savęs pranešimo yra tiesiogiai svarbus visoje šioje dalyje), o blogai suprojektuota apklausa pakerta kiekvieną ankstesnę temą.

Šios dalies pagrindinė disciplina, balansas tarp dimensijų, o ne stiprumas vienoje, yra aiškiausias šios knygos veikiantis 1.3 temos principo „rezultatai svarbiau už išvadą“, pritaikyto žmonėms, o ne pristatymo konvejeriui, pavyzdys. Aktyvumas (3.4 tema) yra SPACE dimensija, labiausiai primenanti gryną išvesties metriką, ir ši dalis taip ją ir traktuoja: naudinga kaip vienas iš penkių įvesčių, pavojinga kaip atskiras signalas. Skaitoma kartu su 2 dalimi, ši dalis užbaigia paveikslą, kurio vien DORA negali pateikti: ne tik ar programinė įranga pristatoma greitai ir saugiai, bet ir ar ją pristatantys žmonės gali išlaikyti tą tempą.
