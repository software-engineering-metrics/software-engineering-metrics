# 3.3 Metriki tal-prestazzjoni u proxies tar-riżultati

## Ħarsa ġenerali u motivazzjoni

**Prestazzjoni**, il-P f'SPACE (suġġett 3.1), hija d-dimensjoni l-aktar spiss imħawda mal-attività, u dik il-konfużjoni hija eżattament dak li dan is-suġġett jeżisti biex jipprevjeni. Il-prestazzjoni tistaqsi jekk ix-xogħol ta' inġinier jew ta' tim fil-fatt ipproduċiex [riżultat](https://en.wikipedia.org/wiki/Outcome_(probability)) tajjeb: feature li ġiet ikkonsenjata u ħadmet, sistema li baqgħet affidabbli, bidla li ċċaqalqet metrika tan-negozju jew tal-utent fid-direzzjoni t-tajba. L-attività (suġġett 3.4) tistaqsi biss kemm kien hemm moviment. Tim jista' jkun attiv ħafna u b'prestazzjoni baxxa, jikkonsenja kontinwament bidliet żgħar li qatt ma jċaqalqu riżultat, u l-bil-kontra huwa daqstant possibbli: tim li jikkonsenja rarament iżda li l-bidliet tiegħu b'mod affidabbli jaslu eżatt tajbin.

Id-diffikultà b'din id-dimensjoni hija li r-riżultat ta' spiss ma jistax jiġi attribwit lil persuna waħda jew anke tim wieħed; ir-riżultati tas-softwer joħorġu mill-kollaborazzjoni, minn deċiżjonijiet meħuda xhur qabel minn nies li minn dakinhar marru għal proġetti oħra, minn kundizzjonijiet tas-suq li l-ebda inġinier ma jikkontrolla. Ir-riċerkaturi SPACE kienu espliċiti dwar dan: il-prestazzjoni għandha titkejjel fil-livell tas-sistema jew tat-tim bl-użu ta' sinjali multipli li jikkonverġu, mhux imnaqqsa għal numru wieħed u ċertament mhux attribwita lil inġinier individwali b'mod iżolat. Dan is-suġġett jieħu dik il-gwida bis-serjetà u jittratta l-attribuzzjoni tal-prestazzjoni individwali bħala nassa li trid tiġi evitata b'mod attiv, mhux shortcut li jittieħed meta jkun konvenjenti.

Għal timijiet kbar, li tikseb il-kejl tal-prestazzjoni tajjeb huwa dak li jifred programm ta' metriki li fil-fatt itejjeb ir-riżultati minn wieħed li sempliċement jippremja l-ħin viżibbli ta' xogħol. L-organizzazzjonijiet tal-intrapriża li jqabblu l-prestazzjoni fuq ħafna timijiet jeħtieġu sinjali li jirreżistu l-manipulazzjoni permezz tal-volum ta' output mhux ipproċessat; l-organizzazzjonijiet tal-gvern li jiġġustifikaw investiment fit-teknoloġija lill-korpi ta' sorveljanza jeħtieġ juru li l-isforz tal-inġinerija pproduċa riżultati reali, mhux biss artefatti kkonsenjati, li huwa preċiżament il-prinċipju tar-riżultati-fuq-output tas-suġġett 1.3 applikat għal din id-dimensjoni speċifika.

## Prinċipji ewlenin

- **Il-prestazzjoni tkejjel jekk ix-xogħol ipproduċiex riżultat tajjeb, mhux kemm xogħol seħħ.** Din hija d-distinzjoni ċentrali mid-dimensjoni tal-attività.
- **Uża sinjali multipli li jikkonverġu, qatt numru wieħed tal-prestazzjoni.** L-ebda proxy individwali mhu affidabbli biżżejjed biex joqgħod waħdu.
- **Kejjel fil-livell tat-tim jew tas-sistema.** L-attribuzzjoni tar-riżultati individwali normalment mhix affidabbli u tistieden eżattament il-manipulazzjoni li dan il-ktieb iwissi kontriha matulu.
- **Il-kwalità hija parti mill-prestazzjoni, mhux tħassib separat.** Xogħol li jiġi kkonsenjat iżda jkisser xi ħaġa oħra verament ma wettaqx tajjeb.
- **Sinjal tal-prestazzjoni mingħajr deċiżjoni marbuta miegħu huwa dekorazzjoni**, eżattament skont il-prinċipju ġenerali tas-suġġett 1.1 applikat għal din id-dimensjoni.

