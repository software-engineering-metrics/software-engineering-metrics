# 1.1 Firwat Softwareengineering moossen

## Iwwerbléck a Motivatioun

Softwareengineering wiersst sech géint d'Moossen op eng Aart, wéi d'Fabrikatioun et net mécht. Eng Fabrikatiounsstrooss produzéiert identesch Eenheeten, dofir seet d'Zielen dovun iwwer eppes Reells. Softwarearbecht produzéiert Eenzelstécker ënner dauernd wiessele Viraussetzungen, dofir seet eng naiv Zielung, vu Commits, vu Zeilen, vu zougemaachten Tickets, bal näischt iwwer de geliwwerte Wäert. Dës Lück tëscht der Schwieregkeet, Softwarearbecht ze moossen, an dem ganz reelle Bedierfnes ze wëssen, ob et gutt leeft, ass de Raum, an deem dëst ganzt Buch lieft. Dëst Thema geet drëm, déi Lück éierlech zou ze maachen: net andeems een esou deet, wéi wier Softwarearbecht esou zielbar wéi Widgeten, mä andeems een präzis ass, wat Moossen fir eng Engineering-Organisatioun maache kann a wat net.

Moossen existéiert, fir Froen ze beäntweren, déi eng Organisatioun soss net mat Sécherheet beäntwere kann: gëtt eis Liwwerung méi séier oder méi lues, gëtt d'Qualitéit besser oder méi schlecht, brennen d'Ingenieuren aus, rentéiert dës Investitioun sech. Ouni Metriken ginn dës Froen vun deem beäntwert, dee sech am Raum am séchersten ausdréckt, meeschtens déi eelst oder iwwerzeegendst Persoun, an déi Äntwert ass dacks falsch. Équipë vum [Softwareengineering](https://en.wikipedia.org/wiki/Software_engineering), déi Moossen iwwersprangen, vermeiden net, Uerteeler iwwer hir eege Leeschtung ze fällen. Si fällen déi Uerteeler just op Basis vu Gefill, Anekdoten a Recency-Bias amplaz op Basis vu Beweiser.

Fir grouss Equipen héiert dat op, e Schéinen ze sinn, an gëtt strukturell. Eng Equipe vu sechs kann duerch deeglech Gespréicher e gemeinsamt mentalt Modell dovu behalen, wéi et leeft. Eng Departement vu sechshonnert, verdeelt iwwer Zäitzonen a Geschäftsunitéiten, kann dat net. Op där Skala ass e gemeinsame, vertraute Set vun Zuelen deen eenzege praktesche Ersatz fir d'informell Bewosstsinn, dat eng kleng Equipe gratis kritt. D'Entreprisendirektioun brauch Metriken, fir Investitiounen op Dosende vun Equipë ze verdeelen, déi ëm dat selwecht Budget konkurréieren. Regierungs-Engineering-Organisatiounen brauche Metriken, fir géintiwwer Parlamenter an der Ëffentlechkeet ze weisen, datt bewëllegt Gelder reell Kapazitéit produzéiert hunn, net just Aktivitéit. A béide Fäll ass "mir hu fläisseg geschafft" kee Beweis; eng verdeedegbar Zuel ass et.

## Grondprinzipien

- **Moosse fir ze léieren, net fir ze beuerteelen.** Den Haaptzweck vun enger Engineering-Metrik ass et, eng Entscheedung z'informéieren, net eng Persoun oder eng Equipe ze benoten.
- **Eng Zuel ouni Entscheedung ass Dekoratioun.** Wann keng Lecture vun enger Metrik änneren géif, wat Dir als Nächst maacht, gehéiert si net op en Dashboard.
- **Moossen ass e Mëttel, net dat Zil.** D'Zil ass besser Software, méi zouverlässeg geliwwert, vun enger nohalteger Equipe. Metriken existéieren nëmmen, fir deem Zil ze déngen.
- **All Metrik huet e Käschtepunkt.** Instrumentéierung, Iwwerpréifungszäit an d'Risiko vun der Verhalensverzerrung aus dem Thema 1.2 kaschte alleguer eppes. Eng Metrik muss dat zeréckverdéngen.
- **Roueg si ass och eng Entscheedung.** Sech ze entscheeden, eppes net ze moossen, ass eng Wiel mat Konsequenzen, kee neutralen Default.

## Recommandatiounen

### Vun der Entscheedung ausgoen, net vum Dashboard

Ier Dir eppes instrumentéiert, nennt d'Entscheedung, déi d'Metrik informéiere soll. "Mir wëlle wëssen, ob eis nei Deployment-Pipeline d'Zuel vun den Incidenter reduzéiert huet" ass eng Fro an Entscheedungsform; "loosst eis alles verfolgen, wat den Tool exportéiere kann" ass et net. Vun enger Entscheedung zeréckzeschaffen hält de Metriken-Set kleng a mécht all Tile verdeedegbar, wann een freet, firwat et existéiert. Wann Dir d'Entscheedung net nenne kënnt, déi eng Metrik informéiere géif, baut se nach net. Thema 1.3 geet méi déif op d'Resultat-virum-Output-Versioun vun dëser Disziplin an.

### Diagnostesch Notzung vun evaluativer trennen

Eng Metrik, déi benotzt gëtt, fir e Systemproblem ze diagnostizéieren (firwat klëmmt eis Lead Time lues), verhält sech komplett anescht wéi déiselwecht Metrik, wann se benotzt gëtt, fir eng Persoun oder eng Equipe ze evaluéieren (wiem seng Lead Time ass am schlëmmsten). Dat Éischt invitéiert zu Ënnersuchung a Verbesserung. Dat Zweet invitéiert zu Verstoppen a Manipuléieren, well d'Zuel elo eng reputationell oder finanziell Konsequenz dru hänken huet. Entscheet ausdrécklech, schrëftlech, fir wéi eng Notzung eng Metrik ass, a looss ni eng diagnostesch Metrik an déi evaluativ Notzung rutschen, ouni de Risiko bewosst nei ze iwwerduerchduechen. Dës Ënnerscheedung kënnt dauernd duerch dëst Buch erëm a gëtt am Non-Goals-Abschnitt vun der Metriken-Charta formaliséiert, déi am Thema 1.4 beschriwwe gëtt.

### Moossen als Hypothees behandelen, net als Fakt

Eng Metrik ass e Proxy fir dat, wat Iech wierklech wichteg ass, net dat Ding selwer. D'Deployment-Frequenz ass e Proxy fir d'Liwwerkapazitéit, net d'Liwwerkapazitéit selwer. Behandelt all Metrik als Hypothees ënner lafendem Test: verfollegt dës Zuel nach ëmmer dat, wat eis wichteg ass, oder huet d'Welt sech beweegt an de Proxy hannerlooss? Iwwerpréift dës Fro an engem fixen Rhythmus, amplaz unzehuelen, datt eng Metrik, déi virun zwee Joer gutt gewielt gouf, haut nach ëmmer gutt gewielt ass, besonnesch wann sech Tooling, Equipestruktur oder (kuckt Deel 7) d'Natur vun der Aarbecht selwer ännert.

### D'Feele vu Moossen sichtbar maachen

An de grousse Organisatiounen ass déi riskantst Lück net eng schlecht Metrik, mä e Beräich, deen iwwerhaapt keen moosst, well e schwéier ze instrumentéieren ass: Entwéckler-Erfahrung, Reibung tëscht Equipë bei Ofhängegkeeten, d'Erosioun vum institutionelle Wëssen. Nennt dës Lücken ausdrécklech an Ärer Metriken-Charta, amplaz se per Default onsichtbar ze loossen. Eng Organisatioun, déi weess, wat si net mëss, a firwat, steet wäit méi staark do wéi eng, déi roueg vergiess huet, datt dës Beräicher existéieren.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Staark Instrumentéierung, vill Metriken | Breet Siichtbarkeet, manner blann Fläcken | Dashboard-Middegkeet, méi grouss Manipulatiounsfläch, méi héich Ënnerhaltskäschten |
| Minimal, entscheedungsgedriwwe Metriken | Fokus, geréngen Opwand, all Metrik verdeedegbar | Risiko, e neit Problem ausserhalb vum gewielte Set ze verpassen |
| Metriken nëmme fir Diagnos | Encouragéiert éierlech Berichterstattung an Ënnersuchung | D'Direktioun kann se trotzdem informell evaluativ notzen |
| Metriken u Eenzelbeuerteelung gebonnen | Gëtt eng Verantwortlechkeet, einfach un Exekutiven ze erkläre | Staarken Manipulatiounsusporn; schued Vertrauen; moosst meeschtens dat Falscht |

D'zentral Spannung ass **Ofdeckung versus Fokus**, a si gëtt duerch **Diagnos versus Uerteel** verschäerft. Ze wéineg Metriken a Dir entwéckelt blann Fläcken, déi sech just als Kris weisen; ze vill a keen ka bei enger vun hinnen handelen, während all eng, un déi Dir evaluativt Gewiicht hänkt, zu Verzerrung invitéiert. Léist et, andeems Dir minimal an entscheedungsgedriwwe ufänkt, eng Metrik nëmmen derbäisetzt, wann eng spezifesch, genannte Entscheedung se brauch, an déi Grenz vun der reng diagnostescher Notzung ausdrécklech an der Gouvernance-Aarbecht vum Thema 1.4 verdeedegt, amplaz se per Default eroderen ze loossen.

## Froen fir mat Ärem Team ze diskutéieren

1. **Fir all Metrik op eisem aktuellen Dashboard: wéi eng Entscheedung géif eng gutt Lecture an eng schlecht Lecture jeweils ausléisen?** Wann béid Lecturen zu der selwechter Aktioun féieren, oder zu keng Aktioun, ass d'Metrik Dekoratioun. Gitt Äre Dashboard Tile fir Tile duerch a forcéiert fir jidderee vun hinne eng éierlech Äntwert. Dës Übung hallefert e opgeblosenen Dashboard regelméisseg an enger eenzeger Sëtzung, well déi meescht Wucherung aus Metriken entsteet, déi keen ewech hëlt, amplaz aus Metriken, déi een absichtlech aus engem Grond derbäigesat huet, deen nach ëmmer gëlt.

2. **Wéi eng vun eise Metriken ginn diagnostesch benotzt, a wéi eng sinn roueg evaluativ ginn?** Eng Metrik, déi gebaut gouf, fir eng Systembeschränkung ze verstoen, ka dohinner driwen, benotzt ze ginn, fir Equipën oder Persounen ze klasséieren, ouni datt een dat absichtlech entscheet, dacks duerch eng nobäi gesot Bemierkung an engem Review-Meeting, déi zur Gewunnecht gëtt. Soubal dës Dréft geschitt, ass d'Zuel net méi vertrauenswierdeg, well d'Leit elo e Grond hunn, se gutt ausgesinn ze loossen amplaz korrekt. Nennt de virgesinnen Zweck vun all Metrik schrëftlech a kontrolléiert d'aktuell Praxis dergéint.

3. **Wat moossen mir net, well et schwéier ze instrumentéieren ass, a wat kascht eis dës Lück?** Déi geféierlechst blann Fläche si déi, déi ni op en Dashboard kommen, genee well si sech géint einfacht Moossen wieren: Reibung tëscht Equipë bei Ofhängegkeeten, d'Erosioun vum institutionelle Wëssen, oder de rouege Opbau vu fragile Workarounds. Bréngt eng Lëscht vun den Saachen mat, wéinst deenen sech jiddereen privat Suerge mécht, mä déi keen verfollegt, a sidd éierlech, firwat.

4. **Wa mir dës Metrik muer läschen, wien géif et bemierken, a wat géife si verléieren?** Eng Metrik, déi keen vermësse géif, ass eng Metrik, déi keng Entscheedung informéiert. Dës Fro bréngt Vanity-Tiles un d'Liicht, déi nëmmen duerch Trägheet iwwerliewen. Fir eng grouss Organisatioun mat Dosende vun Equipe-Dashboards ass dës Disziplin vum Ausmëschten esou wichteg wéi d'Disziplin, iwwerhaapt nei Metriken derbäizesetzen.

5. **Wat kascht all Metrik op eisem Dashboard wierklech ze produzéieren an z'ënnerhalen, inklusiv der Engineering-Zäit hannert der Instrumentéierung?** Metriken sinn net gratis. Pipelinen, Dashboards an d'Review-Zäit, déi fir d'Diskussioun vun enger Zuel opgewonnt gëtt, droen all eng widderhuelend Käschte, déi liicht ennerschat gëtt, well si op vill kleng Aufgaben verdeelt ass amplaz op eng sichtbar Zeil. Bréngt Äre reelle Instrumentéierungs- an Ënnerhaltsopwand mat a wäit en géint de Wäert fir d'Entscheedung aus der Fro 1 of.

6. **Wou ass Moossen en Ersatz fir Uerteel ginn, a wou ass Uerteel en Ersatz fir Moossen ginn?** Béid Feelermodi sinn real. Eng Equipe, déi all Entscheedung un en Dashboard delegéiert, verléiert dat kontextuellt Uerteel, dat fänkt, wat d'Zuel verpasst; eng Equipe, déi verfügbar Donnéeë zugonschte vun der haardster Stëmm am Raum ignoréiert, widderhëlt genee dat Problem, mat deem dëst Thema ufänkt. D'Zil sinn Metriken, déi d'Uerteel informéieren, net Metriken, déi et ersetzen.

## Sekteure-Perspektiv

**Startup.** Mat eng Handvoll Ingenieuren ass déi meescht vun deem, vir wat dëst Thema warnt, d'Dréft zur evaluativer Notzung, blann Flächen, Dashboard-Opblosung, einfach ze vermeiden, einfach well jiddereen deeglech schwätzt. D'Risiko ass dat Géigendeel: Moossen komplett ze iwwersprangen, well et sech wéi Overhead usäit, deen sech d'Equipe net leeschte kann. Wielt zwou oder dräi Froen an Entscheedungsform (liwwere mir séier genuch, hält d'Qualitéit) an instrumentéiert nëmmen déi.

