# 7.4 Resultat-Telemetrie als neie Nordstär

## Iwwerbléck a Motivatioun

Dëst Thema schléisst den Deel 7 of, an schléisst, an engem reelle Sënn, d'Argument of, dat dëst ganzt Buch zënter dem Thema 1.3 opgebaut huet, mat enger eenzeger, direkter Behaaptung: wann generativ KI rauen Output bëlleg mécht, hält **Resultat-[Telemetrie](https://en.wikipedia.org/wiki/Telemetry)**, kontinuéierlech, instrumentéiert Moossung vu wierklechen Resultater amplaz vun Aktivitéit oder Output, op, eng gutt Praxis ënner e puer ze sinn, a gëtt dat organiséierend Prinzip, ronderëm dat e Metrikprogramm opgebaut ginn muss. Dat ass keng nei Iddi, déi hei fir d'éischt agefouert gëtt. Et ass d'Iddi, déi Thema 1.3 am Ufanksdeel vun dësem Buch agefouert huet, elo als noutwendeg, amplaz just preferabel, Äntwert op eng Technologieverréckelung presentéiert, déi all Alternativ geféierlecher gemaach huet, wéi se virdru war.

D'Logik ass direkt. Virun der generativer KI war Output-Volumen en onperfekten, awer net wäertlose Proxy fir Effort a, lues, fir Wäert; eng Equipe, déi méi Features geliwwert huet, hat op d'mannst méi Aarbecht gemaach, och wann dës Aarbecht net ëmmer déi richteg Aarbecht war. Generativ KI trennt souguer dës lues Verbindung: Output-Volumen weist net méi zouverlässeg Effort un, well en Tool en bannent Sekonne generéiere kann, a et weist sécher keen Wäert un, well Thema 7.3 gewisen huet, datt opgeblosen Output mat degradéierender Qualitéit koexistéiere kann. D'Metriken, déi dës Verréckelung intakt iwwerliewen, sinn genau déi, op déi dëst Buch vun sengen Ufankstheme un opgebaut huet: Entkomm-Defekter-Rate (Thema 5.1), Feature-Adoptioun (Thema 5.2), Client- a Geschäftsresultater (Thema 5.3), Zouverlässegkeet (Deel 6) an Entwéckler-Wuelbefannen (Deel 3). Kee vun dësen hänkt dovun of, wéi de zougrondeliggende Code produzéiert gouf; si all moossen, wat tatsächlech als Resultat dovun geschitt ass.

Fir grouss Equipë huet dem Thema säin Argument direkt, praktesch Konsequenze dofir, wéi e Metrikprogramm ab elo opgebaut an nei opgebaut soll ginn. Entreprisen, déi hir Engineering-Dashboards am Liicht vun der KI-Adoptioun nei designen, sollten d'Investitioun spezifesch Richtung der Resultat-Telemetrie-Infrastruktur gewiichten, déi dëst Thema beschreift; ëffentlech Organisatiounen, déi souwuel KI-Tooling wéi och déi méi breet Technologieprogrammer evaluéieren, an déi dëst agebett ass, sollten allen zwee un deemselwechte Resultat-Telemetrie-Standard halen, deen dëst Thema als Baseline fir all glafwierdeg, zukunftssécher Evaluatioun recommandéiert.

## Grondprinzipien

- **Resultat-Telemetrie gëtt noutwendeg, net nëmmen preferabel, soubal Output bëlleg ass.** Dat ass dem Thema 1.3 säi gréngend Prinzip, elo dringend amplaz aspirativ.
- **D'Metriken, déi dës Verréckelung iwwerliewen, sinn déi, op déi dëst Buch duerchgängeg opbaut:** entkomm Defekter, Adoptioun, Geschäftsresultater, Zouverlässegkeet a Wuelbefannen.
- **E Metrikprogramm, dat haaptsächlech ronderëm Outputmetriken opgebaut ass, ass elo eng Haftung, net nëmmen eng suboptimal Wiel.** Outputmetriken kënne bëlleg a séier a Skala opgeblosen ginn.
- **Resultat-Telemetrie brauch reell Investitioun,** Instrumentéierung, Gedold fir e méi lues Signal an organisatoresch Disziplin, fir dem Zuch Richtung méi séier, méi bëllegen, awer elo onzouverléissege Outputmetriken ze widderstoen.
- **Dëst Prinzip iwwerlieft all spezifescht KI-Tool oder all Verkeefer.** Et ass eng dauerhaft Äntwert op eng dauerhaft Verréckelung vun deem, wat Output bedeit, keng temporär Upassung un en eriwwerginnende Trend.

