# 4.3 Code-Churn an Hotspot-Analyse

## Iwwerbléck a Motivatioun

**Code-Churn** (Code churn) moosst, wéi dacks eng Datei oder e Modul sech iwwer d'Zäit ännert, hinzugefüügt, geännert a geläscht Zeile iwwer openeen folgend Commits. Eleng ass Churn e zimlech schwaacht Signal: e puer Dateie ännere sech dacks, well se ënner aktiver, gesonder Entwécklung stinn, an e puer ännere sech selten, well se stabil a korrekt sinn, net well se vernoléissegt ginn. Déi richteg diagnostesch Kraaft vum Usaz vun dësem Thema kënnt dovun, Churn mat Komplexitéit (Thema 4.1) ze kombinéieren: eng Datei, déi souwuel dacks geännert gëtt wéi och héich komplex ass, e **Hotspot**, ass disproportional wahrscheinlech eng Quell vu Defekter an e Bremsklotz fir d'Equipe-Geschwindegkeet, an empiresch Fuerschung bestätegt dat konsequent iwwer vill Codebasen an Organisatiounen.

**Hotspot-Analyse**, populariséiert duerch dem Adam Tornhill seng Aarbecht iwwer Software-Analytik, ass spezifesch wäertvoll, well se keng manuell Ëmfro oder subjektiv Uerteelskraaft brauch, fir hir Ziler ze fannen. D'[Versiounskontroll](https://en.wikipedia.org/wiki/Version_control)-Geschicht enthält schonn alles, wat néideg ass, fir souwuel Churn wéi och, a Kombinatioun mat statescher Analyse-Tooling, Komplexitéit fir all Datei an enger Codebase automatesch ze berechnen. Dat léisst eng Equipe oder Organisatioun mat reelle Beweiser, amplaz mat Anekdoten oder der haardsten Beschwerd an enger Retrospektiv, genee identifizéieren, wéi e klenge Bruchdeel vun der Codebase als éischt Refactoring-Opmierksamkeet verdéngt.

Fir grouss Equipë léist Hotspot-Analyse e wierklecht Allokatiounsproblem: eng Codebase mat Honnertdausende vun Zeilen huet vill méi Code, wéi all Equipe sech leeschte kann, ëmfaassend ze refactoréieren, an d'Intuitioun, wou déi schlëmmst Problemer wunnen, ass dacks falsch, verzerrt vun deem, deen am rezentsten geklot huet, oder vun der Datei, déi e Senior-Ingenieur zoufälleg net gäre mécht. Entreprisen a Regierungsorganisatiounen, déi grouss, laangliewege Codebasen managen, hänken vun dëser datebaséierter Prioritéitsetzung of, fir wierklech knapp Refactoring-Budget dohin ze leeden, wou et de gréissten Retour bréngt.

## Grondprinzipien

- **Churn eleng ass e schwaacht Signal; Churn kombinéiert mat Komplexitéit ass staark.** D'Kombinatioun, net eng vun de Metriken eleng, identifizéiert e richtegen Hotspot.
- **Hotspot-Analyse brauch keng manuell Ëmfro.** D'Versiounskontroll-Geschicht enthält schonn alles, wat néideg ass, fir se automatesch ze berechnen.
- **E Hotspot ass e Prioritéitssignal, kee automatescht Uerteel.** Mënschlech Uerteelskraaft ass nach ëmmer néideg, fir ze entscheeden, wéi eng Aktioun e spezifeschen Hotspot verdéngt.
- **Heefeg Ännerung ass net inherent schlecht.** E puer Churn reflektéiert gesond, aktiv Entwécklung amplaz e Qualitéitsproblem.
- **Dës Analyse skaléiert genee do, wou d'Intuitioun versot:** a grousse Codebasen, déi ze grouss sinn, fir datt eng eenzel Persoun se iwwerblécke an nëmmen no Gefill prioritiséieren kéint.

## Recommandatiounen

### Churn a Komplexitéit zesummen berechnen a no hirer Kombinatioun klasséieren

Extrahéiert d'Ännerungsfrequenz pro Datei aus der Versiounskontroll-Geschicht iwwer e sënnvolle Fënster, typesch sechs Méint bis e Joer, a paart se mat engem Komplexitéitsmooss (Thema 4.1) fir déiselwecht Dateien. Klasséiert Dateie no der Kombinatioun, normalerweis dem Produkt vu Churn a Komplexitéit, amplaz no enger vun de Metriken eleng, well dës Kombinatioun dat ass, wat déi zougrondeliggend Fuerschung konsequent mat erhéichte Defektraten an Ënnerhaltskäschte verbënnt.

