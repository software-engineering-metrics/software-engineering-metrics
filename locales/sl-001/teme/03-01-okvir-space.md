# 3.1 Okvir SPACE

## Pregled in motivacija

[Okvir SPACE](https://queue.acm.org/detail.cfm?id=3454124), ki so ga leta 2021
objavili raziskovalci Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila,
Thomas Zimmermann, Brian Houck in Jenna Butler, je zgrajen za odgovor na
konkretno težavo: enoštevilčne metrike
[produktivnosti](https://en.wikipedia.org/wiki/Productivity) razvijalcev, vrstice kode, število commitov, točke
zgodb, je trivialno izigrati in redno zavajajo. SPACE namesto tega predlaga
merjenje po petih razsežnostih: **zadovoljstvo in dobro počutje**, **uspešnost**,
**dejavnost**, **komunikacija in sodelovanje** ter **učinkovitost in tok**. Nobena
črka ni mišljena sama zase; pravi prispevek okvira je disciplina, da vseh pet
držite na očeh, da ekipa ne more biti videti produktivna na eni osi in tiho
škoditi drugi.

To šteje, ker produktivnost razvijalcev ni ena stvar. Ekipa je lahko zelo dejavna
(veliko commitov, veliko pull requestov), a slabo uspešna (delo ne premika
izidov, ki štejejo). Ekipa je lahko kratkoročno uspešna, medtem ko se
zadovoljstvo sesuje, vodilni kazalnik odhodov in zloma kakovosti, ki se pokaže
mesece pozneje. Uvid SPACE, ki neposredno gradi na temah 1.2 in 1.3 te knjige,
je, da bo vsaka od teh razsežnosti, zasledovana kot samostojen cilj, izigrana na
račun drugih, okvir pa obstaja prav zato, da ta kompromis naredi viden, preden
povzroči resnično škodo.

Velikim ekipam SPACE vodstvu da skupen besednjak za pogovor, ki sicer privzeto
zdrsne k razsežnosti, ki jo je najlažje meriti, skoraj vedno dejavnosti. Velika
podjetja, ki primerjajo produktivnost številnih ekip, potrebujejo okvir, ki se
upre vleki k štetju commitov; javne organizacije, ki na konkurenčnem trgu dela
čutijo pritisk zaposlovanja in zadrževanja, pa podatke o zadovoljstvu in dobrem
počutju potrebujejo enako resno kot podatke o dostavi, ker izguba izkušenega
inženirja zaradi izgorelosti stane veliko več, kot je kdaj prihranil izložek
katerega koli posameznega sprinta.

## Ključna načela

- **Nobeni razsežnosti SPACE sami ne gre zaupati.** Vrednost okvira izhaja prav
  iz merjenja več skupaj.
- **Vsaj ena metrika iz vsaj treh razsežnosti, z mešanico subjektivnih in
  objektivnih virov, je najmanj za uravnoteženo sliko.** Nabor, vzet povsem iz
  ene razsežnosti ali vrste podatkov, SPACE v resnici ne uporablja.
- **Dejavnost je razsežnost, najbolj dovzetna za zlorabo kot samostojen
  nadomestek.** Je najlažje merljiva in sama najmanj predstavlja dejansko
  vrednost.
- **Merjenje na ravni ekipe in posameznika zahteva različno obravnavo.** SPACE
  je zasnovan predvsem za vpogled na ravni ekipe in sistema, ne za točkovnice
  posameznikov.
- **Pet razsežnosti medsebojno vpliva.** Sprememba, ki eno izboljša, lahko drugo
  poslabša, okvir pa obstaja, da ta kompromis ujame.

## Priporočila

### Nabor metrik zgradite iz vsaj treh razsežnosti, preden mu zaupate

SPACE ne sprejemajte tako, da izberete eno priljubljeno razsežnost, navadno
dejavnost ali uspešnost, in to imate za opravljeno. Namenoma izberite vsaj eno
metriko iz vsaj treh od petih razsežnosti, z mešanico objektivne
instrumentacije (tema 1.5) in subjektivnih anketnih podatkov (tema 3.7), preden
predstavite kakršenkoli sklep o produktivnosti ekipe. Ta najmanjša sestava
preprečuje, da bi se SPACE zrušil nazaj v težavo enega nadomestka, za katere
rešitev je bil zasnovan.

### Metrike dejavnosti obravnavajte kot kontekst, nikoli kot naslov

Števila commitov, vrstic kode in pull requestov so legitimni podatki razsežnosti
dejavnosti SPACE, a nikoli ne bi smeli biti primarna ali edina metrika o
produktivnosti ekipe. Podatke o dejavnosti uporabite za kontekst drugih
razsežnosti, na primer opazite, da je padec dejavnosti sovpadel z rastjo
zadovoljstva, ker je ekipa končno imela prostor za odplačevanje tehničnega dolga,
ne kot samostojno sodbo. Tema 3.4 posebna tveganja te razsežnosti obravnava
poglobljeno.

### SPACE uporabljajte na ravni ekipe in sistema, ne posameznika

Izvirna raziskava SPACE in poznejši sprejem v industriji okvir obravnavata kot
lečo za razumevanje produktivnosti ekipe in organizacije, ne kot točkovnico
uspešnosti posameznika. Uporaba razsežnosti SPACE za razvrščanje posameznikov,
zlasti dejavnosti, ponovno ustvari prav tveganje izigravanja, pred katerim svari
tema 1.2, in zlorabi okvir, ki za to rabo nikoli ni bil potrjen.

### Spremljajte kompromise med razsežnostmi, ne le gibanje znotraj ene

Prava diagnostična moč okvira izhaja iz opazovanja, kako se razsežnosti gibljejo
druga glede na drugo. Rastoča uspešnost ob padajočem zadovoljstvu je opozorilo,
vredno takojšnje preiskave, ki lahko nakazuje nevzdržen tempo. Rastoča dejavnost
ob ravni ali padajoči uspešnosti nakazuje nesmiselno delo namesto pravega
napredka. Vseh pet razsežnosti v stalnem ritmu preglejte skupaj prav za te
medrazsežnostne vzorce, ne le vsake številke posebej.

### Ritme merjenja med razsežnostmi primerno mešajte

Nekatere razsežnosti SPACE se spreminjajo počasi in jih je najbolje meriti
občasno (zadovoljstvo, navadno četrtletni cikli anket); druge se spreminjajo
hitro in jim koristi pogostejše samodejno spremljanje (dejavnost, učinkovitost
in tok, oboje večinoma instrumentabilno iz obstoječih sistemov). Ritem merjenja
uskladite z naravno hitrostjo spreminjanja vsake razsežnosti, namesto da vsako
metriko silite v isti urnik poročanja.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Nabor z eno razsežnostjo (navadno dejavnost) | Preprost, poceni, domač | Lahko izigrljiv, spregleda človeško ceno nevzdržnih praks |
| Polni sprejem petih razsežnosti SPACE | Uravnotežen, upira se izigravanju ene osi, ujame kompromise | Zahteva več instrumentacije in naložbe v ankete |
| Uporaba SPACE na ravni ekipe | Ustreza potrjeni rabi okvira, varuje posameznike pred zlorabo | Ne more odgovoriti na vprašanja o posameznikih, ki jih vodstvo včasih želi |
| Uporaba SPACE na ravni posameznika | Nekaterim vodjem se zdi neposredno uporabna | Zlorablja okvir; močno tveganje izigravanja in morale |

Osrednja napetost je **popolnost merjenja proti strošku in zapletenosti**. Polna,
uravnotežena izvedba SPACE zahteva več instrumentacije, več dela pri zasnovi anket
in več discipline za skupni pregled vseh petih razsežnosti kot preprosta plošča
dejavnosti. Napetost razrešite tako, da začnete z res minimalnim, a uravnoteženim
naborom, vsaj eno metriko iz vsaj treh razsežnosti, namesto da bi disciplino
okvira povsem preskočili ali prvi dan poskusili z ogromno, polno instrumentirano
različico vseh petih.

## Vprašanja za razpravo z ekipo

1. **Ali naš trenutni nabor metrik produktivnosti črpa iz vsaj treh razsežnosti
   SPACE ali v njem prevladujejo le podatki o dejavnosti?** Ploščo izrecno
   preglejte po petih razsežnostih; večina organizacij je ob pošteni oceni veliko
   bolj obtežena z dejavnostjo, kot se zaveda.

2. **Smo kdaj videli, da se ena razsežnost SPACE izboljšuje, medtem ko druga
   tiho slabša, in smo to takrat opazili?** Natanko ta medrazsežnostni kompromis
   okvir ujame. Poglejte v zadnjem letu obdobje, ko so se metrike dostave
   izboljšale, in vprašajte, kaj so v istem oknu kazali podatki o zadovoljstvu in
   dobrem počutju.

3. **Ali se podatki SPACE kdaj, četudi neformalno, uporabljajo za ocenjevanje ali
   primerjavo posameznikov namesto ekip?** To zlorablja okvir in vabi k
   izigravanju. Bodite iskreni glede tega, kako se o teh metrikah dejansko
   razpravlja, ne le, kako politika pravi, da naj se uporabljajo.

4. **Kako bi opazili, če bi ekipa metrike uspešnosti izboljšala na račun
   nevzdržnega tempa?** Brez podatkov o zadovoljstvu in dobrem počutju ob
   podatkih o uspešnosti je tak kompromis neviden, dokler se mesece pozneje ne
   pokaže kot odhodi ali zlom kakovosti.

5. **Kakšen je ritem merjenja za vsako od petih razsežnosti in ali ustreza temu,
   kako hitro se vsaka dejansko spreminja?** Četrtletna anketa o zadovoljstvu ob
   podatkih o dejavnosti v realnem času je razumno neujemanje ritma; isti ritem
   za vseh pet brez premisleka ni.

6. **Če bi se jutri pridružil nov vodja inženirstva in gledal le našo ploščo, ali
   bi dobil uravnoteženo sliko produktivnosti ekipe ali izkrivljeno?** To je
   praktični preizkus, ali vaš nabor res doseže ravnotežje SPACE ali le nakazuje
   okvir, v praksi pa ostaja obtežen z dejavnostjo.

## Pogled po sektorjih

**Startup.** Polna petrazsežnostna izvedba je za peščico inženirjev, ki se
pogovarjajo vsak dan in zadovoljstvo in sodelovanje čutijo neposredno, navadno
pretirana. Ena navada, vredna zgodnjega sprejema, je upiranje vleki k metrikam
samo dejavnosti, ko ekipa preseže velikost, kjer neformalna ozaveščenost pokrije
vse.

**Malo podjetje.** Brez namenske funkcije za kadrovsko analitiko ostanite
preprosti: obstoječe podatke o dostavi (tema 2.10) parite s kratkim,
neformalnim, rednim preverjanjem zadovoljstva, četudi z anketo z enim vprašanjem.
Ta minimalni par osrednjo disciplino okvira zajame veliko bolje kot plošča samo z
dejavnostjo.

**Veliko podjetje.** Tu si polni okvir zasluži svojo zapletenost. Uravnotežen
nabor SPACE poenotite po ekipah, da vodstvo produktivnost primerja pošteno,
namesto da privzame ekipo z najimpresivnejšim grafom commitov, in vlagajte v
anketno infrastrukturo iz teme 3.7, da bodo podatki o zadovoljstvu in
sodelovanju enako zanesljivi kot objektivna instrumentacija.

**Javna uprava.** Pritisk zaposlovanja in zadrževanja, zlasti kjer plača javnega
sektorja ne more vedno tekmovati z zasebnimi ponudbami, naredi podatke o
zadovoljstvu in dobrem počutju resnično strateško skrb, ne mehek dodatek. SPACE v
načrtovanju kadra in utemeljevanju proračuna obravnavajte enako resno kot metrike
dostave, ker se cena izgube izkušenega inženirja zaradi izgorelosti meri v
mesecih institucionalnega znanja, ki ga zamenjava ne more takoj zagotoviti.

## Primeri

**Veliko podjetje.** Inženirsko vodstvo programskega podjetja je leta spremljalo
števila commitov in opravljene točke zgodb kot glavni signal produktivnosti. Po
sprejemu polnejšega nabora SPACE, vključno s četrtletno anketo o zadovoljstvu in
analizo omrežja sodelovanja (tema 3.5), je odkrilo, da ima ekipa z najvišjimi
številkami dejavnosti tudi najnižje ocene zadovoljstva in najvišjo stopnjo
prostovoljnih odhodov v naslednjem letu. Številke dejavnosti same so dejavno
zavajale; polnejša slika je vodila k namernemu zmanjšanju hkratne obremenitve te
ekipe (načelo WIP iz teme 2.5 na človeški ravni) in merljivemu okrevanju tako
zadovoljstva kot sčasoma vzdržne uspešnosti.

**Javna uprava.** Državna agencija za digitalne storitve, ki za inženirski
talent tekmuje z zasebnimi plačami, ki jih ni mogla dosegati, je sprejela
uravnotežen nabor SPACE prav za utemeljitev nedenarnih naložb v zadrževanje:
boljša orodja, zaščiten čas za osredotočenost in manj trenja v postopkih. Anketni
podatki o zadovoljstvu skupaj z metrikami učinkovitosti in toka (tema 3.6) so
pokazali, da je pogostost prekinitev, ne plača, najmočnejši napovednik namere
odhoda v podatkih izstopnih pogovorov. Poznejša naložba agencije v politiko
zaščitenega časa za osredotočenost, neposredno utemeljena s temi podatki SPACE,
je korelirala z merljivim izboljšanjem zadrževanja v naslednjih osemnajstih
mesecih.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos polnega sprejema SPACE so preprečeni odhodi in preprečen zlom kakovosti
zaradi izgorelosti, oboje veliko dražje od stroška instrumentacije okvira. Nabor
samo z dejavnostjo je lahko leto ali dve videti odlično, vse dokler se človeška
cena ne nabere naenkrat, takrat pa cena zamenjave izgubljenega znanja in obnove
zdravja ekipe zasenči vsak dobiček produktivnosti, ki ga je ozki nabor kdaj
navidezno pokazal.

Skupni stroški lastništva zajemajo anketno infrastrukturo (tema 3.7) in
disciplino skupnega pregleda vseh petih razsežnosti namesto privzemanja
najlažje. Ta strošek je res vreden: zgornji primer velikega podjetja kaže
resničen, odkritljiv vzorec, visoka dejavnost, ki prikriva visoko tveganje
odhodov, ki ga ožji nabor nikoli ne bi razkril, dokler škoda ne bi bila storjena.

## Protivzorci in pasti

- **Sprejem SPACE le po imenu, v praksi pa še vedno obtežen z dejavnostjo:**
  najpogostejša odpoved, ki izniči ves namen okvira.
- **Uporaba razsežnosti SPACE na točkovnicah posameznikov:** zlorablja okvir,
  potrjen za vpogled na ravni ekipe in sistema.
- **Pregled razsežnosti osamljeno namesto spremljanja medrazsežnostnih
  kompromisov:** spregleda vzorec, ki ga SPACE izrecno ujame.
- **Vsiljevanje istega ritma merjenja vsaki razsežnosti:** zapravlja trud na
  počasnih razsežnostih in premalo meri hitre.
- **Obravnavanje ene ocene zadovoljstva kot zadostne brez objektivnih
  podatkov:** izgubi ravnotežje subjektivnih in objektivnih virov, ki ga okvir
  zahteva.
- **Prezrtje slabšajočega se trenda v eni razsežnosti, ker je druga videti
  dobro:** natanko odpoved, ki jo medrazsežnostna disciplina okvira prepreči.

## Model zrelosti

- **Raven 1, Začetek:** Produktivnost se meri le z metrikami dejavnosti, brez
  podatkov o zadovoljstvu, sodelovanju ali učinkovitosti.
- **Raven 2, Razvoj:** Nekaj dodatnih razsežnosti se meri neformalno, ni pa
  doslednega medrazsežnostnega pregleda in standarda najmanjše sestave.
- **Raven 3, Standardizacija:** Uravnotežen nabor iz vsaj treh razsežnosti SPACE
  se dosledno uporablja na ravni ekip po vsej organizaciji.
- **Raven 4, Upravljanje:** Vseh pet razsežnosti se redno pregleduje skupaj,
  medrazsežnostni kompromisi se dejavno preiskujejo, okvir pa informira resnične
  kadrovske in procesne odločitve.
- **Raven 5, Orkestracija:** Podatki SPACE neposredno oblikujejo načrtovanje
  kadra in naložbe v zadrževanje, organizacija pa lahko pokaže konkretne
  posege, informirane z medrazsežnostnimi vzorci, ki so hkrati merljivo
  izboljšali dostavo in dobro počutje razvijalcev.

## Ideje za razpravo

1. Katera razsežnost SPACE je v našem trenutnem naboru najbolj premalo merjena?
2. Smo kdaj videli, da dejavnost ekipe raste, medtem ko zadovoljstvo tiho pada?
3. Kako bi danes ujeli ekipo, ki dolgoročno vzdržnost zamenjuje za kratkoročni izložek?
4. Ali se katerikoli podatek, podoben SPACE, trenutno uporablja za ocenjevanje posameznikov namesto ekip?
5. Kakšna bi bila za nas konkretno res uravnotežena plošča produktivnosti?

## Ključne ugotovitve

- SPACE obsega pet razsežnosti, **zadovoljstvo in dobro počutje, uspešnost,
  dejavnost, komunikacijo in sodelovanje ter učinkovitost in tok**, nobeni sami
  pa ne gre zaupati.
- Nabor zgradite iz **vsaj treh razsežnosti** z mešanico objektivnih in
  subjektivnih virov.
- **Metrike dejavnosti obravnavajte kot kontekst**, nikoli kot naslovni signal
  produktivnosti (tema 3.4).
- SPACE uporabljajte na **ravni ekipe in sistema**, ne kot točkovnico
  posameznika.
- Razsežnosti preglejte skupaj in pazite na **medrazsežnostne kompromise**, ne
  le gibanje znotraj ene.

## Viri in nadaljnje branje

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021): izvirni članek o okviru SPACE.
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (raziskovalni temelj, skupen z metrikami DORA).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (klasičen primer za obravnavanje produktivnosti razvijalcev kot
  človeškega, ne zgolj mehanskega vprašanja).
- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink
  (raziskave motivacije, pomembne za merjenje zadovoljstva in dobrega počutja).
