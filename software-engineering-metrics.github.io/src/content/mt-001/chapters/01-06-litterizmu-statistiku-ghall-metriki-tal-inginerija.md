# 1.6 Litteriżmu statistiku għall-metriki tal-inġinerija

## Ħarsa ġenerali u motivazzjoni

Ma teħtieġx lawrja fl-istatistika biex tmexxi programm tal-metriki tajjeb, iżda teħtieġ li tevita numru żgħir ta' żbalji speċifiċi u komuni li jagħmlu metriki b'governanza tajba u strumentazzjoni tajba attivament qarrieqa. Tim jista' jagħmel kollox sew, jisma deċiżjoni ċara, jevita l-liġi ta' Goodhart, jagħti piż lejn ir-riżultati, jirregola s-sjieda, jistrumenta b'mod affidabbli, u xorta jasal għal konklużjoni ħażina għax qara medja fejn kien jeħtieġ persentili, ħaseb li l-istorbju kien trend, jew waqa' għal koinċidenza liebsa bħala kawża. Dan is-suġġett huwa l-ġudizzju statistiku minimu li dan il-ktieb jassumi li l-qarrej ta' kull suġġett sussegwenti diġà għandu.

Il-problema ewlenija hija li l-metriki tal-inġinerija normalment huma storbjużi, mgħawġa, u ta' kampjun żgħir skont l-istandards tal-istatistika formali. L-għadd ġimgħi ta' deploys ta' tim wieħed mhuwiex kurva tal-qanpiena lixxa; huwa ftit punti ta' data b'outliers kbar okkażjonali (rilaxx kbir, serje ta' rollbacks immexxija mill-inċidenti). Li tapplika intwizzjonijiet naïf mibnija għal settijiet tad-data kbar u mġibin tajjeb għal dan it-tip ta' data jipproduċi konklużjonijiet fiduċjużi u ħżiena b'mod regolari. Li titgħallem tinduna meta numru huwa storbjuż wisq biex jiġi fdat, meta medja qed tigdeb lilek, u meta żewġ affarijiet li jiċċaqalqu flimkien ma jgħidu xejn dwar il-kawżalità mhuwiex rigoru fakultattiv, huwa dak li jifred programm tal-metriki li jgħallem organizzazzjoni xi ħaġa vera minn wieħed li jgħallimha xi ħaġa li tidher plawżibbli u falza.

Fl-iskala tal-intrapriża u tal-gvern, l-iżbalji statistiċi jiżdiedu għax konklużjoni qarrieqa, ladarba aċċettata mill-mexxejja, tiġi mmexxija fuq ħafna timijiet qabel ma jaħseb xi ħadd biex jerġa' jeżamina l-analiżi sottostanti. Tqabbil statistikament naïf bejn żewġ diviżjonijiet, jew bejn qabel u wara riorganizzazzjoni maġġuri, jista' jifforma deċiżjonijiet ta' riżorsi għal snin abbażi ta' xejn aktar minn storbju jew konfużjoni li ħadd ma kkontrolla. Dan is-suġġett jeżisti biex dak il-falliment ikun inqas probabbli.

## Prinċipji ewlenin

