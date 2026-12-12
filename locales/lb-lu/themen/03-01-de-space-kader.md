# 3.1 De SPACE-Kader

## Iwwerbléck a Motivatioun

De [SPACE-Kader](https://queue.acm.org/detail.cfm?id=3454124), 2021 vun de Fuerscher Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck a Jenna Butler publizéiert, gouf gebaut, fir e spezifescht Problem ze léisen: Eenzel-Zuel-Metriken zur [Entwéckler-Produktivitéit](https://en.wikipedia.org/wiki/Productivity), Codezeilen, Commit-Zuel, Story Points, si trivial manipuléierbar a irreféieren routinemässeg. SPACE proposéiert amplaz, iwwer fënnef Dimensiounen ze moossen: **Satisfaction and well-being** (Zefriddenheet a Wuelbefannen), **Performance** (Leeschtung), **Activity** (Aktivitéit), **Communication and collaboration** (Kommunikatioun a Zesummenaarbecht) an **Efficiency and flow** (Effizienz a Flow). Kee eenzele Buschtaf ass geduecht, fir eleng ze stoen; dem Kader säi tatsächleche Bäitrag ass d'Disziplin, all fënnef zesummen am Bléck ze halen, sou datt eng Equipe net op enger Achs produktiv ausgesi ka, wärend se roueg eng aner beschiedegt.

Dat ass wichteg, well d'Entwéckler-Produktivitéit net eng Saach ass. Eng Equipe ka héich aktiv sinn (vill Commits, vill Pull Requests), während se schlecht performt (d'Aarbecht beweegt déi Resultater net, déi zielen). Eng Equipe ka kuerzfristeg gutt performen, während d'Zefriddenheet ofstierzt, e Leading Indicator fir d'Fluktuatioun an de Qualitéitszesummebroch, déi sech Méint méi spéit weist. SPACE seng Erkenntnis, direkt opbauend op dem Buch seng Themen 1.2 an 1.3, ass, datt all eenzel vun dësen Dimensiounen, als eleng stoend Zil verfollegt, op Käschte vun den anere manipuléiert gëtt, an de Kader existéiert spezifesch, fir dës Ofwäiung siichtbar ze maachen, ier se reelle Schued mécht.

Fir grouss Equipë gëtt SPACE der Direktioun e gemeinsame Wortschatz fir e Gespréich, dat soss op déi Dimensioun ausgeet, déi am einfachste ze moossen ass, bal ëmmer d'Aktivitéit. Entreprisen, déi d'Produktivitéit iwwer vill Equipe vergläichen, brauchen e Kader, deen dem Zuch zum Commit-Zielen widdersteet; ëffentlech Organisatiounen, déi Rekrutéierungs- a Retentiounsdrock an engem kompetitiven Aarbechtsmaart hunn, brauchen Zefriddenheets- a Wuelbefanne-Donnéeën esou eescht wéi Liwwerdonnéeën, well et vill méi kascht, en erfaren Ingenieur u Burnout ze verléieren, wéi d'Ausgab vun all eenzele Sprint jee gespuert huet.

## Grondprinzipien

- **Keng eenzel SPACE-Dimensioun ass an Isolatioun vertrauenswierdeg.** Dem Kader säi Wäert kënnt spezifesch dovun, e puer zesummen ze moossen.
- **Mindestens eng Metrik aus mindestens dräi Dimensioune, déi subjektiv an objektiv Quelle mëschen, ass dat Minimum fir e ausgebalanceart Bild.** E Metrik-Set, dee komplett aus enger Dimensioun oder engem Datentyp geholl ass, benotzt SPACE net wierklech.
- **Aktivitéit ass d'Dimensioun, déi am meeschte fir de Mëssbrauch als eleng stoend Proxy ufälleg ass.** Si ass am einfachste ze moossen an eleng am mannsten representativ fir den tatsächleche Wäert.
- **Equipe- an Eenzelniveau-Moossung brauche verschidde Behandlung.** SPACE gouf haaptsächlech fir Equipe- a Systemniveau-Androck designt, net fir individuell Scorecards.
- **Déi fënnef Dimensioune interagéieren.** Eng Ännerung, déi eng verbessert, kann eng aner verschlechtere, an de Kader existéiert, fir dës Ofwäiung ze fänken.

