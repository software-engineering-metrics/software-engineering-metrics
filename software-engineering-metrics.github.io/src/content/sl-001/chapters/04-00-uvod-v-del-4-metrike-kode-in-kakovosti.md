# 4.0 Uvod v del 4: Metrike kode in kakovosti

Dela 2 in 3 sta merila, kako delo teče in kako se godi ljudem, ki ga ustvarjajo.
Ta del se obrne k izdelku samemu: kodi in temu, kaj vam metrika o njeni kakovosti
lahko pove in česa ne. Metrike kakovosti kode imajo najdaljšo zgodovino od vseh
družin metrik v tej knjigi, ciklomatična zapletenost sega v leto 1976, in temu
ustrezno najdaljšo zgodovino zlorab. Ta del to zgodovino jemlje resno: vsaka tema
ob res koristnem signalu navede konkreten, dobro dokumentiran način, kako se ta
signal izigra, ko postane cilj.

Rdeča nit teh šestih tem je, da nobena posamezna metrika kode sama ne zajame
kakovosti in da nekatere najbolj priljubljene ob osamljenem zasledovanju dejavno
zavajajo. Visok odstotek pokritosti s testi lahko obstaja ob testih, ki ne
preverijo ničesar smiselnega. Nizka ocena zapletenosti lahko obstaja ob kodi, ki
je tehnično preprosta, a vsebinsko neskladna. Teme tega dela zato svojo glavno
metriko parijo z dopolnilnim preverjanjem, ki ujame njeno posebno slepo pego:
zapletenost s kontekstom vzdržljivosti, pokritost z mutacijskim testiranjem,
spreminjanje z analizo vročih točk, statično analizo s človeško presojo in
tehnični dolg s prednostno sanacijo namesto z vedno večjim, zanemarjenim
zaostankom.

Za velike ekipe so metrike kode in kakovosti tisto, kar omogoča upravljanje
kodne zbirke, ki je prevelika, da bi jo kdo držal v glavi. Petčlanska ekipa se
lahko opre na skupno neizrečeno znanje, kateri deli sistema so krhki;
petstočlanska organizacija z desetinami storitev potrebuje instrumentirane
signale, da to krhkost sistematično najde. Velika podjetja in javne organizacije,
ki pogosto nosijo kodne zbirke, merjene v desetletjih namesto v letih, so na
metrike tega dela vezane pri določanju, kje bo omejena naložba v vzdrževanje
naredila največ dobrega.

## Teme v tem delu

- **4.1 Metrike zapletenosti kode:** Ciklomatična zapletenost in sorodnice, kaj v
  resnici napovedujejo in njihovo dobro dokumentirano tveganje izigravanja.
- **4.2 Pokritost s testi in učinkovitost testov:** Zakaj odstotek pokritosti sam
  pove manj, kot se zdi, in kako mutacijsko testiranje zapre vrzel.
- **4.3 Spreminjanje kode in analiza vročih točk:** Iskanje konkretnega majhnega
  deleža kodne zbirke, odgovornega za nesorazmeren delež napak in stroškov
  vzdrževanja.
- **4.4 Statična analiza in metrike smradov kode:** Avtomatizirani signali
  kakovosti kode, njihova resnična vrednost in meje ob človeški presoji.
- **4.5 Merjenje tehničnega dolga:** Kako nevidno, neformalno obravnavano
  obveznost spremeniti v viden, prednostno urejen, obvladljiv portfelj.
- **4.6 Metrike dokumentacije in znanja:** Merjenje, ali dokumentacija res
  pomaga, ne le, ali obstaja.

## Kako se te teme povezujejo

Teh šest tem gradi od najmanjše enote kode navzven. Tema 4.1 začne na ravni ene
funkcije ali metode; tema 4.2 vpraša, ali testi res preverijo vedenje te enote;
tema 4.3 se oddalji in poišče, katere datoteke in moduli v vsej kodni zbirki
zaslužijo pozornost najprej; tema 4.4 doda plast avtomatiziranih orodij, ki vse
to nenehno pregledujejo; tema 4.5 nakopičene ugotovitve vseh štirih spremeni v
upravljan, prednostno urejen zaostanek namesto razpršene, neobravnavane skrbi;
tema 4.6 pa del sklene z merjenjem, ali je znanje, potrebno za varno vzdrževanje
vsega tega, res dokumentirano in izsledljivo.

Ta del se neposredno navezuje na stabilnostne metrike dela 2: stopnja neuspešnih
sprememb (tema 2.10) je v veliki meri posledica kakovosti kode, ki jo ta del meri
prej v toku. Navezuje se tudi naprej na produktne metrike dela 5, ker je ubežne
napake (tema 5.1) pogosto mogoče izslediti natanko do vročih točk zapletenosti in
vrzeli v pokritosti, ki jih ta del razkrije, preden sploh pridejo v produkcijo.
