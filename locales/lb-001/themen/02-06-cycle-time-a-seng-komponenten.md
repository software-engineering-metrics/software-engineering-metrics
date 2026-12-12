# 2.6 Cycle Time a seng Komponenten

## Iwwerbléck a Motivatioun

**Cycle Time** ass déi intern Opdeelung vun der Flow Time (Thema 2.4) vun enger Ännerung a seng bestanddeelend Engineering-Stadien: Codéierungszäit, Review-Zäit, Testzäit an Deploy-Zäit, heiansdo weider opgedeelt a Pickup-Zäit (wéi laang eng Ännerung waart, ier iergendeen ufänkt, dru ze schaffen) an aktiv Zäit (wéi laang et dauert, wann een eemol ufänkt). Wou d'Flow Time Iech eng eenzeg Zuel dofir gëtt, wéi laang eng Ännerung End-zu-End duerch de ganze Wäertstroum brauch, seet [Cycle Time](https://en.wikipedia.org/wiki/Cycle_time) Iech, wou dës Zäit tatsächlech higeet, soubal se bei der Engineering ukënnt, dat ass déi diagnostesch Schicht, déi Thema 2.4 versprach huet, datt se ënner senger eegener Zesummefaassungszuel läit.

Dës Ënnerscheedung ass wichteg, well "d'Lead Time ass ze laang" eleng net handlungsfäeg ass. Eng Equipe, där hir Lead Time vun der Codéierungszäit dominéiert gëtt, brauch eng aner Interventioun wéi eng Equipe, där hir Lead Time vun enger dräitägeger Review-Schlaang dominéiert gëtt, déi nees eng aner Interventioun brauch wéi eng Equipe, déi déi meescht Zäit un eng flaakeg, lues Testsuite verléiert. Ouni Cycle-Time-Zerleeung tendéieren Equipë, de Flaschenhals ze roden, an de Rot ass dacks genuch falsch, datt d'Fixéiere vun der falscher Stuf reellen Opwand verschwent, während déi tatsächlech Beschränkung onberéiert bleift.

Fir grouss Equipë ass d'Cycle-Time-Zerleeung dat, wat eng organisatiounswäit Lead-Time-Regressioun vun engem Mystère an e spezifescht, adresséierbart Problem ëmwandelt. Wann Dosende vun Equipë gemeinsam Infrastruktur deelen, kann e gedeelte Review-Flaschenhals oder eng gedeelt lues CI-Pipeline all Equipe seng Lead Time identesch erofzéien, a nëmmen e equipeiwwergräifende Cycle-Time-Verglach verréit déi gedeelt Grondursaach, amplaz datt all Equipe onofhängeg eng lokal Erklärung fir sech selwer rot.

## Grondprinzipien

- **Cycle Time erkläert Lead Time; si ersetzt se net.** Berichtet béid zesummen, mat der Cycle Time als Diagnostik an der Lead Time als Zesummefaassung.
- **Waardezäit dominéiert normalerweis aktiv Zäit.** Déi meescht Verspéidung an der Softwareliwwerung kënnt dovun, datt Aarbecht idel an enger Schlaang läit, net vun aktivem Opwand (Thema 2.5 deckt dat direkt iwwer Flow Efficiency of).
- **No Stuf zerleeën, ier Dir eng Léisung virschlëgt.** Eng Léisung, déi op déi falsch Stuf geziilt ass, verschwent Opwand a ka eng Equipe demoraliséieren, déi gefrot gëtt, "méi séier ze schaffen", wann de reelle Flaschenhals anzwousch ass.
- **E gedeelte Flaschenhals iwwer vill Equipë ass eng Geleeënheet fir Plattforminvestitioun,** net nëmmen eng Serie vun eenzelen Equipeproblemer.
- **Cycle-Time-Donnéeë si deene selwechte Manipulatiounsrisike ausgesat wéi Flow Time** (Thema 2.4): oppassen op Stufegrenzen, déi roueg verréckelen, fir eng Zuel ze schmeechelen.

## Recommandatiounen

### All Stufegrenz explizit instrumentéieren

Brecht de Wee vun enger Ännerung a benannt Stadien mat kloeren, instrumentéierbare Grenzen op: Codéierung (éischte Commit bis Pull Request opgemaach), Pickup (Pull Request opgemaach bis éischt Review), Review (éischt Review bis Guttheeschung) an Deploy (Guttheeschung bis Produktioun). Erfaasst Zäitstempel fir all Iwwergang automatesch aus Versiounskontroll- a CI/CD-Evenementer, net aus selwer beriichter Stadieverfollegung, nom selwechte Instrumentéierung-virun-Selbstberichterstattung-Prinzip aus dem Thema 1.5.

