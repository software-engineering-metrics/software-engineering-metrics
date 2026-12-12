# 2.1 Il-Flow Framework

## Ħarsa ġenerali u motivazzjoni

Il-**Flow Framework** huwa mudell maniġerjali u strutturali maħluq minn Mik Kersten u ppubblikat fil-ktieb tiegħu tal-2018 *Project to Product*. Jeżisti biex iwieġeb mistoqsija li l-metriki puri tal-pipeline ma jistgħux iwieġbu: mhux biss kemm malajr u kemm b'mod sigur jiċċaqlaq il-kodiċi mill-commit għall-produzzjoni, iżda x'tip ta' valur qed jgħaddi mill-pipeline xejn, u jekk dik it-taħlita tirriflettix l-istrateġija attwali tan-negozju. Il-qafas jittratta l-konsenja tas-softwer bħala **[fluss ta' valur (value stream)](https://en.wikipedia.org/wiki/Value_stream)**, is-sekwenza minn tarf sa tarf ta' attivitajiet li tbiddel idea f'valur li klijent jirċievi, billi jissellef direttament mit-tradizzjoni tal-mappjar tal-fluss ta' valur tal-manifattura lean.

Dan il-ktieb juża l-Flow Framework bħala l-istruttura organizzattiva tal-Parti 2. Is-suġġett 2.2 jintroduċi l-erba' flow items tiegħu, is-suġġetti 2.3 u 2.4 jintroduċu l-ħames metriki tal-fluss tiegħu, is-suġġett 2.8 isegwi dawk il-metriki lura għall-oriġini tagħhom fil-mappjar klassiku Lean tal-fluss ta' valur, u s-suġġett 2.10 ikopri l-metriki DORA bħala qafas ta' referenza aktar dejjaq, iffukat fuq il-pipeline, li din il-parti m'għadhiex tmexxi miegħu. Din hija għażla deliberata, mhux ċaħda tar-riċerka ta' DORA. DORA tkejjel it-throughput u l-istabbiltà tas-sistema b'rigoru statistiku ġenwin, iżda hija siekta dwar il-mistoqsija li mexxej tan-negozju jikkura minnha l-aktar: minn kollox li l-organizzazzjoni tal-inġinerija kkonsenjat dan il-kwart, kemm minnu kien valur ġdid għall-klijent, u kemm ġie kkunsmat bil-kwiet mit-tiswija tad-difetti, il-ġestjoni tar-riskju, jew il-ħlas tad-dejn. Il-Flow Framework jeżisti speċifikament biex jagħmel dik it-taħlita viżibbli.

Għal timijiet kbar, din id-distinzjoni mhix akkademika. Organizzazzjoni tal-pjattaforma li tmexxi għexieren ta' flussi ta' valur tista' jkollha numri DORA eċċellenti, deployments mgħaġġla, frekwenti, u stabbli, waqt li l-output attwali tal-prodott tagħha jkun żerżaq bil-kwiet lejn xogħol ta' manutenzjoni kważi pur, mudell inviżibbli għal dashboard li jkejjel biss il-mekkaniżmi tal-pipeline. L-organizzazzjonijiet tal-intrapriża u tal-gvern, li jridu jiġġustifikaw l-investiment fl-inġinerija lill-partijiet interessati li jaħsbu f'termini tan-negozju, mhux tal-pipeline, jeħtieġu vokabularju li jgħaqqad l-attività tal-konsenja mal-intenzjoni strateġika. Dan huwa dak li jipprovdi dan il-qafas.

## Prinċipji ewlenin

- **Il-fluss ta' valur huwa l-unità tal-kejl, mhux tim jew pipeline.** Jestendi minn bżonn tal-klijent jew tan-negozju sar-riżultat ikkonsenjat, billi jaqsam kwalunkwe konfini ta' tim li x-xogħol tassew jaqsam.
- **Il-flow items jagħmlu l-"x'" viżibbli, mhux biss il-"kemm malajr."** L-erba' kategoriji tas-suġġett 2.2, features, difetti, riskji, u dejn, jibdlu deċiżjoni ta' prijoritizzazzjoni impliċita f'waħda espliċita u li tista' titkejjel.
- **L-allokazzjoni tal-kapaċità fost il-flow items hija b'somma żero.** Aktar kapaċità mqatta' fuq tip ta' element tfisser inqas kapaċità disponibbli għall-oħrajn; il-qafas jagħmel dak il-kompromess viżibbli minflok ma jħallih impliċitu.
- **Il-ħames metriki tal-fluss iwieġbu mistoqsijiet tan-negozju, mhux biss tal-inġinerija.** Huma mfassla biex jiġu ppreżentati lil parti interessata mhux teknika, mhux iżommuhom ġewwa tim tal-inġinerija.
- **Il-ġestjoni tal-fluss ta' valur għandha tkun kontinwa, mhux eżerċizzju ta' mappjar darba.** Il-mapep statiċi tal-fluss ta' valur jiskadu; il-qafas huwa mibni biex jiġi strumentat mill-għodod li t-timijiet diġà jużaw.

## Rakkomandazzjonijiet

### Immappja l-fluss ta' valur tiegħek qabel ma tistrumenta xejn

Qabel ma tadotta kwalunkwe metrika tal-fluss, imxi fit-triq attwali li tieħu biċċa xogħol minn bżonn tan-negozju identifikat sa klijent li jirċievi valur, billi tisma kull stadju u kull ċediment bejn it-timijiet. Dan huwa l-eżerċizzju klassiku ta' [mappjar tal-fluss ta' valur (value stream mapping)](https://en.wikipedia.org/wiki/Value_stream_mapping), addattat mill-manifattura lean, u li taqbżu huwa l-aktar raġuni komuni għaliex adozzjoni tal-Flow Framework tipproduċi numri li ħadd ma jafda: metriki kkalkulati kontra proċess mhux eżaminat u mifhum informalment rarament jaqblu ma' dak li tassew qed jiġri.

### Qabbad il-metriki tal-fluss mal-għodod li t-timijiet tiegħek diġà jużaw

Il-Flow Framework huwa mibni għal ġestjoni kontinwa u awtomatizzata tal-fluss ta' valur, mhux eżerċizzju perjodiku manwali ta' mappjar. Integra t-traċċar tal-flow items direttament fl-għodod li minnhom diġà jgħaddi x-xogħol, Jira, Azure DevOps, GitHub, minflok ma tibni sistema parallela ta' traċċar li t-timijiet iridu jaġġornaw bl-id. L-istat ta' flow item għandu jaġġorna lilu nnifsu hekk kif jiċċaqlaq il-biljett jew il-pull request sottostanti, l-istess dixxiplina ta' strumentazzjoni-fuq-awtorapport li s-suġġett 1.5 jirrakkomanda għal kull metrika f'dan il-ktieb.

### Ippreżenta d-distribuzzjoni tal-fluss direttament lill-partijiet interessati tan-negozju, mhux biss lill-mexxejja tal-inġinerija

L-akbar opportunità mitlufa b'dan il-qafas hija li tittrattah bħala għodda interna tal-inġinerija. Id-distribuzzjoni tal-fluss, il-proporzjon ta' xogħol li jmur lejn features kontra difetti, riskju, u dejn (suġġett 2.3), hija mfassla speċifikament biex tkun konversazzjoni li jkollok mal-mexxejja tal-prodott u tan-negozju, għax tagħmel deċiżjoni ta' prijoritizzazzjoni impliċita, kemm kapaċità tmur lejn valur ġdid kontra li żżomm id-dwal mixgħulin, espliċita u negozjabbli minflok assunta.

### Ittratta l-erba' flow items bħala tassonomija ġenwina, mhux formalità

Ħtieġ li kull unità ta' xogħol tiġi kklassifikata f'eżattament wieħed mill-erba' tipi ta' flow item fl-intake, mhux retroattivament. Klassifikazzjoni applikata wara l-fatt, jew applikata b'mod laxk għax "bażikament hija feature," teroda l-valur kollu tat-tassonomija, għax il-punt kollu huwa rekord onest u konsistenti ta' fejn marret tassew il-kapaċità.

### Erġa' żur il-mappa tal-fluss ta' valur tiegħek meta tinbidel l-organizzazzjoni, mhux fuq skeda fissa

Mappa tal-fluss ta' valur tiskadi mal-mument li l-konfini tat-timijiet, l-għodod, jew il-prodott innifsu jinbidlu b'mod sinifikanti, mhux fuq ritmu annwali arbitrarju. Ittratta riorganizzazzjoni, migrazzjoni maġġuri tal-għodod, jew pivot sinifikanti tal-prodott bħala trigger biex terġa' timxi l-fluss ta' valur, għax metrika tal-fluss ikkalkulata kontra mappa skaduta bil-kwiet tkejjel il-ħaġa ħażina.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Metriki tal-pipeline biss (DORA, suġġett 2.10) | Sempliċi, ivvalidati tajjeb, rħas biex jiġu strumentati mid-data eżistenti CI/CD | Siekta dwar x'tip ta' valur qed jiġi kkonsenjat |
| Adozzjoni sħiħa tal-Flow Framework | Jgħaqqad il-konsenja mal-istrateġija tan-negozju; jagħmel it-taħlita tal-valur viżibbli u negozjabbli | Teħtieġ mappa onesta tal-fluss ta' valur u dixxiplina konsistenti ta' klassifikazzjoni tal-flow items |
| Mappjar statiku, darba, tal-fluss ta' valur | Rħis, mgħaġġel biex isir bħala eżerċizzju ta' workshop | Jiskadi malajr; jipproduċi snapshot, mhux metrika ħajja |
| Ġestjoni kontinwa, integrata mal-għodda, tal-fluss ta' valur | Data ħajja, dejjem kurrenti; tiskala fuq ħafna flussi ta' valur | Teħtieġ xogħol reali ta' integrazzjoni tal-għodod bil-quddiem |

It-tensjoni ċentrali hija **leġibbiltà tan-negozju kontra sforz ta' strumentazzjoni**. Il-metriki tal-pipeline huma rħas għax il-pipeline diġà tipproduċi d-data; il-metriki tal-fluss ta' valur jeħtieġu mappa onesta tal-proċess kollu u drawwa dixxiplinata ta' klassifikazzjoni fl-intake li l-metriki tal-pipeline qatt ma talbu. Solvi t-tensjoni billi tibda b'fluss ta' valur wieħed, mhux l-organizzazzjoni kollha f'daqqa, timmappjah kif suppost, u biss imbagħad tintegra t-traċċar tal-flow items fl-għodod eżistenti, minflok ma tipprova tnedija big-bang fuq kull tim simultanjament.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Nistgħu npinġu mappa eżatta tal-fluss ta' valur għall-aktar prodott importanti tagħna issa, jew nkunu qed nobżqu fuq diversi miċ-ċedimenti?** Il-biċċa l-kbira tal-organizzazzjonijiet qatt ma mxew dan it-triq minn tarf sa tarf fil-fatt. Ipprova l-eżerċizzju onestament u nnota kull post fejn il-grupp ma jaqbilx dwar x'qed jiġri tassew, għax dak id-diżaqbil huwa nnifsu dijanjostiku.

2. **Kieku kklassifikajna dak kollu li t-tim tagħna kkonsenja l-kwart li għadda f'features, difetti, riskju, u dejn, ir-riżultat kien jissorprendi lill-mexxejja tal-prodott tagħna?** Il-biċċa l-kbira tat-timijiet qatt ma għamlu din il-qasma espliċita, u t-tweġiba ta' spiss tiżvela piż ta' manutenzjoni jew problema ta' dejn li qabel kienet inviżibbli f'għadd sempliċi ta' "story points ikkonsenjati."

3. **Għandna mod ġenwin, integrat mal-għodda, biex insegwu l-flow items, jew dan jeħtieġ li xi ħadd jikklassifika u jerġa' jikklassifika x-xogħol bl-id?** Sistema manwali tiddeterjora malajr taħt tagħbija reali ta' xogħol; waħda integrata mal-għodda le. Evalwa onestament liema waħda int lest tassew li żżomm.

4. **Meta nbidlet l-aħħar darba l-mappa tal-fluss ta' valur tagħna, u aġġornajna l-metriki tagħna biex jirriflettu dan?** Ir-riorganizzazzjonijiet u l-migrazzjonijiet tal-għodod jinvalidaw bil-kwiet mappa tal-fluss ta' valur, u ftit organizzazzjonijiet jiftakru jerġgħu jżuruha meta jiġri dan.

5. **Il-metriki tal-fluss tagħna qatt jiġu ppreżentati direttament lil partijiet interessati tan-negozju jew tal-prodott, jew jibqgħu ġewwa l-inġinerija?** L-akbar vantaġġ tal-qafas fuq il-metriki tal-pipeline biss huwa eżattament din il-konversazzjoni, u li taqbżha tillimita ħafna mill-valur tal-qafas.

6. **X'jieħu biex xi ħadd jimmanipula l-klassifikazzjoni tal-flow items tagħna mingħajr ma jagħmel xejn diżonest fuq il-karta?** Għaddi minn kif tim taħt pressjoni ta' konsenja jista' bil-kwiet jerġa' jittikketta xogħol ta' dejn jew riskju bħala features biex jidher aktar produttiv, u iddiskuti jekk bħalissa konna nindunaw.

## Perspettiva skont is-settur

**Startup.** Mappa sħiħa tal-fluss ta' valur normalment hija żejda għal tim ta' ħames persuni fejn kulħadd diġà jaf il-proċess kollu bl-amment. Id-drawwa utli f'din l-iskala hija sempliċement li tisma l-erba' tipi ta' flow item b'leħen għoli fil-konversazzjonijiet tal-ippjanar, sabiex ix-xogħol tad-dejn u tar-riskju ma jisparixxux bil-kwiet mill-vista mal-ewwel li tersaq skadenza ta' feature.

**Negozju żgħir.** Adotta l-klassifikazzjoni tal-flow items ġewwa kwalunkwe għodda ħafifa ta' traċċar li diġà tuża, kolonna mittikkettata jew qasam personalizzat, minflok kwalunkwe prodott dedikat ta' ġestjoni tal-fluss ta' valur. Id-dixxiplina ta' klassifikazzjoni konsistenti hija ħafna aktar importanti mis-sofistikazzjoni tal-għodda warajha.

**Intrapriża.** Hawn fejn il-qafas jaqla' l-ħobż tiegħu, għax organizzazzjoni kbira li tmexxi għexieren ta' flussi ta' valur fuq ħafna linji ta' prodotti m'għandha l-ebda mod ieħor affidabbli biex tara, f'post wieħed, kif il-kapaċità tal-inġinerija qed tiġi allokata fil-fatt fost features, difetti, riskju, u dejn. Investi fl-integrazzjoni tal-għodda; l-alternattiva manwali ma tgħix il-kuntatt ma' skala reali.

**Gvern.** Id-distribuzzjoni tal-fluss tagħti lil organizzazzjoni tal-inġinerija tas-settur pubbliku tweġiba difendibbli, leġibbli għan-negozju għal "għaliex mhux qed jiġi kkonsenjat aktar funzjonalità ġdida," meta t-tweġiba onesta hija sehem dejjem jikber ta' kapaċità li jmur lejn rimedju tas-sigurtà jew dejn legaċi. Li tagħmel dak il-kompromess viżibbli u espliċitu, minflok ma tassorbi l-pressjoni bil-kwiet, spiss huwa l-aktar ħaġa utli li dan il-qafas joffri lil mexxej tat-teknoloġija tal-gvern.

## Eżempji

**Intrapriża.** Organizzazzjoni tal-pjattaforma tat-talbiet ta' kumpanija kbira tal-assigurazzjoni emmnet li kienet primarjament qed tikkonsenja features ġodda, abbażi tar-rapporti tal-veloċità tal-isprint tagħha. L-ewwel eżerċizzju ta' mappjar tal-fluss ta' valur u klassifikazzjoni tal-flow items żvela li x-xogħol tad-dejn u tar-riskju, ħafna minnu dejn tekniku mhux dokumentat minn sistema ċentrali ta' għaxar snin, fil-fatt ikkunsma qrib in-nofs tal-kapaċità totali tal-inġinerija, fatt li l-ebda rappurtar preċedenti ma ġab fid-dieher għax dak ix-xogħol dejjem kien miġbur taħt "kompiti tal-inġinerija" ġeneriċi. Il-preżentazzjoni ta' din il-qasma lill-kumitat eżekuttiv żgurat baġit dedikat tat-tnaqqis tad-dejn għall-ewwel darba fl-istorja tal-pjattaforma, minflok ma x-xogħol tad-dejn ikompli jikkompeti bil-kwiet kontra kull talba għal feature.

**Gvern.** Diviżjoni tas-servizzi diġitali ta' awtorità nazzjonali tat-taxxa użat il-mappjar tal-fluss ta' valur biex jiddijanjostika għaliex feature ewlenija għaċ-ċittadini kienet "fil-proċess" għal aktar minn sena minkejja t-tlestija kostanti tal-isprints. Il-mappa żvelat li l-fluss ta' valur fil-fatt kien jinfirex fuq ħames timijiet separati b'tliet ċediment li t-tabella organizzattiva ma kinitx tirrifletti, u l-klassifikazzjoni tal-flow items urriet li l-ħin attwali tal-inġinerija tal-feature kien frazzjoni żgħira tal-ħin totali tal-fluss tagħha, il-bqija kkunsmat minn dewmien taċ-ċedimenti bejn it-timijiet li l-ebda metrika ta' tim waħda ma setgħet tara. Id-diviżjoni ġiet strutturata mill-ġdid madwar il-fluss ta' valur minflok it-tabella organizzattiva għal dik il-linja speċifika tal-prodott, u naqqset il-ħin tal-fluss b'mod sostanzjali fi żmien żewġ kwarti.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq l-adozzjoni tal-Flow Framework huwa tweġiba difendibbli, leġibbli għan-negozju għal mistoqsija li l-metriki tal-pipeline ma jistgħux iwieġbu: il-kapaċità tal-inġinerija hija allokata kif jemmnu l-mexxejja li hija. L-eżempju tal-assigurazzjoni hawn fuq, li żvela qrib in-nofs tal-kapaċità sejra lejn xogħol ta' dejn li qabel kien inviżibbli, huwa mudell komuni ladarba organizzazzjoni tikklassifika x-xogħol tagħha b'mod onest, u dik il-viżibbiltà b'mod rutinarju tiftaħ investiment li talba vaga ta' "għandna bżonn aktar ħin għad-dejn tekniku" qatt ma setgħet.

L-ispiża totali tas-sjieda hija kkonċentrata f'żewġ postijiet: l-eżerċizzju inizjali tal-mappjar tal-fluss ta' valur, li jieħu ħin reali ta' faċilitazzjoni biex isir b'mod onest, u l-integrazzjoni tal-għodda meħtieġa biex iżżomm id-data tal-flow items kurrenti mingħajr manutenzjoni manwali. Iż-żewġ spejjeż huma darba jew ta' manutenzjoni baxxa ladarba jsiru tajjeb, li jagħmel il-qafas konsiderevolment irħas biex jinżamm milli biex jiġi adottat.

## Anti-mudelli u nases

- **Tittratta l-mappjar tal-fluss ta' valur bħala workshop darba, qatt ma jerġa' jiġi żjarat:** il-mappa tiskadi mal-mument li tinbidel l-organizzazzjoni, u metrika kkalkulata kontra mappa skaduta tkejjel il-ħaġa ħażina.
- **Tibni sistema parallela, miżmuma manwalment, ta' traċċar tal-flow items:** tiddeterjora malajr taħt tagħbija reali ta' xogħol; integra fl-għodod eżistenti minflok.
- **Tikklassifika l-flow items retroattivament aktar milli fl-intake:** il-vettur ta' manipulazzjoni fil-qalba ta' dan is-suġġett. Taħt pressjoni ta' konsenja, tim jista' bil-kwiet jerġa' jittikketta xogħol ta' dejn jew riskju bħala features wara l-fatt biex jidher aktar produttiv lill-partijiet interessati li jaraw biss it-tabella tad-distribuzzjoni tal-fluss, mingħajr ma ħadd qatt jieħu deċiżjoni espliċita u viżibbli biex jagħmel dan. Il-garanzija hija li tirrikjedi klassifikazzjoni fl-intake, qabel ma r-riżultat ikun magħruf, u li perjodikament tawditja kampjun ta' items klassifikati kontra dak li l-bidla sottostanti fil-fatt għamlet, l-istess dixxiplina ta' awditjar li s-suġġett 1.2 jitlob għal kull metrika f'dan il-ktieb.
- **Iżżomm il-metriki tal-fluss ġewwa l-inġinerija biss:** iċċaħħad il-qafas mill-vantaġġ ewlieni tiegħu, vokabularju maqsum mal-partijiet interessati tan-negozju.
- **Timmappja t-tabella organizzattiva minflok il-fluss ta' valur attwali:** taħbi ċ-ċedimenti bejn it-timijiet li ta' spiss huma l-akbar sors ta' dewmien.
- **Tadotta l-qafas fl-organizzazzjoni kollha qabel ma tivvalidah fuq fluss ta' valur wieħed:** tirriskja investiment kbir f'metriki li ħadd ma jafda għax il-mappa sottostanti qatt ma ġiet ikkonfermata bħala eżatta.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** L-ebda mappa tal-fluss ta' valur ma teżisti; ix-xogħol jiġi segwit bħala biljetti ġeneriċi mingħajr klassifikazzjoni tal-flow items.
- **Livell 2, Żvilupp (Develop):** Fluss ta' valur wieħed ġie mmappjat u l-flow items jiġu kklassifikati b'mod informali, iżda t-traċċar huwa manwali u applikat b'mod inkonsistenti.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-klassifikazzjoni tal-flow items hija integrata fl-għodod eżistenti u applikata b'mod konsistenti fl-intake fuq il-flussi ta' valur ewlenin.
- **Livell 4, Ġestjoni (Manage):** Id-distribuzzjoni tal-fluss tiġi riveduta regolarment mal-partijiet interessati tan-negozju, u l-mapep tal-fluss ta' valur jinżammu kurrenti b'mod attiv hekk kif tinbidel l-organizzazzjoni.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni tipposta l-investiment tal-inġinerija deliberatament fuq il-flussi ta' valur bl-użu tad-data tal-fluss, u tista' tindika deċiżjonijiet strateġiċi speċifiċi, baġit ta' tnaqqis tad-dejn, ristrutturar ta' tim, magħmula għax il-qafas għamel kompromess li qabel kien inviżibbli viżibbli.

## Ideat għad-diskussjoni

1. Nistgħu npinġu mappa eżatta tal-fluss ta' valur għall-prodott ewlieni tagħna llum, mingħajr ma nobżqu?
2. Liema persentaġġ tal-kapaċità tal-kwart li għadda klassifikazzjoni onesta tal-flow items kienet tiżvela li marret għad-dejn u r-riskju, kontra features?
3. Il-metriki tal-fluss tagħna bħalissa jilħqu lill-partijiet interessati tan-negozju, jew jibqgħu ġewwa l-inġinerija?
4. X'inhu l-akbar ċediment bejn it-timijiet fil-fluss ta' valur tagħna li t-tabella organizzattiva tagħna ma tirriflettix?

## Punti ewlenin

- Il-**Flow Framework**, mill-*Project to Product* ta' Mik Kersten, ikejjel x'tip ta' valur jiċċaqlaq permezz ta' pipeline tal-konsenja, mhux biss kemm taħdem malajr il-pipeline nnifisha.
- **Fluss ta' valur**, mhux tim jew pipeline, huwa l-unità tal-kejl tal-qafas, u l-mappjar tiegħu b'mod onest jiġi qabel ma tistrumenta xejn.
- **Klassifikazzjoni tal-flow items fl-intake, mhux wara l-fatt**, hija l-garanzija kontra l-vettur ċentrali ta' manipulazzjoni ta' dan is-suġġett: li bil-kwiet terġa' tittikketta xogħol ta' dejn jew riskju bħala features biex tidher aktar produttiv.
- **Qabbad il-metriki tal-fluss mal-għodod eżistenti**, Jira, Azure DevOps, GitHub, minflok sistema parallela manwali ta' traċċar li ma tgħix tagħbija reali ta' xogħol.
- Ippreżenta d-data tal-fluss **direttament lill-partijiet interessati tan-negozju**; dik il-konversazzjoni, mhux dashboard intern tal-inġinerija, hija l-vantaġġ ewlieni tal-qafas fuq il-metriki tal-pipeline biss.

## Referenzi u qari addizzjonali

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, u John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, u George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, u John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