## Recommandatiounen

### Äre Metrik-Set aus mindestens dräi Dimensioune bauen, ier Dir him vertraut

Adoptéiert SPACE net, andeems Dir eng eenzeg Liiblingsdimensioun pickt, normalerweis Aktivitéit oder Leeschtung, a seet, et wier fäerdeg. Wielt bewosst mindestens eng Metrik aus mindestens dräi vun de fënnef Dimensiounen, déi objektiv Instrumentéierung (Thema 1.5) mat subjektive Ëmfro-Donnéeën (Thema 3.7) mëschen, ier Dir iergendeng Konklusioun iwwer d'Equipe-Produktivitéit presentéiert. Dës Mindestkomposition ass dat, wat SPACE dovun ofhält, op dat Eenzel-Proxy-Problem zeréckzekollabéieren, dat et solle léisen.

### Aktivitéitsmetriken als Kontext behandelen, ni als Schlagzeil

Commit-Zuelen, Codezeilen a Pull-Request-Zuelen sinn legitim SPACE-Aktivitéitsdimensioun-Donnéeën, mä si sollten ni déi primär oder eenzeg Metrik sinn, déi iwwer d'Produktivitéit vun enger Equipe presentéiert gëtt. Benotzt Aktivitéitsdonnéeën, fir Kontext fir déi aner Dimensiounen ze ginn, zum Beispill ze bemierken, datt en Ofsénke vun der Aktivitéit mat engem Steigerung vun der Zefriddenheet zesummegefall ass, well d'Equipe endlech Plaz hat, technesch Scholden ofzebauen, amplaz als onofhängegt Uerteel. Thema 3.4 deckt dës Dimensioun hir spezifesch Risiken déif of.

### SPACE um Equipe- a Systemniveau uwenden, net um individuellen Niveau

SPACE seng ursprénglech Fuerschung an déi spéider Industrieadoptioun behandelen de Kader als Lens fir d'Verständnes vun der Equipe- an Organisatiounsproduktivitéit, net als individuell Leeschtungsscorecard. SPACE-Dimensiounen ze benotzen, fir Eenzel ze klasséieren, besonnesch d'Aktivitéitsdimensioun, erschaaft genee d'Manipulatiounsrisiko, vir dat Thema 1.2 warnt, a mëssbraucht e Kader, dee ni fir dës Notzung validéiert gouf.

### Op Ofwäiunge tëscht Dimensiounen oppassen, net nëmmen op Bewegung bannent enger

Dem Kader seng reell diagnostesch Kraaft kënnt dovun, ze beobachten, wéi d'Dimensiounen sech relativ zuenee beweegen. Eng klammend Leeschtungsmetrik niewent fallender Zefriddenheet ass en Warnzeeche, dat direkt ënnersicht ze ginn verdéngt, potenziell en Indiz fir en net nohaltegt Tempo. Eng klammend Aktivitéitsmetrik niewent flaacher oder fallender Leeschtung suggeréiert Beschäftegung amplaz echte Fortschrëtt. Iwwerpréift all fënnef Dimensiounen zesummen an engem fixen Rhythmus, spezifesch fir dës dimensiounsiwwergräifend Muster ze fänken, net nëmmen, fir all Zuel isoléiert ze kontrolléieren.

### Kadenzen passend iwwer d'Dimensiounen mëschen