### D'Top-Hotspots mat mënschlecher Uerteelskraaft ënnersichen, ier Dir handelt

Eng klasséiert Hotspot-Lëscht identifizéiert Kandidaten fir Opmierksamkeet, keng automatesch Aktiounslëscht. Ënnersicht fir all Är Top-Hotspots mat mënschlechem A: ass dëst wierklech schlecht designte Code, deen Refactoring brauch, oder ass et eng Datei, déi legitim heefeg Ännerung brauch, well se am Zentrum vun aktiver, sech entwéckelnder Geschäftslogik sëtzt, an deem Fall d'Prioritéit éischter besser Tester oder méi kloer Dokumentatioun wier amplaz eng strukturell Neischreiwung. Dat spigelt dem Thema 4.1 seng Ënnerscheedung tëscht wesentlecher a zoufälleger Komplexitéit, hei op dat kombinéiert Churn-Komplexitéits-Signal ugewannt.

### Hotspots géint Incident- an Defektdonnéeë cross-referenzéieren

Wou verfügbar, kontrolléiert, ob Är identifizéiert Hotspots mat tatsächleche Produktiounsincidenter (Thema 6.2) oder Defekt-Escape-Donnéeë (Thema 5.1) korreléieren. Eng staark Korrelatioun validéiert d'Hotspot-Analyse als wierklech prädiktiv fir Är spezifesch Codebase a stäerkt de Businesscase fir dorop ze handelen; eng schwaach oder feelend Korrelatioun suggeréiert entweder en Donnéequalitéitsproblem oder datt Churn a Komplexitéit an Ärem besonnesche Kontext net déi richteg Kombinatioun vu Signaler sinn, no där ee prioritiséiere soll.

### D'Hotspot-Tendenz iwwer openeen folgend Analysen verfollegen, net nëmmen en eenzelen Snapshot

Féiert d'Hotspot-Analyse periodesch nei duerch, quartalsweis ass heefeg, a verfollegt, ob fréier identifizéiert Hotspots sech verbesseren, verschlechteren oder geléist sinn, an ob nei opdauchen. E Hotspot, deen iwwer méi Analysezyklen bestoe bleift, trotz widderholl Markéierung, weist entweder, datt Behiewungsopwand ni tatsächlech ugewannt gouf, oder datt e fréiere Behiewungsversuch dat richtegt zougrondeliggend Problem net adresséiert huet.

### Hotspot-Donnéeë benotzen, fir Prioritéitsgespréicher vum Team ze informéieren, net ze ersetzen

Presentéiert d'Hotspot-Analyse als Beweis an enger Prioritéitsdiskussioun, net als automatescht Mandat, dat dem Team säin eegent kontextuellt Uerteel doriwwer iwwerschreift, wat am Moment am wichtegsten ass. Eng Equipe ka gutt, legitim Grënn hunn, e bekannten Hotspot temporär ze deprioritiséieren, eng kommend gepland Neischreiwung mécht inkrementellt Refactoring zu verschwendetem Opwand zum Beispill, an d'Analyse soll dat Gespréich informéieren, net ersetzen.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Intuitiounsbaséiert Prioritéitsetzung | Séier, keng Tooling néideg, notzt dem Team säi Kontextwëssen | Verzerrt duerch Rezenz, perséinlech Virléiften an deen, deen am haardsten klot |
| Churn eleng | Einfach ze berechnen | Schwaacht Signal eleng; heefeg Ännerung ass net inherent schlecht |
| Churn kombinéiert mat Komplexitéit (Hotspot-Analyse) | Staark, beweisbaséiert, automatesch aus bestoende Donnéeën | Brauch Kombinatioun vun zwou Donnéequellen an Interpretatioun vun de Resultater mat Uerteelskraaft |
| Hotspot-Analyse géint Incident-Donnéeë cross-referenzéiert | Validéiert, stäerkste Beweis fir Prioritéitsetzung | Brauch zouverlässeg Incident-zu-Code-Verknüpfung, déi net all Organisatioun huet |

