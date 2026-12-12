# 2.10 Den DORA-Metriken-Kader

## Iwwerbléck a Motivatioun

D'**[DORA-Metriken](https://dora.dev/guides/dora-metrics/)** kommen aus dem Programm DevOps Research and Assessment ([DevOps](https://en.wikipedia.org/wiki/DevOps)), engem méijärege Fuerschungsopwand, spéider als Buch *Accelerate* vum Nicole Forsgren, Jez Humble a Gene Kim publizéiert, deen Zéngdausende vun Engineering-Fachleit befrot huet, fir erauszefannen, wéi eng Liwwerpraktiken mat der Organisatiounsleeschtung korreléieren. D'Resultat waren véier Metriken, a Puer gepaart: Deployment-Frequenz an Lead Time for Changes moossen d'Geschwindegkeet; Change-Failure-Rate a Failed-Deployment-Recovery-Zäit, dacks op Mean Time to Recovery (MTTR) verkierzt, moossen d'Stabilitéit. D'Fuerschungserkenntnis, déi de Kader bedeitend gemaach huet, war, datt Elite-Performer gläichzäiteg séier a stabil waren, wat d'Unhuelen ëmgestouss huet, datt Geschwindegkeet a Sécherheet géinteneen ofgewoge ginn, an dës Erkenntnis ass nach ëmmer dat kloerst Beispill vun dësem Buch fir dem Thema 1.2 säi Guardrail-Paarungsprinzip: eng incentiviséiert Geschwindegkeetsmetrik, gepaart mat engem Stabilitéits-Guardrail, ass dat, wat déi bescht performant Organisatiounen tatsächlech maachen.

Dëst Buch deckt DORA als lescht an dësem Deel of, bewosst, amplaz als Organiséierungskader vum Deel. Dës Plazéierung ass keng Zréckweisung vun der Fuerschung, déi wierklech rigoréis bleift a et wäert ass, benotzt ze ginn. Si reflektéiert eng spezifesch, reell Limitatioun: DORA moosst, wéi séier a wéi sécher eng Pipeline sech beweegt, mä et schwäit doriwwer, wat duerch d'Pipeline fléisst. Eng Equipe ka exzellent DORA-Zuelen postéieren, während hiren tatsächlechen Output roueg a Richtung Defekt-Nacharbecht gedriwwen ass oder Scholden- a Sécherheetsaarbecht vun der Kapazitéit ausgehongert huet, e Muster, dat de Flow Framework vun den Themen 2.1 bis 2.4 spezifesch opdeckt a wat DORA net gesäit. Benotzt DORA esou, wéi dëst Thema et presentéiert: eng gutt validéiert, méi enk Referenzmoossnam vun der Pipeline-Mechanik, net dat ganzt Bild vun der Liwwergesondheet.

Fir grouss Equipë ass dem DORA säi bleiwenden, echte Wäert d'Vergläichbarkeet. Eng Metrik, konsequent aus Pipeline- an Incident-Donnéeë berechent, léisst eng Organisatioun d'Liwwerfäegkeet iwwer vill Equipë a verschiddenen Domainer vergläichen, ouni dat Äppel-mat-Biren-Problem, dat déi meescht equipeiwwergräifend Verglécher plagt. Entreprisen benotzen se nach ëmmer, fir Plattforminvestitioune ze prioritiséieren; ëffentlech Organisatiounen benotzen se nach ëmmer, fir mat Beweiser ze weisen, datt e Moderniséierungsprogramm d'Liwwermechanik moossbar verbessert huet. Behandelt dat als dem DORA seng richteg, begrenzten Aufgab, a benotzt d'Flow-Framework-Themen méi fréi an dësem Deel fir déi méi breet Fro, ob déi richteg Saache iwwerhaapt geliwwert ginn.

## Grondprinzipien

