# 6.2 Incident-Metriken: Detektioun, Äntwert an Erhuelung

## Iwwerbléck a Motivatioun

Dëst Thema moosst, wat geschitt, wann den Error Budget aus dem Thema 6.1 duerch e tatsächleche Versoen ausgi gëtt: en **Incident**, en ongeplangten Evenement, dee e Service degradéiert oder ënnerbrécht. Véier Metriken bilden de Standardwortschatz, fir ze moossen, wéi gutt eng Organisatioun domat ëmgeet: **Mean Time to Detect (MTTD)**, wéi laang et dauert, bis d'Organisatioun bemierkt, datt eppes falsch ass; **Mean Time to Acknowledge (MTTA)**, wéi laang et dauert, bis een d'Verantwortung fir d'Äntwert iwwerhëlt; **Mean Time to Resolve** oder **Recover (MTTR)**, wéi laang et dauert, bis de Service restauréiert ass, dat selwecht Konzept, dat Thema 2.10 speziell fir deploymentbedéngte Versoe behandelt huet, elo generaliséiert op all Incident, onofhängeg vun der Ursaach; an **Incident-Frequenz**, einfach, wéi dacks Incidenter iwwerhaapt optrieden.

Dem Thema säi zentralt Beuerteegungsthema, am Echo vum Thema 2.10 senger Behandlung vun der Change-Failure-Rate, ass, datt dës Zuelen nëmmen esou vertrauenswierdeg sinn, wéi d'organisatoresch Kultur ronderëm déi éierlech Berichterstattung a Klassifikatioun vun Incidenter. Eng Equipe, déi Schold fir en Incident fäerchtet, huet all Usporn, ënner-ze-mellen, d'Unerkennung ze verspéiden, fir net "op der Auer" ze sinn, oder e schwéiere Fall als kleng ze klasséieren, fir hir eege Metriken ze schützen. **[Blameless](https://en.wikipedia.org/wiki/Just_culture) Postmortem**-Praxis, bei Organisatioune wéi Etsy pionéiert a an der SRE-Literatur vu Google formaliséiert, existéiert spezifesch, fir dësen Usporn ewechzehuelen, an dëst Thema behandelt se als Viraussetzung fir vertrauenswierdeg Incident-Donnéeën, net als fakultativ kulturell Schéinheet uewen op de Metriken.

Fir grouss Equipë verroden Incident-Metriken, ob d'Detektioun an Äntwertfäegkeet vun enger Organisatioun, dem Thema 2.10 säi Rollback-Tooling ënnert anerem Investitiounen, tatsächlech ënner reellen, variéierte Bedingunge funktionéiert, net nëmmen am spezifesche deploymentbedéngte Versoe-Szenario, deen dat Thema behandelt huet. Entreprisen a Regierungsorganisatiounen, déi kritesch Infrastruktur bedreiwen, hänke vun dëse Metriken of, souwuel intern, fir wierkleche operationelle Verbesserung ze dreiwen, wéi och extern, fir Clienten, Regulateuren oder der Ëffentlechkeet ze weisen, datt Incidenter kompetent gehandhabt ginn a sech iwwer d'Zäit verbesseren.

## Grondprinzipien

- **Blameless-Kultur ass eng Viraussetzung fir vertrauenswierdeg Incident-Donnéeën,** keng fakultativ Ergänzung; Angscht viru Schold korrumpéiert Berichterstattung, Unerkennungsgeschwindegkeet a Schwéierwäert-Klassifikatioun gläichermoossen.
- **Detektioun, Unerkennung a Léisung si verschidde Phasen mat verschiddene Reparaturen.** Eng lues Gesamterhuelungszäit ka ganz ënnerschiddlech zougrondeliggend Problemer verstoppen, jee nodeems, wéi eng Phas tatsächlech lues ass.
- **Incident-Frequenz an MTTR sinn e gepaart Signal,** ähnlech wéi dem DORA seng Change-Failure-Rate a Recovery-Zäit (Thema 2.10): kee vun hinne seet eleng déi ganz Geschicht.
- **Schwéierwäert-Klassifikatioun brauch déiselwecht Rigueur wéi d'Klassifikatioun vun entkomm Defekter** (Thema 5.1): konsequent, dokumentéiert Kriterien, keng Ad-hoc-Uerteeler.
- **De Wäert vun engem Postmortem läit am systemesche Léieren, net doran, eng Zuel ze produzéieren.** D'Metrik ass e Niewenprodukt vu gudder Praxis, net hiert Zil.

## Recommandatiounen

### D'Incident-Äntwertzäit a seng ënnerschiddlech Phasen zerleeën

Moosst a mellt d'Detektiounszäit (vum tatsächlechen Ufank vum Versoen bis iergendeen et bemierkt), d'Unerkennungszäit (vun der Notifikatioun bis iergendeen d'Verantwortung iwwerhëlt) an d'Léisungszäit (vun der Verantwortung bis zur wierklecher Erhuelung) getrennt, amplaz nëmmen eng eenzeg, gemëscht Gesamtzuel. All Phas weist op eng aner Reparatur: lues Detektioun weist op eng Lück bei der Iwwerwaachung an den Alerten, lues Unerkennung weist op e Problem mam On-Call-Prozess oder der Eskalatioun, a lues Léisung weist op eng Lück bei Tooling, Runbooks oder diagnostescher Fäegkeet (Thema 2.10 deckt dat speziell fir deploymentbedéngt Versoe of).

### E wierklech blameless Postmortem-Prozess opbauen a schützen

E **Blameless Postmortem** ënnersicht, wat geschitt ass a firwat de System et erlaabt huet, ze geschéien, a vermeit explizit, engem Eenzelen Schold fir e Feeler zouzeschreiwen, deen all vernünfteg Persoun ënner deene selwechte Ëmstänn, mat deene selwechten Informatiounen, plausibel hätt maache kënnen. Schützt dës Disziplin aktiv: Leadership, dat net-bestrofend Reaktioune op Incidenter virliewt, eng explizit, schrëftlech Politik an eng Gewunnecht, ze froen "wat un eisem System huet dëst erlaabt" amplaz "wien huet dat gemaach", sinn all noutwendeg, lafend Investitiounen, keng eemoleg Politikausso.

### Schwéierwäert mat konsequenten, dokumentéierten, auditéierte Kriterien klasséieren

Wennt déiselwecht Disziplin, déi Thema 5.1 fir entkomm Defekter recommandéiert, op d'Incident-Schwéierwäert-Klassifikatioun un: eng fix, dokumentéiert Skala, baséiert op tatsächlechem Client- oder Geschäftsimpakt, konsequent iwwer Equipë ugewannt, periodesch op Dréft auditéiert. Inkonsequent Klassifikatioun, e puer Equipë generéis, e puer streng, mécht organisatiounswäit Incident-Donnéeë sou onzouverlässeg fir de Verglach, wéi inkonsequent klasséiert Defektdonnéeë et wieren.

### Incident-Frequenz an MTTR zesummen verfollegen, ni isoléiert

E verbesserte MTTR niewent enger klammender Incident-Frequenz kéint op eng Equipe hiweisen, déi besser am Feierléschen gëtt, während sech d'Zouverlässegkeet vum zougrondeliggenden System tatsächlech verschlechtert; eng falend Incident-Frequenz niewent engem sech verschlechterenden MTTR kéint op méi seltene, awer méi schwéier, méi schwéier diagnostizéierbar Versoe hiweisen, déi heefeg kleng ersetzen. Iwwerpréift allen zwee zesummen, genee spigelt d'Geschwindegkeet-a-Stabilitéit-Paarungsdisziplin vun de DORA-Metriken vum Deel 2, fir e éierlecht, kombinéiert Bild ze kréien.

### Systemesch Aktiounspunkte aus Postmortems extrahéieren a verfollegen, net nëmmen Metriken

De reelle Wäert vum Postmortem-Prozess sinn déi spezifesch, systemesch Aktiounspunkten, déi en produzéiert: en feelenden Alert dobäigesat, e verbesserte Runbook, en eenzege Feelerpunkt ewechgeholl. Verfollegt dës Aktiounspunkte bis zur Ofschlossung mat där selwechter Disziplin wéi de Réckstand vun technesche Scholden aus dem Thema 4.5, well e Postmortem, dee Erkenntnis, awer keng Nofolg produzéiert, dat organisatorescht Léieren verschwent, dat de Prozess erfaasse soll.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Gemëscht, eenzeg Incident-Äntwertzäit-Metrik | Einfach ze mellen | Verstoppt, wéi eng spezifesch Phas, Detektioun, Unerkennung, Léisung, dat tatsächlecht Problem ass |
| Phasenzerluegt Incident-Metriken | Diagnostesch, weist direkt op déi richteg Reparatur | Brauch méi suergfälteg Instrumentéierung vun all Phaseniwwergang |
| Schold-orientéiert Incident-Review | Fillt sech verantwortlech un, befriddegt de Wonsch, Verantwortung zouzeweisen | Korrumpéiert zukünfteg Berichtséierlechkeet a repariert selten déi tatsächlech systemesch Ursaach |
| Blameless-Postmortem-Praxis | Produzéiert éierlech Donnéeën a wierklech systemesch Reparaturen | Brauch nohalteg kulturell Investitioun a Leadership-Disziplin, fir erhale ze bleiwen |

D'zentral Spannung ass **de Reiz vun der individueller Verantwortung versus dem praktesche Bedarf un éierlecher Berichterstattung**. Engem Eenzelen no engem Incident Schold zouzeweisen kann sech zefridden stellen an no entschloss Leadership ausgesinn, korrumpéiert awer zouverlässeg d'Donnéeë vun all zukünftegem Incident, well Leit ënner-mellen, d'Unerkennung verspéiden oder de Schwéierwäert falsch klasséieren, soubal se perséinlech Konsequenz fäerten. Léist d'Spannung bewosst a konsequent zugonschte vu Blameless-Praxis, mat dem Verständnis, datt wierklech Verantwortung dovun kënnt, de System ze reparéieren, deen e Versoen erlaabt huet, net dovun, de Persoun ze bestrofen, déi zoufälleg do war, wéi et geschitt ass.

## Froen fir mat Ärem Team ze diskutéieren

1. **Zerleeë mir d'Incident-Äntwertzäit a Detektiouns-, Unerkennungs- a Léisungsphasen, oder verfollege mir nëmmen eng eenzeg gemëscht Zuel?** Wann nëmmen eng gemëscht Zuel existéiert, wielt e rezente bedeitenden Incident a probéiert, d'Phasenopdeelung retrospektiv ze rekonstruéieren, fir ze gesinn, wat se verroden hätt.

2. **Géif eist Team wierklech gleewen, datt eise Postmortem-Prozess blameless ass, oder formt Angscht viru Konsequenz nach ëmmer, wéi Incidenter gemellt an diskutéiert ginn?** Freet dat direkt an éierlech; eng genannt Blameless-Politik, déi net tatsächlech geliewt gëtt, produzéiert keng vertrauenswierdeg Donnéeën.

3. **Géifen zwou verschidden Equipë de Schwéierwäert vum selwechten Incident op déiselwecht Aart klasséieren?** Wielt e reellen, zweideege vergaangenen Incident a looss Vertrieder vu verschiddenen Equipë en onofhängeg klasséieren, an vergläicht dann d'Resultater.

4. **Iwwerpréife mir Incident-Frequenz an MTTR zesummen, oder kritt een méi Opmierksamkeet wéi deen aneren?** Kontrolléiert Är tatsächlech Reporting-Praxis a Reviewen op dës Paarung, wat déiselwecht Disziplin spigelt, déi Thema 2.10 fir d'DORA-Stabilitéitsmetriken recommandéiert.

5. **Wéi e Prozentsaz vun eisen Postmortem-Aktiounspunkte vun de leschte sechs Méint si tatsächlech ofgeschloss?** Wann Dir dat aktuell net verfollegt, ass dës Lück et wäert, benannt ze ginn; e Postmortem-Prozess mat enger niddreger Aktiounspunkt-Ofschlossquote produzéiert Erkenntnis ouni Nofolg.

6. **Huet Angscht viru Schold jee een dozou gefouert, e Reporting oder d'Unerkennung vun engem Incident ze verspéiden?** Dat ass eng onbequem, awer wichteg Fro; eng éierlech Äntwert "jo, an dat ass geschitt" ass vill méi wäertvoll fir d'Gesondheet vun Ärem Incident-Prozess wéi e reflexivt "nee".

## Sekteure-Perspektiv

**Startup.** Incident-Äntwert ass bei engem klenge Team dacks aus Noutwendegkeet informell, a formell Phasenzerleeung ass anfangs vläicht onnéideg. D'Gewunnecht, déi et wäert ass, fréi unzehuelen, sinn Blameless-Diskussiounsnormen vum alleréischten Incident un, well kulturell Gewunnechten, déi fréi gesat ginn, vill méi einfach ze erhalen sinn wéi nozerüsten, soubal e schold-ufällegt Muster sech etabléiert huet.

**Kleng Entreprise.** E einfacht, gedeelt Incident-Log, och informell, mat enger Basis-Schwéierwäert-Klassifikatioun an enger kuerzer Blameless-Retrospektiv fir alles Bedeitend, erfaasst de gréissten Deel vum Wäert vun dësem Thema, ouni raffinéiert Tooling oder eng dedizéiert Incident-Management-Plattform ze brauchen.

**Grouss Entreprise.** Konsequent Schwéierwäert-Klassifikatioun a wierklech, nohalteg Blameless-Kultur sinn allen zwee méi schwéier op Skala z'erhalen, an allen zwee si wesentlech fir vertrauenswierdeg, vergläichbar Incident-Donnéeë iwwer Dosende vun Equipë. Investéiert an dokumentéiert Klassifikatiounskriterien, periodesch Audits an aktiv Leadership-Virliewe vu Blameless-Äntwert, well kulturell Dréft Richtung Schold sech tendéiert, graduell anzeschleechen, ouni bewosst, lafend Géigendrock.

**Ëffentlech Verwaltung.** Incidenter, déi ëffentlech Servicer oder kritesch Infrastruktur betreffen, stoen dacks vir externer Kontroll, medialer Opmierksamkeet oder formeller Ënnersichung, wat staarken Drock Richtung Schold-Sichen schaaft, deen intern Blameless-Praxis direkt ënnergruewe kann, wann en net aktiv gemanagt gëtt. Haalt eng kloer intern Blameless-Disziplin fir wierklecht systemescht Léieren, getrennt vun all externem Verantwortungsprozess, dee sech no engem schwéieren Incident ufänke kéint, a kommunizéiert dës Ënnerscheedung kloer dem Personal.

## Beispiller

**Grouss Entreprise.** Dem Engineering-Kultur vun enger Bezuelfirma hat jorelaang informell Incidenter als eppes behandelt, dat een net séier unerkennt, fir net verantwortlech auszegesinn, wat zu konsequent schlechten Detektiouns- an Unerkennungszäite gefouert huet, déi d'Direktioun ufanks mat inadäquater Iwwerwaachungstooling erkläert huet. E kulturelle Wiessel Richtung wierklech blameless Postmortems, dorënner Leadership, dat ëffentlech a spezifesch séier, éierlech Incident-Unerkennung gelueft huet, amplaz nëmmen séier Léisung, huet bannent zwee Quartaler eng moossbar Verbesserung vun der Detektiouns- an Unerkennungszäit produzéiert, wat gewisen huet, datt de originale Flaschenhals kulturell, Angscht viru Schold, amplaz technesch, inadäquat Tooling, wéi ufanks ugeholl, gewiescht war.

**Ëffentlech Verwaltung.** D'Operatiounszentral vun enger ëffentlecher Transportagence hat historesch bal all Servicestéierung a hirem internen Incident-Log als "kleng" klasséiert, e Muster, dat en neie Sécherheetsdirekter verdächteg fonnt huet, wéinst persistente, informellen Reklamatioune vum Fieldpersonal iwwer ernsthaft widderkéierend Problemer. Eng Ënnersichung huet opgedeckt, datt d'"kleng"-Klassifikatioun e belaaschtenden formelle Reportingprozess vermidde huet, deen fir méi héich Schwéierwäert erfuerdert ass, wat en onbeabsichtegten Usporn zur Ënner-Klassifikatioun geschaaft huet. D'Agence huet hir formell Reportinguefuerderunge fir all Schwéierwäert vereinfacht an d'Personal explizit virum Schold fir éierlech Schwéierwäert-Berichterstattung geschützt, an déi spéider Incident-Donnéeë hunn eng méi genau, a wesentlech méi héich, Rate vu wierklech bedeitende Stéierungen gewisen, wat der Direktioun endlech en éierlecht Bild ginn huet, géint dat Infrastrukturinvestitioun prioritiséiert ka ginn.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vu wierklech blameless, gutt klasséierte, phasenzerluegten Incident-Metriken sinn éierlech Donnéeën, déi tatsächlech systemesch Verbesserung dreiwen, amplaz e berouegent, awer falscht Bild, dat duerch angschtgedriwwen Ënner-Berichterstattung oder Falschklassifikatioun produzéiert gëtt. D'Beispill vun der Bezuelfirma hei driwwer weist dat konkret: e kulturelle Fix, keng Tooling-Investitioun, huet geléist, wat d'Direktioun als technescht Detektiounsproblem falsch diagnostizéiert hat.

D'Gesamtbesëtzkäschte (TCO) sinn haaptsächlech kulturell a Prozessinvestitioun: nohalteg Leadership-Engagement fir Blameless-Praxis, dokumentéiert an auditéiert Schwéierwäert-Klassifikatiounskriterien an d'Disziplin, Postmortem-Aktiounspunkte bis zur Ofschlossung ze verfollegen. Dës Investitioun kascht manner wéi d'Alternativ, e Incident-Metrik-Programm, dat selbstbewosst falsch Donnéeë produzéiert, well Angscht all Input dorannen korrumpéiert huet.

## Anti-Musteren a Falen

- **Schold-orientéiert Incident-Review:** korrumpéiert Berichtséierlechkeet, Unerkennungsgeschwindegkeet a Schwéierwäert-Klassifikatioun fir all zukünftegen Incident.
- **Nëmmen eng gemëscht Äntwertzäit-Zuel verfollegen:** verstoppt, wéi eng spezifesch Phas, Detektioun, Unerkennung, Léisung, tatsächlech de Problem ass.
- **Inkonsequent Schwéierwäert-Klassifikatioun iwwer Equipë:** mécht organisatiounswäit Incident-Donnéeë onzouverlässeg fir de Verglach.
- **Incident-Frequenz an MTTR isoléiert iwwerpréiwen:** verpasst dat kombinéiert, éierlecht Bild, dat dat gepaart Signal liwwert.
- **E Postmortem-Prozess, dee Erkenntnis, awer keng ofgeschloss Aktiounspunkte produzéiert:** verschwent dat organisatorescht Léieren, dat de Prozess erfaasse soll.
- **Eng genannt Blameless-Politik, déi vum Leadership net tatsächlech geliewt gëtt:** produzéiert déiselwecht angschtgedriwwen Donnéekorruptioun wéi eng oppen Schold-orientéiert Kultur.

## Reifegradmodell

- **Niveau 1, Ufank:** Incident-Äntwert ass informell, Reporting ass inkonsequent, a eng schold-ufälleg Kultur decouragéiert aktiv éierlech Berichterstattung.
- **Niveau 2, Entwécklung:** E bëssen Incident-Verfollegung existéiert, awer d'Schwéierwäert-Klassifikatioun ass inkonsequent a Blameless-Praxis gëtt genannt, awer net konsequent geliewt.
- **Niveau 3, Standardiséierung:** Phasenzerluegt Incident-Metriken mat konsequenter, dokumentéierter Schwéierwäert-Klassifikatioun ginn organisatiounswäit verfollegt, mat wierklech blameless Postmortem-Praxis.
- **Niveau 4, Management:** Incident-Frequenz an MTTR ginn zesummen iwwerpréift, Postmortem-Aktiounspunkte ginn bis zur Ofschlossung verfollegt, an d'Klassifikatioun gëtt periodesch op Konsistenz auditéiert.
- **Niveau 5, Orchestratioun:** D'Organisatioun huet en demonstréierten, nohaltege Erfollegsrekord, dass Blameless-Praxis éierlech Donnéeën a wierklech systemesch Reparaturen produzéiert, an Incident-Metriken informéieren direkt a zouverlässeg Zouverlässegkeetsinvestitiounsentscheedungen.

## Iddie fir d'Diskussioun

1. Géif eise Postmortem-Prozess en éierleche Test bestoen, ob e wierklech blameless ass?
2. Wat ass d'Phasenopdeelung, Detektioun, Unerkennung, Léisung, vun eisem lues-sten rezenten Incident?
3. Géifen zwou Equipë de Schwéierwäert vun eisem leschte bedeitende Incident op déiselwecht Aart klasséieren?
4. Wéi e Prozentsaz vun eise rezenten Postmortem-Aktiounspunkte si tatsächlech ofgeschloss?
5. Huet Angscht viru Schold jee geformt, wéi en Incident an eisem Team gemellt oder diskutéiert gouf?

## Wichtegst Erkenntnisser

- **Blameless-Postmortem-Kultur ass eng Viraussetzung** fir vertrauenswierdeg Incident-Donnéeën; Angscht viru Schold korrumpéiert Berichterstattung, Unerkennungsgeschwindegkeet a Klassifikatioun gläichermoossen.
- Zerleet d'Äntwertzäit a **Detektiouns-, Unerkennungs- a Léisungsphasen**, déi all op eng aner Reparatur weisen.
- Klasséiert de Schwéierwäert mat **konsequenten, dokumentéierten, auditéierte Kriterien**, wat dem Thema 5.1 senger Disziplin bei entkomm Defekter spigelt.
- Iwwerpréift **Incident-Frequenz an MTTR zesummen**, ni isoléiert, déiselwecht Paarungsdisziplin wéi bei de Stabilitéitsmetriken vum DORA.
- Verfollegt **Postmortem-Aktiounspunkte bis zur Ofschlossung**; d'Metrik ass e Niewenprodukt vu gudder Praxis, net hiert Zil.

## Referenzen a weiderféierend Lektür

- *Site Reliability Engineering: How Google Runs Production Systems*, vum Betsy Beyer, Chris Jones, Jennifer Petoff a Niall Richard Murphy (Hrsg.) (Blameless-Postmortem-Praxis an Incident-Metriken).
- *The Site Reliability Workbook*, vum Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara a Stephen Thorne (Hrsg.) (praktesch Orientéierung zu Incident-Äntwert a Postmortem).
- *The Field Guide to Understanding Human Error*, vum Sidney Dekker (dat grondleeënd Argument fir systemesch, blameless Ënnersichung vu Versoen).
- Allspaw, John, "Blameless PostMortems and a Just Culture," Etsy Engineering Blog (2012): eng fréi, afloss räich Artikulatioun vu Blameless-Praxis an der Software-Operatioun.
