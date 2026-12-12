# 8.3 Zavádzanie metrík bez šírenia strachu

## Prehľad a motivácia

Táto téma je v skutočnom zmysle praktickým vyvrcholením všetkého, čo táto kniha
tvrdí od chvíle, keď téma 1.2 predstavila Goodhartov zákon: zle zavedený program
metrík, spôsobom, ktorý namiesto dôvery vyvolá strach, zaručuje presne to
obchádzanie, pred ktorým varovala každá ďalšia téma, bez ohľadu na to, ako
starostlivo bola navrhnutá každá jednotlivá metrika. Organizácia môže mať každý
technický detail správne, poctivú vizualizáciu, párovanie s ochranou,
starostlivú správu, a napriek tomu vytvoriť skazený nedôveryhodný program
metrík, ak samotné zavádzanie inžinierov naučí, že tieto čísla existujú, aby
ich posudzovali, nie aby im pomáhali.

Mechanizmus je tu priamočiary a dobre zdokumentovaný v celom výskume
organizačného správania, na ktorý sa táto kniha odvoláva: ľudia, ktorí sa boja,
že metrika bude použitá proti nim a podkope
[psychologickú bezpečnosť](https://en.wikipedia.org/wiki/Psychological_safety),
reagujú presne tak, ako predpovedá téma 1.2, optimalizujú číslo namiesto
skutočnosti pod ním, pretože motivácia chrániť sa je okamžitá a osobná, kým
škoda na organizačnom učení je rozptýlená a oneskorená. Nie je to zlyhanie
individuálneho charakteru; je to racionálna reakcia na skutočnú hrozbu a
jedinou trvalou nápravou je hrozbu odstrániť, nie žiadať ľudí, aby sa napriek
nej správali poctivejšie.

Pre veľké tímy je usmernenie tejto témy najdôležitejšie v okamihu prvotného
zavádzania, keď dôvera ešte nie je nastavená ani jedným smerom a prvé dojmy
stanovujú trvalé očakávania. Podniky zavádzajúce nový celoorganizačný program
metrík riskujú, že jediný zle zvládnutý skorý incident, keď sa metriky jedného
tímu použijú trestajúco, otrávi dôveru v celom zavádzaní; štátne organizácie,
ktoré metriky často zavádzajú v kontexte existujúcej odborovej ochrany, kultúry
štátnej služby či historickej nedôvery voči meracím iniciatívam, potrebujú
usmernenie tejto témy uplatňovať s obzvláštnou starostlivosťou a trpezlivosťou.

## Kľúčové zásady

- **Strach skazí údaje rýchlejšie a dôkladnejšie než akákoľvek technická chyba
  v návrhu metrík.** Dokonale navrhnutá, ale zle zavedená metrika sa aj tak
  obchádza.
- **Dôvera vzniká preukázaným a dôsledným netrestajúcim používaním, nie
  samotným vyhlásením politiky.** Dôveru budujú skutky počas viacerých cyklov;
  slová samy nie.
- **Skoré incidenty pri zavádzaní stanovujú trvalé očakávania.** Prvé prípady,
  keď sa metrika dotkne niečoho s následkami, určia, ako sa bude celý program
  vnímať.
- **Transparentnosť o účele a procese znižuje strach viac než samotné
  uisťovanie.** Ľudia dôverujú tomu, čo vidia a chápu, nie len tomu, čo sa im
  povie.
- **Ide o trvalú organizačnú disciplínu, nie jednorazové oznámenie o
  zavádzaní.** Strach sa môže postupne vrátiť aj po skutočne dôveryhodnom
  začiatku.

## Odporúčania

### Účel a neciele oznámte výslovne pred zavádzaním, nie až po vzniku obáv

Podľa disciplíny charty metrík z témy 1.4 oznámte účel nového programu metrík a,
čo je zásadné, jeho výslovné neciele (nikdy sa nepoužije na individuálne
hodnotenie výkonu bez samostatnej jasne zverejnenej politiky podľa témy 1.1) pred
spustením, nie reaktívne, keď sa inžinieri už začali obávať. Proaktívna
transparentnosť vopred o tom, na čo metrika neslúži, predchádza úzkostným
dohadom, ktoré inak zaplnia vákuum a formujú skoré, ťažko zvrátiteľné dojmy.

### Zapojte merané osoby do procesu návrhu

Inžinieri, ktorí pomáhajú navrhnúť metriky opisujúce ich vlastnú prácu, sa ich
boja či ich neznášajú oveľa menej než tí, ktorým sa systém vnútil bez ich
vstupu. Zástupcov tímov priamo zapojte do výberu sledovaných metrík, spôsobu ich
vizualizácie a platných ochranných metrík v súlade s dôsledným dôrazom tejto
knihy na tímové vlastníctvo (téma 1.4) namiesto čisto zhora nariadeného mandátu.

### Začnite s čisto diagnostickým použitím a preukážte ho počas viacerých cyklov, než sa vôbec zváži hodnotiace

Priamo podľa rozlíšenia diagnostického a hodnotiaceho použitia z témy 1.1: nový
program metrík začnite v čisto diagnostickom režime, používanom len na
pochopenie a zlepšovanie systémov, bez akéhokoľvek spojenia s hodnotením
jednotlivcov či tímov, a túto disciplínu viditeľne udržiavajte počas viacerých
cyklov vykazovania skôr, než sa vôbec začne rozhovor o širšom použití. Dôvera
vybudovaná takto, preukázanou zdržanlivosťou v čase, je oveľa trvalejšia než
dôvera deklarovaná len dokumentom politiky.

### Na prvý zle zvládnutý incident reagujte okamžite a viditeľne

Ak sa metrika zneužije trestajúco, čo i len raz, hoci neformálne, riešte to
okamžite, viditeľne a priamo namiesto toho, aby ste to nechali potichu prejsť.
Reakcia organizácie na prvý zle zvládnutý incident má neúmerne veľký vplyv na to,
ako celý tím či organizácia bude programu v budúcnosti dôverovať; rýchla
transparentná náprava signalizuje skutočný záväzok k deklarovanému
netrestajúcemu účelu, kým mlčanie či tichá neriešená výnimka potvrdí presne ten
strach, ktorý obchádzanie vôbec poháňa.

### Samotné riziko obchádzania urobte spoločným transparentným rozhovorom, nie skrytou starosťou vedenia

Namiesto toho, aby sa riziko obchádzania bralo ako niečo, čím sa vedenie trápi v
súkromí, s meranými tímami otvorene zdieľajte logiku párovania s ochranou z témy
1.2: priamo vysvetlite, prečo konkrétna ochranná metrika existuje, aký vzor
obchádzania má zachytiť, a pozvite tím k vlastnému vstupu, či je dobre
navrhnutá. Táto transparentnosť, ktorá z celého tímu robí partnerov v
predchádzaní obchádzaniu namiesto sledovaných subjektov, buduje zásadne iný
vzťah k programu metrík než systém, ktorý obchádzanie potichu policajne sleduje
zhora bez toho, aby o riziku kedy otvorene hovoril.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Mandát zhora s minimálnym zapojením tímov | Rýchle zavedenie, konzistentný návrh | Vysoké riziko obchádzania zo strachu a nízka dôvera od začiatku |
| Zavádzanie so zapojením tímov a spoločným návrhom | Buduje skutočnú dôveru a stotožnenie, nižšie riziko obchádzania | Pomalšie zavádzanie, vyžaduje viac koordinácie |
| Hodnotiace použitie od prvého dňa | Pôsobí efektívne, rýchlo prepája metriky s následkami | Vyvoláva maximálny strach a riziko obchádzania skôr, než vznikne akákoľvek dôvera |
| Predĺžené obdobie len diagnostického použitia pred hodnotiacim | Buduje trvalú dôveru založenú na dôkazoch | Pomalšie sa naplní prípadné hodnotiace použitie, ktoré by vedenie neskôr mohlo chcieť |

Hlavným napätím je **rýchlosť zavádzania verzus budovanie dôvery**. Rýchle
zavádzanie zhora rozbehne program metrík rýchlo, ale so skutočným rizikom, že
vyvolá presne strach a obchádzanie, pred ktorými táto kniha varuje od úvodnej
témy; pomalšie zavádzanie so zapojením tímov a s prednosťou diagnostiky trvá
dlhšie, ale buduje trvalú dôveru, vďaka ktorej sa výsledné údaje vôbec oplatí
zbierať. Napätie vyriešte jasne v prospech budovania dôvery, pretože program
metrík, ktorý sa spustí rýchlo, ale vyrába obchádzané nedôveryhodné údaje,
v skutočnom zmysle nedosiahol nič z toho, o čo sa táto kniha zasadzovala, nech
bol nasadený akokoľvek rýchlo.

## Otázky na diskusiu s vaším tímom

1. **Boli účel a výslovné neciele nášho súčasného programu metrík oznámené pred
   zavádzaním, alebo sa o ňom inžinieri najprv dozvedeli a až neskôr počuli
   uisťovanie o jeho použití?** Ak uisťovanie prišlo reaktívne, nie proaktívne,
   už samotné poradie mohlo skorú dôveru formovať záporne, čo sa oplatí poctivo
   pomenovať.

2. **Boli merané osoby zapojené do návrhu metrík opisujúcich ich vlastnú prácu,
   alebo sa systém vnútil bez ich vstupu?** Posúďte skutočný proces zavádzania
   voči tejto konkrétnej skúške, pretože na zapojení záleží nezávisle od toho,
   ako dobrý výsledný návrh metrík nakoniec bol.

3. **Udržal náš program metrík skutočne len diagnostické použitie počas
   viacerých cyklov vykazovania, alebo sa hodnotiace použitie vkradlo skôr, než
   by odporúčalo zavádzanie budujúce dôveru?** Poctivo vystopujte skutočnú
   históriu; posun sa tu často deje postupne a neformálne, nie jedinou
   výslovnou zmenou politiky.

4. **Bola niekedy metrika zneužitá trestajúco, hoci len raz a neformálne, a ako
   organizácia reagovala?** Ak sa to stalo, poctivo posúďte, či bola reakcia
   rýchla a viditeľná, alebo tichá a neriešená, pretože tá reakcia formovala
   dôveru v celý program oveľa viac než samotný incident.

5. **Chápu merané tímy, prečo každá ochranná metrika existuje, alebo logika
   predchádzania obchádzaniu ostáva súkromnou starosťou vedenia, o ktorej im
   nikto priamo nehovorí?** Prediskutujte, či sa uvažovanie o ochranných
   metrikách (téma 1.2) skutočne transparentne zdieľa, alebo ostáva nevysloveným
   dizajnovým hľadiskom v zákulisí.

6. **Keby sme zavádzanie metrík začali dnes od nuly s plným uplatnením
   usmernenia tejto témy, ako veľmi by sa proces líšil od toho, čo sa naozaj
   stalo?** Tento spätný myšlienkový experiment často odhalí konkrétne
   pomenovateľné miesta, kde sa budovanie dôvery pod časovým tlakom skrátilo, z
   čoho sa oplatí poučiť, hoci pôvodné zavádzanie nemožno vrátiť.

## Pohľad podľa sektorov

**Startup.** Dôvera sa v tomto rozsahu často buduje ľahšie, pretože priamy denný
rozhovor prirodzene prináša transparentnosť, ktorú táto téma odporúča. Rizikom
je vynechať zámernú komunikáciu účelu a necieľov jednoducho preto, že v malom
súdržnom tíme pôsobí zbytočne, predpoklad, ktorý sa môže potichu rozpadnúť, keď
tím rastie a noví ľudia prichádzajú bez rovnakého spoločného kontextu.

**Malá firma.** Jednoduchý priamy rozhovor o tom, prečo sa nová metrika zavádza
a na čo sa bude a nebude používať, vedený pred zavedením, nie po vynorení obáv,
zachytí v tomto rozsahu väčšinu hodnoty témy bez potreby formálneho procesu.

**Podnik.** Rozsah a neosobnosť veľkej organizácie robia usmernenie tejto témy
ťažšie vykonateľným a zároveň dôležitejším, pretože jediný zle zvládnutý incident
môže otráviť dôveru v desiatkach tímov, ktoré sa o ňom dozvedia z druhej ruky.
Zámerne investujte do predĺženého obdobia s prednosťou diagnostiky, ktoré táto
téma odporúča, a zaveďte jasný rýchly viditeľný protokol reakcie na zneužitie
metrík skôr, než k nemu dôjde.

**Štát.** Verejné organizácie často zavádzajú programy metrík do kontextu
existujúcej odborovej ochrany, zavedenej kultúry štátnej služby a niekedy
historickej nedôvery voči meracím iniciatívam spojeným s minulými spormi o
riadenie výkonu. Usmernenie tejto témy uplatňujte s obzvláštnou trpezlivosťou a
formálnosťou, prípadne s priamym zapojením zástupcov odborov či zamestnancov do
návrhu, a počítajte s tým, že budovanie dôvery bude skutočne trvať dlhšie než v
typickom súkromnom sektore.

## Príklady

**Podnik.** Počiatočné zavádzanie komplexného dashboardu inžinierskych metrík v
softvérovej firme, navrhnutého úplne centrálnym platformovým tímom bez vstupu
tímov, sa stretlo s rozšíreným tichým odporom: inžinieri v celej organizácii
začali do niekoľkých týždňov neformálne obchádzať vlastné vykazované čísla,
presne ako téma 1.2 predpovedá pri nedôveryhodnom systéme metrík nariadenom
zhora. Opätovné spustenie o šesť mesiacov, tentoraz so zástupcami tímov priamo
zapojenými do výberu metrík a návrhu ochrán a s výslovným a potom skutočne
dodržaným záväzkom šesťmesačného čisto diagnostického obdobia pred akýmkoľvek
rozhovorom o širšom použití, prinieslo do roka merateľne dôveryhodnejšie údaje:
interný audit porovnávajúci vlastné hlásenia a inštrumentované počty nasadení z
pipeline zistil, že rozdiel medzi nimi sa oproti prvým mesiacom pôvodného
zavádzania podstatne zúžil.

**Štát.** Prvý pokus štátnej agentúry zaviesť inžinierske metriky bol pred dvoma
rokmi úplne opustený po jedinom incidente, keď manažér neformálne spomenul údaje
o aktivite jednotlivca v rozhovore o výkone, ojedinelý, ale neriešený incident,
ktorý roky potom otrávil dôveru v celú iniciatívu naprieč agentúrou, pričom
zamestnanci ešte dlho po tichom odložení pôvodného programu s viditeľnou skepsou
spomínali „tú vec s metrikami“. Nový zámerne znova spustený program túto
históriu výslovne riešil priamo a verejne, uznal minulé zlé zvládnutie, zaviazal
sa ku konkrétnej zverejnenej politike netrestajúceho používania s menovaným
zodpovedným sponzorom z vedenia a zaviedol rýchly transparentný protokol
reakcie na akúkoľvek budúcu obavu zo zneužitia. Toto výslovné uznanie minulého
zlyhania namiesto jednoduchého opätovného spustenia, akoby história
neexistovala, zástupcovia zamestnancov výslovne označili za dôvod, prečo si druhý
pokus získal skutočnú dôveru, ktorú prvý nezískal.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zavádzania, ktoré buduje dôveru a vyhýba sa strachu, sú jednoducho
dôveryhodné údaje, bez ktorých všetka starostlivá práca na návrhu metrík v
ostatných témach neprinesie nič skutočne hodnotné. Podnikový príklad vyššie to
ukazuje konkrétne a merateľne: údaje znova spusteného programu boli preukázateľne
presnejšie než údaje pôvodného zavádzania poháňaného strachom, priamy
vyčísliteľný výnos z dodatočnej investície do budovania dôvery.

Celkové náklady vlastníctva sú predovšetkým čas a organizačná trpezlivosť:
predĺžené obdobie s prednosťou diagnostiky, úsilie o zapojenie tímov do návrhu a
trvalá disciplína rýchlo a viditeľne reagovať na akýkoľvek incident zneužitia. Tá
cena je významná, ale je nevyhnutnou neodvrátiteľnou cenou za dôveryhodné údaje,
od ktorých závisí každá iná téma tejto knihy; rýchle zavádzanie, ktoré túto
investíciu preskočí, vytvorí program metrík, ktorý vyzerá úplne, ale je potichu
bezcenný, skazený presne tým obchádzaním, pred ktorým táto kniha varuje od
svojej úplne prvej obsahovej témy.

## Antivzory a úskalia

- **Zavádzanie zhora bez zapojenia tímov do návrhu metrík:** vyvoláva strach a
  obchádzanie od začiatku bez ohľadu na to, ako dobre sú metriky navrhnuté.
- **Reaktívna namiesto proaktívnej komunikácie účelu a necieľov:** dovoľuje, aby
  úzkostné dohady zaplnili vákuum a formovali skoré ťažko zvrátiteľné dojmy.
- **Uponáhľaný prechod k hodnotiacemu použitiu pred uplynutím skutočného
  obdobia len diagnostickej dôvery:** najčastejší spôsob, ako nový program
  metrík okamžite vyvolá obchádzanie.
- **Tichá neriešená reakcia na incident zneužitia metrík:** potvrdí presne ten
  strach, ktorý obchádzanie poháňa, a trvalo poškodí dôveru v celý program.
- **Držanie logiky ochranných metrík a predchádzania obchádzaniu ako súkromnej
  starosti vedenia:** premárni príležitosť budovať dôveru transparentným
  spoločným uvažovaním s meranými tímami.
- **Opätovné spustenie predtým zle zvládnutého programu metrík bez priameho
  uznania minulého zlyhania:** opakuje pôvodnú chybu nedostatočnej
  transparentnosti, tentoraz znásobenú neriešenou históriou.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Metriky sa zavádzajú zhora bez zapojenia tímov a účel
  a neciele sa komunikujú reaktívne, ak vôbec.
- **Úroveň 2, Rozvoj:** Prebieha určitá komunikácia a zapojenie tímov, ale
  chýba trvalé obdobie čisto diagnostického použitia a jasný protokol reakcie na
  zneužitie.
- **Úroveň 3, Štandardizácia:** Nové programy metrík sa v celej organizácii
  dôsledne zavádzajú s proaktívnou komunikáciou, zapojením tímov do návrhu a
  záväzným obdobím čisto diagnostického použitia.
- **Úroveň 4, Riadenie:** Existuje rýchly, transparentný a vyskúšaný protokol
  reakcie na zneužitie, ktorý sa už uplatnil, a uvažovanie o ochranných metrikách
  sa s meranými tímami bežne otvorene zdieľa.
- **Úroveň 5, Orchestrácia:** Organizácia má preukázanú trvalú históriu
  dôveryhodných údajov o metrikách s nízkou mierou obchádzania, priamo
  pripísateľnú disciplinovanému zavádzaniu budujúcemu dôveru, a tento výsledok
  aktívne chráni a posilňuje pri každej novej metrike.

## Námety na diskusiu

1. Bol účel nášho súčasného programu metrík oznámený pred vznikom obáv, alebo po ňom?
2. Boli merané osoby skutočne zapojené do návrhu našich metrík, alebo sa systém vnútil?
3. Zvládla naša organizácia niekedy metriku zle a trestajúco a ako sme reagovali?
4. Chápu merané tímy, prečo naše ochranné metriky existujú, alebo to uvažovanie ostáva súkromné?
5. Keby sme program metrík dnes znova spustili s plnou pozornosťou k tejto téme, čo by sme urobili inak?

## Hlavné poznatky

- **Strach skazí údaje rýchlejšie a dôkladnejšie než akákoľvek technická chyba**
  v návrhu metrík; dokonale navrhnutá, ale zle zavedená metrika sa aj tak
  obchádza.
- **Merané tímy priamo zapojte do návrhu metrík** a účel a výslovné neciele
  oznámte proaktívne pred zavádzaním.
- **Začnite čisto diagnosticky a preukážte to počas viacerých cyklov,** než sa
  vôbec zváži hodnotiace použitie.
- **Na prvý zle zvládnutý incident reagujte okamžite a viditeľne**; mlčanie
  potvrdí presne ten strach, ktorý obchádzanie poháňa.
- **Uvažovanie o ochranných metrikách a predchádzaní obchádzaniu transparentne
  zdieľajte** s meranými tímami a budujte partnerstvo, nie policajný vzťah.

## Odkazy a ďalšie čítanie

- *Drive: The Surprising Truth About What Motivates Us*, by Daniel H. Pink
  (vnútorná verzus vonkajšia motivácia, priamo relevantné pre to, prečo strach
  kazí správanie riadené metrikami).
- *The Tyranny of Metrics*, by Jerry Z. Muller (organizačné a kultúrne náklady
  zle zavedených programov metrík).
- *Site Reliability Engineering: How Google Runs Production Systems*, by
  Betsy Beyer, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds.
  (zásady kultúry bez obviňovania, ktoré táto téma rozširuje z reakcie na
  incidenty na zavádzanie programov metrík vo všeobecnosti).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (výskum organizačnej kultúry, na ktorom stojí
  dôveryhodná a výkonná prax inžinierskych metrík).
