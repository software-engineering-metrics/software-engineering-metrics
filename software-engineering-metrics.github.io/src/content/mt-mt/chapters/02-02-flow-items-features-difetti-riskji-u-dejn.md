# 2.2 Flow items: features, difetti, riskji, u dejn

## Ħarsa ġenerali u motivazzjoni

**Flow item** huwa l-unità tax-xogħol tal-Flow Framework, u kull flow item jappartjeni għal eżattament wieħed minn erba' tipi: **features**, valur jew kapaċità ġdida tan-negozju kkonsenjata lil klijent; **difetti**, tiswijiet tal-kwalità għal bugs misjuba mill-utenti jew mit-testjar; **riskji**, xogħol ta' sigurtà, konformità, privatezza, u governanza li jipproteġi n-negozju; u **dejn**, [dejn tekniku (technical debt)](https://en.wikipedia.org/wiki/Technical_debt), titjib arkitettoniku, u xogħol ta' infrastruttura li jippermetti veloċità futura. Is-suġġett 2.1 introduċa l-qafas li dawn l-erba' kategoriji jappartjenu għalih; dan is-suġġett imur fil-fond fit-tassonomija nnifisha, għax il-kategoriji jagħtu valur biss jekk tim jikklassifika x-xogħol tiegħu fihom b'mod onest u konsistenti.

Il-proprjetà li tiddefinixxi l-flow items hija li l-allokazzjoni fost l-erba' tipi hija **logħba b'somma żero**: ammont fiss ta' kapaċità tal-inġinerija jeżisti f'kull perjodu partikolari, u kull siegħa mqatta' fuq feature hija siegħa li ma tqattax fuq dejn, riskju, jew xogħol ta' difetti. Din mhix fatt ġdid dwar il-konsenja tas-softwer, kull mexxej tal-inġinerija diġà jaf li l-kapaċità hija finita, iżda l-biċċa l-kbira tal-organizzazzjonijiet m'għandhomx mod konsistenti u onest biex jaraw il-qasma attwali. Il-veloċità tal-isprint tgħodd story points irrispettivament mit-tip; backlog imnaqqas jidher identiku kemm jekk ix-xogħol warajh kien fluss ġdid ta' checkout jew tliet xhur ta' rimedju tas-sigurtà mhux glamurużi. Il-flow items jeżistu speċifikament biex jagħmlu dik il-qasma inviżibbli viżibbli.

Għal timijiet kbar, din il-viżibbiltà tibdel in-natura ta' konversazzjoni dwar ir-riżorsi. Minflok mexxej tal-inġinerija jagħmel argument mhux ikkwantifikat li "għandna bżonn aktar ħin għad-dejn tekniku," il-klassifikazzjoni tal-flow items tipproduċi numru attwali, id-dejn ikkunsma 30% tal-kapaċità tal-kwart li għadda, li jista' jiġi diskuss, difiż, u aġġustat deliberatament mal-partijiet interessati tan-negozju. L-organizzazzjonijiet tal-intrapriża li jmexxu ħafna linji ta' prodotti kuntemporanji u l-aġenziji tal-gvern li jibbilanċjaw funzjonalità ġdida għaċ-ċittadini kontra r-riskju tas-sistemi legaċi it-tnejn jiddependu fuq dan it-tip ta' kompromess difendibbli u kkwantifikat ferm aktar minn sens privat u informali li "qed nonfqu wisq ħin fuq manutenzjoni."

## Prinċipji ewlenin

- **Kull flow item jappartjeni għal eżattament tip wieħed.** Li ġġiegħel klassifikazzjoni waħda, minflok ma tippermetti waħda mħallta jew ambigwa, huwa dak li jagħmel it-tassonomija użabbli għar-rappurtar aggregat.
- **L-allokazzjoni hija b'somma żero, mhux addittiva.** Aktar kapaċità għal features hija neċessarjament inqas kapaċità għal difetti, riskju, u dejn fl-istess perjodu.
- **M'hemm l-ebda distribuzzjoni sana universali.** Prodott żagħżugħ f'fażi ta' tkabbir għandu leġittimament jinklina lejn features; sistema matura li ġġorr riskju tekniku reali għandha leġittimament tinklina lejn xogħol ta' dejn u riskju.
- **Ix-xogħol tad-dejn u tar-riskju huwa kronikament sottorrappurtat mingħajr din id-dixxiplina.** Għandu t-tendenza li jseħħ bil-kwiet, assorbit f'"kompiti tal-inġinerija" ġeneriċi, sakemm il-klassifikazzjoni tal-flow items iġġagħlu joħroġ fil-miftuħ.
- **Il-kwalità tal-klassifikazzjoni tiddetermina l-valur kollu tat-tassonomija.** Tassonomija applikata b'mod inkonsistenti jew immanipulata wara l-fatt tipproduċi numri li attivament iqarrqu aktar milli jinformaw.

## Rakkomandazzjonijiet

### Ikklassifika kull element fl-intake, bl-użu ta' definizzjoni miktuba għal kull tip

Ikkonkorda definizzjoni miktuba u konċiża ta' x'jgħodd bħala feature, difett, riskju, u dejn fil-kuntest speċifiku tiegħek, u ħtieġ li kull biċċa xogħol ġdida tiġi kklassifikata kontra dik id-definizzjoni fil-mument li tidħol fil-fluss ta' valur, mhux wara li titlesta. Definizzjoni miftiehma minn qabel tirreżisti t-tentazzjoni li tikklassifika retroattivament abbażi ta' kif irriżulta li dehret biċċa xogħol, li huwa eżattament ir-riskju ta' manipulazzjoni li dan is-suġġett isemmi direttament hawn taħt.

### Irrapporta d-distribuzzjoni tal-fluss bħala trend, mhux snapshot wieħed

Id-distribuzzjoni ta' perjodu wieħed tgħidlek inqas mit-trend fuq diversi perjodi. Tiżżerżiq kostanti lejn tip ta' element wieħed, features jitilgħu waqt li d-dejn bil-kwiet jiċkien kwart wara kwart, hija sinjal ferm aktar b'saħħtu minn kwalunkwe numru ta' perjodu wieħed, u normalment hija l-mudell li jaqbel li titqajjem mal-partijiet interessati qabel ma ssir kriżi aktar milli wara.

### Issettja distribuzzjoni fil-mira deliberatament mal-partijiet interessati tan-negozju, mhux biss mal-inġinerija

Iddeċiedi, flimkien mal-mexxejja tal-prodott u tan-negozju, kif tidher distribuzzjoni sana għall-fażi kurrenti tal-fluss ta' valur speċifiku tiegħek, u erġa' żur dik il-mira perjodikament minflok ma tħalliha tiżżerżaq b'default. Prodott żagħżugħ f'fażi ta' tkabbir u sistema matura f'fażi ta' stabbiltà għandhom miri sani leġittimament differenti, u l-mira nnifisha għandha tkun deċiżjoni negozjata tan-negozju, mhux xi ħaġa li l-inġinerija bil-kwiet tiddeċiedi waħedha.

### Iċċekkja b'mod inkroċjat il-klassifikazzjoni tal-flow items kontra evidenza indipendenti

Qabbel perjodikament id-distribuzzjoni tal-fluss tiegħek ma' metriki li ma jiddependux fuq awtoklassifikazzjoni: ir-rata ta' difetti li ħarbu (suġġett 5.1), il-kejl tad-dejn tekniku (suġġett 4.5), u l-metriki tal-ġestjoni tal-vulnerabbiltà (suġġett 6.4). Jekk id-difetti jew il-vulnerabbiltajiet jitilgħu waqt li s-sehem tal-flow items "difetti" u "riskju" jibqa' ċatt jew jiċkien, dak id-diżallinjament huwa l-aktar sinjal ċar disponibbli li l-klassifikazzjoni tiżżerżqet mir-realtà.

### Oqgħod attent speċifikament għall-mudell tal-fabbrika tal-features

Meta d-distribuzzjoni tal-fluss turi features li konsistentement jassorbu kważi l-kapaċità kollha, kwart wara kwart, bix-xogħol tad-dejn u tar-riskju qatt ma jitla' 'l fuq minn sehem simboliku, dak il-mudell (xi drabi msejjaħ "fabbrika tal-features") normalment ifisser li d-dejn u r-riskju qed jiġu ffamati mill-kapaċità, mhux li s-sistema ġenwinament ma teħtieġx manutenzjoni. Dan il-mudell huwa komdu fi żmien qasir u għali aktar tard, u jidher eventwalment bħala kriżi ta' kwalità jew sigurtà li tasal mingħajr twissija fit-tabella tad-distribuzzjoni tal-fluss, għax l-akkumulazzjoni sottostanti qatt ma kienet viżibbli.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| L-ebda klassifikazzjoni formali (backlog ġeneriku) | L-ebda spiża ġenerali tal-proċess | Ix-xogħol tad-dejn, tar-riskju, u tad-difetti jibqa' inviżibbli; diffiċli biex jiġu difiżi d-deċiżjonijiet ta' riżorsi |
| Klassifikazzjoni tal-flow items b'erba' tipi | Tagħmel l-allokazzjoni tal-kapaċità viżibbli u negozjabbli mal-partijiet interessati | Teħtieġ dixxiplina fl-intake u definizzjoni miktuba u miftiehma għal kull tip |
| Klassifikazzjoni aktar fina (ħafna sottotipi) | Aktar dettall dijanjostiku | Aktar sforz ta' klassifikazzjoni; aktar numri biex jiġu spjegati lill-partijiet interessati |
| Klassifikazzjoni retroattiva | Aktar faċli biex tiġi applikata, l-ebda bidla fil-proċess bil-quddiem | Esposta ħafna għall-manipulazzjoni; il-klassifikazzjoni tiżżerżaq lejn dak li jidher l-aħjar |

It-tensjoni ċentrali hija **dixxiplina ta' klassifikazzjoni kontra spiża ġenerali tal-proċess**. Tassonomija b'erba' tipi hija deliberatament mhux fina, mhux fina biżżejjed li klassifikazzjoni ta' element tieħu sekondi, mhux dibattitu, iżda dik in-nuqqas ta' finezza tinżamm biss jekk id-dixxiplina li tikklassifika fl-intake, kontra definizzjoni miktuba, tkun sostnuta ġenwinament. Solvi t-tensjoni billi żżomm it-tassonomija eżattament daqshekk sempliċi, erba' tipi, mhux aktar, u tinvesti kwalunkwe rigoru żejjed fil-pass tal-awditjar (tiċċekkja b'mod inkroċjat kontra evidenza indipendenti) minflok fi skema ta' klassifikazzjoni aktar elaborata li tiddeterjora taħt tagħbija reali ta' xogħol.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Kieku kklassifikajna dak kollu li t-tim tagħna kkonsenja l-kwart li għadda, kif tkun tidher il-qasma attwali fost features, difetti, riskju, u dejn, u dan kien jissorprendi lill-partijiet interessati tagħna?** Il-biċċa l-kbira tat-timijiet qatt ma għamlu dan l-eżerċizzju onestament. Ipprovah b'data reali qabel ma tassumi li diġà taf it-tweġiba.

2. **Għandna definizzjoni miktuba u miftiehma ta' x'jgħodd bħala feature kontra dejn kontra riskju fil-kuntest speċifiku tagħna, jew il-klassifikazzjoni tiddependi minn min jiġi li jittikketta l-biljett?** Definizzjoni informali u inkonsistenti tipproduċi numri li jidhru preċiżi iżda mhumiex tassew komparabbli perjodu wara perjodu.

3. **Id-distribuzzjoni tal-fluss tagħna qatt żerżqet b'mod kostanti lejn tip ta' element wieħed mingħajr ma ħadd iddeċieda dan deliberatament?** Tiżżerżiq bil-mod hija faċli biex tinqabeż perjodu wara perjodu iżda ovvja ladarba tiġi ppjottjata bħala trend. Iġbor diversi perjodi ta' data, jekk għandek, u fittex onestament dan il-mudell.

4. **Kif tkun tidher distribuzzjoni tal-fluss sana għall-fażi kurrenti tal-prodott tagħna, u fil-fatt ikkonkordajna dik il-mira mal-partijiet interessati tan-negozju?** Il-biċċa l-kbira tal-organizzazzjonijiet qatt ma għamlu din il-mira espliċita, li jfisser li ma hemm l-ebda bażi maqsuma biex jinnutaw meta d-distribuzzjoni attwali tiżżerżaq 'il bogħod minnha.

5. **Id-distribuzzjoni tal-fluss tagħna taqbel ma' evidenza indipendenti, bħar-rata ta' difetti li ħarbu jew għadd ta' vulnerabbiltajiet miftuħa, jew hemm diżallinjament jixraq li jiġi investigat?** Diżallinjament hawn huwa l-aktar sinjal ċar disponibbli li l-klassifikazzjoni tiżżerżqet minn dak li x-xogħol tassew huwa.

6. **Xi ħadd fit-tim tagħna jista' bil-kwiet jerġa' jittikketta element ta' dejn jew riskju bħala feature taħt pressjoni ta' konsenja, u konna nindunaw bħalissa kieku għamlu hekk?** Dan huwa r-riskju ċentrali ta' manipulazzjoni tas-suġġett iddikjarat direttament. Iddiskuti jekk il-proċess attwali tiegħek tassew jaqbadx dan, mhux biss jekk xi ħadd kienx jagħmel dan deliberatament.

## Perspettiva skont is-settur

**Startup.** Klassifikazzjoni formali spiss tħoss bħal spiża ġenerali meta t-tim kollu diġà jaf fuq xiex qed jaħdem kulħadd. L-minimu utli f'din l-iskala huwa sempliċement li tisma l-erba' kategoriji b'leħen għoli matul l-ippjanar, sabiex ix-xogħol tad-dejn u tar-riskju ma jiġix deprijoritizzat bil-kwiet kull meta skadenza ta' feature toħloq pressjoni, mudell li jiżdied ħażin ladarba kemm il-kodiċi kif ukoll it-tim jikbru.

**Negozju żgħir.** Qasam personalizzat wieħed jew tikketta waħda fl-għodda eżistenti tiegħek ta' traċċar huma biżżejjed biex jaqbdu t-tip ta' flow item mingħajr ebda investiment dedikat fl-għodda. Id-dixxiplina li tikklassifika b'mod konsistenti fl-intake hija ħafna aktar importanti minn kwalunkwe sofistikazzjoni tal-għodda.

**Intrapriża.** Il-klassifikazzjoni tal-flow items hija fejn dan il-qafas jaqla' l-valur tiegħu fuq skala, għax organizzazzjoni kbira li tmexxi ħafna flussi ta' valur kuntemporanji m'għandha l-ebda mod ieħor affidabbli u aggregat biex tara kif il-kapaċità qed tiġi maqsuma attwalment fost features, difetti, riskju, u dejn. Investi f'klassifikazzjoni integrata mal-għodda u kontrolli inkroċjati perjodiċi kontra evidenza indipendenti; klassifikazzjoni manwali u ad hoc ma tgħix skala organizzattiva reali.

**Gvern.** Id-distribuzzjoni tal-fluss tagħti lil mexxej tat-teknoloġija tas-settur pubbliku tweġiba difendibbli u kkwantifikata meta jiġi mistoqsi għaliex mhux qed jiġu kkonsenjati aktar features ġodda għaċ-ċittadini, meta t-tweġiba onesta hija li l-piż tar-riskju u tad-dejn ta' sistema legaċi qed jikkunsma sehem ġenwin u ġustifikabbli tal-kapaċità. Li dak il-kompromess isir espliċitu u negozjat, minflok assorbit bil-kwiet, għandu t-tendenza li jibni aktar fiduċja mal-korpi ta' sorveljanza minn appell mhux ikkwantifikat għal "neċessità teknika."

## Eżempji

**Intrapriża.** It-tim tal-pjattaforma tal-kummerċ elettroniku ta' kumpanija kbira tal-bejgħ bl-imnut emmen, abbażi tal-veloċità tal-isprint, li kien qed jikkonsenja output kostanti ta' features. L-ewwel eżerċizzju onest ta' klassifikazzjoni tal-flow items sab li l-"features" fil-fatt kienu jiffurmaw biss 40% tax-xogħol komplut, bid-dejn, ħafna minnu marbut ma' sistema ta' checkout li qed tixjieħ, jikkunsma kważi terz tal-kapaċità mingħajr qatt ma kien ġie msemmi bħala tali f'xi rapport preċedenti. Il-preżentazzjoni ta' din il-qasma lill-mexxejja tal-prodott, flimkien ma' rata dejjem tiżdied ta' difetti li ħarbu li kkorroborat il-piż tad-dejn, żgurat baġit dedikat ta' modernizzazzjoni li t-tim kien talab mingħajr suċċess għal sentejn bl-użu ta' argumenti kwalitattivi biss.

**Gvern.** It-tim tal-liċenzjar diġitali ta' aġenzija tal-vetturi tal-mutur ta' stat ikklassifika l-backlog tiegħu għall-ewwel darba wara li waqfa pubblika ġibdet l-iskrutinju lejn l-istabbiltà tas-sistema sottostanti. L-eżerċizzju żvela li x-xogħol ta' "riskju", primarjament patching tas-sigurtà li kien ġie ripetutament deprijoritizzat favur features viżibbli għaċ-ċittadini, kien tilef għal inqas minn 5% tal-kapaċità matul is-sena preċedenti, mudell li qatt ma kien viżibbli fir-rappurtar standard tat-tim. Il-mexxejja tal-aġenzija użaw is-sejba biex jimmandaw allokazzjoni minima ta' xogħol ta' riskju 'il quddiem, sostnuta mid-data tad-distribuzzjoni tal-fluss aktar milli minn dikjarazzjoni ġenerali ta' politika waħedha.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-klassifikazzjoni tal-flow items huwa bażi difendibbli u kkwantifikata għal deċiżjonijiet ta' riżorsi li qabel kienu jiġu argumentati kwalitattivament u ta' spiss jintilfu favur kwalunkwe xogħol kien l-aktar viżibbli għall-partijiet interessati. L-eżempju tal-bejgħ bl-imnut hawn fuq, li jiżgura baġit ta' modernizzazzjoni b'data attwali tal-kapaċità aktar milli b'appell ġenerali, huwa l-mudell li din id-dixxiplina b'mod affidabbli tipproduċi: numru speċifiku huwa ferm aktar diffiċli li jiġi miċħud mill-impressjoni ġenerali li "għandna bżonn aktar ħin għall-manutenzjoni."

L-ispiża totali tas-sjieda hija baxxa ladarba t-tassonomija u d-definizzjonijiet tagħha jkunu miftiehma: il-klassifikazzjoni iżżid sekondi mal-intake, mhux piż sinifikanti fuq il-proċess, u l-integrazzjoni tal-għodda meħtieġa biex tiġi segwita normalment hija qasam personalizzat wieħed jew tikketta waħda. L-ispiża reali u kontinwa hija d-dixxiplina li żżomm klassifikazzjoni onesta taħt pressjoni ta' konsenja, li huwa għaliex il-kontroll inkroċjat perjodiku kontra evidenza indipendenti huwa importanti daqs l-adozzjoni inizjali.

## Anti-mudelli u nases

- **Tikklassifika x-xogħol retroattivament, wara li r-riżultat ikun magħruf:** il-vettur ta' manipulazzjoni fil-qalba ta' dan is-suġġett. Taħt pressjoni ta' konsenja, tim jista' bil-kwiet jittikketta xogħol ta' dejn jew riskju bħala feature wara l-fatt, jew jgħaddi element ambigwu lejn kwalunkwe tip jidher aħjar fuq it-tabella tad-distribuzzjoni, mingħajr ma deċiżjoni waħda tidher diżonesta waħedha. Il-garanzija hija klassifikazzjoni fl-intake kontra definizzjoni miktuba, ikkombinata ma' awditi perjodiċi li jqabblu d-distribuzzjoni tal-fluss ma' evidenza indipendenti bħar-rata ta' difetti li ħarbu (suġġett 5.1) u l-metriki tal-vulnerabbiltà (suġġett 6.4), l-istess dixxiplina ta' awditjar kontra evidenza indipendenti li s-suġġett 1.2 jitlob għal kull metrika f'dan il-ktieb.
- **Tħalli l-features konsistentement jassorbu kważi l-kapaċità kollha (il-mudell tal-fabbrika tal-features):** tiffama x-xogħol tad-dejn u tar-riskju bil-kwiet sakemm jidher bħala kriżi.
- **Tittratta d-distribuzzjoni ta' perjodu wieħed bħala l-istampa kollha:** taqbeż it-tiżżerżiq bil-mod u kumulattiv li veduta ta' trend turi b'mod ċar.
- **Tissettja distribuzzjoni fil-mira mingħajr il-partijiet interessati tan-negozju:** iċċaħħad il-valur ewlieni tal-qafas, fehim maqsum u negozjat tal-kompromess.
- **Tuża definizzjoni inkonsistenti jew mhux dokumentata għal kull tip:** tipproduċi numri li jidhru preċiżi iżda mhumiex tassew komparabbli maż-żmien.
- **Tissuprakostruwixxi t-tassonomija b'ħafna sottotipi:** iżżid spiża ġenerali ta' klassifikazzjoni li teroda d-dixxiplina mingħajr ma żżid għarfien proporzjonali.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Ix-xogħol jiġi segwit b'mod ġeneriku, mingħajr klassifikazzjoni tal-flow items; ix-xogħol tad-dejn u tar-riskju huwa inviżibbli fir-rappurtar.
- **Livell 2, Żvilupp (Develop):** Xi timijiet jikklassifikaw il-flow items b'mod informali, iżda d-definizzjonijiet huma inkonsistenti u l-klassifikazzjoni ta' spiss isseħħ retroattivament.
- **Livell 3, Standardizzazzjoni (Standardize):** It-timijiet kollha jikklassifikaw fl-intake kontra definizzjoni maqsuma u miktuba, u d-distribuzzjoni tal-fluss tiġi segwita bħala trend.
- **Livell 4, Ġestjoni (Manage):** Id-distribuzzjoni tal-fluss tiġi kkontrollata b'mod inkroċjat perjodikament kontra evidenza indipendenti, u d-distribuzzjonijiet fil-mira jiġu ssettjati deliberatament mal-partijiet interessati tan-negozju.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Id-data tal-flow items tinforma direttament id-deċiżjonijiet ta' riżorsi u investiment fl-organizzazzjoni kollha, u l-mexxejja jistgħu jindikaw deċiżjonijiet speċifiċi meħuda għax il-klassifikazzjoni għamlet kompromess li qabel kien inviżibbli espliċitu.

## Ideat għad-diskussjoni

1. X'kienet turi qasma onesta tal-flow items tax-xogħol tal-kwart li għadda, u xi ħadd kien jiġi sorpriż?
2. Għandna definizzjoni miktuba għal kull wieħed mill-erba' tipi ta' flow item, jew il-klassifikazzjoni tiddependi minn min qed jittikketta x-xogħol?
3. Id-distribuzzjoni tal-fluss tagħna qatt żerżqet lejn tip ta' element wieħed mingħajr deċiżjoni deliberata warajha?
4. Liema evidenza indipendenti nistgħu niċċekkjaw b'mod inkroċjat id-distribuzzjoni tal-fluss tagħna kontriha llum?

## Punti ewlenin

- **Flow item** jappartjeni għal wieħed minn erba' tipi, features, difetti, riskji, jew dejn, u l-allokazzjoni tal-kapaċità fosthom hija **b'somma żero**.
- M'hemm l-ebda **distribuzzjoni sana universali**; it-taħlita t-tajba tiddependi mill-fażi tal-prodott u għandha tkun mira deliberata u negozjata mal-partijiet interessati tan-negozju.
- Il-vettur ċentrali ta' manipulazzjoni tas-suġġett huwa **klassifikazzjoni retroattiva**, li bil-kwiet terġa' tittikketta xogħol ta' dejn jew riskju bħala feature wara l-fatt; il-garanzija hija klassifikazzjoni fl-intake flimkien ma' awditi perjodiċi kontra evidenza indipendenti.
- Oqgħod attent speċifikament għall-**mudell tal-fabbrika tal-features**, features li konsistentement jassorbu kważi l-kapaċità kollha, li jiffama x-xogħol tad-dejn u tar-riskju sakemm jidher bħala kriżi.
- Id-distribuzzjoni tal-fluss hija l-aktar siewja bħala **trend**, u l-akbar qligħ tagħha jiġi mill-qsim tagħha direttament mal-partijiet interessati tan-negozju.

## Referenzi u qari addizzjonali

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, u George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
