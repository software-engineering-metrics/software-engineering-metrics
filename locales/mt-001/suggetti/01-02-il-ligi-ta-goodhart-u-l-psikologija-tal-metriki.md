# 1.2 Il-liġi ta' Goodhart u l-psikoloġija tal-metriki

## Ħarsa ġenerali u motivazzjoni

[Il-liġi ta' Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law), li ssemmiet għall-ekonomista Charles Goodhart, normalment tiġi ddikjarata hekk: meta miżura ssir mira, tieqaf milli tkun miżura tajba. L-osservazzjoni oriġinali ta' Goodhart tal-1975 kienet dwar il-politika monetarja, iżda t-tfassil mill-ġdid aktar tard mill-antropoloġista Marilyn Strathern huwa l-verżjoni li t-timijiet tas-softwer tassew jeħtieġu, u huwa s-sentenza li fuqha nbena dan il-ktieb kollu. Kull metrika f'kull suġġett sussegwenti, il-frekwenza tad-deployment, il-kopertura tat-testijiet, l-iskori tas-sodisfazzjon, iġġorr dan ir-riskju, u kull rakkomandazzjoni f'dan il-ktieb hija, b'xi forma, strateġija biex jiġi ġestit.

Il-mekkaniżmu mhuwiex misterjuż. In-nies jirrispondu għall-inċentivi, u metrika mehmuża ma' premju, reviżjoni, jew reputazzjoni hija inċentiv kemm jekk xi ħadd ippjanaha hekk kif ukoll jekk le. Malli tim jaf li "frekwenza tad-deployment" qed tiġi osservata, l-eħfef mod biex tiċċaqlaq dak in-numru mhux dejjem dak maħsub: aqsam bidla sinifikanti waħda f'ħames deployments trivjali, u n-numru jitla' filwaqt li xejn reali ma tjieb. Din mhix storja dwar atturi ħżiena. Inġiniera ordinarji u b'intenzjonijiet tajbin jirrispondu eżattament hekk għal inċentivi mfassla ħażin, għax l-inċentiv, mhux l-intenzjoni warajh, huwa dak li jifforma l-imġieba taħt pressjoni.

Għal organizzazzjonijiet kbar l-interessi huma ogħla għaliex id-distanza bejn id-disinjatur tal-metrika u l-persuna li l-imġieba tagħha tifforma tikber mal-iskala. Kap tat-tim li jibni metrika għat-tim tiegħu stess ta' tmien persuni jista' josserva l-manipulazzjoni direttament u jikkoreġi l-kors malajr. Metrika mxerrda fuq diviżjoni ta' sitt mija persuna, jew ippubblikata f'rapport tal-prestazzjoni tal-gvern li jaqraw il-leġiżlaturi, tivvjaġġa minn saffi ta' nies li qatt ma ltaqgħu mal-awtur tagħha u għandhom kull raġuni biex jittrattaw il-ittra tal-metrika bħala l-għan. Id-distorsjoni tiżdied mad-distanza, u dan huwa eżattament għaliex dan is-suġġett, u mhux wieħed aktar tard, huwa fejn il-ktieb iqiegħed iċ-ċentru tal-gravità tiegħu.

## Prinċipji ewlenin

- **Assumi li kull metrika b'inċentiv se tiġi manipulata.** Iddisinja kontra dan mill-ewwel verżjoni, mhux wara li d-distorsjoni tiġi skoperta.
- **Il-manipulazzjoni hija razzjonali, mhux malizzjuża.** In-nies qed jirrispondu b'mod raġonevoli għall-inċentiv li bnejt; li tinjurjahom minħabba dan ma jirranġa xejn.
- **Id-distanza mis-sid tal-metrika żżid ir-riskju ta' distorsjoni.** Aktar ma n-numru jivvjaġġa 'l bogħod mill-persuna li tifhem l-intenzjoni tiegħu, aktar isir il-ittra tar-regola minflok l-ispirtu.
- **Il-proporzjonijiet u l-firxiet jirreżistu l-manipulazzjoni aħjar mill-għadd mhux ipproċessat.** Għadd mhux ipproċessat jippremja l-volum; proporzjon magħżul tajjeb jippremja l-imġieba reali li trid.
- **Garanzija (guardrail) mhix fakultattiva fuq metrika b'inċentiv.** Kull metrika li tehmilha premju teħtieġ metrika oppost imqabbla li ma jistax jiddeterjora.

## Rakkomandazzjonijiet

### Ikklassifika kull metrika skont l-espożizzjoni tagħha għall-inċentivi

Qabel ma tippubblika metrika xi mkien viżibbli, staqsi direttament: il-premju, ir-reviżjoni, ir-reputazzjoni, jew il-baġit ta' xi ħadd jiddependi minn dan in-numru li jimxi f'direzzjoni partikolari? Jekk iva, hija metrika b'inċentiv u teħtieġ garanzija (hawn taħt) qabel ma tmur ħajja. Jekk le, hija metrika dijanjostika (suġġett 1.1) u għandha riskju baxx ta' manipulazzjoni, għalkemm qatt żero, għax in-nies xorta jistgħu jiffurmaw numru li sempliċement jistennew li jiġu ġġudikati fuqu aktar tard anke mingħajr inċentiv formali mehmuż illum.

### Ippreferi proporzjonijiet, rati, u koorti fuq għadd mhux ipproċessat

Għadd mhux ipproċessat bħal "biljetti magħluqa" jista' jiġi manipulat billi tagħmel aktar minn xi ħaġa ta' valur baxx. Proporzjon bħal "persentaġġ ta' biljetti solvuti fl-ewwel kuntatt" jippremja l-imġieba sottostanti minflok il-volum. **Koorti**, grupp definit minn punt tat-tluq komuni bħal id-deployments kollha f'ġimgħa partikolari, tipprevjeni trend ħażin reċenti milli jinħeba ġewwa aggregat flattering fit-tul. Kull fejn qed tagħżel bejn għadd u rata li jaqbdu l-istess imġieba sottostanti, agħżel ir-rata.

### Qabbel kull metrika b'inċentiv ma' garanzija

**Metrika garanzija (guardrail)** hija metrika oppost imqabbla li ma tistax tiddeterjora filwaqt li l-metrika primarja titjieb. Il-frekwenza tad-deployment titqabbel mar-rata tal-falliment tal-bidliet; il-lead time jitqabbel mar-rata tad-difetti li jaħarbu; il-ħin tat-trattament ta' tim tal-appoġġ jitqabbel mas-sodisfazzjon tal-klijent. Il-garanzija hija dak li jagħmel il-manipulazzjoni rħisa viżibbilment għalja: tim li jtejjeb in-numru bl-inċentiv billi jiddeterjora l-garanzija jinqabad mit-tqabbil, mhux bis-xorti. Iddisinja l-garanzija fl-istess ħin tal-metrika primarja, qatt bħala ħaġa sekondarja ladarba l-manipulazzjoni tkun diġà ġiet skoperta.

### Oqgħod attent għall-erba' mudelli klassiċi ta' manipulazzjoni

Id-distorsjoni taħt il-liġi ta' Goodhart tiżbokka f'numru żgħir ta' forom rikonoxxibbli. **Manipulazzjoni tal-limitu** tottimizza sal-mira u tieqaf (mira ta' 95% ta' kopertura tat-testijiet tipproduċi testijiet trivjali biex tilħaq eżattament 95%, mhux kopertura ġenwina). **Manipulazzjoni tad-definizzjoni** tbiddel x'jingħadd minflok x'jiġri (tiddefinixxi mill-ġdid "solvut" biex teskludi każijiet diffiċli). **Manipulazzjoni taż-żmien** tmexxi meta x-xogħol jiġi rreġistrat minflok meta seħħ (tgħaqqad id-deployments eżatt qabel ma tingħalaq iż-żmien tar-rappurtar). **Manipulazzjoni tas-sostituzzjoni** tagħti l-ittra tal-metrika waqt li tabbanduna l-intenzjoni tagħha (taqsam bidla reali waħda f'ħafna trivjali biex tgħolli l-frekwenza tad-deployment). Li tsemmi dawn il-mudelli lit-tim tiegħek, b'mod espliċitu, jagħmilhom ferm aktar faċli biex jinqabdu meta jidhru fin-numri tiegħek stess.

