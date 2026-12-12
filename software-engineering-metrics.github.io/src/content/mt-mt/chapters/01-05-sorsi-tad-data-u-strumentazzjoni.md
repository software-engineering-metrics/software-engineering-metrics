# 1.5 Sorsi tad-data u strumentazzjoni

## Ħarsa ġenerali u motivazzjoni

Metrika hija affidabbli biss daqs id-data li hemm taħtha, u ħafna programmi tal-metriki jqattgħu ħafna aktar sforz fid-disinn tad-dashboards milli fil-verifika tal-pipeline li titmagħhom. Dan huwa 'l quddiem 'l ġewwa. Tabella sabiħa mibnija fuq strumentazzjoni inkonsistenti, awtorapportata, jew mkissra bil-kwiet hija agħar minn l-ebda tabella xejn, għax tidher awtorevoli waqt li hija ħażina. Dan is-suġġett huwa dwar il-pedament mhux glamurużi li l-bqija ta' dan il-ktieb jassumi: minn fejn tassew tiġi d-data tal-inġinerija, meta tafda strumentazzjoni awtomatizzata fuq awtorapport, u l-fallimenti tal-kwalità tad-data li bil-kwiet jinvalidaw metrika qabel ma jinduna xi ħadd.

Id-data tal-inġinerija tas-softwer tiġi minn ftit tipi ta' sorsi, kull wieħed b'karatteristiċi ta' affidabbiltà differenti. Il-kontroll tal-verżjonijiet u l-pipelines [CI/CD](https://en.wikipedia.org/wiki/CI/CD) jiġġeneraw rekords oġġettivi, bit-timestamps, diffiċli biex jiġu falsifikati ta' dak li fil-fatt seħħ. L-issue trackers u l-għodod tal-ġestjoni tal-proġetti jiġġeneraw rekords li jiddependu minn nies li jaġġornaw l-istat b'mod korrett u fil-pront, li ta' spiss jagħmlu b'mod inkonsistenti. L-istħarriġ jiġġeneraw data awtorapportata li hija ta' valur kbir għal affarijiet li l-ebda sistema ma tista' tosserva, bħas-sodisfazzjon, iżda hija suġġetta għal preġudizzju ta' ftakar u effetti ta' mixtieq soċjali. Il-pjattaformi ta' osservabbiltà jiġġeneraw telemetrija fil-livell tas-sistema li hija oġġettiva iżda tkopri biss dak li ġie strumentat. Li tkun taf minn liema kategorija tiġi d-data ta' metrika partikolari tgħidlek kemm tafdaha u liema modi ta' falliment toqgħod attent għalihom.

Fl-iskala tal-intrapriża u tal-gvern, il-problemi tal-kwalità tad-data jiżdiedu għaliex id-distanza bejn l-oriġini tad-data u l-użu finali tagħha f'dashboard tikber permezz ta' sistemi multipli, integrazzjonijiet, u trasformazzjonijiet. Qasam li jfisser ħaġa waħda fis-sistema sors jista' jfisser xi ħaġa differenti b'mod sottili sa meta jilħaq is-saff tar-rappurtar, u ħadd 'l isfel ma jinduna għax in-numru xorta jidher plawżibbli. Li tagħmel l-istrumentazzjoni sewwa hija inqas eċċitanti milli tagħmel il-oqfsa sewwa, iżda hija l-pedament li fuqu jistrieħ kollox ieħor f'dan il-ktieb.

## Prinċipji ewlenin

- **Ippreferi l-istrumentazzjoni fuq l-awtorapport kull fejn is-sistema tista' tosserva l-avveniment direttament.** Timestamp ta' deploy mill-pipeline huwa aktar affidabbli mill-għadd awtorapportat ta' deployments ta' tim.
- **Uża l-awtorapport biss għal dak li ma jistax jiġi osservat direttament.** Is-sodisfazzjon, il-frizzjoni perċepita, u l-benessri m'għandhomx sostitut ta' sistema ta' rekord; staqsi direttament u iddisinja l-istħarriġ tajjeb (suġġett 3.7). Irriżerva l-awtorapport speċifikament għal dik il-kategorija.
- **Id-data ta' kull metrika għandha sistema sors, metodu ta' ġbir, u mod ta' falliment magħruf.** Iddokumenta t-tlieta, mhux biss id-definizzjoni.
- **Il-kwalità tad-data tiddeterjora bil-kwiet.** Pipeline li ħadmet sew sena ilu tista' tkun maqsuma bil-kwiet illum, u dashboard se jibqa' jirrenderja numru ħażin mingħajr ilment.
- **Strumenta fil-punt tal-verità, mhux wara traduzzjoni.** Kull ħoppla bejn l-avveniment u d-dashboard hija opportunità li t-tifsira tiżżerżaq.

