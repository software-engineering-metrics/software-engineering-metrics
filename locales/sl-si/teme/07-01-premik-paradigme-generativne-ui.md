# 7.1 Premik paradigme generativne UI

## Pregled in motivacija

Večino zgodovine programskega inženirstva je bilo pisanje kode dovolj počasno in
naporno, da je surov obseg izložka, napisane vrstice, commiti, dostavljene
funkcije, vsaj ohlapno sovpadal z dejanskim trudom in, nepopolno, s pravo
vrednostjo. Ta korelacija ni bila nikoli popolna, tema 3.4 je celo temo posvetila
temu, zakaj metrike dejavnosti zavajajo že v svetu pred UI, a je bila dovolj
močna, da so mnoge organizacije programe metrik zgradile na neizrečeni
predpostavki, da več ustvarjene kode praviloma pomeni več opravljenega dela.
Programerski pomočniki [generativne UI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) so to predpostavko
odločno porušili: orodje zdaj v sekundah ustvari velik, verjetno videti obseg
kode za delček prejšnjega stroška, ta obseg pa sam ne pove skoraj ničesar o tem,
ali nastala koda deluje, je vzdržljiva ali služi kakršnemukoli pravemu namenu.

Osrednja trditev te teme je, da gre za premik paradigme, ne postopno spremembo
orodij. Premik paradigme spremeni, kaj vaši obstoječi instrumenti v resnici
merijo, ne le, katere vrednosti poročajo. Merilnik hitrosti po menjavi motorja
avta še vedno meri hitrost; več metrik te knjige tega prehoda tako čisto ne
preživi. Pogostost uvajanja (tema 2.10) lahko raste, ker je UI pospešila res
dragoceno delo, ali ker je UI omogočila trivialno ustvarjanje veliko majhnih,
malovrednih sprememb; številka sama tega ne loči več, kot je to ob ustrezni
previdnosti večinoma znala prej. Ista logika velja še močneje za surova števila
commitov, vrstice kode in obseg pull requestov, za kar vse je tema 3.4 že svarila
kot za individualne metrike, zdaj pa so ojačane v tveganje, pomembno tudi na ravni
ekip in organizacije.

Za velike ekipe je premik prišel hitreje, kot se je večina praks merjenja lahko
prilagodila, vrzel med hitrostjo sprejemanja in prilagajanjem merjenja pa je
kraj, kjer živi pravo tveganje tega dela. Velika podjetja, ki brez prilagoditve
še naprej poročajo metrike dejavnosti iz obdobja pred UI, tvegajo slavljenje
metrike, ki je tiho nehala sovpadati z vrednostjo; javne organizacije, ki
presojajo naložbo v orodja UI, potrebujejo jasno razumevanje, katere metrike
ostajajo zaupanja vredne in katere ne več, preden se zavežejo naročniškim ali
političnim odločitvam na zastarelih predpostavkah merjenja.

## Ključna načela

- **To je premik paradigme v tem, kaj metrike merijo, ne postopna sprememba.**
  Nekatere obstoječe metrike so tiho prenehale pomeniti, kar so.
- **Obseg izložka nikoli ni bil zanesljiv nadomestek vrednosti, zdaj pa je postal
  dejavno nezanesljiv.** Opozorilo teme 3.4 je bilo vedno pravilno; ta premik
  naredi njegovo prezrtje veliko dražje.
- **Pravo tveganje je vrzel med hitrostjo sprejemanja UI in hitrostjo
  prilagajanja merjenja.** Organizacije orodja sprejmejo hitreje, kot
  premislijo metrike.
- **Premik ne prizadene vsake metrike v knjigi enako.** Metrike izidov (del 5) so
  proti njemu veliko odpornejše kot metrike dejavnosti in surovega izložka.
- **Premik je panožen in tekoč, ne enkratna prilagoditev.** Pričakujte nadaljnje
  spremembe, ko se orodja in vzorci sprejemanja razvijajo.

## Priporočila

### Obstoječi nabor metrik izrecno revidirajte glede veljavnosti v dobi UI

