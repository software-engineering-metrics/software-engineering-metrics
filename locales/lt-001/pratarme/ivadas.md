# Įvadas

Ši knyga yra praktinis vadovas, kaip gerai matuoti [programinę inžineriją](https://en.wikipedia.org/wiki/Software_engineering) komandoms, nuo penkių žmonių startuolio iki daugiatūkstantinės inžinierių įmonės ar valdžios agentūros, atsiskaitančios pagal įstatyminę veiklos sistemą. Ji atsirado todėl, kad dauguma patarimų apie metrikas yra arba sistemos santrauka be veiklos detalių, arba įrankių pardavėjo funkcijų sąrašas. Ši knyga bando nebūti nė vienu iš jų: ji turi nuomonę, ką matuoti, aiškiai sako, kaip kiekviena metrika manipuliuojama, ir praktiškai aiškina, kaip vykdyti metrikų programą, kuria komanda pasitiki, o ne bijo.

## Kam tai skirta

Pagrindinė auditorija yra žmonės, renkantys, ką organizacija matuoja: inžinerijos vadovai, vyresnieji ir pagrindiniai inžinieriai, platformos ir DevOps komandos bei programų ir produktų vadovai. Antrinė auditorija yra kiekvienas inžinierius, norintis suprasti, kuo remiasi skydelis, kurį jo prašoma judinti, ir kaip ginčyti metriką, nustojusią tarnauti savo tikslui. Skaityti nuo pradžios iki pabaigos nebūtina. Kiekviena tema yra savarankiška, pirmiausia pateikia principus ir baigiasi praktinėmis išvadomis, brandos modeliu bei šaltiniais.

## Kaip knyga organizuota

Knyga suskirstyta į **dalis** (sveikieji skaičiai) ir **temas** (dešimtainiai). Tema **N.0** pristato kiekvieną dalį ir paaiškina, kaip jos temos susijusios; temos **N.1, N.2, …** aprėpia jas išsamiai.

- **1 dalis, Matavimo pagrindai:** kodėl apskritai matuoti, Goodharto dėsnis ir manipuliavimo psichologija, rezultatų pasirinkimas vietoj išvesties, valdymas ir atsakomybė, duomenų šaltiniai ir statistinis raštingumas, kurio reikia kiekvienai metrikų programai.
- **2 dalis, Srauto metrikos:** Flow Framework, jo srauto elementai ir penkios srauto metrikos, ciklo laikas, eilių teorija, klasikinės Lean vertės srauto metrikos, sujungimo užklausų ir kodo peržiūros metrikos bei DORA sistema kaip pamatinė tema.
- **3 dalis, Kūrėjų patirtis ir SPACE sistema:** SPACE sistema ir jos penkios dimensijos bei kaip vykdyti kūrėjų patirties apklausą, kad ji netaptų populiarumo konkursu.
- **4 dalis, Kodo ir kokybės metrikos:** sudėtingumas, testų padengimas ir veiksmingumas, kaita ir karštieji taškai, statinė analizė, techninė skola ir dokumentacija.
- **5 dalis, Produkto ir verslo metrikos:** ištrūkę defektai, funkcijų priėmimas, klientų ir verslo rezultatai, vieneto ekonomika ir investicijų grąža.
- **6 dalis, Patikimumo, operacijų ir saugumo metrikos:** SLI, SLO ir klaidų biudžetai, incidentų metrikos, budėjimas ir pajėgumai bei saugumo ir pažeidžiamumų metrikos.
- **7 dalis, Metrikos dirbtinio intelekto eroje:** generatyviojo dirbtinio intelekto paradigmos poslinkis, kaip matuoti dirbtinio intelekto padedamą kūrimą, metrikų pūtimo rizika ir kodėl rezultatų telemetrija tampa šiaurine žvaigžde, kai išvestis pigsta.
- **8 dalis, Metrikų programos kūrimas:** skydelio kūrimas, kurti ar pirkti, metrikų diegimas nekeliant baimės, brandos modelis ir laipsniško įdiegimo kelio žemėlapis.
- **9 dalis, Priedai:** žodynėlis, metrikų apibrėžimų ir formulių žinynas, kontroliniai sąrašai, šablonai, brandos savęs vertinimas, šaltiniai ir rodyklė.

## Pagrindiniai principai

Aštuoni principai sudaro knygos stuburą:

1. **Matas, tapęs tikslu, nustoja būti geru matu.** Projektuokite prieš Goodharto dėsnį nuo pat pradžių, o ne po to, kai iškraipymas pasirodo.
2. **Rezultatai svarbiau už išvestį, o išvestis svarbiau už aktyvumą.** Kiekvieną metrikų rinkinį sverkite link to, kas pasikeitė klientui ar verslui, o ne ką komanda pagamino ar kiek užsiėmusi buvo.
3. **Kiekviena skatinama metrika turi turėti apsauginę tvorą.** Poruokite greitį su kokybe, pralaidumą su stabilumu ir niekada nesivaikykite vieno skaičiaus atskirai.
4. **Matuokite sistemas, o ne žmones.** Metrika, kuri individualizuoja kaltę, laužo pasitikėjimą ir kviečia manipuliuoti; metrika, atskleidžianti sistemos apribojimą, kviečia tobulėti.
5. **Kur galite, rinkitės instrumentavimą vietoj savęs vertinimo, o kur negalite, rinkitės savęs vertinimą.** Diegimų skaičiai ateina iš grandinės; pasitenkinimas gaunamas paklausus.
6. **Metrika užsitarnauja savo vietą arba atsisakoma.** Kiekviena skydelio plytelė kainuoja dėmesį. Genėkite sąmoningai.
7. **Apibrėžimai svarbiau už skydelius.** Dvi komandos, skirtingai skaičiuojančios „pristatymo laiką“, daugiau laiko praleis ginčydamosi dėl skaičiaus, o ne veikdamos.
8. **Generatyvusis dirbtinis intelektas yra priežastis iš naujo apsvarstyti, o ne vien iš naujo nustatyti pradinį lygį.** Kai išvestis pigsta, metrikoms, pagrįstoms išvesties apimtimi, reikia naujų apsauginių tvorų, o ne vien naujų tikslų.

## Skersinės temos

[Goodharto dėsnis](https://en.wikipedia.org/wiki/Goodhart%27s_law) yra viena tema, einanti per kiekvieną šios knygos dalį, o ne tik 1.2 temą. Kiekviena metrikų šeimos tema nurodo, kaip jos aprėpiama metrika manipuliuojama ir kokia apsauginė tvora tai pagauna. Valdžios sektoriaus ir įmonių ataskaitų įsipareigojimai, kai metrika gali turėti įstatyminį ar sutartinį svorį, traktuojami kaip projektavimo įvestys visur, o ne kaip papildinys, apribotas viena tema.

## Kaip tuo naudotis

Diegkite palaipsniui; nemeskite skydelio iškart komandai, kuri niekada jo neturėjo. Pradėkite ten, kur skausmas didžiausias, naudokite kiekvienos temos brandos modelį sąžiningai save įsivertinti ir leiskite įdiegimo kelio žemėlapiui (8.5 tema) sekvenuoti darbą. Tikslas nėra diagramų siena. Tai organizacija, galinti su įrodymais pasakyti, ar tai, ką daro, veikia, ir pakankamai pasitikinti savo skaičiais, kad pagal juos veiktų.
