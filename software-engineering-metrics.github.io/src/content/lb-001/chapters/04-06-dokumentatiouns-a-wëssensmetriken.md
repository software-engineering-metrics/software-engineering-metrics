# 4.6 Dokumentatiouns- a Wëssensmetriken

## Iwwerbléck a Motivatioun

Dëst Thema schléisst den Deel 4 of, andeems et moosst, ob d'Wëssen, dat néideg ass, fir eng Codebase sécher z'ënnerhalen, tatsächlech dokumentéiert a fannbar ass, net nëmmen, ob Dokumentatioun technesch iergendwou existéiert. Thema 3.5 huet Kommunikatioun a Zesummenaarbecht als Entwécklererfahrungs-Suerg behandelt; dëst Thema behandelt déiselwecht zougrondeliggend Fro, d'Verfügbarkeet vu Wëssen, vun der Code-Säit aus: huet en neien Ingenieur, oder en bestoenden, deen un onbekanntem Code schafft, dat, wat e brauch, fir eng sécher Ännerung ze maachen, oder lieft dat Wëssen nëmmen an de Käpp vun enger schrumpelender Zuel vun dauerhaften Leit.

D'Moossdefi hei ass wierklech schwéier, méi schwéier wéi déi meescht aner Metriken an dësem Buch, well d'Qualitéit an d'Nëtzlechkeet vun Dokumentatioun inherent méi subjektiv sinn wéi eng Ofdeckungsprozentzuel oder eng Komplexitéitsscore. Dem Thema säin Usaz ass et, Proxyen fir Nëtzlechkeet amplaz fir Existenz ze moossen: wéi dacks Dokumentatioun tatsächlech opgeruff gëtt, wéi dacks déiselwecht Fro gestallt gëtt, obwuel eng dokumentéiert Äntwert existéiert, a wéi laang et dauert, bis een, deen mat engem System net vertraut ass, doran produktiv gëtt. Kee vun dëse Proxyen ass eleng perfekt, mä zesummen ginn se e vill éierlecht Bild wéi d'Zielen vun de Wiki-Säiten oder README-Dateien, déi eng Codebase enthält.

Fir grouss Equipë kumuléiere sech dem Thema seng Suergen mat der organisatorescher Zougehéieregkeetsdauer an der Fluktuatioun op Weeër, déi liicht ze ënnerschätzen sinn, bis eng Kris d'Thema erzwéngt: e System, dat Joren vun deenen selwechten zwee Ingenieuren ënnerhale gëtt, ka perfekt mat bal keng schrëftlecher Dokumentatioun funktionéieren, bis zum Moment, wou allen zwee am selwechte Joer ophalen, an där Zäit d'Organisatioun entdeckt, datt d'Wëssen ni anzwousch dauerhaft festgehale gouf. Entreprisen a Regierungsorganisatiounen, mat typesch méi laange Systemliewensdauer a manner séchere Personalkontinuitéit wéi e Startup, droen dëse Risiko méi akut wéi déi meescht.

## Grondprinzipien

- **Dokumentatiounsexistenz ass net dat selwecht wéi Dokumentatiounsnëtzlechkeet.** Moosst, ob se tatsächlech hëlleft, net nëmmen, ob se do ass.
- **Widderholl Froen trotz dokumentéierte Äntwerten weisen e Fannbarkeetsproblem, kee Dokumentatiounsopwandsproblem.** Méi Inhalt ass net ëmmer d'Léisung.
- **D'Onboarding-Zäit bis zum produktive Bäitrag ass e staarke, praktesche Proxy** fir déi allgemeng Wëssensgesondheet, direkt mat de Zesummenaarbechtsmetriken vum Thema 3.5 verbonnen.
- **Wëssen, dat nëmmen an de Käpp vu Leit lieft, ass en Dauerhaftegkeetsrisiko,** kee stabile, nohaltegen Zoustand, egal wéi gutt et aktuell funktionéiert.
- **Dokumentatioun verfällt.** Eng Säit, déi viru engem Joer korrekt war, ka jiddefalls elo aktiv irreféierend sinn, an d'Verale selwer muss verfollegt ginn.

