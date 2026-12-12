# 6.1 Paslaugos lygio rodikliai, tikslai ir klaidų biudžetai

## Apžvalga ir motyvacija

**[Svetainių patikimumo inžinerija](https://en.wikipedia.org/wiki/Site_reliability_engineering) (angl. site reliability engineering, SRE)**, disciplina, kurios pradininkė yra Google ir kuri aprašyta knygoje *Site Reliability Engineering*, davė žodyną, kuriuo ši tema remiasi tiesiogiai: **paslaugos lygio rodiklis (SLI)** yra tiesiogiai išmatuotas paslaugos būklės signalas, užklausos delsa, klaidų dažnis, prieinamumas. **Paslaugos lygio tikslas (SLO)** yra tikslinis to rodiklio intervalas, pavyzdžiui, 99,9 % užklausų pavyksta per 200 milisekundžių. O **klaidų biudžetas** yra leidžiamas trūkumas, 0,1 % užklausų, kurioms leidžiama nepavykti, traktuojamas ne kaip defektas, kurį reikia pašalinti, o kaip leidžiamas išteklius, kurį galima sąmoningai panaudoti rizikai prisiimti: pristatyti rizikingą pakeitimą, vykdyti eksperimentą ar tiesiog sutikti, kad tobulas patikimumas nėra nei pasiekiamas, nei, už tam tikros ribos, vertas savo kainos.

Ši paskutinė idėja, klaidų biudžetas kaip leidžiamas išteklius, o ne skaičius, kurį reikia mažinti iki nulio, yra svarbiausia šios temos ir, ko gero, visos šios dalies sąvoka. Ji išsprendžia įtampą, kamuojančią daugelį organizacijų: inžinerija nori pristatyti funkcijas ir prisiimti pagrįstą riziką; operacijos nori maksimalaus stabilumo. Be bendro, kiekybiškai išreikšto klaidų biudžeto tai tampa begalinėmis, politiškai įkrautomis derybomis. Su juo tai tampa paprasta, objektyvia taisykle: leiskite laisvai, kol biudžeto yra, sulėtinkite ir automatiškai teikite pirmenybę stabilumo darbui, kai jis išnaudotas. Tai paverčia filosofinį nesutarimą aritmetiniu.

Didelėms komandoms SLO ir klaidų biudžetai yra tai, kas daro patikimumą išmatuojamą ir deramą, o ne nepasiekiamu, neišsakytu absoliutu, kurio kiekviena komanda tyliai nepasiekia jausdamasi neaiškiai kalta. Įmonių organizacijos naudoja SLO nustatyti aiškius, sutartinius lūkesčius tarp komandų ir su klientais; valdžios organizacijos, eksploatuojančios kritinę viešąją infrastruktūrą, naudoja juos nustatyti ginamus, viešai pagrindžiamus patikimumo tikslus, o ne neįmanomą tobulumo standartą, kurio jokia reali sistema negali išlaikyti.

## Pagrindiniai principai

- **100 % patikimumas yra klaidingas tikslas beveik bet kuriai sistemai.** Jis paprastai nepasiekiamas, o jo siekimas už tam tikros ribos aktyviai iškeičia greitį be jokios prasmingos naudos vartotojui.
- **SLO turėtų atspindėti tai, ką vartotojai iš tikrųjų pastebi ir kuo rūpinasi**, o ne savavališką apvalų skaičių, pasirinktą todėl, kad skamba raminančiai.
- **Klaidų biudžetas paverčia patikimumą leidžiamu ištekliumi**, suteikdamas ir inžinerijai, ir operacijoms bendrą, objektyvią taisyklę, kada pristatyti greitai ir kada sulėtinti.
- **SLI turi būti matuojami iš faktinės vartotojo patirties**, kur tik įmanoma, o ne vien iš vidinės sistemos pačios pranešamos būklės.
- **Klaidų biudžeto išnaudojimas sukelia iš anksto nustatytą, sutartą atsaką**, o ne ad hoc ginčą kiekvieną kartą, kai tai nutinka.

## Rekomendacijos

### Pasirinkite SLI, atspindinčius tikrą vartotojo patirtį

Pasirinkite rodiklius, išmatuotus kuo arčiau faktinės vartotojo patirties: užklausų sėkmės dažnį ir delsą, išmatuotą pakraštyje ar apkrovos balansuotoje, o ne vien vidines paslaugų būklės patikras, kurios gali pranešti „sveika“, kol vartotojai patiria tikras problemas. SLI, matuojantis tai, ko vartotojas niekada iš tikrųjų nepastebi, vidinį komponentą, kuris techniškai veikia, kol bendra užklausa vis tiek nepavyksta, matuoja ne tą dalyką, kad ir kaip lengva būtų jį instrumentuoti.

### Nustatykite SLO tikslą pagal tai, ko vartotojams iš tikrųjų reikia, o ne savavališką apvalų skaičių

Atsispirkite refleksui nustatyti tikslą, tokį kaip „99,99 % veikimo laiko“, vien todėl, kad jis skamba įspūdingai griežtai. Vietoj to ištirkite, kokį patikimumo lygį vartotojai tikrai pastebi ir kuo rūpinasi, remdamiesi istoriniais incidentų duomenimis, vartotojų tyrimais ir įrodyta kiekvieno papildomo patikimumo prieaugio pasiekimo kaina, nes perėjimas nuo 99,9 % iki 99,99 % dažnai kainuoja gerokai daugiau inžinerinių pastangų nei perėjimas nuo 99 % iki 99,9 % kainavo, mažėjančiai ir galiausiai nereikšmingai vartotojo pastebimai naudai.

### Traktuokite klaidų biudžetą kaip leidžiamą išteklių su iš anksto nustatytu atsaku į išnaudojimą

Apskaičiuokite klaidų biudžetą tiesiogiai iš SLO (99,9 % prieinamumo tikslas per 30 dienų leidžia apytiksliai 43 minutes leidžiamos prastovos) ir sekite jo išleidimą nuolat. Susitarkite iš anksto, prieš bet kokį konkretų incidentą, kas vyksta, kai biudžetas išnaudojamas: įprasta, veiksminga politika yra ta, kad funkcijų darbas sustoja, o komandos prioritetas automatiškai pereina prie patikimumo darbo, kol biudžetas atsistato. Ši iš anksto nustatyta taisyklė pašalina poreikį iš naujo ginčyti kompromisą esant spaudimui per kiekvieną atskirą incidentą.

### Naudokite klaidų biudžetą sąmoningiems, informuotiems rizikos sprendimams

Sveikas, neišleistas klaidų biudžetas nėra kažkas, ką reikia kaupti; tai leidimas prisiimti pagrįstą riziką, pristatyti pakeitimą su padidinta, bet priimtina rizika, vykdyti chaoso inžinerijos eksperimentą (giminingos knygos `software-engineering-guide` chaoso inžinerijos tema tai aprėpia tiesiogiai) ar priimti rizikingesnį architektūros pakeitimą, nes biudžetas egzistuoja būtent tam, kad būtų išleistas sąmoningai, o ne išsaugotas nepaliestas. Klaidų biudžetas, kuris niekada neišleidžiamas, rodo arba pernelyg konservatyvią komandą, arba SLO, nustatytą per laisvai palyginti su faktiškai pasiektu patikimumu, abu verta ištirti.

### Periodiškai peržiūrėkite ir tikslinkite SLO pagal įrodymus, o ne inerciją

Prieš metus nustatytas SLO gali nebeatspindėti dabartinių vartotojų lūkesčių, sistemos architektūros ar verslo prioritetų. Peržiūrėkite SLO reguliariu dažnumu, tikrindami istoriškai pasiektą patikimumą, vartotojų grįžtamąjį ryšį ir tai, ar tikslas vis dar atspindi prasmingą kompromiso tašką, o ne arba lengvai pasiekiamą tikslą, kurį būtų galima sugriežtinti suteikiant daugiau greičio kitur, arba nerealistišką, kurio pasiekimo komanda faktiškai atsisakė.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio formalaus SLO (numanoma „kuo patikimiau“) | Jokių pradinių pastangų | Begalinės, nepagrįstos derybos tarp greičio ir stabilumo; jokios bendros taisyklės |
| Siekiamybinis, labai aukštas SLO (99,99 %+) | Signalizuoja rimtą požiūrį į patikimumą | Dažnai nereikalinga kaina; mažėjanti grąža už to, ką vartotojai iš tikrųjų pastebi |
| Įrodymais pagrįstas, vartotojo patirtimi paremtas SLO | Atspindi tikrą vertę; ginamas ir pasiekiamas | Reikalauja tikrų duomenų ir analizės teisingai nustatyti |
| Klaidų biudžetas su iš anksto nustatytu atsaku į išnaudojimą | Pašalina ad hoc derybas; objektyvus, greitas sprendimų priėmimas | Reikalauja organizacijos pritarimo ir disciplinos iš tikrųjų gerbti iš anksto nustatytą taisyklę |

Pagrindinė įtampa yra **siekiamybė prieš pasiekiamumą**. Aukštas, siekiamybinis SLO atrodo kaip signalas apie rimtą požiūrį į kokybę, bet patikimumo siekimas už to, ką vartotojai iš tikrųjų pastebi, iškeičia tikrą greitį be tikros naudos, o nerealistiškas tikslas, kurio komanda niekada iš tikrųjų nepasiekia, išmoko visus nustoti rimtai žiūrėti į SLO apskritai. Išspręskite įtampą pagrįsdami SLO faktiniais įrodymais, ką vartotojai pastebi, ką sistema istoriškai pasiekė, kiek kainuoja kiekvienas papildomas prieaugis, o ne siekiamybe ar noru atrodyti griežtai rezultatų lentelėje.

## Klausimai aptarti su komanda

1. **Ar mūsų dabartinis SLO pagrįstas įrodymais apie tai, ką vartotojai iš tikrųjų pastebi, ar jis nustatytas siekiamybiškai, nes aukštas skaičius atrodė deramai rimtas?** Atsekite savo dabartinio tikslo kilmę, jei galite, ir sąžiningai įvertinkite, ar jis atspindi tikrus vartotojų tyrimus, ar vien inžinerinę intuiciją.

2. **Ar turime iš anksto nustatytą, sutartą atsaką į klaidų biudžeto išnaudojimą, ar kompromisas ginčijamas iš naujo kiekvieną kartą, kai tai nutinka?** Jei sąžiningas atsakymas yra pastarasis, tą spragą verta uždaryti prieš kitam incidentui priverčiant ginčą esant spaudimui.

3. **Ar mūsų klaidų biudžetas kada nors iš tikrųjų išleidžiamas sąmoningai, apskaičiuotos rizikos pakeitimui ar eksperimentui, ar jis tik atsitiktinai sunaudojamas incidentų?** Biudžetas, kuris niekada nesąmoningai neišleidžiamas, gali rodyti pernelyg atsargią komandą, praleidžiančią teisėtas galimybes, kurioms biudžetas egzistuoja.

4. **Ar mūsų SLI matuojami iš tikros vartotojo patirties, ar iš vidinės sistemos būklės, kuri gali neatspindėti to, ką vartotojai iš tikrųjų patiria?** Patikrinkite savo dabartinį instrumentavimą pagal šį konkretų skirtumą; tai dažna spraga net kitaip brandžiose patikimumo programose.

5. **Kada paskutinį kartą peržiūrėjome savo SLO pagal dabartinius įrodymus ir ar kas nors pasikeitė, vartotojų lūkesčiai, sistemos architektūra, verslo prioritetai, kas pateisintų jo peržiūrą?** Jei neprisimenate neseniai vykusios peržiūros, pati ta nebuvimas verta aptarimo.

6. **Kiek mums kainuotų, inžinerinėmis pastangomis, pakelti dabartinį SLO dar vienu patikimumo „devynetu“ ir ar ta kaina būtų pateisinta kokia nors tikra vartotojo nauda?** Šis konkretus sąnaudų ir naudos įrėminimas padeda pagrįsti siekiamybės ir pasiekiamumo įtampą tikrais skaičiais, o ne abstrakčia nuostata.

## Sektorių perspektyva

**Startuolis.** Formalūs SLO dažnai nereikalingi labai anksti, kai komanda gali reaguoti į patikimumo problemas tiesiogiai ir neformaliai. Priimkite bent apytikslį, neformalų SLO, kai turite tikrų mokančių klientų, priklausančių nuo veikimo laiko, nes aiškaus tikslo disciplina, net ir laisvai sekamo, padeda teikti pirmenybę patikimumo darbui prieš funkcijų spaudimą anksčiau, nei daugelis jaunų bendrovių pagalvoja.

**Maža įmonė.** Dauguma šiuolaikinių priegloboje ir stebimumo platformų praneša pagrindinius veikimo laiko ir delsos duomenis su minimaliu nustatymu; naudokite tai paprastam, pasiekiamam SLO nustatyti, o ne siekiamybiniam, kurio negalite realiai sekti ar pagal kurį veikti su ribotu operaciniu pajėgumu.

**Didelė įmonė.** SLO tokiu mastu dažnai remia sutartinius paslaugų lygio susitarimus su realiomis finansinėmis pasekmėmis, todėl įrodymais pagrįstas tikslų nustatymas ir disciplinuotas klaidų biudžeto valdymas ypač svarbūs. Investuokite į tikrus vartotojo patirtimi pagrįstus SLI, o ne patogias vidines būklės patikras, ir formaliai, su vadovybės pritarimu, nustatykite iš anksto nustatytą atsako į išnaudojimą politiką prieš jai prireikiant esant spaudimui.

**Valdžios sektorius.** Viešojo sektoriaus patikimumo tikslai kritinei infrastruktūrai kartais turi teisinį ar reguliacinį svorį, o nerealistiškas, nepasiektas tikslas, atrastas per auditą ar viešą incidentą, gerokai pakenkia institucijos patikimumui. Nustatykite tikslus pagal tikrą, dokumentuotą vartotojų ir misijos poreikį ir būkite viešai skaidrūs dėl sąmoningo kompromiso, kurį atspindi klaidų biudžetas, o ne numanykite nepasiekiamą tobulumo standartą.

## Pavyzdžiai

**Didelė įmonė.** Debesų saugyklos bendrovė metų metus siekė „maksimalaus veikimo laiko“ be formalaus SLO, o tai vedė prie lėtinės, neišspręstos įtampos tarp produkto komandos (norinčios greitai pristatyti funkcijas) ir infrastruktūros komandos (norinčios maksimalios atsargos), iš naujo ginčijamos kiekviename leidimų planavimo susitikime. Priėmus formalų 99,95 % prieinamumo SLO su aiškiu klaidų biudžetu ir iš anksto nustatyta politika, funkcijų darbas automatiškai sustoja, kai biudžetas išnaudojamas, pasikartojančios derybos buvo išspręstos visiškai: abi komandos matė tą patį skaičių ir sutarė dėl tos pačios taisyklės, o bendrovė pranešė apie išmatuojamą pristatytų funkcijų padidėjimą sveiko biudžeto laikotarpiais ir išmatuojamą, sąmoningą sulėtėjimą per du laikotarpius kitais metais, kai biudžetas buvo tikrai išnaudotas, tiksliai taip, kaip numatė politika.

**Valdžios sektorius.** Nacionalinės orų tarnybos viešoji perspėjimų sistema metų metus veikė pagal neformalų lūkestį „visada prieinama“, be dokumentuoto tikslo ir su dideliu, neišspręstu operaciniu stresu budėjimo komandai, bandančiai pasiekti neišsakytą, faktiškai neįmanomą standartą. Naujai priimtas formalus SLO, 99,9 % prieinamumas su aiškiai viešai paaiškinta klaidų biudžeto samprata, suteikė operacijų komandai aiškų, ginamą leidimą planuoti planinio aptarnavimo langus biudžeto ribose, kas anksčiau neišsakyto „visada prieinama“ lūkesčio buvo politiškai sunku padaryti net tada, kai buvo tikrai būtina ilgalaikei sistemos sveikatai. Viešas komunikavimas, tiesiogiai paaiškinantis klaidų biudžeto sampratą, užuot ją slėpus, buvo sutiktas palankiai kaip sąžiningos, brandžios operacinės praktikos ženklas, o ne įsipareigojimo paslaugos kokybei susilpnėjimas.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už formalų SLO ir klaidų biudžetų priėmimą yra kitaip begalinių, politiškai brangių derybų tarp greičio ir stabilumo išsprendimas viena, bendra, objektyvia taisykle. Aukščiau pateiktas debesų saugyklos pavyzdys tai rodo konkrečiai: metų pasikartojanti, neišspręsta įtampa tarp dviejų komandų buvo išspręsta vienu formaliu tikslu ir iš anksto nustatyta politika, atlaisvinant reikšmingą organizacinę energiją, anksčiau eikvotą to paties kompromiso ginčijimui iš naujo.

Bendra nuosavybės kaina apima analizės pastangas teisingai nustatyti įrodymais pagrįstą tikslą ir discipliną gerbti iš anksto nustatytą atsaką į išnaudojimą net spaudžiant vis tiek pristatyti ypač trokštamą funkciją. Ta disciplinos kaina yra reali, bet ji gerokai mažesnė nei nuolatinė neišspręstų, lėtinių derybų, eikvojančių organizacinę energiją kiekviename planavimo cikle neribotą laiką, kaina.

## Antišablonai ir spąstai

- **Siekiamybinio SLO nustatymas be jokių įrodymų:** sukuria nerealistišką tikslą, į kurį komanda nustoja rimtai žiūrėti, arba nereikalingai brangų, vejantį naudą, kurios vartotojai nepastebi.
- **Jokio iš anksto nustatyto atsako į klaidų biudžeto išnaudojimą:** verčia tą patį sunkų kompromiso ginčą esant spaudimui kiekvieną kartą, kai tai nutinka.
- **SLI matavimas iš vidinės sistemos būklės, o ne tikros vartotojo patirties:** gali pranešti „sveika“, kol vartotojai patiria tikras problemas.
- **Niekada sąmoningai neišleidžiant sveiko klaidų biudžeto:** gali rodyti pernelyg didelę atsargą ir praleistą teisėtą galimybę.
- **Tikslo nustatymas vieną kartą ir niekada jo neperžiūrėjimas:** SLO gali pasenti keičiantis vartotojų lūkesčiams, architektūrai ir prioritetams.
- **Klaidų biudžeto politikos traktavimas kaip neprivalomos esant spaudimui:** iš anksto nustatyta taisyklė, nepaisoma kaskart, kai nepatogu, neteikia jokios tikros sprendimų priėmimo vertės.

## Brandos modelis

- **1 lygis, Pradinis:** Patikimumo tikslai numanomi ar siekiamybiniai, be apibrėžto formalaus SLO, SLI ar klaidų biudžeto.
- **2 lygis, Plėtojimas:** Kai kurios paslaugos turi neformalų SLO, bet SLI gali neatspindėti tikros vartotojo patirties, o iš anksto nustatytos išnaudojimo politikos nėra.
- **3 lygis, Standartizavimas:** Įrodymais pagrįsti SLO su tikrais vartotojo patirties SLI ir iš anksto nustatyta klaidų biudžeto išnaudojimo politika nuosekliai nustatyti visoms kritinėms paslaugoms.
- **4 lygis, Valdymas:** Klaidų biudžetai aktyviai ir sąmoningai išleidžiami apskaičiuotai rizikai, o SLO peržiūrimi ir tikslinami reguliariu, įrodymais pagrįstu dažnumu.
- **5 lygis, Orkestravimas:** SLO ir klaidų biudžetai integruoti visoje organizacijoje kaip bendras, objektyvus mechanizmas greičiui ir stabilumui subalansuoti, ir organizacija gali nurodyti konkrečius sprendimus, kuriuos sistema įgalino, o nepagrįstos derybos nebūtų taip veiksmingai išsprendusios.

## Idėjos diskusijai

1. Ar mūsų dabartinis SLO pagrįstas įrodymais, ar siekiamybe?
2. Ar turime iš anksto nustatytą atsaką į klaidų biudžeto išnaudojimą, kurį tikrai gerbtume esant spaudimui?
3. Kada paskutinį kartą sąmoningai išleidome sveiką klaidų biudžetą apskaičiuotai rizikai?
4. Ar mūsų SLI matuoja tikrą vartotojo patirtį, ar patogias vidines būklės patikras?
5. Kiek mums kainuotų pakelti savo SLO dar vienu „devynetu“ ir ar ta kaina būtų pateisinta?

## Pagrindinės išvados

- **Paslaugos lygio rodiklis (SLI)** matuoja tikrą vartotojo patirtį; **paslaugos lygio tikslas (SLO)** yra jo įrodymais pagrįstas tikslas; **klaidų biudžetas** yra sąmoningai leidžiamas leistinas trūkumas.
- **100 % patikimumas paprastai yra klaidingas tikslas**; pagrįskite savo SLO tuo, ką vartotojai iš tikrųjų pastebi ir ko iš tikrųjų kainuoja kiekvienas papildomas prieaugis.
- Traktuokite klaidų biudžetą kaip **leidžiamą išteklių su iš anksto nustatytu atsaku į išnaudojimą**, pašalinantį poreikį kiekvieną kartą esant spaudimui iš naujo ginčyti greičio ir stabilumo kompromisą.
- Matuokite SLI iš **tikros vartotojo patirties**, o ne vien patogių vidinių būklės patikrų.
- **Periodiškai peržiūrėkite ir tikslinkite SLO** pagal įrodymus, nes pasenęs tikslas praranda naudingumą keičiantis sistemai ir jos vartotojams.

## Šaltiniai ir papildoma literatūra

- *Site Reliability Engineering: How Google Runs Production Systems*, redaktoriai Betsy Beyer, Chris Jones, Jennifer Petoff ir Niall Richard Murphy (pagrindinis tekstas, apibrėžiantis SLI, SLO ir klaidų biudžetus).
- *The Site Reliability Workbook*, redaktoriai Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara ir Stephen Thorne (praktinės rekomendacijos, kaip įgyvendinti SLO ir klaidų biudžetus).
- *Implementing Service Level Objectives*, autorius Alex Hidalgo (išsamus, į praktikus orientuotas SLO kūrimo ir operacionalizavimo vadovas).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (ryšys tarp patikimumo praktikos ir pristatymo veiklos rezultatų).