### Waardezäit vun aktiver Zäit bannent all Stuf trennen

Bannent der Review zum Beispill, ënnerscheed d'Zäit, wou e Pull Request onberéiert läit a waart, datt e Reviewer unfänkt (Waardezäit), vun der Zäit, déi e aktivt Review-Gespréich brauch, soubal et ufänkt (aktiv Zäit). Dës Ënnerscheedung verréit normalerweis, datt déi dominant Käschte d'Schlaange sinn, net den Opwand, wat op eng ganz aner Léisung weist (méi Reviewer-Kapazitéit, besser Notifikatioun, méi kleng Pull Requests, fir ze iwwerpréiwen) wéi eng Léisung, déi doropper zielt, d'Review-Gespréicher selwer méi séier ze maachen.

### No engem gedeelte Flaschenhals sichen, ier Dir Equipe fir Equipe diagnostizéiert

Wann méi Equipë déiselwecht Stuf als hir dominant Verspéidung weisen, eng lues gedeelt CI-Pipeline, e iwwerlaascht gedeelte Review-Pool, e selten gedeelte Release-Zuch, ass dës gedeelt Ursaach eng Geleeënheet fir Plattforminvestitioun, keng Serie vun onverbonne lokale Problemer. Aggregéiert Cycle-Time-Donnéeë iwwer Equipë spezifesch, fir no dësem Muster ze sichen, ier Dir unhëlt, de Flaschenhals vun all Equipe wier eenzegaarteg fir dës Equipe.

### Cycle Time benotzen, fir realistesch, stufspezifesch Verbesserungsziler ze setzen

Amplaz vun engem eenzege "Lead Time ëm 20% reduzéieren"-Zil, dat enger Equipe keng Orientéierung gëtt, wou se sech konzentréiere soll, benotzt d'Cycle-Time-Zerleeung, fir en stufspezifescht Zil ze setzen: "mediane Review-Waardezäit vun zwee Deeg op véier Stonnen reduzéieren". E spezifescht, stufgeziilt Zil ass fir eng Equipe méi einfach unzegoen a méi einfach ze verifizéieren, datt et duerch reell Prozessännerung erreecht gouf, amplaz duerch eng onverbonne Verréckelung anzwousch anescht.

### Op Stufegrenz-Manipulatioun oppassen

Grad esou wéi d'Start- an Endpunkte vun der Flow Time ofdreiwe kënnen (Thema 2.4), kënnen eenzel Cycle-Time-Stufegrenzen sech op Weeër verréckelen, déi d'Zuel vun enger spezifescher Stuf schmeechelen, ouni reell Verbesserung, zum Beispill eng Review als "ugefaang" markéieren, am Moment wou e Reviewer zougewise gëtt, amplaz wann hien tatsächlech ufänkt, d'Ännerung ze liesen. Auditéiert d'Stufegrenz-Instrumentéierung periodesch géint hir dokumentéiert Definitioun.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Grobkäerneg Cycle Time (zwou oder dräi Stadien) | Einfach ze instrumentéieren an z'erklären | Kann den tatsächleche Flaschenhals net präzis genuch lokaliséieren, fir drop ze handelen |
| Feinkäerneg Cycle Time (vill Stadien, Waart-versus-aktiv-Opdeelung) | Präzis Diagnos, handlungsfäeg stufspezifesch Ziler | Méi Instrumentéierungsopwand; méi Zuelen ze ënnerhalen an z'erklären |
| Equipe-fir-Equipe-Cycle-Time-Review | Un dem tatsächleche Workflow vun all Equipe ugepasst | Kann e gedeelte, equipeiwwergräifende Flaschenhals verpassen, deen sech hannert ähnleche lokalen Zuelen verstoppt |
| Equipeiwwergräifend aggregéiert Cycle-Time-Review | Verréit gedeelt Flaschenhäls um Plattformniveau | Brauch standardiséiert Stufedefinitiounen iwwer Equipën, fir bedeitend ze sinn |

