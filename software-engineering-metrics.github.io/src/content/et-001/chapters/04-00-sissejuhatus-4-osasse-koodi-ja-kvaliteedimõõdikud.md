# 4.0 Sissejuhatus 4. osasse: koodi ja kvaliteedimõõdikud

Osad 2 ja 3 mõõtsid, kuidas töö liigub ja kuidas läheb seda loovatel inimestel. See osa pöördub tehise enda poole: koodi ja selle poole, mida mõõdik võib ja mida ei või selle kvaliteedi kohta öelda. Koodi kvaliteedi mõõdikutel on selle raamatu kõigi mõõdikuperekondade seas pikim ajalugu, tsüklomaatiline keerukus pärineb aastast 1976, ja sama pikk väärkasutuse ajalugu. See osa võtab seda ajalugu tõsiselt: iga teema nimetab tõeliselt kasuliku signaali kõrval selle konkreetse hästi dokumenteeritud viisi, kuidas seda signaali mängitakse, kui sellest saab siht.

Neid kuut teemat ühendav punane niit on, et ükski üksik koodi mõõdik ei püüa kvaliteeti iseenesest ja mitu populaarseimat eksitavad aktiivselt, kui neid eraldi taga ajada. Kõrge testikatvuse protsent võib eksisteerida koos testidega, mis ei kontrolli midagi tähenduslikku. Madal keerukuse skoor võib eksisteerida koos koodiga, mis on tehniliselt lihtne, kuid kontseptuaalselt ebajärjekindel. Selle osa teemad paaritavad igaüks oma põhimõõdiku täiendava kontrolliga, mis tabab selle konkreetse pimeala: keerukus hooldatavuse kontekstiga, katvus mutatsioonitestimisega, muutlikkus kuumade punktide analüüsiga, staatiline analüüs inimliku otsustusega ja tehniline võlg prioriseeritud parandamisega, mitte aina kasvava armastamata mahajäämusega.

Suurte meeskondade jaoks teevad koodi ja kvaliteedimõõdikud võimalikuks hallata koodibaasi, mis on liiga suur, et üks inimene seda peas hoiaks. Viieliikmeline meeskond võib toetuda ühisele vaikimisi teadmisele, millised süsteemiosad on habrad; viiesaja inseneri organisatsioon, mis hõlmab kümneid teenuseid, vajab selle hapruse süstemaatiliseks leidmiseks instrumenteeritud signaale. Sageli aastakümnetes mõõdetavaid koodibaase kandvad ettevõtted ja valitsusorganisatsioonid sõltuvad selle osa mõõdikutest, et prioriseerida, kus piiratud hooldusinvesteering teeb kõige rohkem head.

## Selle osa teemad

- **4.1 Koodi keerukuse mõõdikud:** tsüklomaatiline keerukus ja selle sugulased, mida need tegelikult ennustavad ja nende hästi dokumenteeritud mängimisrisk.
- **4.2 Testikatvus ja testide tõhusus:** miks katvuse protsent üksi ütleb vähem, kui näib, ja kuidas mutatsioonitestimine lünga sulgeb.
- **4.3 Koodi muutlikkus ja kuumade punktide analüüs:** koodibaasi väikese konkreetse osa leidmine, mis vastutab ebaproportsionaalse osa defektide ja hoolduskulu eest.
- **4.4 Staatiline analüüs ja koodilõhnade mõõdikud:** automaatsed koodikvaliteedi signaalid, nende tegelik väärtus ja piirid inimliku otsustuse kõrval.
- **4.5 Tehnilise võla mõõtmine:** nähtamatu mitteametlikult arutatud kohustuse muutmine nähtavaks prioriseeritud hallatavaks portfelliks.
- **4.6 Dokumentatsiooni ja teadmiste mõõdikud:** mõõtmine, kas dokumentatsioon tegelikult aitab, mitte ainult, kas see on olemas.

## Kuidas need teemad omavahel seostuvad

Need kuus teemat ehituvad väikseimast koodiüksusest väljapoole. Teema 4.1 alustab üksiku funktsiooni või meetodi tasandil; teema 4.2 küsib, kas testid tegelikult kontrollivad selle üksuse käitumist; teema 4.3 suumib välja, et leida, millised failid ja moodulid kogu koodibaasis väärivad kõigepealt tähelepanu; teema 4.4 lisab automaatsete tööriistade kihi, mis skannib pidevalt kõike; teema 4.5 muudab kõigi nelja kogunenud leiud hallatud prioriseeritud mahajäämuseks, mitte hajusaks lahendamata mureks; ja teema 4.6 lõpetab osa, mõõtes, kas kõige selle ohutuks hooldamiseks vajalikud teadmised on tegelikult dokumenteeritud ja leitavad.

See osa seostub otse tagasi 2. osa stabiilsusmõõdikutega: muudatuste ebaõnnestumise määr (teema 2.10) on suures osas selle koodikvaliteedi allavoolu tagajärg, mida see osa mõõdab ülesvoolu. See seostub ka edasi 5. osa tootemõõdikutega, sest läbilipsanud defektid (teema 5.1) on sageli jälitatavad täpselt nende keerukuse kuumade punktide ja katvuse lünkadeni, mille toomiseks pinnale see osa on ehitatud enne, kui need üldse tootmisse jõuavad.
