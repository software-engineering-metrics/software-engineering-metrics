# 1.1 Għaliex nkejlu l-inġinerija tas-softwer

## Ħarsa ġenerali u motivazzjoni

L-inġinerija tas-softwer tirreżisti l-kejl b'mod li l-manifattura ma tagħmilx. Linja tal-fabbrika tipproduċi unitajiet identiċi, u għalhekk li tgħodhom tgħidlek xi ħaġa reali. Ix-xogħol tas-softwer jipproduċi artefatti uniċi taħt rekwiżiti li dejjem jinbidlu, u għalhekk għadd naïf, ta' commits, ta' linji, ta' biljetti magħluqa, ma jgħidlek kważi xejn dwar il-valur mogħti. Dik id-differenza bejn id-diffikultà li tkejjel ix-xogħol tas-softwer u l-bżonn verament reali li tkun taf jekk qed imur tajjeb hija fejn jgħix dan il-ktieb kollu. Dan is-suġġett jittratta ta' kif tagħlaq dik id-differenza onestament: mhux billi tippretendi li x-xogħol tas-softwer huwa għadad daqs il-widgets, iżda billi tkun preċiż dwar x'jista' u x'ma jistax jagħmel il-kejl għal organizzazzjoni tal-inġinerija.

Il-kejl jeżisti biex iwieġeb mistoqsijiet li organizzazzjoni ma tistax twieġeb b'ċertezza b'mod ieħor: il-konsenja tagħna qed issir aktar mgħaġġla jew aktar bil-mod, il-kwalità qed titjieb jew tmur lura, l-inġiniera qed jaħraqu, dan l-investiment qed iħallas? Mingħajr metriki, dawk il-mistoqsijiet jitwieġbu minn dak li jitkellem bl-akbar fiduċja fil-kamra, normalment l-aktar anzjan jew l-aktar konvinċenti preżenti, u dik it-tweġiba ta' spiss tkun ħażina. It-timijiet ta' [inġinerija tas-softwer (software engineering)](https://en.wikipedia.org/wiki/Software_engineering) li jaqbżu l-kejl ma jevitawx li jagħmlu ġudizzji dwar il-prestazzjoni tagħhom stess. Sempliċement jagħmlu dawk il-ġudizzji fuq sensazzjonijiet, anekdoti, u preġudizzju tar-reċenzja minflok evidenza.

Għal timijiet kbar, dan jieqaf milli jkun nice-to-have u jsir strutturali. Tim ta' sitta jista' jikkondividi mudell mentali ta' kif sejrin l-affarijiet permezz ta' konversazzjoni ta' kuljum. Dipartiment ta' sitt mija, mifrux fuq żoni tal-ħin u unitajiet tan-negozju, ma jistax. F'dik l-iskala, sett ta' numri maqsuma u fdati huwa l-unika sostituzzjoni prattika għall-għarfien informali li tim żgħir jieħu b'xejn. Il-mexxejja tal-intrapriża jeħtieġu l-metriki biex jallokaw l-investiment fost għexieren ta' timijiet li jikkompetu għall-istess baġit. L-organizzazzjonijiet tal-inġinerija tal-gvern jeħtieġu l-metriki biex juru lill-leġiżlaturi u lill-pubbliku li l-fondi approprjati pproduċew kapaċità reali, mhux biss attività. Fiż-żewġ kuntesti, "ħdimna iebes" mhijiex evidenza; numru difendibbli hu.

## Prinċipji ewlenin

- **Ikkejjel biex titgħallem, mhux biex tiġġudika.** L-iskop primarju ta' metrika tal-inġinerija huwa li tinforma deċiżjoni, mhux li tagħti skor lil persuna jew tim.
- **Numru mingħajr deċiżjoni mehmuża huwa dekorazzjoni.** Jekk l-ebda qari ta' metrika ma jibdel dak li tagħmel wara, ma jappartjenix fuq dashboard.
- **Il-kejl huwa mezz, mhux għan.** L-għan huwa softwer aħjar, mogħti b'aktar affidabbiltà, minn tim sostenibbli. Il-metriki jeżistu biss biex isservu dak l-għan.
- **Kull metrika għandha spiża.** L-istrumentazzjoni, il-ħin tar-reviżjoni, u r-riskju ta' distorsjoni tal-imġieba koperti fis-suġġett 1.2 kollha jiswew xi ħaġa. Metrika trid taqla' dik l-ispiża lura.
- **Is-skiet huwa wkoll deċiżjoni.** Li tagħżel li ma tkejjilx xi ħaġa huwa għażla b'konsegwenzi, mhux default newtrali.

## Rakkomandazzjonijiet

### Ibda mid-deċiżjoni, mhux mid-dashboard

Qabel ma tistrumenta xejn, semmi d-deċiżjoni li l-metrika se tinforma. "Irridu nkunu nafu jekk il-pipeline il-ġdida tad-deployment naqqsitx l-inċidenti" hija mistoqsija f'forma ta' deċiżjoni; "ejja nsegwu kull ma l-għodda tista' tesporta" mhijiex. Li taħdem lura minn deċiżjoni żżomm is-sett tal-metriki żgħir u żżomm kull tile difendibbli meta xi ħadd jistaqsi għaliex teżisti. Jekk ma tistax issemmi d-deċiżjoni li metrika tinforma, tibniħiex għada. Is-suġġett 1.3 imur iktar fil-fond fuq il-verżjoni riżultati-fuq-output ta' din id-dixxiplina.

### Aqsam l-użu dijanjostiku mill-użu evalwattiv

Metrika użata biex tiddijanjostika problema tas-sistema (għaliex il-lead time tagħna qed jitla') tgħix b'mod kompletament differenti mill-istess metrika użata biex tevalwa persuna jew tim (liema lead time huwa l-agħar). L-ewwel tistieden investigazzjoni u titjib. It-tieni tistieden it-tħammil u l-manipulazzjoni, għax issa n-numru għandu konsegwenza reputazzjonali jew finanzjarja mehmuża miegħu. Iddeċiedi b'mod espliċitu, bil-miktub, għal liema użu hi metrika, u qatt tħalli metrika dijanjostika tiżżerżaq lejn użu evalwattiv mingħajr ma terġa' tikkunsidra deliberatament ir-riskju. Din id-distinzjoni terġa' tidher kontinwament f'dan il-ktieb u hija ffurmalizzata fit-taqsima ta' non-għanijiet tal-karta tal-metriki deskritta fis-suġġett 1.4.

### Ittratta l-kejl bħala ipoteżi, mhux fatt

Metrika hija proxy għal xi ħaġa li tassew tikkura minnha, mhux il-ħaġa nnifisha. Il-frekwenza tad-deployment hija proxy għall-kapaċità ta' konsenja, mhux il-kapaċità ta' konsenja nnifisha. Ittratta kull metrika bħala ipoteżi taħt test kontinwu: dan in-numru għadu jsegwi dak li nikkuraw minnu, jew id-dinja mxiet u ħalliet il-proxy lura? Reġa' żur din il-mistoqsija fuq ritmu fiss minflok ma tassumi li metrika magħżula tajjeb sentejn ilu għadha magħżula tajjeb illum, speċjalment hekk kif l-għodda, l-istruttura tat-tim, jew (ara l-Parti 7) in-natura tax-xogħol innifisha tinbidel.

### Spiċċa l-assenza tal-kejl dehra

F'organizzazzjonijiet kbar, l-ikbar lakuna riskjuża mhijiex metrika ħażina, hija żona li ħadd ma qed ikejjel għaliex diffiċli biex tiġi strumentata: l-esperjenza tal-iżviluppatur, l-attrit tad-dipendenzi bejn it-timijiet, l-erożjoni tal-għarfien istituzzjonali. Semmi dawn il-lakuni b'mod espliċitu fil-karta tal-metriki tiegħek minflok ma tħallihom jibqgħu inviżibbli b'default. Organizzazzjoni li tafx x'mhix qed tkejjel, u għaliex, tinsab f'pożizzjoni ferm aktar b'saħħitha minn waħda li bil-kwiet insiet li dawk iż-żoni jeżistu.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Strumentazzjoni qawwija, ħafna metriki | Viżibbiltà wiesgħa, inqas punti għomja | Għeja tad-dashboard, wiċċ akbar għall-manipulazzjoni, spiża ogħla ta' manutenzjoni |
| Metriki minimi, immexxija mid-deċiżjoni | Fokus, spiża ġenerali baxxa, kull metrika difendibbli | Riskju li tinqabeż problema emerġenti barra s-sett magħżul |
| Metriki għad-dijanjożi biss | Jinkoraġġixxi rappurtar onest u investigazzjoni | Il-mexxejja xorta jistgħu jużawhom b'mod informali b'mod evalwattiv |
| Metriki marbuta mal-evalwazzjoni individwali | Iħoss responsabbli, faċli biex jiġi spjegat lill-eżekuttivi | Inċentiv qawwi għall-manipulazzjoni; jagħmel ħsara lill-fiduċja; normalment ikejjel il-ħaġa ħażina |

It-tensjoni ċentrali hija **kopertura kontra fokus**, u hija mqawwija mid-**dijanjożi kontra ġudizzju**. Metriki wisq ftit u tiżviluppa punti għomja li jidhru biss bħala kriżi; wisq u ħadd ma jista' jaġixxi fuq ebda waħda, filwaqt li kull waħda li tehmilha piż evalwattiv tistieden distorsjoni. Solvi dan billi tibda minimu u mmexxi mid-deċiżjoni, żżid metrika biss meta deċiżjoni speċifika u msemmija teħtieġha, u tiddefendi l-konfini tad-dijanjostika biss b'mod espliċitu fix-xogħol ta' governanza tas-suġġett 1.4 minflok ma tħallih jinħall b'default.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Għal kull metrika fuq id-dashboard attwali tagħna, liema deċiżjoni jipprovoka qari tajjeb u qari ħażin kull wieħed?** Jekk iż-żewġ qrajt iwasslu għall-istess azzjoni, jew għal ebda azzjoni, il-metrika hija dekorazzjoni. Għaddi mid-dashboard tiegħek tile b'tile u ġiegħel tweġiba onesta għal kull waħda. Dan l-eżerċizzju spiss inaqqas dashboard minfuħ bin-nofs f'ħabta waħda, għaliex ħafna mill-espansjoni tinġabar minn metriki li ħadd ma qatt neħħa aktar milli minn metriki li xi ħadd żied deliberatament għal raġuni li għadha valida.

2. **Liema mill-metriki tagħna jintużaw b'mod dijanjostiku, u liema bil-kwiet saru evalwattivi?** Metrika mibnija biex tifhem limitu tas-sistema tista' tiżżerżaq biex tintuża biex tikklassifika timijiet jew individwi mingħajr ma ħadd jiddeċiedi dan apposta, ta' spiss permezz ta' kumment kaswali f'laqgħa ta' reviżjoni li jsir drawwa. Malli jseħħ dak it-tiżżerżiq, in-numru jieqaf milli jkun affidabbli, għax in-nies issa għandhom raġuni biex jagħmluh jidher tajjeb minflok jagħmluh preċiż. Semmi l-użu maħsub ta' kull metrika bil-miktub u ċċekkja l-prattika attwali kontrih.

3. **X'mhux qed inkejlu għaliex diffiċli biex tiġi strumentata, u x'qed tiswielna dik il-lakuna?** L-aktar punti għomja perikolużi huma dawk li qatt ma jidħlu fuq dashboard preċiżament għaliex jirreżistu kejl faċli: l-attrit tad-dipendenzi bejn it-timijiet, l-erożjoni tal-għarfien istituzzjonali, jew l-akkumulazzjoni kwieta ta' soluzzjonijiet temporanji fraġli. Ġib lista ta' affarijiet li kulħadd jinkwieta dwarhom privatament iżda ħadd ma jsegwi, u kun onest dwar għaliex.

4. **Kieku neħħejna din il-metrika għada, min kien jinduna, u x'kien jitlef?** Metrika li ħadd ma jonqosha hija metrika li mhix tinforma ebda deċiżjoni. Din il-mistoqsija tiżvela tiles tal-vanità li jgħixu biss bl-inerzja. Għal organizzazzjoni kbira b'għexieren ta' dashboards tat-timijiet, din id-dixxiplina tat-tneħħija hija importanti daqs id-dixxiplina li żżid metriki ġodda fl-ewwel lok.

5. **Kemm tiswa tassew kull metrika fuq id-dashboard tagħna biex tiġi prodotta u miżmuma, inkluż il-ħin tal-inġinerija wara l-istrumentazzjoni?** Il-metriki mhumiex b'xejn. Il-pipelines, id-dashboards, u l-ħin tar-reviżjoni mqatta' jiddiskutu numru kollha jġorru spiża rikorrenti li hija faċli li tiġi sottovalutata għaliex hija mqassma fuq ħafna kompiti żgħar minflok linja waħda viżibbli. Ġib l-isforz attwali tal-istrumentazzjoni u l-manutenzjoni tiegħek u kejjlu kontra l-valur tad-deċiżjoni mill-mistoqsija 1.

6. **Fejn sar il-kejl sostituzzjoni għall-ġudizzju, u fejn sar il-ġudizzju sostituzzjoni għall-kejl?** Iż-żewġ modi ta' falliment huma reali. Tim li jesternalizza kull deċiżjoni lil dashboard jitlef il-ġudizzju kuntestwali li jaqbad dak li n-numru jaqbeż; tim li jinjora d-data disponibbli favur l-aktar vuċi qawwija fil-kamra jirrepeti l-problema stess li biha jiftaħ dan is-suġġett. L-għan huwa metriki li jinformaw il-ġudizzju, mhux metriki li jieħdu postu.

## Perspettiva skont is-settur

**Startup.** B'ħafna ftit inġiniera, ħafna minn dak li dan is-suġġett iwissi kontrih, in-niżla lejn użu evalwattiv, punti għomja, minfuħa tad-dashboard, huwa faċli biex jiġi evitat sempliċement għax kulħadd jitkellem kuljum. Ir-riskju huwa l-oppost: li tinqabeż il-kejl għal kollox għax iħoss bħal spiża ġenerali li t-tim ma jistax jaffordja. Agħżel tnejn jew tlieta mistoqsijiet f'forma ta' deċiżjoni (qed nikkonsenjaw malajr biżżejjed, il-kwalità qed iżżomm) u strumenta dawk biss.

**Negozju żgħir.** Mingħajr pjattaforma jew tim tad-data dedikat, ibbaża fuq dak li l-għodod eżistenti tiegħek diġà jirrapportaw minflok ma tibni strumentazzjoni apposta. Dashboard ta' proċessur tal-ħlasijiet, il-metriki tar-rispons ta' għodda tal-appoġġ, u l-istorja tal-bini tal-fornitur CI tiegħek normalment ikopru d-deċiżjonijiet l-aktar importanti. Reżisti t-tentazzjoni li tixtri pjattaforma ddedikata ta' analitika tal-inġinerija qabel ma turi li se taġixxi fuq dak li tgħidlek.

**Intrapriża.** Ir-riskju ewlieni huwa metriki li bil-kwiet jiċċaqalqu minn dijanjostiċi għal użu evalwattiv hekk kif jitla'. fil-livelli tal-maniġment, u dashboards li jikbru b'akkumulazzjoni għax ħadd ma għandu x-xogħol li jaqtagħhom. Il-governanza (suġġett 1.4) mhix fakultattiva f'din l-iskala. Standardizza d-definizzjonijiet fl-unitajiet tan-negozju, u ibni reviżjoni regolari ta' rtirar fil-programm tal-metriki nnifsu.

**Gvern.** Il-metriki hawn ta' spiss iġorru piż statutorju jew baġitarju, li jgħolli kemm il-valur li jinkisbu tajjeb kif ukoll l-ispiża li jinkisbu ħażin. Numru rrappurtat lil leġiżlatura jew korp ta' sorveljanza jeħtieġ metodoloġija dokumentata, definizzjoni stabbli matul il-perjodi ta' rappurtar, u onestà dwar il-limitazzjonijiet tiegħu. Ittratta "bħalissa ma nkejlux dan" bħala tweġiba li tista' tkun trid tiddefendi, mhux nuqqas privat biex taħbi.

## Eżempji

**Intrapriża.** L-organizzazzjoni tal-inġinerija ta' kumpanija globali tal-assigurazzjoni kienet kibret għal aktar minn sittin tim scrum, kull wieħed bid-dashboard informali tiegħu, l-ebda wieħed komparabbli ma' ieħor. Il-mexxejja ma setgħux iwieġbu mistoqsija bażika: liema minn għaxar investimenti strateġiċi tal-pjattaforma qed tassew tagħti softwer aktar mgħaġġel. Is-soluzzjoni ma kinitx aktar metriki, kienet inqas, aħjar: l-organizzazzjoni definiet qalba maqsuma, immexxija mid-deċiżjoni, ta' metriki DORA (suġġett 2.10) ikkalkulati bl-istess mod kullimkien mill-istess data tal-pipeline, irtirat erbgħin dashboard speċifiku għat-timijiet, u fl-aħħar setgħet tqabbel l-oqsma tal-investiment fuq bażi komuni fi żmien żewġ kwarti.

**Gvern.** It-tim tas-servizz diġitali ta' aġenzija nazzjonali tat-taxxa kien intalab minn kumitat ta' sorveljanza juri r-redditu fuq programm ta' modernizzazzjoni b'ħafna snin. Il-metriki eżistenti tat-tim kienu kompletament interni u bbażati fuq l-attività: story points lesti, sprints magħluqa. Xejn minn dan ma wieġeb il-mistoqsija attwali tal-kumitat. It-tim bena sett żgħir ta' metriki ta' riżultati minflok, il-ħin medjan biex tissolva problema ta' sottomissjoni ta' ċittadin, ir-rata ta' adozzjoni tal-kanal diġitali, u r-rata ta' difetti li ħarbu fis-sistema l-ġdida, u rrapporta dawk kull kwart b'metodoloġija dokumentata. Il-mistoqsijiet tal-kumitat inbidlu minn "ipprova li qed taħdem" għal "kif nirreplikaw dan fl-aġenzija li jmiss," li huwa r-riżultat li sett ta' metriki magħżul tajjeb huwa suppost jipproduċi.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq kejl deliberat huwa l-kwalità tad-deċiżjoni. Organizzazzjoni li tista' tgħid, b'evidenza, "il-lead time tagħna tjieb b'30% wara l-investiment fil-pjattaforma" tista' tiddefendi dak l-investiment, tirrepeti dak li ħadem, u twaqqaf dak li ma ħadimx. Organizzazzjoni li tiddependi fuq l-anekdoti ma tistax tagħmel xejn minn dan b'fiduċja, u tispiċċa terġa' tilliġa l-istess argumenti f'kull ċiklu baġitarju għax ħadd ma jista' jirreferi għal numru li ż-żewġ nofsijiet jafdaw.

L-ispiża tal-kejl mhijiex id-dashboard. Hija d-dixxiplina kontinwa: l-istrumentazzjoni, il-manutenzjoni tad-definizzjonijiet, u t-tqattigħ perjodiku li jirrakkomanda dan is-suġġett. Dak l-ispiża totali tas-sjieda hija reali iżda modesta meta mqabbla mal-ispiża tal-alternattiva, li hija organizzazzjoni kbira li tieħu deċiżjonijiet teknoloġiċi ta' miljuni abbażi ta' min argumenta bl-aktar mod konvinċenti fil-kamra. Ir-redditu fuq programm ta' metriki mhuwiex il-metriki nfushom; huwa d-deċiżjonijiet li saru aħjar minħabba fihom.

## Anti-mudelli u nases

- **Tkejjel kollox li l-għodda tesporta:** tbiddel dashboard f'storbju u tistieden manipulazzjoni fuq wiċċ enormi mingħajr valur ta' deċiżjoni korrispondenti.
- **Metriki mingħajr deċiżjoni msemmija:** dekorazzjoni li tiswa sforz ta' manutenzjoni u ma tgħid xejn li jista' jiġi mħaddem lil ħadd.
- **Tiżżerżiq kwiet minn użu dijanjostiku għal evalwattiv:** l-aktar mod mgħaġġel biex teqred il-fiduċja f'numru.
- **Tittratta metrika bħala fatt minflok ipoteżi:** proxy li kien sew sentejn ilu jista' jkun ħażin illum, u ħadd ma jiċċekkja.
- **Tħawwad l-assenza ta' numru ħażin mal-preżenza ta' wieħed tajjeb:** metrika li qatt ma tħares lejha ma tistax tgħidlek li xi ħaġa hi ħażina.
- **Tibni kapaċità ta' kejl qabel ma tiddeċiedi x'se tiddeċiedi:** strumentazzjoni li tfittex mistoqsija tkun ħela ta' ħin reali tal-inġinerija.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-metriki, jekk jeżistu xejn, huma ad hoc, personali għal min bnahom, u ħadd ma jista' jgħid liema deċiżjoni jinformaw.
- **Livell 2, Żvilupp (Develop):** Sett bażiku ta' metriki jeżisti għal xi timijiet, l-aktar ikkupjat minn qafas jew mid-defaults ta' għodda, mingħajr rabta ċara lura ma' deċiżjoni.
- **Livell 3, Standardizzazzjoni (Standardize):** Kull metrika segwita għandha skop dokumentat u klassifikazzjoni espliċita dijanjostika-kontra-evalwattiva, applikata b'mod konsistenti fl-organizzazzjoni.
- **Livell 4, Ġestjoni (Manage):** Il-metriki jiġu riveduti fuq ritmu fiss kontra d-deċiżjonijiet li jinformaw; il-metriki li jieqfu jaqilgħu l-ħobż tagħhom jiġu rtirati, u s-sett kollu jitkejjel għall-ispiża kif ukoll għall-valur.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Il-kejl huwa kapaċità ħajja: l-organizzazzjoni b'mod rutinarju tidentifika l-punti għomja tagħha stess, tittestja jekk il-proxies tagħha għadhom isegwu r-realtà, u tittratta l-programm tal-metriki nnifsu bħala xi ħaġa li tittejjeb, mhux biss iżomm.

## Ideat għad-diskussjoni

1. Liema metrika fuq id-dashboard tagħna kienet tkun l-aktar diffiċli biex niġġustifikaw li żżomm jekk nintalbu llum?
2. Liema deċiżjoni ħadna fl-aħħar kwart bl-użu ta' metrika, minflok opinjoni?
3. Fejn fl-organizzazzjoni tagħna metrika dijanjostika saret bil-kwiet evalwattiva?
4. Minn x'inkunu nibżgħu li nkejlu, u għaliex?
5. Kieku l-programm tal-metriki tagħna jisparixxi għada, liema deċiżjonijiet kienu jmorru għall-agħar?

## Punti ewlenin

- Il-kejl jeżisti biex jaqdi **deċiżjonijiet**, mhux biex jeżisti għalih innifsu; metrika mingħajr deċiżjoni mehmuża hija dekorazzjoni.
- Żomm l-użu **dijanjostiku** separat mill-użu **evalwattiv**, bil-miktub, u oqgħod attent għal tiżżerżiq kwiet bejniethom.
- Ittratta kull metrika bħala **ipoteżi** dwar dak li tirrappreżenta, mhux fatt stabbilit, u reġa' żur dik l-ipoteżi fuq ritmu.
- Is-skiet, li tagħżel li ma tkejjilx xi ħaġa, huwa stess deċiżjoni b'konsegwenzi; agħmel il-punti għomja viżibbli minflok ma tħallihom jibqgħu inviżibbli b'default.
- L-ispiża totali ta' programm ta' metriki hija reali; kejjilha b'mod espliċitu kontra l-valur tad-deċiżjoni li kull metrika tipprovdi.

## Referenzi u qari addizzjonali

- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (il-bażi tar-riċerka għall-kejl tal-inġinerija bbażat fuq ir-riżultati).
- *How to Measure Anything*, minn Douglas W. Hubbard (qafas ġenerali biex tikkwantifika affarijiet li jidhru li ma jistgħux jitkejlu).
- *Measuring and Managing Performance in Organizations*, minn Robert D. Austin (l-analiżi fundamentali tad-disfunzjoni li l-kejl jista' jintroduċi f'organizzazzjoni).
- *Thinking, Fast and Slow*, minn Daniel Kahneman (il-preġudizzji konjittivi li jagħmlu l-ġudizzju mhux megħjun sostitut mhux affidabbli għall-kejl).
- Il-programm DevOps Research and Assessment (DORA) ta' Google, [dora.dev](https://dora.dev/) (ir-riċerka kontinwa State of DevOps li fuqha jibbaża dan il-ktieb matul il-ktieb kollu).