### Aqsam il-kejl mill-premju fejn tista'

L-aqwa garanzija ta' kollox hija strutturali: aqsam il-metrika mill-premju individwali. Metrika użata purament biex tifhem sistema, mingħajr il-paga, il-klassifikazzjoni, jew il-pożizzjoni ta' ħadd marbuta mal-direzzjoni tagħha, tiffaċċja pressjoni ta' manipulazzjoni ferm aktar dgħajfa minn waħda marbuta ma' evalwazzjoni. Din hija r-raġuni għaliex id-distinzjoni dijanjostika-kontra-evalwattiva tas-suġġett 1.1 hija daqshekk importanti fil-prattika: li żżomm metrika dijanjostika spiss tkun aktar rħisa u aktar effettiva minn kwalunkwe ammont ta' inġinerija ta' garanziji applikata wara l-fatt.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Għadd mhux ipproċessat | Sempliċi biex jiġi kkalkulat u spjegat | Manipulabbli ħafna bil-volum |
| Proporzjonijiet u rati | Jippremjaw l-imġieba t-tajba, jirreżistu l-manipulazzjoni tal-volum | Jistgħu jaħbu problema ta' denominatur li jiċkien |
| Tqabbil ta' garanziji | Jagħmel il-manipulazzjoni rħisa viżibbilment għalja | Jirdoppja l-metriki li jridu jiġu definiti, mgħammra b'sidien, u miżmuma |
| Dijanjostiku biss (l-ebda premju individwali) | L-inqas pressjoni ta' manipulazzjoni ta' kwalunkwe għażla | Lieva motivazzjonali diretta aktar dgħajfa għall-mexxejja |
| Metriki b'inċentivi qawwija | Rispons ta' mġiba qawwi u mgħaġġel | Riskju għoli ta' distorsjoni, ta' spiss f'ċiklu wieħed ta' rappurtar |

