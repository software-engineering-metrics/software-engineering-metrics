# 5.5 Return on Investment fir Engineering-Initiativen

## Iwwerbléck a Motivatioun

Dëst Thema schléisst den Deel 5 of, andeems et alles zesummebréngt, wat déi véier viregt Themen gemooss hunn, Qualitéit, Adoptioun, Resultater a Käschten, an déi eenzeg finanziell Rahmung, déi schlussendlech déi meescht grouss Engineering-Investitiounsentscheedunge regéiert: **[Return on Investment](https://en.wikipedia.org/wiki/Return_on_investment) (ROI)**. Egal ob eng Organisatioun entscheet, eng Plattform-Moderniséierung, e grousse Refactoring-Effort oder eng nei Produktlinn ze finanzéieren, iergendeen muss schlussendlech d'Fro a finanziellen Begrëffer beäntwerten: ass dat et wäert, wat et kascht. Dëst Thema geet doriwwer, dës Fro éierlech ze beäntwerten, mat de Metriken, déi dëst Buch schonn opgebaut huet, amplaz entweder d'Fro ze vermeiden (wat den Afloss op Investitiounsentscheedunge u Leit ofginn, déi manner gutt ausgestatt sinn, se gutt ze beäntwerten) oder se mat engem opgeblosenen, net nohaltege Fall ze beäntwerten, deen d'Glafwürdegkeet beschiedegt, wann en net hält.

D'Disziplin, déi dëst Thema recommandéiert, stäipt sech direkt op dem Thema 5.4 seng Unit Economics fir d'Käschtesäit vun der Gleichung, an dem Thema 5.3 seng Resultatmetriken, mat hirer éierlecher Behandlung vun der Zouuerdnungsonsécherheet, fir d'Virdeelsäit. E ROI-Fall, deen esou opgebaut ass, ass noutwendegerweis méi bescheiden a méi ofgesécheren wéi eng einfach, ugräifend Schlagzeilzuel, huet awer de entscheedende Virdeel, deen dëst Buch duerchgängeg ervirgehuewen huet: en iwwerlieft d'Kontroll, an eng Organisatioun, déi konsequent verdeedegbar ROI-Fäll opbaut, verdéngt méi Vertrauen, an dofir méi Autonomie, a zukünftegen Investitiounsentscheedungen wéi eng, déi heiansdo iwwerverspriecht.

Fir grouss Equipë ass ROI-Disziplin dat, wat eng Engineering-Organisatioun, déi als strategesche Partner behandelt gëtt, vun enger trennt, déi als Käschtestell behandelt gëtt, dessen Ausgab dolidéiert amplaz aktiv investéiert gëtt. Entreprisen benotzen rigoréis ROI-Fäll, fir erfollegräich géint aner Geschäftsinvestitioune ëm Kapital ze konkurréieren; ëffentlech Organisatiounen benotzen déi äquivalent Disziplin, dacks als Käschten-Nëtzen-Analyse ëmgerahmt, fir ëffentlech Technologiefinanzéierung géint politesche a budgetären Drock ze sécheren an z'erhalen, dee wéineg Gedold mat vague, net ënnerstëtzte Verspriechen huet.

## Grondprinzipien

- **E éierleche ROI-Fall gëtt aus deenen anere Metriken vun dësem Buch opgebaut,** net separat erfonnt; Käschte aus dem Thema 5.4, Virdeel aus den Themen 5.1 bis 5.3.
- **Gesamtbesëtzkäschte, net nëmmen Virausköschten, gehéieren op d'Käschtesäit.** Lafend Ënnerhalt-, Support- an Infrastrukturkäschte kumuléieren iwwer d'Liewensdauer vun engem System.
- **Virdeelsschätzunge droen Onsécherheet; stellt se explizit duer,** amplaz eng eenzeg, falsch präzis Zuel ze presentéieren.
- **E negativen oder marginale ROI-Befund ass e legitimt, nëtzlecht Resultat.** D'Disziplin existéiert, fir Entscheedungen éierlech ze informéieren, net fir Entscheedungen ze justifizéieren, déi scho gefall sinn.
- **Verfollegt de tatsächlechen ROI no der Tatsaach, net nëmmen de projizéierte Fall virdru.** Eng Projektioun, déi ni géint d'Realitéit kontrolléiert gëtt, léiert der Organisatioun näischt.

## Recommandatiounen

### D'Käschtesäit aus de Gesamtbesëtzkäschte opbauen, net nëmmen aus der Virausinvestitioun

Enthält net nëmmen déi initial Entwécklungskäschten, mä déi voll **[Gesamtbesëtzkäschte](https://en.wikipedia.org/wiki/Total_cost_of_ownership) (TCO)**: lafenden Ënnerhalt, Infrastruktur (dem Thema 5.4 seng Unit Economics sinn hei direkt nëtzlech), Support an d'Opportunitéitskäschte vun der Engineering-Kapazitéit, déi d'Initiativ verbraucht, déi fir alternativ Aarbecht hätt kënne goen. E Projet, dee baséiert eleng op de Virausköschte bëlleg ausgesäit, ka iwwer seng ganz Liewensdauer deier sinn, soubal de lafenden Ënnerhaltsopwand éierlech berécksiichtegt gëtt.

### D'Virdeelsäit aus dokumentéierte, éierleche Resultatbeweiser opbauen

Zitt Virdeelsschätzunge vun der Resultatmoossungsdisziplin vun den Themen 5.1 bis 5.3: Qualitéitsverbesserungen, iwwersat a reduzéiert Incident- a Supportkäschten, Adoptiounsdonnéeën, iwwersat a notzungsgedriwwene Wäert, a Geschäftsresultat-Korrelatiounen, opgebaut mat dem éierlechen, confound-kontrolléierten Kausalketten-Usaz aus dem Thema 5.3. Vermeit et, eng Virdeelsschätzung aus éischte Prinzipien oder optimistescher Unhuelen z'erfannen, wann tatsächlech gemoossen oder vergläichbar historesch Donnéeë verfügbar sinn, fir se amplaz ze grënnen.

### Onsécherheet explizit duerstellen, mat enger Spann amplaz enger eenzeger Zuel

Presentéiert ROI-Schätzungen als Spann (e konservative Fall an en optimistesche Fall) amplaz als eenzeg, falsch präzis Figur, a erkläert, wat d'Spann dreift: wéi eng spezifesch Unhuelen, wann se sech als optimistesch oder pessimistesch erausstellt, d'Resultat am meeschte beweege géif. Dat spigelt direkt dem Thema 1.6 säi Prinzip vun der statistescher Kompetenz, ugewannt op finanziell Projektioun, a et schützt d'Glafwürdegkeet vum Fall, well eng eenzeg Punktschätzung, déi sech als falsch erausstellt, d'Vertrauen vill méi beschiedegt wéi eng gutt erkläert Spann, an där dat tatsächlecht Resultat läit.

### E negativen oder marginale Befund als legitimt Resultat behandelen

Baut Äre ROI-Analyseprozess esou, datt en wierklech fäeg ass, "dat ass et net wäert" ze schléissen, a behandelt dës Konklusioun, wann d'Beweiser se ënnerstëtzen, als wäertvoll Resultat amplaz als Versoen vun der Analyse. Eng Organisatioun, déi nëmmen ëmmer positiv ROI-Fäll produzéiert, onofhängeg vun der Initiativ, verléiert séier Glafwürdegkeet, well Stakeholder richteg ofleeden, datt d'Analyse net wierklech onofhängeg vun der Entscheedung ass, déi se informéiere soll.

### Tatsächlech Resultater géint de projizéierte Fall verfollegen, an de Krees ëffentlech zoumaachen

Nodeems eng Initiativ ofgeschloss ass oder e sënnvolle Meilesteen erreecht, vergläicht tatsächlech gemoossene Resultater mat der originaler projizéierter Spann, a publizéiert dëse Verglach, dorënner wou d'Projektioun falsch war. Dës Disziplin vum Kreesschléissen, ähnlech wéi dem Thema 3.7 seng Recommandatioun fir Ëmfro-Follow-up, ass dat, wat dem Organisatioun seng laangfristeg ROI-Prognose-Glafwürdegkeet opbaut an d'Genauegkeet vun zukünftege Schätzunge verbessert, andeems en e richtegt, siichtbart Feedback-Loop erschaaft.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Einfach ROI-Behaaptung mat enger eenzeger Zuel | Iwwerzeegend, einfach ze kommunizéieren | Falsch präzis; ufälleg dofir, falsch ze sinn an d'Glafwürdegkeet ze beschiedegen |
| Spannbaséiert ROI mat angeduerter Onsécherheet | Verdeedegbar, iwwerlieft Kontroll, éierlech iwwer dat, wat d'Spann dreift | Méi komplex ze presentéieren; brauch méi analytesch Opwand |
| Analyse nëmmen mat Virausköschten | Einfach, séier ze produzéieren | Ënnerschätzt déi richteg Käschte, andeems de lafenden Ënnerhalt- a Supportopwand ausgelooss gëtt |
| Voll TCO-Analyse | Genaut, komplett Bild vun den tatsächlechen Investitiounskäschten | Brauch méi Donnéesammlung, besonnesch fir d'Projektioun vun de lafende Käschten |

D'zentral Spannung ass **iwwerzeegend Einfachheet versus verdeedegbar Éierlechkeet**, déiselwecht Spannung, déi Thema 5.3 fir Resultatbehaaptunge allgemeng benannt huet, elo spezifesch op de finanziellen Fall ugewannt. Eng einfach, selbstbewosst ROI-Behaaptung mat enger eenzeger Zuel ass méi einfach, engem Entscheedungsträger am Moment ze verkafen, mä e éierleche, spannbaséierte Fall mat expliziter Onsécherheet a voller TCO-Berechnung ass dat, wat tatsächlech iwwer d'Liewensdauer vun der Investitioun hält an d'Glafwürdegkeet vun der Organisatioun fir de nächste Fall schützt, deen se maache muss.

## Froen fir mat Ärem Team ze diskutéieren

1. **Hu mir fir eisen leschte grousse Engineering-Investitiounsfall d'Gesamtbesëtzkäschte berécksiichtegt, oder nëmmen déi initial Entwécklungskäschten?** Kuckt den originale Fall nei un a kontrolléiert, ob lafenden Ënnerhalt a Infrastrukturkäschten abegraff waren, a wann net, schätzt, wat se bäigesat hätten.

2. **Huet eis Virdeelsschätzung op dokumentéierte, gemoossene Resultatbeweiser opgebaut, oder gouf se aus optimistescher Unhuelen gebaut?** Verfollegt d'Virdeelsäit vun engem rezenten Fall op seng tatsächlech Beweisquell zeréck a bewäert éierlech, wéi gegrënnt se wierklech war.

3. **Hu mir jee eng ROI-Schätzung als eenzeg Zuel presentéiert, wou eng Spann méi éierlech gewiescht wier?** Diskutéiert, wéi d'Spann fir e rezente Fall ausgesi hätt, a wéi eng spezifesch Unhuelen d'Breet vun där Spann gedriwwen huet.

4. **Huet eisen ROI-Analyseprozess jee geschloss, datt eng Initiativ et net wäert war, ze verfollegen, a wéi gouf dës Konklusioun opgeholl?** Wann all fréier Analyse positiv ofgeschloss huet, diskutéiert éierlech, ob dat wierklech gesond Initiativselektioun reflektéiert oder e Prozess, deen ëmmer nëmmen d'Äntwert produzéiert, déi Stakeholder héiere wëllen.

5. **Hu mir fir eng ofgeschloss Initiativ jee zréckgekuckt an tatsächlech Resultater mam originale projizéierte Fall verglach?** Wann net, wielt eng reell, ofgeschloss Initiativ a maacht dëse Verglach elo als Gruppenübung, wéi onbequem d'Lück tëscht Projektioun a Realitéit sech och erausstellt.

6. **Wat bräicht et, fir eisen nächste grousse ROI-Fall ënner echter, skeptescher Kontroll vun engem ausserhalb vum Engineering verdeedegbar ze maachen?** Gitt Äre nächste geplangten Fall duerch a identifizéiert dat schwaachst Glidd a senger aktueller Beweiskette, ier e bei engem Entscheedungsträger ukënnt.

## Sekteure-Perspektiv

**Startup.** Formell ROI-Analyse ass dacks manner relevant wéi eng méi einfach Iwwerlieweg-a-Wuesstem-Fro: hëlleft dës Investitioun eis, de nächste Meilesteen oder déi nächst Finanzéierungsronn z'erreechen. Wennt trotzdem dat selwecht Éierlechkeetsprinzip un, widdersteet dem Opblosen vun engem Fall, fir eng Entscheedung ze justifizéieren, op déi sech d'Equipe emotional scho festgeluecht huet, well d'Investoren-Kontroll schlussendlech déiselwecht Skepsis uwennt, déi dëst Thema recommandéiert, intern als éischt unzewenden.

**Kleng Entreprise.** Haalt d'ROI-Analyse proportional zur Gréisst vun der Entscheedung; eng grouss, méijäreg Plattforminvestitioun verdéngt déi voll Disziplin, déi dëst Thema recommandéiert, wärend en klenge Tooling-Kaf net déiselwecht Rigueur brauch. Konzentréiert formell Analyseopwand op Är wéineg gréisste, folgenräichste Entscheedungen.

**Grouss Entreprise.** ROI-Disziplin op dëser Skala bestëmmt, ob Engineering erfollegräich géint aner Geschäftsinvestitioune mat méi etabléierten finanzielle Analysetraditioune ëm Kapital konkurréiert. Baut déi voll TCO- a Spann-Disziplin, déi dëst Thema recommandéiert, als Standardpraxis, an investéiert an d'Krees-zoumaachen-Verfollegung, déi laangfristeg Prognose-Glafwürdegkeet opbaut.

**Ëffentlech Verwaltung.** Käschten-Nëtzen-Analyse, dat ëffentlech-Sekteur-Äquivalent vum ROI, ass dacks en formellen, erfuerderten Deel vun der Budgetjustifikatioun, an Éierlechkeet iwwer Onsécherheet a Gesamtbesëtzkäschte ass besonnesch wichteg, wou Befunde externe Audit oder legislativer Kontroll stoe kënnen. Eng Analyse, déi de Virdeel iwwerdriwwen oder d'Käschte ënnerschat huet, verursaacht, wann entdeckt, dauerhaften Schued fir d'Glafwürdegkeet vun engem Programm bei sengem Finanzéierungsorgan.

## Beispiller

**Grouss Entreprise.** D'Engineering-Direktioun vun enger Logistik-Technologiefirma huet eng grouss Investitioun an d'Migratioun vun engem Legacy-Monolith zu enger Mikroservice-Architektur proposéiert, an huet ufanks eng eenzeg, optimistesch ROI-Zuel presentéiert, haaptsächlech baséiert op projizéierte Verbesserunge vun der Deployment-Frequenz. Dem Finanz-Stakeholder seng skeptesch Froe hunn opgedeckt, datt de Fall déi substantiell lafend operationell Komplexitéit an Infrastrukturkäschte net berécksiichtegt hat, déi déi nei Architektur aféieren géif. En iwwerschaffte Fall, mat voller TCO a enger Spann, déi souwuel konservativ wéi och optimistesch Liwwerverbesserungsszenarie reflektéiert, huet e méi bescheidene, awer nach ëmmer positiven erwaarten Retour gewisen, an entscheedend, en huet d'Kontroll vum Finanzteam iwwerlieft a Finanzéierung gesécheren, wou de originalen, iwwerdriwwene Fall wahrscheinlech net hätt.

**Ëffentlech Verwaltung.** Dem Digitaliséierungsprogramm fir Geriichtsakten vun enger Staatsregierung säin initialen Käschten-Nëtzen-Fall gouf eleng ronderëm administrativ Käschtespuermoossnamen opgebaut, mat enger eenzeger, präziser ROI-Zuel. Eng onofhängeg Iwwerpréifung vum Budgetbüro huet festgestallt, datt d'Projektioun Zäitersparnis op der Bierger-Säit oder reduzéiert Feelerrate a rechtleche Prozeduren net berécksiichtegt hat, Virdeeler, déi reell waren, awer ausgeloost goufen, well se méi schwéier ze quantifizéieren waren wéi administrativ Käschten. Eng iwwerschafft Analyse huet dës Virdeeler mat enger explizit ugedeitener Spann integréiert, déi déi wierklech Moossonsécherheet reflektéiert huet, a producéiert e méi staarke an, wichteg, méi verdeedegbare Fall, dee de Budgetbüro schlussendlech genehmegt huet, genee well en transparent doriwwer war, wat en mat Selbstvertrauen wousst a wat net.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vu rigoréiser ROI-Disziplin ass, e bësse rekursiv, d'Glafwürdegkeet vun der ROI-Disziplin selwer: eng Organisatioun, déi konsequent éierlech, verdeedegbar Fäll opbaut, dorënner heiansdo d'Konklusioun, datt eng Initiativ et net wäert ass, ze verfollegen, verdéngt méi Vertrauen an dofir méi Autonomie a zukünftegen Investitiounsentscheedungen wéi eng, där hir Fäll mat Skepsis ugekuckt ginn, well se virdru iwwerverspruecht hunn. D'Beispill vun der Logistikfirma hei driwwer weist dat direkt: de revidéierte, méi bescheidenen, awer éierleche Fall huet Erfolleg gehat, wou den opgeblosenen originalen ënner Kontroll wahrscheinlech versot hätt.

D'Gesamtbesëtzkäschte (TCO) vun dëser Disziplin sinn den analytesche Opwand, fir voll Gesamtbesëtzkäschten-Käschtschätzungen opzebauen, Virdeelsschätzungen a reelle Beweiser ze grënnen, Onsécherheet explizit ze stellen an tatsächlech Resultater no der Tatsaach ze verfollegen. Dësen Opwand ass wierklech méi Aarbecht wéi e séiere, selbstbewosste Eenzel-Zuel-Pitch, an en ass et wäert, spezifesch well d'Alternativ d'Glafwürdegkeet vun der Organisatioun fir all zukünftege Fall riskéiert, deen se muss maachen.

## Anti-Musteren a Falen

- **Analyse nëmmen mat Virausköschten, ouni Gesamtbesëtzkäschten:** ënnerschätzt déi richteg Investitiounskäschten, besonnesch fir laangliewege Systemer.
- **Virdeelsschätzungen aus optimistescher Unhuelen amplaz dokumentéierte Beweiser erfannen:** produzéiert e Fall, deen d'Kontroll net iwwerlieft.
- **Eng eenzeg, falsch präzis ROI-Zuel amplaz enger ugedeitener Spann presentéieren:** beschiedegt d'Glafwürdegkeet, wann dat tatsächlecht Resultat vun der Punktschätzung ofwäicht.
- **E Analyseprozess, deen ëmmer nëmmen positiv Konklusioune produzéiert:** vu Stakeholder richteg als Beweis gelies, datt de Prozess net wierklech onofhängeg ass.
- **Ni tatsächlech Resultater géint déi originell Projektioun verfollegen:** verléiert de Feedback-Loop, deen zukünfteg Prognosegenauegkeet verbesseren géif.
- **E Fall opbauen, fir eng Entscheedung ze justifizéieren, op déi ee sech emotional scho festgeluecht huet, amplaz fir d'Entscheedung wierklech ze informéieren:** d'Wuerzelursaach vun de meeschten opgeblosenen ROI-Fäll.

## Reifegradmodell

- **Niveau 1, Ufank:** ROI-Fäll si informell, ouni dokumentéiert Beweiser ënnerstëtzt, a schléissen bal ëmmer positiv of, onofhängeg vun der Initiativ.
- **Niveau 2, Entwécklung:** E puer Fäll enthalen Käschten- a Virdeelsschätzungen, awer d'Gesamtbesëtzkäschte ginn inkonsequent ugewannt an Onsécherheet gëtt selten explizit ugedeit.
- **Niveau 3, Standardiséierung:** ROI-Fäll benotzen konsequent déi voll Gesamtbesëtzkäschten, dokumentéiert Virdeelsbeweiser an eng ugedeit Spann, déi wierklech Onsécherheet reflektéiert, organisatiounswäit.
- **Niveau 4, Management:** Tatsächlech Resultater ginn no der Ofschlossung géint déi originell Projektiounen verfollegt, an de Verglach gëtt publizéiert a benotzt, fir zukünfteg Prognosen ze verbesseren.
- **Niveau 5, Orchestratioun:** D'Organisatioun huet en demonstréierten, méijäregen Erfollegsrekord vu genauer, éierlecher ROI-Prognose, dorënner Fäll, déi richteg geschloss hunn, datt eng Initiativ et net wäert war, ze verfollegen, an dësen Erfollegsrekord verdéngt dem Engineering e vertrauenswierdege Sëtz a strategeschen Investitiounsentscheedungen.

## Iddie fir d'Diskussioun

1. Wat ass eise gréissten aktuellen Investitiounsfall, a kéint e haut echter skeptescher Kontroll standhalen?
2. Hu mir jee d'tatsächlecht Resultat vun enger ofgeschlossener Initiativ géint hir originell ROI-Projektioun verfollegt?
3. Wat misst sech un eisem Analyseprozess änneren, fir wierklech fäeg ze sinn, "net wäert" ze schléissen?
4. Wéi eng Gesamtbesëtzkäschten-Komponent feelt am dacksten a eise aktuelle Käschtenschätzungen?
5. Wat ass dat eenzegt schwaachst Beweisglidd an eisem nächste geplangte grousse Investitiounsfall?

## Wichtegst Erkenntnisser

- Baut ROI-Fäll aus **de anere Metriken vun dësem Buch** op, Käschte aus Unit Economics (Thema 5.4), Virdeel aus dokumentéierte Resultatbeweiser (Themen 5.1 bis 5.3), net aus erfonnenen Unhuelen.
- Enthält **Gesamtbesëtzkäschten**, net nëmmen Virausköschten, a stellt Virdeelsschätzungen als **Spann mat expliziter Onsécherheet** duer, net als eenzeg, falsch präzis Zuel.
- Baut e Prozess, deen wierklech fäeg ass, ze schléissen, datt eng Initiativ **et net wäert ass, ze verfollegen**; eng Analyse, déi ëmmer nëmmen positiv Konklusioune produzéiert, ass net glafwierdeg.
- **Verfollegt tatsächlech Resultater géint d'Projektioun** no der Ofschlossung, a publizéiert de Verglach, fir laangfristeg Prognose-Glafwürdegkeet opzebauen.
- Éierlech, verdeedegbar ROI-Disziplin ass dat, wat dem Engineering mat der Zäit e **vertrauenswierdege Sëtz** a strategeschen Investitiounsentscheedungen verdéngt.

## Referenzen a weiderféierend Lektür

- *How to Measure Anything*, vum Douglas W. Hubbard (onsécheren Wäert quantifizéieren a verdeedegbar, spannbaséiert Schätzungen opbauen).
- *Cloud FinOps*, vum J.R. Storment a Mike Fuller (Gesamtbesëtzkäschten-Disziplin fir Cloud-baséiert Infrastrukturinvestitioun).
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (d'Fuerschungsgrondlag fir d'Verbindung vun der Investitioun a Liwwerpraktike mat Geschäftsretour).
- U.S. Office of Management and Budget Circular A-94, Orientéierung zur Käschten-Nëtzen-Analyse fir Bundesprogrammer (ROI-Disziplin am ëffentleche Sekteur).
