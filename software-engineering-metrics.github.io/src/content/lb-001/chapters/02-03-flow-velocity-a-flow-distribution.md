# 2.3 Flow Velocity a Flow Distribution

## Iwwerbléck a Motivatioun

**Flow Velocity** ass d'Zuel vun de Flow Items (Thema 2.2), déi iwwer eng gegebene Period ofgeschloss goufen, dem Flow Framework seng Moossnam fir [Duerchsaz](https://en.wikipedia.org/wiki/Throughput) (Throughput). **Flow Distribution** ass de Verhältnis vun all Flow-Item-Typ, Features, Defekter, Risiko a Scholden, ënnert de Items, déi an där selwechter Period ofgeschloss goufen. Déi zwou Metriken sinn designt, fir zesumme gelies ze ginn: d'Velocity eleng beäntwert "wéi vill hu mir geliwwert", an d'Distribution eleng beäntwert "wéi eng Zort Aarbecht war et", mä keng vun den zwou Froen bedeit vill ouni déi aner. Eng Equipe ka hir Velocity erhéijen, während hir Distribution roueg vu Features ewech a Richtung Defekt-Nacharbecht verréckelt, wat op engem Velocity-Chart no Beschleunegung ausgesäit an tatsächlech e Symptom vu sënkender Qualitéit ass.

Dës Paarung ass déiselwecht Disziplin, déi Thema 1.2 vun all Metrikfamill an dësem Buch verlaangt: ni eng Vitessezuel ouni de Guardrail berichten, dee weist, wat dës Vitesse kascht huet. Flow Velocity ass dësem Deel seng direktst Generaliséierung vun enger Throughput-Metrik, am Geescht méi no bei der Deployment-Frequenz (Thema 2.10) wéi bei enger anerer eenzeger Zuel an dësem Buch, mä item-typ-bewosst op eng Aart, déi d'Deployment-Frequenz ni war. D'Deployment-Frequenz seet Iech, wéi dacks Code an d'Produktioun kënnt; Flow Velocity, gepaart mat Distribution, seet Iech, wéi dacks Wäert an d'Produktioun kënnt a wéi eng Zort Wäert et ass.

Fir grouss Equipë mat villen zeitgläiche Wäertstréim weist dës Paarung e Muster, dat eng eenzeg Throughput-Zuel komplett verstoppt: e Wäertstroum, dessen Velocity gesond ausgesäit, während seng Distribution roueg Richtung bal reng Feature-Aarbecht gedriwwen ass, a roueg d'Scholden- a Risikokapazitéit aushongert, vun där Thema 2.2 gewarnt huet, datt se bewosst Schutz brauch. Entreprisen, déi Throughput iwwer Produktlinne vergläichen, an ëffentlech Agenturen, déi Liwwerresultater un Iwwerwaachungsorganer rapportéieren, brauchen allen zwee dës Paarung, fir rau Output net mat echtem, nohaltegem Fortschrëtt ze verwiesselen.

## Grondprinzipien

- **Velocity ouni Distribution verstoppt, wat tatsächlech geliwwert gouf.** Eng klammend Itemzuel seet näischt doriwwer, ob dës Zuel gesond, manipuléiert oder roueg a Richtung vun der einfachster verfügbarer Aarbecht verzerrt ass.
- **Distribution ouni Velocity verstoppt d'Skala.** Eng gesond ausgesinn Prozentsaz-Opdeelung bedeit wéineg, wann Dir och net wësst, wéi vill Gesamtaarbecht se representéiert.
- **Déi zwou Metriken musse ëmmer zesumme berichtet ginn.** Dat ass eng direkt Uwendung vum Guardrail-Paarungsprinzip vum Thema 1.2 op Flow-Donnéeë spezifesch.
- **Velocity ass der selwechter Substitutiounsmanipulatioun ausgesat wéi all Item-Zuel-Metrik.** Schwéier Aarbecht a vill kleng, einfach Items opspalten bléist d'Zuel op, ouni proportional méi Wäert ze liwweren.
- **Eng gesond Distribution ass kontextofhängeg, kee fixt Zil.** Thema 2.2 deckt dat déif of; Velocity an Distribution solle ëmmer géint dat Zil interpretéiert ginn, dat de Kontext implizéiert.

## Recommandatiounen

### Flow Velocity als Trendlinn rapportéieren, ni als Zuel vun enger eenzeger Period

