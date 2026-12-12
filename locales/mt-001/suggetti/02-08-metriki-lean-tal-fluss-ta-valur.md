# 2.8 Metriki Lean tal-fluss ta' valur

## Ħarsa ġenerali u motivazzjoni

Kull metrika li din il-parti kopriet s'issa, ħin tal-fluss, tagħbija tal-fluss, cycle time, użu, tiġi minn għodda ħafna eqdem: il-ħames kejl bażi tal-mappjar klassiku tal-fluss ta' valur **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)**, żviluppat f'Toyota u ġeneralizzat fil-manifattura, fl-operazzjonijiet, u fil-konsenja tas-servizzi ħafna qabel ma s-softwer adottahom. **Lead time (LT)** huwa l-ħin totali tal-arloġġ minn meta x-xogħol jintalab sa meta jiġi kkonsenjat. **Ħin tal-proċess (PT)** huwa l-ħin attwali bl-idejn imqatta' jaħdem fuq unità waħda. **Cycle time (CT)** huwa l-ħin medju meħtieġ biex titlesta node jew fażi waħda fi ħdan il-fluss. **Persentaġġ komplut u eżatt (%C/A)** huwa l-persentaġġ ta' unitajiet li tim downstream jista' jipproċessa mingħajr bżonn ta' xogħol mill-ġdid. **Takt time** huwa l-ħin massimu aċċettabbli biex titlesta unità biex taqbel b'mod nadif mad-domanda tal-klijent.

Dan is-suġġett jeżisti għax l-inġinerija tas-softwer ma ivventatx dawn l-ideat, issellfithom, u s-sellief xi drabi użat l-istess kliem għal affarijiet ftit differenti. Il-cycle time ta' dan il-ktieb stess (suġġett 2.6) ikejjel l-istadji tal-inġinerija ta' bidla speċifikament, kodifikazzjoni, reviżjoni, test, deploy, filwaqt li l-CT klassiku tal-Lean huwa l-"ħin medju għal kull node" aktar ġenerali applikat għal kwalunkwe proċess. Il-ħin tal-fluss (suġġett 2.4) huwa l-isem ta' dan il-ktieb għal dak li l-Lean isejjaħ lead time. Li tkun taf il-mappjar huwa importanti għax qarrej li jiġi minn sfond ta' Lean Six Sigma, komuni fil-manifattura, il-loġistika, il-kura tas-saħħa, u l-operazzjonijiet tal-gvern, se juża dawn it-termini eżatti bit-tifsiriet oriġinali tagħhom, u tim tas-softwer li ma jitkellimx l-istess lingwa jiċċaħħad minn pont faċli u bbażat fuq l-evidenza lejn kollegi barra l-inġinerija.

Għal timijiet kbar, il-%C/A hija l-metrika l-inqas użata ta' dan is-suġġett. Taqbad xi ħaġa li l-metriki tal-fluss tas-suġġetti 2.3 u 2.4 ma jaqbdux: kemm minn dak li stadju jipproduċi huwa attwalment użabbli mill-istadju li jmiss mingħajr ma jintbagħat lura. Miġbur fuq fluss ta' valur b'ħafna stadji, kunċett li l-manifattura tisejjaħ **rolled throughput yield**, il-%C/A tiżvela kif ix-xogħol mill-ġdid jiżdied b'mod inviżibbli fuq iċ-ċedimenti, mudell li l-organizzazzjonijiet tal-intrapriża b'pipelines twal u b'ħafna timijiet u l-programmi tal-gvern b'bibien multipli ta' approvazzjoni huma partikolarment suxxettibbli għalih u rarament ikejlu direttament.

## Prinċipji ewlenin

