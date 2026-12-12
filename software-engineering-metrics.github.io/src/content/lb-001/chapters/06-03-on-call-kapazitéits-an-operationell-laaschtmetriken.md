# 6.3 On-Call-, Kapazitéits- an operationell Laaschtmetriken

## Iwwerbléck a Motivatioun

D'Zouverlässegkeet, déi Thema 6.1 aféiert huet, an d'Incident-Äntwert, déi Thema 6.2 gemooss huet, hänken allen zwee vun engem mënschleche System of, dat dëst Thema direkt moosst: d'On-Call-Rotatioun, d'Ingenieuren, déi e Pager droen a reagéieren, wann eppes futti geet, an d'Infrastrukturkapazitéit, déi bestëmmt, wéi vill Laascht e System ophuele kann, ier en iwwerhaapt ufänkt futti ze goen. Eng Organisatioun ka exzellent SLOs, gutt designt Error Budgets an eng wierklech blameless Incident-Kultur hunn, a bréngt hir On-Call-Ingenieuren trotzdem duerch eng net nohalteg Laascht an de Burnout, wat schlussendlech genau déi Zouverlässegkeet degradéiert, déi dës aner Praktike schütze sollen.

Dëst Thema behandelt operationell Laascht als eege Metrikfamill, direkt verbonnen mat der Moossung vu Wuelbefannen an [Burnout](https://en.wikipedia.org/wiki/Occupational_burnout) aus dem Thema 3.2, awer spezifesch fir de besonnesche, akuten Stress, e Pager ze droen: ënnerbrachene Schlof, déi psychologesch Käschte vum On-Call-Sinn, och wann näischt geschitt, an déi kumulativ Belaaschtung duerch heefeg, schlecht verdeelt Incident-Laascht. Eng Organisatioun, déi d'Zouverlässegkeet vun hire Systemer akribesch moosst, awer ni d'Nohaltegkeet vun de Mënschen, déi dës Systemer zouverlässeg halen, moosst nëmmen dat hallt Bild, an déi onmoossen Hallschent tendéiert, schlussendlech als Attrition, als degradéiert Qualitéit vun der Incident-Äntwert vun erschöpften Responder oder als allen zwee opzedauchen.

Fir grouss Equipë verroden On-Call- a Kapazitéitsmetriken Problemer bei der Laaschtverdeelung, déi dem Thema 3.5 seng Bedenke vu Wëssenskonzentratioun spigelen: eng kleng Zuel vun Ingenieuren absorbéiert en onproportionalen Undeel vun de Pages, dacks genau déi erfahrentste Leit, well se Incidenter am séierste léise kënnen, wat gläichzäiteg e Burnout-Risiko an e Bus-Faktor-Risiko schaaft. Entreprisen a Regierungsorganisatiounen, déi ronderëm d'Auer kritesch Servicer bedreiwen, hänke vun de Metriken vun dësem Thema of, fir On-Call-Rotatioune nohalteg ze besetzen, amplaz déi richteg Käschte just duerch Attrition ze entdecken.

## Grondprinzipien

- **On-Call-Laascht ass eng moossbar, handhabbar Ressource,** keng onvermeidbar, onbegrenzt Belaaschtung, déi Ingenieuren einfach absorbéiere mussen.
- **Page-Frequenz an Page-Verdeelung sinn allen zwee wichteg.** E Team-wäite Moyenne ka schwéier Konzentratioun op eng kleng Zuel vun Eenzelen verstoppen.
- **Ënnerbriechung wärend dem On-Call huet Käschten, och wann tatsächlech kee Incident geschitt,** dat psychologescht Gewiicht, erreechbar a verantwortlech ze sinn.
- **Kapazitéitsplanung an On-Call-Laascht sinn verbonnen.** Ënnerdimensionéiert Infrastruktur generéiert méi Pages, wat d'On-Call-Belaaschtung direkt erhéicht.
- **E nohaltege On-Call-System schützt d'Zouverlässegkeet selwer,** well erschöpfte Responder wärend Incidenter méi lues, méi feelerhaft Entscheedunge treffen.

## Recommandatiounen

### Page-Frequenz a -Verdeelung verfollegen, net nëmmen e Moyenne um Teamniveau

Moosst, wéi vill Pages all eenzelen On-Call-Ingenieur kritt, net nëmmen e Team-wäite Moyenne, dee schwéier Konzentratioun verstoppe ka. Ähnlech wéi dem Thema 3.5 säi Bus-Faktor an dem Thema 2.9 seng Reviewer-Laascht konzentréiert sech On-Call-Laascht dacks op eng kleng Zuel vun erfahrene Leit, déi Incidenter am séierste léise kënnen, genau dat Muster, dat souwuel Burnout-Risiko wéi och e geféierleche eenzege Feelerpunkt schaaft. Rebalancéiert Rotatioune bewosst, wann dës Konzentratioun opdaucht.

### Déi psychologesch Käschte vum On-Call-Sinn moossen, net nëmmen déi aktiv Incident-Zäit

On-Call ze sinn huet reell Käschten, och während enger Schicht mat null tatsächleche Pages: reduzéiert Schlofqualitéit duerch d'Erwaardung vun enger méiglecher Ënnerbriechung, agschränkt perséinlech Aktivitéiten an den niddregen Stress vun der lafender Verantwortung. Erfaasst dat, wou machbar, duerch Ëmfrodonnéeën (Thema 3.7) spezifesch iwwer d'On-Call-Erfahrung, getrennt vun allgemenger Zefriddenheet, well eng Equipe vernünfteg allgemeng Zefriddenheet mellen ka, während On-Call spezifesch roueg d'Wuelbefannen erodéiert.

### Explizit Limitte fir nohalteg On-Call-Frequenz setzen

Etabléiert eng maximal vernünfteg Frequenz dofir, wéi dacks all eenzelen On-Call sinn soll, normalerweis net méi wéi eng Woch vu véier oder fënnef, a verfollegt déi tatsächlech Rotatiounsfrequenz géint dës Limitt. Eng Rotatioun, déi technesch genuch Leit opgelëscht huet, awer effektiv wéinst Kompetenzlücken oder Verfügbarkeetsbeschränkungen op zwee oder dräi dovun ofhänkt, erfëllt d'Limitt tatsächlech net, egal wat den nominale Plang weist.

### Kapazitéitsplanung direkt mat der On-Call-Laascht verbannen

Ënnerdimensionéiert Infrastruktur, net genuch Spillraum fir Traffic-Spëtzen, inadäquat Auto-Scaling-Konfiguratioun, generéiert per Definitioun méi Pages, wat d'On-Call-Belaaschtung direkt erhéicht. Verfollegt d'Auslaaschtung vun der Infrastrukturkapazitéit a korreléiert se mat der Page-Frequenz: e Service, deen regelméisseg no un senger Kapazitéitsgrenz leeft an en onproportionalen Undeel vu Pages generéiert, ass e direkt, quantifizéierbart Argument fir Kapazitéitsinvestitioun, net nëmmen eng vague operationell Reklamatioun.

### On-Call-Metriken benotzen, fir Staffing- an Astellungsentscheedungen z'informéieren, net fir individuell Evaluatioun

Aggregéiert On-Call-Laaschtdonnéeën um Teamniveau, fir de Fall fir zousätzlech Headcount, besser Tooling zur Reduktioun vu Falsch-Positiv-Pages oder architektonesch Investitioun zur Reduktioun vun der wierklecher Incident-Frequenz ze maachen. Follegt dem Buch seng konsequent Orientéierung fir all Metrik, déi Eenzel direkt beréiert (Thema 1.2, Thema 3.4), a benotzt ni individuell Page-Äntwertmetriken, fir d'Leeschtung vun engem spezifeschen Ingenieur ze evaluéieren; d'Zil ass nohaltegt Staffing an Systemdesign, keng individuell Punktzielung.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Keng formell On-Call-Laaschtverfollegung | Keen Opwand | Burnout-Risiko a Bus-Faktor-Konzentratioun bleiwen onsiichtbar, bis se als Attrition opdauchen |
| Nëmmen Team-Moyenne vun der Page-Frequenz | Einfach ze berechnen | Verstoppt schwéier individuell Konzentratioun |
| Verfollegung vun der individueller Page-Verdeelung | Weist Konzentratioun a Burnout-Risiko direkt | Brauch Suergfalt, fir nëmmen aggregéiert, ni fir individuell Evaluatioun benotzt ze ginn |
| Kapazitéitsinvestitioun fir de Page-Volumen un der Quell ze reduzéieren | Adresséiert d'Wuerzelursaach, reduzéiert d'Belaaschtung nohalteg | Brauch Virauss-Infrastrukturinvestitioun |

D'zentral Spannung ass **Akzeptanz versus Investitioun**. Et ass einfach, e héije Page-Volumen als déi onvermeidbar Käschte vum Bedreiwe vun engem zouverléissege Service ze behandelen an On-Call-Ingenieuren ze froen, en ze absorbéieren, mä dës Akzeptanz kascht d'Organisatioun schlussendlech duerch Attrition a degradéiert Qualitéit vun der Incident-Äntwert vun erschöpften Responder. Léist d'Spannung, andeems Dir erhéicht On-Call-Laascht als Signal behandelt, dat wierklech Investitioun verlaangt, Kapazitéitsverbesserungen, besser Alerting zur Reduktioun vu Falsch-Positiven, erweidert Rotatiounsbesetzung, amplaz als onvermeidbar Belaaschtung, déi ee einfach onbestëmmt ausstoe muss.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wéi ass eis tatsächlech Page-Verdeelung iwwer d'Eenzel an der Rotatioun, net nëmmen de Team-Moyenne?** Zitt déi richteg, individuell Donnéeën; e vernünfteg ausgesinn Team-Moyenne ka een oder zwee Leit verstoppen, déi en dramatesch onproportionalen Undeel absorbéieren.

2. **Hu mir jee déi psychologesch Käschte vum On-Call-Sinn getrennt vun allgemenger Zefriddenheet gemooss?** Wann net, diskutéiert, ob eng dedizéiert, kuerz Ëmfroffro spezifesch iwwer d'On-Call-Erfahrung eppes opdecke géif, wat eis allgemeng Zefriddenheetsëmfro (Thema 3.2) aktuell verpasst.

3. **Reflektéiert eisen nominale On-Call-Rotatiounsplang d'Realitéit, oder hänkt hie effektiv nëmmen vun zwee oder dräi Leit of, wéinst Kompetenzlücken oder Verfügbarkeet?** Sidd éierlech doriwwer; e Plang, dee aacht Nimm opléscht, awer effektiv vun zwee ofhänkt, erfëllt keng vernünfteg Nohaltegkeetslimitt.

4. **Wéi eng vun eise Servicer generéiert en onproportionalen Undeel vu Pages am Verhältnes zu hirem Kapazitéitsspillraum, an géif zousätzlech Infrastrukturinvestitioun dës Laascht direkt reduzéieren?** Cross-referenzéiert Page-Frequenz explizit mat Kapazitéitsauslaaschtungsdonnéeën, fir dëse Fall mat reelle Beweiser opzebauen.

5. **Goufen On-Call-Laaschtdonnéeën jee, och informell, benotzt, fir d'Leeschtung vun engem Eenzelen ze evaluéieren, amplaz Staffing- an Architekturentscheedungen z'informéieren?** Dat riskéiert déiselwecht Falle vun der individueller Evaluatioun, viru där Thema 3.4 bei Aktivitéitsdonnéeë warnt, hei op operationell Laascht ugewannt.

6. **Wat géif et eis kaschten, eisen am meeschte gepagten On-Call-Ingenieur duerch Burnout oder Attrition ze verléieren, a wéi vergläicht sech dat mat de Käschte vum Rebalancéiere vun der Rotatioun oder Investitioun an Wuerzelursaach-Fixer elo?** Dësen konkrete Verglach mécht dacks e méi staarke Fall fir proaktiv Investitioun wéi en abstrakten Appell un Nohaltegkeet eleng.

## Sekteure-Perspektiv

**Startup.** On-Call ass dacks informell a gezwongenermoossen op d'Grënner oder e klengt fréit Engineering-Team konzentréiert. D'Risiko ass, en net nohaltegt Tempo fréi ze normaliséieren, ier bewosst Rotatiounsdesign jee berécksiichtegt gouf, wat vill méi schwéier z'ënnerhuelen ass, soubal et zur Standarderwaardung fir spéider nei Matarbechter ginn ass.

**Kleng Entreprise.** E einfachen, expliziten Rotatiounsplang mat enger kloerer Nohaltegkeetslimitt (zum Beispill net méi wéi eng Woch vu véier) ass och ouni dedizéiert On-Call-Tooling erreechbar. Déi Haaptdisziplin ass einfach, d'Rotatioun a seng Fairness siichtbar an explizit ze maachen, amplaz et als informell, net ausgeschwate Arrangement ze loossen.

**Grouss Entreprise.** Page-Verdeelungskonzentratioun a seng assoziéiert Burnout- a Bus-Faktor-Risike skaléiere hei schlecht, well méi Servicer a méi Komplexitéit allgemeng méi potenziell Pages bedeiten, an Expertisekonzentratioun de Problem verstäerkt. Investéiert an individuell Laaschtverfollegung (nëmmen aggregéiert fir Staffing-Entscheedunge benotzt), Kapazitéitsinvestitioun zur Reduktioun vum Page-Volumen un der Quell a bewosst Rotatiounsrebalancéierung.

**Ëffentlech Verwaltung.** Kritesch ëffentlech Infrastruktur brauch dacks ronderëm d'Auer On-Call-Ofdeckung mat reelle Konsequenzen, wann d'Äntwert verspéit ass, wat souwuel d'Wichtegkeet vu nohaltegem Staffing wéi och d'Schwieregkeet erhéicht, et ënner typesche Headcount-Beschränkungen am ëffentleche Sekteur z'erreechen. Benotzt On-Call-Laaschtdonnéeën explizit an direkt, fir Staffing-Ufroen ze justifizéieren, an ramt nohalteg On-Call-Kapazitéit als direkt, quantifizéierbar Zouverlässegkeetsvirgab amplaz als diskretionär Staffing-Präferenz.

## Beispiller

**Grouss Entreprise.** Eng Cloud-Infrastrukturfirma huet festgestallt, nodeems se fir déi éischte Kéier individuell Page-Donnéeë gezunn huet, datt zwee Senior-Ingenieuren aus enger On-Call-Rotatioun mat fofzéng Leit perséinlech iwwer 60 % vun alle Pages am Virjoer behandelt haten, souwuel well se am séierste beim Léise vu komplexen Incidenter waren, wéi och well aner Rotatiounsmemberen geléiert haten, sech informell op si ze verloossen, amplaz selwer eng Léisung ze probéieren. Allen zwee Ingenieuren hunn bedeitend Burnout-Symptomer an der Wuelbefannensëmfro vun der Firma (Thema 3.2) gemellt, ouni datt d'Direktioun dëst Ëmfroesignal virdru mat de spezifeschen, quantifizéierbaren On-Call-Konzentratiounsdonnéeë verbonnen hat. Eng bewosst Rebalancéierungsmoossnam, dorënner geziilt Training, fir d'Léisungsselbstvertrauen iwwer déi méi breet Rotatioun opzebauen, an eng formell Limitt, wéi vill openeen folgend Pages enger eenzeler Persoun zougewise ginn dierfen, huet den Undeel vun deenen zwee Ingenieuren bannent sechs Méint op ënner 25 % reduzéiert, mat enger entspriechender Verbesserung vun hirem gemellte Wuelbefannen.

**Ëffentlech Verwaltung.** D'On-Call-Engineeringequipe vun engem regionale Waasserversuergungsbetrib huet mat enger nominaler Véier-Persounen-Rotatioun fir d'Iwwerwaachung vun der kritescher Infrastruktur geschafft, awer Kapazitéitsauslaaschtungsdonnéeë hunn opgedeckt, datt eng spezifesch alternd Pompstatioun, déi konsequent no un hirer operationeller Grenz geloof ass, bal d'Hallschent vun alle Pages iwwer déi ganz Rotatioun generéiert huet. E Kapazitéitsupgrade vun där eenzeger Pompstatioun, direkt finanzéiert mat der Korrelatioun tëscht Page-Frequenz a Kapazitéit als konkreten Ënnerstëtzungsbeweis am Budgetufro, huet den organisatiounswäite Page-Volumen am folgende Joer ëm ongeféier 40 % reduzéiert, wat gewisen huet, datt d'On-Call-Belaaschtung wesentlech e verkleedtent Kapazitéitsproblem war, a keng reng Staffing- oder Prozessproblematik.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vum bewosste Management vun On-Call- a Kapazitéitslaascht ass vermidden Attrition a vermidde Zouverlässegkeetsdegradatioun duerch erschöpft Responder, déi méi lues, méi feelerhaft Entscheedunge treffen. D'Beispill vun der Cloud-Infrastrukturfirma hei driwwer weist dat zesummesetzend Risiko direkt: onmanagéiert Konzentratioun huet gläichzäiteg Burnout- a Bus-Faktor-Exposition geschaaft, déi eng einfach, donnéegeleet Rebalancéierungsmoossnam zu bescheidene Käschte geléist huet, am Verglach zum Risiko, een vun deenen zwee Senior-Ingenieuren un Attrition ze verléieren.

D'Gesamtbesëtzkäschte (TCO) enthalen d'Instrumentéierung, fir d'individuell Page-Verdeelung ze verfollegen (suergfälteg benotzt, nëmmen aggregéiert) a, wou indizéiert, wierklech Kapazitéitsinvestitioun, fir de Page-Volumen un der Quell ze reduzéieren. D'Beispill vum Waasserversuergungsbetrib weist, datt dës Investitioun sech direkt a moossbar rentéiere kann, well e eenzege, gutt geziilte Kapazitéitsfix d'organisatiounswäit operationell Belaaschtung wesentlech reduzéiert huet.

## Anti-Musteren a Falen

- **Nëmmen e Team-wäite Moyenne vun der Page-Zuel verfollegen:** verstoppt schwéier individuell Konzentratioun, déi souwuel Burnout- wéi Bus-Faktor-Risiko dreift.
- **E nominale Rotatiounsplang als Reflektioun vun der Realitéit behandelen:** e Plang, deen effektiv vun zwee oder dräi Leit ofhänkt, ass net nohalteg, egal wéi vill Nimm opgelëscht sinn.
- **Individuell Page-Äntwertdonnéeë benotzen, fir Leeschtung ze evaluéieren:** widderhëlt d'Falle vun der individueller Evaluatioun, viru där dëst Buch duerchgängeg warnt, hei op operationell Laascht ugewannt.
- **E héijen Page-Volumen als onvermeidbar Käschte vun der Zouverlässegkeet akzeptéieren, amplaz d'Kapazitéit als Wuerzelursaach z'ënnersichen:** verpasst e dacks verfügbare, direkte Fix.
- **On-Call-Laaschtdonnéeën ni mat Wuelbefannensëmfrodonnéeë verbannen:** verpasst d'Chance, e verstäerkend Burnout-Risiko z'identifizéieren an drop ze handelen, ier en als Attrition opdaucht.
- **Déi psychologesch Käschte vum On-Call-Sinn mat null tatsächleche Pages ignoréieren:** ënnerschätzt déi richteg Belaaschtung vun enger Rotatioun.

## Reifegradmodell

- **Niveau 1, Ufank:** On-Call-Laascht gëtt guer net verfollegt, oder nëmmen als Team-wäite Moyenne, deen individuell Konzentratioun verstoppt.
- **Niveau 2, Entwécklung:** E puer individuell Page-Donnéeë existéieren, mä si sinn net mat Wuelbefannensëmfrodonnéeë oder Kapazitéitsinvestitiounsentscheedunge verbonnen.
- **Niveau 3, Standardiséierung:** Individuell Page-Verdeelung a Kapazitéitsauslaaschtungskorrelatioun ginn konsequent verfollegt, mat expliziten Nohaltegkeetslimitte fir d'Rotatiounsfrequenz.
- **Niveau 4, Management:** On-Call-Laaschtdonnéeën ginn aktiv benotzt, fir Kapazitéitsinvestitioun a Rotatiounsrebalancéierung ze dreiwen, explizit mat Wuelbefannensëmfrosignaler verbonnen.
- **Niveau 5, Orchestratioun:** D'Organisatioun kann op spezifesch, moossbar Verbesserungen souwuel bei operationeller Laascht wéi och bei Wuelbefannen duerch geziilt Kapazitéitsinvestitioun a Rotatiounsredesign weisen, an nohalteg On-Call-Besetzung ass en Routine-, gutt justifizéierten Input fir Headcount- an Infrastrukturplanung.

## Iddie fir d'Diskussioun

1. Wéi gesäit eis tatsächlech, individuell Page-Verdeelung am Moment aus?
2. Reflektéiert eisen nominale Rotatiounsplang, wien tatsächlech déi meescht Incidenter léist?
3. Wéi eng eenzeg Kapazitéitsinvestitioun géif eise aktuelle Page-Volumen am meeschten reduzéieren?
4. Hu mir jee On-Call-Laaschtdonnéeën mat Wuelbefannensëmfrosignaler verbonnen?
5. Wat géif et eis kaschten, eisen am meeschte gepagten Ingenieur duerch Burnout ze verléieren?

## Wichtegst Erkenntnisser

- On-Call-Laascht ass eng **moossbar, handhabbar Ressource**; verfollegt déi individuell Verdeelung, net nëmmen e Team-wäite Moyenne, deen schwéier Konzentratioun verstoppe ka.
- On-Call ze sinn huet **psychologesch Käschte, och mat null tatsächleche Pages**; moosst dat getrennt vun allgemenger Zefriddenheet.
- **Kapazitéitsplanung an On-Call-Laascht si direkt verbonnen**; ënnerdimensionéiert Infrastruktur generéiert méi Pages a méi Belaaschtung.
- Benotzt On-Call-Donnéeën fir **Staffing- a Kapazitéitsentscheedungen**, ni fir individuell Leeschtungsevaluatioun.
- E nohaltegt On-Call-System **schützt d'Zouverlässegkeet selwer**, well erschöpfte Responder méi lues, méi feelerhaft Entscheedunge treffen.

## Referenzen a weiderféierend Lektür

- *Site Reliability Engineering: How Google Runs Production Systems*, vum Betsy Beyer, Chris Jones, Jennifer Petoff a Niall Richard Murphy (Hrsg.) (On-Call-Praxis an nohalteg operationell Laascht).
- *The Site Reliability Workbook*, vum Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara a Stephen Thorne (Hrsg.) (praktesch Orientéierung zum Design vun On-Call-Rotatiounen).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, vum Christina Maslach a Michael P. Leiter (organisatoresch Ursaachen an Interventioune bei Burnout, anwendbar op On-Call-Stress).
- *Seeking SRE: Conversations About Running Production Systems at Scale*, erausgi vum David N. Blank-Edelman (Praktikerperspektiven zu nohaltege Operatiounspraxis).
