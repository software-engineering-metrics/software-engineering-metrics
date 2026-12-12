# 3.4 Aktivitéitsmetriken an hir Limiten

## Iwwerbléck a Motivatioun

**Aktivitéit** (Activity), dat A am SPACE (Thema 3.1), zielt de Volumen vun der Engineering-Aarbecht, deen aus Systemtelemetrie observéierbar ass: Commits, opgemaachte Pull Requests, geännert Codezeilen, hannerlooss Code-Review-Kommentaren. Et ass déi SPACE-Dimensioun, déi am einfachste ze moossen ass, well all eenzelen dovun Eventer schonn automatesch vun den Tools protokolléiert gëtt, déi Engineering-Equipë deeglech benotzen, an genee dës Moossleichtegkeet mécht dës Dimensioun zu där, déi am geféierlechsten ass, fir se ze iwwergewichten. Aktivitéit ass e reellt, legitimt Signal, wann et virsiichteg benotzt gëtt. Als eleng stoend Produktivitéitsproxy ass et déi eenzeg am meeschte manipuléiert, am meeschte irreféierend Metrikfamill an der ganzer Geschicht vun der [Softwareentwécklungs](https://en.wikipedia.org/wiki/Software_engineering)-Moossung.

Dat Kärproblem ass, datt Aktivitéit Bewegung moosst, net Wäert. Eng Commit-Zuel ënnerscheet net tëscht engem Commit, deen e schwéiert Problem elegant geléist huet, an engem Commit, deen eng sënnvoll Ännerung a fënnef opgedeelt huet, fir méi produktiv auszegesinn (dem Thema 1.2 seng Substitutiounsmanipulatioun, direkt op dës Metrikfamill ugewannt). Geännert Codezeilen belounen Wuertreichtum iwwer déi vill wäertvoll Fäegkeet, onnéidege Code ze läschen. E Ingenieur, deen e ganzen Dag a déiwem, ongestéiertem Nodenke verbréngt, ier hie zéng elegant, gutt getest Zeilen schreift, gesäit no dëse Metriken manner "aktiv" aus wéi een, deen all zwanzeg Minutten flaach, net iwwerpréift Ännerungen commit, och wann deen éischten dacks vill méi reellen Wäert produzéiert.

Fir grouss Equipë ass d'Versuchung, Aktivitéitsmetriken fir individuell Evaluatioun ze benotzen, konstant a gutt dokumentéiert, well Aktivitéit liicht enger spezifescher Persoun zouzeuerdnen an automatesch ze berechnen ass, am Géigesaz zu de méi schwéieren, méi éierleche Signaler an den anere SPACE-Dimensiounen. Dëst Thema existéiert spezifesch, fir dës Versuchung ze benennen an Equipë Sprooch a Beweiser ze ginn, fir hir ze widderstoen, well soubal eng Organisatioun ufänkt, Ingenieuren eenzel no Commit-Zuel oder Codezeilen ze klasséieren, ass de Schued u Zesummenaarbecht, Codequalitéit a Moral gutt dokumentéiert a schwéier ëmzekéieren.

## Grondprinzipien

- **Aktivitéit moosst Bewegung, net Wäert.** Et ass e legitimt kontextuellt Signal, ni e eleng stoend Produktivitéitsproxy.
- **Dëst ass déi historesch am meeschte mëssbraucht Metrikfamill an der Software-Engineering-Moossung.** Behandelt dës Geschicht als Warnung, net als Zoufall.
- **Individuell Aktivitéitsranglëschte si bal ëmmer schiedlech.** Si schueden der Zesummenaarbecht, belounen siichtbar Beschäftegung a invitéieren bal direkt zu Manipulatioun.
- **Aktivitéitsdonnéeë si am nëtzlechsten aggregéiert, als Kontext fir aner Dimensiounen,** net als onofhängegt Signal iwwer eng eenzel Persoun oder Equipe.
- **Déif, wäertvoll Aarbecht gesäit op engem Aktivitéits-Dashboard dacks roueg aus.** D'Metrikfamill ass strukturell géint genee déi Aart vum Denken verzerrt, déi déi beschte Engineering-Resultater produzéiert.

## Recommandatiounen

### Eenzel ni no rauen Aktivitéitszuelen klasséieren oder evaluéieren

Dat ass déi eenzeg schwéierst, wichtegst Regel an dësem Thema. Commit-Zuel, Codezeilen a Pull-Request-Zuel sollten ni an enger individueller Leeschtungsiwwerpréifung, enger vergläichender Ranglëscht oder iergendengem Kontext optauchen, wou d'Bezuelung, de Stand oder de Ruff vun engem Ingenieur vun der Zuel hänkt. Dat follegt direkt aus dem Thema 1.2 sengem Usporn-Expositiounsprinzip: am Moment, wou Aktivitéit zu enger incentiviséierter individueller Metrik gëtt, follegt Manipulatioun bal direkt, an dat resultéierend Verhalen, Commits opzepolstere, Ännerungen trivial opzedeelen, déif, onglamourös Aarbecht ze vermeiden, déi wéineg siichtbar Eventer produzéiert, schued der Organisatioun aktiv.

### Aktivitéitsdonnéeën aggregéiert benotzen, als Kontext, net als Uerteel

Aktivitéitsdonnéeë ginn wierklech nëtzlech, wa se um Equipeniveau aggregéiert an niewent den aneren SPACE-Dimensioune gelies ginn: e schaarfen Ofsénke vun der Aktivitéit um Equipeniveau, deen mat engem Ustig vun der Zefriddenheet zesummefält, kéint weisen, datt d'Equipe endlech Loft hat, déif nozedenken an technesch Scholden ofzebauen, e positivt Muster, kee negativt. Isoléiert gelies gesäit dee selwechte Ofsénke alarméierend aus. De Kontext vun den aneren Dimensiounen ass dat, wat Aktivitéitsdonnéeën interpretéierbar amplaz irreféierend mécht.

### Qualitéitsnoh Aktivitéitssignaler dem rauen Volumen virzéien

Wou Aktivitéitsdonnéeë iwwerhaapt nëtzlech sinn, bevorzugt Signaler, déi fir Qualitéit ugepasst sinn, géintiwwer rauen Zuelen: Pull-Request-Gréisst am Verhältnes zur Review-Déift (Thema 2.9), oder d'Verhältnes vun neiem Code zu geläschtem Code, dat verrode ka, ob eng Equipe Komplexitéit ophäuft oder aktiv vereinfacht. Dës ugepasste Signaler si weider Aktivitéitsdimensiounsdonnéeën, widderstoen awer der gréisster Manipulatioun, zu där rau Zuelen invitéieren.

### Speziell op de Substitutiounsmanipulatiounsmuster an Aktivitéitsdonnéeë oppassen

Deen heefegste Wee, wéi Aktivitéitsmetriken manipuléiert ginn, ass genee dem Thema 1.2 säi Substitutiounsmuster: wierklech sënnvoll Aarbecht an vill kleng, trivial Eventer opzedeelen, fir eng Zuel opzeblosen. Wann d'Commit- oder Pull-Request-Frequenz klëmmt, während d'zougrondeliggend Komplexitéit oder Gréisst vun den Ännerunge staark fält, ënnersicht, ier Dir eng reell Produktivitéitsverbesserung gutschreift, mat där selwechter diagnostescher Disziplin, déi Thema 2.10 fir d'Deployment-Frequenz recommandéiert.

### Aktivitéitstheater explizit benennen an decouragéieren

**Aktivitéitstheater** (Activity theater) ass Aarbecht, déi bewosst oder onbewosst haaptsächlech gemaach gëtt, well se siichtbar a zielbar ass, net well se wäertvoll ass: dacks kleng Commits, opfälleg Aktivitéit spéit owes oder siichtbar Beschäftegung a gedeelte Kanäl. Dëst Muster dem Team géintiwwer explizit ze benennen an transparent ze sinn, datt d'Direktioun rau Aktivitéit net benotzt, fir Bäitrag ze beuerteelen, hëlt vill vum Usporn ewech, datt et iwwerhaapt geschitt.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Individuell Aktivitéitsranglëscht | Einfach, liicht ze berechnen, fillt sech direkt handlungsfäeg un | Bal direkt manipuléiert; schued der Zesummenaarbecht a der Moral; moosst dat Falscht |
| Guer keng Aktivitéitsmoossung | Vermeit d'Mëssbrauchsrisiko komplett | Verléiert wierklech nëtzlecht kontextuellt Signal fir Equipeniveau-Mustererkennung |
| Equipeniveau-Aggregataktivitéit, am Kontext gelies | Gëtt nëtzlechen Kontext ouni individuell Risiko | Brauch Disziplin, fir niewent aneren Dimensiounen amplaz isoléiert interpretéiert ze ginn |
| Qualitéitsugepasst Aktivitéitssignaler | Widdersteet der gréisster Manipulatioun duerch rau Zuelen | Méi komplex ze berechnen an z'erklären wéi eng einfach Zuel |

D'zentral Spannung ass **Nëtzlechkeet versus Mëssbrauchsrisiko**. Aktivitéitsdonnéeë, virsiichteg aggregéiert a am Kontext gelies, si wierklech nëtzlech, fir Muster wéi en net nohaltege Tempo oder eng Equipe ze erkennen, déi roueg Plaz fir technesch Scholden fënnt. Déiselwecht Donnéeën, als individuell Scorecard benotzt, si bal uniform schiedlech. Léist d'Spannung net doduerch, datt Dir Aktivitéitsdonnéeë komplett vermeit, mä andeems Dir eng haart organisatoresch Regel géint d'individuell Notzung opbaut, wärend Dir duerchduechte, kontextualiséiert Equipeniveau-Notzung erlaabt an souguer encouragéiert.

## Froen fir mat Ärem Team ze diskutéieren

1. **Gouf jee een an eiser Organisatioun, formell oder informell, mat enger rauer Aktivitéitszuel wéi Commits oder Codezeilen evaluéiert?** Freet dat direkt a sidd op eng onbequem, mä néideg Äntwert virbereet; dëse Mëssbrauch geschitt dacks roueg, duerch eng niewebäi Bemierkung vun engem Manager, ouni jee offiziell Politik ze ginn.

2. **Wéi géif Aktivitéitstheater spezifesch an eisem Team ausgesinn, a hu mir Zeechen dovunner gesinn?** Déi spezifesch, plausibel Form ze benennen, déi dëst Muster an Ärem eegenen Team kéint huelen, mécht et vill méi einfach, et z'erkennen, wann et ufänkt ze geschéien.

3. **Wann eis Equipeniveau-Aktivitéitsdonnéeë sech beweegen, interpretéiere mir se niewent den aneren SPACE-Dimensiounen, oder isoléiert?** E Réckgang vun der Aktivitéit isoléiert gelies gesäit besuergniserregend aus; deeselwechte Réckgang niewent enger Zefriddenheets- oder Leeschtungsverbesserung gelies ka wéi e wierklech positivt Muster ausgesinn. Kontrolléiert Är tatsächlech Review-Praxis géint dës Ënnerscheedung.

4. **Hu mir jee en Ustig vun der Commit- oder Pull-Request-Frequenz gesinn, begleet vun enger schrumpelender duerchschnëttlecher Ännerungsgréisst, déi triviale Opdeelung amplaz reellen Produktivitéitsgewënn suggeréiert?** Zitt reell Donnéeën a kontrolléiert op dëst spezifescht Substitutiounsmanipulatiounsmuster.

5. **Wéi schwätze mir aktuell iwwer "wien dee meeschte bäidréit" an eisem Team, a stëtzt sech dëse Gespréich implizit op Aktivitéitsdonnéeë, och ouni formell Metrik?** Informell, ongemoossene Biais Richtung siichtbarer Beschäftegung ka Perceptioun a Belounung formen, och ouni explizit aktivitéitsbaséiert Politik; bréngt dat éierlech un d'Liicht.

6. **Wéi gesäit wierklech wäertvoll, awer rouegt Aarbecht, déif Nodenken, suergfälteg Design, Mentoring, an eisem Team aus, a wéi suergen mir dofir, datt se unerkannt gëtt, trotz wéineg siichtbare Aktivitéitsdonnéeën?** Dës Fro ass dat positivt Komplement zu de virgaangene: ze benennen, wéi gutt, rouegt Aarbecht ausgesäit, hëlleft se ze schützen, doheem net zugonschte vu méi haarter, méi zielbarer Aarbecht iwwersinn ze ginn.

## Sekteure-Perspektiv

**Startup.** Mat engem klenge, enk zesummeschaffenden Team sinn Aktivitéitsdonnéeë normalerweis ouni Dashboard siichtbar, an d'Risiko vun der individueller Ranglëscht, virun där dëst Thema warnt, ass manner wahrscheinlech, einfach well jiddereen schonn weess, un wat jiddereen aneren schafft. D'Risiko ass amplaz e Grënner, deen onbewosst siichtbar "beschäftegt" Verhalen bei fréie Astellungs- oder Equity-Entscheedungen favoriséiert.

**Kleng Entreprise.** Aktivitéitsdonnéeë aus Äre bestoenden Tools sinn an der Rei, fir en allgemengt Gefill fir den Team-Duerchsaz ze kréien, mä widdersteet der Versuchung, se ze benotzen, fir eenzel Bäidréier direkt ze vergläichen; de reelle Wäert vun enger klenger Equipe konzentréiert sech dacks bei e puer Leit, déi rouegt, héich hiewelwirkend Aarbecht maachen, déi eng Commit-Zuel-Siicht systematesch ënnerbewäerte géif.

**Grouss Entreprise.** Hei ass d'Versuchung zur individueller Ranglëscht am stäerksten a schiedlechsten, well Aktivitéitsdonnéeë dat einfachst Signal sinn, dat fir e Leeschtungsiwwerpréifungsprozess ze zéien ass, deen Dausende vun Ingenieuren ëmfaasst, an den Drock, *iergend* en quantifizéierbaren Input ze fannen, reell ass. Baut eng explizit, kommunizéiert, duerchgesat Politik géint individuell Aktivitéitsranglëschten op, an auditéiert Leeschtungsiwwerpréifungspraktiken periodesch, fir ze bestätegen, datt d'Politik an der Praxis tatsächlech befollegt gëtt, net nëmmen ausgeschwat.

**Ëffentlech Verwaltung.** Aktivitéitsmetriken kënnen a versichtlech sinn, fir an engem ëffentleche Rapport als Beweis vun der Produktivitéit zitéiert ze ginn ("zéngdausend Commits dëst Joer"), mä sou eng Schlagzeil ass bal bedeitungslos a ka genee déi falsch Kontroll invitéieren, soubal e kenntnisräiche Reviewer drop hinweist, datt rau Aktivitéit näischt iwwer Resultater seet. Rapportéiert amplaz Resultat- a Leeschtungsdonnéeën (Thema 3.3), a vermeit Aktivitéitszuelen an all extern gericht Kommunikatioun.

## Beispiller

**Grouss Entreprise.** D'Engineering-Direktioun vun enger Softwarefirma hat, ouni formell Politik, ugefaang, informell op individuell Commit-Frequenzdonnéeën a Promotiounsdiskussiounen ze verweisen. Eng intern Iwwerpréifung, ausgeléist vun engem net verwandte Fluktuatiounsanalyse-Projet, huet festgestallt, datt Ingenieuren, déi un de komplexeste, wäertvollsten Systemer vun der Firma geschafft hunn, déi laang Perioden suergfälteg Designaarbecht ouni Code verlaangt hunn, systematesch méi niddreg Commit-Zuelen haten wéi Ingenieuren um méi einfachen, méi inkrementell entwéckelte Systemer, a dofir a Promotiounsgespréicher subtil benodeelegt goufen. D'Direktioun huet eng explizit, kommunizéiert Politik erlooss, déi Aktivitéitszuel-Referenzen a Leeschtungs- a Promotiounsdiskussiounen verbitt, an de Promotiounsbeweis Richtung dem Méi-Signal-Leeschtungsusaz aus dem Thema 3.3 verréckelt.

**Ëffentlech Verwaltung.** Eng Agence fir digital Servicer, ënner Drock, engem legislative Iwwerwaachungskomitee Produktivitéit ze weisen, huet ufanks virgeschloen, d'Gesamtzuel vun de Commits an de geschriwwene Codezeilen iwwer de Engineering-Programm als Beweis vum geliwwerte Wäert ze mellen. E intern techneschen Beroder huet zréckgeschloen a richteg bemierkt, datt dës Rahmung genee déi falsch Kontroll invitéiert, well e technesch kompetent Komiteesmember liicht dorop hiwise kéint, datt rauen Codevolumen näischt doriwwer seet, ob de Code geschafft huet oder wichteg war. Dem Agence säi iwwerschafftene Rapport huet amplaz Resultatmetriken (Thema 5.3) benotzt: Reduktioun vu Bierger gemellte Feeler an Ustig vun der erfollegräicher Selbstservice-Ofschlossquote, déi ënner de Froe vum Komitee vill besser gehalen hunn, wéi d'Aktivitéitszuele et hätten.

## Businesscase: Motivatiounen, ROI an TCO

De Retour dovunner, Aktivitéitsmetriken richteg ze maachen, se kontextuell amplaz als individuell Scorecards ze benotzen, ass vermidde Schued: Organisatiounen, déi Ingenieuren eenzel no Aktivitéit klasséieren, gesinn zouverlässeg Manipulatiounsverhalen, reduzéiert Zesummenaarbecht (Ingenieuren, déi hiren eegene siichtbaren Output schützen, amplaz engem Teamkolleg ze hëllefen) an e systematesche Biais géint déi déif, héich hiewelwirkend Aarbecht, déi dacks de meeschte Wäert produzéiert, während se déi mannst siichtbar Aktivitéit generéiert. Dëse Schued ëmzekéieren, wann e sech eemol an enger Leeschtungsiwwerpréifungskultur ageniste huet, ass wierklech schwéier a lues.

D'Gesamtbesëtzkäschte (TCO) vum Vermeiden vun dëser Fal sinn haaptsächlech organisatoresch Disziplin: eng explizit, konsequent duerchgesat Politik géint individuell Aktivitéitsranglëschten, an e Bekenntnis, amplaz an déi méi schwéier, méi éierlech Leeschtungsmoossung ze investéieren, déi am Thema 3.3 beschriwwe gëtt. Dës Disziplin kascht manner wéi déi falsch geleet Promotiounsentscheedungen, de beschiedegte Zesummenaarbecht a d'Manipulatiounsverhalen, déi individuell Aktivitéitsmetriken iwwer d'Zäit zouverlässeg produzéieren.

## Anti-Musteren a Falen

- **Individuell Ranglëscht no Commit-Zuel oder Codezeilen:** dee schiedlechsten, historesch heefegsten Mëssbrauch an dësem ganze Buch.
- **Aktivitéitstheater:** Aarbecht, déi haaptsächlech fir d'Siichtbarkeet amplaz fir de Wäert gemaach gëtt, eng komplett viraussiichtlech Reaktioun op aktivitéitsbaséiert Evaluatioun.
- **E Réckgang vun der Aktivitéit um Equipeniveau isoléiert interpretéieren, ouni déi aner SPACE-Dimensiounen ze kontrolléieren:** kann e wierklech positivt Muster mat engem besuergniserregenden verwiesselen.
- **Rau Aktivitéitszuelen a externer oder direktiounsgeriichter Kommunikatioun zitéieren:** invitéiert genee déi falsch Kontroll a seet wéineg iwwer tatsächleche Wäert.
- **Déif, suergfälteg Aarbecht, déi wéineg siichtbar Eventer generéiert, systematesch ënnerbewäerten:** e strukturelle Biais, deen an dëser ganzer Metrikfamill agebaut ass.
- **Informelle, net regléierte Aktivitéitsbiais, deen sech a Promotiouns- oder Reviewgespréicher aschleeft:** schiedlech, och ouni offiziell Metrik dohannert.

## Reifegradmodell

- **Niveau 1, Ufank:** Aktivitéitsmetriken ginn, formell oder informell, benotzt, fir Eenzel ze evaluéieren oder ze klasséieren, ouni Bewosstsinn vun der Risiko.
- **Niveau 2, Entwécklung:** E gewëssent Bewosstsinn vun der Risiko existéiert, mä keng explizit Politik hält Aktivitéitsdonnéeën dovun of, Reviewen oder Promotiounsdiskussiounen informell ze beaflossen.
- **Niveau 3, Standardiséierung:** Eng explizit, kommunizéiert organisatiounswäit Politik verbitt individuell Aktivitéitsranglëschten, an Aktivitéitsdonnéeë ginn nëmmen aggregéiert, am Equipeniveau-Kontext benotzt.
- **Niveau 4, Management:** Leeschtungsiwwerpréifungs- a Promotiounspraktike ginn periodesch auditéiert, fir ze bestätegen, datt d'Politik an der Praxis befollegt gëtt, a qualitéitsugepasst Aktivitéitssignaler ersetzen rau Zuelen, wou Aktivitéitsdonnéeë iwwerhaapt benotzt ginn.
- **Niveau 5, Orchestratioun:** D'Organisatioun huet d'Evaluatiounskultur nowäisbar vun Aktivitéitsmetriken ewech Richtung dem Méi-Signal-Leeschtungsusaz vum Thema 3.3 verréckelt, mat siichtbarer Verbesserung vun der Zesummenaarbecht a reduzéiertem Manipulatiounsverhalen als Beweis, datt de Wiessel geschafft huet.

## Iddie fir d'Diskussioun

1. Huet sech hei jee een evaluéiert gefillt, och informell, dorunner, wéi "beschäftegt" seng Aktivitéit ausgesinn huet?
2. Wéi géif Aktivitéitstheater spezifesch an eisem Team ausgesinn?
3. Hu mir eng explizit, schrëftlech Politik géint individuell Aktivitéitsranglëschten, an gëtt se tatsächlech befollegt?
4. Wéi eng rouegt, héichwäerteg Aarbecht an eisem Team generéiert aktuell déi mannst siichtbar Aktivitéitsdonnéeën?
5. Wéi kéinte mir eise Leeschtungsiwwerpréifungsbeweis nei designen, fir Aktivitéitszuelen komplett ze entfernen?

## Wichtegst Erkenntnisser

- Aktivitéit moosst **Bewegung, net Wäert**; et ass déi historesch am meeschte mëssbraucht Metrikfamill an der Software-Engineering-Moossung.
- **Klasséiert oder evaluéiert Eenzel ni** no rauen Aktivitéitszuelen; dat ass déi schwéierst a wichtegst Regel an dësem Thema.
- Benotzt Aktivitéitsdonnéeë **aggregéiert, als Kontext** fir déi aner SPACE-Dimensiounen, ni als eleng stoend Uerteel.
- Oppasse speziell op **Aktivitéitstheater** an dat **Substitutiounsmanipulatiounsmuster** (Thema 1.2) bannent dëser Metrikfamill.
- Déif, héichwäerteg Aarbecht generéiert dacks **déi mannst siichtbar Aktivitéitsdonnéeën**; schützt se dovunner, systematesch ënnerbewäert ze ginn.

## Referenzen a weiderféierend Lektür

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, vum Tom DeMarco an Timothy Lister (d'Argument géint d'Moossung vun Ingenieuren no siichtbarer Beschäftegung).
- *Deep Work: Rules for Focused Success in a Distracted World*, vum Cal Newport (de Wäert vu rouegter, ongestéierter Aarbecht, déi Aktivitéitsmetriken systematesch ënnerzielen).
- *The Tyranny of Metrics*, vum Jerry Z. Muller (Metrikfixéierung a seng Käschten, direkt uwendbar op aktivitéitsbaséiert Evaluatioun).
