# 7.1 De Paradigmewiessel vun der generativer KI

## Iwwerbléck a Motivatioun

Fir de gréissten Deel vun der Geschicht vum Software-Engineering war Code schreiwen lues an opwänneg genuch, datt rauen Output-Volumen, geschriwwen Zeilen, gemaachte Commits, geliwwert Features, op d'mannst lues mat wierkleche Efforten an, onperfekt, mat wierklechem Wäert korréliert huet. Dës Korrelatioun war ni perfekt, Thema 3.4 huet en ganzt Thema dofir gewidmet, firwat Aktivitéitsmetriken och an enger Pre-KI-Welt a Irrtum féieren, mä si war staark genuch, datt vill Organisatioune Metrikprogrammer op der implizit Unhuelen opgebaut hunn, datt méi produzéierte Code allgemeng méi gedoen Aarbecht bedeit. [Generativ KI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence)-Coding-Assistenten hunn dës Unhuelen entscheedend gebrach: en Tool ka mëttlerweil bannent Sekonnen, zu engem Bruchdeel vun de fréiere Käschten, e grousst, plausibel ausgesinnend Volumen u Code produzéieren, an dëst Volumen seet eleng bal näischt doriwwer, ob de resultéierende Code funktionéiert, ënnerhaltbar ass oder iergendeen wierkleche Zweck erfëllt.

Dem Thema seng Kärbehaaptung ass, datt dëst e Paradigmewiessel ass, keng inkremental Tooling-Ännerung. E Paradigmewiessel ännert, wat Är existent Instrumenter tatsächlech moossen, net nëmmen, wéi eng Wäerter se mellen. E Tachometer moosst nach ëmmer d'Vitesse, nodeems ee de Motor vun engem Auto ännert; e puer vun de Metriken vun dësem Buch iwwerliewen dësen Iwwergang net esou propper. Deployment-Frequenz (Thema 2.10) ka klammen, well KI wierklech wäertvoll Aarbecht beschleunegt huet, oder well KI et trivial einfach gemaach huet, vill kleng Ännerungen mat wéinege Wäert ze generéieren; d'Zuel eleng kann déi zwee net méi ënnerscheeden, op eng Aart, wéi se et virdru, mat gebierender Virsiicht, meeschtens konnt. Déiselwecht Logik gëllt mat nach méi Kraaft fir rau Commit-Zuelen, Codezeilen a Pull-Request-Volumen, déi all Thema 3.4 schonn als individuell Metriken gewarnt huet, elo verstäerkt zu engem Risiko, dat och um Team- an Organisatiounsniveau relevant ass.

Fir grouss Equipë ass dës Verréckelung méi séier ukomm, wéi déi meescht Organisatioune vun hirer Moossungspraxis unpassen konnten, an d'Lück tëscht Adoptiounsgeschwindegkeet a Moossungsupassung ass dat, wou dem Deel säi richtegt Risiko läit. Entreprisen, déi weider Pre-KI-Zäitalter-Aktivitéitsmetriken ouni Upassung mellen, riskéieren, eng Metrik ze fieren, déi roueg opgehalen huet, mat Wäert ze korréléieren; ëffentlech Organisatiounen, déi KI-Tooling-Investitioun evaluéieren, brauche e kloert Verständnis dovun, wéi eng Metriken vertrauenswierdeg bleiwen a wéi eng net méi, ier se sech op Beschaffungs- oder Politikentscheedunge festleeën, déi op veralte Moossungsunhuelen opbauen.

## Grondprinzipien

- **Dëst ass e Paradigmewiessel dovunner, wat Metriken moossen, keng inkremental Ännerung.** E puer existent Metriken hunn roueg opgehalen, dat ze bedeiten, wat se fréier bedeit hunn.
- **Output-Volumen war ni e zouverléissege Proxy fir Wäert, a gouf elo aktiv onzouverlässeg.** Dem Thema 3.4 seng Warnung war ëmmer richteg; dës Verréckelung mécht et vill méi deier, se ze ignoréieren.
- **D'Lück tëscht KI-Adoptiounsgeschwindegkeet a Moossungsupassungsgeschwindegkeet ass dat richtegt Risiko.** Organisatioune adoptéieren d'Tooling méi séier, wéi se hir Metriken iwwerdenken.
- **Net all Metrik an dësem Buch ass gläich betraff.** Resultatmetriken (Deel 5) sinn vill resilient géint dës Verréckelung wéi Aktivitéits- an rau Outputmetriken.
- **Dës Verréckelung ass industriewäit a lafend, keng eemoleg Upassung.** Erwaart weider Ännerungen, wann d'Tooling a seng Adoptiounsmuster sech weider entwéckelen.