**Kleng Entreprise.** Ouni dedizéiert Plattform- oder Donnéeëequipe verléisst Iech op dat, wat Är bestoend Tools schonn rapportéieren, amplaz eege Instrumentéierung ze bauen. Den Dashboard vun engem Bezuelprozessor, d'Äntwertmetriken vun engem Support-Tool an d'Build-Geschicht vun Ärem CI-Provider decke meeschtens d'Entscheedungen of, déi am wichtegsten sinn. Widdersetzt Iech der Versuchung, eng dedizéiert Engineering-Analytics-Plattform ze kafen, ier Dir bewisen hutt, datt Dir op dat handelt, wat si Iech seet.

**Grouss Entreprise.** Dat Haaptrisiko si Metriken, déi roueg vun diagnostescher zu evaluativer Notzung driwwen, wéi si duerch d'Managementniveauen eropgereecht ginn, an Dashboards, déi duerch Akkretioun wuessen, well keen d'Aufgab vum Ausmëschten huet. Gouvernance (Thema 1.4) ass op dëser Skala net fakultativ. Standardiséiert Definitioune iwwer Geschäftsunitéiten hannen, a baut e regelméissegen Ofschafungs-Review an d'Metrikeprogramm selwer an.

**Ëffentlech Verwaltung.** Metriken hunn hei dacks gesetzlecht oder budgetär Gewiicht, wat souwuel de Wäert vum Richtegmaachen wéi och d'Käschte vum Falschmaachen erhéicht. Eng Zuel, déi engem Parlament oder engem Iwwerwaachungsorgan gemellt gëtt, brauch eng dokumentéiert Methodologie, eng stabil Definitioun iwwer d'Berichtsperioden a Éierlechkeet iwwer hir Grenzen. Behandelt "mir moossen dat de Moment net" als Äntwert, déi Dir muechs verdeedege musst, net als privaten Echec, deen een verstoppt.