Preglejte trenutno nadzorno ploščo in za vsako metriko neposredno vprašajte: ali
bi ekipa, ki močno uporablja pomoč UI, a ne ustvarja nič več prave vrednosti kot
prej, pri tej metriki pokazala izboljšan odčitek. Najbolj izpostavljena so
štetja dejavnosti, pogostost commitov in surova pogostost uvajanja (brez parnega
stabilnostnega varovala, tema 2.10). Metrike izidov iz dela 5, stopnja ubežnih
napak, prevzem funkcij, poslovni izidi, so razmeroma odporne, ker merijo dejanski
rezultat namesto obsega dejavnosti, ki ga je ustvarila.

### Pogostost uvajanja in lead time znova preglejte s povečano pozornostjo na varovala

Tema 2.10 je že svarila pred izigravanjem z nadomestkom, razbijanjem smiselnega
dela v trivialna uvajanja za napihnjenje števila. Generativna UI ta vzorec
izigravanja naredi bistveno cenejši in lažji, celo nenamerno, ker je trivialne
spremembe ob pomoči UI zdaj mogoče ustvarjati skoraj zastonj. Varovalo stopnje
neuspešnih sprememb (tema 2.10) poostrite sorazmerno s tem, kako močno je ekipa
sprejela razvoj ob pomoči UI, in trende velikosti uvajanj spremljajte še tesneje
kot prej.

### Zmogljivost pregleda kode obravnavajte kot novo kritično ozko grlo

Če pomoč UI dramatično poveča obseg kode v pregledu, faza pregleda (tema 2.9), že
tako pogosto največji prispevek k čakalnemu času v cevovodu dostave, postane še
ostrejša omejitev. Pregledovalec, ki naj v enakem tempu kot prej oceni veliko
večji obseg kode, ustvarjene z UI, bo neizogibno upočasnil cevovod ali zmanjšal
globino pregleda, natanko tveganje formalnega žigosanja, o katerem je tema 2.9 že
svarila, zdaj pod bistveno večjim pritiskom. Globino pregleda in varovala
kakovosti spremljajte s povečano pozornostjo, ko obseg kode, ustvarjene z UI,
raste.

### Ne predpostavljajte, da ima koda, ustvarjena z UI, enak profil napak kot človeška

Zgodnji dokazi in izkušnje praktikov nakazujejo, da ima lahko koda, ustvarjena z
UI, drugačen profil napak od človeške: verjetno videti, a subtilno napačno
logiko, samozavestno ustvarjeno, a napačno obravnavo robnih primerov ali kodo,
ki prestane površen pregled, ker je videti idiomatska in razumna, a ni bila
premišljena z resničnim razumevanjem konkretnega konteksta sistema. To
obravnavajte kot hipotezo, ki jo je vredno dejavno preizkusiti na lastnih podatkih
o ubežnih napakah (tema 5.1) z oznako napak glede na to, ali je izvorna koda
bistveno nastala z UI, namesto da predpostavite, da zgodovinska razmerja stopenj
napak, na katerih ste zgradili prakse kakovosti, še veljajo nespremenjena.

### Listino metrik in postopek upravljanja za ta premik izrecno posodobite

Po disciplini upravljanja iz teme 1.4 ne dopustite, da se ta premik v programu
metrik zgodi pasivno. Listino metrik izrecno preglejte in imenujte, katere
metrike potrebujejo nova varovala, katere upokojitev in katere ostajajo zaupanja
vredne, kot namerno upravljavsko odločitev namesto nepreverjenega drsenja.
Utemeljitev dokumentirajte, ker je to natanko vrsta definicijskega in
kontekstnega premika, za katerega tema 1.4 svari, da se sicer zgodi tiho in se
odkrije šele veliko pozneje.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Nespremenjeno poročanje metrik izpred UI | Brez motenj, znano poročanje | Tvega slavljenje metrik, ki so tiho nehale sovpadati z vrednostjo |
| Popolna revizija nabora metrik in namerna predelava | Obnovi zaupanja vredno merjenje | Zahteva pravi analitični trud in upravljanje organizacijske spremembe |
| Popolna opustitev metrik dejavnosti in izložka | Neposredno odpravi najbolj izpostavljeno tveganje | Izgubi nekaj upravičeno koristnega kontekstnega signala (pridržek teme 3.4) |
| Poostritev varoval brez popolne revizije | Hitrejša izvedba | Lahko spregleda metrike z manj očitno izpostavljenostjo |

