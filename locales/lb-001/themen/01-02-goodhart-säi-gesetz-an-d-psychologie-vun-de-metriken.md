# 1.2 Goodhart säi Gesetz an d'Psychologie vun de Metriken

## Iwwerbléck a Motivatioun

[Goodhart säi Gesetz](https://en.wikipedia.org/wiki/Goodhart%27s_law), benannt no sengem Economist Charles Goodhart, gëtt normalerweis esou formuléiert: wann eng Moossnam zu engem Zil gëtt, hält si op, eng gutt Moossnam ze sinn. Dem Goodhart seng originell Beobachtung vun 1975 betraff d'Geldpolitik, mä déi spéider Neiformuléierung vun der Anthropologin Marilyn Strathern ass d'Versioun, déi Softwareequipë wierklech brauchen, an et ass de Saz, op deem dëst ganzt Buch opgebaut ass. All Metrik an all spéidert Thema, Deployment-Frequenz, Testofdeckung, Zefriddenheetsscoren, dréit dëst Risiko, an all Recommandatioun an dësem Buch ass, a verschiddener Form, eng Strategie, domadder ëmzegoen.

De Mechanismus ass net geheimnisvoll. D'Leit reagéiere op Usporn, an eng Metrik, déi u eng Belounung, eng Evaluatioun oder eng Reputatioun gebonne ass, ass en Usporn, egal ob iergendeen et esou gemengt huet. Soubal eng Equipe weess, datt d'"Deployment-Frequenz" beobachtet gëtt, ass de bëllegste Wee, dës Zuel ze beweegen, net ëmmer dee virgesinnenen: eng sënnvoll Ännerung a fënnef trivial Deployen opspalten, an d'Zuel klëmmt, während näischt Reells besser gouf. Dat ass keng Geschicht iwwer schlecht Akteuren. Normal, gutt gemengt Ingenieuren reagéieren genee esou op schlecht designte Usporn, well den Usporn, net d'Absicht dohannert, dat ass, wat d'Verhalen ënner Drock formt.

Fir grouss Organisatioune sinn d'Asätz méi héich, well d'Distanz tëscht dem Designer vun der Metrik an der Persoun, där hiert Verhalen se formt, mat der Skala wiisst. En Teamlead, dee fir seng eege Aachtpersounen-Equipe eng Metrik baut, kann direkt op Manipulatioun oppassen a séier nokorrigéieren. Eng Metrik, déi iwwer eng Divisioun vu sechshonnert Leit ausgerullt gëtt, oder an engem ëffentleche Leeschtungsrapport publizéiert gëtt, deen e Parlament liest, reest duerch Schichte vu Leit, déi hiren Auteur ni begéint hunn an all Grond hunn, de Buchstaw vun der Metrik als Zil ze behandelen. D'Verzerrung verstäerkt sech mat der Distanz, an dat ass genee de Grond, firwat dëst Thema, an net e spéidert, de Schwéierpunkt vum Buch ass.

## Grondprinzipien

- **Gitt dovun aus, datt all incentiviséiert Metrik manipuléiert gëtt.** Designt dergéint vun der éischter Versioun un, net nodeems d'Verzerrung entdeckt gouf.
- **D'Manipulatioun ass rational, net béiswëlleg.** D'Leit reagéieren sënnvoll op den Usporn, deen Dir gebaut hutt; si dofir ze beschëllegen, léist näischt.
- **Distanz vum Besëtzer vun der Metrik erhéicht d'Verzerrungsrisiko.** Wat eng Zuel méi wäit vun der Persoun ewechreest, déi hir Absicht versteet, wat si méi zum Buchstaw vun der Regel gëtt amplaz zu hirem Geescht.
- **Verhältnisser a Beräicher widderstoen der Manipulatioun besser wéi rau Zuelen.** Eng rau Zuel belount de Volumen; e gutt gewielt Verhältnis belount dat tatsächlecht Verhalen, dat Dir wëllt.
- **E Guardrail ass bei enger incentiviséierter Metrik net fakultativ.** All Metrik, un déi Dir eng Belounung hänkt, brauch eng gepaart Géigemetrik, déi sech net däerf verschlechtere.

## Recommandatiounen

### All Metrik no hirer Incentive-Expositioun klasséieren

Ier Dir eng Metrik iergendwou sichtbar publizéiert, freet direkt: hänkt iergendengem seng Belounung, Evaluatioun, Reputatioun oder säi Budget dovun of, datt dës Zuel sech an eng bestëmmt Richtung beweegt? Wa jo, ass et eng incentiviséiert Metrik a brauch e Guardrail (ënnen), ier se live geet. Wa nee, ass et eng diagnostesch Metrik (Thema 1.1) a dréit e méi niddrege Manipulatiounsrisiko, awer ni null, well d'Leit eng Zuel nach ëmmer formen kënnen, vun där si just erwaarden, spéider dorun beuerteelt ze ginn, och ouni formelle Usporn haut.

### Verhältnisser, Taxen a Kohorte virun rauen Zuelen bevorzugen

Eng rau Zuel wéi "zougemaach Tickets" ass manipuléierbar, andeems een méi vun eppes Wäertlosem mécht. E Verhältnis wéi "Prozentsaz vun den Tickets, déi beim éischte Kontakt geléist ginn" belount amplaz dat zougrondeliggend Verhalen anstatt de Volumen. Eng **Kohort**, eng Grupp, definéiert duerch e gemeinsamen Ausgangspunkt wéi all Deployen an enger bestëmmter Woch, verhënnert, datt sech en schlechten rezenten Trend an engem schmeichelhaften laangfristegen Aggregat verstoppt. Wou ëmmer Dir tëscht enger Zuel an enger Taux wielt, déi dat selwecht zougrondeliggend Verhalen erfaasst, wielt d'Taux.

### All incentiviséiert Metrik mat engem Guardrail paaren

E **Guardrail-Metrik** ass eng gepaart Géigemetrik, déi sech net däerf verschlechtere, während sech déi primär Metrik verbessert. D'Deployment-Frequenz paart sech mat der Change-Failure-Rate; d'Lead Time paart sech mat der Defect-Escape-Rate; d'Bearbechtungszäit vun enger Support-Equipe paart sech mat der Clientszefriddenheet. De Guardrail mécht bëlleg Manipulatioun siichtbar deier: eng Equipe, déi déi incentiviséiert Zuel verbessert, andeems si de Guardrail verschlechtert, gëtt duerch d'Paarung erwëscht, net duerch Zefall. Designt de Guardrail zur selwechter Zäit wéi déi primär Metrik, ni als Nogedanken, wann d'Manipulatioun schonn entdeckt ass.

### Op déi véier klassesch Manipulatiounsmuster oppassen

Verzerrung ënner dem Goodhart säi Gesetz fält a wéineg erkennbar Forme. **Schwellmanipulatioun** optiméiert bis genee un e Zil a stoppt (en 95%-Testofdeckungszil produzéiert triviale Tester, fir genee 95% z'erreechen, keng echt Ofdeckung). **Definitiounsmanipulatioun** ännert, wat zielt, amplaz wat geschitt (d'Neidefinitioun vun "geléist", fir schwéier Fäll auszeschléissen). **Timing-Manipulatioun** verréckelt, wéini Aarbecht opgeholl gëtt, amplaz wéini si geschitt ass (Deployen batchen, kuerz ier eng Berichtsfënster zougeet). **Substitutiounsmanipulatioun** liwwert de Buchstaw vun der Metrik, während hir Absicht opginn gëtt (eng reell Ännerung a vill trivial opspalten, fir d'Deployment-Frequenz opzeblosen). Dës Muster Ärem Team ausdrécklech ze nennen, mécht et vill méi einfach, se ze erkennen, wann si an Ären eegenen Zuelen optrieden.

### Moossen vun der Belounung trennen, wou et geet

Dee stäerkste Guardrail vun allen ass strukturell: d'Metrik vun der individueller Belounung entkoppelen. Eng Metrik, déi reng benotzt gëtt, fir e System ze verstoen, ouni datt iergendengem seng Bezuelung, Bewäertung oder Stellung vu senger Richtung ofhänkt, steet viru vill méi schwaachem Manipulatiounsdrock wéi eng, déi un eng Evaluatioun gebonne ass. Dofir ass d'Ënnerscheedung diagnostesch-versus-evaluativ aus dem Thema 1.1 an der Praxis esou wichteg: eng Metrik diagnostesch ze halen ass dacks méi bëlleg a méi effektiv wéi all Guardrail-Engineering, dat nodréiglech ugewannt gëtt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Rau Zuelen | Einfach ze berechnen an z'erklären | Staark manipuléierbar iwwer de Volumen |
| Verhältnisser an Taxen | Belounen dat richtegt Verhalen, widderstinn der Volumenmanipulatioun | Kënnen e Problem mat engem schrumpfenden Nenner verstoppen |
| Guardrail-Paarung | Mécht bëlleg Manipulatioun siichtbar deier | Verduebelt d'Metriken, déi ze definéieren, ze besëtzen an z'ënnerhalen sinn |
| Nëmmen diagnostesch (keng individuell Belounung) | Niddregsten Manipulatiounsdrock vun alle Méiglechkeeten | Méi schwaachen direkten Motivatiounshiewel fir d'Direktioun |
| Staark incentiviséiert Metriken | Staark, séier Verhalensreaktioun | Héicht Verzerrungsrisiko, dacks bannent engem Berichtszyklus |

D'zentral Spannung ass **Motivatiounskraaft versus Verzerrungsrisiko**. D'Metriken, déi d'Verhalen am séierste beweegen, eng Zuel direkt u Belounung ze bannen, sinn genee déi, déi dem Goodhart säi Gesetz am meeschte ausgesat sinn. Léist d'Spannung, andeems Dir staark Usporne fir Resultat-Metriken reservéiert, déi wierklech schwéier bëlleg ze manipuléieren sinn, an alles, wat Dir incentivéiert, mat engem Guardrail paart, deen zur selwechter Zäit designt gëtt, net nodréiglech drugeschrauft, nodeems déi éischt Verzerrung opgetaucht ass.

## Froen fir mat Ärem Team ze diskutéieren

1. **Fir all Metrik, vun där iergendengem seng Belounung ofhänkt: wat ass dee bëllegste Wee, se ze manipuléieren, a géife mir déi Manipulatioun haut erwëschen?** Setzt Iech zesummen an designt bewosst den Exploit fir all incentiviséiert Zuel op Ärem Dashboard: wéi géif eng rational, gutt gemengt Equipe dës gutt ausgesinn loossen, ouni déi zougrondeliggend Aarbecht ze maachen? Wann Dir net nenne kënnt, wéi Dir déi Manipulatioun erwëscht, sidd Dir nach net prett, d'Metrik ze incentivéieren. Dës Übung ass onbequem, an dat Onbehagen ass de Punkt.

2. **Wéi eng vun eise aktuelle Metrike si schonn an ee vun de véier Manipulatiounsmuster gerutscht, Schwell-, Definitiouns-, Timing- oder Substitutiounsmanipulatioun, ouni datt et een ugeschwat huet?** Verzerrung kënnegt sech selten un; si weist sech als Zuel, déi super ausgesäit, während d'Reklamatiounen, d'Incidenter oder d'Clientsfeedback dohannert eng aner Geschicht erzielen. GittÄren Dashboard géint all Muster mam Numm duerch a sidd éierlech iwwer Treffer.

3. **Huet all incentiviséiert Metrik op eisem Dashboard e gepaarte Guardrail, a gouf deen Guardrail zur selwechter Zäit wéi d'Metrik designt?** E Guardrail, deen nëmmen derbäikënnt, nodeems d'Manipulatioun entdeckt gouf, ass eng Reparatur, keng Designwiel, an e kënnt normalerweis ze spéit, fir déi éischt Ronn vum Schued um Vertrauen ze verhënneren. Auditéiert Är incentiviséiert Metriken spezifesch op dës Paarung.

4. **Wéi wäit reest dës Metrik vun der Persoun, déi hir Absicht versteet, bis se bei d'Persoun kënnt, där hiert Verhalen se formt?** Eng Metrik, déi vun enger Plattformequipe gebaut a dräi Managementniveauen ewech konsuméiert gëtt, oder an engem ëffentleche Rapport publizéiert gëtt, deen Leit liesen, déi ni d'Instrumentéierung gesinn hunn, ass vill méi dem Buchstaw-net-Geescht-Manipuléieren ausgesat wéi eng, déi eng Equipe fir sech selwer designt huet. Kartéiert dës Distanz fir Är folgereechst Metriken.

5. **Hu mir jee en Usporn vun enger Metrik ewechgeholl, nodeems mir entdeckt hunn, datt se manipuléiert gouf, a wat huet et eis u Vertrauen kascht, dat ze reparéieren?** Organisatiounen entdecken dem Goodhart säi Gesetz dacks op déi haart Manéier, no engem Quartal oder engem Joer verzerrt Verhalen, an d'Reparatur kascht méi, wéi d'Prävention gekascht hätt. Bréngt e reellen Incident mat, wann Dir een hutt, a zitt d'Lektioun ausdrécklech eraus, amplaz roueg weiderzegoen.

6. **Wou hu mir ugeholl, Manipulatioun wier e Problem vun der perséinlecher Integritéit amplaz eng rational Reaktioun op e schlecht designten Usporn?** Persounen ze beschëllegen, well si prévisibel op en Usporn reagéieren, deen Dir gebaut hutt, léist selten eppes a schued dacks dem Vertrauen weider. Reframet all Manipulatiounsincident, un dee Dir Iech erënnert, als Designproblem an der Metrik, net als Charakterproblem vun der Persoun, a freet, wéi eng Neigestaltung se verhënnert hätt.

## Sekteure-Perspektiv

**Startup.** Mat engem klenge Team ass de séierste Guardrail dat direkt Gespréich: jiddereen ka eng Zuel gesinn an direkt froen "waart, firwat ass dat gesprong". Dat reellt Risiko ass e Grënner, deen eng Metrik un d'Fundraising-Narrativ hänkt (Wuesstem ëm all Präis) ouni gepaarte Guardrail, well extern Investisseuren genee déi Aart vun entfernter, héichriskanter Drock ausüben, déi Manipulatioun attraktiv mécht.

**Kleng Entreprise.** Standardtools liwweren dacks Default-Dashboards, déi ëm Zuelen opgebaut sinn (zougemaach Tickets, behandelt Uriff), well Zuelen einfach ze berechnen sinn. Konvertéiert dës aktiv a Taxen, wou den Tool et erlaabt, a widdersetzt Iech dem Drock, eng eenzeg Zuel u e Bonus oder eng Evaluatioun ze hänken, ouni virdru säi Guardrail z'identifizéieren.

**Grouss Entreprise.** Distanz ass dat dominant Risiko: eng Metrik, déi vun enger Plattformequipe fir intern Diagnos designt gouf, gëtt dräi Managementschichte méi spéit opgegraff an zu engem KPI gemaach, dee kee vun deene, déi se gebaut hunn, erkenne géif. Reegelt dat ausdrécklech (Thema 1.4): verlaangt e dokumentéierte Guardrail, ier eng Metrik fir eng Leeschtungsevaluatioun oder e Scorecard vun der Direktioun guttgeheescht gëtt.

**Ëffentlech Verwaltung.** Publizéiert Leeschtungsmoossnamen stinn viru mam stäerksten Manipulatiounsdrock vun all Kategorie an dësem Buch, well e verpasst Zil Budget- oder politesch Konsequenze kann hunn. Auditéiert d'Definitioun selwer an engem fixen Rhythmus, net nëmmen d'Zuel, well dat klassescht Manipulatiounsmuster am ëffentleche Sekteur ass, roueg ze redefinéieren, wien zielt (eng Waardelëscht "geléist" andeems nei klasséiert gëtt, wien waart), amplaz de zougrondeliggenden Service ze verbesseren.

## Beispiller

**Grouss Entreprise.** Eng Retail-Technologiefirma huet en Zil vun 99% automatiséierter Testofdeckung iwwer all Servicer gesat, gebonne un e Qualitéitsscore op Equipeniveau, deen a Quartalsreviews benotzt gouf. Bannent zwee Quartaler huet d'Ofdeckung 99% erreecht, an d'Incidentrate ass geklommen. En Audit huet Equipë fonnt, déi triviale Tester geschriwwen hunn, déi nëmme behaapte, datt eng Funktioun zréckkënnt ouni ze werfen, rein fir den Ofdeckungstool zefridden ze stellen, während echt Edge-Case-Tester guer net besser giware. D'Léisung huet dat rauent Ofdeckungszil duerch eng gepaart Metrik ersat: Ofdeckung plus e Mutation-Testing-Score (Thema 4.2), deen moosst, ob Tester injizéiert Feeler wierklech fänken, wat vill méi schwéier bëlleg ze manipuléieren ass.

**Ëffentlech Verwaltung.** D'Aarbechtslosenversécherungsagence vun engem Staat gouf un der mediane Zuel vun Deeg bis zur éischter Bezuelung gemooss, publizéiert fir hire Parlament. Ënner Drock, e Zil ze erreechen, huet e regionalt Büro ugefaangen, méi schwéier ze veraarbechtend Ufroe roueg als "onkomplett" nei ze klasséieren an aus dem Nenner auszeschléissen, wat de publizéierte Median exzellent ausgesinn hat gelooss, während verschidde Ufroer vill méi laang gewaart hunn, wéi de Rapport suggeréiert huet. En onofhängegen Audit vun der Definitioun selwer, net nëmmen der Zuel, huet d'Praxis opgedeckt. D'Léisung vun der Agence huet d'Definitioun agefruer, d'Ausschlosskriterien ëffentlech publizéiert an eng Guardrail-Metrik derbäigesat, déi d'Rate vun den onkomplette Ufroen selwer verfollegt, sou datt e Spike bei der Neiklassifikatioun elo siichtbar amplaz verstoppt wier.

## Businesscase: Motivatiounen, ROI an TCO

De Retour dovun, dem Goodhart säi Gesetz eescht ze huelen, ass vermidden Nacharbecht. Eng Organisatioun, déi Guardrails am Viraus designt, gëtt e bescheidene Méi-Opwand aus, fir niewent der éischter eng zweet Metrik ze definéieren. Eng Organisatioun, déi dëse Schrëtt iwwersprangt, verschwent dacks e ganzt Quartal oder méi u falsch geriichtegem Opwand, ier d'Verzerrung opdaucht, gefollegt vun de vill méi haarde Käschte, manipuléiert Verhalen ze desfaire an d'Vertrauen an d'Zuel nodréiglech nei opzebauen. D'Retail-Beispill hei driwwer ass typesch: bëlleg ze verhënneren, deier ze reparéieren.

D'Gesamtbesëtzkäschte (TCO) vun engem Guardrail sinn net gratis: et ass eng zweet Metrik, déi ze definéieren, ze instrumentéieren an z'iwwerpréiwe ass. Mä dës Käschte sinn kleng a fix am Verglach zu de grenzenlose Käschte vun engem Usporn, deen roueg Méint laang dat Falscht belount, ier et ee bemierkt. All Thema nom Thema 1.2 preist dës Ofwäiung an, dofir erschéngt d'Guardrail-Paarung als Recommandatioun duerch de ganze Rescht vum Buch, net nëmmen hei.

## Anti-Musteren a Falen

- **Eng incentiviséiert Metrik ouni Guardrail publizéieren:** déi eenzeg heefegst Grondursaach vun engem verzerrten Dashboard an dësem Buch.
- **Manipulatioun als perséinlecht Versoen behandelen:** beschëllegt Eenzel fir eng rational Reaktioun op e schlecht designten Usporn a léist näischt.
- **D'Zuel auditéieren, mä ni d'Definitioun:** dat klassescht Versoensmuster am ëffentleche Sekteur, wou d'Metrik gutt ausgesäit, well roueg geännert gouf, wien zielt.
- **Unhuelen, eng Metrik, déi als diagnostesch geklappt huet, bleift sécher, soubal se evaluativ gëtt:** d'Expositioun ännert sech de Moment, wou eng Belounung dru hänkt, och wann soss näischt un der Metrik ännert.
- **De Guardrail eréischt nom éischte Manipulatiounsincident designen:** eng Reparatur, déi kënnt, nodeems de Schued um Vertrauen schonn ugeriicht ass.
- **Distanz ignoréieren:** unhuelen, eng Metrik gëtt esou gelies, wéi hiren Designer et gemengt huet, wann se e puer Managementschichte oder e ëffentleche Rapport vun him ewechreest.

## Reifegradmodell

- **Niveau 1, Ufank:** Metriken ginn ad hoc incentiviséiert, ouni Iwwerleeung zum Manipulatiounsrisiko, a Verzerrung gëtt eréischt entdeckt, nodeems d'Qualitéit oder d'Vertrauen siichtbar leiden.
- **Niveau 2, Entwécklung:** E puer Equipë erkennen Manipulatioun nodréiglech an upassen informell, mä et gëtt keng konsequent Praxis, Guardrails am Viraus ze designen.
- **Niveau 3, Standardiséierung:** All incentiviséiert Metrik organisatiounswäit verlaangt e dokumentéierte Guardrail virun der Guttheeschung, an déi véier Manipulatiounsmuster ginn ugeschwat an ënnerriicht.
- **Niveau 4, Management:** D'Manipulatiounsrisiko gëtt aktiv iwwerwaacht: Definitioune ginn periodesch auditéiert, Guardrail-Paren op hir Fäegkeet iwwerpréift, Verzerrung nach ëmmer ze fänken, an Manipulatiounsincidenter ginn als eege Metrik verfollegt.
- **Niveau 5, Orchestratioun:** D'Organisatioun behandelt dem Goodhart säi Gesetz als stänneg Designbeschränkung, déi automatesch iwwerpréift gëtt, wann eng nei Metrik proposéiert gëtt, a kann op spezifesch Neigestaltunge weisen, déi Verzerrung verhënnert hunn, ier se geschitt ass, net nëmmen duerno.

## Iddie fir d'Diskussioun

1. Wat ass déi folgereechst Metrik an eiser Organisatioun, déi haut kee Guardrail huet?
2. Hu mir jee gesinn, wéi eng Zuel sech verbessert huet, während d'Realitéit dohannert méi schlecht gouf?
3. Wien géif et bemierken, wann sech eng Definitioun hannert enger vun eise ëffentleche Metriken roueg ännert?
4. Fir wéi eng vun de véier Manipulatiounsmuster (Schwell, Definitioun, Timing, Substitutioun) ass eis Organisatioun am ufällegsten?
5. Wat géif et eis u Vertrauen kaschten, ze entdecken, datt eng wichteg Metrik e Joer laang manipuléiert gouf?

## Wichtegst Erkenntnisser

- **Goodhart säi Gesetz:** eng Moossnam, déi zu engem Zil gëtt, hält op, eng gutt Moossnam ze sinn, an dat regéiert all Metrik an dësem Buch.
- Manipulatioun ass eng **rational Reaktioun op Usporn**, kee Charakterfeeler; fixéiert den Design vum Usporn, net d'Leit.
- Bevorzugt **Verhältnisser, Taxen a Kohorten** virun rauen Zuelen, wou se dat selwecht Verhalen erfaassen.
- All incentiviséiert Metrik brauch e **Guardrail**, zur selwechter Zäit designt, net derbäigesat, nodeems Verzerrung entdeckt gouf.
- Oppasse op déi véier Manipulatiounsmuster mam Numm: **Schwell-, Definitiouns-, Timing- a Substitutiounsmanipulatioun**.
- **Distanz** tëscht dem Designer vun enger Metrik an der Persoun, där hiert Verhalen se formt, erhéicht d'Verzerrungsrisiko; haalt dës Distanz kuerz, wou Dir kënnt.

## Referenzen a weiderféierend Lektür

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience" (1975): den Urspronk vum Goodhart säi Gesetz.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University System" (1997): déi wäit zitéiert Neiformuléierung, "when a measure becomes a target, it ceases to be a good measure."
- *Seeing Like a State*, vum James C. Scott (wéi liesbar Metriken d'Systemer verzerren, déi si moossen, op der Skala vu Natiounen).
- *The Tyranny of Metrics*, vum Jerry Z. Muller (eng buchlaang Behandlung vun der Metrikefixatioun a hire Käschten iwwer vill Beruffer hannen).
- *Lean Analytics*, vum Alistair Croll a Benjamin Yoskovitz (Vanity- versus handlungsfäeg Metriken, a Guardrail-Design am Startup-Kontext).
- U.S. Government Accountability Office (GAO) Leetfaden zur Leeschtungsmoossung an zum GPRA Modernization Act: Leeschtungsberichterstattung am ëffentleche Sekteur a Manipulatiounsrisiko.
