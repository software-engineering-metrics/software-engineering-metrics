# Mis on tarkvaratehnika mõõdikud?

[Tarkvaratehnika mõõdikud](https://en.wikipedia.org/wiki/Software_metric) on kvantitatiivsed mõõdud, mida kasutatakse tarkvaraarenduse protsesside, toodete ja meeskondade kvaliteedi, tõhususe ja mõju hindamiseks, jälgimiseks ja parandamiseks. Hästi tehtuna toimivad need süsteemsete diagnostikavahenditena: nad paljastavad tegevuslikke kitsaskohti, põhjendavad tehnilise võla kõrvaldamist ja joondavad inseneeritegevuse konkreetsete äritulemustega. Halvasti tehtuna moonutavad need käitumist, kahjustavad usaldust ja tasustavad täpselt valesid asju.

See raamat on olemas, sest enamik meeskondi haarab mõõdikute järele enne, kui on otsustanud, milleks mõõdik *on*. Armatuurlaud täitub kõigega, mida on lihtne loendada, juhtkond hakkab küsima, „kas see number on üleval või all", ja ühe kvartali jooksul optimeerib meeskond numbrit, mitte tulemust, mida see pidi esindama. Sellel läbikukkumisel on nimi, [Goodharti seadus](https://en.wikipedia.org/wiki/Goodhart%27s_law): kui mõõdust saab sihtmärk, lakkab see olemast hea mõõt. Iga selle raamatu teema on kirjutatud selle seaduse toel.

## Kaks alusraamistikku

Valdkond on suuresti koondunud kahe uurimistööl põhineva raamistiku ümber inseneeriatarne ja meeskonna tervise mõõtmiseks.

**[DORA mõõdikud](https://dora.dev/guides/dora-metrics/)** (programmist DevOps Research and Assessment) mõõdavad süsteemi läbilaskevõimet ja stabiilsust: juurutussagedust, muudatuste täitmisaega, muudatuste ebaõnnestumise määra ja ebaõnnestunud juurutusest taastumise aega. Raamatu 2. osa käsitleb kõiki nelja eraldi viiteteemas koos Flow Framework'iga, mida see kasutab tarne- ja voomõõdikute laiemaks korraldamiseks, sest DORA mõõdab torujuhtme mehaanikat hästi, kuid ei ütle midagi selle kohta, millist väärtust torujuhtmes liigub.

**[SPACE raamistik](https://queue.acm.org/detail.cfm?id=3454124)**, mille lõid Microsofti, GitHubi ja Victoria ülikooli teadlased, tasakaalustab toorest läbilaskevõimet arendajakogemusega viies mõõtmes: rahulolu ja heaolu, tulemuslikkus, tegevus, suhtlus ja koostöö ning tõhusus ja voog. 3. osa käsitleb seda põhjalikult.

Lisaks neile kahele raamistikule jälgivad meeskonnad valdkonna kaupa rühmitatud kohalikke mõõdikuid: koodi ja kvaliteedimõõdikud (4. osa), toote- ja ärimõõdikud (5. osa) ning töökindluse, käitamise ja turbemõõdikud (6. osa). 7. osa käsitleb juba käimasolevat nihet: generatiivse tehisintellekti tööriistad on teinud toore koodiväljundi peaaegu tasuta, mis tähendab, et mitmed mõõdikud, millele see valdkond on kümme aastat toetunud, ei tähenda enam seda, mida varem.

## Kellele see on mõeldud

Peamine sihtrühm on inimesed, kes valivad, mida meeskond mõõdab ja miks: inseneeriajuhid, staff- ja principal-insenerid, platvormi- ja DevOps meeskonnad ning programmi- ja tootejuhid, kes ehitavad esimest korda mõõdikute armatuurlauda või tulemuskaarti või parandavad sellist, mis on hakanud käitumist moonutama. Teisene sihtrühm on iga insener, kes tahab mõista, miks tema organisatsioon jälgib seda, mida jälgib, ja kuidas vastu seista, kui mõõdikut kuritarvitatakse.

## Kuidas seda lugeda

Alustage siit, seejärel lugege [sissejuhatusest](introduction.md), kuidas raamat on korraldatud, või minge otse [sisukorra](table-of-contents.md) juurde. Iga teema seisab omaette: see esitab kõigepealt põhiprintsiibid, annab konkreetsed soovitused, nimetab, kuidas selle käsitletavat mõõdikut mängitakse, ning lõpeb küpsusmudeli, aruteluküsimuste ja viidetega. Raamatu kasutamiseks pole vaja seda kaanest kaaneni lugeda.
