# 4.0 Įvadas į 4 dalį: Kodo ir kokybės metrikos

2 ir 3 dalys matavo, kaip juda darbas ir kaip sekasi jį kuriantiems žmonėms. Ši dalis atsigręžia į patį artefaktą: kodą ir tai, ką metrika gali ir ko negali pasakyti apie jo kokybę. Kodo kokybės metrikos turi ilgiausią istoriją iš visų šios knygos metrikų šeimų, ciklomatinis sudėtingumas siekia 1976 m., ir atitinkamai ilgiausią piktnaudžiavimo istoriją. Ši dalis tą istoriją traktuoja rimtai: kiekviena tema įvardija tikrai naudingą signalą kartu su konkrečiu, gerai dokumentuotu būdu, kuriuo tas signalas apeinamas, kai tik tampa tikslu.

Gija, jungianti šias šešias temas, yra ta, kad nė viena atskira kodo metrika pati savaime nefiksuoja kokybės, o kelios populiariausios aktyviai klaidina, kai vejamos izoliuotai. Aukštas testų padengimo procentas gali sugyventi su testais, nepatikrinančiais nieko prasmingo. Žemas sudėtingumo balas gali sugyventi su kodu, kuris techniškai paprastas, bet koncepciškai nenuoseklus. Kiekviena šios dalies tema suporuoja savo pagrindinę metriką su papildomu patikrinimu, pagaunančiu jos konkrečią aklą zoną: sudėtingumą su prižiūrimumo kontekstu, padengimą su mutaciniu testavimu, kaitą su karštųjų taškų analize, statinę analizę su žmogaus sprendimu, o techninę skolą su prioritetizuotu taisymu, o ne nuolat augančiu, nemylimu užsakymų sąrašu.

Didelėms komandoms kodo ir kokybės metrikos yra tai, kas leidžia valdyti kodo bazę, per didelę, kad ją galėtų laikyti galvoje vienas žmogus. Penkių žmonių komanda gali pasikliauti bendromis tylinčiomis žiniomis, kurios sistemos dalys yra trapios; penkių šimtų inžinierių organizacijai, apimančiai dešimtis paslaugų, reikia instrumentuotų signalų tam trapumui sistemingai rasti. Įmonių ir valdžios organizacijos, dažnai turinčios kodo bazes, matuojamas dešimtmečiais, o ne metais, priklauso nuo šios dalies metrikų prioritetizuojant, kur ribota priežiūros investicija padarys daugiausia gero.

## Šios dalies temos

- **4.1 Kodo sudėtingumo metrikos:** Ciklomatinis sudėtingumas ir jo giminaičiai, ką jie iš tikrųjų prognozuoja ir jų gerai dokumentuota manipuliavimo rizika.
- **4.2 Testų padengimas ir testų veiksmingumas:** Kodėl vien padengimo procentas pasako mažiau, nei atrodo, ir kaip mutacinis testavimas užpildo spragą.
- **4.3 Kodo kaita ir karštųjų taškų analizė:** Konkrečios, mažos kodo bazės dalies, atsakingos už neproporcingą defektų ir priežiūros kainos dalį, radimas.
- **4.4 Statinė analizė ir kodo kvapų metrikos:** Automatizuoti kodo kokybės signalai, jų tikroji vertė ir ribos prieš žmogaus sprendimą.
- **4.5 Techninės skolos matavimas:** Nematomos, neformaliai aptariamos prievolės pavertimas matomu, prioritetizuotu, valdomu portfeliu.
- **4.6 Dokumentacijos ir žinių metrikos:** Matavimas, ar dokumentacija iš tikrųjų padeda, o ne tik ar ji egzistuoja.

## Kaip šios temos susijusios

Šios šešios temos auga nuo mažiausio kodo vieneto į išorę. 4.1 tema prasideda vienos funkcijos ar metodo lygiu; 4.2 tema klausia, ar testai iš tikrųjų patikrina to vieneto elgseną; 4.3 tema atitolina vaizdą, kad rastų, kuriems failams ir moduliams visoje kodo bazėje reikia dėmesio pirmiausia; 4.4 tema prideda automatizuotų įrankių sluoksnį, nuolat skenuojantį visa tai; 4.5 tema paverčia sukauptus visų keturių išvadas valdomu, prioritetizuotu užsakymų sąrašu, o ne išsklaidytu, nesprendžiamu rūpesčiu; o 4.6 tema užbaigia dalį matuodama, ar žinios, reikalingos visam tam saugiai prižiūrėti, iš tikrųjų dokumentuotos ir randamos.

Ši dalis tiesiogiai jungiasi atgal su 2 dalies stabilumo metrikomis: pakeitimų nesėkmių dažnis (2.10 tema) iš esmės yra pasekmė kodo kokybės, kurią ši dalis matuoja prieš srovę. Ji taip pat jungiasi pirmyn su 5 dalies produkto metrikomis, nes ištrūkę defektai (5.1 tema) dažnai atsekami iki būtent tų sudėtingumo karštųjų taškų ir padengimo spragų, kurias ši dalis sukurta išryškinti, kol jos apskritai nepasiekė gamybos.
