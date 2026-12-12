# 2.7 Warteschlaangentheorie (Queueing Theory)

## Iwwerbléck a Motivatioun

**[Warteschlaangentheorie](https://en.wikipedia.org/wiki/Queueing_theory)** ass d'mathematescht Studium vu Waardeschlaangen. Si kléngt wéi eng komesch Paassung fir e Buch iwwer Softwareengineering-Metriken, bis een bemierkt, wéi vill vun enger Liwwer-Pipeline tatsächlech eng Schlaang ass: e Pull Request, deen op e Reviewer waart, e Commit, dee op e CI-Runner waart, en Ticket, dat waart, fir opgeholl ze ginn, eng Support-Noriicht vun engem Client, déi op eng Äntwert waart. Thema 2.4 huet Flow Load a Flow Time scho virgestallt a gewisen, datt d'Iwwerlaaschtung vun engem Wäertstroum d'Liwwerung staark verlangsamt, an d'Themen 2.5 an 2.6 hunn gewisen, datt déi meescht Liwwerzäit Waardezäit ass, keng Aarbechtszäit. D'Warteschlaangentheorie ass déi zougrondeliggend Mathematik, déi erkläert, firwat dat alles wouer ass, net nëmmen e beobachte Muster.

Dat eenzegt nëtzlechst Resultat ass **[Little säi Gesetz](https://en.wikipedia.org/wiki/Little%27s_law)**, en Theorem, dat 1961 vum Operations Researcher John Little bewisen gouf: déi duerchschnëttlech Zuel vun Items an engem stabille System gläicht der duerchschnëttlecher Arrivée-Taux vun Items, multiplizéiert mat der duerchschnëttlecher Zäit, déi all Item am System verbréngt. Thema 2.4 huet dëst Resultat schonn ënner de Flow-Framework-eegenen Nimm benotzt, Flow Load gläicht Arrivée-Taux mol Flow Time. Am méi breede Wortschatz vun dësem Buch liest et sech och als Work in Process (Thema 2.5) gläicht der Arrivée-Taux vun neier Aarbecht multiplizéiert mat der Cycle Time (Thema 2.6). Dat ass keng Faustregel oder eng Korrelatioun, déi an e puer Studien beobacht gouf. Et ass e Beweis, deen fir all stabille Schlaang gëllt, onofhängeg dovun, wat d'Schlaang veraarbecht oder wéi se entscheet, un wat se als nächst schafft.

Fir eng grouss Equipe ass dës Allgemenheet de Punkt. Little säi Gesetz gëtt Iech e Sanity-Check, dee identesch funktionéiert, egal ob d'Schlaang e Kanban-Board, e Message Broker oder eng gedeelt CI-Pipeline ass. Wann Äre gemoossene Work in Process, Arrivée-Taux a Cycle Time d'Gläichung net ongeféier erfëllen, ass eng vunÄren dräi Zuelen falsch, normalerweis wéinst enger inkonsistenter Definitioun dovun, wat als "am Gaang" oder "ukomm" zielt. Entreprisen a Regierungsorganisatiounen lafen Dosende vun esou Schlaangen zur selwechter Zäit, gedeelte Code-Review-Pools, gedeelt Testëmfeld, gedeelt Guttheeschungsgremien, a Little säi Gesetz ass dat bëllegst verfügbart Instrument, fir eng schlecht Metrikdefinitioun ze fänken, ier se eng schlecht Personal- oder Prozessentscheedung dréit.

## Grondprinzipien

- **Little säi Gesetz ass e Beweis, keng Heuristik.** Work in Process gläicht Arrivée-Taux mol Cycle Time, fir all stabille Schlaang, an et ass e séiere Check, ob Är Liwwermetriken intern konsistent sinn.
- **D'Auslaaschtung skaléiert net linear mat der Waardezäit.** Wann eng gedeelt Ressource sech voller Auslaaschtung nähert, wiisst d'Schlaange-Verspéidung staark, net graduell. Eng Ressource, déi zu 95% beschäftegt ass, waart dacks vill Mol méi laang wéi eng bei 80%, net just "e bëssen méi schlecht".
- **Den Duerchschnëtt vun enger Schlaang verstoppt hire schlëmmste Fall.** Nëmmen déi mëttler Waardezäit ze rapportéieren verbirgt de laangen, schmerzhafte Schwanz bei der Kapazitéit, genee dat, virun dat Thema 1.6 warnt, wann et ëm d'Benotze vu Perzentiler amplaz Duerchschnëtter geet.
- **Wéi eng Schlaang definéiert ass, kann esou einfach manipuléiert ginn wéi all aner Metrik.** Ob eppes als "ukomm", "am Gaang" oder "bedéngt" zielt, ass eng Wiel, a si ka getuned ginn, fir en Dashboard ze schmeechelen, ouni ze änneren, wat tatsächlech mat der Aarbecht geschitt.
- **Eng Pipeline ass normalerweis eng Schlaang vu Schlaangen.** Eng Liwwer-Pipeline kettelt e puer Stadien zesummen, an déi lues Stuf setzt den Tempo fir déi ganz Kette, onofhängeg dovun, wéi séier déi aner lafen.

## Recommandatiounen

### Little säi Gesetz benotzen, fir Är eege Zuelen ze kontrolléieren, ier Dir hinne vertraut

Hëlt de gemoossenen duerchschnëttleche Work in Process vun Ärer Equipe, hir duerchschnëttlech Arrivée-Taux vun neien Items pro Woch a hir duerchschnëttlech Cycle Time, a kontrolléiert, ob Work in Process ongeféier gläich Arrivée-Taux mol Cycle Time ass. Wann net, hëlt net un, d'Theorie wier falsch. Sicht no der tatsächlecher Ursaach: eng inkonsistent gezielt Stufegrenz, Aarbecht, déi "blockéiert" läit, awer nach ëmmer als am Process gezielt gëtt, oder eng Arrivée-Taux, gemooss iwwer en anert Fënster wéi d'Cycle Time. Dëse Check fänkt méi schlecht Instrumentéierung, wéi déi meescht Equipë op eng aner Aart fannen.

### D'Auslaaschtung fir all gedeelt, kapazitéitsbeschränkt Ressource direkt verfollegen

Identifizéiert d'Ressourcen, déi Är Liwwer-Pipeline iwwer vill Equipë deelt, e Code-Review-Pool, e CI-Cluster, eng Staging-Ëmfeld, a moosst, wéi beschäftegt all eng als Undeel vun hirer verfügbarer Kapazitéit leeft, ier Dir plangt, se no bei hirer Limit ze loossen. Eng gedeelt Reviewer-Grupp, déi no bei voller Kapazitéit leeft, produzéiert Review-Schlaange-Waardezäiten, déi vill méi séier wuessen wéi déi bescheiden Erhéijung vun der Nofro, déi se verursaacht huet, genee d'Dynamik hannert dem Rot vum Thema 2.9, d'Zäit bis zur éischter Review als Leading Indicator ze beobachten.

### Arrivée-Taux, Erfollegstaux, Feelertaux a Skip-Taux trennen

Widdersteet der Versuchung, alles, wat eng Schlaang verléisst, an eng eenzeg "Throughput"- oder "Service-Taux"-Zuel ze kollabéieren. Verfollegt véier Saachen separat: wéi séier Aarbecht ukënnt, wéi vill dovun erfollegräich fäerdeg gëtt, wéi vill feelschléit a Nacharbecht brauch, a wéi vill opginn oder roueg gefall gëtt, ier iergendeen se ofschléisst. Eng Pipeline, déi séier ausgesäit, well hir Skip-Taux roueg geklommen ass, liwwert tatsächlech net méi, a nëmmen d'separat Verfollegung vun dëse véier Taxe weist Iech dat.

### Méi-Stufe-Pipelinen als Schlaang vu Schlaange modelléieren

Behandelt eng Liwwer-Pipeline, oder all Méi-Stufe-Prozess, e Incident-Liewenszyklus, eng Astellungs-Pipeline, als eng Kette vu Schlaangen amplaz als een onënnerscheeden Klack vun "Zäit". Déi gesamt Arrivée-Taux gëtt vun der éischter Stuf gesat, déi gesamt Ofschlossrate vun der leschter Stuf, an d'Gesamtzuel vu Feeler a Skips vun der Pipeline ass d'Zomm vun all Stuf hirem eegenen. Dës Raumung seet Iech direkt, wéi eng Stuf Investitioun wäert ass: déi mat der schlëmmste Kombinatioun vun héijer Auslaaschtung an héijer Feeler- oder Skip-Taux, net déi, déi zoufälleg am einfachste ze instrumentéieren ass.

### Personal- a WIP-Limiten mat Hibléck op d'Auslaaschtung setzen, net nëmmen den Duerchsaz

Wann Dir entscheet, wéi vill Reviewer oder CI-Runner eng Equipe brauch, dimensionéiert d'Kapazitéit net exakt op déi duerchschnëttlech Arrivée-Taux. Eng Schlaang, déi am Duerchschnëtt mat 100% Auslaaschtung leeft, huet praktesch onendlech Waardezäit, well reell Arrivéeë onregelméisseg sinn, net perfekt glat. Plangt bewosst Spillraum an, an behandelt "eis Reviewer si bal ëmmer beschäftegt" als Warnzeeche fir kommend Waardezäiten, net als Beweis fir effizient Ressourceplanung.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Kee formelle Schlaangemodell, Personalplanung no Gefill | Séier unzefänken; keen neie Wortschatz fir d'Equipe | Ënnerschätzt konsequent, wéi d'Waardezäit no bei voller Kapazitéit explodéiert |
| Little säi Gesetz als Sanity-Check op bestoend Metriken | Bëlleg, brauch keng nei Tooling, fänkt schlecht Definitiounen séier | Kontrolléiert nëmmen Konsistenz, diagnostizéiert net eleng d'Ursaach |
| Voll Schlaange-Simulatioun (Arrivée-Verdeelungen, méi Server) | Genaust Viraussoe vum Waardezäitverhalen ënner Laascht | Brauch reell statistesch Fäegkeet an Ënnerhalt, dee déi meescht Equipë net erhale |
| Auslaaschtungsverfollegung bei gedeelte Ressourcen ouni déif Modelléierung | Einfach, handlungsfäeg, fänkt déi eenzeg gréisste Ursaach vu rennende Waardezäiten | Seet näischt doriwwer, firwat d'Auslaaschtung héich ass oder wat een tëscht der zougrondeliggender Ursaach maache soll |

D'zentral Spannung ass **Rigueur versus Adoptioun**. Eng voll Schlaange-Simulatioun gëtt déi genaust Äntwert, mä bal keng Engineering-Equipe baut a ënnerhält eng, an e Modell, dem keen vertraut oder dat keen aktualiséiert, ass méi schlecht wéi kee Modell. Little säi Gesetz a Basis-Auslaaschtungsverfollegung ginn e bëssen Präzisioun op, verlaangen awer keng spezialiséiert statistesch Fäegkeet a passen direkt an d'Metriken, déi eng Equipe scho fir d'Themen 2.4 bis 2.6 sammelt. Standardiséiert op dës bëlleg, adoptéierbar Kontrollen, a reservéiert déi voll Simulatioun fir dee rare Fall, wou eng eenzeg gedeelt Ressource, eng grouss CI-Flott, e spezialiséierte Review-Pool, deier genuch ass, fir d'Investitioun ze justifizéieren.

## Froen fir mat Ärem Team ze diskutéieren

1. **Erfëllen eise gemoossene Work in Process, Arrivée-Taux a Cycle Time tatsächlech Little säi Gesetz, a wann net, firwat net?** Dat ass dee eenzege schnellste Diagnostik, deen et fir eng schlecht Metrikdefinitioun gëtt. Gitt déi tatsächlech Zuelen zesumme duerch, a wann d'Gläichung net ongeféier hält, verfollegt d'Mësspaarung bis zu enger spezifescher Definitiounsinkonsistenz, amplaz de Check ofzewisen.

2. **Wéi eng gedeelt Ressourcen an eiser Liwwer-Pipeline lafe no bei voller Auslaaschtung, a kennen mir hir Auslaaschtungszuel tatsächlech?** Déi meescht Equipë kënnen eng Ressource nennen, déi "sech ëmmer beschäftegt unfillt", awer hunn hir Auslaaschtung ni direkt gemooss. Identifizéiert déi zwou oder dräi meescht beschränkt gedeelt Ressourcen a kritt eng reell Zuel fir all eng.

3. **Vermëschen mir Erfolleg, Feeler a Skip an eng Throughput-Zuel, a wat géife mir gesinn, wa mir se auserneen huelen?** Eng eenzeg "ofgeschloss Items"-Zuel ka klammen, och wann d'Qualitéit fällt oder Aarbecht roueg opginn gëtt. Berechent den Throughput vun enger rezenter Period als dräi separat Zuelen nei, a diskutéiert, wat d'Opdeelung verréit, wat déi gemëschte Zuel verstoppt hat.

4. **Wou an eiser Pipeline ass de wierkleche Flaschenhals, déi lues Stuf, déi den Tempo fir alles hannendrun setzt?** Equipë investéieren dacks an d'Beschleunegung vun der Stuf, déi am einfachste ze verbesseren ass, amplaz an déi, déi tatsächlech den Gesamt-Duerchsaz beschränkt. Identifizéiert d'Stuf mat der schlëmmster Kombinatioun vun héijer Auslaaschtung an héijer Feeler- oder Skip-Taux.

5. **Wa mir Kapazitéit bei eiser am meeschte beschränkter gedeelter Ressource derbäisetzen, géif d'Waardezäit tatsächlech besser ginn, oder géif d'Nofro einfach wuessen, fir se ze fëllen?** Dës Fro trennt e wierkleche Kapazitéitsdefizit vun engem Nofroproblem, an d'Äntwert ännert, ob déi richteg Léisung méi Personal, e WIP-Limit oder eng Ännerung dovun ass, wéi Aarbecht prioritéiert gëtt, ier se an d'Schlaang kënnt.

6. **Hu mir jee neu definéiert, wat als "am Gaang" oder "ukomm" zielt, op eng Aart, déi en Dashboard besser ausgesinn huet gelooss, ouni ze änneren, wat tatsächlech mat der Aarbecht geschitt ass?** Dat ass et wäert, éierlech a spezifesch gefrot ze ginn, mat reelle Beispiller aus dem leschte Joer, amplaz et als hypothetesch Suerg ze behandelen.

## Sekteure-Perspektiv

**Startup.** Mat enger Handvoll Ingenieuren sinn déi meescht Schlaangen kuerz genuch, datt formell Schlaange-Analys Iwwerdreiwung ass. Déi nëtzlech Gewunnecht ass méi kleng: bemierken, wann eng Persoun, dacks dee seniorsten Ingenieur, zu enger de facto gedeelter Ressource gi gouf, op déi alles anert waart, a dat als Auslaaschtungsproblem behandelen, deen et wäert ass ze nennen, och ouni e formelle Modell dohannert.

**Kleng Entreprise.** E klenge Geschäftsteam brauch selten eppes Raffinéierters wéi d'Verfollegung vun der Auslaaschtung bei senger enger oder zwou wierklech gedeelter Ressourcen, dacks e eenzege Reviewer oder eng eenzeg Deploy-Pipeline, an d'Observatioun vum Punkt, wou "normalerweis verfügbar" roueg zu "normalerweis de Flaschenhals" gëtt. Eng Tabell geet duer; dedizéiert Tooling ass op dëser Skala net néideg.

**Grouss Entreprise.** Gedeelt Ressourcen multiplizéiere sech séier op Entreprisenskala: eng zentral Plattformequipe, e gedeelte Sécherheets-Review-Board, eng gedeelt CI-Flott, déi Dosende vu Produktequipen déngt. Dat si genee d'Ressourcen, wou d'Auslaaschtungsverfollegung hiren Ënnerhalt verdéngt, well eng eenzeg iwwerlaascht gedeelt Ressource roueg d'Liwwerzäit fir all Equipe verschlechtere kann, déi dovun ofhänkt, an keng eenzel Equipe hir eege Metriken eng Ursaach verréit, déi ausserhalb vun hirer eegener Pipeline läit.

**Ëffentlech Verwaltung.** Multi-Agentur- a Multi-Fournisseur-Liwwerprogrammer leeden d'Aarbecht dacks duerch gedeelte Guttheeschungsgremien, gedeelt Sécherheetsakkreditéierungsprozesser a gedeelt Testëmfeld, déi keng eenzel Equipe kontrolléiert oder eleng ännere kann. Schlaange-Analys vun dëse gedeelte Paarten, Arrivée-Taux, Kapazitéit, Auslaaschtung, ass dacks dee kloerste verfügbare Beweis fir e Business Case, fir Kapazitéit derbäizesetzen oder ze änneren, wéi Aarbecht gebatcht gëtt, ier se d'Paart erreecht.

## Beispiller

**Grouss Entreprise.** D'intern Plattformequipe vun engem Cloud-Infrastrukturanbieder huet bemierkt, datt d'Lead Time for Changes (Thema 2.10) bei all Produktequipe, déi vu senger gedeelter CI-Flott ofhänkt, no uewen gekrooch ass, och wann keng eenzel Equipe geännert huet, wéi se schafft. Eng Auslaaschtungsanalys huet d'Flott während de Kärstonne mat iwwer 90% beschäftegt fonnt, wäit iwwer dem Punkt, wou d'Warteschlaangentheorie viraussot, datt d'Waardezäit staark amplaz graduell wiisst. D'Plattformequipe huet CI-Kapazitéit derbäigesat an eng Fair-Share-Scheduling-Politik agefouert, sou datt keng eenzel Equipe hir Aktivitéitsspëtzt d'Schlaang monopoliséiere konnt. D'mediant CI-Waardezäit ass bannent engem Mount ëm méi wéi d'Halschent gefall, e Beweis, datt de Flaschenhals de ganze Wee eng gedeelt, onsichtbar Schlaang war.

**Ëffentlech Verwaltung.** D'Digital-Service-Equipe vun enger nationaler Genehmegungsagence huet d'Veraarbechtung vun Ufroe zwee Joer laang als eenzeg "zougemaach Fäll pro Woch"-Throughput-Zuel verfollegt, an d'Zuel huet stabil ausgesinn. Eng méi genau Analys, déi dës Zuel a guttgeheescht, ofgeleent a vun Ufroer no laange Verspéidunge verlooss Fäll opgedeelt huet, huet festgestallt, datt d'Verlooss-Taux sech iwwer déiselwecht Period bal verdräifacht hat, während d'Guttheeschungen flaach bliwwen. Little säi Gesetz, op d'Schlaang vun de Sachbearbechter ugewannt, huet gewisen, datt Work in Process wäit méi gewuess war, wéi d'angeblech duerchschnëttlech Veraarbechtungszäit vun der Equipe implizéiert huet, wat bedeit, datt Fäll roueg an engem Zoustand opgehäuft goufen, deen net als "waardend" gezielt gouf. D'Agence huet hir Fall-Verfollegungsdefinitiounen restrukturéiert, fir all oppene Fall éierlech ze zielen, a Sachbearbechter-Kapazitéit derbäigesat, dimensionéiert, fir d'Auslaaschtung ënner 85% ze halen, elo als stänndegt operationellt Zil niewent der Throughput-Zuel verfollegt.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Uwendung vu Basis-Schlaange-Analys ass, datt se "d'Pipeline fillt sech lues un" an eng spezifesch, verdeedegbar Entscheedung ëmwandelt, Spillraum bei dëser gedeelter Ressource derbäisetzen, dës gemëscht Metrik a hir reell Komponenten opdeelen, amplaz e vaagen Opruff, "méi séier ze schaffen", deen déi tatsächlech Ursaach verpasst. D'Cloud-Infrastruktur-Beispill hei driwwer, hallef sou laang Waardezäit duerch eng Kapazitéits- a Scheduling-Fix amplaz duerch iergendeng Ännerung vum Verhalen vun eenzelen Equipën, ass dat Muster, dat dës Analys zouverlässeg produzéiert: d'Léisung ass bal ëmmer bëlleger, wéi all Downstream-Equipe ze froen, sech ronderëm e Flaschenhals ze beweegen, deen se net gesinn.

D'Gesamtbesëtzkäschte (TCO) vun der Adoptioun si wierklech niddreg. Little säi Gesetz an d'Auslaaschtungsverfollegung brauche keng nei Tooling iwwer dat eraus, wat d'Themen 2.4 bis 2.6 Iech scho froen ze sammelen: Arrivée-Taux, Work in Process a Cycle Time. D'Investitioun ass meeschtens analytesch Disziplin, d'Zuelen géigeneneen ze kontrolléieren a periodesch d'Auslaaschtung vu gedeelte Ressourcen ze iwwerpréiwen, ier se déi nächst onerklärt Lead-Time-Regressioun vun der Organisatioun ginn.

## Anti-Musteren a Falen

- **D'Kapazitéit vun enger gedeelter Ressource genee op hir duerchschnëttlech Arrivée-Taux dimensionéieren:** garantéiert héich Auslaaschtung a rennend Waardezäiten, soubal d'Nofro souguer kuerz ongläich ass.
- **Nëmmen déi mëttler Waardezäit rapportéieren, ni e Perzentil:** verstoppt de laange Schwanz, dee fir déi Leit am wichtegsten ass, déi dran waarden.
- **Erfolleg, Feeler a Skip an eng Throughput-Zuel vermëschen:** de Manipulatiounsvektor am Häerz vun dësem Thema. Eng Equipe ënner Drock kann den Throughput gesond ausgesinn loossen, andeems se roueg d'Skip-Taux klammen léisst, opginn Tickets, roueg gefall Ufroen, Aarbecht, déi ni als Feeler gezielt gëtt. De Guardrail ass, Arrivée-, Erfolleg-, Feeler- a Skip-Taux als véier separat, siichtbar Zuelen ze verfollegen, déiselwecht Disziplin, déi Thema 1.2 bei all Metrik an dësem Buch verlaangt, sou datt eng klammend Skip-Taux sech net hannert engem flaachen Throughput-Chart verstoppe kann.
- **"Eis Leit sinn ëmmer beschäftegt" als Kompliment behandelen:** et ass e Symptom vun héijer Auslaaschtung, der Haaptursaach vu laangen, onberechenbare Waardezäiten.
- **"Am Gaang" nei definéieren, fir Work in Process roueg ze schrumpelen:** réckelt Aarbecht an en net gezielten Zoustand, "blockéiert", "gestoppt", ouni ze änneren, wéi laang et dauert, se fäerdeg ze maachen, a brécht de Little-säi-Gesetz-Check, dee et soss gefaangen hätt.
- **Unhuelen, e Schlaangemodell brauch keen Ënnerhalt, wann et eemol gebaut ass:** Arrivée-Muster a Kapazitéit änneren sech dauernd, an e verallt Modell produzéiert selbstséier falsch Virhersoen.

## Reifegradmodell

- **Niveau 1, Ufank:** Keng Schlaang gëtt explizit gemooss; Waardezäit gëtt anekdotesch als "d'Saache fillen sech lues un" diskutéiert.
- **Niveau 2, Entwécklung:** Arrivée-Taux, Work in Process a Cycle Time ginn fir mindestens eng Pipeline verfollegt, awer ni géint Little säi Gesetz oder géint d'Auslaaschtung vu gedeelte Ressourcen kontrolléiert.
- **Niveau 3, Standardiséierung:** Little säi Gesetz ass e Routine-Konsistenz-Check iwwer Liwwer-Pipelinen, an d'Auslaaschtung gëtt explizit fir déi bedeitendst gedeelt Ressourcen verfollegt.
- **Niveau 4, Management:** Erfolleg-, Feeler- a Skip-Taux ginn fir all bedeitend Schlaang separat verfollegt, a Kapazitéitsentscheedunge benotzen Auslaaschtungsziler, net nëmmen duerchschnëttlech Nofro.
- **Niveau 5, Orchestratioun:** D'Organisatioun modelléiert hir grouss Pipelinen als Schlaangen vu Schlaangen, identifizéiert wierklech Flaschenhäls systematesch, a kann op spezifesch Kapazitéits- oder Prozessännerunge weisen, déi wéinst der Schlaange-Analys gemaach goufen, mat moossbarer Waardezäit-Verbesserung als Beweis.

## Iddie fir d'Diskussioun

1. Wielt eng vun eise Liwwer-Pipelinen a kontrolléiert, ob hir Zuelen haut Little säi Gesetz erfëllen.
2. Nennt déi eenzeg gedeelt Ressource an eiser Organisatioun, vun där déi meescht Leit d'accord wieren, datt se "ëmmer beschäftegt" ass, a fënnt hir tatsächlech Auslaaschtungszuel.
3. Wéi géif eise Throughput-Chart ausgesinn, wa mir en fir dat leschte Quartal a Erfolleg-, Feeler- a Skip-Taxen opdeelen?
4. Wa mir dëst Joer Kapazitéit bei genee enger gedeelter Ressource derbäisetze mussen, bei wéi enger, a wéi ee Beweis géif et justifizéieren?

## Wichtegst Erkenntnisser

- **Little säi Gesetz**, Work in Process gläicht Arrivée-Taux mol Cycle Time, ass e Beweis, keng Heuristik, an et ass dee bëllegste verfügbare Check, ob Är Liwwermetriken intern konsistent sinn.
- **D'Waardezäit wiisst staark, net graduell, wann d'Auslaaschtung sech voller Kapazitéit nähert.** Behandelt "ëmmer beschäftegt" als Warnzeeche, net als Kompliment.
- Verfollegt **Arrivée-Taux, Erfollegstaux, Feelertaux a Skip-Taux** separat; si an eng eenzeg Throughput-Zuel ze vermëschen ass dem Thema säi zentrale Manipulatiounsvektor.
- Modelléiert eng Méi-Stufe-Pipeline als **Schlaang vu Schlaangen**, an investéiert an déi Stuf mat der schlëmmster Kombinatioun vun héijer Auslaaschtung an héijer Feeler- oder Skip-Taux, net déi, déi am einfachste ze verbesseren ass.
- Bevorzugt bëlleg, adoptéierbar Kontrollen, **Little säi Gesetz an Auslaaschtungsverfollegung**, virun enger voller Schlaange-Simulatioun, déi wéineg Equipë erhale wäerten.

## Referenzen a weiderféierend Lektür

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
