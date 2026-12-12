# Programinės įrangos inžinerijos metrikos

Darbo knyga apie tai, kaip gerai matuoti **programinę įrangą kuriančią inžineriją**: kaip rinktis metrikas, atspindinčias tikrus rezultatus, o ne aktyvumą, sistemos, kuriomis remiasi ši knyga (Flow Framework, SPACE sistema, eilių teorija ir DORA metrikos), svarbios metrikų šeimos ir kaip vykdyti metrikų programą, kuri padeda komandai tobulėti, o ne ją prižiūri.

Knyga aprėpia pristatymą ir srautą, kūrėjų patirtį, kodą ir kokybę, produkto ir verslo rezultatus, patikimumą ir saugumą bei tai, kaip generatyvusis dirbtinis intelektas keičia šių skaičių prasmę.

- **[Kas yra programinės įrangos inžinerijos metrikos?](pratarme/kas-yra-programines-irangos-inzinerijos-metrikos.md):** pradėkite čia
- **[Įvadas](pratarme/ivadas.md):** kas yra ši knyga ir kaip ją skaityti
- **[Turinys](pratarme/turinys.md):** pilnas temų sąrašas

## Kaip skaityti šią knygą

Dalys žymimos sveikaisiais skaičiais, temos dešimtainiais. Tema **N.0** pristato kiekvieną dalį; **N.1, N.2, …** yra jos temos. 9 dalyje surinkti priedai (žodynėlis, formulių žinynas, kontroliniai sąrašai, šablonai, brandos savęs vertinimas, šaltiniai ir rodyklė). Kiekviena metrikų šeimos tema pateikia principus, rekomendacijas, kompromisus, sektorių perspektyvą, pavyzdžius (įmonių ir valdžios sektoriaus), verslo pagrindimą (ROI/TCO), antišablonus, brandos modelį, klausimus diskusijai ir šaltinius, taip pat įvardija, kaip metrika manipuliuojama ir kokia apsauginė tvora tai pagauna. Diegkite palaipsniui; ne viskuo iškart.

## Turinys

### 1 dalis: Matavimo pagrindai
- [1.0 Įvadas](temos/01-00-pagrindai-matavimo.md)
- [1.1 Kodėl matuoti programinės įrangos inžineriją](temos/01-01-kodel-matuoti-programines-irangos-inzinerija.md)
- [1.2 Goodharto dėsnis ir metrikų psichologija](temos/01-02-goodharto-desnis-ir-metriku-psichologija.md)
- [1.3 Rezultatai svarbiau už išvestį: ką rinktis matuoti](temos/01-03-rezultatai-svarbiau-uz-israda.md)
- [1.4 Metrikų valdymas ir atsakomybė](temos/01-04-metriku-valdymas-ir-atsakomybe.md)
- [1.5 Duomenų šaltiniai ir instrumentavimas](temos/01-05-duomenu-saltiniai-ir-instrumentavimas.md)
- [1.6 Statistinis raštingumas inžinerinėms metrikoms](temos/01-06-statistinis-rastingumas-inzinerinems-metrikoms.md)

### 2 dalis: Srauto metrikos
- [2.0 Įvadas](temos/02-00-srauto-metrikos.md)
- [2.1 Srauto sistema](temos/02-01-srauto-sistema.md)
- [2.2 Srauto elementai: funkcijos, defektai, rizikos ir skola](temos/02-02-srauto-elementai.md)
- [2.3 Srauto greitis ir srauto pasiskirstymas](temos/02-03-srauto-greitis-ir-srauto-pasiskirstymas.md)
- [2.4 Srauto laikas ir srauto apkrova](temos/02-04-srauto-laikas-ir-srauto-apkrova.md)
- [2.5 Srauto efektyvumas ir nebaigtas darbas](temos/02-05-srauto-efektyvumas-ir-nebaigtas-darbas.md)
- [2.6 Ciklo laikas ir jo komponentai](temos/02-06-ciklo-laikas-ir-jo-komponentai.md)
- [2.7 Eilių teorija](temos/02-07-eiliu-teorija.md)
- [2.8 Lean vertės srauto metrikos](temos/02-08-lean-vertes-srauto-metrikos.md)
- [2.9 Užklausų sujungimo ir kodo peržiūros metrikos](temos/02-09-uzklausu-sujungimo-ir-kodo-perziuros-metrikos.md)
- [2.10 DORA metrikų sistema](temos/02-10-dora-metriku-sistema.md)

