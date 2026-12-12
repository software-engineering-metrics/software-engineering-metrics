# 4.3 Churn tal-kodiċi u analiżi tal-hotspots

## Ħarsa ġenerali u motivazzjoni

Il-**churn tal-kodiċi** jkejjel kemm-il darba fajl jew modulu jinbidel maż-żmien, linji miżjuda, mibdula, u mħassra fuq commits suċċessivi. Waħdu, il-churn huwa sinjal relattivament dgħajjef: xi fajls jinbidlu ta' spiss għax qegħdin taħt żvilupp attiv u b'saħħtu, u xi oħrajn rarament jinbidlu għax huma stabbli u korretti, mhux għax huma traskurati. Il-qawwa dijanjostika reali tal-approċċ ta' dan is-suġġett tiġi mill-kombinazzjoni tal-churn mal-kumplessità (suġġett 4.1): fajl li huwa kemm mibdul ta' spiss kif ukoll kumpless ħafna, **hotspot**, huwa sproporzjonatament probabbli li jkun sors ta' difetti u ta' tnaqqis fil-veloċità tat-tim, u r-riċerka empirika tikkonferma dan b'mod konsistenti fuq ħafna bażijiet ta' kodiċi u organizzazzjonijiet.

L-**analiżi tal-hotspots**, popolarizzata mix-xogħol ta' Adam Tornhill dwar l-analitika tas-softwer, hija speċifikament siewja għax ma teħtieġ l-ebda stħarriġ manwali jew ġudizzju suġġettiv biex issib il-miri tagħha. L-istorja tal-[kontroll tal-verżjonijiet](https://en.wikipedia.org/wiki/Version_control) diġà fiha kulma huwa meħtieġ biex tikkalkula kemm il-churn kif ukoll, magħquda ma' għodda tal-analiżi statika, il-kumplessità, għal kull fajl f'bażi ta' kodiċi awtomatikament. Dan iħalli tim jew organizzazzjoni jidentifika, b'evidenza reali aktar milli aneddotu jew l-akbar ilment f'retrospettiva, eżattament liema frazzjoni żgħira tal-bażi tal-kodiċi tixraqilha attenzjoni ta' refactoring l-ewwel.

Għal timijiet kbar, l-analiżi tal-hotspots issolvi problema ġenwina ta' allokazzjoni: bażi ta' kodiċi b'mijiet ta' eluf ta' linji għandha ferm aktar kodiċi milli xi tim jista' jaffordja jagħmel refactoring komprensiv, u l-intuwizzjoni dwar fejn jgħixu l-agħar problemi ta' spiss hija żbaljata, mgħawġa minn min ilmenta l-aktar reċentement jew minn liema fajl inġinier anzjan jiġri li ma jħobbx. L-organizzazzjonijiet tal-intrapriża u tal-gvern li jimmaniġġjaw bażijiet ta' kodiċi kbar u li jgħixu fit-tul jiddependu fuq din il-prijoritizzazzjoni mmexxija mid-data biex jidderieġu baġit ta' refactoring ġenwinament skars lejn il-kodiċi li se jipproduċi l-akbar redditu.

## Prinċipji ewlenin

- **Il-churn waħdu huwa sinjal dgħajjef; il-churn magħqud mal-kumplessità huwa b'saħħtu.** Il-kombinazzjoni, mhux xi metrika waħedha, hija dik li tidentifika hotspot ġenwin.
- **L-analiżi tal-hotspots ma teħtieġ l-ebda stħarriġ manwali.** L-istorja tal-kontroll tal-verżjonijiet diġà fiha kulma huwa meħtieġ biex tikkalkulaha awtomatikament.
- **Hotspot huwa sinjal ta' prijoritizzazzjoni, mhux verdett awtomatiku.** Il-ġudizzju uman għadu meħtieġ biex tiddeċiedi x'azzjoni jixraqlu hotspot speċifiku.
- **Bidla frekwenti mhix intrinsikament ħażina.** Xi churn jirrifletti żvilupp attiv u b'saħħtu aktar milli problema ta' kwalità.
- **Din l-analiżi tiskala preċiżament fejn tfalli l-intuwizzjoni**: f'bażijiet ta' kodiċi kbar wisq biex xi individwu jiskrutinjahom u jipprijoritizzahom bis-sensazzjoni biss.

