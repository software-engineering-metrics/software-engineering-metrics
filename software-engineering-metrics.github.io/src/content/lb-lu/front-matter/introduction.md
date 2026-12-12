# Aféierung

Dëst Buch ass e Aarbechtsleitfuedem, fir [Software-Engineering](https://en.wikipedia.org/wiki/Software_engineering) gutt ze moossen, fir Equipë vun engem Startup mat fënnef Leit bis zu enger Entreprise mat dausende Ingenieuren oder enger Regierungsagence, déi géint e gesetzleche Leeschtungsrahmen berichtet. Et existéiert, well déi meescht Metrik-Ratschléi entweder eng Kaderzesummefaassung ouni operationellt Detail sinn, oder d'Featureslëscht vun engem Tool-Verkeefer. Dëst Buch probéiert, keent vun deenen zwee ze sinn: et ass opinionéiert doriwwer, wat ze moossen ass, explizit doriwwer, wéi all Metrik manipuléiert gëtt, a praktesch doriwwer, wéi ee e Metrikprogramm féiert, dem eng Equipe vertraut, amplaz et ze fäerten.

## Fir wien dat ass

D'Haaptzilgrupp sinn d'Leit, déi wielen, wat eng Organisatioun moosst: Engineering-Leader, Staff- a Principal-Ingenieuren, Plattform- an DevOps-Equipën a Programm- a Produktmanager. Déi sekundär Zilgrupp ass all Ingenieur, deen d'Begrënnung hannert engem Dashboard verstoe wëll, dat hie beweege soll, a wéi ee eng Metrik erausfuerdert, déi opgehalen huet, hirem Zweck ze déngen. Dir musst et net vun Ufank bis Enn liesen. All Thema steet fir sech, hält seng Prinzipien als éischt fest an endet mat praktesche Erkenntnisser, engem Reifegradmodell a Referenzen.

## Wéi d'Buch organiséiert ass

D'Buch ass an **Deeler** (ganz Zuelen) an **Themen** (Dezimalzuelen) agedeelt. D'Thema **N.0** féiert all Deel an a erkläert, wéi seng Themen zesummenhänken; d'Themen **N.1, N.2, …** decken d'Themen an der Déift of.

- **Deel 1, Fundamenter vum Moossen:** firwat iwwerhaapt moossen, Goodhart-Gesetz an d'Psychologie vun der Manipulatioun, Resultater iwwer Output wielen, Gouvernance a Besëtz, Donnéequellen an déi statistesch Kompetenz, déi all Metrikprogramm brauch.
- **Deel 2, Flow-Metriken:** de Flow Framework, seng Flow Items a fënnef Flow-Metriken, Cycle Time, Warteschlaangentheorie, klassesch Lean-Value-Stream-Metriken, Pull-Request- a Code-Review-Metriken an de DORA-Kader als Referenzthema.
- **Deel 3, Entwécklererfahrung an de SPACE-Kader:** de SPACE-Kader a seng fënnef Dimensiounen, a wéi een eng Entwécklererfahrungs-Ëmfro féiert, ouni datt se zu engem Popularitéitskonkurrenz gëtt.
- **Deel 4, Code- a Qualitéitsmetriken:** Komplexitéit, Testofdeckung an -effektivitéit, Churn an Hotspots, statesch Analyse, technesch Scholden an Dokumentatioun.
- **Deel 5, Produkt- a Geschäftsmetriken:** entkomm Defekter, Feature-Adoptioun, Client- a Geschäftsresultater, Unit Economics an Return on Investment.
- **Deel 6, Zouverlässegkeets-, Operatiouns- a Sécherheetsmetriken:** SLIs, SLOs an Error Budgets, Incident-Metriken, On-Call a Kapazitéit, a Sécherheets- a Schwachstellmetriken.
- **Deel 7, Metriken am Zäitalter vun der KI:** de Paradigmewiessel vun der generativer KI, wéi ee KI-ënnerstëtzt Entwécklung moosst, de Risiko vun der Metrikopbléiung a firwat Resultat-Telemetrie zum Nordstär gëtt, wann Output bëlleg gëtt.
- **Deel 8, E Metrikprogramm opbauen:** e Dashboard designen, Bauen versus Kafen, Metriken ausrollen, ouni Angscht ze erzeegen, e Reifegradmodell an eng inkremental Adoptiouns-Roadmap.
- **Deel 9, Annexen:** Glossar, eng Referenz vu Metrikdefinitiounen a Formelen, Checklëschten, Templates, Reifegrad-Selbstbewäertung, Referenzen an Index.

## Leitprinzipien

Aacht Prinzipie bilden d'Réckgrat vum Buch:

1. **Eng Moossung, déi zum Zil gëtt, ass keng gutt Moossung méi.** Designt vun Ufank un géint d'Goodhart-Gesetz, net eréischt, nodeems d'Verzerrung opgetruede ass.
2. **Resultater virum Output virun der Aktivitéit.** Gewiicht all Metrikset Richtung dat, wat sech fir de Client oder d'Geschäft geännert huet, net dat, wat d'Equipe produzéiert huet oder wéi beschäftegt se war.
3. **All incentivéiert Metrik brauch e Guardrail.** Paart Geschwindegkeet mat Qualitéit, Duerchsatz mat Stabilitéit, a verfollegt ni eng Zuel isoléiert.
4. **Moosst Systemer, net Leit.** Eng Metrik, déi Schold individualiséiert, brécht Vertrauen a lued zur Manipulatioun an; eng Metrik, déi eng Systemaschränkung weist, lued zur Verbesserung an.
5. **Léiwer Instrumentéierung wéi Selbstmeldung, wou Dir se kritt, a Selbstmeldung, wou Dir keng kritt.** Deployment-Zuelen kommen aus der Pipeline; Zefriddenheet kënnt doduerch, datt ee freet.
6. **Eng Metrik verdéngt hire Plaz oder gëtt pensionéiert.** All Tile op engem Dashboard kascht Opmierksamkeet. Beschneid bewosst.
7. **Definitioune sinn méi wichteg wéi Dashboards.** Zwou Equipën, déi "Lead Time" ënnerschiddlech berechnen, verbréngen méi Zäit domat, iwwer d'Zuel ze streiden, wéi drop ze handelen.
8. **Generativ KI ass e Grond fir nei z'iwwerdenken, net nëmmen nei ze baselinen.** Wann Output bëlleg gëtt, brauchen Metriken, déi ronderëm Output-Volumen gebaut sinn, nei Guardrails, net nëmmen nei Ziler.

## Duerchgräifend Themen

[Goodhart-Gesetz](https://en.wikipedia.org/wiki/Goodhart%27s_law) ass dat eent Thema, dat duerch all Deel vun dësem Buch leeft, net nëmmen duerch d'Thema 1.2. All Thema iwwer eng Metrikfamill nennt, wéi d'Metrik, déi et ofdeckt, manipuléiert gëtt a wéi e Guardrail dat fänkt. Berichterstattungspflichte vu Regierung an Entreprise, wou eng Metrik gesetzlecht oder vertraglecht Gewiicht droe kann, ginn duerchgängeg als Designinput behandelt, net als Nogedanken, dee op een Thema beschränkt ass.

## Wéi een et benotzt

Adoptéiert inkremental; kee Big-Bang-Dashboard fir eng Equipe, déi ni ee gehat huet. Fänkt do un, wou de Schmerz am gréissten ass, benotzt dem all Thema säi Reifegradmodell, fir Iech éierlech ze lokaliséieren, a looss d'Adoptiouns-Roadmap (Thema 8.5) d'Aarbecht sequenzéieren. D'Zil ass keng Mauer vun Diagrammer. Et ass eng Organisatioun, déi mat Beweiser soe kann, ob dat, wat se mécht, funktionéiert, an déi hire Zuele genuch vertraut, fir drop ze handelen.