## Rakkomandazzjonijiet

### Immappja kull metrika għas-sistema sors attwali tagħha qabel ma tafdaha

Għal kull metrika fuq dashboard, semmi s-sistema speċifika li tiġġenera l-avveniment sottostanti: il-pipeline CI/CD għall-avvenimenti ta' deploy, il-host tal-kontroll tal-verżjonijiet għall-avvenimenti ta' commit u merge, l-incident tracker għar-rekords tal-outage, il-pjattaforma tal-istħarriġ għas-sodisfazzjon awtorapportat. Jekk ma tistax issemmi s-sistema eżatta, ma tafx tassew minn fejn jiġi n-numru, u ma tistax tevalwa l-affidabbiltà tiegħu. Dan il-mappjar huwa prerekwiżit għall-karta tal-governanza tas-suġġett 1.4, mhux eżerċizzju separat.

### Strumenta fl-avveniment, mhux fir-rapport

L-aktar data affidabbli tqabbad avveniment awtomatikament fil-mument li jseħħ: pipeline tirreġistra deploy fl-istant li jitlesta, sistema tal-kontroll tal-verżjonijiet tirreġistra merge fl-istant li jinżel. Data li tiddependi fuq bniedem li jiftakar jaġġorna qasam tal-istat wara, li jimmarka biljett "lest," li jirreġistra deploy manwalment f'spreadsheet, tiddeterjora fl-eżattezza hekk kif tkun 'il bogħod mill-avveniment attwali u hekk kif il-persuna responsabbli ssir aktar okkupata. Kull fejn jeżisti avveniment awtomatizzat, ippreferih fuq proxy rrappurtat mill-bniedem għall-istess fatt.

### Irriżerva l-istħarriġ għal dak li persuna biss tista' tgħidlek

Xi affarijiet verament ma jistgħux jiġu osservati mit-telemetrija tas-sistema: jekk inġinier iħossx ix-xogħol tiegħu sinifikanti, jekk proċess iħossx frustranti, jekk ir-riskju ta' burnout qed jiżdiedx. Dawn jeħtieġu li tistaqsi direttament, u stħarriġ iddisinjat tajjeb (is-suġġett 3.7 jiddeskrivi l-mekkaniżmi) huwa l-għodda t-tajba. L-iżball huwa li tuża l-awtorapport għal affarijiet li sistema setgħet tosserva direttament, billi titlob lill-inġiniera jistmaw il-frekwenza tad-deployment tagħhom stess minflok ma tiġbidha mill-pipeline, li tintroduċi storbju u preġudizzju bla bżonn f'data li setgħet kienet oġġettiva.

### Ibni kontrolli tal-kwalità tad-data fil-pipeline nnifisha

Ittratta l-pipelines tal-metriki bl-istess rigoru bħall-kodiċi tal-produzzjoni: żid kontrolli awtomatizzati li jimmarkaw meta sors jieqaf jibgħat data, meta d-distribuzzjoni ta' qasam tinbidel b'mod mhux mistenni, jew meta għadd jinżel għal żero b'mod mhux mistenni. Dashboard li bil-kwiet jirrenderja data skaduta jew maqsuma bħallikieku kienet kurrenti huwa agħar minn dashboard li viżibbilment juri "data mhix disponibbli," għax l-ewwel jeroda l-fiduċja b'mod inviżibbli waqt li t-tieni għall-inqas jgħid il-verità dwar il-limitazzjonijiet tiegħu stess.

### Iddokumenta l-metodu tal-ġbir flimkien mad-definizzjoni