D'Itemzuel vun enger eenzeger Period rauscht a gëtt liicht falsch gelies. Plottet d'Flow Velocity iwwer e puer openeen folgend Perioden a kuckt op den Trend, net op een Datepunkt, déiselwecht Disziplin, déi Thema 1.6 fir all Zäitreiemetrik recommandéiert, déi natierlecher Variatioun ausgesat ass.

### Ni Flow Velocity ouni hir Distribution niewendrun presentéieren

Behandelt dat als haart Regel fir all Dashboard oder Rapport, net als Nice-to-have. E Velocity-Chart, dee eleng gewise gëtt, invitéiert genee zu där Falschlecture, mat där dëst Thema ufänkt: klammen Duerchsaz, deen tatsächlech e klammenden Undeel un Nacharbecht oder einfacher Feature-Aarbecht ass, déi Scholden- a Risikokapazitéit verdrängt. Setzt béid ëmmer op déi selwecht Siicht.

### Velocity no Gréisst oder Komplexitéit gewichten, wann d'Item-Gréissten staark variéieren

Rau Itemzuel behandelt eng Eenzeilen-Konfiguratiounsännerung an eng méiwöchteg architektonesch Migratioun als gläichwäerteg, wat déi selwecht Substitutiounsmanipulatioun invitéiert, déi dëst Buch scho fir d'Deployment-Frequenz genannt huet (Thema 2.10): schwéier Aarbecht a vill kleng Items opspalten bléist d'Zuel op, ouni proportional méi ze liwweren. Wou d'Item-Gréissten staark variéieren, gewichtet d'Velocity no enger groffer Gréisst- oder Komplexitéitsschätzung, oder verfollegt d'duerchschnëttlech Item-Gréisst nieft der rauer Zuel, sou datt eng schrumpelend Duerchschnëttsgréisst niewent enger klammender Zuel siichtbar amplaz verstoppt ass.

### De Flow Distribution op Dréft beobachten, net nëmmen säin aktuelle Snapshot

Dat nëtzlechst Signal an der Flow Distribution sinn selten déi exakt Prozentsätz vun dëser Period; et ass d'Richtung vun der Ännerung iwwer e puer Perioden. Eng stänneg Dréft, Features klammen, während Scholden a Risiko roueg schrumpelen, verdéngt et, bei de Stakeholder uschwätzt ze ginn, laang ier se zu där Aart vu Qualitéits- oder Sécherheetsproblem gëtt, vun där Thema 2.2 warnt, datt se sech ënner engem Feature-Factory-Muster onsichtbar opbaut.

### Flow Velocity iwwer Wäertstréim nëmmen mat echter Suergfalt vergläichen

Zwee Wäertstréim mat ënnerschiddlecher Item-Granularitéit, ënnerschiddleche Equipegréissten oder ënnerschiddleche Produktphasen sinn net direkt op rauer Velocity eleng vergläichbar, dee selwechte Fairness-Problem, deen Thema 2.10 fir d'Deployment-Frequenz iwwer Equipë nennt. Benotzt d'Velocity fir den eegenen Trend vun engem Wäertstroum als éischt, a versicht eréischt dann e Wäertstroum-iwwergräifende Verglach, nodeems Dir wierklech vergläichbar Item-Definitioune a Granularitéit bestätegt hutt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Rau Item-Zuel-Velocity eleng | Einfach ze berechnen an z'erklären | Substitutiounsmanipulatioun ausgesat; verstoppt, wéi eng Zort Wäert geliwwert gouf |
| Velocity gepaart mat Distribution | Weist Skala a Wäertmëschung zesummen | Brauch disziplinéiert Flow-Item-Klassifikatioun (Thema 2.2), fir bedeitend ze sinn |
| Gréisstgewichtet Velocity | Widdersteet der Substitutiounsmanipulatioun duerch Item-Gréisstopspaltung | Brauch eng konsequent, ofgemaach Gréisstmethod iwwer d'Equipe |
| Wäertstroum-iwwergräifende Velocity-Verglach | Nëtzlech fir Portfolio-Investitiounsentscheedungen | Liicht ongerecht, ouni wierklech vergläichbar Item-Definitioune ze bestätegen |

