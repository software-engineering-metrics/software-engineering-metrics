# 2.2 Flow Items: Features, Defekter, Risiken a Scholden

## Iwwerbléck a Motivatioun

E **Flow Item** ass d'Aarbechtseenheet vum Flow Framework, a all Flow Item gehéiert zu genee engem vu véier Typen: **Features**, neie Geschäftswäert oder nei Fäegkeet, déi engem Client geliwwert gëtt; **Defekter**, Qualitéitskorrekture fir Feeler, déi vu Benotzer oder Tester fonnt goufen; **Risiken**, Sécherheets-, Compliance-, Dateschutz- a Gouvernance-Aarbecht, déi d'Geschäft schützt; an **Scholden** (Debt), [technesch Scholden](https://en.wikipedia.org/wiki/Technical_debt), architektonesch Verbesserung an Infrastrukturaarbecht, déi zukünfteg Geschwindegkeet erméiglecht. Thema 2.1 huet de Kader virgestallt, zu deem dës véier Kategorien gehéieren; dëst Thema geet déif an d'Taxonomie selwer, well d'Kategorien nëmmen Wäert liwweren, wann eng Equipe hir Aarbecht éierlech a konsequent an si klasséiert.

Déi definéierend Eegeschaft vu Flow Items ass, datt d'Verdeelung iwwer déi véier Typen e **Null-Summe-Spill** ass: eng fix Quantitéit u Engineering-Kapazitéit existéiert an all Period, an all Stonn, déi fir e Feature opgewonnt gëtt, ass eng Stonn, déi net fir Scholden, Risiko oder Defekter ausgi gëtt. Dat ass keng nei Wourecht iwwer d'Softwareliwwerung, all Engineering-Leader weess, datt d'Kapazitéit endlech ass, mä déi meescht Organisatioune hunn kee konsequenten, éierleche Wee, déi tatsächlech Opdeelung ze gesinn. D'Sprint-Velocity zielt Story Points onofhängeg vum Typ; e ofgebaute Backlog gesäit identesch aus, egal ob d'Aarbecht dohannert en neie Checkout-Flow war oder dräi Méint onglamourös Sécherheetssanéierung. Flow Items existéieren spezifesch, fir dës onsichtbar Opdeelung siichtbar ze maachen.

Fir grouss Equipe ännert dës Siichtbarkeet d'Natur vun engem Ressourcegespréich. Amplaz datt en Engineering-Leader en onquantifizéierte Argument mécht "mir brauchen méi Zäit fir technesch Scholden", produzéiert d'Flow-Item-Klassifikatioun eng tatsächlech Zuel, Scholde hunn 30% vun der Kapazitéit vum leschte Quartal verbraucht, déi mat de Geschäfts-Stakeholder diskutéiert, verdeedegt a bewosst ugepasst ka ginn. Entreprisen mat villen zeitgläiche Produktlinnen an ëffentlech Agenturen, déi nei bierger-orientéiert Funktionalitéit géint d'Risiko vun Altsystemer ofwiegen, sinn allen zwee vun esou enger verdeedegbarer, quantifizéierter Ofwäiung vill méi ofhängeg wéi vun engem privaten, informelle Gefill, datt "mir ze vill Zäit mam Ënnerhalt verbréngen".

## Grondprinzipien

- **All Flow Item gehéiert zu genee engem Typ.** Eng eenzeg Klassifikatioun ze erzwéngen, amplaz eng gemëschten oder ambigu ze erlaben, ass dat, wat d'Taxonomie fir aggregéiert Berichterstattung notzbar mécht.
- **D'Verdeelung ass Null-Summe, net additiv.** Méi Kapazitéit fir Features ass néideg manner Kapazitéit fir Defekter, Risiko a Scholden an där selwechter Period.
- **Et gëtt keng universell gesond Verdeelung.** E jonkt Produkt an enger Wuestemsphas soll legitim a Richtung Features nei; e reift System mat reellem technesche Risiko soll legitim a Richtung Scholden- a Risikoaarbecht nei.
- **Scholden- a Risikoaarbecht gëtt ouni dës Disziplin chronesch ënnerberichtet.** Se geschitt tendenziell roueg, a generesch "Engineering-Aufgaben" opgeholl, bis d'Flow-Item-Klassifikatioun se un d'Liicht zitt.
- **D'Klassifikatiounsqualitéit bestëmmt de ganze Wäert vun der Taxonomie.** Eng inkonsistent ugewannt oder no der Tatsaach manipuléiert Taxonomie produzéiert Zuelen, déi aktiv irreféieren, amplaz ze informéieren.

## Recommandatiounen

### All Item beim Intake klasséieren, mat enger schrëftlecher Definitioun fir all Typ

Eenegt Iech op eng konzis, schrëftlech Definitioun dofir, wat an Ärem spezifesche Kontext als Feature, Defekt, Risiko a Scholden zielt, a verlaangt, datt all nei Aarbecht géint dës Definitioun klasséiert gëtt, am Moment wou se an de Wäertstroum kënnt, net nodeems se fäerdeg ass. Eng am Viraus ofgemaachte Definitioun widdersteet der Versuchung, nodréiglech ze klasséieren, baséiert dorop, wéi eng Aarbecht um Enn ausgesinn huet, genee dat Manipulatiounsrisiko, dat dëst Thema direkt ënnendrënner nennt.

### De Flow Distribution als Trend rapportéieren, net als eenzele Snapshot

D'Verdeelung vun enger eenzeger Period seet Iech manner wéi den Trend iwwer e puer Perioden. Eng stänneg Dréft Richtung engem Item-Typ, Features klammen, während Scholden Quartal fir Quartal roueg schrumpelen, ass e vill méi staarkt Signal wéi d'Zuel vun all eenzeger Period, an et ass normalerweis dat Muster, dat ee bei de Stakeholder uschwätzen soll, ier et eng Kris gëtt, net duerno.

### Eng bewosst Zilverdeelung mat de Geschäfts-Stakeholder setzen, net nëmmen mam Engineering

Entscheet zesumme mat der Produkt- a Geschäftsdirektioun, wéi eng gesond Verdeelung fir déi aktuell Phas vun Ärem spezifesche Wäertstroum ausgesäit, a revisitéiert dëst Zil periodesch, amplaz et per Default ofdreiwen ze loossen. E jonkt Produkt an der Wuestemsphas an e reift System an der Stabilitéitsphas hu legitim ënnerschiddlech gesond Ziler, an d'Zil selwer soll eng verhandelt Geschäftsentscheedung sinn, keng, déi d'Engineering roueg eleng trëfft.

### D'Flow-Item-Klassifikatioun géint onofhängeg Beweiser préiwen

Vergläicht Är Flow Distribution periodesch mat Metriken, déi net vun der Selbstklassifikatioun ofhänken: Escaped-Defect-Rate (Thema 5.1), Messung vun technesche Scholden (Thema 4.5) a Metriken zum Schwachstellemanagement (Thema 6.4). Wann Defekter oder Schwachstelle klammen, während d'Undeeler vun de Flow Items "Defekter" a "Risiko" flaach bleiwen oder schrumpelen, ass dës Mësspaarung dat kloerst verfügbart Signal, datt d'Klassifikatioun vun der Realitéit ofgedriwwen ass.

### Spezifesch op de Feature-Factory-Muster oppassen

Wann de Flow Distribution weist, datt Features konsequent bal d'ganz Kapazitéit absorbéieren, Quartal fir Quartal, mat Scholden- a Risikoaarbecht, déi ni iwwer en Tokenundeel eropgeet, bedeit dat Muster (heiansdo "Feature Factory" genannt) normalerweis, datt Scholden a Risiko vu Kapazitéit ausgehongert ginn, net datt de System wierklech keen Ënnerhalt brauch. Dëst Muster ass kuerzfristeg bequem a spéider deier, a weist sech schlussendlech als Qualitéits- oder Sécherheetskris, déi ouni Warnung am Flow-Distribution-Chart ukënnt, well d'zougrondeliggend Akkumulatioun ni siichtbar war.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Keng formell Klassifikatioun (generesche Backlog) | Keen Prozess-Opwand | Scholden-, Risiko- an Defektaarbecht bleift onsichtbar; Ressourceentscheedunge schwéier ze verdeedegen |
| Véier-Typen-Flow-Item-Klassifikatioun | Mécht d'Kapazitéitsverdeelung siichtbar a verhandelbar mat Stakeholder | Brauch Intake-Disziplin an eng schrëftlech, ofgemaach Definitioun pro Typ |
| Feinkäerneg Klassifikatioun (vill Ënnertypen) | Méi diagnostesch Detailer | Méi Klassifikatiounsopwand; méi Zuelen, déi Stakeholder z'erklären sinn |
| Retroaktiv Klassifikatioun | Méi einfach unzewenden, keng Prozessännerung am Viraus | Staark fir Manipulatioun exponéiert; Klassifikatioun dréift zu deem, wat am beschten ausgesäit |

D'zentral Spannung ass **Klassifikatiounsdisziplin versus Prozess-Opwand**. Eng Véier-Typen-Taxonomie ass bewosst grob, grob genuch, datt d'Klassifikatioun vun engem Item Sekonne dauert, keng Debatt, mä dës Grobheet hält nëmmen, wann d'Disziplin, beim Intake géint eng schrëftlech Definitioun ze klasséieren, wierklech duerchgehalen gëtt. Léist d'Spannung, andeems Dir d'Taxonomie genee esou einfach hält, véier Typen, net méi, an all zousätzlech Rigueur an de Audit-Schrëtt investéiert (Quervergläich mat onofhängege Beweiser), amplaz an eng méi kompliziert Klassifikatiounsschema, dat ënner reellem Aarbechtsvolumen eroderéiert.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wa mir alles klasséiere géifen, wat eis Equipe d'lescht Quartal geliwwert huet, wéi géif déi tatsächlech Opdeelung tëscht Features, Defekter, Risiko a Scholden ausgesinn, a géif dat eis Stakeholder iwwerraschen?** Déi meescht Equipë hunn dës Übung ni éierlech gemaach. Probéiert se mat reellen Donnéeën, ier Dir unhëlt, Dir kennt d'Äntwert schonn.

2. **Hu mir eng schrëftlech, ofgemaach Definitioun dofir, wat an eisem spezifesche Kontext als Feature versus Scholden versus Risiko zielt, oder hänkt d'Klassifikatioun dovun of, wie grad d'Ticket etikettéiert?** Eng informell, inkonsistent Definitioun produzéiert Zuelen, déi präzis ausgesinn, mä net wierklech Period fir Period vergläichbar sinn.

3. **Ass eis Flow Distribution jee stänneg a Richtung engem Item-Typ gedriwwen, ouni datt een dat bewosst entscheet huet?** Eng lues Dréft ass Period fir Period einfach ze verpassen, mä offensichtlech, soubal se als Trend geplot gëtt. Zitt e puer Perioden un Donnéeën, wann Dir se hutt, a sicht éierlech no dësem Muster.

4. **Wéi géif eng gesond Flow Distribution fir déi aktuell Phas vun eisem Produkt ausgesinn, a hu mir eis tatsächlech mat de Geschäfts-Stakeholder op dat Zil eens ginn?** Déi meescht Organisatiounen hunn dëst Zil ni explizit gemaach, wat heescht, datt et keng gedeelt Basis gëtt, fir ze bemierken, wann déi tatsächlech Verdeelung dovun ewechdriwwt.

5. **Passt eis Flow Distribution zu onofhängege Beweiser, wéi der Escaped-Defect-Rate oder der Zuel vun oppene Schwachstellen, oder gëtt et eng Mësspaarung, déi eng Ënnersichung wäert ass?** Eng Mësspaarung hei ass dat kloerst verfügbart Zeeche, datt d'Klassifikatioun vun deem ofgedriwwen ass, wat d'Aarbecht tatsächlech ass.

6. **Kéint een an eiser Equipe ënner Liwwerdrock roueg e Scholden- oder Risiko-Item als Feature ëmbenennen, a géife mir et de Moment bemierken, wann et geschitt?** Dat ass dem Thema säi zentrale Manipulatiounsrisiko direkt ausgedréckt. Diskutéiert, ob Äre aktuelle Prozess dat tatsächlech erwëschen géif, net nëmmen, ob et een absichtlech géif maachen.

## Sekteure-Perspektiv

**Startup.** Formell Klassifikatioun fillt sech dacks wéi Overhead un, wann dat ganzt Team schonn weess, un wat jiddereen schafft. Dat nëtzlecht Minimum op dëser Skala ass einfach, déi véier Kategorien beim Plange lautaus ze nennen, sou datt Scholden- a Risikoaarbecht net roueg depriorisiéiert ginn, all Kéier wann e Feature-Deadline Drock schaaft, e Muster, dat sech schlecht verstäerkt, soubal Codebasis an Equipe béid wuessen.

**Kleng Entreprise.** E eenzegt Custom Field oder Label an Ärem bestoenden Tracking-Tool duerchféiert, fir de Flow-Item-Typ z'erfaassen, ouni dedizéiert Tooling-Investitioun. D'Disziplin, beim Intake konsequent ze klasséieren, zielt vill méi wéi all Tooling-Raffinesse.

**Grouss Entreprise.** D'Flow-Item-Klassifikatioun ass dat, wou dëse Kader a grousser Skala säi Wäert verdéngt, well eng grouss Organisatioun mat villen zeitgläiche Wäertstréim keen anere zouverléissege, aggregéierte Wee huet, fir ze gesinn, wéi d'Kapazitéit tatsächlech iwwer Features, Defekter, Risiko a Scholden opgedeelt ass. Investéiert an toolintegréiert Klassifikatioun a periodesch Quervergläicher mat onofhängege Beweiser; manuell, ad hoc Klassifikatioun iwwerlieft reell Organisatiounsskala net.

**Ëffentlech Verwaltung.** De Flow Distribution gëtt engem ëffentlechen Technologiechef eng verdeedegbar, quantifizéiert Äntwert, wann hie gefrot gëtt, firwat net méi nei bierger-orientéiert Features geliwwert ginn, wann déi éierlech Äntwert ass, datt d'Risiko- a Scholdelaascht vun engem Altsystem en echten, berechtegten Deel vun der Kapazitéit verbraucht. Dës Ofwäiung explizit a verhandelt ze maachen, amplaz se roueg opzehuelen, baut tendenziell méi Vertrauen mat Iwwerwaachungsorganer op wéi en onquantifizéierten Appell un "technesch Noutwennegkeet".

## Beispiller

**Grouss Entreprise.** D'Team vun der E-Commerce-Plattform vun enger grousser Handelsfirma huet, baséiert op der Sprint-Velocity, geglaabt, et géif e stännege Feature-Output liwweren. Eng éischt éierlech Flow-Item-Klassifikatiounsübung huet fonnt, datt "Features" tatsächlech nëmmen 40% vun der erledegter Aarbecht ausgemaach hunn, mat Scholden, vill dovun un en alternd Checkout-System gebonnen, déi bal e Drëttel vun der Kapazitéit verbraucht hunn, ouni jee a fréieren Rapporten esou genannt ze ginn. Dës Opdeelung der Produktdirektioun ze presentéieren, zesumme mat enger klammender Escaped-Defect-Rate, déi d'Scholdelaascht bestätegt huet, huet e dedizéiert Moderniséierungsbudget gesécheret, deen d'Equipe zwee Joer laang mat nëmme qualitativen Argumenter ouni Erfolleg ugefrot hat.

**Ëffentlech Verwaltung.** D'digital Lizenzéierungs-Equipe vun enger Staatsagence fir Gefierer huet hire Backlog fir d'éischte Kéier klasséiert, nodeems en ëffentlechen Ausfall d'Stabilitéit vum zougrondeliggende System ënner d'Lupp geholl hat. D'Übung huet verroden, datt "Risiko"-Aarbecht, haaptsächlech Sécherheetspatching, déi widderholl zugonschte vu sichtbare bierger-orientéierte Features depriorisiéiert gi war, am viregte Joer op ënner 5% vun der Kapazitéit geschrumpelt war, e Muster, dat an der Standardberichterstattung vun der Equipe ni siichtbar war. D'Direktioun vun der Agence huet d'Erkenntnis benotzt, fir eng Mindest-Risikoaarbecht-Verdeelung fir d'Zukunft ze verfügen, ënnerstëtzt duerch d'Flow-Distribution-Donnéeën amplaz duerch eng generell Politikerklärung eleng.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Flow-Item-Klassifikatioun ass eng verdeedegbar, quantifizéiert Basis fir Ressourceentscheedungen, déi virdru qualitativ argumentéiert goufen an dacks u wéi eng Aarbecht och ëmmer fir d'Stakeholder am sichtbarsten war, verluer hunn. D'Retail-Beispill hei driwwer, wat e Moderniséierungsbudget mat tatsächlechen Kapazitéitsdonnéeën amplaz engem generellen Appell gesécheret huet, ass dat Muster, dat dës Disziplin zouverlässeg produzéiert: eng spezifesch Zuel ass vill méi schwéier ofzewisen wéi en allgemengen Androck, datt "mir méi Zäit fir Ënnerhalt brauchen".

D'Gesamtbesëtzkäschte (TCO) sinn niddreg, soubal d'Taxonomie a hir Definitioune ofgemaach sinn: d'Klassifikatioun füügt Sekonnen zum Intake derbäi, keng bedeitend Prozesslaascht, an d'Tooling-Integratioun, déi néideg ass, fir et ze verfollegen, ass normalerweis e eenzegt Custom Field oder Label. Déi reell, lafend Käschte ass d'Disziplin, éierlech Klassifikatioun ënner Liwwerdrock duerchzehalen, dofir ass de periodesche Quervergläich mat onofhängege Beweiser esou wichteg wéi déi initial Adoptioun.

## Anti-Musteren a Falen

- **Aarbecht nodréiglech klasséieren, nodeems d'Resultat bekannt ass:** de Manipulatiounsvektor am Häerz vun dësem Thema. Ënner Liwwerdrock kann eng Equipe roueg Scholden- oder Risikoaarbecht no der Tatsaach als Feature etikettéieren, oder en ambigu Item a Richtung vum Typ ronnen, deen um Distributiounschart besser ausgesäit, ouni datt eng eenzel Entscheedung un sech onéierlech ausgesäit. De Guardrail ass d'Intake-Klassifikatioun géint eng schrëftlech Definitioun, kombinéiert mat periodeschen Audits, déi de Flow Distribution mat onofhängege Beweiser wéi der Escaped-Defect-Rate (Thema 5.1) a Schwachstellemetriken (Thema 6.4) vergläichen, déiselwecht Audit-géint-onofhängeg-Beweiser-Disziplin, déi Thema 1.2 bei all Metrik an dësem Buch verlaangt.
- **Features konsequent bal d'ganz Kapazitéit absorbéiere loossen (Feature-Factory-Muster):** hongert Scholden- a Risikoaarbecht roueg aus, bis se als Kris opdaucht.
- **D'Verdeelung vun enger eenzeger Period als dat ganzt Bild behandelen:** verpasst déi lues, kumulativ Dréft, déi eng Trendsiicht kloer weist.
- **E Zil fir d'Verdeelung ouni Geschäfts-Stakeholder setzen:** verléiert dem Kader säi Haaptwäert, e gedeelt, verhandelt Verständnes vun der Ofwäiung.
- **Eng inkonsistent oder undokumentéiert Definitioun pro Typ benotzen:** produzéiert Zuelen, déi präzis ausgesinn, mä net wierklech iwwer d'Zäit vergläichbar sinn.
- **D'Taxonomie mat villen Ënnertypen iwwerentwéckelen:** füügt Klassifikatiounsopwand derbäi, deen d'Disziplin eroderéiert, ouni proportionalen Androck ze ginn.

## Reifegradmodell

- **Niveau 1, Ufank:** Aarbecht gëtt generesch verfollegt, ouni Flow-Item-Klassifikatioun; Scholden- a Risikoaarbecht ass an der Berichterstattung onsichtbar.
- **Niveau 2, Entwécklung:** E puer Equipë klasséieren Flow Items informell, mä Definitioune sinn inkonsistent a Klassifikatioun geschitt dacks nodréiglech.
- **Niveau 3, Standardiséierung:** All Equipë klasséieren beim Intake géint eng gedeelt, schrëftlech Definitioun, a de Flow Distribution gëtt als Trend verfollegt.
- **Niveau 4, Management:** De Flow Distribution gëtt periodesch géint onofhängeg Beweiser quer gepréift, a Zildistributiounen ginn bewosst mat Geschäfts-Stakeholder gesat.
- **Niveau 5, Orchestratioun:** Flow-Item-Donnéeë informéieren direkt Ressourcen- an Investitiounsentscheedunge iwwer d'Organisatioun, an d'Direktioun kann op spezifesch Entscheedunge weisen, déi gemaach goufen, well d'Klassifikatioun eng virdrun onsichtbar Ofwäiung explizit gemaach huet.

## Iddie fir d'Diskussioun

1. Wat géif eng éierlech Flow-Item-Opdeelung vun der Aarbecht vum leschte Quartal weisen, a géif et iergendeen iwwerraschen?
2. Hu mir eng schrëftlech Definitioun fir all vun de véier Flow-Item-Typen, oder hänkt d'Klassifikatioun dovun of, wien d'Aarbecht etikettéiert?
3. Ass eis Flow Distribution jee a Richtung engem Item-Typ gedriwwen, ouni datt eng bewosst Entscheedung dohannert stoung?
4. Géint wéi eng onofhängeg Beweiser kéinte mir eis Flow Distribution haut quer préiwen?

## Wichtegst Erkenntnisser

- E **Flow Item** gehéiert zu genee engem vu véier Typen, Features, Defekter, Risiken oder Scholden, an d'Kapazitéitsverdeelung doriwwer ass **Null-Summe**.
- Et gëtt **keng universell gesond Verdeelung**; déi richteg Mëschung hänkt vun der Phas vun engem Produkt of a soll en bewosst, verhandelt Zil mat de Geschäfts-Stakeholder sinn.
- Dem Thema säi zentrale Manipulatiounsvektor ass **retroaktiv Klassifikatioun**, roueg Scholden- oder Risikoaarbecht no der Tatsaach als Feature ëmbenennen; de Guardrail ass Intake-Klassifikatioun plus periodesch Audits géint onofhängeg Beweiser.
- Oppasse spezifesch op de **Feature-Factory-Muster**, Features, déi konsequent bal d'ganz Kapazitéit absorbéieren, wat Scholden- a Risikoaarbecht aushonge léisst, bis se als Kris opdaucht.
- De Flow Distribution ass am wäertvollsten als **Trend**, a säi gréissten Notzen kënnt dovun, en direkt mat de Geschäfts-Stakeholder ze deelen.

## Referenzen a weiderféierend Lektür

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
