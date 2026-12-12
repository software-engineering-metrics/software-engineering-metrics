# 2.9 Pull-Request- a Code-Review-Metriken

## Iwwerbléck a Motivatioun

[Code Review](https://en.wikipedia.org/wiki/Code_review) ass normalerweis dee gréissten eenzelen Waardezäit-Bäitrag bannent der Cycle-Time-Opdeelung aus dem Thema 2.6, an et ass och d'Stuf, déi am direktste vun der eegener Kontroll vun engem Team ze verbessere ass, am Géigesaz zu engem gedeelte Plattform-Flaschenhals oder enger externer Ofhängegkeet. Dëst Thema deckt déi spezifesch Metriken of, déi bannent der Review-Stuf liewen: Zäit bis zur éischter Review, Pull-Request-Gréisst, Zuel vun den Review-Iteratiounen a Verdeelung vun der Reviewer-Laascht, a wéi een se benotzt, fir d'Review-Geschwindegkeet ze verbesseren, ouni de tatsächleche Qualitéitsvirdeel opzeginn, deen d'Review sollt bidden.

D'Risiko, op dat dëst Thema am meeschte oppasst, ass eent, dat dëst Buch nach net direkt behandelt huet: d'Optimiséiere vun der Review-Geschwindegkeet kann roueg d'Review-Qualitéit eroderéieren, wann et suergloos verfollegt gëtt. Eng Equipe, déi hir Zäit bis zur éischter Review halveiert, andeems se alles mat engem Gummistempel guttheescht, huet eng Metrik verbessert, während se den tatsächleche Wäert vun der Praxis zerstéiert. All Recommandatioun an dësem Thema ass mat där Ofwäiung am Bléck geschriwwen, well Pull-Request-Metriken zu de liichtste an dësem Buch ze manipuléieren sinn, op eng Aart, déi um Dashboard gutt ausgesäit, während se d'zougrondeliggend Codebasis moossbar méi schlecht mécht.

Fir grouss Equipë verroden Review-Metriken Laaschtverdeelungsproblemer, déi soss onsichtbar sinn: eng kleng Zuel vu senioren Ingenieuren, déi en iwwerproportionalen Undeel vun der Review-Laascht absorbéieren, eng spezifesch Equipe oder en Codebasisberäich, wou Reviewen konsequent stecke bleiwen, oder e Muster vu iwwerdimensionéierte Pull Requests, déi eng grëndlech Review praktesch onméiglech maachen, onofhängeg vun der Suergfalt vum Reviewer. Dës Muster verstäerke sech op Skala vill méi wéi bei enger klenger Equipe, wou jiddereen d'Ongläichgewiicht direkt gesäit, ouni eng Metrik ze brauchen, déi et opdeckt.

## Grondprinzipien

- **D'Zäit bis zur éischter Review ass normalerweis dee gréissten Hiewel, net d'Grëndlechkeet vun der Review selwer.** Déi meescht Verspéidung kënnt dovun, datt e Pull Request waart, fir ugekuckt ze ginn, net dovun, datt d'Review-Gespréich laang dauert, soubal et ufänkt.
- **Méi kleng Pull Requests ginn méi séier a méi grëndlech iwwerpréift, net nëmmen méi séier.** D'Gréisst ass en Hiewelpunkt fir souwuel Geschwindegkeet wéi och Qualitéit gläichzäiteg.
- **Review-Geschwindegkeet a Review-Qualitéit sinn net automatesch an Spannung, mä si kënne suergloos géinteneen ofgewoge ginn.** Schützt Iech dogéint explizit.
- **Reviewer-Laaschtongläichgewiicht ass heefeg an normalerweis onsichtbar ouni Metrik.** Eng kleng Zuel vu Leit absorbéiert dacks en iwwerproportionalen Undeel.
- **Dës Metriken si dem Gummistempel-Manipulatiounsrisiko ausgesat.** Eng séier Guttheeschung ouni reell Kontroll defetéiert de ganze Zweck vun der Review.

## Recommandatiounen

### Zäit bis zur éischter Review als primär Geschwindegkeetsmetrik verfollegen

Moosst d'Intervall vum Opmaache vun engem Pull Request bis zum éischte substanziellen Kommentar oder zur Guttheeschung vun engem Reviewer, automatesch aus Ärer Versiounskontroll-Plattform instrumentéiert. Dat ass normalerweis dee dominanten Waardezäit-Bäitrag bannent der Review-Stuf (Thema 2.5, Thema 2.6), a seng Verbesserung, duerch méi kloer Review-Zouweisungsnormen, Notifikatiounspraktiken oder dedizéiert Review-Zäitblocken, produzéiert typesch déi gréisste eenzel Verbesserung vun der gesamter Cycle Time, déi enger Equipe zur Verfügung steet.

### Pull-Request-Gréisst verfollegen a méi kleng Ännerungen aktiv encouragéieren

Moosst geännert Zeilen oder beréiert Dateien pro Pull Request, a behandelt eng persistent grouss mediane Gréisst als Signal, dat et wäert ass, direkt unzegoen. Méi kleng Pull Requests ginn méi séier iwwerpréift, méi grëndlech iwwerpréift (e Reviewer ka wierklech déi ganz Ännerung am Kapp halen) a si méi einfach zeréckzerollen, wann eppes schifgeet, wat direkt mam Batchgréisst-Prinzip hannert der Deployment-Frequenz am Thema 2.10 zesummenhänkt. Encouragéiert, grouss Ännerungen an eng Sequenz vu méi klengen, onofhängeg iwwerpréifbare Pull Requests opzedeelen, wou d'Aarbecht et erlaabt.

### D'Reviewer-Laaschtverdeelung explizit iwwerwaachen

Verfollegt d'Zuel vun de Reviewen, déi pro Persoun iwwer e rullendt Fënster ofgeschloss goufen, a kuckt spezifesch no enger klenger Zuel vu Leit, déi en iwwerproportionalen Undeel absorbéieren. Dëst Muster ass heefeg, fällt dacks op déi seniorst oder meescht vertraut Ingenieuren, a schaaft souwuel e Flaschenhals (hir Verfügbarkeet deckelt den Review-Duerchsaz vun der ganzer Equipe) wéi och e Burnout-Risiko (Thema 3.2 deckt Wuelbefanne-Metriken méi déif of). Rotéiert d'Review-Verantwortung bewosst, amplaz se per Default ëm déi Persoun ze konzentréieren, déi am séierste reagéiert.

### Géint dat Gummistempel-Manipulatiounsrisiko explizit schützen

Paart d'Zäit bis zur éischter Review mat engem Qualitéitssignal: d'Taux vun Defekter oder Incidenter, déi op Ännerunge mat null Review-Kommentarer zeréckgefouert ginn, oder d'Taux vun Post-Merge-Korrekture, déi fir kierzlech iwwerpréift Code néideg sinn. Eng Equipe, déi d'Review-Geschwindegkeet verbessert, andeems se ouni reell Kontroll guttheescht, soll dëse Guardrail degradéieren gesinn, genee dat Paarungsprinzip aus dem Thema 1.2, ugewannt op dës spezifesch Metrikfamill. Jaht ni der Review-Geschwindegkeet no, ouni dës Géigemetrik am Bléck.

### D'Review-Iteratiounszuel benotzen, fir Reibung ze erkennen, net fir Eenzel ze beuerteelen

D'Zuel vun de Review-Ronnen, déi e Pull Request duerchleeft, ier en gemerged gëtt, kann echt Reibung signaliséieren, onkloer Ufuerderungen, Meenungsverschiddenheet iwwer den Usaz, inkonsistent Stilerwaardungen, déi et wäert sinn, um Prozessniveau ënnersicht ze ginn. Vermeit, dës Zuel ze benotzen, fir eenzel Auteuren oder Reviewer direkt ze beuerteelen; eng héich Iteratiounszuel ass méi dacks e System- oder Kommunikatiounssignal wéi e perséinlecht, an et als individuell Scorecard ze behandelen riskéiert genee d'evaluativ Dréft, virun där Thema 1.1 warnt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Rein fir d'Zäit bis zur éischter Review optiméieren | Séier, kloert Signal, einfach ze instrumentéieren | Kann zu iwwerflächlecher Gummistempel-Review incentivéieren, wann net geschützt |
| Rein fir d'Reduktioun vun der Pull-Request-Gréisst optiméieren | Verbessert Geschwindegkeet a Grëndlechkeet gläichzäiteg | Net all Aarbecht deelt sech sauber an kleng Inkremente |
| Review-Laascht gläichméisseg rotéieren | Reduzéiert Flaschenhals a Burnout-Risiko | Kann d'Review vu spezialiséiertem, schwéier ze iwwerpréifendem Code verlangsamen, deen spezifesch Expertise brauch |
| Review ënnert senioren Ingenieuren konzentréieren | Déif Domainexpertise konsequent ugewannt | Schaaft e Flaschenhals an e Burnout-Risiko mat der Zäit |

D'zentral Spannung ass **Geschwindegkeet versus Déift vun der Kontroll**. All Technik an dësem Thema fir d'Review ze beschleunegen, méi séier éischt Äntwert, méi kleng Pull Requests, méi verdeelte Reviewer-Laascht, dréit e puer Risiko, richteg Kontroll opzeginn, wann se ouni de Qualitéits-Guardrail verfollegt gëtt, deen dëst Thema recommandéiert. Léist d'Spannung, andeems Dir all Geschwindegkeetsmetrik mat engem Qualitéitssignal paart, iwwer déiselwecht Period verfollegt, sou datt eng Equipe echt Prozessverbesserung vun engem roueg eroderéierende Review-Standard ënnerscheede kann.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wat ass eis tatsächlech Zäit bis zur éischter Review, a wéi vill vun eiser gesamter Cycle Time verbraucht d'Review-Stuf?** Zitt déi reell Zuel, amplaz sech op en Androck ze verloossen; Review-Waardezäit ass dacks méi grouss wéi Equipë unhuelen, genee well d'Zäit, déi mat Waarden amplaz aktiv Schaffe verbruecht gëtt, liicht ënnerschat gëtt.

2. **Wat ass eis median Pull-Request-Gréisst, a wéi vill vun eiser Review-Verspéidung géif schrumpelen, wann dës Gréisst erofgeet?** Grouss Pull Requests si souwuel méi lues ze iwwerpréiwen wéi och méi wahrscheinlech iwwerflächlech iwwerpréift, einfach well e Reviewer net dat ganzt Ding op eemol am Kapp halen kann. Kuckt op Är tatsächlech Gréissverdeelung, net nëmmen de Median.

3. **Ass d'Review-Laascht op eng kleng Zuel vu Leit konzentréiert, a wat géif mat eisem Review-Duerchsaz geschéien, wann eng dovun zwou Woche net verfügbar wier?** Dës Fro bréngt souwuel e Flaschenhals-Risiko wéi och e Burnout-Risiko gläichzäiteg un d'Liicht. Zitt tatsächlech Reviewer-Laaschtdonnéeën, amplaz sech op en Androck ze verloossen.

4. **Hu mir jee eng Review-Geschwindegkeetsmetrik op eng Aart verbessert, déi, beim Nodenken, déi tatsächlech Kontroll reduzéiert huet?** Sidd hei éierlech; dat ass genee d'Gummistempel-Risiko, dat dëst Thema nennt, a et ass einfach dran ze rutschen, ouni bewosst Entscheedung.

5. **Wat signaliséiert eng héich Review-Iteratiounszuel normalerweis an eisem Team: echt Meenungsverschiddenheet, onkloer Ufuerderungen oder inkonsistent Stilerwaardungen?** Kuckt op eng Stichprouf vu Pull Requests mat ongewéinlech héijen Iteratiounszuelen a diagnostizéiert dat tatsächlecht Muster, amplaz unzehuelen, et reflektéiert schlecht op den Auteur oder de Reviewer.

6. **Hu mir e Qualitéits-Guardrail gepaart mat eise Review-Geschwindegkeetsmetriken, oder verfollege mir d'Geschwindegkeet isoléiert?** Wann déi éierlech Äntwert ass, datt kee sou e Guardrail existéiert, ass dat eng Lück, déi et wäert ass zouzemaachen, ier d'Review-Geschwindegkeet weider gedréckt gëtt, no dem Paarungsprinzip vum Thema 1.2.

## Sekteure-Perspektiv

**Startup.** D'Review ass mat engem klenge Team dacks per Default séier, heiansdo bal ze séier, Single-Approver-Review mat minimaler Kontroll, well jiddereen jiddereen vertraut. D'Risiko, op dat ee muss oppassen, wann d'Equipe wiisst, ass, datt d'Review-Qualitéit net mat der Equipegréisst skaléiert, well informellt Vertrauen, dat fir fënnef Ingenieuren geklappt huet, net automatesch fir fofzeg klappt.

**Kleng Entreprise.** Déi meescht Versiounskontroll-Plattforme mellen Zäit-bis-Merge- a Review-Zuel-Statistiken direkt aus der Këscht; benotzt dës amplaz eegen Instrumentéierung ze bauen. Déi Haaptdisziplin, déi et wäert ass unzehuelen, ass einfach ze bemierken, wann d'Review-Laascht sech roueg op een oder zwee Leit konzentréiert huet, wéi d'Equipe gewuess ass.

**Grouss Entreprise.** Reviewer-Laaschtongläichgewiicht a Spezialwëssen-Flaschenhäls si besonnesch heefeg hei, wou déif Domainexpertise an engem kriteschen System d'Review-Verantwortung op eng kleng Grupp konzentréiere kann, onofhängeg vun der Equipegréisst. Investéiert an bewosst Wëssensaustausch a Review-Rotatioun, fir d'Expertise ze verbreeden, wat souwuel de Flaschenhals wéi och de Bus-Faktor-Risiko reduzéiert, datt dës Expertise a ze wéinege Leit lieft.

**Ëffentlech Verwaltung.** Review-Prozesser hunn hei dacks Compliance-Gewiicht niewent Qualitéitsziler, wat Pull Requests méi grouss a Reviewen méi lues vun Design aus maache ka. Wou echt Compliance-Ufuerderungen eng grëndlech Review verlaangen, konzentréiert d'Verbesserungsopwand op d'Reduktioun vun der Waardezäit (méi séier Review-Zouweisung, méi kloer Triage), amplaz déi tatsächlech Déift vun der Review ze kompromittéieren, a dokumentéiert d'Ofwäiung explizit, wann d'Kontroll aus reglementaresche Grënn schwéier muss bleiwen.

## Beispiller

**Grouss Entreprise.** D'Engineering-Organisatioun vun enger Cybersécherheetsfirma huet festgestallt, datt eng Handvoll Principal Engineers iwwer 40% vun alle Code-Reviewe a enger Organisatioun vun zweehonnert Leit ofgeschloss hunn, en Ongläichgewiicht, dat keen direkt gemooss hat, bis Reviewer-Laaschtdonnéeën gezunn goufen. Dës Konzentratioun war souwuel e Flaschenhals, well d'Verfügbarkeet vun dësen Ingenieure de Review-Duerchsaz fir déi ganz Organisatioun deckelt huet, wéi och e Burnout-Risiko, dee getrennt vun enger Engagement-Ëmfro markéiert gouf (Thema 3.2). D'Organisatioun huet e strukturéierte Review-Rotatiounsprogramm agefouert, gepaart mat geziilte Wëssensaustausch-Sessiounen, a bannent zwee Quartaler huet sech d'Review-Laascht iwwer eng vill méi breet Grupp verdeelt, mat enger Verbesserung vun der Zäit bis zur éischter Review als direkten Nieweneffekt vum reduzéierte Flaschenhals.

**Ëffentlech Verwaltung.** D'Engineering-Equipe vun enger Steierautoritéit, ënner Drock, d'Liwwergeschwindegkeet ze verbesseren, huet sech e Zil gesat, d'Zäit bis zur éischter Review ze halveieren. Bannent engem Quartal gouf d'Zil erreecht, mä en nogeschalten Qualitéitsaudit huet e staarke Steigerung vu Post-Merge-Defekt-Fix-Pull-Requests fonnt, konzentréiert bei Ännerungen, déi mat engem eenzege, kuerze Kommentar guttgeheescht goufen. D'Léisung vun der Equipe huet dat Geschwindegkeetsziel mat engem expliziten Qualitéits-Guardrail gepaart, der Taux vun Post-Merge-Korrekturen, déi bannent zwou Woche no enger Review néideg sinn, an d'Equipe nei geschoult, wat eng substanziell Review tatsächlech verlaangt, wouduerch déi echt Kontroll erëm hiergestallt gouf, wärend déi meescht vun der Geschwindegkeetsverbesserung behale gouf, déi vun enger besserer Review-Zouweisung a méi klenge Pull-Request-Gréissten komm war.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vu gutt geréierte Review-Metriken ass méi séier Liwwerung ouni Qualitéitsopgab, wat eng seltene Kombinatioun ass: déi meescht Liwwerverbesserunge tauschen iergendwou Geschwindegkeet géint Risiko, mä Verbesserungen vun der Review-Stuf, méi kleng Pull Requests, besser Laaschtverdeelung, méi séier éischt Äntwert, verbesseren souwuel gläichzäiteg wierklech, wann se mat dem Qualitéits-Guardrail verfollegt ginn, deen dëst Thema recommandéiert. D'Cybersécherheet-Beispill hei driwwer ass typesch: e Flaschenhals ze fixéieren huet d'Geschwindegkeet verbessert, während d'zougrondeliggend Review-Qualitéit, wann iwwerhaapt, besser gouf, well d'Expertise sech méi breet verdeelt huet.

D'Gesamtbesëtzkäschte (TCO) si niddreg: déi meescht vun dëse Metriken kommen direkt aus bestoende Versiounskontroll-Plattformdonnéeën mat minimaler zousätzlecher Instrumentéierung, an d'Prozessännerungen, op déi se weisen, Review-Rotatioun, d'Encouragéiere vu méi klenge Pull Requests, kaschte meeschtens Disziplin amplaz Tooling-Investitioun.

## Anti-Musteren a Falen

- **D'Zäit bis zur éischter Review ouni gepaart Qualitéits-Guardrail optiméieren:** invitéiert Gummistempel-Guttheeschung, déi de Zweck vun der Review defetéiert.
- **D'Konzentratioun vun der Reviewer-Laascht ignoréieren:** schaaft souwuel e Flaschenhals wéi och e Burnout-Risiko, dee onsichtbar bleift, bis en gemooss gëtt.
- **D'Review-Iteratiounszuel als individuell Scorecard behandelen:** méi dacks e System- oder Kommunikatiounssignal wéi e perséinlecht.
- **Persistent grouss Pull Requests als onvermeidbar akzeptéieren:** déi meescht grouss Ännerunge kënnen méi wäit opgedeelt ginn, wéi Equipë ufanks unhuelen.
- **Eenheetlech Review-Déift onofhängeg vum Ännerungsrisiko unzewenden:** verschwent Kontroll bei Ännerunge mat niddregem Risiko, während héichriskant potenziell ënnerkontrolléiert ginn.
- **D'Review-Geschwindegkeet moossen, ni kontrolléieren, ob d'reell Kontroll domat gefall ass:** dee eenzegen heefegsten Wee, wéi dës Metrikfamill onbewosst manipuléiert gëtt.

## Reifegradmodell

- **Niveau 1, Ufank:** Review-Metriken ginn net verfollegt; Review-Laaschtverdeelung a Pull-Request-Gréisst sinn onsichtbar.
- **Niveau 2, Entwécklung:** E puer Review-Geschwindegkeetsdonnéeë existéieren aus Plattform-Standards, mä et gëtt kee Qualitéits-Guardrail an keng aktiv Gestioun vun der Reviewer-Laascht.
- **Niveau 3, Standardiséierung:** Zäit bis zur éischter Review, Pull-Request-Gréisst a Reviewer-Laascht ginn konsequent verfollegt, mat engem expliziten Qualitéits-Guardrail, gepaart géint Geschwindegkeetsverbesserungen.
- **Niveau 4, Management:** D'Reviewer-Laascht gëtt aktiv duerch Rotatioun a Wëssensaustausch nei verdeelt; Iteratiounszuel-Muster ginn um Prozessniveau amplaz um individuellen Niveau ënnersicht.
- **Niveau 5, Orchestratioun:** Review-Stuf-Metriken informéieren direkt d'Prozessinvestitioun, an d'Organisatioun kann gläichzäiteg Verbesserung souwuel vun der Review-Geschwindegkeet wéi och vun de review-verbonne Qualitéitsresultater iwwer eng nohalteg Period weisen.

## Iddie fir d'Diskussioun

1. Wat ass eis aktuell mediane Zäit bis zur éischter Review, a wou geet dës Zäit tatsächlech hin?
2. Ass eis Review-Laascht op eng kleng Zuel vu Leit konzentréiert, a wat ass d'Risiko, wann eng net verfügbar ass?
3. Hu mir jee d'Review-Geschwindegkeet op Käschte vun echter Kontroll verbessert, och onbewosst?
4. Wat ass eis median Pull-Request-Gréisst, a wéi vill méi kleng kéinten déi meescht Ännerungen realistesch sinn?
5. Behandele mir eng héich Review-Iteratiounszuel als Systemsignal oder als individuellt Uerteel?

## Wichtegst Erkenntnisser

- D'**Zäit bis zur éischter Review** ass normalerweis dee gréissten eenzegen Hiewel bannent der Review-Stuf, méi wéi d'Längt vum Review-Gespréich selwer.
- **Méi kleng Pull Requests** verbesseren souwuel d'Review-Geschwindegkeet wéi och d'Review-Grëndlechkeet gläichzäiteg.
- **Reviewer-Laaschtongläichgewiicht** ass heefeg an normalerweis onsichtbar ouni direkt Moossung; et schaaft souwuel e Flaschenhals wéi och e Burnout-Risiko.
- Paart all Review-Geschwindegkeetsmetrik mat engem expliziten **Qualitéits-Guardrail**, fir dat Gummistempel-Manipulatiounsrisiko ze fänken, dat dës Metrikfamill besonnesch ufälleg ass.
- Benotzt d'**Review-Iteratiounszuel**, fir Reibung um Systemniveau ze diagnostizéieren, net fir eenzel Auteuren oder Reviewer ze beuerteelen.

## Referenzen a weiderféierend Lektür

- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (Code-Review-Praktiken an hir Bezéiung zur Liwwerleeschtung).
- *Modern Code Review*-Fuerschung vum Alberto Bacchelli a Christian Bird (empiresch Studie vu Code-Review-Praktiken op Skala).
- *Peer Reviews in Software: A Practical Guide*, vum Karl E. Wiegers (Review-Prozessdesign a seng Ofwäiungen).
- *The Principles of Product Development Flow*, vum Donald G. Reinertsen (Batchgréisst-Iwwerleeungen, ugewannt op Pull-Request-Dimensionéierung).
