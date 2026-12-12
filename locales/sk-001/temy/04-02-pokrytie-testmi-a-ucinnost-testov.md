# 4.2 Pokrytie testmi a účinnosť testov

## Prehľad a motivácia

**[Pokrytie testmi](https://en.wikipedia.org/wiki/Code_coverage)** meria
percento kódu vykonaného sadou testov: pokrytie riadkov, vetiev alebo
prísnejšie pokrytie ciest. Je to jedna z najsledovanejších metrík v celej
tejto knihe, lacná na výpočet, ľahko zobraziteľná ako jediné percento, a preto
aj jedna z najčastejšie obchádzaných, presne tak, ako téma 1.2 predpovedá pre
každú metriku, ktorá sa stane cieľom. Sada testov môže dosiahnuť vysoké
pokrytie a pritom neoverovať takmer nič zmysluplné, pretože pokrytie meria, či
sa kód počas behu testov vykonal, nie či test naozaj skontroloval, že sa kód
správal správne.

Táto medzera medzi pokrytím a skutočnou účinnosťou testov nie je okrajová
poznámka pod čiarou; je to hlavná starosť tejto témy. Test, ktorý zavolá
funkciu a nič o jej výsledku netvrdí, zvýši pokrytie rovnako ako test, ktorý
dôkladne overí správanie funkcie vrátane okrajových prípadov. Riešenie, ktoré
táto téma odporúča, **mutačné testovanie**, zámerne zavádza do kódu malé
umelé chyby a kontroluje, či ich sada testov skutočne zachytí, je priamou
odpoveďou na túto medzeru a táto téma ho berie ako nevyhnutný doplnok
pokrytia, nie ako voliteľný prídavok.

Pre veľké tímy sa ciele pokrytia často prijímajú v celej organizácii ako brána
kvality, presne ten druh stimulovanej a viditeľnej metriky, o ktorej téma 1.2
varuje, že je obchádzaniu vystavená najviac. Podniky a štátne organizácie,
ktoré paušálne požadujú percento pokrytia bez párovej kontroly účinnosti, v
skutočnosti stimulujú presne ten vzor obchádzania prahu, ktorý táto kniha
opisuje: triviálne testy napísané len na dosiahnutie čísla bez zodpovedajúceho
zlepšenia skutočného predchádzania chybám.

## Kľúčové zásady

- **Pokrytie meria vykonanie, nie overenie.** To, že test spustil riadok,
  nehovorí nič o tom, či o ňom skontroloval niečo zmysluplné.
- **Cieľ pokrytia bez kontroly účinnosti je učebnicová pasca Goodhartovho
  zákona** (téma 1.2): číslo sa zlepšuje, skutočná kvalita nie.
- **Mutačné testovanie je nevyhnutný doplnok pokrytia,** nie jeho náhrada;
  používajte oboje spolu.
- **Pokrytie je užitočnejšie ako podlaha než ako cieľ na maximalizáciu.** Nízke
  číslo odhaľuje skutočne netestovaný kód; naháňanie 100 % často prináša
  klesajúce či záporné výnosy.
- **Pokrytie kritických ciest je dôležitejšie než rovnomerné paušálne
  pokrytie.** Nie každý kód nesie pri zlyhaní rovnaké riziko.

## Odporúčania

### Pokrytie používajte na hľadanie netestovaného kódu, nie ako cieľ na maximalizáciu

Správu o pokrytí berte predovšetkým ako mapu toho, čo nemá žiadny test, čo je
skutočne užitočná informácia, nie ako skóre, ktoré treba tlačiť k 100 %. Kód s
nulovým pokrytím je skutočná medzera, ktorá stojí za uzavretie; medzný prínos
posunu pokrytia z 85 % na 95 % býva oveľa nižší a často nestojí za námahu,
najmä ak tá námaha vedie k testom s nízkou hodnotou len kvôli vyššiemu číslu.

### Každý cieľ pokrytia spárujte s mutačným testovaním

Nástroje **mutačného testovania** automaticky zavádzajú do kódu malé chyby,
prehodia porovnávací operátor, zmenia hraničnú podmienku, a potom spustia sadu
testov voči každej zmutovanej verzii. Sada testov, ktorá „zabije“ (zlyhá voči)
väčšinu mutantov, naozaj overuje správanie; sada s vysokým pokrytím riadkov,
ale nízkou mierou zabitia mutantov, kód vykonáva bez zmysluplnej kontroly. Toto
párovanie je najúčinnejšia jednotlivá ochrana pred obchádzaním cieľa pokrytia
a táto kniha ho odporúča ako štandardnú prax, nie ako pokročilú či voliteľnú
techniku.

### Pokrytie a mutačné testovanie najprv sústreďte na kritické cesty

Nie každý kód nesie rovnaké riziko. Cesta spracovania platieb, kontrola
autentifikácie či skript migrácie údajov si zaslúžia oveľa prísnejšie
testovanie než zriedka používaná administratívna zostava. Namiesto
rovnomerného pokrytia celej kódovej základne určite cesty kódu s najvyšším
rizikom a najväčšími následkami a sústreďte tam úsilie o pokrytie aj mutačné
testovanie ako prvé, pričom nižšie pokrytie skutočne málo rizikového kódu
prijmite ako vedomý a informovaný kompromis, nie prehliadnutie.

### Sledujte konkrétne vzory obchádzania pokrytia

Najčastejšie spôsoby obchádzania pokrytia, keď sa stane cieľom, zahŕňajú:
testy, ktoré zavolajú funkciu, ale o výsledku netvrdia nič zmysluplné
(obchádzanie prahu z témy 1.2 uplatnené na túto metriku), vypínanie či
mazanie zlyhávajúcich testov namiesto opravy podkladového problému a
vylúčenie ťažko testovateľného kódu z výpočtu pokrytia namiesto riešenia,
prečo sa ťažko testuje. Pravidelne priamo auditujte vzorku testov a čítajte
ich skutočné tvrdenia namiesto dôvery v samotné percento pokrytia.

### V pipeline CI nastavte podlahu pokrytia, nie strop

Pipeline buildu nastavte tak, aby zlyhala, ak pokrytie nového kódu klesne pod
dohodnutú podlahu, čím zabráni regresii, namiesto požiadavky, aby každá zmena
zvyšovala celkové číslo. Toto rozlíšenie je dôležité: podlaha chráni pred
spätným skĺznutím bez toho, aby vytvárala rovnaký neúnavný tlak smerom hore,
ktorý plodí testy s nízkou hodnotou písané len na posunutie čísla o kúsok
vyššie.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Samotné percento pokrytia | Lacné, jednoduché, široko podporované nástrojmi | Ľahko sa obchádza; meria vykonanie, nie overenie |
| Pokrytie plus mutačné testovanie | Overuje, že testy naozaj kontrolujú správanie, odoláva obchádzaniu | Výpočtovo náročnejšie; vyžaduje investíciu do nástrojov |
| Rovnomerný cieľ pokrytia v celej základni | Jednoducho sa uvádza a vynucuje | Mrhá úsilím na málo rizikový kód; inde investuje málo vzhľadom na riziko |
| Pokrytie podľa rizika, najprv kritické cesty | Sústreďuje úsilie tam, kde má najväčší význam | Vyžaduje úsudok na správne určenie skutočne kritických ciest |

Hlavným napätím je **jednoduchosť verzus poctivosť**. Jediné percento
pokrytia sa ľahko vykazuje a nastavuje ako cieľ, ale práve táto jednoduchosť
spôsobuje, že sa tak ľahko obchádza, keď sa stane stimulovaným číslom. Napätie
vyriešte tak, že pridanú zložitosť mutačného testovania a prioritizácie podľa
rizika prijmete ako cenu poctivého signálu a tímu výslovne vysvetlíte, prečo je
nižšie celkové číslo pokrytia správne sústredené na kritické cesty a podložené
silnou mierou zabitia mutantov cennejšie než vyššie, rovnomernejšie
rozložené, ale menej účinne overené.

## Otázky na diskusiu s vaším tímom

1. **Aká je miera zabitia mutantov na našich najrizikovejších cestách kódu a
   ako sa porovnáva s percentom pokrytia toho istého kódu?** Veľká medzera
   medzi vysokým pokrytím a nízkou mierou zabitia mutantov je najjasnejším
   možným znakom, že samotné pokrytie vám nehovorí, čo si myslíte, že hovorí.

2. **Napísali sme niekedy test hlavne na zvýšenie čísla pokrytia s malým
   premýšľaním, čo má overiť?** Buďte úprimní; stáva sa to častejšie, než tímy
   rady priznávajú, najmä pod tlakom termínu, keď brána pokrytia blokuje
   zlúčenie.

3. **Sústreďuje sa naše úsilie o pokrytie na najrizikovejšie cesty kódu,
   alebo sa rozkladá rovnomerne bez ohľadu na následky zlyhania?** Porovnajte
   súčasné rozloženie pokrytia s poctivým posúdením rizík kódovej základne a
   hľadajte nesúlad.

4. **Vypli alebo zmazali sme niekedy zlyhávajúci test namiesto opravy
   podkladového problému, ktorý odhalil?** Je to jedna z najškodlivejších
   podôb obchádzania pokrytia, pretože aktívne odstraňuje skutočnú ochranu, hoci
   vykazované číslo pokrytia sa takmer nepohne.

5. **Vynucuje naša pipeline CI podlahu pokrytia nového kódu, alebo tlačí k
   stále vyššiemu stropu bez ohľadu na klesajúce výnosy?** Prediskutujte, či
   súčasný návrh brány vytvára správny stimul, ochranu pred regresiou, alebo
   nesprávny, neúnavný tlak smerom hore, ktorý odmeňuje nadúvanie testov s
   nízkou hodnotou.

6. **Ktorý kód v našej základni je vylúčený z výpočtu pokrytia a je to
   vylúčenie opodstatnené, alebo skrýva skutočnú medzeru v testovaní?**
   Preverte skutočnú konfiguráciu vylúčení; je bežné, že tento zoznam potichu
   rastie, bez toho, aby niekto znova posúdil, či je každé vylúčenie stále
   opodstatnené.

## Pohľad podľa sektorov

**Startup.** Formálne ciele pokrytia sú takto skoro často zbytočné; písanie
testov sústreďte priamo na najrizikovejšie a pre podnik najkritickejšie cesty
kódu (zvyčajne platby či logika jadrového pracovného postupu) namiesto
naháňania paušálneho percenta v základni, ktorá sa stále rýchlo mení a môže
byť čoskoro aj tak podstatne prepísaná.

**Malá firma.** Väčšina platforiem CI vykazuje pokrytie automaticky s
minimálnymi nákladmi na nastavenie; používajte ho predovšetkým na nájdenie
úplne netestovaného kritického kódu namiesto naháňania konkrétneho cieľového
percenta a mutačné testovanie zvážte až vtedy, keď máte inžiniersku kapacitu
konať podľa toho, čo odhalí.

**Podnik.** Paušálne celoorganizačné ciele pokrytia sú v tomto rozsahu bežná
a závažná chyba, pretože naraz v desiatkach tímov stimulujú presne to
obchádzanie, ktoré táto téma opisuje. Zaveďte očakávania pokrytia založené na
riziku, ktoré sa líšia podľa kritickosti služby, a investujte do
infraštruktúry mutačného testovania výslovne pre najrizikovejšie systémy.

**Štát.** Požiadavky na pokrytie sa niekedy objavujú v obstarávacej či
súladovej dokumentácii ako tupý, ľahko špecifikovateľný zástupný ukazovateľ
zabezpečenia kvality. Kde sa dá, každé zmluvne požadované percento pokrytia
spárujte s požiadavkou mutačného testovania alebo účinnosti založenej na
chybách, aby zmluvný stimul neúmyselne neodmeňoval práve to nadúvanie testov s
nízkou hodnotou, pred ktorým táto téma varuje.

## Príklady

**Podnik.** Vedenie platformy elektronického obchodu zaviedlo celofiremnú
požiadavku 95 % pokrytia pre všetok nový kód vynucovanú ako tvrdú bránu CI.
Audit o dva roky neskôr, vyvolaný vlnou produkčných chýb v údajne dobre
testovanom kóde, zistil mieru zabitia mutantov pod 40 % vo veľkej časti
základne: tímy pod tlakom termínov písali testy, ktoré cesty kódu vykonali,
ale o ich správaní nič zmysluplné netvrdili, len aby uspokojili bránu. Firma
nahradila paušálnu požiadavku politikou odstupňovanou podľa rizika: prísne
pokrytie plus povinné mutačné testovanie nad prahom 80 % zabitých mutantov pre
platobný a autentifikačný kód a oveľa miernejšiu podlahu pokrytia pre málo
rizikové interné nástroje, čo znížilo zbytočné testovacie úsilie a merateľne
zlepšilo mieru chýb v skutočne kritických cestách.

**Štát.** Systém oprávnenosti na dávky agentúry verejného zdravia bol podľa
zmluvy s dodávateľom vývoja povinný udržiavať 90 % pokrytie testmi. Kontrola po
incidente, po významnej chybe vo výpočte oprávnenosti, ktorá sa dodala napriek
splnenej požiadavke pokrytia, zistila, že konkrétna zodpovedná funkcia
dosiahla pokrytie úplne testmi, ktoré ju volali s platnými vstupmi, ale nikdy
netestovali hraničné podmienky či neplatné vstupy, teda presne tam, kde chyba
nastala. Revidovaná zmluva s dodávateľom teraz pre každý kód výpočtu
oprávnenosti vyžaduje popri pokrytí aj zdokumentované skóre mutačného
testovania, čím sa uzavrela konkrétna medzera, ktorá umožňovala formálne
vyhovujúce, ale neúčinné testovanie splniť zmluvu.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom párovania pokrytia s mutačným testovaním je zachytenie medzery medzi
zdanlivou a skutočnou kvalitou testov skôr, než bude stáť produkčnú chybu.
Príklad elektronického obchodu vyššie ukazuje vzor jasne: samotná požiadavka
pokrytia vytvorila falošný pocit bezpečia, ktorý vlna chýb nakoniec odhalila za
oveľa vyššiu cenu, než by stála investícia do mutačného testovania, ktoré by
medzeru zachytilo skôr.

Celkové náklady vlastníctva zahŕňajú výpočtové náklady mutačného testovania,
ktoré je drahšie na spustenie než jednoduchá inštrumentácia pokrytia, a preto
sa zvyčajne vyhradzuje pre kód kritických ciest a nie pre celú základňu, plus
inžiniersky čas na výklad výsledkov a konanie podľa nich. Ten náklad je
opodstatnený práve pri najrizikovejšom kóde, kde je cena neodhalenej medzery v
účinnosti testov najvyššia.

## Antivzory a úskalia

- **Brať percento pokrytia ako priamy verdikt o kvalite:** meria vykonanie, nie
  overenie.
- **Písanie testov hlavne na uspokojenie brány pokrytia:** vytvára presne ten
  vzor obchádzania prahu s nízkou hodnotou, pred ktorým téma 1.2 varuje.
- **Vypínanie či mazanie zlyhávajúcich testov namiesto opravy problému:**
  odstraňuje skutočnú ochranu, hoci vykazované číslo sa takmer nezmení.
- **Uplatnenie rovnomerného cieľa pokrytia bez ohľadu na riziko kódu:** mrhá
  úsilím na málo rizikový kód a málo investuje do skutočne kritických ciest.
- **Tiché narastanie zoznamu vylúčení v čase:** skrýva skutočné medzery v
  testovaní za technicky presným, ale zavádzajúcim číslom pokrytia.
- **Naháňanie stropu namiesto podlahy pokrytia:** vytvára neúnavný tlak smerom
  hore, ktorý odmeňuje nadúvanie testov namiesto skutočného overovania.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Pokrytie sa nemeria alebo sa meria nedôsledne bez
  podlahy, cieľa či kontroly účinnosti.
- **Úroveň 2, Rozvoj:** Existuje a sleduje sa cieľ pokrytia, ale mutačné
  testovanie ani prioritizácia podľa rizika neovplyvňujú rozdelenie úsilia.
- **Úroveň 3, Štandardizácia:** Podlahy pokrytia sa v CI dôsledne vynucujú a
  prioritizácia podľa rizika určuje, kam sa úsilie o pokrytie sústreďuje.
- **Úroveň 4, Riadenie:** Mutačné testovanie beží na kóde kritických ciest so
  sledovaným prahom zabitých mutantov, ktorý treba splniť popri pokrytí, a
  zoznamy vylúčení sa pravidelne auditujú.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne zníženia chýb
  vystopované k prioritizácii informovanej mutačným testovaním a údaje o
  pokrytí a účinnosti spolu priamo informujú rozhodnutia o investíciách do
  testovania.

## Námety na diskusiu

1. Aká je miera zabitia mutantov na našej jedinej najkritickejšej ceste kódu a vôbec ju poznáme?
2. Napísali sme niekedy test s nízkou hodnotou len na uspokojenie brány pokrytia?
3. Sústreďuje sa naše úsilie o pokrytie tam, kde je riziko najvyššie, alebo sa rozkladá rovnomerne?
4. Ktorý kód je dnes vylúčený z výpočtu pokrytia a je to stále opodstatnené?
5. Oplatila by sa investícia do mutačného testovania nášho najrizikovejšieho systému vzhľadom na výpočtové náklady?

## Hlavné poznatky

- Pokrytie testmi meria **vykonanie, nie overenie**; pokrytý riadok nehovorí
  nič o tom, či sa zmysluplne skontroloval.
- Pokrytie spárujte s **mutačným testovaním**, aby ste overili, že testy naozaj
  zachytávajú skutočné chyby, nie len že kód spúšťajú.
- Testovacie úsilie sústreďte na **kritické a rizikové cesty** namiesto
  rovnomerného pokrytia celej základne.
- Pokrytie používajte ako **podlahu na ochranu pred regresiou**, nie ako strop
  na neúnavnú maximalizáciu.
- Sledujte konkrétne vzory obchádzania pokrytia: **testy s nízkou hodnotou,
  vypnuté zlyhávajúce testy a potichu rastúce zoznamy vylúčení**.

## Odkazy a ďalšie čítanie

- *Working Effectively with Legacy Code*, by Michael Feathers (stratégia
  pokrytia testmi pre existujúce ťažko testovateľné kódové základne).
- Jia, Yue, and Mark Harman, "An Analysis and Survey of the Development of
  Mutation Testing," *IEEE Transactions on Software Engineering* (2011):
  komplexný prehľad techník mutačného testovania a ich účinnosti.
- *xUnit Test Patterns*, by Gerard Meszaros (vzory návrhu testov pre písanie
  skutočne účinných, nie len pokrytie uspokojujúcich testov).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (vzťah medzi testovacími praktikami a výkonom
  dodávania).
