# 2.6 Cycle time u l-komponenti tiegħu

## Ħarsa ġenerali u motivazzjoni

**Cycle time** huwa t-tqassim intern tal-ħin tal-fluss ta' bidla (suġġett 2.4) fl-istadji tal-inġinerija kostitwenti tagħha: ħin tal-kodifikazzjoni, ħin tar-reviżjoni, ħin tat-testjar, u ħin tad-deploy, xi drabi maqsum aktar f'ħin tat-tqabbil (kemm tistenna bidla qabel ma jibda xi ħadd jaħdem fuqha) u ħin attiv (kemm tieħu ladarba xi ħadd jibda). Fejn il-ħin tal-fluss jagħtik numru wieħed għal kemm tieħu bidla minn tarf sa tarf matul il-fluss ta' valur kollu, il-[cycle time](https://en.wikipedia.org/wiki/Cycle_time) jgħidlek fejn dak il-ħin jmur attwalment ladarba jilħaq l-inġinerija, li hija t-tabaq dijanjostiku li s-suġġett 2.4 wiegħed li jinsab taħt in-numru tas-sommarju tiegħu stess.

Din id-distinzjoni hija importanti għax "il-lead time huwa twil wisq" mhuwiex azzjonabbli waħdu. Tim li l-lead time tiegħu huwa dominat mill-ħin tal-kodifikazzjoni jeħtieġ intervent differenti minn tim li l-lead time tiegħu huwa dominat minn kju ta' reviżjoni ta' tlett ijiem, li jeħtieġ intervent differenti mill-ġdid minn tim li qed jitlef il-biċċa l-kbira tal-ħin tiegħu lil suite ta' testijiet flaky u bil-mod. Mingħajr dekompożizzjoni tal-cycle time, it-timijiet għandhom it-tendenza li jbassru l-konġestjoni, u t-tbassir huwa żbaljat spiss biżżejjed li t-tiswija tal-istadju żbaljat tonfoq sforz reali waqt li l-limitazzjoni attwali tibqa' mhux imminuta.

Għal timijiet kbar, id-dekompożizzjoni tal-cycle time hija dak li jibdel reġressjoni tal-lead time fl-organizzazzjoni kollha minn misteru għal problema speċifika u indirizzabbli. Meta għexieren ta' timijiet jaqsmu infrastruttura komuni, konġestjoni maqsuma tar-reviżjoni jew pipeline CI maqsuma bil-mod jistgħu jkunu qed jiġbdu l-lead time ta' kull tim 'l isfel b'mod identiku, u biss tqabbil tal-cycle time bejn it-timijiet jiżvela dik il-kawża għerq maqsuma, aktar milli kull tim jibbaża b'mod indipendenti fuq spjegazzjoni lokali tiegħu stess.

## Prinċipji ewlenin

- **Il-cycle time jispjega l-lead time; ma jissostitwihx.** Irrapporta ż-żewġ flimkien, bil-cycle time bħala d-dijanjostiku u l-lead time bħala s-sommarju.
- **Il-ħin tal-istennija ġeneralment jiddomina l-ħin attiv.** L-aktar dewmien fil-konsenja tas-softwer jiġi minn xogħol idle fi kju, mhux minn sforz attiv (is-suġġett 2.5 ikopri dan direttament permezz tal-effiċjenza tal-fluss).
- **Iddekompoża skont l-istadju qabel ma tipproponi tiswija.** Tiswija mmirata lejn l-istadju żbaljat tonfoq sforz u tista' tiddemoralizza tim mitlub "jaħdem aktar malajr" meta l-konġestjoni vera kienet x'imkien ieħor.
- **Konġestjoni maqsuma fuq ħafna timijiet hija opportunità ta' investiment tal-pjattaforma,** mhux biss serje ta' problemi individwali tat-timijiet.
- **Id-data tal-cycle time hija esposta għall-istess riskji ta' manipulazzjoni bħall-ħin tal-fluss** (suġġett 2.4): oqgħod attent għal konfini tal-istadji li bil-kwiet jiċċaqalqu biex iħarsu n-numru.

