# 1.3 Resultater virum Output: wat een als Moossnam wielt

## Iwwerbléck a Motivatioun

All Engineering-Metrik fält an eng vun dräi Kategorien, a se ze verwiesselen ass de zweetheefegste Feelermodus an dësem Buch, nodeems een [Goodhart säi Gesetz](https://en.wikipedia.org/wiki/Goodhart%27s_law) komplett ignoréiert. Eng **Input-Metrik** moosst den investéierten Opwand: Ingenieursstonnen, agesate Dollar, engagéiert Story Points. Eng **Output-Metrik** moosst, wat de System produzéiert huet: geliwwert Features, gemergte Pull Requests, zougemaach Tickets. Eng **Resultat-Metrik** (Outcome) moosst d'Ännerung, déi wierklech gezielt huet: behalenen Ëmsaz, vermidden Incidenter, gespuert Zäit fir e Benotzer. Equipë tendéiere zu Inputs an Outputs, well se einfach ze zielen sinn a komplett an der Kontroll vun der Equipe leien. De Wäert läit bal ëmmer an de Resultater, déi méi lues erschéngen, méi rauschen ze moossen sinn a méi schwéier enger eenzeger Equipe zouzeuerdnen.

Dëst Thema geet drëm, dëser Gravitatioun bewosst ze widderstoen. E Dashboard, dat komplett aus Inputs an Outputs gebaut ass, kann beandrockend beschäftegt ausgesinn, ouni iwwerhaapt reellen Wäert ze produzéieren: eng Equipe ka Dosende vu Features liwweren, déi keen notzt, Honnerte vun Tickets zoumaachen, déi no enger Woch erëm opgoen, oder all Story-Point-Schätzung treffen, während d'tatsächlech Resultater vum Produkt, Retention, Zefriddenheet, Ëmsaz, flaach bleiwen oder falen. Näischt vun där Beschäftegung weist sech als Problem op engem Dashboard nëmme mat Outputs, well sou Dashboards net gebaut sinn, et ze gesinn.

Op Entreprisen- an Regierungsskala entscheet dës Ënnerscheedung, ob d'Direktioun den Ënnerscheed tëscht enger produktiver Equipe an enger just aktiver Equipe erkenne kann. Eng Divisioun ka jorelaang exzellent Output-Zuelen postéieren, geliwwert Features, zougemaach Sprints, während dat Resultat, dat e Geldgeber oder e Parlament wierklech interesséiert, behalenen Ëmsaz, reduzéiert Waardezäite fir Bierger, roueg ënnendrënner eroderéiert. "Mir hunn d'Roadmap geliwwert" ass net déiselwecht Behaaptung wéi "d'Roadmap huet d'Saache besser gemaach", an nëmmen e resultatgewichtte Metriken-Set kann déi zwee ënnerscheeden.

## Grondprinzipien

- **Inputs an Outputs sinn Proxyen; Resultater sinn d'Saach selwer.** Gewichtet Äre Metriken-Set a Richtung Resultater, wou Dir se erreeche kënnt.
- **Einfachheet vum Moossen ass kee Grond, eppes ze moossen.** Dat Einfachst ze Zielen sinn normalerweis Inputs an Outputs, net well si am wichtegsten sinn, mä well se mechanesch einfach z'erfaassen sinn.
- **Zouuerdnung gëtt méi schwéier, wat Dir Richtung Resultater réckelt.** Akzeptéiert dës Ofwäiung bewosst, amplaz op Outputs zeréckzeweichen, well Resultater méi schwéier zouzeuerdnen sinn.
- **Eng Equipe kann hir Inputs an Outputs kontrolléieren, mä Resultater just beaflossen.** Designt d'Verantwortlechkeet dementspriechend: haalt Equipë responsabel fir dat, wat si wierklech kontrolléiere kënnen, a verfollegt Resultater als gedeelt, equipeniwwergräifend Signaler.
- **Een eenzegt North-Star-Resultat, mat engem klenge Set vun Treiber, schléit eng Mauer vun Output-Tiles.** D'Ofdeckung soll aus der Struktur kommen, net aus der blanker Dashboard-Quantitéit.

## Recommandatiounen

### All Metrik klasséieren, ier Dir se adoptéiert

Fir all Kandidatmetrik freet, an wéi eng vun den dräi Kategorien se fält. "Pull Requests gemergt pro Woch" ass en Output. "Prozentsaz vun de gemergte Pull Requests, déi bannent enger Woch en Produktiounsincident verursaacht hunn" ass méi no bei engem Resultat, well et eng Konsequenz moosst amplaz e Volumen. Dës Klassifikatioun dauert drësseg Sekonnen a soll obligatoresch sinn, ier eng Metrik op en Equipe- oder Organisatiounsdashboard kënnt, well et dee schnellste Wee ass, e Dashboard ze erwëschen, dat roueg mat einfach ze zielen Outputs fëllt, während et mengt, Wäert ze moossen.

### E Metrik-Bam ënner engem eenzege Resultat opbauen

Verfollegt keng flaach Lëscht. Arrangéiert Metriken als **Metrik-Bam** (heiansdo KPI-Bam genannt): eng Top-Resultat-Metrik, opgebrach an d'Treiber, déi se kausal oder mathematesch fidderen, erof bis zu den operationelle Output- an Input-Moossnamen, déi eenzel Equipë wierklech besëtzen. Wann sech d'Top-Resultat beweegt, seet de Bam Iech, wéi eng méi niddreg Treiber ënnersicht gëtt, a mécht aus "d'Zuel ass erof" "dësen spezifesche Schrëtt an der Pipeline ass d'Ursaach". Nennt eng eenzeg **North-Star-Metrik** uewen, wou Äre Beräich eng ënnerstëtzt: d'Moossnam, déi de geliwwerte Wäert am beschte erfaasst, Deployment-Frequenz gepaart mat Change-Failure-Rate fir eng Plattformequipe, oder wöchentlech aktiv Notzung vun enger Kärfunktioun fir eng Produktequipe.

### Resultater an de Reviews gewichten, net nëmmen um Dashboard

E Metrik-Bam ass nëmmen esou gutt, wéi en an der Praxis benotzt gëtt. A Sprint-Reviews, Quartals-Business-Reviews an Updates fir d'Direktioun fänkt mat der Zuel um Resultatniveau un a benotzt d'Output- an Input-Metriken drënner nëmmen, fir d'Bewegung z'erklären, net fir se ze ersetzen. Eng Equipe, déi rapportéiert "mir hunn 40 Tickets an dësem Sprint zougemaach" ouni Resultatkontext, huet Iech näischt driwwer gesot, ob d'Aarbecht gezielt huet; eng Equipe, déi rapportéiert "d'Escaped Defects sinn ëm 30% gefall, an hei ass d'Testinvestitioun, déi dat gedriwwen huet", huet Iech eppes Reells gesot.

### Méi lues Feedback bei Resultat-Metriken akzeptéieren a se mat méi schnelle Leading Indicators paaren

Resultat-Metriken sinn dacks nahinkend (lagging): si bestätegen e Resultat, nodeems genuch Zäit vergaangen ass, fir sécher ze sinn. Dës Verspéidung ass eng reell Käschte, well se d'Léieren verzögert. Paart all Resultat-Metrik mat mindestens engem Leading Indicator, enger Metrik, déi sech méi fréi beweegt an d'Resultat viraussot, sou datt eng Equipe steiere kann, ier déi lues, autoritär Zuel endlech ukënnt. D'Deployment-Frequenz ass e Leading Indicator fir Liwwerresultater; e steigenden Defect-Escape-Trend ass e Leading Indicator fir e kommend Zouverlässegkeetsresultat. Benotzt Leading Indicators, fir fréi ze handelen, a nahinkend Resultat-Metriken, fir ze bestätegen, datt Dir richteg louch.

## Ofwäiungen: Virdeeler an Nodeeler

| Kategorie | Virdeeler | Nodeeler |
| --- | --- | --- |
| Input-Metriken | Komplett an der Equipekontroll, einfach ze zielen | Schwächste Verbindung zum tatsächleche Wäert; einfach iwwer de Volumen ze manipuléieren |
| Output-Metriken | Einfach ze zielen, kloer Besëtz, séier Feedback | Belount Aktivitéit virum Impakt; kënnen eropgoen, während de Wäert fält |
| Resultat-Metriken | Reflektéieren direkt, wat zielt; schwéier bëlleg ze manipuléieren | Lues, rauschen a schwéier enger eenzeger Equipe zouzeuerdnen |
| Metrik-Bam-Struktur | Verbënnt d'Deeglech Aarbecht mam strategesche Wäert; hëlleft bei der Diagnos | Brauch reell analytesch Aarbecht, fir richteg opgebaut an ënnerhale ze ginn |

D'zentral Spannung ass **Kontrolléierbarkeet versus Wäert**. Inputs an Outputs sinn komplett an der Kontroll vun enger Equipe, wat se attraktiv mécht, fir Equipë dofir responsabel ze halen; Resultater droen de Wäert, sinn awer nëmmen deelweis am Afloss vun enger eenzeger Equipe, well e gutt Feature trotzdem aus Grënn komplett ausserhalb vum Engineering feelschloe kann. Léist dat, andeems Dir Equipë responsabel hält fir d'Inputs an Outputs, déi se voll kontrolléieren, während Dir Resultater als gedeelt Signaler verfollegt, déi d'ganz Organisatioun zesumme besëtzt, verbonne duerch e ausdrécklechen Metrik-Bam amplaz als onerkläert Lück tëscht "mir hunn d'Aarbecht gemaach" an "huet et gehollef" gelooss.

## Froen fir mat Ärem Team ze diskutéieren

1. **Fir all Metrik op eisem aktuellen Dashboard: ass et en Input, en Output oder e Resultat, a erzielt d'Balance tëscht den dräi eng éierlech Geschicht?** Déi meescht Dashboards, éierlech auditéiert, stellen sech als bal komplett Inputs an Outputs eraus, well dat ass dat, wat Tooling per Default rapportéiert. Klasséiert all Tile a zielt d'Verdeelung; e Dashboard ouni iergendeng Resultat-Tile moosst Aktivitéit a presentéiert se als Leeschtung.

2. **Wat ass eis eenzeg North-Star-Resultat-Metrik, a kënne mir se duerch e Metrik-Bam erof bis zu eppes verfollegen, wat all Equipe wierklech besëtzt?** Ouni dës verbindend Struktur gëtt eng beweegt Top-Zuel kee Hiweis, wou ee kucke soll, an Equipë kënnen net gesinn, wéi hir deeglech Output-Metriken mat eppes Wichtegem zesummenhänken. Bréngt Är aktuell Top-Metrik mat, wann Dir eng hutt, a probéiert, de Bam live opzebauen.

3. **Wou halen mir eng Equipe fir e Resultat verantwortlech, dat se just beaflosse, net kontrolléiere kann?** Dat ass eng heefeg Quell vu Frustratioun a rouegem Manipuléieren, well eng Equipe, déi fir e Resultat bestrooft gëtt, dat vu Faktoren ausserhalb vun hirer Kontroll geformt gëtt, all Grond huet, sech selwer ze schützen amplaz dat reellt System ze verbesseren. Identifizéiert dës Mësspaarungen an passt entweder d'Verantwortlechkeet un oder füügt déi feelend Hiewel derbäi.

4. **Wéi ee Leading Indicator hu mir fir all eis nahinkend Resultat-Metriken, a wéi wäit am Viraus seet en se viraus?** E rein nahinkende Metrik-Set bedeit, datt Dir eréischt erfuert, datt Dir falsch louch, wann et ze spéit ass, bëlleg de Kurs z'änneren. Bréngt Är Resultat-Metriken mat a kontrolléiert, ob fir all eng e richtege Leading Indicator existéiert, oder ob Dir tëscht de Berichtsperioden blann fléit.

5. **Wéi vill vun deem, wat mir a Reviews a Retrospektiven feieren, ass Output ("mir hunn X geliwwert") versus Resultat ("X huet Y zum Bessere geännert")?** D'Sprooch, mat där Equipë Aarbecht feieren, formt, fir wat se mat der Zäit optiméieren, dacks méi wéi den Dashboard. Lauschtert Äre Review-Meetingen fir e Sprint zou an zielt d'Verdeelung éierlech.

6. **Wann eis wichtegst Output-Metriken iwwer Nuecht verduebelt géifen, géife sech eis Resultat-Metriken zwangsleefeg verbesseren, oder kéinte si méi schlecht ginn?** Dëst Gedankenexperiment decouvréiert Output-Metriken, déi vun de Resultater ofgekoppelt, oder souguer aktiv géigesätzlech zu hinnen ginn sinn, déi si solle déngen, wéi e Feature-Volumen, deen d'Ënnerhaltslaascht méi séier erhéicht wéi d'Adoptioun.

## Sekteure-Perspektiv

**Startup.** Wielt een Resultat, typesch e Proxy dofir, ob Clienten weider Wäert kréien, wéi wöchentlech Retention oder Aktivéierung, a behandelt et vum éischten Dag un als Är North Star. Widdersetzt Iech dem Zuch zu Output-Vanity-Metriken wéi der kumulativer Feature-Zuel, déi attraktiv sinn, fir Investisseuren ze rapportéieren, mä näischt driwwer soen, ob d'Produkt fir iergendeen wierklech funktionéiert.

**Kleng Entreprise.** Är bestoend Tools, Kees, Support-Desk, Analytics, rapportéieren normalerweis schonn eng Zuel nach bei engem Resultat, Widderkaaf-Rate, Ticket-Reopen-Rate. Benotzt déi, amplaz eege Resultat-Instrumentéierung ze bauen, déi Dir net ënnerhale kënnt, a widdersetzt Iech der Versuchung, op rau Aktivitéitszuelen zeréckzegräifen, nëmmen well se d'Standardsiicht sinn.

**Grouss Entreprise.** Dee dominante Versoensmodus ass e Portfolio vun Equipën, déi all lokal Output-Metriken optiméieren, déi sech net zu engem kohärente Organisatiounsresultat addéieren. Baut de Metrik-Bam bewosst, standardiséiert Resultatdefinitiounen iwwer Geschäftsunitéiten hannen a verlaangt, datt all grouss Initiativ hir Resultat-Hypothees virun der Finanzéierung formuléiert, net nëmmen hire Output-Plang.

**Ëffentlech Verwaltung.** Iwwerwaachungsorganer an d'Ëffentlechkeet sinn ëmmer méi vertraut mam Ënnerscheed tëscht "d'Leeschtungsbeschreiwung geliwwert" an "d'Resultat verbessert", an e Rapport nëmme mat Outputs invitéiert genee dës Kontroll. Definéiert Erfolleg als bierger-orientéiert Resultat (Waardezäit, Feelerquote, Zefriddenheet), wou et rechtlech a praktesch méiglech ass, a sidd explizit, wann nëmmen eng Output-Metrik verfügbar ass, a firwat.

## Beispiller

**Grouss Entreprise.** D'Engineering-Divisioun vun enger Logistikfirma huet zwee Joer laang eng konsequent steigend Zuel u "Features geliwwert pro Quartal" rapportéiert, während de Kärscore vun der Clientszefriddenheet vun der Firma roueg flaach gouf. En neie VP of Engineering huet e Metrik-Bam opgebaut, dee bei der Pünktlechkeetsrate vun der Liwwerung wuerzelt, dem tatsächleche Geschäftsresultat, opgebrach duerch d'Hub-Verweilzäit an de Last-Mile-Erfolleg erof bis zu den Engineering-Outputs op Equipeniveau. Bannent engem Berichtszyklus gouf et kloer, datt verschidde Equipë mat héijem Output Features a Beräicher geliwwert hunn, déi keen moossbaren Effekt op d'North-Star-Metrik haten, an d'Investitioun huet sech op d'Treiber verréckelt, déi de Bam als wierklech wichteg gewisen huet.

**Ëffentlech Verwaltung.** D'Digital-Equipe vun engem nationale Gesondheetsdéngscht huet fir e méijärege Moderniséierungsprogramm vun de Patientedossieren "Moduler geliwwert géint d'Leeschtungsbeschreiwung" rapportéiert. En Iwwerwaachungsausschoss huet eng aner Fro gestallt: hunn Kliniker manner Zäit mat administrativer Dateeneingab verbruecht. D'Equipe huet nodréiglech eng Resultat-Metrik agefouert, mediane Minutte vun administrativer Zäit pro Patientekontakt, a festgestallt, datt fréi Moduler dës Zäit wéinst Workflow-Reibung tatsächlech erhéicht haten, trotz all erreechte Liwwermeilesteen. Méi spéit Moduler goufen direkt ëm d'Resultat-Metrik nei designt, an déi ëffentlech Berichterstattung vum Programm huet sech vun enger Liwwer-Checklëscht zu engem Virhier-Nohier-Resultatvergläich verréckelt.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Resultatgewichtung ass vermidde Verschwendung: eng Organisatioun, déi a bal Echtzäit gesinn, datt e Stroum vun Output keng Resultater beweegt, kann dës Investitioun ëmleeden, ier e ganze Budgetszyklus fir d'haart Entdeckung verbraucht ass. Déi dominant verstoppte Käschte a grousse Engineering-Organisatioune ass net Ënnerinvestitioun, et ass gutt ausgefouert Aarbecht, déi ni sollt finanzéiert ginn, well se vun all reelle Resultat ofgekoppelt war, an en Output-Dashboard kann dës Ofkopplung guer net gesinn.

D'Gesamtbesëtzkäschte (TCO) vun der Resultatmoossung si méi héich wéi bei der Outputmoossung, well Resultater wierklech méi schwéier ze definéieren, zouzeuerdnen an ze instrumentéieren sinn, an e richtege Metrik-Bam opzebauen dauert bewosst analytesch Aarbecht amplaz ze akzeptéieren, wat en Tool per Default exportéiert. Dës Käschte sinn et wäert, fir all Initiativ iwwer bescheidener Gréisst bezuelt ze ginn, well d'Alternativ, no der Tatsaach ze entdecken, datt e Joer vu séier gemellten Output kee reelle Wäert produzéiert huet, vill méi kascht wéi d'Analys am Viraus.

## Anti-Musteren a Falen

- **E Dashboard, dat komplett aus Output-Tiles besteet:** moosst Aktivitéit a presentéiert se als Leeschtung.
- **Eng Equipe voll fir e Resultat responsabel halen, dat se net kontrolléiere kann:** produzéiert Frustratioun an invitéiert zu Manipuléieren, fir sech géint ongerecht Schold ze schützen.
- **Kee Leading Indicator fir e nahinkend Resultat:** d'Equipe erfuert nëmmen, datt se falsch louch, wann et ze deier ass, et ze fixéieren.
- **Output-Sprooch a Reviews feieren, wärend ee behaapt, Resultater ze schätzen:** déi erkläert Prioritéit an den erlieften Usporn divergéieren, an dee erlieften Usporn gewënnt.
- **Eng flaach Lëscht vu Metriken ouni Bamstruktur:** eng beweegt Top-Zuel gëtt kee Hiweis, wou ee kucke soll.
- **Resultatmoossung als ze schwéier fir e Versuch behandelen:** setzt eng Organisatioun dauerhaft op einfach ze zielen Inputs an Outputs zeréck.

## Reifegradmodell

- **Niveau 1, Ufank:** Metriken sinn bal komplett Inputs an Outputs; keen ka seng Organisatiounsresultat-Metriken nennen oder eng Linn dorop zeechnen.
- **Niveau 2, Entwécklung:** E puer Equipë hunn Resultat-Metriken informell identifizéiert, mä et gëtt kee gedeelte Metrik-Bam a keng konsequent Leading Indicators.
- **Niveau 3, Standardiséierung:** E dokumentéierte Metrik-Bam verbënnt e gedeelt North-Star-Resultat erof bis zu equipeneegenen Outputs, konsequent organisatiounswäit ugewannt.
- **Niveau 4, Management:** Leading an Lagging Indicators ginn allen zwee verfollegt an zesummen iwwerpréift; Equipë si nëmme fir dat responsabel, wat se kontrolléieren, an d'Resultatmoossung ass aktiv mat Ressourcen ausgestatt.
- **Niveau 5, Orchestratioun:** D'Resultatmoossung ass direkt an d'Finanzéierungs- a Prioritéitsentscheedunge integréiert; d'Organisatioun leet d'Investitioun regelméisseg vun Aarbecht mat héijem Output a niddregem Resultat ewech, ier e ganze Budgetszyklus ofleeft.

## Iddie fir d'Diskussioun

1. Nennt dem eiser Organisatioun hir eenzeg wichtegst Resultat-Metrik. Kann jiddereen sech doruechter eenegen?
2. Wat ass eis gréissten aktuelle Output-Investitioun, déi mir nach net op iergendeng Resultat zeréckverfollege kënnen?
3. Wou bestrooft eis Verantwortlechkeetsstruktur eng Equipe fir e Resultat, dat se net kontrolléiere kann?
4. Wéi géif eise Dashboard ausgesinn, wa mir all reng Output-Tile läschen?
5. Wéi laang brauche mir aktuell, fir ze léieren, ob e geliwwert Feature wierklech gehollef huet?

## Wichtegst Erkenntnisser

- Klasséiert all Metrik als **Input, Output oder Resultat**, a gewichtetÄren Set bewosst a Richtung Resultater.
- Baut e **Metrik-Bam** ënner enger eenzeger **North-Star-Metrik** op, sou datt eng beweegt Top-Zuel op eng Ursaach weist.
- Haalt Equipë responsabel fir dat, wat se **kontrolléieren** (Inputs, Outputs); verfollegt Resultater als gedeelt Signaler, déi d'ganz Organisatioun zesumme beaflosst.
- Paart all nahinkend **Resultat-Metrik** mat engem méi séiere **Leading Indicator**, sou datt Dir steiere kënnt, ier déi lues Zuel bestätegt, datt Dir falsch louch.
- E Dashboard nëmme mat Outputs moosst Aktivitéit an nennt se Leeschtung; behandelt dat als Warnsignal, net als Berouegung.

## Referenzen a weiderféierend Lektür

- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (resultatbaséiert Liwwermoossung).
- *Lean Analytics*, vum Alistair Croll a Benjamin Yoskovitz (d'One Metric That Matters an d'Input/Output/Resultat-Ënnerscheedung am Startup-Kontext).
- *Measure What Matters*, vum John Doerr (resultatorientéiert Zielsetzung an d'Betonung vun de Resultater virun der Aktivitéit am OKR-Kader).
- *The Lean Startup*, vum Eric Ries (handlungsfäeg versus Vanity-Metriken a Resultatvalidatioun).
- *Key Performance Indicators*, vum David Parmenter (e KPI- oder Metrik-Bam ënner enger North-Star-Moossnam opbauen).
