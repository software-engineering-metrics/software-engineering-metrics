# 3.1 Il-qafas SPACE

## Ħarsa ġenerali u motivazzjoni

[Il-qafas SPACE](https://queue.acm.org/detail.cfm?id=3454124), ippubblikat fl-2021 mir-riċerkaturi Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, u Jenna Butler, inbena biex iwieġeb problema speċifika: il-metriki ta' numru wieħed tal-[produttività](https://en.wikipedia.org/wiki/Productivity) tal-iżviluppaturi, linji ta' kodiċi, għadd ta' commits, story points, jiġu manipulati faċilment u rutinarjament iqarrqu. SPACE jipproponi li tkejjel fuq ħames dimensjonijiet minflok: **Satisfaction and well-being** (sodisfazzjon u benessri), **Performance** (prestazzjoni), **Activity** (attività), **Communication and collaboration** (komunikazzjoni u kollaborazzjoni), u **Efficiency and flow** (effiċjenza u fluss). L-ebda ittra waħda mhix maħsuba li toqgħod waħidha; il-kontribuzzjoni attwali tal-qafas hija d-dixxiplina li żżomm il-ħamsa kollha fil-vista flimkien, sabiex tim ma jistax jidher produttiv fuq assi wieħed waqt li bil-kwiet jagħmel ħsara lil ieħor.

Dan huwa importanti għax il-produttività tal-iżviluppatur mhijiex ħaġa waħda. Tim jista' jkun attiv ħafna (ħafna commits, ħafna pull requests) waqt li jaħdem ħażin (ix-xogħol ma jċaqlaqx ir-riżultati li huma importanti). Tim jista' jaħdem tajjeb fit-terminu qasir waqt li s-sodisfazzjon jikkrolla, indikatur ewlieni tal-attrit u l-kollass tal-kwalità li jidher xhur wara. L-għarfien ta' SPACE, li jibni direttament fuq is-suġġetti 1.2 u 1.3 ta' dan il-ktieb, huwa li kwalunkwe waħda minn dawn id-dimensjonijiet, segwita bħala mira waħidha, se tiġi manipulata għad-detriment tal-oħrajn, u l-qafas jeżisti speċifikament biex jagħmel dak il-kompromess viżibbli qabel ma jagħmel ħsara reali.

Għal timijiet kbar, SPACE jagħti lill-mexxejja vokabularju maqsum għal konversazzjoni li inkella tmur b'default lejn kwalunkwe dimensjoni hija l-aktar faċli biex titkejjel, kważi dejjem l-attività. L-organizzazzjonijiet tal-intrapriża li jqabblu l-produttività fuq ħafna timijiet jeħtieġu qafas li jirreżisti l-ġibda lejn li jgħoddu commits; l-organizzazzjonijiet tal-gvern li jiffaċċjaw pressjoni ta' reklutaġġ u żamma f'suq tax-xogħol kompetittiv jeħtieġu data tas-sodisfazzjon u tal-benessri b'serjetà daqs id-data tal-konsenja, għax li titlef inġinier b'esperjenza għall-burnout jiswa ferm aktar milli qatt salva l-output ta' kwalunkwe sprint wieħed.

## Prinċipji ewlenin

- **L-ebda dimensjoni waħda ta' SPACE mhi affidabbli waħidha.** Il-valur tal-qafas jiġi speċifikament mill-kejl ta' diversi flimkien.
- **Mill-inqas metrika waħda minn mill-inqas tliet dimensjonijiet, li tħallat sorsi suġġettivi u oġġettivi, hija l-minimu għal stampa bilanċjata.** Sett ta' metriki miġbud għal kollox minn dimensjoni waħda jew tip wieħed ta' data mhux verament juża SPACE.
- **L-attività hija d-dimensjoni l-aktar suxxettibbli għall-użu ħażin bħala proxy waħdieni.** Hija l-aktar faċli biex titkejjel u l-inqas rappreżentattiva tal-valur attwali waħidha.
- **Il-kejl fil-livell tat-tim u fil-livell individwali jeħtieġu trattament differenti.** SPACE ġie ddisinjat primarjament għal għarfien fil-livell tat-tim u tas-sistema, mhux għal scorecards individwali.
- **Il-ħames dimensjonijiet jinteraġixxu.** Bidla li ttejjeb waħda tista' tiddeterjora oħra, u l-qafas jeżisti biex jaqbad dak il-kompromess.

## Rakkomandazzjonijiet

### Ibni s-sett ta' metriki tiegħek minn mill-inqas tliet dimensjonijiet qabel ma tafdah

Tadottax SPACE billi tagħżel dimensjoni favorita waħda, normalment l-attività jew il-prestazzjoni, u ssejjaħha lesta. Agħżel deliberatament mill-inqas metrika waħda minn mill-inqas tlieta mill-ħames dimensjonijiet, billi tħallat strumentazzjoni oġġettiva (suġġett 1.5) ma' data suġġettiva tal-istħarriġ (suġġett 3.7), qabel ma tippreżenta kwalunkwe konklużjoni dwar il-produttività tat-tim. Din il-kompożizzjoni minima hija dak li jipprevjeni lil SPACE milli jerġa' jaqa' fil-problema tal-proxy waħdieni li ġie ddisinjat biex isolvi.

### Ittratta l-metriki tal-attività bħala kuntest, qatt bħala t-titlu

L-għadd ta' commits, il-linji ta' kodiċi, u l-għadd ta' pull requests huma data leġittima tad-dimensjoni tal-attività ta' SPACE, iżda qatt m'għandhomx ikunu l-metrika primarja jew waħdanija ppreżentata dwar il-produttività ta' tim. Uża d-data tal-attività biex tipprovdi kuntest għad-dimensjonijiet l-oħra, per eżempju billi tinnota li waqgħa fl-attività kkoinċidiet ma' żieda fis-sodisfazzjon għax it-tim finalment kellu lok biex iħallas id-dejn tekniku, aktar milli bħala verdett indipendenti. Is-suġġett 3.4 ikopri r-riskji speċifiċi ta' din id-dimensjoni fil-fond.

### Applika SPACE fil-livell tat-tim u tas-sistema, mhux fil-livell individwali

Kemm ir-riċerka oriġinali ta' SPACE kif ukoll l-adozzjoni sussegwenti tagħha mill-industrija jittrattaw il-qafas bħala lenti biex tifhem il-produttività tat-tim u tal-organizzazzjoni, mhux bħala scorecard tal-prestazzjoni individwali. L-applikazzjoni tad-dimensjonijiet SPACE biex tikklassifika individwi, speċjalment id-dimensjoni tal-attività, terġa' toħloq eżattament ir-riskju ta' manipulazzjoni li s-suġġett 1.2 iwissi dwaru u tapplika ħażin qafas li qatt ma ġie vvalidat għal dak l-użu.

### Oqgħod attent għall-kompromessi bejn id-dimensjonijiet, mhux biss il-moviment fi ħdan waħda

Il-qawwa dijanjostika reali tal-qafas tiġi mill-osservazzjoni ta' kif id-dimensjonijiet jiċċaqalqu relattivament għal xulxin. Metrika tal-prestazzjoni li titla' maġenb sodisfazzjon li jinżel hija sinjal ta' twissija li jixraq li jiġi investigat immedjatament, li potenzjalment jindika ritmu mhux sostenibbli. Metrika tal-attività li titla' maġenb prestazzjoni ċatta jew li tinżel tissuġġerixxi xogħol biex timtela l-ħin aktar milli progress ġenwin. Irrevedi l-ħames dimensjonijiet kollha flimkien fuq kadenza fissa speċifikament biex taqbad dawn il-mudelli bejn id-dimensjonijiet, mhux biss biex tiċċekkja kull numru waħdu.

### Ħallat il-kadenzi b'mod xieraq fost id-dimensjonijiet

Xi dimensjonijiet SPACE jinbidlu bil-mod u l-aħjar jitkejlu perjodikament (sodisfazzjon, tipikament ċikli ta' stħarriġ trimestrali); oħrajn jinbidlu malajr u jibbenefikaw minn traċċar aktar frekwenti u awtomatizzat (attività, effiċjenza u fluss, it-tnejn fil-biċċa l-kbira strumentabbli minn sistemi eżistenti). Qabbel il-kadenza tal-kejl tiegħek mar-rata naturali ta' bidla ta' kull dimensjoni minflok ma ġġiegħel kull metrika fuq l-istess skeda ta' rappurtar.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Sett ta' metriki ta' dimensjoni waħda (normalment attività) | Sempliċi, rħis, familjari | Faċilment immanipulat, jaqbeż l-ispiża umana ta' prattiki mhux sostenibbli |
| Adozzjoni sħiħa ta' SPACE b'ħames dimensjonijiet | Bilanċjata, tirreżisti l-manipulazzjoni ta' assi wieħed, taqbad il-kompromessi | Teħtieġ aktar investiment fl-istrumentazzjoni u l-istħarriġ |
| Applikazzjoni ta' SPACE fil-livell tat-tim | Taqbel mal-użu vvalidat tal-qafas, tipproteġi l-individwi minn applikazzjoni ħażina | Ma tistax twieġeb mistoqsijiet fil-livell individwali li l-mexxejja xi drabi jridu |
| Applikazzjoni ta' SPACE fil-livell individwali | Iħoss aktar direttament azzjonabbli għal xi maniġers | Tapplika ħażin il-qafas; riskju qawwi ta' manipulazzjoni u morali |

It-tensjoni ċentrali hija **kompletezza tal-kejl kontra spiża u kumplessità**. Implimentazzjoni sħiħa u bilanċjata ta' SPACE teħtieġ aktar strumentazzjoni, aktar sforz fid-disinn tal-istħarriġ, u aktar dixxiplina biex tirrevedi l-ħames dimensjonijiet kollha flimkien milli dashboard sempliċi tal-attività. Solvi t-tensjoni billi tibda b'sett ġenwinament minimu iżda bilanċjat, mill-inqas metrika waħda minn mill-inqas tliet dimensjonijiet, aktar milli jew taqbeż id-dixxiplina tal-qafas għal kollox jew tipprova verżjoni li tgħarrqek u strumentata għal kollox tal-ħames dimensjonijiet kollha fl-ewwel jum.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Is-sett kurrenti tal-metriki tal-produttività tagħna jiġbed minn mill-inqas tliet dimensjonijiet SPACE, jew huwa ddominat mid-data tal-attività biss?** Awditja d-dashboard tiegħek kontra l-ħames dimensjonijiet b'mod espliċitu; il-biċċa l-kbira tal-organizzazzjonijiet, evalwati onestament, huma ferm aktar tqal fl-attività milli jirrealizzaw.

2. **Qatt rajna dimensjoni SPACE waħda titjieb waqt li oħra bil-kwiet tiddeterjora, u indunajna f'dak iż-żmien?** Dan il-kompromess bejn id-dimensjonijiet huwa eżattament dak li l-qafas huwa mfassal biex jaqbad. Ħares lura fuq l-aħħar sena għal perjodu fejn il-metriki tal-konsenja tjiebu u staqsi x'wrew id-data tas-sodisfazzjon jew tal-benessri matul l-istess tieqa.

3. **Id-data SPACE qatt tintuża, anke b'mod informali, biex tevalwa jew tqabbel individwi aktar milli timijiet?** Dan japplika ħażin il-qafas u jistieden il-manipulazzjoni. Kun onest dwar kif dawn il-metriki jiġu diskussi attwalment fil-prattika, mhux biss kif il-politika tiddikjara li għandhom jintużaw.

4. **Kif konna nindunaw jekk tim tejjeb il-metriki tal-prestazzjoni tiegħu bl-ispiża ta' ritmu mhux sostenibbli?** Mingħajr data tas-sodisfazzjon u tal-benessri riveduta maġenb id-data tal-prestazzjoni, dan it-tip ta' kompromess huwa inviżibbli sakemm joħroġ fil-wiċċ bħala attrit jew kollass tal-kwalità xhur wara.

5. **X'inhi l-kadenza tal-kejl tagħna għal kull waħda mill-ħames dimensjonijiet, u taqbel ma' kemm malajr kull dimensjoni tinbidel attwalment?** Stħarriġ trimestrali tas-sodisfazzjon imqabbel ma' data tal-attività f'ħin reali huwa nuqqas ta' qbil raġonevoli fil-kadenza; l-istess kadenza applikata għall-ħamsa mingħajr ħsieb mhux.

6. **Kieku maniġer ġdid tal-inġinerija ngħaqad għada u ħares biss lejn id-dashboard tagħna, kien jikseb stampa bilanċjata tal-produttività tat-tim, jew waħda mgħawġa?** Dan huwa test prattiku ta' jekk is-sett ta' metriki tiegħek kisibx attwalment il-bilanċ ta' SPACE, jew jekk sempliċement jagħmel ġest lejn il-qafas waqt li jibqa' ddominat mill-attività fil-prattika.

## Perspettiva skont is-settur

**Startup.** Implimentazzjoni sħiħa b'ħames dimensjonijiet normalment hija żejda għal ftit inġiniera li jitkellmu ta' kuljum u jistgħu jħossu s-sodisfazzjon u s-saħħa tal-kollaborazzjoni direttament. Id-drawwa waħda li jixraq li tiġi adottata kmieni hija li tirreżisti l-ġibda lejn metriki tal-attività biss hekk kif it-tim jibda jikber lil hinn mid-daqs fejn l-għarfien informali jkopri kollox.

**Negozju żgħir.** Mingħajr funzjoni dedikata ta' analitika tan-nies, żommha sempliċi: qabbel kwalunkwe data tal-konsenja li diġà għandek (suġġett 2.10) ma' checkin qasir, informali, u regolari dwar is-sodisfazzjon, anke stħarriġ pulse sempliċi b'mistoqsija waħda. Dak it-tqabbil minimu diġà jaqbad id-dixxiplina ċentrali tal-qafas ferm aħjar minn dashboard tal-attività biss.

**Intrapriża.** Hawn fejn il-qafas sħiħ jiggwadanja l-kumplessità tiegħu. Standardizza sett bilanċjat ta' metriki SPACE fuq it-timijiet sabiex il-mexxejja jkunu jistgħu jqabblu l-produttività b'mod ġust aktar milli jmorru b'default lejn kwalunkwe tim għandu l-aktar graff tal-commits impressjonanti, u investi fl-infrastruttura tal-istħarriġ li s-suġġett 3.7 ikopri biex tagħmel id-data tas-sodisfazzjon u tal-kollaborazzjoni affidabbli daqs l-istrumentazzjoni oġġettiva.

**Gvern.** Il-pressjoni tar-reklutaġġ u taż-żamma, speċjalment fejn il-pagi tas-settur pubbliku mhux dejjem jistgħu jikkompetu ma' offerti tas-settur privat, tagħmel id-data tas-sodisfazzjon u tal-benessri tħassib ġenwinament strateġiku, mhux żieda artab. Ittratta SPACE b'serjetà daqs il-metriki tal-konsenja fl-ippjanar tal-forza tax-xogħol u fil-ġustifikazzjoni tal-baġit, peress li l-ispiża li titlef inġinier b'esperjenza għall-burnout titkejjel f'xhur ta' għarfien istituzzjonali li sostitut ma jistax jipprovdi immedjatament.

## Eżempji

**Intrapriża.** Il-mexxejja tal-inġinerija ta' kumpanija tas-softwer kienu ilhom isegwu l-għadd ta' commits u l-story points imlestija bħala s-sinjal primarju tagħhom tal-produttività għal snin. Wara li adottaw sett aktar sħiħ ta' metriki SPACE, inklużi stħarriġ trimestrali tas-sodisfazzjon u analiżi tan-netwerk tal-kollaborazzjoni (suġġett 3.5), il-mexxejja skoprew li t-tim bl-ogħla numri tal-attività kellu wkoll l-aktar punteġġi baxxi tas-sodisfazzjon u l-ogħla rata ta' attrit volontarju matul is-sena ta' wara. In-numri tal-attività waħedhom kienu qarrqu attivament; l-istampa aktar sħiħa wasslet għal tnaqqis deliberat fit-tagħbija konkorrenti ta' dak it-tim (il-prinċipju WIP tas-suġġett 2.5 applikat fil-livell uman) u rkupru li jitkejjel kemm fis-sodisfazzjon kif ukoll, eventwalment, fil-prestazzjoni sostenibbli.

**Gvern.** Aġenzija nazzjonali tas-servizzi diġitali, li kienet tikkompeti għat-talent tal-inġinerija kontra salarji tas-settur privat li ma setgħetx tlaħħaq magħhom, adottat sett bilanċjat ta' metriki SPACE speċifikament biex tagħmel il-każ għal investimenti ta' żamma mhux monetarji: għodod aħjar, ħin protett ta' konċentrazzjoni, u tnaqqis tal-frizzjoni tal-proċess. Id-data tal-istħarriġ tas-sodisfazzjon magħquda mal-metriki tal-effiċjenza u l-fluss (suġġett 3.6) uriet li l-frekwenza tal-interruzzjonijiet, mhux il-kumpens, kienet l-aktar predittur b'saħħtu tal-intenzjoni li titlaq fid-data tal-intervisti tal-ħruġ. L-investiment sussegwenti tal-aġenzija f'politika ta' ħin protett ta' konċentrazzjoni, iġġustifikat direttament minn din id-data SPACE, ikkorrelata ma' titjib li jitkejjel fiż-żamma matul it-tmintax-il xahar ta' wara.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq l-adozzjoni sħiħa ta' SPACE huwa attrit evitat u kollass tal-kwalità mmexxi mill-burnout evitat, it-tnejn ferm aktar għaljin mill-ispiża tal-istrumentazzjoni tal-qafas. Sett ta' metriki tal-attività biss jista' jidher eċċellenti għal sena jew tnejn sakemm l-ispiża umana tilħaq kollox f'daqqa, f'liema punt l-ispiża li tissostitwixxi l-għarfien espert mitluf u terġa' tibni s-saħħa tat-tim tgħaddi bil-kbir kwalunkwe żieda ta' produttività li s-sett dejjaq ta' metriki qatt deher li juri.

L-ispiża totali tas-sjieda tinkludi l-infrastruttura tal-istħarriġ (suġġett 3.7) u d-dixxiplina li tirrevedi l-ħames dimensjonijiet kollha flimkien minflok ma tmur b'default lejn kwalunkwe hija l-aktar faċli. Dik l-ispiża ġenwinament tixraq li titħallas: l-eżempju tal-intrapriża hawn fuq juri mudell reali u skoperibbli, attività għolja li taħbi riskju għoli ta' attrit, li sett aktar dejjaq ta' metriki qatt ma kien iġib fil-wiċċ sakemm il-ħsara kienet diġà saret.

## Anti-mudelli u nases

- **Tadotta SPACE fl-isem biss waqt li tibqa' ddominat mill-attività fil-prattika:** l-aktar mod komuni ta' falliment, u jfeġġ l-iskop kollu tal-qafas.
- **Tapplika d-dimensjonijiet SPACE għal scorecards individwali:** tapplika ħażin qafas ivvalidat għal għarfien fil-livell tat-tim u tas-sistema.
- **Tirrevedi d-dimensjonijiet waħedhom aktar milli toqgħod attent għal kompromessi bejn id-dimensjonijiet:** taqbeż il-mudell li SPACE huwa speċifikament iddisinjat biex jaqbad.
- **Ġġiegħel kull dimensjoni fuq l-istess kadenza tal-kejl:** tonfoq sforz fuq dimensjonijiet li jinbidlu bil-mod u tkejjel ftit wisq dawk li jinbidlu malajr.
- **Tittratta punteġġ wieħed tal-istħarriġ tas-sodisfazzjon bħala biżżejjed mingħajr data oġġettiva:** titlef il-bilanċ bejn sorsi suġġettivi u oġġettivi li l-qafas jitlob.
- **Tinjora tendenza li tmur għall-agħar f'dimensjoni waħda għax oħra tidher tajba:** eżattament il-falliment li d-dixxiplina bejn id-dimensjonijiet tal-qafas teżisti biex tipprevjeni.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-produttività titkejjel permezz ta' metriki tal-attività biss, bl-ebda data tas-sodisfazzjon, tal-kollaborazzjoni, jew tal-effiċjenza miġbura.
- **Livell 2, Żvilupp (Develop):** Xi dimensjonijiet addizzjonali jitkejlu b'mod informali, iżda ma hemm l-ebda reviżjoni konsistenti bejn id-dimensjonijiet u l-ebda standard ta' kompożizzjoni minima.
- **Livell 3, Standardizzazzjoni (Standardize):** Sett bilanċjat ta' metriki li jiġbed minn mill-inqas tliet dimensjonijiet SPACE jiġi applikat b'mod konsistenti fil-livell tat-tim fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** Il-ħames dimensjonijiet kollha jiġu riveduti flimkien fuq kadenza regolari, il-kompromessi bejn id-dimensjonijiet jiġu investigati b'mod attiv, u l-qafas jinforma deċiżjonijiet reali ta' persunal u proċess.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Id-data SPACE tifforma direttament l-ippjanar tal-forza tax-xogħol u l-investiment fiż-żamma, u l-organizzazzjoni tista' tindika interventi speċifiċi, infurmati minn mudelli bejn id-dimensjonijiet, li tejbu b'mod li jitkejjel kemm il-konsenja kif ukoll il-benessri tal-iżviluppaturi flimkien.

## Ideat għad-diskussjoni

1. Liema dimensjoni SPACE hija l-inqas imkejla fis-sett kurrenti tagħna ta' metriki?
2. Qatt rajna l-attività ta' tim titla' waqt li s-sodisfazzjon bil-kwiet naqas?
3. Kif konna naqbdu tim li qed jiskambja s-sostenibbiltà fit-tul għall-output fit-terminu qasir illum?
4. Xi data qrib SPACE bħalissa tintuża biex tevalwa individwi aktar milli timijiet?
5. Kif kien jidher b'mod konkret dashboard tal-produttività ġenwinament bilanċjat għalina?

## Punti ewlenin

- SPACE jiġbor ħames dimensjonijiet, **Satisfaction and well-being, Performance, Activity, Communication and collaboration, u Efficiency and flow**, u l-ebda waħda waħedha mhi affidabbli.
- Ibni sett ta' metriki minn **mill-inqas tliet dimensjonijiet**, li tħallat sorsi ta' data oġġettivi u suġġettivi.
- Ittratta **l-metriki tal-attività bħala kuntest**, qatt bħala s-sinjal titlu tal-produttività (suġġett 3.4).
- Applika SPACE fil-**livell tat-tim u tas-sistema**, mhux bħala scorecard individwali.
- Irrevedi d-dimensjonijiet flimkien, billi toqgħod attent għal **kompromessi bejn id-dimensjonijiet**, mhux biss moviment fi ħdan waħda.

## Referenzi u qari addizzjonali

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, u Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021): id-dokument oriġinali tal-qafas SPACE.
- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (il-pedament tar-riċerka maqsum mal-metriki DORA).
- *Peopleware: Productive Projects and Teams*, minn Tom DeMarco u Timothy Lister (il-każ klassiku biex tittratta l-produttività tal-iżviluppatur bħala mistoqsija umana, mhux purament mekkanika).
- *Drive: The Surprising Truth About What Motivates Us*, minn Daniel H. Pink (riċerka dwar il-motivazzjoni relevanti għall-kejl tas-sodisfazzjon u tal-benessri).
