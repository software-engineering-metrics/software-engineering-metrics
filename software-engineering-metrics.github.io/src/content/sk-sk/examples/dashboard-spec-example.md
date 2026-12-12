# Príklad: špecifikácia dashboardu pre metriky dodávania

Vypracovaná špecifikácia dashboardu podľa
[témy 8.1, Návrh dashboardu inžinierskych metrík](../chapters/08-01-navrh-dashboardu-inzinierskych-metrik.md).
Ide o tvar: menované publikum, malý počet dlaždíc, poctivý štandard
vizualizácie a uvedený rytmus obnovovania.

## Publikum

Vedenie inžinierstva a platformový tím, preberané na dvojtýždennej revízii
dodávania. Neslúži na hodnotenie výkonu jednotlivcov.

## Dlaždice (v poradí zobrazenia)

1. **Frekvencia nasadzovania**, posledné 4 týždne, podľa tímov. Čiarový graf,
   týždenné koše, os začína od nuly.
2. **Lead time zmien**, medián a 90. percentil, posledné 4 týždne. Stĺpcový
   graf zobrazujúci obe série, nie len medián.
3. **Miera neúspešných zmien**, posledné 4 týždne, s dohodnutou tímovou
   definíciou „zlyhania“ odkázanou z dlaždice.
4. **Čas obnovy po neúspešnom nasadení**, medián, posledné 4 týždne.
5. **Zostávajúci rozpočet chýb**, aktuálny štvrťrok, po službách, v percentách.

## Pravidlá vizualizácie

- Každý graf trendu ukazuje aspoň osem dátových bodov, nikdy jedinú snímku.
- Osi začínajú od nuly, ak nie je na dlaždici zdokumentovaná uvedená výnimka.
- Nasadenia, incidenty a sviatky sú anotované na časovej osi, aby čitateľ
  rozoznal skutočný posun od šumu.
- Žiadne dvojité osi, žiadne 3D efekty, žiadne účelovo vybrané časové rozsahy.

## Rytmus obnovovania

Dlaždice napájané z pipeline (frekvencia nasadzovania, lead time) sa obnovujú
každú hodinu. Dlaždice napájané z incidentov (miera neúspešných zmien, čas
obnovy) sa obnovujú po uzavretí retrospektívy. Dashboard uvádza čas svojho
posledného obnovenia.

## Čo tento dashboard zámerne vynecháva

Počty commitov jednotlivcov, počty pull requestov jednotlivcov a riadky kódu.
Sú to metriky aktivity s dobre zdokumentovanou históriou obchádzania a merania
úsilia namiesto výsledku (téma 3.4).
