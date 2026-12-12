# 5.2 Metriky prijatia a používania funkcií

## Prehľad a motivácia

**Prijatie funkcie** meria, či ľudia, pre ktorých bola funkcia postavená, ju
naozaj používajú, v akej miere a či to používanie v čase pretrváva. Vo veľmi
priamom zmysle je to skúška skutočnosťou pre všetko, čo merajú časti 2 až 4
tejto knihy: organizácia môže často nasadzovať, udržiavať výbornú skúsenosť
vývojárov a dodávať bezchybne otestovaný kód a pritom stále stavať veci, ktoré
nikto nechce. Údaje o prijatí sú miestom, kde inžinierska organizácia zistí, či
jej výstup vôbec viedol k nejakému skutočnému výsledku, čo je presne rozlíšenie
vstupu, výstupu a výsledku z témy 1.3 uplatnené na najkonkrétnejší prípad v
tejto knihe: konkrétnu dodanú funkciu.

Hlavnou starosťou tejto témy je, že údaje o prijatí sa viac než takmer ktorákoľvek
iná rodina metrík v tejto knihe ľahko merajú spôsobom, ktorý lichotí, nie
informuje. Funkcia môže vykázať pôsobivé počiatočné prijatie čisto zo
zvedavosti alebo vynúteného vystavenia (modálne okno, ktoré sa zobrazí, či
používateľ chce alebo nie), kým skutočné a trvalé poskytovanie hodnoty, merané
tým, či ju ľudia používajú ďalej, keď novosť vyprchá, rozpráva úplne iný
príbeh. Odlíšenie skutočného prijatia od dočasného vrcholu je hlavnou
technickou výzvou tejto témy a jej nezvládnutie bežne vedie organizácie k
oslavovaniu funkcií, ktoré potichu zlyhávajú, a opúšťaniu tých, ktoré práve
začínali nachádzať svoje publikum.

Pre veľké tímy sú údaje o prijatí funkcií tým, vďaka čomu sa prioritizácia
roadmapy opiera o dôkazy, nie o toho, kto najpresvedčivejšie presadzuje prácu
vlastného tímu. Podniky spravujúce veľké produktové portfóliá potrebujú údaje o
prijatí, aby určili, ktoré investície si zarábajú na svoje; štátne organizácie
budujúce digitálne služby pre občanov ich potrebujú na preukázanie, že verejná
investícia priniesla služby, ktoré ľudia skutočne používajú, nie len služby,
ktoré technicky existujú.

## Kľúčové zásady

- **Počiatočné a trvalé prijatie sú odlišné signály.** Vrchol zo zvedavosti či
  vynúteného vystavenia nie je to isté ako skutočné trvalé poskytovanie
  hodnoty.
- **Prijatie merajte voči publiku, pre ktoré bola funkcia postavená,** nie voči
  celej používateľskej základni bez rozdielu.
- **Funkcia s nízkym prijatím nie je automaticky zlyhanie.** Môže byť zle
  objaviteľná, zle zacielená alebo jednoducho nová; preskúmajte skôr, než
  uzavriete.
- **Udržanie používania má väčší význam než jediná snímka prijatia.** Sledujte,
  či sa tí, ktorí funkciu skúsili, k nej vracajú.
- **Údaje o prijatí sú vystavené obchádzaniu vynúteným vystavením či temnými
  vzormi.** Číslo nafúknuté tým, že sa funkcii ťažko vyhnúť, nie je skutočný
  signál.

## Odporúčania

### Odlíšte počiatočné vyskúšanie od trvalého udržania

Sledujte dve samostatné čísla: percento cieľového publika, ktoré funkciu aspoň
raz vyskúša (počiatočné prijatie), a percento, ktoré ju stále používa po
zmysluplnom období, napríklad po štyroch či ôsmich týždňoch (udržané
prijatie). Funkcia s vysokým počiatočným vyskúšaním a nízkym udržaním
naznačuje, že objaviteľnosť fungovala, ale samotná funkcia neprinesla dosť
hodnoty, aby sa ľudia vracali, čo je úplne iná diagnóza a úplne iná oprava než
nízke počiatočné vyskúšanie s vysokým udržaním, ktoré naznačuje skutočne
hodnotnú funkciu, o ktorej nevie dosť ľudí.

