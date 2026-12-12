# 2.10 Rámec metrík DORA

## Prehľad a motivácia

**[Metriky DORA](https://dora.dev/guides/dora-metrics/)** pochádzajú z programu
[DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment,
viacročného výskumu, neskôr vydaného ako kniha *Accelerate* od Nicole
Forsgrenovej, Jeza Humbla a Gena Kima, ktorý pomocou prieskumu desaťtisícov
inžinierskych odborníkov zisťoval, ktoré praktiky dodávania korelujú s
výkonnosťou organizácie. Výsledkom boli štyri metriky spárované po dvoch:
frekvencia nasadzovania a lead time zmien merajú rýchlosť; miera neúspešných
zmien a čas zotavenia po neúspešnom nasadení, často skracovaný na strednú
dobu obnovy (MTTR), merajú stabilitu. Zistenie, ktoré rámcu dalo váhu, bolo,
že elitní aktéri sú rýchli a stabilní súčasne, čo vyvrátilo predpoklad, že
rýchlosť a bezpečnosť sa vymieňajú jedna za druhú, a toto zistenie ostáva
najjasnejším spracovaným príkladom zásady párovania s ochrannou metrikou z témy
1.2 v tejto knihe: stimulovaná metrika rýchlosti spárovaná s ochrannou
metrikou stability je to, čo najlepšie organizácie skutočne robia.

Táto kniha preberá DORA v tejto časti zámerne ako poslednú, nie ako
organizujúci rámec časti. Toto umiestnenie nie je odmietnutím výskumu, ktorý
ostáva skutočne prísny a stojí za používanie. Odráža konkrétne a skutočné
obmedzenie: DORA meria, ako rýchlo a bezpečne sa pipeline pohybuje, ale mlčí o
tom, čo ňou preteká. Tím môže vykazovať vynikajúce čísla DORA, kým sa jeho
skutočný výstup potichu posunul k prerábkam alebo vyhladoval prácu na
technickom dlhu a bezpečnosti, vzor, ktorý Flow Framework z tém 2.1 až 2.4 bol
výslovne navrhnutý odhaliť a DORA ho nevidí. DORA používajte tak, ako ju táto
téma predstavuje: ako dobre overený, užší referenčný ukazovateľ mechaniky
pipeline, nie celý obraz zdravia dodávania.

Pre veľké tímy je zostávajúcou skutočnou hodnotou DORA porovnateľnosť. Metrika
počítaná dôsledne z údajov pipeline a incidentov umožňuje organizácii
porovnávať schopnosť dodávania mnohých tímov v rôznych oblastiach bez
problému jabĺk a hrušiek, ktorý trápi väčšinu porovnaní medzi tímami. Podniky
ju stále používajú na určovanie priorít investícií do platforiem; štátne
organizácie ju stále používajú na preukázanie dôkazmi, že modernizačný
program merateľne zlepšil mechaniku dodávania. Berte to ako náležitú a
ohraničenú úlohu DORA a na širšiu otázku, či sa vôbec dodávajú správne veci,
použite témy o Flow Framework skôr v tejto časti.

## Kľúčové zásady

- **DORA meria pipeline, nie hodnotu, ktorá ňou preteká.** Túto medzeru
  priamo pomenúva téma 2.1; na to, čo DORA nevidí, použite rozdelenie toku
  (téma 2.3).
- **Rýchlosť a stabilita sa merajú spolu, nikdy oddelene.** Dashboard opretý o
  DORA bez oboch polovíc rámec v skutočnosti nepoužíva.
- **Dôslednosť definície má väčší význam než samotné číslo.** Posun tímu zo
  „stredného“ na „vysoký“ výkon pri dôsledne definovanej metrike je skutočný
  signál; porovnanie dvoch tímov s rôznym výpočtom nie je.
- **DORA meria systém, nie jednotlivcov.** Uplatnenie týchto metrík na
  jednotlivých inžinierov ruší štatistický základ rámca a pozýva presne k
  obchádzaniu, pred ktorým varuje téma 1.2.
- **Všetky štyri metriky sú zástupné ukazovatele, nie ciele.** Korelujú s
  výkonnosťou organizácie; naháňanie samotného čísla odtrhnuté od skutočného
  zlepšenia dodávania marí účel rámca.

## Odporúčania

### Frekvenciu nasadzovania inštrumentujte z pipeline a počítajte len produkčné vydania

**Frekvencia nasadzovania** meria, ako často tím úspešne vydáva do produkcie.
Počítajte iba úspešné produkčné nasadenia inštrumentované automaticky z údajov
pipeline CI/CD, nikdy z vlastného hlásenia. Osobitne sledujte substitučné
obchádzanie, rozdelenie jednej zmysluplnej zmeny na niekoľko triviálnych
nasadení len na nafúknutie počtu, sledovaním veľkosti nasadení popri
frekvencii: zmenšujúci sa priemer vedľa rastúceho počtu je najjasnejším znakom,
že sa to deje.

### Lead time zmien inštrumentujte od prvého commitu po produkciu

**Lead time zmien** meria čas od prvého commitu zmeny kódu po jej úspešné
nasadenie do produkcie. Uvádzajte medián aj vysoký percentil, nie len
priemer, podľa usmernenia témy 1.6 o vychýlených časových údajoch, a sledujte
definičný posun na oboch koncoch, ktorý lichotí číslu bez skutočného
zlepšenia.

### Mieru neúspešných zmien definujte písomne skôr, než porovnávate tímy

**Miera neúspešných zmien** meria percento nasadení, ktoré spôsobia zlyhanie
vyžadujúce nápravu, vrátenie zmien, hotfix alebo incident. Zo štyroch metrík
sa definuje dôsledne najťažšie, pretože „zlyhanie“ nie je samozrejme
objektívne. Pred porovnávaním tímov sa dohodnite na písomnej definícii; bez nej
môže zdanlivo férové porovnanie silno zavádzať. Sledujte podozrivo rýchle
zlepšenie bez akejkoľvek zmeny procesu za ním, najjasnejší znak definičného
obchádzania namiesto skutočného pokroku.

### Čas zotavenia merajte od zistenia, nie od nasadenia

**Čas zotavenia po neúspešnom nasadení** meria, ako dlho trvá obnoviť službu,
keď nasadenie spôsobí zlyhanie. Hodiny spustite pri zistení, nie pri samotnom
nasadení, aby číslo odrážalo skutočné zdržanie obnovy a nie medzeru v
monitorovaní. Investujte osobitne do schopnosti automatického vrátenia zmien,
najčastejšej páky na skutočné zlepšenie tejto metriky namiesto predčasného
vyhlásenia incidentu za vyriešený.

### Na diagnostiku toho, prečo sa číslo pohlo, použite metriky toku, nie DORA

Keď sa metrika DORA posunie, štyri čísla samy zriedka vysvetlia prečo.
Diagnostickou vrstvou pod súhrnnými číslami DORA nech je rozklad cycle time
(téma 2.6), zaťaženie toku (téma 2.4) a rozdelenie toku (téma 2.3) a metriku
DORA nikdy nepoužívajte v individuálnom hodnotení výkonu, čo je najškodlivejšie
zneužitie, akému je tento rámec vystavený.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Plný rámec DORA, všetky štyri metriky spárované | Overený výskumom, odoláva obchádzaniu vďaka párovaniu, umožňuje férové porovnanie medzi tímami | Mlčí o tom, aká hodnota sa dodáva; na tento obraz potrebuje popri sebe Flow Framework |
| DORA ako jediný organizujúci súbor metrík tejto časti | Jednoduchá, väčšine inžinierskych lídrov známa | Úplne míňa otázku zmesi hodnoty, preto ju kniha tu odsúva na vedľajšiu koľaj |
| DORA a Flow Framework spolu | Viditeľná je mechanika pipeline aj zmes hodnoty | Vyžaduje udržiavať dva slovníky metrík namiesto jedného |
| DORA uplatnená na úrovni jednotlivca | Niektorým manažérom pôsobí priamo použiteľne | Ruší štatistickú platnosť rámca; silné vystavenie Goodhartovmu zákonu |

Hlavným napätím je **mechanická prísnosť verzus obchodná čitateľnosť**. Štyri
metriky DORA sú presne definované a overené výskumom, takže sú vynikajúce na
porovnávanie výkonu pipeline medzi tímami, ale tá istá presnosť je úzko
ohraničená na samotnú pipeline a nehovorí nič o tom, či ňou preteká správna
práca. Napätie vyriešte tak, že DORA ponecháte ako referenčnú vrstvu zdravia
pipeline, náležité miesto témy 2.10 v štruktúre knihy, a na obchodne
orientovanú otázku zmesi hodnoty použijete témy o Flow Framework skôr v tejto
časti, namiesto snahy prinútiť DORA odpovedať na otázku, na ktorú nebola nikdy
navrhnutá.

## Otázky na diskusiu s vaším tímom

1. **Inštrumentujeme všetky štyri metriky DORA z pipeline, alebo sú niektoré
   samohlásené odhady?** Rámec postavený na objektívnom a výskumom overenom
   meraní stráca veľkú časť hodnoty v okamihu, keď sa číslo stane najlepším
   odhadom. Skontrolujte skutočný zdroj údajov každej metriky (téma 1.5).

2. **Majú všetky tímy, ktoré porovnávame pomocou metrík DORA, rovnaké
   definície nasadenia, zmeny a zlyhania?** Porovnanie tímov s rôznymi
   definíciami v skutočnosti porovnaním nie je a môže viesť k neférovým
   úsudkom o relatívnom výkone.

3. **Použil niekto v našej organizácii metriku DORA v individuálnom hodnotení
   výkonu, formálne či neformálne?** Je to najškodlivejšie zneužitie rámca a
   často sa deje potichu. Opýtajte sa priamo a buďte pripravení na
   nepríjemnú, ale potrebnú odpoveď.

4. **Mohli by byť naše čísla DORA vynikajúce, kým sa rozdelenie toku (téma
   2.3) potichu posunulo k prerábkam alebo preč od funkcií?** Presne túto
   medzeru samotná DORA nevidí. Vytiahnite obe sady čísel spolu a overte, či
   rozprávajú konzistentný príbeh.

5. **Keď sa pohne jedna z metrík DORA, máme diagnostiku metrík toku, ktorá
   vysvetlí prečo?** Samotné číslo DORA povie, že sa niečo zmenilo, nie čo.
   Overte, či vaše tímy dokážu na otázku „prečo sa tento mesiac zvýšil lead
   time“ odpovedať údajmi, alebo len dohadmi.

6. **Ako by sa zmenili naše štyri čísla DORA, keby sme zámerne skúsili
   každé obísť, a všimli by sme si to?** Prejdite po jednom frekvenciu
   nasadzovania, lead time, mieru neúspešných zmien a čas zotavenia, čo je
   praktické uplatnenie základnej disciplíny témy 1.2 na tento konkrétny rámec.

## Pohľad podľa sektorov

**Startup.** Metriky rýchlosti DORA prichádzajú malému tímu, ktorý už nasadzuje
často, zvyčajne prirodzene; ťažšou disciplínou je poctivo inštrumentovať mieru
neúspešných zmien a čas zotavenia namiesto predpokladu stability, lebo sa zatiaľ
nič zle nepokazilo. Párovanie DORA aspoň s neformálnym rozdelením položiek toku
(téma 2.2) hneď na začiatku zabráni falošnému pocitu zdravia dodávania opretému
len o rýchlosť pipeline.

**Malá firma.** Väčšina moderných platforiem CI/CD a správy verzií exportuje
údaje o frekvencii nasadzovania a lead time s minimom nastavenia; prepojenie
nasadení s incidentmi pre mieru neúspešných zmien zvyčajne vyžaduje viac ručnej
práce. Začnite s dvoma metrikami rýchlosti a sledovanie stability pridajte,
hneď ako bude existovať neformálny záznam incidentov, na ktorý sa dá
odkázať.

**Podnik.** Najväčšou zostávajúcou hodnotou DORA v tomto rozsahu je férové a
dôsledné porovnanie tímov pre rozhodnutia o investíciách do platforiem.
Zjednoťte definície v celej organizácii (téma 1.4), centrálne automatizujte
inštrumentáciu a ku každému výkazu DORA pridajte pohľad na rozdelenie toku,
aby vedenie videlo rýchlosť pipeline aj zmes hodnoty spolu, nie jedno bez
druhého.

**Štát.** Metriky DORA stále dávajú modernizačnému programu obhájiteľný,
výskumom podložený spôsob, ako dozorným orgánom preukázať zlepšenie mechaniky
dodávania. Uvádzajte všetky štyri spolu, nikdy si nevyberajte len lichotivú
polovicu, a spárujte ich s rozdelením toku, aby správa odpovedala aj na ťažšiu
a dôležitejšiu otázku, čo vlastne rýchlejšia pipeline dodáva.

## Príklady

**Podnik.** Program modernizácie platformy veľkej telekomunikačnej firmy
dôsledne inštrumentoval všetky štyri metriky DORA naprieč štyridsiatimi
produktovými tímami a ukázal za osemnásť mesiacov skutočný posun z pásiem
nízkeho výkonu do pásiem vysokého, frekvencia nasadzovania vzrástla zhruba
desaťnásobne, lead time klesol z týždňov na dni, miera neúspešných zmien ostala
rovnaká. Člen predstavenstva sa pri prezentácii opýtal otázku, na ktorú samotné
čísla DORA odpovedať nedokázali: koľko z tohto rýchlejšieho dodávania je nová
hodnota pre zákazníka a koľko prerábka. Inžinierska organizácia odpoveď
nemala, kým v nasledujúcom štvrťroku neprijala klasifikáciu položiek toku,
ktorá ukázala, že práca na funkciách ako podiel celkového výstupu dokonca
klesla, kým sa čísla rýchlosti DORA zlepšovali, a toto zistenie preformulovalo
priority programu na ďalší rok.

**Štát.** Úrad štátnej vlády pre modernizáciu IT zaviedol metriky DORA ako
zmluvnú podmienku na porovnanie schopnosti dodávania viacerých súťažiacich
dodávateľských tímov, čo bolo účinné využitie porovnateľnosti rámca. Vysoká
frekvencia nasadzovania jedného dodávateľa sa po vyžadovaní miery neúspešných
zmien popri nej ukázala ako spojená s mierou zlyhania takmer trikrát vyššou
než u ostatných, a táto informácia priamo ovplyvnila rozhodnutie o predĺžení
zmluvy. Úrad neskôr pridal do tých istých zmlúv požiadavku na rozdelenie toku,
keď zistil, že dodávateľ s najlepšími číslami DORA venuje zároveň najmenší
podiel kapacity bezpečnostným nápravám, ktoré zmluva výslovne vyžadovala.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom dobrého zavedenia DORA v jej náležitom rozsahu je obhájiteľná a
dôkazmi podložená odpoveď na otázku „stáva sa naša pipeline dodávania
rýchlejšou a bezpečnejšou“, ktorá ostáva jednou z tých otázok v inžinierstve,
na ktoré sa dá s istotou odpovedať. Táto odpoveď zdôvodňuje investície do
platforiem a nástrojov skutočnými číslami a umožňuje vedeniu porovnávať
súperiace investície na férovom a dôslednom základe, presne ako doteraz.

Celkové náklady vlastníctva sú integračná práca prepájajúca udalosti nasadenia
so záznamami o incidentoch pre mieru neúspešných zmien a čas zotavenia, čo vo
veľkom a rôznorodom prostredí nástrojov nie je zanedbateľné. Dodatočný náklad
spárovania DORA s témami o Flow Framework skôr v tejto časti je porovnateľne
malý, pretože klasifikácia položiek toku je konvencia vykazovania navrstvená na
existujúcu prácu, nie paralelný systém merania, a návrat, zachytenie presne toho
slepého miesta v zmesi hodnoty, ktoré ilustruje príklad z telekomunikácií
vyššie, za tú skromnú dodatočnú investíciu stojí.

## Antivzory a úskalia

- **Brať DORA ako celý obraz zdravia dodávania:** vektor obchádzania, proti
  ktorému je umiestnenie tejto témy namierené. Organizácia môže predkladať
  skutočne vynikajúce čísla DORA, rýchle, časté a stabilné nasadenia, kým sa
  jej skutočne dodávaná hodnota potichu posunula k prerábkam alebo preč od
  funkcií, a štyri metriky DORA samy tento posun nikdy neodhalia, pretože naň
  neboli navrhnuté. Ochrannou metrikou je každý výkaz DORA spárovaný s
  rozdelením toku (téma 2.3), aby rýchla a stabilná pipeline dodávajúca
  nesprávnu zmes práce bola vidieť a nepovažovala sa za skutočné zdravie
  dodávania.
- **Uvádzanie iba rýchlostnej polovice DORA:** marí ústredné zistenie rámca, že
  rýchlosť a stabilita sa u výkonných tímov hýbu spolu.
- **Používanie metrík DORA v individuálnych hodnoteniach výkonu:** ruší
  štatistickú platnosť rámca a pozýva k silnému obchádzaniu.
- **Porovnávanie tímov s nekonzistentnými definíciami:** vytvára porovnania,
  ktoré vyzerajú férovo, ale nie sú.
- **Samohlásené čísla DORA namiesto inštrumentovaných z pipeline:** vnášajú
  presne to skreslenie, ktoré mal rámec odstrániť.
- **Brať DORA ako diagnostiku namiesto súhrnu:** tím nedokáže vysvetliť, prečo
  sa číslo pohlo, bez vrstvy metrík toku pod ňou.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky DORA, ak sa vôbec sledujú, sú samohlásené,
  nekonzistentne definované a nikdy nepárované s údajmi o toku.
- **Úroveň 2, Rozvoj:** Niektoré tímy inštrumentujú DORA z pipeline, ale
  definície sa líšia a neexistuje protipól rozdelenia toku na kontrolu.
- **Úroveň 3, Štandardizácia:** Všetky štyri metriky DORA sa inštrumentujú
  dôsledne z údajov pipeline a incidentov so spoločnými definíciami a bežne sa
  zobrazujú popri rozdelení toku.
- **Úroveň 4, Riadenie:** Metriky DORA a toku sa preverujú spolu ako
  štandardná dvojica na každej úrovni organizácie a DORA sa nikdy nepoužíva na
  individuálne hodnotenie.
- **Úroveň 5, Orchestrácia:** Organizácia vie ukázať konkrétne prípady, keď
  rozdelenie toku zachytilo problém zmesi hodnoty, ktorý vynikajúce čísla DORA
  samy skrývali, a oba rámce zámerne používa na odlišné otázky, na ktoré každý
  odpovedá.

## Námety na diskusiu

1. Kam nás poctivo zaraďujú naše štyri metriky DORA v spektre výkonnostných pásiem?
2. Mohli by naše čísla DORA vyzerať vynikajúco, kým sa rozdelenie toku potichu posunulo? Overili sme to niekedy?
3. Použil niekto niekedy číslo DORA na posúdenie jednotlivca, hoci neformálne?
4. Keby konkurent zverejnil svoje čísla DORA, obstáli by naše v porovnaní a povedalo by nám to naozaj, kto dodáva viac skutočnej hodnoty?

## Hlavné poznatky

- Štyri metriky DORA, **frekvencia nasadzovania, lead time, miera neúspešných
  zmien a čas zotavenia**, už z návrhu párujú rýchlosť so stabilitou a ostávajú
  skutočne overené výskumom.
- Táto kniha kladie DORA **v tejto časti na koniec**, pretože meria pipeline,
  nie hodnotu, ktorá ňou preteká; na plnší obraz ju spárujte s rozdelením toku
  (téma 2.3).
- Hlavným vektorom obchádzania tejto témy je **zámena vynikajúcich čísel DORA
  za úplné zdravie dodávania**; ochranou je vždy uvádzať DORA popri rozdelení
  toku.
- **Metriky DORA nikdy nepoužívajte v individuálnych hodnoteniach výkonu**;
  platnosť rámca závisí od merania na úrovni systému, nie jednotlivca.
- Keď sa niektoré súhrnné číslo DORA pohne, **metriky toku použite ako
  diagnostickú vrstvu** pod ním.

## Odkazy a ďalšie čítanie

- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of
  Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. Program DevOps Research and Assessment.
  [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT
  Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps
  Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age
  of Digital Disruption with the Flow Framework*. IT Revolution Press,
  2018.