E puer SPACE-Dimensioune änneren sech lues a gi am beschten periodesch gemooss (Zefriddenheet, typesch a Quartalsëmfro-Zyklen); anerer änneren sech séier a profitéieren vu méi dacks, automatiséierter Verfollegung (Aktivitéit, Effizienz a Flow, béid gréisstendeels aus bestoende Systemer instrumentéierbar). Passt Är Moosskadenz un déi natierlech Ännerungsrate vun all Dimensioun un, amplaz all Metrik op dee selwechte Berichtsplang ze zwéngen.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Eendimensional Metrik-Set (normalerweis Aktivitéit) | Einfach, bëlleg, vertraut | Liicht manipuléierbar, verpasst déi mënschlech Käschte vun net nohaltege Praktiken |
| Voll Fënnef-Dimensiounen-SPACE-Adoptioun | Ausbalancéiert, widdersteet Eenzelachs-Manipulatioun, fänkt Ofwäiunge | Brauch méi Instrumentéierung an Ëmfro-Investitioun |
| SPACE-Uwendung um Equipeniveau | Passt zur validéierter Notzung vum Kader, schützt Eenzel viru Mëssbrauch | Kann keng individuell Froen beäntwerten, déi d'Direktioun heiansdo wëll |
| SPACE-Uwendung um individuellen Niveau | Fillt sech fir verschidde Manager direkt handlungsfäeg un | Mëssbraucht de Kader; staarkt Manipulatiouns- a Moralrisiko |

D'zentral Spannung ass **Moossvollstännegkeet versus Käschte a Komplexitéit**. Eng voll, ausbalancéiert SPACE-Ëmsetzung brauch méi Instrumentéierung, méi Ëmfro-Design-Opwand a méi Disziplin, fir all fënnef Dimensiounen zesummen z'iwwerpréiwen, wéi en einfachen Aktivitéits-Dashboard. Léist d'Spannung, andeems Dir mat engem wierklech minimale, awer ausbalancéierte Set ufänkt, mindestens eng Metrik aus mindestens dräi Dimensiounen, amplaz entweder d'Disziplin vum Kader komplett ze iwwersprangen oder eng iwwerwältegend, voll instrumentéiert Versioun vun alle fënnef Dimensiounen um éischten Dag ze probéieren.

## Froen fir mat Ärem Team ze diskutéieren

1. **Zitt eise aktuelle Produktivitéits-Metrik-Set aus mindestens dräi SPACE-Dimensiounen, oder gëtt en eleng vun Aktivitéitsdonnéeë dominéiert?** Auditéiert Äre Dashboard explizit géint déi fënnef Dimensiounen; déi meescht Organisatiounen, éierlech bewäert, sinn vill méi aktivitéitsschwéier, wéi si realiséieren.

2. **Hu mir jee eng SPACE-Dimensioun sech verbessere gesinn, während eng aner roueg degradéiert ass, a hu mir et deemools bemierkt?** Dës dimensiounsiwwergräifend Ofwäiung ass genee dat, wat de Kader designt ass, fir ze fänken. Kuckt iwwer dat leescht Joer zeréck fir eng Period, wou d'Liwwermetriken sech verbessert hunn, a freet, wat d'Zefriddenheets- oder Wuelbefanne-Donnéeë während deem selwechte Fënster gewisen hunn.

3. **Gi SPACE-Donnéeë jee, och informell, benotzt, fir Eenzel amplaz Equipë ze evaluéieren oder ze vergläichen?** Dat mëssbraucht de Kader an invitéiert zu Manipulatioun. Sidd éierlech, wéi dës Metriken tatsächlech an der Praxis diskutéiert ginn, net nëmmen, wéi d'Politik seet, datt se solle benotzt ginn.

4. **Wéi géife mir bemierken, wann eng Equipe hir Leeschtungsmetriken op Käschte vun engem net nohaltegen Tempo verbessert huet?** Ouni Zefriddenheets- a Wuelbefanne-Donnéeë, déi niewent de Leeschtungsdonnéeë iwwerpréift ginn, ass dës Aart vun Ofwäiung onsichtbar, bis se Méint méi spéit als Fluktuatioun oder Qualitéitszesummebroch opdaucht.