## Recommandatiounen

### Äert Metriken-Investitiounsverhältnes auditéieren: Resultat-Telemetrie versus Output-Verfollegung

Berechent grob, wéi e Undeel vun Ärer aktueller Metrik-Infrastruktur, Instrumentéierungsopwand, Dashboard-Plaz, Review-Meeting-Zäit, an Resultatmetriken (Deel 5, Deel 6, Entwéckler-Wuelbefannen aus dem Deel 3) geet, versus Output- an Aktivitéitsmetriken (Deployment-Zuel, Commit-Volumen, Pull-Request-Duerchsatz). Wann Output-Verfollegung dominéiert, ass dëst Verhältnes selwer elo eng Haftung am Liicht vum Thema säin Argument, an et nei ze balanséieren ass déi eenzeg Ännerung mam gréisste Hiewel, déi dëst Thema recommandéiert.

### Bewosst an d'Resultat-Telemetrie-Infrastruktur investéieren, als Engineering-Investitioun éischte Rangs

Resultatmoossung, Feature-Adoptiounsverfollegung, Korrelatioun mat Geschäftsresultater (Thema 5.3), Zouverlässegkeetsinstrumentéierung (Deel 6), brauch reell, lafend Engineering-Investitioun, déi vill Organisatiounen historesch ënner-resourcéiert hunn am Verglach zu de vergläichsweis bëllegen an einfachen Outputmetriken, déi vill Dashboards haut dominéieren. Behandelt dës Infrastrukturinvestitioun mat där selwechter Eescht, déi dëst Buch op all aner bedeitend Engineering-Fäegkeet applizéiert, net als Sekundärsuerg hannert der KI-Tooling-Investitioun selwer.

### Akzeptéieren a kommunizéieren, datt Resultat-Telemetrie méi lues ass, a Gedold dofir an d'Erwaardunge vun Ärer Organisatioun anbauen

Resultatmetriken si, bal vu Natur aus, méi spéit an méi lautstark wéi Outputmetriken (dem Thema 1.3 seng Ënnerscheedung tëscht Leading a Lagging, dem Thema 1.6 seng statistesch Virsiicht). Eng Organisatioun, déi un dat séier, befriddegend Feedback gewinnt ass, eng Output-Zuel klammen ze gesinn, muss wierklech Gedold fir dat méi lues, méi éierlecht Signal opbauen, dat Resultat-Telemetrie liwwert, an d'Leadership muss dës Gedold aktiv kommunizéieren a virliewen, amplaz reflexiv no der méi séierer, elo onzouverléisseger Alternativ ze gräifen, ënner Drock, séier Resultater ze weisen.

### Dës Verréckelung als Geleeënheet notzen, wierklech ofgeschaaft Outputmetriken ze pensionéieren, net nëmmen Resultatmetriken niewendrun derbäizesetzen

Am Anschloss un dem Thema 1.1 senger Disziplin, Metriken ze pensionéieren, déi hire Plaz net méi verdéngen, notzt dëse Moment als bewosst Geleeënheet, Output- an Aktivitéitsmetriken ze entfernen, déi dës Verréckelung spezifesch entwäert huet, amplaz einfach Resultatmetriken uewen op en onverännert bestehend Dashboard drop ze setzen. E Dashboard, dat all aal Outputmetrik behält, wärend et nei Resultatmetriken drunhaft, gëtt opgeblosen amplaz wierklech verbessert.

### Investitioun an Resultat-Telemetrie als dauerhaft behandelen, onofhängeg vun all spezifescht KI-Tool oder Verkeefer-Bezéiung

