# 4.6 Metrike dokumentacije in znanja

## Pregled in motivacija

Ta tema sklene del 4 z merjenjem, ali je znanje, potrebno za varno vzdrževanje
kodne zbirke, res dokumentirano in izsledljivo, ne le, ali dokumentacija nekje
tehnično obstaja. Tema 3.5 je komunikacijo in sodelovanje obravnavala kot skrb
izkušnje razvijalcev; ta tema isto osnovno vprašanje, razpoložljivost znanja,
obravnava s strani kode: ali ima novi inženir ali obstoječi, ki dela na neznani
kodi, kar potrebuje za varno spremembo, ali to znanje živi le v glavah krčeče se
skupine dolgoletnih ljudi.

Izziv merjenja je tu res težak, težji kot pri večini drugih metrik v tej knjigi,
ker sta kakovost in koristnost dokumentacije po naravi bolj subjektivni kot
odstotek pokritosti ali ocena zapletenosti. Pristop te teme je meriti
nadomestke koristnosti namesto obstoja: kako pogosto se dokumentacija v resnici
odpre, kako pogosto se isto vprašanje ponavlja kljub dokumentiranemu odgovoru in
koliko časa nekdo, ki sistema ne pozna, potrebuje, da v njem postane
produktiven. Nobeden od teh nadomestkov sam ni popoln, skupaj pa dajo veliko
poštenejšo sliko kot štetje strani wikija ali datotek README v zbirki.

Za velike ekipe se skrbi te teme kopičijo z zaposlitveno dobo in fluktuacijo na
načine, ki jih je lahko podceniti, dokler kriza ne izsili zadeve: sistem, ki ga
leta vzdržujeta ista dva inženirja, lahko deluje povsem dobro skoraj brez pisne
dokumentacije, vse do trenutka, ko oba odideta v istem letu in organizacija
odkrije, da znanje nikoli ni bilo nikjer trajno zapisano. Velika podjetja in
javne organizacije z navadno daljšo življenjsko dobo sistemov in manj gotovo
kontinuiteto osebja kot startup to tveganje nosijo ostreje kot večina.

## Ključna načela

- **Obstoj dokumentacije ni isto kot njena koristnost.** Merite, ali res pomaga,
  ne le, ali je prisotna.
- **Ponavljajoča se vprašanja kljub dokumentiranim odgovorom razkrijejo težavo z
  odkrivnostjo, ne z obsegom dokumentacije.** Več vsebine ni vedno popravek.
- **Čas uvajanja do produktivnega prispevka je močan praktičen nadomestek** za
  splošno zdravje znanja in se neposredno navezuje na metrike sodelovanja iz
  teme 3.5.
- **Znanje, ki živi le v glavah, je tveganje trajnosti,** ne stabilno,
  vzdržno stanje, naj trenutno deluje še tako dobro.
- **Dokumentacija propada.** Stran, ki je bila pred letom dni točna, je zdaj
  lahko dejavno zavajajoča, zastarelost pa je treba spremljati samo zase.

## Priporočila

### Spremljajte dostop do dokumentacije in zastarelost, ne le obstoja

Kjer platforma za dokumentacijo to omogoča, spremljajte, kako pogosto se strani
dejansko odprejo, in ločeno, koliko časa je od zadnje posodobitve glede na to,
kako pogosto se je osnovni opisani sistem spremenil (tu neposredno pomaga
navzkrižno preverjanje s podatki o spreminjanju iz teme 4.3). Stran, ki opisuje
sistem, ki se je od zadnjega urejanja bistveno spremenil, je močan kandidat za
dejavno zavajanje namesto le nekoristnost, ta signal zastarelosti pa zasluži vsaj
toliko pozornosti kot spremljanje, ali dokumentacija sploh obstaja.

### Na ponavljajoča se vprašanja glejte kot na signal odkrivnosti

Če se isto vprašanje ponavlja v skupnem klepetalnem kanalu ali med uvajanjem,
čeprav dokumentiran odgovor tehnično nekje obstaja, ta vzorec razkriva težavo z
odkrivnostjo, odgovor ni tam, kjer ga ljudje naravno iščejo, ne pa težave z
obsegom dokumentacije, ki bi jo popravilo več pisanja. Ponavljajoča se vprašanja
spremljajte izrecno in z njimi dajte prednost preurejanju ali boljšemu
prikazovanju obstoječe vsebine pred pisanjem nove.

### Merite čas uvajanja do prvega smiselnega, samostojnega prispevka