- **Dawn il-ħames metriki jippredatjaw is-softwer u jiġeneralizzaw lil hinn minnu.** Huma l-vokabularju komuni li parti interessata mħarrġa fil-Lean Six Sigma, komuni fl-intrapriżi kbar u fl-operazzjonijiet tal-gvern, diġà titkellem bi fluwenza.
- **Il-kollużjoni tat-terminoloġija hija reali u tixraq li tissemma b'mod espliċitu.** Il-cycle time ta' dan il-ktieb (suġġett 2.6) u l-CT klassiku tal-Lean huma relatati iżda mhux identiċi; iddokumenta l-mappjar sabiex il-konversazzjonijiet interfunzjonali ma jitkellmux bil-kwiet minn fuq xulxin.
- **Il-%C/A trid tinġabar fuq kull stadju, mhux tiġi mkejla darba fl-aħħar.** Xogħol mill-ġdid introdott kmieni fi fluss u maqbud tard huwa inviżibbli għal metrika mkejla biss fil-konsenja finali.
- **Takt time jerġa' jifformula l-ippjanar tal-kapaċità madwar id-domanda, mhux l-isforz.** Il-mistoqsija tinbidel minn "kemm nistgħu mmorru malajr" għal "kemm għandna bżonn immorru malajr," li tgħaqqad direttament mal-użu (suġġett 2.7) u mat-tagħbija tal-fluss (suġġett 2.4).
- **Dawn huma metriki dijanjostiċi, mhux metriki tal-vanità.** Kull waħda teżisti biex twieġeb mistoqsija operattiva speċifika, mhux biex tipproduċi numru impressjonanti għal dashboard.

## Rakkomandazzjonijiet

### Immappja l-fluss ta' valur tiegħek bil-ħames metriki Lean qabel ma tadotta qafas speċifiku għas-softwer

Ikkalkula l-lead time, il-ħin tal-proċess, il-cycle time, il-%C/A, u t-takt time għal kampjun rappreżentattiv ta' xogħol li jiċċaqlaq fil-fluss ta' valur tiegħek qabel ma tqiegħed il-metriki tal-Flow Framework stess (suġġetti 2.3 u 2.4) fuqhom. Dan jagħtik linja bażi li kwalunkwe parti interessata litterata fil-Lean Six Sigma tista' tifhem immedjatament, u ta' spiss iġib fil-wiċċ l-istess dominanza tal-ħin tal-istennija li s-suġġett 2.5 jiddeskrivi, espressa f'vokabularju li jippredata u jgħix aktar minn kwalunkwe qafas partikolari tas-softwer.

### Ġabar il-persentaġġ komplut u eżatt b'mod multiplikattiv fuq kull stadju

Ikkejjel il-%C/A f'kull stadju individwalment, imbagħad immultiplika l-persentaġġi tal-livell tal-istadju flimkien biex tikseb ir-rolled throughput yield tal-fluss ta' valur. Tliet stadji li kull wieħed jaħdem individwalment f'90% komplut u eżatt jiżdiedu għal madwar 73% b'mod ġenerali, numru li ma jixbah l-ebda rapport ta' stadju singolu u normalment huwa l-aktar onest. Dan il-kalkolu wieħed huwa l-aktar mod mgħaġġel biex tiżvela kemm xogħol mill-ġdid pipeline b'ħafna stadji qed tassorbi ġenwinament.

### Issettja t-takt time b'mod espliċitu minn data reali tad-domanda tal-klijenti, mhux mill-kapaċità

Ikkalkula t-takt time bħala ħin tax-xogħol disponibbli diviż bid-domanda tal-klijenti matul dak il-perjodu, deliberatament indipendenti minn kemm jiġri li t-tim tiegħek jista' jaħdem malajr illum. Qabbel il-ħin tal-proċess u l-cycle time imkejla tiegħek ma' dan in-numru: ħin tal-proċess kumdu taħt it-takt time jindika slack b'saħħtu, filwaqt li cycle time li jaqbeż it-takt time huwa evidenza konkreta u kkwantifikata ta' nuqqas ta' kapaċità, mhux biss sensazzjoni li l-affarijiet qed jonqsu.

### Iddokumenta l-mappjar bejn it-termini Lean u l-vokabularju ta' dan il-ktieb stess

Fejn l-organizzazzjoni tiegħek diġà tmexxi programm Lean Six Sigma barra s-softwer, jew fejn l-inġinerija tirrapporta lil mexxejja fluwenti f'dak il-vokabularju, ikteb il-mappjar b'mod espliċitu fil-karta tal-metriki tiegħek (suġġett 1.4): il-ħin tal-fluss ta' dan il-ktieb huwa l-lead time tal-Lean, il-cycle time ta' dan il-ktieb (suġġett 2.6) huwa applikazzjoni speċifika tas-CT aktar ġenerali tal-Lean, u l-ħin attiv ta' dan il-ktieb (suġġett 2.5) huwa l-ħin tal-proċess tal-Lean. Dan id-dokument wieħed jipprevjeni argument rikorrenti u ta' valur baxx dwar ta' min in-numri huma "reali."

### Uża l-%C/A bħala garanzija maġenb il-veloċità tal-fluss, mhux bħala sostitut għaliha

