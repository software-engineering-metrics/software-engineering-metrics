# 1.4 Metrikų valdymas ir atsakomybė

## Apžvalga ir motyvacija

Metrika be savininko yra nuolatinis ginčas, laukiantis įvykti. Dvi komandos skirtingai apskaičiuoja „aktyvius vartotojus“ ir praleidžia susitikimą derindamos skaičius, o ne valdydamos tendenciją; skydelio plytelė, kurios niekas neprižiūri, mėnesius tyliai pasensta, kol kas nors pastebi; metrika, iš pradžių sukurta vienos komandos diagnozei, perimama kitos komandos tikslui, kuriam jos pradinė apibrėžtis niekada nebuvo skirta. Nė viena iš šių problemų nėra matavimo problema statistine prasme. Tai valdymo problema, ir ji sprendžiama ta pačia disciplina, kurią organizacijos jau taiko kodui: aiški atsakomybė, dokumentuotas [tiesos šaltinis](https://en.wikipedia.org/wiki/Single_source_of_truth) ir peržiūros procesas.

Valdymas nėra biurokratija dėl biurokratijos. Būtent jis leidžia metrikų programai išgyventi susidūrimą su organizaciniu mastu. Viena komanda gali laikyti savo metrikų apibrėžtis kieno nors galvoje ir taisyti nukrypimus kasdieniu pokalbiu. Organizacija su dešimtimis komandų, kurių kiekviena gamina ir vartoja metrikas, negali. Be valdymo apibrėžtys tyliai nukrypsta, metrikos dauginasi niekam jų negenint, ir kol vadovybė pastebi, kad dvi ataskaitos nesutampa, jų suderinimo kaina jau daug kartų sumokėta iššvaistytais susitikimais ir nykstančiu pasitikėjimu.

Įmonių ir valdžios organizacijoms valdymas turi papildomą svorį, nes metrikos vis dažniau maitina sprendimus su realiomis pasekmėmis, biudžeto paskirstymą, viešą veiklos atskaitomybę, tiekėjų sutartis, kurios pergyvena bet kurį žmogų, sukūrusį pirminį skydelį. Metrikų chartija, išgyvenanti darbuotojų kaitą, kurią gali perskaityti ir suprasti bet kuris naujas komandos narys, yra tai, kas užtikrina, kad organizacijos skaičiai po penkerių metų reikš tą patį, ką ir šiandien.

## Pagrindiniai principai

- **Kiekviena metrika turi lygiai vieną savininką.** Bendra nuosavybė yra jokia nuosavybė; kai visi valdo apibrėžtį, niekas jos neprižiūri.
- **Metrika turi vieną tiesos šaltinį.** Dvi sistemos, skirtingai skaičiuojančios tą pačią metriką, yra valdymo nesėkmė, laukianti išryškėjimo.
- **Valdymas užrašytas, o ne gentinės žinios.** Metrikų chartija, gyvenanti tik kieno nors atmintyje, neišgyvena jo išėjimo.
- **Išjungimas yra tiek pat svarbus, kiek priėmimas.** Sveika metrikų programa genėja taip pat sąmoningai, kaip ir auga.
- **Valdymas auga su pasekme, o ne su metrikų skaičiumi.** Metrika, maitinanti viešą ataskaitą, reikalauja griežtesnio valdymo nei ta, kurią viena komanda naudoja savo sprinto derinimui.

## Rekomendacijos

### Parašykite metrikų chartiją kiekvienam metrikų rinkiniui, kertančiam komandos ribą

**Metrikų chartija** yra trumpas, gyvas dokumentas, nurodantis metrikų rinkinio paskirtį, aiškius ne tikslus (čia tinka 1.1 temos diagnostinio ir vertinamojo skirtumas), kiekvienos metrikos savininką ir tiesos šaltinį bei peržiūros periodiškumą. Laikykite ją vieno puslapio. Failas [metriku-chartijos-pavyzdys.md](../pavyzdziai/metriku-chartijos-pavyzdys.md) šios knygos palydovinėje saugykloje parodo formą. Tokia trumpa chartija yra skaitoma; chartija, išsiplėtusi į politikos dokumentą, nėra.

### Priskirkite įvardytą savininką kiekvienai metrikai, o ne komandą

„Platformos komanda valdo šią metriką“ išsklaido atsakomybę, kol niekas iš tikrųjų jos neprižiūri. Įvardykite asmenį arba konkretų, atskaitingą vaidmenį. Tas savininkas atsako už tai, kad metrikos apibrėžtis išliktų tiksli, jos instrumentavimas sveikas, ir už atsakymą į klausimą „kodėl šis skaičius atrodo klaidingas“, kai jis neišvengiamai iškyla. Atsakomybė gali ir turėtų keistis, kai žmonės keičia vaidmenis, bet chartija visada turi įvardyti dabartinį savininką, niekada nepalikti lauko tuščio.

### Nustatykite vieną tiesos šaltinį kiekvienai metrikai ir uždrauskite lygiagretų skaičiavimą

Kai dvi sistemos skirtingai skaičiuoja tą pačią nominaliai vadinamą metriką, pavyzdžiui, vienos komandos „aktyvūs vartotojai“ skaičiuoja prisijungimus, o kitos API iškvietimus, atsirandantis nesutarimas kainuoja daug daugiau derinimo susitikimuose, nei būtų kainavęs iš anksto sutarti dėl vieno tiesos šaltinio. Chartijoje įvardykite autoritetingą sistemą kiekvienai metrikai ir traktuokite bet kokį kitą tos pačios metrikos skaičiavimą arba kaip klaidą taisyti, arba kaip kitaip pavadintą metriką pervadinti.

### Įtraukite išjungimo peržiūrą į valdymo periodiškumą

Metrikų programa, kuri tik prideda metrikas, kaupia skydelių chaosą, su kuriuo niekas negali veikti (1.1 tema). Kiekvienoje valdymo peržiūroje, šalia naujų metrikų siūlymo, paklauskite, kurios esamos nebeinformavo jokio sprendimo per pastaruosius du ciklus ir yra kandidatės išjungimui. Išjungimas nėra nesėkmė; tai ta pati disciplina, kurią sveika kodo bazė taiko negyvam kodui.

### Derinkite valdymo griežtumą su pasekme, o ne su apimtimi

Ne kiekvienai metrikai reikia to paties proceso. Metrikai, kurią viena komanda išrado savo sprinto derinimui, reikia beveik jokio valdymo, išskyrus tai, kad komanda žino, ką ji reiškia. Metrikai, kuri maitina vadovų rezultatų kortelę, viešą veiklos ataskaitą ar individo atlygį, reikia dokumentuotos apibrėžties, įvardyto savininko, audito pėdsako ir patvirtinimo prieš paleidžiant. Suderinkite proceso svorį su metrikos klaidos pasekme, o ne su tuo, kiek metrikų egzistuoja.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Jokio formalaus valdymo | Greita, maža pridėtinė našta mažoms komandoms | Apibrėžtys nukrypsta; atsakomybė išsisklaido; skydeliai plečiasi nekontroliuojami |
| Lengva chartija kiekvienam metrikų rinkiniui | Pigu, įskaitoma, auga su organizacija | Reikalauja disciplinos laikyti aktualią; gali būti praleista spaudžiant terminams |
| Sunki centrinė metrikų valdymo taryba | Stiprus nuoseklumas, stiprus audito pėdsakas | Lėtai tvirtina naujas metrikas; gali tapti kliūtimi, kurią komandos aplenkia |
| Valdymas, derinamas su pasekme | Suderina pastangas su tikra rizika | Reikalauja sprendimo teisingai klasifikuoti pasekmę; gali būti apeinamas nuvertinant statymus |

Pagrindinė įtampa yra **nuoseklumas prieš greitį**. Sunkus centrinis valdymas sukuria patikimas, nuoseklias metrikas, bet sulėtina komandą būtent tada, kai ji nori greitai ką nors instrumentuoti skubiam klausimui atsakyti. Išspręskite įtampą derindami valdymo svorį su pasekme: leiskite komandoms instrumentuoti laisvai savo diagnostiniam naudojimui ir reikalaukite pilnos chartijos, atsakomybės ir patvirtinimo disciplinos tik tada, kai metrika kerta komandos ribą arba maitina vertinamąjį ar viešą naudojimą.

## Klausimai aptarti su komanda

1. **Ar kiekviena metrika, kertanti komandos ribą, turi įvardytą savininką ir ar tas savininkas atpažintų save kaip atskaitingą, jei šiandien paklaustume?** „Platformos komanda ją valdo“ nėra atsakymas; konkretus asmuo ar vaidmuo yra. Audituokite savo tarpkomandines metrikas ir patikrinkite, ar įvardytas savininkas, jei apskritai yra, iš tikrųjų žino, kad turi tą atsakomybę.

2. **Kur šiuo metu skaičiuojame tą pačią nominaliai vadinamą metriką dviem skirtingais būdais ir kiek laiko praleidome derindami nesutarimą?** Tai viena brangiausių ir dažniausių valdymo nesėkmių didelėse organizacijose, ir jos visiškai galima išvengti dokumentuotu vienu tiesos šaltiniu. Atneškite realų pavyzdį, jei turite, ir atsekite jo kainą.

3. **Kada paskutinį kartą išjungėme metriką ir kas paskatino tą sprendimą?** Organizacija, galinti apibūdinti tik tai, kaip prideda metrikas, bet ne kaip jas šalina, kaupia skydelių skolą. Jei negalite prisiminti išjungimo, ta nebuvimas pats yra atsakymas į šį klausimą.

4. **Ar mūsų valdymo procesas yra proporcingas pasekmei, ar kiekviena metrika patiria tokį pat peržiūros svorį nepriklausomai nuo statymų?** Pernelyg sunkus valdymas mažų statymų komandos metrikai lėtina darbą be saugumo naudos; pernelyg lengvas valdymas metrikai, maitinančiai viešą ataskaitą ar atlygio sprendimą, yra reali rizika. Suplanuokite savo dabartines metrikas pagal pasekmę ir sąžiningai patikrinkite proceso svorį.

5. **Kas nutinka metrikos atsakomybei, kai ją sukūręs asmuo keičia vaidmenį ar išeina?** Metrikų chartija, egzistuojanti tik vieno žmogaus galvoje, dingsta kartu su juo. Išbandykite tai pasirinkę metriką ir paklausę, ar naujas darbuotojas, vien iš rašytinės dokumentacijos, galėtų suprasti jos apibrėžtį, tiesos šaltinį ir paskirtį.

6. **Kaip sužinotume, ar metrikos apibrėžtis tyliai pasikeitė?** Pakeitimas, kaip skaičius apskaičiuojamas, nekeičiant jo pavadinimo ar nepaliekant pastabos istorijoje, yra beveik nematomas, kol kas nors palygina senus ir naujus duomenis ir randa nenuoseklumą, kurio negali paaiškinti. Aptarkite, ar jūsų metrikos šiandien turi kokią nors pakeitimų žurnalo formą.

## Sektorių perspektyva

**Startuolis.** Formalus valdymas paprastai yra perteklinis penkių žmonių komandai, kur visi jau žino, ką reiškia kiekvienas skaičius. Viena disciplina, kurią vis tiek verta anksti priimti, yra įvardyti vieną savininką kiekvienai metrikai raštu, nes tai kainuoja beveik nieką ir apsaugo nuo painiavos, kai pirmieji keli nauji darbuotojai prisijungia ir pradeda klausti, ką skaičius reiškia.

**Maža įmonė.** Valdymas čia dažniausiai reiškia pasirinkti ir laikytis vieno įrankio kaip tiesos šaltinio kiekvienai metrikai, o ne leisti skaičiuoklėms ir platformos įtaisytam skydeliui tyliai išsiskirti. Parašykite chartiją kaip vieną bendrą dokumentą, net neformalų, kad naujas darbuotojas galėtų sužinoti, ką skaičius reiškia, nesiklausinėdamas aplinkui.

**Didelė įmonė.** Čia valdymas užsidirba savo duoną. Standartizuokite apibrėžtis visuose verslo vienetuose, reikalaukite chartijos viskam, kas maitina vadovų rezultatų kortelę, ir įtraukite išjungimo peržiūrą į pasikartojantį valdymo periodiškumą, nes skydelių chaosas tokiu mastu greitai tampa brangus, tiek priežiūros kaina, tiek patikimumo praradimu, kai du padaliniai praneša prieštaringus skaičius apie tą patį dalyką.

**Valdžios sektorius.** Valdymas čia dažnai turi teisinę ar audito dimensiją: paskelbti veiklos rodikliai gali turėti atitikti įstatyminius ataskaitų reikalavimus, o apibrėžties pakeitimas gali turėti realių politinių pasekmių. Dokumentuokite metodiką viešai, įšaldykite apibrėžtis ataskaitiniais laikotarpiais, nebent pats pakeitimas viešai pagrindžiamas, ir traktuokite nepriklausomą metrikos apibrėžties, o ne tik jos dabartinės vertės auditą kaip nuolatinę valdymo praktiką.

## Pavyzdžiai

**Didelė įmonė.** Daugianacionalinė programinės įrangos bendrovė po įsigijimo integracijos atrado, kad jos du didžiausi verslo vienetai skirtingai apibrėžė „diegimų dažnį“: vienas skaičiavo kiekvieną įkėlimą į tarpinę aplinką, kitas tik gamybos išleidimus. Vadovybė daugiau nei metus lygino dviejų vienetų pristatymo veiklą naudodama skaičius, kurie iš tikrųjų nebuvo palyginami. Sprendimas buvo visos bendrovės metrikų valdymo taryba, kuri paskelbė vieną metrikų apibrėžčių žodynėlį (atspindėtą šios knygos 9.2 temoje), reikalavo, kad kiekviena komanda patvirtintų atitiktį, ir per vieną ketvirtį išjungė dviprasmiškas vietines apibrėžtis.

**Valdžios sektorius.** Nacionalinė statistikos tarnyba, atsakinga už skaitmeninių paslaugų veiklos skydelio skelbimą, nustatė, kad pasikeitęs „išspręsta per SLA“ skaičiavimas, tyliai atliktas inžinerijos komandos, taisančios tai, ką ji laikė klaida, pakeitė pagrindinį atitikties rodiklį keliais procentiniais punktais be jokios viešos pakeitimo dokumentacijos. Tarnyba įsteigė formalų pakeitimų kontrolės procesą bet kuriai metrikos apibrėžčiai, maitinančiai viešą ataskaitą: siūlomiems pakeitimams reikia dokumentuoto pagrindimo, prieš ir po palyginimo, paskelbto kartu su pakeitimu, ir įvardyto atskaitingo pareigūno patvirtinimo, uždarant spragą, leidusią ankstesniam pakeitimui praeiti nepastebėtam.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už valdymą yra išvengta derinimo kaina. Kiekviena valanda, praleista susitikime, kuriame dvi komandos ginčijasi, kieno skaičius teisingas, yra valanda, kurios būtų visiškai išvengusi disciplinuota valdyba, vienas tiesos šaltinis, įvardytas savininkas. Įmonės mastu ši kaina kaupiasi per dešimtis komandų ir gali sunaudoti tikrai reikšmingą vadovybės dėmesio dalį problemai, kurios būtų išvengusi vieno puslapio chartija metrikų rinkiniui.

Lengvos valdymo praktikos, chartijos, įvardyto savininko, periodinės peržiūros, bendra nuosavybės kaina yra kukli ir daugiausia išankstinė. Alternatyva, po metų didelės iniciatyvos atrasti, kad skaičiai, kuriais vadovybė pasitikėjo, niekada nebuvo iš tikrųjų palyginami, kainuoja drastiškai daugiau, tiek iššvaistyta analize, tiek patikimumo žala taisant viešą ar vidinį įrašą po fakto.

## Antišablonai ir spąstai

- **Komandos nuosavybė vietoj įvardyto asmens nuosavybės:** išsklaido atskaitomybę, kol niekas iš tikrųjų neprižiūri apibrėžties.
- **Lygiagretus tos pačios nominalios metrikos skaičiavimas:** garantuoja galutinį nesutarimą ir brangų derinimą.
- **Chartija, egzistuojanti tik kieno nors galvoje:** dingsta tą akimirką, kai tas asmuo keičia vaidmenį.
- **Metrikų programa, kuri tik prideda, niekada neišjungia:** sukuria skydelių chaosą, su kuriuo niekas negali veikti.
- **Vienodas valdymo svoris nepaisant pasekmės:** lėtina mažų statymų darbą ir nepakankamai saugo didelių statymų viešas ar su atlygiu susietas metrikas.
- **Tylūs apibrėžčių pakeitimai:** metrikos reikšmė pasislenka be pakeitimų žurnalo, o istoriniai palyginimai tyliai tampa negaliojantys.

## Brandos modelis

- **1 lygis, Pradinis:** Metrikos neturi formalių savininkų; apibrėžtys gyvena individualioje atmintyje ir tyliai nukrypsta tarp komandų.
- **2 lygis, Plėtojimas:** Kai kurios komandos rašo neformalią dokumentaciją savo metrikoms, tačiau nėra bendro chartijos formato ar tarpkomandinio nuoseklumo.
- **3 lygis, Standartizavimas:** Kiekviena metrika, kertanti komandos ribą, turi dokumentuotą chartiją, įvardytą savininką ir vieną sutartą tiesos šaltinį, vykdomą visoje organizacijoje.
- **4 lygis, Valdymas:** Pasikartojantis valdymo periodiškumas peržiūri metrikas dėl tolesnio aktualumo, išjungia tas, kurios nebeatperka savo kainos, ir sekia apibrėžčių pakeitimus su matoma istorija.
- **5 lygis, Orkestravimas:** Valdymas proporcingas pasekmei, kur įmanoma automatizuotas (metrikų katalogas, žymintis nedokumentuotas ar be savininko metrikas), ir organizacija gali pareikalavus parodyti bet kurio paskelbto skaičiaus visą kilmę.

## Idėjos diskusijai

1. Ar naujas darbuotojas vien iš dokumentacijos galėtų sužinoti, ką iš tikrųjų reiškia mūsų trys svarbiausios metrikos?
2. Kurias mūsų metrikas šiuo metu skirtingai skaičiuoja dvi skirtingos sistemos?
3. Kada paskutinį kartą išjungėme metriką ir kaip nusprendėme tai padaryti?
4. Ar mūsų valdymo procesas sunkesnis ten, kur pasekmė didžiausia, ar vienodas?
5. Kas, vardu, valdo vienintelę mūsų organizacijos svarbiausią viešą metriką?

## Pagrindinės išvados

- Kiekvienai metrikai reikia **vieno įvardyto savininko**, o ne komandos, ir **vieno tiesos šaltinio**, o ne lygiagretaus skaičiavimo.
- Parašykite trumpą, gyvą **metrikų chartiją** bet kuriam metrikų rinkiniui, kertančiam komandos ribą, nurodydami paskirtį, ne tikslus, atsakomybę ir peržiūros periodiškumą.
- **Išjungimas** yra tiek pat svarbi valdymo disciplina, kiek priėmimas; genėkite sąmoningai.
- Derinkite valdymo griežtumą su **pasekme**, o ne su metrikų skaičiumi: sunkesnis procesas viešoms, vertinamosioms ar su atlygiu susietoms metrikoms.
- Metrikos apibrėžtis gali tyliai nukrypti; sekite pakeitimus su matoma istorija, kad pasitikėjimas skaičiumi išgyventų darbuotojų kaitą.

## Šaltiniai ir papildoma literatūra

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data Governance Program*, autorius John Ladley (valdymo struktūros, taikomos metrikų programoms).
- *Measuring and Managing Performance in Organizations*, autorius Robert D. Austin (organizacinė disfunkcija aplink metrikų nuosavybę ir naudojimą).
- *Key Performance Indicators*, autorius David Parmenter (metrikų nuosavybė, apibrėžčių disciplina ir peržiūros periodiškumas).
- JAV Vyriausybės atskaitomybės tarnybos (GAO) gairės dėl veiklos matavimo ir GPRA modernizavimo akto: viešojo sektoriaus metrikų valdymas ir pakeitimų kontrolė.
