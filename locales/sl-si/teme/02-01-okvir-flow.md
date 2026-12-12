# 2.1 Okvir Flow

## Pregled in motivacija

**Okvir Flow** je vodstveni in strukturni model, ki ga je ustvaril Mik Kersten
in objavil v knjigi *Project to Product* leta 2018. Obstaja, da odgovori na
vprašanje, na katero čiste metrike cevovoda ne morejo: ne le, kako hitro in
kako varno koda potuje od commita do produkcije, temveč kakšna vrednost sploh
potuje po cevovodu in ali ta mešanica odraža dejansko strategijo podjetja.
Okvir dostavo programske opreme obravnava kot
**[tok vrednosti](https://en.wikipedia.org/wiki/Value_stream)**, zaporedje
dejavnosti od začetka do konca, ki idejo spremeni v vrednost za stranko, in si
neposredno sposoja iz tradicije mapiranja toka vrednosti vitke proizvodnje.

Knjiga okvir Flow uporablja kot ogrodje dela 2. Tema 2.2 uvede njegove štiri
elemente toka, temi 2.3 in 2.4 njegovih pet metrik toka, tema 2.8 te metrike
izsledi do izvora v klasičnem vitkem mapiranju toka vrednosti, tema 2.10 pa
obravnava metrike DORA kot ožji referenčni okvir, usmerjen v cevovod, s katerim
ta del ne začenja več. To je namerna izbira, ne zavrnitev raziskav DORA. DORA
sistemsko pretočnost in stabilnost meri z resnično statistično strogostjo, a
molči o vprašanju, ki poslovnega vodjo najbolj zanima: koliko od vsega, kar je
inženirska organizacija dostavila to četrtletje, je bila nova vrednost za
stranke in koliko je tiho požrlo odpravljanje napak, obvladovanje tveganj ali
odplačevanje dolga. Okvir Flow obstaja prav zato, da to mešanico naredi vidno.

Velikim ekipam to razlikovanje ni akademsko. Platformna organizacija z
desetinami tokov vrednosti ima lahko odlične številke DORA, hitre, pogoste,
stabilne uvedbe, medtem ko se je dejanski produktni izložek tiho premaknil
skoraj v čisto vzdrževanje, vzorec, ki je plošči, ki meri le mehaniko cevovoda,
neviden. Velika podjetja in javne organizacije, ki morajo inženirske naložbe
utemeljiti deležnikom, ki razmišljajo poslovno, ne v izrazih cevovoda,
potrebujejo besednjak, ki dostavno dejavnost poveže s strateškim namenom. Prav
tega ta okvir ponuja.

## Ključna načela

- **Enota merjenja je tok vrednosti, ne ekipa ali cevovod.** Sega od potrebe
  stranke ali posla do dostavljenega izida in prečka vse meje ekip, ki jih delo
  dejansko prečka.
- **Elementi toka naredijo viden »kaj«, ne le »kako hitro«.** Štiri kategorije
  iz teme 2.2, funkcije, napake, tveganja in dolg, implicitno odločitev o
  prednostih spremenijo v izrecno in merljivo.
- **Razporeditev zmogljivosti med elemente toka ima ničelno vsoto.** Več
  zmogljivosti za eno vrsto pomeni manj za druge; okvir ta kompromis naredi
  viden, namesto da ostane implicit.
- **Pet metrik toka odgovarja na poslovna vprašanja, ne le inženirska.**
  Zasnovane so za predstavitev netehničnemu deležniku, ne za hranjenje znotraj
  inženirske ekipe.
- **Upravljanje toka vrednosti naj bo stalno, ne enkratna vaja mapiranja.**
  Statične mape toka zastarajo; okvir je zgrajen za instrumentacijo iz orodij,
  ki jih ekipe že uporabljajo.

## Priporočila

### Preden karkoli instrumentirate, zarišite svoj tok vrednosti

Preden sprejmete katerokoli metriko toka, prehodite dejansko pot, po kateri gre
delo od prepoznane poslovne potrebe do stranke, ki prejme vrednost, in
poimenujte vsako stopnjo in vsako predajo med ekipami. To je klasična vaja
[mapiranja toka vrednosti](https://en.wikipedia.org/wiki/Value_stream_mapping),
prevzeta iz vitke proizvodnje, in njeno preskakovanje je najpogostejši razlog,
da uvedba okvira Flow ustvari številke, ki jim nihče ne zaupa: metrike,
izračunane nad nepreučenim, neformalno razumljenim postopkom, se le redko
ujemajo z dogajanjem.

### Metrike toka povežite z orodji, ki jih ekipe že uporabljajo

Okvir Flow je zgrajen za stalno, avtomatizirano upravljanje toka vrednosti, ne
za občasno ročno vajo mapiranja. Sledenje elementom toka vgradite neposredno v
orodja, skozi katera delo že teče, Jira, Azure DevOps, GitHub, namesto da
gradite vzporeden sistem, ki ga morajo ekipe posodabljati ročno. Stanje elementa
toka naj se posodobi samo, ko se premika osnovna naloga ali pull request, ista
disciplina instrumentacije pred samoporočanjem, ki jo tema 1.5 priporoča za
vsako metriko v tej knjigi.

### Porazdelitev toka predstavite poslovnim deležnikom neposredno, ne le inženirskemu vodstvu

Največja zamujena priložnost pri tem okviru je, da ga obravnavate kot notranje
inženirsko orodje. Porazdelitev toka, delež dela za funkcije v primerjavi z
napakami, tveganji in dolgom (tema 2.3), je izrecno zasnovana kot pogovor s
produktnim in poslovnim vodstvom, ker implicitno odločitev o prednostih, koliko
zmogljivosti gre za novo vrednost in koliko za ohranjanje delovanja, naredi
izrecno in predmet pogajanj namesto predpostavke.

### Štiri elemente toka obravnavajte kot pravo taksonomijo, ne formalnost

Zahtevajte, da se vsaka enota dela ob vstopu razvrsti v natanko eno od štirih
vrst elementov toka, ne za nazaj. Razvrstitev, uporabljena naknadno ali ohlapno,
ker »je to v bistvu funkcija«, razje vso vrednost taksonomije, saj je bistvo
pošten in dosleden zapis, kam je zmogljivost v resnici šla.

### Mapo toka vrednosti preglejte, ko se organizacija spremeni, ne po urniku

Mapa toka vrednosti zastara v trenutku, ko se meje ekip, orodja ali produkt
bistveno spremenijo, ne v nekem poljubnem letnem ritmu. Reorganizacijo, večjo
migracijo orodij ali pomemben produktni obrat obravnavajte kot sprožilec za
ponoven prehod toka, ker metrika toka, izračunana nad zastarelo mapo, tiho meri
napačno stvar.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Samo metrike cevovoda (DORA, tema 2.10) | Preproste, dobro potrjene, poceni iz obstoječih podatkov CI/CD | Molčijo o tem, kakšna vrednost se dostavlja |
| Polna uvedba okvira Flow | Dostavo poveže s poslovno strategijo; mešanico vrednosti naredi vidno in predmet pogajanj | Zahteva pošteno mapo toka vrednosti in dosledno razvrščanje elementov |
| Statično, enkratno mapiranje toka vrednosti | Poceni, hitro kot delavnica | Hitro zastara; da posnetek, ne žive metrike |
| Stalno upravljanje toka, vgrajeno v orodja | Živi, vedno aktualni podatki; raste čez veliko tokov vrednosti | Zahteva pravo delo z integracijo orodij vnaprej |

Osrednja napetost je **poslovna berljivost proti trudu instrumentacije**.
Metrike cevovoda so poceni, ker cevovod podatke že ustvarja; metrike toka
vrednosti zahtevajo pošteno mapo celotnega postopka in disciplinirano navado
razvrščanja ob vstopu, ki je metrike cevovoda nikoli niso zahtevale. Napetost
razrešite tako, da začnete z enim tokom vrednosti, ne s celo organizacijo
naenkrat, ga pravilno zarišete in šele nato sledenje elementom vgradite v
obstoječa orodja, namesto da poskusite uvedbo v vseh ekipah hkrati.

## Vprašanja za razpravo z ekipo

1. **Bi lahko zdaj narisali natančno mapo toka vrednosti za naš najpomembnejši
   produkt ali bi več predaj ugibali?** Večina organizacij te poti nikoli ni
   prehodila od začetka do konca. Vajo poskusite pošteno in zabeležite vsako
   mesto, kjer se skupina ne strinja, kaj se v resnici dogaja, saj je to
   neskladje samo po sebi diagnostično.

2. **Če bi vse, kar je naša ekipa dostavila prejšnje četrtletje, razvrstili v
   funkcije, napake, tveganja in dolg, ali bi rezultat presenetil produktno
   vodstvo?** Večina ekip te delitve nikoli ni naredila izrecno, odgovor pa
   pogosto razkrije breme vzdrževanja ali težavo z dolgom, ki je bila v
   preprostem štetju »dostavljenih točk zgodb« nevidna.

3. **Ali imamo pravi, v orodja vgrajen način sledenja elementom toka ali bi to
   zahtevalo, da nekdo delo ročno razvršča in prerazvršča?** Ročni sistem pod
   resnično obremenitvijo hitro propade; vgrajeni ne. Pošteno ocenite, katerega
   ste res pripravljeni vzdrževati.

4. **Kdaj se je naša mapa toka vrednosti nazadnje spremenila in ali smo metrike
   posodobili temu primerno?** Reorganizacije in migracije orodij mapo tiho
   razveljavijo, malo organizacij pa se spomni, da jo takrat preveri.

5. **Ali so naše metrike toka kdaj predstavljene neposredno poslovnim ali
   produktnim deležnikom ali ostanejo v inženirstvu?** Največja prednost okvira
   pred metrikami samo cevovoda je natanko ta pogovor in z njegovo opustitvijo
   se odpoveste večini vrednosti okvira.

6. **Kaj bi bilo potrebno, da bi kdo izigral razvrščanje elementov toka, ne da
   bi na papirju storil kaj nepoštenega?** Pomislite, kako bi ekipa pod
   dostavnim pritiskom tiho preimenovala dolg ali tveganje v funkcije, da bi
   bila videti produktivnejša, in se pogovorite, ali bi to trenutno opazili.

## Pogled po sektorjih

**Startup.** Polna mapa toka vrednosti je za petčlansko ekipo, kjer vsi poznajo
postopek na pamet, navadno pretirana. Koristna navada v tem obsegu je preprosto
glasno poimenovati štiri vrste elementov toka pri načrtovanju, da dolg in delo s
tveganji ne izginejo izpred oči, ko se pojavi rok za funkcijo.

**Malo podjetje.** Razvrščanje elementov toka uvedite v lahkem orodju za
sledenje, ki ga že uporabljate, z označenim stolpcem ali poljem po meri, namesto
z namenskim produktom za upravljanje toka vrednosti. Disciplina doslednega
razvrščanja šteje veliko več kot prefinjenost orodij za njo.

**Veliko podjetje.** Tu si okvir zasluži kruh, ker velika organizacija z
desetinami tokov vrednosti po številnih produktnih linijah nima drugega
zanesljivega načina, da na enem mestu vidi, kako je inženirska zmogljivost v
resnici razporejena med funkcije, napake, tveganja in dolg. Vlagajte v
integracijo orodij; ročna različica ne preživi stika z resničnim obsegom.

**Javna uprava.** Porazdelitev toka javni inženirski organizaciji da obranljiv,
poslovno berljiv odgovor na »zakaj ne dostavljamo več novih funkcij«, kadar je
pošten odgovor, da gre vse večji delež zmogljivosti v odpravljanje varnostnih
težav ali dolg zastarelih sistemov. Ta kompromis narediti viden in izrecen,
namesto da pritisk tiho vsrkate, je pogosto najkoristnejša stvar, ki jo okvir
ponuja vodji tehnologije v javni upravi.

## Primeri

**Veliko podjetje.** Organizacija platforme za škodne zahtevke velike
zavarovalnice je na podlagi poročil o hitrosti sprintov verjela, da večinoma
dostavlja nove funkcije. Prva vaja mapiranja toka vrednosti in razvrščanja
elementov je pokazala, da delo z dolgom in tveganji, veliko od tega
nedokumentiran tehnični dolg desetletje starega osrednjega sistema, v resnici
porabi skoraj polovico vse inženirske zmogljivosti, česar prejšnja poročila niso
pokazala, ker je bilo to delo vedno zloženo v splošne »inženirske naloge«.
Predstavitev te delitve izvršnemu odboru je prvič v zgodovini platforme
zagotovila namenski proračun za zmanjševanje dolga, namesto da bi delo z dolgom
še naprej tiho tekmovalo z vsako zahtevo po funkciji.

**Javna uprava.** Oddelek za digitalne storitve državne davčne uprave je z
mapiranjem toka vrednosti ugotavljal, zakaj je osrednja funkcija za državljane
kljub stalnemu zaključevanju sprintov več kot leto dni »v teku«. Mapa je
pokazala, da tok vrednosti v resnici sega čez pet ločenih ekip s tremi
predajami, ki jih organigram ne odraža, razvrstitev elementov toka pa, da je
dejanski inženirski čas funkcije majhen del skupnega časa toka, preostalo pa
požrejo zamude ob predajah med ekipami, ki jih metrike nobene posamezne ekipe
ne morejo videti. Oddelek se je za to produktno linijo preuredil okoli toka
vrednosti namesto organigrama in v dveh četrtletjih bistveno skrajšal čas toka.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos uvedbe okvira Flow je obranljiv, poslovno berljiv odgovor na vprašanje, na
katero metrike cevovoda ne morejo: ali je inženirska zmogljivost razporejena
tako, kot vodstvo verjame. Zgornji zavarovalniški primer, ko se pokaže, da gre
skoraj polovica zmogljivosti v prej neviden dolg, je pogost vzorec, ko
organizacija svoje delo pošteno razvrsti, ta vidnost pa redno odklene naložbo,
kakršne nejasna prošnja »potrebujemo več časa za tehnični dolg« nikoli ne bi.

Skupni stroški lastništva so zbrani na dveh mestih: začetna vaja mapiranja toka
vrednosti, ki za pošteno izvedbo zahteva resničen čas moderiranja, in
integracija orodij, potrebna za ažurnost podatkov o elementih brez ročnega
vzdrževanja. Oba stroška sta ob dobri izvedbi enkratna ali nizkovzdrževalna,
zato je okvir veliko ceneje vzdrževati kot sprejeti.

## Protivzorci in pasti

- **Mapiranje toka vrednosti kot enkratna delavnica, ki se nikoli ne preveri:**
  mapa zastara, ko se organizacija spremeni, metrika nad zastarelo mapo pa meri
  napačno stvar.
- **Gradnja vzporednega, ročno vzdrževanega sistema za elemente toka:** pod
  resnično obremenitvijo hitro propade; raje integrirajte v obstoječa orodja.
- **Razvrščanje elementov toka za nazaj namesto ob vstopu:** vektor
  izigravanja v središču te teme. Pod dostavnim pritiskom lahko ekipa dolg ali
  tveganje naknadno tiho preimenuje v funkcije, da je deležnikom, ki vidijo le
  graf porazdelitve toka, videti produktivnejša, ne da bi kdo kdaj sprejel
  izrecno, vidno odločitev. Varovalo je razvrščanje ob vstopu, preden je izid
  znan, in občasna revizija vzorca razvrščenih elementov glede na to, kaj je
  sprememba v resnici naredila, ista revizijska disciplina, ki jo tema 1.2
  zahteva pri vsaki metriki v tej knjigi.
- **Metrike toka ostanejo samo v inženirstvu:** odpove se glavni prednosti
  okvira, skupnemu besednjaku s poslovnimi deležniki.
- **Mapiranje organigrama namesto dejanskega toka vrednosti:** skrije predaje
  med ekipami, ki so pogosto največji vir zamud.
- **Uvedba okvira po vsej organizaciji pred potrditvijo na enem toku
  vrednosti:** tvega veliko naložbo v metrike, ki jim nihče ne zaupa, ker
  točnost mape ni bila potrjena.

## Model zrelosti

- **Raven 1, Začetek:** Mapa toka vrednosti ne obstaja; delo se spremlja kot
  splošne naloge brez razvrstitve elementov toka.
- **Raven 2, Razvoj:** En tok vrednosti je zarisan in elementi toka se
  neformalno razvrščajo, a sledenje je ročno in nedosledno.
- **Raven 3, Standardizacija:** Razvrščanje elementov toka je vgrajeno v
  obstoječa orodja in dosledno uporabljeno ob vstopu v glavnih tokovih
  vrednosti.
- **Raven 4, Upravljanje:** Porazdelitev toka se redno pregleduje s poslovnimi
  deležniki, mape tokov vrednosti pa se ob spremembah dejavno posodabljajo.
- **Raven 5, Orkestracija:** Organizacija inženirske naložbe premišljeno
  razporeja med tokove vrednosti na podlagi podatkov o toku in lahko pokaže
  konkretne strateške odločitve, proračun za zmanjševanje dolga, preureditev
  ekip, sprejete, ker je okvir naredil viden prej neviden kompromis.

## Ideje za razpravo

1. Bi lahko danes brez ugibanja narisali natančno mapo toka vrednosti za naš glavni produkt?
2. Kolikšen odstotek zmogljivosti prejšnjega četrtletja bi poštena razvrstitev pripisala dolgu in tveganjem v primerjavi s funkcijami?
3. Ali naše metrike toka trenutno dosežejo poslovne deležnike ali ostanejo v inženirstvu?
4. Katera je največja predaja med ekipami v našem toku vrednosti, ki je organigram ne odraža?

## Ključne ugotovitve

- **Okvir Flow** iz knjige *Project to Product* Mika Kerstena meri, kakšna
  vrednost potuje po cevovodu dostave, ne le, kako hitro cevovod teče.
- Enota merjenja okvira je **tok vrednosti**, ne ekipa ali cevovod, pošteno
  mapiranje pa pride pred vsako instrumentacijo.
- **Razvrščanje elementov toka ob vstopu, ne za nazaj**, je varovalo pred
  osrednjim vektorjem izigravanja te teme: tihim preimenovanjem dolga ali
  tveganja v funkcije.
- **Metrike toka povežite z obstoječimi orodji**, Jira, Azure DevOps, GitHub,
  namesto z vzporednim ročnim sistemom, ki ne preživi resnične obremenitve.
- Podatke o toku predstavite **neposredno poslovnim deležnikom**; ta pogovor,
  ne notranja inženirska plošča, je glavna prednost okvira pred metrikami samo
  cevovoda.

## Viri in nadaljnje branje

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of
  Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to
  Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
