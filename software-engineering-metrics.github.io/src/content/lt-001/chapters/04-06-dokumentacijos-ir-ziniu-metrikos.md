# 4.6 Dokumentacijos ir žinių metrikos

## Apžvalga ir motyvacija

Ši tema užbaigia 4 dalį matuodama, ar žinios, reikalingos saugiai prižiūrėti kodo bazę, iš tikrųjų dokumentuotos ir randamos, o ne tik ar dokumentacija techniškai kažkur egzistuoja. 3.5 tema aprėpė komunikaciją ir bendradarbiavimą kaip kūrėjų patirties rūpestį; ši tema aprėpia tą pačią pagrindinę problemą, žinių prieinamumą, iš kodo pusės: ar naujas inžinierius, ar esamas, dirbantis su nepažįstamu kodu, turi tai, ko reikia saugiam pakeitimui, ar tos žinios gyvena tik mažėjančio ilgamečių žmonių skaičiaus galvose.

Matavimo iššūkis čia tikrai sunkus, sunkesnis nei dauguma kitų šios knygos metrikų, nes dokumentacijos kokybė ir naudingumas iš prigimties subjektyvesni nei padengimo procentas ar sudėtingumo balas. Šios temos požiūris yra matuoti naudingumo, o ne egzistavimo tarpininkus: kaip dažnai dokumentacija iš tikrųjų atidaroma, kaip dažnai tas pats klausimas kartojamas nepaisant to, kad dokumentuotas atsakymas egzistuoja, ir kiek laiko užtrunka, kol sistemos nepažįstantis asmuo joje tampa produktyvus. Nė vienas iš šių tarpininkų atskirai nėra tobulas, bet kartu jie suteikia daug sąžiningesnį paveikslą nei wiki puslapių ar README failų, esančių kodo bazėje, skaičiavimas.

Didelėms komandoms šios temos rūpesčiai kaupiasi su organizaciniu stažu ir kaita taip, kad lengva nuvertinti, kol krizė priverčia spręsti: sistema, metų metus prižiūrima tų pačių dviejų inžinierių, gali veikti puikiai beveik be jokios rašytinės dokumentacijos, kol abu tie inžinieriai išeina tais pačiais metais, ir tada organizacija atranda, kad žinios niekada nebuvo užfiksuotos niekur patvarioje vietoje. Įmonių ir valdžios organizacijos, paprastai turinčios ilgesnį sistemų gyvavimo laiką ir mažiau tikrą personalo tęstinumą nei startuolis, šią riziką neša aštriau nei dauguma.

## Pagrindiniai principai

- **Dokumentacijos egzistavimas nėra tas pats, kas dokumentacijos naudingumas.** Matuokite, ar ji iš tikrųjų padeda, o ne tik ar ji yra.
- **Pakartotiniai klausimai nepaisant dokumentuotų atsakymų atskleidžia randamumo problemą, o ne dokumentavimo pastangų problemą.** Daugiau turinio ne visada yra pataisymas.
- **Įvedimo į darbą laikas iki produktyvaus indėlio yra stiprus, praktinis tarpininkas** bendrai žinių sveikatai, tiesiogiai jungiantis su 3.5 temos bendradarbiavimo metrikomis.
- **Žinios, gyvenančios tik žmonių galvose, yra patvarumo rizika,** o ne stabili, tvari būsena, kad ir kaip gerai ji šiuo metu veiktų.
- **Dokumentacija nyksta.** Puslapis, kuris buvo tikslus prieš metus, dabar gali būti aktyviai klaidinantis, ir pats pasenimas turi būti sekamas.

## Rekomendacijos

### Sekite dokumentacijos prieigą ir pasenimą, o ne tik egzistavimą

Kur jūsų dokumentacijos platforma palaiko, sekite, kaip dažnai puslapiai iš tikrųjų peržiūrimi, ir atskirai, kiek laiko praėjo nuo paskutinio puslapio atnaujinimo, palyginti su tuo, kaip dažnai pasikeitė pagrindinė sistema, kurią jis aprašo (kaitos duomenų iš 4.3 temos palyginimas čia tiesiogiai naudingas). Puslapis, aprašantis sistemą, kuri reikšmingai pasikeitė nuo paskutinio puslapio redagavimo, yra stiprus kandidatas būti aktyviai klaidinantis, o ne tik nenaudingas, ir šis pasenimo signalas nusipelno bent tiek pat dėmesio kiek sekimas, ar dokumentacija apskritai egzistuoja.