D'zentral Spannung ass **Beweis versus Kontext**. Hotspot-Analyse liwwert objektiv, skaléierbar Beweiser, déi intuitiounsbaséiert Prioritéitsetzung an der Gréisst vun enger grousser, onbekannter oder laangliewiger Codebase net erreeche kann, mä et feelt hir dat kontextuellt Uerteel, dat eng Equipe doriwwer huet, firwat en bestëmmten Hotspot elo wichteg ass oder net. Léist d'Spannung, andeems Dir Hotspot-Analyse als Beweisbasis fir e Prioritéitsgespréich behandelt, kombinéiert mat, ni ersat duerch, dem Team sengem eegene kontextuelle Uerteel iwwer Timing an Ofwäiungen.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wat sinn eis Top-fënnef-Hotspots, no Churn a Komplexitéit zesummen klasséiert, a géif dës Ranglëscht mat der Intuitioun vun eisem Team doriwwer iwwereneestëmmen, wou eis schlëmmst Problemer wunnen?** Féiert d'Analyse duerch a vergläicht d'Resultat mat deem, wat Äert Team virun den Donnéeë geroden hätt; Diskrepanzen sinn dacks de wäertvollste Befund.

2. **Korreléieren eis identifizéiert Hotspots mat tatsächleche Produktiounsincidenter oder Defekt-Escape-Donnéeën?** Wann Dir d'Donnéeë hutt, fir dat ze kontrolléieren, maacht et direkt; wann net, ass dës Lück selwer et wäert, als eppes benannt ze ginn, wouropper ee hiarbeede soll.

3. **Ass fir eisen aktuellen Top-Hotspot dat zougrondeliggend Problem wesentlech Komplexitéit, déi legitim heefeg Ännerung verlaangt, oder zoufälleg Komplexitéit, déi e Refactor wierklech reparéiere kéint?** Gitt d'Datei zesummen duerch a mécht dëst Uerteel explizit, amplaz eng vun den Äntwerten unzehuelen.

4. **Ass e fréier identifizéierten Hotspot iwwer méi Analysezyklen bestoe bliwwen, trotz Markéierung?** Wann jo, ënnersicht éierlech, firwat: Behiewung gouf ni tatsächlech probéiert, oder e fréieren Versuch huet déi richteg zougrondeliggend Ursaach net adresséiert.

5. **Prioritiséiere mir Refactoring-Aarbecht aktuell op Basis vu Beweiser, oder op Basis vun deem, deen am rezentsten oder am haardsten geklot huet?** Sidd éierlech iwwer Äre tatsächlechen aktuelle Prioritéitsetzungsprozess a wéi en sech mat deem vergläicht, wat eng beweisbaséiert Hotspot-Analyse suggeréiere géif.

6. **Wat géif et eis, an Defektrate oder Liwwerverlangsamung, kaschten, eisen aktuellen Top-Hotspot nach e Joer onadresséiert ze loossen?** Dës Fro forcéiert eng konkret Käschteschätzung, déi eng Prioritéitsentscheedung verankere kann, amplaz den Hotspot als abstrakt, liicht deprioritiséierbar Suerg ze loossen.

## Sekteure-Perspektiv

**Startup.** Formell Hotspot-Analyse ass normalerweis onnéideg bei enger klenger, jonker Codebase, déi dat ganzt Team nach kollektiv am Kapp hält. D'Technik gëtt spezifesch wäertvoll, soubal d'Codebase iwwer d'Gréisst eraus gewuess ass, wou eng eenzel Persoun déi schlëmmste Beräicher zouverlässeg aus dem Gedächtnis eleng identifizéiere kann, dacks iergendwou an den éischten een oder zwee Joer vun nohaltegem Wuesstem.

**Kleng Entreprise.** Gratis oder bëllegt Tooling ka Churn-Donnéeë direkt aus Ärer bestoender Versiounskontroll-Geschicht mat minimalem Setup extrahéieren; kombinéiert se mat de Komplexitéitsdonnéeën, déi Äre bestoende Linter oder Static-Analysis-Tool schonn mellt, amplaz op dëser Skala an dedizéiert kommerziell Hotspot-Analysesoftware ze investéieren.

**Grouss Entreprise.** Hei bréngt Hotspot-Analyse am meeschte Retour fir beweisbaséiert Prioritéitsetzung, well d'Intuitioun op der Skala vun enger Codebase, déi Honnerte vu Servicer an Dausende vun Dateie ëmfaasst, wierklech versot. Investéiert an déi regelméisseg Duerchféierung vun dëser Analyse iwwer déi ganz Codebase an d'Cross-Referenzéierung géint Incident-Donnéeë, fir e validéierte, verdeedegbare Fall fir Refactoring-Investitioun opzebauen.