- **Medjan jew persentili normalment jgħidlek aktar minn medja.** Id-data tal-inġinerija rutinarjament hija mgħawġa minn outliers li l-medji jassorbu u l-persentili le.
- **Kampjuni żgħar jipproduċu numri storbjużi.** Persentaġġ ikkalkulat minn ftit avvenimenti jiċċaqlaq bil-qawwa għal raġunijiet li m'għandhom x'jaqsmu xejn ma' bidla reali.
- **Ir-rigressjoni lejn il-medja tqarraq bin-nies kontinwament.** Qari straordinarjament tajjeb jew ħażin ġeneralment jiġi segwit minn wieħed aktar normali, kemm jekk hemm intervent kif ukoll jekk le.
- **Il-korrelazzjoni mhix kawżalità, u l-varjabbli konfużanti jinsabu kullimkien.** Żewġ metriki li jiċċaqalqu flimkien jistgħu jaqsmu tielet kawża moħbija minflok li waħda tmexxi lill-oħra.
- **[Tabella ta' kontroll](https://en.wikipedia.org/wiki/Control_chart) tirbaħ tqabbil wieħed qabel-u-wara.** Li tara l-firxa normali ta' varjazzjoni huwa dak li jippermettilek tgħid id-differenza bejn bidla reali u storbju.

## Rakkomandazzjonijiet

### Ibda b'medjani u persentili għal data mgħawġa

Il-metriki tal-inġinerija bbażati fuq il-ħin, lead time, ħin ta' rkupru mill-inċidenti, latenza tar-rispons, kważi dejjem huma mgħawġa lejn il-lemin: il-valuri l-aktar jiġbru baxxi, b'denb twil ta' outliers kbar okkażjonali. Medja miġbuda minn dak id-denb tista' tpinġi stampa li l-ebda każ tipiku ma jixbah. Irrapporta l-**medjan** (il-valur tan-nofs, fejn nofs l-osservazzjonijiet huma 'l fuq u nofshom 'l isfel) flimkien mal-**persentili 90** jew **95** (il-valur li taħtu jaqgħu 90% jew 95% tal-osservazzjonijiet), li flimkien juru kemm il-każ tipiku kif ukoll id-denb tal-agħar xenarju li tim tassew jesperjenza. Is-suġġett tal-KPI tal-ktieb ħu `software-engineering-guide`, u kull suġġett tal-metriki tal-konsenja fil-Parti 2 ta' dan il-ktieb, jassumu din id-drawwa matul il-ktieb kollu.

### Kun af meta kampjun huwa żgħir wisq biex jiġi fdat

Rata ta' falliment tal-bidliet ikkalkulata minn tliet deploys f'ġimgħa bil-mod mhix sinjal sinifikanti; falliment wieħed iċaqlaq il-persentaġġ minn 0% għal 33% bil-lejl għal raġunijiet li jistgħu ma jkollhom x'jaqsmu xejn mar-riskju sottostanti. Qabel ma tirreaġixxi għal metrika bbażata fuq persentaġġ, iċċekkja l-għadd sottostanti. Bħala regola prattika, ittratta rata kkalkulata minn inqas minn madwar għoxrin sa tletin avveniment sottostanti bħala storbjuża u li teħtieġ tieqa ta' osservazzjoni itwal qabel ma tasal għal konklużjoni, u għid dan b'mod espliċitu fuq id-dashboard minflok ma tippreżenta persentaġġ volatili ta' kampjun żgħir bl-istess fiduċja bħal wieħed stabbli ta' kampjun kbir.

### Oqgħod attent għar-rigressjoni lejn il-medja qabel ma tagħti kreditu lil intervent

Jekk l-agħar ġimgħa ta' tim fl-inċidenti tiġi segwita mill-attenzjoni tal-mexxejja u titjib sussegwenti, huwa tentanti li tagħti kreditu lill-intervent. Ta' spiss, xi ftit minn dak it-titjib kien iseħħ xorta waħda, għax qari straordinarjament estrem ġeneralment jiġi segwit minn wieħed aktar tipiku purament bħala artefatt statistiku, fenomenu msejjaħ **rigressjoni lejn il-medja**. Ipproteġi kontra dan billi tqabbel ma' linja bażi storika itwal minflok il-punt wieħed estrem tad-data li ġibed l-attenzjoni, u billi tkun xierqa fl-umiltà dwar kemm minn kwalunkwe titjib osservat tattribwixxi għal azzjoni speċifika.

### Fittex varjabbli konfużanti qabel ma tgħid li metrika kkawżat riżultat

Meta żewġ metriki jiċċaqalqu flimkien, frekwenza tad-deployment titla' flimkien ma' sodisfazzjon tal-klijenti, reżisti r-rifless li tgħid li waħda kkawżat l-oħra qabel ma tikkunsidra **varjabbli konfużanti**: fattur tielet moħbi li jmexxi t-tnejn. Tnedija ta' feature ġdida tista' b'mod indipendenti tgħolli kemm il-frekwenza tad-deployment (aktar tiswijiet ta' segwitu) kif ukoll is-sodisfazzjon (il-feature nnifisha), mingħajr l-ebda rabta kawżali bejn iż-żewġ metriki xejn. Qabel ma tippreżenta korrelazzjoni bħala evidenza ta' kawżalità, staqsi b'mod attiv x'inbidel ieħor fl-istess ħin li seta' jispjega ż-żewġ movimenti.