## Rakkomandazzjonijiet

### Ikkalkula l-churn u l-kumplessità flimkien, u kklassifika skont il-kombinazzjoni tagħhom

Estratta l-frekwenza tal-bidliet għal kull fajl mill-istorja tal-kontroll tal-verżjonijiet fuq tieqa sinifikanti, tipikament sitt xhur sa sena, u qabbilha ma' miżura tal-kumplessità (suġġett 4.1) għall-istess fajls. Ikklassifika l-fajls skont il-kombinazzjoni, komunement il-prodott tal-churn u l-kumplessità, aktar milli skont xi metrika waħedha, peress li din il-kombinazzjoni hija dik li r-riċerka sottostanti tassoċja b'mod konsistenti ma' rati ogħla ta' difetti u spiża tal-manutenzjoni.

### Investiga l-aqwa hotspots b'ġudizzju uman qabel ma taġixxi

Lista kklassifikata ta' hotspots tidentifika kandidati għall-attenzjoni, mhux lista ta' azzjoni awtomatika. Għal kull wieħed mill-aqwa hotspots tiegħek, investiga b'għajn umana: dan huwa verament kodiċi ddisinjat ħażin li jeħtieġ refactoring, jew huwa fajl li leġittimament jeħtieġ bidla frekwenti għax joqgħod fiċ-ċentru ta' loġika tan-negozju attiva u li qed tevolvi, f'liema każ il-prijorità tista' tkun testijiet aħjar jew dokumentazzjoni aktar ċara aktar milli riktiba strutturali. Dan jirrifletti d-distinzjoni kumplessità essenzjali-kontra-aċċidentali tas-suġġett 4.1, applikata hawn għas-sinjal magħqud churn-kumplessità.

### Qabbel il-hotspots mad-data tal-inċidenti u tad-difetti

Fejn disponibbli, iċċekkja jekk il-hotspots identifikati tiegħek jikkorrelawx mal-inċidenti attwali tal-produzzjoni (suġġett 6.2) jew mad-data tal-ħarba tad-difetti (suġġett 5.1). Korrelazzjoni qawwija tivvalida l-analiżi tal-hotspots bħala ġenwinament prevedittiva għall-bażi tal-kodiċi speċifika tiegħek u ssaħħaħ il-każ kummerċjali biex taġixxi fuqha; korrelazzjoni dgħajfa jew assenti tissuġġerixxi jew kwistjoni ta' kwalità tad-data jew li l-churn u l-kumplessità mhumiex, fil-kuntest partikolari tiegħek, il-kombinazzjoni t-tajba ta' sinjali biex tipprijoritizza.

### Segwi t-tendenza tal-hotspots fuq analiżi suċċessivi, mhux biss stampa waħda

Erġa' ħaddem l-analiżi tal-hotspots perjodikament, trimestrali hija komuni, u segwi jekk il-hotspots identifikati qabel humiex jitjiebu, imorru għall-agħar, jew solvuti, u jekk hux qed joħorġu ġodda. Hotspot li jippersisti fuq diversi ċikli ta' analiżi minkejja li jiġi mmarkat ripetutament jindika jew li l-isforz ta' rimedju fil-fatt ma ġiex applikat jew li tentattiv preċedenti ta' rimedju ma indirizzax il-problema sottostanti reali.

### Uża d-data tal-hotspots biex tinforma, mhux tissostitwixxi, il-konversazzjonijiet ta' prijoritizzazzjoni fil-livell tat-tim

