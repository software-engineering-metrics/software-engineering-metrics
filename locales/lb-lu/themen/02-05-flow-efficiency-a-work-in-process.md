# 2.5 Flow Efficiency a Work in Process

## Iwwerbléck a Motivatioun

**Flow Efficiency** ass de Verhältnis vun der aktiver Zäit zur Gesamtzäit fir eng Aarbecht: wann eng Ännerung zéng Stonnen aktiv codéiert, iwwerpréift a getest gëtt, awer iwwer hire ganze Wee insgesamt nonzeg Stonne mëssegang a Schlaange läit, ass d'Flow Efficiency 10%. Déi meescht Softwareliwwer-Pipelinen, éierlech gemooss, landen iergendwou tëscht 10% an 25% Flow Efficiency, wat Leit iwwerrascht, déi erwaarden, datt den Opwand dominéiert. Déi dominant Käschte an de meeschte Liwwersystemer ass net, wéi laang d'Aarbecht dauert, et ze maachen, et ass, wéi laang d'Aarbecht waart, ier se ugefaange gëtt.

**[Work in Process](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) ass d'Zuel vun den Items, un deenen zu all Moment aktiv geschafft gëtt, iwwer eng Equipe oder e System, déiselwecht Quantitéit, déi Thema 2.4 "Flow Load" nennt. D'kontraintuitiv Erkenntnis hannert dësem Thema, ënnerstëtzt duerch Joerzéngte vu Fuerschung am Operatiounsmanagement a fir d'Softwareliwwerung duerch Kanban a Warteschlaangentheorie formaliséiert, ass, datt d'Limitéiere vum WIP den Duerchsaz tendenziell *erhéicht*, net reduzéiert, well manner Aarbecht, déi zur selwechter Zäit am Gaang ass, manner Kontextwiessel, méi kuerz Schlaangen a méi séier Ofschloss pro Item bedeit, och wann et sech esou ugefillt, wéi wann manner Aarbecht gläichzäiteg ze maachen manner Output insgesamt géif produzéieren.

Fir grouss Equipë stellt d'Verständnes vun der Flow Efficiency bal all Liwwerproblem vun "d'Leit mussen méi séier schaffen" op "d'Aarbecht muss manner waarden" ëm. Dës Ëmstellung ass wichteg, well déi éischt Formuléierung Drock op Eenzel invitéiert, genee d'Fall, vir dee Thema 2.6 warnt, während déi zweet eng Ënnersichung vun der Schlaangestruktur, der Review-Kapazitéit a wéi vill Aarbecht zeitgläich ugefaangen gëtt invitéiert, wou déi reell, nohalteg Verbesserung normalerweis läit. Entreprisen, déi vill zeitgläich Initiativen iwwer gedeelt Equipë jongléieren, si besonnesch ufälleg fir héijen WIP an niddreg Flow Efficiency, well nei Aarbecht unzefänken sech ëmmer wéi Fortschrëtt unfillt, och wann se roueg alles, wat schonn am Gaang ass, verlangsamt.

## Grondprinzipien

- **Waardezäit, net aktiv Opwand, dominéiert déi meescht Liwwer-Pipelinen.** Flow Efficiency ënner 25% ass typesch, kee Zeeche vun enger futtisser Equipe.
- **D'Limitéiere vum Work in Process tendéiert den Duerchsaz ze erhéijen,** net ze reduzéieren, andeems et Kontextwiessel reduzéiert a Schlaangen verkierzt.
- **Nei Aarbecht unzefänken fillt sech wéi Fortschrëtt un; Aarbecht ofzeschléissen ass dat, wat tatsächlech Wäert liwwert.** Dat ass net dat selwecht, an Organisatioune verwiesselen et routinemässeg.
- **Héijen WIP ass dacks onsichtbar, bis en gemooss gëtt.** Eng Equipe ka vill méi zeitgläich Aarbecht jongléieren, wéi iergendeen individuell realiséiert.
- **Dëst ass eng Moossnam um Systemniveau, keng individuell.** WIP-Limiten unzewenden, fir Eenzel ze bestrofen, verfehlt de ganze Punkt vun der Technik.

## Recommandatiounen

### Flow Efficiency moossen, ier Dir unhëlt, den Opwand wier de Flaschenhals

Berechent de Verhältnis vun der aktiver Zäit zur gesamter verstrachener Zäit fir eng representativ Stichprouf vu rezenten Ännerungen, mat de Cycle-Time-Stadiendonnéeë vum Thema 2.6. Déi meescht Equipë, déi dat fir déi éischte Kéier moossen, si vun der Niddregkeet vun der Zuel iwwerrascht, an dës Iwwerraschung ass selwer wäertvoll: se leet d'Opmierksamkeet vun "méi haart schaffen" a Richtung "d'Waarden reduzéieren", wat bal ëmmer den ertragräichere Hiewel ass.