D'zentral Spannung ass **diagnostesch Präzisioun versus Instrumentéierungskäschten**. Méi feinkäerneg Cycle-Time-Verfollegung gëtt eng méi handlungsfäeg Diagnos, kascht awer méi, fir opzebauen an z'ënnerhalen, a füügt méi Zuelen derbäi, déi eng Equipe muss verstoen a vertrauen. Léist d'Spannung, andeems Dir grob ufänkt (Codéierung, Review, Deploy) a méi feinkäerneg Opdeelungen, Waart-versus-aktiv-Zäit bannent enger spezifescher Stuf, eréischt derbäisetzt, wann dës Stuf als e reelle, widderhuelende Flaschenhals bestätegt ass, deen déi zousätzlech Instrumentéierungsinvestitioun wäert ass.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wann d'Lead Time haut regresséiert wier, kéinte mir bannent enger Stonn soen, wéi eng spezifesch Stuf verantwortlech war, mat Donnéeë amplaz Roden?** Dat ass de Kärtest dofir, ob Är Cycle-Time-Instrumentéierung tatsächlech hirem diagnostesche Zweck déngt. Wann déi éierlech Äntwert nee ass, ass dës Lück et wäert, zougemaach ze ginn, ier déi nächst Regressioun geschitt.

2. **Wéi vill vun der Verspéidung an eiser dominanter Flaschenhals-Stuf ass Waardezäit versus aktiv Zäit?** Déi meescht Equipë huelen un, aktiven Opwand wier d'Beschränkung, ier se kontrolléieren, wann Schlaange normalerweis déi gréisser Käschte sinn. Zitt déi tatsächlech Opdeelung fir Är lues Stuf a kuckt, ob d'Unhuelen hält.

3. **Deelen méi Equipë déiselwecht dominant Flaschenhals-Stuf, wat eng Léisung um Plattformniveau amplaz um Equipeniveau suggeréiert?** Aggregéiert Är Cycle-Time-Donnéeë iwwer Equipën a sicht explizit no dësem Muster, ier Dir unhëlt, all Equipe seng Luesheet wier lokal verursaacht.

4. **Hu mir stufspezifesch Verbesserungsziler gesat, oder nëmmen en eenzegt Gesamt-Lead-Time-Zil ouni Orientéierung, wou ee sech konzentréiere soll?** E vaagt Zil léisst eng Equipe roden, wou se Opwand investéiere soll; e stufspezifescht net. Kontrolléiert Är aktuell Ziler géint dës Ënnerscheedung.

5. **Ass iergendeng Cycle-Time-Stufegrenz an eiser Instrumentéierung mat der Zäit vun hirer dokumentéierter Definitioun ofgedriwwen?** Stufegrenze sinn der selwechter Definitiounsdréft ausgesat wéi d'Flow Time selwer (Thema 2.4). Auditéiert eng Stichprouf vu rezenten Stufeiwwergangsevenementer géint déi schrëftlech Definitioun.

6. **Wéi weist sech eng review-schwéier Kultur versus eng vertrauensschwéier Kultur ënnerschiddlech an eisen Cycle-Time-Donnéeën?** Eng Equipe mat ganz grëndlecher, méi-Ronnen-Review weist méi laang Review-Stufezäit wéi eng Equipe, déi Single-Approval-Merges vertraut; diskutéiert, ob Är aktuell Balance eng bewosst Wiel oder en onënnersichte Standard reflektéiert.

## Sekteure-Perspektiv

**Startup.** D'Cycle Time gëtt normalerweis vun der Codéierungszäit dominéiert, amplaz vu Review- oder Deploy-Stadien, einfach well de Prozess minimal ass. Wann d'Equipe iwwer eng Handvoll Ingenieure wiisst, fänkt un, spezifesch op d'Review-Waardezäit ze oppassen, well dat normalerweis déi éischt Stuf ass, déi lues gëtt, wann d'Aarbecht vu méi Leit duerch manner verfügbar Reviewer muss.

**Kleng Entreprise.** Basis-Analytics vun der Versiounskontroll-Plattform weisen normalerweis genuch Timing um Stufeniveau (Zäit bis zur éischter Review, Zäit bis zum Merge), ouni eegen Instrumentéierung. Konzentréiert Iech als éischt op d'Review-Stuf, well et dee heefegste fréie Flaschenhals ass an deen einfachste mat enger klenger Prozessännerung ze fixéieren, wéi enger Reviewer-Rotatioun.

**Grouss Entreprise.** Gedeelt Flaschenhäls iwwer Dosende vun Equipë sinn heefeg a mat héijem Hiewel ze fannen: eng eenzeg iwwerlaascht gedeelt CI-Schlaang oder e obligatoreschen zentralen Review-Schrëtt kann d'Lead Time organisatiounswäit roueg beschatten. Investéiert spezifesch an equipeiwwergräifend Cycle-Time-Aggregatioun, fir dës gedeelt Beschränkungen opzedecken, amplaz all Equipe onofhängeg diagnostizéiere ze loossen.

