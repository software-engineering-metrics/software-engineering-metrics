# 3.4 Metrike dejavnosti in njihove meje

## Pregled in motivacija

**Dejavnost**, A v SPACE (tema 3.1), šteje obseg inženirskega dela, opazljivega iz
sistemske telemetrije: commite, odprte pull requeste, spremenjene vrstice kode,
komentarje pregledov. Je razsežnost SPACE, ki jo je najlažje meriti, ker vsak od
teh dogodkov orodja, ki jih ekipe uporabljajo vsak dan, že samodejno beležijo, in
prav ta lahkost merjenja naredi to razsežnost najnevarnejšo za pretirano
obtežitev. Dejavnost je resničen, legitimen signal ob previdni rabi. Kot
samostojen nadomestek produktivnosti je najbolj izigravana in najbolj zavajajoča
družina metrik v vsej zgodovini merjenja [programskega inženirstva](https://en.wikipedia.org/wiki/Software_engineering).

Bistvo težave je, da dejavnost meri gibanje, ne vrednosti. Število commitov ne
razlikuje med commitom, ki je težko težavo rešil elegantno, in commitom, ki je eno
smiselno spremembo razbil na pet za videz večje produktivnosti (izigravanje z
nadomestkom iz teme 1.2, uporabljeno neposredno na tej družini). Spremenjene
vrstice kode nagrajujejo gostobesednost nad veliko dragocenejšo veščino brisanja
nepotrebne kode. Inženir, ki ves dan globoko in neprekinjeno razmišlja, preden
napiše deset elegantnih, dobro testiranih vrstic, je po teh metrikah videti manj
»dejaven« kot nekdo, ki vsakih dvajset minut odda plitve, nepregledane
spremembe, čeprav prvi zelo pogosto ustvarja veliko več resnične vrednosti.

Za velike ekipe je skušnjava, da metrike dejavnosti uporabijo za ocenjevanje
posameznikov, stalna in dobro dokumentirana, ker je dejavnost lahko pripisati
konkretni osebi in samodejno izračunati, za razliko od težjih, poštenejših
signalov drugih razsežnosti SPACE. Ta tema obstaja prav zato, da to skušnjavo
poimenuje in ekipam da jezik in dokaze za upiranje, ker je, ko organizacija
začne inženirje individualno razvrščati po številu commitov ali vrsticah kode,
škoda sodelovanju, kakovosti kode in morali dobro dokumentirana in težko
popravljiva.

## Ključna načela

- **Dejavnost meri gibanje, ne vrednosti.** Je legitimen kontekstni signal,
  nikoli samostojen nadomestek produktivnosti.
- **To je zgodovinsko najbolj zlorabljena družina metrik v merjenju
  programskega inženirstva.** To zgodovino obravnavajte kot opozorilo, ne
  naključje.
- **Individualno razvrščanje po dejavnosti je skoraj vedno škodljivo.** Škodi
  sodelovanju, nagrajuje vidno nesmiselno delo in skoraj takoj vabi k
  izigravanju.
- **Podatki o dejavnosti so najkoristnejši združeni, kot kontekst drugih
  razsežnosti,** ne kot neodvisen signal o katerikoli osebi ali ekipi.
- **Globoko, dragoceno delo je na plošči dejavnosti pogosto videti tiho.** Družina
  metrik je strukturno pristranska proti prav tisti vrsti razmišljanja, ki daje
  najboljše inženirske izide.

## Priporočila

### Posameznikov nikoli ne razvrščajte ali ocenjujte po surovih številih dejavnosti

To je najtrše in najpomembnejše pravilo te teme. Število commitov, vrstic kode in
pull requestov se nikoli ne sme pojaviti v oceni uspešnosti posameznika,
primerjalni lestvici ali kateremkoli kontekstu, kjer je od številke odvisna plača,
položaj ali ugled inženirja. To neposredno sledi načelu izpostavljenosti
spodbudam iz teme 1.2: v trenutku, ko dejavnost postane individualna metrika s
spodbudo, izigravanje sledi skoraj takoj in nastalo vedenje, napihovanje
commitov, trivialno razbijanje sprememb, izogibanje globokemu, neuglednemu delu z
malo vidnimi dogodki, organizaciji dejavno škodi.

### Podatke o dejavnosti uporabljajte združene, kot kontekst, ne kot sodbo

Podatki o dejavnosti postanejo res koristni, ko so združeni na ravni ekipe in
brani ob drugih razsežnostih SPACE: oster padec commitov ekipe, ki sovpada z
rastjo zadovoljstva, lahko nakazuje, da je ekipa končno imela prostor za globoko
razmišljanje in odplačevanje tehničnega dolga, pozitiven vzorec, ne negativen.
Sam zase je isti padec videti zaskrbljujoč. Kontekst drugih razsežnosti naredi
podatke o dejavnosti razložljive namesto zavajajoče.

### Signale dejavnosti, bližje kakovosti, imejte raje kot surov obseg

Kjer so podatki o dejavnosti sploh koristni, imejte raje signale, prilagojene
kakovosti, kot surova števila: velikost pull requesta glede na globino pregleda
(tema 2.9) ali razmerje med novo in odstranjeno kodo, ki lahko pokaže, ali ekipa
kopiči zapletenost ali dejavno poenostavlja. Ti prilagojeni signali so še vedno
podatki razsežnosti dejavnosti, a se upirajo najbolj grobemu izigravanju, ki ga
vabijo surova števila.

### Posebej pazite na vzorec izigravanja z nadomestkom v podatkih o dejavnosti

Najpogostejši način izigravanja metrik dejavnosti je natanko vzorec nadomestka iz
teme 1.2: razbijanje res smiselnega dela na veliko majhnih, trivialnih dogodkov
za napihnjenje števila. Če pogostost commitov ali pull requestov raste, medtem ko
zapletenost ali velikost sprememb ostro pada, preiščite, preden priznate pravo
izboljšanje produktivnosti, z isto diagnostično disciplino, ki jo tema 2.10
priporoča za pogostost uvajanja.

### Izrecno poimenujte in odvračajte od gledališča dejavnosti

**Gledališče dejavnosti** je delo, opravljeno, zavestno ali ne, predvsem zato,
ker je vidno in preštevno, ne ker je dragoceno: pogosti majhni commiti,
opazna pozna nočna dejavnost ali vidna zaposlenost v skupnih kanalih. Če ta
vzorec ekipi izrecno poimenujete in ste pregledni, da vodstvo surove dejavnosti
ne uporablja za sojenje prispevka, odstranite velik del spodbude, da se sploh
pojavi.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Individualno razvrščanje po dejavnosti | Preprosto, lahko izračunljivo, deluje neposredno uporabno | Skoraj takoj izigrano; škodi sodelovanju in morali; meri napačno stvar |
| Sploh brez merjenja dejavnosti | Popolnoma se izogne tveganju zlorabe | Izgubi res koristen kontekstni signal za vzorce na ravni ekipe |
| Združena dejavnost ekipe, brana v kontekstu | Da koristen kontekst brez individualnega tveganja | Zahteva disciplino razlage ob drugih razsežnostih, ne osamljeno |
| Signali dejavnosti, prilagojeni kakovosti | Upirajo se najbolj grobemu izigravanju surovih števil | Zahtevnejši za izračun in razlago kot preprosto štetje |

Osrednja napetost je **koristnost proti tveganju zlorabe**. Podatki o dejavnosti,
previdno brani združeni in v kontekstu, so res koristni za odkrivanje vzorcev,
kot je nevzdržen tempo ali ekipa, ki si tiho najde prostor za tehnični dolg. Isti
podatki kot individualna točkovnica so skoraj dosledno škodljivi. Napetost
razrešite ne z izogibanjem podatkom, temveč s trdim organizacijskim pravilom
proti individualni rabi, ob dopuščanju in celo spodbujanju premišljene,
kontekstualizirane rabe na ravni ekipe.

## Vprašanja za razpravo z ekipo

1. **Ali je bil kdo v organizaciji kdaj, formalno ali neformalno, ocenjen po
   surovem številu dejavnosti, kot so commiti ali vrstice kode?** Vprašajte
   neposredno in bodite pripravljeni na neprijeten, a potreben odgovor; ta
   zloraba se pogosto zgodi tiho, z mimobežno pripombo vodje, ne da bi kdaj
   postala uradna politika.

2. **Kako bi bilo gledališče dejavnosti videti konkretno v naši ekipi in ali smo
   videli njegove znake?** Poimenovanje konkretne, verjetne oblike tega vzorca v
   lastni ekipi ga naredi veliko lažje prepoznavnega, če se začne.

3. **Ko se naši podatki o dejavnosti na ravni ekipe premaknejo, jih razlagamo ob
   drugih razsežnostih SPACE ali osamljeno?** Osamljen padec dejavnosti je videti
   zaskrbljujoč; isti padec ob izboljšanju zadovoljstva ali uspešnosti je lahko
   videti res pozitiven vzorec. Dejansko prakso pregledov preverite glede te
   razlike.

4. **Smo kdaj videli rast pogostosti commitov ali pull requestov ob krčenju
   povprečne velikosti sprememb, kar nakazuje trivialno razbijanje namesto
   pravega dobička produktivnosti?** Potegnite prave podatke in preverite prav ta
   vzorec izigravanja z nadomestkom.

5. **Kako trenutno govorimo o tem, »kdo prispeva največ« v ekipi, in ali se ta
   pogovor tudi brez formalne metrike tiho naslanja na podatke o dejavnosti?**
   Neformalna, nemerjena pristranskost v prid vidni zaposlenosti lahko oblikuje
   zaznavo in nagrade tudi brez izrecne politike; to iskreno spravite na plan.

6. **Kako je v naši ekipi videti res dragoceno, a tiho delo, globoko
   razmišljanje, skrbno načrtovanje, mentorstvo, in kako zagotovimo, da je
   priznano, čeprav ustvari malo vidnih podatkov o dejavnosti?** To je pozitivno
   dopolnilo prejšnjih vprašanj: poimenovanje dobrega tihega dela ga pomaga
   zaščititi pred spregledom v prid glasnejšemu, preštevnejšemu.

## Pogled po sektorjih

**Startup.** Pri majhni, tesno sodelujoči ekipi so podatki o dejavnosti navadno
vidni brez plošče, tveganje individualnega razvrščanja, pred katerim tema svari,
pa je manjše preprosto zato, ker vsi vedo, na čem dela kdo drug. Tveganje je
nasprotno: ustanovitelj, ki nezavedno daje prednost vidno »zaposlenemu« vedenju
pri zgodnjih odločitvah o zaposlovanju ali deležih.

**Malo podjetje.** Podatke o dejavnosti iz obstoječih orodij lahko mimogrede
pogledate za splošen občutek pretočnosti, a se uprite neposredni primerjavi
posameznikov; resnična vrednost majhne ekipe je pogosto zbrana pri nekaj ljudeh,
ki opravljajo tiho, visokovzvodno delo, ki bi ga pogled po številu commitov
sistematično podcenil.

**Veliko podjetje.** Tu je skušnjava individualnega razvrščanja najmočnejša in
najškodljivejša, ker so podatki o dejavnosti najlažji signal za postopek ocen, ki
zajema tisoče inženirjev, pritisk po *nekem* preštevnem vhodu pa je resničen.
Postavite izrecno, sporočeno, uveljavljano politiko proti individualnemu
razvrščanju po dejavnosti in občasno revidirajte prakse ocen, da potrdite, da se
politiko res upošteva v praksi, ne le razglaša.

**Javna uprava.** Metrike dejavnosti je mikavno navesti v javnem poročilu kot
dokaz produktivnosti (»letos deset tisoč commitov«), a tak naslov je skoraj brez
pomena in lahko vabi prav napačno preverjanje, ko poznavalski recenzent opozori,
da surova dejavnost ne pove nič o izidih. Namesto tega poročajte podatke o izidih
in uspešnosti (tema 3.3) in se v zunanji komunikaciji izogibajte številom
dejavnosti.

## Primeri

**Veliko podjetje.** Inženirsko vodstvo programskega podjetja je brez formalne
politike začelo v razpravah o napredovanju neformalno navajati podatke o
pogostosti commitov posameznikov. Notranji pregled, ki ga je sprožil nepovezan
projekt analize odhodov, je ugotovil, da imajo inženirji na najzapletenejših in
najdragocenejših sistemih podjetja, ki zahtevajo dolga obdobja skrbnega
načrtovanja pred kakršnokoli kodo, sistematično manj commitov kot inženirji na
preprostejših, bolj postopoma razvijanih sistemih, in so bili zato v razpravah o
napredovanju tiho oškodovani. Vodstvo je izdalo izrecno, sporočeno politiko, ki
prepoveduje sklice na števila dejavnosti v razpravah o uspešnosti in
napredovanju, in dokaze za napredovanje premaknilo k večsignalnemu pristopu k
uspešnosti iz teme 3.3.

**Javna uprava.** Agencija za digitalne storitve je pod pritiskom, da pokaže
produktivnost zakonodajnemu nadzornemu odboru, sprva predlagala poročanje
skupnih commitov in napisanih vrstic kode v inženirskem programu kot dokaz
dostavljene vrednosti. Notranji tehnični svetovalec je nasprotoval in pravilno
opozoril, da tak okvir vabi prav napačno preverjanje, ker bi tehnično pismen član
odbora zlahka poudaril, da surov obseg kode ne pove, ali je koda delovala ali
štela. Popravljeno poročilo je namesto tega uporabilo metrike izidov (tema 5.3):
manj napak, ki jih sporočijo državljani, in več uspešno dokončanih samopostrežnih
postopkov, kar je pri vprašanjih odbora zdržalo veliko bolje kot številke
dejavnosti.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos pravilne rabe metrik dejavnosti, kontekstualno namesto kot individualne
točkovnice, je preprečena škoda: organizacije, ki inženirje individualno
razvrščajo po dejavnosti, zanesljivo doživijo izigravanje, manj sodelovanja
(inženirji ščitijo lasten viden izložek namesto pomoči sodelavcu) in sistematično
pristranskost proti globokemu, visokovzvodnemu delu, ki pogosto ustvarja največ
vrednosti ob najmanj vidni dejavnosti. Odpravljanje te škode, ko se enkrat ukorenini
v kulturo ocen, je res težko in počasno.

Skupni strošek izogibanja tej pasti je večinoma organizacijska disciplina:
izrecna, dosledno uveljavljana politika proti individualnemu razvrščanju po
dejavnosti in zaveza k vlaganju v težje, poštenejše merjenje uspešnosti iz teme
3.3. Ta disciplina stane manj kot napačne odločitve o napredovanju, poškodovano
sodelovanje in izigravanje, ki jih individualne metrike dejavnosti sčasoma
zanesljivo povzročijo.

## Protivzorci in pasti

- **Individualno razvrščanje po commitih ali vrsticah kode:** najškodljivejša in
  zgodovinsko najpogostejša zloraba v tej knjigi.
- **Gledališče dejavnosti:** delo predvsem za vidnost namesto vrednosti, povsem
  predvidljiv odziv na ocenjevanje po dejavnosti.
- **Razlaga padca dejavnosti ekipe osamljeno, brez preverjanja drugih
  razsežnosti SPACE:** res pozitiven vzorec lahko zamenja za skrb vzbujajočega.
- **Navajanje surovih števil dejavnosti v zunanji ali vodstveni komunikaciji:**
  vabi prav napačno preverjanje in o vrednosti pove malo.
- **Sistematično podcenjevanje globokega, skrbnega dela z malo vidnimi
  dogodki:** strukturna pristranskost, vgrajena v vso to družino metrik.
- **Neformalna, z nobeno politiko urejena pristranskost po dejavnosti v razprave
  o napredovanju ali ocenah:** škodljiva tudi brez uradne metrike za njo.

## Model zrelosti

- **Raven 1, Začetek:** Metrike dejavnosti se formalno ali neformalno uporabljajo
  za ocenjevanje ali razvrščanje posameznikov brez zavedanja tveganja.
- **Raven 2, Razvoj:** Nekaj zavedanja tveganja obstaja, a nobena izrecna
  politika ne preprečuje, da podatki o dejavnosti neformalno vplivajo na ocene
  ali napredovanja.
- **Raven 3, Standardizacija:** Izrecna, sporočena politika za vso organizacijo
  prepoveduje individualno razvrščanje po dejavnosti, podatki o dejavnosti pa se
  uporabljajo le združeni na ravni ekipe.
- **Raven 4, Upravljanje:** Prakse ocen uspešnosti in napredovanj se občasno
  revidirajo, da se potrdi upoštevanje politike v praksi, signali dejavnosti,
  prilagojeni kakovosti, pa nadomestijo surova števila, kjer se sploh
  uporabljajo.
- **Raven 5, Orkestracija:** Organizacija je kulturo ocenjevanja dokazljivo
  premaknila od metrik dejavnosti k večsignalnemu pristopu k uspešnosti iz teme
  3.3, z vidnim izboljšanjem sodelovanja in manj izigravanja kot dokazom.

## Ideje za razpravo

1. Se je kdo tukaj kdaj počutil ocenjenega, četudi neformalno, po tem, kako »zaposlena« je bila videti njegova dejavnost?
2. Kako bi bilo gledališče dejavnosti videti konkretno v naši ekipi?
3. Imamo izrecno, zapisano politiko proti individualnemu razvrščanju po dejavnosti in ali se res upošteva?
4. Katero tiho, dragoceno delo v ekipi trenutno ustvari najmanj vidnih podatkov o dejavnosti?
5. Kako bi preoblikovali dokaze za ocene uspešnosti, da bi števila dejavnosti povsem odstranili?

## Ključne ugotovitve

- Dejavnost meri **gibanje, ne vrednosti**; je zgodovinsko najbolj zlorabljena
  družina metrik v programskem inženirstvu.
- **Posameznikov nikoli ne razvrščajte ali ocenjujte** po surovih številih
  dejavnosti; to je najtrše in najpomembnejše pravilo te teme.
- Podatke o dejavnosti uporabljajte **združene, kot kontekst** drugih razsežnosti
  SPACE, nikoli kot samostojno sodbo.
- Pazite na **gledališče dejavnosti** in **vzorec izigravanja z nadomestkom**
  (tema 1.2) znotraj te družine.
- Globoko, dragoceno delo pogosto ustvari **najmanj vidnih podatkov o
  dejavnosti**; zaščitite ga pred sistematičnim podcenjevanjem.

## Viri in nadaljnje branje

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas
  Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer
  Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, by Tom DeMarco and Timothy
  Lister (argument proti merjenju inženirjev po vidni zaposlenosti).
- *Deep Work: Rules for Focused Success in a Distracted World*, by Cal
  Newport (vrednost tihega, neprekinjenega dela, ki ga metrike dejavnosti
  sistematično premalo štejejo).
- *The Tyranny of Metrics*, by Jerry Z. Muller (fiksacija na metrike in njeni
  stroški, neposredno uporabno pri ocenjevanju po dejavnosti).