Baut Resultat-Telemetrie-Infrastruktur als permanent organisatoresch Fäegkeet, net als Reaktioun spezifesch fir dat KI-Tool, dat Är Organisatioun dëst Joer zoufälleg benotzt. Dëst Prinzip, an d'Infrastruktur, déi et verlaangt, iwwerlieft all spezifesch Verkeefer-Bezéiung oder Tooling-Generatioun, an et als dauerhaft Fäegkeet opzebauen, schützt Äert Metrikprogramm géint déi nächst Technologieverréckelung genausou wéi géint déi aktuell.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Output-metrik-dominéiert Dashboard | Séier, bëlleg Feedback; de meeschte Organisatioune vertraut | Elo aktiv onzouverlässeg wéinst dem Effekt vun der generativer KI op d'Outputkäschte |
| Resultat-telemetrie-dominéiert Dashboard | Resilient géint dës Verréckelung; moosst, wat wierklech wichteg ass | Méi lues, méi lautst Signal; brauch reell Instrumentéierungsinvestitioun |
| Resultatmetriken niewent onverännerte Outputmetriken derbäisetzen | Inkremental, manner stéierend | Produzéiert Dashboard-Opbléiung amplaz wierklecher Verbesserung |
| Voll, bewosst Nei-Balancéierung Richtung Resultat-Telemetrie | Adresséiert d'Verréckelung direkt a komplett | Brauch déi bedeitendst organisatoresch an Investitiounsännerung |
 
D'zentral Spannung ass, an engem reelle Sënn, déiselwecht, mat där dëst Buch am Thema 1.3 ugefaang huet, elo op hir dringendst Form gespëtzt: **séier, vertraut Feedback versus méi lues, éierlecht Signal**. Outputmetriken ware schonn ëmmer méi einfach a méi séier ze produzéieren; dem Thema säin Argument ass, datt generativ KI dësen Handel vun nëmmen suboptimal op aktiv geféierlech verréckelt huet. Léist d'Spannung esou, wéi dëst Buch et vum Ufankstheme un recommandéiert huet: gewiicht entscheedend Richtung Resultater, akzeptéiert dat méi lues Feedback, dat mat wierklecher Wäertmoossung kënnt, a behandelt den Onbehagen vun deem méi luese Feedback als déi éierlech Käschte vum Moossen vun eppes Reellem amplaz eppes just Bequemem.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wéi e Prozentsaz vun eiser aktueller Metrik-Infrastruktur an Dashboard-Opmierksamkeet geet un Resultatmetriken versus Output- an Aktivitéitsmetriken?** Berechent dëst Verhältnes éierlech; déi meescht Organisatioune fannen, wann se et fir d'éischt bewäerten, et méi output-gewiichtegt, wéi se gemengt hätten.

2. **Wéi eng spezifesch Investitioun an Resultat-Telemetrie-Infrastruktur hu mir zugonschte vu méi séierer, bëlleger Output-Verfollegung opgeschéckt?** Nennt e konkrete Beispill, Feature-Adoptiounsinstrumentéierung, Tooling fir d'Korrelatioun mat Geschäftsresultater, a diskutéiert, wat et bräicht, et tatsächlech ze bauen.

3. **Huet eis Organisatioun wierklech Gedold fir dat méi lues Feedback vun der Resultat-Telemetrie opgebaut, oder zitt Drock fir séier Resultater eis ëmmer erëm Richtung méi séier, awer elo onzouverléissege Outputmetriken?** Sidd éierlech iwwer dëst Muster an Ärer eegener rezenter Berichterstattung an Äre Review-Meetingen.

4. **Wéi eng Output- oder Aktivitéitsmetrik op eisem aktuellen Dashboard ass e wierkleche Kandidat fir d'Pensionéierung, elo wou dem Thema säin Argument spezifesch fir si gëllt?** Identifizéiert op d'mannst eng, an diskutéiert, wat se ersetze misst, amplaz einfach eng Lück ze loossen.

5. **Wann eise KI-Tooling-Verkeefer oder déi aktuell Generatioun vu KI-Coding-Assistenten sech nächst Joer dramatesch géif änneren, géif eist Metrikprogramm trotzdem halen?** Dat testet, ob Är Resultat-Telemetrie-Investitioun wierklech dauerhaft ass, als permanent Fäegkeet gebaut, oder just eng Reaktioun spezifesch fir Är aktuell Tooling-Situatioun.