Qabbel ir-rolled throughput yield mal-veloċità tal-fluss (suġġett 2.3) bl-istess mod li dan il-ktieb iqabbel kull metrika ta' veloċità ma' garanzija ta' stabbiltà. Għadd ta' elementi li jitla' b'%C/A mgħobbija li tinżel ifisser li l-fluss ta' valur qed jikkonsenja aktar unitajiet li dejjem aktar jeħtieġu xogħol mill-ġdid aktar tard, eżattament it-tip ta' mudell ta' veloċità-mingħajr-kwalità li s-suġġett 1.2 iwissi kull familja ta' metriki biex tipproteġi kontrih.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Metriki klassiċi Lean biss (LT, PT, CT, %C/A, takt time) | Vokabularju universali; jaħdem fuq timijiet tas-softwer u mhux tas-softwer bl-istess mod | Mhux speċifiku għas-softwer; jeħtieġ traduzzjoni għal stadji speċifiċi tal-inġinerija |
| Metriki tal-Flow Framework biss (suġġetti 2.3, 2.4) | Mibni apposta għal flussi ta' valur tas-softwer u viżibbiltà tat-tip ta' element | Mhux familjari għal partijiet interessati mħarrġa fil-Lean Six Sigma barra l-inġinerija |
| It-tnejn, b'mappjar espliċitu dokumentat | Jitkellem iż-żewġ vokabularji; l-aktar pont b'saħħtu interfunzjonali | Jeħtieġ id-dixxiplina bil-quddiem li tikteb il-mappjar u żżommu kurrenti |
| %C/A imkejla biss fil-konsenja finali | Sempliċi, numru wieħed | Taħbi x-xogħol mill-ġdid introdott u maqbud aktar kmieni fil-fluss |

It-tensjoni ċentrali hija **universalità kontra speċifiċità**. Il-metriki klassiċi Lean huma leġibbli immedjatament għal kull min għandu esperjenza fil-manifattura, fl-operazzjonijiet, jew fis-Six Sigma, iżda ma ġewx iddisinjati bl-istadji speċifiċi tas-softwer f'moħħhom, reviżjoni tal-kodiċi, ittestjar awtomatizzat, approvazzjoni tad-deployment. Solvi t-tensjoni billi tuża l-metriki Lean bħala l-vokabularju bażi maqsum għal konversazzjonijiet interfunzjonali u eżekuttivi, u l-metriki proprji tal-Flow Framework (suġġetti 2.3 u 2.4) għax-xogħol dijanjostiku speċifiku għas-softwer li t-timijiet tal-inġinerija jagħmlu ta' kuljum.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Nistgħu nikkalkulaw il-ħames metriki klassiċi Lean għall-fluss ta' valur tagħna llum, jew għandna biss xi wħud minnhom?** Il-biċċa l-kbira tat-timijiet tas-softwer għandhom ekwivalenti tal-ħin tal-fluss u tal-cycle time iżda qatt ma kkalkulaw il-ħin tal-proċess, il-%C/A, jew it-takt time b'mod espliċitu. Identifika liema mill-ħamsa huma tassew nieqsa qabel ma tassumi li l-lakuna hija żgħira.

2. **Qatt ġabarna l-%C/A fuq kull stadju tal-fluss ta' valur tagħna, jew qisnieha biss fil-konsenja finali?** Kejl wieħed fl-aħħar tal-fluss jaħbi eżattament ix-xogħol mill-ġdid kumulattiv li l-kalkolu tar-rolled throughput yield ta' dan is-suġġett huwa mfassal biex jiżvela. Ipprova l-kalkolu tal-għoti ta' fuq b'data reali.

3. **Nafu t-takt time tagħna, ikkalkulat mid-domanda attwali tal-klijenti, u kif il-cycle time imkejjel tagħna jqabbel miegħu?** Il-biċċa l-kbira tat-timijiet qatt ma għamlu dan it-tqabbil espliċitu, li jfisser li l-konversazzjonijiet dwar il-kapaċità jibqgħu aneddotali aktar milli kkwantifikati.

4. **Jekk parti interessata mħarrġa fil-Lean Six Sigma minn barra l-inġinerija tistaqsi dwar il-cycle time tagħna, inkunu kunfidenti li qed nifhmu l-istess ħaġa li huma jifhmu?** Il-cycle time ta' dan il-ktieb (suġġett 2.6) u s-CT klassiku tal-Lean huma relatati iżda mhux identiċi. Iddiskuti jekk dik id-distinzjoni qatt ikkawżat nuqqas ta' qbil reali fl-organizzazzjoni tiegħek.

