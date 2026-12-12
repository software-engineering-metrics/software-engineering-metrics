# 2.8 Lean-Value-Stream-Metriken

## Iwwerbléck a Motivatioun

All Metrik, déi dësen Deel bis elo behandelt huet, Flow Time, Flow Load, Cycle Time, Auslaaschtung, stamt vun engem vill méi aalen Toolkit of: de fënnef Basismoossunge vun der klassescher **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)**-Value-Stream-Kartéierung, bei Toyota entwéckelt a laang virun der Softwareadoptioun iwwer Fabrikatioun, Operatiounen a Servicelivrung generaliséiert. **Lead Time (LT)** ass déi gesamt Auerzäit vum Moment, wou Aarbecht ugefrot gëtt, bis se geliwwert gëtt. **Process Time (PT)** ass déi tatsächlech praktesch Zäit, déi un enger eenzeger Eenheet geschafft gëtt. **Cycle Time (CT)** ass déi duerchschnëttlech Zäit, déi néideg ass, fir en eenzelen Node oder eng Phas am Stroum ofzeschléissen. **Percent Complete and Accurate (%C/A)** ass de Prozentsaz vun den Eenheeten, déi eng Downstream-Equipe ouni Nacharbecht veraarbechte ka. **Takt Time** ass déi maximal akzeptabel Zäit, fir eng Eenheet ofzeschléissen, fir sauber un d'Clientsnofro unzepassen.

Dëst Thema existéiert, well d'Softwareengineering dës Iddien net erfonnt, mä geléint huet, an d'Léinen heiansdo dee selwechte Wuert fir liicht ënnerschiddlech Saache widderbenotzt huet. Dem Buch seng eegen Cycle Time (Thema 2.6) moosst spezifesch d'Engineering-Stadien vun enger Ännerung, Codéierung, Review, Test, Deploy, während dem Lean seng klassesch CT déi méi allgemeng "duerchschnëttlech Zäit pro Node" ass, ugewannt op all Prozess. Flow Time (Thema 2.4) ass dem Buch säin Numm fir dat, wat Lean Lead Time nennt. D'Mapping ze kennen ass wichteg, well e Lieser aus engem Lean-Six-Sigma-Hannergrond, heefeg an der Fabrikatioun, der Logistik, dem Gesondheetswiesen an ëffentlechen Operatiounen, genee dës Begrëffer mat hire ursprénglechen Bedeitunge benotzt, an eng Softwareequipe, déi net déiselwecht Sprooch schwätzt, verléiert eng einfach, evidenzbaséiert Bréck zu Kolleege ausserhalb vun der Engineering.

Fir grouss Equipë ass %C/A dem Thema seng am mannsten notzt Metrik. Si erfaasst eppes, wat d'Flow-Metriken an den Themen 2.3 an 2.4 net erfaassen: wéi vill vun deem, wat eng Stuf produzéiert, vun der nächster Stuf tatsächlech benotzt ka ginn, ouni zréckgeschéckt ze ginn. Iwwer e Méi-Stufe-Wäertstroum opgerullt, e Konzept, dat d'Fabrikatioun **Rolled Throughput Yield** nennt, verréit %C/A, wéi Nacharbecht sech onsichtbar iwwer Iwwergabe verstäerkt, e Muster, dat Entreprisen mat laangen, méi-Equipe-Pipelinen an ëffentlech Programmer mat méi Guttheeschungs-Paarten besonnesch ufälleg sinn a selten direkt moossen.

## Grondprinzipien

