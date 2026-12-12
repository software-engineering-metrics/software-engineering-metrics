# 7.1 Zmena paradigmy generatívnej AI

## Prehľad a motivácia

Po väčšinu histórie softvérového inžinierstva bolo písanie kódu dosť pomalé a
namáhavé na to, aby surový objem výstupu, napísané riadky, vytvorené commity,
dodané funkcie, aspoň voľne koreloval so skutočným úsilím a, nedokonale, so
skutočnou hodnotou. Táto korelácia nikdy nebola dokonalá, téma 3.4 celá venovala
tomu, prečo metriky aktivity zavádzajú aj vo svete pred AI, ale bola dosť silná
na to, aby mnohé organizácie postavili programy metrík na nevyslovenom
predpoklade, že viac vytvoreného kódu vo všeobecnosti znamená viac urobenej
práce. AI asistenti na písanie kódu založení na [generatívnej AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) tento
predpoklad rázne porušili: nástroj teraz vyrobí veľký hodnoverne vyzerajúci
objem kódu za sekundy za zlomok predchádzajúcich nákladov a tento objem sám
nehovorí takmer nič o tom, či výsledný kód funguje, je udržiavateľný alebo
slúži akémukoľvek skutočnému účelu.

Hlavným tvrdením tejto témy je, že ide o zmenu paradigmy, nie o postupnú zmenu
nástrojov. Zmena paradigmy mení to, čo vaše existujúce prístroje skutočne
merajú, nie len hodnoty, ktoré ukazujú. Rýchlomer po výmene motora stále meria
rýchlosť; viaceré metriky tejto knihy tento prechod tak čisto neprežijú.
Frekvencia nasadzovania (téma 2.10) môže stúpnuť preto, že AI urýchlila
skutočne hodnotnú prácu, alebo preto, že AI urobila triviálne ľahkým
vygenerovať mnoho malých zmien s nízkou hodnotou; samotné číslo to už nerozlíši
tak, ako to predtým s primeranou opatrnosťou väčšinou vedelo. Tá istá logika
platí ešte silnejšie pre surové počty commitov, riadky kódu a objem pull
requestov, pred ktorými téma 3.4 už varovala ako pred individuálnymi metrikami
a ktoré sa teraz znásobujú na riziko relevantné aj na tímovej a organizačnej
úrovni.

Pre veľké tímy tento posun prišiel rýchlejšie, než sa mu stihla prispôsobiť
meracia prax väčšiny organizácií, a práve v medzere medzi rýchlosťou
zavádzania a prispôsobením merania žije skutočné riziko tejto časti. Podniky,
ktoré ďalej vykazujú metriky aktivity z obdobia pred AI bez úpravy, riskujú
oslavovanie metriky, ktorá potichu prestala korelovať s hodnotou; štátne
organizácie hodnotiace investíciu do nástrojov AI potrebujú triezve porozumenie
toho, ktoré metriky presne ostávajú dôveryhodné a ktoré už nie, skôr než sa
zaviažu k obstarávaniu či politickým rozhodnutiam postaveným na zastaraných
meracích predpokladoch.

## Kľúčové zásady

- **Ide o zmenu paradigmy toho, čo metriky merajú, nie o postupnú zmenu.**
  Niektoré existujúce metriky potichu prestali znamenať to, čo znamenali.
- **Objem výstupu nikdy nebol spoľahlivým zástupným ukazovateľom hodnoty a
  teraz sa stal aktívne nespoľahlivým.** Varovanie témy 3.4 bolo vždy správne;
  tento posun robí jeho ignorovanie oveľa drahším.
- **Skutočným rizikom je medzera medzi rýchlosťou zavádzania AI a rýchlosťou
  prispôsobenia merania.** Organizácie prijímajú nástroje rýchlejšie, než
  prehodnocujú svoje metriky.
- **Nie každá metrika v tejto knihe je zasiahnutá rovnako.** Metriky výsledkov
  (časť 5) sú voči tomuto posunu oveľa odolnejšie než metriky aktivity a
  surového výstupu.
- **Posun je celoodvetvový a priebežný, nie jednorazová úprava.** Očakávajte
  pokračujúce zmeny, keďže sa nástroje a vzory ich prijímania ďalej vyvíjajú.

## Odporúčania

