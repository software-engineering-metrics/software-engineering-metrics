# 2.7 Teorija tal-kju

## Ħarsa ġenerali u motivazzjoni

**[Teorija tal-kju (queueing theory)](https://en.wikipedia.org/wiki/Queueing_theory)** hija l-istudju matematiku tal-linji tal-istennija. Tinstema' qisha taqbila stramba għal ktieb dwar il-metriki tal-inġinerija tas-softwer sakemm tinnota kemm minn pipeline tal-konsenja hija attwalment kju: pull request jistenna reviżur, commit jistenna runner tas-CI, biljett jistenna li jinġabar, messaġġ tal-appoġġ tal-klijent jistenna rispons. Is-suġġett 2.4 diġà introduċa t-tagħbija tal-fluss u l-ħin tal-fluss u wera li li tisovratagħbi fluss ta' valur iġġib il-konsenja tmur bil-mod b'mod qawwi, u s-suġġetti 2.5 u 2.6 urew li l-biċċa l-kbira tal-ħin tal-konsenja huwa ħin tal-istennija, mhux ħin tax-xogħol. It-teorija tal-kju hija l-matematika sottostanti li tispjega għaliex dan kollu huwa veru, mhux biss mudell osservat.

L-aktar riżultat utli hu **[il-liġi ta' Little](https://en.wikipedia.org/wiki/Little%27s_law)**, teorema pprovata mir-riċerkatur tal-operazzjonijiet John Little fl-1961: l-għadd medju ta' elementi f'sistema stabbli huwa daqs ir-rata medja li biha jaslu l-elementi, immultiplikata bil-ħin medju li kull element iqatta' fis-sistema. Is-suġġett 2.4 diġà uża dan ir-riżultat taħt l-ismijiet proprji tal-Flow Framework, it-tagħbija tal-fluss hija daqs ir-rata tal-wasla immultiplikata bil-ħin tal-fluss. Fil-vokabularju usa' ta' dan il-ktieb jinqara wkoll bħala xogħol fil-proċess (suġġett 2.5) huwa daqs ir-rata tal-wasla ta' xogħol ġdid immultiplikata bil-cycle time (suġġett 2.6). Din mhix regola prattika jew korrelazzjoni osservata f'xi studji. Hija prova li tgħodd għal kwalunkwe kju stabbli, irrispettivament minn x'qed jipproċessa l-kju jew kif jiddeċiedi x'se jaħdem fuqu wara.

Għal tim kbir, dik il-ġeneralità hija l-punt. Il-liġi ta' Little tagħtik kontroll ta' sanità li jaħdem identikament kemm jekk il-kju huwa bord kanban, broker ta' messaġġi, jew pipeline CI maqsuma. Jekk ix-xogħol fil-proċess imkejjel tiegħek, ir-rata tal-wasla, u l-cycle time ma jissodisfawx bejn wieħed u ieħor l-ekwazzjoni, wieħed mit-tliet numri tiegħek huwa żbaljat, normalment minħabba definizzjoni inkonsistenti ta' x'jgħodd bħala "fil-proċess" jew "waslet." L-organizzazzjonijiet tal-intrapriża u tal-gvern imexxu għexieren ta' tali kjuwijiet f'daqqa, gruppi ta' reviżjoni tal-kodiċi maqsuma, ambjenti tat-test maqsuma, bordijiet ta' approvazzjoni maqsuma, u l-liġi ta' Little hija l-aktar għodda rħisa disponibbli biex taqbad definizzjoni ħażina ta' metrika qabel ma tmexxi deċiżjoni ħażina ta' persunal jew proċess.

## Prinċipji ewlenin

- **Il-liġi ta' Little hija prova, mhux euristika.** Ix-xogħol fil-proċess huwa daqs ir-rata tal-wasla immultiplikata bil-cycle time, għal kwalunkwe kju stabbli, u hija kontroll mgħaġġel jekk il-metriki tal-konsenja tiegħek humiex internament konsistenti.
- **L-użu ma jiskalax b'mod lineari mal-ħin tal-istennija.** Hekk kif riżorsa maqsuma toqrob l-użu sħiħ, id-dewmien tal-kju jikber b'mod qawwi, mhux gradwali. Riżorsa li taħdem 95% okkupata spiss tkun qed tistenna ħafna drabi itwal minn waħda li taħdem 80%, mhux biss "ftit agħar."
- **Il-medja ta' kju taħbi l-agħar każ tiegħu.** Li tirrapporta biss il-ħin medju tal-istennija taħbi d-denb twil u bl-uġigħ qrib il-kapaċità, eżattament dak li s-suġġett 1.6 iwissi kontrih meta jiġi għall-użu tal-persentili minflok il-medji.
- **Kif tiġi definita kju tista' tiġi manipulata bl-istess faċilità bħal kwalunkwe metrika oħra.** Jekk xi ħaġa tgħoddx bħala "waslet," "fil-proċess," jew "servuta" hija għażla, u tista' tiġi aġġustata biex tħares dashboard mingħajr ma tbiddel dak li jiġri attwalment lix-xogħol.
- **Pipeline normalment hija kju ta' kjuwijiet.** Pipeline tal-konsenja torbot flimkien diversi stadji, u l-aktar stadju bil-mod jistabbilixxi r-ritmu għall-katina kollha irrispettivament minn kemm l-oħrajn jaħdmu malajr.

## Rakkomandazzjonijiet

### Uża l-liġi ta' Little biex tiċċekkja n-numri tiegħek stess qabel ma tafdahom

Ħu x-xogħol medju fil-proċess imkejjel tat-tim tiegħek, ir-rata medja tal-wasla ta' elementi ġodda fil-ġimgħa, u l-cycle time medju tiegħu, u ċċekkja jekk ix-xogħol fil-proċess huwiex bejn wieħed u ieħor daqs ir-rata tal-wasla immultiplikata bil-cycle time. Meta ma jkunx, tassumix li t-teorija hija żbaljata. Fittex il-kawża attwali: konfini ta' stadju magħdud b'mod inkonsistenti, xogħol li jiqgħod "imblukkat" iżda għadu magħdud bħala fil-proċess, jew rata tal-wasla mkejla fuq tieqa differenti mill-cycle time. Dan il-kontroll wieħed jaqbad aktar strumentazzjoni ħażina minn kważi kull mod ieħor li t-timijiet isibu.

### Segwi l-użu direttament għal kull riżorsa maqsuma u limitata fil-kapaċità

Identifika r-riżorsi li l-pipeline tal-konsenja tiegħek taqsam fost ħafna timijiet, grupp ta' reviżjoni tal-kodiċi, cluster CI, ambjent ta' staging, u kejjel kemm kull waħda taħdem okkupata bħala proporzjon tal-kapaċità disponibbli tagħha, qabel ma tippjana li tmexxiha qrib il-limitu tagħha. Grupp maqsum ta' reviżuri li jaħdem qrib il-kapaċità sħiħa jipproduċi ħinijiet ta' stennija tal-kju tar-reviżjoni li jikbru ferm aktar malajr mill-żieda modesta fid-domanda li kkawżathom, eżattament id-dinamika wara l-pariri tas-suġġett 2.9 biex tosserva l-ħin sal-ewwel reviżjoni bħala indikatur ewlieni.

### Aqsam ir-rata tal-wasla, ir-rata tas-suċċess, ir-rata tal-falliment, u r-rata tal-iskip

Reżisti li tiġbor kollox li jħalli kju f'numru wieħed ta' "throughput" jew "rata tas-servizz." Segwi erba' affarijiet separatament: kemm malajr jasal ix-xogħol, kemm minnu jispiċċa b'suċċess, kemm jonqos u jeħtieġ xogħol mill-ġdid, u kemm jiġi abbandunat jew jaqa' bil-kwiet qabel ma jtemmu xi ħadd. Pipeline li tidher mgħaġġla għax ir-rata tal-iskip tagħha bil-kwiet telgħet mhix tikkonsenja aktar fil-fatt, u biss it-traċċar ta' dawn l-erba' rati separatament juri dan.

### Immudella pipelines b'ħafna stadji bħala kju ta' kjuwijiet

Ittratta pipeline tal-konsenja, jew kwalunkwe proċess b'ħafna stadji, ċiklu tal-inċidenti, pipeline tal-irkrutar, bħala katina ta' kjuwijiet minflok blob wieħed mhux differenzjat ta' "ħin." Ir-rata ġenerali tal-wasla hija stabbilita mill-ewwel stadju, ir-rata ġenerali tat-tlestija mill-aħħar stadju, u l-għadd totali ta' żbalji u skips tal-pipeline huwa s-somma ta' dawk ta' kull stadju. Dan l-ifformular jgħidlek immedjatament liema stadju jixraq investiment: dak bl-agħar taħlita ta' użu għoli u rata għolja ta' falliment jew skip, mhux dak li jiġri li huwa l-aktar faċli biex jiġi strumentat.

### Issettja limiti tal-persunal u tal-WIP bl-użu f'moħħok, mhux biss it-throughput

Meta tiddeċiedi kemm reviżuri jew runners CI jeħtieġ tim, tiddimensjonax il-kapaċità biex taqbel eżattament mar-rata medja tal-wasla. Kju li jaħdem b'100% użu fuq medja għandu effettivament ħin ta' stennija infinit fil-prattika, għax il-wasliet reali mhumiex lixxi perfettament. Ippjana deliberatament għal headroom, u ttratta "ir-reviżuri tagħna kważi dejjem huma okkupati" bħala sinjal ta' twissija ta' ħinijiet ta' stennija li ġejjin, mhux bħala evidenza ta' riżorsi effiċjenti.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| L-ebda mudell formali tal-kju, persunal b'sensazzjoni | Mgħaġġel biex jibda; l-ebda vokabularju ġdid għat-tim | Konsistentement jissottovaluta kif il-ħin tal-istennija jinfaqa' qrib il-kapaċità sħiħa |
| Il-liġi ta' Little bħala kontroll ta' sanità fuq il-metriki eżistenti | Rħis, ma jeħtieġ l-ebda għodda ġdida, jaqbad definizzjonijiet ħżiena malajr | Jiċċekkja biss il-konsistenza, waħdu ma jiddijanjostikax il-kawża |
| Simulazzjoni sħiħa tal-kju (distribuzzjonijiet tal-wasla, servers multipli) | L-aktar tbassir eżatt tal-mġiba tal-ħin tal-istennija taħt tagħbija | Teħtieġ ħiliet statistiċi reali u manutenzjoni li l-biċċa l-kbira tat-timijiet ma jsostnux |
| Traċċar tal-użu fuq riżorsi maqsuma mingħajr mudellar aktar fil-fond | Sempliċi, azzjonabbli, jaqbad l-akbar kawża waħda ta' ħinijiet ta' stennija li jaħarbu | Ma jgħid xejn dwar għaliex l-użu huwa għoli jew x'għandu jsir dwar il-kawża sottostanti |

It-tensjoni ċentrali hija **rigoru kontra adozzjoni**. Simulazzjoni sħiħa tal-kju tagħti l-aktar tweġiba eżatta, iżda kważi l-ebda tim tal-inġinerija ma se jibniha u jżommha, u mudell li ħadd ma jafda jew jaġġorna huwa agħar mill-ebda mudell. Il-liġi ta' Little u t-traċċar bażiku tal-użu jċedu ftit preċiżjoni iżda ma jeħtieġu l-ebda ħila statistika speċjalizzata u jidħlu direttament fil-metriki li tim diġà jiġbor għas-suġġetti 2.4 sa 2.6. Uża bħala default dawk il-kontrolli rħas u adottabbli, u rriżerva s-simulazzjoni sħiħa għall-każ rari fejn riżorsa maqsuma waħda, flotta kbira ta' CI, grupp speċjalizzat ta' reviżjoni, hija għalja biżżejjed biex tiġġustifika l-investiment.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Ix-xogħol fil-proċess imkejjel tagħna, ir-rata tal-wasla, u l-cycle time jissodisfaw attwalment il-liġi ta' Little, u jekk le, għaliex le?** Dan huwa l-aktar dijanjostiku mgħaġġel disponibbli għal definizzjoni ħażina ta' metrika. Għaddi min-numri attwali flimkien, u jekk l-ekwazzjoni ma tgħoddx bejn wieħed u ieħor, segwi d-diżaqbil lejn inkonsistenza definizzjonali speċifika minflok ma tiċħad il-kontroll.

2. **Liema riżorsi maqsuma fil-pipeline tal-konsenja tagħna qed jaħdmu qrib l-użu sħiħ, u fil-fatt nafu n-numru tal-użu tagħhom?** Il-biċċa l-kbira tat-timijiet jistgħu jsemmu riżorsa li "dejjem tħoss okkupata" iżda qatt ma kejlu l-użu tagħha direttament. Identifika t-tnejn jew it-tlieta l-aktar ristretti riżorsi maqsuma u ġib numru reali għal kull waħda.

3. **Qed inħalltu s-suċċess, il-falliment, u l-iskip f'numru wieħed ta' throughput, u x'inkunu narawu kieku nifirduhom?** Għadd wieħed ta' "elementi mlestija" jista' jitla' anke waqt li l-kwalità tonqos jew ix-xogħol jiġi abbandunat bil-kwiet. Erġa' ikkalkula t-throughput ta' perjodu reċenti bħala tliet numri separati u iddiskuti x'juri l-qasma li n-numru mħallat kien jaħbi.

4. **Fejn fil-pipeline tagħna hija l-konġestjoni vera, l-istadju l-aktar bil-mod li jistabbilixxi r-ritmu għal kollox li jiġi wara?** It-timijiet ta' spiss jinvestu fit-tħaffif tal-istadju li huwa l-aktar faċli biex jittejjeb aktar milli dak li fil-fatt jillimita t-throughput totali. Identifika l-istadju bl-agħar taħlita ta' użu għoli u rata għolja ta' falliment jew skip.

5. **Kieku żidna kapaċità mar-riżorsa maqsuma l-aktar ristretta tagħna, il-ħin tal-istennija kien jitjieb attwalment, jew id-domanda kienet sempliċement tespandi biex timlieha?** Din il-mistoqsija tifred nuqqas ġenwin ta' kapaċità minn problema ta' domanda, u t-tweġiba tibdel jekk it-tiswija t-tajba hijiex aktar persunal, limitu WIP, jew bidla fil-mod kif ix-xogħol jiġi pprijoritizzat qabel ma jidħol fil-kju.

6. **Qatt iddefinejna mill-ġdid x'jgħodd bħala "fil-proċess" jew "waslet" b'mod li għamel dashboard jidher aħjar mingħajr ma biddel dak li ġara attwalment lix-xogħol?** Jixraq li tistaqsi dan onestament u speċifikament, b'eżempji reali mis-sena li għaddiet, aktar milli tittrattah bħala tħassib ipotetiku.

## Perspettiva skont is-settur

**Startup.** B'ftit inġiniera, il-biċċa l-kbira tal-kjuwijiet huma qosra biżżejjed li analiżi formali tal-kju hija żejda. Id-drawwa utli hija iżgħar: innota meta persuna waħda, ta' spiss l-aktar inġinier anzjan, saret riżorsa maqsuma de facto li kollox ieħor jistenna fuqha, u ttratta dan bħala problema ta' użu li tixraq tissemma anke mingħajr xi mudell formali warajha.

**Negozju żgħir.** Tim ta' negozju żgħir rarament jeħtieġ xi ħaġa aktar sofistikata mit-traċċar tal-użu fuq l-unika riżorsa jew tnejn ġenwinament maqsuma tiegħu, ta' spiss reviżur wieħed jew pipeline waħda ta' deploy, u l-osservazzjoni tal-punt fejn "normalment disponibbli" bil-kwiet isir "normalment il-konġestjoni." Spreadsheet huwa biżżejjed; għodda dedikata mhijiex meħtieġa f'din l-iskala.

**Intrapriża.** Ir-riżorsi maqsuma jimmultiplikaw malajr fl-iskala tal-intrapriża: tim ċentrali tal-pjattaforma, bord maqsum ta' reviżjoni tas-sigurtà, flotta maqsuma ta' CI li taqdi għexieren ta' timijiet tal-prodott. Dawn huma eżattament ir-riżorsi fejn it-traċċar tal-użu jaqla' l-ħobż tiegħu, għax riżorsa maqsuma waħda sovratagħbija tista' bil-kwiet tiddeterjora l-ħin tal-konsenja għal kull tim li jiddependi minnha, u l-ebda metrika ta' tim individwali ma se tiżvela kawża li tgħix barra l-pipeline tagħhom stess.

**Gvern.** Il-programmi ta' ħafna aġenziji u ħafna fornituri spiss jgħaddu x-xogħol minn bordijiet maqsuma ta' approvazzjoni, proċessi maqsuma ta' akkreditazzjoni tas-sigurtà, u ambjenti maqsuma tat-testjar li l-ebda tim wieħed ma jikkontrolla jew jista' jibdel id-daqs tagħhom waħdu. L-analiżi tal-kju ta' dawn il-bibien maqsuma, rata tal-wasla, kapaċità, użu, spiss hija l-aktar evidenza ċara disponibbli għal każ kummerċjali biex tiżdied kapaċità jew biex tinbidel kif ix-xogħol jinġabar f'lottijiet qabel ma jilħaq il-bieb.

## Eżempji

**Intrapriża.** It-tim intern tal-pjattaforma ta' fornitur tal-infrastruttura tal-cloud innota li l-lead time għall-bidliet (suġġett 2.10) kien qed jitla' bil-mod fuq kull tim tal-prodott li kien jiddependi mill-flotta maqsuma tas-CI tiegħu, anke jekk l-ebda tim individwali ma kien biddel kif jaħdem. Analiżi tal-użu sabet il-flotta taħdem 'il fuq minn 90% okkupata matul il-ħinijiet ewlenin, ferm 'il fuq mill-punt fejn it-teorija tal-kju tbassar li l-ħin tal-istennija jikber b'mod qawwi aktar milli gradwali. It-tim tal-pjattaforma żied kapaċità CI u introduċa politika ta' skedar b'sehem ġust sabiex l-ebda splużjoni ta' attività ta' tim wieħed ma setgħet timmonopolizza l-kju. Il-ħin medjan tal-istennija tas-CI niżel b'aktar minn nofs fi żmien xahar, evidenza li l-konġestjoni kienet kju maqsum u inviżibbli sa mill-bidu.

**Gvern.** It-tim tas-servizz diġitali ta' aġenzija nazzjonali tal-permessi segwa l-ipproċessar tal-applikazzjonijiet bħala numru wieħed ta' throughput ta' "każijiet magħluqin fil-ġimgħa" għal sentejn, u n-numru deher stabbli. Analiżi eqreb, billi qasmet dak in-numru f'każijiet approvati, miċħuda, u abbandunati mill-applikanti wara dewmien twil, sabet li r-rata tal-abbandun kienet kważi ttripliċat matul l-istess perjodu waqt li l-approvazzjonijiet baqgħu ċatti. Il-liġi ta' Little, applikata għall-kju tal-ħaddiema tal-każijiet, wriet li x-xogħol fil-proċess kien kiber ferm lil hinn minn dak li kien jimplika l-ħin medju ddikjarat tal-ipproċessar tat-tim, li jfisser li l-każijiet kienu qed jinġabru bil-kwiet fi stat mhux magħdud bħala "qed jistenna." L-aġenzija ristrutturat id-definizzjonijiet tat-traċċar tal-każijiet tagħha biex tgħodd kull każ miftuħ onestament u żiedet kapaċità ta' ħaddiema tal-każijiet dimensjonata biex iżżomm l-użu taħt 85%, issa segwita bħala mira operattiva permanenti flimkien man-numru tat-throughput.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq l-applikazzjoni tal-analiżi bażika tal-kju huwa li tibdel "il-pipeline iħossha bil-mod" f'deċiżjoni speċifika u difendibbli, żid headroom ma' din ir-riżorsa maqsuma, aqsam din il-metrika mħallta fil-komponenti reali tagħha, aktar milli sforz vag biex "taħdem aktar malajr" li jaqbeż il-kawża attwali. L-eżempju tal-infrastruttura tal-cloud hawn fuq, ħin tal-istennija mnaqqas bin-nofs minn tiswija ta' kapaċità u skedar aktar milli minn xi bidla fl-imġieba tat-timijiet individwali, huwa l-mudell li din l-analiżi b'mod affidabbli tipproduċi: it-tiswija kważi dejjem hija ħafna irħas milli titlob lil kull tim downstream jimxi aktar malajr madwar konġestjoni li ma jistax jara.

L-ispiża totali tal-adozzjoni hija ġenwinament baxxa. Il-liġi ta' Little u t-traċċar tal-użu ma jeħtieġu l-ebda għodda ġdida lil hinn minn dak li s-suġġetti 2.4 sa 2.6 diġà jitolbuk tiġbor: rata tal-wasla, xogħol fil-proċess, u cycle time. L-investiment huwa l-aktar dixxiplina analitika, li tiċċekkja n-numri wieħed kontra l-ieħor u tirrevedi perjodikament l-użu fuq riżorsi maqsuma qabel ma jsiru r-reġressjoni mhux spjegata li jmiss tal-lead time tal-organizzazzjoni.

## Anti-mudelli u nases

- **Tiddimensjona l-kapaċità ta' riżorsa maqsuma biex taqbel eżattament mar-rata medja tal-wasla tagħha:** tiggarantixxi użu għoli u ħinijiet ta' stennija li jaħarbu kull meta d-domanda hija anke fil-qosor irregolari.
- **Tirrapporta biss il-ħin medju tal-istennija, qatt persentili:** taħbi d-denb twil li jgħodd l-aktar għan-nies li jistennew fih.
- **Thalli suċċess, falliment, u skip f'numru wieħed ta' throughput:** il-vettur ta' manipulazzjoni fil-qalba ta' dan is-suġġett. Tim taħt pressjoni jista' jagħmel it-throughput jidher b'saħħtu billi bil-kwiet iħalli r-rata tal-iskip titla', biljetti abbandunati, talbiet li jaqgħu bil-kwiet, xogħol li qatt ma jiġi magħdud bħala falliment. Il-garanzija hija li tsegwi r-rata tal-wasla, tas-suċċess, tal-falliment, u tal-iskip bħala erba' numri separati u viżibbli, l-istess dixxiplina li s-suġġett 1.2 jitlob għal kull metrika f'dan il-ktieb, sabiex rata tal-iskip li titla' ma tistax tinħeba wara tabella ċatta tat-throughput.
- **Tittratta "in-nies tagħna dejjem huma okkupati" bħala kumpliment:** huwa sintomu ta' użu għoli, il-kawża ewlenija ta' ħinijiet ta' stennija twal u mhux prevedibbli.
- **Tiddefinixxi mill-ġdid "fil-proċess" biex bil-kwiet tnaqqas ix-xogħol fil-proċess:** iċċaqlaq ix-xogħol għal stat mhux magħdud, "imblukkat," "fuq waqfa," mingħajr ma tbiddel kemm jieħu żmien biex jitlesta, u tkisser il-kontroll tal-liġi ta' Little li kien jaqbadha.
- **Tassumi li mudell tal-kju ma jeħtieġx manutenzjoni ladarba jinbena:** il-mudelli tal-wasla u l-kapaċità jinbidlu kontinwament, u mudell skadut jipproduċi tbassir ta' fiduċja żbaljat.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** L-ebda kju ma jitkejjel b'mod espliċitu; il-ħin tal-istennija jiġi diskuss b'mod aneddotali bħala "l-affarijiet iħossuhom bil-mod."
- **Livell 2, Żvilupp (Develop):** Ir-rata tal-wasla, ix-xogħol fil-proċess, u l-cycle time jiġu segwiti għal mill-inqas pipeline waħda, iżda qatt ma jiġu kkontrollati kontra l-liġi ta' Little jew kontra l-użu fuq riżorsi maqsuma.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-liġi ta' Little hija kontroll rutinarju ta' konsistenza fuq il-pipelines tal-konsenja, u l-użu jiġi segwit b'mod espliċitu għar-riżorsi maqsuma l-aktar sinifikanti.
- **Livell 4, Ġestjoni (Manage):** Ir-rata tas-suċċess, tal-falliment, u tal-iskip jiġu segwiti separatament għal kull kju sinifikanti, u d-deċiżjonijiet ta' kapaċità jużaw miri ta' użu, mhux biss id-domanda medja.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni timmudella l-pipelines ewlenin tagħha bħala kju ta' kjuwijiet, tidentifika l-konġestjonijiet veri b'mod sistematiku, u tista' tindika bidliet speċifiċi ta' kapaċità jew proċess magħmula minħabba analiżi tal-kju, b'titjib imkejjel tal-ħin tal-istennija x'turi.

## Ideat għad-diskussjoni

1. Agħżel waħda mill-pipelines tal-konsenja tagħna u iċċekkja jekk in-numri tagħha jissodisfawx il-liġi ta' Little llum.
2. Semmi r-riżorsa maqsuma waħda fl-organizzazzjoni tagħna li ħafna jaqblu li "dejjem hija okkupata," u sib in-numru attwali tal-użu tagħha.
3. Kif kienet tidher it-tabella tat-throughput tagħna kieku qsamnieha f'rati ta' suċċess, falliment, u skip għall-aħħar kwart?
4. Jekk kellna nżidu kapaċità ma' riżorsa maqsuma waħda eżattament din is-sena, liema, u liema evidenza tiġġustifika dan?

## Punti ewlenin

- **Il-liġi ta' Little**, ix-xogħol fil-proċess huwa daqs ir-rata tal-wasla immultiplikata bil-cycle time, hija prova, mhux euristika, u hija l-aktar kontroll rħis disponibbli jekk il-metriki tal-konsenja tiegħek humiex internament konsistenti.
- **Il-ħin tal-istennija jikber b'mod qawwi, mhux gradwali, hekk kif l-użu joqrob il-kapaċità sħiħa.** Ittratta "dejjem okkupata" bħala sinjal ta' twissija, mhux kumpliment.
- Segwi **r-rata tal-wasla, tas-suċċess, tal-falliment, u tal-iskip** separatament; li tħalltuhom f'numru wieħed ta' throughput huwa l-vettur ċentrali ta' manipulazzjoni ta' dan is-suġġett.
- Immudella pipeline b'ħafna stadji bħala **kju ta' kjuwijiet**, u investi fl-istadju bl-agħar taħlita ta' użu għoli u rata għolja ta' falliment jew skip, mhux fl-istadju li huwa l-aktar faċli biex jittejjeb.
- Ippreferi kontrolli rħas u adottabbli, **il-liġi ta' Little u t-traċċar tal-użu**, fuq simulazzjoni sħiħa tal-kju li ftit timijiet jisostnu.

## Referenzi u qari addizzjonali

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