### Uża tabella ta' kontroll, mhux snapshot wieħed qabel-u-wara

**Tabella ta' kontroll** tirrappreżenta metrika maż-żmien bil-firxa normali tagħha ta' varjazzjoni murija b'mod espliċitu, tipikament bħala faxex madwar medja ċentrali. Dan jippermettilek tiddistingwi bidla ġenwina, punt tad-data jew serje sostnuta barra l-firxa normali, mill-istorbju ordinarju li tqabbil wieħed qabel-u-wara ma jistax jiddistingwi. Qabel ma tiddikjara "in-numru tjieb wara l-bidla," ippjotta biżżejjed data storika biex tara kif tidher il-varjazzjoni normali, u ċċekkja jekk il-qari ta' wara l-bidla jaqax tassew barra minnha.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Medji | Sempliċi, familjari, faċli biex jiġu kkalkulati | Midfugħin mill-outliers fuq data tal-inġinerija mgħawġa |
| Medjani u persentili | Robusti kontra l-outliers, juru l-każ tipiku u d-denb flimkien | Ftit inqas familjari għal udjenzi mhux tekniċi |
| Tqabbil wieħed qabel-u-wara | Mgħaġġel, intuwittiv, faċli biex jiġi ppreżentat | Vulnerabbli għar-rigressjoni lejn il-medja u għall-istorbju |
| Tabelli ta' kontroll u linji bażi itwal | Jiddistingwu bidliet reali mill-istorbju b'mod affidabbli | Jeħtieġu aktar data storika u aktar spjegazzjoni lil udjenza mhux teknika |

It-tensjoni ċentrali hija **sempliċità kontra rigoru**. Il-medji u t-tqabbil wieħed qabel-u-wara huma aktar faċli biex jiġu kkalkulati u spjegati, li huwa eżattament għaliex jiddominaw ir-rappurtar każwali, iżda huma wkoll iż-żewġ tekniki l-aktar probabbli li jipproduċu konklużjoni fiduċjuża u ħażina fuq it-tip ta' data storbjuża u mgħawġa li l-metriki ta' dan il-ktieb jiġġeneraw. Solvi t-tensjoni billi tuża bħala default it-tekniki aktar rigoruż, medjani, persentili, u tabelli ta' kontroll, għal kull deċiżjoni b'konsegwenza reali, u tirriżerva t-tekniki aktar sempliċi għal ħarsiet esploratorji b'interessi baxxi fejn qari żbaljat jiswa ftit.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Liema mit-tiles tad-dashboard tagħna jirrapportaw medja fejn medjan jew persentili kien jgħid storja aktar vera?** Il-metriki tal-inġinerija bbażati fuq il-ħin kważi dejjem huma mgħawġa, u medja fuq data mgħawġa tista' tidher tajba waqt li l-każ tipiku, jew id-denb tal-agħar xenarju, jgħid storja kompletament differenti. Awditja t-tiles tiegħek bbażati fuq il-ħin speċifikament għal din is-sostituzzjoni.

2. **Kemm huwa żgħir il-kampjun sottostanti wara l-metriki tagħna bbażati fuq persentaġġ, u nittrattaw metrika minn għaxar avvenimenti bl-istess fiduċja bħal waħda minn elf?** Rata volatili ta' kampjun żgħir ippreżentata mingħajr l-għadd sottostanti tistieden reazzjoni esaġerata għall-istorbju. Iċċekkja t-tiles tar-rata tal-falliment tal-bidliet tiegħek u simili bbażati fuq persentaġġ għal din il-lakuna.