## Rakkomandazzjonijiet

### Strumenta kull konfini ta' stadju b'mod espliċitu

Qassam il-vjaġġ ta' bidla f'stadji msemmija b'konfini ċari u li jistgħu jiġu strumentati: kodifikazzjoni (l-ewwel commit sal-ftuħ tal-pull request), tqabbil (pull request miftuħ sal-ewwel reviżjoni), reviżjoni (l-ewwel reviżjoni sal-approvazzjoni), u deploy (approvazzjoni sal-produzzjoni). Aqbad it-timestamps għal kull tranżizzjoni awtomatikament mill-avvenimenti tal-kontroll tal-verżjonijiet u CI/CD, mhux minn traċċar tal-istadji awtorapportat, billi tapplika l-istess prinċipju ta' strumentazzjoni-fuq-awtorapport mis-suġġett 1.5.

### Aqsam il-ħin tal-istennija mill-ħin attiv fi ħdan kull stadju

Fi ħdan ir-reviżjoni, per eżempju, iddistingwi l-ħin li pull request joqgħod mhux imminuta jistenna li reviżur jibda (ħin tal-istennija) mill-ħin li konversazzjoni attiva ta' reviżjoni tieħu ladarba tibda (ħin attiv). Din id-distinzjoni normalment tiżvela li l-ispiża dominanti hija l-kjuwijiet, mhux l-isforz, li jindika tiswija differenti ħafna (aktar kapaċità ta' reviżuri, notifika aħjar, pull requests iżgħar biex jiġu riveduti) minn tiswija mmirata biex tagħmel il-konversazzjonijiet tar-reviżjoni nfushom aktar mgħaġġla.

### Fittex konġestjoni maqsuma qabel ma tiddijanjostika tim b'tim

Meta timijiet multipli juru l-istess stadju bħala d-dewmien dominanti tagħhom, pipeline CI maqsuma bil-mod, grupp ta' reviżuri maqsum sovratagħbi, rilaxx maqsum li jsir rarament, dik il-kawża maqsuma hija opportunità ta' investiment fil-livell tal-pjattaforma, mhux serje ta' problemi lokali mhux relatati. Aggrega d-data tal-cycle time fost it-timijiet speċifikament biex tfittex dan il-mudell qabel ma tassumi li l-konġestjoni ta' kull tim hija unika għal dak it-tim.

### Uża l-cycle time biex tistabbilixxi miri ta' titjib realistiċi u speċifiċi għall-istadju

Minflok mira waħda ta' "naqqas il-lead time b'20%," li ma tagħti l-ebda gwida lit-tim dwar fejn jiffoka, uża d-dekompożizzjoni tal-cycle time biex tistabbilixxi mira speċifika għall-istadju: "naqqas il-ħin medjan tal-istennija tar-reviżjoni minn jumejn għal erba' sigħat." Għan speċifiku mmirat lejn stadju huwa kemm aktar faċli għal tim biex jaġixxi fuqu kif ukoll aktar faċli biex jiġi vverifikat li fil-fatt inkiseb permezz ta' bidla reali fil-proċess aktar milli bidla mhux relatata x'imkien ieħor.

### Oqgħod attent għall-manipulazzjoni tal-konfini tal-istadji