### Stebėkite pakartotinius klausimus kaip randamumo signalą

Jei tas pats klausimas pakartotinai užduodamas komandos pokalbių kanale ar įvedimo į darbą metu, nepaisant to, kad dokumentuotas atsakymas techniškai kažkur egzistuoja, tas modelis atskleidžia randamumo problemą, atsakymo nėra ten, kur žmonės natūraliai jo ieško, o ne dokumentavimo pastangų problemą, kurią išspręstų daugiau rašymo. Sekite pasikartojančius klausimus aiškiai ir naudokite juos prioritetizuoti esamo turinio pertvarkymą ar geresnį išryškinimą, o ne daugiau jo rašymą.

### Matuokite įvedimo laiką iki pirmo prasmingo, savarankiško indėlio

Ši metrika, pristatyta 3.5 temoje kaip bendradarbiavimo signalas, taip pat yra dokumentacijos ir žinių sveikatos signalas iš kodo pusės. Nuosekliai trumpas, nuspėjamas įvedimo laikas rodo tikrai prieinamas, tikslias žinias; ilgas, labai kintantis laikas, ypač toks, kuris stipriai priklauso nuo to, kuris konkretus asmuo atsitiktinai įveda naują komandos narį, rodo žinias, gyvenančias pavojingai sutelktas individualioje atmintyje, o ne patvarioje, rašytinėje formoje.

### Aiškiai nustatykite ir prioritetizuokite nedokumentuotas kritinių žinių sritis