3. **Qatt tajna kreditu lil intervent għal titjib li r-rigressjoni lejn il-medja kienet tipproduċi xorta waħda?** Din hija waħda mill-iżbalji statistiċi l-aktar faċli biex issir u waħda mill-aktar diffiċli biex tinnotaha wara l-fatt, għax l-intervent u t-titjib tassew seħħew f'dak l-ordni. Ħares lura lejn storja reċenti ta' "irranġajniha" u staqsi onestament jekk it-tqabbil tal-linja bażi kienx twil biżżejjed biex jeskludi dan.

4. **Fejn assumejna li metrika kkawżat oħra mingħajr ma ċċekkjajna għal varjabbli konfużanti?** Żewġ affarijiet li jiċċaqalqu flimkien huwa komuni; li waħda tikkawża l-oħra hija pretensjoni aktar b'saħħitha li teħtieġ aktar evidenza. Agħżel korrelazzjoni li t-tim tiegħek bħalissa jemmen fiha u pprova semmi konfużjoni plawżibbli li tispjegaha mingħajr l-ebda rabta kawżali xejn.

5. **Għandna biżżejjed data storika biex inkunu nafu kif tidher il-varjazzjoni normali għall-aktar metriki importanti tagħna, jew qed inqabblu punti uniċi?** Mingħajr sens tal-firxa normali, kwalunkwe qari wieħed jidher allarmanti jew jaqta' qalb skont l-burdata minflok l-evidenza. Iddiskuti jekk il-metrika l-aktar osservata tiegħek qatt ġietx ippjottjata bħala tabella ta' kontroll minflok numru wieħed.

6. **Kif bħalissa nikkomunikaw l-inċertezza lill-partijiet interessati mhux tekniċi, u d-dashboard tagħna jimplikax aktar preċiżjoni milli d-data tappoġġja tassew?** Tabella mingħajr indikazzjoni ta' varjazzjoni normali jew ta' daqs tal-kampjun tista' tagħmel tim ta' mexxejja jirreaġixxi żżejjed għall-istorbju jew, daqshekk spiss, jirrifjuta sinjal reali bħala storbju. Iddiskuti kif ir-rappurtar tiegħek jista' jikkomunika dan onestament mingħajr ma jsir illeġibbli.

## Perspettiva skont is-settur

**Startup.** It-timijiet żgħar jiġġeneraw kampjuni żgħar kważi kullimkien, li jfisser li l-kawtela tal-kampjun żgħir f'dan is-suġġett hija importanti kontinwament. Reżisti li tislet konklużjonijiet b'saħħithom minn ġimgħa ħażina waħda jew minn waħda kbira waħda; b'ftit punti ta' data biss, it-tweġiba onesta għal "dan huwa trend" ta' spiss hija "għadna ma nafux."

**Negozju żgħir.** Id-dashboards built-in minn għodod mill-ixkaffa ta' spiss jużaw bħala default medji u tqabbil ta' perjodu wieħed għax dawk huma l-aktar sempliċi biex jiġu kkalkulati u murija. Fejn l-għodda tippermetti, aqleb għal medjani għal metriki bbażati fuq il-ħin, u kun xettiku ta' kwalunkwe titlu "up 40% this month" ikkalkulat minn għadd sottostanti żgħir.

**Intrapriża.** L-iżbalji statistiċi f'din l-iskala jidħlu fid-deċiżjonijiet ta' riżorsi u riorganizzazzjoni li jaffettwaw mijiet ta' nies. Investi f'analisti jew prattikanti tad-data inkorporati li jistgħu jibnu tabelli ta' kontroll xierqa u jiċċekkjaw għal konfużjonijiet qabel ma tqabbil bejn unitajiet tan-negozju jew qabel-u-wara bidla maġġuri jiġi ppreżentat lill-mexxejja bħala fatt stabbilit.

**Gvern.** Tqabbil statistikament naïf li jitma' rapport pubbliku jew ġustifikazzjoni baġitarja jista' jkollu konsegwenzi reali sproporzjonati u jistieden eżattament it-tip ta' skrutinju li jesponi analiżi traskurata pubblikament. Applika t-tekniki aktar rigoruż, tabelli ta' kontroll, daqsijiet tal-kampjun dokumentati, kontrolli ta' konfużjonijiet, bħala prattika permanenti għal kwalunkwe ħaġa ppubblikata esternament, mhux biss bħala sforz okkażjonali fl-aħjar.