Eżattament kif il-punti tal-bidu u tat-tmiem tal-ħin tal-fluss jistgħu jiżżerqu (suġġett 2.4), il-konfini individwali tal-istadji tal-cycle time jistgħu jiċċaqalqu b'modi li jħarsu n-numru ta' stadju speċifiku mingħajr titjib reali, per eżempju, billi timmarka reviżjoni "bdiet" fil-mument li reviżur jiġi assenjat aktar milli meta fil-fatt jibda jaqra l-bidla. Awditja perjodikament l-istrumentazzjoni tal-konfini tal-istadji kontra d-definizzjoni dokumentata tagħha.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Cycle time b'granularità baxxa (żewġ stadji jew tlieta) | Sempliċi biex jiġi strumentat u spjegat | Jista' ma jindikax il-konġestjoni attwali b'mod preċiż biżżejjed biex taġixxi fuqha |
| Cycle time b'granularità għolja (ħafna stadji, qsim ta' stennija vs. attiv) | Dijanjożi preċiża, miri azzjonabbli speċifiċi għall-istadju | Aktar sforz ta' strumentazzjoni; aktar numri biex jinżammu u jiġu spjegati |
| Reviżjoni tal-cycle time tim b'tim | Imfassla għall-workflow attwali ta' kull tim | Tista' taqbeż konġestjoni maqsuma bejn it-timijiet moħbija wara numri lokali simili |
| Reviżjoni aggregata tal-cycle time bejn it-timijiet | Tiżvela konġestjonijiet maqsuma fil-livell tal-pjattaforma | Teħtieġ definizzjonijiet standardizzati tal-istadji fost it-timijiet biex tkun sinifikanti |

It-tensjoni ċentrali hija **preċiżjoni dijanjostika kontra spiża tal-istrumentazzjoni**. Traċċar aktar fin tal-cycle time jagħti dijanjożi aktar azzjonabbli iżda jiswa aktar biex jinbena u jinżamm, u jżid aktar numri li tim irid jifhem u jafda. Solvi t-tensjoni billi tibda mhux fin (kodifikazzjoni, reviżjoni, deploy) u żżid qsim aktar fini, ħin ta' stennija kontra ħin attiv fi ħdan stadju speċifiku, biss ladarba dak l-istadju jiġi kkonfermat bħala konġestjoni ġenwina u rikorrenti li tixraq l-investiment żejjed ta' strumentazzjoni.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Kieku l-lead time rrigressa llum, konna nistgħu ngħidu fi żmien siegħa liema stadju speċifiku kien responsabbli, bl-użu ta' data aktar milli tbassir?** Dan huwa t-test ewlieni jekk l-istrumentazzjoni tal-cycle time tiegħek qed isservi l-iskop dijanjostiku tagħha fil-fatt. Jekk it-tweġiba onesta hija le, dik il-lakuna tixraq li tingħalaq qabel ma ssir ir-reġressjoni li jmiss.

2. **Fi ħdan l-istadju ta' konġestjoni dominanti tagħna, kemm mid-dewmien huwa ħin tal-istennija kontra ħin attiv?** Il-biċċa l-kbira tat-timijiet jassumu li l-isforz attiv huwa l-limitazzjoni qabel ma jiċċekkjaw, meta l-kjuwijiet normalment huma l-ispiża akbar. Iġbed il-qasma attwali għall-istadju l-aktar bil-mod tiegħek u ara jekk l-assunzjoni tgħodd.

3. **Timijiet multipli jaqsmu l-istess stadju ta' konġestjoni dominanti, li jissuġġerixxi tiswija fil-livell tal-pjattaforma aktar milli fil-livell tat-tim?** Aggrega d-data tal-cycle time tiegħek fost it-timijiet u fittex dan il-mudell b'mod espliċitu qabel ma tassumi li l-bil-mod ta' kull tim huwa kkawżat lokalment.

4. **Stabbilixxejna miri ta' titjib speċifiċi għall-istadju, jew biss mira waħda ġenerali tal-lead time mingħajr gwida dwar fejn niffokaw?** Mira vaga tħalli tim jbassar fejn jinvesti sforz; waħda speċifika għall-istadju le. Iċċekkja l-għanijiet attwali tiegħek kontra din id-distinzjoni.

5. **Xi konfini ta' stadju tal-cycle time fl-istrumentazzjoni tagħna żerżaq mid-definizzjoni dokumentata tiegħu maż-żmien?** Il-konfini tal-istadji huma esposti għall-istess tiżżerżiq definizzjonali bħall-ħin tal-fluss innifsu (suġġett 2.4). Awditja kampjun ta' avvenimenti reċenti ta' tranżizzjoni tal-istadji kontra d-definizzjoni miktuba.