## Recommandatiounen

### Äre bestehende Metrikset explizit op KI-Zäitalter-Validitéit auditéieren

Gitt Äert aktuellt Dashboard duerch a frot fir all Metrik direkt: géif eng Equipe, déi KI-Ënnerstëtzung staark notzt, awer net méi wierklechen Wäert wéi virdru produzéiert, en verbesserte Wäert op dëser Metrik weisen. Aktivitéitszuelen, Commit-Frequenz a rau Deployment-Frequenz (ouni gepaarte Stabilitéits-Guardrail, Thema 2.10) si am meeschten exponéiert. Resultatmetriken aus dem Deel 5, Entkomm-Defekter-Rate, Feature-Adoptioun, Geschäftsresultater, sinn vergläichsweis resilient, well se dat tatsächlecht Resultat moossen, net de Volumen vun der Aktivitéit, déi et produzéiert huet.

### Deployment-Frequenz a Lead Time spezifesch mat erhéngter Guardrail-Opmierksamkeet nei ënnersichen

Thema 2.10 huet scho virun Ersatzmanipulatioun gewarnt, sënnvoll Aarbecht a trivial Deploys opzedeelen, fir d'Zuel opzeblosen. Generativ KI mécht dëst spezifescht Manipulatiounsmuster dramatesch méi bëlleg a méi einfach ze produzéieren, souguer ongewollt, well KI-ënnerstëtzt trivial Ännerunge mëttlerweil bal gratis ze generéiere sinn. Zitt Är Change-Failure-Rate-Guardrail (Thema 2.10) spezifesch proportional dozou un, wéi staark eng Equipe KI-ënnerstëtzt Entwécklung adoptéiert huet, a kuckt d'Trenden vun der Deploy-Gréisst nach méi genau wéi virdru.

### Code-Review-Kapazitéit als neie, kriteschen Flaschenhals behandelen

Wann KI-Ënnerstëtzung de Volumen vum Code, dee fir Review proposéiert gëtt, dramatesch erhéicht, gëtt d'Review-Stuf (Thema 2.9), déi schonn dacks de gréisste Wartezäit-Bäitrag an der Delivery-Pipeline ass, eng nach méi schaarf Aschränkung. E Reviewer, dee gefrot gëtt, e vill méi héije Volumen u KI-generéiertem Code am selwechte Tempo wéi virdru ze evaluéieren, wäert zwangsleefeg entweder d'Pipeline verlangsamen oder d'Review-Déift reduzéieren, genee dat Rubber-Stamp-Risiko, viru deem Thema 2.9 scho gewarnt huet, elo ënner wesentlech méi groussem Drock. Iwwerwaacht d'Review-Déift a Qualitéits-Guardrails mat erhéngter Opmierksamkeet, wann de Volumen u KI-generéiertem Code klëmmt.

### Net unhuelen, datt KI-generéierten Code dat selwecht Defektprofil wéi vu Mënsche geschriwwenen Code huet

Fréi Beweiser a Praktikererfahrung suggeréieren, datt KI-generéierten Code en anert Defektprofil wéi vu Mënsche geschriwwenen Code ka hunn: plausibel ausgesinn, awer subtil falsch Logik, selbstbewosst generéiert, awer inkorrekt Handhabung vu Randfäll, oder Code, deen eng oberflächlech Review passéiert, well en idiomatesch a vernünfteg ausgesäit, awer net tatsächlech mat wierklechem Verständnis vum spezifesche Kontext vum System duerchduecht gouf. Behandelt dat als Hypothese, déi et wäert ass, aktiv géint Är eege Entkomm-Defekter-Donnéeën (Thema 5.1) ze testen, andeems Dir Defekter dovunner markéiert, ob de Ursprongscode substantiell KI-generéiert war, amplaz unzehuelen, datt déi historesch Defektraten-Bezéiungen, ronderëm déi Är Organisatioun hir Qualitéitspraktike gebaut huet, onverännert nach ëmmer gëllen.

