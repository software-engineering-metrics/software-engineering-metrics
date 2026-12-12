# 6.0 Įvadas į 6 dalį: Patikimumo, operacijų ir saugumo metrikos

2 dalis aprėpė, kaip pakeitimas patenka nuo įkėlimo (commit) iki produkcijos; ši dalis aprėpia, kas vyksta, kai jis ten veikia, neribotą laiką, realiomis sąlygomis, kurių komanda negali visiškai kontroliuoti. Patikimumo, operacijų ir saugumo metrikos yra ta vieta, kur programinės įrangos inžinerijos pažadai susitinka su ilgalaike tikrove: ne „ar šis diegimas pavyko“, o „ar ši sistema toliau veikia, naktis po nakties, esant apkrovai, esant atakai ir esant budėjimo grafiko, kuris turi būti tvarus metų metus, o ne tik iki kito incidento, įtampai“.

Šios dalies keturios temos seka sąmoningą liniją. Paslaugos lygio rodikliai ir tikslai (6.1 tema) nustato žodyną ir tikslų nustatymo discipliną, nuo kurios priklauso viskas kita šioje dalyje. Incidentų metrikos (6.2 tema) matuoja, kas vyksta, kai tas tikslas nepasiekiamas. Budėjimo ir pajėgumų metrikos (6.3 tema) matuoja žmogiškąją ir infrastruktūros kainą išlaikyti tikslą pasiektą. Saugumo ir pažeidžiamumų metrikos (6.4 tema) išplečia tą pačią patikimumo discipliną į skirtingą, bet glaudžiai susijusią riziką: ne „ar tai sugrius pati“, o „ar kas nors tyčia privers tai sugriūti“. Visos keturios temos dalijasi šios knygos pagrindine disciplina: įvardykite metriką, įvardykite, kaip ji manipuliuojama, ir suporuokite ją su apsaugine tvora, kuri tai pagauna.

Didelėms komandoms šios dalies metrikos yra ta vieta, kur inžinerijos pažadai tampa sutartiniais ir, valdžios kontekstuose, kartais teisiniais. Įmonių organizacijos rašo paslaugų lygio susitarimus pagal metrikas, kurias pristato 6.1 tema, su realiomis finansinėmis baudomis už jų nepasiekimą; valdžios organizacijos eksploatuoja kritinę viešąją infrastruktūrą, kur patikimumo ar saugumo gedimas turi pasekmių, gerokai peržengiančių vienos bendrovės balansą. Ši dalis tą svorį traktuoja rimtai visur.

## Šios dalies temos

- **6.1 Paslaugos lygio rodikliai, tikslai ir klaidų biudžetai:** Žodynas ir tikslų nustatymo disciplina, kuria remiasi visa svetainių patikimumo inžinerija, ir kaip klaidų biudžetas paverčia patikimumą leidžiamu, valdomu ištekliumi, o ne nepasiekiamu absoliutu.
- **6.2 Incidentų metrikos: aptikimas, reagavimas ir atkūrimas:** Kaip greitai organizacija pastebi gedimą, į jį reaguoja ir jį išsprendžia, ir nekaltinimo disciplina, išlaikanti tą matavimą sąžiningą.
- **6.3 Budėjimo, pajėgumų ir operacinės apkrovos metrikos:** Žmogiškoji ir infrastruktūros kaina išlaikyti patikimumą ir kodėl netvari budėjimo našta galiausiai pati pasirodo kaip patikimumo problema.
- **6.4 Saugumo ir pažeidžiamumų valdymo metrikos:** Tos pačios disciplinuotos, apsauginėmis tvoromis paremtos prieigos išplėtimas saugumo rizikai, nuo pažeidžiamumų aptikimo iki jų šalinimo.

## Kaip šios temos susijusios

6.1 tema nustato pagrindą, ant kurio remiasi kiekviena vėlesnė šios dalies tema: be aiškaus paslaugos lygio tikslo „kaip blogas buvo šis incidentas“ (6.2 tema) ir „ar mūsų budėjimo apkrova tvari“ (6.3 tema) neturi bendro atskaitos taško, pagal kurį matuoti. 6.2 temos incidentų metrikos yra, tikra prasme, klaidų biudžeto išleidimo, kurį pristato 6.1 tema, įrašas; 6.3 tema matuoja žmogiškosios sistemos, atsakingos už tą išleidimą išlaikyti biudžeto ribose, tvarumą; o 6.4 tema taiko tą patį tikslo ir biudžeto mąstymą saugumo padėčiai, kuri, nematuojama, linkusi sulaukti dėmesio tik reaktyviai, po incidento, o ne iniciatyviai.

Ši dalis tiesiogiai jungiasi atgal su 2 dalimi: DORA pakeitimų nesėkmių dažnis ir nepavykusio diegimo atkūrimo laikas (abu aprėpti 2.10 temoje) yra, atitinkamai, šios dalies incidentų metrikų pirmaujantis rodiklis ir pavyzdys. Ji taip pat jungiasi pirmyn su 8 dalimi, kur skydelių ir programos brandos rekomendacijos stipriai remiasi šios dalies klaidų biudžeto modeliu kaip išplėtotu pavyzdžiu, kaip abstraktų tikslą (patikimumą, saugumą) paversti konkrečiu, sekamu, neabsoliučiu tikslu, kurį komanda gali iš tikrųjų valdyti kasdien.