5. **Wat ass eis Moosskadenz fir all vun de fënnef Dimensiounen, a passt se dozou, wéi séier all Dimensioun sech tatsächlech ännert?** Eng Quartals-Zefriddenheetsëmfro, gepaart mat Echtzäit-Aktivitéitsdonnéeën, ass eng vernünfteg Kadenz-Mësspaarung; déiselwecht Kadenz ouni Iwwerleeung op all fënnef unzewenden ass et net.

6. **Wann e neie Engineering-Manager muer bei eis ufänkt a nëmmen eise Dashboard kuckt, géif en e ausbalancéiert Bild vun der Equipe-Produktivitéit kréien, oder e verzerrt?** Dat ass e praktesche Test dofir, ob Äre Metrik-Set tatsächlech dem SPACE seng Balance erreecht huet, oder ob en nëmmen op de Kader weist, während en an der Praxis aktivitéitsdominéiert bleift.

## Sekteure-Perspektiv

**Startup.** Eng voll Fënnef-Dimensiounen-Ëmsetzung ass normalerweis Iwwerdreiwung fir eng Handvoll Ingenieuren, déi deeglech schwätzen a Zefriddenheet a Zesummenaarbechtsgesondheet direkt spiere kënnen. Déi eng Gewunnecht, déi et wäert ass, fréi unzehuelen, ass et, dem Zuch zu reng Aktivitéitsmetriken ze widderstoen, wann d'Equipe iwwer d'Gréisst eraus wiisst, wou informell Bewosstsinn alles deckt.

**Kleng Entreprise.** Ouni dedizéiert People-Analytics-Funktioun, haalt et einfach: paart déi Liwwerdonnéeën, déi Dir schonn hutt (Thema 2.10), mat engem kuerzen, informelle, regelméissege Check-in zur Zefriddenheet, souguer eng einfach Eenfro-Pulsëmfro. Déi minimal Paarung erfaasst dem Kader seng Kärdisziplin schonn vill besser wéi en Dashboard nëmmen mat Aktivitéit.

**Grouss Entreprise.** Hei verdéngt de voll Kader seng Komplexitéit. Standardiséiert en ausbalancéierte SPACE-Metrik-Set iwwer Equipë, sou datt d'Direktioun d'Produktivitéit fair vergläiche kann, amplaz op déi Equipe mam beandrockendsten ausgesinnende Commit-Graph zeréckzefalen, an investéiert an d'Ëmfro-Infrastruktur, déi Thema 3.7 deckt, fir Zefriddenheets- a Zesummenaarbechtsdonnéeën esou zouverlässeg wéi déi objektiv Instrumentéierung ze maachen.

**Ëffentlech Verwaltung.** Rekrutéierungs- a Retentiounsdrock, besonnesch wou d'Bezuelung am ëffentleche Sekteur net ëmmer mat Offere vum Privatsekteur konkurréiere kann, mécht Zefriddenheets- a Wuelbefanne-Donnéeën zu enger wierklech strategescher Suerg, net zu engem mëllen Add-on. Behandelt SPACE esou eescht wéi Liwwermetriken an der Personalplanung a Budgetjustifikatioun, well d'Käschte vum Verloscht vun engem erfarenen Ingenieur u Burnout a Méint vun institutionellem Wëssen gemooss ginn, dat en Ersatz net direkt liwwere kann.

## Beispiller

**Grouss Entreprise.** D'Engineering-Direktioun vun enger Softwarefirma hat jorelaang Commit-Zuelen a ofgeschloss Story Points als primärt Produktivitéitssignal verfollegt. Nodeems se e méi vollstännege SPACE-Metrik-Set ugeholl hat, dorënner eng Quartals-Zefriddenheetsëmfro an Zesummenaarbechts-Netzwierkanalyse (Thema 3.5), huet d'Direktioun entdeckt, datt déi Equipe mat de gréisste Aktivitéitszuelen och déi niddregst Zefriddenheetsscoren an déi héchst fräiwëlleg Fluktuatioun iwwer dat folgend Joer hat. D'Aktivitéitszuele eleng haten aktiv irreféiert; dat méi vollstännegt Bild huet zu enger bewosster Reduktioun vun der zeitgläicher Aarbechtslaascht vun där Equipe gefouert (dem Thema 2.5 säi WIP-Prinzip um mënschleche Niveau ugewannt) an zu enger moossbarer Erhuelung souwuel vun der Zefriddenheet wéi och, schlussendlech, vun der nohalteger Leeschtung.