### E explizit Work-in-Process-Limit setzen a siichtbar duerchsetzen

Deckelt d'Zuel vun den Items, déi eng Equipe oder eng Persoun zur selwechter Zäit aktiv am Gaang kann hunn, siichtbar op engem gedeelte Board (e physesche oder digitale Kanban-Board ass déi klassesch Ëmsetzung). Wann d'Limit erreecht ass, ass dem Team seng nächst Aktioun, ze hëllefen, eppes ofzeschléissen, dat schonn am Gaang ass, net eppes Neits unzefänken. Dës eenzeg Praxis, aus der schlanker Fabrikatioun ausgeléint a am Kanban formaliséiert, ass eng vun de konsequent effektivsten Flow-Verbesserungen, déi enger Softwareequipe zur Verfügung stinn, a kascht bal näischt, fir ëmgesat ze ginn.

### E WIP-Limit als Systembeschränkung behandelen, net als individuelle Quota

E WIP-Limit reegelt, wéi vill Aarbecht dat *System* (eng Equipe, eng gedeelt Review-Schlaang, eng gedeelt Ëmfeld) zur selwechter Zäit am Gaang huet, net wéi vill all eenzel Persoun beréieren däerf. D'Limit als individuelle Leeschtungsquota unzewenden, "Dir däerft nëmmen zwee Tickets op hunn", verfehlt d'Technik an riskéiert genee d'Aart vun individuellem Manipuléieren, virun där dëst Buch duerchgängeg warnt. D'Limit existéiert, fir de Flow duerch de ganze System ze schützen, a seng Duerchsetzung soll eng Equipenorm sinn, keng perséinlech Limit.

### Ënnersichen, firwat Aarbecht idel läit, net nëmmen wéi laang

Wann d'Flow-Efficiency-Analys laang Waardezäite verréit, freet spezifesch, firwat: waart d'Aarbecht, well e Reviewer net verfügbar ass, well eng gedeelt Testëmfeld gebucht ass, well eng Ofhängegkeet vun enger anerer Equipe nach net ugekomm ass. All dovun huet eng aner Léisung. Eng generesch "Waardezäit reduzéieren"-Direktiv ouni dës spezifesch Ënnersichung produzéiert tendenziell generesch, ineffektiv Reaktiounen.

### Oppasse, datt de WIP no enger initialer Verbesserung erëm klëmmt

Equipë, déi erfollegräich e WIP-Limit adoptéieren, gesinn et dacks mat der Zäit eroderéieren, wann den Drock, nei Initiativen unzefänken, zeréckkënnt, "just dës Kéier, mir mussen och dës dréngend Saach ufänken". Behandelt all WIP-Limit-Ausnam als bewosst, siichtbar Entscheedung mat engem genannte Grond, net als roueg, routinemässeg Ëmgoen, sou datt d'Disziplin vum Limit net roueg op säi ursprénglechen Zoustand zerfällt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Kee WIP-Limit | Fillt sech flexibel un; keng Reibung beim Ufänke vu neier Aarbecht | Kontextwiessel a Schlaange verlangsamen roueg alles |
| WIP-Limit um Equipeniveau | Verbessert Duerchsaz a Flow Efficiency moossbar | Brauch Disziplin, fir duerchgesat ze ginn, besonnesch ënner Deadline-Drock |
| WIP-Quota um individuellen Niveau | Einfach ze formuléieren | Verfehlt d'Technik; riskéiert individuellt Manipuléieren |
| Strikt, onbeugsam WIP-Limit | Maximale Flow-Efficiency-Virdeel | Kann a wierklech dréngenden, aussergewéinleche Situatioune steif wierken |

D'zentral Spannung ass **Flexibilitéit versus Flow**. Nei Aarbecht unzefänken, wann et dréngend schéngt, fillt sech reaktiounsfäeg un, mä d'Fuerschung zu Flow Efficiency a WIP weist konsequent, datt dës Flexibilitéit op Käschte vum séiere Ofschloss vun allem geet, well méi zeitgläich Aarbecht méi laang Schlaangen a méi Kontextwiessel fir alles bedeit, wat schonn am Gaang ass. Léist d'Spannung, andeems Dir e Limit um Equipeniveau als Standard adoptéiert, mat engem bewosst, siichtbar a rare Ausnamprozess fir echt Noutfäll, amplaz entweder enger steife Regel ouni Ausnamen oder engem onbegrenzte, flexible Fräi-fir-All.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wat ass eis tatsächlech Flow Efficiency, gemooss aus reellen Cycle-Time-Donnéeën, an iwwerrascht dës Zuel eis?** Déi meescht Equipë hunn dat ni berechent an huelen un, et wier vill méi héich, wéi et sech erausstellt. Zitt eng Stichprouf vu rezenten Ännerungen a berechent de Verhältnis éierlech, ier Dir iergendeppes anescht an dësem Thema diskutéiert.