### Výslovne auditujte súčasnú sadu metrík z hľadiska platnosti v ére AI

Prejdite súčasný dashboard a pri každej metrike sa priamo opýtajte: ukázal by
tím, ktorý pomoc AI intenzívne používa, ale neprináša viac skutočnej hodnoty než
predtým, na tejto metrike lepšiu hodnotu. Najviac vystavené sú počty aktivity,
frekvencia commitov a surová frekvencia nasadzovania (bez párovej ochrannej
metriky stability, téma 2.10). Metriky výsledkov z časti 5, miera uniknutých
chýb, prijatie funkcií, obchodné výsledky, sú pomerne odolné, pretože merajú
skutočný výsledok, nie objem aktivity, ktorá ho vytvorila.

### Znova preverte frekvenciu nasadzovania a lead time so zvýšenou pozornosťou na ochranné metriky

Téma 2.10 už varovala pred substitučným obchádzaním, delením zmysluplnej práce
na triviálne nasadenia na nafúknutie počtu. Generatívna AI robí tento konkrétny
vzor obchádzania dramaticky lacnejším a ľahším, hoci aj neúmyselne, pretože
triviálne zmeny s pomocou AI sa teraz generujú takmer zadarmo. Ochrannú metriku
miery neúspešných zmien (téma 2.10) sprísnite úmerne tomu, ako intenzívne tím
vývoj s pomocou AI prijal, a trendy veľkosti nasadení sledujte ešte pozornejšie
než predtým.

### Kapacitu na revíziu kódu berte ako nové kritické úzke hrdlo

Ak pomoc AI dramaticky zvyšuje objem kódu navrhovaného na revíziu, fáza revízie
(téma 2.9), ktorá je už tak často najväčším zdrojom čakania v pipeline
dodávania, sa stáva ešte ostrejším obmedzením. Recenzent, ktorý má hodnotiť
oveľa väčší objem kódu vygenerovaného AI rovnakým tempom ako predtým,
nevyhnutne buď spomalí pipeline, alebo zníži hĺbku revízie, presne riziko
formálneho schvaľovania, pred ktorým téma 2.9 už varovala, teraz pod výrazne
väčším tlakom. Hĺbku revízie a ochranné metriky kvality sledujte so zvýšenou
pozornosťou, keď objem kódu od AI rastie.

### Nepredpokladajte, že kód vygenerovaný AI má rovnaký profil chýb ako kód od ľudí

Prvé dôkazy a skúsenosti praktikov naznačujú, že kód od AI môže mať iný profil
chýb než kód od ľudí: hodnoverne vyzerajúcu, ale jemne nesprávnu logiku,
sebavedomo vygenerované, ale nesprávne ošetrenie okrajových prípadov, alebo
kód, ktorý prejde povrchnou revíziou, lebo vyzerá idiomaticky a rozumne, no
nebol skutočne premyslený s porozumením konkrétneho kontextu systému. Berte to
ako hypotézu, ktorú sa oplatí aktívne testovať na vlastných údajoch o
uniknutých chybách (téma 5.1) a označovať chyby podľa toho, či bol pôvodný kód z
podstatnej časti vygenerovaný AI, namiesto predpokladu, že historické vzťahy
miery chýb, okolo ktorých organizácia postavila svoje praktiky kvality, stále
platia bez zmeny.

### Chartu metrík a proces správy pre tento posun výslovne aktualizujte

Podľa disciplíny správy z témy 1.4 nenechajte tento posun, aby sa programu
metrík pritrafil pasívne. Výslovne sa vráťte k charte metrík a pomenujte, ktoré
metriky potrebujú nové ochranné metriky, ktoré treba vyradiť a ktoré ostávajú
dôveryhodné, ako zámerné rozhodnutie správy, nie ako neskúmaný posun. Úvahu
zdokumentujte, pretože ide presne o ten druh definičnej a kontextovej zmeny,
ktorá sa podľa témy 1.4 môže inak stať potichu a objaviť sa oveľa neskôr.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Ďalej vykazovať metriky spred AI bez zmeny | Žiadne narušenie, známe vykazovanie | Hrozí oslavovanie metrík, ktoré potichu prestali korelovať s hodnotou |
| Úplný audit sady metrík a zámerná revízia | Obnovuje dôveryhodné meranie | Vyžaduje skutočné analytické úsilie a riadenie organizačnej zmeny |
| Úplne opustiť metriky aktivity a výstupu | Priamo odstraňuje najvystavenejšie riziko | Stráca sa istý legitímne užitočný kontextový signál (výhrada z témy 3.4) |
| Sprísniť ochranné metriky bez úplného auditu | Rýchlejšie zaviesť | Môže prehliadnuť metriky, ktorých vystavenie je menej zrejmé než najjasnejšie prípady |

