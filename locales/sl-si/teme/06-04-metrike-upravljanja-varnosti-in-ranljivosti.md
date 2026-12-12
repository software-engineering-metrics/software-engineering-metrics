# 6.4 Metrike upravljanja varnosti in ranljivosti

## Pregled in motivacija

Ta tema sklene del 6 z razširitvijo iste discipline zanesljivosti, ki jo je ta
del zgradil, postavljanje ciljev, parjenje z varovali, pošteno poročanje o
incidentih, na ločeno, a tesno povezano tveganje: ne ali sistem odpove sam,
temveč ali ga nekdo namenoma odpove ali izkorišča. Metrike **upravljanja
ranljivosti** merijo, kako dobro organizacija najde in popravi varnostne
slabosti, preden so izkoriščene: koliko ranljivosti obstaja, kako hude so in,
ključno, kako hitro se po odkritju sanirajo, ker je znana, a nepopravljena
ranljivost trajno, ovrednoteno tveganje, ki ga je organizacija izbrala nositi,
namenoma ali iz zanemarjanja.

Osrednja skrb te teme neposredno vzporeja z obravnavo ugotovitev statične
analize iz teme 4.4: surovo število ranljivosti je slaba metrika, ki zlije
trivialne in kritične težave, in je izpostavljena natanko istim tveganjem
izigravanja, zoženju definicij, utišanju in izigravanju praga, ki jih tema 1.2
opisuje nasploh. Posebni dodatek, ki ga varnostne metrike zahtevajo, je čas do
sanacije, spremljan glede na resnost, ker kritična ranljivost, ki mesece ostane
nepopravljena, predstavlja bistveno drugačno tveganje kot ista ranljivost,
ujeta in popravljena v enem dnevu, podatek, ki ga preprosto število samo ne
more sporočiti.

Za velike ekipe varnostne metrike nosijo posledice onkraj neposrednega
tehničnega tveganja: velika podjetja so ob vdoru izpostavljena pogodbeno in
glede ugleda, javne organizacije pa se soočajo s posledicami za nacionalno
varnost, pravnimi in za javno zaupanje, zaradi katerih so varnostne metrike
zadeva pravega javnega interesa, ne le notranja inženirska skrb. Ta tema
upravljanje ranljivosti obravnava z isto strogostjo in isto disciplino parjenja
z varovali, ki jo knjiga uporablja ves čas, ker so varnostne metrike
izpostavljene vsakemu tveganju izigravanja, ki ga knjiga opisuje, z ustrezno
višjim vložkom, ko izigravanje uspe.

## Ključna načela

- **Čas do sanacije po resnosti šteje več kot surovo število ranljivosti.**
  Kritična težava, mesece nepopravljena, je bistveno drugačno tveganje kot ista,
  hitro ujeta in popravljena.
- **Varnostne metrike so izpostavljene istim tveganjem izigravanja kot ugotovitve
  statične analize** (tema 4.4), z višjim vložkom ob uspešnem izigravanju.
- **Razvrščanje resnosti potrebuje zunanja, poenotena merila,** kjer je le
  mogoče, ne zgolj notranje presoje, ki lahko drsi v popustljivost.
- **Hitro razkrita in popravljena ranljivost je znak zdravega postopka, ne
  neuspeh za skrivanje.** Kaznovanje razkritja odvrača poročanje, od katerega je
  ves sistem odvisen.
- **Varnostni dolg je kategorija tehničnega dolga** (tema 4.5) in naj za
  prednostno zmogljivost za sanacijo tekmuje na isti izrecni, ovrednoteni
  podlagi.

## Priporočila

### Kot primarno metriko spremljajte čas do sanacije po resnosti