2. **Wéi vill Work in Process hu mir de Moment tatsächlech, iwwer dat ganzt Team, an huet iergendeen dës Zuel gewosst, ier mir gezielt hunn?** Héijen WIP ass dacks onsichtbar, bis en explizit gemooss gëtt, well all Eenzelen nëmmen säi eegene Schnëtt dovun gesäit. Zielt alles, wat aktuell am Gaang ass, och Aarbecht, un där haut keen aktiv beréiert.

3. **Wa mir e WIP-Limit adoptéiere géifen, wat misst sech ännere, wéi mir op eng nei, dréngend Ufro reagéieren?** Dës Fro bréngt déi reell organisatoresch Gewunnecht un d'Liicht, nei Aarbecht reflexaktiv unzefänken, déi e WIP-Limit solle ënnerbriechen, a si ass et wäert, virun, net nom, dem Versuch diskutéiert ze ginn, e Limit duerchzesetzen.

4. **Wann Aarbecht an eiser Pipeline idel läit, wat ass de spezifesche Grond, an ass et all Kéier dee selwechte?** E generescht Gefill, datt "d'Saachen ronderëm waarden", ass manner nëtzlech wéi eng spezifesch, widderhuelend Ursaach: e net verfügbare Reviewer, eng gebuchte gedeelt Ëmfeld, eng equipeiwwergräifend Ofhängegkeet. Nennt dat tatsächlecht Muster aus reellen, rezente Beispiller.

5. **Hu mir jee e WIP-Limit adoptéiert an et dann roueg duerch Ausnamen eroderéiere gesinn?** Dat ass extrem heefeg a verdéngt et, éierlech diskutéiert ze ginn: wéi en Drock huet déi éischt Ausnam verursaacht, an sinn d'Ausnamen zur nei Normalitéit ginn, ouni datt een dat explizit entscheet huet?

6. **Misst e WIP-Limit an eisem Kontext um individuellen Niveau, um Equipeniveau oder um Niveau vun enger gedeelter Ressource (wéi enger Review-Schlaang oder Testëmfeld) ugewannt ginn?** Verschidde Flaschenhäls verlaangen Limiten op verschiddenen Niveauen, an e Limit um falsche Niveau unzewenden, individuell Quotaen amplaz engem Cap op eng gedeelt Schlaang, kann déi ganz Technik verfehlen.

## Sekteure-Perspektiv

**Startup.** Mat wéinege Leit ass WIP dacks natierlech niddreg, einfach well net genuch Ingenieure do sinn, fir vill Aarbecht zeitgläich unzefänken. D'Risiko ass d'Géigendeel: e Grënner oder Lead Engineer, deen perséinlech vill méi zeitgläich Initiativen jongléiert, wéi hie realiséiert, wat et wäert ass, och ouni formell Kanban-Tooling ze moossen.

**Kleng Entreprise.** E einfache siichtbare Board, physesch oder en einfacht digitaalt Tool, mat enger expliziter Kolonnelimit geet duer, fir de gréissten Deel vum Virdeel ze kréien, ouni a raffinéiert Flow-Metrik-Tooling ze investéieren. Fänkt mat engem generéisen Limit un a verengt en graduell, wéi d'Equipe sech un d'Disziplin gewinnt.

**Grouss Entreprise.** Héijen WIP ass hei besonnesch heefeg a besonnesch deier, well vill zeitgläich strategesch Initiativen ëm déiselwecht gedeelt Engineering-Kapazitéit konkurréieren, an eng nei unzefänken gesäit ëmmer no Fortschrëtt aus fir déi, déi se gesponsert huet. Maacht WIP um Portfolio-Niveau siichtbar, net nëmmen um Equipeniveau, sou datt d'Direktioun d'Käschte vum Ufänken vun nach enger Initiativ gesinn kann, ier déi aktuell fäerdeg sinn.

