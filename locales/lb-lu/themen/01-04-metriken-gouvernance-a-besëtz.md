# 1.4 Metriken-Gouvernance a Besëtz

## Iwwerbléck a Motivatioun

Eng Metrik ouni Besëtzer ass e permanenten Sträit, deen nëmmen dorop waart, auszebriechen. Zwou Equipë berechnen "aktiv Benotzer" ënnerschiddlech a verbréngen e Meeting domat, d'Zuelen ofzestëmmen, amplaz den Trend ze managen; eng Dashboard-Tile, déi keen ënnerhält, gëtt roueg Méint laang verallt, ier et een bemierkt; eng Metrik, déi ursprénglech fir d'Diagnos vun enger Equipe gebaut gouf, gëtt vun enger anerer Equipe fir en Zweck ugeholl, fir deen hir ursprénglech Definitioun ni geduecht war. Näischt dovun ass e Moossproblem am statistesche Sënn. Et ass e Gouvernance-Problem, a mat där selwechter Disziplin ze léisen, déi Organisatiounen schonn op Code uwenden: explizit Besëtz, eng dokumentéiert [eenzeg Wourecht-Quell](https://en.wikipedia.org/wiki/Single_source_of_truth) (Source of Truth) an e Review-Prozess.

Gouvernance ass keng Bürokratie ëm hirer selwer. Si ass dat, wat e Metrikeprogramm de Kontakt mat der Organisatiounsskala iwwerliewe léisst. Eng eenzeg Equipe ka hir Metrikdefinitiounen am Kapp vun iergendengem halen an d'Dréft duerch deeglech Gespréicher korrigéieren. Eng Organisatioun mat Dosende vun Equipë, déi all Metriken produzéieren a konsuméieren, kann dat net. Ouni Gouvernance dréiwe Definitioune roueg of, Metriken vermehre sech, ouni datt se een ausmësch, an bis d'Direktioun bemierkt, datt zwee Rapporten sech widdersprieche, sinn d'Käschte fir se ofzestëmmen schonn dausendfach a verschwenden Meetingen a verluerent Vertrauen bezuelt ginn.

Fir Entreprisen an ëffentlech Verwaltunge dréit Gouvernance zousätzlecht Gewiicht, well Metriken ëmmer méi an Entscheedunge mat reelle Konsequenze flossen, Budgetsverdeelung, ëffentlech Leeschtungsberichterstattung, Fournisseursverträg, déi all eenzel Persoun iwwerliewen, déi den ursprénglechen Dashboard gebaut huet. Eng Metriken-Charta, déi de Personalwiessel iwwerlieft, déi all neit Equipemember liese kann a verstoe kann, ass dat, wat d'Zuele vun enger Organisatioun an fënnef Joer dat selwecht bedeite léisst wéi haut.

## Grondprinzipien

- **All Metrik huet genee een Besëtzer.** Gedeelte Besëtz ass kee Besëtz; wann jiddereen eng Definitioun besëtzt, ënnerhält se keen.
- **Eng Metrik huet eng Source of Truth.** Zwee Systemer, déi déiselwecht Metrik ënnerschiddlech berechnen, sinn e Gouvernance-Versoen, dat nëmmen dorop waart, un d'Uewerfläch ze kommen.
- **Gouvernance ass opgeschriwwen, kee stillt Wëssen.** Eng Metriken-Charta, déi nëmmen an iergendengem sengem Gediechtnes lieft, iwwerlieft säin Depart net.
- **Ofschafung ass esou wichteg wéi Adoptioun.** E gesond Metrikeprogramm mëscht esou bewosst aus, wéi et wiisst.
- **Gouvernance skaléiert mat der Konsequenz, net mat der Metrikezuel.** Eng Metrik, déi an en ëffentleche Rapport fléisst, brauch méi schwéier Gouvernance wéi eng, déi eng eenzeg Equipe benotzt, fir hire Sprint ze debuggen.

## Recommandatiounen

### Eng Metriken-Charta fir all Metrik-Set schreiwen, dee eng Equipegrenz iwwerschreit

Eng **Metriken-Charta** ass en kuerzt, liewegt Dokument, dat den Zweck vun engem Metrik-Set, seng expliziten Non-Goals (d'Ënnerscheedung diagnostesch-versus-evaluativ aus dem Thema 1.1 gehéiert heihin), de Besëtzer an d'Source of Truth vun all Metrik an e Review-Rhythmus festhält. Haalt se op enger Säit. D'Datei [metrik-charter-beispill.md](../beispiller/metrik-charter-beispill.md) am Begleet-Repository vun dësem Buch weist d'Form. Eng Charta dës Kuerzt gëtt gelies; eng Charta, déi zu engem Policy-Dokument ausufert, net.

### All Metrik e benannte Besëtzer zouweisen, keng Equipe

"D'Plattformequipe besëtzt dës Metrik" verdënnt d'Verantwortung, bis se keen wierklech ënnerhält. Nennt eng Persoun oder eng spezifesch, verantwortlech Roll. Dee Besëtzer ass dofir responsabel, datt d'Definitioun vun der Metrik korrekt bleift, hir Instrumentéierung gesond bleift, a fir d'Fro "firwat gesäit dës Zuel falsch aus" ze beäntweren, wa se onvermeidbar opkënnt. De Besëtz kann a soll rotéieren, wann d'Leit d'Roll wiesselen, mä d'Charta soll ëmmer e aktuelle Besëtzer nennen, ni d'Feld eidel loossen.

### Eng Source of Truth pro Metrik etabléieren a parallel Berechnung verbidden

Wann zwee Systemer déi selwecht nominell benannte Metrik ënnerschiddlech berechnen, zum Beispill wann déi eng Equipe mat "aktiven Benotzer" Aloggen zielt an déi aner API-Uriff, kascht de resultéierende Sträit vill méi u Ofstëmmungsmeetingen, wéi et kascht hätt, sech am Viraus op eng Source of Truth ze eenegen. Nennt dat autoritaart System fir all Metrik an der Charta, a behandelt all aner Berechnung vun där selwechter Metrik entweder als Bug, deen ze fixéieren ass, oder als anescht benannte Metrik, déi ëmbenannt muss ginn.

### E Ofschafungs-Review an de Gouvernance-Rhythmus anbauen

E Metrikeprogramm, dat nëmmen ëmmer Metriken derbäisetzt, akkumuléiert Dashboard-Wucherung, op déi keen handele kann (Thema 1.1). Freet bei all Gouvernance-Review, nieft neie Metriken, wéi eng bestoend an de leschten zwee Zyklen keng Entscheedung informéiert hunn a Kandidate fir d'Ofschafung sinn. Ofschafung ass kee Versoen; et ass déiselwecht Disziplin, déi eng gesond Codebasis op doudege Code uwennt.

### D'Gouvernance-Rigueur un d'Konsequenz upassen, net un de Volumen

Net all Metrik brauch dee selwechte Prozess. Eng Metrik, déi eng eenzeg Equipe erfënnt, fir hire Sprint ze debuggen, brauch bal keng Gouvernance iwwer dat hannaus, datt d'Equipe weess, wat se bedeit. Eng Metrik, déi an e Scorecard vun der Direktioun, e ëffentleche Leeschtungsrapport oder d'Verdéngscht vun enger Persoun fléisst, brauch eng dokumentéiert Definitioun, e benannte Besëtzer, eng Audit-Spuer a Guttheeschung, ier se live geet. Passt d'Gewiicht vun Ärem Prozess un d'Konsequenz un, wann d'Metrik falsch ass, net un d'Zuel vun de Metriken, déi et gëtt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Keng formell Gouvernance | Séier, geréngen Opwand fir kleng Equipen | Definitioune dréiwe of; Besëtz verdënnt sech; Dashboards wuchere ongebremst |
| Liicht Charta pro Metrik-Set | Bëlleg, liesbar, skaléiert mat der Organisatioun | Brauch Disziplin, fir aktuell ze bleiwen; kann ënner Zäitdrock iwwersprong ginn |
| Schwéiere zentrale Metriken-Gouvernance-Board | Staark Konsistenz, staark Audit-Spuer | Lues beim Guttheeschen vun neie Metriken; kann e Flaschenhals ginn, dee Equipë ëmgoen |
| Gouvernance un d'Konsequenz ugepasst | Passt den Opwand un dat reellt Risiko un | Brauch Uerteel, fir d'Konsequenz richteg ze klasséieren; kann duerch Ënnerschätzung vun den Asätz manipuléiert ginn |

D'zentral Spannung ass **Konsistenz versus Geschwindegkeet**. Schwéier zentral Gouvernance produzéiert vertrauenswierdeg, konsistent Metriken, mä bremst eng Equipe genee dann, wann se séier eppes instrumentéiere wëll, fir eng dréngend Fro ze beäntweren. Léist d'Spannung, andeems Dir d'Gouvernance-Gewiicht un d'Konsequenz upasst: loosst Equipë fräi fir hir eege diagnostesch Notzung instrumentéieren, a verlaangt déi voll Charta-, Besëtz- a Guttheeschungs-Disziplin eréischt, wann eng Metrik eng Equipegrenz iwwerschreit oder an eng evaluativ oder ëffentlech Notzung fléisst.

## Froen fir mat Ärem Team ze diskutéieren

1. **Huet all Metrik, déi eng Equipegrenz iwwerschreit, e benannte Besëtzer, a géif dee Besëtzer sech als verantwortlech erkennen, wann een haut freet?** "D'Plattformequipe besëtzt se" ass keng Äntwert; eng spezifesch Persoun oder Roll ass et. Auditéiert Är equipeiwwergräifend Metriken a kontrolléiert, ob de benannte Besëtzer, wann et iwwerhaapt een gëtt, wierklech weess, datt hien dës Verantwortung hält.

2. **Wou berechnen mir aktuell déiselwecht nominell benannte Metrik op zwou verschidde Weeër, a wéi vill Zäit hu mir domat verbruecht, de Sträit ofzestëmmen?** Dat ass ee vun den deiersten an heefegsten Gouvernance-Versoen a grousse Organisatiounen, a komplett verhënnerbar mat enger dokumentéierter eenzeger Source of Truth. Bréngt e reellt Beispill mat, wann Dir eent hutt, a verfollegt seng Käschten.

3. **Wéini hu mir zuletzt eng Metrik ofgeschaaft, a wat huet déi Entscheedung ausgeléist?** Eng Organisatioun, déi nëmmen beschreiwe kann, wéi se Metriken derbäisetzt, ni, wéi se se ewechhëlt, akkumuléiert Dashboard-Scholden. Wann Dir Iech un keng Ofschafung erënnert, ass déi Ofwiesselung selwer d'Äntwert op dës Fro.

4. **Ass eise Gouvernance-Prozess proportional zur Konsequenz, oder geet all Metrik duerch déiselwecht Gewiicht vun der Review, egal wéi vill op dem Spill steet?** Iwwerschwéier Gouvernance bei enger Equipemetrik mat geréngem Asaz bremst d'Aarbecht ouni Sécherheetsgewënn; iwwerliichte Gouvernance bei enger Metrik, déi an en ëffentleche Rapport oder eng Verdéngschtentscheedung fléisst, ass e reellt Risiko. Kartéiert Är aktuell Metriken no Konsequenz a kontrolléiert d'Gewiicht vum Prozess éierlech dergéint.

5. **Wat geschitt mam Besëtz vun enger Metrik, wann d'Persoun, déi se gebaut huet, d'Roll wiesselt oder geet?** Eng Metriken-Charta, déi nëmmen am Kapp vun enger Persoun existéiert, verschwënnt mat hir. Testet dat, andeems Dir eng Metrik erausgräift a fraagt, ob en neien Employé aus der schrëftlecher Dokumentatioun eleng hir Definitioun, Source of Truth an Zweck verstoe kéint.

6. **Wéi géife mir wëssen, wann eng Metrikdefinitioun sech roueg geännert hätt?** Eng Ännerung, wéi eng Zuel berechent gëtt, ouni Ännerung vu sengem Numm oder eng Notiz a senger Geschicht, ass bal onsichtbar, bis een al a nei Donnéeën vergläicht an eng Diskontinuitéit fënnt, déi hie net erklären kann. Diskutéiert, ob Är Metriken haut iergendeng Form vu Changelog droen.

## Sekteure-Perspektiv

**Startup.** Formell Gouvernance ass normalerweis Iwwerdreiwung fir eng Fënnefpersounen-Equipe, wou jiddereen schonn weess, wat all Zuel bedeit. Déi eng Disziplin, déi et sech trotzdem wäert ass, fréi unzehuelen, ass, e eenzege Besëtzer pro Metrik schrëftlech ze nennen, well et bal näischt kascht a Verwirrung verhënnert, wann déi éischt Astellunge kommen a ufänken ze froen, wat eng Zuel bedeit.

**Kleng Entreprise.** Gouvernance heescht hei meeschtens, een Tool als Source of Truth fir all Metrik ze wielen a bei him ze bleiwen, amplaz Tabellen an dem agebaute Dashboard vun enger Plattform roueg auserneen ze loossen. Schreift d'Charta als een eenzegt gedeelt Dokument, och en informellen, sou datt en neien Employé erausfanne kann, wat eng Zuel bedeit, ouni erëmzefroen.

**Grouss Entreprise.** Hei verdéngt Gouvernance hiren Ënnerhalt. Standardiséiert Definitioune iwwer Geschäftsunitéiten hannen, verlaangt eng Charta fir alles, wat an e Scorecard vun der Direktioun fléisst, a baut d'Ofschafungs-Review an e widderhuelenden Gouvernance-Rhythmus an, well Dashboard-Wucherung op dëser Skala séier deier gëtt, souwuel u Ënnerhaltskäschten wéi un Glafwierdegkeetsverloscht, wann zwou Divisioune widderspréchlech Zuele fir dat selwecht berichten.

**Ëffentlech Verwaltung.** Gouvernance huet hei dacks eng rechtlech oder Audit-Dimensioun: publizéiert Leeschtungsmoossname mussen eventuell gesetzlech Berichtsufuerderungen erfëllen, an eng Definitiounsännerung ka reell politesch Konsequenze hunn. Dokumentéiert d'Methodologie ëffentlech, friert Definitioune iwwer d'Berichtsperioden an, ausser eng Ännerung ass selwer ëffentlech begrënnt, a behandelt en onofhängegen Audit vun der Metrikdefinitioun, net nëmmen hirem aktuelle Wäert, als stänneg Gouvernance-Praxis.

## Beispiller

**Grouss Entreprise.** E multinationale Softwarekonzern huet während enger Integratioun no enger Acquisitioun entdeckt, datt seng zwou gréisst Geschäftsunitéiten "Deployment-Frequenz" ënnerschiddlech definéiert haten: déi eng huet all Push an eng Staging-Ëmfeld gezielt, déi aner just Produktiounsreleasen. D'Direktioun hat méi wéi e Joer d'Liwwerleeschtung vun deenen zwou Unitéiten mat Zuelen vergläicht, déi tatsächlech net vergläichbar waren. D'Léisung war e konzernwäite Metriken-Gouvernance-Board, dee een eenzege Glossar vu Metrikdefinitioune publizéiert huet (gespigelt am Thema 9.2 vun dësem Buch), all Equipe verflicht huet, d'Konformitéit ze zertifizéieren, an déi mëssverständlech lokal Definitiounen bannent engem Quartal ofgeschaaft huet.

**Ëffentlech Verwaltung.** E nationalt Statistikamt, zoustänneg fir de Dashboard vun der Leeschtung vun digitalen Déngschter ze publizéieren, huet festgestallt, datt eng Ännerung, wéi "bannent dem SLA geléist" berechent gouf, roueg vun enger Engineering-Equipe gemaach, déi gemengt huet, e Bug ze fixéieren, eng Haaptkonformitéitszuel ëm e puer Prozentpunkten verréckelt huet, ouni ëffentlech Dokumentatioun vun der Ännerung. D'Amt huet e formelle Change-Control-Prozess fir all Metrikdefinitioun agefouert, déi an en ëffentleche Rapport fléisst: proposéiert Ännerunge brauchen eng dokumentéiert Begrënnung, e Virhier-Nohier-Verglach, dee niewent der Ännerung publizéiert gëtt, a Guttheeschung vun engem benannte verantwortleche Beamten, wat d'Lück zougemaach huet, déi déi fréier Ännerung onbemierkt duerchgoe gelooss hat.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Gouvernance si vermidden Ofstëmmungskäschten. All Stonn, déi an engem Meeting verbruecht gëtt, wou zwou Equipë streiden, wiem seng Zuel richteg ass, ass eng Stonn, déi disziplinéiert Gouvernance, eng eenzeg Source of Truth, e benannte Besëtzer, komplett verhënnert hätt. Op Entreprisenskala kumuléiert dës Käschte sech iwwer Dosende vun Equipën a ka e wierklech bedeitenden Deel vun der Opmierksamkeet vun der Direktioun op e Problem verbrauchen, dat eng Eeseiteg-Charta pro Metrik-Set vermidde hätt.

D'Gesamtbesëtzkäschte (TCO) vun enger liichter Gouvernance-Praxis, eng Charta, e benannte Besëtzer, eng periodesch Review, sinn bescheiden a meeschtens um Ufank. D'Alternativ, e Joer an eng grouss Initiativ ze entdecken, datt d'Zuelen, deenen d'Direktioun vertraut huet, ni wierklech vergläichbar waren, kascht dramatesch méi, souwuel u verschwendter Analys wéi am Schued fir d'Glafwierdegkeet, de ëffentleche oder internen Dossier nodréiglech ze korrigéieren.

## Anti-Musteren a Falen

- **Equipebesëtz amplaz Besëtz duerch eng benannte Persoun:** verdënnt d'Verantwortlechkeet, bis keen d'Definitioun wierklech ënnerhält.
- **Parallel Berechnung vun der selwechter nominell Metrik:** garantéiert eventuell Sträit an deier Ofstëmmung.
- **Eng Charta, déi nëmmen am Kapp vun iergendengem existéiert:** verschwënnt de Moment, wou dës Persoun d'Roll wiesselt.
- **E Metrikeprogramm, dat nëmmen derbäisetzt, ni ofschaaft:** produzéiert Dashboard-Wucherung, op déi keen handele kann.
- **Eenheetlecht Gouvernance-Gewiicht ouni Réckssiicht op d'Konsequenz:** bremst Aarbecht mat geréngem Asaz an schützt ëffentlech oder verdéngschtgebonne Metriken mat héijem Asaz ze wéineg.
- **Roueg Definitiounsännerungen:** d'Bedeitung vun enger Metrik verréckelt sech ouni Changelog, a historesch Verglécher ginn roueg ongülteg.

## Reifegradmodell

- **Niveau 1, Ufank:** Metriken hu keng formell Besëtzer; Definitioune liewen am individuellen Gediechtnes a driwen roueg tëscht Equipë of.
- **Niveau 2, Entwécklung:** E puer Equipë schreiwen informell Dokumentatioun fir hir eege Metriken, mä et gëtt kee gedeelte Charta-Format a keng equipeiwwergräifend Konsistenz.
- **Niveau 3, Standardiséierung:** All Metrik, déi eng Equipegrenz iwwerschreit, huet eng dokumentéiert Charta, e benannte Besëtzer an eng eenzeg ofgemaach Source of Truth, organisatiounswäit duerchgesat.
- **Niveau 4, Management:** E widderhuelenden Gouvernance-Rhythmus iwwerpréift Metriken op weider Relevanz, schaaft déi of, déi hiren Ënnerhalt net méi verdéngen, a verfollegt Definitiounsännerungen mat enger siichtbarer Geschicht.
- **Niveau 5, Orchestratioun:** Gouvernance ass proportional zur Konsequenz, wou méiglech automatiséiert (e Metriken-Katalog, deen undokumentéiert oder besëtzerlos Metriken markéiert), an d'Organisatioun kann op Ufro déi voll Hierkonft vun all publizéierter Zuel beweisen.

## Iddie fir d'Diskussioun

1. Kéint en neien Employé aus der Dokumentatioun eleng erausfannen, wat eis dräi wichtegst Metriken wierklech bedeiten?
2. Wéi eng vun eise Metriken berechnen zwee ënnerschiddlech Systemer aktuell ënnerschiddlech?
3. Wéini hu mir zuletzt eng Metrik ofgeschaaft, a wéi hu mir et entscheet?
4. Ass eise Gouvernance-Prozess méi schwéier, wou d'Konsequenz am héchsten ass, oder ass hien eenheetlech?
5. Wien besëtzt déi eenzeg folgereechst ëffentlech Metrik vun eiser Organisatioun, mam Numm?

## Wichtegst Erkenntnisser

- All Metrik brauch **ee benannte Besëtzer**, keng Equipe, an **eng Source of Truth**, keng parallel Berechnung.
- Schreift eng kuerz, lieweg **Metriken-Charta** fir all Metrik-Set, dee eng Equipegrenz iwwerschreit, mat Zweck, Non-Goals, Besëtz a Review-Rhythmus.
- **Ofschafung** ass eng esou wichteg Gouvernance-Disziplin wéi Adoptioun; mëscht bewosst aus.
- Passt d'Gouvernance-Rigueur un d'**Konsequenz** un, net un d'Metrikezuel: méi schwéiere Prozess fir ëffentlech, evaluativ oder verdéngschtgebonne Metriken.
- Eng Metrikdefinitioun ka roueg ofdreiwen; verfollegt Ännerungen mat enger siichtbarer Geschicht, sou datt d'Vertrauen an eng Zuel de Personalwiessel iwwerlieft.

## Referenzen a weiderféierend Lektür

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data Governance Program*, vum John Ladley (Gouvernance-Strukturen, déi fir Metrikeprogrammer gëlle).
- *Measuring and Managing Performance in Organizations*, vum Robert D. Austin (organisatoresch Dysfunktioun ronderëm Metrikebesëtz an -notzung).
- *Key Performance Indicators*, vum David Parmenter (Metrikebesëtz, Definitiounsdisziplin a Review-Rhythmus).
- U.S. Government Accountability Office (GAO) Leetfaden zur Leeschtungsmoossung an zum GPRA Modernization Act: Metriken-Gouvernance a Change-Control am ëffentleche Sekteur.