- **DORA moosst d'Pipeline, net de Wäert, deen doduerch fléisst.** Thema 2.1 nennt dës Lück direkt; benotzt d'Flow Distribution (Thema 2.3), fir ze gesinn, wat DORA net kann.
- **Geschwindegkeet a Stabilitéit ginn zesumme gemooss, ni getrennt.** E DORA-informéierten Dashboard ouni béid Hälften benotzt de Kader net wierklech.
- **D'Konsistenz vun der Definitioun ass méi wichteg wéi déi rau Zuel.** Eng Equipe, déi vu "medium" op "high" Leeschtung bei enger konsequent definéierter Metrik geet, ass e echt Signal; zwou Equipë ze vergläichen, déi ënnerschiddlech berechent sinn, ass et net.
- **DORA moosst de System, net Eenzel.** Dës Metriken op eenzel Ingenieuren unzewenden brécht dem Kader seng statistesch Basis a invitéiert genee d'Manipulatioun, virun där Thema 1.2 warnt.
- **All véier Metriken sinn Proxyen, keng Ziler.** Si korreléieren mat der Organisatiounsleeschtung; der Zuel selwer nozejoen, ofgekoppelt vun echter Liwwerverbesserung, defetéiert dem Kader säin Zweck.

## Recommandatiounen

### D'Deployment-Frequenz aus der Pipeline instrumentéieren, nëmmen Produktiounsreleasen zielen

**Deployment-Frequenz** moosst, wéi dacks eng Equipe erfollegräich an d'Produktioun released. Zielt nëmmen erfollegräich Produktiouns-Deploys, automatesch aus CI/CD-Pipeline-Donnéeë instrumentéiert, ni selwer beriicht. Oppasse spezifesch op Substitutiounsmanipulatioun, eng sënnvoll Ännerung a verschidde trivial Deployen opzedeelen, nëmmen fir d'Zuel opzeblosen, andeems Dir d'Deploy-Gréisst niewent der Frequenz verfollegt: eng schrumpelend Duerchschnëttsgréisst niewent enger klammender Zuel ass dat kloerst Zeeche, datt dat geschitt.

### Lead Time for Changes vum éischte Commit bis zur Produktioun instrumentéieren

**Lead Time for Changes** moosst d'Zäit vum éischte Commit vun enger Code-Ännerung bis zu hirem erfollegräiche Deployment an der Produktioun. Rapportéiert souwuel de Median wéi och en héicht Perzentil, net nëmmen e Mëttelwäert, no dem Thema 1.6 senger Orientéierung zu schiefen zäitbaséierten Donnéeën, an oppasse op Definitiounsdréft bei engem vun den Enden, wat d'Zuel schmeechelt ouni echt Verbesserung.

### Change-Failure-Rate schrëftlech definéieren, ier Dir iwwer Equipë vergläicht

**Change-Failure-Rate** moosst de Prozentsaz vun den Deployen, déi e Feeler verursaachen, deen Behuewung verlaangt, e Rollback, e Hotfix oder en Incident. Dat ass déi schwéierst vun de véier, fir konsequent ze definéieren, well "Feeler" net selbstverständlech objektiv ass. Eenegt Iech op eng schrëftlech Definitioun, ier Dir Equipë vergläicht; ouni se kann e scheinbar fairt Verglach schlecht irreféieren. Oppasse op verdächteg séier Verbesserung ouni zougrondeliggend Prozessännerung dohannert, dat kloerst Zeeche vu Definitiounsmanipulatioun amplaz echtem Fortschrëtt.

### D'Recovery-Zäit vun der Detektioun moossen, net vum Deploy-Evenement

**Failed-Deployment-Recovery-Zäit** moosst, wéi laang et dauert, de Service ze restauréieren, soubal en Deployment e Feeler verursaacht. Fänkt d'Auer bei der Detektioun un, net beim Deploy-Evenement selwer, sou datt d'Zuel echt Recovery-Verspéidung reflektéiert amplaz eng Iwwerwaachungslück. Investéiert spezifesch an automatiséiert Rollback-Fäegkeet, dee eenzegen heefegsten Hiewel, fir dës Metrik wierklech ze verbesseren, amplaz en Incident virzäiteg als geléist ze erklären.

### Flow-Metriken benotzen, net DORA, fir ze diagnostizéieren, firwat eng Zuel sech beweegt huet

