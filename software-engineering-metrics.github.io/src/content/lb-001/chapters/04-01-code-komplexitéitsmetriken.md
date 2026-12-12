# 4.1 Code-Komplexitéitsmetriken

## Iwwerbléck a Motivatioun

**[Zyklomatesch Komplexitéit](https://en.wikipedia.org/wiki/Cyclomatic_complexity)** (Cyclomatic complexity), 1976 vum Thomas J. McCabe agefouert, zielt d'Zuel vun onofhängege Weeër duerch de Kontrollfloss vun engem Stéck Code: all `if`, all Schleef an all Branche füügt zur Zuel derbäi. Si bleift bal fofzeg Joer méi spéit déi am wäitste benotzt Code-Komplexitéitsmetrik, niewent Verwandten wéi der kognitiver Komplexitéit (déi verschachtelte a schwéier nozevollzéiende Kontrollfloss méi staark gewichtet wéi dem McCabe seng originell linear Zuel) an der Verschachtelungsdéift. Dës Metriken deelen eng wierklech, validéiert Erkenntnis: Code mat méi onofhängege Weeër duerch sech ass méi schwéier voll ze testen, méi schwéier doriwwer nozedenken a, an Joerzéngte vun empirescher Fuerschung, moossbar méi wahrscheinlech, Defekter ze enthalen.

Dëst Thema behandelt dës Erkenntnis mat reellem Respekt, wärend et hir Limitten mat gläicher Eescht behandelt. Komplexitéitsmetriken moossen eng spezifesch Eegenschaft vum Code, an eng Codebase ka no all Komplexitéitsmetrik einfach sinn, a gläichzäiteg schlecht designt, schlecht benannt oder konzeptionell inkohärent op Weeër, déi kee Branche-Zielalgorithmus erkenne kann. Ëmgekéiert verlaange e puer onreduzéierbar komplex Problemer wierklech komplexe Code, fir korrekt geléist ze ginn, an eng Equipe, déi ënner Drock steet, eng Komplexitéitsscore ze minimiséieren, ka Code produzéieren, deen gutt scoret, während en tatsächlech méi schwéier ze verstoen ass, andeems wesentlech Komplexitéit iwwer méi Dateien a Schichte vun Indirektioun verdeelt gëtt, amplaz se ze reduzéieren.

Fir grouss Equipë verdéngen Komplexitéitsmetriken hiren Ënnerhalt als Triage-Tool: e Wee, fir ënner Dausende vun Dateien déi kleng Ënnermeng ze fannen, déi am wahrscheinlechsten eng méi no Bekuckung belount, net als eleng stoend Uerteel iwwer d'Codequalitéit. Entreprisen a Regierungsorganisatiounen, déi Codebasen ënnerhalen, déi ze grouss sinn, fir datt eng eenzel Persoun se komplett gelies hätt, hänken vun dëser Triage-Funktioun of, fir knapp Refactoring- a Review-Efforten dohinner ze leeden, wou se am meeschte Gutt maachen.

## Grondprinzipien

- **Komplexitéitsmetriken viraussoen Test- a Defektschwieregkeet; si moossen d'Qualitéit net direkt.** Behandelt se als ee Input, net als Uerteel.
- **Eng Komplexitéitsscore ass der Manipulatioun duerch Verschleierung ausgesat, net nëmmen duerch echt Vereinfachung.** Komplexitéit iwwer méi Dateien opzedeelen ka d'Score senken, ouni de Code tatsächlech méi einfach ze verstoen ze maachen.
- **E puer Komplexitéit ass wesentlech, net zoufälleg.** E wierklech schwéiert Problem kann wierklech komplexe Code verlaangen; d'Zil ass et, zoufälleg Komplexitéit ze minimiséieren, net all Komplexitéit wahllos ze eliminéieren.
- **Benotzt Komplexitéitsmetriken fir Triage, net als individuell oder Equipe-Scorecard.** Si weisen dohin, wou ee kucke soll, net op wien een d'Schold gëtt.
- **Tendenz an Ausräisser zielen méi wéi all absolut Schwell.** Eng klammend Tendenz oder en extremen Ausräisser ass handlungsfäeger wéi en eenzelen Equipe-wäite Duerchschnëtt.

## Recommandatiounen

### Komplexitéitsmetriken benotzen, fir Review- a Refactoring-Efforten ze triagéieren

Féiert eng Komplexitéitsanalyse iwwer d'Codebase aus a benotzt d'Resultater, fir ze prioritiséieren, wou eng méi no mënschlech Review oder eng Refactoring-Investitioun sech am meeschte lount: Funktiounen oder Dateien, déi wäit iwwer dem typesche Beräich vun der Codebase selwer scoren, sinn déi wäertvollst Plazen, fir als éischt ze kucken. Dës Triage-Notzung, ze fannen, wou ee kucke soll, ass déi am meeschte verdeedegbar an wäertvollst Uwendung vu Komplexitéitsmetriken, vill méi wéi se als absolut Pass/Fail-Gate ze benotzen.

### Schwellen relativ zu Ärer eegener Codebase setzen, net eng universell Zuel

Absolut Komplexitéitsschwellen, déi onkritesch aus der Industriekonventioun geléint ginn (eng Komplexitéitsscore vun zéng ass eng heefeg zitéiert Faustregel), kënnen, jee no Ärem Domän, entweder ze lax oder ze streng sinn: e Parser oder eng Regelmaschinn kann legitim eng méi héich Basiskomplexitéit hunn wéi e typesche CRUD-Service. Kalibréiert Är eege Schwellen géint déi tatsächlech Verdeelung vun Ärer Codebase, a behandelt eng Schwellenverletzung als Opfuerderung, méi no ze kucken, net als automatesche Build-Feeler, ausser Är Equipe huet bewosst dës méi streng Politik gewielt, mat voller Kenntnis vun hiren Ofwäiungen.

### Op Manipulatioun duerch Zerleeung ouni echt Vereinfachung oppassen

Deen heefegste Wee, wéi Komplexitéitsscoren manipuléiert ginn, ass dem Thema 1.2 säi Substitutiounsmuster, ugewannt op dës spezifesch Metrik: eng wierklech komplex Funktioun a verschidde méi kleng Funktiounen opzedeelen, déi eenzel gutt scoren, wärend de Gesamtsystem genee sou schwéier ze verstoen bleift oder heiansdo méi schwéier gëtt, well d'Logik elo iwwer méi Dateien mat méi Indirektioun dertëscht verstreet ass. Paart Komplexitéitsmetriken mat enger qualitativer Iwwerpréifung, ob d'Zerleeung de Code wierklech geklärt huet, oder ob se d'Komplexitéit just dohinner verréckelt huet, wou d'Metrik se net méi gesinn huet.

### Wesentlech Komplexitéit vun zoufälleger Komplexitéit ënnerscheeden, ier Dir reagéiert

Ier Dir eng héich Komplexitéitsscore als Problem behandelt, dat ze fixéiere wier, freet, ob dat zougrondeliggend Problem wierklech esou vill onofhängeg Weeër verlaangt, Steierkodex-Berechnungslogik huet zum Beispill legitim vill Branchen, oder ob d'Komplexitéit aus vermeidbare Ursaache kënnt: déif verschachtelt Conditionals, déi flaach gemaach kënne ginn, duplizéiert Logik, déi konsolidéiert kéint ginn, oder onkloer Verantwortungsgrenzen, déi nei gezunn kënne ginn. Nëmmen déi zweet Kategorie ass e wierkleche Qualitéitsproblem, dee dës Metrik Iech dozou dreiwe soll, ze reparéieren.

### Tendenz an Ausräisser verfollegen, net nëmmen en Snapshot-Duerchschnëtt

E liicht verréckelte codebase-wäite Duerchschnëtt vun der Komplexitéitsscore ass eleng selten handlungsfäeg; d'Komplexitéit vun enger spezifescher Datei, déi iwwer e puer Ännerunge staark klëmmt, oder eng kleng Zuel vun extremen Ausräisser an enger soss gutt behuelener Codebase, sinn vill nëtzlech Signaler. Verfollegt souwuel d'Tendenz iwwer d'Zäit wéi och de Ausräisser-Schwanz, a benotzt se, fir eng spezifesch, geziilt Ënnersichung auszeléisen, amplaz eng breet, onfokusséiert Komplexitéitsreduktiounsinitiativ.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Absolut universell Schwell | Einfach, konsequent, liicht ze automatiséieren | Ignoréiert legitim Domän-Ënnerscheeder; kann duerch Zerleeung manipuléiert ginn |
| Codebase-relativ Schwell | Besser un den tatsächleche Kontext ugepasst | Brauch méi Setup a periodesch Nokalibréierung |
| Komplexitéit als automatiséiert Build-Gate | Erzwéngt Konsistenz ouni mënschlechen Review-Opwand | Ka legitim komplexe, awer gutt designte Code blockéieren oder verschleiert Zerleeung belounen |
| Komplexitéit als Triage-Signal fir mënschlech Review | Fänkt wierklech Qualitéitsproblemer, déi Zerleeung eleng verpasse géif | Brauch méi mënschlech Review-Zäit wéi e voll automatiséiert Gate |

D'zentral Spannung ass **Automatiséierung versus Uerteelskraaft**. E voll automatiséiert Komplexitéits-Gate ass bëlleg ze erzwéngen a konsequent, mä et kann souwuel legitim komplexe, gutt designte Code blockéieren wéi och oberflächlech Zerleeung belounen, déi d'Score manipuléiert, ouni eppes wierklech ze vereinfachen. Léist d'Spannung, andeems Dir automatiséiert Komplexitéitsanalyse benotzt, fir Kandidaten fir d'Review opzedecken, an déi tatsächlech Uerteelskraaft, ass dës Komplexitéit wesentlech oder zoufälleg, huet dëse Refactor wierklech geklärt oder d'Komplexitéit just verlagert, enger mënschlecher Reviewerin oder engem mënschleche Reviewer reservéiert, amplaz engem haarden automatiséierte Gate eleng.

## Froen fir mat Ärem Team ze diskutéieren

1. **Si eis Komplexitéitsschwellen un déi tatsächlech Verdeelung vun eiser eegener Codebase kalibréiert, oder onkritesch aus enger generescher Industriekonventioun geléint?** Zitt d'reell Komplexitéitsverdeelung vun Ärer Codebase a kontrolléiert, ob Är aktuell Schwellen dergéint Sënn maachen, amplaz unzehuelen, datt eng heefeg zitéiert Zuel universell fir Äre Domän gëllt.

2. **Hu mir jee eng Funktioun a verschidde méi kleng opgedeelt gesinn, ouni datt de resultéierende Code tatsächlech méi einfach ze verstoen gouf?** Dat ass dat kloerst Zeeche vum Zerleeungs-Manipulatiounsmuster, virun dem dëst Thema warnt. Kuckt e rezente Refactor un, dee haaptsächlech vun enger Komplexitéitsscore motivéiert war, a bewäert éierlech, ob en d'wierklech Verständlechkeet verbessert huet.

3. **Wou ass an eiser Codebase d'Komplexitéit wesentlech fir de Problem, a wou ass se zoufälleg a behiefbar?** Gitt Är héichkomplexe Ausräisser duerch a sortéiert se explizit an dës zwou Kategorien, well nëmmen déi zweet e wierklechen, handlungsfäege Qualitéitsproblem duerstellt.

4. **Benotze mir Komplexitéitsmetriken, fir de Review-Opwand ze triagéieren, oder als haart automatiséiert Gate ouni mënschlech Uerteelskraaft?** Diskutéiert, ob Är aktuell Duerchsetzungsaart Plaz fir d'Ënnerscheedung tëscht wesentlech a zoufälleg léisst, déi dëst Thema recommandéiert, oder ob se all Verletzung identesch behandelt, onofhängeg vum Kontext.

5. **Gouf eng Komplexitéitsscore jee, och informell, benotzt, fir d'Aarbechtsqualitéit vun engem eenzelen Ingenieur ze beuerteelen?** Dat riskéiert dee selwechte Fal vun der individueller Evaluatioun, virun deem Thema 3.4 bei Aktivitéitsmetriken warnt, hei op Code-Metriken ugewannt, an et invitéiert dee selwechte Manipulatiounsreflex.

6. **Wéi gesäit eis Komplexitéitstendenz iwwer dat leescht Joer fir eis kritescht, am dacksten geännert Dateien aus?** Kombinéiert dëst mat der Churn- an Hotspot-Analyse vum Thema 4.3, well eng Datei, déi souwuel héich komplex wéi och dacks geännert ass, vill méi fréi Opmierksamkeet verdéngt wéi eng, déi komplex, awer selten beréiert ass.

## Sekteure-Perspektiv

**Startup.** Komplexitéitsmetriken sinn op dëser Skala normalerweis manner dréngend; d'Codebase-Gréisst ass kleng genuch, datt informell Vertrautheet dacks formell Moossung ersetzt. D'Gewunnecht, déi et wäert ass, fréi unzehuelen, ass einfach heiansdo e Komplexitéitsscan ze maachen, fir eng spezifesch Datei ze fänken, déi roueg onmanagéierbar gëtt, ier d'Equipe ze grouss gewuess ass, fir et informell ze bemierken.

**Kleng Entreprise.** Déi meescht modern Static-Analysis-Tools mellen Komplexitéitsmetriken als Deel vun engem méi breede, gratis oder bëllege Linting-Setup; benotzt d'Output als periodescht Triage-Signal, amplaz an dedizéiert Tooling ze investéieren. Konzentréiert d'Opmierksamkeet als éischt op Är am dacksten geännert Dateien.

**Grouss Entreprise.** Komplexitéitsmetriken op Skala sinn am wäertvollsten, wa se mat Churn-Donnéeë (Thema 4.3) kombinéiert ginn, fir Refactoring-Investitioun iwwer eng Codebase ze prioritiséieren, déi ze grouss ass, fir datt eng eenzel Persoun se manuell iwwerbléckt. Kalibréiert Schwellen pro Service oder Domän, amplaz eng organisatiounswäit Zuel unzewenden, well legitim Komplexitéit sech wesentlech iwwer verschidden Aarte vu Systemer ënnerscheet.

**Ëffentlech Verwaltung.** Laangliewege Regierungssystemer sammelen dacks Komplexitéit graduell iwwer Joren oder Joerzéngten inkrementell Ufuerderungsännerungen un, an en Komplexitéitsaudit ka e iwwerzeegend, konkret Tool sinn, fir Moderniséierungs- oder Refactoring-Investitioun géintiwwer Stakeholderen ze justifizéieren, déi dat System soss einfach als "funktionéierend" gesinn a dofir net als investitiounswäert.

## Beispiller

**Grouss Entreprise.** Eng Zuelungsveraarbechtungsfirma huet fir d'éischt e codebase-wäite Komplexitéitsaudit gemaach an eng eenzeg Transaktiounsvalidatiounsfunktioun fonnt, där hir zyklomatesch Komplexitéitsscore méi wéi zéngmol esou héich war wéi de Median vun der Codebase. D'Ënnersichung huet gewisen, datt d'Komplexitéit bal komplett zoufälleg war: Joren vu schrëttweis derbäigesate Spezialfall-Behandlung fir spezifesch Bezuelungsfournisseuren haten sech zu déif verschachtelte Conditionals ugehäuft, déi zu engem méi propperen Strategy-Muster ëmstrukturéiert kënne ginn, dat fournisseurspezifesch Logik trennt. De Refactor, direkt prioritiséiert, well den Komplexitéitsaudit en als dat eenzegt wäertvollst Ziel an der Codebase identifizéiert huet, huet d'Komplexitéitsscore vun der Funktioun ëm méi wéi 80 % reduzéiert a, méi wichteg, d'Defektrate an deem spezifesche Code-Wee iwwer déi folgend zwee Quartaler moossbar gesenkt.

**Ëffentlech Verwaltung.** Dem Steieramt säi Joerzéngte aalt Leeschtungsberechnungsmotor huet bei bal all Funktioun extrem héich op Komplexitéitsmetriken gescoret, wat eng initial Unhuelen ausgeléist huet, datt dat ganzt System eng komplett Neischreiwung brauch. Eng méi no, Funktioun-fir-Funktioun-Iwwerpréifung, déi wesentlech vun zoufälleger Komplexitéit ënnerscheet huet, huet festgestallt, datt déi meescht Komplexitéit wierklech déi zougrondeliggend Rechtsreegele reflektéiert huet, déi wierklech esou vill legitim Branchen a Spezialfäll haten, wéi se per Gesetz virgeschriwwe ware, während eng méi kleng Ënnermeng aus vermeidbarer Duplikatioun iwwer ähnlech Berechnungswee koum. D'Equipe huet nëmmen déi zoufälleg-Komplexitéits-Ënnermeng fir de Refactoring ugezielt, wouduerch eng deier, riskant komplett Neischreiwung vermidde gouf, während déi wierklech problematesch Beräicher vum System wäit verbessert goufen.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der gudder Notzung vu Komplexitéitsmetriken ass geziilt, héichwäerteg Refactoring-Investitioun: d'Beispill vun der Zuelungsveraarbechtungsfirma hei driwwer weist eng eenzeg, gutt geziilt Reparatur, duerch Komplexitéitsanalyse identifizéiert, déi Defekter genee am Héichrisiko-Code-Wee moossbar reduzéiert huet, zu engem Bruchdeel vun de Käschten, déi eng breet, net geziilt Refactoring-Initiativ verlaangt hätt.

D'Gesamtbesëtzkäschte (TCO) sinn niddreg: déi meescht modern Entwécklungs-Toolchains berechnen Komplexitéitsmetriken automatesch als Deel vun der statescher Analyse (Thema 4.4), an déi richteg Investitioun ass d'mënschlech Zäit fir Uerteelskraaft, fir d'Resultater korrekt ze interpretéieren, wesentlech vun zoufälleger Komplexitéit ze ënnerscheeden a Zerleeungsmanipulatioun ze fänken, amplaz iergendeng bedeitend nei Tooling-Käschten.

## Anti-Musteren a Falen

- **Eng Komplexitéitsscore als direkt Qualitéitsuerteel behandelen:** si moosst eng spezifesch Eegenschaft, net déi allgemeng Codequalitéit.
- **Eng Funktioun opdeelen, fir d'Score ze manipuléieren, ouni echt Vereinfachung:** dat Zerleeungs-Manipulatiounsmuster, dat dëst Thema spezifesch nennt.
- **Eng universell Schwell uwenden, ouni se un Är eege Codebase ze kalibréieren:** produzéiert, jee no Domän, entweder ze lax oder ze streng Duerchsetzung.
- **Komplexitéitsmetriken benotzen, fir Ingenieuren individuell ze evaluéieren:** invitéiert Manipulatioun a mëssbraucht eng Metrik, déi fir Triage geduecht ass, net fir Uerteel.
- **All Komplexitéit als gläichermoossen behiefbar behandelen:** wesentlech Komplexitéit vun engem wierklech schwéiere Problem ass kee Defekt, deen ze eliminéieren ass.
- **Tendenz an Ausräisser zugonschte vun engem flaachen, codebase-wäiten Duerchschnëtt ignoréieren:** verpasst dat handlungsfäegst Signal, dat dës Metrikfamill bitt.

## Reifegradmodell

- **Niveau 1, Ufank:** Komplexitéit gëtt net gemooss, oder mat enger net iwwerpréifter, generescher universeller Schwell gemooss, déi onkritesch ugewannt gëtt.
- **Niveau 2, Entwécklung:** Komplexitéitsmetriken ginn gesammelt, awer selten drop gehandelt, an et gëtt keng Ënnerscheedung tëscht wesentlecher an zoufälleger Komplexitéit.
- **Niveau 3, Standardiséierung:** Schwellen sinn un d'Verdeelung vun der Codebase selwer kalibréiert, an Komplexitéitsmetriken dreiwen konsequent d'Review- a Refactoring-Triage organisatiounswäit.
- **Niveau 4, Management:** Komplexitéitstendenz an Ausräisser ginn aktiv iwwerwaacht a mat Churn-Donnéeë (Thema 4.3) kombinéiert, fir Refactoring-Investitioun ze prioritiséieren; no Zerleeungsmanipulatioun gëtt aktiv ausgekuckt.
- **Niveau 5, Orchestratioun:** D'Organisatioun kann op spezifesch, moossbar Verbesserunge vun der Defektrate weisen, déi direkt op komplexitéitsinformeiert Refactoring-Investitioun zeréckzeféieren sinn, an Komplexitéitsdonnéeë si e routinemässegen, vertrauenswierdegen Input fir Engineering-Investitiounsentscheedungen.

## Iddie fir d'Diskussioun

1. Wat ass eis eenzeg komplexst Funktioun oder Datei, an ass hir Komplexitéit wesentlech oder zoufälleg?
2. Hu mir jee eng Komplexitéitsscore duerch Zerleeung ouni echt Vereinfachung manipuléiert?
3. Sinn eis Schwellen un eis eege Codebase kalibréiert, oder onkritesch geléint?
4. Wou iwwerlappt héich Komplexitéit mat héijem Churn an eiser Codebase grad elo?
5. Huet Komplexitéitsdonnéeë jee eng Refactoring-Investitiounsentscheedung informéiert, oder bleiwen se onbenotzt?

## Wichtegst Erkenntnisser

- Komplexitéitsmetriken wéi **zyklomatesch Komplexitéit** viraussoen Test- a Defektschwieregkeet; si moossen d'allgemeng Codequalitéit net direkt.
- Ënnerscheet **wesentlech Komplexitéit** (vun engem wierklech schwéiere Problem) vun **zoufälleger Komplexitéit** (duerch besseren Design vermeidbar), ier Dir op eng héich Score reagéiert.
- Oppasse op **Zerleeungsmanipulatioun**: Code opdeelen, fir eng Score ze senken, ouni wierklech eppes ze vereinfachen.
- Benotzt Komplexitéitsmetriken fir **Triage**, fir mënschlech Review- a Refactoring-Efforten ze leeden, net als individuell Scorecard oder rigid automatiséiert Gate.
- Kalibréiert Schwellen un **d'Verdeelung vun Ärer eegener Codebase**, a verfollegt **Tendenz an Ausräisser**, net nëmmen e flaachen Duerchschnëtt.

## Referenzen a weiderféierend Lektür

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): d'originellt Paper zur zyklomatescher Komplexitéit.
- *Code Complete*, vum Steve McConnell (praktesch Orientéierung zum Management vu Komplexitéit an der Softwarekonstruktioun).
- *Working Effectively with Legacy Code*, vum Michael Feathers (Techniken, fir Komplexitéit a bestoendem, schwéier z'änneren Code sécher ze reduzéieren).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): d'Metrik vun der kognitiver Komplexitéit a seng Ënnerscheedung vun der zyklomatescher Komplexitéit.