### Äre Metrik-Charter a Gouvernance-Prozess explizit fir dës Verréckelung aktualiséieren

Am Anschloss un dem Thema 1.4 seng Gouvernance-Disziplin, loosst dës Verréckelung net passiv mat Ärem Metrikprogramm geschéien. Iwwerpréift Äre Metrik-Charter explizit nei a benennt, wéi eng Metriken nei Guardrails brauchen, wéi eng pensionéiert ginn a wéi eng vertrauenswierdeg bleiwen, als bewosst Gouvernance-Entscheedung amplaz als net hannerfrote Dréft. Dokumentéiert d'Begrënnung, well dëst genee déi Aart definitorescher a kontextueller Verréckelung ass, viru där Thema 1.4 warnt, datt se soss roueg geschéie kann a just vill méi spéit entdeckt gëtt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Pre-KI-Metriken onverännert weider mellen | Keng Stéierung, vertraut Berichterstattung | Riskéiert, Metriken ze fieren, déi roueg opgehalen hunn, mat Wäert ze korréléieren |
| Voll Metrikset-Audit a bewosst Iwwerschaffung | Stellt vertrauenswierdeg Moossung erëm hier | Brauch reellen analyteschen Opwand a Changemanagement |
| Aktivitéits- an Outputmetriken komplett opginn | Entfernt dat am meeschte exponéiert Risiko direkt | Verléiert e puer legitim nëtzlecht Kontextsignal (Thema 3.4 senger Viraussetzung) |
| Guardrails verschäerfen ouni voll Audit | Méi séier ëmzesetzen | Verpasst vläicht Metriken, där hir Exposition manner offensichtlech ass wéi déi kloersten Fäll |

D'zentral Spannung ass **Moossungskontinuitéit versus Moossungsvalidatioun**. Organisatioune preferéieren verständlech, vertraut Metriken op vertraut Aart ze mellen, well d'Ännere vun engem Metrikprogramm reell organisatoresch Käschten a Stéierung huet. Awer eng Metrik weider ze mellen, déi roueg opgehalen huet, dat ze moossen, wat se fréier gemooss huet, ass méi schlëmm wéi Stéierung, et ass aktiv Irrefouerung. Léist d'Spannung, andeems Dir dëst als genee déi Aart bewosst, dokumentéiert Gouvernance-Ännerung behandelt, déi Thema 1.4 beschreift, kuerzfristeg stéierend, mä noutwendeg, fir d'Metriken vun der Organisatioun éierlech ze halen.

## Froen fir mat Ärem Team ze diskutéieren

1. **Géif fir all Metrik op eisem Dashboard eng Equipe, déi KI-Ënnerstëtzung staark notzt, awer net méi wierklechen Wäert produzéiert, e verbesserte Wäert weisen?** Gitt är Metriken explizit mat dësem Test duerch; déi, déi en net bestoen, sinn Är prioritärste Kandidate fir iwwerschafft Guardrails oder Pensionéierung.

2. **Ass eis Deployment-Frequenz oder eise Commit-Volumen geklommen, zënter mir KI-Coding-Ënnerstëtzung adoptéiert hunn, a hu mir kontrolléiert, ob d'Change-Failure-Rate oder d'Defektrate sech entspriechend beweegt hunn?** Zitt déi tatsächlech gepaart Donnéeën, amplaz entweder en positivt oder negativt Resultat unzehuelen.

3. **Hält eis Code-Review-Kapazitéit Schrëtt mat all Erhéijung vum KI-ënnerstëtzte Code-Volumen, oder erodéiert d'Review-Déift roueg ënner erhéngtem Drock?** Kontrolléiert Review-Stuf-Metriken (Thema 2.9) spezifesch op Zeeche vun engem verschäerften Rubber-Stamp-Risiko.

4. **Markéiere mir Defekter dovunner, ob de Ursprongscode substantiell KI-generéiert war, a wann jo, wat weist dës Donnéeën bis elo?** Wann Dir dat aktuell net markéiert, diskutéiert, wat et bräicht, fir unzefänken, well dës Donnéeë direkt relevant dofir sinn, ob Är historesch Qualitéitsunhuelen nach ëmmer gëllen.