## Eżempji

**Intrapriża.** Tim tal-mexxejja ta' kumpanija tas-softwer iċċelebra titjib ta' 25% fir-rata tal-falliment tal-bidliet fix-xahar wara t-tnedija ta' politika ġdida ta' reviżjoni tal-kodiċi, u kreditaw il-politika direttament. Ħarsa eqreb sabet li x-xahar "qabel" kien wieħed straordinarjament ħażin, imħarrek minn migrazzjoni ħażina ta' tim wieħed, u d-daqs tal-kampjun sottostanti f'kull wieħed miż-żewġ xhur kien inqas minn tletin deploy fuq il-kumpanija kollha. Tabella ta' kontroll li użat tnax-il xahar ta' storja wriet li l-qari l-ġdid kien tajjeb fi ħdan il-varjazzjoni normali, mhux bidla ġenwina f'pass, u l-effett attwali tal-politika, għalkemm reali, kien ħafna iżgħar minn dak li kien jissuġġerixxi n-numru tat-titlu.

**Gvern.** Aġenzija tat-trasport pubbliku rrapportat titjib kbir sena wara sena fil-puntwalità għal sistema ġdida diġitizzata ta' skedar, billi qabblet kwart wieħed "qabel" ma' kwart wieħed "wara." Reviżjoni indipendenti sabet li l-kwart "qabel" kien ikkoinċida ma' għeluq ta' kostruzzjoni mhux relatat li kien naqqas il-prestazzjoni fin-netwerk kollu, u linja bażi itwal urriet li l-puntwalità kienet diġà qed tirkupra qabel ma bdiet is-sistema l-ġdida. Ir-rapport rivedut tal-aġenzija uża tabella ta' kontroll sħiħa ta' ħafna snin u attribwixxa titjib aktar modest, iżda aktar difendibbli, lis-sistema l-ġdida speċifikament.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-litteriżmu statistiku huwa tbagħbis evitat: organizzazzjoni li tattribwixxi tajjeb titjib, jew tagħraf sew l-istorbju bħala storbju, tonfoq l-investiment li jmiss fejn tassew se jgħin minflok ma timxi wara effett fantażma. L-eżempju tal-intrapriża hawn fuq huwa tipiku: kumpanija li emmnet li l-politika ta' reviżjoni biss ħarġet titjib ta' 25% setgħet tinvesti inqas f'kontributuri reali oħra, jew tesaġera l-valur tal-politika b'mod li jqarraq deċiżjonijiet futuri.

L-ispiża totali tar-rigoru statistiku hija l-aktar bidla fid-drawwa aktar milli għodod ġodda: li tagħżel medjan minflok medja, li tiċċekkja daqs tal-kampjun qabel ma tirreaġixxi, li tippjotta linja bażi itwal qabel ma tiddikjara r-rebħa. Dawn id-drawwiet jiswew ftit biex jiġu adottati u jipprevjenu l-ispiża ferm akbar u aktar diffiċli biex tinqabad ta' deċiżjonijiet meħuda fuq konklużjonijiet fiduċjużi u ħżiena.

## Anti-mudelli u nases