6. **Wéi géif et ausgesinn, wann eis Organisatioun sech voll dem Thema säin Argument verschreift, a eis Metrik-Investitioun entscheedend Richtung Resultater nei balancéiert, amplaz inkremental?** Skizzéiert dat konkret amplaz et abstrakt ze loossen; d'Lück tëscht dem aktuellen Zoustand an dëser Visioun ass dem Roadmap vun Ärer Organisatioun, fir op dës Verréckelung ze reagéieren.

## Sekteure-Perspektiv

**Startup.** Resultat-Telemetrie fréi opzebauen, ier Outputmetriken d'Chance haten, tief organisatoresch Gewunnecht ze ginn, ass wierklech méi einfach, wéi se spéider nozerüsten. E jonke Betrib, deen KI-Coding-Ënnerstëtzung vun Ufank un adoptéiert, huet eng reell Chance, säi Metrikprogramm resultat-éischt opzebauen, amplaz eng bestehend output-metrik-dominéiert Kultur ofbauen ze mussen.

**Kleng Entreprise.** Konzentréiert d'Resultat-Telemetrie-Investitioun op déi eenzeg Resultatmetrik, déi Iwwerliewen a Wuesstem am direktste reflektéiert (Thema 5.3), amplaz ëmfaassend Instrumentéierung iwwer all Resultatkategorie ze probéieren, déi dëst Buch ofdeckt. Eng bescheiden, fokusséiert Resultat-Telemetrie-Investitioun schléit en ëmfaassend Output-Metrik-Dashboard, dat dem Thema säin Argument elo spezifesch entwäert huet.

**Grouss Entreprise.** D'Nei-Balancéierung, déi dëst Thema recommandéiert, ass op dëser Skala eng wierklech, bedeitend organisatoresch Ännerung, déi wahrscheinlech Exekutiv-Sponsoring an en Investitiounsplang iwwer méi Quartaler brauch. Behandelt se mat där selwechter Eescht wéi all aner grouss Infrastrukturinvestitioun, déi dëst Buch ofdeckt, a benotzt déi spezifesch, konkret Beispiller aus dem Thema 7.1 an dem Thema 7.3, Metrikopbléiung a Qualitéitsverdënnung, déi en nei balancéiert Dashboard fréier gefaang hätt, fir de interne Fall fir d'Investitioun opzebauen.

**Ëffentlech Verwaltung.** Regierungstechnologieprogrammer, déi haaptsächlech op Delivery- an Outputmetriken (geliwwert Features, pünktlech) evaluéiert ginn, si ëmmer méi ufälleg fir genee d'Skepsis, déi Thema 5.3 beschriwwen huet, an dem Thema säin Argument verschäerft dës Ufälligkeet weider, wann d'KI-Tooling-Adoptioun sech duerch déi méi breet Industrie ausbreet, vun där Regierungsagenturen rekrutéieren a mat där se verglach ginn. Baut Resultat-Telemetrie als primär Basis fir ëffentlech Berichterstattung a Budgetjustifikatioun op a positionéiert Är Organisatioun virun, amplaz hannert, dëser Verréckelung.

## Beispiller

**Grouss Entreprise.** D'Engineering-Direktioun vun enger Softwarefirma, direkt ausgeléist duerch d'Beinoh-Metrikopbléiung, déi am Financial-Technology-Beispill vum Thema 7.1 beschriwwe gouf, huet en vollen Audit vun hirem Metriken-Investitiounsverhältnes duerchgefouert a fonnt, datt bal 70 % vun hirer Dashboard-Plaz an Instrumentéierungsopwand fir Output- an Aktivitéitsmetriken geplangt war, mat nëmmen bescheidener, inkonsequenter Investitioun an Resultat-Telemetrie. Am Laf vum folgende Joer huet d'Firma dëst Verhältnes bewosst nei balancéiert, e puer Outputmetriken pensionéiert, déi dem Thema 7.1 säin Audit als am meeschte exponéiert markéiert hat, a déi fräigesat Kapazitéit an Feature-Adoptiouns- a Geschäftsresultat-Instrumentéierung (Themen 5.2, 5.3) investéiert. Dat resultéierend Dashboard, bei der Verwaltungsratssëtzung vum folgende Joer presentéiert, gouf vum selwechte virdru skeptesche Verwaltungsratsmember explizit als wesentlech vertrauenswierdeger Basis fir d'Evaluatioun vun der Engineering-Investitioun ugeschriwwen wéi déi output-schwéier Versioun, déi et ersat huet.

