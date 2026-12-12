# 8.1 Návrh dashboardu inžinierskych metrík

## Prehľad a motivácia

Každá metrika, ktorou sa táto kniha zaoberala, musí nakoniec žiť niekde, kam sa
skutoční ľudia naozaj pozerajú, a zle navrhnutý [dashboard](https://en.wikipedia.org/wiki/Dashboard_(business)) dokáže zmariť
starostlivú prácu všetkých predchádzajúcich tém: poctivé, dobre spravované
metriky spárované s ochrannými metrikami, predložené nepoctivo, preplnene alebo
nesprávnemu publiku, vyvolajú presne ten zmätok a nedôveru, ktorým sa táto kniha
snažila zabrániť. Táto téma je o konkrétnom remesle návrhu dashboardov: vybrať,
čo komu ukázať, poctivo to vizualizovať a celý artefakt usporiadať tak, aby sa
naozaj používal na rozhodovanie, nie aby sa ignoroval alebo, horšie, nesprávne
čítal.

Hlavnou disciplínou, ktorú táto téma odporúča, je návrh pre konkrétne publikum.
Dashboard pre denný standup jedného inžinierskeho tímu potrebuje iné metriky,
inú podrobnosť a inú vizuálnu hustotu než dashboard pre štvrťročnú revíziu
vrcholového vedenia a jediný univerzálny dashboard, ktorý sa snaží slúžiť obom,
zvyčajne neslúži dobre žiadnemu. Táto téma berie návrh dashboardov ako
skutočnú dizajnovú disciplínu, nie len dodatočné vykazovanie, a všade čerpá zo
zásad štatistickej poctivosti témy 1.6: každá vizualizačná voľba čitateľovi buď
pomáha, alebo bráni vyvodiť z údajov správny záver.

Pre veľké tímy je návrh dashboardov miestom, kde mnohé ochranné metriky tejto
knihy buď prežijú do praxe, alebo sa stratia. Podniky prevádzkujúce desiatky
tímových dashboardov potrebujú konzistentnosť bez strnulosti, spoločné
štandardy, ktoré stále dovoľujú naplniť špecifické potreby každého publika;
štátne organizácie, ktorých dashboardy môžu čeliť verejnej kontrole alebo slúžiť
ako základ dozorného vykazovania, potrebujú štandardy poctivej vizualizácie
odporúčané touto témou uplatňovať obzvlášť dôsledne, pretože zavádzajúci graf
odhalený externým posudzovateľom poškodzuje dôveryhodnosť ďaleko nad rámec
konkrétnej metriky.

## Kľúčové zásady

- **Navrhujte pre konkrétne publikum a rozhodnutie, nie pre úplné pokrytie.**
  Dashboard, ktorý sa snaží slúžiť každému, zvyčajne neslúži dobre nikomu.
- **Každá vizualizačná voľba buď pomáha, alebo aktívne zavádza.** Dôsledne
  uplatňujte štatistickú poctivosť témy 1.6: skutočný trend, poctivé osi,
  viditeľná neistota.
- **Menej dobre vybraných metrík poráža úplné pokrytie.** Priebežná zásada
  knihy od témy 1.1 platí priamo pre návrh dashboardov.
- **Dashboard potrebuje vlastníka a rytmus revízií** ako každá iná spravovaná
  metrika (téma 1.4), inak sa rozpadne na neudržiavaný, nedôveryhodný artefakt.
- **Ochranné páry patria na ten istý pohľad.** Stimulovanú metriku nikdy
  neoddeľujte od jej ochrannej metriky na rôzne dashboardy či rôzne sekcie.

## Odporúčania

### Navrhnite odlišné dashboardy pre odlišné publiká a rozhodnutia

Budujte samostatné účelové pohľady namiesto jedného dashboardu pre všetkých:
tímový prevádzkový dashboard (denný či týždenný rytmus, podrobné metriky
dodávania a kvality pre potreby samotného tímu), dashboard pre vedenie (mesačný
či štvrťročný rytmus, vážený k výsledkom podľa témy 7.4, menej metrík, viac
kontextu) a tam, kde je to relevantné, dashboard navonok (pre zákazníkov, dozorné
orgány či verejnosť, starostlivo spravovaný s prísnosťou primeranou následkom
podľa témy 1.4). Každý slúži inému rozhodnutiu a mal by byť navrhnutý výslovne
pre to rozhodnutie, nie ako filtrovaný pohľad na jeden hlavný dashboard.

### Dôsledne uplatňujte štandardy poctivej vizualizácie

Zásady štatistickej poctivosti témy 1.6 berte ako tvrdé dizajnové požiadavky,
nie voliteľné vyleštenie: osi hodnôt začínajte od nuly, ak nie je
zdokumentovaná uvedená viditeľná výnimka, ukazujte trend v čase namiesto jedinej
snímky, pri zošikmených údajoch používajte mediány a percentily namiesto
priemerov a anotujte kontext (nasadenia, incidenty, organizačné zmeny), aby
čitateľ odlíšil skutočný posun od šumu. Vyhnite sa konkrétnym manipuláciám s
grafmi, ktoré téma 1.6 priamo pomenovala: dvojité osi naznačujúce falošnú
koreláciu, účelovo vybrané časové rozsahy a 3D efekty skresľujúce proporcie.

### Metriku nikdy neoddeľujte od jej párovej ochrannej metriky do rôznych pohľadov

Zásadu párovania s ochranou z témy 1.2 berte ako tvrdé pravidlo návrhu
dashboardov: frekvencia nasadzovania a miera neúspešných zmien (téma 2.10)
patria na ten istý pohľad, vždy viditeľné spolu, nikdy nerozdelené na
dashboard „rýchlosti“ a samostatný dashboard „kvality“, ktoré by rôzne publiká
mohli sledovať oddelene. Nie je to drobná preferencia rozloženia; oddelením
metriky od jej ochrany na rôznych dashboardoch sa znova vytvára presne to riziko
vystavenia stimulom, pred ktorým téma 1.2 varuje, hoci sa obe čísla technicky
niekde sledujú.

### Každému dashboardu prideľte menovaného vlastníka a rytmus revízií

Disciplínu správy z témy 1.4 uplatnite priamo na samotný dashboard, nie len na
jednotlivé metriky, ktoré zobrazuje: menujte vlastníka zodpovedného za
pokračujúcu presnosť a relevantnosť dashboardu a stanovte rytmus revízií, pri
ktorých sa metriky pridávajú, vyraďujú alebo prehodnocujú. Dashboard bez
vlastníka sa rozpadá presne ako metrika bez vlastníka (téma 1.4) a hromadia sa v
ňom zastarané dlaždice, ktoré nikto nemá právomoc ani povinnosť odstrániť.

### Vstavajte výslovné viditeľné vyhlásenie, na čo dashboard neslúži

Podľa rozlíšenia diagnostického a hodnotiaceho použitia z témy 1.1 na každom
dashboarde, ktorého metriky by sa mohli hodnoverne zneužiť na individuálne
hodnotenie, priamo a viditeľne uveďte, na čo dashboard neslúži: „tieto metriky
opisujú zdravie tímu a systému; pri hodnotení výkonu jednotlivcov sa
nepoužívajú.“ Toto výslovné vyhlásenie, uplatnené najmä na každý dashboard s
údajmi o aktivite (téma 3.4) či pohotovostnej záťaži (téma 6.3), je drobná
dizajnová voľba s neúmerne veľkým účinkom na zabránenie presne tomu
hodnotiacemu posunu, pred ktorým kniha všade varuje.

## Kompromisy: výhody a nevýhody

| Prístup | Výhody | Nevýhody |
| --- | --- | --- |
| Jediný komplexný dashboard pre všetky publiká | Jednoducho sa vybuduje a udrží jeden artefakt | Neslúži dobre žiadnemu konkrétnemu publiku; pre niekoho zahlcujúci, pre iného nedostatočný |
| Dashboardy pre konkrétne publiká | Každý dobre slúži svojmu rozhodnutiu | Viac artefaktov na budovanie, údržbu a udržiavanie konzistentnosti |
| Úplné pokrytie metrík na každom pohľade | Nič sa nevynechá | Únava z dashboardov; pochová metriky, na ktorých pre rozhodnutie publika skutočne záleží |
| Minimálny výber metrík riadený rozhodnutím na každom dashboarde | Cielený, použiteľný, ľahšie mu dôverovať | Vyžaduje zámernú disciplínu kurátorstva a hrozí vynechanie niečoho relevantného |

Hlavným napätím je **úplnosť verzus zameranie**, základné napätie témy 1.1
uplatnené konkrétne na návrh dashboardov. Komplexný dashboard pôsobí
bezpečnejšie, nič sa nevynecháva, ale zvyčajne slúži svojmu skutočnému publiku
horšie než zameraný dashboard postavený práve okolo rozhodnutí, ktoré to
publikum potrebuje robiť. Napätie vyriešte budovaním viacerých účelových
dashboardov namiesto jedného komplexného a prijmite mierne dodatočné náklady na
údržbu niekoľkých zameraných artefaktov výmenou za to, že každý bude pre svoje
publikum naozaj užitočný.

## Otázky na diskusiu s vaším tímom

1. **Snaží sa náš súčasný dashboard slúžiť viacerým publikám naraz, a ak áno,
   komu v skutočnosti slúži dobre?** Prejdite existujúci dashboard a
   identifikujte jeho skutočné hlavné publikum oproti zamýšľanému; nesúlad je tu
   bežný a oplatí sa ho priamo pomenovať.

2. **Oddeľuje niektorý z našich dashboardov stimulovanú metriku od jej párovej
   ochrannej metriky do rôznych pohľadov?** Skontrolujte súčasné dashboardy
   konkrétne na tento vzor a začnite od každej z metrík DORA z časti 2 a ich
   párovaní.

3. **Prešli by vizualizácie nášho dashboardu štandardmi poctivej vizualizácie
   témy 1.6: osi od nuly, trend namiesto snímky, mediány namiesto priemerov pri
   zošikmených údajoch?** Priamo preverte skutočné súčasné grafy voči tomuto
   zoznamu.

4. **Má každý dashboard, ktorý udržiavame, menovaného vlastníka a rytmus
   revízií, alebo niektoré jednoducho existujú bez toho, aby niekto zodpovedal
   za ich presnosť a relevantnosť?** Ak niektorému chýba menovaný vlastník,
   túto medzeru sa oplatí zaplniť okamžite, pretože dashboard bez vlastníka sa
   rozpadá presne ako metrika bez vlastníka.

5. **Uvádza každý dashboard, ktorého metriky by sa mohli hodnoverne zneužiť na
   individuálne hodnotenie, výslovne, na čo neslúži?** Konkrétne skontrolujte
   toto výslovné vyhlásenie na každom dashboarde s údajmi o aktivite či
   pohotovostnej záťaži.

6. **Keby sme dnes dashboardy prepracovali od nuly, publikum po publiku,
   počnúc rozhodnutím, ktoré každé publikum potrebuje urobiť, ako veľmi by sa
   výsledok líšil od toho, čo existuje dnes?** Tento myšlienkový experiment
   často odhalí, koľko štruktúry dashboardu sa nahromadilo zotrvačnosťou, nie
   zámerným návrhom.

## Pohľad podľa sektorov

**Startup.** Jediný jednoduchý dashboard je v tomto rozsahu zvyčajne primeraný,
pretože celý tím a vedenie sú často tá istá malá skupina ľudí, ktorá robí
prevažne tie isté rozhodnutia. Na štandardy poctivej vizualizácie a výslovné
vyhlásenie „nie na hodnotenie“ sa sústreďte aj v malom, pretože tieto zvyky sa
oveľa ľahšie zavádzajú skoro než dodatočne.

**Malá firma.** Väčšina hotových nástrojov poskytuje rozumné predvolené
dashboardy; hlavnou disciplínou je zúžiť ich na pár metrík, ktoré skutočne
informujú reálne rozhodnutie vo vašom konkrétnom podnikaní, namiesto
zobrazovania každej metriky, ktorú nástroj náhodou predvolene počíta.

**Podnik.** Hlavnou výzvou je tu konzistentnosť bez strnulosti: desiatky
tímových dashboardov potrebujú dosť spoločného štandardu (pravidlá poctivej
vizualizácie, párovanie s ochranou, disciplína vlastníctva), aby boli
dôveryhodné a porovnateľné, a zároveň musia dovoliť, aby špecifické prevádzkové
potreby každého tímu formovali jeho vlastný pohľad. Investujte do spoločného
štandardu návrhu dashboardov vynucovaného správou (téma 1.4) namiesto strnulej
univerzálnej šablóny či úplne neštruktúrovaných nekonzistentných lokálnych
dashboardov.

**Štát.** Dashboardy vystavené externej či dozornej kontrole potrebujú
obzvláštnu dôslednosť v poctivej vizualizácii a výslovnej dokumentácii správy,
pretože zavádzajúci graf odhalený externým posudzovateľom poškodzuje
inštitucionálnu dôveryhodnosť ďaleko nad rámec konkrétnej metriky. Na každý
dashboard navonok uplatnite najvyšší štandard odporúčaní tejto témy.

## Príklady

**Podnik.** Firma logistických technológií roky udržiavala jediný dashboard
„zdravia inžinierstva“, ktorý sledovali jednotlivé inžinierske tímy aj
vrcholové vedenie, s vyše štyridsiatimi dlaždicami od počtov individuálnych
commitov po štvrťročné obchodné výsledky. Ani jedno publikum ho nepovažovalo za
skutočne užitočný: inžinieri ignorovali dlaždice obchodných výsledkov ako
irelevantné pre dennú prácu a vedenie zahlcovali podrobné metriky dodávania bez
kontextu na výklad. Rozdelenie na zameraný tímový prevádzkový dashboard so
šiestimi dlaždicami a samostatný dashboard pre vedenie s ôsmimi, oba podľa
štandardov párovania s ochranou a poctivej vizualizácie tejto témy, prinieslo
merateľne vyššie zapojenie a, čo je zásadné, vedenie po prvý raz hlásilo, že vie
vysvetliť, čo čísla znamenajú, keď sa naň obráti jeho vlastné vedenie.

**Štát.** Verejný dashboard digitálnych služieb štátnej správy čelil verejnej
kritike za graf zobrazujúci „priemernú“ dobu spracovania s orezanou osou y,
ktorá vizuálne zveličovala skromné zlepšenie, porušenie štandardov poctivej
vizualizácie témy 1.6, ktoré zachytil a zverejnil externý technologický
novinár. Prepracovaný dashboard agentúry postavený výslovne podľa štandardov
tejto témy, s osami od nuly, mediánom namiesto priemeru pri doprava zošikmených
údajoch o dobe spracovania a jasne anotovaným kontextom každej pozoruhodnej
zmeny, následný článok výslovne pochválil ako vzor transparentnej prezentácie
údajov vo verejnom sektore, čím priamo napravil dôveryhodnosť poškodenú skorším
zavádzajúcim grafom.

## Obchodné odôvodnenie: motivácie, ROI a TCO

Návratom zámerných, poctivo navrhnutých dashboardov pre konkrétne publiká sú
skutočné používanie a skutočná dôvera: príklad logistickej firmy vyššie ukazuje
priamu cenu zle navrhnutého jediného dashboardu, nízke zapojenie oboch
zamýšľaných publík, aj priamy prínos prepracovania, merateľne vyššie zapojenie,
keď každé publikum dostalo pohľad skutočne postavený pre vlastné rozhodnutia.

Celkové náklady vlastníctva sú úsilie o návrh a údržbu viacerých účelových
dashboardov namiesto jedného komplexného artefaktu plus priebežná disciplína
správy (menované vlastníctvo, rytmus revízií), ktorú táto téma odporúča. Tá cena
je skromná v porovnaní s rizikom dashboardu, ktorý sa nepoužíva, alebo horšie,
ktorý aktívne zavádza publikum a poškodzuje dôveryhodnosť, ako konkrétne
ukazuje štátny príklad vyššie.

## Antivzory a úskalia

- **Jediný dashboard, ktorý sa snaží slúžiť každému publiku:** zvyčajne neslúži
  dobre nikomu.
- **Oddelenie stimulovanej metriky od jej ochrany do rôznych pohľadov:** znova
  vytvára riziko vystavenia stimulom, pred ktorým téma 1.2 varuje.
- **Nepoctivé vizualizačné voľby:** orezané osi, účelovo vybrané časové rozsahy
  a dvojité osi zavádzajú čitateľov, niekedy so skutočnými reputačnými
  následkami.
- **Žiadny menovaný vlastník ani rytmus revízií samotného dashboardu:**
  artefakt sa rozpadá presne ako metrika bez vlastníka.
- **Žiadne výslovné vyhlásenie, na čo dashboard neslúži:** pozýva hodnotiaci
  posun, pred ktorým kniha všade varuje.
- **Úplné pokrytie dlaždicami namiesto zameraného kurátorstva riadeného
  rozhodnutím:** vyvoláva únavu z dashboardov a pochová to, na čom skutočne
  záleží.

## Model zrelosti

- **Úroveň 1, Iniciácia:** Jediný nekurátorovaný dashboard, ak nejaký, slabo
  slúži všetkým publikám bez štandardu poctivej vizualizácie či párovania s
  ochranou.
- **Úroveň 2, Rozvoj:** Existujú niektoré pohľady pre konkrétne publiká, ale
  štandardy vizualizácie sú nekonzistentné a vlastníctvo nejasné.
- **Úroveň 3, Štandardizácia:** Dashboardy pre konkrétne publiká s dôslednými
  poctivými štandardmi vizualizácie a párovaním s ochranou sú zavedené v celej
  organizácii, každý s menovaným vlastníkom.
- **Úroveň 4, Riadenie:** Dashboardy sa pravidelne prechádzajú, tam, kde treba,
  majú výslovné vyhlásenie „nie na hodnotenie“ a zastarané dlaždice sa aktívne
  odstraňujú.
- **Úroveň 5, Orchestrácia:** Prax návrhu dashboardov v organizácii je
  dôveryhodnou, dobre spravovanou schopnosťou a organizácia vie ukázať konkrétne
  prípady, keď poctivé dobre navrhnuté dashboardy napravili alebo vybudovali
  dôveru zainteresovaných.

## Námety na diskusiu

1. Kto je skutočné hlavné publikum nášho súčasného dashboardu oproti zamýšľanému?
2. Oddeľuje niektorý z našich dashboardov metriku od jej ochrany?
3. Prešli by naše súčasné grafy auditom poctivej vizualizácie?
4. Má každý dashboard, ktorý udržiavame, jasne menovaného zodpovedného vlastníka?
5. Ako by vyzeralo prepracovanie našich dashboardov od nuly s prednosťou publika?

## Hlavné poznatky

- Navrhujte **dashboardy pre konkrétne publiká** a konkrétne rozhodnutia, nie
  jeden komplexný artefakt pre všetkých.
- Uplatňujte **štandardy poctivej vizualizácie** (téma 1.6) ako tvrdé
  požiadavky: osi od nuly, trend namiesto snímky, mediány namiesto priemerov
  pri zošikmených údajoch.
- **Stimulovanú metriku nikdy neoddeľujte od jej ochrany** do rôznych pohľadov;
  ochranné páry držte na tom istom dashboarde.
- Každému dashboardu prideľte **menovaného vlastníka a rytmus revízií** presne
  tak, ako to téma 1.4 vyžaduje pre každú spravovanú metriku.
- Výslovne uveďte, **na čo dashboard neslúži**, najmä tam, kde by sa údaje o
  aktivite či prevádzkovej záťaži mohli zneužiť na individuálne hodnotenie.

## Odkazy a ďalšie čítanie

- *The Visual Display of Quantitative Information*, by Edward R. Tufte
  (základný text o poctivej vizualizácii údajov s vysokou integritou).
- *Storytelling with Data*, by Cole Nussbaumer Knaflic (praktický návrh
  dashboardov a grafov pre obchodné publikum).
- *Information Dashboard Design*, by Stephen Few (zásady návrhu dashboardov pre
  účinnú a poctivú komunikáciu).
- *Accelerate: The Science of Lean Software and DevOps*, by Nicole Forsgren,
  Jez Humble, and Gene Kim (disciplína párovania metrík, ktorú táto téma priamo
  uplatňuje na rozloženie dashboardu).
