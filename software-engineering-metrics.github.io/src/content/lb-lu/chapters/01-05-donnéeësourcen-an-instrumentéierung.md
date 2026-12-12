# 1.5 Donnéeësourcen an Instrumentéierung

## Iwwerbléck a Motivatioun

Eng Metrik ass nëmmen esou vertrauenswierdeg wéi d'Donnéeën drënner, an déi meescht Metrikeprogrammer verbrauchen vill méi Opwand dofir, Dashboards ze designen, wéi d'Pipeline z'iwwerpréiwe, déi se fiddert. Dat ass verkéiert. E schéin designte Chart, gebaut op inkonsistenter, selwer beriichteter oder roueg futtisser Instrumentéierung, ass méi schlecht wéi guer kee Chart, well e kompetent ausgesäit, während en falsch ass. Dëst Thema geet ëm d'onglamourös Fundament, dat de Rescht vun dësem Buch viraussetzt: wou Engineering-Donnéeën wierklech hierkommen, wéini een automatiséierter Instrumentéierung virun der Selbstberichterstattung vertraue soll, an déi Donnéeëqualitéitsversoen, déi eng Metrik roueg ongülteg maachen, ier et een bemierkt.

Softwareengineering-Donnéeë kommen aus enger Handvoll Quelltypen, jiddereen mat anere Zouverlässegkeetseegeschaften. Versiounskontroll an [CI/CD](https://en.wikipedia.org/wiki/CI/CD)-Pipelinen generéieren objektiv, mat Zäitstempel versi, schwéier ze fälschen Opzeechnunge vun deem, wat wierklech geschitt ass. Issue-Tracker a Projektmanagement-Tools generéieren Opzeechnungen, déi dovun ofhänken, datt Mënschen den Zoustand richteg a prompt aktualiséieren, wat se dacks inkonsistent maachen. Ëmfroe generéieren selwer beriichten Donnéeën, déi onschätzbar si fir Saachen, déi kee System observéiere kann, wéi Zefriddenheet, mä u Erënnerungsverzerrung a sozial erwënscht Äntwerte leiden. Observability-Plattformen generéieren objektiv Telemetrie op Systemniveau, déi awer nëmmen deckt, wat instrumentéiert gouf. Ze wëssen, aus wéi enger Kategorie d'Donnéeë vun enger Metrik kommen, seet Iech, wéi vill Dir hinne vertrauen kënnt a wéi eng Versoensmodi Dir beobachte sollt.

Op Entreprisen- a Regierungsskala verstäerken sech Donnéeëqualitéitsproblemer, well d'Distanz tëscht dem Urspronk vun den Donnéeën an hirer definitiver Notzung an engem Dashboard duerch méi Systemer, Integratiounen an Transformatiounen wiisst. E Feld, dat am Quellsystem eng Saach bedeit, ka bis zur Reporting-Schicht subtil eppes anescht bedeiten, an keen drënner bemierkt et, well d'Zuel nach ëmmer plausibel ausgesäit. Instrumentéierung richteg ze maachen ass manner opreegend wéi Kadere richteg ze maachen, mä et ass d'Fundament, op deem alles anert an dësem Buch steet.

## Grondprinzipien

- **Instrumentéierung virun Selbstberichterstattung bevorzugen, wou de System d'Evenement direkt observéiere kann.** E Deploy-Zäitstempel aus der Pipeline ass vertrauenswierdeger wéi eng selwer beriicht Deploy-Zuel vun enger Equipe.
- **Selbstberichterstattung nëmme fir dat benotzen, wat sech net direkt observéiere léisst.** Zefriddenheet, empfonnen Reibung a Wuelbefannen hu kee System-of-Record-Ersatz; freet direkt a designt d'Ëmfro gutt (Thema 3.7). Reservéiert d'Selbstberichterstattung spezifesch fir dës Kategorie.
- **D'Donnéeë vun all Metrik hunn e Quellsystem, eng Sammelmethod an e bekannte Versoensmodus.** Dokumentéiert alle dräi, net nëmmen d'Definitioun.
- **Donnéeëqualitéit zerfällt roueg.** Eng Pipeline, déi virun engem Joer korrekt geschafft huet, kann haut roueg futti sinn, an en Dashboard weist ouni Reklamatioun weider eng falsch Zuel.
- **Instrumentéiert um Punkt vun der Wourecht, net hannert enger Iwwersetzung.** All Hop tëscht dem Evenement an dem Dashboard ass eng Chance, datt d'Bedeitung ofdreift.

## Recommandatiounen

### All Metrik op hiert tatsächlecht Quellsystem kartéieren, ier Dir hir vertraut

Fir all Metrik op engem Dashboard nennt dat spezifescht System, dat dat zougrondeliggend Evenement generéiert: d'CI/CD-Pipeline fir Deploy-Evenementer, de Versiounskontroll-Host fir Commit- a Merge-Evenementer, den Incident-Tracker fir Ausfall-Opzeechnungen, d'Ëmfro-Plattform fir selwer beriicht Zefriddenheet. Wann Dir dat genaut System net nenne kënnt, wësst Dir net wierklech, wou d'Zuel hierkënnt, a kënnt hir Zouverlässegkeet net bewäerten. Dës Kartéierung ass eng Viraussetzung fir d'Gouvernance-Charta am Thema 1.4, keng separat Übung.

### Um Evenement instrumentéieren, net um Rapport

Déi zouverlässegst Donnéeë erfaasse e Evenement automatesch am Moment, wou et geschitt: eng Pipeline hält e Deploy am Ament fest, wou en ofgeschloss ass, e Versiounskontrollsystem hält e Merge am Ament fest, wou en landt. Donnéeën, déi dovun ofhänken, datt e Mënsch drun denkt, nodréiglech e Statusfeld ze aktualiséieren, en Ticket als "done" ze markéieren, en Deploy manuell an eng Tabell ze loggen, verléieren u Genauegkeet, wat si méi wäit vum tatsächleche Evenement ewech sinn a wat déi zoustänneg Persoun méi beschäftegt gëtt. Wou e automatiséiert Evenement existéiert, bevorzugt et virun engem vu Mënsche beriichten Proxy fir dee selwechte Fakt.

### Ëmfroe fir dat reservéieren, wat nëmmen e Mënsch Iech soe kann

E puer Saache kënnen tatsächlech net aus der Systemtelemetrie observéiert ginn: ob en Ingenieur senger Aarbecht Sënn gesäit, ob e Prozess frustréierend ass, ob d'Burnout-Risiko klëmmt. Dës verlaange direkt ze froen, an eng gutt designt Ëmfro (Thema 3.7 deckt d'Mechanik of) ass dat richtegt Instrument. De Feeler ass et, Selbstberichterstattung fir Saachen ze benotzen, déi e System direkt observéiere kéint, d'Ingenieuren ze froen, hir eege Deployment-Frequenz ze schätzen, amplaz se aus der Pipeline ze zéien, wat onnéideg Rausch a Verzerrung an Donnéeë bréngt, déi objektiv hätte kënne sinn.

