# 4.6 Metriky dokumentácie a znalostí

## Prehľad a motivácia

Táto téma uzatvára časť 4 meraním toho, či sú znalosti potrebné na bezpečnú
údržbu kódovej základne naozaj zdokumentované a nájditeľné, nie len či
dokumentácia technicky niekde existuje. Téma 3.5 sa venovala komunikácii a
spolupráci ako starosti o skúsenosť vývojárov; táto téma sa venuje tej istej
podkladovej otázke, dostupnosti znalostí, zo strany kódu: má nový inžinier,
alebo existujúci pracujúci na neznámom kóde, čo potrebuje na bezpečnú zmenu,
alebo tá znalosť žije len v hlavách zmenšujúceho sa počtu dlhoročných ľudí.

Meracia výzva je tu naozaj ťažká, ťažšia než pri väčšine ostatných metrík
tejto knihy, pretože kvalita a užitočnosť dokumentácie sú zo svojej podstaty
subjektívnejšie než percento pokrytia či skóre zložitosti. Prístupom tejto
témy je merať zástupné ukazovatele užitočnosti, nie existencie: ako často sa
dokumentácia naozaj otvára, ako často sa tá istá otázka opakuje napriek
existujúcej zdokumentovanej odpovedi a ako dlho trvá niekomu neznalému systému,
kým sa stane produktívnym. Žiadny z týchto ukazovateľov sám nie je dokonalý,
ale spolu dávajú oveľa poctivejší obraz než počítanie wiki stránok či súborov
README v kódovej základni.

Pre veľké tímy sa starosti tejto témy násobia s dĺžkou pôsobenia a fluktuáciou
v organizácii spôsobom, ktorý sa ľahko podceňuje, kým kríza vec nevynúti:
systém, ktorý roky udržiavajú tí istí dvaja inžinieri, môže fungovať úplne
dobre takmer bez písanej dokumentácie, až kým obaja neodídu v tom istom roku,
a vtedy organizácia zistí, že znalosť nebola nikdy trvalo zachytená. Podniky a
štátne organizácie s typicky dlhšou životnosťou systémov a menej istou
kontinuitou zamestnancov než startup nesú toto riziko akútnejšie než
väčšina.

## Kľúčové zásady

- **Existencia dokumentácie nie je to isté ako jej užitočnosť.** Merajte, či
  naozaj pomáha, nie len či existuje.
- **Opakované otázky napriek zdokumentovaným odpovediam odhaľujú problém
  vyhľadateľnosti, nie úsilia o dokumentáciu.** Viac obsahu nie je vždy
  riešením.
- **Čas zapracovania do produktívneho príspevku je silným a praktickým
  zástupným ukazovateľom** celkového zdravia znalostí a priamo sa viaže na
  metriky spolupráce z témy 3.5.
- **Znalosť, ktorá žije len v hlavách ľudí, je riziko trvácnosti,** nie
  stabilný udržateľný stav, nech momentálne funguje akokoľvek dobre.
- **Dokumentácia chátra.** Stránka presná pred rokom môže dnes aktívne
  zavádzať a zastaranosť samu treba sledovať.

## Odporúčania

### Sledujte prístupy a zastaranosť dokumentácie, nie len existenciu

Kde to platforma dokumentácie podporuje, sledujte, ako často sa stránky
skutočne zobrazujú, a samostatne, ako dlho uplynulo od poslednej aktualizácie
stránky v porovnaní s tým, ako často sa opisovaný systém menil (porovnanie s
údajmi o obrate z témy 4.3 je tu priamo užitočné). Stránka opisujúca systém,
ktorý sa od jej poslednej úpravy podstatne zmenil, je silným kandidátom na to,
že aktívne zavádza, nie je len neužitočná, a tento signál zastaranosti si
zaslúži aspoň takú pozornosť ako sledovanie toho, či dokumentácia vôbec
existuje.

### Sledujte opakované otázky ako signál vyhľadateľnosti

Ak sa tá istá otázka opakuje v tímovom chate či pri zapracovaní, hoci
zdokumentovaná odpoveď technicky niekde existuje, tento vzor odhaľuje problém
vyhľadateľnosti, odpoveď nie je tam, kde ju ľudia prirodzene hľadajú, nie
problém úsilia o dokumentáciu, ktorý by vyriešilo viac písania. Opakujúce sa
otázky sledujte výslovne a podľa nich prioritizujte preusporiadanie či lepšie
sprístupnenie existujúceho obsahu pred písaním nového.

### Merajte čas zapracovania do prvého zmysluplného samostatného príspevku