### 3 dalis: Kūrėjų patirtis ir SPACE sistema
- [3.0 Įvadas](temos/03-00-kureju-patirtis-ir-space-sistema.md)
- [3.1 SPACE sistema](temos/03-01-space-sistema.md)
- [3.2 Pasitenkinimo ir gerovės metrikos](temos/03-02-pasitenkinimo-ir-geroves-metrikos.md)
- [3.3 Veiklos rezultatų metrikos ir rezultatų tarpininkai](temos/03-03-veiklos-rezultatu-metrikos-ir-rezultatu-tarpininkai.md)
- [3.4 Aktyvumo metrikos ir jų ribos](temos/03-04-aktyvumo-metrikos-ir-ju-ribos.md)
- [3.5 Komunikacijos ir bendradarbiavimo metrikos](temos/03-05-komunikacijos-ir-bendradarbiavimo-metrikos.md)
- [3.6 Efektyvumas ir srautas: gilus darbas ir pertraukimai](temos/03-06-efektyvumas-ir-srautas-gilus-darbas-ir-pertraukimai.md)
- [3.7 Kūrėjų patirties apklausos ir DevEx metrikos](temos/03-07-kureju-patirties-apklausos-ir-devex-metrikos.md)

### 4 dalis: Kodo ir kokybės metrikos
- [4.0 Įvadas](temos/04-00-kodo-ir-kokybes-metrikos.md)
- [4.1 Kodo sudėtingumo metrikos](temos/04-01-kodo-sudetingumo-metrikos.md)
- [4.2 Testų padengimas ir testų veiksmingumas](temos/04-02-testu-padengimas-ir-testu-veiksmingumas.md)
- [4.3 Kodo kaita ir karštųjų taškų analizė](temos/04-03-kodo-kaita-ir-karstuju-tasku-analize.md)
- [4.4 Statinė analizė ir kodo kvapų metrikos](temos/04-04-statine-analize-ir-kodo-kvapu-metrikos.md)
- [4.5 Techninės skolos matavimas](temos/04-05-technines-skolos-matavimas.md)
- [4.6 Dokumentacijos ir žinių metrikos](temos/04-06-dokumentacijos-ir-ziniu-metrikos.md)

### 5 dalis: Produkto ir verslo metrikos
- [5.0 Įvadas](temos/05-00-produkto-ir-verslo-metrikos.md)
- [5.1 Ištrūkusių defektų dažnis ir kokybės ištrūkimai](temos/05-01-istrukusiu-defektu-dazniai-ir-kokybes-istrukimai.md)
- [5.2 Funkcijų priėmimo ir naudojimo metrikos](temos/05-02-funkciju-priemimo-ir-naudojimo-metrikos.md)
- [5.3 Klientų ir verslo rezultatų metrikos](temos/05-03-klientu-ir-verslo-rezultatu-metrikos.md)
- [5.4 Inžinerijos kaina ir vieneto ekonomika](temos/05-04-inzinerijos-kaina-ir-vieneto-ekonomika.md)
- [5.5 Investicijų grąža inžinerijos iniciatyvoms](temos/05-05-investiciju-grazos-inzinerijos-iniciatyvoms.md)

### 6 dalis: Patikimumo, operacijų ir saugumo metrikos
- [6.0 Įvadas](temos/06-00-patikimumo-operaciju-ir-saugumo-metrikos.md)
- [6.1 Paslaugos lygio rodikliai, tikslai ir klaidų biudžetai](temos/06-01-paslaugos-lygio-rodikliai-tikslai-ir-klaidu-biudzetai.md)
- [6.2 Incidentų metrikos: aptikimas, reagavimas ir atkūrimas](temos/06-02-incidentu-metrikos-aptikimas-reagavimas-ir-atkurimas.md)
- [6.3 Budėjimo, pajėgumų ir operacinės apkrovos metrikos](temos/06-03-budejimo-pajegumu-ir-operacines-apkrovos-metrikos.md)
- [6.4 Saugumo ir pažeidžiamumų valdymo metrikos](temos/06-04-saugumo-ir-pazeidziamumu-valdymo-metrikos.md)