### Donnéeëqualitéits-Kontrollen an d'Pipeline selwer anbauen

Behandelt Metrik-Pipelinen mat der selwechter Rigueur wéi Produktiounscode: füügt automatiséiert Kontrolle derbäi, déi markéieren, wann eng Quell ophält, Donnéeë ze schécken, wann d'Verdeelung vun engem Feld sech onerwaart verréckelt oder wann eng Zuel onerwaart op null fält. E Dashboard, dat roueg verallt oder futti Donnéeë weist, als wieren se aktuell, ass méi schlecht wéi ee, deen siichtbar "Donnéeë net verfügbar" weist, well dat Éischt d'Vertrauen onsichtbar eroderéiert, während dat Zweet op d'mannst d'Wourecht iwwer seng eege Grenzen seet.

### D'Sammelmethod nieft der Definitioun dokumentéieren

Eng Definitioun vun enger Metrik ("Lead Time for Changes") ass net komplett ouni hir Sammelmethod (gemooss vum Zäitstempel vum éischte Commit an der Versiounskontroll bis zum Produktiouns-Deploy-Zäitstempel an der Pipeline, Hotfix-Branchen ausgeschloss). Zwou Equipë mat där selwechter Definitioun, awer ënnerschiddleche Sammelmethoden, produzéieren trotzdem net vergläichbar Zuelen. Haalt béid an der Metriken-Charta aus dem Thema 1.4 fest, a behandelt eng Ännerung u Ee vun deenen als Ännerung, déi dee selwechte dokumentéierte Review brauch.

