# 1.1 Kodėl matuoti programinės įrangos inžineriją

## Apžvalga ir motyvacija

Programinės įrangos inžinerija priešinasi matavimui kitaip nei gamyba. Gamyklos linija išleidžia vienodus vienetus, todėl jų skaičiavimas pasako ką nors tikro. Programinės įrangos darbas sukuria vienetinius artefaktus nuolat besikeičiančių reikalavimų sąlygomis, todėl naivus skaičiavimas, ar tai būtų įsipareigojimai (angl. commits), kodo eilutės ar uždaryti bilietai, beveik nieko nepasako apie pateiktą vertę. Šis atotrūkis tarp programinės įrangos darbo matavimo sunkumo ir labai realaus poreikio žinoti, ar sekasi gerai, yra ta vieta, kurioje gyvena visa ši knyga. Ši tema skirta tą atotrūkį sąžiningai užpildyti: ne apsimetant, kad programinės įrangos darbą galima skaičiuoti kaip prekes, o tiksliai nusakant, ką matavimas gali ir ko negali padaryti inžinerijos organizacijai.

Matavimas egzistuoja tam, kad atsakytų į klausimus, į kuriuos organizacija kitaip negalėtų atsakyti užtikrintai: ar mūsų pristatymas greitėja, ar lėtėja, ar kokybė gerėja, ar blogėja, ar inžinieriai perdega, ar ši investicija atsiperka. Be metrikų į tuos klausimus atsako tas, kuris kalba užtikrintausiai kambaryje, dažniausiai vyriausias arba labiausiai įtikinantis žmogus, ir tas atsakymas dažnai būna klaidingas. [Programinės įrangos inžinerijos](https://en.wikipedia.org/wiki/Software_engineering) komandos, praleidžiančios matavimą, neišvengia sprendimų apie savo veiklą. Jos tiesiog priima juos remdamosi nuojauta, anekdotais ir naujausio įvykio šališkumu, o ne įrodymais.

Didelėms komandoms tai nustoja būti pageidautina ir tampa struktūriška. Šešių žmonių komanda gali bendrą supratimą apie tai, kaip sekasi, palaikyti kasdieniu pokalbiu. Šešių šimtų žmonių skyrius, išsibarstęs per laiko juostas ir verslo vienetus, negali. Tokiu mastu bendras, patikimas skaičių rinkinys yra vienintelis praktiškas pakaitalas neformaliam supratimui, kurį maža komanda gauna nemokamai. Įmonės vadovybei metrikų reikia investicijoms paskirstyti tarp dešimčių komandų, konkuruojančių dėl to paties biudžeto. Valdžios inžinerijos organizacijoms metrikų reikia, kad parodytų įstatymų leidėjams ir visuomenei, jog skirtos lėšos sukūrė realių gebėjimų, o ne tik veiklą. Abiem atvejais „sunkiai dirbome“ nėra įrodymas; įrodymas yra ginamas skaičius.

## Pagrindiniai principai

- **Matuokite, kad mokytumėtės, o ne kad vertintumėte.** Pagrindinis inžinerinės metrikos tikslas yra informuoti sprendimą, o ne vertinti žmogų ar komandą.
- **Skaičius be su juo susieto sprendimo yra dekoracija.** Jei jokia metrikos reikšmė nepakeistų jūsų tolesnių veiksmų, jai skydelyje ne vieta.
- **Matavimas yra priemonė, o ne tikslas.** Tikslas yra geresnė programinė įranga, patikimiau pristatoma tvarios komandos. Metrikos egzistuoja tik šiam tikslui tarnauti.
- **Kiekviena metrika kainuoja.** Instrumentavimas, peržiūros laikas ir 1.2 temoje aptarta elgesio iškraipymo rizika kainuoja. Metrika turi tą kainą atpirkti.
- **Tyla taip pat yra sprendimas.** Nuspręsti ko nors nematuoti yra pasirinkimas su pasekmėmis, o ne neutralus numatytasis variantas.

## Rekomendacijos

### Pradėkite nuo sprendimo, o ne nuo skydelio

Prieš ką nors instrumentuodami įvardykite sprendimą, kurį metrika informuos. „Norime žinoti, ar mūsų naujas diegimo konvejeris sumažino incidentų dažnį“ yra į sprendimą orientuotas klausimas; „sekime viską, ką įrankis gali eksportuoti“ nėra. Dirbant atgal nuo sprendimo metrikų rinkinys išlieka mažas, o kiekviena plytelė (angl. tile) yra pagrindžiama, kai kas nors paklausia, kodėl ji egzistuoja. Jei negalite įvardyti sprendimo, kurį metrika informuotų, jos dar nekurkite. 1.3 tema gilinasi į šios disciplinos versiją „rezultatai svarbiau už išvestį“.

### Atskirkite diagnostinį naudojimą nuo vertinamojo

Metrika, naudojama sistemos problemai diagnozuoti (kodėl ilgėja mūsų pristatymo laikas), elgiasi visiškai kitaip nei ta pati metrika, naudojama žmogui ar komandai vertinti (kieno pristatymo laikas blogiausias). Pirmoji kviečia tirti ir tobulinti. Antroji kviečia slėpti ir manipuliuoti, nes dabar skaičius turi reputacinių ar finansinių pasekmių. Aiškiai, raštu nuspręskite, kam metrika skirta, ir niekada neleiskite diagnostinei metrikai nuslysti į vertinamąjį naudojimą apdairiai iš naujo neįvertinus rizikos. Šis skirtumas nuolat kartojasi visoje knygoje ir yra įforminamas metrikų chartijos ne tikslų skyriuje, aprašytame 1.4 temoje.

### Traktuokite matavimą kaip hipotezę, o ne faktą

Metrika yra tarpininkas (angl. proxy) to, kuo jums iš tikrųjų rūpi, o ne pats dalykas. Diegimų dažnis yra pristatymo gebėjimo tarpininkas, o ne pats pristatymo gebėjimas. Traktuokite kiekvieną metriką kaip nuolat tikrinamą hipotezę: ar šis skaičius vis dar seka tai, kuo mums rūpi, ar pasaulis pasikeitė ir paliko tarpininką praeityje? Grįžkite prie šio klausimo nustatytu periodiškumu, o ne manykite, kad prieš dvejus metus gerai parinkta metrika tebėra gerai parinkta šiandien, ypač kai keičiasi įrankiai, komandų struktūra ar (žr. 7 dalį) pats darbo pobūdis.

### Padarykite matavimo nebuvimą matomą

Didelėse organizacijose didžiausia spraga yra ne bloga metrika, o sritis, kurios niekas nematuoja, nes ją sunku instrumentuoti: kūrėjų patirtis, tarpkomandinių priklausomybių trintis, institucinių žinių nykimas. Aiškiai įvardykite šias spragas savo metrikų chartijoje, o ne leiskite joms pagal numatytąją tvarką likti nematomoms. Organizacija, kuri žino, ko nematuoja ir kodėl, yra daug stipresnėje padėtyje nei ta, kuri tyliai pamiršo, kad tos sritys egzistuoja.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Intensyvus instrumentavimas, daug metrikų | Plati matomybė, mažiau aklųjų zonų | Skydelių nuovargis, didesnis manipuliavimo plotas, didesnė priežiūros kaina |
| Minimalios, sprendimais grįstos metrikos | Dėmesys, maži kaštai, kiekviena metrika pagrindžiama | Rizika praleisti besiformuojančią problemą už pasirinkto rinkinio ribų |
| Metrikos tik diagnozei | Skatina sąžiningą ataskaitų teikimą ir tyrimą | Vadovybė vis tiek gali neformaliai jas naudoti vertinimui |
| Metrikos, susietos su individualiu vertinimu | Atrodo atskaitingai, lengva paaiškinti vadovams | Stipri manipuliavimo paskata; žalojamas pasitikėjimas; dažniausiai matuojamas netinkamas dalykas |

Pagrindinė įtampa yra **aprėptis prieš dėmesį**, ir ją paaštrina **diagnozė prieš vertinimą**. Per mažai metrikų, ir susiformuoja aklosios zonos, išryškėjančios tik kaip krizė; per daug, ir niekas negali veikti pagal nė vieną iš jų, o kiekviena, kuriai suteikiate vertinamąjį svorį, kviečia iškraipymą. Išspręskite tai pradėdami nuo minimalaus, sprendimais grįsto rinkinio, pridėdami metriką tik tada, kai jos reikia konkrečiam, įvardytam sprendimui, ir aiškiai gindami tik diagnostinę ribą 1.4 temos valdymo darbe, o ne leisdami jai pagal numatytąją tvarką nusidėvėti.

## Klausimai aptarti su komanda

1. **Kokį sprendimą paskatintų gera ir bloga mūsų dabartinio skydelio kiekvienos metrikos reikšmė?** Jei abi reikšmės veda prie to paties veiksmo arba visai prie jokio veiksmo, metrika yra dekoracija. Perženkite savo skydelį plytelė po plytelės ir priverskite sąžiningai atsakyti dėl kiekvienos. Šis pratimas įprastai per vieną posėdį perpus sumažina išpūstą skydelį, nes didžioji dalis chaoso kaupiasi iš metrikų, kurių niekas niekada nepašalina, o ne iš metrikų, kurias kas nors sąmoningai pridėjo dėl vis dar galiojančios priežasties.

2. **Kurios mūsų metrikos naudojamos diagnostiškai, o kurios tyliai tapo vertinamosiomis?** Metrika, sukurta sistemos apribojimui suprasti, gali nuslysti į komandų ar asmenų reitingavimą, niekam to sąmoningai nenusprendus, dažnai dėl atsainios pastabos peržiūros susitikime, kuri virsta įpročiu. Kai tai nutinka, skaičius nustoja būti patikimas, nes žmonės dabar turi priežastį jį pagražinti, o ne padaryti tikslų. Raštu įvardykite kiekvienos metrikos numatytą paskirtį ir palyginkite su dabartine praktika.

3. **Ko nematuojame, nes sunku instrumentuoti, ir kiek mums kainuoja ta spraga?** Pavojingiausios aklosios zonos yra tos, kurios niekada nepatenka į skydelį būtent todėl, kad priešinasi lengvam matavimui: tarpkomandinių priklausomybių trintis, institucinių žinių nykimas ar tylus trapių laikinų sprendimų kaupimasis. Atneškite sąrašą dalykų, dėl kurių visi privačiai nerimauja, bet niekas jų nestebi, ir sąžiningai pasakykite kodėl.

4. **Jei rytoj pašalintume šią metriką, kas tai pastebėtų ir ką prarastų?** Metrika, kurios niekas nepasigestų, yra metrika, kuri nieko neinformuoja. Šis klausimas išryškina tuščiagarbes plyteles, išgyvenančias vien iš inercijos. Didelei organizacijai su dešimtimis komandų skydelių šis genėjimo drausmė svarbi ne mažiau nei drausmė pridėti naujas metrikas.

5. **Kiek iš tikrųjų kainuoja kiekvienos mūsų skydelio metrikos sukūrimas ir priežiūra, įskaitant inžinierių laiką instrumentavimui?** Metrikos nėra nemokamos. Konvejeriai, skydeliai ir laikas, praleistas aptariant skaičių, turi pasikartojančias išlaidas, kurias lengva nuvertinti, nes jos paskirstytos tarp daugelio mažų užduočių, o ne vienos matomos eilutės. Atneškite savo faktines instrumentavimo ir priežiūros pastangas ir palyginkite su sprendimo verte iš 1 klausimo.

6. **Kur matavimas tapo sprendimo pakaitalu, o kur sprendimas tapo matavimo pakaitalu?** Abu nesėkmių tipai yra reali. Komanda, kuri visus sprendimus perduoda skydeliui, praranda kontekstinį sprendimą, kuris pagauna tai, ką skaičius praleidžia; komanda, kuri ignoruoja turimus duomenis dėl garsiausio balso kambaryje, kartoja būtent tą problemą, nuo kurios ši tema prasideda. Tikslas yra metrikos, kurios informuoja sprendimą, o ne jį pakeičia.

## Sektorių perspektyva

**Startuolis.** Su saujele inžinierių didžiąją dalį to, nuo ko ši tema perspėja, nuslydimo į vertinamąjį naudojimą, aklųjų zonų, skydelių išpūtimo, lengva išvengti vien todėl, kad visi kalbasi kasdien. Rizika yra priešinga: visai praleisti matavimą, nes jis atrodo kaip pridėtinės išlaidos, kurių komanda negali sau leisti. Pasirinkite du ar tris į sprendimą orientuotus klausimus (ar pristatome pakankamai greitai, ar kokybė išsilaiko) ir instrumentuokite tik juos.

**Maža įmonė.** Neturint specialios platformos ar duomenų komandos, remkitės tuo, ką jūsų esami įrankiai jau pateikia, o ne kurkite pasirinktinį instrumentavimą. Mokėjimų procesoriaus skydelis, palaikymo įrankio atsakymo metrikos ir jūsų CI teikėjo kūrimo istorija paprastai apima svarbiausius sprendimus. Atsispirkite pagundai pirkti specializuotą inžinerijos analitikos platformą, kol neįrodėte, kad veiksite pagal tai, ką ji sako.

**Didelė įmonė.** Pagrindinė rizika yra metrikos, tyliai slystančios nuo diagnostinio prie vertinamojo naudojimo, kylant per vadovavimo lygius, ir skydeliai, kurie auga kaupimosi būdu, nes niekas neturi genėjimo darbo. Valdymas (1.4 tema) šiuo mastu nėra pasirenkamas. Standartizuokite apibrėžtis visuose verslo vienetuose ir į pačią metrikų programą įtraukite reguliarią išjungimo peržiūrą.

**Valdžios sektorius.** Čia metrikos dažnai turi įstatyminį ar biudžetinį svorį, o tai didina ir teisingo jų parinkimo vertę, ir klaidos kainą. Skaičius, pateiktas įstatymų leidėjui ar priežiūros institucijai, turi turėti dokumentuotą metodiką, stabilią apibrėžtį visais ataskaitiniais laikotarpiais ir sąžiningumą dėl savo apribojimų. „Šiuo metu to nematuojame“ traktuokite kaip atsakymą, kurį gali tekti ginti, o ne kaip privačią nesėkmę, kurią reikia slėpti.

## Pavyzdžiai

**Didelė įmonė.** Pasaulinės draudimo bendrovės inžinerijos organizacija išaugo iki daugiau nei šešiasdešimt scrum komandų, kurių kiekviena turėjo savo neformalų skydelį, nė vienas nebuvo palyginamas su kitu. Vadovybė negalėjo atsakyti į pagrindinį klausimą: kuri iš dešimties strateginių platformos investicijų iš tikrųjų pristato programinę įrangą greičiau. Sprendimas buvo ne daugiau metrikų, o mažiau ir geresnių: organizacija apibrėžė bendrą, sprendimais grįstą DORA metrikų branduolį (2.10 tema), visur apskaičiuojamą vienodai iš tų pačių konvejerio duomenų, išjungė keturiasdešimt komandų skydelių ir per du ketvirčius pagaliau galėjo lyginti investicijų sritis bendru pagrindu.

**Valdžios sektorius.** Nacionalinės mokesčių agentūros skaitmeninių paslaugų komandos priežiūros komitetas paprašė įrodyti daugiamečios modernizavimo programos grąžą. Komandos esamos metrikos buvo visiškai vidinės ir grįstos veikla: įvykdyti istorijos taškai, uždaryti sprintai. Nė viena neatsakė į tikrąjį komiteto klausimą. Vietoj to komanda sukūrė nedidelį rezultatų metrikų rinkinį: medianinį laiką piliečio deklaravimo problemai išspręsti, skaitmeninio kanalo pasirinkimo rodiklį ir pabėgusių defektų dažnį naujoje sistemoje, ir pateikė jas kas ketvirtį su dokumentuota metodika. Komiteto klausimai pasikeitė iš „įrodykite, kad dirbate“ į „kaip tai pakartoti kitoje agentūroje“, o tai ir yra rezultatas, kurį turi duoti gerai parinktas metrikų rinkinys.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Apgalvoto matavimo grąža yra sprendimų kokybė. Organizacija, galinti įrodymais pasakyti „mūsų pristatymo laikas pagerėjo 30 % po platformos investicijos“, gali apginti tą investiciją, pakartoti tai, kas pasiteisino, ir sustabdyti tai, kas ne. Organizacija, besiremianti anekdotais, nieko iš to negali padaryti užtikrintai ir kiekvieną biudžeto ciklą iš naujo ginčijasi tuos pačius ginčus, nes niekas negali parodyti skaičiaus, kuriuo pasitiki abi pusės.

Matavimo kaina nėra skydelis. Tai nuolatinė disciplina: instrumentavimas, apibrėžčių priežiūra ir periodinis genėjimas, kurį rekomenduoja ši tema. Ta visa nuosavybės kaina (TCO) yra reali, bet kukli, palyginti su alternatyvos kaina, tai yra didelė organizacija, priimanti kelių milijonų dolerių technologinius sprendimus remdamasi tuo, kas įtikinamiausiai ginčijosi kambaryje. Metrikų programos grąža yra ne pačios metrikos; tai dėl jų geresni sprendimai.

## Antišablonai ir spąstai

- **Matuoti viską, ką įrankis eksportuoja:** paverčia skydelį triukšmu ir kviečia manipuliuoti didžiuliame plote be atitinkamos sprendimo vertės.
- **Metrikos be įvardyto sprendimo:** dekoracija, kuri kainuoja priežiūros pastangų ir niekam nesako nieko, kuo būtų galima veikti.
- **Tylus nuslydimas nuo diagnostinio prie vertinamojo naudojimo:** greičiausias būdas sunaikinti pasitikėjimą skaičiumi.
- **Metrikos traktavimas kaip fakto, o ne hipotezės:** prieš dvejus metus tinkamas tarpininkas šiandien gali būti klaidingas, ir niekas netikrina.
- **Painioti blogo skaičiaus nebuvimą su gero buvimu:** metrika, į kurią niekada nežiūrite, negali pasakyti, kad kas nors negerai.
- **Kurti matavimo gebėjimą prieš nusprendžiant, ką spręsti:** instrumentavimas, ieškantis klausimo, švaisto realų inžinerinį laiką.

## Brandos modelis

- **1 lygis, Pradinis:** Metrikos, jei apskritai egzistuoja, yra atsitiktinės, asmeninės tam, kas jas sukūrė, ir niekas negali pasakyti, kokius sprendimus kuri informuoja.
- **2 lygis, Plėtojimas:** Kai kurioms komandoms egzistuoja pagrindinis metrikų rinkinys, dažniausiai nukopijuotas iš sistemos ar įrankio numatytųjų nustatymų, be aiškaus ryšio su sprendimu.
- **3 lygis, Standartizavimas:** Kiekviena stebima metrika turi dokumentuotą paskirtį ir aiškią diagnostinės ar vertinamosios klasifikaciją, nuosekliai taikomą visoje organizacijoje.
- **4 lygis, Valdymas:** Metrikos peržiūrimos nustatytu periodiškumu pagal sprendimus, kuriuos jos informuoja; metrikos, kurios nustoja atpirkti savo kainą, išjungiamos, o visas rinkinys matuojamas tiek pagal kainą, tiek pagal vertę.
- **5 lygis, Orkestravimas:** Matavimas yra gyvas gebėjimas: organizacija reguliariai nustato savo akląsias zonas, tikrina, ar jos tarpininkai vis dar seka tikrovę, ir pačią metrikų programą traktuoja kaip kažką, ką reikia tobulinti, o ne tik prižiūrėti.

## Idėjos diskusijai

1. Kurią savo skydelio metriką mums būtų sunkiausia pagrįsti, jei šiandien paklaustų, kodėl ją laikome?
2. Kokį sprendimą per pastarąjį ketvirtį priėmėme remdamiesi metrika, o ne nuomone?
3. Kur mūsų organizacijoje diagnostinė metrika tyliai tapo vertinamąja?
4. Ko bijome matuoti ir kodėl?
5. Jei rytoj dingtų mūsų metrikų programa, kokie sprendimai pablogėtų?

## Pagrindinės išvados

- Matavimas egzistuoja **sprendimams** tarnauti, o ne dėl savęs; metrika be susieto sprendimo yra dekoracija.
- Laikykite **diagnostinį** naudojimą atskirai nuo **vertinamojo**, raštu, ir stebėkite tylų nuslydimą tarp jų.
- Traktuokite kiekvieną metriką kaip **hipotezę** apie tai, ką ji atspindi, o ne nusistovėjusį faktą, ir grįžkite prie tos hipotezės nustatytu periodiškumu.
- Tyla, pasirinkimas ko nors nematuoti, pati yra sprendimas su pasekmėmis; padarykite akląsias zonas matomas, o ne leiskite joms pagal numatytąją tvarką likti nematomoms.
- Visa metrikų programos kaina yra reali; aiškiai sverkite ją su sprendimo verte, kurią suteikia kiekviena metrika.

## Šaltiniai ir papildoma literatūra

- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (rezultatais grįsto inžinerinio matavimo tyrimų pagrindas).
- *How to Measure Anything*, autorius Douglas W. Hubbard (bendra sistema kiekybiškai įvertinti dalykus, kurie atrodo nematuojami).
- *Measuring and Managing Performance in Organizations*, autorius Robert D. Austin (pagrindinė analizė apie disfunkciją, kurią matavimas gali įnešti į organizaciją).
- *Thinking, Fast and Slow*, autorius Daniel Kahneman (pažinimo šališkumai, dėl kurių nepagrįstas sprendimas yra nepatikimas matavimo pakaitalas).
- Google DevOps Research and Assessment (DORA) programa, [dora.dev](https://dora.dev/) (nuolatiniai State of DevOps tyrimai, kuriais ši knyga remiasi visur).
