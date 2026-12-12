# 1.2 Goodhartov zákon a psychológia metrík

## Prehľad a motivácia

[Goodhartov zákon](https://en.wikipedia.org/wiki/Goodhart%27s_law),
pomenovaný po ekonómovi Charlesovi Goodhartovi, sa zvyčajne uvádza takto: keď
sa miera stane cieľom, prestáva byť dobrou mierou. Goodhartovo pôvodné
pozorovanie z roku 1975 sa týkalo menovej politiky, no neskoršia formulácia
antropologičky Marilyn Strathernovej je verzia, ktorú softvérové tímy naozaj
potrebujú, a práve na tejto vete stojí celá táto kniha. Každá metrika v každej
neskoršej téme, frekvencia nasadzovania, pokrytie testami, skóre
spokojnosti, nesie toto riziko a každé odporúčanie v knihe je nejakou formou
stratégie na jeho zvládanie.

Mechanizmus nie je záhadný. Ľudia reagujú na stimuly a metrika spojená s
odmenou, hodnotením alebo povesťou je stimul bez ohľadu na to, či to niekto
tak zamýšľal. Keď tím vie, že sa sleduje „frekvencia nasadzovania“,
najlacnejší spôsob, ako číslom pohnúť, nie je vždy ten zamýšľaný: rozdeľte
jednu zmysluplnú zmenu na päť triviálnych nasadení a číslo stúpne, hoci sa
nič skutočné nezlepšilo. Nie je to príbeh o zlých ľuďoch. Obyčajní,
dobre mienení inžinieri reagujú na zle navrhnuté stimuly presne takto, pretože
správanie pod tlakom formuje stimul, nie zámer za ním.

Vo veľkých organizáciách je v hre viac, pretože vzdialenosť medzi autorom
metriky a človekom, ktorého správanie formuje, rastie s veľkosťou. Vedúci
tímu, ktorý postaví metriku pre vlastný osemčlenný tím, môže obchádzanie
sledovať priamo a rýchlo korigovať kurz. Metrika zavedená v divízii so
šesťsto ľuďmi alebo zverejnená v štátnej správe o výkonnosti, ktorú číta
parlament, prechádza vrstvami ľudí, ktorí jej autora nikdy nestretli a majú
všetky dôvody brať literu metriky za cieľ. Skreslenie sa so vzdialenosťou
znásobuje, a práve preto kniha kladie ťažisko na túto tému, nie na niektorú
neskoršiu.

## Kľúčové zásady

- **Predpokladajte, že každá stimulovaná metrika bude obchádzaná.** Navrhujte
  proti tomu od prvej verzie, nie až po odhalení skreslenia.
- **Obchádzanie je racionálne, nie zlomyseľné.** Ľudia rozumne reagujú na
  stimul, ktorý ste postavili; obviňovať ich za to nič nenapraví.
- **Vzdialenosť od vlastníka metriky zvyšuje riziko skreslenia.** Čím ďalej
  číslo putuje od človeka, ktorý chápe jeho zámer, tým viac sa stáva literou
  pravidla a nie jeho duchom.
- **Pomery a rozpätia odolávajú obchádzaniu lepšie než hrubé počty.** Hrubý
  počet odmeňuje objem; dobre zvolený pomer odmeňuje správanie, ktoré
  skutočne chcete.
- **Ochranná metrika nie je pri stimulovanej metrike voliteľná.** Každá
  metrika, na ktorú viažete odmenu, potrebuje spárovanú protimetriku, ktorá
  sa nesmie zhoršiť.

## Odporúčania

### Zatrieďte každú metriku podľa vystavenia stimulom

Pred zverejnením metriky kdekoľvek na očiach sa priamo opýtajte: závisí od
pohybu tohto čísla určitým smerom niečia odmena, hodnotenie, povesť alebo
rozpočet? Ak áno, je to stimulovaná metrika a pred nasadením potrebuje
ochrannú metriku (nižšie). Ak nie, je to diagnostická metrika (téma 1.1) a
nesie nižšie riziko obchádzania, hoci nikdy nulové, pretože ľudia môžu
upravovať aj číslo, o ktorom len očakávajú, že sa podľa neho budú neskôr
hodnotiť, aj bez dnešného formálneho stimulu.

### Uprednostnite pomery, miery a kohorty pred hrubými počtami

Hrubý počet ako „uzavreté tickety“ sa dá obísť robením väčšieho množstva
menej hodnotnej práce. Pomer ako „percento ticketov vyriešených pri prvom
kontakte“ odmeňuje samotné správanie namiesto objemu. **Kohorta**, skupina
definovaná spoločným východiskom, napríklad všetky nasadenia v danom týždni,
bráni tomu, aby sa zlý nedávny trend skryl v lichotivom dlhodobom súhrne.
Všade, kde si vyberáte medzi počtom a mierou zachytávajúcou to isté správanie,
zvoľte mieru.

### Spárujte každú stimulovanú metriku s ochrannou metrikou

**Ochranná metrika** je spárovaná protimetrika, ktorá sa nesmie zhoršiť, kým
sa hlavná metrika zlepšuje. Frekvencia nasadzovania sa páruje s mierou
neúspešných zmien; lead time sa páruje s mierou uniknutých chýb; čas
vybavenia v tíme podpory sa páruje so spokojnosťou zákazníkov. Práve ochranná
metrika robí lacné obchádzanie viditeľne drahým: tím, ktorý zlepší
stimulované číslo na úkor ochrannej metriky, sa prezradí vďaka párovaniu, nie
náhodou. Ochrannú metriku navrhujte súčasne s hlavnou, nikdy nie dodatočne,
keď je už obchádzanie odhalené.

### Sledujte štyri klasické vzory obchádzania

Skreslenie podľa Goodhartovho zákona zvyčajne nadobúda niekoľko málo
rozpoznateľných podôb. **Prahové obchádzanie** optimalizuje presne po cieľ a
zastaví sa (cieľ 95 % pokrytia testami vyprodukuje triviálne testy, ktoré
dosiahnu presne 95 %, nie skutočné pokrytie). **Definičné obchádzanie** mení
to, čo sa počíta, nie to, čo sa deje (prevymedzenie „vyriešené“ tak, aby
vylúčilo ťažké prípady). **Časové obchádzanie** posúva, kedy sa práca
zaznamená, nie kedy sa stala (zhlukovanie nasadení tesne pred koncom
vykazovacieho obdobia). **Substitučné obchádzanie** dodá literu metriky a
opustí jej zámer (rozdelenie jednej skutočnej zmeny na mnoho triviálnych na
nafúknutie frekvencie nasadzovania). Keď tieto vzory vášmu tímu výslovne
pomenujete, oveľa ľahšie si ich všimnete, keď sa objavia vo vašich číslach.

### Kde sa dá, oddeľte meranie od odmeny

Najsilnejšia ochrana je štrukturálna: odpojte metriku od individuálnej
odmeny. Metrika používaná čisto na pochopenie systému, na ktorej smere
nevisí ničí plat, hodnotenie ani postavenie, čelí oveľa slabšiemu tlaku na
obchádzanie než metrika viazaná na hodnotenie. Preto je rozlíšenie
diagnostická verzus hodnotiaca z témy 1.1 v praxi také dôležité: udržať
metriku diagnostickou je často lacnejšie a účinnejšie než akékoľvek
dodatočné budovanie ochranných metrík.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Hrubé počty | Jednoduché na výpočet aj vysvetlenie | Ľahko sa obchádzajú objemom |
| Pomery a miery | Odmeňujú správne správanie, odolávajú obchádzaniu objemom | Môžu skryť problém zmenšujúceho sa menovateľa |
| Párovanie s ochrannou metrikou | Robí lacné obchádzanie viditeľne drahým | Zdvojnásobuje počet metrík, ktoré treba definovať, vlastniť a udržiavať |
| Iba diagnostika (bez individuálnej odmeny) | Najnižší tlak na obchádzanie zo všetkých možností | Slabšia priama motivačná páka pre vedenie |
| Silno stimulované metriky | Silná a rýchla odozva v správaní | Vysoké riziko skreslenia, často už v rámci jedného vykazovacieho cyklu |

Hlavným napätím je **motivačná sila verzus riziko skreslenia**. Metriky, ktoré
pohnú správaním najrýchlejšie, teda tie s priamou väzbou na odmenu, sú presne
tie, ktoré sú Goodhartovmu zákonu vystavené najviac. Napätie vyriešte tak, že
silné stimuly vyhradíte pre metriky výsledkov, ktoré sa naozaj ťažko lacno
obchádzajú, a všetko, čo stimulujete, spárujete s ochrannou metrikou
navrhnutou v tom istom čase, nie priskrutkovanou po prvom skreslení.

## Otázky na diskusiu s vaším tímom

1. **Pri každej metrike, od ktorej závisí niečia odmena: aký je najlacnejší
   spôsob, ako ju obísť, a zachytili by sme to dnes?** Sadnite si a zámerne
   navrhnite exploit pre každé stimulované číslo na dashboarde: ako by
   rozumný, dobre mienený tím dosiahol, aby vyzeralo dobre bez vykonania
   skutočnej práce? Ak neviete pomenovať, ako by ste to zachytili, na
   stimulovanie tejto metriky ešte nie ste pripravení. Cvičenie je
   nepríjemné a práve o to ide.

2. **Ktoré z našich aktuálnych metrík už skĺzli do jedného zo štyroch
   vzorov obchádzania, prahového, definičného, časového alebo
   substitučného, bez toho, aby to niekto pomenoval?** Skreslenie sa zriedka
   ohlási; prejaví sa ako číslo, ktoré vyzerá skvele, kým sťažnosti,
   incidenty či spätná väzba zákazníkov hovoria iný príbeh. Prejdite
   dashboard podľa každého vzoru a buďte pri zhodách úprimní.

3. **Má každá stimulovaná metrika na dashboarde spárovanú ochrannú metriku a
   bola navrhnutá súčasne s ňou?** Ochranná metrika pridaná až po odhalení
   obchádzania je oprava, nie dizajnové rozhodnutie, a zvyčajne príde
   neskoro na to, aby zabránila prvej vlne škôd na dôvere. Skontrolujte
   stimulované metriky práve z tohto hľadiska.

4. **Ako ďaleko putuje metrika od človeka, ktorý chápe jej zámer, k
   človeku, ktorého správanie formuje?** Metrika postavená platformovým
   tímom a spotrebovaná o tri úrovne manažmentu vyššie alebo zverejnená vo
   verejnej správe, ktorú čítajú ľudia, ktorí nikdy nevideli
   inštrumentáciu, je oveľa viac vystavená obchádzaniu litery namiesto ducha
   než tá, ktorú si tím navrhol sám pre seba. Zmapujte túto vzdialenosť pri
   najzávažnejších metrikách.

5. **Odstránili sme niekedy stimul z metriky po tom, čo sme zistili, že sa
   obchádza, a čo nás stála náprava dôvery?** Organizácie často objavia
   Goodhartov zákon tvrdou cestou, po štvrťroku či roku skresleného
   správania, a náprava stojí viac než prevencia. Prineste skutočný prípad,
   ak ho máte, a výslovne z neho vytiahnite poučenie namiesto tichého
   pokračovania.

6. **Kde sme predpokladali, že obchádzanie je otázkou osobnej poctivosti, a
   nie racionálnou reakciou na zle navrhnutý stimul?** Obviňovať jednotlivcov
   za predvídateľnú reakciu na stimul, ktorý ste postavili, zriedka niečo
   napraví a často dôveru ešte poškodí. Prerámcujte každý prípad
   obchádzania, na ktorý si spomeniete, ako problém návrhu metriky, nie
   charakteru človeka, a opýtajte sa, aký redizajn by mu zabránil.

## Pohľad podľa sektorov

**Startup.** Pri malom tíme je najrýchlejšou ochrannou metrikou priamy
rozhovor: každý vidí číslo a môže sa hneď opýtať „počkajte, prečo to tak
vyskočilo“. Skutočným rizikom je zakladateľ, ktorý viaže metriku na príbeh pri
získavaní investícií (rast za každú cenu) bez spárovanej ochrannej metriky,
pretože externí investori vyvíjajú presne ten vzdialený tlak s vysokými
stávkami, pre ktorý je obchádzanie lákavé.

**Malá firma.** Hotové nástroje často prichádzajú s predvolenými dashboardmi
postavenými na počtoch (uzavreté tickety, vybavené hovory), pretože počty sa
ľahko počítajú. Aktívne ich premieňajte na miery všade, kde to nástroj
dovolí, a neviažte jediné číslo na bonus či hodnotenie bez toho, aby ste
najprv určili jeho ochrannú metriku.

**Podnik.** Dominantným rizikom je vzdialenosť: metrika navrhnutá
platformovým tímom na internú diagnostiku sa o tri úrovne manažmentu neskôr
zmení na KPI, ktorý by nikto z jej autorov nespoznal. Riaďte to výslovne
(téma 1.4): vyžadujte zdokumentovanú ochrannú metriku pred schválením
akejkoľvek metriky do hodnotenia výkonu alebo do scorecardu pre vedenie.

**Štát.** Zverejňované ukazovatele výkonnosti čelia najsilnejšiemu tlaku na
obchádzanie zo všetkých kategórií v tejto knihe, pretože nesplnený cieľ môže
niesť rozpočtové alebo politické dôsledky. V pevnom rytme auditujte samotnú
definíciu, nie len číslo, pretože klasickým štátnym vzorom obchádzania je
tiché prevymedzenie toho, kto sa počíta (čakacia listina „vyriešená“
preklasifikovaním toho, kto čaká), namiesto zlepšenia samotnej služby.

## Príklady

**Podnik.** Maloobchodná technologická firma stanovila cieľ 99 % pokrytia
automatizovanými testami vo všetkých službách, viazaný na tímové skóre
kvality používané v štvrťročných hodnoteniach. Do dvoch štvrťrokov dosiahlo
pokrytie 99 % a miera incidentov stúpla. Audit odhalil, že tímy píšu
triviálne testy, ktoré len overujú, že funkcia skončila bez vyhodenia chyby,
aby uspokojili nástroj na pokrytie, kým skutočné testovanie hraničných
prípadov sa vôbec nezlepšilo. Náprava nahradila hrubý cieľ pokrytia
spárovanou metrikou: pokrytie plus skóre mutačného testovania (téma 4.2),
ktoré meria, či testy naozaj zachytia vložené chyby, a to sa lacno obchádza
oveľa ťažšie.

**Štát.** Štátna agentúra pre poistenie v nezamestnanosti bola hodnotená
podľa mediánu dní do prvej platby, ktorý sa zverejňoval parlamentu. Pod
tlakom splniť cieľ jedna regionálna pobočka začala potichu preklasifikovávať
ťažšie spracovateľné žiadosti ako „neúplné“ a vylučovať ich z menovateľa,
vďaka čomu vyzeral zverejnený medián výborne, hoci niektorí žiadatelia čakali
oveľa dlhšie, než správa naznačovala. Nezávislý audit samotnej definície, nie
len čísla, túto prax odhalil. Náprava agentúry definíciu zmrazila, zverejnila
kritériá vylúčenia a pridala ochrannú metriku sledujúcu samotný podiel
neúplných žiadostí, aby bol nárast preklasifikovania viditeľný a nie skrytý.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom toho, že beriete Goodhartov zákon vážne, je predídená prerábka.
Organizácia, ktorá navrhne ochranné metriky vopred, vynaloží o niečo viac
úsilia na definovanie druhej metriky popri prvej. Organizácia, ktorá tento
krok preskočí, často strávi celý štvrťrok či viac nesprávne nasmerovaným
úsilím, kým sa skreslenie prejaví, a potom nasleduje oveľa drahšie
odstraňovanie obchádzaného správania a obnovovanie dôvery v číslo.
Maloobchodný príklad vyššie je typický: lacno sa mu dalo predísť, draho sa
opravoval.

Celkové náklady vlastníctva ochrannej metriky nie sú nulové: je to druhá
metrika, ktorú treba definovať, inštrumentovať a vyhodnocovať. Tento náklad
je však malý a pevný v porovnaní s neobmedzeným nákladom stimulu, ktorý
mesiace potichu odmeňuje nesprávne správanie, kým si to niekto všimne. Každá
ďalšia téma tento kompromis zohľadňuje, preto sa párovanie s ochrannou
metrikou odporúča v celej knihe, nie iba tu.

## Antivzory a úskalia

- **Zverejnenie stimulovanej metriky bez ochrannej metriky:** najčastejšia
  príčina skresleného dashboardu v tejto knihe.
- **Brať obchádzanie ako osobné zlyhanie:** obviňuje jednotlivcov za
  racionálnu reakciu na zle navrhnutý stimul a nič nenapraví.
- **Audit čísla, ale nie definície:** klasické zlyhanie štátneho sektora,
  pri ktorom metrika vyzerá v poriadku, lebo sa potichu zmenilo, kto sa
  počíta.
- **Predpoklad, že metrika, ktorá fungovala ako diagnostická, ostane
  bezpečná aj ako hodnotiaca:** vystavenie sa zmení v okamihu pripojenia
  odmeny, aj keď sa na metrike nič iné nezmení.
- **Návrh ochrannej metriky až po prvom prípade obchádzania:** oprava, ktorá
  príde, keď je škoda na dôvere už hotová.
- **Ignorovanie vzdialenosti:** predpoklad, že metrika sa bude čítať tak, ako
  ju autor zamýšľal, aj keď putuje cez viacero úrovní manažmentu alebo
  verejnú správu.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky sa stimulujú náhodne bez ohľadu na riziko
  obchádzania a skreslenie sa odhalí až po viditeľnom poškodení kvality či
  dôvery.
- **Úroveň 2, Rozvoj:** Niektoré tímy rozpoznajú obchádzanie dodatočne a
  neformálne sa prispôsobia, no neexistuje dôsledná prax navrhovania
  ochranných metrík vopred.
- **Úroveň 3, Štandardizácia:** Každá stimulovaná metrika v organizácii
  vyžaduje pred schválením zdokumentovanú ochrannú metriku a štyri vzory
  obchádzania sú pomenované a vyučované.
- **Úroveň 4, Riadenie:** Riziko obchádzania sa aktívne monitoruje: definície
  sa pravidelne auditujú, páry ochranných metrík sa preverujú, či ešte
  zachytávajú skreslenie, a prípady obchádzania sa samy sledujú ako metrika.
- **Úroveň 5, Orchestrácia:** Organizácia berie Goodhartov zákon ako trvalé
  dizajnové obmedzenie, ktoré sa automaticky posudzuje pri každom návrhu
  novej metriky, a vie ukázať konkrétne redizajny, ktoré skresleniu zabránili
  skôr, než nastalo, nie až potom.

## Námety na diskusiu

1. Ktorá najzávažnejšia metrika v našej organizácii dnes nemá ochrannú metriku?
2. Videli sme niekedy, že sa číslo zlepšilo, kým skutočnosť sa zhoršila?
3. Kto by si všimol, keby sa potichu zmenila definícia za niektorou verejnou metrikou?
4. K ktorému zo štyroch vzorov obchádzania (prahové, definičné, časové, substitučné) je naša organizácia najnáchylnejšia?
5. Čo by nás na dôvere stálo zistenie, že sa dôležitá metrika rok obchádzala?

## Hlavné poznatky

- **Goodhartov zákon:** miera, ktorá sa stane cieľom, prestáva byť dobrou
  mierou, a to platí pre každú metriku v tejto knihe.
- Obchádzanie je **racionálna reakcia na stimul**, nie chyba charakteru;
  opravujte návrh stimulu, nie ľudí.
- Uprednostňujte **pomery, miery a kohorty** pred hrubými počtami všade, kde
  zachytávajú to isté správanie.
- Každá stimulovaná metrika potrebuje **ochrannú metriku** navrhnutú súčasne,
  nie pridanú po odhalení skreslenia.
- Sledujte štyri vzory podľa mena: **prahové, definičné, časové a
  substitučné obchádzanie**.
- **Vzdialenosť** medzi autorom metriky a človekom, ktorého správanie
  formuje, zvyšuje riziko skreslenia; udržujte ju krátku, kde sa dá.

## Odkazy a ďalšie čítanie

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience"
  (1975): pôvod Goodhartovho zákona.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University
  System" (1997): široko citovaná formulácia „keď sa miera stane cieľom,
  prestáva byť dobrou mierou“.
- *Seeing Like a State*, by James C. Scott (ako čitateľné metriky skresľujú
  systémy, ktoré merajú, v mierke celých národov).
- *The Tyranny of Metrics*, by Jerry Z. Muller (knižné spracovanie fixácie na
  metriky a jej nákladov v mnohých profesiách).
- *Lean Analytics*, by Alistair Croll and Benjamin Yoskovitz (márnivé verzus
  použiteľné metriky a návrh ochranných metrík v prostredí startupov).
- Usmernenia U.S. Government Accountability Office (GAO) k meraniu
  výkonnosti a GPRA Modernization Act: vykazovanie výkonnosti vo verejnom
  sektore a riziko obchádzania.