It-tensjoni ċentrali hija **setgħa motivazzjonali kontra riskju ta' distorsjoni**. Il-metriki li jċaqalqu l-imġieba l-aktar malajr, li jorbtu numru direttament ma' premju, huma eżattament dawk l-aktar esposti għal-liġi ta' Goodhart. Solvi t-tensjoni billi tirriżerva inċentivi qawwija għal metriki ta' riżultati li huma verament diffiċli biex jiġu manipulati bi spiża baxxa, u billi tqabbel kull ħaġa li tagħti inċentiv għaliha ma' garanzija mfassla fl-istess ħin, mhux miżjuda wara li tidher l-ewwel distorsjoni.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Għal kull metrika li l-premju ta' xi ħadd jiddependi minnha, x'inhu l-irħas mod biex tiġi manipulata, u konna nqabdu dik il-manipulazzjoni llum?** Poġġi bilqiegħda u iddisinja deliberatament l-isfruttament għal kull numru b'inċentiv fuq id-dashboard tiegħek: kif tim razzjonali u b'intenzjonijiet tajbin jagħmel dan jidher tajjeb mingħajr ma jagħmel ix-xogħol sottostanti? Jekk ma tistax issemmi mod kif tinduna b'dik il-manipulazzjoni, għadek mhux lest li tagħti inċentiv lill-metrika. Dan l-eżerċizzju huwa skomdu u dak l-iskumdità hija l-punt.

2. **Liema mill-metriki attwali tagħna diġà żerżqu f'wieħed mill-erba' mudelli ta' manipulazzjoni, tal-limitu, tad-definizzjoni, taż-żmien, jew tas-sostituzzjoni, mingħajr ma ħadd semma dan?** Id-distorsjoni rarament tħabbar lilha nfisha; tidher bħala numru li jidher ikbar waqt li l-ilmenti, l-inċidenti, jew il-feedback tal-klijenti sottostanti jgħidu storja differenti. Għaddi mid-dashboard tiegħek kontra kull mudell b'isem u kun onest dwar il-korrispondenzi.

3. **Kull metrika b'inċentiv fuq id-dashboard tagħna għandha garanzija mqabbla, u dik il-garanzija ġiet iddisinjata fl-istess ħin tal-metrika?** Garanzija miżjuda biss wara li tiġi skoperta l-manipulazzjoni hija tiswija, mhux għażla ta' disinn, u normalment tasal tard wisq biex tipprevjeni l-ewwel rawnd ta' ħsara lill-fiduċja. Awditja l-metriki tiegħek b'inċentiv għal dan it-tqabbil speċifikament.

4. **Kemm tivvjaġġa din il-metrika mill-persuna li tifhem l-intenzjoni tagħha qabel ma tilħaq il-persuna li l-imġieba tagħha tifforma?** Metrika mibnija minn tim tal-pjattaforma u kkunsmata tliet saffi ta' maniġment 'il bogħod, jew ippubblikata f'rapport pubbliku li jaqraw nies li qatt ma raw l-istrumentazzjoni, hija ferm aktar esposta għal manipulazzjoni ta' ittra-mhux-spirtu minn waħda li tim iddisinja għalih innifsu. Immappja dik id-distanza għall-metriki tiegħek l-aktar konsegwenzjali.