- **Dës fënnef Metriken datéieren virun der Software a generaliséieren doriwwer eraus.** Si sinn de gemeinsame Wortschatz, deen e Lean-Six-Sigma-gebilte Stakeholder, heefeg a grousse Betriber an ëffentlechen Operatiounen, scho flësseg schwätzt.
- **Terminologie-Kollisioun ass real a verdéngt et, explizit genannt ze ginn.** Dem Buch seng Cycle Time (Thema 2.6) an dem Lean seng klassesch CT sinn verbonnen, awer net identesch; dokumentéiert d'Mapping, sou datt cross-funktionell Gespréicher net roueg aneneen virbäischwätzen.
- **%C/A muss iwwer all Stuf opgerullt ginn, net eemol um Enn gemooss.** Nacharbecht, déi fréi an engem Stroum agefouert a spéit gefaange gëtt, ass fir eng Metrik onsichtbar, déi nëmmen bei der leschter Liwwerung gemooss gëtt.
- **Takt Time reframet d'Kapazitéitsplanung ronderëm d'Nofro, net den Opwand.** D'Fro verréckelt sech vun "wéi séier kënne mir goen" op "wéi séier mussen mir goen", wat direkt mat der Auslaaschtung (Thema 2.7) a mam Flow Load (Thema 2.4) verbënnt.
- **Dëst si diagnostesch Metriken, keng Vanity-Metriken.** All eenzel existéiert, fir eng spezifesch operationell Fro ze beäntweren, net fir eng beandrockend Zuel fir en Dashboard ze produzéieren.

## Recommandatiounen

### Äre Wäertstroum mat alle fënnef Lean-Metriken kartéieren, ier Dir e softwarespezifesche Kader adoptéiert

Berechent Lead Time, Process Time, Cycle Time, %C/A an Takt Time fir eng representativ Stichprouf vun Aarbecht, déi duerch Äre Wäertstroum geet, ier Dir dem Flow Framework seng eege Metriken (Themen 2.3 an 2.4) driwwer leet. Dat gëtt Iech eng Baseline, déi all Lean-Six-Sigma-kënnege Stakeholder direkt verstoe kann, a si bréngt dacks déiselwecht Waardezäit-Dominanz un d'Liicht, déi Thema 2.5 beschreift, ausgedréckt an engem Wortschatz, deen all besonnesch Softwarekader virdate an iwwerliewt.

### Percent Complete and Accurate multiplikativ iwwer all Stuf oprullen

Moosst %C/A bei all Stuf eenzel, da multiplizéiert d'Stuf-Prozentsätz zesummen, fir de Rolled Throughput Yield vum Wäertstroum ze kréien. Dräi Stadien, déi all eenzel zu 90% komplett an genau lafen, verstäerken sech insgesamt op ongeféier 73%, eng Zuel, déi guer net wéi de Rapport vun enger eenzeger Stuf ausgesäit an normalerweis déi éierlech ass. Dës eenzeg Berechnung ass dee schnellste Wee, fir ze weisen, wéi vill Nacharbecht eng Méi-Stufe-Pipeline tatsächlech absorbéiert.

### Takt Time explizit aus reellen Clientsnofro-Donnéeë setzen, net aus der Kapazitéit

Berechent Takt Time als verfügbar Aarbechtszäit gedeelt duerch d'Clientsnofro iwwer dës Period, bewosst onofhängeg dovun, wéi séier Är Equipe haut schaffe kann. Vergläicht Är gemoossene Process Time a Cycle Time mat dëser Zuel: eng Process Time bequem ënner der Takt Time weist gesonde Spillraum, während eng Cycle Time iwwer der Takt Time e konkreten, quantifizéierte Beweis fir en Kapazitéitsdefizit ass, net just e Gefill, datt een hannendru ass.

### D'Mapping tëscht Lean-Begrëffer an dem Wortschatz vum Buch dokumentéieren

Wou Är Organisatioun ausserhalb vun der Software scho e Lean-Six-Sigma-Programm huet, oder wou d'Engineering enger Direktioun mellt, déi an deem Wortschatz flësseg ass, schreift d'Mapping explizit an Är Metriken-Charta (Thema 1.4): dem Buch seng Flow Time ass dem Lean seng Lead Time, dem Buch seng Cycle Time (Thema 2.6) ass eng spezifesch Uwendung vun der méi allgemenger Lean-CT, an dem Buch seng aktiv Zäit (Thema 2.5) ass dem Lean seng Process Time. Dëst eenzegt Dokument verhënnert e widderhuelenden, wäertlosen Argument doriwwer, wiem seng Zuelen "real" sinn.

### %C/A als Guardrail niewent der Flow Velocity benotzen, net als Ersatz dofir