Ippreżenta l-analiżi tal-hotspots bħala evidenza f'diskussjoni ta' prijoritizzazzjoni, mhux bħala mandat awtomatiku li jegħleb il-ġudizzju kuntestwali tat-tim stess dwar x'jimporta l-aktar bħalissa. Tim jista' jkollu raġunijiet tajba u leġittimi biex jiddeprijoritizza temporanjament hotspot magħruf, riktiba mill-ġdid ippjanata li ġejja tagħmel ir-refactoring inkrementali sforz moħli, per eżempju, u l-analiżi għandha tinforma dik il-konversazzjoni, mhux tissostitwiha.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Prijoritizzazzjoni bbażata fuq l-intuwizzjoni | Mgħaġġla, l-ebda għodda meħtieġa, tisfrutta l-għarfien kuntestwali tat-tim | Mgħawġa mir-reċentezza, il-preferenza personali, u minn min jilmenta l-aktar |
| Churn waħdu | Sempliċi biex jiġi kkalkulat | Sinjal dgħajjef waħdu; il-bidla frekwenti mhix intrinsikament ħażina |
| Churn magħqud mal-kumplessità (analiżi tal-hotspots) | Evidenza qawwija, awtomatika minn data eżistenti | Teħtieġ li tgħaqqad żewġ sorsi tad-data u tinterpreta r-riżultati bil-ġudizzju |
| Analiżi tal-hotspots imqabbla mad-data tal-inċidenti | Ivvalidata, l-aktar evidenza qawwija għall-prijoritizzazzjoni | Teħtieġ rabta affidabbli bejn l-inċidenti u l-kodiċi, li mhux kull organizzazzjoni għandha |

It-tensjoni ċentrali hija **evidenza kontra kuntest**. L-analiżi tal-hotspots tipprovdi evidenza oġġettiva u skalabbli li l-prijoritizzazzjoni bbażata fuq l-intuwizzjoni ma tistax tlaħħaq magħha fid-daqs ta' bażi ta' kodiċi kbira, mhux familjari, jew li tgħix fit-tul, iżda nieqsa mill-ġudizzju kuntestwali li tim għandu dwar għaliex hotspot partikolari jimporta, jew le, bħalissa. Solvi t-tensjoni billi tittratta l-analiżi tal-hotspots bħala l-bażi tal-evidenza għal konversazzjoni ta' prijoritizzazzjoni, magħquda ma', qatt tissostitwixxi, il-ġudizzju kuntestwali tat-tim stess dwar il-waqt u l-kompromessi.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **X'inhuma l-aqwa ħames hotspots tagħna, ikklassifikati skont il-churn u l-kumplessità magħquda, u dik il-klassifikazzjoni kienet taqbel mal-intuwizzjoni tat-tim tagħna dwar fejn jgħixu l-agħar problemi?** Ħaddem l-analiżi u qabbel ir-riżultat ma' dak li t-tim tiegħek kien jobsor qabel ma jara d-data; id-diskrepanzi ta' spiss huma l-aktar sejba siewja.

2. **Il-hotspots identifikati tagħna jikkorrelaw mal-inċidenti attwali tal-produzzjoni jew mad-data tal-ħarba tad-difetti?** Jekk għandek id-data biex tiċċekkja dan, agħmel dan direttament; jekk m'għandekx, dik il-lakuna nnifisha tixraq li tissemma bħala xi ħaġa li trid tibni lejha.

3. **Għall-aqwa hotspot tagħna bħalissa, il-problema sottostanti hija kumplessità essenzjali li leġittimament teħtieġ bidla frekwenti, jew kumplessità aċċidentali li refactor seta' ġenwinament jirranġa?** Għaddu mill-fajl flimkien u agħmlu dan il-ġudizzju b'mod espliċitu aktar milli tassumu xi waħda mit-tweġibiet.

4. **Hotspot identifikat qabel ippersista fuq diversi ċikli ta' analiżi minkejja li ġie mmarkat?** Jekk iva, investiga onestament għaliex: ir-rimedju qatt ma ġie attwalment ippruvat, jew tentattiv preċedenti ma indirizzax il-kawża sottostanti reali.

