# 3.3 Leeschtungsmetriken an Outcome-Proxyen

## Iwwerbléck a Motivatioun

**Leeschtung** (Performance), dat P am SPACE (Thema 3.1), ass d'Dimensioun, déi am dacksten mat Aktivitéit verwiesselt gëtt, an genee dës Verwiesselung ze verhënneren ass de Grond, firwat dëst Thema existéiert. D'Leeschtung freet, ob d'Aarbecht vun engem Ingenieur oder engem Team tatsächlech e gutt [Resultat](https://en.wikipedia.org/wiki/Outcome_(probability)) (Outcome) produzéiert huet: e Feature, dat geliwwert gouf a geschafft huet, e System, dee zouverlässeg bliwwen ass, eng Ännerung, déi eng Geschäfts- oder Benotzermetrik an déi richteg Richtung beweegt huet. D'Aktivitéit (Thema 3.4) freet nëmmen, wéi vill Bewegung geschitt ass. Eng Equipe ka héich aktiv an niddreg performant sinn, konstant kleng Ännerunge liwweren, déi ni e Resultat beweegen, an de Géigendeel ass gläich méiglech: eng Equipe, déi selten liwwert, mä där hir Ännerunge zouverlässeg genee richteg landen.

D'Schwieregkeet mat dëser Dimensioun ass, datt d'Resultat dacks net enger eenzeger Persoun oder souguer enger eenzeger Equipe zouuerdbar ass; Softwareresultater entstinn aus Zesummenaarbecht, aus Entscheedungen, déi Méint virdrun vu Leit gemaach goufen, déi zënter bei aner Projete gewiesselt hunn, aus Maartbedingungen, déi kee Ingenieur kontrolléiert. SPACE-Fuerscher woren hei explizit: d'Leeschtung soll um System- oder Equipeniveau mat méi, konvergéierende Signaler gemooss ginn, net op eng eenzeg Zuel reduzéiert a gewëss net engem eenzelen Ingenieur an Isolatioun zougeschriwwen. Dëst Thema hëlt dës Orientéierung eescht a behandelt individuell Leeschtungszouuerdnung als eng Fal, déi aktiv ze vermeiden ass, net als Ofkierzung, déi ee hëlt, wann et bequem ass.

Fir grouss Equipë ass et dat, wat e Metrikeprogramm, dat tatsächlech Resultater verbessert, vun engem trennt, deen nëmmen siichtbar Beschäftegung belount, d'Leeschtungsmoossung richteg ze maachen. Entreprisen, déi d'Leeschtung iwwer vill Equipë vergläichen, brauchen Signaler, déi der Manipulatioun duerch rau Output-Volumen widderstoen; ëffentlech Organisatiounen, déi Technologieinvestitioun géintiwwer Iwwerwaachungsorganer justifizéieren, mussen weisen, datt d'Engineering-Opwand reell Resultater produzéiert huet, net nëmmen geliwwert Artefakten, wat genee dem Thema 1.3 säi Resultater-virum-Output-Prinzip ass, ugewannt op dës spezifesch Dimensioun.

## Grondprinzipien

- **Leeschtung moosst, ob d'Aarbecht e gutt Resultat produzéiert huet, net wéi vill Aarbecht geschitt ass.** Dat ass d'Kärënnerscheedung zur Aktivitéitsdimensioun.
- **Benotzt méi, konvergéierend Signaler, ni eng eenzeg Leeschtungszuel.** Kee eenzele Proxy ass zouverlässeg genuch, fir eleng ze stoen.
- **Moosst um Equipe- oder Systemniveau.** Individuell Resultatzouuerdnung ass normalerweis onzouverlässeg an invitéiert genee d'Manipulatioun, virun där dëst Buch duerchgängeg warnt.
- **Qualitéit ass en Deel vun der Leeschtung, kee getrennte Suerg.** Aarbecht, déi geliwwert gëtt, awer eppes anescht futti mécht, huet net wierklech gutt performt.
- **E Leeschtungssignal ouni verbonne Entscheedung ass Dekoratioun,** genee no dem allgemenge Prinzip vum Thema 1.1, ugewannt op dës Dimensioun.

## Recommandatiounen

### Verschidde konvergéierend Signaler kombinéieren, amplaz eng Leeschtungsscore