- **Tirrapporta medja fuq data mgħawġa bbażata fuq il-ħin:** taħbi l-każ tipiku u d-denb wara numru wieħed qarrieqi.
- **Tirreaġixxi għal persentaġġ mingħajr daqs tal-kampjun viżibbli:** tittratta storbju minn ftit avvenimenti bħallikieku kien trend stabbli u sinifikanti.
- **Tagħti kreditu lil intervent mingħajr ma teskludi r-rigressjoni lejn il-medja:** żball komuni, faċli biex isir, diffiċli biex jinnota.
- **Tippretendi kawżalità mill-korrelazzjoni mingħajr ma tikkunsidra konfużjonijiet:** tesaġera dak li d-data tappoġġja tassew.
- **Tqabbel snapshot wieħed qabel-u-wara minflok ma tippjotta linja bażi itwal:** ma tistax tiddistingwi bidla reali minn varjazzjoni ordinarja.
- **Timplika aktar preċiżjoni milli d-data tappoġġja fir-rappurtar għall-mexxejja:** tistieden reazzjoni esaġerata għall-istorbju jew rifjut ta' sinjal reali.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-metriki jiġu rrappurtati bħala medji mhux ipproċessati u snapshots uniċi qabel-u-wara mingħajr attenzjoni għad-daqs tal-kampjun, għall-għawġ, jew għall-varjazzjoni tal-linja bażi.
- **Livell 2, Żvilupp (Develop):** Xi analisti japplikaw medjani jew persentili b'mod informali, iżda ma hemm l-ebda prattika organizzattiva konsistenti u l-konfużjonijiet rarament jiġu ċċekkjati.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-medjani u l-persentili huma d-default għal metriki mgħawġa bbażati fuq il-ħin; id-daqsijiet tal-kampjun jintwerew flimkien mal-metriki bbażati fuq persentaġġ fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** Tabelli ta' kontroll b'linji bażi storiċi huma prattika standard għal kwalunkwe pretensjoni ta' bidla ġenwina; il-varjabbli konfużanti jiġu kkunsidrati b'mod attiv qabel ma jsiru pretensjonijiet kawżali fir-rappurtar.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Ir-rigoru statistiku huwa mibni fl-għodda nnifisha, id-dashboards jirrenderjaw persentili u faxex ta' kontroll b'default, u l-organizzazzjoni tista' turi li deċiżjoni speċifika tal-passat ġiet ikkoreġuta għax qari statistikament naïf inqabad qabel ma ffurma l-istrateġija.

## Ideat għad-diskussjoni

1. Liema mit-titli attwali tad-dashboard tagħna jidhru differenti kieku nissostitwixxu medja b'medjan?
2. Qatt biddilna deċiżjoni għax persentaġġ irriżulta bbażat fuq kampjun ħafna iżgħar milli assumejna?
3. X'inhi storja reċenti ta' "ttejbet din il-metrika" li għandna neżaminaw mill-ġdid għal rigressjoni lejn il-medja?
4. Fejn jistgħu żewġ metriki tagħna jkunu korrelati permezz ta' kawża tielet moħbija minflok li waħda tmexxi lill-oħra?
5. It-tabelli l-aktar importanti tagħna juru firxa normali ta' varjazzjoni, jew biss linja waħda ta' trend?

## Punti ewlenin

- Ippreferi **medjani u persentili** fuq medji għal metriki tal-inġinerija mgħawġa u bbażati fuq il-ħin.
- Ittratta **persentaġġ minn kampjun żgħir** bħala storbjuż, u għid dan b'mod espliċitu minflok ma tirreaġixxi għalih bħala trend stabbli.
- Oqgħod attent għar-**rigressjoni lejn il-medja** qabel ma tagħti kreditu lil intervent għal titjib li ġie wara qari straordinarjament ħażin.
- **Il-korrelazzjoni mhix kawżalità**; fittex b'mod attiv varjabbli konfużanti qabel ma tagħmel pretensjoni kawżali.
- Uża **tabella ta' kontroll b'linja bażi storika reali**, mhux snapshot wieħed qabel-u-wara, biex tiddistingwi bidla ġenwina minn storbju ordinarju.

## Referenzi u qari addizzjonali

- *The Signal and the Noise*, minn Nate Silver (kif tiddistingwi sinjal reali minn storbju f'data imperfetta).
- *How to Measure Anything*, minn Douglas W. Hubbard (raġunament statistiku għall-kejl organizzattiv).
- *Understanding Variation: The Key to Managing Chaos*, minn Donald J. Wheeler (tabelli ta' kontroll u d-distinzjoni bejn varjazzjoni ta' kawża komuni u ta' kawża speċjali).
- *Thinking, Fast and Slow*, minn Daniel Kahneman (preġudizzji konjittivi inkluża r-rigressjoni lejn il-medja u l-illużjoni tan-narrattiva kawżali).
- *The Visual Display of Quantitative Information*, minn Edward R. Tufte (preżentazzjoni onesta u ta' integrità għolja ta' data kwantitattiva).