6. **Kif kultura tqila fir-reviżjoni kontra kultura tqila fil-fiduċja tidher b'mod differenti fid-data tal-cycle time tagħna?** Tim b'reviżjoni bir-reqqa u b'ħafna rawnds juri ħin itwal fl-istadju tar-reviżjoni minn tim li jafda merges b'approvazzjoni waħda; iddiskuti jekk il-bilanċ attwali tiegħek jirriflettix għażla deliberata jew default mhux eżaminat.

## Perspettiva skont is-settur

**Startup.** Il-cycle time normalment huwa dominat mill-ħin tal-kodifikazzjoni aktar milli mill-istadji tar-reviżjoni jew tad-deploy, sempliċement għax il-proċess huwa minimu. Hekk kif it-tim jikber 'il fuq minn ftit inġiniera, ibda osserva l-ħin tal-istennija tar-reviżjoni speċifikament, peress li dak normalment huwa l-ewwel stadju li jonqos hekk kif ix-xogħol ta' aktar nies jeħtieġ jgħaddi minn inqas reviżuri disponibbli.

**Negozju żgħir.** L-analitika bażika tal-pjattaforma tal-kontroll tal-verżjonijiet normalment tesponi biżżejjed ħin fil-livell tal-istadji (ħin għall-ewwel reviżjoni, ħin għall-merge) mingħajr strumentazzjoni apposta. Iffoka fuq l-istadju tar-reviżjoni l-ewwel, peress li huwa l-aktar konġestjoni bikrija komuni u l-aktar faċli biex tiġi rranġata b'bidla żgħira fil-proċess bħal rotazzjoni ta' reviżuri.

**Intrapriża.** Konġestjonijiet maqsuma fuq għexieren ta' timijiet huma komuni u ta' influwenza għolja biex jinstabu: kju wieħed maqsum sovratagħbi ta' CI jew pass ċentrali obbligatorju ta' reviżjoni jista' bil-kwiet jittassa l-lead time mal-organizzazzjoni kollha. Investi speċifikament f'aggregazzjoni tal-cycle time bejn it-timijiet biex toħroġ dawn ir-restrizzjonijiet maqsuma aktar milli titlaq kull tim jiddijanjostika b'mod indipendenti.

**Gvern.** Id-data tal-cycle time hija għodda b'saħħitha u konkreta biex tiġġustifika l-modernizzazzjoni tal-proċess għal partijiet interessati xettiċi, peress li "il-ħin tal-istennija tar-reviżjoni huwa medja ta' erbat ijiem minħabba rwol wieħed ta' approvazzjoni ffaċċjat bil-konġestjoni" huwa każ ferm aktar konvinċenti u speċifiku għall-investiment minn pretensjoni astratta li "il-proċess tagħna huwa bil-mod."

## Eżempji

**Intrapriża.** Il-mexxejja tal-inġinerija ta' kumpanija tal-infrastruttura tal-cloud innutaw li l-lead time kien qed jitla' bil-mod fuq kważi kull tim fl-istess ħin. L-aggregazzjoni tal-cycle time bejn it-timijiet żvelat li l-ħin tal-istennija tar-reviżjoni, mhux il-ħin attiv tar-reviżjoni, kien il-kawża dominanti u maqsuma: tim żgħir u ċentralizzat ta' reviżjoni tas-sigurtà kien sar konġestjoni hekk kif l-għadd ta' timijiet li kienu jeħtieġu l-approvazzjoni tagħhom kiber aktar malajr mit-tim innifsu. L-espansjoni u t-taħriġ ta' grupp usa' ta' reviżuri ċċertifikati fis-sigurtà, minflok li jintalbu t-timijiet individwali jikkodifikaw jew jittestjaw b'xi mod aktar malajr, solvew il-konġestjoni maqsuma u ġabu l-lead time lura 'l isfel fuq kollox fi żmien kwart wieħed.