Zitt Leeschtungsbeweiser aus verschiddene Quellen: Change-Failure-Rate (Thema 2.10) an Defect-Escape-Rate (Thema 5.1) fir d'Qualitéit, Deployment-Resultater, déi un tatsächlech Feature-Adoptioun gebonne sinn (Thema 5.2), dofir ob d'Aarbecht wichteg war, a qualitativ Kollegen- oder Manager-Bewäertung vum Bäitrag vun enger Equipe zu strategesche Ziler fir Kontext, deen eng reng Metrik net erfaasse kann. Keng eenzel vun dësen ass eleng zouverlässeg; zesummen, wa se op déiselwecht Konklusioun konvergéieren, si si vill vertrauenswierdeger wéi all eenzel Zuel et kéint sinn.

### Um Equipeniveau moossen, individuellen Zouuerdnung widderstoen

Softwareresultater sinn selten d'Produkt vun der Aarbecht vun enger Persoun eleng; si entstinn aus Designentscheedungen, Review-Feedback, fréierer Aarbecht vu Leit, déi vläicht zënterhir d'Equipe verlooss hunn, a Zesummenaarbecht iwwer Grenzen hannen. E Resultat engem eenzelen Ingenieur zouzeschreiwen ass normalerweis eng falsch Präzisioun, déi dës Realitéit ignoréiert an e staarken Usporn fir Eenzel schaaft, de Kreditt ze schützen, amplaz fräi zesummenzeschaffen, genee d'Aart vun der Usporn-Verzerrung, virun där Thema 1.2 warnt.

### Qualitéit direkt an d'Definitioun vu Leeschtung ariichten

E Feature, dat pünktlech geliwwert gëtt, awer eng Welle vu Produktiounsincidenter verursaacht, huet net gutt performt, och wann eng naiv Output-eleng-Siicht et als geliwwert zielt. Baut Change-Failure-Rate, Defect-Escape-Rate a Post-Release-Incident-Donnéeë direkt an d'Aart an Weis an, wéi Dir d'Leeschtung bewäert, amplaz d'Qualitéit als getrennte, ofgekoppelte Suerg ze behandelen, déi nëmmen am Deel 4 an Deel 6 vun dësem Buch gemooss gëtt.

### Leeschtungsdonnéeë benotzen, fir Investitiouns- a Prozessentscheedungen ze informéieren, net fir individuell Ranglëschten

Déi produktiv Notzung vu Leeschtungsdonnéeë ass ze entscheeden, wou weider investéiert gëtt (eng Equipe, déi konsequent staark Resultater liwwert, verdéngt méi Ressourcen an Autonomie) a wou ze ënnersiche (eng Equipe, där hir Aarbecht konsequent net landt, verdéngt Hëllef, keng Schold, no dem diagnostesche Rahmen vum Thema 1.1). Eenzel oder Equipë kompetitiv géinteneen op Leeschtungsdonnéeë ze klasséieren invitéiert genee d'Manipulatioun a Moralschued, virun där dëst Buch warnt, a produzéiert selten besser Resultater wéi déi diagnostesch Notzung.

### Éierlech iwwer d'Zouuerdnungsgrenzen sinn, besonnesch fir Plattform- an Enabling-Equipen

Equipën, déi gedeelt Infrastruktur, interne Tools oder Plattformfäegkeeten bauen (dem Schwësterbuch `software-engineering-guide` säin Plattform-Engineering-Thema deckt dat direkt of), hunn hire Bäitrag zu Resultater dacks e puer Schrëtt vun all eenzelner clientsorientéierter Metrik ewech. Moosst d'Leeschtung vun dësen Equipën duerch hire Effekt op d'Equipë, déi se erméiglechen, d'Adoptioun vun hirer Plattform, d'Reduktioun vun der Reibung, déi vun de Konsuméierende Equipë gemellt gëtt, amplaz eng schlecht passend direkt Resultatmetrik op Aarbecht ze forcéieren, déi inherent indirekt ass.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Eng eenzeg Leeschtungsscore pro Equipe | Einfach ze presentéieren an ze vergläichen | Falsch Präzisioun; verstoppt, wéi en zougrondeliggend Signal d'Score tatsächlech gedriwwen huet |
| Verschidde konvergéierend Signaler | Méi vertrauenswierdeg, widdersteet Eenzel-Metrik-Manipulatioun | Méi schwéier a enger Zuel zesummenzefaassen; brauch méi Kontext fir d'Interpretatioun |
| Leeschtungsmoossung um Equipeniveau | Passt dozou, wéi Softwareresultater tatsächlech entstinn | Kann Froen iwwer individuell Bäitrag net direkt beäntwerten |
| Individuell Leeschtungszouuerdnung | Fillt sech méi direkt handlungsfäeg fir Reviewen un | Normalerweis eng falsch Präzisioun; staarkt Manipulatiouns- a Kredittschutz-Risiko |

