# 4.4 Analiżi statika u metriki tal-code smells

## Ħarsa ġenerali u motivazzjoni

L-għodod tal-**[analiżi statika](https://en.wikipedia.org/wiki/Static_program_analysis)** jiskennjaw il-kodiċi sors mingħajr ma jeżegwuh, billi jimmarkaw mudelli magħrufa li jikkorrelataw ma' difetti, vulnerabbiltajiet tas-sigurtà, jew problemi ta' manutenzjoni: kodiċi li ma jistax jintlaħaq, riżorsi mhux magħluqa, koerżjonijiet suspettużi ta' tipi, loġika duplikata, u l-kategorija usa' tal-**code smells**, mudelli strutturali li mhux neċessarjament huma bugs iżda għandhom it-tendenza jagħmlu l-kodiċi aktar diffiċli biex tifhmu, tittestjah, jew tbiddlu b'mod sigur. L-analiżi statika hija t-tabaq awtomatizzat u kontinwu taħt il-metriki aktar immirati fis-suġġetti l-oħra ta' din il-parti, li taħdem fuq kull commit u toħroġ fil-wiċċ kwistjonijiet fil-mument li jiġu introdotti aktar milli tistenna awditu perjodiku.

It-tħassib ċentrali ta' dan is-suġġett huwa l-lakuna bejn dak li jirrapportaw l-għodod tal-analiżi statika u dak li fil-fatt jimporta. Għodda tista' timmarka eluf ta' sejbiet fuq bażi ta' kodiċi kbira, u l-għadd ta' sejbiet waħdu huwa metrika fqira, għax jħawwad preferenzi trivjali ta' stil ma' riskju ġenwin u serju, u jista' jitbaxxa permezz ta' soppressjoni daqstant faċilment daqs permezz ta' tiswijiet reali. Il-valur tal-analiżi statika ma jiġix mill-għadd mhux ipproċessat tas-sejbiet iżda minn kemm tajjeb organizzazzjoni tagħmel triage tas-severità, tipprevjeni r-reġressjoni, u tirreżisti t-tentazzjoni li tittratta l-ġudizzju tal-għodda bħala sostitut għar-reviżjoni umana aktar milli kumpliment tagħha.

Għal timijiet kbar, l-analiżi statika hija l-uniku mod prattiku biex tinforza linja bażi ta' kwalità tal-kodiċi u iġjene tas-sigurtà fuq bażi ta' kodiċi akbar milli xi tim jista' jirrevedi manwalment għal kollox. L-organizzazzjonijiet tal-intrapriża u tal-gvern, ta' spiss jiffaċċjaw rekwiżiti ta' konformità dwar prattiki ta' kodifikazzjoni sigura, jiddependu fuq l-analiżi statika bħala evidenza dokumentata u li tista' tiġi awditjata li livell bażi ta' skrutinju ġie applikat b'mod konsistenti, mhux biss meta reviżur uman jiġri li jinnota problema.

## Prinċipji ewlenin

- **L-għadd mhux ipproċessat ta' sejbiet huwa metrika fqira waħdu.** Iħawwad kwistjonijiet trivjali u serji, u jista' jiġi manipulat permezz ta' soppressjoni aktar milli tiswijiet ġenwini.
- **It-triage tas-severità jimporta aktar mill-volum.** Numru żgħir ta' sejbiet kritiċi jixraqlu aktar attenzjoni minn numru kbir ta' trivjali.
- **L-analiżi statika tikkumplimenta r-reviżjoni umana; ma tissostitwihiex.** L-għodod jaqbdu mudelli; ma jifhmux l-intenzjoni jew il-kuntest tan-negozju.
- **Tendenza ta' "kwistjonijiet ġodda introdotti" hija aktar azzjonabbli minn għadd totali tal-backlog.** Tgħidlek jekk il-prattika kurrenti hix titjieb jew tirregredixxi.
- **Il-pożittivi foloz jerodu l-fiduċja fl-għodda.** Rata mhux immaniġġjata ta' pożittivi foloz twassal lit-timijiet biex jinjoraw is-sejbiet għal kollox, inklużi dawk reali.

## Rakkomandazzjonijiet

### Segwi sejbiet ippeżati skont is-severità, mhux għadd mhux ipproċessat

Ikkonfigura l-għodda tal-analiżi statika tiegħek biex tikklassifika s-sejbiet skont is-severità (kritika, għolja, medja, baxxa, jew skala ekwivalenti), u segwi tendenza ppeżata skont is-severità aktar milli għadd totali ċatt. Bażi ta' kodiċi b'żero sejbiet kritiċi u ħames mitt suġġeriment ta' stil ta' severità baxxa tinsab fi stat differenti ħafna minn waħda b'ħamsin sejba kritika u l-ebda kwistjoni ta' stil xejn, u għadd mhux ipproċessat jittratta dawn bħala bejn wieħed u ieħor ekwivalenti meta mhumiex.

### Agħmel bieb fuq sejbiet ġodda introdotti, mhux fuq il-backlog storiku totali

Il-biċċa l-kbira tal-bażijiet ta' kodiċi stabbiliti jġorru backlog legacy ta' sejbiet li jippredatjaw il-prattika kurrenti u li jkunu għaljin b'mod projbittiv biex jiġu rranġati kollha f'daqqa. Minflok ma timblokka x-xogħol kollu sakemm jiġi kkjarjat il-backlog kollu, agħmel bieb CI fuq jekk bidla speċifika tintroduċix sejbiet ġodda 'l fuq minn limitu miftiehem ta' severità, billi tħalli l-backlog jiċkien gradwalment permezz ta' manutenzjoni normali waqt li tipprevjeni akkumulazzjoni ulterjuri. Din id-distinzjoni tirrifletti r-rakkomandazzjoni tal-art tal-kopertura tas-suġġett 4.2: ipproteġi kontra r-reġressjoni aktar milli titlob tiswija mhux realistika kollha f'daqqa.

### Immaniġġja b'mod attiv ir-rata tal-pożittivi foloz

Perjodikament irrevedi kampjun ta' sejbiet, speċjalment xi kategorija b'volum għoli, u ċċekkja kemm huma pożittivi foloz ġenwini, każijiet fejn l-għodda mmarkat mudell li fil-fatt mhux problematiku fil-kuntest. Irranġa l-konfigurazzjoni tar-regoli biex tissoprimi speċifikament kategoriji ta' regoli ġenwinament storbjużi u ta' valur baxx, aktar milli tħalli t-timijiet jiżviluppaw drawwa li jinjoraw l-output tal-għodda għal kollox għax wisq minnu huwa storbju. Rata għolja u mhux immaniġġjata ta' pożittivi foloz hija l-aktar mod mgħaġġel waħdani biex teqred il-kredibbiltà ta' programm ta' analiżi statika.

### Uża s-sejbiet tal-analiżi statika bħala stedina għar-reviżjoni, mhux verdett awtomatiku

Anke sejba leġittima, mhux pożittiv falz, mhux dejjem teħtieġ tiswija awtomatika u obbligatorja; xi mudelli mmarkati huma aċċettabbli minħabba kuntest speċifiku li għodda ma tistax tara. Ibni proċess ħafif biex bniedem jirrevedi u jew jirranġa jew b'mod espliċitu u viżibbli jeżenta sejba b'raġuni dokumentata, aktar milli jew tinforza bl-addoċċ kull sejba bħala obbligatorja jew tħalli soppressjoni siekta u mhux dokumentata li teroda l-valur tal-għodda maż-żmien.

### Għaqqad l-analiżi statika mal-metriki l-oħra tal-kwalità tal-kodiċi f'din il-parti

Is-sejbiet tal-analiżi statika, il-punteġġi tal-kumplessità (suġġett 4.1), u d-data tal-hotspots (suġġett 4.3) huma evidenza kumplimentari, mhux metriki li jikkompetu. Fajl b'konċentrazzjoni għolja ta' sejbiet mhux solvuti tal-analiżi statika li huwa wkoll hotspot ta' churn-kumplessità huwa kandidat partikolarment qawwi għal attenzjoni pprijoritizzata, peress li diversi sinjali indipendenti qed jikkonverġu fuq l-istess konklużjoni.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Għadd mhux ipproċessat tas-sejbiet bħala l-metrika | Sempliċi biex jiġi rrappurtat | Iħawwad kwistjonijiet trivjali u serji; faċilment immanipulat permezz ta' soppressjoni |
| Tendenza ppeżata skont is-severità | Tirrifletti r-riskju attwali aktar b'mod preċiż | Teħtieġ manutenzjoni kontinwa tal-klassifikazzjoni tas-severità |
| Bieb fuq il-backlog storiku kollu | Jimmassimizza l-indafa eventwali tal-kodiċi | Ta' spiss mhux prattiku għal bażijiet ta' kodiċi stabbiliti; jista' jwaqqaf ix-xogħol kollu |
| Bieb fuq sejbiet ġodda biss | Prattiku, jipprevjeni r-reġressjoni, iħalli l-backlog jiċkien gradwalment | Il-kwistjonijiet legacy jippersistu aktar fit-tul mingħajr pjan deliberat ta' rimedju |

It-tensjoni ċentrali hija **bir-reqqa kontra prattiċità**. Politika ta' analiżi statika li titlob li l-backlog storiku kollu jiġi solvut qabel ma jipproċedi xi xogħol ġdid hija bir-reqqa iżda normalment mhux prattika għal xi bażi ta' kodiċi b'storja reali, u t-timijiet taħt dik il-pressjoni għandhom it-tendenza li jissoprimu s-sejbiet għal kollox minflok ma ġenwinament jirranġawhom. Solvi t-tensjoni billi tagħmel bieb strett fuq sejbiet ġodda waqt li tħaddem sforz separat u deliberatament imqassam ta' rimedju kontra l-backlog legacy, ipprijoritizzat bl-użu tat-tekniki tas-severità u tat-tqabbil li dan is-suġġett u s-suġġett 4.3 jirrakkomandaw.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Nsegwu tendenza ppeżata skont is-severità, jew biss għadd totali mhux ipproċessat tas-sejbiet?** Iġbed id-dashboard attwali tiegħek u ċċekkja; għadd mhux ipproċessat huwa komuni b'default f'ħafna għodod u ta' spiss jeħtieġ konfigurazzjoni deliberata biex jesponi s-severità kif suppost minflok.

2. **X'inhu l-backlog legacy kurrenti tagħna ta' sejbiet mhux solvuti, u għandna pjan deliberat u mqassam biex innaqqsuh, jew sempliċement qed jakkumula b'mod indefinit?** Backlog mhux indirizzat u li jikber bil-kwiet huwa komuni u jixraq li jissemma onestament aktar milli jitħalla mhux eżaminat.

3. **X'inhi r-rata stmata tagħna ta' pożittivi foloz għall-kategoriji tas-sejbiet tagħna bl-ogħla volum, u irranġajna l-konfigurazzjoni tar-regoli b'rispons?** Jekk qatt ma ċċekkjajt dan, ħu kampjun ta' lott ta' sejbiet mill-kategorija l-aktar storbjuża tiegħek u evalwa onestament kemm huma ġenwinament azzjonabbli.

4. **L-inġiniera fit-tim tagħna jafdaw is-sejbiet tal-analiżi statika, jew tgħallmu jinjorawhom għax wisq mill-output huwa storbju?** Din hija mistoqsija diretta u onesta ta' sensazzjoni li jixraq tistaqsi lit-tim, peress li għodda li tiġi injorata ma tipprovdi l-ebda valur reali irrispettivament mill-kapaċità teoretika tagħha.

5. **Kif bħalissa nittrattaw sejba leġittima li tim jemmen li għandha tiġi eżentata minħabba kuntest speċifiku?** Iċċekkja jekk il-proċess tiegħek jagħmilhiex deċiżjoni viżibbli u dokumentata, jew jekk tiġrix permezz ta' soppressjoni siekta u mhux dokumentata li teroda s-sinjal tal-għodda maż-żmien.

6. **Fejn is-sejbiet tal-analiżi statika, il-punteġġi tal-kumplessità, u d-data tal-hotspots jikkonverġu fuq l-istess fajl jew modulu?** Qabbel dawn it-tliet sinjali b'mod espliċitu; il-konverġenza fuq diversi metriki indipendenti hija sinjal ta' prijoritizzazzjoni aktar b'saħħtu minn xi waħda waħedha.

## Perspettiva skont is-settur

**Startup.** Għodda ħafifa u b'xejn tal-analiżi statika integrata fis-CI mill-bidu hija assigurazzjoni rħisa u taqbad kwistjonijiet ġenwini kmieni, qabel ma backlog legacy jkollu xi ċans jakkumula. Żomm is-sett tar-regoli ffokat fuq kategoriji ġenwinament ta' valur għoli u ta' storbju baxx aktar milli tippermetti kull regola disponibbli immedjatament.

**Negozju żgħir.** Il-biċċa l-kbira tal-ekosistemi moderni tal-lingwi jinkludu għodda kapaċi u b'xejn tal-analiżi statika; li tippermettiha fis-CI b'sett sensibbli default ta' regoli jeħtieġ ftit investiment. Iffoka fuq il-bieb tas-sejbiet ġodda aktar milli tipprova ssolvi xi backlog eżistenti kollu f'daqqa.

**Intrapriża.** Il-ġestjoni deliberata tar-rata tal-pożittivi foloz u t-triage tas-severità ssir essenzjali f'din l-iskala, peress li għodda rranġata ħażin li tiġġenera storbju eċċessiv fuq għexieren ta' timijiet tiġi injorata fl-organizzazzjoni kollha. Investi f'sid dedikat għall-konfigurazzjoni nnifisha tal-għodda tal-analiżi statika, billi tittratta l-irranġar tar-regoli bħala dixxiplina kontinwa aktar milli kompitu ta' setup darba.

**Gvern.** Is-sejbiet tal-analiżi statika, partikolarment dawk relatati mas-sigurtà, ta' spiss huma direttament relevanti għar-rekwiżiti tal-konformità u tal-awditu. Żomm proċess dokumentat u li jista' jiġi awditjat għal kif is-sejbiet jiġu triage, irranġati, jew formalment eżentati b'ġustifikazzjoni rreġistrata, peress li din id-dokumentazzjoni nnifisha ta' spiss hija dik li awditur estern se jrid jara.

## Eżempji

**Intrapriża.** Id-dashboard tal-analiżi statika ta' kumpanija tas-softwer kien akkumula aktar minn erbgħin elf sejba mhux solvuta fuq il-bażi tal-kodiċi tagħha wara diversi snin mingħajr triage ppeżat skont is-severità, numru daqshekk kbir li l-inġiniera fil-biċċa l-kbira waqfu jħarsu lejn id-dashboard għal kollox. Approċċ rivedut ikklassifika s-sejbiet skont is-severità, sab li inqas minn mitejn kienu ġenwinament kritiċi, u għamel bieb CI speċifikament fuq sejbiet ġodda kritiċi u ta' severità għolja waqt li ħalla l-backlog ta' severità baxxa jiċkien gradwalment permezz tal-manutenzjoni normali tal-kodiċi. Fi żmien sitt xhur, is-sejbiet kritiċi niżlu għal ċifri singoli, u, aktar importanti, data tal-istħarriġ tal-inġiniera wriet fiduċja mġedda fl-output tal-għodda issa li toħroġ sinjal maniġġjabbli u ġenwinament azzjonabbli aktar milli backlog kbir u injorat.

**Gvern.** Il-politika tas-sigurtà tal-katina tal-provvista tas-softwer ta' aġenzija tad-difiża kienet teħtieġ skannjar tal-analiżi statika b'żero sejbiet mhux solvuti qabel kwalunkwe rilaxx, politika li kienet, fil-prattika, wasslet lit-timijiet tal-iżvilupp biex jissoprimu numri kbar ta' sejbiet, inklużi xi kwistjonijiet ġenwini tas-sigurtà, sempliċement biex jilħqu l-iskadenzi tar-rilaxx taħt bieb kollox-jew-xejn li ma jaħdimx. Politika riveduta kienet teħtieġ żero sejbiet ġodda kritiċi jew ta' severità għolja introdotti minn xi rilaxx partikolari, magħqud ma' pjan dokumentat u segwit ta' rimedju u skeda ta' żmien għall-backlog legacy, rivedut trimestralment minn bord ta' governanza tas-sigurtà. Dan l-approċċ prattiku u f'fażijiet kemm reġa' lura l-iskrutinju ġenwin tas-sigurtà għal kodiċi ġdid kif ukoll għamel progress reali u li jitkejjel kontra l-backlog legacy matul tmintax-il xahar, b'differenza mill-politika preċedenti li ma kinitx taħdem u li l-aktar kienet ipproduċiet soppressjoni aktar milli tiswijiet ġenwini.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq analiżi statika mmaniġġjata tajjeb huwa li taqbad difetti u vulnerabbiltajiet tas-sigurtà reali qabel ma jilħqu l-produzzjoni, bi spiża ferm aktar baxxa minn dak li l-isforz ekwivalenti ta' reviżjoni umana kien jeħtieġ għall-istess kopertura. L-eżempju tal-aġenzija tad-difiża hawn fuq juri l-ispiża li tagħmel dan ħażin: politika li ma taħdimx, ta' kollox-jew-xejn, fil-fatt kienet naqqset l-iskrutinju ġenwin tas-sigurtà billi mexxiet is-soppressjoni, l-oppost tal-intenzjoni tagħha.

L-ispiża totali tas-sjieda tinkludi l-għodda nnifisha, ta' spiss b'xejn jew bi prezz baxx għal ekosistemi komuni tal-lingwi, u d-dixxiplina kontinwa tat-triage tas-severità, il-ġestjoni tal-pożittivi foloz, u l-ippjanar tar-rimedju tal-backlog legacy. Dik id-dixxiplina kontinwa, aktar mill-għodda nnifisha, hija dak li jiddetermina jekk programm ta' analiżi statika jipprovdix valur ġenwin u fdat jew jitħassar fi storbju injorat.

## Anti-mudelli u nases

- **Tittratta l-għadd mhux ipproċessat tas-sejbiet bħala l-metrika:** iħawwad kwistjonijiet trivjali u serji u huwa faċilment immanipulat permezz ta' soppressjoni.
- **Titlob li l-backlog storiku kollu jiġi solvut qabel ma jipproċedi xi xogħol ġdid:** normalment mhux prattiku u jmexxi s-soppressjoni aktar milli tiswijiet ġenwini.
- **Tinjora r-rata tal-pożittivi foloz:** livell ta' storbju mhux immaniġġjat iwassal lit-timijiet biex jinjoraw l-output tal-għodda għal kollox, inklużi sejbiet reali.
- **Soppressjoni siekta u mhux dokumentata ta' sejbiet leġittimi:** teroda s-sinjal tal-għodda u ma tħalli l-ebda traċċa ta' awditu għal skopijiet ta' konformità.
- **Tittratta sejba tal-analiżi statika bħala verdett awtomatiku bl-ebda reviżjoni umana:** titlef kuntest li għodda ma tistax tara.
- **Qatt ma tqabbel is-sejbiet mad-data tal-kumplessità u tal-hotspots:** titlef is-sinjal ta' prijoritizzazzjoni aktar b'saħħtu li l-evidenza konverġenti tipprovdi.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** L-analiżi statika ma titħaddimx, jew is-sejbiet jakkumulaw mhux immaniġġjati bl-ebda triage tas-severità jew traċċar tat-tendenza.
- **Livell 2, Żvilupp (Develop):** Xi analiżi statika taħdem fis-CI, iżda t-triage tas-severità huwa inkonsistenti u r-rata tal-pożittivi foloz mhix immaniġġjata.
- **Livell 3, Standardizzazzjoni (Standardize):** Is-sejbiet jiġu ppeżati skont is-severità u s-CI jagħmel bieb fuq sejbiet ġodda kritiċi u ta' severità għolja, fl-organizzazzjoni kollha.
- **Livell 4, Ġestjoni (Manage):** Ir-rata tal-pożittivi foloz tiġi rranġata b'mod attiv, il-backlog legacy għandu pjan dokumentat u mqassam ta' rimedju, u l-eżenzjonijiet huma viżibbli u dokumentati.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Is-sejbiet tal-analiżi statika, id-data tal-kumplessità, u d-data tal-hotspots jiġu mqabbla b'mod rutinarju biex jiġi pprijoritizzat l-investiment, u l-organizzazzjoni tista' tindika titjib speċifiku u li jitkejjel fid-difetti jew fis-sigurtà marbut mal-programm.

## Ideat għad-diskussjoni

1. X'inhi t-tendenza kurrenti tagħna ppeżata skont is-severità, u qed titjieb jew tmur għall-agħar?
2. Kemm hu kbir il-backlog legacy tagħna tas-sejbiet, u għandna pjan deliberat biex innaqqsuh?
3. X'inhi r-rata stmata tagħna ta' pożittivi foloz għall-kategorija tas-sejbiet l-aktar storbjuża tagħna?
4. L-inġiniera fit-tim tagħna bħalissa jafdaw jew jinjoraw l-output tal-analiżi statika tagħna?
5. Fejn is-sejbiet tal-analiżi statika jikkonverġu mad-data tal-kumplessità jew tal-hotspots fil-bażi tal-kodiċi tagħna?

## Punti ewlenin

- Segwi **tendenza ppeżata skont is-severità**, mhux għadd mhux ipproċessat tas-sejbiet, li jħawwad kwistjonijiet trivjali u serji.
- Agħmel bieb CI fuq **sejbiet ġodda introdotti**, mhux il-backlog storiku kollu, biex tipprevjeni r-reġressjoni mingħajr ma titlob tiswija mhux prattika kollha f'daqqa.
- Immaniġġja b'mod attiv **ir-rata tal-pożittivi foloz**; storbju mhux immaniġġjat jeqred il-fiduċja fl-għodda u jwassal għas-sejbiet li jiġu injorati għal kollox.
- Ittratta s-sejbiet bħala **stedina għar-reviżjoni umana**, b'eżenzjonijiet viżibbli u dokumentati, mhux verdett awtomatiku jew soppressjoni siekta.
- Qabbel l-analiżi statika mad-**data tal-kumplessità u tal-hotspots** (suġġetti 4.1, 4.3) għal evidenza ta' prijoritizzazzjoni konverġenti u aktar b'saħħitha.

## Referenzi u qari addizzjonali

- *Static Program Analysis*, minn Anders Møller u Michael I. Schwartzbach (il-pedamenti teoretiċi u prattiċi tat-tekniki tal-analiżi statika).
- Il-gwida tal-OWASP dwar l-ittestjar statiku tas-sigurtà tal-applikazzjonijiet (SAST), parti mir-riżorsi usa' tal-OWASP Foundation dwar prattiki siguri tal-iżvilupp tas-softwer.
- *Refactoring: Improving the Design of Existing Code*, minn Martin Fowler (il-katalgu tal-code smells li ħafna għodod tal-analiżi statika jsellfu minnu).
- *Working Effectively with Legacy Code*, minn Michael Feathers (il-ġestjoni ta' backlog legacy ta' kwistjonijiet ta' kwalità f'bażi ta' kodiċi stabbilita).
