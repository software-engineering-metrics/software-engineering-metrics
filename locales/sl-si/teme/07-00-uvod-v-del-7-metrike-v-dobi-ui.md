# 7.0 Uvod v del 7: Metrike v dobi UI

Vsaka metrika v tej knjigi doslej je bila zgrajena za svet, v katerem je bilo
pisanje kode redek, naporen vir. Orodja generativne UI so to premiso spremenila
hitreje, kot so ji sledile metrike večine organizacij. Ko lahko orodje v
sekundah ustvari verjetno videti pull request, več metrik, ki jih knjiga
obravnava v prejšnjih delih, najbolj neposredno štetje dejavnosti (tema 3.4), v
pravi meri pa tudi surova pogostost uvajanja (tema 2.10) in celo pokritost s
testi (tema 4.2), če se zasledujejo neprevidno, preneha meriti, kar je merilo.
Ta del obstaja, ker program metrik, ki tega premika izrecno ne upošteva, tvega,
da samozavestno poroča številke, ki so tiho izgubile pomen ali, še huje, so
dejavno protiučinkovite.

Štiri teme tega dela sledijo namernemu loku. Tema 7.1 premik neposredno poimenuje
in pojasni, zakaj je to sprememba paradigme, ne postopna prilagoditev. Tema 7.2
obravnava, kako v resnici meriti, ali razvoj ob pomoči UI pomaga, z disciplino
izidov pred izložki, ki jo je knjiga vzpostavila že na začetku s temo 1.3. Tema
7.3 imenuje nova konkretna tveganja, ki jih premik prinaša: metrike, ki se
napihnejo brez ustrezne vrednosti, in redčenje kakovosti, ki prehiteva trenutno
zmožnost panoge, da ga zazna. Tema 7.4 del sklene z odgovorom knjige na ves
premik: namernim zasukom k telemetriji izidov kot metrikam, ki štejejo največ,
prav zato, ker obseg izložka, kot ta del trdi ves čas, sploh nikoli ni bil prava
stvar za optimiziranje, generativna UI pa je to resnico preprosto naredila
nemogočo za nadaljnje prezrtje.

Za velike ekipe je ta del nujen, ne špekulativen. Velika podjetja, ki v obsegu
uvajajo programerske pomočnike z UI, morajo hitro vedeti, ali njihove obstoječe
metrike še pomenijo, kar mislijo; javne organizacije, ki se uvajanja UI pogosto
lotevajo previdneje, a se soočajo z istim osnovnim premikom orodij v širši
panogi, iz katere zaposlujejo in s katero se primerjajo, potrebujejo smernice
tega dela za pravilno razlago panožnih primerjalnih meril, ko se ta sama
premikajo pod istim pritiskom.

## Teme v tem delu

- **7.1 Premik paradigme generativne UI:** Zakaj je to temeljna sprememba tega,
  kar več obstoječih metrik meri, ne le novo orodje v škatli.
- **7.2 Merjenje razvoja programja ob pomoči UI:** Kako meriti, ali pomoč UI
  dejansko pomaga, s podatki o izidih namesto z obsegom izložka.
- **7.3 Tveganja napihovanja metrik in redčenja kakovosti:** Nova konkretna
  tveganja izigravanja in kakovosti, ki jih premik prinaša, in kako se pred njimi
  zaščititi.
- **7.4 Telemetrija izidov kot nova severnica:** Odgovor knjige na ves premik:
  nameren, trajen zasuk k metrikam izidov, ko izložek postane poceni.

## Kako se te teme povezujejo

Tema 7.1 vzpostavi, zakaj ta del sploh obstaja; tema 7.2 da praktične napotke za
merjenje, ki jih premik zahteva; tema 7.3 imenuje konkretne načine odpovedi, pred
katerimi se mora organizacija varovati ob sprejemanju razvoja ob pomoči UI; tema
7.4 pa lekcijo posploši v trajno načelo, ki preživi vsako posamezno orodje ali
ponudnika. Ta del je manj samostojna družina metrik, kot so deli 2 do 6, ki
vsak pokrivajo ločeno področje, in bolj leča, uporabljena nazaj na vso knjigo:
metrike dejavnosti, izložka in celo nekatere metrike izidov vsake prejšnje teme
je treba ob uveljavljanju razvoja ob pomoči UI kot običajne, ne izjemne prakse,
znova preučiti skozi vprašanja tega dela.

Ta del se najneposredneje navezuje na načelo izidov pred izložki iz teme 1.3 in
na opozorilo pred metrikami dejavnosti iz teme 3.4, za kateri ta del velja, da sta
imeli ves čas prav, zdaj pa ju je tehnološki premik nujno dokazal, ker je njuno
nasprotje, merjenje po obsegu, postalo dejavno nevarno namesto le neoptimalno.
Postavi tudi temelj za praktične napotke dela 8 o gradnji programa metrik, ker je
treba nadzorno ploščo, zasnovano pred tem premikom, v luči tega, kar ta del
obravnava, namerno premisliti in ne le postopoma prilagajati.
