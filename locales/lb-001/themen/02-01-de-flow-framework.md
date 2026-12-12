# 2.1 De Flow Framework

## Iwwerbléck a Motivatioun

De **Flow Framework** ass e Management- a Strukturmodell, dat de Mik Kersten geschaaf huet an a sengem Buch *Project to Product* vun 2018 publizéiert huet. Hie gëtt et, fir eng Fro ze beäntweren, déi reng Pipeline-Metriken net beäntwere kënnen: net nëmmen, wéi séier a wéi sécher Code vum Commit an d'Produktioun kënnt, mä wéi eng Zort Wäert iwwerhaapt duerch d'Pipeline fléisst, a ob dës Mëschung déi tatsächlech Strategie vum Geschäft reflektéiert. De Kader behandelt d'Softwareliwwerung als **[Wäertstroum](https://en.wikipedia.org/wiki/Value_stream)** (Value Stream), d'End-zu-End-Sequenz vun Aktivitéiten, déi eng Iddi an e Wäert verwandelt, deen e Client kritt, a léint sech direkt un der Tradition vun der Value-Stream-Kartéierung aus der schlanker Fabrikatioun un.

Dëst Buch benotzt de Flow Framework als Organiséierungsstruktur vum Deel 2. Thema 2.2 féiert seng véier Flow Items an, d'Themen 2.3 an 2.4 féieren seng fënnef Flow-Metriken an, Thema 2.8 verfollegt dës Metriken zréck bis zu hirem Urspronk an der klassescher Lean-Value-Stream-Kartéierung, an Thema 2.10 deckt d'DORA-Metriken als méi engen, pipelinefokusséierte Referenzkader of, mat deem dësen Deel net méi féiert. Dat ass eng bewosst Wiel, keen Ofdinn vun der DORA-Fuerschung. DORA moosst Systemduerchsaz a Stabilitéit mat echter statistescher Rigueur, mä et schwäit zu der Fro, déi e Geschäftsleader am meeschte interesséiert: vun allem, wat d'Engineering-Organisatioun dëst Quartal geliwwert huet, wéi vill war nei Clientswäert, a wéi vill gouf roueg verbraucht, fir Defekter ze fixéieren, Risiko ze managen oder Scholden ofzebauen. De Flow Framework gëtt et spezifesch, fir dës Mëschung siichtbar ze maachen.

Fir grouss Equipe ass dës Ënnerscheedung net akademesch. Eng Plattformorganisatioun mat Dosende vu Wäertstréim kann exzellent DORA-Zuele hunn, séier, dacks, stabil Deployen, während hire tatsächleche Produktoutput roueg Richtung bal reng Ënnerhaltsaarbecht ofgedriwwen ass, e Muster, dat fir en Dashboard onsichtbar ass, dat nëmmen d'Pipeline-Mechanik moosst. Entreprisen a Regierungsorganisatiounen, déi Engineering-Investitioun géintiwwer Stakeholder justifizéiere mussen, déi a Geschäftsbegrëffer denken, net a Pipeline-Begrëffer, brauchen e Wortschatz, deen d'Liwweraktivitéit mat der strategescher Absicht verbënnt. Dat ass, wat dësen Kader bitt.

## Grondprinzipien

- **E Wäertstroum ass d'Moosseenheet, keng Equipe a keng Pipeline.** Hie spannt vun engem Client- oder Geschäftsbedierfnes bis zum geliwwerte Resultat, a kräizt déi Equipegrenzen, déi d'Aarbecht wierklech kräizt.
- **Flow Items maachen d'"Wat" siichtbar, net nëmmen d'"Wéi séier".** Dem Thema 2.2 seng véier Kategorien, Features, Defekter, Risiken a Scholden, maachen eng implizit Prioritéitsentscheedung zu enger expliziter, moossbarer.
- **D'Kapazitéitsverdeelung iwwer Flow Items ass Null-Summe.** Méi Kapazitéit fir een Item-Typ ass manner Kapazitéit fir déi aner; de Kader mécht dës Ofwäiung siichtbar, amplaz se implizit ze loossen.
- **Déi fënnef Flow-Metriken beäntwere Geschäftsfroen, net nëmmen Engineering-Froen.** Si sinn designt, fir engem net-technesche Stakeholder presentéiert ze ginn, net bannent enger Engineering-Equipe ze bleiwen.
- **Value-Stream-Management soll kontinuéierlech sinn, keng eemoleg Kartéierungsübung.** Statesch Value-Stream-Maps verallen; de Kader ass gebaut, fir aus de Tools instrumentéiert ze ginn, déi d'Equipë schonn notzen.