### Cieľové publikum určite presne ešte pred meraním prijatia

Prijatie merané voči celej používateľskej základni môže zavádzať, ak bola
funkcia určená len pre konkrétny segment: funkcia pre podnikových správcov
meraná voči základni prevažne individuálnych používateľov bude vždy vyzerať, že
má hrozné prijatie, bez ohľadu na to, ako dobre v skutočnosti slúži ľuďom, pre
ktorých bola postavená. Zamýšľané publikum určite výslovne pred spustením a
prijatie merajte voči tomuto konkrétnemu menovateľu, nie voči celkovému počtu
používateľov.

### Nízke prijatie preskúmajte skôr, než uzavriete, že funkcia zlyhala

Nízke číslo prijatia má niekoľko možných príčin, ktoré vyžadujú veľmi odlišné
reakcie: funkcia naozaj nie je hodnotná, funkcia je hodnotná, ale ťažko
objaviteľná (používatelia nevedia, že existuje), funkcia je hodnotná, ale zle
vysvetlená (používatelia ju vidia, ale nerozumejú jej účelu), alebo je okno
merania jednoducho prikrátke na to, aby si funkcia s pomalším prijatím našla
publikum. Preskúmajte, ktorá z týchto príčin platí, skôr než rozhodnete o
ďalšej investícii, prepracovaní alebo vyradení.

### Sledujte prijatie nafúknuté vynúteným vystavením či [temnými vzormi](https://en.wikipedia.org/wiki/Dark_pattern)

Číslo prijatia poháňané tým, že sa funkcii ťažko vyhnúť, vtieravým
zapracovacím postupom, modálnym oknom, ktoré treba zavrieť, predvolenou voľbou,
ktorú je ťažké zmeniť, nemeria skutočné poskytovanie hodnoty a jeho
oslavovanie opakuje substitučné obchádzanie z témy 1.2 v produktovej podobe.
Kde sa dá, surové čísla prijatia spárujte so signálom spokojnosti či typu Net
Promoter pre konkrétnu funkciu, aby sa vynútené vystavenie, ktoré sa nepremieta
do skutočnej spokojnosti, zachytilo, nie oslavovalo.

### Trendy prijatia spätne prepájajte s konkrétnymi produktovými a inžinierskymi rozhodnutiami

Keď prijatie nečakane stúpne alebo klesne, vystopujte zmenu ku konkrétnemu
rozhodnutiu, zmene rozhrania, zmene predvolených nastavení, marketingovej
kampani, zlepšeniu či regresii výkonu, namiesto toho, aby sa pohyb bral ako
nevysvetlená záhada. Toto prepája údaje o prijatí s použiteľným produktovým a
inžinierskym učením a uzatvára slučku medzi konkrétnou zmenou a jej
nameraným účinkom na skutočné používanie.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Meranie voči celej používateľskej základni | Jednoduché, jediný menovateľ | Zavádza pri funkciách určených pre konkrétny segment |
| Meranie voči určenému cieľovému publiku | Férový a presný obraz zamýšľaného dosahu | Vyžaduje zámerné určenie publika pred spustením |
| Len počiatočné vyskúšanie | Rýchly signál dostupný krátko po spustení | Prehliadne, či funkcia prináša trvalú hodnotu |
| Počiatočné vyskúšanie plus udržanie | Odlišuje zvedavosť od skutočnej hodnoty | Na úplný obraz treba dlhšie čakať (týždne) |

