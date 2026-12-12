# 1.4 Upravljanje in lastništvo metrik

## Pregled in motivacija

Metrika brez lastnika je spor, ki čaka, da izbruhne. Dve ekipi »aktivne
uporabnike« izračunata različno in sestanek porabita za usklajevanje številk
namesto za upravljanje trenda; ploščica na nadzorni plošči, ki je nihče ne
vzdržuje, mesece tiho zastareva, preden kdo opazi; metriko, zgrajeno za diagnozo
ene ekipe, prevzame druga za namen, ki ga izvirna definicija nikoli ni
predvidela. Nič od tega ni merilna težava v statističnem smislu. Je težava
upravljanja in rešljiva je z isto disciplino, ki jo organizacije že uporabljajo
pri kodi: izrecno lastništvo, dokumentiran [vir resnice](https://en.wikipedia.org/wiki/Single_source_of_truth) in postopek pregleda.

Upravljanje ni birokracija sama sebi v namen. Zaradi njega program metrik
preživi stik z organizacijskim obsegom. Ena ekipa lahko definicije metrik drži
v nečiji glavi in odmike popravlja z dnevnim pogovorom. Organizacija z
desetinami ekip, ki metrike proizvajajo in porabljajo, tega ne more. Brez
upravljanja se definicije tiho odmikajo, metrike se množijo, ne da bi jih kdo
obrezoval, in ko vodstvo opazi, da se dve poročili ne ujemata, je strošek
njunega usklajevanja že večkrat plačan z zapravljenimi sestanki in načetim
zaupanjem.

Pri velikih podjetjih in javni upravi ima upravljanje dodatno težo, ker metrike
vse bolj napajajo odločitve z resničnimi posledicami, razporejanje proračuna,
javno poročanje o uspešnosti, pogodbe z dobavitelji, ki preživijo vsakega
posameznika, ki je zgradil izvirno ploščo. Listina metrik, ki preživi menjavo
kadra in jo lahko vsak nov član ekipe prebere in razume, je tisto, zaradi česar
številke organizacije čez pet let pomenijo isto kot danes.

## Ključna načela

- **Vsaka metrika ima natanko enega lastnika.** Skupno lastništvo ni
  lastništvo; ko so definicije v lasti vseh, jih ne vzdržuje nihče.
- **Metrika ima en vir resnice.** Dva sistema, ki isto metriko računata
  različno, sta odpoved upravljanja, ki čaka, da pride na plan.
- **Upravljanje je zapisano, ne plemensko znanje.** Listina metrik, ki živi le
  v spominu nekoga, ne preživi njegovega odhoda.
- **Upokojitev je enako pomembna kot sprejem.** Zdrav program metrik obrezuje
  enako premišljeno, kot raste.
- **Upravljanje se ravna po posledicah, ne po številu metrik.** Metrika, ki
  napaja javno poročilo, potrebuje strožje upravljanje kot tista, s katero ena
  ekipa razhroščuje svoj sprint.

## Priporočila

### Za vsak nabor metrik, ki prestopi mejo ekipe, napišite listino metrik

**Listina metrik** je kratek, živ dokument, ki navaja namen nabora, izrecne
necilje (sem sodi razlikovanje med diagnostično in ocenjevalno rabo iz teme
1.1), lastnika in vir resnice vsake metrike ter ritem pregledov. Naj ostane na
eni strani. Datoteka [metrics-charter-example.md](../examples/metrics-charter-example.md) v spremljevalnem
repozitoriju te knjige pokaže obliko. Tako kratko listino ljudje preberejo;
listine, ki se razleze v politični dokument, ne.

### Vsaki metriki dodelite poimenovanega lastnika, ne ekipe

»Lastnik te metrike je platformna ekipa« razprši odgovornost, dokler je nihče
dejansko ne vzdržuje. Imenujte osebo ali konkretno, odgovorno vlogo. Ta lastnik
skrbi, da definicija ostane točna in instrumentacija zdrava, ter odgovarja na
vprašanje »zakaj je ta številka videti narobe«, ko neizogibno pride. Lastništvo
lahko in mora krožiti, ko ljudje menjajo vloge, a listina naj vedno imenuje
trenutnega lastnika in polja nikoli ne pusti praznega.

### Vzpostavite en vir resnice na metriko in prepovejte vzporedno računanje

Ko dva sistema enako imenovano metriko računata različno, na primer »aktivni
uporabniki« ene ekipe štejejo prijave, druge pa klice API, nastalo neskladje na
usklajevalnih sestankih stane veliko več, kot bi stal vnaprejšnji dogovor o
enem viru resnice. V listini imenujte avtoritativni sistem vsake metrike in
vsak drug izračun iste metrike obravnavajte kot napako za odpravo ali kot
drugače imenovano metriko za preimenovanje.

### V ritem upravljanja vgradite pregled za upokojevanje

Program metrik, ki metrike le dodaja, kopiči razraščanje nadzornih plošč, na
podlagi katerega nihče ne more ukrepati (tema 1.1). Na vsakem pregledu
upravljanja poleg predlogov novih metrik vprašajte, katere obstoječe v zadnjih
dveh ciklih niso informirale nobene odločitve in so kandidatke za upokojitev.
Upokojitev ni neuspeh; je ista disciplina, ki jo zdrava kodna zbirka uporablja
pri mrtvi kodi.

### Strogost upravljanja prilagodite posledicam, ne obsegu

Vsaka metrika ne potrebuje istega postopka. Metrika, ki jo ena ekipa izumi za
razhroščevanje svojega sprinta, ne potrebuje skoraj nič upravljanja, razen da
ekipa ve, kaj pomeni. Metrika, ki napaja vodstveno preglednico, javno poročilo
o uspešnosti ali plačilo posameznika, potrebuje dokumentirano definicijo,
poimenovanega lastnika, revizijsko sled in potrditev pred zagonom. Težo
postopka uskladite s posledicami napačne metrike, ne s številom metrik.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez formalnega upravljanja | Hitro, malo režije za male ekipe | Definicije se odmikajo; lastništvo se razprši; plošče se nenadzorovano razraščajo |
| Lahka listina na nabor metrik | Poceni, berljiva, raste z organizacijo | Zahteva disciplino za ažurnost; pod pritiskom rokov jo lahko preskočijo |
| Težek osrednji odbor za upravljanje metrik | Močna doslednost, močna revizijska sled | Počasno odobravanje novih metrik; lahko postane ozko grlo, ki ga ekipe obidejo |
| Upravljanje po posledicah | Trud ustreza dejanskemu tveganju | Zahteva presojo za pravilno razvrstitev posledic; izigrati ga je mogoče s podcenjevanjem vložkov |

Osrednja napetost je **doslednost proti hitrosti**. Težko osrednje upravljanje
daje zaupanja vredne in dosledne metrike, a ekipo upočasni prav takrat, ko želi
nekaj hitro instrumentirati za odgovor na nujno vprašanje. Napetost razrešite s
prilagajanjem teže posledicam: ekipe naj za lastno diagnozo instrumentirajo
prosto, polno disciplino listine, lastništva in potrditve pa zahtevajte šele, ko
metrika prestopi mejo ekipe ali napaja ocenjevalno ali javno rabo.

## Vprašanja za razpravo z ekipo

1. **Ali ima vsaka metrika, ki prestopi mejo ekipe, poimenovanega lastnika in
   ali bi se ta danes prepoznal kot odgovornega?** »Lastnica je platformna
   ekipa« ni odgovor; konkretna oseba ali vloga je. Preglejte metrike med
   ekipami in preverite, ali imenovani lastnik, če sploh obstaja, ve, da to
   odgovornost nosi.

2. **Kje trenutno enako imenovano metriko računamo na dva načina in koliko časa
   smo porabili za usklajevanje?** To je ena najdražjih in najpogostejših
   odpovedi upravljanja v velikih organizacijah in z dokumentiranim enim virom
   resnice jo je mogoče povsem preprečiti. Prinesite resničen primer, če ga
   imate, in izsledite njegov strošek.

3. **Kdaj smo nazadnje upokojili metriko in kaj je sprožilo odločitev?**
   Organizacija, ki zna opisati le, kako metrike dodaja, nikoli pa, kako jih
   odstrani, kopiči dolg nadzornih plošč. Če se ne spomnite nobene upokojitve,
   je ta odsotnost sama odgovor na vprašanje.

4. **Ali je naš postopek upravljanja sorazmeren s posledicami ali gre vsaka
   metrika skozi enako težak pregled ne glede na vložke?** Pretežko upravljanje
   ekipne metrike z nizkimi vložki upočasni delo brez varnostne koristi;
   prelahko upravljanje metrike, ki napaja javno poročilo ali odločitev o
   plačilu, je resnično tveganje. Metrike zarišite po posledicah in pošteno
   primerjajte težo postopka.

5. **Kaj se zgodi z lastništvom metrike, ko človek, ki jo je zgradil, zamenja
   vlogo ali odide?** Listina, ki obstaja le v glavi enega človeka, izgine z
   njim. Preizkusite to z izbiro metrike in vprašanjem, ali bi novinec zgolj iz
   pisne dokumentacije razumel njeno definicijo, vir resnice in namen.

6. **Kako bi vedeli, da se je definicija metrike tiho spremenila?** Sprememba
   načina izračuna brez spremembe imena ali zapisa v zgodovini je skoraj
   nevidna, dokler kdo ne primerja starih in novih podatkov in najde
   nepojasnjen prelom. Pogovorite se, ali vaše metrike danes sploh imajo
   dnevnik sprememb.

## Pogled po sektorjih

**Startup.** Formalno upravljanje je za petčlansko ekipo, kjer vsi že vedo, kaj
pomeni vsaka številka, navadno pretirano. Ena disciplina, ki jo je kljub temu
vredno sprejeti zgodaj, je pisno imenovati enega lastnika na metriko, ker stane
skoraj nič in prepreči zmedo, ko se pridružijo prvi novinci in začnejo
spraševati, kaj številka pomeni.

**Malo podjetje.** Upravljanje tu večinoma pomeni izbrati eno orodje kot vir
resnice za vsako metriko in se ga držati, namesto da bi se preglednice in
vgrajena plošča platforme tiho razhajale. Listino napišite kot en skupni
dokument, četudi neformalen, da lahko nov zaposleni izve pomen številke brez
spraševanja naokoli.

**Veliko podjetje.** Tu si upravljanje zasluži kruh. Poenotite definicije med
poslovnimi enotami, zahtevajte listino za vse, kar napaja vodstveno
preglednico, in pregled za upokojevanje vgradite v ponavljajoč se ritem
upravljanja, ker razraščanje plošč v tem obsegu hitro postane drago, tako po
stroških vzdrževanja kot po izgubi verodostojnosti, ko dva oddelka za isto
stvar poročata nasprotujoče si številke.

**Javna uprava.** Upravljanje ima tu pogosto pravno ali revizijsko razsežnost:
objavljene mere uspešnosti morda morajo izpolniti zakonske zahteve poročanja,
sprememba definicije pa ima lahko resnične politične posledice. Metodologijo
javno dokumentirajte, definicije zamrznite med poročevalskimi obdobji, razen če
je sprememba sama javno utemeljena, in neodvisno revizijo definicije metrike, ne
le trenutne vrednosti, obravnavajte kot stalno prakso upravljanja.

## Primeri

**Veliko podjetje.** Mednarodno programsko podjetje je med integracijo po
prevzemu odkrilo, da sta njegovi največji poslovni enoti »pogostost uvajanja«
opredeljevali različno: ena je štela vsak potisk v pripravljalno okolje, druga
le produkcijske izdaje. Vodstvo je več kot leto dni primerjalo dostavno
uspešnost enot s številkami, ki sploh niso bile primerljive. Rešitev je bil
odbor za upravljanje metrik za celotno podjetje, ki je objavil enoten slovar
definicij (odseva ga tema 9.2 te knjige), od vsake ekipe zahteval potrditev
skladnosti in v enem četrtletju upokojil dvoumne lokalne definicije.

**Javna uprava.** Državni statistični urad, odgovoren za objavo plošče o
uspešnosti digitalnih storitev, je ugotovil, da je sprememba izračuna »rešeno v
okviru dogovorjene ravni storitve«, ki jo je inženirska ekipa tiho uvedla ob
popravljanju tega, kar je imela za napako, premaknila naslovno številko o
skladnosti za več odstotnih točk brez javne dokumentacije. Urad je za vsako
definicijo, ki napaja javno poročilo, uvedel formalni postopek nadzora
sprememb: predlagane spremembe zahtevajo dokumentirano utemeljitev, primerjavo
prej in pozneje, objavljeno ob spremembi, in potrditev poimenovanega
odgovornega uradnika, s čimer je zaprl vrzel, skozi katero je prejšnja
sprememba šla neopazno.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos upravljanja je preprečen strošek usklajevanja. Vsaka ura sestanka, na
katerem se dve ekipi prepirata, čigava številka je pravilna, je ura, ki bi jo
disciplinirano upravljanje, en vir resnice in poimenovan lastnik povsem
preprečilo. V velikem podjetju se ta strošek kopiči čez desetine ekip in lahko
požre res velik delež pozornosti vodstva za težavo, ki bi ji enostranska listina
na nabor metrik ubežala.

Skupni stroški lastništva lahke prakse upravljanja, listine, poimenovanega
lastnika, občasnega pregleda, so skromni in večinoma začetni. Druga možnost,
odkritje leto po začetku velike pobude, da številke, ki jim je vodstvo zaupalo,
nikoli niso bile primerljive, stane dramatično več, tako po zapravljeni analizi
kot po škodi verodostojnosti ob naknadnem popravljanju javnega ali notranjega
zapisa.

## Protivzorci in pasti

- **Ekipno lastništvo namesto lastništva poimenovane osebe:** razprši
  odgovornost, dokler definicije nihče ne vzdržuje.
- **Vzporedno računanje iste imensko enake metrike:** zagotavlja prej ali slej
  neskladje in drago usklajevanje.
- **Listina, ki obstaja le v nečiji glavi:** izgine, ko ta zamenja vlogo.
- **Program metrik, ki le dodaja in nikoli ne upokoji:** ustvarja razraščanje
  plošč, na podlagi katerega nihče ne more ukrepati.
- **Enaka teža upravljanja ne glede na posledice:** upočasni delo z nizkimi
  vložki in premalo varuje javne ali s plačilom povezane metrike.
- **Tihe spremembe definicij:** pomen metrike se premakne brez dnevnika,
  zgodovinske primerjave pa tiho postanejo neveljavne.

## Model zrelosti

- **Raven 1, Začetek:** Metrike nimajo formalnih lastnikov; definicije živijo v
  spominu posameznikov in se med ekipami tiho odmikajo.
- **Raven 2, Razvoj:** Nekatere ekipe za lastne metrike pišejo neformalno
  dokumentacijo, ni pa skupne oblike listine ali doslednosti med ekipami.
- **Raven 3, Standardizacija:** Vsaka metrika, ki prestopi mejo ekipe, ima
  dokumentirano listino, poimenovanega lastnika in en dogovorjen vir resnice, kar
  se uveljavlja po vsej organizaciji.
- **Raven 4, Upravljanje:** Ponavljajoč se ritem pregleduje metrike glede
  nadaljnje koristnosti, upokojuje tiste, ki si mesta ne zaslužijo več, in
  spremlja spremembe definicij z vidno zgodovino.
- **Raven 5, Orkestracija:** Upravljanje je sorazmerno s posledicami, kjer je
  mogoče avtomatizirano (katalog metrik, ki označi nedokumentirane ali
  brezlastniške), organizacija pa lahko na zahtevo dokaže celoten izvor vsake
  objavljene številke.

## Ideje za razpravo

1. Bi novinec zgolj iz dokumentacije izvedel, kaj naše tri najpomembnejše metrike res pomenijo?
2. Katere naše metrike dva sistema trenutno računata različno?
3. Kdaj smo nazadnje upokojili metriko in kako smo se odločili?
4. Je naš postopek upravljanja strožji tam, kjer so posledice največje, ali je enoten?
5. Kdo je po imenu lastnik najbolj posledične javne metrike naše organizacije?

## Ključne ugotovitve

- Vsaka metrika potrebuje **enega poimenovanega lastnika**, ne ekipe, in **en
  vir resnice**, ne vzporednega računanja.
- Za vsak nabor metrik, ki prestopi mejo ekipe, napišite kratko, živo **listino
  metrik** z namenom, necilji, lastništvom in ritmom pregledov.
- **Upokojevanje** je enako pomembna disciplina upravljanja kot sprejemanje;
  obrezujte premišljeno.
- Strogost upravljanja prilagodite **posledicam**, ne številu metrik: težji
  postopek za javne, ocenjevalne ali s plačilom povezane metrike.
- Definicija metrike se lahko tiho odmakne; spremembe sledite z vidno
  zgodovino, da zaupanje v številko preživi menjavo kadra.

## Viri in nadaljnje branje

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data
  Governance Program*, by John Ladley (strukture upravljanja, uporabne za
  programe metrik).
- *Measuring and Managing Performance in Organizations*, by Robert D. Austin
  (organizacijske disfunkcije okoli lastništva in rabe metrik).
- *Key Performance Indicators*, by David Parmenter (lastništvo metrik,
  disciplina definicij in ritem pregledov).
- Smernice ameriškega urada za odgovornost vlade (GAO) o merjenju uspešnosti in
  zakon GPRA Modernization Act: upravljanje metrik in nadzor sprememb v javnem
  sektorju.
