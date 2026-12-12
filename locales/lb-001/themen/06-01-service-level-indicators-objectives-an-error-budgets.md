# 6.1 Service Level Indicators, Objectives an Error Budgets

## Iwwerbléck a Motivatioun

**[Site Reliability Engineering](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, d'Disziplin, déi bei Google Pionéierarbecht geleescht huet an am Buch *Site Reliability Engineering* dokumentéiert ass, huet e Wortschatz bäigedroen, op deem dëst Thema direkt opbaut: e **Service Level Indicator (SLI)** ass e direkt gemoossent Signal vun der Gesondheet vun engem Service, Ufro-Latenz, Feelerrate, Verfügbarkeet. E **Service Level Objective (SLO)** ass de Zilberäich fir dësen Indicator, zum Beispill 99,9 % vun den Ufroen erfollegräich bannent 200 Millisekonnen. An e **Error Budget** ass de erlaabte Mangel, déi 0,1 % vun den Ufroen, déi feelschloe dierfen, net als Defekt behandelt, deen ze eliminéieren ass, mä als ausgebar Ressource, déi bewosst benotzt ka ginn, fir Risiko anzegoen: eng riskant Ännerung liwweren, en Experiment duerchféieren oder einfach unerkennen, datt perfekt Zouverlässegkeet weder erreechbar nach, iwwer e gewëssene Punkt eraus, hir Käschte wäert ass.

Dës lescht Iddi, den Error Budget als ausgebar Ressource amplaz als Zuel, déi no Null ze minimiséieren ass, ass dat eenzegt wichtegst Konzept an dësem Thema an arguabel an dësem ganzen Deel. Si léist eng Spannung, déi vill Organisatiounen plagt: Engineering wëll Features liwweren a vernünfteg Risike goen; Operatiounen wëllen maximal Stabilitéit. Ouni e gedeelte, quantifizéierten Error Budget gëtt dat zu enger endlos, politesch gelueden Verhandlung. Mat engem gëtt et eng einfach, objektiv Regel: ausgi fräi, solang Budget do ass, verlangsamt a prioritiséiert automatesch Stabilitéitsaarbecht, soubal en ausgeschäpft ass. Dat verwandelt eng philosophesch Meenungsverschiddenheet an eng arithmetesch.

Fir grouss Equipë maachen SLOs an Error Budgets Zouverlässegkeet moossbar a verhandelbar, amplaz en onerreechbaren, onbenannten Absolutt, deen all Equipe roueg verfehlt, wärend se sech vague schëlleg fillt. Entreprisen benotzen SLOs, fir kloer, vertraglech Erwaardungen tëscht Equipë a mat Clienten ze setzen; ëffentlech Organisatiounen, déi kritesch ëffentlech Infrastruktur bedreiwen, benotzen se, fir verdeedegbar, ëffentlech justifizéierbar Zouverlässegkeetsziler ze setzen, amplaz e onméigleche Standard vu Perfektioun, deen kee reellt System erhale kann.

## Grondprinzipien

- **100 % Zouverlässegkeet ass fir bal all System dat falscht Zil.** Si ass normalerweis onerreechbar, a se iwwer e gewëssene Punkt ze verfollegen tauscht aktiv Geschwindegkeet fir keen sënnvollen Notzvirdeel.
- **E SLO soll reflektéieren, wat Benotzer tatsächlech bemierken an interesséiert,** net eng arbiträr ronn Zuel, déi gewielt gouf, well se berouegend kléngt.
- **Den Error Budget mécht Zouverlässegkeet zu enger ausbarer Ressource** a gëtt souwuel Engineering wéi Operatioune eng gedeelt, objektiv Regel dofir, wéini séier ze liwweren a wéini ze verlangsamen.
- **SLIs musse vun der tatsächlecher Erfahrung vum Benotzer gemooss ginn,** wou méiglech, net nëmmen vun der selwer gemellter Gesondheet vun engem internen System.
- **D'Ausschöpfung vum Error Budget léist eng viraus bestëmmt, vereinbart Äntwert aus,** keen Ad-hoc-Argument all Kéier, wann et geschitt.

## Recommandatiounen

### SLIs wielen, déi echt Benotzererfahrung reflektéieren

Wielt Indicatoren, déi esou no wéi méiglech un der tatsächlecher Benotzererfahrung gemooss ginn: Ufro-Erfollegsrate a Latenz, gemooss um Edge oder Load Balancer, net nëmmen intern Service-Health-Checks, déi "gesond" mellen kënnen, wärend Benotzer richteg Problemer erliewen. E SLI, deen eppes moosst, wat de Benotzer ni tatsächlech bemierkt, eng intern Komponent, déi technesch ukomm ass, wärend d'Gesamtufro trotzdem feelschléit, moosst dat Falscht, egal wéi einfach en ze instrumentéieren ass.

### D'SLO-Zil op Basis vun deem setzen, wat Benotzer tatsächlech brauchen, net eng arbiträr ronn Zuel

Widdersteet dem Reflex, e Zil wéi "99,99 % Uptime" ze setzen, einfach well et beandrockend rigoréis kléngt. Recherchéiert amplaz, wéi en Zouverlässegkeetsniveau Benotzer wierklech bemierken an interesséiert, informéiert duerch historesch Incident-Donnéeën, Benotzerfuerschung an déi demonstréiert Käschte fir all zousätzlechen Inkrement vun der Zouverlässegkeet, well de Wee vun 99,9 % op 99,99 % dacks vill méi Engineering-Opwand kascht wéi de Wee vun 99 % op 99,9 %, fir en ofhuelenden an schlussendlech vernoléissegbaren, vum Benotzer wahrnehmbare Virdeel.

### Den Error Budget als ausgebar Ressource mat enger viraus bestëmmter Äntwert op d'Ausschöpfung behandelen

Berechent den Error Budget direkt aus dem SLO (e 99,9-%-Verfügbarkeetsziel iwwer 30 Deeg erlaabt ongeféier 43 Minutte Downtime) a verfollegt d'Ausgab dergéint kontinuéierlech. Vereinbart am Viraus, virun all spezifeschem Incident, wat geschitt, wann de Budget ausgeschäpft ass: eng heefeg, effektiv Politik ass, datt d'Feature-Aarbecht pauséiert an d'Prioritéit vun der Equipe automatesch op Zouverlässegkeetsaarbecht wiesselt, bis de Budget sech erholl huet. Dës viraus bestëmmt Regel entfernt d'Noutwendegkeet, d'Ofwäiung ënner Drock bei all eenzelen Incident nei ze verhandelen.

### Den Error Budget benotzen, fir bewosst, informéiert Risikoentscheedungen ze treffen

E gesonden, net ausgegebene Error Budget ass näischt, wat ee behält; et ass d'Erlaabnis, vernünfteg Risiken anzegoen, eng Ännerung mat erhéichtem, awer akzeptabelem Risiko ze liwweren, en Chaos-Engineering-Experiment duerchzeféieren (dem Schwësterbuch `software-engineering-guide` säin Chaos-Engineering-Thema deckt dat direkt of) oder eng riskant Architekturännerung ze akzeptéieren, well de Budget spezifesch existéiert, fir bewosst ausgi ze ginn, amplaz onberéiert opbewahrt ze ginn. En Error Budget, deen ni ausgi gëtt, suggeréiert entweder eng iwwermësseg konservativ Equipe oder e SLO, dee relativ zu der tatsächlech erreechter Zouverlässegkeet ze lass gesat ass, allen zwee wäert, ënnersicht ze ginn.

### SLOs periodesch iwwerpréiwen a nei opleeën, baséiert op Beweiser, net op Trägheet

E SLO, dee viru Joren gesat gouf, reflektéiert vläicht net méi aktuell Benotzererwaardungen, Systemarchitektur oder Geschäftsprioritéiten. Iwwerpréift SLOs a regelméissegem Rhythmus, kontrolléiert déi historesch erreecht Zouverlässegkeet, Benotzerfeedback a ob d'Zil nach ëmmer e sënnvolle Kompromëss-Punkt duerstellt, amplaz entweder e liicht erreechtent Zil, dat ugezunn kéint ginn, fir anzwousch anescht méi Geschwindegkeet z'erméiglechen, oder en onrealistescht, dat d'Equipe effektiv opginn huet, z'erfëllen.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Kee formelle SLO (implizit "sou zouverlässeg wéi méiglech") | Keen Opwand, fir opzesetzen | Endlos, ongrënnt Verhandlung tëscht Geschwindegkeet a Stabilitéit; keng gedeelt Regel |
| Aspirativ, ganz héicht SLO (99,99 %+) | Signaliséiert Eescht iwwer Zouverlässegkeet | Dacks onnéideg Käschten; ofhuelend Retouren iwwer dat eraus, wat Benotzer tatsächlech bemierken |
| Beweisbaséiert, benotzererfahrung-gegrënnt SLO | Reflektéiert wierklechen Wäert; verdeedegbar an erreechbar | Brauch reell Donnéeën an Analyse, fir korrekt gesat ze ginn |
| Error Budget mat viraus bestëmmter Ausschöpfungsäntwert | Entfernt Ad-hoc-Verhandlung; objektiv, séier Entscheedungsfindung | Brauch organisatoresch Zoustëmmung an Disziplin, fir déi viraus bestëmmt Regel tatsächlech anzehalen |

D'zentral Spannung ass **Aspiratioun versus Erreechbarkeet**. E héicht, aspirativt SLO fillt sech un, wéi wann et Eescht iwwer Qualitéit signaliséiert, awer Zouverlässegkeet iwwer dat eraus ze verfollegen, wat Benotzer tatsächlech bemierken, tauscht reell Geschwindegkeet fir keen wierkleche Virdeel, an en onrealistescht Zil, dat d'Equipe ni tatsächlech erfëllt, léiert jiddereen, dat SLO guer net méi eescht ze huelen. Léist d'Spannung, andeems Dir d'SLO a reelle Beweiser grënnt, wat bemierken Benotzer, wat huet de System historesch erreecht, wat kascht all zousätzlechen Inkrement, amplaz an Aspiratioun oder dem Wonsch, op enger Scorekaart rigoréis auszegesinn.

## Froen fir mat Ärem Team ze diskutéieren

1. **Ass eist aktuellt SLO a Beweiser doriwwer gegrënnt, wat Benotzer tatsächlech bemierken, oder gouf et aspirativ gesat, well eng héich Zuel passend eescht gefillt huet?** Verfollegt den Urspronk vun Ärem aktuellen Zil, wann Dir kënnt, a bewäert éierlech, ob et reell Benotzerfuerschung oder Engineering-Intuitioun eleng reflektéiert.

2. **Hu mir eng viraus bestëmmt, vereinbart Äntwert op d'Ausschöpfung vum Error Budget, oder gëtt d'Ofwäiung all Kéier nei verhandelt, wann et geschitt?** Wann déi éierlech Äntwert dat Lescht ass, ass dës Lück et wäert, zougemaach ze ginn, ier den nächsten Incident d'Argument ënner Drock erzwéngt.

3. **Gëtt eise Error Budget jee tatsächlech bewosst ausgi, fir eng berechent Risikoännerung oder en Experiment, oder gëtt en nëmmen zoufälleg duerch Incidenter verbraucht?** E Budget, dee ni bewosst ausgi gëtt, kéint op eng iwwermësseg virsiichteg Equipe hiweisen, déi legitim Méiglechkeeten verpasst, déi de Budget erméiglechen soll.

4. **Sinn eis SLIs vun der wierklecher Benotzererfahrung gemooss, oder vun internem Systemgesondheet, déi vläicht net reflektéiert, wat Benotzer tatsächlech begéinen?** Kontrolléiert Är aktuell Instrumentéierung géint dës spezifesch Ënnerscheedung; et ass eng heefeg Lück, och an soss reife Zouverlässegkeetsprogrammer.

5. **Wéini hu mir eist SLO fir d'lescht géint aktuell Beweiser iwwerpréift, an huet sech eppes geännert, Benotzererwaardungen, Systemarchitektur, Geschäftsprioritéiten, wat eng Iwwerschaffung justifizéiere géif?** Wann Dir Iech un keng rezent Iwwerpréifung erënnere kënnt, ass dës Absenz selwer et wäert, diskutéiert ze ginn.

6. **Wat géif et eis, un Engineering-Opwand, kaschten, eist aktuellt SLO ëm eng zousätzlech "Nonn" vun der Zouverlässegkeet erop ze setzen, a wier dës Käschte duerch iergendeen wierklechen Benotzervirdeel gerechtfäerdegt?** Dës konkret Käschten-Nëtzen-Rahmung hëlleft, d'Aspiratioun-versus-Erreechbarkeet-Spannung a reellen Zuelen amplaz abstrakter Präferenz ze verankeren.

## Sekteure-Perspektiv

**Startup.** Formell SLOs sinn ganz fréi dacks onnéideg, wann d'Equipe direkt an informell op Zouverlässegkeetsprobleemer reagéiere kann. Féiert op d'mannst e rau, informellt SLO an, soubal Dir richteg bezuelend Clienten hutt, déi vun der Uptime ofhänken, well d'Disziplin vun engem expliziten Zil, och engem lass verfollegten, hëlleft, Zouverlässegkeetsaarbecht géint de Featuredrock méi fréi ze prioritiséieren, wéi déi meescht jonk Firmen un denken.

**Kleng Entreprise.** Déi meescht modern Hosting- an Observabilitéits-Plattforme mellen Basis-Uptime- a Latenzdonnéeë mat minimale Setup; benotzt dëst, fir e einfacht, erreechbart SLO ze setzen, amplaz en aspirativt, dat Dir mat limitéierter operationeller Kapazitéit net realistesch verfollege kënnt oder drop handele kënnt.

**Grouss Entreprise.** SLOs op dëser Skala ënnerstëtzen dacks vertraglech Service Level Agreements mat reelle finanzielle Konsequenzen, wat beweisbaséiert Zilsetzung an diszipliné Error-Budget-Management besonnesch wichteg mécht. Investéiert an echt benotzererfahrung-gegrënnt SLIs amplaz bequem intern Health-Checks, a etabléiert déi viraus bestëmmt Ausschöpfungsäntwert-Politik formell, mat Exekutiv-Zoustëmmung, ier se ënner Drock gebraucht gëtt.

**Ëffentlech Verwaltung.** Zouverlässegkeetsziler vum ëffentleche Sekteur fir kritesch Infrastruktur droen heiansdo rechtlecht oder regulatoreschent Gewiicht, an en onrealistescht, net erreechtent Zil, dat während engem Audit oder engem ëffentlechen Incident entdeckt gëtt, beschiedegt d'institutionell Glafwürdegkeet wesentlech. Setzt Ziler op Basis vu wierklechem, dokumentéiertem Benotzer- a Missiounsbedarf, a sidd ëffentlech transparent iwwer déi bewosst Ofwäiung, déi en Error Budget duerstellt, amplaz e onerreechbare Standard vu Perfektioun ze implizéieren.

## Beispiller

**Grouss Entreprise.** Eng Cloud-Späicherfirma hat jorelaang "maximal Uptime" ouni formelle SLO ugezielt, wat zu enger chronescher, ongeléister Spannung tëscht dem Produktteam (dat Features séier liwwere wollt) an dem Infrastrukturteam (dat maximal Virsiicht wollt) gefouert huet, déi bei all Release-Planungsmeeting nei ausgestridden gouf. D'Adoptioun vun engem formelle 99,95-%-Verfügbarkeets-SLO mat engem expliziten Error Budget an enger viraus bestëmmter Politik, Feature-Aarbecht pauséiert automatesch, wann de Budget ausgeschäpft ass, huet déi widderhuelend Verhandlung komplett geléist: allen zwou Equipë konnten déiselwecht Zuel gesinn an op deeselwechte Regel eens ginn, an d'Firma huet eng moossbar Erhéijung vun de gelieferte Features wärend Perioden mat gesondem Budget gemellt, niewent enger moossbarer, bewosster Verlangsamung wärend den zwou Perioden am folgende Joer, an deenen de Budget wierklech ausgeschäpft war, genee esou, wéi d'Politik et virgesinn huet.

**Ëffentlech Verwaltung.** Dem ëffentleche Alertsystem vun engem nationale Wieterdéngscht huet jorelaang ënner enger informeller Erwaardung "ëmmer verfügbar" geschafft, ouni dokumentéiert Zil a mat bedeitendem, net adresséiertem operationellem Stress fir d'On-Call-Equipe, déi probéiert huet, en net ausgeschwatenen, effektiv onméigleche Standard ze erfëllen. E nei ugeholl formellt SLO, 99,9 % Verfügbarkeet mat enger kloer kommunizéierter ëffentlecher Erklärung vum Error Budget, huet der Operatiounsequipe explizit, verdeedegbar Erlaabnis ginn, geplangte Wartungsfënstere bannent dem Budget ze plangen, eppes, wat déi virdrun net ausgeschwate "ëmmer verfügbar"-Erwaardung politesch schwéier gemaach hat, och wann et wierklech fir d'laangfristeg Systemgesondheet néideg war. Ëffentlech Kommunikatioun, déi d'Error-Budget-Konzept direkt erkläert, amplaz et ze verstoppen, gouf als Zeeche vu éierlecher, reifer operationeller Praxis amplaz als Schwächung vum Engagement fir Servicequalitéit favorabel opgeholl.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der formeller Adoptioun vu SLOs an Error Budgets ass, eng soss endlos, politesch deier Verhandlung tëscht Geschwindegkeet a Stabilitéit mat enger eenzeger, gedeelter, objektiver Regel ze léisen. D'Cloud-Späicher-Beispill hei driwwer weist dat konkret: Joren vu widderhuelender, ongeléister Spannung tëscht zwou Equipë goufen duerch en eenzegt formellt Zil an eng viraus bestëmmt Politik geléist, wat bedeitend organisatoresch Energie fräigesat huet, déi virdru an d'widderhuelend Neiverhandlung vun deemselwechte Kompromëss gaangen ass.

D'Gesamtbesëtzkäschte (TCO) enthalen den Analyseopwand, fir en beweisbaséiert Zil korrekt ze setzen, an d'Disziplin, déi viraus bestëmmt Ausschöpfungsäntwert och ënner Drock anzehalen, e besonnesch gewënschten Feature trotzdem ze liwweren. Dës Disziplinkäschte si reell, awer vill méi niddreg wéi déi lafend Käschte vun enger ongeléister, chronescher Verhandlung, déi organisatoresch Energie an all Planungszyklus onbestëmmt verbraucht.

## Anti-Musteren a Falen

- **E aspirativt SLO ouni Beweiser dohannert setzen:** produzéiert en onrealistescht Zil, dat d'Equipe net méi eescht hëlt, oder e onnéideg deiert, dat e Virdeel verfollegt, deen d'Benotzer net bemierken.
- **Keng viraus bestëmmt Äntwert op d'Ausschöpfung vum Error Budget:** erzwéngt dat selwecht schwiereg Ofwäiungsargument ënner Drock all Kéier, wann et geschitt.
- **SLIs vun internem Systemgesondheet amplaz echter Benotzererfahrung moossen:** kann "gesond" mellen, wärend Benotzer richteg Problemer erliewen.
- **E gesonde Error Budget ni bewosst ausginn:** kann op iwwermësseg Virsiicht a verpasst legitim Méiglechkeet hiweisen.
- **E Zil eemol setzen an ni nei bekucken:** e SLO ka verale ginn, wann Benotzererwaardungen, Architektur a Prioritéite sech änneren.
- **D'Error-Budget-Politik ënner Drock als fakultativ behandelen:** eng viraus bestëmmt Regel, déi iwwerschriwwe gëtt, soubal et onbequem ass, bitt kee reelle Entscheedungswäert.

## Reifegradmodell

- **Niveau 1, Ufank:** Zouverlässegkeetsziler si implizit oder aspirativ, ouni formell definéiert SLO, SLI oder Error Budget.
- **Niveau 2, Entwécklung:** E puer Servicer hunn en informellt SLO, mä SLIs reflektéiere vläicht net echt Benotzererfahrung, a keng viraus bestëmmt Ausschöpfungspolitik existéiert.
- **Niveau 3, Standardiséierung:** Beweisbaséiert SLOs mat echte Benotzererfahrungs-SLIs an enger viraus bestëmmter Error-Budget-Ausschöpfungspolitik si konsequent iwwer kritesch Servicer etabléiert.
- **Niveau 4, Management:** Error Budgets ginn aktiv a bewosst fir berechent Risikoannam ausgi, a SLOs ginn a regelméissegem, beweisbaséiertem Rhythmus iwwerpréift an nei opgeluecht.
- **Niveau 5, Orchestratioun:** SLOs an Error Budgets si organisatiounswäit als gedeelte, objektive Mechanismus fir d'Balance tëscht Geschwindegkeet a Stabilitéit integréiert, an d'Organisatioun kann op spezifesch Entscheedunge weisen, déi de Kader erméiglecht huet, déi eng ongegrënnt Verhandlung net esou effektiv geléist hätt.

## Iddie fir d'Diskussioun

1. Ass eist aktuellt SLO a Beweiser gegrënnt, oder an Aspiratioun?
2. Hu mir eng viraus bestëmmt Äntwert op d'Ausschöpfung vum Error Budget, déi mir ënner Drock tatsächlech aihale géifen?
3. Wéini hu mir fir d'lescht e gesonde Error Budget bewosst fir e berechent Risiko ausgi?
4. Moossen eis SLIs wierklech Benotzererfahrung oder bequem intern Health-Checks?
5. Wat géif et eis kaschten, eist SLO ëm eng zousätzlech "Nonn" ze erhéijen, an wier dës Käschte gerechtfäerdegt?

## Wichtegst Erkenntnisser

- E **Service Level Indicator (SLI)** moosst wierklech Benotzererfahrung; e **Service Level Objective (SLO)** ass säin beweisbaséierten Ziel; en **Error Budget** ass de bewosst ausbare erlaabte Mangel.
- **100 % Zouverlässegkeet ass normalerweis dat falscht Zil**; grënnt Äert SLO dorun, wat Benotzer tatsächlech bemierken a wat all zousätzlechen Inkrement wierklech kascht.
- Behandelt den Error Budget als **ausgebar Ressource mat enger viraus bestëmmter Ausschöpfungsäntwert**, déi d'Noutwendegkeet entfernt, Geschwindegkeet-versus-Stabilitéit all Kéier ënner Drock nei ze verhandelen.
- Moosst SLIs vun **echter Benotzererfahrung**, net nëmmen bequemen internen Health-Checks.
- **Iwwerpréift an iwwerschafft SLOs periodesch,** baséiert op Beweiser, well e verale Zil säi Wäert verléiert, wann de System an seng Benotzer sech änneren.

## Referenzen a weiderféierend Lektür

- *Site Reliability Engineering: How Google Runs Production Systems*, vum Betsy Beyer, Chris Jones, Jennifer Petoff a Niall Richard Murphy (Hrsg.) (de Grondlagentext, deen SLIs, SLOs an Error Budgets definéiert).
- *The Site Reliability Workbook*, vum Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara a Stephen Thorne (Hrsg.) (praktesch Orientéierung bei der Ëmsetzung vu SLOs an Error Budgets).
- *Implementing Service Level Objectives*, vum Alex Hidalgo (e ëmfaassenden, praktikerfokusséierte Leitfuedem fir den Design an d'Operationaliséierung vu SLOs).
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (d'Bezéiung tëscht Zouverlässegkeetspraxis a Liwwerleeschtung).