5. **Bħalissa qed nipprijoritizzaw ix-xogħol ta' refactoring abbażi tal-evidenza, jew abbażi ta' min ilmenta l-aktar reċentement jew l-aktar b'leħen għoli?** Kun onest dwar il-proċess attwali kurrenti ta' prijoritizzazzjoni tat-tim tiegħek u kif jitqabbel ma' dak li analiżi tal-hotspots ibbażata fuq l-evidenza kienet tissuġġerixxi.

6. **X'kien jiswielna, f'rata tad-difetti jew tnaqqis fil-konsenja, li nħallu l-aqwa hotspot kurrenti tagħna mhux indirizzat għal sena oħra?** Din il-mistoqsija ġġiegħel stima konkreta tal-ispiża li tista' tankra deċiżjoni ta' prijoritizzazzjoni, aktar milli tħalli l-hotspot bħala tħassib astratt u faċilment deprijoritizzat.

## Perspettiva skont is-settur

**Startup.** L-analiżi formali tal-hotspots normalment mhux meħtieġa b'bażi ta' kodiċi żgħira u żagħżugħa li t-tim kollu għadu jżomm kollettivament f'moħħu. It-teknika ssir siewja speċifikament ladarba l-bażi tal-kodiċi kibret lil hinn mid-daqs fejn xi individwu jista' b'mod affidabbli jidentifika l-agħar oqsma bil-memorja biss, ta' spiss x'imkien fl-ewwel sena jew sentejn ta' tkabbir sostnut.

**Negozju żgħir.** Għodda b'xejn jew bi prezz baxx tista' tiġbed data tal-churn direttament mill-istorja eżistenti tal-kontroll tal-verżjonijiet tiegħek b'setup minimu; għaqqadha ma' kwalunkwe data tal-kumplessità li l-linter jew l-għodda ta' analiżi statika eżistenti tiegħek diġà tirrapporta, aktar milli tinvesti f'softwer kummerċjali dedikat tal-analiżi tal-hotspots f'din l-iskala.

**Intrapriża.** L-analiżi tal-hotspots hija fejn il-prijoritizzazzjoni bbażata fuq l-evidenza tiggwadanja l-aktar redditu, peress li l-intuwizzjoni ġenwinament tfalli fl-iskala ta' bażi ta' kodiċi li tinfirex fuq mijiet ta' servizzi u eluf ta' fajls. Investi fit-tħaddim ta' din l-analiżi regolarment fuq il-bażi tal-kodiċi kollha u l-imqabbla mad-data tal-inċidenti biex tibni każ ivvalidat u difendibbli għal investiment fir-refactoring.

**Gvern.** Is-sistemi li jgħixu fit-tul, xi drabi għandhom deċennji, huma adattati b'mod naturali għall-analiżi tal-hotspots, peress li l-istorja akkumulata tal-kontroll tal-verżjonijiet tipprovdi sinjal għani u fit-tul dwar liema partijiet tas-sistema ġenwinament urew li huma ta' inkwiet maż-żmien. Dan l-approċċ ibbażat fuq l-evidenza huwa wkoll għodda persważiva u konkreta biex tiġġustifika investiment fil-modernizzazzjoni lill-partijiet interessati li jeħtieġu aktar mill-opinjoni informali ta' inġinier biex japprovaw finanzjament.

## Eżempji

**Intrapriża.** Il-pjattaforma tal-ipproċessar tal-pretensjonijiet ta' kumpanija tal-assigurazzjoni, li tinfirex fuq aktar minn żewġ miljun linja ta' kodiċi fuq għexieren ta' servizzi, kienet akkumulat snin ta' lmenti informali dwar "il-modulu ta' validazzjoni tal-pretensjonijiet" bħala ta' inkwiet, iżda qatt ma kien hemm prijoritizzazzjoni formali minn dawk l-ilmenti. Analiżi tal-hotspots li għaqqdet sitt xhur ta' data tal-churn ma' punteġġi tal-kumplessità identifikat fajl kompletament differenti, utilità maqsuma ta' konverżjoni tal-muniti midfuna fil-fond f'dipendenza rarament diskussa, bħala l-aqwa hotspot attwali, wieħed li qatt ma kien issemma f'xi lment retrospettiv. It-tqabbil mad-data tal-inċidenti kkonferma li din l-utilità kienet implikata f'sehem sproporzjonat tad-difetti fil-kalkolu finanzjarju matul is-sena preċedenti, u refactor immirat ta' dik l-utilità speċifika, aktar milli l-modulu li kulħadd kien qed iwaħħal b'mod informali, ipproduċa tnaqqis li jitkejjel fl-inċidenti relatati fi żmien il-kwart ta' wara.

