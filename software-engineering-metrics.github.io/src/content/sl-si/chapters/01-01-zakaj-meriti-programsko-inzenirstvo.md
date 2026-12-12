# 1.1 Zakaj meriti programsko inženirstvo

## Pregled in motivacija

Programsko inženirstvo se merjenju upira na način, ki ga proizvodnja ne pozna.
Tovarniška linija izdeluje enake kose, zato vam njihovo štetje pove nekaj
resničnega. Delo na programski opremi ustvarja enkratne izdelke ob nenehno
spreminjajočih se zahtevah, zato naivno štetje commitov, vrstic ali zaprtih
nalog ne pove skoraj nič o dostavljeni vrednosti. V tej vrzeli med težavnostjo
merjenja programskega dela in zelo resnično potrebo vedeti, ali gre dobro, živi
vsa ta knjiga. Ta tema govori o tem, kako to vrzel pošteno zapreti: ne s
pretvarjanjem, da je programsko delo tako preštevno kot vijaki, temveč z
natančnostjo o tem, kaj merjenje inženirski organizaciji lahko in česa ne more
dati.

Merjenje obstaja, da odgovarja na vprašanja, na katera organizacija sicer ne
more zanesljivo odgovoriti: ali postaja naša dostava hitrejša ali počasnejša,
ali se kakovost izboljšuje ali slabša, ali inženirji izgorevajo, ali se ta
naložba obrestuje. Brez metrik na ta vprašanja odgovori tisti, ki v sobi govori
najbolj samozavestno, navadno najvišje postavljeni ali najprepričljivejši
prisotni, in ta odgovor je pogosto napačen. Ekipe
[programskega inženirstva](https://en.wikipedia.org/wiki/Software_engineering),
ki merjenje preskočijo, se sodbam o lastni uspešnosti ne izognejo. Le
sprejemajo jih na podlagi občutkov, anekdot in pristranskosti do nedavnega
namesto dokazov.

Pri velikih ekipah to preneha biti lepa dodatna stvar in postane strukturno
vprašanje. Šestčlanska ekipa si lahko miselno sliko o stanju deli z dnevnim
pogovorom. Oddelek s šeststo ljudmi, razpršen po časovnih pasovih in poslovnih
enotah, tega ne more. V takem obsegu je skupen, zaupanja vreden nabor številk
edini praktični nadomestek za neformalno ozaveščenost, ki jo mala ekipa dobi
zastonj. Vodstvo velikega podjetja potrebuje metrike za razporejanje naložb med
desetine ekip, ki tekmujejo za isti proračun. Javne inženirske organizacije
potrebujejo metrike, da zakonodajalcem in javnosti dokažejo, da so dodeljena
sredstva ustvarila resnično zmožnost, ne le dejavnosti. V obeh okoljih »trdo
smo delali« ni dokaz; obranljiva številka je.

## Ključna načela

- **Merite, da se učite, ne da sodite.** Glavni namen inženirske metrike je
  informirati odločitev, ne točkovati osebe ali ekipe.
- **Številka brez pripete odločitve je okras.** Če nobena vrednost metrike ne
  bi spremenila vašega naslednjega koraka, ne sodi na nadzorno ploščo.
- **Merjenje je sredstvo, ne cilj.** Cilj je boljša programska oprema,
  zanesljiveje dostavljena s strani vzdržne ekipe. Metrike obstajajo le zato,
  da temu cilju služijo.
- **Vsaka metrika ima ceno.** Instrumentacija, čas za pregled in tveganje
  popačenja vedenja iz teme 1.2 vse nekaj stanejo. Metrika si mora ta strošek
  povrniti.
- **Tudi molk je odločitev.** Odločitev, da nečesa ne merite, je izbira s
  posledicami, ne nevtralna privzeta nastavitev.

## Priporočila

### Začnite pri odločitvi, ne pri nadzorni plošči

Preden karkoli instrumentirate, poimenujte odločitev, ki jo bo metrika
informirala. »Vedeti želimo, ali je naš novi cevovod za uvajanje zmanjšal
stopnjo incidentov« je vprašanje v obliki odločitve; »spremljajmo vse, kar
orodje lahko izvozi« ni. Delo nazaj od odločitve ohranja nabor metrik majhen in
vsako ploščico obranljivo, ko kdo vpraša, zakaj obstaja. Če ne znate imenovati
odločitve, ki bi jo metrika informirala, je še ne gradite. Tema 1.3 se v
različico te discipline z izidi pred izložki poglobi.

### Ločite diagnostično rabo od ocenjevalne

Metrika, ki se uporablja za diagnozo sistemske težave (zakaj se naš lead time
povečuje), se obnaša povsem drugače kot ista metrika, uporabljena za
ocenjevanje osebe ali ekipe (čigav lead time je najslabši). Prva vabi k
raziskovanju in izboljšavam. Druga vabi k prikrivanju in izigravanju, ker ima
zdaj številka ugledno ali finančno posledico. Izrecno in pisno se odločite,
čemu metrika služi, in nikoli ne dovolite, da diagnostična metrika zdrsne v
ocenjevalno rabo, ne da bi namenoma ponovno pretehtali tveganje. To
razlikovanje se v knjigi nenehno vrača in je formalizirano v razdelku o
neciljih listine metrik iz teme 1.4.

### Merjenje obravnavajte kot hipotezo, ne kot dejstvo

Metrika je nadomestni kazalnik za nekaj, kar vas v resnici zanima, ne stvar
sama. Pogostost uvajanja je nadomestek za zmožnost dostave, ne zmožnost dostave
sama. Vsako metriko obravnavajte kot hipotezo, ki se stalno preizkuša: ali ta
številka še sledi tistemu, kar nas zanima, ali se je svet premaknil in
nadomestek pustil zadaj? To vprašanje preverjajte v rednem ritmu, namesto da bi
predpostavljali, da je metrika, dobro izbrana pred dvema letoma, dobro izbrana
tudi danes, zlasti ko se spreminjajo orodja, struktura ekip ali (glejte del 7)
sama narava dela.

### Odsotnost merjenja naj bo vidna

V velikih organizacijah najtvegana vrzel ni slaba metrika, temveč področje, ki
ga sploh nihče ne meri, ker ga je težko instrumentirati: izkušnja razvijalcev,
trenje odvisnosti med ekipami, izginjanje institucionalnega znanja. Te vrzeli
izrecno poimenujte v listini metrik, namesto da privzeto ostajajo nevidne.
Organizacija, ki ve, česa ne meri in zakaj, je v veliko močnejšem položaju kot
tista, ki je tiho pozabila, da ta področja obstajajo.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Obsežna instrumentacija, veliko metrik | Širok pregled, manj slepih peg | Utrujenost od nadzornih plošč, večja površina za izigravanje, višji stroški vzdrževanja |
| Minimalne metrike, vodene z odločitvami | Osredotočenost, nizki režijski stroški, vsaka metrika obranljiva | Tveganje, da spregledate nastajajočo težavo zunaj izbranega nabora |
| Metrike samo za diagnozo | Spodbuja pošteno poročanje in raziskovanje | Vodstvo jih lahko neformalno vseeno uporablja ocenjevalno |
| Metrike, vezane na ocenjevanje posameznikov | Deluje odgovorno, lahko razložljivo vodstvu | Močna spodbuda za izigravanje; ruši zaupanje; navadno meri napačno stvar |

Osrednja napetost je **pokritost proti osredotočenosti**, ki jo zaostri
**diagnoza proti sojenju**. Pri premalo metrikah nastanejo slepe pege, ki se
pokažejo šele kot kriza; pri preveč metrikah nihče ne more ukrepati na podlagi
nobene, vsaka, ki ji pripnete ocenjevalno težo, pa vabi k popačenju. Napetost
razrešite tako, da začnete minimalno in z odločitvami, metriko dodate le, ko jo
potrebuje konkretna poimenovana odločitev, in mejo samo diagnostične rabe
izrecno branite v okviru upravljanja iz teme 1.4, namesto da bi privzeto
razpadla.

## Vprašanja za razpravo z ekipo

1. **Katero odločitev bi pri vsaki metriki na trenutni nadzorni plošči sprožila
   dobra in katero slaba vrednost?** Če obe vrednosti vodita k istemu ukrepu ali
   k nobenemu, je metrika okras. Sprehodite se po plošči ploščico za ploščico in
   si pri vsaki izsilite pošten odgovor. Ta vaja napihnjeno ploščo redno v enem
   sestanku prepolovi, ker se večina razraščanja nabere iz metrik, ki jih nihče
   nikoli ne odstrani, ne pa iz metrik, ki bi jih kdo namenoma dodal iz razloga,
   ki še velja.

2. **Katere naše metrike se uporabljajo diagnostično in katere so tiho postale
   ocenjevalne?** Metrika, zgrajena za razumevanje sistemske omejitve, lahko
   zdrsne v razvrščanje ekip ali posameznikov, ne da bi se kdo tako namenoma
   odločil, pogosto zaradi mimobežne pripombe na preglednem sestanku, ki preide
   v navado. Ko se to zgodi, številki ni več mogoče zaupati, ker imajo ljudje
   zdaj razlog, da je videti dobro, namesto da bi bila točna. Predvideno rabo
   vsake metrike zapišite in z njo primerjajte dejansko prakso.

3. **Česa ne merimo, ker je težko instrumentirati, in koliko nas ta vrzel
   stane?** Najnevarnejše slepe pege so tiste, ki nikoli ne pridejo na nadzorno
   ploščo prav zato, ker se upirajo preprostemu merjenju: trenje odvisnosti med
   ekipami, izginjanje institucionalnega znanja ali tiho kopičenje krhkih
   obvozov. Prinesite seznam stvari, ki vse na tihem skrbijo, a jih nihče ne
   spremlja, in bodite iskreni o razlogu.

4. **Če bi to metriko jutri izbrisali, kdo bi opazil in kaj bi izgubil?**
   Metrika, ki je nihče ne bi pogrešal, ne informira nobene odločitve. To
   vprašanje razkrije ničevne ploščice, ki preživijo zgolj zaradi vztrajnosti. V
   veliki organizaciji z desetinami ekipnih plošč je ta disciplina obrezovanja
   enako pomembna kot disciplina dodajanja novih metrik.

5. **Koliko v resnici stane izdelava in vzdrževanje vsake metrike na naši
   plošči, vključno z inženirskim časom za instrumentacijo?** Metrike niso
   brezplačne. Cevovodi, nadzorne plošče in čas za razpravo o številki imajo
   ponavljajoč se strošek, ki ga je lahko podceniti, ker je razdeljen med veliko
   drobnih opravil namesto v eno vidno postavko. Prinesite dejanski trud za
   instrumentacijo in vzdrževanje in ga pretehtajte proti odločitveni vrednosti
   iz prvega vprašanja.

6. **Kje je merjenje nadomestilo presojo in kje je presoja nadomestila
   merjenje?** Obe odpovedi sta resnični. Ekipa, ki vsako odločitev prepusti
   nadzorni plošči, izgubi kontekstno presojo, ki ujame tisto, česar številka ne
   vidi; ekipa, ki razpoložljive podatke prezre v korist najglasnejšega glasu v
   sobi, ponovi prav težavo, s katero se ta tema začne. Cilj so metrike, ki
   informirajo presojo, ne metrike, ki jo zamenjajo.

## Pogled po sektorjih

**Startup.** Pri peščici inženirjev se je večini tega, na kar ta tema opozarja,
zdrsu v ocenjevalno rabo, slepim pegam, napihnjenim ploščam, lahko izogniti
preprosto zato, ker se vsi pogovarjajo vsak dan. Tveganje je nasprotno: merjenje
povsem preskočiti, ker se zdi režija, ki si je ekipa ne more privoščiti.
Izberite dve ali tri vprašanja v obliki odločitve (ali dostavljamo dovolj hitro,
ali kakovost drži) in instrumentirajte le ta.

**Malo podjetje.** Brez posebne platformne ali podatkovne ekipe se oprite na
tisto, kar vaša obstoječa orodja že poročajo, namesto da gradite lastno
instrumentacijo. Nadzorna plošča plačilnega procesorja, odzivne metrike orodja
za podporo in zgodovina gradenj ponudnika CI navadno pokrijejo najpomembnejše
odločitve. Uprite se skušnjavi, da bi kupili namensko platformo za inženirsko
analitiko, preden dokažete, da boste na podlagi njenih sporočil ukrepali.

**Veliko podjetje.** Osrednje tveganje so metrike, ki med potovanjem skozi
ravni vodenja tiho zdrsnejo iz diagnostične v ocenjevalno rabo, in nadzorne
plošče, ki rastejo z nalaganjem, ker nihče nima naloge, da jih obrezuje.
Upravljanje (tema 1.4) v tem obsegu ni izbirno. Poenotite definicije med
poslovnimi enotami in v sam program metrik vgradite redni pregled za
upokojevanje.

**Javna uprava.** Metrike imajo tu pogosto zakonsko ali proračunsko težo, kar
poveča tako vrednost pravilne izvedbe kot ceno napačne. Številka, poročana
zakonodajalcu ali nadzornemu organu, potrebuje dokumentirano metodologijo,
stabilno definicijo med poročevalskimi obdobji in poštenost glede omejitev.
»Tega trenutno ne merimo« obravnavajte kot odgovor, ki ga boste morda morali
zagovarjati, ne kot zasebno pomanjkljivost, ki jo skrivate.

## Primeri

**Veliko podjetje.** Inženirska organizacija globalne zavarovalnice se je
razrasla na več kot šestdeset ekip scrum, vsaka s svojo neformalno nadzorno
ploščo, nobene ni bilo mogoče primerjati z drugo. Vodstvo ni znalo odgovoriti
na osnovno vprašanje: katera od naših desetih strateških naložb v platformo v
resnici prinaša hitrejšo programsko opremo. Rešitev niso bile dodatne metrike,
temveč manj boljših: organizacija je določila skupno, z odločitvami vodeno
jedro metrik DORA (tema 2.10), ki se povsod enako izračunavajo iz istih podatkov
cevovoda, upokojila štirideset ekipnih plošč in v dveh četrtletjih lahko končno
primerjala naložbena področja na skupni podlagi.

**Javna uprava.** Ekipo za digitalne storitve državne davčne uprave je nadzorni
odbor prosil, naj dokaže donos večletnega programa posodobitve. Obstoječe
metrike ekipe so bile povsem notranje in temelječe na aktivnosti: opravljene
točke zgodb, zaključeni sprinti. Nič od tega ni odgovorilo na dejansko
vprašanje odbora. Ekipa je namesto tega zgradila majhen nabor metrik izidov,
srednji čas reševanja težave z vlogo državljana, stopnjo uporabe digitalnega
kanala in stopnjo ubežnih napak v novem sistemu, ter jih četrtletno poročala z
dokumentirano metodologijo. Vprašanja odbora so se premaknila od »dokažite, da
delate« k »kako to ponovimo v naslednji agenciji«, kar je izid, ki naj bi ga dal
dobro izbran nabor metrik.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos premišljenega merjenja je kakovost odločitev. Organizacija, ki lahko z
dokazi reče »naš lead time se je po naložbi v platformo izboljšal za 30 %«, to
naložbo lahko zagovarja, ponovi, kar je delovalo, in ustavi, kar ni.
Organizacija, ki se zanaša na anekdote, ničesar od tega ne more storiti z
gotovostjo in vsak proračunski cikel znova odpira iste spore, ker nihče ne more
pokazati številke, ki ji zaupata obe strani.

Strošek merjenja ni nadzorna plošča. Je stalna disciplina: instrumentacija,
vzdrževanje definicij in občasno obrezovanje, ki ga priporoča ta tema. Ti
skupni stroški lastništva so resnični, a skromni v primerjavi s ceno druge
možnosti, velike organizacije, ki večmilijonske tehnološke odločitve sprejema
glede na to, kdo je v sobi najprepričljiveje argumentiral. Donos programa metrik
niso same metrike; so odločitve, ki so zaradi njih boljše.

## Protivzorci in pasti

- **Merjenje vsega, kar orodje izvozi:** nadzorno ploščo spremeni v šum in vabi
  k izigravanju na ogromni površini brez ustrezne odločitvene vrednosti.
- **Metrike brez poimenovane odločitve:** okras, ki stane vzdrževanje in nikomur
  ne pove ničesar uporabnega.
- **Tih zdrs iz diagnostične v ocenjevalno rabo:** najhitrejši način, da
  uničite zaupanje v številko.
- **Obravnavanje metrike kot dejstva namesto hipoteze:** nadomestek, ki je bil
  pred dvema letoma pravi, je danes morda napačen, in nihče ne preveri.
- **Zamenjevanje odsotnosti slabe številke s prisotnostjo dobre:** metrika, ki
  je nikoli ne pogledate, vam ne more povedati, da je kaj narobe.
- **Gradnja merilne zmožnosti pred odločitvijo, o čem odločati:**
  instrumentacija v iskanju vprašanja zapravlja resničen inženirski čas.

## Model zrelosti

- **Raven 1, Začetek:** Metrike, če sploh obstajajo, so priložnostne, osebne
  tistemu, ki jih je zgradil, in nihče ne zna povedati, katero odločitev
  informirajo.
- **Raven 2, Razvoj:** Za nekatere ekipe obstaja osnovni nabor metrik, večinoma
  prepisan iz okvira ali privzetih nastavitev orodja, brez jasne povezave z
  odločitvijo.
- **Raven 3, Standardizacija:** Vsaka spremljana metrika ima dokumentiran namen
  in izrecno razvrstitev na diagnostično ali ocenjevalno, dosledno uporabljeno
  po vsej organizaciji.
- **Raven 4, Upravljanje:** Metrike se v rednem ritmu pregledujejo glede na
  odločitve, ki jih informirajo; tiste, ki si mesta ne zaslužijo več, se
  upokojijo, celoten nabor pa se meri po strošku in vrednosti.
- **Raven 5, Orkestracija:** Merjenje je živa zmožnost: organizacija redno
  prepoznava lastne slepe pege, preverja, ali nadomestki še sledijo resničnosti,
  in sam program metrik obravnava kot nekaj, kar se izboljšuje, ne le vzdržuje.

## Ideje za razpravo

1. Katero metriko na naši plošči bi danes najteže upravičili, če bi nas kdo vprašal?
2. Katero odločitev smo v zadnjem četrtletju sprejeli na podlagi metrike namesto mnenja?
3. Kje v naši organizaciji je diagnostična metrika tiho postala ocenjevalna?
4. Česa se bojimo meriti in zakaj?
5. Če bi naš program metrik jutri izginil, katere odločitve bi se poslabšale?

## Ključne ugotovitve

- Merjenje obstaja, da služi **odločitvam**, ne samemu sebi; metrika brez pripete
  odločitve je okras.
- **Diagnostično** rabo pisno ločite od **ocenjevalne** in pazite na tih zdrs
  med njima.
- Vsako metriko obravnavajte kot **hipotezo** o tem, kaj predstavlja, ne kot
  ustaljeno dejstvo, in jo redno preverjajte.
- Molk, odločitev, da nečesa ne merite, je sam po sebi odločitev s posledicami;
  slepe pege naj bodo vidne, namesto da privzeto ostajajo nevidne.
- Skupni strošek programa metrik je resničen; izrecno ga pretehtajte proti
  odločitveni vrednosti vsake metrike.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (raziskovalni temelj merjenja v inženirstvu na
  podlagi izidov).
- *How to Measure Anything*, by Douglas W. Hubbard (splošen okvir za
  kvantificiranje stvari, ki se zdijo nemerljive).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (temeljna analiza disfunkcij, ki jih merjenje lahko vnese v organizacijo).
- *Thinking, Fast and Slow*, by Daniel Kahneman (kognitivne pristranskosti,
  zaradi katerih je presoja brez pomoči nezanesljiv nadomestek merjenja).
- Googlov program DevOps Research and Assessment (DORA), [dora.dev](https://dora.dev/)
  (tekoče raziskave State of DevOps, na katere se ta knjiga sproti opira).