## Ofwäiungen: Virdeeler an Nodeeler

| Quelltyp | Virdeeler | Nodeeler |
| --- | --- | --- |
| Automatiséiert Pipeline-Instrumentéierung (CI/CD, Versiounskontroll) | Objektiv, mat Zäitstempel, schwéier ze fälschen, geréngen lafenden Opwand | Brauch Engineering-Investitioun am Viraus, fir opzebauen an z'ënnerhalen |
| Issue-Tracker- a Projektmanagement-Donnéeën | Wäit verfügbar, den Equipë vertraut | Hänkt vun der mënschlecher Suergfalt of; dacks inkonsistent tëscht Equipën |
| Ëmfroen a Selbstberichterstattung | Eenzeg Quell fir subjektiv Erfahrung (Zefriddenheet, Wuelbefannen) | Erënnerungsverzerrung, sozial erwënscht Äntwerten, Äntwertmiddegkeet |
| Observability- an Telemetrie-Plattformen | Räich, Echtzäit, Signal um Systemniveau | Deckt nëmmen of, wat explizit instrumentéiert gouf; kann op Skala deier ginn |

D'zentral Spannung ass **Objektivitéit versus Ofdeckung**. Automatiséiert Instrumentéierung ass déi vertrauenswierdegst Quell, kann awer subjektiv Erfahrung guer net observéieren, während Ëmfroe genee dat erreeche kënnen, wat Automatisatioun net kann, mä e reelle Verzerrungsrisiko droen. Léist d'Spannung, andeems Dir automatiséiert Instrumentéierung benotzt, wou e Evenement direkt observéiert ka ginn, a Selbstberichterstattung spezifesch an nëmme fir dat reservéiert, wat wierklech verlaangt, eng Persoun ze froen, ni als faulen Ersatz fir Donnéeën, déi e System hätt kënnen ubidden.

## Froen fir mat Ärem Team ze diskutéieren

1. **Kënne mir fir eis fënnef wichtegst Metriken dat genaut Quellsystem a d'Sammelmethod fir all eng nennen, oder huele mir eng Definitioun un, ouni ze wëssen, wou d'Donnéeë wierklech hierkommen?** Dat ass eng iwwerraschend heefeg Lück: eng Metrik gëtt aus engem Kader oder dem Standard-Dashboard vun engem Verkeefer iwwerholl, a keen am aktuellen Team weess wierklech, wéi ee System déi zougrondeliggend Donnéeë generéiert oder wéi. Verfollegt jiddereng als Gruppenübung bis zu hirem Urspronk zeréck.

2. **Wéi eng vun eise Metriken baséiere sech op Selbstberichterstattung fir eppes, wat e System direkt observéiere kéint, a wat bräicht et, dës Selbstberichterstattung duerch richteg Instrumentéierung ze ersetzen?** Selwer beriicht Deploy-Zuelen, selwer beriicht geschafft Stonnen a selwer geschater Cycle Time sinn alleguer heefeg Beispiller dofir, déi falsch Donnéeëquell fir eppes ze benotzen, wat Automatisatioun zouverlässeger erfaasse kéint. Identifizéiert dës a priorisiert, déi mat dem héchsten Asaz als éischt ze ersetzen.

3. **Wéi géife mir wëssen, wann eng vun eise Donnéeë-Pipelinen roueg futti gaangen ass?** Déi meescht Organisatioune entdecken eng futti Metrik-Pipeline eréischt, wann een bemierkt, datt eng Zuel onplausibel ausgesäit, wat Méint daueren ka. Diskutéiert, ob iergendeng vun Äre Pipelinen haut automatiséiert Gesondheetskontrolle huet, a wa net, wéi eng se am dréngendsten als éischt brauch.