Paart de Rolled Throughput Yield mat der Flow Velocity (Thema 2.3) esou, wéi dëst Buch all Vitessmetrik mat engem Stabilitéits-Guardrail paart. Eng klammend Itemzuel mat engem fallende opgerullte %C/A bedeit, datt de Wäertstroum méi Eenheeten liwwert, déi spéider ëmmer méi Nacharbecht brauchen, genee d'Aart vu Vitesse-ouni-Qualitéit-Muster, géint dat Thema 1.2 all Metrikfamill ze schützen opfuerdert.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Nëmmen klassesch Lean-Metriken (LT, PT, CT, %C/A, Takt Time) | Universelle Wortschatz; funktionéiert iwwer Software- an Net-Software-Equipë | Net softwarespezifesch; brauch Iwwersetzung fir engineeringspezifesch Stadien |
| Nëmmen Flow-Framework-Metriken (Themen 2.3, 2.4) | Fir Softwarewäertstréim an Item-Typ-Siichtbarkeet gebaut | Lean-Six-Sigma-gebilte Stakeholder ausserhalb vun der Engineering onbekannt |
| Béid, mat dokumentéierter explizit Mapping | Schwätzt béid Wortschätz; stäerkste cross-funktionell Bréck | Brauch d'Disziplin am Viraus, d'Mapping opzeschreiwen an aktuell ze halen |
| %C/A nëmmen bei der leschter Liwwerung gemooss | Einfach, eng Zuel | Verstoppt Nacharbecht, déi fréier am Stroum agefouert a gefaange gouf |

D'zentral Spannung ass **Universalitéit versus Spezifizitéit**. Klassesch Lean-Metriken sinn direkt liesbar fir jiddereen mat Fabrikatioun-, Operatiouns- oder Six-Sigma-Erfarung, mä si goufen net mat de spezifesche Stadien vun der Software am Kapp designt, Code-Review, automatiséiert Tester, Deploy-Guttheeschung. Léist d'Spannung, andeems Dir déi Lean-Metriken als gemeinsame Baseline-Wortschatz fir cross-funktionell an Exekutiv-Gespréicher benotzt, an dem Flow Framework seng eege Metriken (Themen 2.3 an 2.4) fir déi softwarespezifesch Diagnosaarbecht, déi Engineering-Equipë deeglech maachen.

## Froen fir mat Ärem Team ze diskutéieren

1. **Kéinte mir all fënnef klassesch Lean-Metriken fir eise Wäertstroum haut berechnen, oder hu mir nëmmen e puer dovun?** Déi meescht Softwareequipë hunn Äquivalenter fir Flow Time a Cycle Time, mä hunn ni Process Time, %C/A oder Takt Time explizit berechent. Identifizéiert, wéi eng vun de fënnef wierklech feelen, ier Dir unhëlt, d'Lück wier kleng.

2. **Hu mir jee %C/A iwwer all Stuf vun eisem Wäertstroum opgerullt, oder nëmmen bei der leschter Liwwerung gemooss?** Eng eenzeg Moossung um Enn vum Stroum verstoppt genee déi verstäerkend Nacharbecht, déi dem Thema seng Rolled-Throughput-Yield-Berechnung opdecke soll. Probéiert d'Oprull-Berechnung mat reellen Donnéeën.

3. **Kennen mir eis Takt Time, berechent aus der tatsächlecher Clientsnofro, a wéi vergläicht sech eis gemoossene Cycle Time domat?** Déi meescht Equipë hunn dëse Verglach ni explizit gemaach, wat heescht, datt Kapazitéitsgespréicher anekdotesch amplaz quantifizéiert bleiwen.

4. **Wann e Lean-Six-Sigma-gebilte Stakeholder vun ausserhalb vun der Engineering no eiser Cycle Time freet, wiere mir sécher, datt mir dat selwecht mengen wéi hien?** Dem Buch seng Cycle Time (Thema 2.6) an dem Lean seng klassesch CT sinn verbonnen, awer net identesch. Diskutéiert, ob dës Ënnerscheedung jee e reellt Mëssverständnes an Ärer Organisatioun verursaacht huet.

