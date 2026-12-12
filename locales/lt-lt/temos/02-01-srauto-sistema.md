# 2.1 Srauto sistema

## Apžvalga ir motyvacija

**Srauto sistema** (angl. Flow Framework) yra valdymo ir struktūrinis modelis, kurį sukūrė Mik Kersten ir paskelbė savo 2018 m. knygoje *Project to Product*. Ji egzistuoja tam, kad atsakytų į klausimą, į kurį grynos konvejerio metrikos atsakyti negali: ne tik kaip greitai ir saugiai kodas juda nuo įsipareigojimo iki gamybos, bet ir kokia vertė apskritai juda konvejeriu bei ar tas mišinys atspindi tikrąją verslo strategiją. Sistema traktuoja programinės įrangos pristatymą kaip **[vertės srautą](https://en.wikipedia.org/wiki/Value_stream)**, visą veiklų seką, paverčiančią idėją verte, kurią gauna klientas, tiesiogiai pasiskolindama iš liesosios gamybos vertės srauto žemėlapių sudarymo tradicijos.

Ši knyga naudoja Srauto sistemą kaip 2 dalies organizuojančią struktūrą. 2.2 tema pristato jos keturis srauto elementus, 2.3 ir 2.4 temos pristato jos penkias srauto metrikas, 2.8 tema atseka tas metrikas iki jų kilmės klasikiniame Lean vertės srauto žemėlapyje, o 2.10 tema aprėpia DORA metrikas kaip siauresnę, į konvejerį orientuotą pamatinę sistemą, kuria ši dalis nebepradeda. Tai sąmoningas pasirinkimas, o ne DORA tyrimų atmetimas. DORA matuoja sistemos pralaidumą ir stabilumą tikru statistiniu griežtumu, bet nieko nesako apie klausimą, kuris verslo vadovui rūpi labiausiai: iš visko, ką inžinerijos organizacija pristatė šį ketvirtį, kiek buvo nauja kliento vertė, o kiek tyliai sunaudota defektams taisyti, rizikai valdyti ar skolai grąžinti. Srauto sistema egzistuoja būtent tam, kad tą mišinį padarytų matomą.

Didelėms komandoms šis skirtumas nėra akademinis. Platformos organizacija, valdanti dešimtis vertės srautų, gali turėti puikius DORA skaičius, greitus, dažnus, stabilius diegimus, kai jos faktinė produkto išvestis tyliai nuslinko link beveik gryno priežiūros darbo, modelio, nematomo skydelyje, matuojančiame tik konvejerio mechaniką. Įmonių ir valdžios organizacijoms, privalančioms pagrįsti inžinerijos investicijas suinteresuotiesiems asmenims, mąstantiems verslo, o ne konvejerio terminais, reikia žodyno, jungiančio pristatymo veiklą su strateginiu ketinimu. Tai ir suteikia ši sistema.

## Pagrindiniai principai

- **Vertės srautas yra matavimo vienetas, o ne komanda ar konvejeris.** Jis driekiasi nuo kliento ar verslo poreikio iki pristatyto rezultato, kirsdamas bet kurias komandų ribas, kurias darbas iš tikrųjų kerta.
- **Srauto elementai padaro „ką“ matomą, o ne tik „kaip greitai“.** 2.2 temos keturios kategorijos, funkcijos, defektai, rizikos ir skola, paverčia numanomą prioritetų sprendimą aiškiu, išmatuojamu.
- **Pajėgumų paskirstymas tarp srauto elementų yra nulinės sumos.** Daugiau pajėgumų, skirtų vienam elemento tipui, reiškia mažiau pajėgumų kitiems; sistema padaro tą kompromisą matomą, o ne palieka jį numanomą.
- **Penkios srauto metrikos atsako į verslo, o ne tik inžinerijos klausimus.** Jos sukurtos pateikti netechniniam suinteresuotajam asmeniui, o ne laikyti inžinerijos komandos viduje.
- **Vertės srauto valdymas turėtų būti nuolatinis, o ne vienkartinis žemėlapio sudarymo pratimas.** Statiniai vertės srauto žemėlapiai pasensta; sistema sukurta instrumentuoti iš įrankių, kuriuos komandos jau naudoja.

## Rekomendacijos

### Sudarykite savo vertės srauto žemėlapį, prieš ką nors instrumentuodami

Prieš priimdami bet kokią srauto metriką, pereikite tikrąjį kelią, kuriuo darbas eina nuo verslo poreikio nustatymo iki kliento vertės gavimo, įvardydami kiekvieną etapą ir kiekvieną komandų perdavimą. Tai klasikinis [vertės srauto žemėlapio sudarymo](https://en.wikipedia.org/wiki/Value_stream_mapping) pratimas, pritaikytas iš liesosios gamybos, ir jo praleidimas yra dažniausia priežastis, kodėl Srauto sistemos diegimas pateikia niekieno nepasitikimus skaičius: metrikos, apskaičiuotos pagal netyrinėtą, neformaliai suprantamą procesą, retai atitinka tai, kas iš tikrųjų vyksta.

### Susiekite srauto metrikas su įrankiais, kuriuos jūsų komandos jau naudoja

Srauto sistema sukurta nuolatiniam, automatizuotam vertės srauto valdymui, o ne periodiniam rankiniam žemėlapio sudarymo pratimui. Integruokite srauto elementų sekimą tiesiai į įrankius, per kuriuos darbas jau teka, Jira, Azure DevOps, GitHub, o ne kurkite lygiagrečią sekimo sistemą, kurią komandos turėtų atnaujinti rankomis. Srauto elemento būsena turėtų atsinaujinti pati, kai juda pagrindinis bilietas ar užklausa, ta pati instrumentavimo, o ne savianalizės disciplina, kurią 1.5 tema rekomenduoja kiekvienai šios knygos metrikai.

### Pateikite srauto pasiskirstymą tiesiogiai verslo suinteresuotiesiems asmenims, o ne tik inžinerijos vadovybei

Didžiausia praleista galimybė su šia sistema yra traktuoti ją kaip vidinį inžinerijos įrankį. Srauto pasiskirstymas, darbo dalis, tenkanti funkcijoms, palyginti su defektais, rizika ir skola (2.3 tema), specialiai sukurtas būti pokalbiu su produkto ir verslo vadovybe, nes jis padaro numanomą prioritetų sprendimą, kiek pajėgumų skirti naujai vertei, o kiek šviesai palaikyti, aiškų ir deryboms atvirą, o ne prielaidą.

### Traktuokite keturis srauto elementus kaip tikrą taksonomiją, o ne formalumą

Reikalaukite, kad kiekvienas darbo vienetas būtų klasifikuojamas į lygiai vieną iš keturių srauto elementų tipų priėmimo metu, o ne atgaline data. Klasifikacija, pritaikyta po fakto arba laisvai pritaikyta, nes „iš esmės tai funkcija“, žlugdo visą taksonomijos vertę, nes visa esmė yra sąžiningas, nuoseklus įrašas, kur pajėgumai iš tikrųjų nuėjo.

### Peržiūrėkite savo vertės srauto žemėlapį, kai organizacija keičiasi, o ne pagal fiksuotą grafiką

Vertės srauto žemėlapis pasensta tą akimirką, kai komandų ribos, įrankiai ar pats produktas reikšmingai pasikeičia, o ne pagal kokį nors savavališką metinį periodiškumą. Traktuokite reorganizaciją, didelę įrankių migraciją ar reikšmingą produkto posūkį kaip paskatą iš naujo pereiti vertės srautą, nes srauto metrika, apskaičiuota pagal pasenusį žemėlapį, tyliai matuoja ne tą dalyką.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Tik konvejerio metrikos (DORA, 2.10 tema) | Paprastos, gerai patvirtintos, pigu instrumentuoti iš esamų CI/CD duomenų | Nieko nesako apie tai, kokia vertė pristatoma |
| Pilnas Srauto sistemos diegimas | Jungia pristatymą su verslo strategija; padaro vertės mišinį matomą ir deryboms atvirą | Reikalauja sąžiningo vertės srauto žemėlapio ir nuoseklios srauto elementų klasifikavimo disciplinos |
| Statinis, vienkartinis vertės srauto žemėlapio sudarymas | Pigu, greita atlikti kaip dirbtuvių pratimą | Greitai pasensta; sukuria momentinį vaizdą, o ne gyvą metriką |
| Nuolatinis, įrankių integruotas vertės srauto valdymas | Gyvi, visada aktualūs duomenys; gerai mastelizuojamas per daugelį vertės srautų | Reikalauja realaus įrankių integravimo darbo iš anksto |

Pagrindinė įtampa yra **verslo įskaitomumas prieš instrumentavimo pastangas**. Konvejerio metrikos pigios, nes konvejeris jau gamina duomenis; vertės srauto metrikoms reikia sąžiningo viso proceso žemėlapio ir drausmingo priėmimo metu atliekamo klasifikavimo įpročio, kurio konvejerio metrikos niekada nereikalavo. Išspręskite įtampą pradėdami nuo vieno vertės srauto, o ne visos organizacijos iškart, tinkamai jį sudarydami žemėlapyje ir tik tada integruodami srauto elementų sekimą į esamus įrankius, o ne bandydami didelio sprogimo diegimą visose komandose vienu metu.

## Klausimai aptarti su komanda

1. **Ar galėtume dabar nubraižyti tikslų savo svarbiausio produkto vertės srauto žemėlapį, ar spėliotume kelis perdavimus?** Dauguma organizacijų niekada nėra iš tikrųjų perėjusios šio kelio nuo pradžios iki galo. Sąžiningai pabandykite pratimą ir pažymėkite kiekvieną vietą, kur grupė nesutaria dėl to, kas iš tikrųjų vyksta, nes tas nesutarimas pats yra diagnostinis.

2. **Jei viską, ką mūsų komanda pristatė praėjusį ketvirtį, suklasifikuotume į funkcijas, defektus, riziką ir skolą, ar rezultatas nustebintų mūsų produkto vadovybę?** Dauguma komandų niekada nėra aiškiai atlikusios šio padalijimo, ir atsakymas dažnai atskleidžia priežiūros naštą ar skolos problemą, anksčiau nematomą paprastame „pristatytų istorijos taškų“ skaičiuje.

3. **Ar turime tikrą, įrankiais integruotą būdą sekti srauto elementus, ar tam kas nors turėtų rankiniu būdu klasifikuoti ir iš naujo klasifikuoti darbą?** Rankinė sistema greitai nyksta esant realiai darbo apkrovai; įrankiais integruota ne. Sąžiningai įvertinkite, kurią iš tikrųjų esate pasiruošę išlaikyti.

4. **Kada paskutinį kartą pasikeitė mūsų vertės srauto žemėlapis ir ar atnaujinome savo metrikas, kad tai atspindėtų?** Reorganizacijos ir įrankių migracijos tyliai paverčia vertės srauto žemėlapį negaliojančiu, ir nedaug organizacijų prisimena jį peržiūrėti, kai tai nutinka.

5. **Ar mūsų srauto metrikos kada nors pateikiamos tiesiogiai verslo ar produkto suinteresuotiesiems asmenims, ar jos lieka inžinerijos viduje?** Didžiausias sistemos pranašumas prieš vien konvejerio metrikas yra būtent šis pokalbis, o jo praleidimas atsisako didžiosios sistemos vertės dalies.

6. **Ko reikėtų, kad kas nors galėtų apeiti mūsų srauto elementų klasifikavimą nedarydamas nieko nesąžininga popieriuje?** Pereikite, kaip komanda, spaudžiama pristatymo, galėtų tyliai pervadinti skolos ar rizikos darbą funkcijomis, kad atrodytų produktyvesnė, ir aptarkite, ar šiuo metu tai pastebėtumėte.

## Sektorių perspektyva

**Startuolis.** Pilnas vertės srauto žemėlapis paprastai yra perteklinis penkių žmonių komandai, kur visi jau žino visą procesą mintinai. Naudingas įprotis tokiu mastu yra tiesiog garsiai įvardyti keturis srauto elementų tipus planavimo pokalbiuose, kad skolos ir rizikos darbas tyliai nedingtų iš akių, kai tik artėja funkcijos terminas.

**Maža įmonė.** Priimkite srauto elementų klasifikavimą bet kuriame lengvame sekimo įrankyje, kurį jau naudojate, pažymėtame stulpelyje ar pasirinktiniame lauke, o ne specializuotame vertės srauto valdymo produkte. Nuoseklaus klasifikavimo disciplina yra daug svarbesnė nei už jos esančių įrankių sudėtingumas.

**Didelė įmonė.** Čia sistema užsidirba savo duoną, nes didelė organizacija, valdanti dešimtis vertės srautų per daugelį produktų linijų, neturi kito patikimo būdo vienoje vietoje pamatyti, kaip inžinerijos pajėgumai iš tikrųjų paskirstomi tarp funkcijų, defektų, rizikos ir skolos. Investuokite į įrankių integravimą; rankinė alternatyva neišgyvena susidūrimo su tikru mastu.

**Valdžios sektorius.** Srauto pasiskirstymas suteikia viešojo sektoriaus inžinerijos organizacijai ginamą, verslui įskaitomą atsakymą į „kodėl neišleidžiama daugiau naujos funkcionalumo“, kai sąžiningas atsakymas yra augančios pajėgumų dalies skyrimas saugumo taisymui ar senai skolai. Šio kompromiso padarymas matomu ir aiškiu, o ne spaudimo tylus sugėrimas, dažnai yra vienas naudingiausių dalykų, kuriuos ši sistema siūlo valdžios technologijų vadovui.

## Pavyzdžiai

**Didelė įmonė.** Didelio draudimo vežėjo žalų platformos organizacija manė, kad pirmiausia pristato naujas funkcijas, remdamasi savo sprinto greičio ataskaitomis. Pirmasis vertės srauto žemėlapio sudarymo ir srauto elementų klasifikavimo pratimas atskleidė, kad skolos ir rizikos darbas, didžioji jo dalis nedokumentuota techninė skola iš dešimtmečio senumo pagrindinės sistemos, iš tikrųjų sunaudojo beveik pusę visų inžinerijos pajėgumų, faktas, kurio nė viena ankstesnė ataskaita neatskleidė, nes tas darbas visada buvo sulietas į bendras „inžinerijos užduotis“. Šio padalijimo pateikimas vykdomajam komitetui pirmą kartą platformos istorijoje užtikrino specialų skolos mažinimo biudžetą, o ne skolos darbas toliau tyliai konkuruotų su kiekviena funkcijos užklausa.

**Valdžios sektorius.** Nacionalinės mokesčių institucijos skaitmeninių paslaugų padalinys panaudojo vertės srauto žemėlapio sudarymą diagnozuoti, kodėl pagrindinė piliečiams skirta funkcija buvo „vykdoma“ daugiau nei metus, nepaisant nuolatinio sprintų užbaigimo. Žemėlapis atskleidė, kad vertės srautas iš tikrųjų apima penkias atskiras komandas su trimis perdavimais, kurių organizacijos struktūra neatspindėjo, o srauto elementų klasifikavimas parodė, kad faktinis funkcijos inžinerinis laikas buvo maža viso srauto laiko dalis, likusią sunaudojo komandų perdavimo vėlavimai, kurių nė vienos komandos metrikos negalėjo matyti. Padalinys pertvarkė tos konkrečios produktų linijos struktūrą pagal vertės srautą, o ne organizacinę schemą, ir per du ketvirčius gerokai sumažino srauto laiką.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už Srauto sistemos priėmimą yra ginamas, verslui įskaitomas atsakymas į klausimą, į kurį konvejerio metrikos atsakyti negali: ar inžinerijos pajėgumai paskirstomi taip, kaip vadovybė mano. Aukščiau pateiktas draudimo pavyzdys, atskleidęs beveik pusę pajėgumų, einančių anksčiau nematomam skolos darbui, yra dažnas modelis, kai organizacija iš tikrųjų sąžiningai klasifikuoja savo darbą, ir tas matomumas reguliariai atrakina investicijas, kurių neabejotinai nebūtų atrakinusi miglota užklausa „mums reikia daugiau laiko techninei skolai“.

Bendra nuosavybės kaina susitelkusi dviejose vietose: pradiniame vertės srauto žemėlapio sudarymo pratime, kuriam sąžiningai atlikti reikia realaus fasilitavimo laiko, ir įrankių integravime, reikalingame srauto elementų duomenims aktualius išlaikyti be rankinės priežiūros. Abi kainos yra vienkartinės arba mažai priežiūros reikalaujančios, kai padarytos gerai, todėl sistemą išlaikyti gerokai pigiau nei ją priimti.

## Antišablonai ir spąstai

- **Vertės srauto žemėlapio sudarymo traktavimas kaip vienkartinių dirbtuvių, niekada neperžiūrimų:** žemėlapis pasensta tą akimirką, kai organizacija keičiasi, o metrika, apskaičiuota pagal pasenusį žemėlapį, matuoja ne tą dalyką.
- **Lygiagrečios, rankiniu būdu prižiūrimos srauto elementų sekimo sistemos kūrimas:** greitai nyksta esant realiai darbo apkrovai; vietoj to integruokite į esamus įrankius.
- **Srauto elementų klasifikavimas atgaline data, o ne priėmimo metu:** manipuliavimo vektorius, esantis šios temos širdyje. Spaudžiama pristatymo, komanda gali tyliai pervadinti skolos ar rizikos darbą funkcijomis po fakto, kad atrodytų produktyvesnė suinteresuotiesiems asmenims, matantiems tik srauto pasiskirstymo diagramą, niekam niekada nepriėmus aiškaus, matomo sprendimo tai daryti. Apsauginė tvora yra reikalauti klasifikavimo priėmimo metu, prieš žinant rezultatą, ir periodiškai audituoti suklasifikuotų elementų pavyzdį pagal tai, ką pagrindinis pakeitimas iš tikrųjų padarė, ta pati audito disciplina, kurios 1.2 tema prašo su kiekviena šios knygos metrika.
- **Srauto metrikų laikymas tik inžinerijos viduje:** atsisako pagrindinio sistemos pranašumo, bendro žodyno su verslo suinteresuotaisiais asmenimis.
- **Organizacinės schemos žemėlapio sudarymas vietoj tikro vertės srauto:** paslepia tarpkomandinius perdavimus, kurie dažnai yra didžiausias vėlavimo šaltinis.
- **Sistemos priėmimas visoje organizacijoje, prieš patvirtinant ją viename vertės sraute:** rizikuoja didele investicija į metrikas, kuriomis niekas nepasitiki, nes pagrindinis žemėlapis niekada nebuvo patvirtintas kaip tikslus.

## Brandos modelis

- **1 lygis, Pradinis:** Vertės srauto žemėlapio nėra; darbas sekamas kaip bendri bilietai be srauto elementų klasifikavimo.
- **2 lygis, Plėtojimas:** Vienas vertės srautas nubraižytas, o srauto elementai klasifikuojami neformaliai, bet sekimas rankinis ir taikomas nenuosekliai.
- **3 lygis, Standartizavimas:** Srauto elementų klasifikavimas integruotas į esamus įrankius ir taikomas nuosekliai priėmimo metu didžiuosiuose vertės sraute.
- **4 lygis, Valdymas:** Srauto pasiskirstymas reguliariai peržiūrimas su verslo suinteresuotaisiais asmenimis, o vertės srauto žemėlapiai aktyviai atnaujinami, organizacijai keičiantis.
- **5 lygis, Orkestravimas:** Organizacija sąmoningai paskirsto inžinerijos investicijas tarp vertės srautų naudodama srauto duomenis ir gali nurodyti konkrečius strateginius sprendimus, skolos mažinimo biudžetą, komandos pertvarkymą, priimtus, nes sistema padarė anksčiau nematomą kompromisą matomą.

## Idėjos diskusijai

1. Ar šiandien galėtume nubraižyti tikslų savo pagrindinio produkto vertės srauto žemėlapį, nespėliodami?
2. Kokią praėjusio ketvirčio pajėgumų dalį sąžiningas srauto elementų klasifikavimas atskleistų nuėjus skolai ir rizikai, palyginti su funkcijomis?
3. Ar mūsų srauto metrikos šiuo metu pasiekia verslo suinteresuotuosius asmenis, ar lieka inžinerijos viduje?
4. Koks yra didžiausias mūsų vertės srauto tarpkomandinis perdavimas, kurio mūsų organizacinė schema neatspindi?

## Pagrindinės išvados

- **Srauto sistema**, iš Miko Kerseno *Project to Product*, matuoja, kokia vertė juda pristatymo konvejeriu, o ne tik kaip greitai veikia pats konvejeris.
- **Vertės srautas**, o ne komanda ar konvejeris, yra sistemos matavimo vienetas, ir sąžiningas jo žemėlapio sudarymas ateina prieš ką nors instrumentuojant.
- **Srauto elementų klasifikavimas priėmimo metu, o ne po fakto**, yra apsauginė tvora nuo šios temos pagrindinio manipuliavimo vektoriaus: tyliai pervadinti skolos ar rizikos darbą funkcijomis, kad atrodytų produktyvesnė.
- **Susiekite srauto metrikas su esamais įrankiais**, Jira, Azure DevOps, GitHub, o ne lygiagrečia rankine sekimo sistema, kuri neišgyvens realios darbo apkrovos.
- Pateikite srauto duomenis **tiesiogiai verslo suinteresuotiesiems asmenims**; tas pokalbis, o ne vidinis inžinerijos skydelis, yra pagrindinis sistemos pranašumas prieš vien konvejerio metrikas.

## Šaltiniai ir papildoma literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