Za vsako odkrito ranljivost zabeležite resnost (s poenoteno lestvico, kot je
[Common Vulnerability Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS, kjer je uporabna) in
spremljajte čas od odkritja do prave sanacije, ne do zaprtega zahtevka ali
združenega, a še ne uvedenega popravka. Postavite izrecne cilje časa sanacije po
resnosti, običajno merjene v dneh za kritične težave in v tednih za manj resne,
in upoštevanje teh ciljev spremljajte kot primarno metriko varnostnega zdravja
namesto surovega, neobteženega števila ranljivosti.

### Uporabljajte poenoteno oceno resnosti namesto zgolj notranje presoje

Kjer je na voljo poenoten zunanji sistem ocenjevanja, kot je CVSS, ga uporabite
kot primarno podlago za razvrščanje resnosti namesto popolnega zanašanja na
notranjo, potencialno nedosledno presojo. To zrcali disciplino razvrščanja
ubežnih napak iz teme 5.1 in razvrščanja incidentov iz teme 6.2, tu posebej na
varnosti, in se upira istemu tveganju popustljivega drsenja, pred katerim tisti
temi svarita, ker je zunanje zasidrano oceno težje tiho preopredeliti navzdol
kot zgolj notranjo.

### Zgradite res nekaznovalno kulturo razkrivanja in notranjega poročanja ranljivosti

Načelo analiz po incidentu brez obtoževanja iz teme 6.2 uporabite neposredno na
varnosti: inženirja, ki odkrije in prijavi ranljivost, ki jo je sam vnesel, ali
raziskovalca, ki odgovorno razkrije zunaj najdeno, obravnavajte kot nekoga, ki
opravlja dragoceno storitev, ne kot nekoga, ki priznava neuspeh. Kaznovanje
razkritja, notranjega ali zunanjih raziskovalcev, zanesljivo odvrača natanko
poročanje, od katerega je ves sistem upravljanja ranljivosti odvisen, in pravo
tveganje potiska v podzemlje namesto v upravljan postopek sanacije.

### Varnostni dolg obravnavajte kot kategorijo v zaostanku tehničnega dolga

Znane, sprejete ranljivosti, namenoma še nesanirane zaradi tekmujočih prednosti,
vključite v isti viden, ovrednoten zaostanek tehničnega dolga iz teme 4.5 z istim
okvirom strošek popravka proti strošku nošenja. To prepreči, da bi varnostno
tveganje bodisi izginilo v nevidni, nedokumentirani status »vemo za to« bodisi
nepošteno tekmovalo s funkcijskim delom brez izrecne, ovrednotene utemeljitve
prednosti.

### Metrike ranljivosti združite s kontekstom izpostavljenosti in izkoristljivosti

Vsaka ranljivost z enako nazivno oceno resnosti ne nosi enakega dejanskega
tveganja: kritična ranljivost v notranjem orodju brez zunanje omrežne
izpostavljenosti je drugačno tveganje kot enaka nazivna resnost v internetni
storitvi, ki obdeluje podatke strank. Kjer je izvedljivo, prednost obtežite po
dejanski izpostavljenosti in izkoristljivosti, ne le po oceni resnosti, da se
zmogljivost za sanacijo najprej zgosti na res najbolj tveganih postavkah.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Surovo število ranljivosti | Preprosto za poročanje | Zlije trivialne in kritične težave; lahko izigrano z utišanjem |
| Spremljanje časa do sanacije, obteženo po resnosti | Odraža dejansko izpostavljenost tveganju skozi čas | Zahteva disciplinirano, dosledno razvrščanje in spremljanje |
| Zgolj notranja presoja resnosti | Prožna, prilagojena kontekstu | Nagnjena k popustljivemu drsenju in neskladju med ekipami |
| Poenotena zunanja ocena (npr. CVSS) z obtežitvijo konteksta | Dosledna, zunanje zasidrana, se upira izigravanju | Zahteva dodatno analizo konteksta za res točno prednost |

Osrednja napetost je **doslednost proti kontekstu**. Zgolj poenoten pristop
ocenjevanja je dosleden in odporen proti izigravanju, a lahko spregleda pravi
kontekst, izpostavljenost in izkoristljivost, ki določa dejansko tveganje; zgolj
kontekstni, notranje presojan pristop ujame odtenke, a je nagnjen k istemu
popustljivemu drsenju, pred katerim knjiga svari pri vsaki drugi metriki,
odvisni od razvrščanja. Napetost razrešite s sidranjem v poenoteni oceni kot
dosledni osnovi ter nato dokumentirano, revidirano obtežitvijo konteksta nad njo,
namesto ene od skrajnosti samih.

## Vprašanja za razpravo z ekipo

1. **Ali spremljamo čas do sanacije po resnosti ali le surovo število
   ranljivosti?** Potegnite dejansko trenutno metriko in preverite, ali loči
   kritično težavo, ki mesece čaka, od tiste, popravljene v enem dnevu, ker surovo
   število ta zelo različno tvegana položaja obravnava enako.

2. **Ali uporabljamo poenoten zunanji sistem ocenjevanja resnosti ali se
   razvrščanje opira na zgolj notranjo, potencialno nedosledno presojo?** Če je
   zgolj notranja, se pogovorite, kaj bi sprejetje standarda, kot je CVSS,
   spremenilo v trenutni praksi razvrščanja.

3. **Bi se inženir, ki je vnesel in nato prijavil ranljivost, pri tem počutil
   varno ali bi se bal kazni?** To je neposredna varnostna različica vprašanja
   o neobtoževalni kulturi iz teme 6.2 in pošten odgovor tu ogromno šteje za to,
   ali se podatkom o ranljivostih sploh lahko zaupa.

4. **Imamo viden, ovrednoten zaostanek znanih, sprejetih ranljivosti ali status
   »vemo za to« tiho sčasoma postane neviden in neobravnavan?** Preverite, ali se
   varnostni dolg spremlja z isto strogostjo kot splošni zaostanek tehničnega
   dolga (tema 4.5).

5. **Ali prednost sanacije upošteva dejansko izpostavljenost in izkoristljivost
   ali se zanaša zgolj na nazivno oceno resnosti ne glede na kontekst?**
   Izberite pravi primer, kjer sta dve ranljivosti s podobno nazivno resnostjo
   nosili zelo različno dejansko tveganje, in se pogovorite, ali bi ju trenutni
   postopek pravilno razvrstil.

6. **Se je razvrstitev resnosti ranljivosti kdaj sčasoma premaknila navzdol brez
   jasne utemeljitve?** To zrcali vzorec izigravanja definicij, o katerem svarita
   temi 1.2 in 6.2; vzorec nedavnih razvrstitev revidirajte glede tega tveganja.

## Pogled po sektorjih

**Startup.** Formalni postopki upravljanja ranljivosti so zelo zgodaj pogosto
nepotrebni, a sprejetje osnovnega avtomatiziranega pregledovanja odvisnosti in
preproste, iskrene norme notranjega poročanja od začetka stane malo in preprečuje
nevidno kopičenje varnostnega dolga, preden ima ekipa zmogljivost, da ga
sistematično obravnava.

**Malo podjetje.** Večina sodobnih razvojnih platform vključuje brezplačno ali
poceni avtomatizirano pregledovanje ranljivosti odvisnosti; vklopite ga zgodaj in
spremljajte čas do sanacije za vse, kar je označeno kot kritično, tudi brez
namenske varnostne funkcije ali prefinjenih orodij.

**Veliko podjetje.** Dosledno, poenoteno ocenjevanje resnosti in res
nekaznovalna kultura razkrivanja sta obe bistveni in obe težje vzdržljivi v
obsegu, kjer sta neskladje po desetinah ekip in kulturno drsenje k iskanju
krivde po resnem incidentu stalni tveganji. Vlagajte v namensko funkcijo
upravljanja varnosti za ohranjanje doslednosti razvrščanja in dejavno varujte
kulturo razkrivanja.

**Javna uprava.** Varnostne metrike se tu pogosto neposredno križajo z
nacionalno varnostjo, regulativno skladnostjo in javnim zaupanjem, resna, slabo
obravnavana ranljivost pa lahko ima posledice daleč onkraj tipičnega vdora v
zasebnem sektorju. Vzdržujte strogo, zunanje zasidrano razvrščanje resnosti,
dejavno varujte notranjo in zunanjo kulturo razkrivanja ter varnostni dolg
obravnavajte s preglednostjo in strogostjo prednosti, ki ju ta tema priporoča,
ker je nedokumentirana, tiho sprejeta kritična ranljivost v javni infrastrukturi
res resno, revizijsko preverljivo tveganje.

## Primeri

**Veliko podjetje.** Varnostna ekipa programskega podjetja je leta vodstvu
poročala le surovo število ranljivosti, številko z ravnim trendom, ki je dajala
lažen občutek stabilnosti. Popravljena analiza časa do sanacije, obtežena po
resnosti, je razkrila, da je bilo skupno število sicer ravno, kritične
ranljivosti pa so za sanacijo potrebovale v povprečju več kot devetdeset dni,
daleč onkraj vsakega razumnega cilja, ker so v vsakem načrtovalnem ciklu neuspešno
tekmovale s funkcijskim delom brez namenske, zaščitene zmogljivosti. Uvedba
trdega 7-dnevnega cilja sanacije kritičnih ranljivosti, podprtega z zaščiteno
zmogljivostjo za sanacijo varnostnega dolga po modelu dodeljevanja tehničnega
dolga iz teme 4.5, je povprečni čas sanacije kritičnih v dveh četrtletjih
znižala na manj kot pet dni.

**Javna uprava.** Državna agencija za infrastrukturo je po zunanji varnostni
reviziji odkrila, da so se notranji inženirji neformalno izogibali prijavi
ranljivosti, ki so jih odkrili v lastni kodi, v strahu, da bo to slabo vplivalo
na ocene uspešnosti, jasna vzporednica vzorcu prenizkega poročanja incidentov
zaradi iskanja krivde iz teme 6.2. Agencija je uvedla izrecno, javno sporočeno
politiko, ki notranje prijavitelje ranljivosti ščiti pred vsakršnimi posledicami
za oceno uspešnosti, neposredno po zgledu prakse odziva na incidente brez
obtoževanja, število notranjih prijav ranljivosti pa je v naslednjem letu
bistveno zraslo, rezultat, ki ga je vodstvo agencije pravilno razumelo kot dokaz
boljšega zaznavanja in poštenega poročanja, ne kot dokaz padca kakovosti kode, in
se tako izognilo naravnemu, a napačnemu sklepu, da naraščajoča številka nujno
pomeni, da so se stvari poslabšale.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos strogega, dobro razvrščenega, pošteno poročanega upravljanja ranljivosti
je preprečen strošek vdora, ki pri resnem varnostnem incidentu pogosto večkrat
preseže strošek proaktivne sanacije, ob preprečeni regulativni, pogodbeni škodi
in škodi ugledu. Zgornji primer programskega podjetja kaže konkreten mehanizem:
varnostni dolg je leta tiho izgubljal tekmo za prednost s funkcijskim delom,
natanko vzorec, pred katerim tema 4.5 svari za tehnični dolg nasploh, dokler ga
ni neposredno popravila zaščitena zmogljivost za sanacijo.

Skupni stroški lastništva zajemajo orodja za avtomatizirano pregledovanje,
zaščiteno zmogljivost za sanacijo, ki jo ta tema priporoča dodeliti, in trajno
kulturno naložbo v nekaznovalno prakso razkrivanja. Ta strošek je skromen v
primerjavi s stroškom resne, uspešno izkoriščene ranljivosti, ki bi jo
proaktivna, dobro prednostno urejena sanacija ujela in popravila veliko prej,
preden bi jo bilo mogoče izkoristiti.

## Protivzorci in pasti

- **Spremljanje le surovega števila ranljivosti:** zlije trivialne in kritične
  težave in daje lažen občutek stabilnosti ali krize ne glede na dejansko
  tveganje.
- **Zgolj notranje, nepoenoteno razvrščanje resnosti:** nagnjeno k
  popustljivemu drsenju in neskladju med ekipami.
- **Kaznovanje razkrivanja ranljivosti, notranjega ali zunanjega:** pravo
  tveganje potiska v podzemlje namesto v upravljan postopek sanacije.
- **Varnostni dolg brez vidnega, ovrednotenega zaostanka:** privzeto izgubi
  tekmo za prednost s funkcijskim delom.
- **Razvrščanje zgolj po nazivni oceni resnosti brez konteksta izpostavljenosti
  in izkoristljivosti:** napačno usmeri omejeno zmogljivost za sanacijo.
- **Razlaga naraščajočega števila prijav ranljivosti kot dokaz padca kakovosti
  brez preverjanja, ali se je izboljšalo poročanje:** konkreten primer pasti
  motečih dejavnikov iz teme 1.6.

## Model zrelosti

- **Raven 1, Začetek:** Ranljivosti se spremljajo, če sploh, kot surovo število
  brez obteževanja po resnosti, spremljanja časa sanacije in ob kaznovalni
  kulturi razkrivanja.
- **Raven 2, Razvoj:** Nekaj razvrščanja po resnosti obstaja, a standardi so
  nedosledni in čas sanacije se ne spremlja proti izrecnim ciljem.
- **Raven 3, Standardizacija:** Poenoteno, zunanje zasidrano ocenjevanje
  resnosti in izrecni cilji časa sanacije po resnosti se uporabljajo dosledno ob
  res nekaznovalni kulturi razkrivanja.
- **Raven 4, Upravljanje:** Varnostni dolg se spremlja v vidnem, ovrednotenem
  zaostanku z zaščiteno zmogljivostjo za sanacijo; prednost upošteva kontekst
  izpostavljenosti in izkoristljivosti, ne le resnost.
- **Raven 5, Orkestracija:** Organizacija lahko pokaže konkretna, merljiva
  zmanjšanja časa sanacije kritičnih in dokaže trajno, zaupanja vredno kulturo
  razkrivanja, ki daje poštene, celovite podatke o ranljivostih.

## Ideje za razpravo

1. Kakšen je trenutni povprečni čas do sanacije kritičnih ranljivosti in ali dosega izrecni cilj?
2. Bi se inženir, ki je vnesel ranljivost, počutil varno, če jo sam prijavi?
3. Imamo viden, ovrednoten zaostanek znanega, sprejetega varnostnega dolga?
4. Ali prednost sanacije upošteva dejansko izpostavljenost ali le nazivno resnost?
5. Se je razvrstitev resnosti kdaj sčasoma premaknila navzdol brez jasne utemeljitve?

## Ključne ugotovitve

- Kot primarno metriko varnostnega zdravja spremljajte **čas do sanacije po
  resnosti**, ne surovega števila ranljivosti.
- Uporabljajte **poenoteno zunanje ocenjevanje resnosti** (kot je CVSS) kot
  dosledno osnovo, odporno proti popustljivemu drsenju, ki ga vabi zgolj
  notranja presoja.
- Zgradite res **nekaznovalno kulturo razkrivanja**; kaznovanje poročanja
  potiska pravo tveganje v podzemlje.
- **Varnostni dolg obravnavajte kot kategorijo tehničnega dolga** (tema 4.5), ki
  pošteno tekmuje za zaščiteno zmogljivost za sanacijo.
- Prednost obtežite po **dejanski izpostavljenosti in izkoristljivosti**, ne le
  po oceni resnosti.

## Viri in nadaljnje branje

- Specifikacija Common Vulnerability Scoring System (CVSS) organizacije
  FIRST.org: poenoten okvir ocenjevanja resnosti, na katerega se ta tema sklicuje
  ves čas.
- Viri fundacije OWASP o upravljanju ranljivosti in praksi varnega življenjskega
  cikla razvoja programja.
- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (načela kulture brez obtoževanja, ki jih ta tema uporablja pri razkrivanju
  varnostnih težav).
- NIST Special Publication 800-40, *Guide to Enterprise Patch Management
  Planning*: avtoritativni napotki za prakso sanacije ranljivosti.