**Gvern.** Is-sistema tal-liċenzji ta' aġenzija ta' vetturi tal-istat, li ilha deċennji, għaddiet minn analiżi tal-hotspots bħala parti minn każ kummerċjali ta' modernizzazzjoni. L-analiżi identifikat raggruppament żgħir ta' fajls, li jirrappreżentaw taħt 3% tal-bażi tal-kodiċi totali, responsabbli għal sehem sproporzjonat kemm tal-churn kif ukoll tal-kumplessità, u t-tqabbil mar-reġistru tal-inċidenti tal-aġenzija wera li dan l-istess raggruppament kien jammonta għal kważi 40% tad-difetti kollha tas-sistema rrappurtati matul it-tliet snin preċedenti. Din is-sejba konkreta u bbażata fuq l-evidenza, ferm aktar persważiva minn pretensjoni ġenerali li "s-sistema hija qadima u teħtieġ modernizzazzjoni," saret il-qofol ta' talba tal-baġit b'suċċess għal sforz ta' modernizzazzjoni mmirat u inkrementali ffokat speċifikament fuq dak ir-raggruppament aktar milli sostituzzjoni sħiħa ferm aktar għalja tas-sistema.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq l-analiżi tal-hotspots huwa investiment immirat u bbażat fuq l-evidenza: iż-żewġ eżempji hawn fuq juru każ fejn analiżi formali dderieġiet l-attenzjoni tar-refactoring 'il bogħod minn fejn l-ilment informali kien iffukaha u lejn fejn id-data fil-fatt uriet li kienet tgħix il-problema, billi pproduċiet redditu aħjar li jitkejjel minn dak li investiment mhux immirat jew immexxi mill-intuwizzjoni kien jagħti.

L-ispiża totali tas-sjieda hija baxxa, peress li d-data tal-churn tiġi direttament mill-istorja eżistenti tal-kontroll tal-verżjonijiet u d-data tal-kumplessità normalment diġà hija disponibbli mill-għodda tal-analiżi statika (suġġett 4.4); l-investiment ewlieni huwa l-isforz perjodiku ta' analiżi u l-ħin tal-ġudizzju uman biex tinterpreta r-riżultati u tiddeċiedi x'azzjoni jixraqlu kull hotspot identifikat.

## Anti-mudelli u nases