D'zentral Spannung ass **Einfachheet versus Manipulatiounsresistenz**. Rau Itemzuel ass dat einfachst Zuel ze berechnen an z'erklären, mä et ass och déi einfachst, fir se opzeblosen, andeems schwéier Aarbecht a vill kleng Stécker opgeschloen gëtt. Léist d'Spannung, andeems Dir d'Haaptmetrik einfach hält, rau Velocity gepaart mat Distribution, an d'Gréisstgewichtung fir Wäertstréim reservéiert, wou d'Item-Gréissten bekanntlech genuch variéieren, datt déi einfach Zuel aktiv irreféierend ginn ass.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wann mir Flow Velocity rapportéieren, gëtt d'Flow Distribution ëmmer niewendrun gewisen, oder steet d'Velocity heiansdo eleng?** Eng Velocity-Zuel ouni hir Distribution ass no dem zentrale Prinzip vun dësem Thema e onkomplette Bild. Kontrolléiert Är tatsächlech Dashboards a Rapporte op dës Lück.

2. **Huet sech eis duerchschnëttlech Item-Gréisst zesumme mat enger klammender Velocity geännert, a géife mir et wëssen, wann et esou wier?** Eng schrumpelend Duerchschnëttsgréisst niewent enger klammender Zuel ass d'spezifesch Signatur vun der Substitutiounsmanipulatioun, ugewannt op Flow Items. Zitt déi tatsächlech Donnéeën, amplaz unzehuelen, datt d'Muster feelt.

3. **Hu mir jee eis Velocity mat där vun enger anerer Equipe vergläicht, ouni ze bestätegen, datt eis Item-Definitioune a Granularitéit wierklech passen?** E ongerechte Verglach hei kann eng Equipe Richtung Manipulatioun vun hiren eegenen Zuelen dréngen, nëmmen, fir vergläichbar auszegesinn, wat dat selwecht Risiko widderhëlt, dat dëst Buch scho fir d'Deployment-Frequenz nennt.

4. **Ass eis Flow Distribution an de leschte puer Perioden an eng Richtung gedriwwen, an huet dat jiddereen bewosst entscheet?** Eng lues Dréft ass Period fir Period einfach ze verpassen. Plottet e puer Perioden zesummen a sicht éierlech no engem Trend, ier Dir unhëlt, déi aktuell Opdeelung wier stabil.

5. **Wann een eis Flow Velocity opbloe wéilt, ouni méi reell Aarbecht ze maachen, wat wier deen einfachste Wee, a géif eis aktuell Berichterstattung et erwëschen?** Gitt déi spezifesch Mechanik vum Opspaltung vu schwéieren Items a einfach duerch, an diskutéiert, ob Äre Dashboard dat Muster tatsächlech verroden géif.

6. **Erreechen eis Velocity- an Distributiounszuelen jee zesumme d'Geschäfts-Stakeholder, oder reest nëmmen d'Velocity-Schlagzeil no uewen?** D'Paarungsprinzip schützt nëmmen géint Falschlecture, wann béid Hälften tatsächlech vun de Leit gesi ginn, déi Entscheedungen aus den Donnéeë treffen.

## Sekteure-Perspektiv

**Startup.** Flow Velocity ass op dëser Skala normalerweis informell einfach ze verfollegen, well dat ganzt Team schonn e groffe Gefill fir den Duerchsaz huet. Déi nëtzlech Disziplin ass et, se och informell mat der Distribution ze paaren, sou datt e Grënner eng klammend Ticketzougmaachzuel net mat echtem Feature-Fortschrëtt verwiesselt, wann d'Zuel tatsächlech vu fréier Bug-Fixing dominéiert ass.

**Kleng Entreprise.** Verfollegt Velocity an Distribution zesummen am liichte Tool, dat Dir schonn fir d'Flow-Item-Klassifikatioun (Thema 2.2) notzt; keng dedizéiert Analytics-Plattform ass op dëser Skala néideg. D'Gewunnecht, se ëmmer niewenee ze gesinn, zielt méi wéi all Tooling-Raffinesse.

**Grouss Entreprise.** De Wäertstroum-iwwergräifende Velocity-Verglach ass op dëser Skala fir d'Portfolio-Prioritéitssetzung verlockend, a et ass och dat, wou d'Fairness-Risiko am gréissten ass, well verschidde Produktlinne legitim ganz ënnerschiddlech Item-Granularitéit hunn. Investéiert an d'Bestätegung vu vergläichbare Definitiounen, ier Dir Velocity-Verglécher benotzt, fir Investitiounsentscheedungen tëscht Equipën ze justifizéieren.