Wann eng DORA-Metrik sech verréckelt, erkläre déi véier Zuelen eleng selten, firwat. Benotzt d'Cycle-Time-Zerleeung (Thema 2.6), Flow Load (Thema 2.4) a Flow Distribution (Thema 2.3) als diagnostesch Schicht ënnert den DORA-Zesummefaassungszuelen, a benotzt ni eng DORA-Metrik an enger individueller Leeschtungsevaluatioun, de gréissten eenzege schiedlechsten Mëssbrauch, dem dëse Kader ausgesat ass.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Voll DORA-Kader, all véier Metriken gepaart | Fuerschungsvalidéiert, widdersteet Manipulatioun duerch Paarung, erméiglecht fair equipeiwwergräifend Verglécher | Schwäit doriwwer, wéi eng Zort Wäert geliwwert gëtt; brauch de Flow Framework niewendrun fir dat Bild |
| DORA als eenzege Organiséierungs-Metrik-Set vun dësem Deel | Einfach, de meeschten Engineering-Leader vertraut | Verpasst d'Wäertmëschung-Fro komplett, dem Buch säi Grond fir se hei ze depriorisiéieren |
| DORA plus Flow Framework zesummen | Pipeline-Mechanik a Wäertmëschung béid siichtbar | Brauch d'Ënnerhalen vun zwee Metrik-Wortschätz amplaz engem |
| DORA um individuellen Niveau ugewannt | Fillt sech fir verschidde Manager direkt handlungsfäeg un | Brécht dem Kader seng statistesch Validitéit; staark Goodhart-Gesetz-Expositioun |

D'zentral Spannung ass **mechanesch Rigueur versus Geschäftslieserlechkeet**. DORA seng véier Metriken sinn präzis definéiert a fuerschungsvalidéiert, wat se exzellent mécht, fir d'Pipeline-Leeschtung iwwer Equipë ze vergläichen, mä déi selwecht Präzisioun ass enk op d'Pipeline selwer beschränkt a seet näischt doriwwer, ob déi richteg Aarbecht doduerch fléisst. Léist d'Spannung, andeems Dir DORA als Referenzschicht fir d'Pipeline-Gesondheet hält, dem Thema 2.10 seng richteg Plaz an dem Buch senger Struktur, während Dir d'Flow-Framework-Themen méi fréi an dësem Deel fir déi geschäftsorientéiert Fro vun der Wäertmëschung benotzt, amplaz ze probéieren, DORA eng Fro beäntwere ze loossen, fir déi et ni designt gouf.

## Froen fir mat Ärem Team ze diskutéieren

1. **Instrumentéiere mir all véier DORA-Metriken aus der Pipeline, oder sinn e puer vun hinne selwer beriicht Schätzungen?** E Kader, dee op objektiver, fuerschungsvalidéierter Moossung baséiert, verléiert vill vu sengem Wäert am Moment, wou eng Zuel e beschte Rot gëtt. Auditéiert déi tatsächlech Donnéeëquell vun all Metrik (Thema 1.5).

2. **Deelen all d'Equipën, déi mir mat DORA-Metriken vergläichen, dee selwechten Definitiounen vun Deployment, Ännerung a Feeler?** E Verglach tëscht Equipë mat ënnerschiddlechen Definitioune ass net wierklech e Verglach a ka ongerecht Uerteeler iwwer relativ Leeschtung produzéieren.

3. **Huet iergendeen an eiser Organisatioun eng DORA-Metrik an enger individueller Leeschtungsevaluatioun benotzt, formell oder informell?** Dat ass de gréissten eenzege schiedlechsten Mëssbrauch vum Kader a geschitt dacks roueg. Frot direkt a sidd op eng onbequem, mä néideg Äntwert virbereet.

4. **Kéinten eis DORA-Zuelen exzellent sinn, während eis Flow Distribution (Thema 2.3) roueg a Richtung Nacharbecht oder ewech vu Features gedriwwen ass?** Dat ass genee d'Lück, déi DORA eleng net gesäit. Zitt béid Zuelesets zesummen a kontrolléiert, ob se eng konsistent Geschicht erzielen.