Hlavným napätím je **rýchlosť verzus poctivosť**. Údaje o počiatočnom
vyskúšaní sú dostupné takmer hneď po spustení a uspokojujú organizačný tlak
hlásiť skoré výsledky, ale samy nevedia odlíšiť zvedavosť či vynútené
vystavenie od skutočnej trvalej hodnoty. Napätie vyriešte tak, že údaje o
počiatočnom vyskúšaní nahlásite skoro a jasne označené ako predbežné, a
zároveň sa verejne zaviažete k následnému čítaniu udržania v pevnom vopred
určenom intervale, aby sa skoré nadšenie nezmenilo na neskúmaný príbeh o
úspechu skôr, než mal skutočný signál čas sa prejaviť.

## Otázky na diskusiu s vaším tímom

1. **Poznáme pri naposledy dodanej funkcii počiatočné vyskúšanie a udržané
   používanie samostatne, alebo len jedno zlúčené číslo?** Ak existuje len
   zlúčené číslo, táto medzera skrýva presne rozlíšenie zvedavosti a hodnoty,
   ktoré táto téma berie ako ústredné.

2. **Bolo cieľové publikum tejto funkcie určené výslovne pred spustením a
   meriame prijatie voči tejto konkrétnej skupine?** Overte, či súčasný
   menovateľ prijatia zodpovedá tomu, pre koho bola funkcia naozaj postavená,
   alebo je zriedený meraním voči nerelevantnej širšej populácii.

3. **Pri funkcii s nízkym prijatím preskúmali sme, ktorá z viacerých možných
   príčin, nízka hodnota, slabá objaviteľnosť, slabé vysvetlenie, nedostatok
   času, naozaj platí?** Prejdite tento diagnostický zoznam pre skutočnú
   aktuálnu funkciu s nízkym prijatím namiesto predvoleného „asi nie je
   hodnotná“.

4. **Je niektorá časť nahlásenej hodnoty prijatia nafúknutá vynúteným
   vystavením, vtieravou predvoľbou či oknom, ktoré treba zavrieť, namiesto
   skutočného dobrovoľného používania?** Buďte úprimní; je to bežný a ľahký
   vzor, najmä pod tlakom ukázať skoré pozitívne výsledky.

5. **Keď sa prijatie funkcie výrazne pohlo, vedeli sme ten pohyb vystopovať ku
   konkrétnej zmene, ktorú sme urobili?** Ak je odpoveď zvyčajne „nie sme si
   istí“, táto medzera obmedzuje, koľko sa organizácia z vlastných údajov o
   prijatí v čase dokáže naučiť.

6. **Spájame čísla prijatia so signálom spokojnosti pre tú istú funkciu, alebo
   sledujeme len surové používanie?** Vysoké číslo prijatia spojené s nízkou
   spokojnosťou je varovný signál, ktorý samotné používanie úplne prehliadne.

## Pohľad podľa sektorov

**Startup.** Prijatie funkcií je často jediným najdôležitejším signálom mladej
firmy, úzko spojeným so samotnou zhodou produktu s trhom. Udržanie sledujte
výslovne, nie len počiatočné vyskúšanie, od prvého spustenia funkcie, pretože
odlíšenie skutočnej hodnoty od skorej zvedavosti je kritické, keď prežitie
firmy môže závisieť od správnej diagnózy.

**Malá firma.** Väčšina analytických platforiem vykazuje základné údaje o
používaní s minimálnym nastavením; hlavnou disciplínou je jasne určiť cieľové
publikum pred meraním namiesto vykazovania prijatia voči celej zákazníckej
základni bez ohľadu na to, pre koho bola konkrétna funkcia naozaj postavená.

**Podnik.** Údaje o prijatí sú v tomto rozsahu nevyhnutné na férovú
prioritizáciu roadmapy založenú na dôkazoch vo veľkom produktovom portfóliu a
disciplína odlíšenia počiatočného vyskúšania od trvalého udržania má tu ešte
väčší význam, pretože dosť veľká používateľská základňa dokáže vyprodukovať
pôsobivý počiatočný vrchol takmer pre každé spustenie bez ohľadu na skutočnú
hodnotu.