## Beispiller

**Grouss Entreprise.** D'Engineering-Organisatioun vun enger globaler Versécherung war op méi wéi sechzeg Scrum-Equipë gewuess, jiddereng mat engem eegenen informelle Dashboard, keen vergläichbar mat engem anere. D'Direktioun konnt eng Basisfro net beäntweren: wéi eng vun eise zéng strategesche Plattforminvestitioune liwwert tatsächlech méi séier Software. D'Léisung war net méi Metriken, mä manner, besser: d'Organisatioun huet e gemeinsame, entscheedungsgedriwwene Kär vun DORA-Metriken (Thema 2.10) definéiert, iwwerall identesch aus denselwechte Pipeline-Donnéeë berechent, véierzeg equipespezifesch Dashboards ofgeschaaft, an konnt Investitiounsberäicher bannent zwee Quartaler endlech op enger gemeinsamer Basis vergläichen.

**Ëffentlech Verwaltung.** D'Digital-Service-Equipe vun enger nationaler Steieradministratioun gouf vun engem Iwwerwaachungsausschoss gefrot, de Retour vun engem méijärege Moderniséierungsprogramm ze weisen. D'bestoend Metriken vun der Equipe ware komplett intern an aktivitéitsbaséiert: ofgeschloss Story Points, zougemaach Sprints. Näischt dovun huet déi eigentlech Fro vum Ausschoss beäntwert. D'Equipe huet amplaz e klenge Set vu Resultat-Metriken opgebaut, mediane Zäit fir e Filing-Problem vun engem Bierger ze léisen, Adoptiounsquote vum digitale Kanal an Escaped-Defect-Rate am neie System, a se quartalsweis mat dokumentéierter Methodologie gemellt. D'Froe vum Ausschoss hu sech vu "beweist, datt dir schafft" op "wéi replizéiere mir dat an der nächster Administratioun" verréckelt, dat ass d'Resultat, dat e gutt gewielte Metriken-Set sollt produzéieren.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vu bewosstem Moossen ass d'Qualitéit vun den Entscheedungen. Eng Organisatioun, déi mat Beweiser soe kann "eis Lead Time huet sech nom Plattforminvestitioun ëm 30% verbessert", kann dës Investitioun verdeedegen, widderhuelen, wat geklappt huet, a stoppen, wat net geklappt huet. Eng Organisatioun, déi sech op Anekdoten verléisst, kann dat näischt mat Sécherheet maachen a streit am Enn all Budgetszyklus déiselwecht Argumenter nei, well keen op eng Zuel weise kann, der béid Säiten vertrauen.