Ta metrika, uvedena v temi 3.5 kot signal sodelovanja, je enako signal zdravja
dokumentacije in znanja s strani kode. Dosledno kratek, predvidljiv čas uvajanja
nakazuje res dostopno, točno znanje; dolg, zelo spremenljiv čas, zlasti močno
odvisen od tega, katera konkretna oseba slučajno uvaja novega člana, nakazuje
znanje, ki nevarno zgoščeno živi v posameznikovem spominu namesto v trajni,
pisni obliki.

### Izrecno prepoznajte in določite prednosti nedokumentiranim področjem kritičnega znanja

Podatke o koncentraciji znanja (analiza [faktorja
avtobusa](https://en.wikipedia.org/wiki/Bus_factor) iz teme 3.5) navzkrižno
preverite s pokritostjo dokumentacije: sistem s faktorjem avtobusa ena in brez
smiselne dokumentacije je hudo, kopičeče se tveganje, ki zasluži prednost pred
dobro dokumentiranim sistemom z enako nizkim faktorjem avtobusa, saj
dokumentacija vsaj delno ublaži tveganje, dokler se namenski naslednik uči.

### Dolg dokumentacije obravnavajte kot kategorijo v zaostanku tehničnega dolga

Namesto ločenega, neformalnega spremljanja vrzeli v dokumentaciji pomembne
vrzeli zložite v isti viden, ovrednoten zaostanek iz teme 4.5, zlasti za
kritične sisteme z nizkim faktorjem avtobusa, da delo z dokumentacijo pošteno
tekmuje za prednostno zmogljivost namesto večnega odlaganja kot naloga nižjega
statusa v primerjavi s sanacijo dolga v kodi.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez merjenja dokumentacije | Malo režije | Tveganje znanja ostane nevidno, dokler kriza ne izsili odkritja |
| Štetje obstoja dokumentacije (število strani, prisotnost README) | Preprosto, lahko za poročanje | Nič ne pove o koristnosti, točnosti ali odkrivnosti |
| Spremljanje dostopa in zastarelosti | Razkrije dejansko koristnost in propadanje | Zahteva analitiko platforme in tekočo disciplino pregledov |
| Čas uvajanja kot nadomestek | Praktičen, konkreten, neposredno vezan na poslovni učinek | Posreden; na hitrost uvajanja vplivajo tudi drugi dejavniki |

Osrednja napetost je **merljivost proti pomenu**. Obstoj dokumentacije je
trivialno lahko prešteti in ne pove skoraj ničesar koristnega; prava
koristnost, ali nekdo dokumentirano znanje res najde in se nanj lahko zanese,
ko ga potrebuje, je tisto, kar šteje, a ga je težje neposredno izmeriti.
Napetost razrešite z uporabo nadomestkov, ki jih ta tema priporoča, vzorcev
dostopa, zastarelosti glede na spreminjanje, ponavljajočih se vprašanj in časa
uvajanja, v kombinaciji, ob sprejemu, da noben ni popoln, njihova skladnost pa
je veliko pomenljivejša od samega števila obstoja.

## Vprašanja za razpravo z ekipo

1. **Ali za naš najbolj kritičen sistem z najnižjim faktorjem avtobusa res
   obstaja smiselna, točna dokumentacija ali bi odhajajoči strokovnjak s seboj
   vzel večino pravega znanja?** To je najostrejša, najkonkretnejša različica
   osrednje skrbi te teme; najprej nanjo pošteno odgovorite za edini najbolj
   tvegan sistem.

2. **Katero vprašanje se v našem klepetu ponavlja, čeprav dokumentiran odgovor
   nekje obstaja?** Če ga lahko takoj poimenujete, je to težava z odkrivnostjo,
   vredna neposrednega popravka, verjetno s preureditvijo ali boljšim prikazom
   obstoječe vsebine namesto s pisanjem nove.

3. **Koliko časa je naš najnovejši član potreboval do prvega smiselnega,
   samostojnega prispevka in kako se je to primerjalo s prejšnjim članom?**
   Velika, nepojasnjena razlika med posamezniki pogosto kaže na znanje, močno
   odvisno od tega, kdo koga slučajno uvaja, namesto trajne, dostopne
   dokumentacije.

4. **Kdaj smo nazadnje preverili, ali je del dokumentacije še točen glede na to,
   koliko se je osnovni sistem spremenil od pisanja?** Če je pošten odgovor »tega
   ne preverjamo sistematično«, je tveganje zastarelosti verjetno večje, kot kdo
   trenutno predpostavlja.

5. **Ali zaostanek tehničnega dolga (tema 4.5) vključuje vrzeli v dokumentaciji
   ali se delo z dokumentacijo večno odlaga kot naloga nižjega statusa v
   primerjavi s popravki kode?** Preglejte dejanski zaostanek in poglejte, ali
   je dolg dokumentacije viden in tekmuje za prednostno zmogljivost ali je
   praktično neviden.

6. **Koliko bi nas stalo, če bi v istem letu odšla edina ena ali dve osebi, ki
   razumeta naš najbolj kritični, najslabše dokumentirani sistem?** To konkretno,
   neprijetno vprašanje je vredno poštenega odgovora namesto obravnavanja
   tveganja kot abstraktnega ali malo verjetnega.

## Pogled po sektorjih

**Startup.** Formalne metrike dokumentacije so pri majhni ekipi, kjer se znanje
širi z nenehnim neposrednim pogovorom, navadno nepotrebne. Pazite na isto
koncentracijo faktorja avtobusa, o kateri svari tema 3.5, zdaj posebej
uporabljeno na dokumentaciji: ko ekipa preraste velikost, kjer vsi govorijo
vsak dan, nedokumentirano znanje, ki je neformalno delovalo, postane prava
obveznost.

**Malo podjetje.** Najprej dokumentirajte edini najbolj kritični, najmanj
podvojeni sistem, tudi neformalno, namesto poskusa celovite dokumentacije
vsega. Kratek, točen dokument o najtveganejši posamezni točki odpovedi prinese
več prave vrednosti kot široka, a plitva pokritost povsod.

**Veliko podjetje.** Zastarelost in odkrivnost dokumentacije se tu slabo
obnašata z obsegom, ker velika organizacija nabira dokumentacijo po veliko
ekipah in platformah hitreje, kot jo lahko kdo sproti posodablja ali dosledno
ureja. Vlagajte v analitiko platforme za dokumentacijo za spremljanje dostopa in
zastarelosti v obsegu in dolg dokumentacije obravnavajte kot prvovrstno
kategorijo v zaostanku dolga za vso organizacijo.

**Javna uprava.** Dolga zaposlitvena doba, pogosta v javnih organizacijah, lahko
za navidezno stabilnostjo skrije hudo tveganje nedokumentiranega znanja, ker
sistem, ki ga petnajst let vzdržuje ista oseba, lahko deluje povsem dobro vse do
njene upokojitve. Zdravje dokumentacije izrecno obravnavajte kot skrb za
neprekinjenost delovanja, neposredno povezano s kadrovskim načrtovanjem in
nasledstvom, ne le inženirsko prijetnost.

## Primeri

**Veliko podjetje.** Finančno podjetje je med nepovezano reorganizacijo odkrilo,
da njegov osrednji stroj za izračun tveganja nima smiselne dokumentacije razen
nekaj zastarelih komentarjev v kodi, inženirja, ki sta ga najbolje razumela, pa
sta bila hkrati prerazporejena na novo pobudo. Nujni napor z dokumentacijo, pod
precejšnjim časovnim pritiskom, je kritično znanje izluščil in zapisal pred
začetkom veljavnosti prerazporeditve, a je postopek vzel več tednov namenskega
časa starejših inženirjev, ki bi ga lahko razporedili postopneje in cenejše, če
bi zdravje dokumentacije spremljali in postavljali v prednost proaktivno,
namesto da so ga odkrili kot nujni primer.

**Javna uprava.** Desetletja star sistem za vodenje zadev državne vlade je skozi
leta nabral precej dokumentacije, revizija odkrivnosti pa je ugotovila, da novi
člani ekipe dosledno niso našli ustrezne obstoječe dokumentacije in so v
skupnih kanalih znova in znova spraševali ista peščica vprašanj, na katera je v
resnici že bilo odgovorjeno nekje v razpršeni, slabo urejeni platformi za
dokumentacijo agencije. Namesto pisanja nove vsebine je agencija vlagala v
preureditev in izboljšanje iskanja in navigacije obstoječe dokumentacije,
poznejša anketa pa je pokazala merljivo manj ponavljajočih se vprašanj in občutno
hitrejšo sporočeno izkušnjo uvajanja novega osebja brez ene same nove strani.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos namernega merjenja in upravljanja zdravja dokumentacije je preprečen
strošek krize: zgornji finančni primer kaže razliko med proaktivnim, postopnim
zajemom znanja in dragim, stisnjenim nujnim naporom, ki ga izsili nenačrtovano
gibanje osebja. Nedokumentirano kritično znanje je trajna obveznost, ki vidno ne
stane nič, dokler v trenutku ne postane zelo draga.

Skupni stroški lastništva so večinoma disciplina spremljanja nadomestkov, ki jih
ta tema priporoča, vzorcev dostopa, zastarelosti, ponavljajočih se vprašanj,
časa uvajanja, in pripravljenost vrzeli dokumentacije vključiti v prednostni
zaostanek namesto večnega obravnavanja kot naloge nižjega statusa od dela s
kodo. Ta disciplina stane veliko manj kot kriza z izluščevanjem znanja, ki jo
finančni primer kaže kot nadomestek.

## Protivzorci in pasti

- **Štetje obstoja dokumentacije namesto koristnosti:** ne pove skoraj ničesar o
  tem, ali je znanje v potrebi res dostopno.
- **Pisanje nove vsebine kot odziv na ponavljajoča se vprašanja brez
  predhodnega preverjanja odkrivnosti:** pogosto obravnava povsem napačno
  težavo.
- **Nikoli preverjanje zastarelosti dokumentacije glede na spremembe sistema:**
  tvega dejavno zavajajočo, zastarelo vsebino.
- **Obravnavanje dolga dokumentacije kot večno nižjega statusa od dolga v
  kodi:** ga pušča kronično odloženega in nevidnega na zaostanku.
- **Zamenjevanje navidezne stabilnosti, sistema, ki se leta ni spremenil, z
  nizkim tveganjem:** za sistemom, ki preprosto še ni potreboval edinega
  strokovnjaka, lahko skriva hudo, nedokumentirano težavo faktorja avtobusa.
- **Odkritje kritičnega nedokumentiranega znanja šele ob nujni kadrovski
  zamenjavi:** draga, preprečljiva odpoved, ki jo ta tema skuša preprečiti.

## Model zrelosti

- **Raven 1, Začetek:** Zdravje dokumentacije se ne meri; koncentracija znanja
  in tveganje zastarelosti se odkrijeta le v krizi.
- **Raven 2, Razvoj:** Nekaj dokumentacije obstaja, a dostopa, zastarelosti ali
  odkrivnosti se ne spremlja sistematično.
- **Raven 3, Standardizacija:** Dostop in zastarelost se spremljata za kritične
  sisteme, čas uvajanja pa se po vsej organizaciji meri kot nadomestek zdravja
  znanja.
- **Raven 4, Upravljanje:** Vrzeli dokumentacije so vključene v prednostni
  zaostanek tehničnega dolga in navzkrižno preverjene s tveganjem faktorja
  avtobusa za prepoznavo najhujših skupnih tveganj.
- **Raven 5, Orkestracija:** Organizacija proaktivno prepozna in obravnava
  nedokumentirano tveganje kritičnega znanja, preden ga izsili kadrovska
  sprememba, in lahko pokaže konkretna, merljiva izboljšanja uvajanja ali odziva
  na incidente zaradi naložbe v dokumentacijo.

## Ideje za razpravo

1. Kakšna je trenutno naša najhujša kombinacija nizkega faktorja avtobusa in slabe dokumentacije?
2. Katero vprašanje se ponavlja, čeprav dokumentiran odgovor obstaja?
3. Kako bi vedeli, da je del kritične dokumentacije zastarel in zavajajoč?
4. Ali zaostanek tehničnega dolga vključuje vrzeli dokumentacije ali so nevidne?
5. Koliko bi nas stalo, če bi letos odšel edini strokovnjak za naš najslabše dokumentiran sistem?

## Ključne ugotovitve

- Merite **koristnost, ne obstoja**: ali dokumentacija res pomaga, z
  nadomestki, kot so vzorci dostopa, zastarelost in ponavljajoča se vprašanja.
- **Ponavljajoča se vprašanja kljub dokumentiranim odgovorom** razkrijejo težavo
  z odkrivnostjo, ne nujno z obsegom vsebine.
- **Čas uvajanja do produktivnega prispevka** je močan praktičen nadomestek za
  splošno zdravje znanja.
- **Nedokumentirano kritično znanje je kopičeče se tveganje**, zlasti skupaj z
  nizkim faktorjem avtobusa (tema 3.5); vidno ne stane nič, dokler hkrati ne
  stane zelo veliko.
- **Vrzeli dokumentacije vključite v zaostanek tehničnega dolga** (tema 4.5),
  da pošteno tekmujejo za prednostno zmogljivost.

## Viri in nadaljnje branje

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, by
  Jared Bhatti, Zachariah Goldberg, Ted Kubaska, and Sarah Moir (praktične
  prakse dokumentiranja za inženirske ekipe).
- *A Philosophy of Software Design*, by John Ousterhout (razmerje med
  dokumentacijo, zapletenostjo in vzdržljivostjo).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (posledice zgoščenega
  proti razpršenemu znanju za organizacijsko zasnovo).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (dokumentacija kot ena zmogljivosti, povezanih z
  uspešnostjo dostave).