**Štát.** Prijatie digitálnej služby pre občanov je priamou a konkrétnou mierou
toho, či sa verejná investícia premenila na skutočný verejný prínos, a býva pre
dozorný orgán oveľa presvedčivejšou metrikou než počet dodávok či aktivít.
Prijatie merajte voči populácii, ktorej služba mala naozaj slúžiť, a buďte
úprimní o bariérach (digitálna gramotnosť, prístup, povedomie), ktoré môžu
vysvetľovať nízke prijatie nad rámec samotného návrhu služby.

## Príklady

**Podnik.** Firma so softvérom na riadenie projektov spustila novú funkciu
spoločnej editácie a oslavovala pôsobivú 60 % mieru počiatočného vyskúšania za
prvé dva týždne. Následné čítanie udržania po ôsmich týždňoch ukázalo, že
funkciu pravidelne stále používa len 8 % tých, čo ju vyskúšali, čo odhalilo, že
vysokú mieru vyskúšania takmer úplne poháňala výrazná a ťažko zatvárateľná
zapracovacia bublina, nie skutočný trvalý záujem. Preskúmanie kvalitatívnej
spätnej väzby od skorých skúšajúcich, ktorí funkciu prestali používať, odhalilo
konkrétny opraviteľný problém použiteľnosti, neintuitívny vzor interakcie,
ktorý vyriešilo cielené prepracovanie, a udržané používanie sa po oprave takmer
strojnásobilo, hoci sa nikdy nepriblížilo k zavádzajúco vysokému počiatočnému
číslu vyskúšania.

**Štát.** Národná služba zamestnanosti spustila nový online nástroj na
párovanie pracovných miest a pôvodne vykazovala prijatie voči celej
registrovanej základni agentúry, čo prinieslo odrádzajúco nízke percento
ohrozujúce pokračovanie financovania programu. Revidovaná analýza merajúca
prijatie konkrétne voči podmnožine registrovaných používateľov, ktorí aktívne
hľadali prácu v cieľových odvetviach nástroja, teda skutočnému zamýšľanému
publiku, ukázala výrazne vyššiu a presnejšiu mieru prijatia. Spolu s cielenou
kampaňou práve na toto určené publikum a následným čítaním udržania, ktoré
ukázalo silné trvalé používanie medzi prijímateľmi, program získal pokračovanie
financovania na základe opravenej a poctivo zacielenej metriky namiesto
zavádzajúco zriedeného pôvodného čísla.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dôsledného merania prijatia funkcií je investícia do roadmapy založená
na dôkazoch: organizácia, ktorá vie odlíšiť skutočnú udržanú hodnotu od
zvedavosťou poháňaného počiatočného vyskúšania, môže s istotou ďalej investovať
do funkcií, ktoré naozaj fungujú, a presmerovať úsilie od tých, ktoré nie,
namiesto naháňania zavádzajúceho počiatočného vrcholu alebo predčasného
opustenia skutočne hodnotnej, ale pomaly objavovanej funkcie.

Celkové náklady vlastníctva sú najmä analytická inštrumentácia, zvyčajne už
dostupná vo väčšine moderných platforiem produktovej analytiky, plus
disciplína výslovne určovať cieľové publikum a zaviazať sa k následnému čítaniu
udržania namiesto zastavenia pri skorom neúplnom signáli. Tá disciplína stojí
málo a predchádza oveľa drahšej chybe nesprávneho prečítania falošného úspechu
alebo falošného zlyhania.

## Antivzory a úskalia

- **Vykazovať len počiatočné vyskúšanie, nikdy udržanie:** nevie odlíšiť
  zvedavosť či vynútené vystavenie od skutočnej trvalej hodnoty.
- **Merať prijatie voči nesprávnemu menovateľu:** zriedi alebo nafúkne signál
  pri funkciách zameraných na konkrétny segment publika.