## Recommandatiounen

### Dokumentatiounszougrëff a Verale verfollegen, net nëmmen d'Existenz

Wou Är Dokumentatiounsplattform et ënnerstëtzt, verfollegt, wéi dacks Säite tatsächlech gekuckt ginn, a getrennt, wéi laang et hir leschte Mise-à-jour hir ass, relativ dozou, wéi dacks de zougrondeliggende System, dee se beschreift, sech geännert huet (d'Cross-Referenzéierung vun Churn-Donnéeë aus dem Thema 4.3 ass hei direkt nëtzlech). Eng Säit, déi e System beschreift, dee sech wesentlech geännert huet, zënter datt d'Säit fir d'lescht beaarbecht gouf, ass e staarke Kandidat dofir, aktiv irreféierend amplaz nëmmen onhëllefräich ze sinn, an dëst Veralesignal verdéngt op d'mannst esou vill Opmierksamkeet wéi d'Verfollegung, ob Dokumentatioun iwwerhaapt existéiert.

### Op widderholl Froen als Fannbarkeetssignal oppassen

Wann déiselwecht Fro widderholl an engem Team-Chat-Kanal oder während dem Onboarding gestallt gëtt, obwuel eng dokumentéiert Äntwert technesch iergendwou existéiert, weist dëst Muster e Fannbarkeetsproblem, d'Äntwert ass net do, wou d'Leit natierlech no hir sichen, amplaz e Dokumentatiounsopwandsproblem, dat méi Schreiwe léise géif. Verfollegt widderkéierend Froen explizit a benotzt se, fir ze prioritiséieren, bestoenden Inhalt nei ze organiséieren oder besser siichtbar ze maachen, amplaz méi dovunner ze schreiwen.

### D'Onboarding-Zäit bis zum éischte sënnvollen, onofhängege Bäitrag moossen

Dës Metrik, am Thema 3.5 als Zesummenaarbechtssignal agefouert, ass vun der Code-Säit aus gläichermoossen e Signal fir Dokumentatiouns- a Wëssensgesondheet. Eng konsequent kuerz, virauszesoubar Onboarding-Zäit suggeréiert wierklech zougänglecht, korrekt Wëssen; eng laang, héich variabel Zäit, besonnesch eng, déi staark dovun ofhänkt, wéi eng spezifesch Persoun zoufälleg en neit Equipememberen onboardéiert, suggeréiert Wëssen, dat geféierlech am individuellen Gedächtnis konzentréiert ass, amplaz an dauerhafter, schrëftlecher Form.

### Net dokumentéiert kritesch Wëssensberäicher explizit identifizéieren a prioritiséieren

Cross-referenzéiert Är Wëssenskonzentratiounsdonnéeën (dem Thema 3.5 seng [Bus-Factor](https://en.wikipedia.org/wiki/Bus_factor)-Analyse) mat der Dokumentatiounsofdeckung: e System mat engem Bus Factor vun engem a ouni sënnvoll Dokumentatioun ass eng schwéier, kumuléierend Risiko, déi prioritär Opmierksamkeet iwwer engem gutt dokumentéierte System mat deemselwechte niddrege Bus Factor verdéngt, well d'Dokumentatioun op d'mannst eng deelweis Mitigatioun liwwert, wärend en dedizéierte Nofolger ausgebilt gëtt.

### Dokumentatiounsscholden als Kategorie bannent Ärem technesche-Scholden-Réckstand behandelen

Amplaz Dokumentatiounslücken getrennt an informell ze verfollegen, féiert bedeitend Dokumentatiounslücken an deeselwechte siichtbaren, quantifizéierte Réckstand an, deen am Thema 4.5 beschriwwe gëtt, besonnesch fir kritesch Systemer mat niddregem Bus Factor, sou datt Dokumentatiounsaarbecht fair ëm prioritiséiert Kapazitéit konkurréiert, amplaz perpetuell als Aufgab mat méi niddregem Status am Verglach zur code-fokusséierter Scholdenbehiewung opgeschuede ze ginn.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Keng Dokumentatiounsmoossung | Niddregen Opwand | Wëssensrisiko bleift onsiichtbar, bis eng Kris d'Entdeckung erzwéngt |
| Dokumentatiounsexistenz zielen (Säitenzuel, README-Präsenz) | Einfach, liicht ze mellen | Seet näischt iwwer Nëtzlechkeet, Genauegkeet oder Fannbarkeet |
| Zougrëff a Verale verfollegen | Weist tatsächlech Nëtzlechkeet a Verfall | Brauch Analytik vun der Dokumentatiounsplattform a lafend Iwwerpréifungsdisziplin |
| Onboarding-Zäit als Proxy | Praktesch, konkret, direkt mat reellem Geschäftsimpakt verbonnen | Indirekt; aner Faktore beaflossen och d'Onboarding-Geschwindegkeet |

D'zentral Spannung ass **Moossbarkeet versus Bedeitung**. Dokumentatiounsexistenz ass trivial einfach ze zielen a seet Iech bal näischt Nëtzlecht; wierklech Nëtzlechkeet, ob een tatsächlech dokumentéiert Wëssen fanne kann a sech doropper verloosse kann, wann hie se brauch, ass dat, wat tatsächlech zielt, mä et ass méi schwéier direkt ze moossen. Léist d'Spannung, andeems Dir déi Proxyen, déi dëst Thema recommandéiert, Zougrëffsmuster, Verale relativ zum Churn, widderholl Froen an Onboarding-Zäit, a Kombinatioun benotzt, an akzeptéiert, datt kee vun hinnen eleng perfekt ass, awer datt hir Konvergenz vill méi sënnvoll ass wéi eng Existenzzuel eleng.

## Froen fir mat Ärem Team ze diskutéieren

1. **Existéiert fir eise kritesche System mam niddregste Bus Factor sënnvoll, korrekt Dokumentatioun tatsächlech, oder géif en ofgoenden Expert de gréissten Deel vum richtege Wëssen mathuelen?** Dat ass déi schaarfst, konkretst Versioun vun der zentraler Suerg vun dësem Thema; beäntwert se éierlech fir Äre eenzege riskantste System als éischt.

2. **Wéi eng Fro gëtt an eisem Team-Chat widderholl gestallt, obwuel eng dokumentéiert Äntwert iergendwou existéiert?** Wann Dir direkt eng nenne kënnt, ass dat e Fannbarkeetsproblem, dat et wäert ass, direkt reparéiert ze ginn, wahrscheinlech duerch Neiorganisatioun oder besser Siichtbarmaache vum bestoenden Inhalt amplaz méi ze schreiwen.

3. **Wéi laang huet eist rezentst neit Equipememberen gebraucht, fir säi éischte sënnvollen, onofhängege Bäitrag ze maachen, a wéi huet dat mam Equipememberen virdrun verglach?** Eng grouss, onerkläert Variatioun tëscht Eenzele weist dacks op Wëssen, dat staark dovun ofhänkt, wien zoufälleg een onboardéiert, amplaz op dauerhafte, zougänglech Dokumentatioun.

4. **Wéini hu mir fir d'lescht kontrolléiert, ob e Stéck Dokumentatioun nach korrekt war, relativ dozou, wéi vill de zougrondeliggende System sech geännert huet, zënter se geschriwwe gouf?** Wann déi éierlech Äntwert "mir kontrolléieren dat net systematesch" ass, ass dëst Veralerisiko wahrscheinlech méi grouss, wéi iergendeen aktuell unhëlt.

5. **Enthält eise Réckstand vun technesche Scholden (Thema 4.5) Dokumentatiounslücken, oder gëtt Dokumentatiounsaarbecht perpetuell als méi niddreg-statusen Aufgab am Verglach zu Code-Fixen opgeschuede?** Kuckt Äre tatsächleche Réckstand un a kuckt, ob Dokumentatiounsscholden siichtbar sinn a ëm prioritiséiert Kapazitéit konkurréieren, oder effektiv onsiichtbar sinn.

6. **Wat géif et eis kaschten, wann déi eng oder zwou Persounen, déi eise kritesche, am mannste dokumentéierte System verstinn, am selwechte Joer fortgoe géifen?** Dës konkret, onbequem Fro ass et wäert, éierlech beäntwert ze ginn, amplaz d'Risiko als abstrakt oder onwahrscheinlech ze behandelen.

## Sekteure-Perspektiv

**Startup.** Formell Dokumentatiounsmetriken sinn normalerweis onnéideg bei engem klenge Team, wou Wëssen sech duerch konstant, direkt Gespréicher verbreet. D'Risiko, op dat ee muss oppassen, ass déiselwecht Bus-Factor-Konzentratioun, virun där Thema 3.5 warnt, elo spezifesch op Dokumentatioun ugewannt: wann d'Equipe iwwer d'Gréisst eraus wiisst, wou jiddereen deeglech schwätzt, gëtt net dokumentéiert Wëssen, dat informell gutt geschafft huet, zu enger reeller Verbindlechkeet.

**Kleng Entreprise.** Prioritiséiert, fir als éischt Äre kritesche, am mannste redundante System ze dokumentéieren, och informell, amplaz ëmfaassend Dokumentatioun iwwer alles unzestriewen. E kuerzt, korrekt Dokument, dat Äre riskantste eenzege Feelerpunkt deckt, liwwert méi reellen Wäert wéi breet, awer flaach Ofdeckung iwwerall.

**Grouss Entreprise.** Dokumentatiounsverale a Fannbarkeet skaléieren allen zwee hei schlecht, well eng grouss Organisatioun Dokumentatioun iwwer vill Equipë a Plattforme méi séier accumuléiert, wéi iergendeen se aktuell halen oder konsequent organiséiere kann. Investéiert an Dokumentatiounsplattform-Analytik, fir Zougrëff a Verale op Skala ze verfollegen, a behandelt Dokumentatiounsscholden als éischtklasseg Kategorie an Ärem organisatiounswäite Scholden-Réckstand.

**Ëffentlech Verwaltung.** Laang Zougehéieregkeetsdauer, déi an ëffentlechen Organisatioune heefeg ass, ka schwéiert Risiko vu net dokumentéiertem Wëssen hannert scheinbarer Stabilitéit verstoppen, well e System, dee fofzéng Joer vun der selwechter Persoun ënnerhale gouf, perfekt funktionéiere ka, bis déi Persoun an d'Pensioun geet. Behandelt d'Dokumentatiounsgesondheet explizit als Kontinuitéits-vun-den-Operatiounen-Suerg, direkt mat der Personal- an Nofolgeplanung verbonnen, net nëmmen als Engineering-Schéinheet.

## Beispiller

**Grouss Entreprise.** Eng Finanzservicefirma huet während enger net verwandter Reorganisatioun entdeckt, datt hire Kär-Risikoberechnungsmotor keng sënnvoll Dokumentatioun iwwer e puer verale Code-Kommentare eraus hat, an déi zwee Ingenieuren, déi en am beschte verstanen hunn, allen zwee gläichzäiteg op eng nei Initiativ ëmgesat goufen. En Noutfall-Dokumentatiounseffort, ënner bedeitendem Zäitdrock duerchgefouert, huet dat kritescht Wëssen extrahéiert an opgeholl, ier d'Ëmsetzung a Kraaft getrueden ass, mä de Prozess huet e puer Woche dedizéiert Senior-Ingenieur-Zäit gebraucht, déi méi graduell a bëllegere kéint verdeelt gi sinn, wann d'Dokumentatiounsgesondheet proaktiv verfollegt a prioritiséiert gi wier, amplaz als Noutfall entdeckt ze ginn.

**Ëffentlech Verwaltung.** Dem Fallmanagementsystem vun enger Staatsregierung, Joerzéngte al, hat iwwer d'Joren substantiell Dokumentatioun accumuléiert, mä en Fannbarkeets-Audit huet festgestallt, datt nei Equipemembere konsequent relevant bestoend Dokumentatioun net fonnt hunn an widderholl déiselwecht Handvoll Froen an Team-Kanäl gestallt hunn, Froen, déi tatsächlech scho iergendwou an der ausgedehnter, schlecht organiséierter Dokumentatiounsplattform vun der Agence beäntwert waren. Amplaz méi Inhalt ze schreiwen, huet d'Agence an d'Neiorganisatioun a Verbesserung vun der Sich- a Navigatiounsstruktur vun hirer bestoender Dokumentatioun investéiert, an eng Follow-up-Ëmfro huet eng moossbar Reduktioun vun widderholl Froen an eng sënnvoll méi séier gemellt Onboarding-Erfahrung fir nei Mataarbechter gewisen, ouni eng eenzeg nei Säit un Inhalt derbäizesetzen.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der bewossten Moossung a vum Management vun der Dokumentatiounsgesondheet sinn vermidde Kriskäschten: d'Beispill vun der Finanzservicefirma hei driwwer weist den Ënnerscheed tëscht proaktiver, graduell Wëssenserfaassung an engem deieren, komprimierten Noutfalleffort, deen duerch ongeplangt Personalbewegung erzwonge gouf. Net dokumentéiert kritescht Wëssen ass eng stänneg Verbindlechkeet, déi siichtbar näischt kascht, bis zum Moment, wou se op eemol ganz deier gëtt.

D'Gesamtbesëtzkäschte (TCO) sinn haaptsächlech d'Disziplin, d'Proxyen ze verfollegen, déi dëst Thema recommandéiert, Zougrëffsmuster, Verale, widderholl Froen, Onboarding-Zäit, an d'Bereetschaft, Dokumentatiounslücken an e prioritiséierte Réckstand ze integréieren, amplaz se als perpetuell méi niddreg-statusen Aarbecht wéi code-fokusséiert ze behandelen. Dës Disziplin kascht vill manner wéi d'Krisemodus-Wëssensextraktioun, déi d'Beispill vun der Finanzservicefirma als Alternativ weist.

## Anti-Musteren a Falen

- **Dokumentatiounsexistenz amplaz Nëtzlechkeet zielen:** seet Iech bal näischt doriwwer, ob Wëssen tatsächlech zougänglech ass, wann et gebraucht gëtt.
- **Méi Inhalt als Äntwert op widderholl Froen schreiwen, ouni virdru d'Fannbarkeet ze kontrolléieren:** adresséiert dacks dat falscht Problem komplett.
- **Ni d'Dokumentatiounsverale relativ dozou kontrolléieren, wéi vill de System sech geännert huet:** riskéiert aktiv irreféierend, verale Inhalt.
- **Dokumentatiounsscholden als perpetuell méi niddreg-statusen wéi Codescholden behandelen:** léisst se chronesch deprioritiséiert an onsiichtbar um Réckstand.
- **Scheinbar Stabilitéit, e System, dat sech a Joere net geännert huet, mat niddregem Risiko verwiesselen:** ka e schwéieren, net dokumentéierte Bus-Factor-Problem hannert engem System verstoppen, dat säi eenzegen Expert einfach nach net gebraucht huet.
- **Kritescht net dokumentéiert Wëssen nëmmen während enger Noutfall-Personaltransitioun entdecken:** de deieren, vermeidbare Versoensmodus, deen dëst Thema gebaut ass, ze verhënneren.

## Reifegradmodell

- **Niveau 1, Ufank:** D'Dokumentatiounsgesondheet gëtt net gemooss; Wëssenskonzentratioun a Veralerisiko ginn nëmmen duerch Kris entdeckt.
- **Niveau 2, Entwécklung:** E bëssen Dokumentatioun existéiert, mä et gëtt keng systematesch Verfollegung vu Zougrëff, Verale oder Fannbarkeet.
- **Niveau 3, Standardiséierung:** Zougrëff a Verale ginn fir kritesch Systemer verfollegt, an d'Onboarding-Zäit gëtt als Proxy fir d'Wëssensgesondheet organisatiounswäit gemooss.
- **Niveau 4, Management:** Dokumentatiounslücke ginn an de prioritiséierte Réckstand vun technesche Scholden integréiert, cross-referenzéiert mam Bus-Factor-Risiko, fir déi schwéierst kombinéiert Risike ze identifizéieren.
- **Niveau 5, Orchestratioun:** D'Organisatioun identifizéiert a behandelt proaktiv Risiko vu net dokumentéiertem kritesche Wëssen, ier eng Personaltransitioun d'Thema erzwéngt, a kann op spezifesch, moossbar Verbesserunge bei Onboarding oder Incident-Äntwert weisen, déi op Dokumentatiounsinvestitioun zeréckzeféieren sinn.

## Iddie fir d'Diskussioun

1. Wat ass eis aktuell schwéierst Kombinatioun vun niddregem Bus Factor a schlechter Dokumentatioun?
2. Wéi eng Fro gëtt widderholl gestallt, obwuel eng dokumentéiert Äntwert existéiert?
3. Wéi géife mir wëssen, ob e Stéck kritesch Dokumentatioun verale an irreféierend gi wier?
4. Enthält eise Réckstand vun technesche Scholden Dokumentatiounslücken, oder sinn se onsiichtbar?
5. Wat géif et eis kaschten, wann den eenzegen Expert vun eisem am mannste dokumentéierte System dëst Joer fortgoe géif?

## Wichtegst Erkenntnisser

- Moosst **Nëtzlechkeet, net Existenz**: ob Dokumentatioun tatsächlech hëlleft, mat Proxyen wéi Zougrëffsmuster, Verale a widderholl Froen.
- **Widderholl Froen trotz dokumentéierte Äntwerten** weisen e Fannbarkeetsproblem, net onbedéngt e Problem vum Inhaltsopwand.
- **D'Onboarding-Zäit bis zum produktive Bäitrag** ass e staarke, praktesche Proxy fir déi allgemeng Wëssensgesondheet.
- **Net dokumentéiert kritescht Wëssen ass eng kumuléierend Risiko,** besonnesch kombinéiert mat engem niddrege Bus Factor (Thema 3.5); et kascht siichtbar näischt, bis et op eemol vill kascht.
- Féiert **Dokumentatiounslücken an Äre Réckstand vun technesche Scholden** an (Thema 4.5), sou datt se fair ëm prioritiséiert Kapazitéit konkurréieren.

## Referenzen a weiderféierend Lektür

- *Docs for Developers: An Engineer's Field Guide to Technical Writing*, vum Jared Bhatti, Zachariah Goldberg, Ted Kubaska a Sarah Moir (praktesch Dokumentatiounspraktike fir Engineering-Equipen).
- *A Philosophy of Software Design*, vum John Ousterhout (d'Bezéiung tëscht Dokumentatioun, Komplexitéit a Maintainabilitéit).
- *Team Topologies*, vum Matthew Skelton a Manuel Pais (organisatoresch Design-Implikatioune vu konzentréiertem versus verdeeltem Wëssen).
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (Dokumentatioun als eng vun de Fäegkeeten, déi mat der Liwwerleeschtung korreléieren).