### 7 dalis: Metrikos dirbtinio intelekto eroje
- [7.0 Įvadas](temos/07-00-metrikos-dirbtinio-intelekto-eroje.md)
- [7.1 Generatyvaus dirbtinio intelekto paradigmos poslinkis](temos/07-01-generatyvaus-dirbtinio-intelekto-paradigmos-poslinkis.md)
- [7.2 Dirbtinio intelekto padedamo programinės įrangos kūrimo matavimas](temos/07-02-dirbtinio-intelekto-padedamo-programines-irangos-kurimo-matavimas.md)
- [7.3 Metrikų pūtimo ir kokybės skiedimo rizikos](temos/07-03-metriku-pucimo-ir-kokybes-skiedimo-rizikos.md)
- [7.4 Rezultatų telemetrija kaip naujoji šiaurinė žvaigždė](temos/07-04-rezultatu-telemetrija-kaip-naujoji-siaurine-zvaigzde.md)

### 8 dalis: Metrikų programos kūrimas
- [8.0 Įvadas](temos/08-00-metriku-programos-kurimas.md)
- [8.1 Inžinerijos metrikų skydelio kūrimas](temos/08-01-inzinerijos-metriku-skydelio-kurimas.md)
- [8.2 Įrankių peizažas: kurti ar pirkti](temos/08-02-irankiu-peizazas-kurti-ar-pirkti.md)
- [8.3 Metrikų diegimas nekeliant baimės](temos/08-03-metriku-diegimas-nekeliant-baimes.md)
- [8.4 Inžinerijos metrikų programų brandos modelis](temos/08-04-inzinerijos-metriku-programu-brandos-modelis.md)
- [8.5 Laipsniško įdiegimo kelio žemėlapis](temos/08-05-laipsnisko-idiegimo-kelio-zemelapis.md)

### 9 dalis: Priedai
- [9.0 Įvadas](temos/09-00-priedai.md)
- [9.1 Žodynėlis](temos/09-01-zodynelis.md)
- [9.2 Metrikų apibrėžimų ir formulių žinynas](temos/09-02-metriku-apibrezimu-ir-formuliu-zinynas.md)
- [9.3 Kontroliniai sąrašai](temos/09-03-kontroliniai-sarasai.md)
- [9.4 Šablonai](temos/09-04-sablonai.md)
- [9.5 Brandos savęs vertinimas](temos/09-05-brandos-saves-vertinimas.md)
- [9.6 Šaltiniai ir papildoma literatūra](temos/09-06-saltiniai-ir-papildoma-literatura.md)
- [9.7 Rodyklė](temos/09-07-rodykle.md)

## Skersinės temos

[Goodharto dėsnis](https://en.wikipedia.org/wiki/Goodhart%27s_law) valdo kiekvieną temą: matas, tapęs tikslu, nustoja būti geru matu, todėl kiekviena metrikų šeima čia pateikiama su savo manipuliavimo vektoriumi ir apsaugine tvora. Rezultatai visur sveriami labiau už išvestį ir aktyvumą. Valdžios sektoriaus ir įmonių ataskaitų įsipareigojimai traktuojami kaip projektavimo įvestys, o ne kaip papildinys, o perėjimas prie generatyviojo dirbtinio intelekto laikomas priežastimi iš naujo apsvarstyti, ką šios metrikos reiškia, o ne vien nauju stulpeliu skydelyje.

## Be temų

- **[Pavyzdžiai](pavyzdziai/apzvalga.md):** nedideli, konkretūs knygos idėjų panaudojimo pavyzdžiai.
- **[Apie šį projektą](projektas/apzvalga.md):** kaip knyga kuriama, tikrinama ir skelbiama.
- **[Prisidėjimas](prisidejimas/apzvalga.md):** kaip padėti ir namų stiliaus taisyklės.