- **Uzavrieť, že funkcia zlyhala, bez preskúmania konkrétnej príčiny** nízkeho
  prijatia: hrozí opustenie skutočne hodnotnej, ale zle objavenej či zle
  načasovanej funkcie.
- **Oslavovať prijatie nafúknuté vynúteným vystavením či temnými vzormi:**
  produktová podoba substitučného obchádzania z témy 1.2.
- **Nikdy nevystopovať pohyb prijatia ku konkrétnym rozhodnutiam:** obmedzuje
  organizačné učenie z vlastných údajov.
- **Sledovať používanie bez párového signálu spokojnosti:** prehliadne prípad,
  keď vysoké používanie existuje popri nízkej skutočnej hodnote či
  spokojnosti.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Prijatie sa nemeria alebo sa vykazuje len jediné
  skoré číslo vyskúšania bez udržania.
- **Úroveň 2, Rozvoj:** Existuje určité sledovanie prijatia, ale cieľové
  publiká nie sú presne určené a udržanie sa meria nedôsledne.
- **Úroveň 3, Štandardizácia:** Počiatočné vyskúšanie aj udržané prijatie sa
  pri každej významnej funkcii dôsledne sledujú voči presne určenému
  cieľovému publiku.
- **Úroveň 4, Riadenie:** Funkcie s nízkym prijatím sa systematicky skúmajú na
  konkrétnu koreňovú príčinu pred rozhodnutím o prepracovaní či vyradení;
  prijatie sa spája s údajmi o spokojnosti.
- **Úroveň 5, Orchestrácia:** Údaje o prijatí priamo a bežne informujú
  prioritizáciu roadmapy a investičné rozhodnutia a organizácia vie s istotou
  vystopovať konkrétne pohyby prijatia ku konkrétnym produktovým a
  inžinierskym rozhodnutiam.

## Námety na diskusiu

1. Pri ktorej nedávnej funkcii počiatočné vyskúšanie a udržané prijatie rozprávali veľmi odlišné príbehy?
2. Bolo cieľové publikum našej poslednej funkcie presne určené pred spustením, alebo až po ňom?
3. Ktorá funkcia s nízkym prijatím si zaslúži poctivé preskúmanie príčiny skôr, než rozhodneme o jej osude?
4. Je niektorá časť súčasného vykazovania prijatia nafúknutá vynúteným vystavením?
5. Čo by odhalilo spojenie údajov o prijatí so spokojnosťou pri našej najpoužívanejšej funkcii?

## Hlavné poznatky

- Odlíšte **počiatočné vyskúšanie od trvalého udržania**; vrchol zo zvedavosti
  či vynúteného vystavenia nie je skutočná trvalá hodnota.
- Prijatie merajte voči **presne určenému cieľovému publiku**, nie voči
  nerelevantnej širšej používateľskej základni.
- **Preskúmajte konkrétnu príčinu** nízkeho prijatia skôr, než uzavriete, že
  funkcia zlyhala; rôzne príčiny vyžadujú veľmi odlišné reakcie.
- Sledujte prijatie **nafúknuté vynúteným vystavením či temnými vzormi** a
  spárujte prijatie so **signálom spokojnosti**, aby ste to zachytili.
- **Pohyb prijatia vystopujte ku konkrétnym rozhodnutiam**, aby sa údaje zmenili
  na skutočné organizačné učenie.

## Odkazy a ďalšie čítanie

- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (použiteľné
  verzus márnivé metriky uplatnené na údaje o používaní produktu).
- *Continuous Discovery Habits*, by Teresa Torres (prepojenie produktových
  rozhodnutí s dôkazmi o zákazníckych výsledkoch vrátane údajov o prijatí).
- *Hooked: How to Build Habit-Forming Products*, by Nir Eyal (udržanie a
  tvorba návykov a etická hranica medzi skutočnou hodnotou a temnými vzormi).
- *Measure What Matters*, by John Doerr (stanovovanie cieľov zamerané na
  výsledky použiteľné na ciele prijatia).
