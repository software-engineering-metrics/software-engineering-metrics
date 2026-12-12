# 8.2 Tooling-Landschaft: Bauen versus Kafen

## Iwwerbléck a Motivatioun

All Organisatioun, déi dem Buch seng Orientéierung ëmsetzt, steet schlussendlech virun enger praktescher Infrastrukturentscheedung: Metrik-Tooling intern bauen, eng kommerziell Engineering-Analytics-Plattform kafen oder, an der Praxis am heefegsten, iergendeng Kombinatioun vun allen zwee. Dëst Thema behandelt dës Entscheedung mat där selwechter Rigueur, déi Thema 5.5 op all aner Engineering-Investitioun applizéiert: eng éierlech Käschten-Nëtzen-Analyse, spezifesch fir d'Skala vun Ärer Organisatioun, Är bestehend Donnéequellen an déi spezifesch Metriken aus dësem Buch, déi Dir tatsächlech wëllt verfollegen, amplaz eng Standardäntwert, déi onofhängeg vum Kontext uniform gëllt.

De Maart fir kommerziell Engineering-Analytics-Tooling ass wesentlech gereift, a vill Plattforme bidden elo solid, gréisstendeels automatiséiert Instrumentéierung fir d'DORA-Metriken (Deel 2), Pull-Request- a Review-Donnéeën (Thema 2.9) an ëmmer méi Entwéckler-Erfahrungs-Ëmfro-Infrastruktur (Thema 3.7). Dës Reifung huet de Kalkül fir vill Organisatiounen Richtung Kafen op d'mannst vun der Grondschicht verréckelt, awer si huet déi wierklech Virdeeler vun der Bau-Optioun fir spezifesch, ugepasste Besoine net eliminéiert, besonnesch ronderëm d'Resultat-Telemetrie, vun där Thema 7.4 argumentéiert, datt se elo dat noutwendegt Zentrum vun engem Metrikprogramm ass, déi dacks déi am mannsten standardiséiert, am meeschte organisatiounsspezifesch Moossungskategorie ass, déi dëst Buch ofdeckt.

Fir grouss Equipë huet dës Entscheedung reell, lafend Konsequenze fir Budget an Engineering-Kapazitéit. Entreprisen musse Metrik-Tooling dacks iwwer eng wierklech heterogen Landschaft vu Legacy- a modernen Systemer integréieren, wat de Bauen-oder-Kafen-Kalkül bedeitend formt; ëffentlech Organisatiounen stinn dacks Beschaffungsaschränkungen an Uefuerderunge vun Datesouveränitéit oder Sécherheet géigeniwwer, déi materiell beaflossen, wéi eng kommerziell Optiounen iwwerhaapt machbar sinn, a déi d'Entscheedung heiansdo Richtung Bauen oder Richtung spezifesch, gepréift Verkeefer kippen, onofhängeg dovun, wat eng reng Käschten-Nëtzen-Analyse eleng suggeréiere géif.

## Grondprinzipien

- **Dat ass selten eng Alles-oder-Näischt-Entscheedung.** Déi meescht reife Metrikprogrammer kombinéieren kaaft Tooling fir gutt standardiséiert Metriken mat gebauter Tooling fir organisatiounsspezifesch Resultat-Telemetrie.
- **Kaaft fir gutt standardiséiert, breet gebrauchte Metriken; baut fir wierklech organisatiounsspezifesch.** DORA-Metriken a Pull-Request-Analytics sinn Commodity-Territoire; Är spezifesch Geschäftsresultat-Korrelatioun (Thema 5.3) normalerweis net.
- **Donnéebesëtz an Portabilitéit sinn esou wichteg wéi de Featureverglach.** E Tool, dat Är Metrikdonnéeë asperrt, ass e dauerhaft Risiko, net nëmmen eng Unbequemlechkeet.
- **Integratiounskäschte ginn an enger Bauen-oder-Kafen-Analyse dacks ënnerschat,** fir allen zwou Optiounen.
- **Beschaffungs-, Sécherheets- an Datesouveränitéitsaschränkunge kënnen eng reng Käschten-Nëtzen-Berechnung iwwerstëmmen,** besonnesch fir ëffentlech Organisatiounen.