**Ëffentlech Verwaltung.** Eng nationaler Agence fir digital Servicer, déi géint Gehälter vum Privatsekteur um Aarbechtsmaart ëm Ingenieursdalenter konkurréiert huet, déi se net erreeche konnt, huet e ausbalancéierte SPACE-Metrik-Set ugeholl, spezifesch fir de Fall fir net-monetär Retentiounsinvestitiounen ze maachen: besser Tooling, geschützte Fokuszäit a reduzéiert Prozessreibung. Zefriddenheetsëmfro-Donnéeë, kombinéiert mat Effizienz- a Flow-Metriken (Thema 3.6), hunn gewisen, datt d'Ënnerbriechungsfrequenz, net d'Bezuelung, de stäerkste Prädiktor fir d'Ofgangsabsicht an den Austrëttsgespréichsdonnéeën war. Dem Agence seng nofolgend Investitioun an eng geschützte Fokuszäitpolitik, direkt duerch dës SPACE-Donnéeë justifizéiert, huet mat enger moossbarer Retentiounsverbesserung iwwer déi nächst uechtzéng Méint korreléiert.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun enger vollstännegen SPACE-Adoptioun ass vermidde Fluktuatioun a vermidde Burnout-gedriwwene Qualitéitszesummebroch, déi allen zwee vill méi deier sinn wéi d'Instrumentéierungskäschte vum Kader. E Metrik-Set nëmmen mat Aktivitéit ka ee Joer oder zwee exzellent ausgesinn, bis d'mënschlech Käschte op eemol mat engem Schlag nokommen, an deem Moment d'Käschte, verluerene Spezialwëssen z'ersetzen an d'Equipegesondheet nei opzebauen, all Produktivitéitsgewënn, deen de schmuele Metrik-Set jee gewisen huet, iwwerschreiden.

D'Gesamtbesëtzkäschte (TCO) enthalen d'Ëmfro-Infrastruktur (Thema 3.7) an d'Disziplin, all fënnef Dimensiounen zesummen z'iwwerpréiwen, amplaz op déi ze zeréckzefalen, déi am einfachste ass. Dës Käschte si wierklech et wäert, ze bezuelen: d'Entreprisen-Beispill hei driwwer weist e reellt, entdeckbart Muster, héich Aktivitéit, déi héich Fluktuatiounsrisiko verstoppt, dat e méi schmuelt Metrik-Set ni opgedeckt hätt, bis de Schued schonn gemaach war.

## Anti-Musteren a Falen

- **SPACE nëmmen am Numm adoptéieren, während een an der Praxis aktivitéitsdominéiert bleift:** de heefegste Versoensmodus, an en defetéiert dem Kader säin ganzen Zweck.
- **SPACE-Dimensiounen op individuell Scorecards uwenden:** mëssbraucht e Kader, dee fir Equipe- a Systemniveau-Androck validéiert gouf.
- **Dimensiounen isoléiert iwwerpréiwen, amplaz op dimensiounsiwwergräifend Ofwäiunge ze oppassen:** verpasst dat Muster, dat SPACE spezifesch designt ass, ze fänken.
- **All Dimensioun op déiselwecht Moosskadenz zwéngen:** verschwent Opwand bei Dimensiounen, déi sech lues änneren, an ënnermoosst déi, déi sech séier änneren.
- **E eenzege Zefriddenheetsëmfro-Score als genuch behandelen, ouni objektiv Donnéeën:** verléiert d'Balance tëscht subjektive an objektive Quellen, déi de Kader verlaangt.
- **Eng sech verschlechterend Tendenz an enger Dimensioun ignoréieren, well eng aner gutt ausgesäit:** genee de Versoen, dee dem Kader seng dimensiounsiwwergräifend Disziplin soll verhënneren.