5. **Ass eise Rolled Throughput Yield jee bedeitend méi niddreg gewiescht wéi de selwer beriichte %C/A vun enger eenzeger Stuf?** Wann Dir d'Oprullung ni berechent hutt, diskutéiert, wat Dir erwaart ze fannen, a kontrolléiert et dann géint reell Donnéeën.

6. **Féiert eis Organisatioun scho e Lean- oder Six-Sigma-Programm ausserhalb vun der Software, un dat mir eis ustelle kéinte, amplaz e getrennten, ofgekoppelte Wortschatz z'ënnerhalen?** Vill Entreprisen an ëffentlech Agenturen hunn dës Infrastruktur scho; kontrolléiert, ob d'Engineering sech jee tatsächlech dermat verbonnen huet.

## Sekteure-Perspektiv

**Startup.** Voll Lean-Value-Stream-Kartéierung ass op dëser Skala selten d'Zeremonie wäert, mä Takt Time ass et wäert, informell verstan ze ginn: ongeféier ze wëssen, wéi séier d'Equipe wierklech muss goen, fir un déi reell Clientsnofro unzepassen, amplaz un en arbiträrt internt Tempo, verhënnert souwuel d'Iwwerbauen vun der Kapazitéit ze fréi wéi och d'Ënnerbauen, wann de Wuesstem kënnt.

**Kleng Entreprise.** %C/A ass déi direkt nëtzlechst vun de fënnef Metriken hei, well se direkt d'Fro beäntwert "wéi vill vun deem, wat mir liwweren, muss nei gemaach ginn", eng Fro, déi Besëtzer a kleng Equipë staark fillen, ouni ëmmer eng Zuel drun ze hunn. Verfollegt se informell fir Är eng oder zwee kritesch Prozesser, ier Dir an eppes Raffinéiertes investéiert.

**Grouss Entreprise.** Hei verdéngt de klassesche Lean-Wortschatz säin Ënnerhalt, well grouss Entreprisen ganz dacks scho e Lean-Six-Sigma-Programm an Operatiounen, Fabrikatioun-nooen Divisiounen oder Shared Services féieren, an eng Engineering, déi déiselwecht Sprooch schwätzt, kritt eng direkt, glafwierdeg Bréck zu dëse Funktiounen, amplaz e getrennten, software-eenzege Metrik-Set vun Ufank un ze musse justifizéieren.

**Ëffentlech Verwaltung.** Ëffentlech Agenture, besonnesch déi mat Wuerzelen a Regulatiouns-, Fabrikatioun-nooen oder Logistikfunktiounen, hunn dacks bestoend Lean- oder Prozessverbesserungs-Mandater. De Wäertstroum vun engem digitale Service a selwechte klassesche Begrëffer ze rahmen, Lead Time, Process Time, %C/A, Takt Time, déi d'Prozessverbesserungsbüro vun enger Agence scho benotzt, ass dacks dee schnellste Wee, fir echt institutionell Ënnerstëtzung fir e Softwaremoderniséierungsprojet ze kréien.

## Beispiller

**Grouss Entreprise.** Déi intern Softwaredivisioun vun enger Fabrikatiounsfirma hat jorelaang gekämpft, fir hir Engineering-Metriken vun enger Operatiounsdirektioun ernst geholl ze kréien, déi an Lean Six Sigma vun der Fabrikshal flësseg war. D'Liwwer-Pipeline vun der Divisioun mat denselwechte fënnef klassesche Metriken nei ze rahmen, Lead Time, Process Time, Cycle Time, %C/A an Takt Time fir hire Software-Wäertstroum ze berechnen, huet d'Zuele vun der Divisioun fir d'éischte Kéier direkt fir d'Operatiounsdirektioun liesbar gemaach. Eng Rolled-Throughput-Yield-Berechnung iwwer déi véier Stadien vun der Pipeline huet e tatsächleche %C/A vun 61% verroden, wäit ënner der selwer beriichter Zuel vun all eenzeler Stuf, wat d'Beweisbasis fir eng Nacharbecht-Reduktiounsinitiativ gouf, déi d'Operatiounsdirektioun am selwechte Quartal finanzéiert huet.