## Rakkomandazzjonijiet

### Għaqqad diversi sinjali li jikkonverġu aktar milli punteġġ wieħed tal-prestazzjoni

Iġbed evidenza tal-prestazzjoni minn sorsi multipli: ir-rata tal-falliment tal-bidliet (suġġett 2.10) u r-rata tal-ħarba tad-difetti (suġġett 5.1) għall-kwalità, ir-riżultati tad-deployment marbuta mal-adozzjoni attwali tal-features (suġġett 5.2) biex tara jekk ix-xogħol kienx importanti, u evalwazzjoni kwalitattiva mill-pari jew mill-maniġer tal-kontribuzzjoni ta' tim lill-għanijiet strateġiċi għall-kuntest li metrika pura ma tistax taqbad. L-ebda waħda minn dawn mhi affidabbli waħedha; flimkien, meta jikkonverġu fuq l-istess konklużjoni, huma ferm aktar affidabbli minn kwalunkwe numru wieħed.

### Kejjel fil-livell tat-tim, irreżisti l-attribuzzjoni individwali

Ir-riżultati tas-softwer rarament huma l-prodott tax-xogħol ta' persuna waħda; joħorġu minn deċiżjonijiet tad-disinn, feedback tar-reviżjoni, xogħol preċedenti minn nies li jista' jkun li minn dakinhar telqu mit-tim, u kollaborazzjoni fuq il-konfini. L-attribuzzjoni ta' riżultat lil inġinier wieħed normalment hija preċiżjoni falza li tinjora din ir-realtà u toħloq inċentiv qawwi għall-individwi biex iħarsu l-kreditu aktar milli jikkollaboraw liberament, eżattament it-tip ta' distorsjoni tal-inċentivi li s-suġġett 1.2 iwissi kontriha.

### Daħħal il-kwalità fid-definizzjoni tal-prestazzjoni direttament

Feature li tiġi kkonsenjata fil-ħin iżda tikkawża mewġa ta' inċidenti fil-produzzjoni ma wettqitx tajjeb, anke jekk veduta nava ta' output biss tgħoddha bħala kkonsenjata. Ibni r-rata tal-falliment tal-bidliet, ir-rata tal-ħarba tad-difetti, u d-data tal-inċidenti wara r-rilaxx direttament fil-mod kif tevalwa l-prestazzjoni, aktar milli tittratta l-kwalità bħala tħassib separat u skonnettjat imkejjel biss fil-Parti 4 u fil-Parti 6 ta' dan il-ktieb.

### Uża data tal-prestazzjoni biex tinforma deċiżjonijiet ta' investiment u proċess, mhux klassifikazzjonijiet individwali

