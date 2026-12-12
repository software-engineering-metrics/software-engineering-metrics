# 8.4 Model zrelosti programov inžinierskych metrík

## Prehľad a motivácia

Každá téma v častiach 1 až 7 tejto knihy sa končí vlastným päťúrovňovým
[modelom zrelosti](https://en.wikipedia.org/wiki/Capability_Maturity_Model),
vymedzeným pre konkrétnu rodinu metrík tej témy.
Táto téma robí niečo iné: ustúpi o krok a pýta sa, ako vyzerá zrelosť
*programu* metrík ako celku, teda organizačnej schopnosti, ktorá všetky tie
jednotlivé metriky spoločne vytvára, spravuje a podľa nich koná. Organizácia
môže byť pri zrelosti jednotlivých metrík DORA na úrovni 4 a pritom na úrovni 1
v celkovej zrelosti programu, ak má napríklad výbornú inštrumentáciu, ale žiadnu
správu (téma 1.4), alebo výborné jednotlivé metriky, ale zavádzanie poháňané
strachom (téma 8.3), ktoré skazilo základné údaje bez ohľadu na to, ako dobre
bola každá metrika navrhnutá.

Model tejto témy stojí na piatich rozmeroch, ktoré pretínajú každú rodinu
metrík v knihe: správa a vlastníctvo (téma 1.4), kvalita inštrumentácie (téma
1.5), rovnováha výsledkov a výstupov (téma 1.3, téma 7.4), kultúrna dôvera (téma
8.3) a neustále zlepšovanie (disciplína vyraďovania a revízie, ktorú téma 1.1
zaviedla na samom začiatku knihy). Celková zrelosť programu organizácie je
reálne minimom, nie priemerom, týchto piatich rozmerov, pretože vážna slabina v
ktoromkoľvek z nich, najmä v kultúrnej dôvere, môže podkopať hodnotu sily vo
všetkých ostatných, presne ako priamo tvrdila téma 8.3.

Pre veľké tímy dáva tento zjednotený model vedeniu jediný poctivý nástroj na
sebahodnotenie organizácie, odlišný od kontrol zrelosti po jednotlivých témach v
celej knihe a doplňujúci ich. Podniky porovnávajúce zrelosť metrík medzi
obchodnými jednotkami aj štátne organizácie vykazujúce zrelosť programu
dozorným orgánom majú úžitok z tohto jediného prierezového hodnotenia namiesto
toho, aby museli samy skladať štyridsaťsedem samostatných hodnôt zrelosti po
témach do súdržného celkového obrazu.

## Kľúčové zásady

- **Zrelosť programu je minimom jeho rozmerov, nie priemerom.** Vážna slabina v
  kultúrnej dôvere podkopáva silu všade inde.
- **Piatimi prierezovými rozmermi sú správa, inštrumentácia, rovnováha
  výsledkov, kultúrna dôvera a neustále zlepšovanie.** Každý rozmer spája vlákna
  z mnohých jednotlivých tém.
- **Tento model dopĺňa, nie nahrádza, modely zrelosti jednotlivých tém.** Pre
  úplný obraz používajte oba spolu.
- **Sebahodnotenie má byť poctivé a konkrétne, nie ambiciózne.** Hodnoťte, kde
  naozaj ste, s konkrétnymi dôkazmi, nie kde chcete byť.
- **Posun medzi úrovňami vyžaduje zámernú investíciu,** nie len plynutie času;
  zrelosť sa nehromadí sama.

## Odporúčania

### Každý z piatich rozmerov posúďte nezávisle na základe konkrétnych dôkazov

Pri správe overte, či má každá metrika s následkami menovaného vlastníka a
zdokumentovanú chartu (téma 1.4). Pri inštrumentácii overte, či metriky
pochádzajú z automatizovaných zdrojov namiesto vlastného hlásenia všade, kde sa
dá (téma 1.5). Pri rovnováhe výsledkov vypočítajte skutočný pomer metrík
vážených k výsledkom a k výstupu na hlavných dashboardoch (téma 7.4). Pri
kultúrnej dôvere poctivo posúďte, či história zavádzania niekedy zahŕňala zle
zvládnuté trestajúce použitie metriky a ako sa riešilo (téma 8.3). Pri
neustálom zlepšovaní overte, či má organizácia zdokumentovanú históriu
vyraďovania metrík, ktoré si prestali zarábať na svoje miesto (téma 1.1).
Každý rozmer ohodnoťte nezávisle a až potom ich spojte.

### Ako poctivé celkové skóre berte minimum rozmerov

Odolajte pokušeniu spriemerovať päť skóre rozmerov do jediného lichotivejšieho
celku. Program s výbornou inštrumentáciou (úroveň 4), ale slabou kultúrnou
dôverou (úroveň 1), nie je v žiadnom zmysluplnom zmysle programom úrovne 2 či 3;
slabý rozmer aktívne podkopáva hodnotu silných, pretože nedôveryhodné údaje
skazené obchádzaním zo strachu nezachráni to, že sa zbierali s výbornou
inštrumentáciou. Vykazujte minimum poctivo, hoci dáva menej lichotivý celkový
obraz než priemer.

### Tento model používajte popri modeloch po témach, nie namiesto nich

Tento zjednotený model odpovedá na otázku „ako zrelý je náš program ako celok“;
jednotlivé modely po témach v častiach 2 až 8 odpovedajú na otázku „ako zrelá je
naša prax pre túto konkrétnu metriku“. Používajte oboje: zjednotený model na
určenie, ktorý prierezový rozmer najviac potrebuje investíciu, a modely po témach
na identifikovanie konkrétnych rodín metrík, ktoré v tom rozmere najviac
potrebujú pozornosť.

### K hodnoteniu sa vracajte v pevnom rytme, nie len keď to vyvolá kríza

Podľa dôslednej disciplíny správy tejto knihy (téma 1.4) prehodnocujte zrelosť
programu pravidelne, bežne ročne, nie len po tom, čo otázku vynúti kríza
(objavený incident obchádzania, verejná správa poškodzujúca dôveryhodnosť).
Program, ktorý svoju zrelosť skúma len reaktívne, premárni šancu zachytiť a
riešiť slabnúci rozmer skôr, než vyvolá skutočný drahý incident.

### Nízke skóre berte poctivo ako východisko pre investíciu, nie ako nedostatočnú známku

Podľa diagnostického, nie hodnotiaceho, zarámovania, ktoré téma 1.1 zaviedla pre
celú knihu, použite nízke skóre zrelosti v ktoromkoľvek rozmere ako východisko
zámerného investičného plánu (mapa zavádzania z témy 8.5 je priamym ďalším
krokom), nie ako verdikt, z ktorého sa treba cítiť zle. Väčšina organizácií pri
poctivom hodnotení niekde v tomto modeli nájde skutočné slabiny; produktívnou
reakciou je cielená investícia, nie obranný postoj voči skóre.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Priemerovanie piatich skóre rozmerov | Dáva jediné jednoduché, lichotivejšie číslo | Skrýva kritickú slabinu v jednom rozmere, ktorá podkopáva zvyšok |
| Branie minima rozmerov | Poctivé, použiteľné, správne určuje skutočné obmedzenie | Môže pôsobiť odrádzajúco, ak jeden rozmer výrazne zaostáva |
| Používanie len modelov po témach | Podrobné usmernenie špecifické pre metriky | Chýba prierezový pohľad na celkové zdravie programu |
| Používanie len tohto zjednoteného modelu | Jednoduché, na vysokej úrovni | Chýba konkrétny použiteľný detail z modelov po témach |

Hlavným napätím je **jednoduchosť verzus poctivosť**, s ozvenou varovania témy
5.5 pred falošne presným jediným číslom. Priemerované skóre sa ľahšie a
príjemnejšie vykazuje, ale aktívne skrýva skutočné obmedzenie celkovej
dôveryhodnosti a hodnoty programu. Napätie vyriešte v prospech poctivosti:
vykazujte minimum a pre úplný, presný a použiteľný obraz používajte spolu tento
zjednotený model aj modely jednotlivých tém.

## Otázky na diskusiu s vaším tímom

1. **Akú úroveň pri poctivom a nezávislom posúdení skutočne dosahuje každý z
   piatich rozmerov, správa, inštrumentácia, rovnováha výsledkov, kultúrna
   dôvera a neustále zlepšovanie?** Výslovne prejdite každý rozmer na základe
   konkrétnych dôkazov, nie dojmu, a až potom ich spojte do celkového
   hodnotenia.

2. **Ktorý je náš najslabší rozmer a zodpovedá to našej intuícii o celkovom
   zdraví programu, alebo to odhaľuje niečo, čo sme doteraz priamo
   nepomenovali?** Nízke skóre najmä v kultúrnej dôvere napríklad môže podkopať
   dôveru v údaje, ktoré inak pôsobia technicky výborne.

3. **Spriemerovali sme silné a slabé stránky do lichotivejšieho celkového obrazu
   namiesto poctivého vykazovania najslabšieho rozmeru ako skutočného
   obmedzenia?** Buďte úprimní o tom, ako organizácia doteraz hovorila o
   zrelosti vlastných metrík.

4. **Kedy sme naposledy formálne prehodnotili celkovú zrelosť programu a
   vyvolala to kríza, alebo zámerný pravidelný rytmus?** Ak len kríza,
   prediskutujte, ako by mal vyzerať pravidelný rytmus hodnotenia.

5. **Ako by konkrétne v ďalšom štvrťroku vyzerala cielená investícia do nášho
   najslabšieho rozmeru?** Prejdite priamo od hodnotenia k činu a prepojte
   diagnostiku tejto témy s mapou zavádzania z témy 8.5.

6. **Ako by sa naše sebahodnotenie porovnalo s poctivým externým preskúmaním od
   niekoho mimo organizácie?** Táto otázka overuje, či aj vaše interné
   hodnotenie nepodlieha tomu istému optimistickému skresleniu, pred ktorým
   kniha všade varuje, čo sa oplatí občas preveriť skutočne vonkajším pohľadom.

## Pohľad podľa sektorov

**Startup.** Formálne päťrozmerné hodnotenie je vo veľmi malom rozsahu
pravdepodobne zbytočné, keďže neformálne povedomie zvyčajne pokrýva väčšinu
toho, čo by model odhalil. Zvykom, ktorý sa oplatí prijať skoro, je jednoducho
úprimnosť najmä o kultúrnej dôvere, pretože skorá kultúra metrík mladej firmy
kladie základ, ktorý sa po výraznom raste organizácie mení oveľa ťažšie.

**Malá firma.** Jednoduchý poctivý neformálny prechod piatimi rozmermi raz ročne,
aj bez formálneho bodovania, zachytí väčšinu hodnoty témy bez potreby
štruktúrovaného procesu hodnotenia v tomto rozsahu.

**Podnik.** Tento zjednotený model je obzvlášť cenný na férové porovnanie
zrelosti metrík medzi mnohými obchodnými jednotkami, pretože porovnávanie tému
po téme v desiatkach tímov by bolo ťažkopádne. Použite ho na prioritizáciu
celoorganizačnej investície do rozmeru, ktorý vykazuje najrozšírenejšiu slabinu
naprieč jednotkami.

**Štát.** Zdokumentované poctivé sebahodnotenie zrelosti pomocou tohto
zjednoteného modelu je skutočne užitočným artefaktom na preukázanie dôslednosti
programu dozornému orgánu, ak sa robí poctivo, nie ambiciózne. Zvážte pravidelné
externé preskúmanie samotného sebahodnotenia, najmä rozmeru kultúrnej dôvery,
ktorý sa z čisto vnútorného pohľadu posudzuje presne najťažšie.

## Príklady

**Podnik.** Počiatočné sebahodnotenie firmy logistických technológií dalo
rozmeru inštrumentácie úroveň 4 (automatizované komplexné údaje z pipeline a
systémov), ale rozmeru kultúrnej dôvery úroveň 1 po neriešenom incidente
zneužitia metrík spred dvoch rokov, ktorý sa nikdy priamo neuznal ani
nenapravil (s priamou ozvenou štátneho príkladu z témy 8.3). Prvým inštinktom
vedenia bolo spriemerovať to do slušného celkového obrazu úrovne 2 či 3;
poctivejšie uplatnenie bodovania podľa minima z tejto témy správne určilo
kultúrnu dôveru ako skutočné obmedzenie hodnoty celého programu, pretože aj
výborná inštrumentácia produkovala údaje, ktorým inžinieri vediaci o minulom
incidente stále plne nedôverovali a do ktorých poctivo nehlásili. Priamym
dôsledkom tohto poctivého hodnotenia založeného na minime dostala cielená
investícia do nápravy kultúrnej dôvery podľa usmernenia témy 8.3 prednosť pred
ďalšou investíciou do inštrumentácie.

**Štát.** Národný štatistický úrad pri prvom formálnom sebahodnotení zrelosti
pomocou tohto zjednoteného modelu ako súčasti širšej revízie správy
technológií zistil, že rozmer správy dopadol dobre (jasné vlastníctvo,
zdokumentované charty), ale rozmer rovnováhy výsledkov slabo, pričom drvivú
väčšinu sledovaných metrík tvorili metriky výstupu a aktivity, hoci technické
vedenie úradu argument časti 7 o vážení k výsledkom intelektuálne dobre chápalo.
Toto poctivé konkrétne zistenie namiesto vágneho pocitu „mali by sme viac merať
výsledky“ dalo následnému investičnému plánu úradu (téma 8.5) konkrétne
východisko založené na dôkazoch a následná správa pre dozornú radu úradu toto
hodnotenie zrelosti výslovne uviedla ako základ presmerovanej investičnej
stratégie metrík.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom poctivého sebahodnotenia zrelosti podľa minima je správne určenie
skutočného obmedzenia hodnoty programu metrík namiesto ďalšieho investovania do
už silného rozmeru, kým slabý ďalej podkopáva dôveryhodnosť celého programu,
presne vzor, ktorý ilustrujú oba príklady vyššie. Tento zacielovací účinok je
hlavnou hodnotou modelu: smeruje obmedzenú investíciu do zlepšenia tam, kde
skutočne posunie celkovú zrelosť programu, nie tam, kde sa náhodou investuje
najľahšie či najznámejšie.

Celkové náklady vlastníctva sú samotné úsilie o hodnotenie, skromné a
pravidelné, zvážené voči riziku ďalšieho investovania do už silného rozmeru, kým
neriešený slabý, najmä kultúrna dôvera, potichu ďalej kazí hodnotu všetkého
ostatného, čo program vybudoval.

## Antivzory a úskalia

- **Priemerovanie skóre rozmerov do lichotivejšieho celku:** skrýva skutočné
  obmedzenie celkovej hodnoty programu.
- **Hodnotenie len ambiciózne, podľa deklarovanej politiky namiesto skutočnej
  praxe:** vytvára nepresný, prehnane optimistický obraz.
- **Používanie tohto zjednoteného modelu ako náhrady, nie doplnku, modelov po
  témach:** stráca konkrétny použiteľný detail, ktorý tie modely poskytujú.
- **Prehodnocovanie až po tom, čo otázku vynúti kríza:** premárni šancu
  proaktívne zachytiť a riešiť slabnúci rozmer.
- **Brať nízke skóre ako nedostatočnú známku namiesto východiska pre
  investíciu:** pozýva obranný postoj namiesto produktívnej diagnostickej
  reakcie, ktorú kniha všade odporúča.
- **Nikdy nehľadať poctivý externý pohľad na sebahodnotenie:** hrozí, že to isté
  optimistické skreslenie, pred ktorým kniha varuje, ovplyvní samotné
  hodnotenie.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Formálne prierezové hodnotenie neexistuje;
  jednotlivé rodiny metrík sa možno hodnotia nezávisle, ale celkové zdravie
  programu sa neskúma.
- **Úroveň 2, Rozvoj:** Existuje určité neformálne povedomie o celkových
  silných a slabých stránkach programu, ale štruktúrované päťrozmerné
  hodnotenie sa neurobilo.
- **Úroveň 3, Štandardizácia:** V celej organizácii sa na konkrétnych dôkazoch
  robí štruktúrované poctivé päťrozmerné hodnotenie podľa minima.
- **Úroveň 4, Riadenie:** Hodnotenie sa pravidelne opakuje a jeho zistenia
  priamo a dôsledne informujú cielené investičné priority.
- **Úroveň 5, Orchestrácia:** Organizácia má preukázanú trvalú prax poctivého
  sebahodnotenia vrátane pravidelného externého preskúmania a vie ukázať
  konkrétne investičné rozhodnutia, ktoré priamo vyplynuli zo zistení
  hodnotenia.

## Námety na diskusiu

1. Aké je naše poctivé skóre založené na dôkazoch v každom z piatich rozmerov práve teraz?
2. Ktorý rozmer je naším skutočným obmedzením a zodpovedá to našej intuícii?
3. Spriemerovali sme niekedy skóre do lichotivejšieho obrazu, než by ukázalo minimum?
4. Kedy sme naposledy formálne prehodnocovali a bolo to proaktívne, alebo vyvolané krízou?
5. Čo by pravdepodobne odhalilo poctivé externé preskúmanie nášho sebahodnotenia?

## Hlavné poznatky

- Zrelosť programu pokrýva päť prierezových rozmerov: **správu, inštrumentáciu,
  rovnováhu výsledkov, kultúrnu dôveru a neustále zlepšovanie**.
- Celková zrelosť je **minimom rozmerov, nie priemerom**; slabina v kultúrnej
  dôvere podkopáva silu všade inde.
- Tento zjednotený model používajte **popri, nie namiesto**, modelov zrelosti
  jednotlivých tém v celej knihe.
- **Prehodnocujte v pravidelnom rytme** namiesto čakania, kým otázku vynúti
  kríza.
- Nízke skóre berte ako **poctivé východisko pre investíciu**, nie
  nedostatočnú známku, v súlade s diagnostickým zarámovaním tejto knihy.

## Odkazy a ďalšie čítanie

- *Capability Maturity Model Integration (CMMI)*, Software Engineering
  Institute (všeobecná metodika modelov zrelosti, z ktorej prístup tejto témy
  štrukturálne čerpá).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (výskumný základ modelov zrelosti jednotlivých tém,
  ktoré tento zjednotený model spája).
- *Measuring and Managing Performance in Organizations*, by Robert D.
  Austin (organizačné hodnotenie zdravia a dysfunkcií programu metrík).
- *The Fifth Discipline: The Art and Practice of the Learning
  Organization*, by Peter M. Senge (systémové organizačné sebahodnotenie a
  neustále zlepšovanie).
