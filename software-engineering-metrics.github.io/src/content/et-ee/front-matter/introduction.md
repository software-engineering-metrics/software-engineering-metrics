# Sissejuhatus

See raamat on praktiline teejuht [tarkvaratehnika](https://en.wikipedia.org/wiki/Software_engineering) hästi mõõtmiseks meeskondadele alates viieliikmelisest idufirmast kuni mitme tuhande inseneriga suurettevõtte või seadusjärgse tulemuslikkuse raamistiku alusel aru andva valitsusasutuseni. See on olemas, sest enamik mõõdikunõu on kas raamistiku kokkuvõte ilma tegevusdetailideta või tööriistamüüja funktsioonide loend. See raamat püüab olla ei üht ega teist: sellel on selge arvamus, mida mõõta, see ütleb selgelt, kuidas iga mõõdikut mängitakse, ja see on praktiline selles, kuidas juhtida mõõdikuprogrammi, mida meeskond usaldab, mitte ei karda.

## Kellele see on mõeldud

Peamine sihtrühm on inimesed, kes valivad, mida organisatsioon mõõdab: inseneeriajuhid, staff- ja principal-insenerid, platvormi- ja DevOps meeskonnad ning programmi- ja tootejuhid. Teisene sihtrühm on iga insener, kes tahab mõista armatuurlaua taga olevat põhjendust, mida teda liigutama palutakse, ja seda, kuidas vaidlustada mõõdikut, mis on lakanud oma eesmärki teenimast. Te ei pea seda kaanest kaaneni lugema. Iga teema seisab omaette, esitab kõigepealt põhiprintsiibid ning lõpeb praktiliste järelduste, küpsusmudeli ja viidetega.

## Kuidas raamat on korraldatud

Raamat on jagatud **osadeks** (täisarvud) ja **teemadeks** (kümnendkohad). Teema **N.0** tutvustab iga osa ja selgitab, kuidas selle teemad omavahel seostuvad; teemad **N.1, N.2, …** käsitlevad teemasid põhjalikult.

- **1. osa, mõõtmise alused:** miks üldse mõõta, Goodharti seadus ja mängimise psühholoogia, tulemuste eelistamine väljundile, juhtimine ja omandus, andmeallikad ning statistiline kirjaoskus, mida iga mõõdikuprogramm vajab.
- **2. osa, voomõõdikud:** Flow Framework, selle voo elemendid ja viis voomõõdikut, tsükliaeg, järjekorrateooria, klassikalised Lean väärtusvoo mõõdikud, pull requesti ja koodiülevaatuse mõõdikud ning DORA raamistik viiteteemana.
- **3. osa, arendajakogemus ja SPACE raamistik:** SPACE raamistik ja selle viis mõõdet ning kuidas viia läbi arendajakogemuse küsitlus, ilma et sellest saaks populaarsusvõistlus.
- **4. osa, koodi ja kvaliteedimõõdikud:** keerukus, testikatvus ja tõhusus, muutlikkus ja kuumad punktid, staatiline analüüs, tehniline võlg ja dokumentatsioon.
- **5. osa, toote- ja ärimõõdikud:** läbilipsanud defektid, funktsiooni omaksvõtt, kliendi- ja äritulemused, ühikuökonoomika ja investeeringutasuvus.
- **6. osa, töökindluse, käitamise ja turbemõõdikud:** SLI-d, SLO-d ja veaeelarved, intsidendimõõdikud, valve ja võimsus ning turbe- ja haavatavusmõõdikud.
- **7. osa, mõõdikud tehisintellekti ajastul:** generatiivse tehisintellekti paradigmanihe, kuidas mõõta tehisintellekti abiga arendust, mõõdikute inflatsiooni risk ja miks tulemustelemeetria saab põhjatäheks, kui väljund odavneb.
- **8. osa, mõõdikuprogrammi loomine:** armatuurlaua kujundamine, ehitada versus osta, mõõdikute kasutuselevõtt hirmu külvamata, küpsusmudel ja järkjärgulise kasutuselevõtu tegevuskava.
- **9. osa, lisad:** sõnastik, mõõdikute definitsioonide ja valemite teatmik, kontroll-loendid, mallid, küpsuse enesehindamine, viited ja register.

## Juhtpõhimõtted

Raamatu selgroo moodustavad kaheksa põhimõtet:

1. **Mõõt, millest saab sihtmärk, lakkab olemast hea mõõt.** Kujundage Goodharti seaduse vastu algusest peale, mitte pärast moonutuse ilmnemist.
2. **Tulemused väljundi ees, väljund tegevuse ees.** Kaaluge iga mõõdikute kogum selle poole, mis kliendi või äri jaoks muutus, mitte selle, mida meeskond tootis või kui hõivatud ta oli.
3. **Iga stiimuliga mõõdik vajab kaitsemõõdikut.** Pange kiirus paari kvaliteediga, läbilaskevõime stabiilsusega ning ärge kunagi ajage taga üht numbrit eraldi.
4. **Mõõtke süsteeme, mitte inimesi.** Süüd individualiseeriv mõõdik lõhub usalduse ja kutsub mängima; süsteemi piirangu paljastav mõõdik kutsub parandama.
5. **Eelistage instrumenteerimist enda teatamisele, kus seda saab, ja enda teatamist, kus ei saa.** Juurutuste arv tuleb torujuhtmest; rahulolu tuleb küsimisest.
6. **Mõõdik teenib oma kohta või kõrvaldatakse.** Iga armatuurlaua paan maksab tähelepanu. Kärpige teadlikult.
7. **Definitsioonid loevad rohkem kui armatuurlauad.** Kaks meeskonda, kes arvutavad „täitmisaega" erinevalt, kulutavad numbri üle vaidlemisele rohkem aega kui selle põhjal tegutsemisele.
8. **Generatiivne tehisintellekt on põhjus uuesti läbi vaadata, mitte ainult uus lähtejoon seada.** Kui väljund odavneb, vajavad väljundi mahule ehitatud mõõdikud uusi kaitsemõõdikuid, mitte ainult uusi sihtmärke.

## Läbivad teemad

[Goodharti seadus](https://en.wikipedia.org/wiki/Goodhart%27s_law) on üks teema, mis läbib selle raamatu iga osa, mitte ainult teemat 1.2. Iga mõõdikuperekonna teema ütleb, kuidas selle käsitletavat mõõdikut mängitakse ja milline kaitsemõõdik selle tabab. Valitsuse ja ettevõtete aruandluskohustusi, kus mõõdikul võib olla seadusjärgne või lepinguline kaal, käsitletakse läbivalt kujunduse sisendina, mitte ühte teemasse piiratud järelmõttena.

## Kuidas seda kasutada

Võtke kasutusele järk-järgult; ärge lööge armatuurlauda suure pauguga meeskonnale, kellel seda pole kunagi olnud. Alustage sealt, kus valu on suurim, kasutage iga teema küpsusmudelit enda ausaks paigutamiseks ja laske kasutuselevõtu tegevuskaval (teema 8.5) tööd järjestada. Eesmärk pole graafikute sein. See on organisatsioon, mis suudab tõenditega öelda, kas see, mida ta teeb, töötab, ja mis usaldab oma numbreid piisavalt, et nende põhjal tegutseda.