5. **Wann eng vun eisen DORA-Metriken sech beweegt, hu mir d'Flow-Metrik-Diagnostik, fir ze erklären, firwat?** Eng DORA-Zuel eleng seet Iech, datt eppes geännert huet, net wat. Kontrolléiert, ob Är Equipë "firwat ass d'Lead Time dëse Mount geklommen" mat Donnéeë beäntwere kënnen, oder nëmmen mat Spekulatioun.

6. **Wéi géife sech eis véier DORA-Zuelen änneren, wa mir bewosst probéieren, all eng ze manipuléieren, a géife mir et bemierken?** Gitt Deployment-Frequenz, Lead Time, Change-Failure-Rate a Recovery-Zäit een nom aneren duerch, déi praktesch Uwendung vun der Kärdisziplin vum Thema 1.2 op dëse spezifesche Kader.

## Sekteure-Perspektiv

**Startup.** DORA seng Geschwindegkeetsmetriken kommen normalerweis natierlech fir eng kleng Equipe, déi schonn dacks deployt; déi méi schwéier Disziplin ass et, Change-Failure-Rate a Recovery-Zäit éierlech ze instrumentéieren, amplaz Stabilitéit unzehuelen, well nach näischt schlecht futti gaangen ass. DORA fréi mat och engem informellen Flow-Item-Split (Thema 2.2) ze paaren verhënnert, e falscht Gefill vu Liwwergesondheet eleng ronderëm d'Pipeline-Geschwindegkeet opzebauen.

**Kleng Entreprise.** Déi meescht modern CI/CD- a Versiounskontroll-Plattforme exportéieren Deployment-Frequenz- a Lead-Time-Donnéeë mat minimalem Setup; Deploys mat Incidenter fir d'Change-Failure-Rate ze verbannen brauch typesch méi manuelle Opwand. Fänkt mat deenen zwou Geschwindegkeetsmetriken un a füügt d'Stabilitéitsverfollegung derbäi, soubal en informellt Incident-Log existéiert, géint dat verlinkt ka ginn.

**Grouss Entreprise.** Dem DORA säi gréissten bleiwende Wäert op dëser Skala ass fair, konsequent equipeiwwergräifend Vergläichbarkeet fir Plattforminvestitiounsentscheedungen. Standardiséiert Definitioune organisatiounswäit (Thema 1.4), automatiséiert d'Instrumentéierung zentral, a paart all DORA-Rapport mat enger Flow-Distribution-Siicht, sou datt d'Direktioun Pipeline-Geschwindegkeet a Wäertmëschung zesumme gesäit, net dat eent ouni dat anert.

**Ëffentlech Verwaltung.** DORA-Metriken ginn engem Moderniséierungsprogramm nach ëmmer e verdeedegbare, fuerschungsbaséierte Wee, fir Iwwerwaachungsorganer Verbesserung vun der Liwwermechanik ze weisen. Rapportéiert all véier Metriken zesumme, pickt ni déi schmeechelhaft Hälft eraus, a paart se mat der Flow Distribution, sou datt de Rapport och déi méi schwéier, méi wichteg Fro beäntwert, wat déi méi séier Pipeline tatsächlech liwwert.

## Beispiller

**Grouss Entreprise.** De Plattform-Moderniséierungsprogramm vun enger grousser Telekommunikatiounsfirma huet all véier DORA-Metriken konsequent iwwer véierzeg Produktequipë instrumentéiert a iwwer uechtzéng Méint eng echt Bewegung vu Low-Performer- zu High-Performer-Bänner gewisen, Deployment-Frequenz ongeféier ëm de Faktor zéng erop, Lead Time vu Wochen op Deeg erof, Change-Failure-Rate konstant gehalen. E Verwaltungsratsmember, deen d'Presentatioun iwwerpréift huet, huet eng Fro gestallt, déi d'DORA-Zuelen eleng net beäntwere konnten: wéi vill vun där méi séier Liwwerung war nei Clientswäert versus Nacharbecht. D'Engineering-Organisatioun hat keng Äntwert, bis se d'Quartal drop Flow-Item-Klassifikatioun adoptéiert huet, déi gewisen huet, datt d'Feature-Aarbecht als Undeel vum Gesamtoutput tatsächlech gefall war, och wann dem DORA seng Geschwindegkeetszuele sech verbessert hunn, e Befund, deen d'Prioritéite fir d'nächst Joer vum Programm nei geformt huet.