**Ëffentlech Verwaltung.** Méijäreg Programmer akkumuléiere dacks enormen impliziten WIP iwwer vill Aarbechtsstréim, all individuell berechtegt, ouni organisatiounswäit Siichtbarkeet vun der Gesamtzuel. Portfolio-Niveau-WIP-Siichtbarkeet anzeféieren, och informell, ass dacks dat eenzegt iwwerzeegendst Argument fir d'Sequenzéierung vun der Aarbecht amplaz alles parallel lafen ze loossen, well d'Flow-Efficiency-Käschte vun héijem WIP sech siichtbar verstäerken, soubal se gemooss ginn.

## Beispiller

**Grouss Entreprise.** D'Plattformequipe vun enger Finanzdéngschtleeschtungsfirma huet uechtzéng zeitgläich Initiativen mat nëmmen zwielef Ingenieure jongléiert, e WIP-zu-Kapazitéits-Verhältnis, dat keen tatsächlech berechent hat, bis en neien Engineering-Direkter direkt dernoo gefrot huet. D'Flow Efficiency iwwer d'Aarbecht vun der Equipe huet ënner 12% gemooss. D'Equipe huet e explizit WIP-Limit vun enger aktiver Initiativ pro zwee Ingenieuren adoptéiert, a bewosst e puer Initiativen mat méi nidderger Prioritéit pauséiert, amplaz d'Kapazitéit weider dënn ze verdeelen. Den Duerchsaz, gemooss als Initiativen, déi pro Quartal wierklech ofgeschloss goufen, huet sech bannent zwee Quartaler méi wéi verduebelt, och wann d'Equipe zu all gegebene Moment siichtbar "manner gemaach" huet.

**Ëffentlech Verwaltung.** Dem Programm fir digital Transformatioun vun enger nationaler Infrastrukturagence haten iwwer véierzeg zeitgläich Aarbechtsstréim iwwer säi Portfolio akkumuléiert, jidderee mat engem eegene Sponsor an enger eegener Justifikatioun, ouni eng eenzeg Siicht op de gesamte Work in Process. Eng Flow-Efficiency-Review um Programmniveau huet festgestallt, datt de mediane Aarbechtsstroum manner wéi 15% vu senger verstrachener Zäit an aktiver Entwécklung verbruecht huet, de Rescht waarde op gedeelte Ressourcen: eng kleng zentral Architektur-Review-Equipe, eng gedeelt Testëmfeld an agenturiwwergräifend Guttheeschung. De Programm huet explizit Portfolio-Niveau-WIP-Limiten agefouert, Aarbechtsstréim sequenzéiert, amplaz all véierzeg parallel lafen ze loossen, an dem Agence seng eege Verfollegung huet moossbar méi séier Ofschloss fir déi Aarbechtsstréim gewisen, déi aktiv bliwwen, och wann d'Gesamtzuel, déi zur selwechter Zäit gelaf ass, staark gefall ass.

## Businesscase: Motivatiounen, ROI an TCO

De Retour dovun, Flow Efficiency an WIP bewosst ze managen, ass kontraintuitiv, mä gutt dokumentéiert: den Duerchsaz tendéiert ze klammen, net ze fale, wann eng Organisatioun manner zur selwechter Zäit mécht, well manner Kontextwiessel a méi kuerz Schlaange bedeiten, datt all eenzel Aarbecht méi séier fäerdeg gëtt. D'Finanzdéngschtleeschtungs-Beispill hei driwwer, verduebelte Duerchsaz duerch bewosst reduzéiert zeitgläich Aarbecht, ass e heefegt Muster, soubal Organisatioune Flow Efficiency tatsächlech moossen an dorop handelen, amplaz unzehuelen, méi parallel Aarbecht bedeit ëmmer méi Fortschrëtt.

D'Gesamtbesëtzkäschte (TCO) vun dëser Disziplin si meeschtens organisatoresch, net technesch: e siichtbare Board, e ofgemaachte WIP-Limit an d'Disziplin, Nee ze soen, nei Aarbecht unzefänken, wann d'Limit erreecht ass. Dës Disziplin ass méi schwéier ze erhalen wéi ze adoptéieren, dofir ass d'Recommandatioun "oppassen, datt de WIP erëm klëmmt" hei driwwer esou wichteg wéi d'initial Adoptioun selwer.

## Anti-Musteren a Falen