D'zentral Spannung ass **Präzisioun versus Éierlechkeet**. Eng eenzeg Leeschtungszuel pro Equipe, oder nach méi schlëmm, pro Persoun, ass einfach ze vergläichen an ze klasséieren, mä dës Präzisioun ass normalerweis falsch a verstoppt reell Onsécherheet iwwer Zouuerdnung a Qualitéit hannert enger propper ausgesinnender Figur. Léist d'Spannung, andeems Dir e manner propper, méi-Signal-Bild als dat éierlecht akzeptéiert, an dem Drock vun der Direktioun oder Leeschtungsiwwerpréifungsprozesser widdersteet, et zeréck an eng eenzeg, falsch präzis Score ze kollabéieren.

## Froen fir mat Ärem Team ze diskutéieren

1. **Kombinéiert eis aktuell Leeschtungsmoossung méi konvergéierend Signaler, oder verléisst se sech op eng Zuel, déi sech präziser unfillt, wéi se tatsächlech ass?** Auditéiert alles, wat Dir momentan eng "Leeschtungsmetrik" nennt, a kontrolléiert, wéi vill onofhängeg, konvergéierend Signaler tatsächlech dran fléissen.

2. **Hu mir jee d'Leeschtung vun enger Equipe oder enger Persoun zougeschriwwen, ouni déi zesummeschaffend, equipeiwwergräifend Natur ze berécksiichtegen, wéi d'Resultat tatsächlech zoustane koum?** Wielt eng rezent Erfollegsgeschicht a verfollegt, wéi vill dovun vu Leit, Entscheedungen oder fréierer Aarbecht ausserhalb vun der gutgeschriwwener Equipe oder Persoun ofhänkt.

3. **Enthält eis Leeschtungsmoossung d'Qualitéit, oder nëmmen d'Liwwergeschwindegkeet an de Output-Volumen?** E geliwwert Feature, dat spéider bedeitend Produktiounsincidenter verursaacht huet, sollt net als héich Leeschtung scoren; kontrolléiert, ob Är aktuell Moossung dëse Fall tatsächlech géif erwëschen.

4. **Wéi moosse mir d'Leeschtung vu Plattform- oder Enabling-Equipen, där hire Bäitrag zu Resultater indirekt ass?** Wann déi éierlech Äntwert "mir moossen et net, gutt" ass, ass dës Lück et wäert, direkt genannt an adresséiert ze ginn, amplaz dës Equipen effektiv ongemooss oder ongerecht géint clientsorientéiert Resultatmetriken ze moossen, déi net zu hirer Aarbecht passen.

5. **Gouf Leeschtungsdonnéeë jee benotzt, fir Eenzel kompetitiv géinteneen ze klasséieren, formell oder informell?** Dës Dréft, ähnlech wéi d'Zefriddenheetsdonnéeë-Risiko am Thema 3.2, schued souwuel der Éierlechkeet vun den Donnéeën wéi och dem Wëllen vum Team, oppen zesummenzeschaffen.

6. **Wann eis konvergéierend Signaler net iwwereneestëmmen, héich Liwwergeschwindegkeet awer klammend Defektrate zum Beispill, wat schléissen mir dann, an handhabt eise Prozess dës Meenungsverschiddenheet gutt?** Meenungsverschiddenheet tëscht Signaler ass selwer wäertvoll Informatioun; diskutéiert, ob Äert Team se aktuell als Rausch behandelt, deen ignoréiert gëtt, oder als e richtege Befund, deen ënnersicht ze ginn verdéngt.

## Sekteure-Perspektiv

**Startup.** D'Leeschtung ass normalerweis direkt siichtbar: huet d'Feature geschafft, hunn d'Clienten et ugeholl, huet sech d'Metrik beweegt. Formell Méi-Signal-Moossung ass op dëser Skala dacks onnéideg; d'Risiko ass amplaz, Erfolleg oder Versoen ze séier enger Persoun zouzeschreiwen an engem séier beweegten, héich zesummeschaffenden klenge Team, wou Kreditt a Schold selten nëmmen enger eenzeger Persoun gehéieren.

**Kleng Entreprise.** Kombinéiert déi Liwwer- a Qualitéitsdonnéeën, déi Dir schonn hutt (Thema 2.10, Thema 5.1), mat direktem, éierlechem Gespréich doriwwer, ob rezent Aarbecht dem Geschäft tatsächlech gehollef huet, amplaz formell Méi-Signal-Instrumentéierung opzebauen, déi Dir net ënnerhale kënnt.