D'Käschte vum Moossen sinn net den Dashboard. Et ass déi lafend Disziplin: Instrumentéierung, Definitiounsënnerhalt an dat periodescht Ausmëschten, dat dëst Thema recommandéiert. Dës Gesamtbesëtzkäschten (TCO) sinn real mä bescheiden am Verglach zu de Käschte vun der Alternativ, dat ass eng grouss Organisatioun, déi Technologieentscheedungen a Millioune Wäert op Basis vun deem fält, deen am iwwerzeegendsten am Raum argumentéiert huet. De Retour vun engem Metrikeprogramm sinn net d'Metriken selwer; et sinn d'Entscheedungen, déi wéinst hinnen besser gemaach ginn.

## Anti-Musteren a Falen

- **Alles moossen, wat den Tool exportéiert:** mécht aus engem Dashboard Rausch an invitéiert zu Manipulatioun iwwer eng riesig Fläch ouni entspriechende Wäert fir Entscheedungen.
- **Metriken ouni genannte Entscheedung:** Dekoratioun, déi Ënnerhaltsopwand kascht a keen eppes Handlungsfähegs seet.
- **Roueg Dréft vun diagnostescher zu evaluativer Notzung:** deen eenzege schnellsten Wee, d'Vertrauen an eng Zuel ze zerstéieren.
- **Eng Metrik als Fakt amplaz als Hypothees behandelen:** e Proxy, deen virun zwee Joer richteg war, ka haut falsch sinn, an keen kontrolléiert.
- **D'Feele vun enger schlechter Zuel mat der Präsenz vun enger gudder verwiesselen:** eng Metrik, op déi Dir ni kuckt, ka Iech net soen, datt eppes net stëmmt.
- **Moossfäegkeet opbauen, ier een entscheet, wat een entscheede wëll:** Instrumentéierung op der Sich no enger Fro verschwent reell Engineering-Zäit.

