# 9.1 Slovar pojmov

Definicije izrazov in kratic, uporabljenih v knjigi. Vsak vnos navaja temo, v
kateri je izraz poglobljeno uveden.

**Ciklomatska zapletenost (cyclomatic complexity).** Štetje neodvisnih poti
skozi nadzorni tok kosa kode, ki ga je leta 1976 uvedel Thomas J. McCabe. Glej
temo 4.1.

**CVSS (Common Vulnerability Scoring System).** Standardizirana lestvica za
ocenjevanje resnosti varnostne ranljivosti. Glej temo 6.4.

**Cycle time.** Notranja razčlenitev lead time na faze: kodiranje, pregled,
testiranje in uvajanje. Glej temo 2.6.

**Čas obdelave (process time, PT).** Dejanski čas neposrednega dela na eni
enoti, ločen od časa čakanja, iz klasičnega vitkega preslikovanja toka
vrednosti. Glej temo 2.8.

**Čas toka (flow time).** Skupni pretečeni čas od vstopa elementa toka v tok
vrednosti do dostave, ki zajema ves tok vrednosti, ne le inženiringa. Glej
temo 2.4.

**Delo v teku (work in process, WIP).** Število enot, na katerih se v ekipi
ali sistemu dejavno dela v danem trenutku. Glej temo 2.5.

**DevEx (izkušnja razvijalcev, developer experience).** Širši, sorodni okvir k
SPACE, organiziran okoli povratnih zank, kognitivne obremenitve in stanja
toka. Glej temo 3.7.

**Drevo metrik (metric tree).** Zgradba, ki povezuje najvišjo metriko izida
navzdol prek njenih gonil do operativnih metrik v lasti posameznih ekip. Glej
temo 1.3.

**Ekonomika na enoto (unit economics).** Strošek, izražen na smiselno enoto
dostavljene vrednosti (na stranko, na transakcijo), namesto kot nepregledna
skupna vsota. Glej temo 5.4.

**Element toka (flow item).** Delovna enota okvira Flow: funkcija, napaka,
tveganje ali dolg, razvrščen ob sprejemu. Glej temo 2.2.

**Faktor avtobusa (bus factor).** Število ljudi, ki bi morali postati
nedosegljivi, preden sistem ali kos znanja postane nevzdržljiv. Faktor
avtobusa ena je resno tveganje. Glej temo 3.5.

**FinOps.** Disciplina vnašanja finančne odgovornosti v spremenljivo porabo za
oblačno infrastrukturo. Glej temo 5.4.

