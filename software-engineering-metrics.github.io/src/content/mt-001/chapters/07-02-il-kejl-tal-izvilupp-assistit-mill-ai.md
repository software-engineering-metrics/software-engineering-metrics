# 7.2 Il-kejl tal-iżvilupp tas-softwer assistit mill-AI

## Ħarsa ġenerali u motivazzjoni

Is-suġġett 7.1 stabbilixxa għaliex diversi metriki eżistenti ma baqgħux ikejlu b'mod affidabbli dak li kienu jkejlu taħt l-iżvilupp assistit mill-AI. Dan is-suġġett huwa dwar x'għandek tkejjel minflok: kif tkun taf, b'evidenza reali aktar milli impressjoni jew marketing tal-fornitur, jekk l-għajnuna tal-kodifikazzjoni bl-AI fil-fatt qed tgħin lill-organizzazzjoni tiegħek, u b'kemm. Din hija mistoqsija ġenwinament importanti b'konsegwenzi reali fuq il-baġit, il-liċenzji tal-għodda tal-AI jirrappreżentaw spiża reali u kontinwa, id-dixxiplina tal-ekonomija tal-unità tas-suġġett 5.4 tapplika direttament, u organizzazzjoni li ma tistax twieġibha bl-evidenza jew qed tħallas iżżejjed għal għodda li mhix qed tgħin jew qed tinvesti inqas f'waħda li ġenwinament tgħin.

L-approċċ ta' dan is-suġġett jistrieħ direttament fuq il-prinċipju tar-riżultati fuq l-output tas-suġġett 1.3, issa applikat speċifikament għall-evalwazzjoni tal-għodda tal-AI. L-approċċ inġenwu u l-aktar komuni jkejjel l-iżvilupp assistit mill-AI bil-volum ta' output, linji ta' kodiċi ġġenerati, suġġerimenti aċċettati, ħin iffrankat għal kull kompitu kif awto-rrappurtat mill-iżviluppaturi, eżattament il-metriki li s-suġġett 7.1 wissa li huma l-aktar esposti għal din il-bidla. L-approċċ aktar rigoruż li dan is-suġġett jirrakkomanda jkejjel ir-riżultati: l-għajnuna tal-AI naqqset ġenwinament il-cycle time mingħajr ma ddegradat il-kwalità, naqqset il-ħin mgħoddi fuq xogħol ġenwinament ta' valur baxx u ripetittiv, li ħelset kapaċità għal xogħol ta' valur ogħla, u affettwat b'mod li jitkejjel ir-riżultati tan-negozju u tal-prodott mill-Parti 5.

Għal timijiet kbar, li tikseb dan il-kejl tajjeb jiddetermina jekk id-deċiżjonijiet ta' investiment fl-għodda tal-AI jittieħdux fuq evidenza jew fuq pretensjonijiet tal-fornituri u momentum organizzattiv. L-organizzazzjonijiet tal-intrapriża li jinnegozjaw kuntratti fuq skala kbira għall-għodda tal-AI jeħtieġu evidenza ġenwina ta' valur biex jiġġustifikaw in-nefqa u jqabblu għodda kompetituri b'mod ġust; l-organizzazzjonijiet tal-gvern, ta' spiss taħt skrutinju partikolari għall-infiq tat-teknoloġija, jeħtieġu metodoloġija ta' evalwazzjoni rigoruża u difendibbli qabel ma jimpenjaw fondi pubbliċi għall-adozzjoni tal-għodda tal-AI fi skala.

## Prinċipji ewlenin

