# 1.0 Úvod do časti 1: Základy merania

Skôr než táto kniha pomenuje jedinú metriku, musí odpovedať na ťažšiu otázku:
*na čo* vlastne meranie slúži? Každý tím, ktorý niekedy postavil dashboard,
časom videl, ako sa číslo zlepšuje, kým vec, ktorú malo predstavovať, sa
zhoršuje. Nie je to zlyhanie nástrojov. Je to predvídateľný dôsledok
preskočenia základov, ktoré táto časť pokrýva: prečo vôbec meriate, čo sa
stane s metrikou, keď ľudia vedia, že je sledovaná, ako uprednostniť výsledky
pred aktivitou, kto vlastní číslo a jeho definíciu, odkiaľ údaje skutočne
pochádzajú a ako čítať zašumený signál bez toho, aby ste oklamali sami seba.

Pre veľké tímy tieto základy prestávajú byť voliteľné. Jeden tím si môže
vystačiť s náhodným číslom, na ktoré sa manažér pozrie raz týždenne.
Organizácia so stovkami inžinierov, desiatkami dashboardov a vedením, ktoré
reportuje nahor, to nedokáže. V takom rozsahu metrika bez vlastníka alebo so
zlou definíciou nezavádza len jeden tím, zavádza všetkých ďalej v reťazci,
ktorí číslu veria bez toho, aby overili, ako vzniklo, a je nákladné to
napraviť, keď sa správanie už prispôsobilo jeho obchádzaniu.

Podniky a štátne organizácie to pociťujú najsilnejšie, pretože ich metriky
často nesú dôsledky aj mimo tímu, ktorý ich vytvára: rozpočtové rozhodnutia,
verejné správy o výkonnosti, audítorské zistenia a zmluvy s dodávateľmi.
Metrika, ktorá vyzerá ako interná inžinierska pomôcka, sa môže potichu stať
kritickým a nespochybňovaným vstupom do rozhodnutí ľudí, ktorí nikdy nevidia
pipeline, ktorá ju vytvorila. Správne položené základy sú to, vďaka čomu je
táto váha znesiteľná.

## Témy v tejto časti

- **1.1 Prečo merať softvérové inžinierstvo:** Argumenty pre meranie vôbec,
  čo má dosiahnuť, a rozdiel medzi meraním kvôli učeniu a meraním kvôli
  hodnoteniu.
- **1.2 Goodhartov zákon a psychológia metrík:** Jediná myšlienka, ktorá
  riadi všetky ostatné témy v tejto knihe: miera, ktorá sa stane cieľom,
  prestáva byť dobrou mierou, a psychologické mechanizmy, pre ktoré je
  obchádzanie takmer nevyhnutné, keď ľudia vedia, že sú sledovaní.
- **1.3 Výsledky pred výstupmi: výber toho, čo merať:** Ako nasmerovať
  súbor metrík na výsledky namiesto aktivity pomocou klasického rozlíšenia
  vstup, výstup, výsledok a vzoru polárky.
- **1.4 Správa a vlastníctvo metrík:** Kto rozhoduje, čo sa meria, kto
  vlastní definíciu a ako charta metrík bráni tomu, aby sa rastúci dashboard
  stal nekontrolovanou rozrastenou zbierkou.
- **1.5 Zdroje údajov a inštrumentácia:** Odkiaľ inžinierske metriky
  skutočne pochádzajú, inštrumentácia verzus vlastné hlásenie a problémy s
  kvalitou údajov, ktoré potichu znehodnotia dashboard skôr, než si to niekto
  všimne.
- **1.6 Štatistická gramotnosť pre inžinierske metriky:** Minimálny
  štatistický úsudok, ktorý tím potrebuje na čestné čítanie metriky:
  percentily verzus priemery, veľkosť vzorky, regresia k priemeru a
  rušivé premenné.

## Ako tieto témy súvisia

Týchto šesť tém na seba nadväzuje v prísnom poradí. Téma 1.1 sa pýta, prečo
vôbec merať, a to je dôležité, pretože tím, ktorý na to neodpovedal, bude
zbierať čísla, na základe ktorých nikto nekoná. Téma 1.2 je os, okolo ktorej
sa točí zvyšok knihy: keď prijmete, že každá miera sa môže stať cieľom a byť
obchádzaná, odporúčania všetkých neskorších tém vyplývajú z navrhovania proti
tomuto riziku. Téma 1.3 mení túto opatrnosť na pozitívne pravidlo: kloňte sa
k výsledkom, pretože tie sa lacno obchádzajú najťažšie. Téma 1.4 dáva správe
konkrétnu podobu, téma 1.5 dáva konkrétnu podobu údajom a téma 1.6 vám dáva
štatistický úsudok, aby vás neoklamal šum, ani keď sú správa a
inštrumentácia v poriadku.

Od tejto časti závisí všetko ďalej. Metriky toku a metriky DORA v časti 2 a
rámec SPACE v časti 3 sú v podstate spracované príklady zásad zamerania na
výsledky a párovania s ochrannými metrikami z tém 1.2 a 1.3. Pokyny na návrh
dashboardov v téme 8.1 predpokladajú model správy z témy 1.4. A model
zrelosti, ktorým sa končí každá téma v tejto knihe, je pod svojimi piatimi
úrovňami modelom zrelosti presne tej disciplíny, ktorú táto časť zavádza:
merať vážne a kontrolovať vlastnú prácu.
