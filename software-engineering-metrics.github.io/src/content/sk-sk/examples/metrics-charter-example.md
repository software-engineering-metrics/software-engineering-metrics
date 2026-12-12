# Príklad: charta metrík pre tím platobnej platformy

Vypracovaný príklad charty metrík, jednostranového dokumentu opísaného v
[téme 1.4, Správa a vlastníctvo metrík](../chapters/01-04-sprava-a-vlastnictvo-metrik.md).
Ide o tvar: uvedený účel, výslovný neciel, menovaní vlastníci a rytmus revízií.
Takáto krátka charta sa má čítať, nie zakladať.

- **Tím:** Platobná platforma
- **Vlastník:** Manažér platformového inžinierstva
- **Revízia:** Štvrťročne, na revízii platformy

## Účel

Táto charta riadi metriky, ktoré tím platobnej platformy sleduje o vlastnom
dodávaní a spoľahlivosti. Existuje preto, aby každý v tíme aj mimo neho videl,
čo sa meria, prečo a na čo to neslúži.

## Čo sledujeme

| Metrika | Zdroj pravdy | Vlastník |
| --- | --- | --- |
| Frekvencia nasadzovania | CI/CD pipeline | Vedúci platformy |
| Lead time zmien | Git a nasadzovacia pipeline | Vedúci platformy |
| Miera neúspešných zmien | Sledovanie incidentov, označené podľa nasadenia | Vedúci pohotovosti |
| Čas obnovy po neúspešnom nasadení | Sledovanie incidentov | Vedúci pohotovosti |
| Latencia API P99 (SLI) | Platforma pozorovateľnosti | Vedúci SRE |
| Míňanie rozpočtu chýb | Platforma pozorovateľnosti | Vedúci SRE |

## Neciele

Tieto metriky sa nikdy nepoužívajú, jednotlivo ani v kombinácii, na
zoraďovanie inžinierov, hodnotenie výkonu ani porovnávanie tohto tímu s plánom
iného tímu bez porovnania rozsahu, obsadenia a zrelosti systému. Akékoľvek
použitie mimo vyššie uvedeného účelu vyžaduje súhlas riaditeľa inžinierstva aj
samotného tímu.

## Ochranné metriky

Každá vyššie uvedená metrika, ktorá nesie stimul, je spárovaná s ochrannou
metrikou. Lead time zmien sa sleduje popri miere neúspešných zmien, aby tím
nemohol zlepšiť číslo rýchlosti vydávaním rizikovejších zmien. Frekvencia
nasadzovania sa z rovnakého dôvodu sleduje popri míňaní rozpočtu chýb.

## Rytmus revízií

Tím prehodnocuje túto chartu každý štvrťrok. Metrika, ktorá v dvoch po sebe
idúcich štvrťrokoch nezmenila žiadne rozhodnutie, je kandidátom na vyradenie.