**Ëffentlech Verwaltung.** Laangliewege Systemer, heiansdo Joerzéngte al, passen natierlech zur Hotspot-Analyse, well déi accumuléiert Versiounskontroll-Geschicht e räichen, laangfristegt Signal doriwwer liwwert, wéi eng Deeler vum System iwwer d'Zäit wierklech problematesch waren. Dësen beweisbaséierten Usaz ass och en iwwerzeegend, konkret Tool, fir Moderniséierungsinvestitioun géintiwwer Stakeholderen ze justifizéieren, déi méi wéi dem Ingenieur seng informell Meenung brauchen, fir d'Finanzéierung ze genehmegen.

## Beispiller

**Grouss Entreprise.** D'Schuedbehandlungsplattform vun enger Versécherungsfirma, déi iwwer zwou Millioune Zeilen Code iwwer Dosende vu Servicer ëmfaasst huet, hat Joren vun informelle Reklamatioune gesammelt, datt "de Schued-Validatiounsmodul" problematesch wier, awer aus dëse Reklamatioune war ni eng formell Prioritéitsetzung gefollegt. Eng Hotspot-Analyse, déi sechs Méint Churn-Donnéeë mat Komplexitéitsscore kombinéiert huet, huet eng komplett aner Datei als tatsächlechen Top-Hotspot identifizéiert, e gedeelt Währungsëmrechnungs-Utility, déif an enger selten diskutéierter Ofhängegkeet vergruewen, dat ni an enger Retrospektiv-Reklamatioun opgetaucht war. D'Cross-Referenzéierung géint Incident-Donnéeë huet bestätegt, datt dës Utility iwwer dat viregt Joer an e disproportionalen Undeel vu Finanzberechnungsdefekter involvéiert war, an e geziilte Refactor vun där spezifescher Utility, amplaz vum Modul, dee jiddereen informell beschëllegt hat, huet bannent dem folgende Quartal eng moossbar Reduktioun vun deene verbonnenen Incidenter produzéiert.

**Ëffentlech Verwaltung.** Dem Lizenzsystem vun enger Staatsagence fir Gefierer, Joerzéngte aalt, gouf als Deel vun engem Moderniséierungs-Businesscase eng Hotspot-Analyse ënnerzunn. D'Analyse huet e klenge Cluster vun Dateien identifizéiert, ënner 3 % vun der Gesamtcodebase, verantwortlech fir en disproportionalen Undeel souwuel vu Churn wéi och Komplexitéit, an d'Cross-Referenzéierung géint dem Agence säin Incident-Log huet gewisen, datt dësen Cluster fir bal 40 % vun alle gemellte Systemdefekter iwwer déi viregt dräi Joer verantwortlech war. Dëse konkrete, beweisbaséierte Befund, vill iwwerzeegender wéi eng allgemeng Behaaptung, "de System ass al a brauch Moderniséierung", gouf zum Zentralstéck vun enger erfollegräicher Budgetufro fir eng geziilt, inkrementell Moderniséierungsmoossnam, fokusséiert spezifesch op dee Cluster, amplaz fir en vill méi deiere kompletten Systemersatz.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Hotspot-Analyse ass geziilt, beweisbaséiert Investitioun: allen zwee Beispiller hei driwwer weisen e Fall, wou formell Analyse d'Refactoring-Opmierksamkeet vun deem ewechgeleet huet, wou informell Reklamatioun se fokusséiert hat, an dohinner, wou d'Donnéeë tatsächlech gewisen hunn, datt de Problem wunnt, wat e moossbar besseren Retour produzéiert huet, wéi eng net geziilt oder intuitiounsgedriwwen Investitioun et hätt.

D'Gesamtbesëtzkäschte (TCO) sinn niddreg, well d'Churn-Donnéeë direkt aus der bestoender Versiounskontroll-Geschicht kommen an d'Komplexitéitsdonnéeë normalerweis schonn aus der Static-Analysis-Tooling verfügbar sinn (Thema 4.4); d'Haaptinvestitioun ass d'periodesch Analyseopwand an d'mënschlech Uerteelskraaftzäit, fir d'Resultater ze interpretéieren an ze entscheeden, wéi eng Aktioun all identifizéierten Hotspot verdéngt.

## Anti-Musteren a Falen