**Ëffentlech Verwaltung.** D'digital Genehmegungsequipe vun engem Staatsverkéiersdepartement, déi un eng Agence mat engem laangjärege Lean-Prozessverbesserungsbüro bericht huet, hat dëst Büro ni agebonnen, well hir eege Metriken Software-Sprooch benotzt hunn, déi d'Büro net erkannt huet. Nodeem de Genehmegungs-Wäertstroum a Lead Time, Process Time a %C/A iwwersat gouf, huet d'Prozessverbesserungsbüro identifizéiert, datt dem Equipe säi reelle Constraint net d'Engineering-Geschwindegkeet war, mä eng nogeschalt juristesch Review-Stuf, déi wäit ënner hirer eegener effektiver Takt Time relativ zur Genehmegungsnofro lëf, e Befund, op deen d'Büro direkt handele konnt, well en a vertrauten Begrëffer ausgedréckt war.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun der Adoptioun vum klassesche Lean-Wortschatz niewent de softwarespezifesche Metriken vum Buch ass eng glafwierdeg, direkt Bréck zu Prozessverbesserungs-Expertise a Finanzéierung, déi dacks anzwousch anescht an enger grousser Organisatioun scho existéiert. D'Fabrikatiounsfirma-Beispill hei driwwer, déi am selwechte Quartal Nacharbecht-Reduktiounsfinanzéierung gesécheret huet, wéi d'Rahmung de Fall liesbar gemaach huet, ass dat Muster, dat dem Thema säin Usaz zouverlässeg produzéiert: d'Erkenntnis war net nei, mä de Wortschatz, deen se fir dat richtegt Publikum handlungsfäeg gemaach huet.

D'Gesamtbesëtzkäschte (TCO) si niddreg: dës fënnef Metriken brauche keng nei Instrumentéierung iwwer dat eraus, wat d'Themen 2.4 bis 2.6 scho sammelen, plus eng %C/A-Nacharbecht-Klassifikatioun, déi normalerweis eng einfach Ergänzung zu bestoender Defekt- a Flow-Item-Verfollegung ass (Thema 2.2). Den Haaptinvestissement ass Iwwersetzung, d'Mapping tëscht dem Buch seng Begrëffer an deene vum klassesche Lean opzeschreiwen, wat sech déi éischte Kéier bezuelt mécht, wou et e cross-funktionellt Mëssverständnes verhënnert.

## Anti-Musteren a Falen

- **%C/A nëmmen bei der leschter Liwwerung moossen:** de Manipulatiounsvektor am Häerz vun dësem Thema. Eng Equipe kann en héije Final-Stuf-%C/A rapportéieren, während fréier Stadien roueg Nacharbecht produzéieren, déi gefixt gëtt, ier iergendeen se moosst, wat de ganze Wäertstroum gesonder ausgesi léisst, wéi en ass. De Guardrail ass, %C/A multiplikativ iwwer all Stuf opzerullen, d'Rolled-Throughput-Yield-Berechnung, an all Stuf seng Definitioun vu "komplett an genau" periodesch ze auditéieren, sou datt se sech net roueg mat der Zäit verschmuelt.
- **Unhuelen, dem Buch seng Cycle Time an dem Lean seng klassesch CT bedeiten exakt dat selwecht:** produzéiert reell cross-funktionell Verwirrung, wann déi zwee Wortschätz ouni dokumentéiert Mapping openeen trëffen.
- **Takt Time aus der aktueller Kapazitéit amplaz aus der reeller Clientsnofro setzen:** verfehlt den Zweck vun der Metrik, déi eng Lück tëscht Nofro a Kapazitéit opdeckt, net bestätegt, wéi eng Tempo schonn existéiert.
- **Klassesch Lean-Metriken als iwwerholl behandelen, soubal e softwarespezifesche Kader adoptéiert ass:** verwerft eng glafwierdeg, evidenzbaséiert Bréck zu Prozessverbesserungs-Expertise, déi scho an der Organisatioun existéiere kann.
- **E bestoend Lean-Six-Sigma-Programm anzwousch anescht an der Organisatioun ignoréieren:** verléiert Finanzéierung, Expertise an institutionell Glafwierdegkeet, déi d'Ëmrahmung vun de Liwwermetriken a gedeelter Sprooch fräisetze kéint.
- **%C/A ouni Paarung géint Flow Velocity rapportéieren:** erlaabt eng klammend Throughput-Zuel, eng klammend Nacharbecht-Taux ze verstoppen, déi selwecht Guardrail-Lück, géint déi dëst Buch duerchgängeg warnt.

