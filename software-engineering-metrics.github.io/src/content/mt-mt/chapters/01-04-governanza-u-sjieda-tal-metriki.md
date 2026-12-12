# 1.4 Governanza u sjieda tal-metriki

## Ħarsa ġenerali u motivazzjoni

Metrika mingħajr sid hija argument permanenti li jistenna biex iseħħ. Żewġ timijiet jikkalkulaw "utenti attivi" b'mod differenti u jqattgħu laqgħa jirrikonċiljaw in-numri minflok jiġġestixxu t-trend; tile tad-dashboard li ħadd ma jżomm bil-kwiet jibqa' skadut għal xhur qabel ma jinduna xi ħadd; metrika mibnija oriġinarjament għad-dijanjożi ta' tim waħda tiġi adottata minn tim ieħor għal skop li d-definizzjoni oriġinali tagħha qatt ma kienet iddisinjata biex tappoġġja. L-ebda minn dan mhu problema ta' kejl fis-sens statistiku. Hija problema ta' governanza, u tista' tissolva bl-istess dixxiplina li l-organizzazzjonijiet diġà japplikaw għall-kodiċi: sjieda espliċita, [sors ta' verità](https://en.wikipedia.org/wiki/Single_source_of_truth) dokumentat, u proċess ta' reviżjoni.

Il-governanza mhix burokrazija għall-għan tagħha nnifisha. Hija dak li jagħmel programm ta' metriki jissopravvivi l-kuntatt mal-iskala organizzattiva. Tim wieħed jista' jżomm id-definizzjonijiet tal-metriki tiegħu f'moħħ xi ħadd u jikkoreġi t-tiżżerżiq permezz ta' konversazzjoni ta' kuljum. Organizzazzjoni b'għexieren ta' timijiet, kull wieħed jipproduċi u jikkunsma metriki, ma tistax. Mingħajr governanza, id-definizzjonijiet jiżżerżqu bil-kwiet, il-metriki jimmultiplikaw mingħajr ma ħadd iqatta', u sa meta l-mexxejja jinduna li żewġ rapporti ma jaqblux, l-ispiża li jiġu rrikonċiljati tkun diġà tħallset ħafna drabi f'laqgħat mormija u fiduċja erożjonata.

Għal organizzazzjonijiet tal-intrapriża u tal-gvern, il-governanza ġġorr piż addizzjonali għaliex il-metriki dejjem aktar jitmgħu deċiżjonijiet b'konsegwenzi reali, allokazzjoni tal-baġit, rappurtar pubbliku tal-prestazzjoni, kuntratti ma' fornituri, li jgħixu aktar minn kwalunkwe persuna waħda li bniet id-dashboard oriġinali. Karta tal-metriki li tgħix wara t-turnover tal-persunal, li kwalunkwe membru ġdid tat-tim jista' jaqra u jifhem, hija dak li jżomm in-numri ta' organizzazzjoni jfissru l-istess ħaġa ħames snin minn issa kif jagħmlu llum.

## Prinċipji ewlenin

- **Kull metrika għandha sid wieħed eżatt.** Sjieda maqsuma hija l-ebda sjieda; meta kulħadd jippossjedi definizzjoni, ħadd ma jżommha.
- **Metrika għandha sors ta' verità wieħed.** Żewġ sistemi li jikkalkulaw l-istess metrika b'mod differenti huma falliment ta' governanza li jistenna biex jitfaċċa.
- **Il-governanza hija miktuba, mhux għarfien tribali.** Karta tal-metriki li tgħix biss f'memorja ta' xi ħadd ma tgħix wara tluq tiegħu.
- **Ir-rtirar huwa importanti daqs l-adozzjoni.** Programm tal-metriki b'saħħtu jqatta' bl-istess deliberazzjoni li jikber biha.
- **Il-governanza tiskala mal-konsegwenza, mhux mal-għadd ta' metriki.** Metrika li titma' rapport pubbliku teħtieġ governanza itqal minn waħda li tim waħda juża biex jiddibaggja l-isprint tiegħu stess.

## Rakkomandazzjonijiet

### Ikteb karta tal-metriki għal kull sett ta' metriki li jaqsam konfini ta' tim

**Karta tal-metriki** hija dokument qasir u ħaj li jiddikjara l-iskop ta' sett ta' metriki, in-non-għanijiet espliċiti tiegħu (id-distinzjoni dijanjostika-kontra-evalwattiva tas-suġġett 1.1 tappartjeni hawn), is-sid u s-sors ta' verità ta' kull metrika, u ritmu ta' reviżjoni. Żommha f'paġna waħda. Il-fajl [metrics-charter-example.md](../examples/metrics-charter-example.md) fir-repożitorju kumpanjun ta' dan il-ktieb juri l-forma. Karta daqshekk qasira tinqara; karta li tinfirex f'dokument ta' politika ma tinqarax.

### Assenja sid b'isem lil kull metrika, mhux tim

"It-tim tal-pjattaforma jippossjedi din il-metrika" ixerred ir-responsabbiltà sakemm ħadd ma jżommha tassew. Semmi persuna jew rwol speċifiku u responsabbli. Dak is-sid huwa responsabbli biex id-definizzjoni tal-metrika tibqa' eżatta, l-istrumentazzjoni tagħha tibqa' b'saħħitha, u biex iwieġeb il-mistoqsija "għaliex dan in-numru jidher ħażin" meta tiġi inevitabbilment. Is-sjieda tista' u għandha tirrota hekk kif in-nies ibiddlu r-rwoli, iżda l-karta dejjem għandha tisma sid kurrenti, qatt ma tħalli l-qasam vojt.

### Stabbilixxi sors ta' verità wieħed għal kull metrika u pprojbixxi l-kalkolu parallel

Meta żewġ sistemi jikkalkulaw l-istess metrika nominalment imsemmija b'mod differenti, per eżempju "utenti attivi" ta' tim wieħed li jgħodd id-dħul u dak ta' ieħor li jgħodd sejħiet ta' API, id-diżaqbil li jirriżulta jiswa ħafna aktar fi laqgħat ta' rikonċiljazzjoni milli kien jiswa li tiġi miftehma verità waħda minn qabel. Semmi s-sistema awtorevoli għal kull metrika fil-karta, u ttratta kull kalkolu ieħor tal-istess metrika jew bħala bug li jrid jissewwa jew bħala metrika b'isem differenti li trid tiġi rinominata.

### Ibni reviżjoni ta' rtirar fir-ritmu tal-governanza

Programm tal-metriki li dejjem iżid metriki jakkumula espansjoni tad-dashboard li ħadd ma jista' jaġixxi fuqha (suġġett 1.1). F'kull reviżjoni ta' governanza, flimkien mal-proposta ta' metriki ġodda, staqsi liema metriki eżistenti ma infurmawx deċiżjoni fl-aħħar żewġ ċikli u huma kandidati għall-irtirar. Ir-rtirar mhuwiex falliment; huwa l-istess dixxiplina li bażi tal-kodiċi b'saħħitha tapplika għal kodiċi mejjet.

### Skala r-rigoru tal-governanza għall-konsegwenza, mhux għall-volum

Mhux kull metrika teħtieġ l-istess proċess. Metrika li tim waħda jivvinta biex jiddibaggja l-isprint tiegħu stess teħtieġ kważi l-ebda governanza lil hinn mit-tim li jaf x'tfisser. Metrika li titma' scorecard eżekuttiv, rapport pubbliku tal-prestazzjoni, jew kumpens ta' individwu teħtieġ definizzjoni dokumentata, sid b'isem, traċċa ta' awditjar, u approvazzjoni qabel ma tmur ħajja. Qabbel il-piż tal-proċess tiegħek mal-konsegwenza li l-metrika tkun ħażina, mhux ma' kemm jeżistu metriki.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| L-ebda governanza formali | Mgħaġġel, spiża ġenerali baxxa għal timijiet żgħar | Id-definizzjonijiet jiżżerżqu; is-sjieda tixtered; id-dashboards jinfirxu mingħajr kontroll |
| Karta ħafifa għal kull sett ta' metriki | Rħisa, tinqara, tiskala mal-organizzazzjoni | Teħtieġ dixxiplina biex tinżamm aġġornata; tista' tinqabeż taħt pressjoni tal-iskadenzi |
| Bord ċentrali tqil tal-governanza tal-metriki | Konsistenza qawwija, traċċa ta' awditjar qawwija | Bil-mod biex japprova metriki ġodda; jista' jsir konġestjoni li t-timijiet jevitaw |
| Governanza skalata għall-konsegwenza | Tqabbel l-isforz mar-riskju attwali | Teħtieġ ġudizzju biex tikklassifika l-konsegwenza kif suppost; tista' tiġi manipulata billi jiġu sottovalutati l-interessi |

It-tensjoni ċentrali hija **konsistenza kontra veloċità**. Governanza ċentrali tqila tipproduċi metriki affidabbli u konsistenti iżda tbaxxi lil tim eżattament meta jrid jistrumenta xi ħaġa malajr biex iwieġeb mistoqsija urġenti. Solvi t-tensjoni billi tiskala l-piż tal-governanza għall-konsegwenza: ħalli lit-timijiet jistrumentaw liberament għall-użu dijanjostiku tagħhom stess, u ħtieġ id-dixxiplina sħiħa tal-karta, tas-sjieda, u tal-approvazzjoni biss ladarba metrika taqsam konfini ta' tim jew titma' użu evalwattiv jew pubbliku.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Kull metrika li taqsam konfini ta' tim għandha sid b'isem, u dak is-sid kien jagħraf lilu nnifsu bħala responsabbli jekk jiġi mistoqsi llum?** "It-tim tal-pjattaforma jippossjedha" mhix tweġiba; persuna jew rwol speċifiku hija. Awditja l-metriki bejn it-timijiet tiegħek u ċċekkja jekk is-sid imsemmi, jekk hemm wieħed xejn, tassew jaf li għandu dik ir-responsabbiltà.

2. **Fejn bħalissa nikkalkulaw l-istess metrika nominalment imsemmija b'żewġ modi differenti, u kemm ħin qattajna nirrikonċiljaw id-diżaqbil?** Din hija waħda mill-aktar falliment ta' governanza għaljin u komuni f'organizzazzjonijiet kbar, u hija kompletament prevenibbli b'sors ta' verità waħdieni dokumentat. Ġib eżempju reali jekk għandek wieħed u segwi l-ispiża tiegħu.

3. **Meta rtirajna metrika l-aħħar darba, u x'xprunat dik id-deċiżjoni?** Organizzazzjoni li tista' tiddeskrivi biss kif iżżid metriki, qatt kif tneħħihom, qed takkumula dejn tad-dashboard. Jekk ma tiftakarx rtirar, dik l-assenza hija nnifisha t-tweġiba għal din il-mistoqsija.

4. **Il-proċess tal-governanza tagħna huwa proporzjonali għall-konsegwenza, jew kull metrika tgħaddi mill-istess piż ta' reviżjoni irrispettivament mill-interessi?** Governanza tqila żżejjed fuq metrika ta' tim b'interessi baxxi tbaxxi x-xogħol mingħajr benefiċċju ta' sigurtà; governanza ħafifa żżejjed fuq metrika li titma' rapport pubbliku jew deċiżjoni ta' kumpens hija riskju reali. Immappja l-metriki attwali tiegħek skont il-konsegwenza u ċċekkja l-piż tal-proċess kontriha onestament.

5. **X'jiġri mis-sjieda ta' metrika meta l-persuna li bnietha tibdel ir-rwol jew titlaq?** Karta tal-metriki li teżisti biss f'ras persuna waħda tisparixxi magħha. Ittestja dan billi tagħżel metrika u tistaqsi jekk impjegat ġdid jistax, mid-dokumentazzjoni miktuba biss, jifhem id-definizzjoni, is-sors ta' verità, u l-iskop tagħha.

6. **Kif nkunu nafu jekk id-definizzjoni ta' metrika nbidlitx bil-kwiet?** Bidla fil-mod kif jiġi kkalkulat numru, mingħajr bidla f'ismu jew nota fl-istorja tiegħu, hija kważi inviżibbli sakemm xi ħadd iqabbel data qadima u ġdida u jsib diskontinwità li ma jistax jispjega. Iddiskuti jekk il-metriki tiegħek iġorrux xi forma ta' reġistru tal-bidliet illum.

## Perspettiva skont is-settur

**Startup.** Governanza formali normalment hija żejda għal tim ta' ħames persuni fejn kulħadd diġà jaf x'jfisser kull numru. Id-dixxiplina waħda li taqbel li tadotta kmieni xorta waħda hija li tisma sid wieħed għal kull metrika bil-miktub, għax tiswa kważi xejn u tipprevjeni konfużjoni hekk kif l-ewwel ftit impjegati jingħaqdu u jibdew jistaqsu x'jfisser numru.

**Negozju żgħir.** Governanza hawn l-aktar tfisser li tagħżel, u żżomm ma', għodda waħda bħala s-sors ta' verità għal kull metrika minflok ma tħalli l-ispreadsheets u d-dashboard built-in ta' pjattaforma jiddivergu bil-kwiet. Ikteb il-karta bħala dokument maqsum wieħed, anke informali, sabiex impjegat ġdid isib x'jfisser numru mingħajr ma jistaqsi madwar.

**Intrapriża.** Hawn fejn il-governanza taqla' l-ħobż tagħha. Standardizza d-definizzjonijiet fl-unitajiet tan-negozju, ħtieġ karta għal kull ħaġa li titma' scorecard eżekuttiv, u ibni reviżjoni ta' rtirar f'ritmu rikorrenti ta' governanza, għax l-espansjoni tad-dashboard f'din l-iskala ssir għalja malajr, kemm fl-ispiża tal-manutenzjoni kif ukoll fit-telf ta' kredibbiltà meta żewġ diviżjonijiet jirrapportaw numri kontradittorji għall-istess ħaġa.

**Gvern.** Il-governanza hawn ta' spiss għandha dimensjoni legali jew ta' awditjar: il-miżuri tal-prestazzjoni ppubblikati jistgħu jkollhom bżonn jissodisfaw rekwiżiti statutorji ta' rappurtar, u bidla fid-definizzjoni tista' ġġorr konsegwenzi politiċi reali. Iddokumenta l-metodoloġija pubblikament, iffriża d-definizzjonijiet matul il-perjodi ta' rappurtar sakemm bidla ma tkunx stess ġustifikata pubblikament, u ttratta awditu indipendenti tad-definizzjoni tal-metrika, mhux biss il-valur kurrenti tagħha, bħala prattika permanenti ta' governanza.

## Eżempji

**Intrapriża.** Kumpanija multinazzjonali tas-softwer skopriet, matul integrazzjoni wara akkwist, li ż-żewġ unitajiet tan-negozju l-akbar tagħha kienu jiddefinixxu "frekwenza tad-deployment" b'mod differenti: waħda kienet tgħodd kull push lejn ambjent ta' staging, l-oħra kienet tgħodd biss ir-rilaxxi tal-produzzjoni. Il-mexxejja kienu qed iqabblu l-prestazzjoni tal-konsenja taż-żewġ unitajiet għal aktar minn sena bl-użu ta' numri li fil-fatt ma kinux komparabbli. Is-soluzzjoni kienet bord tal-governanza tal-metriki fuq livell tal-kumpanija li ppubblika glossarju wieħed ta' definizzjonijiet tal-metriki (rifless fis-suġġett 9.2 ta' dan il-ktieb), ħtieġ li kull tim jiċċertifika l-konformità, u rtirat id-definizzjonijiet lokali ambigwi fi żmien kwart wieħed.

**Gvern.** Uffiċċju nazzjonali tal-istatistika responsabbli mill-pubblikazzjoni ta' dashboard tal-prestazzjoni tas-servizzi diġitali sab li bidla fil-mod kif tiġi kkalkulata "solvuta fi ħdan l-SLA", magħmula bil-kwiet minn tim tal-inġinerija li kien qed jirranġa dak li ra bħala bug, kienet biddlet figura ewlenija ta' konformità b'diversi punti perċentwali mingħajr l-ebda dokumentazzjoni pubblika tal-bidla. L-uffiċċju stabbilixxa proċess formali ta' kontroll tal-bidliet għal kull definizzjoni ta' metrika li titma' rapport pubbliku: il-bidliet proposti jeħtieġu raġunament dokumentat, tqabbil qabel-u-wara ppubblikat flimkien mal-bidla, u approvazzjoni minn uffiċjal responsabbli b'isem, u għalqu l-lakuna li kienet ħalliet il-bidla preċedenti tgħaddi mingħajr ma tiġi nnutata.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-governanza huwa spiża ta' rikonċiljazzjoni evitata. Kull siegħa mqatta' f'laqgħa fejn żewġ timijiet jargumentaw dwar ta' min hu n-numru sewwa hija siegħa li governanza dixxiplinata, sors ta' verità wieħed, sid b'isem, kienet tipprevjeni kompletament. Fl-iskala tal-intrapriża, din l-ispiża tiżdied fuq għexieren ta' timijiet u tista' tikkonsma sehem verament sinifikanti mill-attenzjoni tal-mexxejja fuq problema li karta ta' paġna waħda għal kull sett ta' metriki kienet tevita.

L-ispiża totali tas-sjieda ta' prattika ħafifa ta' governanza, karta, sid b'isem, reviżjoni perjodika, hija modesta u l-aktar bil-quddiem. L-alternattiva, li tiskopri sena fi ħdan inizjattiva maġġuri li n-numri li l-mexxejja kienu qed jafdaw qatt ma kienu komparabbli tassew, tiswa drammatikament aktar, kemm f'analiżi mormija kif ukoll fid-dannu tal-kredibbiltà li tikkoreġi r-rekord pubbliku jew intern wara l-fatt.

## Anti-mudelli u nases

- **Sjieda tat-tim minflok sjieda ta' persuna b'isem:** ixerred ir-responsabbiltà sakemm ħadd ma jżomm id-definizzjoni tassew.
- **Kalkolu parallel tal-istess metrika nominali:** jiggarantixxi diżaqbil eventwali u rikonċiljazzjoni għalja.
- **Karta li teżisti biss f'moħħ xi ħadd:** tisparixxi malli dik il-persuna tibdel ir-rwol.
- **Programm tal-metriki li dejjem iżid, qatt jirtira:** jipproduċi espansjoni tad-dashboard li ħadd ma jista' jaġixxi fuqha.
- **Piż uniformi ta' governanza irrispettivament mill-konsegwenza:** ibaxxi x-xogħol b'interessi baxxi waqt li jipproteġi inqas il-metriki pubbliċi jew marbuta mal-kumpens b'interessi għoljin.
- **Bidliet kwieti fid-definizzjoni:** tifsira ta' metrika tinbidel mingħajr reġistru tal-bidliet, u t-tqabbil storiku bil-kwiet isir invalidu.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-metriki m'għandhomx sidien formali; id-definizzjonijiet jgħixu fil-memorja individwali u jiżżerżqu bil-kwiet fost it-timijiet.
- **Livell 2, Żvilupp (Develop):** Xi timijiet jiktbu dokumentazzjoni informali għall-metriki tagħhom stess, iżda ma hemm l-ebda format ta' karta maqsum jew konsistenza bejn it-timijiet.
- **Livell 3, Standardizzazzjoni (Standardize):** Kull metrika li taqsam konfini ta' tim għandha karta dokumentata, sid b'isem, u sors ta' verità wieħed miftiehem, infurzat fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** Ritmu rikorrenti ta' governanza janalizza l-metriki għal relevanza kontinwa, jirtira dawk li ma jibqgħux jaqilgħu l-ħobż tagħhom, u jsegwi l-bidliet fid-definizzjoni b'storja viżibbli.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Il-governanza hija proporzjonali għall-konsegwenza, awtomatizzata fejn possibbli (katalgu tal-metriki li jimmarka metriki mhux dokumentati jew mingħajr sid), u l-organizzazzjoni tista' turi, fuq talba, il-provenjenza sħiħa ta' kwalunkwe numru ppubblikat.

## Ideat għad-diskussjoni

1. Impjegat ġdid jista' jsib, mid-dokumentazzjoni biss, x'jfissru tassew it-tliet metriki l-aktar importanti tagħna?
2. Liema mill-metriki tagħna bħalissa jiġu kkalkulati b'mod differenti minn żewġ sistemi differenti?
3. Meta rtirajna metrika l-aħħar darba, u kif iddeċidejna li nagħmlu dan?
4. Il-proċess tal-governanza tagħna huwa itqal fejn il-konsegwenza hija l-ogħla, jew huwa uniformi?
5. Min jippossjedi, b'isem, l-aktar metrika konsegwenzjali ta' wiċċ pubbliku tal-organizzazzjoni tagħna?

## Punti ewlenin

- Kull metrika teħtieġ **sid wieħed b'isem**, mhux tim, u **sors ta' verità wieħed**, mhux kalkolu parallel.
- Ikteb **karta tal-metriki** qasira u ħajja għal kull sett ta' metriki li jaqsam konfini ta' tim, li tiddikjara skop, non-għanijiet, sjieda, u ritmu ta' reviżjoni.
- **Ir-rtirar** huwa dixxiplina ta' governanza importanti daqs l-adozzjoni; qatta' deliberatament.
- Skala r-rigoru tal-governanza għall-**konsegwenza**, mhux għall-għadd ta' metriki: proċess itqal għal metriki pubbliċi, evalwattivi, jew marbuta mal-kumpens.
- Definizzjoni ta' metrika tista' tiżżerżaq bil-kwiet; segwi l-bidliet b'storja viżibbli sabiex il-fiduċja f'numru tgħix wara t-turnover tal-persunal.

## Referenzi u qari addizzjonali

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data Governance Program*, minn John Ladley (strutturi ta' governanza applikabbli għal programmi tal-metriki).
- *Measuring and Managing Performance in Organizations*, minn Robert D. Austin (disfunzjoni organizzattiva madwar is-sjieda u l-użu tal-metriki).
- *Key Performance Indicators*, minn David Parmenter (sjieda tal-metriki, dixxiplina tad-definizzjoni, u ritmu ta' reviżjoni).
- Gwida tal-U.S. Government Accountability Office (GAO) dwar il-kejl tal-prestazzjoni u l-GPRA Modernization Act: governanza u kontroll tal-bidliet tal-metriki tas-settur pubbliku.
