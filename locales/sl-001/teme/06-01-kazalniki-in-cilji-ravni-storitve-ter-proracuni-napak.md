# 6.1 Kazalniki in cilji ravni storitve ter proračuni napak

## Pregled in motivacija

**[Inženiring zanesljivosti
spletišč](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**,
disciplina, ki so jo začeli v Googlu in opisali v knjigi *Site Reliability
Engineering*, je prispeval besedišče, na katerega se ta tema neposredno opira:
**kazalnik ravni storitve (SLI)** je neposredno izmerjen signal zdravja storitve,
zakasnitev zahtevkov, stopnja napak, razpoložljivost. **Cilj ravni storitve
(SLO)** je ciljni razpon tega kazalnika, na primer 99,9 % zahtevkov uspe v 200
milisekundah. **Proračun napak** pa je dovoljeni primanjkljaj, 0,1 % zahtevkov,
ki smejo spodleteti, obravnavan ne kot napaka za odpravo, temveč kot vir, ki ga
je mogoče porabiti in namenoma uporabiti za prevzemanje tveganja: dostavo
tvegane spremembe, izvedbo poskusa ali preprosto sprejetje, da popolna
zanesljivost ni niti dosegljiva niti, po določeni točki, vredna svoje cene.

Ta zadnja zamisel, proračun napak kot porabljiv vir namesto številke, ki jo
zmanjšujemo proti ničli, je najpomembnejši posamezni koncept te teme in morda
vsega tega dela. Razreši napetost, ki muči mnoge organizacije: inženiring želi
dostavljati funkcije in prevzemati razumna tveganja; delovanje želi največjo
stabilnost. Brez skupnega, ovrednotenega proračuna napak to postane neskončno,
politično nabito pogajanje. Z njim postane preprosto, objektivno pravilo:
porabljajte prosto, dokler proračun ostaja, samodejno upočasnite in dajte
prednost delu za stabilnost, ko je izčrpan. Filozofsko nesoglasje spremeni v
računsko.

Za velike ekipe so SLO in proračuni napak tisto, kar zanesljivost naredi merljivo
in pogajljivo namesto nedosegljivega, neizrečenega absoluta, ki ga vsaka ekipa
tiho ne dosega in se ob tem nejasno počuti krivo. Velika podjetja s SLO
postavljajo jasna pogodbena pričakovanja med ekipami in s strankami; javne
organizacije, ki upravljajo kritično javno infrastrukturo, z njimi določajo
obranljive, javno utemeljive cilje zanesljivosti namesto nemogočega merila
popolnosti, ki ga noben pravi sistem ne zdrži.

## Ključna načela

- **100-odstotna zanesljivost je napačen cilj za skoraj vsak sistem.** Navadno je
  nedosegljiva, njeno zasledovanje po določeni točki pa dejavno menja hitrost za
  nobeno smiselno korist uporabnikov.
- **SLO naj odraža, kar uporabniki dejansko opazijo in jim je mar,** ne poljubne
  okrogle številke, izbrane, ker zveni pomirjujoče.
- **Proračun napak zanesljivost spremeni v porabljiv vir** in inženiringu ter
  delovanju da skupno, objektivno pravilo, kdaj dostavljati hitro in kdaj
  upočasniti.
- **SLI-je je treba meriti iz dejanske izkušnje uporabnika,** kjer je le mogoče,
  ne le iz samoporočanega zdravja notranjega sistema.
- **Izčrpanje proračuna napak sproži vnaprej določen, dogovorjen odziv,** ne
  priložnostnega prepira ob vsakem dogodku.

## Priporočila

### Izberite SLI-je, ki odražajo pravo uporabniško izkušnjo

Izberite kazalnike, merjene čim bliže dejanski uporabniški izkušnji: stopnjo
uspešnih zahtevkov in zakasnitev, merjeno na robu ali izravnalniku obremenitve,
ne le notranjih preverjanj zdravja storitev, ki lahko poročajo »zdravo«, medtem
ko uporabniki doživljajo prave težave. SLI, ki meri nekaj, česar uporabnik
dejansko nikoli ne opazi, da notranja komponenta tehnično deluje, celoten
zahtevek pa vseeno spodleti, meri napačno stvar, naj bo še tako lahko
instrumentirati.

### Cilj SLO postavite po tem, kar uporabniki res potrebujejo, ne po poljubni okrogli številki

Uprite se refleksu cilja, kot je »99,99 % delovanja«, zgolj ker zveni
impresivno strogo. Raje raziščite, katero raven zanesljivosti uporabniki res
opazijo in jim je mar, ob upoštevanju zgodovinskih podatkov o incidentih,
uporabniških raziskav in dokazanih stroškov vsakega nadaljnjega prirastka
zanesljivosti, ker prehod z 99,9 % na 99,99 % pogosto stane veliko več
inženirskega truda kot prehod z 99 % na 99,9 %, za padajočo in nazadnje
zanemarljivo korist, ki jo uporabnik zazna.

### Proračun napak obravnavajte kot porabljiv vir z vnaprej določenim odzivom na izčrpanje

Proračun napak izračunajte neposredno iz SLO (cilj 99,9 % razpoložljivosti v 30
dneh dopušča približno 43 minut izpada) in porabo sproti spremljajte proti njemu.
Vnaprej in pred kakršnimkoli konkretnim incidentom se dogovorite, kaj se zgodi,
ko je proračun izčrpan: pogosta, učinkovita politika je, da se delo na funkcijah
ustavi in se prednost ekipe samodejno preusmeri na zanesljivost, dokler se
proračun ne obnovi. To vnaprej določeno pravilo odpravi potrebo po ponovnem
obravnavanju kompromisa pod pritiskom med vsakim incidentom.

### S proračunom napak sprejemajte premišljene, informirane odločitve o tveganju

Zdrav, neporabljen proračun napak ni nekaj za kopičenje; je dovoljenje za razumna
tveganja, dostavo spremembe s povišanim, a sprejemljivim tveganjem, izvedbo
poskusa kaotičnega inženiringa (tema o kaotičnem inženiringu v sorodni knjigi
`software-engineering-guide` to obravnava neposredno) ali sprejetje tveganejše
arhitekturne spremembe, ker proračun obstaja prav zato, da se namenoma porabi,
ne da ostane nedotaknjen. Proračun napak, ki se nikoli ne porabi, nakazuje
pretirano konservativno ekipo ali preohlapno zastavljen SLO glede na dejansko
doseženo zanesljivost, kar je oboje vredno preiskave.

### SLO-je občasno preglejte in popravite po dokazih, ne po inerciji

SLO, postavljen pred leti, morda ne odraža več trenutnih pričakovanj
uporabnikov, sistemske arhitekture ali poslovnih prednosti. SLO-je pregledujte v
rednem ritmu, z zgodovinsko doseženo zanesljivostjo, povratnimi informacijami
uporabnikov in preverjanjem, ali cilj še predstavlja smiselno točko kompromisa
namesto lahko doseženega cilja, ki bi ga bilo mogoče zaostriti za več hitrosti
drugje, ali nerealnega, na katerem je ekipa dejansko obupala.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez formalnega SLO (neizrečeno »čim bolj zanesljivo«) | Brez režije za pripravo | Neskončno, neutemeljeno pogajanje med hitrostjo in stabilnostjo; brez skupnega pravila |
| Ambiciozen, zelo visok SLO (99,99 %+) | Signalizira resnost glede zanesljivosti | Pogosto nepotreben strošek; padajoči donosi onkraj tega, kar uporabniki opazijo |
| SLO po dokazih in uporabniški izkušnji | Odraža pravo vrednost; obranljiv in dosegljiv | Za pravilno postavitev potrebuje prave podatke in analizo |
| Proračun napak z vnaprej določenim odzivom na izčrpanje | Odpravi priložnostno pogajanje; objektivno, hitro odločanje | Zahteva podporo organizacije in disciplino, da se pravilo res spoštuje |

Osrednja napetost je **ambicija proti dosegljivosti**. Visok, ambiciozen SLO se
zdi znak resnosti glede kakovosti, a zasledovanje zanesljivosti onkraj tega, kar
uporabniki opazijo, menja pravo hitrost za nobeno pravo korist, nerealen cilj, ki
ga ekipa nikoli ne doseže, pa vse nauči, da SLO ne jemljejo več resno. Napetost
razrešite z utemeljitvijo SLO v dejanskih dokazih, kaj uporabniki opazijo, kaj je
sistem zgodovinsko dosegel, koliko stane vsak dodaten prirastek, ne v ambiciji ali
želji po strogem videzu na točkovnici.

## Vprašanja za razpravo z ekipo

1. **Je naš trenutni SLO utemeljen z dokazi o tem, kar uporabniki res opazijo, ali
   je bil postavljen ambiciozno, ker se je visoka številka zdela primerno
   resna?** Če lahko, izsledite izvor trenutnega cilja in pošteno ocenite, ali
   odraža resnične uporabniške raziskave ali le inženirsko intuicijo.

2. **Imamo vnaprej določen, dogovorjen odziv na izčrpanje proračuna napak ali se
   kompromis vsakič obravnava znova?** Če je pošten odgovor slednje, je to vrzel,
   vredna zapiranja, preden naslednji incident izsili prepir pod pritiskom.

3. **Ali proračun napak kdaj dejansko namenoma porabimo, za premišljeno tvegano
   spremembo ali poskus, ali ga porabljajo le incidenti po nesreči?** Proračun,
   ki se nikoli namenoma ne porabi, lahko kaže na pretirano previdno ekipo, ki
   zamuja upravičene priložnosti, za katere proračun obstaja.

4. **Ali so naši SLI-ji merjeni iz prave uporabniške izkušnje ali iz notranjega
   zdravja sistema, ki morda ne odraža, kar uporabniki doživljajo?** Trenutno
   instrumentacijo preverite glede tega razlikovanja; to je pogosta vrzel tudi v
   sicer zrelih programih zanesljivosti.

5. **Kdaj smo SLO nazadnje preverili glede na trenutne dokaze in ali se je
   kaj, pričakovanja uporabnikov, arhitektura, poslovne prednosti, spremenilo, da
   bi upravičilo popravek?** Če se ne spomnite nedavnega pregleda, je ta
   odsotnost sama vredna razprave.

6. **Koliko inženirskega truda bi nas stalo, da bi trenutni SLO dvignili za še eno
   »devetico« zanesljivosti, in ali bi ga kakšna prava korist uporabnikov
   upravičila?** Ta konkretni okvir stroškov in koristi napetost med ambicijo in
   dosegljivostjo utemelji v pravih številkah namesto v abstraktni preferenci.

## Pogled po sektorjih

**Startup.** Formalni SLO-ji so zelo zgodaj pogosto nepotrebni, ko lahko ekipa na
težave z zanesljivostjo odgovori neposredno in neformalno. Ko imate prave
plačljive stranke, odvisne od delovanja, sprejmite vsaj grob, neformalen SLO, ker
disciplina izrecnega cilja, tudi ohlapno spremljanega, pomaga delu za
zanesljivost dati prednost pred pritiskom funkcij prej, kot večina mladih podjetij
pomisli.

**Malo podjetje.** Večina sodobnih platform za gostovanje in opazljivost ob
minimalni pripravi poroča osnovne podatke o delovanju in zakasnitvi; z njimi
postavite preprost, dosegljiv SLO namesto ambicioznega, ki ga z omejeno
operativno zmogljivostjo ne morete realno spremljati ali po njem ukrepati.

**Veliko podjetje.** SLO-ji so v tem obsegu pogosto podlaga pogodbenih sporazumov
o ravni storitve z resničnimi finančnimi posledicami, kar naredi postavljanje
ciljev po dokazih in disciplinirano upravljanje proračunov napak posebej
pomembno. Vlagajte v SLI-je, utemeljene v pravi uporabniški izkušnji, namesto
priročnih notranjih preverjanj zdravja in politiko odziva na izčrpanje
formalizirajte s podporo vodstva, preden je potrebna pod pritiskom.

**Javna uprava.** Cilji zanesljivosti javne kritične infrastrukture včasih
nosijo pravno ali regulativno težo in nerealen, nedosežen cilj, odkrit med
revizijo ali javnim incidentom, močno škodi verodostojnosti institucije. Cilje
postavite po pravih, dokumentiranih potrebah uporabnikov in poslanstva ter bodite
javno pregledni glede namernega kompromisa, ki ga proračun napak predstavlja,
namesto da bi nakazovali nedosegljivo merilo popolnosti.

## Primeri

**Veliko podjetje.** Podjetje za shranjevanje v oblaku je leta ciljalo na
»največje delovanje« brez formalnega SLO, kar je vodilo v kronično, nerešeno
napetost med produktno ekipo (ki je želela hitro dostavljati) in infrastrukturno
(ki je želela največjo previdnost), na novo obravnavano na vsakem sestanku za
načrtovanje izdaj. Sprejetje formalnega 99,95-odstotnega SLO razpoložljivosti z
izrecnim proračunom napak in vnaprej določeno politiko, delo na funkcijah se ob
izčrpanju proračuna samodejno ustavi, je ponavljajoče se pogajanje v celoti
razrešilo: obe ekipi sta videli isto številko in se strinjali o istem pravilu,
podjetje pa je sporočilo merljivo več dostavljenih funkcij v obdobjih zdravega
proračuna ob merljivi, namerni upočasnitvi v dveh obdobjih naslednjega leta, ko
je bil proračun res izčrpan, natanko kot je politika predvidevala.

**Javna uprava.** Javni sistem opozarjanja državne meteorološke službe je leta
deloval ob neformalnem pričakovanju »vedno na voljo«, brez dokumentiranega cilja
in z resnim, neobravnavanim operativnim stresom dežurne ekipe, ki je skušala
dosegati neizrečeno, dejansko nemogoče merilo. Novo sprejet formalni SLO, 99,9 %
razpoložljivosti z jasno sporočeno javno razlago proračuna napak, je operativni
ekipi dal izrecno, obranljivo dovoljenje za načrtovana vzdrževalna okna znotraj
proračuna, kar je prejšnje neizrečeno pričakovanje »vedno na voljo« politično
otežilo, tudi ko je bilo za dolgoročno zdravje sistema res nujno. Javna
komunikacija, ki je koncept proračuna napak pojasnila neposredno namesto da bi ga
skrivala, je bila sprejeta ugodno kot znak poštene, zrele operativne prakse, ne
kot slabljenje zavezanosti kakovosti storitve.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos formalnega sprejetja SLO in proračunov napak je razrešitev sicer
neskončnega, politično dragega pogajanja med hitrostjo in stabilnostjo z enim
samim, skupnim, objektivnim pravilom. Zgornji primer shranjevanja v oblaku to
kaže konkretno: leta ponavljajoče se, nerešene napetosti med dvema ekipama je
razrešil en sam formalni cilj z vnaprej določeno politiko in sprostil precej
organizacijske energije, ki je prej šla v vedno novo obravnavo istega
kompromisa.

Skupni stroški lastništva zajemajo analitični trud za pravilno postavitev cilja po
dokazih in disciplino spoštovanja vnaprej določenega odziva na izčrpanje, tudi ko
pritiska dostava kake posebej želene funkcije. Ta strošek discipline je
resničen, a veliko nižji od tekočega stroška nerešenega, kroničnega pogajanja, ki
organizacijsko energijo porablja v vsakem načrtovalnem ciklu neomejeno.

## Protivzorci in pasti

- **Ambiciozen SLO brez dokazov:** ustvari nerealen cilj, ki ga ekipa preneha
  jemati resno, ali nepotrebno drag, ki lovi korist, ki je uporabniki ne
  opazijo.
- **Brez vnaprej določenega odziva na izčrpanje proračuna:** vsakič izsili isti
  težki prepir o kompromisu pod pritiskom.
- **Merjenje SLI-jev iz notranjega zdravja sistema namesto prave uporabniške
  izkušnje:** lahko poroča »zdravo«, medtem ko uporabniki doživljajo težave.
- **Nikoli namerna poraba zdravega proračuna napak:** lahko nakazuje pretirano
  previdnost in zamujeno upravičeno priložnost.
- **Enkrat postavljen cilj brez ponovnega pregleda:** SLO zastari, ko se
  spreminjajo pričakovanja uporabnikov, arhitektura in prednosti.
- **Obravnavanje politike proračuna napak kot neobvezne pod pritiskom:** pravilo,
  ki se povozi, kadarkoli je neprijetno, ne daje prave vrednosti za odločanje.

## Model zrelosti

- **Raven 1, Začetek:** Cilji zanesljivosti so neizrečeni ali ambiciozni, brez
  formalnega SLO, SLI ali proračuna napak.
- **Raven 2, Razvoj:** Nekatere storitve imajo neformalen SLO, a SLI-ji morda ne
  odražajo prave uporabniške izkušnje in ni vnaprej določene politike izčrpanja.
- **Raven 3, Standardizacija:** SLO-ji po dokazih s pravimi SLI-ji uporabniške
  izkušnje in vnaprej določeno politiko izčrpanja so dosledno vzpostavljeni za
  kritične storitve.
- **Raven 4, Upravljanje:** Proračuni napak se dejavno in namenoma porabljajo za
  premišljeno prevzemanje tveganj, SLO-ji pa se pregledujejo in popravljajo v
  rednem, na dokazih utemeljenem ritmu.
- **Raven 5, Orkestracija:** SLO-ji in proračuni napak so po vsej organizaciji
  vključeni kot skupni, objektivni mehanizem uravnoteženja hitrosti in
  stabilnosti, organizacija pa lahko pokaže konkretne odločitve, ki jih je okvir
  omogočil in jih neutemeljeno pogajanje ne bi tako učinkovito razrešilo.

## Ideje za razpravo

1. Je naš trenutni SLO utemeljen v dokazih ali v ambiciji?
2. Imamo vnaprej določen odziv na izčrpanje proračuna, ki bi ga pod pritiskom res spoštovali?
3. Kdaj smo zdrav proračun napak nazadnje namenoma porabili za premišljeno tveganje?
4. Ali naši SLI-ji merijo pravo uporabniško izkušnjo ali priročna notranja preverjanja zdravja?
5. Koliko bi nas stalo dvigniti SLO za še eno »devetico« in ali bi ta strošek bil upravičen?

## Ključne ugotovitve

- **Kazalnik ravni storitve (SLI)** meri pravo uporabniško izkušnjo; **cilj ravni
  storitve (SLO)** je njegov cilj po dokazih; **proračun napak** je namenoma
  porabljivi dovoljeni primanjkljaj.
- **100-odstotna zanesljivost je navadno napačen cilj**; SLO utemeljite v tem,
  kar uporabniki opazijo in koliko vsak dodaten prirastek v resnici stane.
- Proračun napak obravnavajte kot **porabljiv vir z vnaprej določenim odzivom na
  izčrpanje**, ki odpravi potrebo po ponovnem pogajanju o hitrosti proti
  stabilnosti pod pritiskom.
- SLI-je merite iz **prave uporabniške izkušnje**, ne le iz priročnih notranjih
  preverjanj zdravja.
- **SLO-je občasno preglejte in popravite** po dokazih, ker zastarel cilj izgubi
  uporabnost, ko se sistem in uporabniki spreminjajo.

## Viri in nadaljnje branje

- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (temeljno delo, ki opredeljuje SLI-je, SLO-je in proračune napak).
- *The Site Reliability Workbook*, by Betsy Beyer, Niall Richard Murphy,
  David K. Rensin, Kent Kawahara, and Stephen Thorne, eds. (praktični napotki
  za uvedbo SLO-jev in proračunov napak).
- *Implementing Service Level Objectives*, by Alex Hidalgo (celovit,
  praktičen vodnik po zasnovi in uveljavitvi SLO-jev).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (razmerje med prakso zanesljivosti in uspešnostjo
  dostave).
