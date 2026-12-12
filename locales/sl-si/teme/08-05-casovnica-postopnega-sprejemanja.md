# 8.5 Časovnica postopnega sprejemanja

## Pregled in motivacija

Ta tema sklene del 8 in vsebino te knjige z vprašanjem, ki si ga verjetno
zastavlja vsak bralec, ki je prišel do sem: glede na vse, kar knjiga obravnava,
sedeminštirideset tem, ki zajemajo dostavo, izkušnjo razvijalcev, kakovost kode,
poslovne izide, zanesljivost, varnost in premik dobe UI, kje organizacija v
resnici začne. Pošten odgovor te teme je: ne povsod hkrati. [Uvajanje velikega
poka](https://en.wikipedia.org/wiki/Big_bang_adoption) celotnega obsega knjige, poskušano naenkrat, neposredno krši
osrednje napotke teme 8.3, ker je obsežen, celovit program metrik, uveden čez
noč, natanko vrsta spremembe, ki vzbudi strah in izigravanje namesto zaupanja.

Ta tema namesto tega ponuja konkretno, fazno zaporedje, zgrajeno na preprostem,
doslednem načelu, ponovljenem po vsej knjigi: začnite s temelji, vrednost
dokažite v ozkem obsegu, nato namerno širite in nikoli ne preskočite dela z
upravljanjem in kulturnim zaupanjem iz tem 1.4 in 8.3 v prid neposrednemu skoku
k prefinjenim, celovitim metrikam. To zaporedje ni poljubno; sledi strukturi
odvisnosti, ki jo vzpostavljajo deli knjige sami, temelji iz dela 1 morajo res
priti prvi, ker vsak poznejši del predpostavlja upravljanje, usmerjenost k
izidom in statistično pismenost, ki jih vzpostavljajo teme 1.1 do 1.6.

Za velike ekipe je fazna časovnica tisto, kar celoten obseg knjige naredi
dosegljiv namesto preplavljajoč. Velika podjetja lahko z zaporedjem te teme
načrtujejo res večletrtletno ali večletno uvajanje programa metrik z realnimi
mejniki; javne organizacije, ki morajo naložbo v metrike pogosto utemeljevati
proračunskemu ali nadzornemu postopku postopoma namesto z eno veliko zahtevo,
lahko faze te teme uporabljajo kot naravne kontrolne točke za prikaz vrednosti
in zahtevo po nadaljnji naložbi.

## Ključna načela

- **Najprej temelji, vedno.** Upravljanja (tema 1.4), usmerjenosti k izidom
  (tema 1.3) in gradnje kulturnega zaupanja (tema 8.3) ni mogoče preskočiti v
  prid neposrednemu skoku k prefinjenim metrikam.
- **Vrednost dokažite v ozkem obsegu, preden širite.** Ena ekipa ali ena družina
  metrik, dobro opravljena in zaupanja vredna, je močnejši temelj kot celovito,
  slabo opravljeno uvajanje.
- **Zaporedje določajte po odvisnosti, ne po zaznani pomembnosti.** Nekatere
  družine metrik v knjigi so odvisne od temeljev, ki jih prej postavijo druge
  teme.
- **Vsaka faza naj da prikazljiv, poročljiv rezultat,** ki upraviči nadaljnjo
  naložbo v naslednjo fazo.
- **To je časovnica, ki jo je treba prilagoditi, ne togo, univerzalno
  predpisilo.** Konkretno izhodišče in prednosti organizacije naj oblikujejo
  dejanski tempo.

## Priporočila

### Faza 1: Temelji in upravljanje (del 1)

Preden instrumentirate eno samo družino metrik, vzpostavite disciplino
upravljanja, ki jo opisuje tema 1.4: predlogo listine metrik, jasno politiko
diagnostično proti ocenjevalnemu (tema 1.1) in osnove statistične pismenosti iz
teme 1.6, skupne vsem, ki bodo podatke razlagali. Ta faza še ne proizvede
nadzornih plošč; proizvede organizacijske temelje, od katerih je odvisna vsaka
poznejša faza. Preskok te faze zaradi hitrosti je v praksi najpogostejši način,
kako se napotki knjige spodkopljejo, ker vsaka poznejša metrika podeduje
kakovost upravljanja, ali njeno pomanjkanje, ki jo je vzpostavila ta faza.

### Faza 2: Ena pilotna ekipa, metrike DORA, le diagnostično (del 2)

Izberite eno ekipo, najbolje voljno in zavzeto, ne po mandatu, in
instrumentirajte metrike DORA iz dela 2 s samodejno instrumentacijo (tema 1.5)
namesto samoporočanja, v čisto diagnostičnem načinu z neposrednim
upoštevanjem napotkov teme 8.3 o gradnji zaupanja. To naj teče vsaj polno
četrtletje, preden širite, in jo uporabite kot preizkusni poligon za predlogo
listine upravljanja in pristop k zasnovi plošč (tema 8.1), preden se katerima
zavežete v širšem obsegu.

### Faza 3: Metrike dostave razširite po organizaciji, dodajte izkušnjo razvijalcev (dela 2 in 3)

Ko pilot pokaže pravo vrednost in, ključno, trajno zaupanje (brez incidentov
zlorabe ali en dobro obravnavan po napotkih teme 8.3), instrumentacijo DORA
razširite na dodatne ekipe in po vsej organizaciji uvedite prvo anketo o
izkušnji razvijalcev (tema 3.7). V tej fazi se disciplina diagnostičnega proti
ocenjevalnemu sooči s prvim pravim preizkusom v obsegu, njeno skrbno vzdrževanje
tu pa določi ton za vse nadaljnje.

### Faza 4: Metrike kakovosti kode in izidov (dela 4 in 5)

Ko so temelji dostave in izkušnje razvijalcev vzpostavljeni in zaupanja vredni,
dodajte metrike kakovosti kode iz dela 4, s prednostjo analize vročih točk (tema
4.3) in spremljanja tehničnega dolga (tema 4.5) kot najvzvodnejših izhodišč, in
začnite graditi infrastrukturo za telemetrijo izidov, za katero tema 7.4 trdi,
da naj sčasoma postane težišče programa, z začetkom pri stopnji ubežnih napak
(tema 5.1) in prevzemu funkcij (tema 5.2) kot najlažje instrumentiranih
metrikah izidov.

### Faza 5: Zanesljivost, varnost in ponovna umeritev za dobo UI (dela 6 in 7)

Za najbolj kritične storitve vzpostavite formalne cilje ravni storitve in
proračune napak (tema 6.1), zgradite neobtoževalno prakso metrik incidentov
(tema 6.2) in, če organizacija sprejema ali je sprejela orodja za razvoj ob
pomoči UI, opravite revizijo metrik za dobo UI, ki jo priporoča tema 7.1. Ta faza
pogosto poteka delno vzporedno s fazo 4 namesto strogo zaporedno, ker imata
delo z zanesljivostjo in varnostjo pogosto lastno neodvisno nujnost.

### Tekoče: združena ocena zrelosti in nenehna naložba

Ko so osrednje faze vzpostavljene, sprejmite združeno oceno zrelosti iz teme 8.4
kot ponavljajočo se, letno prakso in z njenimi ugotovitvami usmerjajte tekočo
naložbo, namesto da časovnico obravnavate kot dokončano, ko je bila vsaka faza
tehnično dotaknjena. Program metrik je trajna organizacijska zmogljivost, ne
projekt z določenim koncem, ta tekoča faza pa to resničnost neposredno odraža.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Veliki pok, celovito uvajanje | Hitra, celovita pokritost od začetka | Visoko tveganje strahu in izigravanja (tema 8.3); brez preizkušenih temeljev upravljanja |
| Fazno uvajanje, najprej temelji | Pred širjenjem zgradi zaupanje in upravljanje; vsaka faza se dokaže | Počasneje do polne pokritosti; zahteva trajno, večletrtletno zavezo |
| Fazno uvajanje, najprej metrike (brez upravljanja) | Hitrejši začetni rezultati na plošči | Šibko upravljanje se prenese v vsako poznejšo fazo; večje dolgoročno tveganje |
| Priložnostno, oportunistično sprejemanje brez časovnice | Prožno, odzivno na takojšnje potrebe | Daje neskladno, težko upravljivo pokritost in ponavlja napake fazo za fazo |

Osrednja napetost je **hitrost do celovite pokritosti proti zaporedju z
najprej temelji**. Organizacije pod pritiskom po hitrih rezultatih mika
preskočiti delo z upravljanjem iz faze 1 in neposredno preiti na
instrumentacijo metrik, a kumulativni argument knjige, od discipline upravljanja
teme 1.4 do napotkov za gradnjo zaupanja teme 8.3, je, da preskok temeljev da
hitrejši, a temeljno šibkejši program. Napetost razrešite z zavezo faznemu
zaporedju in z uporabo prikazljivega rezultata vsake faze (ključno priporočilo
teme 8.5) za utemeljitev nadaljnje naložbe, namesto da poskušate pokazati
celovite rezultate, preden jih temelji lahko nosijo.

## Vprašanja za razpravo z ekipo

1. **Kje v tem faznem zaporedju organizacija v resnici, pošteno ocenjeno,
   trenutno stoji?** Trenutno stanje neposredno preslikajte na pet faz; mnoge
   organizacije ob pošteni oceni ugotovijo, da imajo instrumentirane metrike iz
   poznejše faze, ne da bi res dokončale temeljne prejšnje.

2. **Smo temelje upravljanja iz faze 1 preskočili v prid neposrednemu prehodu k
   instrumentaciji in če da, kaj nas je to stalo?** To se neposredno navezuje na
   oceno zrelosti iz teme 8.4; šibko upravljanje, odkrito pozno, je drago
   popravljati nazaj.

3. **Kako bi bila videti prava, voljna pilotna ekipa pri nas, če še nobene nismo
   vodili?** Prepoznajte konkretno, resnično kandidatno ekipo namesto
   abstraktnega in se pogovorite, kaj bi jo posebej naredilo dobro kandidatko.

4. **Kateri prikazljivi rezultat je dala vsaka dokončana faza in smo ga
   uporabili za utemeljitev naložbe v naslednjo?** Če ne morete pokazati
   konkretnega, sporočenega rezultata dokončane faze, je ta vrzel vredna
   imenovanja.

5. **Ali fazi 4 in 5 pri nas tečeta v ustrezni vzporednosti ali je ena
   zanemarjena v prid drugi?** Pogovorite se, ali bi moral konkretni profil
   tveganja organizacije, bolj dostavno ali bolj zanesljivostno usmerjen, to
   vzporedno zaporedje oblikovati drugače od privzetega iz te teme.

6. **Smo vzpostavili tekočo, ponavljajočo se prakso ocenjevanja zrelosti iz teme
   8.4 ali se naša časovnica dejansko konča, ko so začetne faze tehnično
   dokončane?** Časovnica brez te tekoče faze tvega, da program metrik obravnava
   kot dokončan projekt namesto kot trajno zmogljivost, za kakršno knjiga trdi,
   da mora biti.

## Pogled po sektorjih

**Startup.** To celotno večfazno časovnico je verjetno mogoče bistveno
stisniti, ker lahko majhna organizacija temeljno upravljanje in pilotne faze
opravi v tednih namesto četrtletjih. Faze 1 ne preskočite v celoti niti v
majhnem obsegu, ker je navade upravljanja, vzpostavljene zgodaj, veliko lažje
ohraniti kot vpeljati nazaj z rastjo organizacije.

**Malo podjetje.** Tempo časovnice prilagodite dejanski zmogljivosti namesto
poskusa vsake faze v opisanem zaporedju; malo podjetje se lahko razumno ustavi
po fazi 2 ali 3, z metrikami dostave in izkušnje razvijalcev, in prefinjeno delo
z izidi in zanesljivostjo iz delov 4 do 6 odloži, dokler organizacija ne zraste
dovolj, da ga res potrebuje in zmore podpreti.

**Veliko podjetje.** To časovnico izrecno načrtujte kot večletrtletni ali
večletni program z realnimi mejniki in prikazljivi rezultat vsake faze uporabite
kot formalno kontrolno točko za zagotovitev nadaljnjega pokroviteljstva vodstva
in proračuna, namesto da poskušate celoten obseg utemeljiti vnaprej v enem
poslovnem primeru.

**Javna uprava.** Faze te teme uporabite kot naravne, postopne kontrolne točke
poročanja proračunu ali nadzornemu organu, z zahtevo po nadaljnji naložbi ob
vsaki meji faze na podlagi dokazanega, dokumentiranega rezultata prejšnje
faze namesto ene velike vnaprejšnje zahteve, ki bi lahko naletela na več skepse
ali težav pri naročanju.

## Primeri

**Veliko podjetje.** Zdravstveno-tehnološko podjetje je to časovnico izrecno
sprejelo kot okvir strukturiranja programa metrik: temelje upravljanja iz faze 1
je dokončalo v šestih tednih, pilot DORA z eno ekipo izvajalo polno četrtletje
in šele nato v fazi 3 razširilo na polno organizacijsko pokritost metrik
dostave, približno pet mesecev po začetku. Z namernim takim tempom se je
podjetje izognilo vzorcu izigravanja iz strahu, ki ga tema 8.3 opisuje kot
tveganje hitrejših, manj discipliniranih uvajanj, pilotna ekipa iz faze 2 pa je
postala neformalna notranja zagovornica širitve programa, ker je iz prve roke
izkusila, da je bila zaveza le diagnostičnosti skozi vse pilotno četrtletje res
spoštovana.

**Javna uprava.** Državna tehnološka agencija je fazno zgradbo te teme izrecno
uporabila za zaporedje proračunskih zahtev nadzornemu odboru, najprej je
financiranje faz 1 in 2 zahtevala kot začetno skromno pilotno naložbo, nato pa
se je k odboru vrnila z dokumentiranimi rezultati faze 2, izboljšano pogostostjo
uvajanja in stabilno stopnjo neuspešnih sprememb pilotne ekipe, kot konkretnim
dokazom za večjo zahtevo za fazi 3 in 4 v naslednjem proračunskem ciklu. Ta
postopni, na dokazih utemeljeni pristop financiranja je uspel, kjer je bila
prejšnja, celovitejša vnaprejšnja zahteva za celoten obseg programa metrik
agencije zavrnjena kot prevelika in premalo utemeljena z dokazanimi rezultati.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos fazne časovnice z najprej temelji je program metrik, ki dejansko deluje,
zaupanja vreden, dobro upravljan, res uporabljan za odločitve, namesto
celovito videza, a s strahom pokvarjenega ali slabo upravljanega programa, ki ga
tvega hitrejše uvajanje. Zgornji zdravstveno-tehnološki primer to kaže
neposredno: namerni tempo je ustvaril pravo zaupanje in notranje zagovorništvo,
ki bi ga hitrejše uvajanje verjetno spodkopalo.

Skupni stroški lastništva so čas: ta časovnica res dlje doseže polni obseg kot
uvajanje velikega poka. Ta časovni strošek je neposredna, nujna cena zaupanja in
temeljev upravljanja, za katere se vsa knjiga zavzema od uvodnih tem, zgornji
primer javne uprave pa kaže pravo, praktično sekundarno korist: postopne, na
dokazih utemeljene faze je pogosto lažje financirati in utemeljiti kot eno
samo veliko, nepreizkušeno vnaprejšnjo zahtevo.

## Protivzorci in pasti

- **Celovito uvajanje velikega poka, poskušano naenkrat:** krši osrednje napotke
  teme 8.3 in tvega strah in izigravanje od začetka.
- **Preskok temeljev upravljanja iz faze 1 zaradi hitrosti:** šibko upravljanje
  se podeduje v vsako poznejšo fazo, popravljati ga nazaj je drago.
- **Izbira nevoljne ali z mandatom določene pilotne ekipe za fazo 2:** spodkoplje
  namen gradnje zaupanja, ki naj mu pravi pilot služi.
- **Neizdelan ali nesporočen prikazljivi rezultat posamezne faze:** izgubi
  dokazno podlago za utemeljitev nadaljnje naložbe v naslednjo fazo.
- **Obravnavanje časovnice kot dokončane, ko je vsaka faza tehnično
  dotaknjena:** spregleda tekočo, nenehno prakso ocenjevanja zrelosti, ki jo
  tema 8.4 priporoča kot trajno, ne enkratno disciplino.
- **Togo sledenje privzetemu zaporedju te teme ne glede na dejanski profil
  tveganja organizacije:** to časovnico je treba prilagoditi, ne uporabljati
  mehansko brez presoje.

## Model zrelosti

- **Raven 1, Začetek:** Časovnice ni; sprejemanje metrik, če sploh poteka, je
  priložnostno in brez zaporedja.
- **Raven 2, Razvoj:** Nekatere faze so bile poskušane, a temeljno delo z
  upravljanjem je bilo preskočeno ali nepopolno, rezultati faz pa niso
  sistematično dokumentirani.
- **Raven 3, Standardizacija:** Fazna časovnica po zaporedju te teme z najprej
  temelji je dokumentirana in se dejavno upošteva, vsaka faza pa da prikazljiv
  rezultat.
- **Raven 4, Upravljanje:** Rezultati faz se sistematično uporabljajo za
  utemeljitev nadaljnje naložbe, časovnica pa je namerno prilagojena
  konkretnemu profilu tveganja in prednostim organizacije.
- **Raven 5, Orkestracija:** Organizacija je dokončala celotno časovnico in kot
  trajno zmogljivost vzdržuje tekočo prakso ocenjevanja zrelosti iz teme 8.4, z
  dokazano, večletno bero fazne, zaupanje gradeče naložbe v metrike.

## Ideje za razpravo

1. Kje v tem faznem zaporedju organizacija dejansko trenutno stoji?
2. Smo temeljno fazo upravljanja preskočili ali skrajšali in kaj nas je to stalo?
3. Kako bi bila videti prava, voljna pilotna ekipa za našo naslednjo širitev?
4. Kateri prikazljivi rezultat zadnje faze bi lahko upravičil našo naslednjo naložbeno zahtevo?
5. Smo vzpostavili tekočo prakso ocenjevanja zrelosti ali se časovnica dejansko konča?

## Ključne ugotovitve

- Napotke knjige sprejemajte **po fazah, najprej temelje,** nikoli kot uvajanje
  velikega poka, ki tvega strah in izigravanje.
- **Faze 1 (upravljanje) ni mogoče preskočiti;** vsaka poznejša faza podeduje
  kakovost upravljanja, ki jo ta faza vzpostavi.
- Vrednost in zaupanje dokažite s **pravo, voljno pilotno ekipo,** preden obseg
  razširite po organizaciji.
- Vsaka faza naj da **prikazljiv, poročljiv rezultat,** ki upraviči nadaljnjo
  naložbo v naslednjo.
- Dokončanje časovnice obravnavajte kot začetek **tekoče, trajne prakse**
  (ponavljajoča se ocena zrelosti iz teme 8.4), ne kot končan projekt.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (dokazna podlaga za družine metrik, ki jih ta
  časovnica razporeja).
- *Leading Change*, by John P. Kotter (načela upravljanja organizacijskih
  sprememb, uporabna pri faznem uvajanju programa metrik).
- *The Lean Startup*, by Eric Ries (zanka zgradi-izmeri-nauči se, na kateri
  temelji fazni pristop te teme, najprej dokazati vrednost, nato širiti).
- Napotki ameriškega Government Accountability Office (GAO) o merjenju
  uspešnosti in zakonu GPRA Modernization Act: praksa postopnega, na dokazih
  utemeljenega financiranja javnih programov.