5. **Qatt neħħejna inċentiv minn metrika wara li skoprejna li kienet qed tiġi manipulata, u kemm swiet dan fil-fiduċja biex jissewwa?** L-organizzazzjonijiet spiss jiskopru l-liġi ta' Goodhart bil-mod iebes, wara kwart jew sena ta' mġiba mqarrqa, u t-tiswija tiswa aktar minn kemm kienet tiswa l-prevenzjoni. Ġib inċident reali, jekk għandek, u ħu l-lezzjoni b'mod espliċitu minflok ma timxi 'l quddiem bil-kwiet.

6. **Fejn assumejna li l-manipulazzjoni kienet problema ta' integrità personali minflok rispons razzjonali għal inċentiv iddisinjat ħażin?** Li tinjurja individwi talli rrispondew b'mod prevedibbli għal inċentiv li bnejt rarament jirranġa xejn u ta' spiss jagħmel aktar ħsara lill-fiduċja. Erġa' ifforma kull inċident ta' manipulazzjoni li tiftakar bħala problema ta' disinn fil-metrika, mhux problema ta' karattru fil-persuna, u staqsi liema ridisinn kien jipprevjenih.

## Perspettiva skont is-settur

**Startup.** B'tim żgħir, l-aktar garanzija mgħaġġla hija konversazzjoni diretta: kulħadd jista' jara numru u jistaqsi mill-ewwel "ħalli, għaliex dan telaq 'il fuq." Ir-riskju reali huwa fundatur li jehmeż metrika man-narrattiva tal-ġbir ta' fondi (tkabbir bi kwalunkwe prezz) mingħajr garanzija mqabbla, għax l-investituri esterni japplikaw eżattament it-tip ta' pressjoni imbiegħda u b'interessi għoljin li tagħmel il-manipulazzjoni attraenti.

**Negozju żgħir.** L-għodod mill-ixkaffa spiss jiġu b'dashboards default mibnija madwar għadd (biljetti magħluqa, sejħiet immaniġġjati) għax l-għadd huwa faċli biex jiġi kkalkulat. Ikkonverti dawn b'mod attiv f'rati kull fejn l-għodda tippermetti, u reżisti li torbot xi numru wieħed ma' bonus jew reviżjoni mingħajr ma l-ewwel tidentifika l-garanzija tiegħu.

**Intrapriża.** Id-distanza hija r-riskju dominanti: metrika mfassla minn tim tal-pjattaforma għad-dijanjożi interna tintgħażel tliet saffi ta' maniġment aktar tard u tinbidel f'KPI li ħadd minn dawk li bnewha ma jagħrafha. Irregola dan b'mod espliċitu (suġġett 1.4): ħtieġ garanzija dokumentata qabel ma kwalunkwe metrika tiġi approvata għall-użu f'reviżjoni tal-prestazzjoni jew scorecard eżekuttiv.

**Gvern.** Il-miżuri tal-prestazzjoni ppubblikati jiffaċċjaw l-aktar pressjoni qawwija ta' manipulazzjoni ta' kwalunkwe kategorija f'dan il-ktieb, għax mira nieqsa tista' ġġorr konsegwenzi baġitarji jew politiċi. Awditja d-definizzjoni nnifisha fuq ritmu fiss, mhux biss in-numru, għax il-mudell klassiku ta' manipulazzjoni tas-settur pubbliku huwa li bil-kwiet tiddefinixxi mill-ġdid min jgħodd (lista ta' stennija "solvuta" billi tiġi kklassifikata mill-ġdid min qed jistenna) minflok ma ttejjeb is-servizz sottostanti.

## Eżempji

**Intrapriża.** Kumpanija tat-teknoloġija tal-bejgħ bl-imnut stabbiliet mira ta' 99% ta' kopertura awtomatizzata tat-testijiet fuq is-servizzi kollha, marbuta ma' skor tal-kwalità fuq livell ta' tim użat fir-reviżjonijiet kwartali. Fi żmien żewġ kwarti, il-kopertura laħqet 99%, u r-rata tal-inċidenti tela'. Awditu sab timijiet jiktbu testijiet trivjali, jasserixxu li funzjoni rritornat mingħajr ma tefgħet, purament biex jissodisfaw l-għodda tal-kopertura, filwaqt li t-testijiet ġenwini ta' każijiet limiti ma kienux tjiebu xejn. Is-soluzzjoni biddlet il-mira tal-kopertura mhux ipproċessata b'metrika mqabbla: kopertura flimkien ma' skor ta' mutation testing (suġġett 4.2) li jkejjel jekk it-testijiet fil-fatt jaqbdux difetti injettati, li huwa ferm aktar diffiċli biex jiġi manipulat bi spiża baxxa.