Osrednja napetost je **kontinuiteta merjenja proti veljavnosti merjenja**.
Organizacije razumljivo raje še naprej poročajo znane metrike na znan način, ker
ima sprememba programa metrik resnične organizacijske stroške in motnje. A še
naprej poročati metriko, ki je tiho nehala meriti, kar je merila, je huje od
motnje, je dejavno zavajanje. Napetost razrešite tako, da to obravnavate kot
natanko vrsto namerne, dokumentirane upravljavske spremembe iz teme 1.4,
kratkoročno motečo, a nujno za ohranitev poštenosti metrik organizacije.

## Vprašanja za razpravo z ekipo

1. **Pri vsaki metriki na plošči: ali bi ekipa, ki močno uporablja pomoč UI, a
   ne ustvarja več prave vrednosti, pokazala izboljšan odčitek?** Metrike
   izrecno preizkusite s tem testom; tiste, ki ga ne prestanejo, so kandidati z
   najvišjo prednostjo za popravljena varovala ali upokojitev.

2. **Sta od sprejetja programerske pomoči UI zrasli pogostost uvajanja ali
   obseg commitov in smo preverili, ali sta se temu ustrezno premaknili stopnja
   neuspešnih sprememb ali stopnja napak?** Potegnite dejanske parne podatke
   namesto predpostavke o pozitivnem ali negativnem izidu.

3. **Ali zmogljivost pregleda kode dohaja povečanje obsega kode ob pomoči UI ali
   se globina pregleda pod večjim pritiskom tiho razjeda?** Metrike faze
   pregleda (tema 2.9) preverite posebej glede znakov stopnjevanja tveganja
   formalnega žigosanja.

4. **Ali napake označujemo glede na to, ali je izvorna koda bistveno nastala z
   UI, in če da, kaj kažejo podatki doslej?** Če tega trenutno ne označujete, se
   pogovorite, kaj bi bilo potrebno za začetek, ker so ti podatki neposredno
   pomembni za to, ali zgodovinske predpostavke o kakovosti še veljajo.

5. **Ali smo listino metrik (tema 1.4) v luči tega premika namerno pregledali ali
   se je praksa merjenja preprosto nespremenjena nadaljevala?** Če je pošten
   odgovor slednje, je ta vrzel natanko tisto, kar tema priporoča zapreti
   najprej.

6. **Kako bi bilo videti, če bi premik našo organizacijo ujel nepripravljeno ob
   slavljenju metrike, ki je že nehala pomeniti, kar smo mislili?** Ta konkretni,
   nekoliko neprijetni miselni poskus pomaga motivirati revizijo, ki jo ta tema
   priporoča, preden se tak scenarij dejansko zgodi, ne po njem.

## Pogled po sektorjih

**Startup.** Hitro sprejemanje orodij UI je pogosto in pogosto prava konkurenčna
prednost, a ista hitrost, ki sprejemanje naredi privlačno, poveča verjetnost
nepreverjenega drsenja metrik. Zgradite navado preverjanja metrik izidov (del 5)
ob vsakem dobičku učinkovitosti, ki ga poročate od sprejetja UI, namesto
poročanja samih izboljšav hitrosti.

**Malo podjetje.** Programerska pomoč UI lahko občutno razširi zmogljivost majhne
ekipe, a se uprite skušnjavi poročanja surovih porastov izložka kot
nedvoumnega uspeha brez preverjanja varoval kakovosti; majhna ekipa ima manj
zmogljivosti za vsrkanje neodkrite težave s kakovostjo kot večja organizacija z
več podvojenosti.

**Veliko podjetje.** Obseg tega tveganja se tu bistveno kopiči, ker sprejemanje
UI hkrati po desetinah ali stotinah ekip lahko premakne veljavnost metrik po
vsej organizaciji, preden katera ekipa lokalno opazi vzorec. Revizijo nabora
metrik, ki jo ta tema priporoča, izvedite na ravni organizacije, ne le ekipo za
ekipo, in upravljanje (tema 1.4) posodobite centralno in izrecno.

