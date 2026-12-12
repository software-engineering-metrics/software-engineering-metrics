# 2.2 Elementi toka: funkcije, napake, tveganja in dolg

## Pregled in motivacija

**Element toka** je enota dela okvira Flow in vsak sodi v natanko eno od štirih
vrst: **funkcije**, nova poslovna vrednost ali zmožnost, dostavljena stranki;
**napake**, popravki kakovosti za hrošče, ki jih najdejo uporabniki ali
testiranje; **tveganja**, delo za varnost, skladnost, zasebnost in upravljanje,
ki ščiti posel; in **dolg**,
[tehnični dolg](https://en.wikipedia.org/wiki/Technical_debt), arhitekturne
izboljšave in infrastrukturno delo, ki omogoča prihodnjo hitrost. Tema 2.1 je
uvedla okvir, ki mu te štiri kategorije pripadajo; ta tema se poglobi v
taksonomijo samo, ker kategorije prinesejo vrednost le, če ekipa delo vanje
razvršča pošteno in dosledno.

Določujoča lastnost elementov toka je, da je razporeditev med štirimi vrstami
**igra z ničelno vsoto**: v vsakem obdobju obstaja določena količina inženirske
zmogljivosti in vsaka ura za funkcijo je ura, ki ni porabljena za dolg, tveganja
ali napake. To ni novo dejstvo o dostavi programske opreme, vsak vodja ve, da je
zmogljivost omejena, večina organizacij pa nima doslednega, poštenega načina,
da vidi dejansko delitev. Hitrost sprintov šteje točke zgodb ne glede na vrsto;
izpraznjen zaostanek je videti enako, ne glede na to, ali je za njim nov postopek
nakupa ali trije meseci neuglednega varnostnega popravljanja. Elementi toka
obstajajo prav zato, da to nevidno delitev naredijo vidno.

Za velike ekipe ta vidnost spremeni naravo pogovora o virih. Namesto da vodja
inženirstva nekvantificirano trdi »potrebujemo več časa za tehnični dolg«,
razvrščanje elementov toka da dejansko številko, dolg je porabil 30 %
zmogljivosti prejšnjega četrtletja, o kateri se je mogoče pogovarjati, jo braniti
in namenoma prilagajati s poslovnimi deležniki. Velika podjetja z veliko
hkratnimi produktnimi linijami in javne agencije, ki tehtajo nove funkcije za
državljane proti tveganjem zastarelih sistemov, so na tako obranljiv,
kvantificiran kompromis vezani veliko bolj kot na zaseben, neformalen občutek,
»da porabimo preveč časa za vzdrževanje«.

## Ključna načela

- **Vsak element toka sodi v natanko eno vrsto.** Vsiljena enotna razvrstitev
  namesto mešane ali dvoumne je tisto, zaradi česar je taksonomija uporabna za
  zbirno poročanje.
- **Razporeditev ima ničelno vsoto, ne seštevalne.** Več zmogljivosti za funkcije
  v istem obdobju nujno pomeni manj za napake, tveganja in dolg.
- **Univerzalno zdrave porazdelitve ni.** Mlad produkt v fazi rasti naj se
  upravičeno nagiba k funkcijam; zrel sistem z resničnim tehničnim tveganjem pa
  k dolgu in tveganjem.
- **Delo z dolgom in tveganji je brez te discipline kronično premalo
  poročano.** Navadno se dogaja tiho, vsrkano v splošne »inženirske naloge«,
  dokler ga razvrščanje ne prisili na plan.
- **Kakovost razvrščanja določa vso vrednost taksonomije.** Nedosledno ali za
  nazaj izigrana taksonomija daje številke, ki dejavno zavajajo namesto
  obveščajo.

## Priporočila

### Vsak element razvrstite ob vstopu po zapisani definiciji vsake vrste

Dogovorite se za jedrnato, zapisano definicijo, kaj v vašem okolju šteje za
funkcijo, napako, tveganje in dolg, in zahtevajte, da se vsako novo delo po njej
razvrsti v trenutku, ko vstopi v tok vrednosti, ne po zaključku. Vnaprej
dogovorjena definicija se upira skušnjavi razvrščanja za nazaj po tem, kako je
delo nazadnje videti, kar je prav tveganje izigravanja, ki ga ta tema neposredno
imenuje spodaj.

### Porazdelitev toka poročajte kot trend, ne kot posamezen posnetek

Porazdelitev enega obdobja pove manj kot trend čez več obdobij. Stalen odmik k
eni vrsti, funkcije rastejo, dolg pa se iz četrtletja v četrtletje tiho krči, je
veliko močnejši signal kot številka enega obdobja in navadno je prav to vzorec,
ki ga je vredno odpreti z deležniki, preden postane kriza.

### Ciljno porazdelitev določite namenoma s poslovnimi deležniki, ne le z inženirstvom

Skupaj s produktnim in poslovnim vodstvom se odločite, kakšna je zdrava
porazdelitev za trenutno fazo vašega toka vrednosti, in cilj občasno preverite,
namesto da privzeto zdrsne. Mlad produkt v rasti in zrel sistem v fazi
stabilnosti imata upravičeno različna zdrava cilja, cilj sam pa naj bo
dogovorjena poslovna odločitev, ne nekaj, o čemer inženirstvo tiho odloči samo.

### Razvrstitve elementov toka preverite z neodvisnimi dokazi

Porazdelitev toka občasno primerjajte z metrikami, ki niso odvisne od lastne
razvrstitve: stopnjo ubežnih napak (tema 5.1), merjenjem tehničnega dolga (tema
4.5) in metrikami upravljanja ranljivosti (tema 6.4). Če napake ali ranljivosti
naraščajo, deleži »napak« in »tveganj« pa ostajajo ravni ali se krčijo, je to
neskladje najjasnejši signal, da se je razvrščanje odmaknilo od resničnosti.

### Posebej pazite na vzorec tovarne funkcij

Ko porazdelitev toka kaže, da funkcije iz četrtletja v četrtletje porabljajo
skoraj vso zmogljivost, delo z dolgom in tveganji pa nikoli ne preseže
simboličnega deleža, ta vzorec (včasih imenovan »tovarna funkcij«) navadno
pomeni, da dolg in tveganja ostajajo brez zmogljivosti, ne da sistem res ne
potrebuje vzdrževanja. Vzorec je kratkoročno udoben in dolgoročno drag in se
nazadnje pokaže kot kriza kakovosti ali varnosti, ki pride brez opozorila na
grafu porazdelitve, ker osnovno kopičenje nikoli ni bilo vidno.

## Kompromisi: prednosti in slabosti

| Pristop | Prednosti | Slabosti |
| --- | --- | --- |
| Brez formalnega razvrščanja (splošen zaostanek) | Brez procesne režije | Dolg, tveganja in napake ostanejo nevidni; odločitve o virih je težko braniti |
| Razvrščanje v štiri vrste elementov toka | Razporeditev zmogljivosti naredi vidno in predmet pogajanj z deležniki | Zahteva disciplino ob vstopu in zapisano, dogovorjeno definicijo vsake vrste |
| Drobnejše razvrščanje (veliko podvrst) | Več diagnostičnih podrobnosti | Več dela z razvrščanjem; več številk za razlago deležnikom |
| Razvrščanje za nazaj | Lažje uvesti, brez spremembe postopka vnaprej | Močno izpostavljeno izigravanju; razvrstitev zdrsne k temu, kar je videti najbolje |

Osrednja napetost je **disciplina razvrščanja proti procesni režiji**.
Štirivrstna taksonomija je namerno groba, dovolj groba, da razvrščanje elementa
traja sekunde, ne razprave, a ta grobost drži le, če se disciplina razvrščanja ob
vstopu po zapisani definiciji res vzdržuje. Napetost razrešite tako, da
taksonomijo ohranite natanko tako preprosto, štiri vrste, nič več, in vsako
dodatno strogost vložite v revizijski korak (preverjanje z neodvisnimi dokazi)
namesto v zapletenejšo shemo, ki pod resnično obremenitvijo propade.

## Vprašanja za razpravo z ekipo

1. **Če bi razvrstili vse, kar je naša ekipa dostavila prejšnje četrtletje,
   kakšna bi bila dejanska delitev med funkcije, napake, tveganja in dolg in ali
   bi presenetila deležnike?** Večina ekip te vaje nikoli ni pošteno opravila.
   Poskusite z resničnimi podatki, preden predpostavite, da odgovor že poznate.

2. **Ali imamo zapisano, dogovorjeno definicijo, kaj v našem okolju šteje za
   funkcijo v primerjavi z dolgom in tveganjem, ali je razvrstitev odvisna od
   tega, kdo trenutno označuje nalogo?** Neformalna, nedosledna definicija daje
   številke, ki so videti natančne, a med obdobji niso zares primerljive.

3. **Se je naša porazdelitev toka kdaj stalno odmikala k eni vrsti, ne da bi se
   kdo tako namenoma odločil?** Počasen odmik je po obdobjih lahko spregledati,
   na grafu trenda pa je očiten. Potegnite več obdobij podatkov, če jih imate,
   in vzorec pošteno poiščite.

4. **Kakšna bi bila zdrava porazdelitev toka za trenutno fazo našega produkta in
   ali smo se o cilju res dogovorili s poslovnimi deležniki?** Večina
   organizacij tega cilja nikoli ni izrekla, zato ni skupne podlage, da bi
   opazili, kdaj dejanska porazdelitev od njega odstopa.

5. **Ali se naša porazdelitev toka ujema z neodvisnimi dokazi, kot sta stopnja
   ubežnih napak ali število odprtih ranljivosti, ali je neskladje, vredno
   preiskave?** Neskladje je najjasnejši znak, da se je razvrščanje odmaknilo od
   tega, kar delo v resnici je.

6. **Bi lahko kdo v ekipi pod dostavnim pritiskom tiho preimenoval element dolga
   ali tveganja v funkcijo in ali bi to trenutno opazili?** To je osrednje
   tveganje izigravanja teme, neposredno povedano. Pogovorite se, ali bi ga vaš
   postopek res ujel, ne le, ali bi kdo to naredil namenoma.

## Pogled po sektorjih

**Startup.** Formalno razvrščanje se zdi režija, ko vsa ekipa že ve, na čem kdo
dela. Koristen minimum v tem obsegu je preprosto glasno poimenovati štiri
kategorije pri načrtovanju, da dolg in tveganja niso tiho odrinjeni vsakič, ko
rok za funkcijo ustvari pritisk, vzorec, ki se slabo kopiči, ko koda in ekipa
rasteta.

**Malo podjetje.** Eno polje po meri ali oznaka v obstoječem orodju za sledenje
zadošča za zajem vrste elementa toka brez namenske naložbe v orodja. Disciplina
doslednega razvrščanja ob vstopu šteje veliko več kot prefinjenost orodij.

**Veliko podjetje.** Tu razvrščanje elementov toka vrednost res prinese, ker
velika organizacija z veliko hkratnimi tokovi vrednosti nima drugega
zanesljivega zbirnega načina, da vidi, kako je zmogljivost v resnici razdeljena
med funkcije, napake, tveganja in dolg. Vlagajte v razvrščanje, vgrajeno v
orodja, in občasno preverjanje z neodvisnimi dokazi; ročno priložnostno
razvrščanje ne preživi resničnega obsega.

**Javna uprava.** Porazdelitev toka vodji tehnologije v javni upravi da
obranljiv, kvantificiran odgovor na vprašanje, zakaj ne dostavljamo več novih
funkcij za državljane, kadar je pošten odgovor, da breme tveganj in dolga
zastarelega sistema porablja resničen, upravičen delež zmogljivosti. Izrecen in
dogovorjen kompromis namesto tihega vsrkavanja navadno ustvari več zaupanja pri
nadzornih organih kot nekvantificiran klic na »tehnično nujo«.

## Primeri

**Veliko podjetje.** Ekipa platforme za spletno trgovino velikega trgovca je na
podlagi hitrosti sprintov verjela, da dostavlja stalen tok funkcij. Prva poštena
razvrstitev je pokazala, da »funkcije« v resnici pomenijo le 40 % opravljenega
dela, dolg, večinoma vezan na zastarel nakupni sistem, pa porablja skoraj
tretjino zmogljivosti, ne da bi ga v kakem prejšnjem poročilu tako poimenovali.
Predstavitev te delitve produktnemu vodstvu ob naraščajoči stopnji ubežnih
napak, ki je breme dolga potrdila, je zagotovila namenski proračun za
posodobitev, za katerega je ekipa s samimi kvalitativnimi argumenti dve leti
neuspešno prosila.

**Javna uprava.** Ekipa za digitalno izdajanje dovoljenj državne agencije za
motorna vozila je po javnem izpadu, ki je pritegnil pozornost na stabilnost
sistema, prvič razvrstila zaostanek. Vaja je pokazala, da se je delo s
»tveganji«, predvsem varnostno popravljanje, ki so ga večkrat odrinile vidne
funkcije za državljane, v preteklem letu skrčilo pod 5 % zmogljivosti, vzorec,
ki v standardnem poročanju ekipe nikoli ni bil viden. Vodstvo agencije je
ugotovitev uporabilo za uvedbo najmanjšega deleža dela s tveganji v prihodnje,
podprtega s podatki o porazdelitvi toka namesto zgolj s splošno izjavo o
politiki.

## Poslovna utemeljitev: motivi, ROI in TCO

Donos razvrščanja elementov toka je obranljiva, kvantificirana podlaga za
odločitve o virih, ki so jih prej zagovarjali kvalitativno in jih je pogosto
premagalo delo, ki je bilo deležnikom najbolj vidno. Zgornji maloprodajni
primer, ko proračun za posodobitev zagotovijo dejanski podatki o zmogljivosti
namesto splošnega klica, je vzorec, ki ga ta disciplina zanesljivo prinese:
konkretno številko je veliko težje odpraviti kot splošen vtis, »da potrebujemo
več časa za vzdrževanje«.

Skupni stroški lastništva so nizki, ko sta taksonomija in definicije
dogovorjene: razvrščanje ob vstopu doda sekunde, ne pomembnega procesnega
bremena, potrebna integracija orodij pa je navadno eno polje ali oznaka.
Resnični tekoči strošek je disciplina vzdrževanja poštenega razvrščanja pod
dostavnim pritiskom, zato je občasno preverjanje z neodvisnimi dokazi enako
pomembno kot začetna uvedba.

## Protivzorci in pasti

- **Razvrščanje dela za nazaj, ko je izid znan:** vektor izigravanja v središču
  te teme. Pod dostavnim pritiskom lahko ekipa dolg ali tveganje naknadno tiho
  označi kot funkcijo ali dvoumen element zaokroži k vrsti, ki je na grafu videti
  bolje, ne da bi bila katerakoli posamezna odločitev sama videti nepoštena.
  Varovalo je razvrščanje ob vstopu po zapisani definiciji skupaj z občasnimi
  revizijami, ki porazdelitev toka primerjajo z neodvisnimi dokazi, kot sta
  stopnja ubežnih napak (tema 5.1) in metrike ranljivosti (tema 6.4), ista
  disciplina revizije z neodvisnimi dokazi, ki jo tema 1.2 zahteva pri vsaki
  metriki v tej knjigi.
- **Dopuščanje, da funkcije dosledno vsrkajo skoraj vso zmogljivost (vzorec
  tovarne funkcij):** delo z dolgom in tveganji tiho strada, dokler ne izbruhne
  kot kriza.
- **Obravnavanje porazdelitve enega obdobja kot celotne slike:** spregleda
  počasni kumulativni odmik, ki ga pogled trenda jasno razkrije.
- **Določanje ciljne porazdelitve brez poslovnih deležnikov:** odpove se glavni
  vrednosti okvira, skupnemu, dogovorjenemu razumevanju kompromisa.
- **Nedosledna ali nedokumentirana definicija vrste:** daje številke, ki so videti
  natančne, a skozi čas niso zares primerljive.
- **Pretirana taksonomija z veliko podvrstami:** doda režijo, ki razje
  disciplino, ne da bi dodala sorazmeren vpogled.

## Model zrelosti

- **Raven 1, Začetek:** Delo se spremlja splošno, brez razvrščanja elementov
  toka; dolg in tveganja so v poročanju nevidni.
- **Raven 2, Razvoj:** Nekatere ekipe neformalno razvrščajo elemente toka, a
  definicije so nedosledne in razvrščanje se pogosto dogaja za nazaj.
- **Raven 3, Standardizacija:** Vse ekipe razvrščajo ob vstopu po skupni zapisani
  definiciji, porazdelitev toka pa se spremlja kot trend.
- **Raven 4, Upravljanje:** Porazdelitev toka se občasno preverja z neodvisnimi
  dokazi, ciljne porazdelitve pa se namenoma določajo s poslovnimi deležniki.
- **Raven 5, Orkestracija:** Podatki o elementih toka neposredno informirajo
  odločitve o virih in naložbah po vsej organizaciji, vodstvo pa lahko pokaže
  konkretne odločitve, sprejete, ker je razvrščanje prej neviden kompromis
  naredilo izrecen.

## Ideje za razpravo

1. Kaj bi pokazala poštena razdelitev elementov toka za delo prejšnjega četrtletja in ali bi koga presenetila?
2. Imamo zapisano definicijo vsake od štirih vrst ali je razvrstitev odvisna od tega, kdo delo označuje?
3. Se je naša porazdelitev toka kdaj odmikala k eni vrsti brez namerne odločitve?
4. S katerimi neodvisnimi dokazi bi porazdelitev toka lahko danes preverili?

## Ključne ugotovitve

- **Element toka** sodi v natanko eno od štirih vrst, funkcije, napake, tveganja
  ali dolg, razporeditev zmogljivosti med njimi pa ima **ničelno vsoto**.
- **Univerzalno zdrave porazdelitve ni**; prava mešanica je odvisna od faze
  produkta in naj bo namerno dogovorjen cilj s poslovnimi deležniki.
- Osrednji vektor izigravanja je **razvrščanje za nazaj**, tiho preimenovanje
  dolga ali tveganja v funkcijo; varovalo je razvrščanje ob vstopu in občasne
  revizije z neodvisnimi dokazi.
- Posebej pazite na **vzorec tovarne funkcij**, funkcije dosledno vsrkajo skoraj
  vso zmogljivost, delo z dolgom in tveganji pa strada, dokler ne izbruhne kot
  kriza.
- Porazdelitev toka je najvrednejša kot **trend**, največ pa prinese, ko jo
  delite neposredno s poslovnimi deležniki.

## Viri in nadaljnje branje

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow:
  Second Generation Lean Product Development*. Celeritas Publishing, 2009.
