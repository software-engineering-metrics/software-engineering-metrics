# 2.9 Metriki tal-pull request u tar-reviżjoni tal-kodiċi

## Ħarsa ġenerali u motivazzjoni

[Reviżjoni tal-kodiċi (code review)](https://en.wikipedia.org/wiki/Code_review) normalment hija l-akbar kontributur waħdieni tal-ħin tal-istennija fi ħdan it-tqassim tal-cycle time mis-suġġett 2.6, u hija wkoll l-istadju l-aktar direttament taħt il-kontroll tat-tim stess biex jittejjeb, b'differenza minn konġestjoni maqsuma tal-pjattaforma jew dipendenza esterna. Dan is-suġġett ikopri l-metriki speċifiċi li jgħixu fi ħdan l-istadju tar-reviżjoni: ħin sal-ewwel reviżjoni, daqs tal-pull request, għadd ta' iterazzjonijiet tar-reviżjoni, u distribuzzjoni tat-tagħbija tar-reviżuri, u kif tużahom biex ittejjeb il-veloċità tar-reviżjoni mingħajr ma tissagrifika l-benefiċċju attwali tal-kwalità li r-reviżjoni suppost tipprovdi.

Ir-riskju li dan is-suġġett huwa l-aktar attent għalih huwa wieħed li dan il-ktieb għadu ma kopriex direttament: l-ottimizzazzjoni tal-veloċità tar-reviżjoni tista' bil-kwiet teroda l-kwalità tar-reviżjoni jekk issir b'mod traskurat. Tim li jnaqqas bin-nofs il-ħin sal-ewwel reviżjoni billi japprova kollox b'timbru tal-gomma tejjeb metrika waqt li jeqred il-valur attwali tal-prattika. Kull rakkomandazzjoni f'dan is-suġġett hija miktuba b'dak il-kompromess f'moħħha, għax il-metriki tal-pull request huma fost l-aktar faċli f'dan il-ktieb biex jiġu manipulati b'mod li jidher tajjeb fuq dashboard waqt li jagħmel il-bażi tal-kodiċi aktar ħażina b'mod li jitkejjel.

Għal timijiet kbar, il-metriki tar-reviżjoni jiżvelaw problemi ta' bilanċ tat-tagħbija li altrimenti huma inviżibbli: numru żgħir ta' inġiniera anzjani li jassorbu sehem sproporzjonat tat-tagħbija tar-reviżjoni, tim jew qasam speċifiku tal-bażi tal-kodiċi fejn ir-reviżjonijiet konsistentement joqgħodu, jew mudell ta' pull requests ikbar mis-soltu li jagħmlu reviżjoni bir-reqqa prattikament impossibbli irrispettivament mid-diliġenza tar-reviżur. Dawn il-mudelli jiżdiedu ħafna aktar fl-iskala milli fuq tim żgħir, fejn kulħadd jista' jara l-iżbilanċ direttament mingħajr bżonn ta' metrika biex iżvelah.

## Prinċipji ewlenin

- **Il-ħin sal-ewwel reviżjoni normalment huwa l-akbar lieva, mhux il-bir-reqqa tar-reviżjoni nnifisha.** L-aktar dewmien jiġi minn pull request li jistenna li jinħares lejh, mhux mill-konversazzjoni tar-reviżjoni li tieħu ħafna ħin ladarba tibda.
- **Pull requests iżgħar jiġu riveduti aktar malajr u aktar bir-reqqa, mhux biss aktar malajr.** Id-daqs huwa punt ta' lieva kemm għall-veloċità kif ukoll għall-kwalità simultanjament.
- **Il-veloċità tar-reviżjoni u l-kwalità tar-reviżjoni mhumiex awtomatikament f'tensjoni, iżda jistgħu jiġu skambjati b'mod traskurat.** Ipproteġi kontra dak l-iskambju b'mod espliċitu.
- **L-iżbilanċ tat-tagħbija tar-reviżuri huwa komuni u normalment inviżibbli mingħajr metrika.** Numru żgħir ta' nies ta' spiss jassorbi sehem sproporzjonat.
- **Dawn il-metriki huma esposti għar-riskju ta' manipulazzjoni tat-timbru tal-gomma.** Approvazzjoni mgħaġġla mingħajr skrutinju reali tfeġġ l-iskop kollu tar-reviżjoni.

## Rakkomandazzjonijiet

### Segwi l-ħin sal-ewwel reviżjoni bħala l-metrika primarja tal-veloċità

Ikkejjel l-intervall minn meta jinfetaħ pull request sal-ewwel kumment sostanzjali jew approvazzjoni ta' reviżur, strumentat awtomatikament mill-pjattaforma tal-kontroll tal-verżjonijiet tiegħek. Dan normalment huwa l-akbar kontributur tal-ħin tal-istennija fi ħdan l-istadju tar-reviżjoni (suġġett 2.5, suġġett 2.6), u t-titjib tiegħu, permezz ta' normi aktar ċari ta' assenjazzjoni tar-reviżjoni, prattiki ta' notifika, jew blokok dedikati ta' ħin ta' reviżjoni, tipikament jipproduċi l-akbar titjib wieħed disponibbli lil tim fil-cycle time ġenerali.

### Segwi d-daqs tal-pull request u inkoraġġixxi b'mod attiv bidliet iżgħar

Ikkejjel il-linji mibdula jew il-fajls mmessuin għal kull pull request, u ttratta daqs medjan persistentement kbir bħala sinjal li jixraq li jiġi indirizzat direttament. Pull requests iżgħar jiġu riveduti aktar malajr, riveduti aktar bir-reqqa (reviżur jista' tassew iżomm il-bidla kollha f'moħħu), u huma aktar faċli biex jiġu rritornati jekk xi ħaġa tmur ħażin, li jgħaqqad direttament lura mal-prinċipju tad-daqs tal-lott wara l-frekwenza tad-deployment fis-suġġett 2.10. Inkoraġġixxi li bidliet kbar jinqasmu f'sekwenza ta' pull requests iżgħar u riveduti b'mod indipendenti kull fejn ix-xogħol jippermetti.

### Immonitorja b'mod espliċitu d-distribuzzjoni tat-tagħbija tar-reviżuri

Segwi l-għadd ta' reviżjonijiet imlestija għal kull persuna fuq tieqa mobbli, u oqgħod attent speċifikament għal numru żgħir ta' nies li jassorbu sehem sproporzjonat. Dan il-mudell huwa komuni, ta' spiss jaqa' fuq l-aktar inġiniera anzjani jew l-aktar fdati, u joħloq kemm konġestjoni (id-disponibbiltà tagħhom tillimita r-reviżjoni tat-tim kollu) kif ukoll riskju ta' burnout (suġġett 3.2 ikopri l-metriki tal-benessri aktar fil-fond). Irrota r-responsabbiltà tar-reviżjoni deliberatament minflok ma tħalliha tikkonċentra b'default madwar min huwa l-aktar mgħaġġel biex jirrispondi.

### Ipproteġi b'mod espliċitu kontra r-riskju ta' manipulazzjoni tat-timbru tal-gomma

Qabbel il-ħin sal-ewwel reviżjoni ma' sinjal ta' kwalità: ir-rata ta' difetti jew inċidenti miġjuba lura għal bidliet li ġew approvati bi żero kummenti ta' reviżjoni, jew ir-rata ta' tiswijiet wara l-merge meħtieġa għal kodiċi riveduta reċentement. Tim li jtejjeb il-veloċità tar-reviżjoni billi japprova mingħajr skrutinju reali għandu jara din il-garanzija tiddeterjora, li huwa eżattament il-prinċipju tat-tqabbil mis-suġġett 1.2 applikat għal din il-familja speċifika ta' metriki. Qatt tmur wara l-veloċità tar-reviżjoni mingħajr din il-metrika oppost fil-vista.

### Uża l-għadd tal-iterazzjonijiet tar-reviżjoni biex tinduna bil-frizzjoni, mhux biex tiġġudika individwi

L-għadd ta' rawnds ta' reviżjoni li pull request jgħaddi minnhom qabel il-merge jista' jindika frizzjoni ġenwina, rekwiżiti mhux ċari, nuqqas ta' qbil dwar l-approċċ, aspettattivi inkonsistenti ta' stil, li jixraq li jiġu investigati fil-livell tal-proċess. Evita li tuża dan in-numru biex tiġġudika direttament awturi jew reviżuri individwali; għadd għoli ta' iterazzjonijiet huwa aktar spiss sinjal tas-sistema jew tal-komunikazzjoni milli personali, u li tittrattah bħala scorecard individwali tirriskja eżattament it-tiżżerżiq evalwattiv li s-suġġett 1.1 iwissi kontrih.

## Kompromessi: vantaġġi u żvantaġġi

| Approċċ | Vantaġġi | Żvantaġġi |
| --- | --- | --- |
| Ottimizzazzjoni purament għall-ħin sal-ewwel reviżjoni | Sinjal mgħaġġel u ċar, faċli biex jiġi strumentat | Jista' jinċentiva reviżjoni superfiċjali ta' timbru tal-gomma jekk ma jkunx protett |
| Ottimizzazzjoni purament għat-tnaqqis tad-daqs tal-pull request | Itejjeb kemm il-veloċità kif ukoll il-bir-reqqa simultanjament | Mhux kull xogħol jinqasam nadif f'inkrementi żgħar |
| Rotazzjoni indaqs tat-tagħbija tar-reviżjoni | Inaqqas il-konġestjoni u r-riskju ta' burnout | Jista' jbaxxi r-reviżjoni għal kodiċi speċjalizzat u diffiċli biex jiġi riveduta li jeħtieġ għarfien espert speċifiku |
| Konċentrazzjoni tar-reviżjoni fost inġiniera anzjani | Għarfien espert fil-fond tad-dominju applikat b'mod konsistenti | Joħloq konġestjoni u riskju ta' burnout maż-żmien |

It-tensjoni ċentrali hija **veloċità kontra fond tal-iskrutinju**. Kull teknika f'dan is-suġġett biex tħaffef ir-reviżjoni, rispons ewwel aktar mgħaġġel, pull requests iżgħar, tagħbija tar-reviżuri aktar distribwita, iġġorr xi riskju li tissagrifika skrutinju reali jekk issir mingħajr il-garanzija tal-kwalità li dan is-suġġett jirrakkomanda. Solvi t-tensjoni billi tqabbel kull metrika ta' veloċità ma' sinjal ta' kwalità, segwit matul l-istess perjodu, sabiex tim ikun jista' jgħid id-differenza bejn titjib ġenwin tal-proċess u standard ta' reviżjoni li qed jeroda bil-kwiet.

## Mistoqsijiet biex niddiskutu mat-tim tiegħek

1. **X'inhu l-ħin attwali tagħna sal-ewwel reviżjoni, u kemm mill-cycle time ġenerali tagħna jikkunsma l-istadju tar-reviżjoni?** Iġbed in-numru reali minflok ma tiddependi fuq l-impressjoni; il-ħin tal-istennija tar-reviżjoni ta' spiss huwa akbar milli t-timijiet jassumu, preċiżament għax huwa faċli li tissottovaluta l-ħin imqatta' jistenna aktar milli jaħdem attivament.

2. **X'inhu d-daqs medjan tal-pull request tagħna, u kemm mid-dewmien tar-reviżjoni tagħna jiċkien kieku dak id-daqs niżel?** Pull requests kbar huma kemm aktar bil-mod biex jiġu riveduti kif ukoll aktar probabbli li jirċievu reviżjoni superfiċjali sempliċement għax reviżur ma jistax iżomm kollox f'moħħu f'daqqa. Ħares lejn id-distribuzzjoni attwali tad-daqs tiegħek, mhux biss il-medjan.

3. **It-tagħbija tar-reviżjoni hija kkonċentrata fost numru żgħir ta' nies, u x'kien jiġri mit-throughput tar-reviżjoni tagħna kieku wieħed minnhom ma kienx disponibbli għal ġimagħtejn?** Din il-mistoqsija tiżvela kemm riskju ta' konġestjoni kif ukoll riskju ta' burnout fl-istess ħin. Iġbed data attwali tat-tagħbija tar-reviżuri minflok ma tiddependi fuq l-impressjoni.

4. **Qatt tejjibna metrika tal-veloċità tar-reviżjoni b'mod li, wara riflessjoni, naqqas skrutinju attwali?** Kun onest hawn; dan huwa eżattament ir-riskju tat-timbru tal-gomma li dan is-suġġett isemmi, u huwa faċli li tiżżerżaq fih mingħajr deċiżjoni deliberata biex tagħmel dan.

5. **X'jindika normalment għadd għoli ta' iterazzjonijiet tar-reviżjoni fuq it-tim tagħna: nuqqas ta' qbil ġenwin, rekwiżiti mhux ċari, jew aspettattivi inkonsistenti ta' stil?** Ħares lejn kampjun ta' pull requests b'għadd ta' iterazzjonijiet mhux tas-soltu għoli u iddijanjostika l-mudell attwali, minflok ma tassumi li jirrifletti ħażin fuq l-awtur jew fuq ir-reviżur.

6. **Għandna garanzija tal-kwalità mqabbla mal-metriki tal-veloċità tar-reviżjoni tagħna, jew qed insegwu l-veloċità b'mod iżolat?** Jekk it-tweġiba onesta hija li ma teżisti l-ebda garanzija bħal din, dik hija lakuna li tixraq li tingħalaq qabel ma tkompli timbotta l-veloċità tar-reviżjoni, skont il-prinċipju tat-tqabbil tas-suġġett 1.2.

## Perspettiva skont is-settur

**Startup.** Ir-reviżjoni ta' spiss tkun mgħaġġla b'default b'tim żgħir, xi drabi kważi mgħaġġla wisq, reviżjoni b'approvatur wieħed b'skrutinju minimu għax kulħadd jafda lil kulħadd. Ir-riskju li toqgħod attent għalih hekk kif it-tim jikber huwa l-kwalità tar-reviżjoni li ma tiskalax maġenb id-daqs tat-tim, peress li l-fiduċja informali li ħadmet għal ħames inġiniera ma taħdimx awtomatikament għal ħamsin.

**Negozju żgħir.** Il-biċċa l-kbira tal-pjattaformi tal-kontroll tal-verżjonijiet jirrapportaw statistiċi ta' ħin-sal-merge u għadd ta' reviżjonijiet mill-kaxxa; uża dawn minflok ma tibni strumentazzjoni apposta. Id-dixxiplina ewlenija li taqbel li tadotta hija sempliċement li tinnota jekk it-tagħbija tar-reviżjoni bil-kwiet ikkonċentratx fuq persuna jew tnejn hekk kif it-tim kiber.

**Intrapriża.** L-iżbilanċ tat-tagħbija tar-reviżuri u l-konġestjonijiet ta' għarfien speċjalizzat huma partikolarment komuni hawn, fejn għarfien espert profond tad-dominju f'sistema kritika jista' jikkonċentra r-responsabbiltà tar-reviżjoni fuq grupp żgħir irrispettivament mid-daqs tat-tim. Investi f'qsim deliberat tal-għarfien u rotazzjoni tar-reviżjoni biex tinfirex l-għarfien espert, billi tnaqqas kemm il-konġestjoni kif ukoll ir-riskju tal-bus-factor ta' dak l-għarfien espert li jgħix f'wisq ftit nies.

**Gvern.** Il-proċessi ta' reviżjoni hawn ta' spiss iġorru piż ta' konformità maġenb l-għanijiet tal-kwalità, li jista' jagħmel il-pull requests akbar u r-reviżjonijiet aktar bil-mod bid-disinn. Fejn rekwiżiti ta' konformità ġenwini jitolbu reviżjoni bir-reqqa, iffoka l-isforz ta' titjib fuq it-tnaqqis tal-ħin tal-istennija (assenjazzjoni aktar mgħaġġla tar-reviżjoni, triage aktar ċar) minflok ma tikkomprometti l-fond attwali tar-reviżjoni, u iddokumenta l-kompromess b'mod espliċitu jekk l-iskrutinju jrid jibqa' tqil għal raġunijiet regolatorji.

## Eżempji

**Intrapriża.** L-organizzazzjoni tal-inġinerija ta' kumpanija taċ-ċibersigurtà sabet li ftit inġiniera prinċipali kienu qed jlestu aktar minn 40% tar-reviżjonijiet tal-kodiċi kollha fuq organizzazzjoni ta' mitejn persuna, żbilanċ li ħadd ma kien ikkejjel direttament sakemm inġibdet data tat-tagħbija tar-reviżuri. Din il-konċentrazzjoni kienet kemm konġestjoni, peress li d-disponibbiltà ta' dawk l-inġiniera illimitat it-throughput tar-reviżjoni għall-organizzazzjoni kollha, kif ukoll riskju ta' burnout immarkat separatament minn stħarriġ tal-involviment (suġġett 3.2). L-organizzazzjoni introduċiet programm strutturat ta' rotazzjoni tar-reviżjoni flimkien ma' sessjonijiet immirati ta' qsim tal-għarfien, u fi żmien żewġ kwarti t-tagħbija tar-reviżjoni kienet nfirxet fuq grupp ferm usa', bil-ħin sal-ewwel reviżjoni jitjieb bħala effett sekondarju dirett tal-konġestjoni mnaqqsa.

**Gvern.** It-tim tal-inġinerija ta' awtorità tat-taxxa, taħt pressjoni biex itejjeb il-veloċità tal-konsenja, stabbilixxa mira biex inaqqas bin-nofs il-ħin sal-ewwel reviżjoni. Fi żmien kwart wieħed, il-mira inkisbet, iżda awditu sussegwenti tal-kwalità sab żieda qawwija f'pull requests tat-tiswija ta' difetti wara l-merge, ikkonċentrati f'bidliet li kienu ġew approvati b'kumment wieħed qasir. Is-soluzzjoni tat-tim qabblet il-mira tal-veloċità ma' garanzija espliċita tal-kwalità, ir-rata ta' tiswijiet wara l-merge meħtieġa fi żmien ġimagħtejn minn reviżjoni, u erġa' ħarreġ lit-tim dwar x'kienet teħtieġ reviżjoni sostanzjali attwalment, billi rrestawra skrutinju ġenwin waqt li żamm il-biċċa l-kbira tat-titjib tal-veloċità li ġie minn assenjazzjoni aħjar tar-reviżjoni u pull requests iżgħar.

## Każ kummerċjali: motivazzjonijiet, ROI u TCO

Ir-redditu fuq metriki tar-reviżjoni mmaniġġjati tajjeb huwa konsenja aktar mgħaġġla mingħajr ma tissagrifika l-kwalità, li hija taħlita rari: il-biċċa l-kbira tat-titjib tal-konsenja jiskambja veloċità kontra riskju x'imkien, iżda t-titjib fl-istadju tar-reviżjoni, pull requests iżgħar, distribuzzjoni aħjar tat-tagħbija, rispons ewwel aktar mgħaġġel, itejbu t-tnejn simultanjament ġenwinament meta jiġu segwiti bil-garanzija tal-kwalità li dan is-suġġett jirrakkomanda. L-eżempju taċ-ċibersigurtà hawn fuq huwa tipiku: li tirranġa konġestjoni tejjeb il-veloċità waqt li l-kwalità sottostanti tar-reviżjoni, jekk xejn, tjiebet hekk kif l-għarfien espert nfirex b'mod usa'.

L-ispiża totali tas-sjieda hija baxxa: il-biċċa l-kbira ta' dawn il-metriki jiġu direttament minn data eżistenti tal-pjattaforma tal-kontroll tal-verżjonijiet b'minimu ta' strumentazzjoni addizzjonali, u l-bidliet fil-proċess lejn liema jindikaw, rotazzjoni tar-reviżjoni, inkoraġġiment ta' pull requests iżgħar, jiswew l-aktar dixxiplina aktar milli investiment fl-għodda.

## Anti-mudelli u nases

- **Tottimizza l-ħin sal-ewwel reviżjoni mingħajr garanzija tal-kwalità mqabbla:** tistieden approvazzjoni bit-timbru tal-gomma li tfeġġ l-iskop tar-reviżjoni.
- **Tinjora l-konċentrazzjoni tat-tagħbija tar-reviżuri:** toħloq kemm konġestjoni kif ukoll riskju ta' burnout li jibqa' inviżibbli sakemm jitkejjel.
- **Tittratta l-għadd tal-iterazzjonijiet tar-reviżjoni bħala scorecard individwali:** aktar spiss sinjal tas-sistema jew tal-komunikazzjoni milli personali.
- **Taċċetta pull requests persistentement kbar bħala inevitabbli:** il-biċċa l-kbira tal-bidliet kbar jistgħu jinqasmu aktar milli t-timijiet jassumu inizjalment.
- **Tapplika fond uniformi ta' reviżjoni irrispettivament mir-riskju tal-bidla:** tonfoq skrutinju fuq bidliet ta' riskju baxx waqt li potenzjalment tgħaddi bi skrutinju insuffiċjenti bidliet ta' riskju għoli.
- **Tkejjel il-veloċità tar-reviżjoni iżda qatt ma tiċċekkja jekk l-iskrutinju reali naqasx miegħu:** l-aktar mod komuni li din il-familja ta' metriki tiġi manipulata mingħajr intenzjoni.

## Mudell ta' maturità

- **Livell 1, Bidu (Initiate):** Il-metriki tar-reviżjoni ma jiġux segwiti; id-distribuzzjoni tat-tagħbija tar-reviżjoni u d-daqs tal-pull request huma inviżibbli.
- **Livell 2, Żvilupp (Develop):** Xi data tal-veloċità tar-reviżjoni teżisti minn defaults tal-pjattaforma, iżda ma hemm l-ebda garanzija tal-kwalità u l-ebda ġestjoni attiva tat-tagħbija tar-reviżuri.
- **Livell 3, Standardizzazzjoni (Standardize):** Il-ħin sal-ewwel reviżjoni, id-daqs tal-pull request, u t-tagħbija tar-reviżuri jiġu segwiti b'mod konsistenti, b'garanzija espliċita tal-kwalità mqabbla ma' titjib fil-veloċità.
- **Livell 4, Ġestjoni (Manage):** It-tagħbija tar-reviżuri tiġi mibbilanċjata mill-ġdid b'mod attiv permezz ta' rotazzjoni u qsim tal-għarfien; il-mudelli tal-għadd tal-iterazzjonijiet jiġu investigati fil-livell tal-proċess aktar milli fil-livell individwali.
- **Livell 5, Orkestrazzjoni (Orchestrate):** Il-metriki tal-istadju tar-reviżjoni jinformaw direttament l-investiment fil-proċess, u l-organizzazzjoni tista' turi titjib simultanju kemm fil-veloċità tar-reviżjoni kif ukoll fir-riżultati tal-kwalità marbuta mar-reviżjoni matul perjodu sostnut.

## Ideat għad-diskussjoni

1. X'inhu l-ħin medjan kurrenti tagħna sal-ewwel reviżjoni, u fejn imur attwalment dak il-ħin?
2. It-tagħbija tar-reviżjoni tagħna hija kkonċentrata fuq numru żgħir ta' nies, u x'inhu r-riskju jekk wieħed ma jkunx disponibbli?
3. Qatt tejjibna l-veloċità tar-reviżjoni bl-ispiża ta' skrutinju reali, anke mingħajr intenzjoni?
4. X'inhu d-daqs medjan tal-pull request tagħna, u kemm iżgħar jistgħu realistikament ikunu l-biċċa l-kbira tal-bidliet?
5. Nittrattaw għadd għoli ta' iterazzjonijiet tar-reviżjoni bħala sinjal tas-sistema jew ġudizzju individwali?

## Punti ewlenin

- **Il-ħin sal-ewwel reviżjoni** normalment huwa l-akbar lieva waħda fi ħdan l-istadju tar-reviżjoni, aktar mit-tul tal-konversazzjoni tar-reviżjoni nnifisha.
- **Pull requests iżgħar** itejbu kemm il-veloċità tar-reviżjoni kif ukoll il-bir-reqqa tar-reviżjoni simultanjament.
- **L-iżbilanċ tat-tagħbija tar-reviżuri** huwa komuni u normalment inviżibbli mingħajr kejl dirett; joħloq kemm konġestjoni kif ukoll riskju ta' burnout.
- Qabbel kull metrika tal-veloċità tar-reviżjoni ma' **garanzija espliċita tal-kwalità** biex taqbad ir-riskju ta' manipulazzjoni tat-timbru tal-gomma li din il-familja ta' metriki hija partikolarment suxxettibbli għalih.
- Uża **l-għadd tal-iterazzjonijiet tar-reviżjoni** biex tiddijanjostika frizzjoni fil-livell tas-sistema, mhux biex tiġġudika awturi jew reviżuri individwali.

## Referenzi u qari addizzjonali

- *Accelerate: The Science of Lean Software and DevOps*, minn Nicole Forsgren, Jez Humble, u Gene Kim (prattiki ta' reviżjoni tal-kodiċi u r-relazzjoni tagħhom mal-prestazzjoni tal-konsenja).
- Riċerka dwar *Modern Code Review* minn Alberto Bacchelli u Christian Bird (studju empiriku tal-prattiki tar-reviżjoni tal-kodiċi fuq skala).
- *Peer Reviews in Software: A Practical Guide*, minn Karl E. Wiegers (disinn tal-proċess tar-reviżjoni u l-kompromessi tiegħu).
- *The Principles of Product Development Flow*, minn Donald G. Reinertsen (raġunament tad-daqs tal-lott applikat għad-daqs tal-pull request).
