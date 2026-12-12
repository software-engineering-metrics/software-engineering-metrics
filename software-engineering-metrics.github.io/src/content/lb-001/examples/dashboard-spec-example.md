# Beispill: Dashboard-Spezifikatioun fir en Delivery-Metrik-Dashboard

Eng ausgeschafft Dashboard-Spezifikatioun, no dem [Thema 8.1, E Engineering-Metrik-Dashboard designen](../chapters/08-01-e-engineering-metrik-dashboard-designen.md). De Punkt ass d'Form: eng benannt Zilgrupp, eng kleng Zuel vun Tiles, e éierleche Visualiséierungsstandard an e genannten Aktualiséierungsrhythmus.

## Zilgrupp

D'Engineering-Leadership an d'Plattform-Equipe, iwwerpréift bei der zweewöchentlecher Delivery-Review. Net fir individuell Leeschtungsevaluatioun virgesinn.

## Tiles (an Unzeigereiefolleg)

1. **Deployment-Frequenz**, lescht 4 Wochen, pro Equipe. Linnendiagramm, wöchentlech Buckets, Achs fänkt bei Null un.
2. **Lead Time for Changes**, Median an 90. Perzentil, lescht 4 Wochen. Balkendiagramm mat béide Serien, net nëmmen dem Median.
3. **Change Failure Rate**, lescht 4 Wochen, mat der vun der Equipe vereinbarter Definitioun vu "Versoen" um Tile verlinkt.
4. **Failed Deployment Recovery Time**, Median, lescht 4 Wochen.
5. **Verbleiwenden Error Budget**, aktuellt Quartal, pro Service, als Prozentsaz.

## Visualiséierungsreegelen

- All Trenddiagramm weist op d'mannst aacht Datepunkten, ni e eenzege Snapshot.
- Achsen fänken bei Null un, ausser eng genannt Ausnam ass um Tile dokumentéiert.
- Deploys, Incidenter a Feierdeeg ginn op der Zäitlinn annotéiert, sou datt e Lieser eng wierklech Verréckelung vu Geräischer ënnerscheede kann.
- Keng Duebelachsen, keng 3D-Effekter, keng handverlies ausgewielten Datumsberäicher.

## Aktualiséierungsrhythmus

Pipeline-Tiles (Deployment-Frequenz, Lead Time) aktualiséieren sech stëndlech. Incident-Tiles (Change Failure Rate, Recovery Time) aktualiséieren sech bei der Zoumaache vum Postmortem. D'Dashboard gëtt seng eege Zäit vun der leschter Aktualiséierung un.

## Wat dëst Dashboard bewosst ausschléisst

Individuell Commit-Zuelen, individuell Pull-Request-Zuelen a Codezeilen. Dat sinn Aktivitéitsmetriken mat enger gutt dokumentéierter Geschicht, manipuléiert ze ginn an Effort amplaz Resultat ze moossen (Thema 3.4).