## Reifegradmodell

- **Niveau 1, Ufank:** D'Produktivitéit gëtt eleng duerch Aktivitéitsmetriken gemooss, ouni gesammelt Zefriddenheets-, Zesummenaarbechts- oder Effizienzdonnéeën.
- **Niveau 2, Entwécklung:** E puer zousätzlech Dimensioune ginn informell gemooss, mä et gëtt keng konsequent dimensiounsiwwergräifend Iwwerpréiwung an kee Mindestkompositiounsstandard.
- **Niveau 3, Standardiséierung:** E ausbalancéierte Metrik-Set aus mindestens dräi SPACE-Dimensiounen gëtt konsequent um Equipeniveau organisatiounswäit ugewannt.
- **Niveau 4, Management:** All fënnef Dimensioune ginn an engem regelméissege Rhythmus zesummen iwwerpréift, dimensiounsiwwergräifend Ofwäiunge ginn aktiv ënnersicht, an de Kader informéiert reell Personal- a Prozessentscheedungen.
- **Niveau 5, Orchestratioun:** SPACE-Donnéeë formen direkt d'Personalplanung an d'Retentiounsinvestitioun, an d'Organisatioun kann op spezifesch Interventiounen weisen, informéiert duerch dimensiounsiwwergräifend Muster, déi souwuel d'Liwwerung wéi och d'Entwéckler-Wuelbefannen zesummen moossbar verbessert hunn.

## Iddie fir d'Diskussioun

1. Wéi eng SPACE-Dimensioun ass an eisem aktuelle Metrik-Set am meeschte ënnergemooss?
2. Hu mir jee eng Equipe seng Aktivitéit klammen gesinn, während d'Zefriddenheet roueg gefall ass?
3. Wéi géife mir haut erwëschen, datt eng Equipe nohalteg Zukunft géint kuerzfristegen Output tauscht?
4. Gi SPACE-ähnlech Donnéeë aktuell benotzt, fir Eenzel amplaz Equipë ze evaluéieren?
5. Wéi géif e wierklech ausbalancéierten Produktivitäts-Dashboard fir eis konkret ausgesinn?

## Wichtegst Erkenntnisser

- SPACE spannt fënnef Dimensiounen, **Satisfaction and well-being, Performance, Activity, Communication and collaboration an Efficiency and flow**, a keng eenzel ass eleng vertrauenswierdeg.
- Baut e Metrik-Set aus **mindestens dräi Dimensiounen**, deen objektiv a subjektiv Donnéeëquelle mëscht.
- Behandelt **Aktivitéitsmetriken als Kontext**, ni als Haapt-Produktivitéitssignal (Thema 3.4).
- Wennt SPACE um **Equipe- a Systemniveau** un, net als individuell Scorecard.
- Iwwerpréift Dimensiounen zesummen, a passt op **dimensiounsiwwergräifend Ofwäiunge** op, net nëmmen op Bewegung bannent enger eenzeger.

## Referenzen a weiderféierend Lektür

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, and Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021): dat originellt SPACE-Kader-Paper.
- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (déi Fuerschungsgrondlag, déi mat den DORA-Metriken gedeelt gëtt).
- *Peopleware: Productive Projects and Teams*, vum Tom DeMarco an Timothy Lister (dat klasseschen Argument, d'Entwéckler-Produktivitéit als mënschlech, net reng mechanesch Fro ze behandelen).
- *Drive: The Surprising Truth About What Motivates Us*, vum Daniel H. Pink (Motivatiounsfuerschung, relevant fir d'Zefriddenheets- a Wuelbefanne-Moossung).