Definizzjoni ta' metrika ("lead time for changes") mhix kompluta mingħajr il-metodu tal-ġbir tagħha (imkejjel mit-timestamp tal-ewwel commit fil-kontroll tal-verżjonijiet sat-timestamp tad-deploy tal-produzzjoni fil-pipeline, bl-esklużjoni tal-fergħat hotfix). Żewġ timijiet bl-istess definizzjoni iżda b'metodi ta' ġbir differenti xorta se jipproduċu numri mhux komparabbli. Irreġistra t-tnejn fil-karta tal-metriki mis-suġġett 1.4, u ttratta bidla f'wieħed minnhom bħala bidla li teħtieġ l-istess reviżjoni dokumentata.

## Kompromessi: vantaġġi u żvantaġġi

| Tip ta' sors | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Strumentazzjoni awtomatizzata tal-pipeline (CI/CD, kontroll tal-verżjonijiet) | Oġġettiva, bit-timestamps, diffiċli biex tiġi falsifikata, sforz kontinwu baxx | Teħtieġ investiment inġinerija bil-quddiem biex tinbena u tinżamm |
| Data tal-issue tracker u tal-ġestjoni tal-proġetti | Disponibbli ħafna, familjari għat-timijiet | Tiddependi fuq id-diliġenza tal-bniedem; ta' spiss inkonsistenti bejn it-timijiet |
| Stħarriġ u awtorapport | L-uniku sors għall-esperjenza suġġettiva (sodisfazzjon, benessri) | Preġudizzju ta' ftakar, preġudizzju ta' mixtieq soċjali, għeja tar-rispons |
| Pjattaformi ta' osservabbiltà u telemetrija | Sinjal rikk, f'ħin reali, fil-livell tas-sistema | Tkopri biss dak li ġie strumentat b'mod espliċitu; tista' tkun għalja fl-iskala |

It-tensjoni ċentrali hija **oġġettività kontra kopertura**. L-istrumentazzjoni awtomatizzata hija l-aktar sors affidabbli iżda ma tistax tosserva l-esperjenza suġġettiva xejn, waqt li l-istħarriġ jistgħu jilħqu eżattament dak li l-awtomazzjoni ma tistax iżda jġorru riskju reali ta' preġudizzju. Solvi t-tensjoni billi tuża strumentazzjoni awtomatizzata kull fejn avveniment jista' jiġi osservat direttament, u tirriżerva l-awtorapport speċifikament u biss għal dak li verament jeħtieġ li tistaqsi persuna, qatt bħala sostitut għażżien għal data li sistema setgħet tipprovdi.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Għall-ħames metriki l-aktar importanti tagħna, nistgħu nsemmu s-sistema sors eżatta u l-metodu tal-ġbir għal kull waħda, jew qed nassumu definizzjoni mingħajr ma nafu minn fejn tassew tiġi d-data?** Din hija lakuna sorprendentement komuni: metrika tiġi adottata minn qafas jew mid-dashboard default ta' fornitur, u ħadd fit-tim kurrenti ma jaf tassew liema sistema tiġġenera d-data sottostanti jew kif. Segwi kull waħda lura għall-oriġini tagħha bħala eżerċizzju ta' grupp.

2. **Liema mill-metriki tagħna jiddependu fuq awtorapport għal xi ħaġa li sistema setgħet tosserva direttament, u x'se jieħu biex nissostitwixxu dak l-awtorapport b'strumentazzjoni reali?** Għadd awtorapportat ta' deployments, sigħat ta' xogħol awtorapportati, u ċiklu ta' żmien awtostmat huma kollha eżempji komuni ta' użu tas-sors ħażin tad-data għal xi ħaġa li l-awtomazzjoni setgħet taqbad b'mod aktar affidabbli. Identifika dawn u agħti prijorità lis-sostituzzjoni ta' dawk b'interessi l-aktar għoljin.

3. **Kif nkunu nafu jekk waħda mill-pipelines tad-data tagħna nkisret bil-kwiet?** Ħafna organizzazzjonijiet jiskopru pipeline tal-metriki maqsuma biss meta xi ħadd jinnota li numru jidher inplawżibbli, li jista' jieħu xhur. Iddiskuti jekk xi waħda mill-pipelines tiegħek għandhiex kontrolli awtomatizzati tas-saħħa llum, u jekk le, liema minnhom l-aktar jeħtieġuhom l-ewwel.