**Grouss Entreprise.** Hei verdéngt d'Disziplin vun der Equipeniveau-, Méi-Signal-Moossung hir Investitioun, well den Drock, d'Leeschtung op eng eenzeg vergläichbar Zuel iwwer Dosende vun Equipë ze reduzéieren, hei am stäerksten ass, an de Schued vun der falscher Präzisioun sech iwwer d'Ressourceentscheedunge vun der ganzer Organisatioun verstäerkt. Widdersteet dësem Drock explizit a baut de Méi-Signal-Fall dofir, firwat et wichteg ass.

**Ëffentlech Verwaltung.** Ze weisen, datt Engineering-Investitioun reell Resultater produzéiert huet, net nëmmen geliwwert Artefakten, ass dacks déi zentral Fro, déi en Iwwerwaachungsorgan stellt. Méi-Signal-Leeschtungsmoossung, explizit un Resultatmetriken (Thema 5.3) amplaz un reng Liwwer-Proxyen gebonnen, gëtt eng vill méi staark, verdeedegbar Äntwert wéi eng Aktivitéits- oder Liwwerzuel eleng.

## Beispiller

**Grouss Entreprise.** D'Direktioun vun enger Retail-Technologiefirma hat Engineering-Equipë informell no ofgeschloss Story Points pro Sprint klasséiert, a se als Leeschtungsproxy behandelt. Nom Ugeholl vun engem Méi-Signal-Usaz, deen Liwwerdonnéeën, Change-Failure-Rate a Post-Release-Feature-Adoptioun kombinéiert, huet d'Direktioun festgestallt, datt d'Equipe mat der héchster Story-Point-Ofschlossquote déi niddregst Feature-Adoptiounsquote an der Firma haten: si hunn séier geliwwert, mä Saachen gebaut, déi Clienten net benotzt hunn. D'Roadmap-Prioritéite vun där Equipe op Basis vum méi vollstännege Leeschtungsbild nei ze verdeelen, amplaz op Basis vun der irreféierender Eenzel-Zuel-Ranglëscht, huet bedeitend Engineering-Kapazitéit bannent engem Quartal op méi impaktvoll Aarbecht ëmgeleet.

**Ëffentlech Verwaltung.** De Engineering-Programm vun enger nationaler Steieragence huet e Iwwerwaachungskomitee musse beweisen, datt eng grouss Systeminvestitioun d'Leeschtung verbessert hat, net nëmmen den ofgemaachte Ëmfang geliwwert. Amplaz eleng Story-Point- oder Meilesteen-Ofschloss ze mellen, huet de Programm e konvergéierend Set vu Signaler presentéiert: reduzéiert Veraarbechtungsfeelerquote, reduzéiert mediane Veraarbechtungszäit an eng méi héich erfollegräich Selbstservice-Ofschlossquote, all un déi spezifesch geliwwert Systemkomponente gebonnen. D'Méi-Signal-, resultatverbonne Presentatioun huet dem Komitee seng Kontroll op eng Aart zefridden gestallt, wéi e einfache "pünktlech geliwwert"-Rapport vun engem fréiere Programm d'Joer drop net geschafft hat.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Moossung vun der Leeschtung duerch konvergéierend, resultatverbonne Signaler amplaz eng Eenzel-Zuel mat falscher Präzisioun sinn besser Ressourceentscheedungen: eng Organisatioun, déi gesäit, wéi eng Equipë hir Aarbecht wierklech Resultater beweegt, ka weider do investéieren, wou et zielt, an do ënnersiche, wou et net, amplaz déi Equipe ze belounen, déi zoufälleg am beschäftegsten ausgesäit. D'Retail-Beispill hei driwwer ass typesch: eng irreféierend Eenzel-Zuel-Ranglëscht huet d'Investitiounsopmierksamkeet vun do ewechgeleet, wou se tatsächlech gehollef hätt.

D'Gesamtbesëtzkäschte (TCO) si méi héich wéi bei engem Eenzel-Metrik-Usaz, well et verlaangt, Donnéeë aus verschiddene Quellen (Liwwerung, Qualitéit, Resultat) ze kombinéieren an dem organisatoresche Drock ze widderstoen, d'Bild zeréck an eng vergläichbar Zuel ze kollabéieren. Dës Käschte si et wäert ze bezuelen, well d'Alternativ, eng falsch präzis Eenzel-Score, d'Ressourceentscheedungen aktiv irreféiert, déi d'Leeschtungsdonnéeë informéiere sollen.

## Anti-Musteren a Falen

