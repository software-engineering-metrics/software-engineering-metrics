# 4.1 Metriky zložitosti kódu

## Prehľad a motivácia

**[Cyklomatická zložitosť](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**,
ktorú v roku 1976 zaviedol Thomas J. McCabe, počíta počet nezávislých ciest v
riadení toku kusu kódu: každé `if`, cyklus a vetva počet zvyšujú. Takmer
päťdesiat rokov neskôr ostáva najpoužívanejšou metrikou zložitosti kódu popri
príbuzných ako kognitívna zložitosť (ktorá váži vnorené a ťažko sledovateľné
riadenie toku vyššie než pôvodný lineárny počet McCabeho) a hĺbka vnorenia.
Tieto metriky zdieľajú skutočný a overený poznatok: kód s viacerými
nezávislými cestami sa ťažšie úplne testuje, ťažšie sa o ňom uvažuje a podľa
desaťročí empirického výskumu merateľne častejšie obsahuje chyby.

Táto téma berie tento poznatok s plnou vážnosťou a s rovnakou vážnosťou
pristupuje aj k jeho hraniciam. Metriky zložitosti merajú jednu konkrétnu
vlastnosť kódu a kódová základňa môže byť podľa každej metriky zložitosti
jednoduchá a pritom zle navrhnutá, zle pomenovaná alebo pojmovo nesúrodá
spôsobmi, ktoré žiadny algoritmus počítajúci vetvy nezachytí. Naopak,
niektoré neredukovateľne zložité problémy si na správne riešenie naozaj
vyžadujú zložitý kód a tím pod tlakom minimalizovať skóre zložitosti môže
vytvoriť kód, ktorý skóruje dobre a pritom sa v skutočnosti chápe ťažšie,
pretože nevyhnutnú zložitosť rozptýli do viacerých súborov a vrstiev
nepriamosti, namiesto toho, aby ju zmenšil.

Pre veľké tímy si metriky zložitosti zarábajú na chlieb ako nástroj triedenia:
spôsob, ako medzi tisíckami súborov nájsť malú podmnožinu, ktorá sa najskôr
oplatí bližšie preskúmať, nie ako samostatný verdikt o kvalite kódu. Podniky a
štátne organizácie udržiavajúce kódové základne priveľké na to, aby ich niekto
celé prečítal, sa na túto triediacu funkciu spoliehajú pri usmerňovaní
vzácneho refaktoringu a revízií tam, kde prinesú najviac.

## Kľúčové zásady

- **Metriky zložitosti predpovedajú náročnosť testovania a výskyt chýb; kvalitu
  priamo nemerajú.** Berte ich ako jeden vstup, nie verdikt.
- **Skóre zložitosti je vystavené obchádzaniu cez zahmlievanie, nie len cez
  skutočné zjednodušenie.** Rozdelenie zložitosti do viacerých súborov môže
  skóre znížiť bez toho, aby sa kód stal zrozumiteľnejším.
- **Časť zložitosti je podstatná, nie náhodná.** Skutočne ťažký problém môže
  vyžadovať skutočne zložitý kód; cieľom je minimalizovať náhodnú zložitosť,
  nie paušálne odstrániť každú.
- **Metriky zložitosti používajte na triedenie, nie ako individuálny či tímový
  scorecard.** Ukazujú, kam sa pozrieť, nie koho obviniť.
- **Trend a odľahlé hodnoty majú väčší význam než akýkoľvek absolútny prah.**
  Rastúci trend či extrémna odľahlá hodnota sú použiteľnejšie než jediný
  tímový priemer.

## Odporúčania

### Metriky zložitosti používajte na triedenie revízií a refaktoringu

Spustite analýzu zložitosti v celej kódovej základni a podľa výsledkov určite,
kde sa bližšia ľudská revízia či investícia do refaktoringu vyplatí najviac:
funkcie alebo súbory so skóre ďaleko nad typickým rozsahom základne sú
najcennejšími miestami, kam sa pozrieť ako prvé. Toto triediace použitie,
hľadanie, kam sa pozrieť, je najobhájiteľnejšie a najcennejšie uplatnenie
metrík zložitosti, oveľa viac než ich použitie ako absolútnej brány
prejde/neprejde.

### Prahy nastavujte vzhľadom na vlastnú kódovú základňu, nie na univerzálne číslo

Absolútne prahy zložitosti nekriticky prevzaté z odvetvovej konvencie (bežne
citované pravidlo je skóre desať) môžu byť podľa domény priveľmi zhovievavé
alebo priveľmi prísne: parser alebo systém pravidiel môže mať legitímne vyššiu
základnú zložitosť než typická služba CRUD. Vlastné prahy kalibrujte podľa
skutočného rozloženia vo vašej základni a prekročenie berte ako podnet
pozrieť sa bližšie, nie ako automatické zlyhanie buildu, pokiaľ váš tím
vedome nezvolil túto prísnejšiu politiku s plným vedomím jej kompromisov.

### Sledujte obchádzanie cez dekompozíciu bez skutočného zjednodušenia

Najčastejší spôsob obchádzania skóre zložitosti je substitučný vzor z témy 1.2
uplatnený na túto konkrétnu metriku: rozdelenie jednej skutočne zložitej
funkcie na niekoľko menších, ktoré jednotlivo skórujú dobre, zatiaľ čo celý
systém ostáva rovnako ťažko zrozumiteľný alebo sa niekedy stáva ťažším,
pretože logika je teraz roztrúsená vo viacerých súboroch s väčšou
nepriamosťou medzi nimi. Metriky zložitosti spárujte s kvalitatívnou kontrolou,
či dekompozícia kód skutočne objasnila, alebo len presunula zložitosť tam, kde
ju metrika už nevidí.

### Skôr než zareagujete, odlíšte podstatnú zložitosť od náhodnej

Skôr než vysoké skóre zložitosti budete brať ako problém na opravu, opýtajte
sa, či podkladový problém naozaj vyžaduje toľko nezávislých ciest, logika
výpočtu daní má napríklad legitímne mnoho vetiev, alebo či zložitosť pochádza
z odstrániteľných príčin: hlboko vnorených podmienok, ktoré by sa dali
sploštiť, duplicitnej logiky, ktorá by sa dala zlúčiť, alebo nejasných hraníc
zodpovednosti, ktoré by sa dali prekresliť. Iba druhá kategória je skutočným
problémom kvality, ktorý by vás táto metrika mala viesť opraviť.

### Sledujte trend a odľahlé hodnoty, nie len snímkový priemer

Mierny pohyb priemerného skóre zložitosti za celú základňu je sám zriedka
použiteľný; prudký nárast zložitosti konkrétneho súboru po niekoľkých zmenách
alebo malý počet extrémnych odľahlých hodnôt v inak usporiadanej základni sú
oveľa užitočnejšie signály. Sledujte trend v čase aj chvost odľahlých hodnôt a
využívajte ich na spustenie konkrétneho cieleného skúmania namiesto širokej
nezameranej iniciatívy znižovania zložitosti.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Absolútny univerzálny prah | Jednoduchý, konzistentný, ľahko automatizovateľný | Ignoruje legitímne doménové rozdiely; dá sa obísť dekompozíciou |
| Prah relatívny voči kódovej základni | Lepšie kalibrovaný na skutočný kontext | Vyžaduje viac prípravy a pravidelnú rekalibráciu |
| Zložitosť ako automatická brána buildu | Vynucuje konzistenciu bez réžie ľudskej revízie | Môže zablokovať legitímne zložitý, ale dobre navrhnutý kód, alebo odmeniť zahmlenú dekompozíciu |
| Zložitosť ako triediaci signál pre ľudskú revíziu | Zachytí skutočné problémy kvality, ktoré by sama dekompozícia prehliadla | Vyžaduje viac času na ľudskú revíziu než plne automatizovaná brána |

Hlavným napätím je **automatizácia verzus úsudok**. Plne automatizovaná brána
zložitosti sa lacno vynucuje a je konzistentná, ale môže zablokovať legitímne
zložitý dobre navrhnutý kód aj odmeniť povrchnú dekompozíciu, ktorá obchádza
skóre bez skutočného zjednodušenia. Napätie vyriešte tak, že automatizovanou
analýzou zložitosti vynesiete kandidátov na revíziu a skutočný úsudok, či je
táto zložitosť podstatná alebo náhodná, či refaktoring naozaj objasnil, alebo
len presunul zložitosť, ponecháte ľudskému recenzentovi namiesto samotnej
tvrdej automatickej brány.

## Otázky na diskusiu s vaším tímom

1. **Sú naše prahy zložitosti kalibrované na skutočné rozloženie vo vlastnej
   kódovej základni, alebo nekriticky prevzaté zo všeobecnej odvetvovej
   konvencie?** Vytiahnite skutočné rozloženie zložitosti a overte, či
   súčasné prahy voči nemu dávajú zmysel, namiesto predpokladu, že bežne
   citované číslo platí univerzálne aj pre vašu doménu.

2. **Videli sme niekedy funkciu rozdelenú na niekoľko menších bez toho, aby
   sa výsledný kód naozaj stal zrozumiteľnejším?** Toto je najjasnejší
   príznak vzoru obchádzania cez dekompozíciu, pred ktorým táto téma varuje.
   Pozrite sa na nedávny refaktoring motivovaný prevažne skóre zložitosti a
   poctivo posúďte, či zlepšil skutočnú zrozumiteľnosť.

3. **Kde je v našej kódovej základni zložitosť podstatná pre problém a kde je
   náhodná a opraviteľná?** Prejdite najvyššie odľahlé hodnoty a výslovne ich
   roztrieďte do týchto dvoch kategórií, pretože iba druhá predstavuje
   skutočný a riešiteľný problém kvality.

4. **Používame metriky zložitosti na triedenie úsilia revízií, alebo ako
   tvrdú automatickú bránu bez ľudského úsudku?** Prediskutujte, či váš
   súčasný spôsob vynucovania necháva priestor na rozlíšenie podstatnej a
   náhodnej zložitosti, ktoré táto téma odporúča, alebo zaobchádza s každým
   prekročením rovnako bez ohľadu na kontext.

5. **Použilo sa niekedy skóre zložitosti, hoci neformálne, na posúdenie
   kvality práce jednotlivého inžiniera?** Hrozí tu rovnaká pasca
   individuálneho hodnotenia, pred ktorou téma 3.4 varuje pri metrikách
   aktivity, uplatnená na metriky kódu, a pozýva k rovnakej reakcii
   obchádzania.

6. **Ako vyzerá trend zložitosti za posledný rok pri našich
   najkritickejších a najčastejšie menených súboroch?** Spojte to s analýzou
   obratu a horúcich miest z témy 4.3, pretože súbor, ktorý je zároveň veľmi
   zložitý aj často menený, si zaslúži pozornosť oveľa skôr než ten, ktorý je
   zložitý, ale zriedka sa ho niekto dotkne.

## Pohľad podľa sektorov

**Startup.** Metriky zložitosti sú v tomto rozsahu zvyčajne menej naliehavé;
kódová základňa je dosť malá na to, aby neformálna znalosť často nahradila
formálne meranie. Návyk, ktorý sa oplatí zaviesť skoro, je občas spustiť
sken zložitosti a zachytiť konkrétny súbor, ktorý sa potichu stáva
nezvládnuteľným, skôr než tím prerastie veľkosť, pri ktorej sa to dá všimnúť
neformálne.

**Malá firma.** Väčšina moderných nástrojov statickej analýzy vykazuje
metriky zložitosti ako súčasť širšieho bezplatného alebo lacného nastavenia
lintingu; výstup používajte ako pravidelný triediaci signál namiesto
investície do vyhradených nástrojov. Pozornosť sústreďte najprv na
najčastejšie menené súbory.

**Podnik.** Metriky zložitosti sú vo veľkom rozsahu najcennejšie spojené s
údajmi o obrate (téma 4.3) na prioritizáciu investícií do refaktoringu v
kódovej základni priveľkej na ručný prieskum. Prahy kalibrujte po službách
či doménach namiesto jedného celoorganizačného čísla, pretože legitímna
zložitosť sa medzi druhmi systémov výrazne líši.

**Štát.** Dlhožijúce štátne systémy často hromadia zložitosť postupne roky
až desaťročia prírastkových zmien požiadaviek a audit zložitosti môže byť
presvedčivým konkrétnym nástrojom na zdôvodnenie investície do modernizácie či
refaktoringu pred zainteresovanými, ktorí by inak systém videli jednoducho ako
„fungujúci“, a teda nehodný investície.

## Príklady

**Podnik.** Firma spracúvajúca platby po prvýkrát vykonala audit zložitosti
celej kódovej základne a našla jedinú funkciu overovania transakcií s
cyklomatickou zložitosťou viac než desaťnásobnou oproti mediánu základne.
Preskúmanie zistilo, že zložitosť je takmer úplne náhodná: roky postupne
pridávaných špeciálnych prípadov pre konkrétnych poskytovateľov platieb sa
nahromadili do hlboko vnorených podmienok, ktoré sa dali prestavať do
čistejšieho vzoru stratégie oddeľujúceho logiku jednotlivých poskytovateľov.
Refaktoring, prioritizovaný priamo preto, že audit zložitosti ho označil za
najcennejší cieľ v základni, znížil skóre zložitosti funkcie o viac než 80 %
a, čo je dôležitejšie, v nasledujúcich dvoch štvrťrokoch merateľne znížil
mieru chýb v tejto konkrétnej ceste kódu.

**Štát.** Desaťročia starý systém výpočtu dávok daňového úradu skóroval
extrémne vysoko na metrikách zložitosti takmer vo všetkých funkciách, čo
viedlo k počiatočnému predpokladu, že celý systém treba prepísať od základu.
Bližšia kontrola funkciu po funkcii s rozlíšením podstatnej a náhodnej
zložitosti zistila, že väčšina zložitosti naozaj odráža podkladové právne
pravidlá, ktoré skutočne mali toľko legitímnych vetiev a špeciálnych prípadov
nariadených zákonom, kým menšia podmnožina pochádzala z odstrániteľnej
duplicity naprieč podobnými cestami výpočtu. Tím na refaktoring zacielil iba
podmnožinu náhodnej zložitosti, vyhol sa nákladnému a rizikovému úplnému
prepisu a napriek tomu zmysluplne zlepšil skutočne najproblematickejšie
oblasti systému.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dobrého používania metrík zložitosti je cielená investícia do
refaktoringu s vysokou hodnotou: príklad platobnej firmy vyššie ukazuje
jedinú dobre zacielenú opravu nájdenú analýzou zložitosti, ktorá merateľne
znížila chyby presne v najrizikovejšej ceste kódu za zlomok nákladov, ktoré by
si vyžiadala široká nezacielená iniciatíva refaktoringu.

Celkové náklady vlastníctva sú nízke: väčšina moderných vývojových reťazcov
počíta metriky zložitosti automaticky v rámci statickej analýzy (téma 4.4) a
skutočnou investíciou je čas ľudského úsudku na správny výklad výsledkov,
odlíšenie podstatnej zložitosti od náhodnej a zachytenie obchádzania cez
dekompozíciu, nie nejaký významný nový náklad na nástroje.

## Antivzory a úskalia

- **Brať skóre zložitosti ako priamy verdikt o kvalite:** meria jednu
  konkrétnu vlastnosť, nie celkovú kvalitu kódu.
- **Rozdelenie funkcie na obídenie skóre bez skutočného zjednodušenia:** vzor
  obchádzania cez dekompozíciu, ktorý táto téma výslovne menuje.
- **Uplatnenie univerzálneho prahu bez kalibrácie na vlastnú základňu:**
  podľa domény vedie k priveľmi zhovievavému alebo priveľmi prísnemu
  vynucovaniu.
- **Používanie metrík zložitosti na individuálne hodnotenie inžinierov:**
  pozýva k obchádzaniu a zneužíva metriku určenú na triedenie, nie na
  posudzovanie.
- **Brať každú zložitosť ako rovnako opraviteľnú:** podstatná zložitosť
  skutočne ťažkého problému nie je chyba na odstránenie.
- **Ignorovanie trendu a odľahlých hodnôt v prospech plochého priemeru celej
  základne:** prehliadne najpoužiteľnejší signál, ktorý táto rodina metrík
  poskytuje.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Zložitosť sa nemeria alebo sa meria neskúmaným
  všeobecným univerzálnym prahom uplatneným nekriticky.
- **Úroveň 2, Rozvoj:** Metriky zložitosti sa zbierajú, ale zriedka sa na nich
  koná a nerozlišuje sa podstatná a náhodná zložitosť.
- **Úroveň 3, Štandardizácia:** Prahy sú kalibrované na vlastné rozloženie
  základne a metriky zložitosti dôsledne riadia triedenie revízií a
  refaktoringu v celej organizácii.
- **Úroveň 4, Riadenie:** Trend a odľahlé hodnoty zložitosti sa aktívne
  monitorujú a spájajú s údajmi o obrate (téma 4.3) na prioritizáciu investícií
  do refaktoringu; obchádzanie cez dekompozíciu sa aktívne sleduje.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne merateľné
  zlepšenia miery chýb vystopované priamo k investíciám do refaktoringu na
  základe zložitosti a údaje o zložitosti sú bežným dôveryhodným vstupom do
  inžinierskych investičných rozhodnutí.

## Námety na diskusiu

1. Ktorá je naša najzložitejšia funkcia či súbor a je jej zložitosť podstatná, alebo náhodná?
2. Obišli sme niekedy skóre zložitosti dekompozíciou bez skutočného zjednodušenia?
3. Sú naše prahy kalibrované na vlastnú základňu, alebo nekriticky prevzaté?
4. Kde sa dnes v našej základni prekrýva vysoká zložitosť s vysokým obratom?
5. Informovali niekedy údaje o zložitosti rozhodnutie o investícii do refaktoringu, alebo ležia nevyužité?

## Hlavné poznatky

- Metriky zložitosti ako **cyklomatická zložitosť** predpovedajú náročnosť
  testovania a výskyt chýb; celkovú kvalitu kódu priamo nemerajú.
- Skôr než zareagujete na vysoké skóre, odlíšte **podstatnú zložitosť** (zo
  skutočne ťažkého problému) od **náhodnej** (odstrániteľnej lepším návrhom).
- Sledujte **obchádzanie cez dekompozíciu**: delenie kódu na zníženie skóre bez
  skutočného zjednodušenia.
- Metriky zložitosti používajte na **triedenie**, usmerňovanie ľudskej
  revízie a refaktoringu, nie ako individuálny scorecard ani rigidnú
  automatickú bránu.
- Prahy kalibrujte na **rozloženie vo vlastnej kódovej základni** a sledujte
  **trend a odľahlé hodnoty**, nie len plochý priemer.

## Odkazy a ďalšie čítanie

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software
  Engineering* (1976): pôvodný článok o cyklomatickej zložitosti.
- *Code Complete*, by Steve McConnell (praktické rady k zvládaniu zložitosti
  pri tvorbe softvéru).
- *Working Effectively with Legacy Code*, by Michael Feathers (techniky na
  bezpečné znižovanie zložitosti v existujúcom ťažko meniteľnom kóde).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring
  Understandability" (SonarSource, 2018): metrika kognitívnej zložitosti a jej
  odlíšenie od cyklomatickej zložitosti.