**Ëffentlech Verwaltung.** D'IT-Moderniséierungsbüro vun enger Staatsregierung huet DORA-Metriken als Vertragsbedingung ugeholl, fir d'Liwwerfäegkeet vun e puer konkurréierende Fournisseur-Equipë ze vergläichen, eng effektiv Notzung vun der Vergläichbarkeet vum Kader. D'hoch Deployment-Frequenz vun engem Fournisseur huet sech, soubal d'Change-Failure-Rate niewendrun verlaangt gouf, als mat enger bal dräimol méi héijer Feelerquote wéi bei senge Konkurrenten korreléiert erausgestallt, eng Informatioun, déi direkt d'Entscheedung vum Büro iwwer d'Vertragserneierung informéiert huet. D'Büro huet spéider eng Flow-Distribution-Ufuerderung zu deene selwechte Verträg derbäigesat, nodeems et entdeckt huet, datt de Fournisseur mat de beschten DORA-Zuelen och deen war, deen de klengsten Undeel vun der Kapazitéit fir déi Sécherheetssanéierungsaarbecht ausginn huet, déi de Vertrag spezifesch verlaangt huet.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der gudder Adoptioun vun DORA, bannent sengem richtegen Ëmfang, ass eng verdeedegbar, beweisbaséiert Äntwert op "gëtt eis Liwwer-Pipeline méi séier a méi sécher", wat eng vun de méi handhabbare Froen an der Engineering bleift, déi een mat Sécherheet beäntwere kann. Dës Äntwert justifizéiert Plattform- a Tooling-Investitioun mat reellen Zuelen a léisst d'Direktioun konkurréierend Investitioune op enger fairer, konsequenter Basis vergläichen, genee wéi et ëmmer gemaach huet.

D'Gesamtbesëtzkäschte (TCO) sinn déi Integratiounsaarbecht, déi Deploy-Evenementer mat Incident-Opzeechnunge fir Change-Failure-Rate a Recovery-Zäit verbënnt, net trivial iwwer eng grouss, heterogen Tooling-Landschaft. Déi zousätzlech Käschte vun der Paarung vun DORA mat de Flow-Framework-Themen méi fréi an dësem Deel si relativ kleng, well d'Flow-Item-Klassifikatioun eng Berichtskonventioun ass, déi iwwer bestoend Aarbecht geluecht gëtt, keen parallelt Moossungssystem, an de Retour, genee dee Wäertmëschung-blannen Fleck ze fänken, deen d'Telekommunikatiounsbeispill hei driwwer illustréiert, ass déi bescheiden zousätzlech Investitioun well wäert.

## Anti-Musteren a Falen

- **DORA als dat ganzt Bild vun der Liwwergesondheet behandelen:** de Manipulatiounsvektor, géint deen dem Thema seng Plazéierung designt ass. Eng Organisatioun ka wierklech exzellent DORA-Zuelen presentéieren, séier, dacks, stabil Deployen, während hire tatsächleche geliwwerte Wäert roueg a Richtung Nacharbecht oder ewech vu Features verréckelt ass, an dem DORA seng véier Metriken eleng wäerten dës Verréckelung ni verroden, well se ni designt goufen, se ze moossen. De Guardrail ass, all DORA-Rapport mat der Flow Distribution (Thema 2.3) ze paaren, sou datt eng séier, stabil Pipeline, déi déi falsch Aarbechtsmëschung liwwert, siichtbar ass, amplaz fir echt Liwwergesondheet gehale ze ginn.
- **Nëmmen d'Geschwindegkeetshälft vun DORA rapportéieren:** defetéiert dem Kader seng zentral Erkenntnis, datt Geschwindegkeet a Stabilitéit bei Héich-Performer zesumme goen.
- **DORA-Metriken an individuelle Leeschtungsevaluatioune benotzen:** brécht dem Kader seng statistesch Validitéit a invitéiert zu staarker Manipulatioun.
- **Equipë mat inkonsistenten Definitioune vergläichen:** produzéiert Verglécher, déi fair ausgesinn, awer et net sinn.
- **Selwer beriicht DORA-Zuelen amplaz pipeline-instrumentéierter:** féiert genee de Biais an, deen de Kader designt gouf, fir ze eliminéieren.
- **DORA als diagnostesch amplaz als Zesummefaassung behandelen:** léisst eng Equipe onfäeg ze erklären, firwat eng Zuel sech beweegt huet, ouni d'Flow-Metrik-Schicht dorënner.

