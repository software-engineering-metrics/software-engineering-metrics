# 8.1 E Engineering-Metrik-Dashboard designen

## Iwwerbléck a Motivatioun

All Metrik, déi dëst Buch ofgedeckt huet, muss schlussendlech iergendwou liewen, wou richteg Leit se tatsächlech ukucken, an e schlecht designt [Dashboard](https://en.wikipedia.org/wiki/Dashboard_(business)) ka déi suergfälteg Aarbecht vun all viregtem Thema réckgängeg maachen: éierlech, gutt gouvernéiert, guardrail-gepaart Metriken, déi onéierlech, iwwerlaascht oder der falscher Zilgrupp presentéiert ginn, produzéiere genee d'Verwirrung a Misstrauen, déi dëst Buch geschafft huet, ze verhënneren. Dëst Thema geet ëm déi spezifesch Handwierk vum Dashboard-Design: wielen, wat wiem gewise gëtt, et éierlech visualiséieren an dat ganzt Artefakt esou strukturéieren, datt et tatsächlech benotzt gëtt, fir Entscheedungen ze treffen, amplaz ignoréiert oder, nach méi schlëmm, falsch gelies ze ginn.

Déi zentral Disziplin, déi dëst Thema recommandéiert, ass Zilgrupp-spezifescht Design. E Dashboard, dat fir den deeglechen Standup vun enger eenzeler Engineering-Equipe gebaut ass, brauch aner Metriken, aner Granularitéit an eng aner visuell Dicht wéi een, dat fir eng Quartalsrevue vun der Direktioun gebaut ass, an en eenzegt, Een-Gréisst-passt-allen-Dashboard, dat probéiert, béid Zilgruppen ze bedéngen, bedéngt normalerweis kee vun hinne gutt. Dëst Thema behandelt Dashboard-Design als wierklech Design-Disziplin, net nëmmen als Reporting-Nogedanken, a stäipt sech duerchgängeg op dem Thema 1.6 seng Prinzipie vun der statistescher Éierlechkeet: all Visualiséierungswiel hëlleft oder behënnert dem Lieser seng Fäegkeet, déi richteg Konklusioun aus den Donnéeë ze zéien.

Fir grouss Equipë ass Dashboard-Design dat, wou dem Buch seng vill individuell Guardrails op Metrikniveau entweder an d'Praxis iwwerliewen oder verluer ginn. Entreprisen, déi Dosende vun Equipe-Dashboards bedreiwen, brauche Konsistenz ouni Starrheet, gedeelt Standarden, déi trotzdem erlaben, de spezifesche Besoine vun all Zilgrupp gerecht ze ginn; ëffentlech Organisatiounen, deenen hir Dashboards ëffentlecher Kontroll ausgesat sinn oder als Basis fir Iwwerwaachungsreporting déngen, brauche déi éierlech Visualiséierungsstandarden, déi dëst Thema recommandéiert, mat besonnescher Rigueur ugewannt, well e irrefouerend Diagramm, dat vun engem externe Reviewer entdeckt gëtt, d'Glafwürdegkeet wäit iwwer déi spezifesch betraffe Metrik eraus beschiedegt.

## Grondprinzipien

- **Designt fir eng spezifesch Zilgrupp an Entscheedung, net fir ëmfaassend Ofdeckung.** E Dashboard, dat versicht, jidderee ze bedéngen, bedéngt normalerweis kee gutt.
- **All Visualiséierungswiel hëlleft oder féiert aktiv a Irrtum.** Wennt dem Thema 1.6 seng statistesch Éierlechkeet rigoréis un: richtegen Trend, éierlech Achsen, siichtbar Onsécherheet.
- **Manner, gutt gewielte Metriken schloen ëmfaassend Ofdeckung.** Dem Buch säi lafend Prinzip, vum Thema 1.1 un, gëllt direkt fir Dashboard-Design.
- **E Dashboard brauch e Besëtzer an e Review-Rhythmus,** genee wéi all aner gouvernéiert Metrik (Thema 1.4), soss verfält et zu engem net ënnerhaltenen, net vertrauten Artefakt.
- **Guardrail-Paren gehéieren op déiselwecht Siicht.** Trennt ni eng incentivéiert Metrik vu hirem Guardrail op verschidde Dashboards oder verschidde Sektiounen.

## Recommandatiounen

### Eegestänneg Dashboards fir eegestänneg Zilgruppen an Entscheedunge designen

Baut separat, zweckspezifesch Siichten amplaz een Dashboard, dat all Zilgrupp bedéngt: en Equipe-Niveau-operationellt Dashboard (deeglechen oder wéchentleche Rhythmus, granular Delivery- a Qualitéitsmetriken fir den eegenen Gebrauch vun der Equipe), en Leadership-Dashboard (monatleche oder quartalsweisen Rhythmus, resultat-gewiicht no Thema 7.4, manner Metriken, méi Kontext) an, wou relevant, en extern-orientéiert Dashboard (fir Clienten, Iwwerwaachungsorganer oder d'Ëffentlechkeet, suergfälteg gouvernéiert no dem Thema 1.4 senger konsequenz-skaléierter Rigueur). All eent déngt enger aner Entscheedung a soll spezifesch fir dës Entscheedung designt ginn, net als gefiltert Siicht vun engem eenzege Master-Dashboard.

### Éierlech Visualiséierungsstandarden konsequent uwenden

Follegt dem Thema 1.6 senge Prinzipie vun der statistescher Éierlechkeet als haart Designufuerderungen, net als fakultativen Schliff: fänkt Wäerterachsen bei Null un, ausser eng ausdrécklech, siichtbar Ausnam ass dokumentéiert, weist den Trend iwwer d'Zäit amplaz engem eenzege Snapshot, benotzt Mediane a Perzentiler amplaz Moyennen bei schiefen Donnéeën, an annotéiert de Kontext (Deploys, Incidenter, organisatoresch Ännerungen), sou datt e Lieser eng wierklech Verréckelung vu Geräischer ënnerscheede kann. Vermeit déi spezifesch Diagrammmanipulatiounen, déi Thema 1.6 direkt benannt huet: Duebelachsen, déi eng falsch Korrelatioun implizéieren, handverlies ausgewielten Datumsberäicher an 3D-Effekter, déi d'Proportioun verzerren.

### Ni eng Metrik vu hirem gepaarte Guardrail iwwer verschidde Siichte trennen

Am Anschloss un dem Thema 1.2 sengem Guardrail-Paarungsprinzip als haart Dashboard-Designregel: Deployment-Frequenz a Change-Failure-Rate (Thema 2.10) gehéieren op déiselwecht Siicht, ëmmer zesummen siichtbar, ni opgedeelt iwwer en "Geschwindegkeets"-Dashboard an en separaten "Qualitéits"-Dashboard, dat verschidde Zilgruppen isoléiert kucke kéinten. Dat ass keng kleng Layout-Präferenz; eng Metrik vu hirem Guardrail op verschidde Dashboards ze trennen, schaaft genee dat Incentive-Expositiounsrisiko erëm, viru deem Thema 1.2 warnt, och wann allen zwou Zuelen technesch iergendwou verfollegt ginn.

### All Dashboard e benannte Besëtzer an en Review-Rhythmus zouweisen

Wennt dem Thema 1.4 seng Gouvernance-Disziplin direkt op den Dashboard-Artefakt selwer un, net nëmmen op déi eenzel Metriken, déi en affichéiert: nennt e Besëtzer, deen fir déi lafend Genauegkeet a Relevanz vum Dashboard verantwortlech ass, a setzt e Review-Rhythmus, bei deem Metriken derbäigesat, pensionéiert oder nei iwwerduecht ginn. E Dashboard ouni Besëtzer verfält genee wéi eng onbesëtzte Metrik (Thema 1.4) a sammelt verale Tiles, déi kee d'Autoritéit oder Verantwortung huet, ze beschneiden.

### Eng explizit, siichtbar Ausso doriwwer abauen, wofir d'Dashboard net ass

Am Anschloss un dem Thema 1.1 senger Ënnerscheedung tëscht diagnostesch a evaluativ, gitt op all Dashboard, dessen Metriken plausibel fir individuell Evaluatioun mëssbraucht kéinte ginn, direkt a siichtbar un, wofir d'Dashboard genee net ass: "dës Metriken beschreiwen Equipe- a Systemgesondheet; si ginn net a individuelle Leeschtungsbewäertunge benotzt." Dës explizit Ausso, besonnesch op all Dashboard mat Aktivitéitsdonnéeën (Thema 3.4) oder On-Call-Laaschtdonnéeën (Thema 6.3) ugewannt, ass eng kleng Designentscheedung mat engem iwwerproportionalen Effekt, genee déi evaluativ Dréft ze verhënneren, viru där dëst Buch duerchgängeg warnt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Eenzegt, ëmfaassend Dashboard fir all Zilgruppen | Einfach, een Artefakt ze bauen an z'ënnerhalen | Bedéngt keng spezifesch Zilgrupp gutt; iwwerfuerdernd fir e puer, onzureechend fir aner |
| Zilgrupp-spezifesch Dashboards | All eent déngt senger tatsächlecher Entscheedung gutt | Méi Artefakter ze bauen, ënnerhalen a konsequent ze halen |
| Ëmfaassend Metrikofdeckung op all Siicht | Näischt gëtt verpasst | Dashboard-Middegkeet; begruewt d'Metriken, déi fir d'Entscheedung vun där Zilgrupp wierklech wichteg sinn |
| Minimal, entscheedungsgedriwwe Metrikauswiel pro Dashboard | Fokusséiert, handlungsfäeg, méi einfach ze vertrauen | Brauch bewosst Kuratéierungsdisziplin a riskéiert, eppes Relevantes auszeloossen |

D'zentral Spannung ass **Ëmfaassendheet versus Fokus**, dem Thema 1.1 seng grondleeënd Spannung, spezifesch op Dashboard-Design ugewannt. E ëmfaassend Dashboard fillt sech méi sécher un, näischt gëtt ausgeloosst, awer et déngt senger tatsächlecher Zilgrupp normalerweis méi schlecht wéi e fokusséiert, dat spezifesch ronderëm d'Entscheedunge gebaut ass, déi dës Zilgrupp treffe muss. Léist d'Spannung, andeems Dir méi zweckspezifesch Dashboards amplaz een ëmfaassend baut, a déi bescheiden zousätzlech Ënnerhaltskäschte vu verschiddene fokusséierten Artefakter akzeptéiert, am Austausch dofir, datt all eent fir seng virgesinn Zilgrupp tatsächlech nëtzlech ass.

## Froen fir mat Ärem Team ze diskutéieren

1. **Probéiert eist aktuellt Dashboard, méi Zilgruppen gläichzäiteg ze bedéngen, a wann jo, wiem déngt et tatsächlech gutt?** Gitt Äert bestehend Dashboard duerch a identifizéiert seng tatsächlech primär Zilgrupp versus seng virgesinn Zilgrupp; en Mëssverhältnes hei ass heefeg an et ass wäert, direkt benannt ze ginn.

2. **Trennt iergendeen vun eisen Dashboards eng incentivéiert Metrik vu hirem gepaarte Guardrail op verschidde Siichten?** Auditéiert Är aktuell Dashboards spezifesch op dëst Muster, a kontrolléiert all vun den DORA-Metriken aus dem Deel 2 an hir Paarungen als Ausgangspunkt.

3. **Géifen d'Visualiséierunge vun eisem Dashboard dem Thema 1.6 seng éierlech Visualiséierungsstandarden bestoen: nullbaséiert Achsen, Trend amplaz Snapshot, Mediane amplaz Moyenne bei schiefen Donnéeën?** Kuckt Är tatsächlech aktuell Diagrammer direkt géint dës Checklëscht duerch.

4. **Huet all Dashboard, dat mir ënnerhalen, e benannte Besëtzer an e Review-Rhythmus, oder existéiere puer einfach, ouni datt een dofir verantwortlech ass, se genau a relevant ze halen?** Wann en Dashboard kee benannte Besëtzer huet, ass dës Lück et wäert, direkt zougemaach ze ginn, well en onbesëtzt Dashboard genee wéi eng onbesëtzte Metrik verfält.

5. **Seet iergendeen Dashboard, dessen Metriken plausibel fir individuell Evaluatioun mëssbraucht kéinte ginn, explizit, wofir en net ass?** Kontrolléiert all Dashboard mat Aktivitéits- oder On-Call-Laaschtdonnéeën spezifesch op dës explizit Ausso.

6. **Wa mir eis Dashboards haut vun Null un nei designen, Zilgrupp fir Zilgrupp, ugefaange bei der Entscheedung, déi all Zilgrupp treffe muss, wéi anescht géif d'Resultat ausgesinn wéi dat, wat aktuell existéiert?** Dëst Gedankenexperiment weist dacks, wéi vill vun der Dashboard-Struktur duerch Trägheet amplaz bewosst Design entstanen ass.

## Sekteure-Perspektiv

**Startup.** E eenzegt, einfacht Dashboard ass op dëser Skala normalerweis gëeegent, well d'ganz Equipe an d'Leadership dacks déiselwecht kleng Grupp u Leit sinn, déi gréisstendeels déiselwecht Entscheedunge treffen. Konzentréiert Iech och an klenger Skala op d'éierlech Visualiséierungsstandarden an déi explizit Net-fir-Evaluatioun-Ausso, well dës Gewunnechte vill méi einfach fréi opzebauen sinn, wéi se spéider nozerüsten.

**Kleng Entreprise.** Déi meescht fäerdeg Tools bidden raisonabel Standard-Dashboards; déi Haaptdisziplin ass, se op déi wéineg Metriken erofzekuratéieren, déi tatsächlech eng richteg Entscheedung fir Äert spezifescht Geschäft informéieren, amplaz all Metrik unzeweisen, déi dat Tool zoufälleg standardméisseg berechent.

**Grouss Entreprise.** Konsistenz ouni Starrheet ass hei déi zentral Erausfuerderung: Dosende vun Equipe-Dashboards brauche genuch gedeelte Standard (éierlech Visualiséierungsreegelen, Guardrail-Paarung, Besëtzerdisziplin), fir vertrauenswierdeg a vergläichbar ze sinn, wärend se trotzdem erlaben, datt dem spezifesche operationelle Besoin vun all Equipe seng eege Siicht formt. Investéiert an e gedeelte Dashboard-Designstandard, duerch Gouvernance (Thema 1.4) duerchgesat, amplaz entweder en starrt Een-Gréisst-passt-allen-Template oder komplett onstrukturéiert, inkonsequent lokal Dashboards.

**Ëffentlech Verwaltung.** Dashboards, déi externer Kontroll oder Iwwerwaachung ausgesat sinn, brauche besonnesch Rigueur bei der éierlecher Visualiséierung an der expliziter Gouvernance-Dokumentatioun, well e irrefouerend Diagramm, dat vun engem externe Reviewer entdeckt gëtt, d'institutionell Glafwürdegkeet wäit iwwer déi spezifesch betraffe Metrik eraus beschiedegt. Wennt dee héchste Standard vun den Recommandatioune vun dësem Thema op all extern-orientéiert Dashboard spezifesch un.

## Beispiller

**Grouss Entreprise.** Eng Logistik-Technologiefirma hat jorelaang en eenzegt "Engineering-Gesondheet"-Dashboard ënnerhalen, dat souwuel vun eenzelen Engineering-Equipë wéi och vun der Exekutiv-Leadership gekuckt gouf, mat iwwer véierzeg Tiles, déi alles vun eenzelne Commit-Zuelen bis zu quartalsweise Geschäftsresultater ofgedeckt hunn. Keng Zilgrupp huet et wierklech nëtzlech fonnt: Ingenieuren hunn d'Geschäftsresultat-Tiles als irrelevant fir hir deeglech Aarbecht ignoréiert, an Exekutive waren vu granulare Delivery-Metriken ouni Kontext zur Interpretatioun iwwerfuerdert. D'Opdeelung an en fokusséiert, sechs-Tile-Equipe-operationellt Dashboard an en separat, aacht-Tile-Leadership-Dashboard, allen zwee no dësem Thema senge Guardrail-Paarungs- an éierleche Visualiséierungsstandarden, huet moossbar méi héich Engagement produzéiert an, entscheedend, Exekutive hunn fir d'éischt gemellt, datt se erklären konnten, wat d'Zuelen bedeiten, wann hir eege Leadership se gefrot huet.

**Ëffentlech Verwaltung.** Dem ëffentlech-orientéierten Dashboard fir digital Servicer vun enger Staatsregierung gouf ëffentlech kritiséiert, wéinst engem Diagramm, dat "duerchschnëttlech" Veraarbechtungszäit mat enger ofgeschniddener y-Achs gewisen huet, déi eng bescheiden Verbesserung visuell iwwerdriwwen huet, e Verstouss géint dem Thema 1.6 seng éierlech Visualiséierungsstandarden, dee en externe Technologie-Journalist entdeckt a driwwer bericht huet. Dem Agence säin iwwerschafft Dashboard, explizit géint dem Thema seng Standarden gebaut, nullbaséiert Achsen, Median amplaz Duerchschnëtt fir déi rechts-schief Veraarbechtungszäitdonnéeën a kloer annotéiert Kontext fir all bemierkenswäert Ännerung, gouf an engem Follow-up-Artikel spezifesch als Modell vun transparenter ëffentlecher Donnéepresentatioun gelueft, wat direkt d'Glafwürdegkeet repariert huet, déi dat fréiert, irrefouerend Diagramm beschiedegt hat.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vu bewosst, zilgrupp-spezifesch, éierlech designten Dashboards ass wierklech Notzung a wierkleche Vertrauen: d'Beispill vun der Logistikfirma hei driwwer weist déi direkt Käschte vun engem schlecht designten eenzegen Dashboard, nidderegt Engagement vun allen zwou virgesinn Zilgruppen, an dee direkten Virdeel vum Redesign, moossbar méi héicht Engagement, soubal all Zilgrupp eng Siicht krut, déi tatsächlech fir hir eege Entscheedunge gebaut war.

D'Gesamtbesëtzkäschte (TCO) sinn den Design- an Ënnerhaltsopwand fir méi zweckspezifesch Dashboards amplaz een ëmfaassend Artefakt, plus déi lafend Gouvernance-Disziplin (benannt Besëtzerschaft, Review-Rhythmus), déi dëst Thema recommandéiert. Dës Käschte si bescheiden am Verglach zum Risiko vun engem Dashboard, dat ongenotzt bleift, oder, nach méi schlëmm, dat seng Zilgrupp aktiv a Irrtum féiert an d'Glafwürdegkeet beschiedegt, wéi d'Regierungsbeispill hei driwwer konkret weist.

## Anti-Musteren a Falen

- **E eenzegt Dashboard, dat probéiert, all Zilgrupp ze bedéngen:** bedéngt normalerweis kee gutt.
- **Eng incentivéiert Metrik vu hirem Guardrail iwwer verschidde Siichte trennen:** schaaft dat Incentive-Expositiounsrisiko erëm, viru deem Thema 1.2 warnt.
- **Onéierlech Visualiséierungswielen:** ofgeschnidden Achsen, handverlies ausgewielten Datumsberäicher an Duebelachsen féieren Lieser alleguerten a Irrtum, heiansdo mat reellen Reputatiounskonsequenzen.
- **Kee benannte Besëtzer oder Review-Rhythmus fir d'Dashboard selwer:** den Artefakt verfält genee wéi eng onbesëtzte Metrik.
- **Keng explizit Ausso, wofir en Dashboard net ass:** invitéiert déi evaluativ Dréft, viru där dëst Buch duerchgängeg warnt.
- **Ëmfaassend Tile-Ofdeckung amplaz fokusséierter, entscheedungsgedriwwener Kuratéierung:** produzéiert Dashboard-Middegkeet a begruewt, wat wierklech wichteg ass.

## Reifegradmodell

- **Niveau 1, Ufank:** E eenzegt, net kuratéiert Dashboard, wann iwwerhaapt, bedéngt all Zilgrupp schlecht, ouni éierlech Visualiséierungsstandard oder Guardrail-Paarung.
- **Niveau 2, Entwécklung:** E puer zilgrupp-spezifesch Siichte existéieren, mä d'Visualiséierungsstandarden sinn inkonsequent an d'Besëtzerschaft ass onkloer.
- **Niveau 3, Standardiséierung:** Zilgrupp-spezifesch Dashboards mat konsequenten, éierleche Visualiséierungsstandarden a Guardrail-Paarung si organisatiounswäit etabléiert, jiddereen mat engem benannte Besëtzer.
- **Niveau 4, Management:** Dashboards ginn a regelméissegem Rhythmus iwwerpréift, mat expliziten Net-fir-Evaluatioun-Aussoen, wou relevant, a verale Tiles ginn aktiv beschnidden.
- **Niveau 5, Orchestratioun:** D'Dashboard-Designpraxis vun der Organisatioun ass eng vertraut, gutt gouvernéiert Fäegkeet, an d'Organisatioun kann op spezifesch Fäll weisen, wou éierlech, gutt designt Dashboards Stakeholder-Vertrauen repariert oder opgebaut hunn.

## Iddie fir d'Diskussioun

1. Wien ass déi tatsächlech primär Zilgrupp vun eisem aktuellen Dashboard, am Verglach zu senger virgesinn Zilgrupp?
2. Trennt iergendeen vun eisen Dashboards eng Metrik vu hirem Guardrail?
3. Géifen eis aktuell Diagrammer en éierleche Visualiséierungsaudit bestoen?
4. Huet all Dashboard, dat mir ënnerhalen, e kloer benannte, verantwortleche Besëtzer?
5. Wéi géif en Zilgrupp-éischt-Redesign vun eisen Dashboards vun Null un ausgesinn?

## Wichtegst Erkenntnisser

- Designt **zilgrupp-spezifesch Dashboards** fir spezifesch Entscheedungen, keen ëmfaassend Artefakt, dat versicht, jidderee ze bedéngen.
- Wennt **éierlech Visualiséierungsstandarden** (Thema 1.6) als haart Ufuerderungen un: nullbaséiert Achsen, Trend amplaz Snapshot, Mediane amplaz Moyennen bei schiefen Donnéeën.
- **Trennt ni eng incentivéiert Metrik vu hirem Guardrail** iwwer verschidde Siichten; haalt Guardrail-Paren um selwechten Dashboard.
- Weist all Dashboard e **benannte Besëtzer an e Review-Rhythmus** zou, genee wéi Thema 1.4 et fir all gouvernéiert Metrik verlaangt.
- Gitt explizit un, **wofir en Dashboard net ass,** besonnesch wou Aktivitéits- oder operationell Laaschtdonnéeë fir individuell Evaluatioun mëssbraucht kéinte ginn.

## Referenzen a weiderféierend Lektür

- *The Visual Display of Quantitative Information*, vum Edward R. Tufte (de grondleeënden Text iwwer éierlech, héich-integritéits Donnéevisualiséierung).
- *Storytelling with Data*, vum Cole Nussbaumer Knaflic (praktescht Dashboard- an Diagrammdesign fir Business-Zilgruppen).
- *Information Dashboard Design*, vum Stephen Few (Dashboard-spezifesch Designprinzipie fir effektiv, éierlech Kommunikatioun).
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (d'Metrik-Paarungsdisziplin, déi dëst Thema direkt op d'Dashboard-Layout applizéiert).