**Ëffentlech Verwaltung.** Eng nationaler Agence fir digital Servicer, déi e neit Engineering-Metrikprogramm vun Null un opgebaut huet, spezifesch well hiren fréiere, output-metrik-dominéierten Dashboard nohalteg legislativ Skepsis ugezunn hat, huet dem Thema säi Prinzip explizit als grënnend Designentscheedung ugeholl: Resultat-Telemetrie, Wartezäit vum Bierger, Servicekompletéierungsrate, Entkomm-Defekter-Rate, géif déi primär Basis fir all ëffentlech Berichterstattung sinn, mat Output- an Delivery-Metriken nëmmen als intern Diagnosewierkzäicher behalen, ni als d'Haaptbeweis, dat extern presentéiert gëtt. Dëst resultat-éischt Design, bewosst am Liicht vun der generativer KI-Verréckelung gebaut, déi dësen Deel beschreift, huet dem Reporting vun der Agence eng Dauerhaftegkeet a Glafwürdegkeet bei hirem Iwwerwaachungskomitee ginn, déi hire Virgängerprogramm, ronderëm d'Output-Metrik-Unhuelen vun enger fréierer Generatioun gebaut, ni erreecht hat.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vum entscheedende Engagement fir Resultat-Telemetrie ass e Metrikprogramm, dat duerch déi aktuell Technologieverréckelung an alles, wat drop follegt, vertrauenswierdeg a glafwierdeg bleift, amplaz een, dat eng aner bedeitend Iwwerschaffung brauch, déi nächst Kéier, wann Output duerch iergendeng zukünfteg Technologieännerung bëlleg gëtt. D'Softwarefirma-Beispill hei driwwer weist dat konkret: dat nei balancéiert Dashboard huet direkt d'Glafwürdegkeet repariert, déi déi fréier, output-schwéier Versioun a wierklecht Risiko bruecht hat.

D'Gesamtbesëtzkäschte (TCO) sinn déi Resultat-Telemetrie-Infrastrukturinvestitioun, déi dëst Thema recommandéiert, wierklech bedeitend, méiquartalsweis Aarbecht fir eng grouss Organisatioun, gewien géint dat dauerhaft, laangfristegt Risiko vun engem Metrikprogramm, dat progressiv manner vertrauenswierdeg gëtt, wann Output weider bëlleger gëtt. Dat ass keng Käschte, déi dëst Buch Iech liicht ze akzeptéieren freet; et ass déi direkt, noutwendeg Konsequenz dovunner, dem Thema 1.3 säi grënnend Argument sou eescht ze huelen, wéi dësen Schlossdeel vum Buch Iech freet.

## Anti-Musteren a Falen

- **Dës Verréckelung als nëmmen inkrementell Upassung amplaz wierklecher Nei-Balancéierung behandelen:** ënnerschätzt d'Skala vun der Ännerung, déi generativ KI un deem agefouert huet, wat Outputmetriken bedeiten.
- **Resultatmetriken niewent engem onverännerten, nach ëmmer dominéierende Set vun Outputmetriken derbäisetzen:** produzéiert Dashboard-Opbléiung amplaz déi wierklech Nei-Balancéierung, fir déi dëst Thema argumentéiert.
- **Resultat-Telemetrie-Investitioun als Reaktioun op e spezifescht aktuellt KI-Tool amplaz als dauerhaft Fäegkeet opbauen:** léisst d'Organisatioun géintiwwer der nächster Technologieverréckelung op déiselwecht Aart exponéiert.
- **Keng organisatoresch Gedold fir dat méi lues Feedback vun der Resultat-Telemetrie opbauen:** riskéiert, ënner Drock fir séier Resultater zréck zu méi séier, awer elo onzouverléissege, Outputmetriken ze falen.
- **Outputmetriken ouni wierkleche Resultat-Telemetrie-Ersatz pensionéieren:** léisst eng Moossungslück amplaz wierklecher Verbesserung.
- **Dës Verréckelung bei Stakeholder als nëmmen eng Reaktioun op KI-Tooling amplaz als Erfëllung vum grënnende Prinzip vun dësem Buch presentéieren:** ënnerschätzt d'Dauerhaftegkeet an d'Allgemengheet vum Argument.

## Reifegradmodell

