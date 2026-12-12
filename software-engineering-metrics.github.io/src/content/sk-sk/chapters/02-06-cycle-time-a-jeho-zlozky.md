# 2.6 Cycle time a jeho zložky

## Prehľad a motivácia

**Cycle time** je vnútorný rozpad času toku zmeny (téma 2.4) na jednotlivé
inžinierske etapy: čas kódovania, čas revízie, čas testovania a čas
nasadenia, niekedy ďalej rozdelený na čas do prevzatia (ako dlho zmena čaká,
kým na nej niekto začne pracovať) a aktívny čas (ako dlho to trvá, keď už
niekto začal). Kým čas toku dáva jediné číslo o tom, ako dlho trvá zmena od
začiatku do konca celým hodnotovým tokom, [cycle time](https://en.wikipedia.org/wiki/Cycle_time) hovorí, kam ten
čas skutočne ide, keď práca dorazí k inžinierstvu, a to je diagnostická
vrstva, ktorú téma 2.4 sľúbila pod svojím súhrnným číslom.

Toto rozlíšenie je dôležité, pretože „lead time je pridlhý“ sám o sebe nie je
použiteľný. Tím, ktorého lead time ovláda čas kódovania, potrebuje iný zásah
než tím, ktorého lead time ovláda trojdňový rad na revíziu, a ten zase iný
než tím, ktorý väčšinu času stráca na nestabilnej a pomalej sade testov. Bez
rozkladu cycle time tímy zvyknú úzke hrdlo hádať a hádajú zle dosť často na
to, aby oprava nesprávnej etapy premárnila skutočné úsilie, kým skutočné
obmedzenie ostane nedotknuté.

Pre veľké tímy rozklad cycle time mení celoorganizačné zhoršenie lead time zo
záhady na konkrétny a riešiteľný problém. Keď desiatky tímov zdieľajú
spoločnú infraštruktúru, spoločné úzke hrdlo v revízii alebo spoločná pomalá
pipeline CI môže rovnako ťahať lead time všetkých tímov nadol a len
porovnanie cycle time naprieč tímami odhalí túto spoločnú koreňovú príčinu,
namiesto toho, aby si každý tím samostatne hádal vlastné lokálne
vysvetlenie.

## Kľúčové zásady

- **Cycle time vysvetľuje lead time, nenahrádza ho.** Uvádzajte oboje spolu,
  cycle time ako diagnostiku a lead time ako súhrn.
- **Čakací čas zvyčajne prevláda nad aktívnym.** Väčšina zdržania pri
  dodávaní softvéru pochádza z toho, že práca nečinne leží v rade, nie z
  aktívnej námahy (téma 2.5 to priamo rozoberá cez efektivitu toku).
- **Skôr než navrhnete nápravu, rozložte čas podľa etáp.** Náprava mierená na
  nesprávnu etapu mrhá úsilím a môže demoralizovať tím, od ktorého sa žiada
  „pracovať rýchlejšie“, keď bolo skutočné úzke hrdlo inde.
- **Spoločné úzke hrdlo naprieč mnohými tímami je príležitosťou na investíciu
  do platformy,** nie len sériou problémov jednotlivých tímov.
- **Údaje o cycle time sú vystavené rovnakým rizikám obchádzania ako čas toku**
  (téma 2.4): sledujte hranice etáp, ktoré sa potichu posúvajú, aby číslo
  vyzeralo lepšie.

## Odporúčania

### Každú hranicu etapy výslovne inštrumentujte

Rozdeľte cestu zmeny na pomenované etapy s jasnými a inštrumentovateľnými
hranicami: kódovanie (od prvého commitu po otvorenie pull requestu),
prevzatie (od otvorenia pull requestu po prvú revíziu), revízia (od prvej
revízie po schválenie) a nasadenie (od schválenia po produkciu). Časové
značky každého prechodu zachytávajte automaticky z udalostí správy verzií a
CI/CD, nie z vlastného hlásenia etáp, a uplatnite tú istú zásadu
inštrumentácie pred vlastným hlásením z témy 1.5.

### V rámci každej etapy oddeľte čakanie od aktívneho času

V rámci revízie napríklad rozlišujte čas, keď pull request leží nedotknutý a
čaká, kým recenzent začne (čakací čas), od času, ktorý trvá aktívny rozhovor o
revízii, keď už začne (aktívny čas). Toto rozlíšenie zvyčajne ukáže, že
dominantným nákladom je čakanie v rade, nie námaha, čo ukazuje na úplne inú
nápravu (viac kapacity recenzentov, lepšie upozornenia, menšie pull requesty
na revíziu) než oprava mierená na zrýchlenie samotných revíznych rozhovorov.

### Skôr než budete diagnostikovať tím po tíme, hľadajte spoločné úzke hrdlo

Keď viaceré tímy vykazujú tú istú etapu ako dominantné zdržanie, pomalú
spoločnú pipeline CI, preťažený spoločný okruh recenzentov, zriedkavý
spoločný vydávací vlak, táto spoločná príčina je príležitosťou na investíciu
na úrovni platformy, nie sériou nesúvisiacich lokálnych problémov. Údaje o
cycle time naprieč tímami zámerne agregujte, aby ste tento vzor hľadali skôr,
než budete predpokladať, že úzke hrdlo každého tímu je jedinečné.

### Pomocou cycle time stanovte realistické, etapové ciele zlepšenia

Namiesto jedného cieľa „skráťte lead time o 20 %“, ktorý tímu nedáva návod,
kam sa sústrediť, stanovte z rozkladu cycle time etapový cieľ: „skrátiť
mediánový čas čakania na revíziu z dvoch dní na štyri hodiny“. Konkrétny cieľ
pre určitú etapu sa tímu ľahšie plní a ľahšie sa overuje, že bol skutočne
dosiahnutý zmenou procesu a nie nesúvisiacim posunom inde.

### Sledujte obchádzanie cez hranice etáp

Tak ako sa môžu posúvať začiatok a koniec času toku (téma 2.4), aj hranice
jednotlivých etáp cycle time sa môžu posúvať tak, aby lichotili číslu
konkrétnej etapy bez skutočného zlepšenia, napríklad keď sa revízia označí za
„začatú“ v momente priradenia recenzenta, nie keď zmenu naozaj začne čítať.
Pravidelne auditujte inštrumentáciu hraníc etáp voči zdokumentovanej
definícii.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Hrubý cycle time (dve či tri etapy) | Jednoduchý na inštrumentáciu aj vysvetlenie | Nemusí určiť skutočné úzke hrdlo dosť presne na konanie |
| Jemný cycle time (veľa etáp, rozdelenie čakanie a aktívny čas) | Presná diagnostika, použiteľné etapové ciele | Viac námahy s inštrumentáciou; viac čísel na údržbu a vysvetľovanie |
| Kontrola cycle time tím po tíme | Prispôsobená skutočnému postupu každého tímu | Môže prehliadnuť spoločné úzke hrdlo naprieč tímami skryté za podobnými lokálnymi číslami |
| Agregovaná kontrola cycle time naprieč tímami | Odhalí spoločné úzke hrdlá na úrovni platformy | Na zmysluplnosť vyžaduje zjednotené definície etáp naprieč tímami |

Hlavným napätím je **presnosť diagnostiky verzus cena inštrumentácie**.
Jemnejšie sledovanie cycle time dáva použiteľnejšiu diagnózu, ale stojí viac
na vybudovanie a údržbu a pridáva viac čísel, ktorým tím musí rozumieť a
dôverovať. Napätie vyriešte tak, že začnete hrubo (kódovanie, revízia,
nasadenie) a jemnejšie delenia, čakanie verzus aktívny čas v rámci konkrétnej
etapy, pridáte až vtedy, keď sa táto etapa potvrdí ako skutočné a opakujúce
sa úzke hrdlo, ktoré si dodatočnú inštrumentáciu zaslúži.

## Otázky na diskusiu s vaším tímom

1. **Keby sa dnes lead time zhoršil, vedeli by sme do hodiny povedať, ktorá
   konkrétna etapa je zodpovedná, z údajov a nie z dohadov?** Toto je
   základný test, či vaša inštrumentácia cycle time skutočne plní svoj
   diagnostický účel. Ak je poctivá odpoveď nie, medzeru sa oplatí zaplniť
   skôr, než príde ďalšie zhoršenie.

2. **Koľko zdržania v našej dominantnej etape je čakanie a koľko aktívny
   čas?** Väčšina tímov predpokladá, že obmedzením je aktívna námaha, kým to
   neoverí, hoci väčším nákladom býva čakanie v rade. Pri najpomalšej etape
   vytiahnite skutočný rozpad a overte, či predpoklad platí.

3. **Majú viaceré tímy tú istú dominantnú etapu, čo naznačuje nápravu na
   úrovni platformy a nie tímu?** Agregujte údaje o cycle time naprieč tímami
   a výslovne hľadajte tento vzor skôr, než budete predpokladať, že pomalosť
   každého tímu má lokálnu príčinu.

4. **Stanovili sme etapové ciele zlepšenia, alebo len jeden celkový cieľ lead
   time bez návodu, kam sa sústrediť?** Vágny cieľ necháva tím hádať, kam
   investovať úsilie; etapový nie. Porovnajte súčasné ciele s týmto
   rozlíšením.

5. **Posunula sa niektorá hranica etapy v našej inštrumentácii časom od
   zdokumentovanej definície?** Hranice etáp sú vystavené rovnakému
   definičnému posunu ako samotný čas toku (téma 2.4). Auditujte vzorku
   nedávnych prechodov medzi etapami voči písomnej definícii.

6. **Ako sa v našich údajoch o cycle time prejavuje kultúra dôkladnej revízie
   verzus kultúra dôvery?** Tím s veľmi dôkladnou viackolovou revíziou ukáže
   dlhší čas v etape revízie než tím, ktorý dôveruje zlúčeniu s jedným
   schválením; prediskutujte, či vaša súčasná rovnováha odráža zámernú voľbu
   alebo nepreverenú predvoľbu.

## Pohľad podľa sektorov

**Startup.** Cycle time zvyčajne ovláda čas kódovania, nie etapy revízie či
nasadenia, jednoducho preto, že procesu je minimum. Keď tím prerastie hŕstku
inžinierov, začnite sledovať najmä čas čakania na revíziu, pretože to je
zvyčajne prvá etapa, ktorá sa spomalí, keď práca viacerých ľudí musí prejsť
cez menej dostupných recenzentov.

**Malá firma.** Základná analytika platformy správy verzií zvyčajne ponúka
dosť etapového časovania (čas do prvej revízie, čas do zlúčenia) bez vlastnej
inštrumentácie. Sústreďte sa najprv na etapu revízie, pretože je najčastejším
skorým úzkym hrdlom a najľahšie sa napravuje malou zmenou procesu, napríklad
rotáciou recenzentov.

**Podnik.** Spoločné úzke hrdlá naprieč desiatkami tímov sú časté a ich
nájdenie má veľkú páku: jediný preťažený spoločný rad CI alebo povinný
centrálny revízny krok môže potichu zdaňovať lead time v celej organizácii.
Investujte zámerne do agregácie cycle time naprieč tímami, aby tieto
spoločné obmedzenia vyplávali, namiesto toho, aby každý tím diagnostikoval
sám.

**Štát.** Údaje o cycle time sú silným a konkrétnym nástrojom na zdôvodnenie
modernizácie procesov skeptickým zainteresovaným, pretože „čakanie na
revíziu trvá v priemere štyri dni kvôli jedinej preťaženej schvaľovacej role“
je oveľa presvedčivejší a konkrétnejší argument za investíciu než abstraktné
tvrdenie „náš proces je pomalý“.

## Príklady

**Podnik.** Vedenie inžinierstva firmy cloudovej infraštruktúry si všimlo, že
lead time sa zhoršuje takmer vo všetkých tímoch naraz. Agregácia cycle time
naprieč tímami odhalila, že dominantnou a spoločnou príčinou je čakanie na
revíziu, nie aktívny čas revízie: malý centralizovaný tím bezpečnostnej
revízie sa stal úzkym hrdlom, keď počet tímov vyžadujúcich jeho schválenie
rástol rýchlejšie než on sám. Rozšírenie a vyškolenie širšej skupiny
bezpečnostne certifikovaných recenzentov, nie žiadosť jednotlivým tímom, aby
nejako kódovali či testovali rýchlejšie, spoločné úzke hrdlo odstránilo a za
štvrťrok vrátilo lead time všade nadol.

**Štát.** Tím digitálnych služieb štátnej vlády bol pod tlakom skrátiť lead
time a najprv zareagoval tým, že požiadal inžinierov, aby pracovali
rýchlejšie, čo je prirodzený, ale napokon nepomáhajúci inštinkt. Rozklad
cycle time ukázal, že aktívny čas kódovania sa medziročne takmer nezmenil;
takmer celé zhoršenie pochádzalo z rastúceho radu v povinnej etape revízie
architektúry zavedenej pred osemnástimi mesiacmi ako opatrenie súladu. Tím
túto revíziu prepracoval na ľahší, podľa rizika odstupňovaný proces pre
nízkorizikové zmeny, čím čakanie na revíziu výrazne skrátil a pri skutočne
vysokorizikových zmenách zachoval plnú prísnosť revízie.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom rozkladu cycle time je cielená a účinná investícia: organizácia,
ktorá presne vie, ktorá etapa je úzkym hrdlom, môže opraviť práve ju, namiesto
rozprestretia úsilia po celom procese v nádeji, že niečo pomôže. Príklad s
bezpečnostnou revíziou vyššie je typický: presne mierená náprava, rozšírenie
jedného konkrétneho preťaženého zdroja, vyriešila celoorganizačný problém
oveľa lacnejšie, než by to urobila široká nezameraná iniciatíva „zrýchlime
dodávanie“.

Celkové náklady vlastníctva sú námaha s inštrumentáciou na spoľahlivé
zachytávanie časových značiek etáp a priebežná disciplína pravidelného
auditu hraníc etáp na posuny. Ten náklad sa oplatí, pretože alternatíva,
hádanie úzkych hrdiel a oprava nesprávnej etapy, časom premrhá oveľa viac
inžinierskeho úsilia, než stojí samotná inštrumentácia.

## Antivzory a úskalia

- **Reakcia na zhoršenie lead time bez diagnostiky cycle time:** často vedie k
  oprave nesprávnej etapy.
- **Predpoklad, že dominantným nákladom je aktívna námaha, nie čakanie:**
  zvyčajne nesprávny; vo väčšine skutočných pipeline prevláda čakanie v rade
  (téma 2.5).
- **Prehliadnutie spoločného úzkeho hrdla naprieč tímami pri kontrole cycle
  time iba tím po tíme:** ponechá neobjavenú nápravu s veľkou pákou na úrovni
  platformy.
- **Stanovenie vágneho celkového cieľa lead time bez etapového návodu:**
  necháva tímy hádať, kam sústrediť úsilie.
- **Definičný posun hraníc etáp:** lichotí číslu konkrétnej etapy bez
  skutočného zlepšenia.
- **Inštrumentovanie každej možnej jemnej etapy skôr, než sa potvrdí, že
  niektorá z nich je skutočným úzkym hrdlom:** mrhá námahou na detail, ktorý
  zatiaľ neinformuje rozhodnutie.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Cycle time sa vôbec nerozkladá; pri zhoršení lead
  time tímy úzke hrdlá hádajú.
- **Úroveň 2, Rozvoj:** Niektoré tímy neformálne sledujú hrubé časovanie
  etáp, ale neexistuje dôsledná inštrumentácia ani porovnanie naprieč
  tímami.
- **Úroveň 3, Štandardizácia:** Hranice etáp sa dôsledne inštrumentujú v celej
  organizácii a v dominantných etapách sa čakací čas oddeľuje od aktívneho.
- **Úroveň 4, Riadenie:** Agregácia cycle time naprieč tímami aktívne vynáša
  na svetlo spoločné úzke hrdlá; etapové ciele zlepšenia nahrádzajú vágne
  celkové ciele lead time.
- **Úroveň 5, Orchestrácia:** Údaje o cycle time priamo určujú priority
  investícií do platformy a organizácia vie ukázať konkrétne cielené
  nápravy, rozšírený okruh recenzentov, rýchlejšiu spoločnú pipeline, ktoré
  merateľne skrátili lead time mnohým tímom naraz.

## Námety na diskusiu

1. Aká je naša súčasná dominantná etapa a ako veľmi sme si touto odpoveďou istí?
2. Koľko z času tejto etapy je čakanie a koľko aktívny čas?
3. Majú niektoré tímy to isté úzke hrdlo, čo naznačuje nápravu na úrovni platformy?
4. Kedy sme naposledy stanovili etapový namiesto celkového cieľa zlepšenia dodávania?
5. Zmenila sa niekedy v našich nástrojoch definícia hranice etapy bez dokumentácie?

## Hlavné poznatky

- Cycle time **rozkladá čas toku** na inžinierske etapy, kódovanie, revíziu,
  testovanie, nasadenie, a je diagnostickou vrstvou pod týmto súhrnným
  číslom.
- V rámci každej etapy oddeľte **čakací čas od aktívneho**; čakanie v rade
  zvyčajne prevláda nad námahou (téma 2.5).
- Skôr než budete predpokladať, že spomalenie je špecifické pre tím,
  hľadajte **spoločné úzke hrdlá naprieč tímami**; spoločná príčina býva
  príležitosťou na investíciu do platformy.
- Stanovujte **etapové ciele zlepšenia**, nie vágne celkové, aby tímy presne
  vedeli, kam sa sústrediť.
- Hranice etáp sú vystavené rovnakému riziku **definičného posunu** ako čas
  toku; pravidelne ich auditujte.
- Téma 2.7 dáva matematiku, Littlov zákon, za tým, prečo sa rozpracovaná
  práca a cycle time hýbu spolu.

## Odkazy a ďalšie čítanie

- *The Principles of Product Development Flow*, by Donald G. Reinertsen
  (teória radov a uvažovanie o veľkosti dávky pod analýzou cycle time).
- *Actionable Agile Metrics for Predictability*, by Daniel S. Vacanti
  (meranie dodávania softvéru založené na cycle time a toku).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (lead time a jeho vzťah k výkonnosti dodávania).
- *The Goal*, by Eliyahu M. Goldratt (teória obmedzení a zásada nájsť a
  odstrániť skutočné úzke hrdlo namiesto optimalizácie všade).