**Javna uprava.** Javne organizacije novo tehnologijo pogosto sprejemajo
previdneje, a metrike in primerjalna merila za presojo vladnih tehnoloških
programov pogosto izhajajo iz panožnih podatkov zasebnega sektorja, ki se sami
premikajo pod istim pritiskom, ali pa se z njimi primerjajo. Izrecno razumite,
na katera panožna merila je premik vplival, preden z njimi postavljate
pričakovanja ali presojate uspešnost.

## Primeri

**Veliko podjetje.** Inženirsko vodstvo finančno-tehnološkega podjetja je
opazilo, da je pogostost uvajanja v dveh četrtletjih po širokem sprejetju
programerskih pomočnikov UI zrasla za skoraj 40 %, in to sprva poročalo upravi
kot neposredno zmago produktivnosti. Skrbnejša nadaljnja analiza, ki jo je
sprožilo vprašanje skeptičnega člana uprave, ali je bila preverjena kakovost, je
pokazala, da je stopnja neuspešnih sprememb zrasla skoraj v koraku s pogostostjo
uvajanja in navidezni dobiček v celoti izničila, ko je bila parna stabilnostna
metrika res preverjena. Popravljeno poročanje podjetja zdaj pogostost uvajanja in
stopnjo neuspešnih sprememb predstavlja izrecno skupaj, kadarkoli se navajajo
trditve o produktivnosti ob pomoči UI, s čimer se je izognilo prejšnji, skoraj
javni, zavajajoči trditvi.

**Javna uprava.** IT-oddelek državne vlade, ki je programersko pomoč UI
preizkusil pri delu inženirskih ekip, je ugotovil, da se je surovi izložek kode
na inženirja bistveno povečal, številko, ki jo je notranji pregled pilota sprva
ugodno navedel. Natančnejša analiza, ki jo je sprožila vključitev napotkov te
knjige v okvir vrednotenja oddelka, je posebej preverila stopnjo ubežnih napak za
delo z UI in brez nje in ugotovila skromno povišano stopnjo napak v kohorti z
UI, zgoščeno v obravnavi robnih primerov za neobičajne okoliščine državljanov,
ki jim orodje UI med učenjem ni bilo izpostavljeno. Ta ugotovitev pilota ni
ustavila, je pa vodila v konkretno, ciljno poostritev pregledov sprememb ob
pomoči UI, ki se dotikajo logike robnih primerov upravičenosti, in tako
obravnavala dejansko tveganje, ki ga sama metrika surovega izložka nikoli ne bi
razkrila.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos proaktivne izvedbe te revizije je izogib javni ali upravni zadregi zaradi
poročanja metrike, ki se ob preverjanju izkaže, da ni merila ničesar pravega,
natanko scenarij, ki ga je zgornji finančni primer skoraj povzročil.
Organizacija, ki premik prehiti, ohrani verodostojnost pri deležnikih; tista, ki
jo ujamejo pri poročanju votle metrike, plača resnično in večinoma preprečljivo
ceno ugleda.

Skupni stroški lastništva so analitični trud za revizijo obstoječega nabora
metrik, poostritev varoval in posodobitev upravljavske dokumentacije, enkratna,
zmerna naložba glede na tekoče tveganje nadaljnjega poročanja metrik, ki so tiho
nehale meriti, kar trdijo. Ta strošek se v manjši meri tudi ponavlja, ker je
premik tekoč, ne enkraten dogodek, in občasna ponovna revizija, ko se orodja in
vzorci sprejemanja razvijajo, je razumen, trajen dodatek k ritmu upravljanja
metrik.

## Protivzorci in pasti

- **Nespremenjeno in nekritično nadaljevanje poročanja metrik dejavnosti izpred
  UI:** tvega slavljenje metrike, ki je tiho nehala sovpadati s pravo
  vrednostjo.
- **Poročanje porasta pogostosti uvajanja ali obsega izložka brez parnega
  stabilnostnega varovala:** ponovi opozorilo teme 2.10 z bistveno višjim
  vložkom ob razvoju z UI.