**Gvern.** Aġenzija tal-assigurazzjoni tal-qgħad ta' stat kienet imkejla fuq il-jiem medjani sal-ewwel ħlas, ippubblikat lil-leġiżlatura tagħha. Taħt pressjoni biex tilħaq mira, uffiċċju reġjonali wieħed beda bil-kwiet jikklassifika mill-ġdid talbiet aktar diffiċli biex jiġu pproċessati bħala "mhux kompluti" u jeskludihom mid-denominatur, li għamel il-medjan ippubblikat jidher eċċellenti filwaqt li xi applikanti stennew ferm aktar mir-rapport issuġġerixxa. Awditu indipendenti tad-definizzjoni nnifisha, mhux biss tan-numru, skopra l-prattika. Is-soluzzjoni tal-aġenzija ffriża d-definizzjoni, ippubblikat il-kriterji ta' esklużjoni pubblikament, u żiedet metrika garanzija li tfittex ir-rata tat-talbiet mhux kompluti nnifisha, sabiex żieda fir-riklassifikazzjoni tkun issa viżibbli minflok moħbija.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq it-teħid serju tal-liġi ta' Goodhart huwa xogħol mill-ġdid evitat. Organizzazzjoni li tiddisinja garanziji minn qabel tqatta' ammont modest ta' sforz żejjed fid-definizzjoni ta' metrika sekondarja flimkien mal-ewwel. Organizzazzjoni li taqbeż dan il-pass ta' spiss tqatta' kwart sħiħ jew aktar ta' sforz imdawwar ħażin qabel ma d-distorsjoni toħroġ, segwit mill-ispiża ħafna aktar diffiċli li tħassar imġieba mmanipulata u terġa' tibni l-fiduċja fin-numru wara. L-eżempju tal-bejgħ bl-imnut hawn fuq huwa tipiku: rħis biex jiġi evitat, għali biex jissewwa.

L-ispiża totali tas-sjieda ta' garanzija mhix b'xejn: hija metrika sekondarja biex tiġi ddefinita, strumentata, u riveduta. Iżda dik l-ispiża hija żgħira u fissa mqabbla mal-ispiża bla limitu ta' inċentiv li bil-kwiet jippremja l-imġieba ħażina għal xhur qabel ma ħadd jinduna. Kull suġġett wara dan jipprezza dak il-kompromess, u huwa għalhekk li t-tqabbil ta' garanziji jidher bħala rakkomandazzjoni matul il-bqija tal-ktieb u mhux biss hawn.

## Anti-mudelli u nases