## Reifegradmodell

- **Niveau 1, Ufank:** Keng vun de fënnef klasseschen Lean-Metriken gëtt berechent; d'Liwwerung gëtt ouni Referenz zu Lead Time, Process Time oder %C/A diskutéiert.
- **Niveau 2, Entwécklung:** Lead Time a Cycle Time ginn informell verfollegt, mä Process Time, %C/A an Takt Time ginn net berechent, an et gëtt keng Mapping zum Wortschatz vum Buch.
- **Niveau 3, Standardiséierung:** All fënnef klassesch Metriken ginn konsequent berechent, an d'Mapping zum Flow- a Cycle-Time-Wortschatz vum Buch ass an enger gedeelter Metriken-Charta dokumentéiert.
- **Niveau 4, Management:** De Rolled Throughput Yield gëtt iwwer all Stuf vum Wäertstroum berechent, an d'Takt Time gëtt mat der gemoossener Cycle Time verglach, fir Kapazitéitslécken explizit ze quantifizéieren.
- **Niveau 5, Orchestratioun:** D'Organisatioun huet hir Softwareliwwermetriken mat engem bestoende Lean- oder Six-Sigma-Programm anzwousch anescht am Geschäft verbonnen, a kann op spezifesch Investitiouns- oder Prozessentscheedunge weisen, déi gemaach goufen, well de gedeelte Wortschatz eng Erkenntnis fir en net-Engineering-Publikum handlungsfäeg gemaach huet.

## Iddie fir d'Diskussioun

1. Kéinte mir Lead Time, Process Time, Cycle Time, %C/A an Takt Time fir eise Wäertstroum haut berechnen?
2. Wat wier eise Rolled Throughput Yield, wa mir de %C/A vun all Stuf zesummen multiplizéieren?
3. Féiert eis Organisatioun scho e Lean- oder Six-Sigma-Programm, mat deem mir Engineering-Metriken ni verbonnen hunn?
4. Wéi vergläicht sech eis gemoossene Cycle Time mat eiser Takt Time, berechent aus reeller Clientsnofro?

## Wichtegst Erkenntnisser

- Déi fënnef klassesch Lean-Metriken, **Lead Time, Process Time, Cycle Time, Percent Complete and Accurate an Takt Time**, datéieren virun der Software a bleiwen de gemeinsame Wortschatz vu Lean-Six-Sigma-gebilte Stakeholder.
- Dem Buch seng eege **Flow Time a Cycle Time mappen op, sinn awer net identesch mat**, dem Lean seng Lead Time a klassescher CT; dokumentéiert d'Mapping explizit, fir cross-funktionell Verwirrung ze vermeiden.
- Dem Thema säi zentrale Manipulatiounsvektor ass **%C/A nëmmen bei der leschter Liwwerung ze moossen**; de Guardrail ass, en multiplikativ iwwer all Stuf als Rolled Throughput Yield opzerullen.
- **Takt Time rahmt d'Kapazitéit ëm déi reell Clientsnofro**, net dat bestoend Tempo, a paart direkt mat der Auslaaschtung (Thema 2.7) a mam Flow Load (Thema 2.4).
- D'Softwareliwwerung a klasseschen Lean-Begrëffer ze rahmen ass dacks dee schnellste Wee, fir sech mat **bestoender Prozessverbesserungs-Expertise a Finanzéierung** ze verbannen, déi scho an enger grousser Organisatioun präsent ass.

## Referenzen a weiderféierend Lektür

- Rother, Mike, and John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., and Daniel T. Jones. *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, and Daniel Roos. *The Machine That Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill, 2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988.