- **Ikkejjel l-għajnuna tal-AI bir-riżultat, mhux bil-volum ta' output jew bl-istatistika tal-użu rrappurtata mill-fornitur.** Id-dixxiplina tas-suġġett 1.3 tapplika bis-saħħa kollha hawn.
- **Uża [grupp ta' tqabbil](https://en.wikipedia.org/wiki/Treatment_and_control_groups) ġenwin fejn fattibbli**, mhux biss tqabbil qabel u wara li linja bażi li titla' fl-industrija kollha setgħet tħawwad.
- **L-iffrankar tal-ħin awto-rrappurtat huwa sinjal dgħajjef waħdu.** Qabblu ma' data oġġettiva tal-cycle time u tal-kwalità.
- **Ikkejjel l-ispiża sħiħa, inkluż il-ħin tar-reviżjoni u tal-korrezzjoni**, mhux biss il-veloċità tal-ġenerazzjoni.
- **Kompiti differenti u inġiniera differenti jistgħu jaraw valur differenti ħafna tal-għajnuna tal-AI.** Evita numru wieħed imħallat fl-organizzazzjoni kollha li jaħbi din il-varjazzjoni.

## Rakkomandazzjonijiet

### Ibni tqabbil ġenwin, mhux biss stampa qabel u wara

Fejn fattibbli, qabbel ir-riżultati bejn grupp li juża l-għajnuna tal-AI u grupp komparabbli li ma jużahiex, matul l-istess perjodu, aktar milli tqabbel biss in-numri ta' qabel u wara tal-organizzazzjoni tiegħek stess, li ma jistgħux jiddistingwu l-effett tal-għajnuna tal-AI minn kwalunkwe bidla konkorrenti oħra (il-kawtela tal-varjabbli konfonditur tas-suġġett 1.6 tapplika direttament). Fejn grupp ta' tqabbil veru mhux prattiku, mill-inqas qabbel kontra linja bażi storika itwal (control chart, skont is-suġġett 1.6) aktar milli stampa waħda qabel u wara vulnerabbli għar-rigressjoni lejn il-medja jew bidliet konkorrenti mhux relatati.

### Ikkejjel il-cycle time u l-kwalità flimkien, qatt il-pretensjoni tal-veloċità tal-għajnuna tal-AI waħedha

Applika d-dixxiplina tas-suġġett 2.6 u tas-suġġett 2.10 direttament: segwi jekk ix-xogħol assistit mill-AI jimxix aktar malajr matul l-istadji tal-cycle time, u fl-istess ħin jekk ir-rata tal-falliment tal-bidliet jew ir-rata tal-ħarba tad-difetti (suġġett 5.1) għal dak ix-xogħol timxix fid-direzzjoni ħażina. Qligħ ġenwin ta' produttività juri cycle time aktar mgħaġġel bi kwalità stabbli jew imtejba; qligħ falz juri cycle time aktar mgħaġġel bi kwalità li tiddegrada, eżattament l-iskambju li s-suġġett 7.1 wissa dwaru, skopert hawn permezz tal-istess dixxiplina tal-metriki mqabbla li dan il-ktieb japplika mill-bidu sat-tmiem.

### Inkludi l-ħin tar-reviżjoni u tal-korrezzjoni fil-kontabbiltà sħiħa tal-ispiża

Kodiċi ġġenerat mill-AI li huwa aktar mgħaġġel biex jiġi prodott iżda aktar bil-mod biex jiġi rivedut, jew li jeħtieġ aktar korrezzjoni u xogħol mill-ġdid wara l-ġenerazzjoni inizjali, jista' ma juri l-ebda titjib nett fil-cycle time ladarba jitkejjel il-pipeline sħiħ, anke jekk il-pass inizjali tal-ġenerazzjoni tal-kodiċi ħassu drammatikament aktar mgħaġġel lill-inġinier individwali. Ikkejjel il-katina sħiħa tal-cycle time (suġġett 2.6), mhux biss l-istadju tal-kodifikazzjoni, biex taqbad dan onestament aktar milli tagħti kreditu lill-għajnuna tal-AI abbażi ta' sens maħsus, iżda mhux komplut, ta' veloċità.

### Ittratta l-iffrankar tal-ħin awto-rrappurtat bħala ipoteżi ta' bidu, mhux konklużjoni

L-awto-rapport tal-iżviluppatur ta' "dan iffrankali siegħa" huwa utli bħala sinjal inizjali u bħala kuntest kwalitattiv (l-approċċ kwantitattiv u kwalitattiv magħqud tas-suġġett 5.3 japplika hawn ukoll), iżda huwa soġġett għall-istess preġudizzji ta' memorja u desiderabbiltà li s-suġġett 1.5 iwissi dwarhom għal kwalunkwe data awto-rrappurtata, u ma jgħid xejn dwar l-ispiża downstream ta' reviżjoni jew korrezzjoni. Uża l-awto-rapport biex tiġġenera ipoteżi dwar fejn l-għajnuna tal-AI qed tgħin l-aktar, imbagħad ivvalida dawk l-ipoteżi kontra data oġġettiva tal-cycle time u tal-kwalità qabel ma tasal għal konklużjoni soda.

### Segmenta l-kejl skont it-tip ta' kompitu u evita numru wieħed imħallat

L-għajnuna tal-kodifikazzjoni bl-AI x'aktarx tipprovdi valur differenti ħafna għal kompiti boilerplate u mifhuma sew milli għal soluzzjoni ta' problemi ġenwinament ġodda u kumplessi. Ikkejjel u rrapporta skont il-kategorija tal-kompitu aktar milli medja waħda u mħallta fl-organizzazzjoni kollha, li tista' taħbi l-fatt li l-għajnuna qed tipprovdi valur qawwi f'kategorija waħda waqt li tipprovdi ftit jew saħansitra valur negattiv f'oħra, informazzjoni li numru mħallat kien jgħatti għal kollox.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Iffrankar tal-ħin awto-rrappurtat waħdu | Mgħaġġel, faċli biex jinġabar | Sinjal dgħajjef; soġġett għal preġudizzju; jinjora l-ispiża downstream tar-reviżjoni |
| Tqabbil qabel u wara biss | Sempliċi biex jiġi stabbilit | Imħawwad minn kwalunkwe bidla konkorrenti oħra jew tendenza fl-industrija kollha |
| Grupp ta' tqabbil ġenwin | Evidenza l-aktar qawwija u difendibbli | Aktar diffiċli biex tiġi arranġata; tista' ma tkunx fattibbli għal varar b'adozzjoni sħiħa |
| Kejl tar-riżultat segmentat skont il-kompitu | Jiżvela fejn il-valur ġenwinament jikkonċentra | Jeħtieġ traċċar u kategorizzazzjoni aktar granulari |

It-tensjoni ċentrali hija **rigoru tal-kejl kontra fattibbiltà prattika**. Grupp ta' tqabbil ġenwin u kkontrollat huwa l-aktar evidenza qawwija iżda ta' spiss mhux prattiku ladarba għodda tkun tnediet fl-organizzazzjoni kollha bl-ebda grupp ta' kontroll miżmum lura; l-impressjonijiet awto-rrappurtati huma mgħaġġla u faċli iżda dgħajfa waħedhom. Solvi t-tensjoni billi tuża l-aktar disinn ta' tqabbil qawwi li l-varar attwali tiegħek jippermetti, grupp ta' kontroll ġenwin matul fażi bikrija ta' pilota jekk possibbli, control chart b'linja bażi storika jekk le, u ttratta l-awto-rapport bħala għodda ta' ġenerazzjoni tal-ipoteżi aktar milli l-aħħar kelma, irrispettivament minn liema disinn ta' tqabbil tispiċċa tuża.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Kellna, jew għadna nistgħu nibnu, grupp ta' tqabbil ġenwin biex nevalwaw l-adozzjoni tagħna tal-għodda tal-AI, jew qed niddependu għal kollox fuq tqabbil qabel u wara?** Jekk grupp ta' tqabbil veru qatt ma ġie stabbilit, iddiskuti jekk control chart b'linja bażi storika xorta tistax tipprovdi alternattiva raġonevolment rigoruża.

2. **Kejjilna l-cycle time u l-kwalità flimkien għax-xogħol assistit mill-AI, jew għandna biss pretensjoni ta' veloċità mingħajr kontroll korrispondenti tal-kwalità?** Iġbed kwalunkwe data teżisti u ċċekkja għal dan it-tqabbil speċifiku; jekk ma jeżistix, dik il-lakuna hija t-tiswija waħdanija tal-ogħla prijorità ta' dan is-suġġett.

3. **Il-kejl tagħna tal-cycle time għax-xogħol assistit mill-AI jinkludi l-ħin tar-reviżjoni u tal-korrezzjoni, jew biss il-pass inizjali tal-ġenerazzjoni?** Pretensjoni ta' veloċità bbażata biss fuq il-ħin tal-ġenerazzjoni, li tinjora l-ispiża downstream tar-reviżjoni, tirriskja n-nassa tal-kontabbiltà mhux kompluta li dan is-suġġett iwissi direttament kontriha.

4. **Liema pretensjonijiet awto-rrappurtati ta' ħin iffrankat ġbarna, u vvalidajna xi waħda minnhom kontra data oġġettiva?** Agħżel pretensjoni speċifika u ripetuta komunement u ċċekkja jekk id-data oġġettiva fil-fatt tappoġġjahiex.

5. **Il-kejl kurrenti tagħna jħallat it-tipi kollha ta' kompiti f'numru wieħed, jew nafu liema kategoriji speċifiċi ta' xogħol jaraw l-aktar valur qawwi tal-għajnuna tal-AI?** Jekk imħallat, iddiskuti x'seta' jiżvela tqassim segmentat skont il-kompitu li n-numru kurrenti jaħbi.

6. **Jekk kellna niddefendu l-investiment tagħna f'għodda tal-AI quddiem parti interessata finanzjarja xettika llum, bl-evidenza aktar milli bl-impressjoni, x'kienet tkun attwalment possibbli li nuruhom?** Dan it-test konkret joħroġ fil-wiċċ il-lakuna bejn dak li l-organizzazzjoni tiegħek bħalissa temmen dwar il-valur tal-għajnuna tal-AI u dak li fil-fatt tista' turi bl-evidenza.

## Perspettiva skont is-settur

**Startup.** Studju formali bi grupp ta' tqabbil normalment mhux prattiku fuq skala żgħira, iżda anke ħarsa sempliċi u onesta qabel u wara lejn il-cycle time u r-rata tad-difetti, aktar milli tiddependi purament fuq kemm ix-xogħol jinħass aktar mgħaġġel, tagħti sinjal ferm aktar affidabbli mill-impressjoni waħedha.

**Negozju żgħir.** Iffoka l-isforz tal-kejl fuq il-kategorija ta' kompiti tiegħek bl-ogħla valur u l-aktar ripetittiva l-ewwel, fejn il-valur tal-għajnuna tal-AI x'aktarx li jkun ċar u li jitkejjel, aktar milli tipprova evalwazzjoni komprensiva fuq kull tip ta' xogħol li t-tim żgħir tiegħek jagħmel.

**Intrapriża.** Tqabbil ġenwin u kkontrollat matul fażi bikrija ta' pilota, qabel il-varar sħiħ fl-organizzazzjoni kollha, ta' spiss jista' jinkiseb hawn u jixraq l-isforz deliberat biex jiġi arranġat, peress li jipproduċi evidenza ferm aktar difendibbli għad-deċiżjoni ta' investiment fl-għodda fuq skala kbira li tipikament issegwi pilota b'suċċess.

**Gvern.** Id-deċiżjonijiet tal-infiq pubbliku fit-teknoloġija, inkluż l-akkwist ta' għodda tal-AI, ta' spiss jiffaċċjaw skrutinju partikolari u jistgħu jeħtieġu ġustifikazzjoni formali tal-ispiża u l-benefiċċju (suġġett 5.5). Ibni d-dixxiplina tal-kejl li dan is-suġġett jirrakkomanda f'kwalunkwe fażi ta' pilota mill-bidu, peress li metodoloġija ta' evalwazzjoni rigoruża u dokumentata ssaħħaħ b'mod konsiderevoli l-każ eventwali ta' finanzjament jew akkwist.

## Eżempji

**Intrapriża.** Kumpanija tas-softwer nediet assistent tal-kodifikazzjoni bl-AI lil nofs it-timijiet tal-inġinerija tagħha bħala pilota deliberat, billi żammet in-nofs l-ieħor bħala grupp ta' tqabbil għal kwart wieħed qabel il-varar sħiħ. Il-grupp pilota wera titjib ġenwin u statistikament sinifikanti fil-cycle time għal kompiti definiti tajjeb u mimlija boilerplate, iżda ma wera l-ebda titjib li jitkejjel, u wera għadd xi ftit ogħla ta' iterazzjonijiet tar-reviżjoni (suġġett 2.9), għal xogħol arkitettoniku kumpless u ġdid. Din is-sejba segmentata skont il-kompitu, li tidher biss minħabba d-disinn ta' tqabbil ġenwin u t-tqassim skont il-kategorija tal-kompitu, wasslet lill-kumpanija timmira speċifikament il-messaġġ u t-taħriġ tal-varar tal-għajnuna tal-AI lejn il-kategoriji ta' kompiti fejn kien muri li jgħin, aktar milli tippreżentaha bħala spinta uniformi ta' produttività fuq ix-xogħol kollu.

**Gvern.** Aġenzija federali li kienet qed tippilota l-għajnuna tal-kodifikazzjoni bl-AI għal subsett tat-timijiet tal-programm ta' modernizzazzjoni tagħha inizjalment iddependiet fuq stħarriġ awto-rrappurtat ta' ħin iffrankat, li wera risponsi entużjasti u uniformement pożittivi. Analiżi oġġettiva ta' segwitu, li qabblet il-cycle time u r-rata tal-ħarba tad-difetti bejn it-timijiet pilota u kohorta komparabbli mhux pilota li kienet taħdem fuq komponenti tas-sistema simili, sabet li t-titjib oġġettiv fil-cycle time kien reali iżda notevolment iżgħar milli ssuġġerew l-istejjem awto-rrappurtati, u identifikat żieda modesta iżda reali fil-ħin tar-reviżjoni li kienet ilha tpaċi parti mill-qligħ tal-veloċità tal-ġenerazzjoni, sejba li d-data tal-awto-rapport waħedha kienet tilfet għal kollox. Din l-istampa aktar preċiża u bbażata fuq l-evidenza direttament informat każ kummerċjali aktar modest u aktar difendibbli għall-akkwist kontinwu u estiż tal-għodda.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq il-kejl rigoruż tal-iżvilupp assistit mill-AI huwa deċiżjonijiet ta' investiment kunfidenti u bbażati fuq l-evidenza: organizzazzjoni li taf preċiżament fejn l-għajnuna tal-AI ġenwinament tgħin tista' tinvesti biex tespandiha hemm u tevita li tħallas iżżejjed għal liċenzji f'kategoriji ta' kompiti fejn tipprovdi ftit valur, eżattament l-għarfien tas-segmentazzjoni tal-kompiti li l-eżempju tal-kumpanija tas-softwer hawn fuq juri. Dan jikkonnettja direttament mad-dixxiplina tal-ekonomija tal-unità tas-suġġett 5.4 u tar-ROI tas-suġġett 5.5, peress li l-ispiża tal-għodda tal-AI, ta' spiss liċenzjata għal kull siġġu, teħtieġ l-istess trattament rigoruż tal-ispiża u l-benefiċċju li dan il-ktieb japplika għal kwalunkwe investiment kbir ieħor fl-inġinerija.

L-ispiża totali tas-sjieda hija l-isforz analitiku biex tibni tqabbil ġenwin, tkejjel il-cycle time sħiħ inkluż ir-reviżjoni u l-korrezzjoni, u tissegmenta skont it-tip ta' kompitu, li huwa aktar xogħol milli taċċetta statistika tal-użu rrappurtata mill-fornitur jew impressjonijiet awto-rrappurtati bil-valur li jidhru. Dak l-isforz huwa ġustifikat direttament mill-iskala tal-ispiża tal-liċenzjar tal-għodda tal-AI fuq organizzazzjoni kbira u mir-riskju ta' impenn għali, fl-organizzazzjoni kollha, u b'evidenza fqira bbażat fuq impressjoni aktar milli data.

## Anti-mudelli u nases

- **Tkejjel l-għajnuna tal-AI bil-volum ta' output jew l-istatistika tal-użu tal-fornitur waħedha:** tirrepeti direttament it-twissija ċentrali tas-suġġett 7.1.
- **Tiddependi għal kollox fuq l-iffrankar tal-ħin awto-rrappurtat:** sinjal dgħajjef vulnerabbli għal preġudizzju, u għama għall-ispiża downstream tar-reviżjoni u l-korrezzjoni.
- **Tkejjel biss il-pass tal-veloċità tal-ġenerazzjoni, billi tinjora l-cycle time sħiħ:** tipproduċi kontabbiltà mhux kompluta u potenzjalment qarrieqa tal-effett attwali fuq il-produttività.
- **Tirrapporta numru wieħed imħallat fl-organizzazzjoni kollha:** taħbi varjazzjoni reali fil-valur fost il-kategoriji differenti ta' kompiti.
- **L-ebda grupp ta' tqabbil jew linja bażi storika:** ma tistax tiddistingwi l-effett attwali tal-għajnuna tal-AI minn kwalunkwe bidla konkorrenti oħra.
- **Tittratta riżultat entużjast ta' stħarriġ awto-rrappurtat bħala evidenza suffiċjenti għal deċiżjoni ta' investiment fuq skala kbira:** tirriskja eżattament il-lakuna li l-eżempju tal-aġenzija federali hawn fuq skopra biss wara li bnew tqabbil aktar rigoruż.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-valur tal-iżvilupp assistit mill-AI jiġi evalwat, jekk xejn, biss permezz ta' impressjoni awto-rrappurtata u statistika tal-użu tal-fornitur.
- **Livell 2, Żvilupp (Develop):** Teżisti xi data tal-cycle time jew tal-kwalità, iżda ma hemm l-ebda grupp ta' tqabbil ġenwin jew linja bażi storika u l-ebda analiżi segmentata skont il-kompitu.
- **Livell 3, Standardizzazzjoni (Standardize):** Disinn ta' tqabbil ġenwin (grupp ta' kontroll jew linja bażi storika) b'kejl imqabbel tal-cycle time u l-kwalità jiġi applikat b'mod konsistenti, segmentat skont it-tip ta' kompitu.
- **Livell 4, Ġestjoni (Manage):** Il-kontabbiltà sħiħa tal-cycle time, inkluż il-ħin tar-reviżjoni u l-korrezzjoni, tiġi segwita; il-pretensjonijiet awto-rrappurtati jiġu vvalidati b'mod sistematiku kontra data oġġettiva.
- **Livell 5, Orkestrazzjoni (Orchestrate):** L-organizzazzjoni għandha fehim matur u bbażat fuq l-evidenza ta' eżattament fejn l-għajnuna tal-AI ġenwinament tgħin, li jinforma l-varar immirat, l-investiment fit-taħriġ, u d-deċiżjonijiet ta' akkwist b'ROI murija u difendibbli.

