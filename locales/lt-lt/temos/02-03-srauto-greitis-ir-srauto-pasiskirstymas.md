# 2.3 Srauto greitis ir srauto pasiskirstymas

## Apžvalga ir motyvacija

**Srauto greitis** (angl. flow velocity) yra per tam tikrą laikotarpį užbaigtų srauto elementų (2.2 tema) skaičius, Srauto sistemos [pralaidumo](https://en.wikipedia.org/wiki/Throughput) matas. **Srauto pasiskirstymas** (angl. flow distribution) yra kiekvieno srauto elemento tipo, funkcijų, defektų, rizikos ir skolos, dalis tarp elementų, užbaigtų tuo pačiu laikotarpiu. Šios dvi metrikos sukurtos skaityti kartu: vien greitis atsako „kiek pristatėme“, o vien pasiskirstymas atsako „kokio tipo tai buvo darbas“, bet nė vienas klausimas nedaug reiškia be kito. Komanda gali padidinti savo greitį, kai jos pasiskirstymas tyliai pasislenka nuo funkcijų link defektų taisymo, o tai atrodo kaip pagreitėjimas greičio diagramoje ir iš tikrųjų yra mažėjančios kokybės simptomas.

Šis poravimas yra ta pati disciplina, kurios 1.2 tema prašo iš kiekvienos šios knygos metrikų šeimos: niekada nepateikti greičio skaičiaus be apsauginės tvoros, rodančios, kiek tas greitis kainavo. Srauto greitis yra tiesioginiausias šios dalies pralaidumo metrikos apibendrinimas, dvasia artimesnis diegimų dažniui (2.10 tema) nei bet kuris kitas vienas šios knygos skaičius, bet atsižvelgiantis į elemento tipą taip, kaip diegimų dažnis niekada nebuvo. Diegimų dažnis pasako, kaip dažnai kodas pasiekia gamybą; srauto greitis, suporuotas su pasiskirstymu, pasako, kaip dažnai vertė pasiekia gamybą ir kokia tai vertė.

Didelėms komandoms, valdančioms daug lygiagrečių vertės srautų, šis poravimas atskleidžia modelį, kurį vienas pralaidumo skaičius visiškai paslepia: vertės srautą, kurio greitis atrodo sveikas, kai jo pasiskirstymas tyliai nuslinko link beveik gryno funkcijų darbo, tyliai badaujant skolos ir rizikos pajėgumus, kuriems 2.2 tema įspėjo reikalinga sąmoninga apsauga. Įmonių organizacijos, lyginančios pralaidumą tarp produktų linijų, ir valdžios agentūros, pranešančios apie pristatymo išvestį priežiūros institucijoms, abi reikalauja šio poravimo, kad nesupainiotų neapdorotos išvesties su tikra, tvaria pažanga.

## Pagrindiniai principai

- **Greitis be pasiskirstymo paslepia, kas iš tikrųjų buvo pristatyta.** Augantis elementų skaičius nieko nesako apie tai, ar tas skaičius sveikas, apeitas ar tyliai pakrypęs link lengviausio turimo darbo.
- **Pasiskirstymas be greičio paslepia mastą.** Sveikai atrodantis procentinis padalijimas mažai reiškia, jei nežinote ir kiek viso darbo jis atspindi.
- **Dvi metrikos turi būti pateikiamos kartu, visada.** Tai tiesioginis 1.2 temos apsauginių tvorų poravimo principo taikymas konkrečiai srauto duomenims.
- **Greitis pažeidžiamas to paties pakeitimo manipuliavimo kaip bet kuri elementų skaičiaus metrika.** Sunkaus darbo skaidymas į daug mažų, lengvų elementų išpučia skaičių nepristatant proporcingai daugiau vertės.
- **Sveikas pasiskirstymas priklauso nuo konteksto, o ne yra fiksuotas tikslas.** 2.2 tema aprėpia tai išsamiai; greitis ir pasiskirstymas visada turėtų būti aiškinami pagal tikslą, kurį implikuoja kontekstas.

## Rekomendacijos

### Pateikite srauto greitį kaip tendencijos liniją, niekada ne vieno laikotarpio skaičių

Vieno laikotarpio elementų skaičius yra triukšmingas ir lengvai klaidingai skaitomas. Nubraižykite srauto greitį per kelis iš eilės einančius laikotarpius ir žiūrėkite į tendenciją, o ne į bet kurį vieną duomenų tašką, ta pati disciplina, kurią 1.6 tema rekomenduoja bet kuriai laiko eilutės metrikai, linkusiai į natūralią variaciją.

### Niekada nepateikite srauto greičio be jo pasiskirstymo šalia

Traktuokite tai kaip griežtą taisyklę bet kuriam skydeliui ar ataskaitai, o ne kaip pageidautiną dalyką. Vienas pats rodomas greičio grafikas kviečia būtent tą klaidingą skaitymą, nuo kurio ši tema prasideda: augantį pralaidumą, kuris iš tikrųjų yra augančios pakartotinio darbo ar lengvo funkcijų darbo dalies, išstumiančios skolos ir rizikos pajėgumus, rezultatas. Visada padėkite abu į tą patį vaizdą.

### Svertinkite greitį pagal dydį ar sudėtingumą, kai elementų dydžiai labai skiriasi

Neapdorotas elementų skaičius traktuoja vienos eilutės konfigūracijos pakeitimą ir kelių savaičių architektūrinę migraciją kaip lygiaverčius, o tai kviečia tą patį pakeitimo manipuliavimą, kurį ši knyga jau įvardijo diegimų dažniui (2.10 tema): sunkaus darbo skaidymas į daug mažų elementų išpučia skaičių nepristatant proporcingai daugiau. Kur elementų dydžiai labai skiriasi, svertinkite greitį grubiu dydžio ar sudėtingumo įverčiu arba sekite vidutinį elemento dydį šalia neapdoroto skaičiaus, kad mažėjantis vidutinis dydis šalia augančio skaičiaus būtų matomas, o ne paslėptas.

### Stebėkite srauto pasiskirstymo nuokrypį, o ne tik dabartinį vaizdą

Naudingiausias srauto pasiskirstymo signalas retai yra šio laikotarpio tikslūs procentai; tai pokyčio kryptis per kelis laikotarpius. Pastovų nuokrypį, funkcijos kyla, o skola ir rizika tyliai traukiasi, verta iškelti suinteresuotiesiems asmenims gerokai prieš tai, kai jis tampa tos kokybės ar saugumo problemos rūšimi, apie kurią 2.2 tema įspėja, kad ji nematomai kaupiasi esant funkcijų gamyklos modeliui.

### Lyginkite srauto greitį tarp vertės srautų tik su tikra priežiūra

Du vertės srautai su skirtingu elementų detalumu, skirtingais komandų dydžiais ar skirtingomis produkto fazėmis nėra tiesiogiai palyginami vien pagal neapdorotą greitį, ta pati sąžiningumo problema, kurią 2.10 tema įvardija diegimų dažniui tarp komandų. Naudokite greitį pirmiausia vertės srauto savo tendencijai, ir bandykite palyginimą tarp vertės srautų tik patvirtinę tikrai palyginamas elementų apibrėžtis ir detalumą.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Tik neapdorotas elementų skaičiaus greitis | Paprasta apskaičiuoti ir paaiškinti | Pažeidžiamas pakeitimo manipuliavimo; paslepia, kokia vertė pristatyta |
| Greitis, suporuotas su pasiskirstymu | Rodo ir mastą, ir vertės mišinį kartu | Reikalauja drausmingo srauto elementų klasifikavimo (2.2 tema), kad būtų prasmingas |
| Pagal dydį svertinamas greitis | Atsparus pakeitimo manipuliavimui dėl elementų dydžio skaidymo | Reikalauja nuoseklaus, sutarto dydžio nustatymo metodo visoje komandoje |
| Greičio palyginimas tarp vertės srautų | Naudingas portfelio lygio investicijų sprendimams | Lengvai nesąžiningas, nepatvirtinus tikrai palyginamų elementų apibrėžčių |

Pagrindinė įtampa yra **paprastumas prieš atsparumą manipuliavimui**. Neapdorotas elementų skaičius yra lengviausias skaičius apskaičiuoti ir paaiškinti, bet taip pat lengviausias išpūsti skaidant sunkų darbą į daug mažų dalių. Išspręskite įtampą išlaikydami pagrindinę metriką paprastą, neapdorotą greitį, suporuotą su pasiskirstymu, ir rezervuodami svėrimą pagal dydį vertės srautams, kuriuose elementų dydžiai žinomai skiriasi tiek, kad paprastas skaičius tapo aktyviai klaidinantis.

## Klausimai aptarti su komanda

1. **Kai pranešame srauto greitį, ar srauto pasiskirstymas visada rodomas šalia, ar greitis kartais stovi vienas?** Greičio skaičius be jo pasiskirstymo yra nepilnas paveikslas pagal pačios šios temos pagrindinį principą. Patikrinkite savo faktinius skydelius ir ataskaitas dėl šios spragos.

2. **Ar mūsų vidutinis elemento dydis pasikeitė kartu su augančiu greičiu ir ar žinotume, jei būtų pasikeitęs?** Mažėjantis vidutinis dydis šalia augančio skaičiaus yra konkretus pakeitimo manipuliavimo, pritaikyto srauto elementams, parašas. Paimkite faktinius duomenis, o ne darykite prielaidą, kad modelio nėra.

3. **Ar kada nors lyginome savo greitį su kitos komandos, nepatvirtinę, kad mūsų elementų apibrėžtys ir detalumas tikrai atitinka?** Nesąžiningas palyginimas čia gali spausti komandą manipuliuoti savo pačios skaičiais vien tam, kad atrodytų palyginama, atkartojant tą pačią riziką, kurią ši knyga jau įvardijo diegimų dažniui.

4. **Ar mūsų srauto pasiskirstymas per pastaruosius kelis laikotarpius nukrypo viena kryptimi ir ar kas nors tai nusprendė sąmoningai?** Lėtą nuokrypį lengva praleisti laikotarpis po laikotarpio. Nubraižykite kelis laikotarpius kartu ir sąžiningai ieškokite tendencijos, prieš darydami prielaidą, kad dabartinis padalijimas stabilus.

5. **Jei kas nors norėtų išpūsti mūsų srauto greitį nedarydamas daugiau tikro darbo, koks yra lengviausias būdas tai padaryti ir ar mūsų dabartinė ataskaita tai pagautų?** Pereikite konkrečią sunkių elementų skaidymo į lengvus mechaniką ir aptarkite, ar jūsų skydelis iš tikrųjų atskleistų tą modelį.

6. **Ar mūsų greičio ir pasiskirstymo skaičiai kada nors pasiekia verslo suinteresuotuosius asmenis kartu, ar aukštyn keliauja tik greičio antraštė?** Poravimo principas apsaugo nuo klaidingo skaitymo tik tada, jei abi pusės iš tikrųjų matomos žmonių, priimančių sprendimus iš duomenų.

## Sektorių perspektyva

**Startuolis.** Srauto greitį tokiu mastu paprastai lengva sekti neformaliai, nes visa komanda jau turi apytikrį pralaidumo pojūtį. Naudinga disciplina yra poruoti jį su pasiskirstymu net neformaliai, kad steigėjas nepainiotų augančio bilietų uždarymo skaičiaus su tikra funkcijų pažanga, kai skaičiuje iš tikrųjų dominuoja ankstyvos stadijos klaidų taisymas.

**Maža įmonė.** Sekite greitį ir pasiskirstymą kartu iš bet kokio lengvo įrankio, kurį jau naudojate srauto elementų klasifikavimui (2.2 tema); specialios analitikos platformos tokiu mastu nereikia. Įprotis visada žiūrėti į juos greta yra svarbesnis nei bet koks įrankių sudėtingumas.

**Didelė įmonė.** Greičio palyginimas tarp vertės srautų yra viliojantis tokiu mastu portfelio lygio prioritetams nustatyti, ir tai taip pat yra ten, kur sąžiningumo rizika didžiausia, nes skirtingos produktų linijos teisėtai turi labai skirtingą elementų detalumą. Investuokite į palyginamų apibrėžčių patvirtinimą, prieš naudodami greičio palyginimus investicijų sprendimams tarp komandų pagrįsti.

**Valdžios sektorius.** Srauto greitis, suporuotas su pasiskirstymu, suteikia viešojo sektoriaus technologijų vadovui daug stipresnę įrodymų bazę pranešant apie pristatymo išvestį priežiūros institucijoms nei vien neapdorotas pralaidumas, nes jis gali parodyti ne tik kiek buvo pristatyta, bet ir kad mišinys atspindi sąmoningą, ginamą paskirstymą tarp naujo funkcionalumo, defektų šalinimo ir rizikos valdymo.

## Pavyzdžiai

**Didelė įmonė.** Programinės įrangos tiekėjo platformos komanda tris iš eilės ketvirčius pranešė apie nuolat augantį srauto greitį, tendenciją, kurią vadovybė šventė kaip pristatymo pagreitėjimą. Atidesnis žvilgsnis į srauto pasiskirstymą, paprašytas tik po kliento eskalacijos dėl pasikartojančių klaidų, atskleidė, kad „funkcijų“ dalis to augančio greičio per tą patį laikotarpį iš tikrųjų nukrito nuo 70 % iki 45 %, o defektų taisymo elementai užpildė spragą. Komanda pristatė daugiau elementų, bet mažėjanti jų dalis buvo nauja vertė; likusi buvo pakartotinis darbas, kurį vien greičio diagrama visiškai užtemdė.

**Valdžios sektorius.** Nacionalinės statistikos agentūros duomenų platformos komanda sekė srauto greitį kaip pagrindinę pristatymo metriką metinei ataskaitai savo priežiūros tarybai. Kai tarybos narys paklausė, kokią to greičio dalį sudarė nauja viešai matoma galimybė, komanda atrado, kad niekada nebuvo išskaidžiusi skaičiaus pagal srauto elemento tipą ir negalėjo atsakyti tiesiogiai. Agentūra vėliau priėmė suporuotą greičio ir pasiskirstymo ataskaitų teikimą, kuris atskleidė, kad rizikos ir atitikties darbas, varomas naujo duomenų apsaugos reglamento, teisėtai sunaudojo augančią pajėgumų dalį, ginamą paskirstymą, kurį taryba lengvai priėmė, kai jis buvo parodytas aiškiai, o ne paliktas numanomas nepaaiškintame greičio kritime.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už greičio poravimą su pasiskirstymu yra sąžiningesnė, ginamesnė pristatymo išvesties ataskaita nei bet kuris skaičius duoda vienas. Aukščiau pateiktas programinės įrangos tiekėjo pavyzdys, atradęs, kad augantis greitis iš tikrųjų atspindėjo mažėjančią funkcijų išvestį, yra būtent tokio klaidingo skaitymo rūšis, kurios šis poravimas apsaugo, o to modelio pagavimas anksti yra daug pigesnis nei atradimas tik tada, kai klientui matoma kokybės problema priverčia klausti.

Bendra nuosavybės kaina yra minimali, kai srauto elementų klasifikavimas (2.2 tema) jau yra įdiegtas: pasiskirstymas yra paprastas jau suklasifikuotų elementų agregavimas, o drausmė rodyti abi metrikas kartu yra ataskaitų teikimo konvencija, o ne techninė investicija. Didžioji dalis šios temos rekomendacijų kainos jau buvo sumokėta, kai organizacija pirmiausia priėmė sąžiningą srauto elementų klasifikavimą.

## Antišablonai ir spąstai

- **Srauto greičio pateikimas be pasiskirstymo:** manipuliavimo vektorius, esantis šios temos širdyje. Komanda, spaudžiama pristatymo, gali padidinti elementų skaičių teikdama pirmenybę mažam, lengvam funkcijų darbui ir vengdama sunkesnių skolos, rizikos ar defektų elementų arba skaidydama didelius elementus į daug mažų, o vienas pats rodomas greičio grafikas bus skaitomas kaip pagreitėjimas, o ne faktinis pristatomų dalykų pokytis. Apsauginė tvora yra ta pati poravimo disciplina, kurios 1.2 tema prašo visoje šioje knygoje: niekada nerodykite greičio be pasiskirstymo ir periodiškai tikrinkite vidutinį elemento dydį šalia skaičiaus, kad pagautumėte būtent skaidymą.
- **Greičio palyginimas tarp vertės srautų su skirtingu elementų detalumu:** sukuria nesąžiningą, klaidinantį palyginimą.
- **Vieno laikotarpio pasiskirstymo traktavimas kaip stabilaus:** praleidžia lėtą, prasmingą nuokrypį, kurį atskleidžia tik tendencijos vaizdas.
- **Leisti tik greičio antraštei pasiekti verslo suinteresuotuosius asmenis:** atsisako visos poravimo principo apsauginės vertės.
- **Vidutinio elemento dydžio ignoravimas švenčiant augantį greitį:** praleidžia konkretų pakeitimo manipuliavimo parašą.
- **Greičio tikslo nustatymas be nuorodos į pasiskirstymą:** kviečia būtent tą manipuliavimą, nuo kurio ši tema įspėja vardu.

## Brandos modelis

- **1 lygis, Pradinis:** Srauto greitis, jei sekamas, pranešamas vienas be pasiskirstymo duomenų, ir niekas netikrino dėl pakeitimo manipuliavimo.
- **2 lygis, Plėtojimas:** Kai kurios komandos seka pasiskirstymą, bet jis nenuosekliai poruojamas su greičiu ataskaitose ar peržiūrimas kaip tendencija.
- **3 lygis, Standartizavimas:** Greitis ir pasiskirstymas visada pranešami kartu, žiūrimi kaip tendencijos, su stebimu vidutiniu elemento dydžiu, kad būtų pagautas pakeitimo manipuliavimas.
- **4 lygis, Valdymas:** Pasiskirstymo nuokrypis tiriamas proaktyviai, kol jis netapo kokybės ar saugumo problema, o greičio palyginimai tarp vertės srautų atliekami tik patvirtinus tikrai palyginamas elementų apibrėžtis.
- **5 lygis, Orkestravimas:** Greitis ir pasiskirstymas tiesiogiai informuoja portfelio lygio investicijų sprendimus, o organizacija gali nurodyti konkrečius atvejus, kai pasiskirstymo nuokrypis buvo pagautas ir ištaisytas, kol jis nesukėlė matomo gedimo.

## Idėjos diskusijai

1. Ar mūsų srauto greičio ataskaitos visada apima pasiskirstymą, ar kada nors rodėme vieną be kito?
2. Ar mūsų vidutinis srauto elemento dydis neseniai pasikeitė kartu su greičio pokyčiu?
3. Ar žinotume, jei mūsų srauto pasiskirstymas pastoviai nukrypo per pastaruosius kelis ketvirčius?
4. Ko prireiktų, kad kas nors išpūstų mūsų greitį nepristatydamas daugiau tikros vertės, ir ar pastebėtume?

## Pagrindinės išvados

- **Srauto greitis** matuoja pralaidumą; **srauto pasiskirstymas** matuoja, kokį darbą tas pralaidumas atspindi. Pateikite juos kartu, visada.
- Šis poravimas yra tiesioginis 1.2 temos **apsauginės tvoros principo** taikymas: niekada nerodykite greičio skaičiaus be konteksto, kiek jis kainavo.
- Pagrindinis šios temos manipuliavimo vektorius yra **greičio pateikimas vieno**, kuris gali paslėpti poslinkį link lengvo funkcijų darbo ar elementų skaidymo, išpučiančio skaičių nepristatant proporcingos vertės.
- **Pasiskirstymo nuokrypis** geriausiai matomas kaip tendencija per kelis laikotarpius, o ne bet kurio vieno laikotarpio vaizde.
- **Greičio palyginimams tarp vertės srautų** reikia tikrai palyginamų elementų apibrėžčių, kad jie būtų sąžiningi; be jų jie labiau klaidina nei informuoja.

## Šaltiniai ir papildoma literatūra

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