**Gvern.** It-tim tas-servizzi diġitali ta' gvern ta' stat kien taħt pressjoni biex inaqqas il-lead time, u inizjalment wieġeb billi talab lill-inġiniera jaħdmu aktar malajr, istint naturali iżda fl-aħħar mill-aħħar mhux utli. Id-dekompożizzjoni tal-cycle time wriet li l-ħin attiv tal-kodifikazzjoni kien biddel b'mod mhux sinifikanti sena wara sena; kważi r-reġressjoni kollha ġiet minn kju li kien qed jikber fi stadju obbligatorju ta' reviżjoni arkitettonika introdott tmintax-il xahar qabel bħala miżura ta' konformità. It-tim iddisinja mill-ġdid dik ir-reviżjoni bħala proċess aktar ħafif u bi tiers skont ir-riskju għal bidliet ta' riskju baxx, u naqqas il-ħin tal-istennija tar-reviżjoni b'mod sostanzjali waqt li ħafen ir-rigoru sħiħ tar-reviżjoni għal bidliet ta' riskju għoli ġenwin.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq id-dekompożizzjoni tal-cycle time huwa investiment immirat u effettiv: organizzazzjoni li taf eżattament liema stadju huwa l-konġestjoni tista' tirranġa dak l-istadju speċifiku minflok ma tifrex sforz rqiq fuq proċess sħiħ bit-tama li xi ħaġa se tgħin. L-eżempju tar-reviżjoni tas-sigurtà hawn fuq huwa tipiku: tiswija mmirata b'mod preċiż, l-espansjoni ta' riżorsa speċifika konġestjonata, solviet problema fl-organizzazzjoni kollha ħafna irħas minn inizjattiva wiesgħa u mhux iffokata ta' "aċċellera l-konsenja."

L-ispiża totali tas-sjieda hija l-isforz ta' strumentazzjoni biex jinqabdu t-timestamps fil-livell tal-istadji b'mod affidabbli u d-dixxiplina kontinwa li perjodikament tawditja l-konfini tal-istadji għal tiżżerżiq. Dik l-ispiża taqbel għax l-alternattiva, li tbassar il-konġestjonijiet u tirranġa l-istadju żbaljat, tonfoq ħafna aktar sforz tal-inġinerija maż-żmien mill-istrumentazzjoni nnifisha.

## Anti-mudelli u nases

- **Tirreaġixxi għal reġressjoni tal-lead time mingħajr dijanjożi tal-cycle time:** ta' spiss twassal biex jissewwa l-istadju żbaljat.
- **Tassumi li l-isforz attiv, mhux il-ħin tal-istennija, huwa l-ispiża dominanti:** normalment żbaljat; il-kjuwijiet jiddominaw fil-biċċa l-kbira tal-pipelines reali tal-konsenja (suġġett 2.5).
- **Taqbeż konġestjoni maqsuma bejn it-timijiet billi tirrevedi l-cycle time biss tim b'tim:** iħalli tiswija ta' pjattaforma b'influwenza għolja mhux skoperta.
- **Tissettja mira vaga ġenerali tal-lead time mingħajr gwida speċifika għall-istadju:** iħalli t-timijiet ibassru fejn jiffokaw l-isforz.
- **Tiżżerżiq definizzjonali tal-konfini tal-istadji:** iħares in-numru ta' stadju speċifiku mingħajr titjib reali.
- **Tistrumenta kull stadju possibbli ta' granularità għolja qabel ma tikkonferma li xi wieħed minnhom huwa konġestjoni ġenwina:** tonfoq sforz ta' strumentazzjoni fuq dettall li għadu ma jinformax deċiżjoni.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-cycle time ma jiġix iddekompost xejn; it-timijiet ibassru l-konġestjonijiet meta l-lead time jirregredixxi.
- **Livell 2, Żvilupp (Develop):** Xi timijiet isegwu l-ħin tal-istadji b'granularità baxxa b'mod informali, iżda ma hemm l-ebda strumentazzjoni konsistenti jew tqabbil bejn it-timijiet.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-konfini tal-istadji huma strumentati b'mod konsistenti fl-organizzazzjoni kollha, bil-ħin tal-istennija maqsum mill-ħin attiv fl-istadji dominanti ta' konġestjoni.
- **Livell 4, Ġestjoni (Manage):** L-aggregazzjoni tal-cycle time bejn it-timijiet toħroġ b'mod attiv konġestjonijiet maqsuma; miri ta' titjib speċifiċi għall-istadju jieħdu post għanijiet vagi ġenerali tal-lead time.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Id-data tal-cycle time tmexxi direttament il-prijoritizzazzjoni tal-investiment tal-pjattaforma, u l-organizzazzjoni tista' tindika tiswijiet speċifiċi u mmirati, grupp ta' reviżuri mkabbar, pipeline maqsuma aktar mgħaġġla, li tejbu b'mod li jitkejjel il-lead time fuq ħafna timijiet f'daqqa.