- **Unhuelen, aktiven Opwand dominéiert d'Liwwerzäit, ouni Flow Efficiency ze moossen:** normalerweis falsch, an et leet d'Verbesserungsopwand op de falsche Hiewel.
- **E WIP-Limit als individuelle Quota amplaz als Systembeschränkung unzewenden:** verfehlt d'Technik a riskéiert individuellt Manipuléieren.
- **Nei Aarbecht reflexaktiv unzefänken, well et sech wéi Fortschrëtt unfillt:** déi Kärgewunnecht, déi Flow Efficiency a WIP-Limiten sollen ënnerbriechen.
- **WIP-Limit-Ausname routinemässeg an onsichtbar ginn loossen:** eroderéiert d'Disziplin zeréck op hire ursprénglechen Zoustand, ouni datt een dat absichtlech entscheet.
- **WIP nëmmen um Equipeniveau moossen, a Portfolio-Niveau-Iwwerlaaschtung verpassen:** heefeg a grousse Organisatiounen, déi vill zeitgläich strategesch Initiativen lafen.
- **Eng niddreg Flow-Efficiency-Zuel als Zeeche vun enger schlechter Equipe behandelen:** si ass typesch fir déi meescht Liwwer-Pipelinen a ass en Ausgangspunkt fir Ënnersichung, kee Uerteel.

## Reifegradmodell

- **Niveau 1, Ufank:** Work in Process gëtt net verfollegt; Equipë fänken nei Aarbecht reflexaktiv un, ouni Siichtbarkeet vun der gesamter zeitgläicher Laascht.
- **Niveau 2, Entwécklung:** E puer Equipë benotzen en informelle Board, mä WIP-Limiten ginn net konsequent duerchgesat, a Flow Efficiency gëtt ni berechent.
- **Niveau 3, Standardiséierung:** Equipë hunn explizit, siichtbar WIP-Limiten um Systemniveau, a Flow Efficiency gëtt periodesch aus reellen Cycle-Time-Donnéeë gemooss.
- **Niveau 4, Management:** WIP-Limit-Ausname ginn als bewosst, siichtbar Entscheedunge verfollegt; Flow Efficiency gëtt op Erosioun iwwer d'Zäit iwwerwaacht an ënnersicht, wann se fält.
- **Niveau 5, Orchestratioun:** WIP ass um Portfolio-Niveau siichtbar a gemanagt, net nëmmen um Equipeniveau, an d'Organisatioun kann op spezifesch Duerchsazverbesserunge weisen, déi aus bewosst reduzéierter zeitgläicher Aarbecht resultéiert hunn.

## Iddie fir d'Diskussioun

1. Wat ass eis tatsächlech Flow Efficiency, éierlech aus reellen Donnéeën berechent?
2. Wéi vill Work in Process hu mir de Moment, deen keen virun dëser Diskussioun gezielt hat?
3. Zu wat misste mir Nee soen, fir e richtegt WIP-Limit duerchzesetzen?
4. Wat ass dee heefegste Grond, firwat Aarbecht an eiser Pipeline idel läit?
5. Wou an eiser Organisatioun ass de Portfolio-Niveau-WIP onsichtbar a wahrscheinlech ze héich?

## Wichtegst Erkenntnisser

- **Flow Efficiency**, de Verhältnis vun der aktiver Zäit zur Gesamtzäit, ass an echte Liwwer-Pipelinen typesch ënner 25%; Waardezäit, net Opwand, dominéiert.
- **D'Limitéiere vum Work in Process tendéiert den Duerchsaz ze erhéijen**, net ze reduzéieren, andeems et Kontextwiessel reduzéiert a Schlaangen verkierzt.
- Wennt e **WIP-Limit als Systembeschränkung** un, ni als individuelle Quota.
- Ënnersicht de **spezifesche Grond**, firwat Aarbecht idel läit, amplaz eng generesch "Waardezäit reduzéieren"-Direktiv ze erlooss.
- Oppasse, datt WIP-Limiten **duerch routinemässeg Ausname eroderéieren**; behandelt all Ausnam als bewosst, siichtbar Entscheedung.
- Thema 2.4 nennt dës Quantitéit **Flow Load**, an Thema 2.7 formaliséiert d'Bezéiung als Little säi Gesetz: Work in Process gläicht Arrivée-Taux mol Cycle Time, fir all stabille Schlaang.

## Referenzen a weiderféierend Lektür

- *The Principles of Product Development Flow*, vum Donald G. Reinertsen (Warteschlaangentheorie, Batchgréisst a WIP-Limiten an der Produktentwécklung).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, vum David J. Anderson (de Grondlagetext iwwer WIP-Limiten a Flow fir Softwareequipen).
- *Actionable Agile Metrics for Predictability*, vum Daniel S. Vacanti (Flow-Efficiency-Moossung a flowbaséiert Prognosen).
- *The Goal*, vum Eliyahu M. Goldratt (Theory of Constraints an déi kontraintuitiv Bezéiung tëscht lokaler Beschäftegung a Systemduerchsaz).
