# 3.7 Ankete o izkušnji razvijalcev in metrike DevEx

## Pregled in motivacija

Ta tema sklene del 3 s praktično mehaniko, zaradi katere so samoporočani podatki
vseh prejšnjih tem zaupanja vredni: kako zasnovati anketo o izkušnji
razvijalcev (DevEx), ki da pravi signal namesto tekmovanja v priljubljenosti, in
kako anketne podatke združiti z objektivno instrumentacijo v nabor metrik, na
katerem organizacija dejansko lahko ukrepa. Vsaka tema tega dela se opira na neko
obliko samoporočanja, zadovoljstvo in dobro počutje (tema 3.2) najbolj
neposredno, a tudi uspešnosti, komunikaciji in toku koristi dobro zasnovana
anketa, slabo zasnovana pa spodkoplje vrednost vseh hkrati.

**Izkušnja razvijalcev (DevEx)** je širši, novejši okvir, ki je nastal okoli iste
osrednje ideje, ki jo je formaliziral SPACE: dejanska, vsakdanja izkušnja
inženirjev pri opravljanju dela, trenje, orodja, kognitivna obremenitev, povratne
zanke, je sama merljiva in izboljšljiva stvar, ne le mehka kulturna skrb.
Raziskave DevEx, zlasti okvir, ki so ga predlagali Abi Noda, Margaret-Anne Storey,
Nicole Forsgren in Michaela Greiler, to izkušnjo urejajo okoli treh razsežnosti:
povratnih zank, kognitivne obremenitve in stanja toka, ki se tesno preslikajo na
razsežnosti SPACE, ki jih je ta del že poglobljeno obravnaval, in jih razširijo.

Za velike ekipe je razlika med anketo, ki da zaupanja vreden signal, in tisto,
ki da šum ali, še huje, dejavno zavajajoče podatke, povsem v podrobnostih
zasnove, ki jih ta tema obravnava: ubeseditev vprašanj, izbira odgovorne
lestvice, vzorčenje in ritem ter kako se rezultati sporočajo nazaj
anketirancem. Velika podjetja in javne organizacije, ki te ankete izvajajo v
velikem obsegu, po tisočih inženirjih, si napake ne morejo privoščiti, ker
pomanjkljiv instrument v takem obsegu daje samozavestno napačne sklepe, ki
oblikujejo resnične odločitve o virih.

## Ključna načela

- **Zaupanja vrednost podatkov določa kakovost zasnove ankete veliko bolj kot
  dolžina ali prefinjenost.** Kratka, dobro zasnovana anketa vedno premaga dolgo,
  slabo zasnovano.
- **Stopnja odziva je sama signal,** ne le metrika zbiranja podatkov; padajoča
  stopnja pogosto nakazuje erozijo zaupanja v postopek.
- **Anketne podatke, kjer je mogoče, združite z objektivno instrumentacijo,** po
  načelu instrumentacije iz teme 1.5; anketo uporabljajte prav za tisto, česar
  objektivni podatki ne zajamejo.
- **Zaprite zanko z anketiranci.** Anketa, ki nikoli vidno ne vodi do
  spremembe, ljudi nauči, da je ne jemljejo resno.
- **DevEx in SPACE sta dopolnjujoča okvira iste skrbi,** ne tekmeca, med katerima
  bi izbirali.

## Priporočila

### Vprašanja zasnujte jasno in se izogibajte sugestivnim ali dvocevnim formulacijam

Pišite anketna vprašanja, ki sprašujejo o natanko eni stvari, v preprostem
jeziku, brez predpostavke v samem vprašanju. »Kako zadovoljni ste z našimi
orodji in dokumentacijo?« je dvocevno vprašanje, ki dva morda zelo različna
odgovora zlije v en zmeden. Razdelite ga na dve vprašanji. Izogibajte se
sugestivnim formulacijam, kot je »koliko je naša nedavna naložba v orodja
izboljšala vašo izkušnjo?«, ki predpostavlja, da je izboljšanje nastalo, namesto
da nevtralno vpraša, ali je.

### Uporabljajte dosledne odgovorne lestvice in nova vprašanja pred širokim zagonom preizkusite