Táto metrika, zavedená v téme 3.5 ako signál spolupráce, je rovnako signálom
zdravia dokumentácie a znalostí zo strany kódu. Dôsledne krátky a
predvídateľný čas zapracovania naznačuje skutočne prístupnú a presnú znalosť;
dlhý a veľmi premenlivý čas, najmä taký, ktorý silno závisí od toho, kto
konkrétne nováčika zapracúva, naznačuje znalosť nebezpečne sústredenú v pamäti
jednotlivcov namiesto trvalej písanej podoby.

### Výslovne určite a prioritizujte nezdokumentované oblasti kritických znalostí

Údaje o sústredení znalostí (analýza [bus factoru](https://en.wikipedia.org/wiki/Bus_factor) z témy 3.5) porovnajte s
pokrytím dokumentáciou: systém s bus factorom jeden bez zmysluplnej
dokumentácie je vážnym a násobiacim sa rizikom, ktoré si zaslúži prednostnú
pozornosť pred dobre zdokumentovaným systémom s rovnako nízkym bus factorom,
pretože dokumentácia aspoň čiastočne riziko zmierňuje, kým sa školí vyhradený
nástupca.

### Dlh v dokumentácii berte ako kategóriu v backlogu technického dlhu

Namiesto samostatného neformálneho sledovania medzier v dokumentácii začleňte
významné medzery do toho istého viditeľného vyčísleného backlogu opísaného v
téme 4.5, najmä pri kritických systémoch s nízkym bus factorom, aby práca na
dokumentácii férovo súťažila o prioritizovanú kapacitu namiesto toho, aby sa
večne odkladala ako úloha nižšieho statusu oproti náprave dlhu v kóde.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Žiadne meranie dokumentácie | Nízka réžia | Riziko znalostí ostáva neviditeľné, kým ho neodhalí kríza |
| Počítanie existencie dokumentácie (počet stránok, prítomnosť README) | Jednoduché, ľahko sa vykazuje | Nehovorí nič o užitočnosti, presnosti či vyhľadateľnosti |
| Sledovanie prístupov a zastaranosti | Odhaľuje skutočnú užitočnosť a chátranie | Vyžaduje analytiku platformy dokumentácie a priebežnú disciplínu kontroly |
| Čas zapracovania ako zástupný ukazovateľ | Praktický, konkrétny, priamo sa viaže na obchodný dopad | Nepriamy; rýchlosť zapracovania ovplyvňujú aj iné faktory než dokumentácia |

Hlavným napätím je **merateľnosť verzus význam**. Existenciu dokumentácie je
triviálne ľahké spočítať a nehovorí takmer nič užitočné; skutočná užitočnosť,
či niekto naozaj nájde zdokumentovanú znalosť a môže sa na ňu spoľahnúť, keď
ju potrebuje, je to, na čom záleží, ale ťažšie sa priamo meria. Napätie
vyriešte tak, že použijete zástupné ukazovatele odporúčané touto témou,
vzory prístupov, zastaranosť vzhľadom na obrat, opakované otázky a čas
zapracovania, v kombinácii a prijmete, že žiadny sám nie je dokonalý, ale ich
zhoda je oveľa výpovednejšia než samotný počet existujúcich stránok.

## Otázky na diskusiu s vaším tímom

1. **Existuje pre náš najkritickejší systém s najnižším bus factorom naozaj
   zmysluplná a presná dokumentácia, alebo by si odchádzajúci expert vzal
   väčšinu skutočných znalostí so sebou?** Je to najostrejšia a najkonkrétnejšia
   podoba hlavnej starosti tejto témy; odpovedzte na ňu poctivo najprv pre váš
   jediný najrizikovejší systém.

2. **Ktorá otázka sa opakuje v našom tímovom chate napriek tomu, že
   zdokumentovaná odpoveď niekde existuje?** Ak ju viete hneď pomenovať, je to
   problém vyhľadateľnosti, ktorý sa oplatí riešiť priamo, pravdepodobne
   preusporiadaním či lepším sprístupnením obsahu namiesto písania ďalšieho.

3. **Ako dlho trvalo nášmu poslednému novému členovi tímu urobiť prvý
   zmysluplný samostatný príspevok a ako sa to porovnáva s predchádzajúcim?**
   Veľký nevysvetlený rozptyl medzi ľuďmi často ukazuje na znalosť silno
   závislú od toho, kto náhodou nováčika zapracúva, namiesto trvalej prístupnej
   dokumentácie.

4. **Kedy sme naposledy overili, či je kus dokumentácie stále presný vzhľadom
   na to, ako veľmi sa podkladový systém od jeho napísania zmenil?** Ak je
   poctivá odpoveď „systematicky to nekontrolujeme“, riziko zastaranosti je
   pravdepodobne väčšie, než ktokoľvek dnes predpokladá.

5. **Zahŕňa náš backlog technického dlhu (téma 4.5) medzery v dokumentácii,
   alebo sa práca na dokumentácii večne odkladá ako menej prestížna oproti
   opravám kódu?** Skontrolujte skutočný backlog a pozrite sa, či je dlh v
   dokumentácii viditeľný a súťaží o prioritizovanú kapacitu, alebo je v
   podstate neviditeľný.

6. **Čo by nás stálo, keby jeden či dvaja ľudia, ktorí rozumejú nášmu
   najkritickejšiemu a najmenej zdokumentovanému systému, odišli v tom istom
   roku?** Na túto konkrétnu a nepríjemnú otázku sa oplatí odpovedať poctivo
   namiesto toho, aby sa riziko bralo ako abstraktné či nepravdepodobné.

## Pohľad podľa sektorov

**Startup.** Formálne metriky dokumentácie sú pri malom tíme, kde sa znalosti
šíria neustálym priamym rozhovorom, zvyčajne zbytočné. Rizikom je to isté
sústredenie bus factoru, pred ktorým varuje téma 3.5, teraz konkrétne pre
dokumentáciu: keď tím prerastie veľkosť, pri ktorej sa všetci denne
rozprávajú, nezdokumentovaná znalosť, ktorá neformálne fungovala, sa stáva
skutočným záväzkom.

**Malá firma.** Uprednostnite zdokumentovanie jediného najkritickejšieho a
najmenej zastúpeného systému, hoci neformálne, pred pokusom o komplexnú
dokumentáciu všetkého. Krátky presný dokument o najrizikovejšom jedinom bode
zlyhania prinesie viac skutočnej hodnoty než široké, ale plytké pokrytie
všade.

**Podnik.** Zastaranosť a vyhľadateľnosť dokumentácie sa tu zle škálujú,
pretože veľká organizácia hromadí dokumentáciu v mnohých tímoch a platformách
rýchlejšie, než ju ktokoľvek dokáže udržiavať aktuálnu či dôsledne
usporiadanú. Investujte do analytiky platformy dokumentácie na sledovanie
prístupov a zastaranosti vo veľkom a dlh v dokumentácii berte ako
plnohodnotnú kategóriu v celoorganizačnom backlogu dlhu.

**Štát.** Dlhé pracovné pomery bežné vo verejnej správe môžu skryť vážne riziko
nezdokumentovaných znalostí za zdanlivou stabilitou, pretože systém, ktorý
pätnásť rokov udržiava tá istá osoba, môže fungovať úplne dobre až do jej
odchodu do dôchodku. Zdravie dokumentácie berte výslovne ako otázku kontinuity
prevádzky priamo prepojenú s plánovaním pracovnej sily a nástupníctva, nie len
ako inžiniersku jemnosť.

## Príklady

**Podnik.** Firma finančných služieb pri nesúvisiacej reorganizácii zistila,
že jej jadrový systém výpočtu rizík nemá okrem niekoľkých zastaraných
komentárov v kóde žiadnu zmysluplnú dokumentáciu a obaja inžinieri, ktorí mu
rozumeli najlepšie, sa súčasne preraďujú na novú iniciatívu. Núdzové
dokumentačné úsilie pod značným časovým tlakom získalo a zaznamenalo kritickú
znalosť skôr, než preradenie vstúpilo do platnosti, ale proces si vyžiadal
niekoľko týždňov vyhradeného času skúsených inžinierov, ktorý by sa dal
rozložiť postupne a lacnejšie, keby sa zdravie dokumentácie sledovalo a
prioritizovalo proaktívne namiesto objavenia ako núdzového stavu.

**Štát.** Desiatky rokov starý systém správy prípadov štátnej správy za roky
nahromadil značnú dokumentáciu, ale audit vyhľadateľnosti zistil, že noví
členovia tímu sústavne nevedia nájsť relevantnú existujúcu dokumentáciu a
opakovane kladú v tímových kanáloch tú istú hŕstku otázok, na ktoré v
skutočnosti niekde v rozľahlej a zle usporiadanej platforme dokumentácie
agentúry odpovede už existovali. Namiesto písania ďalšieho obsahu agentúra
investovala do preusporiadania a zlepšenia vyhľadávania a navigácie existujúcej
dokumentácie a následný prieskum ukázal merateľný pokles opakovaných otázok a
výrazne rýchlejšie hlásené zapracovanie nových zamestnancov bez pridania
jedinej novej stránky obsahu.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zámerného merania a riadenia zdravia dokumentácie je predídená cena
krízy: príklad finančných služieb vyššie ukazuje rozdiel medzi proaktívnym
postupným zachytením znalostí a drahým stlačeným núdzovým úsilím vynúteným
neplánovaným pohybom zamestnancov. Nezdokumentovaná kritická znalosť je trvalý
záväzok, ktorý viditeľne nič nestojí až do okamihu, keď sa naraz stane veľmi
drahou.

Celkové náklady vlastníctva sú najmä disciplína sledovať zástupné ukazovatele
odporúčané touto témou, vzory prístupov, zastaranosť, opakované otázky, čas
zapracovania, a ochota začleniť medzery v dokumentácii do prioritizovaného
backlogu namiesto toho, aby sa brali ako večne menej prestížne než práca na
kóde. Táto disciplína stojí oveľa menej než extrakcia znalostí v krízovom
režime, ktorú ako alternatívu ukazuje príklad finančných služieb.

## Antivzory a úskalia

- **Počítanie existencie dokumentácie namiesto užitočnosti:** nehovorí takmer
  nič o tom, či je znalosť skutočne dostupná, keď ju treba.
- **Písanie ďalšieho obsahu v reakcii na opakované otázky bez predchádzajúcej
  kontroly vyhľadateľnosti:** často rieši úplne nesprávny problém.
- **Nikdy neoveriť zastaranosť dokumentácie vzhľadom na to, ako veľmi sa
  systém zmenil:** hrozí aktívne zavádzajúci zastaraný obsah.
- **Brať dlh v dokumentácii ako večne menej prestížny než dlh v kóde:** nechá
  ho chronicky odsunutý a neviditeľný v backlogu.
- **Zamieňanie zdanlivej stability, systému, ktorý sa roky nezmenil, s nízkym
  rizikom:** môže skryť vážny nezdokumentovaný problém bus factoru za systémom,
  ktorý jednoducho ešte nepotreboval svojho jediného experta.
- **Objavenie kritických nezdokumentovaných znalostí až pri núdzovom prechode
  zamestnancov:** drahý a odvrátiteľný režim zlyhania, ktorému má táto téma
  predchádzať.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Zdravie dokumentácie sa nemeria; sústredenie
  znalostí a riziko zastaranosti sa objavia až v kríze.
- **Úroveň 2, Rozvoj:** Nejaká dokumentácia existuje, ale chýba systematické
  sledovanie prístupov, zastaranosti či vyhľadateľnosti.
- **Úroveň 3, Štandardizácia:** Pre kritické systémy sa sledujú prístupy a
  zastaranosť a v celej organizácii sa meria čas zapracovania ako zástupný
  ukazovateľ zdravia znalostí.
- **Úroveň 4, Riadenie:** Medzery v dokumentácii sú začlenené do
  prioritizovaného backlogu technického dlhu a porovnávané s rizikom bus
  factoru na určenie najvážnejších kombinovaných rizík.
- **Úroveň 5, Orchestrácia:** Organizácia proaktívne identifikuje a rieši riziko
  nezdokumentovaných kritických znalostí skôr, než ho vynúti prechod
  zamestnancov, a vie ukázať konkrétne merateľné zlepšenia zapracovania či
  reakcie na incidenty z investície do dokumentácie.

## Námety na diskusiu

1. Aká je dnes naša najvážnejšia kombinácia nízkeho bus factoru a slabej dokumentácie?
2. Ktorá otázka sa opakuje napriek tomu, že zdokumentovaná odpoveď existuje?
3. Ako by sme zistili, že sa kus kritickej dokumentácie stal zastaraným a zavádzajúcim?
4. Zahŕňa náš backlog technického dlhu medzery v dokumentácii, alebo sú neviditeľné?
5. Čo by nás stálo, keby jediný expert na náš najmenej zdokumentovaný systém tento rok odišiel?

## Hlavné poznatky

- Merajte **užitočnosť, nie existenciu**: či dokumentácia naozaj pomáha, cez
  zástupné ukazovatele ako vzory prístupov, zastaranosť a opakované otázky.
- **Opakované otázky napriek zdokumentovaným odpovediam** odhaľujú problém
  vyhľadateľnosti, nie nevyhnutne úsilia o obsah.
- **Čas zapracovania do produktívneho príspevku** je silným a praktickým
  zástupným ukazovateľom celkového zdravia znalostí.
- **Nezdokumentovaná kritická znalosť je násobiace sa riziko**, najmä spolu s
  nízkym bus factorom (téma 3.5); viditeľne nič nestojí, až kým nestojí naraz
  veľmi veľa.
- **Medzery v dokumentácii začleňte do backlogu technického dlhu** (téma 4.5),
  aby férovo súťažili o prioritizovanú kapacitu.

## Odkazy a ďalšie čítanie

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, by
  Jared Bhatti, Zachariah Goldberg, Ted Kubaska, and Sarah Moir (praktické
  dokumentačné postupy pre inžinierske tímy).
- *A Philosophy of Software Design*, by John Ousterhout (vzťah medzi
  dokumentáciou, zložitosťou a udržiavateľnosťou).
- *Team Topologies*, by Matthew Skelton and Manuel Pais (dôsledky
  organizačného návrhu pre sústredené verzus rozložené znalosti).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (dokumentácia ako jedna zo schopností korelujúcich s
  výkonom dodávania).
