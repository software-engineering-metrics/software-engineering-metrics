# 1.6 Statistesch Kompetenz fir Engineering-Metriken

## Iwwerbléck a Motivatioun

Dir braucht kee Statistik-Diplom, fir e Metrikeprogramm gutt ze féieren, mä Dir musst eng kleng Zuel vu spezifeschen, heefege Feeler vermeiden, déi soss gutt gouvernéiert, gutt instrumentéiert Metriken aktiv irreféierend maachen. Eng Equipe ka alles richteg maachen, eng kloer Entscheedung nennen, Goodhart säi Gesetz vermeiden, a Richtung Resultater gewichten, de Besëtz gouvernéieren, zouverlässeg instrumentéieren, a trotzdem déi falsch Konklusioun zéien, well se en Duerchschnëtt gelies huet, wou si e Perzentil gebraucht hätt, Rausch fir en Trend gehalen huet, oder op en Zoufall als Ursaach erageflunn ass. Dëst Thema ass dat Minimum u statisteschem Urteilsvermëgen, dat dëst Buch bei all Lieser vun all spéidere Thema viraussetzt.

D'Kärproblem ass, datt Engineering-Metriken no de Standarde vun der formeller Statistik normalerweis rauschen, schief an a klenge Stichprouwe sinn. Déi wöchentlech Deploy-Zuel vun enger eenzeger Equipe ass keng glat Glackekurv; et ass eng Handvoll Datepunkten mat engem heiansdo grousse Ausreißer (e grousse Release, eng Rollback-Welle no engem Incident). Naiv Intuitiounen, déi fir grouss, brav Datesätz gebaut sinn, op dës Aart vun Donnéeën unzewenden, produzéiert regelméisseg selbstséier, falsch Konklusiounen. Ze léieren, ze erkennen, wann eng Zuel ze rauschen ass, fir ze vertrauen, wann en Duerchschnëtt Iech beléift, a wann zwou Saachen, déi sech zesumme beweegen, näischt iwwer Kausalitéit soen, ass keng fakultativ Rigueur, et ass dat, wat e Metrikeprogramm, dat eng Organisatioun eppes Wouert léiert, vun engem trennt, dat hir eppes Plausibelklengendes a Falsches léiert.

Op Entreprisen- a Regierungsskala verstäerke sech statistesch Feeler, well eng irreféierend Konklusioun, wann d'Direktioun se eemol akzeptéiert huet, iwwer vill Equipë gehandelt gëtt, ier een drun denkt, déi zougrondeliggend Analys nei ze ënnersichen. E statistesch naive Verglach tëscht zwou Divisiounen, oder tëscht virun an no enger grousser Reorganisatioun, ka Ressourceentscheedunge fir Joren formen, baséiert op näischt méi wéi Rausch oder engem Confound, deen keen kontrolléiert huet. Dëst Thema ass do, fir dëse Versoe manner wahrscheinlech ze maachen.

## Grondprinzipien