Palyginkite savo žinių koncentracijos duomenis (3.5 temos [autobuso faktoriaus](https://en.wikipedia.org/wiki/Bus_factor) analizę) su dokumentacijos aprėptimi: sistema su autobuso faktoriumi, lygiu vienam, ir be prasmingos dokumentacijos yra sunki, kaupiama rizika, nusipelnanti prioritetinio dėmesio prieš gerai dokumentuotą sistemą su tuo pačiu žemu autobuso faktoriumi, nes dokumentacija bent jau suteikia dalinį sušvelninimą, kol apmokomas specialus įpėdinis.

### Traktuokite dokumentacijos skolą kaip kategoriją savo techninės skolos užsakymų sąraše

Užuot sekę dokumentacijos spragas atskirai ir neformaliai, sujunkite reikšmingas dokumentacijos spragas į tą patį matomą, kiekybiškai įvertintą užsakymų sąrašą, aprašytą 4.5 temoje, ypač kritinėms, žemo autobuso faktoriaus sistemoms, kad dokumentacijos darbas sąžiningai konkuruotų dėl prioritetizuoto pajėgumo, o ne būtų nuolat atidėliojamas kaip žemesnio statuso užduotis, palyginti su į kodą orientuotu skolos taisymu.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio dokumentacijos matavimo | Mažos pridėtinės sąnaudos | Žinių rizika lieka nematoma, kol krizė priverčia atrasti |
| Dokumentacijos egzistavimo skaičiavimas (puslapių skaičius, README buvimas) | Paprasta, lengva pranešti | Nieko nesako apie naudingumą, tikslumą ar randamumą |
| Prieigos ir pasenimo sekimas | Atskleidžia faktinį naudingumą ir nykimą | Reikalauja dokumentacijos platformos analitikos ir nuolatinės peržiūros disciplinos |
| Įvedimo laikas kaip tarpininkas | Praktiška, konkretu, tiesiogiai susieta su tikru verslo poveikiu | Netiesioginis; įvedimo greitį veikia ir kiti veiksniai, ne tik dokumentacija |

Pagrindinė įtampa yra **išmatuojamumas prieš prasmę**. Dokumentacijos egzistavimą trivialiai lengva suskaičiuoti ir tai beveik nieko naudingo nesako; tikrasis naudingumas, ar kas nors iš tikrųjų gali rasti ir pasikliauti dokumentuotomis žiniomis, kai jų reikia, yra tai, kas iš tikrųjų svarbu, bet sunkiau išmatuojama tiesiogiai. Išspręskite įtampą derindami šios temos rekomenduojamus tarpininkus, prieigos modelius, pasenimą, palyginti su kaita, pakartotinius klausimus ir įvedimo laiką, priimdami, kad nė vienas atskirai nėra tobulas, bet jų konvergencija yra daug prasmingesnė nei vien egzistavimo skaičius.

## Klausimai aptarti su komanda

1. **Mūsų kritiškiausiai, žemiausio autobuso faktoriaus sistemai, ar prasminga, tiksli dokumentacija iš tikrųjų egzistuoja, ar išeinantis ekspertas pasiimtų su savimi didžiąją dalį tikrųjų žinių?** Tai aštriausia, konkrečiausia šios temos pagrindinio rūpesčio versija; atsakykite sąžiningai pirmiausia savo vienai rizikingiausiai sistemai.

2. **Koks klausimas mūsų komandos pokalbiuose užduodamas pakartotinai nepaisant to, kad dokumentuotas atsakymas kažkur egzistuoja?** Jei galite iškart įvardyti vieną, tai randamumo problema, kurią verta ištaisyti tiesiogiai, tikriausiai pertvarkant ar geriau išryškinant esamą turinį, o ne rašant daugiau.

3. **Kiek laiko mūsų naujausias naujas komandos narys užtruko padaryti pirmą prasmingą, savarankišką indėlį ir kaip tai lyginosi su prieš jį buvusiu komandos nariu?** Didelė, nepaaiškinta dispersija tarp individų dažnai rodo žinias, kurios stipriai priklauso nuo to, kas atsitiktinai kitą įveda, o ne patvarią, prieinamą dokumentaciją.

4. **Kada paskutinį kartą tikrinome, ar dokumentacijos dalis vis dar tiksli, palyginti su tuo, kiek pagrindinė sistema pasikeitė nuo jos parašymo?** Jei sąžiningas atsakymas yra „to sistemingai netikriname“, ta pasenimo rizika tikriausiai didesnė, nei kas nors šiuo metu mano.

5. **Ar mūsų techninės skolos užsakymų sąrašas (4.5 tema) apima dokumentacijos spragas, ar dokumentacijos darbas nuolat atidėliojamas kaip žemesnio statuso užduotis, palyginti su kodo taisymais?** Patikrinkite savo faktinį užsakymų sąrašą ir pažiūrėkite, ar dokumentacijos skola matoma ir konkuruoja dėl prioritetizuoto pajėgumo, ar faktiškai nematoma.

6. **Kiek mums kainuotų, jei vienas ar du žmonės, suprantantys mūsų kritiškiausią, mažiausiai dokumentuotą sistemą, išeitų tais pačiais metais?** Į šį konkretų, nemalonų klausimą verta atsakyti sąžiningai, o ne traktuoti riziką kaip abstrakčią ar mažai tikėtiną.

## Sektorių perspektyva

**Startuolis.** Formalios dokumentacijos metrikos paprastai nereikalingos su maža komanda, kur žinios sklinda per nuolatinį, tiesioginį pokalbį. Rizika, kurią reikia stebėti, yra ta pati autobuso faktoriaus koncentracija, nuo kurios 3.5 tema įspėja, dabar konkrečiai pritaikyta dokumentacijai: komandai išaugus už dydžio, kuriame visi kalba kasdien, nedokumentuotos žinios, kurios neformaliai veikė gerai, tampa tikra prievole.

**Maža įmonė.** Pirmiausia teikite pirmenybę savo vienai kritiškiausiai, mažiausiai dubliuojamai sistemai dokumentuoti, net neformaliai, o ne bandykite išsamios dokumentacijos visko. Trumpas, tikslus dokumentas, aprėpiantis jūsų rizikingiausią vieną gedimo tašką, duoda daugiau tikros vertės nei plati, bet paviršutiniška aprėptis visur.

**Didelė įmonė.** Dokumentacijos pasenimas ir randamumas čia abu prastai skalėjasi, nes didelė organizacija kaupia dokumentaciją per daugelį komandų ir platformų greičiau, nei kas nors gali ją išlaikyti aktualią ar nuosekliai organizuotą. Investuokite į dokumentacijos platformos analitiką, kad sektumėte prieigą ir pasenimą dideliu mastu, ir traktuokite dokumentacijos skolą kaip pirmaeilę kategoriją savo visos organizacijos skolos užsakymų sąraše.

**Valdžios sektorius.** Ilgas darbuotojų stažas, įprastas viešojo sektoriaus organizacijose, gali paslėpti sunkią nedokumentuotų žinių riziką už akivaizdaus stabilumo, nes sistema, penkiolika metų prižiūrima to paties asmens, gali veikti puikiai, kol tas asmuo išeina į pensiją. Traktuokite dokumentacijos sveikatą aiškiai kaip operacijų tęstinumo rūpestį, tiesiogiai susietą su darbo jėgos ir įpėdinystės planavimu, o ne tik inžinerinį malonumą.

## Pavyzdžiai

**Didelė įmonė.** Finansinių paslaugų bendrovė atrado, per nesusijusią reorganizaciją, kad jos pagrindinis rizikos skaičiavimo variklis neturėjo prasmingos dokumentacijos, be kelių pasenusių kodo komentarų, o du inžinieriai, geriausiai jį suprantantys, buvo vienu metu perkeliami į naują iniciatyvą. Skubi dokumentavimo pastanga, atlikta esant dideliam laiko spaudimui, išgavo ir užfiksavo kritines žinias prieš įsigaliojant perkėlimui, bet procesas užtruko kelias savaites specialaus vyresniojo inžinieriaus laiko, kuris galėjo būti paskirstytas palaipsniui ir pigiau, jei dokumentacijos sveikata būtų sekama ir prioritetizuojama proaktyviai, o ne atrasta kaip skubi situacija.

**Valdžios sektorius.** Valstijos vyriausybės dešimtmečius senoje bylų valdymo sistemoje per metus buvo sukaupta daug dokumentacijos, bet randamumo auditas nustatė, kad nauji komandos nariai nuosekliai negalėjo rasti atitinkamos esamos dokumentacijos ir pakartotinai užduodavo tuos pačius kelis klausimus komandos kanaluose, klausimus, į kuriuos iš tikrųjų jau buvo atsakyta kažkur agentūros išsiplėtusioje, prastai organizuotoje dokumentacijos platformoje. Užuot rašiusi daugiau turinio, agentūra investavo į esamos dokumentacijos paieškos ir naršymo struktūros pertvarkymą ir pagerinimą, o tolesnė apklausa parodė išmatuojamą pakartotinių klausimų sumažėjimą ir reikšmingai greitesnę pranešamą įvedimo į darbą patirtį naujam personalui, nepridėjus nė vieno naujo turinio puslapio.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už sąmoningą dokumentacijos sveikatos matavimą ir valdymą yra išvengta krizės kaina: aukščiau pateiktas finansinių paslaugų pavyzdys rodo skirtumą tarp proaktyvaus, laipsniško žinių fiksavimo ir brangios, suspaustos skubios pastangos, privertos neplanuoto personalo judėjimo. Nedokumentuotos kritinės žinios yra nuolatinė prievolė, kuri nieko matomai nekainuoja, kol staiga tampa labai brangi iš karto.

Bendra nuosavybės kaina daugiausia yra šios temos rekomenduojamų tarpininkų, prieigos modelių, pasenimo, pakartotinių klausimų, įvedimo laiko, sekimo disciplina ir noras sujungti dokumentacijos spragas į prioritetizuotą užsakymų sąrašą, o ne traktuoti jas kaip nuolat žemesnio statuso nei į kodą orientuotą darbą. Ta disciplina kainuoja gerokai mažiau nei krizės režimo žinių išgavimas, kurį finansinių paslaugų pavyzdys rodo kaip alternatyvą.

## Antišablonai ir spąstai

- **Dokumentacijos egzistavimo, o ne naudingumo skaičiavimas:** beveik nieko nesako apie tai, ar žinios iš tikrųjų prieinamos, kai reikia.
- **Daugiau turinio rašymas atsakant į pakartotinius klausimus, pirmiausia netikrinant randamumo:** dažnai sprendžia visiškai netinkamą problemą.
- **Niekada netikrinant dokumentacijos pasenimo, palyginti su tuo, kiek sistema pasikeitė:** rizikuoja aktyviai klaidinančiu, pasenusiu turiniu.
- **Dokumentacijos skolos traktavimas kaip nuolat žemesnio statuso nei kodo skola:** palieka ją chroniškai deprioritetizuotą ir nematomą užsakymų sąraše.
- **Akivaizdaus stabilumo, sistemos, nesikeitusios metų metus, supainiojimas su maža rizika:** gali paslėpti sunkią, nedokumentuotą autobuso faktoriaus problemą už sistemos, kuriai tiesiog dar neprireikė vienintelio eksperto.
- **Kritinių nedokumentuotų žinių atradimas tik per skubų personalo perėjimą:** brangi, išvengiama nesėkmės forma, kurios užkirsti kelią sukurta ši tema.

## Brandos modelis

- **1 lygis, Pradinis:** Dokumentacijos sveikata nematuojama; žinių koncentracija ir pasenimo rizika atrandama tik per krizę.
- **2 lygis, Plėtojimas:** Kai kuri dokumentacija egzistuoja, bet nėra sistemingo prieigos, pasenimo ar randamumo sekimo.
- **3 lygis, Standartizavimas:** Prieiga ir pasenimas sekami kritinėms sistemoms, o įvedimo laikas matuojamas kaip žinių sveikatos tarpininkas visoje organizacijoje.
- **4 lygis, Valdymas:** Dokumentacijos spragos sujungtos į prioritetizuotą techninės skolos užsakymų sąrašą, palygintos su autobuso faktoriaus rizika sunkiausioms kombinuotoms rizikoms nustatyti.
- **5 lygis, Orkestravimas:** Organizacija proaktyviai nustato ir sprendžia nedokumentuotų kritinių žinių riziką, kol personalo perėjimas nepriverčia to padaryti, ir gali nurodyti konkrečius, išmatuojamus įvedimo ar incidentų reagavimo pagerėjimus, atsektus iki dokumentacijos investicijų.

## Idėjos diskusijai

1. Koks yra mūsų vienintelis sunkiausias žemo autobuso faktoriaus ir prastos dokumentacijos derinys dabar?
2. Koks klausimas užduodamas pakartotinai nepaisant to, kad dokumentuotas atsakymas egzistuoja?
3. Kaip žinotume, ar kritinės dokumentacijos dalis tapo pasenusi ir klaidinanti?
4. Ar mūsų techninės skolos užsakymų sąrašas apima dokumentacijos spragas, ar jos nematomos?
5. Kiek mums kainuotų, jei mūsų mažiausiai dokumentuotos sistemos vienintelis ekspertas išeitų šiais metais?

## Pagrindinės išvados

- Matuokite **naudingumą, o ne egzistavimą**: ar dokumentacija iš tikrųjų padeda, naudodami tarpininkus, tokius kaip prieigos modeliai, pasenimas ir pakartotiniai klausimai.
- **Pakartotiniai klausimai nepaisant dokumentuotų atsakymų** atskleidžia randamumo problemą, o ne būtinai turinio pastangų problemą.
- **Įvedimo laikas iki produktyvaus indėlio** yra stiprus, praktinis tarpininkas bendrai žinių sveikatai.
- **Nedokumentuotos kritinės žinios yra kaupiama rizika**, ypač kartu su žemu autobuso faktoriumi (3.5 tema); ji nieko matomai nekainuoja, kol staiga kainuoja labai daug iš karto.
- Sujunkite **dokumentacijos spragas į savo techninės skolos užsakymų sąrašą** (4.5 tema), kad jos sąžiningai konkuruotų dėl prioritetizuoto pajėgumo.

## Šaltiniai ir papildoma literatūra

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, autoriai Jared Bhatti, Zachariah Goldberg, Ted Kubaska ir Sarah Moir (praktinės dokumentavimo praktikos inžinerijos komandoms).
- *A Philosophy of Software Design*, autorius John Ousterhout (ryšys tarp dokumentacijos, sudėtingumo ir prižiūrimumo).
- *Team Topologies*, autoriai Matthew Skelton ir Manuel Pais (organizacinio dizaino pasekmės sutelktoms ir paskirstytoms žinioms).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (dokumentacija kaip viena iš gebėjimų, koreliuojančių su pristatymo veikla).