## Recommandatiounen

### Fir d'Commodity-Schicht kafen: DORA-, Review- an Ëmfro-Infrastruktur

Fir Metrikfamilljen mat reifem, breet verfügbarem kommerziellem Tooling, DORA-Metriken-Instrumentéierung (Deel 2), Pull-Request- a Code-Review-Analytics (Thema 2.9) an Entwéckler-Erfahrungs-Ëmfro-Plattformen (Thema 3.7), ass Kafen fir déi meescht Organisatiounen ënner enger gewësser Skala normalerweis déi besser wirtschaftlech Wiel, well d'Bauen vun äquivalenter Infrastruktur Engineering-Opwand duplizéiert, an deen vill Verkeefer schonn staark investéiert hunn, mat limitéierter wierklecher Differenzéierung, déi duerch d'Bauen vun enger eegener Versioun méiglech ass.

### Fir wierklech organisatiounsspezifesch Resultat-Telemetrie bauen

Fir d'Resultatmetriken, vun deenen Thema 7.4 argumentéiert, datt se dem Schwéierpunkt vun Ärem Metrikprogramm solle sinn, Geschäftsresultat-Korrelatioun (Thema 5.3), Feature-Adoptioun un Äre spezifesche Produkt gebonnen (Thema 5.2), Unit Economics un Är spezifesch Käschtestruktur gebonnen (Thema 5.4), ass kommerziellt Tooling vill manner standardiséiert a ka dacks Är organisatiounsspezifesch Geschäftslogik an Är Donnéemodell net ouni extensiv, deier Upassung erfaassen, déi um Enn méi kosche kéint, wéi déi äquivalent Fäegkeet intern mat voller Kontroll iwwer d'Resultat ze bauen.

### Donnéebesëtz an Portabilitéit evaluéieren, ier Dir Iech un e Verkeefer bannt

