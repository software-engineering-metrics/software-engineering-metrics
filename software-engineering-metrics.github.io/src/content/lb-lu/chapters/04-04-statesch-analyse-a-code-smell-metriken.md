# 4.4 Statesch Analyse a Code-Smell-Metriken

## Iwwerbléck a Motivatioun

**[Statesch Analyse](https://en.wikipedia.org/wiki/Static_program_analysis)** (Static analysis)-Tools scannen de Quellcode, ouni en auszeféieren, a markéieren Muster, vun deenen bekannt ass, datt se mat Defekter, Sécherheetslücken oder Maintainabilitéitsproblemer korreléieren: onerreechbare Code, net zougemaach Ressourcen, verdächteg Typ-Zwangskonversiounen, duplizéiert Logik, an déi méi breet Kategorie vun **Code Smells**, strukturelle Musteren, déi net onbedéngt Bugs sinn, awer tendéieren, Code méi schwéier ze verstoen, ze testen oder sécher ze änneren ze maachen. Statesch Analyse ass déi automatiséiert, kontinuéierlech Schicht ënner de méi geziilte Metriken an deenen aneren Themen vun dësem Deel, déi bei all Commit leeft an Problemer am Moment opdeckt, wou se agefouert ginn, amplaz op en periodeschen Audit ze waarden.

Dem Thema säi zentralt Beuerteegungsthema ass d'Lück tëscht deem, wat statesch-Analyse-Tools mellen, an deem, wat tatsächlech wichteg ass. E Tool ka Dausende vu Befunde iwwer eng grouss Codebase markéieren, an d'Zuel vun de Befunde eleng ass eng schlecht Metrik, well se trivial Stilpräferenzen mat wierklecher, schwéierer Risiko vermëscht, a se kann duerch Ënnerdréckung sou liicht erofgedréckt ginn wéi duerch richteg Reparaturen. De Wäert vun der statescher Analyse kënnt net vun der rauer Befundzuel, mä dovun, wéi gutt eng Organisatioun d'Schwéierwäert triagéiert, Réckschrëtt verhënnert a der Versuchung widdersteet, dem Tool säi Uerteel als Ersatz fir mënschlech Review amplaz als Komplement dozou ze behandelen.

Fir grouss Equipë ass statesch Analyse deen eenzege praktesche Wee, fir eng Basisqualitéit vu Code- a Sécherheetshygiene iwwer eng Codebase duerchzesetzen, déi méi grouss ass, wéi all Equipe se manuell voll iwwerpréiwe kann. Entreprisen a Regierungsorganisatiounen, déi dacks Compliance-Ufuerderungen ronderëm sécher Coding-Praktiken hunn, hänken vun der statescher Analyse als dokumentéiert, auditéierbare Beweis of, datt e Basisniveau vun der Kontroll konsequent ugewannt gouf, net nëmmen, wann e mënschleche Reviewer zoufälleg e Problem bemierkt huet.

## Grondprinzipien

- **Rau Befundzuel ass eleng eng schlecht Metrik.** Si vermëscht trivial a schwéier Problemer, a si kann duerch Ënnerdréckung amplaz richteg Reparaturen manipuléiert ginn.
- **Schwéierwäert-Triage ass méi wichteg wéi Volumen.** Eng kleng Zuel vu kritesche Befunde verdéngt méi Opmierksamkeet wéi eng grouss Zuel vun trivialen.
- **Statesch Analyse ergänzt mënschlech Review; si ersetzt se net.** Tools fänken Muster; si verstinn Intentioun oder Geschäftskontext net.
- **Eng "nei agefouert Problemer"-Tendenz ass handlungsfäeger wéi eng Gesamtzuel vum Réckstand.** Si seet Iech, ob déi aktuell Praxis sech verbessert oder verschlechtert.
- **Falsch Positiver eroderéieren d'Vertrauen an d'Tool.** Eng net gemanagte Falsch-Positiv-Rate féiert Equipë dozou, Befunde komplett ze ignoréieren, och déi richteg.

## Recommandatiounen

### Schwéierwäert-gewiichte Befunde verfollegen, net rau Zuel

Konfiguréiert Är statesch-Analyse-Tooling, fir Befunde no Schwéierwäert ze klasséieren (kritesch, héich, mëttel, niddreg, oder eng gläichwäerteg Skala), a verfollegt eng schwéierwäert-gewiichte Tendenz amplaz enger flaacher Gesamtzuel. Eng Codebase mat null kritesche Befunde a fënnefhonnert niddregschwéierwäerteg Stilvirschléi ass an engem ganz aneren Zoustand wéi eng mat fofzeg kritesche Befunde a guer keng Stilproblemer, an eng rau Zuel behandelt dës als ongeféier gläichwäerteg, wann se et net sinn.

### Op nei agefouert Befunde gaten, net op de ganze historeschen Réckstand

Déi meescht etabléiert Codebasen droen en Legacy-Réckstand vu Befunde, déi vun der aktueller Praxis virdatéieren a prohibitiv deier wieren, fir all op eemol ze reparéieren. Amplaz all Aarbecht ze blockéieren, bis de ganze Réckstand geläscht ass, gatet d'CI doropper, ob eng spezifesch Ännerung nei Befunde iwwer enger vereinbarter Schwéierwäertschwell aféiert, a léisst de Réckstand duerch normal Ënnerhalt graduell schrumpelen, während weider Akkumulatioun verhënnert gëtt. Dës Ënnerscheedung spigelt dem Thema 4.2 seng Ofdeckungs-Buedem-Recommandatioun: schützt géint Réckschrëtt, amplaz eng onrealistesch All-op-eemol-Reparatur ze verlaangen.

### D'Falsch-Positiv-Rate aktiv managen

Iwwerpréift periodesch eng Stéchprouf vu Befunde, besonnesch all Kategorie mat héijem Volumen, a kontrolléiert, wéi vill echt falsch Positiver sinn, Fäll, wou d'Tool e Muster markéiert huet, dat am Kontext net tatsächlech problematesch ass. Stëmmt d'Reegelkonfiguratioun of, fir spezifesch wierklech rauschend, niddregwäert Reegelkategorien z'ënnerdrécken, amplaz Equipë eng Gewunnecht entwéckele ze loossen, dem Tool säin Output komplett ze ignoréieren, well ze vill dovun Rausch ass. Eng héich, net gemanagte Falsch-Positiv-Rate ass dee schnellste eenzege Wee, d'Glafwürdegkeet vun engem statesch-Analyse-Programm ze zerstéieren.

### Statesch-Analyse-Befunde als Opfuerderung fir Review benotzen, net als automatescht Uerteel

Och e legitimen, net-falsch-positiven Befund verdéngt net ëmmer eng automatesch, verpflichtend Reparatur; e puer markéiert Muster sinn am spezifesche Kontext, dee en Tool net gesäit, akzeptabel. Baut e liichte Prozess, an deem e Mënsch e Befund iwwerpréift an entweder repariert oder explizit, siichtbar mat engem dokumentéierte Grond ofwëllegt, amplaz entweder all Befund blann als verpflichtend duerchzesetzen oder roueg, net dokumentéiert Ënnerdréckung ze erlaben, déi dem Tool säi Wäert iwwer d'Zäit eroderéiert.

### Statesch Analyse mat deenen aneren Code-Qualitéitsmetriken an dësem Deel kombinéieren

Statesch-Analyse-Befunde, Komplexitéitsscoren (Thema 4.1) an Hotspot-Donnéeë (Thema 4.3) sinn komplementär Beweiser, keng konkurréierend Metriken. Eng Datei mat enger héijer Konzentratioun vun ongeléisten statesch-Analyse-Befunde, déi och en Churn-Komplexitéits-Hotspot ass, ass e besonnesch staarke Kandidat fir prioritiséiert Opmierksamkeet, well verschidde onofhängeg Signaler op déiselwecht Konklusioun konvergéieren.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Rau Befundzuel als Metrik | Einfach ze mellen | Vermëscht trivial a schwéier Problemer; liicht duerch Ënnerdréckung manipuléiert |
| Schwéierwäert-gewiichte Tendenz | Reflektéiert tatsächlecht Risiko méi genau | Brauch lafend Ënnerhalt vun der Schwéierwäert-Klassifikatioun |
| Gate um ganzen historesche Réckstand | Maximéiert eventuell Code-Propperheet | Fir etabléiert Codebasen dacks onpraktesch; kann all Aarbecht stoppen |
| Gate nëmmen op nei Befunde | Praktesch, verhënnert Réckschrëtt, léisst de Réckstand graduell schrumpelen | Legacy-Problemer bleiwen méi laang ouni bewosste Behiewungsplang |

D'zentral Spannung ass **Grëndlechkeet versus Praktikabilitéit**. Eng statesch-Analyse-Politik, déi verlaangt, datt de ganze historesche Réckstand geléist gëtt, ier nei Aarbecht weidergeet, ass grëndlech, awer normalerweis onpraktesch fir all Codebase mat echter Geschicht, an Equipë ënner deem Drock tendéieren, Befunde pauschal z'ënnerdrécken, amplaz se wierklech ze reparéieren. Léist d'Spannung, andeems Dir strikt op nei Befunde gatet, während Dir en separaten, bewosst getaktete Behiewungseffort géint den Legacy-Réckstand féiert, prioritiséiert mat de Schwéierwäert- a Cross-Referenzéierungstechniken, déi dëst Thema an Thema 4.3 recommandéieren.

## Froen fir mat Ärem Team ze diskutéieren

1. **Verfollege mir eng schwéierwäert-gewiicht Tendenz, oder just eng rau Gesamtzuel vu Befunde?** Zitt Äre tatsächlechen Dashboard a kontrolléiert; eng rau Zuel ass an de meeschten Tools standardméisseg heefeg a brauch dacks bewosst Konfiguratioun, fir amplaz de Schwéierwäert richteg opzedecken.

2. **Wat ass eise aktuelle Legacy-Réckstand vun ongeléisten Befunde, an hu mir e bewosste, getaktete Plang, fir en ze reduzéieren, oder sammelt en sech einfach onbestëmmt un?** E net adresséierte, roueg wuessende Réckstand ass heefeg a wäert, éierlech benannt ze ginn, amplaz onënnersicht ze bleiwen.

3. **Wat ass eis geschate Falsch-Positiv-Rate fir eis Befundkategorien mam héchste Volumen, an hu mir d'Reegelkonfiguratioun als Äntwert ofgestëmmt?** Wann Dir dat ni kontrolléiert hutt, hellt e Batch Befunde aus Ärer rauschendster Kategorie a bewäert éierlech, wéi vill wierklech handlungsfäeg sinn.

4. **Vertrauen Ingenieuren an eisem Team statesch-Analyse-Befunden, oder hu se geléiert, se auszeblenden, well ze vill vum Output Rausch ass?** Dat ass eng direkt, éierlech Bauchgefill-Kontrollfro, déi et wäert ass, dem Team ze stellen, well en Tool, dat ignoréiert gëtt, kee reelle Wäert bitt, onofhängeg vu senger theoretescher Fäegkeet.

5. **Wéi behandele mir aktuell e legitime Befund, vun deem e Team mengt, datt en am spezifesche Kontext solle ofgewellegt ginn?** Kontrolléiert, ob Äre Prozess dat zu enger siichtbarer, dokumentéierter Entscheedung mécht, oder ob et duerch roueg, net dokumentéiert Ënnerdréckung geschitt, déi dem Tool säi Signal iwwer d'Zäit eroderéiert.

6. **Wou konvergéiere statesch-Analyse-Befunde, Komplexitéitsscoren an Hotspot-Donnéeë op déiselwecht Datei oder dee selwechte Modul?** Cross-referenzéiert dës dräi Signaler explizit; Konvergenz iwwer verschidde onofhängeg Metriken ass e méi staarkt Prioritéitssignal wéi all eenzel eleng.

## Sekteure-Perspektiv

**Startup.** E liichten, gratis statesch-Analyse-Tool, vun Ufank un an d'CI integréiert, ass bëlleg Versécherung a fänkt wierklech Problemer fréi, ier e Legacy-Réckstand iwwerhaapt eng Chance huet, sech unzesammelen. Haalt de Reegelsaz op wierklech héichwäerteg, rauscharm Kategorien fokusséiert, amplaz all verfügbar Reegel direkt z'aktivéieren.

**Kleng Entreprise.** Déi meescht modern Sproochökosystemer enthalen fäeg, gratis statesch-Analyse-Tooling; et an der CI mat engem vernünftege Standard-Reegelsaz z'aktivéieren, verlaangt wéineg Investitioun. Konzentréiert Iech op d'Gaten vun neie Befunde, amplaz ze probéieren, e bestoende Réckstand all op eemol ze léisen.

**Grouss Entreprise.** D'Gestioun vun der Falsch-Positiv-Rate an d'Schwéierwäert-Triage ginn op dëser Skala bewosst wesentlech, well en schlecht ofgestëmmt Tool, dat iwwerméisseg Rausch iwwer Dosende vun Equipë generéiert, organisatiounswäit ignoréiert gëtt. Investéiert an e dedizéierte Besëtzer fir d'Konfiguratioun vun der statescher-Analyse-Tooling selwer, a behandelt d'Reegelofstëmmung als lafend Disziplin amplaz als eemoleg Setup-Aufgab.

**Ëffentlech Verwaltung.** Statesch-Analyse-Befunde, besonnesch sécherheetsrelatéiert, sinn dacks direkt relevant fir Compliance- an Audit-Ufuerderungen. Haalt en dokumentéierten, auditéierbare Prozess dofir, wéi Befunde triagéiert, repariert oder formell mat engem opgezeechenten Grond ofgewellegt ginn, well dës Dokumentatioun selwer dacks dat ass, wat en externen Auditeur gesi wëll.

## Beispiller

**Grouss Entreprise.** Dem Statesch-Analyse-Dashboard vun enger Softwarefirma hate sech iwwer véierzegdausend ongeléist Befunde iwwer hir Codebase ugehäuft, no e puer Joer ouni schwéierwäert-gewiichte Triage, eng Zuel sou grouss, datt Ingenieuren de Dashboard gréisstendeels guer net méi ugekuckt hunn. Een iwwerschaffte Usaz huet Befunde no Schwéierwäert klasséiert, festgestallt, datt manner wéi zweehonnert wierklech kritesch waren, a gatet d'CI spezifesch op nei kritesch a Befunde mat héijem Schwéierwäert, wärend de Réckstand mat niddregem Schwéierwäert duerch normal Code-Ënnerhalt graduell schrumpele sollt. Bannent sechs Méint waren kritesch Befunde op eenzel Zifferen erofgaangen, a, méi wichteg, Ëmfro-Donnéeë vun Ingenieuren hunn erneiert Vertrauen an dem Tool säin Output gewisen, elo wou en e handhabbart, wierklech handlungsfäegt Signal amplaz engem iwwerwältegende, ignoréierte Réckstand weist.

**Ëffentlech Verwaltung.** D'Sécherheetspolitik vun enger Verdeedegungsagence fir d'Software-Versuergungskette huet statesch-Analyse-Scanning mat null ongeléisten Befunde virun all Verëffentlechung verlaangt, eng Politik, déi an der Praxis Entwécklungsequipë dozou gefouert huet, grouss Zuelen u Befunde z'ënnerdrécken, dorënner e puer richteg Sécherheetsprobleemer, einfach fir Verëffentlechungsdeadlines ënner engem onpraktikabelen Alles-oder-Näischt-Gate ze erfëllen. Eng iwwerschafft Politik huet null nei kritesch oder Héich-Schwéierwäert-Befunde, déi duerch eng bestëmmte Verëffentlechung agefouert goufen, verlaangt, kombinéiert mat engem dokumentéierten, verfollegte Behiewungsplang an Zäitplang fir de Legacy-Réckstand, quartalsweis vun engem Sécherheets-Governance-Gremium iwwerpréift. Dësen praktesche, gestaffelten Usaz huet souwuel wierklech Sécherheetskontroll fir neie Code restauréiert wéi och reell, moossbar Fortschrëtter géint de Legacy-Réckstand iwwer uechtzéng Méint gemaach, am Géigesaz zu der onpraktikabeler fréierer Politik, déi meeschtens Ënnerdréckung amplaz richteg Reparaturen produzéiert hat.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der gutt gemanagter statescher Analyse ass, richteg Defekter a Sécherheetslücken ze fänken, ier se an d'Produktioun kommen, zu Käschte, déi vill méi niddreg sinn, wéi den entspriechende mënschleche Review-Opwand fir déi selwecht Ofdeckung verlaange géif. D'Beispill vun der Verdeedegungsagence hei driwwer weist d'Käschte vum falschen Ëmgoen domat: eng onpraktikabel Alles-oder-Näischt-Politik hat tatsächlech d'wierklech Sécherheetskontroll duerch d'Opreiung vun Ënnerdréckung reduzéiert, dat Géigendeel vun hirer Absicht.

D'Gesamtbesëtzkäschte (TCO) enthalen d'Tooling selwer, dacks gratis oder bëlleg fir heefeg Sproochökosystemer, an déi lafend Disziplin vun der Schwéierwäert-Triage, der Falsch-Positiv-Gestioun an der Planung vun der Legacy-Réckstand-Behiewung. Déi lafend Disziplin, méi wéi d'Tool selwer, bestëmmt, ob e statesch-Analyse-Programm wierklechen, vertrauenswierdege Wäert liwwert oder zu ignoréiertem Rausch degradéiert.

## Anti-Musteren a Falen

- **Rau Befundzuel als d'Metrik behandelen:** vermëscht trivial a schwéier Problemer a gëtt liicht duerch Ënnerdréckung manipuléiert.
- **Verlaangen, datt de ganzen historesche Réckstand geléist ass, ier nei Aarbecht weidergeet:** normalerweis onpraktesch a féiert zu Ënnerdréckung amplaz richteg Reparaturen.
- **D'Falsch-Positiv-Rate ignoréieren:** en net gemanagte Rauschniveau féiert Equipë dozou, dem Tool säin Output komplett auszeblenden, och richteg Befunde.
- **Roueg, net dokumentéiert Ënnerdréckung vu legitime Befunde:** eroderéiert dem Tool säi Signal a hannerléisst keng Audit-Spuer fir Compliance-Zwecker.
- **E statesch-Analyse-Befund als automatescht Uerteel ouni mënschlech Review behandelen:** verpasst Kontext, dee en Tool net gesäit.
- **Befunde ni mat Komplexitéits- an Hotspot-Donnéeë cross-referenzéieren:** verpasst dat méi staarkt Prioritéitssignal, dat konvergent Beweiser bidden.

## Reifegradmodell

- **Niveau 1, Ufank:** Statesch Analyse leeft net, oder Befunde sammelen sech ongemanagt un, ouni Schwéierwäert-Triage oder Tendenzverfollegung.
- **Niveau 2, Entwécklung:** E puer statesch Analyse leeft an der CI, mä d'Schwéierwäert-Triage ass inkonsequent an d'Falsch-Positiv-Rate ass ongemanagt.
- **Niveau 3, Standardiséierung:** Befunde sinn schwéierwäert-gewiicht, an d'CI gatet organisatiounswäit op nei kritesch a Héich-Schwéierwäert-Befunde.
- **Niveau 4, Management:** D'Falsch-Positiv-Rate gëtt aktiv ofgestëmmt, de Legacy-Réckstand huet en dokumentéierte, getaktete Behiewungsplang, a Ofwëllegunge si siichtbar an dokumentéiert.
- **Niveau 5, Orchestratioun:** Statesch-Analyse-Befunde, Komplexitéitsdonnéeë an Hotspot-Donnéeë ginn routinemässeg cross-referenzéiert, fir d'Investitioun ze prioritiséieren, an d'Organisatioun kann op spezifesch, moossbar Defekt- oder Sécherheetsverbesserunge weisen, déi op de Programm zeréckzeféieren sinn.

## Iddie fir d'Diskussioun

1. Wat ass eis aktuell schwéierwäert-gewiicht Tendenz, a verbessert oder verschlechtert se sech?
2. Wéi grouss ass eise Legacy-Befund-Réckstand, an hu mir e bewosste Plang, fir en ze reduzéieren?
3. Wat ass eis geschate Falsch-Positiv-Rate fir eis rauschendst Befundkategorie?
4. Vertrauen Ingenieuren an eisem Team eisem statesch-Analyse-Output aktuell, oder ignoréieren se en?
5. Wou konvergéiere statesch-Analyse-Befunde mat Komplexitéits- oder Hotspot-Donnéeën an eiser Codebase?

## Wichtegst Erkenntnisser

- Verfollegt eng **schwéierwäert-gewiicht Tendenz**, keng rau Befundzuel, déi trivial a schwéier Problemer vermëscht.
- Gatet d'CI op **nei agefouert Befunde**, net op de ganze historesche Réckstand, fir Réckschrëtt ze verhënneren, ouni eng onpraktesch All-op-eemol-Reparatur ze verlaangen.
- Managt d'**Falsch-Positiv-Rate** aktiv; net gemanagte Rausch zerstéiert d'Vertrauen an d'Tool a féiert dozou, datt Befunde pauschal ignoréiert ginn.
- Behandelt Befunde als **Opfuerderung fir mënschlech Review**, mat siichtbaren, dokumentéierte Ofwëllegungen, net als automatescht Uerteel oder roueg Ënnerdréckung.
- Cross-referenzéiert statesch Analyse mat **Komplexitéits- an Hotspot-Donnéeën** (Themen 4.1, 4.3) fir konvergent, méi staarkt Prioritéitsbeweiser.

## Referenzen a weiderféierend Lektür

- *Static Program Analysis*, vum Anders Møller a Michael I. Schwartzbach (déi theoretesch a praktesch Grondlage vu Techniken vun der statescher Analyse).
- OWASP's Orientéierung zum Static Application Security Testing (SAST), Deel vun de méi breeden Ressourcen vun der OWASP Foundation iwwer Praktike fir sécher Softwareentwécklung.
- *Refactoring: Improving the Design of Existing Code*, vum Martin Fowler (de Code-Smell-Katalog, op dee sech vill statesch-Analyse-Tooling stëtzt).
- *Working Effectively with Legacy Code*, vum Michael Feathers (de Gestioun vun engem Legacy-Réckstand u Qualitéitsproblemer an enger etabléierter Codebase).