## Ideat għad-diskussjoni

1. X'inhu l-istadju ta' konġestjoni dominanti kurrenti tagħna, u kemm aħna kunfidenti f'dik it-tweġiba?
2. Kemm mill-ħin ta' dak l-istadju ta' konġestjoni huwa ħin tal-istennija kontra ħin attiv?
3. Xi wħud mit-timijiet tagħna jaqsmu l-istess konġestjoni, li jissuġġerixxi tiswija fil-livell tal-pjattaforma?
4. Meta kienet l-aħħar darba li stabbilixxejna mira ta' titjib tal-konsenja speċifika għall-istadju, aktar milli ġenerali?
5. Definizzjoni ta' konfini ta' stadju fl-għodod tagħna qatt inbidlet mingħajr dokumentazzjoni?

## Punti ewlenin

- Il-cycle time **jiddekompoża l-ħin tal-fluss** fl-istadji tal-inġinerija, kodifikazzjoni, reviżjoni, testjar, deploy, u huwa t-tabaq dijanjostiku taħt dak in-numru tas-sommarju.
- Aqsam il-**ħin tal-istennija mill-ħin attiv** fi ħdan kull stadju; il-kjuwijiet normalment jiddominaw l-isforz attiv (suġġett 2.5).
- Fittex **konġestjonijiet maqsuma bejn it-timijiet** qabel ma tassumi li l-bil-mod huwa speċifiku għat-tim; kawża maqsuma ta' spiss hija opportunità ta' investiment tal-pjattaforma.
- Stabbilixxi **miri ta' titjib speċifiċi għall-istadju**, mhux għanijiet ġenerali vagi, sabiex it-timijiet ikunu jafu eżattament fejn jiffokaw.
- Il-konfini tal-istadji huma esposti għall-istess riskju ta' **tiżżerżiq definizzjonali** bħall-ħin tal-fluss innifsu; awditjahom perjodikament.
- Is-suġġett 2.7 jagħti l-matematika sottostanti, il-liġi ta' Little, għaliex ix-xogħol fil-proċess u l-cycle time jiċċaqalqu flimkien.

## Referenzi u qari addizzjonali

- *The Principles of Product Development Flow*, minn Donald G. Reinertsen (teorija tal-kjuwijiet u raġunament tad-daqs tal-lott wara l-analiżi tal-cycle time).
- *Actionable Agile Metrics for Predictability*, minn Daniel S. Vacanti (kejl tal-cycle time u bbażat fuq il-fluss għall-konsenja tas-softwer).
- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (lead time u r-relazzjoni tiegħu mal-prestazzjoni tal-konsenja).
- *The Goal*, minn Eliyahu M. Goldratt (teorija tal-limitazzjonijiet, u l-prinċipju li ssib u tirranġa l-konġestjoni attwali minflok toptimizza kullimkien).
