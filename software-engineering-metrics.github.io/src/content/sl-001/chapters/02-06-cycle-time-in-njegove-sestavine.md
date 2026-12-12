# 2.6 Cycle time in njegove sestavine

## Pregled in motivacija

**Cycle time** je notranja razčlenitev časa toka spremembe (tema 2.4) na sestavne
inženirske stopnje: čas kodiranja, pregleda, testiranja in uvedbe, včasih še
razdeljen na čas do prevzema (kako dolgo sprememba čaka, preden se kdo loti) in
aktivni čas (kako dolgo traja, ko se). Čas toka vam da eno številko, koliko
časa sprememba potrebuje od začetka do konca skozi ves tok vrednosti,
[cycle time](https://en.wikipedia.org/wiki/Cycle_time) pa pove, kam ta čas v resnici gre, ko pride v inženirstvo,
kar je diagnostična plast, ki jo je tema 2.4 obljubila pod svojo zbirno
številko.

To razlikovanje šteje, ker »lead time je predolg« sam po sebi ni uporabno. Ekipa,
pri kateri v lead time prevladuje čas kodiranja, potrebuje drug ukrep kot ekipa,
pri kateri prevladuje tridnevna vrsta za pregled, in spet drugega kot ekipa, ki
večino časa izgubi zaradi nestabilnega, počasnega testnega nabora. Brez
razčlenitve cycle time ekipe ozko grlo navadno ugibajo, ugibanje pa je dovolj
pogosto napačno, da popravilo napačne stopnje zapravi resničen trud, dejanska
omejitev pa ostane nedotaknjena.

Za velike ekipe je razčlenitev cycle time tisto, kar nazadovanje lead time po
vsej organizaciji spremeni iz uganke v konkretno, rešljivo težavo. Ko imajo
desetine ekip skupno infrastrukturo, lahko skupno ozko grlo pregledov ali skupen
počasen cevovod CI vsem ekipam enako vleče lead time navzdol in le primerjava
cycle time med ekipami razkrije ta skupni temeljni vzrok, namesto da vsaka
ekipa sama ugiba svojo lokalno razlago.

## Ključna načela

- **Cycle time pojasni lead time; ne nadomesti ga.** Poročajte oba skupaj, cycle
  time kot diagnozo in lead time kot povzetek.
- **Čakalni čas navadno prevlada nad aktivnim.** Večina zamud pri dostavi
  programske opreme izhaja iz dela, ki čaka v vrsti, ne iz aktivnega truda (tema
  2.5 to neposredno obravnava z učinkovitostjo toka).
- **Pred predlogom popravka razčlenite po stopnjah.** Popravek, usmerjen na
  napačno stopnjo, zapravi trud in lahko demoralizira ekipo, ki naj »dela
  hitreje«, ko je bilo ozko grlo drugje.
- **Skupno ozko grlo pri veliko ekipah je priložnost za naložbo v platformo,** ne
  le vrsta posameznih ekipnih težav.
- **Podatki cycle time so izpostavljeni istim tveganjem izigravanja kot čas
  toka** (tema 2.4): pazite na meje stopenj, ki se tiho premaknejo v prid
  številki.

## Priporočila

### Vsako mejo stopnje izrecno instrumentirajte

Pot spremembe razdelite na poimenovane stopnje z jasnimi, instrumentabilnimi
mejami: kodiranje (od prvega commita do odprtega pull requesta), prevzem (od
odprtja do prvega pregleda), pregled (od prvega pregleda do odobritve) in uvedba
(od odobritve do produkcije). Časovne žige vsakega prehoda zajemite samodejno iz
dogodkov nadzora različic in CI/CD, ne iz samoporočanega spremljanja stopenj, z
isto disciplino instrumentacije pred samoporočanjem kot v temi 1.5.

### V vsaki stopnji ločite čakalni čas od aktivnega

Pri pregledu na primer razlikujte čas, ko pull request nedotaknjen čaka, da se ga
pregledovalec loti (čakalni čas), od časa, ki ga zahteva aktiven pogovor o
pregledu, ko se enkrat začne (aktivni čas). To razlikovanje navadno pokaže, da je
prevladujoči strošek čakanje v vrsti, ne trud, kar kaže na zelo drug popravek
(več zmogljivosti pregledovalcev, boljša obvestila, manjši pull requesti) kot
popravek za hitrejše same pogovore.

### Preden diagnosticirate ekipo po ekipo, poiščite skupno ozko grlo

Ko več ekip kaže isto stopnjo kot prevladujočo zamudo, počasen skupni cevovod CI,
preobremenjeno skupno skupino pregledovalcev, redek skupni izdajni vlak, je ta
skupni vzrok priložnost za naložbo na ravni platforme, ne vrsta nepovezanih
lokalnih težav. Podatke cycle time med ekipami združite prav za iskanje tega
vzorca, preden predpostavite, da je ozko grlo vsake ekipe njeno posebno.

### Cycle time uporabite za realne cilje izboljšav po stopnjah

Namesto enega cilja »skrajšajte lead time za 20 %«, ki ekipi ne pove, kam se
usmeriti, z razčlenitvijo cycle time postavite cilj za stopnjo: »skrajšajte
mediano čakanja na pregled z dveh dni na štiri ure«. Konkreten, v stopnjo
usmerjen cilj ekipa lažje uresniči, lažje pa je tudi preveriti, da je bil dosežen
z resnično spremembo postopka namesto z nepovezanim premikom drugje.

### Pazite na izigravanje meja stopenj

Tako kot se začetek in konec časa toka lahko odmakneta (tema 2.4), se lahko meje
posameznih stopenj cycle time premaknejo tako, da polepšajo številko stopnje brez
resničnega izboljšanja, na primer, če pregled označimo za »začet« v trenutku, ko
je pregledovalec dodeljen, ne, ko dejansko začne brati spremembo. Instrumentacijo
meja občasno revidirajte glede na dokumentirano definicijo.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Grobozrnat cycle time (dve ali tri stopnje) | Preprost za instrumentacijo in razlago | Ozkega grla morda ne določi dovolj natančno za ukrepanje |
| Drobnozrnat cycle time (veliko stopenj, ločeno čakanje in delo) | Natančna diagnoza, uporabni cilji po stopnjah | Več instrumentacije; več številk za vzdrževanje in razlago |
| Pregled cycle time ekipo po ekipo | Prilagojen dejanskemu poteku dela vsake ekipe | Lahko spregleda skupno medekipno ozko grlo za podobnimi lokalnimi številkami |
| Združen pregled cycle time med ekipami | Razkrije skupna ozka grla na ravni platforme | Za smiselnost zahteva enotne definicije stopenj med ekipami |

Osrednja napetost je **diagnostična natančnost proti strošku instrumentacije**.
Drobnejše spremljanje cycle time da uporabnejšo diagnozo, a je dražje za gradnjo
in vzdrževanje ter doda več številk, ki jih mora ekipa razumeti in jim zaupati.
Napetost razrešite tako, da začnete grobo (kodiranje, pregled, uvedba) in
drobnejše delitve, čakalni in aktivni čas znotraj stopnje, dodate šele, ko je ta
stopnja potrjena kot resnično, ponavljajoče se ozko grlo, vredno dodatne naložbe
v instrumentacijo.

## Vprašanja za razpravo z ekipo

1. **Če bi lead time danes nazadoval, ali bi v eni uri s podatki namesto
   ugibanja povedali, katera stopnja je odgovorna?** To je osrednji preizkus,
   ali instrumentacija cycle time res služi diagnostičnemu namenu. Če je pošten
   odgovor ne, je vrzel vredno zapreti pred naslednjim nazadovanjem.

2. **Koliko zamude v prevladujoči stopnji je čakanje in koliko aktivno delo?**
   Večina ekip pred preverjanjem predpostavlja, da je omejitev aktivni trud,
   čeprav je večji strošek navadno vrsta. Potegnite dejansko delitev za
   najpočasnejšo stopnjo in preverite, ali predpostavka drži.

3. **Ali več ekip deli isto prevladujoče ozko grlo, kar nakazuje popravek na
   ravni platforme namesto ekipe?** Podatke cycle time med ekipami združite in
   izrecno poiščite ta vzorec, preden predpostavite, da je počasnost vsake ekipe
   lokalna.

4. **Smo postavili cilje po stopnjah ali le en skupni cilj lead time brez
   napotka, kam se usmeriti?** Nejasen cilj ekipo pusti ugibati, kam vložiti
   trud; cilj po stopnjah ne. Trenutne cilje preverite glede tega.

5. **Se je katera meja stopnje v naši instrumentaciji sčasoma odmaknila od
   dokumentirane definicije?** Meje stopenj so izpostavljene istemu
   definicijskemu odmiku kot čas toka sam (tema 2.4). Vzorec nedavnih prehodov
   preglejte glede na zapisano definicijo.

6. **Kako se kultura obsežnih pregledov v primerjavi s kulturo zaupanja različno
   pokaže v naših podatkih cycle time?** Ekipa z zelo temeljitim večkrožnim
   pregledom bo pokazala daljšo stopnjo pregleda kot ekipa, ki zaupa združitvam z
   eno odobritvijo; pogovorite se, ali trenutno ravnotežje odraža namerno izbiro
   ali nepreverjeno privzeto stanje.

## Pogled po sektorjih

**Startup.** V cycle time navadno prevladuje čas kodiranja, ne pregled ali
uvedba, preprosto zato, ker je postopka minimalno. Ko ekipa preseže peščico
inženirjev, začnite paziti prav na čakanje na pregled, ker je to navadno prva
stopnja, ki se upočasni, ko delo več ljudi potrebuje manj razpoložljivih
pregledovalcev.

**Malo podjetje.** Osnovna analitika platform za nadzor različic navadno
razkrije dovolj časov po stopnjah (čas do prvega pregleda, čas do združitve) brez
lastne instrumentacije. Najprej se osredotočite na pregled, ker je to
najpogostejše zgodnje ozko grlo in ga je najlažje popraviti z majhno spremembo
postopka, kot je kroženje pregledovalcev.

**Veliko podjetje.** Skupna ozka grla po desetinah ekip so pogosta in z velikim
vzvodom: ena preobremenjena skupna vrsta CI ali obvezen osrednji korak pregleda
lahko tiho obdavči lead time po vsej organizaciji. Vlagajte prav v združevanje
cycle time med ekipami, da te skupne omejitve pridejo na plan, namesto da jih
vsaka ekipa diagnosticira sama.

**Javna uprava.** Podatki cycle time so močno, konkretno orodje za utemeljitev
posodobitve postopkov skeptičnim deležnikom, ker je »čakanje na pregled v
povprečju štiri dni zaradi ene same zagozdene vloge za odobritev« veliko
prepričljivejši in konkretnejši argument za naložbo kot abstraktna trditev »naš
postopek je počasen«.

## Primeri

**Veliko podjetje.** Inženirsko vodstvo podjetja za oblačno infrastrukturo je
opazilo, da lead time pri skoraj vseh ekipah hkrati leze navzgor. Združevanje
cycle time med ekipami je pokazalo, da je prevladujoči in skupni vzrok čakanje na
pregled, ne aktivni pregled: majhna osrednja ekipa za varnostni pregled je
postala ozko grlo, ko je število ekip, ki potrebujejo njihovo potrditev, rastlo
hitreje kot ekipa sama. Razširitev in usposabljanje širšega kroga pregledovalcev
z varnostnim pooblastilom, namesto da bi ekipe nekako hitreje kodirale ali
testirale, je skupno ozko grlo odpravilo in v enem četrtletju vsem vrnilo nižji
lead time.

**Javna uprava.** Ekipa za digitalne storitve vlade zvezne države je bila pod
pritiskom, naj skrajša lead time, in se je sprva odzvala z naročilom inženirjem,
naj delajo hitreje, naraven, a nazadnje nekoristen nagon. Razčlenitev cycle time
je pokazala, da se aktivni čas kodiranja iz leta v leto skoraj ni spremenil;
skoraj vse nazadovanje je izhajalo iz rastoče vrste v obveznem pregledu
arhitekture, uvedenem osemnajst mesecev prej kot ukrep skladnosti. Ekipa je ta
pregled za spremembe z nizkim tveganjem preoblikovala v lažji postopek po
stopnjah tveganja, bistveno skrajšala čakanje in ohranila polno strogost za res
tvegane spremembe.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos razčlenitve cycle time je ciljna, učinkovita naložba: organizacija, ki
natančno ve, katera stopnja je ozko grlo, lahko popravi prav njo, namesto da
trud na tanko razteza čez ves postopek v upanju, da bo kaj pomagalo. Zgornji
primer varnostnega pregleda je tipičen: natančno ciljan popravek, razširitev
enega zagozdenega vira, je težavo vse organizacije rešil veliko ceneje, kot bi
jo široka neosredotočena pobuda za »hitrejšo dostavo«.

Skupni stroški lastništva so delo z instrumentacijo za zanesljivo zajemanje
časovnih žigov po stopnjah in tekoča disciplina občasne revizije meja glede
odmika. Ta strošek je vreden, ker druga možnost, ugibanje ozkih grl in
popravljanje napačne stopnje, sčasoma zapravi veliko več inženirskega truda, kot
stane sama instrumentacija.

## Protivzorci in pasti

- **Odziv na nazadovanje lead time brez diagnoze cycle time:** pogosto vodi v
  popravilo napačne stopnje.
- **Predpostavka, da je prevladujoči strošek aktivni trud in ne čakanje:**
  navadno napačna; v večini resničnih cevovodov prevladuje vrsta (tema 2.5).
- **Spregledano skupno medekipno ozko grlo ob pregledovanju cycle time le po
  ekipah:** pusti neodkrit popravek na platformi z velikim vzvodom.
- **Nejasen skupni cilj lead time brez napotka po stopnjah:** ekipe pusti
  ugibati, kam usmeriti trud.
- **Definicijski odmik meja stopenj:** polepša številko stopnje brez resničnega
  izboljšanja.
- **Instrumentacija vsake možne drobne stopnje, preden je katera potrjena kot
  resnično ozko grlo:** zapravlja trud za podrobnosti, ki še ne informirajo
  odločitve.

## Model zrelosti

- **Raven 1, Začetek:** Cycle time sploh ni razčlenjen; ob nazadovanju lead time
  ekipe ozka grla ugibajo.
- **Raven 2, Razvoj:** Nekatere ekipe neformalno spremljajo grobe čase stopenj,
  ni pa dosledne instrumentacije ali primerjave med ekipami.
- **Raven 3, Standardizacija:** Meje stopenj so po vsej organizaciji dosledno
  instrumentirane, v prevladujočih ozkih grlih pa je čakanje ločeno od dela.
- **Raven 4, Upravljanje:** Združevanje cycle time med ekipami dejavno odkriva
  skupna ozka grla; nejasne skupne cilje lead time nadomestijo cilji po stopnjah.
- **Raven 5, Orkestracija:** Podatki cycle time neposredno vodijo prednostne
  naložbe v platforme, organizacija pa lahko pokaže konkretne, ciljne popravke,
  razširjen krog pregledovalcev, hitrejši skupni cevovod, ki so merljivo
  izboljšali lead time pri veliko ekipah hkrati.

## Ideje za razpravo

1. Katera je naša trenutna prevladujoča stopnja z ozkim grlom in kako prepričani smo v odgovor?
2. Koliko časa te stopnje je čakanje in koliko aktivno delo?
3. Imajo katere naše ekipe isto ozko grlo, kar nakazuje popravek na ravni platforme?
4. Kdaj smo nazadnje postavili cilj izboljšave za posamezno stopnjo namesto skupnega?
5. Se je definicija meje stopnje v naših orodjih kdaj spremenila brez dokumentacije?

## Ključne ugotovitve

- Cycle time **razčleni čas toka** na inženirske stopnje, kodiranje, pregled,
  testiranje, uvedbo, in je diagnostična plast pod zbirno številko.
- V vsaki stopnji ločite **čakalni čas od aktivnega**; vrste navadno prevladajo
  nad trudom (tema 2.5).
- Preden predpostavite, da je upočasnitev posebnost ekipe, poiščite **skupna ozka
  grla med ekipami**; skupni vzrok je pogosto priložnost za naložbo v platformo.
- Postavljajte **cilje po stopnjah**, ne nejasnih skupnih, da ekipe vedo, kam se
  usmeriti.
- Meje stopenj so izpostavljene istemu tveganju **definicijskega odmika** kot čas
  toka; občasno jih revidirajte.
- Tema 2.7 poda matematiko v ozadju, Littlov zakon, zakaj se delo v teku in cycle
  time gibljeta skupaj.

## Viri in nadaljnje branje

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (teorija čakalnih vrst in razmislek o velikosti serij za analizo cycle time).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti
  (merjenje cycle time in toka pri dostavi programske opreme).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (lead time in njegova povezava z uspešnostjo
  dostave).
- *The Goal*, by Eliyahu M. Goldratt (teorija omejitev in načelo iskanja in
  odpravljanja dejanskega ozkega grla namesto optimiziranja povsod).