5. **Ir-rolled throughput yield tagħna qatt kien b'mod sinifikanti aktar baxx minn %C/A irrappurtata minn kwalunkwe stadju wieħed?** Jekk qatt ma kkalkulajt il-ġabra, iddiskuti x'tistenna ssib u mbagħad iċċekkjaha kontra data reali.

6. **L-organizzazzjoni tagħna diġà qed tmexxi programm Lean jew Six Sigma barra s-softwer li nistgħu nallinjaw magħha minflok ma nżommu vokabularju separat u skonnettjat?** Ħafna intrapriżi u aġenziji tal-gvern diġà għandhom din l-infrastruttura; iċċekkja jekk l-inġinerija qatt ikkonnettjatx magħha attwalment.

## Perspettiva skont is-settur

**Startup.** Mappjar sħiħ Lean tal-fluss ta' valur rarament jixraq iċ-ċerimonja f'din l-iskala, iżda t-takt time jixraq li jinftiehem b'mod informali: li tkun taf bejn wieħed u ieħor kemm jeħtieġ li jimxi malajr it-tim biex jaqbel mad-domanda reali tal-klijenti, aktar milli ritmu intern arbitrarju, jipprevjeni kemm li tibni kapaċità żżejjed kmieni wisq kif ukoll li tibniha inqas milli suppost ladarba jaslu t-tkabbir.

**Negozju żgħir.** Il-%C/A hija l-aktar utli immedjatament mill-ħames metriki hawn, peress li twieġeb direttament "kemm minn dak li nikkonsenjaw jeħtieġ li jerġa' jsir," mistoqsija li s-sidien u t-timijiet żgħar iħossuha b'mod akut mingħajr dejjem ikollhom numru marbut magħha. Segwiha b'mod informali għall-proċess jew tnejn kritiċi tiegħek qabel ma tinvesti f'xi ħaġa aktar elaborata.

**Intrapriża.** Hawn fejn il-vokabularju klassiku tal-Lean jaqla' l-ħobż tiegħu, għax l-intrapriżi kbar ħafna drabi diġà jmexxu programm Lean Six Sigma fl-operazzjonijiet, f'diviżjonijiet qrib il-manifattura, jew fis-servizzi maqsuma, u inġinerija li titkellem l-istess lingwa tikseb pont immedjat u kredibbli lejn dawk il-funzjonijiet aktar milli jkollha bżonn tiġġustifika sett separat ta' metriki tas-softwer biss mill-bidu.

**Gvern.** L-aġenziji tal-gvern, speċjalment dawk b'għeruq fil-funzjonijiet regolatorji, qrib il-manifattura, jew tal-loġistika, ta' spiss għandhom mandati eżistenti tal-Lean jew tat-titjib tal-proċess. Li tiffoormula l-fluss ta' valur ta' servizz diġitali bl-istess termini klassiċi, lead time, ħin tal-proċess, %C/A, takt time, li l-uffiċċju tat-titjib tal-proċess ta' aġenzija diġà juża spiss huwa l-aktar mod mgħaġġel biex tiżgura appoġġ istituzzjonali ġenwin għal sforz ta' modernizzazzjoni tas-softwer.

## Eżempji

**Intrapriża.** Id-diviżjoni interna tas-softwer ta' kumpanija tal-manifattura kienet ilha tissieħeb għal snin biex il-metriki tal-inġinerija tagħha jittieħdu bis-serjetà minn tim ta' mexxejja tal-operazzjonijiet fluwenti fil-Lean Six Sigma mill-art tal-fabbrika. Li ttrattat il-pipeline tal-konsenja tad-diviżjoni mill-ġdid bl-użu tal-istess ħames metriki klassiċi, billi tikkalkula l-lead time, il-ħin tal-proċess, il-cycle time, il-%C/A, u t-takt time għall-fluss ta' valur tas-softwer tagħha, għamlet in-numri tad-diviżjoni leġibbli għall-mexxejja tal-operazzjonijiet għall-ewwel darba. Kalkolu tar-rolled throughput yield fuq l-erba' stadji tal-pipeline żvela %C/A attwali ta' 61%, ferm taħt in-numru ta' kwalunkwe stadju individwali, li sar il-bażi tal-evidenza għal inizjattiva ta' tnaqqis tax-xogħol mill-ġdid li l-mexxejja tal-operazzjonijiet iffinanzjaw fl-istess kwart.