4. **Wou huet eng Iwwersetzung tëscht Systemer d'Bedeitung vun enger Metrik geännert, ouni datt et een absichtlech entscheet huet?** E Feld, dat am Quellsystem eng Saach bedeit, ka no enger Integratioun oder Migratioun subtil eppes anescht bedeiten, an déi resultéierend Zuel ka plausibel ausgesinn, während se falsch ass. Gitt de ganzen Dateweeg vun Ärer folgereechste Metrik duerch a sicht no Iwwersetzungspunkten.

5. **Dokumentéiere mir Sammelmethoden, net nëmmen Definitiounen, an eise Metriken-Chartae?** Zwou Equipë kënnen den Numm an d'Definitioun vun enger Metrik deelen, während se se aus ënnerschiddleche Sammelmethode berechnen, a Zuelen produzéieren, déi net wierklech vergläichbar sinn. Auditéiert eng Stichprouf vun Ären Chartae spezifesch op dës Lück.

6. **Wéi ënnerscheede mir tëscht engem echten Trend an engem Donnéeëqualitéits-Artefakt, wann eng Zuel sech onerwaart beweegt?** E plëtzlechen Ëmschwong an enger Metrik ass dacks dat éischt Zeechen entweder vun enger reeller Ännerung oder vun enger futtisser Pipeline, a béid z'ënnerscheeden verlaangt, d'Donnéeëquell gutt genuch ze kennen, fir séier ze ënnersichen. Diskutéiert de reelle Prozess vun Ärem Team beim leschten onerklärte Metrik-Ëmschwong, deen Dir begéint sidd.

## Sekteure-Perspektiv

**Startup.** Mat engem klenge Stack kënnen déi meescht vun Ären Metriken direkt vun Ärem CI/CD-Provider, Versiounskontroll-Host an engem liichte Ëmfro-Tool kommen, ouni eege Pipelinen ze bauen. D'Risiko ass et, och nëmmen Basis-Gesondheetskontrollen ze iwwersprangen, well d'Equipe séier ënnerwee ass; eng fënnefminutteg automatiséiert Kontroll, datt eng Donnéeëquell nach ëmmer Evenementer schéckt, ass bëlleg Versécherung géint roueg Blannfluch.

**Kleng Entreprise.** Verléisst Iech op d'agebaut Berichterstattung vun Ären bestoenden Tools, amplaz eege Donnéeë-Pipelinen ze bauen, déi Dir net ënnerhale kënnt. Sidd explizit, wéi eng Zuele vun automatiséierte Systemer kommen a wéi eng Schätzunge sinn, déi een an eng Tabell tippt, well déi zwee ganz ënnerschiddlech Zouverlässegkeet droen, och wa se um selwechte Blat landen.

**Grouss Entreprise.** Donnéeëqualitéitsproblemer verstäerke sech iwwer Integratiounen, Migratiounen a Geschäftsunitéitsgrenzen hannen. Investéiert a zentraliséiert, gutt iwwerwaacht Donnéeë-Pipelinen fir Är folgereechst Metriken, baut automatiséiert Donnéeëqualitéits-Kontrollen als Standardpraxis an an auditéiert Sammelmethoden, net nëmmen Definitiounen, wann Dir Metriken iwwer Geschäftsunitéiten hannen vergläicht.

**Ëffentlech Verwaltung.** Donnéeëhierkonft ka rechtlecht an Audit-Gewiicht droen: eng publizéiert Leeschtungszuel muss eventuell en externen Audit net nëmmen vu sengem Wäert, mä vu senger ganzer Sammelkette iwwerliewen. Dokumentéiert d'Donnéeë-Lineage explizit, bewaart historesch Opzeechnunge vun der Sammelmethod och nom Wiessel vun der Methodologie a sidd virbereet, genee ze beweisen, wéi eng Zuel produzéiert gouf, net nëmmen, wat se de Moment weist.

## Beispiller