- **Churn eleng ouni Komplexitéit benotzen:** e schwaacht Signal eleng, dat gesonden, aktiv entwéckelte Code als falschen Positiv markéiere kann.
- **Eng Hotspot-Ranglëscht als automatesch Aktiounslëscht ouni mënschlech Uerteelskraaft behandelen:** verpasst d'Ënnerscheedung tëscht wesentlech a zoufälleg, déi déi richteg Äntwert bestëmmt.
- **Refactoring op Basis vun der haardster Reklamatioun amplaz vu Beweiser prioritiséieren:** leet Opwand dacks vun do ewech, wou d'Donnéeë tatsächlech weisen, datt de Problem wunnt.
- **Hotspots ni géint Incident- oder Defektdonnéeë cross-referenzéieren:** verpasst de Validatiounsschrëtt, dee de Fall fir dorop ze handelen stäerkt.
- **D'Analyse eemol duerchféieren an ni widderhuelen:** verpasst, ob Behiewungsopwand iwwer d'Zäit tatsächlech funktionéiert.
- **E persistent markéierten Hotspot ignoréieren, ouni ze ënnersichen, firwat d'Behiewung net hale bliwwen ass:** verschwent den diagnostesche Wäert vun der widderhuelender Analyse.

## Reifegradmodell

- **Niveau 1, Ufank:** Refactoring-Prioritéite ginn duerch Intuitioun oder Reklamatiounsvolumen gesat, ouni datt Churn- oder Komplexitéitsdonnéeë d'Entscheedung informéieren.
- **Niveau 2, Entwécklung:** E puer Equipë kontrolléieren informell Churn- oder Komplexitéitsdonnéeën, awer et gëtt keng konsequent, organisatiounswäit Hotspot-Analysepraxis.
- **Niveau 3, Standardiséierung:** Hotspot-Analyse, déi Churn a Komplexitéit kombinéiert, leeft regelméisseg a informéiert konsequent d'Refactoring-Prioritéitsetzung organisatiounswäit.
- **Niveau 4, Management:** Hotspots ginn géint Incident- an Defektdonnéeë cross-referenzéiert, fir d'Analyse ze validéieren, an d'Tendenz iwwer openeen folgend Zyklen gëtt aktiv verfollegt.
- **Niveau 5, Orchestratioun:** D'Organisatioun kann op spezifesch, moossbar Verbesserunge vun der Defektrate oder der Liwwerung duerch hotspot-informéiert Refactoring-Investitioun weisen, an d'Analyse ass e routinemässegen, vertrauenswierdegen Input fir Engineering-Investitiounsentscheedungen.

## Iddie fir d'Diskussioun

1. Wéi géif eis Top-Hotspot-Lëscht ausgesinn, wa mir dës Analyse haut duerchféieren?
2. Géif dës Lëscht mam informelle Gefill vun eisem Team iwwer eis schlëmmst Problemberäicher iwwereneestëmmen oder him widdersprieche?
3. Hu mir d'Donnéeë, fir Hotspots géint tatsächlech Incidenter ze cross-referenzéieren?
4. Ass e bekannte Problembereich trotz fréiere Versich, en ze reparéieren, bestoe bliwwen, a firwat?
5. Wat géif et eis kaschten, eisen aktuellen Top-Hotspot nach e Joer onadresséiert ze loossen?

## Wichtegst Erkenntnisser

- **Churn kombinéiert mat Komplexitéit** identifizéiert richteg Hotspots vill méi zouverlässeg wéi eng vun de Metriken eleng.
- Hotspot-Analyse brauch **keng manuell Ëmfro**; si ass automatesch aus bestoende Versiounskontroll- a Static-Analysis-Donnéeë berechenbar.
- Behandelt eng Hotspot-Ranglëscht als **Beweis fir d'Prioritéitsetzung**, net als automatescht Uerteel; mënschlech Uerteelskraaft ass nach ëmmer néideg.
- **Cross-referenzéiert Hotspots géint Incident- an Defektdonnéeën**, fir d'Analyse ze validéieren an de Fall fir dorop ze handelen ze stäerken.
- Verfollegt Hotspots **iwwer openeen folgend Analysezyklen**, fir ze bestätegen, datt Behiewung tatsächlech funktionéiert, net nëmmen eemol als Snapshot.

## Referenzen a weiderféierend Lektür

- *Your Code as a Crime Scene*, vum Adam Tornhill (de Grondlagentext iwwer Hotspot-Analyse, déi Churn a Komplexitéit aus Versiounskontroll-Donnéeën kombinéiert).
- *Software Design X-Rays*, vum Adam Tornhill (weider Techniken fir behavioural Code-Analyse mat Versiounskontroll-Geschicht).
- Nagappan, Nachiappan, and Thomas Ball, "Use of Relative Code Churn Measures to Predict System Defect Density," *ICSE* (2005): empiresch Fuerschung iwwer d'Bezéiung tëscht Churn an Defektdicht.
- *Refactoring: Improving the Design of Existing Code*, vum Martin Fowler (Techniken, fir zoufälleg Komplexitéit unzegoen, soubal se identifizéiert ass).