**Gvern.** It-tim tal-permessi diġitali ta' dipartiment tat-trasport ta' stat, li kien jirrapporta lil aġenzija b'uffiċċju ta' titjib tal-proċess Lean li ilu jeżisti, qatt ma kien involva dak l-uffiċċju għax il-metriki tiegħu stess użaw lingwa speċifika għas-softwer li l-uffiċċju ma kienx jagħraf. Wara li ttraduċa l-fluss ta' valur tal-permessi f'lead time, ħin tal-proċess, u %C/A, l-uffiċċju tat-titjib tal-proċess identifika li l-limitazzjoni attwali tat-tim ma kinitx il-veloċità tal-inġinerija iżda stadju downstream ta' reviżjoni legali li kien qed jaħdem ferm taħt it-takt time effettiv tiegħu stess relattivament għad-domanda għall-permessi, sejba li l-uffiċċju kien mgħammar biex jaġixxi fuqha immedjatament għax kienet imfassla f'termini familjari.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq l-adozzjoni tal-vokabularju klassiku tal-Lean maġenb il-metriki speċifiċi għas-softwer ta' dan il-ktieb huwa pont kredibbli u immedjat lejn l-għarfien espert u l-finanzjament tat-titjib tal-proċess li ta' spiss diġà jeżistu x'imkien ieħor f'organizzazzjoni kbira. L-eżempju tal-kumpanija tal-manifattura hawn fuq, li żgura finanzjament għat-tnaqqis tax-xogħol mill-ġdid fl-istess kwart li t-tfassil mill-ġdid għamel il-każ leġibbli, huwa l-mudell li l-approċċ ta' dan is-suġġett b'mod affidabbli jipproduċi: l-għarfien ma kienx ġdid, iżda l-vokabularju li għamlu azzjonabbli għall-udjenza t-tajba kien.

L-ispiża totali tas-sjieda hija baxxa: dawn il-ħames metriki ma jeħtieġu l-ebda strumentazzjoni ġdida lil hinn minn dak li s-suġġetti 2.4 sa 2.6 diġà jiġbru, flimkien ma' klassifikazzjoni tax-xogħol mill-ġdid għall-%C/A li normalment hija żieda sempliċi mat-traċċar eżistenti tad-difetti u tal-flow items (suġġett 2.2). L-investiment ewlieni huwa t-traduzzjoni, li tiktteb il-mappjar bejn it-termini ta' dan il-ktieb u dawk klassiċi tal-Lean, li tħallas għaliha nfisha l-ewwel darba li tipprevjeni nuqqas ta' fehim interfunzjonali.

## Anti-mudelli u nases