L-użu produttiv tad-data tal-prestazzjoni huwa li tiddeċiedi fejn tinvesti aktar (tim li konsistentement jikkonsenja riżultati b'saħħithom jixraqlu aktar riżorsi u awtonomija) u fejn tinvestiga (tim li x-xogħol tiegħu konsistentement ma jinżilx jixraqlu għajnuna, mhux tort, skont it-tfassil dijanjostiku tas-suġġett 1.1). Il-klassifikazzjoni ta' individwi jew timijiet b'mod kompetittiv kontra xulxin fuq data tal-prestazzjoni tistieden eżattament il-manipulazzjoni u l-ħsara tal-morali li dan il-ktieb iwissi kontriha u rarament tipproduċi riżultati aħjar mill-użu dijanjostiku.

### Kun onest dwar il-limiti tal-attribuzzjoni, speċjalment għal timijiet tal-pjattaforma u tal-abilitazzjoni

Timijiet li jibnu infrastruttura maqsuma, għodod interni, jew kapaċitajiet tal-pjattaforma (is-suġġett tal-inġinerija tal-pjattaforma tal-ktieb oħt `software-engineering-guide` ikopri dan direttament) ta' spiss għandhom il-kontribuzzjoni tagħhom għar-riżultati diversi passi 'l bogħod minn kwalunkwe metrika waħda li tħares lejn il-klijent. Kejjel il-prestazzjoni ta' dawn it-timijiet permezz tal-effett tagħhom fuq it-timijiet li jabilitaw, l-adozzjoni tal-pjattaforma tagħhom, tnaqqis fil-frizzjoni rrappurtata minn timijiet konsumaturi, aktar milli ġġiegħel metrika tar-riżultat dirett mhux xierqa fuq xogħol li huwa intrinsikament indirett.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Punteġġ wieħed tal-prestazzjoni għal kull tim | Sempliċi biex tippreżenta u tqabbel | Preċiżjoni falza; jaħbi liema sinjal sottostanti fil-fatt mexxa l-punteġġ |
| Sinjali multipli li jikkonverġu | Aktar affidabbli, jirreżisti l-manipulazzjoni ta' metrika waħda | Aktar diffiċli biex jiġi mqassar f'numru wieħed; jeħtieġ aktar kuntest biex jiġi interpretat |
| Kejl tal-prestazzjoni fil-livell tat-tim | Jaqbel ma' kif ir-riżultati tas-softwer fil-fatt joħorġu | Ma jistax iwieġeb direttament mistoqsijiet dwar il-kontribuzzjoni individwali |
| Attribuzzjoni tal-prestazzjoni fil-livell individwali | Iħoss aktar direttament azzjonabbli għar-reviżjonijiet | Normalment preċiżjoni falza; riskju qawwi ta' manipulazzjoni u protezzjoni tal-kreditu |

It-tensjoni ċentrali hija **preċiżjoni kontra onestà**. Numru wieħed tal-prestazzjoni għal kull tim, jew agħar, għal kull individwu, huwa faċli biex titqabbel u tikklassifika, iżda dik il-preċiżjoni normalment hija falza, li taħbi inċertezza reali dwar l-attribuzzjoni u l-kwalità wara figura li tidher nadifa. Solvi t-tensjoni billi taċċetta stampa b'ħafna sinjali inqas pulita bħala dik onesta, u billi tirreżisti l-pressjoni mill-mexxejja jew mill-proċessi tar-reviżjoni tal-prestazzjoni biex terġa' tikkrolla f'punteġġ wieħed b'preċiżjoni falza.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Il-kejl kurrenti tagħna tal-prestazzjoni jgħaqqad sinjali multipli li jikkonverġu, jew jiddependi fuq numru wieħed li jħossu aktar preċiż milli fil-fatt hu?** Awditja dak li bħalissa ssejjaħ "metrika tal-prestazzjoni" u ċċekkja kemm sinjali indipendenti u konverġenti fil-fatt jidħlu fiha.

2. **Qatt attribwejna l-prestazzjoni ta' tim jew ta' individwu mingħajr ma qisna n-natura kollaborattiva u bejn it-timijiet ta' kif ir-riżultat attwalment seħħ?** Agħżel storja ta' suċċess reċenti u segwi kemm minnha kienet tiddependi fuq nies, deċiżjonijiet, jew xogħol preċedenti barra t-tim jew l-individwu li ngħata l-kreditu.

3. **Il-kejl tagħna tal-prestazzjoni jinkludi l-kwalità, jew biss il-veloċità tal-konsenja u l-volum tal-output?** Feature kkonsenjata li aktar tard ikkawżat inċidenti sinifikanti fil-produzzjoni m'għandhiex tikseb punteġġ bħala prestazzjoni għolja; iċċekkja jekk il-kejl kurrenti tiegħek kienx attwalment jaqbad dan il-każ.

4. **Kif inkejlu l-prestazzjoni tat-timijiet tal-pjattaforma jew tal-abilitazzjoni li l-kontribuzzjoni tagħhom għar-riżultati hija indiretta?** Jekk it-tweġiba onesta hija "ma nagħmluhx tajjeb," dik il-lakuna tixraq li tissemma u tiġi indirizzata direttament aktar milli tħalli dawk it-timijiet effettivament mhux imkejla jew imkejla b'mod inġust kontra metriki tar-riżultat li jħarsu lejn il-klijent li ma jidħlux għax-xogħol tagħhom.

5. **Data tal-prestazzjoni qatt ġiet użata biex tikklassifika individwi b'mod kompetittiv kontra xulxin, formalment jew b'mod informali?** Din it-tiżżerżiq, simili għar-riskju tad-data tas-sodisfazzjon fis-suġġett 3.2, tagħmel ħsara kemm lill-onestà tad-data kif ukoll lir-rieda tat-tim li jikkollabora miftuħ.

6. **Meta s-sinjali konverġenti tagħna ma jaqblux, per eżempju veloċità għolja ta' konsenja iżda rata ta' difetti li qed titla', x'nikkonkludu, u l-proċess tagħna jittratta dak in-nuqqas ta' qbil tajjeb?** In-nuqqas ta' qbil bejn is-sinjali nnifsu huwa informazzjoni siewja; iddiskuti jekk it-tim tiegħek bħalissa jittrattahx bħala storbju li jiġi injorat jew bħala sejba ġenwina li tixraq investigazzjoni.

## Perspettiva skont is-settur

**Startup.** Il-prestazzjoni normalment hija viżibbli direttament: il-feature ħadmet, il-klijenti adottawha, il-metrika ċċaqalqet. Kejl formali b'ħafna sinjali ta' spiss mhux meħtieġ f'din l-iskala; ir-riskju minflok huwa li tattribwixxi suċċess jew falliment wisq malajr lil persuna waħda f'tim żgħir li jimxi malajr u kollaborattiv ħafna fejn il-kreditu u t-tort rarament jappartjenu lil individwu wieħed biss.

**Negozju żgħir.** Għaqqad kwalunkwe data tal-konsenja u tal-kwalità li diġà għandek (suġġett 2.10, suġġett 5.1) ma' konversazzjoni diretta u onesta dwar jekk ix-xogħol reċenti fil-fatt għenx lin-negozju, aktar milli tibni strumentazzjoni formali b'ħafna sinjali li ma għandekx il-kapaċità li żżomm.

**Intrapriża.** Hawn fejn id-dixxiplina tal-kejl fil-livell tat-tim u b'ħafna sinjali jiggwadanja l-investiment tagħha, peress li l-pressjoni biex tnaqqas il-prestazzjoni għal numru wieħed komparabbli fuq għexieren ta' timijiet hija l-aktar qawwija hawn, u l-ħsara minn preċiżjoni falza tiżdied fuq id-deċiżjonijiet tar-riżorsi tal-organizzazzjoni kollha. Irreżisti dik il-pressjoni b'mod espliċitu u ibni l-każ b'ħafna sinjali għaliex dan huwa importanti.

**Gvern.** Li turi li l-investiment tal-inġinerija pproduċa riżultati reali, mhux biss artefatti kkonsenjati, ta' spiss huwa l-mistoqsija ċentrali li korp ta' sorveljanza jistaqsi. Kejl tal-prestazzjoni b'ħafna sinjali, marbut b'mod espliċitu mal-metriki tar-riżultati (suġġett 5.3) aktar milli proxies ta' konsenja biss, jagħti tweġiba ferm aktar b'saħħitha u difendibbli minn għadd ta' attività jew konsenja biss.

## Eżempji

**Intrapriża.** Il-mexxejja ta' kumpanija tat-teknoloġija tal-bejgħ bl-imnut kienu qed jikklassifikaw b'mod informali t-timijiet tal-inġinerija skont il-story points imlestija għal kull sprint, billi ttrattaw dan bħala proxy tal-prestazzjoni. Wara li adottaw approċċ b'ħafna sinjali, li jgħaqqad data tal-konsenja, ir-rata tal-falliment tal-bidliet, u l-adozzjoni tal-features wara r-rilaxx, il-mexxejja sabu li t-tim bl-ogħla rata ta' tlestija ta' story points kellu l-aktar rata baxxa ta' adozzjoni tal-features fil-kumpanija: kienu qed jikkonsenjaw malajr iżda jibnu affarijiet li l-klijenti ma użawx. L-allokazzjoni mill-ġdid tal-prijoritajiet tal-pjan direzzjonali ta' dak it-tim abbażi tal-istampa aktar sħiħa tal-prestazzjoni, aktar milli l-klassifikazzjoni qarrieqa ta' numru wieħed, idderieġiet kapaċità sinifikanti tal-inġinerija lejn xogħol b'impatt ogħla fi żmien kwart wieħed.

**Gvern.** Il-programm tal-inġinerija ta' aġenzija nazzjonali tat-taxxa kellu bżonn juri lil kumitat ta' sorveljanza li investiment kbir fis-sistemi tejjeb il-prestazzjoni, mhux biss ikkonsenja l-ambitu kkuntrattat. Minflok ma rrapporta t-tlestija ta' story points jew milestones biss, il-programm ippreżenta sett konverġenti ta' sinjali: rata mnaqqsa ta' żbalji fl-ipproċessar, ħin medjan ta' pproċessar imnaqqas, u rata miżjuda ta' tlestija b'suċċess ta' self-service, kollha marbuta mal-komponenti speċifiċi tas-sistema kkonsenjati. Il-preżentazzjoni b'ħafna sinjali u marbuta mar-riżultati ssodisfat l-iskrutinju tal-kumitat b'mod li rapport sempliċi ta' "kkonsenjat skont l-iskeda" minn programm preċedenti ma rnexxilux jagħmel is-sena qabel.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-kejl tal-prestazzjoni permezz ta' sinjali konverġenti u marbuta mar-riżultati, aktar milli numru wieħed b'preċiżjoni falza, huwa deċiżjonijiet aħjar tar-riżorsi: organizzazzjoni li tista' tara liema timijiet ix-xogħol tagħhom ġenwinament iċaqlaq ir-riżultati tista' tinvesti aktar fejn jimporta u tinvestiga fejn le, aktar milli tippremja liema tim jiġri li jidher l-aktar okkupat. L-eżempju tal-bejgħ bl-imnut hawn fuq huwa tipiku: klassifikazzjoni qarrieqa ta' numru wieħed kienet qed tidderieġi l-attenzjoni tal-investiment 'il bogħod minn fejn fil-fatt kienet tgħin.

L-ispiża totali tas-sjieda hija ogħla minn approċċ ta' metrika waħda, għax teħtieġ li tgħaqqad data minn sorsi multipli (konsenja, kwalità, riżultat) u li tirreżisti l-pressjoni organizzattiva biex terġa' tikkrolla l-istampa f'numru wieħed komparabbli. Dik l-ispiża tixraq li titħallas għax l-alternattiva, punteġġ wieħed b'preċiżjoni falza, tqarraq b'mod attiv id-deċiżjonijiet tar-riżorsi li d-data tal-prestazzjoni suppost tinforma.

## Anti-mudelli u nases

- **Tħawwad l-attività mal-prestazzjoni:** l-aktar żball komuni li din id-dimensjoni hija speċifikament iddisinjata biex tipprevjeni.
- **Attribuzzjoni tal-prestazzjoni individwali għal riżultati kollaborattivi u bejn it-timijiet:** normalment preċiżjoni falza li tiskoraġġixxi l-kollaborazzjoni.
- **Teskludi l-kwalità mid-definizzjoni tal-prestazzjoni:** tippremja xogħol li jiġi kkonsenjat iżda jkisser xi ħaġa oħra.
- **Ġġiegħel metrika tar-riżultat dirett fuq timijiet tal-pjattaforma jew tal-abilitazzjoni:** tkejjel il-ħaġa żbaljata għal xogħol li huwa intrinsikament indirett.
- **Tikkrolla sinjali multipli li jikkonverġu lura f'numru wieħed b'preċiżjoni falza taħt pressjoni organizzattiva:** titlef l-onestà li l-approċċ b'ħafna sinjali nbena biex jipprovdi.
- **Tuża data tal-prestazzjoni biex tikklassifika individwi b'mod kompetittiv:** tagħmel ħsara kemm lill-onestà tad-data kif ukoll lill-kollaborazzjoni tat-tim.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-prestazzjoni tiġi mħawda mal-attività jew mal-volum tal-output, imkejla b'numru wieħed mhux eżaminat.
- **Livell 2, Żvilupp (Develop):** Xi sinjali tal-kwalità jitqiesu maġenb l-output, iżda ma hemm l-ebda approċċ konsistenti b'ħafna sinjali u l-attribuzzjoni individwali għadha sseħħ b'mod informali.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-prestazzjoni titkejjel fil-livell tat-tim bl-użu ta' sinjali multipli li jikkonverġu, inkluża l-kwalità, b'mod konsistenti fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** In-nuqqas ta' qbil bejn sinjali konverġenti jiġi investigat b'mod attiv; it-timijiet tal-pjattaforma u tal-abilitazzjoni għandhom miżuri ta' prestazzjoni indiretti b'mod xieraq adattati għax-xogħol attwali tagħhom.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Id-data tal-prestazzjoni tinforma direttament id-deċiżjonijiet tar-riżorsi u tal-investiment, u l-organizzazzjoni tista' tindika deċiżjonijiet speċifiċi ta' allokazzjoni mill-ġdid li veduta b'ħafna sinjali ppermettiet u veduta ta' numru wieħed kienet titlef.

## Ideat għad-diskussjoni

1. Liema numru wieħed bħalissa nużaw bħala proxy tal-prestazzjoni li għandna nirtiraw favur sett konverġenti?
2. Qatt ikkreditajna riżultat lit-tim jew lill-persuna żbaljata għax l-attribuzzjoni ma kinitx ċara?
3. Bħalissa kif inkejlu l-prestazzjoni ta' tim tal-pjattaforma jew tal-abilitazzjoni?
4. Kif kien jidher jekk is-sinjali konverġenti tagħna ma jaqblux ma' xulxin il-kwart li jmiss?
5. Fejn klassifikazzjoni ta' story points jew għadd ta' konsenji qarrqet l-attenzjoni tal-investiment tagħna?

## Punti ewlenin

- Il-prestazzjoni tkejjel jekk ix-xogħol ipproduċiex **riżultat tajjeb**, mhux kemm kien hemm moviment; tħawwadhiex mal-attività (suġġett 3.4).
- Uża **sinjali multipli li jikkonverġu**, qatt numru wieħed tal-prestazzjoni, u kun suspettuż tal-preċiżjoni falza.
- Kejjel fil-**livell tat-tim jew tas-sistema**; l-attribuzzjoni tar-riżultati individwali normalment mhix affidabbli u tagħmel ħsara lill-kollaborazzjoni.
- **Il-kwalità hija parti mill-prestazzjoni**, mhux tħassib separat u skonnettjat.
- Agħti lit-timijiet tal-pjattaforma u tal-abilitazzjoni miżuri ta' prestazzjoni **indiretti b'mod xieraq** minflok ma ġġiegħel metrika tar-riżultat dirett mhux xierqa fuq xogħolhom.

## Referenzi u qari addizzjonali

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, u Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (kejl tal-prestazzjoni bbażat fuq ir-riżultati).
- *Team Topologies*, minn Matthew Skelton u Manuel Pais (strutturi tat-timijiet tal-pjattaforma u tal-abilitazzjoni u kif tkejjel il-kontribuzzjoni tagħhom).
- *Measuring and Managing Performance in Organizations*, minn Robert D. Austin (ir-riskji tal-metriki tal-prestazzjoni b'preċiżjoni falza).
