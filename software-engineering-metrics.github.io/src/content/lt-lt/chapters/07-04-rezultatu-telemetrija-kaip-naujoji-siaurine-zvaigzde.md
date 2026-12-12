# 7.4 Rezultatų telemetrija kaip naujoji šiaurinė žvaigždė

## Apžvalga ir motyvacija

Ši tema užbaigia 7 dalį ir, tikra prasme, užbaigia argumentą, kurį visa ši knyga kūrė nuo 1.3 temos, vienu tiesioginiu teiginiu: generatyvus dirbtinis intelektas padaro neapdorotą išvestį pigią, todėl **rezultatų [telemetrija](https://en.wikipedia.org/wiki/Telemetry)**, nuolatinis, instrumentuotas tikrų rezultatų, o ne aktyvumo ar išvesties, matavimas, nustoja būti viena gera praktika iš kelių ir tampa organizuojamuoju principu, aplink kurį turi būti kuriama metrikų programa. Tai nėra nauja idėja, pristatoma čia pirmą kartą. Tai idėja, kurią 1.3 tema pristatė šios knygos pradžios dalyje, dabar pateikta kaip būtinas, o ne tik pageidautinas, atsakas į technologijų poslinkį, kuris padarė kiekvieną alternatyvą pavojingesnę nei anksčiau.

Logika tiesioginė. Prieš generatyvų dirbtinį intelektą išvesties apimtis buvo netobulas, bet ne bevertis pastangų ir, laisvai, vertės pakaitalas; komanda, pristačiusi daugiau funkcijų, bent jau nuveikė daugiau darbo, net jei tas darbas ne visada buvo tinkamas darbas. Generatyvus dirbtinis intelektas nutraukia net tą laisvą ryšį: išvesties apimtis nebeindikuoja pastangų patikimai, nes įrankis gali ją sugeneruoti per sekundes, ir ji tikrai nerodo vertės, nes 7.3 tema parodė, kad išpūsta išvestis gali sugyventi su blogėjančia kokybe. Metrikos, kurios šį poslinkį išgyvena nepaliestos, yra būtent tos, link kurių ši knyga skatino kurti nuo pat pirmųjų temų: ištrūkusių defektų dažnis (5.1 tema), funkcijų priėmimas (5.2 tema), klientų ir verslo rezultatai (5.3 tema), patikimumas (6 dalis) ir kūrėjų gerovė (3 dalis). Nė viena iš jų nepriklauso nuo to, kaip buvo sukurtas pagrindinis kodas; visos matuoja, kas iš tikrųjų įvyko dėl to.

Didelėms komandoms šios temos argumentas turi tiesiogines, praktines pasekmes tam, kaip metrikų programa turėtų būti kuriama ir perkuriama ateityje. Įmonių organizacijos, perprojektuojančios savo inžinerijos skydelius atsižvelgdamos į dirbtinio intelekto diegimą, turėtų investicijas konkrečiai nukreipti link šioje temoje aprašytos rezultatų telemetrijos infrastruktūros; valdžios organizacijos, vertindamos ir dirbtinio intelekto įrankius, ir platesnes technologijų programas, į kurias jie įterpti, turėtų taikyti abiem tą patį rezultatų telemetrijos standartą, kurį ši tema rekomenduoja kaip bazinį bet kokiam patikimam, ateičiai atspariam vertinimui.

## Pagrindiniai principai

- **Rezultatų telemetrija tampa būtina, o ne tik pageidautina, kai išvestis pigi.** Tai 1.3 temos pagrindinis principas, dabar skubus, o ne siekiamybinis.
- **Metrikos, kurios išgyvena šį poslinkį, yra tos, link kurių ši knyga kūrė visur**: ištrūkę defektai, priėmimas, verslo rezultatai, patikimumas ir gerovė.
- **Metrikų programa, kuriama pirmiausia aplink išvesties metrikas, dabar yra našta, o ne tik neoptimalus pasirinkimas.** Išvesties metrikas galima pigiai ir greitai išpūsti dideliu mastu.
- **Rezultatų telemetrija reikalauja tikros investicijos**, instrumentavimo, kantrybės lėtesniam signalui ir organizacinės disciplinos atsispirti trauka link greitesnių, pigesnių, bet dabar nepatikimų išvesties metrikų.
- **Šis principas pergyvena bet kokį konkretų dirbtinio intelekto įrankį ar tiekėją.** Tai ilgalaikis atsakas į ilgalaikį išvesties prasmės poslinkį, o ne laikinas koregavimas praeinančiai tendencijai.

## Rekomendacijos

### Audituokite savo metrikų investicijų santykį: rezultatų telemetrija prieš išvesties sekimą

Apytiksliai apskaičiuokite, kokia dalis jūsų dabartinės metrikų infrastruktūros, instrumentavimo pastangų, skydelio vietos, peržiūros susitikimų laiko skiriama rezultatų metrikoms (5 dalis, 6 dalis, kūrėjų gerovė iš 3 dalies), o kokia išvesties ir aktyvumo metrikoms (diegimų skaičius, įkėlimų apimtis, sujungimo užklausų pralaidumas). Jei dominuoja išvesties sekimas, pats tas santykis dabar yra našta, atsižvelgiant į šios temos argumentą, o jo perbalansavimas yra vienas didžiausią svertą turintis pokytis, kurį rekomenduoja ši tema.

### Investuokite į rezultatų telemetrijos infrastruktūrą sąmoningai, kaip į pirmos klasės inžinerijos investiciją

Rezultatų matavimas, funkcijų priėmimo sekimas, verslo rezultatų koreliacija (5.3 tema), patikimumo instrumentavimas (6 dalis) reikalauja tikros, nuolatinės inžinerijos investicijos, kurią daug organizacijų istoriškai nepakankamai finansavo palyginti su gana pigiomis ir lengvomis išvesties metrikomis, dominuojančiomis daugelyje šiandienos skydelių. Traktuokite šią infrastruktūros investiciją tokiu pat rimtumu, kokį ši knyga taiko bet kuriam kitam reikšmingam inžinerijos gebėjimui, o ne kaip antraeilį rūpestį už pačios dirbtinio intelekto įrankių investicijos.

### Priimkite ir komunikuokite, kad rezultatų telemetrija yra lėtesnė, ir įkomponuokite kantrybę tam į savo organizacijos lūkesčius

Rezultatų metrikos, beveik pagal savo prigimtį, yra labiau vėluojančios ir triukšmingesnės nei išvesties metrikos (1.3 temos pirmaujančių ir vėluojančių rodiklių skirtumas, 1.6 temos statistinis atsargumas). Organizacijai, įpratusiai prie greito, malonaus grįžtamojo ryšio stebint kylantį išvesties skaičių, reikia sukurti tikrą kantrybę lėtesniam, sąžiningesniam signalui, kurį teikia rezultatų telemetrija, o vadovybė turi aktyviai komunikuoti ir demonstruoti tą kantrybę, o ne refleksyviai griebtis greitesnės, dabar nepatikimos alternatyvos esant spaudimui parodyti greitus rezultatus.

### Naudokite šį poslinkį kaip progą atsisakyti tikrai pasenusių išvesties metrikų, o ne tik pridėti rezultatų metrikas greta

Laikydamiesi 1.1 temos disciplinos atsisakyti metrikų, kurios nebeužsitarnauja savo vietos, panaudokite šią akimirką kaip sąmoningą progą pašalinti išvesties ir aktyvumo metrikas, kurias šis poslinkis konkrečiai nuvertino, o ne tiesiog pridėti rezultatų metrikas ant nepakeisto esamo skydelio. Skydelis, kuris išlaiko kiekvieną seną išvesties metriką, kartu prisegdamas naujas rezultatų metrikas, išsipučia, o ne tikrai pagerėja.

### Traktuokite rezultatų telemetrijos investiciją kaip ilgalaikę, nepriklausomą nuo bet kokio konkretaus dirbtinio intelekto įrankio ar tiekėjo santykių

Kurkite rezultatų telemetrijos infrastruktūrą kaip nuolatinį organizacinį gebėjimą, o ne kaip reakciją, būdingą bet kuriam dirbtinio intelekto įrankiui, kurį jūsų organizacija atsitiktinai naudoja šiais metais. Šis principas ir infrastruktūra, kurios jis reikalauja, pergyvens bet kokį konkretų tiekėjo santykį ar įrankių kartą, o jos kūrimas kaip ilgalaikio gebėjimo saugo jūsų metrikų programą nuo kito technologijų poslinkio taip pat, kaip nuo dabartinio.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Išvesties metrikų dominuojamas skydelis | Greitas, pigus grįžtamasis ryšys; pažįstamas daugumai organizacijų | Dabar aktyviai nepatikimas dėl generatyvaus dirbtinio intelekto poveikio išvesties kainai |
| Rezultatų telemetrijos dominuojamas skydelis | Atsparus šiam poslinkiui; matuoja tai, kas iš tikrųjų svarbu | Lėtesnis, triukšmingesnis signalas; reikalauja tikros instrumentavimo investicijos |
| Rezultatų metrikų pridėjimas greta nepakeistų išvesties metrikų | Laipsniškas, mažiau sutrikdantis | Sukuria skydelio išpūtimą, o ne tikrą pagerėjimą |
| Pilnas, sąmoningas perbalansavimas link rezultatų telemetrijos | Sprendžia poslinkį tiesiogiai ir visiškai | Reikalauja reikšmingiausio organizacinio ir investicinio pokyčio |

Pagrindinė įtampa, tikra prasme, yra ta pati, kuria ši knyga prasidėjo 1.3 temoje, dabar paaštrinta iki skubiausios formos: **greitas, pažįstamas grįžtamasis ryšys prieš lėtesnį, sąžiningą signalą**. Išvesties metrikas visada buvo lengviau ir greičiau sukurti; šios temos argumentas yra tas, kad generatyvus dirbtinis intelektas perkėlė tą kompromisą iš tiesiog neoptimalaus į aktyviai pavojingą. Išspręskite įtampą taip, kaip ši knyga rekomendavo nuo pat pirmosios temos: lemiamai svertinkite rezultatų naudai, priimkite lėtesnį grįžtamąjį ryšį, kuris ateina su tikros vertės matavimu, ir traktuokite to lėtesnio grįžtamojo ryšio nepatogumą kaip sąžiningą kainą už kažko tikro, o ne tik patogaus, matavimą.

## Klausimai aptarti su komanda

1. **Kokia dalis mūsų dabartinės metrikų infrastruktūros ir skydelio dėmesio skiriama rezultatų metrikoms, o kokia išvesties ir aktyvumo metrikoms?** Apskaičiuokite šį santykį sąžiningai; dauguma organizacijų, vertinamos pirmą kartą, randa jį labiau svertą išvesties link, nei būtų spėjusios.

2. **Kokios konkrečios rezultatų telemetrijos infrastruktūros investicijos atidėliojome greitesnio, pigesnio išvesties sekimo naudai?** Įvardykite konkretų pavyzdį, funkcijų priėmimo instrumentavimą, verslo rezultatų koreliacijos įrankius, ir aptarkite, ko reikėtų juos iš tikrųjų sukurti.

3. **Ar mūsų organizacija sukūrė tikrą kantrybę lėtesniam rezultatų telemetrijos grįžtamajam ryšiui, ar spaudimas greitiems rezultatams vis traukia mus atgal link greitesnių, bet dabar nepatikimų išvesties metrikų?** Būkite sąžiningi dėl šio modelio savo pačių neseniai atliktose ataskaitose ir peržiūros susitikimuose.

4. **Kuri išvesties ar aktyvumo metrika mūsų dabartiniame skydelyje yra tikra kandidatė atsisakymui, dabar, kai šios temos argumentas jai taikomas konkrečiai?** Nustatykite bent vieną ir aptarkite, kas turėtų ją pakeisti, o ne tiesiog palikti spragą.

5. **Jei mūsų dirbtinio intelekto įrankių tiekėjas ar dabartinė dirbtinio intelekto kodavimo asistentų karta kitais metais dramatiškai pasikeistų, ar mūsų metrikų programa vis dar išliktų?** Tai patikrina, ar jūsų rezultatų telemetrijos investicija tikrai ilgalaikė, sukurta kaip nuolatinis gebėjimas, ar tik reakcija, būdinga jūsų dabartinei įrankių situacijai.

6. **Kaip atrodytų, jei mūsų organizacija visiškai įsipareigotų šios temos argumentui, lemiamai perbalansuodama savo metrikų investicijas link rezultatų, o ne laipsniškai?** Nubraižykite tai konkrečiai, o ne palikite abstrakčiai; spraga tarp dabartinės būklės ir šios vizijos yra jūsų organizacijos faktinis kelio žemėlapis atsakui į šį poslinkį.

## Sektorių perspektyva

**Startuolis.** Rezultatų telemetrijos kūrimas anksti, prieš tai, kai išvesties metrikos spėjo tapti giliai įsišaknijusiu organizaciniu įpročiu, yra tikrai lengvesnis nei jos pritaikymas vėliau. Jauna bendrovė, priimanti dirbtinio intelekto kodavimo pagalbą nuo pat pradžių, turi tikrą galimybę sukurti savo metrikų programą pirmiausia rezultatams, o ne turėti išardyti esamą išvesties metrikų dominuojamą kultūrą.

**Maža įmonė.** Sutelkite rezultatų telemetrijos investicijas į vieną rezultatų metriką, kuri tiesiausiai atspindi išlikimą ir augimą (5.3 tema), o ne bandykite visapusišką instrumentavimą visoms šioje knygoje aprėptoms rezultatų kategorijoms. Kukli, sutelkta rezultatų telemetrijos investicija nugali išsamų išvesties metrikų skydelį, kurį šios temos argumentas dabar konkrečiai nuvertino.

**Didelė įmonė.** Perbalansavimas, kurį rekomenduoja ši tema, yra tikras, reikšmingas organizacinis pokytis tokiu mastu, greičiausiai reikalaujantis vadovybės globos ir kelių ketvirčių investicijų plano. Traktuokite jį tokiu pat rimtumu kaip bet kurią kitą šioje knygoje aprėptą didelę infrastruktūros investiciją ir naudokite konkrečius pavyzdžius iš 7.1 ir 7.3 temų, metrikų pūtimą ir kokybės skiedimą, kuriuos perbalansuotas skydelis būtų pagavęs anksčiau, vidiniam investicijos atvejui sukurti.

**Valdžios sektorius.** Valdžios technologijų programos, vertinamos pirmiausia pagal pristatymo ir išvesties metrikas (pristatytas funkcijas, laiku), vis labiau pažeidžiamos būtent tam skepticizmui, kurį aprašė 5.3 tema, o šios temos argumentas dar labiau paaštrina tą pažeidžiamumą, dirbtinio intelekto įrankių diegimui plintant platesnėje pramonėje, iš kurios valdžios agentūros verbuoja ir su kuria jos lyginamos. Kurkite rezultatų telemetriją kaip pagrindinį viešo pranešimo ir biudžeto pagrindimo pagrindą, pozicionuodami savo organizaciją pirma, o ne už šio poslinkio.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos bendrovės inžinerijos vadovybė, tiesiogiai paskatinta metrikų pūtimo vos išvengimo, aprašyto 7.1 temos finansinių technologijų pavyzdyje, atliko pilną savo metrikų investicijų santykio auditą ir nustatė, kad beveik 70 % jos skydelio vietos ir instrumentavimo pastangų buvo skirta išvesties ir aktyvumo metrikoms, su tik kukliomis, nenuosekliomis investicijomis į rezultatų telemetriją. Per kitus metus bendrovė sąmoningai perbalansavo šį santykį, atsisakydama kelių išvesties metrikų, kurias 7.1 temos auditas pažymėjo kaip labiausiai pažeidžiamas, ir atlaisvintą pajėgumą investuodama į funkcijų priėmimo ir verslo rezultatų instrumentavimą (5.2, 5.3 temos). Gautas skydelis, pristatytas kitų metų valdybos susirinkime, buvo aiškiai įvertintas to paties anksčiau skeptiško valdybos nario kaip prasmingai patikimesnis inžinerijos investicijoms vertinti pagrindas nei išvesties gausi versija, kurią jis pakeitė.

**Valdžios sektorius.** Nacionalinė skaitmeninių paslaugų agentūra, kurdama naują inžinerijos metrikų programą nuo nulio būtent todėl, kad ankstesnis, išvesties metrikų dominuojamas skydelis sulaukė nuolatinio įstatymų leidėjų skepticizmo, aiškiai priėmė šios temos principą kaip savo pagrindinį dizaino sprendimą: rezultatų telemetrija, piliečių laukimo laikas, paslaugos užbaigimo dažnis, ištrūkusių defektų dažnis, bus pagrindinis visų viešų ataskaitų pagrindas, o išvesties ir pristatymo metrikos išliks tik kaip vidiniai diagnostikos įrankiai, niekada kaip antraštiniai įrodymai, pateikiami išoriškai. Šis pirmiausia rezultatais pagrįstas dizainas, sukurtas sąmoningai atsižvelgiant į šios dalies aprašytą generatyvaus dirbtinio intelekto poslinkį, suteikė agentūros ataskaitoms patvarumą ir patikimumą jos priežiūros komiteto akyse, kurio jos pirmtakė programa, sukurta aplink ankstesnės kartos išvesties metrikų prielaidas, niekada nebuvo pasiekusi.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už lemiamą įsipareigojimą rezultatų telemetrijai yra metrikų programa, kuri išlieka patikima ir tikinti per dabartinį technologijų poslinkį ir bet kurį kitą po jo, o ne tokia, kuriai reikia dar vieno reikšmingo perdarymo kitą kartą, kai išvestis tampa pigi dėl kokio nors būsimo technologijų pokyčio. Aukščiau pateiktas programinės įrangos bendrovės pavyzdys tai rodo konkrečiai: perbalansuotas skydelis tiesiogiai atstatė patikimumą, kurį ankstesnė, išvesties gausi versija buvo pastačiusi į tikrą pavojų.

Bendra nuosavybės kaina yra šios temos rekomenduojama rezultatų telemetrijos infrastruktūros investicija, tikrai reikšmingas, kelių ketvirčių darbas didelei organizacijai, sverta prieš ilgalaikę, nuolatinę metrikų programos, kuri tampa vis mažiau patikima, išvesčiai toliau pigstant, riziką. Tai nėra kaina, kurią ši knyga prašo jus priimti lengvabūdiškai; tai tiesioginė, būtina pasekmė to, kad 1.3 temos pagrindinis argumentas traktuojamas tokiu rimtumu, kokio iš jūsų prašo ši paskutinė knygos dalis.

## Antišablonai ir spąstai

- **Šio poslinkio traktavimas kaip reikalaujančio tik laipsniško koregavimo, o ne tikro perbalansavimo:** nuvertina pokyčio, kurį generatyvus dirbtinis intelektas įnešė į tai, ką reiškia išvesties metrikos, mastą.
- **Rezultatų metrikų pridėjimas greta nepakeisto, vis dar dominuojančio išvesties metrikų rinkinio:** sukuria skydelio išpūtimą, o ne tikrą perbalansavimą, už kurį pasisako ši tema.
- **Rezultatų telemetrijos investicijos kūrimas kaip reakcija į konkretų dabartinį dirbtinio intelekto įrankį, o ne kaip ilgalaikio gebėjimo:** palieka organizaciją ekspozicijai kitam technologijų poslinkiui tokiu pat būdu.
- **Nesugebėjimas sukurti organizacinės kantrybės lėtesniam rezultatų telemetrijos grįžtamajam ryšiui:** rizikuoja grįžti prie greitesnių, bet dabar nepatikimų, išvesties metrikų esant spaudimui greitiems rezultatams.
- **Išvesties metrikų atsisakymas be tikro rezultatų telemetrijos pakaitalo:** palieka matavimo spragą, o ne tikrą pagerėjimą.
- **Šio poslinkio pristatymas suinteresuotiesiems asmenims kaip tik reakcijos į dirbtinio intelekto įrankius, o ne kaip šios knygos pagrindinio principo išsipildymo:** nuvertina argumento ilgaamžiškumą ir bendrumą.

## Brandos modelis

- **1 lygis, Pradinis:** Skydelis lieka išvesties metrikų dominuojamas, be sąmoningo atsako į šios dalies aprašytą poslinkį.
- **2 lygis, Plėtojimas:** Kai kurios rezultatų metrikos pridėtos, bet bendras investicijų santykis lieka sverto išvesties link, ir nė viena metrika nebuvo sąmoningai atsisakyta.
- **3 lygis, Standartizavimas:** Sąmoningas auditas ir perbalansavimas link rezultatų telemetrijos atliktas, tikrai pasenusios išvesties metrikos atsisakytos, visoje organizacijoje.
- **4 lygis, Valdymas:** Rezultatų telemetrijos infrastruktūra traktuojama kaip pirmos klasės, nuolatinė inžinerijos investicija, o organizacinė kantrybė jos lėtesniam grįžtamajam ryšiui aktyviai ugdoma ir saugoma.
- **5 lygis, Orkestravimas:** Organizacijos metrikų programa yra rezultatų telemetrijos vedama kaip ilgalaikis, nuolatinis dizaino principas, įrodytai atsparus per dabartinį technologijų poslinkį ir aiškiai sukurtas likti atsparus per viską, kas ateis toliau.

## Idėjos diskusijai

1. Koks yra mūsų faktinis dabartinis rezultatų metrikų ir išvesties metrikų investicijų santykis?
2. Kurios vienos išvesties metrikos turėtume atsisakyti šį ketvirtį ir kokia rezultatų metrika turėtų ją pakeisti?
3. Kur organizacinis nekantrumas neseniai patraukė mus atgal link greitesnių, bet mažiau patikimų išvesties metrikų?
4. Ar mūsų rezultatų telemetrijos investicija ilgalaikė, ar susieta konkrečiai su mūsų dabartine dirbtinio intelekto įrankių situacija?
5. Ko reikėtų, kad visiškai įsipareigotume šios temos argumentui, o ne koreguotume laipsniškai?

## Pagrindinės išvados

- Rezultatų telemetrija tampa **būtina, o ne tik pageidautina**, kai generatyvus dirbtinis intelektas padaro išvestį pigią; tai 1.3 temos pagrindinis principas, dabar skubus.
- Metrikos, kurios **išgyvena šį poslinkį**, yra tos, link kurių ši knyga kuria visur: ištrūkę defektai, priėmimas, verslo rezultatai, patikimumas ir gerovė.
- **Audituokite ir perbalansuokite savo metrikų investicijų santykį** sąmoningai, atsisakydami tikrai pasenusių išvesties metrikų, o ne tik pridėdami rezultatų metrikas greta.
- Ugdykite organizacinę **kantrybę rezultatų telemetrijos lėtesniam grįžtamajam ryšiui** ir atsispirkite traukai atgal link greitesnių, bet dabar nepatikimų išvesties metrikų esant spaudimui.
- Kurkite šią investiciją kaip **ilgalaikį gebėjimą**, nepriklausomą nuo bet kokio konkretaus dirbtinio intelekto įrankio ar tiekėjo, saugantį jūsų metrikų programą nuo būsimų technologijų poslinkių taip pat, kaip nuo dabartinio.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (rezultatais pagrįsto matavimo pagrindas, kuriuo remiasi visa ši knyga ir ši baigiamoji 7 dalies tema).
- *Lean Analytics*, autoriai Alistair Croll ir Benjamin Yoskovitz (skirtumas tarp veiksmingų ir tuščiagarbių metrikų, kurį šios temos argumentas išplečia į dirbtinio intelekto erą).
- *The Innovator's Dilemma*, autorius Clayton M. Christensen (bendras modelis, kai nusistovėjusios metrikos ir praktikos tampa našta esant trikdančiam technologijų poslinkiui).
- *Measure What Matters*, autorius John Doerr (į rezultatus orientuotas tikslų nustatymas kaip metrikų programos organizuojamasis principas, modelis, kuris, kaip tvirtina ši tema, dabar turėtų būti numatytasis, o ne išimtis).