**Goodhartov zakon (Goodhart's law).** Načelo, da mera, ki postane cilj,
preneha biti dobra mera. Osrednja, vodilna zamisel te knjige. Glej temo 1.2.

**Hitrost toka (flow velocity).** Število elementov toka, dokončanih v danem
obdobju, mera pretočnosti v okviru Flow. Glej temo 2.3.

**Kontrolni diagram (control chart).** Graf, ki kaže običajni razpon nihanja
metrike skozi čas in služi za ločevanje pravega premika od običajnega šuma.
Glej temo 1.6.

**Kumulativni donos (rolled throughput yield).** Zmnožek vrednosti odstotka
popolnega in točnega vseh faz toka vrednosti, ki razkrije, kako se predelave
kopičijo po večfaznem cevovodu. Glej temo 2.8.

**Lead time za spremembe (lead time for changes).** Čas od prvega commita
spremembe kode do njenega uspešnega uvajanja v produkcijo. Ena od štirih
metrik DORA. Glej temo 2.10.

**Littlov zakon (Little's law).** Dokaz, da je povprečno število enot v
stabilni vrsti enako povprečni stopnji prihodov, pomnoženi s povprečnim časom,
ki ga enota preživi v sistemu. Pri dostavi: delo v teku je enako stopnji
prihodov krat cycle time. Glej temo 2.7.

**Metrika dejavnosti (activity metric).** Štetje inženirskega gibanja
(commitov, pull requestov, vrstic kode), ki meri obseg, ne vrednosti. Glej
temo 3.4.

**Metrika severnica (north-star metric).** Edina mera, ki najbolje zajame
osrednjo vrednost, ki jo organizacija zagotavlja, na vrhu drevesa metrik. Glej
temo 1.3.

**Metrika varovala (guardrail metric).** Parna protimetrika, ki se ne sme
poslabšati, ko se spodbujena metrika izboljšuje, zasnovana za ujetje
izigravanja. Glej temo 1.2.

**Metrike DORA (DORA metrics).** Štiri metrike programa DevOps Research and
Assessment: pogostost uvajanja, lead time za spremembe, stopnja neuspešnih
sprememb in čas okrevanja po neuspelem uvajanju. Glej temo 2.10.

**MTTA (mean time to acknowledge).** Čas od obvestila o incidentu do trenutka,
ko nekdo prevzame odziv. Glej temo 6.2.

**MTTD (mean time to detect).** Čas od dejanskega začetka incidenta do
trenutka, ko nekdo opazi, da se je zgodil. Glej temo 6.2.

**MTTR (mean time to recovery / mean time to resolve).** Čas do popolne
obnovitve storitve po odpovedi. Uporablja se tako pri odpovedih zaradi uvajanj
(tema 2.10) kot pri splošnih incidentih (tema 6.2).

**Mutacijsko testiranje (mutation testing).** Tehnika, ki v kodo namerno vnaša
majhne, umetne napake, da preveri, ali jih testni nabor res ujame, kot
dopolnilo pokritosti. Glej temo 4.2.

**Nečimrna metrika (vanity metric).** Metrika, ki zanesljivo raste, je videti
impresivno in ne spremeni nobene odločitve. Glej temo 1.1.

**Obremenitev toka (flow load).** Skupno število elementov toka, ki so
trenutno aktivni ali čakajo v toku vrednosti, ime okvira Flow za delo v teku.
Glej temo 2.4.

**Odstotek popolnega in točnega (percent complete and accurate, %C/A).**
Odstotek enot, ki jih ekipa v nadaljevanju lahko obdela brez predelav, iz
klasičnega vitkega preslikovanja toka vrednosti. Glej temo 2.8.

**Okvir Flow (Flow Framework).** Vodstveni model Mika Kerstena, ki dostavo
programja obravnava kot tok vrednosti in ga meri s štirimi vrstami elementov
toka in petimi metrikami toka. Glej temo 2.1.

**Okvir SPACE (SPACE framework).** Petrazsežnostni okvir produktivnosti
razvijalcev: zadovoljstvo in dobro počutje, uspešnost, dejavnost, komunikacija
in sodelovanje ter učinkovitost in tok. Glej temo 3.1.

**Pogostost uvajanja (deployment frequency).** Kako pogosto ekipa uspešno izda
v produkcijo. Ena od štirih metrik DORA. Glej temo 2.10.

**Porazdelitev toka (flow distribution).** Delež dokončanih elementov toka, ki
pripada vsaki vrsti elementa toka v danem obdobju. Glej temo 2.3.

**Proračun napak (error budget).** Dovoljeni primanjkljaj med ciljem ravni
storitve in 100-odstotno zanesljivostjo, obravnavan kot vir za porabo. Glej
temo 6.1.

**ROI (donos naložbe, return on investment).** Finančni donos pobude glede na
njen strošek, tu zgrajen na dokumentiranih dokazih o stroških in izidih
namesto na predpostavkah. Glej temo 5.5.

**SLI (kazalnik ravni storitve, service level indicator).** Neposredno merjeni
signal zdravja storitve, na primer zakasnitev ali stopnja napak. Glej temo
6.1.

**SLO (cilj ravni storitve, service level objective).** Ciljni razpon
kazalnika ravni storitve. Glej temo 6.1.

**SRE (inženiring zanesljivosti, site reliability engineering).** Disciplina,
ki so jo začeli pri Googlu, uporabe pristopov programskega inženirstva pri
delovanju in zanesljivosti. Glej temo 6.1.

**Stopnja neuspešnih sprememb (change failure rate).** Odstotek uvajanj, ki
povzročijo odpoved v produkciji, ki zahteva popravilo. Ena od štirih metrik
DORA. Glej temo 2.10.

**Takt time.** Najdaljši sprejemljivi čas za dokončanje enote dela, da se
natančno ujame povpraševanje strank, iz klasičnega vitkega preslikovanja toka
vrednosti. Glej temo 2.8.

**TCO (skupni stroški lastništva, total cost of ownership).** Celotni strošek
pobude ali sistema v vsej življenjski dobi, vključno s tekočim vzdrževanjem in
infrastrukturo, ne le začetnim stroškom. Glej temo 5.5.

**Tehnični dolg (technical debt).** Nakopičeni strošek preteklih bližnjic v
kodni bazi, metafora za obvladljiv kompromis, ne sramotna skrivnost. Glej temo
4.5.

**Telemetrija izidov (outcome telemetry).** Neprekinjeno, instrumentirano
merjenje pravih izidov namesto dejavnosti ali izložka. Glej temo 7.4.

**Teorija čakalnih vrst (queueing theory).** Matematično preučevanje čakalnih
vrst, uporabljeno pri cevovodih dostave za pojasnilo, kako delo v teku,
stopnja prihodov in zasedenost določajo čakalni čas. Glej temo 2.7.

**Tok vrednosti (value stream).** Celotno zaporedje dejavnosti, ki zamisel
spremeni v vrednost, ki jo stranka prejme, merska enota okvira Flow. Glej temo
2.1.

**Ubežna napaka (escaped defect).** Napaka, ki doseže produkcijo in prizadene
resničnega uporabnika, za razliko od napake, ujete pri pregledu ali
testiranju. Glej temo 5.1.

**Učinkovitost toka (flow efficiency).** Razmerje med aktivnim delovnim časom
in skupnim pretečenim časom kosa dela, ki potuje skozi cevovod dostave. Glej
temo 2.5.

**Vroča točka (hotspot).** Datoteka ali modul, ki se hkrati pogosto spreminja
(veliko spreminjanja) in je zelo zapleten, prepoznan z analizo vročih točk.
Glej temo 4.3.

**Zasedenost (utilization).** Delež razpoložljive zmogljivosti vira, ki je
zaseden, izračunan kot stopnja prihodov, deljena s stopnjo strežbe. Čakalni
čas ob približevanju polni zmogljivosti raste strmo, ne postopno. Glej temo
2.7.
