# Kas yra programinės įrangos inžinerijos metrikos?

[Programinės įrangos inžinerijos metrikos](https://en.wikipedia.org/wiki/Software_metric) yra kiekybiniai matai, naudojami programinės įrangos kūrimo procesų, produktų ir komandų kokybei, efektyvumui ir poveikiui vertinti, sekti ir gerinti. Gerai naudojamos, jos veikia kaip sisteminiai diagnostikos įrankiai: atskleidžia operacinius butelio kakliukus, pagrindžia techninės skolos šalinimą ir sieja inžinerinę veiklą su konkrečiais verslo rezultatais. Blogai naudojamos, jos iškraipo elgesį, griauna pasitikėjimą ir apdovanoja būtent tai, ko nereikia.

Ši knyga atsirado todėl, kad dauguma komandų griebiasi metrikų, nenusprendusios, kam metrika *skirta*. Skydelis prisipildo visko, ką lengva suskaičiuoti, vadovų komanda pradeda klausti „ar šis skaičius pakilo, ar nukrito“, ir per ketvirtį komanda optimizuoja skaičių, o ne rezultatą, kurį jis turėjo atspindėti. Šis nesėkmės modelis turi pavadinimą, [Goodharto dėsnis](https://en.wikipedia.org/wiki/Goodhart%27s_law): kai matas tampa tikslu, jis nustoja būti geru matu. Kiekviena šios knygos tema parašyta su šiuo dėsniu už nugaros.

## Dvi pamatinės sistemos

Pramonė iš esmės susitelkė ties dviem moksliniais tyrimais pagrįstomis sistemomis inžinerinio pristatymo ir komandos sveikatos matavimui.

**[DORA metrikos](https://dora.dev/guides/dora-metrics/)** (iš DevOps Research and Assessment programos) matuoja sistemos pralaidumą ir stabilumą: diegimų dažnį, pakeitimų pristatymo laiką, pakeitimų nesėkmių dažnį ir nepavykusio diegimo atkūrimo laiką. 2 dalis aprėpia visas keturias atskiroje pamatinėje temoje kartu su Flow Framework, kurį naudoja pristatymo ir srauto metrikoms plačiau organizuoti, nes DORA gerai matuoja grandinės mechaniką, bet nieko nesako apie tai, kokia vertė grandine juda.

**[SPACE sistema](https://queue.acm.org/detail.cfm?id=3454124)**, sukurta Microsoft, GitHub ir Viktorijos universiteto tyrėjų, atsveria žalią pralaidumą kūrėjų patirtimi per penkias dimensijas: pasitenkinimą ir gerovę, veiklos rezultatus, aktyvumą, komunikaciją ir bendradarbiavimą bei efektyvumą ir srautą. 3 dalis aprėpia ją išsamiai.

Be šių dviejų sistemų, komandos seka lokalizuotas metrikas, sugrupuotas pagal sritį: kodo ir kokybės metrikas (4 dalis), produkto ir verslo metrikas (5 dalis) bei patikimumo, operacijų ir saugumo metrikas (6 dalis). 7 dalis nagrinėja jau vykstantį poslinkį: generatyviojo dirbtinio intelekto įrankiai padarė žalią kodo išvestį beveik nemokamą, vadinasi, kelios metrikos, kuriomis pramonė rėmėsi dešimtmetį, nebereiškia to, ką reiškė anksčiau.

## Kam tai skirta

Pagrindinė auditorija yra žmonės, renkantys, ką ir kodėl komanda matuoja: inžinerijos vadovai, vyresnieji ir pagrindiniai inžinieriai, platformos ir DevOps komandos bei programų ir produktų vadovai, pirmą kartą kuriantys metrikų skydelį ar rezultatų kortelę arba taisantys tą, kuri pradėjo iškraipyti elgesį. Antrinė auditorija yra kiekvienas inžinierius, norintis suprasti, kodėl jo organizacija seka tai, ką seka, ir kaip pasipriešinti, kai metrika naudojama netinkamai.

## Kaip skaityti

Pradėkite čia, tada skaitykite [įvadą](introduction.md), kaip knyga organizuota, arba pereikite tiesiai prie [turinio](table-of-contents.md). Kiekviena tema yra savarankiška: pirmiausia pateikia principus, duoda konkrečias rekomendacijas, įvardija, kaip jos aprėpiama metrika manipuliuojama, ir baigiasi brandos modeliu, klausimais diskusijai ir šaltiniais. Skaityti knygą nuo pradžios iki pabaigos, kad ja naudotumėtės, nebūtina.