Hlavným napätím je **kontinuita merania verzus platnosť merania**. Organizácie
pochopiteľne radšej ďalej vykazujú známe metriky známym spôsobom, pretože zmena
programu metrík má skutočnú organizačnú cenu a narušenie. Ale ďalej vykazovať
metriku, ktorá potichu prestala merať, čo merala, je horšie než narušenie, je to
aktívne zavádzanie. Napätie vyriešte tým, že to budete brať presne ako zámernú
zdokumentovanú zmenu správy, akú opisuje téma 1.4, krátkodobo rušivú, ale
nevyhnutnú na udržanie poctivosti metrík organizácie.

## Otázky na diskusiu s vaším tímom

1. **Pri každej metrike na dashboarde: ukázal by tím intenzívne používajúci
   pomoc AI, ale bez väčšej skutočnej hodnoty, lepšiu hodnotu?** Prejdite
   metriky výslovne týmto testom; tie, ktoré v ňom neobstoja, sú kandidátmi s
   najvyššou prioritou na revidované ochranné metriky či vyradenie.

2. **Stúpla naša frekvencia nasadzovania či objem commitov od zavedenia AI
   asistencie a overili sme, či sa zodpovedajúco pohla miera neúspešných zmien
   či miera chýb?** Vytiahnite skutočné párované údaje namiesto predpokladu
   kladného či záporného výsledku.

3. **Drží naša kapacita revízie kódu krok s nárastom objemu kódu s pomocou AI,
   alebo sa hĺbka revízie pod zvýšeným tlakom potichu rozrušuje?** Skontrolujte
   metriky fázy revízie (téma 2.9) výslovne na znaky zosilnenia rizika
   formálneho schvaľovania.

4. **Označujeme chyby podľa toho, či bol pôvodný kód z podstatnej časti
   vygenerovaný AI, a ak áno, čo zatiaľ údaje ukazujú?** Ak to dnes
   neoznačujete, prediskutujte, čo by stálo začať, pretože tieto údaje priamo
   súvisia s tým, či historické predpoklady o kvalite stále platia.

5. **Vrátili sme sa vzhľadom na tento posun zámerne k charte metrík (téma 1.4),
   alebo meracia prax jednoducho pokračovala bez zmeny?** Ak je poctivá
   odpoveď to druhé, práve túto medzeru táto téma odporúča zaplniť ako prvú.

6. **Ako by vyzeralo, keby nás tento posun zastihol nepripravených a oslavovali
   by sme metriku, ktorá už prestala znamenať, čo sme si mysleli?** Tento
   konkrétny a trochu nepríjemný myšlienkový experiment pomáha motivovať audit,
   ktorý táto téma odporúča urobiť skôr, než sa tento scenár stane.

## Pohľad podľa sektorov

**Startup.** Rýchle zavádzanie nástrojov AI je bežné a často skutočnou
konkurenčnou výhodou, ale tá istá rýchlosť, ktorá robí zavedenie lákavým,
zvyšuje pravdepodobnosť neskúmaného posunu metrík. Vybudujte si zvyk popri
akýchkoľvek nahlásených ziskoch efektivity z AI kontrolovať metriky výsledkov
(časť 5) namiesto vykazovania samotných zlepšení rýchlosti.

**Malá firma.** AI asistencia pri kóde môže zmysluplne rozšíriť kapacitu malého
tímu, ale odolajte pokušeniu vykazovať nárasty surového výstupu ako
jednoznačný úspech bez kontroly ochranných metrík kvality; malý tím má menšiu
kapacitu vstrebať neodhalený problém kvality než väčšia organizácia s väčšou
redundanciou.

**Podnik.** Rozsah tohto rizika sa tu výrazne znásobuje, pretože zavedenie AI
naraz v desiatkach či stovkách tímov môže posunúť platnosť metrík v celej
organizácii skôr, než si vzor všimne ktorýkoľvek jednotlivý tím. Audit sady
metrík odporúčaný touto témou urobte na úrovni organizácie, nie len tím po
tíme, a správu (téma 1.4) aktualizujte centrálne a výslovne.

