# 3.3 Veiklos rezultatų metrikos ir rezultatų tarpininkai

## Apžvalga ir motyvacija

**Veiklos rezultatai** (angl. Performance), SPACE raidė P (3.1 tema), yra dimensija, kurią dažniausiai painioja su aktyvumu, ir ta painiava yra būtent tai, ko užkirsti kelią egzistuoja ši tema. Veiklos rezultatai klausia, ar inžinieriaus ar komandos darbas iš tikrųjų sukūrė gerą [rezultatą](https://en.wikipedia.org/wiki/Outcome_(probability)): funkciją, kuri buvo pristatyta ir veikė, sistemą, kuri išliko patikima, pakeitimą, kuris pajudino verslo ar vartotojo metriką tinkama kryptimi. Aktyvumas (3.4 tema) klausia tik, kiek judesio įvyko. Komanda gali būti labai aktyvi ir prastai veikianti, nuolat pristatydama smulkius pakeitimus, kurie niekada nepajudina rezultato, o atvirkštinis atvejis yra lygiai taip pat galimas: komanda, pristatanti retai, bet kurios pakeitimai patikimai nusileidžia tiksliai kaip reikia.

Šios dimensijos sunkumas yra tas, kad rezultatas dažnai nėra priskirtinas vienam asmeniui ar net vienai komandai; programinės įrangos rezultatai kyla iš bendradarbiavimo, iš sprendimų, priimtų prieš mėnesius žmonių, kurie nuo to laiko perėjo į kitus projektus, iš rinkos sąlygų, kurių nė vienas inžinierius nekontroliuoja. SPACE tyrėjai tai pasakė aiškiai: veiklos rezultatai turėtų būti matuojami sistemos ar komandos lygiu naudojant kelis konverguojančius signalus, o ne redukuojami į vieną skaičių ir tikrai ne priskiriami individualiam inžinieriui izoliuotai. Ši tema rimtai priima tą nurodymą ir traktuoja individualaus veiklos rezultatų priskyrimo kaip spąstus, kurių reikia aktyviai vengti, o ne kaip nuorodą, kuria galima pasinaudoti, kai patogu.

Didelėms komandoms teisingas veiklos rezultatų matavimas yra tai, kas skiria metrikų programą, tikrai gerinančią rezultatus, nuo tos, kuri tik apdovanoja matomą užimtumą. Įmonių organizacijoms, lyginančioms veiklos rezultatus tarp daugelio komandų, reikia signalų, atsparių manipuliavimui per neapdorotą išvesties kiekį; valdžios organizacijoms, pagrindžiančioms technologijų investicijas priežiūros institucijoms, reikia parodyti, kad inžinerijos pastangos sukūrė tikrus rezultatus, o ne tik pristatė artefaktus, ir tai yra būtent 1.3 temos principas „rezultatai svarbiau už išvadą“, pritaikytas šiai konkrečiai dimensijai.

## Pagrindiniai principai

- **Veiklos rezultatai matuoja, ar darbas sukūrė gerą rezultatą, o ne kiek darbo įvyko.** Tai pagrindinis skirtumas nuo aktyvumo dimensijos.
- **Naudokite kelis konverguojančius signalus, niekada vieną veiklos rezultatų skaičių.** Joks atskiras tarpininkas nėra pakankamai patikimas stovėti vienas.
- **Matuokite komandos ar sistemos lygiu.** Individualus rezultato priskyrimas paprastai nepatikimas ir kviečia būtent tą manipuliavimą, nuo kurio ši knyga visur įspėja.
- **Kokybė yra veiklos rezultatų dalis, o ne atskiras rūpestis.** Darbas, kuris pristatytas, bet sugadina ką nors kita, iš tikrųjų neveikė gerai.
- **Veiklos rezultatų signalas be prie jo pririšto sprendimo yra dekoracija**, būtent pagal 1.1 temos bendrą principą, pritaikytą šiai dimensijai.

## Rekomendacijos

### Derinkite kelis konverguojančius signalus vietoj vieno veiklos rezultatų balo

Rinkite veiklos rezultatų įrodymus iš kelių šaltinių: pakeitimų nesėkmių dažnį (2.10 tema) ir defektų pabėgimo dažnį (5.1 tema) kokybei, diegimo rezultatus, susietus su faktišku funkcijų priėmimu (5.2 tema), ar darbas buvo svarbus, ir kokybinį kolegų ar vadovo komandos indėlio į strateginius tikslus įvertinimą kontekstui, kurio gryna metrika negali užfiksuoti. Nė vienas iš jų atskirai nėra patikimas; kartu, kai konverguoja į tą pačią išvadą, jie yra daug patikimesni nei bet kuris vienas skaičius.

### Matuokite komandos lygiu, priešinkitės individualiam priskyrimui

Programinės įrangos rezultatai retai yra vieno žmogaus darbo produktas; jie kyla iš dizaino sprendimų, peržiūros grįžtamojo ryšio, ankstesnio darbo žmonių, kurie gali būti jau išėję iš komandos, ir bendradarbiavimo per ribas. Rezultato priskyrimas vienam inžinieriui paprastai yra klaidingas tikslumas, ignoruojantis šią realybę ir sukuriantis stiprią paskatą individams saugoti nuopelnus, o ne laisvai bendradarbiauti, būtent toks paskatų iškraipymas, nuo kurio įspėja 1.2 tema.

### Įtraukite kokybę tiesiogiai į veiklos rezultatų apibrėžtį

Funkcija, pristatyta laiku, bet sukėlusi gamybos incidentų bangą, neveikė gerai, nors naivus tik išvesties vaizdas ją suskaičiuotų kaip pristatytą. Įtraukite pakeitimų nesėkmių dažnį, defektų pabėgimo dažnį ir po išleidimo incidentų duomenis tiesiogiai į tai, kaip vertinate veiklos rezultatus, o ne traktuokite kokybės kaip atskiro, atsieto rūpesčio, matuojamo tik šios knygos 4 ir 6 dalyse.

### Naudokite veiklos rezultatų duomenis investicijoms ir proceso sprendimams informuoti, o ne individų reitingams

Produktyvus veiklos rezultatų duomenų naudojimas yra spręsti, kur investuoti toliau (komanda, nuosekliai teikianti stiprius rezultatus, nusipelno daugiau išteklių ir autonomijos) ir kur tirti (komanda, kurios darbas nuosekliai nenusileidžia, nusipelno pagalbos, o ne kaltės, pagal 1.1 temos diagnostinį rėmą). Individų ar komandų konkurencinis reitingavimas veiklos rezultatų duomenimis kviečia būtent tą manipuliavimą ir moralės žalą, nuo kurių ši knyga įspėja, ir retai duoda geresnius rezultatus nei diagnostinis naudojimas.

### Būkite sąžiningi dėl priskyrimo ribų, ypač platformos ir palaikančioms komandoms

Komandų, kurios kuria bendrą infrastruktūrą, vidinius įrankius ar platformos galimybes (giminiškos knygos `software-engineering-guide` platformos inžinerijos tema tai aprėpia tiesiogiai), indėlis į rezultatus dažnai yra kelis žingsnius nutolęs nuo bet kurios vienos klientui skirtos metrikos. Matuokite šių komandų veiklos rezultatus per jų poveikį komandoms, kurias jos įgalina, jų platformos priėmimą, naudojančių komandų pranešamą trinties sumažėjimą, o ne primeskite netinkamą tiesioginio rezultato metriką darbui, kuris iš prigimties yra netiesioginis.

## Kompromisai: privalumai ir trūkumai

| Požiūris | Privalumai | Trūkumai |
| --- | --- | --- |
| Vienas veiklos rezultatų balas komandai | Paprasta pateikti ir palyginti | Klaidingas tikslumas; paslepia, kuris pagrindinis signalas iš tikrųjų nulėmė balą |
| Keli konverguojantys signalai | Patikimesni, atsparūs vienos metrikos manipuliavimui | Sunkiau apibendrinti vienu skaičiumi; reikia daugiau konteksto interpretuoti |
| Komandos lygio veiklos rezultatų matavimas | Atitinka, kaip programinės įrangos rezultatai iš tikrųjų atsiranda | Negali tiesiogiai atsakyti į klausimus apie individualų indėlį |
| Individualaus lygio veiklos rezultatų priskyrimas | Atrodo tiesiogiai veiksmingesnis peržiūroms | Paprastai klaidingas tikslumas; stipri manipuliavimo ir nuopelnų saugojimo rizika |

Pagrindinė įtampa yra **tikslumas prieš sąžiningumą**. Vieną veiklos rezultatų skaičių komandai, o dar blogiau, individui, lengva palyginti ir reitinguoti, bet tas tikslumas paprastai yra klaidingas, slepiantis tikrą netikrumą dėl priskyrimo ir kokybės už švariai atrodančios figūros. Išspręskite įtampą priimdami mažiau tvarkingą, kelių signalų paveikslą kaip sąžiningą ir priešindamiesi vadovybės ar veiklos peržiūros procesų spaudimui sugrąžinti jį į vieną, klaidingai tikslų balą.

## Klausimai aptarti su komanda

1. **Ar mūsų dabartinis veiklos rezultatų matavimas derina kelis konverguojančius signalus, ar remiasi vienu skaičiumi, kuris atrodo tikslesnis, nei yra?** Audituokite viską, ką dabar vadinate „veiklos rezultatų metrika“, ir patikrinkite, kiek nepriklausomų, konverguojančių signalų iš tikrųjų į ją patenka.

2. **Ar kada nors priskyrėme komandos ar individo veiklos rezultatus nepaisydami bendradarbiavimo, tarpkomandinės prigimties, kaip rezultatas iš tikrųjų atsirado?** Pasirinkite neseną sėkmės istoriją ir atsekite, kiek ji priklausė nuo žmonių, sprendimų ar ankstesnio darbo už nuopelnais pripažintos komandos ar individo ribų.

3. **Ar mūsų veiklos rezultatų matavimas apima kokybę, ar tik pristatymo greitį ir išvesties kiekį?** Pristatyta funkcija, vėliau sukėlusi reikšmingų gamybos incidentų, neturėtų būti vertinama kaip aukšti veiklos rezultatai; patikrinkite, ar jūsų dabartinis matavimas iš tikrųjų pagautų šį atvejį.

4. **Kaip matuojame platformos ar palaikančių komandų, kurių indėlis į rezultatus yra netiesioginis, veiklos rezultatus?** Jei sąžiningas atsakymas yra „nelabai gerai“, tą spragą verta įvardyti ir spręsti tiesiogiai, o ne palikti tas komandas faktiškai nematuojamas ar nesąžiningai matuojamas klientui skirtomis rezultatų metrikomis, kurios netinka jų darbui.

5. **Ar veiklos rezultatų duomenys kada nors buvo naudojami individams konkurenciškai reitinguoti, formaliai ar neformaliai?** Šis nuokrypis, panašus į pasitenkinimo duomenų riziką 3.2 temoje, kenkia ir duomenų sąžiningumui, ir komandos norui bendradarbiauti atvirai.

6. **Kai mūsų konverguojantys signalai nesutampa, pavyzdžiui, didelis pristatymo greitis, bet augantis defektų dažnis, ką darome išvadą ir ar mūsų procesas gerai tvarko šį nesutapimą?** Signalų nesutapimas pats savaime yra vertinga informacija; aptarkite, ar jūsų komanda šiuo metu traktuoja jį kaip triukšmą, kurį reikia ignoruoti, ar kaip tikrą išvadą, verta tyrimo.

## Sektorių perspektyva

**Startuolis.** Veiklos rezultatai paprastai matomi tiesiogiai: ar funkcija veikė, ar klientai ją priėmė, ar metrika pajudėjo. Formalus kelių signalų matavimas dažnai nereikalingas tokiu mastu; rizika vietoj to yra per greitai priskirti sėkmę ar nesėkmę vienam asmeniui sparčiai judančioje, labai bendradarbiaujančioje mažoje komandoje, kur nuopelnai ir kaltė retai priklauso tik vienam asmeniui.

**Maža įmonė.** Derinkite bet kokius jau turimus pristatymo ir kokybės duomenis (2.10 tema, 5.1 tema) su tiesiogiu, sąžiningu pokalbiu apie tai, ar neseniai atliktas darbas iš tikrųjų padėjo verslui, o ne kurkite formalų kelių signalų instrumentavimą, kurio neturite pajėgumų prižiūrėti.

**Didelė įmonė.** Čia komandos lygio, kelių signalų matavimo disciplina užsidirba savo investiciją, nes spaudimas sumažinti veiklos rezultatus iki vieno palyginamo skaičiaus per dešimtis komandų čia stipriausias, o klaidingo tikslumo žala kaupiasi per visos organizacijos išteklių skyrimo sprendimus. Aiškiai atsispirkite tam spaudimui ir sukurkite kelių signalų argumentą, kodėl tai svarbu.

**Valdžios sektorius.** Parodymas, kad inžinerijos investicija sukūrė tikrus rezultatus, o ne tik pristatė artefaktus, dažnai yra pagrindinis klausimas, kurį uždavinėja priežiūros institucija. Kelių signalų veiklos rezultatų matavimas, aiškiai susietas su rezultatų metrikomis (5.3 tema), o ne tik pristatymo tarpininkais, duoda daug stipresnį, ginamesnį atsakymą nei vien aktyvumo ar pristatymo skaičius.

## Pavyzdžiai

**Didelė įmonė.** Mažmeninės prekybos technologijų bendrovės vadovybė neformaliai reitingavo inžinerijos komandas pagal užbaigtus istorijų taškus per sprintą, traktuodama tai kaip veiklos rezultatų tarpininką. Priėmusi kelių signalų požiūrį, derinantį pristatymo duomenis, pakeitimų nesėkmių dažnį ir po išleidimo funkcijų priėmimą, vadovybė nustatė, kad komanda su aukščiausiu istorijų taškų užbaigimo dažniu turėjo žemiausią funkcijų priėmimo dažnį bendrovėje: jie pristatinėjo greitai, bet kūrė dalykus, kurių klientai nenaudojo. Šios komandos veiksmų plano prioritetų perskirstymas pagal pilnesnį veiklos rezultatų paveikslą, o ne klaidinantį vieno skaičiaus reitingą, per vieną ketvirtį nukreipė didelį inžinerinį pajėgumą į didesnio poveikio darbą.

**Valdžios sektorius.** Nacionalinės mokesčių agentūros inžinerijos programa turėjo parodyti priežiūros komitetui, kad didelė sistemų investicija pagerino veiklos rezultatus, o ne tik pristatė sutartą apimtį. Užuot pranešusi vien istorijų taškų ar etapų užbaigimą, programa pateikė konverguojantį signalų rinkinį: sumažėjusį apdorojimo klaidų dažnį, sumažėjusį medianinį apdorojimo laiką ir padidėjusį sėkmingo savitarnos užbaigimo dažnį, visus susietus su konkrečiais pristatytais sistemos komponentais. Kelių signalų, rezultatais pagrįsta pristatymo forma patenkino komiteto patikrinimą taip, kaip paprasta ataskaita „pristatyta pagal grafiką“ iš ankstesnės programos nepavyko tai padaryti ankstesniais metais.

## Verslo pagrindimas: motyvacija, ROI ir TCO

Grąža už veiklos rezultatų matavimą per konverguojančius, rezultatais pagrįstus signalus, o ne klaidingo tikslumo vieną skaičių, yra geresni išteklių skyrimo sprendimai: organizacija, matanti, kurių komandų darbas iš tikrųjų judina rezultatus, gali investuoti toliau ten, kur svarbu, ir tirti ten, kur ne, o ne apdovanoti tą komandą, kuri atsitiktinai atrodo labiausiai užimta. Aukščiau pateiktas mažmenos pavyzdys yra tipiškas: klaidinantis vieno skaičiaus reitingas buvo nukreipęs investicijų dėmesį toliau nuo tos vietos, kur jis iš tikrųjų būtų padėjęs.

Bendra nuosavybės kaina yra didesnė nei vienos metrikos požiūrio, nes reikalauja derinti duomenis iš kelių šaltinių (pristatymo, kokybės, rezultatų) ir priešintis organizaciniam spaudimui sugrąžinti paveikslą į vieną palyginamą skaičių. Verta mokėti šią kainą, nes alternatyva, klaidingai tikslus vienas balas, aktyviai klaidina išteklių skyrimo sprendimus, kuriems informuoti skirti veiklos rezultatų duomenys.

## Antišablonai ir spąstai

- **Aktyvumo painiojimas su veiklos rezultatais:** dažniausia klaida, kurios užkirsti kelią sukurta ši dimensija.
- **Individualus veiklos rezultatų priskyrimas bendradarbiavimo, tarpkomandiniams rezultatams:** paprastai klaidingas tikslumas, atgrasantis nuo bendradarbiavimo.
- **Kokybės neįtraukimas į veiklos rezultatų apibrėžtį:** apdovanoja darbą, kuris pristatytas, bet sugadina ką nors kita.
- **Tiesioginio rezultato metrikos primetimas platformos ar palaikančioms komandoms:** matuoja netinkamą dalyką darbui, kuris iš prigimties yra netiesioginis.
- **Kelių konverguojančių signalų sugrąžinimas į vieną klaidingai tikslų skaičių dėl organizacinio spaudimo:** praranda sąžiningumą, kurį kelių signalų požiūris buvo sukurtas suteikti.
- **Veiklos rezultatų duomenų naudojimas individams konkurenciškai reitinguoti:** kenkia ir duomenų sąžiningumui, ir komandos bendradarbiavimui.

## Brandos modelis

- **1 lygis, Pradinis:** Veiklos rezultatai painiojami su aktyvumu ar išvesties kiekiu, matuojami vienu, netirtu skaičiumi.
- **2 lygis, Plėtojimas:** Kai kurie kokybės signalai svarstomi kartu su išvestimi, bet nėra nuoseklaus kelių signalų požiūrio, o individualus priskyrimas vis dar vyksta neformaliai.
- **3 lygis, Standartizavimas:** Veiklos rezultatai matuojami komandos lygiu naudojant kelis konverguojančius signalus, įskaitant kokybę, nuosekliai visoje organizacijoje.
- **4 lygis, Valdymas:** Konverguojančių signalų nesutapimas aktyviai tiriamas; platformos ir palaikančios komandos turi tinkamai netiesioginius veiklos rezultatų matus, tinkančius jų faktiniam darbui.
- **5 lygis, Orkestravimas:** Veiklos rezultatų duomenys tiesiogiai informuoja išteklių skyrimo ir investicijų sprendimus, o organizacija gali nurodyti konkrečius perskirstymo sprendimus, kuriuos įgalino kelių signalų vaizdas ir kuriuos vieno skaičiaus vaizdas būtų praleidęs.

## Idėjos diskusijai

1. Kurį vieną skaičių šiuo metu naudojame kaip veiklos rezultatų tarpininką ir turėtume jį atsisakyti konverguojančio rinkinio naudai?
2. Ar kada nors priskyrėme rezultatą netinkamai komandai ar asmeniui, nes priskyrimas buvo neaiškus?
3. Kaip šiuo metu matuojame platformos ar palaikančios komandos veiklos rezultatus?
4. Kaip atrodytų, jei kitą ketvirtį mūsų konverguojantys signalai vienas kitam prieštarautų?
5. Kur istorijų taškų ar pristatymo skaičiaus reitingas nukreipė mūsų investicijų dėmesį ne ten?

## Pagrindinės išvados

- Veiklos rezultatai matuoja, ar darbas sukūrė **gerą rezultatą**, o ne kiek judesio įvyko; nepainiokite jų su aktyvumu (3.4 tema).
- Naudokite **kelis konverguojančius signalus**, niekada vieno veiklos rezultatų skaičiaus, ir būkite įtarūs dėl klaidingo tikslumo.
- Matuokite **komandos ar sistemos lygiu**; individualus rezultato priskyrimas paprastai nepatikimas ir kenkia bendradarbiavimui.
- **Kokybė yra veiklos rezultatų dalis**, o ne atskiras, atsietas rūpestis.
- Suteikite platformos ir palaikančioms komandoms **tinkamai netiesioginius** veiklos rezultatų matus, užuot primetę netinkamą tiesioginio rezultato metriką jų darbui.

## Šaltiniai ir papildoma literatūra

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, „The SPACE of Developer Productivity“, *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, autoriai Nicole Forsgren, Jez Humble ir Gene Kim (rezultatais pagrįstas veiklos rezultatų matavimas).
- *Team Topologies*, autoriai Matthew Skelton ir Manuel Pais (platformos ir palaikančių komandų struktūros ir kaip matuoti jų indėlį).
- *Measuring and Managing Performance in Organizations*, autorius Robert D. Austin (klaidingo tikslumo veiklos rezultatų metrikų rizikos).
