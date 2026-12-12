# 2.10 Okvir metrik DORA

## Pregled in motivacija

**[Metrike DORA](https://dora.dev/guides/dora-metrics/)** izhajajo iz programa
[DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment,
večletnega raziskovalnega dela, pozneje objavljenega kot knjiga *Accelerate*
Nicole Forsgren, Jeza Humbla in Gena Kima, ki je anketiralo desettisoče
inženirskih strokovnjakov, da bi ugotovilo, katere dostavne prakse korelirajo z
uspešnostjo organizacije. Rezultat so bile štiri metrike v dveh parih: pogostost
uvajanja in lead time za spremembe merita hitrost; stopnja neuspešnih sprememb in
čas okrevanja po neuspeli uvedbi, pogosto skrajšan na srednji čas okrevanja
(MTTR), merita stabilnost. Ugotovitev, ki je okvir naredila pomemben, je bila, da
so vrhunske organizacije hitre in stabilne hkrati, kar je ovrglo predpostavko, da
si hitrost in varnost nasprotujeta, in ta ugotovitev je še vedno najjasnejši
razdelan primer načela parjenja z varovali iz teme 1.2 v tej knjigi: metrika
hitrosti s spodbudo v paru z varovalom stabilnosti je to, kar najuspešnejše
organizacije dejansko počnejo.

Knjiga DORA obravnava na koncu tega dela, namenoma, namesto kot organizacijski
okvir dela. Ta umestitev ni zavrnitev raziskav, ki ostajajo res stroge in vredne
rabe. Odraža konkretno, resnično omejitev: DORA meri, kako hitro in kako varno se
cevovod premika, a molči o tem, kaj potuje po njem. Ekipa lahko kaže odlične
številke DORA, medtem ko se je dejanski izložek tiho premaknil k predelavi napak
ali je delo s tehničnim dolgom in varnostjo ostalo brez zmogljivosti, vzorec, ki
ga okvir Flow iz tem od 2.1 do 2.4 razkrije prav za to in ga DORA ne vidi. DORA
uporabljajte tako, kot jo predstavlja ta tema: kot dobro potrjeno, ožjo
referenčno mero mehanike cevovoda, ne kot celotno sliko zdravja dostave.

Za velike ekipe je preostala, resnična vrednost DORA primerljivost. Metrika,
dosledno izračunana iz podatkov cevovoda in incidentov, organizaciji omogoča
primerjati dostavno zmožnost številnih ekip v različnih domenah brez težave
jabolk in hrušk, ki pesti večino medekipnih primerjav. Velika podjetja z njo še
vedno določajo prednosti naložb v platforme; javne organizacije z njo še vedno z
dokazi pokažejo, da je program posodobitve merljivo izboljšal mehaniko dostave.
To obravnavajte kot pravo, omejeno nalogo DORA in za širše vprašanje, ali se sploh
dostavljajo prave stvari, uporabite teme okvira Flow prej v tem delu.

## Ključna načela

- **DORA meri cevovod, ne vrednosti, ki teče po njem.** Tema 2.1 to vrzel
  neposredno imenuje; s porazdelitvijo toka (tema 2.3) vidite, česar DORA ne
  more.
- **Hitrost in stabilnost se merita skupaj, nikoli ločeno.** Plošča po zgledu
  DORA brez obeh polovic okvira v resnici ne uporablja.
- **Doslednost definicije šteje več kot surova številka.** Ekipa, ki se na
  dosledno opredeljeni metriki premakne od »srednje« do »visoke« uspešnosti, je
  pravi signal; primerjava dveh ekip z različnim izračunom ni.
- **DORA meri sistem, ne posameznikov.** Uporaba teh metrik na posameznih
  inženirjih poruši statistično podlago okvira in vabi prav tisto izigravanje,
  pred katerim svari tema 1.2.
- **Vse štiri metrike so nadomestki, ne cilji.** Korelirajo z uspešnostjo
  organizacije; lovljenje same številke, odklopljene od resničnega izboljšanja
  dostave, izniči namen okvira.

## Priporočila

### Pogostost uvajanja instrumentirajte iz cevovoda in štejte le produkcijske izdaje

**Pogostost uvajanja** meri, kako pogosto ekipa uspešno izda v produkcijo.
Štejte le uspešne produkcijske uvedbe, samodejno instrumentirane iz podatkov
cevovoda CI/CD, nikoli samoporočane. Posebej pazite na izigravanje z
nadomestkom, razbijanje ene smiselne spremembe na več trivialnih uvedb zgolj za
napihnjenje števila, s spremljanjem velikosti uvedbe ob pogostosti: krčenje
povprečne velikosti ob rastočem številu je najjasnejši znak, da se to dogaja.

### Lead time za spremembe instrumentirajte od prvega commita do produkcije

**Lead time za spremembe** meri čas od prvega commita spremembe kode do uspešne
uvedbe v produkcijo. Po napotku teme 1.6 za asimetrične časovne podatke
poročajte mediano in visok percentil, ne le povprečja, in pazite na odmik
definicije na obeh koncih, ki številko polepša brez resničnega izboljšanja.

### Stopnjo neuspešnih sprememb zapišite pred primerjavo med ekipami

**Stopnja neuspešnih sprememb** meri odstotek uvedb, ki povzročijo odpoved, ki
zahteva sanacijo, razveljavitev, nujni popravek ali incident. To je med štirimi
najtežje dosledno opredeliti, ker »odpoved« ni sama po sebi objektivna. Pred
primerjavo ekip se dogovorite za zapisano definicijo; brez nje lahko na videz
poštena primerjava hudo zavede. Pazite na sumljivo hitro izboljšanje brez
spremembe procesa za njim, najjasnejši znak izigravanja definicije namesto
resničnega napredka.

### Čas okrevanja merite od zaznave, ne od dogodka uvedbe

**Čas okrevanja po neuspeli uvedbi** meri, koliko časa traja obnovitev storitve,
ko uvedba povzroči odpoved. Uro zaženite ob zaznavi, ne ob samem dogodku uvedbe,
da številka odraža pravo zamudo okrevanja namesto vrzeli v nadzoru. Vlagajte
prav v zmožnost samodejne razveljavitve, najpogostejši vzvod za resnično
izboljšanje te metrike namesto prezgodnje razglasitve incidenta za rešenega.

### Za diagnozo premika številke uporabite metrike toka, ne DORA

Ko se metrika DORA premakne, štiri številke same redko pojasnijo, zakaj. Kot
diagnostično plast pod zbirnimi številkami DORA uporabite razčlenitev cycle time
(tema 2.6), obremenitev toka (tema 2.4) in porazdelitev toka (tema 2.3) in
metrike DORA nikoli ne uporabite v oceni uspešnosti posameznika, najbolj škodljiva
zloraba, ki ji je ta okvir izpostavljen.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Polni okvir DORA, vse štiri metrike v parih | Raziskovalno potrjen, s parjenjem se upira izigravanju, omogoča pošteno medekipno primerjavo | Molči o tem, kakšna vrednost se dostavlja; za to sliko potrebuje okvir Flow |
| DORA kot edini organizacijski nabor tega dela | Preprost, domač večini inženirskih vodij | Povsem spregleda vprašanje mešanice vrednosti, razlog knjige za nižjo prednost tukaj |
| DORA skupaj z okvirom Flow | Mehanika cevovoda in mešanica vrednosti sta obe vidni | Zahteva vzdrževanje dveh besednjakov metrik namesto enega |
| DORA na ravni posameznika | Nekaterim vodjem se zdi neposredno uporabna | Poruši statistično veljavnost okvira; močna izpostavljenost Goodhartovemu zakonu |

Osrednja napetost je **mehanska strogost proti poslovni berljivosti**. Štiri
metrike DORA so natančno opredeljene in raziskovalno potrjene, zato so odlične za
primerjavo uspešnosti cevovodov med ekipami, a je prav ta natančnost ozko
omejena na cevovod sam in ne pove nič o tem, ali po njem teče pravo delo.
Napetost razrešite tako, da DORA ohranite kot referenčno plast za zdravje
cevovoda, pravo mesto teme 2.10 v zgradbi knjige, za poslovno vprašanje o
mešanici vrednosti pa uporabite teme okvira Flow prej v tem delu, namesto da
DORA silite odgovarjati na vprašanje, za katero ni bila zasnovana.

## Vprašanja za razpravo z ekipo

1. **Ali vse štiri metrike DORA instrumentiramo iz cevovoda ali so katere
   samoporočane ocene?** Okvir, zgrajen na objektivnem, raziskovalno potrjenem
   merjenju, izgubi veliko vrednosti v trenutku, ko številka postane najboljša
   ocena. Revidirajte dejanski vir podatkov vsake metrike (tema 1.5).

2. **Ali imajo vse ekipe, ki jih primerjamo z metrikami DORA, iste definicije
   uvedbe, spremembe in odpovedi?** Primerjava ekip z različnimi definicijami v
   resnici ni primerjava in lahko povzroči nepoštene sodbe o relativni
   uspešnosti.

3. **Je kdo v organizaciji kdaj uporabil metriko DORA v oceni uspešnosti
   posameznika, formalno ali neformalno?** To je najbolj škodljiva zloraba okvira
   in se pogosto zgodi tiho. Vprašajte neposredno in bodite pripravljeni na
   neprijeten, a potreben odgovor.

4. **Ali so lahko naše številke DORA odlične, medtem ko se je porazdelitev toka
   (tema 2.3) tiho premaknila k predelavi ali stran od funkcij?** To je natanko
   vrzel, ki je sama DORA ne vidi. Potegnite oba nabora številk skupaj in
   preverite, ali pripovedujeta skladno zgodbo.

5. **Ko se ena od naših metrik DORA premakne, ali imamo diagnostiko metrik toka
   za razlago?** Sama številka DORA pove, da se je nekaj spremenilo, ne kaj.
   Preverite, ali ekipe na vprašanje »zakaj je lead time ta mesec narasel«
   odgovorijo s podatki ali le z domnevami.

6. **Kako bi se naše štiri številke DORA spremenile, če bi namenoma poskusili
   izigrati vsako, in ali bi to opazili?** Preglejte pogostost uvajanja, lead
   time, stopnjo neuspešnih sprememb in čas okrevanja eno za drugo, praktična
   uporaba osrednje discipline teme 1.2 na tem konkretnem okviru.

## Pogled po sektorjih

**Startup.** Hitrostne metrike DORA navadno pridejo naravno majhni ekipi, ki že
pogosto uvaja; težja disciplina je pošteno instrumentirati stopnjo neuspešnih
sprememb in čas okrevanja namesto predpostavke o stabilnosti, ker se še nič ni
hudo pokvarilo. Zgodnje parjenje DORA s četudi neformalno delitvijo elementov
toka (tema 2.2) prepreči lažen občutek zdravja dostave zgolj okoli hitrosti
cevovoda.

**Malo podjetje.** Večina sodobnih platform CI/CD in nadzora različic izvozi
podatke o pogostosti uvajanja in lead time z minimalno nastavitvijo; povezovanje
uvedb z incidenti za stopnjo neuspešnih sprememb navadno zahteva več ročnega dela.
Začnite z dvema metrikama hitrosti in spremljanje stabilnosti dodajte, takoj ko
obstaja neformalni dnevnik incidentov za povezovanje.

**Veliko podjetje.** Največja preostala vrednost DORA v tem obsegu je poštena,
dosledna medekipna primerjava za odločitve o naložbah v platforme. Definicije
poenotite po vsej organizaciji (tema 1.4), instrumentacijo avtomatizirajte
osrednje in vsako poročilo DORA parite s pogledom porazdelitve toka, da vodstvo
hitrost cevovoda in mešanico vrednosti vidi skupaj, ne enega brez drugega.

**Javna uprava.** Metrike DORA programu posodobitve še vedno dajo obranljiv,
raziskovalno podprt način, da nadzornim organom pokaže izboljšanje mehanike
dostave. Poročajte vse štiri skupaj, nikoli ne izbirajte laskave polovice, in jih
parite s porazdelitvijo toka, da poročilo odgovori tudi na težje, pomembnejše
vprašanje, kaj hitrejši cevovod dejansko dostavlja.

## Primeri

**Veliko podjetje.** Program posodobitve platforme velikega telekomunikacijskega
podjetja je vse štiri metrike DORA dosledno instrumentiral v štiridesetih
produktnih ekipah in pokazal pravi premik iz pasov nizke v visoko uspešnost v
osemnajstih mesecih, pogostost uvajanja približno desetkrat višja, lead time iz
tednov v dni, stopnja neuspešnih sprememb ravna. Član upravnega odbora je ob
predstavitvi vprašal nekaj, na kar številke DORA same niso mogle odgovoriti:
koliko hitrejše dostave je bila nova vrednost za stranke in koliko predelava.
Inženirska organizacija ni imela odgovora, dokler naslednje četrtletje ni uvedla
razvrščanja elementov toka, ki je pokazalo, da je delo na funkcijah kot delež
skupnega izložka dejansko padlo, medtem ko so se hitrostne številke DORA
izboljšale, ugotovitev, ki je preoblikovala prednosti programa za naslednje leto.

**Javna uprava.** Urad za posodobitev IT zvezne države je metrike DORA uvedel kot
pogodbeni pogoj za primerjavo dostavne zmožnosti več konkurenčnih ekip
dobaviteljev, učinkovita raba primerljivosti okvira. Visoka pogostost uvajanja
enega dobavitelja se je ob obveznem poročanju stopnje neuspešnih sprememb
pokazala povezana s stopnjo odpovedi, skoraj trikrat višjo od tekmecev,
informacija, ki je neposredno vplivala na odločitev o podaljšanju pogodbe. Urad
je pozneje v iste pogodbe dodal zahtevo po porazdelitvi toka, ko je odkril, da je
dobavitelj z najboljšimi številkami DORA tudi tisti, ki porablja najmanjši delež
zmogljivosti za varnostna popravila, ki jih pogodba izrecno zahteva.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos dobrega sprejema DORA v njenem pravem obsegu je obranljiv, z dokazi
podprt odgovor na »ali postaja naš cevovod dostave hitrejši in varnejši«, kar
ostaja eno od lažje obvladljivih vprašanj v inženirstvu za samozavesten odgovor.
Ta odgovor utemelji naložbe v platforme in orodja z resničnimi številkami in
vodstvu omogoča primerjati tekmujoče naložbe na pošteni, dosledni podlagi, kot
vedno.

Skupni stroški lastništva so delo z integracijo, ki poveže dogodke uvedbe z
zapisi incidentov za stopnjo neuspešnih sprememb in čas okrevanja, netrivialno
po veliki, raznorodni pokrajini orodij. Dodatni strošek parjenja DORA s temami
okvira Flow prej v tem delu je sorazmerno majhen, ker je razvrščanje elementov
toka poročevalski dogovor nad obstoječim delom, ne vzporeden merilni sistem,
donos, ujetje prav slepe pege mešanice vrednosti, ki jo ponazarja zgornji
telekomunikacijski primer, pa je te skromne dodatne naložbe vreden.

## Protivzorci in pasti

- **Obravnavanje DORA kot celotne slike zdravja dostave:** vektor izigravanja,
  ki mu je umestitev te teme namenjena nasprotovati. Organizacija lahko predstavi
  res odlične številke DORA, hitre, pogoste, stabilne uvedbe, medtem ko se je
  dejansko dostavljena vrednost tiho premaknila k predelavi ali stran od funkcij,
  in štiri metrike DORA same tega premika nikoli ne razkrijejo, ker zanj niso bile
  zasnovane. Varovalo je parjenje vsakega poročila DORA s porazdelitvijo toka
  (tema 2.3), da je hiter, stabilen cevovod, ki dostavlja napačno mešanico dela,
  viden namesto zamenjan za pravo zdravje dostave.
- **Poročanje le hitrostne polovice DORA:** izniči osrednjo ugotovitev okvira, da
  se hitrost in stabilnost pri uspešnih gibljeta skupaj.
- **Raba metrik DORA v ocenah uspešnosti posameznikov:** poruši statistično
  veljavnost okvira in vabi k močnemu izigravanju.
- **Primerjava ekip z nedoslednimi definicijami:** ustvari primerjave, ki so
  videti poštene, a niso.
- **Samoporočane številke DORA namesto instrumentiranih iz cevovoda:** vnese
  prav tisto pristranskost, ki jo je okvir zasnovan odpraviti.
- **Obravnavanje DORA kot diagnostične namesto zbirne:** ekipo pusti brez
  razlage premika številke brez plasti metrik toka pod njo.

## Model zrelosti

- **Raven 1, Začetek:** Metrike DORA se, če sploh, samoporočajo, nedosledno
  opredeljujejo in nikoli ne parijo s podatki o toku.
- **Raven 2, Razvoj:** Nekatere ekipe DORA instrumentirajo iz cevovoda, a
  definicije se razlikujejo in ni protiuteži porazdelitve toka za preverjanje.
- **Raven 3, Standardizacija:** Vse štiri metrike DORA se dosledno instrumentirajo
  iz podatkov cevovoda in incidentov s skupnimi definicijami in se redno
  prikazujejo ob porazdelitvi toka.
- **Raven 4, Upravljanje:** Metrike DORA in toka se na vseh ravneh organizacije
  pregledujejo skupaj kot standardni par, DORA pa se nikoli ne uporablja za
  ocenjevanje posameznikov.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretne primere, ko je
  porazdelitev toka ujela težavo z mešanico vrednosti, ki so jo odlične številke
  DORA same skrile, in oba okvira namenoma uporablja za različna vprašanja, na
  katera odgovarjata.

## Ideje za razpravo

1. Kam nas naše štiri metrike DORA trenutno pošteno umeščajo na lestvici uspešnosti?
2. Ali so lahko naše številke DORA videti odlične, medtem ko se je porazdelitev toka tiho odmaknila? Smo kdaj preverili?
3. Je kdo kdaj uporabil številko DORA za sojenje posameznika, četudi neformalno?
4. Če bi tekmec objavil številke DORA, ali bi se naše z njimi primerjale ugodno in ali bi primerjava res povedala, kdo dostavlja več resnične vrednosti?

## Ključne ugotovitve

- Štiri metrike DORA, **pogostost uvajanja, lead time, stopnja neuspešnih
  sprememb in čas okrevanja**, po zasnovi parijo hitrost s stabilnostjo in ostajajo
  res raziskovalno potrjene.
- Knjiga DORA umešča **na konec tega dela**, ker meri cevovod, ne vrednosti, ki
  teče po njem; za polnejšo sliko jo parite s porazdelitvijo toka (tema 2.3).
- Osrednji vektor izigravanja je **zamenjava odličnih številk DORA za popolno
  zdravje dostave**; varovalo je vedno poročati DORA ob porazdelitvi toka.
- **Metrik DORA nikoli ne uporabljajte v ocenah uspešnosti posameznikov**;
  veljavnost okvira je odvisna od merjenja na ravni sistema, ne posameznika.
- Ko se ena od številk DORA premakne, uporabite **metrike toka kot diagnostično
  plast** pod njenimi zbirnimi številkami.

## Viri in nadaljnje branje

- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme.
  [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