Poenotite odgovorno lestvico (pet- ali sedemstopenjska [Likertova](https://en.wikipedia.org/wiki/Likert_scale)
lestvica je običajna in dobro raziskana) po vsem instrumentu, da so odgovori
primerljivi med vprašanji in skozi čas. Vsako novo vprašanje preizkusite z majhno
skupino, preden ga razširite po organizaciji, da ujamete dvoumne formulacije ali
nepričakovane razlage, preden pokvarijo cel nabor podatkov.

### Stopnjo odziva obravnavajte kot samostojen diagnostičen signal

Spremljajte stopnjo odziva skozi zaporedne cikle in padajočo obravnavajte kot
opozorilo, vredno neposredne preiskave, podobno signalu zaupanja iz teme 3.2.
Padajoč odziv pogosto nakazuje utrujenost od anket, erozijo zaupanja, da
rezultati vodijo do ukrepov, ali rastoč sum, da anonimnost ni resnično zaščitena,
kar vse zasluži neposredno preiskavo namesto odpisa kot nevšečnosti.

### Anketne podatke združite z objektivno instrumentacijo DevEx

Subjektivne odgovore parite z objektivnimi signali, kjer obstajajo: časom
gradnje, časom testnega nabora, časom postavitve lokalnega razvojnega okolja in
podatki o toku in prekinitvah iz teme 3.6. Odgovor »naša gradnja je prepočasna«
postane veliko uporabnejši v paru z izmerjenim trendom časa gradnje, kombinacija
pa ujame primere, ko se zaznava in resničnost razhajata v katerokoli smer, kar je
vredno preiskave samo po sebi.

### Zaprite zanko: objavite rezultate in viden nadaljnji ukrep

Po vsakem ciklu objavite pošten povzetek rezultatov, vključno s tistimi, ki jih
vodstvo morda ne bi poudarjalo, in se javno zavežite vsaj enemu konkretnemu
ukrepu v odziv. Anketa brez vidnega nadaljevanja anketirance nauči, da njihov
iskren vložek ne šteje, kar v vsakem naslednjem ciklu poslabša stopnjo odziva in
iskrenost. Ta disciplina zapiranja zanke je pogosto največji posamezni
dejavnik tega, ali program anket DevEx ostane koristen več let ali počasi propade
v odkljukavanje.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Dolga, celovita anketa | Bogati, podrobni podatki o veliko temah | Nižji odziv, več utrujenosti, več prostora za slabo zasnovana vprašanja |
| Kratka, osredotočena anketa | Višji odziv, lažja dobra zasnova | Manj pokritosti; lahko spregleda nastajajočo težavo zunaj fokusa |
| Samo anketni podatki | Neposredno zajamejo subjektivno izkušnjo | Ranljivi za pristranskost in nepreverljivi z objektivno resničnostjo |
| Anketa skupaj z objektivno instrumentacijo | Ujame razhajanje zaznave in resničnosti, uporabnejša | Zahteva več dela z integracijo podatkov |

Osrednja napetost je **pokritost proti kakovosti odgovorov**. Daljša, celovitejša
anketa zajame več, a zmanjša odziv in poveča tveganje, da se slabo zasnovana
vprašanja izmuznejo; kratka, osredotočena dobi kakovostnejše odgovore, a tvega,
da kaj pomembnega zunaj obsega spregleda. Napetost razrešite tako, da jedrno,
ponavljajočo se anketo ohranite kratko in dobro preizkušeno, za posebne teme, ki
potrebujejo podrobnejše raziskovanje, pa uporabljajte občasne, jasno označene
poglobljene ankete namesto poskusa pokriti vse v vsakem ciklu.

## Vprašanja za razpravo z ekipo

1. **Smo kdaj novo anketno vprašanje preizkusili z majhno skupino pred širokim
   zagonom ali nova vprašanja gredo naravnost v celo anketo?** Preskok preizkusa
   je pogost način, da dvoumna ali dvocevna vprašanja pokvarijo cel nabor,
   preden kdo opazi nejasnost.

2. **Kaj se je zgodilo s stopnjo odziva v zadnjih nekaj ciklih in ali smo padec,
   če je bil, preiskali?** Ta trend obravnavajte kot pravi signal za razpravo, ne
   le nevšečnost pri zbiranju.

3. **Ali anketne podatke združujemo s kakšno objektivno instrumentacijo ali
   subjektivna zaznava v poročanju stoji povsem sama?** Poiščite vsaj eno
   mesto, kjer bi parjenje anketnega vprašanja z objektivnim podatkom, časom
   gradnje, pogostostjo uvajanja, rezultat naredilo uporabnejši.

4. **Kateri konkretni ukrep smo sprejeli kot neposreden, viden rezultat zadnjega
   cikla in ali smo ga sporočili anketirancem?** Če je pošten odgovor »nič
   vidnega«, ta vrzel verjetno že razjeda zaupanje v instrument, ne glede na to,
   ali se to že vidi v odzivu.

5. **Ali je katero od trenutnih vprašanj sugestivno ali dvocevno in ali bi to
   opazili?** Dejanska vprašanja kot skupinsko vajo preglejte po tem preizkusu.

6. **Kako se naši podatki ankete DevEx ali SPACE primerjajo z objektivnimi
   signali, ko se zdi, da se ne strinjajo, in kaj to nesoglasje pove?** Primer,
   ko se zaznava in objektivni podatki razhajata, je diagnostično pogosto
   vrednejši kot ujemanje, ker je vrzel sama informativna.

## Pogled po sektorjih

**Startup.** Preprost, zelo kratek utrip, včasih le eno ali dve vprašanji,
neformalno in pogosto, v tem obsegu navadno zadošča, strogost zasnove
instrumenta pa šteje manj, ko ustanovitelj še lahko redno neposredno govori
skoraj z vsemi.

**Malo podjetje.** Brezplačno ali poceni anketno orodje s kratkim prirejenim
naborom vprašanj, četrtletno, zajame večino vrednosti brez namenskega znanja o
zasnovi anket. Disciplini zapiranja zanke dajte prednost pred prefinjenostjo;
celo majhna ekipa koristi od vidnega ukrepanja po tem, kar kratka anketa
razkrije.

**Veliko podjetje.** Kakovost zasnove ankete v velikem obsegu šteje zelo veliko,
ker pomanjkljivo vprašanje ali prelomljeno jamstvo anonimnosti hkrati pokvari
podatke tisočev anketirancev, nastali samozavestno napačni sklepi pa lahko
napačno usmerijo pomembne odločitve o virih. Vlagajte v pravo strokovno znanje o
zasnovi anket ali sodelujte z uveljavljeno platformo za merjenje DevEx namesto
gradnje priložnostnega instrumenta interno.

**Javna uprava.** Stopnja odziva in zaupanje sta posebej krhka v organizacijah,
kjer je osebje morda že previdno glede notranje rabe podatkov. Prav zato v
pregledna jamstva anonimnosti in viden nadaljnji ukrep vlagajte pretirano, da
zgradite zaupanje, ki v okolju, kjer je skepsa glede rabe podatkov morda že višja
kot v tipičnem zasebnem sektorju, omogoči pošten odziv.

## Primeri

**Veliko podjetje.** Prva anketa DevEx programskega podjetja je vsebovala
vprašanje, naj inženirji ocenijo »zadovoljstvo z orodji in postopki«, dvocevno
vprašanje, ki je zlilo dve zelo različni skrbi. Ko je združena ocena izpadla
povprečna, vodstvo ni moglo povedati, ali so težava orodja, postopki ali oboje,
in prvi sanacijski napori so dve četrtletji ciljali napačno področje. Razdelitev
vprašanja v naslednji različici je pokazala, da je ocena orodij v resnici močna,
ocena postopkov pa slaba, in naložbo preusmerila v poenostavitev okornega
postopka odobritve izdaj, kar je v enem četrtletju dalo merljivo izboljšanje
zadovoljstva, za razliko od prejšnjega, v orodja usmerjenega napora z malo
učinka.

**Javna uprava.** Prva anketa DevEx državne digitalne agencije je imela odziv pod
30 %, notranji pregled pa je ugotovil, da je osebje široko verjelo, in kot se je
pokazalo, upravičeno, da vodje posameznikov vidijo, kdo je in kdo ni odgovoril,
čeprav naj bi bili združeni rezultati anonimni. Agencija je prešla na res
neodvisno platformo tretje strani s preverjeno anonimnostjo, spremembo izrecno in
večkrat sporočila in objavila jasen povzetek rezultatov prejšnjega cikla s tremi
konkretnimi ukrepi v odziv. Odziv je v dveh ciklih zrasel na več kot 70 %,
vodstvo agencije pa je za obnovitev zaupanja v instrument izrecno pripisalo
zasluge kombinaciji prave anonimnosti in vidnih nadaljnjih ukrepov.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos dobro zasnovanega programa anket DevEx so zaupanja vredni, uporabni
podatki o razsežnosti, izkušnji razvijalcev, ki sicer ostane nevidna, dokler se
ne pokaže kot odhodi ali upočasnitev dostave. Zgornji primer programskega
podjetja kaže strošek napačne zasnove: dve četrtletji napačno usmerjene
sanacije, ker je eno slabo ubesedeno vprašanje zlilo dve ločeni skrbi.

Skupni stroški lastništva zajemajo anketna orodja, disciplino zasnove in
preizkušanja, ki jo ta tema priporoča, in tekočo zavezo k zapiranju zanke z
vidnim nadaljnjim ukrepom v vsakem ciklu. Ta zaveza bolj kot katerikoli strošek
orodij določa, ali program anket ostane koristen leta ali propade v
odkljukavanje, ki sčasoma daje vse manj zaupanja vredne podatke.

## Protivzorci in pasti

- **Dvocevna ali sugestivna vprašanja:** zlijejo ločene skrbi ali pristransko
  usmerijo odgovore in brez preizkusa pogosto ostanejo neopažena.
- **Preskok preizkusa novih vprašanj:** dopušča, da dvoumna ubeseditev pokvari
  podatke v polnem obsegu.
- **Prezrtje padajoče stopnje odziva:** spregleda pomemben signal zaupanja.
- **Nikoli zaprta zanka z vidnim nadaljnjim ukrepom:** anketirance nauči, da
  iskren vložek ne šteje, in poslabša kakovost prihodnjih podatkov.
- **Obravnavanje anketnih podatkov kot zadostnih brez objektivne potrditve:**
  spregleda primere, ko se zaznava in resničnost razhajata v katerokoli smer.
- **Šibka ali nepreverljiva jamstva anonimnosti:** najhitrejši način za zlom
  stopnje odziva in iskrenosti.

## Model zrelosti

- **Raven 1, Začetek:** Anketna vprašanja so priložnostna in nepreizkušena,
  stopnja odziva se ne spremlja kot signal, rezultati pa redko vodijo do vidnega
  ukrepa.
- **Raven 2, Razvoj:** Nekaj discipline zasnove anket obstaja, preizkušanje pa je
  nedosledno in zanka z anketiranci ni zanesljivo zaprta.
- **Raven 3, Standardizacija:** Vprašanja se pred zagonom preizkusijo, stopnja
  odziva se spremlja in ob padcu preiskuje, rezultati pa se dosledno objavljajo z
  vsaj enim konkretnim nadaljnjim ukrepom.
- **Raven 4, Upravljanje:** Anketni podatki se sistematično združujejo z
  objektivno instrumentacijo, razhajanje med njima pa se dejavno preiskuje kot
  diagnostični signal.
- **Raven 5, Orkestracija:** Organizacija ima zrel, zaupanja vreden večletni
  program anket z dosledno visokimi odzivi, dokazljivim vidnim ukrepom iz vsakega
  cikla in zgodovino ujetja in popravljanja slabo zasnovanih vprašanj, preden
  pokvarijo podatke.

## Ideje za razpravo

1. Je katero trenutno vprašanje v instrumentu kdaj zmedlo ali zavedlo anketiranca?
2. Kateri je bil zadnji konkretni ukrep, sprejet neposredno na podlagi anketnih podatkov?
3. Kako bi vedeli, da je bilo jamstvo anonimnosti prelomljeno, četudi po nesreči?
4. Kje se naši anketni podatki ujemajo ali ne ujemajo z objektivno instrumentacijo in kaj to pove?
5. Kaj bi bilo potrebno, da bi podvojili trenutno stopnjo odziva?

## Ključne ugotovitve

- **Kakovost zasnove** ankete, jasna, enopomenska, nepristranska vprašanja,
  šteje več kot dolžina ali prefinjenost.
- **Stopnja odziva je sama signal**; padec preiščite namesto odpisa kot
  nevšečnosti.
- **Anketne podatke združite z objektivno instrumentacijo**, da ujamete
  razhajanje zaznave in resničnosti.
- **Zaprite zanko**: v vsakem ciklu objavite rezultate in viden ukrep, sicer bo
  zaupanje v instrument propadlo.
- **DevEx in SPACE se dopolnjujeta**, nista tekmeca, saj sta okvira iste skrbi za
  izkušnjo razvijalcev.

## Viri in nadaljnje branje

- Noda, Abi, Margaret-Anne Storey, Nicole Forsgren, and Michaela Greiler,
  "DevEx: What Actually Drives Productivity," *ACM Queue* (2023): okvir DevEx s
  povratnimi zankami, kognitivno obremenitvijo in stanjem toka.
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Ask Your Developer: How to Harness the Power of Software Developers and
  Win in the 21st Century*, by Jeff Lawson (organizacijska naložba v izkušnjo
  razvijalcev).
- *Designing and Conducting Survey Research: A Comprehensive Guide*, by
  Louis M. Rea and Richard A. Parker (splošna metodologija zasnove anket,
  uporabna za instrumente DevEx).