**Ëffentlech Verwaltung.** Flow Velocity gepaart mat Distribution gëtt engem ëffentlechen Technologiechef eng vill méi staark Beweisbasis fir d'Berichterstattung vum Liwweroutput un Iwwerwaachungsorganer wéi rauen Duerchsaz eleng, well se net nëmmen weise kann, wéi vill geliwwert gouf, mä datt d'Mëschung eng bewosst, verdeedegbar Verdeelung iwwer nei Funktionalitéit, Defektbehiewung a Risikomanagement reflektéiert.

## Beispiller

**Grouss Entreprise.** D'Plattformequipe vun engem Softwareverkeefer huet dräi openeen folgend Quartaler stänneg klammend Flow Velocity gemellt, en Trend, deen d'Direktioun als beschleunegt Liwwerung gefeiert huet. Eng méi genau Kontroll vun der Flow Distribution, eréischt no enger Clientsescalatioun iwwer widderhuelend Bugs ugefrot, huet verroden, datt den Undeel "Features" un där klammender Velocity tatsächlech vu 70% op 45% iwwer déiselwecht Period gefall war, mat Defekt-Fix-Items, déi d'Lück gefëllt hunn. D'Equipe hat méi Items geliwwert, mä en ëmmer méi klenge Bruchdeel dovun war nei Wäert; de Rescht war Nacharbecht, dee de Velocity-Chart eleng komplett verstoppt hat.

**Ëffentlech Verwaltung.** D'Datenplattform-Equipe vun enger nationaler Statistikagence huet Flow Velocity als hir primär Liwwermetrik fir e Joresrapport un hire Iwwerwaachungsrot verfollegt. Wéi e Memberen vum Rot gefrot huet, wéi en Undeel vun där Velocity nei ëffentlech Fäegkeet representéiert, huet d'Equipe entdeckt, datt se d'Zuel ni no Flow-Item-Typ opgebrach hat a net direkt äntwere konnt. D'Agence huet duerno gepaarten Velocity-a-Distribution-Rapportage ugeholl, déi gewisen huet, datt Risiko- a Compliance-Aarbecht, getriwwen vun enger neier Dateschutzreglementéierung, legitim e wuessenden Undeel vun der Kapazitéit verbraucht hat, eng verdeedegbar Verdeelung, déi de Rot gären akzeptéiert huet, soubal se explizit gewisen gouf, amplaz implizit an engem onerklärten Velocity-Dip ze bleiwen.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Paarung vu Velocity mat Distribution ass eng méi éierlech, méi verdeedegbar Rechenschaft vum Liweroutput wéi eng vun den zwou Zuelen eleng gëtt. D'Beispill vum Softwareverkeefer hei driwwer, wat entdeckt huet, datt klammend Velocity tatsächlech sënkend Feature-Output reflektéiert huet, ass genee déi Aart vu Falschlecture, déi dës Paarung verhënnert, a dëst Muster fréi ze fänken ass vill bëlleger, wéi et eréischt ze entdecken, nodeems e clientsorientéiert Qualitéitsproblem d'Fro erzwéngt.

D'Gesamtbesëtzkäschte (TCO) si minimal, soubal d'Flow-Item-Klassifikatioun (Thema 2.2) schonn op der Plaz ass: d'Distribution ass eng einfach Aggregatioun vun aflaach klasséierten Items, an d'Disziplin, béid Metriken zesumme ze weisen, ass eng Berichtskonventioun, keng technesch Investitioun. Déi meescht Käschte vun de Recommandatioune vun dësem Thema goufen scho bezuelt, wéi d'Organisatioun éierlech Flow-Item-Klassifikatioun an éischter Linn ugeholl huet.

## Anti-Musteren a Falen