- **E Median oder Perzentil seet Iech normalerweis méi wéi en Duerchschnëtt.** Engineering-Donnéeë si regelméisseg duerch Ausreißer verzerrt, déi Duerchschnëtter opsaugen a Perzentiler net.
- **Kleng Stichprouwe produzéieren rauschend Zuelen.** E Prozentsaz, berechent aus enger Handvoll Evenementer, schwenkt wëll aus Grënn, déi näischt mat reeller Ännerung ze dinn hunn.
- **Réckkéier zum Mëttelwäert (Regression to the Mean) täuscht d'Leit dauernd.** Eng ongewéinlech gutt oder schlecht Lecture gëtt tendenziell vun enger méi normaler gefollegt, mat oder ouni Interventioun.
- **Korrelatioun ass keng Kausalitéit, a Confounding-Variabele siiwwerall.** Zwou Metriken, déi sech zesumme beweegen, kënnen eng verstoppte drëtt Ursaach deelen, amplaz datt déi eng déi aner dréit.
- **E [Kontrolldiagramm](https://en.wikipedia.org/wiki/Control_chart) (Control Chart) schléit e eenzege Virhier-Nohier-Verglach.** Déi normal Variatiounsbreet ze gesinn ass dat, wat Iech e reellen Ëmschwong vu Rausch ënnerscheede léisst.

## Recommandatiounen

### Bei schiefen Donnéeën als Standard Mediane a Perzentiler benotzen

Zäitbaséiert Engineering-Metriken, Lead Time, Recovery-Zäit no Incidenter, Äntwertlatenz, si bal ëmmer rechtsschief: déi meescht Wäerter hale sech niddreg, mat engem laange Schwanz vun heiansdo grousse Ausreißer. E Duerchschnëtt, dee vun deem Schwanz erageschleeft gëtt, kann e Bild molen, dat kee tatsächlechen typesche Fall huet. Rapportéiert de **Median** (de mëttleren Wäert, wou d'Halschent vun den Observatiounen driwwer an d'Halschent drënner läit) nieft dem **90.** oder **95. Perzentil** (de Wäert, ënner deem 90% oder 95% vun den Observatioune falen), déi zesummen souwuel den typesche Fall wéi och de Worst-Case-Schwanz weisen, deen eng Equipe wierklech erlieft. D'KPI-Thema vum Schwësterbuch `software-engineering-guide`, an all Liwwermetrik-Thema am Deel 2 vun dësem Buch, setzt dës Gewunnecht duerchgängeg viraus.

### Wëssen, wéini eng Stichprouf ze kleng ass fir ze vertrauen

Eng Change-Failure-Rate, berechent aus dräi Deployen an enger lueser Woch, ass kee bedeitend Signal; e eenzege Feeler beweegt de Prozentsaz iwwer Nuecht vun 0% op 33% aus Grënn, déi näischt mat dem zougrondeliggende Risiko ze dinn hunn. Ier Dir op eng Prozentsaz-Metrik reagéiert, kontrolléiert déi zougrondeliggend Zuel. Als praktesch Faustregel behandelt eng Taux, berechent aus manner wéi ongeféier zwanzeg bis drësseg zougrondeliggenden Evenementer, als rauschend, déi e méi laangt Observatiounsfënster verlaangt, ier Dir eng Konklusioun zitt, a seet dat explizit um Dashboard, amplaz e flüchtege Prozentsaz aus enger klenger Stichprouf mat der selwechter Sécherheet ze presentéieren wéi e stabilen aus enger grousser.

### Op Réckkéier zum Mëttelwäert oppassen, ier Dir eng Interventioun lobt

Wann dem schlëmmste Woch vun enger Equipe u Incidenter jee d'Opmierksamkeet vun der Direktioun an eng folgend Verbesserung folgt, ass et verlockend, d'Interventioun ze luewen. Dacks wier e Deel vun där Verbesserung souwisou geschitt, well eng ongewéinlech extrem Lecture tendenziell vun enger méi typescher gefollegt gëtt, rein als statistescht Artefakt, e Phänomen, dat **Réckkéier zum Mëttelwäert** heescht. Schützt Iech dogéint, andeems Dir géint eng méi laang historesch Baseline vergläicht, amplaz géint dee eenzegen extremen Datepunkt, deen d'Opmierksamkeet ausgeléist huet, an andeems Dir passend bescheiden dovu sidd, wéi vill vun enger beobachter Verbesserung Dir enger spezifescher Aktioun zouschreift.

### No Confounding-Variabele sichen, ier Dir behaapt, eng Metrik hätt e Resultat verursaacht

Wann zwou Metriken sech zesumme beweegen, d'Deployment-Frequenz klëmmt zesumme mat der Clientszefriddenheet, widdersteet dem Reflex ze behaapten, déi eng hätt déi aner verursaacht, ier Dir eng **Confounding-Variabel** berécksiichtegt: e verstoppte drëtte Faktor, deen déi zwee dréit. E Launch vun engem neie Feature kéint onofhängeg souwuel d'Deploy-Frequenz (méi Nofolleg-Fixen) wéi och d'Zefriddenheet (dat Feature selwer) ophiewen, ouni kausalen Zesummenhang tëscht de Metriken. Ier Dir eng Korrelatioun als Beweis fir Kausalitéit presentéiert, freet aktiv, wat soss zur selwechter Zäit geännert huet, dat béid Beweegunge erklären kéint.

### E Kontrolldiagramm benotzen, keen eenzele Virhier-Nohier-Snapshot

E **Kontrolldiagramm** plottet eng Metrik iwwer d'Zäit mat hirer normaler Variatiounsbreet explizit gewisen, typesch als Bänner ronderëm en zentralen Duerchschnëtt. Dat léisst Iech en echten Ëmschwong, e Datepunkt oder eng anhalend Serie ausserhalb vum normale Beräich, vun normalem Rausch ënnerscheeden, deen en eenzele Virhier-Nohier-Verglach net ënnerscheede kann. Ier Dir erkläert "d'Zuel huet sech no der Ännerung verbessert", plottet genuch historesch Donnéeë, fir ze gesinn, wéi normal Variatioun ausgesäit, a kontrolléiert, ob d'Lecture no der Ännerung wierklech doraus fält.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Duerchschnëtter | Einfach, vertraut, einfach ze berechnen | Duerch Ausreißer bei schiefen Engineering-Donnéeë verzerrt |
| Mediane a Perzentiler | Robust géint Ausreißer, weisen typesche Fall a Schwanz zesummen | Net-technesche Publikum e bëssen manner vertraut |
| Eenzele Virhier-Nohier-Verglach | Séier, intuitiv, einfach ze presentéieren | Ugräifbar fir Réckkéier zum Mëttelwäert a fir Rausch |
| Kontrolldiagrammer a méi laang Baselines | Ënnerscheet zouverlässeg echt Ëmschwéng vu Rausch | Brauch méi historesch Donnéeën a méi Erklärung fir en net-technescht Publikum |

D'zentral Spannung ass **Einfachheet versus Rigueur**. Duerchschnëtter an eenzele Virhier-Nohier-Verglécher si méi einfach ze berechnen an z'erklären, genee dofir dominéieren se déi lässeg Berichterstattung, mä si sinn och déi zwou Techniken, déi am wahrscheinlechsten eng selbstséier, falsch Konklusioun op där Aart vu rauschen, schiefen Donnéeë produzéieren, déi d'Metriken vun dësem Buch generéieren. Léist d'Spannung, andeems Dir fir all Entscheedung mat reeller Konsequenz d'rigoréis Techniken, Mediane, Perzentiler a Kontrolldiagrammer, als Standard hutt, an déi méi einfach fir niddrig Asaz-, explorativ Bléck reservéiert, wou e falsche Lues wéineg kascht.

## Froen fir mat Ärem Team ze diskutéieren

1. **Wéi eng vun eisen Dashboard-Tiles rapportéiere en Duerchschnëtt, wou e Median oder Perzentil eng méi wouer Geschicht erzielen géif?** Zäitbaséiert Engineering-Metriken si bal ëmmer schief, an en Duerchschnëtt op schiefen Donnéeë ka gutt ausgesinn, während den typesche Fall oder de Worst-Case-Schwanz eng ganz aner Geschicht erzielt. Auditéiert Är zäitbaséiert Tiles spezifesch op dës Substitutioun.

2. **Wéi kleng ass déi zougrondeliggend Stichprouf hannert eise prozentbaséierte Metriken, a behandele mir eng Metrik aus zéng Evenementer mat der selwechter Sécherheet wéi eng aus dausend?** Eng flüchteg Taux aus enger klenger Stichprouf, ouni hir zougrondeliggend Zuel presentéiert, invitéiert zu Iwwerreaktioun op Rausch. Kontrolléiert Är Change-Failure-Rate- an ähnlech Prozent-Tiles op dës Lück.

3. **Hu mir jee eng Interventioun fir eng Verbesserung gelueft, déi d'Réckkéier zum Mëttelwäert souwisou produzéiert hätt?** Dat ass ee vun de liichtsten statistesche Feeler a ee vun deene schwéierste fir nodréiglech ze bemierken, well d'Interventioun an d'Verbesserung wierklech an där Reiefolleg geschitt sinn. Kuckt op eng rezent "mir hunn et gefixt"-Geschicht zeréck a freet éierlech, ob de Baseline-Verglach laang genuch war, dëst auszeschléissen.

4. **Wou hu mir ugeholl, eng Metrik hätt eng aner verursaacht, ouni no enger Confounding-Variabel ze kucken?** Zwou Saachen, déi sech zesumme beweegen, ass heefeg; datt déi eng déi aner verursaacht, ass eng méi staark Behaaptung, déi méi Beweiser brauch. Wielt eng Korrelatioun, un déi Äert Team de Moment gleeft, a probéiert e plausibele Confound ze nennen, deen se ouni kausalen Zesummenhang erkläre géif.

5. **Hu mir genuch historesch Donnéeën, fir ze wëssen, wéi normal Variatioun fir eis wichtegst Metriken ausgesäit, oder vergläiche mir eenzel Punkten?** Ouni e Gefill fir de normale Beräich gesäit all eenzel Lecture alarméierend oder berouegend aus, jee no Stëmmung amplaz Beweiser. Diskutéiert, ob Är meescht beobachte Metrik jee als Kontrolldiagramm amplaz als eenzel Zuel geplot gouf.

6. **Wéi kommunizéiere mir aktuell Onsécherheet un net-technesch Stakeholder, a implizéiert eise Dashboard méi Präzisioun, wéi d'Donnéeë wierklech ënnerstëtzen?** E Chart ouni Hiweis op normal Variatioun oder Stichprouwegréisst kann eng Direktioun op Rausch iwwerreagéieren loossen oder, genee sou dacks, e reellt Signal als Rausch ofdinn. Diskutéiert, wéi Är Berichterstattung dat éierlech kommunizéiere kéint, ouni onliesbar ze ginn.

## Sekteure-Perspektiv

**Startup.** Kleng Equipë generéieren bal iwwerall kleng Stichprouwen, wat heescht, datt d'Warnung virun klenge Stichprouwen an dësem Thema dauernd wichteg ass. Widdersetzt Iech dem Zéie vu staarke Konklusiounen aus enger eenzeger schlechter oder enger eenzeger super Woch; mat nëmmen enger Handvoll Datepunkten ass déi éierlech Äntwert op "ass dat en Trend" dacks "mir wëssen et nach net".

**Kleng Entreprise.** Agebaute Dashboards vun Standardtools setzen dacks Duerchschnëtter an Eenzelperioden-Verglécher als Default, well dat am einfachsten ze berechnen an unzewisen ass. Wou den Tool et erlaabt, wiesselt bei zäitbaséierte Metriken op Mediane, a sidd skeptesch géintiwwer all "40% méi dëse Mount"-Schlagzeil, déi aus enger klenger zougrondeliggender Zuel berechent gouf.

**Grouss Entreprise.** Statistesch Feeler op dëser Skala ginn an Ressourcen- a Reorganisatiounsentscheedunge agebak, déi Honnerte vu Leit betreffen. Investéiert an Analysten oder agebonne Donnéeë-Praktiker, déi richteg Kontrolldiagrammer bauen an op Confounds kontrolléiere kënnen, ier e Verglach tëscht Geschäftsunitéiten oder virun/no enger grousser Ännerung der Direktioun als settled Fakt presentéiert gëtt.

**Ëffentlech Verwaltung.** E statistesch naive Verglach, dee an e ëffentleche Rapport oder eng Budgetsjustifikatioun fléisst, kann iwwerproportional reell Konsequenze hunn an invitéiert genee déi Aart vu Kontroll, déi schlampeg Analys ëffentlech bloßleet. Wennt déi rigoréis Techniken, Kontrolldiagrammer, dokumentéiert Stichprouwegréissten, Confound-Kontrollen, als stänneg Praxis fir alles un, wat extern publizéiert gëtt, net nëmmen als heiansdo Beschtleeschtung.

## Beispiller

**Grouss Entreprise.** D'Direktioun vun enger Softwarefirma huet eng Verbesserung vun der Change-Failure-Rate ëm 25% de Mount nom Ausrollen vun enger neier Code-Review-Policy gefeiert a se direkt der Policy zougeschriwwen. En méi genauen Bléck huet festgestallt, datt de "Virdrun"-Mount ongewéinlech schlecht war, getriwwen vun der misslongener Migratioun vun enger eenzeger Equipe, an datt déi zougrondeliggend Stichprouwegréisst a béide Méint ënnert drësseg Deployen firmenwäit louch. E Kontrolldiagramm mat zwielef Méint Geschicht huet gewisen, datt déi nei Lecture gutt bannent der normaler Variatioun louch, kee echte Stufenëmschwong, an datt den tatsächlechen Effekt vun der Policy, obschonn real, vill méi kleng war, wéi d'Schlagzeilzuel suggeréiert huet.

**Ëffentlech Verwaltung.** Eng ëffentlech Verkéiersagence huet eng grouss Verbesserung vun der Pünktlechkeet vu Joer zu Joer fir en nei digitaliséiert Fuerplanungssystem gemellt, an huet e eenzegt "Virdrun"-Quartal mat engem eenzegen "Duerno"-Quartal vergläicht. Eng onofhängeg Iwwerpréifung huet festgestallt, datt dat "Virdrun"-Quartal mat enger onverbonner Baustellesperrung zesummegefall war, déi d'Leeschtung am ganzen Netz gedréckt hat, a datt eng méi laang Baseline gewisen huet, datt d'Pünktlechkeet sech scho virum Start vum neie System erholl hat. Dem Agence säi iwwerschafften Rapport huet e ganzt méijäert Kontrolldiagramm benotzt an dem neie System spezifesch eng méi bescheiden, awer méi verdeedegbar Verbesserung zougeschriwwen.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vu statistescher Kompetenz ass vermidde Feelrichtung: eng Organisatioun, déi eng Verbesserung korrekt zouschreift, oder Rausch korrekt als Rausch erkennt, gëtt hir nächst Investitioun do aus, wou se wierklech hëlleft, amplaz engem Phantomeffekt nozejoen. D'Retail-Beispill hei driwwer ass typesch: eng Firma, déi geglaubt huet, hir Review-Policy eleng hätt eng Verbesserung vun 25% gedriwwen, kéint an aner reell Beiträger ënnerinvestéieren, oder de Wäert vun der Policy op eng Aart iwwerschätzen, déi zukünfteg Entscheedungen irreféiert.

D'Gesamtbesëtzkäschte (TCO) vun der statistescher Rigueur sinn meeschtens eng Verréckelung vun der Gewunnecht amplaz nei Tooling: e Median virun engem Duerchschnëtt wielen, eng Stichprouwegréisst kontrolléieren, ier een reagéiert, eng méi laang Baseline plotten, ier een de Sieg erkläert. Dës Gewunnechte kaschten wéineg, fir se unzehuelen, a verhënneren déi vill gréisser, méi schwéier z'entdeckend Käschte vun Entscheedungen, déi op selbstséiere, falschen Konklusioune gemaach ginn.

## Anti-Musteren a Falen

- **E Duerchschnëtt op schiefen zäitbaséierten Donnéeë rapportéieren:** verstoppt den typesche Fall an de Schwanz hannert enger eenzeger irreféierender Zuel.
- **Op e Prozentsaz ouni siichtbar Stichprouwegréisst reagéieren:** behandelt Rausch vun enger Handvoll Evenementer, als wier et en stabille, bedeitenden Trend.
- **Eng Interventioun lueden, ouni Réckkéier zum Mëttelwäert auszeschléissen:** e heefegen, liicht ze maachenden, schwéier ze bemierkende Feeler.
- **Kausalitéit aus Korrelatioun behaapten, ouni Confounds ze berécksiichtegen:** iwwerdreiwt, wat d'Donnéeë wierklech ënnerstëtzen.
- **E eenzele Virhier-Nohier-Snapshot vergläichen amplaz eng méi laang Baseline ze plotten:** kann en echten Ëmschwong net vu normaler Variatioun ënnerscheeden.
- **An der Direktiounsberichterstattung méi Präzisioun implizéieren, wéi d'Donnéeë ënnerstëtzen:** invitéiert zu Iwwerreaktioun op Rausch oder zum Ofdinn vun engem reelle Signal.

## Reifegradmodell

- **Niveau 1, Ufank:** Metriken ginn als rau Duerchschnëtter an eenzele Virhier-Nohier-Snapshots rapportéiert, ouni Opmierksamkeet op Stichprouwegréisst, Schiefheet oder Baseline-Variatioun.
- **Niveau 2, Entwécklung:** E puer Analysten wenden informell Mediane oder Perzentiler un, mä et gëtt keng konsequent organisatoresch Praxis, a Confounds ginn selten kontrolléiert.
- **Niveau 3, Standardiséierung:** Mediane a Perzentiler sinn de Standard fir schief zäitbaséiert Metriken; Stichprouwegréissten ginn organisatiounswäit nieft prozentbaséierte Metriken ugewisen.
- **Niveau 4, Management:** Kontrolldiagrammer mat historesche Baselines sinn Standardpraxis fir all Behaaptung vun engem echten Ëmschwong; Confounding-Variabele ginn aktiv berécksiichtegt, ier kausal Behaaptunge an der Berichterstattung gemaach ginn.
- **Niveau 5, Orchestratioun:** Statistesch Rigueur ass an d'Tooling selwer agebaut, Dashboards rendere standardméisseg Perzentiler a Kontrollbänner, an d'Organisatioun kann beweisen, datt eng spezifesch fréier Entscheedung korrigéiert gouf, well eng statistesch naiv Lecture gefaange gouf, ier se d'Strategie geformt huet.

## Iddie fir d'Diskussioun

1. Wéi eng vun eise aktuelle Dashboard-Schlagzeilen géif anescht ausgesinn, wa mir en Duerchschnëtt duerch e Median ersetzen?
2. Hu mir jee eng Entscheedung geännert, well e Prozentsaz sech als vill méi kleng Stichprouf erausgestallt huet, wéi mir ugeholl haten?
3. Wat ass eng rezent "mir hunn dës Metrik verbessert"-Geschicht, déi mir op Réckkéier zum Mëttelwäert nei ënnersiche sollten?
4. Wou kéinte zwou vun eise Metriken duerch eng verstoppte drëtt Ursaach korreléiert sinn, amplaz datt déi eng déi aner dréit?
5. Weise eis wichtegst Charts e normale Variatiounsberäich, oder just eng eenzeg Trendlinn?

## Wichtegst Erkenntnisser

- Bevorzugt **Mediane a Perzentiler** virun Duerchschnëtter bei schiefen, zäitbaséierten Engineering-Metriken.
- Behandelt e **Prozentsaz aus enger klenger Stichprouf** als rauschend, a sot dat explizit, amplaz drop als stabilen Trend ze reagéieren.
- Oppasse op **Réckkéier zum Mëttelwäert**, ier Dir eng Interventioun fir eng Verbesserung luewt, déi enger ongewéinlech schlechter Lecture gefollegt ass.
- **Korrelatioun ass keng Kausalitéit**; sicht aktiv no Confounding-Variabelen, ier Dir eng kausal Behaaptung maacht.
- Benotzt e **Kontrolldiagramm mat enger reeller historescher Baseline**, keen eenzele Virhier-Nohier-Snapshot, fir en echten Ëmschwong vu normalem Rausch ze ënnerscheeden.

## Referenzen a weiderféierend Lektür

- *The Signal and the Noise*, vum Nate Silver (echt Signal vu Rausch an onperfekten Donnéeën ënnerscheeden).
- *How to Measure Anything*, vum Douglas W. Hubbard (statistescht Denken fir organisatoresch Moossung).
- *Understanding Variation: The Key to Managing Chaos*, vum Donald J. Wheeler (Kontrolldiagrammer an d'Ënnerscheedung tëscht Common-Cause- a Special-Cause-Variatioun).
- *Thinking, Fast and Slow*, vum Daniel Kahneman (kognitiv Biaisen, dorënner Réckkéier zum Mëttelwäert an d'Illusioun vun der kausaler Erzielung).
- *The Visual Display of Quantitative Information*, vum Edward R. Tufte (éierlech, integer Presentatioun vu quantitativen Donnéeën).
