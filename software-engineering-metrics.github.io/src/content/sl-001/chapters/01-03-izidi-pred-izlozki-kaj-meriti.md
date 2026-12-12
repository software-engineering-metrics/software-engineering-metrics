# 1.3 Izidi pred izložki: izbira, kaj meriti

## Pregled in motivacija

Vsaka inženirska metrika sodi v eno od treh kategorij in njihovo mešanje je
druga najpogostejša odpoved v tej knjigi, takoj za popolnim prezrtjem
[Goodhartovega zakona](https://en.wikipedia.org/wiki/Goodhart%27s_law).
**Vhodna metrika** meri porabljeni trud: inženirske ure, vložen denar,
obljubljene točke zgodb. **Izložkovna metrika** meri, kaj je sistem proizvedel:
dostavljene funkcije, združene pull requeste, zaprte naloge. **Metrika izida**
meri spremembo, ki je v resnici štela: ohranjen prihodek, preprečene
incidente, prihranjen čas uporabnika. Ekipe vlečejo vhodi in izložki, ker jih
je lahko šteti in so povsem pod nadzorom ekipe. Vrednost skoraj vedno živi v
izidih, ki se pokažejo počasneje, se merijo z več šuma in jih je težje pripisati
delu ene ekipe.

Ta tema govori o namernem upiranju tej gravitaciji. Nadzorna plošča, zgrajena
povsem iz vhodov in izložkov, je lahko videti impresivno zaposlena in ne
ustvarja nobene resnične vrednosti: ekipa lahko dostavi na desetine funkcij, ki
jih nihče ne uporablja, zapre stotine nalog, ki se čez teden dni znova odprejo,
ali zadene vsako oceno točk zgodb, medtem ko dejanski izidi produkta,
zadrževanje uporabnikov, zadovoljstvo, prihodek, ostanejo ravni ali padajo. Nič
od te zaposlenosti se na plošči samo z izložki ne pokaže kot težava, ker take
plošče niso zgrajene, da bi jo videle.

V obsegu velikih podjetij in javne uprave to razlikovanje določa, ali vodstvo
loči med produktivno in zgolj dejavno ekipo. Oddelek lahko leta objavlja odlične
številke izložkov, dostavljene funkcije, zaključeni sprinti, medtem ko izid, ki
v resnici zanima financerja ali zakonodajalca, ohranjen prihodek, krajše čakanje
državljanov, spodaj tiho erodira. »Dostavili smo načrt« ni ista trditev kot
»načrt je stanje izboljšal«, in le nabor metrik, obtežen po izidih, ju lahko
loči.

## Ključna načela

- **Vhodi in izložki so nadomestki; izidi so stvar sama.** Nabor metrik
  obtežite v prid izidom, kjer jih lahko dosežete.
- **Lahkost merjenja ni razlog, da nekaj merite.** Najlažje preštevne stvari so
  navadno vhodi in izložki, ne ker bi bili najpomembnejši, temveč ker jih je
  mehansko preprosto zajeti.
- **Pripisovanje postaja težje, bolj ko se bližate izidom.** Ta kompromis
  sprejmite namenoma, namesto da se umaknete k izložkom, ker je izide težje
  pripisati.
- **Ekipa lahko nadzoruje vhode in izložke, na izide pa le vpliva.** Temu
  prilagodite odgovornost: ekipe naj odgovarjajo za tisto, kar res nadzorujejo,
  izide pa spremljajte kot skupne signale med ekipami.
- **En sam severniški izid z majhnim naborom gonil premaga steno ploščic z
  izložki.** Pokritost naj izhaja iz strukture, ne iz same količine plošč.

## Priporočila

### Vsako metriko razvrstite, preden jo sprejmete

Pri vsaki kandidatki vprašajte, v katero od treh kategorij sodi. »Združeni pull
requesti na teden« je izložek. »Odstotek združenih pull requestov, ki so v
tednu dni povzročili produkcijski incident« je bližje izidu, ker meri
posledico, ne obsega. Ta razvrstitev traja trideset sekund in naj bo obvezna,
preden se metrika doda na katerokoli ekipno ali organizacijsko ploščo, ker je
to najhitrejši način, da ujamete ploščo, ki se tiho polni z lahko preštevnimi
izložki in verjame, da meri vrednost.

### Pod enim izidom zgradite drevo metrik

Ne spremljajte ploskega seznama. Metrike uredite v **drevo metrik** (včasih
imenovano drevo KPI): vrhnja metrika izida, razčlenjena na gonila, ki jo vzročno
ali matematično napajajo, vse do operativnih mer izložkov in vhodov, ki jih imajo
v lasti posamezne ekipe. Ko se vrhnji izid premakne, vam drevo pove, katero
gonilo na nižji ravni raziskati, in »številka je padla« spremeni v »ta konkretni
korak v cevovodu je vzrok«. Kjer vaše področje to dopušča, na vrhu imenujte eno
samo **severniško metriko**: mero, ki najbolje zajame dostavljeno vrednost,
pogostost uvajanja v paru s stopnjo neuspešnih sprememb za platformno ekipo ali
tedensko aktivno rabo ključne funkcije za produktno ekipo.

### Izide obtežite v pregledih, ne le na plošči

Drevo metrik je dobro le toliko, kot se v praksi uporablja. Na pregledih
sprintov, četrtletnih poslovnih pregledih in poročilih vodstvu začnite s
številko na ravni izida, izložkovne in vhodne metrike pod njo pa uporabite le za
razlago gibanja, ne kot nadomestilo. Ekipa, ki poroča »ta sprint smo zaprli 40
nalog« brez konteksta izida, vam ni povedala ničesar o tem, ali je delo štelo;
ekipa, ki poroča »ubežne napake so padle za 30 % in to je naložba v testiranje,
ki je to povzročila«, vam je povedala nekaj resničnega.

### Sprejmite počasnejšo povratno informacijo pri metrikah izidov in jih parite s hitrejšimi vodilnimi kazalniki

Metrike izidov so pogosto zapoznele: rezultat potrdijo šele, ko mine dovolj
časa za gotovost. Ta zamik je resničen strošek, ker zakasni učenje. Vsako
metriko izida parite z vsaj enim vodilnim kazalnikom, metriko, ki se premakne
prej in izid napoveduje, da ekipa lahko krmari, preden počasna, avtoritativna
številka končno pride. Pogostost uvajanja je vodilni kazalnik za izide dostave;
naraščajoč trend ubežnih napak je vodilni kazalnik za prihajajoči izid
zanesljivosti. Z vodilnimi kazalniki ukrepajte zgodaj, z zapoznelimi metrikami
izidov pa potrdite, da ste imeli prav.

## Kompromisi: prednosti in slabosti

| Kategorija | Prednosti | Slabosti |
| --- | --- | --- |
| Vhodne metrike | Povsem pod nadzorom ekipe, lahko preštevne | Najšibkejša vez z dejansko vrednostjo; lahko izigrljive z obsegom |
| Izložkovne metrike | Lahko preštevne, jasno lastništvo, hitra povratna informacija | Nagrajujejo dejavnost pred učinkom; lahko rastejo, ko vrednost pada |
| Metrike izidov | Neposredno odražajo, kar šteje; težko jih je poceni izigrati | Počasne, šumne in težko pripisljive eni ekipi |
| Struktura drevesa metrik | Povezuje dnevno delo s strateško vrednostjo; pomaga pri diagnozi | Zahteva resno analitično delo za gradnjo in pravilno vzdrževanje |

Osrednja napetost je **obvladljivost proti vrednosti**. Vhodi in izložki so
povsem pod nadzorom ekipe, zato mika, da ekipe zanje odgovarjajo; vrednost
nosijo izidi, na katere pa posamezna ekipa vpliva le delno, saj lahko dobra
funkcija propade iz razlogov povsem zunaj inženirstva. Razrešite tako, da ekipe
odgovarjajo za vhode in izložke, ki jih povsem nadzorujejo, izide pa spremljate
kot skupne signale, ki jih ima cela organizacija skupaj, povezane z izrecnim
drevesom metrik, namesto da med »delo smo opravili« in »ali je pomagalo« ostane
nepojasnjena vrzel.

## Vprašanja za razpravo z ekipo

1. **Ali je vsaka metrika na trenutni plošči vhod, izložek ali izid in ali
   razmerje med tremi pripoveduje pošteno zgodbo?** Večina plošč se ob poštenem
   pregledu izkaže za skoraj povsem vhode in izložke, ker to orodja privzeto
   poročajo. Vsako ploščico razvrstite in preštejte delitev; plošča brez ene
   same ploščice izida meri dejavnost in jo predstavlja kot uspešnost.

2. **Katera je naša edina severniška metrika izida in ali ji lahko po drevesu
   metrik sledimo do nečesa, kar ima vsaka ekipa res v lasti?** Brez te
   povezovalne strukture premik vrhnje številke ne da namiga, kje iskati, ekipe
   pa ne vidijo, kako se njihove dnevne izložkovne metrike povezujejo s čim
   pomembnim. Prinesite trenutno vrhnjo metriko, če jo imate, in poskusite
   drevo zgraditi v živo.

3. **Kje ekipa odgovarja za izid, na katerega le vpliva, ne pa ga nadzoruje?**
   To je pogost vir nezadovoljstva in tihega izigravanja, ker ima ekipa,
   kaznovana za izid, ki ga oblikujejo dejavniki zunaj njenega nadzora, vse
   razloge, da se zavaruje, namesto da bi izboljšala sistem. Ta neskladja
   prepoznajte in bodisi prilagodite odgovornost bodisi dodajte manjkajoče
   vzvode.

4. **Kateri vodilni kazalnik imamo za vsako zapoznelo metriko izida in kako
   daleč vnaprej jo napoveduje?** Povsem zapoznel nabor pomeni, da zmoto
   odkrijete šele, ko je prepozno za poceni spremembo smeri. Prinesite metrike
   izidov in preverite, ali za vsako obstaja pravi vodilni kazalnik ali med
   poročevalskimi obdobji letite na slepo.

5. **Koliko tega, kar slavimo na pregledih in retrospektivah, je izložek
   (»dostavili smo X«) in koliko izid (»X je Y spremenil na bolje«)?** Jezik, s
   katerim ekipe slavijo delo, sčasoma oblikuje, kaj optimizirajo, pogosto bolj
   kot plošča. En sprint poslušajte lastne preglede in pošteno preštejte.

6. **Če bi se naše vrhnje izložkovne metrike čez noč podvojile, ali bi se
   metrike izidov nujno izboljšale ali bi se lahko poslabšale?** Ta miselni
   preizkus razkrije izložkovne metrike, ki so se od izidov, ki naj bi jim
   služile, odklopile ali jim celo nasprotujejo, kot je obseg funkcij, ki breme
   vzdrževanja povečuje hitreje kot uporabo.

## Pogled po sektorjih

**Startup.** Izberite en izid, navadno nadomestek za to, ali stranke še naprej
dobivajo vrednost, kot je tedensko zadrževanje ali aktivacija, in ga od prvega
dne obravnavajte kot severnico. Uprite se vleki k ničevnim izložkovnim metrikam,
kot je kumulativno število funkcij, ki jih mika poročati vlagateljem, a vam nič
ne povedo, ali produkt komu res deluje.

**Malo podjetje.** Vaša obstoječa orodja, blagajniški sistem, podpora,
analitika, navadno že poročajo številko blizu izida, delež ponovnih nakupov,
delež znova odprtih nalog. Uporabite te namesto lastne instrumentacije izidov,
ki je nimate zmogljivosti vzdrževati, in se uprite skušnjavi, da bi se vrnili k
surovim številom dejavnosti, ker so privzeti pogled.

**Veliko podjetje.** Prevladujoča odpoved je portfelj ekip, ki vsaka
optimizirajo lokalne izložkovne metrike, ki se ne seštejejo v noben skladen
organizacijski izid. Drevo metrik zgradite namenoma, poenotite definicije
izidov med poslovnimi enotami in od vsake večje pobude pred financiranjem
zahtevajte hipotezo o izidu, ne le načrta izložkov.

**Javna uprava.** Nadzorni organi in javnost vse bolje ločijo med »izpolnili
pogodbeni obseg dela« in »izboljšali izid«, poročilo samo z izložki pa prav tako
preverjanje vabi. Uspeh, kjer je pravno in praktično mogoče, opredelite kot izid
za državljana (čakalni čas, stopnja napak, zadovoljstvo) in bodite izrecni, kadar
je na voljo le izložkovna metrika, ter povejte zakaj.

## Primeri

**Veliko podjetje.** Inženirski oddelek logističnega podjetja je dve leti
poročal dosledno naraščajoče število »dostavljenih funkcij na četrtletje«,
medtem ko se je osrednja ocena zadovoljstva strank podjetja tiho sploščila. Nov
podpredsednik za inženirstvo je zgradil drevo metrik s korenino v stopnji
pravočasnih dostav, dejanskem poslovnem izidu, razčlenjenem prek časa zadržanja
v vozliščih in uspešnosti zadnje milje do ekipnih inženirskih izložkov. V enem
poročevalskem ciklu je postalo jasno, da več ekip z visokimi izložki dostavlja
funkcije na področjih brez merljivega učinka na severniško metriko, naložbe pa
so se preusmerile k gonilom, za katera je drevo pokazalo, da štejejo.

**Javna uprava.** Digitalna ekipa nacionalne zdravstvene službe je pri
večletnem programu posodobitve zdravstvenih kartonov poročala »dostavljene
module glede na pogodbeni obseg dela«. Nadzorni odbor je vprašal drugače: ali
klinično osebje porabi manj časa za administrativni vnos podatkov. Ekipa je
naknadno uvedla metriko izida, mediano minut administrativnega časa na obravnavo
pacienta, in ugotovila, da so zgodnji moduli zaradi trenja v delovnem toku ta
čas celo povečali, čeprav so zadeli vsak dostavni mejnik. Poznejše module so
prenovili neposredno okoli metrike izida, javno poročanje programa pa se je
premaknilo od kontrolnega seznama dostave k primerjavi izidov prej in pozneje.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos obtežitve po izidih je preprečena potrata: organizacija, ki skoraj v
realnem času vidi, da tok izložkov ne premika nobenega izida, lahko naložbo
preusmeri, preden cel proračunski cikel porabi za ugotavljanje po težji poti.
Prevladujoči skriti strošek v velikih inženirskih organizacijah ni premajhno
vlaganje, temveč dobro izvedeno delo, ki ga sploh ne bi smeli financirati, ker
ni bilo povezano z nobenim resničnim izidom, in plošča samo z izložki te
nepovezanosti sploh ne vidi.

Skupni stroški lastništva merjenja izidov so višji kot pri izložkih, ker je
izide res težje opredeliti, pripisati in instrumentirati, gradnja pravega drevesa
metrik pa zahteva premišljeno analitično delo namesto sprejemanja tega, kar
orodje privzeto izvozi. Ta strošek se pri vsaki pobudi nad skromno velikostjo
izplača, ker druga možnost, naknadno odkritje, da leto samozavestno poročanih
izložkov ni ustvarilo resnične vrednosti, stane veliko več kot predhodna analiza.

## Protivzorci in pasti

- **Plošča, sestavljena povsem iz ploščic izložkov:** meri dejavnost in jo
  predstavlja kot uspešnost.
- **Polna odgovornost ekipe za izid, ki ga ne nadzoruje:** rojeva
  nezadovoljstvo in vabi k izigravanju za zaščito pred nepravično krivdo.
- **Brez vodilnega kazalnika za zapoznel izid:** ekipa zmoto izve šele, ko je
  popravek predrag.
- **Slavljenje jezika izložkov na pregledih ob trditvi, da cenite izide:**
  razglašena prednostna naloga in živeta spodbuda se razideta in živeta spodbuda
  zmaga.
- **Ploski seznam metrik brez drevesne strukture:** premik vrhnje številke ne da
  namiga, kje iskati.
- **Obravnavanje merjenja izidov kot pretežkega za poskus:** organizacijo trajno
  vrne k lahko preštevnim vhodom in izložkom.

## Model zrelosti

- **Raven 1, Začetek:** Metrike so skoraj povsem vhodi in izložki; nihče ne zna
  imenovati metrik izidov organizacije ali do njih potegniti črte.
- **Raven 2, Razvoj:** Nekatere ekipe so neformalno prepoznale metrike izidov, ni
  pa skupnega drevesa metrik in doslednih vodilnih kazalnikov.
- **Raven 3, Standardizacija:** Dokumentirano drevo metrik povezuje skupni
  severniški izid z ekipnimi izložki, dosledno po vsej organizaciji.
- **Raven 4, Upravljanje:** Vodilni in zapozneli kazalniki se spremljajo in
  pregledujejo skupaj; ekipe odgovarjajo le za to, kar nadzorujejo, merjenje
  izidov pa je dejavno podprto z viri.
- **Raven 5, Orkestracija:** Merjenje izidov je neposredno vgrajeno v odločitve o
  financiranju in prednostih; organizacija redno preusmeri naložbo stran od dela
  z visokimi izložki in nizkimi izidi, preden mine cel proračunski cikel.

## Ideje za razpravo

1. Imenujte najpomembnejšo metriko izida naše organizacije. Se lahko vsi strinjajo z njo?
2. Katera je naša največja trenutna naložba v izložke, ki ji še ne znamo slediti do nobenega izida?
3. Kje naša struktura odgovornosti kaznuje ekipo za izid, ki ga ne more nadzorovati?
4. Kakšna bi bila naša plošča, če bi izbrisali vsako ploščico s čistim izložkom?
5. Koliko časa trenutno potrebujemo, da izvemo, ali je dostavljena funkcija res pomagala?

## Ključne ugotovitve

- Vsako metriko razvrstite kot **vhod, izložek ali izid** in nabor namenoma
  obtežite v prid izidom.
- Zgradite **drevo metrik** pod eno samo **severniško metriko**, da premik
  vrhnje številke pokaže na vzrok.
- Ekipe naj odgovarjajo za to, kar **nadzorujejo** (vhodi, izložki); izide
  spremljajte kot skupne signale, na katere vpliva cela organizacija.
- Vsako zapoznelo **metriko izida** parite s hitrejšim **vodilnim kazalnikom**,
  da lahko krmarite, preden počasna številka potrdi vašo zmoto.
- Plošča samo z izložki meri dejavnost in jo imenuje uspešnost; to jemljite kot
  opozorilo, ne kot tolažbo.

## Viri in nadaljnje branje

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (merjenje dostave na podlagi izidov).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (ena metrika, ki
  šteje, in razlikovanje vhod/izložek/izid v startupu).
- *Measure What Matters*, by John Doerr (postavljanje ciljev po izidih in
  poudarek okvira OKR na rezultatih namesto dejavnosti).
- *The Lean Startup*, by Eric Ries (uporabne v primerjavi z ničevnimi metrikami
  in potrjevanje izidov).
- *Key Performance Indicators*, by David Parmenter (gradnja drevesa KPI ali
  metrik pod severniško mero).