**Ëffentlech Verwaltung.** Cycle-Time-Donnéeë sinn en staarkt, konkretes Mëttel, fir Prozessmoderniséierung géintiwwer skeptesche Stakeholder ze justifizéieren, well "d'Review-Waardezäit läit duerchschnëttlech bei véier Deeg wéinst enger eenzeger iwwerlaaschter Guttheeschungsroll" e vill méi iwwerzeegend, spezifescht Argument fir Investitioun ass wéi eng abstrakt "eise Prozess ass lues"-Behaaptung.

## Beispiller

**Grouss Entreprise.** D'Engineering-Direktioun vun enger Cloud-Infrastrukturfirma huet bemierkt, datt d'Lead Time bei bal all Equipe gläichzäiteg geklommen ass. Equipeiwwergräifend Cycle-Time-Aggregatioun huet verroden, datt d'Review-Waardezäit, net déi aktiv Review-Zäit, déi dominant a gedeelt Ursaach war: eng kleng, zentraliséiert Sécherheets-Review-Equipe war e Flaschenhals ginn, well d'Zuel vun den Equipë, déi hir Guttheeschung gebraucht hunn, méi séier gewuess ass wéi d'Equipe selwer. De Pool vu sécherheetszertifizéierte Reviewer ze erweideren an auszebilden, amplaz eenzel Equipën ze froen, iergendwéi méi séier ze codéieren oder ze testen, huet de gedeelte Flaschenhals geléist an d'Lead Time bannent engem Quartal iwwerall erëm erofgebruecht.

**Ëffentlech Verwaltung.** D'Team fir digital Servicer vun enger Staatsregierung stoung ënner Drock, d'Lead Time ze reduzéieren, a huet initial reagéiert, andeems se d'Ingenieuren gefrot huet, méi séier ze schaffen, en natierlechen, awer leschtlech onhëllefreichen Instinkt. D'Cycle-Time-Zerleeung huet gewisen, datt d'aktiv Codéierungszäit vu Joer zu Joer kaum geännert hat; bal d'ganz Regressioun koum vun enger wuessender Schlaang an enger obligatorescher Architektur-Review-Stuf, déi uechtzéng Méint virdrun als Compliance-Moossnam agefouert gi war. D'Equipe huet dës Review op e méi liichte, risikoofgestuften Prozess fir Ännerunge mat niddregem Risiko ëmgestalt, wat d'Review-Waardezäit wesentlech reduzéiert huet, während déi voll Review-Rigueur fir wierklech héichriskant Ännerungen erhale gouf.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Cycle-Time-Zerleeung ass geziilt, effektiv Investitioun: eng Organisatioun, déi genee weess, wéi eng Stuf de Flaschenhals ass, ka genee dës Stuf fixéieren, amplaz Opwand dënn iwwer e ganze Prozess ze verdeelen, an der Hoffnung, datt eppes hëlleft. D'Sécherheets-Review-Beispill hei driwwer ass typesch: eng präzis geziilt Léisung, d'Erweiderung vun enger spezifescher Flaschenhals-Ressource, huet en organisatiounswäit Problem vill méi bëlleg geléist wéi eng breet, ongeziilt "Liwwerung beschleunegen"-Initiativ.

D'Gesamtbesëtzkäschte (TCO) sinn den Instrumentéierungsopwand, fir Zäitstempel um Stufeniveau zouverlässeg z'erfaassen, an d'lafend Disziplin, Stufegrenze periodesch op Dréft ze auditéieren. Dës Käschte si wäert, well d'Alternativ, Flaschenhäls ze roden an déi falsch Stuf ze fixéieren, vill méi Engineering-Opwand mat der Zäit verschwent, wéi d'Instrumentéierung selwer kascht.

## Anti-Musteren a Falen

