# 9.2 Referenz vu Metrikdefinitiounen a Formelen

All Formel aus dem Buch, op engem Plaz gesammelt. All Entrée nennt dat Thema mat der ganzer Diskussioun, dorënner Manipulatiounsrisiko a Guardrail. Benotzt dat als séiere Nokuckwierk, net als Ersatz fir d'Thema selwer.

## Flow-Metriken (Deel 2)

| Metrik | Formel | Thema |
| --- | --- | --- |
| Flow velocity | Zuel vu fäerdege Flow Items pro Zäiteenheet | 2.3 |
| Flow distribution | (Fäerdeg Elementer vun engem Flow-Item-Typ) / (Gesamt fäerdeg Elementer) x 100 % | 2.3 |
| Flow time | Zäit vum Moment, wou e Flow Item an de Value Stream kënnt, bis zu senger Liwwerung | 2.4 |
| Flow load | Zuel vu Flow Items, déi aktuell am Value Stream aktiv sinn oder waarden | 2.4 |
| Little's law | Flow load (Work in Process) = Ukunftsrate x Flow time (Cycle Time) | 2.4, 2.7 |
| Flow efficiency | Aktiv Aarbechtszäit / Gesamt vergaange Zäit x 100 % | 2.5 |
| Cycle time | Zomm vun de Stufendauer: Coding + Pickup + Review + Test + Deploy | 2.6 |
| Utilization | Ukunftsrate / Servicerate | 2.7 |
| Percent complete and accurate (%C/A) | (Eenheeten, déi nogeschalt ouni Nacharbecht benotzbar sinn) / (Gesamt Eenheeten) x 100 % | 2.8 |
| Rolled throughput yield | %C/A vun Stuf 1 x %C/A vun Stuf 2 x ... x %C/A vun Stuf N | 2.8 |
| Takt time | Verfügbar Aarbechtszäit / Client-Nofro iwwer déi Period | 2.8 |
| Time to first review | Zäit vum Opmaache vum Pull Request bis zur éischter substantieller Äntwert vum Reviewer | 2.9 |
| Deployment frequency | Zuel vun erfollegräichen Produktiounsdeployments pro Zäiteenheet | 2.10 |
| Lead time for changes | Zäit vum éischte Commit bis zum erfollegräiche Produktiounsdeployment (Median an 90. Perzentil mellen) | 2.10 |
| Change failure rate | (Deployments, déi e Versoen verursaachen) / (Gesamt Deployments) x 100 % | 2.10 |
| Failed deployment recovery time | Zäit vun der Versoensdetektioun bis zur wierklecher Service-Restauratioun | 2.10 |

## Entwéckler-Erfahrung (Deel 3)

| Metrik | Formel | Thema |
| --- | --- | --- |
| Focus time | Zuel an Dauer vun ongestéierte Blöcke vu méi wéi zwou Stonnen pro Woch, aus Kalenderdonnéeën | 3.6 |
| Response rate | (Empfaange Ëmfroantwerten) / (Verschéckt Ëmfroinvitatiounen) x 100 % | 3.7 |

## Code a Qualitéit (Deel 4)

| Metrik | Formel | Thema |
| --- | --- | --- |
| Cyclomatic complexity | Onofhängeg Weeër duerch de Kontrollfluss (Kanten − Knäpp + 2, no McCabe) | 4.1 |
| Test coverage | (Vun Tester ausgefouert Zeilen/Branchen) / (Gesamt Zeilen/Branchen) x 100 % | 4.2 |
| Mutation kill rate | (Vun der Testsuite getöt Mutanten) / (Gesamt agefouert Mutanten) x 100 % | 4.2 |
| Code churn | Zeilen derbäigesat + geännert + geläscht pro Datei iwwer e Zäitfënster | 4.3 |
| Hotspot score | Churn x Komplexitéit, pro Datei gerangéiert | 4.3 |
| Debt carrying cost | Geschate lafend Käschte vum Net-Fixéiere vun engem Element (méi lues verbonnen Aarbecht, erhéicht Defektrisiko) | 4.5 |

## Produkt a Geschäft (Deel 5)

| Metrik | Formel | Thema |
| --- | --- | --- |
| Escaped defect rate | (Schwéierwäert-gewiichtent entkomm Defekter) / (Eenheet vun der Liwwerung oder Zäit) | 5.1 |
| Initial adoption | (Benotzer, déi d'Feature op d'mannst eemol probéiert hunn) / (Zilgrupp) x 100 % | 5.2 |
| Retained adoption | (Benotzer, déi d'Feature no N Wochen nach benotzen) / (Benotzer, déi se ufanks probéiert hunn) x 100 % | 5.2 |
| Unit cost | Gesamtkäschten (Leit + Infrastruktur + Tooling) / Sënnvoll Eenheet (Client, Transaktioun) | 5.4 |
| ROI | (Gesamtvirdeel − Gesamtbesëtzkäschten) / Gesamtbesëtzkäschten, als Spann presentéiert | 5.5 |

## Zouverlässegkeet, Operatiounen a Sécherheet (Deel 6)

| Metrik | Formel | Thema |
| --- | --- | --- |
| Error budget | (1 − SLO-Zil) x Zäitfënster (z. B. 0,1 % vun 30 Deeg ≈ 43 Minutten) | 6.1 |
| Error budget burn rate | Verbrauchten Error Budget / Zougewisen Error Budget, iwwer e bestëmmte Fënster | 6.1 |
| MTTD | Zäit vum Ufank vum Incident bis zur Detektioun | 6.2 |
| MTTA | Zäit vun der Incident-Notifikatioun bis zur Unerkennung | 6.2 |
| MTTR (Incident) | Zäit vun der Unerkennung bis zur wierklecher Service-Restauratioun | 6.2 |
| On-call page distribution | Pages, déi pro Eenzelen empfaange ginn, iwwer e rollend Fënster (net Team-Moyenne) | 6.3 |
| Vulnerability time-to-remediate | Zäit vun der Entdeckung bis zur wierklecher Behiewung, no Schwéierwäert verfollegt | 6.4 |

## Notize fir d'Benotze vun dëse Formelen

- **Paart ëmmer eng Geschwindegkeets- oder Outputformel mat hirem Guardrail** (Thema 1.2): Change Failure Rate mat Deployment-Frequenz a Lead Time; Escaped Defect Rate mat der Delivery-Geschwindegkeet; Error-Budget-Burn mat der Deployment-Aktivitéit.
- **Benotzt Mediane a Perzentiler, net Moyennen, fir zäitbaséiert Formelen** (Thema 1.6), ausser eng Formel verlaangt explizit e Mëttelwäert.
- **All Formel brauch eng dokumentéiert Quellsystem a Sammelmethod** (Thema 1.5) niewent hirer mathematescher Definitioun; zwou Equipën, déi dieselwecht Formel aus verschiddene Quelle berechnen, produzéieren keng vergläichbar Zuelen.
- **D'Schwéierwäert-Gewiichtung ass net an all Formel hei driwwer explizit gewisen,** gëllt awer iwwerall, wou "schwéierwäert-gewiichtent" opdaucht; kuckt dat jeweilegt Thema fir de vollen Klassifikatiounsschema.