## Reifegradmodell

- **Niveau 1, Ufank:** DORA-Metriken, wann iwwerhaapt verfollegt, sinn selwer beriicht, inkonsistent definéiert a ni mat Flow-Donnéeë gepaart.
- **Niveau 2, Entwécklung:** E puer Equipë instrumentéieren DORA aus der Pipeline, mä Definitioune variéieren, an et gëtt keen Flow-Distribution-Géigenhändler, géint deen ee kontrolléiere kann.
- **Niveau 3, Standardiséierung:** All véier DORA-Metriken ginn konsequent aus Pipeline- an Incident-Donnéeë instrumentéiert, mat gedeelte Definitiounen, a ginn routinemässeg niewent der Flow Distribution gewisen.
- **Niveau 4, Management:** DORA a Flow-Metriken ginn als Standardpaarung op all Niveau vun der Organisatioun zesumme iwwerpréift, an DORA gëtt ni fir individuell Evaluatioun benotzt.
- **Niveau 5, Orchestratioun:** D'Organisatioun kann op spezifesch Fäll weisen, wou d'Flow Distribution e Wäertmëschung-Problem gefaange huet, dee exzellent DORA-Zuele eleng verstoppt haten, a benotzt béid Kadere bewosst fir déi ënnerscheedlech Froen, déi all eenzelne beäntwert.

## Iddie fir d'Diskussioun

1. Wou plazéieren eis véier DORA-Metriken eis haut éierlech um Spektrum vun de Leeschtungsniveauen?
2. Kéinten eis DORA-Zuelen exzellent ausgesinn, während eis Flow Distribution roueg ofgedriwwen ass? Hu mir jee kontrolléiert?
3. Huet jee een eng DORA-Zuel benotzt, fir eng Persoun ze beuerteelen, och informell?
4. Wann e Konkurrent seng DORA-Zuelen publizéiere géif, géifen eis favorabel vergläichen, a géif dat Verglach eis tatsächlech soen, wien méi reellen Wäert liwwert?

## Wichtegst Erkenntnisser

- DORA seng véier Metriken, **Deployment-Frequenz, Lead Time, Change-Failure-Rate a Recovery-Zäit**, paare Geschwindegkeet mat Stabilitéit vun Design aus a bleiwe wierklech fuerschungsvalidéiert.
- Dëst Buch plazéiert DORA **als lescht an dësem Deel**, well et d'Pipeline moosst, net de Wäert, deen doduerch fléisst; paart et mat der Flow Distribution (Thema 2.3) fir dat méi komplett Bild.
- Dem Thema säi zentrale Manipulatiounsvektor ass, **exzellent DORA-Zuelen mat komplett Liwwergesondheet ze verwiesselen**; de Guardrail ass, DORA ëmmer niewent der Flow Distribution ze rapportéieren.
- **Benotzt ni DORA-Metriken an individuelle Leeschtungsevaluatiounen**; dem Kader seng Validitéit hänkt vu Moossung um Systemniveau of, net um individuellen Niveau.
- Benotzt **Flow-Metriken als diagnostesch Schicht** ënnert dem DORA seng Zesummefaassungszuelen, wann eng dovun sech beweegt.

## Referenzen a weiderféierend Lektür

- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
