# 2.4 Čas toka in obremenitev toka

## Pregled in motivacija

**Čas toka** je skupni pretekli čas od trenutka, ko element toka (tema 2.2)
vstopi v tok vrednosti, do trenutka, ko je dostavljen, in meri odzivnost po
celotni poti od prepoznane poslovne potrebe do stranke, ki prejme vrednost.
**Obremenitev toka** je skupno število elementov toka, ki so v kateremkoli
trenutku aktivni ali čakajo v toku vrednosti, ime okvira Flow za to, kar tema
2.5 imenuje delo v teku. To sta metriki okvira Flow, ki se najbolj neposredno
povezujeta z matematiko čakalnih vrst, ker obremenitev toka s časom toka ne le
korelira, temveč ga matematično določa.

To razmerje je **[Littlov zakon](https://en.wikipedia.org/wiki/Little%27s_law)**,
dokaz iz teorije čakalnih vrst (v celoti ga obravnava tema 2.7), ki pravi, da je
povprečno število elementov v stabilnem sistemu enako povprečni stopnji
prihajanja, pomnoženi s povprečnim časom, ki ga vsak element preživi v sistemu.
Uporabljeno tukaj: obremenitev toka je enaka stopnji prihajanja krat čas toka. To
je najkoristnejše dejstvo te teme, ker argument, ki je bil prej kvalitativen,
»preobremenjeni smo, stvari trajajo predolgo«, spremeni v dokazljiv,
kvantitativen argument, ki ga poslovni vodja ne more zlahka odpraviti: če
obremenitev toka narašča, stopnja prihajanja pa ostaja ravna, bo čas toka
matematično zagotovo naraščal, ne le verjetno.

Za velike ekipe je to pogosto najprepričljivejša številka v vsem okviru. Poslovni
vodja, ki se upira zavračanju novega dela, ker se zdi vsaka prošnja posamično
upravičena, bo pogosto sprejel, da preobremenitev toka dokazljivo upočasni vsak
element v njem, ko se obremenitev spremlja in je razmerje s časom toka prikazano
neposredno namesto abstraktno argumentirano. Velika podjetja z veliko hkratnimi
strateškimi pobudami in javni programi z desetinami vzporednih delovnih tokov se
opirajo na ta dokaz, ne le na intuicijo za njim, da utemeljijo zavrnitev začetka
več dela naenkrat.

## Ključna načela

- **Obremenitev toka po Littlovem zakonu matematično določa čas toka.** To ni
  korelacija; je dokaz, ki drži za vsak stabilen tok vrednosti.
- **Čas toka zajema ves tok vrednosti, ne le inženirstva.** Začne se, ko je
  poslovna potreba prepoznana, ne, ko delo prevzame inženirstvo, kar nato
  dalje razčlenjuje cycle time iz teme 2.6.
- **Rastoča obremenitev je najzgodnejši opozorilni znak rastočega časa toka.**
  Ker je razmerje dokazljivo, lahko obremenitev spremljate kot vodilni kazalnik,
  namesto da jo odkrijete šele, ko se čas toka že poslabša.
- **Vstopna točka toka vrednosti mora biti določena in dokumentirana.** Kje se
  začne ura časa toka, je definicijska izbira, izpostavljena istemu tveganju
  izigravanja kot vsaka meja metrike v tej knjigi.
- **Poslovni vodja lahko na obremenitev toka ukrepa neposredno.** Za razliko od
  časa toka, ki je zapoznela mera, je obremenitev vzvod: odločitev, da novega
  dela ne začnete, je ukrep, na voljo že danes.

## Priporočila

### Pred merjenjem časa toka določite in dokumentirajte vstopno točko toka

Izrecno se odločite, ali se čas toka začne, ko je poslovna potreba prvič
prepoznana, ko je formalno odobrena ali ko inženirstvo začne delati, in to izbiro
dokumentirajte, kot tema 1.4 priporoča za vsako listino metrik. Ta ena odločitev
določa, ali čas toka meri pravo odzivnost od začetka do konca ali le ožji del, ki
ga nadzoruje inženirstvo, in poznejša sprememba definicije brez razkritja je
osrednje tveganje izigravanja te teme.

### Obremenitev toka spremljajte neprekinjeno, ne občasno

Ker je obremenitev toka po Littlovem zakonu vodilni kazalnik prihodnjega časa
toka, jo spremljajte kot živo, stalno posodobljeno številko, ne kot občasen
posnetek. Obremenitev, ki je do preverjanja rasla že tedne, je čas toka tiho
podaljševala prav toliko časa, neopazno, preden je metrika to ujela.

### Pri zagovarjanju omejitve WIP ali povečanja zmogljivosti izrecno uporabite Littlov zakon

Ko zagovarjate manj hkratnega dela ali več zmogljivosti, predstavite dejansko
enačbo, ne le priporočila: obremenitev toka je stopnja prihajanja krat čas toka,
zato zmanjšanje obremenitve ob približno stalni stopnji prihajanja matematično
zagotovo skrajša čas toka. To je za skeptičnega deležnika bistveno močnejši
argument kot nekvantificirana trditev, »da smo preveč zaposleni«, ker je
dokazljiv namesto zatrjen.

### Preden predlagate popravek, ločite čas toka od osnovnih vzrokov obremenitve

Ko je obremenitev visoka, preiščite, katera vrsta elementa toka (tema 2.2) jo
dejansko povzroča: preveč hkrati začetih funkcij, zaostanek neobravnavanih napak
ali delo s tveganji, ki čaka na skupno odobritev. Vsak vzrok nakazuje drug
popravek, obravnavanje »obremenitev je visoka« kot ene nerazčlenjene težave pa
navadno da splošen, neučinkovit odziv.

### Čas toka primerjajte s cycle time, da osamite, kje zamuda v resnici nastaja

Ker čas toka zajema ves tok vrednosti, cycle time (tema 2.6) pa le njegov
inženirski del, ju primerjajte neposredno. Velika vrzel med časom toka in cycle
time pomeni, da večina zamude nastane, preden inženirstvo sploh vidi delo, v
vrstah za odobritev, zaostankih za določanje prednosti ali predajah med
ekipami, kar kaže na povsem drug popravek kot vrzel, zgoščena v inženirstvu
samem.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Merjenje časa toka le od inženirskega prevzema | Preprosto, se ujema z obstoječo instrumentacijo cycle time | Spregleda zamudo pred inženirstvom in podceni pravo odzivnost |
| Merjenje od dejanske prepoznave poslovne potrebe | Zajame pravo odzivnost od začetka do konca | Zahteva instrumentacijo stopenj zunaj neposrednega nadzora inženirstva |
| Občasni posnetki obremenitve toka | Poceni občasno izračunati | Izgubi vrednost vodilnega kazalnika; rast ostane predolgo neopažena |
| Neprekinjeno spremljanje obremenitve | Živ, uporaben vodilni kazalnik | Zahteva stalno integracijo orodij, ne le občasnega poročila |

Osrednja napetost je **obseg proti dosegu instrumentacije**. Merjenje časa toka
le od inženirskega prevzema je veliko lažje instrumentirati, ker ponovno uporabi
podatke cycle time, ki jih tema 2.6 že zbira, a tiho podceni pravo odzivnost z
zanemarjanjem vsega, kar se zgodi, preden inženirstvo vidi delo. Napetost
razrešite tako, da začnete z ožjim inženirskim merjenjem, če je to vse, kar
danes lahko instrumentirate, razširitev začetne točke navzgor, na prepoznavo
poslovne potrebe in določanje prednosti, pa obravnavajte kot bližnjo prednostno
nalogo namesto trajne omejitve.

## Vprašanja za razpravo z ekipo

1. **Kje se naša ura časa toka danes dejansko začne in ali se vsi v organizaciji
   strinjajo, da je to prava začetna točka?** Neskladje med tem, kje deležniki
   mislijo, da se ura začne, in kje se res začne, je pogost, tih vir
   nezaupanja v metriko. Potrdite, da se dokumentirana definicija ujema s skupnim
   razumevanjem.

2. **Smo kdaj preverili, ali izmerjena obremenitev toka, stopnja prihajanja in
   čas toka res izpolnjujejo Littlov zakon?** Če se grobo ne izidejo, se ena od
   treh številk meri nedosledno. Skupaj preglejte dejanske številke, namesto da
   predpostavite, da bi preverjanje uspelo.

3. **Ali se obremenitev toka spremlja neprekinjeno ali bi stalna rast ostala
   tedne neopažena?** Vodilni kazalnik vas varuje le, če ga nekdo res spremlja
   skoraj v realnem času, ne le v četrtletnem poročilu.

4. **Ko obremenitev toka naraste, ali znamo povedati, katera vrsta elementa jo
   povzroča, ali je ena nerazčlenjena številka?** Splošna diagnoza »preobremenjeni
   smo« da splošen, pogosto neučinkovit odziv. Preverite, ali trenutna
   instrumentacija rast lahko pripiše konkretnemu vzroku.

5. **Kako velika je vrzel med našim časom toka in cycle time in ali nakazuje, da
   večina zamude nastane pred ali po tem, ko inženirstvo vidi delo?** Ta
   primerjava pogosto razkrije, da je največja priložnost za izboljšavo povsem
   zunaj nadzora inženirstva.

6. **Je kdo kdaj tiho zožil našo začetno točko časa toka, da bi bila številka
   videti bolje, ne da bi spremembo dokumentiral ali razkril?** To je osrednje
   tveganje izigravanja teme, neposredno povedano. Pošteno vprašajte, ali se je
   vaša definicija kdaj tako premaknila.

## Pogled po sektorjih

**Startup.** Obremenitev toka je navadno nizka preprosto zato, ker ni dovolj
ljudi za veliko hkratnih začetkov, a isto matematično razmerje velja, takoj ko
ustanovitelj ali vodilni inženir postane osebno ozko grlo za veliko hkratnih
pobud. Obremenitev spremljajte neformalno tudi brez namenskih orodij, ker
Littlov zakon drži ne glede na obseg.

**Malo podjetje.** Preprost skupni seznam vsega trenutno aktivnega navadno
zadošča za izračun obremenitve brez namenskega programja za upravljanje toka
vrednosti. Koristna navada je preverjati ga dovolj pogosto, da rastočo številko
ujamete zgodaj, ne šele, ko se čas toka že vidno poslabša.

**Veliko podjetje.** Tu si Littlov zakon zasluži kruh kot argument, ne le
metrika: velika organizacija z desetinami hkratnih strateških pobud lahko z
dokazljivim razmerjem med obremenitvijo in časom toka utemelji zaporedno
izvajanje dela, česar zgolj kvalitativen argument »preveč smo zaposleni« proti
odločnemu pritisku deležnikov le redko doseže.

**Javna uprava.** Večletni programi redno nabirajo veliko, implicitno
obremenitev po številnih delovnih tokovih, vsak posamično upravičen, brez
pregleda skupnega seštevka na ravni organizacije. Neposredna predstavitev
Littlovega zakona, ki pokaže, da rast časa toka programa matematično pojasni
njegova lastna rastoča obremenitev, je pogosto najjasnejši in najprepričljivejši
dokaz za zaporedno izvajanje tokov namesto neskončnega vzporednega.

## Primeri

**Veliko podjetje.** Platformna organizacija medijsko-tehnološkega podjetja je
izvajala dvaindvajset hkratnih strateških pobud ob zmogljivosti, realni za
približno dvanajst, neskladje, ki ga nihče ni kvantificiral, dokler nov
podpredsednik za inženirstvo ni neposredno vprašal po obremenitvi toka. Čas toka
mediane pobude je v enem letu narasel za 40 %, trend, ki ga je vodstvo
pripisalo temu, »da delo postaja težje«. Predstavitev Littlovega zakona ob
dejanski obremenitvi in stopnji prihajanja je pokazala, da rast v celoti pojasni
sama naraščajoča obremenitev, brez potrebe po spremembi težavnosti dela.
Organizacija je pobude razvrstila v zaporedje do vzdržne obremenitve in
mediana časa toka je v dveh četrtletjih padla za skoraj tretjino.

**Javna uprava.** Program posodobitve zvezne agencije za upravljanje nepovratnih
sredstev je nabral obremenitev po desetinah vzporednih delovnih tokov brez
spremljanega skupnega seštevka, vsak sponzor toka pa je verjel, da je njegova
pobuda sama zase primerno podprta. Analiza programske pisarne z Littlovim
zakonom je pokazala, da je mogoče skupni čas toka programa, čas od odobritve toka
do dostave, skoraj natančno napovedati samo iz skupne obremenitve, ugotovitev,
ki je prepričala sponzorje, ki so se argumentom za zmanjšanje prednosti upirali
več kot leto dni. Program je uvedel izrecno zgornjo mejo obremenitve in novi
tokovi zdaj vstopijo v vrsto namesto, da se začnejo takoj ne glede na trenutno
obremenitev.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos skupnega spremljanja obremenitve in časa toka je dokazljiv, ne le
prepričljiv, argument za zaporedno izvajanje dela namesto vzporednega. Zgornji
medijski primer, ki celotno nazadovanje časa toka pojasni z obremenitvijo, je
vzorec, ki ga ta kombinacija zanesljivo da: konkreten kvantitativen argument
uspe tam, kjer je kvalitativen klic »preveč smo zaposleni« prej proti
resničnemu organizacijskemu pritisku k začenjanju dela odpovedal.

Skupni stroški lastništva so nizki glede na prepričevalno moč: obremenitev
zahteva le živo štetje aktivnih in čakajočih elementov, čas toka pa
instrumentacijo vstopne točke toka vrednosti, delo, ki se povrne prvič, ko
organizaciji prepreči zavezo k več hkratnim pobudam, kot jih prenese dejanska
zmogljivost.

## Protivzorci in pasti

- **Tiho zoženje začetne točke časa toka za lepšo številko:** vektor
  izigravanja v središču te teme. Premik začetka ure od dejanske prepoznave
  poslovne potrebe na poznejšo točko, inženirski prevzem ali formalno odobritev,
  skrajša čas toka, ne da bi se odzivnost sploh spremenila, in se lahko zgodi
  tako postopoma, da nobena posamezna sprememba ni videti namerna manipulacija.
  Varovalo je izrecno dokumentiranje vstopne točke v listini metrik (tema 1.4) in
  občasna revizija glede na dokumentirano definicijo, ista disciplina, ki jo
  knjiga zahteva pri vsaki meji metrike.
- **Le občasno merjenje obremenitve toka:** odpove se njeni vrednosti vodilnega
  kazalnika, ker stalna rast ostane tedne neopažena.
- **Obravnavanje obremenitve kot ene nerazčlenjene številke:** spregleda, katera
  vrsta elementa dejansko povzroča preobremenitev, in da splošen namesto ciljan
  odziv.
- **Zanemarjanje vrzeli med časom toka in cycle time:** spregleda, ali je zamuda
  zgoščena pred ali po inženirstvu, kar nakazuje zelo različne popravke.
- **Zagovarjanje manj hkratnega dela brez izrecne predstavitve Littlovega
  zakona:** kvalitativen klic deležnik veliko lažje odpravi kot kvantitativno,
  dokazljivo razmerje.
- **Predpostavka, da Littlov zakon velja le v velikem obsegu:** drži za vsak
  stabilen sistem ne glede na velikost, tudi za enega preobremenjenega
  posameznika.

## Model zrelosti

- **Raven 1, Začetek:** Ne čas toka ne obremenitev se ne spremljata; o zamudah se
  razpravlja anekdotično brez podatkov.
- **Raven 2, Razvoj:** Čas toka se spremlja le od inženirskega prevzema,
  obremenitev pa občasno namesto neprekinjeno.
- **Raven 3, Standardizacija:** Čas toka se meri od dokumentirane vstopne točke
  toka vrednosti za vso organizacijo, obremenitev pa neprekinjeno kot vodilni
  kazalnik.
- **Raven 4, Upravljanje:** Littlov zakon se izrecno uporablja za utemeljevanje
  zmogljivosti in zaporedja, naraščajoča obremenitev pa se pripiše konkretni
  vrsti elementa, preden se predlaga popravek.
- **Raven 5, Orkestracija:** Organizacija za tokove vrednosti postavi izrecne
  zgornje meje obremenitve in lahko pokaže konkretne odločitve o zaporedju,
  podprte z Littlovim zakonom, ki so merljivo izboljšale čas toka.

## Ideje za razpravo

1. Kje se naša ura časa toka dejansko začne in ali se je definicija kdaj premaknila brez dokumentacije?
2. Ali izmerjena obremenitev, stopnja prihajanja in čas toka grobo izpolnjujejo Littlov zakon?
3. Ali obremenitev spremljamo dovolj neprekinjeno, da bi stalno rast ujeli v dneh, ne mesecih?
4. Kakšna je vrzel med časom toka in cycle time in kaj pove o tem, kje zamuda v resnici nastaja?

## Ključne ugotovitve

- **Obremenitev toka matematično določa čas toka** po Littlovem zakonu:
  obremenitev je stopnja prihajanja krat čas toka za vsak stabilen tok vrednosti.
- **Čas toka zajema ves tok vrednosti**, od prepoznave poslovne potrebe do
  dostave, širše od zgolj inženirskega obsega cycle time (tema 2.6).
- Osrednji vektor izigravanja je **tiho zoženje začetne točke časa toka**;
  varovalo je dokumentirana in revidirana definicija vstopne točke.
- **Obremenitev spremljajte neprekinjeno**, ne občasno, da deluje kot pravi
  vodilni kazalnik namesto zapoznelega odkritja.
- Littlov zakon uporabite **izrecno**, ne le kot intuicijo, ko zagovarjate
  omejitev WIP, povečanje zmogljivosti ali zaporedno izvajanje.

## Viri in nadaljnje branje

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations
  Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