- **Niveau 1, Ufank:** Dashboard bleift output-metrik-dominéiert, ouni bewosst Äntwert op d'Verréckelung, déi dësen Deel beschreift.
- **Niveau 2, Entwécklung:** E puer Resultatmetriken goufen derbäigesat, mä d'Gesamtinvestitiounsverhältnes bleift output-schwéier a keng Metriken goufen bewosst pensionéiert.
- **Niveau 3, Standardiséierung:** E bewossten Audit an eng Nei-Balancéierung Richtung Resultat-Telemetrie gouf duerchgefouert, mat wierklech ofgeschaafte Outputmetriken, déi organisatiounswäit pensionéiert goufen.
- **Niveau 4, Management:** Resultat-Telemetrie-Infrastruktur gëtt als lafend Engineering-Investitioun éischte Rangs behandelt, an organisatoresch Gedold fir hiert méi lues Feedback gëtt aktiv kultivéiert a geschützt.
- **Niveau 5, Orchestratioun:** D'Metrikprogramm vun der Organisatioun ass resultat-telemetrie-gefouert als dauerhaft, permanent Designprinzip, beweisen resilient duerch déi aktuell Technologieverréckelung a explizit gebaut, fir resilient ze bleiwen duerch alles, wat nächst kënnt.

## Iddie fir d'Diskussioun

1. Wat ass eist tatsächlecht aktuellt Verhältnes vun der Resultatmetrik- zur Outputmetrik-Investitioun?
2. Wéi eng eenzeg Outputmetrik sollte mir dëst Quartal pensionéieren, a wéi eng Resultatmetrik sollt se ersetzen?
3. Wou huet organisatoresch Ongedold eis rezent zeréck Richtung méi séier, awer manner vertrauenswierdeg Outputmetriken gezunn?
4. Ass eis Resultat-Telemetrie-Investitioun dauerhaft, oder spezifesch u eis aktuell KI-Tooling-Situatioun gebonnen?
5. Wat bräicht et, fir sech dem Thema säin Argument voll ze verschreiwen, amplaz inkremental unzepassen?

## Wichtegst Erkenntnisser

- Resultat-Telemetrie gëtt **noutwendeg, net nëmmen preferabel,** soubal generativ KI Output bëlleg mécht; dat ass dem Thema 1.3 säi grënnend Prinzip, elo dringend.
- D'Metriken, déi **dës Verréckelung iwwerliewen,** sinn déi, op déi dëst Buch duerchgängeg opbaut: entkomm Defekter, Adoptioun, Geschäftsresultater, Zouverlässegkeet a Wuelbefannen.
- **Auditéiert an balancéiert Äert Metriken-Investitiounsverhältnes nei** bewosst, a pensionéiert wierklech ofgeschaaft Outputmetriken, amplaz nëmmen Resultatmetriken niewendrun derbäizesetzen.
- Baut organisatoresch **Gedold fir dat méi lues Feedback vun der Resultat-Telemetrie** op, a widdersteet ënner Drock dem Zuch zréck zu méi séier, awer elo onzouverléissege Outputmetriken.
- Baut dës Investitioun als **dauerhaft Fäegkeet** op, onofhängeg vun all spezifescht KI-Tool oder Verkeefer, fir Äert Metrikprogramm géint zukünfteg Technologieverréckelungen, souwéi géint déi aktuell, ze schützen.

## Referenzen a weiderféierend Lektür

- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (d'resultatbaséiert Moossungsgrondlag, op där dëst ganzt Buch, an dëst Schlossthema vum Deel 7, opbaut).
- *Lean Analytics*, vum Alistair Croll a Benjamin Yoskovitz (d'Ënnerscheedung tëscht handlungsfäegen a Vanity-Metriken, déi dem Thema säin Argument op d'KI-Zäitalter ausdeent).
- *The Innovator's Dilemma*, vum Clayton M. Christensen (dat allgemegt Muster vu bestehende Metriken a Praktiken, déi ënner enger disruptiver Technologieverréckelung zur Haftung ginn).
- *Measure What Matters*, vum John Doerr (resultat-orientéiert Zilsetzung als organiséierend Prinzip fir e Metrikprogramm, dat Modell, dat dëst Thema argumentéiert, soll elo de Standard sinn, net d'Ausnam).