5. **Hu mir eise Metrik-Charter (Thema 1.4) am Liicht vun dëser Verréckelung bewosst nei iwwerpréift, oder ass eis Moossungspraxis einfach onverännert weidergaangen?** Wann déi éierlech Äntwert dat Lescht ass, ass dës Lück genee dat, wat dëst Thema empfeelt, als éischt zouzemaachen.

6. **Wéi géif et ausgesinn, wann eis Organisatioun vun dëser Verréckelung kal erwëscht géif, andeems se eng Metrik fiert, déi schonn opgehalen hat, dat ze bedeiten, wat mir geduecht hunn?** Dëst konkret, liicht onbequemt Gedankenexperiment hëlleft, den Audit ze motivéieren, deen dëst Thema recommandéiert, ier, net nodeems, dëst Szenario tatsächlech geschitt.

## Sekteure-Perspektiv

**Startup.** Séier KI-Tool-Adoptioun ass heefeg an dacks e wierklechen Wettbewerbsvirdeel, awer déiselwecht Geschwindegkeet, déi d'Adoptioun attraktiv mécht, mécht ongepréiften Metrik-Dréft méi wahrscheinlech. Baut d'Gewunnecht op, Resultatmetriken (Deel 5) niewent all Effizienzgewënn ze kontrolléieren, déi Dir vun der KI-Adoptioun mellt, amplaz nëmmen Geschwindegkeetsverbesserungen ze mellen.

**Kleng Entreprise.** KI-Coding-Ënnerstëtzung kann d'Kapazitéit vun enger klenger Equipe sënnvoll erweideren, awer widdersteet der Versuchung, rau Outputzougewënn als eendeitegen Erfolleg ze mellen, ouni Qualitéits-Guardrails ze kontrolléieren; eng kleng Equipe huet manner Kapazitéit, e net entdeckt Qualitéitsproblem ze absorbéieren, wéi eng méi grouss Organisatioun mat méi Redundanz.

**Grouss Entreprise.** D'Skala vun dësem Risiko verstäerkt sech hei wesentlech, well KI-Adoptioun iwwer Dosende oder Honnerte vun Equipë gläichzäiteg d'Metrikvaliditéit organisatiounswäit verréckele kann, ier eng eenzeg Equipe d'Muster lokal bemierkt. Féiert den Metrikset-Audit, deen dëst Thema recommandéiert, um organisatoreschen Niveau duerch, net nëmmen Equipe fir Equipe, an aktualiséiert d'Gouvernance (Thema 1.4) zentral an explizit.

**Ëffentlech Verwaltung.** Organisatioune vum ëffentleche Sekteur adoptéieren nei Technologie dacks virsiichteger, awer d'Metriken a Benchmarks, déi benotzt ginn, fir ëffentlech Technologieprogrammer ze evaluéieren, sinn dacks aus Industriedonnéeë vum Privatsekteur geholl oder dergéint verglach, déi selwer ënner deemselwechten Drock verréckelen. Versteet explizit, wéi eng Industrie-Benchmarks, géint déi Dir vergläicht, vun dëser Verréckelung betraff sinn, ier Dir se benotzt, fir Erwaardungen ze setzen oder Leeschtung ze evaluéieren.

## Beispiller

**Grouss Entreprise.** D'Engineering-Direktioun vun enger Financial-Technology-Firma huet bemierkt, datt d'Deployment-Frequenz an den zwee Quartaler no der breeder Adoptioun vum KI-Coding-Assistent ëm bal 40 % geklommen ass, an huet dat ufanks als eendeiteg Produktivitéitsgewënn an enger Presentatioun virum Verwaltungsrot gemellt. Eng méi suergfälteg Follow-up-Analyse, ausgeléist duerch d'Fro vun engem skeptesche Verwaltungsratsmember, ob d'Qualitéit kontrolléiert gouf, huet fonnt, datt d'Change-Failure-Rate bal am Gläichschrëtt mat der Deployment-Frequenz geklommen war, wat de scheinbare Gewënn komplett kompenséiert huet, soubal déi gepaart Stabilitéitsmetrik tatsächlech ënnersicht gouf. Dem Betrib säi iwwerschafften Reporting presentéiert Deployment-Frequenz a Change-Failure-Rate elo explizit zesummen, wann och ëmmer KI-ënnerstëtzt Produktivitéitsbehaaptunge gemaach ginn, a vermeit déi fréier, bal ëffentlech, irrefouerend Behaaptung.

