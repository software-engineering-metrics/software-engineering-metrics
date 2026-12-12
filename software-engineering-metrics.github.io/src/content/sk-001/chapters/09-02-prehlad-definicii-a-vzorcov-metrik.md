# 9.2 Prehľad definícií a vzorcov metrík

Všetky vzorce z knihy na jednom mieste. Každá položka menuje tému s úplným
rozborom vrátane rizika obchádzania a ochrannej metriky. Používajte to ako
rýchlu pomôcku, nie ako náhradu samotnej témy.

## Metriky toku (časť 2)

| Metrika | Vzorec | Téma |
| --- | --- | --- |
| Rýchlosť toku | Počet položiek toku dokončených za jednotku času | 2.3 |
| Rozdelenie toku | (Dokončené položky jedného typu) / (Všetky dokončené položky) x 100% | 2.3 |
| Čas toku | Čas od vstupu položky toku do hodnotového toku po jej dodanie | 2.4 |
| Zaťaženie toku | Počet položiek toku práve aktívnych alebo čakajúcich v hodnotovom toku | 2.4 |
| Littleov zákon | Zaťaženie toku (rozpracovaná práca) = Intenzita príchodov x Čas toku (cycle time) | 2.4, 2.7 |
| Efektivita toku | Čas aktívnej práce / Celkový uplynutý čas x 100% | 2.5 |
| Cycle time | Súčet trvaní fáz: programovanie + prevzatie + revízia + test + nasadenie | 2.6 |
| Využitie | Intenzita príchodov / Intenzita obsluhy | 2.7 |
| Percento úplných a presných (%C/A) | (Jednotky použiteľné ďalej bez prepracovania) / (Všetky jednotky) x 100% | 2.8 |
| Kumulovaná výťažnosť | %C/A fázy 1 x %C/A fázy 2 x ... x %C/A fázy N | 2.8 |
| Takt time | Dostupný pracovný čas / Dopyt zákazníkov za to obdobie | 2.8 |
| Čas do prvej revízie | Čas od otvorenia pull requestu po prvú vecnú odpoveď recenzenta | 2.9 |
| Frekvencia nasadzovania | Počet úspešných produkčných nasadení za jednotku času | 2.10 |
| Lead time zmien | Čas od prvého commitu po úspešné produkčné nasadenie (uvádzajte medián a 90. percentil) | 2.10 |
| Miera neúspešných zmien | (Nasadenia spôsobujúce zlyhanie) / (Všetky nasadenia) x 100% | 2.10 |
| Čas obnovy po neúspešnom nasadení | Čas od zistenia zlyhania po skutočnú obnovu služby | 2.10 |

## Skúsenosť vývojárov (časť 3)

| Metrika | Vzorec | Téma |
| --- | --- | --- |
| Sústredený čas | Počet a trvanie neprerušených blokov aspoň dve hodiny za týždeň z údajov kalendára | 3.6 |
| Miera odpovedí | (Prijaté odpovede na prieskum) / (Odoslané pozvánky) x 100% | 3.7 |

## Kód a kvalita (časť 4)

| Metrika | Vzorec | Téma |
| --- | --- | --- |
| Cyklomatická zložitosť | Nezávislé cesty v toku riadenia (hrany − uzly + 2, podľa McCabea) | 4.1 |
| Pokrytie testmi | (Riadky/vetvy vykonané testmi) / (Všetky riadky/vetvy) x 100% | 4.2 |
| Miera zabitia mutantov | (Mutanty zabité testovacou sadou) / (Všetky vnesené mutanty) x 100% | 4.2 |
| Obrat kódu | Pridané + upravené + vymazané riadky na súbor za časové okno | 4.3 |
| Skóre horúceho miesta | Obrat kódu x Zložitosť, zoradené po súboroch | 4.3 |
| Náklady na nosenie dlhu | Odhadované priebežné náklady neopravenia položky (pomalšia súvisiaca práca, zvýšené riziko chýb) | 4.5 |

## Produkt a obchod (časť 5)

| Metrika | Vzorec | Téma |
| --- | --- | --- |
| Miera uniknutých chýb | (Uniknuté chyby vážené závažnosťou) / (Jednotka dodávky alebo času) | 5.1 |
| Počiatočné prijatie | (Používatelia, ktorí funkciu aspoň raz vyskúšali) / (Cieľové publikum) x 100% | 5.2 |
| Udržané prijatie | (Používatelia, ktorí funkciu používajú aj po N týždňoch) / (Používatelia, ktorí ju pôvodne vyskúšali) x 100% | 5.2 |
| Jednotkové náklady | Celkové náklady (ľudia + infraštruktúra + nástroje) / Zmysluplná jednotka (zákazník, transakcia) | 5.4 |
| ROI | (Celkový prínos − Celkové náklady vlastníctva) / Celkové náklady vlastníctva, uvádzané ako rozsah | 5.5 |

## Spoľahlivosť, prevádzka a bezpečnosť (časť 6)

| Metrika | Vzorec | Téma |
| --- | --- | --- |
| Rozpočet chýb | (1 − cieľ SLO) x Časové okno (napr. 0,1 % z 30 dní ≈ 43 minút) | 6.1 |
| Rýchlosť míňania rozpočtu chýb | Spotrebovaný rozpočet chýb / Pridelený rozpočet chýb za dané okno | 6.1 |
| MTTD | Čas od vzniku incidentu po odhalenie | 6.2 |
| MTTA | Čas od upozornenia na incident po potvrdenie | 6.2 |
| MTTR (incident) | Čas od potvrdenia po skutočnú obnovu služby | 6.2 |
| Rozloženie pohotovostných upozornení | Upozornenia prijaté jednotlivcom za kĺzavé okno (nie tímový priemer) | 6.3 |
| Čas do nápravy zraniteľnosti | Čas od objavenia po skutočnú nápravu, sledovaný podľa závažnosti | 6.4 |

## Poznámky k používaniu týchto vzorcov

- **Vzorec rýchlosti či výstupu vždy spárujte s ochrannou metrikou** (téma
  1.2): mieru neúspešných zmien s frekvenciou nasadzovania a lead time; mieru
  uniknutých chýb s rýchlosťou dodávania; míňanie rozpočtu chýb s aktivitou
  nasadzovania.
- **Pri časových vzorcoch používajte mediány a percentily, nie priemery** (téma
  1.6), ak vzorec výslovne nežiada priemer.
- **Každý vzorec potrebuje popri matematickej definícii zdokumentovaný
  zdrojový systém a metódu zberu** (téma 1.5); dva tímy počítajúce ten istý
  vzorec z rôznych zdrojov nedostanú porovnateľné čísla.
- **Váženie závažnosťou nie je vo vzorcoch vyššie vždy výslovne uvedené,** ale
  platí všade, kde sa píše „vážené závažnosťou“; úplnú schému klasifikácie
  nájdete v príslušnej téme.