## Reifegradmodell

- **Niveau 1, Ufank:** Metriken, wa si iwwerhaapt existéieren, sinn ad hoc, perséinlech fir deen, dee se gebaut huet, a keen ka soen, wéi eng Entscheedung se informéieren.
- **Niveau 2, Entwécklung:** E Basisset vu Metriken existéiert fir verschidden Equipën, meeschtens aus engem Kader oder den Defaults vun engem Tool kopéiert, ouni kloren Zesummenhang mat enger Entscheedung.
- **Niveau 3, Standardiséierung:** All verfollegt Metrik huet en dokumentéierten Zweck an eng explizit Klassifikatioun diagnostesch-versus-evaluativ, konsequent organisatiounswäit ugewannt.
- **Niveau 4, Management:** Metriken ginn an engem fixen Rhythmus géint d'Entscheedunge gepréift, déi si informéieren; Metriken, déi hire Plaz net méi verdéngen, ginn ofgeschaaft, an de ganze Set gëtt souwuel op Käschten wéi och op Wäert gemooss.
- **Niveau 5, Orchestratioun:** Moossen ass eng lieweg Kapazitéit: d'Organisatioun identifizéiert regelméisseg hir eege blann Flächen, testet, ob hir Proxyen nach ëmmer d'Realitéit verfollegen, a behandelt d'Metrikeprogramm selwer als eppes, wat verbessert, net nëmmen ënnerhale gëtt.