## Ideat għad-diskussjoni

1. Liema tqabbil ġenwin, jekk xejn, għandna għall-adozzjoni kurrenti tagħna tal-għodda tal-AI?
2. Kejjilna l-cycle time u l-kwalità flimkien, jew biss pretensjoni ta' veloċità?
3. Liema pretensjoni awto-rrappurtata ta' għajnuna tal-AI għandna nivvalidaw kontra data oġġettiva?
4. Liema kategorija speċifika ta' kompiti turi l-aktar evidenza qawwija ta' valur ġenwin tal-għajnuna tal-AI għalina?
5. Stajna bħalissa niddefendu l-investiment tagħna f'għodda tal-AI quddiem parti interessata finanzjarja xettika bl-evidenza?

## Punti ewlenin

- Ikkejjel l-iżvilupp assistit mill-AI bir-**riżultat**, mhux bil-volum ta' output jew l-istatistika tal-użu rrappurtata mill-fornitur.
- Uża **grupp ta' tqabbil ġenwin jew linja bażi storika**, mhux biss stampa qabel u wara vulnerabbli għall-fatturi konfondituri.
- Ikkejjel **il-cycle time u l-kwalità flimkien**, inkluż il-pipeline sħiħ, il-ħin tar-reviżjoni u l-korrezzjoni, mhux biss il-veloċità tal-ġenerazzjoni.
- Ittratta **l-iffrankar tal-ħin awto-rrappurtat bħala ipoteżi**, mhux konklużjoni, u vvalidah kontra data oġġettiva.
- **Segmenta skont it-tip ta' kompitu**; numru wieħed imħallat jaħbi fejn il-valur ġenwinament jikkonċentra u fejn le.

## Referenzi u qari addizzjonali

- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (id-dixxiplina tal-kejl tar-riżultati li dan is-suġġett japplika għall-evalwazzjoni tal-għodda tal-AI).
- Ir-riċerka ta' GitHub dwar il-programmazzjoni bil-par bl-AI u l-produttività tal-iżviluppatur (riċerka empirika fuq skala tal-industrija dwar ir-riżultati tal-iżvilupp assistit mill-AI).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, u Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021) (id-dixxiplina tal-kejl multidimensjonali li dan is-suġġett japplika għal kategorija ġdida speċifika ta' għodda).
- *How to Measure Anything*, minn Douglas W. Hubbard (il-bini ta' tqabbil difendibbli u l-kwantifikazzjoni tal-valur taħt inċertezza ġenwina).