**Štát.** Verejné organizácie často zavádzajú nové technológie opatrnejšie, ale
metriky a benchmarky na hodnotenie štátnych technologických programov sa často
preberajú alebo porovnávajú s odvetvovými údajmi zo súkromného sektora, ktoré sa
pod rovnakým tlakom samy posúvajú. Skôr než ich použijete na stanovovanie
očakávaní či hodnotenie výkonu, výslovne si ujasnite, ktoré odvetvové
benchmarky boli týmto posunom ovplyvnené.

## Príklady

**Podnik.** Vedenie inžinierstva firmy finančných technológií si všimlo, že
frekvencia nasadzovania v dvoch štvrťrokoch po širokom zavedení AI asistentov
na kód vzrástla takmer o 40 %, a pôvodne to v prezentácii predstavenstvu
vykázalo ako jednoznačný úspech produktivity. Starostlivejšia následná
analýza, vyvolaná otázkou skeptického člena predstavenstva, či sa preverila
kvalita, zistila, že miera neúspešných zmien stúpla takmer v súlade s
frekvenciou nasadzovania a po preverení párovanej metriky stability úplne
vynulovala zdanlivý zisk. Revidované vykazovanie firmy teraz pri každom
tvrdení o produktivite s pomocou AI výslovne predkladá frekvenciu nasadzovania a
mieru neúspešných zmien spolu, čím sa vyhne skoršiemu takmer verejnému
zavádzajúcemu tvrdeniu.

**Štát.** IT oddelenie štátnej správy pilotujúce AI asistenciu pri kóde pre
podmnožinu inžinierskych tímov zistilo, že surový výstup kódu na inžiniera
výrazne vzrástol, čo sa v internej kontrole pilotu pôvodne uvádzalo priaznivo.
Bližšia analýza, vyvolaná zapracovaním usmernenia tejto knihy do hodnotiaceho
rámca oddelenia, preverila mieru uniknutých chýb osobitne pre prácu s pomocou AI
a bez nej a zistila mierne zvýšenú mieru chýb v kohorte s AI sústredenú v
ošetrení okrajových prípadov pri nezvyčajných okolnostiach občanov, s ktorými
sa nástroje AI pri trénovaní nestretli. Toto zistenie pilot nezastavilo, ale
viedlo ku konkrétnemu cielenému sprísneniu revízie zmien s pomocou AI, ktoré sa
dotýkajú logiky okrajových prípadov oprávnenosti, čím sa riešilo skutočné
riziko, ktoré by samotná metrika surového výstupu nikdy neodhalila.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom proaktívneho vykonania tohto auditu je predídenie verejnému či
predstavenstvu viditeľnému strápneniu z vykazovania metriky, ktorá sa pri
skúmaní ukáže, že nemerala nič skutočné, presne scenár, ktorý príklad z
finančných technológií vyššie takmer vyvolal. Organizácia, ktorá tento posun
predbehne, si u zainteresovaných udrží dôveryhodnosť; tá, ktorú prichytia pri
vykazovaní dutej metriky, zaplatí skutočnú a z veľkej časti odvrátiteľnú
reputačnú cenu.

Celkové náklady vlastníctva sú analytické úsilie na audit existujúcej sady
metrík, sprísnenie ochranných metrík a aktualizáciu dokumentácie správy,
jednorazová mierna investícia v porovnaní s priebežným rizikom ďalšieho
vykazovania metrík, ktoré potichu prestali merať, čo tvrdia. Táto cena sa na
nižšej úrovni aj opakuje, pretože posun je priebežný, nie jednorazová udalosť, a
pravidelný opakovaný audit, keď sa nástroje a vzory ich prijímania ďalej
vyvíjajú, je rozumným trvalým doplnkom rytmu správy metrík.

## Antivzory a úskalia

- **Ďalej vykazovať metriky aktivity z obdobia pred AI bez zmeny a
  nekriticky:** hrozí oslavovanie metriky, ktorá potichu prestala korelovať so
  skutočnou hodnotou.