Ier Dir e kommerzielle Kontrakt ennerschreift, bestätegt, datt Dir Är ganz historesch Metrikdonnéeë an engem benotzbaren, Standardformat exportéiere kënnt, a versteet, wat mat dësen Donnéeën a hirer Geschicht geschitt, wann Dir de Verkeefer wiesselt oder de Service ofbriecht. Eng Verkeefer-Bezéiung, déi duerch Donnée-[Lock-in](https://en.wikipedia.org/wiki/Vendor_lock-in) schwéier ze verloossen gëtt, ass en dauerhaft organisatoresch Risiko, net nëmmen eng Unbequemlechkeet, an dës Evaluatioun verdéngt déiselwecht Eescht wéi all aner bedeitend, méijäreg Infrastrukturverflichtung.

### Realistesch fir Integratiounskäschten op béide Säite vun der Entscheedung budgetéieren

Egal ob Dir baut oder kaaft, Integratiounskäschten, d'Verbindung vum Tool mat Ärer tatsächlecher Versiounskontroll, CI/CD, Incident-Verfollegung a Geschäftssystemer, ginn an der initialer Planung fir all Wee dacks ënnerschat. Budgetéiert dës Integratiounsaarbecht explizit als eegestänneg, bedeitende Posten an Ärer Bauen-oder-Kafen-Analyse, amplaz unzehuelen, datt e kommerzielt Tool direkt mat minimalem Setup funktionéiert, oder datt d'Integratiounskäschte vun enger Eegeléisung eng kleng Ergänzung zu hire Entwécklungskäschte sinn.

### Beschaffungs-, Sécherheets- a Souveränitéitsaschränkungen explizit a fréi berécksiichtegen

Fir ëffentlech a reguléiert Entreprise-Organisatioune kënnen Uefuerderunge vun der Datesouveränitéit, Sécherheetszertifizéierungsbedarf a Beschaffungsprozesser bestëmmt kommerziell Optiounen materiell aschränken oder eliminéieren, onofhängeg vun hirer Featurequalitéit, a kippen d'Entscheedung heiansdo Richtung Bauen oder Richtung eng méi kleng Rei vu spezifesch gepréiften Verkeefer. Identifizéiert dës Aschränkunge explizit a fréi am Evaluatiounsprozess, amplaz se eréischt ze entdecken, nodeems scho bedeitend Evaluatiounsopwand an eng Optioun gaangen ass, déi sech als net machbar erausstellt, aus Grënn, déi näischt mat hirer tatsächlecher Fäegkeet ze dinn hunn.

## Ofwäiungen: Virdeeler an Nodeeler

| Usaz | Virdeeler | Nodeeler |
| --- | --- | --- |
| Kommerziellt Tooling kafen | Séier ze deployéieren, reift Featureset, vum Verkeefer ënnerhalen | Manner ugepasst fir organisatiounsspezifesch Resultatmetriken; potenziellen Lock-in |
| Intern Tooling bauen | Voll ugepasst, voll Donnéebesëtz a Kontroll | Bedeitend, lafend Engineering-Investitioun; duplizéiert Opwand fir Commodity-Metriken |
| Hybrid: Commodity-Schicht kafen, Resultat-Schicht bauen | Balanceiert Käschteneffizienz mat wierklecher Upassung, wou se am meeschte wichteg ass | Brauch Integratiounsaarbecht, fir kaaft a gebaut Komponenten kohärent ze verbannen |
| Alles kafen, dorënner Resultat-Telemetrie, duerch extensiv Verkeefer-Upassung | Eng eenzeg Verkeefer-Bezéiung, potenziell méi einfach Beschaffung | Kann esou deier ginn wéi Bauen, mat manner endgülteger Kontroll iwwer d'Resultat |

D'zentral Spannung ass **Upassungsbedarf versus Entwécklungskäschten**. D'Metriken, déi am meeschten vun der Upassung profitéieren, Resultat-Telemetrie spezifesch un Äert Geschäft gebonnen, sinn och déi deierst fir gutt ze bauen; d'Metriken, déi am bëllegsten ze kafen sinn, DORA- a Review-Analytics, sinn och déi, wou wierklech Upassung am mannsten wichteg ass. Léist d'Spannung, andeems Dir d'Entscheedung direkt un dëst Muster ugläicht: kaaft, wou Standardiséierung Iech gutt déngt, baut, wou Äre spezifesche Kontext et wierklech verlaangt, a budgetéiert d'Integratiounskäschten op béide Säite vun där Opdeelung realistesch.

## Froen fir mat Ärem Team ze diskutéieren

1. **Géife mir fir all Metrikfamill, déi dëst Buch ofdeckt, wierklech vun der Upassung profitéieren, oder géif e standardiséiert kommerziellt Tool eis genausou gutt déngen?** Gitt Deeler 2 bis 6 explizit duerch a sortéiert all Metrikfamill op Basis vun dësem spezifeschen Test an eng Kaaf- oder Baukolonn.

2. **Hu mir d'Optiounen fir Donnéeexport a Portabilitéit vun eisem aktuelle oder potenziellem Verkeefer evaluéiert, oder huele mir un, mir kéinte einfach goen, wa mir missten?** Kontrolléiert dat direkt amplaz et unzehuelen; Donnée-Lock-in gëtt dacks eréischt entdeckt, wann eng Organisatioun tatsächlech probéiert, ze wiesselen.

3. **Huet eis ursprénglech Bauen-oder-Kafen-Analyse Integratiounskäschten realistesch berécksiichtegt, oder huet se sech haaptsächlech op Lizenzgebühre versus Entwécklungsstonne konzentréiert?** Kuckt eng rezent Tooling-Entscheedung nei un a kontrolléiert, ob d'Integratiounskäschte wierklech geschat oder bedeitend ënnerschat goufen.

4. **Stinn mir Beschaffungs-, Sécherheets- oder Datesouveränitéitsaschränkungen géigeniwwer, déi bestëmmt kommerziell Optiounen onofhängeg vun hirer Featurequalitéit eliminéiere wäerten?** Identifizéiert dës Aschränkungen explizit virun, net no, bedeitendem Evaluatiounsopwand an Optiounen, déi sech als net machbar erausstelle kéinten.

5. **Ass eis aktuell Tooling-Landschaft en bewosst Hybrid, dat Bauen a Kafen dohin passt, wou all eent Sënn mécht, oder ass se duerch ad hoc, individuell raisonabel Entscheedunge mat der Zäit entstanen?** Sidd éierlech doriwwer, wéi eng Muster Är aktuell Situatioun tatsächlech beschreift.

6. **Wat géif et eis, un Opwand a Risiko, kaschten, eise aktuelle Metrik-Tooling-Verkeefer haut ze wiesselen, wa mir missten?** Dës konkret Fro testet Är tatsächlech aktuell Exposition géintiwwer dem Risiko vum Donnée-Lock-in, iwwer dat eraus, wat d'Kontraktbedingunge vum Verkeefer nominal verspriechen.

## Sekteure-Perspektiv

**Startup.** Kaaft op dëser Skala standardméisseg Commodity-Tooling; ugepasst Metrik-Infrastruktur ze bauen ass selten eng gutt Notzung vu knapper fréier Engineering-Kapazitéit, wann reift, bëlleg kommerziell Optiounen speziell fir DORA- a Review-Metriken existéieren. Reservéiert all Bauopwand fir déi eenzeg Resultatmetrik (Thema 5.3), déi de Kärwäert vun Ärem Produkt am direktste reflektéiert.

**Kleng Entreprise.** Déi meescht kommerziell Tooling-Optioune skaléieren raisonabel no ënnen a si fir méi kleng Organisatioune zougänglech bepreist; d'Commodity-Schicht ze kafen ass bal ëmmer déi richteg Wiel, an eppes Ugepasst ze bauen ass selten gerechtfäerdegt, bis Är Organisatioun wesentlech gewuess ass a wierklech spezifesch Besoine entwéckelt huet.

**Grouss Entreprise.** Dem Hybrid-Usaz, deen dëst Thema recommandéiert, verdéngt hei seng Komplexitéit: kaaft d'Commodity-Schicht a Skala (dacks mat bedeitendem Verhandlungshiewel fir favorabel Konditiounen), a investéiert bewosst an de Bau vun der organisatiounsspezifescher Resultat-Telemetrie-Schicht, well Är Geschäftslogik an d'Komplexitéit vun Ärem Donnéemodell op dëser Skala normalerweis dat iwwerschreit, wat generesch kommerziellt Tooling ouni extensiv, deier Upassung accommodéiere kann.

**Ëffentlech Verwaltung.** Beschaffungsprozesser, Sécherheetszertifizéierungsufuerderungen an Datesouveränitéitsaschränkunge dominéieren dës Entscheedung dacks méi, wéi e reng Feature- oder Käschtenverglach suggeréiere géif. Zitt Beschaffungs- a Sécherheets-Stakeholder fréi an den Evaluatiounsprozess an, a sidd preparéiert, datt d'Bau-Optioun hei wierklech méi attraktiv ka sinn wéi an engem vergläichbare Privatsekteur-Kontext, spezifesch wéinst dëse Aschränkungen a net, well Bauen u sech besser ass.

## Beispiller

**Grouss Entreprise.** Eng Softwarefirma huet ufanks probéiert, eng voll ugepasst Metrikplattform ze bauen, déi all Metrikfamill vum Deel 2 bis Deel 6 ofdeckt, eng méijäreg Unstrengung, déi bedeitend Engineering-Kapazitéit verbraucht huet an trotzdem hannert reife kommerziellen Offere fir déi standardiséiert DORA- a Review-Metriken spezifesch hannendrun hänke bliwwen ass. Eng iwwerschafft Strategie huet eng kommerziell Plattform fir dës Commodity-Metriken ugeholl, wouduerch d'intern Plattform-Equipe sech exklusiv op de Bau vun der Geschäftsresultat-Korrelatioun an der Unit-Economics-Telemetrie (Themen 5.3, 5.4) konzentréiere konnt, déi wierklech spezifesch fir dem Betrib säi Geschäftsmodell waren, a déi keen kommerzielle Tool direkt hätt kënnen ubidden. Dësen Hybrid-Usaz huet bannent engem eenzege Joer e méi komplett, méi wierklech nëtzlecht Metrikprogramm geliwwert wéi d'Alles-Bau-Strategie no zwee.

**Ëffentlech Verwaltung.** Dem initialen Evaluatioun vu kommerziellen Engineering-Analytics-Plattforme vun enger Bundesagence huet fonnt, datt kee vun de verfügbare Verkeefer dem Agence seng Datesouveränitéitsufuerderunge erfëlle konnt, déi virgeschriwwen hunn, datt all Engineering-Metrikdonnéeë a spezifeschen, zertifizéierte Regierungsdatenzenteren bleiwe mussen. Amplaz d'Kaaf-Optioun komplett opzeginn, huet d'Agence eng méi kleng Ënnergrupp vu Verkeefer identifizéiert, déi Regierungs-zertifizéiert, souverän Cloud-Deployment-Optiounen ubidden, zu engem bescheidene Käschtenopschlag iwwer Standard-Kommerzpräisser, an erfollegräich en Hybrid-Programm deployéiert: kaaft Tooling fir d'Commodity-Metrikschicht bannent der erfuerderter Souveränitéitsgrenz, a gebaut intern Tooling fir dem Agence seng spezifesch Bierger-Resultat-Telemetrie-Besoinen, déi kee verfügbare kommerziellen Verkeefer ugeschwat huet, onofhängeg vun de Souveränitéitsiwwerleeungen.

## Businesscase: Motivatiounen, ROI an TCO

De Retour vun enger bewosster Hybrid-Bauen-oder-Kafen-Strategie ass d'Vermeidung vun allen zwee Versoensmodi, déi dem Thema seng Beispiller illustréieren: déi verschwent, méijäreg Engineering-Investitioun, Commodity-Fäegkeet ze bauen, déi um Maart schonn bëlleg existéiert, an d'Frustratioun an d'schlussendlech Upassungskäschten dovunner, e wierklech organisatiounsspezifescht Besoin an en onpassend kommerzielt Tool ze zwéngen. D'Entreprisen-Beispill hei driwwer weist dat konkret: den Hybrid-Usaz huet an engem Joer méi wierklechen Wäert geliwwert wéi d'Alles-Bau-Strategie an zwee.

D'Gesamtbesëtzkäschte (TCO) fir all Wee enthalen Integratiounskäschten, dacks ënnerschat, a, fir kaaft Tooling spezifesch, déi lafend Risikokäschte vum potenzielle Verkeefer-Lock-in, ausser Donnéeportabilitéit gëtt am Viraus vertraglech bestätegt a geschützt. Béid dovunner realistesch ze budgetéieren, amplaz sech schmuel op Lizenzgebühren oder Entwécklungsstonnen eleng ze konzentréieren, produzéiert e vill méi genauent Gesamtkäschtebild fir all Optioun.

## Anti-Musteren a Falen

- **Ugepasst Tooling fir gutt standardiséiert Commodity-Metriken bauen:** duplizéiert Engineering-Opwand, an deen vill Verkeefer schonn staark investéiert hunn.
- **Kommerziellt Tooling fir wierklech organisatiounsspezifesch Resultat-Telemetrie kafen, ouni virdru d'Passung ze kontrolléieren:** riskéiert deier, onpassend Upassung oder e net erfëllt Besoin.
- **Keng Evaluatioun vun Donnéeexport a Portabilitéit, ier ee sech un e Verkeefer bënnt:** riskéiert dauerhaften, deieren Lock-in, deen eréischt entdeckt gëtt, wann ee probéiert, ze goen.
- **Integratiounskäschten op enger Säit vun der Entscheedung ënnerschätzen:** produzéiert e ongenaue Gesamtkäschteverglach an onrealistesch Zäitplänen.
- **Beschaffungs-, Sécherheets- oder Souveränitéitsaschränkungen bis spéit am Evaluatiounsprozess ignoréieren:** verschwent Evaluatiounsopwand op Optiounen, déi sech aus Grënn, déi näischt mat der Fäegkeet ze dinn hunn, als net machbar erausstellen.
- **Dëst als eenzeg, Alles-oder-Näischt-Entscheedung behandelen:** verpasst den Hybrid-Usaz, deen déi gemëscht, tatsächlech Besoine vun de meeschte Organisatiounen am beschte passt.

## Reifegradmodell

- **Niveau 1, Ufank:** Tooling-Entscheedunge ginn ad hoc getraff, ouni bewosst Bauen-oder-Kafen-Analyse oder Berécksiichtegung vun der Donnéeportabilitéit.
- **Niveau 2, Entwécklung:** E bëssen Analyse fënnt statt, mä Integratiounskäschten ginn routinemäisseg ënnerschat an den Hybrid-Usaz gëtt net bewosst berécksiichtegt.
- **Niveau 3, Standardiséierung:** Eng bewosst Hybrid-Bauen-oder-Kafen-Strategie passt Commodity-Metriken un kaaft Tooling an organisatiounsspezifesch Resultat-Telemetrie u gebaut Tooling un, konsequent.
- **Niveau 4, Management:** Donnéeportabilitéit gëtt fir all kaaft Tooling bestätegt a vertraglech geschützt, a Beschaffungs-, Sécherheets- a Souveränitéitsaschränkunge ginn explizit a fréi berécksiichtegt.
- **Niveau 5, Orchestratioun:** D'Tooling-Landschaft vun der Organisatioun reflektéiert eng reif, bewosst Hybrid-Strategie, regelméisseg iwwerpréift, wann kommerziell Offeren an organisatoresch Besoine sech entwéckelen, mat demonstréiertem Wäert souwuel vun de kaafte wéi och de gebaute Komponenten.

## Iddie fir d'Diskussioun

1. Wéi eng vun eise aktuelle Metriken géif am meeschte vun Upassung profitéieren, déi mir aktuell net kréien?
2. Hu mir bestätegt, datt mir eis ganz historesch Metrikdonnéeë exportéiere kéinten, wa mir de Verkeefer missten wiesselen?
3. Huet eis lescht Tooling-Entscheedung Integratiounskäschten realistesch berécksiichtegt?
4. Wéi eng Beschaffungs-, Sécherheets- oder Souveränitéitsaschränkung ënnerschätze mir vläicht?
5. Wéi géif eng bewosst Hybrid-Strategie fir eisen spezifesche Metrikset ausgesinn?

## Wichtegst Erkenntnisser

- Dat ass selten Alles-oder-Näischt; déi meescht reife Programmer **kombinéieren kaaft Tooling fir Commodity-Metriken mat gebauter Tooling fir organisatiounsspezifesch Resultat-Telemetrie**.
- **Kaaft fir standardiséiert Metriken** (DORA, Review-Analytics, Ëmfro-Infrastruktur); **baut fir wierklech organisatiounsspezifesch** Resultatmoossung.
- Evaluéiert **Donnéebesëtz an Portabilitéit,** ier Dir Iech un e Verkeefer bannt; Lock-in ass en dauerhaft Risiko, net nëmmen eng Unbequemlechkeet.
- **Budgetéiert Integratiounskäschten realistesch** op béide Säite vun der Entscheedung; si ginn dacks ënnerschat.
- **Beschaffungs-, Sécherheets- a Souveränitéitsaschränkunge** kënnen eng reng Käschten-Nëtzen-Berechnung iwwerstëmmen, besonnesch fir ëffentlech Organisatiounen.

## Referenzen a weiderféierend Lektür

- *Accelerate: The Science of Lean Software and DevOps*, vum Nicole Forsgren, Jez Humble a Gene Kim (d'Metrikfamilljen, op déi dem Thema seng Bauen-oder-Kafen-Analyse ugewannt gëtt).
- *Cloud FinOps*, vum J.R. Storment a Mike Fuller (Käschtenanalyse-Prinzipie, anwendbar op Tooling-Investitiounsentscheedungen).
- Dem FinOps Framework vun der FinOps Foundation, [finops.org](https://www.finops.org/) (Praktiker-Orientéierung zur Evaluatioun a Verwaltung vu Cloud- a SaaS-Tooling-Käschten).
- Dokumentatioun vum U.S. Federal Risk and Authorization Management Program (FedRAMP): autoritativ Orientéierung zu Sécherheets- a Souveränitéitsufuerderunge fir Regierungs-Cloud-Tooling.