- **Tippubblika metrika b'inċentiv mingħajr garanzija:** l-aktar kawża tal-għerq komuni ta' dashboard distort f'dan il-ktieb.
- **Tittratta l-manipulazzjoni bħala nuqqas personali:** tfettel l-individwi għal rispons razzjonali għal inċentiv iddisinjat ħażin, u ma tirranġa xejn.
- **Tawditja n-numru iżda qatt id-definizzjoni:** il-mudell klassiku ta' falliment tas-settur pubbliku, fejn il-metrika tidher sewwa għax min jgħodd inbidel bil-kwiet.
- **Tassumi li metrika li ħadmet bħala dijanjostika tibqa' sikura ladarba ssir evalwattiva:** l-espożizzjoni tinbidel hekk kif jaqbad il-premju, anke jekk xejn ieħor dwar il-metrika ma jinbidel.
- **Tiddisinja l-garanzija biss wara l-ewwel inċident ta' manipulazzjoni:** tiswija li tasal wara li l-ħsara lill-fiduċja tkun diġà saret.
- **Tinjora d-distanza:** tassumi li metrika se tinqara kif ried id-disinjatur tagħha ladarba tivvjaġġa diversi saffi ta' maniġment jew rapport pubbliku 'l bogħod minnu.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-metriki jingħataw inċentiv ad hoc, mingħajr konsiderazzjoni tar-riskju ta' manipulazzjoni, u d-distorsjoni tiġi skoperta biss wara li l-kwalità jew il-fiduċja jbatu viżibbilment.
- **Livell 2, Żvilupp (Develop):** Xi timijiet jagħrfu l-manipulazzjoni wara l-fatt u jaġġustaw b'mod informali, iżda ma hemm l-ebda prattika konsistenti ta' disinn ta' garanziji minn qabel.
- **Livell 3, Standardizzazzjoni (Standardize):** Kull metrika b'inċentiv fl-organizzazzjoni kollha teħtieġ garanzija dokumentata qabel l-approvazzjoni, u l-erba' mudelli ta' manipulazzjoni huma msemmija u mgħallma.
- **Livell 4, Ġestjoni (Manage):** Ir-riskju ta' manipulazzjoni jiġi mmonitorjat b'mod attiv: id-definizzjonijiet jiġu awditjati perjodikament, il-pari ta' garanziji jiġu riveduti biex jaraw jekk għadhom jaqbdu d-distorsjoni, u l-inċidenti ta' manipulazzjoni jiġu segwiti bħala metrika fihom infushom.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tittratta l-liġi ta' Goodhart bħala restrizzjoni permanenti tad-disinn, riveduta awtomatikament kull meta tiġi proposta metrika ġdida, u tista' tindika ridisinji speċifiċi li pprevjenew id-distorsjoni qabel ma seħħet minflok biss wara.

## Ideat għad-diskussjoni

1. X'inhi l-aktar metrika konsegwenzjali fl-organizzazzjoni tagħna li m'għandha l-ebda garanzija llum?
2. Qatt rajna numru jitjieb waqt li r-realtà sottostanti marret għall-agħar?
3. Min kien jinduna jekk id-definizzjoni wara waħda mill-metriki pubbliċi tagħna tinbidel bil-kwiet?
4. Liema mill-erba' mudelli ta' manipulazzjoni (limitu, definizzjoni, ħin, sostituzzjoni) hija l-organizzazzjoni tagħna l-aktar suxxettibbli għaliha?
5. Kemm tiswina, fil-fiduċja, li niskopru li metrika ewlenija ġiet immanipulata għal sena?

## Punti ewlenin

- **Il-liġi ta' Goodhart:** miżura li ssir mira tieqaf milli tkun miżura tajba, u dan jirregola kull metrika f'dan il-ktieb.
- Il-manipulazzjoni hija **rispons razzjonali għall-inċentiv**, mhux difett tal-karattru; irranġa d-disinn tal-inċentiv, mhux in-nies.
- Ippreferi **proporzjonijiet, rati, u koorti** fuq għadd mhux ipproċessat kull fejn jaqbdu l-istess imġieba.
- Kull metrika b'inċentiv teħtieġ **garanzija**, iddisinjata fl-istess ħin, mhux miżjuda wara li d-distorsjoni tiġi skoperta.
- Oqgħod attent għall-erba' mudelli ta' manipulazzjoni b'isimhom: **manipulazzjoni tal-limitu, tad-definizzjoni, taż-żmien, u tas-sostituzzjoni**.
- **Id-distanza** bejn id-disinjatur ta' metrika u l-persuna li l-imġieba tagħha tifforma żżid ir-riskju ta' distorsjoni; żomm dik id-distanza qasira fejn tista'.

## Referenzi u qari addizzjonali

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience" (1975): l-oriġini tal-liġi ta' Goodhart.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University System" (1997): it-tfassil mill-ġdid ċċitat ħafna, "when a measure becomes a target, it ceases to be a good measure."
- *Seeing Like a State*, minn James C. Scott (kif metriki leġibbli jiddistorġu s-sistemi li jkejlu, fl-iskala tan-nazzjonijiet).
- *The Tyranny of Metrics*, minn Jerry Z. Muller (trattament bil-ktieb sħiħ tal-fissazzjoni tal-metriki u l-ispejjeż tagħha f'ħafna professjonijiet).
- *Lean Analytics*, minn Alistair Croll u Benjamin Yoskovitz (metriki tal-vanità kontra metriki azzjonabbli, u disinn ta' garanziji f'kuntest ta' startup).
- Gwida tal-U.S. Government Accountability Office (GAO) dwar il-kejl tal-prestazzjoni u l-GPRA Modernization Act: rappurtar tal-prestazzjoni tas-settur pubbliku u riskju ta' manipulazzjoni.