- **Predpostavka, da ima koda, ustvarjena z UI, enak profil napak kot človeška,
  brez preverjanja:** nepreizkušena predpostavka, ki je lahko dejavno napačna.
- **Tiho dopuščanje erozije globine pregleda ob večjem obsegu kode, ustvarjene z
  UI:** tveganje formalnega žigosanja iz teme 2.9, okrepljeno.
- **Obravnavanje premika kot enkratne prilagoditve namesto tekoče skrbi:** orodja
  in vzorci sprejemanja se razvijajo, praksa merjenja pa mora slediti.
- **Primerjanje s panožnimi merili brez razumevanja, ali so se ta sama premaknila
  pod istim pritiskom:** tvega lažen občutek relativne uspešnosti.

## Model zrelosti

- **Raven 1, Začetek:** Metrike izpred dobe UI se poročajo nespremenjene brez
  zavedanja, da je sprejetje UI morda vplivalo na njihovo veljavnost.
- **Raven 2, Razvoj:** Nekaj zavedanja o premiku obstaja, a sistematične revizije
  obstoječega nabora metrik ni bilo.
- **Raven 3, Standardizacija:** Opravljena je popolna revizija nabora metrik z
  zaostrenimi varovali in dokumentiranimi prizadetimi ter odpornimi metrikami po
  vsej organizaciji.
- **Raven 4, Upravljanje:** Napake in izidi kakovosti se dejavno označujejo in
  spremljajo po stopnji pomoči UI, da se preizkusi, ne predpostavi, ali
  zgodovinska razmerja kakovosti organizacije še držijo.
- **Raven 5, Orkestracija:** Organizacija ima zrelo, tekočo prakso ponovnega
  preverjanja metrik ob razvoju orodij UI in vzorcev sprejemanja ter lahko pokaže
  konkretne upravljavske odločitve, sprejete proaktivno v odziv na premik, ne
  šele odzivno po nastali težavi.

## Ideje za razpravo

1. Katera naša trenutna metrika bi najbolj laskala ekipi, ki močno uporablja pomoč UI, a ne ustvarja več prave vrednosti?
2. Je pogostost uvajanja po sprejetju UI zrasla in se je z njo premaknila stopnja neuspešnih sprememb?
3. Ali izide kakovosti označujemo po stopnji pomoči UI in kaj bi ti podatki pokazali?
4. Ali naša zmogljivost pregledov dohaja povečanje obsega kode, ustvarjene z UI?
5. S katerim panožnim merilom se trenutno primerjamo in se je samo premaknilo pod tem pritiskom?

## Ključne ugotovitve

- Generativna UI je **premik paradigme v tem, kaj več obstoječih metrik meri,**
  ne postopna sprememba orodij; nekatere metrike so tiho nehale pomeniti, kar so.
- **Najbolj izpostavljene so metrike dejavnosti in surovega izložka**; metrike
  izidov (del 5) so razmeroma odporne.
- **Poostrite varovala, zlasti stopnjo neuspešnih sprememb,** sorazmerno s
  sprejetjem razvoja ob pomoči UI.
- **Preizkusite, ne predpostavljajte, ali ima koda, ustvarjena z UI, drugačen
  profil napak** od človeške, z označenimi podatki o ubežnih napakah.
- To obravnavajte kot **tekočo, ne enkratno upravljavsko skrb** (tema 1.4), ker
  se orodja in vzorci sprejemanja razvijajo.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (podlaga merjenja po izidih, za katero ta tema trdi,
  da ob tem premiku postane pomembnejša, ne manj).
- Raziskave GitHuba o programiranju v paru z UI in produktivnosti razvijalcev
  (panožne raziskave o merljivih učinkih razvoja ob pomoči UI).
- Program DevOps Research and Assessment družbe Google Cloud, [dora.dev](https://dora.dev/) (tekoče
  raziskave State of DevOps, ki v zadnjih letih vključujejo ugotovitve o
  sprejemanju UI).
- *The Tyranny of Metrics*, by Jerry Z. Muller (splošni argument za skepso do
  metrik po obsegu, neposredno pomemben, ko obseg izložka postane poceni).