- **Aktivitéit mat Leeschtung verwiesselen:** dee heefegste Feeler, dee dës Dimensioun spezifesch designt ass, ze verhënneren.
- **Individuell Leeschtungszouuerdnung fir zesummeschaffend, equipeiwwergräifend Resultater:** normalerweis eng falsch Präzisioun, déi d'Zesummenaarbecht decouragéiert.
- **Qualitéit aus der Definitioun vu Leeschtung ausschléissen:** belount Aarbecht, déi geliwwert gëtt, awer eppes anescht futti mécht.
- **Eng direkt Resultatmetrik op Plattform- oder Enabling-Equipen forcéieren:** moosst dat Falscht fir Aarbecht, déi inherent indirekt ass.
- **Verschidde konvergéierend Signaler ënner organisatoreschem Drock zeréck an eng falsch präzis Zuel kollabéieren:** verléiert d'Éierlechkeet, déi de Méi-Signal-Usaz solle bidden.
- **Leeschtungsdonnéeë benotzen, fir Eenzel kompetitiv ze klasséieren:** schued souwuel der Donnéeë-Éierlechkeet wéi och der Equipe-Zesummenaarbecht.

## Reifegradmodell

- **Niveau 1, Ufank:** Leeschtung gëtt mat Aktivitéit oder Output-Volumen verwiesselt, mat enger eenzeger, net iwwerpréifter Zuel gemooss.
- **Niveau 2, Entwécklung:** E puer Qualitéitssignaler ginn niewent dem Output berécksiichtegt, mä et gëtt keen konsequent Méi-Signal-Usaz, an individuell Zouuerdnung geschitt nach informell.
- **Niveau 3, Standardiséierung:** Leeschtung gëtt um Equipeniveau mat verschiddene, konvergéierende Signaler, Qualitéit abegraff, konsequent organisatiounswäit gemooss.
- **Niveau 4, Management:** Meenungsverschiddenheet tëscht konvergéierende Signaler gëtt aktiv ënnersicht; Plattform- an Enabling-Equipë hunn passend indirekt Leeschtungsmoossunge, déi zu hirer tatsächlecher Aarbecht passen.
- **Niveau 5, Orchestratioun:** Leeschtungsdonnéeë informéieren direkt Ressourcen- an Investitiounsentscheedungen, an d'Organisatioun kann op spezifesch Ëmverdeelungsentscheedunge weisen, déi e Méi-Signal-Bléck erméiglecht huet an e Eenzel-Zuel-Bléck verpasst hätt.

## Iddie fir d'Diskussioun

1. Wéi eng eenzeg Zuel benotze mir aktuell als Leeschtungsproxy, déi mir zugonschte vun engem konvergéierende Set solle pensionéieren?
2. Hu mir jee e Resultat dem falsche Team oder der falscher Persoun zougeschriwwen, well d'Zouuerdnung onkloer war?
3. Wéi moosse mir aktuell d'Leeschtung vun enger Plattform- oder Enabling-Equipe?
4. Wéi géif et ausgesinn, wann eis konvergéierend Signaler d'nächst Quartal géinteneen net iwwerenee stëmmen?
5. Wou huet eng Story-Point- oder Liwwerzuel-Ranglëscht eis Investitiounsopmierksamkeet falsch geleet?

## Wichtegst Erkenntnisser

- Leeschtung moosst, ob d'Aarbecht e **gutt Resultat** produzéiert huet, net wéi vill Bewegung geschitt ass; verwiesselt et net mat Aktivitéit (Thema 3.4).
- Benotzt **verschidde, konvergéierend Signaler**, ni eng eenzeg Leeschtungszuel, a sidd skeptesch géintiwwer falscher Präzisioun.
- Moosst um **Equipe- oder Systemniveau**; individuell Resultatzouuerdnung ass normalerweis onzouverlässeg a schued der Zesummenaarbecht.
- **Qualitéit ass en Deel vun der Leeschtung**, kee getrennte, ofgekoppelte Suerg.
- Gitt Plattform- an Enabling-Equipen **passend indirekt** Leeschtungsmoossunge, amplaz eng schlecht passend direkt Resultatmetrik op hir Aarbecht ze forcéieren.

## Referenzen a weiderféierend Lektür

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (resultatbaséiert Leeschtungsmoossung).
- *Team Topologies*, vum Matthew Skelton a Manuel Pais (Plattform- an Enabling-Equipestrukturen a wéi hire Bäitrag gemooss gëtt).
- *Measuring and Managing Performance in Organizations*, vum Robert D. Austin (d'Risike vu Leeschtungsmetriken mat falscher Präzisioun).
