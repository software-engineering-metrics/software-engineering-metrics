# 8.1 Zasnova nadzorne plošče inženirskih metrik

## Pregled in motivacija

Vsaka metrika, ki jo knjiga obravnava, mora nazadnje živeti nekje, kjer jo pravi
ljudje dejansko gledajo, slabo zasnovana [nadzorna
plošča](https://en.wikipedia.org/wiki/Dashboard_(business)) pa lahko izniči skrbno delo vseh prejšnjih tem: poštene,
dobro upravljane metrike z varovali, predstavljene nepošteno, natrpano ali
napačnemu občinstvu, ustvarijo natanko zmedo in nezaupanje, ki jih je knjiga
skušala preprečiti. Ta tema govori o posebni veščini zasnove plošč: izbiri,
komu kaj pokazati, poštenem prikazu in zgradbi celotnega izdelka, da ga ljudje
res uporabljajo za odločitve, namesto da ga prezrejo ali, še huje, napačno
berejo.

Osrednja disciplina, ki jo ta tema priporoča, je zasnova po občinstvu. Plošča
za dnevni stoječi sestanek posamezne inženirske ekipe potrebuje druge metrike,
drugo zrnatost in drugo vizualno gostoto kot plošča za četrtletni pregled
vodstva, enotna plošča za vse, ki skuša služiti obema, pa navadno ne služi
dobro nobenemu. Ta tema zasnovo plošč obravnava kot pravo oblikovalsko
disciplino, ne le poročevalsko naknadno misel, z opiranjem na načela statistične
poštenosti iz teme 1.6 ves čas: vsaka izbira vizualizacije bralcu pomaga ali
ga ovira pri pravilnem sklepu iz podatkov.

Za velike ekipe je zasnova plošč kraj, kjer številna varovala posamičnih metrik
te knjige preživijo v prakso ali se izgubijo. Velika podjetja z desetinami
plošč ekip potrebujejo doslednost brez togosti, skupne standarde, ki še
dopuščajo izpolnitev posebnih potreb vsakega občinstva; javne organizacije,
katerih plošče lahko čaka javni nadzor ali so podlaga nadzornega poročanja,
morajo poštene standarde prikaza iz te teme uporabljati posebej strogo, ker
zavajajoč graf, ki ga odkrije zunanji recenzent, škoduje verodostojnosti daleč
onkraj konkretne metrike.

## Ključna načela

- **Zasnujte za konkretno občinstvo in odločitev, ne za celovito pokritost.**
  Plošča, ki skuša služiti vsem, navadno dobro ne služi nikomur.
- **Vsaka izbira vizualizacije pomaga ali dejavno zavaja.** Statistično
  poštenost iz teme 1.6 uporabite strogo: pravi trend, poštene osi, vidna
  negotovost.
- **Manj, dobro izbranih metrik premaga celovito pokritost.** Tekoče načelo
  knjige od teme 1.1 naprej velja neposredno tudi za zasnovo plošč.
- **Plošča potrebuje lastnika in ritem pregleda,** natanko kot vsaka druga
  upravljana metrika (tema 1.4), sicer propade v nevzdrževan, nezaupanja vreden
  izdelek.
- **Varovalni pari sodijo na isti pogled.** Spodbujene metrike nikoli ne ločite
  od njenega varovala na različne plošče ali različne razdelke.

## Priporočila

### Zasnujte ločene plošče za ločena občinstva in odločitve

Zgradite ločene, namenske poglede namesto ene plošče za vsako občinstvo:
operativno ploščo na ravni ekipe (dnevni ali tedenski ritem, zrnate metrike
dostave in kakovosti za lastno rabo ekipe), ploščo za vodstvo (mesečni ali
četrtletni ritem, obtežena z izidi po temi 7.4, manj metrik, več konteksta) in,
kjer je pomembno, zunanjo ploščo (za stranke, nadzorne organe ali javnost,
skrbno upravljano po strogosti, sorazmerni posledicam, iz teme 1.4). Vsaka
služi drugi odločitvi in naj bo zasnovana posebej za to odločitev, ne kot
filtriran pogled enotne glavne plošče.

### Poštene standarde vizualizacije uporabljajte dosledno

Načela statistične poštenosti iz teme 1.6 obravnavajte kot trde zahteve zasnove,
ne neobvezno loščenje: os vrednosti začnite pri ničli, razen če je navedena,
vidna izjema dokumentirana, pokažite trend skozi čas namesto enega posnetka, za
asimetrične podatke uporabljajte mediane in percentile namesto povprečij in
označite kontekst (uvajanja, incidente, organizacijske spremembe), da bralec
loči pravi premik od šuma. Izogibajte se konkretnim manipulacijam grafov, ki jih
je tema 1.6 izrecno imenovala: dvojnim osem, ki nakazujejo lažno korelacijo,
izbranim datumskim razponom in 3-D učinkom, ki popačijo razmerja.

### Metrike nikoli ne ločujte od njenega parnega varovala po različnih pogledih

Po načelu parjenja z varovali iz teme 1.2 kot trdem pravilu zasnove plošč:
pogostost uvajanja in stopnja neuspešnih sprememb (tema 2.10) sodita na isti
pogled, vedno vidni skupaj, nikoli razdeljeni med ploščo »hitrosti« in ločeno
ploščo »kakovosti«, ki ju različna občinstva lahko gledajo osamljeno. To ni
drobna preferenca postavitve; ločitev metrike od varovala na različne plošče
ponovno ustvari natanko tveganje izpostavljenosti spodbudam, pred katerim tema
1.2 svari, tudi če sta obe številki nekje tehnično spremljani.

### Vsaki plošči dodelite imenovanega lastnika in ritem pregleda

Disciplino upravljanja iz teme 1.4 uporabite neposredno na samem izdelku
plošče, ne le na posameznih metrikah: imenujte lastnika, odgovornega za
trajno točnost in pomembnost plošče, in določite ritem pregleda, ob katerem se
metrike dodajajo, upokojijo ali premislijo. Plošča brez lastnika propada natanko
kot metrika brez lastnika (tema 1.4) in nabira zastarele ploščice, ki jih nihče
nima pooblastila ali odgovornosti obrezati.

### Vgradite izrecno, vidno izjavo, čemu plošča ni namenjena

Po razlikovanju med diagnostičnim in ocenjevalnim iz teme 1.1 na vsaki plošči,
katere metrike bi bilo mogoče zlorabiti za ocenjevanje posameznikov, neposredno
in vidno navedite, čemu plošča ni namenjena: »te metrike opisujejo zdravje ekipe
in sistema; v ocenah uspešnosti posameznikov se ne uporabljajo«. Ta izrecna
izjava, zlasti na ploščah s podatki o dejavnosti (tema 3.4) ali o dežurnem
bremenu (tema 6.3), je drobna oblikovalska izbira z nesorazmerno velikim učinkom
pri preprečevanju ocenjevalnega drsenja, pred katerim knjiga svari ves čas.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Ena celovita plošča za vsa občinstva | Preprosto zgraditi in vzdrževati en izdelek | Nobenemu občinstvu ne služi dobro; za ene preobsežna, za druge premalo |
| Plošče po občinstvih | Vsaka dobro služi svoji odločitvi | Več izdelkov za gradnjo, vzdrževanje in usklajenost |
| Celovita pokritost metrik na vsakem pogledu | Nič ne manjka | Utrujenost od plošč; zakoplje metrike, ki za odločitev tega občinstva res štejejo |
| Minimalna, po odločitvah izbrana metrika na ploščo | Osredotočena, uporabna, lažje ji zaupati | Zahteva namerno kuriranje in tvega izpustiti kaj pomembnega |

Osrednja napetost je **celovitost proti osredotočenosti**, temeljna napetost
teme 1.1, posebej uporabljena na zasnovi plošč. Celovita plošča se zdi varnejša,
nič ni izpuščeno, a svojemu dejanskemu občinstvu navadno služi slabše kot
osredotočena, zgrajena okoli odločitev, ki jih to občinstvo sprejema. Napetost
razrešite z gradnjo več namenskih plošč namesto ene celovite ob sprejetju
skromnega dodatnega stroška vzdrževanja več osredotočenih izdelkov v zameno za
to, da je vsak svojemu občinstvu res koristen.

## Vprašanja za razpravo z ekipo

1. **Ali naša trenutna plošča skuša služiti več občinstvom hkrati in če da, komu
   v resnici dobro služi?** Preglejte obstoječo ploščo in prepoznajte dejansko
   primarno občinstvo v primerjavi z nameravanim; neskladje je pogosto in vredno
   neposrednega poimenovanja.

2. **Ali katera od plošč spodbujeno metriko loči od parnega varovala na različne
   poglede?** Trenutne plošče posebej revidirajte glede tega vzorca, za začetek
   vsako metriko DORA iz dela 2 in njene pare.

3. **Bi vizualizacije naše plošče prestale poštene standarde prikaza iz teme
   1.6: osi od nič, trend namesto posnetka, mediane namesto povprečij za
   asimetrične podatke?** Trenutne dejanske grafe neposredno preglejte po tem
   seznamu.

4. **Ali ima vsaka plošča imenovanega lastnika in ritem pregleda ali nekatere
   preprosto obstajajo brez odgovornega za točnost in pomembnost?** Če kateri
   manjka imenovani lastnik, vrzel zaprite takoj, ker plošča brez lastnika
   propada natanko kot metrika brez lastnika.

5. **Ali katera plošča, katere metrike bi bilo mogoče zlorabiti za ocenjevanje
   posameznikov, izrecno navaja, čemu ni namenjena?** Posebej preverite vsako
   ploščo s podatki o dejavnosti ali dežurnem bremenu glede te izjave.

6. **Če bi plošče danes zasnovali znova, občinstvo za občinstvom, iz odločitve,
   ki jo mora vsako sprejeti, kako drugačen bi bil rezultat od obstoječega?** Ta
   miselni poskus pogosto razkrije, koliko zgradbe plošč se je nabralo po
   inerciji namesto po namerni zasnovi.

## Pogled po sektorjih

**Startup.** Ena sama preprosta plošča je v tem obsegu navadno primerna, ker sta
cela ekipa in vodstvo pogosto ista majhna skupina ljudi, ki sprejema v veliki
meri iste odločitve. Tudi v majhnem obsegu se osredotočite na poštene standarde
prikaza in izrecno izjavo o neocenjevanju, ker je take navade veliko lažje
vzpostaviti zgodaj kot uvajati nazaj.

**Malo podjetje.** Večina gotovih orodij ponuja razumne privzete plošče; glavna
disciplina je obrezati jih na peščico metrik, ki za vaše podjetje res
informirajo pravo odločitev, namesto prikaza vsake metrike, ki jo orodje
privzeto izračuna.

**Veliko podjetje.** Osrednji izziv tu je doslednost brez togosti: desetine
plošč ekip potrebujejo dovolj skupnega standarda (poštena pravila prikaza,
parjenje z varovali, disciplina lastništva), da so zaupanja vredne in
primerljive, a hkrati dovolj prostora, da posebne operativne potrebe vsake ekipe
oblikujejo njen pogled. Vlagajte v skupen standard zasnove plošč, uveljavljen z
upravljanjem (tema 1.4), namesto toge enotne predloge ali povsem
neurejenih, neskladnih lokalnih plošč.

**Javna uprava.** Plošče za zunanji ali nadzorni pregled potrebujejo posebno
strogost poštenega prikaza in izrecno dokumentacijo upravljanja, ker zavajajoč
graf, ki ga odkrije zunanji recenzent, škoduje verodostojnosti institucije daleč
onkraj konkretne metrike. Najvišji standard priporočil te teme uporabite posebej
na vsaki zunanji plošči.

## Primeri

**Veliko podjetje.** Logistično-tehnološko podjetje je leta vzdrževalo enotno
ploščo »zdravja inženiringa«, ki so jo gledale tako posamezne inženirske ekipe
kot vodstvo, z več kot štiridesetimi ploščicami od števil commitov
posameznikov do četrtletnih poslovnih izidov. Nobenemu občinstvu ni bila res
koristna: inženirji so ploščice poslovnih izidov prezrli kot nepomembne za
dnevno delo, vodstvo pa so preplavile zrnate metrike dostave brez konteksta za
razlago. Razdelitev na osredotočeno šestploščično operativno ploščo ekipe in
ločeno osemploščično ploščo vodstva, obe po parjenju z varovali in poštenih
standardih te teme, je dala merljivo večjo vključenost, in, ključno, vodstvo je
prvič lahko pojasnilo, kaj številke pomenijo, ko ga je o tem vprašalo lastno
vodstvo.

**Javna uprava.** Javno plošča digitalnih storitev državne vlade je bila javno
kritizirana zaradi grafa s »povprečnim« časom obdelave na prirezani osi y, ki je
vizualno pretiraval skromno izboljšanje, kršitev poštenih standardov prikaza iz
teme 1.6, ki jo je ujel in o njej poročal zunanji tehnološki novinar.
Prenovljena plošča agencije, zgrajena izrecno po standardih te teme, z osmi od
nič, mediano namesto povprečja za desno asimetrične podatke o času obdelave in
jasno označenim kontekstom vsake opazne spremembe, je bila v nadaljnjem članku
posebej pohvaljena kot vzor preglednega prikaza javnih podatkov in je
neposredno popravila verodostojnost, ki jo je prejšnji zavajajoči graf
poškodoval.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos namerno, po občinstvih in pošteno zasnovanih plošč sta prava raba in
pravo zaupanje: zgornji logistični primer kaže neposredni strošek slabo
zasnovane enotne plošče, nizko vključenost obeh nameravanih občinstev, in
neposredno korist prenove, merljivo večjo vključenost, ko je vsako občinstvo
dobilo pogled, zares zgrajen za njegove odločitve.

Skupni stroški lastništva so trud zasnove in vzdrževanja več namenskih plošč
namesto enega celovitega izdelka ter tekoča disciplina upravljanja (imenovano
lastništvo, ritem pregleda), ki jo ta tema priporoča. Ta strošek je skromen v
primerjavi s tveganjem plošče, ki je nihče ne uporablja, ali, še huje, ki
občinstvo dejavno zavaja in škoduje verodostojnosti, kar konkretno kaže primer
javne uprave.

## Protivzorci in pasti

- **Ena sama plošča za vsako občinstvo:** navadno ne služi dobro nikomur.
- **Ločitev spodbujene metrike od varovala na različne poglede:** ponovno ustvari
  tveganje izpostavljenosti spodbudam, pred katerim svari tema 1.2.
- **Nepoštene izbire vizualizacije:** prirezane osi, izbrani datumski razponi in
  dvojne osi vse zavajajo bralce, včasih z resničnimi posledicami za ugled.
- **Brez imenovanega lastnika ali ritma pregleda za ploščo samo:** izdelek
  propada natanko kot metrika brez lastnika.
- **Brez izrecne izjave, čemu plošča ni namenjena:** vabi ocenjevalno drsenje,
  pred katerim knjiga svari ves čas.
- **Celovita pokritost s ploščicami pred osredotočenim kuriranjem po
  odločitvah:** ustvari utrujenost od plošč in zakoplje, kar res šteje.

## Model zrelosti

- **Raven 1, Začetek:** Ena neurejena plošča, če sploh, slabo služi vsem
  občinstvom brez poštenega standarda prikaza ali parjenja z varovali.
- **Raven 2, Razvoj:** Nekaj pogledov po občinstvih obstaja, a standardi prikaza
  so nedosledni in lastništvo nejasno.
- **Raven 3, Standardizacija:** Po vsej organizaciji so vzpostavljene plošče po
  občinstvih z doslednimi, poštenimi standardi prikaza in parjenjem z varovali,
  vsaka z imenovanim lastnikom.
- **Raven 4, Upravljanje:** Plošče se pregledujejo v rednem ritmu z izrecnimi
  izjavami o neocenjevanju, kjer je pomembno, zastarele ploščice pa se dejavno
  obrezujejo.
- **Raven 5, Orkestracija:** Praksa zasnove plošč je zaupanja vredna, dobro
  upravljana zmogljivost, organizacija pa lahko pokaže konkretne primere, ko so
  poštene, dobro zasnovane plošče popravile ali zgradile zaupanje deležnikov.

## Ideje za razpravo

1. Kdo je dejansko primarno občinstvo trenutne plošče v primerjavi z nameravanim?
2. Ali katera naša plošča loči metriko od njenega varovala?
3. Bi trenutni grafi prestali revizijo poštenega prikaza?
4. Ali ima vsaka plošča jasno imenovanega, odgovornega lastnika?
5. Kako bi bila videti prenova plošč od začetka, z občinstvom na prvem mestu?

## Ključne ugotovitve

- Zasnujte **plošče po občinstvih** za konkretne odločitve, ne enega celovitega
  izdelka, ki skuša služiti vsem.
- **Poštene standarde vizualizacije** (tema 1.6) uporabljajte kot trde zahteve:
  osi od nič, trend namesto posnetka, mediane namesto povprečij za asimetrične
  podatke.
- **Spodbujene metrike nikoli ne ločujte od varovala** na različnih pogledih;
  varovalne pare držite na isti plošči.
- Vsaki plošči dodelite **imenovanega lastnika in ritem pregleda,** natanko kot
  tema 1.4 zahteva za vsako upravljano metriko.
- Izrecno navedite, **čemu plošča ni namenjena,** zlasti kjer bi bilo podatke o
  dejavnosti ali operativnem bremenu mogoče zlorabiti za ocenjevanje
  posameznikov.

## Viri in nadaljnje branje

- *The Visual Display of Quantitative Information*, by Edward R. Tufte
  (temeljno delo o poštenem, neoporečnem prikazu podatkov).
- *Storytelling with Data*, by Cole Nussbaumer Knaflic (praktična zasnova plošč
  in grafov za poslovna občinstva).
- *Information Dashboard Design*, by Stephen Few (oblikovalska načela plošč za
  učinkovito, pošteno sporočanje).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (disciplina parjenja metrik, ki jo ta tema
  neposredno uporablja pri postavitvi plošč).