- **Op eng Lead-Time-Regressioun ouni Cycle-Time-Diagnos reagéieren:** féiert dacks dozou, déi falsch Stuf ze fixéieren.
- **Unhuelen, aktiven Opwand, net Waardezäit, wier déi dominant Käschte:** normalerweis falsch; Schlaange dominéieren an de meeschte reellen Liwwer-Pipelinen (Thema 2.5).
- **E gedeelte, equipeiwwergräifende Flaschenhals verpassen, andeems een Cycle Time nëmmen Equipe fir Equipe iwwerpréift:** léisst eng héich-hiewelend Plattformléisung onentdeckt.
- **E vaagt Gesamt-Lead-Time-Zil ouni stufspezifesch Orientéierung setzen:** léisst Equipë roden, wou se Opwand konzentréiere sollen.
- **Definitiounsdréft bei de Stufegrenzen:** schmeechelt d'Zuel vun enger spezifescher Stuf ouni reell Verbesserung.
- **All méiglech feinkäerneg Stuf instrumentéieren, ier bestätegt ass, datt iergendeng dovun e reelle Flaschenhals ass:** verschwent Instrumentéierungsopwand op Detailer, déi nach keng Entscheedung informéieren.

## Reifegradmodell

- **Niveau 1, Ufank:** Cycle Time gëtt guer net zerluecht; Equipë roden Flaschenhäls, wann d'Lead Time regresséiert.
- **Niveau 2, Entwécklung:** E puer Equipë verfollegen grobkäerneg Stufetiming informell, mä et gëtt keng konsequent Instrumentéierung oder equipeiwwergräifende Verglach.
- **Niveau 3, Standardiséierung:** Stufegrenze ginn organisatiounswäit konsequent instrumentéiert, mat Waardezäit getrennt vun aktiver Zäit an de dominante Flaschenhals-Stadien.
- **Niveau 4, Management:** Equipeiwwergräifend Cycle-Time-Aggregatioun deckt aktiv gedeelt Flaschenhäls op; stufspezifesch Verbesserungsziler ersetzen vague Gesamt-Lead-Time-Ziler.
- **Niveau 5, Orchestratioun:** Cycle-Time-Donnéeë dreiwen direkt d'Prioritéitssetzung vun der Plattforminvestitioun, an d'Organisatioun kann op spezifesch, geziilt Léisungen weisen, e erweiderte Review-Pool, eng méi séier gedeelt Pipeline, déi d'Lead Time moossbar bei villen Equipë gläichzäiteg verbessert hunn.

## Iddie fir d'Diskussioun

1. Wat ass eis aktuell dominant Flaschenhals-Stuf, a wéi sécher sinn mir eis iwwer dës Äntwert?
2. Wéi vill vun der Zäit vun där Flaschenhals-Stuf ass Waardezäit versus aktiv Zäit?
3. Deelen iergendeng vun eisen Equipë deeselwechte Flaschenhals, wat eng Léisung um Plattformniveau suggeréiert?
4. Wéini hu mir zuletzt e stufspezifescht, amplaz e Gesamt-Liwwerverbesserungszil gesat?
5. Huet sech eng Stufegrenz-Definitioun an eiser Tooling jee ouni Dokumentatioun geännert?

## Wichtegst Erkenntnisser

- Cycle Time **zerleet d'Flow Time** an Engineering-Stadien, Codéierung, Review, Test, Deploy, an ass déi diagnostesch Schicht ënner där Zesummefaassungszuel.
- Trennt **Waardezäit vun aktiver Zäit** bannent all Stuf; Schlaange dominéieren normalerweis aktiven Opwand (Thema 2.5).
- Sicht no **gedeelte Flaschenhäls iwwer Equipën**, ier Dir unhëlt, eng Verluesegung wier equipespezifesch; eng gedeelt Ursaach ass dacks eng Geleeënheet fir Plattforminvestitioun.
- Setzt **stufspezifesch Verbesserungsziler**, keng vague Gesamtziler, sou datt Equipë genee wëssen, wou se sech konzentréiere sollen.
- Stufegrenze sinn deem selwechte **Definitiounsdréft**-Risiko wéi d'Flow Time selwer ausgesat; auditéiert se periodesch.
- Thema 2.7 gëtt déi zougrondeliggend Mathematik, Little säi Gesetz, firwat Work in Process a Cycle Time sech zesumme beweegen.

## Referenzen a weiderféierend Lektür

- *The Principles of Product Development Flow*, vum Donald G. Reinertsen (Warteschlaangentheorie a Batchgréisst-Iwwerleeungen hannert der Cycle-Time-Analys).
- *Actionable Agile Metrics for Predictability*, vum Daniel S. Vacanti (Cycle-Time- a flowbaséiert Moossung fir d'Softwareliwwerung).
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (Lead Time a seng Bezéiung zur Liwwerleeschtung).
- *The Goal*, vum Eliyahu M. Goldratt (Theory of Constraints, an d'Prinzip, den tatsächleche Flaschenhals ze fannen a ze fixéieren, amplaz iwwerall ze optiméieren).