**Grouss Entreprise.** D'Engineering-Direktioun vun enger Finanzdéngschtleeschtungsfirma huet zwee Joer laang "Lead Time for Changes" verfollegt, ier si entdeckt huet, datt eng Pipeline-Migratioun achtzéng Méint virdrun roueg d'Zäitstempel-Quell vum éischte Commit op d'Erstellung vum Pull Request ëmgeschalt hat, wat déi scheinbar Lead Time iwwer all Equipë ëm duerchschnëttlech e puer Stonne verkierzt huet, ouni datt een d'Ännerung bemierkt oder guttgeheescht huet. D'Léisung huet eng Donnéeëqualitéits-Kontroll agefouert, déi d'Verdeelung vun all Metrik Woch fir Woch vergläicht a statistesch ongewéinlech Verréckelunge fir mënschlech Iwwerpréifung markéiert, a bannent dem folgende Joer zwee weider roueg Pipeline-Problemer gefaangen huet.

**Ëffentlech Verwaltung.** Den ëffentleche Dashboard vun der Servicezouverlässegkeet vun enger Verkéiersagence huet sech op eng Mëschung aus automatiséierter Sensor-Telemetrie a manuell agedréinte Incident-Rapporte vu Regionalbüroen gestëtzt. En Audit huet festgestallt, datt Regiounen mat manner Personalkapazitéit systematesch kleng Incidenter ënnerberéicht hunn, net aus Onéierlechkeet, mä einfach well d'manuell Agab mat dringlecherer Aarbecht ëm d'Zäit konkurréiert huet, wat bedeit, datt déi publizéiert Zouverlässegkeetszuel besser wéi d'Realitéit war, genee an de Regiounen, déi sech am mannsten leeschte kéinten, datt ënnerressourcéiert Ënnerhalt onbemierkt bleift. D'Léisung vun der Agence huet déi manuell Incident-Agab duerch automatiséiert Sensor-ausgeléist Logging ersat, wou et machbar war, an niewent der publizéierter Zuel eng dokumentéiert Schätzung vun der Ofdeckung vun der manueller Berichterstattung derbäigesat.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun enger solider Instrumentéierung ass Vertrauen: eng Direktioun, déi hiren Donnéeë vertraut, kann entscheedend dorop handelen, während eng Equipe, déi vun enger roueg futtiser Pipeline verbrannt gouf, ufänkt, all Zuel ze hannerfroen, wat all Entscheedung bremst, déi vu Metriken ofhänkt. Dëse Vertrauensverloscht ass deier a schwéier ze reparéieren, dauert dacks vill méi laang fir nei opzebauen, wéi déi ursprénglech Instrumentéierungsinvestitioun gekascht hätt.

D'Gesamtbesëtzkäschte (TCO) vun enger gudder Instrumentéierung enthalen d'Engineering-Aarbecht am Viraus, fir zouverlässeg Pipelinen opzebauen, an déi lafend Käschte vun der Donnéeëqualitéits-Iwwerwaachung, déi allen zwee liicht ënnerinvestéiert ginn, well keng vun hinnen eng eege siichtbar Dashboard-Tile produzéiert. Dës Ënnerinvestitioun ass eng falsch Ekonomie: d'Käschte vun der Entdeckung vun enger roueg futtiser Pipeline, nodeems Méint vun Entscheedungen op schlechten Donnéeë gemaach goufen, si vill méi héich wéi d'Käschte vun de Gesondheetskontrollen, déi se um éischten Dag gefaangen hätten.

## Anti-Musteren a Falen

- **Eng Zuel vertrauen, ouni hiert Quellsystem ze kennen:** eng Metrik aus engem Kader oder Verkeefer-Default ugeholl, ouni datt een verfollegt, wou d'Donnéeë wierklech hierkommen.
- **Selwer beriichten, wat e System direkt observéiere kéint:** bréngt onnéideg Rausch a Verzerrung an Donnéeën, déi objektiv hätte kënne sinn.
- **Keng automatiséiert Donnéeëqualitéits-Kontrollen op enger Metrik-Pipeline:** eng roueg futti Pipeline ka Méint laang onerkannt falsch Zuele rendéieren.
- **Nëmmen d'Definitioun dokumentéieren, net d'Sammelmethod:** zwou Equipë mam selwechte Metriknumm kënnen trotzdem net vergläichbar Zuele berechnen.
- **E Dashboard, dat "0" oder verallt Donnéeë rendert, als wieren se aktuell, ouni Hiweis op e Quellversoen:** méi schlecht wéi eng siichtbar "Donnéeë net verfügbar"-Message.
- **Ënnerressourcéiert Regiounen oder Equipë, déi systematesch ënnerberichten wéinst der Belaaschtung duerch manuell Agab:** eng Donnéeëqualitéitslück, déi mat genee de Beräicher korreléiert, déi am meeschten Opmierksamkeet brauchen.