- **Tuża churn waħdu mingħajr kumplessità:** sinjal dgħajjef waħdu li jista' jimmarka kodiċi b'saħħtu u żviluppat b'mod attiv bħala pożittiv falz.
- **Tittratta klassifikazzjoni tal-hotspots bħala lista ta' azzjoni awtomatika bl-ebda ġudizzju uman:** taqbeż id-distinzjoni essenzjali-kontra-aċċidentali li tiddetermina r-rispons it-tajjeb.
- **Tipprijoritizza r-refactoring abbażi tal-akbar ilment aktar milli l-evidenza:** ta' spiss tidderieġi ħażin l-isforz 'il bogħod minn fejn id-data fil-fatt turi li tgħix il-problema.
- **Qatt ma tqabbel il-hotspots mad-data tal-inċidenti jew tad-difetti:** titlef il-pass ta' validazzjoni li jsaħħaħ il-każ biex taġixxi fuq l-analiżi.
- **Tħaddem l-analiżi darba u qatt ma tirrepetiha:** taqbeż jekk l-isforz ta' rimedju fil-fatt hux qed jaħdem maż-żmien.
- **Tinjora hotspot immarkat b'mod persistenti mingħajr ma tinvestiga għaliex ir-rimedju ma baqax:** tonfoq il-valur dijanjostiku tal-analiżi ripetuta.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-prijoritajiet ta' refactoring jiġu stabbiliti bl-intuwizzjoni jew bil-volum tal-ilmenti, bl-ebda data tal-churn jew tal-kumplessità li tinforma d-deċiżjoni.
- **Livell 2, Żvilupp (Develop):** Xi timijiet b'mod informali jiċċekkjaw data tal-churn jew tal-kumplessità, iżda ma hemm l-ebda prattika konsistenti u tal-organizzazzjoni kollha tal-analiżi tal-hotspots.
- **Livell 3, Standardizzazzjoni (Standardize):** L-analiżi tal-hotspots li tgħaqqad il-churn u l-kumplessità titħaddem regolarment u b'mod konsistenti tinforma l-prijoritizzazzjoni tar-refactoring fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** Il-hotspots jiġu mqabbla mad-data tal-inċidenti u tad-difetti biex tiġi vvalidata l-analiżi, u t-tendenza fuq ċikli suċċessivi tiġi segwita b'mod attiv.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tista' tindika titjib speċifiku u li jitkejjel fir-rata tad-difetti jew fil-konsenja minn investiment fir-refactoring infurmat mill-hotspots, u l-analiżi hija input rutinarju u fdat għad-deċiżjonijiet ta' investiment fl-inġinerija.

## Ideat għad-diskussjoni

1. Kif kienet tidher il-lista tal-aqwa hotspots tagħna kieku ħaddimna din l-analiżi llum?
2. Dik il-lista kienet taqbel ma', jew tikkontradixxi, is-sens informali kurrenti tat-tim tagħna tal-agħar oqsma problematiċi tagħna?
3. Għandna d-data biex inqabblu l-hotspots ma' inċidenti attwali?
4. Qasam problematiku magħruf ippersista minkejja tentattivi preċedenti biex jiġi rranġat, u għaliex?
5. X'kien jiswielna li nħallu l-aqwa hotspot kurrenti tagħna mhux indirizzat għal sena oħra?

## Punti ewlenin

- **Il-churn magħqud mal-kumplessità** jidentifika hotspots ġenwini ferm aktar b'mod affidabbli minn xi metrika waħedha.
- L-analiżi tal-hotspots ma teħtieġ **l-ebda stħarriġ manwali**; tista' tiġi kkalkulata awtomatikament minn data eżistenti tal-kontroll tal-verżjonijiet u tal-analiżi statika.
- Ittratta klassifikazzjoni tal-hotspots bħala **evidenza għall-prijoritizzazzjoni**, mhux verdett awtomatiku; il-ġudizzju uman għadu meħtieġ.
- **Qabbel il-hotspots mad-data tal-inċidenti u tad-difetti** biex tivvalida l-analiżi u ssaħħaħ il-każ biex taġixxi fuqha.
- Segwi l-hotspots **fuq ċikli suċċessivi ta' analiżi** biex tikkonferma li r-rimedju fil-fatt qed jaħdem, mhux biss darba bħala stampa.

## Referenzi u qari addizzjonali

- *Your Code as a Crime Scene*, minn Adam Tornhill (it-test fundamentali dwar l-analiżi tal-hotspots li tgħaqqad il-churn u l-kumplessità mid-data tal-kontroll tal-verżjonijiet).
- *Software Design X-Rays*, minn Adam Tornhill (tekniki addizzjonali għall-analiżi tal-imġiba tal-kodiċi bl-użu tal-istorja tal-kontroll tal-verżjonijiet).
- Nagappan, Nachiappan, u Thomas Ball, "Use of Relative Code Churn Measures to Predict System Defect Density," *ICSE* (2005): riċerka empirika dwar ir-relazzjoni bejn il-churn u d-densità tad-difetti.
- *Refactoring: Improving the Design of Existing Code*, minn Martin Fowler (tekniki biex tindirizza l-kumplessità aċċidentali ladarba tiġi identifikata).