**Ëffentlech Verwaltung.** Eng IT-Ofdeelung vun enger Staatsregierung, déi KI-Coding-Ënnerstëtzung fir en Deel vun hiren Engineering-Equipë pilotéiert huet, huet festgestallt, datt de rauen Code-Output pro Ingenieur wesentlech geklommen ass, eng Zuel, déi ufanks favorabel an engem internen Pilot-Review zitéiert gouf. Eng méi genau Analyse, ausgeléist duerch d'Integratioun vun der Orientéierung vun dësem Buch an de Evaluatiounsrahmen vun der Ofdeelung, huet d'Entkomm-Defekter-Rate fir KI-ënnerstëtzt versus net-KI-ënnerstëtzt Aarbecht spezifesch ënnersicht a bescheiden erhéicht Defektrate an der KI-ënnerstëtzter Kohort fonnt, konzentréiert op d'Handhabung vu Randfäll fir ongewéinlech Bierger-Ëmstänn, déi d'KI-Tooling wärend dem Training net ausgesat war. Dës Erkenntnis huet de Pilot net gestoppt, huet awer zu enger spezifescher, geziilter Erhéijung vun der Review-Rigueur fir KI-ënnerstëtzt Ännerungen gefouert, déi Eligibilitéits-Randfall-Logik beréieren, an huet dat tatsächlecht Risiko adresséiert, dat d'rau Outputmetrik eleng ni opgedeckt hätt.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vum proaktive Duerchféiere vun dësem Audit ass d'Vermeidung vun enger ëffentlecher oder Verwaltungsrot-Blamage, well eng Metrik gemellt gouf, déi sech ënner Kontroll als näischt Reelles moossend erausstellt, genee dat Szenario, dat d'Financial-Technology-Beispill hei driwwer bal produzéiert huet. Eng Organisatioun, déi dëser Verréckelung viraus ass, behält d'Glafwürdegkeet bei hire Stakeholder; eng, déi erwëscht gëtt, wéi se eng huel Metrik mellt, bezilt reell, a gréisstendeels vermeidbar Reputatiounskäschten.

D'Gesamtbesëtzkäschte (TCO) sinn den analytesche Opwand, fir de bestehende Metrikset ze auditéieren, Guardrails ze verschäerfen an d'Gouvernance-Dokumentatioun ze aktualiséieren, eng eemoleg, moderat Investitioun am Verglach zum lafende Risiko, Metriken weider ze mellen, déi roueg opgehalen hunn, dat ze moossen, wat se behaapten. Dës Käschte sinn och op méi niddregem Niveau widderhuelend, well dës Verréckelung lafend ass, keen eemolegt Evenement, a periodesch Neiaudit, wann d'Tooling an d'Adoptiounsmuster sech weider entwéckelen, eng vernünfteg, permanent Ergänzung zum Gouvernance-Rhythmus vun de Metriken ass.

## Anti-Musteren a Falen

- **Pre-KI-Zäitalter-Aktivitéitsmetriken onverännert an onkritesch weider mellen:** riskéiert, eng Metrik ze fieren, déi roueg opgehalen huet, mat wierklechem Wäert ze korréléieren.
- **Zouwuess vun der Deployment-Frequenz oder vum Output-Volumen ouni gepaart Stabilitéits-Guardrail mellen:** widderhëlt dem Thema 2.10 seng Warnung mat wesentlech méi héijen Asätz ënner KI-ënnerstëtzter Entwécklung.
- **Unhuelen, datt KI-generéierten Code dat selwecht Defektprofil wéi vu Mënsche geschriwwenen Code huet, ouni ze kontrolléieren:** eng ongepréift Unhuelen, déi aktiv falsch ka sinn.
- **D'Review-Déift roueg ënner erhéngtem KI-generéiertem Code-Volumen erodéieren loossen:** dat Rubber-Stamp-Risiko aus dem Thema 2.9, verschäerft.
- **Dës Verréckelung als eemoleg Upassung amplaz als lafend Suerg behandelen:** d'Tooling a seng Adoptiounsmuster entwéckele sech weider, an d'Moossungspraxis muss Schrëtt halen.
- **Géint Industrie-Benchmarks vergläichen, ouni ze verstoen, ob dës Benchmarks selwer ënner deemselwechten Drock verréckelt hunn:** riskéiert e falscht Gefill vu relativer Leeschtung.