4. **Fejn traduzzjoni bejn sistemi biddlet it-tifsira ta' metrika mingħajr ma ħadd iddeċieda dan apposta?** Qasam li jfisser ħaġa waħda f'sistema sors jista' jfisser xi ħaġa differenti b'mod sottili wara integrazzjoni jew migrazzjoni, u n-numru li jirriżulta jista' jidher plawżibbli waqt li huwa ħażin. Għaddi mit-triq sħiħa tad-data tal-aktar metrika konsegwenzjali tiegħek u fittex punti ta' traduzzjoni.

5. **Niddokumentaw il-metodi tal-ġbir, mhux biss id-definizzjonijiet, fil-karta tal-metriki tagħna?** Żewġ timijiet jistgħu jaqsmu l-isem u d-definizzjoni ta' metrika waqt li jikkalkulawha minn metodi ta' ġbir differenti, u jipproduċu numri li mhumiex tassew komparabbli. Awditja kampjun tal-kartiet tiegħek kontra din il-lakuna speċifika.

6. **Kif nagħmlu d-distinzjoni bejn trend ġenwin u artefatt tal-kwalità tad-data meta numru jiċċaqlaq b'mod mhux mistenni?** Bidla f'daqqa f'metrika ta' spiss hija l-ewwel sinjal jew ta' bidla reali jew ta' pipeline maqsuma, u biex tiddistingwi bejniethom trid tkun taf is-sors tad-data biżżejjed biex tinvestiga malajr. Iddiskuti l-proċess attwali tat-tim tiegħek għall-aħħar bidla mhux spjegata f'metrika li ltqajt magħha.

## Perspettiva skont is-settur

**Startup.** B'stack żgħir, il-biċċa l-kbira tal-metriki tiegħek jistgħu jiġu direttament mill-fornitur CI/CD, il-host tal-kontroll tal-verżjonijiet, u għodda ħafifa tal-istħarriġ, mingħajr ma tibni pipelines apposta. Ir-riskju huwa li taqbeż anke l-kontrolli bażiċi tas-saħħa għax it-tim qed jimxi malajr; kontroll awtomatizzat ta' ħames minuti li sors tad-data għadu jibgħat avvenimenti huwa assigurazzjoni rħisa kontra t-titjir għomja bil-kwiet.

**Negozju żgħir.** Ibbaża fuq ir-rappurtar built-in tal-għodod eżistenti tiegħek minflok ma tibni pipelines tad-data apposta li m'għandekx il-kapaċità li żżomm. Kun espliċitu dwar liema numri jiġu minn sistemi awtomatizzati u liema huma stimi li xi ħadd jittajpja f'spreadsheet, għax it-tnejn iġorru affidabbiltà differenti ħafna, anke jekk jispiċċaw fuq l-istess paġna.

**Intrapriża.** Il-problemi tal-kwalità tad-data jiżdiedu fuq integrazzjonijiet, migrazzjonijiet, u konfini tal-unitajiet tan-negozju. Investi f'pipelines tad-data ċentralizzati u mmonitorjati tajjeb għall-metriki l-aktar konsegwenzjali tiegħek, ibni kontrolli awtomatizzati tal-kwalità tad-data bħala prattika standard, u awditja l-metodi tal-ġbir, mhux biss id-definizzjonijiet, kull meta tqabbel metriki fl-unitajiet tan-negozju.

**Gvern.** Il-provenjenza tad-data tista' ġġorr piż legali u ta' awditjar: figura tal-prestazzjoni ppubblikata tista' teħtieġ li tgħix awditu estern mhux biss tal-valur tagħha iżda tal-katina sħiħa tal-ġbir tagħha. Iddokumenta l-lineage tad-data b'mod espliċitu, żomm rekords storiċi tal-metodi tal-ġbir anke wara li tinbidel metodoloġija, u kun lest li turi eżattament kif ġie prodott numru, mhux biss x'jaqra bħalissa.

## Eżempji