## Reifegradmodell

- **Niveau 1, Ufank:** Keen ka eng Metrik zouverlässeg op hiert Quellsystem zeréckverfollegen; Pipelinen hu keng Gesondheetskontrollen a Versoe bleiwen onbemierkt.
- **Niveau 2, Entwécklung:** E puer Metriken hunn dokumentéiert Quellen, mä d'Sammelmethode sinn inkonsistent an Donnéeëqualitéits-Kontrollen am beschte Fall ad hoc.
- **Niveau 3, Standardiséierung:** All gouvernéiert Metrik dokumentéiert hiert Quellsystem an hir Sammelmethod; automatiséiert Pipelinen ginn der Selbstberichterstattung virgezunn, wou e Evenement direkt observéiert ka ginn.
- **Niveau 4, Management:** Automatiséiert Donnéeëqualitéits-Kontrolle iwwerwaachen all folgereech Pipeline, markéiere Anomalien fir d'Review, an d'Donnéeë-Lineage ass dokumentéiert an auditéierbar.
- **Niveau 5, Orchestratioun:** D'Organisatioun behandelt Donnéeëqualitéit als éischtklasseg Engineering-Disziplin mat eegener Iwwerwaachung an Incident-Reaktioun, a kann op Ufro déi voll Hierkonft vun all publizéierter Metrik beweisen.

## Iddie fir d'Diskussioun

1. Kéinte mir eis dräi wichtegst Metriken genee elo, live, an dësem Meeting op hiert genaut Quellsystem zeréckverfollegen?
2. Wéi eng vun eise aktuelle Metriken baséiere sech op Selbstberichterstattung fir eppes, wat e System direkt moosse kéint?
3. Hu verschidde vun eise Metrik-Pipelinen haut automatiséiert Gesondheetskontrollen?
4. Wéini hu mir zuletzt eng roueg futti Donnéeë-Pipeline entdeckt, a wéi laang war si schonn falsch?
5. Wou schaaft manuell Dateagab eng Lück tëscht beriichter an tatsächlecher Realitéit?

## Wichtegst Erkenntnisser

- Bevorzugt **automatiséiert Instrumentéierung** virun der Selbstberichterstattung, wou e System d'Evenement direkt observéiere kann; reservéiert d'Selbstberichterstattung fir wierklech subjektiv Erfahrung.
- All Metrik brauch dokumentéiert **Quellsystem a Sammelmethod**, net nëmmen eng Definitioun.
- Donnéeëqualitéit **zerfällt roueg**; baut automatiséiert Kontrollen an d'Pipeline selwer, amplaz Brooch duerch Zefall z'entdecken.
- Instrumentéiert **um Evenement**, net hannert enger Iwwersetzung, fir d'Ofdrëft tëscht deem, wat geschitt ass, an deem, wat den Dashboard weist, ze minimiséieren.
- D'Käschte vun enger roueg futtiser Pipeline, Méint vun Entscheedungen op schlechten Donnéeën, iwwerschreiden bei Weitem d'Käschte vun de Gesondheetskontrollen, déi se gefaangen hätten.

## Referenzen a weiderféierend Lektür

- *Observability Engineering*, vum Charity Majors, Liz Fong-Jones a George Miranda (Designprinzipie fir Instrumentéierung an Telemetrie).
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (den Instrumentéierungsusaz hannert den DORA-Metriken).
- *Data Quality: The Accuracy Dimension*, vum Jack E. Olson (Donnéeëqualitéits-Konzepter, déi fir Metrik-Pipelinen gëlle).
- *How to Measure Anything*, vum Douglas W. Hubbard (Moossmethode fir Gréissten, déi schwéier direkt ze observéieren schénge).