## Reifegradmodell

- **Niveau 1, Ufank:** Pre-KI-Zäitalter-Metriken ginn onverännert gemellt, ouni Bewosstsinn, datt KI-Adoptioun hir Validitéit beaflosst huet.
- **Niveau 2, Entwécklung:** E gewëssent Bewosstsinn vun der Verréckelung existéiert, awer kee systematesche Audit vum bestehende Metrikset gouf duerchgefouert.
- **Niveau 3, Standardiséierung:** E voll Metrikset-Audit gouf duerchgefouert, mat verschäerften Guardrails a Metriken, déi als betraff oder resilient dokumentéiert sinn, organisatiounswäit.
- **Niveau 4, Management:** Defekter a Qualitéitsresultater ginn aktiv no KI-Ënnerstëtzungsniveau markéiert a verfollegt, fir ze testen, net unzehuelen, datt déi historesch Qualitéitsbezéiunge vun der Organisatioun nach ëmmer gëllen.
- **Niveau 5, Orchestratioun:** D'Organisatioun huet eng reif, lafend Praxis, hir Metriken nei ze ënnersichen, wann d'KI-Tooling an d'Adoptiounsmuster sech weider entwéckelen, a kann op spezifesch Gouvernance-Entscheedunge weisen, déi proaktiv als Äntwert op dës Verréckelung getraff goufen, amplaz reaktiv, nodeems e Problem opgetaucht ass.

## Iddie fir d'Diskussioun

1. Wéi eng vun eise aktuelle Metriken géif eng Equipe am meeschte flatéiere, déi KI-Ënnerstëtzung staark notzt, awer net méi wierklechen Wäert produzéiert?
2. Ass eis Deployment-Frequenz zënter der KI-Adoptioun geklommen, an huet d'Change-Failure-Rate sech domat beweegt?
3. Markéiere mir Qualitéitsresultater no KI-Ënnerstëtzungsniveau, a wat géifen dës Donnéeë weisen?
4. Hält eis Review-Kapazitéit Schrëtt mat all Erhéijung vum KI-generéierte Code-Volumen?
5. Géint wéi eng Industrie-Benchmark vergläiche mir eis aktuell, an huet se sech selwer ënner dësem Drock verréckelt?

## Wichtegst Erkenntnisser

- Generativ KI ass e **Paradigmewiessel dovunner, wat e puer existent Metriken moossen**, keng inkremental Tooling-Ännerung; e puer Metriken hunn roueg opgehalen, dat ze bedeiten, wat se fréier bedeit hunn.
- **Aktivitéits- a rau Outputmetriken si am meeschten exponéiert**; Resultatmetriken (Deel 5) si vergläichsweis resilient.
- **Verschäerft Guardrails, besonnesch d'Change-Failure-Rate,** proportional zur Adoptioun vun KI-ënnerstëtzter Entwécklung.
- **Testet, anstatt unzehuelen,** ob KI-generéierten Code en anert Defektprofil wéi vu Mënsche geschriwwenen Code huet, mat markéierten Entkomm-Defekter-Donnéeën.
- Behandelt dat als **lafend, net eemoleg, Gouvernance-Suerg** (Thema 1.4), well d'Tooling a seng Adoptiounsmuster sech weider entwéckelen.

## Referenzen a weiderféierend Lektür

- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (d'resultatbaséiert Moossungsgrondlag, déi dëst Thema argumentéiert, datt se ënner dëser Verréckelung méi, net manner, wichteg gëtt).
- GitHub seng Fuerschung iwwer KI-Pair-Programming an Entwéckler-Produktivitéit (Industriefuerschung iwwer déi moossbar Effekter vun KI-ënnerstëtzter Entwécklung).
- Dem Google Cloud säin DevOps Research and Assessment-Programm, [dora.dev](https://dora.dev/) (lafend State-of-DevOps-Fuerschung, déi an de leschte Joren KI-Adoptiounsbefunde enthält).
- *The Tyranny of Metrics*, vum Jerry Z. Muller (de generelle Fall fir Skepsis géint volumebaséiert Metriken, direkt relevant, wann Output-Volumen bëlleg gëtt).
