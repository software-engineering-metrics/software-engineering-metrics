# 1.2 Goodhartov zakon in psihologija metrik

## Pregled in motivacija

[Goodhartov zakon](https://en.wikipedia.org/wiki/Goodhart%27s_law), imenovan po
ekonomistu Charlesu Goodhartu, se navadno glasi: ko mera postane cilj, preneha
biti dobra mera. Goodhartovo izvirno opažanje iz leta 1975 je zadevalo denarno
politiko, vendar ekipe programske opreme v resnici potrebujejo poznejšo
ubeseditev antropologinje Marilyn Strathern, in na tem stavku stoji vsa ta
knjiga. Vsaka metrika v vsaki poznejši temi, pogostost uvajanja, pokritost s
testi, ocene zadovoljstva, nosi to tveganje in vsako priporočilo v knjigi je v
neki obliki strategija za njegovo obvladovanje.

Mehanizem ni skrivnosten. Ljudje se odzivajo na spodbude in metrika, pripeta na
nagrado, pregled ali ugled, je spodbuda, ne glede na to, ali jo je kdo tako
zamislil. Ko ekipa ve, da se spremlja »pogostost uvajanja«, najcenejši način,
kako številko premakniti, ni vedno predvideni: eno smiselno spremembo razbijete
na pet trivialnih uvedb in številka zraste, ne da bi se karkoli resničnega
izboljšalo. To ni zgodba o slabih ljudeh. Navadni, dobronamerni inženirji se na
slabo zasnovane spodbude odzovejo natanko tako, ker vedenje pod pritiskom
oblikuje spodbuda, ne namen za njo.

V velikih organizacijah so vložki višji, ker razdalja med avtorjem metrike in
človekom, čigar vedenje oblikuje, raste z obsegom. Vodja ekipe, ki zgradi
metriko za svojo osemčlansko ekipo, lahko izigravanje opazi neposredno in hitro
popravi smer. Metrika, uvedena v šeststočlanskem oddelku ali objavljena v
vladnem poročilu o uspešnosti, ki ga bere zakonodajalec, potuje skozi plasti
ljudi, ki avtorja nikoli niso srečali in imajo vse razloge, da črko metrike
obravnavajo kot cilj. Popačenje se z razdaljo kopiči in prav zato knjiga svoje
težišče postavlja v to temo, ne v poznejšo.

## Ključna načela

- **Predpostavljajte, da bo vsaka metrika s spodbudo izigrana.** Proti temu
  načrtujte od prve različice, ne šele po odkritju popačenja.
- **Izigravanje je racionalno, ne zlonamerno.** Ljudje se smiselno odzivajo na
  spodbudo, ki ste jo zgradili; obtoževanje ničesar ne popravi.
- **Razdalja od lastnika metrike povečuje tveganje popačenja.** Dlje ko številka
  potuje od človeka, ki razume njen namen, bolj postane črka pravila namesto
  njenega duha.
- **Razmerja in razponi se izigravanju upirajo bolje kot surova števila.** Surovo
  število nagrajuje obseg; dobro izbrano razmerje nagrajuje vedenje, ki ga v
  resnici želite.
- **Varovalo pri metriki s spodbudo ni izbirno.** Vsaka metrika, na katero
  pripnete nagrado, potrebuje parno protimetriko, ki se ne sme poslabšati.

## Priporočila

### Vsako metriko razvrstite po izpostavljenosti spodbudam

Preden metriko kjerkoli vidno objavite, neposredno vprašajte: ali je od premika
te številke v določeno smer odvisna čigava nagrada, ocena, ugled ali proračun?
Če da, je to metrika s spodbudo in pred zagonom potrebuje varovalo (spodaj). Če
ne, je diagnostična metrika (tema 1.1) z manjšim tveganjem izigravanja, čeprav
nikoli ničelnim, ker ljudje številko lahko oblikujejo že zgolj zato, ker
pričakujejo, da jih bodo po njej nekoč sodili, tudi če danes ni formalne
spodbude.

### Razmerja, stopnje in kohorte imejte raje kot surova števila

Surovo število, kot je »zaprte naloge«, se da izigrati z več nečesa
malovrednega. Razmerje, kot je »odstotek nalog, rešenih ob prvem stiku«,
nagrajuje vedenje namesto obsega. **Kohorta**, skupina s skupno izhodiščno
točko, kot so vse uvedbe v določenem tednu, prepreči, da bi se slab nedavni
trend skril v laskavem dolgoročnem povprečju. Kjer izbirate med številom in
stopnjo, ki zajemata isto vedenje, izberite stopnjo.

### Vsako metriko s spodbudo parite z varovalom

**Varovalna metrika** je parna protimetrika, ki se ne sme poslabšati, medtem ko
se glavna izboljšuje. Pogostost uvajanja se pari s stopnjo neuspešnih sprememb;
lead time s stopnjo ubežnih napak; čas obravnave ekipe za podporo z
zadovoljstvom strank. Varovalo naredi poceni izigravanje vidno drago: ekipo, ki
številko s spodbudo izboljša s poslabšanjem varovala, ujame par, ne sreča.
Varovalo načrtujte hkrati z glavno metriko, nikoli kot naknadno misel, ko je
izigravanje že odkrito.

### Pazite na štiri klasične vzorce izigravanja

Popačenje po Goodhartovem zakonu navadno zavzame nekaj prepoznavnih oblik.
**Izigravanje praga** optimizira tik do cilja in se ustavi (cilj 95-odstotne
pokritosti s testi prinese trivialne teste, da se doseže natanko 95 %, ne
prave pokritosti). **Izigravanje definicije** spremeni, kaj šteje, namesto tega,
kaj se zgodi (»rešeno« se na novo opredeli tako, da izključi težke primere).
**Izigravanje časa** premakne, kdaj se delo zabeleži, namesto kdaj se zgodi
(uvedbe se zberejo tik pred zaprtjem poročevalskega okna). **Izigravanje z
nadomestkom** izpolni črko metrike in opusti njen namen (ena resnična sprememba
se razbije na veliko trivialnih, da se napihne pogostost uvajanja). Če te vzorce
ekipi izrecno poimenujete, jih boste v lastnih številkah veliko lažje opazili.

### Kjer lahko, merjenje ločite od nagrajevanja

Najmočnejše varovalo od vseh je strukturno: metriko odklopite od individualne
nagrade. Metrika, uporabljena zgolj za razumevanje sistema, pri kateri od smeri
ni odvisna plača, ocena ali položaj nikogar, je pod veliko šibkejšim pritiskom
izigravanja kot tista, vezana na ocenjevanje. Zato je razlikovanje med
diagnostično in ocenjevalno rabo iz teme 1.1 v praksi tako pomembno: ohraniti
metriko diagnostično je pogosto ceneje in učinkoviteje kot vsako naknadno
inženirstvo varoval.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Surova števila | Preprosta za izračun in razlago | Zelo lahko izigrljiva z obsegom |
| Razmerja in stopnje | Nagrajujejo pravo vedenje, upirajo se izigravanju z obsegom | Lahko skrijejo težavo krčečega se imenovalca |
| Parjenje z varovalom | Naredi poceni izigravanje vidno drago | Podvoji metrike, ki jih je treba opredeliti, imeti v lasti in vzdrževati |
| Samo diagnostika (brez individualne nagrade) | Najnižji pritisk izigravanja od vseh možnosti | Šibkejši neposredni motivacijski vzvod za vodstvo |
| Metrike z močnimi spodbudami | Močan, hiter vedenjski odziv | Visoko tveganje popačenja, pogosto v enem poročevalskem ciklu |

Osrednja napetost je **motivacijska moč proti tveganju popačenja**. Metrike, ki
vedenje premaknejo najhitreje, tiste z neposredno vezavo na nagrado, so prav
tiste, ki so Goodhartovemu zakonu najbolj izpostavljene. Napetost razrešite
tako, da močne spodbude prihranite za metrike izidov, ki jih je res težko poceni
izigrati, in vse, kar spodbujate, parite z varovalom, zasnovanim hkrati, ne
privijačenim po prvem popačenju.

## Vprašanja za razpravo z ekipo

1. **Kateri je pri vsaki metriki, od katere je odvisna čigava nagrada,
   najcenejši način izigravanja in ali bi ga danes opazili?** Usedite se in za
   vsako številko s spodbudo na plošči namenoma zasnujte zlorabo: kako bi
   racionalna, dobronamerna ekipa poskrbela, da je videti dobro, ne da bi
   opravila delo? Če ne znate imenovati, kako bi to opazili, metrike še niste
   pripravljeni spodbujati. Vaja je neprijetna in prav to nelagodje je bistvo.

2. **Katere naše metrike so že zdrsnile v enega od štirih vzorcev, prag,
   definicijo, čas ali nadomestek, ne da bi kdo to izrekel?** Popačenje se redko
   samo oglasi; pokaže se kot številka, ki je videti odlično, medtem ko pritožbe,
   incidenti ali odzivi strank pripovedujejo drugo zgodbo. Ploščo preverite
   proti vsakemu vzorcu po imenu in bodite iskreni glede ujemanj.

3. **Ali ima vsaka metrika s spodbudo na plošči parno varovalo in ali je bilo
   varovalo zasnovano hkrati z metriko?** Varovalo, dodano šele po odkritju
   izigravanja, je popravilo, ne načrtovalska izbira, in navadno pride prepozno,
   da bi preprečilo prvo škodo zaupanju. Metrike s spodbudo pregledajte prav
   glede tega parjenja.

4. **Kako daleč ta metrika potuje od človeka, ki razume njen namen, preden
   doseže tistega, čigar vedenje oblikuje?** Metrika, ki jo zgradi platformna
   ekipa in jo uporabljajo tri ravni vodenja stran, ali objavljena v javnem
   poročilu, ki ga berejo ljudje brez vpogleda v instrumentacijo, je
   izigravanju črke namesto duha veliko bolj izpostavljena kot tista, ki jo je
   ekipa zasnovala zase. To razdaljo zarišite za najbolj posledične metrike.

5. **Ali smo kdaj odstranili spodbudo z metrike, ko smo odkrili, da se izigrava,
   in koliko zaupanja nas je popravilo stalo?** Organizacije Goodhartov zakon
   pogosto odkrijejo na težji način, po četrtletju ali letu popačenega vedenja,
   in popravilo stane več, kot bi stala preventiva. Prinesite resničen primer,
   če ga imate, in nauk izrecno izluščite, namesto da greste tiho naprej.

6. **Kje smo predpostavili, da je izigravanje težava osebne integritete in ne
   racionalen odziv na slabo zasnovano spodbudo?** Obtoževanje posameznikov za
   predvidljiv odziv na spodbudo, ki ste jo sami zgradili, redko kaj popravi in
   pogosto dodatno poškoduje zaupanje. Vsak primer izigravanja, ki se ga
   spomnite, preoblikujte v težavo zasnove metrike, ne značaja človeka, in se
   vprašajte, katera prenova bi ga preprečila.

## Pogled po sektorjih

**Startup.** Pri drobni ekipi je najhitrejše varovalo neposreden pogovor: vsi
vidijo številko in takoj vprašajo »počakaj, zakaj je to skočilo«. Pravo
tveganje je ustanovitelj, ki metriko pripne na zgodbo za zbiranje sredstev (rast
za vsako ceno) brez parnega varovala, ker zunanji vlagatelji ustvarjajo prav
tisti oddaljeni pritisk z visokimi vložki, ki naredi izigravanje privlačno.

**Malo podjetje.** Gotova orodja pogosto prinesejo privzete plošče, zgrajene
okoli števil (zaprte naloge, obravnavani klici), ker so števila preprosta za
izračun. Kjer orodje to dopušča, jih dejavno spremenite v stopnje in se uprite
vezavi katerekoli posamezne številke na dodatek ali oceno, ne da bi prej
določili njeno varovalo.

**Veliko podjetje.** Prevladujoče tveganje je razdalja: metriko, ki jo
platformna ekipa zasnuje za notranjo diagnozo, tri ravni vodenja pozneje
poberejo in spremenijo v KPI, ki ga nihče od njenih avtorjev ne bi prepoznal.
To izrecno uredite z upravljanjem (tema 1.4): pred odobritvijo metrike za
oceno uspešnosti ali vodstveno preglednico zahtevajte dokumentirano varovalo.

**Javna uprava.** Objavljene mere uspešnosti so pod najmočnejšim pritiskom
izigravanja v celotni knjigi, ker lahko zgrešen cilj prinese proračunske ali
politične posledice. V rednem ritmu revidirajte samo definicijo, ne le
številke, saj klasični javni vzorec izigravanja tiho na novo določi, kdo šteje
(čakalni seznam, »rešen« s prerazvrstitvijo čakajočih), namesto da bi izboljšal
storitev.

## Primeri

**Veliko podjetje.** Maloprodajno tehnološko podjetje si je za vse storitve
zadalo cilj 99-odstotne pokritosti z avtomatiziranimi testi, vezan na ekipno
oceno kakovosti v četrtletnih pregledih. V dveh četrtletjih je pokritost dosegla
99 % in stopnja incidentov je narasla. Revizija je pokazala, da ekipe pišejo
trivialne teste, ki preverjajo, da funkcija vrne brez izjeme, zgolj da bi
zadovoljile orodje za pokritost, medtem ko se testiranje robnih primerov sploh
ni izboljšalo. Popravek je surovi cilj pokritosti nadomestil s parno metriko:
pokritost in ocena mutacijskega testiranja (tema 4.2), ki meri, ali testi res
ujamejo vbrizgane napake, kar je veliko težje poceni izigrati.

**Javna uprava.** Agencijo zvezne države za zavarovanje za primer brezposelnosti
so merili po srednjem številu dni do prvega izplačila, objavljenem za
zakonodajalca. Pod pritiskom, da doseže cilj, je ena regionalna pisarna tiho
začela težje zahtevke prerazvrščati v »nepopolne« in jih izločati iz
imenovalca, tako da je bila objavljena mediana videti odlična, medtem ko so
nekateri upravičenci čakali veliko dlje, kot je poročilo nakazovalo. Neodvisna
revizija same definicije, ne le številke, je prakso odkrila. Agencija je
definicijo zamrznila, javno objavila merila za izključitev in dodala varovalno
metriko, ki spremlja samo stopnjo nepopolnih zahtevkov, tako da bi bil skok
prerazvrščanja zdaj viden namesto skrit.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos resnega jemanja Goodhartovega zakona je preprečeno predelovanje.
Organizacija, ki varovala zasnuje vnaprej, porabi skromen dodaten trud za drugo
metriko poleg prve. Organizacija, ki ta korak preskoči, pogosto porabi celo
četrtletje ali več napačno usmerjenega dela, preden se popačenje pokaže, potem
pa sledi veliko dražje odpravljanje izigranega vedenja in ponovna gradnja
zaupanja v številko. Zgornji maloprodajni primer je tipičen: poceni
preprečiti, drago popraviti.

Skupni stroški lastništva varovala niso ničelni: druga metrika, ki jo je treba
opredeliti, instrumentirati in pregledovati. A ta strošek je majhen in omejen v
primerjavi z neomejenim stroškom spodbude, ki mesece tiho nagrajuje napačno
vedenje, preden kdo opazi. Vsaka tema po tej ta kompromis vračuna, zato se
parjenje z varovali kot priporočilo pojavlja po vsej knjigi in ne le tukaj.

## Protivzorci in pasti

- **Objava metrike s spodbudo brez varovala:** najpogostejši temeljni vzrok
  popačene nadzorne plošče v tej knjigi.
- **Obravnavanje izigravanja kot osebne pomanjkljivosti:** posameznikom očita
  racionalen odziv na slabo zasnovano spodbudo in ničesar ne popravi.
- **Revizija številke, nikoli definicije:** klasična javna odpoved, pri kateri je
  metrika videti v redu, ker se je tiho spremenilo, kdo šteje.
- **Predpostavka, da bo metrika, ki je delovala diagnostično, ostala varna, ko
  postane ocenjevalna:** izpostavljenost se spremeni v trenutku, ko se pripne
  nagrada, tudi če se na metriki ne spremeni nič drugega.
- **Zasnova varovala šele po prvem primeru izigravanja:** popravilo, ki pride,
  ko je škoda zaupanju že storjena.
- **Zanemarjanje razdalje:** predpostavka, da bo metriko, ko prepotuje več ravni
  vodenja ali konča v javnem poročilu, kdo bral tako, kot je nameraval avtor.

## Model zrelosti

- **Raven 1, Začetek:** Spodbude se na metrike pripenjajo priložnostno, brez
  misli na tveganje izigravanja, popačenje pa se odkrije šele, ko kakovost ali
  zaupanje vidno trpita.
- **Raven 2, Razvoj:** Nekatere ekipe izigravanje prepoznajo naknadno in
  neformalno prilagodijo, ni pa dosledne prakse načrtovanja varoval vnaprej.
- **Raven 3, Standardizacija:** Vsaka metrika s spodbudo po vsej organizaciji
  pred odobritvijo zahteva dokumentirano varovalo, štirje vzorci izigravanja pa
  so poimenovani in se poučujejo.
- **Raven 4, Upravljanje:** Tveganje izigravanja se dejavno spremlja: definicije
  se občasno revidirajo, pare varoval se preverja, ali popačenje še ujamejo,
  primeri izigravanja pa se spremljajo kot samostojna metrika.
- **Raven 5, Orkestracija:** Organizacija Goodhartov zakon obravnava kot stalno
  načrtovalsko omejitev, samodejno preverjeno ob vsakem predlogu nove metrike,
  in lahko pokaže konkretne prenove, ki so popačenje preprečile vnaprej, ne šele
  potem.

## Ideje za razpravo

1. Katera je najbolj posledična metrika v naši organizaciji, ki danes nima varovala?
2. Smo kdaj videli, da se številka izboljšuje, medtem ko se resničnost slabša?
3. Kdo bi opazil, če bi se definicija za eno od naših javnih metrik tiho spremenila?
4. Kateremu od štirih vzorcev (prag, definicija, čas, nadomestek) je naša organizacija najbolj podvržena?
5. Koliko zaupanja bi nas stalo odkritje, da je bila pomembna metrika leto dni izigrana?

## Ključne ugotovitve

- **Goodhartov zakon:** mera, ki postane cilj, preneha biti dobra mera, in to
  velja za vsako metriko v tej knjigi.
- Izigravanje je **racionalen odziv na spodbudo**, ne značajska hiba;
  popravljajte zasnovo spodbude, ne ljudi.
- **Razmerja, stopnje in kohorte** imejte raje kot surova števila, kjer
  zajemajo isto vedenje.
- Vsaka metrika s spodbudo potrebuje **varovalo**, zasnovano hkrati, ne dodano
  po odkritju popačenja.
- Po imenu pazite na štiri vzorce: **izigravanje praga, definicije, časa in z
  nadomestkom**.
- **Razdalja** med avtorjem metrike in človekom, čigar vedenje oblikuje,
  povečuje tveganje popačenja; kjer lahko, jo ohranite kratko.

## Viri in nadaljnje branje

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience"
  (1975): izvor Goodhartovega zakona.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University
  System" (1997): splošno navajana ubeseditev, da mera, ki postane cilj,
  preneha biti dobra mera.
- *Seeing Like a State*, by James C. Scott (kako berljive metrike popačijo
  sisteme, ki jih merijo, v obsegu držav).
- *The Tyranny of Metrics*, by Jerry Z. Muller (knjižna obravnava fiksacije na
  metrike in njenih stroškov v številnih poklicih).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (ničevne v
  primerjavi z uporabnimi metrikami in zasnova varoval v startupu).
- Smernice ameriškega urada za odgovornost vlade (GAO) o merjenju uspešnosti in
  zakon GPRA Modernization Act: poročanje o uspešnosti v javnem sektorju in
  tveganje izigravanja.
