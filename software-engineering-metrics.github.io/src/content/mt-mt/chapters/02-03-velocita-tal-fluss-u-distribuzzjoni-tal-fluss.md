# 2.3 Veloċità tal-fluss u distribuzzjoni tal-fluss

## Ħarsa ġenerali u motivazzjoni

**Veloċità tal-fluss (flow velocity)** hija l-għadd ta' flow items (suġġett 2.2) li jitlestew matul perjodu partikolari, il-miżura tal-Flow Framework ta' [throughput](https://en.wikipedia.org/wiki/Throughput). **Distribuzzjoni tal-fluss (flow distribution)** hija l-proporzjon ta' kull tip ta' flow item, features, difetti, riskju, u dejn, fost l-elementi li jitlestew f'dak l-istess perjodu. Iż-żewġ metriki huma mfassla biex jinqraw flimkien: il-veloċità waħedha twieġeb "kemm ikkonsenjajna," u d-distribuzzjoni waħedha twieġeb "x'tip ta' xogħol kien," iżda l-ebda mistoqsija ma tfisser ħafna mingħajr l-oħra. Tim jista' jgħolli l-veloċità tiegħu waqt li d-distribuzzjoni tiegħu bil-kwiet tiżżerżaq 'il bogħod minn features u lejn ix-xogħol mill-ġdid tad-difetti, li jidher bħal aċċellerazzjoni fuq tabella tal-veloċità u fil-fatt huwa sintomu ta' kwalità li qed tonqos.

Dan it-tqabbil huwa l-istess dixxiplina li s-suġġett 1.2 jitlob minn kull familja ta' metriki f'dan il-ktieb: qatt tirrapporta numru ta' veloċità mingħajr il-garanzija li turi x'swiet dik il-veloċità. Il-veloċità tal-fluss hija l-ġeneralizzazzjoni l-aktar diretta ta' din il-parti ta' metrika ta' throughput, eqreb fl-ispirtu għall-frekwenza tad-deployment (suġġett 2.10) minn kwalunkwe numru wieħed ieħor f'dan il-ktieb, iżda konxju tat-tip ta' element b'mod li l-frekwenza tad-deployment qatt ma kienet. Il-frekwenza tad-deployment tgħidlek kemm-il darba l-kodiċi jasal fil-produzzjoni; il-veloċità tal-fluss, imqabbla mad-distribuzzjoni, tgħidlek kemm-il darba l-valur jasal fil-produzzjoni u x'tip ta' valur huwa.

Għal timijiet kbar li jmexxu ħafna flussi ta' valur kuntemporanji, dan it-tqabbil jesponi mudell li numru wieħed ta' throughput jaħbi kompletament: fluss ta' valur li l-veloċità tiegħu tidher b'saħħitha waqt li d-distribuzzjoni tiegħu bil-kwiet żerżqet lejn xogħol ta' feature kważi pur, jiffama bil-kwiet il-kapaċità tad-dejn u tar-riskju li s-suġġett 2.2 wissa li teħtieġ protezzjoni deliberata. L-organizzazzjonijiet tal-intrapriża li jqabblu t-throughput fuq linji ta' prodotti, u l-aġenziji tal-gvern li jirrapportaw l-output tal-konsenja lil korpi ta' sorveljanza, it-tnejn jeħtieġu dan it-tqabbil biex jevitaw li jħawdu output mhux ipproċessat ma' progress ġenwin u sostenibbli.

## Prinċipji ewlenin

- **Veloċità mingħajr distribuzzjoni taħbi dak li ġie kkonsenjat attwalment.** Għadd ta' elementi li qed jitla' ma jgħid xejn dwar jekk dak l-għadd huwiex b'saħħtu, immanipulat, jew bil-kwiet imgħawweġ lejn l-eħfef xogħol disponibbli.
- **Distribuzzjoni mingħajr veloċità taħbi l-iskala.** Qasma perċentwali li tidher b'saħħitha tfisser ftit jekk ma tkunx taf ukoll kemm xogħol total tirrappreżenta.
- **Iż-żewġ metriki għandhom jiġu rrappurtati flimkien, dejjem.** Din hija applikazzjoni diretta tal-prinċipju tat-tqabbil tal-garanziji tas-suġġett 1.2 għad-data tal-fluss speċifikament.
- **Il-veloċità hija esposta għall-istess manipulazzjoni ta' sostituzzjoni bħal kwalunkwe metrika ta' għadd ta' elementi.** Li taqsam xogħol diffiċli f'ħafna elementi żgħar u faċli jgħolli l-għadd mingħajr ma jikkonsenja aktar valur proporzjonalment.
- **Distribuzzjoni sana tiddependi mill-kuntest, mhix mira fissa.** Is-suġġett 2.2 jikkopri dan fil-fond; il-veloċità u d-distribuzzjoni għandhom dejjem jiġu interpretati kontra l-mira li l-kuntest jimplika.

## Rakkomandazzjonijiet

### Irrapporta l-veloċità tal-fluss bħala linja ta' trend, qatt numru ta' perjodu wieħed

L-għadd ta' elementi ta' perjodu wieħed huwa storbjuż u faċilment jiġi mqarraq. Ippjotta l-veloċità tal-fluss fuq diversi perjodi konsekuttivi u ħares lejn it-trend, mhux lejn punt wieħed tad-data, l-istess dixxiplina li s-suġġett 1.6 jirrakkomanda għal kwalunkwe metrika ta' serje taż-żmien suxxettibbli għal varjazzjoni naturali.

### Qatt tippreżenta l-veloċità tal-fluss mingħajr id-distribuzzjoni tagħha maġenbha

Ittratta dan bħala regola iebsa għal kwalunkwe dashboard jew rapport, mhux nice-to-have. Tabella tal-veloċità murija waħedha tistieden eżattament il-qari ħażin li bih jiftaħ dan is-suġġett: throughput li qed jitla' li fil-fatt huwa sehem dejjem jikber ta' xogħol mill-ġdid jew xogħol faċli ta' features li jitfa' 'l barra l-kapaċità tad-dejn u tar-riskju. Poġġi ż-żewġ metriki fuq l-istess veduta, dejjem.

### Agħti piż lill-veloċità skont id-daqs jew il-kumplessità meta d-daqsijiet tal-elementi jvarjaw ħafna

L-għadd mhux ipproċessat ta' elementi jittratta bidla ta' konfigurazzjoni ta' linja waħda u migrazzjoni arkitettonika ta' ħafna ġimgħat bħala ekwivalenti, li jistieden l-istess manipulazzjoni ta' sostituzzjoni li dan il-ktieb diġà semma għall-frekwenza tad-deployment (suġġett 2.10): li taqsam xogħol diffiċli f'ħafna elementi żgħar jgħolli l-għadd mingħajr ma jikkonsenja aktar proporzjonalment. Fejn id-daqsijiet tal-elementi jvarjaw ħafna, agħti piż lill-veloċità b'estimazzjoni mhux eżatta tad-daqs jew tal-kumplessità, jew segwi d-daqs medju tal-element flimkien mal-għadd mhux ipproċessat, sabiex daqs medju li qed jiċkien ħdejn għadd li qed jitla' jkun viżibbli aktar milli moħbi.

### Oqgħod attent għat-tiżżerżiq tad-distribuzzjoni tal-fluss, mhux biss is-snapshot kurrenti tagħha

L-aktar sinjal utli fid-distribuzzjoni tal-fluss rarament huwa l-persentaġġi eżatti ta' dan il-perjodu; huwa d-direzzjoni tal-bidla fuq diversi perjodi. Tiżżerżiq kostanti, features jitilgħu waqt li d-dejn u r-riskju bil-kwiet jiċkienu, jixraq li jitqajjem mal-partijiet interessati ħafna qabel ma jsir it-tip ta' problema ta' kwalità jew sigurtà li s-suġġett 2.2 iwissi li takkumula b'mod inviżibbli taħt mudell ta' fabbrika tal-features.

### Qabbel il-veloċità tal-fluss bejn flussi ta' valur biss b'attenzjoni ġenwina

Żewġ flussi ta' valur b'granularità differenti tal-elementi, daqsijiet differenti tat-timijiet, jew fażijiet differenti tal-prodott mhumiex direttament komparabbli fuq il-veloċità mhux ipproċessata waħedha, l-istess problema ta' ġustizzja li s-suġġett 2.10 isemmi għall-frekwenza tad-deployment bejn it-timijiet. Uża l-veloċità għat-trend tal-fluss ta' valur tiegħu stess l-ewwel, u pprova biss tqabbil bejn flussi ta' valur wara li tikkonferma definizzjonijiet u granularità tal-elementi li huma ġenwinament komparabbli.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Veloċità bl-għadd mhux ipproċessat ta' elementi waħedha | Sempliċi biex tiġi kkalkulata u spjegata | Esposta għall-manipulazzjoni ta' sostituzzjoni; taħbi x'tip ta' valur ġie kkonsenjat |
| Veloċità mqabbla mad-distribuzzjoni | Turi l-iskala u t-taħlita tal-valur flimkien | Teħtieġ klassifikazzjoni dixxiplinata tal-flow items (suġġett 2.2) biex tkun sinifikanti |
| Veloċità mgħobbija skont id-daqs | Tirreżisti l-manipulazzjoni ta' sostituzzjoni mill-qsim tad-daqs tal-elementi | Teħtieġ metodu konsistenti u miftiehem ta' daqs fit-tim |
| Tqabbil tal-veloċità bejn flussi ta' valur | Utli għal deċiżjonijiet ta' investiment fil-livell tal-portafoll | Faċilment inġust mingħajr ma tikkonferma definizzjonijiet ġenwinament komparabbli tal-elementi |

It-tensjoni ċentrali hija **sempliċità kontra reżistenza għall-manipulazzjoni**. L-għadd mhux ipproċessat ta' elementi huwa l-aktar numru faċli biex jiġi kkalkulat u spjegat, iżda huwa wkoll l-aktar faċli biex jiġi mnefaħ billi taqsam xogħol diffiċli f'ħafna biċċiet żgħar. Solvi t-tensjoni billi żżomm il-metrika primarja sempliċi, veloċità mhux ipproċessata mqabbla mad-distribuzzjoni, u tirriżerva t-tgħabbija skont id-daqs għal flussi ta' valur fejn id-daqsijiet tal-elementi huma magħrufa li jvarjaw biżżejjed biex l-għadd sempliċi jkun sar attivament qarrieqi.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **Meta nirrapportaw il-veloċità tal-fluss, id-distribuzzjoni tal-fluss tintwera dejjem maġenbha, jew il-veloċità xi drabi tkun waħedha?** Numru ta' veloċità mingħajr id-distribuzzjoni tiegħu huwa stampa mhux kompluta skont il-prinċipju ċentrali ta' dan is-suġġett stess. Iċċekkja d-dashboards u r-rapporti attwali tiegħek għal din il-lakuna.

2. **Id-daqs medju tal-elementi tagħna nbidel flimkien ma' veloċità li qed titla', u konna nkunu nafu kieku nbidel?** Daqs medju li qed jiċkien ħdejn għadd li qed jitla' huwa l-firma speċifika tal-manipulazzjoni ta' sostituzzjoni applikata għall-flow items. Iġbed id-data attwali minflok ma tassumi li l-mudell huwa assenti.

3. **Qatt qabbilna l-veloċità tagħna ma' dik ta' tim ieħor mingħajr ma kkonfermajna li d-definizzjonijiet u l-granularità tal-elementi tagħna fil-fatt jaqblu?** Tqabbil inġust hawn jista' jagħfas lil tim lejn il-manipulazzjoni tan-numri tiegħu stess biss biex jidher komparabbli, li jirrepeti l-istess riskju li dan il-ktieb diġà jsemmi għall-frekwenza tad-deployment.

4. **Id-distribuzzjoni tal-fluss tagħna żerżqet f'direzzjoni waħda matul l-aħħar ftit perjodi, u xi ħadd iddeċieda dan deliberatament?** Tiżżerżiq bil-mod hija faċli biex tinqabeż perjodu wara perjodu. Ippjotta diversi perjodi flimkien u fittex onestament trend qabel ma tassumi li l-qasma kurrenti hija stabbli.

5. **Jekk xi ħadd ried jgħolli l-veloċità tal-fluss tagħna mingħajr ma jagħmel aktar xogħol reali, x'inhu l-aktar mod faċli kif jista' jagħmel dan, u r-rappurtar attwali tagħna kien jaqbdu?** Għaddi mill-mekkaniżmi speċifiċi tal-qsim ta' elementi diffiċli f'faċli, u iddiskuti jekk id-dashboard tiegħek tassew kienx jiżvela dak il-mudell.

6. **In-numri tal-veloċità u tad-distribuzzjoni tagħna qatt jilħqu lill-partijiet interessati tan-negozju flimkien, jew biss it-titlu tal-veloċità jivvjaġġa 'l fuq?** Il-prinċipju tat-tqabbil jipproteġi kontra l-qari ħażin biss jekk iż-żewġ nofsijiet jidhru tassew mill-persuni li jieħdu deċiżjonijiet mid-data.

## Perspettiva skont is-settur

**Startup.** Il-veloċità tal-fluss normalment hija faċli biex tiġi segwita b'mod informali f'din l-iskala, peress li t-tim kollu diġà għandu sens mhux eżatt tat-throughput. Id-dixxiplina utli hija li tqabbilha mad-distribuzzjoni anke b'mod informali, sabiex fundatur ma jħawdx għadd li qed jitla' ta' biljetti magħluqin ma' progress ġenwin ta' features meta l-għadd huwa attwalment iddominat minn tiswija bikrija ta' bugs.

**Negozju żgħir.** Segwi l-veloċità u d-distribuzzjoni flimkien minn kwalunkwe għodda ħafifa li diġà tuża għall-klassifikazzjoni tal-flow items (suġġett 2.2); ebda pjattaforma dedikata ta' analitika mhi meħtieġa f'din l-iskala. Id-drawwa li dejjem tarahom flimkien hija ħafna aktar importanti minn kwalunkwe sofistikazzjoni tal-għodda.

**Intrapriża.** It-tqabbil tal-veloċità bejn flussi ta' valur huwa tentanti f'din l-iskala għall-prijoritizzazzjoni fil-livell tal-portafoll, u huwa wkoll fejn ir-riskju ta' inġustizzja huwa l-akbar, peress li linji differenti ta' prodotti leġittimament għandhom granularità tal-elementi differenti ħafna. Investi biex tikkonferma definizzjonijiet komparabbli qabel ma tuża tqabbil tal-veloċità biex tiġġustifika deċiżjonijiet ta' investiment bejn it-timijiet.

**Gvern.** Il-veloċità tal-fluss imqabbla mad-distribuzzjoni tagħti lil mexxej tat-teknoloġija tas-settur pubbliku bażi ta' evidenza ħafna aktar b'saħħitha għar-rappurtar tal-output tal-konsenja lill-korpi ta' sorveljanza minn throughput mhux ipproċessat waħdu, għax tista' turi mhux biss kemm ġie kkonsenjat iżda li t-taħlita tirrifletti allokazzjoni deliberata u difendibbli fost funzjonalità ġdida, rimedju tad-difetti, u ġestjoni tar-riskju.

## Eżempji

**Intrapriża.** It-tim tal-pjattaforma ta' fornitur tas-softwer irrapporta veloċità tal-fluss dejjem tiżdied għal tliet kwarti konsekuttivi, trend li l-mexxejja ċċelebraw bħala konsenja li qed taċċellera. Ħarsa eqreb lejn id-distribuzzjoni tal-fluss, mitluba biss wara eskalazzjoni ta' klijent dwar bugs rikorrenti, żvelat li s-sehem tal-"features" ta' dik il-veloċità li qed titla' fil-fatt kien niżel minn 70% għal 45% matul l-istess perjodu, bl-elementi ta' tiswija tad-difetti jimlew il-lakuna. It-tim kien qed jikkonsenja aktar elementi, iżda proporzjon li qed jiċkien minnhom kien valur ġdid; il-bqija kien xogħol mill-ġdid li t-tabella tal-veloċità waħedha kienet taħbi għal kollox.

**Gvern.** It-tim tal-pjattaforma tad-data ta' aġenzija nazzjonali tal-istatistika segwa l-veloċità tal-fluss bħala l-metrika primarja tal-konsenja tiegħu għal rapport annwali lill-bord tas-sorveljanza tiegħu. Meta membru tal-bord staqsa liema proporzjon ta' dik il-veloċità kien jirrappreżenta kapaċità ġdida li tħares lejn il-pubbliku, it-tim skopra li qatt ma kien qasam in-numru skont it-tip ta' flow item u ma setax iwieġeb direttament. L-aġenzija sussegwentement adottat rappurtar imqabbel ta' veloċità-u-distribuzzjoni, li żvela li x-xogħol ta' riskju u konformità, immexxi minn regolament ġdid dwar il-protezzjoni tad-data, kien leġittimament ikkunsma sehem dejjem jikber tal-kapaċità, allokazzjoni difendibbli li l-bord aċċetta faċilment ladarba ntweriet espliċitament minflok ma ġiet imħollija impliċita f'tnaqqis ta' veloċità mhux spjegat.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq it-tqabbil tal-veloċità mad-distribuzzjoni huwa rendikont aktar onest u aktar difendibbli tal-output tal-konsenja minn kwalunkwe numru wieħed jipprovdi waħdu. L-eżempju tal-fornitur tas-softwer hawn fuq, li skopra li veloċità li qed titla' fil-fatt tirrifletti output ta' features li qed jonqos, huwa eżattament it-tip ta' qari ħażin li dan it-tqabbil jipprevjeni, u li taqbad dak il-mudell kmieni huwa ferm irħas milli tiskopriħ biss wara li problema ta' kwalità li tidher għall-klijenti timbotta l-mistoqsija.

L-ispiża totali tas-sjieda hija minima ladarba l-klassifikazzjoni tal-flow items (suġġett 2.2) tkun diġà fis-seħħ: id-distribuzzjoni hija aggregazzjoni sempliċi ta' elementi diġà kklassifikati, u d-dixxiplina li turi ż-żewġ metriki flimkien hija konvenzjoni ta' rappurtar, mhux investiment tekniku. Il-biċċa l-kbira tal-ispiża tar-rakkomandazzjonijiet ta' dan is-suġġett diġà tħallset meta l-organizzazzjoni adottat klassifikazzjoni onesta tal-flow items fl-ewwel lok.

## Anti-mudelli u nases

- **Tirrapporta l-veloċità tal-fluss mingħajr distribuzzjoni:** il-vettur ta' manipulazzjoni fil-qalba ta' dan is-suġġett. Tim taħt pressjoni ta' konsenja jista' jgħolli l-għadd ta' elementi billi jippreferi xogħol żgħir u faċli ta' features u jevita elementi aktar diffiċli ta' dejn, riskju, jew difetti, jew billi jaqsam elementi kbar f'ħafna żgħar, u tabella tal-veloċità murija waħedha tinqara bħala aċċellerazzjoni aktar milli l-bidla attwali f'dak li qed jiġi kkonsenjat. Il-garanzija hija l-istess dixxiplina ta' tqabbil li s-suġġett 1.2 jitlob matul dan il-ktieb: qatt turi veloċità mingħajr distribuzzjoni, u perjodikament iċċekkja d-daqs medju tal-element flimkien mal-għadd biex taqbad il-qsim speċifikament.
- **Tqabbel il-veloċità bejn flussi ta' valur b'granularità differenti tal-elementi:** tipproduċi tqabbil inġust u qarrieqi.
- **Tittratta d-distribuzzjoni ta' perjodu wieħed bħala stabbli:** taqbeż tiżżerżiq bil-mod u sinifikanti li veduta ta' trend biss turi.
- **Tħalli biss it-titlu tal-veloċità jilħaq lill-partijiet interessati tan-negozju:** iċċaħħad il-valur protettiv kollu tal-prinċipju tat-tqabbil.
- **Tinjora d-daqs medju tal-element waqt li tiċċelebra veloċità li qed titla':** taqbeż il-firma speċifika tal-manipulazzjoni ta' sostituzzjoni.
- **Tissettja mira ta' veloċità mingħajr referenza għad-distribuzzjoni:** tistieden eżattament il-manipulazzjoni li dan is-suġġett iwissi kontriha b'isem.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-veloċità tal-fluss, jekk tiġi segwita, tiġi rrappurtata waħedha mingħajr data ta' distribuzzjoni, u ħadd ma ċċekkja għal manipulazzjoni ta' sostituzzjoni.
- **Livell 2, Żvilupp (Develop):** Xi timijiet isegwu d-distribuzzjoni, iżda ma titqabbilx b'mod konsistenti mal-veloċità fir-rappurtar jew tiġi riveduta bħala trend.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-veloċità u d-distribuzzjoni jiġu rrappurtati dejjem flimkien, jitqiesu bħala trends, bid-daqs medju tal-element immonitorjat biex taqbad manipulazzjoni ta' sostituzzjoni.
- **Livell 4, Ġestjoni (Manage):** It-tiżżerżiq tad-distribuzzjoni jiġi investigat b'mod proattiv qabel ma jsir problema ta' kwalità jew sigurtà, u t-tqabbil tal-veloċità bejn flussi ta' valur isir biss wara li jiġu kkonfermati definizzjonijiet tal-elementi ġenwinament komparabbli.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Il-veloċità u d-distribuzzjoni jinformaw direttament id-deċiżjonijiet ta' investiment fil-livell tal-portafoll, u l-organizzazzjoni tista' tindika każijiet speċifiċi fejn it-tiżżerżiq tad-distribuzzjoni nqabad u ġie kkoreġut qabel ma kkawża falliment viżibbli.

## Ideat għad-diskussjoni

1. Ir-rappurtar tal-veloċità tal-fluss tagħna dejjem jinkludi d-distribuzzjoni, jew qatt urejna waħda mingħajr l-oħra?
2. Id-daqs medju tal-flow items tagħna biddel reċentement flimkien ma' bidla fil-veloċità?
3. Konna nkunu nafu kieku d-distribuzzjoni tal-fluss tagħna żerżqet b'mod kostanti matul l-aħħar ftit kwarti?
4. X'jieħu biex xi ħadd jgħolli l-veloċità tagħna mingħajr ma jikkonsenja aktar valur reali, u konna nindunaw?

## Punti ewlenin

- **Veloċità tal-fluss** tkejjel it-throughput; **distribuzzjoni tal-fluss** tkejjel x'tip ta' xogħol dak it-throughput jirrappreżenta. Irrapportahom flimkien, dejjem.
- Dan it-tqabbil huwa applikazzjoni diretta tal-**prinċipju tal-garanzija** tas-suġġett 1.2: qatt turi numru ta' veloċità mingħajr il-kuntest ta' x'swiet.
- Il-vettur ċentrali ta' manipulazzjoni tas-suġġett huwa **li tirrapporta l-veloċità waħedha**, li jista' jaħbi tiżżerżiq lejn xogħol faċli ta' features jew qsim ta' elementi li jgħolli l-għadd mingħajr ma jikkonsenja valur proporzjonali.
- **It-tiżżerżiq tad-distribuzzjoni** huwa l-aktar viżibbli bħala trend fuq diversi perjodi, mhux fis-snapshot ta' perjodu wieħed.
- **Tqabbil tal-veloċità bejn flussi ta' valur** jeħtieġ definizzjonijiet tal-elementi ġenwinament komparabbli biex ikun ġust; mingħajr dan, iqarraq aktar milli jinforma.

## Referenzi u qari addizzjonali

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Forsgren, Nicole, Jez Humble, u Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.