**Intrapriża.** Il-mexxejja tal-inġinerija ta' kumpanija tas-servizzi finanzjarji kienu qed isegwu "lead time for changes" għal sentejn qabel ma skoprew li migrazzjoni ta' pipeline tad-data tmintax-il xahar qabel kienet biddlet bil-kwiet is-sors tat-timestamp mill-ewwel commit għall-ħolqien tal-pull request, li qasar il-lead time apparenti b'medja ta' diversi sigħat fuq kull tim mingħajr ma ħadd innota jew approva l-bidla. Is-soluzzjoni stabbiliet kontroll tal-kwalità tad-data li jqabbel id-distribuzzjoni ta' kull metrika ġimgħa wara ġimgħa u jimmarka bidliet statistikament mhux tas-soltu għal reviżjoni mill-bniedem, li qabad żewġ kwistjonijiet oħra kwieti tal-pipeline fis-sena ta' wara.

**Gvern.** Dashboard pubbliku tal-affidabbiltà tas-servizz ta' aġenzija tat-trasport ibbaża fuq taħlita ta' telemetrija awtomatizzata ta' sensers u rapporti ta' inċidenti mdaħħla manwalment minn uffiċċji reġjonali. Awditu sab li reġjuni b'inqas kapaċità tal-persunal kienu sistematikament qed jirrapportaw inqas inċidenti minuri, mhux minn diżonestà iżda sempliċement għax id-dħul manwali kien jikkompeti għall-ħin ma' xogħol aktar urġenti, li kien ifisser li l-figura tal-affidabbiltà ppubblikata kienet aħjar mir-realtà eżattament fir-reġjuni li kienu jaffordjaw l-inqas manutenzjoni b'riżorsi insuffiċjenti li tgħaddi mingħajr ma tiġi nnutata. Is-soluzzjoni tal-aġenzija ssostitwixxiet id-dħul manwali tal-inċidenti b'reġistrazzjoni awtomatika attivata minn sensers fejn possibbli u żiedet stima dokumentata tal-kopertura tar-rappurtar manwali flimkien mal-figura ppubblikata.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq strumentazzjoni soda huwa fiduċja: tim ta' mexxejja li jafda d-data tiegħu jista' jaġixxi fuqha b'mod deċiżiv, waqt li tim li nħaraq minn pipeline maqsuma bil-kwiet jibda jirrevedi kull numru, li jbaxxi kull deċiżjoni li tiddependi minn metriki. Dak it-telf ta' fiduċja huwa għali u diffiċli biex jissewwa, ta' spiss jieħu ħafna aktar żmien biex jerġa' jinbena milli kien jiswa l-investiment oriġinali fl-istrumentazzjoni.

L-ispiża totali tas-sjieda ta' strumentazzjoni tajba tinkludi x-xogħol tal-inġinerija bil-quddiem biex jinbnew pipelines affidabbli u l-ispiża kontinwa ta' monitoraġġ tal-kwalità tad-data, it-tnejn faċli biex jiġu sottoinvestiti għax l-ebda waħda ma tipproduċi tile ta' dashboard viżibbli għaliha. Dak is-sottoinvestiment huwa ekonomija falza: l-ispiża li tiskopri pipeline maqsuma bil-kwiet wara xhur ta' deċiżjonijiet meħuda fuq data ħażina hija ħafna ogħla mill-ispiża li tibni l-kontrolli tas-saħħa li kienu jaqbduha fl-ewwel jum.

## Anti-mudelli u nases