## Iddie fir d'Diskussioun

1. Wéi eng Metrik op eisem Dashboard kéime mir am meeschte a Schwieregkeeten, ze justifizéieren, se ze behalen, wa mir haut gefrot gi ginn?
2. Wéi eng Entscheedung hu mir am leschte Quartal mat enger Metrik gemaach, amplaz mat enger Meenung?
3. Wou an eiser Organisatioun ass eng diagnostesch Metrik roueg evaluativ ginn?
4. Vir wat hu mir Angscht ze moossen, a firwat?
5. Wann eist Metrikeprogramm muer verschwanne géif, wéi eng Entscheedunge géifen dann méi schlecht?

## Wichtegst Erkenntnisser

- Moossen existéiert, fir **Entscheedungen** ze déngen, net fir sech selwer; eng Metrik ouni verbonne Entscheedung ass Dekoratioun.
- Haalt **diagnostesch** Notzung vun **evaluativer** Notzung getrennt, schrëftlech, a passt op roueg Dréft tëscht hinnen op.
- Behandelt all Metrik als **Hypothees** doriwwer, wat si representéiert, net als erleedegte Fakt, an iwwerpréift dës Hypothees an engem Rhythmus.
- Roueg si, eppes net ze moossen, ass selwer eng Entscheedung mat Konsequenzen; maacht blann Fläche sichtbar, amplaz se per Default onsichtbar ze loossen.
- D'Gesamtkäschte vun engem Metrikeprogramm si real; weit se ausdrécklech géint de Wäert fir Entscheedungen of, deen all Metrik bitt.

## Referenzen a weiderféierend Lektür

- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (d'Fuerschungsgrondlag fir resultatbaséiert Engineering-Moossen).
- *How to Measure Anything*, vum Douglas W. Hubbard (e generelle Kader, fir Saachen ze quantifizéieren, déi onmoossbar schénge).
- *Measuring and Managing Performance in Organizations*, vum Robert D. Austin (déi Grondlageanalys vun der Dysfunktioun, déi Moossen an eng Organisatioun aféiere kann).
- *Thinking, Fast and Slow*, vum Daniel Kahneman (déi kognitiv Biaisen, déi onënnerstëtzt Uerteel zu engem onzouverlässegen Ersatz fir Moossen maachen).
- Dem Google säi DevOps Research and Assessment (DORA) Programm, [dora.dev](https://dora.dev/) (déi lafend State-of-DevOps-Fuerschung, op déi dëst Buch sech duerchgängeg stëtzt).
