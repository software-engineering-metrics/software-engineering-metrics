# 3.3 Metrike uspešnosti in nadomestni kazalniki izidov

## Pregled in motivacija

**Uspešnost**, P v SPACE (tema 3.1), je razsežnost, ki jo najpogosteje zamenjajo z
dejavnostjo, in ta tema obstaja prav zato, da to zmedo prepreči. Uspešnost
vpraša, ali je delo inženirja ali ekipe res dalo dober
[izid](https://en.wikipedia.org/wiki/Outcome_(probability)): funkcijo, ki je šla
v produkcijo in delovala, sistem, ki je ostal zanesljiv, spremembo, ki je
poslovno ali uporabniško metriko premaknila v pravo smer. Dejavnost (tema 3.4)
vpraša le, koliko gibanja je bilo. Ekipa je lahko zelo dejavna in slabo uspešna,
dostavlja stalne majhne spremembe, ki izida nikoli ne premaknejo, mogoče pa je
tudi nasprotno: ekipa, ki dostavlja redko, a njene spremembe zanesljivo zadenejo
natanko prav.

Težava te razsežnosti je, da izida pogosto ni mogoče pripisati eni osebi ali
celo eni ekipi; izidi programja nastajajo iz sodelovanja, iz odločitev, ki so jih
pred meseci sprejeli ljudje, ki so medtem prešli na druge projekte, iz tržnih
razmer, ki jih noben inženir ne nadzoruje. Raziskovalci SPACE so bili glede tega
izrecni: uspešnost naj se meri na ravni sistema ali ekipe z več stekajočimi se
signali, ne skrčena na eno številko in gotovo ne pripisana posameznemu inženirju
osamljeno. Ta tema napotek jemlje resno in pripisovanje uspešnosti posamezniku
obravnava kot past, ki se ji je treba dejavno izogibati, ne kot bližnjico, ko je
priročno.

Za velike ekipe je pravilno merjenje uspešnosti tisto, kar loči program metrik,
ki izide res izboljša, od tistega, ki zgolj nagrajuje vidno zaposlenost. Velika
podjetja, ki primerjajo uspešnost številnih ekip, potrebujejo signale, ki se
upirajo izigravanju s surovim obsegom izložkov; javne organizacije, ki
nadzornim organom utemeljujejo naložbe v tehnologijo, pa morajo pokazati, da je
inženirski trud ustvaril resnične izide, ne le dostavljene izdelke, kar je natanko
načelo izidov pred izložki iz teme 1.3, uporabljeno pri tej razsežnosti.

## Ključna načela

- **Uspešnost meri, ali je delo dalo dober izid, ne, koliko dela je bilo.** To je
  osrednja razlika od razsežnosti dejavnosti.
- **Uporabljajte več stekajočih se signalov, nikoli ene številke uspešnosti.**
  Noben posamezen nadomestek ni dovolj zanesljiv, da bi stal sam.
- **Merite na ravni ekipe ali sistema.** Pripisovanje izidov posamezniku je
  navadno nezanesljivo in vabi prav tisto izigravanje, pred katerim knjiga svari.
- **Kakovost je del uspešnosti, ne ločena skrb.** Delo, ki se dostavi, a kaj
  drugega pokvari, v resnici ni bilo uspešno.
- **Signal uspešnosti brez pripete odločitve je okras**, natanko po splošnem
  načelu teme 1.1 za to razsežnost.

## Priporočila

### Združite več stekajočih se signalov namesto ene ocene uspešnosti

Dokaze o uspešnosti črpajte iz več virov: stopnjo neuspešnih sprememb (tema
2.10) in stopnjo ubežnih napak (tema 5.1) za kakovost, izide uvajanja, vezane na
dejansko uporabo funkcij (tema 5.2), za to, ali je delo štelo, in kvalitativno
oceno sodelavcev ali vodje o prispevku ekipe k strateškim ciljem za kontekst, ki
ga čista metrika ne zajame. Noben sam ni zanesljiv; skupaj, ko se stekajo k
istemu sklepu, so veliko zaupanja vrednejši od katerekoli ene številke.

### Merite na ravni ekipe, uprite se pripisovanju posamezniku

Izidi programja le redko izhajajo iz dela ene osebe; nastajajo iz načrtovalskih
odločitev, povratnih informacij pregledov, prejšnjega dela ljudi, ki so ekipo
morda že zapustili, in sodelovanja čez meje. Pripis izida enemu inženirju je
navadno lažna natančnost, ki to resničnost prezre in posameznikom da močno
spodbudo, da varujejo zasluge namesto prostega sodelovanja, natanko popačenje
spodbud, pred katerim svari tema 1.2.

### Kakovost vgradite neposredno v definicijo uspešnosti

Funkcija, dostavljena pravočasno, ki pa povzroči val produkcijskih incidentov,
ni bila uspešna, četudi bi jo naiven pogled izključno po izložkih štel za
dostavljeno. Stopnjo neuspešnih sprememb, stopnjo ubežnih napak in podatke o
incidentih po izdaji vgradite neposredno v ocenjevanje uspešnosti, namesto da
kakovost obravnavate kot ločeno, nepovezano skrb, merjeno le v delih 4 in 6 te
knjige.

### Podatke o uspešnosti uporabite za naložbe in procese, ne za razvrščanje posameznikov

Produktivna raba podatkov o uspešnosti je odločanje, kam dalje vlagati (ekipa, ki
dosledno dosega močne izide, si zasluži več virov in avtonomije) in kje
preiskovati (ekipa, katere delo dosledno ne zadene, potrebuje pomoč, ne krivde,
po diagnostičnem okviru teme 1.1). Tekmovalno razvrščanje posameznikov ali ekip
po podatkih o uspešnosti vabi prav tisto izigravanje in škodo morali, pred
katerimi knjiga svari, in redko da boljše izide kot diagnostična raba.

### Bodite pošteni glede meja pripisovanja, zlasti pri platformnih in omogočitvenih ekipah

Ekipe, ki gradijo skupno infrastrukturo, notranja orodja ali platformne
zmožnosti (platformno inženirstvo neposredno obravnava tema o platformnem
inženirstvu v sorodni knjigi `software-engineering-guide`), imajo prispevek k
izidom pogosto več korakov stran od kateregakoli posameznega uporabniškega
kazalnika. Uspešnost teh ekip merite prek učinka na ekipe, ki jih omogočajo,
uporabe njihove platforme in zmanjšanja trenja, ki ga sporočajo uporabniške
ekipe, namesto da delo, ki je po naravi posredno, silite v neprimerno neposredno
metriko izida.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Ena ocena uspešnosti na ekipo | Preprosta za predstavitev in primerjavo | Lažna natančnost; skrije, kateri signal je oceno v resnici gnal |
| Več stekajočih se signalov | Zaupanja vrednejše, upira se izigravanju ene metrike | Težje strniti v eno številko; zahteva več konteksta za razlago |
| Merjenje uspešnosti na ravni ekipe | Ustreza temu, kako izidi v resnici nastajajo | Ne more neposredno odgovoriti o prispevku posameznika |
| Pripisovanje uspešnosti posamezniku | Deluje neposredno uporabno za ocene | Navadno lažna natančnost; močno tveganje izigravanja in varovanja zaslug |

Osrednja napetost je **natančnost proti poštenosti**. Eno številko uspešnosti na
ekipo ali, še huje, na posameznika je lahko primerjati in razvrščati, a ta
natančnost je navadno lažna in za čisto videti številko skriva resnično
negotovost glede pripisovanja in kakovosti. Napetost razrešite tako, da manj
urejeno večsignalno sliko sprejmete kot pošteno in se uprete pritisku vodstva ali
postopkov ocen uspešnosti, da bi jo strnili nazaj v eno lažno natančno oceno.

## Vprašanja za razpravo z ekipo

1. **Ali trenutno merjenje uspešnosti združuje več stekajočih se signalov ali se
   zanaša na eno številko, ki se zdi natančnejša, kot je?** Preglejte, kar
   trenutno imenujete »metrika uspešnosti«, in preverite, koliko neodvisnih
   stekajočih se signalov jo dejansko napaja.

2. **Smo kdaj uspešnost ekipe ali posameznika pripisali, ne da bi upoštevali
   sodelovalno, medekipno naravo nastanka izida?** Izberite nedaven uspeh in
   izsledite, koliko je bil odvisen od ljudi, odločitev ali prejšnjega dela zunaj
   ekipe ali osebe, ki je dobila zasluge.

3. **Ali merjenje uspešnosti vključuje kakovost ali le hitrost dostave in obseg
   izložkov?** Dostavljena funkcija, ki je pozneje povzročila večje produkcijske
   incidente, ne sme šteti kot visoka uspešnost; preverite, ali bi trenutno
   merjenje ta primer ujelo.

4. **Kako merimo uspešnost platformnih ali omogočitvenih ekip, katerih prispevek
   k izidom je posreden?** Če je pošten odgovor »no, ne merimo«, je ta vrzel
   vredna imenovanja in neposredne obravnave, namesto da te ekipe ostanejo
   dejansko nemerjene ali nepošteno merjene z uporabniškimi izidi, ki jim ne
   ustrezajo.

5. **So bili podatki o uspešnosti kdaj, formalno ali neformalno, uporabljeni za
   tekmovalno razvrščanje posameznikov?** Ta odmik, podobno tveganju pri
   zadovoljstvu iz teme 3.2, poškoduje poštenost podatkov in pripravljenost ekipe
   za odprto sodelovanje.

6. **Ko se stekajoči signali ne strinjajo, na primer visoka hitrost dostave ob
   rastoči stopnji napak, kaj sklenemo in ali naš postopek to nesoglasje dobro
   obravnava?** Nesoglasje med signali je samo dragocena informacija; pogovorite
   se, ali ga ekipa trenutno obravnava kot šum za prezrtje ali kot pravo
   ugotovitev, vredno preiskave.

## Pogled po sektorjih

**Startup.** Uspešnost je navadno vidna neposredno: ali je funkcija delovala, so
jo stranke sprejele, se je metrika premaknila. Formalno večsignalno merjenje je v
tem obsegu pogosto nepotrebno; tveganje je, da uspeh ali neuspeh v hitri, zelo
sodelovalni majhni ekipi prehitro pripišete eni osebi, čeprav zasluge in krivda
redko pripadajo le enemu.

**Malo podjetje.** Obstoječe podatke o dostavi in kakovosti (tema 2.10, tema 5.1)
združite z neposrednim, poštenim pogovorom o tem, ali je nedavno delo res
pomagalo poslu, namesto gradnje formalne večsignalne instrumentacije, ki je
nimate zmogljivosti vzdrževati.

**Veliko podjetje.** Tu si disciplina večsignalnega merjenja na ravni ekipe
zasluži naložbo, ker je pritisk, da se uspešnost med desetinami ekip skrči na eno
primerljivo številko, tu najmočnejši, škoda lažne natančnosti pa se kopiči po
odločitvah o virih vse organizacije. Temu pritisku se izrecno uprite in zgradite
večsignalni argument, zakaj je to pomembno.

**Javna uprava.** Dokazati, da je inženirska naložba dala resnične izide, ne le
dostavljenih izdelkov, je pogosto osrednje vprašanje nadzornega organa.
Večsignalno merjenje uspešnosti, izrecno vezano na metrike izidov (tema 5.3)
namesto samo na dostavne nadomestke, da veliko močnejši in obranljivejši odgovor
kot samo število dejavnosti ali dostav.

## Primeri

**Veliko podjetje.** Vodstvo maloprodajnega tehnološkega podjetja je inženirske
ekipe neformalno razvrščalo po točkah zgodb na sprint in to obravnavalo kot
nadomestek uspešnosti. Po uvedbi večsignalnega pristopa, ki združuje podatke o
dostavi, stopnjo neuspešnih sprememb in uporabo funkcij po izdaji, je odkrilo, da
ima ekipa z najvišjim dokončanjem točk zgodb najnižjo stopnjo uporabe funkcij v
podjetju: hitro so dostavljali, a gradili stvari, ki jih stranke niso
uporabljale. Prerazporeditev prednosti načrta te ekipe na podlagi polnejše slike
namesto zavajajoče enoštevilčne lestvice je v enem četrtletju preusmerila veliko
inženirske zmogljivosti k delu z večjim učinkom.

**Javna uprava.** Inženirski program državne davčne uprave je moral nadzornemu
odboru pokazati, da je velika naložba v sisteme izboljšala uspešnost, ne le
dostavila pogodbeni obseg. Namesto samih točk zgodb ali mejnikov je predstavil
stekajoč se nabor signalov: nižjo stopnjo napak pri obdelavi, nižji mediani čas
obdelave in višjo stopnjo uspešno dokončanih samopostrežnih postopkov, vse
vezano na konkretne dostavljene dele sistema. Večsignalna, v izide vezana
predstavitev je zadovoljila preverjanje odbora na način, ki ga preprosto
poročilo »dostavljeno po urniku« iz prejšnjega programa leto prej ni.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos merjenja uspešnosti s stekajočimi se, v izide vezanimi signali namesto z
lažno natančno eno številko so boljše odločitve o virih: organizacija, ki vidi,
katere ekipe res premikajo izide, lahko dalje vlaga tja, kjer to šteje, in
preiskuje, kjer ne, namesto da nagrajuje ekipo, ki je slučajno videti najbolj
zaposlena. Zgornji maloprodajni primer je tipičen: zavajajoča enoštevilčna
lestvica je naložbeno pozornost usmerjala stran od tja, kjer bi res pomagala.

Skupni stroški lastništva so višji kot pri eni metriki, ker zahtevajo
združevanje podatkov iz več virov (dostava, kakovost, izid) in upiranje
organizacijskemu pritisku, da sliko strnete v eno primerljivo številko. Ta
strošek je vreden, ker druga možnost, lažno natančna ena ocena, dejavno zavaja
odločitve o virih, ki naj bi jih podatki o uspešnosti informirali.

## Protivzorci in pasti

- **Zamenjevanje dejavnosti z uspešnostjo:** najpogostejša napaka, ki jo ta
  razsežnost izrecno preprečuje.
- **Pripisovanje uspešnosti posamezniku za sodelovalne, medekipne izide:**
  navadno lažna natančnost, ki zavira sodelovanje.
- **Izključitev kakovosti iz definicije uspešnosti:** nagrajuje delo, ki se
  dostavi, a kaj drugega pokvari.
- **Vsiljevanje neposredne metrike izida platformnim ali omogočitvenim ekipam:**
  meri napačno stvar pri delu, ki je po naravi posredno.
- **Strnjevanje več stekajočih se signalov nazaj v eno lažno natančno številko
  pod organizacijskim pritiskom:** izgubi poštenost, ki jo je večsignalni
  pristop zgrajen zagotoviti.
- **Raba podatkov o uspešnosti za tekmovalno razvrščanje posameznikov:**
  poškoduje poštenost podatkov in sodelovanje ekipe.

## Model zrelosti

- **Raven 1, Začetek:** Uspešnost je pomešana z dejavnostjo ali obsegom izložkov
  in merjena z eno nepreverjeno številko.
- **Raven 2, Razvoj:** Nekaj signalov kakovosti se upošteva ob izložkih, ni pa
  doslednega večsignalnega pristopa in pripisovanje posameznikom se še
  neformalno dogaja.
- **Raven 3, Standardizacija:** Uspešnost se po vsej organizaciji dosledno meri
  na ravni ekipe z več stekajočimi se signali, vključno s kakovostjo.
- **Raven 4, Upravljanje:** Nesoglasje med signali se dejavno preiskuje;
  platformne in omogočitvene ekipe imajo primerno posredne mere uspešnosti,
  prilagojene dejanskemu delu.
- **Raven 5, Orkestracija:** Podatki o uspešnosti neposredno informirajo
  odločitve o virih in naložbah, organizacija pa lahko pokaže konkretne
  prerazporeditve, ki jih je omogočil večsignalni pogled in jih enoštevilčni ne
  bi opazil.

## Ideje za razpravo

1. Katero eno številko trenutno uporabljamo kot nadomestek uspešnosti, ki jo bi morali upokojiti v prid stekajočemu se naboru?
2. Smo kdaj izid pripisali napačni ekipi ali osebi, ker je bilo pripisovanje nejasno?
3. Kako trenutno merimo uspešnost platformne ali omogočitvene ekipe?
4. Kako bi bilo videti, če bi se naslednje četrtletje naši stekajoči signali med seboj ne strinjali?
5. Kje je razvrščanje po točkah zgodb ali številu dostav napačno usmerilo našo naložbeno pozornost?

## Ključne ugotovitve

- Uspešnost meri, ali je delo dalo **dober izid**, ne, koliko gibanja je bilo;
  ne zamenjujte je z dejavnostjo (tema 3.4).
- Uporabljajte **več stekajočih se signalov**, nikoli ene številke, in bodite
  sumničavi do lažne natančnosti.
- Merite na **ravni ekipe ali sistema**; pripisovanje izidov posamezniku je
  navadno nezanesljivo in škodi sodelovanju.
- **Kakovost je del uspešnosti**, ne ločena, nepovezana skrb.
- Platformnim in omogočitvenim ekipam dajte **primerno posredne** mere
  uspešnosti namesto vsiljevanja neprimerne neposredne metrike izida.

## Viri in nadaljnje branje

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (merjenje uspešnosti na podlagi izidov).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (platformne in
  omogočitvene strukture ekip in merjenje njihovega prispevka).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (tveganja lažno natančnih metrik uspešnosti).