- **Vykazovanie nárastu frekvencie nasadzovania či objemu výstupu bez párovej
  ochrannej metriky stability:** opakuje varovanie témy 2.10 s výrazne vyššími
  stávkami pri vývoji s pomocou AI.
- **Predpoklad, že kód od AI má rovnaký profil chýb ako kód od ľudí, bez
  overenia:** neotestovaný predpoklad, ktorý môže byť aktívne nesprávny.
- **Nechať hĺbku revízie potichu klesať pod zvýšeným objemom kódu od AI:**
  zosilnené riziko formálneho schvaľovania z témy 2.9.
- **Brať tento posun ako jednorazovú úpravu namiesto priebežnej starosti:**
  nástroje a vzory ich prijímania sa ďalej vyvíjajú a meracia prax musí držať
  krok.
- **Porovnávanie s odvetvovými benchmarkmi bez toho, aby ste vedeli, či sa tie
  benchmarky samy pod rovnakým tlakom neposunuli:** hrozí falošný pocit
  relatívneho výkonu.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky spred éry AI sa vykazujú bez zmeny a bez
  povedomia, že zavedenie AI mohlo ovplyvniť ich platnosť.
- **Úroveň 2, Rozvoj:** Existuje určité povedomie o posune, ale systematický
  audit sady metrík sa neurobil.
- **Úroveň 3, Štandardizácia:** V celej organizácii prebehol úplný audit sady
  metrík so sprísnenými ochrannými metrikami a zdokumentovaním, ktoré metriky
  sú zasiahnuté a ktoré odolné.
- **Úroveň 4, Riadenie:** Chyby a výsledky kvality sa aktívne označujú a
  sledujú podľa úrovne pomoci AI, aby sa testovalo, nie predpokladalo, či
  historické vzťahy kvality organizácie stále platia.
- **Úroveň 5, Orchestrácia:** Organizácia má zrelú priebežnú prax
  prehodnocovania metrík, ako sa nástroje AI a vzory ich prijímania vyvíjajú, a
  vie ukázať konkrétne rozhodnutia správy prijaté proaktívne v reakcii na tento
  posun, nie reaktívne po objavení problému.

## Námety na diskusiu

1. Ktorá naša súčasná metrika by najviac lichotila tímu, ktorý pomoc AI intenzívne používa, ale neprináša viac hodnoty?
2. Stúpla naša frekvencia nasadzovania od zavedenia AI a pohla sa s ňou miera neúspešných zmien?
3. Označujeme výsledky kvality podľa úrovne pomoci AI a čo by tie údaje ukázali?
4. Drží kapacita revízie krok s nárastom objemu kódu od AI?
5. S ktorým odvetvovým benchmarkom sa dnes porovnávame a neposunul sa sám pod týmto tlakom?

## Hlavné poznatky

- Generatívna AI je **zmenou paradigmy toho, čo viaceré existujúce metriky
  merajú**, nie postupnou zmenou nástrojov; niektoré metriky potichu prestali
  znamenať to, čo znamenali.
- **Najvystavenejšie sú metriky aktivity a surového výstupu**; metriky
  výsledkov (časť 5) sú pomerne odolné.
- **Ochranné metriky, najmä mieru neúspešných zmien, sprísnite** úmerne
  zavedeniu vývoja s pomocou AI.
- Na základe označených údajov o uniknutých chybách **testujte, nepredpokladajte,
  či má kód od AI iný profil chýb** než kód od ľudí.
- Berte to ako **priebežnú, nie jednorazovú starosť správy** (téma 1.4),
  pretože nástroje a vzory ich prijímania sa ďalej vyvíjajú.

## Odkazy a ďalšie čítanie

- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (základ merania založeného na výsledkoch, ktorý sa
  podľa tejto témy stáva pod týmto posunom ešte dôležitejším).
- Výskum GitHub o párovom programovaní s AI a produktivite vývojárov (odvetvový
  výskum merateľných účinkov vývoja s pomocou AI).
- Program DevOps Research and Assessment od Google Cloud, [dora.dev](https://dora.dev/) (priebežný
  výskum State of DevOps, ktorý v posledných rokoch zahŕňa zistenia o zavádzaní
  AI).
- *The Tyranny of Metrics*, by Jerry Z. Muller (všeobecný argument za skepsu
  voči metrikám založeným na objeme, priamo relevantný, keď objem výstupu
  lacnie).