- **Flow Velocity ouni Distribution rapportéieren:** de Manipulatiounsvektor am Häerz vun dësem Thema. Eng Equipe ënner Liwwerdrock kann d'Itemzuel erhéijen, andeems se kleng, einfach Feature-Aarbecht bevorzugt a méi schwéier Scholden-, Risiko- oder Defekt-Items vermeit, oder andeems se grouss Items a vill kleng opspaltt, an e Velocity-Chart, dee eleng gewisen gëtt, liest sech als Beschleunegung amplaz als déi tatsächlech Verréckelung vun deem, wat geliwwert gëtt. De Guardrail ass déiselwecht Paarungsdisziplin, déi Thema 1.2 duerch dëst ganzt Buch verlaangt: ni Velocity ouni Distribution weisen, a periodesch d'duerchschnëttlech Item-Gréisst nieft der Zuel kontrolléieren, fir spezifesch d'Opspaltung ze erwëschen.
- **Velocity iwwer Wäertstréim mat ënnerschiddlecher Item-Granularitéit vergläichen:** produzéiert e ongerechte, irreféierende Verglach.
- **D'Distribution vun enger eenzeger Period als stabil behandelen:** verpasst eng lues, bedeitend Dréft, déi nëmmen eng Trendsiicht verréit.
- **Nëmmen d'Velocity-Schlagzeil bei d'Geschäfts-Stakeholder kommen loossen:** verléiert de ganze Schutzwäert vum Paarungsprinzip.
- **D'duerchschnëttlech Item-Gréisst ignoréieren, wärend ee klammend Velocity feiert:** verpasst déi spezifesch Signatur vun der Substitutiounsmanipulatioun.
- **E Velocity-Zil ouni Referenz zur Distribution setzen:** invitéiert genee zu der Manipulatioun, vir déi dëst Thema mam Numm warnt.

## Reifegradmodell

- **Niveau 1, Ufank:** Flow Velocity, wann se verfollegt gëtt, gëtt eleng ouni Distributiounsdonnéeë berichtet, an keen huet op Substitutiounsmanipulatioun kontrolléiert.
- **Niveau 2, Entwécklung:** E puer Equipë verfollegen d'Distribution, mä se ass net konsequent mat der Velocity an der Berichterstattung gepaart oder als Trend iwwerpréift.
- **Niveau 3, Standardiséierung:** Velocity an Distribution ginn ëmmer zesumme berichtet, als Trends gekuckt, mat iwwerwaachter duerchschnëttlecher Item-Gréisst, fir Substitutiounsmanipulatioun ze erwëschen.
- **Niveau 4, Management:** Distributiounsdréft gëtt proaktiv ënnersicht, ier se e Qualitéits- oder Sécherheetsproblem gëtt, an Wäertstroum-iwwergräifend Velocity-Verglécher gi nëmmen gemaach, nodeems wierklech vergläichbar Item-Definitioune bestätegt goufen.
- **Niveau 5, Orchestratioun:** Velocity an Distribution informéieren direkt Investitiounsentscheedungen um Portfolio-Niveau, an d'Organisatioun kann op spezifesch Fäll weisen, wou Distributiounsdréft gefaange a korrigéiert gouf, ier se e siichtbare Feeler verursaacht huet.

## Iddie fir d'Diskussioun

1. Enthält eis Flow-Velocity-Berichterstattung ëmmer d'Distribution, oder hu mir jee dat eent ouni dat anert gewisen?
2. Huet sech eis duerchschnëttlech Flow-Item-Gréisst viru kuerzem zesumme mat enger Ännerung vun der Velocity verréckelt?
3. Géife mir wëssen, wann eis Flow Distribution an de leschte Quartaler stänneg gedriwwen wier?
4. Wat géif et brauchen, fir datt een eis Velocity opbléist, ouni méi reellen Wäert ze liwweren, a géife mir et bemierken?

## Wichtegst Erkenntnisser

- **Flow Velocity** moosst den Duerchsaz; **Flow Distribution** moosst, wéi eng Zort Aarbecht dësen Duerchsaz representéiert. Berichtet se ëmmer zesumme.
- Dës Paarung ass eng direkt Uwendung vum **Guardrail-Prinzip** vum Thema 1.2: ni eng Vitessezuel ouni de Kontext weisen, wat se kascht huet.
- Dem Thema säi zentrale Manipulatiounsvektor ass **d'Velocity eleng ze rapportéieren**, wat eng Verréckelung Richtung einfacher Feature-Aarbecht oder Item-Opspaltung verstoppe kann, déi d'Zuel ophëlt, ouni proportionalen Wäert ze liwweren.
- **Distributiounsdréft** ass am siichtbarsten als Trend iwwer e puer Perioden, net am Snapshot vun enger eenzeger Period.
- **Wäertstroum-iwwergräifend Velocity-Verglécher** brauche wierklech vergläichbar Item-Definitioune, fir fair ze sinn; ouni dat irreféiere se méi, wéi si informéieren.

## Referenzen a weiderféierend Lektür

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble, and Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
