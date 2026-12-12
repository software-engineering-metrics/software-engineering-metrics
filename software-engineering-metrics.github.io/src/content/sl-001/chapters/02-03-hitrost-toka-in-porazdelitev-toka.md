# 2.3 Hitrost toka in porazdelitev toka

## Pregled in motivacija

**Hitrost toka** je število elementov toka (tema 2.2), dokončanih v določenem
obdobju, mera [pretočnosti](https://en.wikipedia.org/wiki/Throughput) v okviru
Flow. **Porazdelitev toka** je delež vsake vrste elementa toka, funkcij, napak,
tveganj in dolga, med elementi, dokončanimi v istem obdobju. Metriki sta
zasnovani, da ju berete skupaj: hitrost sama odgovori na »koliko smo
dostavili«, porazdelitev sama na »kakšno delo je to bilo«, a nobeno vprašanje
brez drugega ne pomeni veliko. Ekipa lahko dvigne hitrost, medtem ko se
porazdelitev tiho premika stran od funkcij k predelavi napak, kar je na grafu
hitrosti videti kot pospeševanje in je v resnici simptom padajoče kakovosti.

To parjenje je ista disciplina, ki jo tema 1.2 zahteva od vsake družine metrik v
tej knjigi: nikoli ne poročajte številke hitrosti brez varovala, ki pokaže,
koliko je ta hitrost stala. Hitrost toka je najbolj neposredna posplošitev
metrike pretočnosti v tem delu, po duhu bližja pogostosti uvajanja (tema 2.10)
kot katerikoli drugi številki v knjigi, a se zaveda vrst elementov na način, na
katerega se pogostost uvajanja nikoli ni. Pogostost uvajanja vam pove, kako
pogosto koda pride v produkcijo; hitrost toka v paru s porazdelitvijo pove,
kako pogosto v produkcijo pride vrednost in kakšna.

Za velike ekipe z veliko hkratnimi tokovi vrednosti ta par razkrije vzorec, ki
ga ena sama številka pretočnosti popolnoma skrije: tok vrednosti, katerega
hitrost je videti zdrava, porazdelitev pa se je tiho premaknila skoraj v čisto
delo s funkcijami in tiho izstradala zmogljivost za dolg in tveganja, za katero
je tema 2.2 opozorila, da potrebuje namerno zaščito. Velika podjetja, ki
primerjajo pretočnost med produktnimi linijami, in vladne agencije, ki o
dostavnem izložku poročajo nadzornim organom, ta par potrebujejo, da surovega
izložka ne zamenjajo za pristen, vzdržen napredek.

## Ključna načela

- **Hitrost brez porazdelitve skrije, kaj je bilo dejansko dostavljeno.**
  Naraščajoče število elementov ne pove, ali je to število zdravo, izigrano ali
  tiho nagnjeno k najlažjemu delu.
- **Porazdelitev brez hitrosti skrije obseg.** Zdravo videti odstotna delitev ne
  pomeni veliko, če ne veste, koliko skupnega dela predstavlja.
- **Metriki je treba vedno poročati skupaj.** To je neposredna uporaba načela
  parjenja z varovali iz teme 1.2 na podatkih o toku.
- **Hitrost je izpostavljena enakemu izigravanju z nadomestkom kot vsaka
  metrika štetja elementov.** Razbijanje težkega dela na veliko majhnih, lahkih
  elementov napihne število, ne da bi dostavilo sorazmerno več vrednosti.
- **Zdrava porazdelitev je odvisna od konteksta, ne stalen cilj.** Tema 2.2 to
  obravnava poglobljeno; hitrost in porazdelitev naj vedno razlagate glede na
  cilj, ki ga kontekst nakazuje.

## Priporočila

### Hitrost toka poročajte kot trendno črto, nikoli kot številko enega obdobja

Število elementov enega obdobja je šumno in ga je lahko napak prebrati.
Hitrost toka izrišite čez več zaporednih obdobij in glejte trend, ne posamezne
točke, ista disciplina, ki jo tema 1.6 priporoča za vsako časovno metriko z
naravnim nihanjem.

### Hitrosti toka nikoli ne predstavite brez porazdelitve ob njej

To obravnavajte kot strogo pravilo za vsako ploščo ali poročilo, ne kot lepo
dodatno stvar. Graf hitrosti sam vabi prav tisto napačno branje, s katerim se
tema začne: naraščajoča pretočnost, ki je v resnici naraščajoč delež predelave
ali lahkih funkcij, ki odrivajo zmogljivost za dolg in tveganja. Oboje vedno
postavite na isti pogled.

### Hitrost utežite po velikosti ali zahtevnosti, kadar se velikosti močno razlikujejo

Surovo število elementov enovrstično spremembo konfiguracije in večtedensko
arhitekturno migracijo obravnava kot enakovredni, kar vabi isto izigravanje z
nadomestkom, ki ga knjiga že imenuje pri pogostosti uvajanja (tema 2.10):
razbijanje težkega dela na veliko majhnih elementov napihne število, ne da bi
dostavilo sorazmerno več. Kjer se velikosti močno razlikujejo, hitrost utežite z
grobo oceno velikosti ali zahtevnosti ali ob surovem številu spremljajte
povprečno velikost elementa, da je krčenje povprečne velikosti ob rastočem
številu vidno namesto skrito.

### Porazdelitev toka spremljajte glede odmika, ne le trenutnega posnetka

Najkoristnejši signal v porazdelitvi toka redko so natančni odstotki tega
obdobja; je smer spreminjanja čez več obdobij. Stalen odmik, funkcije rastejo,
dolg in tveganja pa se tiho krčijo, je vreden odprtja z deležniki veliko preden
postane težava s kakovostjo ali varnostjo, za katero tema 2.2 opozarja, da se pri
vzorcu tovarne funkcij nabira neopazno.

### Hitrost toka med tokovi vrednosti primerjajte le zelo previdno

Dva toka vrednosti z različno drobnostjo elementov, različnimi velikostmi ekip
ali različnimi fazami produkta samo po surovi hitrosti nista neposredno
primerljiva, ista težava poštenosti, ki jo tema 2.10 imenuje za pogostost
uvajanja med ekipami. Hitrost najprej uporabljajte za trend enega toka in
primerjavo med tokovi poskusite šele, ko potrdite res primerljive definicije in
drobnost elementov.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Sama hitrost po surovem številu | Preprosta za izračun in razlago | Izpostavljena izigravanju z nadomestkom; skrije, kakšna vrednost je bila dostavljena |
| Hitrost v paru s porazdelitvijo | Skupaj pokaže obseg in mešanico vrednosti | Za smiselnost zahteva disciplinirano razvrščanje elementov (tema 2.2) |
| Hitrost, utežena po velikosti | Upira se izigravanju z razbijanjem | Zahteva dosledno, dogovorjeno metodo ocenjevanja velikosti v ekipi |
| Primerjava hitrosti med tokovi vrednosti | Koristna za naložbene odločitve na ravni portfelja | Lahko nepoštena brez potrditve primerljivih definicij |

Osrednja napetost je **preprostost proti odpornosti na izigravanje**. Surovo
število elementov je najlažje izračunati in razložiti, a ga je tudi najlažje
napihniti z razbijanjem težkega dela na veliko drobcev. Napetost razrešite tako,
da primarno metriko ohranite preprosto, surovo hitrost v paru s porazdelitvijo,
uteževanje po velikosti pa prihranite za tokove vrednosti, kjer se velikosti
znano tako razlikujejo, da je preprosto štetje postalo dejavno zavajajoče.

## Vprašanja za razpravo z ekipo

1. **Ali je ob poročanju hitrosti toka porazdelitev vedno prikazana ob njej ali
   hitrost včasih stoji sama?** Številka hitrosti brez porazdelitve je po
   osrednjem načelu teme nepopolna slika. Preverite dejanske plošče in poročila
   glede te vrzeli.

2. **Se je povprečna velikost elementa spremenila ob naraščajoči hitrosti in ali
   bi to vedeli?** Krčenje povprečne velikosti ob rastočem številu je značilen
   podpis izigravanja z nadomestkom pri elementih toka. Potegnite dejanske
   podatke, namesto da predpostavite, da vzorca ni.

3. **Smo kdaj primerjali svojo hitrost s hitrostjo druge ekipe, ne da bi
   potrdili, da se definicije in drobnost elementov res ujemajo?** Nepoštena
   primerjava lahko ekipo potisne k izigravanju številk zgolj zaradi
   primerljivosti, kar odmeva isto tveganje, ki ga knjiga že imenuje pri
   pogostosti uvajanja.

4. **Se je naša porazdelitev toka v zadnjih obdobjih odmaknila v eno smer in ali
   se je kdo tako namenoma odločil?** Počasen odmik je lahko spregledati po
   obdobjih. Izrišite več obdobij skupaj in pošteno poiščite trend, preden
   predpostavite, da je trenutna delitev stabilna.

5. **Če bi kdo hotel napihniti našo hitrost toka brez več resničnega dela,
   kakšna bi bila najlažja pot in ali bi jo naše poročanje ujelo?** Preglejte
   konkretno mehaniko razbijanja težkih elementov na lahke in se pogovorite, ali
   bi vaša plošča ta vzorec res razkrila.

6. **Ali naši številki hitrosti in porazdelitve kdaj prideta do poslovnih
   deležnikov skupaj ali navzgor potuje le naslov hitrosti?** Načelo parjenja
   pred napačnim branjem varuje le, če odločevalci obe polovici dejansko vidijo.

## Pogled po sektorjih

**Startup.** Hitrost toka je v tem obsegu navadno lahko spremljati neformalno,
ker ima vsa ekipa grob občutek pretočnosti. Koristna disciplina je, da jo
parite s porazdelitvijo, četudi neformalno, da ustanovitelj rastočega števila
zaprtih nalog ne zamenja za pravi napredek funkcij, ko v številu v resnici
prevladuje zgodnje odpravljanje hroščev.

**Malo podjetje.** Hitrost in porazdelitev spremljajte skupaj iz lahkega orodja,
ki ga že uporabljate za razvrščanje elementov toka (tema 2.2); namenska
analitična platforma v tem obsegu ni potrebna. Navada, da ju vedno gledate drug
ob drugem, šteje več kot prefinjenost orodij.

**Veliko podjetje.** Primerjava hitrosti med tokovi vrednosti je v tem obsegu
mikavna za določanje prednosti v portfelju in prav tam je tveganje nepoštenosti
največje, ker imajo različne produktne linije upravičeno zelo različno drobnost.
Vlagajte v potrditev primerljivih definicij, preden primerjave hitrosti
uporabite za utemeljitev naložb med ekipami.

**Javna uprava.** Hitrost toka v paru s porazdelitvijo vodji tehnologije v javni
upravi da veliko močnejšo dokazno podlago za poročanje o dostavnem izložku
nadzornim organom kot sama surova pretočnost, ker pokaže ne le, koliko je bilo
dostavljeno, temveč tudi, da mešanica odraža namerno, obranljivo razporeditev med
nove funkcije, odpravljanje napak in obvladovanje tveganj.

## Primeri

**Veliko podjetje.** Platformna ekipa programskega ponudnika je tri zaporedna
četrtletja poročala stalno rastočo hitrost toka, trend, ki ga je vodstvo
praznovalo kot pospeševanje dostave. Natančnejši pogled na porazdelitev, zahtevan
šele po eskalaciji stranke zaradi ponavljajočih se hroščev, je pokazal, da je
delež »funkcij« v tej rastoči hitrosti v istem času padel s 70 % na 45 %, vrzel
pa so zapolnili popravki napak. Ekipa je dostavljala več elementov, a vse manjši
delež je bil nova vrednost; preostanek je bila predelava, ki jo je sam graf
hitrosti popolnoma zakril.

**Javna uprava.** Ekipa podatkovne platforme državne statistične agencije je
hitrost toka spremljala kot glavno dostavno metriko za letno poročilo nadzornemu
odboru. Ko je član odbora vprašal, kolikšen delež te hitrosti predstavlja nove
javne zmožnosti, je ekipa ugotovila, da številke nikoli ni razčlenila po vrstah
elementov in ne more odgovoriti neposredno. Agencija je nato uvedla parno
poročanje hitrosti in porazdelitve, ki je pokazalo, da je delo s tveganji in
skladnostjo, ki ga je sprožil nov predpis o varstvu podatkov, upravičeno porabilo
vse večji delež zmogljivosti, obranljivo razporeditev, ki jo je odbor brez
težav sprejel, ko je bila prikazana izrecno, namesto da ostane skrita v
nepojasnjenem padcu hitrosti.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos parjenja hitrosti s porazdelitvijo je poštenejši in obranljivejši prikaz
dostavnega izložka, kot ga da katerakoli številka sama. Zgornji primer
programskega ponudnika, odkritje, da je rastoča hitrost v resnici odražala
padajoč izložek funkcij, je natanko napačno branje, ki ga ta par prepreči, in
zgodnje odkritje je veliko ceneje kot spoznanje šele, ko ga izsili težava s
kakovostjo pri strankah.

Skupni stroški lastništva so minimalni, ko je razvrščanje elementov toka (tema
2.2) že vzpostavljeno: porazdelitev je preprosta združitev že razvrščenih
elementov, disciplina prikaza obeh metrik skupaj pa je poročevalski dogovor, ne
tehnična naložba. Večina stroškov priporočil te teme je bila plačana že, ko je
organizacija uvedla pošteno razvrščanje elementov toka.

## Protivzorci in pasti

- **Poročanje hitrosti toka brez porazdelitve:** vektor izigravanja v središču
  te teme. Ekipa pod dostavnim pritiskom lahko dvigne število elementov z
  dajanjem prednosti majhnim, lahkim funkcijam in izogibanjem težjim elementom
  dolga, tveganj ali napak ali z razbijanjem velikih elementov na veliko
  majhnih, samostojen graf hitrosti pa bo to prebral kot pospeševanje namesto
  dejanskega premika v tem, kar se dostavlja. Varovalo je ista disciplina
  parjenja, ki jo tema 1.2 zahteva po vsej knjigi: nikoli ne pokažite hitrosti
  brez porazdelitve in občasno preverite povprečno velikost elementa ob številu,
  da ujamete prav razbijanje.
- **Primerjava hitrosti med tokovi vrednosti z različno drobnostjo:** ustvari
  nepošteno, zavajajočo primerjavo.
- **Obravnavanje porazdelitve enega obdobja kot stabilne:** spregleda počasni,
  pomembni odmik, ki ga razkrije le pogled trenda.
- **Dopuščanje, da do poslovnih deležnikov pride le naslov hitrosti:** odpove se
  vsej zaščitni vrednosti načela parjenja.
- **Zanemarjanje povprečne velikosti elementa ob praznovanju rasti hitrosti:**
  spregleda značilni podpis izigravanja z nadomestkom.
- **Postavljanje cilja hitrosti brez sklica na porazdelitev:** vabi prav tisto
  izigravanje, pred katerim ta tema po imenu svari.

## Model zrelosti

- **Raven 1, Začetek:** Hitrost toka se, če sploh, poroča sama brez podatkov o
  porazdelitvi in nihče ni preveril izigravanja z nadomestkom.
- **Raven 2, Razvoj:** Nekatere ekipe spremljajo porazdelitev, a je v poročanju
  ne parijo dosledno s hitrostjo ali pregledujejo kot trenda.
- **Raven 3, Standardizacija:** Hitrost in porazdelitev se vedno poročata
  skupaj, gledata kot trenda, povprečna velikost elementa pa se spremlja, da se
  ujame izigravanje z nadomestkom.
- **Raven 4, Upravljanje:** Odmik porazdelitve se preiskuje proaktivno, preden
  postane težava s kakovostjo ali varnostjo, primerjave hitrosti med tokovi pa se
  delajo šele po potrditvi primerljivih definicij.
- **Raven 5, Orkestracija:** Hitrost in porazdelitev neposredno informirata
  naložbene odločitve na ravni portfelja, organizacija pa lahko pokaže konkretne
  primere, ko je odmik porazdelitve ujela in popravila pred vidno odpovedjo.

## Ideje za razpravo

1. Ali naše poročanje hitrosti toka vedno vključuje porazdelitev ali smo kdaj pokazali eno brez druge?
2. Se je naša povprečna velikost elementa toka nedavno premaknila ob spremembi hitrosti?
3. Bi vedeli, če bi se porazdelitev toka v zadnjih četrtletjih stalno odmikala?
4. Kaj bi bilo potrebno, da bi kdo napihnil našo hitrost brez več resnične vrednosti, in ali bi to opazili?

## Ključne ugotovitve

- **Hitrost toka** meri pretočnost, **porazdelitev toka** pa, kakšno delo ta
  pretočnost predstavlja. Vedno ju poročajte skupaj.
- Ta par je neposredna uporaba **načela varovala** iz teme 1.2: številke hitrosti
  nikoli ne pokažite brez konteksta njene cene.
- Osrednji vektor izigravanja je **poročanje same hitrosti**, ki lahko skrije
  premik k lahkim funkcijam ali razbijanje elementov, ki napihne število brez
  sorazmerne vrednosti.
- **Odmik porazdelitve** je najbolj viden kot trend čez več obdobij, ne v
  posnetku enega.
- **Primerjave hitrosti med tokovi vrednosti** za poštenost zahtevajo res
  primerljive definicije; brez njih zavajajo bolj, kot obveščajo.

## Viri in nadaljnje branje

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*.
  Actionable Agile Press, 2015.
