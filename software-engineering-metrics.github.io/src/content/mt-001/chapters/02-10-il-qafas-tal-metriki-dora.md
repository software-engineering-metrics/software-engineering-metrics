# 2.10 Il-qafas tal-metriki DORA

## Ħarsa ġenerali u motivazzjoni

Il-**[metriki DORA](https://dora.dev/guides/dora-metrics/)** ġejjin mill-programm ta' [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment, sforz ta' riċerka ta' ħafna snin, ippubblikat aktar tard bħala l-ktieb *Accelerate* minn Nicole Forsgren, Jez Humble, u Gene Kim, li għamel stħarriġ fuq għexieren ta' eluf ta' professjonisti tal-inġinerija biex isib liema prattiki tal-konsenja jikkorrelataw mal-prestazzjoni organizzattiva. Ir-riżultat kien erba' metriki, f'żewġ pari: il-frekwenza tad-deployment u l-lead time għall-bidliet ikejlu l-veloċità; ir-rata tal-falliment tal-bidliet u l-ħin ta' rkupru minn deployment falluta, ta' spiss imqassar bħala mean time to recovery (MTTR), ikejlu l-istabbiltà. Is-sejba tar-riċerka li għamlet il-qafas sinifikanti kienet li l-aqwa prestaturi kienu mgħaġġla u stabbli simultanjament, li kkontradixxiet l-assunzjoni li l-veloċità u s-sigurtà jiġu skambjati ma' xulxin, u dik is-sejba għadha l-aktar eżempju ċar ta' xogħol li għandu dan il-ktieb tal-prinċipju tat-tqabbil tal-garanziji tas-suġġett 1.2: metrika ta' veloċità b'inċentiv, imqabbla ma' garanzija ta' stabbiltà, hija dak li l-organizzazzjonijiet bl-aħjar prestazzjoni fil-fatt jagħmlu.

Dan il-ktieb ikopri DORA fl-aħħar f'din il-parti, deliberatament, aktar milli bħala l-qafas organizzattiv tal-parti. Dik il-pożizzjoni mhix ċaħda tar-riċerka, li tibqa' ġenwinament rigoruża u tixraq li tintuża. Tirrifletti limitazzjoni speċifika u reali: DORA tkejjel kemm malajr u kemm b'mod sigur tiċċaqlaq pipeline, iżda hija siekta dwar dak li qed jiċċaqlaq permezz tal-pipeline. Tim jista' jippostja numri DORA eċċellenti waqt li l-output attwali tiegħu bil-kwiet żerżaq lejn xogħol mill-ġdid tad-difetti jew iffama d-dejn tekniku u x-xogħol tas-sigurtà mill-kapaċità, mudell li l-Flow Framework tas-suġġetti 2.1 sa 2.4 huwa mibni speċifikament biex joħroġ u DORA ma tistax tara. Uża DORA kif jippreżentaha dan is-suġġett: kejl ta' referenza vvalidat tajjeb u aktar dejjaq tal-mekkaniżmi tal-pipeline, mhux l-istampa kollha tas-saħħa tal-konsenja.

Għal timijiet kbar, il-valur ġenwin li fadal ta' DORA huwa l-komparabbiltà. Metrika kkalkulata b'mod konsistenti minn data tal-pipeline u tal-inċidenti tħalli lil organizzazzjoni tqabbel il-kapaċità tal-konsenja fuq ħafna timijiet li jaħdmu f'dominji differenti mingħajr il-problema ta' tuffieħ-kontra-larinġ li tbati minnha l-biċċa l-kbira tat-tqabbil bejn it-timijiet. L-organizzazzjonijiet tal-intrapriża xorta jużawha biex jipprijoritizzaw l-investiment tal-pjattaforma; l-organizzazzjonijiet tal-gvern xorta jużawha biex juru, b'evidenza, li programm ta' modernizzazzjoni tejjeb b'mod li jitkejjel il-mekkaniżmi tal-konsenja. Ittratta dan bħala x-xogħol xieraq u limitat ta' DORA, u uża s-suġġetti tal-Flow Framework aktar kmieni f'din il-parti għall-mistoqsija usa' dwar jekk l-affarijiet it-tajba qed jiġu kkonsenjati xejn.

## Prinċipji ewlenin

- **DORA tkejjel il-pipeline, mhux il-valur li jgħaddi minnha.** Is-suġġett 2.1 jisma din il-lakuna direttament; uża d-distribuzzjoni tal-fluss (suġġett 2.3) biex tara dak li DORA ma tistax.
- **Il-veloċità u l-istabbiltà jitkejlu flimkien, qatt separatament.** Dashboard infurmat minn DORA mingħajr iż-żewġ nofsijiet mhux verament qed juża l-qafas.
- **Il-konsistenza tad-definizzjoni hija aktar importanti mill-ġħadd mhux ipproċessat.** Tim li jmur minn prestazzjoni "medja" għal "għolja" fuq metrika definita b'mod konsistenti huwa sinjal reali; tqabbil ta' żewġ timijiet ikkalkulati b'mod differenti mhuwiex.
- **DORA tkejjel is-sistema, mhux l-individwi.** L-applikazzjoni ta' dawn il-metriki għal inġiniera individwali tkisser il-bażi statistika tal-qafas u tistieden eżattament il-manipulazzjoni li s-suġġett 1.2 iwissi kontriha.
- **Ir-erba' metriki kollha huma proxies, mhux għanijiet.** Jikkorrelataw mal-prestazzjoni organizzattiva; li timxi wara n-numru nnifsu, maqtugħ minn titjib ġenwin tal-konsenja, tfeġġ l-iskop tal-qafas.

## Rakkomandazzjonijiet

### Strumenta l-frekwenza tad-deployment mill-pipeline, billi tgħodd biss ir-rilaxxi tal-produzzjoni

**Frekwenza tad-deployment** tkejjel kemm-il darba tim jirrilaxxa b'suċċess għall-produzzjoni. Għodd biss deployments ta' suċċess tal-produzzjoni, strumentati awtomatikament minn data tal-pipeline CI/CD, qatt awtorapportati. Oqgħod attent speċifikament għall-manipulazzjoni ta' sostituzzjoni, li taqsam bidla sinifikanti waħda f'diversi deploys trivjali purament biex iżżid l-għadd, billi tsegwi d-daqs tad-deploy flimkien mal-frekwenza: daqs medju li qed jiċkien ħdejn għadd li qed jitla' huwa l-aktar sinjal ċar li dan qed iseħħ.

### Strumenta l-lead time għall-bidliet mill-ewwel commit sal-produzzjoni

**Lead time għall-bidliet** ikejjel il-ħin mill-ewwel commit ta' bidla fil-kodiċi sad-deployment tagħha b'suċċess fil-produzzjoni. Irrapporta kemm il-medjan kif ukoll persentili għoli, mhux biss medja, skont il-gwida tas-suġġett 1.6 dwar data mgħawġa bbażata fuq il-ħin, u oqgħod attent għat-tiżżerżiq tad-definizzjoni f'kull tarf, li jħares in-numru mingħajr ebda titjib ġenwin.

### Iddefinixxi r-rata tal-falliment tal-bidliet bil-miktub qabel ma tqabbel bejn it-timijiet

**Rata tal-falliment tal-bidliet** tkejjel il-persentaġġ ta' deployments li jikkawżaw falliment li jeħtieġ rimedju, rollback, hotfix, jew inċident. Din hija l-aktar diffiċli mill-erba' biex tiġi definita b'mod konsistenti, għax "falliment" mhux ovvjament oġġettiv. Ikkonkorda definizzjoni miktuba qabel ma tqabbel it-timijiet; mingħajrha, tqabbil apparentement ġust jista' jqarraq ħafna. Oqgħod attent għal titjib suspettożament mgħaġġel mingħajr bidla fil-proċess sottostanti warajh, l-aktar sinjal ċar ta' manipulazzjoni tad-definizzjoni aktar milli progress ġenwin.

### Ikkejjel il-ħin ta' rkupru mid-detezzjoni, mhux mill-avveniment tad-deploy

**Ħin ta' rkupru minn deployment falluta** ikejjel kemm jieħu żmien biex jiġi restawrat is-servizz ladarba deployment jikkawża falliment. Ibda l-arloġġ fid-detezzjoni, mhux fl-avveniment tad-deploy innifsu, sabiex in-numru jirrifletti dewmien ġenwin ta' rkupru aktar milli lakuna fil-monitoraġġ. Investi speċifikament f'kapaċità awtomatizzata ta' rollback, l-aktar lieva komuni biex titjieb din il-metrika ġenwinament aktar milli billi tiddikjara inċident solvut qabel iż-żmien.

### Uża l-metriki tal-fluss, mhux DORA, biex tiddijanjostika għaliex numru ċċaqlaq

Meta metrika DORA tinbidel, l-erba' numri waħedhom rarament jispjegaw għaliex. Uża d-dekompożizzjoni tal-cycle time (suġġett 2.6), it-tagħbija tal-fluss (suġġett 2.4), u d-distribuzzjoni tal-fluss (suġġett 2.3) bħala t-tabaq dijanjostiku taħt in-numri tas-sommarju ta' DORA, u qatt tuża metrika DORA f'reviżjoni tal-prestazzjoni individwali, l-aktar użu ħażin dannuż li għalih huwa espost dan il-qafas.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Il-qafas sħiħ DORA, l-erba' metriki mqabbla | Ivvalidat mir-riċerka, jirreżisti l-manipulazzjoni permezz tat-tqabbil, jippermetti tqabbil ġust bejn it-timijiet | Siekta dwar x'tip ta' valur qed jiġi kkonsenjat; teħtieġ il-Flow Framework maġenbha għal dik l-istampa |
| DORA bħala l-uniku sett organizzattiv ta' metriki ta' din il-parti | Sempliċi, familjari għall-biċċa l-kbira tal-mexxejja tal-inġinerija | Jaqbeż il-mistoqsija tat-taħlita tal-valur għal kollox, ir-raġuni ta' dan il-ktieb biex jiddeprijoritizzaha hawn |
| DORA flimkien mal-Flow Framework | Il-mekkaniżmi tal-pipeline u t-taħlita tal-valur it-tnejn viżibbli | Jeħtieġ iż-żamma ta' żewġ vokabularji ta' metriki minflok wieħed |
| DORA applikata fil-livell individwali | Iħoss direttament azzjonabbli għal xi maniġers | Ikisser il-validità statistika tal-qafas; espożizzjoni qawwija għal-liġi ta' Goodhart |

It-tensjoni ċentrali hija **rigoru mekkaniku kontra leġibbiltà tan-negozju**. L-erba' metriki ta' DORA huma ddefiniti b'mod preċiż u vvalidati mir-riċerka, li jagħmilhom eċċellenti biex iqabblu l-prestazzjoni tal-pipeline fost it-timijiet, iżda dik il-preċiżjoni stess hija ristretta b'mod dejjaq għall-pipeline nnifisha u ma tgħid xejn dwar jekk ix-xogħol it-tajjeb qed jgħaddi minnha. Solvi t-tensjoni billi żżomm DORA bħala saff ta' referenza għas-saħħa tal-pipeline, il-post xieraq tas-suġġett 2.10 fl-istruttura ta' dan il-ktieb, waqt li tuża s-suġġetti tal-Flow Framework aktar kmieni f'din il-parti għall-mistoqsija tat-taħlita tal-valur li tħares lejn in-negozju, aktar milli tipprova tagħmel DORA twieġeb mistoqsija li qatt ma ġiet iddisinjata għaliha.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Qed nistrumentaw l-erba' metriki DORA kollha mill-pipeline, jew xi wħud minnhom huma stimi awtorapportati?** Qafas mibni fuq kejl oġġettiv u vvalidat mir-riċerka jitlef ħafna mill-valur tiegħu fil-mument li numru jsir l-aħjar tbassir. Awditja s-sors attwali tad-data ta' kull metrika (suġġett 1.5).

2. **It-timijiet kollha li nqabblu bl-użu tal-metriki DORA jaqsmu l-istess definizzjonijiet ta' deployment, bidla, u falliment?** Tqabbil bejn timijiet bl-użu ta' definizzjonijiet differenti mhuwiex verament tqabbil, u jista' jipproduċi ġudizzji inġusti dwar il-prestazzjoni relattiva.

3. **Xi ħadd fl-organizzazzjoni tagħna qatt uża metrika DORA f'reviżjoni tal-prestazzjoni individwali, formalment jew b'mod informali?** Dan huwa l-aktar użu ħażin dannuż tal-qafas u ta' spiss iseħħ bil-kwiet. Staqsi direttament u kun lest għal tweġiba skomda iżda meħtieġa.

4. **In-numri DORA tagħna jistgħu jkunu eċċellenti waqt li d-distribuzzjoni tal-fluss tagħna (suġġett 2.3) bil-kwiet żerżqet lejn ix-xogħol mill-ġdid jew 'il bogħod mill-features?** Din hija preċiżament il-lakuna li DORA waħedha ma tistax tara. Iġbed iż-żewġ settijiet ta' numri flimkien u ċċekkja jekk jgħidux storja konsistenti.

5. **Meta waħda mill-metriki DORA tagħna tiċċaqlaq, għandna d-dijanjostiċi tal-metriki tal-fluss biex nispjegaw għaliex?** Numru DORA waħdu jgħidlek li xi ħaġa nbidlet, mhux x'inhi. Iċċekkja jekk it-timijiet tiegħek jistgħux iwieġbu "għaliex żdied il-lead time dan ix-xahar" b'data, jew biss b'ispekulazzjoni.

6. **Kif kienu jinbidlu l-erba' numri DORA tagħna kieku ppruvajna deliberatament nimmanipulaw kull wieħed, u konna nindunaw?** Għaddi mill-frekwenza tad-deployment, il-lead time, ir-rata tal-falliment tal-bidliet, u l-ħin ta' rkupru wieħed wieħed, l-applikazzjoni prattika tad-dixxiplina ċentrali tas-suġġett 1.2 għal dan il-qafas speċifiku.

## Perspettiva skont is-settur

**Startup.** Il-metriki tal-veloċità ta' DORA normalment jiġu b'mod naturali għal tim żgħir li diġà qed jagħmel deployments frekwenti; id-dixxiplina aktar diffiċli hija li tistrumenta r-rata tal-falliment tal-bidliet u l-ħin ta' rkupru onestament minflok ma tassumi stabbiltà għax xejn ma nkiser ħażin s'issa. It-tqabbil ta' DORA anke ma' qasma informali tal-flow items (suġġett 2.2) kmieni jevita li tibni sens falz ta' saħħa tal-konsenja madwar il-veloċità tal-pipeline biss.

**Negozju żgħir.** Il-biċċa l-kbira tal-pjattaformi moderni CI/CD u tal-kontroll tal-verżjonijiet jesportaw data tal-frekwenza tad-deployment u tal-lead time b'konfigurazzjoni minima; li torbot id-deploys mal-inċidenti għar-rata tal-falliment tal-bidliet tipikament teħtieġ aktar sforz manwali. Ibda bit-tnejn metriki tal-veloċità u żid traċċar tal-istabbiltà malli jeżisti reġistru informali tal-inċidenti biex torbot miegħu.

**Intrapriża.** L-akbar valur li fadal ta' DORA f'din l-iskala huwa tqabbil ġust u konsistenti bejn it-timijiet għal deċiżjonijiet ta' investiment tal-pjattaforma. Standardizza d-definizzjonijiet fl-organizzazzjoni kollha (suġġett 1.4), awtomatizza l-istrumentazzjoni ċentralment, u qabbel kull rapport DORA ma' veduta tad-distribuzzjoni tal-fluss sabiex il-mexxejja jaraw kemm il-veloċità tal-pipeline kif ukoll it-taħlita tal-valur flimkien, mhux waħda mingħajr l-oħra.

**Gvern.** Il-metriki DORA xorta jagħtu lil programm ta' modernizzazzjoni mod difendibbli u msaħħaħ mir-riċerka biex juri titjib fil-mekkaniżmi tal-konsenja lill-korpi ta' sorveljanza. Irrapporta l-erba' metriki kollha flimkien, qatt billi tagħżel in-nofs li jipprella, u qabbilhom mad-distribuzzjoni tal-fluss sabiex ir-rapport iwieġeb ukoll il-mistoqsija aktar diffiċli u aktar importanti ta' x'qed tikkonsenja attwalment il-pipeline aktar mgħaġġla.

## Eżempji

**Intrapriża.** Il-programm ta' modernizzazzjoni tal-pjattaforma ta' kumpanija kbira tat-telekomunikazzjoni strumenta l-erba' metriki DORA kollha b'mod konsistenti fuq erbgħin tim tal-prodott u wera moviment ġenwin minn faxxi ta' prestatur baxx għal prestatur għoli matul tmintax-il xahar, frekwenza tad-deployment 'il fuq madwar għaxar darbiet, lead time 'l isfel minn ġimgħat għal jiem, rata tal-falliment tal-bidliet miżmuma ċatta. Membru tal-bord, fir-reviżjoni tal-preżentazzjoni, staqsa mistoqsija li n-numri DORA waħedhom ma setgħux iwieġbu: kemm minn dik il-konsenja aktar mgħaġġla kien valur ġdid tal-klijenti kontra xogħol mill-ġdid. L-organizzazzjoni tal-inġinerija ma kellha l-ebda tweġiba sakemm adottat klassifikazzjoni tal-flow items fil-kwart ta' wara, li wriet li x-xogħol tal-features fil-fatt kien naqas bħala sehem tal-output totali anke hekk kif in-numri tal-veloċità ta' DORA tjiebu, sejba li biddlet il-prijoritajiet tal-programm għas-sena ta' wara.

**Gvern.** L-uffiċċju tal-modernizzazzjoni tal-IT ta' gvern ta' stat adotta l-metriki DORA bħala kondizzjoni tal-kuntratt biex iqabbel il-kapaċità tal-konsenja ta' diversi timijiet kompetituri tal-fornituri, użu effettiv tal-komparabbiltà tal-qafas. Il-frekwenza għolja tad-deployment ta' fornitur wieħed intweriet, ladarba r-rata tal-falliment tal-bidliet ġiet meħtieġa maġenbha, li tikkorrelata ma' rata ta' falliment kważi tliet darbiet ogħla minn dik tal-pari tiegħu, informazzjoni li infurmat direttament id-deċiżjoni tal-uffiċċju dwar it-tiġdid tal-kuntratt. L-uffiċċju aktar tard żied rekwiżit ta' distribuzzjoni tal-fluss mal-istess kuntratti wara li skopra li l-fornitur bl-aqwa numri DORA kien ukoll dak li qatta' l-iżgħar sehem tal-kapaċità fuq ix-xogħol ta' rimedju tas-sigurtà li l-kuntratt kien jeħtieġ speċifikament.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq l-adozzjoni ta' DORA tajjeb, fl-ambitu xieraq tagħha, huwa tweġiba difendibbli u bbażata fuq l-evidenza għal "il-pipeline tal-konsenja tagħna qed issir aktar mgħaġġla u aktar sigura," li tibqa' waħda mill-mistoqsijiet l-aktar trattabbli fl-inġinerija biex tiġi mweġba b'fiduċja. Dik it-tweġiba tiġġustifika l-investiment fil-pjattaforma u fl-għodda b'numri reali, u tħalli lill-mexxejja jqabblu investimenti kompetituri fuq bażi ġusta u konsistenti, eżattament kif dejjem għamlet.

L-ispiża totali tas-sjieda hija x-xogħol ta' integrazzjoni li torbot l-avvenimenti tad-deploy mar-rekords tal-inċidenti għar-rata tal-falliment tal-bidliet u l-ħin ta' rkupru, mhux trivjali fuq pajsaġġ kbir u eteroġenju tal-għodod. L-ispiża addizzjonali li tqabbel DORA mas-suġġetti tal-Flow Framework aktar kmieni f'din il-parti hija relattivament żgħira, peress li l-klassifikazzjoni tal-flow items hija konvenzjoni ta' rappurtar fuq ix-xogħol eżistenti, mhux sistema parallela ta' kejl, u r-redditu, li taqbad eżattament il-punt għomja tat-taħlita tal-valur li l-eżempju tat-telekomunikazzjoni hawn fuq juri, jaqbel ħafna ma' dak l-investiment addizzjonali modest.

## Anti-mudelli u nases

- **Tittratta DORA bħala l-istampa kollha tas-saħħa tal-konsenja:** il-vettur ta' manipulazzjoni li l-pożizzjoni ta' dan is-suġġett hija mfassla biex tikkontrolla. Organizzazzjoni tista' tippreżenta numri DORA ġenwinament eċċellenti, deployments mgħaġġla, frekwenti, u stabbli, waqt li l-valur attwali kkonsenjat tagħha bil-kwiet żerżaq lejn xogħol mill-ġdid jew 'il bogħod mill-features, u l-erba' metriki ta' DORA waħedhom qatt ma jiżvelaw dak it-tiżżerżiq għax qatt ma ġew iddisinjati biex ikejluh. Il-garanzija hija li tqabbel kull rapport DORA ma' distribuzzjoni tal-fluss (suġġett 2.3), sabiex pipeline mgħaġġla u stabbli li tikkonsenja t-taħlita żbaljata ta' xogħol tkun viżibbli aktar milli titħawwad ma' saħħa ġenwina tal-konsenja.
- **Tirrapporta biss in-nofs tal-veloċità ta' DORA:** tfeġġ is-sejba ċentrali tal-qafas li l-veloċità u l-istabbiltà jiċċaqalqu flimkien fil-prestaturi għoljin.
- **Tuża metriki DORA f'reviżjonijiet tal-prestazzjoni individwali:** tkisser il-validità statistika tal-qafas u tistieden manipulazzjoni qawwija.
- **Tqabbel timijiet b'definizzjonijiet inkonsistenti:** tipproduċi tqabbil li jidher ġust iżda mhux.
- **Numri DORA awtorapportati minflok strumentati mill-pipeline:** jintroduċi eżattament il-preġudizzju li l-qafas ġie mfassal biex jelimina.
- **Tittratta DORA bħala dijanjostika aktar milli sommarju:** iħalli tim ma jistax jispjega għaliex numru ċċaqlaq mingħajr it-tabaq tal-metriki tal-fluss taħtu.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-metriki DORA, jekk jiġu segwiti xejn, huma awtorapportati, definiti b'mod inkonsistenti, u qatt mhumiex imqabbla ma' data tal-fluss.
- **Livell 2, Żvilupp (Develop):** Xi timijiet jistrumentaw DORA mill-pipeline, iżda d-definizzjonijiet ivarjaw u ma hemm l-ebda korrispondent tad-distribuzzjoni tal-fluss biex jiċċekkja kontrih.
- **Livell 3, Standardizzazzjoni (Standardize):** L-erba' metriki DORA kollha huma strumentati b'mod konsistenti minn data tal-pipeline u tal-inċidenti, b'definizzjonijiet maqsuma, u jintwerew b'mod rutinarju maġenb id-distribuzzjoni tal-fluss.
- **Livell 4, Ġestjoni (Manage):** DORA u l-metriki tal-fluss jiġu riveduti flimkien bħala tqabbil standard f'kull livell tal-organizzazzjoni, u DORA qatt ma tintuża għal evalwazzjoni individwali.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tista' tindika każijiet speċifiċi fejn id-distribuzzjoni tal-fluss qabdet problema ta' taħlita tal-valur li numri DORA eċċellenti waħedhom kienu xammru, u tuża ż-żewġ oqfsa deliberatament għall-mistoqsijiet distinti li kull wieħed iwieġeb.

## Ideat għad-diskussjoni

1. Fejn l-erba' metriki DORA tagħna bħalissa jqiegħdu lilna fuq l-ispettru tal-livelli tal-prestazzjoni, onestament?
2. In-numri DORA tagħna jistgħu jidhru eċċellenti waqt li d-distribuzzjoni tal-fluss tagħna bil-kwiet żerżqet? Qatt iċċekkjajna?
3. Xi ħadd qatt uża numru DORA biex jiġġudika individwu, anke b'mod informali?
4. Kieku kompetitur ippubblika n-numri DORA tiegħu, tagħna jitqabblu favorevolment, u dak it-tqabbil attwalment kien jgħidilna min qed jikkonsenja aktar valur reali?

## Punti ewlenin

- L-erba' metriki ta' DORA, **frekwenza tad-deployment, lead time, rata tal-falliment tal-bidliet, u ħin ta' rkupru**, iqabblu l-veloċità mal-istabbiltà bid-disinn u jibqgħu ġenwinament ivvalidati mir-riċerka.
- Dan il-ktieb iqiegħed DORA **l-aħħar f'din il-parti** għax tkejjel il-pipeline, mhux il-valur li jgħaddi minnha; qabbilha mad-distribuzzjoni tal-fluss (suġġett 2.3) għal stampa aktar sħiħa.
- Il-vettur ċentrali ta' manipulazzjoni tas-suġġett huwa **li tħawwad numri DORA eċċellenti mas-saħħa kompluta tal-konsenja**; il-garanzija hija li dejjem tirrapporta DORA maġenb id-distribuzzjoni tal-fluss.
- **Qatt tuża metriki DORA f'reviżjonijiet tal-prestazzjoni individwali**; il-validità tal-qafas tiddependi minn kejl fil-livell tas-sistema, mhux individwali.
- Uża **l-metriki tal-fluss bħala t-tabaq dijanjostiku** taħt in-numri tas-sommarju ta' DORA meta waħda minnhom tiċċaqlaq.

## Referenzi u qari addizzjonali

- Forsgren, Nicole, Jez Humble, u Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. Programm DevOps Research and Assessment. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, u George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, u John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
