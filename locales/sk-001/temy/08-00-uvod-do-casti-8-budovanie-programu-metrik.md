# 8.0 Úvod do časti 8: Budovanie programu metrík

Každá predchádzajúca časť tejto knihy do hĺbky rozobrala jednu rodinu metrík:
čo merať, ako sa to obchádza a aká ochranná metrika to obchádzanie zachytí.
Táto posledná obsahová časť sa obracia od toho, *čo* merať, k tomu, *ako*
vybudovať a prevádzkovať organizačný program, ktorý to všetko uvedie do praxe.
Organizácia, ktorá prečítala každú tému tejto knihy, ale nikdy nevybuduje
dashboard, nerozhodne o nástrojoch, nevytvorí plán zavádzania a mapu zrelosti,
ktorými sa táto časť zaoberá, má výborné vedomosti a žiadny fungujúci program
metrík. Táto časť existuje na preklenutie tejto medzery.

Päť tém tu sleduje prirodzenú postupnosť skutočného budovania programu metrík
od nuly alebo nápravy toho, ktorý sa odklonil od zásad tejto knihy. Téma 8.1
pokrýva návrh dashboardu, premenu mnohých metrík z častí 1 až 7 na súdržnú,
poctivú a použiteľnú sadu pohľadov. Téma 8.2 rozoberá rozhodnutie postaviť
alebo kúpiť, pred ktorým skôr či neskôr stojí každá organizácia pri nástrojoch
na metriky. Téma 8.3 je témou tejto knihy najviac zameranou na ľudí, priamo sa
venuje strachu, ktorý môže zavádzanie metrík vyvolať, a tomu, ako zabrániť, aby
ten strach skazil údaje, od ktorých program závisí, s ozvenou varovaní témy 1.2
naprieč celou knihou. Téma 8.4 zjednocuje päťúrovňový model zrelosti každej
témy do jediného súdržného rámca sebahodnotenia organizácie. Téma 8.5 uzatvára
obsahovú časť knihy konkrétnou postupnou mapou zavádzania.

Pre veľké tímy sa v tejto časti myšlienky knihy buď stanú trvalou organizačnou
praxou, alebo ostanú intelektuálne uspokojivým dokumentom, ktorý nikto
neuskutoční. Podniky a štátne organizácie so svojím rozsahom a skutočným
rizikom, že polovičaté opatrenia dajú horšie výsledky než žiadny program metrík
(hlavné varovanie témy 8.3), sa spoliehajú na praktické usmernenie tejto časti,
aby zásady knihy premenili na zavádzanie, ktoré naozaj funguje, namiesto
takého, ktoré vyvolá strach, vyrobí obchádzané údaje a potvrdí najhorší
predpoklad každého skeptika o tom, čo program metrík robí s tímom.

## Témy v tejto časti

- **8.1 Návrh dashboardu inžinierskych metrík:** Premena mnohých metrík tejto
  knihy na súdržnú, poctivú a použiteľnú sadu pohľadov pre rôzne publiká.
- **8.2 Prehľad nástrojov: postaviť verzus kúpiť:** Skutočné kompromisy pri
  výbere či budovaní nástrojov na metriky a ako sa rozhodnúť.
- **8.3 Zavádzanie metrík bez šírenia strachu:** Najdôležitejšia praktická téma
  tejto časti o tom, ako zabrániť, aby program metrík vyvolal presne
  obchádzanie, pred ktorým kniha celý čas varuje.
- **8.4 Model zrelosti programov inžinierskych metrík:** Zjednotený
  päťúrovňový rámec zrelosti, ktorý spája jednotlivé modely všetkých tém.
- **8.5 Postupná mapa zavádzania:** Konkrétna fázovaná postupnosť od miesta, kde
  organizácia dnes stojí, k zrelému programu metrík.

## Ako tieto témy súvisia

V téme 8.1 sa abstraktné rodiny metrík z častí 1 až 7 stávajú konkrétnym
artefaktom, dashboardom, na ktorý sa skutoční ľudia naozaj pozerajú. Téma 8.2
pokrýva rozhodnutie o nástrojoch, od ktorého dashboard závisí. Téma 8.3 je
kľúčovou témou tejto časti: zaoberá sa ľudskou a organizačnou dynamikou, ktorá
určuje, či všetko, čo kniha odporúča, skutočne prinesie dôveryhodné údaje,
alebo ho potichu pokazí strach, a priamo nadväzuje na varovanie Goodhartovho
zákona z témy 1.2, ktorým celá kniha začínala. Téma 8.4 zjednocuje rámec
hodnotenia, ktorý každá predchádzajúca téma už ponúkla samostatne, a téma 8.5
premieňa toto zjednotené hodnotenie na skutočný postupný plán.

V tejto časti sú aj najpriamejšie užitočné prílohy knihy (časť 9): šablóny
(téma 9.4) a kontrolné zoznamy (téma 9.3) sú postavené výslovne na podporu
zavádzacej práce, ktorú táto časť opisuje, a zjednotené sebahodnotenie zrelosti
(téma 9.5) je priamym spoločníkom rámca z témy 8.4. Čítajte túto časť ako
odpoveď knihy na otázku, ktorú nepriamo položila každá predchádzajúca časť:
teraz, keď viete, čo merať a ako to merať poctivo, ako skutočne vybudujete
organizáciu, ktorá to robí udržateľne a vo veľkom, bez toho, aby sa celé
úsilie zrútilo pod tým istým tlakom obchádzania, pred ktorým téma 1.2 varovala
hneď od prvej strany?