- **Tafda numru mingħajr ma tkun taf is-sistema sors tiegħu:** metrika adottata minn qafas jew default ta' fornitur mingħajr ma ħadd isegwi minn fejn tassew tiġi d-data.
- **Awtorapport ta' dak li sistema setgħet tosserva direttament:** jintroduċi storbju u preġudizzju bla bżonn f'data li setgħet kienet oġġettiva.
- **L-ebda kontrolli awtomatizzati tal-kwalità tad-data fuq pipeline tal-metriki:** pipeline maqsuma bil-kwiet tista' tirrenderja numri ħżiena għal xhur mingħajr ma tiġi skoperta.
- **Tiddokumenta biss id-definizzjoni, mhux il-metodu tal-ġbir:** żewġ timijiet bl-istess isem ta' metrika xorta jistgħu jkunu qed jikkalkulaw numri mhux komparabbli.
- **Dashboard li jirrenderja "0" jew data skaduta bħallikieku kienet kurrenti, mingħajr indikazzjoni ta' falliment tas-sors:** agħar minn messaġġ viżibbli ta' "data mhix disponibbli."
- **Reġjuni jew timijiet b'riżorsi insuffiċjenti li sistematikament jirrapportaw inqas minħabba l-piż tad-dħul manwali:** lakuna fil-kwalità tad-data li tikkorrelata ma' eżattament l-oqsma li jeħtieġu l-aktar attenzjoni.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Ħadd ma jista' b'mod affidabbli jsegwi metrika lura għas-sistema sors tagħha; il-pipelines m'għandhomx kontrolli tas-saħħa u l-fallimenti jgħaddu mingħajr ma jiġu nnutati.
- **Livell 2, Żvilupp (Develop):** Xi metriki għandhom sorsi dokumentati, iżda l-metodi tal-ġbir huma inkonsistenti u l-kontrolli tal-kwalità tad-data huma ad hoc fl-aħjar każ.
- **Livell 3, Standardizzazzjoni (Standardize):** Kull metrika rregolata tiddokumenta s-sistema sors u l-metodu tal-ġbir tagħha; il-pipelines awtomatizzati huma preferuti fuq l-awtorapport kull fejn avveniment jista' jiġi osservat direttament.
- **Livell 4, Ġestjoni (Manage):** Kontrolli awtomatizzati tal-kwalità tad-data jimmonitorjaw kull pipeline konsegwenzjali, jimmarkaw anomaliji għal reviżjoni, u l-lineage tad-data hija dokumentata u awditjabbli.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tittratta l-kwalità tad-data bħala dixxiplina tal-inġinerija ta' prima klassi bil-monitoraġġ u r-rispons għall-inċidenti tagħha stess, u tista' turi provenjenza sħiħa għal kwalunkwe metrika ppubblikata fuq talba.

## Ideat għad-diskussjoni

1. Nistgħu nsegwu l-aqwa tliet metriki tagħna lura għas-sistema sors eżatta tagħhom issa, live, f'din il-laqgħa?
2. Liema mill-metriki kurrenti tagħna jiddependu fuq awtorapport għal xi ħaġa li sistema tista' tkejjel direttament?
3. Xi waħda mill-pipelines tal-metriki tagħna għandha kontrolli awtomatizzati tas-saħħa llum?
4. Meta skoprejna l-aħħar pipeline tad-data maqsuma bil-kwiet, u kemm kienet ilha ħażina?
5. Fejn id-dħul manwali tad-data joħloq lakuna bejn ir-realtà rrappurtata u dik attwali?

## Punti ewlenin

- Ippreferi **strumentazzjoni awtomatizzata** fuq l-awtorapport kull fejn sistema tista' tosserva l-avveniment direttament; irriżerva l-awtorapport għal esperjenza verament suġġettiva.
- Kull metrika teħtieġ **sistema sors u metodu tal-ġbir** dokumentati, mhux biss definizzjoni.
- Il-kwalità tad-data **tiddeterjora bil-kwiet**; ibni kontrolli awtomatizzati fil-pipeline nnifisha minflok ma tiskopri ksur bi tfixkil.
- Strumenta **fl-avveniment**, mhux wara traduzzjoni, biex timminimizza t-tiżżerżiq bejn dak li ġara u dak li juri d-dashboard.
- L-ispiża ta' pipeline maqsuma bil-kwiet, xhur ta' deċiżjonijiet meħuda fuq data ħażina, taqbeż ħafna l-ispiża tal-kontrolli tas-saħħa li kienu jaqbduha.

## Referenzi u qari addizzjonali

- *Observability Engineering*, minn Charity Majors, Liz Fong-Jones, u George Miranda (prinċipji tad-disinn tal-istrumentazzjoni u tat-telemetrija).
- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (approċċ ta' strumentazzjoni wara l-metriki DORA).
- *Data Quality: The Accuracy Dimension*, minn Jack E. Olson (kunċetti tal-kwalità tad-data applikabbli għall-pipelines tal-metriki).
- *How to Measure Anything*, minn Douglas W. Hubbard (metodi ta' kejl għal kwantitajiet li jidhru diffiċli biex jiġu osservati direttament).
