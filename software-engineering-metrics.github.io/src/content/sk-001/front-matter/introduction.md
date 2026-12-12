# Úvod

Táto kniha je pracovným sprievodcom dobrým meraním
[softvérového inžinierstva](https://en.wikipedia.org/wiki/Software_engineering)
pre tímy od päťčlenného startupu po podnik s tisíckami inžinierov či štátnu
agentúru, ktorá vykazuje podľa zákonného rámca výkonnosti. Existuje preto, že
väčšina rád o metrikách je buď zhrnutím rámca bez prevádzkových podrobností,
alebo zoznamom funkcií od dodávateľa nástroja. Táto kniha sa snaží nebyť ani
jedným: má názor na to, čo merať, výslovne hovorí, ako sa každá metrika
obchádza, a prakticky radí, ako prevádzkovať program metrík, ktorému tím
dôveruje namiesto toho, aby sa ho bál.

## Pre koho je

Hlavným publikom sú ľudia, ktorí vyberajú, čo organizácia meria: vedúci
inžinierstva, staff a principal inžinieri, platformové a DevOps tímy a
programoví a produktoví manažéri. Druhotným publikom je každý inžinier, ktorý
chce pochopiť úvahu za dashboardom, ktorý má posúvať, a ako spochybniť metriku,
ktorá prestala slúžiť svojmu účelu. Knihu netreba čítať od začiatku do konca.
Každá téma stojí sama, najprv uvádza zásady a končí praktickými poznatkami,
modelom zrelosti a odkazmi.

## Ako je kniha usporiadaná

Kniha je rozdelená na **časti** (celé čísla) a **témy** (desatinné). Téma
**N.0** uvádza každú časť a vysvetľuje, ako jej témy súvisia; témy **N.1, N.2,
…** rozoberajú témy do hĺbky.

- **Časť 1, Základy merania:** prečo vôbec merať, Goodhartov zákon a
  psychológia obchádzania, voľba výsledkov pred výstupmi, správa a
  vlastníctvo, zdroje údajov a štatistická gramotnosť, ktorú potrebuje každý
  program metrík.
- **Časť 2, Metriky toku:** Flow Framework, jeho položky toku a päť metrík
  toku, cycle time, teória hromadnej obsluhy, klasické metriky hodnotového toku
  Lean, metriky pull requestov a revízie kódu a rámec DORA ako referenčná téma.
- **Časť 3, Skúsenosť vývojárov a rámec SPACE:** rámec SPACE a jeho päť
  rozmerov a ako viesť prieskum skúsenosti vývojárov, aby sa z neho nestala
  súťaž popularity.
- **Časť 4, Metriky kódu a kvality:** zložitosť, pokrytie testmi a ich
  účinnosť, obrat kódu a horúce miesta, statická analýza, technický dlh a
  dokumentácia.
- **Časť 5, Produktové a obchodné metriky:** uniknuté chyby, prijatie funkcií,
  zákaznícke a obchodné výsledky, jednotková ekonomika a návratnosť investícií.
- **Časť 6, Metriky spoľahlivosti, prevádzky a bezpečnosti:** SLI, SLO a
  rozpočty chýb, metriky incidentov, pohotovosť a kapacita a metriky
  bezpečnosti a zraniteľností.
- **Časť 7, Metriky vo veku AI:** zmena paradigmy generatívnej AI, ako merať
  vývoj s pomocou AI, riziko inflácie metrík a prečo sa telemetria výsledkov
  stáva vodiacou hviezdou, keď výstup lacnie.
- **Časť 8, Budovanie programu metrík:** návrh dashboardu, postaviť verzus
  kúpiť, zavádzanie metrík bez šírenia strachu, model zrelosti a postupná mapa
  zavádzania.
- **Časť 9, Prílohy:** slovník pojmov, prehľad definícií a vzorcov metrík,
  kontrolné zoznamy, šablóny, sebahodnotenie zrelosti, odkazy a register.

## Riadiace zásady

Osem zásad tvorí chrbticu knihy:

1. **Meranie, z ktorého sa stane cieľ, prestáva byť dobrým meraním.** Proti
   Goodhartovmu zákonu navrhujte od začiatku, nie až keď sa objaví skreslenie.
2. **Výsledky pred výstupmi a výstupy pred aktivitou.** Každú sadu metrík
   vážte k tomu, čo sa zmenilo pre zákazníka či podnikanie, nie k tomu, čo tím
   vyrobil alebo ako bol zaneprázdnený.
3. **Každá stimulovaná metrika potrebuje ochrannú metriku.** Rýchlosť spárujte
   s kvalitou, priepustnosť so stabilitou a nikdy nenaháňajte jedno číslo
   osamote.
4. **Merajte systémy, nie ľudí.** Metrika, ktorá individualizuje vinu, rúca
   dôveru a pozýva obchádzanie; metrika, ktorá odhaľuje obmedzenie systému,
   pozýva zlepšenie.
5. **Kde sa dá, uprednostnite inštrumentáciu pred vlastným hlásením, a kde sa
   nedá, použite vlastné hlásenie.** Počty nasadení pochádzajú z pipeline;
   spokojnosť zistíte opýtaním.
6. **Metrika si buď zarobí na svoje miesto, alebo sa vyradí.** Každá dlaždica
   na dashboarde stojí pozornosť. Zámerne prerezávajte.
7. **Na definíciách záleží viac než na dashboardoch.** Dva tímy, ktoré
   počítajú „lead time“ rozdielne, strávia viac času hádkami o čísle než
   konaním podľa neho.
8. **Generatívna AI je dôvodom na prehodnotenie, nie len na nový základ.** Keď
   výstup lacnie, metriky postavené na objeme výstupu potrebujú nové ochranné
   metriky, nie len nové ciele.

## Prierezové témy

[Goodhartov zákon](https://en.wikipedia.org/wiki/Goodhart%27s_law) je jedinou
témou, ktorá prechádza každou časťou knihy, nie len témou 1.2. Každá téma o
rodine metrík uvádza, ako sa jej metrika obchádza a aká ochranná metrika to
zachytí. Povinnosti vykazovania štátu a podnikov, kde metrika môže niesť
zákonnú či zmluvnú váhu, sa všade berú ako vstupy do návrhu, nie ako dodatočný
dovetok obmedzený na jednu tému.

## Ako ju používať

Prijímajte postupne; nezavádzajte dashboard štýlom big bang tímu, ktorý ho
nikdy nemal. Začnite tam, kde je bolesť najväčšia, pomocou modelu zrelosti
každej témy sa poctivo lokalizujte a nechajte mapu zavádzania (téma 8.5)
zoradiť prácu. Cieľom nie je stena grafov. Je ním organizácia, ktorá vie s
dôkazmi povedať, či to, čo robí, funguje, a ktorá vlastným číslam dôveruje dosť
na to, aby podľa nich konala.