## Recommandatiounen

### Äre Wäertstroum kartéieren, ier Dir eppes instrumentéiert

Ier Dir iergendeng Flow-Metrik adoptéiert, gitt de tatsächleche Wee duerch, deen eng Aarbecht vun engem identifizéierte Geschäftsbedierfnes bis zu engem Client geholl hëlt, deen Wäert kritt, a nennt all Stuf an all Iwwergab tëscht Equipën. Dat ass déi klassesch [Value-Stream-Kartéierung](https://en.wikipedia.org/wiki/Value_stream_mapping), aus der schlanker Fabrikatioun ugepasst, an se ze iwwersprangen ass dee heefegste Grond, firwat eng Flow-Framework-Adoptioun Zuele produzéiert, deenen keen vertraut: Metriken, berechent géint e net iwwerpréifte, informell verstanene Prozess, passen selten zu deem, wat wierklech geschitt.

### Flow-Metriken mat de Tools verbannen, déi Är Equipë schonn notzen

De Flow Framework ass fir kontinuéierlecht, automatiséiert Value-Stream-Management gebaut, net fir eng periodesch manuell Kartéierungsübung. Integréiert d'Flow-Item-Verfollegung direkt an d'Tools, duerch déi d'Aarbecht schonn fléisst, Jira, Azure DevOps, GitHub, amplaz e paralleltt Verfollegungssystem ze bauen, dat d'Equipë vu Hand aktualiséiere mussen. En Zoustand vun engem Flow Item soll sech selwer aktualiséieren, wéi sech dat zougrondeliggend Ticket oder de Pull Request beweegt, déiselwecht Instrumentéierung-virun-Selbstberichterstattung-Disziplin, déi dat Thema 1.5 fir all Metrik an dësem Buch recommandéiert.

### De Flow Distribution direkt de Geschäfts-Stakeholder presentéieren, net nëmmen der Engineering-Direktioun

Déi gréisst verpasst Geleeënheet mat dësem Kader ass, hien als internt Engineering-Tool ze behandelen. De Flow Distribution, de Undeel vun der Aarbecht, déi a Features versus Defekter, Risiko a Scholden fléisst (Thema 2.3), ass spezifesch designt, fir e Gespréich mat der Produkt- a Geschäftsdirektioun ze sinn, well hien eng implizit Prioritéitsentscheedung, wéi vill Kapazitéit a neie Wäert geet versus de Betrib um Lafen halen, explizit a verhandelbar mécht, amplaz se als gegeben unzehuelen.

### Déi véier Flow Items als echt Taxonomie behandelen, net als Formalitéit

Verlaangt, datt all Aarbechtseenheet beim Intake, net nodréiglech, genee enger vun de véier Flow-Item-Typen zougeuerdnent gëtt. Eng Klassifikatioun, déi no der Tatsaach ugewannt gëtt oder lass ugewannt gëtt, well "et ass am Fong e Feature", eroderéiert de ganze Wäert vun der Taxonomie, well de ganze Punkt en éierlechen, konsequenten Dossier dovun ass, wou d'Kapazitéit wierklech higaangen ass.

### Är Value-Stream-Map nei besichen, wann d'Organisatioun sech ännert, net no engem fixen Zäitplang

Eng Value-Stream-Map verallt am Moment, wou Equipegrenzen, Tooling oder d'Produkt selwer sech bedeitend änneren, net no engem arbiträren Joresrhythmus. Behandelt eng Reorganisatioun, eng grouss Tooling-Migratioun oder e wesentleche Produkt-Pivot als Ausléiser, fir de Wäertstroum nei duerchzegoen, well eng Flow-Metrik, berechent géint eng verallt Map, roueg dat Falscht moosst.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Nëmmen Pipeline-Metriken (DORA, Thema 2.10) | Einfach, gutt validéiert, bëlleg aus bestoende CI/CD-Donnéeë ze instrumentéieren | Schwäit doriwwer, wéi eng Zort Wäert geliwwert gëtt |
| Voll Flow-Framework-Adoptioun | Verbënnt d'Liwwerung mat der Geschäftsstrategie; mécht d'Wäertmëschung siichtbar a verhandelbar | Brauch eng éierlech Value-Stream-Map a konsequent Flow-Item-Klassifikatiounsdisziplin |
| Statesch, eemoleg Value-Stream-Kartéierung | Bëlleg, séier als Workshop-Übung duerchzeféieren | Verallt séier; produzéiert e Snapshot, keng lieweg Metrik |
| Kontinuéierlecht, toolintegréiert Value-Stream-Management | Live, ëmmer aktuell Donnéeën; skaléiert iwwer vill Wäertstréim | Brauch reell Tooling-Integratiounsaarbecht am Viraus |

D'zentral Spannung ass **Geschäftslieserlechkeet versus Instrumentéierungsopwand**. Pipeline-Metriken sinn bëlleg, well d'Pipeline d'Donnéeë schonn produzéiert; Value-Stream-Metriken verlaangen eng éierlech Map vum ganze Prozess an eng disziplinéiert Klassifikatiounsgewunnecht beim Intake, déi Pipeline-Metriken ni verlaangt hunn. Léist d'Spannung, andeems Dir mat engem Wäertstroum ufänkt, net der ganzer Organisatioun op eemol, en richteg kartéiert, an eréischt dann d'Flow-Item-Verfollegung an bestoend Tools integréiert, amplaz e Big-Bang-Rollout iwwer all Equipë gläichzäiteg ze versichen.

## Froen fir mat Ärem Team ze diskutéieren

1. **Kéinte mir elo eng genau Value-Stream-Map fir eist wichtegst Produkt zeechnen, oder géife mir bei e puer vun den Iwwergaben roden?** Déi meescht Organisatioune sinn dëse Wee nach ni wierklech vun Ufank bis Enn gaangen. Probéiert d'Übung éierlech a notéiert all Plaz, wou d'Grupp sech net eens ass, wat wierklech geschitt, well dës Meenungsverschiddenheet selwer diagnostesch ass.

2. **Wa mir alles, wat eis Equipe d'lescht Quartal geliwwert huet, a Features, Defekter, Risiko a Scholden klasséiere géifen, géif d'Resultat eis Produktdirektioun iwwerraschen?** Déi meescht Equipë hunn dës Opdeelung ni explizit gemaach, an d'Äntwert weist dacks eng Ënnerhaltslaascht oder e Scholdeproblem, dat virdrun an enger einfacher "geliwwert Story Points"-Zuel onsichtbar war.

3. **Hu mir e richtegen, toolintegréierte Wee, fir Flow Items ze verfollegen, oder bräicht dat, datt een Aarbecht vu Hand klasséiert a nei klasséiert?** E manuellt System zerfällt séier ënner reellem Aarbechtsvolumen; en toolintegréiert net. Bewäert éierlech, wéi een Dir wierklech prett sidd, ze erhalen.

4. **Wéini huet eis Value-Stream-Map sech zuletzt geännert, an hu mir eis Metriken ugepasst, fir dat ze reflektéieren?** Reorganisatiounen an Tooling-Migratioune maachen eng Value-Stream-Map roueg ongülteg, a wéineg Organisatiounen erënneren sech, se ze iwwerpréiwe, wann dat geschitt.

5. **Ginn eis Flow-Metriken jee direkt de Geschäfts- oder Produkt-Stakeholder presentéiert, oder bleiwen se bannent dem Engineering?** Dem Kader säi gréisste Virdeel géigeniwwer Pipeline-Metriken ass genee dëst Gespréich, an et ze iwwersprangen verléiert de gréissten Deel vum Wäert vum Kader.

6. **Wat bräicht et, fir datt een eis Flow-Item-Klassifikatioun manipuléiere kéint, ouni um Pabeier eppes Onéierleches ze maachen?** Gitt duerch, wéi eng Equipe ënner Liwwerdrock roueg Scholden- oder Risikoaarbecht als Features ëmbenenne kéint, fir méi produktiv ausgesinn, a diskutéiert, ob Dir et de Moment bemierke géift.

## Sekteure-Perspektiv

**Startup.** Eng voll Value-Stream-Map ass fir eng Fënnefpersounen-Equipe, wou jiddereen de ganze Prozess scho auswenneg kennt, normalerweis Iwwerdreiwung. Déi nëtzlech Gewunnecht op dëser Skala ass einfach, déi véier Flow-Item-Typen an de Planungsgespréicher haart auszesprieche, sou datt Scholden- a Risikoaarbecht net roueg aus dem Bléck verschwannen, am Moment, wou e Feature-Deadline dreet.

**Kleng Entreprise.** Adoptéiert d'Flow-Item-Klassifikatioun bannent dem liichte Tracking-Tool, dat Dir schonn notzt, eng etikettéiert Kolonn oder en eegent Feld, amplaz iergendeng dedizéiert Value-Stream-Management-Produkt. D'Disziplin vun der konsequenter Klassifikatioun zielt vill méi wéi d'Raffinesse vum Tooling dohannert.

**Grouss Entreprise.** Hei verdéngt de Kader säin Ënnerhalt, well eng grouss Organisatioun mat Dosende vu Wäertstréim iwwer vill Produktlinnen kee anere zouverléissege Wee huet, fir op engem Fleck ze gesinn, wéi d'Engineering-Kapazitéit tatsächlech iwwer Features, Defekter, Risiko a Scholden verdeelt ass. Investéiert an d'Tooling-Integratioun; déi manuell Alternativ iwwerlieft de Kontakt mat reeller Skala net.

**Ëffentlech Verwaltung.** De Flow Distribution gëtt enger ëffentlecher Engineering-Organisatioun eng verdeedegbar, geschäftslieserlech Äntwert op "firwat gëtt net méi nei Funktionalitéit geliwwert", wann déi éierlech Äntwert e wuessenden Undeel vun der Kapazitéit ass, deen an d'Sécherheetssanéierung oder an d'Altlaaschtscholden geet. Dës Ofwäiung siichtbar an explizit ze maachen, amplaz den Drock roueg opzehuelen, ass dacks dat eenzegt nëtzlechst, wat dëse Kader engem ëffentlechen Technologiechef bitt.

## Beispiller

**Grouss Entreprise.** D'Organisatioun fir d'Schuedplattform vun engem grousse Versécherer huet geglaabt, si géif haaptsächlech nei Features liwweren, baséiert op hire Sprint-Velocity-Rapporten. Eng éischt Value-Stream-Kartéierung a Flow-Item-Klassifikatiounsübung huet verroden, datt Scholden- a Risikoaarbecht, vill dovun undokumentéiert technesch Scholden aus engem zéngjärege Kärsystem, tatsächlech bal d'Halschent vun der gesamter Engineering-Kapazitéit verbraucht huet, e Fakt, dee keen fréiere Rapport opgedeckt hat, well dës Aarbecht ëmmer a generesch "Engineering-Aufgaben" agebaut war. Dës Opdeelung der Exekutiv-Kommissioun ze presentéieren, huet fir d'éischte Kéier an der Geschicht vun der Plattform en dedizéiert Budget fir Scholdeofbau gesécheret, amplaz datt Scholdeaarbecht weider roueg géint all Feature-Ufro konkurréiert.

**Ëffentlech Verwaltung.** D'Divisioun fir digital Servicer vun enger nationaler Steierautoritéit huet Value-Stream-Kartéierung benotzt, fir ze diagnostizéieren, firwat e Flaggschëff-Feature fir Bierger méi wéi e Joer "an Aarbecht" war, trotz stännegem Sprint-Ofschloss. D'Map huet verroden, datt de Wäertstroum tatsächlech fënnef separat Equipë mat dräi Iwwergabe spannt, déi d'Organisatiounskaart net reflektéiert huet, an d'Flow-Item-Klassifikatioun huet gewisen, datt déi tatsächlech Engineering-Zäit vum Feature en klenge Bruchdeel vu senger gesamter Flow Time war, de Rescht verbraucht duerch Iwwergabeverspéidungen tëscht Equipën, déi keng eenzel Equipe mat hire Metriken gesinn huet. D'Divisioun huet sech fir dës spezifesch Produktlinn ëm de Wäertstroum amplaz ëm d'Organisatiounskaart restrukturéiert an d'Flow Time bannent zwee Quartaler wesentlech reduzéiert.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Adoptioun vum Flow Framework ass eng verdeedegbar, geschäftslieserlech Äntwert op eng Fro, déi Pipeline-Metriken net beäntwere kënnen: ass d'Engineering-Kapazitéit esou verdeelt, wéi d'Direktioun et gleeft. D'Versécherungsbeispill hei driwwer, wat bal d'Halschent vun der Kapazitéit weist, déi an virdrun onsichtbar Scholdeaarbecht geet, ass e heefegt Muster, soubal eng Organisatioun hir Aarbecht éierlech klasséiert, an déi Siichtbarkeet schalt regelméisseg Investitioune fräi, déi eng vague "mir brauchen méi Zäit fir technesch Scholden"-Ufro ni kéint.

D'Gesamtbesëtzkäschte (TCO) konzentréieren sech op zwou Plazen: déi éischt Value-Stream-Kartéierungsübung, déi reell Facilitatiounszäit brauch, fir éierlech gemaach ze ginn, an d'Tooling-Integratioun, déi néideg ass, fir Flow-Item-Donnéeë ouni manuelle Ënnerhalt aktuell ze halen. Béid Käschte si eemoleg oder wéineg ënnerhaltsintensiv, wann se gutt gemaach sinn, wat de Kader wesentlech bëlleger ze erhale mécht, wéi en ze adoptéieren.

## Anti-Musteren a Falen

- **Value-Stream-Kartéierung als eemoleg Workshop behandelen, ni nei besicht:** d'Map verallt am Moment, wou d'Organisatioun sech ännert, an eng Metrik, berechent géint eng verallt Map, moosst dat Falscht.
- **E paralleltt, manuell ënnerhaltent Flow-Item-Verfollegungssystem bauen:** zerfällt séier ënner reellem Aarbechtsvolumen; integréiert amplaz an bestoend Tools.
- **Flow Items nodréiglech amplaz beim Intake klasséieren:** de Manipulatiounsvektor am Häerz vun dësem Thema. Ënner Liwwerdrock kann eng Equipe roueg Scholden- oder Risikoaarbecht no der Tatsaach als Features ëmbenenne, fir méi produktiv ausgesinn fir Stakeholder, déi nëmmen de Flow-Distribution-Chart gesinn, ouni datt jee een eng explizit, siichtbar Entscheedung dozou trëfft. De Guardrail ass, d'Klassifikatioun beim Intake ze verlaangen, ier d'Resultat bekannt ass, a periodesch eng Stichprouf vu klasséierten Items dogéint ze auditéieren, wat d'zougrondeliggend Ännerung tatsächlech gemaach huet, déiselwecht Audit-Disziplin, déi Thema 1.2 bei all Metrik an dësem Buch verlaangt.
- **Flow-Metriken nëmmen bannent dem Engineering halen:** verléiert dem Kader säi Haaptvirdeel, e gemeinsame Wortschatz mat de Geschäfts-Stakeholder.
- **D'Organisatiounskaart amplaz dem tatsächleche Wäertstroum kartéieren:** verstoppt equipeiwwergräifend Iwwergaben, déi dacks déi gréisst Quell vu Verspéidung sinn.
- **De Kader organisatiounswäit adoptéieren, ier en un engem Wäertstroum validéiert gouf:** riskéiert eng grouss Investitioun a Metriken, deenen keen vertraut, well déi zougrondeliggend Map ni als korrekt bestätegt gouf.

## Reifegradmodell

- **Niveau 1, Ufank:** Et gëtt keng Value-Stream-Map; Aarbecht gëtt als generesch Tickets ouni Flow-Item-Klassifikatioun verfollegt.
- **Niveau 2, Entwécklung:** E Wäertstroum gouf kartéiert a Flow Items ginn informell klasséiert, mä d'Verfollegung ass manuell an inkonsistent ugewannt.
- **Niveau 3, Standardiséierung:** D'Flow-Item-Klassifikatioun ass an bestoend Tooling integréiert a konsequent beim Intake iwwer d'wichtegst Wäertstréim ugewannt.
- **Niveau 4, Management:** De Flow Distribution gëtt regelméisseg mat Geschäfts-Stakeholder iwwerpréift, an d'Value-Stream-Maps ginn aktiv aktuell gehalen, wéi d'Organisatioun sech ännert.
- **Niveau 5, Orchestratioun:** D'Organisatioun verdeelt Engineering-Investitioun bewosst iwwer Wäertstréim mat Flow-Donnéeën, a kann op spezifesch strategesch Entscheedunge weisen, e Scholdeofbau-Budget, eng Equiperestrukturéierung, déi gemaach goufen, well de Kader eng virdrun onsichtbar Ofwäiung siichtbar gemaach huet.

## Iddie fir d'Diskussioun

1. Kéinte mir haut eng genau Value-Stream-Map fir eist Flaggschëffprodukt zeechnen, ouni ze roden?
2. Wéi vill Prozent vun der Kapazitéit vum leschte Quartal géif eng éierlech Flow-Item-Klassifikatioun weisen, ass a Scholden a Risiko gaangen, versus Features?
3. Erreechen eis Flow-Metriken aktuell Geschäfts-Stakeholder, oder bleiwen se bannent dem Engineering?
4. Wat ass déi gréisst equipeiwwergräifend Iwwergab an eisem Wäertstroum, déi eis Organisatiounskaart net reflektéiert?

## Wichtegst Erkenntnisser

- De **Flow Framework**, aus dem Mik Kersten sengem *Project to Product*, moosst, wéi eng Zort Wäert duerch eng Liwwer-Pipeline fléisst, net nëmmen, wéi séier d'Pipeline selwer leeft.
- E **Wäertstroum**, keng Equipe a keng Pipeline, ass d'Moosseenheet vum Kader, an en éierlech ze kartéieren kënnt, ier eppes instrumentéiert gëtt.
- **Flow-Item-Klassifikatioun beim Intake, net no der Tatsaach**, ass de Guardrail géint dem Thema säin zentrale Manipulatiounsvektor: roueg Scholden- oder Risikoaarbecht als Features ëmbenennen, fir méi produktiv ausgesinn.
- **Flow-Metriken mat bestoende Tools verbannen**, Jira, Azure DevOps, GitHub, amplaz mat engem parallele manuelle Verfollegungssystem, dat reell Aarbechtsvolumen net iwwerlieft.
- Presentéiert Flow-Donnéeë **direkt de Geschäfts-Stakeholder**; dat Gespréich, net en internen Engineering-Dashboard, ass dem Kader säi Haaptvirdeel géigeniwwer Pipeline-Metriken eleng.

## Referenzen a weiderféierend Lektür

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, and George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, and John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