- **Tkejjel il-%C/A biss fil-konsenja finali:** il-vettur ta' manipulazzjoni fil-qalba ta' dan is-suġġett. Tim jista' jirrapporta %C/A għolja fl-istadju finali waqt li stadji aktar bikrin bil-kwiet jipproduċu xogħol mill-ġdid li jiġi rranġat qabel ma ħadd ikejlu, u jagħmel il-fluss ta' valur kollu jidher aktar b'saħħtu milli huwa. Il-garanzija hija li tiġbor il-%C/A b'mod multiplikattiv fuq kull stadju, il-kalkolu tar-rolled throughput yield, u li perjodikament tawditja d-definizzjoni ta' kull stadju ta' "komplut u eżatt" sabiex ma tistax tiddejjaq bil-kwiet maż-żmien.
- **Tassumi li l-cycle time ta' dan il-ktieb u s-CT klassiku tal-Lean jfissru eżattament l-istess ħaġa:** jipproduċi konfużjoni interfunzjonali reali meta ż-żewġ vokabularji jiltaqgħu mingħajr mappjar dokumentat.
- **Tissettja t-takt time mill-kapaċità kurrenti minflok mid-domanda reali tal-klijenti:** iċċaħħad l-iskop tal-metrika, li huwa li tiżvela lakuna bejn id-domanda u l-kapaċità, mhux li tikkonferma kwalunkwe ritmu li diġà jeżisti.
- **Tittratta l-metriki klassiċi Lean bħala skaduti ladarba jiġi adottat qafas speċifiku għas-softwer:** tarmi pont kredibbli u ibbażat fuq l-evidenza lejn l-għarfien espert tat-titjib tal-proċess li jista' diġà jeżisti fl-organizzazzjoni.
- **Tinjora programm eżistenti ta' Lean Six Sigma x'imkien ieħor fl-organizzazzjoni:** titlef finanzjament, għarfien espert, u kredibbiltà istituzzjonali li t-tfassil mill-ġdid tal-metriki tal-konsenja f'lingwa maqsuma jista' jiftaħ.
- **Tirrapporta l-%C/A mingħajr ma tqabbilha mal-veloċità tal-fluss:** tħalli numru ta' throughput li jitla' jaħbi rata ta' xogħol mill-ġdid li tinżel, l-istess lakuna ta' garanzija li dan il-ktieb iwissi kontriha matul il-ktieb kollu.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** L-ebda waħda mill-ħames metriki klassiċi Lean ma tiġi kkalkulata; il-konsenja tiġi diskussa mingħajr referenza għal lead time, ħin tal-proċess, jew %C/A.
- **Livell 2, Żvilupp (Develop):** Il-lead time u l-cycle time jiġu segwiti b'mod informali, iżda l-ħin tal-proċess, il-%C/A, u t-takt time ma jiġux ikkalkulati, u ma jeżisti l-ebda mappjar għall-vokabularju ta' dan il-ktieb.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-ħames metriki klassiċi jiġu kkalkulati b'mod konsistenti, u l-mappjar għall-vokabularju tal-fluss u tal-cycle time ta' dan il-ktieb huwa dokumentat f'karta tal-metriki maqsuma.
- **Livell 4, Ġestjoni (Manage):** Ir-rolled throughput yield jiġi kkalkulat fuq kull stadju tal-fluss ta' valur, u t-takt time jitqabbel mal-cycle time imkejjel biex jikkwantifika l-lakuni tal-kapaċità b'mod espliċitu.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni qabbdet il-metriki tal-konsenja tas-softwer tagħha ma' programm eżistenti Lean jew Six Sigma x'imkien ieħor fin-negozju, u tista' tindika deċiżjonijiet speċifiċi ta' investiment jew proċess magħmula għax il-vokabularju maqsum għamel għarfien azzjonabbli għal udjenza mhux tal-inġinerija.

## Ideat għad-diskussjoni

1. Nistgħu nikkalkulaw il-lead time, il-ħin tal-proċess, il-cycle time, il-%C/A, u t-takt time għall-fluss ta' valur tagħna llum?
2. X'tkun ir-rolled throughput yield tagħna kieku immultiplikajna l-%C/A ta' kull stadju flimkien?
3. L-organizzazzjoni tagħna diġà tmexxi programm Lean jew Six Sigma li qatt ma qabbadna l-metriki tal-inġinerija miegħu?
4. Kif jitqabbel il-cycle time imkejjel tagħna mat-takt time tagħna, ikkalkulat mid-domanda reali tal-klijenti?

## Punti ewlenin

- Il-ħames metriki klassiċi Lean, **lead time, ħin tal-proċess, cycle time, persentaġġ komplut u eżatt, u takt time**, jippredatjaw is-softwer u jibqgħu l-vokabularju komuni tal-partijiet interessati mħarrġa fil-Lean Six Sigma.
- **Il-ħin tal-fluss u l-cycle time ta' dan il-ktieb jimmappjaw fuq, iżda mhumiex identiċi għal,** lead time u CT klassiku tal-Lean; iddokumenta l-mappjar b'mod espliċitu biex tevita konfużjoni interfunzjonali.
- Il-vettur ċentrali ta' manipulazzjoni tas-suġġett huwa **li tkejjel il-%C/A biss fil-konsenja finali**; il-garanzija hija li tiġbor b'mod multiplikattiv fuq kull stadju bħala rolled throughput yield.
- **Takt time jerġa' jifformula l-kapaċità madwar id-domanda reali tal-klijenti**, mhux ir-ritmu eżistenti, u jgħaqqad direttament mal-użu (suġġett 2.7) u mat-tagħbija tal-fluss (suġġett 2.4).
- Li tifformula mill-ġdid il-konsenja tas-softwer f'termini klassiċi Lean spiss huwa l-aktar mod mgħaġġel biex tikkonnettja ma' **għarfien espert u finanzjament eżistenti tat-titjib tal-proċess** diġà preżenti f'organizzazzjoni kbira.

## Referenzi u qari addizzjonali

- Rother, Mike, u John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., u Daniel T. Jones. *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, u Daniel Roos. *The Machine That Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill, 2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988.
