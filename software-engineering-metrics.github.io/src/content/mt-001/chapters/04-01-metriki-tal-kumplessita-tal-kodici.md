# 4.1 Metriki tal-kumplessità tal-kodiċi

## Ħarsa ġenerali u motivazzjoni

**[Kumplessità ċiklomatika (cyclomatic complexity)](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**, introdotta minn Thomas J. McCabe fl-1976, tgħodd l-għadd ta' mogħdijiet indipendenti mill-fluss tal-kontroll ta' biċċa kodiċi: kull `if`, loop, u fergħa jżidu mal-għadd. Tibqa' l-aktar metrika tal-kumplessità tal-kodiċi użata b'mod wiesa' kważi ħamsin sena wara, flimkien ma' qraba bħall-kumplessità konjittiva (li tagħti piż akbar lill-fluss tal-kontroll nidifikat u diffiċli biex jiġi segwit mill-għadd lineari oriġinali ta' McCabe) u l-fond tan-nidifikazzjoni. Dawn il-metriki jaqsmu għarfien ġenwin u vvalidat: kodiċi b'aktar mogħdijiet indipendenti minnu huwa aktar diffiċli biex jiġi ttestjat għal kollox, aktar diffiċli biex tirraġuna dwaru, u, f'deċennji ta' riċerka empirika, b'mod li jitkejjel aktar probabbli li jkun fih difetti.

Dan is-suġġett jittratta dak l-għarfien b'rispett reali waqt li jittratta wkoll il-limiti tiegħu b'serjetà ugwali. Il-metriki tal-kumplessità jkejlu proprjetà speċifika waħda tal-kodiċi, u bażi ta' kodiċi tista' tkun sempliċi skont kull metrika tal-kumplessità waqt li xorta tkun iddisinjata ħażin, imsemmija ħażin, jew kunċettwalment inkoerenti b'modi li l-ebda algoritmu li jgħodd il-friegħi ma jista' jinduna bihom. Bil-kontra, xi problemi irriduċibbilment kumplessi ġenwinament jeħtieġu kodiċi kumpless biex jiġu solvuti b'mod korrett, u tim taħt pressjoni biex jimminimizza punteġġ ta' kumplessità jista' jipproduċi kodiċi li jikseb punteġġ tajjeb waqt li fil-fatt ikun aktar diffiċli biex tifhmu, billi jifrex kumplessità essenzjali fuq aktar fajls u saffi ta' indirezzjoni aktar milli jnaqqasha.

Għal timijiet kbar, il-metriki tal-kumplessità jiggwadanjaw postu bħala għodda ta' triage: mod biex issib, fost eluf ta' fajls, is-subsett żgħir l-aktar probabbli li jippremja ħarsa aktar mill-qrib, mhux bħala verdett waħdieni dwar il-kwalità tal-kodiċi. L-organizzazzjonijiet tal-intrapriża u tal-gvern li jżommu bażijiet ta' kodiċi kbar wisq biex xi individwu jkun qrahom sħaħ jiddependu fuq din il-funzjoni ta' triage biex jidderieġu sforz skars ta' refactoring u reviżjoni fejn se jagħmel l-aktar ġid.

## Prinċipji ewlenin

- **Il-metriki tal-kumplessità jbassru d-diffikultà tat-testjar u tad-difetti; ma jkejlux il-kwalità direttament.** Ittrattahom bħala input wieħed, mhux verdett.
- **Punteġġ tal-kumplessità huwa espost għall-manipulazzjoni permezz tal-offuskazzjoni, mhux biss simplifikazzjoni ġenwina.** Li tifrex il-kumplessità fuq aktar fajls jista' jbaxxi l-punteġġ mingħajr ma fil-fatt jagħmel il-kodiċi aktar faċli biex tifhmu.
- **Xi kumplessità hija essenzjali, mhux aċċidentali.** Problema ġenwinament diffiċli tista' teħtieġ kodiċi ġenwinament kumpless; l-għan huwa li timminimizza l-kumplessità aċċidentali, mhux li telimina l-kumplessità kollha mingħajr distinzjoni.
- **Uża l-metriki tal-kumplessità għat-triage, mhux bħala scorecard individwali jew tat-tim.** Jindikaw fejn tħares, mhux lil min twaħħal.
- **It-tendenza u l-valuri estremi huma aktar importanti minn kwalunkwe limitu assolut.** Tendenza li titla' jew valur estrem huwa aktar azzjonabbli minn medja waħda tat-tim kollu.

## Rakkomandazzjonijiet

### Uża l-metriki tal-kumplessità biex tagħmel triage tal-isforz tar-reviżjoni u r-refactoring

Ħaddem analiżi tal-kumplessità fuq il-bażi tal-kodiċi u uża r-riżultati biex tipprijoritizza fejn ħarsa umana aktar mill-qrib jew investiment fir-refactoring iħallas l-aktar: funzjonijiet jew fajls li jiksbu punteġġ ferm 'il fuq mill-firxa tipika tal-bażi tal-kodiċi nnifisha huma l-postijiet bl-ogħla valur biex tħares lejhom l-ewwel. Dan l-użu tat-triage, li ssib fejn tħares, huwa l-aktar applikazzjoni difendibbli u siewja tal-metriki tal-kumplessità, ferm aktar milli tużahom bħala bieb assolut ta' għadda/falla.

### Issettja l-limiti relattivament għall-bażi tal-kodiċi tiegħek, mhux numru universali

Il-limiti assoluti tal-kumplessità misluta mingħajr kritika mill-konvenzjoni tal-industrija (punteġġ ta' kumplessità ta' għaxra huwa regola prattika ċċitata komunement) jistgħu jkunu jew tolleranti wisq jew stretti wisq skont id-dominju tiegħek: parser jew magna tar-regoli jistgħu jkollhom kumplessità bażi leġittimament ogħla minn servizz CRUD tipiku. Ikkalibra l-limiti tiegħek kontra d-distribuzzjoni attwali tal-bażi tal-kodiċi tiegħek, u ttratta ksur ta' limitu bħala stedina biex tħares aktar mill-qrib, mhux falliment awtomatiku tal-build, sakemm it-tim tiegħek ma jkunx għażel deliberatament dik il-politika aktar stretta b'għarfien sħiħ tal-kompromessi tagħha.

### Oqgħod attent għall-manipulazzjoni permezz tad-dekompożizzjoni mingħajr simplifikazzjoni ġenwina

L-aktar mod komuni li l-punteġġi tal-kumplessità jiġu manipulati huwa l-mudell ta' sostituzzjoni tas-suġġett 1.2 applikat għal din il-metrika speċifika: li taqsam funzjoni waħda ġenwinament kumplessa f'diversi funzjonijiet iżgħar li individwalment jiksbu punteġġ tajjeb, waqt li s-sistema kollha tibqa' diffiċli daqstant biex tifhimha, jew xi drabi ssir aktar diffiċli, għax il-loġika issa hija mifruxa fuq aktar fajls b'aktar indirezzjoni bejniethom. Qabbel il-metriki tal-kumplessità ma' reviżjoni kwalitattiva ta' jekk id-dekompożizzjoni ġenwinament iċċaratx il-kodiċi, jew jekk biss ċaqalqet il-kumplessità x'imkien fejn il-metrika ma setgħetx tibqa' taraha.

### Iddistingwi l-kumplessità essenzjali mill-kumplessità aċċidentali qabel ma tirreaġixxi

Qabel ma tittratta punteġġ għoli tal-kumplessità bħala problema li trid tiġi rranġata, staqsi jekk il-problema sottostanti ġenwinament teħtieġx dak il-għadd ta' mogħdijiet indipendenti, il-loġika ta' kalkolu tal-kodiċi tat-taxxa leġittimament għandha ħafna friegħi, per eżempju, jew jekk il-kumplessità tiġix minn kawżi li jistgħu jiġu evitati: kundizzjonali nidifikati fil-fond li setgħu jiġu ċċattjati, loġika duplikata li setgħet tiġi kkonsolidata, jew konfini ta' responsabbiltà mhux ċari li setgħu jiġu disinjati mill-ġdid. It-tieni kategorija biss hija problema ġenwina ta' kwalità li din il-metrika għandha tmexxik biex tirranġa.

### Segwi t-tendenza u l-valuri estremi, mhux biss medja stampa

Punteġġ medju tal-kumplessità fuq il-bażi tal-kodiċi kollha li jiċċaqlaq ftit rarament huwa azzjonabbli waħdu; il-kumplessità ta' fajl speċifiku li titla' b'mod qawwi fuq diversi bidliet, jew numru żgħir ta' valuri estremi ħafna f'bażi ta' kodiċi li inkella tkun tajba, huma sinjali ferm aktar utli. Segwi kemm it-tendenza maż-żmien kif ukoll id-denb tal-valuri estremi, u użahom biex tqanqal investigazzjoni speċifika u mmirata aktar milli inizjattiva wiesgħa u mhux iffokata ta' tnaqqis tal-kumplessità.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Limitu assolut universali | Sempliċi, konsistenti, faċli biex jiġi awtomatizzat | Jinjora d-differenzi leġittimi tad-dominju; jista' jiġi manipulat bid-dekompożizzjoni |
| Limitu relattiv għall-bażi tal-kodiċi | Kalibrat aħjar għall-kuntest attwali | Jeħtieġ aktar setup u rikalibrazzjoni perjodika |
| Kumplessità bħala bieb awtomatizzat tal-build | Jinforza l-konsistenza mingħajr spiża ta' reviżjoni umana | Jista' jimblokka kodiċi leġittimament kumpless iżda ddisinjat tajjeb, jew jippremja dekompożizzjoni offuskata |
| Kumplessità bħala sinjal ta' triage għal reviżjoni umana | Taqbad problemi ġenwini ta' kwalità li d-dekompożizzjoni waħedha kienet titlef | Teħtieġ aktar ħin ta' reviżjoni umana minn bieb awtomatizzat għal kollox |

It-tensjoni ċentrali hija **awtomazzjoni kontra ġudizzju**. Bieb awtomatizzat għal kollox tal-kumplessità huwa rħis biex jiġi infurzat u konsistenti, iżda jista' kemm jimblokka kodiċi leġittimament kumpless u ddisinjat tajjeb u jippremja dekompożizzjoni superfiċjali li timmanipula l-punteġġ mingħajr ma ġenwinament tissimplifika xi ħaġa. Solvi t-tensjoni billi tuża analiżi awtomatizzata tal-kumplessità biex tiġib fil-wiċċ kandidati għar-reviżjoni, u billi tirriżerva l-ġudizzju attwali, din il-kumplessità hija essenzjali jew aċċidentali, dan ir-refactor ċċara ġenwinament jew biss rilokat il-kumplessità, għal reviżur uman aktar milli bieb awtomatizzat iebes waħdu.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Il-limiti tagħna tal-kumplessità huma kkalibrati għad-distribuzzjoni attwali tal-bażi tal-kodiċi tagħna stess, jew misluta mingħajr kritika minn konvenzjoni ġenerika tal-industrija?** Iġbed id-distribuzzjoni reali tal-kumplessità tal-bażi tal-kodiċi tiegħek u ċċekkja jekk il-limiti kurrenti tiegħek jagħmlux sens kontriha, aktar milli tassumi li numru ċċitat komunement japplika universalment għad-dominju tiegħek.

2. **Qatt rajna funzjoni maqsuma f'diversi iżgħar mingħajr ma l-kodiċi li rriżulta fil-fatt sar aktar faċli biex tifhmu?** Dan huwa l-aktar sinjal ċar tal-mudell ta' manipulazzjoni tad-dekompożizzjoni li dan is-suġġett iwissi dwaru. Ħares lejn refactor reċenti mmexxi primarjament minn punteġġ ta' kumplessità u evalwa onestament jekk tejjibx il-fehma ġenwina.

3. **Fejn fil-bażi tal-kodiċi tagħna l-kumplessità hija essenzjali għall-problema, u fejn hija aċċidentali u tista' tiġi rranġata?** Għaddi mill-valuri estremi tiegħek bl-ogħla kumplessità u aqsamhom f'dawn iż-żewġ kategoriji b'mod espliċitu, peress li biss it-tieni kategorija tirrappreżenta problema ġenwina u azzjonabbli ta' kwalità.

4. **Nużaw il-metriki tal-kumplessità biex nagħmlu triage tal-isforz tar-reviżjoni, jew bħala bieb awtomatizzat iebes bl-ebda ġudizzju uman involut?** Iddiskuti jekk l-approċċ kurrenti ta' infurzar tiegħek iħallix lok għad-distinzjoni essenzjali-kontra-aċċidentali li dan is-suġġett jirrakkomanda, jew jekk jittrattax kull ksur b'mod identiku irrispettivament mill-kuntest.

5. **Punteġġ ta' kumplessità qatt intuża, anke b'mod informali, biex tiġġudika l-kwalità tax-xogħol ta' inġinier individwali?** Dan jirriskja l-istess nassa tal-evalwazzjoni individwali li s-suġġett 3.4 iwissi dwarha għall-metriki tal-attività, applikata hawn minflok għall-metriki tal-kodiċi, u jistieden l-istess rispons ta' manipulazzjoni.

6. **Kif tidher it-tendenza tal-kumplessità tagħna matul l-aħħar sena għall-fajls l-aktar kritiċi u l-aktar mibdula tagħna?** Għaqqad dan mal-analiżi tal-churn u tal-hotspots mis-suġġett 4.3, peress li fajl li huwa kemm kumpless ħafna kif ukoll mibdul ta' spiss jixirqilu attenzjoni ferm qabel wieħed li huwa kumpless iżda rarament jintmess.

## Perspettiva skont is-settur

**Startup.** Il-metriki tal-kumplessità normalment huma inqas urġenti f'din l-iskala; id-daqs tal-bażi tal-kodiċi huwa żgħir biżżejjed li l-familjarità informali ta' spiss tissostitwixxi l-kejl formali. Id-drawwa li jixraq li tiġi adottata kmieni hija sempliċement li tmexxi skan tal-kumplessità kultant biex taqbad fajl speċifiku li bil-kwiet qed isir diffiċli biex jiġi mmaniġġjat qabel ma t-tim jikber wisq biex jinnota b'mod informali.

**Negozju żgħir.** Il-biċċa l-kbira tal-għodod moderni ta' analiżi statika jirrapportaw metriki tal-kumplessità bħala parti minn setup usa' ta' linting, b'xejn jew bi prezz baxx; uża l-output bħala sinjal perjodiku ta' triage aktar milli tinvesti f'għodda dedikata. Iffoka l-attenzjoni fuq il-fajls tiegħek modifikati l-aktar spiss l-ewwel.

**Intrapriża.** Il-metriki tal-kumplessità fi skala huma l-aktar siewja meta jiġu magħquda mad-data tal-churn (suġġett 4.3) biex tipprijoritizza l-investiment fir-refactoring fuq bażi ta' kodiċi kbira wisq biex xi individwu jiskrutinjaha manwalment. Ikkalibra l-limiti għal kull servizz jew dominju aktar milli tapplika numru wieħed fuq l-organizzazzjoni kollha, peress li l-kumplessità leġittima tvarja ħafna fuq tipi differenti ta' sistemi.

**Gvern.** Is-sistemi tal-gvern li jgħixu fit-tul ta' spiss jakkumulaw kumplessità gradwalment fuq snin jew deċennji ta' bidliet inkrementali fir-rekwiżiti, u awditu tal-kumplessità jista' jkun għodda persważiva u konkreta biex tiġġustifika investiment fil-modernizzazzjoni jew fir-refactoring lill-partijiet interessati li inkella jistgħu jaraw is-sistema bħala sempliċement "taħdem" u għalhekk mhux ta' min tinvesti fiha.

## Eżempji

**Intrapriża.** Kumpanija li tipproċessa l-pagamenti mexxiet awditu tal-kumplessità fuq il-bażi tal-kodiċi kollha għall-ewwel darba u sabet funzjoni waħda ta' validazzjoni ta' tranżazzjonijiet b'punteġġ ta' kumplessità ċiklomatika aktar minn għaxar darbiet il-medjan tal-bażi tal-kodiċi. L-investigazzjoni sabet li l-kumplessità kienet kważi għal kollox aċċidentali: snin ta' trattament ta' każijiet speċjali miżjud b'inkrementi għal fornituri speċifiċi tal-pagamenti kienu akkumulaw f'kundizzjonali nidifikati fil-fond li setgħu jiġu ristrutturati f'mudell ta' strateġija aktar nadif li jifred il-loġika speċifika għall-fornitur. Ir-refactor, ipprijoritizzat direttament għax l-awditu tal-kumplessità identifikah bħala l-mira bl-ogħla valur waħdanija fil-bażi tal-kodiċi, naqqas il-punteġġ tal-kumplessità tal-funzjoni b'aktar minn 80% u, aktar importanti, naqqas ir-rata tad-difetti f'dik il-mogħdija speċifika tal-kodiċi b'mod li jitkejjel matul iż-żewġ kwarti ta' wara.

**Gvern.** Il-magna ta' kalkolu tal-benefiċċji li ilha deċennji ta' awtorità tat-taxxa kisbet punteġġ għoli ħafna fuq il-metriki tal-kumplessità fuq kważi kull funzjoni, li wasslet għal assunzjoni inizjali li s-sistema kollha kellha bżonn riktiba mill-bidu. Reviżjoni aktar mill-qrib, funzjoni b'funzjoni, li tiddistingwi l-kumplessità essenzjali mill-aċċidentali sabet li l-biċċa l-kbira tal-kumplessità ġenwinament irriflettiet ir-regoli legali sottostanti, li verament kellhom daqshekk friegħi leġittimi u każijiet speċjali mitluba mil-liġi, waqt li subsett iżgħar ġie minn duplikazzjoni li setgħet tiġi evitata fuq mogħdijiet simili ta' kalkolu. It-tim immira biss is-subsett tal-kumplessità aċċidentali għar-refactoring, billi evita riktiba mill-ġdid sħiħa u għalja u riskjuża waqt li xorta tejjeb b'mod sinifikanti l-oqsma l-aktar problematiċi tas-sistema.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq l-użu tajjeb tal-metriki tal-kumplessità huwa investiment immirat u ta' valur għoli fir-refactoring: l-eżempju tal-kumpanija tal-pagamenti hawn fuq juri tiswija waħda mmirata tajjeb, identifikata permezz tal-analiżi tal-kumplessità, li naqqset b'mod li jitkejjel id-difetti eżattament fil-mogħdija tal-kodiċi bl-ogħla riskju, bi frazzjoni tal-ispiża li inizjattiva wiesgħa u mhux immirata ta' refactoring kienet teħtieġ.

L-ispiża totali tas-sjieda hija baxxa: il-biċċa l-kbira tal-katini tal-għodda moderni tal-iżvilupp jikkalkulaw metriki tal-kumplessità awtomatikament bħala parti mill-analiżi statika (suġġett 4.4), u l-investiment reali huwa l-ħin tal-ġudizzju uman biex tinterpreta r-riżultati b'mod korrett, billi tiddistingwi l-kumplessità essenzjali mill-aċċidentali u taqbad il-manipulazzjoni tad-dekompożizzjoni, aktar milli xi spiża ġdida sinifikanti ta' għodda.

## Anti-mudelli u nases

- **Tittratta punteġġ tal-kumplessità bħala verdett dirett tal-kwalità:** ikejjel proprjetà speċifika waħda, mhux il-kwalità ġenerali tal-kodiċi.
- **Taqsam funzjoni biex timmanipula l-punteġġ mingħajr simplifikazzjoni ġenwina:** il-mudell ta' manipulazzjoni tad-dekompożizzjoni li dan is-suġġett isemmi speċifikament.
- **Tapplika limitu universali mingħajr ma tikkalibra għall-bażi tal-kodiċi tiegħek stess:** tipproduċi infurzar tolleranti wisq jew strett wisq skont id-dominju.
- **Tuża metriki tal-kumplessità biex tevalwa individwalment lill-inġiniera:** tistieden manipulazzjoni u tapplika ħażin metrika maħsuba għat-triage, mhux għall-ġudizzju.
- **Tittratta l-kumplessità kollha bħala li tista' tiġi rranġata bl-istess mod:** il-kumplessità essenzjali minn problema ġenwinament diffiċli mhix difett li trid teliminah.
- **Tinjora t-tendenza u l-valuri estremi favur medja ċatta fuq il-bażi tal-kodiċi kollha:** tlef is-sinjal l-aktar azzjonabbli li din il-familja ta' metriki tipprovdi.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-kumplessità ma titkejjelx, jew titkejjel b'limitu universali ġeneriku u mhux eżaminat applikat mingħajr kritika.
- **Livell 2, Żvilupp (Develop):** Il-metriki tal-kumplessità jinġabru iżda rarament jiġu aġiti, u ma ssir l-ebda distinzjoni bejn kumplessità essenzjali u aċċidentali.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-limiti jiġu kkalibrati għad-distribuzzjoni proprja tal-bażi tal-kodiċi, u l-metriki tal-kumplessità jmexxu b'mod konsistenti t-triage tar-reviżjoni u r-refactoring fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** It-tendenza u l-valuri estremi tal-kumplessità jiġu mmonitorjati b'mod attiv u magħquda mad-data tal-churn (suġġett 4.3) biex jiġi pprijoritizzat l-investiment fir-refactoring; il-manipulazzjoni tad-dekompożizzjoni tiġi mfittxija b'mod attiv.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tista' tindika titjib speċifiku u li jitkejjel fir-rata tad-difetti marbut direttament ma' investiment fir-refactoring infurmat mill-kumplessità, u d-data tal-kumplessità hija input rutinarju u fdat għad-deċiżjonijiet ta' investiment fl-inġinerija.

## Ideat għad-diskussjoni

1. X'inhi l-funzjoni jew il-fajl l-aktar kumpless waħdani tagħna, u l-kumplessità tiegħu hija essenzjali jew aċċidentali?
2. Qatt immanipulajna punteġġ tal-kumplessità permezz ta' dekompożizzjoni mingħajr simplifikazzjoni reali?
3. Il-limiti tagħna huma kkalibrati għall-bażi tal-kodiċi tagħna stess, jew misluta mingħajr kritika?
4. Fejn il-kumplessità għolja tikkoinċidi ma' churn għoli fil-bażi tal-kodiċi tagħna bħalissa?
5. Id-data tal-kumplessità qatt infurmat deċiżjoni ta' investiment fir-refactoring, jew toqgħod mhux użata?

## Punti ewlenin

- Il-metriki tal-kumplessità bħall-**kumplessità ċiklomatika** jbassru d-diffikultà tat-testjar u tad-difetti; ma jkejlux direttament il-kwalità ġenerali tal-kodiċi.
- Iddistingwi **l-kumplessità essenzjali** (minn problema ġenwinament diffiċli) mill-**kumplessità aċċidentali** (li tista' tiġi evitata b'disinn aħjar) qabel ma tirreaġixxi għal punteġġ għoli.
- Oqgħod attent għal **manipulazzjoni tad-dekompożizzjoni**: li taqsam il-kodiċi biex tbaxxi punteġġ mingħajr ma ġenwinament tissimplifika xi ħaġa.
- Uża l-metriki tal-kumplessità għat-**triage**, billi tidderieġi r-reviżjoni umana u l-isforz tar-refactoring, mhux bħala scorecard individwali jew bieb awtomatizzat riġidu.
- Ikkalibra l-limiti għad-**distribuzzjoni proprja tal-bażi tal-kodiċi tiegħek**, u segwi **t-tendenza u l-valuri estremi**, mhux biss medja ċatta.

## Referenzi u qari addizzjonali

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): id-dokument oriġinali dwar il-kumplessità ċiklomatika.
- *Code Complete*, minn Steve McConnell (gwida prattika dwar il-ġestjoni tal-kumplessità fil-bini tas-softwer).
- *Working Effectively with Legacy Code*, minn Michael Feathers (tekniki biex tnaqqas b'mod sigur il-kumplessità f'kodiċi eżistenti u diffiċli biex tinbidel).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): il-metrika tal-kumplessità konjittiva u d-distinzjoni tagħha mill-kumplessità ċiklomatika.
